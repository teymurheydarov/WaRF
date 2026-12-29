"""PANEL3 on Jev 1.16 with the diff alone, without WaRF's "full function context" (README.md). Prints no vote and no accuracy.

    python run_alone.py dry [N]   # no call: the requests of all changes (or N per project) in both forms -> dry.json
    python run_alone.py probe     # 600 reviews with the diff alone -> new.jsonl, 60 with the ordinary input -> again.jsonl
    python run_alone.py full      # the other changes that have a function context -> new.jsonl; resumes
                                  # (a folder as last argument: writes there instead, for rehearse.py)

Changes, contexts, panels and WaRF's code are those of the stored answers (../2026-12-25_jev-1.16/run116.py and its frozen/)."""
import json
import os
import random
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / "2026-12-25_jev-1.16"
sys.dont_write_bytecode = True
sys.path.insert(0, str(OLD))
import run116 as R  # noqa: E402  (loads the frozen WaRF and sets a temporary WARF_HOME)
from warf.context_extractor import _HEADER, _SEPARATOR  # noqa: E402

MODEL, BUILD, PRICE, SEED = R.NEW, "typesafe/jev-1.16-20261216", 2.1e-8, 20261229
CAP = {"probe": .20, "full": 1.60}             # dollars, for all calls of a mode together
SEATS = ("BOUNDARY", "LOCATE", "CHECKLIST")


def project(p):
    """(the 2 n changes of the natural mix, the project context, the panel file on 1.16), as run116.project without its writing."""
    d, c, n = R.SRC[p]
    items = [x for x in R.lines(R.EXP / d / "items.jsonl") if x["kind"] == "defective"] + R.lines(R.EXP / c / "clean_items.jsonl")[:n]
    assert len(items) == 2 * n == len({x["id"] for x in items})
    context = R.RP.RJ.context_of(R.EXP / d, p) if d.startswith("big-") else R.RH.SETS[p]()[2]
    panel = OLD / f"panel116_{p}.json"
    assert [(s.name, s.model) for s in R.load_profiles(panel, reconcile=False)] == [(s, MODEL) for s in SEATS]
    return items, context, panel


def alone(it):
    """The change without its function context, or None if it has none (then its stored answers already are those of the diff alone)."""
    diff, sep, rest = it["code"].partition(_SEPARATOR)
    assert not sep or rest.startswith(_HEADER)
    return {**it, "code": diff} if sep else None


def queues():
    """(probe, rest): jobs (form, project, change, context, panel). Probe: 50 defects and 50 clean changes per project among those with a
    function context, the first 5 of each also with the ordinary input."""
    probe, rest = [], []
    for p in R.SRC:
        items, context, panel = project(p)
        rnd, first = random.Random(f"{SEED}{p}"), set()
        for k in (True, False):
            six = rnd.sample([x for x in items if (x["kind"] == "defective") == k and alone(x)], 50)
            first |= {x["id"] for x in six}
            probe += [("alone", p, alone(x), context, panel) for x in six] + [("again", p, x, context, panel) for x in six[:5]]
        rest += [("alone", p, alone(x), context, panel) for x in items if alone(x) and x["id"] not in first]
    random.Random(SEED).shuffle(probe); random.Random(SEED + 1).shuffle(rest)
    assert len(probe) == 660 and len(rest) == 5936, (len(probe), len(rest))
    return probe, rest


def capture():
    """Replaces the sending of a request by a fake answer; returns the list that collects the requests."""
    sent = []

    def fake(self, request, timeout):
        q = json.loads(request.data); sent.append(q)
        return {"model": q["model"], "usage": {}, "answers": {i: {"choice": list(x["criteria"])[0], "probabilities": {
            k: 1 / len(x["criteria"]) for k in x["criteria"]}} for i, x in q["questions"].items()}}
    R.WP.SystemOneProvider._post = fake
    return sent


def seat(q):
    c = next(iter(q["questions"].values()))["criteria"]
    return "LOCATE" if "NONE" in c else "CHECKLIST" if "YES" in c else "BOUNDARY"


def dry(limit):
    sent, out = capture(), {}
    count = {"changes": 0, "without a context": 0, "equal there": 0, "with a context": 0, "equal except for the context": 0}
    for p in R.SRC:
        items, context, panel = project(p)
        for it in items[:limit] + items[-limit:] if limit else items:
            forms = []
            for x in (it, alone(it)):
                if x:
                    sent.clear(); R.review(x, context, panel)
                    forms.append(sorted((seat(q), json.dumps(q, ensure_ascii=False)) for q in sent))
            count["changes"] += 1
            if len(forms) == 1:
                count["without a context"] += 1
                sent.clear(); R.review({**it, "code": it["code"].partition(_SEPARATOR)[0]}, context, panel)
                count["equal there"] += sorted((seat(q), json.dumps(q, ensure_ascii=False)) for q in sent) == forms[0]
            else:
                count["with a context"] += 1
                block = json.dumps(it["code"][len(alone(it)["code"]):], ensure_ascii=False)[1:-1]
                count["equal except for the context"] += sorted((s, t.replace(block, "", 1)) for s, t in forms[0]) == forms[1]
            out[it["id"]] = [[[sum(s == n for s, _ in f), sum(len(t) for s, t in f if s == n)] for n in SEATS] for f in forms]
    print(json.dumps(count, indent=1))
    (HERE / "dry.json").write_text(json.dumps({"count": count, "requests and characters per seat, with the context and alone": out}), encoding="utf-8")
    if count["equal there"] != count["without a context"] or count["equal except for the context"] != count["with a context"]:
        raise SystemExit("dry run FAILED")
    print("dry run PASS")


def ask(mode, folder):
    if not os.environ.get("TYPESAFE_API_KEY"):
        sys.exit("TYPESAFE_API_KEY is not set")
    probe, rest = queues()
    out, use_file = {"alone": folder / "new.jsonl", "again": folder / "again.jsonl"}, folder / "usage.jsonl"
    done = {f: {x["artifact"] for x in R.lines(q)} if q.exists() else set() for f, q in out.items()}
    if mode == "full" and not (done["alone"] >= {j[2]["id"] for j in probe} and (folder / "gates.json").exists() and json.loads((folder / "gates.json").read_text())["pass"]):
        sys.exit("the probe is not complete or did not pass its gates")
    before = sum(u["spent"] for u in R.lines(use_file) if u["mode"] == mode) if use_file.exists() else 0.0
    jobs = [j for j in (probe if mode == "probe" else rest) if j[2]["id"] not in done[j[0]]]
    print(f"{mode}: {len(jobs)} reviews to run, ${before:.3f} spent, limit ${CAP[mode]}", flush=True)
    lock, stop, use, n, errs = threading.Lock(), threading.Event(), {"requests": 0, "tokens": 0, "spent": 0.0, "without cost": 0}, [0], []
    post = R.WP.SystemOneProvider._post

    def counted(self, request, timeout):
        assert json.loads(request.data)["model"] == MODEL
        body = post(self, request, timeout); u = body.get("usage") or {}
        t, c = int(u.get("input_tokens") or 0), u.get("cost")
        with lock:
            use["requests"] += 1; use["tokens"] += t; use["without cost"] += not isinstance(c, (int, float))
            use["spent"] += c if isinstance(c, (int, float)) else t * PRICE
            if before + use["spent"] > CAP[mode] or body.get("model") != BUILD:        # too expensive, or another build of Jev answers
                stop.set()
        return body
    R.WP.SystemOneProvider._post = counted

    def run(job):
        form, p, it, context, panel = job
        if stop.is_set():
            return
        try:
            rec = {**R.session_dict(R.review(it, context, panel), it["id"]), "artifact": it["id"], "project": p}     # no label in the record
        except Exception as exc:          # noqa: BLE001  (counted; retried on resume)
            with lock:
                errs.append([form, it["id"]]); print(f"  error {form} {it['id']}: {str(exc)[:200]}", flush=True)
                if "HTTP 402" in str(exc) or (len(errs) >= 20 and len(errs) > n[0]):     # no credit, or nothing works
                    stop.set()
            return
        with lock:
            n[0] += 1
            with out[form].open("a", encoding="utf-8") as f:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            if n[0] % 500 == 0:
                print(f"  {n[0]} reviews, ${before + use['spent']:.3f}", flush=True)
    try:
        with ThreadPoolExecutor(6) as ex:
            list(ex.map(run, jobs))
    finally:
        with use_file.open("a", encoding="utf-8") as f:
            f.write(json.dumps({"mode": mode, **use, "reviews": n[0], "errors": errs, "stopped": stop.is_set()}) + "\n")
    print(f"{'STOPPED. ' if stop.is_set() else ''}{n[0]} reviews done, {len(errs)} errors, ${before + use['spent']:.4f}", flush=True)
    if errs or stop.is_set():
        raise SystemExit(1)


if __name__ == "__main__":
    more = sys.argv[2:]
    dry(int(more[0]) if more else 0) if sys.argv[1] == "dry" else ask({"probe": "probe", "full": "full"}[sys.argv[1]], Path(more[0]) if more else HERE)
