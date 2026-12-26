"""The full run (README.md "Full run"): the natural mix's changes the probe did not ask, on Jev 1.16 -> full.jsonl (resumes).

Everything about a review comes from run116.py, frozen before the probe: panels, contexts, input text, WaRF's code in
frozen/. Prints no vote and no accuracy; the records carry no label. Stops at HTTP 402 or above CAP dollars.

    python run_full.py --count     # the queue only, no call
    python run_full.py"""
import json
import os
import random
import sys
import threading
from concurrent.futures import ThreadPoolExecutor

import run116 as R

CAP, OUT, USE = 2.35, R.HERE / "full.jsonl", R.HERE / "usage_full.jsonl"


def queue():
    asked = {x["artifact"] for x in R.lines(R.HERE / "new.jsonl")}
    J = []
    for p in R.SRC:
        items, context, _, new = R.project(p)
        assert asked >= {x["id"] for x in R.draw(items, p)[0]}
        J += [(p, it, context, new) for it in items if it["id"] not in asked]
    assert len(asked) == 600 and len(J) == 7800 == len({j[1]["id"] for j in J})
    random.Random(R.SEED + 1).shuffle(J)
    return J


def main():
    J = queue()
    done = {x["artifact"] for x in R.lines(OUT)} if OUT.exists() else set()
    J = [j for j in J if j[1]["id"] not in done]
    before = sum(u["spent"] for u in R.lines(USE)) if USE.exists() else 0.0
    R.say(f"{len(J)} reviews to run, {len(done)} done, ${before:.3f} spent")
    if sys.argv[1:] == ["--count"]:
        return
    if not os.environ.get("TYPESAFE_API_KEY"):
        sys.exit("TYPESAFE_API_KEY is not set")
    lock, stop, use, n, errs = threading.Lock(), threading.Event(), {"requests": 0, "tokens": 0, "spent": 0.0}, [0], []
    post = R.WP.SystemOneProvider._post

    def counted(self, request, timeout):
        assert json.loads(request.data)["model"] == R.NEW
        body = post(self, request, timeout); u = body.get("usage") or {}
        t = int(u.get("input_tokens") or 0); c = u.get("cost")
        with lock:
            use["requests"] += 1; use["tokens"] += t
            use["spent"] += c if isinstance(c, (int, float)) else t * 2.1e-8
            if before + use["spent"] > CAP:
                stop.set()
        return body
    R.WP.SystemOneProvider._post = counted

    def run(job):
        p, it, context, panel = job
        if stop.is_set():
            return
        try:
            rec = {**R.session_dict(R.review(it, context, panel), it["id"]), "artifact": it["id"], "project": p}
        except Exception as exc:          # noqa: BLE001  (counted; retried on resume)
            with lock:
                errs.append(it["id"]); R.say(f"  error {it['id']}: {str(exc)[:200]}")
                if "HTTP 402" in str(exc) or (len(errs) >= 20 and len(errs) > n[0]):     # no credit, or nothing works
                    stop.set()
            return
        with lock:
            n[0] += 1
            with OUT.open("a", encoding="utf-8") as f:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            if n[0] % 500 == 0:
                R.say(f"  {n[0]} reviews, ${before + use['spent']:.3f}")
    try:
        with ThreadPoolExecutor(6) as ex:
            list(ex.map(run, J))
    finally:
        with USE.open("a", encoding="utf-8") as f:
            f.write(json.dumps({**use, "reviews": n[0], "errors": errs, "stopped": stop.is_set()}) + "\n")
    R.say(f"{'STOPPED. ' if stop.is_set() else ''}{n[0]} reviews done, {len(errs)} errors, ${before + use['spent']:.4f}")
    if errs or stop.is_set():
        raise SystemExit(1)


if __name__ == "__main__":
    main()
