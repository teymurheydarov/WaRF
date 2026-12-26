"""Second set of free checks behind README.md: weights fitted once and shipped with WaRF. Stored Jev answers of the three
natural-mix sets only, no model call. EXPLORATORY, as design_checks.py. SHIPPED = seats + size + file type (12 inputs),
fitted on the other two projects (4,000 changes) and applied unchanged to the third.

    py shipped_weights.py      # Python 3.9 with numpy; writes shipped_weights.log and shipped_weights.json
"""
import json
import math
import random
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
src = (HERE / "design_checks.py").read_text(encoding="utf-8")
ns = {"__file__": str(HERE / "design_checks.py"), "__name__": "design_checks"}
exec(src, ns)
SETS, MATCHED, SEATS, mcnemar, fit = ns["SETS"], ns["MATCHED"], ns["SEATS"], ns["mcnemar"], ns["fit"]
out, res = [], {}


def say(s=""):
    out.append(s); print(s, flush=True)


def mat(R):
    return ns["design"](R, "SIZE+TYPE")


one = lambda Z: np.hstack([np.ones((len(Z), 1)), Z])  # noqa: E731
base = lambda y: math.log((y.sum() + 1) / (len(y) - y.sum() + 1))  # noqa: E731
eng = (HERE.parent.parent / "warf" / "engine.py").read_text(encoding="utf-8")


def main():
    import os, sys, tempfile
    os.environ["WARF_HOME"] = tempfile.mkdtemp(prefix="warf-plan-")   # never the repository's .warf/
    vals = {}
    exec("import math\n" + "\n".join(l for l in eng.splitlines() if l.startswith(("P1 ", "P0 ", "P_1", "P_0", "LLR_"))), vals)
    lo, hi = 0.5 * vals["LLR_REJECT"], 0.5 * vals["LLR_APPROVE"]
    Z = {p: mat(R) for p, R in SETS.items()}
    Y = {p: np.array([0.0 if x["defective"] else 1.0 for x in R]) for p, R in SETS.items()}
    T = {p: np.array([x["tau"] for x in R]) for p, R in SETS.items()}
    F = {p: np.array([x["fold"] for x in R]) for p, R in SETS.items()}
    A = {p: np.array([x["added"] for x in R]) for p, R in SETS.items()}
    M = {}
    ship = {}
    for p, R in SETS.items():
        q = [k for k in SETS if k != p]
        Zt, yt = np.vstack([Z[k] for k in q]), np.concatenate([Y[k] for k in q])
        mu, sd = Zt.mean(0), Zt.std(0)
        w = fit(one((Zt - mu) / sd), yt)
        ship[p] = (mu, sd, w, base(yt))
        M[p] = {"SHIPPED": one((Z[p] - mu) / sd) @ w - base(yt) - T[p]}
        r = Z[p][:, :3]
        M[p]["NO LABELS"] = np.clip(r, lo, hi).sum(1) - T[p]
        for a in ("PANEL3", "SIZE+TYPE"):
            m = ns["oof"](R, a); M[p][a] = np.array([m[x["id"]] for x in R])
    right = {p: {a: (v < 0) == (Y[p] == 0) for a, v in M[p].items()} for p in M}
    say(f"F. WaRF today without labels: each seat capped to [{lo:.3f}, {hi:.3f}] (omega 0.5), summed")
    for a in ("NO LABELS", "PANEL3", "SHIPPED", "SIZE+TYPE"):
        pp = [100 * right[p][a].mean() for p in SETS]
        d = sum(int((M[p][a][Y[p] == 0] < 0).sum()) for p in SETS); f = sum(int((M[p][a][Y[p] == 1] < 0).sum()) for p in SETS)
        say(f"  {a:<10} " + " / ".join(f"{b:.2f}" for b in pp) + f"   mean {np.mean(pp):.2f}   defects found {d}, false alarms {f} of 3000")
        res[f"F {a}"] = pp + [d, f]
    for b in ("NO LABELS", "PANEL3"):
        q = [(int((right[p]["SHIPPED"] & ~right[p][b]).sum()), int((right[p][b] & ~right[p]["SHIPPED"]).sum())) for p in SETS]
        u, v = sum(x for x, _ in q), sum(x for _, x in q)
        say(f"  SHIPPED against {b}: {u}:{v} ({q}), p {mcnemar(u, v):.2g}, {100 * (u - v) / 6000:+.2f} pt, discordant {100 * (u + v) / 6000:.1f}%")
        res[f"F vs {b}"] = [u, v]

    say("\nG. Shipped weights as the starting point, then the repository's own judged labels (mean of 5 draws; prior N(shipped, sd^2))")
    for n, share, psd in ((0, 0.0, 1.0), *((n, s, q) for q in (1.0, 0.2) for n, s in ((100, 0.0), (400, 0.0), (400, 0.5), (1800, 0.0)))):
        acc = []
        for p, R in SETS.items():
            mu, sd, w0, b0 = ship[p]
            X = one((Z[p] - mu) / sd)
            bad = one((mat(MATCHED[p]) - mu) / sd)
            D, C = np.where(Y[p] == 0)[0], np.where(Y[p] == 1)[0]
            for draw in range(1 if n in (0, 1800) else 5):
                good = 0
                for k in range(10):
                    te = F[p] == k
                    if n == 0:
                        good += ((X[te] @ w0 - b0 - T[p][te] < 0) == (Y[p][te] == 0)).sum(); continue
                    rnd = random.Random(20261223 + 1000 * n + 10 * draw + k)
                    d, c = [i for i in D if not te[i]], [i for i in C if not te[i]]
                    nb = round(share * n / 2)
                    idx = (d + c) if n == 1800 else rnd.sample(d, n // 2 - nb) + rnd.sample(c, n // 2)
                    Xt, yt = X[idx], Y[p][idx]
                    if nb:
                        Xt = np.vstack([Xt, bad[rnd.sample(range(len(bad)), nb)]]); yt = np.concatenate([yt, np.zeros(nb)])
                    w = fit(Xt, yt, w0[1:], psd)
                    good += ((X[te] @ w - base(yt) - T[p][te] < 0) == (Y[p][te] == 0)).sum()
                acc.append(good / 20)
        say(f"  {n:>4} own labels, sd {psd:g}{', half of the defect labels wrong' if share else ''}: {np.mean(acc):.2f}")
        res[f"G {n} {share} {psd}"] = float(np.mean(acc))

    # H (confidence levels) is confidence.py, which uses WaRF's own decision functions

    say("\nI. Power of a new test, SHIPPED against PANEL3 and against NO LABELS, exact McNemar, two-sided 0.05")
    for b in ("PANEL3", "NO LABELS"):
        u, v = res[f"F vs {b}"]; q = (u + v) / 6000
        for N in (1200, 2400):
            row = []
            for gain in (0.01, 0.015, 0.02, 0.03):
                rng = np.random.default_rng(1); n = rng.binomial(N, q, 4000); x = rng.binomial(n, min(1, 0.5 + gain / (2 * q)))
                row.append(np.mean([k > m - k and mcnemar(k, m - k) < 0.05 for k, m in zip(x, n)]))
            say(f"  against {b}, N {N}, discordant {100 * q:.1f}%: power " + ", ".join(
                f"{g:.0%} at +{100 * d:g}" for g, d in zip(row, (0.01, 0.015, 0.02, 0.03))))
            res[f"I {b} {N}"] = [float(g) for g in row]

    say("\nThe weights fitted on all three projects (log-odds of clean per standard deviation)")
    Zt, yt = np.vstack(list(Z.values())), np.concatenate(list(Y.values()))
    w = fit(one((Zt - Zt.mean(0)) / Zt.std(0)), yt)
    names = ["BOUNDARY", "LOCATE", "CHECKLIST", "ln added", "ln removed", "ln hunks", "header", "test",
             "seats x ln added", "seats x ln hunks", "seats x header", "seats x test"]
    say("  " + ", ".join(f"{n} {x:+.2f}" for n, x in zip(names, w[1:])))
    (HERE / "shipped_weights.log").write_text("\n".join(out) + "\n", encoding="utf-8")
    (HERE / "shipped_weights.json").write_text(json.dumps(res, indent=1), encoding="utf-8")


main()
