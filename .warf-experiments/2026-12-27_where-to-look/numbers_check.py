"""
Are the line numbers right? Two checks of warf.ranking.where_to_look on stored reviews, no model.
  1. On all 8,400 stored changes: the number of every added line against the independent count in line_check.py.
  2. With a repository and a WARF_HOME that holds its reviews: `warf review-commit A..B --json`, and every named line
     against that line of the file in git.
  python numbers_check.py [repository A..B WARF_HOME]
"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT))
from warf.questions import mark_added_lines  # noqa: E402
from warf.ranking import changed_lines, where_to_look  # noqa: E402

source = (HERE / "line_check.py").read_text(encoding="utf-8")
independent = {"__file__": str(HERE / "line_check.py")}
exec(source[:source.index("\ndef flat(")], independent)
walk = independent["walk"]

changes = lines = 0
for folder in ("big-krita", "big-cataclysm", "big-blender", "rdb-set", "ddb-set", "pp-set"):
    for row in (ROOT / ".warf-experiments" / folder / "items.jsonl").open(encoding="utf-8"):
        code = json.loads(row)["code"]
        hunks = list(walk(code))
        added = [(b, text.strip()) for sign, _, b, text in hunks if sign == "+"]
        assert [text for _, text in added] == mark_added_lines(code)[1]
        assert changed_lines(code) == sum(sign != " " for sign, *_ in hunks)
        votes = [{"label": "REJECT", "question": "locate", "reasoning": f"p(APPROVE)=0.1000  p(REJECT)=0.9000  line=L{k}\n"
                  f"[L{k}] {text}"} for k, (_, text) in enumerate(added, 1)]          # a LOCATE for each added line
        assert where_to_look({"votes": votes}, code)[0] == [{"line": b, "text": text} for b, text in added]
        changes, lines = changes + 1, lines + len(added)
print(f"the numbers of {lines} added lines in {changes} stored changes agree with the independent count")

if len(sys.argv) == 4:
    repo, span, home = sys.argv[1:]
    out = subprocess.run([sys.executable, "-B", "-m", "warf", "review-commit", span, "--repo", repo, "--aggregate", "logodds",
                          "--json"], cwd=ROOT, input="", capture_output=True, text=True, encoding="utf-8",
                         env={**os.environ, "WARF_HOME": home, "WARF_NO_BROWSER": "1", "TYPESAFE_API_KEY": "none",
                              "TYPESAFE_BASE_URL": "http://127.0.0.1:9"}).stdout       # nothing can be asked
    doc = json.loads(out)
    assert doc["summary"]["reused"] == doc["summary"]["total"], doc["summary"]
    shown = none = 0
    for r in doc["ranking"]:
        text = subprocess.run(["git", "-C", repo, "show", f"{r['commit']}:{r['file']}"], capture_output=True).stdout
        file = text.decode("utf-8", errors="replace").split("\n")
        review = next(s for s in doc["reviews"] if s["session_id"] == r["session_id"])
        locate = next((v for v in review["votes"] if v["agent"] == "LOCATE"), None)
        want = bool(locate) and locate["label"] == "REJECT"
        assert len(r["look_at"]) == want, r
        for x in r["look_at"]:
            assert file[x["line"] - 1].strip()[:120].strip() == x["text"], (r, file[x["line"] - 1])
        shown, none = shown + want, none + (not want)
    print(f"{span}: {len(doc['ranking'])} changes; {shown} name a line, each is that line of the file in git; "
          f"{none} name none (LOCATE finds none or was not asked)")
