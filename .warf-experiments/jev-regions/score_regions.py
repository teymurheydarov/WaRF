"""Score the before/after development (README.md "Analysis"), from stored answers only.

    python score_regions.py      # writes score_regions.log and score_regions.json"""
import json
import math
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP / "jev-headroom"))
import headroom as H  # noqa: E402  (the three projects as ../pooled-dev/cross-project/cross.py loads them)
from headroom import cross  # noqa: E402
from warf.calibration import approve_logodds, fit_logistic, _logit  # noqa: E402

out = []


def say(s=""):
    out.append(s); print(s, flush=True)


FILES = {"RocksDB": "rdb", "DuckDB": "ddb", "PPSSPP": "pp"}
P3 = H.P3


def regions(proj):
    new, old = {}, {}
    for l in (HERE / f"regions_{proj}.jsonl").open(encoding="utf-8"):
        r = json.loads(l)
        (new if r["region"] == "new" else old)[r["id"]] = approve_logodds(min(0.99, max(0.01, r["p_reject"])))
    return new, old


def mcnemar(right_a, right_b, ids):
    n10 = sum(1 for i in ids if right_a[i] and not right_b[i])
    n01 = sum(1 for i in ids if right_b[i] and not right_a[i])
    n = n10 + n01
    p = min(1.0, 2 * sum(math.comb(n, k) for k in range(min(n10, n01) + 1)) / 2 ** n) if n else 1.0
    return n10, n01, p


def predict(D, rnew, rold, rep):
    """Per arm, per change: True = APPROVE. Also the r_old weight of PANEL3+OLD per fold."""
    pred = {"PANEL3": {}, "PANEL3+DELTA": {}, "PANEL3+OLD": {}}
    w_old = []
    for k, test in enumerate(D["folds"][rep]):
        train = [i for f in D["folds"][rep][:k] + D["folds"][rep][k + 1:] for i in f]
        mean_old = statistics.fmean(rold[i] for i in train if i in rold)
        ro = lambda i: rold.get(i, mean_old)  # noqa: E731  (a new file has no old region)
        delta = {i: rnew[i] - ro(i) for i in train + test}
        fits = {s: cross.fit_platt([D["R"][s][i] for i in train], [D["Y"][i] for i in train]) for s in P3}
        fd = cross.fit_platt([delta[i] for i in train], [D["Y"][i] for i in train])

        def pooled(i):
            g = {}
            for s in P3:
                g.setdefault(cross.GROUP.get(s, s), []).append(fits[s].evidence(D["R"][s][i]))
            return sum(sum(v) / len(v) for v in g.values())

        X = [[1.0, pooled(i), ro(i)] for i in train]
        ys = [D["Y"][i] for i in train]
        w = fit_logistic(X, ys, 1.0)
        n_clean = sum(1 for y in ys if y == 1)
        bias = w[0] - _logit((n_clean + 1) / (len(ys) + 2))
        w_old.append(w[2])
        for i in test:
            lam = pooled(i)
            pred["PANEL3"][i] = lam >= D["tau"][i]
            pred["PANEL3+DELTA"][i] = lam + fd.evidence(delta[i]) >= D["tau"][i]
            pred["PANEL3+OLD"][i] = bias + w[1] * lam + w[2] * ro(i) >= D["tau"][i]
    return pred, w_old


def main():
    res, sums = {}, {}
    for name, proj in FILES.items():
        D = H.PROJ[name]
        ids = D["ids"]
        rnew, rold = regions(proj)
        missing = [i for i in ids if i not in rnew]
        if missing:
            raise SystemExit(f"{name}: {len(missing)} changes without a NEW answer, e.g. {missing[:2]}")
        P = [i for i in ids if D["Y"][i] == -1]; N = [i for i in ids if D["Y"][i] == 1]
        both = [i for i in ids if i in rold]
        say(f"\n=== {name}: {len(ids)} changes, {len(both)} with an old region")
        margin, _ = H.panel3_pred(D)
        lam = {i: margin[i] + D["tau"][i] for i in ids}
        feats = {"r_new": rnew, "r_old": rold, "DELTA": {i: rnew[i] - rold[i] for i in both}}
        say("view        AUC     d'    within-class corr with PANEL3 evidence / with BOUNDARY on the diff")
        for f, v in feats.items():
            sub = [i for i in ids if i in v]
            Ps = [i for i in sub if D["Y"][i] == -1]; Ns = [i for i in sub if D["Y"][i] == 1]
            sd = math.sqrt((statistics.pvariance([v[i] for i in Ps]) * len(Ps)
                            + statistics.pvariance([v[i] for i in Ns]) * len(Ns)) / (len(sub) - 2))
            dp = (statistics.fmean(v[i] for i in Ns) - statistics.fmean(v[i] for i in Ps)) / sd
            cors = []
            for other in (lam, D["R"]["BOUNDARY"]):
                c = [statistics.correlation([v[i] for i in grp], [other[i] for i in grp]) for grp in (Ps, Ns)]
                cors.append(sum(c) / 2)
            say(f"  {f:<8} {H.auc({i: -v[i] for i in sub}, Ps, Ns):.3f}  {dp:6.3f}   {cors[0]:.2f} / {cors[1]:.2f}"
                f"   ({len(Ps)} defective, {len(Ns)} clean)")
        preds, ws = zip(*(predict(D, rnew, rold, rep) for rep in range(5)))
        res[name] = {}
        for arm in preds[0]:
            b0 = cross.ba(D, preds[0][arm]); b5 = sum(cross.ba(D, p[arm]) for p in preds) / 5
            res[name][arm] = {"ba0": b0, "ba5": b5}
            say(f"  {arm:<13} {100 * b0:5.1f}%  (mean of 5: {100 * b5:.1f}%)")
        right = {arm: {i: preds[0][arm][i] == (D["Y"][i] == 1) for i in ids} for arm in preds[0]}
        for arm in ("PANEL3+DELTA", "PANEL3+OLD"):
            n10, n01, p = mcnemar(right[arm], right["PANEL3"], ids)
            res[name][arm].update({"n10": n10, "n01": n01, "p": p})
            s = sums.setdefault(arm, [0, 0]); s[0] += n10; s[1] += n01
            say(f"  {arm} vs PANEL3 (rep 0): {n10} vs {n01}, exact McNemar p = {p:.3f}")
        w_all = [w for rep in ws for w in rep]
        say(f"  PANEL3+OLD: weight on r_old over 50 fits: median {statistics.median(w_all):+.3f} "
            f"(range {min(w_all):+.3f} .. {max(w_all):+.3f}; weight on PANEL3's evidence not shown)")
    say("\n=== Summed over the three projects (rep 0)")
    for arm, (n10, n01) in sums.items():
        n = n10 + n01
        p = min(1.0, 2 * sum(math.comb(n, k) for k in range(min(n10, n01) + 1)) / 2 ** n) if n else 1.0
        gains = [100 * (res[nm][arm]["ba5"] - res[nm]["PANEL3"]["ba5"]) for nm in FILES]
        promoted = all(g > 0 for g in gains) and sum(gains) / 3 >= 1.5
        say(f"  {arm}: {n10} vs {n01}, p = {p:.3f}; 5-rep gains " + ", ".join(f"{g:+.1f}" for g in gains)
            + f" -> {'PROMOTED' if promoted else 'not promoted'} (README promotion rule)")
        res[f"sum {arm}"] = {"n10": n10, "n01": n01, "p": p, "gains5": gains, "promoted": promoted}
    (HERE / "score_regions.log").write_text("\n".join(out) + "\n", encoding="utf-8")
    (HERE / "score_regions.json").write_text(json.dumps(res, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
