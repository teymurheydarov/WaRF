"""Two checks of README.md's code step on the 6,000 stored changes (no model call, WaRF's package only read):
1. the shipped rule is, for each change, a plain LearnedFit (one bias, one weight per seat): WaRF's rule,
   APPROVE iff bias + sum(weight * seat log-odds) >= tau, gives the verdict of shipped_weights.py;
2. counting added and removed lines and hunks with WaRF's hunk rule (questions.py) against the test's simple counting.

    py check_structure.py        # Python 3.9 with numpy
"""
import json, math, os, re, sys, tempfile
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent; EXP = HERE.parent
os.environ["WARF_HOME"] = tempfile.mkdtemp(prefix="warf-plan-")   # never the repository's .warf/
ns = {"__file__": str(HERE / "design_checks.py"), "__name__": "design_checks"}
exec((HERE / "design_checks.py").read_text(encoding="utf-8"), ns)
SETS, fit = ns["SETS"], ns["fit"]
one = lambda Z: np.hstack([np.ones((len(Z), 1)), Z])
same = n = 0; worst = 0.0
for p, R in SETS.items():
    tr = [x for q, Q in SETS.items() if q != p for x in Q]
    Z = ns["design"](tr, "SIZE+TYPE"); y = np.array([0.0 if x["defective"] else 1.0 for x in tr])
    mu, sd = Z.mean(0), Z.std(0); w = fit(one((Z - mu) / sd), y); base = math.log((y.sum() + 1) / (len(y) - y.sum() + 1))
    c = w[1:] / sd; c0 = w[0] - (c * mu).sum() - base          # weights on the raw inputs
    for x in R:
        f = np.array([math.log1p(x["added"]), math.log1p(x["removed"]), math.log1p(x["hunks"]),
                      float(x["ftype"] == "header"), float(x["ftype"] == "test")])
        bias = c0 + (c[3:8] * f).sum()                                     # this change's bias
        slope = (c[8:12] * f[[0, 2, 3, 4]]).sum() / 3                      # added to every seat's weight
        lam = bias + sum((c[i] + slope) * x["r"][s] for i, s in enumerate(ns["SEATS"]))
        ref = float(np.concatenate([[1.0], (x["v"][ns["COLS"]["SIZE+TYPE"]] - mu) / sd]) @ w - base)
        worst = max(worst, abs(lam - ref)); same += (lam < x["tau"]) == (ref - x["tau"] < 0); n += 1
print(f"1. same verdict on {same} of {n} changes; largest difference of Lambda {worst:.1e}")
SEP = "\n\n" + "─" * 60 + "\n"
H = re.compile(r"@@ -\d+(?:,(\d+))? \+\d+(?:,(\d+))? @@")
def hunk_counts(diff):
    a = r = h = o = w = 0
    for l in diff.split("\n"):
        m = H.match(l)
        if m:
            o, w = int(m.group(1) or 1), int(m.group(2) or 1); h += 1
        elif o > 0 or w > 0:
            if l.startswith("+"): w -= 1; a += 1
            elif l.startswith("-"): o -= 1; r += 1
            elif not l.startswith("\\"): o -= 1; w -= 1
    return a, r, h
items = {}
for p, f in (("blender", "2026-12-20_mos-unmatched"), ("krita", "2026-12-22_mos-krita"), ("cataclysm", "2026-12-22_mos-pooled")):
    for g in (EXP / f"big-{p}" / "items.jsonl", EXP / f / "clean_items.jsonl"):
        for l in g.open(encoding="utf-8"):
            it = json.loads(l); items[(p, it["id"])] = it
diff = miss = 0; ex = []
for p, R in SETS.items():
    for x in R:
        it = items.get((p, x["id"]))
        if it is None: miss += 1; continue
        got = hunk_counts(it["code"].split(SEP)[0]); want = (x["added"], x["removed"], x["hunks"])
        if got != want: diff += 1; ex.append((p, x["id"], got, want))
print(f"2. counts differ on {diff} of {sum(map(len, SETS.values()))} changes ({miss} inputs not found); e.g. {ex[:4]}")
print("   file names present in the diff header:", sum("+++ b/" in it["code"][:3000] or "--- a/" in it["code"][:3000] for it in items.values()), "of", len(items))
