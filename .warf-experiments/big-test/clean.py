"""Clean controls for one project of the large test (README.md "The sets"), matched on file type and added lines.
../pp-set/build_clean_pp.py with cells (file type, added-line bin) in place of bins. Git only, no model calls.

    python clean.py <name>      # reads ../big-<name>/defects.jsonl and candidates.jsonl;
                                # writes ../big-<name>/clean_matched.jsonl and build_matched.log"""
import json
import random
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(HERE))
import mine  # noqa: E402  (configures ../rdb-set/build_rdb.py for the project)
from common import EDGES, TYPES, added, bin_of, cell, ftype  # noqa: E402
B = mine.B
sys.path.insert(0, str(EXP / "rdb-set"))
import build_clean_matched as M  # noqa: E402  (screen: the record's survival screen on B's repository)

SEED = 20261120
log = []


def say(s=""):
    log.append(s); print(s, flush=True)


def main(name):
    excluded = mine.configure(name)
    folder = EXP / f"big-{name}"
    defects = [json.loads(l) for l in (folder / "defects.jsonl").open(encoding="utf-8")]
    need = {}
    for d in defects:
        c = cell(d["file"], d["code"])
        need[c] = need.get(c, 0) + 1
    target = {c: 2 * n for c, n in need.items()}
    say("test defects per cell: " + ", ".join(f"{t}/{EDGES[b]}+:{n}" for (t, b), n in sorted(need.items(), key=str)))
    cands = {json.loads(l)["commit"] for l in (folder / "candidates.jsonl").open(encoding="utf-8")}
    fixes = {h for h, s in (r.split("\t", 1) for r in B.git(B.GD, "log", B.REF, "--no-merges",
                                                            "--format=%H%x09%s").split("\n") if "\t" in r)
             if B.BUG.search(s) and not s.startswith("Revert")}
    at_head = set(B.git(B.GD, "ls-tree", "-r", "--name-only", B.REF).splitlines())
    raw = B.git(B.GD, "log", B.REF, "--no-merges", f"--until={mine.CUTOFF}", "--numstat", "--date=short",
                "--format=@%H%x09%ad%x09%s", "--", *[f"*{e}" for e in B.CPP])
    pairs, cur = [], None
    for ln in raw.split("\n"):
        if ln.startswith("@"):
            sha, date, subj = ln[1:].split("\t", 2)
            cur = None if (sha in cands or sha in fixes or subj.startswith(("Revert", "Merge"))) else (sha, date, subj)
            continue
        m = re.match(r"(\d+)\t\d+\t(.+)$", ln)
        if cur and m and "=>" not in m.group(2) and m.group(2).endswith(B.CPP) and m.group(2) in at_head \
                and not excluded(m.group(2)) and bin_of(int(m.group(1))) is not None:
            pairs.append((*cur, m.group(2), int(m.group(1))))
    random.Random(SEED).shuffle(pairs)
    say(f"{len(pairs)} (commit, C++ file) pairs to draw from (file still present at {B.REF})")
    have = {c: 0 for c in target}
    full = lambda c: have.get(c, 0) >= target.get(c, 0)  # noqa: E731  (a cell without test defects is always full)
    pool, used, screened, i = [], set(), 0, 0
    with ThreadPoolExecutor(8) as ex:
        while i < len(pairs) and not all(full(c) for c in target):
            chunk = []
            while i < len(pairs) and len(chunk) < 64:
                sha, date, subj, path, n = pairs[i]; i += 1
                t, approx = ftype(path), bin_of(n)
                if sha in used or all(full((t, b)) for b in (approx, max(0, approx - 1))):
                    continue
                chunk.append((sha, date, subj, path))
            for r in ex.map(M.screen, chunk):
                screened += 1
                if r is None or r["commit"] in used:
                    continue
                c = cell(r["file"], r["code"])
                if c[1] is not None and not full(c):
                    pool.append(r); have[c] += 1; used.add(r["commit"])
            if screened % 1024 < 64:
                say(f"  screened {screened} of {i} drawn; kept {len(pool)} of {sum(target.values())}")
    say(f"done: screened {screened} of {i} drawn, kept {len(pool)}")
    for t in TYPES:
        cells = [(b, have.get((t, b), 0), target.get((t, b), 0)) for b in range(len(EDGES)) if target.get((t, b))]
        say(f"  {t}: " + " ".join(f"{EDGES[b]}+:{h}/{n}" for b, h, n in cells))
    with (folder / "clean_matched.jsonl").open("w", encoding="utf-8") as f:
        for r in pool:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    (folder / "build_matched.log").write_text("\n".join(log) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1])
