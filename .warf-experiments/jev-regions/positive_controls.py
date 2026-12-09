"""Positive controls for score_regions.py (no calls): can its arms show a gain when one exists?

score_regions.predict with synthetic old-code readings in place of Jev's (r_new is Jev's real reading):
  INDEP  an independent informative view: r = y * 0.3 + N(0, 1), d' 0.6, no correlation with PANEL3 within class
         (Gaussian prediction for PANEL3+OLD: +2.4 / +1.7 / +2.4 points, ../jev-headroom/headroom.log);
  NOISE  a pure measure of PANEL3's own noise: r = 0.7 z + sqrt(0.51) N(0, 1), z = PANEL3's evidence standardised
         within its class (rep 0), d' 0, within-class correlation 0.7 (prediction: +7.3 / +8.0 / +7.3; PANEL3+OLD
         should learn a NEGATIVE weight on it);
  NULL   pure noise (prediction 0).
y = +1 clean, -1 defective; every change gets a reading (no new-file gap). Seeded.

    python positive_controls.py      # writes positive_controls.log"""
import math
import random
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
    rnew, _ = S.regions(proj)
    margin, _ = H.panel3_pred(D)
    lam = {i: margin[i] + D["tau"][i] for i in ids}
    mu = {y: statistics.fmean(lam[i] for i in ids if D["Y"][i] == y) for y in (-1, 1)}
    sd = math.sqrt(statistics.fmean((lam[i] - mu[D["Y"][i]]) ** 2 for i in ids))
    rng = random.Random(5)
    views = {"INDEP": {i: D["Y"][i] * 0.3 + rng.gauss(0, 1) for i in ids},
             "NOISE": {i: 0.7 * (lam[i] - mu[D["Y"][i]]) / sd + math.sqrt(0.51) * rng.gauss(0, 1) for i in ids},
             "NULL": {i: rng.gauss(0, 1) for i in ids}}
    say(f"\n=== {name}")
    for v, rold in views.items():
        preds, ws = zip(*(S.predict(D, rnew, rold, rep) for rep in range(5)))
        base = sum(S.cross.ba(D, p["PANEL3"]) for p in preds) / 5
        old = sum(S.cross.ba(D, p["PANEL3+OLD"]) for p in preds) / 5
        w = statistics.median(x for rep in ws for x in rep)
        say(f"  {v:<6} PANEL3 {100 * base:.1f}%  PANEL3+OLD {100 * old:.1f}% ({100 * (old - base):+.1f}),  "
            f"median weight on the view {w:+.3f}")

(HERE / "positive_controls.log").write_text("\n".join(out) + "\n", encoding="utf-8")
