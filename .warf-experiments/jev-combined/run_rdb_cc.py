"""RocksDB's LOCATE seat with the commit context (README.md "Calls").

  1. the commit context of every RocksDB item, with WaRF's own code, as review-commit --commit-context builds it
     (git only, from the blobless clone of ../jev-build/) -> cc_rdb.jsonl
  2. LOCATE (../pooled-dev/five-seats/panel3_rocksdb.json, jev-1.14) with RocksDB's context
     (../pooled-dev/history/run_lo_ctx.py) and the commit context, through WaRF's run_review, on every item whose
     commit has other files -> sessions_cc_rdb.jsonl (resumes)

    python run_rdb_cc.py [--limit N]"""
import argparse
import json
import os
import statistics
import sys
import tempfile
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

os.environ["WARF_HOME"] = tempfile.mkdtemp(prefix="warf-ccrdb-")
HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP.parent))
sys.path.insert(0, str(EXP / "confirm-set" / "jev-learned")); sys.path.insert(0, str(EXP / "pooled-dev" / "history"))
from warf.cli import _parse_diff  # noqa: E402
from warf.commit_context import COMMIT_CONTEXT_CHARS, commit_context  # noqa: E402
from warf.logger import session_dict  # noqa: E402
from warf.orchestrator import run_review  # noqa: E402
from warf.state import load_profiles, save_profiles  # noqa: E402
from warf.vcs import get_diff  # noqa: E402
from run_learned import INPUT_LABEL  # noqa: E402
from run_lo_ctx import CONTEXT  # noqa: E402

REPO = r"C:\workdir\warf\repos\rocksdb"
CC = HERE / "cc_rdb.jsonl"
OUT = HERE / "sessions_cc_rdb.jsonl"


def build(items):
    if CC.exists():
        return [json.loads(l) for l in CC.open(encoding="utf-8")]
    shas = sorted({it["commit"] for it in items})
    with ThreadPoolExecutor(6) as ex:
        patches = dict(zip(shas, ex.map(lambda s: _parse_diff(get_diff(REPO, s, 3)), shas)))
    rows = []
    for it in items:
        p = patches[it["commit"]]
        if it["file"] not in {f for f, _ in p}:
            raise SystemExit(f"{it['id']}: {it['file']} is not in its commit's diff")
        cc = commit_context(p, it["file"])
        rows.append({"id": it["id"], "kind": it["kind"], "n_other": len(p) - 1, "chars": len(cc or ""),
                     "commit_context": cc})
    with CC.open("w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    for kind in ("defective", "clean"):
        k = [r for r in rows if r["kind"] == kind]
        w = [r for r in k if r["commit_context"]]
        print(f"  {kind:<9} with other files {len(w)}/{len(k)}; context chars median (when present) "
              f"{statistics.median(r['chars'] for r in w) if w else 0:.0f} (budget {COMMIT_CONTEXT_CHARS})", flush=True)
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()
    if not os.environ.get("TYPESAFE_API_KEY"):
        sys.exit("TYPESAFE_API_KEY is not set")
    items = {json.loads(l)["id"]: json.loads(l) for l in (EXP / "rdb-set" / "items.jsonl").open(encoding="utf-8")}
    rows = [r for r in build(list(items.values())) if r["commit_context"]]
    locate = [s for s in load_profiles(EXP / "pooled-dev" / "five-seats" / "panel3_rocksdb.json", reconcile=False)
              if s.name == "LOCATE"]
    assert len(locate) == 1 and locate[0].question == "locate" and locate[0].model == "jev-1.14", locate
    prof = HERE / "locate_rdb.json"
    save_profiles(prof, locate)
    empty = Path(tempfile.mkdtemp()) / "empty.jsonl"
    if a.limit:
        rows = rows[:a.limit]
    done = {json.loads(l)["artifact"] for l in OUT.open(encoding="utf-8")} if OUT.exists() else set()
    todo = [r for r in rows if r["id"] not in done]
    print(f"rdb: {len(todo)} changes to review ({len(done)} done)", flush=True)
    lock, tokens, errs, n = threading.Lock(), [0], [0], [0]

    def review(r):
        it = items[r["id"]]
        try:
            res = run_review(it["code"], it["domain"], prof, verbose=False, input_label=INPUT_LABEL, context=CONTEXT,
                             commit_context=r["commit_context"], aggregate="logodds", log_path=empty,
                             no_early_stop=True)
        except Exception as exc:          # noqa: BLE001  (reported and counted; retried on resume)
            with lock:
                errs[0] += 1; print(f"  error {r['id']}: {str(exc)[:200]}", flush=True)
            return
        rec = session_dict(res, r["id"])
        rec["artifact"], rec["kind"] = r["id"], it["kind"]
        with lock:
            tokens[0] += sum(v.tokens_in for v in res.votes); n[0] += 1
            with OUT.open("a", encoding="utf-8") as f:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")

    with ThreadPoolExecutor(6) as ex:
        list(ex.map(review, todo))
    print(f"done: {n[0]} reviews, input tokens {tokens[0]} (about ${tokens[0] * 4.2e-8:.2f}), errors {errs[0]}",
          flush=True)


if __name__ == "__main__":
    main()
