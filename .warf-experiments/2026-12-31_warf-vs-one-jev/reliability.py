"""At a fixed reliability, how much does WaRF take off a reader's hands, and how much does one Jev? Exploratory, no model call.

    py reliability.py        # reliability.log, reliability.json

(1) Decide alone: the largest surest part of the changes on which 90% (85%, 95%) of the decisions are right, in this set of half defects.
(2) Clear: the largest safest part of the changes that holds at most 1, 2, 5 or 10% of the defects, at 2% defects."""
import json

import numpy as np

import tests as T
from tests import HERE, N, W, covered, d, free, labels, now, pj, res, say

GRID = np.arange(2, 101) / 100


def curve(m, dec, draws):
    """Right decisions among the surest part of each project's changes, for every draw and every share of GRID. |m| orders, dec < 0 = REJECT; equal |m| share their place."""
    got, base = np.zeros((len(draws), len(GRID))), np.zeros((len(draws), len(GRID)))
    for j in range(6):
        i = np.where(pj == j)[0]; k = np.unique(-np.round(np.abs(m[i]), 9), return_inverse=True)[1]; right = (dec[i] < 0) == d[i]
        for t, c in enumerate(draws[:, i]):
            n, h = np.r_[0, np.cumsum(np.bincount(k, c))], np.r_[0, np.cumsum(np.bincount(k, c * right))]; got[t] += np.interp(GRID * n[-1], n, h); base[t] += GRID * n[-1]
    return 100 * got / base


def alone(q, level):
    """Per row of a curve the largest share with at least `level` percent right."""
    hit = q >= level; return 100 * np.where(hit.any(1), GRID[len(GRID) - 1 - np.argmax(hit[:, ::-1], 1)], 0)


def cleared(r, w, loss):
    """The largest safest share of the changes holding at most `loss` percent of the defects."""
    k = np.unique(-np.round(r, 9), return_inverse=True)[1]; a, b = np.cumsum(np.bincount(k, w)), np.cumsum(np.bincount(k, w * d)); a, b = np.r_[0, a / a[-1]], np.r_[0, b / b[-1]]
    i = np.searchsorted(b, loss / 100, side="right") - 1; return 100 * float(a[i] + (0 if i + 1 >= len(a) else (loss / 100 - b[i]) / max(b[i + 1] - b[i], 1e-12) * (a[i + 1] - a[i])))


def main():
    rng = np.random.default_rng(20261231); draws = np.zeros((600, N), np.float32)
    for j in range(6):
        for k in (True, False):
            g = np.where((pj == j) & (d == k))[0]; draws[:, g] = rng.multinomial(len(g), np.full(len(g), 1 / len(g)), size=600)
    one, mean, F = np.ones((1, N)), np.mean(now, 0), free(now); L = labels(now)
    perfect = np.where(d, -1., 1.); mixed = rng.permutation(mean); q = alone(curve(perfect, perfect, one), 90)[0], alone(curve(mixed, mixed, one), 90)[0]; assert q[0] == 100 and q[1] == 0, q          # controls
    x = curve(L, L, one)[0]; assert all(abs(x[round(100 * s) - 2] - covered(L, one, s)[0]) < .01 for s in (.1, .3, .5, .7, 1.0))                                   # the curve of test C
    arms = {"without labels": {"WaRF, uncapped order": (mean, F), "WaRF today": (F, F), "BOUNDARY": (now[0], now[0]), "LOCATE": (now[1], now[1]), "CHECKLIST": (now[2], now[2])},
            "with labels": {"WaRF": (L, L), "BOUNDARY": (labels([now[0]]),) * 2, "LOCATE": (labels([now[1]]),) * 2, "CHECKLIST": (labels([now[2]]),) * 2}}
    for kind, A in arms.items():
        say(f"{kind}: share of the changes decided alone at a fixed share of right decisions; difference to the first line with its 95% interval")
        C, O = {n: curve(*a, draws) for n, a in A.items()}, {n: curve(*a, one) for n, a in A.items()}
        for level in (85, 90, 95):
            B = {n: alone(q, level) for n, q in C.items()}; first = next(iter(A)); line = []
            for n in A:
                v = float(alone(O[n], level)[0]); x = B[n] - B[first]; res[f"{kind}, {level}, {n}"] = [v, float(np.percentile(x, 2.5)), float(np.percentile(x, 97.5))]
                line.append(f"{n} {v:.0f}%" + ("" if n == first else f" ({v - res[f'{kind}, {level}, {first}'][0]:+.0f} [{np.percentile(x, 2.5):+.0f}, {np.percentile(x, 97.5):+.0f}])"))
            say(f"  {level}% right: " + "; ".join(line))
    size = -(T.Z["added"] + T.Z["removed"]).astype(float); assert abs(cleared(rng.normal(size=N), W, 5) - 5) < 1.5 and cleared(perfect, W, 0) > 97
    say("\nshare of the changes that can go unread at a fixed loss of defects, 2% defects, no labels used")
    for loss in (1, 2, 5, 10):
        R = {"WaRF": mean, "BOUNDARY": now[0], "LOCATE": now[1], "CHECKLIST": now[2], "smallest first": size}; B = {n: np.array([cleared(r, W * c, loss) for c in draws[:400]]) for n, r in R.items()}; line = []
        for n, r in R.items():
            v, x = cleared(r, W, loss), B[n] - B["WaRF"]; res[f"cleared {loss}, {n}"] = [v, float(np.percentile(x, 2.5)), float(np.percentile(x, 97.5))]; line.append(f"{n} {v:.1f}%" + ("" if n == "WaRF" else f" ({v - cleared(mean, W, loss):+.1f} [{np.percentile(x, 2.5):+.1f}, {np.percentile(x, 97.5):+.1f}])"))
        say(f"  {loss:>2d}% of the defects lost: " + "; ".join(line))
    (HERE / "reliability.log").write_bytes(("\n".join(T.out) + "\n").encode("utf-8")); (HERE / "reliability.json").write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
