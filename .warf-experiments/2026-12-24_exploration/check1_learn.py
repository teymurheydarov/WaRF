"""Check 1, second part (README.md): WaRF's last step fitted on labels from git history instead of judged labels.

    py check1_learn.py      # after check1_filter.py; check1_learn.log, check1_learn.json

Tested on the judged defects and clean changes of the held-out fold, as always. Only the training labels change:
  judged       the project's judged defects (what PANEL3 and MOS use today)
  git          a random blamed change is a "defect"; the project's own share of wrong ones
  git, best 50% / best 25%   only the blamed changes the filter scores best, with the share of wrong ones measured there
Wrong ones are stood in for by the project's size-matched clean changes (stored Jev answers); the real ones are the judged
defects that pass the filter. The clean training changes are the same everywhere; no judge ever saw them."""
import json

import numpy as np

import common as C

DRAWS = 5
out, res = [], {}


def say(s=""):
    out.append(s); print(s, flush=True)


def main():
    sets = C.load(text=False); M = C.references(sets)
    say("control: PANEL3 and MOS reproduce the known counts")
    stored = C.lines(C.EXP / "2026-12-18_outside-literature" / "rows.jsonl")
    F = json.loads((C.HERE / "filter_scores.json").read_text(encoding="utf-8"))
    COL = {"size and type": C.ns["COLS"]["SIZE+TYPE"], "MOS": C.ns["COLS"]["MOS"]}
    sources = ("judged", "git", "git, best 50%", "git, best 25%")
    A = {(s, a, d): {} for s in sources for a in ("PANEL3", *COL) for d in range(DRAWS if s != "judged" else 1)}
    for p, R in sets.items():
        names = {p, {"rdb": "rocksdb", "ddb": "duckdb", "pp": "ppsspp"}.get(p, p)}
        wrong = C.SS.vectors([x for x in stored if x["project"] in names and not x["defective"]])
        assert len(wrong) == len(R) // 2, (p, len(wrong), {x["project"] for x in stored})
        y, f, tau, V = C.arr(R)
        sc = np.array([F[p][x["id"].rsplit(":", 1)[0]][0] if x["defective"] else np.nan for x in R])
        allsc = np.array([v[0] for v in F[p].values()]); real = np.array([v[1] for v in F[p].values()])
        cut = {"git": -np.inf, "git, best 50%": np.quantile(allsc, .5), "git, best 25%": np.quantile(allsc, .75)}
        pure = {s: float(real[allsc >= c].mean()) for s, c in cut.items()}
        res[f"purity {p}"] = pure
        for (s, a, d) in A:
            m = np.zeros(len(R)); rng = np.random.default_rng([20261224, d, C.P6.index(p), sources.index(s)]); used = []
            for k in range(10):
                tr = f != k; te = [x for x, t in zip(R, ~tr) if t]
                clean = [x for x, t in zip(R, tr & (y == 1)) if t]
                D = np.where(tr & (y == 0))[0]
                if s == "judged":
                    lab = [R[i] for i in D]
                else:
                    D = D[sc[D] >= cut[s]]; q = pure[s]
                    bad = round(len(D) * (1 - q) / q)
                    if bad > len(wrong):                            # not enough stand-ins: fewer real ones, same share
                        bad = len(wrong); D = rng.choice(D, round(bad * q / (1 - q)), replace=False)
                    lab = [R[i] for i in D] + [wrong[i] for i in rng.choice(len(wrong), bad, replace=False)]
                used.append(len(lab))
                T = lab + clean; t = np.r_[np.zeros(len(lab)), np.ones(len(clean))]
                if a == "PANEL3":
                    m[~tr] = C.ns["margins_panel3"](T, t, te)
                else:
                    Z = np.array([x["v"] for x in T])[:, COL[a]]
                    m[~tr] = C.fit_apply(Z, t, V[~tr][:, COL[a]], tau[~tr])
            A[(s, a, d)][p] = m
            if a == "PANEL3" and d == 0:
                res[f"labels {p} {s}"] = float(np.mean(used))
    say("\nShare of real defects among the labels, and labels per fit (blender / krita / cataclysm / rdb / ddb / pp)")
    for s in sources[1:]:
        say(f"  {s:<14} " + " / ".join(f"{100 * res[f'purity {p}'][s]:.0f}%" for p in sets) + "   labels " + " / ".join(f"{res[f'labels {p} {s}']:.0f}" for p in sets))
    NL, P3 = {p: M[p]["NO LABELS"] for p in sets}, {p: M[p]["PANEL3"] for p in sets}
    say(f"\nBalanced accuracy, 8,400 changes. No labels {C.ba(sets, NL):.2f}; PANEL3 with judged labels {C.ba(sets, P3):.2f}")
    say("mean of the draws; in brackets the draw in the middle against no labels and against PANEL3 with judged labels")
    for s in sources:
        for a in ("PANEL3", *COL):
            runs = [A[k] for k in A if k[0] == s and k[1] == a]; b = [C.ba(sets, r) for r in runs]
            mid = runs[int(np.argsort(b)[len(b) // 2])]; n, q = C.compare(sets, mid, NL), C.compare(sets, mid, P3)
            res[f"{s} | {a}"] = {"ba": float(np.mean(b)), "min": min(b), "max": max(b), "no_labels": n, "panel3": q}
            say(f"  {s:<14} {a:<14} {np.mean(b):.2f} ({min(b):.2f} to {max(b):.2f})  [{n['gain']:+.2f}, {n['u']}:{n['v']}, p {n['p']:.1g}; "
                f"{q['gain']:+.2f}, {q['u']}:{q['v']}, p {q['p']:.2g}]  against no labels per project " + " / ".join(f"{v:+.1f}" for v in n["per"].values()))
    (C.HERE / "check1_learn.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    (C.HERE / "check1_learn.log").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
