"""The finished command end to end against a stand-in for Jev on this computer: the command line, the panel, HTTP, git and the log are real,
only the answers are made up. The paid live test ran before the fixes of the review; this repeats its ten changes on the final code.

    python standin.py [REPO RANGE]      # Python 3.14; no model; standin.log

1 the list is the order that a calculation of its own gives from the stated probabilities    2 the same command again asks nothing    3 the
credit ends in the middle (HTTP 402): the run stops, and the same command goes on from there and gives the list of 1"""
import hashlib
import itertools
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
REPO, RANGE = sys.argv[1:] or (str(ROOT), "f811077..dde8686b")
out, checks = [], []
sys.stdout.reconfigure(encoding="utf-8")


class Jev(BaseHTTPRequestHandler):
    """Answers by a hash of the question, so the same question gets the same answer. After `credit` requests it answers HTTP 402."""
    number, credit, asked = itertools.count(1), math.inf, 0

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        Jev.asked = n = next(Jev.number)
        if n > Jev.credit:
            return self.reply(402, {"error": {"code": 402, "message": "Insufficient credits"}})
        answers = {}
        for i, q in body["questions"].items():
            weight = {k: 1 + int(hashlib.sha256(f"{body['state']}{q['instructions']}{k}".encode()).hexdigest(), 16) % 1000 for k in q["criteria"]}
            answers[i] = {"type": "choice", "choice": max(weight, key=weight.get), "probabilities": {k: w / sum(weight.values()) for k, w in weight.items()}}
        self.reply(200, {"model": "jev-1.16", "answers": answers, "usage": {"input_tokens": 1000, "output_tokens": 0}})

    def reply(self, code, payload):
        data = json.dumps(payload).encode()
        self.send_response(code); self.send_header("Content-Length", str(len(data))); self.end_headers()
        self.wfile.write(data)

    def log_message(self, *_):
        pass


server = ThreadingHTTPServer(("127.0.0.1", 0), Jev)
threading.Thread(target=server.serve_forever, daemon=True).start()
HERE_JEV, NOBODY = f"http://127.0.0.1:{server.server_address[1]}", "http://127.0.0.1:9"


def say(s=""):
    out.append(s); print(s, flush=True)


def check(cond, what):
    checks.append(bool(cond)); say(f"  {'ok  ' if cond else 'FAIL'}  {what}")


def new_home():
    home = Path(tempfile.mkdtemp(prefix="warf-standin-")).resolve()
    (home / "profiles").mkdir()
    shutil.copy(HERE.parent / "2026-12-25_jev-1.16" / "panel116_rdb.json", home / "profiles" / "default.json")
    return home


def warf(home, *argv, jev=HERE_JEV):
    """(exit code, the JSON document, what the reader sees, requests sent)"""
    before = Jev.asked
    r = subprocess.run([sys.executable, "-B", str(ROOT / "warf" / "cli.py"), "review-commit", RANGE, "--repo", REPO, "--json", *argv], cwd=ROOT, capture_output=True,
                       text=True, encoding="utf-8", stdin=subprocess.DEVNULL,
                       env={**os.environ, "WARF_HOME": str(home), "WARF_NO_BROWSER": "1", "PYTHONIOENCODING": "utf-8", "TYPESAFE_API_KEY": "stand-in", "TYPESAFE_BASE_URL": jev})
    return r.returncode, json.loads(r.stdout), r.stderr, Jev.asked - before


def rows(doc):
    return [(r["commit"], r["file"], r["risk"], r["lines"], r["decision"]) for r in doc["ranking"]]


def own_risk(review):
    """The formula of the spec, written down again."""
    p = [min(.99, max(.01, float(x))) for v in review["votes"] for x in re.findall(r"p\(REJECT\)=([\d.]+)", v["reasoning"])[:1]]
    return {"LOGIC": 0, "SECURITY": math.log(1.5), "PERFORMANCE": math.log(.45 / .55)}[review["domain"]] - sum(math.log((1 - x) / x) for x in p) / len(p)


start, home = time.time(), new_home()
code, doc, seen, n = warf(home)
total = doc["summary"]["total"]
own = sorted(((own_risk(r), r["artifact"]) for r in doc["reviews"]), key=lambda x: -x[0])
say(f"{Path(REPO).name} {RANGE}: {total} changes")
check(code in (0, 1) and doc["summary"]["error"] == 0 and len(doc["ranking"]) == total, f"1 all reviewed and listed, {n} requests, exit code {code}")
check([a for _, a in own] == [f"{r['commit']}:{r['file']}" for r in doc["ranking"]] and all(abs(x - r["risk"]) < 6e-5 for (x, _), r in zip(own, doc["ranking"])),
      f"1 in the order of a calculation of its own, risks from {own[0][0]:+.2f} to {own[-1][0]:+.2f}")
again = warf(home, jev=NOBODY)
check(again[0] == code and again[3] == 0 and again[1]["ranking"] == doc["ranking"], f"2 the same command again: the same list, {again[3]} requests")
Jev.number, Jev.credit, home = itertools.count(1), n // 2, new_home()
Jev.asked = 0
stop = warf(home)
done = len(stop[1]["ranking"])
check(stop[0] == 2 and 0 < done < total and stop[1]["summary"]["error"] == total - done and "consecutive errors" in stop[2] and "goes on from there" in stop[2] and "402" in stop[2],
      f"3 no credit after {n // 2} requests: exit code {stop[0]}, {done} changes listed, {total - done} named as not reviewed")
Jev.credit = math.inf
rest = warf(home)
check(rest[0] == code and rest[1]["summary"]["reused"] == done and rest[3] < n and rows(rest[1]) == rows(doc),
      f"3 the same command goes on: {done} reused, {rest[3]} requests, and the list is that of 1")
say(f"\n{'PASSED' if all(checks) and len(checks) == 5 else 'FAILED'}")
print(f"{time.time() - start:.0f} s")
(HERE / "standin.log").write_text("\n".join(out) + "\n", encoding="utf-8")
sys.exit(not all(checks))
