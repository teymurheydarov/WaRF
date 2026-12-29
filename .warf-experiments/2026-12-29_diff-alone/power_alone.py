"""How small a difference can the test show? Simulated answers to the diff alone, made from the stored ones of Jev 1.16. No call.

    py power_alone.py        # Python 3.9 with numpy; power_alone.log

The simulated answers of a class and project keep the means, the spreads and the correlations of the three seats, so without a shift the panel
separates as well as before; each has the within-class correlation rho with the stored one (BOUNDARY had 0.93 to 0.95 in ../jev-forms, probe F).
Changes without a function context keep their stored answers. Then WaRF's panel is calibrated anew (ten folds, Platt per seat) and compared."""
import json
import math
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
OLD = EXP / "2026-12-25_jev-1.16"
sys.dont_write_bytecode = True
SEATS, PROJECTS = ("BOUNDARY", "LOCATE", "CHECKLIST"), ("blender", "krita", "cataclysm", "rdb", "ddb", "pp")
SEP, TOP, RATE = "\n\n" + "─" * 60 + "\n", math.log(99), .02
SRC = {"blender": ("big-blender", "2026-12-20_mos-unmatched"), "krita": ("big-krita", "2026-12-22_mos-krita"),
       "cataclysm": ("big-cataclysm", "2026-12-22_mos-pooled"), "rdb": ("rdb-set", "2026-12-23_shipped-test/rdb"),
       "ddb": ("ddb-set", "2026-12-23_shipped-test/ddb"), "pp": ("pp-set", "2026-12-23_shipped-test/pp")}


def lines(p):
    return [json.loads(l) for l in Path(p).open(encoding="utf-8") if l.strip()]


def platt(r, y):
    """WaRF's fit of one seat: logistic regression with the prior N((0, 1), 1), Newton with step halving."""
    X, prior = np.column_stack([np.ones(len(r)), r]), np.array([0., 1.]); w = prior.copy()
    loss = lambda w: np.logaddexp(0, (1 - 2 * y) * (X @ w)).sum() + ((w - prior) ** 2).sum() / 2  # noqa: E731
    for _ in range(100):
        p = np.exp(-np.logaddexp(0, -X @ w)); g = X.T @ (p - y) + w - prior
        if np.abs(g).max() < 1e-8:
            return w
        d, t, now = np.linalg.solve((X.T * (p * (1 - p))) @ X + np.eye(2), g), 1., loss(w)
        while loss(w - t * d) > now * (1 + 1e-13):
            t /= 2
        w = w - t * d
    raise ArithmeticError("the fit did not converge")


def panel(r, D):
    """Out-of-fold margins of PANEL3; REJECT iff < 0."""
    m = -D["tau"].copy()
    for j in range(6):
        for k in range(10):
            here = D["pj"] == j; tr, te = here & (D["fold"] != k), here & (D["fold"] == k); y = D["y"][tr]
            base = math.log((y.sum() + 1) / (len(y) - y.sum() + 1))
            for s in range(3):
                a, b = platt(r[tr, s], y); m[te] += a + b * r[te, s] - base
    return m


def places(key):
    """The place of each change in the list, riskiest first; equal keys share one."""
    return np.unique(key, return_inverse=True)[1]


def share(g, d, w, budget=.10):
    """Share of the defects in the riskiest tenth of the list with the places g; changes that share a place in random order."""
    W, T = np.bincount(g, w), np.bincount(g, d)
    return 100 * float(np.interp(budget, np.r_[0, np.cumsum(W) / W.sum()], np.r_[0, np.cumsum(T) / T.sum()]))


def data():
    rows = {r["id"]: r for r in lines(OLD / "rows116.jsonl")}; ids = list(rows); R = [rows[i] for i in ids]
    has = {x["id"]: SEP in x["code"] for d, c in SRC.values() for f in (EXP / d / "items.jsonl", EXP / c / "clean_items.jsonl") for x in lines(f)}
    return {"y": np.array([float(not x["defective"]) for x in R]), "tau": np.array([x["tau"] for x in R]), "fold": np.array([x["fold"] for x in R]),
            "pj": np.array([PROJECTS.index(x["project"]) for x in R]), "r": np.array([[x["r"][s] for s in SEATS] for x in R]),
            "has": np.array([has[i] for i in ids])}


def groups(D):
    return [np.where((D["pj"] == j) & (D["y"] == c))[0] for j in range(6) for c in (0, 1)]


def one(job):
    D, rho, towards, seed = job
    rng, r = np.random.default_rng(seed), D["r"].copy()
    for g in groups(D):
        mu, z = D["r"][g].mean(0), rng.standard_normal((len(g), 3)) @ np.linalg.cholesky(np.cov(D["r"][g].T)).T
        r[g] = mu + rho * (D["r"][g] - mu) + math.sqrt(1 - rho ** 2) * z + towards * (1 if D["y"][g[0]] else -1)
    r = np.clip(np.where(D["has"][:, None], r, D["r"]), -TOP, TOP)
    d = D["y"] == 0; a, b = (panel(r, D) < 0) == d, D["right"]
    u, v = int((a & ~b).sum()), int((b & ~a).sum()); n = len(d); gain = 100 * (u - v) / n
    w = np.where(d, RATE / d.sum(), (1 - RATE) / (~d).sum()); new, now = (places(q.mean(1) - D["tau"]) for q in (r, D["r"])); boot, G = [], groups(D)
    for _ in range(60):
        c = np.zeros(n)
        for g in G:
            c[g] = rng.multinomial(len(g), np.full(len(g), 1 / len(g)))
        boot.append(share(new, d * c, w * c) - share(now, d * c, w * c))
    new, now = share(new, d, w), share(now, d, w)
    return u + v, gain, 196 * math.sqrt(u + v - (u - v) ** 2 / n) / n, new - now, 1.96 * float(np.std(boot))


def main():
    out = []

    def say(s):
        out.append(s); print(s, flush=True)
    D = data(); d = D["y"] == 0; m = panel(D["r"], D); D["right"] = (m < 0) == d
    say(f"control: the panel on the stored answers finds {int((m[d] < 0).sum())} defects with {int((m[~d] < 0).sum())} false alarms (known: 3191 and 952); "
        f"{int(D['has'].sum())} of {len(d)} changes have a function context")
    assert (int((m[d] < 0).sum()), int((m[~d] < 0).sum())) == (3191, 952)
    E = np.mean([np.corrcoef(D["r"][g].T) for g in groups(D)], axis=0)
    say("within-class correlation of the seats' stored answers: " + ", ".join(f"{E[i, j]:.2f}" for i, j in ((0, 1), (0, 2), (1, 2))))
    say("The panel with labels, the list without labels (limits of the rule: 0.75 and 2.5 points), and how often the rule leaves the context out")
    say(f"{'rho':>5} {'shift':>6} | {'decided differently':>19} {'gain':>6} {'interval':>9} {'better':>7} {'worse':>6} {'loss excluded':>14} | {'gain':>5} {'interval':>9} "
        f"{'loss excluded':>14} | {'context left out':>16}")
    with ProcessPoolExecutor(6) as pool:
        for rho, towards in ((.97, 0), (.94, 0), (.90, 0), (.94, .03), (.94, .06), (.94, -.03), (.94, -.06)):
            X = np.array(list(pool.map(one, [(D, rho, towards, s) for s in range(100)])))
            dis, gain, half, li, lh = X.T
            fine, list_fine = (gain > half) | (gain - half > -.75) & (gain > -half), li - lh > -2.5; pc = lambda v: f"{100 * np.mean(v):.0f}%"  # noqa: E731
            say(f"{rho:5.2f} {towards:+6.2f} | {100 * dis.mean() / len(d):18.1f}% {gain.mean():+6.2f} {'+-' + format(half.mean(), '.2f'):>9} {pc(gain > half):>7} "
                f"{pc(gain < -half):>6} {pc(gain - half > -.75):>14} | {li.mean():+5.1f} {'+-' + format(lh.mean(), '.1f'):>9} {pc(list_fine):>14} | {pc(fine & list_fine):>16}")
    say("shift: log-odds by which each seat's answers move towards the truth (+) or away from it (-); 100 simulated tests per row")
    (HERE / "power_alone.log").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
