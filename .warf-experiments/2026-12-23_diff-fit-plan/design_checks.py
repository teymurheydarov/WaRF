"""Free checks behind the plan in README.md: stored Jev answers of the three natural-mix sets only, no model call.
EXPLORATORY: the sets have been scored before, so nothing here confirms anything; it only picks design defaults.

    py design_checks.py     # Python 3.9 with numpy; one to two minutes; writes design_checks.log and design_checks.json
"""
import glob
import json
import math
import random
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
FC = EXP / "2026-12-18_outside-literature" / "free_checks.py"
ns = {"__file__": str(FC)}
exec(FC.read_text(encoding="utf-8").split("rows = [json.loads")[0], ns)
feats, mcnemar, SEATS = ns["feats"], ns["mcnemar"], ns["SEATS"]
out, res = [], {}


def fit(X, y, m=None, sd=1.0):
    """free_checks.fit (flat intercept, every weight N(0, 1)) with the step halving of WaRF's fit_logistic; the prior
    may be centered at m instead of 0."""
    m = np.zeros(X.shape[1]) if m is None else np.concatenate([[0.0], m])
    P = np.eye(X.shape[1]) / sd ** 2; P[0, 0] = 0.0
    s = 2 * y - 1
    post = lambda w: -np.logaddexp(0, -s * (X @ w)).sum() - (w - m) @ P @ (w - m) / 2  # noqa: E731
    w = m.copy()
    for _ in range(60):
        z = X @ w; p = np.exp(-np.logaddexp(0, -z)); cur = post(w)
        d = np.linalg.solve((X * (p * (1 - p))[:, None]).T @ X + P, X.T @ (y - p) - P @ (w - m))
        while post(w + d) < cur - 1e-12 and np.abs(d).max() > 1e-12:
            d = d / 2
        w = w + d
        if np.abs(d).max() < 1e-9:
            break
    return w


def say(s=""):
    out.append(s); print(s, flush=True)


def lines(p):
    return [json.loads(l) for l in p.open(encoding="utf-8")]


SETS = {"blender": lines(EXP / "2026-12-20_mos-unmatched" / "rows_new.jsonl"),
        "krita": lines(EXP / "2026-12-22_mos-krita" / "rows.jsonl"),
        "cataclysm": lines(EXP / "2026-12-22_mos-pooled" / "rows.jsonl")}
MATCHED = {p: [x for x in lines(EXP / "2026-12-18_outside-literature" / "rows.jsonl") if x["project"] == p and
               not x["defective"]] for p in SETS}


# columns of MOS: 0-2 seats; 3-7 ln added, ln removed, ln hunks, header, test; 8-15 token counts; 16-19 mean seat times
# ln added, ln hunks, header, test
COLS = {"LIN3": [0, 1, 2], "ADDED": [0, 1, 2, 3, 16], "MOS": list(range(20)),
        "SIZE+TYPE": [*range(8), *range(16, 20)]}          # MOS without the eight token counts
for _R in (*SETS.values(), *MATCHED.values()):
    _r = np.array([[x["r"][s] for s in SEATS] for x in _R]); _f, _b = feats(_R), _r.mean(1, keepdims=True)
    for _x, _v in zip(_R, np.hstack([_r, _f, _b * _f[:, [0, 2, 3, 4]]])):
        _x["v"] = _v


def design(R, arm):
    return np.array([x["v"] for x in R])[:, COLS[arm]]


def margins(train, y, test, arm, scale=True):
    """Lambda - tau on test (REJECT iff < 0) of the joint fit; y = 1 for a clean training row."""
    Z, T = design(train, arm), design(test, arm)
    mu, sd = (Z.mean(0), Z.std(0)) if scale else (np.zeros(Z.shape[1]), np.ones(Z.shape[1]))
    sd[sd == 0] = 1.0
    w = fit(np.hstack([np.ones((len(Z), 1)), (Z - mu) / sd]), y)
    base = math.log((y.sum() + 1) / (len(y) - y.sum() + 1))
    return np.hstack([np.ones((len(T), 1)), (T - mu) / sd]) @ w - base - np.array([x["tau"] for x in test])


def platt(r, y):
    """WaRF's fit_platt (prior a ~ N(0,1), b ~ N(1,1)), vectorized Newton with its step halving."""
    a, b = 0.0, 1.0
    post = lambda a, b: -np.logaddexp(0, -(2 * y - 1) * (a + b * r)).sum() - a * a / 2 - (b - 1) ** 2 / 2  # noqa: E731
    for _ in range(60):
        p = 1 / (1 + np.exp(-(a + b * r))); w = p * (1 - p)
        g = np.array([(y - p).sum() - a, ((y - p) * r).sum() - (b - 1)])
        H = np.array([[w.sum() + 1, (w * r).sum()], [(w * r).sum(), (w * r * r).sum() + 1]])
        d = np.linalg.solve(H, g); cur = post(a, b)
        while post(a + d[0], b + d[1]) < cur - 1e-12 and np.abs(d).max() > 1e-12:
            d = d / 2
        a, b = a + d[0], b + d[1]
        if np.abs(d).max() < 1e-9:
            break
    return a, b


def margins_panel3(train, y, test):
    base = math.log((y.sum() + 1) / (len(y) - y.sum() + 1))
    tot = -np.array([x["tau"] for x in test], float)
    for s in SEATS:
        a, b = platt(np.array([x["r"][s] for x in train]), y)
        tot += a + b * np.array([x["r"][s] for x in test]) - base
    return tot


def run(arm, tr, te):
    y = np.array([0.0 if x["defective"] else 1.0 for x in tr])
    return margins_panel3(tr, y, te) if arm == "PANEL3" else margins(tr, y, te, arm)


def oof(R, arm, **kw):
    m = {}
    for k in range(10):
        tr = [x for x in R if x["fold"] != k]; te = [x for x in R if x["fold"] == k]
        v = run(arm, tr, te) if not kw else margins(tr, np.array([0.0 if x["defective"] else 1.0 for x in tr]), te, arm, **kw)
        m.update(zip((x["id"] for x in te), v))
    return m


def ba(R, m):
    return 100 * np.mean([(m[x["id"]] < 0) == x["defective"] for x in R])


def main():
    t0 = time.time()
    M = {p: {a: oof(R, a) for a in ("PANEL3", "LIN3", "MOS", "SIZE+TYPE", "ADDED")} for p, R in SETS.items()}
    want = {"blender": (1529, 1563, 1594), "krita": (1510, 1515, 1548), "cataclysm": (1503, 1517, 1552)}
    for p, R in SETS.items():
        got = tuple(round(20 * ba(R, M[p][a])) for a in ("PANEL3", "LIN3", "MOS"))
        assert got == want[p], (p, got)
    say("control: PANEL3, LIN3 and MOS reproduce the stored right counts on all three sets")

    say("\nA. Which diff counts are needed? Balanced accuracy, 10-fold, per project; MOS alone right : other alone right")
    allR = [x for R in SETS.values() for x in R]
    for a in ("PANEL3", "LIN3", "ADDED", "SIZE+TYPE", "MOS"):
        pp = [ba(R, M[p][a]) for p, R in SETS.items()]
        ok = {x["id"]: (M[x["project"]][a][x["id"]] < 0) == x["defective"] for x in allR}
        full = {x["id"]: (M[x["project"]]["MOS"][x["id"]] < 0) == x["defective"] for x in allR}
        u = sum(full[i] and not ok[i] for i in ok); v = sum(ok[i] and not full[i] for i in ok)
        say(f"  {a:<10} " + " / ".join(f"{b:.2f}" for b in pp) + f"   mean {np.mean(pp):.2f}   {u}:{v} p {mcnemar(u, v):.3g}")
        res[f"A {a}"] = pp

    say("\nA2. WaRF's `learned` as it is (seat log-odds unscaled) against LIN3 (scaled), right of 2,000")
    for p, R in SETS.items():
        say(f"  {p}: unscaled {round(20 * ba(R, oof(R, 'LIN3', scale=False)))}, scaled {round(20 * ba(R, M[p]['LIN3']))}")

    say("\nB. Defects of 1-3 added lines; all three projects, arm SIZE+TYPE and MOS")
    small = [x for x in allR if x["added"] <= 3]
    nd, nc = sum(x["defective"] for x in small), sum(not x["defective"] for x in small)
    say(f"  {nd} defects, {nc} clean")
    get = lambda a, x: M[x["project"]][a][x["id"]]  # noqa: E731
    for a in ("PANEL3", "LIN3", "SIZE+TYPE", "MOS"):
        rej = [x for x in small if get(a, x) < 0]
        low = [x for x in small if 0 <= get(a, x) < math.log(2)]
        say(f"  {a:<10} rejects {sum(x['defective'] for x in rej)} defects, {sum(not x['defective'] for x in rej)} clean; "
            f"approves with LOW confidence {sum(x['defective'] for x in low)} defects, {sum(not x['defective'] for x in low)} clean")
    for a in ("SIZE+TYPE", "MOS"):
        for name, lim in (("1-3 lines", 3), ("any size", 10 ** 9)):
            fl = [x for x in allR if x["added"] <= lim and get(a, x) >= 0 and get("LIN3", x) < 0]
            new = [x for x in fl if get(a, x) >= math.log(2)]
            say(f"  {a}: approved although the seats alone reject, {name}: {sum(x['defective'] for x in fl)} defects, "
                f"{sum(not x['defective'] for x in fl)} clean; of these not LOW already: "
                f"{sum(x['defective'] for x in new)} and {sum(not x['defective'] for x in new)}")
            res[f"B {a} {name}"] = [sum(x["defective"] for x in fl), sum(not x["defective"] for x in fl)]
        mix = {p: {x["id"]: (M[p]["LIN3"] if x["added"] <= 3 else M[p][a])[x["id"]] for x in R} for p, R in SETS.items()}
        say(f"  {a}, but 1-3 lines decided by the seats alone: " + " / ".join(f"{ba(R, mix[p]):.2f}" for p, R in SETS.items())
            + f"   mean {np.mean([ba(R, mix[p]) for p, R in SETS.items()]):.2f}")

    say("\nC. How many labels? Mean balanced accuracy over 10 draws, half defects, half clean")
    for n in (40, 100, 200, 400, 800):
        row = {}
        for a in ("PANEL3", "LIN3", "SIZE+TYPE", "MOS"):
            row[a] = []
            for p, R in SETS.items():
                for draw in range(10):
                    good = 0
                    for k in range(10):
                        rnd = random.Random(20261223 + 1000 * n + 10 * draw + k)
                        tr = rnd.sample([x for x in R if x["fold"] != k and x["defective"]], n // 2) + \
                            rnd.sample([x for x in R if x["fold"] != k and not x["defective"]], n // 2)
                        te = [x for x in R if x["fold"] == k]
                        good += sum((v < 0) == x["defective"] for x, v in zip(te, run(a, tr, te)))
                    row[a].append(good / 20)
        say(f"  {n:>4} labels: " + "   ".join(f"{a} {np.mean(v):.2f}" for a, v in row.items()))
        res[f"C {n}"] = {a: float(np.mean(v)) for a, v in row.items()}

    say("\nD. Labels from another project: fitted on the other two projects, applied unchanged")
    for a in ("PANEL3", "LIN3", "SIZE+TYPE", "MOS"):
        pp = []
        for p, R in SETS.items():
            tr = [x for q, Q in SETS.items() if q != p for x in Q]
            pp.append(ba(R, dict(zip((x["id"] for x in R), run(a, tr, R)))))
        say(f"  {a:<10} " + " / ".join(f"{b:.2f}" for b in pp) + f"   mean {np.mean(pp):.2f}")
        res[f"D {a}"] = pp

    say("\nE. Wrong defect labels: what git history alone blames")
    for p in SETS:
        cand = lines(EXP / f"big-{p}" / "candidates.jsonl")
        v = {}
        for f in glob.glob(str(EXP / f"big-{p}" / "judgements" / "*.jsonl")):
            for l in open(f, encoding="utf-8"):
                if l.strip():
                    j = json.loads(l); v[(j["judge"], j["base"])] = j["introduced"]
        judged = [c for c in cand if ("A", c["base"]) in v]
        yes = [c for c in judged if v[("A", c["base"])] == "yes" and v.get(("B", c["base"])) == "yes"]
        no = [c for c in judged if not (
            v[("A", c["base"])] == "yes" and v.get(("B", c["base"])) == "yes")]
        sep = "\n\n" + "─" * 60 + "\n"
        n_add = lambda c: sum(1 for l in c["code"].split(sep)[0].splitlines()  # noqa: E731
                              if l.startswith("+") and not l.startswith("+++"))
        med = [float(np.median([n_add(c) for c in S])) for S in (yes, no)]
        say(f"  {p}: {len(judged)} blamed changes judged, {len(yes)} confirmed ({100 * len(yes) / len(judged):.0f}%); median added "
            f"lines confirmed {med[0]:g}, rejected {med[1]:g}, stand-in below {np.median([x['added'] for x in MATCHED[p]]):g}")
        res[f"E {p}"] = [len(judged), len(yes)] + med
    say("  Stand-in for blamed but rejected changes: the size-matched clean changes (their Jev answers are stored).")
    for n in (400, 1800):
        for share in (0.0, 0.25, 0.5):
            row = {}
            for a in ("PANEL3", "LIN3", "SIZE+TYPE", "MOS"):
                row[a] = []
                for p, R in SETS.items():
                    for draw in range(5):
                        good = 0
                        for k in range(10):
                            rnd = random.Random(7 + 1000 * n + 10 * draw + k)
                            wrong = round(share * n / 2)
                            bad = [{**x, "defective": True} for x in rnd.sample(MATCHED[p], wrong)]
                            tr = rnd.sample([x for x in R if x["fold"] != k and x["defective"]], n // 2 - wrong) + bad + \
                                rnd.sample([x for x in R if x["fold"] != k and not x["defective"]], n // 2)
                            te = [x for x in R if x["fold"] == k]
                            good += sum((m < 0) == x["defective"] for x, m in zip(te, run(a, tr, te)))
                        row[a].append(good / 20)
            say(f"  {n} labels, {share:.0%} of the defect labels wrong: " + "   ".join(f"{a} {np.mean(v):.2f}" for a, v in row.items()))
            res[f"E {n} {share}"] = {a: float(np.mean(v)) for a, v in row.items()}
    say(f"\n{time.time() - t0:.0f} s")
    (HERE / "design_checks.log").write_text("\n".join(out) + "\n", encoding="utf-8")
    (HERE / "design_checks.json").write_text(json.dumps(res, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
