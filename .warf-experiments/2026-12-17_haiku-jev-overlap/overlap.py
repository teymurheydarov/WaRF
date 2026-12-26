"""Haiku's faults against the Jev seats' on the big test (README.md). Stored answers only, no call.

The Jev seats' out-of-fold evidence comes from ../2026-12-15_jev-exploration/part1.py (rep 0, imported).
H enters as WaRF's vote-only seat ("rates" branch of warf/calibration.py), its rates counted on the training folds.

    python overlap.py      # writes overlap.log and overlap.json here
"""
import json
import math
import random
import sys
from math import comb
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP / "2026-12-15_jev-exploration"))
import part1 as P1  # noqa: E402
from warf.calibration import _logit, fit_logistic  # noqa: E402  (part1 puts the WaRF root on sys.path)

SEATS = P1.SEATS
NAMES = P1.NAMES
PRICE = {"B": 0.000138, "PANEL3": 0.000561, "H": 0.001267}
SEED = 20261217
out = []


def say(s=""):
    out.append(s); print(s, flush=True)


def rates_evidence(votes, labels):
    """WaRF's vote-only evidence: vote -> log(P(vote | clean) / P(vote | defective)), +1/+2 smoothing.
    votes: True = REJECT; labels: True = defective."""
    clean = [v for v, d in zip(votes, labels) if not d]
    defective = [v for v, d in zip(votes, labels) if d]
    ev = {}
    for vote in (True, False):
        pc = (sum(1 for v in clean if v == vote) + 1) / (len(clean) + 2)
        pd = (sum(1 for v in defective if v == vote) + 1) / (len(defective) + 2)
        ev[vote] = math.log(pc / pd)
    return ev


def mcnemar(a, b):
    """a, b: lists of bool (correct). Exact two-sided; also the difference and a normal 95% interval."""
    x = sum(1 for u, v in zip(a, b) if u and not v)
    y = sum(1 for u, v in zip(a, b) if v and not u)
    n, N = x + y, len(a)
    p = min(1.0, 2 * sum(comb(n, j) for j in range(min(x, y) + 1)) / 2 ** n) if n else 1.0
    d = (x - y) / N
    se = math.sqrt(max(0.0, n - (x - y) ** 2 / N)) / N
    return x, y, p, d, d - 1.96 * se, d + 1.96 * se


def tally(pairs):
    caught = sum(1 for f, d in pairs if f and d); fa = sum(1 for f, d in pairs if f and not d)
    nd = sum(1 for _, d in pairs if d); nc = len(pairs) - nd
    rec, spec = caught / nd, (nc - fa) / nc
    return {"caught": caught, "false_alarms": fa, "recall": rec, "precision": caught / max(1, caught + fa),
            "ba": (rec + spec) / 2}


# ---------------------------------------------------------------- data: one row per change, out-of-fold
P = P1.load()
rng = random.Random(SEED)
H_shuf, H_syn = {}, {}
for n in NAMES:
    D = P[n]["D"]
    ids = D["ids"]
    v = [P[n]["H"][i] for i in ids]
    rng.shuffle(v)
    H_shuf.update(zip(ids, v))
    defects = [i for i in ids if D["Y"][i] == -1]
    cleans = [i for i in ids if D["Y"][i] == 1]
    rec = sum(P[n]["H"][i] for i in defects) / len(defects)
    far = sum(P[n]["H"][i] for i in cleans) / len(cleans)
    for i in ids:
        H_syn[i] = rng.random() < (rec if D["Y"][i] == -1 else far)

rows = []
for n in NAMES:
    D = P[n]["D"]
    for train, test, fits in P[n]["folds"]:
        lab_tr = [D["Y"][i] == -1 for i in train]
        evs = {k: rates_evidence([src[i] for i in train], lab_tr)
               for k, src in (("H", P[n]["H"]), ("shuf", H_shuf), ("syn", H_syn))}
        src_of = {"H": P[n]["H"], "shuf": H_shuf, "syn": H_syn}

        def seat_ev(i):
            return {s: fits[s].evidence(D["R"][s][i]) for s in SEATS}

        # learned weights (secondary): fit_logistic on [1, lambda, e_H], lambda = B's or PANEL3's evidence
        ys = [D["Y"][i] for i in train]
        bias0 = _logit((sum(1 for y in ys if y == 1) + 1) / (len(ys) + 2))
        Xb, Xp = [], []
        for i in train:
            e = seat_ev(i); eh = evs["H"][P[n]["H"][i]]
            Xb.append([1.0, e["BOUNDARY"], eh]); Xp.append([1.0, sum(e.values()), eh])
        wb, wp = fit_logistic(Xb, ys, 1.0), fit_logistic(Xp, ys, 1.0)
        for i in test:
            e = seat_ev(i)
            tau = D["tau"][i]
            lam = sum(e.values())
            eh = {k: evs[k][src_of[k][i]] for k in evs}
            r = {"project": n, "id": i, "defective": D["Y"][i] == -1, "H_flag": P[n]["H"][i],
                 "seat_flag": {s: e[s] - tau < 0 for s in SEATS},
                 "m": {"B": e["BOUNDARY"] - tau, "PANEL3": lam - tau,
                       "B+H": e["BOUNDARY"] + eh["H"] - tau, "PANEL3+H": lam + eh["H"] - tau,
                       "B+H shuffled": e["BOUNDARY"] + eh["shuf"] - tau,
                       "B+synthetic": e["BOUNDARY"] + eh["syn"] - tau,
                       "PANEL3+synthetic": lam + eh["syn"] - tau,
                       "B+H learned": wb[0] - bias0 + wb[1] * e["BOUNDARY"] + wb[2] * eh["H"] - tau,
                       "PANEL3+H learned": wp[0] - bias0 + wp[1] * lam + wp[2] * eh["H"] - tau},
                 "eH": eh["H"], "w": (wb, wp)}
            rows.append(r)
assert len(rows) == 6000, len(rows)


def flag(r, arm):
    return r["H_flag"] if arm == "H" else r["m"][arm] < 0


def ok(r, arm):
    return flag(r, arm) == r["defective"]


res = {}
# ---------------------------------------------------------------- controls first
say("CONTROLS")
t_b, t_p = tally([(flag(r, "B"), r["defective"]) for r in rows]), tally([(flag(r, "PANEL3"), r["defective"]) for r in rows])
assert (t_b["caught"], t_b["false_alarms"]) == (2187, 882), t_b
assert (t_p["caught"], t_p["false_alarms"]) == (2174, 850), t_p
say("  reproduction: B 2,187 / 882 and PANEL3 2,174 / 850 caught / false alarms, as part1.py: PASS")
res["controls"] = {}
for arm in ("B+H shuffled", "B+synthetic", "PANEL3+synthetic"):
    base = "PANEL3" if arm.startswith("PANEL3") else "B"
    x, y, p, d, lo, hi = mcnemar([ok(r, arm) for r in rows], [ok(r, base) for r in rows])
    ba = tally([(flag(r, arm), r["defective"]) for r in rows])["ba"]
    say(f"  {arm:<18} BA {100 * ba:5.1f}% vs {base} {100 * (t_b if base == 'B' else t_p)['ba']:5.1f}%: "
        f"right alone {x} vs {y}, p {p:.3g}, {100 * d:+.1f} pt [{100 * lo:+.1f}, {100 * hi:+.1f}]")
    res["controls"][arm] = {"ba": ba, "x": x, "y": y, "p": p, "diff": d}
neg = res["controls"]["B+H shuffled"]; pos = res["controls"]["B+synthetic"]
say(f"  negative control (shuffled H does not beat B): {'PASS' if not (neg['diff'] > 0 and neg['p'] < 0.05) else 'FAIL'}")
say(f"  positive control (independent seat beats B, p < 0.05): {'PASS' if pos['diff'] > 0 and pos['p'] < 0.05 else 'FAIL'}")

# ---------------------------------------------------------------- independence
say("\nINDEPENDENCE (each seat alone; Jev seats at their own evidence vs tau, H by its vote)")


def wrong(r, s):
    return (r["H_flag"] if s == "H" else r["seat_flag"][s]) != r["defective"]


ALL = SEATS + ("H",)
res["independence"] = {}
for label, sel in (("all", lambda r: True), ("defective (errors = misses)", lambda r: r["defective"]),
                   ("clean (errors = false alarms)", lambda r: not r["defective"])):
    R = [r for r in rows if sel(r)]
    N = len(R)
    pe = {s: sum(wrong(r, s) for r in R) / N for s in ALL}
    say(f"\n== {label}: {N} changes")
    say("  error rates: " + ", ".join(f"{s} {pe[s]:.3f}" for s in ALL))
    blk = {"n": N, "error": pe, "pairs": {}}
    for s in ("LOCATE", "CHECKLIST", "H"):
        n11 = sum(wrong(r, "BOUNDARY") and wrong(r, s) for r in R)
        n00 = sum(not wrong(r, "BOUNDARY") and not wrong(r, s) for r in R)
        n10 = sum(wrong(r, "BOUNDARY") and not wrong(r, s) for r in R)
        n01 = sum(not wrong(r, "BOUNDARY") and wrong(r, s) for r in R)
        q = (n11 * n00 - n10 * n01) / (n11 * n00 + n10 * n01)
        cond = n11 / (n11 + n10)
        say(f"  BOUNDARY-{s:<9}: both wrong {n11 / N:.3f} vs indep. {pe['BOUNDARY'] * pe[s]:.3f}; "
            f"P({s} wrong | B wrong) {cond:.2f}; Yule Q {q:+.2f}")
        blk["pairs"][s] = {"both": n11 / N, "indep": pe["BOUNDARY"] * pe[s], "cond": cond, "Q": q}
    floor = [r for r in R if all(wrong(r, s) for s in SEATS)]
    top = [r for r in R if not any(wrong(r, s) for s in SEATS)]
    resc = sum(not wrong(r, "H") for r in floor)
    dmg = sum(wrong(r, "H") for r in top)
    all4 = sum(all(wrong(r, s) for s in ALL) for r in R) / N
    prod3 = pe["BOUNDARY"] * pe["LOCATE"] * pe["CHECKLIST"]
    say(f"  floor (all three Jev seats wrong): {len(floor)} = {len(floor) / N:.3f} (indep. {prod3:.3f})")
    say(f"  rescue: H right on {resc} of {len(floor)} floor changes = {resc / max(1, len(floor)):.2f}")
    say(f"  damage: H wrong on {dmg} of {len(top)} changes all three Jev seats get right = {dmg / max(1, len(top)):.2f}")
    say(f"  all four wrong (3 Jev + H): {all4:.3f} (indep. {prod3 * pe['H']:.3f})")
    blk.update({"floor": len(floor), "floor_share": len(floor) / N, "floor_indep": prod3, "rescued": resc,
                "rescue_rate": resc / max(1, len(floor)), "top": len(top), "damaged": dmg,
                "damage_rate": dmg / max(1, len(top)), "all4": all4, "all4_indep": prod3 * pe["H"]})
    res["independence"][label] = blk

# ---------------------------------------------------------------- panels
say("\nPANELS (out-of-fold, decided at tau; pooled over the 3 projects)")
ARMS = ("H", "B", "PANEL3", "B+H", "PANEL3+H", "B+H learned", "PANEL3+H learned")
price = {"H": PRICE["H"], "B": PRICE["B"], "PANEL3": PRICE["PANEL3"], "B+H": PRICE["B"] + PRICE["H"],
         "PANEL3+H": PRICE["PANEL3"] + PRICE["H"], "B+H learned": PRICE["B"] + PRICE["H"],
         "PANEL3+H learned": PRICE["PANEL3"] + PRICE["H"]}
say(f"  {'arm':<18}{'BA':>7}{'precision':>11}{'recall':>8}{'caught':>8}{'false al.':>10}{'price':>11}"
    f"   BA Cataclysm / Blender / Krita")
res["panels"] = {}
for arm in ARMS:
    t = tally([(flag(r, arm), r["defective"]) for r in rows])
    per = [tally([(flag(r, arm), r["defective"]) for r in rows if r["project"] == n])["ba"] for n in NAMES]
    say(f"  {arm:<18}{100 * t['ba']:6.1f}%{t['precision']:>11.3f}{t['recall']:>8.3f}{t['caught']:>8}"
        f"{t['false_alarms']:>10}{'$' + format(price[arm], '.6f'):>11}   "
        + " / ".join(f"{100 * b:.1f}" for b in per))
    res["panels"][arm] = {**t, "price": price[arm], "per_project": dict(zip(NAMES, per))}

say("\n  H's evidence per project (fold mean): " + ", ".join(
    f"{n} REJECT {sum(r['eH'] for r in rows if r['project'] == n and r['H_flag']) / max(1, sum(1 for r in rows if r['project'] == n and r['H_flag'])):+.2f}"
    f" / APPROVE {sum(r['eH'] for r in rows if r['project'] == n and not r['H_flag']) / max(1, sum(1 for r in rows if r['project'] == n and not r['H_flag'])):+.2f}"
    for n in NAMES))

say("\nTESTS (exact McNemar on correctness; difference in points with a normal 95% interval)")
res["tests"] = {}
for a, b, kind in (("B+H", "PANEL3", "PRIMARY"), ("PANEL3+H", "PANEL3", "secondary"), ("B+H", "H", "secondary"),
                   ("B+H", "B", "descriptive"), ("B+H learned", "PANEL3", "descriptive"),
                   ("PANEL3+H learned", "PANEL3", "descriptive")):
    x, y, p, d, lo, hi = mcnemar([ok(r, a) for r in rows], [ok(r, b) for r in rows])
    say(f"  {kind:<11} {a:<17} vs {b:<7}: right alone {x} vs {y}, p {p:.3g}; {100 * d:+.1f} pt "
        f"[{100 * lo:+.1f}, {100 * hi:+.1f}]")
    res["tests"][f"{a} vs {b}"] = {"kind": kind, "x": x, "y": y, "p": p, "diff": d, "lo": lo, "hi": hi}
    for n in NAMES:
        R = [r for r in rows if r["project"] == n]
        x, y, p, d, lo, hi = mcnemar([ok(r, a) for r in R], [ok(r, b) for r in R])
        say(f"      {n:<10} right alone {x} vs {y}, p {p:.3g}, {100 * d:+.1f} pt")
        res["tests"][f"{a} vs {b}"][n] = {"x": x, "y": y, "p": p, "diff": d}

# ---------------------------------------------------------------- cascade (descriptive)
say("\nCASCADE (descriptive): ask H only where |m_B| < t, then decide by B+H; elsewhere by B")
say(f"  {'t':>5}{'sent to H':>11}{'BA':>8}{'price':>11}")
res["cascade"] = []
for t in (0.0, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0, 3.0, 99.0):
    sent = [abs(r["m"]["B"]) < t for r in rows]
    pairs = [((r["m"]["B+H"] if s else r["m"]["B"]) < 0, r["defective"]) for r, s in zip(rows, sent)]
    tt = tally(pairs)
    pr = PRICE["B"] + sum(sent) / len(rows) * PRICE["H"]
    say(f"  {t:>5.2f}{100 * sum(sent) / len(rows):>10.1f}%{100 * tt['ba']:>7.1f}%{'$' + format(pr, '.6f'):>11}")
    res["cascade"].append({"t": t, "sent": sum(sent) / len(rows), "ba": tt["ba"], "price": pr})

(HERE / "overlap.log").write_text("\n".join(out) + "\n", encoding="utf-8")
(HERE / "overlap.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
