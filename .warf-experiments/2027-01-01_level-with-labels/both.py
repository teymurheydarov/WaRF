"""After the first run (PLAN.md, amendment): HIGH only if Jev's own numbers and the labels both say so. Exploratory, no model call.

    py both.py        # both.log and both.json, about a minute; Python 3.9 with numpy"""
import itertools
import json
from concurrent.futures import ProcessPoolExecutor

import numpy as np

import with_labels as L
from with_labels import NOW, N, P, SEED, SKEW, TENTHS, TOP, d, line, measure, one, pj, say, spread

THREE, FOUR = ("TODAY", "NEW", "BOTH"), ("TODAY", "NEW", "BOTH", "LOWER")
FIVE, NAMES = (*FOUR, "NEW, calibrated"), ("10", "20", "50", "100", "200", TENTHS, SKEW)


def changed():
    """Jev's answers as they are, and as they would be if Jev misjudged itself in a project."""
    rng = np.random.default_rng(1); mix, half = np.arange(N), np.arange(N)
    for j in range(6):
        i = np.flatnonzero(pj == j); mix[i] = rng.permutation(i)
    for j in range(6):
        for k in (True, False):
            i = np.flatnonzero((pj == j) & (d == k)); i = rng.choice(i, len(i) // 2, replace=False); half[i] = mix[i]
    return {"Jev 1.16 as it is": NOW, "older Jev (1.13, 1.14)": L.Z["r_old"], "shifted by -1 (too strict)": np.clip(NOW - 1, -TOP, TOP), "shifted by +1 (too lenient)": np.clip(NOW + 1, -TOP, TOP),
            "stretched by 1.5 (too sure)": np.clip(1.5 * NOW, -TOP, TOP), "a weaker Jev: half of the changes get another change's answers": NOW[half], "a Jev that knows nothing: all get another change's answers": NOW[mix]}


def main():
    W, res = L.weights(), {}
    with ProcessPoolExecutor(8) as ex:
        got = dict(zip(NAMES, ex.map(L.run, [(NOW, g, 200, FOUR, False, SEED) for g in NAMES])))
        say("BOTH by the four points of PLAN.md, the same draws as in with_labels.log")
        for g in NAMES:
            q = got[g][0]; T, V, M = (measure(q[n], W) for n in THREE); t, v, x = (one(q[n]) for n in THREE); res[g] = {"TODAY": t, "NEW": v, "BOTH": x}
            gap = {k: (x[k] - t[k], *np.percentile(M[k] - T[k], (1.25, 98.75))) for k in ("right", "clean per defect", "verdicts")}; new = {k: (x[k] - v[k], *np.percentile(M[k] - V[k], (1.25, 98.75))) for k in ("right", "high")}
            points = (x["right"] >= 90 and gap["right"][0] >= 3 and gap["right"][1] > 0, gap["clean per defect"][2] < 0, x["high"] >= 16, gap["verdicts"][0] >= -.2); res[g].update({"against TODAY": gap, "against NEW": new, "points": [bool(p) for p in points]})
            say(f"\nLabels: {g}"); say(line("BOTH", x))
            say("                   against TODAY: HIGH right {:+.1f} [{:+.1f}, {:+.1f}], clean changes stopped per defect {:+.1f} [{:+.1f}, {:+.1f}]; points 1 to 4: ".format(*gap["right"], *gap["clean per defect"]) + ", ".join("yes" if p else "NO" for p in points))
            say("                   against NEW: HIGH {:+.1f} [{:+.1f}, {:+.1f}] points of the changes, right {:+.1f} [{:+.1f}, {:+.1f}]".format(*new["high"], *new["right"]) + "; right per project " + " ".join(f"{L.project(q['BOTH'], j)['right']:.0f}" for j in range(6)))
        say("\nThe gate in one and the same project: stops of 1,000 changes, 5th to 95th percentile over the draws of the labels (" + ", ".join(P.PROJECTS) + ")")
        for g in ("10", "50", SKEW):
            for n in THREE:
                s = np.reshape(got[g][1][n], (-1, 6)); res[g][f"stops per project, {n}"] = np.percentile(s, (5, 95), axis=0).T.tolist(); say(f"  {g:20s} {n:6s} " + "; ".join(spread(s[:, j]) for j in range(6)))
        say("\nDo the labels know which HIGH is right? TODAY's lines moved until it says HIGH as often as NEW; right HIGH of TODAY minus NEW")
        for g, (share, a, b) in zip(NAMES, ex.map(same_share, [(g, res[g]["NEW"]["high"]) for g in NAMES])):
            A, B = measure(a, W)["right"], measure(got[g][0]["NEW"], W)["right"]; x = one(a)["right"]; res[g]["same share"] = [x, x - res[g]["NEW"]["right"], *np.percentile(A - B, (2.5, 97.5))]
            say(f"  {g:20s} lines {b:.2f} times as far, HIGH {share:.0f}%: {x:.1f}% right, {x - res[g]['NEW']['right']:+.1f} [{np.percentile(A - B, 2.5):+.1f}, {np.percentile(A - B, 97.5):+.1f}]")
        say("\nIs the comparison fair to TODAY? How often its HIGH is right in the six orders of the seats, and with every seat asked instead of the early stop")
        for g, (low, high, every) in zip(("10", TENTHS), ex.map(orders, ("10", TENTHS))):
            res[g]["orders"] = [low, high, every]; say(f"  {g:20s} {low:.1f} to {high:.1f}%; every seat asked {every:.1f}%")
        say("\nWhen Jev misjudges itself. HIGH: share of the changes, right | stops of 1,000, defects among them")
        cases, regimes = changed(), ("10", "20", "50", TENTHS); kept = {}; runs = iter(ex.map(L.run, [(R, g, 60, FIVE, False, SEED) for R in cases.values() for g in regimes]))
        for name, R in cases.items():
            x = one(L.no_labels(R)); say(f"  {name}\n    no labels     {x['high']:.0f}%, {x['right']:.0f}% | {x['stop defects'] + x['stop clean']:.0f}, {x['stop defects']:.1f}"); res[name] = {"no labels": x}
            for g in regimes:
                q, _ = next(runs); v = {n: one(q[n]) for n in FIVE}; res[name][g] = v; kept[name, g] = q
                say(f"    {g:12s}  " + "; ".join(f"{n} {x['high']:.0f}%" + (f", {x['right']:.0f}%" if x["high"] >= .5 else "") + f" | {x['stop defects'] + x['stop clean']:.0f}, {x['stop defects']:.1f}" for n, x in v.items()))
    say("\nThe three levels: share of the changes, right | --fail-on MEDIUM: stops of 1,000, defects among them")
    last = list(cases)[-1]; sets = [("Jev 1.16, 10 labels of each class", got["10"][0]), ("Jev 1.16, nine tenths", got[TENTHS][0]), ("Jev 1.16, " + SKEW, got[SKEW][0]), ("a Jev that knows nothing, 10 labels of each class", kept[last, "10"]), ("the same, 50", kept[last, "50"])]
    for name, q in sets:
        say(f"  {name}")
        for n in FOUR:
            x = levels(q[n]); res[f"levels, {name}, {n}"] = x; say(f"    {n:6s} " + "; ".join(f"{k} {a:.0f}%" + (f", {b:.0f}%" if a >= .5 else "") for k, (a, b) in x.items() if k != "gate") + " | {:.0f}, {:.1f}".format(*x["gate"]))
    free = L.no_labels(NOW); say("\nLOWER against BOTH: a HIGH also falls when two calibrated seats contradict each other. LOWER against NEW: the share of the changes with HIGH")
    for g in NAMES:
        a, b = ({k: got[g][0][n][k] for k in ("rh", "ah")} for n in ("LOWER", "BOTH")); assert all((a[k] <= b[k] + 1e-12).all() for k in a); x, v = one(got[g][0]["LOWER"]), one(got[g][0]["NEW"]); res[g]["LOWER"] = x
        assert all((a[k][free[k] == 0] == 0).all() for k in a)      # no labels give a HIGH that the change does not have without them
        say(f"  {g:20s} HIGH lost: {100 * (1 - sum(a[k].sum() for k in a) / sum(b[k].sum() for k in b)):.2f}% of BOTH's; right {x['right']:.1f}%, stops {x['stop defects'] + x['stop clean']:.0f}, {x['stop defects']:.1f} of them defects; against NEW {x['high'] - v['high']:+.2f} points of the changes")
    say("  In no draw of any label set does a change get a HIGH from LOWER that it does not have without labels (ADR 0005)")
    (L.HERE / "both.log").write_bytes(("\n".join(L.out) + "\n").encode("utf-8")); (L.HERE / "both.json").write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")


def levels(q):
    """Share and right share of every level with half defects; and what --fail-on MEDIUM stops of 1,000 changes with 20 defects."""
    half = lambda v: 50 * (v[d].mean() + v[~d].mean()); hit = np.where(d, q["rej"], 1 - q["rej"]); high, top = q["rh"] + q["ah"], np.where(d, q["rh"], q["ah"])  # noqa: E731
    share = {"LOW": half(q["low"]), "HIGH": half(high)}; ok = {"LOW": half(q["low_ok"]), "HIGH": half(top)}; share["MEDIUM"], ok["MEDIUM"] = 100 - sum(share.values()), half(hit) - sum(ok.values())
    firm = q["rej"] - np.where(d, q["low_ok"], q["low"] - q["low_ok"]); a, b = 20 * firm[d].mean(), 980 * firm[~d].mean()
    return {**{k: (share[k], 100 * ok[k] / max(share[k], 1e-9)) for k in ("LOW", "MEDIUM", "HIGH")}, "gate": (a + b, a)}


def orders(g):
    """TODAY with the seats asked in every order, and with every seat asked: how often HIGH is right."""
    fits, got = [(te, L.calibrate(NOW, rows, L.y[rows], NOW[te])) for _, rows, te in L.draws(g, 40)], []
    for o in (*itertools.permutations(range(3)), None):
        seen, q = np.zeros(N), {k: np.zeros(N) for k in ("rej", "rh", "ah")}
        for te, E in fits:
            if o is None:
                lam, clash = E.sum(1), (E >= L.LN2).any(1) & (E <= -L.LN2).any(1); rej, high = lam < L.tau[te], ~clash & ((lam >= L.A) | (lam <= L.B))
            else:
                rej, high, _, _ = L.today(E[:, o], L.tau[te])
            seen[te] += 1; q["rej"][te] += rej; q["rh"][te] += rej & high; q["ah"][te] += ~rej & high
        got.append(one({k: v / seen for k, v in q.items()})["right"])
    return min(got[:-1]), max(got[:-1]), got[-1]


def same_share(job):
    """TODAY with its lines moved by the factor that gives the wanted share of HIGH."""
    g, aim = job; lo, hi = 1., 5.
    for _ in range(16):
        mid = (lo + hi) / 2; lo, hi = (mid, hi) if one(L.moved(g, mid))["high"] > aim else (lo, mid)
    q = L.moved(g, hi); return one(q)["high"], q, hi


if __name__ == "__main__":
    main()
