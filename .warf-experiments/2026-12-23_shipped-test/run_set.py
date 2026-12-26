"""PANEL3 on one project, one shuffled queue of defects and clean changes (README.md "The reviews").

The review is ../2026-12-20_mos-unmatched/run_panel3.py's review(); seats and context are the project's own, exactly as
in ../jev-history/run_history.py (without its history block). Prints no vote and no accuracy.

    python run_set.py <rdb|ddb|pp> N      # the queue's first N reviews -> <name>/sessions.jsonl (resumes); 50 = probe
"""
import json
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP / "2026-12-20_mos-unmatched")); sys.path.insert(0, str(EXP / "jev-history"))
import run_history as RH  # noqa: E402
import run_panel3 as RP  # noqa: E402  (last: it sets the temporary WARF_HOME)
NAMES = ("rdb", "ddb", "pp")


def queue(name):
    defects = [x for x in map(json.loads, (EXP / f"{name}-set" / "items.jsonl").open(encoding="utf-8"))
               if x["kind"] == "defective"]
    clean = [json.loads(l) for l in (HERE / name / "clean_items.jsonl").open(encoding="utf-8")][:400]
    assert len(defects) == len(clean) == 400 and len({x["commit"] for x in clean}) == 400
    q = defects + clean
    assert len({x["id"] for x in q}) == 800
    random.Random(20261223).shuffle(q)
    return q


def main(name, n):
    items_path, seats, context = RH.SETS[name]()
    assert items_path == EXP / f"{name}-set" / "items.jsonl" and RH.INPUT_LABEL == RP.RJ.INPUT_LABEL

    def panel():
        assert [s.name for s in seats] == ["BOUNDARY", "LOCATE", "CHECKLIST"]
        prof = HERE / name / "panel3.json"
        RP.RJ.save_profiles(prof, seats)
        if prof.read_bytes() != (EXP / "jev-history" / f"panel3_{name}.json").read_bytes():
            raise SystemExit("panel3.json differs from ../jev-history's")
        RP.say(f"{name}: panel3.json identical to ../jev-history/panel3_{name}.json; context {len(context)} characters")
        return prof

    RP.panel, RP.RJ.context_of = panel, lambda folder, _: context
    q = queue(name)[:int(n)]
    RP.say(f"queue: first {len(q)} of 800 ({sum(x['kind'] == 'defective' for x in q)} defects)")
    ok = RP.review(q, HERE / name / "sessions.jsonl")
    with (HERE / name / "run.log").open("a", encoding="utf-8") as f:
        f.write("\n".join(RP.log) + "\n")
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main(*sys.argv[1:])
