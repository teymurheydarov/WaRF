"""What do the seats know beyond the size of a change? Pairs of a defect and a clean change of the same project, file type and size only. No model call.

    py beyond.py

AUC: the share of such pairs in which the defect gets the higher risk (ties count half). Size: added plus removed lines, equal up to 10%, so exactly equal below ten lines."""
import json

import numpy as np

import tests as T
from tests import HERE, N, SEATS, Z, d, now, old, other, pj, res, say

size, ftype = (Z["added"] + Z["removed"]).astype(float), Z["F"][:, 3] * 2 + Z["F"][:, 4]


def pairs():
    A, B = [], []
    for j in range(6):
        for t in np.unique(ftype):
            g = np.where((pj == j) & (ftype == t))[0]; x, c = g[d[g]], g[~d[g]]
            if len(x) and len(c):
                near = np.abs(size[x][:, None] - size[c][None]) <= .1 * np.maximum(size[x][:, None], size[c][None]); i, k = np.where(near); A.append(x[i]); B.append(c[k])
    return np.concatenate(A), np.concatenate(B)


def main():
    a, b = pairs(); say(f"{len(a):,} pairs of equal size, type and project; {len(set(a.tolist())):,} of 4,200 defects and {len(set(b.tolist())):,} of 4,200 clean changes have a partner")
    w = 1 / np.bincount(a, minlength=N)[a]                               # every defect counts the same
    hits = lambda r: ((-r[a] > -r[b]) + .5 * (r[a] == r[b])).astype(np.float32)  # noqa: E731
    auc = lambda r: 100 * float((hits(r) * w).sum() / w.sum())  # noqa: E731
    M = {"size of the change": -size, **{f"{s}, 1.16": now[i] for i, s in enumerate(SEATS)}, "panel, 1.16 (mean of three)": np.mean(now, 0), **{f"{s}, old": old[i] for i, s in enumerate(SEATS)}, "panel, old": np.mean(old, 0),
         "BOUNDARY + LOCATE, 1.16": np.mean(now[:2], 0), "panel + old B, L": np.mean(now + old[:2], 0), "L, C + old B, L": np.mean(now[1:] + old[:2], 0), "all six": np.mean(now + old, 0), "panel + other form of B, L": np.mean(now + other[:2], 0)}
    rng = np.random.default_rng(20261231); H, parts = np.array([hits(r) for r in M.values()]), []
    for _ in range(10):                                                  # 1,000 bootstrap draws of the changes, 100 at a time
        c = np.array([np.bincount(rng.integers(0, N, N), minlength=N) for _ in range(100)], np.float32); v = (c[:, a] * c[:, b] * w.astype(np.float32)).T; parts.append(100 * (H @ v) / v.sum(0))
    boot = dict(zip(M, np.concatenate(parts, 1)))
    for n, r in M.items():
        res[n] = auc(r); g = {}
        for ref in ("panel, 1.16 (mean of three)", "LOCATE, 1.16", "BOUNDARY, 1.16"):
            x = boot[n] - boot[ref]; g[ref] = [res[n] - auc(M[ref]), float(np.percentile(x, 2.5)), float(np.percentile(x, 97.5))]
        res[n + ", gains"] = g; say(f"  {n:32s} {res[n]:.1f}   " + "   ".join(f"minus {k.split(',')[0]} {v[0]:+.2f} [{v[1]:+.2f}, {v[2]:+.2f}]" for k, v in g.items()))
    assert abs(res["size of the change"] - 50) < 2
    say("\nwithin-class correlation after size and file type are taken out (mean over projects and classes)")
    X = np.column_stack([np.ones(N), Z["F"][:, :5]])
    def rest(r):  # noqa: E306
        e = np.zeros(N)
        for j in range(6):
            for k in (True, False):
                g = (pj == j) & (d == k); e[g] = r[g] - X[g] @ np.linalg.lstsq(X[g], r[g], rcond=None)[0]
        return e
    E = {**{f"{s[0]}new": rest(now[i]) for i, s in enumerate(SEATS)}, **{f"{s[0]}old": rest(old[i]) for i, s in enumerate(SEATS)}}
    for x, z in (("Bnew", "Lnew"), ("Bnew", "Cnew"), ("Lnew", "Cnew"), ("Bnew", "Bold"), ("Lnew", "Lold"), ("Cnew", "Cold"), ("Lnew", "Bold")):
        q = float(np.mean([np.corrcoef(E[x][(pj == j) & (d == k)], E[z][(pj == j) & (d == k)])[0, 1] for j in range(6) for k in (True, False)])); res[f"rho {x} {z}"] = q; say(f"  {x} - {z}: {q:.3f}")
    (HERE / "beyond.log").write_bytes(("\n".join(T.out) + "\n").encode("utf-8")); (HERE / "beyond.json").write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
