"""Exploratory, written after probe F (no calls; not a test): on the 300 probe changes, how much the views that read
other code than the diff add to PANEL3 together. Gaussian Fisher bound (in-sample, ../jev-headroom/headroom.py) of
PANEL3's pooled evidence alone, + OLD (Jev's reading of the old code, ../jev-regions/), + REV (probe F), + both; and
the within-class correlation of OLD and REV. 100 changes per project, so every number is rough.

    python explore_views.py      # writes explore_views.log"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(EXP / "jev-regions"))
import score_probe as S  # noqa: E402
import score_regions as R  # noqa: E402  (regions(): Jev's readings of the old and new code)
from warf.calibration import approve_logodds  # noqa: E402
H = S.H

out = []


def say(s=""):
    out.append(s); print(s, flush=True)


sample = [json.loads(l) for l in (HERE / "sample.jsonl").open(encoding="utf-8")]
ans = {}
for l in (HERE / "probe.jsonl").open(encoding="utf-8"):
    r = json.loads(l)
    ans[(r["id"], r["view"])] = approve_logodds(min(0.99, max(0.01, r["p_reject"])))
for proj in ("rdb", "ddb", "pp"):
    D = H.PROJ[S.NAME[proj]]
    _, rold = R.regions(proj)
    ids = [r["id"] for r in sample if r["project"] == proj and r["id"] in rold]
    margin, _ = H.panel3_pred(D)
    D2 = dict(D); D2["R"] = dict(D["R"])
    D2["R"]["_P3"] = {i: margin[i] + D["tau"][i] for i in ids}
    D2["R"]["_OLD"] = {i: rold[i] for i in ids}
    D2["R"]["_REV"] = {i: ans[(i, "REV")] for i in ids}
    row = []
    for label, views in (("PANEL3", ["_P3"]), ("+OLD", ["_P3", "_OLD"]), ("+REV", ["_P3", "_REV"]),
                         ("+OLD+REV", ["_P3", "_OLD", "_REV"])):
        dp, _ = H.lda_dprime(D2, views, ids)
        row.append(f"{label} {100 * H.Phi(dp / 2):.1f}%")
    say(f"{S.NAME[proj]} ({len(ids)} changes with an old region): Fisher BA, in-sample: " + "; ".join(row)
        + f"; within-class corr. OLD-REV {S.wcorr(D, D2['R']['_OLD'], D2['R']['_REV'], ids):.2f}")
(HERE / "explore_views.log").write_text("\n".join(out) + "\n", encoding="utf-8")
