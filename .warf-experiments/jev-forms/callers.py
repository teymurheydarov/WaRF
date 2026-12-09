"""Probe G (README.md "G"): code elsewhere in the project that uses the names a change touches, appended to the input
as WaRF's function context is. Git only (full bare clones), no calls.

    python callers.py      # writes callers.jsonl (id, names, hits, the G input or null) and callers.log"""
import json
import re
import subprocess
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path, PurePosixPath

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(EXP / "jev-headroom"))
import headroom as H  # noqa: E402
import variants as V  # noqa: E402
from warf.context_extractor import _SEPARATOR  # noqa: E402

REPOS = {"rdb": r"C:\workdir\warf\repos\rocksdb", "ddb": r"C:\workdir\warf\repos\duckdb",
         "pp": r"C:\workdir\warf\repos\ppsspp"}
NAME = {"rdb": "RocksDB", "ddb": "DuckDB", "pp": "PPSSPP"}
GLOBS = ["*.c", "*.cc", "*.cpp", "*.cxx", "*.h", "*.hh", "*.hpp", "*.inl"]
HEADER = "# Code elsewhere in the project that uses names this change touches (unchanged, at this commit)\n"
KEYWORDS = V._KEYWORDS | {"void", "char", "bool", "auto", "const", "unsigned", "signed", "static", "inline", "virtual",
                          "override", "final", "explicit", "nullptr", "true", "false", "this", "operator", "return",
                          "size_t", "uint32_t", "uint64_t", "int32_t", "int64_t", "uint8_t", "uint16_t", "int16_t",
                          "int8_t", "std", "string", "vector", "assert", "include", "define", "endif", "ifdef",
                          "ifndef", "else", "elif", "pragma", "once", "typename", "noexcept", "decltype"}
IDENT = re.compile(r"[A-Za-z_]\w{3,}")
FUNC = re.compile(r"^\s*(?:(?:virtual|static|inline|explicit|constexpr)\s+)*[\w:<>\*&,\s]*?[\s\*&](?:(\w+)::)?(\w{4,})\s*\(")
CLASSFN = re.compile(r"\b\w+::(\w{4,})\s*\(")
CAP = 3000


def code_of(text):
    return "".join(x for k, x in V.segments(text) if k == "code")


def names_of(code):
    _, hunks = V.parse(V.split_input(code)[0])
    plus = [code_of(x) for h in hunks for t, x in h[3] if t == "+"]
    minus = [code_of(x) for h in hunks for t, x in h[3] if t == "-"]
    plus_ids = {w for l in plus for w in IDENT.findall(l)}
    out = []
    for l in minus:                                    # names on removed lines that the added lines no longer use
        for w in IDENT.findall(l):
            if w not in plus_ids and w not in KEYWORDS and w not in out:
                out.append(w)
    for l in plus + minus:                             # functions declared or defined on changed lines
        for m in list(FUNC.finditer(l)) + list(CLASSFN.finditer(l)):
            w = m.group(m.lastindex)
            if w not in KEYWORDS and w not in out:
                out.append(w)
    return out[:8]


def grep(repo, commit, names, exclude):
    if not names:
        return []
    args = ["git", "-C", repo, "grep", "-n", "-w", "-C", "2", "--heading", "--break"]
    for n in names:
        args += ["-e", n]
    r = subprocess.run(args + [commit, "--"] + GLOBS, capture_output=True, text=True, encoding="utf-8",
                       errors="replace")
    blocks, path, cur = [], None, []
    for ln in r.stdout.split("\n"):
        if ln.startswith(commit + ":"):
            if cur and path:
                blocks.append((path, cur))
            path, cur = ln[len(commit) + 1:], []
        elif ln == "--" or ln == "":
            if cur and path:
                blocks.append((path, cur))
            cur = []
        elif path is not None:
            cur.append(ln)
    if cur and path:
        blocks.append((path, cur))
    return [(p, b) for p, b in blocks if p != exclude]


def distance(a, b):
    pa, pb = PurePosixPath(a).parent.parts, PurePosixPath(b).parent.parts
    k = 0
    while k < min(len(pa), len(pb)) and pa[k] == pb[k]:
        k += 1
    return (len(pa) - k) + (len(pb) - k)


def block_of(it, proj):
    names = names_of(it["code"])
    hits = grep(REPOS[proj], it["commit"], names, it["file"])
    chosen, seen, used = [], set(), len(HEADER)
    for p, b in sorted(hits, key=lambda h: (distance(h[0], it["file"]), h[0])):
        if p in seen:
            continue
        text = f"{p}:\n" + "\n".join(b) + "\n"
        if used + len(text) > CAP:
            continue
        chosen.append(text); seen.add(p); used += len(text)
        if len(chosen) >= 8:
            break
    if not chosen:
        return names, 0, None
    return names, len(chosen), it["code"].rstrip("\n") + "\n" + _SEPARATOR + HEADER + "\n".join(chosen)


def main():
    sample = [json.loads(l) for l in (HERE / "sample.jsonl").open(encoding="utf-8")]
    items = {i: H.PROJ[NAME[p]]["items"][i] for p in NAME for i in H.PROJ[NAME[p]]["ids"]}
    with ThreadPoolExecutor(6) as ex:
        res = list(ex.map(lambda r: block_of(items[r["id"]], r["project"]), sample))
    log, counts = [], Counter()
    with (HERE / "callers.jsonl").open("w", encoding="utf-8") as f:
        for r, (names, n, g) in zip(sample, res):
            counts[(r["project"], g is not None)] += 1
            f.write(json.dumps({"id": r["id"], "project": r["project"], "names": names, "hits": n, "G": g},
                               ensure_ascii=False) + "\n")
    for p in NAME:
        log.append(f"{NAME[p]}: {counts[(p, True)]} of 100 changes have code elsewhere; {counts[(p, False)]} keep V0")
    (HERE / "callers.log").write_text("\n".join(log) + "\n", encoding="utf-8")
    print("\n".join(log))


if __name__ == "__main__":
    main()
