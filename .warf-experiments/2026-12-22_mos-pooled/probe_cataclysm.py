"""Probe summary (README.md "Probe and full run"): the screen's outcomes, the sizes and types of the changes, the cost.
Reads no vote and no probability of Jev.

    python probe_cataclysm.py      # writes probe_summary.log and probe.json
"""
import collections
import json
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP / "2026-12-20_mos-unmatched"))
import rows_new as RN  # noqa: E402

out = []


def say(s):
    out.append(s); print(s)


def lines(path):
    return [json.loads(l) for l in path.open(encoding="utf-8")]


def auc(P, N):
    return sum((a > b) + 0.5 * (a == b) for a in P for b in N) / (len(P) * len(N))


items, new = lines(EXP / "big-cataclysm" / "items.jsonl"), lines(HERE / "clean_items.jsonl")[:1000]
assert len(new) == 1000 and len({x["commit"] for x in new}) == 1000
scr = lines(HERE / "screened.jsonl")
upto = next(i for i, r in enumerate(scr) if r.get("id") == new[-1]["id"]) + 1
outcome = collections.Counter(r["outcome"] for r in scr[:upto])
say(f"screened {upto} pairs for 1000 clean: {dict(outcome)}")
res = {"screened": upto, "outcomes": outcome, "groups": []}
A = {}
for name, xs in (("defective", [x for x in items if x["kind"] == "defective"]),
                 ("clean, size-matched", [x for x in items if x["kind"] == "clean"]), ("clean, natural mix", new)):
    f = [RN.feats(x) for x in xs]
    A[name] = [x["added"] for x in f]
    g = {"name": name, "n": len(xs), "median": statistics.median(A[name]), "share3": sum(a <= 3 for a in A[name]) / len(xs),
         "header": sum(x["ftype"] == "header" for x in f) / len(xs), "auc": None}
    if name != "defective":
        g["auc"] = auc(A["defective"], A[name])
    years = sorted(int(x["date"][:4]) for x in xs)
    say(f"{name}: n {g['n']}, added lines median {g['median']}, at most 3 {g['share3']:.3f}, headers {g['header']:.3f}, "
        f"added-line AUC against the defects {g['auc'] and round(g['auc'], 3)}, "
        f"years {years[len(years) // 4]}-{years[3 * len(years) // 4]} (quartiles)")
    res["groups"].append(g)
ses, kind, tok = lines(HERE / "sessions.jsonl"), collections.Counter(), collections.Counter()
builds = collections.defaultdict(set)
for s in ses:
    kind[s["kind"]] += 1
    tok[s["kind"]] += sum(v["tokens_in"] for v in s["votes"])
    for v in s["votes"]:
        builds[v["agent"]].add(v["reasoning"].split("[", 1)[1].split(":")[0])
usd = {k: v * 4.2e-8 for k, v in tok.items()}
res["reviews"] = {"n": len(ses), "kind": kind, "tokens": tok, "usd": sum(usd.values()),
                  "full_usd": sum(1000 * usd[k] / kind[k] for k in kind)}
say(f"reviews {len(ses)} ({dict(kind)}), input tokens {dict(tok)}, ${sum(usd.values()):.3f}; "
    f"2,000 reviews at these means: ${res['reviews']['full_usd']:.2f}")
say("Jev builds: " + ", ".join(f"{k} {sorted(v)}" for k, v in builds.items()))
(HERE / "probe_summary.log").write_text("\n".join(out) + "\n", encoding="utf-8")
(HERE / "probe.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
