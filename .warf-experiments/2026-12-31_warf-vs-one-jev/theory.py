"""When does one more reader help? The two-reader formula on the stored answers. No model call.

    py theory.py        # theory.log, theory.json

Two readers of strengths d1 >= d2 whose errors correlate by rho reach together d^2 = (d1^2 + d2^2 - 2 rho d1 d2) / (1 - rho^2); the second one
gets a positive weight only if rho < d2 / d1. Balanced accuracy = Phi(d / 2), AUC = Phi(d / sqrt 2)."""
import json
import math
from statistics import NormalDist

import numpy as np

import beyond as Y
import tests as T
from tests import HERE, N, Z, ba, d, evidence, free, labels, now, old, other, pj, res, say

G = NormalDist()


def rho(a, b):
    return float(np.mean([np.corrcoef(a[(pj == j) & (d == k)], b[(pj == j) & (d == k)])[0, 1] for j in range(6) for k in (True, False)]))


def rest(r):
    """r without what size and file type explain, within project and class."""
    e, X = np.zeros(N), np.column_stack([np.ones(N), Z["F"][:, :5]])
    for j in range(6):
        for k in (True, False):
            g = (pj == j) & (d == k); e[g] = r[g] - X[g] @ np.linalg.lstsq(X[g], r[g], rcond=None)[0]
    return e


def both(d1, d2, r):
    return math.sqrt((d1 * d1 + d2 * d2 - 2 * r * d1 * d2) / (1 - r * r))


def main():
    E = {**{n: evidence(now[i]) for i, n in enumerate("BLC")}, **{n + "old": evidence(old[i]) for i, n in enumerate("BLC")}, **{n + "other": evidence(other[i]) for i, n in enumerate("BL")}}
    panel = E["B"] + E["L"] + E["C"]; tau = T.tau; d1 = 2 * G.inv_cdf(ba(panel - tau) / 100)
    say("second reader            alone    correlation with the panel   d2/d1   predicted together   decisions that differ from the panel's")
    for n, e in (("BOUNDARY 1.13", E["Bold"]), ("LOCATE 1.14", E["Lold"]), ("CHECKLIST 1.14", E["Cold"]), ("old panel", E["Bold"] + E["Lold"] + E["Cold"]), ("B, L on the other form", E["Bother"] + E["Lother"])):
        d2, r = 2 * G.inv_cdf(ba(e - tau) / 100), rho(panel, e); p = 100 * G.cdf(both(d1, d2, r) / 2) if r < d2 / d1 else ba(panel - tau); f = 100 * float((((e - tau) < 0) != ((panel - tau) < 0)).mean())
        res[n] = {"alone": ba(e - tau), "rho": r, "ratio": d2 / d1, "predicted": p, "differ": f}; say(f"  {n:24s} {ba(e - tau):.2f}%   {r:.3f}   {d2 / d1:.3f}   {p:.2f}% ({p - ba(panel - tau):+.2f})   {f:.1f}%")
    say(f"  BOUNDARY and LOCATE on 1.16 decide differently on {100 * float((((E['B'] - tau) < 0) != ((E['L'] - tau) < 0)).mean()):.1f}% of the changes")
    say("\nquestions to one version only: the model of equal seats")
    m = np.mean([2 * G.inv_cdf(ba(E[n] - tau) / 100) for n in "BLC"]); r = np.mean([rho(E["B"], E["L"]), rho(E["B"], E["C"]), rho(E["L"], E["C"])])
    for k in (1, 2, 3, 5, 10, math.inf):
        v = 100 * G.cdf(m * math.sqrt(k / (1 + (k - 1) * r) if k < math.inf else 1 / r) / 2); res[f"equal seats {k}"] = v; say(f"  {k} seats: {v:.2f}%" + (f"   (measured {ba(panel - tau):.2f}%)" if k == 3 else ""))
    say(f"  mean strength {m:.3f}, mean correlation {r:.3f}")
    say("\nthe same at equal size, type and project (AUC)")
    a, b = Y.pairs(); w = 1 / np.bincount(a, minlength=N)[a]; auc = lambda q: float((((-q[a] > -q[b]) + .5 * (q[a] == q[b])) * w).sum() / w.sum())  # noqa: E731
    P, O = np.mean(now, 0), np.mean(old, 0); d1 = math.sqrt(2) * G.inv_cdf(auc(P))
    for n, q in (("BOUNDARY 1.13", old[0]), ("LOCATE 1.14", old[1]), ("old panel", O)):
        d2, r = math.sqrt(2) * G.inv_cdf(auc(q)), rho(rest(P), rest(q)); p = 100 * G.cdf(both(d1, d2, r) / math.sqrt(2)) if r < d2 / d1 else 100 * auc(P); res["equal size " + n] = {"rho": r, "ratio": d2 / d1, "predicted": p}
        say(f"  {n:16s} AUC {100 * auc(q):.1f}   correlation {r:.3f}   d2/d1 {d2 / d1:.3f}   predicted together {p:.1f} against {100 * auc(P):.1f}")
    say("\nhow different must a fourth reading be? As strong as BOUNDARY; gain over the panel by its correlation with the panel")
    d1, d2 = 2 * G.inv_cdf(ba(panel - tau) / 100), 2 * G.inv_cdf(ba(E["B"] - tau) / 100)
    for r in (.9, .8, .7, .65, .6, .5):
        v = 100 * G.cdf(both(d1, d2, r) / 2) - ba(panel - tau); res[f"needed {r}"] = v; say(f"  {r:.2f}: {v:+.2f}")
    say("\nfrom the share of different decisions to the correlation of the errors, two readers as strong as BOUNDARY: " + ", ".join(f"{x}%: {(1 + d2 * d2 / 4) * math.cos(math.pi * x / 100) - d2 * d2 / 4:.2f}" for x in (11, 13, 17, 22)))
    say("\nlead of the panel over one Jev by the size of the change (added plus removed lines), balanced accuracy in %")
    size = Z["added"] + Z["removed"]; L, F = labels(now), free(now); one = {"BOUNDARY": (labels([now[0]]), now[0]), "LOCATE": (labels([now[1]]), now[1])}
    for lo, hi in ((0, 5), (6, 20), (21, 60), (61, 10 ** 9)):
        g = (size >= lo) & (size <= hi); acc = lambda v: 50 * float(((v < 0)[g & d]).mean() + ((v >= 0)[g & ~d]).mean())  # noqa: E731
        res[f"size {lo}"] = q = {"defects": int((g & d).sum()), "clean": int((g & ~d).sum()), "panel": acc(L), **{n: acc(v[0]) for n, v in one.items()}, "panel, free": acc(F), **{n + ", free": acc(v[1]) for n, v in one.items()}}
        say(f"  {lo:>3d} to {hi if hi < 1e6 else 'more':>4}: {q['defects']} defects, {q['clean']} clean; with labels panel {q['panel']:.1f}, BOUNDARY {q['BOUNDARY']:.1f}, LOCATE {q['LOCATE']:.1f}; without {q['panel, free']:.1f}, {q['BOUNDARY, free']:.1f}, {q['LOCATE, free']:.1f}")
    (HERE / "theory.log").write_bytes(("\n".join(T.out) + "\n").encode("utf-8")); (HERE / "theory.json").write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
