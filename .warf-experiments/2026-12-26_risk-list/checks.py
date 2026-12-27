"""Free checks for the plan of the risk-sorted list (README.md). Stored answers only, no model call.

    py checks.py            # Python 3.9 with numpy; checks.log

1 the two orders under both reading budgets    2 the assumed defect rate in "risk per line"
3 early stop of a calibrated panel             4 a list that mixes sessions of two Jev versions
5 how many defects the first rows of a short list hold"""
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "2026-12-26_recheck-1.16"))
import labels116 as L  # noqa: E402
import list116 as K  # noqa: E402

C, out = L.C, []
A, B, LN2 = np.log(.9 / .05), np.log(.1 / .95), np.log(2)


def say(s=""):
    out.append(s); print(s, flush=True)


def main():
    S = L.both(); cat = lambda f, v: np.concatenate([f(S[v][p]) for p in C.P6])                      # noqa: E731
    d, tau = cat(lambda R: C.arr(R)[0], "old") == 0, cat(lambda R: C.arr(R)[2], "old")
    n = cat(lambda R: np.array([x["added"] + x["removed"] for x in R], float), "old")
    r = {v: cat(L.seats, v) for v in S}; e = cat(lambda R: np.array([[x["e"][s] for s in C.SEATS] for x in R]), "1.16")
    w = np.where(d, K.RATE / d.sum(), (1 - K.RATE) / (~d).sum()); risk = {v: tau - r[v].mean(1) for v in S}
    per = lambda x, q: -1 / (1 + np.exp(-np.clip(x, -30, 30)) * (1 - q) / q) / (n + 1)               # noqa: E731
    top = lambda key: K.expected(key, d, w); read = lambda key: K.expected(key, d, w * n)            # noqa: E731
    f = lambda z: " / ".join(f"{x:4.1f}" for x in z) + "%"                                           # noqa: E731
    say("1. Share of the defects in 5 / 10 / 20% of the changes, and in 5 / 10 / 20% of the changed lines (1.16, no labels, 2% defects)")
    for a, key in (("by risk", -risk["1.16"]), ("by risk per changed line", per(risk["1.16"], .02)), ("largest change first", -n)):
        say(f"   {a:<26} changes {f(top(key))}   lines {f(read(key))}")
    say("\n2. By risk per changed line, with another assumed defect rate in the score")
    for q in (.002, .01, .02, .05, .1, .3, .5):
        key = per(risk["1.16"], q); say(f"   {100 * q:4.1f}%   changes {f(top(key))}   lines {f(read(key))}")
    say("\n3. Calibrated panel (Platt fits of the other folds), seats asked in the order " + ", ".join(C.SEATS))
    lam, asked, done = np.zeros(len(d)), np.zeros(len(d), int), np.zeros(len(d), bool)
    for j in range(3):
        lam = np.where(done, lam, lam + e[:, j]); asked += ~done; part = e[:, :j + 1]
        split = (part >= LN2).any(1) & (part <= -LN2).any(1); done |= ((lam >= A) | (lam <= B)) & ~split
    few = np.array([r["1.16"][i, :k].mean() for i, k in enumerate(asked)])
    say(f"   stopped before the third seat: {100 * w[asked < 3].sum():.1f}% of the changes, {100 * (asked[d] < 3).mean():.1f}% of the defects")
    say(f"   risk from all three seats       {f(top(-risk['1.16']))}\n   risk from the seats asked       {f(top(few - tau))}")
    rng = np.random.default_rng(20261226); z = []
    for _ in range(50):
        z.append(top(-np.where(rng.random(len(d)) < .5, risk["old"], risk["1.16"])))
    say(f"\n4. Half of the sessions on the old versions (mean of 50 draws) {f(np.mean(z, 0))}   only old {f(top(-risk['old']))}   only 1.16 {f(top(-risk['1.16']))}")
    say("\n5. Lists of N changes, 2% with a defect: defects among the first 10 / 20 rows, of all; share of the lists whose first 20 rows hold at least one")
    D, N = np.where(d)[0], np.where(~d)[0]
    for size in (50, 100, 300, 1000):
        k = size // 50; g = np.zeros(3); reps = 4000
        for _ in range(reps):
            i = np.r_[rng.choice(D, k, replace=False), rng.choice(N, size - k, replace=False)]; o = np.lexsort((rng.random(size), -risk["1.16"][i]))
            a, b = (o[:10] < k).sum(), (o[:20] < k).sum(); g += [a, b, b > 0]
        g /= reps; say(f"   {size:5d} changes: {g[0]:.2f} / {g[1]:.2f} of {k}; {100 * g[2]:.0f}%   (random order: {10 * k / size:.2f} / {20 * k / size:.2f})")
    (HERE / "checks.log").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
