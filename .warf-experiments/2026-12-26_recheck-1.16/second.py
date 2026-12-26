"""The main numbers of labels116.py and list116.py again, with other code: reader, diff numbers, Platt and last-step fit of
../2026-12-25_jev-1.16/recompute116.py (written without common.py), own stand-ins, own draws, own fold splits. No model call.

    py second.py            # second.log

Labels: three fold splits x five draws. List: 4,000 invented repositories of 1,000 changes with 20 defects each, drawn from
the 8,400 changes; counted is how many of the 20 defects stand among the first 50, 100 and 200 changes."""
import json
import math
import os
import sys
from multiprocessing import Pool
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP / "2026-12-25_jev-1.16"))
import recompute116 as Q  # noqa: E402  (main guarded)

ST = [*range(8), 16, 17, 18, 19]                 # seats, ln added, ln removed, ln hunks, header, test, and the four products
out = []


def say(s=""):
    out.append(s); print(s, flush=True)


def wide(r, F):
    return np.hstack([r, F, r.mean(1)[:, None] * F[:, [0, 2, 3, 4]]])


def last_step(X, t, T):
    mu, sd = X.mean(0), X.std(0); sd[sd == 0] = 1
    a = lambda A: np.column_stack([np.ones(len(A)), (A - mu) / sd])                                  # noqa: E731
    w = Q.newton(a(X), t, np.zeros(X.shape[1] + 1), np.array([0.] + [1.] * X.shape[1]))
    return a(T) @ w - math.log((t.sum() + 1) / (len(t) - t.sum() + 1))


def project(p):
    d, c, n, files = Q.SRC[p]
    I = [x for x in Q.lines(EXP / d / "items.jsonl") if x["kind"] == "defective"] + Q.lines(EXP / c / "clean_items.jsonl")[:n]
    N = Q.answers([EXP / "2026-12-25_jev-1.16" / f for f in ("new.jsonl", "full.jsonl")]); O = Q.answers(EXP / c / f for f in files)
    F, churn = zip(*map(Q.features, I)); F, churn = np.array(F), np.array(churn, float)
    y = np.array([float(x["kind"] == "clean") for x in I]); tau = np.array([math.log((1 + Q.THETA[x["domain"]]) / (1 - Q.THETA[x["domain"]])) for x in I])
    r = {"old": np.array([[Q.lo(O[x["id"], s]) for s in Q.S] for x in I]), "1.16": np.array([[Q.lo(N[x["id"], s]) for s in Q.S] for x in I])}
    kind = F[:, 3] + 2 * F[:, 4]; right = {}

    fs = json.loads((EXP / "2026-12-24_exploration" / "filter_scores.json").read_text(encoding="utf-8"))[p]
    mid = float(np.quantile([v[0] for v in fs.values()], .5)); best = [v[1] for v in fs.values() if v[0] >= mid]; q = sum(best) / len(best)
    real = np.array([x["kind"] == "defective" and fs[x["id"].rsplit(":", 1)[0]][0] >= mid for x in I])
    W = [x for x in Q.lines(EXP / "2026-12-18_outside-literature" / "rows.jsonl") if x["project"] == p and not x["defective"]]
    FA = np.array([[math.log1p(x["added"]), math.log1p(x["removed"]), math.log1p(x["hunks"]), x["ftype"] == "header", x["ftype"] == "test",
                    *[math.log1p(x["tok"][k]) for k in ("cond", "null", "ret", "err", "mem", "loop", "cmp", "call")]] for x in W], float)
    rA = np.array([[x["r"][s] for s in Q.S] for x in W]); lA = np.log1p([x["added"] + x["removed"] for x in W])
    FB = np.array([Q.features(x)[0] for x in Q.lines(EXP / d / "candidates.jsonl") if x["base"] in fs and not fs[x["base"]][1] and fs[x["base"]][0] >= mid])
    look = {"A": (np.column_stack([rA, lA]), np.column_stack([r["old"], np.log1p(churn)]), FA), "B": (FB[:, :3], F[:, :3], FB)}

    def similar(w, i, allowed, rng):
        """One of the five nearest allowed clean changes of the same file type."""
        U, X, G = look[w]; same = allowed[kind[allowed] == G[i, 3] + 2 * G[i, 4]]
        if len(same) < 5:
            same = allowed
        z = ((X[same] - U[i]) / X[y == 1].std(0)) ** 2
        return same[rng.choice(np.argsort(z.sum(1))[:5])]

    for split in (300, 11, 12):
        f = Q.folds(1 - y, split)
        for v in r:
            lo, hi = .5 * math.log(.2 / .7), .5 * math.log(.8 / .3)
            P, M, _ = Q.verdicts(r[v], F, y, tau, f)
            right["no labels", v, split] = ((np.clip(r[v], lo, hi).sum(1) - tau < 0) == (y == 0)).sum(); right["PANEL3", v, split] = ((P < 0) == (y == 0)).sum()
            if split == 300:
                Z = np.zeros(len(y))
                for k in range(10):
                    Z[f == k] = last_step(F[f != k], y[f != k], F[f == k])
                right["scores", v] = {"no labels, mean log-odds": r[v].mean(1) - tau, "PANEL3": P, "MOS": M, "size and type, no Jev": Z - tau, "largest change first": -churn}
        for draw in range(5):
            rng = np.random.default_rng([77, split, draw, Q.S.index("LOCATE"), list(Q.SRC).index(p)]); m = {(w, v): np.zeros(len(y)) for w in ("A", "B", "permuted") for v in r}
            for k in range(10):
                tr = np.where(f != k)[0]; te = f == k; D, C = tr[real[tr]], tr[y[tr] == 1]; bad = round(len(D) * (1 - q) / q)
                t = np.r_[np.zeros(len(D) + bad), np.ones(len(C))]
                for w in ("A", "B"):
                    j = rng.permutation(len(look[w][2]))[:bad]; g = np.array([similar(w, i, C, rng) for i in j]); G = look[w][2][j]
                    if len(j) < bad:
                        t = np.r_[np.zeros(len(D) + len(j)), np.ones(len(C))]
                    for v in r:
                        ans = rA[j] if (w, v) == ("A", "old") else r[v][g]
                        X = wide(np.vstack([r[v][D], ans, r[v][C]]), np.vstack([F[D], G, F[C]]))[:, ST]; T = wide(r[v][te], F[te])[:, ST]
                        m[w, v][te] = last_step(X, t, T)
                        if w == "A":
                            m["permuted", v][te] = last_step(X, rng.permutation(t), T)
            for a, z in m.items():
                right[(*a, split, draw)] = ((z - tau < 0) == (y == 0)).sum()
    return p, right, y, churn


def main():
    with Pool(6) as pool:
        got = pool.map(project, list(Q.SRC), chunksize=1)
    tot = lambda *key: 100 * sum(R[key] for _, R, _, _ in got) / 8400                               # noqa: E731
    say("Labels from git history, best-scored 50%, last step with size and file type; 3 fold splits x 5 draws")
    for v in ("old", "1.16"):
        nl = tot("no labels", v, 300); assert len({tot("no labels", v, s) for s in (300, 11, 12)}) == 1
        say(f"  {v:<5} no labels {nl:.2f}, PANEL3 " + " / ".join(f"{tot('PANEL3', v, s):.2f}" for s in (300, 11, 12)))
        for w in ("A", "B", "permuted"):
            b = np.array([[tot(w, v, s, d) for d in range(5)] for s in (300, 11, 12)])
            say(f"        {w:<8} {b.mean():.2f} ({b.min():.2f} to {b.max():.2f}); per fold split " + " / ".join(f"{x:.2f}" for x in b.mean(1))
                + (f"; over no labels {b.mean() - nl:+.2f}" if w != "permuted" else ""))

    y = np.concatenate([g[2] for g in got]); churn = np.concatenate([g[3] for g in got]); D, N = np.where(y == 0)[0], np.where(y == 1)[0]
    keys = {(a, v): np.concatenate([g[1]["scores", v][a] for g in got]) for v in ("old", "1.16") for a in got[0][1]["scores", v]}
    rng = np.random.default_rng(5); cnt = {k: np.zeros(3) for k in keys}; eff = {k: np.zeros(2) for k in keys}; reps = 4000
    for _ in range(reps):
        i = np.r_[rng.choice(D, 20, replace=False), rng.choice(N, 980, replace=False)]; tie = rng.random(1000); c = churn[i]
        for k, z in keys.items():
            o = np.lexsort((tie, z[i])); cnt[k] += [(o[:b] < 20).sum() for b in (50, 100, 200)]
            o = np.lexsort((tie, -1 / (1 + np.exp(np.clip(z[i], -30, 30)) * 49) / (c + 1))); inside = np.cumsum(c[o]) <= .1 * c.sum()
            eff[k] += [(o[inside] < 20).sum(), inside.sum()]
    say("\nList: of 20 defects in 1,000 changes, how many stand among the first 50 / 100 / 200; reading 10% of the changed lines, best risk per line first")
    for (a, v), z in cnt.items():
        if v == "old" and a in ("size and type, no Jev", "largest change first"):
            continue
        n = z / reps; e = eff[a, v] / reps
        say(f"  {a + ('' if 'no Jev' in a or 'first' in a else ', ' + v):<32} {n[0]:.1f} / {n[1]:.1f} / {n[2]:.1f}  = {5 * n[0]:.1f} / {5 * n[1]:.1f} / {5 * n[2]:.1f}%"
            + ("" if "first" in a else f"   lines: {e[0]:.1f} defects = {5 * e[0]:.1f}%, in {e[1]:.0f} changes"))
    (HERE / "second.log").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
