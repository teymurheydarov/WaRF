"""
Does the line LOCATE names lie near the line that was repaired later? Rule: README.md §1. Stored answers, no model.
  python line_check.py > line_check.log
"""
import collections
import json
import math
import random
import re
import statistics
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EXP = Path(__file__).resolve().parent.parent
SETS = {"krita": "big-krita", "cataclysm": "big-cataclysm", "blender": "big-blender",
        "rdb": "rdb-set", "ddb": "ddb-set", "pp": "pp-set"}
SEPARATOR = "\n\n" + "─" * 60 + "\n"                  # WaRF appends the function context behind it
HUNK = re.compile(r"@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@")
NEAR = 5


def walk(diff):
    """(sign, line number in the old file, in the new file, text) of every line in the hunks."""
    a = b = old = new = 0
    for line in diff.split(SEPARATOR)[0].split("\n"):
        if old <= 0 and new <= 0:
            m = HUNK.match(line)
            if m:
                a, old, b, new = int(m[1]), int(m[2] or 1), int(m[3]), int(m[4] or 1)
        elif line.startswith("+"):
            yield "+", None, b, line[1:]
            b, new = b + 1, new - 1
        elif line.startswith("-"):
            yield "-", a, None, line[1:]
            a, old = a + 1, old - 1
        elif not line.startswith("\\"):
            yield " ", a, b, line[1:]
            a, b, old, new = a + 1, b + 1, old - 1, new - 1


def flat(text):
    return re.sub(r"\s+", "", text)


def repaired_lines(code, fix_diff, blamed):
    """The blamed lines, given by their numbers before the repair, as line numbers of the reviewed change."""
    gone = {a: flat(t) for sign, a, _, t in walk(fix_diff) if sign == "-"}
    places = collections.defaultdict(list)
    for sign, _, b, t in walk(code):
        if sign == "+":
            places[flat(t)].append(b)
    found = [(n, places[gone[n]]) for n in blamed if n in gone and gone[n] in places]
    sure = [(n, p[0]) for n, p in found if len(p) == 1]
    out = set()
    for n, p in found:
        shift = min(sure, key=lambda s: abs(s[0] - n)) if sure else (0, 0)
        out.add(min(p, key=lambda x: abs((n - x) - (shift[0] - shift[1]))))
    return out


def middle_of_longest_block(lines):
    blocks = [[lines[0]]]
    for x in lines[1:]:
        if x == blocks[-1][-1] + 1:
            blocks[-1].append(x)
        else:
            blocks.append([x])
    longest = max(blocks, key=len)
    return longest[len(longest) // 2]


answers = {}
for name in ("full.jsonl", "new.jsonl"):
    for line in (EXP / "2026-12-25_jev-1.16" / name).open(encoding="utf-8"):
        s = json.loads(line)
        vote = next((v for v in s["votes"] if v["agent"] == "LOCATE"), None)
        if vote:
            assert "jev-1.16" in vote["reasoning"]
            answers[s["project"], s["artifact"]] = vote
print("stored LOCATE answers:", len(answers), dict(collections.Counter(p for p, _ in answers)))

rows, skipped = [], collections.Counter()
for project, folder in SETS.items():
    fixes = {}
    for line in (EXP / folder / "candidates.jsonl").open(encoding="utf-8"):
        c = json.loads(line)
        fixes.setdefault((c["base"], c["fix"]), c)
    for line in (EXP / folder / "items.jsonl").open(encoding="utf-8"):
        i = json.loads(line)
        if i["kind"] != "defective":
            continue
        vote = answers.get((project, i["id"]))
        if vote is None:
            skipped["LOCATE not asked or no added line"] += 1
            continue
        c = fixes[i["base"], i["fix"]]
        spots = repaired_lines(i["code"], c["fix_diff"], c["blamed_lines"])
        if not spots:
            skipped["repaired lines not found"] += 1
            continue
        added = [(b, t) for sign, _, b, t in walk(i["code"]) if sign == "+"]
        k, text = re.search(r"\n\[L(\d+)\] ?(.*)", vote["reasoning"]).groups()
        number, own = added[int(k) - 1]
        assert own.strip()[:120].strip() == text, (i["id"], k, own, text)            # the k-th added line is the one it named
        lines = [b for b, _ in added]

        def hits(x, near):
            return min(abs(x - s) for s in spots) <= near

        row = {"project": project, "n": len(lines), "p": vote["p_reject"], "rejects": vote["label"] == "REJECT", "k": int(k), "lines": lines, "spots": spots}
        for near in (0, NEAR):
            row |= {f"named{near}": hits(number, near), f"random{near}": statistics.mean(hits(x, near) for x in lines),
                    f"first{near}": hits(lines[0], near), f"middle{near}": hits(middle_of_longest_block(lines), near)}
        rows.append(row)
print("defective changes used:", len(rows), "| left out:", dict(skipped))


def line(title, some):
    """Shares in %, and the paired difference named - random with its 95% interval."""
    if len(some) < 2:
        return
    cells = []
    for near in (0, NEAR):
        share = {w: 100 * statistics.mean(r[f"{w}{near}"] for r in some) for w in ("named", "random", "first", "middle")}
        d = [100 * (r[f"named{near}"] - r[f"random{near}"]) for r in some]
        half = 1.96 * statistics.stdev(d) / math.sqrt(len(d))
        cells.append(f"{share['named']:5.1f} {share['random']:5.1f} {share['first']:5.1f} {share['middle']:5.1f}"
                     f"  {statistics.mean(d):+5.1f} [{statistics.mean(d) - half:+5.1f}, {statistics.mean(d) + half:+5.1f}]")
    print(f"{title:<34} {len(some):>5} | {cells[0]} | {cells[1]}")


print(f"\n{'':<34} {'n':>5} | the repaired line itself: named, random, first,   | at most {NEAR} lines from it: the same")
print(f"{'':<34} {'':>5} | middle; named - random [95%]                      |")
big = [r for r in rows if r["n"] > 20]
line("all changes", rows)
line("  LOCATE rejects (p > 0.5)", [r for r in rows if r["p"] > .5])
line("  LOCATE answers NONE", [r for r in rows if r["p"] <= .5])
line("more than 20 added lines", big)
line("  LOCATE rejects: RULE", [r for r in big if r["p"] > .5])
line("  LOCATE answers NONE: RULE", [r for r in big if r["p"] <= .5])
line("  LOCATE rejects, by the verdict", [r for r in big if r["rejects"]])       # the stored p is rounded
line("  LOCATE answers NONE, by the verdict", [r for r in big if not r["rejects"]])
for low, high in ((1, 5), (6, 20), (21, 60), (61, 150), (151, 10 ** 9)):
    line(f"  {low} to {high} added lines" if high < 10 ** 9 else f"  more than {low - 1}", [r for r in rows if low <= r["n"] <= high])
for low, high in ((0, .3), (.3, .5), (.5, .7), (.7, .85), (.85, 1.01)):
    line(f"  > 20 lines, {low} < p <= {min(high, 1)}", [r for r in big if low < r["p"] <= high])
for project in SETS:
    line(f"  > 20 lines, {project}", [r for r in big if r["project"] == project])

# Control: every change gets the line named for another one, at the same relative place among its added lines. It
# should do no better than a random line; if it does, LOCATE's gain is only a habit of naming, say, early lines.
random.seed(1)
partner = big[:]
random.shuffle(partner)
for r, other in zip(big, partner):
    x = r["lines"][int((other["k"] - .5) / other["n"] * r["n"])]
    for near in (0, NEAR):
        r[f"named{near}"] = min(abs(x - s) for s in r["spots"]) <= near
line("control: named for another change", big)
