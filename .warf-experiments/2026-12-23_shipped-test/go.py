"""Gate after the probe and after the full run (README.md "Probe", K3). Reads tokens and Jev builds, no vote.

    python go.py 50      # each project has its first 50 reviews; projected cost of the whole test at most $1.60
    python go.py 800     # K3: each project has 800 reviews, one build per seat, the builds the weights were fitted on
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent


def builds(path):
    b = {}
    for s in map(json.loads, path.open(encoding="utf-8")):
        for v in s["votes"]:
            b.setdefault(v["agent"], set()).add(v["reasoning"].split("[", 1)[1].split(":")[0])
    return b


need, tok, n, spent = int(sys.argv[1]), {}, {}, 0
want = builds(EXP / "2026-12-22_mos-pooled" / "sessions.jsonl")
ok = all(len(b) == 1 for b in want.values()) and len(want) == 3
for f in ("2026-12-22_mos-krita/sessions.jsonl", "2026-12-20_mos-unmatched/sessions_new.jsonl",
          "2026-12-20_mos-unmatched/sessions_defects.jsonl"):
    same = builds(EXP / f) == want
    print(f"builds of {f} (training) {'equal' if same else 'DIFFER: ' + str(builds(EXP / f))}"); ok &= same
for name in ("rdb", "ddb", "pp"):
    ses = [json.loads(l) for l in (HERE / name / "sessions.jsonl").open(encoding="utf-8")]
    same = builds(HERE / name / "sessions.jsonl") == want
    ok &= same and len(ses) == need == len({s["artifact"] for s in ses})
    for s in ses:
        k = (name, s["kind"]); n[k] = n.get(k, 0) + 1
        tok[k] = tok.get(k, 0) + sum(v["tokens_in"] for v in s["votes"])
    print(f"{name}: {len(ses)} reviews, builds {'as in training' if same else builds(HERE / name / 'sessions.jsonl')}")
spent = sum(tok.values()) * 4.2e-8
usd = sum(400 * tok[k] / n[k] * 4.2e-8 for k in n)
print(f"training builds {want}; tokens per review {({'/'.join(k): round(tok[k] / n[k]) for k in n})}")
print(f"spent ${spent:.3f}; whole test at these means ${usd:.2f}")
if not ok or len(n) != 6 or (need == 50 and usd > 1.60):
    raise SystemExit("gate FAILED: stop")
print("gate PASS")
