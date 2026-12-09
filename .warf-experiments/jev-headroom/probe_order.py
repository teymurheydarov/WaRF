"""Probe, 2026-11-18 (40 Jev calls, about $0.003): does Jev's verdict depend on the order of its options? BOUNDARY's
verdict (jev-1.13, PPSSPP's context, the stored diff input as ../pp-set/run_pp.py sends it) on 20 seeded PPSSPP
changes, once with WaRF's order (APPROVE, REJECT) and once swapped (REJECT, APPROVE). A state-dependent order bias
could be averaged out; a uniform shift cannot help. The run's output is kept in probe_order.log.

    python probe_order.py      # makes the 40 calls again and rewrites probe_order.log"""
import json
import math
import random
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP / "jev-regions")); sys.path.insert(0, str(EXP / "confirm-set" / "jev-learned"))
from run_regions import PROJECTS  # noqa: E402  (also puts WaRF on the path)
from run_learned import INPUT_LABEL  # noqa: E402
from warf.providers import DECISION_CRITERIA, get_provider  # noqa: E402
from warf.state import load_profiles  # noqa: E402

out = []


def say(s=""):
    out.append(s); print(s, flush=True)


def lg(p):
    p = max(0.01, min(0.99, p))
    return math.log(p / (1 - p))


items_path, ctx = PROJECTS["pp"]
context = ctx()
b = {p.name: p for p in load_profiles(EXP / "pooled-dev" / "history" / "profiles" / "uniform.json",
                                      reconcile=False)}["BOUNDARY"]
items = [json.loads(l) for l in items_path.open(encoding="utf-8")]
sample = random.Random(11).sample(items, 20)
prov = get_provider("jev")
stored = {}
for l in (EXP / "pp-set" / "sessions.jsonl").open(encoding="utf-8"):
    r = json.loads(l)
    for v in r["votes"]:
        if v["agent"] == "BOUNDARY":
            stored[r["artifact"]] = v["p_reject"]
rows = []
for it in sample:
    msg = f"Domain: {it['domain']}\n\nProject context:\n{context}\n\n{INPUT_LABEL}:\n```\n{it['code']}\n```"
    got = {}
    for order in ("AR", "RA"):
        crit = (DECISION_CRITERIA if order == "AR"
                else {"REJECT": DECISION_CRITERIA["REJECT"], "APPROVE": DECISION_CRITERIA["APPROVE"]})
        body = prov._ask("jev-1.13", msg, b.persona, crit, 120)
        got[order] = float(body["answers"]["verdict"]["probabilities"]["REJECT"])
    rows.append((stored[it["id"]], got["AR"], got["RA"]))
    say(f"{it['id'][:40]:<40} stored {stored[it['id']]:.2f}  AR {got['AR']:.2f}  RA {got['RA']:.2f}")
s, a, r = zip(*rows)
say("corr(AR, stored) %.3f  corr(RA, AR) %.3f  mean |RA-AR| %.3f  mean (RA-AR) %+.3f" % (
    statistics.correlation([lg(x) for x in a], [lg(x) for x in s]),
    statistics.correlation([lg(x) for x in r], [lg(x) for x in a]),
    statistics.fmean(abs(x - y) for x, y in zip(r, a)), statistics.fmean(x - y for x, y in zip(r, a))))
(HERE / "probe_order.log").write_text("\n".join(out) + "\n", encoding="utf-8")
