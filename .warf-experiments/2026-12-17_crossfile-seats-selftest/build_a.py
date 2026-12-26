"""Probe A inputs (README.md "Probe A"): the USE, DEF and ONE inputs of the 300-change probe sample. Stored inputs and
the stored lookups only: no call, no clone, no compiler.

Retrieval (both reused as stored, none redone):
  use sites    ../jev-forms/callers.jsonl: callers.py's `git grep -w` hits at the change's commit for the names the
               change touches (block "U": its header line and the path:line blocks, exactly as probe G appended them);
  definitions  ../2026-12-15_jev-exploration/inputs.jsonl "J_text": the declarations and definitions, in other files at
               the parent commit, of names the added lines use (block "Df": a header line and the context-only diff
               sections, exactly as probe J inserted them).
Inputs:
  USE  "# The change edits <path>." + the changed functions' new signatures (see signatures()) + separator + U.
       No other part of the diff. Asked with the label "Code under review". Only where U exists.
  DEF  "# Lines this change adds to <path>" + the added lines (no other part of the diff, no function context;
       "// ..." where added lines are not adjacent) + separator + Df. Label "Code under review". Only where Df exists.
  ONE  the stored input (as V0: diff + WaRF's function context) + separator + Df + separator + U, each where it
       exists; label "Patch under review (unified diff)" as V0. A change with neither keeps V0 (no call).
The separator is WaRF's function-context separator.

    python build_a.py      # writes a_inputs.jsonl and build_a.log
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
for p in (EXP.parent, EXP / "jev-headroom", EXP / "jev-forms", EXP / "jev-regions"):
    sys.path.insert(0, str(p))
import variants as V  # noqa: E402
from run_regions import PROJECTS  # noqa: E402
from warf.context_extractor import _SEPARATOR  # noqa: E402

G_HEADER = "# Code elsewhere in the project that uses names this change touches (unchanged, at this commit)\n"
DF_HEADER = ("# Declarations and definitions, in other files, of names the added lines use "
             "(unchanged, at the parent commit)\n")
STMT = {"return", "else", "if", "while", "for", "switch", "case", "new", "delete", "throw", "goto", "sizeof", "do",
        "co_return", "co_await", "co_yield", "typedef", "using", "namespace", "public", "private", "protected"}
SPEC = r"(?:(?:template\s*<[^;{}]*>|virtual|static|inline|explicit|constexpr|friend|extern|const|unsigned|signed|" \
       r"struct|class|enum|typename|volatile|mutable|FORCE_INLINE|__forceinline)\s+)*"
DECL = re.compile(r"^\s*" + SPEC + r"((?:[A-Za-z_][\w:]*(?:<[^;(){}]*>)?[\s\*&]+)+)(?:[A-Za-z_]\w*::)*"
                  r"(?:~?[A-Za-z_]\w*|operator\s*\S+)\s*\(")
CTOR = re.compile(r"^\s*(?:explicit\s+|virtual\s+)?(?:[A-Za-z_]\w*::)*~?[A-Za-z_]\w*\s*\(.*[^;\s]\s*$")
TEST_MACRO = re.compile(r"^\s*(?:TEST|TEST_F|TEST_P|TYPED_TEST|TYPED_TEST_P|TEST_CASE|SCENARIO)\s*\(.*\)\s*\{?\s*$")


def is_signature(x):
    """A line that starts a function declaration or definition: a type before `name(` (the first word not a
    statement keyword), or a constructor or destructor definition (`Class::Class(`, `~Name(`, not ending in ;)."""
    code = "".join(t for k, t in V.segments(x) if k == "code")
    m = DECL.match(code)
    if m:
        first = m.group(1).split()[0].rstrip("*&")
        return first not in STMT and not re.match(r"^\s*(?:" + "|".join(STMT) + r")\b", code)
    s = code.strip()
    return bool(CTOR.match(code)) and ("::" in s.split("(")[0] or "~" in s.split("(")[0]) \
        and not re.match(r"^\s*(?:" + "|".join(STMT) + r")\b", code)


def with_continuation(lines, k, cap=6):
    """lines[k] and the following lines until its parentheses close (at most cap lines)."""
    out, depth = [], 0
    for x in lines[k:k + cap]:
        code = "".join(t for kind, t in V.segments(x) if kind == "code")
        out.append(x)
        depth += code.count("(") - code.count(")")
        if depth <= 0:
            break
    return out


def indent(x):
    return len(x.expandtabs(4)) - len(x.expandtabs(4).lstrip())


def signatures(code):
    """The changed functions' new signatures or headers, from the diff's new side (the code after the change):
    (a) every added line that declares or defines a function; (b) for every changed line (added or removed), the
    enclosing function's header: the nearest earlier new-side line of its hunk that starts a function (or a test
    macro such as TEST_F) and is indented less than the changed line, else git's hunk-header text if it starts one.
    Each with its continuation until the parameter list closes; duplicates dropped; in order."""
    diff, _ = V.split_input(code)
    _, hunks = V.parse(diff)
    out = []
    for _, _, suffix, lines in hunks:
        new, before = [], []            # new-side lines; for each line of the hunk, how many new-side lines precede it
        for t, x in lines:
            before.append(len(new))
            if t in (" ", "+"):
                new.append((t, x))
        texts = [y for _, y in new]
        for j, (t, x) in enumerate(lines):
            if t not in ("+", "-") or not x.strip():
                continue
            if t == "+" and is_signature(x):
                out.append("\n".join(with_continuation(texts, before[j])))
                continue
            found = None
            for k in range(before[j] - 1, -1, -1):
                y = texts[k]
                if y.strip() and indent(y) < indent(x) and (is_signature(y) or TEST_MACRO.match(y)):
                    found = "\n".join(with_continuation(texts, k))
                    break
            if found is None and (is_signature(suffix.strip()) or TEST_MACRO.match(suffix.strip())):
                found = suffix.strip()
            if found:
                out.append(found)
    seen, res = set(), []
    for s in out:
        key = s.strip()
        if key not in seen:
            seen.add(key); res.append(s)
    return res


def added_runs(code):
    """The added lines (without '+'), with '// ...' between runs that are not adjacent in the diff."""
    diff, _ = V.split_input(code)
    _, hunks = V.parse(diff)
    out, prev_added = [], False
    for _, _, _, lines in hunks:
        prev_added = False
        for t, x in lines:
            if t == "+":
                if not prev_added and out:
                    out.append("// ...")
                out.append(x)
                prev_added = True
            elif t in (" ", "-"):
                prev_added = False
    return out


def main():
    sample = [json.loads(l) for l in (EXP / "jev-forms" / "sample.jsonl").open(encoding="utf-8")]
    items = {}
    for k, (path, _) in PROJECTS.items():
        for l in path.open(encoding="utf-8"):
            it = json.loads(l); items[it["id"]] = it
    calls = {json.loads(l)["id"]: json.loads(l) for l in (EXP / "jev-forms" / "callers.jsonl").open(encoding="utf-8")}
    j15 = {json.loads(l)["id"]: json.loads(l)
           for l in (EXP / "2026-12-15_jev-exploration" / "inputs.jsonl").open(encoding="utf-8")}
    rows, st = [], {}
    for r in sample:
        it, proj = items[r["id"]], r["project"]
        s = st.setdefault(proj, {"n": 0, "U": 0, "Df": 0, "both": 0, "neither": 0, "sig": 0, "cut": 0,
                                 "chars": {"USE": 0, "DEF": 0, "ONE": 0}})
        s["n"] += 1
        g = calls[r["id"]]["G"]
        U = None
        if g:
            assert g.startswith(it["code"].rstrip("\n") + "\n" + _SEPARATOR + G_HEADER), r["id"]
            U = g[len(it["code"].rstrip("\n") + "\n" + _SEPARATOR):]
        jt = j15[r["id"]].get("J_text")
        Df = DF_HEADER + jt if jt else None
        row = {"id": r["id"], "project": proj, "kind": it["kind"], "domain": it["domain"],
               "visible": it.get("visible"), "USE": None, "DEF": None, "ONE": None}
        try:
            sig = signatures(it["code"])
            runs = added_runs(it["code"])
        except ValueError:                   # a stored diff cut short: no seat built from its lines
            sig, runs = None, None
            s["cut"] += 1
        if U and sig is not None:
            head = f"# The change edits {it['file']}."
            if sig:
                head += " Signatures of the functions it touches, as they read after the change:\n" + "\n".join(sig)
                s["sig"] += 1
            row["USE"] = head + "\n" + _SEPARATOR + U
        if Df and runs:
            row["DEF"] = (f"# Lines this change adds to {it['file']} (only the added lines; no other part of the "
                          f"diff)\n" + "\n".join(runs) + "\n" + _SEPARATOR + Df)
        if U or Df:
            row["ONE"] = it["code"].rstrip("\n") + "\n" + "".join(_SEPARATOR + b for b in (Df, U) if b)
        s["U"] += bool(row["USE"]); s["Df"] += bool(row["DEF"])
        s["both"] += bool(row["USE"] and row["DEF"]); s["neither"] += not (U or Df)
        for v in ("USE", "DEF", "ONE"):
            s["chars"][v] += len(row[v] or "")
        rows.append(row)
    with (HERE / "a_inputs.jsonl").open("w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
    out = []
    for p, s in st.items():
        out.append(f"{p}: {s['n']} changes; USE {s['U']} (with a signature {s['sig']}), DEF {s['Df']}, both {s['both']}; "
                   f"no retrieved code (ONE keeps V0) {s['neither']}; stored diff cut short {s['cut']}; mean characters "
                   + ", ".join(f"{v} {s['chars'][v] / max(1, s['U'] if v == 'USE' else s['Df'] if v == 'DEF' else s['n'] - s['neither']):.0f}"
                               for v in ("USE", "DEF", "ONE")))
    (HERE / "build_a.log").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    main()
