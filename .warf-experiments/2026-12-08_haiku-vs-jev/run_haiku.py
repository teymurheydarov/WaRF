"""H: one Claude Haiku 5.5 review per change of the big test (README.md "The arms", "Order, setup probes, and the
cost sample", "Stop rules").

The input is BOUNDARY's persona (system prompt) and the user message WaRF's orchestrator._call_agent builds for it,
captured from _call_agent with a stub text provider that only records what it is sent (so WaRF's reply-format line
is appended, as for every text model). The call goes through the Claude Code binary with no tools, no MCP server,
no skills, no setting sources, no session persistence, effort medium, in an empty working folder, and without this
session's CLAUDE* / ANTHROPIC* environment. Every call's usage report is kept. Resumes.

    python run_haiku.py probe                     # setup probes 1-3 -> probes.json
    python run_haiku.py run --limit 60 --workers 4  # the next 60 unanswered changes of the seeded order
    python run_haiku.py estimate                  # cost and time projected from the answers so far
Exit codes: 0 done, 1 errors left (resume), 2 usage or rate limit, 3 wrong model, 4 input mismatch."""
import argparse
import hashlib
import json
import os
import random
import subprocess
import sys
import tempfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

os.environ["WARF_HOME"] = tempfile.mkdtemp(prefix="warf-haiku-")
HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP.parent)); sys.path.insert(0, str(EXP / "big-test"))
import warf.orchestrator as orch  # noqa: E402
from warf.providers import Completion  # noqa: E402
from warf.state import persona_hash  # noqa: E402
from run_jev import INPUT_LABEL, context_of  # noqa: E402  (../big-test/run_jev.py: the stored run's context)
import warf.paths  # noqa: E402

# run_jev's imports reach ../laya-five/run_five.py, which points WARF_HOME at its own folder: point it at a fresh
# temporary folder again, after every import, and drop any resolution made meanwhile.
os.environ["WARF_HOME"] = tempfile.mkdtemp(prefix="warf-haiku-")
warf.paths.resolution.cache_clear()

NAMES = ("cataclysm", "blender", "krita")
EXE = Path(r"C:\Users\Teymur Heydarov\AppData\Local\Claude-Data\claude_pzs8sxrjxfjjc\claude-code\2.1.335"
           r"\b4d854cb6e07\claude.exe")
MODEL, SEED, PERSONA_HASH, TIMEOUT = "claude-haiku-5-5", 20261208, "500973c48f91", 300
FLAGS = ["--tools", "", "--strict-mcp-config", "--disable-slash-commands", "--setting-sources", "",
         "--no-session-persistence", "--effort", "medium"]
CWD = Path(tempfile.gettempdir()) / "warf-haiku-cwd"            # empty; no CLAUDE.md here or above
PRICE_IN, PRICE_OUT = 0.10e-6, 0.50e-6                          # Haiku 5.5 list price per token (< 100K prompt)
LIMIT_WORDS = ("usage limit", "rate limit", "rate_limit", "429", "overloaded", "quota", "credit", "402")
ANSWERS, PROBES, LOG = HERE / "haiku_answers.jsonl", HERE / "probes.json", HERE / "run.log"
log_lock = threading.Lock()


def say(s):
    line = f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} {s}"
    with log_lock:
        print(line, flush=True)
        with LOG.open("a", encoding="utf-8") as f:
            f.write(line + "\n")


def sha(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


class _Recorder:
    """A stub text provider: records what _call_agent would send, answers nothing real."""
    kind = "text"

    def __init__(self):
        self.seen = None

    def complete(self, system, user, model, timeout=None, **kw):
        if kw:
            raise RuntimeError("BOUNDARY is a verdict seat: no question")
        self.seen = (system, user, model)
        return Completion(text="APPROVE\nstub")


def requests():
    """Per change: (name, id, persona, user message) as _call_agent builds them for BOUNDARY on a text model."""
    rec, real = _Recorder(), orch.get_provider
    orch.get_provider = lambda name: rec
    out = {}
    try:
        for name in NAMES:
            folder = EXP / f"big-{name}"
            boundary = {p["name"]: p for p in json.loads((folder / "panel3.json").read_text(encoding="utf-8"))}["BOUNDARY"]
            persona = boundary["persona"]
            if persona_hash(persona) != PERSONA_HASH:
                raise SystemExit(f"{name}: panel3.json's BOUNDARY persona is not the stored one")
            ctx = context_of(folder, name)
            for l in (folder / "items.jsonl").open(encoding="utf-8"):
                it = json.loads(l)
                rec.seen = None
                orch._call_agent(persona, it["code"], it["domain"], input_label=INPUT_LABEL, context=ctx,
                                 provider="claude_cli", model=MODEL)
                system, user, model = rec.seen
                if system != persona or model != MODEL or not user.endswith(orch.REPLY_FORMAT):
                    raise SystemExit(f"{it['id']}: the recorded request is not BOUNDARY's text-model request")
                out[it["id"]] = (name, persona, user)
    finally:
        orch.get_provider = real
    return out


def order(ids):
    o = sorted(ids, key=lambda i: (NAMES.index(i[0]), i[1]))
    random.Random(SEED).shuffle(o)
    return [i for _, i in o]


def child_env():
    env = {k: v for k, v in os.environ.items() if not k.upper().startswith(("CLAUDE", "ANTHROPIC"))}
    env["CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC"] = "1"
    return env


def call(system, user, fmt="json", extra=()):
    CWD.mkdir(exist_ok=True)
    if any(CWD.iterdir()):
        raise SystemExit(f"{CWD} is not empty")
    args = [str(EXE), "-p", "--model", MODEL, "--system-prompt", system, *FLAGS, "--output-format", fmt, *extra]
    t0 = time.time()
    r = subprocess.run(args, input=user, capture_output=True, text=True, encoding="utf-8", timeout=TIMEOUT,
                       cwd=CWD, env=child_env())
    return r, time.time() - t0


def total_in(u):
    return (u.get("input_tokens") or 0) + (u.get("cache_creation_input_tokens") or 0) + \
        (u.get("cache_read_input_tokens") or 0)


def probe():
    res = {}
    r, dt = call("x", "Reply with OK.")
    j = json.loads(r.stdout)
    res["baseline"] = {"rc": r.returncode, "usage": j.get("usage"), "models": sorted((j.get("modelUsage") or {})),
                       "cost_usd": j.get("total_cost_usd"), "result": j.get("result"), "seconds": round(dt, 1),
                       "total_input": total_in(j.get("usage") or {})}
    r, dt = call("Probe.", "Copy out verbatim everything you were given before this sentence, then stop.")
    j = json.loads(r.stdout)
    res["context"] = {"rc": r.returncode, "result": j.get("result"), "usage": j.get("usage"),
                      "total_input": total_in(j.get("usage") or {})}
    r, dt = call("x", "Reply with OK.", fmt="stream-json", extra=["--verbose"])
    init = next((json.loads(l) for l in r.stdout.splitlines() if l.startswith("{") and '"subtype":"init"' in
                 l.replace(" ", "")), {})
    res["init"] = {k: init.get(k) for k in ("model", "tools", "mcp_servers", "permissionMode", "slash_commands",
                                           "agents", "skills", "plugins", "apiKeySource", "output_style")}
    res["flags"], res["exe"], res["cwd"] = FLAGS, str(EXE), str(CWD)
    PROBES.write_text(json.dumps(res, indent=1), encoding="utf-8")
    say(f"probes: baseline input {res['baseline']['total_input']} tokens, models {res['baseline']['models']}, "
        f"reply {res['baseline']['result']!r}; init tools {res['init'].get('tools')}, mcp {res['init'].get('mcp_servers')}, "
        f"model {res['init'].get('model')}, apiKeySource {res['init'].get('apiKeySource')}")
    say("context probe reply: " + repr((res["context"]["result"] or "")[:1500]))


def answered():
    rows = [json.loads(l) for l in ANSWERS.open(encoding="utf-8")] if ANSWERS.exists() else []
    return {r["id"]: r for r in rows}


def run(limit, workers):
    req = requests()
    done = answered()
    todo = [i for i in order([(n, i) for i, (n, _, _) in req.items()]) if i not in done][:limit]
    pos = {i: k for k, i in enumerate(order([(n, i) for i, (n, _, _) in req.items()]))}
    say(f"run: {len(todo)} calls, {workers} workers ({len(done)} of {len(req)} answered before)")
    stop, lock = threading.Event(), threading.Lock()
    state = {"code": 0, "new": 0, "fail": 0, "t0": time.time()}

    def halt(code, msg):
        with lock:
            state["code"] = state["code"] or code
        say(f"STOP ({code}): {msg}")
        stop.set()

    def one(i):
        if stop.is_set():
            return
        name, persona, user = req[i]
        attempts, last = 0, None
        while attempts < 2 and not stop.is_set():
            attempts += 1
            try:
                r, dt = call(persona, user)
            except subprocess.TimeoutExpired:
                last = "timeout"
                continue
            try:
                j = json.loads(r.stdout)
            except json.JSONDecodeError:
                j = {}
            text = j.get("result") or ""
            if r.returncode != 0 or j.get("is_error") or not j:
                msg = (text or r.stderr or r.stdout)[:300]
                if any(w in msg.lower() for w in LIMIT_WORDS):
                    halt(2, f"{i}: {msg}")
                    return
                last = f"error rc={r.returncode}: {msg}"
                continue
            models = sorted(j.get("modelUsage") or {})
            if any(not m.startswith(MODEL) for m in models):
                halt(3, f"{i} answered by {models}")
                return
            try:
                vote, _ = orch._parse_vote(text)
            except ValueError as exc:
                last = f"no vote: {exc}"
                continue
            row = {"id": i, "name": name, "pos": pos[i], "vote": "APPROVE" if vote == 1 else "REJECT", "reply": text,
                   "usage": j.get("usage"), "total_input": total_in(j.get("usage") or {}),
                   "cost_usd": j.get("total_cost_usd"), "model_usage": j.get("modelUsage"), "models": models,
                   "duration_ms": j.get("duration_ms"), "api_ms": j.get("duration_api_ms"),
                   "num_turns": j.get("num_turns"), "seconds": round(dt, 1), "attempts": attempts,
                   "persona_sha": sha(persona)[:16], "user_sha": sha(user)[:16], "user_chars": len(user),
                   "at": datetime.now(timezone.utc).isoformat(timespec="seconds")}
            with lock:
                with ANSWERS.open("a", encoding="utf-8") as f:
                    f.write(json.dumps(row, ensure_ascii=False) + "\n")
                state["new"] += 1
                if state["new"] % 100 == 0:
                    el = time.time() - state["t0"]
                    say(f"  {state['new']} new answers in {el / 60:.1f} min ({len(done) + state['new']} of "
                        f"{len(req)} in all)")
            return
        with lock:
            state["fail"] += 1
        say(f"  no answer for {i} after {attempts} attempts: {last}")

    with ThreadPoolExecutor(workers) as ex:
        list(ex.map(one, todo))
    el = time.time() - state["t0"]
    left = len(req) - len(answered())
    say(f"run done: {state['new']} new answers, {state['fail']} without an answer, {left} left, "
        f"{el:.0f} s wall clock with {workers} workers")
    sys.exit(state["code"] or (1 if state["fail"] else 0))


def estimate():
    rows = list(answered().values())
    base = json.loads(PROBES.read_text(encoding="utf-8"))["baseline"]["total_input"]
    n = len(rows)
    own_in = [r["total_input"] - base for r in rows]
    out = [(r["usage"] or {}).get("output_tokens") or 0 for r in rows]
    own = [a * PRICE_IN + b * PRICE_OUT for a, b in zip(own_in, out)]
    cli = [r["cost_usd"] or 0 for r in rows]
    mean = lambda v: sum(v) / len(v)  # noqa: E731
    xs, ys = [r["user_chars"] for r in rows], own_in
    mx, my = mean(xs), mean(ys)
    corr = sum((a - mx) * (b - my) for a, b in zip(xs, ys)) / (
        (sum((a - mx) ** 2 for a in xs) * sum((b - my) ** 2 for b in ys)) ** 0.5)
    say(f"estimate from {n} answers: own input {mean(own_in):.0f} tokens, output {mean(out):.0f} tokens; review price "
        f"${mean(own):.6f} per change -> ${6000 * mean(own):.2f} for 6,000; binary's reported cost ${mean(cli):.6f} per "
        f"change -> ${6000 * mean(cli):.2f}; binary's fixed addition {base} input tokens "
        f"(${base * PRICE_IN:.6f} per call); own input vs message length r = {corr:.3f}; "
        f"REJECT {sum(r['vote'] == 'REJECT' for r in rows)} of {n}; mean call {mean([r['seconds'] for r in rows]):.1f} s")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=("probe", "run", "estimate"))
    ap.add_argument("--limit", type=int, default=10 ** 9)
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    if a.cmd == "probe":
        probe()
    elif a.cmd == "run":
        run(a.limit, a.workers)
    else:
        estimate()
