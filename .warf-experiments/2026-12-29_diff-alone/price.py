"""The price of the test, from the captured requests (dry.json) and the token counts of the stored answers. No call.

What falls away is the same text in every request of a change. Its tokens come from the change's own rate: the tokens of its BOUNDARY request
minus the project's fixed part (questions and project context), divided by the characters of the code. Checked on 128 changes whose tokens were
measured in both forms.

    py price.py        # Python 3.9 with numpy; price.log, price.json"""
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / "2026-12-25_jev-1.16"
SEATS, PRICE = ("BOUNDARY", "LOCATE", "CHECKLIST"), 2.1e-8
out = []


def say(s):
    out.append(s); print(s, flush=True)


def lines(p):
    return [json.loads(l) for l in p.open(encoding="utf-8") if l.strip()]


D = json.loads((HERE / "dry.json").read_text(encoding="utf-8"))["requests and characters per seat, with the context and alone"]
S = lines(OLD / "new.jsonl") + lines(OLD / "full.jsonl")
used, project = {(s["artifact"], v["agent"]): v["tokens_in"] for s in S for v in s["votes"]}, {s["artifact"]: s["project"] for s in S}
ids = list(D); both = [i for i in ids if len(D[i]) == 2]; assert len(ids) == 8400 == len(project) and len(both) == 6536
block = {i: (D[i][0][0][1] - D[i][1][0][1] if len(D[i]) == 2 else 0) for i in ids}                 # characters of the context in one request
assert all(D[i][0][j][0] == D[i][1][j][0] and D[i][0][j][1] - D[i][1][j][1] == block[i] * D[i][0][j][0] for i in both for j in range(3))
code = {i: D[i][0][0][1] for i in ids}                                                             # characters of the BOUNDARY request
gone = {}
for q in dict.fromkeys(project.values()):
    I = [i for i in ids if project[i] == q]; x, y = np.array([code[i] for i in I], float), np.array([used[i, "BOUNDARY"] for i in I], float)
    short = np.argsort(x)[:len(I) // 5]; r, c = np.polyfit(x[short], y[short], 1); least = x.min()  # the fixed part, from the shortest fifth
    for i in I:
        gone[i] = block[i] * (used[i, "BOUNDARY"] - (c + r * least)) / max(code[i] - least, 1)
fwd = {r["id"]: r["tokens_in"] for r in lines(HERE.parent / "jev-forms" / "probe.jsonl") if r["view"] == "FWD"}
same = [used[i, "BOUNDARY"] - fwd[i] for i in fwd if i in D and len(D[i]) == 1]; m = [i for i in fwd if i in D and len(D[i]) == 2]
assert set(same) == {0}
true, est = sum(used[i, "BOUNDARY"] - fwd[i] for i in m), sum(gone[i] for i in m)
say(f"check: {len(same)} changes without a context took the same number of tokens in both measurements; on {len(m)} with one the context "
    f"takes {true:,.0f} tokens, estimated {est:,.0f} ({100 * (est / true - 1):+.1f}%)")
now = {(i, s): used[i, s] for i in ids for s in SEATS}
new = {(i, s): used[i, s] - gone[i] * D[i][0][j][0] for i in both for j, s in enumerate(SEATS)}
tot = lambda T, I: sum(T[i, s] for i in I for s in SEATS)  # noqa: E731
A, B, C = tot(now, ids), tot(now, both), tot(new, both)
say(f"stored answers: {A:,} tokens, ${A * PRICE:.2f} for all 8,400 changes; the 6,536 with a function context ${B * PRICE:.2f}")
say(f"the same 6,536 with the diff alone: {C:,.0f} tokens in {sum(D[i][1][j][0] for i in both for j in range(3)):,} requests, ${C * PRICE:.2f}")
say(f"what WaRF would save on these 8,400 changes: ${(B - C) * PRICE:.2f} of ${A * PRICE:.2f}, {100 * (B - C) / A:.0f}%")
probe = json.loads((HERE / "probe_ids.json").read_text(encoding="utf-8")); p, q = tot(new, probe["alone"]), tot(now, probe["again"])
say(f"probe: 600 with the diff alone ${p * PRICE:.3f}, 60 control reviews ${q * PRICE:.3f}; the rest ${(C - p) * PRICE:.2f}; together ${(C + q) * PRICE:.2f}")
say("saved per project: " + ", ".join(f"{k} {100 * (tot(now, I) - tot(new, I)) / tot(now, [i for i in ids if project[i] == k]):.0f}%"
                                      for k in dict.fromkeys(project.values()) for I in [[i for i in both if project[i] == k]]))
(HERE / "price.log").write_text("\n".join(out) + "\n", encoding="utf-8")
(HERE / "price.json").write_text(json.dumps({"alone": C * PRICE, "again": q * PRICE, "probe": p * PRICE, "share of the probe": p / tot(now, probe["alone"])}, indent=1),
                                 encoding="utf-8")
