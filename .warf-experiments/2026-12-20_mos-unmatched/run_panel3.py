"""PANEL3 on Blender items for the MOS-unmatched test: ../big-test/run_jev.py's PANEL3 jobs through the same imports
(panel.py's three seats, the project's context and defect profile, run_review with logodds, every seat asked, an
empty calibration log), with no OLD or REV readings. Stops at the first HTTP 402.

    python run_panel3.py c3        # control C3: 25 stored defects + 25 stored clean (seed 20261222) reviewed again;
                                   # c3_sessions.jsonl, c3.log: every seat's p_reject must equal the stored one
    python run_panel3.py new N     # the first N items of clean_items.jsonl -> sessions_new.jsonl (resumes)
    python run_panel3.py defects   # the 1,000 test defects again (C3 rule) -> sessions_defects.jsonl (resumes)
"""
import filecmp
import importlib.util
import json
import os
import random
import sys
import tempfile
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
BL = EXP / "big-blender"
sys.path.insert(0, str(EXP / "big-test"))
import run_jev as RJ  # noqa: E402  (sets a temporary WARF_HOME before warf is imported)
os.environ["WARF_HOME"] = tempfile.mkdtemp(prefix="warf-mos-")   # never the repository's .warf/
log = []


def say(s=""):
    log.append(s); print(s, flush=True)


def panel():
    spec = importlib.util.spec_from_file_location("panel_blender", BL / "panel.py")
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    seats = mod.panel3()
    assert [s.name for s in seats] == ["BOUNDARY", "LOCATE", "CHECKLIST"]
    prof = HERE / "panel3.json"
    RJ.save_profiles(prof, seats)
    same = filecmp.cmp(prof, BL / "panel3.json", shallow=False)
    say(f"panel3.json {'identical to' if same else 'DIFFERS FROM'} ../big-blender/panel3.json")
    if not same:
        raise SystemExit(1)
    return prof


def review(items, out_path):
    if not os.environ.get("TYPESAFE_API_KEY"):
        sys.exit("TYPESAFE_API_KEY is not set")
    prof, context = panel(), RJ.context_of(BL, "blender")
    empty = Path(tempfile.mkdtemp()) / "empty.jsonl"
    done = {json.loads(l)["artifact"] for l in out_path.open(encoding="utf-8")} if out_path.exists() else set()
    jobs = [it for it in items if it["id"] not in done]
    say(f"{len(jobs)} PANEL3 reviews to run ({len(done)} done)")
    lock, stop, n, tokens, errs = threading.Lock(), threading.Event(), [0], [0], [0]

    def run(it):
        if stop.is_set():
            return
        try:
            res = RJ.run_review(it["code"], it["domain"], prof, verbose=False, input_label=RJ.INPUT_LABEL,
                                context=context, aggregate="logodds", log_path=empty, no_early_stop=True)
            if len(res.votes) != 3 or any(v.vote not in (1, -1) or v.p_reject is None for v in res.votes):
                raise RuntimeError(f"incomplete review: {[(v.agent_name, v.vote, v.p_reject) for v in res.votes]}")
            rec = RJ.session_dict(res, it["id"]); rec["artifact"], rec["kind"] = it["id"], it["kind"]
            used = sum(v.tokens_in for v in res.votes)
        except Exception as exc:          # noqa: BLE001  (counted; a 402 stops the run; retried on resume)
            with lock:
                errs[0] += 1
                if "HTTP 402" in str(exc):
                    stop.set()
                say(f"  error {it['id']}: {str(exc)[:160]}")
            return
        with lock:
            n[0] += 1; tokens[0] += used
            with out_path.open("a", encoding="utf-8") as f:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            if n[0] % 25 == 0:
                say(f"  {n[0]} reviews, input tokens {tokens[0]}")

    with ThreadPoolExecutor(6) as ex:
        list(ex.map(run, jobs))
    say(("STOPPED: HTTP 402 (no credit). " if stop.is_set() else "") +
        f"done: {n[0]} reviews, input tokens {tokens[0]} (about ${tokens[0] * 4.2e-8:.3f}), errors {errs[0]}")
    return errs[0] == 0 and not stop.is_set()


def c3():
    items = [json.loads(l) for l in (BL / "items.jsonl").open(encoding="utf-8")]
    rng = random.Random(20261222)
    pick = rng.sample([x for x in items if x["kind"] == "defective"], 25) + \
        rng.sample([x for x in items if x["kind"] == "clean"], 25)
    out = HERE / "c3_sessions.jsonl"
    review(pick, out)
    stored = {}
    for l in (BL / "sessions.jsonl").open(encoding="utf-8"):
        s = json.loads(l)
        stored[s["artifact"]] = s
    new = {json.loads(l)["artifact"]: json.loads(l) for l in out.open(encoding="utf-8")}
    same, diff = 0, []
    for it in pick:
        a = {v["agent"]: (v["p_reject"], v["model"]) for v in stored[it["id"]]["votes"]}
        b = {v["agent"]: (v["p_reject"], v["model"]) for v in new[it["id"]]["votes"]}
        for seat in ("BOUNDARY", "LOCATE", "CHECKLIST"):
            if a[seat] == b[seat]:
                same += 1
            else:
                diff.append((it["id"], seat, a[seat], b[seat]))
    builds = sorted({v["reasoning"].split("[", 1)[1].split(":")[0] for s in new.values() for v in s["votes"]})
    say(f"C3: {same} of {3 * len(pick)} seat answers equal the stored p_reject and model; Jev builds now {builds}")
    for d in diff:
        say(f"  differs: {d}")
    say(f"C3 {'PASS' if not diff and same == 150 else 'FAIL'}")
    (HERE / "c3.log").write_text("\n".join(log) + "\n", encoding="utf-8")


def defects():
    """C3's rule (README, probe log): the full run reviews the 1,000 test defects again."""
    items = [json.loads(l) for l in (BL / "items.jsonl").open(encoding="utf-8")]
    items = [x for x in items if x["kind"] == "defective"]
    assert len(items) == 1000
    review(items, HERE / "sessions_defects.jsonl")
    (HERE / "run_defects.log").write_text("\n".join(log) + "\n", encoding="utf-8")


def new(n):
    items = [json.loads(l) for l in (HERE / "clean_items.jsonl").open(encoding="utf-8")][:int(n)]
    assert len(items) == int(n) and len({x["commit"] for x in items}) == len(items)
    review(items, HERE / "sessions_new.jsonl")
    (HERE / f"run_new_{n}.log").write_text("\n".join(log) + "\n", encoding="utf-8")


if __name__ == "__main__":
    {"c3": c3, "new": new, "defects": defects}[sys.argv[1]](*sys.argv[2:])
