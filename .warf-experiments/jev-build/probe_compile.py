"""Feasibility probe (README.md "Step 1"): GCC on RocksDB's changed file before and after each change; no Jev call.

    python probe_compile.py      # writes probe_compile.jsonl (resumes) and probe_compile.log"""
import json
import random
import re
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP / "jev-headroom"))
import headroom as H  # noqa: E402  (RocksDB's items and PANEL3's stored decisions)
import misses as M  # noqa: E402  (build-break wording, judge sentences)
from warf.questions import mark_added_lines  # noqa: E402

REPO = Path(r"C:\workdir\warf\repos\rocksdb")
WT = Path(r"C:\workdir\warf\repos\rocksdb-wt")
STUBS = Path(r"C:\workdir\warf\repos\rocksdb-stubs")
GXX = r"C:\msys64\ucrt64\bin\g++.exe"
WARN = ["-W", "-Wextra", "-Wall", "-Wsign-compare", "-Wshadow", "-Wno-unused-parameter", "-Wunused-variable",
        "-Woverloaded-virtual", "-Wnon-virtual-dtor", "-Wno-missing-field-initializers"]
DEFS = ["-DROCKSDB_PLATFORM_POSIX", "-DROCKSDB_LIB_IO_POSIX", "-DOS_LINUX", "-DNDEBUG"]
HEADER = (".h", ".hpp", ".hh", ".inl")
OUT = HERE / "probe_compile.jsonl"
_DIAG = re.compile(r"^(?P<path>[^:\n]+(?::[\\/][^:\n]*)?):(?P<line>\d+):(?P<col>\d+): (?P<kind>warning|error): (?P<msg>.*)$")
_MISSING = re.compile(r"fatal error: (?P<hdr>[^:\s]+): No such file or directory")
_NUMS = re.compile(r":\d+(?::\d+)?")


def git(*args, where=WT, check=True):
    r = subprocess.run(["git", "-C", str(where), *args], capture_output=True, text=True, encoding="utf-8",
                       errors="replace")
    if check and r.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)}: {r.stderr[:300]}")
    return r


def checkout(sha):
    git("checkout", "-f", "--detach", sha)


def compile_file(path: str) -> dict:
    """Diagnostics of `path` (relative to WT) after stubbing headers MinGW lacks; reached = no fatal error left."""
    gtest = [f"-I{p.relative_to(WT).as_posix()}" for p in sorted(WT.glob("third-party/gtest-*/fused-src"))]
    cmd = [GXX, "-std=c++17", "-fsyntax-only", *WARN, *DEFS, "-I.", "-Iinclude", *gtest, "-idirafter", str(STUBS)]
    if path.endswith(HEADER):
        cmd += ["-x", "c++"]
    cmd.append(path)
    t0, stubs, text = time.time(), 0, ""
    for _ in range(31):
        try:
            r = subprocess.run(cmd, cwd=WT, capture_output=True, text=True, encoding="utf-8", errors="replace",
                               timeout=120)
            text = r.stderr
        except subprocess.TimeoutExpired:
            return {"reached": False, "timeout": True, "diags": [], "stubs": stubs, "seconds": time.time() - t0}
        m = _MISSING.search(text)
        if not m or stubs >= 30:
            break
        stub = STUBS / m.group("hdr")
        stub.parent.mkdir(parents=True, exist_ok=True)
        stub.write_text("", encoding="utf-8")
        stubs += 1
    lines = (WT / path).read_text(encoding="utf-8", errors="replace").split("\n") if (WT / path).exists() else []
    norm = Path(path).as_posix()
    diags = []
    for ln in text.splitlines():
        d = _DIAG.match(ln)
        if not d or Path(d.group("path")).as_posix() != norm:
            continue
        k = int(d.group("line")) - 1
        src = lines[k].strip() if 0 <= k < len(lines) else ""
        diags.append({"kind": d.group("kind"), "msg": _NUMS.sub("", d.group("msg")).strip(), "src": src,
                      "line": k + 1})
    return {"reached": _MISSING.search(text) is None and "compilation terminated" not in text, "timeout": False,
            "diags": diags, "stubs": stubs, "seconds": time.time() - t0,
            "errors": sum(1 for d in diags if d["kind"] == "error")}


def groups():
    D = H.PROJ["RocksDB"]
    margin, _ = H.panel3_pred(D)
    ids = sorted(D["ids"])
    build = {i for i in ids if D["Y"][i] == -1 and M.BUILD.search(" ".join(M.desc(D["items"][i])))}
    g = {"missed build break": [i for i in ids if i in build and margin[i] >= 0],
         "caught build break": [i for i in ids if i in build and margin[i] < 0],
         "other defect": [i for i in ids if D["Y"][i] == -1 and i not in build],
         "clean": [i for i in ids if D["Y"][i] == 1]}
    rng = random.Random(18)
    return D, {k: rng.sample(v, 12) for k, v in g.items()}


def main():
    D, sel = groups()
    STUBS.mkdir(parents=True, exist_ok=True)
    if not WT.exists():
        git("worktree", "add", "--detach", "--no-checkout", str(WT), "origin/main", where=REPO)
    done = {json.loads(l)["id"] for l in OUT.open(encoding="utf-8")} if OUT.exists() else set()
    for group, ids in sel.items():
        for i in ids:
            if i in done:
                continue
            it = D["items"][i]
            _, added = mark_added_lines(it["code"])
            added = {a for a in added if a}
            rec = {"id": i, "group": group, "file": it["file"], "commit": it["commit"]}
            parent = git("rev-parse", f"{it['commit']}^").stdout.strip()
            existed = git("cat-file", "-e", f"{parent}:{it['file']}", check=False).returncode == 0
            if existed:
                checkout(parent)
                rec["old"] = compile_file(it["file"])
            else:
                rec["old"] = None
            checkout(it["commit"])
            rec["new"] = compile_file(it["file"])
            old_keys = {(d["kind"], d["msg"], d["src"]) for d in (rec["old"] or {}).get("diags", [])}
            rec["new_on_added"] = [d for d in rec["new"]["diags"]
                                   if d["src"] in added and (d["kind"], d["msg"], d["src"]) not in old_keys]
            with OUT.open("a", encoding="utf-8") as f:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            print(f"{group:<19} {i[:44]:<44} reached old {None if rec['old'] is None else rec['old']['reached']}"
                  f" new {rec['new']['reached']}  new-on-added {len(rec['new_on_added'])}"
                  f"  {rec['new']['seconds']:.0f}s", flush=True)
    summary()


def summary():
    recs = [json.loads(l) for l in OUT.open(encoding="utf-8")]
    out = []
    for group in ("missed build break", "caught build break", "other defect", "clean"):
        rs = [r for r in recs if r["group"] == group]
        hit = [r for r in rs if r["new_on_added"]]
        reached = sum(1 for r in rs if r["new"]["reached"] and (r["old"] is None or r["old"]["reached"]))
        secs = [r["new"]["seconds"] for r in rs]
        out.append(f"{group:<19} {len(rs):2d} changes: new diagnostic on an added line {len(hit):2d}; both compiles "
                   f"reached the end {reached:2d}; seconds per compile median {sorted(secs)[len(secs) // 2]:.0f}")
        for r in hit:
            d = r["new_on_added"][0]
            out.append(f"    {r['id'][:50]:<50} {d['kind']}: {d['msg'][:110]}")
    rs = {g: [r for r in recs if r["group"] == g] for g in ("missed build break", "clean")}
    n_miss = sum(1 for r in rs["missed build break"] if r["new_on_added"])
    n_clean = sum(1 for r in rs["clean"] if r["new_on_added"])
    go = len(rs["missed build break"]) == 12 and len(rs["clean"]) == 12 and n_miss >= 4 and n_clean <= 1
    out.append(f"\nGo rule (README): missed build breaks with a new diagnostic {n_miss}/12 (needs >= 4), clean "
               f"{n_clean}/12 (needs <= 1) -> {'GO' if go else 'NO GO'}")
    (HERE / "probe_compile.log").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    main()
