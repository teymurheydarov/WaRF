"""
Moving model alias test (docs/spec/logodds-aggregation.md, section 5): `jev-latest` is answered by
whichever version it points to, and a seat on it is treated as a seat on the version that answered.

Reviews run through run_review and the real provider; only SystemOneProvider._post, the one method
that reaches the network, is replaced. No model, no network, no credentials.

Usage:  python tools/test_alias.py
"""
import json
import os
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
_HOME = tempfile.mkdtemp(prefix="warf-alias-")
os.environ["WARF_HOME"] = _HOME
os.environ["WARF_NO_BROWSER"] = "1"
for _var in ("TYPESAFE_BASE_URL", "WARF_PROVIDER", "WARF_MODEL"):
    os.environ.pop(_var, None)
os.environ["TYPESAFE_API_KEY"] = "test-key"

from warf import orchestrator  # noqa: E402
from warf.calibration import Calibrator  # noqa: E402
from warf.engine import Confidence, LLR_REJECT  # noqa: E402
from warf.logger import session_dict  # noqa: E402
from warf.providers import SystemOneProvider  # noqa: E402
from warf.sast import SAST_AGENT_NAME, SAST_OMEGA  # noqa: E402
from warf.state import AgentProfile, persona_hash, save_profiles  # noqa: E402

DIFF = "@@ -1 +1,2 @@\n x = 1\n+y = 2\n"      # one added line, so that a locate seat has something to answer
V14, V16 = "typesafe/jev-1.14-20261014", "typesafe/jev-1.16-20261216"

answers = {}     # persona -> (version that answers, p(REJECT))
asked = []       # the model name of every request, in order


def fake_post(self, request, timeout):
    body = json.loads(request.data.decode("utf-8"))
    (qid, q), = body["questions"].items()
    version, p = answers[q["instructions"]]
    asked.append(body["model"])
    clean, defective = next(pair for pair in (("APPROVE", "REJECT"), ("NO", "YES"), ("NONE", "L1"))
                            if pair[0] in q["criteria"])
    return {"model": version, "usage": {"input_tokens": 1, "output_tokens": 0},
            "answers": {qid: {"choice": defective if p > 0.5 else clean,
                              "probabilities": {clean: 1 - p, defective: p}, "confidence": 0.5}}}


SystemOneProvider._post = fake_post


def check(cond, what):
    print(f"  {'ok  ' if cond else 'FAIL'}  {what}")
    if not cond:
        raise SystemExit(1)


def close(x, y):
    return abs(x - y) <= 1e-9


def seat(name, model=None, question=None):
    return AgentProfile(name=name, persona=f"P {name}", provider="jev", model=model, question=question,
                        persona_hash=persona_hash(f"P {name}"))


profiles_path = Path(_HOME) / "profiles" / "alias_test.json"
profiles_path.parent.mkdir(parents=True, exist_ok=True)
log = Path(_HOME) / "alias.jsonl"


def review(panel, given, aggregate="logodds", domain="LOGIC", code="x = 1", **kw):
    """One review; `given` maps a seat's name to (version that answers, p(REJECT))."""
    answers.clear()
    answers.update({f"P {name}": a for name, a in given.items()})
    asked.clear()
    save_profiles(profiles_path, panel)
    return orchestrator.run_review(code, domain, profiles_path, verbose=False, aggregate=aggregate, log_path=log, **kw)


def labelled(panel, version, n):
    """n clean and n defective sessions, all judged right: a real review of each class on `version`, n times."""
    out = []
    for y, p in ((1, 0.01), (-1, 0.99)):
        r = review(panel, {s.name: (version, p) for s in panel}, aggregate="vote", no_early_stop=True, code=DIFF)
        out.append({**session_dict(r, "x.py"), "oracle": {"type": "DEVELOPER", "x_star": y}})
    return out * n


def write_log(sessions):
    log.write_text("".join(json.dumps(s) + "\n" for s in sessions), encoding="utf-8")


write_log([])
one = [seat("J")]

print("\n=== the logged model is the version that answered ===")
models = [session_dict(review(one, {"J": (v, 0.9)}), "x.py")["votes"][0]["model"] for v in (V14, V16)]
check(asked == ["jev-latest"], "a seat without a model asks for jev-latest")
check(models == [V14, V16], f"answers of two versions are logged under two names: {models}")
r = review([seat("C", question="check"), seat("L", question="locate")], {"C": (V14, 0.9), "L": (V16, 0.9)},
           code=DIFF, no_early_stop=True)
check([(v.model, v.p_reject) for v in r.votes] == [(V14, 0.9), (V16, 0.9)], "check and locate answers too")
check([v.get("asked_model") for v in session_dict(r, "x.py")["votes"]] == ["jev-latest"] * 2, "the alias is logged next to them")
rec = session_dict(review(one, {"J": ("", 0.9)}), "x.py")["votes"][0]
check(rec["model"] == "jev-latest" and "asked_model" not in rec, "an answer that names no version is logged under the alias")

print("\n=== logodds: the fit is the answering version's ===")
write_log(labelled(one, V14, 10))
r14, r16 = review(one, {"J": (V14, 0.9)}), review(one, {"J": (V16, 0.9)})
check(r14.votes[0].calibration == "platt", "20 labelled answers of 1.14 calibrate an answer of 1.14")
check(r16.votes[0].calibration == "capped", "they do not calibrate an answer of 1.16")
old = labelled(one, V14, 10)
for s in old:                                  # as logged before the version was recorded
    s["votes"][0]["model"] = s["votes"][0].pop("asked_model", "jev-latest")
write_log(old)
check(review(one, {"J": (V14, 0.9)}).votes[0].calibration == "capped",
      "votes logged as jev-latest, of whichever version, calibrate no answer")

print("\n=== a panel that names its version keeps its history ===")
pinned = [seat("J", "jev-1.14")]
stored = labelled(pinned, V14, 10)
check({(s["votes"][0]["model"], s["votes"][0].get("asked_model")) for s in stored} == {("jev-1.14", None)},
      "jev-1.14 is logged as jev-1.14 and nothing else, whatever the service reports")
write_log(stored)
check(review(pinned, {"J": (V14, 0.9)}).votes[0].calibration == "platt", "and matches votes logged as jev-1.14")

print("\n=== pooling: one alias is one model ===")
two = [seat("S1"), seat("S2")]
write_log(labelled(two[:1], V14, 40))
r = review(two[:1], {"S1": (V14, 0.99)})
strong = r.votes[0].evidence
check(r.confidence is Confidence.HIGH, f"S1 alone crosses the boundary ({strong:+.2f})")
r = review(two, {"S1": (V14, 0.99), "S2": (V14, 0.01)})
check(len(asked) == 2, "with a second seat on the alias, S1 does not stop the review before S2 has answered")
r = review(two, {"S1": (V14, 0.99), "S2": (V16, 0.99)})
check(len(asked) == 2 and close(r.sprt_lambda, (strong + 0.5 * LLR_REJECT) / 2),
      f"seats answered by two versions in one review are averaged, not summed: {r.sprt_lambda:+.3f}")

print("\n=== learned: an alias seat is a seat on the version that answers ===")


def learned(panel, given, mode, what, **kw):
    """
    A learned review on the alias, which must equal the review of the same panel with every alias seat pinned to
    the full name of the version that answers it: no alias, so none of the code under test decides that one.
    """
    r = review(panel, given, aggregate="learned", **kw)
    n = len(asked)
    pins = review([seat(s.name, s.model or given[s.name][0], s.question) for s in panel], given, aggregate="learned", **kw)
    got, want = ([x.aggregate, x.learned, x.decision, x.confidence, k, [(v.calibration, v.evidence) for v in x.votes]]
                 for x, k in ((r, n), (pins, len(asked))))
    check(r.aggregate == mode, f"{what}: {r.aggregate}, Λ = {r.sprt_lambda:+.2f}")
    check(got == want and close(r.sprt_lambda, pins.sprt_lambda), "  the same review as with the version pinned")
    return r


h14, h16 = labelled(two, V14, 20), labelled(two, V16, 25)
write_log(h14)
r = learned(two, {"S1": (V14, 0.99), "S2": (V14, 0.99)}, "learned", "labels and answers of 1.14")
check(r.learned["n_clean"] == 20 and all(v.evidence < -1 for v in r.votes), "  and the weights are not zero")
learned(two + [seat("NEW")], {"S1": (V14, 0.55), "S2": (V14, 0.55), "NEW": (V14, 0.05)}, "learned",
        "a seat without labels joins the panel")

# The alias moves: the log still says 1.14, and 1.16 answers.
r = learned(two, {"S1": (V16, 0.99), "S2": (V16, 0.99)}, "logodds", "labels of 1.14, answers of 1.16")
check(all(v.calibration == "capped" for v in r.votes) and "learned" not in session_dict(r, "x.py"),
      "  uncalibrated, and the record says logodds")
r = learned(two, {"S1": (V14, 0.99), "S2": (V16, 0.99)}, "learned", "the alias moves between two seats")
check(r.votes[0].evidence < -1 and r.votes[1].evidence == 0, "  1.14 keeps its weight, 1.16 has none yet")
with_locate = [seat("S1"), seat("L", question="locate")]
write_log(labelled(with_locate, V14, 20))
learned(with_locate, {"S1": (V16, 0.99), "L": (V16, 0.99)}, "logodds", "a seat of the alias abstains, unasked")
mixed = [seat("S1"), seat("P", "jev-1.14"), seat("S2")]
write_log(labelled(mixed, V14, 20))
r = learned(mixed, {"S1": (V16, 0.99), "P": (V14, 0.99), "S2": (V16, 0.99)}, "learned", "a seat pinned to jev-1.14 between two")
check([(v.agent_name, v.evidence < -1) for v in r.votes] == [("S1", False), ("P", True), ("S2", False)],
      "  it keeps its weight, and its place in the order")

real_bandit, orchestrator.bandit_vote = orchestrator.bandit_vote, lambda path: (-1, "one HIGH finding", 1, 1)
write_log(h14)
r = learned(two, {"S1": (V16, 0.99), "S2": (V16, 0.99)}, "logodds", "with a SAST vote",
            domain="SECURITY", sast_path=Path("x.py"))
orchestrator.bandit_vote = real_bandit
check((r.votes[0].agent_name, r.votes[0].calibration) == (SAST_AGENT_NAME, "fixed")
      and close(r.sprt_lambda, SAST_OMEGA * LLR_REJECT + 0.5 * LLR_REJECT), "  the SAST vote keeps its fixed evidence")

# The alias moves back to a version with labels enough for each seat's own fit, but not for the panel's.
write_log(h16[:20] + h14)
r = learned(two, {"S1": (V16, 0.99), "S2": (V16, 0.01)}, "logodds", "20 labels of 1.16 below 40 of 1.14")
check(len(asked) == 2 and r.votes[0].evidence < -2.5, "  S1 alone is beyond B, and S2 is still asked")
r = learned(two, {"S1": (V16, 0.99), "S2": (V16, 0.99)}, "logodds", "both seats reject")
check(r.confidence is Confidence.HIGH, "  with the whole alias answered, a Λ beyond B is HIGH")

write_log(h14 + h16)
r = learned(two, {"S1": (V16, 0.99), "S2": (V16, 0.99)}, "learned", "enough labels of 1.16")
check((r.learned["n_clean"], r.learned["n_defective"]) == (25, 25), "  fitted on the sessions of 1.16 only")

print("\n=== the version expected behind the alias ===")
write_log(h16 + labelled([seat("S1", "jev-1.14"), seat("S2", "jev-1.14")], V14, 1))
learned(two, {"S1": (V16, 0.99), "S2": (V16, 0.99)}, "learned", "a session pinned to jev-1.14 says nothing about the alias")
unlabelled = {k: v for k, v in h16[0].items() if k != "oracle"}
write_log(h14 + [unlabelled])
check(Calibrator(log).expected_model("jev", "jev-latest") == V16, "the last logged answer counts, labelled or not")
check([Calibrator(log).expected_model(*a) for a in (("jev", "jev-1.14"), ("anthropic", "claude-haiku-latest"))]
      == ["jev-1.14", "claude-haiku-latest"], "a named version, and an alias whose version is not reported, are themselves")

print("\nall checks passed")
