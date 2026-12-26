"""Post hoc, descriptive checks after score.py (README.md "Post hoc checks"); stored answers only, no call.

A1  What a seat could add at best: section 4's formula of ../jev-headroom/headroom.py on the seat's own changes,
    d'^2 = (d1^2 + d2^2 - 2 rho d1 d2) / (1 - rho^2), d1 = lambda's d' there, d2 = the seat's, rho = their
    within-class correlation; the predicted balanced-accuracy gain over PANEL3, per project.
A2  E with an intercept: lambda - w cover + c, (w >= 0, c) by maximum likelihood on the training folds as in score.py
    (the larger of two REJECT evidences is positive on average, which an offset-only fit charges to w).
A3  Linear terms in place of the cover term: lambda + w . evidence, of USE and of DEF (w >= 0, offset as E).
B1  Probe B's Delta: its spread, the share of mutants that turn the decision to REJECT (p > 0.5), Delta by operator,
    and the power check of score.py with planted shifts of 0.5, 1.0, 1.5 and 2.0 on the measured Delta.

    python score_extra.py      # writes score_extra.log
"""
import json
import math
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import score as S  # noqa: E402

H, SP, NAME = S.H, S.SP, S.NAME
out = []


def say(s=""):
    out.append(s); print(s, flush=True)


def main():
    ans = {}
    for l in (HERE / "answers.jsonl").open(encoding="utf-8"):
        a = json.loads(l)
        ans[(a["id"], a["view"])] = S.r_of(a["p_reject"])
    rows, v0, _, _ = S.v0_arms()
    arms = {v: {r["id"]: ans[(r["id"], v)] for r in rows if r[v]} for v in ("USE", "DEF")}
    say("=== A1: the formula's predicted gain over PANEL3 on each seat's changes (points of balanced accuracy)")
    gains = {"USE": [], "DEF": []}
    for proj, name in NAME.items():
        D = H.PROJ[name]
        ids = [r["id"] for r in rows if r["project"] == proj]
        _, lam_oof, _, _ = S.panel_parts(D, ids)
        for v in ("USE", "DEF"):
            have = [i for i in ids if i in arms[v]]
            d1, d2 = SP.dprime(D, lam_oof, have), SP.dprime(D, arms[v], have)
            rho = SP.wcorr(D, arms[v], lam_oof, have)
            g = SP.gain(d1, d2, rho)
            gains[v].append(g)
            say(f"  {name:<8} {v}: d1 (lambda) {d1:.3f}, d2 {d2:.3f}, within-class corr. {rho:+.2f} -> {g:+.2f}")
    for v in gains:
        say(f"  mean over the projects, {v}: {statistics.fmean(gains[v]):+.2f}")

    say("\n=== A2: E with an intercept, lambda - w cover + c, fitted per fold (post hoc)")
    parts = {}
    for proj, name in NAME.items():
        D = H.PROJ[name]
        ids = [r["id"] for r in rows if r["project"] == proj]
        _, lam_oof, lam_k, fold_of = S.panel_parts(D, ids)
        arm = {v: S.arm_parts(D, arms[v], ids, fold_of) for v in ("USE", "DEF")}
        parts[proj] = (D, ids, lam_oof, lam_k, fold_of, arm)
    right, defective, ws = [], [], []
    for k in range(10):
        train, test = [], []
        for proj, (D, ids, lam_oof, lam_k, fold_of, arm) in parts.items():
            for i in ids:
                ev = [-arm[v][0][k][i] for v in ("USE", "DEF") if i in arm[v][0][k]]
                c = max(ev) if ev else 0.0
                if fold_of[i] != k:
                    train.append(([lam_k[k][i] - D["tau"][i], c], D["Y"][i]))
                else:
                    test.append((lam_oof[i] - D["tau"][i], c, D["Y"][i]))
        # maximise sum log sigmoid(y (off - w c + b)) over w >= 0 and b: Newton on (w, b), w clipped at 0
        w, b = 0.0, 0.0
        for _ in range(100):
            g = [0.0, 0.0]; Hm = [[1e-9, 0.0], [0.0, 1e-9]]
            for (off, c), y in train:
                z = y * (off - w * c + b)
                s = S.sigmoid(-z)
                g[0] += -y * c * s; g[1] += y * s
                q = s * (1 - s)
                Hm[0][0] += c * c * q; Hm[0][1] -= c * q; Hm[1][0] -= c * q; Hm[1][1] += q
            step = H.solve(Hm, g)
            w, b = max(0.0, w + step[0]), b + step[1]
            if abs(step[0]) + abs(step[1]) < 1e-9:
                break
        ws.append((w, b))
        for off, c, y in test:
            right.append((off - w * c + b >= 0) == (y == 1)); defective.append(y == -1)
    say(f"  w per fold {min(x for x, _ in ws):.2f}-{max(x for x, _ in ws):.2f}, intercept "
        f"{min(x for _, x in ws):+.2f} to {max(x for _, x in ws):+.2f}; balanced accuracy {100 * S.ba(right, defective):.1f}% "
        f"(PANEL3 73.0%, ONE 72.0%, preregistered E 73.0%)")

    say("\n=== A3: linear terms instead of the cover term, lambda + w . evidence, (w >= 0) per fold (post hoc)")
    for label, seats in (("USE", ("USE",)), ("DEF", ("DEF",))):     # one weight each: clipping at 0 is then exact
        right, defective, ws = [], [], []
        for k in range(10):
            train, test = [], []
            for proj, (D, ids, lam_oof, lam_k, fold_of, arm) in parts.items():
                for i in ids:
                    x = [arm[v][0][k][i] if i in arm[v][0][k] else 0.0 for v in seats]
                    if fold_of[i] != k:
                        train.append((lam_k[k][i] - D["tau"][i], x, D["Y"][i]))
                    else:
                        test.append((lam_oof[i] - D["tau"][i], x, D["Y"][i]))
            w = [0.0] * len(seats)
            for _ in range(100):                 # Newton on w with the offset, then clipped at 0
                g = [0.0] * len(seats); Hm = [[1e-9 if a == b else 0.0 for b in range(len(seats))] for a in range(len(seats))]
                for off, x, y in train:
                    z = y * (off + sum(wi * xi for wi, xi in zip(w, x)))
                    s = S.sigmoid(-z)
                    for a in range(len(seats)):
                        g[a] += y * x[a] * s
                        for b in range(len(seats)):
                            Hm[a][b] += x[a] * x[b] * s * (1 - s)
                step = H.solve(Hm, g)
                w = [max(0.0, wi + si) for wi, si in zip(w, step)]
                if sum(abs(si) for si in step) < 1e-9:
                    break
            ws.append(w)
            for off, x, y in test:
                right.append((off + sum(wi * xi for wi, xi in zip(w, x)) >= 0) == (y == 1)); defective.append(y == -1)
        say(f"  {label}: w per fold " + ", ".join(f"{min(w_[a] for w_ in ws):.2f}-{max(w_[a] for w_ in ws):.2f}"
                                             for a in range(len(seats)))
            + f"; balanced accuracy {100 * S.ba(right, defective):.1f}% (PANEL3 73.0%, ONE 72.0%)")

    say("\n=== B1: Delta of probe B")
    brows = S.load_b()
    mut = {r["id"]: ans[(r["id"], "MUT")] for r in brows}
    v0b = {r["id"]: H.PROJ[NAME[r["project"]]]["R"]["BOUNDARY"][r["id"]] for r in brows}
    delta = {i: v0b[i] - mut[i] for i in mut}
    say(f"  Delta: mean {statistics.fmean(delta.values()):+.2f}, sd {statistics.pstdev(delta.values()):.2f}, "
        f"median {statistics.median(delta.values()):+.2f}; mutants that turn the readout to REJECT (p > 0.5): "
        f"{sum(1 / (1 + math.exp(mut[i])) > 0.5 for i in mut)} of {len(mut)}")
    for op in (1, 2):
        sel = [r["id"] for r in brows if r["op"] == op]
        say(f"  operator {op}: {len(sel)} mutants ({sum(r['miss'] for r in brows if r['op'] == op)} misses), mean Delta "
            f"{statistics.fmean(delta[i] for i in sel):+.2f}")
    ids = list(mut)
    misses = [r["id"] for r in brows if r["miss"]]; others = [r["id"] for r in brows if not r["miss"]]
    margin = {r["id"]: abs(r["margin"]) for r in brows}
    say(f"  within-slice correlation of Delta with |margin| {statistics.correlation([delta[i] for i in ids], [margin[i] for i in ids]):+.2f}; "
        f"AUROC for misses of -|margin| {H.auc({i: -margin[i] for i in ids}, misses, others):.3f}, of the mutant's own "
        f"REJECT log-odds {H.auc({i: -mut[i] for i in ids}, misses, others):.3f}")
    for shift in (0.5, 1.0, 1.5, 2.0):
        m, _ = S.score_b({r["id"]: mut[r["id"]] + shift * r["miss"] for r in brows},
                         f"power check: measured mutant r + {shift} e", verbose=False)
        say(f"  power check, planted shift {shift} on the misses: AUROC {m['auroc']:.3f}, LR p {m['p']:.3g} -> "
            f"{'passes' if m['go'] else 'does not pass'}")
    (HERE / "score_extra.log").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
