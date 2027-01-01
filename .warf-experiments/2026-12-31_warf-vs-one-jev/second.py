"""The main numbers again without the other programs of this folder or any WaRF code: from the raw answers, with the reader, the fits and the
folds of ../2026-12-25_jev-1.16/recompute116.py. Only the list of the changes sent without their function text comes from data.npz.

    py second.py        # second.log"""
import itertools
import json
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE.parent / "2026-12-25_jev-1.16"))
import recompute116 as Q  # noqa: E402  (main guarded)

EXP, NEW = Q.EXP, Q.EXP / "2026-12-29_diff-alone" / "new.jsonl"


def load():
    z = np.load(HERE / "data.npz"); short = set(z["id"][z["drop"]].tolist()); text, bare = Q.answers([Q.HERE / "new.jsonl", Q.HERE / "full.jsonl"]), Q.answers([NEW]); D = {}
    for p, (d, c, n, files) in Q.SRC.items():
        I = [x for x in Q.lines(EXP / d / "items.jsonl") if x["kind"] == "defective"] + Q.lines(EXP / c / "clean_items.jsonl")[:n]; old = Q.answers(EXP / c / f for f in files); F, churn = zip(*map(Q.features, I))
        now = {(x["id"], s): (bare if x["id"] in short else text)[x["id"], s] for x in I for s in Q.S}; other = {(x["id"], s): (text if x["id"] in short else bare).get((x["id"], s), text[x["id"], s]) for x in I for s in Q.S}
        D[p] = {"id": [x["id"] for x in I], "clean": np.array([x["kind"] == "clean" for x in I]), "F": np.array(F), "churn": np.array(churn, float), "tau": np.array([math.log((1 + Q.THETA[x["domain"]]) / (1 - Q.THETA[x["domain"]])) for x in I]),
                "r": {**{(s[0], v): np.array([Q.lo(A[x["id"], s]) for x in I]) for v, A in (("new", now), ("old", old), ("other", other)) for s in Q.S}}}
    return D


def evidence(r, clean, fold):
    e = np.zeros(len(r)); y = clean.astype(float)
    for k in range(10):
        tr, te = fold != k, fold == k; w = Q.newton(np.column_stack([np.ones(tr.sum()), r[tr]]), y[tr], np.array([0., 1.]), np.array([1., 1.])); e[te] = w[0] + w[1] * r[te] - math.log((y[tr].sum() + 1) / (tr.sum() - y[tr].sum() + 1))
    return e


def surest(margin, right, share, rng, times=40):
    """The share of right decisions among the surest part: the list walked change by change, equal margins in drawn order."""
    n = int(round(share * len(margin))); return np.mean([right[np.lexsort((rng.random(len(margin)), -np.round(np.abs(margin), 9)))[:n]].sum() for _ in range(times)]), n


def main():
    D = load(); rng = np.random.default_rng(5); say = Q.say; names = list(D)
    seats = {"panel": [("B", "new"), ("L", "new"), ("C", "new")], "LOCATE": [("L", "new")], "BOUNDARY": [("B", "new")], "MIX5": [("B", "new"), ("L", "new"), ("C", "new"), ("B", "old"), ("L", "old")],
             "SAME5": [("B", "new"), ("L", "new"), ("C", "new"), ("B", "other"), ("L", "other")], "MIX3": [("B", "old"), ("L", "new"), ("C", "new")], "B+L": [("B", "new"), ("L", "new")], "FOUR": [("L", "new"), ("C", "new"), ("B", "old"), ("L", "old")]}
    six = [(s, v) for v in ("new", "old") for s in "BLC"]; subsets = [c for n in range(1, 6) for c in itertools.combinations(six, n)]; other_gain = {"MIX5": [], "SAME5": [], "MIX3": [], "B+L": [], "FOUR": [], "LOCATE": []}
    for seed in (300, 1, 2, 3, 4, 5, 6):
        E = {p: {k: evidence(r, x["clean"], Q.folds((~x["clean"]).astype(int), seed)) for k, r in x["r"].items()} for p, x in D.items()}
        right = lambda ks: np.concatenate([((sum(E[p][k] for k in ks) - x["tau"]) < 0) != x["clean"] for p, x in D.items()])  # noqa: E731
        R = {n: right(ks) for n, ks in seats.items()}
        if seed == 300:
            for a, b in (("panel", "LOCATE"), ("panel", "BOUNDARY"), ("MIX5", "panel"), ("SAME5", "panel"), ("MIX3", "panel"), ("B+L", "panel"), ("MIX5", "SAME5")):
                u, v = int((R[a] & ~R[b]).sum()), int((R[b] & ~R[a]).sum()); say(f"{a} {100 * R[a].mean():.2f}% against {b} {100 * R[b].mean():.2f}%: {u} : {v}, {100 * (u - v) / 8400:+.2f}, p {Q.exact(u, v):.2g}")
            each = {c: right(c).reshape(-1) for c in subsets}; cut = np.cumsum([0, *[len(x["clean"]) for x in D.values()]]); got = np.zeros(8400, bool); chosen = []
            for j in range(6):
                rest = lambda c: np.mean([each[c][cut[i]:cut[i + 1]].mean() for i in range(6) if i != j]); c = max(subsets, key=lambda c: (rest(c), -len(c))); got[cut[j]:cut[j + 1]] = each[c][cut[j]:cut[j + 1]]; chosen.append("+".join(a + b for a, b in c))  # noqa: E731
            u, v = int((got & ~R["panel"]).sum()), int((R["panel"] & ~got).sum()); say(f"seats chosen on the other five projects: {100 * got.mean():.2f}%, {u} : {v}, {100 * (u - v) / 8400:+.2f}, p {Q.exact(u, v):.2g}; {chosen}")
            for s in (.3, .5, .7):
                line = []
                for n in ("panel", "LOCATE", "BOUNDARY"):
                    g = [surest(sum(E[p][k] for k in seats[n]) - x["tau"], ((sum(E[p][k] for k in seats[n]) - x["tau"]) < 0) != x["clean"], s, rng) for p, x in D.items()]; line.append(f"{n} {100 * sum(a for a, _ in g) / sum(b for _, b in g):.2f}")
                say(f"with labels, surest {100 * s:.0f}%: " + ", ".join(line))
        else:
            for n in other_gain:
                other_gain[n].append(100 * (R[n].mean() - R["panel"].mean()))
    say("six other fold splits, gain over the panel: " + "; ".join(f"{n} {min(g):+.2f} to {max(g):+.2f}" for n, g in other_gain.items()))
    lo, hi = -.6264, .4904                                               # what a seat without labels counts at most, as in the stored sessions
    for s in (.1, .3, .5, .7):
        line = []
        for n in ("today", "uncapped", "B", "L", "C"):
            g = []
            for p, x in D.items():
                r = np.array([x["r"][a, "new"] for a in "BLC"]); cap = np.clip(r, lo, hi).sum(0) - x["tau"]; m = {"today": cap, "uncapped": r.mean(0), "B": r[0], "L": r[1], "C": r[2]}[n]; dec = (cap if n in ("today", "uncapped") else m) < 0
                g.append(surest(m, dec != x["clean"], s, rng))
            line.append(f"{n} {100 * sum(a for a, _ in g) / sum(b for _, b in g):.1f}")
        say(f"without labels, surest {100 * s:.0f}%: " + ", ".join(line))
    for level in (85, 90):                                               # the largest surest part with that share of right decisions, walked percent by percent
        line = []
        for n in ("today", "uncapped", "B", "L", "C"):
            G = []
            for p, x in D.items():
                r = np.array([x["r"][a, "new"] for a in "BLC"]); cap = np.clip(r, lo, hi).sum(0) - x["tau"]; m = {"today": cap, "uncapped": r.mean(0), "B": r[0], "L": r[1], "C": r[2]}[n]; G.append((m, ((cap if n in ("today", "uncapped") else m) < 0) != x["clean"]))
            best = 0
            for s in range(2, 101):
                g = [surest(m, ok, s / 100, rng, 5) for m, ok in G]; best = s if 100 * sum(a for a, _ in g) / sum(b for _, b in g) >= level else best
            line.append(f"{n} {best}%")
        say(f"without labels, decided alone with {level}% right: " + ", ".join(line))
    clean_all = np.concatenate([x["clean"] for x in D.values()]); line = []
    for n in ("mean", "B", "L", "C", "size"):                            # unread share at 5% of the defects lost, 2% defects: the list walked change by change from the safest
        key = np.concatenate([{"mean": np.mean([x["r"][a, "new"] for a in "BLC"], 0), "size": -x["churn"]}.get(n, x["r"].get((n, "new"))) for x in D.values()]); got = []
        for _ in range(60):
            o = np.lexsort((rng.random(len(key)), -key)); c = clean_all[o]; stop = np.searchsorted(np.cumsum(~c), .05 * 4200, side="right"); got.append(100 * (.98 * c[:stop].sum() / 4200 + .02 * (~c[:stop]).sum() / 4200))
        line.append(f"{n} {np.mean(got):.1f}%")
    say("unread at 5% of the defects lost: " + ", ".join(line))
    ses = {s["artifact"]: s for f in ("new", "full") for s in Q.lines(Q.HERE / f"{f}.jsonl")}; tau = {i: t for x in D.values() for i, t in zip(x["id"], x["tau"])}; clean = {i: c for x in D.values() for i, c in zip(x["id"], x["clean"])}
    lam = {i: sum(v["evidence"] for v in s["votes"]) for i, s in ses.items()}; level = {i: "LOW" if abs(lam[i] - tau[i]) < math.log(2) else "MEDIUM" for i in ses}; say(f"printed level rebuilt from the evidence: equal in {sum(level[i] == ses[i]['confidence'] for i in ses)} of {len(ses)}; "
        f"largest |evidence| {max(map(abs, lam.values())):.2f}, HIGH needs 2.25; HIGH printed {sum(s['confidence'] == 'HIGH' for s in ses.values())} times")
    for k in ("LOW", "MEDIUM"):
        g = [(ses[i]["decision"] == "APPROVE") == clean[i] for i in ses if ses[i]["confidence"] == k]; say(f"  {k}: {len(g)} changes, {100 * np.mean(g):.1f}% right")
    keys = {"panel": lambda x: np.mean([x["r"][s, "new"] for s in "BLC"], 0), "LOCATE": lambda x: x["r"]["L", "new"], "BOUNDARY": lambda x: x["r"]["B", "new"], "panel + old B, L": lambda x: np.mean([x["r"][k] for k in seats["MIX5"]], 0), "size": lambda x: -x["churn"]}
    for n, key in keys.items():                                          # equal size, type and project, defect by defect
        hit = []
        for x in D.values():
            r, kind = key(x), x["F"][:, 3] * 2 + x["F"][:, 4]
            for i in np.where(~x["clean"])[0]:
                c = np.where(x["clean"] & (kind == kind[i]) & (np.abs(x["churn"] - x["churn"][i]) <= .1 * np.maximum(x["churn"], x["churn"][i])))[0]
                if len(c):
                    hit.append(np.mean((r[i] < r[c]) + .5 * (r[i] == r[c])))
        say(f"equal size: {n} {100 * np.mean(hit):.1f} ({len(hit)} defects)")
    (HERE / "second.log").write_bytes(("\n".join(Q.out) + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
