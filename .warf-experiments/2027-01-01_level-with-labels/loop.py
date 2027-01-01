"""The fourth and the fifth note of PLAN.md, the loop: WaRF decides, the habit labels, the next review uses the label. No model call, two minutes.

    py loop.py PYTHON      # loop.log and loop.json. PYTHON: the interpreter WaRF runs on (3.10 or later); this one needs numpy

Control: one history per habit and project also goes through WaRF's own code, with its own log, its own weights and its own label function."""
import json
import math
import os
import subprocess
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP, ROOT = HERE.parent, HERE.parent.parent
ALL, LOG = "every review gets its true label", "as in this repository's log"
HABITS = ("stops", "every REJECT", "stops, defects found later", "every REJECT, defects found later", "the examples of the policy", LOG, ALL)
TIMES, MARKS = 60, (250, 500, 750, 1000)
if sys.argv[1:2] != ["work"]:
    import numpy as np

    import habits as H
    import with_labels as L


def wanted(habit, rej, lev, bad, u, share):
    """Does this review get its true label? For the habit of the log: if the review's own random number u is under the share of its verdict and level."""
    stop = rej and lev == "HIGH"
    return {"stops": stop, "every REJECT": rej, "stops, defects found later": stop or bad, "every REJECT, defects found later": rej or bad,
            "the examples of the policy": lev != "HIGH" if bad else stop, LOG: u < share[("REJECT " if rej else "APPROVE ") + lev], ALL: True}[habit]


def name_of(high, low):
    return "HIGH" if high else "LOW" if low else "MEDIUM"


class Warf:
    """WaRF with its labels so far, one change at a time. Until ten labels of each class ADR 0005, then the rule."""
    def __init__(self, rule):
        self.rule, self.x, self.t, self.n, self.good, self.w, self.old, self.count = rule, np.zeros((3, 1000)), np.zeros((3, 1000)), [0] * 3, [0] * 3, [(0., 1.)] * 3, False, {}

    def omega(self, k):
        return [a / (a + b) for a, b in self.count.setdefault(H.DOMAIN[k], [[1, 1] for _ in range(3)])]

    def order(self, k):
        """The heaviest seat first, as in WaRF."""
        w = self.omega(k); return tuple(sorted(range(3), key=lambda s: -w[s]))

    def fitted(self):
        ok = [min(g, n - g) >= 10 for g, n in zip(self.good, self.n)]; assert len(set(ok)) == 1
        if self.old and ok[0]:
            self.w, self.old = [newton(self.x[s, :self.n[s]], self.t[s, :self.n[s]], self.w[s]) for s in range(3)], False
        return ok[0]

    def review(self, k):
        """(REJECT?, HIGH?, LOW?, seats asked)"""
        r, t, w = R[k], T[k], self.omega(k); m = sum(r) / 3
        if not self.fitted():
            lam = sum(min(max(x, v * LO), v * HI) for x, v in zip(r, w)); return (*level(m, lam, t), self.order(k))
        e = [a + b * x - math.log((g + 1) / (n - g + 1)) for (a, b), x, g, n in zip(self.w, r, self.good, self.n)]
        if self.rule != "TODAY":
            lam = sum(e); rej, high, low = level(m, lam, t)
            if self.rule == "LOWER":
                low = low or abs(lam - t) < L.LN2 or (max(e) >= L.LN2 and min(e) <= -L.LN2); high = high and not low and (lam >= L.A or lam <= L.B)
            return rej, high, low, (0, 1, 2)
        lam, asked = 0., []
        for s in self.order(k):
            lam += e[s]; asked.append(s); own = [e[i] for i in asked]; clash = max(own) >= L.LN2 and min(own) <= -L.LN2
            if not clash and (lam >= L.A or lam <= L.B):
                return lam < 0, True, False, tuple(asked)
        return lam < t, False, clash or abs(lam - t) < L.LN2, tuple(asked)

    def label(self, k, asked):
        self.omega(k); self.old = True
        for s in asked:
            self.x[s, self.n[s]], self.t[s, self.n[s]] = R[k][s], L.y[k]; self.n[s] += 1; self.good[s] += int(L.y[k]); self.count[H.DOMAIN[k]][s][int(H.VOTES[k, s] != (-1 if L.d[k] else 1))] += 1


def level(m, lam, t):
    low = abs(m - t) < L.LN2 or (m < t) != (lam < t); return lam < t, not low and (m >= L.A or m <= L.B), low


def newton(x, t, w):
    """The fit of one seat, started at its last one: a few full Newton steps, and if they do not end, the fit from the start with step halving.
    There is one optimum, WaRF's; `history` checks it."""
    a, b = w
    for _ in range(12):
        p = np.exp(-np.logaddexp(0, -(a + b * x))); g = t - p; ga, gb = g.sum() - a, g @ x - (b - 1)
        if abs(ga) < 1e-9 and abs(gb) < 1e-9:
            return a, b
        v = p * (1 - p); u = v * x; haa, hab, hbb = v.sum() + 1, u.sum(), u @ x + 1; q = haa * hbb - hab * hab; a, b = a + (hbb * ga - hab * gb) / q, b + (haa * gb - hab * ga) / q
    return tuple(L.P.platt(x, t))


if sys.argv[1:2] != ["work"]:
    R, T, LO, HI, SHARE = L.NOW.tolist(), L.tau.tolist(), math.log(.2 / .7), math.log(.8 / .3), {" ".join(k): v for k, v in H.SHARE.items()}; assert H.LOG == LOG


def history(habit, rule, j, i, every=False):
    """One history: what happened in it, and WaRF after 250, 500, 750 and 1,000 reviews on changes that it has not seen."""
    rng = np.random.default_rng([20270102, j, i]); c, b = np.flatnonzero((L.pj == j) & ~L.d), np.flatnonzero((L.pj == j) & L.d)
    own = rng.permutation(np.r_[rng.choice(c, 980, replace=False), rng.choice(b, 20, replace=False)]).tolist(); rest, u = np.setdiff1d(np.r_[c, b], own).tolist(), rng.random(1000).tolist()
    w, stops, first, marks, rows, labels, right = Warf(rule), [0, 0], None, [], [], [0, 0], [0, 0]                    # right: verdicts of all reviews, of the labelled ones
    for at, k in enumerate(own, 1):
        rej, high, low, asked = w.review(k); bad = bool(L.d[k]); stops[bad] += rej and high; rows.append((rej, high, low, asked, w.fitted()))
        right[0] += rej == bad
        if wanted(habit, rej, name_of(high, low), bad, u[at - 1], SHARE):
            w.label(k, asked); labels[bad] += 1; right[1] += rej == bad
        if first is None and w.fitted():
            first = at
        if at in MARKS and not every:
            marks.append([(x[0], x[0] and x[1], not x[0] and x[1]) for x in map(w.review, rest)])
    if w.fitted():
        assert all(np.abs(np.subtract(w.w[s], L.P.platt(w.x[s, :w.n[s]], w.t[s, :w.n[s]]))).max() < 1e-6 for s in range(3))
    return (own, rest, rows + [(*w.review(k), w.fitted()) for k in rest[::25]], u) if every else (rest, np.array(marks, float), stops, first, labels, np.mean([b for _, b in w.w]) if first else None, right)


def many(job):
    """All histories of one habit and rule in one project, added up per change."""
    habit, rule, j = job; seen, q, rows, gaps, apart = np.zeros(L.N), np.zeros((len(MARKS), 3, L.N)), [], [], [np.zeros(L.N), np.zeros((3, L.N))]
    for i in range(TIMES):
        rest, marks, *more = history(habit, rule, j, i); seen[rest] += 1; q[:, :, rest] += marks.transpose(0, 2, 1); rows.append(more); change, bad = marks[-1][:, 0] - H.FREE["rej"][rest], L.d[rest]
        gaps.append(50 * (change[bad].mean() - change[~bad].mean()))                                                  # right verdicts at the end, against WaRF without labels on the same changes
        if more[1]:
            apart[0][rest] += 1; apart[1][:, rest] += marks[-1].T                                                     # the calibrated histories alone
    return seen, q, rows, gaps, apart


# ── WaRF's own code ─────────────────────────────────────────────────────────
def work(job, out):
    """In WaRF's interpreter: the reviews of one history and of some changes after it, with WaRF's own log, weights and label function."""
    home = Path(tempfile.mkdtemp(prefix="warf-loop-")); os.environ["WARF_HOME"] = str(home); sys.path.insert(0, str(ROOT))
    from warf import logger, orchestrator
    job, now, rows = json.loads(Path(job).read_text(encoding="utf-8")), {}, []

    def answer(persona, code, domain, question=None, **kw):
        v = now[question or ""]; return v["vote"], v["reasoning"], v["tokens_in"], v["tokens_out"], kw["provider"], kw["model"]
    orchestrator._call_agent = answer; orchestrator.apply_decay = lambda alpha, beta, weeks: (alpha, beta)      # the history takes no time
    panel, log = home / "panel.json", home / "log.jsonl"; panel.write_bytes(Path(job["panel"]).read_bytes())
    for i, x in enumerate(job["changes"]):
        now.clear(); now.update(x["votes"]); r = orchestrator.run_review(x["code"], x["domain"], panel, verbose=False, input_label="Patch under review (unified diff)", log_path=log, aggregate="logodds")
        rej, lev = r.decision.value == "REJECT", r.confidence.value; rows.append([rej, lev, [v.agent_name for v in r.votes], all(v.calibration == "platt" for v in r.votes)])
        if i < 1000 and wanted(job["habit"], rej, lev, x["truth"] == -1, job["u"][i], job["share"]):
            s = logger.session_dict(r, x["id"]); s["oracle"] = logger.oracle_entry("DEVELOPER", x["truth"], orchestrator.apply_oracle(r, x["truth"], "DEVELOPER", panel, verbose=False))
            with log.open("a", encoding="utf-8") as f:
                f.write(json.dumps(s) + "\n")
    Path(out).write_text(json.dumps(rows), encoding="utf-8")


def warf_itself(python):
    """History 0 of every habit but the last, in the three projects, through WaRF's own code."""
    import replay_labels as C
    change, panels = C.changes(); tmp, jobs = Path(tempfile.mkdtemp(prefix="loop-")), []
    for habit in HABITS[:-1]:
        for j in range(3):
            own, rest, rows, u = history(habit, "TODAY", j, 0, every=True); name = f"{len(jobs)}.json"; jobs.append((habit, rows, name))
            (tmp / name).write_text(json.dumps({"habit": habit, "u": u, "share": SHARE, "panel": panels[j], "changes": [change(k) for k in own + rest[::25]]}), encoding="utf-8")
    with ThreadPoolExecutor(8) as ex:
        assert set(ex.map(lambda x: subprocess.run([python, "-B", __file__, "work", str(tmp / x[2]), str(tmp / ("out" + x[2]))]).returncode, jobs)) == {0}
    total = wrong = early = calibrated = 0
    for habit, rows, name in jobs:
        got = json.loads((tmp / ("out" + name)).read_text(encoding="utf-8")); assert len(got) == len(rows)
        mine = [[bool(a), name_of(h, lo), [L.P.SEATS[s] for s in asked], fit] for a, h, lo, asked, fit in rows]
        total += len(got); wrong += sum(a != b for a, b in zip(mine, got)); early += sum(len(x[2]) < 3 for x in got); calibrated += sum(x[3] for x in got)
    return len(jobs), total, wrong, early, calibrated


def share(a, seen, group):
    return a[group].sum() / seen[group].sum()


def main(python):
    jobs, res, mend = [(h, n, j) for h in HABITS for n in ("TODAY", "NEW", "LOWER") for j in range(3)], {}, {}
    H.start(H.votes())
    with ProcessPoolExecutor(8, initializer=H.start, initargs=(H.VOTES,)) as ex:
        got = dict(zip(jobs, ex.map(many, jobs)))
    L.say(f"1,000 reviews with 20 defects, {TIMES} histories in each of three projects; measured after 250, 500, 750 and 1,000 reviews on changes that the history does not hold")
    for h in HABITS:
        for n in ("TODAY", "NEW", "LOWER"):
            seen, q = sum(got[h, n, j][0] for j in range(3)), sum(got[h, n, j][1] for j in range(3)); rows = [x for j in range(3) for x in got[h, n, j][2]]; use = seen[None, :]
            x = [{k: float(v[0]) for k, v in L.measure(dict(zip(("rej", "rh", "ah"), m / np.maximum(seen, 1))), use).items()} for m in q]; free = {k: float(v[0]) for k, v in L.measure(H.FREE, use).items()}
            stops, labels, first = np.mean([r[0] for r in rows], 0), np.mean([r[2] for r in rows], 0), [r[1] for r in rows if r[1]]; slopes = [r[3] for r in rows if r[3] is not None]
            if n == "TODAY":
                L.say(f"\n{h}\n  without labels: right verdicts {free['verdicts']:.1f}%, REJECT for {100 * share(H.FREE['rej'] * seen, seen, L.d):.0f}% of the defects and {100 * share(H.FREE['rej'] * seen, seen, ~L.d):.0f}% of the clean changes, HIGH {free['high']:.0f}%, {free['right']:.0f}% right; of the next 1,000 it stops {free['stop defects'] + free['stop clean']:.0f}, {free['stop defects']:.1f} of them defects")
            mend[h, n] = x[-1]["verdicts"] >= free["verdicts"] - .2; res[f"{h}, {n}"] = {"marks": x, "without labels": free, "stops in the history": stops.tolist(), "labels": labels.tolist(), "calibrated": len(first) / len(rows), "first": float(np.mean(first)) if first else None, "slope": float(np.mean(slopes)) if slopes else None}
            gap = np.concatenate([got[h, n, j][3] for j in range(3)]); right = np.sum([r[4] for r in rows], 0); own, alone = sum(got[h, n, j][4][0] for j in range(3)), sum(got[h, n, j][4][1] for j in range(3))
            assert abs(gap.mean() - (x[-1]["verdicts"] - free["verdicts"])) < 1e-9; y = L.measure(dict(zip(("rej", "rh", "ah"), alone / np.maximum(own, 1))), own[None, :]) if first else None
            more = {"against without labels": [gap.mean(), gap.std(ddof=1) / len(gap) ** .5], "REJECT of the defects, of the clean": [share(q[-1][0], seen, L.d), share(q[-1][0], seen, ~L.d)], "right of all, of the labelled": [right[0] / len(rows) / 1000, right[1] / max(labels.sum() * len(rows), 1)],
                    "calibrated alone": {k: float(v[0]) for k, v in y.items()} if first else None}; res[f"{h}, {n}"].update(more)
            L.say(f"  {n:6s} right verdicts " + ", ".join(f"{v['verdicts']:.1f}" for v in x) + f"%; at the end HIGH {x[-1]['high']:.0f}%, " + (f"{x[-1]['right']:.0f}% right" if x[-1]["high"] >= .05 else "never") + f"; of the next 1,000 it stops {x[-1]['stop defects'] + x[-1]['stop clean']:.0f}, {x[-1]['stop defects']:.1f} of them defects"
                  f" | in the history {stops.sum():.0f} stops, {stops[1]:.1f} defects; labels: {labels[1]:.0f} defects, {labels[0]:.0f} clean; " + (f"calibrated in {100 * len(first) / len(rows):.0f}%, after {np.mean(first):.0f} reviews; slope at the end {np.mean(slopes):.2f}" if first else "never calibrated"))
            L.say(f"         at the end {gap.mean():+.1f} ± {more['against without labels'][1]:.1f} points against without labels; REJECT for {100 * more['REJECT of the defects, of the clean'][0]:.0f}% of the defects and {100 * more['REJECT of the defects, of the clean'][1]:.0f}% of the clean changes"
                  + (f"; the calibrated histories alone: right verdicts {y['verdicts'][0]:.1f}%, {y['stop defects'][0] + y['stop clean'][0]:.0f} stops, {y['stop defects'][0]:.1f} defects" if first else "")
                  + f" | in the history right verdicts for {100 * more['right of all, of the labelled'][0]:.0f}% of all reviews, {100 * more['right of all, of the labelled'][1]:.0f}% of the labelled ones")
    L.say("\nDoes WaRF repair itself within 1,000 reviews (right verdicts at most 0.2 points fewer than without labels)?")
    for n in ("TODAY", "NEW", "LOWER"):
        L.say(f"  {n:6s} " + "; ".join(f"{h}: {'yes' if mend[h, n] else 'NO'}" for h in HABITS))
    count, total, wrong, early, fit = warf_itself(python); L.say(f"\nWaRF's own code on {count} of these histories: {total} reviews, {fit} of them calibrated, {early} with an early stop; different verdict, level, seats, order of the seats or calibration: {wrong}")
    (HERE / "loop.log").write_bytes(("\n".join(L.out) + "\n").encode("utf-8")); (HERE / "loop.json").write_text(json.dumps(res, indent=1), encoding="utf-8"); assert wrong == 0


if __name__ == "__main__":
    work(*sys.argv[2:]) if sys.argv[1:2] == ["work"] else main(*sys.argv[1:])
