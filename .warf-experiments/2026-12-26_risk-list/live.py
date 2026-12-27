"""The finished command once with the real Jev 1.16: ten changes in three public commits of WaRF, through `warf/cli.py` as a user calls it.

    python live.py --ask         # Python 3.14; needs TYPESAFE_API_KEY; three seats, ten changes: $0.0095; live.log

1 the range is reviewed and ends with the list    2 the same command again asks Jev nothing: it runs against an address where nobody
answers, and gives the same list    3 --per-line on the same reviews    4 control: a review against that address does fail"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RANGE, PRICE = "f811077..dde8686b", 0.021e-6                 # dollars per input token of jev-1.16 (price list of December 2026)
NOBODY = {"TYPESAFE_BASE_URL": "http://127.0.0.1:9"}
if sys.argv[1:] != ["--ask"]:
    sys.exit("this asks Jev and costs about $0.01: python live.py --ask")
if not os.environ.get("TYPESAFE_API_KEY"):
    sys.exit("TYPESAFE_API_KEY is not set")
home = Path(tempfile.mkdtemp(prefix="warf-live-")).resolve()  # never the repository's own .warf/
(home / "profiles").mkdir()
shutil.copy(HERE.parent / "2026-12-25_jev-1.16" / "panel116_rdb.json", home / "profiles" / "default.json")
out, checks = [], []
sys.stdout.reconfigure(encoding="utf-8")


def say(s=""):
    out.append(s); print(s, flush=True)


def check(cond, what):
    checks.append(bool(cond)); say(f"  {'ok  ' if cond else 'FAIL'}  {what}")


def warf(*argv, **env):
    start = time.time()
    r = subprocess.run([sys.executable, "-B", str(ROOT / "warf" / "cli.py"), "review-commit", *argv, "--repo", str(ROOT)], cwd=ROOT, capture_output=True, text=True,
                       encoding="utf-8", stdin=subprocess.DEVNULL, env={**os.environ, "WARF_HOME": str(home), "WARF_NO_BROWSER": "1", "PYTHONIOENCODING": "utf-8", **env})
    return r.returncode, r.stdout.replace(str(home), "<home>"), r.stderr.replace(str(home), "<home>"), time.time() - start


def sessions():
    return [json.loads(x) for x in (home / "sessions.jsonl").open(encoding="utf-8")]


say(f"$ warf review-commit {RANGE} --repo .")
code, text, err, sec = warf(RANGE)
# without the progress of each file, which the terminal overwrites
say("\n".join(x.split("\r")[-1] for x in text.replace("\r\n", "\n").split("\n")).strip("\n"))
if err.strip():
    say("stderr: " + err.strip()[-600:])
log = sessions() if (home / "sessions.jsonl").exists() else []
tokens = sum(s["total_tokens_in"] for s in log)
say()
check(code in (0, 1) and len(log) == 10, f"ten changes reviewed, exit code {code}, {sec:.0f} s")
check({v["model"] for s in log for v in s["votes"]} == {"jev-1.16"} and all(len(s["votes"]) == 3 for s in log), f"by three seats each, all on {sorted({v['model'] for s in log for v in s['votes']})}")
check(tokens * PRICE < 0.01, f"{tokens:,} input tokens, ${tokens * PRICE:.4f} at the list price")
check("Read in this order, riskiest first" in text and text.rstrip().endswith("━" * 50), "the list is the end of the output")

code2, text2, err2, sec2 = warf(RANGE, "--json", **NOBODY)
doc = json.loads(text2)
check(code2 == code and doc["summary"]["reused"] == 10 and doc["summary"]["error"] == 0 and len(sessions()) == 10,
      f"the same command again asks Jev nothing: {doc['summary']}, exit code {code2}, {sec2:.0f} s")
rows = [f"{r['risk']:+.2f}  {r['lines']:>5}  {r['decision']:<7} {r['confidence']:<7}  {r['commit'][:8]}  {r['file']}" for r in doc["ranking"]]
shown = [" ".join(x.split()[1:]) for x in text.splitlines() if x[:6].strip().isdigit()]
check(len(rows) == 10 and shown == [" ".join(r.split()) for r in rows], "and gives the same list, in the JSON too")
code3, text3, _, _ = warf(RANGE, "--per-line", **NOBODY)
say("\n" + text3[text3.index("  Read in this order"):text3.rindex("━" * 50)].rstrip() + "\n")
check(code3 == code and "highest risk per line first" in text3 and len(sessions()) == 10, "--per-line sorts the same reviews")
code4, _, err4, _ = warf("dde8686b", "--force", "--agents", "BOUNDARY", "--json", **NOBODY)
check(code4 == 2 and len(sessions()) == 10, f"control: a review against that address fails, exit code {code4}")
say("\nPASSED" if all(checks) else "\nFAILED")
(HERE / "live.log").write_text("\n".join(out) + "\n", encoding="utf-8")
shutil.copy(home / "sessions.jsonl", HERE / "live_sessions.jsonl")
