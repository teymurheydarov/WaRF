"""Score the run once (README.md). Stored answers only, no model call.

    py score_sure.py --rehearse    # gate G4 and the whole output with made-up answers in Haiku's place (BOUNDARY's probability plus noise)
    py score_sure.py               # score.log, score.json"""
import json
import math
import re
import sys
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP / "2026-12-31_warf-vs-one-jev"))
import haiku as H  # noqa: E402  (main guarded: Haiku's stored answers)
import tests as T  # noqa: E402  (main guarded: data.npz, Platt fit, AUC, exact McNemar)
import common as C  # noqa: E402  (its folder is on the path since tests)
P, S, Z = T.P, T.S, T.Z
GRID, LEVELS, DRAWS, SEED = np.arange(2, 101) / 100, (85, 90, 95), 4000, 20261231
NUMBER = re.compile(r"^\W*(\d{1,3})\s*%?(?![\w.])")
out, res = [], {}


def say(s=""):
    out.append(s); print(s, flush=True)


def gate(name, ok, text):
    say(f"{name}: {text}: {'PASS' if ok else 'FAIL'}")
    if not ok:
        raise SystemExit(f"{name} failed: the result is not computed")


def curve(sure, right, pj, draws):
    """Right decisions (in %) among the surest part of each project's changes: rows are draws, columns the shares of GRID. Equal values share their place."""
    got, base = np.zeros((len(draws), len(GRID))), np.zeros((len(draws), len(GRID)))
    for j in range(6):
        i = np.flatnonzero(pj == j); k = np.unique(-np.round(sure[i], 9), return_inverse=True)[1]; ok = right[i]
        for t, c in enumerate(draws[:, i]):
            n, h = np.r_[0, np.cumsum(np.bincount(k, c))], np.r_[0, np.cumsum(np.bincount(k, c * ok))]; got[t] += np.interp(GRID * n[-1], n, h); base[t] += GRID * n[-1]
    return 100 * got / base


def alone(q, level):
    """Per row of a curve the largest share with at least `level` percent right."""
    hit = q >= level; return 100 * np.where(hit.any(1), GRID[len(GRID) - 1 - np.argmax(hit[:, ::-1], 1)], 0)


def side(r, verdict, d):
    """(how sure, right) of a reader with log-odds r for APPROVE and its verdict (True = REJECT); least sure where the two disagree."""
    return np.where((r < 0) == verdict, np.abs(r), 0.), verdict == d


def auc(risk, d, pj, draws):
    """Mean over the projects of the weighted AUC, one value per draw; ties count half."""
    total = np.zeros(len(draws))
    for j in range(6):
        i = np.flatnonzero(pj == j); o = i[np.argsort(risk[i], kind="stable")]; v = risk[o]; first = np.flatnonzero(np.r_[True, np.diff(v) != 0])
        a, b = np.add.reduceat(draws[:, o] * d[o], first, 1), np.add.reduceat(draws[:, o] * ~d[o], first, 1); below = np.cumsum(b, 1) - b; total += (a * (below + b / 2)).sum(1) / (a.sum(1) * b.sum(1)) / 6
    return 100 * total


def strata(pj, d, rng, n):
    w = np.zeros((n, len(d)), np.float32)
    for j in range(6):
        for k in (True, False):
            g = np.flatnonzero((pj == j) & (d == k)); w[:, g] = rng.multinomial(len(g), np.full(len(g), 1 / len(g)), size=n)
    return w


def platt(r, t):
    """Evidence of one reader on the changes t: Platt fit on the other nine folds of the project, minus the training base rate."""
    pj, fold, y, e = Z["pj"][t], Z["fold"][t], 1.0 - Z["d"][t], np.zeros(len(t))
    for j in range(6):
        for k in range(10):
            a, b = (pj == j) & (fold != k), (pj == j) & (fold == k); u, v = P.platt(r[a], y[a]); e[b] = u + v * r[b] - math.log((y[a].sum() + 1) / (len(y[a]) - y[a].sum() + 1))
    return e


def others(X, t):
    """Margin of the joint fit with weights from the other five projects, on the changes t only."""
    pj, tau, y, m = Z["pj"][t], Z["tau"][t], 1.0 - Z["d"][t], np.zeros(len(t))
    for j in range(6):
        m[pj == j] = C.fit_apply(X[pj != j], y[pj != j], X[pj == j], tau[pj == j])
    return m


def interval(x):
    return float(np.percentile(x, 2.5)), float(np.percentile(x, 97.5)), float(min(1, 2 * min((x <= 0).mean(), (x >= 0).mean())))


def answers(rehearse, ids, rng):
    """verdict (True = REJECT), number (nan = none) and the rows, in the order of ids."""
    if rehearse:
        r = Z["r_now"][:, 0][ids] + 0.5 * rng.normal(size=len(ids)); p = np.round(100 / (1 + np.exp(r))); return p > 50, np.where(p == 50, 49, p), None
    got = {x["id"]: x for x in P.lines(HERE / "answers.jsonl")}; rows = [got.get(i) for i in Z["id"][ids].tolist()]; p = np.full(len(ids), np.nan); v = np.zeros(len(ids), bool)
    for k, x in enumerate(rows):
        if x:
            second = [l for l in x["reply"].splitlines() if l.strip()][1:2]; m = NUMBER.match(second[0]) if second else None; v[k] = x["vote"] == "REJECT"; p[k] = int(m.group(1)) if m and int(m.group(1)) <= 100 else np.nan
    gate("G3", sum(x is None for x in rows) <= 42 and np.isnan(p).sum() <= 42 and len(got) == len(ids) - sum(x is None for x in rows) and all(m.startswith("claude-haiku-5-5") for x in got.values() for m in x["models"]),
         f"{len(got)} answers to {len(ids)} changes, {int(np.isnan(p).sum())} without a number, only claude-haiku-5-5")
    return v, p, rows


def drawn():
    """The 4,200 changes of the run, by their place in data.npz: the ids that run_sure.py asks about, drawn again here."""
    import random
    rnd, ids, pick = random.Random(SEED), Z["id"].tolist(), []; at = {i: k for k, i in enumerate(ids)}
    for j in range(6):
        for k in (True, False):
            g = sorted(ids[i] for i in np.flatnonzero((Z["pj"] == j) & (Z["d"] == k))); pick += rnd.sample(g, len(g) // 2)
    return np.array(sorted(at[i] for i in pick))


def main(rehearse):
    rng = np.random.default_rng(SEED); t = drawn(); d, pj, one = Z["d"][t], Z["pj"][t], np.ones((1, len(t))); now, F, m = Z["r_now"], T.free(T.now), np.mean(T.now, 0); full = np.ones((1, len(m)))
    # G4: the measure on all 8,400 stored changes, then on readers whose answer is known
    stored = np.array([x["vote"] == "REJECT" for x in H.answers()[0]]); at90 = lambda s, r, p, w: float(alone(curve(s, r, p, w), 90)[0])  # noqa: E731
    known = [at90(np.abs(m), (F < 0) == Z["d"], Z["pj"], full), at90(np.abs(now[:, 0]), (now[:, 0] < 0) == Z["d"], Z["pj"], full), at90(np.ones(len(m)), stored == Z["d"], Z["pj"], full)]
    gate("G4", [round(x) for x in known] == [42, 38, 0], f"decided alone at 90% right on all 8,400: WaRF {known[0]:.0f}%, BOUNDARY {known[1]:.0f}%, Haiku's bare verdict {known[2]:.0f}%")
    verdict, p, rows = answers(rehearse, t, rng); r = np.log((100 - np.clip(p, .5, 99.5)) / np.clip(p, .5, 99.5)); r = np.where(np.isnan(r), 0., r); draws = strata(pj, d, rng, DRAWS)
    warf, b = side(m[t], F[t] < 0, d), now[t, 0]; whole = np.clip(np.round(100 / (1 + np.exp(b))), .5, 99.5); exact, rounded = at90(*side(b, b < 0, d), pj, one), at90(*side(np.log((100 - whole) / whole), whole > 50, d), pj, one)
    gate("G4", abs(exact - rounded) <= 3, f"BOUNDARY {exact:.0f}%, with its probability in whole percent {rounded:.0f}%")
    same = alone(curve(*warf, pj, draws[:200]), 90); gate("G4", (same - alone(curve(*warf, pj, draws[:200]), 90) == 0).all(), "WaRF in Haiku's place: difference 0 in every draw")
    q = r.copy()
    for j in range(6):
        for v in (True, False):
            g = np.flatnonzero((pj == j) & (verdict == v)); q[g] = rng.permutation(q[g])
    mixed = at90(*side(q, verdict, d), pj, one); gate("G4", mixed <= 5, f"Haiku's numbers shuffled within project and verdict: {mixed:.0f}%")

    say(f"\nRESULT on {len(t)} changes, {int(d.sum())} defects" + (", MADE-UP ANSWERS IN HAIKU'S PLACE" if rehearse else ""))
    right = lambda a: 100 * float(a[1].mean())  # noqa: E731
    def compare(name, a, b, words):  # noqa: E306
        A, B, A1, B1 = curve(*a, pj, draws), curve(*b, pj, draws), curve(*a, pj, one), curve(*b, pj, one); res[name] = {"right": [right(a), right(b)]}
        for l in LEVELS:
            x, v = alone(A, l) - alone(B, l), [float(alone(A1, l)[0]), float(alone(B1, l)[0])]; res[name][str(l)] = {"WaRF": v[0], "Haiku": v[1], "difference": v[0] - v[1], "lo": interval(x)[0], "hi": interval(x)[1], "p": interval(x)[2]}
        half = A[:, 48] - B[:, 48]; res[name]["surest half"] = {"WaRF": float(A1[0, 48]), "Haiku": float(B1[0, 48]), "lo": interval(half)[0], "hi": interval(half)[1], "p": interval(half)[2]}; e, h = res[name], res[name]["surest half"]
        say(f"  {words}\n     all decisions: WaRF {right(a):.2f}% right, Haiku {right(b):.2f}%"); say("     decided alone: " + "; ".join(f"at {l}% right WaRF {e[str(l)]['WaRF']:.0f}%, Haiku {e[str(l)]['Haiku']:.0f}%, {e[str(l)]['difference']:+.0f} [{e[str(l)]['lo']:+.0f}, {e[str(l)]['hi']:+.0f}]" for l in LEVELS))
        say(f"     surest half: WaRF {h['WaRF']:.1f}% right, Haiku {h['Haiku']:.1f}%, [{h['lo']:+.1f}, {h['hi']:+.1f}]"); return e["90"]
    a = compare("primary", warf, side(r, verdict, d), "PRIMARY, no labels"); say(f"  -> at 90% right {a['difference']:+.0f} points [{a['lo']:+.0f}, {a['hi']:+.0f}], p {a['p']:.2g}: " + ("WaRF keeps this strength" if a["lo"] > 0 else "Haiku knows better when it is sure" if a["hi"] < 0 else "no difference shown"))
    L, X = sum(platt(now[t, s], t) for s in range(3)) - Z["tau"][t], Z["F"][t, :5]; h1 = platt(r, t) - Z["tau"][t]; s1 = compare("labels", (np.abs(L), (L < 0) == d), (np.abs(h1), (h1 < 0) == d), "SECONDARY 1, labels of the project on both sides")
    w2, h2 = others(np.hstack([now[t], X]), t), others(np.hstack([r[:, None], verdict[:, None].astype(float), X]), t); s2 = compare("size", (np.abs(w2), (w2 < 0) == d), (np.abs(h2), (h2 < 0) == d), "SECONDARY 2, size and type told to both sides, weights from the other projects")
    A = {n: auc(-x, d, pj, draws) for n, x in (("WaRF", m[t]), ("Haiku", r), ("BOUNDARY", b))}; A1 = {n: float(auc(-x, d, pj, one)[0]) for n, x in (("WaRF", m[t]), ("Haiku", r), ("BOUNDARY", b))}; lo, hi, pv = interval(A["WaRF"] - A["Haiku"]); res["auc"] = {**A1, "lo": lo, "hi": hi, "p": pv}
    say(f"  SECONDARY 3, the order alone (AUC): WaRF {A1['WaRF']:.1f}, Haiku {A1['Haiku']:.1f}, {A1['WaRF'] - A1['Haiku']:+.1f} [{lo:+.1f}, {hi:+.1f}]; one Jev, BOUNDARY {A1['BOUNDARY']:.1f}")
    s4 = res["primary"]["surest half"]; say(f"  SECONDARY 4 (amendment), the surest half without labels: WaRF {s4['WaRF']:.1f}% right, Haiku {s4['Haiku']:.1f}%, {s4['WaRF'] - s4['Haiku']:+.1f} [{s4['lo']:+.1f}, {s4['hi']:+.1f}]")
    four = (s1["p"], s2["p"], pv, s4["p"])
    for n, x, h in zip(("labels", "size", "order", "surest half"), four, C.holm(list(four))):
        res.setdefault("holm", {})[n] = h; say(f"     {n}: p {max(x, 1 / DRAWS):.2g}, Holm p {max(h, 1 / DRAWS):.2g}" + (" (no draw on the other side)" if x == 0 else ""))

    say("\nDESCRIPTIVE"); hk, bo = side(r, verdict, d), side(b, b < 0, d); q = curve(*bo, pj, one); x = alone(curve(*bo, pj, draws), 90) - alone(curve(*hk, pj, draws), 90)
    res["BOUNDARY"] = {"right": right(bo), "alone": [float(alone(q, l)[0]) for l in LEVELS], "minus Haiku at 90": [float(alone(q, 90)[0]) - a["Haiku"], *interval(x)[:2]]}; say(f"  one Jev, BOUNDARY without labels: {right(bo):.2f}% right, alone {' / '.join('%.0f' % v for v in res['BOUNDARY']['alone'])}%; at 90% minus Haiku {res['BOUNDARY']['minus Haiku at 90'][0]:+.0f} [{interval(x)[0]:+.0f}, {interval(x)[1]:+.0f}]")
    for j, n in enumerate(P.PROJECTS):
        g = pj == j; zero = np.zeros(g.sum(), int); u, v = (at90(z[0][g], z[1][g], zero, one[:, g]) for z in (warf, hk)); res.setdefault("projects", {})[n] = [u, v, 100 * float(warf[1][g].mean()), 100 * float(hk[1][g].mean())]
    say("  by project, alone at 90%, WaRF / Haiku: " + ", ".join(f"{n} {v[0]:.0f} / {v[1]:.0f}" for n, v in res["projects"].items()))
    line = []
    for lo, hi in ((0, 3), (4, 7), (8, 12), (13, 20), (21, 35), (36, 49), (50, 50), (51, 64), (65, 79), (80, 87), (88, 92), (93, 96), (97, 100)):
        g = (p >= lo) & (p <= hi)
        if g.any():
            line.append(f"{lo}-{hi}: {int(g.sum())} changes, said {p[g].mean():.0f}, defects {100 * d[g].mean():.0f}"); res.setdefault("said", []).append([lo, hi, int(g.sum()), float(p[g].mean()), 100 * float(d[g].mean())])
    say("  Haiku's number and the true share of defects in %: " + "; ".join(line)); say(f"  different numbers used: {len(set(p[~np.isnan(p)].tolist()))}; number against the verdict in {int(((r < 0) != verdict).sum())} changes")
    up, down = math.log(.9 / .05), math.log(.1 / .95)
    for n, x, v in (("WaRF", m[t], F[t] < 0), ("Haiku", r, verdict)):
        g = ((x >= up) | (x <= down)) & ((x < 0) == v); res.setdefault("HIGH", {})[n] = [100 * float(g.mean()), 100 * float((v == d)[g].mean()) if g.any() else 0., 100 * float((d & g & ~v).sum() / d.sum()), 100 * float((~d & g & ~v).sum() / (~d).sum())]
        e = res["HIGH"][n]; say(f"  beyond WaRF's limits for HIGH: {n} {e[0]:.0f}% of the changes, {e[1]:.0f}% right; APPROVE there holds {e[3]:.0f}% of the clean changes and {e[2]:.1f}% of the defects")
    size, ftype, U, V = (Z["added"] + Z["removed"])[t].astype(float), Z["F"][t, 3] * 2 + Z["F"][t, 4], [], []
    for j in range(6):
        for k in np.unique(ftype):
            g = np.flatnonzero((pj == j) & (ftype == k)); x, c = g[d[g]], g[~d[g]]
            if len(x) and len(c):
                i, l = np.where(np.abs(size[x][:, None] - size[c][None]) <= .1 * np.maximum(size[x][:, None], size[c][None])); U.append(x[i]); V.append(c[l])
    U, V = np.concatenate(U), np.concatenate(V); w = (1 / np.bincount(U, minlength=len(t))[U]).astype(np.float32); hit = {n: ((x[U] < x[V]) + .5 * (x[U] == x[V])).astype(np.float32) for n, x in (("WaRF", m[t]), ("Haiku", r), ("BOUNDARY", b), ("size alone", -size))}
    E = {n: 100 * float((v * w).sum() / w.sum()) for n, v in hit.items()}; gap = [100 * float(((hit["WaRF"] - hit["Haiku"]) * (c[U] * c[V] * w)).sum() / (c[U] * c[V] * w).sum()) for c in draws[:500]]; res["equal size"] = {**E, "pairs": len(U), "lo": interval(np.array(gap))[0], "hi": interval(np.array(gap))[1]}
    say(f"  {len(U):,} pairs of equal size, type and project, the defect ranked higher: " + ", ".join(f"{n} {v:.1f}%" for n, v in E.items()) + f"; WaRF minus Haiku {E['WaRF'] - E['Haiku']:+.1f} [{res['equal size']['lo']:+.1f}, {res['equal size']['hi']:+.1f}]")
    old = stored[t]; u, v = int(((verdict == d) & (old != d)).sum()), int(((old == d) & (verdict != d)).sum()); res["verdict"] = {"same": 100 * float((verdict == old).mean()), "right": 100 * float((verdict == d).mean()), "stored right": 100 * float((old == d).mean()), "u": u, "v": v, "p": S.exact(u, v),
                                                                                                                 "found": int(verdict[d].sum()), "false": int(verdict[~d].sum()), "stored found": int(old[d].sum()), "stored false": int(old[~d].sum())}
    e = res["verdict"]; say(f"  the verdict: {e['same']:.1f}% as stored; right {e['right']:.2f}% ({e['found']} defects, {e['false']} false alarms), stored {e['stored right']:.2f}% ({e['stored found']}, {e['stored false']}); {u} : {v}, p {e['p']:.2g}")
    if rows:
        base = json.loads((HERE / "probes.json").read_text(encoding="utf-8"))["baseline"]["total_input"]; got = [x for x in rows if x]; c = float(np.mean([(x["total_input"] - base) * 1e-7 + x["usage"]["output_tokens"] * 5e-7 for x in got])); res["price"] = 1000 * c
        say(f"  list price ${1000 * c:.2f} per 1,000 changes; {np.mean([x['usage']['output_tokens'] for x in got]):.0f} tokens written per review; asked twice {sum(x['attempts'] > 1 for x in got)}")
        (HERE / "score.log").write_bytes(("\n".join(out) + "\n").encode("utf-8")); (HERE / "score.json").write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--rehearse"]):
        raise SystemExit(__doc__)
    main(bool(sys.argv[1:]))
