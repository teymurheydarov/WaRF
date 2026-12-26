"""Rows of the Cataclysm-DDA set for score_pooled.py: ../2026-12-20_mos-unmatched/rows_new.py's rows_of on Cataclysm-DDA. No call.

    python rows_cataclysm.py --check   # the stored matched Cataclysm-DDA rows must come out unchanged
    python rows_cataclysm.py           # the check, gate K3, then rows.jsonl (needs all 2,000 reviews)
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
BL = EXP / "big-cataclysm"
sys.path.insert(0, str(EXP / "2026-12-20_mos-unmatched"))
import rows_new as RN  # noqa: E402

KEYS = ("fold", "defective", "tau", "r", "added", "removed", "hunks", "ftype", "ext", "chars", "tok")


def lines(path):
    return [json.loads(l) for l in path.open(encoding="utf-8")]


def rows_of(items, seat_p, name):
    return [{**r, "project": "cataclysm"} for r in RN.rows_of(items, seat_p, name)]


def main():
    items = lines(BL / "items.jsonl")
    mine = {r["id"]: r for r in rows_of(items, RN.seat_answers(BL / "sessions.jsonl"), "big")}
    old = [r for r in lines(EXP / "2026-12-18_outside-literature" / "rows.jsonl") if r["project"] == "cataclysm"]
    good = sum(all(r[k] == mine[r["id"]][k] for k in KEYS)
               and all(abs(r["e"][s] - mine[r["id"]]["e"][s]) < 1e-12 for s in RN.SEATS) for r in old)
    print(f"self-check on the stored matched Cataclysm-DDA set: {good} of {len(old)} rows equal rows.jsonl")
    if good != 2000 or len(old) != 2000:
        raise SystemExit("self-check FAILED")
    if sys.argv[1:] == ["--check"]:
        return
    builds = {}
    for s in lines(HERE / "sessions.jsonl"):
        for v in s["votes"]:
            builds.setdefault(v["agent"], set()).add(v["reasoning"].split("[", 1)[1].split(":")[0])
    k3 = len(builds) == 3 and all(len(b) == 1 for b in builds.values())
    print(f"K3 (one Jev build per seat): {builds}: {'PASS' if k3 else 'FAIL'}")
    if not k3:
        raise SystemExit("K3 failed: ask the older build's answers again")
    clean = lines(HERE / "clean_items.jsonl")[:1000]
    rows = rows_of([x for x in items if x["kind"] == "defective"] + clean, RN.seat_answers(HERE / "sessions.jsonl"), "new")
    assert len(rows) == 2000 and sum(r["defective"] for r in rows) == 1000
    with (HERE / "rows.jsonl").open("w", encoding="utf-8") as f:
        f.writelines(json.dumps(r) + "\n" for r in rows)
    print("rows.jsonl: 2000 rows, 1000 defective")


if __name__ == "__main__":
    main()
