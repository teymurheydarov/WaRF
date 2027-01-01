"""WaRF itself over the 8,400 stored changes, before and after the change: is only the level different, and is it the measured one? Once without
labels, and three times with weights that a few labels have raised. Jev's stored answers stand in for the calls. No model call, about a minute.

    py replay.py PYTHON        # replay.log. PYTHON: the interpreter WaRF runs on (3.10 or later); this one needs numpy"""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP, ROOT = HERE.parent, HERE.parent.parent
JEV, ALONE = EXP / "2026-12-25_jev-1.16", EXP / "2026-12-29_diff-alone" / "new.jsonl"
BEFORE = "4d6e733"                                              # the last commit without the change
WEIGHTS = {"0.50": (1, 1), "0.67": (2, 1), "0.75": (6, 2), "0.90": (9, 1)}   # ω as Beta counts: no label, 1 right, 5 right and 1 wrong, 8 right


def lines(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(x) for x in f if x.strip()]


def run(tree, jobs, omega, out):
    """Every change through run_review of the WaRF in `tree`, uncalibrated, at this weight; the seats answer what Jev 1.16 answered."""
    home = Path(tempfile.mkdtemp(prefix="warf-replay-")); os.environ["WARF_HOME"] = str(home); sys.path.insert(0, tree)
    from warf import orchestrator
    from warf.logger import session_dict
    from warf.state import DomainWeight, load_profiles, save_profiles
    assert Path(orchestrator.__file__).resolve().is_relative_to(Path(tree).resolve())
    stored = {}
    for form, files in (("text", (JEV / "new.jsonl", JEV / "full.jsonl")), ("alone", (ALONE,))):
        for f in files:
            for s in lines(f):
                stored[form, s["artifact"]] = {v.get("question"): v for v in s["votes"]}
    now, rows, panels = {}, [], {}

    def answer(persona, code, domain, question=None, **kw):
        v = now[question]
        return v["vote"], v["reasoning"], v["tokens_in"], v["tokens_out"], kw["provider"], kw["model"]
    orchestrator._call_agent = answer
    for j in json.loads(Path(jobs).read_text(encoding="utf-8")):
        if j["panel"] not in panels:
            seats = load_profiles(Path(j["panel"])); panels[j["panel"]] = home / Path(j["panel"]).name
            for s in seats:
                s.weights = {d: DomainWeight(*map(float, WEIGHTS[omega])) for d in ("LOGIC", "SECURITY", "PERFORMANCE")}
            save_profiles(panels[j["panel"]], seats)
        now.clear(); now.update(stored[j["form"], j["id"]])
        r = orchestrator.run_review(j["code"], j["domain"], panels[j["panel"]], verbose=False, input_label="Patch under review (unified diff)", aggregate="logodds", log_path=home / "empty.jsonl")
        s = session_dict(r, j["id"]); assert all(v["omega"] == round(WEIGHTS[omega][0] / sum(WEIGHTS[omega]), 4) for v in s["votes"])
        rows.append([s["decision"], s["confidence"], s["sprt_lambda"], s["normalised_score"], s.get("mean_logodds"), len(s["votes"]), s["sprt_fired"]])
    Path(out).write_text(json.dumps(rows), encoding="utf-8")


def main(python):
    import numpy as np
    sys.path[:0] = [str(JEV), str(HERE)]
    import recompute116 as Q
    import scope as S
    Z, d, pj, tau, m = S.Z, S.Z["d"], S.Z["pj"], S.Z["tau"], S.Z["r_now"].mean(1); drop = dict(zip(Z["id"].tolist(), Z["drop"].tolist())); jobs = []
    panels = dict(zip(Q.SRC, ("blender", "krita", "cataclysm", "rdb", "ddb", "pp")))
    for p, (folder, clean, n, _) in Q.SRC.items():
        for x in [x for x in lines(EXP / folder / "items.jsonl") if x["kind"] == "defective"] + lines(EXP / clean / "clean_items.jsonl")[:n]:
            jobs.append({"id": x["id"], "code": x["code"], "domain": x["domain"], "form": "alone" if drop[x["id"]] else "text", "panel": str(JEV / f"panel116_{panels[p]}.json")})
    order = {i: k for k, i in enumerate(Z["id"].tolist())}; jobs.sort(key=lambda j: order[j["id"]]); assert [j["id"] for j in jobs] == Z["id"].tolist()
    tmp = Path(tempfile.mkdtemp(prefix="replay-")); (tmp / "jobs.json").write_text(json.dumps(jobs), encoding="utf-8"); old = tmp / "before"; old.mkdir()
    with subprocess.Popen(["git", "-C", str(ROOT), "archive", BEFORE, "warf"], stdout=subprocess.PIPE) as git:
        subprocess.run(["tar", "-x", "-C", str(old)], stdin=git.stdout, check=True)
    assert "mean_logodds" not in (old / "warf" / "logger.py").read_text(encoding="utf-8")
    runs = [subprocess.Popen([python, "-B", __file__, "run", str(t), str(tmp / "jobs.json"), w, str(tmp / f"{n}{w}.json")]) for w in WEIGHTS for n, t in (("old", old), ("new", ROOT))]
    assert all([r.wait() == 0 for r in runs])
    got = {(n, w): json.loads((tmp / f"{n}{w}.json").read_text()) for n in ("old", "new") for w in WEIGHTS}; A, B = got["old", "0.50"], got["new", "0.50"]; say = S.say; S.out.clear()
    say(f"{len(B)} changes, three seats on Jev 1.16, no labels (ω 0.50); before is {BEFORE}")
    say(f"  verdict, Λ and score different from before: {sum(a[:1] + a[2:4] != b[:1] + b[2:4] for a, b in zip(A, B))}; seats asked: {sorted({b[5] for b in B})}; verdicts right {100 * np.mean([(b[0] == 'REJECT') == x for b, x in zip(B, d)]):.2f}%")
    high, low = S.level(m, S.capped(Z["r_now"]).sum(1) - tau, tau); want = np.where(high, "HIGH", np.where(low, "LOW", "MEDIUM")); lev = np.array([b[1] for b in B])
    say(f"  levels different from the rule that was measured (scope.py): {int((want != lev).sum())}; the logged mean differs from the mean of the answers by at most {max(abs(b[4] - x) for b, x in zip(B, m)):.5f}; sprt_fired: {sum(b[6] for b in B)}")
    rej = np.array([b[0] == "REJECT" for b in B])
    for name, rows in (("before", A), ("the changed code", B)):
        lev = np.array([r[1] for r in rows]); say(f"\n  {name}: share of the changes, right verdicts with half defects (per project), and per 1,000 changes of which 20 are defects")
        for v in ("LOW", "MEDIUM", "HIGH"):
            g = lev == v
            if g.any():
                q = [20 * (g & rej)[d].mean(), 980 * (g & rej)[~d].mean(), 980 * (g & ~rej)[~d].mean(), 20 * (g & ~rej)[d].mean()]; each = " ".join(f"{100 * (rej == d)[g & (pj == j)].mean():.0f}" for j in range(6))
                say(f"    {v:6s} {100 * g.mean():3.0f}%  {100 * (rej == d)[g].mean():.1f}% ({each})  REJECT {q[0]:4.1f} defects, {q[1]:3.0f} clean; APPROVE {q[2]:3.0f} clean, {q[3]:.2f} defects")
            else:
                say(f"    {v:6s}   0%")
    say("\nA few labels have raised the weights, no seat is calibrated yet: before, Λ of the capped evidence could cross a boundary")
    for w in WEIGHTS:
        A, B = got["old", w], got["new", w]; text = []
        for name, rows in (("before", A), ("now", B)):
            dec, lev = np.array([r[0] for r in rows]), np.array([r[1] for r in rows]); part = []
            for verdict in ("REJECT", "APPROVE"):
                g = (lev == "HIGH") & (dec == verdict); part.append(f"{verdict} HIGH {g.sum():4d}" + (f" ({100 * ((dec == 'REJECT') == d)[g].mean():.0f}% right)" if g.any() else ""))
            text.append(f"{name}: {', '.join(part)}, stopped early {sum(r[5] < 3 for r in rows)}")
        say(f"  ω {w}: verdicts different {sum(a[0] != b[0] for a, b in zip(A, B))}, Λ {sum(a[2] != b[2] for a, b in zip(A, B))}, levels not as without labels {sum(b[1] != x for b, x in zip(B, want))} | {' | '.join(text)}")
    (HERE / "replay.log").write_bytes(("\n".join(S.out) + "\n").encode("utf-8"))


if __name__ == "__main__":
    run(*sys.argv[2:]) if sys.argv[1:2] == ["run"] else main(*sys.argv[1:])
