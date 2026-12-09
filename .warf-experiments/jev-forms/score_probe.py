"""Score probes C, D and E against their go rules (README.md), from stored answers only.

V0 = BOUNDARY's stored answer on the unchanged input (as ../pooled-dev/cross-project/cross.py loads it). A rewrite
that does not apply to a change keeps V0 there (README C).

    python score_probe.py      # writes score_probe.log and score_probe.json"""
import json
import math
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP / "jev-headroom"))
import headroom as H  # noqa: E402
from warf.calibration import approve_logodds  # noqa: E402

NAME = {"rdb": "RocksDB", "ddb": "DuckDB", "pp": "PPSSPP"}
D1 = {"rdb": 1.176, "ddb": 1.523, "pp": 1.162}     # PANEL3's Fisher d' (../jev-headroom/headroom.log)
out = []


def say(s=""):
    out.append(s); print(s, flush=True)


def wcorr(D, a, b, ids):
    cs = []
    for y in (-1, 1):
        g = [i for i in ids if D["Y"][i] == y]
        cs.append(statistics.correlation([a[i] for i in g], [b[i] for i in g]))
    return sum(cs) / 2


def dprime(D, r, ids):
    P = [i for i in ids if D["Y"][i] == -1]; N = [i for i in ids if D["Y"][i] == 1]
    sd = math.sqrt((statistics.pvariance([r[i] for i in P]) * len(P) + statistics.pvariance([r[i] for i in N]) * len(N))
                   / (len(ids) - 2))
    return (statistics.fmean(r[i] for i in N) - statistics.fmean(r[i] for i in P)) / sd


def gain(d1, d2, rho):
    dd = math.sqrt(max(0.0, (d1 * d1 + d2 * d2 - 2 * rho * d1 * d2) / (1 - rho * rho)))
    return 100 * (H.Phi(dd / 2) - H.Phi(d1 / 2))


def main():
    sample = [json.loads(l) for l in (HERE / "sample.jsonl").open(encoding="utf-8")]
    ans = {}
    for l in (HERE / "probe.jsonl").open(encoding="utf-8"):
        r = json.loads(l)
        ans[(r["id"], r["view"])] = approve_logodds(min(0.99, max(0.01, r["p_reject"])))
    res, gC, dropC, gD, gE = {}, [], [], [], []
    for proj in ("rdb", "ddb", "pp"):
        D = H.PROJ[NAME[proj]]
        rows = [r for r in sample if r["project"] == proj]
        ids = [r["id"] for r in rows]
        P = [i for i in ids if D["Y"][i] == -1]; N = [i for i in ids if D["Y"][i] == 1]
        v0 = {i: D["R"]["BOUNDARY"][i] for i in ids}
        views = {"V0": v0}
        for v in ("V1", "V2", "V3", "V4"):
            missing = [r["id"] for r in rows if r.get(v) and (r["id"], v) not in ans]
            if missing:
                raise SystemExit(f"{proj} {v}: {len(missing)} answers missing")
            views[v] = {r["id"]: ans[(r["id"], v)] if r.get(v) else v0[r["id"]] for r in rows}
        say(f"\n=== {NAME[proj]} ({len(P)} defective, {len(N)} clean)")
        aucs = {v: H.auc({i: -s[i] for i in ids}, P, N) for v, s in views.items()}
        say("  C, AUC: " + "; ".join(f"{v} {a:.3f}" for v, a in aucs.items()))
        names = list(views)
        pairs = [(a, b) for k, a in enumerate(names) for b in names[k + 1:]]
        rhos = {f"{a}-{b}": wcorr(D, views[a], views[b], ids) for a, b in pairs}
        rho = statistics.fmean(rhos.values())
        k = len(names)
        pred = 100 * (H.Phi(D1[proj] * math.sqrt(k / (1 + (k - 1) * rho)) / 2) - H.Phi(D1[proj] / 2))
        drop = statistics.fmean(aucs["V0"] - aucs[v] for v in names[1:])
        say("  C, within-class correlations: " + "; ".join(f"{p} {x:.2f}" for p, x in rhos.items()))
        say(f"  C: mean rho {rho:.3f}; predicted PANEL3 gain from averaging the {k} views {pred:+.1f} points; "
            f"mean AUC drop of the rewrites {drop:+.3f}")
        gC.append(pred); dropC.append(drop)
        # D, placebo
        pl_ids = [r["id"] for r in rows if r.get("PLACEBO")]
        miss = [i for i in pl_ids if (i, "PLACEBO") not in ans]
        if miss:
            raise SystemExit(f"{proj} PLACEBO: {len(miss)} answers missing")
        pl = {i: ans[(i, "PLACEBO")] for i in pl_ids}
        margin, _ = H.panel3_pred(D)
        lam = {i: margin[i] + D["tau"][i] for i in ids}
        Pp = [i for i in pl_ids if D["Y"][i] == -1]; Np = [i for i in pl_ids if D["Y"][i] == 1]
        d2, rho_p = dprime(D, pl, pl_ids), wcorr(D, pl, lam, pl_ids)
        gp = gain(D1[proj], d2, rho_p)
        say(f"  D, placebo on {len(pl_ids)} changes ({len(Pp)}/{len(Np)}): AUC {H.auc({i: -pl[i] for i in pl_ids}, Pp, Np):.3f}, "
            f"d' {d2:.3f}; within-class corr. with V0 {wcorr(D, pl, v0, pl_ids):.2f}, with PANEL3's evidence {rho_p:.2f}; "
            f"predicted gain {gp:+.1f} points")
        gD.append(gp)
        # E, the project's types as code
        missing = [i for i in ids if (i, "E") not in ans]
        if missing:
            raise SystemExit(f"{proj} E: {len(missing)} answers missing")
        e = {i: ans[(i, "E")] for i in ids}
        ae = H.auc({i: -e[i] for i in ids}, P, N)
        say(f"  E, types as code: AUC {ae:.3f} vs V0 {aucs['V0']:.3f} ({ae - aucs['V0']:+.3f}); within-class corr. with "
            f"V0 {wcorr(D, e, v0, ids):.3f}")
        gE.append(ae - aucs["V0"])
        res[proj] = {"aucs": aucs, "rho_C": rho, "pred_C": pred, "drop_C": drop, "placebo_n": len(pl_ids),
                     "placebo_d": d2, "placebo_rho": rho_p, "pred_D": gp, "auc_E": ae}
    goC = statistics.fmean(gC) >= 1.5 and statistics.fmean(dropC) <= 0.03
    goD = statistics.fmean(gD) >= 1.5
    goE = statistics.fmean(gE) >= 0.02
    say(f"\nGo rules (README): C predicted gain {statistics.fmean(gC):+.1f} (needs >= +1.5) and AUC drop "
        f"{statistics.fmean(dropC):+.3f} (needs <= 0.03) -> {'GO' if goC else 'NO GO'}")
    say(f"  D predicted gain {statistics.fmean(gD):+.1f} (needs >= +1.5) -> {'GO' if goD else 'NO GO'}")
    say(f"  E AUC gain {statistics.fmean(gE):+.3f} (needs >= +0.02) -> {'GO' if goE else 'NO GO'}")
    res["go"] = {"C": goC, "D": goD, "E": goE}
    (HERE / "score_probe.log").write_text("\n".join(out) + "\n", encoding="utf-8")
    (HERE / "score_probe.json").write_text(json.dumps(res, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
