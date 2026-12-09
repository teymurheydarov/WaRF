"""How much can pooling Jev's seats give? Stored answers only, no calls (development: all three sets seen).

For RocksDB, DuckDB and PPSSPP (800 changes each, the same eight seats with each project's context):
  - each seat's AUC and its separation d' = (mean clean - mean defective) / pooled within-class sd of its
    log-odds r = ln((1 - p) / p);
  - the within-class correlation of the seats' r (computed inside each class, then averaged), and the effective
    number of seats n_eff = K / (1 + (K - 1) rho);
  - the best linear pooling of the seats in a Gaussian model (Fisher's discriminant): d'^2 = dmu' S^-1 dmu with S
    the pooled within-class covariance, balanced accuracy Phi(d' / 2) at the equal-prior threshold; in-sample (an
    estimate: the model is approximate, and WaRF's own rule beats it on RocksDB) and 10-fold cross-validated
    (folds of ../pooled-dev/warf-panel/replay_learned.py, seed 300);
  - PANEL3 under WaRF's logodds rule (../pooled-dev/cross-project/cross.py, which reproduces the WaRF replays);
  - PANEL3's errors: by distance from the threshold, by the judges' visibility label, by file type, and how many
    of them every seat gets wrong too.
No numpy linear algebra (this Python's BLAS crashes); 8x8 by hand.

    python headroom.py      # writes headroom.log"""
import math
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP / "pooled-dev" / "cross-project"))
import cross  # noqa: E402

out = []


def say(s=""):
    out.append(s); print(s, flush=True)


SEATS = cross.SEATS
P3 = ("BOUNDARY", "LOCATE", "CHECKLIST")
LO = ("SKEPTIC", "ADVOCATE", "AUDITOR", "TEST-FOCUSED", "BOUNDARY")
PROJ = {"RocksDB": cross.PROJ["RocksDB"], "DuckDB": cross.PROJ["DuckDB"],
        "PPSSPP": cross.load(EXP / "pp-set" / "items.jsonl", [EXP / "pp-set" / "sessions.jsonl"])}


def Phi(x):
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


def auc(score, P, N):
    """P(score of a defective change > score of a clean one), ties half."""
    vals = sorted([(score[i], 1) for i in P] + [(score[i], 0) for i in N])
    rank_sum, k = 0.0, 0
    while k < len(vals):
        j = k
        while j < len(vals) and vals[j][0] == vals[k][0]:
            j += 1
        rank_sum += (k + 1 + j) / 2 * sum(v[1] for v in vals[k:j])
        k = j
    return (rank_sum - len(P) * (len(P) + 1) / 2) / (len(P) * len(N))


def mean(xs):
    return sum(xs) / len(xs)


def cov_within(D, seats, ids):
    """Pooled within-class covariance matrix and the class mean difference (clean minus defective)."""
    P = [i for i in ids if D["Y"][i] == -1]; N = [i for i in ids if D["Y"][i] == 1]
    mu = {c: [mean([D["R"][s][i] for i in grp]) for s in seats] for c, grp in (("P", P), ("N", N))}
    k = len(seats)
    S = [[0.0] * k for _ in range(k)]
    for c, grp in (("P", P), ("N", N)):
        for i in grp:
            x = [D["R"][s][i] - mu[c][a] for a, s in enumerate(seats)]
            for a in range(k):
                for b in range(k):
                    S[a][b] += x[a] * x[b]
    n = len(P) + len(N) - 2
    S = [[v / n for v in row] for row in S]
    dmu = [mu["N"][a] - mu["P"][a] for a in range(k)]
    return S, dmu, mu


def solve(A, b):
    """A x = b, Gaussian elimination with partial pivoting."""
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for c in range(n):
        piv = max(range(c, n), key=lambda r: abs(M[r][c]))
        M[c], M[piv] = M[piv], M[c]
        for r in range(c + 1, n):
            f = M[r][c] / M[c][c]
            for j in range(c, n + 1):
                M[r][j] -= f * M[c][j]
    x = [0.0] * n
    for r in range(n - 1, -1, -1):
        x[r] = (M[r][n] - sum(M[r][j] * x[j] for j in range(r + 1, n))) / M[r][r]
    return x


def lda_dprime(D, seats, ids):
    S, dmu, _ = cov_within(D, seats, ids)
    w = solve(S, dmu)
    return math.sqrt(max(0.0, sum(a * b for a, b in zip(w, dmu)))), w


def lda_cv(D, seats, rep=0):
    """10-fold: Fisher weights and the equal-prior midpoint threshold from nine folds, decide the tenth."""
    pred = {}
    for k, test in enumerate(D["folds"][rep]):
        train = [i for f in D["folds"][rep][:k] + D["folds"][rep][k + 1:] for i in f]
        S, dmu, mu = cov_within(D, seats, train)
        w = solve(S, dmu)
        mid = sum(w[a] * (mu["N"][a] + mu["P"][a]) / 2 for a in range(len(seats)))
        for i in test:
            pred[i] = sum(w[a] * D["R"][s][i] for a, s in enumerate(seats)) >= mid   # True = APPROVE
    return cross.ba(D, pred)


def within_corr(D, seats):
    """Mean off-diagonal Pearson correlation of the seats' r, computed inside each class, averaged over classes."""
    rs = []
    for cls in (-1, 1):
        ids = [i for i in D["ids"] if D["Y"][i] == cls]
        for a in range(len(seats)):
            for b in range(a + 1, len(seats)):
                x = [D["R"][seats[a]][i] for i in ids]; y = [D["R"][seats[b]][i] for i in ids]
                rs.append(statistics.correlation(x, y))
    return mean(rs), min(rs), max(rs)


def panel3_pred(D, panel=P3, rep=0):
    """WaRF's logodds rule as cross.run, returning the pooled evidence minus tau per change (> 0 = APPROVE)."""
    margin, fits_all = {}, {}
    for k, test in enumerate(D["folds"][rep]):
        train = [i for f in D["folds"][rep][:k] + D["folds"][rep][k + 1:] for i in f]
        fits = {s: cross.fit_platt([D["R"][s][i] for i in train], [D["Y"][i] for i in train]) for s in SEATS}
        for i in test:
            g = {}
            for s in panel:
                g.setdefault(cross.GROUP.get(s, s), []).append(fits[s].evidence(D["R"][s][i]))
            margin[i] = sum(sum(v) / len(v) for v in g.values()) - D["tau"][i]
            fits_all[i] = fits
    return margin, fits_all


def ftype(path):
    p = path.lower()
    if "test" in p:
        return "test"
    if p.endswith((".h", ".hpp", ".hh", ".hxx", ".inl")):
        return "header"
    return "source"


def main():
    for name, D in PROJ.items():
        ids = D["ids"]
        P = [i for i in ids if D["Y"][i] == -1]; N = [i for i in ids if D["Y"][i] == 1]
        say(f"\n=== {name}: {len(P)} defective, {len(N)} clean")
        say("seat           AUC    d'   (d' = separation of r in pooled within-class sd)")
        dps = {}
        for s in SEATS:
            S, dmu, _ = cov_within(D, [s], ids)
            dps[s] = dmu[0] / math.sqrt(S[0][0])
            say(f"  {s:<13} {auc({i: -D['R'][s][i] for i in ids}, P, N):.3f}  {dps[s]:.3f}")
        for label, seats in (("PANEL3", list(P3)), ("LO-ctx", list(LO)), ("all 8", list(SEATS))):
            rho, lo, hi = within_corr(D, seats)
            K = len(seats)
            neff = K / (1 + (K - 1) * rho)
            dp, w = lda_dprime(D, seats, ids)
            best = max(dps[s] for s in seats)
            say(f"{label:<7} within-class corr mean {rho:.2f} (range {lo:.2f}-{hi:.2f}), n_eff {neff:.2f}; "
                f"best seat d' {best:.3f} (Gaussian BA {100 * Phi(best / 2):.1f}%), Fisher d' {dp:.3f} "
                f"(Gaussian BA {100 * Phi(dp / 2):.1f}%), Fisher 10-fold BA {100 * lda_cv(D, seats):.1f}%")
        say(f"WaRF logodds (cross.py rule, rep 0): PANEL3 {100 * cross.run(D, P3):.1f}%, LO-ctx {100 * cross.run(D, LO):.1f}%")

        margin, fits = panel3_pred(D)
        wrong = [i for i in ids if (margin[i] >= 0) != (D["Y"][i] == 1)]
        say(f"PANEL3 errors {len(wrong)} of {len(ids)} ({len([i for i in wrong if D['Y'][i] == -1])} missed defects, "
            f"{len([i for i in wrong if D['Y'][i] == 1])} false alarms)")
        bands = ((0, math.log(2), "|margin| < ln 2 (WaRF LOW)"), (math.log(2), 2, "ln 2 .. 2"), (2, 99, ">= 2 (confident)"))
        for lo, hi, lab in bands:
            inb = [i for i in ids if lo <= abs(margin[i]) < hi]
            wr = [i for i in inb if i in set(wrong)]
            say(f"  {lab:<28} {len(inb):4d} changes, {len(wr):4d} wrong ({100 * len(wr) / max(1, len(inb)):.0f}%)")
        every = 0
        for i in wrong:
            f = fits[i]
            seat_wrong = [((f[s].evidence(D["R"][s][i]) - D["tau"][i]) >= 0) != (D["Y"][i] == 1) for s in SEATS]
            every += all(seat_wrong)
        say(f"  of PANEL3's errors, every one of the 8 seats (own Platt fit) is wrong on {every} ({100 * every / len(wrong):.0f}%)")
        for t in ("source", "header", "test"):
            Pt = [i for i in P if ftype(D["items"][i]["file"]) == t]; Nt = [i for i in N if ftype(D["items"][i]["file"]) == t]
            if Pt and Nt:
                say(f"  {t:<7} defects {len(Pt):3d} caught {100 * sum(margin[i] < 0 for i in Pt) / len(Pt):3.0f}%   "
                    f"clean {len(Nt):3d} false alarms {100 * sum(margin[i] < 0 for i in Nt) / len(Nt):3.0f}%")
        vis = sorted({D["items"][i].get("visible") for i in P}, key=str)
        for v in vis:
            Pv = [i for i in P if D["items"][i].get("visible") == v]
            say(f"  defects {str(v):<17} {len(Pv):3d}  caught {100 * sum(margin[i] < 0 for i in Pv) / len(Pv):3.0f}%")

    say("\n=== What a new view adds to the current score (Gaussian, equal variances; d1 = current d', rho = within-class")
    say("correlation of the new view with the current score): d'^2 = (d1^2 + d2^2 - 2 rho d1 d2) / (1 - rho^2)")
    for name, D in PROJ.items():
        d1, _ = lda_dprime(D, list(P3), D["ids"])
        say(f"{name}: PANEL3 Fisher d' {d1:.3f}, BA {100 * Phi(d1 / 2):.1f}%")
        for d2 in (0.0, 0.3, 0.6, 0.9, 1.2):
            row = []
            for rho in (0.0, 0.3, 0.5, 0.7, 0.9):
                dd = math.sqrt(max(0.0, (d1 * d1 + d2 * d2 - 2 * rho * d1 * d2) / (1 - rho * rho)))
                row.append(f"{100 * (Phi(dd / 2) - Phi(d1 / 2)):+5.1f}")
            say(f"  new view d' {d2:.1f}: BA gain at rho 0 / 0.3 / 0.5 / 0.7 / 0.9:  " + "  ".join(row))

    (HERE / "headroom.log").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
