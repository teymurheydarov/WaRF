"""Two checks after the result (README.md). No model call.

1. The pairs of equal size again with other code: raw replies, raw Jev answers and sizes counted from the diffs, pair by pair.
2. How far "decided alone at 90% right" moves between random halves of the 8,400 changes.

    py pairs_second.py        # pairs_second.log, under a minute"""
import json
import math
import re
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE.parent / "2026-12-31_warf-vs-one-jev"))
import second as X2  # noqa: E402  (main guarded)

OUT = []


def say(s):
    OUT.append(s); print(s, flush=True)


def pairs():
    got = {}
    for l in (HERE / "answers.jsonl").open(encoding="utf-8"):
        x = json.loads(l); n = int(re.findall(r"\d+", [s for s in x["reply"].split("\n") if s.strip()][1])[0]); got[x["id"]] = min(max(n, .5), 99.5)
    rng, blocks, count, single = np.random.default_rng(77), [], 0, {"WaRF": [], "Haiku": [], "BOUNDARY": []}
    for p, x in X2.load().items():
        use = [k for k, i in enumerate(x["id"]) if i in got]; R = np.column_stack([x["r"][s, "new"] for s in "BLC"]); risk = {"WaRF": -R.mean(1), "BOUNDARY": -R[:, 0], "Haiku": np.array([math.log(got[i] / (100 - got[i])) if i in got else 0. for i in x["id"]])}
        bad, good = [k for k in use if not x["clean"][k]], [k for k in use if x["clean"][k]]; kind = [tuple(f[3:5]) for f in x["F"]]; M = np.zeros((len(bad), len(good))); H = {n: np.zeros(M.shape) for n in risk}
        for a, u in enumerate(bad):
            for b, c in enumerate(good):
                if kind[u] == kind[c] and abs(x["churn"][u] - x["churn"][c]) <= .1 * max(x["churn"][u], x["churn"][c]):
                    M[a, b] = 1; count += 1
                    for n, r in risk.items():
                        H[n][a, b] = 1. if r[u] > r[c] + 1e-9 else .5 if abs(r[u] - r[c]) <= 1e-9 else 0.
            if M[a].any():
                for n in risk:
                    single[n].append(H[n][a].sum() / M[a].sum())
        blocks.append((M, H))
    say(f"{count:,} pairs, {len(single['WaRF'])} defects with a partner: " + ", ".join(f"{n} {100 * np.mean(v):.1f}%" for n, v in single.items())); d = []
    for _ in range(1000):                                                # defects and clean changes drawn again in each project
        s = []
        for M, H in blocks:
            cu, cc = np.bincount(rng.integers(0, len(M), len(M)), minlength=len(M)), np.bincount(rng.integers(0, M.shape[1], M.shape[1]), minlength=M.shape[1]); n = M @ cc; k = n > 0; s.append((cu[k] @ (((H["WaRF"] - H["Haiku"]) @ cc)[k] / n[k]), cu[k].sum()))
        d.append(100 * sum(a for a, _ in s) / sum(b for _, b in s))
    say(f"WaRF minus Haiku {100 * (np.mean(single['WaRF']) - np.mean(single['Haiku'])):+.1f} [{np.percentile(d, 2.5):+.1f}, {np.percentile(d, 97.5):+.1f}]")


def halves():
    import score_sure as X
    Z, rng = X.Z, np.random.default_rng(78); d, pj, m, b, F = Z["d"], Z["pj"], np.mean(X.T.now, 0), Z["r_now"][:, 0], X.T.free(X.T.now); own = X.drawn(); got = []
    def both(t):  # noqa: E306
        one = np.ones((1, len(t))); return [float(X.alone(X.curve(*X.side(r[t], v[t], d[t]), pj[t], one), 90)[0]) for r, v in ((m, F < 0), (b, b < 0))]
    for _ in range(400):
        got.append(both(np.concatenate([rng.choice(np.flatnonzero((pj == j) & (d == k)), ((pj == j) & (d == k)).sum() // 2, replace=False) for j in range(6) for k in (True, False)])))
    got, here = np.array(got), both(own)
    for i, n in enumerate(("WaRF", "BOUNDARY")):
        say(f"{n} alone at 90% on 400 random halves: middle {np.median(got[:, i]):.0f}%, 5 to 95% of them {np.percentile(got[:, i], 5):.0f} to {np.percentile(got[:, i], 95):.0f}%; this half {here[i]:.0f}%, as low or lower in {100 * (got[:, i] <= here[i]).mean():.0f}% of them")


if __name__ == "__main__":
    pairs(); halves(); (HERE / "pairs_second.log").write_bytes(("\n".join(OUT) + "\n").encode("utf-8"))
