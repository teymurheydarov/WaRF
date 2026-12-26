"""Exploratory, after C5 failed (README.md): the planned secondaries 2-4 and the comparisons that locate C5's failure.
No verdict comes from it.    py explore.py    # writes explore.log"""
import json
import sys
from pathlib import Path

sys.argv = [sys.argv[0], "--c4"]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import score_new as SN  # noqa: E402  (its main is guarded; its helpers and free_checks' functions)

R = [json.loads(l) for l in (HERE / "rows_new.jsonl").open(encoding="utf-8")]
right = SN.rights(R, ("LIN3", "MOS", "FEAT", "MOS-SHUF"))
SN.say("EXPLORATORY (after C5 failed; no verdict)")
for a in ("PANEL3", "LIN3", "MOS-SHUF", "MOS", "FEAT"):
    s = SN.stats(R, right[a])
    SN.say(f"  {a:<9} BA {s['ba']:.1f}%  caught {s['caught']}/1000  false alarms {s['false_alarms']}/1000")
for a, b in (("LIN3", "PANEL3"), ("MOS-SHUF", "LIN3"), ("MOS", "LIN3"), ("MOS", "MOS-SHUF"), ("MOS", "FEAT"),
             ("LIN3", "FEAT")):
    SN.versus(R, a, b, right[a], right[b])
(HERE / "explore.log").write_text("\n".join(SN.out) + "\n", encoding="utf-8")

# the planned secondaries 2-4, the code of score_new.py's main after its gates, reported here as exploratory
import math, random  # noqa: E401,E402
import numpy as np  # noqa: E402
design, fit = SN.design, SN.fit
old = [json.loads(l) for l in (SN.EXP / "2026-12-18_outside-literature" / "rows.jsonl").open(encoding="utf-8")]
old = [x for x in old if x["project"] == "blender"]
SN.say("SECONDARY 2 (exploratory): MOS-M, MOS fitted once on the 2,000 matched rows, applied unchanged")
Zo = design(old, "MOS"); yo = np.array([0.0 if x["defective"] else 1.0 for x in old])
mu, sd = Zo.mean(0), Zo.std(0); sd[sd == 0] = 1.0
w = fit(np.hstack([np.ones((len(old), 1)), (Zo - mu) / sd]), yo)
base = math.log((yo.sum() + 1) / (len(yo) - yo.sum() + 1))
sc = np.hstack([np.ones((len(R), 1)), (design(R, "MOS") - mu) / sd]) @ w
right["MOS-M"] = {x["id"]: (s - base - x["tau"] < 0) == x["defective"] for x, s in zip(R, sc)}
s = SN.stats(R, right["MOS-M"])
SN.say(f"  MOS-M BA {s['ba']:.1f}%  caught {s['caught']}/1000  false alarms {s['false_alarms']}/1000")
SN.versus(R, "MOS-M", "PANEL3", right["MOS-M"], right["PANEL3"])
SN.say("SECONDARY 3 (exploratory): MOS fitted on fewer labelled changes (5 draws from the nine training folds)")
Z = design(R, "MOS"); y = np.array([0.0 if x["defective"] else 1.0 for x in R])
folds = np.array([x["fold"] for x in R])
for size in (100, 200, 400):
    accs = []
    for draw in range(5):
        ok = 0
        for k in range(10):
            tr = np.where(folds != k)[0]; te = folds == k
            sub = np.array(random.Random(20261223 + 1000 * size + 10 * draw + k).sample(list(tr), size))
            m_, s_ = Z[sub].mean(0), Z[sub].std(0); s_[s_ == 0] = 1.0
            w_ = fit(np.hstack([np.ones((size, 1)), (Z[sub] - m_) / s_]), y[sub])
            b_ = math.log((y[sub].sum() + 1) / (size - y[sub].sum() + 1))
            sc_ = np.hstack([np.ones((te.sum(), 1)), (Z[te] - m_) / s_]) @ w_
            xs = [x for x, t in zip(R, te) if t]
            ok += sum((v - b_ - x["tau"] < 0) == x["defective"] for x, v in zip(xs, sc_))
        accs.append(100 * ok / len(R))
    SN.say(f"  {size:>4} labelled changes: BA mean {sum(accs) / 5:.1f}% (draws {min(accs):.1f}-{max(accs):.1f}); "
           f"all 1,800: {SN.stats(R, right['MOS'])['ba']:.1f}%; PANEL3 (calibrated on all 1,800) "
           f"{SN.stats(R, right['PANEL3'])['ba']:.1f}%")
SN.say("SECONDARY 4 (exploratory): descriptive")
d = [x for x in R if x["defective"]]; c = [x for x in R if not x["defective"]]
a4 = {"added lines": SN.auc([x["added"] for x in d], [x["added"] for x in c])}
for st in SN.SEATS:
    a4[st] = SN.auc([-x["r"][st] for x in d], [-x["r"][st] for x in c])
a4["PANEL3 evidence"] = SN.auc([-sum(x["e"].values()) for x in d], [-sum(x["e"].values()) for x in c])
SN.say("  AUC (defective scored more defect-like): " + ", ".join(f"{k} {v:.3f}" for k, v in a4.items()))
for t in ("source", "header", "test"):
    Rt = [x for x in R if x["ftype"] == t]
    if not Rt:
        continue
    nd_t = sum(x["defective"] for x in Rt)
    line = f"  {t:<6} ({nd_t} defective, {len(Rt) - nd_t} clean):"
    for a in ("PANEL3", "LIN3", "MOS", "FEAT"):
        line += (f"  {a} {sum(right[a][x['id']] for x in Rt if x['defective'])}/"
                 f"{sum(right[a][x['id']] for x in Rt if not x['defective'])}")
    SN.say(line + "   (caught / clean right)")
(HERE / "explore.log").write_text("\n".join(SN.out) + "\n", encoding="utf-8")
