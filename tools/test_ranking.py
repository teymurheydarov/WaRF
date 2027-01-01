"""
A range of commits and its reading list: `warf review-commit A..B` (docs/spec/risk-list.md).

The range: every commit once, oldest first, merges left out, each change cut from its own commit's diff. Before the
fix a range was read as one diff: with C++ files the run stopped with an IndexError and nothing was reviewed, with
Python files a commit's last patch carried the next commit's header (author, e-mail address, message) to the model.

The list: the changes sorted by risk, from the probabilities the seats stated, or with --per-line by risk per changed
line. What has no risk, or was not reviewed, is named below it. --json holds the whole list as `ranking`.

Temporary repositories and WARF_HOME. The seats answer from a table, in the text the Jev provider renders; the panel,
the session log and git are real. No model, no network.  Usage:  python tools/test_ranking.py
"""
import collections
import contextlib
import io
import itertools
import json
import math
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
os.environ["WARF_HOME"] = tempfile.mkdtemp(prefix="warf-ranking-home-")
os.environ["WARF_NO_BROWSER"] = "1"
for _var in ("TYPESAFE_API_KEY", "TYPESAFE_BASE_URL", "WARF_PROVIDER", "WARF_MODEL"):
    os.environ.pop(_var, None)

from warf import cli, orchestrator, vcs  # noqa: E402
from warf.providers import SystemOneProvider  # noqa: E402
from warf.state import AgentProfile, persona_hash, profile_path, save_profiles  # noqa: E402


def check(cond, what):
    print(f"  {'ok  ' if cond else 'FAIL'}  {what}")
    if not cond:
        raise SystemExit(1)


# ── the panel ────────────────────────────────────────────────────────────────

SEATS = ("BOUNDARY", "LOCATE", "CHECKLIST")


def panel(profile, *seats):
    """A profile with these seats, each (name, provider, question); a seat's persona is its name."""
    save_profiles(profile_path(profile, create=False), [
        AgentProfile(name=n, persona=n, provider=prov, model="m", question=q, persona_hash=persona_hash(n))
        for n, prov, q in seats])


panel("default", ("BOUNDARY", "jev", None), ("LOCATE", "jev", "locate"), ("CHECKLIST", "jev", "check"))
panel("words", ("BOUNDARY", "claude_cli", None), ("CHECKLIST", "claude_cli", None))
panel("mixed", ("LOCATE", "jev", "locate"), ("CHECKLIST", "claude_cli", None))

says = collections.defaultdict(lambda: (.2, .2, .2))   # change -> p(REJECT) per seat, or what its review raises
asked: list[tuple[str, str]] = []                      # (change, seat), in the order asked
inputs: list[str] = []                                 # what those seats were shown
shown: dict[str, str | None] = {}                      # change -> the commit context its seats got
answered_by = "jev-1.16.0"                             # the version that Jev reports
refreshed: list[int] = []


def readout(p):
    """A Jev answer as its provider renders it: (vote, reasoning)."""
    return orchestrator._parse_vote(SystemOneProvider._rendered(p, "answer", "jev-1.16.0"))


def fake_call_agent(persona, code, domain, **kw):
    change = (re.search(r"^\+(?://|#) change (\w+)", code, re.M) or re.search(r"^rename to (\S+)", code, re.M))[1]
    asked.append((change, persona))
    inputs.append(code)
    shown[change] = kw.get("commit_context")
    answer = says[change]
    if isinstance(answer, BaseException):
        raise answer
    if kw["provider"] == "claude_cli":                 # a text agent: a verdict, no probability
        return -1 if answer[0] > .5 else 1, "p(REJECT)=0.99, as a figure of speech", 10, 5, "claude_cli", "m"
    vote, reasoning = readout(answer[SEATS.index(persona)])
    return vote, reasoning, 10, 0, "jev", answered_by


def fake_refresh(*_):
    refreshed.append(1)
    print("<dashboards>")


real_call_agent = orchestrator._call_agent
orchestrator._call_agent = fake_call_agent
cli._refresh_html = fake_refresh


# ── repositories ─────────────────────────────────────────────────────────────

repo = Path()
where: dict[tuple[str, str], str] = {}                 # (short hash, file) -> change
clock = itertools.count()
answers: dict[tuple, str | RuntimeError] = {}          # git's, for WaRF: good until the repository changes
os.environ.update(GIT_CONFIG_COUNT="1", GIT_CONFIG_KEY_0="maintenance.auto", GIT_CONFIG_VALUE_0="false")
for _who in ("AUTHOR", "COMMITTER"):
    os.environ.update({f"GIT_{_who}_NAME": "Some Body", f"GIT_{_who}_EMAIL": "somebody@example.invalid"})


def git(*a):
    answers.clear()
    minute = next(clock)                               # commits a minute apart, so that "oldest first" is one order
    when = f"2026-01-01T{minute // 60:02d}:{minute % 60:02d}:00"
    return subprocess.run(["git", "-C", str(repo), *a], check=True, capture_output=True, text=True,
                          env={**os.environ, "GIT_AUTHOR_DATE": when, "GIT_COMMITTER_DATE": when}).stdout.strip()


def ask_git_once(args, cwd=None, run=vcs._run):
    """A process is the slow part of this test, and most runs ask git the same things about the same repository."""
    key = (*args, cwd)
    if key not in answers:
        try:
            answers[key] = run(args, cwd)
        except RuntimeError as exc:
            answers[key] = exc
    if isinstance(answers[key], RuntimeError):
        raise answers[key]
    return answers[key]


vcs._run = ask_git_once


def new_repo():
    global repo
    repo = Path(tempfile.mkdtemp(prefix="warf-ranking-repo-"))
    git("init", "-q")


def commit(files, message="private message"):
    """Commit files given as name -> (change, number of lines), or name -> text. A file's first line names its change,
    which is how a seat knows what to answer."""
    for name, content in files.items():
        if not isinstance(content, str):
            change, n = content
            mark, end = ("#", "") if name.endswith(".py") else ("//", ";")
            content = "".join(f"{line}\n" for line in [f"{mark} change {change}"]
                              + [f"{change}_{k} = {k}{end}" for k in range(1, n)])
        (repo / name).write_text(content, encoding="utf-8")
    git("add", "."); git("commit", "-qm", message)
    sha = (repo / ".git" / (repo / ".git" / "HEAD").read_text().split()[1]).read_text().strip()
    for name, content in files.items():
        where[sha[:8], name] = content[0]
    return sha


# ── the command ──────────────────────────────────────────────────────────────

class _Screen(io.StringIO):
    """stdout, with what a reader at a terminal has seen of it: what was flushed."""
    seen = ""

    def flush(self):
        self.seen = self.getvalue()


screen = _Screen()


def run(*argv):
    """`warf review-commit ...` on the current repository: (exit code, stdout, stderr)."""
    global screen
    for record in (asked, inputs, refreshed):
        record.clear()
    shown.clear()
    sys.argv = ["warf", "review-commit", *argv, "--repo", str(repo)]
    out, err = screen, _ = _Screen(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            cli.main()
            code = 0
        except SystemExit as exc:
            code = exc.code
    return code, out.getvalue(), err.getvalue()


def warf(*argv):
    """The same with --json: (exit code, the document). Anything else on stdout is no JSON and fails here."""
    code, out, err = run(*argv, "--json")
    if not out:
        check(False, f"{' '.join(argv)} --json gives a document: exit {code}, {err.strip().splitlines()[-1:]}")
    return code, json.loads(out)


def changes_asked():
    return list(dict.fromkeys(change for change, _ in asked))


def name(sha, file):
    return where.get((sha[:8], file), file)


def ranked(doc):
    return [name(r["commit"], r["file"]) for r in doc["ranking"]]


ROW = re.compile(r"^ +(\d+|-) +([+-]\d\.\d\d|-) +(\d+)  (APPROVE|REJECT) +(HIGH|MEDIUM|LOW) +([0-9a-f]{8})  (\S+)$", re.M)


def listed(text):
    """The rows of the printed list: (rank, risk, lines, change)."""
    return [(m[1], m[2], int(m[3]), name(m[6], m[7])) for m in ROW.finditer(text)]


def pointed_at(text):
    """What the printed list says below each of its rows: file -> lines."""
    found, below = {}, None
    for line in text[text.index("riskiest first"):].split("\n"):
        row = ROW.match(line)
        if row:
            below = found.setdefault(row[7], [])
        elif below is not None and line.startswith(" " * 8):
            below.append(line[8:])
        else:
            below = None
    return found


# ─────────────────────────────────────────────────────────────────────────────

print("\na range is reviewed commit by commit")
new_repo()
commit({"base.cc": ("base", 3)})
commit({"one.cc": ("A1", 3)})
commit({"two.cc": ("A2", 3)})
code, _, err = run("HEAD~2..HEAD")
why = next((line for line in err.splitlines() if "Error" in line), "")
check(code == 0 and changes_asked() == ["A1", "A2"],
      f"C++ files: the changes of both commits are reviewed (exit {code}, {changes_asked()} {why})")
commit({"one.py": ("A3", 3)})
commit({"two.py": ("A4", 3)})
code, _, err = run("HEAD~2..HEAD")
glued = sum("somebody@example.invalid" in text or "private message" in text for text in inputs)
check(code == 0 and changes_asked() == ["A3", "A4"] and glued == 0,
      f"Python files: no input holds a commit's author or message ({glued} of {len(inputs)} do)")
rest = "".join(f"int v{k};\n" for k in range(40))
commit({"password.cc": "// change A5\n" + rest})
commit({"password.cc": "// change A6\n" + rest})
code, doc = warf("HEAD~1..HEAD", "--context", "2")
check(doc["reviews"][0]["domain"] == "SECURITY", f"each change gets its own domain: {doc['reviews'][0]['domain']}")
check("int v1;" in inputs[0] and "int v2;" not in inputs[0], "--context sets the lines shown around a change")

print("\nwhich commits, in which order")
new_repo()
start = commit({"main.cc": ("B0", 3)})
trunk = git("rev-parse", "--abbrev-ref", "HEAD")
b1 = commit({"main.cc": ("B1", 3)})
git("checkout", "-qb", "side", start)
b2 = commit({"side.cc": ("B2", 3)})
commit({"notes.txt": "nothing to review\n"})
git("checkout", "-q", trunk)
git("merge", "-q", "--no-ff", "-m", "merge side", "side")
b5 = commit({"main.cc": ("B5", 3)})
code, doc = warf(f"{start}..HEAD")
check([r["artifact"] for r in doc["reviews"]] == [f"{b1}:main.cc", f"{b2}:side.cc", f"{b5}:main.cc"],
      f"every commit once, oldest first, the merge left out, a file changed twice is there twice: "
      f"{[name(*r['artifact'].split(':')) for r in doc['reviews']]}")
check(doc["mode"] == "range" and doc["range"] == f"{start}..HEAD" and doc["summary"]["total"] == 3,
      f"the document says it is a range ({doc['mode']}, {doc['summary']})")
at_first_diff, real_diff = [], cli.get_diff
cli.get_diff = lambda *a: at_first_diff.append(screen.seen) or real_diff(*a)
run(f"{start}..HEAD")
cli.get_diff = real_diff
check("Reading 4 commit(s)" in at_first_diff[0], "how many commits are read is on the screen before git reads them")
code, _, err = run("HEAD..HEAD")
check(code == 0 and asked == [], f"an empty range has nothing to review: exit {code}")
code, _, err = run("no-such-commit..HEAD")
check(code == 2 and asked == [] and "no-such-commit" in err, f"an unknown commit: exit {code}, git's message shown")
commit({"anchor.cc": ("B6", 3)}, "anchor of a search")
commit({"last.cc": ("B7", 3)})
for one in (":/pri..te", "HEAD^{/pri..te}", "HEAD^{/x{0,1}pri..te}", "HEAD@{2020-01-01..}", "HEAD^!"):
    code, doc = warf(one, "--force")                   # ".." in a search text or a date, and git's X^!
    check(doc["mode"] == "commit" and len(changes_asked()) == 1,
          f"{one} is one commit, not a range that ends there: {doc['mode']}, {changes_asked()}")
for some in ("HEAD@{1}..HEAD", "HEAD^{/anchor}..HEAD", ":/anchor..HEAD", ":/anchor..", ":/anchor...HEAD"):
    code, doc = warf(some, "--force")
    check(doc["mode"] == "range" and changes_asked() == ["B7"], f"{some} is a range: {doc['mode']}, {changes_asked()}")

print("\nrisk of a session")
from warf import ranking  # noqa: E402


def session(domain, *votes, **more):
    """The parts of a session record that carry votes: each a p(REJECT) of a Jev seat, or a text agent's words."""
    return {"domain": domain, "votes": [{"reasoning": v if isinstance(v, str) else readout(v)[1]} for v in votes],
            **more}


def close(got, want):
    return got is not None and math.isclose(got, want, abs_tol=1e-9)


ln4, ln1_5 = 1.3862943611198906, 0.4054651081081644    # p = 0.8 and p = 0.6
for domain, want in (("LOGIC", 0.5972531564093517), ("SECURITY", 1.0027182645175161), ("PERFORMANCE", 0.3965824609472003)):
    got = ranking.risk(session(domain, .8, .6, .5))
    check(close(got, want), f"{domain:<11} p = 0.8, 0.6, 0.5: {got:+.4f}")
check(close(ranking.risk(session("LOGIC", .8, .6)), (ln4 + ln1_5) / 2), "a seat that was not asked does not count")
check(close(ranking.risk(session("LOGIC", .8, "REJECT, p(APPROVE)=0.01 p(REJECT)=0.99")), ln4),
      "nor does a text agent, whatever its words say")
check(ranking.risk(session("LOGIC", "looks wrong")) is None, "without any stated probability there is no risk")
check(close(ranking.risk(session("LOGIC", 1.0)), math.log(99)) and close(ranking.risk(session("LOGIC", 0.0)), -math.log(99)),
      "certainty counts as 0.99, as in the calibration")
check(close(ranking.risk(session("LOGIC", .2, debate={"votes": session("LOGIC", .8)["votes"]})), ln4),
      "after a debate the seats' final answers count, those behind the verdict")

now = {"agent": "BOUNDARY", "model": "jev-1.16", "persona": "a", "reasoning": readout(.5)[1]}
was = {**now, "model": "jev-1.14"}
for other, want, what in ((now, [], "one version"), (was, ["BOUNDARY"], "another model"),
                          ({**now, "persona": "b"}, ["BOUNDARY"], "another persona"), ({**was, "agent": "LOCATE"}, [], "another seat"),
                          ({**was, "reasoning": "looks wrong"}, [], "another model that states no probability")):
    got = ranking.mixed_seats([{"votes": [now]}, {"votes": [other]}])
    check(got == want, f"a seat of two versions, {what}: {got}")

print("\nchanged lines of a patch, and risk per line")
PATCH = """diff --git a/q.sql b/q.sql
index 1111111..2222222 100644
--- a/q.sql
+++ b/q.sql
@@ -1,4 +1,5 @@ -- a heading
 kept
--- a removed comment
++++ an added line that starts with plus signs
+added
 kept
-last
\\ No newline at end of file
+last
\\ No newline at end of file
@@ -20 +21 @@
-x
+y
+outside of any hunk
"""
check(ranking.changed_lines(PATCH) == 7, f"three added and two removed, then one of each: {ranking.changed_lines(PATCH)}")
check(ranking.changed_lines("diff --git a/x.cc b/y.cc\nsimilarity index 100%\nrename from x.cc\nrename to y.cc\n") == 0,
      "a pure rename changes no line")
check(ranking.changed_lines("@@ -1,6 +1,4 @@\n+new\n kept\n kept\n kept\n-old\n-old\n-old\n") == 4, "a hunk is read to its last line")
check(ranking.changed_lines("@@ -3 +2,0 @@\n-old\n") == 1, "one line removed, without context")
check(close(ranking.risk_per_line(0.0, 9), .002), "risk 0 on nine lines: 2% over ten")
check(close(ranking.risk_per_line(math.log(49), 1), .25), "risk ln 49 on one line: even odds over two")

real_enrich = cli.enrich_patch


def plain_enrich(repo_, commit_, filepath, patch):
    """These files have no functions, so the patch is the input either way; the real one takes a git process each."""
    return patch


print("\nthe list")
cli.enrich_patch = plain_enrich
new_repo()
commit({"base.cc": ("base", 3)})
commit({"a.cc": ("one", 5), "b.cc": ("two", 2)})
commit({"c.cc": ("three", 40), "d.cc": ("four", 1)})
(repo / "base.cc").rename(repo / "moved.cc")
commit({"b.cc": ("five", 2)})                          # two lines out, two in; and a pure rename
RANGE = ("HEAD~3..HEAD", "--domain", "LOGIC")
says.update({"one": (.99, .6, .6), "two": (.2, .3, .2), "three": (.9, .9, .9), "four": (.5, .5, .5),
             "five": (.5, .5, .5), "moved.cc": (.4, .99, .4)})
IN_ORDER = ["one", "two", "three", "four", "five", "moved.cc"]          # as reviewed
BY_RISK = ["three", "one", "four", "five", "moved.cc", "two"]           # "four" and "five" are equal
PER_LINE = ["one", "four", "five", "three", "two", "moved.cc"]
code, doc = warf(*RANGE)
check([name(*r["artifact"].split(":")) for r in doc["reviews"]] == IN_ORDER, "the reviews stay in the order of the review")
check(ranked(doc) == BY_RISK, f"the ranking goes by risk, equal ones in the order of the review: {ranked(doc)}")
check([r["risk"] for r in doc["ranking"]] == [2.1972, 1.802, 0.0, 0.0, -.4055, -1.2066],
      f"with its values, a rename without LOCATE, which abstains: {[r['risk'] for r in doc['ranking']]}")
check([r["lines"] for r in doc["ranking"]] == [40, 5, 1, 4, 0, 2], f"and lines: {[r['lines'] for r in doc['ranking']]}")
by_id = {r["session_id"]: r for r in doc["reviews"]}
check(len(by_id) == 6 and all(by_id[r["session_id"]]["artifact"] == f"{r['commit']}:{r['file']}"
                              and by_id[r["session_id"]]["decision"] == r["decision"]
                              and by_id[r["session_id"]]["confidence"] == r["confidence"] for r in doc["ranking"]),
      "each row names its session, commit, file and verdict")
check(len(refreshed) == 1, f"the dashboards are refreshed once, not per commit: {len(refreshed)}")
code, text, _ = run(*RANGE)
check(listed(text) == [("1", "+2.20", 40, "three"), ("2", "+1.80", 5, "one"), ("3", "+0.00", 1, "four"),
                       ("4", "+0.00", 4, "five"), ("5", "-0.41", 0, "moved.cc"), ("6", "-1.21", 2, "two")],
      f"the same for a human: {[row[3] for row in listed(text)]}")
check(0 < text.index("<dashboards>") < text.index("riskiest first"), "at the very end of the output")
check("more: --top" not in text and "Flagged:" not in text, "with nothing left out, and in place of the block of rejected files")
check(re.search(r"^  [0-9a-f]{8}  c\.cc +\[already reviewed: REJECT", text, re.M) is not None, "a progress line names the commit")
check("panel" not in text, "one version of the panel needs no remark")
code, text, _ = run(*RANGE, "--top", "2")
check([row[3] for row in listed(text)] == BY_RISK[:2] and "4 more: --top 0 shows all" in text, "--top 2 shows two rows")
code, doc_top = warf(*RANGE, "--top", "2")
check(ranked(doc_top) == BY_RISK, "but --json holds them all")
code, text, _ = run(*RANGE, "--per-line")
check([row[3] for row in listed(text)] == PER_LINE and "risk per line" in text,
      f"--per-line: risk per changed line, and last what has no line to read: {[row[3] for row in listed(text)]}")
code, doc_line = warf(*RANGE, "--per-line")
check(ranked(doc_line) == PER_LINE and (doc["sorted_by"], doc_line["sorted_by"]) == ("risk", "risk_per_line"),
      f"--json says which order it is: {doc['sorted_by']}, {doc_line['sorted_by']}")
check(sorted(r["risk"] for r in doc_line["ranking"]) == sorted(r["risk"] for r in doc["ranking"]), "the risks are the same")
code, doc_log = warf(*RANGE, "--aggregate", "logodds")
check(len(asked) > 0 and [r["risk"] for r in doc_log["ranking"]] == [r["risk"] for r in doc["ranking"]],
      "how the votes are combined changes the verdicts, not the risks")
run(*RANGE, "--force", "--commit-context")
check("change two" in shown["one"] and "change three" not in shown["one"] and "change four" in shown["three"]
      and "change two" not in shown["three"], "--commit-context shows a change the rest of its own commit")
code, text, _ = run(*RANGE, "--force", "--verbose")
check(re.search(r"── [0-9a-f]{8}:c\.cc  \[LOGIC\]", text) is not None, "--verbose names the commit of each file")
answered_by = "jev-1.17.0"
warf("HEAD~1..HEAD", "--force", "--domain", "LOGIC")
code, text, _ = run(*RANGE)
remark = next((line for line in text[text.index("riskiest first"):].splitlines() if "panel" in line), "no remark")
check(asked == [] and "BOUNDARY, CHECKLIST, LOCATE" in remark, f"reviews by two versions of Jev in one list: {remark.strip()}")
code, text, _ = run(*RANGE, "--top", "1")
check("by the same panel" in text, "the rows that --top leaves out count for this remark")
answered_by = "jev-1.16.0"

print("\nseats that state no probability")
code, doc = warf(*RANGE, "--profile", "words")
check([r["risk"] for r in doc["ranking"]] == [None] * 6 and ranked(doc) == ["one", "three", "two", "four", "five", "moved.cc"],
      f"text agents only: no risk, the rejected ones first: {ranked(doc)}")
code, text, _ = run(*RANGE, "--profile", "words", "--top", "0")
check([row[3] for row in listed(text)] == ranked(doc) and all(row[:2] == ("-", "-") for row in listed(text))
      and "riskiest first" not in text and "no seat stated a probability" in text, "the output names them all the same")
code, text, _ = run(*RANGE, "--profile", "words", "--top", "2")
check([row[3] for row in listed(text)] == ["one", "three"] and "4 more: --top 0 shows all" in text, "--top 2 limits them as well")
code, text, _ = run(*RANGE, "--profile", "mixed")
rows = listed(text)
check([row[3] for row in rows] == ["three", "one", "four", "five", "two", "moved.cc"] and rows[-1][:2] == ("-", "-")
      and rows[-2][0] == "5" and text.index("no seat stated a probability") > text.index("riskiest first"),
      f"a rename, on which the only Jev seat abstains, is named below the list: {rows[-1]}")

print("\nerrors")
new_repo()
base = commit({"base.cc": ("base", 3)})
for k in range(1, 9, 2):
    tip = commit({f"e{k}.cc": (f"E{k}", 3), f"e{k + 1}.cc": (f"E{k + 1}", 3)})
FOUR = (f"{base}..{tip}",)
down = RuntimeError("\nprovider down\nand more about it")
says.update({f"E{k}": down for k in range(2, 9)})
code, doc = warf(*FOUR)
check(changes_asked() == ["E1", "E2", "E3", "E4"], f"three errors in a row stop the run across commits: {changes_asked()}")
check(code == 2 and doc["summary"]["error"] == 7 and doc["summary"]["total"] == 8 and ranked(doc) == ["E1"],
      f"exit 2, and what was not reviewed counts as an error ({code}, {doc['summary']})")
check([name(*r["artifact"].split(":")) for r in doc["reviews"] if r["decision"] == "ERROR"] == [f"E{k}" for k in range(2, 9)]
      and doc["reviews"][-1]["error"] == "not reviewed: the run stopped before it", "each is named with its commit")
code, text, _ = run(*FOUR)
below = text[text.index("Not reviewed"):]
check(all(f"  {sha}  {file}  " in below for (sha, file), change in where.items() if change in {f"E{k}" for k in range(2, 9)})
      and "provider down" in below and "goes on from there" in text, "the same for a human, below the list")
check("more about it" not in below, "an error of several lines takes one row")
code, text, _ = run(*FOUR, "--top", "3")
check(text[text.index("Not reviewed"):].count("not reviewed: ") == 0 and "4 more: --top 0 shows all" in text, "--top 3 limits these rows too")
code, text, _ = run(*FOUR, "--aggregate", "learned")   # without labels its reviews are logged as logodds: not found again
check("Stopped" in text and "goes on from there" not in text, "with --aggregate learned the output does not promise that")
says.update({"E7": (.2, .2, .2), "E8": (.7, .8, .6)})
warf("HEAD")
code, doc = warf(*FOUR)
check(changes_asked() == ["E2", "E3", "E4"] and ranked(doc) == ["E8", "E1", "E7"] and doc["summary"]["error"] == 5,
      f"a finished review behind the stop still counts and is listed: {ranked(doc)}, {doc['summary']}")
says["E2"] = KeyboardInterrupt()
on_screen = {}                                         # file -> what was on the screen when its input was prepared
cli.enrich_patch = lambda repo_, commit_, file, patch: (patch, on_screen.setdefault(file, screen.seen))[0]
code, text, _ = run(*FOUR)
cli.enrich_patch = plain_enrich
check([row[3] for row in listed(text)] == ["E8", "E1", "E7"] and "Stopped by user" in text and "quota" not in text
      and "  5 file(s) not reviewed." in text, f"after Ctrl+C too: {[row[3] for row in listed(text)]}")
check("Stopped by user" in on_screen["e8.cc"] and "e3.cc" not in on_screen,
      "which is on the screen before the log is searched, and only for files it knows")
says.update({"E2": down, "E4": (.2, .2, .2)})
code, doc = warf(*FOUR)
check(changes_asked() == ["E2", "E3", "E4", "E5", "E6"] and code == 2 and doc["summary"]["error"] == 4,
      f"errors with a review in between do not stop it ({code}, {doc['summary']})")
code, again = warf(*FOUR)
check(changes_asked() == ["E2", "E3", "E5", "E6"] and again["ranking"] == doc["ranking"],
      f"nor with a finished review in between: a rerun with the same errors gives the same list: {ranked(again)}")
says.update({f"E{k}": (.2, .2, .2) for k in range(2, 9)})
code, doc = warf(*FOUR)
check(changes_asked() == ["E2", "E3", "E5", "E6"] and code == 1 and len(doc["ranking"]) == 8,
      f"the next run reviews only what is missing: {changes_asked()} (exit {code})")

from warf.providers import InputTooLong  # noqa: E402

too_long = RuntimeError("[jev/m] the input exceeds the model's context")
too_long.__cause__ = InputTooLong("the input exceeds the model's context")
says.update({f"E{k}": too_long for k in range(2, 7)})
code, doc = warf(*FOUR, "--force")
check(changes_asked()[-1] == "E8" and code == 2 and doc["summary"]["error"] == 5,
      f"files too long for the model do not stop it, or no rerun would get past them ({code}, {doc['summary']})")
says["E6"], says["E7"], says["E8"] = down, down, too_long
code, doc = warf(*FOUR, "--force")
says["E8"] = down
check(doc["summary"]["error"] == 7 and changes_asked()[-1] == "E8", "nor is such a file the third after two errors")
says["E5"], says["E6"], says["E7"], says["E8"] = down, too_long, down, down
commit({"last.cc": ("E9", 3)})
code, doc = warf(f"{base}..HEAD", "--force")
check(changes_asked()[-1] == "E8" and doc["reviews"][-1]["error"].startswith("not reviewed"),
      f"three errors with such a file among them still stop the run: {changes_asked()}")
commit({f"long{k}.cc": (f"L{k}", 3) for k in range(1, 5)})
says.update({f"L{k}": too_long for k in range(1, 5)})
code, doc = warf("HEAD")
check(changes_asked() == ["L1", "L2", "L3"] and code == 2 and doc["summary"]["error"] == 4,
      f"in a single commit three of them stop it, as before: {changes_asked()}")
says["L4"] = (.7, .8, .6)
warf("HEAD~1..HEAD")
code, doc = warf("HEAD")
check(changes_asked() == ["L1", "L2", "L3"] and doc["summary"]["error"] == 3 and doc["summary"]["reject"] == 1,
      f"where a finished review behind the stop still counts too: {doc['summary']}")
commit({f"t{k}.cc": (f"T{k}", 3) for k in range(1, 6)})
says.update({f"T{k}": down for k in (1, 2, 4, 5)})
warf("HEAD")
code, doc = warf("HEAD")
check(changes_asked() == ["T1", "T2", "T4", "T5"] and doc["summary"]["reused"] == 1,
      f"and one between errors ends their row: {changes_asked()}")
says.update({f"E{k}": (.2, .2, .2) for k in range(2, 9)})


unreadable = {"e3.cc", "e4.cc", "e5.cc"}


def broken_enrich(repo_, commit_, filepath, patch):
    if filepath in unreadable:
        raise IndexError()                             # an exception without a message must not pass as no error
    return patch


cli.enrich_patch = broken_enrich
code, doc = warf(*FOUR, "--force")
check(changes_asked() == ["E1", "E2", "E6", "E7", "E8"] and code == 2 and doc["summary"]["error"] == 3,
      f"a file that cannot be prepared is one error, and three in a row do not stop the run ({code}, {doc['summary']})")
code, text, _ = run(*FOUR, "--force", "--verbose")
check(re.search(r"e4\.cc +ERROR", text) is not None and "IndexError" in text[text.index("Not reviewed"):],
      "and it is named, in --verbose too")
cli.enrich_patch = plain_enrich
says["E3"] = KeyboardInterrupt()
code, doc = warf(*FOUR, "--force")
check(code == 2 and ranked(doc) == ["E1", "E2"] and doc["summary"]["error"] == 6,
      f"Ctrl+C: what was reviewed is listed, the rest counts as an error ({code}, {doc['summary']})")
says["E3"] = (.2, .2, .2)
new_repo()
commit({f"old{k}.cc": (f"base{k}", 3) for k in range(3)})
for k in range(3):
    (repo / f"old{k}.cc").rename(repo / f"new{k}.cc")
commit({"z.cc": ("Z", 3)})
code, doc = warf("HEAD~1..HEAD", "--agents", "LOCATE")
check(changes_asked() == ["Z"] and doc["summary"]["error"] == 3,
      f"nor do three changes on which every seat abstains ({doc['summary']})")
says.update({f"new{k}.cc": subprocess.TimeoutExpired("claude", 1) for k in range(3)})
code, doc = warf("HEAD~1..HEAD", "--profile", "mixed")
check("Z" not in changes_asked() and doc["summary"]["error"] == 4,
      f"but three on which one seat abstains and the other times out do: the next run may get its answer ({doc['summary']})")
cli.enrich_patch = real_enrich

print("\nwhere to look")
# Here the seats are real, from Jev's probabilities to the list; only the request is not sent.
QUESTIONS = ("Does it leak?", "Does it overflow, or wrap around: an index, a size or a counter that grows past the end of its type, or below 0?",
             "Does it race?")
save_profiles(profile_path("default", create=False), [
    AgentProfile(name=n, persona=text, provider="jev", model="m", question=q, persona_hash=persona_hash(text))
    for n, text, q in (("BOUNDARY", "BOUNDARY", None), ("WHERE", "Which added line is wrong?", "locate"),
                       ("ASK", "\n".join(QUESTIONS), "check"))])        # the question decides, not the seat's name
finds = {}                                             # change -> (LOCATE's line, its p(REJECT), p(YES) per question)


def fake_ask(self, model, state, instructions, criteria, timeout):
    change = re.search(r"^\+(?:\[L\d+\] )?// change (\w+)", state, re.M)[1]
    asked.append((change, "/".join(criteria)[:7]))
    k, p, yes = finds[change]
    answers_ = ([{"YES": y, "NO": 1 - y} for y in yes] if "YES" in criteria else
                [{**dict.fromkeys(criteria, 0.0), f"L{k}": p, "NONE": 1 - p}] if "NONE" in criteria else
                [{"APPROVE": .5, "REJECT": .5}])
    ids = self._question_ids(len(answers_))
    return {"model": "jev-1.16.0", "answers": {i: {"choice": max(a, key=a.get), "probabilities": a}
                                               for i, a in zip(ids, answers_)}}


orchestrator._call_agent = real_call_agent
os.environ.update(TYPESAFE_API_KEY="none", TYPESAFE_BASE_URL="http://127.0.0.1:9")   # nobody listens there
SystemOneProvider._ask = fake_ask
new_repo()
old_text = [f"int a{k} = {k};" for k in range(1, 61)]
new_text = old_text[:]
new_text[49:50] = ["// change W", "    int x = 1;", "++a50;"]          # one line becomes three, the last a "+++a50;"
new_text[29:31] = []                                                    # two lines go
new_text[9:9] = ["int y = 2;", "", "\tint z = 3;\f"]                    # three are new, one of them empty
new_text.append("int last = 4;")                                        # and one without a newline behind it
commit({"w.cc": "".join(f"{line}\n" for line in old_text), "other.cc": ("base", 2)})
commit({"w.cc": "\n".join(new_text), "other.cc": ("V", 3)})
finds.update(W=(1, .9, (.1, .1, .1)), V=(1, .5, (.4, .4, .4)))
wrong = []
for k, number in enumerate((10, 11, 12, 51, 52, 53, 64), 1):
    finds["W"] = (k, .9, (.1, .1, .1))
    code, text, _ = run("HEAD~1..HEAD", "--force", "--context", "2")    # each place is a hunk of its own
    want = [f"line {number}: {new_text[number - 1].strip()}"]
    if [line.rstrip() for line in pointed_at(text).get("w.cc", [])] != [line.rstrip() for line in want]:
        wrong.append((k, want, pointed_at(text).get("w.cc")))
check(wrong == [], f"each row names LOCATE's line by its number in the file, whichever added line it is: {wrong[:2]}")
check(pointed_at(text)["other.cc"] == [],
      f"nothing is named by a LOCATE that finds none (p = 0.50), or a checklist without a yes: {pointed_at(text)}")
finds.update(W=(5, .51, (.2, .6, .9)), V=(2, .4, (.51, .1, .1)))
code, text, _ = run("HEAD~1..HEAD", "--force")
WANT = {"w.cc": ["line 52: int x = 1;", "yes: Does it overflow, or wrap around: an index, a size or a counter that grows past the end of i...",
                 "yes: Does it race?"], "other.cc": ["yes: Does it leak?"]}
check(pointed_at(text) == WANT, f"then the questions answered yes: {pointed_at(text)}")
code, doc = warf("HEAD~1..HEAD")
check(asked == [] and {r["file"]: (r["look_at"], r["yes"]) for r in doc["ranking"]}
      == {"w.cc": ([{"line": 52, "text": "int x = 1;"}], list(QUESTIONS[1:])), "other.cc": ([], [QUESTIONS[0]])},
      f"--json has both, the questions in full, and a finished review keeps them: "
      f"{[(r['look_at'], r['yes']) for r in doc['ranking']]}")
code, text, _ = run("HEAD")
code, doc = warf("HEAD")
check(asked == [] and "line 52" not in text and "yes:" not in text
      and f"\n[Q2] {QUESTIONS[1]}\n[Q3] {QUESTIONS[2]}" in "".join(v["reasoning"] for r in doc["reviews"] for v in r["votes"]),
      "a single commit prints neither; the questions stand in its votes, as in the log")
code, text, _ = run("HEAD~1..HEAD", "--top", "1")
check(pointed_at(text) == {"w.cc": WANT["w.cc"]} and "1 more: --top 0 shows all" in text,
      f"--top counts changes, not lines of the output: {pointed_at(text)}")
log = Path(os.environ["WARF_HOME"], "sessions.jsonl")
log.write_text(re.sub(r"\\n\[Q\d+\] [^\\\"]*", "", log.read_text(encoding="utf-8")), encoding="utf-8")
code, text, _ = run("HEAD~1..HEAD")
check(asked == [] and pointed_at(text) == {"w.cc": WANT["w.cc"][:1], "other.cc": []},
      f"a review logged before the questions were kept names its line only: {pointed_at(text)}")
LONG = f"int \x1b[31mred\x07\u202e = {'1 + ' * 60}1;"                     # U+202E turns the text behind it around
commit({"long.cc": f"// change U\n{LONG}\n"})
finds["U"] = (2, .9, (.1, .1, .1))
code, text, _ = run("HEAD~1..HEAD")
row = pointed_at(text)["long.cc"][0]
check(row.startswith("line 2: int  [31mred   = 1 + 1") and row.endswith("...") and len(row) == 100
      and "\x1b" not in text and "\u202e" not in text,
      f"a long line is cut, and no control character of the code reaches the terminal ({len(row)}): {row[:40]!r}")
code, doc = warf("HEAD~1..HEAD")
check(doc["ranking"][0]["look_at"] == [{"line": 2, "text": LONG[:120]}],
      f"--json has it as in the file, up to 120 characters: {doc['ranking'][0]['look_at']}")
commit({"feed.cc": "// change T\nint a;\f[L999] int b;\n"})               # the log breaks a line at a page break too
finds["T"] = (2, .9, (.1, .1, .1))
code, text, err = run("HEAD~1..HEAD")
check(code != 2 and pointed_at(text) == {"feed.cc": ["line 2: int a;"]},
      f"code behind a page break is not taken for another named line: exit {code}, {err.strip().splitlines()[-1:]}")
commit({"mac.cc": "// change S\nint a; /* x\r@@ -1,30 +1,30 @@\r+b\r*/\nint c;\nint d;\n"})
finds["S"] = (5, .9, (.1, .1, .1))
code, text, err = run("HEAD~1..HEAD")
check(code != 2 and [line.split(": ")[1] for line in pointed_at(text)["mac.cc"]] == ["int d;"],
      f"LOCATE and the list count the added lines alike, however odd the diff: exit {code}, {err.strip().splitlines()[-1:]}")
votes = [{"label": "REJECT", "question": q, "reasoning": f"p(REJECT)=0.9000\n{found}"} for q, found in
         (("locate", "[L1] first"), ("locate", "[L4] last"), ("check", "[Q1] Leak?"), ("check", "[Q1] Race?"))]
check(ranking.where_to_look({"votes": votes}, PATCH)
      == ([{"line": 2, "text": "first"}, {"line": 21, "text": "last"}], ["Leak?", "Race?"]),
      f"every seat with a question counts, and so does a hunk of one line: {ranking.where_to_look({'votes': votes}, PATCH)}")
check(ranking.where_to_look({"votes": [{"label": "REJECT", "reasoning": "[L1] is wrong\n[Q1] and so on"}]}, PATCH) == ([], []),
      "a text agent's words name nothing, whatever they look like")
orchestrator._call_agent = fake_call_agent
for _var in ("TYPESAFE_API_KEY", "TYPESAFE_BASE_URL"):
    del os.environ[_var]
panel("default", ("BOUNDARY", "jev", None), ("LOCATE", "jev", "locate"), ("CHECKLIST", "jev", "check"))

print("\nreruns")
new_repo()
commit({"r.cc": ("R0", 3)})
commit({"r.cc": ("R1", 3)})
commit({"r.cc": ("R0", 3)})                            # reverts
commit({"r.cc": ("R1", 3)})                            # and applies the same change again
says["R1"] = (.7, .8, .6)
code, doc = warf("HEAD~3..HEAD")
check(changes_asked() == ["R1", "R0"] and len(asked) == 6 and doc["summary"]["reused"] == 1,
      f"the same change again in the range is not asked again: {[c for c, _ in asked]}")
check(len(doc["ranking"]) == 3 and doc["ranking"][0]["session_id"] == doc["ranking"][1]["session_id"]
      and doc["ranking"][0]["commit"] != doc["ranking"][1]["commit"], "both commits are listed, with that one session")
says["R1"] = (.1, .1, .1)                              # would show if a seat were asked
code, again = warf("HEAD~3..HEAD")
check(asked == [] and again["ranking"] == doc["ranking"] and again["summary"]["reused"] == 3,
      f"a rerun asks no seat and gives the same list ({len(asked)} asked)")
code, single = warf("HEAD")
check(asked == [] and single["reviews"][0]["session_id"] == doc["ranking"][0]["session_id"],
      "a single commit reuses the range's review of it")

print("\nexit codes")
new_repo()
commit({"base.cc": ("base", 3)})
commit({"f.cc": ("F1", 3)})
commit({"g.cc": ("F2", 3)})
says.update({"F1": (.9, .9, .9), "F2": (.1, .1, .1)})
for floor, want in (("LOW", 1), ("MEDIUM", 1), ("HIGH", 0)):
    code, doc = warf("HEAD~2..HEAD", "--fail-on", floor)
    check(code == want and doc["summary"]["failing"] == want, f"a REJECT MEDIUM with --fail-on {floor}: exit {code}")
says.update({"F1": (.95, .95, .95), "F2": (.05, .05, .05)})
for version, level, want in (("jev-1.16", "HIGH", 1), ("jev-1.14", "MEDIUM", 0)):
    answered_by = version
    code, doc = warf("HEAD~2..HEAD", "--fail-on", "HIGH", "--aggregate", "logodds", "--force")
    check(code == want and [(r["decision"], r["confidence"]) for r in doc["ranking"]] == [("REJECT", level), ("APPROVE", level)],
          f"logodds without labels on {version}: {level}, exit {code} with --fail-on HIGH")
answered_by = "jev-1.16.0"

print("\na single commit is as before")
code, doc = warf("HEAD~1")
check(doc["mode"] == "commit" and list(doc) == ["schema", "mode", "commit", "repo", "fail_on", "summary", "reviews"],
      f"its document has no ranking: {list(doc)}")
code, text, _ = run("HEAD~1")
check(listed(text) == [] and "Flagged:" in text and "riskiest" not in text, "and its output no list")

print("\nrefusals: exit 2 before any seat is asked")
for argv, needle in ((("HEAD~2..HEAD", "--oracle", "APPROVE"), "--oracle"), (("HEAD", "--top", "5"), "--top"),
                     (("HEAD", "--top", "0"), "--top"), (("HEAD", "--per-line"), "--per-line"),
                     (("HEAD~2..HEAD", "--top", "-1"), "0 (all)"), (("HEAD~2..HEAD", "--top", "few"), "0 (all)"),
                     (("no-such-commit..HEAD", "--top", "5"), "no-such-commit")):
    code, out, err = run(*argv, "--force")
    last = (err.splitlines() or ["not refused"])[-1]
    check(code == 2 and asked == [] and out == "" and needle in last, f"{' '.join(argv)}: {last[:90]}")
repo = Path(tempfile.gettempdir(), "warf-ranking-no-such-folder")
code, _, err = run("HEAD~1..HEAD")
check(code == 2 and asked == [], f"a folder that does not exist: exit {code}, {err.strip()[:90]}")
repo = Path(tempfile.mkdtemp(prefix="warf-ranking-svn-"))
(repo / ".svn").mkdir()
code, _, err = run("100..110")
check(code == 2 and asked == [] and "needs a git repository" in err, f"a range in an SVN checkout: {err.strip()[:110]}")

print("\nmore than 20 changes (the 'Continue? (y/N)' prompt)")


class _Terminal(io.StringIO):
    """stdin of someone at a terminal, with the answer they type."""

    def isatty(self):
        return True


cli.enrich_patch = plain_enrich
new_repo()
commit({"base.cc": ("base", 3)})
for k, n in enumerate((7, 7, 6, 1)):
    commit({f"m{k}{j}.cc": (f"M{k}{j}", 3) for j in range(n)})
ALL = ("HEAD~4..HEAD",)
prepared: list[str] = []                               # files whose input was prepared, which takes a git process each
cli.enrich_patch = lambda repo_, commit_, file, patch: (patch, prepared.append(file))[0]
sys.stdin = _Terminal("n\n")
code, text, _ = run(*ALL)
cli.enrich_patch = plain_enrich
check("Found 21 changed files in 4 commits." in text and "Continue?" in text and "21 file(s) not reviewed" in text
      and asked == [] and code == 2, f"at a terminal it asks; declining reviews nothing and exits 2 ({code}, {len(asked)})")
check(prepared == [], f"files without any review in the log do not delay the question: {len(prepared)} prepared for it")
sys.stdin = _Terminal("")                              # no answer: stdin from NUL, which Windows calls a terminal
code, text, _ = run(*ALL)
check(asked == [] and code == 2 and "--json reviews without asking" in text, f"no answer is no review either ({code})")
sys.stdin = _Terminal("n\n")
code, text, _ = run("HEAD~4..HEAD~1")
check(len(changes_asked()) == 20 and "Continue?" not in text, f"20 changes are reviewed without asking ({len(changes_asked())})")
sys.stdin = _Terminal("n\n")
code, text, _ = run(*ALL)
check("20 already reviewed, 1 remaining" in text and "  1 file(s) not reviewed" in text and asked == [] and code == 2,
      f"the question names what is left to review ({code})")
cli.enrich_patch, unreadable = broken_enrich, {"m00.cc"}
sys.stdin = _Terminal("n\n")
code, text, _ = run(*ALL)
cli.enrich_patch = plain_enrich
check("19 already reviewed, 2 remaining" in text, "a file that cannot be prepared is left as well")
sys.stdin = _Terminal("n\n")
code, doc = warf(*ALL)
check(len(doc["ranking"]) == 21 and len(changes_asked()) == 1, f"--json never asks ({len(doc['ranking'])} in the ranking)")
sys.stdin = _Terminal("n\n")
code, text, _ = run(*ALL)
check("Continue?" not in text and code == 0 and len(listed(text)) == 20 and asked == [],
      f"nor does a finished range: it gives the list again ({code}, {len(listed(text))} rows)")
sys.stdin = _Terminal("y\n")
code, text, _ = run(*ALL, "--force")
check(len(changes_asked()) == 21 and len(listed(text)) == 20 and "1 more: --top 0 shows all" in text,
      f"answering y reviews them; the list shows 20 rows ({len(changes_asked())}, {len(listed(text))})")
sys.stdin = io.StringIO("")                            # a script or CI job: nobody can answer
code, text, _ = run(*ALL, "--force", "--top", "0")
check(len(changes_asked()) == 21 and "Continue?" not in text and len(listed(text)) == 21 and "more: --top" not in text,
      f"without a terminal there is no prompt; --top 0 shows every row ({len(listed(text))})")
sys.stdin = sys.__stdin__
print("\nall ranking checks passed")
