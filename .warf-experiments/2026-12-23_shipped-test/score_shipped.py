"""Score the test of the ready-made weights once (README.md "Analysis", "Gates"). Stored answers only.

The weights come from weights.json, frozen before any clone; nothing is fitted here except PANEL3 (ten folds on the
project's own judged labels, stored in the rows). The gates K4 to K6 run first and print nothing about any arm of the
new sets; a failure stops the script there.

    py score_shipped.py                 # Python 3.9 with numpy; score.log, score.json, lambda.jsonl (for confidence.py)
    py score_shipped.py --rehearse      # the same code on the 6,000 training changes, weights fitted without the project
    py score_shipped.py --rehearse-fail # as above with the control replaced by SHIPPED itself: K5 must stop the script
"""
import json
import random
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(HERE))
import freeze_weights as FW  # noqa: E402  (main guarded)
ns, SEATS, mcnemar = FW.ns, FW.ns["SEATS"], FW.ns["mcnemar"]
CAP = (-0.6257, 0.4904)            # WaRF without labels: 0.5 times the engine's log-likelihood ratios (checked below)
BASE = ("PANEL3", "NO LABELS")
STORED = {"PANEL3": (1529, 1510, 1503), "NO LABELS": (1477, 1465, 1481), "SHIPPED": (1577, 1520, 1561)}
BINS = ((1, 3), (4, 10), (11, 30), (31, 100), (101, 10 ** 9))
out, res = [], {}


def say(s=""):
    out.append(s); print(s, flush=True)


def cap():
    import math
    vals, src = {}, (EXP.parent / "warf" / "engine.py").read_text(encoding="utf-8")
    exec("import math\n" + "\n".join(l for l in src.splitlines() if l.startswith(("P1 ", "P0 ", "P_1", "P_0", "LLR_"))), vals)
    lo, hi = 0.5 * vals["LLR_REJECT"], 0.5 * vals["LLR_APPROVE"]
    assert abs(lo - CAP[0]) < 1e-3 and abs(hi - CAP[1]) < 1e-3, (lo, hi)
    return lo, hi


def vectors(R):
    """design_checks' columns on rows it has not loaded."""
    r = np.array([[x["r"][s] for s in SEATS] for x in R]); f, b = ns["feats"](R), r.mean(1, keepdims=True)
    for x, v in zip(R, np.hstack([r, f, b * f[:, [0, 2, 3, 4]]])):
        x["v"] = v
    return R


def shuffled(R, seed):
    """Size and file type permuted between the changes of the project; the seats stay."""
    perm = list(range(len(R))); random.Random(seed).shuffle(perm)
    keys = ("added", "removed", "hunks", "ftype", "ext", "chars", "tok")
    return vectors([{**x, **{k: R[j][k] for k in keys}} for x, j in zip(R, perm)])


def margins(R, W):
    """{arm: margin}; REJECT iff < 0."""
    tau = np.array([x["tau"] for x in R]); lo, hi = cap()
    m = {"PANEL3": np.array([sum(x["e"].values()) for x in R]) - tau,
         "NO LABELS": np.array([sum(min(hi, max(lo, v)) for v in x["r"].values()) for x in R]) - tau}
    m.update({a: FW.margins(R, W[a]) for a in ("SHIPPED", "SEATS", "DIFF")})
    m["SHUF"] = FW.margins(shuffled(R, 20261223), W["SHIPPED"])
    return m


def right(R, m):
    y = np.array([x["defective"] for x in R])
    return {a: (v < 0) == y for a, v in m.items()}


def stats(R, m):
    y = np.array([x["defective"] for x in R])
    d, f = int((m[y] < 0).sum()), int((m[~y] < 0).sum())
    return {"n": len(R), "caught": d, "false_alarms": f, "ba": 50 * (d / y.sum() + 1 - f / (~y).sum())}


def versus(a, b, ok):
    u, v = int((ok[a] & ~ok[b]).sum()), int((ok[b] & ~ok[a]).sum())
    p = mcnemar(u, v)
    say(f"  {a} vs {b}: {100 * (u - v) / len(ok[a]):+.2f} pt; right alone {u} vs {v}, exact McNemar p {p:.3g}")
    return {"a": a, "b": b, "u": u, "v": v, "p": p, "gain": 100 * (u - v) / len(ok[a])}


def holm(ps):
    order, adj, top = sorted(range(len(ps)), key=lambda i: ps[i]), [0.0] * len(ps), 0.0
    for rank, i in enumerate(order):
        top = max(top, min(1.0, (len(ps) - rank) * ps[i])); adj[i] = top
    return adj


def main(mode):
    train, loo = ns["SETS"], {}
    for p in train:
        rest = [x for q, Q in train.items() if q != p for x in Q]
        loo[p] = {a: FW.raw_fit(rest, c) for a, c in FW.ARMS.items()}
    TM = {p: margins(R, loo[p]) for p, R in train.items()}
    for a, want in STORED.items():
        got = tuple(int(right(R, TM[p])[a].sum()) for p, R in train.items())
        say(f"K4 (plan's table, {a}): {got}: {'PASS' if got == want else 'FAIL, expected ' + str(want)}")
        if got != want:
            raise SystemExit("K4 failed: the new sets are not read")
    frozen = json.loads((HERE / "weights.json").read_text(encoding="utf-8"))["arms"]
    if mode:
        sets, M = train, TM
    else:
        rows = [json.loads(l) for l in (HERE / "rows.jsonl").open(encoding="utf-8")]
        sets = {p: vectors([x for x in rows if x["project"] == p]) for p in ("rdb", "ddb", "pp")}
        M = {p: margins(R, frozen) for p, R in sets.items()}
    size = 2000 if mode else 800
    for p, R in sets.items():
        assert len(R) == size == len({x["id"] for x in R}) and sum(x["defective"] for x in R) == size // 2
        again = ns["oof"](R, "PANEL3")
        same = sum((again[x["id"]] < 0) == (m < 0) for x, m in zip(R, M[p]["PANEL3"]))
        say(f"K4 (PANEL3 fitted by a second program, {p}): same verdict on {same} of {size}: {'PASS' if same == size else 'FAIL'}")
        if same != size:
            raise SystemExit("K4 failed: no arm is read")
    both = [x for R in sets.values() for x in R]
    A = {a: np.concatenate([M[p][a] for p in sets]) for a in M[next(iter(sets))]}
    ok = right(both, A)
    ctrl = ok["SHIPPED" if mode == "--rehearse-fail" else "SHUF"]
    u, v = int((ctrl & ~ok["SEATS"]).sum()), int((ok["SEATS"] & ~ctrl).sum()); p5 = mcnemar(u, v)
    k5 = not (u > v and p5 < 0.05)
    say(f"K5 (sizes and file types shuffled, against the seats alone): right alone {u} vs {v}, p {p5:.3g}: {'PASS' if k5 else 'FAIL'}")
    if not k5:
        raise SystemExit("K5 failed: no arm is read")
    half = 300 * 0.5 / size ** 0.5
    for p, R in sets.items():
        lab = [x["defective"] for x in R]; random.Random(20261223).shuffle(lab)
        P = [{**x, "defective": d} for x, d in zip(R, lab)]
        o = ns["oof"](P, "PANEL3")
        acc = (100 * np.mean([(o[x["id"]] < 0) == x["defective"] for x in P]), 100 * right(P, M[p])["SHIPPED"].mean())
        k6 = all(abs(a - 50) <= half for a in acc)
        say(f"K6 (permuted labels, {p}): PANEL3 {acc[0]:.1f}%, SHIPPED {acc[1]:.1f}% (50 +- {half:.1f}): {'PASS' if k6 else 'FAIL'}")
        if not k6:
            raise SystemExit("K6 failed: no arm is read")

    arms = ("PANEL3", "NO LABELS", "SEATS", "DIFF", "SHUF", "SHIPPED")
    say(f"\nARMS, {len(both)} changes")
    for a in arms:
        s = stats(both, A[a]); res.setdefault("arms", {})[a] = s
        say(f"  {a:<10} BA {s['ba']:.2f}%  caught {s['caught']}/{len(both) // 2}  false alarms {s['false_alarms']}/{len(both) // 2}")
    say("PRIMARY")
    pr = versus("SHIPPED", "PANEL3", ok); ahead = pr["u"] > pr["v"]
    res["primary"], res["verdict"] = pr, "confirmed" if ahead and pr["p"] < 0.05 else "not shown" if ahead else "no case"
    say(f"  verdict: {res['verdict']}")
    say("SECONDARY (Holm over the three)")
    res["secondary"] = [versus("SHIPPED", b, ok) for b in ("NO LABELS", "SEATS", "DIFF")]
    for s, q in zip(res["secondary"], holm([s["p"] for s in res["secondary"]])):
        s["p_holm"] = q
        say(f"  SHIPPED vs {s['b']}: Holm p {q:.3g}{', significant' if q < 0.05 and s['u'] > s['v'] else ', not significant'}")
    nl = res["secondary"][0]
    row = "step 2" if res["verdict"] == "confirmed" else (
        "step 2, only for repositories without judged labels" if nl["p_holm"] < 0.05 and nl["u"] > nl["v"] else "WaRF stays, line closes")
    res["reading"] = row; say(f"  row of the reading table: {row}")

    say("DESCRIPTIVE")
    for p, R in sets.items():
        o = right(R, M[p]); res.setdefault("projects", {})[p] = {a: stats(R, M[p][a]) for a in arms}
        say(f"  {p}: " + ", ".join(f"{a} {res['projects'][p][a]['ba']:.2f}" for a in arms))
        res.setdefault("project_vs", {})[p] = [versus("SHIPPED", b, o) for b in ("PANEL3", "NO LABELS", "SEATS", "DIFF")]
    y, add = np.array([x["defective"] for x in both]), np.array([x["added"] for x in both])
    ft = np.array([x["ftype"] for x in both])
    for name, T in [(f"{lo}-{hi if hi < 10 ** 9 else ''} added lines", (add >= lo) & (add <= hi)) for lo, hi in BINS] + [
            (t, ft == t) for t in ("source", "header", "test")]:
        row = {a: (int((A[a][T & y] < 0).sum()), int((A[a][T & ~y] < 0).sum())) for a in arms}
        res.setdefault("classes", {})[name] = {"d": int((T & y).sum()), "c": int((T & ~y).sum()), **row}
        say(f"  {name} ({(T & y).sum()} defective, {(T & ~y).sum()} clean), caught / false alarms: "
            + "; ".join(f"{a} {row[a][0]}/{row[a][1]}" for a in arms if a != "SHUF"))
    if not mode:
        (HERE / "score.log").write_text("\n".join(out) + "\n", encoding="utf-8")
        (HERE / "score.json").write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
        with (HERE / "lambda.jsonl").open("w", encoding="utf-8") as f:
            for x, m in zip(both, A["SHIPPED"]):
                f.write(json.dumps({k: x[k] for k in ("project", "id", "defective", "added", "tau", "r", "e")}
                                   | {"shipped": float(m + x["tau"])}) + "\n")


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--rehearse"], ["--rehearse-fail"]):
        raise SystemExit(__doc__)
    main(sys.argv[1] if sys.argv[1:] else "")
