"""Where may the level come from the seats' full log-odds? Stored answers only, no model call (README.md).

    py scope.py        # scope.log, a few seconds"""
import itertools
import json
import math
import re
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
Z = np.load(EXP / "2026-12-31_warf-vs-one-jev" / "data.npz")
A, B, LN2, STEP = math.log(18), math.log(.1 / .95), math.log(2), (math.log(.2 / .7), math.log(.8 / .3))   # warf/engine.py
SEATS, PERSONAS, out = ("BOUNDARY", "LOCATE", "CHECKLIST"), ("SKEPTIC", "ADVOCATE", "AUDITOR", "TEST-FOCUSED", "BOUNDARY"), []


def say(s=""):
    out.append(s); print(s, flush=True)


def capped(r, omega=.5):
    return np.clip(r, omega * STEP[0], omega * STEP[1])


def level(m, margin, tau):
    """HIGH and LOW by the mean m of the full log-odds; margin is Λ - τ, whose sign is the verdict."""
    side = (m - tau < 0) == (margin < 0); high = side & ((m >= A) | (m <= B)); return high, ~high & (~side | (np.abs(m - tau) < LN2))


def row(name, m, margin, tau, d, pj=None):
    """Shares and right decisions with half defects, whatever the set's own mix."""
    high, low = level(m, margin, tau); rej = margin < 0; w = np.where(d, .5 / d.sum(), .5 / (~d).sum())
    part = lambda g: (100 * w[g].sum(), 100 * w[g & (rej == d)].sum() / w[g].sum() if g.any() else float("nan"))  # noqa: E731
    each = "" if pj is None else "  projects " + " ".join(f"{part(high & (pj == j))[1]:.0f}" for j in range(6))
    q = [1000 * (.02 * (g & high)[d].mean() if k else .98 * (g & high)[~d].mean()) for g, k in ((rej, 1), (rej, 0), (~rej, 0), (~rej, 1))]
    say(f"  {name:44s} HIGH {part(high)[0]:3.0f}% ({part(high)[1]:.0f}% right: APPROVE {part(high & ~rej)[1]:.0f}, REJECT {part(high & rej)[1]:.0f})  MEDIUM {part(~high & ~low)[0]:.0f}% ({part(~high & ~low)[1]:.0f})  "
        f"LOW {part(low)[0]:.0f}% ({part(low)[1]:.0f}){each}  | per 1,000: REJECT {q[0]:.1f} defects, {q[1]:.0f} clean; APPROVE {q[2]:.0f} clean, {q[3]:.2f} defects")


def labelled(E, tau):
    """HIGH and REJECT of calibrated seats, as in the code: Λ after each seat, no stop while two seats disagree, then the pool's end."""
    high, rej, done = (np.zeros(len(E), bool) for _ in range(3))
    for k in (1, 2, 3):
        e = E[:, :k]; lam = e.sum(1); hit = ~done & ~((e >= LN2).any(1) & (e <= -LN2).any(1)) & ((lam >= A) | (lam <= B)); rej[hit] = lam[hit] < 0; high |= hit; done |= hit
    rej[~done] = (E.sum(1) < tau)[~done]; return high, rej


def rates(high, rej, d):
    """Shares of right verdicts, of HIGH and of right HIGH ones with half defects; REJECT HIGH and APPROVE HIGH per 1,000 changes with 20 defects."""
    part = lambda g: (g[d].mean() + g[~d].mean()) / 2; ok = rej == d  # noqa: E731
    return np.array([part(ok), part(high), part(high & ok), 20 * (high & rej)[d].mean(), 980 * (high & rej)[~d].mean(), 980 * (high & ~rej)[~d].mean(), 20 * (high & ~rej)[d].mean()])


def rated(r):
    return f"verdicts right {100 * r[0]:.1f}%, HIGH {100 * r[1]:.0f}% of the changes, {100 * r[2] / r[1]:.1f}% right  | per 1,000: REJECT {r[3]:.1f} defects, {r[4]:.0f} clean; APPROVE {r[5]:.0f} clean, {r[6]:.2f} defects"


def main():
    d, pj, tau = Z["d"], Z["pj"], Z["tau"]; new, old = Z["r_now"], Z["r_old"]
    say("8,400 changes, half defects. Verdict from the capped sum, level from the mean of the full log-odds")
    for name, R in (("Jev 1.16", new), ("older Jev (1.13 and 1.14)", old)):
        say(f"\n{name}")
        for k in (3, 2, 1):
            for s in itertools.combinations(range(3), k):
                row(" + ".join(SEATS[i] for i in s), R[:, s].mean(1), capped(R[:, s]).sum(1) - tau, tau, d, pj)
    m, margin = new.mean(1), capped(new).sum(1) - tau; high, low = level(m, margin, tau); right = (margin < 0) == d
    other, total = m - tau < 0, new.sum(1); top = (total >= A) | (total <= B); u, v = int(((other == d) & ~right).sum()), int(((other != d) & right).sum())
    say(f"\nTwo other rules, three seats on 1.16\n  verdict from the mean too: {100 * (other == d).mean():.2f}% right against {100 * right.mean():.2f}% ({u} changes better, {v} worse)"
        f"\n  HIGH from the sum of the full log-odds instead of their mean: {100 * top.mean():.0f}% of the changes, {100 * right[top].mean():.1f}% right")
    say("\nBy domain, three seats on 1.16")
    for n, t in (("LOGIC", 0.), ("SECURITY", math.log(.6 / .4)), ("PERFORMANCE", math.log(.45 / .55))):
        g = np.abs(tau - t) < 1e-6; say(f"  {n:12s} {int(g.sum())} changes, HIGH {100 * high[g].mean():.0f}%, {100 * right[g & high].mean():.1f}% right")
    against = (new >= LN2).any(1) & (new <= -LN2).any(1); say(f"\nTwo seats against each other by ln 2 each: {100 * against.mean():.1f}% of all changes, {int((high & against).sum())} of the {int(high.sum())} HIGH ones"
        f" ({100 * right[high & against].mean() if (high & against).any() else float('nan'):.0f}% right; the other HIGH ones {100 * right[high & ~against].mean():.1f}%)")
    say("\nA few labels, no calibration yet: the weight ω has grown, the evidence is still capped at ω times its vote")
    for w in (.5, .6, .65, .7, .75, .8, .9):
        lam = capped(new, w).sum(1); top = (lam >= A) | (lam <= B); ok = (lam - tau < 0) == d; h, _ = level(m, lam - tau, tau)
        say(f"  ω {w:.2f}: today's HIGH (Λ beyond A or B) {100 * top.mean():.0f}% of the changes" + (f", {100 * ok[top].mean():.0f}% right" if top.any() else "") + f"; by the mean {100 * h.mean():.0f}%, {100 * ok[h].mean():.0f}% right; Λ beyond, the mean not: {100 * (top & ~h).mean():.0f}%"
            + (f", {100 * ok[top & ~h].mean():.0f}% right" if (top & ~h).any() else ""))
    sys.path.insert(0, str(EXP / "2026-12-31_warf-vs-one-jev")); import tests as T  # noqa: E702
    assert (np.stack(T.now, 1) == new).all()
    count = [int(((pj == j) & (d == k)).sum()) for j in range(6) for k in (0, 1)]
    say("\nWith labels: every seat calibrated, HIGH from Λ as before, early stop included")
    say(f"  on nine tenths of the project, {round(.9 * min(count))} to {round(.9 * max(count))} labels of each class: " + rated(rates(*labelled(np.stack([T.evidence(c) for c in T.now], 1), tau), d)))
    rng, draws = np.random.default_rng(5), []
    for _ in range(100):
        for j in range(6):
            own = np.flatnonzero(pj == j); tr = np.concatenate([rng.choice(own[d[own] == k], 10, replace=False) for k in (0, 1)]); te = np.setdiff1d(own, tr)
            fits = [T.P.platt(new[tr, k], T.y[tr]) for k in range(3)]; draws.append(rates(*labelled(np.stack([a + b * new[te, k] for k, (a, b) in enumerate(fits)], 1), tau[te]), d[te]))
    draws = np.array(draws); stops = draws[:, 3] + draws[:, 4]; q = lambda x: "{:.0f} to {:.0f}".format(*np.percentile(x, (5, 95)))  # noqa: E731
    say("  on ten labels of each class, mean of 100 draws in each project: " + rated(draws.mean(0)))
    say(f"    from the 5th to the 95th percentile of these draws: HIGH {q(100 * draws[:, 1])}% of the changes, REJECT HIGH {q(stops)} of 1,000, {stops.mean():.0f} on average")
    say("\nFive persona seats, older Jev, 800 changes each, defects and clean ones of equal size")
    for name, f in (("RocksDB", "pooled-dev/history/sessions_LO_ctx.jsonl"), ("DuckDB", "ddb-set/sessions.jsonl"), ("PPSSPP", "pp-set/sessions.jsonl")):
        rows = {}
        for l in (EXP / f).open(encoding="utf-8"):
            s = json.loads(l); s["votes"] = [x for x in s["votes"] if x["agent"] in PERSONAS]; assert len(s["votes"]) == 5 and s["artifact"] not in rows; rows[s["artifact"]] = s
        R, L, D, G = [], [], [], []
        for s in rows.values():
            p = [min(.99, max(.01, float(re.search(r"p\(REJECT\)=([0-9.]+)", x["reasoning"])[1]))) for x in s["votes"]]; r = np.log((1 - np.array(p)) / np.array(p)); g = [x["model"] for x in s["votes"]]
            R.append(r.mean()); L.append(sum(capped(r)[[a == b for a in g]].mean() for b in set(g)) - s["tau"]); D.append(s["artifact"].endswith(":defective")); G.append(s["tau"])
        R, L, D, G = map(np.array, (R, L, D, G)); row(f"{name}, {len(R)} changes, {int(D.sum())} defects", R, L, G, D)
    say("\nLaya, one seat, labels from the later history")
    lab = {}
    for l in (EXP / "laya-sweep/labels.jsonl").open(encoding="utf-8"):
        x = json.loads(l)
        if x["label"]:
            lab[x["commit"], x["file"]] = x["label"] == "REJECT"
    P, D, G = [], [], []
    for l in (EXP / "laya-sweep/sessions.jsonl").open(encoding="utf-8"):
        s = json.loads(l); k = (s["sweep"]["commit"], s["sweep"]["file"])
        if k in lab:
            P.append(min(.99, max(.01, float(s["sweep"]["laya"]["probabilities"]["REJECT"])))); D.append(lab[k]); G.append(math.log((1 + s["theta"]) / (1 - s["theta"])))
    p, D, G = np.array(P), np.array(D), np.array(G); r = np.log((1 - p) / p); row(f"{len(p)} reviews, {int(D.sum())} defects", r, capped(r) - G, G, D)
    (HERE / "scope.log").write_bytes(("\n".join(out) + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
