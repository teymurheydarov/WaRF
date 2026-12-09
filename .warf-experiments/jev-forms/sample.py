"""The probe sample (README.md "The probe sample") and the rewritten inputs of C and D, no calls.

    python sample.py      # writes sample.jsonl (one row per change: id, project, kind, and the inputs V1-V4, PLACEBO)
                          # and sample.log (how often each rewrite applies)"""
import json
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(EXP / "jev-headroom"))
import headroom as H  # noqa: E402
import variants as V  # noqa: E402

BUILD = {"V1": V.v1_context10, "V2": V.v2_reversed, "V3": V.v3_plain, "V4": V.v4_renamed, "PLACEBO": V.placebo,
         "FWD": V.fwd_nofc, "REV": V.reverse}     # FWD, REV: probe F (added before any of its calls)
SHORT = {"RocksDB": "rdb", "DuckDB": "ddb", "PPSSPP": "pp"}


def pick(D):
    ids = sorted(D["ids"])
    P = [i for i in ids if D["Y"][i] == -1]; N = [i for i in ids if D["Y"][i] == 1]
    rng = random.Random(20261119)
    return rng.sample(P, 50) + rng.sample(N, 50)


def main():
    rows, log = [], []
    for name, D in H.PROJ.items():
        applied = {k: 0 for k in BUILD}
        for i in pick(D):
            it = D["items"][i]
            row = {"id": i, "project": SHORT[name], "kind": it["kind"], "domain": it["domain"]}
            for k, f in BUILD.items():
                v = f(it["code"])
                if v is not None:
                    V.parse(V.split_input(v)[0])          # every rewritten diff must still parse
                    applied[k] += 1
                row[k] = v
            rows.append(row)
        log.append(f"{name}: 100 changes; the rewrite applies to " + ", ".join(f"{k} {n}" for k, n in applied.items()))
    with (HERE / "sample.jsonl").open("w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    (HERE / "sample.log").write_text("\n".join(log) + "\n", encoding="utf-8")
    print("\n".join(log))


if __name__ == "__main__":
    main()
