"""Step 2 (README.md): PANEL3's three seats with the file's history appended to each project's context, on all 800
changes of each set, through WaRF's run_review (logodds, every seat asked, an empty calibration log).

    python run_history.py [rdb|ddb|pp ...] [--limit N]      # resumes; writes sessions_hist_<set>.jsonl"""
import argparse
import importlib.util
import json
import os
import sys
import tempfile
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

os.environ["WARF_HOME"] = tempfile.mkdtemp(prefix="warf-hist-")
HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP.parent))
sys.path.insert(0, str(EXP / "confirm-set" / "jev-learned")); sys.path.insert(0, str(EXP / "pooled-dev" / "history"))
from warf.logger import session_dict  # noqa: E402
from warf.orchestrator import run_review  # noqa: E402
from warf.state import load_profiles, save_profiles  # noqa: E402
from run_learned import INPUT_LABEL  # noqa: E402

HEAD = "\n\nDefects found in this project's past changes (from labelled reviews):\n"


def _load_panel(set_dir):
    spec = importlib.util.spec_from_file_location(f"panel_{set_dir.name}", set_dir / "panel.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.panel3()


def _ctx(rules, profile):
    return rules.read_text(encoding="utf-8").strip() + HEAD + profile.read_text(encoding="utf-8").strip()


def rdb():
    from run_lo_ctx import CONTEXT
    return (EXP / "rdb-set" / "items.jsonl",
            load_profiles(EXP / "pooled-dev" / "five-seats" / "panel3_rocksdb.json", reconcile=False), CONTEXT)


SETS = {   # items, PANEL3's seats and the project context, each exactly as its stored run
    "rdb": rdb,
    "ddb": lambda: (EXP / "ddb-set" / "items.jsonl", _load_panel(EXP / "ddb-set"),
                    _ctx(EXP / "ddb-set" / "ddb_context.md", EXP / "ddb-set" / "defect_profile.md")),
    "pp": lambda: (EXP / "pp-set" / "items.jsonl", _load_panel(EXP / "pp-set"),
                   _ctx(EXP / "pp-set" / "pp_context.md", EXP / "pp-set" / "defect_profile.md")),
}


def history_block(h: dict) -> str:
    """The block of README.md "Step 2"."""
    if h["new_path"]:
        return "History of this file before this change (from git):\nThe file is new in this change; it has no earlier history."
    fixes = "; ".join(f'{d} "{s[:120]}"' for d, s in h["recent_fixes"]) or "none"
    return ("History of this file before this change (from git):\n"
            f"- {h['n_all']} earlier commits touched it ({h['n_authors']} authors), the first on {h['first']}; "
            f"{h['n_fix']} of them were bug fixes.\n"
            f"- In the 365 days before this change: {h['n_365']} commits, {h['fix_365']} of them bug fixes; the latest "
            f"{h['days_since_last']} days before.\n"
            f"- The most recent earlier bug fixes: {fixes}.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("sets", nargs="*", default=["rdb", "ddb", "pp"])
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()
    if not os.environ.get("TYPESAFE_API_KEY"):
        sys.exit("TYPESAFE_API_KEY is not set")
    lock, tokens, errs, n = threading.Lock(), [0], [0], [0]
    for name in a.sets:
        items_path, seats, context = SETS[name]()
        assert [s.name for s in seats] == ["BOUNDARY", "LOCATE", "CHECKLIST"], [s.name for s in seats]
        prof = HERE / f"panel3_{name}.json"
        save_profiles(prof, seats)
        empty = Path(tempfile.mkdtemp()) / "empty.jsonl"
        items = [json.loads(l) for l in items_path.open(encoding="utf-8")]
        hist = {json.loads(l)["id"]: json.loads(l) for l in (HERE / f"history_{name}.jsonl").open(encoding="utf-8")}
        if a.limit:
            items = items[:a.limit]
        out = HERE / f"sessions_hist_{name}.jsonl"
        done = {json.loads(l)["artifact"] for l in out.open(encoding="utf-8")} if out.exists() else set()
        todo = [it for it in items if it["id"] not in done]
        print(f"{name}: {len(todo)} changes to review ({len(done)} done)", flush=True)

        def review(it):
            ctx = context + "\n\n" + history_block(hist[it["id"]])
            try:
                res = run_review(it["code"], it["domain"], prof, verbose=False, input_label=INPUT_LABEL, context=ctx,
                                 aggregate="logodds", log_path=empty, no_early_stop=True)
            except Exception as exc:          # noqa: BLE001  (reported and counted; retried on resume)
                with lock:
                    errs[0] += 1; print(f"  error {it['id']}: {str(exc)[:200]}", flush=True)
                return
            rec = session_dict(res, it["id"])
            rec["artifact"], rec["kind"] = it["id"], it["kind"]
            with lock:
                tokens[0] += sum(v.tokens_in for v in res.votes); n[0] += 1
                with out.open("a", encoding="utf-8") as f:
                    f.write(json.dumps(rec, ensure_ascii=False) + "\n")
                if n[0] % 200 == 0:
                    print(f"  {n[0]} reviews, input tokens {tokens[0]}", flush=True)

        with ThreadPoolExecutor(6) as ex:
            list(ex.map(review, todo))
    print(f"done: {n[0]} reviews, input tokens {tokens[0]} (about ${tokens[0] * 4.2e-8:.2f}), errors {errs[0]}",
          flush=True)


if __name__ == "__main__":
    main()
