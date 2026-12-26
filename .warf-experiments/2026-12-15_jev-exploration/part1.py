"""Part 1 of README.md: K (operating points, the only-sure mode) and L (the cascade). Stored answers only, no call.

The big test's 6,000 changes, repetition 0 of ../big-test/score.py's folds; every seat's Platt fit on the nine
training folds, as score.py fits it. H = ../2026-12-08_haiku-vs-jev/haiku_answers.jsonl.
Self-checks: WaRF's own decisions (t = 0) reproduce price_precision.py's counts; the cascade equals B alone when
nothing is sent and PANEL3 when everything is sent.

    python part1.py      # writes part1.log and part1.json
"""
import json
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP.parent)); sys.path.insert(0, str(EXP / "big-test"))
import score as S  # noqa: E402  (../big-test/score.py; main guarded)

NAMES = ("cataclysm", "blender", "krita")
SEATS = ("BOUNDARY", "LOCATE", "CHECKLIST")
JEV_IN = 0.042e-6
H_PRICE = 0.001267
out = []


def say(s=""):
    out.append(s); print(s, flush=True)


def load():
    """Per project: D (score.py), stored tokens per seat, H's decision, and the out-of-fold margins of rep 0."""
    haiku = {}
    for l in (EXP / "2026-12-08_haiku-vs-jev" / "haiku_answers.jsonl").open(encoding="utf-8"):
        r = json.loads(l)
        haiku[r["id"]] = r["vote"] == "REJECT"
    P = {}
    for name in NAMES:
        D = S.load_big(name)
        tok = {}
        for l in (EXP / f"big-{name}" / "sessions.jsonl").open(encoding="utf-8"):
            r = json.loads(l)
            for v in r["votes"]:
                tok[(r["artifact"], v["agent"])] = v["tokens_in"]
        folds = []                                   # (train ids, test ids, fits)
        for k, test in enumerate(D["folds"][0]):
            train = [i for f in D["folds"][0][:k] + D["folds"][0][k + 1:] for i in f]
            fits = {s: S.fit_platt([D["R"][s][i] for i in train], [D["Y"][i] for i in train]) for s in SEATS}
            folds.append((train, test, fits))
        P[name] = {"D": D, "tok": tok, "H": {i: haiku[i] for i in D["ids"]}, "folds": folds}
    return P


def margins(D, fits, ids, arm):
    if arm == "B":
        return {i: fits["BOUNDARY"].evidence(D["R"]["BOUNDARY"][i]) - D["tau"][i] for i in ids}
    return {i: sum(fits[s].evidence(D["R"][s][i]) for s in SEATS) - D["tau"][i] for i in ids}


def cut(values, q):
    """A threshold with exactly q of the values below it (midway between the q-th and (q+1)-th smallest)."""
    v = sorted(values)
    if q <= 0:
        return v[0] - 1.0
    if q >= len(v):
        return v[-1] + 1.0
    return (v[q - 1] + v[q]) / 2


def tally(pairs):
    """pairs: (flagged, defective) for every decided change -> pooled counts and metrics."""
    caught = sum(1 for f, d in pairs if f and d); fa = sum(1 for f, d in pairs if f and not d)
    n_def = sum(1 for _, d in pairs if d); n_clean = len(pairs) - n_def
    rec = caught / n_def if n_def else float("nan"); spec = (n_clean - fa) / n_clean if n_clean else float("nan")
    return {"decided": len(pairs), "flagged": caught + fa, "caught": caught, "false_alarms": fa,
            "precision": caught / (caught + fa) if caught + fa else float("nan"), "recall": rec,
            "ba": (rec + spec) / 2, "accuracy": (caught + n_clean - fa) / len(pairs) if pairs else float("nan")}


def row(label, m, extra=""):
    return (f"  {label:<34}{m['flagged']:>8}{m['precision']:>10.3f}{m['recall']:>8.3f}{100 * m['ba']:>8.1f}%"
            f"{extra}")


def part_k(P):
    res = {}
    say("K. Operating points (pooled over the 3 projects; flagged, precision, recall, BA)")
    say(f"  {'':<34}{'flagged':>8}{'precision':>10}{'recall':>8}{'BA':>9}")
    h = tally([(P[n]["H"][i], P[n]["D"]["Y"][i] == -1) for n in NAMES for i in P[n]["D"]["ids"]])
    say(row("H, one Haiku 5.5 review", h, f"   ${H_PRICE:.6f}"))
    res["H"] = h
    plain = tally([(P[n]["D"]["R"]["BOUNDARY"][i] < 0, P[n]["D"]["Y"][i] == -1) for n in NAMES for i in P[n]["D"]["ids"]])
    say(row("BOUNDARY plain (p > 0.5)", plain))
    res["BOUNDARY plain"] = plain
    price = {"B": sum(P[n]["tok"][(i, "BOUNDARY")] for n in NAMES for i in P[n]["D"]["ids"]) / 6000 * JEV_IN}
    price["PANEL3"] = sum(P[n]["tok"][(i, s)] for n in NAMES for i in P[n]["D"]["ids"] for s in SEATS) / 6000 * JEV_IN
    for arm in ("B", "PANEL3"):
        own, k1, k2 = [], [], []
        for n in NAMES:
            D = P[n]["D"]
            for train, test, fits in P[n]["folds"]:
                mtr, mte = margins(D, fits, train, arm), margins(D, fits, test, arm)
                t1 = cut(list(mtr.values()), sum(1 for i in train if P[n]["H"][i]))
                defects = [i for i in train if D["Y"][i] == -1]
                t2 = cut([mtr[i] for i in defects], round(0.610 * len(defects)))
                for i in test:
                    y = D["Y"][i] == -1
                    own.append((mte[i] < 0, y)); k1.append((mte[i] < t1, y)); k2.append((mte[i] < t2, y))
        o, a, b = tally(own), tally(k1), tally(k2)
        res[arm] = {"own": o, "K1_H_flag_count": a, "K2_H_recall": b, "price": price[arm]}
        say(row(f"{arm}, WaRF's own threshold", o, f"   ${price[arm]:.6f}"))
        say(row(f"{arm}, K1 at H's flag count", a))
        say(row(f"{arm}, K2 at H's recall 0.610", b))
    # self-check: WaRF's own decisions reproduce price_precision.py's data.json
    assert (res["B"]["own"]["caught"], res["B"]["own"]["false_alarms"]) == (2187, 882), res["B"]["own"]
    assert (res["PANEL3"]["own"]["caught"], res["PANEL3"]["own"]["false_alarms"]) == (2174, 850), res["PANEL3"]["own"]
    assert (plain["caught"], plain["false_alarms"]) == (1748, 588), plain
    say("  (self-check passed: B 2,187 / 882, PANEL3 2,174 / 850, BOUNDARY plain 1,748 / 588, as data.json)")
    # K3, only-sure mode
    say("\nK3. Only-sure mode: per project the top share of changes by |margin| decided, the rest undecided "
        "(pooled; decided, flagged, precision, accuracy on the decided)")
    say(f"  {'coverage':<10}" + "".join(f"{a:>34}" for a in ("B", "PANEL3", "BOUNDARY plain")))
    oof = {n: {"B": {}, "PANEL3": {}} for n in NAMES}
    for n in NAMES:
        D = P[n]["D"]
        for _, test, fits in P[n]["folds"]:
            for arm in ("B", "PANEL3"):
                oof[n][arm].update(margins(D, fits, test, arm))
        oof[n]["BOUNDARY plain"] = {i: D["R"]["BOUNDARY"][i] for i in D["ids"]}
    res["K3"] = {}
    for cov in (0.10, 0.20, 0.30, 0.50, 1.00):
        cells, res["K3"][cov] = [], {}
        for arm in ("B", "PANEL3", "BOUNDARY plain"):
            pairs = []
            for n in NAMES:
                D, m = P[n]["D"], oof[n][arm]
                rng = random.Random(20261215)
                order = sorted(D["ids"], key=lambda i: (-abs(m[i]), rng.random()))
                pairs += [(m[i] < 0, D["Y"][i] == -1) for i in order[:round(cov * len(order))]]
            t = tally(pairs)
            res["K3"][cov][arm] = t
            cells.append(f"{t['decided']:>8}{t['flagged']:>7}{t['precision']:>9.3f}{t['accuracy']:>9.3f}")
        say(f"  {f'{100 * cov:.0f}%':<10}" + "".join(f"{c:>34}" for c in cells))
    return res


def part_l(P):
    say("\nL. Cascade: BOUNDARY first; LOCATE and CHECKLIST only when |e_B - tau| <= m (pooled)")
    say(f"  {'m':>5}{'sent':>8}{'BA':>9}{'precision':>11}{'recall':>8}{'price/change':>15}")
    p3 = {n: S.predict(P[n]["D"], 0)["PANEL3"] for n in NAMES}
    grid = [k * 0.25 for k in range(13)]
    rows, m = [], 0.0
    while True:
        m = grid[len(rows)] if len(rows) < len(grid) else rows[-1]["m"] + 0.5
        pairs, sent, tokens, same_b, same_p3 = [], 0, 0, True, True
        for n in NAMES:
            D, tok = P[n]["D"], P[n]["tok"]
            for _, test, fits in P[n]["folds"]:
                for i in test:
                    eb = fits["BOUNDARY"].evidence(D["R"]["BOUNDARY"][i])
                    lam = sum(fits[s].evidence(D["R"][s][i]) for s in SEATS)
                    to_panel = abs(eb - D["tau"][i]) <= m
                    approve = (lam if to_panel else eb) >= D["tau"][i]
                    pairs.append((not approve, D["Y"][i] == -1))
                    sent += to_panel
                    tokens += tok[(i, "BOUNDARY")] + (tok[(i, "LOCATE")] + tok[(i, "CHECKLIST")] if to_panel else 0)
                    same_p3 &= approve == p3[n][i]
        t = tally(pairs)
        r = {"m": m, "sent": sent / 6000, **t, "price": tokens / 6000 * JEV_IN, "equals_panel3": same_p3}
        rows.append(r)
        say(f"  {m:>5.2f}{100 * r['sent']:>7.1f}%{100 * t['ba']:>8.2f}%{t['precision']:>11.3f}{t['recall']:>8.3f}"
            f"{'$' + format(r['price'], '.6f'):>15}")
        if sent == 6000:
            break
    assert (rows[0]["caught"], rows[0]["false_alarms"]) == (2187, 882), "m = 0 must be B alone"
    assert rows[-1]["equals_panel3"] and (rows[-1]["caught"], rows[-1]["false_alarms"]) == (2174, 850)
    say("  (self-check passed: m = 0 is B alone, 2,187 / 882; the last row decides every change as PANEL3, 2,174 / 850)")
    return rows


if __name__ == "__main__":
    P = load()
    res = {"K": part_k(P), "L": part_l(P)}
    (HERE / "part1.log").write_text("\n".join(out) + "\n", encoding="utf-8")
    (HERE / "part1.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
