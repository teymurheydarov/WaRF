"""Checks 2 and 3 (README.md): the words of the diff and the file's past fixes as further inputs of MOS.

    py check23_inputs.py <project>   # part_<project>.json; one process per project, they can run at the same time
    py check23_inputs.py             # then: check23_inputs.log, check23.json"""
import json
import math
import sys
from bisect import bisect_left
from datetime import date, timedelta
from pathlib import PurePosixPath

import numpy as np

import common as C

out = []


def say(s=""):
    out.append(s); print(s, flush=True)


def day(s):
    return date.fromisoformat(s).toordinal()


def past(R, p):
    """Sampled earlier fixes of the same file and folder: ln(1 + number within two years, and ever), and closeness of the
    last one. A fix counts only if it is dated before the change."""
    files, dirs = {}, {}
    for c in C.lines(C.EXP / C.SRC[p][0] / "candidates_stream.jsonl" if p != "rdb" else C.EXP / "rdb-set" / "candidates.jsonl"):
        d = day(c["date"]) + c["fix_days"]
        files.setdefault(c["file"], []).append(d); dirs.setdefault(str(PurePosixPath(c["file"]).parent), []).append(d)
    for t in (files, dirs):
        for v in t.values():
            v.sort()
    F = []
    for x in R:
        d, row = day(x["date"]), []
        for t, k in ((files, x["file"]), (dirs, str(PurePosixPath(x["file"]).parent))):
            v = t.get(k, []); i = bisect_left(v, d)
            row += [math.log1p(i), math.log1p(i - bisect_left(v, d - 730)), math.exp(-(d - v[i - 1]) / 365) if i else 0.0]
        F.append(row)
    return np.array(F)


def words(K, t, f, tau_folds):
    """{fold: (score of the training rows, score of the test rows)}; a training row's score comes from the other training
    folds, so the last step sees it as it will see the test rows."""
    res = {}
    for k in range(10):
        tr, te = np.where(f != k)[0], np.where(f == k)[0]
        s = np.zeros(len(tr))
        for j in range(3):                                  # three inner parts of the nine training folds
            part = np.isin(f[tr], [q for i, q in enumerate(q for q in range(10) if q != k) if i % 3 == j])
            s[part] = C.ridge(K, t, tr[~part], tr[part])
        res[k] = (s, C.ridge(K, t, tr, te))
    return res


def margins(R, V, W=None, P=None):
    y, f, tau, _ = C.arr(R)
    m = np.zeros(len(R))
    for k in range(10):
        tr, te = f != k, f == k
        A, B = [V[tr]], [V[te]]
        if W is not None:
            A.append(W[k][0][:, None]); B.append(W[k][1][:, None])
        if P is not None:
            A.append(P[tr]); B.append(P[te])
        m[te] = C.fit_apply(np.hstack(A), y[tr], np.hstack(B), tau[te])
    return m


def main(only=None):
    """With a project name: that project's margins into part_<name>.json. Without: all parts together."""
    sets = C.load(); M = C.references(sets)
    say("control: PANEL3 and MOS reproduce the known counts")
    rng = np.random.default_rng([20261224, C.P6.index(only) if only else 0])
    arms = {a: {} for a in ("WORDS", "PAST", "WORDS+PAST", "words shuffled", "past shuffled", "words alone", "past alone")}
    new = {a: {} for a in ("MOS", "PANEL3", "WORDS", "PAST", "WORDS+PAST")}; later = {}
    for p, R in sets.items():
        if only and p != only:
            continue
        if not only:
            o = np.argsort([x["date"] for x in R], kind="mergesort"); later[p] = [R[i] for i in o[round(0.6 * len(R)):]]
            part = json.loads((C.HERE / f"part_{p}.json").read_text(encoding="utf-8"))
            say(part["note"])
            for D, S in ((arms, part["arms"]), (new, part["new"])):
                for a in D:
                    D[a][p] = np.array(S[a])
            continue
        y, f, tau, V = C.arr(R); t = 1 - 2 * (1 - y)        # +1 clean, -1 defect
        X = C.tfidf([C.tokens(x["diff"]) for x in R]); K = X @ X.T
        W, H = words(K, t, f, tau), past(R, p)
        q = rng.permutation(len(R))
        arms["WORDS"][p], arms["PAST"][p], arms["WORDS+PAST"][p] = margins(R, V, W), margins(R, V, None, H), margins(R, V, W, H)
        arms["words shuffled"][p] = margins(R, V, words(K[np.ix_(q, q)], t, f, tau)); arms["past shuffled"][p] = margins(R, V, None, H[q])
        arms["words alone"][p] = margins(R, np.zeros((len(R), 1)), W); arms["past alone"][p] = margins(R, H)
        dfc = y == 0
        say(f"  {p}: AUC words {C.auc(-arms['words alone'][p], dfc):.3f}, past {C.auc(-arms['past alone'][p], dfc):.3f}, "
            f"MOS {C.auc(-M[p]['MOS'], dfc):.3f}, words+past in MOS {C.auc(-arms['WORDS+PAST'][p], dfc):.3f}; "
            f"changes with an earlier sampled fix in the file: defects {np.mean(H[dfc, 0] > 0):.0%}, clean {np.mean(H[~dfc, 0] > 0):.0%}")
        # older 60% -> newer 40%
        o = np.argsort([x["date"] for x in R], kind="mergesort"); cut = round(0.6 * len(R)); a, b = o[:cut], o[cut:]
        later[p] = [R[i] for i in b]
        s = np.zeros(cut)
        for j in range(3):
            part = np.arange(cut) % 3 == j
            s[part] = C.ridge(K, t, a[~part], a[part])
        wa, wb = s[:, None], C.ridge(K, t, a, b)[:, None]
        new["PANEL3"][p] = C.ns["margins_panel3"]([R[i] for i in a], y[a], later[p])
        for name, A, B in (("MOS", [V[a]], [V[b]]), ("WORDS", [V[a], wa], [V[b], wb]), ("PAST", [V[a], H[a]], [V[b], H[b]]),
                           ("WORDS+PAST", [V[a], wa, H[a]], [V[b], wb, H[b]])):
            new[name][p] = C.fit_apply(np.hstack(A), y[a], np.hstack(B), tau[b])
        (C.HERE / f"part_{p}.json").write_text(json.dumps({"note": out[-1], "arms": {a: list(d[p]) for a, d in arms.items()},
                                                           "new": {a: list(d[p]) for a, d in new.items()}}), encoding="utf-8")
        return
    MOS = {p: M[p]["MOS"] for p in sets}
    say(f"\nTen folds, 8,400 changes. PANEL3 {C.ba(sets, {p: M[p]['PANEL3'] for p in sets}):.2f}, MOS {C.ba(sets, MOS):.2f}")
    res = {a: C.compare(sets, arms[a], MOS) for a in arms}
    prim = ("WORDS", "PAST", "WORDS+PAST")
    for a, h in zip(prim, C.holm([res[a]["p"] for a in prim])):
        res[a]["p_holm"] = h
    for a, r in res.items():
        say(f"  {a:<15} {C.ba(sets, arms[a]):.2f}  against MOS {r['gain']:+.2f} ({r['u']}:{r['v']}, p {r['p']:.2g}"
            + (f", Holm {r['p_holm']:.2g}" if "p_holm" in r else "") + ")  per project " + " / ".join(f"{v:+.1f}" for v in r["per"].values()))
    say(f"\nFitted on the older 60%, tested on the newer 40% ({sum(map(len, later.values()))} changes)")
    acc = lambda A: {p: (A[p] < 0) == np.array([x["defective"] for x in later[p]]) for p in later}  # noqa: E731
    ref = acc(new["MOS"])
    for a in new:
        g = acc(new[a]); u = sum(int((g[p] & ~ref[p]).sum()) for p in g); v = sum(int((ref[p] & ~g[p]).sum()) for p in g)
        n = sum(map(len, later.values())); b = np.mean([50 * (np.mean(g[p][[x["defective"] for x in later[p]]]) + np.mean(g[p][[not x["defective"] for x in later[p]]])) for p in g])
        say(f"  {a:<11} right {100 * sum(g[p].sum() for p in g) / n:.2f}% (balanced, mean of projects {b:.2f}); against MOS {100 * (u - v) / n:+.2f} ({u}:{v}, p {C.mcnemar(u, v):.2g})")
        res["later " + a] = {"u": u, "v": v, "gain": 100 * (u - v) / n}
    (C.HERE / "check23.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    (C.HERE / "check23_inputs.log").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main(*sys.argv[1:])
