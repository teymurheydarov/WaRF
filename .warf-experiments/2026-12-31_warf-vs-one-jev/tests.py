"""The free tests of PLAN.md on data.npz. No model call.

    py tests.py A|B|C|D|E        # each writes its own log and json, all under a minute"""
import json
import math
import sys
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / "2026-12-29_diff-alone"), str(HERE.parent / "2026-12-24_exploration")]
import power_alone as P  # noqa: E402  (main guarded: Platt fit, share of the list)
import score_alone as S  # noqa: E402  (main guarded: exact McNemar, AUC, the caps)
Z = {k: v for k, v in np.load(HERE / "data.npz").items()}
d, pj, fold, tau, y = Z["d"], Z["pj"], Z["fold"], Z["tau"], 1.0 - Z["d"]
N, SEATS, W = len(d), P.SEATS, np.where(d, P.RATE / d.sum(), (1 - P.RATE) / (~d).sum())
out, res = [], {}


def say(s=""):
    out.append(s); print(s, flush=True)


def evidence(r):
    """Out-of-fold evidence of one seat: Platt fit on the other nine folds of the project, minus the training base rate."""
    e = np.zeros(N)
    for j in range(6):
        for k in range(10):
            tr, te = (pj == j) & (fold != k), (pj == j) & (fold == k); a, b = P.platt(r[tr], y[tr])
            e[te] = a + b * r[te] - math.log((y[tr].sum() + 1) / (len(y[tr]) - y[tr].sum() + 1))
    return e


def labels(cols):
    return sum(evidence(c) for c in cols) - tau


def free(cols):
    return sum(np.clip(c, *S.CAP) for c in cols) - tau


def ba(m):
    return 100 * float(((m < 0) == d).mean())


def pair(a, b):
    """Gain of a over b in points with its 95% interval, the changes only one of them decides correctly, exact McNemar p."""
    x, z = (a < 0) == d, (b < 0) == d; u, v = int((x & ~z).sum()), int((z & ~x).sum()); g, h = 100 * (u - v) / N, 196 * math.sqrt(u + v - (u - v) ** 2 / N) / N
    return {"gain": g, "lo": g - h, "hi": g + h, "u": u, "v": v, "p": S.exact(u, v)}


def show(q):
    return f"{q['gain']:+.2f} [{q['lo']:+.2f}, {q['hi']:+.2f}]  {q['u']} : {q['v']}  p {q['p']:.2g}"


def auc(risk):
    return 100 * float(np.mean([S.auc(risk[pj == j], d[pj == j]) for j in range(6)]))


def tenth(cols):
    return P.share(P.places(np.mean(cols, 0) - tau), d, W)


now, text, alone, old = ([Z[k][:, s] for s in range(3)] for k in ("r_now", "r_text", "r_alone", "r_old"))
other = [np.where(Z["drop"], text[s], alone[s]) for s in range(3)]        # 1.16 on the other form of the input


def A():
    arms = {"NOW": now, "MIX5": now + [old[0], old[1]], "SAME5": now + [other[0], other[1]], "MIX3": [old[0], now[1], now[2]],
            "PAIR": [now[1], old[1]], "BOUNDARY": [now[0]], "LOCATE": [now[1]], "CHECKLIST": [now[2]]}
    say("Within-class correlation of the answers (mean of defects and clean changes, within projects)")
    def rho(a, b):
        return float(np.mean([np.corrcoef(a[(pj == j) & (d == k)], b[(pj == j) & (d == k)])[0, 1] for j in range(6) for k in (True, False)]))
    for n, a, b in (("BOUNDARY - LOCATE, both 1.16", now[0], now[1]), ("BOUNDARY - CHECKLIST, both 1.16", now[0], now[2]), ("LOCATE - CHECKLIST, both 1.16", now[1], now[2]),
                    ("BOUNDARY 1.16 - BOUNDARY 1.13", now[0], old[0]), ("LOCATE 1.16 - LOCATE 1.14", now[1], old[1]), ("CHECKLIST 1.16 - CHECKLIST 1.14", now[2], old[2]),
                    ("LOCATE 1.16 - BOUNDARY 1.13", now[1], old[0])):
        res["rho " + n] = rho(a, b); say(f"  {n:40s} {rho(a, b):.3f}")
    say("\nControls: a fourth seat (WaRF's rule with labels), against the panel")
    rng = np.random.default_rng(20261231); base = labels(now); ev = {n: evidence(c) for n, c in (("copy of LOCATE", now[1]), ("noise", rng.normal(size=N)))}
    for n, e in ev.items():
        q = pair(base + e, base); res["control " + n] = q; say(f"  {n:26s} {show(q)}"); assert not (q["gain"] >= 1 and q["p"] < .05), n
    for t in range(3):
        q = pair(base + evidence(rng.normal(size=N) + np.where(d, -.3, .3)), base); res[f"control planted {t}"] = q
        say(f"  {'planted, d 0.6, draw ' + str(t + 1):26s} {show(q)}"); assert q["gain"] >= 1 and q["p"] < .05
    say("\nArms                 with labels                                                      without labels              riskiest tenth   AUC")
    L, G = {n: labels(c) for n, c in arms.items()}, {n: free(c) for n, c in arms.items()}
    for n, c in arms.items():
        res[n] = {"labels": ba(L[n]), "free": ba(G[n]), "tenth": tenth(c), "auc": auc(-np.mean(c, 0)), "vs NOW": pair(L[n], L["NOW"]), "vs NOW, free": pair(G[n], G["NOW"]),
                  "vs LOCATE": pair(L[n], L["LOCATE"]), "vs BOUNDARY": pair(L[n], L["BOUNDARY"])}
        say(f"  {n:10s} {res[n]['labels']:.2f}%  {show(res[n]['vs NOW']) if n != 'NOW' else '':52s} | {res[n]['free']:.2f}%  {res[n]['vs NOW, free']['gain']:+.2f} p {res[n]['vs NOW, free']['p']:.2g} | {res[n]['tenth']:.1f}% | {res[n]['auc']:.2f}")
    q, s = res["MIX5"]["vs NOW"], pair(L["MIX5"], L["SAME5"]); res["MIX5 vs SAME5"] = s; res["MIX5 vs SAME5, free"] = pair(G["MIX5"], G["SAME5"])
    say(f"\n  MIX5 against SAME5: with labels {show(s)}; without {show(res['MIX5 vs SAME5, free'])}")
    say(f"  against one Jev, with labels: panel over LOCATE {show(res['NOW']['vs LOCATE'])}; MIX5 over LOCATE {show(res['MIX5']['vs LOCATE'])}; MIX3 over LOCATE {show(res['MIX3']['vs LOCATE'])}")
    say("  per project, MIX5 minus the panel: " + ", ".join(f"{n} {100 * (((L['MIX5'] < 0) == d)[pj == j].mean() - ((L['NOW'] < 0) == d)[pj == j].mean()):+.2f}" for j, n in enumerate(P.PROJECTS)))
    res["passes"] = bool(q["gain"] >= 1 and q["p"] < .05 and s["gain"] >= .5); say(f"  RULE A {'passes' if res['passes'] else 'does not pass'}")


def B():
    tok, L, ev = Z["tokens"].astype(float), labels(now), [evidence(c) for c in now]; grid = np.r_[0, np.linspace(.02, 3, 150), 99]
    for name, whole, single in (("with labels", L, [e - tau for e in ev]), ("without labels", free(now), now)):
        right, choice, margin, cost = (whole < 0) == d, [], np.zeros(N), np.zeros(N)
        table = {(f, c): (np.where(np.abs(single[f]) >= c, single[f], whole), np.where(np.abs(single[f]) >= c, tok[:, f], tok.sum(1))) for f in range(3) for c in grid}
        for j in range(6):
            t, h = pj != j, pj == j; ok = [(v[1][t].sum(), k) for k, v in table.items() if 100 * (right[t].mean() - ((v[0] < 0) == d)[t].mean()) <= .1]
            k = min(ok)[1]; choice.append((SEATS[k[0]], round(float(k[1]), 2))); margin[h], cost[h] = table[k][0][h], table[k][1][h]
        q = pair(margin, whole); share = 100 * cost.sum() / tok.sum(); asked = 100 * float((cost > tok.min(1) + 1).mean())
        res[name] = {"ba": ba(margin), "vs panel": q, "tokens %": share, "choice": choice, "vs LOCATE": pair(margin, single[1]), "vs BOUNDARY": pair(margin, single[0])}
        say(f"{name}: {ba(margin):.2f}% against the panel's {ba(whole):.2f}%, {show(q)}; tokens {share:.1f}% of the panel's; first seat and limit per project: {choice}")
        say(f"   one Jev: LOCATE {ba(single[1]):.2f}% at {100 * tok[:, 1].sum() / tok.sum():.0f}% of the tokens, BOUNDARY {ba(single[0]):.2f}% at {100 * tok[:, 0].sum() / tok.sum():.0f}%; cascade over LOCATE {show(res[name]['vs LOCATE'])}")
        for f in range(3):
            line = []
            for lost in (0, .1, .2, .3, .5):
                fit = [(v[1].sum(), k[1]) for k, v in table.items() if k[0] == f and 100 * (right.mean() - ((v[0] < 0) == d).mean()) <= lost]
                line.append(f"{lost:.1f}: {100 * min(fit)[0] / tok.sum():.0f}%")
            say(f"   in hindsight, {SEATS[f]} first, tokens at a loss of at most " + ", ".join(line))
    q = res["with labels"]; res["passes"] = bool(q["vs panel"]["gain"] >= -.2 and q["tokens %"] <= 75); say(f"RULE B {'passes' if res['passes'] else 'does not pass'}")


def covered(m, draws, share):
    """Accuracy on the surest share of each project's changes, for every draw (rows of draws: how often each change counts); equal margins in random order."""
    got, base = np.zeros(len(draws)), np.zeros(len(draws)); right = ((m < 0) == d).astype(np.float32)
    for j in range(6):
        i = np.where(pj == j)[0]; key = -np.round(np.abs(m[i]), 9); o = np.argsort(key, kind="stable"); i, key = i[o], key[o]; first = np.flatnonzero(np.r_[True, np.diff(key) != 0])
        c = np.add.reduceat(draws[:, i], first, 1); hit = np.add.reduceat(draws[:, i] * right[i], first, 1); cum = np.cumsum(c, 1); total = share * cum[:, -1:]
        part = np.clip((total - (cum - c)) / np.maximum(c, 1e-9), 0, 1); got += (part * hit).sum(1); base += (part * c).sum(1)
    return 100 * got / base


def CC():
    rng = np.random.default_rng(20261231); draws = np.zeros((2000, N), np.float32)
    for j in range(6):
        for k in (True, False):
            g = np.where((pj == j) & (d == k))[0]; draws[:, g] = rng.multinomial(len(g), np.full(len(g), 1 / len(g)), size=2000)
    one = np.ones((1, N)); arms = {"panel": labels(now), "LOCATE": labels([now[1]]), "BOUNDARY": labels([now[0]]), "MIX5": labels(now + old[:2]),
                                   "panel, no labels": free(now), "LOCATE, no labels": now[1], "BOUNDARY, no labels": now[0], "CHECKLIST, no labels": now[2]}
    m = arms["panel"]; mixed = np.sign(m) * rng.permutation(np.abs(m)); say("control, margins shuffled: " + ", ".join(f"{100 * s:.0f}%: {covered(mixed, one, s)[0]:.1f}" for s in (.1, .3, .5, .7, 1)))
    assert all(abs(covered(mixed, one, s)[0] - ba(m)) < 3 for s in (.3, .5, .7))
    say("\nshare of right decisions among the surest part of each project's changes")
    for s in (.1, .2, .3, .5, .7, 1.0):
        q = {n: float(covered(a, one, s)[0]) for n, a in arms.items()}; res[f"{s:.1f}"] = q; say(f"  {100 * s:3.0f}%  " + "  ".join(f"{n} {v:.2f}" for n, v in q.items()))
    say("\ndifferences with 95% bootstrap intervals (2,000 draws)")
    for a, b in (("panel", "LOCATE"), ("panel", "BOUNDARY"), ("MIX5", "panel"), ("panel, no labels", "LOCATE, no labels"), ("panel, no labels", "BOUNDARY, no labels")):
        for s in (.3, .5, .7):
            x = covered(arms[a], draws, s) - covered(arms[b], draws, s); g = res[f"{s:.1f}"][a] - res[f"{s:.1f}"][b]; lo, hi = np.percentile(x, [2.5, 97.5]); p = 2 * min((x <= 0).mean(), (x >= 0).mean())
            res[f"{a} - {b}, {s}"] = {"gain": g, "lo": float(lo), "hi": float(hi), "p": float(p)}; say(f"  {a} - {b}, {100 * s:.0f}%: {g:+.2f} [{lo:+.2f}, {hi:+.2f}]  p {p:.3g}")
    q = res["panel - LOCATE, 0.5"]; res["passes"] = bool(q["lo"] > 0); say(f"RULE C {'passes' if res['passes'] else 'does not pass'}")


def DD():
    say("Which single seat is best? 18 cases: six projects, three sets of answers; right decisions with labels, in %")
    table = {}
    for g, c in (("old", old), ("1.16, text", text), ("1.16, now", now)):
        m = [labels([x]) for x in c] + [labels(c)]; f = [np.clip(x, *S.CAP) - tau for x in c] + [free(c)]
        for kind, arms in (("labels", m), ("free", f)):
            for j, n in enumerate(P.PROJECTS):
                table[kind, g, n] = [100 * float(((a < 0) == d)[pj == j].mean()) for a in arms]
    for kind in ("labels", "free"):
        T = np.array([v for k, v in table.items() if k[0] == kind]); best = T[:, :3].max(1); behind = best[:, None] - T
        res[kind] = {"best seat": [int((T[:, s] == best).sum()) for s in range(3)], "panel at least as good as the best seat": int((T[:, 3] >= best).sum()), "mean behind the best seat": behind.mean(0).tolist(), "worst behind the best seat": behind.max(0).tolist()}
        say(f"  {kind}: best seat BOUNDARY / LOCATE / CHECKLIST in {res[kind]['best seat']} cases; panel at least as good as the best seat in {res[kind]['panel at least as good as the best seat']} of 18")
        say("     behind the best seat, mean (worst): " + ", ".join(f"{n} {behind[:, i].mean():.2f} ({behind[:, i].max():.2f})" for i, n in enumerate((*SEATS, "panel"))))
    say("\nOne broken seat; the others and the calibration stay as they were. Right decisions in %")
    rng = np.random.default_rng(20261231); scr = np.arange(N)
    for j in range(6):
        i = np.where(pj == j)[0]; scr[i] = rng.permutation(i)
    fits = [[P.platt(now[s][(pj == j) & (fold != k)], y[(pj == j) & (fold != k)]) for j in range(6) for k in range(10)] for s in range(3)]
    def apply(s, r):  # noqa: E306
        e = np.zeros(N)
        for j in range(6):
            for k in range(10):
                tr, te = (pj == j) & (fold != k), (pj == j) & (fold == k); a, b = fits[s][10 * j + k]; e[te] = a + b * r[te] - math.log((y[tr].sum() + 1) / (len(y[tr]) - y[tr].sum() + 1))
        return e
    healthy = [apply(s, now[s]) for s in range(3)]; assert abs(ba(sum(healthy) - tau) - ba(labels(now))) < 1e-9
    for name, fault in (("approves everything", lambda r: np.full(N, P.TOP)), ("rejects everything", lambda r: np.full(N, -P.TOP)), ("gives another change's answer", lambda r: r[scr])):
        for s in range(3):
            q = [now[t] if t != s else fault(now[t]) for t in range(3)]; e = [healthy[t] if t != s else apply(t, q[t]) for t in range(3)]
            res[f"{name}, {SEATS[s]}"] = {"panel": ba(sum(e) - tau), "one Jev": ba(e[s] - tau), "panel, free": ba(free(q)), "one Jev, free": ba(np.clip(q[s], *S.CAP) - tau)}; v = res[f"{name}, {SEATS[s]}"]
            say(f"  {SEATS[s]:9s} {name:32s} panel {v['panel']:.1f} (no labels {v['panel, free']:.1f}) | that seat as the only Jev {v['one Jev']:.1f} (no labels {v['one Jev, free']:.1f})")
    say("\nHow soon would WaRF notice without labels? Correlation of a seat with the mean of the two others over the last n reviews; alarm below the value that a healthy seat falls under in 1% of the windows")
    for n in (10, 20, 30, 50):
        line = []
        for s in range(3):
            rest = np.mean([now[t] for t in range(3) if t != s], 0); hit, limit = [], []
            def corr(a):  # noqa: E306
                w = np.array([rng.choice(np.where(pj == j)[0], n, replace=False) for j in rng.integers(0, 6, 4000)]); x, z = a[w], rest[w]; x, z = x - x.mean(1, keepdims=True), z - z.mean(1, keepdims=True)
                return (x * z).sum(1) / np.sqrt((x ** 2).sum(1) * (z ** 2).sum(1) + 1e-12)
            limit = np.percentile(corr(now[s]), 1); hit = (corr(now[s][scr]) < limit).mean(); line.append(f"{SEATS[s]} {100 * hit:.0f}%")
        res[f"notice within {n}"] = line; say(f"  scrambled seat noticed within {n} reviews: " + ", ".join(line))


def E():
    import common as C
    yes, tot = Z["yes"].T; say(f"questions per project: {sorted(set(map(int, tot)))}; changes by number of yes answers: {np.bincount(yes).tolist()}")
    say("share of defects by number of yes answers: " + ", ".join(f"{k}: {100 * d[yes == k].mean():.0f}%" for k in range(yes.max() + 1)))
    def fit(cols):
        m, X = np.zeros(N), np.column_stack(cols)
        for j in range(6):
            for k in range(10):
                tr, te = (pj == j) & (fold != k), (pj == j) & (fold == k); m[te] = C.fit_apply(X[tr], y[tr], X[te], tau[te])
        return m
    base, more = fit(now), fit(now + [yes.astype(float)]); rng = np.random.default_rng(1); q = pair(more, base); res["yes"] = q
    say(f"joint fit of the three seats {ba(base):.2f}%; with the number of yes answers {ba(more):.2f}%, {show(q)}")
    good = pair(fit(now + [rng.normal(size=N) + np.where(d, -.3, .3)]), base); res["planted"] = good; say(f"control, planted column d 0.6: {show(good)}"); assert good["gain"] >= 1 and good["p"] < .05
    res["passes"] = bool(q["gain"] >= 1 and q["p"] < .05); say(f"RULE E {'passes' if res['passes'] else 'does not pass'}")


if __name__ == "__main__":
    part = sys.argv[1]; {"A": A, "B": B, "C": CC, "D": DD, "E": E}[part]()
    (HERE / f"test_{part}.log").write_bytes(("\n".join(out) + "\n").encode("utf-8")); (HERE / f"test_{part}.json").write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
