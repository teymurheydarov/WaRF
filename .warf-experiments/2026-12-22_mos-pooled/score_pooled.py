"""Score the pooled confirmation once (README.md "Analysis", "Gates"). Stored answers only.

Every arm is fitted per project (../2026-12-20_mos-unmatched/score_new.py's rights, on that project's rows alone); only
right and wrong decisions are pooled. The gates K4 to K6 run first and print nothing about any arm of the new sets; a
failure stops the script there.

    py score_pooled.py                 # Python 3.9 with numpy; score.log, score.json
    py score_pooled.py --rehearse      # the same code on the two stored size-matched sets (known numbers); writes nothing
    py score_pooled.py --rehearse-fail # as above with the control replaced by MOS itself: K5 must stop the script
"""
import json
import random
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP / "2026-12-22_mos-krita"))
import score_krita as SK  # noqa: E402
SN, ARMS, lines, once, holm = SK.SN, SK.ARMS, SK.lines, SK.once, SK.holm

STORED = {**SK.STORED, "cataclysm": {"PANEL3": 1440, "LIN3": 1443, "MOS": 1502, "FEAT": 1305, "MOS-SHUF": 1441}}
PROJECTS = {"krita": EXP / "2026-12-22_mos-krita" / "rows.jsonl", "cataclysm": HERE / "rows.jsonl"}
ALL = ("PANEL3",) + ARMS
BINS = ((1, 3), (4, 10), (11, 30), (31, 100), (101, 10 ** 9))
say, res = SN.say, {}


def alone(a, b):
    """(changes only a decides rightly, changes only b does)."""
    return sum(a[i] and not b[i] for i in a), sum(b[i] and not a[i] for i in a)


def arms_table(R, right, where):
    say(f"ARMS, {where}")
    n = len(R) // 2
    for a in ALL:
        s = SN.stats(R, right[a])
        res.setdefault("arms", {}).setdefault(where, {})[a] = s
        say(f"  {a:<9} BA {s['ba']:.2f}%  caught {s['caught']}/{n}  false alarms {s['false_alarms']}/{n}")


def main(mode):
    big = lines(EXP / "2026-12-18_outside-literature" / "rows.jsonl")
    blender = lines(EXP / "2026-12-20_mos-unmatched" / "rows_new.jsonl")
    matched = {p: [x for x in big if x["project"] == p] for p in PROJECTS}
    for name, R0 in (*matched.items(), ("blender natural mix", blender)):
        got = {a: int(sum(v.values())) for a, v in SN.rights(R0, ARMS).items()}
        ok = got == STORED[name]
        say(f"K4 (stored {name}): {got}: {'PASS' if ok else 'FAIL, expected ' + str(STORED[name])}")
        if not ok:
            raise SystemExit("K4 failed: the new sets are not read")

    sets = matched if mode else {p: lines(f) for p, f in PROJECTS.items()}
    for p, R in sets.items():
        assert len(R) == 2000 and sum(x["defective"] for x in R) == 1000 and {x["project"] for x in R} == {p}
    both = [x for R in sets.values() for x in R]
    assert len({x["id"] for x in both}) == 4000
    per = {p: SN.rights(R, ARMS) for p, R in sets.items()}
    right = {a: {i: ok for p in sets for i, ok in per[p][a].items()} for a in ALL}

    u, v = alone(right["MOS" if mode == "--rehearse-fail" else "MOS-SHUF"], right["LIN3"])
    p = SN.mcnemar(u, v)
    k5 = not (u > v and p < 0.05)
    say(f"K5 (shuffled features against LIN3, pooled): right alone {u} vs {v}, p {p:.3g}: {'PASS' if k5 else 'FAIL'}")
    if not k5:
        raise SystemExit("K5 failed: no arm is read")
    for name, R in sets.items():
        lab = [x["defective"] for x in R]
        random.Random(20261222).shuffle(lab)
        perm = SN.rights([{**x, "defective": d} for x, d in zip(R, lab)], ("LIN3", "MOS"))
        acc = {a: 100 * sum(perm[a].values()) / len(R) for a in ("LIN3", "MOS")}
        k6 = all(46.6 <= a <= 53.4 for a in acc.values())
        say(f"K6 (permuted labels, {name}): LIN3 {acc['LIN3']:.1f}%, MOS {acc['MOS']:.1f}%: {'PASS' if k6 else 'FAIL'}")
        if not k6:
            raise SystemExit("K6 failed: no arm is read")

    arms_table(both, right, "both projects")
    say("PRIMARY (both projects)")
    pr = SN.versus(both, "MOS", "LIN3", right["MOS"], right["LIN3"])
    ahead = pr["n10"] > pr["n01"]
    res["verdict"] = "confirmed" if ahead and pr["p"] < 0.05 else "not shown" if ahead else "no case"
    say(f"  verdict: {res['verdict']}")
    pairs = (("LIN3", "PANEL3"), ("MOS", "PANEL3"), ("MOS", "FEAT"))
    say("SECONDARY (both projects, Holm over the three)")
    sec = [SN.versus(both, a, b, right[a], right[b]) for a, b in pairs]
    for s, q in zip(sec, holm([s["p"] for s in sec])):
        s["p_holm"] = q
        say(f"  {s['a']} vs {s['b']}: Holm p {q:.3g}{', significant' if q < 0.05 and s['n10'] > s['n01'] else ''}")
    res["primary"], res["secondary"] = pr, sec

    say("DESCRIPTIVE")
    res["per_project"], res["bins"], res["auc"] = {}, {}, {}
    for name, R in sets.items():
        arms_table(R, per[name], name)
        res["per_project"][name] = [SN.versus(R, a, b, per[name][a], per[name][b]) for a, b in (("MOS", "LIN3"),) + pairs]
        d = [x for x in R if x["defective"]]; c = [x for x in R if not x["defective"]]
        score = {"added lines": lambda x: x["added"], "PANEL3 evidence": lambda x: -sum(x["e"].values()),
                 **{s: (lambda x, s=s: -x["r"][s]) for s in SN.SEATS}}
        res["auc"][name] = {k: SN.auc([f(x) for x in d], [f(x) for x in c]) for k, f in score.items()}
        say("  AUC: " + ", ".join(f"{k} {a:.3f}" for k, a in res["auc"][name].items()))
    signs = {n: int(q[0]["n10"] - q[0]["n01"]) for n, q in res["per_project"].items()}
    say(f"  MOS against LIN3, right alone minus wrong alone per project: {signs}"
        + (" (OPPOSITE DIRECTIONS)" if min(signs.values()) < 0 < max(signs.values()) else ""))
    for where, R in (("both projects", both), *sets.items()):
        for lo, hi in BINS:
            T = [x for x in R if lo <= x["added"] <= hi]
            nd = sum(x["defective"] for x in T)
            row = {a: (sum(right[a][x["id"]] for x in T if x["defective"]),
                       sum(not right[a][x["id"]] for x in T if not x["defective"])) for a in ALL}
            res["bins"].setdefault(where, []).append({"lo": lo, "hi": hi, "d": nd, "c": len(T) - nd, "arms": row})
            say(f"  {where}, {lo}-{hi if hi < 10 ** 9 else ''} added lines ({nd} defective, {len(T) - nd} clean), "
                "caught / false alarms: " + "; ".join(f"{a} {row[a][0]}/{row[a][1]}" for a in ("PANEL3", "LIN3", "MOS", "FEAT")))
    for t in ("source", "header", "test"):
        T = [x for x in both if x["ftype"] == t]
        nd = sum(x["defective"] for x in T)
        say(f"  {t} ({nd} defective, {len(T) - nd} clean), caught / false alarms: " + "; ".join(
            f"{a} {sum(right[a][x['id']] for x in T if x['defective'])}/"
            f"{sum(not right[a][x['id']] for x in T if not x['defective'])}" for a in ("PANEL3", "LIN3", "MOS", "FEAT")))
    b = {i: ok for R in sets.values() for i, ok in once(blender, R).items()}
    res["MOS-B"] = SN.versus(both, "MOS-B", "PANEL3", b, right["PANEL3"], "MOS-B (fitted on Blender) vs PANEL3")
    for name, R in sets.items():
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
            res[f"labels {name} {size}"] = accs
            say(f"  {name}: MOS on {size} labels: mean {sum(accs) / 5:.1f}% (draws {min(accs):.1f}-{max(accs):.1f})")
    if not mode:
        (HERE / "score.log").write_text("\n".join(SN.out) + "\n", encoding="utf-8")
        (HERE / "score.json").write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--rehearse"], ["--rehearse-fail"]):
        raise SystemExit(__doc__)
    main(sys.argv[1] if sys.argv[1:] else "")
