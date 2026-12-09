"""E (README.md): the project's types as code. Per project, the project headers #included most often in the 800
stored inputs (top ten), and from them, at the project's current main branch, the declaration lines (typedef,
using X =, enum, struct, class, #define) up to 4,000 characters. Git only, no calls.

    python code_context.py      # writes code_context_{rdb,ddb,pp}.txt and code_context.log"""
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP / "jev-headroom"))
import headroom as H  # noqa: E402

REPOS = {"RocksDB": (r"C:\workdir\warf\repos\rocksdb", "origin/main"),
         "DuckDB": (r"C:\workdir\warf\repos\duckdb", "origin/main"),
         "PPSSPP": (r"C:\workdir\warf\repos\ppsspp", "origin/master")}
SHORT = {"RocksDB": "rdb", "DuckDB": "ddb", "PPSSPP": "pp"}
INCLUDE = re.compile(r"#\s*include\s*[<\"]([^>\"]+)[>\"]")
DECL = re.compile(r"^(typedef\s|using\s+\w+\s*=|enum\s|struct\s+\w+|class\s+\w+|#\s*define\s+\w+)")
BUDGET = 4000


def git(repo, *args):
    r = subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)}: {r.stderr[:200]}")
    return r.stdout


def main():
    log = []
    for name, D in H.PROJ.items():
        repo, ref = REPOS[name]
        files = git(repo, "ls-tree", "-r", "--name-only", ref).split("\n")
        headers = [f for f in files if f.endswith((".h", ".hpp", ".hh"))]
        counts = Counter()
        for i in D["ids"]:
            for inc in set(INCLUDE.findall(D["items"][i]["code"])):
                hits = sorted((f for f in headers if f == inc or f.endswith("/" + inc)), key=len)
                if hits:
                    counts[hits[0]] += 1
        top = [f for f, _ in counts.most_common(10)]
        block, used = [], 0
        for f in top:
            lines = [l.strip() for l in git(repo, "show", f"{ref}:{f}").split("\n")]
            decl = [l for l in lines if DECL.match(l)]
            part = [f"// {f}"] + decl
            text = "\n".join(part)
            if used + len(text) + 1 > BUDGET:
                room = BUDGET - used - len(part[0]) - 2
                keep = [part[0]]
                for l in decl:
                    if room - len(l) - 1 < 0:
                        break
                    keep.append(l); room -= len(l) + 1
                if len(keep) > 1:
                    block.append("\n".join(keep))
                break
            block.append(text); used += len(text) + 1
        out = "\n".join(block)
        (HERE / f"code_context_{SHORT[name]}.txt").write_text(out + "\n", encoding="utf-8")
        log.append(f"{name}: top headers {', '.join(f'{f} ({counts[f]})' for f in top)}; block {len(out)} characters, "
                   f"{out.count(chr(10)) + 1} lines")
    (HERE / "code_context.log").write_text("\n".join(log) + "\n", encoding="utf-8")
    print("\n".join(log))


if __name__ == "__main__":
    main()
