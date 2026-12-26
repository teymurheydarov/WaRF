"""Evidence panel vs persona panel on the development sets (stored answers, no call; exploratory, post hoc).

Sets and views as view_overlap.py. Repetition 0 of the 10 folds; every fit on the nine training folds.
Arms:
  B        BOUNDARY alone (Platt evidence >= tau)
  PANEL3   persona/question panel: BOUNDARY + LOCATE + CHECKLIST, Platt evidences summed (WaRF's rule)
  EVID-SUM evidence panel: BOUNDARY + NEW + OLD + REV, Platt evidences summed (WaRF's rule; OLD missing -> 0)
  EVID-LR  the same four views, logistic weights fitted on the training folds (as ../jev-forms/score_multi.py)
Also: for the triples {BOUNDARY, LOCATE, CHECKLIST} and {BOUNDARY, OLD, REV} (changes with OLD only), each seat
deciding alone: all-three-wrong rate against the independent product, and 2-of-3 majority error against the
independence prediction.

    python evidence_panel.py      # writes evidence_panel.log
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP / "jev-regions"))
sys.path.insert(0, str(EXP / "jev-forms"))
import score_regions as R  # noqa: E402
import score_multi as M  # noqa: E402
from warf.calibration import fit_logistic, _logit  # noqa: E402

H, cross = R.H, R.cross
P3 = ("BOUNDARY", "LOCATE", "CHECKLIST")
EV = ("BOUNDARY", "NEW", "OLD", "REV")
out = []


def say(s=""):
    out.append(s); print(s, flush=True)


def mcnemar(a, b):
    n = a + b
    return min(1.0, 2 * sum(math.comb(n, k) for k in range(min(a, b) + 1)) / 2 ** n) if n else 1.0


rev = M.rev_answers()
pool = {a: [] for a in ("B", "PANEL3", "EVID-SUM", "EVID-LR")}   # (right, defective)
trip = {"persona": [], "evidence": []}                            # per change: tuple of three wrong flags
for name, proj in R.FILES.items():
    D = H.PROJ[name]
    new, old = R.regions(proj)
    views = {s: D["R"][s] for s in P3}
    views.update({"NEW": new, "OLD": old, "REV": rev})
    pred = {a: {} for a in pool}
    wrong = {v: {} for v in views}
    for k, test in enumerate(D["folds"][0]):
        train = [i for f in D["folds"][0][:k] + D["folds"][0][k + 1:] for i in f]
        fits = {}
        for v, ans in views.items():
            tr = [i for i in train if i in ans]
            fits[v] = cross.fit_platt([ans[i] for i in tr], [D["Y"][i] for i in tr])
        ev = lambda v, i: fits[v].evidence(views[v][i]) if i in views[v] else 0.0  # noqa: E731
        ys = [D["Y"][i] for i in train]
        bias0 = _logit((sum(1 for y in ys if y == 1) + 1) / (len(ys) + 2))
        w = fit_logistic([[1.0] + [ev(v, i) for v in EV] for i in train], ys, 1.0)
        for i in test:
            t = D["tau"][i]
            pred["B"][i] = ev("BOUNDARY", i) >= t
            pred["PANEL3"][i] = sum(ev(s, i) for s in P3) >= t
            pred["EVID-SUM"][i] = sum(ev(v, i) for v in EV) >= t
            pred["EVID-LR"][i] = w[0] - bias0 + sum(wv * ev(v, i) for wv, v in zip(w[1:], EV)) >= t
            for v in views:
                if i in views[v]:
                    wrong[v][i] = (ev(v, i) >= t) != (D["Y"][i] == 1)
    ids = D["ids"]
    say(f"\n=== {name}")
    right = {a: {i: pred[a][i] == (D["Y"][i] == 1) for i in ids} for a in pool}
    for a in pool:
        say(f"  {a:<9} BA {100 * cross.ba(D, pred[a]):5.1f}%")
        pool[a] += [(right[a][i], D["Y"][i] != 1) for i in ids]
    for i in ids:
        trip["persona"].append(tuple(wrong[s][i] for s in P3))
        if i in wrong["OLD"]:
            trip["evidence"].append((wrong["BOUNDARY"][i], wrong["OLD"][i], wrong["REV"][i]))

say("\n=== pooled (2,400 changes; BA = mean of the per-class accuracies)")
for a, rows in pool.items():
    d = [r for r, y in rows if y]; c = [r for r, y in rows if not y]
    say(f"  {a:<9} BA {100 * (sum(d) / len(d) + sum(c) / len(c)) / 2:5.1f}%")
for a in ("EVID-SUM", "EVID-LR"):
    for b in ("PANEL3", "B"):
        x = sum(1 for (r1, _), (r2, _) in zip(pool[a], pool[b]) if r1 and not r2)
        y = sum(1 for (r1, _), (r2, _) in zip(pool[a], pool[b]) if r2 and not r1)
        say(f"  {a} vs {b}: right only in {a} {x}, only in {b} {y}, exact McNemar p {mcnemar(x, y):.3g}")

say("\n=== error overlap of the triples, each seat deciding alone")
for t, rows in trip.items():
    n = len(rows)
    p = [sum(r[j] for r in rows) / n for j in range(3)]
    allw = sum(all(r) for r in rows) / n
    maj = sum(sum(r) >= 2 for r in rows) / n
    ind_maj = sum(math.prod(p[j] if s else 1 - p[j] for j, s in enumerate(pat))
                  for pat in ((1, 1, 0), (1, 0, 1), (0, 1, 1), (1, 1, 1)))
    say(f"  {t:<9} n {n}; seat errors {p[0]:.3f} / {p[1]:.3f} / {p[2]:.3f}; all three wrong {allw:.3f} "
        f"(independent {math.prod(p):.3f}); 2-of-3 majority {maj:.3f} (independent {ind_maj:.3f})")
(HERE / "evidence_panel.log").write_text("\n".join(out) + "\n", encoding="utf-8")
