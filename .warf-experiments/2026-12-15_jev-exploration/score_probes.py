"""Score part 2 of README.md: control 2 (reproduction R), control 3 (the scorer's positive controls), probe I
(per-hunk review) and probe J (other-file code inside the diff) against their go rules. Stored answers only.

V0 = BOUNDARY's stored answer (as ../jev-forms/score_probe.py loads it); lambda = PANEL3's out-of-fold evidence,
repetition 0 (headroom.panel3_pred); d', the within-class correlation and the gain formula are score_probe.py's.

    python score_probes.py      # writes score_probes.log and score_probes.json
"""
import json
import math
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP / "jev-forms"))
import score_probe as SP  # noqa: E402  (headroom as SP.H; dprime, wcorr, gain)
import variants as V  # noqa: E402
from warf.calibration import approve_logodds  # noqa: E402

H = SP.H
NAME = SP.NAME
out = []


def say(s=""):
    out.append(s); print(s, flush=True)


def r_of(p):
    return approve_logodds(min(0.99, max(0.01, p)))


def p_of(r):
    return 1 / (1 + math.exp(r))


def auc(D, s, ids):
    P = [i for i in ids if D["Y"][i] == -1]; N = [i for i in ids if D["Y"][i] == 1]
    return H.auc({i: -s[i] for i in ids}, P, N)


def predicted_i(D, view, ids, lam, d1, share):
    """(predicted project gain, gain on the multi-hunk changes, d2, rho with lambda) for an I view."""
    d2, rho = SP.dprime(D, view, ids), SP.wcorr(D, view, lam, ids)
    g = SP.gain(d1, d2, rho)
    return share * g, g, d2, rho


def main():
    rows = {json.loads(l)["id"]: json.loads(l) for l in (HERE / "inputs.jsonl").open(encoding="utf-8")}
    ans = {}
    for l in (HERE / "answers.jsonl").open(encoding="utf-8"):
        a = json.loads(l)
        ans[(a["id"], a["view"], a["hunk"])] = r_of(a["p_reject"])
    res, repro, gi, gj = {}, [], {"MAX": [], "MEAN": []}, []
    ctrl = {"I_identity": [], "I_planted": [], "J_identity": [], "J_planted": []}
    for proj in ("rdb", "ddb", "pp"):
        D = H.PROJ[NAME[proj]]
        ids = [i for i, r in rows.items() if r["project"] == proj]
        y = {i: D["Y"][i] for i in D["ids"]}
        v0 = {i: D["R"]["BOUNDARY"][i] for i in D["ids"]}
        margin, _ = H.panel3_pred(D)
        lam = {i: margin[i] + D["tau"][i] for i in D["ids"]}
        say(f"\n=== {NAME[proj]}")
        # ---------------------------------------------------------------- control 2, reproduction
        miss = [i for i in ids if (i, "R", None) not in ans]
        if miss:
            raise SystemExit(f"{proj} R: {len(miss)} answers missing")
        rr = {i: ans[(i, "R", None)] for i in ids}
        rho_r, a_r, a_0 = SP.wcorr(D, rr, v0, ids), auc(D, rr, ids), auc(D, v0, ids)
        say(f"  control 2, reproduction R: within-class corr. with V0 {rho_r:.3f}; AUC R {a_r:.3f} vs V0 {a_0:.3f} "
            f"({a_r - a_0:+.3f})")
        repro.append((rho_r, a_r - a_0))
        # ---------------------------------------------------------------- I, per-hunk review
        # amended rule (README, 15:31, before any call): d1, d2 and rho on the sample's multi-hunk changes; the view's
        # formula gain minus that of R (a second BOUNDARY reading of the whole change), times the share
        multi_all = [i for i in D["ids"] if len(H_hunks(D, i)) >= 2]
        share = len(multi_all) / len(D["ids"])
        d1_all = SP.dprime(D, lam, multi_all)
        multi = [i for i in ids if rows[i].get("HUNKS")]
        left_out = [i for i in multi if any((i, "HUNK", k) not in ans for k in range(len(rows[i]["HUNKS"])))]
        multi = [i for i in multi if i not in left_out]
        d1 = SP.dprime(D, lam, multi)
        hr = {i: [ans[(i, "HUNK", k)] for k in range(len(rows[i]["HUNKS"]))] for i in multi}
        agg = {"MAX": {i: min(v) for i, v in hr.items()}, "MEAN": {i: statistics.fmean(v) for i, v in hr.items()}}
        nP = sum(1 for i in multi if y[i] == -1)
        _, g_r, d_r, rho_rl = predicted_i(D, {i: rr[i] for i in multi}, multi, lam, d1, share)
        say(f"  I: multi-hunk changes {len(multi_all)} of {len(D['ids'])} (share s = {share:.3f}); in the sample "
            f"{len(multi)} ({nP} defective, {len(multi) - nP} clean; left out for a missing answer {len(left_out)}); "
            f"PANEL3's d' there d1 = {d1:.3f} (on all multi-hunk changes {d1_all:.3f})")
        say(f"     AUC on the sample's multi-hunk changes: V0 {auc(D, v0, multi):.3f}; R {auc(D, rr, multi):.3f}; "
            f"MAX {auc(D, agg['MAX'], multi):.3f}; MEAN {auc(D, agg['MEAN'], multi):.3f}")
        say(f"     R (whole change asked again): d' {d_r:.3f}; within-class corr. with lambda {rho_rl:.2f}; formula gain "
            f"g(R) {g_r:+.1f}")
        res[proj] = {"R": {"rho_v0": rho_r, "auc_r": a_r, "auc_v0": a_0}, "I": {
            "share": share, "d1": d1, "d1_all": d1_all, "n_multi": len(multi), "left_out": len(left_out),
            "auc_v0": auc(D, v0, multi), "auc_r": auc(D, rr, multi), "g_r": g_r, "d_r": d_r, "rho_r_lambda": rho_rl}}
        for k in ("MAX", "MEAN"):
            _, g, d2, rho = predicted_i(D, agg[k], multi, lam, d1, share)
            pre = predicted_i(D, agg[k], multi, lam, d1_all, share)[0]
            pg = share * (g - g_r)
            say(f"     {k}: d' {d2:.3f}; within-class corr. with lambda {rho:.2f}, with V0 "
                f"{SP.wcorr(D, agg[k], v0, multi):.2f}, with R {SP.wcorr(D, agg[k], rr, multi):.2f}; g {g:+.1f}; "
                f"rule s (g - g(R)) = {pg:+.2f} points (as first written: {pre:+.2f})")
            gi[k].append(pg)
            res[proj]["I"][k] = {"auc": auc(D, agg[k], multi), "d2": d2, "rho_lambda": rho,
                                 "rho_v0": SP.wcorr(D, agg[k], v0, multi), "rho_r": SP.wcorr(D, agg[k], rr, multi),
                                 "g": g, "rule": pg, "as_first_written": pre}
        g_copy = predicted_i(D, {i: v0[i] for i in multi}, multi, lam, d1, share)[1]
        g_plant = predicted_i(D, {i: v0[i] + 0.5 * y[i] for i in multi}, multi, lam, d1, share)[1]
        ctrl["I_identity"].append(share * (g_copy - g_r)); ctrl["I_planted"].append(share * (g_plant - g_r))
        say(f"     control 3: a copy of V0 gives g {g_copy:+.1f}, rule {share * (g_copy - g_r):+.2f}; V0 + 0.5 y gives "
            f"g {g_plant:+.1f}, rule {share * (g_plant - g_r):+.2f}")
        # ---------------------------------------------------------------- J, other-file code inside the diff
        have = [i for i in ids if rows[i].get("J")]
        miss = [i for i in have if (i, "J", None) not in ans]
        have = [i for i in have if i not in miss]
        j = {i: ans[(i, "J", None)] if i in have else v0[i] for i in ids}
        a_j = auc(D, j, ids)
        rho_j = SP.wcorr(D, j, v0, have)
        nof = [i for i in ids if y[i] == -1 and rows[i]["visible"] == "needs_other_file"]
        nof_have = [i for i in nof if i in have]
        clean = [i for i in ids if y[i] == 1]
        a_nof_j, a_nof_0 = auc(D, j, nof + clean), auc(D, v0, nof + clean)
        mp_j = statistics.fmean(p_of(j[i]) for i in nof_have) if nof_have else float("nan")
        mp_0 = statistics.fmean(p_of(v0[i]) for i in nof_have) if nof_have else float("nan")
        say(f"  J: {len(have)} of {len(ids)} changes have other-file code (kept V0: {len(ids) - len(have)}, of them "
            f"missing an answer {len(miss)}); AUC V0 {a_0:.3f} -> J {a_j:.3f} ({a_j - a_0:+.3f}); within-class corr. "
            f"with V0 on those {rho_j:.3f}")
        say(f"     needs_other_file defects: {len(nof)} ({len(nof_have)} with J): mean p(REJECT) V0 {mp_0:.3f} -> J "
            f"{mp_j:.3f}; AUC against the clean changes V0 {a_nof_0:.3f} -> J {a_nof_j:.3f}")
        gj.append(a_j - a_0)
        ident_j = auc(D, {i: v0[i] for i in ids}, ids) - a_0
        plant_j = auc(D, {i: v0[i] + 0.5 * y[i] if i in have else v0[i] for i in ids}, ids) - a_0
        ctrl["J_identity"].append(ident_j); ctrl["J_planted"].append(plant_j)
        say(f"     control 3: J := V0 gives {ident_j:+.3f}; V0 + 0.5 y on the changes with J gives {plant_j:+.3f}")
        res[proj]["J"] = {"n_with": len(have), "missing": len(miss), "auc_v0": a_0, "auc_j": a_j, "rho_v0": rho_j,
                          "nof": len(nof), "nof_with": len(nof_have), "nof_p_v0": mp_0, "nof_p_j": mp_j,
                          "nof_auc_v0": a_nof_0, "nof_auc_j": a_nof_j}
    # ---------------------------------------------------------------- rules
    rho_m, dauc_m = statistics.fmean(x for x, _ in repro), statistics.fmean(x for _, x in repro)
    comparable = rho_m >= 0.90 and abs(dauc_m) <= 0.02
    say(f"\nControl 2 (reproduction): mean within-class corr. {rho_m:.3f} (needs >= 0.90), mean AUC difference "
        f"{dauc_m:+.3f} (needs within 0.02) -> {'PASS' if comparable else 'FAIL: not comparable with the stored answers'}")
    c3 = (statistics.fmean(ctrl["I_planted"]) >= 1.5 and statistics.fmean(ctrl["I_identity"]) < 1.5
          and statistics.fmean(ctrl["J_planted"]) >= 0.02 and all(abs(x) < 1e-12 for x in ctrl["J_identity"]))
    say(f"Control 3 (scorer): I planted {statistics.fmean(ctrl['I_planted']):+.2f} (needs >= +1.5), I copy of V0 "
        f"{statistics.fmean(ctrl['I_identity']):+.2f} (must stay below +1.5); J planted "
        f"{statistics.fmean(ctrl['J_planted']):+.3f} (needs >= +0.02), J identity {statistics.fmean(ctrl['J_identity']):+.3f} "
        f"(needs 0) -> {'PASS' if c3 else 'FAIL'}")
    go_i = {k: statistics.fmean(v) for k, v in gi.items()}
    best = max(go_i, key=go_i.get)
    goI = comparable and c3 and go_i[best] >= 1.5
    goJ = comparable and c3 and statistics.fmean(gj) >= 0.02
    say(f"Go rule I (amended): s (g(view) - g(R)), mean over the projects: MAX {go_i['MAX']:+.2f}, MEAN "
        f"{go_i['MEAN']:+.2f} (needs >= +1.5 for one of them) -> {'GO (' + best + ')' if goI else 'NO GO'}")
    say(f"Go rule J: AUC gain, mean over the projects {statistics.fmean(gj):+.3f} (needs >= +0.02) -> "
        f"{'GO' if goJ else 'NO GO'}")
    res["rules"] = {"reproduction": {"rho": rho_m, "dauc": dauc_m, "pass": comparable}, "scorer_controls": c3,
                    "controls": ctrl, "I": {**go_i, "go": goI}, "J": {"mean_gain": statistics.fmean(gj), "go": goJ}}
    (HERE / "score_probes.log").write_text("\n".join(out) + "\n", encoding="utf-8")
    (HERE / "score_probes.json").write_text(json.dumps(res, indent=1), encoding="utf-8")


def H_hunks(D, i):
    return V.parse(V.split_input(D["items"][i]["code"])[0])[1]


if __name__ == "__main__":
    main()
