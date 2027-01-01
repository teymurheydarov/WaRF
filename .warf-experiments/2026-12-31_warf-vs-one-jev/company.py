"""Plan of the probe "read in company" (README.md): four changes of one project in one call. Nothing here calls the model.

    python company.py dry      # builds the requests of the probe, counts them and estimates the price -> company_dry.json   (Python 3.14)
    py company.py power        # how often the rule passes for a reader of known worth, by the size of the probe -> company_power.log   (3.9, numpy)

A target is read in three groups. Its companions are clean changes of the same project, drawn from the twelve closest in size; that rule looks
at the target's size only, never at its label. The place in the group changes from group to group."""
import json
import math
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
SHARE = {"blender": 48, "krita": 48, "cataclysm": 44, "rdb": 20, "ddb": 20, "pp": 20}       # defects per project, and as many clean changes
GROUPS, NEAR, SEED, PRICE = 3, 12, 20261231, 2.1e-8
LETTERS = "ABCD"
COMPARE = ("Four separate changes are marked [A], [B], [C] and [D]. Most changes are correct. Which of them is most likely to introduce a defect: a wrong result, a crash, a leak, "
           "a build failure or a broken test? Judge the code, not the length of a change.")
WHERE = "Which of the four changes edits the file {}?"


def groups(items, n):
    """[(target, group number, the four changes in order)] of n defects and n clean targets."""
    size = lambda x: sum(l[:1] in "+-" and l[:3] not in ("+++", "---") for l in x["code"].split("\n\n" + "─" * 60 + "\n")[0].splitlines())  # noqa: E731
    clean = [x for x in items if x["kind"] == "clean"]; S = {x["id"]: math.log1p(size(x)) for x in items}; out = []
    for kind in ("defective", "clean"):
        for t in random.Random(f"{SEED}{kind}{items[0]['id']}").sample([x for x in items if x["kind"] == kind], n):
            rnd = random.Random(f"{SEED}{t['id']}"); near = sorted((x for x in clean if x["id"] != t["id"]), key=lambda x: (abs(S[x["id"]] - S[t["id"]]), rnd.random()))[:NEAR]; rnd.shuffle(near); places = rnd.sample(range(4), GROUPS)
            for g in range(GROUPS):
                four = near[3 * g:3 * g + 3]; four.insert(places[g], t); out.append((t, g, four))
    return out


def request(four, target, context, persona, verdict):
    """One call: the verdict on the target, the comparison, and a question with a known answer (does Jev follow the letters?)."""
    k = LETTERS[[x["id"] for x in four].index(target["id"])]; other = four[(LETTERS.index(k) + 1) % 4]
    state = f"Project context:\n{context}\n\nFour separate changes of this project. They do not belong together.\n\n" + "\n\n".join(f"[{l}] Change {l} (domain {x['domain']}):\n```\n{x['code']}\n```" for l, x in zip(LETTERS, four))
    letters = {l: f"the change marked [{l}], file {x['file']}" for l, x in zip(LETTERS, four)}
    return {"state": state, "questions": {"alone": {"type": "choice", "instructions": f"Judge only the change marked [{k}]; the others are separate changes. {persona}", "criteria": verdict},
                                          "compare": {"type": "choice", "instructions": COMPARE, "criteria": letters},
                                          "letters": {"type": "choice", "instructions": WHERE.format(other["file"]), "criteria": {l: f"the change marked [{l}]" for l in LETTERS}}}}


def dry():
    sys.path.insert(0, str(HERE.parent / "2026-12-29_diff-alone"))
    import run_alone as A
    count, total, longest, seen, per, company = 0, 0, 0, set(), {}, {}
    chars = json.loads((A.HERE / "dry.json").read_text(encoding="utf-8")); chars = chars[[k for k in chars if k != "count"][0]]
    used = {s["artifact"]: next(v["tokens_in"] for v in s["votes"] if v["agent"] == "BOUNDARY") for f in ("new", "full") for s in A.R.lines(A.OLD / f"{f}.jsonl")}
    ratio = sum(used.values()) / sum(chars[i][0][0][1] for i in used)             # tokens per character of BOUNDARY's stored calls, with the function text
    for p, n in SHARE.items():
        items, context, panel = A.project(p); seats = {s.name: s for s in A.R.load_profiles(panel, reconcile=False)}; G = groups(items, n); size = 0
        for t, _, four in G:
            assert len({x["id"] for x in four}) == 4 and sum(x["kind"] == "defective" for x in four) == (t["kind"] == "defective")
            for x in four:
                company[x["id"]] = company.get(x["id"], 0) + (x["id"] != t["id"])
            four = [A.alone(x) or x for x in four]; q = request(four, t, context, seats["BOUNDARY"].persona, A.R.WP.DECISION_CRITERIA); c = len(json.dumps(q, ensure_ascii=False)); size += c; longest = max(longest, c)
        files = [len({x["file"] for x in four}) for _, _, four in G]; count += len(G); total += size; seen |= {t["id"] for t, _, _ in G}; per[p] = {"targets": 2 * n, "calls": len(G), "characters": size, "groups with two changes of one file": sum(f < 4 for f in files)}
    r = {"targets": len(seen), "calls": count, "characters": total, "tokens per character": ratio, "tokens": round(total * ratio), "dollars": total * ratio * PRICE, "longest call, tokens": round(longest * ratio), "different companions": sum(v > 0 for v in company.values()), "most calls with one companion": max(company.values()), "projects": per}
    (HERE / "company_dry.json").write_text(json.dumps(r, indent=1), encoding="utf-8"); print(json.dumps(r, indent=1))


def power():
    import numpy as np
    import tests as T
    from theory import G, both, rho
    d, N, rng = T.d, T.N, np.random.default_rng(SEED); panel = sum(T.evidence(c) for c in T.now); base = T.ba(panel - T.tau); d1 = 2 * G.inv_cdf(base / 100); z = np.zeros(N)
    for j in range(6):
        for k in (True, False):
            g = (T.pj == j) & (d == k); z[g] = (panel[g] - panel[g].mean()) / panel[g].std()
    strength = lambda r, i: (r[i][~d[i]].mean() - r[i][d[i]].mean()) / math.sqrt((r[i][~d[i]].var() + r[i][d[i]].var()) / 2)  # noqa: E731
    full, d2 = strength(panel, np.arange(N)), 2 * G.inv_cdf(T.ba(T.evidence(T.now[0]) - T.tau) / 100)
    def predicted(v, i):  # noqa: E306
        a = d[i]; r = min(.98, np.mean([np.corrcoef(panel[i][a == k], v[i][a == k])[0, 1] for k in (True, False)])); q = strength(v, i) / strength(panel, i) * d1
        return 100 * G.cdf(both(d1, q, r) / 2) - base if r < min(q / d1, d1 / q) else max(0., 100 * G.cdf(q / 2) - base)
    T.say(f"panel {base:.2f}%, d {d1:.3f} (from the evidence itself {full:.3f}). Planted readers as strong as BOUNDARY; for each size of the probe the middle 90% of the predicted gain")
    T.say("over 400 draws and the share of the draws in which it reaches +1.5")
    readers = [(f"correlation {r:.2f}, true gain {100 * G.cdf(both(d1, d2, r) / 2) - base:+.2f}", np.where(d, -d2 / 2, d2 / 2) + r * z + math.sqrt(1 - r * r) * rng.normal(size=N)) for r in (.85, .75, .7, .65, .6, .55, .5)]
    for times in (.5, 1, 1.5):
        n = [round(times * k) for k in SHARE.values()]; pick = [np.concatenate([rng.choice(np.where((T.pj == j) & (d == k))[0], m, replace=False) for j, m in enumerate(n) for k in (True, False)]) for _ in range(400)]
        T.say(f"\n{sum(n)} defects and {sum(n)} clean changes")
        for name, v in readers + [("LOCATE 1.14, stored", T.evidence(T.old[1])), ("BOUNDARY 1.13, stored", T.evidence(T.old[0]))]:
            q = np.array([predicted(v, i) for i in pick]); T.res[f"{sum(n)}, {name}"] = float((q >= 1.5).mean()); T.say(f"  {name:36s} {np.percentile(q, 5):+.2f} to {np.percentile(q, 95):+.2f}   {100 * (q >= 1.5).mean():.0f}%")
    (HERE / "company_power.log").write_bytes(("\n".join(T.out) + "\n").encode("utf-8"))


if __name__ == "__main__":
    {"dry": dry, "power": power}[sys.argv[1]]()
