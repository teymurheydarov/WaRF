"""Does the confidence rule of ADR 0005 also help once a project has labels? Stored answers only, no model call (PLAN.md).

    py with_labels.py        # with_labels.log and with_labels.json, a few minutes; Python 3.9 with numpy

Signs as in WaRF: positive is APPROVE. R: Jev's own log-odds of the seats (8,400 x 3); E: the same after a calibration on labels."""
import itertools
import json
import math
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path[:0] = [str(EXP / "2026-12-29_diff-alone"), str(EXP / "2026-12-31_level-without-labels")]
import power_alone as P  # noqa: E402  (main guarded: WaRF's Platt fit in numpy)
import scope as Y  # noqa: E402  (main guarded: yesterday's rules, for the controls only)

Z = {k: v for k, v in np.load(EXP / "2026-12-31_warf-vs-one-jev" / "data.npz").items()}
d, pj, fold, tau, NOW, y = Z["d"], Z["pj"], Z["fold"], Z["tau"], Z["r_now"], 1.0 - Z["d"]
N, TOP = len(d), math.log(99)
A, B, LN2 = math.log(.9 / .05), math.log(.1 / .95), math.log(2)
RULES = ("TODAY", "NEW", "NEW, calibrated", "LEARNED")
TENTHS, SKEW = "nine tenths", "10 defects, 190 clean"
COUNTS = {"10": (10, 10), "20": (20, 20), "50": (50, 50), "100": (100, 100), "200": (200, 200), SKEW: (10, 190)}   # labels: defects, clean
SEED = 20270101
LINES = ("rej", "rh", "ah", "low", "low_ok", "seats", "tokens")      # what is added up per change: REJECT, REJECT HIGH, APPROVE HIGH, LOW, LOW and right, cost
out, res = [], {}


def say(s=""):
    out.append(s); print(s, flush=True)


# ── the fits ────────────────────────────────────────────────────────────────
def base(t):
    """The labels' own log-odds of clean, smoothed: taken off every fit, as in WaRF."""
    return math.log((t.sum() + 1) / (len(t) - t.sum() + 1))


def calibrate(R, rows, t, r):
    """Each seat on its own, from the labelled changes `rows` with the truth t; applied to the answers r."""
    return np.column_stack([a + b * r[:, s] - base(t) for s, (a, b) in enumerate(P.platt(R[rows, s], t) for s in range(R.shape[1]))])


def joint(R, rows, t, r):
    """`--aggregate learned`: one logistic regression, every weight ~ N(0, 1), the intercept free. Λ for the answers r."""
    X, pen = np.column_stack([np.ones(len(rows)), R[rows]]), np.r_[0., np.ones(R.shape[1])]; w = np.zeros(X.shape[1])
    loss = lambda w: np.logaddexp(0, (1 - 2 * t) * (X @ w)).sum() + (pen * w * w).sum() / 2  # noqa: E731
    for _ in range(100):
        p = np.exp(-np.logaddexp(0, -X @ w)); g = X.T @ (p - t) + pen * w
        if np.abs(g).max() < 1e-8:
            return w[0] + r @ w[1:] - base(t)
        step, k, now = np.linalg.solve((X.T * (p * (1 - p))) @ X + np.diag(pen), g), 1., loss(w)
        while loss(w - k * step) > now * (1 + 1e-13):
            k /= 2
        w = w - k * step
    raise ArithmeticError("the joint fit did not converge")


# ── the rules: (REJECT?, HIGH?, LOW?, seats asked) ──────────────────────────
def today(E, t, line=1.):
    """Λ after each seat; a stop beyond A or B unless two seats contradict each other by ln 2 each; else the pool's end."""
    lam, clash, asked, high, rej = np.zeros(len(E)), None, np.full(len(E), E.shape[1]), np.zeros(len(E), bool), np.zeros(len(E), bool)
    for k in range(E.shape[1]):
        lam = lam + E[:, k]; clash = (E[:, :k + 1] >= LN2).any(1) & (E[:, :k + 1] <= -LN2).any(1)
        stop = ~high & ~clash & ((lam >= line * A) | (lam <= line * B)); high |= stop; rej[stop] = lam[stop] < 0; asked[stop] = k + 1
    rej[~high] = (lam < t)[~high]; return rej, high, ~high & (clash | (np.abs(lam - t) < LN2)), asked


def by_mean(m, lam, t):
    """ADR 0005: the verdict from Λ, the confidence from the mean m."""
    low = (np.abs(m - t) < LN2) | ((m < t) != (lam < t)); return lam < t, ~low & ((m >= A) | (m <= B)), low, np.full(len(m), 3)


def both(m, lam, t):
    """The amendment of PLAN.md: HIGH only if the mean m of Jev's own numbers and the sum of the calibrated answers are both beyond A or B."""
    rej, high, low, asked = by_mean(m, lam, t); return rej, high & ((lam >= A) | (lam <= B)), low, asked


def lower(m, E, t):
    """Its second note: the lower of two levels, of ADR 0005 from m and of ADR 0001 from Λ with every seat asked."""
    lam, clash = E.sum(1), (E >= LN2).any(1) & (E <= -LN2).any(1); rej, high, low, asked = by_mean(m, lam, t)
    low = low | clash | (np.abs(lam - t) < LN2); return rej, high & ~low & ((lam >= A) | (lam <= B)), low, asked


def learned(lam, t):
    high = (lam >= A) | (lam <= B); return lam < t, high, ~high & (np.abs(lam - t) < LN2), np.full(len(lam), 3)


def decide(R, rows, t, te, rules=RULES):
    """Every rule on the changes te, from the labelled changes `rows` with the labels t (1 = clean)."""
    r, got = R[te], {}; E = calibrate(R, rows, t, r)
    for n in rules:
        got[n] = (today(E, tau[te]) if n == "TODAY" else by_mean(r.mean(1), E.sum(1), tau[te]) if n == "NEW" else
                  by_mean(E.mean(1), E.sum(1), tau[te]) if n == "NEW, calibrated" else both(r.mean(1), E.sum(1), tau[te]) if n == "BOTH" else lower(r.mean(1), E, tau[te]) if n == "LOWER" else learned(joint(R, rows, t, r), tau[te]))
    return got


# ── label sets ──────────────────────────────────────────────────────────────
def draws(regime, times, seed=SEED):
    """(project, labelled changes, all other changes of the project)."""
    if regime == TENTHS:
        for j in range(6):
            for k in range(10):
                yield j, np.flatnonzero((pj == j) & (fold != k)), np.flatnonzero((pj == j) & (fold == k))
        return
    rng, (bad, good) = np.random.default_rng([seed, *COUNTS[regime]]), COUNTS[regime]
    for _ in range(times):
        for j in range(6):
            own = np.flatnonzero(pj == j); rows = np.concatenate([rng.choice(own[d[own]], bad, replace=False), rng.choice(own[~d[own]], good, replace=False)])
            yield j, rows, np.setdiff1d(own, rows)


def run(job):
    """Per change and rule the mean over the draws in which the change was not labelled; and the gate's stops per 1,000 in every single draw."""
    R, regime, times, rules, scramble, seed = job; rng = np.random.default_rng(7)
    seen, sums, stops = np.zeros(N), {n: np.zeros((len(LINES), N)) for n in rules}, {n: [] for n in rules}; tokens = np.cumsum(Z["tokens"], 1)
    for j, rows, te in draws(regime, times, seed):
        t = y[rows] if not scramble else rng.permutation(y[rows]); seen[te] += 1
        for n, (rej, high, low, asked) in decide(R, rows, t, te, rules).items():
            cost = tokens[te, np.minimum(asked, 3) - 1]; ok = rej == d[te]
            sums[n][:, te] += np.stack([rej, rej & high, ~rej & high, low, low & ok, asked, cost]); g = rej & high
            stops[n].append(20 * g[d[te]].mean() + 980 * g[~d[te]].mean())
    assert seen.min() > 0; return {n: dict(zip(LINES, v / seen)) for n, v in sums.items()}, stops


# ── the measures ────────────────────────────────────────────────────────────
def measure(q, c=None):
    """HIGH: share and right (half defects); the gate and APPROVE HIGH of 1,000 changes with 20 defects; right verdicts. c: weights of the changes, one row per bootstrap draw."""
    c = np.ones((1, N)) if c is None else c; D, C = c[:, d] / c[:, d].sum(1, keepdims=True), c[:, ~d] / c[:, ~d].sum(1, keepdims=True)
    rd, rc, ad, ac = D @ q["rh"][d], C @ q["rh"][~d], D @ q["ah"][d], C @ q["ah"][~d]; h = rd + rc + ad + ac
    with np.errstate(divide="ignore", invalid="ignore"):
        return {"high": 50 * h, "right": 100 * (rd + ac) / h, "right REJECT": 100 * rd / (rd + rc), "right APPROVE": 100 * ac / (ad + ac), "stop defects": 20 * rd, "stop clean": 980 * rc,
                "clean per defect": 49 * rc / rd, "pass clean": 980 * ac, "pass defects": 20 * ad, "verdicts": 50 * (D @ q["rej"][d] + C @ (1 - q["rej"][~d]))}


def weights():
    """2,000 bootstrap draws of the changes within project and class."""
    W, rng = np.zeros((2000, N)), np.random.default_rng(20270101)
    for j in range(6):
        for k in (True, False):
            g = np.flatnonzero((pj == j) & (d == k)); W[:, g] = rng.multinomial(len(g), np.full(len(g), 1 / len(g)), size=2000)
    return W


def one(q):
    return {k: float(v[0]) for k, v in measure(q).items()}


def line(name, x):
    return (f"  {name:16s} verdicts right {x['verdicts']:.1f}%  HIGH {x['high']:3.0f}%, right {x['right']:.1f}% (APPROVE {x['right APPROVE']:.0f}, REJECT {x['right REJECT']:.0f})  | of 1,000: "
            f"stops {x['stop defects'] + x['stop clean']:3.0f}, {x['stop defects']:.1f} of them defects; APPROVE HIGH {x['pass clean']:3.0f} clean, {x['pass defects']:.2f} defects")


def spread(a):
    return "{:.0f} to {:.0f}".format(*np.percentile(a, (5, 95)))


def no_labels(R):
    """The rule of ADR 0005 without labels: the verdict from the capped sum."""
    rej, high, low, _ = by_mean(R.mean(1), np.clip(R, .5 * math.log(.2 / .7), .5 * math.log(.8 / .3)).sum(1), tau); return {"rej": rej * 1., "rh": (rej & high) * 1., "ah": (~rej & high) * 1., "low": low * 1., "low_ok": (low & (rej == d)) * 1.}


def controls(ex):
    say("Controls")
    E = np.zeros((N, 3))
    for j, rows, te in draws(TENTHS, 1):
        E[te] = calibrate(NOW, rows, y[rows], NOW[te])
    a, b = today(E, tau), Y.labelled(E, tau); assert (a[0] == b[1]).all() and (a[1] == b[0]).all()
    r = Y.rates(b[0], b[1], d); x = one(no_labels(NOW)); say(f"  1. yesterday's numbers: nine tenths {100 * r[1]:.0f}%, {100 * r[2] / r[1]:.1f}% right; without labels {x['high']:.0f}%, {x['right']:.1f}% right", )
    rng, got = np.random.default_rng(5), []
    for _ in range(100):                                                      # the same draws as yesterday in scope.py, with the functions of this file
        for j in range(6):
            own = np.flatnonzero(pj == j); rows = np.concatenate([rng.choice(own[d[own] == k], 10, replace=False) for k in (0, 1)]); te = np.setdiff1d(own, rows)
            rej, high, _, _ = today(calibrate(NOW, rows, y[rows], NOW[te]), tau[te]); got.append(Y.rates(high, rej, d[te]))
    got = np.array(got); s, text = got[:, 3] + got[:, 4], (EXP / "2026-12-31_level-without-labels" / "scope.log").read_text(encoding="utf-8")
    want = (f"HIGH {100 * got.mean(0)[1]:.0f}% of the changes, {100 * got.mean(0)[2] / got.mean(0)[1]:.1f}% right", f"REJECT HIGH {spread(s)} of 1,000, {s.mean():.0f} on average", f"HIGH {100 * r[1]:.0f}% of the changes, {100 * r[2] / r[1]:.1f}% right")
    assert all(w in text for w in want), want; say(f"     ten labels, yesterday's draws: {want[0]}; {want[1]}. All three stand in scope.log")
    perfect = np.repeat(np.where(d, -TOP, TOP)[:, None], 3, 1); names = ("200", TENTHS)
    jobs = [(NOW, g, 40, RULES, True, SEED) for g in names] + [(perfect, g, 40, RULES, False, SEED) for g in names]
    for (_, g, _, _, mixed, _), (q, _) in zip(jobs, ex.map(run, jobs)):
        v = {n: one(q[n]) for n in RULES}; say(f"  {'3. labels shuffled' if mixed else '4. perfect answers'}, {g}: HIGH " + "; ".join(f"{n} {x['high']:.1f}%" + (f" ({x['right']:.0f}% right)" if x["high"] > 0 else "") for n, x in v.items()))
        assert all(v[n]["high"] < 2 for n in RULES if n != "NEW") if mixed else all(x["right"] == 100 and x["high"] > 50 for x in v.values())


def main():
    with ProcessPoolExecutor(8) as ex:
        controls(ex); W = weights(); names = ("10", "20", "50", "100", "200", TENTHS, SKEW); few = ("10", SKEW)
        got = dict(zip(names, ex.map(run, [(NOW, g, 200, RULES[:3] if g in few else RULES, False, SEED) for g in names])))
        say("\nWithout labels (ADR 0005)"); free = one(no_labels(NOW)); say(line("", free)); res["no labels"] = free; passed = {n: [] for n in RULES[1:]}
        for g in names:
            q, stops = got[g]; say(f"\nLabels: {g}" + (" of each class" if g.isdigit() else " of the project, 360 to 900 of each class" if g == TENTHS else "")); T = measure(q["TODAY"], W)
            for n in RULES:
                if n not in q:
                    say("  LEARNED          needs 20 labels of each class"); continue
                x = one(q[n]); res[f"{g}, {n}"] = x; x["stops 5-95"] = np.percentile(stops[n], (5, 95)).tolist(); say(line(n, x) + ("" if g == TENTHS else f"  | stops, 5th to 95th percentile of the draws: {spread(stops[n])}"))
                x["low"], x["low right"] = 50 * (q[n]["low"][d].mean() + q[n]["low"][~d].mean()), 100 * (q[n]["low_ok"][d].mean() + q[n]["low_ok"][~d].mean()) / (q[n]["low"][d].mean() + q[n]["low"][~d].mean())
                x["projects"] = [project(q[n], j) for j in range(6)]
                if n == "TODAY":
                    continue
                b = measure(q[n], W); gap = {k: (x[k] - res[f"{g}, TODAY"][k], *np.percentile(b[k] - T[k], (1.25, 98.75))) for k in ("right", "clean per defect", "verdicts", "high")}; x["against TODAY"] = gap
                say("                   against TODAY: HIGH right {:+.1f} [{:+.1f}, {:+.1f}]; clean changes stopped per defect {:+.1f} [{:+.1f}, {:+.1f}]; right verdicts {:+.2f} [{:+.2f}, {:+.2f}]".format(*gap["right"], *gap["clean per defect"], *gap["verdicts"]))
                points = (x["right"] >= 90 and gap["right"][0] >= 3 and gap["right"][1] > 0, gap["clean per defect"][2] < 0, x["high"] >= 16, gap["verdicts"][0] >= -.2); main_one = g in ("10", TENTHS)
                passed[n].append(all(points) if main_one else x["right"] >= 90)
                if main_one:
                    say("                   points 1 to 4: " + ", ".join("yes" if p else "NO" for p in points))
            say("  HIGH right per project (" + ", ".join(P.PROJECTS) + "): " + "; ".join(f"{n} " + " ".join(f"{v['right']:.0f}" for v in res[f"{g}, {n}"]["projects"]) for n in RULES if f"{g}, {n}" in res))
        say("\nTHE RULE OF PLAN.md"); res["passed"] = {n: [bool(v) for v in p] for n, p in passed.items()}
        for n, p in passed.items():
            say(f"  {n}: {'passes' if all(p) else 'does not pass'} ({', '.join(f'{g} ' + ('yes' if v else 'NO') for g, v in zip([g for g in names if n in got[g][0]], p))})")
        describe(ex, got)
    (HERE / "with_labels.log").write_bytes(("\n".join(out) + "\n").encode("utf-8")); (HERE / "with_labels.json").write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")


def project(q, j):
    """HIGH of one project: share, right, stops of 1,000."""
    g, h = (pj == j) & d, (pj == j) & ~d; rd, rc, ad, ac = q["rh"][g].mean(), q["rh"][h].mean(), q["ah"][g].mean(), q["ah"][h].mean()
    return {"high": 50 * (rd + rc + ad + ac), "right": 100 * (rd + ac) / max(rd + rc + ad + ac, 1e-12), "stops": 20 * rd + 980 * rc}


def describe(ex, got):
    say("\n\nDESCRIBED ONLY\n\nThe cause: HIGH by the number of seats (mean over the choices of seats), nine tenths labelled")
    for k in (1, 2, 3):
        rows = []
        for s in itertools.combinations(range(3), k):
            E = np.zeros((N, k))
            for j, lab, te in draws(TENTHS, 1):
                E[te] = calibrate(NOW[:, s], lab, y[lab], NOW[te][:, s])
            rows.append([one(as_rates(f)) for f in (today(E, tau), by_mean(E.mean(1), E.sum(1), tau))])
        m = [[np.mean([r[i][key] for r in rows]) for key in ("high", "right")] for i in (0, 1)]; res[f"seats {k}"] = m
        say(f"  {k}: the sum (TODAY) {m[0][0]:.0f}% of the changes, {m[0][1]:.1f}% right; the mean {m[1][0]:.0f}%, {m[1][1]:.1f}% right")
    say("\nIs it only a stricter line? TODAY with A and B moved until it says HIGH as often as NEW")
    for g in ("10", TENTHS):
        aim, lo, hi = res[f"{g}, NEW"]["high"], 1., 4.
        for _ in range(18):
            mid = (lo + hi) / 2; q = moved(g, mid); lo, hi = (mid, hi) if one(q)["high"] > aim else (lo, mid)
        x = one(moved(g, hi)); res[f"moved, {g}"] = {"line": hi, **x}; say(f"  {g}: lines {hi:.2f} times as far"); say(line("TODAY, moved", x)); say(line("NEW", res[f"{g}, NEW"]))
    say("\nHow much hangs on the draws? 10 labels of each class, HIGH right with two other sets of 200 draws")
    for k, (q, _) in zip((1, 2), ex.map(run, [(NOW, "10", 200, RULES[:3], False, k) for k in (1, 2)])):
        say(f"  set {k}: " + "; ".join(f"{n} {one(q[n])['right']:.1f}%" for n in RULES[:3]))
    say("\nThe three levels: share of the changes, right")
    for g in ("10", TENTHS):
        for n in RULES[:3]:
            x = res[f"{g}, {n}"]; mid = 100 - x["low"] - x["high"]; ok = (100 * x["verdicts"] - x["low"] * x["low right"] - x["high"] * x["right"]) / mid
            say(f"  {g:12s} {n:16s} LOW {x['low']:.0f}%, {x['low right']:.0f}%; MEDIUM {mid:.0f}%, {ok:.0f}%; HIGH {x['high']:.0f}%, {x['right']:.0f}%")
    say("\nPrice: input tokens with today's early stop, in % of asking every seat (seats asked on average)")
    for g in ("10", TENTHS):
        q = got[g][0]["TODAY"]; w = np.where(d, .02 / d.sum(), .98 / (~d).sum()); say(f"  {g}: {100 * (w @ q['tokens']) / (w @ Z['tokens'].sum(1)):.0f}% ({w @ q['seats']:.2f} seats) at 2% defects")
    say("\nOther answers by the same rules. HIGH: share of the changes, right | stops of 1,000, defects among them")
    rng = np.random.default_rng(1); mix = np.arange(N)
    for j in range(6):
        i = np.flatnonzero(pj == j); mix[i] = rng.permutation(i)
    cases = {"Jev 1.16 as it is": NOW, "older Jev (1.13, 1.14)": Z["r_old"], "shifted by -1 (too strict)": np.clip(NOW - 1, -TOP, TOP), "shifted by +1 (too lenient)": np.clip(NOW + 1, -TOP, TOP),
             "stretched by 1.5 (too sure)": np.clip(1.5 * NOW, -TOP, TOP), "another change's answers": NOW[mix]}
    regimes = ("10", "50", TENTHS); jobs = [(R, g, 60, RULES[:3], False, SEED) for R in cases.values() for g in regimes]; runs = iter(ex.map(run, jobs))
    for name, R in cases.items():
        x = one(no_labels(R)); say(f"  {name}\n    no labels     NEW {x['high']:.0f}%, {x['right']:.0f}% | {x['stop defects'] + x['stop clean']:.0f}, {x['stop defects']:.1f}"); res[f"{name}, no labels"] = x
        for g in regimes:
            q, _ = next(runs); v = {n: one(q[n]) for n in RULES[:3]}; res[f"{name}, {g}"] = v
            say(f"    {g:12s}  " + "; ".join(f"{n} {x['high']:.0f}%, {x['right']:.0f}% | {x['stop defects'] + x['stop clean']:.0f}, {x['stop defects']:.1f}" for n, x in v.items()))


def as_rates(f):
    rej, high, low, asked = f; return {"rej": rej * 1., "rh": (rej & high) * 1., "ah": (~rej & high) * 1., "low": low * 1., "low_ok": (low & (rej == d)) * 1.}


def moved(g, c, cache={}):  # noqa: B006
    """TODAY with the lines c times as far out; the fits of a regime are kept."""
    if g not in cache:
        cache[g] = [(te, calibrate(NOW, rows, y[rows], NOW[te])) for _, rows, te in draws(g, 40)]
    seen, q = np.zeros(N), {k: np.zeros(N) for k in ("rej", "rh", "ah", "low", "low_ok")}
    for te, E in cache[g]:
        rej, high, low, _ = today(E, tau[te], c); seen[te] += 1
        for k, v in (("rej", rej), ("rh", rej & high), ("ah", ~rej & high), ("low", low)):
            q[k][te] += v
    return {k: v / seen for k, v in q.items()}


if __name__ == "__main__":
    main()
