"""Addendum to score_history.py, written after its result (stored answers, no calls).

The history block changed PANEL3's decisions on only 13-30 changes per project. Questions this raises:
  1. Does Jev read the block at all? Within-class correlation of each seat's log-odds with and without it, and the
     mean shift of p(REJECT) by the file's fixes in the past year (fix_365 = 0, 1, 2+) and for new files.
  2. Positive control: can score_history's primary analysis see a real gain on the matched changes? A synthetic
     arm whose BOUNDARY log-odds carry extra label information, r + 0.5 y (y = +1 clean, -1 defective), the
     other seats unchanged; its gain over PANEL3 on the matched changes must be clearly positive.

    python addendum.py      # writes addendum.log"""
import json
import math
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import score_history as S  # noqa: E402
from warf.calibration import approve_logodds  # noqa: E402
H, Hs = S.H, S.Hs

out = []


def say(s=""):
    out.append(s); print(s, flush=True)


def p_of(r):
    return 1 / (1 + math.exp(r))     # r = ln((1 - p) / p)


for name, D in H.PROJ.items():
    short = Hs.SHORT[name]
    ids = D["ids"]
    RH = {s: {} for s in S.P3}
    for l in (HERE / f"sessions_hist_{short}.jsonl").open(encoding="utf-8"):
        r = json.loads(l)
        for v in r["votes"]:
            if v["agent"] in RH:
                RH[v["agent"]][r["artifact"]] = approve_logodds(min(0.99, max(0.01, v["p_reject"])))
    hist = {json.loads(l)["id"]: json.loads(l) for l in (HERE / f"history_{short}.jsonl").open(encoding="utf-8")}
    say(f"\n=== {name}")
    for s in S.P3:
        cors = [statistics.correlation([D["R"][s][i] for i in ids if D["Y"][i] == y], [RH[s][i] for i in ids if D["Y"][i] == y])
                for y in (-1, 1)]
        groups = {"new file": [i for i in ids if hist[i]["new_path"]],
                  "fix_365 = 0": [i for i in ids if not hist[i]["new_path"] and hist[i]["fix_365"] == 0],
                  "fix_365 = 1": [i for i in ids if hist[i]["fix_365"] == 1],
                  "fix_365 >= 2": [i for i in ids if hist[i]["fix_365"] >= 2]}
        shifts = "; ".join(f"{g} ({len(v)}) {statistics.fmean(p_of(RH[s][i]) - p_of(D['R'][s][i]) for i in v):+.3f}"
                           for g, v in groups.items() if v)
        say(f"  {s:<9} within-class corr. without/with history {sum(cors) / 2:.3f}; mean shift of p(REJECT): {shifts}")
    pairs = json.loads((HERE / f"matched_{short}.json").read_text(encoding="utf-8"))["pairs"]
    mids = [d for d, _ in pairs] + [c for _, c in pairs]
    R0 = {s: D["R"][s] for s in S.P3}
    Rsyn = dict(R0); Rsyn["BOUNDARY"] = {i: R0["BOUNDARY"][i] + 0.5 * D["Y"][i] for i in ids}
    b0 = [S.ba(D, S.predict(D, R0, S.folds_of(mids, D["Y"], rep)), mids) for rep in range(5)]
    bs = [S.ba(D, S.predict(D, Rsyn, S.folds_of(mids, D["Y"], rep)), mids) for rep in range(5)]
    say(f"  positive control on the matched changes: PANEL3 {100 * sum(b0) / 5:.1f}%, synthetic arm "
        f"{100 * sum(bs) / 5:.1f}% ({100 * (sum(bs) - sum(b0)) / 5:+.1f}, mean of 5)")

(HERE / "addendum.log").write_text("\n".join(out) + "\n", encoding="utf-8")
