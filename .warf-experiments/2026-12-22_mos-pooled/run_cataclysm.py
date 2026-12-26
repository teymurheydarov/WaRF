"""PANEL3 on the Cataclysm-DDA set, one shuffled queue of defects and clean changes (README.md "The reviews").

The review itself is ../2026-12-20_mos-unmatched/run_panel3.py's review(): the same seats, context, logodds pooling,
every seat asked, stop at the first HTTP 402. Prints no vote and no accuracy.

    python run_cataclysm.py N      # the queue's first N reviews -> sessions.jsonl (resumes); N = 100 is the probe
"""
import importlib.util
import json
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
BL = EXP / "big-cataclysm"
sys.path.insert(0, str(EXP / "2026-12-20_mos-unmatched"))
import run_panel3 as RP  # noqa: E402


def panel():
    spec = importlib.util.spec_from_file_location("panel_cataclysm", BL / "panel.py")
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    seats = mod.panel3()
    assert [s.name for s in seats] == ["BOUNDARY", "LOCATE", "CHECKLIST"]
    prof = HERE / "panel3.json"
    RP.RJ.save_profiles(prof, seats)
    if prof.read_bytes() != (BL / "panel3.json").read_bytes():
        raise SystemExit("panel3.json differs from ../big-cataclysm/panel3.json")
    RP.say("panel3.json identical to ../big-cataclysm/panel3.json")
    return prof


CONTEXT = RP.RJ.context_of(BL, "cataclysm")
RP.panel = panel
RP.RJ.context_of = lambda folder, name: CONTEXT       # review() asks for Blender's by name


def queue():
    defects = [x for x in map(json.loads, (BL / "items.jsonl").open(encoding="utf-8")) if x["kind"] == "defective"]
    clean = [json.loads(l) for l in (HERE / "clean_items.jsonl").open(encoding="utf-8")][:1000]
    assert len(defects) == len(clean) == 1000 and len({x["commit"] for x in clean}) == 1000
    q = defects + clean
    assert len({x["id"] for x in q}) == 2000
    random.Random(20261222).shuffle(q)
    return q


def main(n):
    q = queue()[:int(n)]
    RP.say(f"queue: first {len(q)} of 2000 ({sum(x['kind'] == 'defective' for x in q)} defects)")
    ok = RP.review(q, HERE / "sessions.jsonl")
    builds = {}
    for l in (HERE / "sessions.jsonl").open(encoding="utf-8"):
        for v in json.loads(l)["votes"]:
            b = v["reasoning"].split("[", 1)[1].split(":")[0]
            builds.setdefault(v["agent"], {}).setdefault(b, 0)
            builds[v["agent"]][b] += 1
    RP.say(f"Jev builds per seat: {builds}")
    (HERE / f"run_{n}.log").write_text("\n".join(RP.log) + "\n", encoding="utf-8")
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main(sys.argv[1])
