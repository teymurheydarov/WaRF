"""After H's result (no calls; not a test): is MULTI's gain over PANEL3 an artefact of how the clean controls were
chosen? Rep-0 out-of-fold decisions of score_multi.predict, compared within file types (source / header / test) and
on the pairs matched on the file's history (../jev-history/matched_*.json), where history no longer separates the
classes. Discordant changes and balanced accuracy per stratum.

    python multi_strata.py      # writes multi_strata.log"""
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(HERE))
import score_multi as M  # noqa: E402
H, R = M.H, M.R

out = []


def say(s=""):
    out.append(s); print(s, flush=True)


def ba(D, pred, ids):
    P = [i for i in ids if D["Y"][i] == -1]; N = [i for i in ids if D["Y"][i] == 1]
    return (sum(not pred[i] for i in P) / len(P) + sum(pred[i] for i in N) / len(N)) / 2


rev = M.rev_answers()
tot = {}
for name, proj in R.FILES.items():
    D = H.PROJ[name]
    _, rold = R.regions(proj)
    pred, _ = M.predict(D, rold, rev, 0)
    right = {a: {i: pred[a][i] == (D["Y"][i] == 1) for i in D["ids"]} for a in pred}
    matched = json.loads((EXP / "jev-history" / f"matched_{proj}.json").read_text(encoding="utf-8"))["pairs"]
    strata = {t: [i for i in D["ids"] if H.ftype(D["items"][i]["file"]) == t] for t in ("source", "header", "test")}
    strata["history-matched pairs"] = [d for d, _ in matched] + [c for _, c in matched]
    say(f"=== {name}")
    for label, ids in strata.items():
        nP = sum(1 for i in ids if D["Y"][i] == -1); nN = len(ids) - nP
        if nP < 15 or nN < 15:
            continue
        n10 = sum(1 for i in ids if right["MULTI"][i] and not right["PANEL3"][i])
        n01 = sum(1 for i in ids if right["PANEL3"][i] and not right["MULTI"][i])
        t = tot.setdefault(label, [0, 0]); t[0] += n10; t[1] += n01
        say(f"  {label:<22} ({nP}/{nN}): PANEL3 {100 * ba(D, pred['PANEL3'], ids):.1f}% -> MULTI "
            f"{100 * ba(D, pred['MULTI'], ids):.1f}%; {n10} vs {n01}")
say("=== summed over the projects (strata with at least 15 of each class)")
for label, (a, b) in tot.items():
    n = a + b
    p = min(1.0, 2 * sum(math.comb(n, k) for k in range(min(a, b) + 1)) / 2 ** n) if n else 1.0
    say(f"  {label:<22} MULTI right only {a}, PANEL3 only {b}, exact McNemar p = {p:.3f}")
(HERE / "multi_strata.log").write_text("\n".join(out) + "\n", encoding="utf-8")
