"""The third and the fifth note of PLAN.md: labels as people may collect them, not drawn at random. Exploratory, no model call.

    py habits.py        # habits.log and habits.json, about a minute; Python 3.9 with numpy"""
import json
import math
from concurrent.futures import ProcessPoolExecutor

import numpy as np

import with_labels as L
from with_labels import NOW, N, d, measure, pj, say, tau, y

FREE = L.no_labels(NOW)                                                   # WaRF without labels: what the labeller sees
REJECT, STOP = FREE["rej"] > 0, FREE["rh"] > 0
LATER = ~(REJECT & STOP) & (FREE["ah"] == 0)                              # MEDIUM and LOW, whatever the verdict
ALL = np.ones(N, bool)
HABITS = {"random": (ALL, ALL), "stops": (STOP, STOP), "every REJECT": (REJECT, REJECT), "stops, defects found later": (STOP, ALL),       # (clean labels from, defect labels from)
          "every REJECT, defects found later": (REJECT, ALL), "the examples of the policy": (STOP, LATER)}
LOG = "as in this repository's log"                                       # .warf/sessions.jsonl: labelled reviews of all reviews with this verdict and level; no APPROVE HIGH there, so all APPROVE
SHARE = {("APPROVE", "LOW"): 11 / 17, ("APPROVE", "MEDIUM"): 22 / 47, ("APPROVE", "HIGH"): 33 / 64, ("REJECT", "LOW"): 4 / 30, ("REJECT", "MEDIUM"): 13 / 43, ("REJECT", "HIGH"): 12 / 115}
RATE = np.zeros(N)
for (verdict, lev), share in SHARE.items():
    RATE[(REJECT == (verdict == "REJECT")) & ((FREE["low"] > 0) == (lev == "LOW")) & (((FREE["rh"] + FREE["ah"]) > 0) == (lev == "HIGH"))] = share
HABITS[LOG] = (RATE, RATE)
RULES = ("TODAY", "NEW", "LOWER", "NEW, calibrated")
WEIGHTS, KEYS = "NO LABELS, with weights", ("rej", "rh", "ah")
DOMAIN, VOTES = np.round(tau, 6), None


def votes():
    """Jev's stored votes (8,400 x 3, +1 APPROVE). The weights need them: a p(REJECT) that is printed as 0.50 does not tell its side."""
    import replay_labels as C
    change, _ = C.changes(); return np.array([[change(k)["votes"][q]["vote"] for q in ("", "locate", "check")] for k in range(N)])


def start(v):
    global VOTES
    VOTES = v


def weighted(rows, te):
    """ADR 0005 with the weights ω that these labels give each seat in its domain (Beta(1, 1), one count per label, no decay)."""
    right = VOTES[rows] == np.where(d[rows], -1, 1)[:, None]; w = np.full((len(te), 3), .5)
    for t in np.unique(DOMAIN):
        k = DOMAIN[rows] == t; w[DOMAIN[te] == t] = (1 + right[k].sum(0)) / (2 + k.sum())
    r = NOW[te]; lam = np.clip(r, w * math.log(.2 / .7), w * math.log(.8 / .3)).sum(1); return L.by_mean(r.mean(1), lam, tau[te]), w.mean()


def pick(rng, i, who):
    """Ten of the changes i: of the group `who`, or with the weights `who`."""
    return rng.choice(i[who[i]], 10, replace=False) if who.dtype == bool else rng.choice(i, 10, replace=False, p=who[i] / who[i].sum())


def older(habit):
    """The panel on Jev 1.13 and 1.14, ten labels of each class: right verdicts without labels and calibrated."""
    R, rng, seen, rej = L.Z["r_old"], np.random.default_rng(20270103), np.zeros(N), np.zeros(N); free = L.no_labels(R)["rej"]; q = free > 0
    clean, bad = {"random": (ALL, ALL), "every REJECT": (q, q), "every REJECT, defects found later": (q, ALL)}[habit]
    for _ in range(200):
        for j in range(6):
            b, c = np.flatnonzero((pj == j) & d), np.flatnonzero((pj == j) & ~d); rows = np.r_[pick(rng, b, bad), pick(rng, c, clean)]; te = np.setdiff1d(np.flatnonzero(pj == j), rows)
            seen[te] += 1; rej[te] += L.today(L.calibrate(R, rows, y[rows], R[te]), tau[te])[0]
    use = (seen > 0)[None, :].astype(float); zero = np.zeros(N); return [float(measure({"rej": r, "rh": zero, "ah": zero}, use)["verdicts"][0]) for r in (free, rej / np.maximum(seen, 1))]


def run(job):
    """Per change the mean over the draws in which it was not labelled. kind 10: ten labels of each class; else a history of 980 clean changes and 20 defects."""
    kind, habit = job; rng = np.random.default_rng([20270101, len(habit), kind]); clean, bad = HABITS.get(habit, (ALL, ALL)); names = (*RULES, WEIGHTS, *(("LEARNED",) if kind > 10 else ()))
    seen, sums, size, slopes, fitted, omega = np.zeros(N), {n: {k: np.zeros(N) for k in KEYS} for n in names}, [], [], 0, []
    projects = range(6) if kind == 10 else range(3); times = 200 if kind == 10 else 400
    for _ in range(times):
        for j in projects:
            c, b = np.flatnonzero((pj == j) & ~d), np.flatnonzero((pj == j) & d)
            if kind == 10:
                rows = np.r_[pick(rng, b, bad), pick(rng, c, clean)]
            else:
                c, b = rng.choice(c, 980, replace=False), rng.choice(b, 20, replace=False); rows = np.r_[b[bad[b]], c[clean[c]]] if clean.dtype == bool else (own := np.r_[b, c])[rng.random(1000) < clean[own]]
            te = np.setdiff1d(np.flatnonzero(pj == j), rows); bads = int(d[rows].sum()); ok = bads >= 10 and len(rows) - bads >= 10; seen[te] += 1; size.append((bads, len(rows) - bads)); fitted += ok
            held, w = weighted(rows, te); omega.append(w); got = {n: held for n in names}
            if ok:
                got.update(L.decide(NOW, rows, y[rows], te, RULES)); slopes.append([L.P.platt(NOW[rows, s], y[rows])[1] for s in range(3)])
            if "LEARNED" in names and min(size[-1]) >= 20:
                got["LEARNED"] = L.learned(L.joint(NOW, rows, y[rows], NOW[te]), tau[te])
            elif "LEARNED" in names:
                got["LEARNED"] = got["TODAY"]
            for n in names:
                rej, high = got[n][0], got[n][1]; sums[n]["rej"][te] += rej; sums[n]["rh"][te] += rej & high; sums[n]["ah"][te] += ~rej & high
    return {n: {k: v / np.maximum(seen, 1) for k, v in q.items()} for n, q in sums.items()}, seen > 0, np.mean(size, 0), np.mean(slopes, (0, 1)) if slopes else float("nan"), fitted / (times * len(projects)), float(np.mean(omega))


def line(name, x, free):
    """One rule, and whether it does no harm: right verdicts at most 0.2 fewer than without labels, HIGH at least 90% right and at least half as often."""
    ok = (x["verdicts"] >= free["verdicts"] - .2, not x["right"] < 90, x["high"] >= free["high"] / 2); right = f"{x['right']:.0f}% right" if x["high"] >= .05 else "never"
    return f"    {name:24s} verdicts right {x['verdicts']:.1f}%  HIGH {x['high']:4.1f}%, {right:9s} | stops {x['stop defects'] + x['stop clean']:3.0f}, {x['stop defects']:4.1f} of them defects | " + ("no harm" if all(ok) else "HARM: " + ", ".join(t for t, o in zip(("verdicts", "HIGH not right", "HIGH too rare"), ok) if not o)), all(ok)


def groups():
    """What Jev itself says, on average, about the changes that the labels come from."""
    say("Jev's own answers: the mean of the three seats' log-odds, as a probability of a defect (mean over the changes of a group, every project the same)")
    for name, g in (("clean, all", ~d), ("clean, any REJECT", ~d & REJECT), ("clean, stopped", ~d & STOP), ("defects, all", d), ("defects, any REJECT", d & REJECT), ("defects, stopped", d & STOP), ("defects, MEDIUM or LOW", d & LATER)):
        say(f"  {name:24s} {100 / (1 + math.exp(np.mean([NOW[g & (pj == j)].mean() for j in range(6)]))):.0f}%")


def by_hand():
    """A test by hand in a new project: HIGH verdicts on ten known defects and on ten known clean changes. How often are at least 15 of the 20 right?"""
    rng, count = np.random.default_rng(20270104), lambda p: [math.comb(10, i) * p ** i * (1 - p) ** (10 - i) for i in range(11)]
    say("\nA TEST BY HAND, HIGH verdicts on ten known defects and on ten known clean changes: how often at least 15 of the 20 are right (mean of the six projects, lowest, highest)")
    for name, share in (("Jev 1.16 as it is", 0), ("half of the answers exchanged", .5), ("all answers exchanged", 1)):
        got = []
        for _ in range(20):
            R = NOW.copy()
            for j in range(6):
                i = np.flatnonzero(pj == j); i = i[rng.random(len(i)) < share]; R[i] = NOW[rng.permutation(i)]
            f = L.no_labels(R); high = f["rh"] + f["ah"]
            got.append([np.convolve(*[count(f[k][g & (pj == j)].sum() / high[g & (pj == j)].sum()) for k, g in (("rh", d), ("ah", ~d))])[15:].sum() for j in range(6)])
        got = 100 * np.mean(got, 0); say(f"  {name:36s} {got.mean():.0f}%, {got.min():.0f} to {got.max():.0f}%")


def main():
    res, fine = {}, {}; groups()
    later = [h for h in HABITS if h != "random"] + ["every review gets its true label"]
    jobs = [(10, h) for h in HABITS] + [(1000, h) for h in later]
    with ProcessPoolExecutor(8, initializer=start, initargs=(votes(),)) as ex:
        for (kind, h), (q, seen, size, slope, fitted, omega) in zip(jobs, ex.map(run, jobs)):
            if (kind, h) == jobs[0]:
                say("\nTEN LABELS OF EACH CLASS, six projects")
            if (kind, h) == jobs[len(HABITS)]:
                say("\nAFTER 1,000 REVIEWS WITH 20 DEFECTS, the three projects with 1,000 changes of each class")
            use = seen[None, :].astype(float); free = {k: float(v[0]) for k, v in measure(FREE, use).items()}; x = {n: {k: float(v[0]) for k, v in measure(v, use).items()} for n, v in q.items()}
            say(f"\n  {h}: on average {size[0]:.0f} defects and {size[1]:.0f} clean changes labelled" + (f"; calibrated in {100 * fitted:.0f}% of the histories" if kind > 10 else "") + f"; mean slope of the calibration {slope:.2f}, mean weight ω {omega:.2f}")
            for n in ("NO LABELS", WEIGHTS, *RULES, *(("LEARNED",) if kind > 10 else ())):
                text, ok = line(n, free if n == "NO LABELS" else x[n], free); say(text); fine.setdefault(n, []).append(ok)
            res[f"{kind}, {h}"] = {"labels": size.tolist(), "slope": slope, "calibrated": fitted, "omega": omega, "NO LABELS": free, **x}
    say("\nTHE OLDER VERSIONS OF JEV (1.13, 1.14), ten labels of each class: right verdicts without labels, and calibrated as today")
    for h in ("random", "every REJECT", "every REJECT, defects found later"):
        a, b = older(h); res[f"older, {h}"] = [a, b]; say(f"  {h:36s} {a:.1f}%, {b:.1f}%")
    by_hand(); read = np.where(d, .02 / d.sum(), .98 / (~d).sum()) @ L.Z["tokens"].sum(1) / 1000
    say(f"\nPRICE of asking every seat: {read:.1f} million input tokens for 1,000 changes with 20 defects, ${read * .021:.2f} at $0.021 per million")
    say("\nNo harm under every habit and after 1,000 reviews: " + "; ".join(f"{n} {'yes' if all(v) else 'NO (' + str(sum(v)) + ' of ' + str(len(v)) + ')'}" for n, v in fine.items()))
    (L.HERE / "habits.log").write_bytes(("\n".join(L.out) + "\n").encode("utf-8")); (L.HERE / "habits.json").write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
