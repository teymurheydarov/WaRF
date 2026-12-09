"""The regex lint seat that ../pooled-dev/history/lint_seat.py defines (written from RocksDB's 37 history defects,
never run before) on the 800 RocksDB test changes: how often it fires on defects and clean changes, and on how many
of PANEL3's misses. Stored data only, no calls (development; its rules are RocksDB's, so only RocksDB is scored).

    python lint_check.py      # writes lint_check.log"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent / "pooled-dev" / "history"))
import headroom as H  # noqa: E402
import lint_seat  # noqa: E402

out = []


def say(s=""):
    out.append(s); print(s, flush=True)


D = H.PROJ["RocksDB"]
ids = D["ids"]
P = [i for i in ids if D["Y"][i] == -1]; N = [i for i in ids if D["Y"][i] == 1]
margin, _ = H.panel3_pred(D)
hit = {i: lint_seat.hits(D["items"][i]["code"]) for i in ids}
say("RocksDB, 800 test changes: lint rules (lint_seat.py) and PANEL3 (rep 0)")
for rule in list(lint_seat.RULES) + [None]:
    f = (lambda i: bool(hit[i])) if rule is None else (lambda i, r=rule: r in hit[i])
    dp = [i for i in P if f(i)]; cn = [i for i in N if f(i)]
    missed = [i for i in dp if margin[i] >= 0]
    say(f"  {rule or 'any':<9} fires on {len(dp):3d} defects ({len(missed)} of them missed by PANEL3) and {len(cn):3d} clean"
        f" ({sum(1 for i in cn if margin[i] >= 0)} of them approved by PANEL3)")
(HERE / "lint_check.log").write_text("\n".join(out) + "\n", encoding="utf-8")
