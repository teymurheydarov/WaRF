"""NOT IN THE PLAN (README.md, "Not in the plan: Haiku alone"): exploratory and descriptive.

Haiku alone (its plain vote) on the dev sets, against the plan's arms: BA pooled and per project, and exact McNemar
of PANEL3, PANEL3+H and B+H against H alone. WaRF's own criterion asks whether a panel beats its best single
reviewer; the frozen plan does not test it, so every p value here is exploratory. Uses score_confirm.py's functions,
answers and folds; no call.

    python explore_h_alone.py    # -> explore_h_alone.log here"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import score_confirm as S  # noqa: E402

lines = []


def say(s=""):
    lines.append(s); print(s, flush=True)


base = S.jev_base()
Hv = S.load_answers(HERE / "haiku_answers_dev.jsonl", base)
ms = S.margins(base, S.h_evidence(base, Hv))
for m, r in zip(ms, base):                      # H alone: REJECT iff its vote is REJECT (margin < 0)
    m["H"] = -1.0 if Hv[(r["project"], r["id"])] else 1.0

say("NOT IN THE PLAN (exploratory): Haiku alone against the plan's arms")
say("BA (balanced accuracy, out-of-fold, decided at tau; H = the plain Haiku vote)")
say("  arm         pooled   " + " / ".join(S.PROJ.values()))
for a in ("B", "PANEL3", "H", "PANEL3+H", "B+H", "cascade"):
    pooled = S.tally([(m[a] < 0, r["defective"]) for r, m in zip(base, ms)])["ba"]
    per = [S.tally([(m[a] < 0, r["defective"]) for r, m in zip(base, ms) if r["project"] == p])["ba"] for p in S.PROJ]
    say(f"  {a:10s}  {100 * pooled:5.1f}%   " + " / ".join(f"{100 * v:.1f}" for v in per))

say("\nexact McNemar against H alone (exploratory; the plan has no such test)")
for a in ("PANEL3+H", "B+H", "PANEL3"):
    x, y, p, d, lo, hi = S.test(base, ms, a, "H")
    say(f"  {a:9s} vs H : right alone {x} vs {y}, p {p:.3g}, {100 * d:+.1f} pt [{100 * lo:+.1f}, {100 * hi:+.1f}]")
    for q, name in S.PROJ.items():
        x, y, p, d, _, _ = S.test(base, ms, a, "H", sel=lambda r, q=q: r["project"] == q)
        say(f"      {name:8s} right alone {x} vs {y}, p {p:.3g}, {100 * d:+.1f} pt")

(HERE / "explore_h_alone.log").write_text("\n".join(lines) + "\n", encoding="utf-8")
