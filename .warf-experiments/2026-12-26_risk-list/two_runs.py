"""The same ten changes reviewed twice by Jev 1.16, two minutes apart: does the list stay the same? No model call.

    python two_runs.py           # Python 3.14; two_runs.log

The second run was not planned (README.md, "The live test"). Its sessions are live_sessions.jsonl, those of the first run
live_sessions_first.jsonl."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from warf import ranking  # noqa: E402

first, second = ([json.loads(x) for x in (HERE / f).open(encoding="utf-8")] for f in ("live_sessions_first.jsonl", "live_sessions.jsonl"))
assert [(s["artifact"], s["input_sha256"]) for s in first] == [(s["artifact"], s["input_sha256"]) for s in second]
risks = [[ranking.risk(s) for s in run] for run in (first, second)]
place = [{i: k for k, i in enumerate(sorted(range(len(r)), key=lambda i: -r[i]), 1)} for r in risks]
out = ["risk in run 1 and 2, place in run 1 and 2, verdict in run 1 and 2"]
for i in sorted(range(len(first)), key=lambda i: place[0][i]):
    out.append(f"  {risks[0][i]:+.2f} {risks[1][i]:+.2f}   {place[0][i]:2d} {place[1][i]:2d}   {first[i]['decision']:<7} {second[i]['decision']:<7}  {first[i]['artifact'][41:]}")
out.append(f"largest difference of a risk: {max(abs(a - b) for a, b in zip(*risks)):.2f}; on another place: {sum(place[0][i] != place[1][i] for i in range(len(first)))} of {len(first)}; "
           f"other verdict: {sum(a['decision'] != b['decision'] for a, b in zip(first, second))}")
print("\n".join(out)); (HERE / "two_runs.log").write_text("\n".join(out) + "\n", encoding="utf-8")
