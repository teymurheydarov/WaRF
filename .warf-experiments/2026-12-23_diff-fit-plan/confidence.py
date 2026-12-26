"""Verdict and confidence of three last steps on the 6,000 stored changes, with WaRF's own engine functions.
    python confidence.py     # Python 3.14; reads lambda.jsonl; writes confidence.log"""
import json, os, sys, tempfile
from collections import Counter
from pathlib import Path
HERE = Path(__file__).resolve().parent
os.environ["WARF_HOME"] = tempfile.mkdtemp(prefix="warf-plan-")   # never the repository's .warf/
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE.parent.parent))
from warf.engine import capped_evidence, learned_decision, logodds_boundary, logodds_decision, logodds_tau  # noqa: E402
rows = [json.loads(l) for l in (HERE / "lambda.jsonl").open(encoding="utf-8")]
DOM = {round(logodds_tau(d), 9): d for d in ("LOGIC", "SECURITY", "PERFORMANCE")}
def pooled(e, dom):
    lam = sum(e.values()); b = logodds_boundary(lam, e)      # each seat is its own group (questions differ)
    return (b.value, "HIGH") if b is not None else tuple(v.value for v in logodds_decision(lam, e, dom)[:2])
C = {}
for x in rows:
    dom = DOM[round(x["tau"], 9)]
    got = {"no labels": pooled({s: capped_evidence(r, 0.5) for s, r in x["r"].items()}, dom), "calibrated": pooled(x["e"], dom),
           "shipped": tuple(v.value for v in learned_decision(x["shipped"], dom)[:2])}
    for a, v in got.items():
        for size in ("all", "1-3" if x["added"] <= 3 else ">3"):
            C.setdefault((size, "defects" if x["defective"] else "clean", a), Counter())[f"{v[0]} {v[1]}"] += 1
out = []
for k in sorted(C):
    c = C[k]; out.append(f"{k[0]:<4}{k[1]:<8}{k[2]:<11}{sum(c.values()):>5}: " + "  ".join(
        f"{v} {c[v]}" for v in ("REJECT HIGH", "REJECT MEDIUM", "REJECT LOW", "APPROVE LOW", "APPROVE MEDIUM", "APPROVE HIGH")))
print("\n".join(out)); (HERE / "confidence.log").write_text("\n".join(out) + "\n", encoding="utf-8")
