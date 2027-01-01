"""The main numbers of score_sure.py again with other code: raw answers of Haiku and Jev, the fits of ../2026-12-25_jev-1.16/recompute116.py, lists walked
change by change, and a bootstrap that draws the changes themselves. No model call.

    py second_sure.py [folder with answers.jsonl]        # second.log, about half a minute"""
import json
import math
import re
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE.parent / "2026-12-31_warf-vs-one-jev"))
import second as X2  # noqa: E402  (main guarded)
from second import Q  # noqa: E402

OUT, rng, SHARES = [], np.random.default_rng(4242), np.arange(2, 101)


def say(s):
    OUT.append(s); print(s, flush=True)


def walk(parts):
    """Right decisions in % for each share in SHARES. parts: per project (how sure, right); equal values in drawn order."""
    hit, n = np.zeros(len(SHARES)), np.zeros(len(SHARES))
    for sure, ok in parts:
        o = np.lexsort((rng.random(len(sure)), -np.round(sure, 9))); c = np.r_[0, np.cumsum(ok[o])]; k = np.rint(SHARES * len(o) / 100).astype(int); hit += c[k]; n += k
    return 100 * hit / n


def alone(parts, level=90, times=25):
    q = np.mean([walk(parts) for _ in range(times)], 0); return int(SHARES[q >= level].max(initial=0)), q


def boot(a, b, kinds, draws=1000):
    """Bootstrap of the difference at 90% right and on the surest half, the same changes drawn for both sides."""
    x = []
    for _ in range(draws):
        pick = [np.concatenate([rng.choice(np.flatnonzero(k == c), (k == c).sum()) for c in (True, False)]) for k in kinds]; u, v = (walk([(s[i], o[i]) for (s, o), i in zip(z, pick)]) for z in (a, b)); x.append((SHARES[u >= 90].max(initial=0) - SHARES[v >= 90].max(initial=0), u[48] - v[48]))
    return np.percentile(np.array(x, float), [2.5, 97.5], axis=0)


def rank_auc(risk, bad):
    o = np.argsort(risk); v, r = risk[o], np.zeros(len(risk)); i = 0
    while i < len(v):
        j = i
        while j < len(v) and v[j] == v[i]:
            j += 1
        r[o[i:j]] = (i + j + 1) / 2; i = j
    return 100 * (r[bad].sum() - bad.sum() * (bad.sum() + 1) / 2) / (bad.sum() * (~bad).sum())


def logit(X, y, T):
    mu, sd = X.mean(0), X.std(0); sd[sd == 0] = 1; k = X.shape[1] + 1; w = Q.newton(np.column_stack([np.ones(len(X)), (X - mu) / sd]), y, np.zeros(k), np.r_[1e-6, np.ones(k - 1)])
    return np.column_stack([np.ones(len(T)), (T - mu) / sd]) @ w - math.log(y.mean() / (1 - y.mean()))


def main(folder):
    got = {}
    for l in (folder / "answers.jsonl").open(encoding="utf-8"):
        x = json.loads(l); two = [s.strip() for s in x["reply"].strip().split("\n") if s.strip()][1]; n = int(re.findall(r"\d+", two)[0]); got[x["id"]] = (x["reply"].strip().upper().startswith("REJECT"), min(max(n, .5), 99.5))
    D, lo, hi, side = X2.load(), -.6264, .4904, lambda r, no, bad: (np.where((r < 0) == no, np.abs(r), 0), no == bad); W, H, J, LW, LH, B, bads, m1, h1 = [], [], [], [], [], [], [], [], []  # noqa: E731
    for p, x in D.items():
        bad = ~x["clean"]; use = np.array([i in got for i in x["id"]]); R = np.column_stack([x["r"][s, "new"] for s in "BLC"]); fold = Q.folds(bad.astype(int), 300)
        no, num = (np.array([got[i][k] for i in x["id"] if i in got]) for k in (0, 1)); r = np.log((100 - num) / num); b, R, tau, f = bad[use], R[use], x["tau"][use], fold[use]; first = np.clip(R, lo, hi).sum(1) - tau < 0
        W.append(side(R.mean(1), first, b)); H.append(side(r, no, b)); J.append(side(R[:, 0], R[:, 0] < 0, b)); bads.append(b); m1.append(R.mean(1)); h1.append(r)
        e = sum(X2.evidence(R[:, k], ~b, f) for k in range(3)) - tau; LW.append((np.abs(e), (e < 0) == b)); e = X2.evidence(r, ~b, f) - tau; LH.append((np.abs(e), (e < 0) == b)); B.append((R, r[:, None], no[:, None].astype(float), x["F"][use][:, :5], tau))
    say(f"{sum(map(len, bads))} changes, {sum(b.sum() for b in bads)} defects")
    for name, a, b in (("no labels", W, H), ("labels of the project", LW, LH)):
        (u, qa), (v, qb) = alone(a), alone(b); e = boot(a, b, bads); say(f"{name}: all decisions WaRF {qa[-1]:.2f}%, Haiku {qb[-1]:.2f}%; alone at 90% right WaRF {u}%, Haiku {v}%, {u - v:+d} [{e[0, 0]:+.0f}, {e[1, 0]:+.0f}]; surest half {qa[48]:.1f} against {qb[48]:.1f}%, [{e[0, 1]:+.1f}, {e[1, 1]:+.1f}]")
    u, q = alone(J); say(f"one Jev, BOUNDARY: {q[-1]:.2f}%, alone {u}%")
    S = [[], []]
    for j, b in enumerate(bads):
        for k, cols in enumerate((lambda z: np.hstack([z[0], z[3]]), lambda z: np.hstack([z[1], z[2], z[3]]))):
            e = logit(np.vstack([cols(z) for i, z in enumerate(B) if i != j]), np.concatenate([~c for i, c in enumerate(bads) if i != j]).astype(float), cols(B[j])) - B[j][4]; S[k].append((np.abs(e), (e < 0) == b))
    (u, qa), (v, qb) = alone(S[0]), alone(S[1]); e = boot(S[0], S[1], bads); say(f"size told, weights from the other projects: all decisions WaRF {qa[-1]:.2f}%, Haiku {qb[-1]:.2f}%; alone WaRF {u}%, Haiku {v}%, {u - v:+d} [{e[0, 0]:+.0f}, {e[1, 0]:+.0f}]")
    a, b = (np.mean([rank_auc(-r, c) for r, c in zip(z, bads)]) for z in (m1, h1)); say(f"order alone (AUC): WaRF {a:.1f}, Haiku {b:.1f}")
    for name, r, z in (("WaRF", m1, W), ("Haiku", h1, H)):
        g = [((np.array(x) >= math.log(18)) | (np.array(x) <= math.log(1 / 9.5))) & (s > 0) for x, (s, _) in zip(r, z)]; say(f"beyond the limits for HIGH: {name} {100 * np.mean(np.concatenate(g)):.0f}% of the changes, {100 * np.mean(np.concatenate([o[k] for k, (_, o) in zip(g, z)])):.0f}% right")
    (folder / "second.log").write_bytes(("\n".join(OUT) + "\n").encode("utf-8"))


if __name__ == "__main__":
    main(Path(sys.argv[1]) if sys.argv[1:] else HERE)
