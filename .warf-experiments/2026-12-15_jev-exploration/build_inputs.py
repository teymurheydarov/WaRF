"""Part 2 inputs of README.md (I: per-hunk inputs; J: other-file code inside the diff) and control 1. Git only, no call.

Reads the 300-change probe sample of ../jev-forms/ and the bare clones in C:\\workdir\\warf\\repos.
    I  every multi-hunk change: the stored file header + one hunk, then WaRF's function context for that hunk
       (warf.context_extractor.enrich_patch at the change's commit, the code that built the stored inputs);
    J  every change: the declarations and definitions of functions and types its added lines use, found in other
       files by plain text at the parent commit (../real-set/jev-narrow/context/build_context.py's rules), rendered
       as context-only hunks of those files, inserted after the change's own diff and before its function context.

    python build_inputs.py      # writes inputs.jsonl (one row per change) and build_inputs.log
"""
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

os.environ.setdefault("WARF_HOME", tempfile.mkdtemp(prefix="warf-explore-"))
HERE = Path(__file__).resolve().parent
EXP = HERE.parent
for p in (EXP.parent, EXP / "jev-headroom", EXP / "jev-forms", EXP / "jev-regions",
          EXP / "real-set" / "jev-narrow" / "context"):
    sys.path.insert(0, str(p))
import variants as V  # noqa: E402
import build_context as bc  # noqa: E402
from warf.context_extractor import (_get_file_at_commit, _heuristic_functions, enrich_patch,  # noqa: E402
                                    extract_changed_lines)
from run_regions import PROJECTS  # noqa: E402

REPO = {"rdb": r"C:\workdir\warf\repos\rocksdb", "ddb": r"C:\workdir\warf\repos\duckdb",
        "pp": r"C:\workdir\warf\repos\ppsspp"}
PATHS = {"rdb": ["*.h", "*.cc", "*.cpp", "*.hpp"],                              # as ../pooled-dev/decl
         "ddb": ["*.hpp", "*.cpp", "*.h", "*.cc", ":(exclude)third_party"],     # as ../ddb-set/decl
         "pp": ["*.h", "*.hpp", "*.c", "*.cc", "*.cpp"]}                        # ext/ except ext/native/ dropped below
CAP, MAX_FILES, BEFORE, AFTER = bc.CAP, bc.MAX_FILES, bc.BEFORE, bc.AFTER      # 6000, 60, 3, 6
out = []


def say(s=""):
    out.append(s); print(s, flush=True)


def project_lists():
    """The common-name list of build_context.py plus each project's own list (RocksDB, DuckDB; PPSSPP has none)."""
    base = set(bc.COMMON)
    lists = {}
    for proj, folder, mod in (("rdb", EXP / "pooled-dev" / "decl", "build_decl"),
                              ("ddb", EXP / "ddb-set" / "decl", "build_decl_ddb")):
        sys.path.insert(0, str(folder))
        __import__(mod)                       # each adds its project's names to bc.COMMON
        lists[proj] = set(bc.COMMON)
        bc.COMMON.clear(); bc.COMMON.update(base)
        sys.path.remove(str(folder))
    lists["pp"] = set(base)
    return lists


def git(proj, *args):
    r = subprocess.run(["git", "-C", REPO[proj], *args], capture_output=True)
    if r.returncode not in (0, 1):
        raise RuntimeError(f"git {args[0]} failed: {r.stderr.decode('utf-8', 'replace')[:200]}")
    return r.stdout.decode("utf-8", "replace")


def file_lines(proj, rev, path):
    """A file's lines as git numbers them (split at '\\n' only; str.splitlines would also split at form feeds)."""
    lines = git(proj, "show", f"{rev}:{path}").split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    return [x[:-1] if x.endswith("\r") else x for x in lines]


# ------------------------------------------------------------------------------------------------ I, per hunk
def hunk_texts(diff):
    """(header lines, [hunk lines, ...]) of the stored diff text, each hunk exactly as stored."""
    lines = diff.split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    starts = [k for k, ln in enumerate(lines) if V._HUNK.match(ln)]
    head = lines[:starts[0]]
    return head, [lines[a:b] for a, b in zip(starts, starts[1:] + [len(lines)])]


def build_i(proj, it, log):
    diff, rest = V.split_input(it["code"])
    head, parsed = V.parse(diff)
    hhead, hunks = hunk_texts(diff)
    assert hhead == head and len(hunks) == len(parsed)
    if len(hunks) < 2:
        return None
    source = _get_file_at_commit(REPO[proj], it["commit"], it["file"])
    stored_funcs = _heuristic_functions(source, set(extract_changed_lines(diff)))
    inputs = []
    for k, h in enumerate(hunks):
        patch = "\n".join(head + h) + "\n"
        code = enrich_patch(REPO[proj], it["commit"], it["file"], patch)
        # control 1 (I): the input parses, holds this hunk as stored, and its function blocks are stored ones
        d_k, _ = V.split_input(code)
        h_k, p_k = V.parse(d_k)
        assert d_k == patch and h_k == head and p_k == [parsed[k]], it["id"]
        funcs = _heuristic_functions(source, set(extract_changed_lines(patch)))
        assert all(f in stored_funcs for f in funcs), it["id"]
        inputs.append(code)
    log["hunks"] += len(hunks)
    return inputs


# ------------------------------------------------------------------------------------------------ J, other files
def added_lines(diff):
    """build_context.changed_lines restricted to added lines: comments removed, '+++' left out."""
    plus = "\n".join(ln for ln in diff.splitlines() if ln.startswith("+") and not ln.startswith("+++"))
    return bc.changed_lines(plus)


def names_added(diff, common):
    ids = []
    for s in added_lines(diff):
        s = re.sub(r"\"(\\.|[^\"\\])*\"", "\"\"", s)
        s = re.sub(r"'(\\.|[^'\\])*'", "''", s)
        ids += re.findall(r"\b[A-Za-z_]\w*\b", s)
    seen, names = set(), []
    for n in ids:
        if n in seen or n in bc.KEYWORDS or n in common or len(n) < 3 or re.fullmatch(r"[A-Z]\d*|_+\w?", n):
            continue
        seen.add(n); names.append(n)
    return names


def vendored(proj, path):
    return proj == "pp" and path.startswith("ext/") and not path.startswith("ext/native/")


def grep_names(proj, parent, names, check=None):
    """All lines of the project's C/C++ files at `parent` that hold one of the names as a word. One PCRE pattern
    (\\b(?:a|b|...)\\b) gives the lines of `git grep -n -w -I -e a -e b ...` about 60 times faster. With a dict
    `check`, the -w form is run too (at most 60 s; it can take far longer on very common names) and must agree."""
    pcre = git(proj, "grep", "-n", "-I", "-P", r"\b(?:" + "|".join(re.escape(n) for n in names) + r")\b", parent,
               "--", *PATHS[proj])
    if check is not None:
        args = ["git", "-C", REPO[proj], "grep", "-n", "-w", "-I"]
        for n in names:
            args += ["-e", n]
        try:
            r = subprocess.run([*args, parent, "--", *PATHS[proj]], capture_output=True, timeout=60)
        except subprocess.TimeoutExpired:
            check["timed_out"] += 1
            return pcre
        assert r.returncode in (0, 1) and r.stdout.decode("utf-8", "replace") == pcre, (proj, parent)
        check["equal"] += 1
    return pcre


def build_j(proj, it, common, cache, check=None):
    diff, _ = V.split_input(it["code"])
    try:
        V.parse(diff)
    except ValueError:
        return {"names": [], "kept": [], "files": [], "text": None, "why": "stored diff cut short"}
    parent = git(proj, "rev-parse", f"{it['commit']}^").strip()
    own, stem = it["file"], it["file"].rsplit(".", 1)[0]
    names = names_added(diff, common)
    hits = {}
    if names:
        # the names a line holds as whole words (one alternation: every whole-word token is found, as a search per
        # name would find it)
        rx = re.compile(r"(?<![\w])(" + "|".join(re.escape(n) for n in sorted(names, key=len, reverse=True))
                        + r")(?![\w])")
        for ln in grep_names(proj, parent, names, check).splitlines():
            m = re.match(rf"{parent}:([^:]+):(\d+):(.*)$", ln)
            if not m or vendored(proj, m.group(1)):
                continue
            path, no, text = m.group(1), int(m.group(2)), m.group(3)
            for n in dict.fromkeys(rx.findall(text)):
                hits.setdefault(n, []).append((path, no, text))
    cands = []
    for n, hs in hits.items():
        nfiles = len({h[0] for h in hs})
        if nfiles <= MAX_FILES and any(h[0] != own for h in hs):
            cands.append((nfiles, -len(n), n, hs))
    cands.sort()
    picks = []
    for _, _, n, hs in cands:
        sc = []
        for p, no, t in hs:
            if p == own:
                continue
            score, kind = bc.decl_score(n, t, p, False)
            if score and kind in ("type", "func"):
                sc.append((score, p, no))
        for scope in ([x for x in sc if x[1].rsplit(".", 1)[0] == stem], [x for x in sc if x[1].rsplit(".", 1)[0] != stem]):
            if scope:
                good = []
                for x in sorted(scope, key=lambda x: (-x[0], x[1], x[2])):
                    if len(good) < 2 and not any(g[1] == x[1] and abs(g[2] - x[2]) <= BEFORE + AFTER for g in good):
                        good.append(x)
                picks += [(n, p, no) for _, p, no in good]
                break
    windows, order, kept = {}, [], []          # path -> [[a, b], ...]; files in order of their first window

    def render(wins):
        parts = []
        for p in [q for q in order if q in wins]:
            lines = cache[(parent, p)]
            parts.append(f"diff --git a/{p} b/{p}\n--- a/{p}\n+++ b/{p}\n")
            for a, b in sorted(wins[p]):
                parts.append(f"@@ -{a},{b - a + 1} +{a},{b - a + 1} @@\n" + "".join(f" {x}\n" for x in lines[a - 1:b]))
        return "".join(parts)

    for n, p, no in picks:
        if (parent, p) not in cache:
            cache[(parent, p)] = file_lines(proj, parent, p)
        lines = cache[(parent, p)]
        if any(a <= no <= b for a, b in windows.get(p, [])):
            continue                            # already shown
        a, b = max(1, no - BEFORE), min(len(lines), no + AFTER)
        new = [w for w in windows.get(p, []) if w[1] < a - 1 or w[0] > b + 1]
        merged = [min([a] + [w[0] for w in windows.get(p, []) if w not in new]),
                  max([b] + [w[1] for w in windows.get(p, []) if w not in new])]
        trial = {**windows, p: new + [merged]}
        if p not in order:
            order.append(p)
        if len(render(trial)) > CAP:
            if p not in windows:
                order.remove(p)
            continue
        windows = trial
        kept.append(n)
    text = render(windows) if windows else None
    return {"names": names, "kept": kept, "files": [p for p in order if p in windows], "text": text,
            "parent": parent, "why": None if text else "no declaration of a used name in another file"}


def check_j(proj, it, row):
    """Control 1 (J): own diff and function context byte-identical; each added section parses, context lines only,
    and every line equals the parent's file (read again from git)."""
    diff, rest = V.split_input(it["code"])
    code = row["J"]
    assert code == diff + row["J_text"] + it["code"][len(diff):], it["id"]
    sections = re.split(r"(?m)^(?=diff --git a/)", row["J_text"])
    sections = [s for s in sections if s]
    assert len(sections) == len(row["J_files"])
    for s, p in zip(sections, row["J_files"]):
        head, hunks = V.parse(s)
        assert head == [f"diff --git a/{p} b/{p}", f"--- a/{p}", f"+++ b/{p}"], head
        lines = file_lines(proj, row["J_parent"], p)
        for old_start, new_start, _, body in hunks:
            assert old_start == new_start and all(t == " " for t, _ in body), (it["id"], p)
            assert [x for _, x in body] == lines[old_start - 1:old_start - 1 + len(body)], (it["id"], p)


def main():
    sample = [json.loads(l) for l in (EXP / "jev-forms" / "sample.jsonl").open(encoding="utf-8")]
    items = {}
    for k, (path, _) in PROJECTS.items():
        for l in path.open(encoding="utf-8"):
            it = json.loads(l); items[it["id"]] = it
    lists = project_lists()
    say("common-name lists: " + ", ".join(f"{k} {len(v)}" for k, v in lists.items()))
    rows, cache = [], {}
    stats = {p: {"n": 0, "multi": 0, "hunks": 0, "J": 0, "J_chars": 0, "why": {},
                 "grep": {"equal": 0, "timed_out": 0}} for p in REPO}
    for r in sample:
        proj, it = r["project"], items[r["id"]]
        st = stats[proj]; st["n"] += 1
        check = st["grep"] if st["n"] <= 10 else None    # first 10 changes per project: both grep forms must agree
        row = {"id": r["id"], "project": proj, "kind": it["kind"], "domain": it["domain"],
               "visible": it.get("visible")}
        hunk_inputs = build_i(proj, it, st)
        if hunk_inputs:
            st["multi"] += 1
            row["HUNKS"] = hunk_inputs
        j = build_j(proj, it, lists[proj], cache, check)
        row.update({"J_names": j["names"], "J_kept": j["kept"], "J_files": j["files"], "J_parent": j.get("parent"),
                    "J_why": j["why"], "J_text": j["text"]})
        if j["text"]:
            diff, _ = V.split_input(it["code"])
            row["J"] = diff + j["text"] + it["code"][len(diff):]
            check_j(proj, it, row)
            st["J"] += 1; st["J_chars"] += len(j["text"])
        else:
            st["why"][j["why"]] = st["why"].get(j["why"], 0) + 1
        rows.append(row)
        if len(rows) % 50 == 0:
            print(f"  {len(rows)} of {len(sample)}", flush=True)
    with (HERE / "inputs.jsonl").open("w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
    for p, st in stats.items():
        say(f"{p}: {st['n']} changes; I: {st['multi']} multi-hunk, {st['hunks']} hunks; J: {st['J']} with other-file "
            f"code, mean {st['J_chars'] / max(1, st['J']):.0f} characters; without J: {st['why']}; of the first 10 "
            f"changes, both grep forms agree on {st['grep']['equal']} (the -w form passed 60 s on "
            f"{st['grep']['timed_out']})")
    say("control 1: every per-hunk input parses and holds its hunk as stored; its function blocks are stored ones; "
        "every J input keeps the stored diff and function context byte for byte, and its added sections hold only "
        "context lines equal to the parent commit's files (asserted for every change)")
    (HERE / "build_inputs.log").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
