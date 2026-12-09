"""Score the history lever (README.md "Analysis"), from stored answers only.

PANEL3 = the stored answers of BOUNDARY, LOCATE, CHECKLIST (as ../pooled-dev/cross-project/cross.py loads them);
PANEL3-H = the same seats asked with the history block (sessions_hist_<set>.jsonl). Both under WaRF's Platt fit and
logodds rule (BOUNDARY, LOCATE and CHECKLIST each their own group, threshold tau of the change's domain).

    python score_history.py      # writes score_history.log and score_history.json"""
import json
import math
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import history as Hs  # noqa: E402
H = Hs.H
cross = H.cross
from warf.calibration import approve_logodds  # noqa: E402

P3 = ("BOUNDARY", "LOCATE", "CHECKLIST")
BINS = ((0, 0), (1, 2), (3, 5), (6, 12), (13, 10 ** 9))
out = []


def say(s=""):
    out.append(s); print(s, flush=True)


def mcnemar(a, b):
    n = a + b
    return min(1.0, 2 * sum(math.comb(n, k) for k in range(min(a, b) + 1)) / 2 ** n) if n else 1.0


def folds_of(ids, Y, rep):
    P = sorted(i for i in ids if Y[i] == -1); N = sorted(i for i in ids if Y[i] == 1)
    rng = random.Random(300 + rep); rng.shuffle(P); rng.shuffle(N)
    return [P[k::10] + N[k::10] for k in range(10)]


def predict(D, R, folds):
    """True = APPROVE, per change of the folds; Platt per seat on the other nine folds, logodds rule."""
    pred = {}
    for k, test in enumerate(folds):
        train = [i for f in folds[:k] + folds[k + 1:] for i in f]
        fits = {s: cross.fit_platt([R[s][i] for i in train], [D["Y"][i] for i in train]) for s in P3}
        for i in test:
            pred[i] = sum(fits[s].evidence(R[s][i]) for s in P3) >= D["tau"][i]
    return pred


def ba(D, pred, ids):
    P = [i for i in ids if D["Y"][i] == -1]; N = [i for i in ids if D["Y"][i] == 1]
    return (sum(not pred[i] for i in P) / len(P) + sum(pred[i] for i in N) / len(N)) / 2


def main():
    res, sums = {}, [0, 0]
    for name, D in H.PROJ.items():
        short = Hs.SHORT[name]
        ids = D["ids"]
        RH = {s: {} for s in P3}
        for l in (HERE / f"sessions_hist_{short}.jsonl").open(encoding="utf-8"):
            r = json.loads(l)
            for v in r["votes"]:
                if v["agent"] in RH:
                    RH[v["agent"]][r["artifact"]] = approve_logodds(min(0.99, max(0.01, v["p_reject"])))
        missing = [(i, s) for i in ids for s in P3 if i not in RH[s]]
        if missing:
            raise SystemExit(f"{name}: {len(missing)} answers with history missing, e.g. {missing[:2]}")
        R0 = {s: D["R"][s] for s in P3}
        pairs = json.loads((HERE / f"matched_{short}.json").read_text(encoding="utf-8"))["pairs"]
        mids = [d for d, _ in pairs] + [c for _, c in pairs]
        mP = [d for d, _ in pairs]; mN = [c for _, c in pairs]
        say(f"\n=== {name}: {len(pairs)} matched pairs")
        r = res[name] = {}
        for label, sub, fold_fn in (("matched (primary)", mids, lambda rep: folds_of(mids, D["Y"], rep)),
                                    ("all 800 (secondary)", ids, lambda rep: D["folds"][rep])):
            p0 = [predict(D, R0, fold_fn(rep)) for rep in range(5)]
            ph = [predict(D, RH, fold_fn(rep)) for rep in range(5)]
            b0 = [ba(D, p, sub) for p in p0]; bh = [ba(D, p, sub) for p in ph]
            n10 = sum(1 for i in sub if (ph[0][i] == (D["Y"][i] == 1)) and not (p0[0][i] == (D["Y"][i] == 1)))
            n01 = sum(1 for i in sub if (p0[0][i] == (D["Y"][i] == 1)) and not (ph[0][i] == (D["Y"][i] == 1)))
            say(f"  {label:<20} PANEL3 {100 * b0[0]:5.1f}% (mean of 5 {100 * sum(b0) / 5:.1f}%)   PANEL3-H "
                f"{100 * bh[0]:5.1f}% (mean of 5 {100 * sum(bh) / 5:.1f}%)   {n10} vs {n01}, p = {mcnemar(n10, n01):.3f}")
            key = "matched" if label.startswith("matched") else "all"
            r[key] = {"panel3_ba0": b0[0], "panel3_ba5": sum(b0) / 5, "hist_ba0": bh[0], "hist_ba5": sum(bh) / 5,
                      "n10": n10, "n01": n01, "p": mcnemar(n10, n01)}
            if key == "matched":
                sums[0] += n10; sums[1] += n01
            else:
                hist = {json.loads(l)["id"]: json.loads(l) for l in (HERE / f"history_{short}.jsonl").open(encoding="utf-8")}
                row = []
                for lo, hi in BINS:
                    b = [i for i in ids if lo <= hist[i]["n_365"] <= hi]
                    nP = sum(1 for i in b if D["Y"][i] == -1); nN = len(b) - nP
                    if nP >= 10 and nN >= 10:
                        row.append(f"{lo}-{hi if hi < 10 ** 9 else '+'} ({nP}/{nN}): {100 * ba(D, p0[0], b):.1f} -> "
                                   f"{100 * ba(D, ph[0], b):.1f}")
                say("  within bins of n_365 (all 800, rep 0, PANEL3 -> PANEL3-H): " + "; ".join(row))
        aucs = []
        for s in P3:
            aucs.append(f"{s} {H.auc({i: -R0[s][i] for i in mids}, mP, mN):.3f} -> "
                        f"{H.auc({i: -RH[s][i] for i in mids}, mP, mN):.3f}")
        say("  seat AUC on the matched changes, without -> with history: " + "; ".join(aucs))
    gains = [100 * (res[n]["matched"]["hist_ba5"] - res[n]["matched"]["panel3_ba5"]) for n in H.PROJ]
    promoted = all(g > 0 for g in gains) and sum(gains) / 3 >= 1.5
    say(f"\nPRIMARY, matched changes summed over the three projects (rep 0): PANEL3-H right only {sums[0]}, PANEL3 "
        f"only {sums[1]}, p = {mcnemar(*sums):.3f}; 5-rep gains " + ", ".join(f"{g:+.1f}" for g in gains)
        + f" -> {'PROMOTED' if promoted else 'not promoted'} (README promotion rule)")
    res["summed_matched"] = {"n10": sums[0], "n01": sums[1], "p": mcnemar(*sums), "gains5": gains, "promoted": promoted}
    (HERE / "score_history.log").write_text("\n".join(out) + "\n", encoding="utf-8")
    (HERE / "score_history.json").write_text(json.dumps(res, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
