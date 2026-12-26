"""Rows of the new Blender set for scoring (README.md "The arms"): the 1,000 test defects (answers of the full run,
sessions_defects.jsonl) and the first 1,000 new clean changes (sessions_new.jsonl). Seat log-odds r as
../big-test/score.py's r_of; folds as its build (random.Random(300), repetition 0, P[k::10] + N[k::10]); each seat's
Platt fit on the nine training folds as ../2026-12-15_jev-exploration/part1.py; tau = logodds_tau(domain); the diff
features of ../2026-12-18_outside-literature/build_rows.py (copied below, checked against its rows). No call.

Self-checks, run first: on the stored matched Blender set this code gives rows.jsonl's folds, e, r, tau and features.

    python rows_new.py          # Python 3.14 runner; writes rows_new.jsonl and rows_new.log
    python rows_new.py --check  # the self-check only
"""
import json
import os
import random
import re
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
BL = EXP / "big-blender"
os.environ["WARF_HOME"] = tempfile.mkdtemp(prefix="warf-mos-")
sys.path.insert(0, str(EXP.parent)); sys.path.insert(0, str(EXP / "big-test"))
import score as S  # noqa: E402  (../big-test/score.py; main guarded)
os.environ["WARF_HOME"] = tempfile.mkdtemp(prefix="warf-mos-")   # never the repository's .warf/
SEATS = ("BOUNDARY", "LOCATE", "CHECKLIST")
SEP = "\n\n" + "─" * 60 + "\n"
TOKENS = {"cond": r"\b(?:if|else|switch|case)\b|\?", "null": r"\b(?:NULL|nullptr|null|None)\b",
          "ret": r"\breturn\b", "err": r"\b(?:throw|catch|try|error|err|assert|ASSERT)\b",
          "mem": r"\b(?:new|delete|malloc|free|realloc|unique_ptr|shared_ptr)\b", "loop": r"\b(?:for|while|do)\b",
          "cmp": r"==|!=|<=|>=", "call": r"\w\s*\("}
out = []


def say(s=""):
    out.append(s); print(s, flush=True)


def ftype(path):
    p = path.lower()
    if "test" in p:
        return "test"
    if p.endswith((".h", ".hpp", ".hh", ".hxx", ".inl")):
        return "header"
    return "source"


def feats(item):   # build_rows.py's feats, verbatim
    diff = item["code"].split(SEP)[0]
    lines = diff.splitlines()
    add = sum(1 for l in lines if l.startswith("+") and not l.startswith("+++"))
    rem = sum(1 for l in lines if l.startswith("-") and not l.startswith("---"))
    hunks = sum(1 for l in lines if l.startswith("@@"))
    plus = "\n".join(l[1:] for l in lines if l.startswith("+") and not l.startswith("+++"))
    tok = {k: len(re.findall(p, plus)) for k, p in TOKENS.items()}
    return {"added": add, "removed": rem, "hunks": hunks, "ftype": ftype(item.get("file") or item["id"]),
            "ext": Path(item.get("file") or item["id"].split(":")[1]).suffix.lower(), "chars": len(diff),
            "tok": tok}


def seat_answers(path):
    p = {}
    for l in path.open(encoding="utf-8"):
        r = json.loads(l)
        for v in r["votes"]:
            p[(r["artifact"], v["agent"])] = v["p_reject"]
    return p


def rows_of(items, seat_p, set_name):
    ids = [it["id"] for it in items]
    assert len(set(ids)) == len(ids)
    Y = {it["id"]: (1 if it["kind"] == "clean" else -1) for it in items}
    missing = [(i, s) for i in ids for s in SEATS if (i, s) not in seat_p]
    if missing:
        raise SystemExit(f"{len(missing)} answers missing, e.g. {missing[:3]}")
    R = {s: {i: S.r_of(seat_p[(i, s)]) for i in ids} for s in SEATS}
    tau = {it["id"]: S.logodds_tau(it["domain"]) for it in items}
    rng = random.Random(300)
    P = [i for i in ids if Y[i] == -1]; N = [i for i in ids if Y[i] == 1]; rng.shuffle(P); rng.shuffle(N)
    folds = [P[k::10] + N[k::10] for k in range(10)]
    by = {it["id"]: it for it in items}
    rows = []
    for k, test in enumerate(folds):
        train = [i for f in folds[:k] + folds[k + 1:] for i in f]
        fits = {s: S.fit_platt([R[s][i] for i in train], [Y[i] for i in train]) for s in SEATS}
        for i in test:
            rows.append({"set": set_name, "project": "blender", "id": i, "fold": k, "defective": Y[i] == -1,
                         "tau": tau[i], "e": {s: fits[s].evidence(R[s][i]) for s in SEATS},
                         "r": {s: R[s][i] for s in SEATS}, "H": None, **feats(by[i])})
    return rows


def main():
    # self-check on the stored matched set: rows.jsonl's Blender rows must come out unchanged
    items = [json.loads(l) for l in (BL / "items.jsonl").open(encoding="utf-8")]
    mine = {r["id"]: r for r in rows_of(items, seat_answers(BL / "sessions.jsonl"), "big")}
    old = [json.loads(l) for l in (EXP / "2026-12-18_outside-literature" / "rows.jsonl").open(encoding="utf-8")]
    old = [r for r in old if r["project"] == "blender"]
    bad = 0
    for r in old:
        m = mine[r["id"]]
        same = all(r[k] == m[k] for k in ("fold", "defective", "tau", "r", "added", "removed", "hunks", "ftype",
                                           "ext", "chars", "tok")) \
            and all(abs(r["e"][s] - m["e"][s]) < 1e-12 for s in SEATS)
        bad += not same
    say(f"self-check on the stored matched Blender set: {len(old) - bad} of {len(old)} rows equal rows.jsonl")
    if bad:
        raise SystemExit("self-check FAILED")
    if sys.argv[1:] == ["--check"]:
        return
    # the new set: defects in items.jsonl order, then the first 1,000 new clean changes in draw order
    defects = [x for x in items if x["kind"] == "defective"]
    clean = [json.loads(l) for l in (HERE / "clean_items.jsonl").open(encoding="utf-8")][:1000]
    assert len(defects) == 1000 and len(clean) == 1000 and len({x["commit"] for x in clean}) == 1000
    seat_p = {**seat_answers(HERE / "sessions_defects.jsonl"), **seat_answers(HERE / "sessions_new.jsonl")}
    rows = rows_of(defects + clean, seat_p, "new")
    with (HERE / "rows_new.jsonl").open("w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    say(f"rows_new.jsonl: {len(rows)} rows, defective {sum(r['defective'] for r in rows)}")
    (HERE / "rows_new.log").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
