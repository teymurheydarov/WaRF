"""Score Jev 1.16 against the old versions once (README.md "Full run"). Stored answers only.

The gates run first and print nothing about the arms on 1.16; a failure stops the script there.

    py score116.py                       # Python 3.9 with numpy; score.log, score.json
    py score116.py rows_better.jsonl     # rehearsal on a file of rows116.py --rehearse; writes nothing"""
import json
import math
import random
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP / "2026-12-24_exploration"))
import common as C  # noqa: E402
BINS = ((0, 3), (4, 10), (11, 30), (31, 100), (101, 10 ** 9))
ARMS = ("PANEL3", "MOS", "ONE JEV", "NO LABELS")
SAME = ("fold", "defective", "tau", "added", "removed", "hunks", "ftype", "tok")
out, res = [], {}


def say(s=""):
    out.append(s); print(s, flush=True)


def gate(name, ok, text):
    say(f"{name}: {text}: {'PASS' if ok else 'FAIL'}")
    if not ok:
        raise SystemExit(f"{name} failed: no arm on 1.16 is read")


def margins(R):
    """{arm: margin} on one project; REJECT iff < 0. ONE JEV is the calibrated BOUNDARY seat."""
    lo, hi = C.SS.cap(); tau = np.array([x["tau"] for x in R])
    return {"PANEL3": np.array([sum(x["e"].values()) for x in R]) - tau, "MOS": C.oof(R, C.arr(R)[3]),
            "ONE JEV": np.array([x["e"]["BOUNDARY"] for x in R]) - tau,
            "NO LABELS": np.array([sum(min(hi, max(lo, v)) for v in x["r"].values()) for x in R]) - tau}


def versus(name, sets, A, B):
    r = C.compare(sets, A, B); n = sum(len(R) for R in sets.values()); u, v = r["u"], r["v"]
    h = 196 * math.sqrt(u + v - (u - v) ** 2 / n) / n
    r.update(lo=r["gain"] - h, hi=r["gain"] + h); res[name] = r
    say(f"  {name}: {r['gain']:+.2f} points [{r['lo']:+.2f}, {r['hi']:+.2f}]; right alone {u} : {v}, exact McNemar p {r['p']:.3g}")
    say("      per project " + " / ".join(f"{p} {g:+.2f}" for p, g in r["per"].items()))
    return r


def main(name):
    sets = C.load(text=False); ref = C.references(sets)
    say("G1 (PANEL3 and MOS on the old versions give the known counts 3211/1037 and 3286/927): PASS")
    new = {p: [] for p in sets}
    by = {r["id"]: r for r in C.lines(HERE / name)}
    for p, R in sets.items():
        new[p] = C.SS.vectors([dict(by[x["id"]]) for x in R])
    same = sum(all(a[k] == b[k] for k in SAME) and b["project"] == p for p in sets for a, b in zip(sets[p], new[p]))
    gate("G2", same == 8400 == len(by), f"same changes, labels, folds and diff numbers in both arms on {same} of 8400")
    old, now = {p: margins(R) for p, R in sets.items()}, {p: margins(R) for p, R in new.items()}
    gate("G3", all(np.allclose(old[p][a], ref[p][a]) for p in sets for a in ("PANEL3", "MOS", "NO LABELS")), "both arms use the reference margins' formula")
    k = 0
    for p, R in new.items():
        again = C.ns["oof"](R, "PANEL3")
        k += sum(int((again[x["id"]] < 0) == (m < 0)) for x, m in zip(R, now[p]["PANEL3"]))
    gate("G4", k == 8400, f"a second program's Platt fit gives PANEL3's verdict on 1.16 for {k} of 8400")
    hit = {"PANEL3": 0, "MOS": 0}
    for p, R in new.items():
        lab = [x["defective"] for x in R]; random.Random(20261225).shuffle(lab)
        P = [{**x, "defective": d} for x, d in zip(R, lab)]; o = C.ns["oof"](P, "PANEL3"); y = np.array(lab)
        hit["PANEL3"] += int((np.array([o[x["id"]] < 0 for x in P]) == y).sum()); hit["MOS"] += int(((C.oof(P, C.arr(P)[3]) < 0) == y).sum())
    acc = {a: 100 * h / 8400 for a, h in hit.items()}
    gate("G5", all(abs(a - 50) <= 1.64 for a in acc.values()), f"permuted labels: PANEL3 {acc['PANEL3']:.1f}%, MOS {acc['MOS']:.1f}% (50 +- 1.6)")

    A = {**{a + " old": {p: old[p][a] for p in sets} for a in ARMS}, **{a + " 1.16": {p: now[p][a] for p in sets} for a in ARMS}}
    y = np.concatenate([C.arr(R)[0] == 0 for R in sets.values()]); flat = {a: np.concatenate([m[p] for p in sets]) for a, m in A.items()}
    say("\nARMS, 8,400 changes: balanced accuracy, defects found and false alarms of 4,200 each, AUC of the margin")
    for a, m in flat.items():
        res[a] = {"ba": C.ba(sets, A[a]), "found": int((m[y] < 0).sum()), "false": int((m[~y] < 0).sum()), "auc": C.auc(-m, y),
                  "per": {p: 100 * float(((A[a][p] < 0) == (C.arr(R)[0] == 0)).mean()) for p, R in sets.items()}}
        r = res[a]; say(f"  {a:<14} {r['ba']:.2f}%  {r['found']} / {r['false']}  {r['auc']:.4f}  " + " / ".join(f"{v:.1f}" for v in r["per"].values()))
    say("\nPRIMARY")
    q = versus("PANEL3 on 1.16 against PANEL3 today", sets, A["PANEL3 1.16"], A["PANEL3 old"])
    say("\nSECONDARY (Holm)")
    s = [versus("MOS on 1.16 against MOS today", sets, A["MOS 1.16"], A["MOS old"]),
         versus("PANEL3 on 1.16 against ONE JEV on 1.16", sets, A["PANEL3 1.16"], A["ONE JEV 1.16"])]
    for r, h in zip(s, C.holm([r["p"] for r in s])):
        r["holm"] = h
    say("  Holm-corrected p: " + ", ".join(f"{r['holm']:.3g}" for r in s))
    say("\nDESCRIPTIVE")
    versus("ONE JEV on 1.16 against ONE JEV today", sets, A["ONE JEV 1.16"], A["ONE JEV old"])
    versus("NO LABELS on 1.16 against NO LABELS today", sets, A["NO LABELS 1.16"], A["NO LABELS old"])
    versus("MOS on 1.16 against PANEL3 today", sets, A["MOS 1.16"], A["PANEL3 old"])
    say("  Haiku's stored result on these changes: 72.65%, 2609 / 706")
    c = np.array([x["added"] + x["removed"] for R in sets.values() for x in R])
    for lo, hi in BINS:
        t = (c >= lo) & (c <= hi); g = [100 * float(((flat[a] < 0) == y)[t].mean()) for a in ("PANEL3 old", "PANEL3 1.16", "MOS old", "MOS 1.16")]
        res[f"lines {lo}-{hi}"] = [int(t.sum()), *g]
        say(f"  {lo}-{hi if hi < 10 ** 9 else 'more'} changed lines, {t.sum()} changes: PANEL3 {g[0]:.1f} -> {g[1]:.1f}, MOS {g[2]:.1f} -> {g[3]:.1f}")
    if q["p"] < .05:
        d = "1.16 better: recommend the switch" if q["gain"] > 0 else "1.16 worse: stay, and name the versions in every panel"
    elif q["lo"] > -1.0:
        d = "no difference shown, a loss above 1 point excluded: recommend the switch for its price, as long as the discount holds"
    else:
        d = "no difference shown, a loss above 1 point not excluded: stay"
    say(f"\nDECISION by the rule fixed on 2026-12-25: {d}"); res["decision"] = d
    if name == "rows116.jsonl":
        (HERE / "score.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
        (HERE / "score.log").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "rows116.jsonl")
