"""Score probes A and B of README.md against their go rules; stored answers plus answers.jsonl, or (--dry) synthetic
answers for the dry runs of the go rules. No call.

A: the 300-change probe sample. V0 = BOUNDARY's stored answer; PANEL3's seats each decide by their out-of-fold Platt
   evidence (the 800 development changes, repetition 0, 10 folds) against tau; lambda = their evidence sum. USE, DEF
   and ONE decide by their own out-of-fold Platt evidence, fitted per project on the sample changes of the other nine
   folds. E = lambda - w * cover, cover = the larger REJECT evidence (minus the Platt evidence) of USE and DEF (the
   one present; 0 with neither); w >= 0 by maximum likelihood with lambda - tau as offset, on the training folds
   (pooled over the projects), in each of the 10 folds.
B: the slice of build_b.py. Delta = REJECT log-odds(mutant) - REJECT log-odds(V0), both from the clamped readout
   (WaRF's r_of); error = the change is defective (a miss).

    python score.py            # writes score.log and score.json
    python score.py --dry      # the dry runs (synthetic answers); writes dry.log
"""
import argparse
import json
import math
import random
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
for p in (EXP.parent, EXP / "jev-headroom", EXP / "jev-forms"):
    sys.path.insert(0, str(p))
import headroom as H  # noqa: E402
import score_probe as SP  # noqa: E402  (dprime, wcorr)
from warf.calibration import approve_logodds  # noqa: E402

cross = H.cross
NAME = {"rdb": "RocksDB", "ddb": "DuckDB", "pp": "PPSSPP"}
P3 = ("BOUNDARY", "LOCATE", "CHECKLIST")
ARMS = ("USE", "DEF", "ONE")
out = []


def say(s=""):
    out.append(s); print(s, flush=True)


def r_of(p):
    return approve_logodds(min(0.99, max(0.01, p)))


# ------------------------------------------------------------------------------------------------ statistics
def binom_cdf(k, n, p):
    return sum(math.comb(n, j) * p ** j * (1 - p) ** (n - j) for j in range(k + 1))


def clopper_pearson(k, n, alpha=0.05):
    def solve(f, lo=0.0, hi=1.0):
        for _ in range(80):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if f(mid) else (lo, mid)
        return (lo + hi) / 2
    low = 0.0 if k == 0 else solve(lambda p: 1 - binom_cdf(k - 1, n, p) < alpha / 2)
    high = 1.0 if k == n else solve(lambda p: binom_cdf(k, n, p) > alpha / 2)
    return low, high


def mcnemar(a, b):
    n = a + b
    return min(1.0, 2 * sum(math.comb(n, k) for k in range(min(a, b) + 1)) / 2 ** n) if n else 1.0


def logistic(X, y, iters=200):
    """Maximum-likelihood logistic regression (Newton with step halving); (coefficients, log-likelihood)."""
    k = len(X[0])
    beta = [0.0] * k

    def ll(b):
        s = 0.0
        for x, t in zip(X, y):
            z = sum(bi * xi for bi, xi in zip(b, x))
            s += log_sigmoid(z if t else -z)
        return s
    cur = ll(beta)
    for _ in range(iters):
        g = [0.0] * k
        Hm = [[0.0] * k for _ in range(k)]
        for x, t in zip(X, y):
            z = sum(bi * xi for bi, xi in zip(beta, x))
            p = sigmoid(z)
            for a in range(k):
                g[a] += (t - p) * x[a]
                for b in range(k):
                    Hm[a][b] += p * (1 - p) * x[a] * x[b]
        for a in range(k):
            Hm[a][a] += 1e-9
        step = H.solve(Hm, g)
        t_ = 1.0
        while t_ > 1e-6:
            nb = [bi + t_ * si for bi, si in zip(beta, step)]
            nl = ll(nb)
            if nl >= cur - 1e-12:
                break
            t_ /= 2
        if nl - cur < 1e-10:
            beta, cur = nb, max(cur, nl)
            break
        beta, cur = nb, nl
    return beta, cur


def log_sigmoid(z):
    return -math.log1p(math.exp(-z)) if z >= 0 else z - math.log1p(math.exp(z))


def sigmoid(z):
    return 1 / (1 + math.exp(-z)) if z >= 0 else math.exp(z) / (1 + math.exp(z))


def chi2_1_sf(x):
    return math.erfc(math.sqrt(max(0.0, x) / 2))


def ba(right, defective):
    d = [r for r, y in zip(right, defective) if y]; c = [r for r, y in zip(right, defective) if not y]
    return (sum(d) / len(d) + sum(c) / len(c)) / 2


def auc_of(score, ids, D):
    P = [i for i in ids if D[i] == -1]; N = [i for i in ids if D[i] == 1]
    return H.auc({i: -score[i] for i in ids}, P, N) if P and N else float("nan")


# ------------------------------------------------------------------------------------------------ probe A
def load_a():
    rows = [json.loads(l) for l in (HERE / "a_inputs.jsonl").open(encoding="utf-8")]
    return rows


def panel_parts(D, ids):
    """Out-of-fold seat evidences of PANEL3 (800-change folds); per fold, lambda of every sample change."""
    seat_ev, lam_oof, lam_k, fold_of = {s: {} for s in P3}, {}, {}, {}
    for k, test in enumerate(D["folds"][0]):
        tset = set(test)
        train = [i for f in D["folds"][0][:k] + D["folds"][0][k + 1:] for i in f]
        fits = {s: cross.fit_platt([D["R"][s][i] for i in train], [D["Y"][i] for i in train]) for s in P3}
        lam_k[k] = {i: sum(fits[s].evidence(D["R"][s][i]) for s in P3) for i in ids}
        for i in ids:
            if i in tset:
                fold_of[i] = k
                lam_oof[i] = lam_k[k][i]
                for s in P3:
                    seat_ev[s][i] = fits[s].evidence(D["R"][s][i])
    return seat_ev, lam_oof, lam_k, fold_of


def arm_parts(D, ans, ids, fold_of):
    """Per fold k, the arm's Platt evidence of every sample change with an answer (fitted without fold k)."""
    ev_k, oof = {}, {}
    for k in range(10):
        train = [i for i in ids if i in ans and fold_of[i] != k]
        fit = cross.fit_platt([ans[i] for i in train], [D["Y"][i] for i in train])
        if fit is None:
            raise SystemExit("a Platt fit did not converge")
        ev_k[k] = {i: fit.evidence(ans[i]) for i in ids if i in ans}
        for i in ids:
            if i in ans and fold_of[i] == k:
                oof[i] = ev_k[k][i]
    return ev_k, oof


def fit_w(rows):
    """w >= 0 maximising sum log sigmoid(y (offset - w cover)); rows (offset, cover, y +1 clean / -1 defective)."""
    def grad(w):
        return sum(-y * c * sigmoid(-y * (o - w * c)) for o, c, y in rows)
    if grad(0.0) <= 0:
        return 0.0
    lo, hi = 0.0, 1.0
    while grad(hi) > 0 and hi < 1e4:
        hi *= 2
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if grad(mid) > 0 else (lo, mid)
    return (lo + hi) / 2


def score_a(arms_r, label, verbose=True, one_calls=None):
    """arms_r: {arm: {id: r}} (USE and DEF only where a seat exists; ONE for every change). Returns the measures."""
    rows = load_a()
    one_calls = one_calls if one_calls is not None else {r["id"] for r in rows if r["ONE"]}
    res = {"projects": {}, "pooled": {}}
    pool = {"floor": {a: [0, 0] for a in ARMS}, "floor_nof": {a: [0, 0] for a in ARMS},
            "damage": {a: [0, 0] for a in ARMS}, "noseat_floor": {a: 0 for a in ARMS},
            "E": [], "ONE": [], "PANEL3": [], "B": [], "def": [], "w": [], "bk": {"evidence": [], "persona": []}}
    say_ = say if verbose else (lambda s="": None)
    for proj, name in NAME.items():
        D = H.PROJ[name]
        ids = [r["id"] for r in rows if r["project"] == proj]
        Y = D["Y"]
        seat_ev, lam_oof, lam_k, fold_of = panel_parts(D, ids)
        tau = {i: D["tau"][i] for i in ids}
        wrong = {s: {i: (seat_ev[s][i] >= tau[i]) != (Y[i] == 1) for i in ids} for s in P3}
        floor = [i for i in ids if all(wrong[s][i] for s in P3)]
        allright = [i for i in ids if not any(wrong[s][i] for s in P3)]
        nof = {i for i in floor if Y[i] == -1 and D["items"][i].get("visible") == "needs_other_file"}
        v0 = {i: D["R"]["BOUNDARY"][i] for i in ids}
        parts = {a: arm_parts(D, arms_r[a], ids, fold_of) for a in ARMS}
        dec = {a: {i: parts[a][1][i] >= tau[i] for i in parts[a][1]} for a in ARMS}
        pr = res["projects"][proj] = {"floor": len(floor), "floor_misses": sum(Y[i] == -1 for i in floor),
                                      "allright": len(allright), "floor_nof": len(nof)}
        say_(f"\n=== {name}: PANEL3 floor {len(floor)} of {len(ids)} ({pr['floor_misses']} misses), all three right "
             f"{len(allright)}, needs_other_file defects on the floor {len(nof)}")
        for a in ARMS:
            have = [i for i in ids if i in arms_r[a]]
            r = arms_r[a]
            fl = [i for i in floor if i in dec[a]]
            res_k = sum(dec[a][i] == (Y[i] == 1) for i in fl)
            fn = [i for i in fl if i in nof]
            res_n = sum(dec[a][i] == (Y[i] == 1) for i in fn)
            ar = [i for i in allright if i in dec[a]]
            dmg = sum(dec[a][i] != (Y[i] == 1) for i in ar)
            pool["floor"][a][0] += res_k; pool["floor"][a][1] += len(fl)
            pool["floor_nof"][a][0] += res_n; pool["floor_nof"][a][1] += len(fn)
            pool["damage"][a][0] += dmg; pool["damage"][a][1] += len(ar)
            pool["noseat_floor"][a] += len(floor) - len(fl)
            own = [i for i in have if a != "ONE" or i in one_calls]
            m = {"n": len(have), "auc": auc_of(r, own, Y), "auc_v0_same": auc_of(v0, own, Y),
                 "dprime": SP.dprime(D, r, own), "rho_v0": SP.wcorr(D, r, v0, own),
                 "rho_lambda": SP.wcorr(D, r, lam_oof, own), "rescue": [res_k, len(fl)], "rescue_nof": [res_n, len(fn)],
                 "damage": [dmg, len(ar)], "error": sum(dec[a][i] != (Y[i] == 1) for i in dec[a]) / len(dec[a])}
            pr[a] = m
            say_(f"  {a:<4} n {m['n']:3d}; AUC {m['auc']:.3f} (V0 on the same changes {m['auc_v0_same']:.3f}); d' "
                 f"{m['dprime']:.3f}; within-class corr. with V0 {m['rho_v0']:+.2f}, with lambda {m['rho_lambda']:+.2f}; "
                 f"error {m['error']:.3f}; rescue {res_k}/{len(fl)} (no seat on {len(floor) - len(fl)}), on needs_other_"
                 f"file {res_n}/{len(fn)}; damage {dmg}/{len(ar)}")
        # Brown-Kuncheva on the changes with both cross-file seats
        both = [i for i in ids if i in dec["USE"] and i in dec["DEF"]]
        bdec = {i: seat_ev["BOUNDARY"][i] >= tau[i] for i in ids}
        for tri, members in (("evidence", (bdec, dec["USE"], dec["DEF"])),
                             ("persona", tuple({i: seat_ev[s][i] >= tau[i] for i in ids} for s in P3))):
            for i in both:
                w_ = [m_[i] != (Y[i] == 1) for m_ in members]
                pool["bk"][tri].append((proj, Y[i] == -1, w_))
        # E, ONE, PANEL3, B decisions
        for i in ids:
            pool["def"].append((proj, i, Y[i] == -1))
        res["projects"][proj]["_parts"] = (ids, lam_k, lam_oof, fold_of, parts, tau)
    # ---------------------------------------------------------------- E with w fitted per fold, pooled
    dec_E, dec_one, dec_p3, dec_b = {}, {}, {}, {}
    for k in range(10):
        train, test = [], []
        for proj in NAME:
            ids, lam_k, lam_oof, fold_of, parts, tau = res["projects"][proj]["_parts"]
            D = H.PROJ[NAME[proj]]

            def cover(i, kk):
                ev = [-parts[a][0][kk][i] for a in ("USE", "DEF") if i in parts[a][0][kk]]
                return max(ev) if ev else 0.0
            for i in ids:
                if fold_of[i] != k:
                    train.append((lam_k[k][i] - tau[i], cover(i, k), D["Y"][i]))
                else:
                    test.append((proj, i, lam_oof[i] - tau[i], cover(i, k)))
        w = fit_w(train)
        pool["w"].append(w)
        for proj, i, off, c in test:
            dec_E[(proj, i)] = off - w * c >= 0
            dec_p3[(proj, i)] = off >= 0
    for proj in NAME:
        ids, lam_k, lam_oof, fold_of, parts, tau = res["projects"][proj]["_parts"]
        D = H.PROJ[NAME[proj]]
        for i in ids:
            dec_one[(proj, i)] = parts["ONE"][1][i] >= tau[i]
        del res["projects"][proj]["_parts"]
    keys = [(p, i) for p, i, _ in pool["def"]]
    defective = [d for _, _, d in pool["def"]]
    right = {a: [dd[k_] == (not y) for k_, y in zip(keys, defective)]
             for a, dd in (("E", dec_E), ("ONE", dec_one), ("PANEL3", dec_p3))}
    P = res["pooled"]
    for a in ("E", "ONE", "PANEL3"):
        P["ba_" + a] = ba(right[a], defective)
    for a, b in (("E", "ONE"), ("E", "PANEL3")):
        x = sum(1 for r1, r2 in zip(right[a], right[b]) if r1 and not r2)
        y = sum(1 for r1, r2 in zip(right[a], right[b]) if r2 and not r1)
        P[f"mcnemar_{a}_{b}"] = [x, y, mcnemar(x, y)]
    P["w"] = pool["w"]
    for a in ARMS:
        k_, n_ = pool["floor"][a]
        P[a] = {"rescue": [k_, n_], "rescue_rate": k_ / n_ if n_ else float("nan"),
                "rescue_ci": clopper_pearson(k_, n_) if n_ else (float("nan"), float("nan")),
                "rescue_nof": pool["floor_nof"][a], "damage": pool["damage"][a], "noseat_floor": pool["noseat_floor"][a]}
    # pooled AUC on the union (the evidence scale is per project, so the AUC is of r, which is comparable)
    for tri, rows_ in pool["bk"].items():
        if not rows_:
            continue
        n = len(rows_)
        e_avg = statistics.fmean(sum(w_) / 3 for _, _, w_ in rows_)
        maj_wrong = [sum(w_) >= 2 for _, _, w_ in rows_]
        good = sum(sum(w_) / 3 for (_, _, w_), mw in zip(rows_, maj_wrong) if not mw) / n
        bad = sum(1 - sum(w_) / 3 for (_, _, w_), mw in zip(rows_, maj_wrong) if mw) / n
        allw = sum(all(w_) for _, _, w_ in rows_) / n
        pe = [sum(w_[j] for _, _, w_ in rows_) / n for j in range(3)]
        P["bk_" + tri] = {"n": n, "e_avg": e_avg, "good": good, "bad": bad, "maj_error": sum(maj_wrong) / n,
                          "all_wrong": allw, "independent": pe[0] * pe[1] * pe[2], "seat_errors": pe}
    if verbose:
        say(f"\n=== pooled ({len(keys)} changes)")
        for a in ARMS:
            q = P[a]
            say(f"  {a:<4} rescue on the PANEL3 floor {q['rescue'][0]}/{q['rescue'][1]} = {q['rescue_rate']:.2f} "
                f"[95% {q['rescue_ci'][0]:.2f}, {q['rescue_ci'][1]:.2f}] (no seat on {q['noseat_floor']}); on "
                f"needs_other_file {q['rescue_nof'][0]}/{q['rescue_nof'][1]}; damage {q['damage'][0]}/{q['damage'][1]}"
                f" = {q['damage'][0] / max(1, q['damage'][1]):.2f}")
        for tri in ("evidence", "persona"):
            if "bk_" + tri in P:
                b = P["bk_" + tri]
                say(f"  {tri:<8} triple on the {b['n']} changes with both seats: seat errors "
                    f"{' / '.join(f'{e:.3f}' for e in b['seat_errors'])}; all three wrong {b['all_wrong']:.3f} "
                    f"(independent {b['independent']:.3f}); majority error {b['maj_error']:.3f} = mean seat error "
                    f"{b['e_avg']:.3f} - good diversity {b['good']:.3f} + bad diversity {b['bad']:.3f}")
        say(f"  BA: E {100 * P['ba_E']:.1f}%, ONE {100 * P['ba_ONE']:.1f}%, PANEL3 {100 * P['ba_PANEL3']:.1f}%; w per fold "
            f"{min(P['w']):.2f}-{max(P['w']):.2f} (mean {statistics.fmean(P['w']):.2f})")
        for a, b in (("E", "ONE"), ("E", "PANEL3")):
            x, y, p = P[f"mcnemar_{a}_{b}"]
            say(f"  {a} vs {b}: right only in {a} {x}, only in {b} {y}, exact McNemar p {p:.3g}")
    return res


def go_a(res, amended):
    P = res["pooled"]
    seat_ok = {}
    for a in ("USE", "DEF"):
        q = P[a]
        ok = q["rescue"][1] > 0 and q["rescue_rate"] >= 0.30 and q["rescue_ci"][0] > 0.10
        if amended:
            ok = ok and pooled_auc(res, a) >= 0.60
        seat_ok[a] = ok
    return (any(seat_ok.values()) and P["ba_E"] >= P["ba_ONE"]), seat_ok


def pooled_auc(res, a):
    """Mean over the three projects of the arm's AUC (on its own changes; ONE on the changes with a ONE call)."""
    return statistics.fmean(res["projects"][p][a]["auc"] for p in NAME)


# ------------------------------------------------------------------------------------------------ probe B
def load_b():
    return [json.loads(l) for l in (HERE / "b_inputs.jsonl").open(encoding="utf-8") if json.loads(l)["op"]]


def score_b(mut_r, label, verbose=True, rows=None):
    """mut_r: {id: r of the mutant}. Returns the measures on the slice changes with a mutant answer."""
    rows = rows if rows is not None else load_b()
    rows = [r for r in rows if r["id"] in mut_r]
    v0 = {}
    for proj, name in NAME.items():
        D = H.PROJ[name]
        for r in rows:
            if r["project"] == proj:
                v0[r["id"]] = D["R"]["BOUNDARY"][r["id"]]
    delta = {r["id"]: v0[r["id"]] - mut_r[r["id"]] for r in rows}      # REJECT log-odds = -r
    e = {r["id"]: 1 if r["miss"] else 0 for r in rows}
    ids = [r["id"] for r in rows]
    misses = [i for i in ids if e[i]]
    others = [i for i in ids if not e[i]]
    auroc = H.auc({i: -delta[i] for i in ids}, misses, others) if misses and others else float("nan")
    margin = {r["id"]: abs(r["margin"]) for r in rows}
    y = [e[i] for i in ids]
    b0, l0 = logistic([[1.0, margin[i]] for i in ids], y)
    if statistics.pvariance([delta[i] for i in ids]) > 0:
        b1, l1 = logistic([[1.0, margin[i], delta[i]] for i in ids], y)
    else:
        b1, l1 = b0 + [0.0], l0
    lr = 2 * (l1 - l0)
    p = chi2_1_sf(lr)
    med = statistics.median(delta[i] for i in ids)
    lo = [i for i in ids if delta[i] < med]; hi = [i for i in ids if delta[i] >= med]
    m = {"n": len(ids), "misses": len(misses), "auroc": auroc, "lr": lr, "p": p, "coef_delta": b1[-1],
         "median_delta": med, "miss_below": [sum(e[i] for i in lo), len(lo)], "miss_above": [sum(e[i] for i in hi), len(hi)],
         "mean_delta_miss": statistics.fmean(delta[i] for i in misses) if misses else float("nan"),
         "mean_delta_other": statistics.fmean(delta[i] for i in others) if others else float("nan"),
         "share_toward_reject": sum(delta[i] > 0 for i in ids) / len(ids)}
    m["go"] = m["p"] < 0.05 and m["auroc"] >= 0.60
    if verbose:
        say(f"  {label}: {m['n']} mutants ({m['misses']} misses); AUROC of -Delta for misses {m['auroc']:.3f}; LR "
            f"{m['lr']:.2f}, p {m['p']:.3g} (Delta coefficient {m['coef_delta']:+.2f}); miss rate with Delta below its "
            f"median ({m['median_delta']:+.2f}) {m['miss_below'][0]}/{m['miss_below'][1]}, at or above "
            f"{m['miss_above'][0]}/{m['miss_above'][1]}; mean Delta misses {m['mean_delta_miss']:+.2f}, others "
            f"{m['mean_delta_other']:+.2f}; moved toward REJECT {100 * m['share_toward_reject']:.0f}% -> "
            f"{'GO' if m['go'] else 'no go'}")
    return m, delta


# ------------------------------------------------------------------------------------------------ main
def v0_arms(copy_one=True):
    rows = load_a()
    v0 = {}
    for proj, name in NAME.items():
        D = H.PROJ[name]
        v0.update({r["id"]: D["R"]["BOUNDARY"][r["id"]] for r in rows if r["project"] == proj})
    use = {r["id"]: v0[r["id"]] for r in rows if r["USE"]}
    dfn = {r["id"]: v0[r["id"]] for r in rows if r["DEF"]}
    return rows, v0, use, dfn


def dry():
    rows, v0, use_ids, def_ids = v0_arms()
    Y = {}
    for proj, name in NAME.items():
        Y.update({i: H.PROJ[name]["Y"][i] for i in H.PROJ[name]["ids"]})
    one = dict(v0)
    say("=== Probe A dry runs (no call; USE and DEF where the seat exists, ONE := V0)")
    say("\n-- 1. USE := DEF := ONE := V0 (the required dry run)")
    res = score_a({"USE": dict(use_ids), "DEF": dict(def_ids), "ONE": one}, "V0")
    g0, s0 = go_a(res, False); g1, s1 = go_a(res, True)
    say(f"  -> as written: {'GO' if g0 else 'no go'} {s0}; amended: {'GO' if g1 else 'no go'} {s1}")
    for label, make in (("2. pure noise: USE, DEF := N(0, 1), independent of everything",
                         lambda rng: {i: rng.gauss(0, 1) for i in use_ids}),
                        ("3. planted, informative and independent: USE, DEF := N(0, 1) + 0.37 y (AUC about 0.70)",
                         lambda rng: {i: rng.gauss(0, 1) + 0.37 * Y[i] for i in use_ids})):
        say(f"\n-- {label}; 100 draws")
        passes = [0, 0]
        for d in range(100):
            rng = random.Random(1000 + d)
            u = make(rng)
            rng2 = random.Random(5000 + d)
            dd = {i: (rng2.gauss(0, 1) + (0.37 * Y[i] if label.startswith("3") else 0.0)) for i in def_ids}
            res = score_a({"USE": u, "DEF": dd, "ONE": one}, "dry", verbose=(d == 0))
            passes[0] += go_a(res, False)[0]; passes[1] += go_a(res, True)[0]
        say(f"  -> passes the rule as written in {passes[0]} of 100 draws; the amended rule in {passes[1]} of 100")
    say("\n=== Probe B dry runs (no call)")
    rowsb = load_b()
    v0b = {}
    for proj, name in NAME.items():
        v0b.update({r["id"]: H.PROJ[name]["R"]["BOUNDARY"][r["id"]] for r in rowsb if r["project"] == proj})
    score_b(dict(v0b), "mutant := V0 (copy; the required dry run)")
    score_b({r["id"]: v0b[r["id"]] + 0.5 * (1 if r["miss"] else 0) for r in rowsb},
            "planted: mutant r := V0 r + 0.5 e (Delta = -0.5 on the misses)")
    for label, shift in (("noise: Delta := N(1, 1), independent of everything", 0.0),
                         ("planted amid noise: Delta := N(1, 1) - 0.5 e", 0.5),
                         ("planted amid noise: Delta := N(1, 1) - 1.0 e", 1.0)):
        g = 0
        for d in range(100):
            rng = random.Random(7000 + d)
            g += score_b({r["id"]: v0b[r["id"]] - (rng.gauss(1, 1) - shift * (1 if r["miss"] else 0)) for r in rowsb},
                         label, verbose=False)[0]["go"]
        say(f"  {label}: passes in {g} of 100 draws")
    (HERE / "dry.log").write_text("\n".join(out) + "\n", encoding="utf-8")


def lr_with_projects(rows, mut_r):
    """Descriptive: the likelihood-ratio test with project indicators in both models."""
    v0 = {r["id"]: H.PROJ[NAME[r["project"]]]["R"]["BOUNDARY"][r["id"]] for r in rows}
    rows = [r for r in rows if r["id"] in mut_r]
    X0 = [[1.0, abs(r["margin"]), float(r["project"] == "ddb"), float(r["project"] == "pp")] for r in rows]
    X1 = [x + [v0[r["id"]] - mut_r[r["id"]]] for x, r in zip(X0, rows)]
    y = [1 if r["miss"] else 0 for r in rows]
    l0, l1 = logistic(X0, y)[1], logistic(X1, y)[1]
    return 2 * (l1 - l0), chi2_1_sf(2 * (l1 - l0))


def score_real(path):
    ans = {}
    for l in Path(path).open(encoding="utf-8"):
        a = json.loads(l)
        ans[(a["id"], a["view"])] = r_of(a["p_reject"])
    rows, v0, _, _ = v0_arms()
    arms = {"USE": {}, "DEF": {}, "ONE": {}}
    missing = {v: 0 for v in ("USE", "DEF", "ONE", "MUT")}
    for r in rows:
        for v in ("USE", "DEF"):
            if r[v]:
                if (r["id"], v) in ans:
                    arms[v][r["id"]] = ans[(r["id"], v)]
                else:
                    missing[v] += 1
        if r["ONE"]:
            if (r["id"], "ONE") in ans:
                arms["ONE"][r["id"]] = ans[(r["id"], "ONE")]
            else:
                missing["ONE"] += 1
                arms["ONE"][r["id"]] = v0[r["id"]]
        else:
            arms["ONE"][r["id"]] = v0[r["id"]]
    say("=== Probe A: other-file evidence seats (answers: " + Path(path).name + ")")
    say(f"missing answers (a seat without its answer counts as no seat; ONE keeps V0): {missing}")
    one_calls = {r["id"] for r in rows if r["ONE"] and (r["id"], "ONE") in ans}
    res = score_a(arms, "real", one_calls=one_calls)
    for a in ("USE", "DEF", "ONE"):
        say(f"  {a}: mean AUC over the projects {pooled_auc(res, a):.3f} (V0 on the same changes "
            f"{statistics.fmean(res['projects'][p][a]['auc_v0_same'] for p in NAME):.3f})")
    g0, s0 = go_a(res, False)
    g1, s1 = go_a(res, True)
    say(f"Go rule A as written: {'GO' if g0 else 'NO GO'} (seats meeting the rescue clause: {s0}); "
        f"E {100 * res['pooled']['ba_E']:.1f}% vs ONE {100 * res['pooled']['ba_ONE']:.1f}%")
    say(f"Go rule A amended (the deciding one): {'GO' if g1 else 'NO GO'} (seats meeting rescue and AUC >= 0.60: {s1})")
    # positive control on the measured answers: the same seats with a planted class signal must pass
    Y = {}
    for proj, name in NAME.items():
        Y.update({i: H.PROJ[name]["Y"][i] for i in H.PROJ[name]["ids"]})
    planted = {"USE": {i: x + 1.0 * Y[i] for i, x in arms["USE"].items()},
               "DEF": {i: x + 1.0 * Y[i] for i, x in arms["DEF"].items()}, "ONE": arms["ONE"]}
    resp = score_a(planted, "planted", verbose=False, one_calls=one_calls)
    copy = {"USE": {i: v0[i] for i in arms["USE"]}, "DEF": {i: v0[i] for i in arms["DEF"]}, "ONE": arms["ONE"]}
    resc = score_a(copy, "copy", verbose=False, one_calls=one_calls)
    cp, cc = go_a(resp, True)[0], go_a(resc, True)[0]
    say(f"Positive control A (amended rule, measured answers): USE and DEF + 1.0 y -> {'GO' if cp else 'no go'} "
        f"(rescue {resp['pooled']['USE']['rescue_rate']:.2f} / {resp['pooled']['DEF']['rescue_rate']:.2f}, AUC "
        f"{pooled_auc(resp, 'USE'):.3f} / {pooled_auc(resp, 'DEF'):.3f}); USE and DEF := V0 -> "
        f"{'GO' if cc else 'no go'} -> {'PASS' if cp and not cc else 'FAIL'}")
    out_json = {"A": {k: v for k, v in res.items()}, "A_go_as_written": g0, "A_go": g1,
                "A_control": {"planted_go": cp, "copy_go": cc}}
    # ---------------------------------------------------------------- probe B
    say("\n=== Probe B: planted-defect self-test")
    brows = load_b()
    mut = {r["id"]: ans[(r["id"], "MUT")] for r in brows if (r["id"], "MUT") in ans}
    missing["MUT"] = len(brows) - len(mut)
    say(f"mutants {len(brows)}, answered {len(mut)}")
    mb, delta = score_b(mut, "all mutants (the go rule)")
    for proj in NAME:
        score_b({i: x for i, x in mut.items() if any(r["id"] == i and r["project"] == proj for r in brows)},
                f"descriptive, {NAME[proj]}")
    score_b({i: x for i, x in mut.items() if any(r["id"] == i and r["narrow"] for r in brows)},
            "descriptive, the narrow operator reading")
    lr_p, p_p = lr_with_projects(brows, mut)
    say(f"  descriptive, with project indicators in both models: LR {lr_p:.2f}, p {p_p:.3g}")
    v0b = {r["id"]: H.PROJ[NAME[r["project"]]]["R"]["BOUNDARY"][r["id"]] for r in brows}
    mc, _ = score_b({i: v0b[i] for i in mut}, "control: mutant := V0 (must not pass)")
    mp, _ = score_b({r["id"]: v0b[r["id"]] + 0.5 * r["miss"] for r in brows if r["id"] in mut},
                    "control: mutant r := V0 r + 0.5 e (must pass)")
    mm, _ = score_b({r["id"]: mut[r["id"]] + 0.5 * r["miss"] for r in brows if r["id"] in mut},
                    "descriptive power check: the measured mutant r + 0.5 e")
    say(f"Positive control B: copy {'passes' if mc['go'] else 'does not pass'}, planted "
        f"{'passes' if mp['go'] else 'does not pass'} -> {'PASS' if mp['go'] and not mc['go'] else 'FAIL'}")
    say(f"Go rule B: LR p {mb['p']:.3g} (needs < 0.05), AUROC {mb['auroc']:.3f} (needs >= 0.60) -> "
        f"{'GO' if mb['go'] else 'NO GO'}")
    out_json["B"] = mb
    out_json["B_control"] = {"copy_go": mc["go"], "planted_go": mp["go"], "power_check": mm}
    out_json["missing"] = missing
    where = Path(path).resolve().parent          # next to the answers (a test file writes its logs beside it)
    (where / "score.log").write_text("\n".join(out) + "\n", encoding="utf-8")
    (where / "score.json").write_text(json.dumps(out_json, indent=1, default=str), encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--answers", default=str(HERE / "answers.jsonl"))
    a = ap.parse_args()
    if a.dry:
        return dry()
    score_real(a.answers)


if __name__ == "__main__":
    main()
