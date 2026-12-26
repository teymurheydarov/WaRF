"""The calls of README.md part 2: BOUNDARY (jev-1.13, the verdict question) on
    HUNK  each hunk of a multi-hunk sample change alone (inputs.jsonl "HUNKS"),
    J     the change with other-file code inside its diff (inputs.jsonl "J"),
    R     the unchanged stored input (control 2, reproduction).
WaRF's message for a decision seat, each project's context as its stored run, the stored input label, as
../jev-forms/run_probe.py asks. Resumable; an unreadable answer is not written and is asked again on the next pass.
Stops at the first HTTP 402 (no credit) and says so.

    python run_jev.py --views R,HUNK,J [--limit N]      # writes answers.jsonl
"""
import argparse
import json
import os
import sys
import tempfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

os.environ.setdefault("WARF_HOME", tempfile.mkdtemp(prefix="warf-explore-"))
HERE = Path(__file__).resolve().parent
EXP = HERE.parent
for p in (EXP.parent, EXP / "jev-regions", EXP / "confirm-set" / "jev-learned", EXP / "jev-forms"):
    sys.path.insert(0, str(p))
from warf.calibration import p_reject_from_text  # noqa: E402
from warf.providers import get_provider, resolve_model  # noqa: E402
from warf.state import load_profiles, persona_hash  # noqa: E402
from run_regions import PROJECTS  # noqa: E402
from run_probe import message  # noqa: E402  (orchestrator._call_agent's user message for a decision seat)

OUT = HERE / "answers.jsonl"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--views", default="R,HUNK,J")
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()
    if not os.environ.get("TYPESAFE_API_KEY"):
        sys.exit("TYPESAFE_API_KEY is not set")
    views = a.views.split(",")
    boundary = {p.name: p for p in load_profiles(EXP / "pooled-dev" / "history" / "profiles" / "uniform.json",
                                                  reconcile=False)}["BOUNDARY"]
    assert boundary.model == "jev-1.13"
    model, backend = resolve_model("jev", boundary.model), get_provider("jev")
    print(f"seat BOUNDARY, model {boundary.model} -> {model}, persona {persona_hash(boundary.persona)}", flush=True)
    ctx = {k: f() for k, (_, f) in PROJECTS.items()}
    items = {}
    for k, (path, _) in PROJECTS.items():
        for l in path.open(encoding="utf-8"):
            it = json.loads(l); items[it["id"]] = it
    rows = [json.loads(l) for l in (HERE / "inputs.jsonl").open(encoding="utf-8")]
    if a.limit:
        rows = rows[:a.limit]
    done = set()
    if OUT.exists():
        for l in OUT.open(encoding="utf-8"):
            r = json.loads(l); done.add((r["id"], r["view"], r["hunk"]))
    jobs = []
    for r in rows:
        for v in views:
            if v == "R":
                todo = [(None, items[r["id"]]["code"])]
            elif v == "HUNK":
                todo = list(enumerate(r.get("HUNKS") or []))
            elif v == "J":
                todo = [(None, r["J"])] if r.get("J") else []
            else:
                sys.exit(f"unknown view {v}")
            jobs += [(r, v, k, code) for k, code in todo if (r["id"], v, k) not in done]
    print(f"{len(jobs)} calls to make ({len(done)} done)", flush=True)
    lock, stop, n, tokens, errs = threading.Lock(), threading.Event(), [0], [0], [0]

    def call(job):
        r, v, k, code = job
        if stop.is_set():
            return
        try:
            c = backend.complete(system=boundary.persona, user=message(r["domain"], ctx[r["project"]], code),
                                 model=model)
        except Exception as exc:          # noqa: BLE001  (counted; a 402 stops the run)
            with lock:
                errs[0] += 1
                if "HTTP 402" in str(exc):
                    stop.set()
                print(f"  error {r['id']} {v} {k}: {str(exc)[:160]}", flush=True)
            return
        p = p_reject_from_text(c.text)
        with lock:
            if p is None:
                errs[0] += 1; print(f"  unreadable {r['id']} {v} {k}: {c.text[:120]}", flush=True); return
            n[0] += 1; tokens[0] += c.tokens_in
            with OUT.open("a", encoding="utf-8") as f:
                f.write(json.dumps({"id": r["id"], "project": r["project"], "view": v, "hunk": k, "p_reject": p,
                                    "tokens_in": c.tokens_in, "at": time.strftime("%Y-%m-%d %H:%M:%S")}) + "\n")
            if n[0] % 100 == 0:
                print(f"  {n[0]} answers, input tokens {tokens[0]}", flush=True)

    with ThreadPoolExecutor(6) as ex:
        list(ex.map(call, jobs))
    print(("STOPPED: HTTP 402 (no credit). " if stop.is_set() else "") +
          f"done: {n[0]} calls, input tokens {tokens[0]} (about ${tokens[0] * 4.2e-8:.3f}), errors {errs[0]}",
          flush=True)


if __name__ == "__main__":
    main()
