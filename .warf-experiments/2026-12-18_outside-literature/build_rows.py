"""One row per change for free checks on stored answers (no calls): both test sets, out-of-fold seat evidence,
the Haiku vote, the label and features computed from the diff text alone.

    big: 6,000 changes (Cataclysm-DDA, Blender, Krita), folds and Platt fits of part1.py (rep 0)
    dev: 2,400 changes (RocksDB, DuckDB, PPSSPP), folds and fits of score_confirm.py / headroom.py (seed 300, rep 0)
Writes rows.jsonl next to this script (python build_rows.py; Python 3.14 as the other WaRF runners).
"""
import json
import os
import re
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
HOME = tempfile.mkdtemp(prefix="warf_home_")   # never the repository's .warf/
os.environ["WARF_HOME"] = HOME
sys.dont_write_bytecode = True
EXP = Path("C:/workdir/warf/WaRF/.warf-experiments")
sys.path.insert(0, str(EXP / "2026-12-15_jev-exploration"))
sys.path.insert(0, str(EXP / "2026-12-17_haiku-seat-confirm"))
import part1 as P1  # noqa: E402
import score_confirm as SC  # noqa: E402
os.environ["WARF_HOME"] = HOME   # reset after the imports
SEP = "\n\n" + "\u2500" * 60 + "\n"
SEATS = ("BOUNDARY", "LOCATE", "CHECKLIST")


def ftype(path):
    p = path.lower()
    if "test" in p:
        return "test"
    if p.endswith((".h", ".hpp", ".hh", ".hxx", ".inl")):
        return "header"
    return "source"


def feats(item):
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


TOKENS = {"cond": r"\b(?:if|else|switch|case)\b|\?", "null": r"\b(?:NULL|nullptr|null|None)\b",
          "ret": r"\breturn\b", "err": r"\b(?:throw|catch|try|error|err|assert|ASSERT)\b",
          "mem": r"\b(?:new|delete|malloc|free|realloc|unique_ptr|shared_ptr)\b", "loop": r"\b(?:for|while|do)\b",
          "cmp": r"==|!=|<=|>=", "call": r"\w\s*\("}


rows = []
P = P1.load()
for n in P1.NAMES:
    D = P[n]["D"]
    items = {json.loads(l)["id"]: json.loads(l) for l in (EXP / f"big-{n}" / "items.jsonl").open(encoding="utf-8")}
    for k, (train, test, fits) in enumerate(P[n]["folds"]):
        for i in test:
            rows.append({"set": "big", "project": n, "id": i, "fold": k, "defective": D["Y"][i] == -1,
                         "tau": D["tau"][i], "e": {s: fits[s].evidence(D["R"][s][i]) for s in SEATS},
                         "r": {s: D["R"][s][i] for s in SEATS}, "H": bool(P[n]["H"][i]), **feats(items[i])})
base = SC.jev_base()
Hv = SC.load_answers(EXP / "2026-12-17_haiku-seat-confirm" / "haiku_answers_dev.jsonl", base)
for r in base:
    D = SC.HR.PROJ[SC.PROJ[r["project"]]]
    rows.append({"set": "dev", "project": r["project"], "id": r["id"], "fold": r["fold"], "defective": r["defective"],
                 "tau": r["tau"], "e": r["e"], "r": {s: D["R"][s][r["id"]] for s in SEATS},
                 "H": Hv[(r["project"], r["id"])], **feats(D["items"][r["id"]])})
assert sum(r["set"] == "big" for r in rows) == 6000 and sum(r["set"] == "dev" for r in rows) == 2400
with (HERE / "rows.jsonl").open("w", encoding="utf-8") as f:
    for r in rows:
        f.write(json.dumps(r) + "\n")
for s in ("big", "dev"):
    R = [r for r in rows if r["set"] == s]
    b = sum((r["e"]["BOUNDARY"] - r["tau"] < 0) == r["defective"] for r in R) / len(R)
    p3 = sum((sum(r["e"].values()) - r["tau"] < 0) == r["defective"] for r in R) / len(R)
    print(s, len(R), "B acc %.4f PANEL3 acc %.4f" % (b, p3),
          "ftype", {t: sum(r["ftype"] == t for r in R) for t in ("source", "header", "test")},
          "median added", sorted(r["added"] for r in R)[len(R) // 2])
