"""Screen outcomes, sizes and types of the three sets. Reads no answer of Jev.   python sizes.py -> sizes.log"""
import collections
import json
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP / "2026-12-20_mos-unmatched"))
import rows_new as RN  # noqa: E402

out = []
lines = lambda p: [json.loads(l) for l in p.open(encoding="utf-8")]  # noqa: E731
auc = lambda P, N: sum((a > b) + 0.5 * (a == b) for a in P for b in N) / (len(P) * len(N))  # noqa: E731
for n in ("rdb", "ddb", "pp"):
    items, new = lines(EXP / f"{n}-set" / "items.jsonl"), lines(HERE / n / "clean_items.jsonl")[:400]
    assert len({x["commit"] for x in new}) == 400 and not {x["id"] for x in new} & {x["id"] for x in items if x["kind"] == "defective"}
    scr = lines(HERE / n / "screened.jsonl")
    upto = next(i for i, r in enumerate(scr) if r.get("id") == new[-1]["id"]) + 1
    out.append(f"{n}: screened {upto} pairs for 400 clean: {dict(collections.Counter(r['outcome'] for r in scr[:upto]))}; "
               f"{len({x['commit'] for x in new} & {x['commit'] for x in items if x['kind'] == 'clean'})} also in the matched set")
    D = [RN.feats(x)["added"] for x in items if x["kind"] == "defective"]
    for name, xs in (("defective", [x for x in items if x["kind"] == "defective"]),
                     ("clean, size-matched", [x for x in items if x["kind"] == "clean"]), ("clean, natural mix", new)):
        f = [RN.feats(x) for x in xs]; A = [x["added"] for x in f]; ys = sorted(int(x["date"][:4]) for x in xs)
        out.append(f"  {name}: median added {statistics.median(A):g}, at most 3 {sum(a <= 3 for a in A) / 400:.0%}, headers "
                   f"{sum(x['ftype'] == 'header' for x in f) / 400:.0%}, tests {sum(x['ftype'] == 'test' for x in f) / 400:.0%}, "
                   f"AUC {auc(D, A):.3f}, years {ys[100]}-{ys[300]}")
print("\n".join(out)); (HERE / "sizes.log").write_text("\n".join(out) + "\n", encoding="utf-8")
