"""Addendum to score_regions.py, written after its result (development; stored answers, no calls).

The old code turned out to carry label signal of its own (r_old AUC 0.67-0.71) rather than Jev's noise. Questions
this raises, answered here and nowhere else:
  1. Is that only the file type? r_old's AUC within source files and within headers.
  2. How much of PANEL3's separation is already in Jev's reading of the old code? Gaussian: the separation PANEL3
     keeps given r_old, d'^2 = (d1 - rho d2)^2 / (1 - rho^2); and PANEL3's AUC within terciles of r_old.
  3. The ceiling of the region views: Fisher bound (in-sample and 10-fold) of PANEL3's seats + r_new + r_old.

    python addendum.py      # writes addendum.log"""
import math
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import score_regions as S  # noqa: E402
H = S.H

out = []


def say(s=""):
    out.append(s); print(s, flush=True)


for name, proj in S.FILES.items():
    D = H.PROJ[name]
    ids = D["ids"]
    rnew, rold = S.regions(proj)
    both = [i for i in ids if i in rold]
    P = [i for i in both if D["Y"][i] == -1]; N = [i for i in both if D["Y"][i] == 1]
    t = {i: H.ftype(D["items"][i]["file"]) for i in ids}
    say(f"\n=== {name} ({len(P)} defective, {len(N)} clean with an old region)")
    for k in ("source", "header"):
        Pk = [i for i in P if t[i] == k]; Nk = [i for i in N if t[i] == k]
        if len(Pk) >= 20 and len(Nk) >= 20:
            say(f"  r_old AUC within {k}: {H.auc({i: -rold[i] for i in Pk + Nk}, Pk, Nk):.3f} ({len(Pk)}/{len(Nk)});"
                f"  PANEL3 evidence within {k}: see ../jev-headroom/strata.log")
    margin, _ = H.panel3_pred(D)
    lam = {i: margin[i] + D["tau"][i] for i in ids}
    # Gaussian decomposition on the changes with both readings
    D2 = dict(D); D2["R"] = dict(D["R"]); D2["R"]["_lam"] = lam; D2["R"]["_old"] = rold; D2["R"]["_new"] = rnew
    S2, dmu, _ = H.cov_within(D2, ["_lam", "_old"], both)
    d1 = dmu[0] / math.sqrt(S2[0][0]); d2 = dmu[1] / math.sqrt(S2[1][1])
    rho = S2[0][1] / math.sqrt(S2[0][0] * S2[1][1])
    keep = (d1 - rho * d2) ** 2 / (1 - rho ** 2)
    say(f"  PANEL3 evidence d' {d1:.3f}, r_old d' {d2:.3f}, within-class rho {rho:.2f}: PANEL3 keeps d' "
        f"{math.sqrt(keep):.3f} given r_old ({100 * keep / d1 ** 2:.0f}% of its d'^2)")
    order = sorted(both, key=lambda i: rold[i])
    row = []
    for k in range(3):
        sub = order[k * len(order) // 3:(k + 1) * len(order) // 3]
        Ps = [i for i in sub if D["Y"][i] == -1]; Ns = [i for i in sub if D["Y"][i] == 1]
        row.append(f"{H.auc({i: -lam[i] for i in sub}, Ps, Ns):.3f} ({len(Ps)}/{len(Ns)})")
    say(f"  PANEL3 AUC within terciles of r_old (riskiest old code first): {' | '.join(row)}"
        f"; overall on these changes {H.auc({i: -lam[i] for i in both}, P, N):.3f}")
    # Fisher ceiling with the region views; the changes without an old region left out
    D3 = dict(D); D3["ids"] = both
    D3["folds"] = [[[i for i in f if i in rold] for f in rep] for rep in D["folds"]]
    for label, seats in (("PANEL3 seats", list(H.P3)), ("PANEL3 seats + r_new + r_old", list(H.P3) + ["_new", "_old"]),
                         ("all 8 seats + r_new + r_old", list(H.SEATS) + ["_new", "_old"])):
        D3["R"] = D2["R"]
        dp, _ = H.lda_dprime(D3, seats, both)
        say(f"  {label:<30} Fisher BA bound {100 * H.Phi(dp / 2):.1f}% in-sample, {100 * H.lda_cv(D3, seats):.1f}% 10-fold")

(HERE / "addendum.log").write_text("\n".join(out) + "\n", encoding="utf-8")
