"""Freeze one project's set (README.md "The sets"), before any Jev call: ../pp-set/select_matched_pp.py with cells.

  defective  the test defects of ../big-<name>/defects.jsonl (both judges said yes)
  clean      one control per defect from clean_matched.jsonl: defects in date order, each takes the free control of
             its own cell (file type, added-line bin) with the nearest commit date (ties: nearest input size); if
             the cell is empty, of the same type's nearest non-empty bin (the smaller bin on a tie); if that type
             has none left, of the nearest non-empty bin of any type (then the smaller bin, then type order)

    python match_controls.py <name>      # writes ../big-<name>/items.jsonl and select.log"""
import json
import math
import statistics
import sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from common import TYPES, added, cell  # noqa: E402

out = []


def say(s=""):
    out.append(s); print(s)


def day(s):
    return date.fromisoformat(s).toordinal()


def main(name):
    folder = HERE.parent / f"big-{name}"
    defects = sorted((json.loads(l) for l in (folder / "defects.jsonl").open(encoding="utf-8")), key=lambda r: r["date"])
    by_cell = {}
    for c in (json.loads(l) for l in (folder / "clean_matched.jsonl").open(encoding="utf-8")):
        by_cell.setdefault(cell(c["file"], c["code"]), []).append(c)
    pairs, how = [], {"own cell": 0, "same type, other bin": 0, "other type": 0}
    for d in defects:
        t, k = cell(d["file"], d["code"])
        live = [c for c in by_cell if by_cell[c]]
        if not live:
            raise SystemExit("clean controls ran out")
        same = [c for c in live if c[0] == t]
        if (t, k) in live:
            choice, kind = (t, k), "own cell"
        elif same:
            choice, kind = min(same, key=lambda c: (abs(c[1] - k), c[1])), "same type, other bin"
        else:
            choice, kind = min(live, key=lambda c: (abs(c[1] - k), c[1], TYPES.index(c[0]))), "other type"
        how[kind] += 1
        best = min(by_cell[choice], key=lambda c: (abs(day(c["date"]) - day(d["date"])),
                                                   abs(math.log(len(c["code"])) - math.log(len(d["code"]))), c["base"]))
        by_cell[choice].remove(best)
        pairs.append((d, best, kind))
    gap = sorted(abs(day(c["date"]) - day(d["date"])) for d, c, _ in pairs)
    say(f"{len(pairs)} defects matched: " + ", ".join(f"{k} {n}" for k, n in how.items())
        + f"; date gap median {gap[len(gap) // 2]} days, max {gap[-1]}")
    for k, xs in (("defective", [d for d, _, _ in pairs]), ("clean", [c for _, c, _ in pairs])):
        types = {t: sum(1 for x in xs if cell(x["file"], x["code"])[0] == t) for t in TYPES}
        say(f"  {k:<9} added lines median {statistics.median(added(x['code']) for x in xs):.0f}; types {types}")
    P = [added(d["code"]) for d, _, _ in pairs]; N = [added(c["code"]) for _, c, _ in pairs]
    say(f"  AUC of added lines (defective vs clean): {sum((a > b) + 0.5 * (a == b) for a in P for b in N) / (len(P) * len(N)):.3f}")
    with (folder / "items.jsonl").open("w", encoding="utf-8") as f:
        for d, c, kind in pairs:
            f.write(json.dumps(d, ensure_ascii=False) + "\n")
            f.write(json.dumps({"id": c["base"] + ":clean", "base": c["base"], "kind": "clean", "answer": "APPROVE",
                                "commit": c["commit"], "date": c["date"], "file": c["file"], "domain": c["domain"],
                                "context": c["context"], "matched_to": d["base"], "match": kind, "code": c["code"]},
                               ensure_ascii=False) + "\n")
    (folder / "select.log").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1])
