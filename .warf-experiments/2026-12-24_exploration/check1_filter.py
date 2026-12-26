"""Check 1, first part (README.md): which blamed changes are real defects? Git data only, tested on the unseen project.

    py check1_filter.py      # check1_filter.log, filter_scores.json"""
import glob
import json
import math
import re

import numpy as np

import common as C

out = []
WORDS = {"crash": r"crash|segfault|assert|abort|hang|deadlock|race", "leak": r"leak|use.after|overflow|out.of.bounds|uninit|null",
         "wrong": r"wrong|incorrect|invalid|broken|missing|not working|doesn.t|does not", "regress": r"regress|introduced|broke|since|caused by",
         "build": r"build|compil|warning|error:|link|msvc|gcc|clang|unity", "style": r"clean.?up|refactor|format|style|typo|comment|rename|doc",
         "test": r"\btests?\b|unittest|\bci\b"}


def say(s=""):
    out.append(s); print(s, flush=True)


def nadd(d):
    a = sum(l.startswith("+") and not l.startswith("+++") for l in d.split("\n"))
    r = sum(l.startswith("-") and not l.startswith("---") for l in d.split("\n"))
    return a, r


def row(c):
    diff = c["code"].split(C.SEP)[0]
    head, _, fdiff = c["fix_diff"].partition("\ndiff --git")
    a, r = nadd(diff); fa, fr = nadd(fdiff)
    msg = head.split("\n", 2)[-1].lower()
    b = len(c["blamed_lines"])
    x = [math.log1p(a), math.log1p(r), math.log1p(fa), math.log1p(fr), math.log1p(b), b / max(1, a), b / max(1, fr),
         math.log1p(c["fix_days"]), math.log1p(len(msg)), float(c["commit"][:7] in msg)]
    x += [float(re.search(p, msg) is not None) for p in WORDS.values()]
    x += [float(re.search(WORDS["style"], c["subject"].lower()) is not None), float(re.search(r"fix|bug", c["subject"].lower()) is not None)]
    return x, ["m" + w for w in re.findall(r"[a-z]{3,}", msg)] + ["f" + t for t in C.tokens(fdiff)]


def main():
    X, D, y, pj, base = [], [], [], [], []
    for p, (d, _) in C.SRC.items():
        v = {}
        for f in glob.glob(str(C.EXP / d / "judgements" / "*.jsonl")):
            for j in C.lines(f):
                v[(j["judge"], j["base"])] = j["introduced"]
        for c in C.lines(C.EXP / d / "candidates.jsonl"):
            if ("A", c["base"]) in v:
                x, t = row(c)
                X.append(x); D.append(t); pj.append(p); base.append(c["base"])
                y.append(v[("A", c["base"])] == "yes" and v.get(("B", c["base"])) == "yes")
    X, y, pj = np.array(X), np.array(y), np.array(pj)
    say(f"{len(y)} blamed changes with verdicts, {y.sum()} real ({100 * y.mean():.1f}%)")
    assert len(y) == 10069 and y.sum() == 4496
    T = C.tfidf(D, min_df=20, dim=2500)
    say(f"text matrix {T.shape}")
    scores = {"numbers": np.zeros(len(y)), "words": np.zeros(len(y)), "both": np.zeros(len(y)), "shuffled": np.zeros(len(y))}
    rng = np.random.default_rng(20261224)

    G = {p: T[pj == p].T @ T[pj == p] for p in C.P6}                       # one sum per project, added up below
    Ty = {p: T[pj == p].T @ y[pj == p] for p in C.P6}
    T1 = {p: T[pj == p].sum(0) for p in C.P6}

    def ridge(train, te):
        """Ridge regression of the verdict on the words, fitted on the projects in train, scores for the rows te."""
        m = y[np.isin(pj, train)].mean()
        w = np.linalg.solve(sum(G[q] for q in train) + 3.0 * np.eye(T.shape[1]), sum(Ty[q] - m * T1[q] for q in train))
        return T[te] @ w

    def logit(Z, t, Q):
        mu, s = Z.mean(0), Z.std(0); s[s == 0] = 1
        w = C.ns["fit"](np.hstack([np.ones((len(Z), 1)), (Z - mu) / s]), t.astype(float))
        return np.hstack([np.ones((len(Q), 1)), (Q - mu) / s]) @ w

    for p in C.P6:
        te, tr = np.where(pj == p)[0], np.where(pj != p)[0]
        scores["numbers"][te] = logit(X[tr], y[tr], X[te])
        scores["words"][te] = ridge([q for q in C.P6 if q != p], te)
        inner = np.zeros(len(tr))                       # the words' score of a training row comes from the other projects
        for q in C.P6:
            if q != p:
                a = np.where(pj[tr] == q)[0]
                inner[a] = ridge([s for s in C.P6 if s not in (p, q)], tr[a])
        scores["both"][te] = logit(np.column_stack([X[tr], inner]), y[tr], np.column_stack([X[te], scores["words"][te]]))
        scores["shuffled"][te] = logit(X[tr], rng.permutation(y[tr]), X[te])
    for a, s in scores.items():
        say(f"\n{a}: project, share real, AUC, share real among the best-scored 10 / 25 / 50%")
        tab = []
        for p in C.P6:
            S = pj == p; o = np.argsort(-s[S]); z = y[S][o]
            tab.append([100 * z.mean(), C.auc(s[S], y[S])] + [100 * z[:round(q * len(z))].mean() for q in (.1, .25, .5)])
            say(f"  {p:<10} {tab[-1][0]:5.1f}  {tab[-1][1]:.3f}  " + " / ".join(f"{v:.1f}" for v in tab[-1][2:]))
        m = np.mean(tab, 0)
        say(f"  {'mean':<10} {m[0]:5.1f}  {m[1]:.3f}  " + " / ".join(f"{v:.1f}" for v in m[2:]))
    (C.HERE / "filter_scores.json").write_text(json.dumps({p: {b: [float(s), bool(t)] for b, s, t, q in zip(base, scores["both"], y, pj) if q == p}
                                                           for p in C.P6}), encoding="utf-8")
    (C.HERE / "check1_filter.log").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
