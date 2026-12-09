"""Score the Haiku test (README.md "Primary analysis", "Secondary", "Price", "Controls") from stored answers only.

Folds, Platt fits and tau are ../big-test/score.py's, imported unchanged. Decisions are True for APPROVE.

    python score_haiku.py --controls    # controls 1-3 (frozen sets, reproduction, scorer check); no H answer needed
    python score_haiku.py               # the analysis; writes score_haiku.log and score_haiku.json"""
import hashlib
import json
import math
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP.parent)); sys.path.insert(0, str(EXP / "big-test"))
import score as S  # noqa: E402  (../big-test/score.py; its main is guarded)

NAMES = ("cataclysm", "blender", "krita")
PP = Path(r"C:\workdir\claudeVersuch\reports\2026-12-08_warf-price-precision\data.json")
PRICE_IN, PRICE_OUT = 0.10e-6, 0.50e-6
STORED = {"BOUNDARY": (2187, 882), "PANEL3": (2174, 850), "BOUNDARY plain": (1748, 588)}   # README control 2
out = []


def say(s=""):
    out.append(s); print(s, flush=True)


def frozen_ok(name):
    folder, ok = EXP / f"big-{name}", True
    for line in (folder / "FROZEN.sha256").read_text(encoding="utf-8").splitlines():
        if line.strip():
            digest, fname = line.split(None, 1)
            ok &= hashlib.sha256((folder / fname.lstrip("*")).read_bytes()).hexdigest() == digest
    return ok


def stored_arms():
    """Per project: score.py's data, and the decisions of B, PANEL3 and BOUNDARY plain (repetition 0)."""
    res = {}
    for name in NAMES:
        D = S.load_big(name)
        b = {}
        for k, test in enumerate(D["folds"][0]):
            train = [i for f in D["folds"][0][:k] + D["folds"][0][k + 1:] for i in f]
            fit = S.fit_platt([D["R"]["BOUNDARY"][i] for i in train], [D["Y"][i] for i in train])
            for i in test:
                b[i] = fit.evidence(D["R"]["BOUNDARY"][i]) >= D["tau"][i]
        p = {}
        for l in (EXP / f"big-{name}" / "sessions.jsonl").open(encoding="utf-8"):
            r = json.loads(l)
            for v in r["votes"]:
                if v["agent"] == "BOUNDARY":
                    p[r["artifact"]] = v["p_reject"]
        res[name] = {"D": D, "B": b, "PANEL3": S.predict(D, 0)["PANEL3"],
                     "BOUNDARY plain": {i: not p[i] > 0.5 for i in D["ids"]}}
    return res


def counts(arms, arm, ids=None):
    """Pooled caught (defects rejected) and false alarms (clean changes rejected), and the class sizes."""
    caught = fa = nd = nc = 0
    for name, a in arms.items():
        D = a["D"]
        for i in (ids[name] if ids else D["ids"]):
            if D["Y"][i] == -1:
                nd += 1; caught += not a[arm][i]
            else:
                nc += 1; fa += not a[arm][i]
    return caught, fa, nd, nc


def metrics(c):
    caught, fa, nd, nc = c
    return {"caught": caught, "false_alarms": fa, "defects": nd, "clean": nc,
            "precision": caught / (caught + fa), "recall": caught / nd, "ba": (caught / nd + (nc - fa) / nc) / 2}


def mcnemar_pooled(arms, new, ref, ids=None):
    a = b = 0
    per = {}
    for name, x in arms.items():
        D = x["D"]
        pa = pb = 0
        for i in (ids[name] if ids else D["ids"]):
            right_n, right_r = x[new][i] == (D["Y"][i] == 1), x[ref][i] == (D["Y"][i] == 1)
            pa += right_n and not right_r; pb += right_r and not right_n
        per[name] = (pa, pb, S.mcnemar(pa, pb))
        a += pa; b += pb
    return a, b, S.mcnemar(a, b), per


def verdict(a, b, p, better="HAIKU BETTER", worse="HAIKU WORSE"):
    return better if a > b and p < 0.05 else worse if b > a and p < 0.05 else "no difference shown"


def controls():
    ok = True
    for name in NAMES:
        f = frozen_ok(name)
        ok &= f
        say(f"control 1, {name}: FROZEN.sha256 {'passes' if f else 'FAILS'}")
    arms = stored_arms()
    pp = {r["name"]: r for r in json.loads(PP.read_text(encoding="utf-8"))["rows"]}
    ref = json.loads((EXP / "big-test" / "score.json").read_text(encoding="utf-8"))
    for arm, key in (("B", "BOUNDARY"), ("PANEL3", "PANEL3"), ("BOUNDARY plain", "BOUNDARY plain")):
        c = counts(arms, arm)
        same = (c[0], c[1]) == STORED[key] == (pp[key]["caught"], pp[key]["false_alarms"])
        ok &= same
        say(f"control 2, {arm}: caught {c[0]}, false alarms {c[1]} (README {STORED[key]}, data.json "
            f"{(pp[key]['caught'], pp[key]['false_alarms'])}) -> {'OK' if same else 'FAILED'}")
    for name in NAMES:
        D = arms[name]["D"]
        same = S.ba(D, arms[name]["PANEL3"]) == ref[name]["PANEL3"]["ba0"]
        ok &= same
        say(f"control 2, {name}: PANEL3 balanced accuracy equals score.json: {same}")
    for name in NAMES:                                   # control 3: identity
        arms[name]["H"] = dict(arms[name]["B"])
    a, b, p, _ = mcnemar_pooled(arms, "H", "B")
    v = verdict(a, b, p)
    ok &= (a, b) == (0, 0) and v == "no difference shown"
    say(f"control 3, identity (H := B): {a} vs {b}, {v!r} -> {'OK' if (a, b) == (0, 0) else 'FAILED'}")
    rng, want = random.Random(20261209), [0, 0]
    for name in NAMES:                                   # control 3: planted gain
        D, bdec = arms[name]["D"], arms[name]["B"]
        wrong = [i for i in D["ids"] if bdec[i] != (D["Y"][i] == 1)]
        right = [i for i in D["ids"] if bdec[i] == (D["Y"][i] == 1)]
        h = dict(bdec)
        for i in rng.sample(wrong, len(D["ids"]) * 3 // 100):
            h[i] = D["Y"][i] == 1; want[0] += 1
        for i in rng.sample(right, len(D["ids"]) // 100):
            h[i] = D["Y"][i] != 1; want[1] += 1
        arms[name]["H"] = h
    a, b, p, _ = mcnemar_pooled(arms, "H", "B")
    v = verdict(a, b, p)
    good = (a, b) == tuple(want) and v == "HAIKU BETTER"
    ok &= good
    say(f"control 3, planted gain: {a} vs {b} (computed here {want[0]} vs {want[1]}), p = {p:.2e}, {v!r} -> "
        f"{'OK' if good else 'FAILED'}")
    say("CONTROLS " + ("PASS" if ok else "FAIL"))
    return ok


def analysis():
    arms = stored_arms()
    base = json.loads((HERE / "probes.json").read_text(encoding="utf-8"))["baseline"]["total_input"]
    rows = {}
    for l in (HERE / "haiku_answers.jsonl").open(encoding="utf-8"):
        r = json.loads(l)
        rows[r["id"]] = r
    all_ids = {n: arms[n]["D"]["ids"] for n in NAMES}
    missing = sum(1 for n in NAMES for i in all_ids[n] if i not in rows)
    say(f"H answers: {len(rows)} of 6,000; without an answer {missing}")
    if missing > 60:
        raise SystemExit("more than 1% of the changes have no H answer: nothing is scored (README 'Stop rules')")
    bad = sorted({m for r in rows.values() for m in r["models"]} - {"claude-haiku-5-5"})
    if bad:
        raise SystemExit(f"answers from {bad}: nothing is scored")
    ids = {n: [i for i in all_ids[n] if i in rows] for n in NAMES}
    for n in NAMES:
        arms[n]["H"] = {i: rows[i]["vote"] == "APPROVE" for i in ids[n]}
    pp = {r["name"]: r for r in json.loads(PP.read_text(encoding="utf-8"))["rows"]}
    own = [(r["total_input"] - base) * PRICE_IN + ((r["usage"] or {}).get("output_tokens") or 0) * PRICE_OUT
           for r in rows.values()]
    price = {"H": sum(own) / len(own), "B": pp["BOUNDARY"]["price"], "PANEL3": pp["PANEL3"]["price"],
             "BOUNDARY plain": pp["BOUNDARY plain"]["price"]}
    res = {"n_answered": len(rows), "missing": missing, "arms": {}}
    say(f"\n{'arm':<16}{'BA':>8}{'precision':>11}{'recall':>8}{'caught':>8}{'false al.':>11}{'price/change':>14}")
    for arm in ("H", "B", "PANEL3", "BOUNDARY plain"):
        m = metrics(counts(arms, arm, ids))
        m["price"] = price[arm]
        res["arms"][arm] = m
        say(f"{arm:<16}{100 * m['ba']:>7.1f}%{m['precision']:>11.3f}{m['recall']:>8.3f}{m['caught']:>8}"
            f"{m['false_alarms']:>11}{'$' + format(m['price'], '.6f'):>14}")
    a, b, p, per = mcnemar_pooled(arms, "H", "B", ids)
    v = verdict(a, b, p)
    say(f"\nPRIMARY, H against B (pooled, {sum(len(x) for x in ids.values())} changes): H right alone {a}, B right "
        f"alone {b}, exact McNemar p = {p:.4g} -> {v}")
    res["primary"] = {"h_only": a, "b_only": b, "p": p, "verdict": v,
                      "per_project": {n: {"h_only": x[0], "b_only": x[1], "p": x[2]} for n, x in per.items()}}
    a2, b2, p2, per2 = mcnemar_pooled(arms, "H", "PANEL3", ids)
    v2 = verdict(a2, b2, p2)
    say(f"Secondary, H against PANEL3: H right alone {a2}, PANEL3 right alone {b2}, p = {p2:.4g} -> {v2}")
    res["secondary_panel3"] = {"h_only": a2, "p3_only": b2, "p": p2, "verdict": v2,
                               "per_project": {n: {"h_only": x[0], "p3_only": x[1], "p": x[2]} for n, x in per2.items()}}
    for n in NAMES:
        say(f"  {n}: H vs B {per[n][0]} vs {per[n][1]} (p {per[n][2]:.3f}); H vs PANEL3 {per2[n][0]} vs {per2[n][1]} "
            f"(p {per2[n][2]:.3f})")
    same = sum(1 for n in NAMES for i in ids[n] if arms[n]["H"][i] == arms[n]["B"][i])
    tot = sum(len(x) for x in ids.values())
    retried = sum(1 for r in rows.values() if r["attempts"] > 1)
    say(f"H and B decide alike on {same} of {tot} ({100 * same / tot:.1f}%); H replies needing a second ask {retried}")
    cli = [r["cost_usd"] or 0 for r in rows.values()]
    out_t = [((r["usage"] or {}).get("output_tokens") or 0) for r in rows.values()]
    think = [(((r["usage"] or {}).get("output_tokens_details") or {}).get("thinking_tokens") or 0) for r in rows.values()]
    in_t = [r["total_input"] - base for r in rows.values()]
    mean = lambda v: sum(v) / len(v)  # noqa: E731
    res["price_h"] = {"review_list_price": price["H"], "own_input_tokens": mean(in_t), "output_tokens": mean(out_t),
                      "thinking_tokens": mean(think), "cli_fixed_input_tokens": base,
                      "cli_fixed_list_price": base * PRICE_IN, "cli_reported_cost": mean(cli),
                      "total_review_list_6000": sum(own), "total_cli_reported": sum(cli)}
    say(f"H price: review's own tokens at list price ${price['H']:.6f} per change (input {mean(in_t):.0f}, output "
        f"{mean(out_t):.0f} of which thinking {mean(think):.0f}); the binary adds {base} input tokens "
        f"(${base * PRICE_IN:.6f} per call at list price); the binary's reported cost ${mean(cli):.6f} per change "
        f"(with its cache writes); totals: review ${sum(own):.2f}, binary-reported ${sum(cli):.2f}")
    return res


if __name__ == "__main__":
    if sys.argv[1:] == ["--controls"]:
        ok = controls()
        (HERE / "controls.log").write_text("\n".join(out) + "\n", encoding="utf-8")
        sys.exit(0 if ok else 1)
    res = analysis()
    (HERE / "score_haiku.log").write_text("\n".join(out) + "\n", encoding="utf-8")
    (HERE / "score_haiku.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
