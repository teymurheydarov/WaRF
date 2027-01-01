"""Haiku with a number beside its verdict (README.md): the runner of ../2026-12-24_haiku-natural-mix on half of the changes, with one more line in the reply.

    python run_sure.py check                       # G1, offline -> check.log
    python run_sure.py probe                       # setup probes -> probes.json
    python run_sure.py run --limit 40 --workers 4  # the next 40 unanswered changes; resumes
    python run_sure.py estimate --workers 4        # projection; go / no go
    python run_sure.py first                       # G2: verdict and number of the answers so far
Python 3.14 (WaRF's). Exit codes: 0 done, 1 errors left or no go, 2 usage limit, 3 wrong model, 4 input."""
import argparse
import random
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP / "2026-12-24_haiku-natural-mix"))
import run_haiku_nat as RN  # noqa: E402  (its sets, context, persona and messages; its import points RD at its own files)
RD, NAMES = RN.RD, RN.NAMES

SEED = 20261231
OLD = RD.orch.REPLY_FORMAT
NEW = ("First line of your response must be exactly one word: APPROVE or REJECT.\n"
       "Second line must be exactly one whole number from 0 to 100: how likely it is, in percent, that REJECT is the right verdict "
       "(0 = certainly APPROVE, 100 = certainly REJECT).\n"
       "Subsequent lines: your reasoning.")
NUMBER = re.compile(r"^\W*(\d{1,3})\s*%?(?![\w.])")
STORED = (EXP / "2026-12-08_haiku-vs-jev" / "haiku_answers.jsonl", EXP / "2026-12-17_haiku-seat-confirm" / "haiku_answers_dev.jsonl")

RD.HERE, RD.ANSWERS, RD.PROBES, RD.LOG = HERE, HERE / "answers.jsonl", HERE / "probes.json", HERE / "run.log"
RD.GO_DOLLARS, RD.GO_HOURS = 10.0, 3.0


def number(text):
    """The whole number from 0 to 100 at the start of the second non-empty line, or None."""
    lines = [l for l in text.splitlines() if l.strip()]
    m = NUMBER.match(lines[1]) if len(lines) > 1 else None
    return int(m.group(1)) if m and int(m.group(1)) <= 100 else None


verdict = RD.orch._parse_vote


def verdict_and_number(text):
    """WaRF's reading of the verdict; a reply without a number counts as unreadable, so the runner asks once more."""
    got = verdict(text)
    if number(text) is None:
        raise ValueError(f"no number in the second line: {text[:80]!r}")
    return got


def drawn():
    """{project: the drawn changes}: half of the defects and half of the clean changes."""
    rnd, out = random.Random(SEED), {}
    for name in NAMES:
        ids = {x["id"] for x in RN.lines(RN.SETS[name][2]) if x["project"] == name and not x["defective"]}
        clean = [x for x in RN.lines(RN.SETS[name][1] / "clean_items.jsonl") if x["id"] in ids]
        if len(clean) != len(ids) or len(clean) != len(RN.defects(name)):
            RD.die(4, f"{name}: {len(clean)} clean changes for {len(ids)} rows")
        out[name] = [x for part in (RN.defects(name), clean) for x in rnd.sample(sorted(part, key=lambda x: x["id"]), len(part) // 2)]
    return out


def messages(fmt):
    RD.orch.REPLY_FORMAT, RD.orch._parse_vote, out = fmt, verdict, {}            # the recorder's stand-in reply holds no number
    try:
        for name, items in drawn().items():
            got = RN.messages(name, items)
            if set(got) & set(out):
                RD.die(4, f"{name}: an id is not unique")
            out.update(got)
    finally:
        RD.orch.REPLY_FORMAT, RD.orch._parse_vote = OLD, verdict_and_number
    return out


def check():
    stored = {r["id"]: r["user_sha"] for f in STORED for r in RN.lines(f)}
    stored = {**{r["id"]: r["user_sha"] for r in RN.lines(EXP / "2026-12-24_haiku-natural-mix" / "haiku_answers_nat.jsonl")}, **stored}
    old, new = messages(OLD), messages(NEW)
    same = sum(stored[i] == RD.sha(u)[:16] for i, (_, _, u) in old.items())
    only = sum(old[i][:2] == new[i][:2] and old[i][2][:-len(OLD)] == new[i][2][:-len(NEW)] and new[i][2].endswith(NEW) for i in old)
    cases = [("APPROVE\n12\nFine.", 12), ("REJECT\n\n**88**\n", 88), ("REJECT\n95%\nx", 95), ("APPROVE\n0.15\nx", None), ("APPROVE\nFine, 3 cases.", None), ("REJECT\n101\n", None), ("REJECT", None), ("APPROVE\n7 of 10 cases", 7)]
    read = all(number(t) == n for t, n in cases)
    ok = same == only == len(old) == len(new) == 4200 and read
    log = [f"G1: {same} of {len(old)} messages with the old reply format have the stored hash; {only} new messages differ from them in the reply format only",
           f"{sum(i.endswith(':clean') for i in new)} clean changes and {sum(not i.endswith(':clean') for i in new)} defects; numbers read as intended in {len(cases)} cases: {read}; binary {RD.exe_version()!r}",
           "G1 " + ("PASS" if ok else "FAIL")]
    print("\n".join(log)); (HERE / "check.log").write_text("\n".join(log) + "\n", encoding="utf-8")
    sys.exit(0 if ok else 4)


def first():
    rows = list(RD.answered().values()); p = [number(r["reply"]) for r in rows]
    side = sum((q > 50) == (r["vote"] == "REJECT") and q != 50 for q, r in zip(p, rows))
    RD.say(f"{len(rows)} answers, {sum(q is None for q in p)} without a number, {side} with the number on the side of the verdict, {sum(r['attempts'] > 1 for r in rows)} asked twice; "
           f"numbers with APPROVE {sorted(q for q, r in zip(p, rows) if r['vote'] == 'APPROVE')}, with REJECT {sorted(q for q, r in zip(p, rows) if r['vote'] == 'REJECT')}")
    ok = side >= 0.9 * len(rows) and None not in p; RD.say("G2, understood: " + ("GO" if ok else "NO GO")); sys.exit(0 if ok else 1)


RD.NAMES, RD.SEED, RD.order, RD.requests = NAMES, SEED, lambda ids: _order(ids), lambda: messages(NEW)


def _order(ids):
    o = sorted(ids, key=lambda i: (NAMES.index(i[0]), i[1]))
    random.Random(SEED).shuffle(o)
    return [i for _, i in o]


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=("check", "probe", "run", "estimate", "first"))
    ap.add_argument("--limit", type=int, default=10 ** 9)
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    {"check": check, "probe": RD.probe, "run": lambda: RD.run(a.limit, a.workers), "estimate": lambda: RD.estimate(a.workers), "first": first}[a.cmd]()
