"""Mining for the large test (README.md): ../rdb-set/build_rdb.py's rules and helpers pointed at one project, as
../pp-set/build_pp.py pointed them at PPSSPP, with this test's cutoff, seed and cap. Git only, no model calls.

    python mine.py probe <name>        # README "Projects" 3: counts and the yield probe on the first 200 fixes
    python mine.py candidates <name>   # the set's candidates: ../big-<name>/candidates_stream.jsonl as found,
                                       # then candidates.jsonl, fix_commits.txt, build.log"""
import json
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP / "rdb-set"))
import build_rdb as B  # noqa: E402

PROJECTS = {   # shortlist order of README.md; vendored code is fixed upstream, not by a change to it
    "godot": ("godot", "origin/master", ("thirdparty/",)),
    "openrct2": ("openrct2", "origin/develop", ("src/thirdparty/",)),
    "musescore": ("musescore", "origin/main", ("thirdparty/", "src/framework/third_party/")),
    "kicad": ("kicad", "origin/master", ("thirdparty/",)),
    "freecad": ("freecad", "origin/main", ("src/3rdParty/",)),
    "cataclysm": ("cataclysm", "origin/master", ("src/third-party/",)),
    "opencv": ("opencv", "origin/5.x", ("3rdparty/",)),
    "blender": ("blender", "origin/main", ("extern/",)),
    # README amendment 2026-11-19: the list continues with these, in this order
    "clickhouse": ("clickhouse", "origin/master", ("contrib/",)),
    "mame": ("mame", "origin/master", ("3rdparty/",)),
    "krita": ("krita", "origin/master", ("3rdparty/",)),
    "wesnoth": ("wesnoth", "origin/master", ("src/modules/",)),
}
CUTOFF, SEED, N_MAX, PROBE_FIXES = "2025-11-19", 20261119, 4000, 200


def configure(name):
    folder, ref, vendored = PROJECTS[name]
    B.REPO = Path(r"C:\workdir\warf\repos") / folder
    B.GD = str(B.REPO / ".git")
    B.BASE = {"git_dir": B.GD, "worktree": str(B.REPO)}
    B.REF, B.CUTOFF, B.N_DEFECT = ref, CUTOFF, N_MAX
    if name == "krita":   # README 2026-11-19, project chosen: vendored code sits in any 3rdparty* folder, also nested
        return lambda path: any(part.startswith("3rdparty") for part in path.split("/")[:-1])
    return lambda path: path.startswith(vendored)


def info_robust(sha):
    """../rdb-set/build_rdb.py's info() (date, subject), unchanged when the commit has a subject. A commit with an
    empty subject makes git print only the date and a tab, which .strip() removes, and info() then fails to unpack
    (Blender has such a commit, 2026-11-19): its subject is "" here."""
    text = B.git(B.GD, "show", "-s", "--format=%ad%x09%s", "--date=short", sha).strip()
    d, _, s = text.partition("\t")
    return d, s


def use_batched_blame():
    """For the sets' mining (README 2026-11-19): blamed_batched in place of build_rdb's per-line blamed(), after
    `mine.py check_blame` showed both give the same result; and info_robust in place of info()."""
    B.blamed = blamed_batched
    B.info = info_robust


def fixes_in_order():
    git, GD, REF = B.git, B.GD, B.REF
    # split on "\n" only: a subject may hold a character str.splitlines() splits on (MuseScore has one)
    fixes = [r.split("\t", 2) for r in git(GD, "log", REF, "--no-merges", "--format=%H%x09%ad%x09%s",
                                           "--date=short").split("\n") if r.count("\t") >= 2]
    fixes = [(h, d, s) for h, d, s in fixes if B.BUG.search(s) and not s.startswith("Revert")]
    reverted = set(B.re.findall(r"This reverts commit ([0-9a-f]{40})", git(GD, "log", REF, "--format=%B")))
    random.Random(SEED).shuffle(fixes)
    return fixes, reverted


def defects(excluded, sink=None, max_fixes=None):
    """../pp-set/build_pp.py's defects(), with this test's seed and cap; stops after max_fixes visited if given."""
    git, GD = B.git, B.GD
    fixes, reverted = fixes_in_order()
    B.say(f"{len(fixes)} fix commits on {B.REF}")
    out, seen, visited = [], set(), 0
    for fix, fdate, fsubj in fixes:
        if len(out) >= B.N_DEFECT or (max_fixes is not None and visited >= max_fixes):
            break
        visited += 1
        files = git(GD, "show", "--format=", "--name-only", fix).split()
        if len(files) > 5 or fix in reverted:
            continue
        for path in [f for f in files if f.endswith(B.CPP) and not excluded(f)]:
            try:
                hits = B.blamed(fix, path)
            except RuntimeError:
                continue
            for sha, lines in sorted(hits.items(), key=lambda kv: -len(kv[1])):
                if sha in seen or sha in reverted:
                    continue
                cdate, csubj = B.info(sha)
                days = B.day(fdate) - B.day(cdate)
                if (not 0 <= days <= 180 or cdate >= B.CUTOFF or csubj.startswith(("Revert", "Merge"))
                        or B.is_merge(sha)):
                    continue
                try:
                    code, domain, context, enrich_error = B.prepare({**B.BASE, "sha": sha}, path)
                except Exception:                     # noqa: BLE001  (the file is not in that commit's diff)
                    continue
                if len(code) > B.MAX_CHARS:
                    continue
                seen.add(sha)
                out.append({"base": f"{sha[:7]}:{Path(path).name}", "commit": sha, "date": cdate, "subject": csubj,
                            "file": path, "domain": domain, "context": context, "enrich_error": enrich_error,
                            "blamed_lines": lines, "fix": fix, "fix_days": days, "fix_subject": fsubj,
                            "fix_diff": git(GD, "show", "-U5", "--format=%H%n%ad%n%s%n%n%b", "--date=short",
                                            fix, "--", path),
                            "code": code})
                if sink is not None:
                    sink.write(json.dumps(out[-1], ensure_ascii=False) + "\n"); sink.flush()
                if len(out) % 50 == 0:
                    B.say(f"  {len(out)} candidates after {visited} fixes")
                break
    B.say(f"defective candidates {len(out)} from {visited} fixes visited")
    return out, {h for h, _, _ in fixes}, visited


_ORIGINAL_BLAMED = B.blamed


def blamed_batched(fix, path):
    """../rdb-set/build_rdb.py's blamed() with one `git blame` for all the fix's deleted non-cosmetic lines of path
    (one -L range per run of consecutive lines) instead of one per line. The diff is parsed exactly as there; the
    blame of a line does not depend on which other lines are asked with it (checked by `mine.py check_blame`)."""
    diff = B.git(B.GD, "diff", "-w", "-U0", "--no-color", f"{fix}^", fix, "--", path)
    lines, old = [], None
    for ln in diff.splitlines():
        m = B.re.match(r"@@ -(\d+)(?:,(\d+))? \+", ln)
        if m:
            old = int(m.group(1)); continue
        if old is None or ln.startswith(("---", "+++")):
            continue
        if ln.startswith("-"):
            if not B.cosmetic(ln[1:]):
                lines.append(old)
            old += 1
    if not lines:
        return {}
    ranges, start, prev = [], lines[0], lines[0]
    for n in lines[1:]:
        if n == prev + 1:
            prev = n; continue
        ranges.append((start, prev)); start = prev = n
    ranges.append((start, prev))
    args = ["blame", "-l", "-s", "-w"]
    for a, b in ranges:
        args += ["-L", f"{a},{b}"]
    raw = B.git(B.GD, *args, f"{fix}^", "--", path)
    # git prints the asked lines in order, one row each, the commit first (a boundary row: ^ + 39 characters).
    # Rows are matched to the asked lines by position; where a row's line number can be read without doubt (no file
    # name column) it must agree. Anything unexpected falls back to the per-line original.
    rows = [r for r in raw.split("\n") if B.re.match(r"\^?[0-9a-f]{39,40} ", r)]
    if len(rows) != len(lines):
        return _ORIGINAL_BLAMED(fix, path)
    out = {}
    for n, row in zip(lines, rows):
        m = B.re.match(r"\^?[0-9a-f]{39,40} +(\d+)\) ", row)
        if m and int(m.group(1)) != n:
            return _ORIGINAL_BLAMED(fix, path)
        token = row.split(" ", 1)[0]
        if not token.startswith("^"):                  # a boundary commit is not an introducer
            out.setdefault(token, []).append(n)
    return out


def check_blame(name, n=300):
    """blamed_batched must return the original blamed()'s result on every C++ path of the first n fixes."""
    excluded = configure(name)
    fixes, reverted = fixes_in_order()
    compared = 0
    for fix, _, _ in fixes[:n]:
        files = B.git(B.GD, "show", "--format=", "--name-only", fix).split()
        if len(files) > 5 or fix in reverted:
            continue
        for path in [f for f in files if f.endswith(B.CPP) and not excluded(f)]:
            try:
                a = _ORIGINAL_BLAMED(fix, path)
            except RuntimeError as e:
                a = ("error", str(e)[:40])
            try:
                b = blamed_batched(fix, path)
            except RuntimeError as e:
                b = ("error", str(e)[:40])
            compared += 1
            if (a if isinstance(a, tuple) else {k: sorted(v) for k, v in a.items()}) != \
                    (b if isinstance(b, tuple) else {k: sorted(v) for k, v in b.items()}):
                print(f"DIFFERENT: {fix} {path}: {a} vs {b}")
                raise SystemExit(1)
    print(f"{name}: blamed_batched equals blamed on all {compared} (fix, C++ path) pairs of the first {n} fixes")


def _fix_options(fix, fdate, fsubj, reverted, excluded):
    """Everything defects() decides about one fix that does not depend on earlier fixes: per C++ path, the blamed
    commits in defects()'s order (most blamed lines first), each with None if a fixed rule rejects it, else its
    record. The rules that depend on earlier fixes (a commit already taken, the cap) are applied in fix order by
    defects_parallel."""
    git, GD = B.git, B.GD
    files = git(GD, "show", "--format=", "--name-only", fix).split()
    if len(files) > 5 or fix in reverted:
        return []
    paths = []
    for path in [f for f in files if f.endswith(B.CPP) and not excluded(f)]:
        try:
            hits = B.blamed(fix, path)
        except RuntimeError:
            continue
        opts = []
        for sha, lines in sorted(hits.items(), key=lambda kv: -len(kv[1])):
            if sha in reverted:
                continue
            cdate, csubj = B.info(sha)
            days = B.day(fdate) - B.day(cdate)
            if (not 0 <= days <= 180 or cdate >= B.CUTOFF or csubj.startswith(("Revert", "Merge"))
                    or B.is_merge(sha)):
                continue
            try:
                code, domain, context, enrich_error = B.prepare({**B.BASE, "sha": sha}, path)
            except Exception:                     # noqa: BLE001  (the file is not in that commit's diff)
                continue
            if len(code) > B.MAX_CHARS:
                continue
            opts.append((sha, {"base": f"{sha[:7]}:{Path(path).name}", "commit": sha, "date": cdate, "subject": csubj,
                               "file": path, "domain": domain, "context": context, "enrich_error": enrich_error,
                               "blamed_lines": lines, "fix": fix, "fix_days": days, "fix_subject": fsubj,
                               "fix_diff": git(GD, "show", "-U5", "--format=%H%n%ad%n%s%n%n%b", "--date=short",
                                               fix, "--", path),
                               "code": code}))
        paths.append(opts)
    return paths


def defects_parallel(excluded, sink=None, max_fixes=None, workers=8, window=512):
    """defects() with the per-fix work done by `workers` threads, `window` fixes ahead; candidates are accepted in
    the seeded fix order with the same rules, so the list is defects()'s (checked by `mine.py check`)."""
    from concurrent.futures import ThreadPoolExecutor
    all_fixes, reverted = fixes_in_order()
    B.say(f"{len(all_fixes)} fix commits on {B.REF}")
    fixes = all_fixes[:max_fixes] if max_fixes is not None else all_fixes
    out, seen, visited = [], set(), 0
    with ThreadPoolExecutor(workers) as ex:
        pending = {}
        nxt = 0
        while visited < len(fixes) and len(out) < B.N_DEFECT:
            while nxt < len(fixes) and nxt < visited + window:
                fix, fdate, fsubj = fixes[nxt]
                pending[nxt] = ex.submit(_fix_options, fix, fdate, fsubj, reverted, excluded); nxt += 1
            paths = pending.pop(visited).result()
            visited += 1
            for opts in paths:
                for sha, rec in opts:
                    if sha in seen:
                        continue
                    seen.add(sha); out.append(rec)
                    if sink is not None:
                        sink.write(json.dumps(rec, ensure_ascii=False) + "\n"); sink.flush()
                    if len(out) % 50 == 0:
                        B.say(f"  {len(out)} candidates after {visited} fixes")
                    break                      # one candidate per path; the cap is checked per fix, as defects()
        for f in pending.values():
            f.cancel()
    B.say(f"defective candidates {len(out)} from {visited} fixes visited")
    return out, {h for h, _, _ in all_fixes}, visited


def check(name, n=150):
    """The parallel miner must give defects()'s list exactly, on the first n fixes of the seeded order."""
    excluded = configure(name)
    seq, _, _ = defects(excluded, max_fixes=n)
    par, _, _ = defects_parallel(excluded, max_fixes=n)
    same = [json.dumps(a, sort_keys=True) for a in seq] == [json.dumps(b, sort_keys=True) for b in par]
    print(f"{name}: first {n} fixes: sequential {len(seq)} candidates, parallel {len(par)}; identical: {same}")
    if not same:
        raise SystemExit(1)


def probe(name):
    excluded = configure(name)
    fixes, _ = fixes_in_order()
    before = sum(1 for _, d, _ in fixes if d < CUTOFF)
    cpp = len(B.git(B.GD, "log", B.REF, "--no-merges", f"--until={CUTOFF}", "--format=%H", "--",
                    *[f"*{e}" for e in B.CPP]).split())
    out, _, visited = defects(excluded, max_fixes=PROBE_FIXES)
    rate = len(out) / visited
    qualifies = before * rate >= 3500 and cpp >= 30000
    line = (f"{name}: {before} fix commits before the cutoff ({len(fixes)} in all); {cpp} non-merge commits touching "
            f"C++ files before the cutoff; probe: {len(out)} candidates from the first {visited} fixes = {rate:.3f} per "
            f"fix; fixes x rate = {before * rate:.0f} -> {'QUALIFIES' if qualifies else 'does not qualify'}")
    with (HERE / "probe.log").open("a", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


def candidates(name):
    excluded = configure(name)
    use_batched_blame()
    folder = EXP / f"big-{name}"
    folder.mkdir(exist_ok=True)
    with (folder / "candidates_stream.jsonl").open("w", encoding="utf-8") as sink:
        d, fix_shas, _ = defects_parallel(excluded, sink=sink)      # = defects() (mine.py check)
    with (folder / "candidates.jsonl").open("w", encoding="utf-8") as f:
        for r in d:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    (folder / "fix_commits.txt").write_text("\n".join(sorted(fix_shas)) + "\n", encoding="utf-8")
    (folder / "build.log").write_text("\n".join(B.log) + "\n", encoding="utf-8")


if __name__ == "__main__":
    {"probe": probe, "candidates": candidates, "check": check, "check_blame": check_blame}[sys.argv[1]](sys.argv[2])
