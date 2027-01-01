"""The safe end of the list: how many of the defects are lost if the least risky changes are not read? 2% defects, no labels used. Exploratory, no model call.

    py safe.py        # safe.log, safe.json"""
import json

import numpy as np

import tests as T
from tests import HERE, N, W, Z, d, now, pj, res, say


def lost(r, share, w):
    """Percent of the defects among the least risky `share` of all changes (weights w). r: log-odds for APPROVE, high = safe; equal values share their place."""
    k = np.unique(-np.round(r, 9), return_inverse=True)[1]; a, b = np.bincount(k, w), np.bincount(k, w * d)                     # the safest first
    before = np.cumsum(a) - a; part = np.clip((share * a.sum() - before) / np.maximum(a, 1e-12), 0, 1); return 100 * float((b * part).sum() / b.sum())


def main():
    size = (Z["added"] + Z["removed"]).astype(float); keys = {"panel": np.mean(now, 0), "BOUNDARY": now[0], "LOCATE": now[1], "CHECKLIST": now[2], "smallest first": -size}
    assert abs(lost(np.random.default_rng(1).normal(size=N), .3, W) - 30) < 2 and lost(np.where(d, -1., 1.), .3, W) == 0          # controls: chance, and a perfect order
    rng = np.random.default_rng(20261231); draws = []
    for _ in range(400):
        c = np.zeros(N)
        for j in range(6):
            for k in (True, False):
                g = np.where((pj == j) & (d == k))[0]; c[g] = rng.multinomial(len(g), np.full(len(g), 1 / len(g)))
        draws.append(W * c)
    say("defects lost if the least risky part of the changes is not read (lowest risk first), in % of all defects; difference to the panel with its 95% interval")
    for s in (.1, .2, .3, .5):
        q = {n: lost(r, s, W) for n, r in keys.items()}; b = {n: np.array([lost(r, s, w) for w in draws]) for n, r in keys.items()}; line = []
        for n in keys:
            x = b[n] - b["panel"]; res[f"{s}, {n}"] = [q[n], float(np.percentile(x, 2.5)), float(np.percentile(x, 97.5))]; line.append(f"{n} {q[n]:.1f}" + ("" if n == "panel" else f" ({q[n] - q['panel']:+.1f} [{np.percentile(x, 2.5):+.1f}, {np.percentile(x, 97.5):+.1f}])"))
        say(f"  {100 * s:.0f}% not read: " + "; ".join(line))
    say("\nwhat WaRF prints without labels, today and with the proposed rule. Per 1,000 changes of which 20 are defects; right: in this set, half defects")
    LOW, UP, DOWN = np.log(2), np.log(.9 / .05), np.log(.1 / .95)          # WaRF's own limits: LOGODDS_MARGIN and the SPRT boundaries A, B (warf/engine.py)
    whole, mean = T.free(now), np.mean(now, 0); rej, side = whole < 0, (mean - T.tau < 0) == (whole < 0)                # does the uncapped mean point to the same verdict?
    top = lambda v: (v >= UP) | (v <= DOWN); high = top(mean) & side; low = ~high & (~side | (np.abs(mean - T.tau) < LOW))  # noqa: E731
    one = {"BOUNDARY alone": now[0], "LOCATE alone": now[1]}
    def level(name, t, verdict):  # noqa: E306
        v = [20 * float((t & verdict)[d].mean()), 980 * float((t & verdict)[~d].mean()), 20 * float((t & ~verdict)[d].mean()), 980 * float((t & ~verdict)[~d].mean())]; share, right = 100 * float(t.mean()), 100 * float((verdict == d)[t].mean()) if t.any() else 0
        res[name] = {"per 1,000": v, "share": share, "right": right}; say(f"  {name:32s} REJECT: {v[0]:4.1f} defects and {v[1]:3.0f} clean;  APPROVE: {v[3]:3.0f} clean and {v[2]:.1f} defects;  {share:.0f}% of the changes, {right:.1f}% right")
    level("today LOW", np.abs(whole) < LOW, rej); level("today MEDIUM", np.abs(whole) >= LOW, rej); assert not top(whole + T.tau).any()      # HIGH never happens
    level("proposed LOW", low, rej); level("proposed MEDIUM", ~low & ~high, rej); level("proposed HIGH", high, rej); share = float(high.mean())
    say(f"  the mean points to the other verdict in {100 * float((~side).mean()):.1f}% of the changes (LOW)")
    for n, r in one.items():                                             # one Jev's surest decisions, as many as the proposed HIGH
        level(f"{n}, its surest {100 * share:.0f}%", np.abs(r) >= np.sort(np.abs(r))[::-1][int(share * N) - 1], r < 0)
    (HERE / "safe.log").write_bytes(("\n".join(T.out) + "\n").encode("utf-8")); (HERE / "safe.json").write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
