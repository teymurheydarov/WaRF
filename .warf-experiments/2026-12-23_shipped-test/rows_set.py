"""Rows of the three new sets for score_shipped.py: ../2026-12-20_mos-unmatched/rows_new.py's rows_of. No call.

    python rows_set.py --check   # the stored matched rows of the three projects must come out unchanged
    python rows_set.py           # the check, then rows.jsonl (needs all 2,400 reviews)
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP / "2026-12-20_mos-unmatched"))
import rows_new as RN  # noqa: E402

KEYS = ("fold", "defective", "tau", "added", "removed", "hunks", "ftype")
STORED = {"rdb": ("pooled-dev/history/sessions_LO_ctx.jsonl", "pooled-dev/five-seats/sessions_live.jsonl"),
          "ddb": ("ddb-set/sessions.jsonl",), "pp": ("pp-set/sessions.jsonl",)}


def lines(path):
    return [json.loads(l) for l in path.open(encoding="utf-8")]


def answers(files):
    p = {}
    for f in files:
        for r in lines(EXP / f):
            p.update({(r["artifact"], v["agent"]): v["p_reject"] for v in r["votes"] if v["agent"] in RN.SEATS})
    return p


def main():
    old, good = {}, 0
    for r in lines(EXP / "2026-12-18_outside-literature" / "rows.jsonl"):
        if r["set"] == "dev":
            old.setdefault(r["project"], {})[r["id"]] = r
    items = {n: lines(EXP / f"{n}-set" / "items.jsonl") for n in STORED}
    for n, files in STORED.items():
        for m in RN.rows_of(items[n], answers(files), "dev"):
            r = old[n][m["id"]]
            good += all(r[k] == m[k] for k in KEYS) and all(
                abs(r["e"][s] - m["e"][s]) < 1e-12 and abs(r["r"][s] - m["r"][s]) < 1e-12 for s in RN.SEATS)
    print(f"self-check on the stored matched sets: {good} of {sum(map(len, old.values()))} rows equal rows.jsonl")
    if good != 2400:
        raise SystemExit("self-check FAILED")
    if sys.argv[1:] == ["--check"]:
        return
    rows = []
    for n in STORED:
        clean = lines(HERE / n / "clean_items.jsonl")[:400]
        new = RN.rows_of([x for x in items[n] if x["kind"] == "defective"] + clean,
                         RN.seat_answers(HERE / n / "sessions.jsonl"), "new")
        assert len(new) == 800 and sum(r["defective"] for r in new) == 400
        rows += [{**r, "project": n} for r in new]
    with (HERE / "rows.jsonl").open("w", encoding="utf-8") as f:
        f.writelines(json.dumps(r) + "\n" for r in rows)
    print(f"rows.jsonl: {len(rows)} rows, {sum(r['defective'] for r in rows)} defective")


if __name__ == "__main__":
    main()
