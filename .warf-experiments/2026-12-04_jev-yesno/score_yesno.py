"""Score the yes/no test (README.md "Primary analysis", "Secondary", "Controls") from stored answers only; no Jev call.

Folds, Platt fits, clipping, tau and the McNemar test are ../big-test/score.py's, imported unchanged.

    python score_yesno.py --controls    # reproduction, identity, planted gain; stored answers only
    python score_yesno.py               # the analysis; writes score_yesno.log and score_yesno.json"""
import json
import random
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP.parent)); sys.path.insert(0, str(EXP / "big-test"))
import score as S  # noqa: E402  (../big-test/score.py; its main is guarded)

NAMES = ("cataclysm", "blender", "krita")          # ../big-test/score.log's order
ARMS = ("PANEL3", "PANEL3-YN", "BOUNDARY", "BOUNDARY-YN")
out = []


def say(s=""):
    out.append(s); print(s, flush=True)


def predict(D, rep, ryn):
    """Decisions (True = approve) of the four arms; per training set one Platt fit per seat, as score.predict."""
    pred = {a: {} for a in ARMS}
    for k, test in enumerate(D["folds"][rep]):
        train = [i for f in D["folds"][rep][:k] + D["folds"][rep][k + 1:] for i in f]
        ys = [D["Y"][i] for i in train]
        fits = {s: S.fit_platt([D["R"][s][i] for i in train], ys) for s in S.P3}
        fyn = S.fit_platt([ryn[i] for i in train], ys)
        for i in test:
            e = [fits[s].evidence(D["R"][s][i]) for s in S.P3]
            eyn = fyn.evidence(ryn[i])
            tau = D["tau"][i]
            pred["PANEL3"][i] = sum(e) >= tau
            pred["PANEL3-YN"][i] = sum([eyn, e[1], e[2]]) >= tau
            pred["BOUNDARY"][i] = e[0] >= tau
            pred["BOUNDARY-YN"][i] = eyn >= tau
    return pred


def stored(name):
    """The project's stored answers, as score.load_big reads them, and its items."""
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
    return items, seat_p, old_p, rev_p


def yesno(name):
    path = HERE / f"yesno_{name}.jsonl"
    rows = [json.loads(l) for l in path.open(encoding="utf-8")] if path.exists() else []
    return {r["id"]: r for r in rows}


def controls():
    ok = True
    ref = json.loads((EXP / "big-test" / "score.json").read_text(encoding="utf-8"))
    sums = {"identity": [0, 0], "planted": [0, 0]}
    for name in NAMES:
        D = S.load_big(name)
        same = all(predict(D, rep, D["R"]["BOUNDARY"])["PANEL3"] == S.predict(D, rep)["PANEL3"] for rep in range(5))
        b0 = S.ba(D, predict(D, 0, D["R"]["BOUNDARY"])["PANEL3"])
        rep_ok = same and b0 == ref[name]["PANEL3"]["ba0"]
        ok &= rep_ok
        say(f"{name}: reproduction {'OK' if rep_ok else 'FAILED'} (decisions equal on 5 repetitions: {same}; "
            f"balanced accuracy {100 * b0:.1f}%, stored {100 * ref[name]['PANEL3']['ba0']:.1f}%)")
        p_id = predict(D, 0, D["R"]["BOUNDARY"])
        a, b = S.discordant(D, p_id["PANEL3-YN"], p_id["PANEL3"])
        sums["identity"][0] += a; sums["identity"][1] += b
        rng = random.Random(20261204)
        pick = set(rng.sample(D["ids"], len(D["ids"]) // 4))
        planted = {i: D["R"]["BOUNDARY"][i] + (2.0 * D["Y"][i] if i in pick else 0.0) for i in D["ids"]}
        p_pl = predict(D, 0, planted)
        a, b = S.discordant(D, p_pl["PANEL3-YN"], p_pl["PANEL3"])
        sums["planted"][0] += a; sums["planted"][1] += b
        say(f"  planted gain on this project: {a} vs {b}, p = {S.mcnemar(a, b):.4f}")
    a, b = sums["identity"]
    ok &= (a, b) == (0, 0)
    say(f"identity: {a} vs {b} summed -> {'OK' if (a, b) == (0, 0) else 'FAILED'}")
    a, b = sums["planted"]
    p = S.mcnemar(a, b)
    ok &= a > b and p < 0.05
    say(f"planted gain: {a} vs {b} summed, p = {p:.2e} -> {'OK' if a > b and p < 0.05 else 'FAILED'}")
    say("CONTROLS " + ("PASS" if ok else "FAIL"))
    return ok


def corr(x, y):
    mx, my = statistics.fmean(x), statistics.fmean(y)
    sxy = sum((a - mx) * (b - my) for a, b in zip(x, y))
    return sxy / (sum((a - mx) ** 2 for a in x) * sum((b - my) ** 2 for b in y)) ** 0.5


def analysis():
    res, sums = {}, {"PANEL3-YN": [0, 0], "BOUNDARY-YN": [0, 0]}
    missing_total = 0
    for name in NAMES:
        items, seat_p, old_p, rev_p = stored(name)
        yn = yesno(name)
        missing = [it["id"] for it in items if it["id"] not in yn]
        missing_total += len(missing)
        if len(missing) > 0.01 * len(items):
            raise SystemExit(f"{name}: {len(missing)} of {len(items)} changes have no yes/no answer (> 1%): "
                             "nothing is scored (README.md 'Stop rules')")
        bad = sorted({r["model"] for r in yn.values()} - {"typesafe/jev-1.13-20260917"})
        if bad:
            raise SystemExit(f"{name}: answers from {bad}: nothing is scored")
        kept = [it for it in items if it["id"] in yn]
        D = S.build(kept, seat_p, old_p, rev_p)
        ryn = {i: S.r_of(yn[i]["p_reject"]) for i in D["ids"]}
        preds = [predict(D, rep, ryn) for rep in range(5)]
        P = [i for i in D["ids"] if D["Y"][i] == -1]; N = [i for i in D["ids"] if D["Y"][i] == 1]
        say(f"\n=== {name}: {len(P)} defective, {len(N)} clean" + (f" ({len(missing)} without an answer, left out)"
                                                                     if missing else ""))
        r = res[name] = {"missing": len(missing)}
        for arm in ARMS:
            b = [S.ba(D, p[arm]) for p in preds]
            r[arm] = {"ba0": b[0], "ba5": sum(b) / 5}
            say(f"  {arm:<12} {100 * b[0]:5.1f}%  (mean of 5: {100 * sum(b) / 5:.1f}%)")
        for new, ref in (("PANEL3-YN", "PANEL3"), ("BOUNDARY-YN", "BOUNDARY")):
            a, b = S.discordant(D, preds[0][new], preds[0][ref])
            r[new].update({"n10": a, "n01": b, "p": S.mcnemar(a, b)})
            sums[new][0] += a; sums[new][1] += b
            say(f"  {new} vs {ref} (rep 0): {a} vs {b}, exact McNemar p = {S.mcnemar(a, b):.4f}")
        rb = D["R"]["BOUNDARY"]
        au = {"BOUNDARY": S.auc({i: -rb[i] for i in D["ids"]}, P, N),
              "BOUNDARY-YN": S.auc({i: -ryn[i] for i in D["ids"]}, P, N),
              "BOUNDARY-YN unrounded (exploratory)": S.auc({i: yn[i]["noul"] for i in D["ids"]}, P, N)}
        r["auc"] = au
        say("  secondary, AUC: " + "; ".join(f"{k} {v:.3f}" for k, v in au.items()))
        cc = {c: corr([rb[i] for i in ids], [ryn[i] for i in ids]) for c, ids in (("defective", P), ("clean", N))}
        r["within_class_r"] = cc
        say(f"  secondary, within-class correlation of the two readings' log-odds: defective {cc['defective']:.3f}, "
            f"clean {cc['clean']:.3f}")
        raw = {"BOUNDARY": {i: seat_p[(i, "BOUNDARY")] > 0.5 for i in D["ids"]},
               "BOUNDARY-YN": {i: yn[i]["p_reject"] > 0.5 for i in D["ids"]}}
        u = {k: S.ba(D, {i: not v[i] for i in D["ids"]}) for k, v in raw.items()}
        r["uncalibrated_ba"] = u
        say(f"  secondary, without calibration (reject at p(REJECT) > 0.5): BOUNDARY {100 * u['BOUNDARY']:.1f}%, "
            f"BOUNDARY-YN {100 * u['BOUNDARY-YN']:.1f}%")
        ends = {"BOUNDARY": sum(1 for i in D["ids"] if not 0.01 < seat_p[(i, "BOUNDARY")] < 0.99) / len(D["ids"]),
                "BOUNDARY-YN": sum(1 for i in D["ids"] if not 0.01 < yn[i]["p_reject"] < 0.99) / len(D["ids"])}
        r["share_at_clip"] = ends
        say(f"  descriptive, share of answers at or beyond the clip (p <= 0.01 or >= 0.99): BOUNDARY "
            f"{100 * ends['BOUNDARY']:.1f}%, BOUNDARY-YN {100 * ends['BOUNDARY-YN']:.1f}%")
    a, b = sums["PANEL3-YN"]
    p = S.mcnemar(a, b)
    verdict = ("YES/NO WINS" if a > b and p < 0.05 else "not shown" if a > b else
               "shown worse" if b > a and p < 0.05 else "no case")
    say(f"\nPRIMARY, summed over the projects (rep 0): PANEL3-YN right only {a}, PANEL3 only {b}, exact McNemar "
        f"p = {p:.4f}  -> {verdict}")
    a2, b2 = sums["BOUNDARY-YN"]
    say(f"Secondary, BOUNDARY-YN vs BOUNDARY summed (rep 0): {a2} vs {b2}, p = {S.mcnemar(a2, b2):.4f}")
    res["primary"] = {"n10": a, "n01": b, "p": p, "verdict": verdict}
    res["secondary_single_seat"] = {"n10": a2, "n01": b2, "p": S.mcnemar(a2, b2)}
    res["missing_total"] = missing_total
    return res


if __name__ == "__main__":
    if sys.argv[1:] == ["--controls"]:
        sys.exit(0 if controls() else 1)
    res = analysis()
    (HERE / "score_yesno.log").write_text("\n".join(out) + "\n", encoding="utf-8")
    (HERE / "score_yesno.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
