"""The planned list on WaRF's own stored session records, before any change in WaRF. No model call.

    python prototype.py            # Python 3.14 (imports warf); prototype.log

1 risk computed from the session records with WaRF's own functions gives the measured shares of ../2026-12-26_recheck-1.16
2 the changed lines counted from a patch are the ones the measurement used    3 what the list looks like
4 a range that contains a merge: which commits have to be reviewed"""
import json
import math
import os
import random
import re
import subprocess
import sys
import tempfile
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
os.environ["WARF_HOME"], os.environ["WARF_NO_BROWSER"] = tempfile.mkdtemp(prefix="warf-plan-"), "1"
sys.path.insert(0, str(EXP.parent))
from warf import cli, vcs  # noqa: E402
from warf.calibration import Calibrator, approve_logodds  # noqa: E402
from warf.engine import logodds_tau  # noqa: E402

SETS = {"blender": ("big-blender", "2026-12-20_mos-unmatched", 1000), "krita": ("big-krita", "2026-12-22_mos-krita", 1000),
        "cataclysm": ("big-cataclysm", "2026-12-22_mos-pooled", 1000), "rdb": ("rdb-set", "2026-12-23_shipped-test/rdb", 400),
        "ddb": ("ddb-set", "2026-12-23_shipped-test/ddb", 400), "pp": ("pp-set", "2026-12-23_shipped-test/pp", 400)}
RATE, out = .02, []


def say(s=""):
    out.append(s); print(s, flush=True)


def lines(p):
    return [json.loads(x) for x in Path(p).open(encoding="utf-8") if x.strip()]


# ── the planned functions ─────────────────────────────────────────────────────
def risk(session):
    """tau minus the mean log-odds for APPROVE of the seats that stated a probability; higher = riskier."""
    r = [approve_logodds(p) for p in map(Calibrator._vote_p, session["votes"]) if p is not None]
    return logodds_tau(session["domain"]) - sum(r) / len(r) if r else None


def per_line(x, n):
    """Risk per changed line: the chance of a defect at a rate of 2%, divided by the lines to read."""
    return 1 / (1 + math.exp(-x) * (1 - RATE) / RATE) / (n + 1)


def changed_lines(patch):
    """Added plus removed lines of a unified diff, by the line counts of its hunk headers."""
    n = old = new = 0
    for line in patch.split("\n"):
        if old <= 0 and new <= 0:
            m = re.match(r"@@ -\d+(?:,(\d+))? \+\d+(?:,(\d+))? @@", line)
            if m:
                old, new = (int(g) if g is not None else 1 for g in m.groups())
        elif line.startswith("+"):
            new -= 1; n += 1
        elif line.startswith("-"):
            old -= 1; n += 1
        elif not line.startswith("\\"):
            old -= 1; new -= 1
    return n


def shares(key, defect, weight, budgets=(.05, .10, .20)):
    """Share of the defects within the first budgets of the list, largest key first, ties in random order."""
    g = defaultdict(lambda: [0.0, 0.0])
    for k, d, w in zip(key, defect, weight):
        g[k][0] += w; g[k][1] += d
    W, D, res = sum(weight), sum(defect), []
    for b in budgets:
        seen = got = 0.0
        for k in sorted(g, reverse=True):
            w, d = g[k]
            if seen + w >= b * W:
                got += d * (b * W - seen) / w; break
            seen += w; got += d
        res.append(100 * got / D)
    return res


def main():
    S = {s["artifact"]: s for f in ("new.jsonl", "full.jsonl") for s in lines(EXP / "2026-12-25_jev-1.16" / f)}
    rows = {r["id"]: r for r in lines(EXP / "2026-12-25_jev-1.16" / "rows116.jsonl")}; items = {}
    for p, (d, c, n) in SETS.items():
        for x in [x for x in lines(EXP / d / "items.jsonl") if x["kind"] == "defective"] + lines(EXP / c / "clean_items.jsonl")[:n]:
            items[x["id"]] = {**x, "project": p}
    assert len(S) == len(rows) == 8400 and set(S) == set(rows) <= set(items)
    ids = list(rows); bad = [i for i in ids if rows[i]["defective"]]; x = {i: risk(S[i]) for i in ids}
    n = {i: changed_lines(items[i]["code"].split("\n\n===")[0]) for i in ids}; off = [i for i in ids if n[i] != rows[i]["added"] + rows[i]["removed"]]
    say(f"2. changed lines counted from the stored patches: {len(ids) - len(off)} of {len(ids)} as in the measurement" + (f"; first difference {off[0]}: {n[off[0]]} against {rows[off[0]]['added'] + rows[off[0]]['removed']}" if off else ""))
    m = {i: rows[i]["added"] + rows[i]["removed"] for i in ids}; w = [RATE / len(bad) if rows[i]["defective"] else (1 - RATE) / (len(ids) - len(bad)) for i in ids]; d = [rows[i]["defective"] for i in ids]
    f = lambda z: " / ".join(f"{v:.1f}" for v in z)                                                  # noqa: E731
    say(f"1. risk from the session records: {f(shares([x[i] for i in ids], d, w))}% of the defects in 5 / 10 / 20% of the changes (measured 35.0 / 51.5 / 70.5)")
    say(f"   risk per line:                 {f(shares([per_line(x[i], m[i]) for i in ids], d, [a * m[i] for a, i in zip(w, ids)]))}% in 5 / 10 / 20% of the changed lines (measured 24.0 / 37.4 / 53.8)")

    rng = random.Random(1); R = [i for i in ids if items[i]["project"] == "rdb"]
    pick = rng.sample([i for i in R if rows[i]["defective"]], 4) + rng.sample([i for i in R if not rows[i]["defective"]], 196)
    order = sorted(pick, key=lambda i: -x[i]); rej = [i for i in pick if S[i]["decision"] == "REJECT"]
    say("\n3. 200 RocksDB changes, 4 with a known defect (seed 1, the first and only draw)")
    say("     #   risk  lines  verdict          commit   file")
    for k, i in enumerate(order[:12], 1):
        s = S[i]; say(f"  {k:4d}  {x[i]:+5.2f}  {m[i]:5d}  {s['decision']:<7} {s['confidence']:<7}  {items[i]['commit'][:7]}  {items[i]['file']}" + ("   <- known defect" if rows[i]["defective"] else ""))
    say(f"   the four defects stand at {', '.join(str(order.index(i) + 1) for i in order if rows[i]['defective'])}; REJECT: {len(rej)} changes, {sum(rows[i]['defective'] for i in rej)} of the 4 defects")

    repo = tempfile.mkdtemp(prefix="warf-plan-repo-"); git = lambda *a: subprocess.run(["git", "-C", repo, *a], check=True, capture_output=True, text=True).stdout.strip()  # noqa: E731
    git("init", "-q", "-b", "trunk"); git("config", "user.email", "t@example.invalid"); git("config", "user.name", "t")
    def commit(name, text):                                                                          # noqa: E306
        Path(repo, name).write_text(text, encoding="utf-8"); git("add", "."); git("commit", "-qm", f"change {name}"); return git("rev-parse", "HEAD")
    start = commit("base.cc", "int a;\n"); git("checkout", "-qb", "side"); commit("side.cc", "int b;\n"); git("checkout", "-q", "trunk"); commit("base.cc", "int c;\n")
    git("merge", "-q", "--no-ff", "-m", "merge side", "side")
    files = lambda opt: [f for c in git("rev-list", "--reverse", *opt, f"{start}..HEAD").split() for f, _ in cli._parse_diff(vcs.get_diff(repo, c, 30))]  # noqa: E731
    say(f"\n4. a range with a merge: every commit reviews {files([])}, without merges {files(['--no-merges'])}")
    whole = cli._parse_diff(vcs.get_diff(repo, f"{start}..HEAD", 30))
    say(f"   today, the range in one call: {len(whole)} patches, {sum('Author: ' in p for _, p in whole)} of them with the author line of another commit inside")
    (HERE / "prototype.log").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
