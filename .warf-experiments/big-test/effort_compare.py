"""Same-changes comparison of xhigh and max judges (README.md, 2026-11-22). No model calls.
For every verdict kept under ../big-<name>/xhigh/judgements/ that a max judge of the same role has also given (in
../big-<name>/judgements/), count agreements and changes, per xhigh batch.

    python effort_compare.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
NAMES = ("cataclysm", "blender", "krita")


def load(folder):
    v = {}
    for f in sorted(folder.glob("*.jsonl")) if folder.exists() else []:
        for l in f.open(encoding="utf-8"):
            if l.strip():
                r = json.loads(l)
                v[(r["judge"], r["base"])] = (f.stem, r["introduced"])
    return v


tot = {}
for name in NAMES:
    mx, xh = load(EXP / f"big-{name}" / "judgements"), load(EXP / f"big-{name}" / "xhigh" / "judgements")
    per = {}
    for (j, b), (batch, xv) in xh.items():
        if (j, b) not in mx:
            continue
        mv = mx[(j, b)][1]
        c = per.setdefault(batch, {"n": 0, "same": 0, "yes>no": 0, "no>yes": 0, "other": 0, "xyes": 0, "myes": 0})
        c["n"] += 1
        c["xyes"] += xv == "yes"
        c["myes"] += mv == "yes"
        key = "same" if xv == mv else "yes>no" if (xv, mv) == ("yes", "no") else "no>yes" if (xv, mv) == ("no", "yes") \
            else "other"
        c[key] += 1
    for batch in sorted(per):
        c = per[batch]
        print(f"{name:<9} {batch}: {c['n']} compared, {c['same']} same; xhigh yes -> max no {c['yes>no']}, "
              f"xhigh no -> max yes {c['no>yes']}, other (unsure) {c['other']}; yes xhigh {c['xyes']}, max {c['myes']}")
        for k, x in c.items():
            t = tot.setdefault(batch[0], {})
            t[k] = t.get(k, 0) + x
for j, c in sorted(tot.items()):
    print(f"all judge {j}: {c['n']} compared, {c['same']} same; xhigh yes -> max no {c['yes>no']}, "
          f"xhigh no -> max yes {c['no>yes']}, other {c['other']}; yes xhigh {c['xyes']}, max {c['myes']}")
