"""The mixed variant (the function context dropped only where it repeats the diff) again without after.py, score_alone.py or power_alone.py:
from the raw answers, with an own test for repetition and the fits of ../2026-12-25_jev-1.16/recompute116.py. No call.

    py mixed_second.py > mixed_second.log        # Python 3.9 with numpy"""
import re
import sys
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "2026-12-25_jev-1.16"))
import recompute116 as Q  # noqa: E402
import recompute_alone as T  # noqa: E402
A, B = Q.answers([T.OLD / "new.jsonl", T.OLD / "full.jsonl"]), Q.answers([T.HERE / "new.jsonl"])
BAR = "─" * 60
def new_lines(code):
    """Non-empty lines of the function text that stand nowhere among the diff's unchanged and added lines."""
    if BAR not in code: return None
    top, bottom = code.split("\n\n" + BAR + "\n", 1); have = set()
    for l in top.splitlines():
        if re.match(r"\+(?!\+\+)| ", l): have.add(l[1:].rstrip("\r"))
    return [l for l in bottom.splitlines()[1:] if l.strip() and l.rstrip("\r") not in have]
D, kinds = [], []
for p, (d, c, n, _) in Q.SRC.items():
    I = [x for x in Q.lines(Q.EXP / d / "items.jsonl") if x["kind"] == "defective"] + Q.lines(Q.EXP / c / "clean_items.jsonl")[:n]
    k = [None if (z := new_lines(x["code"])) is None else bool(z) for x in I]; kinds += k
    pick = {"with": lambda i, a: A, "alone": lambda i, a: B if a is not None else A, "mixed": lambda i, a: B if a is False else A}
    D.append({"y": np.array([float(x["kind"] == "clean") for x in I]), "F": np.array([Q.features(x)[0] for x in I]),
              "tau": np.array([Q.math.log((1 + Q.THETA[x["domain"]]) / (1 - Q.THETA[x["domain"]])) for x in I]),
              **{m: np.array([[Q.lo(f(x["id"], a)[x["id"], s]) for s in Q.S] for x, a in zip(I, k)]) for m, f in pick.items()}})
print("none / repeats / adds:", sum(k is None for k in kinds), sum(k is False for k in kinds), sum(k is True for k in kinds))
y = np.concatenate([x["y"] for x in D]); d = y == 0; tau = np.concatenate([x["tau"] for x in D]); rng = np.random.default_rng(3)
for m in ("mixed", "alone"):
    G = []
    for seed in (300, *range(1, 7)):
        ok = {k: np.concatenate([(Q.verdicts(x[k], x["F"], x["y"], x["tau"], Q.folds(1 - x["y"], seed))[0] < 0) == (x["y"] == 0) for x in D]) for k in (m, "with")}
        G.append(100 * (ok[m].mean() - ok["with"].mean()))
        if seed == 300: print(f"{m}: panel {100 * ok['with'].mean():.2f} -> {100 * ok[m].mean():.2f}")
    print(f"   other fold splits {min(G[1:]):+.2f} to {max(G[1:]):+.2f}")
    r = {k: np.concatenate([x[k] for x in D]) for k in (m, "with")}
    f = {k: (np.clip(v, .5 * np.log(.2 / .7), .5 * np.log(.8 / .3)).sum(1) - tau < 0) == d for k, v in r.items()}
    l = {k: np.mean([T.top_tenth(v.mean(1) - tau, d, rng) for _ in range(200)]) for k, v in r.items()}
    print(f"   without labels {100 * f['with'].mean():.2f} -> {100 * f[m].mean():.2f}; list {l['with']:.1f} -> {l[m]:.1f}")
