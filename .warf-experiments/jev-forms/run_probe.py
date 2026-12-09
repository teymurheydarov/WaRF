"""Probes C, D and E (README.md): BOUNDARY (jev-1.13, verdict) on the 300 sample changes, on each rewritten input
(V1-V4 where it applies, PLACEBO where it exists) and on the original input with the project's types as code (E).
WaRF's message format for a decision seat, each project's context as its stored run, the stored input label.
Stops at the first HTTP 402 (no credit) and says so.

    python run_probe.py [--views V1,V2,...] [--limit N]      # resumes; writes probe.jsonl"""
import argparse
import json
import os
import sys
import tempfile
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

os.environ.setdefault("WARF_HOME", tempfile.mkdtemp(prefix="warf-forms-"))
HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP.parent)); sys.path.insert(0, str(EXP / "jev-regions"))
sys.path.insert(0, str(EXP / "confirm-set" / "jev-learned"))
from warf.calibration import p_reject_from_text  # noqa: E402
from warf.providers import get_provider, resolve_model  # noqa: E402
from warf.state import load_profiles  # noqa: E402
from run_regions import PROJECTS  # noqa: E402  (each project's items and context, as its stored run)
from run_learned import INPUT_LABEL  # noqa: E402

OUT = HERE / "probe.jsonl"
VIEWS = ("V1", "V2", "V3", "V4", "PLACEBO", "E")
CODE_HEAD = "\n\nDeclarations from this project's most included headers (code):\n```cpp\n"


def message(domain, context, code):
    """orchestrator._call_agent's user message for a decision seat (no commit context)."""
    return f"Domain: {domain}\n\nProject context:\n{context}\n\n{INPUT_LABEL}:\n```\n{code}\n```"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--views", default=",".join(VIEWS))
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()
    if not os.environ.get("TYPESAFE_API_KEY"):
        sys.exit("TYPESAFE_API_KEY is not set")
    views = a.views.split(",")
    boundary = {p.name: p for p in load_profiles(EXP / "pooled-dev" / "history" / "profiles" / "uniform.json",
                                                  reconcile=False)}["BOUNDARY"]
    assert boundary.model == "jev-1.13"
    model, backend = resolve_model("jev", boundary.model), get_provider("jev")
    ctx = {k: f() for k, (_, f) in PROJECTS.items()}
    code_ctx = {k: (HERE / f"code_context_{k}.txt").read_text(encoding="utf-8").strip() for k in ctx
                if (HERE / f"code_context_{k}.txt").exists()}
    items = {}
    for k, (path, _) in PROJECTS.items():
        for l in path.open(encoding="utf-8"):
            it = json.loads(l); items[it["id"]] = it
    rows = [json.loads(l) for l in (HERE / "sample.jsonl").open(encoding="utf-8")]
    if (HERE / "callers.jsonl").exists():          # probe G's inputs (callers.py), added before any G call
        g = {json.loads(l)["id"]: json.loads(l)["G"] for l in (HERE / "callers.jsonl").open(encoding="utf-8")}
        for r in rows:
            r["G"] = g.get(r["id"])
    if a.limit:
        rows = rows[:a.limit]
    done = set()
    if OUT.exists():
        for l in OUT.open(encoding="utf-8"):
            r = json.loads(l); done.add((r["id"], r["view"]))
    jobs = []
    for r in rows:
        for v in views:
            if (r["id"], v) in done:
                continue
            if v == "E":
                if r["project"] not in code_ctx:
                    sys.exit(f"code_context_{r['project']}.txt is missing (run code_context.py)")
                jobs.append((r, v, items[r["id"]]["code"], ctx[r["project"]] + CODE_HEAD + code_ctx[r["project"]] + "\n```"))
            elif r.get(v):
                jobs.append((r, v, r[v], ctx[r["project"]]))
    print(f"{len(jobs)} calls to make ({len(done)} done)", flush=True)
    lock, stop, n, tokens, errs = threading.Lock(), threading.Event(), [0], [0], [0]

    def call(job):
        r, v, code, context = job
        if stop.is_set():
            return
        try:
            c = backend.complete(system=boundary.persona, user=message(r["domain"], context, code), model=model)
        except Exception as exc:          # noqa: BLE001  (counted; a 402 stops the run)
            with lock:
                errs[0] += 1
                if "HTTP 402" in str(exc):
                    stop.set()
                print(f"  error {r['id']} {v}: {str(exc)[:160]}", flush=True)
            return
        p = p_reject_from_text(c.text)
        with lock:
            if p is None:
                errs[0] += 1; print(f"  unreadable {r['id']} {v}: {c.text[:120]}", flush=True); return
            n[0] += 1; tokens[0] += c.tokens_in
            with OUT.open("a", encoding="utf-8") as f:
                f.write(json.dumps({"id": r["id"], "project": r["project"], "view": v, "p_reject": p,
                                    "tokens_in": c.tokens_in}) + "\n")

    with ThreadPoolExecutor(6) as ex:
        list(ex.map(call, jobs))
    print(("STOPPED: HTTP 402 (no credit). " if stop.is_set() else "") +
          f"done: {n[0]} calls, input tokens {tokens[0]} (about ${tokens[0] * 4.2e-8:.2f}), errors {errs[0]}", flush=True)


if __name__ == "__main__":
    main()
