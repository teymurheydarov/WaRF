"""The second part of the list's rule as PLAN.md words it: against an order by size and file type alone. No model call.

    py size116.py            # Python 3.9 with numpy; size116.log

The fit without Jev in list116.py also has the eight token counts. Changes, weights and bootstrap draws are those of list116.py,
so its recorded comparison must come out exactly."""
import json

import numpy as np

import labels116 as L
import list116 as K

C, out = L.C, []
TOKENS = ("cond", "null", "ret", "err", "mem", "loop", "cmp", "call")
LIST, ALL, ALONE = "list without labels, mean log-odds, 1.16", "size, file type and token counts", "size and file type alone"


def say(s):
    out.append(s); print(s, flush=True)


def named(x):
    """The 13 numbers of a change, taken by name from its row: three sizes, two file types, eight token counts."""
    return [np.log1p(x[k]) for k in ("added", "removed", "hunks")] + [x["ftype"] == k for k in ("header", "test")] + [np.log1p(x["tok"][k]) for k in TOKENS]


def main():
    S = L.both(); rows = [x for p in C.P6 for x in S["old"][p]]; pj = np.repeat(range(6), [len(S["old"][p]) for p in C.P6])
    cat = lambda f, v="old": np.concatenate([f(S[v][p]) for p in C.P6])                              # noqa: E731
    assert np.allclose(cat(lambda R: C.arr(R)[3])[:, 3:16], np.array([named(x) for x in rows], float), rtol=0, atol=1e-9)
    say("control: columns 3 to 7 are size and file type, columns 8 to 15 the token counts")

    d, tau = cat(lambda R: C.arr(R)[0]) == 0, cat(lambda R: C.arr(R)[2])
    churn = np.array([x["added"] + x["removed"] for x in rows], float); w = np.where(d, K.RATE / d.sum(), (1 - K.RATE) / (~d).sum())
    fit = lambda end: cat(lambda R: C.oof(R, C.arr(R)[3][:, 3:end]))                                 # noqa: E731
    keys = {LIST: cat(L.seats, "1.16").mean(1) - tau, ALL: fit(16), ALONE: fit(8)}
    line = {a: -(1 / (1 + np.exp(np.clip(m, -30, 30)) * (1 - K.RATE) / K.RATE)) / (churn + 1) for a, m in keys.items()}
    budgets = {"10% of the lines": (line, churn), "10% of the changes": (keys, np.ones(len(d)))}

    rng = np.random.default_rng(20261226); rng.random((300, len(d)))                                 # as in list116.py: first its random orders
    cnt = np.zeros((K.REPS, len(d)))
    for i in range(6):
        for k in (True, False):
            s = np.where((pj == i) & (d == k))[0]; cnt[:, s] = rng.multinomial(len(s), np.full(len(s), 1 / len(s)), size=K.REPS)

    def gain(b, what, s=slice(None), n=1):
        """What the list finds more than b in the budget, on the changes s, each counted n times."""
        key, cost = budgets[what]; D, W = (d * n)[s], (w * cost * n)[s]
        return K.expected(key[LIST][s], D, W)[1] - K.expected(key[b][s], D, W)[1]

    res = {(b, what): [gain(b, what), *np.percentile([gain(b, what, n=c) for c in cnt], [2.5, 97.5]), *(gain(b, what, pj == i) for i in range(6))]
           for b in (ALL, ALONE) for what in budgets}
    rec = json.loads((L.HERE / "list116.json").read_text(encoding="utf-8")); name = f"{K.MEAN}, 1.16 - {K.SIZE}"
    old = {"10% of the lines": rec[name + " (lines)"], "10% of the changes": rec[name]}
    off = max(np.abs(np.subtract(res[ALL, what], [*r[:3], *r[3]])).max() for what, r in old.items()); assert off < 1e-9, off
    say(f"control: the comparison recorded in list116.json comes out again, largest difference {off:.0e} points")

    say("\nShare of the defects in the riskiest 5 / 10 / 20% of the changes, and in 10% of the changed lines; 2% of the changes carry a defect")
    for a in keys:
        say(f"  {a:<42}" + " / ".join(f"{x:.1f}" for x in K.expected(keys[a], d, w)) + f"%   lines {K.expected(line[a], d, w * churn)[1]:.1f}%")
    say("\nWhat the list finds more, in points, with the 95% bootstrap interval")
    for (b, what), (g, lo, hi, *pr) in res.items():
        say(f"  {what:<19} against {b:<33} {g:+.1f} [{lo:+.1f}, {hi:+.1f}], ahead in {sum(x > 0 for x in pr)} of 6 projects (" + " / ".join(f"{x:+.0f}" for x in pr) + ")")
    g, lo, hi, *pr = res[ALONE, "10% of the lines"]
    say("\nRULE, second part, against size and file type alone: " + ("met" if lo > 0 and sum(x > 0 for x in pr) >= 5 else "NOT met"))
    (L.HERE / "size116.log").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
