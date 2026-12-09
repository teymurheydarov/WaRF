"""Power of the preregistered comparison (exact two-sided McNemar, alpha 0.05) on 400 + 400 changes, and on two
such projects pooled, for a true balanced-accuracy gain and a number of discordant changes. With balanced classes a
change decided differently moves balanced accuracy by 1/800, so gain = (n10 - n01) / 800 on one project.

    python power.py      # writes power.log"""
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
out = []


def say(s=""):
    out.append(s); print(s, flush=True)


def p_exact(a, b):
    n = a + b
    return min(1.0, 2 * sum(math.comb(n, k) for k in range(min(a, b) + 1)) / 2 ** n) if n else 1.0


def power(n_items, n_disc, gain):
    """P(the test says 'wins'): discordant count fixed, each discordant change goes to the new arm with prob q."""
    q = 0.5 + n_items / 2 * gain / n_disc        # E[n10 - n01] = n_disc (2q - 1) = n_items * gain
    q = min(1.0, max(0.0, q))
    return sum(math.comb(n_disc, k) * q ** k * (1 - q) ** (n_disc - k)
               for k in range(n_disc + 1) if k > n_disc - k and p_exact(k, n_disc - k) < 0.05)


say("gain = true balanced-accuracy gain; n_disc = changes decided differently by the two arms")
for n_items, label in ((800, "one project (400 + 400)"), (1600, "two projects pooled")):
    say(f"\n{label}")
    discs = (60, 80, 120) if n_items == 800 else (120, 160, 240)
    say("  gain    " + "  ".join(f"n_disc {d:3d}" for d in discs))
    for g in (0.010, 0.015, 0.020, 0.025, 0.030, 0.040):
        say(f"  {100 * g:3.1f} pt  " + "  ".join(f"   {100 * power(n_items, d, g):5.1f}%" for d in discs))
(HERE / "power.log").write_text("\n".join(out) + "\n", encoding="utf-8")
