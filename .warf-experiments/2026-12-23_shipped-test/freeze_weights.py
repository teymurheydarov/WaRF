"""The ready-made weights (README.md, "Weights"): fitted once on the 6,000 natural-mix changes of Blender, Krita and
Cataclysm-DDA, before any project of this test is cloned. No model call.

    py freeze_weights.py     # Python 3.9 with numpy; writes weights.json once, never over an existing file

A set of weights is applied to the raw inputs: Lambda = bias + sum(weight * input), APPROVE iff Lambda >= tau.
SHIPPED: three seats, size, file type and four interactions; SEATS: the three seats alone; DIFF: size and file type
alone, no Jev answer.
"""
import json
import math
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PLAN = HERE.parent / "2026-12-23_diff-fit-plan"
ns = {"__file__": str(PLAN / "design_checks.py"), "__name__": "design_checks"}
exec((PLAN / "design_checks.py").read_text(encoding="utf-8"), ns)
NAMES = ["BOUNDARY", "LOCATE", "CHECKLIST", "ln(1+added)", "ln(1+removed)", "ln(1+hunks)", "header", "test",
         "seats*ln(1+added)", "seats*ln(1+hunks)", "seats*header", "seats*test"]      # seats = mean of the three
ARMS = {"SHIPPED": list(range(12)), "SEATS": [0, 1, 2], "DIFF": [3, 4, 5, 6, 7]}


def raw_fit(R, cols):
    Z = ns["design"](R, "SIZE+TYPE")[:, cols]
    y = np.array([0.0 if x["defective"] else 1.0 for x in R])
    mu, sd = Z.mean(0), Z.std(0)
    w = ns["fit"](np.hstack([np.ones((len(Z), 1)), (Z - mu) / sd]), y)
    base = math.log((y.sum() + 1) / (len(y) - y.sum() + 1))
    c = w[1:] / sd
    return {"bias": float(w[0] - (c * mu).sum() - base), "weights": {NAMES[i]: float(v) for i, v in zip(cols, c)}}


def margins(R, W):
    """Lambda - tau; REJECT iff < 0."""
    Z = ns["design"](R, "SIZE+TYPE")
    return W["bias"] + sum(v * Z[:, NAMES.index(k)] for k, v in W["weights"].items()) - np.array([x["tau"] for x in R])


if __name__ == "__main__":
    out = HERE / "weights.json"
    if out.exists():
        raise SystemExit("weights.json exists: the weights are frozen")
    SETS = ns["SETS"]
    # control: the same code, leaving one project out, gives the plan's numbers
    got = [int(((margins(R, raw_fit([x for q, Q in SETS.items() if q != p for x in Q], ARMS["SHIPPED"])) < 0)
                == np.array([x["defective"] for x in R])).sum()) for p, R in SETS.items()]
    print("leave-one-project-out, right of 2,000:", got)
    assert got == [1577, 1520, 1561]
    allR = [x for R in SETS.values() for x in R]
    W = {a: raw_fit(allR, c) for a, c in ARMS.items()}
    out.write_text(json.dumps({"fitted_on": {p: len(R) for p, R in SETS.items()}, "date": "2026-12-23", "arms": W}, indent=1),
                   encoding="utf-8")
    print(json.dumps(W, indent=1))
