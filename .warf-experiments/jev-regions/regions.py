"""The code before and after a change, from WaRF's own input (the diff part of the enriched patch), as plain code.

For each hunk `@@ -a,b +c,d @@` of the diff: the OLD region is its context and removed lines in order (b lines),
the NEW region its context and added lines (d lines). Hunks are joined by a line "// ..." (code left out between
them), files by nothing (WaRF's inputs hold one file). The function context WaRF appends after its separator is
post-change only, so neither region uses it: both are cut from the same hunks and formatted alike, and differ only
in the changed lines. A new file has an empty OLD region.

    from regions import split_regions
    old, new = split_regions(item["code"])      # raises ValueError if a hunk's line counts do not match"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent))
from warf.context_extractor import _SEPARATOR  # noqa: E402

_HUNK = re.compile(r"^@@ -\d+(?:,(\d+))? \+\d+(?:,(\d+))? @@")
GAP = "// ..."


def split_regions(code: str) -> tuple[str, str]:
    """(old, new) plain-code regions of the diff in `code`; ValueError when a hunk is cut short or overlong."""
    diff = code.split(_SEPARATOR, 1)[0]
    old_hunks, new_hunks = [], []
    old_left = new_left = 0
    cur_old = cur_new = None
    lines = diff.split("\n")
    if lines and lines[-1] == "":
        lines.pop()                                    # the text's final newline, not an empty context line
    for line in lines:
        m = _HUNK.match(line)
        if m:
            if old_left or new_left:
                raise ValueError(f"hunk cut short: {old_left} old and {new_left} new lines missing")
            old_left, new_left = int(m.group(1) or 1), int(m.group(2) or 1)
            cur_old, cur_new = [], []
            old_hunks.append(cur_old); new_hunks.append(cur_new)
            continue
        if not (old_left or new_left):
            continue                                   # file header lines, or text after the last hunk
        if line.startswith("\\"):
            continue                                   # "\ No newline at end of file"
        if line.startswith("+"):
            cur_new.append(line[1:]); new_left -= 1
        elif line.startswith("-"):
            cur_old.append(line[1:]); old_left -= 1
        else:
            text = line[1:] if line.startswith(" ") else line
            cur_old.append(text); cur_new.append(text); old_left -= 1; new_left -= 1
        if old_left < 0 or new_left < 0:
            raise ValueError("hunk longer than its header says")
    if old_left or new_left:
        raise ValueError(f"last hunk cut short: {old_left} old and {new_left} new lines missing")
    if not new_hunks:
        raise ValueError("no hunk")
    join = lambda hunks: f"\n{GAP}\n".join("\n".join(h) for h in hunks if h)  # noqa: E731
    return join(old_hunks), join(new_hunks)


if __name__ == "__main__":
    # self-check on a hand-made diff: two hunks, a removal, an addition, a pure insertion, no-newline marker
    code = ("diff --git a/x.cc b/x.cc\n--- a/x.cc\n+++ b/x.cc\n"
            "@@ -1,3 +1,3 @@\n a\n-b\n+B\n c\n"
            "@@ -10,2 +10,3 @@ f()\n d\n+e\n f\n\\ No newline at end of file\n"
            + _SEPARATOR + "# Full function context\nignored\n")
    old, new = split_regions(code)
    assert old == "a\nb\nc\n// ...\nd\nf", repr(old)
    assert new == "a\nB\nc\n// ...\nd\ne\nf", repr(new)
    try:
        split_regions("@@ -1,3 +1,3 @@\n a\n-b\n+B\n")
        raise AssertionError("a cut hunk must raise")
    except ValueError:
        pass
    new_file = "diff --git a/n.cc b/n.cc\nnew file mode 100644\n--- /dev/null\n+++ b/n.cc\n@@ -0,0 +1,2 @@\n+x\n+y\n"
    assert split_regions(new_file) == ("", "x\ny"), split_regions(new_file)
    print("regions self-check ok")
