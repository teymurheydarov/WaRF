"""The main numbers again without score_alone.py, rows_alone.py or any WaRF code: from the raw answers, with the fits, folds and features of
../2026-12-25_jev-1.16/recompute116.py, the list by drawing the order of equal risks, and twelve other fold splits.

    py recompute_alone.py            # Python 3.9 with numpy; new.jsonl -> recompute.log
    py recompute_alone.py FOLDER     # the same in FOLDER, for rehearse.py"""
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / "2026-12-25_jev-1.16"
sys.dont_write_bytecode = True
sys.path.insert(0, str(OLD))
import recompute116 as Q  # noqa: E402  (own reader and fits; main guarded)


def top_tenth(risk, d, rng, budget=.10):
    """Defects found in the riskiest tenth of the changes at 2% defects, the list walked change by change, equal risks in drawn order."""
    o = np.lexsort((rng.random(len(risk)), risk)); w = np.where(d, .02 / d.sum(), .98 / (~d).sum())[o]; before = np.cumsum(w) - w
    return 100 * float((d[o] * np.clip((budget - before) / w, 0, 1)).sum() / d.sum())


def main(folder):
    A, B = Q.answers([OLD / "new.jsonl", OLD / "full.jsonl"]), Q.answers([folder / "new.jsonl"]); assert len(A) == 25200 and len(B) == 3 * 6536 and set(B) <= set(A)
    D = {}
    for p, (d, c, n, _) in Q.SRC.items():
        I = [x for x in Q.lines(Q.EXP / d / "items.jsonl") if x["kind"] == "defective"] + Q.lines(Q.EXP / c / "clean_items.jsonl")[:n]
        assert all((("\n" + "─" * 60 + "\n") in x["code"]) == ((x["id"], "LOCATE") in B) for x in I)
        D[p] = {"y": np.array([float(x["kind"] == "clean") for x in I]), "F": np.array([Q.features(x)[0] for x in I]),
                "tau": np.array([Q.math.log((1 + Q.THETA[x["domain"]]) / (1 - Q.THETA[x["domain"]])) for x in I]),
                "r": [np.array([[Q.lo(T[x["id"], s]) for s in Q.S] for x in I]) for T in (A, {**A, **B})]}
    y = np.concatenate([x["y"] for x in D.values()]); d = y == 0; rng = np.random.default_rng(7); gains = []
    for seed in (300, *range(1, 13)):
        right = [np.concatenate([(Q.verdicts(x["r"][k], x["F"], x["y"], x["tau"], Q.folds(1 - x["y"], seed))[0] < 0) == (x["y"] == 0) for x in D.values()]) for k in (0, 1)]
        u, v = int((right[1] & ~right[0]).sum()), int((right[0] & ~right[1]).sum())
        if seed == 300:
            Q.say(f"panel: with the context {right[0][d].sum()} / {(~right[0][~d]).sum()}, diff alone {right[1][d].sum()} / {(~right[1][~d]).sum()}; "
                  f"right alone {u} : {v}, {100 * (u - v) / len(y):+.2f} points, p {Q.exact(u, v):.3g}")
        else:
            gains.append(100 * (u - v) / len(y))
    Q.say(f"twelve other fold splits: gain {min(gains):+.2f} to {max(gains):+.2f}, mean {np.mean(gains):+.2f}")
    risk = [np.concatenate([x["r"][k].mean(1) - x["tau"] for x in D.values()]) for k in (0, 1)]
    s = [np.mean([top_tenth(q, d, rng) for _ in range(300)]) for q in risk]
    Q.say(f"list without labels, riskiest tenth: {s[0]:.1f}% -> {s[1]:.1f}%, {s[1] - s[0]:+.1f} points")
    (folder / "recompute.log").write_text("\n".join(Q.out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else HERE)
