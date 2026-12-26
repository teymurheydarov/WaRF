"""The calls of README.md: BOUNDARY (jev-1.13, its verdict question) on
    USE, DEF  the cross-file seats of probe A (a_inputs.jsonl; label "Code under review"),
    ONE       probe A's one-Jev baseline (a_inputs.jsonl; label "Patch under review (unified diff)", as V0),
    MUT       probe B's mutants (b_inputs.jsonl; the stored input's label, as V0).
WaRF's message for a decision seat, each project's context as its stored run (../jev-regions/run_regions.PROJECTS),
as ../2026-12-15_jev-exploration/run_jev.py asks. Resumable; an unreadable answer is not written and is asked
again on the next pass. Stops at the first HTTP 402 (no credit), and before a call once this round's input tokens
pass $0.40 at $0.042 per million.

    python run_jev.py --views USE,DEF,ONE,MUT [--limit N]      # writes answers.jsonl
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

WARF_TMP = tempfile.mkdtemp(prefix="warf-seats-")
HERE = Path(__file__).resolve().parent
EXP = HERE.parent
for p in (EXP.parent, EXP / "jev-regions", EXP / "confirm-set" / "jev-learned"):
    sys.path.insert(0, str(p))
from warf.calibration import p_reject_from_text  # noqa: E402
from warf.providers import get_provider, resolve_model  # noqa: E402
from warf.state import load_profiles, persona_hash  # noqa: E402
from run_regions import PROJECTS  # noqa: E402
from run_learned import INPUT_LABEL  # noqa: E402  ("Patch under review (unified diff)", V0's label)

# run_learned imports ../laya-five/run_five.py, which points WARF_HOME at that folder; point it at a temporary
# folder again (the calls below write nothing there either way)
os.environ["WARF_HOME"] = WARF_TMP

OUT = HERE / "answers.jsonl"
CODE_LABEL = "Code under review"      # WaRF's label for code that is not a diff (orchestrator._call_agent's default)
PRICE, BUDGET = 4.2e-8, 0.40


def message(domain, context, code, label):
    """orchestrator._call_agent's user message for a decision seat (no commit context)."""
    return f"Domain: {domain}\n\nProject context:\n{context}\n\n{label}:\n```\n{code}\n```"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--views", default="USE,DEF,ONE,MUT")
    ap.add_argument("--limit", type=int, default=0, help="at most N changes per view")
    a = ap.parse_args()
    if not os.environ.get("TYPESAFE_API_KEY"):
        sys.exit("TYPESAFE_API_KEY is not set")
    views = a.views.split(",")
    boundary = {p.name: p for p in load_profiles(EXP / "pooled-dev" / "history" / "profiles" / "uniform.json",
                                                  reconcile=False)}["BOUNDARY"]
    assert boundary.model == "jev-1.13"
    model, backend = resolve_model("jev", boundary.model), get_provider("jev")
    print(f"seat BOUNDARY, model {boundary.model} -> {model}, persona {persona_hash(boundary.persona)}, "
          f"WARF_HOME {os.environ['WARF_HOME']}", flush=True)
    ctx = {k: f() for k, (_, f) in PROJECTS.items()}
    a_rows = [json.loads(l) for l in (HERE / "a_inputs.jsonl").open(encoding="utf-8")]
    b_rows = [json.loads(l) for l in (HERE / "b_inputs.jsonl").open(encoding="utf-8")]
    done, spent = set(), [0]
    if OUT.exists():
        for l in OUT.open(encoding="utf-8"):
            r = json.loads(l); done.add((r["id"], r["view"])); spent[0] += r["tokens_in"]
    jobs = []
    for v in views:
        if v in ("USE", "DEF", "ONE"):
            todo = [(r, r[v], CODE_LABEL if v != "ONE" else INPUT_LABEL) for r in a_rows if r.get(v)]
        elif v == "MUT":
            todo = [(r, r["MUT"], INPUT_LABEL) for r in b_rows if r.get("MUT")]
        else:
            sys.exit(f"unknown view {v}")
        if a.limit:
            todo = todo[:a.limit]
        jobs += [(r, v, code, label) for r, code, label in todo if (r["id"], v) not in done]
    print(f"{len(jobs)} calls to make ({len(done)} done, input tokens so far {spent[0]})", flush=True)
    lock, stop, n, tokens, errs = threading.Lock(), threading.Event(), [0], [0], [0]

    def call(job):
        r, v, code, label = job
        if stop.is_set():
            return
        with lock:
            if (spent[0] + tokens[0]) * PRICE > BUDGET:
                stop.set(); print(f"STOP: the round passed ${BUDGET:.2f}", flush=True); return
        try:
            c = backend.complete(system=boundary.persona, user=message(r["domain"], ctx[r["project"]], code, label),
                                 model=model)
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
                                    "tokens_in": c.tokens_in, "at": time.strftime("%Y-%m-%d %H:%M:%S")}) + "\n")
            if n[0] % 100 == 0:
                print(f"  {n[0]} answers, input tokens {tokens[0]}", flush=True)

    with ThreadPoolExecutor(6) as ex:
        list(ex.map(call, jobs))
    print(("STOPPED: HTTP 402 (no credit). " if stop.is_set() and errs[0] else "") +
          f"done: {n[0]} calls, input tokens {tokens[0]} (about ${tokens[0] * PRICE:.3f}; round so far "
          f"${(spent[0] + tokens[0]) * PRICE:.3f}), errors {errs[0]}", flush=True)


if __name__ == "__main__":
    main()
