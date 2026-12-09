"""How much of Jev's separation is the file type? Stored answers only, no calls (development).

The survival-screened clean controls are matched on added lines but not on file type, and they are far more
often headers than the defects are. For RocksDB, DuckDB and PPSSPP: the AUC of the file type alone (source >
test > header, by the defect share of each type in the set), each seat's AUC within source files and within
headers, and PANEL3's balanced accuracy within each type (WaRF logodds rule, 10-fold, rep 0, as cross.py).

    python strata.py      # writes strata.log"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import headroom as H  # noqa: E402  (loads the three projects; its own report is not rewritten here)

out = []


def say(s=""):
    out.append(s); print(s, flush=True)


for name, D in H.PROJ.items():
    ids = D["ids"]
    P = [i for i in ids if D["Y"][i] == -1]; N = [i for i in ids if D["Y"][i] == 1]
    t = {i: H.ftype(D["items"][i]["file"]) for i in ids}
    share = {k: sum(1 for i in P if t[i] == k) / max(1, sum(1 for i in ids if t[i] == k)) for k in set(t.values())}
    say(f"\n=== {name}")
    say("  type     defects  clean  defect share")
    for k in sorted(share, key=lambda k: -share[k]):
        say(f"  {k:<8} {sum(1 for i in P if t[i] == k):6d} {sum(1 for i in N if t[i] == k):6d}   {share[k]:.2f}")
    say(f"  AUC of the file type alone (ranked by defect share): {H.auc({i: share[t[i]] for i in ids}, P, N):.3f}")
    margin, _ = H.panel3_pred(D)
    say("  seat           all    within source   within header")
    for s in H.SEATS + ["PANEL3"]:
        sc = {i: -D["R"][s][i] for i in ids} if s != "PANEL3" else {i: -margin[i] for i in ids}
        row = [f"{H.auc(sc, P, N):.3f}"]
        for k in ("source", "header"):
            Pk = [i for i in P if t[i] == k]; Nk = [i for i in N if t[i] == k]
            row.append(f"{H.auc(sc, Pk, Nk):.3f} ({len(Pk)}/{len(Nk)})" if len(Pk) >= 20 and len(Nk) >= 20 else "  n/a")
        say(f"  {s:<13} " + "   ".join(row))
    for k in ("source", "header", "test"):
        Pk = [i for i in P if t[i] == k]; Nk = [i for i in N if t[i] == k]
        if len(Pk) >= 20 and len(Nk) >= 20:
            ba = (sum(margin[i] < 0 for i in Pk) / len(Pk) + sum(margin[i] >= 0 for i in Nk) / len(Nk)) / 2
            say(f"  PANEL3 balanced accuracy within {k}: {100 * ba:.1f}%")

(HERE / "strata.log").write_text("\n".join(out) + "\n", encoding="utf-8")
