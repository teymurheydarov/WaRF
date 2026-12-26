"""The main numbers again without score116.py, rows116.py or any WaRF code: own reader of the raw answers and diffs, own
Platt and last-step fit, own folds. Written and tested on the old answers while the full run was still running.

    py recompute116.py --test   # the old answers in both arms, and moved by 0.35 towards the truth
    py recompute116.py          # recompute.log"""
import json
import math
import random
import re
import sys
from math import lgamma
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
S = ("BOUNDARY", "LOCATE", "CHECKLIST")
SRC = {"blender": ("big-blender", "2026-12-20_mos-unmatched", 1000, ("sessions_defects.jsonl", "sessions_new.jsonl")),
       "krita": ("big-krita", "2026-12-22_mos-krita", 1000, ("sessions.jsonl",)),
       "cataclysm": ("big-cataclysm", "2026-12-22_mos-pooled", 1000, ("sessions.jsonl",)),
       "rdb": ("rdb-set", "2026-12-23_shipped-test/rdb", 400, ("sessions.jsonl",)),
       "ddb": ("ddb-set", "2026-12-23_shipped-test/ddb", 400, ("sessions.jsonl",)),
       "pp": ("pp-set", "2026-12-23_shipped-test/pp", 400, ("sessions.jsonl",))}
THETA = {"LOGIC": 0.0, "SECURITY": 0.2, "PERFORMANCE": -0.1}
TOK = (r"\b(?:if|else|switch|case)\b|\?", r"\b(?:NULL|nullptr|null|None)\b", r"\breturn\b",
       r"\b(?:throw|catch|try|error|err|assert|ASSERT)\b", r"\b(?:new|delete|malloc|free|realloc|unique_ptr|shared_ptr)\b",
       r"\b(?:for|while|do)\b", r"==|!=|<=|>=", r"\w\s*\(")
out = []


def say(s):
    out.append(s); print(s, flush=True)


def lines(p):
    return [json.loads(l) for l in Path(p).open(encoding="utf-8") if l.strip()]


def answers(files):
    return {(s["artifact"], v["agent"]): v["p_reject"] for f in files for s in lines(f) for v in s["votes"]}


def lo(p):
    p = min(.99, max(.01, p))
    return math.log((1 - p) / p)


def features(it):
    d = it["code"].split("\n\n" + "─" * 60 + "\n")[0].splitlines()
    a = [l[1:] for l in d if l[:1] == "+" and l[:3] != "+++"]; r = [l for l in d if l[:1] == "-" and l[:3] != "---"]
    name = it["file"].lower(); t = "test" in name
    plus = "\n".join(a)
    return [math.log1p(len(a)), math.log1p(len(r)), math.log1p(sum(l[:2] == "@@" for l in d)),
            float(not t and name.endswith((".h", ".hpp", ".hh", ".hxx", ".inl"))), float(t),
            *[math.log1p(len(re.findall(k, plus))) for k in TOK]], len(a) + len(r)


def newton(X, y, mean, prec):
    """Logistic regression with a Gaussian prior, damped Newton."""
    w = mean.copy()
    f = lambda w: np.logaddexp(0, -(2 * y - 1) * (X @ w)).sum() + .5 * (prec * (w - mean) ** 2).sum()  # noqa: E731
    for _ in range(100):
        p = 1 / (1 + np.exp(-np.clip(X @ w, -700, 700)))
        g = X.T @ (p - y) + prec * (w - mean)
        d = np.linalg.solve((X.T * (p * (1 - p))) @ X + np.diag(prec), g); t = 1.0
        while f(w - t * d) > f(w) + 1e-12 and t > 1e-9:
            t /= 2
        w = w - t * d
        if np.abs(t * d).max() < 1e-10:
            break
    return w


def verdicts(r, F, y, tau, fold):
    """(PANEL3, MOS, ONE JEV) margins; REJECT iff < 0. y = 1 for clean."""
    P, M, B = (np.zeros(len(y)) for _ in range(3))
    m = r.mean(1, keepdims=True); Z = np.hstack([r, F, m * F[:, [0, 2, 3, 4]]])
    for k in range(10):
        tr, te = fold != k, fold == k; n1, n = y[tr].sum(), tr.sum()
        for j in range(3):
            w = newton(np.column_stack([np.ones(n), r[tr, j]]), y[tr], np.array([0., 1.]), np.array([1., 1.]))
            e = w[0] + w[1] * r[te, j] - math.log((n1 + 1) / (n - n1 + 1)); P[te] += e
            if j == 0:
                B[te] = e
        mu, sd = Z[tr].mean(0), Z[tr].std(0); sd[sd == 0] = 1
        X = lambda A: np.column_stack([np.ones(len(A)), (A - mu) / sd])  # noqa: E731
        w = newton(X(Z[tr]), y[tr], np.zeros(21), np.array([0.] + [1.] * 20))
        M[te] = X(Z[te]) @ w - math.log((n1 + 1) / (n - n1 + 1))
    return P - tau, M - tau, B - tau


def folds(kind, seed):
    f = np.zeros(len(kind), int); rng = random.Random(seed)
    D, N = [i for i, k in enumerate(kind) if k], [i for i, k in enumerate(kind) if not k]
    rng.shuffle(D); rng.shuffle(N)
    for k in range(10):
        f[D[k::10] + N[k::10]] = k
    return f


def exact(u, v):
    n, k = u + v, min(u, v)
    return min(1., 2 * sum(math.exp(lgamma(n + 1) - lgamma(i + 1) - lgamma(n - i + 1) - n * math.log(2)) for i in range(k + 1))) if n else 1.


def main(test):
    D = {}
    for p, (d, c, n, files) in SRC.items():
        I = [x for x in lines(EXP / d / "items.jsonl") if x["kind"] == "defective"] + lines(EXP / c / "clean_items.jsonl")[:n]
        A = answers(EXP / c / f for f in files); F, churn = zip(*map(features, I))
        D[p] = {"id": [x["id"] for x in I], "y": np.array([float(x["kind"] == "clean") for x in I]), "F": np.array(F), "churn": np.array(churn),
                "tau": np.array([math.log((1 + THETA[x["domain"]]) / (1 - THETA[x["domain"]])) for x in I]),
                "old": np.array([[lo(A[x["id"], s]) for s in S] for x in I])}
    if test:
        news = {"the same answers": {p: x["old"] for p, x in D.items()},
                "moved towards the truth": {p: np.clip(x["old"] + .35 * (2 * x["y"] - 1)[:, None], -lo(.01), lo(.01)) for p, x in D.items()}}
    else:
        A = answers([HERE / "new.jsonl", HERE / "full.jsonl"]); assert len(A) == 25200
        news = {"Jev 1.16": {p: np.array([[lo(A[i, s]) for s in S] for i in x["id"]]) for p, x in D.items()}}
    for name, new in news.items():
        say(f"== {name}")
        G = []
        for seed in (300, *range(1, 2 if test else 13)):
            o, w = [[], [], []], [[], [], []]
            for p, x in D.items():
                f = folds(1 - x["y"], seed)
                for a, r in ((o, x["old"]), (w, new[p])):
                    for j, m in enumerate(verdicts(r, x["F"], x["y"], x["tau"], f)):
                        a[j].append((m < 0) == (x["y"] == 0))
            o, w = [[np.concatenate(j) for j in a] for a in (o, w)]; y = np.concatenate([x["y"] for x in D.values()])
            if seed == 300:
                for j, a in enumerate(("PANEL3", "MOS", "ONE JEV")):
                    u, v = int((w[j] & ~o[j]).sum()), int((o[j] & ~w[j]).sum())
                    say(f"  {a}: old {o[j][y == 0].sum()} / {(~o[j][y == 1]).sum()}, new {w[j][y == 0].sum()} / {(~w[j][y == 1]).sum()}; right alone {u} : {v}, "
                        f"{100 * (u - v) / 8400:+.2f} points, p {exact(u, v):.3g}")
                u, v = int((w[0] & ~w[2]).sum()), int((w[2] & ~w[0]).sum())
                say(f"  PANEL3 against ONE JEV, both new: {u} : {v}, {100 * (u - v) / 8400:+.2f} points, p {exact(u, v):.3g}")
                rng = np.random.default_rng(1); diff = [w[j].astype(float) - o[j] for j in (0, 1)]
                strata = [np.where((np.concatenate([np.full(len(x["y"]), i) for i, x in enumerate(D.values())]) == i) & (y == c))[0] for i in range(6) for c in (0, 1)]
                B = np.array([[100 * d[k].mean() for d in diff] for k in (np.concatenate([rng.choice(s, len(s)) for s in strata]) for _ in range(2000))])
                say("  bootstrap 95% interval: PANEL3 [{:+.2f}, {:+.2f}], MOS [{:+.2f}, {:+.2f}]".format(*np.percentile(B, [2.5, 97.5], axis=0).T.ravel()))
            else:
                G.append([100 * (w[j].mean() - o[j].mean()) for j in (0, 1)])
        G = np.array(G); say(f"  other fold splits ({len(G)}): gain of PANEL3 {G[:, 0].min():+.2f} to {G[:, 0].max():+.2f}, mean {G[:, 0].mean():+.2f}; "
                             f"MOS {G[:, 1].min():+.2f} to {G[:, 1].max():+.2f}, mean {G[:, 1].mean():+.2f}")
    if not test:
        (HERE / "recompute.log").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1:] == ["--test"])
