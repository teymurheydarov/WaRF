"""Looked at after the result: is a function context that "only repeats" the diff really a second copy? By score_alone.what_it_adds each of its
lines stands somewhere in the diff; here, whether each function stands there as one complete block. No call.

    py blocks.py        # Python 3.9 with numpy; blocks.log"""
import collections

import power_alone as P
import score_alone as S


def hunks(diff):
    """The new side of each hunk as one text."""
    H = []
    for l in diff.split("\n"):
        if l.startswith("@@"):
            H.append([])
        elif H and (l[:1] in ("+", " ") or not l):
            H[-1].append(l[1:])
    return ["\n" + "\n".join(h) + "\n" for h in H]


def whole(code):
    """The function text is a chain of blocks that each stand in one hunk. Cut at empty lines, the longest block first, so a few complete
    functions that begin with an empty line or end with the file are not recognized."""
    diff, _, rest = code.partition(P.SEP); body = rest.split("\n", 1)[1]; H, i = hunks(diff), 0
    parts = (body[1:] if body.startswith("\n") else body).split("\n\n")
    while i < len(parts):
        j = next((j for j in range(len(parts), i, -1) if any("\n" + "\n\n".join(parts[i:j]).rstrip("\n") + "\n" in h for h in H)), None)
        if j is None:
            return False
        i = j
    return True


code = {x["id"]: x["code"] for a, c in P.SRC.values() for f in (P.EXP / a / "items.jsonl", P.EXP / c / "clean_items.jsonl") for x in P.lines(f)}
count = collections.Counter((S.what_it_adds(code[r["id"]]), P.SEP in code[r["id"]] and whole(code[r["id"]])) for r in P.lines(P.OLD / "rows116.jsonl"))
assert count["adds", True] == 0                         # a line that the diff does not show can stand in no block
text = (f"function context only repeats the diff: {count['repeats', True] + count['repeats', False]} changes; "
        f"in {count['repeats', True]} of them every function stands in the diff as a complete block, in {count['repeats', False]} this test does not find it\n"
        f"function context adds lines: {count['adds', False]} changes, of which {count['adds', True]} pass the same test\n")
(P.HERE / "blocks.log").write_text(text, encoding="utf-8"); print(text, end="")
