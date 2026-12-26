"""The control "permuted labels" of labels116.py with 200 shuffles instead of 5; the first five must be the recorded ones. No model call.

    py shuffles116.py            # Python 3.9 with numpy; shuffles116.log"""
import json
from multiprocessing import Pool

import labels116 as L
import numpy as np

C, DRAWS = L.C, 200


def project(p):
    """Correct verdicts per shuffle and class (defects, clean) of one project: the case "any" on 1.16, labels shuffled in training."""
    S = L.both(); old, new = S["old"][p], S["1.16"][p]; ip = C.P6.index(p)
    y, f, tau, _ = C.arr(old); clean = y == 1; r, V = L.seats(new), C.arr(new)[3]
    fs = json.loads((C.HERE / "filter_scores.json").read_text(encoding="utf-8"))[p]
    sc = np.array([fs[x["id"].rsplit(":", 1)[0]][0] if x["defective"] else np.nan for x in old])
    al, real = np.array([v[0] for v in fs.values()]), np.array([v[1] for v in fs.values()]); cut = np.quantile(al, .5); q = float(real[al >= cut].mean())
    A = C.SS.vectors([x for x in C.lines(L.EXP / "2026-12-18_outside-literature" / "rows.jsonl") if x["project"] == p and not x["defective"]])
    rA, FA = L.seats(A), np.array([x["v"] for x in A])[:, 3:16]; eA = np.array([sum(x["e"].values()) for x in A])
    size = lambda R: np.log1p([x["added"] + x["removed"] for x in R])                                # noqa: E731
    dA = L.distance(np.column_stack([rA, size(A)]), np.column_stack([L.seats(old), size(old)]), [x["ftype"] for x in A], np.array([x["ftype"] for x in old]))
    got = np.zeros((DRAWS, 2), int)
    for d in range(DRAWS):
        rng, m = np.random.default_rng([d, ip]), np.zeros(len(y))
        for k in range(10):
            ans = r[L.lender(dA, clean & (f != k), np.random.default_rng([20261226, 1, d, ip, k]))]
            order = np.argsort(ans.mean(1), kind="mergesort"); D = np.where((f != k) & ~clean)[0]; D = D[sc[D] >= cut]
            bad = round(len(D) * (1 - q) / q); j = order[rng.choice(len(A), bad, replace=False)]; N = np.where((f != k) & clean)[0]
            t = np.random.default_rng([d, ip, k]).permutation(np.r_[np.zeros(len(D) + bad), np.ones(len(N))])
            m[f == k] = L.step(L.MAIN[1], None, np.vstack([V[D], L.columns(ans[j], FA[j]), V[N]]), t, None, V[f == k], tau[f == k])
        got[d] = (m[~clean] < 0).sum(), (m[clean] >= 0).sum()
    return got


def main():
    with Pool(6) as pool:
        b = sum(pool.map(project, C.P6, chunksize=1)).sum(1) / 84
    rec = json.loads((L.HERE / "labels116.json").read_text(encoding="utf-8"))["permuted"]
    same = np.abs(b[:5] - rec).max(); sd = b.std(ddof=1)
    s = (f"the first five shuffles against the recorded ones: largest difference {same:.4f} points\n"
         f"{DRAWS} shuffles: mean {b.mean():.2f}%, standard error {sd / DRAWS ** .5:.2f}; one shuffle scatters with a standard deviation of {sd:.2f} points ({b.min():.1f} to {b.max():.1f})\n"
         f"mean of five shuffles: expected 50 +- {sd / 5 ** .5:.2f}, recorded {np.mean(rec):.2f}; single shuffles outside 50 +- 1.6: {100 * np.mean(np.abs(b - 50) > 1.6):.0f}%")
    print(s); assert same < 1e-9
    (L.HERE / "shuffles116.log").write_text(s + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
