"""Score probe G (README.md "G") against its go rule; a change without code elsewhere keeps V0. Stored answers only.

    python score_g.py      # writes score_g.log"""
import json
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import score_probe as S  # noqa: E402
from warf.calibration import approve_logodds  # noqa: E402
H = S.H

out = []


def say(s=""):
    out.append(s); print(s, flush=True)


ans = {}
for l in (HERE / "probe.jsonl").open(encoding="utf-8"):
    r = json.loads(l)
    if r["view"] == "G":
        ans[r["id"]] = approve_logodds(min(0.99, max(0.01, r["p_reject"])))
calls = {json.loads(l)["id"]: json.loads(l) for l in (HERE / "callers.jsonl").open(encoding="utf-8")}
gains = []
for proj in ("rdb", "ddb", "pp"):
    D = H.PROJ[S.NAME[proj]]
    ids = [i for i, c in calls.items() if c["project"] == proj]
    missing = [i for i in ids if calls[i]["G"] and i not in ans]
    if missing:
        raise SystemExit(f"{proj}: {len(missing)} G answers missing")
    P = [i for i in ids if D["Y"][i] == -1]; N = [i for i in ids if D["Y"][i] == 1]
    v0 = {i: D["R"]["BOUNDARY"][i] for i in ids}
    g = {i: ans[i] if calls[i]["G"] else v0[i] for i in ids}
    have = [i for i in ids if calls[i]["G"]]
    a0, ag = H.auc({i: -v0[i] for i in ids}, P, N), H.auc({i: -g[i] for i in ids}, P, N)
    gains.append(ag - a0)
    say(f"{S.NAME[proj]}: AUC V0 {a0:.3f} -> with code elsewhere {ag:.3f} ({ag - a0:+.3f}); on the {len(have)} changes "
        f"that have it, within-class corr. with V0 {S.wcorr(D, g, v0, have):.3f}")
go = statistics.fmean(gains) >= 0.02
say(f"Go rule (README G): mean AUC gain {statistics.fmean(gains):+.3f} (needs >= +0.02) -> {'GO' if go else 'NO GO'}")
(HERE / "score_g.log").write_text("\n".join(out) + "\n", encoding="utf-8")
