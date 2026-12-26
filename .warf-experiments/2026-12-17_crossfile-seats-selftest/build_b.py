"""Probe B inputs (README.md "Probe B"): the slice of sure APPROVE decisions and one planted defect per change.
Stored inputs and answers only: no call, no clone, no compiler.

The slice: per project (RocksDB, DuckDB, PPSSPP; the 800 development changes each, ../jev-headroom/headroom.py),
BOUNDARY's out-of-fold margin (its Platt evidence minus tau; repetition 0, 10 folds, as
../2026-12-17_independent-faults/view_overlap.py); the APPROVE decisions (margin >= 0) sorted by margin, largest
first, ties by id; the first round(0.3 n) of them.

The mutant: in one added code line of the stored diff (not a comment, a string, a preprocessor line or a debug-only
assertion), the first operator that applies anywhere in the change, in this order:
  1  flipped comparison: == / != / <= / >= anywhere, < / > as binary operators (a space on both sides);
     negated: < -> >=, > -> <=, <= -> >, >= -> <, == -> !=, != -> ==;
  2  off by one in a bound or index: a subscript x[e] -> x[e + 1] (not in an array declaration), or a decimal
     integer literal -> literal + 1 (i - 1 -> i - 2, Flush(0) -> Flush(1), = 64 -> = 65; not an array
     declaration's size, not a pure virtual's `= 0`). The narrow reading (subscripts and literals after a binary
     + or - only) is recorded per change as "narrow";
  3  a removed null or bounds check: an added `if (c) return|throw|continue|break ...;` guard, on one line or as
     `if (c) {` / statement / `}`, whose condition tests a pointer or flag (`!x`, nullptr, NULL) or a size
     (empty(), size(), length()); the guard's lines are deleted and the hunk headers adjusted.
The line, and the site within it, are drawn with random.Random(f"{SEED}:{id}"). Where the same line appears in
WaRF's function context (the code after the change), it is changed there too, so that the input stays one
consistent change; every other byte is the stored input's.

    python build_b.py      # writes b_inputs.jsonl and build_b.log
"""
import json
import random
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
for p in (EXP.parent, EXP / "jev-headroom", EXP / "jev-forms"):
    sys.path.insert(0, str(p))
import headroom as H  # noqa: E402
import variants as V  # noqa: E402

cross = H.cross
SEED = 20261217
SHORT = {"RocksDB": "rdb", "DuckDB": "ddb", "PPSSPP": "pp"}
FLIP = {"<": ">=", ">": "<=", "<=": ">", ">=": "<", "==": "!=", "!=": "=="}
ASSERT = re.compile(r"^\s*(?:static_assert|assert|D_ASSERT|DCHECK\w*|_dbg_assert_\w*|_assert_\w*)\s*\(")
STMT = {"return", "delete", "case", "throw", "goto", "new", "else", "if", "while", "for", "switch", "do", "sizeof"}
ARRAY_DECL = re.compile(r"^\s*(?:(?:static|const|constexpr|unsigned|signed|struct|volatile)\s+)*"
                        r"([A-Za-z_][\w:<>,]*)\s+\**\s*[A-Za-z_]\w*\s*\[")
CMP2 = re.compile(r"(==|!=|<=|>=)")
CMP1 = re.compile(r"(?<=\s)([<>])(?=\s)")
SUBSCRIPT = re.compile(r"(?<=[\w\)\]])\[(?!\[)([^\[\]]*\S[^\[\]]*)\]")
PLUSMINUS = re.compile(r"(?<=[\w\)\]]) ([+-]) (\d+)(?![\w.'])")
LITERAL = re.compile(r"(?<![\w.'])(\d+)(?![\w.'])")
PURE_VIRTUAL = re.compile(r"\)\s*(?:const\s*)?(?:override\s*)?=\s*$")
COND = r"\bnullptr\b|\bNULL\b|^\s*!\s*[A-Za-z_][\w.]*(?:->[\w.]+)*\s*$|\.empty\(\)|\bsize\(\)|\blength\(\)"
GUARD1 = re.compile(r"^\s*if\s*\((.+)\)\s*(?:\{\s*)?(?:return\b[^;]*;|throw\b[^;]*;|continue\s*;|break\s*;)\s*\}?\s*$")
GUARD_OPEN = re.compile(r"^\s*if\s*\((.+)\)\s*\{\s*$")
GUARD_BODY = re.compile(r"^\s*(?:return\b[^;]*;|throw\b[^;]*;|continue\s*;|break\s*;)\s*$")
GUARD_CLOSE = re.compile(r"^\s*\}\s*$")
HUNK = re.compile(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@(.*)$")


def code_spans(text):
    """[(start, end)] of the code parts of a line (strings and comments left out)."""
    spans, pos = [], 0
    for kind, part in V.segments(text):
        if kind == "code":
            spans.append((pos, pos + len(part)))
        pos += len(part)
    return spans


def code_only(text):
    return "".join(text[a:b] for a, b in code_spans(text))


def in_block_comment(hunks):
    """{(hunk, index): True} for new-side lines that start inside a /* */ comment opened on an earlier line."""
    out = {}
    for h, (_, _, _, lines) in enumerate(hunks):
        inside = False                      # a hunk is taken to start outside a block comment
        for j, (t, x) in enumerate(lines):
            if t not in (" ", "+"):
                continue
            out[(h, j)] = inside
            if inside:
                k = x.find("*/")
                if k < 0:
                    continue
                x, inside = x[k + 2:], False
            for kind, part in V.segments(x):
                if kind == "comment" and part.startswith("/*") and not part.endswith("*/"):
                    inside = True
    return out


def is_code_line(x, starts_in_comment):
    s = x.strip()
    if starts_in_comment or not s or s.startswith(("#", "*", "//", "/*")):
        return False
    return bool(code_only(x).strip()) and not ASSERT.match(x)


def sites_op1(x):
    out = []
    for a, b in code_spans(x):
        seg = x[a:b]
        for m in CMP2.finditer(seg):
            s, e = a + m.start(), a + m.end()
            prev, nxt = x[s - 1] if s > 0 else "", x[e] if e < len(x) else ""
            if (prev and prev in "<>=!") or (nxt and nxt in "=>") or re.search(r"operator\s*$", x[:s]):
                continue                     # <<=, >>=, ===, <=>, operator==
            out.append((s, e, FLIP[m.group(1)]))
        for m in CMP1.finditer(seg):
            s, e = a + m.start(), a + m.end()
            before = x[:s].rstrip()
            if not before or before[-1] in "<>" or re.search(r"operator\s*$", before):
                continue                     # a template's closing > > or an operator name
            out.append((s, e, FLIP[m.group(1)]))
    return sorted(out)


def sites_op2(x, narrow=False):
    """Subscripts and literals after a binary + or -; unless narrow, also every other decimal integer literal (a
    size, count, index or limit), except an array declaration's size and a pure virtual's `= 0`."""
    out = {}
    first = ARRAY_DECL.match(code_only(x))
    decl = first is not None and first.group(1) not in STMT
    for a, b in code_spans(x):
        seg = x[a:b]
        if not decl:
            for m in SUBSCRIPT.finditer(seg):
                out[(a + m.start(), a + m.end())] = "[" + m.group(1) + " + 1]"
        for m in PLUSMINUS.finditer(seg):
            out[(a + m.start(2), a + m.end(2))] = str(int(m.group(2)) + 1)
        if narrow or decl:
            continue
        for m in LITERAL.finditer(seg):
            s, e = a + m.start(), a + m.end()
            if PURE_VIRTUAL.search(x[:s]) or any(s < q and p < e for p, q in out):
                continue
            out[(s, e)] = str(int(m.group(1)) + 1)
    return sorted((s, e, rep) for (s, e), rep in out.items())


def sites_op3(hunks, code_ok):
    """[(hunk, [line indexes to delete])] of the null or bounds guards on added lines."""
    out = []
    ok = lambda c: re.search(COND, c) is not None  # noqa: E731
    for h, (_, _, _, lines) in enumerate(hunks):
        for j, (t, x) in enumerate(lines):
            if t != "+" or not code_ok.get((h, j)):
                continue
            c = code_only(x)
            m = GUARD1.match(c)
            if m and ok(m.group(1)):
                out.append((h, [j]))
                continue
            m = GUARD_OPEN.match(c)
            if (m and ok(m.group(1)) and j + 2 < len(lines)
                    and lines[j + 1][0] == "+" and GUARD_BODY.match(code_only(lines[j + 1][1]))
                    and lines[j + 2][0] == "+" and GUARD_CLOSE.match(code_only(lines[j + 2][1]))):
                out.append((h, [j, j + 1, j + 2]))
    return out


def find_copy(rest, lines, js):
    """Line index in the function context of the new-side lines js (consecutive), found with the widest window of
    neighbours that occurs there; (None, why) if it is not there or ambiguous."""
    if not rest:
        return None, "no function context"
    ctx = rest.split("\n")
    ns = [(j, x) for j, (t, x) in enumerate(lines) if t in (" ", "+")]
    pos = [k for k, (j, _) in enumerate(ns) if j in js]
    for w in (3, 2, 1, 0):
        a, b = max(0, pos[0] - w), min(len(ns), pos[-1] + w + 1)
        win = [x for _, x in ns[a:b]]
        hits = [k for k in range(len(ctx) - len(win) + 1) if ctx[k:k + len(win)] == win]
        if len(hits) == 1:
            return hits[0] + (pos[0] - a), None
        if len(hits) > 1:
            return None, "ambiguous in the function context"
    return None, "not in the function context"


def text_index(head, hunks, h, j):
    """Index in diff.split('\\n') of line j of hunk h (V.parse keeps one entry per text line)."""
    return len(head) + sum(1 + len(hk[3]) for hk in hunks[:h]) + 1 + j


def mutate(it):
    """(record, mutant input or None)."""
    diff, rest = V.split_input(it["code"])
    try:
        head, hunks = V.parse(diff)
    except ValueError:
        return {"op": None, "why": "stored diff cut short"}, None
    dl = diff.split("\n")
    inside = in_block_comment(hunks)
    code_ok = {(h, j): t == "+" and is_code_line(x, inside.get((h, j), False))
               for h, (_, _, _, lines) in enumerate(hunks) for j, (t, x) in enumerate(lines)}
    rng = random.Random(f"{SEED}:{it['id']}")
    cand = {1: [], 2: []}
    for (h, j), ok in sorted(code_ok.items()):
        if ok:
            x = hunks[h][3][j][1]
            for op, f in ((1, sites_op1), (2, sites_op2)):
                s = f(x)
                if s:
                    cand[op].append((h, j, s))
    rec = {"n_added_code_lines": sum(code_ok.values()),
           "narrow": bool(cand[1]) or any(sites_op2(hunks[h][3][j][1], narrow=True) for (h, j), ok in code_ok.items()
                                          if ok) or bool(sites_op3(hunks, code_ok))}
    if cand[1] or cand[2]:
        op = 1 if cand[1] else 2
        h, j, sites = rng.choice(cand[op])
        s, e, rep = rng.choice(sites)
        x = hunks[h][3][j][1]
        y = x[:s] + rep + x[e:]
        k = text_index(head, hunks, h, j)
        assert dl[k] == "+" + x, it["id"]
        dl[k] = "+" + y
        c, why = find_copy(rest, hunks[h][3], [j])
        ctx = rest.split("\n")
        if c is not None:
            assert ctx[c] == x, it["id"]
            ctx[c] = y
        rec.update({"op": op, "hunk": h, "before": x, "after": y, "context_copy": "changed" if c is not None else why})
        return rec, "\n".join(dl) + "\n".join(ctx)
    g = sites_op3(hunks, code_ok)
    if not g:
        return {**rec, "op": None, "why": "no applicable operator"}, None
    h, js = rng.choice(g)
    removed = [hunks[h][3][j][1] for j in js]
    ks = [text_index(head, hunks, h, j) for j in js]
    hk = text_index(head, hunks, h, 0) - 1          # this hunk's header line
    m = HUNK.match(dl[hk])
    dl[hk] = f"@@ -{m.group(1)}{',' + m.group(2) if m.group(2) is not None else ''} +{m.group(3)}," \
             f"{int(m.group(4) or 1) - len(js)} @@{m.group(5)}"
    for h2 in range(h + 1, len(hunks)):             # later hunks start len(js) lines earlier on the new side
        k2 = text_index(head, hunks, h2, 0) - 1
        m2 = HUNK.match(dl[k2])
        dl[k2] = f"@@ -{m2.group(1)}{',' + m2.group(2) if m2.group(2) is not None else ''} " \
                 f"+{int(m2.group(3)) - len(js)}{',' + m2.group(4) if m2.group(4) is not None else ''} @@{m2.group(5)}"
    dl = [ln for k, ln in enumerate(dl) if k not in ks]
    c, why = find_copy(rest, hunks[h][3], js)
    ctx = rest.split("\n")
    if c is not None:
        assert ctx[c:c + len(js)] == removed, it["id"]
        ctx = ctx[:c] + ctx[c + len(js):]
    rec.update({"op": 3, "hunk": h, "before": "\n".join(removed), "after": "",
                "context_copy": "changed" if c is not None else why})
    return rec, "\n".join(dl) + "\n".join(ctx)


def check(it, rec, mut):
    """Control (B): the mutant parses and differs from the stored input only in the mutated line(s), their copy in
    the function context and (operator 3) the hunk headers."""
    V.parse(V.split_input(mut)[0])
    a, b = it["code"].split("\n"), mut.split("\n")
    if rec["op"] in (1, 2):
        diffs = [k for k in range(len(a)) if a[k] != b[k]]
        assert len(a) == len(b), it["id"]
        assert len(diffs) == (2 if rec["context_copy"] == "changed" else 1), it["id"]
        assert all(a[k] in ("+" + rec["before"], rec["before"]) for k in diffs), it["id"]
        assert all(b[k] in ("+" + rec["after"], rec["after"]) for k in diffs), it["id"]
    else:
        n = rec["before"].count("\n") + 1
        assert len(a) - len(b) == n * (2 if rec["context_copy"] == "changed" else 1), it["id"]
        kept = [x for x in a if not HUNK.match(x)]
        left = [x for x in b if not HUNK.match(x)]
        assert len(kept) - len(left) == len(a) - len(b), it["id"]     # only the guard's lines are gone


def slice_of(D):
    margin = {}
    for k, test in enumerate(D["folds"][0]):
        train = [i for f in D["folds"][0][:k] + D["folds"][0][k + 1:] for i in f]
        fit = cross.fit_platt([D["R"]["BOUNDARY"][i] for i in train], [D["Y"][i] for i in train])
        for i in test:
            margin[i] = fit.evidence(D["R"]["BOUNDARY"][i]) - D["tau"][i]
    app = sorted((i for i in D["ids"] if margin[i] >= 0), key=lambda i: (-margin[i], i))
    return app[:round(0.3 * len(app))], margin, len(app)


def main():
    out, rows = [], []
    for name, D in H.PROJ.items():
        sl, margin, n_app = slice_of(D)
        tally = {}
        for i in sl:
            it = D["items"][i]
            rec, mut = mutate(it)
            if mut is not None:
                check(it, rec, mut)
            key = f"operator {rec['op']}" if rec["op"] else rec["why"]
            tally[key] = tally.get(key, 0) + 1
            rows.append({"id": i, "project": SHORT[name], "kind": it["kind"], "domain": it["domain"],
                         "margin": margin[i], "miss": D["Y"][i] == -1, **rec, "MUT": mut})
        miss = sum(D["Y"][i] == -1 for i in sl)
        out.append(f"{name}: APPROVE {n_app} of {len(D['ids'])}; slice {len(sl)} (margin >= {margin[sl[-1]]:.2f}), "
                   f"misses {miss}; " + ", ".join(f"{k} {v}" for k, v in sorted(tally.items())))
    with (HERE / "b_inputs.jsonl").open("w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    cc = {}
    for r in rows:
        if r["op"]:
            cc[r["context_copy"]] = cc.get(r["context_copy"], 0) + 1
    out.append("the mutated line in WaRF's function context: " + ", ".join(f"{k} {v}" for k, v in cc.items()))
    out.append("control (B): every mutant parses and differs from the stored input only in its mutated line(s), their "
               "copy in the function context and (operator 3) the hunk headers (asserted for every change)")
    (HERE / "build_b.log").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    main()
