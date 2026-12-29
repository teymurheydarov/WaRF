"""Rows of the 8,400 changes for score_alone.py, by the helpers of ../2026-12-25_jev-1.16/rows116.py. No call.

First the self-check: the stored answers must give the 8,400 rows of rows116.jsonl again. The 1,864 changes without a function
context keep their stored answers in every file: their input is the diff alone already.

    python rows_alone.py                      # new.jsonl -> rows_alone.jsonl
    python rows_alone.py FOLDER               # the same in FOLDER, for rehearse.py
    python rows_alone.py --rehearse FOLDER    # stored answers in the shape of new.jsonl, every seat's log-odds moved by 0.1 towards or away
                                              # from the truth on the changes with a function context -> FOLDER/better and FOLDER/worse"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / "2026-12-25_jev-1.16"
sys.dont_write_bytecode = True
sys.path.insert(0, str(OLD))
import rows116 as Q  # noqa: E402  (items, rows_of and shifted; loads the frozen WaRF; main guarded)
from warf.context_extractor import _SEPARATOR  # noqa: E402

BUILD = "typesafe/jev-1.16-20261216"
HAS = {x["id"] for p in Q.SRC for x in Q.ITEMS[p] if _SEPARATOR in x["code"]}


def answers(files):
    A = {p: {} for p in Q.SRC}
    for s in (s for f in files for s in Q.lines(f)):
        for v in s["votes"]:
            assert v["model"] == "jev-1.16" and BUILD in v["reasoning"] and (s["artifact"], v["agent"]) not in A[s["project"]]
            A[s["project"]][s["artifact"], v["agent"]] = v["p_reject"]
    return A


def rows(A):
    R = [{**r, "project": p} for p in Q.SRC for r in Q.RN.rows_of(Q.ITEMS[p], A[p], "new")]
    assert len(R) == 8400 == len({r["id"] for r in R}) and sum(r["defective"] for r in R) == 4200
    return R


def main(mode):
    stored = answers([OLD / "new.jsonl", OLD / "full.jsonl"]); want = {r["id"]: r for r in Q.lines(OLD / "rows116.jsonl")}
    good = sum(want[r["id"]] == json.loads(json.dumps(r)) for r in rows(stored))
    print(f"self-check: the stored answers give {good} of 8400 rows of 25 December; {len(HAS)} changes have a function context", flush=True)
    if good != 8400 or len(HAS) != 6536:
        raise SystemExit("self-check FAILED")
    if mode[:1] == ["--rehearse"]:
        kind = {x["id"]: x["kind"] for p in Q.SRC for x in Q.ITEMS[p]}
        for name, d in (("better", .1), ("worse", -.1)):
            moved = {p: Q.shifted(P, kind, d) for p, P in stored.items()}; (Path(mode[1]) / name).mkdir()
            with (Path(mode[1]) / name / "new.jsonl").open("w", encoding="utf-8") as f:
                for p, P in moved.items():
                    for i in dict.fromkeys(i for i, _ in P if i in HAS):
                        f.write(json.dumps({"artifact": i, "project": p, "votes": [{"agent": s, "model": "jev-1.16", "reasoning": BUILD, "p_reject": P[i, s]}
                                                                                    for s in Q.RN.SEATS]}) + "\n")
        return
    folder = Path(mode[0]) if mode else HERE
    new = answers([folder / "new.jsonl"]); ids = {i for P in new.values() for i, _ in P}
    assert ids == HAS, f"answers for {len(ids & HAS)} of {len(HAS)} changes"
    R = rows({p: {**{k: v for k, v in stored[p].items() if k[0] not in HAS}, **new[p]} for p in stored})
    (folder / "rows_alone.jsonl").write_text("".join(json.dumps(r) + "\n" for r in R), encoding="utf-8"); print("rows_alone.jsonl: 8400 rows", flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
