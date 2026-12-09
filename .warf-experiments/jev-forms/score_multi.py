"""Score H (README.md "H") against its promotion rule, from stored answers only.

    python score_multi.py      # writes score_multi.log and score_multi.json"""
import json
import math
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP / "jev-regions"))
import score_regions as R  # noqa: E402  (regions(), the projects, cross)
from warf.calibration import approve_logodds, fit_logistic, _logit  # noqa: E402
H, cross = R.H, R.cross
P3 = ("BOUNDARY", "LOCATE", "CHECKLIST")
out = []


def say(s=""):
    out.append(s); print(s, flush=True)


def mcnemar(a, b):
    n = a + b
    return min(1.0, 2 * sum(math.comb(n, k) for k in range(min(a, b) + 1)) / 2 ** n) if n else 1.0


def rev_answers():
    rev = {}
    for f, key in ((HERE / "probe.jsonl", "view"), (HERE / "rev_answers.jsonl", None)):
        for l in f.open(encoding="utf-8"):
            r = json.loads(l)
            if key is None or r[key] == "REV":
                rev[r["id"]] = approve_logodds(min(0.99, max(0.01, r["p_reject"])))
    return rev


def predict(D, rold, rrev, rep):
    pred = {"PANEL3": {}, "PANEL3+REV": {}, "MULTI": {}}
    w_multi = []
    for k, test in enumerate(D["folds"][rep]):
        train = [i for f in D["folds"][rep][:k] + D["folds"][rep][k + 1:] for i in f]
        mean_old = statistics.fmean(rold[i] for i in train if i in rold)
        ro = lambda i: rold.get(i, mean_old)  # noqa: E731
        fits = {s: cross.fit_platt([D["R"][s][i] for i in train], [D["Y"][i] for i in train]) for s in P3}
        lam = lambda i: sum(fits[s].evidence(D["R"][s][i]) for s in P3)  # noqa: E731
        ys = [D["Y"][i] for i in train]
        bias0 = _logit((sum(1 for y in ys if y == 1) + 1) / (len(ys) + 2))
        w2 = fit_logistic([[1.0, lam(i), rrev[i]] for i in train], ys, 1.0)
        w3 = fit_logistic([[1.0, lam(i), ro(i), rrev[i]] for i in train], ys, 1.0)
        w_multi.append(w3[1:])
        for i in test:
            l = lam(i)
            pred["PANEL3"][i] = l >= D["tau"][i]
            pred["PANEL3+REV"][i] = w2[0] - bias0 + w2[1] * l + w2[2] * rrev[i] >= D["tau"][i]
            pred["MULTI"][i] = w3[0] - bias0 + w3[1] * l + w3[2] * ro(i) + w3[3] * rrev[i] >= D["tau"][i]
    return pred, w_multi


def main():
    rev = rev_answers()
    res, sums = {}, {"PANEL3+REV": [0, 0], "MULTI": [0, 0]}
    for name, proj in R.FILES.items():
        D = H.PROJ[name]
        ids = D["ids"]
        missing = [i for i in ids if i not in rev]
        if missing:
            raise SystemExit(f"{name}: {len(missing)} REV answers missing")
        _, rold = R.regions(proj)
        preds, ws = zip(*(predict(D, rold, rev, rep) for rep in range(5)))
        say(f"\n=== {name}")
        res[name] = {}
        for arm in preds[0]:
            b = [cross.ba(D, p[arm]) for p in preds]
            res[name][arm] = {"ba0": b[0], "ba5": sum(b) / 5}
            say(f"  {arm:<11} {100 * b[0]:5.1f}%  (mean of 5: {100 * sum(b) / 5:.1f}%)")
        right = {arm: {i: preds[0][arm][i] == (D["Y"][i] == 1) for i in ids} for arm in preds[0]}
        for arm in ("PANEL3+REV", "MULTI"):
            n10 = sum(1 for i in ids if right[arm][i] and not right["PANEL3"][i])
            n01 = sum(1 for i in ids if right["PANEL3"][i] and not right[arm][i])
            res[name][arm].update({"n10": n10, "n01": n01, "p": mcnemar(n10, n01)})
            sums[arm][0] += n10; sums[arm][1] += n01
            say(f"  {arm} vs PANEL3 (rep 0): {n10} vs {n01}, exact McNemar p = {mcnemar(n10, n01):.3f}")
        w = [x for rep in ws for x in rep]
        say("  MULTI weights (median of 50 fits): PANEL3 evidence {:+.3f}, r_old {:+.3f}, r_rev {:+.3f}".format(
            *(statistics.median(v[j] for v in w) for j in range(3))))
    say("\n=== Summed over the three projects (rep 0)")
    for arm, (n10, n01) in sums.items():
        gains = [100 * (res[nm][arm]["ba5"] - res[nm]["PANEL3"]["ba5"]) for nm in R.FILES]
        promoted = arm == "MULTI" and all(g > 0 for g in gains) and sum(gains) / 3 >= 1.5
        say(f"  {arm}: {n10} vs {n01}, p = {mcnemar(n10, n01):.3f}; 5-rep gains " + ", ".join(f"{g:+.1f}" for g in gains)
            + (f" -> {'PROMOTED' if promoted else 'not promoted'} (README H)" if arm == "MULTI" else ""))
        res[f"sum {arm}"] = {"n10": n10, "n01": n01, "gains5": gains, **({"promoted": promoted} if arm == "MULTI" else {})}
    (HERE / "score_multi.log").write_text("\n".join(out) + "\n", encoding="utf-8")
    (HERE / "score_multi.json").write_text(json.dumps(res, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
