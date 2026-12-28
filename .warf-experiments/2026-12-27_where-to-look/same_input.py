"""
Does Jev still see the same input? mark_added_lines before and after its reading of a diff moved into diff_lines.
  python same_input.py        # no model; the old version comes from git (d67b0bf)
On the 8,400 stored changes, and on three copies of each with odd lines put in at random places.
"""
import json
import random
import subprocess
import sys
import types
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from warf import questions  # noqa: E402

source = subprocess.run(["git", "-C", str(ROOT), "show", "d67b0bf:warf/questions.py"], capture_output=True, check=True).stdout
old = types.ModuleType("warf.questions_before")
old.__package__ = "warf"
exec(source.decode("utf-8"), old.__dict__)
assert "diff_lines" not in old.__dict__ and old.mark_added_lines is not questions.mark_added_lines

n = shuffled = 0
rng = random.Random(1)
ODD = ["@@ -1,30 +1,30 @@", "@@ -5 +6 @@ void f()", "+++ b/x.cc", "--- a/x.cc", "\\ No newline at end of file", "", "+", "-", "@@", "+@@ -1 +1 @@"]
for folder in ("big-krita", "big-cataclysm", "big-blender", "rdb-set", "ddb-set", "pp-set"):
    for row in (ROOT / ".warf-experiments" / folder / "items.jsonl").open(encoding="utf-8"):
        code = json.loads(row)["code"]
        assert questions.mark_added_lines(code) == old.mark_added_lines(code)
        n += 1
        lines = code.split("\n")[:200]
        for _ in range(3):
            for _ in range(rng.randint(1, 4)):
                lines.insert(rng.randrange(len(lines) + 1), rng.choice(ODD))
            odd = "\n".join(lines)
            assert questions.mark_added_lines(odd) == old.mark_added_lines(odd)
            shuffled += 1
print(f"the same input and the same added lines for {n} stored changes and {shuffled} copies with odd lines put in")
