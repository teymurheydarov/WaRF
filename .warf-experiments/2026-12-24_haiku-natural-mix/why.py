"""After the result, exploratory: is Haiku behind because it has no labels? Stored answers only. py why.py -> why.log"""
import json
import sys
from pathlib import Path
import numpy as np
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent; EXP = HERE.parent
sys.path.insert(0, str(EXP / "2026-12-23_shipped-test"))
import score_shipped as SS  # noqa: E402
BIG, DEV = ("blender", "krita", "cataclysm"), ("rdb", "ddb", "pp")
lines = lambda p: [json.loads(l) for l in p.open(encoding="utf-8")]  # noqa: E731
first = {r["id"]: r["vote"] for f in ("2026-12-08_haiku-vs-jev/haiku_answers.jsonl", "2026-12-17_haiku-seat-confirm/haiku_answers_dev.jsonl") for r in lines(EXP / f)}
new = {r["id"]: r["vote"] for r in lines(HERE / "haiku_answers_nat.jsonl")}
nat = {**SS.ns["SETS"], **{p: [x for x in lines(EXP / "2026-12-23_shipped-test" / "rows.jsonl") if x["project"] == p] for p in DEV}}
rows, mos = [], []
for p in BIG + DEV:
    R = SS.vectors(nat[p]); o = SS.ns["oof"](R, "MOS"); rows += R; mos += [o[x["id"]] for x in R]
y = np.array([x["defective"] for x in rows]); pj = np.array([x["project"] for x in rows])
H = np.array([(first if x["defective"] else new)[x["id"]] == "REJECT" for x in rows])
S = {"PANEL3": np.array([sum(x["e"].values()) - x["tau"] for x in rows]), "Jev alone": np.array([x["e"]["BOUNDARY"] - x["tau"] for x in rows]),
     "Jev, raw": np.array([x["r"]["BOUNDARY"] for x in rows]), "MOS": np.array(mos)}
out = []
def say(s): out.append(s); print(s)
def vs(a, b, T):
    u, v = int(((a == y) & (b != y) & T).sum()), int(((b == y) & (a != y) & T).sum()); return "%+.2f pt, %d:%d, p %.2g" % (100 * (u - v) / T.sum(), u, v, SS.mcnemar(u, v))
ALL = np.ones(len(y), bool); dev = np.isin(pj, DEV)
say("1. Without labels: Haiku against Jev's own verdict (p > 0.5)")
for n, T in (("all", ALL), ("large", ~dev), ("small", dev)):
    r = S["Jev, raw"] < 0
    say("  %s: Jev %d/%d, BA %.2f; Haiku %d/%d, BA %.2f; Haiku ahead by %s" % (n, (r & y & T).sum(), (r & ~y & T).sum(), 50 * (r[T & y].mean() + 1 - r[T & ~y].mean()),
        (H & y & T).sum(), (H & ~y & T).sum(), 50 * (H[T & y].mean() + 1 - H[T & ~y].mean()), vs(H, r, T)))
say("2. At Haiku's own number of false alarms (one threshold per rule over all projects): defects found")
nf = int((H & ~y).sum())
for a, s in S.items():
    t = np.sort(s[~y])[nf]; r = s < t
    say("  %s: %d defects at %d false alarms (Haiku %d); PANEL-type rule ahead by %s" % (a, (r & y).sum(), (r & ~y).sum(), (H & y).sum(), vs(r, H, ALL)))
say("3. New clean changes that are also in the size-matched sets, asked twice: ")
both = [i for i in new if i in first and i.endswith(":clean")]
say("  %d changes, same verdict %d, approve to reject %d, reject to approve %d" % (len(both), sum(first[i] == new[i] for i in both),
    sum(first[i] == "APPROVE" and new[i] == "REJECT" for i in both), sum(first[i] == "REJECT" and new[i] == "APPROVE" for i in both)))
again = [i for i in new if i in first and not i.endswith(":clean")]
say("  defects asked twice: %d, first rejects %d, second rejects %d" % (len(again), sum(first[i] == "REJECT" for i in again), sum(new[i] == "REJECT" for i in again)))
say("4. WaRF's panel without labels of the project (NO LABELS of the third test: raw answers, clipped, summed)")
lo, hi = SS.cap()
nl = np.array([sum(min(hi, max(lo, v)) for v in x["r"].values()) - x["tau"] for x in rows]) < 0
for n, T in (("all", ALL), ("large", ~dev), ("small", dev)):
    say("  %s: panel %d/%d, BA %.2f; Haiku %.2f; panel ahead by %s" % (n, (nl & y & T).sum(), (nl & ~y & T).sum(), 50 * (nl[T & y].mean() + 1 - nl[T & ~y].mean()),
        50 * (H[T & y].mean() + 1 - H[T & ~y].mean()), vs(nl, H, T)))
want = json.loads((EXP / "2026-12-23_shipped-test" / "score.json").read_text(encoding="utf-8"))
say("  control, the third test's own count for the small sets: %s" % json.dumps({k: v for k, v in want.items() if k in ("arms", "all")})[:600])
def pair(a, b, T=ALL):
    u, v = int(((a == y) & (b != y) & T).sum()), int(((b == y) & (a != y) & T).sum())
    return {"u": u, "v": v, "gain": 100 * (u - v) / int(T.sum()), "p": SS.mcnemar(u, v)}
at = {a: int(((s < np.sort(s[~y])[nf]) & y).sum()) for a, s in S.items()}
(HERE / "why.json").write_text(json.dumps({"haiku_vs_raw": pair(H, S["Jev, raw"] < 0), "nolabels": {"caught": int((nl & y).sum()), "false_alarms": int((nl & ~y).sum()),
    "ba": 50 * float(nl[y].mean() + 1 - nl[~y].mean())}, "nolabels_vs_haiku": pair(nl, H), "defects_at_haikus_false_alarms": at}, indent=1), encoding="utf-8")
(HERE / "why.log").write_text("\n".join(out) + "\n", encoding="utf-8")
