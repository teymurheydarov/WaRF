"""Haiku on the natural mix (README.md): the runner of ../2026-12-17_haiku-seat-confirm with another list of changes.

    python run_haiku_nat.py check                       # G1, offline -> check.log
    python run_haiku_nat.py probe                       # setup probes -> probes.json
    python run_haiku_nat.py run --limit 40 --workers 6  # the next 40 unanswered changes; resumes
    python run_haiku_nat.py estimate --workers 6        # projection; go / no go
Python 3.14 (WaRF's). Exit codes as in run_haiku_dev.py: 0 done, 1 errors left, 2 usage limit, 3 wrong model, 4 input."""
import argparse
import json
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP / "2026-12-17_haiku-seat-confirm")); sys.path.insert(0, str(EXP / "2026-12-08_haiku-vs-jev"))
import run_haiku as RB  # noqa: E402  (Blender, Krita, Cataclysm-DDA)
import run_haiku_dev as RD  # noqa: E402  (RocksDB, DuckDB, PPSSPP; its call, run and estimate are used)

NAT = EXP / "2026-12-23_shipped-test"
SETS = {   # name: (stored set with the defects, new clean changes, rows scored for the Jev arms)
    "blender": ("big-blender", EXP / "2026-12-20_mos-unmatched", EXP / "2026-12-20_mos-unmatched" / "rows_new.jsonl"),
    "krita": ("big-krita", EXP / "2026-12-22_mos-krita", EXP / "2026-12-22_mos-krita" / "rows.jsonl"),
    "cataclysm": ("big-cataclysm", EXP / "2026-12-22_mos-pooled", EXP / "2026-12-22_mos-pooled" / "rows.jsonl"),
    "rdb": ("rdb-set", NAT / "rdb", NAT / "rows.jsonl"), "ddb": ("ddb-set", NAT / "ddb", NAT / "rows.jsonl"),
    "pp": ("pp-set", NAT / "pp", NAT / "rows.jsonl")}
NAMES, SEED, AGAIN = tuple(SETS), 20261224, 70
EXES = sorted(Path(r"C:\Users\Teymur Heydarov\AppData\Local\Claude-Data\claude_pzs8sxrjxfjjc\claude-code").glob("*/*/claude.exe"))
lines = lambda p: [json.loads(l) for l in p.open(encoding="utf-8")]  # noqa: E731

RD.EXE, RD.HERE = EXES[-1], HERE
RD.ANSWERS, RD.PROBES, RD.LOG = HERE / "haiku_answers_nat.jsonl", HERE / "probes.json", HERE / "run.log"
RD.GO_DOLLARS, RD.GO_HOURS = 10.0, 4.0


def order(ids):
    o = sorted(ids, key=lambda i: (NAMES.index(i[0]), i[1]))
    random.Random(SEED).shuffle(o)
    return [i for _, i in o]


def context_of(name):
    return RD.context_of(name) if name in RD.SETS else RB.context_of(EXP / SETS[name][0], name)


def persona_of(name):
    if name in RD.SETS:
        return RD.persona_of(name)
    p = {x["name"]: x for x in json.loads((EXP / SETS[name][0] / "panel3.json").read_text(encoding="utf-8"))}["BOUNDARY"]["persona"]
    if RD.persona_hash(p) != RD.PERSONA_HASH:
        RD.die(4, f"{name}: BOUNDARY's persona is not the stored one")
    return p


def messages(name, items):
    """{id: (name, persona, user message)} as WaRF's _call_agent builds them for BOUNDARY on a text model."""
    rec, real, out = RD._Recorder(), RD.orch.get_provider, {}
    persona, ctx = persona_of(name), context_of(name)
    RD.orch.get_provider = lambda _: rec
    try:
        for it in items:
            RD.orch._call_agent(persona, it["code"], it["domain"], input_label=RD.INPUT_LABEL, context=ctx,
                                provider="claude_cli", model=RD.MODEL)
            system, user, model = rec.seen
            if system != persona or model != RD.MODEL or it["code"] not in user or not user.endswith(RD.orch.REPLY_FORMAT):
                RD.die(4, f"{it['id']}: the recorded request is not BOUNDARY's text-model request")
            out[it["id"]] = (name, persona, user)
    finally:
        RD.orch.get_provider = real
    return out


def defects(name):
    return [x for x in lines(EXP / SETS[name][0] / "items.jsonl") if x["kind"] == "defective"]


def requests():
    if RB.INPUT_LABEL != RD.INPUT_LABEL:
        RD.die(4, "the two earlier runs used different input labels")
    out = {}
    for name in NAMES:
        ids = {x["id"] for x in lines(SETS[name][2]) if x["project"] == name and not x["defective"]}
        clean = [x for x in lines(SETS[name][1] / "clean_items.jsonl") if x["id"] in ids]
        again = random.Random(SEED).sample(sorted(defects(name), key=lambda x: x["id"]), AGAIN)
        got = messages(name, clean + again)
        if len(clean) != len(ids) or len(got) != len(ids) + AGAIN or set(got) & set(out):
            RD.die(4, f"{name}: {len(clean)} clean changes for {len(ids)} rows, or an id is not unique")
        out.update(got)
    return out


def check():
    stored = {r["id"]: r["user_sha"] for f in (RB.ANSWERS, EXP / "2026-12-17_haiku-seat-confirm" / "haiku_answers_dev.jsonl")
              for r in lines(f)}
    log, bad = [], 0
    for name in NAMES:
        m = messages(name, defects(name))
        same = sum(stored[i] == RD.sha(u)[:16] for i, (_, _, u) in m.items())
        bad += len(m) - same
        log.append(f"G1 {name}: {same} of {len(m)} defect messages have the stored hash")
    req = requests()
    log.append(f"{len(req)} requests, {sum(i.endswith(':clean') for i in req)} clean; mean length "
               f"{sum(len(u) for _, _, u in req.values()) / len(req):.0f} characters; binary {RD.EXE.parent.parent.name}, "
               f"{RD.exe_version()!r}")
    log.append("G1 " + ("PASS" if not bad else "FAIL"))
    print("\n".join(log)); (HERE / "check.log").write_text("\n".join(log) + "\n", encoding="utf-8")
    sys.exit(4 if bad else 0)


RD.NAMES, RD.SEED, RD.order, RD.requests = NAMES, SEED, order, requests
if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=("check", "probe", "run", "estimate"))
    ap.add_argument("--limit", type=int, default=10 ** 9)
    ap.add_argument("--workers", type=int, default=6)
    a = ap.parse_args()
    {"check": check, "probe": RD.probe, "run": lambda: RD.run(a.limit, a.workers),
     "estimate": lambda: RD.estimate(a.workers)}[a.cmd]()
