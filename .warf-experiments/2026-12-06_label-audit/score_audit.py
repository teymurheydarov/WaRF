"""Label audit: check the verdict files, then control 5, the primary, the estimate and the secondaries (README.md).
No Jev call. Reads sample.jsonl, verdicts/, the stored items (for the judges' visibility) and nothing else.

    python score_audit.py --check      # does every verdict file answer its batch exactly once? (no scoring)
    python score_audit.py              # the analysis, only if every file passes; writes score_audit.log and .json"""
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import select_audit as SA  # noqa: E402  (groups as the sample was drawn; its main is guarded)

NAMES, CLASSES, KIND = SA.NAMES, SA.CLASSES, SA.KIND
GROUP_N = {"defective": {"ERR": 533, "REF": 1815}, "clean": {"ERR": 507, "REF": 1699}}   # README "Groups"
PANEL3_WRONG = {"defective": 826, "clean": 850}
N_CLASS = 3000
EXPECTED = {"defective": "no", "clean": "yes"}        # known-answer items' expected `introduced` (control 5)
out = []


def say(s=""):
    out.append(s); print(s, flush=True)


def sample():
    return [json.loads(l) for l in (HERE / "sample.jsonl").open(encoding="utf-8") if l.strip()]


def check_file(J, batch, bases, kind):
    path = HERE / "verdicts" / f"{J}_{batch}.jsonl"
    if not path.exists():
        return False, f"{J}_{batch}: no file", {}
    got, bad = {}, []
    for k, l in enumerate(path.open(encoding="utf-8")):
        if not l.strip():
            continue
        try:
            r = json.loads(l)
        except json.JSONDecodeError:
            bad.append(f"line {k + 1} not JSON"); continue
        ok = (r.get("judge") == J and r.get("introduced") in ("yes", "no", "unsure")
              and r.get("visible") in ("diff", "needs_other_file", "not_visible"))
        if kind == "change":
            ok &= r.get("evidence") in ("later_fix", "code", "none") and (r.get("fix") is None or isinstance(r["fix"], str))
        if not ok:
            bad.append(f"line {k + 1} fields")
        if r.get("base") in got:
            bad.append(f"{r.get('base')} twice")
        got[r.get("base")] = r
    missing, extra = set(bases) - set(got), set(got) - set(bases)
    ok = not bad and not missing and not extra
    msg = (f"{J}_{batch}: {'OK' if ok else 'NOT OK'} ({len(got)} lines for {len(bases)} items; missing {len(missing)}, "
           f"extra {len(extra)}, bad {bad[:3]})")
    return ok, msg, got


def load_all(rows):
    ok_all, V = True, {}
    for J in "AB":
        for name in NAMES:
            for cls in CLASSES:
                batch = f"{name}_{KIND[cls]}"
                bases = [r["base"] for r in rows if r["batch"] == batch]
                ok, msg, got = check_file(J, batch, bases, KIND[cls])
                ok_all &= ok
                say(msg)
                for b, r in got.items():
                    V[(J, batch, b)] = r
    return ok_all, V


def status(cls, introduced):
    """The stored label, per one auditor's `introduced`: wrong, right or unsure."""
    if introduced == "unsure":
        return "unsure"
    return "wrong" if introduced == EXPECTED[cls] else "right"


def fisher(a, n1, b, n2):
    """Two-sided Fisher exact p for a of n1 against b of n2 (tables no more likely than the observed one)."""
    k, n = a + b, n1 + n2
    pr = lambda x: math.comb(n1, x) * math.comb(n2, k - x) / math.comb(n, k)  # noqa: E731
    p0 = pr(a)
    return min(1.0, sum(pr(x) for x in range(max(0, k - n2), min(k, n1) + 1) if pr(x) <= p0 * (1 + 1e-7)))


def wilson(k, n, z=1.959964):
    if n == 0:
        return (0.0, 1.0)
    p = k / n
    c = (p + z * z / (2 * n)) / (1 + z * z / n)
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return (max(0.0, c - h), min(1.0, c + h))


def kappa(pairs, cats=("wrong", "right", "unsure")):
    n = len(pairs)
    po = sum(1 for a, b in pairs if a == b) / n
    pe = sum((sum(1 for a, _ in pairs if a == c) / n) * (sum(1 for _, b in pairs if b == c) / n) for c in cats)
    return po, (po - pe) / (1 - pe) if pe < 1 else float("nan")


def ba_flipped(x, y):
    """Pooled balanced accuracy of PANEL3 when x[cls] ERR and y[cls] REF labels of the class are flipped
    (README "The estimate"); the groups not audited stay as they are."""
    tp = N_CLASS - PANEL3_WRONG["defective"] + x["clean"] - y["defective"]
    fn = PANEL3_WRONG["defective"] - x["defective"] + y["clean"]
    tn = N_CLASS - PANEL3_WRONG["clean"] + x["defective"] - y["clean"]
    fp = PANEL3_WRONG["clean"] - x["clean"] + y["defective"]
    return (tp / (tp + fn) + tn / (tn + fp)) / 2


def analysis(rows, V):
    res = {}
    for r in rows:
        r["A"] = V[("A", r["batch"], r["base"])]; r["B"] = V[("B", r["batch"], r["base"])]
        r["sA"], r["sB"] = status(r["class"], r["A"]["introduced"]), status(r["class"], r["B"]["introduced"])
        r["comb"] = ("WRONG" if r["sA"] == r["sB"] == "wrong" else "RIGHT" if r["sA"] == r["sB"] == "right"
                     else "DISPUTED")

    say("\n== Control 5: known-answer items (expected `introduced`: no for judge A's no candidates, yes for the "
        "history defects)")
    usable = {}
    for cls in CLASSES:
        kn = [r for r in rows if r["class"] == cls and r["group"] == "KNOWN"]
        both = sum(1 for r in kn if r["A"]["introduced"] == r["B"]["introduced"] == EXPECTED[cls])
        each = {J: sum(1 for r in kn if r[J]["introduced"] == EXPECTED[cls]) for J in "AB"}
        usable[cls] = both >= 6
        say(f"  {cls}: both auditors as expected on {both} of {len(kn)} (A {each['A']}, B {each['B']}) -> "
            + ("the audit can detect" if usable[cls] else "UNINFORMATIVE for this class"))
    res["control5"] = {"usable": usable}

    smp = [r for r in rows if r["group"] in ("ERR", "REF")]
    cnt = lambda cls, grp, key="comb", val="WRONG": sum(  # noqa: E731
        1 for r in smp if (cls is None or r["class"] == cls) and r["group"] == grp and r[key] == val)
    a, b = cnt(None, "ERR"), cnt(None, "REF")
    n1 = sum(1 for r in smp if r["group"] == "ERR"); n2 = sum(1 for r in smp if r["group"] == "REF")
    p = fisher(a, n1, b, n2)
    verdict = ("WRONG LABELS CONCENTRATE IN THE COMMON ERRORS" if a > b and p < 0.05 else
               "not shown" if a > b else "no case")
    say(f"\n== PRIMARY: WRONG (both auditors) in ERR {a} of {n1}, in REF {b} of {n2}; Fisher two-sided p = {p:.4f}"
        f"  -> {verdict}")
    res["primary"] = {"err": a, "n_err": n1, "ref": b, "n_ref": n2, "p": p, "verdict": verdict}

    say("\n== The estimate (descriptive)")
    share, x, y = {}, {}, {}
    for cls in CLASSES:
        for grp in ("ERR", "REF"):
            n = sum(1 for r in smp if r["class"] == cls and r["group"] == grp)
            k = cnt(cls, grp)
            d = cnt(cls, grp, val="DISPUTED")
            lo, hi = wilson(k, n)
            share[(cls, grp)] = k / n
            say(f"  {cls} {grp}: WRONG {k} of {n} ({100 * k / n:.0f}%, 95% {100 * lo:.0f}-{100 * hi:.0f}%), "
                f"DISPUTED {d}, RIGHT {cnt(cls, grp, val='RIGHT')}")
            res.setdefault("shares", {})[f"{cls} {grp}"] = {"wrong": k, "n": n, "disputed": d, "ci": [lo, hi]}
        x[cls] = GROUP_N[cls]["ERR"] * share[(cls, "ERR")]
        y[cls] = GROUP_N[cls]["REF"] * share[(cls, "REF")]
    zero = {c: 0.0 for c in CLASSES}
    xc = {c: GROUP_N[c]["ERR"] * max(0.0, share[(c, "ERR")] - share[(c, "REF")]) for c in CLASSES}
    b0, ba_a, ba_b, ba_c = ba_flipped(zero, zero), ba_flipped(x, zero), ba_flipped(x, y), ba_flipped(xc, zero)
    say(f"  PANEL3 pooled balanced accuracy: stored labels {100 * b0:.1f}%; (a) ERR's WRONG share flipped in ERR "
        f"{100 * ba_a:.1f}%; (b) and REF's in REF {100 * ba_b:.1f}%; (c) ERR's excess over REF flipped in ERR "
        f"{100 * ba_c:.1f}% (labels flipped: ERR " + ", ".join(f"{c} {x[c]:.0f}" for c in CLASSES) + "; REF "
        + ", ".join(f"{c} {y[c]:.0f}" for c in CLASSES) + "; excess " + ", ".join(f"{c} {xc[c]:.0f}" for c in CLASSES)
        + ")")
    res["estimate"] = {"stored": b0, "a_err_only": ba_a, "b_err_and_ref": ba_b, "c_excess": ba_c}

    say("\n== Secondary")
    for cls in CLASSES:
        a2, b2 = cnt(cls, "ERR"), cnt(cls, "REF")
        say(f"  {cls}: WRONG ERR {a2} of 50 vs REF {b2} of 50, Fisher p = {fisher(a2, 50, b2, 50):.4f}"
            + ("" if usable[cls] else "  (class uninformative by control 5)"))
        res.setdefault("per_class", {})[cls] = {"err": a2, "ref": b2, "p": fisher(a2, 50, b2, 50)}
    for label, key in (("lenient (at least one auditor wrong)", None), ("auditor A alone", "sA"),
                       ("auditor B alone", "sB")):
        parts = []
        for cls in CLASSES + (None,):
            sel = [r for r in smp if cls is None or r["class"] == cls]
            hit = (lambda r: "wrong" in (r["sA"], r["sB"])) if key is None else (lambda r, k=key: r[k] == "wrong")
            e = sum(1 for r in sel if r["group"] == "ERR" and hit(r)); f = sum(1 for r in sel if r["group"] == "REF" and hit(r))
            ne = sum(1 for r in sel if r["group"] == "ERR"); nf = sum(1 for r in sel if r["group"] == "REF")
            parts.append(f"{cls or 'pooled'} {e}/{ne} vs {f}/{nf} (p {fisher(e, ne, f, nf):.4f})")
        say(f"  {label}: " + "; ".join(parts))
    for cls in CLASSES:
        po, kap = kappa([(r["sA"], r["sB"]) for r in smp if r["class"] == cls])
        say(f"  agreement of A and B, {cls} (100 sampled items): raw {100 * po:.0f}%, Cohen's kappa {kap:.2f}")
        res.setdefault("agreement", {})[cls] = {"raw": po, "kappa": kap}

    vis_stored = {}
    for name in NAMES:
        D, p3, seat = SA.decisions(name)
        g = SA.groups(D, p3, seat)["defective"]
        for grp in ("ERR", "REF"):
            for i in g[grp]:
                v = D["items"][i]["visible"]
                vis_stored.setdefault(grp, {}).setdefault(v, 0)
                vis_stored[grp][v] += 1
    for grp in ("ERR", "REF"):
        n = sum(vis_stored[grp].values())
        say(f"  defective {grp} (all {n}), judges' stored visibility: " + ", ".join(
            f"{k} {v} ({100 * v / n:.0f}%)" for k, v in sorted(vis_stored[grp].items())))
    res["visibility_stored"] = vis_stored
    for cls in CLASSES:
        for grp in ("ERR", "REF"):
            vv = {}
            for r in smp:
                if r["class"] == cls and r["group"] == grp:
                    for J in "AB":
                        vv[r[J]["visible"]] = vv.get(r[J]["visible"], 0) + 1
            say(f"  {cls} {grp}, auditors' visibility (A and B, 100 verdicts): "
                + ", ".join(f"{k} {v}" for k, v in sorted(vv.items())))
    wr = [r for r in smp if r["class"] == "clean" and r["comb"] == "WRONG"]
    for grp in ("ERR", "REF"):
        sel = [r for r in wr if r["group"] == grp]
        lf = sum(1 for r in sel if "later_fix" in (r["A"]["evidence"], r["B"]["evidence"]))
        both_lf = sum(1 for r in sel if r["A"]["evidence"] == r["B"]["evidence"] == "later_fix")
        say(f"  clean {grp}, WRONG items: {len(sel)}; a later fix named by both {both_lf}, by at least one {lf}, "
            f"by neither {len(sel) - lf}")
    for name in NAMES:
        parts = []
        for cls in CLASSES:
            for grp in ("ERR", "REF"):
                sel = [r for r in smp if r["name"] == name and r["class"] == cls and r["group"] == grp]
                parts.append(f"{cls} {grp} {sum(1 for r in sel if r['comb'] == 'WRONG')}/{len(sel)}")
        say(f"  {name}: WRONG " + ", ".join(parts))
    return res


def main():
    rows = sample()
    ok, V = load_all(rows)
    if sys.argv[1:] == ["--check"]:
        return 0 if ok else 1
    if not ok:
        say("Not every verdict file passes the check: nothing is scored (README.md 'Stop rules').")
        return 1
    res = analysis(rows, V)
    (HERE / "score_audit.log").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
    (HERE / "score_audit.json").write_text(json.dumps(res, indent=1), encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
