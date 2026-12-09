"""Score the combination (README.md "Analysis"), from stored answers only.

LOCATE with the commit context: RocksDB sessions_cc_rdb.jsonl (this folder), DuckDB and PPSSPP
../pooled-dev/commit-context/sessions_cc_{ddb,pp}.jsonl (their LOCATE votes); Jev's reading of the old code:
../jev-regions/regions_*.jsonl. The arms are computed with ../jev-regions/score_regions.predict, whose "PANEL3"
arm is the logodds rule over BOUNDARY, LOCATE, CHECKLIST and whose "PANEL3+OLD" arm is the logistic regression on
[pooled evidence, r_old]; given LOCATE-with-commit-context in place of LOCATE they are PANEL3-CC and COMBINED.

    python score_combined.py      # writes score_combined.log, score_combined.json"""
import json
import math
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP / "jev-regions"))
import score_regions as S  # noqa: E402
from warf.calibration import approve_logodds  # noqa: E402
H, cross = S.H, S.cross

out = []


def say(s=""):
    out.append(s); print(s, flush=True)


CC = {"RocksDB": HERE / "sessions_cc_rdb.jsonl",
      "DuckDB": EXP / "pooled-dev" / "commit-context" / "sessions_cc_ddb.jsonl",
      "PPSSPP": EXP / "pooled-dev" / "commit-context" / "sessions_cc_pp.jsonl"}
LOCATE_KEY = {"RocksDB": ("d5aa1062c20a", "jev-1.14")}   # the stored LOCATE seat; DuckDB/PPSSPP checked below


def mcnemar(a, b):
    n = a + b
    return min(1.0, 2 * sum(math.comb(n, k) for k in range(min(a, b) + 1)) / 2 ** n) if n else 1.0


def main():
    res, sums = {}, {"PANEL3-CC": [0, 0], "COMBINED": [0, 0]}
    for name, proj in S.FILES.items():
        D = H.PROJ[name]
        ids = D["ids"]
        rnew, rold = S.regions(proj)
        cc, keys = {}, set()
        for l in CC[name].open(encoding="utf-8"):
            r = json.loads(l)
            for v in r["votes"]:
                if v["agent"] == "LOCATE":
                    cc[r["artifact"]] = approve_logodds(min(0.99, max(0.01, v["p_reject"])))
                    keys.add((v["persona"], v["model"]))
        if name in LOCATE_KEY and keys != {LOCATE_KEY[name]}:
            raise SystemExit(f"{name}: unexpected LOCATE seat {keys}")
        if len(keys) != 1:
            raise SystemExit(f"{name}: LOCATE answers from {len(keys)} seats: {keys}")
        Dcc = dict(D); Dcc["R"] = dict(D["R"]); Dcc["R"]["LOCATE"] = {i: cc.get(i, D["R"]["LOCATE"][i]) for i in ids}
        say(f"\n=== {name}: {len(ids)} changes, {len(cc)} with LOCATE shown the commit context")
        ref = [S.predict(D, rnew, rold, rep)[0]["PANEL3"] for rep in range(5)]
        new = [S.predict(Dcc, rnew, rold, rep) for rep in range(5)]
        arms = {"PANEL3": ref, "PANEL3-CC": [p["PANEL3"] for p, _ in new], "COMBINED": [p["PANEL3+OLD"] for p, _ in new]}
        res[name] = {}
        for arm, ps in arms.items():
            res[name][arm] = {"ba0": cross.ba(D, ps[0]), "ba5": sum(cross.ba(D, p) for p in ps) / 5}
            say(f"  {arm:<10} {100 * res[name][arm]['ba0']:5.1f}%  (mean of 5: {100 * res[name][arm]['ba5']:.1f}%)")
        right = {arm: {i: ps[0][i] == (D["Y"][i] == 1) for i in ids} for arm, ps in arms.items()}
        for arm in ("PANEL3-CC", "COMBINED"):
            n10 = sum(1 for i in ids if right[arm][i] and not right["PANEL3"][i])
            n01 = sum(1 for i in ids if right["PANEL3"][i] and not right[arm][i])
            res[name][arm].update({"n10": n10, "n01": n01, "p": mcnemar(n10, n01)})
            sums[arm][0] += n10; sums[arm][1] += n01
            say(f"  {arm} vs PANEL3 (rep 0): {n10} vs {n01}, exact McNemar p = {mcnemar(n10, n01):.3f}")
        w = [x for _, ws in new for x in ws]
        say(f"  COMBINED: weight on r_old, median of 50 fits {statistics.median(w):+.3f}")
    say("\n=== Summed over the three projects (rep 0)")
    for arm, (n10, n01) in sums.items():
        gains = [100 * (res[nm][arm]["ba5"] - res[nm]["PANEL3"]["ba5"]) for nm in S.FILES]
        promoted = arm == "COMBINED" and all(g > 0 for g in gains) and sum(gains) / 3 >= 1.5
        say(f"  {arm}: {n10} vs {n01}, p = {mcnemar(n10, n01):.3f}; 5-rep gains "
            + ", ".join(f"{g:+.1f}" for g in gains)
            + (f" -> {'PROMOTED' if promoted else 'not promoted'} (README promotion rule)" if arm == "COMBINED" else ""))
        res[f"sum {arm}"] = {"n10": n10, "n01": n01, "p": mcnemar(n10, n01), "gains5": gains,
                             **({"promoted": promoted} if arm == "COMBINED" else {})}
    (HERE / "score_combined.log").write_text("\n".join(out) + "\n", encoding="utf-8")
    (HERE / "score_combined.json").write_text(json.dumps(res, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
