"""After the result, exploratory (README.md): where WaRF's lead over a Haiku with a number comes from. Stored answers only, no model call.

    py after.py        # after.log, after.json, under a minute"""
import json

import numpy as np

import score_sure as X
from score_sure import HERE, T, Z, alone, curve, interval, say, side


def cleared(r, w, d, loss):
    """The largest safest share of the changes (in %) that holds at most `loss` percent of the defects; r: log-odds for APPROVE, weights w."""
    k = np.unique(-np.round(r, 9), return_inverse=True)[1]; a, b = np.cumsum(np.bincount(k, w)), np.cumsum(np.bincount(k, w * d)); a, b = np.r_[0, a / a[-1]], np.r_[0, b / b[-1]]; i = np.searchsorted(b, loss / 100, side="right") - 1
    return 100 * float(a[i] + (0 if i + 1 >= len(a) else (loss / 100 - b[i]) / max(b[i + 1] - b[i], 1e-12) * (a[i + 1] - a[i])))


def main():
    rng = np.random.default_rng(X.SEED); t = X.drawn(); d, pj, one, res = Z["d"][t], Z["pj"][t], np.ones((1, len(t))), {}; verdict, p, _ = X.answers(False, t, rng); draws = X.strata(pj, d, rng, 1500)
    r = np.log((100 - np.clip(p, .5, 99.5)) / np.clip(p, .5, 99.5)); m, F, now, size = np.mean(T.now, 0)[t], T.free(T.now)[t], Z["r_now"][t], (Z["added"] + Z["removed"])[t].astype(float); more = Z["F"][t, :5]; v = verdict[:, None].astype(float)
    fit = lambda *c: (lambda e: ((np.abs(e), (e < 0) == d), e))(X.others(np.hstack(c), t))  # noqa: E731
    (ws, we), (hs, he), (ss, se), (bs, be) = fit(now, more), fit(r[:, None], v, more), fit(more), fit(now[:, :1], more); (h0, h0e) = fit(r[:, None], v); capped = (np.abs(F), (F < 0) == d)
    A = {"WaRF, repaired": side(m, F < 0, d), "WaRF today": capped, "one Jev (BOUNDARY)": side(now[:, 0], now[:, 0] < 0, d), "Haiku with a number": side(r, verdict, d), "Haiku, number weighted by the other projects": h0,
         "size and type alone": ss, "WaRF and size": ws, "one Jev and size": bs, "Haiku and size": hs}
    say("decided alone at 85 / 90 / 95% right, difference at 90% to the repaired WaRF with its 95% interval, surest half"); base = None
    for n, a in A.items():
        c, o = curve(*a, pj, draws), curve(*a, pj, one); q = [float(alone(o, l)[0]) for l in X.LEVELS]; b = alone(c, 90); base = b if base is None else base; lo, hi, _ = interval(b - base); res[n] = {"right": 100 * float(a[1].mean()), "alone": q, "minus WaRF": [q[1] - res.get("WaRF, repaired", {"alone": q})["alone"][1], lo, hi], "surest half": float(o[0, 48])}
        say(f"  {n:46s} right {res[n]['right']:.2f}%   alone {q[0]:.0f} / {q[1]:.0f} / {q[2]:.0f}%   {res[n]['minus WaRF'][0]:+.0f} [{lo:+.0f}, {hi:+.0f}]   half {o[0, 48]:.1f}%")
    u, v, u1, v1 = curve(*capped, pj, draws), curve(*A["Haiku with a number"], pj, draws), curve(*capped, pj, one), curve(*A["Haiku with a number"], pj, one); line = []
    for l in X.LEVELS:
        q, (lo, hi, _) = float(alone(u1, l)[0] - alone(v1, l)[0]), interval(alone(u, l) - alone(v, l)); res[f"WaRF today minus Haiku at {l}"] = [q, lo, hi]; line.append(f"at {l}% right {q:+.0f} [{lo:+.0f}, {hi:+.0f}]")
    lo, hi, _ = interval(u[:, 48] - v[:, 48]); say("  WaRF today minus Haiku with a number: " + "; ".join(line) + f"; surest half {u1[0, 48] - v1[0, 48]:+.1f} [{lo:+.1f}, {hi:+.1f}]")
    w = np.where(d, .02 / d.sum(), .98 / (~d).sum()); O = {"WaRF": m, "one Jev (BOUNDARY)": now[:, 0], "Haiku with a number": r, "smallest first": -size, "WaRF and size": we, "Haiku and size": he}; assert abs(cleared(rng.normal(size=len(t)), w, d, 5) - 5) < 2.5
    say("\nunread at a loss of 2, 5 and 10% of the defects, 2% defects; difference to WaRF at 5% with its 95% interval"); B = {n: np.array([cleared(x, w * c, d, 5) for c in draws[:500]]) for n, x in O.items()}
    for n, x in O.items():
        q = [cleared(x, w, d, l) for l in (2, 5, 10)]; lo, hi, _ = interval(B[n] - B["WaRF"]); res["unread, " + n] = q + [lo, hi]; say(f"  {n:22s} {q[0]:.1f} / {q[1]:.1f} / {q[2]:.1f}%   {q[1] - cleared(m, w, d, 5):+.1f} [{lo:+.1f}, {hi:+.1f}]")
    say("\nby size (added plus removed lines): share of defects | rejected by WaRF, Haiku | right among each one's own surest half: WaRF, Haiku | mean of Haiku's number")
    def half(a):  # noqa: E306
        g = np.zeros(len(t), bool)
        for j in range(6):
            i = np.flatnonzero(pj == j); g[i[np.lexsort((rng.random(len(i)), -a[0][i]))[:len(i) // 2]]] = True
        return g
    gw, gh = half(A["WaRF, repaired"]), half(A["Haiku with a number"])
    for lo, hi in ((0, 5), (6, 20), (21, 60), (61, 10 ** 9)):
        g = (size >= lo) & (size <= hi); q = [int(g.sum()), 100 * float(d[g].mean()), 100 * float((F[g] < 0).mean()), 100 * float(verdict[g].mean()), 100 * float(((F < 0) == d)[g & gw].mean()), 100 * float((verdict == d)[g & gh].mean()), int((g & gw).sum()), int((g & gh).sum()), float(p[g].mean())]
        res[f"size {lo}"] = q; say(f"  {lo:>3d} to {hi if hi < 1e6 else 'more':>4}: {q[0]} changes, {q[1]:.0f}% defects | {q[2]:.0f}%, {q[3]:.0f}% | {q[4]:.1f}% of {q[6]}, {q[5]:.1f}% of {q[7]} | {q[8]:.0f}")
    rho = lambda a, b: float(np.mean([np.corrcoef(a[(pj == j) & (d == k)], b[(pj == j) & (d == k)])[0, 1] for j in range(6) for k in (True, False)]))  # noqa: E731
    res["rho"] = {"WaRF": rho(-m, np.log1p(size)), "Haiku": rho(-r, np.log1p(size)), "WaRF - Haiku": rho(m, r), "WaRF - BOUNDARY": rho(m, now[:, 0])}; say("\nwithin project and class: risk against the logarithm of the size: WaRF {WaRF:.2f}, Haiku {Haiku:.2f}; WaRF against Haiku {x:.2f}, WaRF against BOUNDARY {y:.2f}".format(x=res["rho"]["WaRF - Haiku"], y=res["rho"]["WaRF - BOUNDARY"], **{k: res["rho"][k] for k in ("WaRF", "Haiku")}))
    (HERE / "after.log").write_bytes(("\n".join(X.out[1:]) + "\n").encode("utf-8")); (HERE / "after.json").write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
