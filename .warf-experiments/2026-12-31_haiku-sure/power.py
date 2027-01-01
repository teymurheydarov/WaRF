"""How often would the comparison show a true lead? Readers of known strength in Haiku's place, no answer of Haiku used. README.md, log.

    py power.py        # power.log, under a minute

A planted reader has the strength d (1.27: Haiku's, estimated from its stored verdicts) and errors that correlate with WaRF's by rho within project and class."""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

import score_sure as X
from score_sure import T, Z

ROUNDS, DRAWS = 60, 300


def one(case):
    s, rho = case; t = X.drawn(); d, pj = Z["d"], Z["pj"]; m, F = np.mean(T.now, 0), T.free(T.now); rng = np.random.default_rng([1, int(100 * s), int(100 * rho)]); z, got = np.zeros(len(d)), []
    for j in range(6):
        for k in (True, False):
            g = (pj == j) & (d == k); z[g] = (m[g] - m[g].mean()) / m[g].std()
    for _ in range(ROUNDS):                                              # another half of the changes and other errors each time
        t = np.concatenate([rng.choice(np.flatnonzero((pj == j) & (d == k)), ((pj == j) & (d == k)).sum() // 2, replace=False) for j in range(6) for k in (True, False)]); e, q = d[t], pj[t]
        x = np.where(d, -s / 2, s / 2) + rho * z + np.sqrt(1 - rho * rho) * rng.normal(size=len(d)); r = s * x[t]; w = X.strata(q, e, rng, DRAWS); a, b = X.side(m[t], F[t] < 0, e), X.side(r, r < 0, e)
        A, B, o = X.curve(*a, q, w), X.curve(*b, q, w), np.ones((1, len(t))); u, v = X.alone(A, 90) - X.alone(B, 90), A[:, 48] - B[:, 48]; p, h = X.curve(*a, q, o), X.curve(*b, q, o)
        got.append([X.alone(p, 90)[0], X.alone(h, 90)[0], np.percentile(u, 2.5) > 0, (np.percentile(u, 97.5) - np.percentile(u, 2.5)) / 2, p[0, 48] - h[0, 48], np.percentile(v, 2.5) > 0])
    return case, np.mean(got, 0)


if __name__ == "__main__":
    out = []
    with ProcessPoolExecutor(5) as ex:
        for (s, rho), g in ex.map(one, [(1.27, .5), (1.27, .7), (1.35, .5), (1.46, .5), (1.15, .5)]):
            out.append(f"strength {s:.2f}, correlation {rho:.1f}: alone at 90% WaRF {g[0]:.0f}%, reader {g[1]:.0f}%; interval {g[3]:.1f} points to each side; lead shown in {100 * g[2]:.0f}% of the rounds | surest half: WaRF {g[4]:+.1f} points, shown in {100 * g[5]:.0f}%"); print(out[-1], flush=True)
    (Path(__file__).resolve().parent / "power.log").write_bytes(("\n".join(out) + "\n").encode("utf-8"))
