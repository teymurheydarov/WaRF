"""The probe's gates P1 to P5 and the similarity of the two versions (README.md "Probe"). Reads no label and prints no accuracy.

    py gates.py              # Python 3.9 with numpy; gates.log, gates.json
    py gates.py --selftest   # the drift gate must pass a real repetition and fail a shifted and a shuffled one"""
import json
import math
import sys
from math import comb
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
SEATS = ("BOUNDARY", "LOCATE", "CHECKLIST")
STORED = {"blender": ("2026-12-20_mos-unmatched/sessions_new.jsonl", "2026-12-20_mos-unmatched/sessions_defects.jsonl"),
          "krita": ("2026-12-22_mos-krita/sessions.jsonl",), "cataclysm": ("2026-12-22_mos-pooled/sessions.jsonl",),
          "rdb": ("2026-12-23_shipped-test/rdb/sessions.jsonl",), "ddb": ("2026-12-23_shipped-test/ddb/sessions.jsonl",),
          "pp": ("2026-12-23_shipped-test/pp/sessions.jsonl",)}
out, res = [], {}


def say(s=""):
    out.append(s); print(s, flush=True)


def lines(p):
    return [json.loads(l) for l in Path(p).open(encoding="utf-8") if l.strip()]


def votes(files):
    """{(change, seat): (p_reject, build, input tokens)}"""
    return {(s["artifact"], v["agent"]): (v["p_reject"], v["reasoning"].split("[", 1)[1].split(":")[0], v["tokens_in"])
            for f in files for s in lines(f) for v in s["votes"]}


def lo(p):
    p = np.clip(np.asarray(p, float), .01, .99)
    return np.log(p / (1 - p))


def sign(u, d):
    n, k = u + d, min(u, d)
    return min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n) if n else 1.0


def drift(a, b):
    """{seat: (correlation, mean |dp|, up, down, sign test p)} for {seat: p array} pairs, and whether P4 passes."""
    r = {s: (float(np.corrcoef(lo(a[s]), lo(b[s]))[0, 1]), float(np.abs(a[s] - b[s]).mean()), int((a[s] > b[s]).sum()),
             int((a[s] < b[s]).sum())) for s in a}
    p = {s: sign(v[2], v[3]) for s, v in r.items()}
    o, top, holm = sorted(p, key=p.get), 0.0, {}
    for i, s in enumerate(o):
        top = max(top, min(1.0, (len(o) - i) * p[s])); holm[s] = top
    ok = all(r[s][0] >= .95 and r[s][1] <= .05 and holm[s] >= .05 for s in r)
    return {s: (*r[s], holm[s]) for s in r}, ok


def selftest():
    a = votes([EXP / "big-blender/sessions.jsonl"]); b = votes([EXP / "2026-12-20_mos-unmatched/sessions_defects.jsonl"])
    ids = sorted({i for i, _ in b if (i, "LOCATE") in a}); rng, good, shift, shuf = np.random.default_rng(1), 0, 0, 0
    for _ in range(300):
        k = rng.choice(ids, 60, replace=False)
        A = {s: np.array([a[i, s][0] for i in k]) for s in SEATS}; B = {s: np.array([b[i, s][0] for i in k]) for s in SEATS}
        good += drift(B, A)[1]
        shift += drift({**B, "LOCATE": np.clip(B["LOCATE"] + .03, 0, 1)}, A)[1]
        shuf += drift({s: rng.permutation(v) for s, v in B.items()}, A)[1]
    say(f"drift gate on 300 draws of 60 changes: passes a real repetition {good}, one seat shifted by 0.03 {shift}, shuffled {shuf}")


def power(d, g, n=8400):
    """Exact McNemar at 5%: discordant share d, true gain g (both as shares)."""
    m = round(n * d); q = .5 + g / (2 * d); k = 0
    lp = [math.lgamma(m + 1) - math.lgamma(i + 1) - math.lgamma(m - i + 1) for i in range(m + 1)]
    c = 0.0
    while 2 * (c + math.exp(lp[k] - m * math.log(2))) <= .05:
        c += math.exp(lp[k] - m * math.log(2)); k += 1
    pr = lambda i: math.exp(lp[i] + i * math.log(q) + (m - i) * math.log(1 - q))  # noqa: E731
    return sum(pr(i) for i in range(m + 1) if i < k or i > m - k)


def main():
    new, again = votes([HERE / "new.jsonl"]), votes([HERE / "old_again.jsonl"])
    pj = {s["artifact"]: s["project"] for s in lines(HERE / "new.jsonl")}
    old = votes([EXP / f for v in STORED.values() for f in v])
    n_new, n_old = len(new) // 3, len(again) // 3
    ok = {}

    def gate(g, passed, text):
        ok[g] = bool(passed); say(f"{g}: {text}: {'PASS' if passed else 'FAIL'}")
    gate("P1", n_new >= 594 and n_old >= 59, f"{n_new} of 600 new and {n_old} of 60 old reviews complete")
    bn = {s: sorted({v[1] for (i, t), v in new.items() if t == s}) for s in SEATS}
    ba, bo = ({s: sorted({v[1] for (i, t), v in D.items() if t == s}) for s in SEATS} for D in (again, old))
    gate("P2", len({b for v in bn.values() for b in v}) == 1 and "jev-1.16" in bn["LOCATE"][0] and ba == bo, f"builds new {bn}, old again {ba}, stored {bo}")
    same = sum(again[k][2] == old[k][2] for k in again)
    use = [json.loads(l) for l in (HERE / "usage.jsonl").open(encoding="utf-8")]
    cost = sum(u["usage"].get("jev-1.16", {}).get("billed", 0) for u in use); tok = sum(v[2] for v in new.values())
    say(f"input tokens per change on 1.16 {tok / n_new:.0f}, on the old versions for the same changes "
        f"{sum(old[k][2] for k in new) / n_new:.0f}; billed for 1.16 ${cost:.4f} = ${1e6 * cost / tok:.4f} per million; all of the probe "
        f"${sum(u['spent'] for u in use):.4f}")
    per = {p: np.mean([sum(new[i, s][2] for s in SEATS) for i in pj if pj[i] == p]) for p in STORED}
    full = sum(per[p] * (2000 if p in ("blender", "krita", "cataclysm") else 800) for p in per) * cost / tok
    rest = full - cost
    gate("P3", same == len(again) and full <= 2.60, f"stored token counts met by {same} of {len(again)} old answers; all 8,400 "
                                                     f"changes ${full:.2f}, of which ${rest:.2f} are left to run")
    ids = sorted({i for i, _ in again})
    D, good = drift({s: np.array([again[i, s][0] for i in ids]) for s in SEATS}, {s: np.array([old[i, s][0] for i in ids]) for s in SEATS})
    for s, v in D.items():
        say(f"  old version again, {s}: correlation {v[0]:.3f}, mean |dp| {v[1]:.3f}, up {v[2]}, down {v[3]}, Holm p {v[4]:.2g}")
    gate("P4", good, "no drift of the old versions")
    ids = sorted(pj)
    N, O = ({s: np.array([X[i, s][0] for i in ids]) for s in SEATS} for X in (new, old))
    rho = {s: float(np.corrcoef(lo(N[s]), lo(O[s]))[0, 1]) for s in SEATS}
    val = {s: len(set(N[s])) for s in SEATS}
    gate("P5", all(rho[s] >= .5 and val[s] >= 10 for s in SEATS), f"different values {val}, correlation with the old version "
                                                                 f"{ {s: round(r, 3) for s, r in rho.items()} }")
    say("\nWithout labels: 1.16 against the old versions on the same changes")
    for s in SEATS:
        say(f"  {s}: mean p(REJECT) {N[s].mean():.3f} against {O[s].mean():.3f}; spread of the log-odds {lo(N[s]).std():.2f} against "
            f"{lo(O[s]).std():.2f}; mean |dp| {np.abs(N[s] - O[s]).mean():.3f}; other own verdict on {np.mean((N[s] > .5) != (O[s] > .5)):.1%}")
    P = np.array([pj[i] for i in ids]); z = lambda X: sum((lo(X[s]) - lo(X[s]).mean()) / lo(X[s]).std() for s in SEATS)  # noqa: E731
    a, b = z(N), z(O); dis = []
    for p in STORED:
        m = P == p; dis += list((a[m] > np.median(a[m])) != (b[m] > np.median(b[m])))
    d = float(np.mean(dis))
    say(f"  the panels, each rejecting half of a project's changes, disagree on {d:.1%} of them; correlation of the panel sums {np.corrcoef(a, b)[0, 1]:.3f}")
    pw = {g: power(d, g / 100) for g in (.5, 1., 1.5, 2.)}
    say("  power of the full run at that share: " + ", ".join(f"{g:g} points {100 * v:.0f}%" for g, v in pw.items()))
    say(f"  95% interval of the gain: about +-{196 * math.sqrt(d / 8400):.2f} points")
    say("\nPROBE " + ("PASS" if all(ok.values()) else "FAIL: " + ", ".join(g for g, v in ok.items() if not v)))
    (HERE / "gates.json").write_text(json.dumps({"gates": ok, "rho": rho, "drift": D, "full_usd": full, "left_usd": rest, "disagree": d, "power": pw}, indent=1), encoding="utf-8")
    (HERE / "gates.log").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    selftest() if sys.argv[1:] == ["--selftest"] else main()
