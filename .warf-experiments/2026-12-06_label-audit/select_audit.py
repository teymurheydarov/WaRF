"""Label audit: groups, sample, batches and controls 1-4 (README.md). Stored data only: no Jev call, no auditor.

Draws, all from one random.Random(20261206), in this order (README.md "Sample"): ERR defective (50, pooled), ERR
clean (50, pooled); REF defective, REF clean (per project as many as its ERR draw); known-answer items per project
(defective batch: 4 of judge A's "no" candidates; clean batch: 4 of the 40 history defects); then each batch's
order (per project: the defective batch, then the clean batch).

    python select_audit.py      # writes sample.jsonl, inputs/, prompts/, select_audit.log; exit 1 if a control fails"""
import hashlib
import json
import random
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP.parent)); sys.path.insert(0, str(EXP / "big-test"))
import score as S  # noqa: E402  (../big-test/score.py; its main is guarded)

NAMES = ("cataclysm", "blender", "krita")
PROJECT = {"cataclysm": "Cataclysm-DDA", "blender": "Blender", "krita": "Krita"}
CLASSES = ("defective", "clean")
KIND = {"defective": "fix", "clean": "change"}          # batch names carry no class word
SEED, N_GROUP, N_KNOWN, FIX_CAP = 20261206, 50, 4, 8000
SIZES = {("cataclysm", "defective"): (285, 173, 609), ("blender", "defective"): (236, 146, 634),
         ("krita", "defective"): (305, 214, 572), ("cataclysm", "clean"): (275, 169, 587),
         ("blender", "clean"): (278, 162, 549), ("krita", "clean"): (297, 176, 563)}   # README "Groups"
SEAT_BA = {"BOUNDARY": (72.7, 72.9, 69.6), "LOCATE": (70.3, 73.2, 68.9), "CHECKLIST": (71.8, 71.2, 68.7)}

CHANGE_PROMPT = """# Judge instructions ({Project} changes; label audit, written 2026-12-06)

You judge, for each change, whether **this change introduced a real defect**.
You see the change (its diff with context and function bodies). You may read the {Project} repository at
C:\\workdir\\warf\\repos\\{name} with read-only git plumbing (`git -C <repo> show <sha>:<path>`, `git log`,
`git grep <sha>`, `git blame`), including its history after the change. Never check out, reset, stash or touch its
working tree. Do not use any other source.

For each change decide:
- **introduced**:
  - `yes`: a real defect (wrong result, crash, undefined behaviour, leak, compile or link failure on a
    supported configuration, broken interface) lies in lines this change added or changed;
  - `no`: you find no such defect; a style, naming, performance, documentation, configuration or test
    concern is `no`, and so is a defect that was already there before this change;
  - `unsure`: you cannot tell from the change and the repository.
- **evidence**: `later_fix` if a later commit repairs the defect (name it in **fix**), `code` if the defect is
  clear from the change and the repository without such a commit, `none` if introduced is `no` or `unsure`.
- **fix**: the full sha of that later commit as a string, or null.
- **visible**: `diff` if a careful reviewer could see the defect from the change's diff alone,
  `needs_other_file` if it needs another file or a caller, `not_visible` if it is not visible from
  code (or there is no defect).
- **defect**: one sentence naming the defect in this change (or `none`).
- **reason**: one sentence for your verdict.

Judge each change on its own. Write one JSON line per change, exactly:
`{{"judge": "<A|B>", "base": "<base>", "introduced": "...", "evidence": "...", "fix": null, "visible": "...", "defect": "...", "reason": "..."}}`
(with "fix" the sha string when evidence is `later_fix`).
"""

out = []


def say(s=""):
    out.append(s); print(s, flush=True)


def jsonl(path):
    return [json.loads(l) for l in path.open(encoding="utf-8") if l.strip()]


def frozen_ok(name):
    folder, ok = EXP / f"big-{name}", True
    for line in (folder / "FROZEN.sha256").read_text(encoding="utf-8").splitlines():
        if line.strip():
            digest, fname = line.split(None, 1)
            ok &= hashlib.sha256((folder / fname.lstrip("*")).read_bytes()).hexdigest() == digest
    return ok


def decisions(name):
    """score.py's data, PANEL3's rep-0 decisions and each seat's alone (own Platt fit per training set, tau)."""
    D = S.load_big(name)
    seat = {s: {} for s in S.P3}
    for k, test in enumerate(D["folds"][0]):
        train = [i for f in D["folds"][0][:k] + D["folds"][0][k + 1:] for i in f]
        ys = [D["Y"][i] for i in train]
        fits = {s: S.fit_platt([D["R"][s][i] for i in train], ys) for s in S.P3}
        for i in test:
            for s in S.P3:
                seat[s][i] = fits[s].evidence(D["R"][s][i]) >= D["tau"][i]
    return D, S.predict(D, 0)["PANEL3"], seat


def groups(D, p3, seat):
    """Per class: PANEL3's errors, ERR (PANEL3 and every seat alone wrong), REF (all right), in items order."""
    ok = lambda p, i: p[i] == (D["Y"][i] == 1)  # noqa: E731
    g = {}
    for cls, y in (("defective", -1), ("clean", 1)):
        ids = [i for i in D["ids"] if D["Y"][i] == y]
        g[cls] = {"wrong": [i for i in ids if not ok(p3, i)],
                  "ERR": [i for i in ids if not ok(p3, i) and all(not ok(seat[s], i) for s in S.P3)],
                  "REF": [i for i in ids if ok(p3, i) and all(ok(seat[s], i) for s in S.P3)]}
    return g


def block_fix(c):
    """../big-<name>/judge.py's block, unchanged."""
    fix = c["fix_diff"] if len(c["fix_diff"]) <= FIX_CAP else c["fix_diff"][:FIX_CAP] + "\n[... fix diff cut ...]"
    return (f"## base: {c['base']}\n\ncommit {c['commit']} ({c['date']}): {c['subject']}\nfile: {c['file']}\n\n"
            f"### The change\n```\n{c['code']}\n```\n\n### The later fix ({c['fix']}, {c['fix_days']} days later): "
            f"{c['fix_subject']}\n```\n{fix}\n```\n")


def block_change(r):
    """The same block without the later fix."""
    return (f"## base: {r['base']}\n\ncommit {r['commit']} ({r['date']}): {r['subject']}\nfile: {r['file']}\n\n"
            f"### The change\n```\n{r['code']}\n```\n")


HEAD = r"## base: \S+\n\ncommit [0-9a-f]{40} \(\d{4}-\d\d-\d\d\): [^\n]*\nfile: [^\n]+\n\n### The change\n```\n.*\n```\n"
BLOCK = {"fix": re.compile(HEAD + r"\n### The later fix \([0-9a-f]{40}, \d+ days later\): [^\n]*\n```\n.*\n```\n",
                           re.S),
         "change": re.compile(HEAD, re.S)}


def blind_ok(text, kind):
    """Each block has exactly the fixed structure (headers, the change, and for a fix batch the fix), so outside its
    code fences a block holds only the headers; a fix section in every block of a fix batch, in none otherwise.
    (A fence inside the content, as in a fix commit's message, does not confuse this check.)"""
    head, _, rest = text.partition("\n\n")
    starts = [m.start() for m in re.finditer(r"(?m)^## base: ", rest)]
    bad = [] if re.fullmatch(r"# Batch \S+: \d+ (candidates|changes)", head) and starts and starts[0] == 0 else [head]
    for k, s in enumerate(starts):
        body = rest[s:starts[k + 1] - 2] if k + 1 < len(starts) else rest[s:]
        n_fix = body.count("\n### The later fix (")
        if not BLOCK[kind].fullmatch(body) or n_fix != (1 if kind == "fix" else 0):
            bad.append(body[:80])
    return not bad, bad[:3]


def main():
    ok_all = True
    for name in NAMES:
        f_ok = frozen_ok(name)
        ok_all &= f_ok
        say(f"control 1, {name}: FROZEN.sha256 {'passes' if f_ok else 'FAILS'}")
    ref = json.loads((EXP / "big-test" / "score.json").read_text(encoding="utf-8"))
    G, DATA = {}, {}
    for j, name in enumerate(NAMES):
        D, p3, seat = decisions(name)
        DATA[name] = D
        b3 = S.ba(D, p3)
        rep = b3 == ref[name]["PANEL3"]["ba0"]
        sb = {s: round(100 * S.ba(D, seat[s]), 1) for s in S.P3}
        rep &= all(sb[s] == SEAT_BA[s][j] for s in S.P3)
        g = G[name] = groups(D, p3, seat)
        for cls in CLASSES:
            got = (len(g[cls]["wrong"]), len(g[cls]["ERR"]), len(g[cls]["REF"]))
            rep &= got == SIZES[(name, cls)]
            say(f"  {name} {cls}: PANEL3 wrong {got[0]}, ERR {got[1]}, REF {got[2]} (README {SIZES[(name, cls)]})")
        ok_all &= rep
        say(f"control 2, {name}: {'OK' if rep else 'FAILED'} (PANEL3 {100 * b3:.1f}%, stored "
            f"{100 * ref[name]['PANEL3']['ba0']:.1f}%; alone " + ", ".join(f"{s} {v}%" for s, v in sb.items()) + ")")

    rng = random.Random(SEED)
    draw = {(n, c): {} for n in NAMES for c in CLASSES}
    for cls in CLASSES:
        pick = rng.sample([(n, i) for n in NAMES for i in G[n][cls]["ERR"]], N_GROUP)
        for n in NAMES:
            draw[(n, cls)]["ERR"] = [i for m, i in pick if m == n]
    for cls in CLASSES:
        for n in NAMES:
            draw[(n, cls)]["REF"] = rng.sample(G[n][cls]["REF"], len(draw[(n, cls)]["ERR"]))
    cands, clean_subject = {}, {}
    for n in NAMES:
        folder = EXP / f"big-{n}"
        cands[n] = jsonl(folder / "candidates.jsonl")
        verdict_a = {r["base"]: r["introduced"] for f in sorted((folder / "judgements").glob("A_*.jsonl"))
                     for r in jsonl(f)}
        a_no = [c for c in cands[n] if verdict_a.get(c["base"]) == "no"]
        draw[(n, "defective")]["KNOWN"] = rng.sample(a_no, N_KNOWN)
        hist = jsonl(folder / "history.jsonl")
        draw[(n, "clean")]["KNOWN"] = rng.sample(hist, N_KNOWN)
        clean_subject[n] = {r["base"]: r for r in jsonl(folder / "clean_matched.jsonl")}

    (HERE / "inputs").mkdir(exist_ok=True); (HERE / "prompts").mkdir(exist_ok=True)
    rows = []
    for n in NAMES:
        folder, D = EXP / f"big-{n}", DATA[n]
        by_base = {c["base"]: c for c in cands[n]}
        # the judges' batch files as written on this machine by judge.py (text mode: CRLF), raw bytes
        judges_raw = b"\n".join(f.read_bytes() for f in sorted((folder / "judge_inputs").glob("A_*.md")))
        for cls in CLASSES:
            kind, d = KIND[cls], draw[(n, cls)]
            entries = ([("ERR", D["items"][i]) for i in d["ERR"]] + [("REF", D["items"][i]) for i in d["REF"]]
                       + [("KNOWN", r) for r in d["KNOWN"]])
            rng.shuffle(entries)
            blocks, same_as_judges = [], True
            for pos, (grp, r) in enumerate(entries):
                if kind == "fix":
                    b = block_fix(by_base[r["base"]])
                    same_as_judges &= b.replace("\n", "\r\n").encode("utf-8") in judges_raw
                else:
                    if grp == "KNOWN":
                        rec = by_base[r["base"]]
                    else:
                        cm = clean_subject[n][r["base"]]
                        if cm["code"] != r["code"] or cm["commit"] != r["commit"]:
                            raise SystemExit(f"{r['base']}: clean_matched.jsonl and items.jsonl differ")
                        rec = dict(r, subject=cm["subject"])
                    b = block_change(rec)
                if "\r" in b:
                    raise SystemExit(f"{r['base']}: a carriage return in the block would change in text mode")
                blocks.append(b)
                rows.append({"name": n, "class": cls, "batch": f"{n}_{kind}", "position": pos, "base": r["base"],
                             "id": r.get("id") if grp != "KNOWN" else None, "group": grp,
                             "known": None if grp != "KNOWN" else ("judge A no" if kind == "fix" else "history")})
            unit = "candidates" if kind == "fix" else "changes"
            text = f"# Batch {n}_{kind}: {len(blocks)} {unit}\n\n" + "\n\n".join(blocks)
            # written as judge.py wrote the judges' batches (text mode), so a block's bytes equal theirs
            (HERE / "inputs" / f"{n}_{kind}.md").write_text(text, encoding="utf-8")
            if kind == "fix":
                shutil.copyfile(folder / "judge_prompt.md", HERE / "prompts" / f"{n}_fix.md")
                ok_all &= same_as_judges
                say(f"control 3, {n}_fix: every block byte-identical to a block of the judges' batches: {same_as_judges}")
            else:
                (HERE / "prompts" / f"{n}_change.md").write_text(
                    CHANGE_PROMPT.format(Project=PROJECT[n], name=n), encoding="utf-8", newline="\n")
            b_ok, bad = blind_ok(text, kind)
            ok_all &= b_ok
            counts = {g: sum(1 for grp, _ in entries if grp == g) for g in ("ERR", "REF", "KNOWN")}
            say(f"control 4, {n}_{kind}: {'OK' if b_ok else 'FAILED ' + repr(bad)}; {len(blocks)} items "
                f"(ERR {counts['ERR']}, REF {counts['REF']}, known {counts['KNOWN']})")
    with (HERE / "sample.jsonl").open("w", encoding="utf-8", newline="\n") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    for sub in ("inputs", "prompts"):
        for p in sorted((HERE / sub).glob("*.md")):
            say(f"sha256 {hashlib.sha256(p.read_bytes()).hexdigest()}  {sub}/{p.name}")
    say("CONTROLS " + ("PASS" if ok_all else "FAIL"))
    (HERE / "select_audit.log").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
    return ok_all


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
