"""Controls of the free checks (README.md, "Controls"), written after the first results. No model call.

    py controls.py inputs    # would checks 2 and 3 have seen a useful input?
    py controls.py labels    # check 1 with wrong labels that look like defects to Jev, and without any stand-in
    py controls.py recount   # the main numbers again, without common.py's comparison code; the defect rate; one seat vs PANEL3"""
import json
import sys
from math import lgamma, log, exp

import numpy as np

import common as C

out = []


def say(s=""):
    out.append(s); print(s, flush=True)


def inputs(sets, M):
    """An invented input as strong as WORDS (AUC 0.73) and PAST (0.60), but independent of Jev given the label."""
    MOS = {p: M[p]["MOS"] for p in sets}
    for name, dp in (("as strong as WORDS, independent", 0.87), ("as strong as PAST, independent", 0.36), ("noise", 0.0)):
        g, a = [], []
        for seed in range(5):
            A = {}
            for p, R in sets.items():
                y, _, _, V = C.arr(R)
                z = np.random.default_rng([seed, C.P6.index(p)]).normal(size=len(R)) + dp * y
                a.append(C.auc(z, y == 1)); A[p] = C.oof(R, np.column_stack([V, z]))
            g.append(C.compare(sets, A, MOS))
        say(f"  {name}: AUC {np.mean(a):.3f}; against MOS {np.mean([r['gain'] for r in g]):+.2f} "
            f"({min(r['gain'] for r in g):+.2f} to {max(r['gain'] for r in g):+.2f}), largest p {max(r['p'] for r in g):.2g}")


def labels(sets, M):
    """The best 50% of the blamed changes; the wrong ones are the size-matched clean changes that WaRF finds most or least
    suspicious (the least suspicious ones are the hard case), or changes of the natural mix outside the fit."""
    stored = C.lines(C.EXP / "2026-12-18_outside-literature" / "rows.jsonl")
    F = json.loads((C.HERE / "filter_scores.json").read_text(encoding="utf-8"))
    col = C.ns["COLS"]["SIZE+TYPE"]; NL, P3 = ({p: M[p][a] for p in sets} for a in ("NO LABELS", "PANEL3"))
    for name in ("any size-matched clean change", "the more suspicious half", "the less suspicious half", "the least suspicious third"):
        runs = []
        for d in range(5):
            A = {}
            for p, R in sets.items():
                W = C.SS.vectors([x for x in stored if x["project"] == p and not x["defective"]])
                W.sort(key=lambda x: sum(x["e"].values()))
                if name.startswith("the le"):
                    W.reverse()
                n = len(W) // (1 if name.startswith("any") else 2 if name.endswith("half") else 3)
                y, f, tau, V = C.arr(R); s = np.array([F[p][x["id"].rsplit(":", 1)[0]][0] if x["defective"] else np.nan for x in R])
                al = np.array(list(F[p].values())); cut = np.quantile(al[:, 0], .5); q = al[al[:, 0] >= cut, 1].mean()
                rng = np.random.default_rng([d, C.P6.index(p)]); m = np.zeros(len(R))
                for k in range(10):
                    D = np.where((f != k) & (y == 0))[0]; D = D[s[D] >= cut]; bad = round(len(D) * (1 - q) / q)
                    pick = rng.choice(n, bad, replace=bad > n)              # with repeats if there are too few
                    N = np.where((f != k) & (y == 1))[0]
                    Z = np.vstack([V[D], np.array([W[i]["v"] for i in pick]), V[N]])[:, col]
                    m[f == k] = C.fit_apply(Z, np.r_[np.zeros(len(D) + bad), np.ones(len(N))], V[f == k][:, col], tau[f == k])
                A[p] = m
            runs.append(A)
        b = [C.ba(sets, A) for A in runs]; mid = runs[int(np.argsort(b)[2])]; n_, q_ = C.compare(sets, mid, NL), C.compare(sets, mid, P3)
        say(f"  wrong ones = {name}: size and type {np.mean(b):.2f} ({min(b):.2f} to {max(b):.2f}); against no labels {n_['gain']:+.2f} "
            f"(p {n_['p']:.1g}), against PANEL3 with judged labels {q_['gain']:+.2f} (p {q_['p']:.2g})")


def recount(sets, M):
    def p2(u, v):                                                          # exact two-sided binomial from log-gammas
        n, k = u + v, min(u, v)
        return min(1.0, 2 * sum(exp(lgamma(n + 1) - lgamma(i + 1) - lgamma(n - i + 1) - n * log(2)) for i in range(k + 1)))

    def pair(name, a, b):
        u = v = 0
        for p, R in sets.items():
            for x, i, j in zip(R, a[p], b[p]):
                r, s = (i < 0) == x["defective"], (j < 0) == x["defective"]
                u += r and not s; v += s and not r
        say(f"  {name}: {100 * (u - v) / 8400:+.2f} ({u}:{v}, p {p2(u, v):.2g})")
    MOS, P3 = ({p: M[p][a] for p in sets} for a in ("MOS", "PANEL3"))
    for i, s in enumerate(C.SEATS):
        one = {}
        for p, R in sets.items():
            V = C.arr(R)[3]; one[p] = C.oof(R, np.hstack([V[:, [i]], V[:, 3:16], V[:, [i]] * V[:, [3, 5, 6, 7]]]))
        d = sum(int(((one[p] < 0) == np.array([x["defective"] for x in R])).sum()) for p, R in sets.items())
        say(f"  {s} with the diff numbers: {d} of 8400 right, {100 * d / 8400:.2f}%")
        pair("MOS against it", MOS, one); pair("it against PANEL3", one, P3)
    b = c = 0
    for p, (_, f) in C.SRC.items():
        o = [x["outcome"] for x in C.lines(C.EXP / f / "screened.jsonl")]; b += o.count("blamed"); c += o.count("clean")
    say(f"  randomly drawn changes: {b} blamed by a later fix, {c} clean: {100 * b / (b + c):.1f}% carry a defect by the rule")
    part = {p: json.loads((C.HERE / f"part_{p}.json").read_text(encoding="utf-8"))["arms"] for p in sets}
    pair("WORDS against MOS", {p: part[p]["WORDS"] for p in sets}, MOS); pair("PAST against MOS", {p: part[p]["PAST"] for p in sets}, MOS)
    r = []
    for p, R in sets.items():
        y = C.arr(R)[0]
        for k in (0, 1):
            r.append(np.corrcoef(np.array(part[p]["words alone"])[y == k], M[p]["MOS"][y == k])[0, 1])
    say(f"  correlation of the words' score with MOS inside defects and inside clean changes: {np.mean(r):.2f} ({min(r):.2f} to {max(r):.2f})")


if __name__ == "__main__":
    S = C.load(text=False); say(f"{sys.argv[1]}:")
    globals()[sys.argv[1]](S, C.references(S))
    (C.HERE / f"controls_{sys.argv[1]}.log").write_text("\n".join(out) + "\n", encoding="utf-8")
