"""What the change built into WaRF does with the 8,400 measured changes (README.md, "Built"). Stored inputs and answers only, no call.

Each file is rebuilt as far as its diff and its stored function text show it. WaRF as it was before the change (BEFORE) must turn the rebuilt
file into exactly the stored input. Then the code of this checkout runs on the same file, and the stored answers say how the panel judges.

    py built.py        # Python 3.9 with numpy; built.log"""
import collections
import math
import re
import subprocess
import sys
import types
from concurrent.futures import ProcessPoolExecutor

import numpy as np

import power_alone as P
import score_alone as S

ROOT, BEFORE, HUNK = P.HERE.parent.parent, "6eb446c", re.compile(r"@@ -\d+(?:,\d+)? \+(\d+)")
sys.path.insert(0, str(ROOT))
import warf.context_extractor as NEW  # noqa: E402
OLD = types.ModuleType("before")
exec(subprocess.run(["git", "-C", str(ROOT), "show", f"{BEFORE}:warf/context_extractor.py"], check=True, capture_output=True).stdout.decode("utf-8"), OLD.__dict__)
out = []


def say(s=""):
    out.append(s); print(s, flush=True)


def shown(patch):
    """The lines of the new file that the diff shows, by number, and the numbers of the added ones."""
    known, added, n = {}, [], None
    for l in patch.split("\n"):
        m = HUNK.match(l)
        if m:
            n = int(m[1])
        elif n is not None and l[:1] in ("+", " "):
            known[n] = l[1:]; added += [n] * (l[0] == "+"); n += 1
    return known, added


def is_start(line):
    return any(p.match(line) for p in OLD._FUNC_STARTS)


def ends(L, i):
    """Where the function that starts at L[i] can end: as the extractor finds it, else before the next one or at the end of the text."""
    depth, started, cap = 0, False, i + OLD._MAX_FUNC_LINES
    for j in range(i, min(cap, len(L))):
        depth += L[j].count("{") - L[j].count("}"); started |= depth > 0
        if started and depth <= 0 or j == cap - 1:
            first = [j]; break
    else:
        first = []
    fits = lambda j: j == len(L) - 1 or j + 2 < len(L) and not L[j + 1] and is_start(L[j + 2])  # noqa: E731
    return [j for j in first if fits(j)] + [j for j in range(len(L) - 1, i - 1, -1) if fits(j) and j not in first]


def starts(f, have, added, last):
    """The line numbers at which the function text f can start, those with the most lines in common with the known ones first."""
    top = [n for n in have if n - 1 not in have]; C = {n for n, l in have.items() if l == f[0]} | {h - k for h in top for k in range(1, OLD._MAX_SCAN_BACK)}
    C = [s for s in C if s > last and any(s <= c < s + OLD._MAX_SCAN_BACK for c in added) and all(have.get(s + k, l) == l for k, l in enumerate(f))]
    return sorted(C, key=lambda s: (-sum(s + k in have for k in range(len(f))), -s))[:4]


def rebuild(item):
    """(id, whether the old code gives the stored input, whether the new code gives the diff alone, lines of the functions the diff does not show)."""
    code, name = item["code"], item["file"]; patch, _, rest = code.partition(P.SEP); L = rest.split("\n", 1)[1][1:-1].split("\n")
    known, added = shown(patch); left = [60]

    def run(module, lines):
        module._get_file_at_commit = lambda *a: "\n".join(lines) + "\n"
        return module.enrich_patch("", "", name, patch)

    def go(i, have, last):
        """Place the function that starts at L[i], then the rest: the file's lines, once the old code turns them into the stored input."""
        if i >= len(L):
            left[0] -= 1; lines = [have.get(n, "") for n in range(1, max(have) + 1)]
            return lines if run(OLD, lines) == code else None
        for j in ends(L, i):
            f = L[i:j + 1]
            for s in starts(f, have, added, last):
                r = go(j + 2, {**have, **{s + k: l for k, l in enumerate(f)}}, s)
                if r or left[0] <= 0:
                    return r
        return None
    lines = go(len(L), known, 0) or go(0, known, 0)                     # the diff's own lines are enough where it shows every function
    if lines is None:
        return item["id"], False, None, None
    new = run(NEW, lines); assert new in (patch, code)
    return item["id"], True, new == patch, sum(bool(l.strip()) and n not in known for n, l in enumerate(lines, 1))


def carry(old, new, D):
    """P.panel, but calibrated on the answers `old` and applied to the answers `new`: labels given before the change."""
    m = -D["tau"].copy()
    for j in range(6):
        for k in range(10):
            here = D["pj"] == j; tr, te = here & (D["fold"] != k), here & (D["fold"] == k); y = D["y"][tr]
            for s in range(3):
                a, b = P.platt(old[tr, s], y); m[te] += a + b * new[te, s] - math.log((y.sum() + 1) / (len(y) - y.sum() + 1))
    return m


def main():
    rows = {r["id"]: r for r in P.lines(P.OLD / "rows116.jsonl")}; ids = list(rows); D = P.data(); d = D["y"] == 0
    items = {x["id"]: x for a, c in P.SRC.values() for f in (P.EXP / a / "items.jsonl", P.EXP / c / "clean_items.jsonl") for x in P.lines(f)}
    todo = [{k: items[i][k] for k in ("id", "file", "code")} for i in ids if P.SEP in items[i]["code"]]
    with ProcessPoolExecutor(8) as ex:
        got = {r[0]: r[1:] for r in ex.map(rebuild, todo, chunksize=40)}
    kind = {i: S.what_it_adds(items[i]["code"]) for i in ids}; ok = [i for i in got if got[i][0]]
    say(f"{len(todo):,} of {len(ids):,} changes carry function text; for {len(ok):,} of them WaRF before the change ({BEFORE}) gives exactly the stored input")
    assert all(kind[i] == "adds" for i in got if not got[i][0])
    say(f"  the other {len(got) - len(ok)} have a line in it that stands nowhere in the diff, so the new code keeps it whatever the rest of the file is")
    table = collections.Counter((kind[i], got[i][1]) for i in ok)
    say(f"  text only repeats lines of the diff: dropped by the new code in {table['repeats', True]:,}, kept in {table['repeats', False]:,}")
    say(f"  text adds lines: dropped in {table['adds', True]:,}, kept in {table['adds', False]:,}")
    say(f"  lines of the dropped texts that the diff does not show at their place: {sum(got[i][2] for i in ok if got[i][1])}")
    few = [got[i][2] for i in ok if kind[i] == "repeats" and not got[i][1]]
    say(f"  in each of the {len(few)} kept though they only repeat, the diff shows {min(few)} to {max(few)} lines elsewhere but not at their place")

    N = {x["id"]: x for x in P.lines(P.HERE / "rows_alone.jsonl")}; a, b = (np.array([[r[i]["r"][s] for s in P.SEATS] for i in ids]) for r in (rows, N))
    drop = np.array([bool(got.get(i, (0, 0))[1]) for i in ids]); R = {"before": a, "built": np.where(drop[:, None], b, a)}
    w = np.where(d, P.RATE / d.sum(), (1 - P.RATE) / (~d).sum()); lab = {k: P.panel(r, D) for k, r in R.items()}; lab["labels from before"] = carry(a, R["built"], D)
    assert np.abs(carry(a, a, D) - lab["before"]).max() < 1e-9
    free = {k: np.clip(r, *S.CAP).sum(1) - D["tau"] for k, r in R.items()}

    def pair(x, y):
        x, y = ((m < 0) == d for m in (x, y)); u, v, n = int((x & ~y).sum()), int((y & ~x).sum()), len(d); g, h = 100 * (u - v) / n, 196 * np.sqrt(u + v - (u - v) ** 2 / n) / n
        return f"{100 * y.mean():.2f}% -> {100 * x.mean():.2f}%  {g:+.2f} [{g - h:+.2f}, {g + h:+.2f}]"
    say(f"\nStored answers under the new code, which drops the text in {drop.sum():,} changes")
    say(f"  panel with labels {pair(lab['built'], lab['before'])}")
    say(f"  the same, calibrated on answers from before the change {pair(lab['labels from before'], lab['before'])}")
    say(f"  panel without labels {pair(free['built'], free['before'])}")
    tenth = {k: P.share(P.places(r.mean(1) - D["tau"]), d, w) for k, r in R.items()}
    say(f"  list, defects in the riskiest tenth {tenth['before']:.1f}% -> {tenth['built']:.1f}%")
    votes = lambda files: {(s["artifact"], v["agent"]): v["tokens_in"] for f in files for s in P.lines(f) for v in s["votes"]}  # noqa: E731
    was, now = votes([P.OLD / "new.jsonl", P.OLD / "full.jsonl"]), votes([P.HERE / "new.jsonl"])
    say(f"  tokens sent: {100 * sum(was[ids[k], s] - now[ids[k], s] for k in np.where(drop)[0] for s in P.SEATS) / sum(was.values()):.1f}% less")
    (P.HERE / "built.log").write_bytes(("\n".join(out) + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
