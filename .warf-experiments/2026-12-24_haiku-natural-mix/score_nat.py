"""Score Haiku on the natural mix once (README.md "Analysis", "Gates"). Stored answers only.

    py score_nat.py --rehearse   # the gates G5 and the output format with made-up Haiku answers on the clean changes
    py score_nat.py              # Python 3.9 with numpy; score.log, score.json
The gates run first; a failure stops the script before anything about Haiku's result is printed."""
import json
import random
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP / "2026-12-23_shipped-test"))
import score_shipped as SS  # noqa: E402  (main guarded)
ns, mcnemar = SS.ns, SS.mcnemar
BIG, DEV = ("blender", "krita", "cataclysm"), ("rdb", "ddb", "pp")
ARMS = ("Jev alone", "PANEL3", "MOS")
KNOWN = {"Jev alone": (3177, 1108), "PANEL3": (3211, 1037), "MOS": (3286, 927)}
BINS = ((0, 3), (4, 10), (11, 30), (31, 100), (101, 10 ** 9))
PRICE_IN, PRICE_OUT = 0.10e-6, 0.50e-6
lines = lambda p: [json.loads(l) for l in p.open(encoding="utf-8")]  # noqa: E731
out, res = [], {}


def say(s=""):
    out.append(s); print(s, flush=True)


def gate(name, ok, text):
    say(f"{name}: {text}: {'PASS' if ok else 'FAIL'}")
    if not ok:
        raise SystemExit(f"{name} failed: Haiku's result is not computed")


def counts(rej, y):
    return int(rej[y].sum()), int(rej[~y].sum())


def ba(rej, y):
    return 50 * float(rej[y].mean() + 1 - rej[~y].mean())


def main(rehearse):
    f1, f2 = EXP / "2026-12-08_haiku-vs-jev" / "haiku_answers.jsonl", EXP / "2026-12-17_haiku-seat-confirm" / "haiku_answers_dev.jsonl"
    old = {r["id"]: r for f in (f1, f2) for r in lines(f)}
    nat = {**ns["SETS"], **{p: [x for x in lines(EXP / "2026-12-23_shipped-test" / "rows.jsonl") if x["project"] == p] for p in DEV}}
    rows, rej = [], {a: [] for a in ARMS}
    for p in BIG + DEV:
        R = SS.vectors(nat[p]); o = ns["oof"](R, "MOS"); rows += R
        rej["Jev alone"] += [x["e"]["BOUNDARY"] < x["tau"] for x in R]
        rej["PANEL3"] += [sum(x["e"].values()) - x["tau"] < 0 for x in R]
        rej["MOS"] += [o[x["id"]] < 0 for x in R]
    rej = {a: np.array(v, bool) for a, v in rej.items()}
    y = np.array([x["defective"] for x in rows]); pj = np.array([x["project"] for x in rows]); add = np.array([x["added"] for x in rows])
    assert len(rows) == 8400 and y.sum() == 4200
    if rehearse:
        rnd = random.Random(1)
        new = {x["id"]: {"vote": "REJECT" if rnd.random() < 0.1 else "APPROVE", "models": ["claude-haiku-5-5"]} for x in rows if not x["defective"]}
        new.update({x["id"]: {"vote": old[x["id"]]["vote"], "models": ["claude-haiku-5-5"]} for x in rnd.sample([x for x in rows if x["defective"]], 420)})
    else:
        new = {r["id"]: r for r in lines(HERE / "haiku_answers_nat.jsonl")}

    clean = [x["id"] for x in rows if not x["defective"]]
    again = [x["id"] for x in rows if x["defective"] and x["id"] in new]
    missing = sum(i not in new for i in clean) + 420 - len(again)
    gate("G3", missing <= 46 and all(m.startswith("claude-haiku-5-5") for r in new.values() for m in r["models"]),
         f"{len(new)} answers, {missing} of 4620 missing, only claude-haiku-5-5")
    up = sum(old[i]["vote"] == "APPROVE" and new[i]["vote"] == "REJECT" for i in again)
    down = sum(old[i]["vote"] == "REJECT" and new[i]["vote"] == "APPROVE" for i in again)
    p = mcnemar(up, down)
    gate("G4", p >= 0.05, f"{len(again)} defects asked twice: same verdict {len(again) - up - down}, approve to reject {up}, "
                          f"reject to approve {down}, p {p:.3g}")
    res["drift"] = {"n": len(again), "up": up, "down": down, "p": p}
    m = [x for x in lines(EXP / "2026-12-18_outside-literature" / "rows.jsonl")]
    got = [counts(np.array([old[x["id"]]["vote"] == "REJECT" for x in m if x["project"] in S]),
                  np.array([x["defective"] for x in m if x["project"] in S])) for S in (BIG, DEV)]
    gate("G5", got == [(1830, 561), (779, 157)], f"Haiku on the size-matched sets {got}")
    got = {a: counts(rej[a], y) for a in ARMS}
    gate("G5", got == KNOWN, f"the Jev arms on the natural mix {got}")

    ans = np.array([x["defective"] or x["id"] in new for x in rows])
    vote = np.array([(old if x["defective"] else new).get(x["id"], {"vote": ""})["vote"] == "REJECT" for x in rows])

    def versus(a, b, T=ans):
        u, v = int(((a == y) & (b != y) & T).sum()), int(((b == y) & (a != y) & T).sum())
        return {"u": u, "v": v, "p": mcnemar(u, v), "gain": 100 * (u - v) / int(T.sum())}
    gate("G5", versus(rej["PANEL3"], rej["PANEL3"])["u"] == 0 == versus(rej["PANEL3"], rej["PANEL3"])["v"], "PANEL3 against itself 0 : 0")
    lab = y.copy(); np.random.default_rng(20261224).shuffle(lab)
    gate("G5", abs(ba(vote[ans], lab[ans]) - 50) <= 1.7, f"permuted labels {ba(vote[ans], lab[ans]):.1f}%")

    allarms = {"Haiku": vote, **rej}
    say("\nRESULT, natural mix, %d changes" % ans.sum())
    for a, r in allarms.items():
        d, f = counts(r[ans], y[ans]); res.setdefault("arms", {})[a] = {"ba": ba(r[ans], y[ans]), "caught": d, "false_alarms": f, "clean": int((~y & ans).sum())}
        say(f"  {a:<10} BA {ba(r[ans], y[ans]):.2f}%  caught {d}/{(y & ans).sum()}  false alarms {f}/{(~y & ans).sum()}")
    T = [versus(vote, rej[a]) for a in ARMS]
    for a, t, q in zip(ARMS, T, SS.holm([t["p"] for t in T])):
        t["p_holm"] = q; res.setdefault("pairs", {})[a] = t
        word = "no difference shown" if q >= 0.05 else "Haiku better" if t["u"] > t["v"] else "Haiku worse"
        say(f"  Haiku against {a}: {t['gain']:+.2f} pt, right alone {t['u']} vs {t['v']}, p {t['p']:.3g}, Holm p {q:.3g}: {word}")
    say("DESCRIPTIVE")
    for name, S in [("three large sets", np.isin(pj, BIG)), ("three small sets", np.isin(pj, DEV))] + [(p, pj == p) for p in BIG + DEV]:
        S = S & ans; res.setdefault("parts", {})[name] = {a: [ba(r[S], y[S]), *counts(r[S], y[S])] for a, r in allarms.items()}
        t = {a: versus(vote, rej[a], S) for a in ARMS}
        say(f"  {name}: " + ", ".join(f"{a} {ba(r[S], y[S]):.2f}" for a, r in allarms.items()) + "; Haiku against "
            + ", ".join(f"{a} {v['u']}:{v['v']} (p {v['p']:.2g})" for a, v in t.items()))
    for lo, hi in BINS:
        S = (add >= lo) & (add <= hi) & ans
        res.setdefault("bins", []).append({"lo": lo, "hi": hi, "d": int((y & S).sum()), "c": int((~y & S).sum()), **{a: counts(r[S], y[S]) for a, r in allarms.items()}})
        say(f"  {lo}-{hi if hi < 10 ** 9 else ''} added lines ({(y & S).sum()} defective, {(~y & S).sum()} clean), caught / false alarms: "
            + "; ".join("%s %d/%d" % (a, *counts(r[S], y[S])) for a, r in allarms.items()))
    if not rehearse:
        base = json.loads((HERE / "probes.json").read_text(encoding="utf-8"))["baseline"]["total_input"]
        cost = lambda r, b: (r["total_input"] - b) * PRICE_IN + ((r["usage"] or {}).get("output_tokens") or 0) * PRICE_OUT  # noqa: E731
        c, d = [cost(new[i], base) for i in clean if i in new], [cost(old[x["id"]], 606) for x in rows if x["defective"]]
        res["price"] = {"clean": float(np.mean(c)), "defects": float(np.mean(d)), "all": float(np.mean(c + d))}
        say("  Haiku's list price per change: clean $%.6f, defects $%.6f, all $%.6f" % tuple(res["price"].values()))
        (HERE / "score.log").write_text("\n".join(out) + "\n", encoding="utf-8")
        (HERE / "score.json").write_text(json.dumps(res, indent=1), encoding="utf-8")


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--rehearse"]):
        raise SystemExit(__doc__)
    main(bool(sys.argv[1:]))
