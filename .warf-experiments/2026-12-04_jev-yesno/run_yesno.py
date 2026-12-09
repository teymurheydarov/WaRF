"""BOUNDARY asked as a yes/no ("noul") question on one frozen project of the large test (README.md "The arm").

One call per change: the state WaRF's orchestrator builds for BOUNDARY (captured from orchestrator._call_agent with
a stub provider that only records it), BOUNDARY's persona as the instructions, the question `verdict` of type "noul"
with DECISION_CRITERIA's REJECT / APPROVE texts as its true / false criteria, model jev-1.13. p(REJECT) = noul,
rendered and read back as WaRF reads a Choice answer (two decimals). Stops at the first HTTP 402, at an answer from
another snapshot than the stored answers', and when the first 20 answers' input tokens do not differ from the stored
Choice calls' by one constant (README.md "Stop rules"). Resumes.

    python run_yesno.py <name>            # writes yesno_<name>.jsonl here
    python run_yesno.py <name> --check    # the format check: the project's first unanswered change only
Exit codes: 0 every change answered, 1 errors left (resume), 2 HTTP 402, 3 snapshot, 4 format, 5 token check."""
import json
import os
import sys
import tempfile
import threading
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

os.environ["WARF_HOME"] = tempfile.mkdtemp(prefix="warf-yesno-")
HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP.parent)); sys.path.insert(0, str(EXP / "big-test"))
import warf.orchestrator as orch  # noqa: E402
from warf.calibration import p_reject_from_text  # noqa: E402
from warf.providers import (DECISION_CRITERIA, DEFAULT_TIMEOUT, Completion, ProviderError,  # noqa: E402
                            SystemOneProvider)
from warf.state import persona_hash  # noqa: E402
from run_jev import INPUT_LABEL, context_of  # noqa: E402  (../big-test/run_jev.py: the stored run's context)
import warf.paths  # noqa: E402

# run_jev's imports reach ../laya-five/run_five.py, which points WARF_HOME at its own folder: point it at a fresh
# temporary folder again, after every import, and drop any resolution made meanwhile.
os.environ["WARF_HOME"] = tempfile.mkdtemp(prefix="warf-yesno-")
warf.paths.resolution.cache_clear()

SNAPSHOT = "typesafe/jev-1.13-20260917"      # every stored BOUNDARY answer's snapshot
PERSONA_HASH = "500973c48f91"
TOKEN_CHECK = 20


class _Recorder:
    """A stub decision provider: records what _call_agent would send, answers nothing real."""
    kind = "decision"

    def __init__(self):
        self.seen = None

    def complete(self, system, user, model, timeout=DEFAULT_TIMEOUT, **kw):
        if kw.get("question") is not None:
            raise RuntimeError("BOUNDARY is a verdict seat")
        self.seen = (system, user, model)
        return Completion(text="APPROVE\np(APPROVE)=0.50  p(REJECT)=0.50")


def requests_of(items, persona, context):
    """Per change, the (state, model) orchestrator._call_agent builds for BOUNDARY in run_review."""
    rec, real = _Recorder(), orch.get_provider
    orch.get_provider = lambda name: rec
    try:
        out = {}
        for it in items:
            rec.seen = None
            orch._call_agent(persona, it["code"], it["domain"], input_label=INPUT_LABEL, context=context,
                             provider="jev", model="jev-1.13")
            system, user, model = rec.seen
            if system != persona:
                raise SystemExit(f"{it['id']}: the recorded instructions are not BOUNDARY's persona")
            out[it["id"]] = (user, model)
        return out
    finally:
        orch.get_provider = real


class YesNo(SystemOneProvider):
    def ask(self, state, persona, model, timeout=DEFAULT_TIMEOUT):
        """The yes/no twin of SystemOneProvider._ask's verdict question: same model, state, instructions and
        question name; type noul, criteria true = REJECT's text, false = APPROVE's."""
        payload = json.dumps({
            "model": model,
            "state": state,
            "questions": {"verdict": {"type": "noul", "instructions": persona,
                                      "criteria": {"true": DECISION_CRITERIA["REJECT"],
                                                   "false": DECISION_CRITERIA["APPROVE"]}}},
        }).encode("utf-8")
        headers = {"Content-Type": "application/json"}
        if self._api_key:
            headers["Authorization"] = f"Bearer {self._api_key}"
        body = self._post(urllib.request.Request(f"{self._base_url}/v1/systemone", data=payload, headers=headers,
                                                 method="POST"), timeout)
        answer = (body.get("answers") or {}).get("verdict") or {}
        p = answer.get("noul")
        if (answer.get("type") not in (None, "noul") or isinstance(p, bool) or not isinstance(p, (int, float))
                or not 0.0 <= float(p) <= 1.0):
            raise ProviderError(f"FORMAT: no noul answer in [0, 1]: {str(body)[:300]}")
        reported = body.get("model") or model
        text = self._rendered(float(p), f"answer={'YES' if float(p) > 0.5 else 'NO'}", reported)
        usage = body.get("usage") or {}
        return float(p), text, reported, int(usage.get("input_tokens") or 0), int(usage.get("output_tokens") or 0)


def main(name, check):
    if not os.environ.get("TYPESAFE_API_KEY"):
        sys.exit("TYPESAFE_API_KEY is not set")
    folder = EXP / f"big-{name}"
    boundary = {p["name"]: p for p in json.loads((folder / "panel3.json").read_text(encoding="utf-8"))}["BOUNDARY"]
    persona = boundary["persona"]
    if boundary["model"] != "jev-1.13" or persona_hash(persona) != PERSONA_HASH:
        sys.exit("panel3.json's BOUNDARY is not the stored one")
    items = [json.loads(l) for l in (folder / "items.jsonl").open(encoding="utf-8")]
    choice_tokens = {}
    for l in (folder / "sessions.jsonl").open(encoding="utf-8"):
        r = json.loads(l)
        for v in r["votes"]:
            if v["agent"] == "BOUNDARY":
                choice_tokens[r["artifact"]] = v["tokens_in"]
    out = HERE / f"yesno_{name}.jsonl"
    done = {json.loads(l)["id"] for l in out.open(encoding="utf-8")} if out.exists() else set()
    todo = [it for it in items if it["id"] not in done]
    if check:
        todo = todo[:1]
    reqs = requests_of(todo, persona, context_of(folder, name))
    print(f"{name}: {len(todo)} calls ({len(done)} of {len(items)} answered before)", flush=True)
    backend = YesNo()
    lock, stop = threading.Lock(), threading.Event()
    state = {"n": len(done), "new": 0, "tokens": 0, "errors": 0, "code": 0, "diffs": []}

    def halt(code, msg):
        with lock:
            if not state["code"]:
                state["code"] = code
            print(f"  STOP ({code}): {msg}", flush=True)
        stop.set()

    def run(it):
        if stop.is_set():
            return
        user, model = reqs[it["id"]]
        try:
            p, text, reported, t_in, t_out = backend.ask(user, persona, model)
        except Exception as exc:          # noqa: BLE001  (counted; 402 and format stop the run; resumed later)
            msg = str(exc)
            if "HTTP 402" in msg:
                halt(2, f"HTTP 402 at {it['id']}: {msg[:200]}")
            elif msg.startswith("FORMAT") or (check and "HTTP 4" in msg):
                halt(4, f"{it['id']}: {msg[:300]}")
            with lock:
                state["errors"] += 1
                print(f"  error {it['id']}: {msg[:200]}", flush=True)
            return
        if reported != SNAPSHOT:
            halt(3, f"{it['id']} answered by {reported}, not {SNAPSHOT}")
            return
        p_reject = p_reject_from_text(text)
        if p_reject is None:
            with lock:
                state["errors"] += 1
                print(f"  error {it['id']}: unreadable rendering {text[:120]!r}", flush=True)
            return
        line = json.dumps({"id": it["id"], "p_reject": p_reject, "noul": p, "model": reported, "tokens_in": t_in,
                           "tokens_out": t_out, "choice_tokens_in": choice_tokens.get(it["id"]),
                           "at": datetime.now(timezone.utc).isoformat(timespec="seconds")})
        with lock:
            with out.open("a", encoding="utf-8") as f:
                f.write(line + "\n")
            state["n"] += 1; state["new"] += 1; state["tokens"] += t_in
            if check:
                print(f"  check {it['id']}: noul={p!r} -> p_reject {p_reject}, {reported}, input tokens {t_in} "
                      f"(stored Choice call {choice_tokens.get(it['id'])}), output tokens {t_out}", flush=True)
            if len(state["diffs"]) < TOKEN_CHECK and choice_tokens.get(it["id"]) is not None:
                state["diffs"].append(t_in - choice_tokens[it["id"]])
                if len(state["diffs"]) == TOKEN_CHECK:
                    ds = sorted(set(state["diffs"]))
                    print(f"  token check on {TOKEN_CHECK} answers: yes/no minus Choice input tokens = {ds}", flush=True)
                    if len(ds) != 1:
                        stop.set(); state["code"] = state["code"] or 5
                        print("  STOP (5): the differences are not one constant", flush=True)
            if state["new"] % 500 == 0:
                print(f"  {state['n']} of {len(items)} answered, input tokens {state['tokens']}", flush=True)

    with ThreadPoolExecutor(1 if check else 6) as ex:
        list(ex.map(run, todo))
    left = len(items) - state["n"]
    print(f"done: {state['new']} new answers, {state['n']} of {len(items)} answered, {left} left, input tokens "
          f"{state['tokens']} (about ${state['tokens'] * 4.2e-8:.2f}), errors {state['errors']}", flush=True)
    if state["code"]:
        sys.exit(state["code"])
    if check:
        sys.exit(0)
    sys.exit(1 if left else 0)


if __name__ == "__main__":
    args = sys.argv[1:]
    main(args[0], "--check" in args[1:])
