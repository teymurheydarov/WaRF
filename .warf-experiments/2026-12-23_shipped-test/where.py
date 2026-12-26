"""EXPLORATORY, after the scoring: where SHIPPED loses. Nothing here confirms anything.   py where.py -> where.log"""
import json
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
import score_shipped as SS
FW, ns = SS.FW, SS.ns
rows = SS.vectors([json.loads(l) for l in (HERE / "rows.jsonl").open(encoding="utf-8")])
W = json.loads((HERE / "weights.json").read_text(encoding="utf-8"))["arms"]
y = np.array([x["defective"] for x in rows]); pj = np.array([x["project"] for x in rows]); ft = np.array([x["ftype"] for x in rows])
train = [x for R in ns["SETS"].values() for x in R]
tt = [x for x in train if x["ftype"] == "test"]
SS.say(f"training: {len(tt)} of 6000 are test files, {sum(x['defective'] for x in tt)} of them defective")
tau = np.array([x["tau"] for x in rows])
pan = np.array([sum(x["e"].values()) for x in rows]) - tau
notest = [i for i in range(12) if FW.NAMES[i] not in ("test", "seats*test")]
arms = {"PANEL3": pan, "SEATS": FW.margins(rows, W["SEATS"]), "SHIPPED": FW.margins(rows, W["SHIPPED"]),
        "SHIPPED without the test input (refitted)": FW.margins(rows, FW.raw_fit(train, notest))}
ok = {a: (m < 0) == y for a, m in arms.items()}
for a in arms:
    SS.say(f"{a}: " + ", ".join(f"{p} {100 * ok[a][pj == p].mean():.2f}" for p in ("rdb", "ddb", "pp")) + f", all {100 * ok[a].mean():.2f}")
for name, T in (("test files", ft == "test"), ("other files", ft != "test"), ("RocksDB, other files", (ft != "test") & (pj == "rdb")),
                ("RocksDB, test files", (ft == "test") & (pj == "rdb")), ("DuckDB + PPSSPP", pj != "rdb")):
    for a in list(arms)[2:]:
        u, v = int((ok[a] & ~ok["PANEL3"] & T).sum()), int((ok["PANEL3"] & ~ok[a] & T).sum())
        SS.say(f"  {name} ({(T & y).sum()} defective, {(T & ~y).sum()} clean): {a} vs PANEL3 {u}:{v}, p {ns['mcnemar'](u, v):.3g}")
loo = {}
for p, R in ns["SETS"].items():
    rest = [x for q, Q in ns["SETS"].items() if q != p for x in Q]
    loo[p] = 100 * ((FW.margins(R, FW.raw_fit(rest, notest)) < 0) == np.array([x["defective"] for x in R])).mean()
SS.say("training projects without the test input, leave-one-out: " + ", ".join(f"{p} {b:.2f}" for p, b in loo.items()) + " (with it 78.85, 76.00, 78.05)")
(HERE / "where.log").write_text("\n".join(SS.out) + "\n", encoding="utf-8")
