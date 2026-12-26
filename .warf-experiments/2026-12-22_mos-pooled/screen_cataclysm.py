"""Clean changes of Cataclysm-DDA for the confirmation (README.md "The set"). Git only, no model call.

../2026-12-20_mos-unmatched/screen.py does the work: its Screen, controls and draw, pointed at Cataclysm-DDA. Only the pin is
new here (Cataclysm-DDA's branch is origin/master).

    python screen_cataclysm.py pin          # ref.txt, pin.log
    python screen_cataclysm.py controls     # K1, K2 and the input check: controls_git.log/.json
    python screen_cataclysm.py draw N       # clean_items.jsonl, screened.jsonl (resumes)
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP / "2026-12-20_mos-unmatched"))
import screen as SC  # noqa: E402

SC.HERE, SC.BL = HERE, EXP / "big-cataclysm"


def setup():
    excluded = SC.mine.configure("cataclysm")
    SC.mine.use_batched_blame()
    ref = HERE / "ref.txt"
    if ref.exists():
        SC.B.REF = ref.read_text(encoding="utf-8").split()[0]
    return excluded


SC.setup = setup


def pin():
    """REF: the newest first-parent commit whose fix list equals the November mining's."""
    setup()
    git, gd, say = SC.B.git, SC.B.GD, SC.say
    target = set((SC.BL / "fix_commits.txt").read_text(encoding="utf-8").split())
    chain = git(gd, "rev-list", "--first-parent", "--since=2026-11-08", "--until=2026-11-30",
                "origin/master").split()[::-1]
    say(f"target {len(target)} fixes; {len(chain)} first-parent commits 2026-11-08..30")
    lo, hi, best = 0, len(chain) - 1, None
    while lo <= hi:
        mid = (lo + hi) // 2
        s = SC.fix_set(chain[mid])
        say(f"  {chain[mid][:10]} {git(gd, 'show', '-s', '--format=%cI', chain[mid]).strip()}: {len(s)} fixes, "
            f"subset {s <= target}")
        if s <= target:
            best, lo = (chain[mid], s), mid + 1
        else:
            hi = mid - 1
    ok = best is not None and best[1] == target
    say(f"REF {best[0]}: its fix list equals fix_commits.txt ({len(target)})" if ok else
        f"NO PIN: best {best and best[0]} misses {len(target - best[1]) if best else '-'} fixes")
    (HERE / "pin.log").write_text("\n".join(SC.log) + "\n", encoding="utf-8")
    if not ok:
        raise SystemExit(1)
    (HERE / "ref.txt").write_text(best[0] + "\n", encoding="utf-8")


if __name__ == "__main__":
    {"pin": pin, "controls": SC.controls, "draw": SC.draw}[sys.argv[1]](*sys.argv[2:])
