"""Jev on one frozen project of the large test (README.md "The arms"). Every change gets PANEL3's three seats through
WaRF's run_review (logodds, every seat asked, an empty calibration log, the project's context), then the two BOUNDARY
readings MULTI adds: the old code of its hunks ("Code under review", none for a new file) and the reversed diff (the
stored input label). Stops at the first HTTP 402 (no credit) and says so; resumes.

    python run_jev.py <name>      # writes ../big-<name>/sessions.jsonl and views.jsonl"""
import importlib.util
import json
import os
import sys
import tempfile
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

os.environ["WARF_HOME"] = tempfile.mkdtemp(prefix="warf-big-")
HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP.parent)); sys.path.insert(0, str(EXP / "jev-regions")); sys.path.insert(0, str(EXP / "jev-forms"))
sys.path.insert(0, str(EXP / "confirm-set" / "jev-learned"))
from warf.calibration import p_reject_from_text  # noqa: E402
from warf.logger import session_dict  # noqa: E402
from warf.orchestrator import run_review  # noqa: E402
from warf.providers import get_provider, resolve_model  # noqa: E402
from warf.state import load_profiles, save_profiles  # noqa: E402
from regions import split_regions  # noqa: E402
from variants import reverse  # noqa: E402
from run_learned import INPUT_LABEL  # noqa: E402

HEAD = "\n\nDefects found in this project's past changes (from labelled reviews):\n"


def context_of(folder, name):
    return ((folder / f"{name}_context.md").read_text(encoding="utf-8").strip() + HEAD
            + (folder / "defect_profile.md").read_text(encoding="utf-8").strip())


def message(domain, context, label, code):
    """orchestrator._call_agent's user message for a decision seat (no commit context)."""
    return f"Domain: {domain}\n\nProject context:\n{context}\n\n{label}:\n```\n{code}\n```"


def main(name):
    if not os.environ.get("TYPESAFE_API_KEY"):
        sys.exit("TYPESAFE_API_KEY is not set")
    folder = EXP / f"big-{name}"
    spec = importlib.util.spec_from_file_location(f"panel_{name}", folder / "panel.py")
    panel = importlib.util.module_from_spec(spec); spec.loader.exec_module(panel)
    seats = panel.panel3()
    assert [s.name for s in seats] == ["BOUNDARY", "LOCATE", "CHECKLIST"]
    prof = folder / "panel3.json"
    save_profiles(prof, seats)
    context = context_of(folder, name)
    empty = Path(tempfile.mkdtemp()) / "empty.jsonl"
    items = [json.loads(l) for l in (folder / "items.jsonl").open(encoding="utf-8")]
    boundary = {p.name: p for p in load_profiles(EXP / "pooled-dev" / "history" / "profiles" / "uniform.json",
                                                  reconcile=False)}["BOUNDARY"]
    model, backend = resolve_model("jev", boundary.model), get_provider("jev")
    s_out, v_out = folder / "sessions.jsonl", folder / "views.jsonl"
    done_s = {json.loads(l)["artifact"] for l in s_out.open(encoding="utf-8")} if s_out.exists() else set()
    done_v = {(json.loads(l)["id"], json.loads(l)["view"]) for l in v_out.open(encoding="utf-8")} if v_out.exists() else set()
    jobs = []
    for it in items:
        if it["id"] not in done_s:
            jobs.append(("PANEL3", it, None))
        old, _ = split_regions(it["code"])
        if old.strip() and (it["id"], "OLD") not in done_v:
            jobs.append(("OLD", it, message(it["domain"], context, "Code under review", old)))
        if (it["id"], "REV") not in done_v:
            jobs.append(("REV", it, message(it["domain"], context, INPUT_LABEL, reverse(it["code"]))))
    print(f"{name}: {len(jobs)} jobs ({len(done_s)} reviews and {len(done_v)} readings done)", flush=True)
    lock, stop, n, tokens, errs = threading.Lock(), threading.Event(), [0], [0], [0]

    def run(job):
        kind, it, msg = job
        if stop.is_set():
            return
        try:
            if kind == "PANEL3":
                res = run_review(it["code"], it["domain"], prof, verbose=False, input_label=INPUT_LABEL,
                                 context=context, aggregate="logodds", log_path=empty, no_early_stop=True)
                if len(res.votes) != 3 or any(v.vote not in (1, -1) or v.p_reject is None for v in res.votes):
                    raise RuntimeError(f"incomplete review: {[(v.agent_name, v.vote, v.p_reject) for v in res.votes]}")
                rec = session_dict(res, it["id"]); rec["artifact"], rec["kind"] = it["id"], it["kind"]
                used = sum(v.tokens_in for v in res.votes)
                line, path = json.dumps(rec, ensure_ascii=False), s_out
            else:
                c = backend.complete(system=boundary.persona, user=msg, model=model)
                p = p_reject_from_text(c.text)
                if p is None:
                    raise RuntimeError(f"unreadable answer: {c.text[:120]}")
                used = c.tokens_in
                line, path = json.dumps({"id": it["id"], "view": kind, "p_reject": p, "tokens_in": used}), v_out
        except Exception as exc:          # noqa: BLE001  (counted; a 402 stops the run; retried on resume)
            with lock:
                errs[0] += 1
                if "HTTP 402" in str(exc):
                    stop.set()
                print(f"  error {kind} {it['id']}: {str(exc)[:160]}", flush=True)
            return
        with lock:
            n[0] += 1; tokens[0] += used
            with path.open("a", encoding="utf-8") as f:
                f.write(line + "\n")
            if n[0] % 500 == 0:
                print(f"  {n[0]} jobs, input tokens {tokens[0]}", flush=True)

    with ThreadPoolExecutor(6) as ex:
        list(ex.map(run, jobs))
    print(("STOPPED: HTTP 402 (no credit). " if stop.is_set() else "") +
          f"done: {n[0]} jobs, input tokens {tokens[0]} (about ${tokens[0] * 4.2e-8:.2f}), errors {errs[0]}", flush=True)


if __name__ == "__main__":
    main(sys.argv[1])
