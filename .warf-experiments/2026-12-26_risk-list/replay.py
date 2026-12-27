"""The 8,400 stored sessions of Jev 1.16 through the code as built (warf/ranking.py and the output functions of warf/cli.py). No model call.

    python replay.py             # Python 3.14; replay.log

Passes if the shares of the defects are those of the plan, to the printed digit, and the list of 200 RocksDB changes is the one the plan
shows. The plan's numbers come from ../2026-12-26_recheck-1.16/list116.py, which shares no code with WaRF's list."""
import contextlib
import io
import json
import random
import re
from pathlib import Path

from prototype import EXP, RATE, SETS, lines, shares      # the data and the counting of shares; its formulas are not used

from warf import cli, ranking

HERE, out = Path(__file__).resolve().parent, []
PLAN = {"by risk": "35.0 / 51.5 / 70.5", "per line": "24.0 / 37.4 / 53.8"}


def say(s=""):
    out.append(s); print(s, flush=True)


S = {s["artifact"]: s for f in ("new.jsonl", "full.jsonl") for s in lines(EXP / "2026-12-25_jev-1.16" / f)}
rows = {r["id"]: r for r in lines(EXP / "2026-12-25_jev-1.16" / "rows116.jsonl")}
items = {}
for p, (d, c, n) in SETS.items():
    for x in [x for x in lines(EXP / d / "items.jsonl") if x["kind"] == "defective"] + lines(EXP / c / "clean_items.jsonl")[:n]:
        items[x["id"]] = {**x, "project": p}
ids = list(rows)
assert len(ids) == 8400 and set(ids) == set(S) <= set(items)

# the changes as `review-commit A..B` holds them: the session, and the lines counted from the patch
changes = {i: cli.FileSummary(path=Path(items[i]["file"]), domain=S[i]["domain"], decision=S[i]["decision"], confidence=S[i]["confidence"],
                              sprt_lambda=S[i]["sprt_lambda"], record=S[i], commit=items[i]["commit"],
                              lines=ranking.changed_lines(items[i]["code"].split("\n\n===")[0])) for i in ids}
say(f"changed lines: {sum(changes[i].lines == rows[i]['added'] + rows[i]['removed'] for i in ids)} of {len(ids)} as in the measurement")
say(f"changes without a risk: {sum(ranking.risk(S[i]) is None for i in ids)}")

bad = sum(rows[i]["defective"] for i in ids)
weight = {i: RATE / bad if rows[i]["defective"] else (1 - RATE) / (len(ids) - bad) for i in ids}
of = {id(c): i for i, c in changes.items()}
ok = True
for name, per_line in (("by risk", False), ("per line", True)):
    order = ranking.reading_order(list(changes.values()), per_line)
    key = [ranking.risk_per_line(r, c.lines) if per_line else r for r, c in order]
    assert len(order) == len(ids) and all(a >= b for a, b in zip(key, key[1:])), "the list is not sorted by its key"
    at = [of[id(c)] for _, c in order]
    share = shares(key, [rows[i]["defective"] for i in at], [weight[i] * (changes[i].lines if per_line else 1) for i in at])
    got = " / ".join(f"{v:.1f}" for v in share)
    ok &= got == PLAN[name]
    say(f"{name:<9} {got}% of the defects in 5 / 10 / 20% of the changed {'lines  ' if per_line else 'changes'}  (plan: {PLAN[name]})  {'equal' if got == PLAN[name] else 'DIFFERENT'}")

# the plan's example, through the functions that print and that write the JSON
rng = random.Random(1)
R = [i for i in ids if items[i]["project"] == "rdb"]
pick = rng.sample([i for i in R if rows[i]["defective"]], 4) + rng.sample([i for i in R if not rows[i]["defective"]], 196)
ranked = cli._ranking_json([changes[i] for i in pick], False)["ranking"]
artifact = {(items[i]["commit"], Path(items[i]["file"]).as_posix()): i for i in pick}
places = [k for k, r in enumerate(ranked, 1) if rows[artifact[r["commit"], r["file"]]]["defective"]]
text = io.StringIO()
with contextlib.redirect_stdout(text):
    cli._print_reading_order([changes[i] for i in pick], False, 12)
printed = re.findall(r"^ +\d+ +([+-]\d\.\d\d) +(\d+)  (\w+) +(\w+) +[0-9a-f]{7}[0-9a-f]  (\S+)$", text.getvalue(), re.M)
planned = re.findall(r"^ +\d+ +([+-]\d\.\d\d) +(\d+)  (\w+) +(\w+) +[0-9a-f]{7}  (\S+)", (HERE / "prototype.log").read_text(encoding="utf-8"), re.M)
ok &= places == [2, 14, 21, 45] and printed == planned and len(printed) == 12
say(f"\n200 RocksDB changes, 4 with a known defect: they stand at {places} (plan: 2, 14, 21, 45); the first {len(printed)} printed rows "
    f"{'are' if printed == planned else 'ARE NOT'} those of the plan")
say(text.getvalue())
say("PASSED" if ok else "FAILED")
(HERE / "replay.log").write_text("\n".join(out) + "\n", encoding="utf-8")
