"""The code before this change against the code after it, on what must stay the same: one commit, and `warf review`.

    python compare.py            # Python 3.14; no model, no network; compare.log

Both run the same commands on the same repository, in the same order, each with a data directory of its own. The seats answer from a
stub. Compared are exit code, stdout and stderr, after replacing what differs in any two runs (session ids, times, folders). Five cases
have to differ, or the comparison would see nothing: a range, a file that cannot be prepared, a C++ file with a page break, an error
without a message, and a rerun on which the same errors come back between finished files."""
import contextlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BEFORE = "568a564"                                       # the last commit without the range review


# ── one version of the code, in a process of its own ─────────────────────────

class Terminal(io.StringIO):
    def isatty(self):
        return True


def child(tree, home, repos):
    os.environ.update(WARF_HOME=home, WARF_NO_BROWSER="1")
    for k in [k for k in os.environ if k.startswith(("TYPESAFE_", "LAYA_"))]:
        del os.environ[k]
    sys.path.insert(0, tree)
    from warf import cli, orchestrator, vcs
    from warf.providers import SystemOneProvider
    from warf.state import AgentProfile, persona_hash, profile_path, save_profiles
    assert Path(cli.__file__).resolve().is_relative_to(Path(tree).resolve()), cli.__file__
    for profile, seats in (("default", (("BOUNDARY", None), ("LOCATE", "locate"), ("CHECKLIST", "check"))), ("rerun", (("BOUNDARY", None),)),
                           ("plain", (("BOUNDARY", None), ("SKEPTIC", None), ("TESTS", None)))):      # a debate takes no question seats
        save_profiles(profile_path(profile, create=False), [
            AgentProfile(name=n, persona=n, provider="jev", model="m", question=q, persona_hash=persona_hash(n)) for n, q in seats])
    down, silent = set(), set()

    def answer(persona, code, domain, **kw):
        m = re.search(r"change (\w+)", code)
        change = m[1] if m else "none"
        if change in down:
            raise RuntimeError(f"no answer for {change}")
        if change in silent:
            raise RuntimeError()
        p = (sum(map(ord, change + persona)) * 37 % 99 + 1) / 100
        vote, reasoning = orchestrator._parse_vote(SystemOneProvider._rendered(p, "answer", "m.0"))
        return vote, reasoning, 10, 0, "jev", "m.0"

    orchestrator._call_agent = answer
    results = {}

    def run(case, *argv, stdin=None):
        sys.argv, sys.stdin = ["warf", *argv], stdin
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                cli.main(); code = 0
            except SystemExit as exc:
                code = exc.code
        assert case not in results, case
        results[case] = [code, out.getvalue(), err.getvalue()]

    def both(case, *argv, **kw):
        """As text on fresh reviews, then as JSON (on the sessions of the first, unless --force is given)."""
        run(case, *argv, **kw)
        run(case + ", JSON", *argv, "--json", **kw)

    def commit(rev):
        return ("review-commit", rev, "--repo", repos)

    both("normal", *commit("HEAD~3"))
    both("rerun", *commit("HEAD~3"))
    for opt in (("--force",), ("--force", "--verbose"), ("--force", "--domain", "SECURITY"), ("--force", "--commit-context"), ("--force", "--aggregate", "logodds"),
                ("--profile", "plain", "--debate"), ("--fail-on", "HIGH"), ("--force", "--oracle", "REJECT"), ("--force", "--agents", "LOCATE"), ("--context", "3")):
        both(f"normal {' '.join(opt)}", *commit("HEAD~3"), *opt)
    both("named by its hash", *commit(subprocess.run(["git", "-C", repos, "rev-parse", "HEAD~3"], capture_output=True, text=True).stdout.strip()))
    down.update(("two",))
    both("one file fails", *commit("HEAD~3"), "--force")
    down.update(("one", "two", "three", "four"))
    both("stopped after three errors", *commit("HEAD~3"), "--force")
    both("stopped, --verbose", *commit("HEAD~3"), "--force", "--verbose")
    down.clear()
    both("no source file", *commit("HEAD~2"))
    both("merge", *commit("HEAD"))
    both("first commit, a large one", *commit("HEAD~4"))
    both("unknown commit", *commit("nothing"))
    saved = vcs._run, vcs.detect_vcs, cli.detect_vcs
    vcs.detect_vcs = cli.detect_vcs = lambda r: "svn"
    vcs._run = lambda cmd, cwd=None: "Index: a.py\n" + "=" * 67 + "\n--- a.py\t(revision 6)\n+++ a.py\t(revision 7)\n@@ -1 +1,2 @@\n x = 1\n+# change svn\n"
    both("an SVN revision", *commit("7"))
    vcs._run, vcs.detect_vcs, cli.detect_vcs = saved

    src = str(Path(repos, "src"))                        # 25 files
    run("directory, a terminal, n", "review", src, stdin=Terminal("n\n"))
    run("directory, a terminal, no answer", "review", src, stdin=Terminal(""))
    both("directory, ten files at a terminal", "review", src, "--glob", "f1?.py", stdin=Terminal("n\n"))
    run("directory, a terminal, n, ten files done", "review", src, stdin=Terminal("n\n"))
    run("directory, a terminal, y", "review", src, stdin=Terminal("y\n"))
    both("directory, a rerun", "review", src, stdin=Terminal("n\n"))
    both("directory, no terminal", "review", src, "--profile", "plain")
    both("one file", "review", str(Path(src, "f03.py")))

    down.update(("four", "one", "three"))                # in the order of the diff: four, one, again, three, two
    run("errors with reviews in between", *commit("HEAD~3"), "--profile", "rerun")
    results["the session log of all these"] = [0, Path(home, "sessions.jsonl").read_text(encoding="utf-8"), ""]
    run("DIFFERS: the same errors on a rerun", *commit("HEAD~3"), "--profile", "rerun")
    down.clear()
    run("DIFFERS: a C++ file with a page break", *commit("paged"))
    run("DIFFERS: a range", *commit("HEAD~4..HEAD"), "--json")
    silent.update(("two",))
    run("DIFFERS: an error without a message", *commit("HEAD~3"), "--force")
    silent.clear()
    enrich = cli.enrich_patch

    def broken(r, c, f, patch):
        if f == "two.py":
            raise RuntimeError("cannot be prepared")
        return enrich(r, c, f, patch)

    cli.enrich_patch = broken
    run("DIFFERS: a file that cannot be prepared", *commit("HEAD~3"), "--force")
    sys.__stdout__.write(json.dumps(results))


# ── the comparison ───────────────────────────────────────────────────────────

def make_repo():
    repo = tempfile.mkdtemp(prefix="warf-compare-repo-")

    def git(*a):
        subprocess.run(["git", "-C", repo, *a], check=True, capture_output=True)

    def write(name, change, n=4):
        p = Path(repo, name); p.parent.mkdir(exist_ok=True)
        p.write_text("".join(f"{x}\n" for x in [f"# change {change}", *(f"{change}_{k} = {k}" for k in range(n))]), encoding="utf-8")

    git("init", "-q", "-b", "trunk"); git("config", "user.email", "t@example.invalid"); git("config", "user.name", "t")
    for k in range(25):
        write(f"src/f{k:02d}.py", f"base{k}")
    git("add", "."); git("commit", "-qm", "first")
    write("one.py", "one"); write("two.py", "two"); write("three.cc", "three"); write("four.py", "four", 90); write("src/f01.py", "again")
    git("add", "."); git("commit", "-qm", "five files")
    Path(repo, "notes.txt").write_text("text\n", encoding="utf-8")
    git("add", "."); git("commit", "-qm", "no source file")
    git("checkout", "-qb", "side"); write("side.py", "side"); git("add", "."); git("commit", "-qm", "side")
    git("checkout", "-q", "trunk"); write("main.py", "main"); git("add", "."); git("commit", "-qm", "main")
    git("merge", "-q", "--no-ff", "-m", "merge side", "side")
    git("checkout", "-qb", "paged")
    for text in (b"int f() {\n    return 1;\n}\n\x0c\nint g() {\n    return 2;\n}\n", b"int f() {\n    return 1;\n}\nint g() {\n    return 2;\n}\nint last;\n"):
        Path(repo, "paged.cc").write_bytes(text); git("add", "."); git("commit", "-qm", "paged")
    git("checkout", "-q", "trunk")
    return repo


def tree_of(revision):
    """The package at a revision, or as it is in the working copy (None)."""
    tree = Path(tempfile.mkdtemp(prefix="warf-compare-"))
    if revision:
        tar = subprocess.run(["git", "-C", str(ROOT), "archive", revision, "warf"], check=True, capture_output=True).stdout
        tarfile.open(fileobj=io.BytesIO(tar)).extractall(tree, filter="data")
    else:
        shutil.copytree(ROOT / "warf", tree / "warf", ignore=shutil.ignore_patterns("__pycache__"))
    return str(tree)


def neutral(text, home):
    """The text without what differs in any two runs."""
    for h in (home, str(Path(home).resolve())):          # mkdtemp gives the short name of a folder, WaRF prints the long one
        for spelling in (h.replace("\\", "\\\\"), h, h.replace("\\", "/"), Path(h).as_uri()):
            text = text.replace(spelling, "<home>")
    text = re.sub(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", "<id>", text)
    text = re.sub(r"\d{4}-\d\d-\d\dT[\d:.]+(\+00:00|Z)?", "<time>", text)
    return re.sub(r"\(\d+s\)", "(<n>s)", text)


def main():
    repo, got = make_repo(), {}

    def results(revision):
        home = tempfile.mkdtemp(prefix="warf-compare-home-")
        r = subprocess.run([sys.executable, "-B", __file__, "--child", tree_of(revision), home, repo], capture_output=True, text=True, encoding="utf-8",
                           env={**os.environ, "PYTHONIOENCODING": "utf-8"})
        if r.returncode:
            sys.exit(f"{revision or 'working copy'}: {r.stderr[-1500:]}")
        return {case: [code, neutral(o, home), neutral(e, home)] for case, (code, o, e) in json.loads(r.stdout).items()}

    with ThreadPoolExecutor(2) as pool:
        got["before"], got["after"] = pool.map(results, (BEFORE, None))
    out, wrong = [f"before = {BEFORE}, after = the working copy; exit code, stdout and stderr\n"], 0
    assert list(got["before"]) == list(got["after"])
    for case, b in got["before"].items():
        a = got["after"][case]
        same, expected = a == b, not case.startswith("DIFFERS")
        wrong += same != expected
        out.append(f"{'as expected' if same == expected else 'UNEXPECTED '}  {'same     ' if same else 'different'}  exit {b[0]} / {a[0]}  {len(b[1]):6d} / {len(a[1]):6d} characters  {case}")
        if not same:
            for k, what in ((1, "stdout"), (2, "stderr")):
                old, new = b[k].splitlines(), a[k].splitlines()
                for x, y in list(zip(old + [""] * len(new), new + [""] * len(old)))[:max(len(old), len(new))]:
                    if x != y:
                        out.append(f"                 first difference in {what}: {x.strip()[:110]!r} / {y.strip()[:110]!r}"); break
    n = len(got["before"])
    out.append(f"\n{n - wrong} of {n} cases as expected")
    print("\n".join(out)); (HERE / "compare.log").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    child(*sys.argv[2:]) if sys.argv[1:2] == ["--child"] else main()
