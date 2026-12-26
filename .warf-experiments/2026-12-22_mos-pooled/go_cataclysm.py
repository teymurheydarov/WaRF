"""Gate between the probe and the remaining reviews of Cataclysm-DDA (README.md "Steps", 3). Reads no answer."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
tok, n, builds = {}, {}, {}
for name, d in (("krita", HERE.parent / "2026-12-22_mos-krita"), ("cataclysm", HERE)):
    for s in map(json.loads, (d / "sessions.jsonl").open(encoding="utf-8")):
        k = (name, s["kind"]); n[k] = n.get(k, 0) + 1
        for v in s["votes"]:
            tok[k] = tok.get(k, 0) + v["tokens_in"]
            builds.setdefault(v["agent"], set()).add(v["reasoning"].split("[", 1)[1].split(":")[0])
usd = sum(1000 * tok[k] / n[k] * 4.2e-8 for k in n)
same = len(builds) == 3 and all(len(b) == 1 for b in builds.values())
print(f"reviews {n}; projected cost of the whole test ${usd:.2f}; builds {builds}")
if usd > 2.5 or not same or len(n) != 4:
    raise SystemExit("probe gate FAILED: stop")
print("probe gate PASS")
