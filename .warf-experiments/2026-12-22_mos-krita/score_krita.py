"""Score the Krita confirmation once (README.md "Analysis", "Gates"). Stored answers only.

The arms, the fit and the McNemar test are those of ../2026-12-20_mos-unmatched/score_new.py. The gates K4 to K6 run
first and print nothing about any arm of the new set; a failure stops the script there.

    py score_krita.py                 # Python 3.9 with numpy; score.log, score.json
    py score_krita.py --rehearse      # the same code on Blender's natural-mix rows (known numbers); writes nothing
    py score_krita.py --rehearse-fail # as above with the control replaced by MOS itself: K5 must stop the script
"""
import json
import math
import random
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP / "2026-12-20_mos-unmatched"))
import score_new as SN  # noqa: E402

ARMS = ("LIN3", "MOS", "FEAT", "MOS-SHUF")
STORED = {"krita": {"PANEL3": 1398, "LIN3": 1389, "MOS": 1482, "FEAT": 1263, "MOS-SHUF": 1389},
          "blender natural mix": {"PANEL3": 1529, "LIN3": 1563, "MOS": 1594, "FEAT": 1515, "MOS-SHUF": 1557}}
say, res = SN.say, {}


def lines(path):
    return [json.loads(l) for l in path.open(encoding="utf-8")]


def once(train, test):
    """MOS fitted on all rows of train, applied to test unchanged."""
    Z = SN.design(train, "MOS"); y = np.array([0.0 if x["defective"] else 1.0 for x in train])
    mu, sd = Z.mean(0), Z.std(0); sd[sd == 0] = 1.0
    w = SN.fit(np.hstack([np.ones((len(y), 1)), (Z - mu) / sd]), y)
    base = math.log((y.sum() + 1) / (len(y) - y.sum() + 1))
    s = np.hstack([np.ones((len(test), 1)), (SN.design(test, "MOS") - mu) / sd]) @ w
    return {x["id"]: (v - base - x["tau"] < 0) == x["defective"] for x, v in zip(test, s)}


def holm(ps):
    """Holm's step-down adjusted p values, in the order given."""
    order, adj, top = sorted(range(len(ps)), key=lambda i: ps[i]), [0.0] * len(ps), 0.0
    for rank, i in enumerate(order):
        top = max(top, min(1.0, (len(ps) - rank) * ps[i]))
        adj[i] = top
    return adj


def main(mode):
    big = lines(EXP / "2026-12-18_outside-literature" / "rows.jsonl")
    blender = lines(EXP / "2026-12-20_mos-unmatched" / "rows_new.jsonl")
    for name, R0 in (("krita", [x for x in big if x["project"] == "krita"]), ("blender natural mix", blender)):
        got = {a: int(sum(v.values())) for a, v in SN.rights(R0, ARMS).items()}
        ok = got == STORED[name]
        say(f"K4 (stored {name}): {got}: {'PASS' if ok else 'FAIL, expected ' + str(STORED[name])}")
        if not ok:
            raise SystemExit("K4 failed: the new set is not read")
    R = blender if mode else lines(HERE / "rows.jsonl")
    assert len(R) == 2000 and sum(x["defective"] for x in R) == 1000 and len({x["id"] for x in R}) == 2000
    right = SN.rights(R, ARMS)
    control = right["MOS"] if mode == "--rehearse-fail" else right["MOS-SHUF"]
    u = int(sum(control[i] and not right["LIN3"][i] for i in control))
    v = int(sum(right["LIN3"][i] and not control[i] for i in control))
    p = SN.mcnemar(u, v)
    k5 = not (u > v and p < 0.05)
    say(f"K5 (shuffled features against LIN3): right alone {u} vs {v}, p {p:.3g}: {'PASS' if k5 else 'FAIL'}")
    if not k5:
        raise SystemExit("K5 failed: no arm is read")
    lab = [x["defective"] for x in R]
    random.Random(20261222).shuffle(lab)
    perm = SN.rights([{**x, "defective": d} for x, d in zip(R, lab)], ("LIN3", "MOS"))
    acc = {a: 100 * sum(perm[a].values()) / len(R) for a in ("LIN3", "MOS")}
    k6 = all(46.6 <= a <= 53.4 for a in acc.values())
    say(f"K6 (permuted labels): LIN3 {acc['LIN3']:.1f}%, MOS {acc['MOS']:.1f}%: {'PASS' if k6 else 'FAIL'}")
    if not k6:
        raise SystemExit("K6 failed: no arm is read")

    say("ARMS")
    for a in ("PANEL3", "LIN3", "MOS", "FEAT", "MOS-SHUF"):
        res[a] = s = SN.stats(R, right[a])
        say(f"  {a:<9} BA {s['ba']:.2f}%  caught {s['caught']}/1000  false alarms {s['false_alarms']}/1000")
    say("PRIMARY")
    pr = SN.versus(R, "MOS", "LIN3", right["MOS"], right["LIN3"])
    ahead = pr["n10"] > pr["n01"]
    res["verdict"] = "confirmed" if ahead and pr["p"] < 0.05 else "not shown" if ahead else "no case"
    say(f"  verdict: {res['verdict']}")
    say("SECONDARY (Holm over the three)")
    sec = [SN.versus(R, a, b, right[a], right[b]) for a, b in (("LIN3", "PANEL3"), ("MOS", "PANEL3"), ("MOS", "FEAT"))]
    for s, q in zip(sec, holm([s["p"] for s in sec])):
        s["p_holm"] = q
        say(f"  {s['a']} vs {s['b']}: Holm p {q:.3g}{', significant' if q < 0.05 and s['n10'] > s['n01'] else ''}")
    res["primary"], res["secondary"] = pr, sec
    say("DESCRIPTIVE")
    if not mode:
        right["MOS-B"] = once(blender, R)
        res["MOS-B"] = SN.versus(R, "MOS-B", "PANEL3", right["MOS-B"], right["PANEL3"], "MOS-B (fitted on Blender) vs PANEL3")
    Z, y = SN.design(R, "MOS"), np.array([0.0 if x["defective"] else 1.0 for x in R])
    folds = np.array([x["fold"] for x in R])
    for size in (100, 200, 400):
        accs = []
        for draw in range(5):
            good = 0
            for k in range(10):
                tr = list(np.where(folds != k)[0])
                sub = [R[i] for i in random.Random(20261223 + 1000 * size + 10 * draw + k).sample(tr, size)]
                good += sum(once(sub, [x for x in R if x["fold"] == k]).values())
            accs.append(100 * good / len(R))
        res[f"labels {size}"] = accs
        say(f"  MOS on {size} labels: mean {sum(accs) / 5:.1f}% (draws {min(accs):.1f}-{max(accs):.1f})")
    d = [x for x in R if x["defective"]]; c = [x for x in R if not x["defective"]]
    score = {"added lines": lambda x: x["added"], "PANEL3 evidence": lambda x: -sum(x["e"].values()),
             **{s: (lambda x, s=s: -x["r"][s]) for s in SN.SEATS}}
    res["auc"] = {k: SN.auc([f(x) for x in d], [f(x) for x in c]) for k, f in score.items()}
    say("  AUC: " + ", ".join(f"{k} {a:.3f}" for k, a in res["auc"].items()))
    for t in ("source", "header", "test"):
        T = [x for x in R if x["ftype"] == t]
        n = sum(x["defective"] for x in T)
        say(f"  {t} ({n} defective, {len(T) - n} clean), caught / clean passed: " + "; ".join(
            f"{a} {sum(right[a][x['id']] for x in T if x['defective'])}/"
            f"{sum(right[a][x['id']] for x in T if not x['defective'])}" for a in ("PANEL3", "LIN3", "MOS", "FEAT")))
    if not mode:
        (HERE / "score.log").write_text("\n".join(SN.out) + "\n", encoding="utf-8")
        (HERE / "score.json").write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--rehearse"], ["--rehearse-fail"]):
        raise SystemExit(__doc__)
    main(sys.argv[1] if sys.argv[1:] else "")
