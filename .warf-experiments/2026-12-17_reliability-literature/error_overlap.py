"""Error overlap of the three Jev seats on the big test (stored answers, no call).

Each seat alone decides by its own out-of-fold Platt evidence against tau (as part1.py fits it, rep 0).
Reports per class: seat error rates, pairwise P(j wrong | i wrong), Yule's Q on errors, P(all wrong),
2-of-3 majority error against the independence prediction, and PANEL3's error.
"""
import sys
from itertools import combinations
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(r"C:/workdir/warf/WaRF/.warf-experiments/2026-12-15_jev-exploration")
sys.path.insert(0, str(HERE))
import part1 as P1  # noqa: E402

SEATS = P1.SEATS
P = P1.load()
rows = []   # (defective, {seat: wrong}, panel3 wrong)
for n in P1.NAMES:
    D = P[n]["D"]
    for train, test, fits in P[n]["folds"]:
        mp = P1.margins(D, fits, test, "PANEL3")
        for i in test:
            y = D["Y"][i] == -1
            w = {s: ((fits[s].evidence(D["R"][s][i]) - D["tau"][i]) < 0) != y for s in SEATS}
            rows.append((y, w, (mp[i] < 0) != y))


def report(sel, label):
    R = [r for r in rows if sel(r)]
    n = len(R)
    print(f"\n== {label}: {n} changes")
    p = {s: sum(r[1][s] for r in R) / n for s in SEATS}
    for s in SEATS:
        print(f"  {s:<10} error {p[s]:.3f}")
    for a, b in combinations(SEATS, 2):
        both = sum(r[1][a] and r[1][b] for r in R) / n
        n11 = sum(r[1][a] and r[1][b] for r in R); n00 = sum((not r[1][a]) and (not r[1][b]) for r in R)
        n10 = sum(r[1][a] and not r[1][b] for r in R); n01 = sum((not r[1][a]) and r[1][b] for r in R)
        q = (n11 * n00 - n10 * n01) / (n11 * n00 + n10 * n01)
        print(f"  {a}-{b}: P(both) {both:.3f} vs indep. {p[a] * p[b]:.3f}; P({b} wrong | {a} wrong) "
              f"{both / p[a]:.2f}; Yule Q {q:+.2f}")
    allw = sum(all(r[1].values()) for r in R) / n
    maj = sum(sum(r[1].values()) >= 2 for r in R) / n
    pb = p["BOUNDARY"]
    pm = sum(p.values()) / 3
    ind = 3 * pm ** 2 - 2 * pm ** 3
    p3 = sum(r[2] for r in R) / n
    print(f"  all three wrong {allw:.3f} (indep. {p['BOUNDARY'] * p['LOCATE'] * p['CHECKLIST']:.3f})")
    print(f"  2-of-3 majority error {maj:.3f}; independence with mean error {pm:.3f} predicts {ind:.3f}")
    print(f"  PANEL3 error {p3:.3f}; BOUNDARY {pb:.3f}; share of PANEL3 errors where all three seats are wrong "
          f"{sum(r[2] and all(r[1].values()) for r in R) / max(1, sum(r[2] for r in R)):.2f}")
    gain = sum(r[1]["BOUNDARY"] and sum(r[1].values()) < 2 for r in R) / n
    loss = sum((not r[1]["BOUNDARY"]) and sum(r[1].values()) >= 2 for r in R) / n
    print(f"  majority vs BOUNDARY: fixes {gain:.3f}, breaks {loss:.3f}")


report(lambda r: True, "all")
report(lambda r: r[0], "defective (errors = misses)")
report(lambda r: not r[0], "clean (errors = false alarms)")
