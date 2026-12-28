"""Deliberate breaks of what the list says about where to look: one at a time, in a copy of the package. The tests must
fail on each.   python mutants.py            # Python 3.14; no model, no network; mutants.log"""
import os
import shutil
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CLI, RANK, PROV, QUES = (f"warf/{m}.py" for m in ("cli", "ranking", "providers", "questions"))
MUTANTS = [
    # which line, and its number
    ("the line of a LOCATE that finds none is shown", RANK, ' if vote["label"] == "REJECT" else []', ""),
    ("the added line before the named one", RANK, "added[int(k) - 1]", "added[int(k) - 2]"),
    ("the added line behind the named one", RANK, "added[int(k) - 1]", "added[int(k) % len(added)]"),
    ("every hunk starts at line 1", QUES, "int(header[2])", "1"),
    ("a hunk header without a count starts at line 1", QUES, "int(header[2])", "int(header[2] if header[3] else 1)"),
    ("a removed line moves the number", QUES, 'number += sign != "-"', "number += 1"),
    ("an added line does not move the number", QUES, 'number += sign != "-"', 'number += sign == ""'),
    ("a kept line does not move the number", QUES, 'number += sign != "-"', 'number += sign == "+"'),
    ("removed lines get a number too", RANK, 'in diff_lines(patch) if sign == "+"]', "in diff_lines(patch) if sign]"),
    ("an empty line cannot be named", RANK, "?(.*)$", "?(.+)$"),
    ("a text agent's words name a line", RANK, 'if vote.get("question") == "locate":', 'if vote.get("question") != "check":'),
    ("a text agent's words are a question", RANK, 'elif vote.get("question") == "check":', "else:"),
    ("a seat is known by its name", RANK, 'if vote.get("question") == "locate":', 'if vote.get("agent") == "LOCATE":'),
    ("only the last of two LOCATE seats counts", RANK, "look_at += [", "look_at = ["),
    ("code behind a page break names a line as well", RANK, "in named[:1]]", "in named]"),
    # the count of changed lines, by the same reading of the diff
    ("the no-newline mark counts as a line", QUES, r"""elif inside and not line.startswith("\\"):""", "elif inside:"),
    ("removed lines are not counted", RANK, 'sum(sign != "" for', 'sum(sign == "+" for'),
    ("added lines are not counted", RANK, 'sum(sign != "" for', 'sum(sign == "-" for'),
    ("an added line counts for the old side too", QUES, 'old_left -= sign != "+"', "old_left -= 1"),
    ("a removed line counts for the new side too", QUES, 'new_left -= sign != "-"', "new_left -= 1"),
    ("a header without an old count means none", QUES, "int(header[1] or 1)", "int(header[1] or 0)"),
    ("a header without a new count means none", QUES, "int(header[3] or 1)", "int(header[3] or 0)"),
    ("the model does not see the blanks before a line", QUES, "{line[1:]}", "{line[1:].strip()}"),
    ("lines outside of a hunk are counted", QUES, "inside = not header and (old_left > 0 or new_left > 0)", "inside = not header"),
    # the questions
    ("a question at 50% counts as a yes", PROV, 'if float(probs["YES"]) > 0.5:', 'if float(probs["YES"]) >= 0.5:'),
    ("the questions are numbered from 0", PROV, "[Q{k + 1}]", "[Q{k}]"),
    ("always the first question's text", PROV, "{texts[k]}", "{texts[0]}"),
    ("the only question of a seat is not kept", PROV, '+ "".join(yes),', '+ "".join(yes if len(texts) > 1 else []),'),
    ("no question is kept", PROV, ' + "".join(yes),', ","),
    ("only the first yes is shown", RANK, "for _, question in named]", "for _, question in named[:1]]"),
    ("only the last of two checklists counts", RANK, "yes += [question", "yes = [question"),
    # the output
    ("a finished review does not know its patch", CLI, "reused=True, commit=commit, lines=changed_lines(patch), patch=patch)", "reused=True, commit=commit, lines=changed_lines(patch))"),
    ("a new review does not know its patch", CLI, "record=record, commit=commit, lines=changed_lines(patch), patch=patch,", "record=record, commit=commit, lines=changed_lines(patch),"),
    ("a finished review has no lines", CLI, "reused=True, commit=commit, lines=changed_lines(patch), patch=patch)", "reused=True, commit=commit, patch=patch)"),
    ("control characters of the code reach the terminal", CLI, '"".join(c if c.isprintable() else " " for c in text)', "text"),
    ("only ASCII control characters are replaced", CLI, 'c if c.isprintable() else " "', 'c if c >= " " else " "'),
    ("a long line is not cut", CLI, 'return text if len(text) <= width else text[:width - 3] + "..."', "return text"),
    ("a cut line does not say so", CLI, 'text[:width - 3] + "..."', "text[:width]"),
    ("the provider does not cut the line", PROV, "{lines[best][:120]}", "{lines[best]}"),
    ("the questions stand above the line", CLI, """below = [f"line {x['line']}: {x['text']}" for x in look_at] + [f"yes: {question}" for question in yes]""",
     """below = [f"yes: {question}" for question in yes] + [f"line {x['line']}: {x['text']}" for x in look_at]"""),
    ("--top counts the lines below a change", CLI, "*rows[:top or None], sep", r'*"\n".join(rows).split("\n")[:top or None], sep'),
    ("--json does not name the line", CLI, '"look_at": look_at', '"look_at": []'),
    ("--json cuts and cleans the line", CLI, '"look_at": look_at', '"look_at": [{**x, "text": _one_line(x["text"])} for x in look_at]'),
    ("--json does not name the questions", CLI, '"yes": yes}', '"yes": []}'),
    ("--json cuts the questions", CLI, '"yes": yes}', '"yes": [_one_line(x) for x in yes]}'),
]
out = []


def say(s):
    out.append(s); print(s, flush=True)


def shorten(tree):
    """tools/test_ranking.py with its helpers and only the parts this change needs: 5 instead of 15 seconds."""
    start, *parts = (tree / "tools/test_ranking.py").read_text(encoding="utf-8").split('\nprint("\\n')
    parts = [p for p in parts if p.startswith(("risk of a session", "changed lines of a patch", "where to look"))]
    assert len(parts) == 3
    (tree / "tools/test_short.py").write_text('\nprint("\\n'.join([start, *parts]), encoding="utf-8")


def tests(tree, broken):
    """The first failing check, or None if all pass. The whole of test_ranking.py runs only if the quick tests find nothing."""
    env = {**{k: v for k, v in os.environ.items() if not k.startswith(("TYPESAFE_", "LAYA_", "WARF_"))}, "PYTHONIOENCODING": "utf-8"}
    shorten(tree)
    for test in ("learned", "short", "ranking") if broken in (None, PROV, QUES) else ("short", "ranking", "learned"):
        r = subprocess.run([sys.executable, "-B", f"tools/test_{test}.py"], cwd=tree, env=env, capture_output=True, text=True, encoding="utf-8", timeout=600)
        if r.returncode:
            fail = [x for x in r.stdout.splitlines() if "FAIL" in x] or r.stderr.strip().splitlines()[-1:]
            return " ".join(fail[0].split())[:150]
    return None


def judge(mutant):
    name, *edit = mutant
    tree = Path(tempfile.mkdtemp(prefix="warf-mutant-"))
    for d in ("warf", "tools"):
        shutil.copytree(ROOT / d, tree / d, ignore=shutil.ignore_patterns("__pycache__"))
    try:
        if edit:
            rel, old, new = edit
            src = (tree / rel).read_text(encoding="utf-8")
            if src.count(old) != 1:
                return name, f"pattern found {src.count(old)} times", False
            (tree / rel).write_text(src.replace(old, new), encoding="utf-8")
        return name, tests(tree, edit[0] if edit else None), True
    finally:
        shutil.rmtree(tree, ignore_errors=True)


start = time.time()
name, fail, _ = judge(("the unchanged copy",))
if fail:
    sys.exit(f"the unchanged copy fails, so no break can be judged: {fail}")
say("control: the unchanged copy passes both test programs\n")
caught = 0
with ThreadPoolExecutor(max(8, os.cpu_count() - 4)) as pool:
    for name, fail, applied in pool.map(judge, MUTANTS):
        ok = applied and fail is not None
        caught += ok
        say(f"{'caught' if ok else 'MISSED' if applied else '??????'}  {name}: {fail or 'both test programs pass'}")
say(f"\n{caught} of {len(MUTANTS)} breaks caught")
(HERE / "mutants.log").write_text("\n".join(out) + "\n", encoding="utf-8")
print(f"{time.time() - start:.0f} s")
