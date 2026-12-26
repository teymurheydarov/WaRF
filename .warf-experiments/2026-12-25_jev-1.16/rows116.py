"""Rows of the 8,400 changes for score116.py, by ../2026-12-20_mos-unmatched/rows_new.py's rows_of. No call.

First the self-check: from the stored answers of the old versions this program must reproduce all 8,400 stored rows
(folds, seat log-odds, Platt evidence, threshold, diff numbers). Only then the answers of 1.16 are read.

    python rows116.py --check              # the self-check only
    python rows116.py --rehearse           # also rows_same/better/worse.jsonl: the old answers, unchanged or with every
                                           # seat's log-odds moved by 0.35 towards or away from the truth
    python rows116.py                      # rows116.jsonl from new.jsonl and full.jsonl"""
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(HERE / "frozen"))
import warf  # noqa: E402,F401
sys.path.insert(0, str(EXP / "2026-12-20_mos-unmatched"))
import rows_new as RN  # noqa: E402
for _n, _m in list(sys.modules.items()):
    if _n.split(".")[0] == "warf" and getattr(_m, "__file__", None):
        assert Path(_m.__file__).resolve().is_relative_to(HERE / "frozen"), (_n, _m.__file__)

SRC = {"blender": ("big-blender", "2026-12-20_mos-unmatched", 1000, ("sessions_defects.jsonl", "sessions_new.jsonl"), "rows_new.jsonl"),
       "krita": ("big-krita", "2026-12-22_mos-krita", 1000, ("sessions.jsonl",), "rows.jsonl"),
       "cataclysm": ("big-cataclysm", "2026-12-22_mos-pooled", 1000, ("sessions.jsonl",), "rows.jsonl"),
       "rdb": ("rdb-set", "2026-12-23_shipped-test/rdb", 400, ("sessions.jsonl",), "../rows.jsonl"),
       "ddb": ("ddb-set", "2026-12-23_shipped-test/ddb", 400, ("sessions.jsonl",), "../rows.jsonl"),
       "pp": ("pp-set", "2026-12-23_shipped-test/pp", 400, ("sessions.jsonl",), "../rows.jsonl")}
SAME = ("fold", "defective", "tau", "added", "removed", "hunks", "ftype", "ext", "chars", "tok")


def lines(p):
    return [json.loads(l) for l in Path(p).open(encoding="utf-8") if l.strip()]


def items(p):
    d, c, n = SRC[p][:3]
    return [x for x in lines(EXP / d / "items.jsonl") if x["kind"] == "defective"] + lines(EXP / c / "clean_items.jsonl")[:n]


def write(name, answers):
    rows = [{**r, "project": p} for p in SRC for r in RN.rows_of(ITEMS[p], answers[p], "new")]
    assert len(rows) == 8400 and sum(r["defective"] for r in rows) == 4200
    (HERE / name).write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
    print(f"{name}: {len(rows)} rows, {sum(r['defective'] for r in rows)} defective", flush=True)


def shifted(P, kind, d):
    """Every seat's log-odds of REJECT moved by d towards the truth."""
    out = {}
    for (i, s), p in P.items():
        q = min(.99, max(.01, p)); z = math.log(q / (1 - q)) + (d if kind.get(i) == "defective" else -d)
        out[i, s] = 1 / (1 + math.exp(-z))
    return out


ITEMS = {p: items(p) for p in SRC}


def main(mode):
    old, good = {}, 0
    for p, (d, c, n, files, rows) in SRC.items():
        old[p] = {k: v for f in files for k, v in RN.seat_answers(EXP / c / f).items()}
        want = {r["id"]: r for r in lines(EXP / c / rows) if r["project"] == p}
        got = RN.rows_of(ITEMS[p], old[p], "new")
        assert len(want) == len(got) == 2 * n
        for m in got:
            r = want[m["id"]]
            good += all(r[k] == m[k] for k in SAME) and all(abs(r["e"][s] - m["e"][s]) < 1e-12 and abs(r["r"][s] - m["r"][s]) < 1e-12 for s in RN.SEATS)
    print(f"self-check on the stored natural mix: {good} of 8400 rows reproduced", flush=True)
    if good != 8400:
        raise SystemExit("self-check FAILED")
    if mode == ["--rehearse"]:
        kind = {x["id"]: x["kind"] for p in SRC for x in ITEMS[p]}
        write("rows_same.jsonl", old)
        write("rows_better.jsonl", {p: shifted(P, kind, .35) for p, P in old.items()})
        write("rows_worse.jsonl", {p: shifted(P, kind, -.35) for p, P in old.items()})
    elif not mode:
        S = lines(HERE / "new.jsonl") + lines(HERE / "full.jsonl")
        assert len(S) == 8400 == len({s["artifact"] for s in S})
        new = {p: {} for p in SRC}
        for s in S:
            for v in s["votes"]:
                assert v["model"] == "jev-1.16" and "typesafe/jev-1.16-20261216" in v["reasoning"]
                new[s["project"]][s["artifact"], v["agent"]] = v["p_reject"]
        write("rows116.jsonl", new)


if __name__ == "__main__":
    main(sys.argv[1:])
