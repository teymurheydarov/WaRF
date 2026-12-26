"""One Jev vs WaRF of Jevs on the big test's stored answers (no call).

Arms: plain = one Jev, REJECT at p > 0.5; B = one Jev inside WaRF (calibrated, tau per domain);
P3 = PANEL3 (three Jev seats inside WaRF). Out-of-fold margins of rep 0, exactly as part1.py.
1. McNemar on correctness, own operating points.
2. Selective accuracy at coverage c (per project the top c by |margin|), P3 - B and B - plain,
   paired bootstrap over changes (resampled within project), 2,000 draws.
"""
import random
import sys
from math import comb
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(r"C:/workdir/warf/WaRF/.warf-experiments/2026-12-15_jev-exploration")
sys.path.insert(0, str(HERE))
import part1 as P1  # noqa: E402

P = P1.load()
rows = []   # (project, flagged_plain, m_B, m_P3, defective)
for n in P1.NAMES:
    D = P[n]["D"]
    for train, test, fits in P[n]["folds"]:
        mb = P1.margins(D, fits, test, "B")
        mp = P1.margins(D, fits, test, "PANEL3")
        for i in test:
            rows.append((n, D["R"]["BOUNDARY"][i], mb[i], mp[i], D["Y"][i] == -1))
print("changes", len(rows))


def mcnemar(a, b):
    """a, b: lists of bool (correct). Exact two-sided."""
    x = sum(1 for u, v in zip(a, b) if u and not v)
    y = sum(1 for u, v in zip(a, b) if v and not u)
    n = x + y
    k = min(x, y)
    p = min(1.0, 2 * sum(comb(n, j) for j in range(k + 1)) / 2 ** n)
    return x, y, p


plain_ok = [(r[1] < 0) == r[4] for r in rows]
b_ok = [(r[2] < 0) == r[4] for r in rows]
p3_ok = [(r[3] < 0) == r[4] for r in rows]
for name, a, b in (("P3 vs plain", p3_ok, plain_ok), ("B vs plain", b_ok, plain_ok), ("P3 vs B", p3_ok, b_ok)):
    x, y, p = mcnemar(a, b)
    print(f"{name:<14} right only in first {x}, only in second {y}, exact p {p:.3g}; "
          f"accuracy {sum(a) / len(a):.4f} vs {sum(b) / len(b):.4f}")


def sel_acc(idx, col, c):
    """Selective accuracy at coverage c, per project top c by |margin| (col 1 = plain: |logit|)."""
    ok = tot = 0
    by = {}
    for j in idx:
        by.setdefault(rows[j][0], []).append(j)
    for n, js in by.items():
        js = sorted(js, key=lambda j: -abs(rows[j][col]))
        k = round(c * len(js))
        for j in js[:k]:
            ok += (rows[j][col] < 0) == rows[j][4]
            tot += 1
    return ok / tot


idx0 = list(range(len(rows)))
by_proj = {}
for j in idx0:
    by_proj.setdefault(rows[j][0], []).append(j)
rng = random.Random(20261217)
covs = (0.1, 0.2, 0.3, 0.5, 0.7, 1.0)
print("\ncoverage   plain     B      P3    P3-B [95% CI]           B-plain [95% CI]")
draws = []
for _ in range(2000):
    idx = [rng.choice(js) for js in by_proj.values() for _ in js]
    draws.append({c: (sel_acc(idx, 1, c), sel_acc(idx, 2, c), sel_acc(idx, 3, c)) for c in covs})
for c in covs:
    a0, b0, p0 = sel_acc(idx0, 1, c), sel_acc(idx0, 2, c), sel_acc(idx0, 3, c)
    d1 = sorted(d[c][2] - d[c][1] for d in draws)
    d2 = sorted(d[c][1] - d[c][0] for d in draws)
    lo, hi = int(0.025 * len(draws)), int(0.975 * len(draws)) - 1
    print(f"  {c:>4.0%}   {a0:.3f}  {b0:.3f}  {p0:.3f}   {100 * (p0 - b0):+.1f} [{100 * d1[lo]:+.1f}, {100 * d1[hi]:+.1f}]"
          f"     {100 * (b0 - a0):+.1f} [{100 * d2[lo]:+.1f}, {100 * d2[hi]:+.1f}]")
