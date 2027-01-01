"""Do the findings of more.py hold? No model call.

    py robust.py seats|size|shuffle|printed"""
import itertools
import json
import sys

import numpy as np

import tests as T  # sets the paths
import common as C  # noqa: E402
from tests import HERE, N, P, S, SEATS, Z, alone, ba, covered, d, evidence, fold, free, now, old, other, pair, pj, res, say, show, tau, text, y


def seats():
    say("Which seats, on each stored set of answers? Right decisions with labels | without labels, WaRF's rule")
    for g, c in (("old versions", old), ("1.16, with the text", text), ("1.16, diff alone", alone), ("1.16, 29 December", now)):
        ev = [evidence(x) for x in c]; base = sum(ev) - tau; line = []
        for k in ((0,), (1,), (2,), (0, 1), (0, 2), (1, 2), (0, 1, 2)):
            m, f = sum(ev[i] for i in k) - tau, free([c[i] for i in k]); q = pair(m, base); name = "+".join(SEATS[i][0] for i in k); res[f"{g}, {name}"] = {"ba": ba(m), "vs three": q, "free": ba(f)}
            line.append(f"{name} {ba(m):.2f}|{ba(f):.2f}")
        q = res[f"{g}, B+L"]["vs three"]; say(f"  {g:22s} " + "  ".join(line)); say(f"      BOUNDARY + LOCATE against all three: {show(q)}")


def joint(cols, labels=None):
    lab, m, X = y if labels is None else labels, np.zeros(N), np.column_stack(cols)
    for j in range(6):
        for k in range(10):
            tr, te = (pj == j) & (fold != k), (pj == j) & (fold == k); m[te] = C.fit_apply(X[tr], lab[tr], X[te], tau[te])
    return m


def size():
    F = [Z["F"][:, i] for i in range(5)]; O = {"LOCATE": [now[1]], "BOUNDARY + LOCATE": now[:2], "three seats": now, "three seats + other form (B, L)": now + other[:2], "three seats + old B": now + old[:1], "three seats + old B, L": now + old[:2], "L, C + old B, L": now[1:] + old[:2], "all six": now + old}
    for title, extra in (("joint fit of the seats", []), ("joint fit of the seats with size and file type", F)):
        M = {n: joint(c + extra) for n, c in O.items()}; say(title)
        for n, m in M.items():
            q, l = pair(m, M["three seats"]), pair(m, M["LOCATE"]); res[f"{title}: {n}"] = {"ba": ba(m), "vs three": q, "vs LOCATE": l}; say(f"  {n:32s} {ba(m):.2f}%  vs three seats {show(q):50s}  vs LOCATE {show(l)}")
    churn = Z["added"] + Z["removed"]; ev = {**{("new", s): evidence(now[s]) for s in range(3)}, **{("old", s): evidence(old[s]) for s in range(3)}}; A = sum(ev["new", s] for s in range(3)) - tau; B = ev["new", 1] + ev["new", 2] + ev["old", 0] + ev["old", 1] - tau; L1 = ev["new", 1] - tau
    say("four seats (L, C on 1.16; B, L on 1.13/1.14) by size of the change, gain in points over the panel | over LOCATE")
    for lo, hi in ((0, 5), (5, 20), (20, 60), (60, 10 ** 9)):
        t = (churn > lo) & (churn <= hi); g = lambda a, b: 100 * (((a < 0) == d)[t].mean() - ((b < 0) == d)[t].mean())  # noqa: E731
        say(f"  {lo + 1:>3}-{hi if hi < 1e8 else '':<4} changed lines, {t.sum():>4} changes ({100 * d[t].mean():.0f}% defects): {g(B, A):+.2f} | {g(B, L1):+.2f}   rejected: panel {100 * (A < 0)[t].mean():.1f}%, four seats {100 * (B < 0)[t].mean():.1f}%")
    size = np.log1p(churn); follow = lambda r: float(np.mean([np.corrcoef(size[(pj == j) & (d == k)], r[(pj == j) & (d == k)])[0, 1] for j in range(6) for k in (True, False)]))  # noqa: E731
    say("  correlation of the log-odds with the logarithm of the size, within class and project: " + ", ".join(f"{SEATS[i]} {follow(now[i]):.2f} (1.16) {follow(old[i]):.2f} (old)" for i in range(3)))
    for k, n in ((True, "defects found"), (False, "clean changes passed")):
        say(f"  {n}: panel {100 * ((A < 0) == d)[d == k].mean():.1f}%, four seats {100 * ((B < 0) == d)[d == k].mean():.1f}%, LOCATE {100 * ((L1 < 0) == d)[d == k].mean():.1f}%")


def shuffle():
    """The whole choice of seats on labels shuffled inside each project: nothing may be left of any gain."""
    rng = np.random.default_rng(20261231); cols = {**{f"{s[0]}new": c for s, c in zip(SEATS, now)}, **{f"{s[0]}old": c for s, c in zip(SEATS, old)}}; subsets = [c for n in range(1, 6) for c in itertools.combinations(cols, n)]
    for t in range(6):
        lab = d.copy()
        for j in range(6):
            i = np.where(pj == j)[0]; lab[i] = lab[rng.permutation(i)]
        yy, ev = 1.0 - lab, {}
        for n, r in cols.items():
            e = np.zeros(N)
            for j in range(6):
                for k in range(10):
                    tr, te = (pj == j) & (fold != k), (pj == j) & (fold == k); a, b = P.platt(r[tr], yy[tr]); e[te] = a + b * r[te] - np.log((yy[tr].sum() + 1) / (len(yy[tr]) - yy[tr].sum() + 1))
            ev[n] = e
        R = {c: ((sum(ev[n] for n in c) - tau) < 0) == lab for c in subsets}; got = np.zeros(N, bool)
        for j in range(6):
            c = max(subsets, key=lambda c: np.mean([R[c][pj == i].mean() for i in range(6) if i != j])); got[pj == j] = R[c][pj == j]
        a, b = 100 * got.mean(), 100 * R["Bnew", "Lnew", "Cnew"].mean(); res[f"draw {t}"] = [a, b]; say(f"  shuffled labels, draw {t + 1}: chosen seats {a:.2f}%, panel {b:.2f}%")


def printed():
    """What WaRF prints without labels (LOW, MEDIUM) against the uncapped order and against one Jev, at the same number of changes."""
    conf = {s["artifact"]: (s["confidence"], s["decision"]) for f in ("new", "full") for s in P.lines(P.OLD / f"{f}.jsonl")}; got = np.array([conf[i][0] for i in Z["id"]]); rej = np.array([conf[i][1] == "REJECT" for i in Z["id"]])
    f = free(text); assert (rej == (f < 0)).mean() > .999, (rej == (f < 0)).mean(); right, mean = rej == d, np.mean(text, 0)
    say("answers of 25 December, as WaRF printed them: " + ", ".join(f"{k} {(got == k).sum()} changes, {100 * right[got == k].mean():.1f}% right" for k in sorted(set(got))))
    share = float((got == "MEDIUM").mean()); one = np.ones((1, N)); order = {"WaRF, uncapped order": np.where(f < 0, -1, 1) * np.abs(mean), **{s: text[k] for k, s in enumerate(SEATS)}}
    say(f"the surest {100 * share:.0f}% of each project's changes by another order: " + ", ".join(f"{n} {covered(m, one, share)[0]:.1f}%" for n, m in order.items()))
    m, r = np.abs(mean), right
    say("a printed level from the uncapped mean, the same limits for every project (|mean log-odds| of the three seats):")
    for lo, hi, n in ((0, .4, "below 0.4"), (.4, 1, "0.4 to 1"), (1, 2, "1 to 2"), (2, 9, "above 2")):
        t = (m >= lo) & (m < hi); by = [100 * r[t & (pj == j)].mean() for j in range(6)]; dn = (r & d)[t].sum(); res[n] = [int(t.sum()), 100 * float(r[t].mean()), min(by), max(by)]
        say(f"  {n:10s} {t.sum():>5} changes ({100 * t.mean():.0f}%), right {100 * r[t].mean():.1f}%, projects {min(by):.1f} to {max(by):.1f}%; REJECT right {100 * (d & rej)[t].sum() / max(1, rej[t].sum()):.1f}%, APPROVE right {100 * (~d & ~rej)[t].sum() / max(1, (~rej)[t].sum()):.1f}%")


if __name__ == "__main__":
    part = sys.argv[1]; {"seats": seats, "size": size, "shuffle": shuffle, "printed": printed}[part]()
    (HERE / f"robust_{part}.log").write_bytes(("\n".join(T.out) + "\n").encode("utf-8")); (HERE / f"robust_{part}.json").write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
