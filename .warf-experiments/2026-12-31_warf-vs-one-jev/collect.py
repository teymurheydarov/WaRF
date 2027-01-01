"""All stored answers for the 8,400 changes of the natural mix in one file, data.npz. No model call.

    py collect.py        # Python 3.9 with numpy, under a minute

r_now: the panel of 2026-12-29 (Jev 1.16, the function text left out where it only repeats the diff); r_text and r_alone: 1.16 with and without
that text; r_old: BOUNDARY on 1.13, LOCATE and CHECKLIST on 1.14. Every r is a seat's log-odds of "clean", ln((1 - p) / p)."""
import json
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path[:0] = [str(EXP / "2026-12-29_diff-alone"), str(EXP / "2026-12-26_recheck-1.16")]
import built as B  # noqa: E402  (all main guarded)
import labels116 as L  # noqa: E402
P, S, C = B.P, B.S, L.C
SEATS = P.SEATS


def votes(files):
    return {(s["artifact"], v["agent"]): v for f in files for s in P.lines(f) for v in s["votes"]}


def main():
    rows = {r["id"]: r for r in P.lines(P.OLD / "rows116.jsonl")}; ids = list(rows); D = P.data()
    items = {x["id"]: x for a, c in P.SRC.values() for f in (EXP / a / "items.jsonl", EXP / c / "clean_items.jsonl") for x in P.lines(f)}
    todo = [{k: items[i][k] for k in ("id", "file", "code")} for i in ids if P.SEP in items[i]["code"]]
    with ProcessPoolExecutor(8) as ex:
        got = {r[0]: r[1:] for r in ex.map(B.rebuild, todo, chunksize=40)}
    drop = np.array([bool(got.get(i, (0, 0))[1]) for i in ids])
    alone = {x["id"]: x for x in P.lines(P.HERE / "rows_alone.jsonl")}
    T = L.both(); old = {x["id"]: x for p in C.P6 for x in T["old"][p]}; F = {x["id"]: v for p in C.P6 for x, v in zip(T["1.16"][p], C.arr(T["1.16"][p])[3])}
    r = lambda q: np.array([[q[i]["r"][s] for s in SEATS] for i in ids])  # noqa: E731
    was, new = votes([P.OLD / "new.jsonl", P.OLD / "full.jsonl"]), votes([P.HERE / "new.jsonl"])
    now = lambda i, s, x: (new if x else was)[i, s]  # noqa: E731
    yes = np.array([[int(k) for k in re.search(r"yes=(\d+)/(\d+)", now(i, "CHECKLIST", x)["reasoning"]).groups()] for i, x in zip(ids, drop)])
    out = {"id": np.array(ids), "pj": D["pj"], "fold": D["fold"], "tau": D["tau"], "d": D["y"] == 0, "drop": drop,
           "r_text": r(rows), "r_alone": r(alone), "r_old": r(old), "yes": yes,
           "tokens": np.array([[now(i, s, x)["tokens_in"] for s in SEATS] for i, x in zip(ids, drop)]),
           "tokens_text": np.array([[was[i, s]["tokens_in"] for s in SEATS] for i in ids]),
           "added": np.array([rows[i]["added"] for i in ids]), "removed": np.array([rows[i]["removed"] for i in ids]),
           "F": np.array([F[i][3:16] for i in ids])}
    out["r_now"] = np.where(drop[:, None], out["r_alone"], out["r_text"])
    d = out["d"]; m = P.panel(out["r_text"], D); o = P.panel(out["r_old"], D); n = P.panel(out["r_now"], D)
    count = lambda m: (int((m[d] < 0).sum()), int((m[~d] < 0).sum()))  # noqa: E731
    print("panel with labels, found and false alarms: old", count(o), "| 1.16 with the text", count(m), "| of 29 December", count(n), f"{100 * ((n < 0) == d).mean():.2f}%")
    assert count(o) == L.C.KNOWN["PANEL3"] and count(m) == (3191, 952) and (~d).sum() == d.sum() == 4200
    np.savez_compressed(HERE / "data.npz", **out)
    print("dropped text:", int(drop.sum()), "| tokens of the panel:", int(out["tokens"].sum()), "| share of each seat:", (100 * out["tokens"].sum(0) / out["tokens"].sum()).round(1))


if __name__ == "__main__":
    main()
