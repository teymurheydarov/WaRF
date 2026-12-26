"""Score the MOS-unmatched test once (README.md "Primary analysis", "Secondary", "Controls"). Stored answers only.

The arms use ../2026-12-18_outside-literature/free_checks.py's own functions (design, fit, learned, mcnemar), loaded
from its source. Order: C4 on the stored matched Blender rows (rows.jsonl) before rows_new.jsonl is read; then C5;
then the primary; then the secondaries.

    py score_new.py      # Python 3.9 with numpy; writes score_new.log and score_new.json
    py score_new.py --c4 # C4 only (stored data)
"""
import json
import math
import random
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
FC = EXP / "2026-12-18_outside-literature" / "free_checks.py"
ns = {"__file__": str(FC)}
exec(FC.read_text(encoding="utf-8").split("rows = [json.loads")[0], ns)
mcnemar, fit, design, learned, SEATS = ns["mcnemar"], ns["fit"], ns["design"], ns["learned"], ns["SEATS"]
out, res = [], {}


def say(s=""):
    out.append(s); print(s, flush=True)


def rights(R, arms):
    key = lambda x: x["id"]  # noqa: E731
    right = {"PANEL3": {key(x): (sum(x["e"].values()) - x["tau"] < 0) == x["defective"] for x in R}}
    for arm in arms:
        m = learned(R, arm)
        right[arm] = {key(x): (m[(x["project"], x["id"])] < 0) == x["defective"] for x in R}
    return right


def stats(R, ok):
    d = [x for x in R if x["defective"]]; c = [x for x in R if not x["defective"]]
    rec = sum(ok[x["id"]] for x in d) / len(d); spec = sum(ok[x["id"]] for x in c) / len(c)
    return {"acc": 100 * sum(ok.values()) / len(R), "ba": 50 * (rec + spec), "caught": sum(ok[x["id"]] for x in d),
            "false_alarms": sum(not ok[x["id"]] for x in c)}


def versus(R, a, b, ra, rb, label=None):
    u = sum(ra[x["id"]] and not rb[x["id"]] for x in R); v = sum(rb[x["id"]] and not ra[x["id"]] for x in R)
    p = mcnemar(u, v)
    sa, sb = stats(R, ra), stats(R, rb)
    say(f"  {label or a + ' vs ' + b}: {sa['ba']:.1f} vs {sb['ba']:.1f} ({sa['ba'] - sb['ba']:+.1f} pt); "
        f"right alone {u} vs {v}, exact McNemar p {p:.3g}")
    return {"a": a, "b": b, "ba_a": sa["ba"], "ba_b": sb["ba"], "n10": u, "n01": v, "p": p}


def auc(P, N):
    return sum((a > b) + 0.5 * (a == b) for a in P for b in N) / (len(P) * len(N))


def main():
    # C4: the scorer reproduces the 18 December values on the stored matched Blender set
    old = [json.loads(l) for l in (EXP / "2026-12-18_outside-literature" / "rows.jsonl").open(encoding="utf-8")]
    old = [x for x in old if x["project"] == "blender"]
    r_old = rights(old, ("MOS", "FEAT"))
    # compared as free_checks.log printed them (format .1f) and as right counts out of 2,000 (1,486 / 1,525 / 1,331:
    # PANEL3 74.30%, MOS 76.25%, FEAT 66.55%, from free_checks' own functions on 2026-12-20, blender_numbers.py)
    got = {a: f"{stats(old, r_old[a])['acc']:.1f} ({sum(r_old[a].values())})" for a in r_old}
    want = {"PANEL3": "74.3 (1486)", "MOS": "76.2 (1525)", "FEAT": "66.5 (1331)"}
    c4 = got == want
    say(f"C4 (stored matched Blender set): {got}, expected {want}: {'PASS' if c4 else 'FAIL'}")
    res["C4"] = {"got": got, "want": want, "pass": c4}
    if not c4:
        raise SystemExit("C4 failed: the new set is not read")
    if sys.argv[1:] == ["--c4"]:
        return

    R = [json.loads(l) for l in (HERE / "rows_new.jsonl").open(encoding="utf-8")]
    nd = sum(x["defective"] for x in R)
    assert len(R) == 2000 and nd == 1000 and len({x["id"] for x in R}) == 2000
    say(f"new set: {len(R)} changes ({nd} defective, {len(R) - nd} clean), Blender, 10 folds, repetition 0")
    right = rights(R, ("MOS", "FEAT", "MOS-SHUF"))
    for a in ("PANEL3", "MOS", "FEAT", "MOS-SHUF"):
        s = stats(R, right[a])
        say(f"  {a:<9} BA {s['ba']:.1f}%  caught {s['caught']}/1000  false alarms {s['false_alarms']}/1000")
        res.setdefault("arms", {})[a] = s

    # C5: shuffled features must not beat PANEL3 significantly
    c5r = versus(R, "MOS-SHUF", "PANEL3", right["MOS-SHUF"], right["PANEL3"], "C5, MOS-SHUF vs PANEL3")
    c5 = not (c5r["n10"] > c5r["n01"] and c5r["p"] < 0.05)
    say(f"C5 {'PASS' if c5 else 'FAIL'}")
    res["C5"] = {**c5r, "pass": c5}
    if not c5:
        (HERE / "score_new.log").write_text("\n".join(out) + "\n", encoding="utf-8")
        raise SystemExit("C5 failed: the primary is not read")

    say("PRIMARY")
    pr = versus(R, "MOS", "PANEL3", right["MOS"], right["PANEL3"])
    ahead = pr["n10"] > pr["n01"]
    verdict = "MOS wins" if ahead and pr["p"] < 0.05 else ("not shown" if ahead else "no case")
    say(f"  verdict: {verdict}")
    res["primary"] = {**pr, "verdict": verdict}

    say("SECONDARY 1: is the gain more than diff statistics?")
    s1 = [versus(R, "MOS", "FEAT", right["MOS"], right["FEAT"]),
          versus(R, "PANEL3", "FEAT", right["PANEL3"], right["FEAT"])]
    res["secondary1"] = s1
    row = ("MOS wins; MOS ahead of FEAT with p < 0.05" if verdict == "MOS wins" and s1[0]["n10"] > s1[0]["n01"]
           and s1[0]["p"] < 0.05 else "MOS wins; otherwise" if verdict == "MOS wins" else "not shown or no case")
    say(f"  row of the reading table: {row}")
    res["reading_row"] = row

    say("SECONDARY 2: MOS-M (MOS fitted once on the 2,000 matched rows, applied unchanged)")
    Zo = design(old, "MOS"); yo = np.array([0.0 if x["defective"] else 1.0 for x in old])
    mu, sd = Zo.mean(0), Zo.std(0); sd[sd == 0] = 1.0
    w = fit(np.hstack([np.ones((len(old), 1)), (Zo - mu) / sd]), yo)
    base = math.log((yo.sum() + 1) / (len(yo) - yo.sum() + 1))
    Zn = design(R, "MOS")
    sc = np.hstack([np.ones((len(R), 1)), (Zn - mu) / sd]) @ w
    right["MOS-M"] = {x["id"]: (s - base - x["tau"] < 0) == x["defective"] for x, s in zip(R, sc)}
    s2 = versus(R, "MOS-M", "PANEL3", right["MOS-M"], right["PANEL3"])
    say(f"  MOS-M caught {stats(R, right['MOS-M'])['caught']}/1000, false alarms "
        f"{stats(R, right['MOS-M'])['false_alarms']}/1000")
    res["secondary2"] = s2

    say("SECONDARY 3: MOS fitted on fewer labelled changes (subsamples of the nine training folds, 5 draws)")
    Z = design(R, "MOS"); y = np.array([0.0 if x["defective"] else 1.0 for x in R])
    folds = np.array([x["fold"] for x in R]); lc = {}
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
                ok += sum((s - b_ - x["tau"] < 0) == x["defective"] for x, s in zip(xs, sc_))
            accs.append(100 * ok / len(R))
        lc[size] = accs
        say(f"  {size:>4} labelled changes: BA mean {sum(accs) / 5:.1f}% (draws {min(accs):.1f}-{max(accs):.1f}); "
            f"all 1,800: {stats(R, right['MOS'])['ba']:.1f}%")
    res["secondary3"] = lc

    say("SECONDARY 4: descriptive")
    d = [x for x in R if x["defective"]]; c = [x for x in R if not x["defective"]]
    a4 = {"added lines": auc([x["added"] for x in d], [x["added"] for x in c])}
    for s in SEATS:
        a4[s] = auc([-x["r"][s] for x in d], [-x["r"][s] for x in c])
    a4["PANEL3 evidence"] = auc([-sum(x["e"].values()) for x in d], [-sum(x["e"].values()) for x in c])
    say("  AUC (defective scored more defect-like): " + ", ".join(f"{k} {v:.3f}" for k, v in a4.items()))
    res["auc"] = a4
    res["per_type"] = {}
    for t in ("source", "header", "test"):
        Rt = [x for x in R if x["ftype"] == t]
        nd_t = sum(x["defective"] for x in Rt)
        if not Rt:
            continue
        line = f"  {t:<6} ({nd_t} defective, {len(Rt) - nd_t} clean):"
        for a in ("PANEL3", "MOS", "FEAT"):
            okd = sum(right[a][x["id"]] for x in Rt if x["defective"]); okc = sum(right[a][x["id"]] for x in Rt if not x["defective"])
            line += f"  {a} caught {okd}, clean right {okc}"
            res["per_type"].setdefault(t, {})[a] = {"caught": okd, "clean_right": okc, "defective": nd_t,
                                                    "clean": len(Rt) - nd_t}
        say(line)
    (HERE / "score_new.log").write_text("\n".join(out) + "\n", encoding="utf-8")
    (HERE / "score_new.json").write_text(json.dumps(res, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
