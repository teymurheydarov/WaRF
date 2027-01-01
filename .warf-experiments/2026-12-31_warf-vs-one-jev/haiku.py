"""WaRF against one review by Haiku, with the first three ideas on both sides (PLAN.md, second amendment). Stored answers only, no model call.

    py haiku.py        # haiku.log, haiku.json, under a minute"""
import json
import math
import re

import numpy as np

import tests as T
from reliability import alone, cleared, curve
from tests import HERE, N, P, W, Z, ba, d, evidence, fold, free, labels, now, pair, pj, res, say, show, tau
from theory import G
import common as C  # noqa: E402  (its folder is on the path since tests)

FILES = ("2026-12-08_haiku-vs-jev/haiku_answers.jsonl", "2026-12-17_haiku-seat-confirm/haiku_answers_dev.jsonl", "2026-12-24_haiku-natural-mix/haiku_answers_nat.jsonl")
HEDGE = re.compile(r"(?:can(?:no|['’])t|could(?: not|n['’]t)|unable to) (?:confirm|verify|tell|rule|see|check|know|determine)|not (?:shown|visible)|(?:does not|doesn['’]t|do not|don['’]t) (?:show|include)|"
                   r"\b(?:may|might|could|unless|assum\w+|presumably|probably|likely|unclear)\b|should be (?:checked|verified|confirmed)|worth (?:checking|verifying|confirming)|before merg", re.I)
JEV, HAIKU_IN, HAIKU_OUT, LEVELS = 2.1e-8, 1e-7, 5e-7, (85, 90, 95)          # dollars per token, as in the earlier folders
phi, z = G.cdf, G.inv_cdf


def answers():
    """Haiku's answer to every change as it was scored on 24 December, and the second answer where a defect was asked again."""
    a, b, c = ({r["id"]: r for r in P.lines(HERE.parent / f)} for f in FILES); first = {**a, **b}; ids = Z["id"].tolist()
    return [first[i] if x else c[i] for i, x in zip(ids, d)], [(k, c[i]) for k, i in enumerate(ids) if d[k] and i in c]


def text(rows):
    """What a reply shows besides its verdict: thinking tokens, length and hedging words (the last only for the control, which they fail)."""
    return np.array([[math.log1p(r["usage"]["output_tokens_details"]["thinking_tokens"]), math.log(len(r["reply"])), math.log1p(len(HEDGE.findall(r["reply"])))] for r in rows])


def fit(X, own):
    """Margin of the joint fit: weights from the project's own labels (ten folds) or from the other five projects."""
    m, y = np.zeros(N), 1.0 - d
    for a, b in (((pj == j) & (fold != k), (pj == j) & (fold == k)) for j in range(6) for k in range(10)) if own else ((pj != j, pj == j) for j in range(6)):
        m[b] = C.fit_apply(X[a], y[a], X[b], tau[b])
    return m


def share(s, level):
    """Share decided alone at `level` percent right by a reader of strength s whose evidence is normal: the largest |x| > t with enough right decisions."""
    t = np.linspace(0, 6, 6001); r, w = np.array([phi(s / 2 - x) for x in t]), np.array([phi(-s / 2 - x) for x in t]); ok = 100 * r >= level * (r + w); return 100 * float((r + w)[ok].max()) if ok.any() else 0.


def at_haiku(m, w=None):
    """Defects that m finds when its threshold moves to Haiku's 706 false alarms, equal values in random order."""
    g = np.unique(m, return_inverse=True)[1]; up = lambda x: np.r_[0, np.cumsum(x)]  # noqa: E731
    return float(np.interp(706, up(np.bincount(g, ~d)), up(np.bincount(g, d))))


def tetrachoric(a, b, both):
    """Correlation of two normal readers who say yes with shares a and b and both say yes with share `both`."""
    x = np.linspace(-z(a), 9, 4001); lo, hi = -.99, .999
    def joint(r):  # noqa: E306
        f = np.array([G.pdf(u) * phi((r * u + z(b)) / math.sqrt(1 - r * r)) for u in x]); return float(((f[1:] + f[:-1]) / 2 * np.diff(x)).sum())
    for _ in range(40):
        mid = (lo + hi) / 2; lo, hi = (mid, hi) if joint(mid) < both else (lo, mid)
    return (lo + hi) / 2


def one_run(say):
    """The size-matched changes of 9 and 17 December: Haiku read defects and clean changes in the same run, so its text cannot tell the run instead of the defect. WaRF there: the seats of that time (Jev 1.13 and 1.14)."""
    a = {r["id"]: r for f in FILES[:2] for r in P.lines(HERE.parent / f)}; R = P.lines(HERE.parent / "2026-12-18_outside-literature" / "rows.jsonl"); own = text([a[r["id"]] for r in R])
    d, t, p = (np.array([r[k] for r in R]) for k in ("defective", "tau", "project")); v = np.array([a[r["id"]]["vote"] == "REJECT" for r in R])[:, None].astype(float); S = np.array([list(r["r"].values()) for r in R]); y = 1.0 - d; rng = np.random.default_rng(7)
    assert (int(v[d].sum()), int(v[~d].sum())) == (2609, 718)
    def other(X):  # noqa: E306
        m = np.zeros(len(R))
        for j in set(p.tolist()):
            m[p == j] = C.fit_apply(X[p != j], y[p != j], X[p == j], t[p == j])
        return m
    def surest(m):  # noqa: E306
        rank = np.zeros(len(R))
        for j in set(p.tolist()):
            g = np.where(p == j)[0]; rank[g[np.lexsort((rng.random(len(g)), -np.round(np.abs(m[g]), 9)))]] = np.arange(len(g)) / len(g)
        o = np.argsort(rank, kind="stable"); acc = 100 * np.cumsum(((m < 0) == d)[o]) / np.arange(1, len(R) + 1); return [100 * float((np.where(acc >= l)[0].max(initial=-1) + 1) / len(R)) if (acc[len(R) // 50:] >= l).any() else 0. for l in LEVELS]
    for n, X in (("Haiku, verdict", v), ("Haiku, verdict and its text", np.hstack([v, own[:, :2], own[:, :2] * v])), ("the same with the hedging words", np.hstack([v, own, own * v])), ("WaRF of that time, three seats", S)):
        m = other(X); q = surest(m); right = 100 * float(((m < 0) == d).mean()); res["one run, " + n] = {"right": right, "alone": q}; say(f"    {n:36s} right {right:.2f}%   alone {q[0]:3.0f} / {q[1]:3.0f} / {q[2]:3.0f}%")


def main():
    rows, again = answers(); rej = np.array([r["vote"] == "REJECT" for r in rows]); hk = np.where(rej, -1., 1.); assert (int(rej[d].sum()), int(rej[~d].sum())) == (2609, 706)
    rng = np.random.default_rng(20261231); one, draws = np.ones((1, N)), np.zeros((600, N), np.float32)
    for j in range(6):
        for k in (True, False):
            g = np.where((pj == j) & (d == k))[0]; draws[:, g] = rng.multinomial(len(g), np.full(len(g), 1 / len(g)), size=600)
    v, X, own = rej[:, None].astype(float), Z["F"][:, :5], text(rows); talk = np.hstack([v, own[:, :2], own[:, :2] * v]);      # not the hedging words: they fail the control below
    mean, F, L, seats = np.mean(now, 0), free(now), labels(now), np.column_stack(now)
    say(f"Haiku as it is: {ba(hk):.2f}% right; its REJECT is right in {100 * d[rej].mean():.1f}%, its APPROVE in {100 * (~d)[~rej].mean():.1f}% of the cases (half of the set are defects)")
    by = [(n, 100 * d[rej & (pj == j)].mean(), 100 * (~d)[~rej & (pj == j)].mean()) for j, n in enumerate(P.PROJECTS)]; say("  by project, REJECT / APPROVE right: " + ", ".join(f"{n} {a:.0f}/{b:.0f}" for n, a, b in by))
    res["haiku"] = {"ba": ba(hk), "reject right": 100 * float(d[rej].mean()), "approve right": 100 * float((~d)[~rej].mean())}

    say("\ncontrols")
    noise = rng.normal(size=(N, 1)); q = pair(fit(np.hstack([v, noise]), True), fit(v, True)); say(f"  a column of noise beside the verdict: {show(q)}"); assert abs(q["gain"]) < .5
    r = alone(curve(rng.permutation(mean), F, one), 90)[0]; p = alone(curve(np.where(d, -1., 1.), np.where(d, -1., 1.), one), 90)[0]; say(f"  random order {r:.0f}%, perfect order {p:.0f}%"); assert r == 0 and p == 100
    k = np.array([i for i, _ in again]); two = text([r for _, r in again]); x = two - own[k]; e = x.mean(0) / (x.std(0) / math.sqrt(len(k))); say(f"  {len(k)} defects asked twice, second minus first: thinking {x[:, 0].mean():+.3f} (z {e[0]:+.1f}), length {x[:, 1].mean():+.3f} (z {e[1]:+.1f}), hedging words {x[:, 2].mean():+.3f} (z {e[2]:+.1f}); "
                                                                                                       f"clean minus defects in the set: {(own[~d].mean(0) - own[d].mean(0)).round(3).tolist()}")
    assert (np.abs(e[:2]) < 1.96).all() and abs(e[2]) > 1.96
    res["second run"] = {"shift": x.mean(0).tolist(), "z": e.tolist(), "clean minus defects": (own[~d].mean(0) - own[d].mean(0)).tolist()}

    say("\n1. share of the changes decided alone at 85, 90 and 95% right; difference to WaRF with its 95% interval; last: unread at a loss of 5% of the defects, 2% defects")
    arms = {"no labels of the project": {"WaRF, level repaired": (mean, F), "WaRF today": (F, F), "Haiku as it is": (hk, hk), "BOUNDARY (Haiku's question to Jev)": (now[0], now[0])},
            "weights from the other projects": {"WaRF, three seats": (fit(seats, False),) * 2, "Haiku, verdict and its text": (fit(talk, False),) * 2, "Haiku, verdict and size": (fit(np.hstack([v, X]), False),) * 2, "Haiku, verdict, text and size": (fit(np.hstack([talk, X]), False),) * 2,
                                                "WaRF, three seats and size": (fit(np.hstack([seats, X]), False),) * 2, "size alone": (fit(X, False),) * 2},
            "labels of the project": {"WaRF": (L, L), "WaRF, two seats": (labels(now[:2]),) * 2, "Haiku, verdict": (evidence(np.where(rej, -1., 1.)) - tau,) * 2, "Haiku, verdict and its text": (fit(talk, True),) * 2, "Haiku, verdict and size": (fit(np.hstack([v, X]), True),) * 2,
                                      "Haiku, verdict, text and size": (fit(np.hstack([talk, X]), True),) * 2, "WaRF, three seats and size": (fit(np.hstack([seats, X]), True),) * 2}}
    keep = {}
    for kind, A in arms.items():
        say(f"  {kind}"); base = None
        for n, (order, dec) in A.items():
            c, o = curve(order, dec, draws), curve(order, dec, one); val = [float(alone(o, l)[0]) for l in LEVELS]; b = [alone(c, l) for l in LEVELS]; un = cleared(order, W, 5); base = base or b; keep[kind, n] = (order, dec)
            gap = [[a - a0] + [float(np.percentile(s - s0, x)) for x in (2.5, 97.5)] for a, a0, s, s0 in zip(val, [float(alone(curve(*next(iter(A.values())), one), l)[0]) for l in LEVELS], b, base)]
            res[f"{kind}, {n}"] = {"right": ba(dec), "alone": val, "against WaRF": gap, "unread": un}
            say(f"    {n:36s} right {ba(dec):.2f}%   alone {val[0]:3.0f} / {val[1]:3.0f} / {val[2]:3.0f}%   at 90%: {gap[1][0]:+.0f} [{gap[1][1]:+.0f}, {gap[1][2]:+.0f}]   unread {un:.1f}%")

    say("\n   control on the size-matched changes, which Haiku read in one run (weights from the other projects)"); one_run(say)
    say("\n   a Haiku that says how sure it is, estimated")
    known = {"WaRF": L, "BOUNDARY": labels([now[0]]), "LOCATE": labels([now[1]]), "CHECKLIST": labels([now[2]])}; worst = 0
    for n, m in known.items():
        s = 2 * z(ba(m) / 100); f = at_haiku(m); s2 = z(f / 4200) + z(1 - 706 / 4200); a, c = [float(alone(curve(m, m, one), l)[0]) for l in LEVELS], [share(s, l) for l in LEVELS]; worst = max(worst, abs(a[1] - c[1]) if n != "CHECKLIST" else 0)
        res["formula " + n] = {"d": s, "d at Haiku's false alarms": s2, "found there": f, "measured": a, "formula": c}; say(f"    {n:10s} strength {s:.2f}, at Haiku's 706 false alarms {s2:.2f} ({f:.0f} defects); alone at 85/90/95%: measured {a[0]:.0f}/{a[1]:.0f}/{a[2]:.0f}, formula {c[0]:.0f}/{c[1]:.0f}/{c[2]:.0f}")
    s = z(2609 / 4200) + z(1 - 706 / 4200); c = [share(s, l) for l in LEVELS]; lo, hi = np.percentile([z((w * (d & rej)).sum() / (w * d).sum()) + z(1 - (w * (~d & rej)).sum() / (w * ~d).sum()) for w in draws], [2.5, 97.5])
    res["formula Haiku"] = {"d": s, "interval": [lo, hi], "formula": c, "at the ends": [[share(q, l) for l in LEVELS] for q in (lo, hi)], "usable": bool(worst <= 5)}
    say(f"    Haiku      strength {s:.2f} [{lo:.2f}, {hi:.2f}] ({2609} defects); formula {c[0]:.0f}/{c[1]:.0f}/{c[2]:.0f}, at 90% between {share(lo, 90):.0f} and {share(hi, 90):.0f}; largest miss of the formula on WaRF, BOUNDARY, LOCATE at 90%: {worst:.1f} points, {'usable' if worst <= 5 else 'NOT usable'}")
    for n, m in (("WaRF", L), ("BOUNDARY", labels([now[0]]))):
        got = []
        for _ in range(10):
            e, a, b = rng.normal(size=N), 0., 6.
            if at_haiku(m) <= 2609: b = 0.  # noqa: E701
            for _ in range(25 if b else 0):
                mid = (a + b) / 2; a, b = (mid, b) if at_haiku(m + mid * e) > 2609 else (a, mid)
            x = m + (a + b) / 2 * e; t = labels([x]); u = fit(np.hstack([x[:, None], X]), False); got.append([(a + b) / 2, ba(t)] + [float(alone(curve(t, t, one), l)[0]) for l in LEVELS] + [ba(u), float(alone(curve(u, u, one), 90)[0])])
        g = np.mean(got, 0); res["noise on " + n] = {"noise": g[0], "right": g[1], "alone": g[2:5].tolist(), "with the size": g[5:].tolist(), "spread at 90%": [min(x[3] for x in got), max(x[3] for x in got)]}
        say(f"    {n} with noise {g[0]:.2f} until it finds as many defects as Haiku: right {g[1]:.2f}%, alone {g[2]:.0f}/{g[3]:.0f}/{g[4]:.0f}% (at 90% between {min(x[3] for x in got):.0f} and {max(x[3] for x in got):.0f} over ten draws); with the size told as well: right {g[5]:.2f}%, at 90% {g[6]:.0f}%")
    say("\n   how many reviews would a test need? Half width of the 95% interval of WaRF minus BOUNDARY at 90% right, no labels")
    for n in (1200, 2400, 4200, 8400):
        w = np.zeros((400, N), np.float32)
        for j in range(6):
            for k in (True, False):
                g = np.where((pj == j) & (d == k))[0]; w[:, g] = rng.multinomial(round(len(g) * n / N), np.full(len(g), 1 / len(g)), size=400)
        x = alone(curve(mean, F, w), 90) - alone(curve(now[0], now[0], w), 90); res[f"half width {n}"] = float((np.percentile(x, 97.5) - np.percentile(x, 2.5)) / 2); say(f"     {n} reviews: {res[f'half width {n}']:.1f} points")

    say("\n2. reading in company: what the same idea would cost with Haiku")
    nat = [r for r in rows if r["user_chars"] and r["name"]]; a = np.polyfit([r["user_chars"] for r in nat], [r["total_input"] for r in nat], 1); dry = json.loads((HERE / "company_dry.json").read_text(encoding="utf-8")); out = float(np.mean([r["usage"]["output_tokens"] for r in rows]))
    chars = 3 / 4 * dry["characters"] / dry["calls"]; jev, inp, wr = 1000 * chars * dry["tokens per character"] * JEV, 1000 * chars * a[0] * HAIKU_IN, 1000 * 3 * out * HAIKU_OUT
    res["company"] = {"haiku tokens per character": float(a[0]), "output tokens per review": out, "jev per 1,000 changes": jev, "haiku per 1,000 changes": inp + wr}; say(f"   per 1,000 changes, three readings each: Jev ${jev:.2f}; Haiku ${inp:.2f} to read and ${wr:.2f} to write ({out:.0f} tokens per judged change as today), ${inp + wr:.2f}")
    k = np.array([i for i, _ in again]); s2 = np.array([r["vote"] == "REJECT" for _, r in again]); s1 = rej[k]; r = tetrachoric(s1.mean(), s2.mean(), (s1 & s2).mean()); three, many = s * math.sqrt(3 / (1 + 2 * r)), s / math.sqrt(r)
    res["asked twice"] = {"n": len(k), "changed": int((s1 != s2).sum()), "correlation": r, "strength three times": three, "gain": 100 * (phi(three / 2) - phi(s / 2)), "gain, no end": 100 * (phi(many / 2) - phi(s / 2))}
    say(f"   {len(k)} defects asked twice: {int((s1 != s2).sum())} verdicts changed ({100 * (s1 != s2).mean():.0f}%), correlation of the two readings {r:.2f}; by the formula of equal readers three identical readings give {res['asked twice']['gain']:+.2f} points at the best threshold, any number {res['asked twice']['gain, no end']:+.2f}")

    say("\n3. two seats instead of three, with labels, against Haiku as it is")
    tok = Z["tokens"].sum(0) / N * JEV * 1000; hp = 1000 * 0.001234
    for n, m, c in (("three seats", L, tok.sum()), ("two seats", labels(now[:2]), tok[:2].sum()), ("three seats, no labels", F, tok.sum()), ("two seats, no labels", free(now[:2]), tok[:2].sum())):
        q = pair(m, hk); res[n] = {"right": ba(m), "against Haiku": q, "price": float(c), "times cheaper": hp / c}; say(f"   {n:24s} {ba(m):.2f}%, over Haiku {show(q)}; ${c:.2f} per 1,000 changes, Haiku ${hp:.2f}: {hp / c:.1f} times")
    (HERE / "haiku.log").write_bytes(("\n".join(T.out) + "\n").encode("utf-8")); (HERE / "haiku.json").write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
