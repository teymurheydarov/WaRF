"""Looked at after the result (README.md), so without a verdict: was the shorter input really used, what did it save, which changes gain or
lose without labels, and what if the context is dropped only where it repeats the diff? No call.

    py after.py        # Python 3.9 with numpy; after.log"""
import collections
import json

import numpy as np

import power_alone as P
import score_alone as S

HERE, OLD, SEATS, PRICE = P.HERE, P.OLD, P.SEATS, 2.1e-8
out = []


def say(s=""):
    out.append(s); print(s, flush=True)


def votes(files):
    return {(s["artifact"], v["agent"]): v for f in files for s in P.lines(f) for v in s["votes"]}


def main():
    rows = {r["id"]: r for r in P.lines(OLD / "rows116.jsonl")}; ids = list(rows); D = P.data(); d = D["y"] == 0; has = D["has"]
    code = {x["id"]: x["code"] for a, c in P.SRC.values() for f in (P.EXP / a / "items.jsonl", P.EXP / c / "clean_items.jsonl") for x in P.lines(f)}
    old, new = votes([OLD / "new.jsonl", OLD / "full.jsonl"]), votes([HERE / "new.jsonl"])
    say("Was the shorter input used?")
    say(f"  builds of the new answers: {dict(collections.Counter(v['reasoning'].split('[')[1].split(':')[0] for v in new.values()))}")
    less = np.array([old[k]["tokens_in"] - v["tokens_in"] for k, v in new.items()], float)
    char = np.array([len(json.dumps(code[i][code[i].index(P.SEP):], ensure_ascii=False)) for i, _ in new], float)
    one = np.array([s != "LOCATE" for _, s in new])
    say(f"  fewer tokens than with the context in {int((less > 0).sum()):,} of {len(new):,} answers; per character of the missing text {less[one].sum() / char[one].sum():.3f} tokens")
    a, b, all_ = (sum(v["tokens_in"] for k, v in V.items() if t(k)) for V, t in ((old, lambda k: k in new), (new, lambda k: True), (old, lambda k: True)))
    say(f"  tokens of the 6,536 changes {a:,} -> {b:,}; all 8,400 changes ${all_ * PRICE:.2f} -> ${(all_ - a + b) * PRICE:.2f}, {100 * (a - b) / all_:.1f}% less")

    N = {x["id"]: x for x in P.lines(HERE / "rows_alone.jsonl")}; R = {"with": np.array([[rows[i]["r"][s] for s in SEATS] for i in ids]),
                                                                       "alone": np.array([[N[i]["r"][s] for s in SEATS] for i in ids])}
    kind = np.array([S.what_it_adds(code[i]) for i in ids]); adds, again = kind == "adds", kind == "repeats"
    R["mixed"] = np.where(adds[:, None], R["with"], R["alone"])                      # the context stays only where it adds a line
    assert (R["with"] == R["alone"])[~has].all()
    risk = {k: -(q.mean(1) - D["tau"]) for k, q in R.items()}; free = {k: np.clip(q, *S.CAP).sum(1) - D["tau"] for k, q in R.items()}
    part = np.array([len(code[i].partition(P.SEP)[2]) / len(code[i]) for i in ids]) >= .5; head = np.array([rows[i]["ftype"] == "header" for i in ids])
    rng = np.random.default_rng(20261229)

    def pair(x, y, t):
        """Accuracy of the verdicts x against y on the changes t: gain in points with its interval, and p."""
        x, y = ((m[t] < 0) == d[t] for m in (x, y)); u, v, n = int((x & ~y).sum()), int((y & ~x).sum()), int(t.sum())
        g, w = 100 * (u - v) / n, 196 * np.sqrt(u + v - (u - v) ** 2 / n) / n
        return f"{100 * y.mean():.2f}% -> {100 * x.mean():.2f}%  {g:+.2f} [{g - w:+.2f}, {g + w:+.2f}] p {S.exact(u, v):.2g}"

    def order(x, y, t):
        """The same for the order of the list (AUC)."""
        I, J = np.where(t & d)[0], np.where(t & ~d)[0]; now, then = S.auc(x[t], d[t]), S.auc(y[t], d[t]); boot = []
        for _ in range(400):
            k = np.r_[rng.choice(I, len(I)), rng.choice(J, len(J))]; boot.append(S.auc(x[k], d[k]) - S.auc(y[k], d[k]))
        h = 1.96 * np.std(boot); return f"AUC {then:.4f} -> {now:.4f}  {now - then:+.4f} [{now - then - h:+.4f}, {now - then + h:+.4f}]"
    say("\nWithout labels, with the context -> diff alone: order of the list (AUC: chance that a change with a defect stands above one without) and accuracy")
    say("of the panel. Ten kinds of changes, no correction for looking at so many")
    for name, t in (("all changes", np.ones(len(d), bool)), ("context only repeats the diff", again), ("context adds lines", adds),
                    ("context only repeats, less than half", again & ~part), ("context only repeats, half or more", again & part),
                    ("context adds lines, less than half", adds & ~part), ("context adds lines, half or more", adds & part), ("header files with a context", head & has),
                    ("header files, only repeats", head & again), ("header files, adds lines", head & adds)):
        say(f"  {name:<37} {int((t & d).sum()):5} + {int((t & ~d).sum()):4}   {order(risk['alone'], risk['with'], t)}   {pair(free['alone'], free['with'], t)}")

    say("\nDropping the context only where every line of it is in the diff already (chosen after seeing the answers)")
    w = np.where(d, P.RATE / d.sum(), (1 - P.RATE) / (~d).sum()); every = np.ones(len(d), bool); lab = {k: P.panel(q, D) for k, q in R.items()}
    for k, against in (("mixed", "with"), ("mixed", "alone"), ("alone", "with")):
        say(f"  {k} against {against}: panel {pair(lab[k], lab[against], every)}; without labels {pair(free[k], free[against], every)}")
        say(f"      list, riskiest tenth {P.share(P.places(-risk[against]), d, w):.1f}% -> {P.share(P.places(-risk[k]), d, w):.1f}%; {order(risk[k], risk[against], every)}")
    drop = sum(old[ids[j], s]["tokens_in"] - new[ids[j], s]["tokens_in"] for j in np.where(again)[0] for s in SEATS)
    say(f"  tokens saved by it on the 8,400 changes: {100 * drop / all_:.1f}% (diff alone everywhere: {100 * (a - b) / all_:.1f}%)")
    (HERE / "after.log").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
