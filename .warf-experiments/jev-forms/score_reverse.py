"""Score probe F (README.md "F. The same diff reversed") against its go rule, from stored answers only.

    python score_reverse.py      # writes score_reverse.log"""
import json
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import score_probe as S  # noqa: E402  (wcorr, dprime, gain, D1, the projects)
from warf.calibration import approve_logodds  # noqa: E402
H = S.H

out = []


def say(s=""):
    out.append(s); print(s, flush=True)


def main():
    sample = [json.loads(l) for l in (HERE / "sample.jsonl").open(encoding="utf-8")]
    ans = {}
    for l in (HERE / "probe.jsonl").open(encoding="utf-8"):
        r = json.loads(l)
        ans[(r["id"], r["view"])] = approve_logodds(min(0.99, max(0.01, r["p_reject"])))
    gains = []
    for proj in ("rdb", "ddb", "pp"):
        D = H.PROJ[S.NAME[proj]]
        ids = [r["id"] for r in sample if r["project"] == proj]
        missing = [(i, v) for i in ids for v in ("FWD", "REV") if (i, v) not in ans]
        if missing:
            raise SystemExit(f"{proj}: {len(missing)} answers missing, e.g. {missing[:2]}")
        P = [i for i in ids if D["Y"][i] == -1]; N = [i for i in ids if D["Y"][i] == 1]
        fwd = {i: ans[(i, "FWD")] for i in ids}; rev = {i: ans[(i, "REV")] for i in ids}
        margin, _ = H.panel3_pred(D)
        lam = {i: margin[i] + D["tau"][i] for i in ids}
        d_f, d_r = S.dprime(D, fwd, ids), S.dprime(D, rev, ids)
        rho_fr, rho_rp = S.wcorr(D, fwd, rev, ids), S.wcorr(D, rev, lam, ids)
        g = S.gain(S.D1[proj], d_r, rho_rp)
        gains.append(g)
        say(f"=== {S.NAME[proj]} ({len(P)} defective, {len(N)} clean)")
        say(f"  FWD (diff without function context): AUC {H.auc({i: -fwd[i] for i in ids}, P, N):.3f}, d' {d_f:.3f}")
        say(f"  REV (the change undone):             AUC {H.auc({i: -rev[i] for i in ids}, P, N):.3f}, d' {d_r:+.3f}")
        say(f"  within-class corr.: FWD-REV {rho_fr:.2f}; REV-PANEL3 evidence {rho_rp:.2f}; predicted gain of PANEL3 + REV "
            f"{g:+.1f} points")
    go = statistics.fmean(gains) >= 1.5
    say(f"\nGo rule (README F): mean predicted gain {statistics.fmean(gains):+.1f} (needs >= +1.5) -> {'GO' if go else 'NO GO'}")
    (HERE / "score_reverse.log").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
