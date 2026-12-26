"""Clean changes for the MOS-unmatched test (README.md "The set" and the amendment of 2026-12-20). Git only.

A (commit, C++ file) pair of Blender is clean when no fix by the defect rule (../big-test/mine.py: BUG subject, not
a revert, at most 5 files, not reverted) made 0..180 days after it blames any of its added lines (blamed_batched of
the fix's deleted non-cosmetic lines in the fix's parent), following the file's renames within the window.

    python screen.py pin          # REF: newest first-parent commit of origin/main whose fix list is fix_commits.txt
    python screen.py controls     # C1 and C2 (with the byte-for-byte input check); writes controls_git.log/.json
    python screen.py draw N       # seeded draw until N clean; clean_items.jsonl, screened.jsonl (resumes)
"""
import json
import os
import random
import re
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP / "big-test"))
import mine  # noqa: E402  (configures ../rdb-set/build_rdb.py)
from warf.context_extractor import _SEPARATOR  # noqa: E402
os.environ["WARF_HOME"] = tempfile.mkdtemp(prefix="warf-mos-")   # never the repository's .warf/
B = mine.B
BL = EXP / "big-blender"
SEED, WINDOW = 20261220, 180
log = []


def say(s=""):
    log.append(s); print(s, flush=True)


def setup():
    excluded = mine.configure("blender")
    mine.use_batched_blame()
    ref_file = HERE / "ref.txt"
    if ref_file.exists():
        B.REF = ref_file.read_text(encoding="utf-8").split()[0]
    return excluded


def fix_set(ref):
    rows = B.git(B.GD, "log", ref, "--no-merges", "--format=%H%x09%ad%x09%s", "--date=short").split("\n")
    return {r.split("\t", 2)[0] for r in rows if r.count("\t") >= 2
            and B.BUG.search(r.split("\t", 2)[2]) and not r.split("\t", 2)[2].startswith("Revert")}


def pin(_=None):
    setup()
    target = set((BL / "fix_commits.txt").read_text(encoding="utf-8").split())
    chain = B.git(B.GD, "rev-list", "--first-parent", "--since=2026-11-10", "--until=2026-11-28",
                  "origin/main").split()[::-1]                       # oldest first
    say(f"target {len(target)} fixes; {len(chain)} first-parent commits 2026-11-10..28")
    lo, hi, best = 0, len(chain) - 1, None                          # last commit whose fixes are within the target
    while lo <= hi:
        mid = (lo + hi) // 2
        s = fix_set(chain[mid])
        say(f"  {chain[mid][:10]} {B.git(B.GD, 'show', '-s', '--format=%cI', chain[mid]).strip()}: {len(s)} fixes, "
            f"subset {s <= target}")
        if s <= target:
            best, lo = (chain[mid], len(s)), mid + 1
        else:
            hi = mid - 1
    if best is None or best[1] != len(target) or fix_set(best[0]) != target:
        say(f"NO PIN: best {best}"); raise SystemExit(1)
    (HERE / "ref.txt").write_text(best[0] + "\n", encoding="utf-8")
    say(f"REF {best[0]}: its fix list equals fix_commits.txt ({len(target)})")
    (HERE / "pin.log").write_text("\n".join(log) + "\n", encoding="utf-8")


def fix_files(fixes):
    """{fix: [files]} from one `git log --no-walk --name-only` pass over the fixes."""
    proc = subprocess.run(["git", "--git-dir", B.GD, "-c", "core.quotePath=false", "log", "--no-walk=unsorted",
                           "--stdin", "--name-only", "--format=%x01%H"], input="\n".join(fixes).encode(),
                          capture_output=True, check=True)
    out, cur = {}, None
    for ln in proc.stdout.decode("utf-8", "replace").replace("\r\n", "\n").split("\n"):
        if ln.startswith("\x01"):
            cur = ln[1:]; out[cur] = []
        elif ln.strip() and cur:
            out[cur] += ln.split()      # whitespace split, as _fix_options splits `git show --name-only`
    return out


def renames():
    raw = B.git(B.GD, "log", B.REF, "--no-merges", "-M", "--diff-filter=R", "--name-status", "--date=short",
                "--format=%x01%ad", "--", *[f"*{e}" for e in B.CPP])
    out, cur = {}, None
    for ln in raw.split("\n"):
        if ln.startswith("\x01"):
            cur = ln[1:]; continue
        p = ln.split("\t")
        if len(p) == 3 and p[0].startswith("R"):
            out.setdefault(p[1], []).append((cur, p[2]))
    return out


class Screen:
    def __init__(self, excluded):
        self.excluded = excluded
        fixes, self.reverted = mine.fixes_in_order()
        files = fix_files([h for h, _, _ in fixes])
        sample = random.Random(SEED).sample(fixes, 200)
        for h, _, _ in sample:   # the miner's own call must agree with the one-pass index
            assert B.git(B.GD, "show", "--format=", "--name-only", h).split() == files[h], h
        self.by_path = {}
        for h, d, _ in fixes:
            if len(files[h]) > 5 or h in self.reverted:
                continue
            for p in files[h]:
                if p.endswith(B.CPP) and not excluded(p):
                    self.by_path.setdefault(p, []).append((d, h))
        self.ren = renames()
        say(f"REF {B.REF}: {len(fixes)} fixes ({len(self.reverted)} reverted commits); fix index over "
            f"{len(self.by_path)} C++ paths, checked on 200 fixes; {sum(map(len, self.ren.values()))} C++ renames")

    def relevant(self, path, cdate):
        lo = B.day(cdate)
        names, grew = {path}, True
        while grew:
            grew = False
            for p in list(names):
                for rdate, new in self.ren.get(p, []):
                    if lo <= B.day(rdate) <= lo + WINDOW and new not in names:
                        names.add(new); grew = True
        return sorted({(h, p) for p in names for d, h in self.by_path.get(p, []) if 0 <= B.day(d) - lo <= WINDOW})

    def blamed_by(self, sha, path, cdate):
        for fix, p in self.relevant(path, cdate):
            try:
                hits = B.blamed(fix, p)
            except RuntimeError:
                continue
            if sha in hits:
                return fix
        return None


def build(sha, path):
    try:
        code, domain, context, enrich_error = B.prepare({**B.BASE, "sha": sha}, path)
    except Exception:            # noqa: BLE001  (as the miners: the file is not in that commit's diff)
        return None, "no input"
    if len(code) > B.MAX_CHARS:
        return None, "too long"
    diff = code.split(_SEPARATOR, 1)[0]
    if not any(ln.startswith("+") and not ln.startswith("+++") and ln[1:].strip() for ln in diff.splitlines()):
        return None, "no added line"
    return (code, domain, context, enrich_error), None


def controls(_=None):
    S = Screen(setup())
    items = [json.loads(l) for l in (BL / "items.jsonl").open(encoding="utf-8")]
    dfx = random.Random(20261220).sample([x for x in items if x["kind"] == "defective"], 50)
    cln = random.Random(20261221).sample([x for x in items if x["kind"] == "clean"], 50)
    res = {}
    for kind, xs in (("C1 defects", dfx), ("C2 matched clean", cln)):
        rows = []
        for x in xs:
            fix = S.blamed_by(x["commit"], x["file"], x["date"])
            built, why = build(x["commit"], x["file"])
            same = built is not None and built[0] == x["code"]
            rows.append({"id": x["id"], "blamed_by": fix, "recorded_fix": x.get("fix"), "input_identical": same,
                         "why": why})
        nb, ns = sum(r["blamed_by"] is not None for r in rows), sum(r["input_identical"] for r in rows)
        same_fix = sum(r["blamed_by"] == r["recorded_fix"] for r in rows if r["recorded_fix"])
        say(f"{kind}: blamed {nb}/50 (by the recorded fix {same_fix}); input byte-identical {ns}/50")
        for r in rows:
            if (kind.startswith("C1") and r["blamed_by"] is None) or (kind.startswith("C2") and r["blamed_by"]) \
                    or not r["input_identical"]:
                say(f"  {r}")
        res[kind] = rows
    c1 = all(r["blamed_by"] for r in res["C1 defects"])
    c2 = sum(r["blamed_by"] is None for r in res["C2 matched clean"]) >= 48
    inp = all(r["input_identical"] for k in res for r in res[k])
    say(f"C1 {'PASS' if c1 else 'FAIL'}; C2 {'PASS' if c2 else 'FAIL'}; inputs {'PASS' if inp else 'FAIL'}")
    (HERE / "controls_git.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    (HERE / "controls_git.log").write_text("\n".join(log) + "\n", encoding="utf-8")


def pool(excluded, reverted):
    cands = {json.loads(l)["commit"] for l in (BL / "candidates.jsonl").open(encoding="utf-8")}
    raw = B.git(B.GD, "log", B.REF, "--no-merges", "--numstat", "--date=short",       # author date checked below
                "--format=@%H%x09%ad%x09%s", "--", *[f"*{e}" for e in B.CPP])
    pairs, cur = [], None
    for ln in raw.split("\n"):
        if ln.startswith("@") and ln.count("\t") >= 2:
            sha, date, subj = ln[1:].split("\t", 2)
            cur = None if (sha in cands or sha in reverted or date >= mine.CUTOFF
                           or subj.startswith(("Revert", "Merge"))) else (sha, date, subj)
            continue
        m = re.match(r"(\d+)\t\d+\t(.+)$", ln)
        if cur and m and "=>" not in m.group(2) and m.group(2).endswith(B.CPP) and not excluded(m.group(2)) \
                and int(m.group(1)) >= 1:
            pairs.append((*cur, m.group(2)))
    random.Random(SEED).shuffle(pairs)
    return pairs


def draw(n):
    n = int(n)
    excluded = setup()
    S = Screen(excluded)
    pairs = pool(excluded, S.reverted)
    say(f"{len(pairs)} (commit, C++ file) pairs in the pool, seeded order {SEED}")
    scr_path, out_path = HERE / "screened.jsonl", HERE / "clean_items.jsonl"
    done = [json.loads(l) for l in scr_path.open(encoding="utf-8")] if scr_path.exists() else []
    used, kept, i, k = set(), [], 0, 0
    while i < len(pairs) and k < len(done) and len(kept) < n:      # replay the stored screen in order
        sha, date, subj, path = pairs[i]; i += 1
        if sha in used:
            continue
        r = done[k]; k += 1
        assert (r["commit"], r["file"]) == (sha, path), (r, sha, path)
        if r["outcome"] == "clean":
            used.add(sha); kept.append(r["id"])
    say(f"replayed {k} screened pairs, {len(kept)} clean")

    def one(pair):
        sha, date, subj, path = pair
        t = time.time()
        fix = S.blamed_by(sha, path, date)
        built, why = (None, None) if fix else build(sha, path)
        rec = {"commit": sha, "file": path, "date": date, "outcome": "blamed" if fix else (why or "clean"),
               "fix": fix, "seconds": round(time.time() - t, 2)}
        item = None
        if rec["outcome"] == "clean":
            code, domain, context, enrich_error = built
            base = f"{sha[:7]}:{Path(path).name}"
            rec["id"] = item_id = base + ":clean"
            item = {"id": item_id, "base": base, "kind": "clean", "answer": "APPROVE", "commit": sha, "date": date,
                    "subject": subj, "file": path, "domain": domain, "context": context,
                    "enrich_error": enrich_error, "code": code}
        return rec, item

    t0, screened = time.time(), 0
    with ThreadPoolExecutor(8) as ex, scr_path.open("a", encoding="utf-8") as fs, \
            out_path.open("a", encoding="utf-8") as fo:
        while i < len(pairs) and len(kept) < n:
            chunk, in_chunk = [], set()
            while i < len(pairs) and len(chunk) < 32:
                sha = pairs[i][0]
                if sha in used:
                    i += 1; continue
                if sha in in_chunk:
                    break                         # a chunk never holds two files of one commit
                chunk.append(pairs[i]); in_chunk.add(sha); i += 1
            for rec, item in ex.map(one, chunk):
                screened += 1
                fs.write(json.dumps(rec, ensure_ascii=False) + "\n"); fs.flush()
                if item is not None:               # every clean item is kept on disk; the first n are the set
                    fo.write(json.dumps(item, ensure_ascii=False) + "\n"); fo.flush()
                    if len(kept) < n:
                        used.add(rec["commit"]); kept.append(item["id"])
            say(f"  screened {k + screened}, clean {len(kept)} of {n}, {time.time() - t0:.0f} s")
    say(f"done: {len(kept)} clean after {k + screened} screened pairs ({screened} in this run, "
        f"{(time.time() - t0) / max(screened, 1):.2f} s per pair wall clock on 8 threads)")
    (HERE / f"draw_{n}.log").write_text("\n".join(log) + "\n", encoding="utf-8")


if __name__ == "__main__":
    {"pin": pin, "controls": controls, "draw": draw}[sys.argv[1]](*sys.argv[2:])
