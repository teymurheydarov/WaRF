"""Step 0 (README.md): the history of each change's file before the change, and how well it separates alone.

Git only, no Jev call. Per change: `git log --no-merges --no-renames --full-diff --name-only <commit>^ -- <path>`
(file names only, so the blobless clone fetches nothing; --full-diff lists every file of each commit, for the fix
rule's "at most 5 files").

    python history.py      # writes history_{rdb,ddb,pp}.jsonl and history.log"""
import json
import math
import random
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP / "jev-headroom"))
import headroom as H  # noqa: E402  (items, labels and folds of the three sets, as cross.py loads them)
from warf.calibration import fit_logistic  # noqa: E402

REPOS = {"RocksDB": r"C:\workdir\warf\repos\rocksdb", "DuckDB": r"C:\workdir\warf\repos\duckdb",
         "PPSSPP": r"C:\workdir\warf\repos\ppsspp"}
SHORT = {"RocksDB": "rdb", "DuckDB": "ddb", "PPSSPP": "pp"}
# the sets' fix rule (../rdb-set/build_rdb.py, BUG), copied: importing build_rdb would run its git setup
BUG = re.compile(r"\b(bugs?|bugfix(es)?|crash(es|ed|ing)?|segfaults?|leaks?|wrong|regressions?|defects?|"
                 r"faults?|faulty|incorrect(ly)?)\b|^fix", re.I)
FEATURES = ["n_all", "n_fix", "n_365", "fix_365", "n_authors", "age_days", "days_since_last", "new_path"]

out = []


def say(s=""):
    out.append(s); print(s, flush=True)


def git(repo, *args):
    r = subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True, encoding="utf-8",
                       errors="replace")
    if r.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)}: {r.stderr[:300]}")
    return r.stdout


def is_fix(subject: str, n_files: int) -> bool:
    return bool(BUG.search(subject)) and not subject.startswith("Revert") and n_files <= 5


def history(repo: str, commit: str, path: str) -> dict:
    when = date.fromisoformat(git(repo, "show", "-s", "--format=%ad", "--date=short", commit).strip())
    raw = git(repo, "log", "--no-merges", "--no-renames", "--full-diff", "--name-only",
              "--format=%x1e%H%x1f%ad%x1f%ae%x1f%s", "--date=short", f"{commit}^", "--", path)
    recs = []
    for block in raw.split("\x1e")[1:]:
        head, _, files = block.partition("\n")
        sha, d, email, subject = head.split("\x1f", 3)
        recs.append({"sha": sha, "date": d, "email": email.lower(), "subject": subject,
                     "n_files": len([f for f in files.split("\n") if f.strip()])})
    days = [max(0, (when - date.fromisoformat(r["date"])).days) for r in recs]
    fix = [is_fix(r["subject"], r["n_files"]) for r in recs]
    h = {"date": when.isoformat(), "n_all": len(recs), "n_fix": sum(fix),
         "n_365": sum(1 for d in days if d <= 365), "fix_365": sum(1 for d, f in zip(days, fix) if f and d <= 365),
         "n_authors": len({r["email"] for r in recs}), "age_days": max(days) if days else 0,
         "days_since_last": min(days) if days else 0, "new_path": int(not recs),
         "first": recs[-1]["date"] if recs else None,
         "recent_fixes": [(r["date"], r["subject"]) for r, f in zip(recs, fix) if f][:3]}
    return h


def x_of(h):
    return [math.log1p(h[f]) if f != "new_path" else float(h[f]) for f in FEATURES]


def cv_scores(D, hist):
    """Out-of-fold defect scores of the logistic combination (features standardised on the training folds)."""
    score = {}
    for k, test in enumerate(D["folds"][0]):
        train = [i for f in D["folds"][0][:k] + D["folds"][0][k + 1:] for i in f]
        X = [x_of(hist[i]) for i in train]
        mu = [sum(c) / len(c) for c in zip(*X)]
        sd = [max(1e-9, math.sqrt(sum((v - m) ** 2 for v in c) / len(c))) for c, m in zip(zip(*X), mu)]
        z = lambda x: [1.0] + [(v - m) / s for v, m, s in zip(x, mu, sd)]  # noqa: E731
        w = fit_logistic([z(x) for x in X], [D["Y"][i] for i in train], 1.0)
        for i in test:
            score[i] = -sum(a * b for a, b in zip(w, z(x_of(hist[i]))))   # high = defective
    return score


def main():
    for name, D in H.PROJ.items():
        repo, path_out = REPOS[name], HERE / f"history_{SHORT[name]}.jsonl"
        if path_out.exists():
            hist = {json.loads(l)["id"]: json.loads(l) for l in path_out.open(encoding="utf-8")}
        else:
            items = [D["items"][i] for i in D["ids"]]
            with ThreadPoolExecutor(6) as ex:
                hs = list(ex.map(lambda it: history(repo, it["commit"], it["file"]), items))
            hist = {}
            with path_out.open("w", encoding="utf-8") as f:
                for it, h in zip(items, hs):
                    h = {"id": it["id"], "kind": it["kind"], **h}
                    hist[it["id"]] = h
                    f.write(json.dumps(h, ensure_ascii=False) + "\n")
        P = [i for i in D["ids"] if D["Y"][i] == -1]; N = [i for i in D["ids"] if D["Y"][i] == 1]
        say(f"\n=== {name}: AUC of each history feature alone (defects high; below 0.5: defects low)")
        for f in FEATURES:
            med = lambda ids: sorted(hist[i][f] for i in ids)[len(ids) // 2]  # noqa: E731
            say(f"  {f:<16} AUC {H.auc({i: hist[i][f] for i in D['ids']}, P, N):.3f}   median defective "
                f"{med(P)}, clean {med(N)}")
        say(f"  10-fold logistic combination of all eight: AUC {H.auc(cv_scores(D, hist), P, N):.3f}")
    (HERE / "history.log").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
