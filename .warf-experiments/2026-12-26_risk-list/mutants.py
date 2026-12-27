"""Deliberate breaks of the range review and its list: one at a time, in a copy of the package. The tests must fail on each.

    python mutants.py            # Python 3.14; no model, no network; mutants.log; 5 minutes, on battery 12"""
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
CLI, VCS, RANK, PROV, ORCH, CTX = (f"warf/{m}.py" for m in ("cli", "vcs", "ranking", "providers", "orchestrator", "context_extractor"))
MUTANTS = [
    # the range
    ("a range is read as one diff", CLI, "commits = range_commits(repo_str, args.commit) if is_range else [args.commit]", "commits = [args.commit]"),
    ("merges are reviewed too", VCS, '"--no-merges", ', ""),
    ("newest commit first", VCS, '"--reverse", ', ""),
    ("'..' in a search text is a range", VCS, 'if ".." not in revision or detect_vcs(repo) != "git":', "if True:"),
    ("a search text or a date makes it one commit", VCS, 'if ".." not in revision or detect_vcs(repo) != "git":', 'if ":/" in revision or "{" in revision:\n        return False\n    if ".." not in revision or detect_vcs(repo) != "git":'),
    ("what git cannot read is one commit", VCS, "    except (RuntimeError, OSError):\n        return True\n", "    except (RuntimeError, OSError):\n        try:\n            _run(['git', 'rev-parse', revision, '--'], cwd=repo)\n        except RuntimeError:\n            return False\n        return True\n"),
    ("--context is ignored", CLI, "_parse_diff(get_diff(repo_str, commit, ctx))", "_parse_diff(get_diff(repo_str, commit, 30))"),
    ("every change is LOGIC", CLI, "domain_used, _ = detect_domain(fpath, patch)", 'domain_used = "LOGIC"'),
    ("a page break ends a line", CTX, 'text.removesuffix("\\n").split("\\n")', "text.splitlines()"),
    ("a range in an SVN checkout goes to git", VCS, 'if detect_vcs(repo) != "git":\n        raise', "if False:\n        raise"),
    ("a session names the range, not its commit", CLI, 'artifact_path=f"{commit}:{filepath}"', 'artifact_path=f"{args.commit}:{filepath}"'),
    ("an error in a range does not name its commit", CLI, 'f"{s.commit}:{s.path.as_posix()}" if args.is_range else str(s.path)', "str(s.path)"),
    ("commit context of the first commit for all", CLI, "commit_context(compact[commit], filepath)", "commit_context(compact[commits[0]], filepath)"),
    ("the same change is reviewed twice in a range", CLI, "reviewed.setdefault(input_sha256, []).append(record)", "pass"),
    # the order
    ("risk upside down", RANK, 'logodds_tau(session["domain"]) - sum(stated)', 'logodds_tau(session["domain"]) + sum(stated)'),
    ("the domain's threshold is ignored", RANK, 'logodds_tau(session["domain"]) - sum(stated)', "- sum(stated)"),
    ("a seat without a probability counts as 50%", RANK, "/ len(stated) if stated", '/ len(session["votes"]) if stated'),
    ("round 1 counts after a debate", RANK, 'votes = (session.get("debate") or session)["votes"]', 'votes = session["votes"]'),
    ("no probability is risk 0", RANK, "if stated else None", "if stated else 0.0"),
    ("sorted by the capped evidence", RANK, "scored = [(risk(c.record), c)", 'scored = [(-c.record["sprt_lambda"], c)'),
    ("safest first", RANK, "x[0], reverse=True)", "x[0])"),
    ("per line: the line to open the change is forgotten", RANK, "/ (lines + 1)", "/ lines"),
    ("per line: renames come first", RANK, "    if lines == 0:\n        return 0.0\n", ""),
    ("--per-line does nothing in the printed list", CLI, "order = reading_order([s for s in summaries if s.record], per_line)", "order = reading_order([s for s in summaries if s.record])"),
    ("--per-line does nothing in the JSON", CLI, "in reading_order([s for s in summaries if s.record], per_line)", "in reading_order([s for s in summaries if s.record])"),
    ("without a risk: not the rejected ones first", RANK, 'key=lambda x: x[1].record["decision"] != "REJECT"', "key=lambda x: 0"),
    ("the no-newline mark counts as a line", RANK, 'elif not line.startswith("\\\\"):', "else:"),
    ("removed lines are not counted", RANK, "old_left -= 1\n            n += 1", "old_left -= 1"),
    ("lines outside of a hunk are counted", RANK, "if old_left <= 0 and new_left <= 0:", "if line.startswith('@@'):"),
    # errors and stops
    ("too long for the model counts toward the stop", CLI, "\n                       or isinstance(exc.__cause__, _providers.InputTooLong))", ")"),
    ("a file that cannot be prepared counts toward the stop", CLI, "own = (not announced or isinstance(exc, AllAbstained)", "own = (isinstance(exc, AllAbstained)"),
    ("abstention of all seats counts toward the stop", CLI, "own = (not announced or isinstance(exc, AllAbstained)", "own = (not announced"),
    ("abstention of all seats is an ordinary error", ORCH, "kind = AllAbstained if len(abstained) == len(profiles) else RuntimeError", "kind = RuntimeError"),
    ("abstention of one seat and silence of the other is for good", ORCH, "kind = AllAbstained if len(abstained) == len(profiles) else RuntimeError", "kind = AllAbstained"),
    ("such errors never count, not even in one commit", CLI, "if not (is_range and own):", "if not own:"),
    ("a finished review in between does not end a row of errors", CLI, "                    summaries.append(done)\n                    consecutive_errors = 0\n", "                    summaries.append(done)\n"),
    ("a finished review behind the stop is lost", CLI, "rest = [finished(*change) or not_reviewed(", "rest = [not_reviewed("),
    ("Ctrl+C is reported as exhausted quota", CLI, 'print("  Stopped by user.", flush=True)', 'print("  Stopped: quota likely exhausted.", flush=True)'),
    ("the stop is not on the screen while the log is searched", CLI, 'print("  Stopped by user.", flush=True)', 'print("  Stopped by user.")'),
    ("a rerun with learned weights is promised to go on", CLI, 'if is_range and getattr(args, "aggregate", "vote") != "learned":', "if is_range:"),
    ("too long starts the count again", CLI, "                    consecutive_errors += 1\n", "                    consecutive_errors += 1\n                else:\n                    consecutive_errors = 0\n"),
    ("a file that cannot be prepared ends the run", CLI, "except Exception as exc:\n                elapsed", "except RuntimeError as exc:\n                elapsed"),
    ("an error without a message passes as a review", CLI, "str(exc) if str(exc).strip() else type(exc).__name__", "str(exc)"),
    ("what a stopped run did not reach is not named", CLI, "for change in supported[len(summaries):]]", "for change in []]"),
    ("HTTP 413 is an ordinary error", PROV, "return code == 413 or (code == 400 and", "return (code == 400 and"),
    ("every HTTP 400 is 'too long'", PROV, '(code == 400 and ("max_tokens_exceeded" in body or "context_length_exceeded" in body))', "code == 400"),
    ("OpenRouter's name for 'too long' is not known", PROV, ' or "context_length_exceeded" in body', ""),
    ("a text model's 'too long' is an ordinary error", PROV, "kind = InputTooLong if _too_long(exc.code, detail) else ProviderError", "kind = ProviderError"),
    ("a text model's error is cut before it is read", PROV, 'detail = exc.read().decode("utf-8", errors="replace")', 'detail = exc.read().decode("utf-8", errors="replace")[:400]'),
    ("only the start of an error text is read", PROV, 'body = exc.read().decode("utf-8", errors="replace")', 'body = exc.read().decode("utf-8", errors="replace")[:400]'),
    ("the reason of a failed seat is lost", ORCH, '[PROVIDER ERROR {provider_name}/{model_name}] {exc}\\n")\n        raise RuntimeError(f"[{provider_name}/{model_name}] {exc}") from exc',
     '[PROVIDER ERROR {provider_name}/{model_name}] {exc}\\n")\n        raise RuntimeError(f"[{provider_name}/{model_name}] {exc}") from None'),
    # the output
    ("a range prints the block Flagged as well", CLI, "if n_reject and not is_range:", "if n_reject:"),
    ("the progress lines do not name the commit", CLI, '(f"{commit[:8]}  " if is_range else "")', '""'),
    ("an error of several lines takes several rows", CLI, "{s.error.strip().splitlines()[0][:100]}", "{s.error}"),
    ("an error that starts with an empty line has no reason", CLI, "s.error.strip().splitlines()", "s.error.splitlines()"),
    ("--top limits only the list itself", CLI, "*rows[:top or None], sep", "*(rows[:top or None] if 'Read in' in title else rows), sep"),
    ("no remark on two versions of the panel", CLI, "    if mixed:\n", "    if False:\n"),
    ("a text agent's model is a version of the panel", RANK, "for vote, _ in (x for session in sessions for x in _stated(session)):", 'for vote in (v for session in sessions for v in session["votes"]):'),
    ("nothing on the screen while git reads the commits", CLI, 'of {args.commit} ...", flush=True)', 'of {args.commit} ...")'),
    ("a changed persona is the same version", RANK, '(vote.get("model"), vote.get("persona"))', 'vote.get("model")'),
    ("two seats count as two versions of one", RANK, 'versions.setdefault(vote["agent"], set())', 'versions.setdefault("seat", set())'),
    ("--top is ignored", CLI, "*rows[:top or None]", "*rows"),
    ("--top 0 prints nothing", CLI, "*rows[:top or None]", "*rows[:top]"),
    ("wrong number of rows left out", CLI, "{len(rows) - top} more", "{len(rows)} more"),
    ("the dashboards' message after the list", CLI, "    _refresh_html()\n    if is_range:\n        _print_reading_order(summaries, args.per_line, TOP_DEFAULT if args.top is None else args.top)\n",
     "    if is_range:\n        _print_reading_order(summaries, args.per_line, TOP_DEFAULT if args.top is None else args.top)\n    _refresh_html()\n"),
    ("a single commit gets a list too", CLI, "    if is_range:\n        _print_reading_order(", "    if True:\n        _print_reading_order("),
    ("a single commit gets a ranking too", CLI, "**(_ranking_json(summaries, args.per_line) if args.is_range else {})", "**_ranking_json(summaries, args.per_line)"),
    # the command line
    ("--oracle labels a whole range", CLI, "if args.is_range and args.oracle:", "if False:"),
    ("--top and --per-line are ignored for one commit", CLI, "if not args.is_range and (args.top is not None or args.per_line):", "if False:"),
    ("a negative --top is taken", CLI, "    if not text.isdecimal():\n", "    if False:\n"),
    ("a large range starts without asking", CLI, "if is_range and _asks_first(args, len(supported)):", "if False:"),
    ("20 changes are asked about", CLI, "return n_files > 20 and", "return n_files >= 20 and"),
    ("the question counts what is finished", CLI, "n_left = done.count(None)", "n_left = len(done)"),
    ("no answer is a yes", CLI, 'answer = "n"                 # no answer', 'answer = "y"                 # no answer'),
    ("--json asks", CLI, 'n_files > 20 and not getattr(args, "json", False) and', "n_files > 20 and"),
    ("declining exits 0", CLI, 'return [d or not_reviewed(c, f, "not reviewed: declined at the prompt")\n                        for d, (c, f, _) in zip(done, supported)]', "return []"),
    # the eight that the second review found uncaught, and the lookup
    ("a finished review behind the stop is lost in a single commit", CLI, "rest = [finished(*change) or not_reviewed(", "rest = [(is_range and finished(*change)) or not_reviewed("),
    ("a reused review does not end a row of errors in a single commit", CLI, "                    summaries.append(done)\n                    consecutive_errors = 0\n", "                    summaries.append(done)\n                    consecutive_errors = 0 if is_range else consecutive_errors\n"),
    ("finished reviews behind the stop count as not reviewed", CLI, "n_left = sum(1 for s in rest if s.error)", "n_left = len(rest)"),
    ("a form feed that stays shifts the C++ context", CTX, '"""Brace-depth heuristic for languages without an AST parser."""\n    src_lines = _lines(source)', '"""Brace-depth heuristic for languages without an AST parser."""\n    src_lines = source.splitlines()'),
    ("the end of a file is one more line", CTX, 'text.removesuffix("\\n").split("\\n")', 'text.split("\\n")'),
    ("a folder that does not exist ends in a traceback", VCS, "except (RuntimeError, OSError):", "except RuntimeError:"),
    ("the remark covers only the rows shown", CLI, "mixed = mixed_seats([s.record for _, s in order])", "mixed = mixed_seats([s.record for _, s in order[:top or None]])"),
    ("a file that cannot be prepared ends the question", CLI, "        except Exception:\n            return None\n        earlier", "        except ZeroDivisionError:\n            return None\n        earlier"),
    ("every file is prepared before the question", CLI, "        if not any(s[\"artifact\"].endswith(ending) for same in reviewed.values() for s in same):\n", "        if False:\n"),
    ("the lookup wants the name at the start of the entry", CLI, 's["artifact"].endswith(ending)', 's["artifact"].startswith(ending)'),
]
out = []


def say(s):
    out.append(s); print(s, flush=True)


def tests(tree, broken):
    """The first failing check of the three test programs, or None if all pass. The one that covers the broken module goes first."""
    env = {**{k: v for k, v in os.environ.items() if not k.startswith(("TYPESAFE_", "LAYA_", "WARF_"))}, "PYTHONIOENCODING": "utf-8"}
    first = {CTX: "vcs", PROV: "systemone"}.get(broken, "ranking")
    for test in sorted(("ranking", "vcs", "systemone"), key=lambda t: t != first):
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
say("control: the unchanged copy passes the three test programs\n")
caught = 0
with ThreadPoolExecutor(max(8, os.cpu_count() - 4)) as pool:
    for name, fail, applied in pool.map(judge, MUTANTS):
        ok = applied and fail is not None
        caught += ok
        say(f"{'caught' if ok else 'MISSED' if applied else '??????'}  {name}: {fail or 'all three test programs pass'}")
say(f"\n{caught} of {len(MUTANTS)} breaks caught")
(HERE / "mutants.log").write_text("\n".join(out) + "\n", encoding="utf-8")
print(f"{time.time() - start:.0f} s")
