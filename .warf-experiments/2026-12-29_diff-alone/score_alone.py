"""Does WaRF judge as well with the diff alone? Scored once by the rule of README.md, from stored answers only.

The checks G1 to G4 run first and print nothing about the new answers; a failure stops the script there.

    py score_alone.py            # Python 3.9 with numpy; rows_alone.jsonl -> score.log, score.json
    py score_alone.py --rule     # the rule on made-up results
    py score_alone.py FOLDER     # the same in FOLDER, for rehearse.py"""
import collections
import json
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import power_alone as P  # noqa: E402  (an own Platt fit, the share of the list, the stored rows; main guarded)
MARGIN, LIST_MARGIN, DRAWS = .75, 2.5, 2000            # the two limits of the rule, in points
CAP = (.5 * math.log(.2 / .7), .5 * math.log(.8 / .3))  # what a seat without labels may count at most (warf/engine.py)
ARMS = ("with the context", "diff alone")
BINS = ((0, 3), (4, 10), (11, 30), (31, 100), (101, 10 ** 9))
SAME = ("fold", "defective", "tau", "added", "removed", "hunks", "ftype", "tok", "project")
out, res = [], {}


def say(s=""):
    out.append(s); print(s, flush=True)


def gate(name, ok, text):
    say(f"{name}: {text}: {'PASS' if ok else 'FAIL'}")
    if not ok:
        raise SystemExit(f"{name} failed: no result is read")


def exact(u, v):
    """Two-sided exact McNemar test."""
    n, k = u + v, min(u, v)
    return min(1., 2 * sum(math.exp(math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1) - n * math.log(2)) for i in range(k + 1))) if n else 1.


def auc(risk, d):
    _, g, c = np.unique(risk, return_inverse=True, return_counts=True); rank = np.cumsum(c) - (c - 1) / 2
    return float((rank[g][d].sum() - d.sum() * (d.sum() + 1) / 2) / (d.sum() * (~d).sum()))


def what_it_adds(code):
    """none, repeats (every line of the function context is in the diff already) or adds."""
    diff, sep, rest = code.partition(P.SEP)
    if not sep:
        return "none"
    shown = {l[1:] for l in diff.split("\n") if l[:1] in ("+", " ") and not l.startswith("+++")}
    return "repeats" if all(l in shown for l in rest.split("\n")[1:] if l.strip()) else "adds"


def compare(name, a, b, d, t=None):
    """New verdicts a against stored ones b: gain in points with its 95% interval, right alone, exact p."""
    x, y = ((m < 0) == d for m in (a, b)); t = np.ones(len(d), bool) if t is None else t
    u, v, n = int((x & ~y & t).sum()), int((y & ~x & t).sum()), int(t.sum())
    g, h = 100 * (u - v) / n, 196 * math.sqrt(u + v - (u - v) ** 2 / n) / n
    r = res[name] = {"gain": g, "lo": g - h, "hi": g + h, "u": u, "v": v, "p": exact(u, v), "before": 100 * float(y[t].mean()), "now": 100 * float(x[t].mean()), "n": n}
    say(f"  {name:<46} {r['before']:6.2f}% -> {r['now']:6.2f}%  {g:+.2f} [{g - h:+.2f}, {g + h:+.2f}]  right alone {u} : {v}, p {r['p']:.3g}")
    return r


def decide(gain, lo, p, list_lo):
    """The rule: gain of the panel in points, lower end of its interval, exact p; lower end of the list's interval."""
    better, worse, fine, list_fine = p < .05 and gain > 0, p < .05 and gain < 0, lo > -MARGIN, list_lo > -LIST_MARGIN
    return ("leave the function context out" if (better or fine and not worse) and list_fine else "keep the function context",
            "better" if better else "worse" if worse else f"no loss of more than {MARGIN} points" if fine else f"a loss of more than {MARGIN} points is not excluded",
            f"no loss of more than {LIST_MARGIN} points" if list_fine else f"a loss of more than {LIST_MARGIN} points is not excluded")


def rule():
    for case, want in (((1.0, .5, .001, 0.), "leave"), ((1.0, .5, .001, -3.), "keep"), ((.1, -.44, .7, -1.), "leave"), ((.1, -.44, .7, -2.6), "keep"),
                       ((-.3, -.84, .28, 0.), "keep"), ((-.8, -1.34, .004, 1.), "keep"), ((-.4, -.70, .01, 0.), "keep"), ((.2, -.8, .7, 0.), "keep")):
        got = decide(*case); print(case, "->", "; ".join(got)); assert got[0].startswith(want), (case, got)
    print("rule PASS")


def main(folder):
    D = P.data(); ids = [r["id"] for r in P.lines(P.OLD / "rows116.jsonl")]; old = {r["id"]: r for r in P.lines(P.OLD / "rows116.jsonl")}
    new = {r["id"]: r for r in P.lines(folder / "rows_alone.jsonl")}; d, has = D["y"] == 0, D["has"]; n = len(d)
    R = [np.array([[X[i]["r"][s] for s in P.SEATS] for i in ids]) for X in (old, new)]
    E = [np.array([[X[i]["e"][s] for s in P.SEATS] for i in ids]) for X in (old, new)]
    panel = [e.sum(1) - D["tau"] for e in E]; free = [np.clip(r, *CAP).sum(1) - D["tau"] for r in R]; risk = [P.places(r.mean(1) - D["tau"]) for r in R]
    w = np.where(d, P.RATE / d.sum(), (1 - P.RATE) / (~d).sum())
    count = lambda m: (int((m[d] < 0).sum()), int((m[~d] < 0).sum()))  # noqa: E731
    known = (count(panel[0]), count(free[0]), round(P.share(risk[0], d, w), 1))
    gate("G1", known == ((3191, 952), (3418, 1224), 51.5), f"the stored answers give the known numbers {known}")
    same = sum(all(old[i][k] == new[i][k] for k in SAME) for i in ids)
    kept = int((R[0] == R[1])[~has].all(1).sum())
    gate("G2", same == n == len(new) and kept == 1864, f"same changes, labels, folds and sizes in both arms on {same} of {n}; stored answers kept on {kept} of 1864")
    twice = [P.panel(r, D) for r in R]; off = max(float(np.abs(a - m).max()) for a, m in zip(twice, panel))        # WaRF's fit ends at rounding level,
    gate("G3", off < 1e-5 and all(((a < 0) == (m < 0)).all() for a, m in zip(twice, panel)),                       # up to about 1e-6 from the optimum
         f"a second program's calibration gives the same verdicts and margins in both arms, largest difference {off:.1e}")
    rng, hit = np.random.default_rng(20261229), []
    for _ in range(40):
        y = D["y"].copy()
        for j in range(6):
            y[D["pj"] == j] = rng.permutation(y[D["pj"] == j])
        hit.append(100 * float(((P.panel(R[1], {**D, "y": y}) < 0) == (y == 0)).mean()))
    gate("G4", abs(np.mean(hit) - 50) <= .6, f"permuted labels: {np.mean(hit):.2f}% on average over 40 shuffles (50 +- 0.6)")

    say(f"\nPRIMARY: the panel with labels, {n} changes ({ARMS[0]} -> {ARMS[1]}; balanced accuracy)")
    q = compare("panel", panel[1], panel[0], d)
    say(f"  defects found and false alarms, of 4,200 each: {count(panel[0])} -> {count(panel[1])}; AUC {auc(-panel[0], d):.4f} -> {auc(-panel[1], d):.4f}")
    say("\nLIST without labels: share of the defects in the riskiest 10% of the changes, 2% defects")
    s0, s1 = (P.share(x, d, w) for x in risk); G, boot = P.groups(D), []
    for _ in range(DRAWS):
        c = np.zeros(n)
        for g in G:
            c[g] = rng.multinomial(len(g), np.full(len(g), 1 / len(g)))
        boot.append(P.share(risk[1], d * c, w * c) - P.share(risk[0], d * c, w * c))
    h = 1.96 * float(np.std(boot)); lo, hi = s1 - s0 - h, s1 - s0 + h; res["list"] = {"before": s0, "now": s1, "gain": s1 - s0, "lo": lo, "hi": hi}
    say(f"  {s0:.1f}% -> {s1:.1f}%  {s1 - s0:+.1f} [{lo:+.1f}, {hi:+.1f}]")
    res["decision"], a, b = decide(q["gain"], q["lo"], q["p"], lo)
    say(f"\nDECISION by the rule of 2026-12-29: {res['decision']} (panel: {a}; list: {b})")

    say("\nDESCRIPTIVE")
    compare("panel without labels", free[1], free[0], d)
    for j, s in enumerate(P.SEATS):
        compare(f"{s} alone, calibrated", E[1][:, j] - D["tau"], E[0][:, j] - D["tau"], d)
        say(f"      AUC {auc(-R[0][:, j], d):.4f} -> {auc(-R[1][:, j], d):.4f}; within-class correlation of the answers on the changes with a context "
            f"{np.mean([np.corrcoef(R[0][t, j], R[1][t, j])[0, 1] for t in (has & d, has & ~d)]):.3f}")
    for b_ in (.05, .20):
        say(f"  list, riskiest {b_:.0%}: {P.share(risk[0], d, w, b_):.1f}% -> {P.share(risk[1], d, w, b_):.1f}%")
    churn = np.array([old[i]["added"] + old[i]["removed"] for i in ids], float)
    line = [P.places(-(1 / (1 + np.exp(np.clip(r.mean(1) - D["tau"], -30, 30)) * (1 - P.RATE) / P.RATE)) / (churn + 1)) for r in R]
    say(f"  list by risk per changed line, 10% of the lines: {P.share(line[0], d, w * churn):.1f}% -> {P.share(line[1], d, w * churn):.1f}%")
    code = {x["id"]: x["code"] for a_, c in P.SRC.values() for f in (P.EXP / a_ / "items.jsonl", P.EXP / c / "clean_items.jsonl") for x in P.lines(f)}
    kind = np.array([what_it_adds(code[i]) for i in ids]); assert collections.Counter(kind) == {"none": 1864, "repeats": 3473, "adds": 3063}, collections.Counter(kind)
    for k, t in (("none", "changes without a function context"), ("repeats", "context only repeats the diff"), ("adds", "context adds lines")):
        compare(t, panel[1], panel[0], d, kind == k)
    half = np.array([2 * len(code[i].partition(P.SEP)[2]) >= len(code[i]) for i in ids]); head = np.array([old[i]["ftype"] == "header" for i in ids])
    compare("context at least half of the text", panel[1], panel[0], d, half); compare("header files", panel[1], panel[0], d, head)
    compare("header files with a context", panel[1], panel[0], d, head & has)
    for j, p in enumerate(P.PROJECTS):
        compare(p, panel[1], panel[0], d, D["pj"] == j)
    for l, h in BINS:
        compare(f"{l} to {h} changed lines" if h < 10 ** 9 else f"more than {l - 1} changed lines", panel[1], panel[0], d, (churn >= l) & (churn <= h))
    hint = {json.loads(l)["id"] for l in (P.EXP / "jev-forms" / "sample.jsonl").open(encoding="utf-8")}; seen = np.array([i in hint for i in ids])
    compare(f"without the {seen.sum()} changes of the hint", panel[1], panel[0], d, ~seen)
    compare("the three projects the hint never saw", panel[1], panel[0], d, D["pj"] < 3)
    (folder / "score.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    (folder / "score.log").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    rule() if sys.argv[1:] == ["--rule"] else main(Path(sys.argv[1]) if len(sys.argv) > 1 else HERE)
