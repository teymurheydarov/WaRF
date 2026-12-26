"""Clean changes of RocksDB, DuckDB and PPSSPP (README.md "The set"). Git only, no model call.

../2026-12-20_mos-unmatched/screen.py does the work (its Screen, controls and draw), pointed at one project with the
defect rule that project was mined with in November (../rdb-set, ../ddb-set, ../pp-set: branch, cutoff, excluded paths).

    python screen_set.py <rdb|ddb|pp> pin          # <name>/ref.txt, pin.log
    python screen_set.py <rdb|ddb|pp> controls     # K1, K2 and the input check: <name>/controls_git.log/.json
    python screen_set.py <rdb|ddb|pp> draw 400     # <name>/clean_items.jsonl, screened.jsonl (resumes)
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP / "2026-12-20_mos-unmatched"))
import screen as SC  # noqa: E402

B, mine = SC.B, SC.mine
# folder of the clone, branch, cutoff, newest date the November clone can hold, excluded paths
RULES = {"rdb": ("rocksdb", "origin/main", "2025-11-12", "2026-11-14", lambda p: False),
         "ddb": ("duckdb", "origin/main", "2025-11-14", "2026-11-15", lambda p: p.startswith("third_party/")),
         "pp": ("ppsspp", "origin/master", "2025-11-16", "2026-11-17",
                lambda p: p.startswith("ext/") and not p.startswith("ext/native/"))}
NAME = sys.argv[1]
FOLDER, BRANCH, CUTOFF, NEWEST, EXCLUDED = RULES[NAME]
SC.HERE, SC.BL = HERE / NAME, EXP / f"{NAME}-set"
SC.HERE.mkdir(exist_ok=True)


def setup():
    B.REPO = Path(r"C:\workdir\warf\repos") / FOLDER
    B.GD = str(B.REPO / ".git")
    B.BASE = {"git_dir": B.GD, "worktree": str(B.REPO)}
    B.REF, B.CUTOFF, mine.CUTOFF = BRANCH, CUTOFF, CUTOFF      # screen.pool reads mine.CUTOFF
    mine.use_batched_blame()
    ref = SC.HERE / "ref.txt"
    if ref.exists():
        B.REF = ref.read_text(encoding="utf-8").split()[0]
    return EXCLUDED


SC.setup = setup


def pin():
    """REF: the newest first-parent commit whose fix list equals the November mining's. RocksDB's list was not stored:
    there the list must have the logged length (3,272) and hold every fix named in candidates.jsonl."""
    setup()
    git, gd, say = B.git, B.GD, SC.say
    stored = SC.BL / "fix_commits.txt"
    target = set(stored.read_text(encoding="utf-8").split()) if stored.exists() else None
    named = {json.loads(l)["fix"] for l in (SC.BL / "candidates.jsonl").open(encoding="utf-8")}
    size = len(target) if target else 3272
    fits = (lambda s: s <= target) if target else (lambda s: len(s) <= size)
    chain = git(gd, "rev-list", "--first-parent", "--since=2026-10-25", f"--until={NEWEST}", BRANCH).split()[::-1]
    say(f"{NAME}: target {size} fixes ({'stored list' if target else 'logged count'}); {len(chain)} first-parent commits")
    lo, hi, best = 0, len(chain) - 1, None
    while lo <= hi:
        mid = (lo + hi) // 2
        s = SC.fix_set(chain[mid])
        say(f"  {chain[mid][:10]} {git(gd, 'show', '-s', '--format=%cI', chain[mid]).strip()}: {len(s)} fixes")
        if fits(s):
            best, lo = (chain[mid], s), mid + 1
        else:
            hi = mid - 1
    ok = best is not None and len(best[1]) == size and named <= best[1] and (target is None or best[1] == target)
    say(f"REF {best[0]}: its fixes are the November fixes ({size})" if ok else
        f"NO PIN: best {best and (best[0], len(best[1]), len(named - best[1]))}")
    (SC.HERE / "pin.log").write_text("\n".join(SC.log) + "\n", encoding="utf-8")
    if not ok:
        raise SystemExit(1)
    (SC.HERE / "ref.txt").write_text(best[0] + "\n", encoding="utf-8")


if __name__ == "__main__":
    {"pin": pin, "controls": SC.controls, "draw": SC.draw}[sys.argv[2]](*sys.argv[3:])
