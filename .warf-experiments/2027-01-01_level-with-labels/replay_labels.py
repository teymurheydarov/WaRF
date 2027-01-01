"""Control 2 of PLAN.md: does WaRF's own code, given logs with labels, decide as with_labels.py says? No model call, about a minute.

    py replay_labels.py PYTHON      # replay_labels.log. PYTHON: the interpreter WaRF runs on (3.10 or later); this one needs numpy

For every project and three label sets, WaRF first writes its session log of the labelled changes, then reviews other changes with that log:
as it is (TODAY, LEARNED), and with every seat asked. The new rules follow from those votes by WaRF's own functions. Jev's stored answers
stand in for the calls."""
import json
import os
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP, ROOT = HERE.parent, HERE.parent.parent
JEV, ALONE = EXP / "2026-12-25_jev-1.16", EXP / "2026-12-29_diff-alone" / "new.jsonl"


def work(job, out):
    """In WaRF's interpreter: the log of the labelled changes, then the reviews of the others."""
    home = Path(tempfile.mkdtemp(prefix="warf-labels-")); os.environ["WARF_HOME"] = str(home); sys.path.insert(0, str(ROOT))
    from warf import engine, logger, orchestrator
    from warf.calibration import approve_logodds
    from warf.engine import Confidence
    job, now, order, rows = json.loads(Path(job).read_text(encoding="utf-8")), {}, [Confidence.LOW, Confidence.MEDIUM, Confidence.HIGH], []

    def answer(persona, code, domain, question=None, **kw):
        v = now[question or ""]; return v["vote"], v["reasoning"], v["tokens_in"], v["tokens_out"], kw["provider"], kw["model"]
    orchestrator._call_agent = answer

    def review(x, log, **kw):
        now.clear(); now.update(x["votes"])
        return orchestrator.run_review(x["code"], x["domain"], Path(job["panel"]), verbose=False, input_label="Patch under review (unified diff)", log_path=log, **kw)
    log = home / "labelled.jsonl"
    with log.open("w", encoding="utf-8") as f:
        for x in job["labelled"]:
            s = logger.session_dict(review(x, home / "none.jsonl", aggregate="logodds"), x["id"]); assert [v["calibration"] for v in s["votes"]] == ["capped"] * 3
            s["oracle"] = logger.oracle_entry("DEVELOPER", x["truth"], []); f.write(json.dumps(s) + "\n")
    for x in job["test"]:
        a, b, c = review(x, log, aggregate="logodds"), review(x, log, aggregate="logodds", no_early_stop=True), review(x, log, aggregate="learned")
        assert [v.calibration for v in b.votes] == ["platt"] * 3 and a.mean_logodds is None and c.aggregate == ("learned" if job["learned"] else "logodds")
        lam, groups = orchestrator._pooled(b.votes); assert len(groups) == 3; dec, by_sum, _ = engine.logodds_decision(lam, groups, x["domain"])
        if engine.logodds_boundary(lam, groups) is not None:
            by_sum = Confidence.HIGH
        m, e = sum(approve_logodds(v.p_reject) for v in b.votes) / 3, sum(v.evidence for v in b.votes) / 3
        new, cal = engine.unlabelled_confidence(m, dec, x["domain"]), engine.unlabelled_confidence(e, dec, x["domain"])
        both = new if new is not Confidence.HIGH or engine.sprt_boundary(lam) is not None else Confidence.MEDIUM
        rows.append({"TODAY": [a.decision.value, a.confidence.value, a.sprt_lambda, len(a.votes)], "LEARNED": [c.decision.value, c.confidence.value, c.sprt_lambda, len(c.votes)], "NEW": [dec.value, new.value, lam, 3],
                     "NEW, calibrated": [dec.value, cal.value, lam, 3], "BOTH": [dec.value, both.value, lam, 3], "LOWER": [dec.value, min(new, by_sum, key=order.index).value, lam, 3]})
    Path(out).write_text(json.dumps(rows), encoding="utf-8")


def changes():
    """A function that gives a change by its number, with its text and Jev's stored answers; and the panel file of every project."""
    sys.path[:0] = [str(JEV), str(HERE)]
    import recompute116 as Q
    import with_labels as L
    ids, drop = L.Z["id"].tolist(), L.Z["drop"]; where = {i: k for k, i in enumerate(ids)}; stored, item = {}, {}
    for form, files in (("text", (JEV / "new.jsonl", JEV / "full.jsonl")), ("alone", (ALONE,))):
        for f in files:
            for s in Q.lines(f):
                stored[form, s["artifact"]] = {v.get("question") or "": {k: v[k] for k in ("vote", "reasoning", "tokens_in", "tokens_out")} for v in s["votes"]}
    for folder, clean, n, _ in Q.SRC.values():
        for x in [x for x in Q.lines(EXP / folder / "items.jsonl") if x["kind"] == "defective"] + Q.lines(EXP / clean / "clean_items.jsonl")[:n]:
            item[where[x["id"]]] = x
    assert len(item) == L.N

    def change(k):
        return {"id": ids[k], "code": item[k]["code"], "domain": item[k]["domain"], "truth": -1 if L.d[k] else 1, "votes": stored["alone" if drop[k] else "text", ids[k]]}
    return change, [str(JEV / f"panel116_{p}.json") for p in ("blender", "krita", "cataclysm", "rdb", "ddb", "pp")]


def main(python):
    import numpy as np
    change, panels = changes()
    import with_labels as L
    tmp, jobs, rng = Path(tempfile.mkdtemp(prefix="labels-")), [], np.random.default_rng(3)
    for regime, size in (("10", 250), (L.TENTHS, 50), (L.SKEW, 120)):
        first = {}
        for j, rows, te in L.draws(regime, 1):
            first.setdefault(j, (rows, te))
        for j, (rows, te) in first.items():
            te = np.sort(rng.choice(te, min(size, len(te)), replace=False)); name = f"{len(jobs)}.json"; jobs.append((regime, j, rows, te, name))
            (tmp / name).write_text(json.dumps({"panel": panels[j], "labelled": [change(k) for k in rows], "test": [change(k) for k in te], "learned": regime != "10" and regime != L.SKEW}), encoding="utf-8")
    jobs.sort(key=lambda x: -len(x[2])); call = lambda x: subprocess.run([python, "-B", __file__, "work", str(tmp / x[4]), str(tmp / ("out" + x[4]))]).returncode  # noqa: E731
    with ThreadPoolExecutor(8) as ex:
        assert set(ex.map(call, jobs)) == {0}
    names, count, worst = ("TODAY", "NEW", "NEW, calibrated", "LEARNED", "BOTH", "LOWER"), {}, 0.
    for regime, j, rows, te, name in jobs:
        rules = [n for n in names if n != "LEARNED" or regime == L.TENTHS]; mine = L.decide(L.NOW, rows, L.y[rows], te, rules); warf = json.loads((tmp / ("out" + name)).read_text(encoding="utf-8")); E = L.calibrate(L.NOW, rows, L.y[rows], L.NOW[te])
        joint = L.joint(L.NOW, rows, L.y[rows], L.NOW[te]) if regime == L.TENTHS else None
        for n in rules:
            rej, high, low, asked = mine[n]; lam = joint if n == "LEARNED" else np.array([E[i, :k].sum() for i, k in enumerate(asked)]); got = [w[n] for w in warf]
            same = [(r, lev, int(k)) == (w[0] == "REJECT", w[1], w[3]) for r, lev, k, w in zip(rej, np.where(high, "HIGH", np.where(low, "LOW", "MEDIUM")), asked, got)]
            c = count.setdefault((regime, n), [0, 0, {}]); c[0] += len(same); c[1] += len(same) - sum(same); worst = max(worst, max(abs(a - w[2]) for a, w in zip(lam, got)))
            for w in got:
                c[2][w[1]] = c[2].get(w[1], 0) + 1
    L.say(f"WaRF's own code against with_labels.py, six projects, one label set each; largest difference of Λ: {worst:.1e}")
    for (regime, n), (total, wrong, lev) in sorted(count.items(), key=lambda x: (("10", L.SKEW, L.TENTHS).index(x[0][0]), names.index(x[0][1]))):
        L.say(f"  {regime:20s} {n:16s} {total} reviews, different verdict, level or number of seats: {wrong}   (LOW {lev.get('LOW', 0)}, MEDIUM {lev.get('MEDIUM', 0)}, HIGH {lev.get('HIGH', 0)})")
    (HERE / "replay_labels.log").write_bytes(("\n".join(L.out) + "\n").encode("utf-8")); assert worst < 1e-6 and not any(c[1] for c in count.values())


if __name__ == "__main__":
    work(*sys.argv[2:]) if sys.argv[1:2] == ["work"] else main(*sys.argv[1:])
