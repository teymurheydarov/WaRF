"""Two statements of README.md, computed after the results: which changes share one and the same Lambda, and whether the list finds
as many defects as REJECT when equally many changes are read. No model call.

    py ties116.py            # Python 3.9 with numpy; ties116.log"""
import numpy as np

import labels116 as L
import list116 as K

C, out = L.C, []


def say(s):
    out.append(s); print(s, flush=True)


def group(m, w, d):
    """The largest group of changes with one and the same value: the value, its weight, the weight before it, its share of the defects."""
    val, inv = np.unique(np.round(m, 9), return_inverse=True); k = np.argmax(np.bincount(inv)); g = inv == k
    return val[k], 100 * w[g].sum(), 100 * w[inv < k].sum(), 100 * d[g].sum() / d.sum()


def main():
    S = L.both()
    cat = lambda f, v: np.concatenate([f(S[v][p]) for p in C.P6])                                    # noqa: E731
    d, tau = cat(lambda R: C.arr(R)[0], "old") == 0, cat(lambda R: C.arr(R)[2], "old")
    w = np.where(d, K.RATE / d.sum(), (1 - K.RATE) / (~d).sum())
    for v in S:
        lam = np.concatenate([L.rules(S[v][p])["NO LABELS"] for p in C.P6]); m = cat(L.seats, v).mean(1) - tau
        say(f"{v}: WaRF without labels")
        for name, key in (("Lambda - tau", lam), ("mean log-odds - tau", m)):
            z, size, before, held = group(key, w, d)
            say(f"  {name:<20} largest group at {z:+.3f} (lowest value {key.min():+.3f}): {size:.1f}% of the changes with {held:.1f}% of the defects; {before:.1f}% of the changes are riskier")
        rej = 100 * w[lam < 0].sum()
        say(f"  REJECT on {rej:.1f}% of the changes finds {100 * (lam[d] < 0).mean():.1f}% of the defects; the first {rej:.1f}% of the list (mean log-odds) hold {K.expected(m, d, w, (rej / 100,))[0]:.1f}%")
    (L.HERE / "ties116.log").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
