"""The whole test against a stand-in for the API on this PC: no call leaves it, nothing is written into this folder.

    python rehearse.py FOLDER     # an empty folder for the answers; about 3 minutes

The stand-in answers each request with the stored answer of its change and seat, so the test must end at 0 : 0. On the way it fails now and
then, runs out of credit, answers as another build and becomes too expensive; the run program must stop and resume correctly each time."""
import hashlib
import json
import os
import subprocess
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import run_alone as A

HERE, OUT = Path(__file__).resolve().parent, Path(sys.argv[1]).resolve()
PY39 = ["py", "-B"]
BOOK, STATE, LOCK = {}, {"mode": "good", "n": 0, "seen": set()}, threading.Lock()


def key(body):
    return hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest()


def fill():
    """Which change, seat and window each possible request belongs to, and what to answer."""
    stored = {(s["artifact"], v["agent"]): v for f in ("new", "full") for s in A.R.lines(A.OLD / f"{f}.jsonl") for v in s["votes"]}
    share = json.loads((HERE / "price.json").read_text())["share of the probe"]; sent = A.capture(); probe, rest = A.queues()
    for form, _, it, context, panel in probe + rest:
        sent.clear(); A.R.review(it, context, panel)
        for s in A.SEATS:
            Q = [q for q in sent if A.seat(q) == s]; v = stored[it["id"], s]; t = v["tokens_in"] if form == "again" else round(v["tokens_in"] * share)
            for k, q in enumerate(Q):
                BOOK[key(q)] = (v["p_reject"], t // len(Q) + (t % len(Q) if k == 0 else 0))
    print(f"the stand-in knows {len(BOOK)} requests of {len(probe) + len(rest)} reviews", flush=True)


class Api(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *a):
        pass

    def do_POST(self):
        q = json.loads(self.rfile.read(int(self.headers["Content-Length"]))); h = key(q); p, t = BOOK[h]
        with LOCK:
            STATE["n"] += 1; n, mode = STATE["n"], STATE["mode"]; again = h in STATE["seen"]; STATE["seen"].add(h)
        code, body = 200, None
        if mode == "faulty" and int(h, 16) % 40 == 0 and not again:
            code, body = 500, {"error": "rehearsal"}
        elif mode == "no credit" and n > 1000:
            code, body = 402, {"error": "rehearsal: no credit"}
        else:
            answers = {}
            for k, (i, x) in enumerate(q["questions"].items()):
                c = list(x["criteria"]); pr = {o: 0.0 for o in c}
                if "NONE" in c:                       # LOCATE and CHECKLIST multiply their questions: only the first finds something
                    pr["NONE"], pr[c[0]] = (1 - p, p) if k == 0 else (1.0, 0.0)
                elif "YES" in c:
                    pr["YES"], pr["NO"] = (p, 1 - p) if k == 0 else (0.0, 1.0)
                else:
                    pr["REJECT"], pr["APPROVE"] = p, 1 - p
                answers[i] = {"choice": max(pr, key=pr.get), "probabilities": pr}
            body = {"model": "typesafe/jev-1.16-20270101" if mode == "other build" else A.BUILD, "answers": answers,
                    "usage": {"input_tokens": t, "output_tokens": 0, "cost": t * A.PRICE * (4 if mode == "dear" else 1)}}
        data = json.dumps(body).encode(); self.send_response(code); self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data))); self.end_headers(); self.wfile.write(data)


def run(what, *cmd, want=0, mode="good"):
    with LOCK:
        STATE.update(mode=mode, n=0)
    r = subprocess.run([*cmd], capture_output=True, text=True, encoding="utf-8", errors="replace", env=ENV, cwd=HERE)
    last = [l for l in (r.stdout + r.stderr).splitlines() if l.strip()][-1]
    print(f"{what}: exit {r.returncode}; {last}", flush=True)
    if r.returncode != want:
        raise SystemExit(f"REHEARSAL FAILED at '{what}':\n{r.stdout[-1500:]}\n{r.stderr[-1500:]}")
    return r.stdout


def count(folder, name):
    ids = [x["artifact"] for x in A.R.lines(folder / name)] if (folder / name).exists() else []
    assert len(ids) == len(set(ids)); return len(ids)


assert OUT.is_dir() and not any(OUT.iterdir()) and OUT != HERE
ThreadingHTTPServer.request_queue_size = 128                  # the default of 5 lets a connection time out now and then
fill(); server = ThreadingHTTPServer(("127.0.0.1", 0), Api); threading.Thread(target=server.serve_forever, daemon=True).start()
ENV = {**os.environ, "TYPESAFE_BASE_URL": f"http://127.0.0.1:{server.server_port}", "TYPESAFE_API_KEY": "none", "PYTHONDONTWRITEBYTECODE": "1", "PYTHONIOENCODING": "utf-8"}
ME = [sys.executable, "-B", "run_alone.py"]
good, other, dear = (OUT / n for n in ("good", "other", "dear"))
for f in (good, other, dear):
    f.mkdir()
run("another build answers", *ME, "probe", str(other), want=1, mode="other build"); assert count(other, "new.jsonl") + count(other, "again.jsonl") < 20
run("four times the price", *ME, "probe", str(dear), want=1, mode="dear"); assert sum(u["spent"] for u in A.R.lines(dear / "usage.jsonl")) < 1.1 * A.CAP["probe"]
run("full before the probe", *ME, "full", str(good), want=1); assert count(good, "new.jsonl") == 0
run("probe with failing requests", *ME, "probe", str(good), want=1, mode="faulty"); n = count(good, "new.jsonl") + count(good, "again.jsonl"); assert 500 < n < 660, n
run("probe resumed", *ME, "probe", str(good)); assert (count(good, "new.jsonl"), count(good, "again.jsonl")) == (600, 60)
run("full before the gates", *ME, "full", str(good), want=1); assert count(good, "new.jsonl") == 600
assert run("gates", *PY39, "gates_alone.py", str(good)).strip().endswith("PROBE PASS")
run("full until the credit ends", *ME, "full", str(good), want=1, mode="no credit"); n = count(good, "new.jsonl"); assert 700 < n < 1100, n
run("full resumed", *ME, "full", str(good)); assert count(good, "new.jsonl") == 6536
spent = sum(u["spent"] for u in A.R.lines(good / "usage.jsonl")); print(f"the stand-in charged ${spent:.2f}", flush=True)
run("rows", sys.executable, "-B", "rows_alone.py", str(good))
text = run("score", *PY39, "score_alone.py", str(good)); assert "right alone 0 : 0" in text and "51.5% -> 51.5%" in text and text.count("PASS") == 4
text = run("second program", *PY39, "recompute_alone.py", str(good)); assert "right alone 0 : 0" in text and "+0.0 points" in text.replace("-0.0", "+0.0")
print("REHEARSAL PASS")
