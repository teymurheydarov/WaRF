"""The Haiku seat on the development sets (README.md): ../2026-12-17_haiku-jev-overlap/overlap.py's rules on
RocksDB, DuckDB and PPSSPP. Stored answers only, no call.

The Jev seats (BOUNDARY, LOCATE, CHECKLIST, each with its project's context) are ../jev-headroom/headroom.py's PROJ;
each project's ten folds of repetition 0 (seed 300) and the Platt fits on the nine training folds are
headroom.panel3_pred's. H enters as WaRF's vote-only seat (the "rates" branch of warf/calibration.py): its evidence
log(P(vote | clean) / P(vote | defective)), +1/+2 smoothing, counted on the nine training folds of the change's
project, is added to the Jev evidence, and the sum is decided at the change's tau (APPROVE iff >= tau). A change H
did not answer gets H evidence 0 (WaRF drops a seat without an answer).

    python score_confirm.py controls [--answers F]   # the controls only -> controls.log next to F
    python score_confirm.py score [--answers F]      # the controls, then the result -> score_confirm.log / .json
    python score_confirm.py dry [--seeds N]          # the verdict rule on synthetic H answers -> dry.log (no call)
F defaults to haiku_answers_dev.jsonl here."""
import argparse
import json
import math
import random
import sys
from math import comb
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP / "jev-headroom"))
import headroom as HR  # noqa: E402  (imports ../pooled-dev/cross-project/cross.py, which puts WaRF on sys.path)

P3 = ("BOUNDARY", "LOCATE", "CHECKLIST")
PROJ = {"rdb": "RocksDB", "ddb": "DuckDB", "pp": "PPSSPP"}
STORED_P3 = {"rdb": (98, 113), "ddb": (91, 97), "pp": (115, 119)}   # missed, false alarms (../jev-headroom/headroom.log)
STORED_BA = {"rdb": "73.6", "ddb": "76.5", "pp": "70.8", "pooled": "73.6"}   # ../2026-12-17_independent-faults/
SEED, T_CASCADE, MAX_MISSING = 20261217, 0.25, 0.01
PRICE = {"B": 0.000138, "PANEL3": 0.000561, "H": 0.001267}   # the big test's per-change prices (overlap.py)
out = []


def say(s=""):
    out.append(s); print(s, flush=True)


# ---------------------------------------------------------------- copied from overlap.py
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


# ---------------------------------------------------------------- the stored Jev seats, out-of-fold
def jev_base():
    """One dict per change (projects in PROJ order, ids in headroom's order): labels, tau, Jev evidence, fold."""
    rows = []
    for p, name in PROJ.items():
        D = HR.PROJ[name]
        margin, fits = HR.panel3_pred(D)
        fold = {i: k for k, test in enumerate(D["folds"][0]) for i in test}
        for i in D["ids"]:
            e = {s: fits[i][s].evidence(D["R"][s][i]) for s in P3}
            tau = D["tau"][i]
            assert abs(sum(e.values()) - tau - margin[i]) < 1e-9, i
            rows.append({"project": p, "id": i, "defective": D["Y"][i] == -1, "tau": tau, "e": e, "fold": fold[i]})
    return rows


def h_evidence(base, Hv):
    """H's rates evidence per change from the nine training folds of its project; 0 where H has no answer."""
    ev = {}
    for p in PROJ:
        R = [r for r in base if r["project"] == p]
        for k in range(10):
            train = [r for r in R if r["fold"] != k and (p, r["id"]) in Hv]
            rates = rates_evidence([Hv[(p, r["id"])] for r in train], [r["defective"] for r in train])
            for r in R:
                if r["fold"] == k:
                    ev[(p, r["id"])] = rates[Hv[(p, r["id"])]] if (p, r["id"]) in Hv else 0.0
    return ev


def margins(base, eh):
    """Per change: the margin (evidence - tau; REJECT iff < 0) of every arm, given H's evidence eh."""
    out_ = []
    for r in base:
        k = (r["project"], r["id"])
        b, lam, h, tau = r["e"]["BOUNDARY"], sum(r["e"].values()), eh[k], r["tau"]
        m = {"B": b - tau, "PANEL3": lam - tau, "B+H": b + h - tau, "PANEL3+H": lam + h - tau}
        m["cascade"] = m["B+H"] if abs(m["B"]) < T_CASCADE else m["B"]
        out_.append(m)
    return out_


def right(base, ms, arm, sel=lambda r: True):
    return [(m[arm] < 0) == r["defective"] for r, m in zip(base, ms) if sel(r)]


def test(base, ms, a, b, sel=lambda r: True):
    return mcnemar(right(base, ms, a, sel), right(base, ms, b, sel))


def confirmed(x, y, p):
    return x > y and p < 0.05


def controlled_seats(base, Hv):
    """H's votes shuffled within each project, and a synthetic seat with H's per-project REJECT rates on defective and
    clean changes whose errors are independent of everything (overlap.py's procedure, seed 20261217)."""
    rng = random.Random(SEED)
    shuf, syn = {}, {}
    for p in PROJ:
        keys = [(p, r["id"]) for r in base if r["project"] == p and (p, r["id"]) in Hv]
        v = [Hv[k] for k in keys]
        rng.shuffle(v)
        shuf.update(zip(keys, v))
        lab = {(p, r["id"]): r["defective"] for r in base if r["project"] == p}
        d = [k for k in keys if lab[k]]; c = [k for k in keys if not lab[k]]
        rec, far = sum(Hv[k] for k in d) / len(d), sum(Hv[k] for k in c) / len(c)
        for k in keys:
            syn[k] = rng.random() < (rec if lab[k] else far)
    return shuf, syn


def load_answers(path, base):
    ids = {r["id"]: r["project"] for r in base}
    Hv = {}
    for l in Path(path).open(encoding="utf-8"):
        a = json.loads(l)
        if ids.get(a["id"]) != a["name"]:
            raise SystemExit(f"{a['id']}: not a change of {a['name']}")
        if (a["name"], a["id"]) in Hv:
            raise SystemExit(f"{a['id']}: answered twice")
        Hv[(a["name"], a["id"])] = a["vote"] == "REJECT"
    return Hv


# ---------------------------------------------------------------- controls
def run_controls(base, Hv):
    ok = True
    n_missing = len(base) - len(Hv)
    say(f"ANSWERS: H answered {len(Hv)} of {len(base)} changes; {n_missing} without an answer "
        f"(at most {int(MAX_MISSING * len(base))} allowed)")
    if n_missing > MAX_MISSING * len(base):
        say("  more than 1% without an answer: NOTHING IS SCORED")
        return False
    say("\nCONTROLS")
    ms0 = margins(base, {(r["project"], r["id"]): 0.0 for r in base})
    rep = True
    for p in PROJ:
        R = [(r, m) for r, m in zip(base, ms0) if r["project"] == p]
        missed = sum(1 for r, m in R if r["defective"] and m["PANEL3"] >= 0)
        fa = sum(1 for r, m in R if not r["defective"] and m["PANEL3"] < 0)
        ba = tally([(m["PANEL3"] < 0, r["defective"]) for r, m in R])["ba"]
        good = (missed, fa) == STORED_P3[p] and f"{100 * ba:.1f}" == STORED_BA[p]
        rep &= good
        say(f"  reproduction {PROJ[p]:<8}: PANEL3 {missed} missed, {fa} false alarms, BA {100 * ba:.1f}% "
            f"(stored {STORED_P3[p][0]}, {STORED_P3[p][1]}, {STORED_BA[p]}%)")
    ba = tally([(m["PANEL3"] < 0, r["defective"]) for r, m in zip(base, ms0)])["ba"]
    rep &= f"{100 * ba:.1f}" == STORED_BA["pooled"]
    say(f"  reproduction pooled  : PANEL3 BA {100 * ba:.1f}% (stored {STORED_BA['pooled']}%): {'PASS' if rep else 'FAIL'}")
    ok &= rep
    shuf, syn = controlled_seats(base, Hv)
    res = {}
    for label, src in (("PANEL3+H shuffled", shuf), ("PANEL3+synthetic", syn)):
        ms = margins(base, h_evidence(base, src))
        x, y, p, d, lo, hi = test(base, ms, "PANEL3+H", "PANEL3")
        ba = tally([(m["PANEL3+H"] < 0, r["defective"]) for r, m in zip(base, ms)])["ba"]
        say(f"  {label:<18}: BA {100 * ba:.1f}%; right alone {x} vs PANEL3 {y}, p {p:.3g}, {100 * d:+.1f} pt "
            f"[{100 * lo:+.1f}, {100 * hi:+.1f}]")
        res[label] = (x, y, p)
    neg = not confirmed(*res["PANEL3+H shuffled"])
    pos = confirmed(*res["PANEL3+synthetic"])
    say(f"  negative control (shuffled H does not beat PANEL3): {'PASS' if neg else 'FAIL'}")
    say(f"  positive control (independent synthetic seat beats PANEL3, p < 0.05): {'PASS' if pos else 'FAIL'}")
    ok &= neg and pos
    say(f"CONTROLS: {'ALL PASS' if ok else 'FAILED: no result is read'}")
    return ok


# ---------------------------------------------------------------- the result
def wrong_seat(r, s, Hv):
    if s == "H":
        return Hv[(r["project"], r["id"])] != r["defective"]
    return (r["e"][s] - r["tau"] < 0) != r["defective"]


def run_score(base, Hv, res):
    ms = margins(base, h_evidence(base, Hv))
    names = list(PROJ)
    say("\nPRIMARY: PANEL3+H vs PANEL3, pooled over the 2,400 changes, exact McNemar on correctness")
    x, y, p, d, lo, hi = test(base, ms, "PANEL3+H", "PANEL3")
    verdict = "CONFIRMED" if confirmed(x, y, p) else "NOT CONFIRMED"
    say(f"  right only with PANEL3+H {x}, only with PANEL3 {y}; p {p:.3g}; {100 * d:+.1f} pt [{100 * lo:+.1f}, "
        f"{100 * hi:+.1f}] -> {verdict}")
    res["primary"] = {"x": x, "y": y, "p": p, "diff": d, "lo": lo, "hi": hi, "verdict": verdict}

    say("\nSECONDARY (exact McNemar against PANEL3, pooled)")
    res["secondary"] = {}
    for arm in ("B+H", "cascade"):
        x, y, p, d, lo, hi = test(base, ms, arm, "PANEL3")
        say(f"  {arm:<8} vs PANEL3: right alone {x} vs {y}, p {p:.3g}; {100 * d:+.1f} pt [{100 * lo:+.1f}, "
            f"{100 * hi:+.1f}]")
        res["secondary"][arm] = {"x": x, "y": y, "p": p, "diff": d, "lo": lo, "hi": hi}
    sent = sum(abs(m["B"]) < T_CASCADE for m in ms) / len(ms)
    say(f"  cascade (t = {T_CASCADE}): H asked on {100 * sent:.1f}% of the changes; at the big test's per-change "
        f"prices ${PRICE['B'] + sent * PRICE['H']:.6f} against PANEL3's ${PRICE['PANEL3']:.6f}")
    res["cascade_sent"] = sent

    say("\nPANELS (out-of-fold, decided at tau)")
    say(f"  {'arm':<10}{'BA':>7}{'precision':>11}{'recall':>8}{'caught':>8}{'false al.':>10}   BA "
        + " / ".join(PROJ.values()))
    res["panels"] = {}
    for arm in ("B", "PANEL3", "PANEL3+H", "B+H", "cascade"):
        t = tally([(m[arm] < 0, r["defective"]) for r, m in zip(base, ms)])
        per = [tally([(m[arm] < 0, r["defective"]) for r, m in zip(base, ms) if r["project"] == p])["ba"]
               for p in names]
        say(f"  {arm:<10}{100 * t['ba']:6.1f}%{t['precision']:>11.3f}{t['recall']:>8.3f}{t['caught']:>8}"
            f"{t['false_alarms']:>10}   " + " / ".join(f"{100 * b:.1f}" for b in per))
        res["panels"][arm] = {**t, "per_project": dict(zip(names, per))}

    say("\nPER PROJECT (descriptive; exact McNemar against PANEL3)")
    res["per_project"] = {}
    for p in names:
        res["per_project"][p] = {}
        for arm in ("PANEL3+H", "B+H", "cascade"):
            x, y, pv, d, lo, hi = test(base, ms, arm, "PANEL3", lambda r, p=p: r["project"] == p)
            say(f"  {PROJ[p]:<8} {arm:<9}: right alone {x} vs {y}, p {pv:.3g}, {100 * d:+.1f} pt")
            res["per_project"][p][arm] = {"x": x, "y": y, "p": pv, "diff": d}

    say("\nINDEPENDENCE (descriptive; each seat alone: a Jev seat at its own evidence against tau, H by its vote; "
        "changes H answered)")
    ALL = P3 + ("H",)
    res["independence"] = {}
    for label, sel in (("all", lambda r: True), ("defective (errors = misses)", lambda r: r["defective"]),
                       ("clean (errors = false alarms)", lambda r: not r["defective"])):
        R = [r for r in base if sel(r) and (r["project"], r["id"]) in Hv]
        N = len(R)
        W = {s: [wrong_seat(r, s, Hv) for r in R] for s in ALL}
        pe = {s: sum(W[s]) / N for s in ALL}
        say(f"\n== {label}: {N} changes")
        say("  error rates: " + ", ".join(f"{s} {pe[s]:.3f}" for s in ALL))
        blk = {"n": N, "error": pe, "pairs": {}}
        for s in ("LOCATE", "CHECKLIST", "H"):
            n11 = sum(a and b for a, b in zip(W["BOUNDARY"], W[s]))
            n00 = sum(not a and not b for a, b in zip(W["BOUNDARY"], W[s]))
            n10 = sum(a and not b for a, b in zip(W["BOUNDARY"], W[s]))
            n01 = sum(not a and b for a, b in zip(W["BOUNDARY"], W[s]))
            q = (n11 * n00 - n10 * n01) / (n11 * n00 + n10 * n01)
            cond = n11 / max(1, n11 + n10)
            say(f"  BOUNDARY-{s:<9}: both wrong {n11 / N:.3f} vs indep. {pe['BOUNDARY'] * pe[s]:.3f}; "
                f"P({s} wrong | B wrong) {cond:.2f}; Yule Q {q:+.2f}")
            blk["pairs"][s] = {"both": n11 / N, "indep": pe["BOUNDARY"] * pe[s], "cond": cond, "Q": q}
        floor = [j for j in range(N) if all(W[s][j] for s in P3)]
        top = [j for j in range(N) if not any(W[s][j] for s in P3)]
        resc = sum(not W["H"][j] for j in floor)
        dmg = sum(W["H"][j] for j in top)
        all4 = sum(all(W[s][j] for s in ALL) for j in range(N)) / N
        prod3 = pe["BOUNDARY"] * pe["LOCATE"] * pe["CHECKLIST"]
        say(f"  floor (all three Jev seats wrong): {len(floor)} = {len(floor) / N:.3f} (indep. {prod3:.3f})")
        say(f"  rescue: H right on {resc} of {len(floor)} floor changes = {resc / max(1, len(floor)):.2f}")
        say(f"  damage: H wrong on {dmg} of {len(top)} changes all three Jev seats get right = "
            f"{dmg / max(1, len(top)):.2f}")
        say(f"  all four wrong (3 Jev + H): {all4:.3f} (indep. {prod3 * pe['H']:.3f})")
        blk.update({"floor": len(floor), "floor_share": len(floor) / N, "floor_indep": prod3, "rescued": resc,
                    "rescue_rate": resc / max(1, len(floor)), "top": len(top), "damaged": dmg,
                    "damage_rate": dmg / max(1, len(top)), "all4": all4, "all4_indep": prod3 * pe["H"]})
        res["independence"][label] = blk
    eh = h_evidence(base, Hv)
    say("\n  H's evidence per project (fold mean): " + "; ".join(
        f"{PROJ[p]} REJECT {_mean([e for k, e in eh.items() if k[0] == p and Hv.get(k)]):+.2f} / "
        f"APPROVE {_mean([e for k, e in eh.items() if k[0] == p and Hv.get(k) is False]):+.2f}"
        for p in names))


def _mean(v):
    return sum(v) / len(v) if v else float("nan")


# ---------------------------------------------------------------- dry run of the verdict rule (no H answers)
def dry(seeds):
    base = jev_base()
    ms0 = margins(base, {(r["project"], r["id"]): 0.0 for r in base})
    say("DRY RUN of the primary rule (PANEL3+H vs PANEL3, CONFIRMED iff PANEL3+H right alone more often and p < 0.05)")
    # (1) H copies PANEL3's own decision: its evidence never flips a PANEL3 decision
    Hv = {(r["project"], r["id"]): m["PANEL3"] < 0 for r, m in zip(base, ms0)}
    x, y, p, *_ = test(base, margins(base, h_evidence(base, Hv)), "PANEL3+H", "PANEL3")
    say(f"  H := PANEL3's decision: right alone {x} vs {y}, p {p:.3g} -> "
        f"{'CONFIRMED (WRONG)' if confirmed(x, y, p) else 'not confirmed (as it must be)'}")
    rates = {"noise (REJECT with prob. 0.4, label-independent)": (0.4, 0.4),
             "planted (independent errors, H's big-test rates: catches 0.610, false alarms 0.187)": (0.610, 0.187),
             "weak planted (independent errors, catches 0.55, false alarms 0.35)": (0.55, 0.35)}
    for label, (rec, far) in rates.items():
        hits, xs = 0, []
        for s in range(seeds):
            rng = random.Random(1000 + s)
            Hv = {(r["project"], r["id"]): rng.random() < (rec if r["defective"] else far) for r in base}
            x, y, p, d, *_ = test(base, margins(base, h_evidence(base, Hv)), "PANEL3+H", "PANEL3")
            hits += confirmed(x, y, p)
            xs.append(d)
        say(f"  {label}: CONFIRMED in {hits} of {seeds} seeds; mean gain {100 * _mean(xs):+.2f} pt")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=("controls", "score", "dry"))
    ap.add_argument("--answers", default=str(HERE / "haiku_answers_dev.jsonl"))
    ap.add_argument("--seeds", type=int, default=100)
    a = ap.parse_args()
    folder = Path(a.answers).resolve().parent
    if a.cmd == "dry":
        dry(a.seeds)
        (HERE / "dry.log").write_text("\n".join(out) + "\n", encoding="utf-8")
        sys.exit(0)
    base = jev_base()
    Hv = load_answers(a.answers, base)
    good = run_controls(base, Hv)
    if a.cmd == "controls":
        (folder / "controls.log").write_text("\n".join(out) + "\n", encoding="utf-8")
        sys.exit(0 if good else 1)
    res = {"controls_pass": good, "answered": len(Hv)}
    if good:
        run_score(base, Hv, res)
    (folder / "score_confirm.log").write_text("\n".join(out) + "\n", encoding="utf-8")
    (folder / "score_confirm.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    sys.exit(0 if good else 1)
