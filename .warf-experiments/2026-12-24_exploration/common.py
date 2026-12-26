"""Shared data of the free checks (README.md): the 8,400 natural-mix changes with diff text, date and file, and the three
stored reference rules. No model call. Python 3.9 with numpy."""
import json
import math
import re
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP / "2026-12-23_shipped-test"))
import score_shipped as SS  # noqa: E402  (main guarded)
ns, mcnemar, holm, SEATS = SS.ns, SS.mcnemar, SS.holm, SS.SEATS
SEP = "\n\n" + "─" * 60 + "\n"
SRC = {"blender": ("big-blender", "2026-12-20_mos-unmatched"), "krita": ("big-krita", "2026-12-22_mos-krita"),
       "cataclysm": ("big-cataclysm", "2026-12-22_mos-pooled"), "rdb": ("rdb-set", "2026-12-23_shipped-test/rdb"),
       "ddb": ("ddb-set", "2026-12-23_shipped-test/ddb"), "pp": ("pp-set", "2026-12-23_shipped-test/pp")}
P6 = tuple(SRC)
KNOWN = {"PANEL3": (3211, 1037), "MOS": (3286, 927)}


def lines(p):
    return [json.loads(l) for l in Path(p).open(encoding="utf-8") if l.strip()]


def load(text=True):
    """{project: rows}, each row with v (MOS's 20 columns) and, if text, diff, date and file."""
    sets = dict(ns["SETS"])
    sh = lines(EXP / "2026-12-23_shipped-test" / "rows.jsonl")
    for p in ("rdb", "ddb", "pp"):
        sets[p] = SS.vectors([x for x in sh if x["project"] == p])
    if text:
        for p, (d, c) in SRC.items():
            I = {x["id"]: x for x in lines(EXP / d / "items.jsonl") + lines(EXP / c / "clean_items.jsonl")}
            for x in sets[p]:
                it = I[x["id"]]
                x["diff"], x["date"], x["file"] = it["code"].split(SEP)[0], it["date"], it["file"]
    return sets


def fit_apply(Z, y, T, tau, sd=1.0):
    """MOS's last step (design_checks.margins) on given columns: margin on T, REJECT iff < 0; y = 1 for clean."""
    mu, s = Z.mean(0), Z.std(0)
    s[s == 0] = 1.0
    w = ns["fit"](np.hstack([np.ones((len(Z), 1)), (Z - mu) / s]), y, sd=sd)
    base = math.log((y.sum() + 1) / (len(y) - y.sum() + 1))
    return np.hstack([np.ones((len(T), 1)), (T - mu) / s]) @ w - base - tau


def arr(R):
    """y (1 = clean), fold, tau, MOS columns."""
    return (np.array([0.0 if x["defective"] else 1.0 for x in R]), np.array([x["fold"] for x in R]),
            np.array([x["tau"] for x in R]), np.array([x["v"] for x in R]))


def oof(R, cols):
    """Ten-fold margins of the last step on the matrix cols."""
    y, f, tau, _ = arr(R)
    m = np.zeros(len(R))
    for k in range(10):
        tr, te = f != k, f == k
        m[te] = fit_apply(cols[tr], y[tr], cols[te], tau[te])
    return m


def references(sets):
    """{project: {rule: margin}} of NO LABELS, PANEL3, MOS; stops unless the known counts come out."""
    lo, hi = SS.cap()
    M, got = {}, {a: [0, 0] for a in KNOWN}
    for p, R in sets.items():
        y, _, tau, V = arr(R)
        M[p] = {"NO LABELS": np.array([sum(min(hi, max(lo, v)) for v in x["r"].values()) for x in R]) - tau,
                "PANEL3": np.array([sum(x["e"].values()) for x in R]) - tau, "MOS": oof(R, V)}
        for a in KNOWN:
            got[a][0] += int((M[p][a][y == 0] < 0).sum()); got[a][1] += int((M[p][a][y == 1] < 0).sum())
    assert {a: tuple(v) for a, v in got.items()} == KNOWN, got
    return M


def compare(sets, A, B):
    """Two {project: margin}: gain in points, right alone A : B, exact McNemar p, gain per project."""
    u = v = n = 0
    per = {}
    for p, R in sets.items():
        d = arr(R)[0] == 0
        a, b = (A[p] < 0) == d, (B[p] < 0) == d
        x, z = int((a & ~b).sum()), int((b & ~a).sum())
        u, v, n = u + x, v + z, n + len(R)
        per[p] = 100 * (x - z) / len(R)
    return {"gain": 100 * (u - v) / n, "u": u, "v": v, "p": mcnemar(u, v), "per": per}


def ba(sets, A):
    n = sum(len(R) for R in sets.values())
    return 100 * sum(int(((A[p] < 0) == (arr(R)[0] == 0)).sum()) for p, R in sets.items()) / n


def auc(score, pos):
    """P(score of a positive > score of a negative), ties half."""
    s, pos = np.asarray(score, float), np.asarray(pos, bool)
    o = np.argsort(s, kind="mergesort"); r = np.empty(len(s)); r[o] = np.arange(1, len(s) + 1)
    for val in np.unique(s[o][:-1][np.diff(s[o]) == 0]) if len(s) > 1 else []:
        r[s == val] = r[s == val].mean()
    k = pos.sum()
    return float((r[pos].sum() - k * (k + 1) / 2) / (k * (len(s) - k)))


WORD = re.compile(r"[A-Za-z_][A-Za-z_0-9]*|[-+*/=<>!&|]{1,3}")
CAMEL = re.compile(r"[A-Z]+(?![a-z])|[A-Z]?[a-z]+")


def tokens(diff):
    """Words of the added (+) and removed (-) lines, whole and split at case and underscores; no path, no context."""
    out = []
    for l in diff.split("\n"):
        if l[:1] not in "+-" or l.startswith(("+++", "---")) or not l:
            continue
        for w in WORD.findall(l[1:]):
            out.append(l[0] + w)
            parts = CAMEL.findall(w)
            if len(parts) > 1:
                out += [l[0] + q.lower() for q in parts]
    return out


def tfidf(docs, min_df=3, dim=6000):
    """Row-normalized (1 + ln tf) idf matrix of token lists; vocabulary = the most frequent dim tokens."""
    df = {}
    for d in docs:
        for w in set(d):
            df[w] = df.get(w, 0) + 1
    voc = {w: i for i, w in enumerate(sorted((w for w, c in df.items() if c >= min_df), key=lambda w: (-df[w], w))[:dim])}
    X = np.zeros((len(docs), len(voc)), np.float32)
    for i, d in enumerate(docs):
        for w in d:
            j = voc.get(w)
            if j is not None:
                X[i, j] += 1
    X = np.where(X > 0, 1 + np.log(np.maximum(X, 1)), 0) * np.log(len(docs) / np.array([df[w] for w in voc]))[None, :]
    n = np.linalg.norm(X, axis=1, keepdims=True); n[n == 0] = 1
    return (X / n).astype(np.float64)


def ridge(K, t, tr, te, lam=1.0):
    """Kernel ridge regression of the +-1 target t: scores on te."""
    a = t[tr].mean()
    return K[np.ix_(te, tr)] @ np.linalg.solve(K[np.ix_(tr, tr)] + lam * np.eye(len(tr)), t[tr] - a) + a
