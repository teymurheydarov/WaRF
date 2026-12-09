"""Rewrites of WaRF's input that keep its meaning (README.md C) and the placebo view (README.md D).

    from variants import v1_context10, v2_reversed, v3_plain, v4_renamed, placebo
    each takes the stored input (diff + WaRF's function context) and returns the rewritten input, or None when the
    rewrite does not apply (README: the original is kept for C, no placebo for D).
    python variants.py      # self-checks"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent))
from warf.context_extractor import _SEPARATOR  # noqa: E402

_HUNK = re.compile(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@(.*)$")


# ---------------------------------------------------------------------------------------------- diff structure
def split_input(code):
    diff, sep, rest = code.partition(_SEPARATOR)
    return diff, sep + rest


def parse(diff):
    """(header lines, hunks); a hunk is [old_start, new_start, suffix, [(tag, text), ...]]."""
    lines = diff.split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    head, hunks, left = [], [], (0, 0)
    for ln in lines:
        m = _HUNK.match(ln)
        if m:
            hunks.append([int(m.group(1)), int(m.group(3)), m.group(5), []])
            left = (int(m.group(2) or 1), int(m.group(4) or 1))
            continue
        if hunks and left == (0, 0) and ln.startswith("\\"):
            hunks[-1][3].append(("\\", ln[1:]))      # "\ No newline at end of file" after the hunk's last line
            continue
        if not hunks or left == (0, 0):
            if hunks:
                raise ValueError("text after a complete hunk")
            head.append(ln)
            continue
        tag, text = (ln[0], ln[1:]) if ln[:1] in (" ", "-", "+", "\\") else (" ", ln)
        hunks[-1][3].append((tag, text))
        if tag == " ":
            left = (left[0] - 1, left[1] - 1)
        elif tag == "-":
            left = (left[0] - 1, left[1])
        elif tag == "+":
            left = (left[0], left[1] - 1)
        if min(left) < 0:
            raise ValueError("hunk longer than its header")
    if left != (0, 0):
        raise ValueError("hunk cut short")
    return head, hunks


def render(head, hunks):
    out = list(head)
    for old_start, new_start, suffix, lines in hunks:
        n_old = sum(1 for t, _ in lines if t in (" ", "-"))
        n_new = sum(1 for t, _ in lines if t in (" ", "+"))
        out.append(f"@@ -{old_start},{n_old} +{new_start},{n_new} @@{suffix}")
        out += [t + x for t, x in lines]
    return "\n".join(out) + "\n"


def changed(hunks):
    return any(t in "+-" for h in hunks for t, _ in h[3])


# ---------------------------------------------------------------------------------------------- line lexer
def segments(line):
    """[(kind, text)] with kind code / str / comment; a block comment is closed on the same line or runs to the end."""
    out, i, n, start, kind = [], 0, len(line), 0, "code"
    while i < n:
        if line.startswith("//", i):
            out.append(("code", line[start:i])); out.append(("comment", line[i:])); return [s for s in out if s[1]]
        if line.startswith("/*", i):
            j = line.find("*/", i + 2)
            j = n if j < 0 else j + 2
            out.append(("code", line[start:i])); out.append(("comment", line[i:j])); i = start = j
            continue
        if line[i] in "\"'":
            q, j = line[i], i + 1
            while j < n and line[j] != q:
                j += 2 if line[j] == "\\" else 1
            j = min(n, j + 1)
            out.append(("code", line[start:i])); out.append(("str", line[i:j])); i = start = j
            continue
        i += 1
    out.append((kind, line[start:]))
    return [s for s in out if s[1]]


# ---------------------------------------------------------------------------------------------- V1, V2
def v1_context10(code, keep=10):
    diff, rest = split_input(code)
    head, hunks = parse(diff)
    new = []
    for old_start, new_start, suffix, lines in hunks:
        idx = [k for k, (t, _) in enumerate(lines) if t in "+-"]
        if not idx:
            continue
        keepk = [any(abs(k - c) <= keep for c in idx) or lines[k][0] != " " for k in range(len(lines))]
        o, nn, k = old_start, new_start, 0
        while k < len(lines):
            if not keepk[k]:
                t = lines[k][0]
                o += t in (" ", "-"); nn += t in (" ", "+"); k += 1
                continue
            run_o, run_n, run = o, nn, []
            while k < len(lines) and keepk[k]:
                t = lines[k][0]
                run.append(lines[k]); o += t in (" ", "-"); nn += t in (" ", "+"); k += 1
            new.append([run_o, run_n, suffix if not new or new[-1][2] != suffix else suffix, run])
    if not new or render(head, new) == render(head, hunks):
        return None
    return render(head, new) + rest


def v2_reversed(code):
    diff, rest = split_input(code)
    head, hunks = parse(diff)
    if len(hunks) < 2:
        return None
    return render(head, list(reversed(hunks))) + rest


# ---------------------------------------------------------------------------------------------- V3
def plain_line(text):
    s = "".join(x for k, x in segments(text) if k != "comment")
    return s.replace("\t", "    ").rstrip()


def v3_plain(code):
    diff, rest = split_input(code)
    head, hunks = parse(diff)
    new = []
    for old_start, new_start, suffix, lines in hunks:
        out = []
        for t, x in lines:
            if t == "\\":
                out.append((t, x)); continue
            y = plain_line(x)
            if y == "" and x.strip() != "":
                if t == " ":   # a context line dropped from both sides: keep the line numbers right by keeping it empty
                    out.append((t, ""))
                continue       # a changed comment-only line is no change once comments are gone
            out.append((t, y))
        new.append([old_start, new_start, suffix, out])
    if not changed(new):
        return None
    block = rest
    if rest:
        sep_text, body = rest[:len(_SEPARATOR)], rest[len(_SEPARATOR):]
        body_lines = body.split("\n")
        block = sep_text + "\n".join([body_lines[0]] + [plain_line(l) for l in body_lines[1:]])
    return render(head, new) + block


# ---------------------------------------------------------------------------------------------- V4
_TYPE = (r"(?:auto|int|unsigned|size_t|bool|char|float|double|long|short|u?int\d+_t|[us]\d{1,2}|idx_t|"
         r"std::\w+(?:<[^;=(){}]*?>)?|[A-Z]\w*(?:<[^;=(){}]*?>)?)")
_DECL = re.compile(r"(?:^\s*|[;{(]\s*|\bfor\s*\(\s*)(?:const\s+|static\s+|constexpr\s+)*" + _TYPE +
                   r"(?:\s*const)?\s*[\*&]*\s*\b([a-z_]\w*)\s*(?:=|;|\{|\[|:(?!:))")
_KEYWORDS = {"return", "else", "case", "delete", "new", "goto", "throw", "typedef", "using", "namespace", "class",
             "struct", "enum", "public", "private", "protected", "template", "if", "while", "for", "switch", "do",
             "const", "static", "auto", "default", "break", "continue", "sizeof", "this", "true", "false", "nullptr"}


def code_lines(code):
    diff, rest = split_input(code)
    _, hunks = parse(diff)
    texts = [x for h in hunks for t, x in h[3] if t != "\\"]
    if rest:
        texts += rest[len(_SEPARATOR):].split("\n")[1:]
    return texts


def locals_of(code):
    texts = code_lines(code)
    joined = "\n".join("".join(x for k, x in segments(t) if k == "code") for t in texts)
    names = {m.group(1) for t in texts for m in _DECL.finditer("".join(x for k, x in segments(t) if k == "code"))}
    return sorted(n for n in names if n not in _KEYWORDS
                  and not re.search(r"(?:\.|->|::)\s*" + re.escape(n) + r"\b", joined))


def rename_line(text, names):
    if not names:
        return text
    rx = re.compile(r"\b(" + "|".join(map(re.escape, names)) + r")\b")
    return "".join(rx.sub(lambda m: m.group(1) + "_v", x) if k == "code" else x for k, x in segments(text))


def v4_renamed(code):
    names = locals_of(code)
    if not names:
        return None
    diff, rest = split_input(code)
    head, hunks = parse(diff)
    new = [[a, b, s, [(t, x if t == "\\" else rename_line(x, names)) for t, x in lines]] for a, b, s, lines in hunks]
    block = rest
    if rest:
        sep_text, body = rest[:len(_SEPARATOR)], rest[len(_SEPARATOR):]
        body_lines = body.split("\n")
        block = sep_text + "\n".join([body_lines[0]] + [rename_line(l, names) for l in body_lines[1:]])
    return render(head, new) + block


# ---------------------------------------------------------------------------------------------- D, placebo
def placebo(code):
    """README D: the old lines removed and added back renamed and re-spaced; no added line of the change; the diff
    part only (WaRF's function context is post-change, so it would show the change)."""
    names = locals_of(code)
    diff, _ = split_input(code)
    head, hunks = parse(diff)
    rew = lambda x: rename_line(x, names).replace("\t", "    ").rstrip()  # noqa: E731
    new = []
    for old_start, new_start, suffix, lines in hunks:
        body = [(t, x) for t, x in lines if t in (" ", "-")]          # the old side of the hunk
        targets = {k for k, (t, _) in enumerate(body) if t == "-"}
        if not targets:                                                 # an insertion: the 3 lines after it
            n_before = 0
            for t, _ in lines:
                if t == "+":
                    break
                n_before += t == " "
            targets = set(range(n_before, min(len(body), n_before + 3)))
        out, pend_minus, pend_plus = [], [], []
        for k, (t, x) in enumerate(body):
            if k in targets and rew(x) != x:
                pend_minus.append(("-", x)); pend_plus.append(("+", rew(x)))
                continue
            out += pend_minus + pend_plus; pend_minus, pend_plus = [], []
            out.append((" ", x))
        out += pend_minus + pend_plus
        new.append([old_start, old_start, suffix, out])
    if not changed(new):
        return None
    return render(head, new)


# ---------------------------------------------------------------------------------------------- F, reversed
def fwd_nofc(code):
    """README F: the stored diff without WaRF's function context."""
    return split_input(code)[0]


def _swap_head(head):
    out, minus, plus = [], None, None
    for ln in head:
        if ln.startswith("--- "):
            minus = ln[4:]; continue
        if ln.startswith("+++ "):
            plus = ln[4:]; continue
        if ln.startswith("new file mode "):
            ln = "deleted file mode " + ln[len("new file mode "):]
        elif ln.startswith("deleted file mode "):
            ln = "new file mode " + ln[len("deleted file mode "):]
        elif ln.startswith("index ") and ".." in ln:
            parts = ln[6:].split(" ", 1)
            a, b = parts[0].split("..", 1)
            ln = "index " + b + ".." + a + (" " + parts[1] if len(parts) > 1 else "")
        out.append(ln)
    if minus is not None and plus is not None:
        new_minus = "a/" + plus[2:] if plus.startswith("b/") else plus
        new_plus = "b/" + minus[2:] if minus.startswith("a/") else minus
        out += ["--- " + new_minus, "+++ " + new_plus]
    return out


def reverse(code):
    """README F: the change undone, as git would print it: '+' and '-' swapped, ranges swapped, removed lines of each
    block first; a '\\' marker stays after the line it follows. The function context is left out."""
    head, hunks = parse(fwd_nofc(code))
    new = []
    for old_start, new_start, suffix, lines in hunks:
        units, k = [], 0
        while k < len(lines):                      # a line together with the "\ No newline" marker after it
            u = [lines[k]]; k += 1
            while k < len(lines) and lines[k][0] == "\\":
                u.append(lines[k]); k += 1
            units.append(u)
        swap = {"+": "-", "-": "+", " ": " "}
        out, block = [], []
        for u in units:
            t = swap[u[0][0]]
            u = [(t, u[0][1])] + u[1:]
            if t == " ":
                out += [x for v in sorted(block, key=lambda v: v[0][0] != "-") for x in v] + u; block = []
            else:
                block.append(u)
        out += [x for v in sorted(block, key=lambda v: v[0][0] != "-") for x in v]
        new.append([new_start, old_start, suffix, out])
    return render(_swap_head(head), new)


# ---------------------------------------------------------------------------------------------- self-checks
if __name__ == "__main__":
    ctx = [f" c{k};" for k in range(30)]
    code = ("diff --git a/x.cc b/x.cc\n--- a/x.cc\n+++ b/x.cc\n"
            f"@@ -1,{len(ctx) * 2 + 1} +1,{len(ctx) * 2 + 1} @@ f()\n" + "\n".join(ctx) + "\n-  int count = 0; // old\n"
            + "+  int count = 1; /* new */ char s[] = \"count // x\";\n" + "\n".join(ctx)
            + "\n@@ -100,2 +100,3 @@ g()\n   a.count = 2;\n+  size_t total = 3;\n   b();\n"
            + _SEPARATOR + "# Full function context (WaRF function-aware diff)\n  int count = 1;\n")
    head, hunks = parse(split_input(code)[0])
    assert len(hunks) == 2 and render(head, hunks).rstrip("\n") == split_input(code)[0].rstrip("\n")
    v1 = v1_context10(code)
    h1 = parse(split_input(v1)[0])[1]
    assert h1[0][0] == 21 and sum(1 for t, _ in h1[0][3] if t == " ") == 20, h1[0][:2]
    assert v2_reversed(code).index("@@ -100") < v2_reversed(code).index("@@ -1,")
    v3 = v3_plain(code)
    assert "// old" not in v3 and "/* new */" not in v3 and '"count // x"' in v3, v3
    assert locals_of(code) == ["s", "total"], locals_of(code)  # count is used after '.', so it is a member
    v4 = v4_renamed(code)
    assert "size_t total_v = 3;" in v4 and "a.count = 2;" in v4 and '"count // x"' in v4
    code2 = code.replace("a.count = 2;", "a.cnt = 2;")
    assert locals_of(code2) == ["count", "s", "total"] and '"count // x"' in v4_renamed(code2)
    assert "int count_v = 1;" in v4_renamed(code2) and "int count_v = 1;" in v4_renamed(code2).split(_SEPARATOR)[1]
    pl = placebo(code2)
    assert "+  int count_v = 0; // old" in pl and "-  int count = 0; // old" in pl and "count = 1" not in pl, pl
    assert "total" not in pl and _SEPARATOR not in pl
    parse(pl); parse(split_input(v1)[0]); parse(split_input(v3)[0]); parse(split_input(v4)[0])
    rv = reverse(code)
    assert "+  int count = 0; // old" in rv and "-  int count = 1;" in rv and _SEPARATOR not in rv
    assert rv.index("-  int count = 1;") < rv.index("+  int count = 0; // old"), rv
    assert reverse(rv) == fwd_nofc(code).rstrip("\n") + "\n", "reversing twice must give the diff back"
    newf = ("diff --git a/n.cc b/n.cc\nnew file mode 100644\nindex 0000000..abc1234\n--- /dev/null\n+++ b/n.cc\n"
            "@@ -0,0 +1,2 @@\n+x\n+y\n\\ No newline at end of file\n")
    rn = reverse(newf)
    assert "deleted file mode 100644" in rn and "--- a/n.cc" in rn and "+++ /dev/null" in rn and "@@ -1,2 +0,0 @@" in rn
    assert rn.endswith("-y\n\\ No newline at end of file\n") and reverse(rn) == newf, rn
    print("variants self-check ok")
