"""Judge A's yes rate and judge B's confirm rate, max batches against xhigh batches (README.md, 2026-11-21).
No model calls. Only finished batches (40 valid lines) count.

    python effort_rates.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
NAMES = ("cataclysm", "blender", "krita")
xhigh = {tuple(l.split()[:2]) for l in (HERE / "xhigh_batches.txt").open(encoding="utf-8")
         if l.strip() and not l.startswith("#")}


def rows(f):
    out = []
    for l in f.open(encoding="utf-8"):
        if l.strip():
            out.append(json.loads(l))
    return out


tot = {}
for name in NAMES:
    for f in sorted((EXP / f"big-{name}" / "judgements").glob("*.jsonl")):
        r = rows(f)
        if len(r) != 40:
            continue
        batch = f.stem
        eff = "xhigh" if (name, batch) in xhigh else "max"
        k = (name, batch[0], eff)
        n, y = tot.get(k, (0, 0))
        tot[k] = (n + len(r), y + sum(x["introduced"] == "yes" for x in r))
for judge, what in (("A", "yes rate"), ("B", "confirm rate")):
    print(f"judge {judge} {what}:")
    for eff in ("max", "xhigh"):
        cells = []
        N = Y = 0
        for name in NAMES:
            n, y = tot.get((name, judge, eff), (0, 0))
            N += n; Y += y
            cells.append(f"{name} {y}/{n}" + (f" {y / n:.1%}" if n else ""))
        print(f"  {eff:<5}: " + "; ".join(cells) + (f"; all {Y}/{N} {Y / N:.1%}" if N else ""))
