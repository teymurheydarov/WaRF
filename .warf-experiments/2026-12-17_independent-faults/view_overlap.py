"""Error overlap of the stored Jev views with PANEL3's seats on the development sets (stored answers, no call).

Sets: RocksDB, DuckDB, PPSSPP, 800 changes each, as ../jev-headroom/headroom.py loads them.
Views: the PANEL3 seats (BOUNDARY, LOCATE, CHECKLIST) on the diff; NEW and OLD (Jev on the code after and before
the change, ../jev-regions/); REV (the change undone, ../jev-forms/rev_all, rev_answers, probe).
Each view decides alone: its out-of-fold Platt evidence (repetition 0, 10 folds) against tau. Changes without an
answer of a view are left out of that view's rows.
Per view and project: error; P(view wrong | BOUNDARY wrong); Yule's Q of the errors with BOUNDARY;
P(view right | all three PANEL3 seats wrong) = the share of the shared-error floor the view gets right.

    python view_overlap.py      # writes view_overlap.log
"""
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP / "jev-regions"))
sys.path.insert(0, str(EXP / "jev-forms"))
import score_regions as R  # noqa: E402
import score_multi as M  # noqa: E402

H, cross = R.H, R.cross
P3 = ("BOUNDARY", "LOCATE", "CHECKLIST")
out = []


def say(s=""):
    out.append(s); print(s, flush=True)


rev = M.rev_answers()
tot = {}
for name, proj in R.FILES.items():
    D = H.PROJ[name]
    new, old = R.regions(proj)
    views = {s: D["R"][s] for s in P3}
    views.update({"NEW": new, "OLD": old, "REV": rev})
    wrong = {v: {} for v in views}
    for test_k, test in enumerate(D["folds"][0]):
        train = [i for f in D["folds"][0][:test_k] + D["folds"][0][test_k + 1:] for i in f]
        for v, ans in views.items():
            tr = [i for i in train if i in ans]
            fit = cross.fit_platt([ans[i] for i in tr], [D["Y"][i] for i in tr])
            for i in test:
                if i in ans:
                    approve = fit.evidence(ans[i]) - D["tau"][i] >= 0
                    wrong[v][i] = approve != (D["Y"][i] == 1)
    ids = D["ids"]
    floor = [i for i in ids if all(wrong[s][i] for s in P3)]
    say(f"\n=== {name}: {len(ids)} changes; all three PANEL3 seats wrong on {len(floor)} "
        f"({100 * len(floor) / len(ids):.1f}%)")
    say(f"  {'view':<10}{'n':>5}{'error':>8}{'P(w|B w)':>10}{'Yule Q':>8}{'right on floor':>16}")
    for v in views:
        have = [i for i in ids if i in wrong[v]]
        err = sum(wrong[v][i] for i in have) / len(have)
        bw = [i for i in have if wrong["BOUNDARY"][i]]
        n11 = sum(wrong[v][i] and wrong["BOUNDARY"][i] for i in have)
        n00 = sum((not wrong[v][i]) and (not wrong["BOUNDARY"][i]) for i in have)
        n10 = sum(wrong[v][i] and not wrong["BOUNDARY"][i] for i in have)
        n01 = sum((not wrong[v][i]) and wrong["BOUNDARY"][i] for i in have)
        q = (n11 * n00 - n10 * n01) / (n11 * n00 + n10 * n01) if (n11 * n00 + n10 * n01) else float("nan")
        fl = [i for i in floor if i in wrong[v]]
        right_floor = sum(not wrong[v][i] for i in fl)
        say(f"  {v:<10}{len(have):>5}{err:>8.3f}{sum(wrong[v][i] for i in bw) / len(bw):>10.2f}{q:>+8.2f}"
            f"{right_floor:>9} / {len(fl):<4}")
        t = tot.setdefault(v, [0, 0, 0, 0])
        t[0] += sum(wrong[v][i] for i in have); t[1] += len(have); t[2] += right_floor; t[3] += len(fl)

say("\n=== pooled over the three sets")
for v, (w, n, rf, nf) in tot.items():
    say(f"  {v:<10} error {w / n:.3f} on {n}; right on the shared-error floor {rf} / {nf} ({100 * rf / nf:.0f}%)")
(HERE / "view_overlap.log").write_text("\n".join(out) + "\n", encoding="utf-8")
