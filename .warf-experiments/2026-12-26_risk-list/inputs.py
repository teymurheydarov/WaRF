"""Does counting lines as git does change what the seats get? The text of real changes, by the code before and after.

    python inputs.py REPO RANGE [REPO RANGE ...]      # Python 3.14; local git only, no model; inputs.log

A changed text has a changed hash, and a rerun would no longer find the earlier review of it. Only a file with a form feed or another
character that str.splitlines() takes for a line end may differ."""
import functools
import importlib.util
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[1]), str(HERE)]
from compare import BEFORE, tree_of  # noqa: E402
from warf import cli, vcs  # noqa: E402


def module(tree, name):
    spec = importlib.util.spec_from_file_location(name, Path(tree, "warf", "context_extractor.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


before, after = module(tree_of(BEFORE), "before"), module(HERE.parents[1], "after")
before._get_file_at_commit = after._get_file_at_commit = source = functools.cache(after._get_file_at_commit)
OTHER = re.compile("[\x0b\x0c\x1c-\x1e\x85\u2028\u2029]")         # what str.splitlines() ends a line at, besides \n and \r
out = []


def judge(repo, commit):
    """Per change of the commit: functions added to the patch?, such a character?, another text than before?, an IndexError before?"""
    found = []
    for f, patch in cli._parse_diff(vcs.get_diff(repo, commit, 30)):
        if Path(f).suffix not in cli.SUPPORTED_EXTENSIONS:
            continue
        new = after.enrich_patch(repo, commit, f, patch)
        try:
            text = source(repo, commit, f)
        except RuntimeError:
            text = ""                                      # the commit deletes the file
        try:
            old = before.enrich_patch(repo, commit, f, patch)
        except IndexError:
            old = None
        found.append((new != patch, bool(OTHER.search(patch + text)), old not in (None, new), old is None))
    return found


for repo, revisions in zip(sys.argv[1::2], sys.argv[2::2]):
    with ThreadPoolExecutor(8) as pool:                    # the time goes into git processes
        rows = [r for found in pool.map(lambda c: judge(repo, c), vcs.range_commits(repo, revisions)) for r in found]
    n, more, odd, differ, failed = len(rows), *(sum(r[k] for r in rows) for k in range(4))
    plain = sum((r[2] or r[3]) and not r[1] for r in rows)
    out.append(f"{Path(repo).name} {revisions}: {n} changes, {more} with functions added to the patch, {odd} with such a character; "
               f"different text: {differ}, stopped with an IndexError before: {failed}, of these without such a character: {plain}")
    print(out[-1], flush=True)
(HERE / "inputs.log").write_text("\n".join(out) + "\n", encoding="utf-8")
