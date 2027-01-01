"""The two exploratory follow-ups F and G of PLAN.md's amendment on data.npz. No model call.

    py more.py F|G"""
import itertools
import json
import sys

import numpy as np

import tests as T
from tests import HERE, N, S, SEATS, Z, ba, covered, d, evidence, free, now, old, other, pair, pj, res, say, show, tau


def F():
    rng = np.random.default_rng(20261231); draws = np.zeros((2000, N), np.float32); one = np.ones((1, N))
    for j in range(6):
        for k in (True, False):
            g = np.where((pj == j) & (d == k))[0]; draws[:, g] = rng.multinomial(len(g), np.full(len(g), 1 / len(g)), size=2000)
    capped, mean = free(now), np.mean(now, 0); lo, hi = S.CAP; say(f"caps of a seat's evidence without labels: {lo:.3f} to {hi:+.3f}")
    say(f"changes on which all three seats are capped on the same side: {100 * float(((np.array(now) >= hi).all(0) | (np.array(now) <= lo).all(0)).mean()):.0f}%")
    arms = {"WaRF today": capped, "WaRF, uncapped order": np.where(capped < 0, -1, 1) * np.abs(mean), "mean, uncapped, minus tau": mean - tau, "mean, uncapped": mean,
            **{s: now[k] for k, s in enumerate(SEATS)}}
    for n, m in arms.items():
        res[n] = {"ba": ba(m), **{str(s): float(covered(m, one, s)[0]) for s in (.1, .2, .3, .5, .7, 1)}}; say(f"  {n:28s} all {ba(m):.2f}%   surest " + "  ".join(f"{100 * s:.0f}%: {res[n][str(s)]:.1f}" for s in (.1, .2, .3, .5, .7)))
    a = arms["WaRF, uncapped order"]; flips = float(((capped < 0) & (mean > 0) | (capped >= 0) & (mean < 0)).mean()); say(f"decisions of WaRF whose sign differs from the uncapped mean: {100 * flips:.1f}%")
    for b in ("WaRF today", *SEATS):
        for s in (.3, .5, .7):
            x = covered(a, draws, s) - covered(arms[b], draws, s); q = {"gain": res["WaRF, uncapped order"][str(s)] - res[b][str(s)], "lo": float(np.percentile(x, 2.5)), "hi": float(np.percentile(x, 97.5)), "p": float(2 * min((x <= 0).mean(), (x >= 0).mean()))}
            res[f"uncapped order - {b}, {s}"] = q; say(f"  uncapped order minus {b:10s} at {100 * s:.0f}%: {q['gain']:+.2f} [{q['lo']:+.2f}, {q['hi']:+.2f}]  p {q['p']:.3g}")


def G():
    seat = {f"{s[0]}{v}": c for v, cols in (("new", now), ("old", old)) for s, c in zip(SEATS, cols)}; ev = {n: evidence(c) for n, c in seat.items()}; right = lambda m: ((m < 0) == d)  # noqa: E731
    base = sum(ev[f"{s[0]}new"] for s in SEATS) - tau; one = ev["Lnew"] - tau; new3 = tuple(f"{s[0]}new" for s in SEATS)
    say("three seats, one per question, every choice of versions (with labels | without)")
    for vs in itertools.product(("new", "old"), repeat=3):
        k = [f"{s[0]}{v}" for s, v in zip(SEATS, vs)]; m = sum(ev[n] for n in k) - tau; q, l, f = pair(m, base), pair(m, one), free([seat[n] for n in k]); res[" ".join(k)] = {"ba": ba(m), "vs panel": q, "vs LOCATE": l, "free": ba(f), "free vs panel": pair(f, free(now))}
        say(f"  {' '.join(k):18s} {ba(m):.2f}%  vs panel {show(q):48s} vs LOCATE {l['gain']:+.2f} | {ba(f):.2f}% {pair(f, free(now))['gain']:+.2f}")
    say("\ncontrols with three seats: BOUNDARY, LOCATE or CHECKLIST on 1.16 with the other form of the input")
    for s in range(3):
        m = sum(ev[n] for n in new3) - ev[new3[s]] + evidence(other[s]) - tau; say(f"  {SEATS[s]:10s} {ba(m):.2f}%  {show(pair(m, base))}"); res[f"other form {SEATS[s]}"] = pair(m, base)
    subsets = [c for n in range(1, 6) for c in itertools.combinations(seat, n)]; R = {c: right(sum(ev[n] for n in c) - tau) for c in subsets}
    say("\nbest choice of seats, made on the other five projects and judged on the sixth")
    for name, allowed in (("one seat", [c for c in subsets if len(c) == 1]), ("up to 3 seats, 1.16 only", [c for c in subsets if len(c) <= 3 and all("new" in n for n in c)]), ("up to 3 seats, both versions", [c for c in subsets if len(c) <= 3]), ("up to 5 seats, both versions", subsets)):
        got, choice = np.zeros(N, bool), []
        for j in range(6):
            c = max(allowed, key=lambda c: (np.mean([R[c][pj == i].mean() for i in range(6) if i != j]), -len(c))); got[pj == j] = R[c][pj == j]; choice.append("+".join(c))
        m = np.where(got == d, -1.0, 1.0); assert (right(m) == got).all(); q, l = pair(m, base), pair(m, one); res[name] = {"ba": ba(m), "vs panel": q, "vs LOCATE": l, "choice": choice}
        say(f"  {name:30s} {ba(m):.2f}%  vs panel {show(q)}  vs LOCATE {show(l)}"); say("      " + " | ".join(choice))
    wrong = {n: ~right(ev[n] - tau) for n in ev}; now3 = np.array([wrong[n] for n in new3]).all(0); res["floor"] = int(now3.sum())
    say(f"\nall three seats of 1.16 wrong: {now3.sum()} changes; right on them: " + ", ".join(f"{n} {100 * (~wrong[n])[now3].mean():.0f}%" for n in ev if "old" in n) + "; other form of the input, 1.16: " + ", ".join(f"{SEATS[s]} {100 * right(evidence(other[s]) - tau)[now3].mean():.0f}%" for s in range(3)))
    ok = np.array([~wrong[n] for n in new3]).all(0); say(f"all three right: {ok.sum()} changes; wrong on them: " + ", ".join(f"{n} {100 * wrong[n][ok].mean():.0f}%" for n in ev if "old" in n))


if __name__ == "__main__":
    part = sys.argv[1]; {"F": F, "G": G}[part]()
    (HERE / f"more_{part}.log").write_bytes(("\n".join(T.out) + "\n").encode("utf-8")); (HERE / f"more_{part}.json").write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
