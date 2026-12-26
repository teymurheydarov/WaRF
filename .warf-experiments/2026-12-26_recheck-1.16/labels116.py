"""Idea 1 (README.md): WaRF's last step fitted on labels from git history, on the old versions and on Jev 1.16. No model call.

    py labels116.py            # Python 3.9 with numpy; labels116.log, labels116.json; one process per project

Everything but the version is taken from ../2026-12-24_exploration (check1_learn.py, controls.py "labels"), down to the seeds,
so the old numbers must come out exactly. New is only where the answers of the stand-ins for wrong labels come from:
  A  the stand-ins of 24 December; on 1.16 with the answers of a similar clean change (three old answers, size, file type)
  B  the changes the judges really rejected; on both versions with the answers of a clean change of similar size and type"""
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
sys.path.insert(0, str(EXP / "2026-12-24_exploration"))
import common as C  # noqa: E402

DRAWS, NEAR = 5, 5
SOURCES = ("judged", "git", "git, best 50%", "git, best 25%")           # the order gives the seeds of 24 December
COL = {"size and type": C.ns["COLS"]["SIZE+TYPE"], "MOS": C.ns["COLS"]["MOS"]}
ARMS = ("PANEL3", *COL)
CASES = ("any", "the more suspicious half", "the less suspicious half", "the least suspicious third")
KNOWN = {"old": {"PANEL3": (3211, 1037), "MOS": (3286, 927), "NO LABELS": (3274, 1253)},
         "1.16": {"PANEL3": (3191, 952), "MOS": (3312, 877), "NO LABELS": (3418, 1224)}}
MAIN = ("git, best 50%", "size and type")
out, res = [], {}


def say(s=""):
    out.append(s); print(s, flush=True)


def both():
    """{version: {project: rows}} in the same order."""
    old, new = C.load(text=False), {}
    for x in C.lines(EXP / "2026-12-25_jev-1.16" / "rows116.jsonl"):
        new.setdefault(x["project"], []).append(x)
    new = {p: C.SS.vectors(new[p]) for p in old}
    assert all([x["id"] for x in old[p]] == [x["id"] for x in new[p]] and [x["fold"] for x in old[p]] == [x["fold"] for x in new[p]] for p in old)
    return {"old": old, "1.16": new}


def rules(R):
    """NO LABELS, PANEL3 and MOS of one project; REJECT iff < 0."""
    lo, hi = C.SS.cap(); _, _, tau, V = C.arr(R)
    return {"NO LABELS": np.array([sum(min(hi, max(lo, v)) for v in x["r"].values()) for x in R]) - tau,
            "PANEL3": np.array([sum(x["e"].values()) for x in R]) - tau, "MOS": C.oof(R, V)}


def seats(R):
    return np.array([[x["r"][s] for s in C.SEATS] for x in R])


def columns(r, F):
    """MOS's 20 columns from the seats' answers r and the 13 diff numbers F."""
    return np.hstack([r, F, r.mean(1, keepdims=True) * F[:, [0, 2, 3, 4]]])


def distance(Q, X, qt, xt):
    """Euclidean on standardized columns; another file type only if nothing else is left."""
    s = X.std(0); s[s == 0] = 1
    return np.sqrt((((Q / s)[:, None, :] - (X / s)[None, :, :]) ** 2).sum(2)) + 1e3 * (np.asarray(qt)[:, None] != np.asarray(xt)[None, :])


def lender(D, allowed, rng):
    """For each row of D one of its NEAR nearest allowed columns."""
    E = np.where(allowed[None, :], D, np.inf); near = np.argpartition(E, NEAR, axis=1)[:, :NEAR]
    return near[np.arange(len(D)), rng.integers(0, NEAR, len(D))]


def step(arm, r, V, t, rT, VT, tau):
    """Margins of one last step fitted on (r, V, t), t = 1 for clean."""
    if arm != "PANEL3":
        return C.fit_apply(V[:, COL[arm]], t, VT[:, COL[arm]], tau)
    base = math.log((t.sum() + 1) / (len(t) - t.sum() + 1)); m = -tau.astype(float)
    for j in range(3):
        a, b = C.ns["platt"](r[:, j], t); m += a + b * rT[:, j] - base
    return m


def diff_numbers(items):
    """build_rows.py's features of stored items, checked by the caller against the stored rows."""
    import re
    src = (EXP / "2026-12-20_mos-unmatched" / "rows_new.py").read_text(encoding="utf-8")
    ns = {"re": re, "Path": Path}
    exec(src[src.index('SEP = "'):src.index("out = []")] + src[src.index("def ftype"):src.index("def seat_answers")], ns)
    return [ns["feats"](x) for x in items]


def project(p):
    S = both(); R = {v: S[v][p] for v in S}; ip = C.P6.index(p)
    y, f, tau, _ = C.arr(R["old"]); r = {v: seats(R[v]) for v in R}; V = {v: C.arr(R[v])[3] for v in R}; FN = V["old"][:, 3:16]
    ft = np.array([x["ftype"] for x in R["old"]]); size = lambda q: np.log1p([x["added"] + x["removed"] for x in q])  # noqa: E731
    M = {("rules", v, a): m for v in R for a, m in rules(R[v]).items()}

    fs = json.loads((C.HERE / "filter_scores.json").read_text(encoding="utf-8"))[p]
    sc = np.array([fs[x["id"].rsplit(":", 1)[0]][0] if x["defective"] else np.nan for x in R["old"]])
    al, real = np.array([v[0] for v in fs.values()]), np.array([v[1] for v in fs.values()])
    cut = {"git": -np.inf, "git, best 50%": np.quantile(al, .5), "git, best 25%": np.quantile(al, .75)}
    pure = {s: float(real[al >= c].mean()) for s, c in cut.items()}

    A = C.SS.vectors([x for x in C.lines(EXP / "2026-12-18_outside-literature" / "rows.jsonl") if x["project"] == p and not x["defective"]])
    rA, FA = seats(A), np.array([x["v"] for x in A])[:, 3:16]; eA = np.array([sum(x["e"].values()) for x in A])
    cand = {x["base"]: x for x in C.lines(EXP / C.SRC[p][0] / "candidates.jsonl")}
    names = [b for b, (s, t) in fs.items() if not t]; numbers = diff_numbers([cand[b] for b in names])
    known = {x["id"].rsplit(":", 1)[0]: x for x in R["old"] if x["defective"]}
    chk = [b for b in known if b in cand]; again = diff_numbers([cand[b] for b in chk])
    assert len(chk) == len(known) and all(known[b][k] == g[k] for b, g in zip(chk, again) for k in ("added", "removed", "hunks", "ftype", "tok")), p
    FB, sB, tB = C.ns["feats"](numbers), np.array([fs[b][0] for b in names]), [x["ftype"] for x in numbers]
    info = {"pure": pure, "A": [x["added"] + x["removed"] for x in A], "B": {s: [int(x["added"] + x["removed"]) for x, z in zip(numbers, sB) if z >= c] for s, c in cut.items()}}

    clean = y == 1                                                       # who may lend its answers: natural clean changes only
    dA = distance(np.column_stack([rA, size(A)]), np.column_stack([r["old"], size(R["old"])]), [x["ftype"] for x in A], ft)
    dB = distance(FB[:, :3], FN[:, :3], tB, ft)
    dself = {"A": distance(np.column_stack([r["old"], size(R["old"])]), np.column_stack([r["old"], size(R["old"])]), ft, ft), "B": distance(FN[:, :3], FN[:, :3], ft, ft)}
    lend = {(d, k): (lender(dA, clean & (f != k), np.random.default_rng([20261226, 1, d, ip, k])), lender(dB, clean & (f != k), np.random.default_rng([20261226, 2, d, ip, k])))
            for d in range(DRAWS) for k in range(10)}
    ansA = lambda v, d, k: rA if v == "old" else r["1.16"][lend[d, k][0]]                    # noqa: E731
    ansB = lambda v, d, k: r[v][lend[d, k][1]]                                               # noqa: E731

    def run(key, arms, v, pick):
        """pick(k) -> rows of real defects, answers and diff numbers of the wrong ones, rows of clean changes."""
        m = {a: np.zeros(len(y)) for a in arms}
        for k in range(10):
            D, rw, Fw, N = pick(k); te = f == k
            Rr, RV = np.vstack([r[v][D], rw, r[v][N]]), np.vstack([V[v][D], columns(rw, Fw), V[v][N]])
            t = np.r_[np.zeros(len(D) + len(rw)), np.ones(len(N))]
            if key[0] == "permuted":
                t = np.random.default_rng([key[-1], ip, k]).permutation(t)
            for a in arms:
                m[a][te] = step(a, Rr, RV, t, r[v][te], V[v][te], tau[te])
        for a in arms:
            M[(*key, a)] = m[a]

    none = (np.zeros((0, 3)), np.zeros((0, 13)))
    for v in R:
        run(("learn", v, "-", "judged", 0), ARMS, v, lambda k: (np.where((f != k) & ~clean)[0], *none, np.where((f != k) & clean)[0]))
        for d in range(DRAWS):
            for i, s in enumerate(SOURCES[1:], 1):
                for w in ("A", "B", "right ones only"):
                    pool = np.arange(len(A)) if w != "B" else np.where(sB >= cut[s])[0]
                    rng = np.random.default_rng([20261224, d, ip, i] if w != "B" else [20261226, 3, d, ip, i])

                    def pick(k):
                        D = np.where((f != k) & ~clean)[0]; D = D[sc[D] >= cut[s]]; q = pure[s]; bad = round(len(D) * (1 - q) / q)
                        if bad > len(pool):
                            bad = len(pool); D = rng.choice(D, round(bad * q / (1 - q)), replace=False)
                        j = pool[rng.choice(len(pool), bad, replace=False)]; N = np.where((f != k) & clean)[0]
                        return (D, *none, N) if w == "right ones only" else (D, ansA(v, d, k)[j], FA[j], N) if w == "A" else (D, ansB(v, d, k)[j], FB[j], N)
                    run(("learn", v, w, s, d), ARMS, v, pick)

            s = MAIN[0]; q = pure[s]
            for case in CASES:                                          # controls.py "labels": which stand-ins the wrong ones look like
                rng = np.random.default_rng([d, ip])

                def pick(k):
                    order = sorted(range(len(A)), key=lambda i: eA[i]) if v == "old" else list(np.argsort(ansA(v, d, k).mean(1), kind="mergesort"))
                    if case.startswith("the le"):
                        order.reverse()
                    n = len(A) // (1 if case == "any" else 2 if case.endswith("half") else 3)
                    D = np.where((f != k) & ~clean)[0]; D = D[sc[D] >= cut[s]]; bad = round(len(D) * (1 - q) / q)
                    j = np.array(order)[rng.choice(n, bad, replace=bad > n)]
                    return D, ansA(v, d, k)[j], FA[j], np.where((f != k) & clean)[0]
                run(("case", v, case, d), (MAIN[1],), v, pick)
                if case == "any" and v == "1.16":
                    rng = np.random.default_rng([d, ip]); run(("permuted", v, d), (MAIN[1],), v, pick)

            # control: wrong labels on clean changes whose answers are known, once with their true and once with predicted answers
            for w in ("A", "B"):
                for how in ("true", "predicted"):
                    rng, r2 = np.random.default_rng([20261226, 4, d, ip]), np.random.default_rng([20261226, 5, d, ip])

                    def pick(k):
                        D = np.where((f != k) & ~clean)[0]; D = D[sc[D] >= cut[s]]; N = np.where((f != k) & clean)[0]
                        big = np.clip(np.expm1(size([R["old"][i] for i in N])), 1, 100)
                        H = rng.choice(N, min(round(len(D) * (1 - q) / q), len(N) // 2), replace=False, p=big / big.sum()); rest = np.setdiff1d(N, H)
                        ok = np.zeros(len(y), bool); ok[rest] = True
                        return D, r[v][H] if how == "true" else r[v][lender(dself[w][H], ok, r2)], FN[H], rest
                    run(("known", v, w, how, d), ARMS, v, pick)
    return p, M, info


def main():
    S = both(); sets = S["old"]
    with Pool(6) as pool:
        got = {p: (M, info) for p, M, info in pool.map(project, C.P6, chunksize=1)}
    G = lambda *key: {p: got[p][0][key] for p in C.P6}                   # noqa: E731
    for v in KNOWN:
        for a, want in KNOWN[v].items():
            m = G("rules", v, a); c = tuple(sum(int((m[p][C.arr(sets[p])[0] == k] < 0).sum()) for p in sets) for k in (0, 1))
            assert c == want, (v, a, c, want)
    say("control: PANEL3, MOS and NO LABELS give the known counts on both versions")

    def table(key, arm, v):
        ds = [d for d in range(DRAWS) if (*key, d, arm) in got["blender"][0]]
        runs = [G(*key, d, arm) for d in ds]; b = [C.ba(sets, m) for m in runs]; mid = runs[int(np.argsort(b)[len(b) // 2])]
        n, q = C.compare(sets, mid, G("rules", v, "NO LABELS")), C.compare(sets, mid, G("rules", v, "PANEL3"))
        res[" | ".join(map(str, (*key, arm)))] = {"ba": float(np.mean(b)), "min": min(b), "max": max(b), "no_labels": n, "panel3": q}
        return np.mean(b), min(b), max(b), n, q

    rec = json.loads((C.HERE / "check1_learn.json").read_text(encoding="utf-8")); off = 0.0
    for s in SOURCES:
        for a in ARMS:
            b = table(("learn", "old", "-" if s == "judged" else "A", s), a, "old")[0]; off = max(off, abs(b - rec[f"{s} | {a}"]["ba"]))
    say(f"control: the recorded table of 24 December comes out again, largest difference {off:.4f} points")
    assert off < 1e-6
    for case, want in zip(CASES, (75.94, 77.19, 73.82, 72.62)):
        b = table(("case", "old", case), MAIN[1], "old")[0]; assert round(b, 2) == want, (case, b)
    say("control: so do its four cases of wrong labels (75.94, 77.19, 73.82, 72.62)")
    b = [C.ba(sets, G("permuted", "1.16", d, MAIN[1])) for d in range(DRAWS)]; res["permuted"] = b
    say(f"control: permuted labels {np.mean(b):.1f}% ({min(b):.1f} to {max(b):.1f})")
    say("control: wrong labels on clean changes with known answers; accuracy with true and with predicted answers")
    for v in S:
        for w in ("A", "B"):
            for a in ARMS:
                t, q = (table(("known", v, w, h), a, v)[0] for h in ("true", "predicted"))
                say(f"  {v:<5} {w} {a:<14} true {t:.2f}, predicted {q:.2f}, difference {q - t:+.2f}")

    say("\nChanged lines of the wrong labels, 10 / 50 / 90% (blender / krita / cataclysm / rdb / ddb / pp)")
    say("  A, size-matched clean        " + " / ".join("{:.0f}-{:.0f}-{:.0f}".format(*np.percentile(got[p][1]["A"], [10, 50, 90])) for p in C.P6))
    say("  B, rejected, best-scored 50% " + " / ".join("{:.0f}-{:.0f}-{:.0f}".format(*np.percentile(got[p][1]["B"][MAIN[0]], [10, 50, 90])) for p in C.P6))
    for v in S:
        nl, p3 = (C.ba(sets, G("rules", v, a)) for a in ("NO LABELS", "PANEL3"))
        say(f"\n{v}: no labels {nl:.2f}, PANEL3 with judged labels {p3:.2f}")
        say("mean of the draws (lowest to highest); the draw in the middle against no labels and against PANEL3 with judged labels")
        for s in SOURCES:
            for w in (("-",) if s == "judged" else ("A", "B", "right ones only")):
                for a in ARMS:
                    b, l, h, n, q = table(("learn", v, w, s), a, v)
                    say(f"  {s:<14} {w:<15} {a:<14} {b:.2f} ({l:.2f} to {h:.2f})  mean {b - nl:+.2f} / {b - p3:+.2f}  [{n['gain']:+.2f}, {n['u']}:{n['v']}, p {n['p']:.1g}; "
                        f"{q['gain']:+.2f}, {q['u']}:{q['v']}, p {q['p']:.2g}]  per project " + " / ".join(f"{x:+.1f}" for x in n["per"].values()))
        for case in CASES:
            b, l, h, n, q = table(("case", v, case), MAIN[1], v)
            say(f"  wrong ones = {case:<26} {b:.2f} ({l:.2f} to {h:.2f})  mean {b - nl:+.2f} / {b - p3:+.2f}  [{n['gain']:+.2f}, p {n['p']:.1g}; {q['gain']:+.2f}, p {q['p']:.2g}]")
    m, nl, p3 = res[f"learn | 1.16 | A | {MAIN[0]} | {MAIN[1]}"]["ba"], C.ba(sets, G("rules", "1.16", "NO LABELS")), C.ba(sets, G("rules", "1.16", "PANEL3"))
    say(f"\nRULE (stand-ins A, {MAIN[0]}, {MAIN[1]}, 1.16): {m - nl:+.2f} points over no labels (needs +1.5), {m - p3:+.2f} against PANEL3 (needs 0): "
        + ("still useful" if m - nl >= 1.5 and m >= p3 else "NOT useful enough"))
    (HERE / "labels116.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    (HERE / "labels116.log").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
