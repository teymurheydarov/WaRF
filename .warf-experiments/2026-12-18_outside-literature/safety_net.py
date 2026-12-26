"""Amendment 3 of README.md: a conditional safety net on PANEL3's decisions, and where the floor sits by confidence.
Stored answers only, no calls.

    py safety_net.py      # reads rows.jsonl and the big test's stored views; writes safety_net.log
"""
import json
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
QS = (0.015, 0.05, 0.10)
out = []


def say(s=""):
    print(s)
    out.append(s)


def binom_upper(k, n):
    """One-sided P(X >= k) for X ~ Bin(n, 1/2)."""
    return sum(comb(n, i) for i in range(k, n + 1)) / 2 ** n if n else 1.0


rows = [json.loads(l) for l in (HERE / "rows.jsonl").open(encoding="utf-8")]
views = {}
for p in ("cataclysm", "blender", "krita"):
    for l in (EXP / f"big-{p}" / "views.jsonl").open(encoding="utf-8"):
        v = json.loads(l)
        views.setdefault(v["view"], {})[(p, v["id"])] = v["p_reject"]

for S in ("big", "dev"):
    R = [x for x in rows if x["set"] == S]
    n = len(R)
    for x in R:
        x["m"] = sum(x["e"].values()) - x["tau"]
        x["ok"] = (x["m"] < 0) == x["defective"]
        x["floor"] = all((x["e"][s] - x["tau"] < 0) != x["defective"] for s in x["e"])
    acc = sum(x["ok"] for x in R) / n
    say(f"== {S}: {n} changes, PANEL3 accuracy {100 * acc:.1f}%, floor {sum(x['floor'] for x in R)}")
    sigs = {"Haiku (positive control)": {(x["project"], x["id"]): 1.0 if x["H"] else 0.0 for x in R}}
    if S == "big":
        sigs.update({"Jev REV view": views["REV"], "Jev OLD view": views["OLD"]})
    say("  A. safety net. APPROVE side: flip the top q of PANEL3's APPROVE by the signal; REJECT side: flip the "
        "lowest q of its REJECT")
    for name, sig in sigs.items():
        for side in ("APPROVE", "REJECT"):
            for q in (QS if not name.startswith("Haiku") else (None,)):
                sl, tot = [], 0
                for p in sorted({x["project"] for x in R}):
                    pool = [x for x in R if x["project"] == p and (x["m"] >= 0) == (side == "APPROVE")
                            and (x["project"], x["id"]) in sig]
                    tot += len(pool)
                    if q is None:
                        pick = [x for x in pool if sig[(x["project"], x["id"])] == (1.0 if side == "APPROVE" else 0.0)]
                    else:
                        pool.sort(key=lambda x: sig[(x["project"], x["id"])], reverse=(side == "APPROVE"))
                        pick = pool[:max(1, round(q * len(pool)))]
                    sl += pick
                k = sum(x["defective"] == (side == "APPROVE") for x in sl)       # the flip is right on these
                gain = (2 * k - len(sl)) / n
                where = "all Haiku " + ("REJECT" if side == "APPROVE" else "APPROVE") if q is None else f"q {100 * q:.1f}%"
                floor_in = sum(x["floor"] for x in sl)
                say(f"    {name:<26}{side:<8}{where:<20} slice {len(sl):>4} of {tot:>4}: flip right on {k:>4} "
                    f"({100 * k / max(1, len(sl)):.0f}%), one-sided p {binom_upper(k, len(sl)):.3g}, "
                    f"accuracy {100 * gain:+.2f} pt, floor changes in slice {floor_in}")
    say("  B. where the floor sits (changes ordered by |PANEL3 margin| per project; the surest part is automated)")
    for c in (0.4, 0.6):
        auto = []
        for p in sorted({x["project"] for x in R}):
            P = sorted([x for x in R if x["project"] == p], key=lambda x: -abs(x["m"]))
            auto += P[:round(c * len(P))]
        fl = sum(x["floor"] for x in R)
        err = sum(not x["ok"] for x in R)
        say(f"    coverage {100 * c:.0f}%: automated accuracy {100 * sum(x['ok'] for x in auto) / len(auto):.1f}%; "
            f"floor in the automated part {sum(x['floor'] for x in auto)} of {fl} "
            f"({100 * sum(x['floor'] for x in auto) / fl:.0f}%); PANEL3 errors automated "
            f"{sum(not x['ok'] for x in auto)} of {err} ({100 * sum(not x['ok'] for x in auto) / err:.0f}%)")
    say()
(HERE / "safety_net.log").write_text("\n".join(out) + "\n", encoding="utf-8")
