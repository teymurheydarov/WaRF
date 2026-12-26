"""H on the development sets: one Claude Haiku 5.5 review per change of RocksDB, DuckDB and PPSSPP (README.md "The
Haiku seat", "Cost, time, stops"). A copy of ../2026-12-08_haiku-vs-jev/run_haiku.py with the three sets' inputs.

The input is BOUNDARY's persona (system prompt) and the user message WaRF's orchestrator._call_agent builds for it,
captured from _call_agent with a stub text provider that only records what it is sent (so WaRF's reply-format line
is appended, as for every text model). Each set's context is the one its stored Jev run used: the CONTEXT constant of
../pooled-dev/history/run_lo_ctx.py, ../ddb-set/run_ddb.py and ../pp-set/run_pp.py (the context file, then the
project's defect profile), imported from those scripts. The call goes through the Claude Code binary with no tools,
no MCP server, no skills, no setting sources, no session persistence, effort medium, in an empty working folder, and
without this session's CLAUDE* / ANTHROPIC* environment. Every call's usage report is kept. Resumes.

    python run_haiku_dev.py check                       # offline input checks -> check.log (no call)
    python run_haiku_dev.py probe                       # setup probes 1-3 -> probes.json
    python run_haiku_dev.py run --limit 20 --workers 6  # the next 20 unanswered changes of the seeded order
    python run_haiku_dev.py estimate --workers 6        # cost and time projected from the answers so far; go / no go
Exit codes: 0 done, 1 errors left, 2 usage or rate limit, 3 wrong model, 4 input mismatch."""
import argparse
import hashlib
import importlib.util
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

os.environ["WARF_HOME"] = tempfile.mkdtemp(prefix="warf-haiku-dev-")
HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP.parent))
import warf.orchestrator as orch  # noqa: E402
from warf.providers import Completion  # noqa: E402
from warf.state import persona_hash  # noqa: E402
import warf.paths  # noqa: E402


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# The stored Jev runs' own context constants. At import these scripts only set paths and read their context files;
# their runs are under `if __name__ == "__main__"`.
_RDB = _load("stored_run_lo_ctx", EXP / "pooled-dev" / "history" / "run_lo_ctx.py")
_DDB = _load("stored_run_ddb", EXP / "ddb-set" / "run_ddb.py")
_PP = _load("stored_run_pp", EXP / "pp-set" / "run_pp.py")
from run_learned import INPUT_LABEL  # noqa: E402  (the label the three stored runs used; on sys.path via run_ddb)

# run_learned's imports reach ../laya-five/run_five.py, which points WARF_HOME at its own folder, and run_ddb /
# run_pp point it at their own temporary folders: point it at a fresh temporary folder again, after every import, and
# drop any resolution made meanwhile.
os.environ["WARF_HOME"] = tempfile.mkdtemp(prefix="warf-haiku-dev-")
warf.paths.resolution.cache_clear()

HEAD = "\n\nDefects found in this project's past changes (from labelled reviews):\n"
SETS = {   # name: items, BOUNDARY's profile, the stored run's context, the plan's context file, the defect profile
    "rdb": (EXP / "rdb-set" / "items.jsonl", EXP / "pooled-dev" / "history" / "profiles" / "uniform.json",
            _RDB.CONTEXT, EXP / "pooled-dev" / "context" / "rocksdb_context.md",
            EXP / "pooled-dev" / "history" / "defect_profile.md"),
    "ddb": (EXP / "ddb-set" / "items.jsonl", EXP / "ddb-set" / "panel_all.json", _DDB.CONTEXT,
            EXP / "ddb-set" / "ddb_context.md", EXP / "ddb-set" / "defect_profile.md"),
    "pp": (EXP / "pp-set" / "items.jsonl", EXP / "pp-set" / "panel_all.json", _PP.CONTEXT,
           EXP / "pp-set" / "pp_context.md", EXP / "pp-set" / "defect_profile.md"),
}
STORED = {"rdb": EXP / "pooled-dev" / "history" / "sessions_LO_ctx.jsonl", "ddb": EXP / "ddb-set" / "sessions.jsonl",
          "pp": EXP / "pp-set" / "sessions.jsonl"}   # the stored Jev runs (BOUNDARY's answers)
NAMES = tuple(SETS)
# run_haiku.py's binary (2.1.335) is no longer installed; this is the installed one (README.md, amendment).
EXE = Path(r"C:\Users\Teymur Heydarov\AppData\Local\Claude-Data\claude_pzs8sxrjxfjjc\claude-code\2.1.345"
           r"\a93061786b48\claude.exe")
MODEL, SEED, PERSONA_HASH, TIMEOUT = "claude-haiku-5-5", 20261217, "500973c48f91", 300
FLAGS = ["--tools", "", "--strict-mcp-config", "--disable-slash-commands", "--setting-sources", "",
         "--no-session-persistence", "--effort", "medium"]
CWD = Path(tempfile.gettempdir()) / "warf-haiku-cwd"            # empty; no CLAUDE.md here or above (as on 12-08)
PRICE_IN, PRICE_OUT = 0.10e-6, 0.50e-6                          # Haiku 5.5 list price per token (< 100K prompt)
LIMIT_WORDS = ("usage limit", "rate limit", "rate_limit", "429", "overloaded", "quota", "credit", "402")
GO_DOLLARS, GO_HOURS = 6.0, 3.0                                 # README.md "Order", step 2
ANSWERS, PROBES, LOG = HERE / "haiku_answers_dev.jsonl", HERE / "probes.json", HERE / "run.log"
log_lock = threading.Lock()


def say(s):
    line = f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} {s}"
    with log_lock:
        print(line, flush=True)
        with LOG.open("a", encoding="utf-8") as f:
            f.write(line + "\n")


def die(code, msg):
    say(f"STOP ({code}): {msg}")
    sys.exit(code)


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


def persona_of(name):
    profile = SETS[name][1]
    boundary = {p["name"]: p for p in json.loads(profile.read_text(encoding="utf-8"))}["BOUNDARY"]
    if persona_hash(boundary["persona"]) != PERSONA_HASH:
        die(4, f"{name}: {profile.name}'s BOUNDARY persona is not the stored one")
    return boundary["persona"]


def context_of(name):
    _, _, ctx, rules, profile = SETS[name]
    if ctx != rules.read_text(encoding="utf-8").strip() + HEAD + profile.read_text(encoding="utf-8").strip():
        die(4, f"{name}: the stored run's context is not {rules.name} + its defect profile")
    return ctx


def items_of(name):
    return [json.loads(l) for l in SETS[name][0].open(encoding="utf-8")]


def requests():
    """Per change: (name, id, persona, user message) as _call_agent builds them for BOUNDARY on a text model."""
    rec, real = _Recorder(), orch.get_provider
    orch.get_provider = lambda name: rec
    out, personas = {}, set()
    try:
        for name in NAMES:
            persona, ctx = persona_of(name), context_of(name)
            personas.add(persona)
            for it in items_of(name):
                rec.seen = None
                orch._call_agent(persona, it["code"], it["domain"], input_label=INPUT_LABEL, context=ctx,
                                 provider="claude_cli", model=MODEL)
                system, user, model = rec.seen
                expected = (f"Domain: {it['domain']}\n\nProject context:\n{ctx}\n\n{INPUT_LABEL}:\n```\n{it['code']}\n```"
                            f"\n\n{orch.REPLY_FORMAT}")
                if system != persona or model != MODEL or user != expected:
                    die(4, f"{it['id']}: the recorded request is not BOUNDARY's text-model request")
                if it["id"] in out:
                    die(4, f"{it['id']}: the id is not unique across the sets")
                out[it["id"]] = (name, persona, user)
    finally:
        orch.get_provider = real
    if len(personas) != 1:
        die(4, "BOUNDARY's persona differs between the sets")
    return out


def order(ids):
    o = sorted(ids, key=lambda i: (NAMES.index(i[0]), i[1]))
    random.Random(SEED).shuffle(o)
    return [i for _, i in o]


def child_env():
    env = {k: v for k, v in os.environ.items() if not k.upper().startswith(("CLAUDE", "ANTHROPIC"))}
    env["CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC"] = "1"
    return env


def exe_version():
    if not EXE.exists():
        die(4, f"{EXE} does not exist")
    r = subprocess.run([str(EXE), "--version"], capture_output=True, text=True, encoding="utf-8", timeout=60,
                       cwd=CWD, env=child_env())
    return (r.stdout or r.stderr).strip()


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


def check():
    """Offline input checks (no model call): sets, persona, context, the stored context's token check, binary."""
    lines = []

    def note(s):
        lines.append(s)
        say("check: " + s)

    req = requests()
    note(f"{len(req)} requests captured; every one equals Domain + Project context + '{INPUT_LABEL}' + the code + "
         f"WaRF's reply-format line; persona hash {PERSONA_HASH} in all three profiles, one persona text")
    for name in NAMES:
        its = items_of(name)
        nd = sum(it["kind"] != "clean" for it in its)
        note(f"{name}: {len(its)} changes ({nd} defective, {len(its) - nd} clean); context = {SETS[name][3].name} + "
             f"{SETS[name][4].relative_to(EXP)} ({len(context_of(name))} chars), as the stored run built it")
    # The stored Jev runs' BOUNDARY answers and their input tokens; the 12-15 reproduction (R) rebuilt V0's input
    # with the same context construction (../jev-regions/run_regions.py) and got the same Jev token count.
    stored = {}
    for name, f in STORED.items():
        tok = []
        for l in f.open(encoding="utf-8"):
            r = json.loads(l)
            for v in r["votes"]:
                if v["agent"] == "BOUNDARY":
                    if v["persona"] != PERSONA_HASH:
                        die(4, f"{name}: a stored BOUNDARY vote has persona {v['persona']}")
                    stored[(name, r["artifact"])] = v["tokens_in"]
                    tok.append(v["tokens_in"])
        note(f"{name}: stored BOUNDARY answers {len(tok)}, mean Jev input {sum(tok) / len(tok):.0f} tokens")
    rows = [json.loads(l) for l in (EXP / "2026-12-15_jev-exploration" / "answers.jsonl").open(encoding="utf-8")]
    R = [r for r in rows if r["view"] == "R"]
    eq = sum(stored[(r["project"], r["id"])] == r["tokens_in"] for r in R)
    note(f"12-15 reproduction R (same context construction): Jev input tokens equal the stored ones on {eq} of {len(R)}")
    if eq != len(R):
        die(4, "the stored context could not be confirmed")
    CWD.mkdir(exist_ok=True)
    note(f"binary {EXE} exists: {EXE.exists()}; version {exe_version()!r}; working folder {CWD} empty: "
         f"{not any(CWD.iterdir())}")
    (HERE / "check.log").write_text("\n".join(lines) + "\n", encoding="utf-8")


def probe():
    res = {"version": exe_version()}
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
                                           "agents", "skills", "plugins", "apiKeySource", "output_style",
                                           "claude_code_version")}
    res["flags"], res["exe"], res["cwd"] = FLAGS, str(EXE), str(CWD)
    PROBES.write_text(json.dumps(res, indent=1), encoding="utf-8")
    say(f"probes: binary {res['version']!r}; baseline input {res['baseline']['total_input']} tokens, models "
        f"{res['baseline']['models']}, reply {res['baseline']['result']!r}; init tools {res['init'].get('tools')}, "
        f"mcp {res['init'].get('mcp_servers')}, model {res['init'].get('model')}, apiKeySource "
        f"{res['init'].get('apiKeySource')}")
    say("context probe reply: " + repr((res["context"]["result"] or "")[:1500]))


def answered():
    rows = [json.loads(l) for l in ANSWERS.open(encoding="utf-8")] if ANSWERS.exists() else []
    return {r["id"]: r for r in rows}


def run(limit, workers):
    req = requests()
    done = answered()
    full = order([(n, i) for i, (n, _, _) in req.items()])
    todo = [i for i in full if i not in done][:limit]
    pos = {i: k for k, i in enumerate(full)}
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
            if not models or any(not m.startswith(MODEL) for m in models):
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


def estimate(workers):
    req = requests()
    rows = list(answered().values())
    bad = [r["id"] for r in rows if r["user_sha"] != sha(req[r["id"]][2])[:16] or
           r["persona_sha"] != sha(req[r["id"]][1])[:16]]
    base = json.loads(PROBES.read_text(encoding="utf-8"))["baseline"]["total_input"]
    n, N = len(rows), len(req)
    own_in = [r["total_input"] - base for r in rows]
    out = [(r["usage"] or {}).get("output_tokens") or 0 for r in rows]
    own = [a * PRICE_IN + b * PRICE_OUT for a, b in zip(own_in, out)]
    cli = [r["cost_usd"] or 0 for r in rows]
    full = [r["total_input"] * PRICE_IN + b * PRICE_OUT for r, b in zip(rows, out)]
    mean = lambda v: sum(v) / len(v)  # noqa: E731
    xs, ys = [r["user_chars"] for r in rows], own_in
    mx, my = mean(xs), mean(ys)
    corr = sum((a - mx) * (b - my) for a, b in zip(xs, ys)) / (
        (sum((a - mx) ** 2 for a in xs) * sum((b - my) ** 2 for b in ys)) ** 0.5)
    hours = N * mean([r["seconds"] for r in rows]) / workers / 3600
    dollars = N * mean(own)
    say(f"estimate from {n} answers: own input {mean(own_in):.0f} tokens, output {mean(out):.0f} tokens; review price "
        f"${mean(own):.6f} per change -> ${dollars:.2f} for {N:,}; with the binary's fixed addition "
        f"${N * mean(full):.2f}; binary's reported cost ${mean(cli):.6f} per change -> ${N * mean(cli):.2f}; "
        f"binary's fixed addition {base} input tokens; own input vs message length r = {corr:.3f}; "
        f"REJECT {sum(r['vote'] == 'REJECT' for r in rows)} of {n}; mean call {mean([r['seconds'] for r in rows]):.1f} s "
        f"-> {hours:.2f} h for {N:,} at {workers} parallel calls; sent messages equal a fresh capture: "
        f"{n - len(bad)} of {n}")
    go = dollars <= GO_DOLLARS and hours <= GO_HOURS and not bad and corr > 0
    say(f"cost sample: {'GO' if go else 'NO GO'} (projection ${dollars:.2f} <= ${GO_DOLLARS:.0f} and {hours:.2f} h <= "
        f"{GO_HOURS:.0f} h; inputs as captured; own input grows with the message)")
    sys.exit(0 if go else 1)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=("check", "probe", "run", "estimate"))
    ap.add_argument("--limit", type=int, default=10 ** 9)
    ap.add_argument("--workers", type=int, default=6)
    a = ap.parse_args()
    if a.cmd == "check":
        check()
    elif a.cmd == "probe":
        probe()
    elif a.cmd == "run":
        run(a.limit, a.workers)
    else:
        estimate(a.workers)
