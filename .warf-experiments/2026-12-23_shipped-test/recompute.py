"""After the scoring: the primary comparison again without score_shipped.py, with WaRF's own code (fit_platt, approve_logodds, logodds_tau),
the counts taken from the stored inputs and the seats' answers from sessions.jsonl. Then two checks of the new answers.
    python recompute.py -> recompute.log   (Python 3.14)"""
import json, math, os, random, statistics, sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent; EXP = HERE.parent
os.environ["WARF_HOME"] = tempfile.mkdtemp(prefix="warf-rec-"); sys.dont_write_bytecode = True
sys.path.insert(0, str(EXP.parent))
from warf.calibration import approve_logodds, fit_platt  # noqa: E402
from warf.engine import logodds_tau  # noqa: E402

S = ("BOUNDARY", "LOCATE", "CHECKLIST"); out = []
def say(s): out.append(s); print(s)
W = json.loads((HERE / "weights.json").read_text(encoding="utf-8"))["arms"]["SHIPPED"]; w = W["weights"]
lines = lambda p: [json.loads(l) for l in p.open(encoding="utf-8")]
def counts(it):
    d = it["code"].split("\n\n" + "─" * 60 + "\n")[0].split("\n"); inh = False; a = r = h = 0
    for l in d:                                   # a hunk-aware reader, unlike the scorer's prefix rule
        if l.startswith("@@"): h += 1; inh = True
        elif inh and l.startswith("+"): a += 1
        elif inh and l.startswith("-"): r += 1
        elif l.startswith("diff --git"): inh = False
    p = it["file"].lower(); t = "test" in p
    return math.log1p(a), math.log1p(r), math.log1p(h), float(not t and p.endswith((".h", ".hpp", ".hh", ".hxx", ".inl"))), float(t)
tot = [0, 0]; agree = []
STO = {"rdb": ("pooled-dev/history/sessions_LO_ctx.jsonl", "pooled-dev/five-seats/sessions_live.jsonl"), "ddb": ("ddb-set/sessions.jsonl",), "pp": ("pp-set/sessions.jsonl",)}
for n in ("rdb", "ddb", "pp"):
    D = [x for x in lines(EXP / f"{n}-set" / "items.jsonl") if x["kind"] == "defective"]; I = D + lines(HERE / n / "clean_items.jsonl")[:400]
    r = {(s["artifact"], v["agent"]): approve_logodds(min(.99, max(.01, v["p_reject"]))) for s in lines(HERE / n / "sessions.jsonl") for v in s["votes"]}
    y = {x["id"]: x["kind"] == "clean" for x in I}; ship, pan = {}, {}
    for x in I:
        f = counts(x); m = (w["seats*ln(1+added)"] * f[0] + w["seats*ln(1+hunks)"] * f[2] + w["seats*header"] * f[3] + w["seats*test"] * f[4]) / 3
        b = W["bias"] + sum(w[k] * v for k, v in zip(("ln(1+added)", "ln(1+removed)", "ln(1+hunks)", "header", "test"), f))
        ship[x["id"]] = (b + sum((w[s] + m) * r[x["id"], s] for s in S) >= logodds_tau(x["domain"])) == y[x["id"]]
    rng = random.Random(77); P, N = [i for i in y if not y[i]], [i for i in y if y[i]]; rng.shuffle(P); rng.shuffle(N)
    dom = {x["id"]: x["domain"] for x in I}
    for k in range(10):                            # other folds than the scorer's: shows how much the folds matter
        te = P[k::10] + N[k::10]; tr = [i for i in y if i not in set(te)]
        fit = {s: fit_platt([r[i, s] for i in tr], [1 if y[i] else -1 for i in tr]) for s in S}
        pan.update({i: (sum(fit[s].evidence(r[i, s]) for s in S) >= logodds_tau(dom[i])) == y[i] for i in te})
    u, v = sum(ship[i] and not pan[i] for i in y), sum(pan[i] and not ship[i] for i in y); tot[0] += u; tot[1] += v
    say(f"{n}: SHIPPED right {sum(ship.values())}/800; PANEL3 with other folds {sum(pan.values())}/800; right alone {u} : {v}")
    old = {(s["artifact"], v["agent"]): v["p_reject"] for f in STO[n] for s in lines(EXP / f) for v in s["votes"]}
    for s in S:
        a = [(approve_logodds(min(.99, max(.01, old[x["id"], s]))), r[x["id"], s]) for x in D]
        agree.append(f"{n} {s} {statistics.correlation(*zip(*a)):.3f} (mean shift {statistics.mean(q - p for p, q in a):+.3f})")
say(f"together {tot[0]} : {tot[1]}"); say("new against November answers on the 1,200 defects, correlation: " + "; ".join(agree))
(HERE / "recompute.log").write_text("\n".join(out) + "\n", encoding="utf-8")
