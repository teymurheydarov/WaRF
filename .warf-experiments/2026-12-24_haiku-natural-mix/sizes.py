"""Exploratory: Haiku's and PANEL3's false alarms by added lines in both mixes. py sizes.py -> sizes.log"""
import json, sys
from pathlib import Path
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent; EXP = HERE.parent
lines = lambda p: [json.loads(l) for l in p.open(encoding="utf-8")]  # noqa: E731
new = {r["id"]: r["vote"] == "REJECT" for r in lines(HERE / "haiku_answers_nat.jsonl")}
M = [x for x in lines(EXP / "2026-12-18_outside-literature" / "rows.jsonl") if not x["defective"]]
F = ("2026-12-20_mos-unmatched/rows_new.jsonl", "2026-12-22_mos-krita/rows.jsonl", "2026-12-22_mos-pooled/rows.jsonl", "2026-12-23_shipped-test/rows.jsonl")
N = list({(x["project"], x["id"]): x for f in F for x in lines(EXP / f) if not x["defective"]}.values())
out = ["added lines | size-matched clean: n, Haiku, PANEL3 | natural clean: n, Haiku, PANEL3 (false alarms, %)"]
for lo, hi in ((0, 3), (4, 10), (11, 30), (31, 100), (101, 10 ** 9), (0, 10 ** 9)):
    a = [x for x in M if lo <= x["added"] <= hi]; b = [x for x in N if lo <= x["added"] <= hi]
    p = lambda R: 100 * sum(sum(x["e"].values()) - x["tau"] < 0 for x in R) / len(R)  # noqa: E731
    out.append("%d-%s | %d, %.1f, %.1f | %d, %.1f, %.1f" % (lo, hi if hi < 10 ** 9 else "", len(a), 100 * sum(bool(x["H"]) for x in a) / len(a), p(a),
                                                       len(b), 100 * sum(new[x["id"]] for x in b) / len(b), p(b)))
print("\n".join(out)); (HERE / "sizes.log").write_text("\n".join(out) + "\n", encoding="utf-8")
