"""B (README.md): does the prose project context move Jev? Stored answers only, no calls.

../pooled-dev/context/answers.jsonl: one jev-1.14 verdict per RocksDB change in the states `plain` (WaRF's input) and
`ctx` (the build rules of rocksdb_context.md before it).

    python context_check.py      # writes context_check.log"""
import json
import math
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP / "jev-headroom"))
import headroom as H  # noqa: E402

out = []


def say(s=""):
    out.append(s); print(s, flush=True)


def lo(p):
    p = min(0.99, max(0.01, p))
    return math.log((1 - p) / p)


D = H.PROJ["RocksDB"]
p = {}
for l in (EXP / "pooled-dev" / "context" / "answers.jsonl").open(encoding="utf-8"):
    r = json.loads(l)
    if r["state"] in ("plain", "ctx"):
        p[(r["id"], r["state"])] = r["answers"]["verdict"]["p"]["REJECT"]
ids = [i for i in D["ids"] if (i, "plain") in p and (i, "ctx") in p]
P = [i for i in ids if D["Y"][i] == -1]; N = [i for i in ids if D["Y"][i] == 1]
cors = [statistics.correlation([lo(p[(i, "plain")]) for i in g], [lo(p[(i, "ctx")]) for i in g]) for g in (P, N)]
rho = sum(cors) / 2
shift = statistics.fmean(p[(i, "ctx")] - p[(i, "plain")] for i in ids)
say(f"RocksDB, {len(ids)} changes ({len(P)} defective, {len(N)} clean), jev-1.14 verdict without / with the build rules")
say(f"  within-class correlation of the log-odds: defective {cors[0]:.3f}, clean {cors[1]:.3f}, mean {rho:.3f}")
say(f"  mean shift of p(REJECT) with the context: {shift:+.3f}")
say(f"  AUC without {H.auc({i: p[(i, 'plain')] for i in ids}, P, N):.3f}, with {H.auc({i: p[(i, 'ctx')] for i in ids}, P, N):.3f}")
say(f"Rule (README B): correlation >= 0.95 -> {'the prose context barely moves Jev; probe E runs' if rho >= 0.95 else 'the context moves Jev; probe E does not run'}")
(HERE / "context_check.log").write_text("\n".join(out) + "\n", encoding="utf-8")
