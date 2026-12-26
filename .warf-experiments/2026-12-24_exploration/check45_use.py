"""Checks 4 and 5 (README.md): one seat instead of three in the last step, and the use at a real defect rate.

    py check45_use.py      # check45_use.log, check45.json"""
import json

import numpy as np

import common as C

out, res = [], {}


def say(s=""):
    out.append(s); print(s, flush=True)


def main():
    sets = C.load(text=False); M = C.references(sets)
    say("control: PANEL3 and MOS reproduce the known counts")
    MOS = {p: M[p]["MOS"] for p in sets}
    one = {}
    for i, s in enumerate(C.SEATS):
        one[s] = {}
        for p, R in sets.items():
            V = C.arr(R)[3]; r, f = V[:, [i]], V[:, 3:16]
            one[s][p] = C.oof(R, np.hstack([r, f, r * f[:, [0, 2, 3, 4]]]))
    say("\nCheck 4: the last step with one seat and the same diff numbers")
    say(f"  three seats (MOS) {C.ba(sets, MOS):.2f}")
    for s in C.SEATS:
        r = C.compare(sets, MOS, one[s]); res[s] = {**r, "ba": C.ba(sets, one[s])}
        say(f"  {s:<10} {C.ba(sets, one[s]):.2f}; three seats against it {r['gain']:+.2f} ({r['u']}:{r['v']}, p {r['p']:.2g})  per project "
            + " / ".join(f"{v:+.1f}" for v in r["per"].values()))

    old = {r["id"]: r["vote"] == "REJECT" for f in ("2026-12-08_haiku-vs-jev/haiku_answers.jsonl", "2026-12-17_haiku-seat-confirm/haiku_answers_dev.jsonl")
           for r in C.lines(C.EXP / f)}
    nat = {r["id"]: r["vote"] == "REJECT" for r in C.lines(C.EXP / "2026-12-24_haiku-natural-mix" / "haiku_answers_nat.jsonl")}
    d = np.concatenate([C.arr(R)[0] == 0 for R in sets.values()])
    hk = np.array([(old if x["defective"] else nat)[x["id"]] for R in sets.values() for x in R])
    assert (int(hk[d].sum()), int(hk[~d].sum())) == (2609, 706)
    arms = {"one seat (BOUNDARY)": np.concatenate([np.array([x["e"]["BOUNDARY"] - x["tau"] for x in R]) for R in sets.values()]),
            "PANEL3": np.concatenate([M[p]["PANEL3"] for p in sets]), "MOS": np.concatenate([MOS[p] for p in sets]),
            "MOS, one seat (BOUNDARY)": np.concatenate([one["BOUNDARY"][p] for p in sets]),
            "size and type, no Jev": np.concatenate([C.oof(R, C.arr(R)[3][:, 3:16]) for R in sets.values()])}
    churn = np.array([x["added"] + x["removed"] for R in sets.values() for x in R], float)
    say("\nCheck 5a: how often a REJECT is a real defect, by the share of defective changes in the repository")
    rates = (.02, .05, .10, .20, .50)
    for a, rej in [*((a, m < 0) for a, m in arms.items()), ("Haiku", hk)]:
        t, f = rej[d].mean(), rej[~d].mean()
        v = [100 * q * t / (q * t + (1 - q) * f) for q in rates]; res["precision " + a] = v
        say(f"  {a:<25} finds {t:.1%}, false alarms {f:.1%}: " + " / ".join(f"{x:.0f}%" for x in v) + "  at 2 / 5 / 10 / 20 / 50%")
    say("\nCheck 5b: a person reads only the riskiest changes; share of all defects among them (changes weighted to the defect rate)")
    rng = np.random.default_rng(1)
    for q in (.02, .05, .10):
        w = np.where(d, q / d.sum(), (1 - q) / (~d).sum())
        for a, m in arms.items():
            o = np.argsort(m, kind="mergesort"); cw = np.cumsum(w[o]); found = np.cumsum(d[o]) / d.sum()
            v = [100 * float(found[np.searchsorted(cw, b)]) for b in (.05, .10, .20)]; res[f"found {a} {q}"] = v
            say(f"  {q:.0%} defective, {a:<25} riskiest 5 / 10 / 20%: " + " / ".join(f"{x:.0f}%" for x in v))
        f = q * hk[d].mean() + (1 - q) * hk[~d].mean()       # Haiku only says yes or no: random order inside each group
        v = [100 * (hk[d].mean() * min(1, b / f) + (1 - hk[d].mean()) * max(0, b - f) / (1 - f)) for b in (.05, .10, .20)]
        res[f"found Haiku {q}"] = v
        say(f"  {q:.0%} defective, {'Haiku':<25} riskiest 5 / 10 / 20%: " + " / ".join(f"{x:.0f}%" for x in v))
    say("\nCheck 5c: at an equal, low share of false alarms, defects found (of 4,200)")
    for fa in (.02, .05, .10, float(hk[~d].mean())):
        row = {}
        for a, m in arms.items():
            t = np.sort(m[~d])[int(fa * (~d).sum())]; row[a] = int((m[d] < t).sum())
        res[f"at {fa:.3f}"] = row
        say(f"  {fa:.1%}: " + ", ".join(f"{a} {v}" for a, v in row.items()) + (f", Haiku {int(hk[d].sum())}" if fa > .15 else ""))
    say("\nCheck 5d: the same by reading effort: a person reads 5 / 10 / 20% of all changed lines, best risk per line first")
    for q in (.02, .05):
        w = np.where(d, q / d.sum(), (1 - q) / (~d).sum())
        for a, m in {**arms, "Haiku": np.where(hk, -1.0, 1.0)}.items():
            for how, key in (("riskiest first", m), ("risk per line", -(1 / (1 + np.exp(np.clip(m, -30, 30)) * (1 - q) / q)) / (churn + 1))):
                o = np.lexsort((rng.random(len(m)), key)); cw = np.cumsum((w * churn)[o]) / (w * churn).sum(); found = np.cumsum(d[o]) / d.sum()
                v = [100 * float(found[np.searchsorted(cw, b)]) for b in (.05, .10, .20)]; res[f"lines {a} {how} {q}"] = v
                say(f"  {q:.0%} defective, {a:<25} {how}: " + " / ".join(f"{x:.0f}%" for x in v))
        key = churn + 1; o = np.argsort(key, kind="mergesort"); cw = np.cumsum((w * churn)[o]) / (w * churn).sum(); found = np.cumsum(d[o]) / d.sum()
        say(f"  {q:.0%} defective, {'smallest change first':<25}: " + " / ".join(f"{100 * found[np.searchsorted(cw, b)]:.0f}%" for b in (.05, .10, .20)))
    boot = []
    for _ in range(400):
        i, j = rng.choice(np.where(d)[0], d.sum()), rng.choice(np.where(~d)[0], (~d).sum())
        boot.append([100 * np.mean(arms[a][i] < np.sort(arms[a][j])[int(.05 * len(j))]) for a in arms])
    boot = np.array(boot)
    for k, a in enumerate(arms):
        lo, hi = np.percentile(boot[:, k] - boot[:, 0], [2.5, 97.5])
        say(f"  5% false alarms, {a} minus one seat: {np.mean(boot[:, k] - boot[:, 0]):+.1f} points of defects [{lo:+.1f}, {hi:+.1f}]")
    (C.HERE / "check45.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    (C.HERE / "check45_use.log").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
