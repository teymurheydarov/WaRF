"""Score the large test (README.md "Primary analysis", "Secondary"), from stored answers only; no Jev call.

Per project: PANEL3 = WaRF's Platt fit per seat and logodds rule over BOUNDARY, LOCATE, CHECKLIST (each its own group,
threshold tau of the change's domain); MULTI = logistic regression on [PANEL3's pooled evidence, r_old, r_rev] fitted
on the nine training folds (fit_logistic, prior sd 1; a new file's r_old the training folds' mean), decided at tau;
PANEL3+REV without r_old. Stratified 10-fold, seed 300 + repetition, folds as ../pooled-dev/cross-project/cross.py.

    python score.py <name1> <name2> <name3>      # writes score.log and score.json here
    python score.py --dry-run                    # the same code on RocksDB, DuckDB, PPSSPP's stored answers; must
                                                 # reproduce ../jev-forms/score_multi.log"""
import json
import math
import random
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP.parent)); sys.path.insert(0, str(HERE))
from warf.calibration import approve_logodds, fit_logistic, fit_platt, _logit  # noqa: E402
from warf.engine import logodds_tau  # noqa: E402
from common import TYPES, cell, ftype  # noqa: E402

P3 = ("BOUNDARY", "LOCATE", "CHECKLIST")
out = []


def say(s=""):
    out.append(s); print(s, flush=True)


def r_of(p):
    return approve_logodds(min(0.99, max(0.01, p)))


def build(items, seat_p, old_p, rev_p):
    """The project's data: ids in file order, labels, seat log-odds, the two readings, tau and the 5 fold sets."""
    ids = [it["id"] for it in items]
    Y = {it["id"]: (1 if it["kind"] == "clean" else -1) for it in items}
    missing = [(i, s) for i in ids for s in P3 if (i, s) not in seat_p] + [i for i in ids if i not in rev_p]
    if missing:
        raise SystemExit(f"{len(missing)} answers missing, e.g. {missing[:3]}")
    R = {s: {i: r_of(seat_p[(i, s)]) for i in ids} for s in P3}
    folds = []
    for rep in range(5):
        rng = random.Random(300 + rep)
        P = [i for i in ids if Y[i] == -1]; N = [i for i in ids if Y[i] == 1]; rng.shuffle(P); rng.shuffle(N)
        folds.append([P[k::10] + N[k::10] for k in range(10)])
    return {"ids": ids, "Y": Y, "R": R, "old": {i: r_of(p) for i, p in old_p.items() if i in Y},
            "rev": {i: r_of(rev_p[i]) for i in ids}, "tau": {it["id"]: logodds_tau(it["domain"]) for it in items},
            "items": {it["id"]: it for it in items}, "folds": folds}


def predict(D, rep):
    pred = {"PANEL3": {}, "PANEL3+REV": {}, "MULTI": {}}
    for k, test in enumerate(D["folds"][rep]):
        train = [i for f in D["folds"][rep][:k] + D["folds"][rep][k + 1:] for i in f]
        mean_old = statistics.fmean(D["old"][i] for i in train if i in D["old"])
        ro = lambda i: D["old"].get(i, mean_old)  # noqa: E731
        fits = {s: fit_platt([D["R"][s][i] for i in train], [D["Y"][i] for i in train]) for s in P3}
        lam = lambda i: sum(fits[s].evidence(D["R"][s][i]) for s in P3)  # noqa: E731
        ys = [D["Y"][i] for i in train]
        bias0 = _logit((sum(1 for y in ys if y == 1) + 1) / (len(ys) + 2))
        w2 = fit_logistic([[1.0, lam(i), D["rev"][i]] for i in train], ys, 1.0)
        w3 = fit_logistic([[1.0, lam(i), ro(i), D["rev"][i]] for i in train], ys, 1.0)
        for i in test:
            l = lam(i)
            pred["PANEL3"][i] = l >= D["tau"][i]
            pred["PANEL3+REV"][i] = w2[0] - bias0 + w2[1] * l + w2[2] * D["rev"][i] >= D["tau"][i]
            pred["MULTI"][i] = w3[0] - bias0 + w3[1] * l + w3[2] * ro(i) + w3[3] * D["rev"][i] >= D["tau"][i]
    return pred


def ba(D, pred, ids=None):
    ids = ids or D["ids"]
    P = [i for i in ids if D["Y"][i] == -1]; N = [i for i in ids if D["Y"][i] == 1]
    return (sum(not pred[i] for i in P) / len(P) + sum(pred[i] for i in N) / len(N)) / 2


def mcnemar(a, b):
    n = a + b
    return min(1.0, 2 * sum(math.comb(n, k) for k in range(min(a, b) + 1)) / 2 ** n) if n else 1.0


def discordant(D, p_new, p_ref, ids=None):
    ids = ids or D["ids"]
    ok = lambda p, i: p[i] == (D["Y"][i] == 1)  # noqa: E731
    return (sum(1 for i in ids if ok(p_new, i) and not ok(p_ref, i)),
            sum(1 for i in ids if ok(p_ref, i) and not ok(p_new, i)))


def auc(score, P, N):
    vals = sorted([(score[i], 1) for i in P] + [(score[i], 0) for i in N])
    rank_sum, k = 0.0, 0
    while k < len(vals):
        j = k
        while j < len(vals) and vals[j][0] == vals[k][0]:
            j += 1
        rank_sum += (k + 1 + j) / 2 * sum(v[1] for v in vals[k:j])
        k = j
    return (rank_sum - len(P) * (len(P) + 1) / 2) / (len(P) * len(N))


def report(projects):
    res, sums = {}, {"MULTI": [0, 0], "PANEL3+REV": [0, 0]}
    for name, D in projects.items():
        preds = [predict(D, rep) for rep in range(5)]
        P = [i for i in D["ids"] if D["Y"][i] == -1]; N = [i for i in D["ids"] if D["Y"][i] == 1]
        say(f"\n=== {name}: {len(P)} defective, {len(N)} clean")
        r = res[name] = {}
        for arm in ("PANEL3", "PANEL3+REV", "MULTI"):
            b = [ba(D, p[arm]) for p in preds]
            r[arm] = {"ba0": b[0], "ba5": sum(b) / 5}
            say(f"  {arm:<11} {100 * b[0]:5.1f}%  (mean of 5: {100 * sum(b) / 5:.1f}%)")
        for arm in ("PANEL3+REV", "MULTI"):
            n10, n01 = discordant(D, preds[0][arm], preds[0]["PANEL3"])
            r[arm].update({"n10": n10, "n01": n01, "p": mcnemar(n10, n01)})
            sums[arm][0] += n10; sums[arm][1] += n01
            say(f"  {arm} vs PANEL3 (rep 0): {n10} vs {n01}, exact McNemar p = {mcnemar(n10, n01):.4f}")
        if all("match" in D["items"][i] or D["Y"][i] == -1 for i in D["ids"]):
            own = []
            for i in D["ids"]:
                it = D["items"][i]
                if it["kind"] == "clean" and it.get("match") == "own cell":
                    d = next(j for j in D["ids"] if D["items"][j]["base"] == it["matched_to"] and D["Y"][j] == -1)
                    own += [d, i]
            if own:
                a, b2 = discordant(D, preds[0]["MULTI"], preds[0]["PANEL3"], own)
                say(f"  secondary, the {len(own) // 2} pairs matched in their own cell: PANEL3 "
                    f"{100 * ba(D, preds[0]['PANEL3'], own):.1f}%, MULTI {100 * ba(D, preds[0]['MULTI'], own):.1f}%; "
                    f"{a} vs {b2}, p = {mcnemar(a, b2):.3f}")
        row = []
        for t in TYPES:
            sub = [i for i in D["ids"] if ftype(D["items"][i]["file"]) == t]
            if sum(1 for i in sub if D["Y"][i] == -1) >= 15 and sum(1 for i in sub if D["Y"][i] == 1) >= 15:
                a, b2 = discordant(D, preds[0]["MULTI"], preds[0]["PANEL3"], sub)
                row.append(f"{t} {a} vs {b2}")
        say("  secondary, within file types (MULTI vs PANEL3): " + "; ".join(row))
        views = {s: {i: -D["R"][s][i] for i in D["ids"]} for s in P3}
        views["r_rev"] = {i: -D["rev"][i] for i in D["ids"]}
        have_old = [i for i in D["ids"] if i in D["old"]]
        say("  secondary, AUC: " + "; ".join(f"{s} {auc(v, P, N):.3f}" for s, v in views.items())
            + f"; r_old {auc({i: -D['old'][i] for i in have_old}, [i for i in have_old if D['Y'][i] == -1], [i for i in have_old if D['Y'][i] == 1]):.3f}")
    a, b = sums["MULTI"]
    p = mcnemar(a, b)
    verdict = "MULTI WINS" if a > b and p < 0.05 else "not shown" if a > b else "no case"
    say(f"\nPRIMARY, summed over the projects (rep 0): MULTI right only {a}, PANEL3 only {b}, exact McNemar p = {p:.4f}"
        f"  -> {verdict}")
    a2, b2 = sums["PANEL3+REV"]
    say(f"Secondary, PANEL3+REV summed: {a2} vs {b2}, p = {mcnemar(a2, b2):.4f}")
    res["primary"] = {"n10": a, "n01": b, "p": p, "verdict": verdict}
    return res


def load_big(name):
    folder = EXP / f"big-{name}"
    items = [json.loads(l) for l in (folder / "items.jsonl").open(encoding="utf-8")]
    seat_p = {}
    for l in (folder / "sessions.jsonl").open(encoding="utf-8"):
        r = json.loads(l)
        for v in r["votes"]:
            seat_p[(r["artifact"], v["agent"])] = v["p_reject"]
    old_p, rev_p = {}, {}
    for l in (folder / "views.jsonl").open(encoding="utf-8"):
        r = json.loads(l)
        (old_p if r["view"] == "OLD" else rev_p)[r["id"]] = r["p_reject"]
    return build(items, seat_p, old_p, rev_p)


def load_stored():
    """Dry run: RocksDB, DuckDB, PPSSPP's stored answers, as ../jev-forms/score_multi.py reads them."""
    sys.path.insert(0, str(EXP / "jev-forms")); sys.path.insert(0, str(EXP / "jev-regions"))
    import score_multi as SM  # noqa: E402
    rev = {i: 1 / (1 + math.exp(r)) for i, r in SM.rev_answers().items()}
    projects = {}
    for name, proj in SM.R.FILES.items():
        D = SM.H.PROJ[name]
        items = [D["items"][i] for i in D["ids"]]
        seat_p = {(i, s): 1 / (1 + math.exp(D["R"][s][i])) for i in D["ids"] for s in P3}
        _, rold = SM.R.regions(proj)
        old = {i: 1 / (1 + math.exp(r)) for i, r in rold.items()}
        projects[name] = build(items, seat_p, old, rev)
    return projects


if __name__ == "__main__":
    if sys.argv[1:] == ["--dry-run"]:
        report(load_stored())
    else:
        res = report({n: load_big(n) for n in sys.argv[1:]})
        (HERE / "score.log").write_text("\n".join(out) + "\n", encoding="utf-8")
        (HERE / "score.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
