"""Step 1 (README.md): defects and clean changes matched on the file's earlier history; balance and the feasibility rule.

    python match.py      # writes matched_{rdb,ddb,pp}.json and match.log"""
import json
import math
import random
import statistics
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import history as Hs  # noqa: E402
H = Hs.H
from warf.calibration import fit_logistic  # noqa: E402

out = []


def say(s=""):
    out.append(s); print(s, flush=True)


def main():
    feasible = True
    for name, D in H.PROJ.items():
        short = Hs.SHORT[name]
        hist = {json.loads(l)["id"]: json.loads(l) for l in (HERE / f"history_{short}.jsonl").open(encoding="utf-8")}
        ids = D["ids"]
        X = {i: Hs.x_of(hist[i]) for i in ids}
        cols = list(zip(*X.values()))
        mu = [statistics.fmean(c) for c in cols]
        sd = [max(1e-9, statistics.pstdev(c)) for c in cols]
        z = lambda x: [1.0] + [(v - m) / s for v, m, s in zip(x, mu, sd)]  # noqa: E731
        w = fit_logistic([z(X[i]) for i in ids], [D["Y"][i] for i in ids], 1.0)
        lin = {i: sum(a * b for a, b in zip(w, z(X[i]))) for i in ids}        # logit of P(clean | history)
        caliper = 0.2 * statistics.pstdev(lin.values())
        P = [i for i in ids if D["Y"][i] == -1]; N = [i for i in ids if D["Y"][i] == 1]
        order = sorted(P); random.Random(20261118).shuffle(order)
        free, pairs = set(N), []
        for d in order:
            best = min(free, key=lambda c: (abs(lin[c] - lin[d]), c), default=None)
            if best is not None and abs(lin[best] - lin[d]) <= caliper:
                pairs.append((d, best)); free.discard(best)
        mP = [d for d, _ in pairs]; mN = [c for _, c in pairs]
        (HERE / f"matched_{short}.json").write_text(json.dumps({"pairs": pairs, "caliper": caliper,
                                                                "weights": w}, indent=1), encoding="utf-8")
        say(f"\n=== {name}: {len(pairs)} matched pairs of {len(P)} defects (caliper {caliper:.3f} on the logit)")
        say(f"  AUC of the history propensity: all changes {H.auc({i: -lin[i] for i in ids}, P, N):.3f}, "
            f"matched {H.auc({i: -lin[i] for i in mP + mN}, mP, mN):.3f}")
        for f in Hs.FEATURES:
            say(f"  {f:<16} AUC all {H.auc({i: hist[i][f] for i in ids}, P, N):.3f}  matched "
                f"{H.auc({i: hist[i][f] for i in mP + mN}, mP, mN):.3f}")
        ft = lambda grp: Counter(H.ftype(D["items"][i]["file"]) for i in grp)  # noqa: E731
        say(f"  file types, matched defects {dict(ft(mP))}, matched clean {dict(ft(mN))}")
        feasible &= len(pairs) >= 150
    say(f"\nFeasibility rule (README): at least 150 matched pairs in every project -> "
        f"{'step 2 runs' if feasible else 'NOT MET, the folder ends after step 1'}")
    (HERE / "match.log").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
