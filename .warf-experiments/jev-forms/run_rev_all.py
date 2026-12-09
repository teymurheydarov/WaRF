"""H (README.md): BOUNDARY on the reversed diff of every stored change, as probe F asked it (run_probe.py's message,
model and context); the 300 probe changes reuse their F answers. Stops at the first HTTP 402.

    python run_rev_all.py      # resumes; writes rev_answers.jsonl"""
import json
import os
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run_probe as RP  # noqa: E402  (message(), the contexts, the BOUNDARY profile)

OUT = HERE / "rev_answers.jsonl"


def main():
    if not os.environ.get("TYPESAFE_API_KEY"):
        sys.exit("TYPESAFE_API_KEY is not set")
    boundary = {p.name: p for p in RP.load_profiles(RP.EXP / "pooled-dev" / "history" / "profiles" / "uniform.json",
                                                     reconcile=False)}["BOUNDARY"]
    model, backend = RP.resolve_model("jev", boundary.model), RP.get_provider("jev")
    ctx = {k: f() for k, (_, f) in RP.PROJECTS.items()}
    done = set()
    for f in (RP.OUT, OUT):
        if f.exists():
            for l in f.open(encoding="utf-8"):
                r = json.loads(l)
                if r.get("view", "REV") == "REV":
                    done.add(r["id"])
    jobs = [r for r in (json.loads(l) for l in (HERE / "rev_all.jsonl").open(encoding="utf-8")) if r["id"] not in done]
    print(f"{len(jobs)} calls to make ({len(done)} done)", flush=True)
    lock, stop, n, tokens, errs = threading.Lock(), threading.Event(), [0], [0], [0]

    def call(r):
        if stop.is_set():
            return
        try:
            c = backend.complete(system=boundary.persona, user=RP.message(r["domain"], ctx[r["project"]], r["REV"]),
                                 model=model)
        except Exception as exc:          # noqa: BLE001
            with lock:
                errs[0] += 1
                if "HTTP 402" in str(exc):
                    stop.set()
                print(f"  error {r['id']}: {str(exc)[:160]}", flush=True)
            return
        p = RP.p_reject_from_text(c.text)
        with lock:
            if p is None:
                errs[0] += 1; return
            n[0] += 1; tokens[0] += c.tokens_in
            with OUT.open("a", encoding="utf-8") as f:
                f.write(json.dumps({"id": r["id"], "project": r["project"], "p_reject": p, "tokens_in": c.tokens_in}) + "\n")

    with ThreadPoolExecutor(6) as ex:
        list(ex.map(call, jobs))
    print(("STOPPED: HTTP 402 (no credit). " if stop.is_set() else "") +
          f"done: {n[0]} calls, input tokens {tokens[0]} (about ${tokens[0] * 4.2e-8:.2f}), errors {errs[0]}", flush=True)


if __name__ == "__main__":
    main()
