"""Idea 2 (README.md): a list sorted by risk, on the old versions and on Jev 1.16. No model call.

    py list116.py            # Python 3.9 with numpy; list116.log, list116.json

Changes with the same risk count as randomly ordered (the expected share). The table of 24 December (check45_use.py) sorted
them in the order of the file, where the defects of a fold stand first; it is reproduced once that way and then corrected."""
import json

import numpy as np

import labels116 as L

C, HERE, EXP = L.C, L.HERE, L.EXP
RATE, BUDGETS, REPS = .02, (.05, .10, .20), 2000
CAPPED, MEAN = "no labels, by Lambda", "no labels, mean log-odds"
SIZE, LARGE, SMALL = "size and type, no Jev", "largest change first", "smallest change first"
out, res = [], {}


def say(s=""):
    out.append(s); print(s, flush=True)


def expected(key, d, w, budgets=BUDGETS):
    """Share of the defects within the first budgets (shares of the total weight w) of the list sorted by key, lowest first;
    equal keys in random order. d and w may carry how often a change was drawn (bootstrap)."""
    _, g = np.unique(key, return_inverse=True)
    W, T = np.bincount(g, w), np.bincount(g, d)
    return 100 * np.interp(budgets, np.r_[0, np.cumsum(W) / W.sum()], np.r_[0, np.cumsum(T) / T.sum()])


def main():
    S = L.both(); P = [p for p in C.P6 for _ in S["old"][p]]; pj = np.array([C.P6.index(p) for p in P])
    cat = lambda f, v: np.concatenate([f(S[v][p]) for p in C.P6])                                    # noqa: E731
    y, tau = cat(lambda R: C.arr(R)[0], "old"), cat(lambda R: C.arr(R)[2], "old"); d = y == 0
    churn = cat(lambda R: np.array([x["added"] + x["removed"] for x in R], float), "old")
    keys = {}
    for v in S:
        ru = [L.rules(S[v][p]) for p in C.P6]
        keys.update({(v, CAPPED): np.concatenate([m["NO LABELS"] for m in ru]), (v, MEAN): cat(L.seats, v).mean(1) - tau,
                     (v, "PANEL3"): np.concatenate([m["PANEL3"] for m in ru]), (v, "MOS"): np.concatenate([m["MOS"] for m in ru]),
                     (v, "one seat (BOUNDARY)"): cat(lambda R: np.array([x["e"]["BOUNDARY"] - x["tau"] for x in R]), v)})
        for a, want in L.KNOWN[v].items():
            m = keys[v, CAPPED if a == "NO LABELS" else a]; assert (int((m[d] < 0).sum()), int((m[~d] < 0).sum())) == want, (v, a)
    keys[SIZE] = cat(lambda R: C.oof(R, C.arr(R)[3][:, 3:16]), "old"); keys[LARGE], keys[SMALL] = -churn, churn
    old = {r["id"]: r["vote"] == "REJECT" for f in ("2026-12-08_haiku-vs-jev/haiku_answers.jsonl", "2026-12-17_haiku-seat-confirm/haiku_answers_dev.jsonl")
           for r in C.lines(EXP / f)}
    nat = {r["id"]: r["vote"] == "REJECT" for r in C.lines(EXP / "2026-12-24_haiku-natural-mix" / "haiku_answers_nat.jsonl")}
    keys["Haiku"] = np.array([-1.0 if (old if x["defective"] else nat)[x["id"]] else 1.0 for p in C.P6 for x in S["old"][p]])
    assert (int((keys["Haiku"][d] < 0).sum()), int((keys["Haiku"][~d] < 0).sum())) == (2609, 706)
    say("control: PANEL3, MOS, NO LABELS and Haiku give the known counts")
    name = lambda a: a if isinstance(a, str) else f"{a[1]}, {a[0]}"                                  # noqa: E731

    w = np.where(d, RATE / d.sum(), (1 - RATE) / (~d).sum())
    def per_line(m):                                                                                 # noqa: E306
        return -(1 / (1 + np.exp(np.clip(m, -30, 30)) * (1 - RATE) / RATE)) / (churn + 1)
    line = {a: churn if a == SMALL else per_line(m) for a, m in keys.items() if a != LARGE}

    rec = json.loads((C.HERE / "check45.json").read_text(encoding="utf-8")); say("\nThe table of 24 December, old versions, 2% defects: riskiest 5 / 10 / 20% of the changes")
    for a, r in (("one seat (BOUNDARY)",) * 2, ("PANEL3",) * 2, ("MOS",) * 2, (SIZE,) * 2):
        m = keys[a] if a in keys else keys["old", a]; o = np.argsort(m, kind="mergesort"); cw = np.cumsum(w[o]); found = np.cumsum(d[o]) / d.sum()
        v = [100 * float(found[np.searchsorted(cw, b)]) for b in BUDGETS]; assert np.allclose(v, rec[f"found {r} 0.02"]), (a, v, rec[f"found {r} 0.02"])
        e, ln = expected(m, d, w), expected(line[a] if a in line else line["old", a], d, w * churn)[1]
        say(f"  {a:<22} recorded " + " / ".join(f"{x:.1f}" for x in v) + "   ties in random order " + " / ".join(f"{x:.1f}" for x in e)
            + f"   changes that share their risk with others {100 * np.mean(np.unique(m, return_counts=True)[1][np.unique(m, return_inverse=True)[1]] > 1):.0f}%"
            + f"   10% of the lines: recorded {rec[f'lines {r} risk per line 0.02'][1]:.1f}, now {ln:.1f}")
    rng = np.random.default_rng(20261226); z = np.array([expected(rng.random(len(d)), d, w) for _ in range(300)])
    say(f"control: random order {z[:, 0].mean():.1f} / {z[:, 1].mean():.1f} / {z[:, 2].mean():.1f}% of the defects in 5 / 10 / 20% of the changes")

    strata = [np.where((pj == i) & (d == k))[0] for i in range(6) for k in (True, False)]            # bootstrap: how often each change is drawn
    cnt = np.zeros((REPS, len(d)))
    for s in strata:
        cnt[:, s] = rng.multinomial(len(s), np.full(len(s), 1 / len(s)), size=REPS)
    B, Bl = {}, {}
    for a, m in keys.items():
        B[a] = np.array([expected(m, d * c, w * c)[1] for c in cnt])
        if a in line:
            Bl[a] = np.array([expected(line[a], d * c, w * c * churn)[1] for c in cnt])
    each = lambda m, cost: np.array([expected(m[pj == i], d[pj == i], np.where(d, RATE / d[pj == i].sum(), (1 - RATE) / (~d[pj == i]).sum())[pj == i] * cost[pj == i])[1] for i in range(6)])  # noqa: E731,E501
    one = np.ones(len(d))
    say("\n2% of the changes carry a defect. Share of the defects among the riskiest 5 / 10 / 20% of the changes; found in 10% of the changed lines")
    for a, m in keys.items():
        e = expected(m, d, w); row = {"changes": e.tolist(), "per project 10%": each(m, one).tolist(), "biggest tie": float(100 * w[m == np.unique(m)[np.argmax(np.bincount(np.unique(m, return_inverse=True)[1]))]].sum())}
        t = f"  {name(a):<34} " + " / ".join(f"{x:4.1f}" for x in e) + "%"
        if a in line:
            x = expected(line[a], d, w * churn)[1]; row["lines 10%"] = float(x); row["lines per project"] = each(line[a], churn).tolist(); t += f"   lines {x:4.1f}%"
        else:
            t += "   lines    - "
        if a not in (LARGE, SMALL):
            f, fa = (m[d] < 0).mean(), (m[~d] < 0).mean(); row["reject right"] = 100 * RATE * f / (RATE * f + (1 - RATE) * fa); row["rejected"] = 100 * (RATE * f + (1 - RATE) * fa)
            t += f"   REJECT on {row['rejected']:.0f}% of the changes, right in {row['reject right']:.1f}%"
        res[name(a)] = row; say(t + f"   own list per project, mean {np.mean(row['per project 10%']):.1f}%")
    say(f"  largest group of changes with one and the same risk: " + ", ".join(f"{n} {res[n]['biggest tie']:.1f}%" for n in (f"{CAPPED}, old", f"{CAPPED}, 1.16", f"{MEAN}, 1.16", "PANEL3, 1.16")))

    def versus(a, b, lines=False):
        K, X = (line, Bl) if lines else (keys, B); c = churn if lines else one
        g = expected(K[a], d, w * c)[1] - expected(K[b], d, w * c)[1]; lo, hi = np.percentile(X[a] - X[b], [2.5, 97.5]); pr = each(K[a], c) - each(K[b], c)
        res[f"{name(a)} - {name(b)}" + (" (lines)" if lines else "")] = [g, lo, hi, pr.tolist()]
        say(f"  {'10% of the lines  ' if lines else '10% of the changes'}  {name(a)} minus {name(b)}: {g:+.1f} points [{lo:+.1f}, {hi:+.1f}], ahead in {(pr > 0).sum()} of 6 projects (" + " / ".join(f"{x:+.0f}" for x in pr) + ")")
        return lo > 0 and (pr > 0).sum() >= 5
    N = ("1.16", MEAN)
    say("\nRULE: the list without labels on 1.16, by the mean log-odds")
    ok = [versus(N, LARGE), versus(N, SIZE, True), versus(N, SMALL, True)]
    say("  " + ("worth a plan" if all(ok) else "NOT worth a plan") + f" (parts: {ok})")
    say("\nFurther comparisons (descriptive)")
    versus(N, SIZE); versus(N, ("1.16", CAPPED)); versus(("1.16", "PANEL3"), N); versus(("1.16", "PANEL3"), N, True); versus(("1.16", "MOS"), N); versus(("1.16", "MOS"), N, True)
    versus(("1.16", "MOS"), SIZE); versus(N, "Haiku"); versus(N, "Haiku", True)
    for a in (MEAN, "PANEL3", "MOS"):
        versus(("1.16", a), ("old", a)); versus(("1.16", a), ("old", a), True)
    (HERE / "list116.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    (HERE / "list116.log").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
