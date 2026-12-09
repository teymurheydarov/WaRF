"""A (README.md): power of larger fresh tests, and the judging they would take. No calls.

    python power2.py      # writes power2.log"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "jev-headroom"))
from power import power  # noqa: E402  (exact McNemar power: power(n_items, n_disc, gain))

out = []


def say(s=""):
    out.append(s); print(s, flush=True)


say("Exact McNemar power (two-sided, alpha 0.05); gain = true balanced-accuracy gain averaged over the projects;")
say("discordant = changes the two arms decide differently, as a share of all changes")
for per_class in (400, 1000):
    for share in (0.05, 0.10):
        say(f"\n{per_class} + {per_class} per project, {int(100 * share)}% discordant")
        say("  projects  " + "  ".join(f"gain {g:3.1f}" for g in (0.5, 1.0, 1.5, 2.0)))
        for k in (1, 2, 3, 4):
            n = 2 * per_class * k
            d = round(share * n)
            say(f"  {k}         " + "  ".join(f"  {100 * power(n, d, g / 100):5.1f}%" for g in (0.5, 1.0, 1.5, 2.0)))

# judging per project at the observed rates (judge A batches of 40 in list order, judge B on A's yes)
say("\nJudging per project for 40 history + N test defects, at the observed rates")
for name, judged_a, yes_a, confirmed, batches_a, batches_b in (("DuckDB", 1320, 478, 446, 33, 18),
                                                                ("PPSSPP", 1160, 475, 454, 29, 14)):
    for n_test in (400, 1000):
        need = 40 + n_test
        cand = need / (confirmed / judged_a)
        a = cand / 40
        b = need / (confirmed / yes_a) / 40
        say(f"  {name} rates, {n_test} test defects: about {cand:.0f} candidates judged, {a:.0f} judge-A and {b:.0f} "
            f"judge-B batches of 40 ({name}'s own run for 400: {batches_a} + {batches_b})")
(HERE / "power2.log").write_text("\n".join(out) + "\n", encoding="utf-8")
