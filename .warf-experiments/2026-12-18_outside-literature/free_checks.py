"""Two free checks on WaRF's stored answers (no calls): situation-conditioned post-processing (MOS) and the
quadratic ceiling test of the three Jev seats. Rules in README.md, written before this script.

    py free_checks.py        # Python 3.9 with numpy (the 3.14 runner's BLAS crashes); reads rows.jsonl
Writes free_checks.log and free_checks.json.
"""
import json
import math
from math import comb
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SEATS = ("BOUNDARY", "LOCATE", "CHECKLIST")
TOK = ("cond", "null", "ret", "err", "mem", "loop", "cmp", "call")
out = []


def say(s=""):
    print(s)
    out.append(s)


def mcnemar(a, b):
    a, b = int(a), int(b)
    n, k = a + b, min(a, b)
    return min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n) if n else 1.0


def fit(X, y, sd=1.0, iters=60):
    """MAP logistic regression of y (1 = clean); column 0 is the intercept (flat prior), the rest N(0, sd^2)."""
    w = np.zeros(X.shape[1])
    P = np.eye(X.shape[1]) / sd ** 2
    P[0, 0] = 0.0
    for _ in range(iters):
        p = 1 / (1 + np.exp(-(X @ w)))
        g = X.T @ (y - p) - P @ w
        H = (X * (p * (1 - p))[:, None]).T @ X + P
        d = np.linalg.solve(H, g)
        w += d
        if np.max(np.abs(d)) < 1e-8:
            break
    return w


def feats(rows):
    return np.array([[math.log1p(x["added"]), math.log1p(x["removed"]), math.log1p(x["hunks"]),
                      float(x["ftype"] == "header"), float(x["ftype"] == "test")]
                     + [math.log1p(x["tok"][t]) for t in TOK] for x in rows])


FNAMES = ["ln added", "ln removed", "ln hunks", "header", "test"] + [f"ln {t}" for t in TOK]


def design(rows, arm, perm=None):
    r = np.array([[x["r"][s] for s in SEATS] for x in rows])
    if arm == "FEAT":
        return feats(rows)
    cols = [r]
    if arm == "QUAD3":
        cols += [r ** 2, np.stack([r[:, 0] * r[:, 1], r[:, 0] * r[:, 2], r[:, 1] * r[:, 2]], 1),
                 np.abs(np.stack([r[:, 0] - r[:, 1], r[:, 0] - r[:, 2], r[:, 1] - r[:, 2]], 1))]
    if arm == "SIZE-CORR":
        f = feats(rows)[:, [0, 2]]
        return np.hstack([r, f, r.mean(1, keepdims=True) * f])
    if arm == "TOKENS":
        return np.hstack([r, feats(rows)[:, 5:]])
    if arm in ("MOS", "MOS-ADD", "MOS-SHUF"):
        f = feats(rows)
        if arm == "MOS-SHUF":
            f = f[perm]
        cols += [f]
        if arm != "MOS-ADD":
            rb = r.mean(1, keepdims=True)
            cols += [rb * f[:, [0, 2, 3, 4]]]
    return np.hstack(cols)


WEIGHTS = {}


def learned(rows, arm):
    """Out-of-fold margins (log-odds of clean - training base rate - tau; REJECT iff < 0), per project."""
    m = {}
    for proj in sorted({x["project"] for x in rows}):
        R = [x for x in rows if x["project"] == proj]
        perm = np.random.default_rng(20261218).permutation(len(R))
        Z = design(R, arm, perm)
        y = np.array([0.0 if x["defective"] else 1.0 for x in R])
        folds = np.array([x["fold"] for x in R])
        for k in sorted(set(folds)):
            tr, te = folds != k, folds == k
            mu, sd = Z[tr].mean(0), Z[tr].std(0)
            sd[sd == 0] = 1.0
            Xtr = np.hstack([np.ones((tr.sum(), 1)), (Z[tr] - mu) / sd])
            Xte = np.hstack([np.ones((te.sum(), 1)), (Z[te] - mu) / sd])
            w = fit(Xtr, y[tr])
            WEIGHTS.setdefault((rows[0]["set"], arm), []).append(w[1:])
            base = math.log((y[tr].sum() + 1) / (len(y[tr]) - y[tr].sum() + 1))
            for x, s in zip([x for x, t in zip(R, te) if t], Xte @ w):
                m[(x["project"], x["id"])] = s - base - x["tau"]
    return m


rows = [json.loads(l) for l in (HERE / "rows.jsonl").open(encoding="utf-8")]
res = {}
for S, want in (("big", (2174, 850)), ("dev", (896, 329))):
    R = [x for x in rows if x["set"] == S]
    key = lambda x: (x["project"], x["id"])  # noqa: E731
    right = {"PANEL3": {key(x): (sum(x["e"].values()) - x["tau"] < 0) == x["defective"] for x in R}}
    flag = {key(x): sum(x["e"].values()) - x["tau"] < 0 for x in R}
    got = (sum(flag[key(x)] for x in R if x["defective"]), sum(flag[key(x)] for x in R if not x["defective"]))
    assert got == want, (S, got)
    seat_right = {key(x): [(x["e"][s] - x["tau"] < 0) == x["defective"] for s in SEATS] for x in R}
    floor = {k for k, v in seat_right.items() if not any(v)}
    right["oracle"] = {k: any(v) for k, v in seat_right.items()}
    for arm in ("LIN3", "QUAD3", "MOS", "FEAT", "MOS-ADD", "MOS-SHUF", "SIZE-CORR", "TOKENS"):
        m = learned(R, arm)
        right[arm] = {key(x): (m[key(x)] < 0) == x["defective"] for x in R}
    n = len(R)
    say(f"== {S}: {n} changes; reproduction PANEL3 caught / false alarms {got[0]} / {got[1]}: PASS; "
        f"floor (all three seats wrong) {len(floor)} = {len(floor) / n:.3f}")
    say(f"  {'arm':<8}{'acc':>7}   per project{'':<14}vs PANEL3: right alone, p, diff      floor fixed / "
        f"right-by-PANEL3 broken")
    res[S] = {}
    projs = sorted({x["project"] for x in R})
    for arm in ("PANEL3", "LIN3", "QUAD3", "MOS", "oracle", "FEAT", "MOS-ADD", "MOS-SHUF", "SIZE-CORR", "TOKENS"):
        ok = right[arm]
        acc = sum(ok.values()) / n
        pp = " / ".join(f"{100 * sum(ok[key(x)] for x in R if x['project'] == p) / sum(1 for x in R if x['project'] == p):.1f}"
                        for p in projs)
        a = sum(ok[k] and not right["PANEL3"][k] for k in ok)
        b = sum(right["PANEL3"][k] and not ok[k] for k in ok)
        fixed = sum(ok[k] for k in floor)
        broken = sum(right["PANEL3"][k] and not ok[k] for k in ok)
        a, b, fixed, broken = int(a), int(b), int(fixed), int(broken)
        res[S][arm] = {"acc": acc, "a": a, "b": b, "p": mcnemar(a, b), "floor_fixed": fixed, "broken": broken}
        cmp = "" if arm == "PANEL3" else f"{a:>5} vs {b:<5} p {mcnemar(a, b):<9.3g}{100 * (a - b) / n:+.1f} pt"
        say(f"  {arm:<8}{100 * acc:>6.1f}%   {pp:<25}{cmp:<36}{fixed:>5} / {broken}")
    q, lin = res[S]["QUAD3"]["acc"], res[S]["LIN3"]["acc"]
    say(f"  QUAD3 - LIN3: {100 * (q - lin):+.2f} pt")
    W = np.array(WEIGHTS[(S, "MOS")]).mean(0)
    names = ["r " + s for s in SEATS] + FNAMES + [f"mean r x {FNAMES[j]}" for j in (0, 2, 3, 4)]
    say("  MOS mean standardised weights (log-odds of clean per sd): " +
        ", ".join(f"{n} {w:+.2f}" for n, w in sorted(zip(names, W), key=lambda t: -abs(t[1]))))
    say()

def transfer():
    Rb = [x for x in rows if x["set"] == "big"]
    Rd = [x for x in rows if x["set"] == "dev"]
    Zb, Zd = design(Rb, "MOS"), design(Rd, "MOS")
    mu, sd = Zb.mean(0), Zb.std(0)
    sd[sd == 0] = 1.0
    y = np.array([0.0 if x["defective"] else 1.0 for x in Rb])
    w = fit(np.hstack([np.ones((len(Rb), 1)), (Zb - mu) / sd]), y)
    base = math.log((y.sum() + 1) / (len(y) - y.sum() + 1))
    sc = np.hstack([np.ones((len(Rd), 1)), (Zd - mu) / sd]) @ w
    ok = {(x["project"], x["id"]): (s_ - base - x["tau"] < 0) == x["defective"] for x, s_ in zip(Rd, sc)}
    p3 = {(x["project"], x["id"]): (sum(x["e"].values()) - x["tau"] < 0) == x["defective"] for x in Rd}
    a = sum(ok[k] and not p3[k] for k in ok)
    b = sum(p3[k] and not ok[k] for k in ok)
    acc = sum(ok.values()) / len(ok)
    say(f"TRANSFER (descriptive): MOS fitted on the 6,000 big-test changes, applied to the 2,400 development changes: "
        f"{100 * acc:.1f}% vs PANEL3 {100 * sum(p3.values()) / len(p3):.1f}%; right alone {a} vs {b}, p {mcnemar(a, b):.3g}")
    say()
    return {"acc": acc, "a": int(a), "b": int(b), "p": mcnemar(a, b)}


res["transfer"] = transfer()
big, dev = res["big"], res["dev"]
go = [a for a in ("MOS", "QUAD3") if 100 * (big[a]["acc"] - big["PANEL3"]["acc"]) >= 1.0 and big[a]["p"] < 0.05
      and dev[a]["acc"] > dev["PANEL3"]["acc"]]
closed = all(abs(res[S]["QUAD3"]["acc"] - res[S]["LIN3"]["acc"]) * 100 < 0.5 for S in ("big", "dev"))
say("RULES (README.md)")
say(f"  worth a confirmation plan: {', '.join(go) if go else 'none'}")
say(f"  seat aggregation closed (QUAD3 within 0.5 pt of LIN3 on both sets): {'yes' if closed else 'no'}")
(HERE / "free_checks.log").write_text("\n".join(out) + "\n", encoding="utf-8")
(HERE / "free_checks.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
