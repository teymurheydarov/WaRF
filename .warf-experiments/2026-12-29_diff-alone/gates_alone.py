"""The gates P1 to P5 of the probe (README.md). Reads no label and prints no accuracy.

    py gates_alone.py [FOLDER]     # Python 3.9 with numpy; gates.log and gates.json next to the answers in FOLDER (default: here)
    py gates_alone.py --selftest   # stored answers as the probe must pass; a shifted seat, another build and a missing answer must fail"""
import json
import math
import shutil
import sys
import tempfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / "2026-12-25_jev-1.16"
sys.dont_write_bytecode = True
sys.path.insert(0, str(OLD))
import gates as G  # noqa: E402  (votes, lo and the drift test of 25 December; main guarded)
SEATS, BUILD, LIMIT, WIDTH, PRICE = G.SEATS, "typesafe/jev-1.16-20261216", 1.75, .70, 2.1e-8
IDS = json.loads((HERE / "probe_ids.json").read_text(encoding="utf-8"))


def main(folder, quiet=False):
    out, ok = [], {}

    def say(s=""):
        out.append(s); quiet or print(s, flush=True)

    def gate(g, passed, text):
        ok[g] = bool(passed); say(f"{g}: {text}: {'PASS' if passed else 'FAIL'}")
    stored = G.votes([OLD / "new.jsonl", OLD / "full.jsonl"])
    new = {k: v for k, v in G.votes([folder / "new.jsonl"]).items() if k[0] in set(IDS["alone"])}
    again = G.votes([folder / "again.jsonl"]); pj = {s["artifact"]: s["project"] for f in ("new", "full") for s in G.lines(OLD / f"{f}.jsonl")}
    n, m = (sum(all((i, s) in V for s in SEATS) for i in IDS[f]) for f, V in (("alone", new), ("again", again)))
    gate("P1", n >= 594 and m >= 59, f"{n} of 600 reviews with the diff alone and {m} of 60 control reviews complete")
    builds = sorted({v[1] for V in (new, again) for v in V.values()})
    gate("P2", builds == [BUILD], f"answers from {', '.join(builds)}; stored {BUILD}")
    same = sum(again[k][2] == stored[k][2] for k in again); use = [u for u in G.lines(folder / "usage.jsonl") if u["mode"] == "probe"]
    spent = sum(u["spent"] for u in use); dearer = spent / sum(u["tokens"] for u in use) / PRICE          # charged price / listed price
    share = sum(v[2] for v in new.values()) / sum(stored[k][2] for k in new)       # tokens with the diff alone / with the context, on the probe
    want = json.loads((HERE / "price.json").read_text())
    full = (want["alone"] * share / want["share of the probe"] + want["again"]) * dearer
    gate("P3", same == len(again) and full <= LIMIT, f"control reviews with the stored number of tokens {same} of {len(again)}; ${spent:.4f} spent; "
         f"charged {dearer:.2f} times the listed price; the diff alone needs {100 * share:.1f}% of the tokens (expected {100 * want['share of the probe']:.1f}%), so the whole test ${full:.2f}")
    ids = sorted({i for i, _ in again if all((i, s) in again for s in SEATS)})
    D, good = G.drift({s: np.array([again[i, s][0] for i in ids]) for s in SEATS}, {s: np.array([stored[i, s][0] for i in ids]) for s in SEATS})
    for s, v in D.items():
        say(f"  the ordinary input again, {s}: correlation {v[0]:.3f}, mean |dp| {v[1]:.3f}, up {v[2]}, down {v[3]}, Holm p {v[4]:.2g}")
    gate("P4", good, "Jev answers the ordinary input as on 25 December")
    ids = sorted({i for i, _ in new if all((i, s) in new for s in SEATS)}); P = np.array([pj[i] for i in ids])
    A, B = ({s: G.lo([X[i, s][0] for i in ids]) for s in SEATS} for X in (new, stored))
    for s in SEATS:
        say(f"  diff alone against ordinary input, {s}: correlation {np.corrcoef(A[s], B[s])[0, 1]:.3f}, mean p(REJECT) {(1 / (1 + np.exp(-A[s]))).mean():.3f} "
            f"against {(1 / (1 + np.exp(-B[s]))).mean():.3f}, other own verdict on {np.mean((A[s] > 0) != (B[s] > 0)):.1%}")
    z = lambda X: sum((X[s] - X[s].mean()) / X[s].std() for s in SEATS)  # noqa: E731
    a, b = z(A), z(B); differ = float(np.mean(np.concatenate([(a[P == p] > np.median(a[P == p])) != (b[P == p] > np.median(b[P == p])) for p in sorted(set(P))])))
    half = 196 * math.sqrt(differ * 6536 / 8400 / 8400)
    gate("P5", half <= WIDTH, f"if both panels reject half of the changes, they disagree on {differ:.1%} of them; expected interval +-{half:.2f} points")
    say("\nPROBE " + ("PASS" if all(ok.values()) else "FAIL: " + ", ".join(g for g, v in ok.items() if not v)))
    if not quiet:
        (folder / "gates.json").write_text(json.dumps({"pass": all(ok.values()), "gates": ok, "full_usd": full, "differ": differ, "half": half}, indent=1), encoding="utf-8")
        (folder / "gates.log").write_text("\n".join(out) + "\n", encoding="utf-8")
    return ok


def selftest():
    stored = {s["artifact"]: s for f in ("new", "full") for s in G.lines(OLD / f"{f}.jsonl")}; rng = np.random.default_rng(20261229)
    T = Path(tempfile.mkdtemp(prefix="gates-")); want = json.loads((HERE / "price.json").read_text())

    def put(name, change=lambda f, i, v: v, drop=0, dearer=1.):
        for form, file in (("alone", "new"), ("again", "again")):
            rows = []
            for i in IDS[form][drop if form == "alone" else 0:]:
                s = json.loads(json.dumps(stored[i]))
                for v in s["votes"]:
                    if form == "alone":
                        v["tokens_in"] = round(v["tokens_in"] * want["share of the probe"])
                    change(form, i, v)
                rows.append(json.dumps(s))
            (T / f"{file}.jsonl").write_text("\n".join(rows) + "\n", encoding="utf-8")
        (T / "usage.jsonl").write_text(json.dumps({"mode": "probe", "tokens": 1000000, "spent": dearer * 1000000 * PRICE}) + "\n")
        ok = main(T, quiet=True); print(f"{name:<52} fails: {', '.join(g for g, v in ok.items() if not v) or 'nothing'}"); return ok

    def noise(sd):
        def f(form, i, v):
            x = math.log(min(.99, max(.01, v["p_reject"])) / (1 - min(.99, max(.01, v["p_reject"])))) + (sd if form == "alone" else 0) * rng.standard_normal()
            v["p_reject"] = 1 / (1 + math.exp(-x))
        return f

    def shift(form, i, v):
        if form == "again" and v["agent"] == "LOCATE":
            v["p_reject"] = min(1., v["p_reject"] + .06)

    def build(form, i, v):
        v["reasoning"] = v["reasoning"].replace("20261216", "20261228")

    def dear(form, i, v):
        v["tokens_in"] = round(v["tokens_in"] * 1.2) if form == "alone" else v["tokens_in"]
    r = [put("the stored answers"), put("small differences of the diff alone", noise(.6)), put("large differences of the diff alone", noise(4.)),
         put("one seat shifted by 0.06 in the control", shift), put("another build", build), put("10 answers missing", drop=10), put("20% more tokens", dear), put("twice the listed price", dearer=2.)]
    shutil.rmtree(T)
    fails = [sorted(g for g, v in x.items() if not v) for x in r]
    assert fails == [[], [], ["P5"], ["P4"], ["P2"], ["P1"], ["P3"], ["P3"]], fails
    print("selftest PASS")


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        selftest()
    elif not all(main(Path(sys.argv[1]) if len(sys.argv) > 1 else HERE).values()):
        raise SystemExit(1)
