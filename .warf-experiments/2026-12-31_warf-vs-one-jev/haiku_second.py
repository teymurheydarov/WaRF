"""The main numbers of haiku.py again with other code: raw answers, the fits of ../2026-12-25_jev-1.16/recompute116.py, lists walked change by change, and
drawn readers instead of formulas. No model call.

    py haiku_second.py        # haiku_second.log, about 20 seconds"""
import json
import math

import numpy as np

import second as X2
from second import HERE, Q

EXP, OUT, rng = Q.EXP, [], np.random.default_rng(99)
RUNS = [{r["id"]: r for r in map(json.loads, (EXP / f).open(encoding="utf-8"))} for f in ("2026-12-08_haiku-vs-jev/haiku_answers.jsonl", "2026-12-17_haiku-seat-confirm/haiku_answers_dev.jsonl", "2026-12-24_haiku-natural-mix/haiku_answers_nat.jsonl")]


def say(s):
    OUT.append(s); print(s, flush=True)


def alone(parts, level=.9, times=30):
    """parts: per project (margin that orders, right or wrong). The largest share, the same in every project, whose decisions are at least `level` right."""
    got = np.zeros(101)
    for _ in range(times):
        walked = []
        for m, ok in parts:
            o = sorted(range(len(m)), key=lambda i, m=np.abs(np.round(m, 9)), u=rng.random(len(m)): (-m[i], u[i])); walked.append(np.r_[0, np.cumsum(ok[o])])
        got += [sum(w[int(round(s * (len(w) - 1) / 100))] for w in walked) / max(1, sum(int(round(s * (len(w) - 1) / 100)) for w in walked)) for s in range(101)]
    good = [s for s in range(2, 101) if got[s] / times >= level]; return max(good, default=0)


def logit(X, y, T):
    mu, sd = X.mean(0), X.std(0); sd[sd == 0] = 1; k = X.shape[1] + 1; w = Q.newton(np.column_stack([np.ones(len(X)), (X - mu) / sd]), y, np.zeros(k), np.r_[1e-6, np.ones(k - 1)])
    return np.column_stack([np.ones(len(T)), (T - mu) / sd]) @ w - math.log(y.mean() / (1 - y.mean()))


def main():
    D = X2.load(); names = list(D); clean = {p: x["clean"] for p, x in D.items()}
    hk = {p: np.array([(RUNS[2][i] if c else RUNS[0].get(i) or RUNS[1][i])["vote"] == "REJECT" for i, c in zip(x["id"], x["clean"])]) for p, x in D.items()}
    a, b = sum(int((hk[p] & ~clean[p]).sum()) for p in names), sum(int((hk[p] & clean[p]).sum()) for p in names); say(f"Haiku finds {a} of 4200 defects, {b} false alarms, {100 * (a + 4200 - b) / 8400:.2f}% right; REJECT right {100 * a / (a + b):.1f}%, APPROVE right {100 * (4200 - b) / (8400 - a - b):.1f}%")
    lo, hi = -.6264, .4904; free = {p: np.clip(np.column_stack([x["r"][s, "new"] for s in "BLC"]), lo, hi).sum(1) - x["tau"] for p, x in D.items()}; mean = {p: np.mean([x["r"][s, "new"] for s in "BLC"], 0) for p, x in D.items()}
    E = {p: {s: X2.evidence(x["r"][s, "new"], x["clean"], Q.folds((~x["clean"]).astype(int), 300)) for s in "BLC"} for p, x in D.items()}; arms = {"three seats, labels": {p: sum(E[p].values()) - D[p]["tau"] for p in names}, "two seats, labels": {p: E[p]["B"] + E[p]["L"] - D[p]["tau"] for p in names}, "three seats, no labels": free}
    for n, m in arms.items():
        u, v = (sum(int((((m[p] < 0) != clean[p]) == s).__and__((hk[p] != clean[p]) != s).sum()) for p in names) for s in (True, False)); say(f"{n}: {100 * sum(int(((m[p] < 0) != clean[p]).sum()) for p in names) / 8400:.2f}%, over Haiku {u} : {v}, {100 * (u - v) / 8400:+.2f}, p {Q.exact(u, v):.2g}")
    S = {"Haiku, verdict and size": lambda p: np.column_stack([hk[p], D[p]["F"][:, :5]]), "three seats and size": lambda p: np.column_stack([*(D[p]["r"][s, "new"] for s in "BLC"), D[p]["F"][:, :5]])}
    say(f"alone at 90% right: WaRF repaired {alone([(mean[p], (free[p] < 0) != clean[p]) for p in names])}%, with labels {alone([(m := arms['three seats, labels'][p], (m < 0) != clean[p]) for p in names])}%, WaRF today {alone([(free[p], (free[p] < 0) != clean[p]) for p in names])}%")
    for n, f in S.items():
        parts = []
        for p in names:
            m = logit(np.vstack([f(q) for q in names if q != p]).astype(float), np.concatenate([clean[q] for q in names if q != p]).astype(float), f(p).astype(float)) - D[p]["tau"]; parts.append((m, (m < 0) != clean[p]))
        say(f"{n}, weights from the other five projects: {100 * sum(ok.sum() for _, ok in parts) / 8400:.2f}% right, alone at 90% right {alone(parts)}%")
    R = [json.loads(l) for l in (EXP / "2026-12-18_outside-literature" / "rows.jsonl").open(encoding="utf-8")]; per = {}
    for r in R:
        q = [r["r"][s] for s in Q.S]; per.setdefault(r["project"], []).append((sum(q) / 3, (sum(min(hi, max(lo, x)) for x in q) - r["tau"] < 0) == r["defective"], (RUNS[0].get(r["id"]) or RUNS[1][r["id"]])["vote"] == ("REJECT" if r["defective"] else "APPROVE")))
    T = [tuple(map(np.array, zip(*v))) for v in per.values()]; say(f"changes of equal size, one run, no labels: WaRF of that time {100 * sum(t[1].sum() for t in T) / 8400:.2f}% right, alone at 90% right {alone([(t[0], t[1]) for t in T])}%; Haiku {100 * sum(t[2].sum() for t in T) / 8400:.2f}% right, alone {alone([(np.ones(len(t[2])), t[2]) for t in T])}%")
    s = 0.; x = rng.normal(size=2_000_000)                                # a drawn reader of Haiku's strength instead of the formula
    from statistics import NormalDist
    z = NormalDist().inv_cdf; s = z(a / 4200) - z(b / 4200); right = x + s / 2; m = np.abs(right); o = np.argsort(-m); acc = np.cumsum(right[o] > 0) / np.arange(1, len(o) + 1); say(f"a drawn reader of Haiku's strength {s:.2f}: alone at 85/90/95% right {', '.join(f'{100 * (np.where(acc[1000:] >= l)[0].max(initial=-1000) + 1000) / len(o):.0f}%' for l in (.85, .9, .95))}")
    two = [((RUNS[0].get(i) or RUNS[1][i])["vote"] == "REJECT", RUNS[2][i]["vote"] == "REJECT") for p in names for i, c in zip(D[p]["id"], clean[p]) if not c and i in RUNS[2]]; k = len(two); e1, e2 = rng.normal(size=(2, 1_000_000)); f1, f2, both = (sum(q) / k for q in ((u for u, _ in two), (v for _, v in two), (u and v for u, v in two)))
    r = min(np.arange(.5, .999, .005), key=lambda r: abs(((e1 < z(f1)) & (r * e1 + math.sqrt(1 - r * r) * e2 < z(f2))).mean() - both)); say(f"{k} defects asked twice, {sum(u != v for u, v in two)} verdicts changed; correlation {r:.2f}")
    e = rng.normal(size=(4, 1_000_000)); three = (s / 2 + math.sqrt(r) * e[0] + math.sqrt(1 - r) * e[1:].mean(0) > 0).mean(); say(f"  three identical readings of a drawn reader: {100 * three:.2f} against {100 * (s / 2 + e[0] > 0).mean():.2f}% right at the best threshold")
    spent = [RUNS[2][i] if c else RUNS[0].get(i) or RUNS[1][i] for p in names for i, c in zip(D[p]["id"], clean[p])]; say(f"Haiku writes {np.mean([q['usage']['output_tokens'] for q in spent]):.0f} tokens per review; it reads {np.median([(q['total_input'] - 900) / q['user_chars'] for q in spent]):.2f} tokens per character")
    (HERE / "haiku_second.log").write_bytes(("\n".join(OUT) + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
