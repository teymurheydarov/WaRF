# Is WaRF better on Jev 1.16?

Written 2026-12-25, before any call. Teymur, asked whether to plan this test and run its probe with 60 control reviews:
"Yes, run the probe". The full run needs a second yes.

## In short

- **Question:** does WaRF's panel get better, stay equal or get worse when its three seats answer on Jev 1.16 instead of 1.13
  and 1.14?
- **Why:** 1.16 (build 20261216) was released on 2026-12-16 at half the token price, \$0.021 instead of \$0.042 per
  million. The price list shows this as a 50% discount without an end date. Nothing is published about its quality.
- **Set:** the 8,400 changes of the natural mix, all six projects, with the stored answers of the old versions.
- **Probe now:** 600 reviews on 1.16 and 60 on the old versions, about \$0.19. It shows whether the new version works in WaRF,
  what it costs, and whether the old versions still answer as before. **It does not look at accuracy.**
- **Full run later:** the other 7,800 reviews, about \$2.03 at today's price.

## Only the version changes

| | Old arm (stored) | New arm |
|---|---|---|
| BOUNDARY | `jev-1.13` | `jev-1.16` |
| LOCATE, CHECKLIST | `jev-1.14` | `jev-1.16` |
| Changes, input text, project context, questions, windows of LOCATE | the same | the same |
| WaRF's code | commit `cf56059` | commit `cf56059`, a frozen copy in `frozen/` |
| Calibration | ten folds per project, Platt per seat | the same folds, fitted on the new answers |

- **The frozen copy** is needed because the fix for the version names (`dde8686`) was committed on 2026-12-25 at 15:52. The
  stored answers come from the code before it.
- **What this cannot separate:** which seat causes a difference. BOUNDARY skips two versions, the others one.
- **A handicap for the new version:** the questions of LOCATE and CHECKLIST were chosen while looking at answers of 1.14.
- **A possible advantage:** a newer model may have seen more of these projects' later fixes in its training. Neither version
  states a knowledge cutoff.

## Probe

- **Changes:** 50 defects and 50 clean changes per project, `random.Random(20261225)`. They belong to the 8,400, so the full run
  does not ask them again if nothing changes.
- **Control for drift:** the first 5 defects and 5 clean changes of each project's draw also go to the old versions again. New
  and old reviews run in one shuffled queue.
- **Offline first:** the requests are captured without sending them. For the 60 changes, the new and the old request must be
  equal except for the name of the model.

| Gate | Passes if |
|---|---|
| P1 | at least 594 of 600 and 59 of 60 reviews are complete after one retry |
| P2 | all new answers come from one build of 1.16; the old ones from the builds of the stored answers |
| P3 | the old reviews use exactly the stored number of input tokens; the full run is projected at \$2.60 or less |
| P4 | no drift: for each seat of the old versions, new against stored answers, correlation of the log-odds at least 0.95, mean absolute difference of $p$ at most 0.05, and a sign test with Holm-corrected $p \ge 0.05$ |
| P5 | the answers of 1.16 are usable: for each seat at least 10 different values of $p$, and a correlation with the old version of at least 0.5 |

The limits of P4 come from two earlier repetitions (50 changes on 2026-12-20, and 1,000 defects 16 days apart). There the
correlations were 0.985 to 0.993 and the mean absolute differences 0.018 to 0.032.

**Printed without labels:** how similar the two versions answer, and on how many changes the panels would disagree if both
rejected the same share. From that comes the power of the full run. The program does not read which changes are defects.

**Stops:** the first HTTP 402, or more than \$0.35 spent.

## Full run (only after a second yes)

- **Primary:** PANEL3 on 1.16 against PANEL3 today, all 8,400 changes, exact two-sided McNemar test, $p < 0.05$.
- **Secondary, Holm-corrected:** the recalibrated panel (MOS) on 1.16 against MOS today; and PANEL3 on 1.16 against its own
  BOUNDARY seat alone, calibrated (does the panel still beat one Jev?).
- **Descriptive:** each project, the size classes, the panel without labels, and Haiku's stored result.
- **Gates before any result:** the stored counts of the old arms come out again, one build per seat, and permuted labels give
  50%.

| Primary result | Then |
|---|---|
| 1.16 better | recommend the switch |
| no difference shown, and the 95% interval of the gain lies above $-1.0$ point | recommend the switch for its price, as long as the discount holds |
| no difference shown, and the interval reaches below $-1.0$ point | stay |
| 1.16 worse | stay, and name the versions in every panel |

The scorer is written and frozen before the first review of the full run. A switch means that every project has to be calibrated
again on answers of 1.16; labels do not have to be collected again.

## Log

- 2026-12-25 15:57: offline check passed (60 of 60 requests equal except for the model); drift gate passes 288 of 300 real repetitions and 0 of 300 with one seat shifted by 0.03. Files frozen, probe started.
- 2026-12-25 16:00: probe finished and checked (`probe.log`, `gates.log`). **All five gates pass.**

  | Gate | Result |
  |---|---|
  | P1 | 600 of 600 and 60 of 60 reviews complete, no error |
  | P2 | one build of 1.16 (20261216); the old versions answer with the stored builds |
  | P3 | 180 of 180 old answers use the stored number of tokens; all 8,400 changes are projected at \$2.39 |
  | P4 | no drift: correlations 0.993 to 0.996, mean differences 0.018 to 0.025, Holm $p = 1$ |
  | P5 | 97 different values per seat; correlation with the old versions 0.85 to 0.86 |

  - **Cost:** \$0.2122 instead of the estimated \$0.19. The estimate used 12,352 input tokens per change, an average that left out
    Blender's 1,000 defects, the longest inputs (17,876 tokens). The true average is 13,010, and the drawn changes have
    13,618. 1.16 was billed at \$0.021 per million.
  - **Left to run:** 7,800 reviews, \$2.12 by their stored token counts, instead of \$2.03 as estimated above (P3's projection
    from the probe's own averages is a little higher). Without the discount \$4.25.
  - **1.16 is a different reader:** a repetition of the same version correlates at 0.99, 1.16 with the old versions at 0.85. If
    both panels reject half of the changes, they disagree on 13.7% of them.
  - **Power of the full run** at that share: 69% for a true difference of 1 point, 96% for 1.5 points. The 95% interval will be
    about $\pm 0.8$ points wide.
  - No accuracy was computed, and `gates.py` reads no label. The comparisons above stay as planned.
- 2026-12-25 22:19: Teymur: "Yes, run it". Before the first new review:
  - **Programs frozen** (`FROZEN_full.sha256`): `run_full.py` (7,800 reviews, stops above \$2.35), `rows116.py`, `score116.py`.
  - **Rows:** `rows116.py` reproduces all 8,400 stored rows of the old versions exactly.
  - **Rehearsal of the scorer:** the old answers against themselves give 0 : 0; every seat moved by 0.35 in log-odds towards the
    truth gives $+6.4$ points and "better", away from it $-8.4$ points and "worse". All gates pass there.
  - **Fixed here:** the interval of the gain is $1.96\sqrt{u+v-(u-v)^2/n}/n$ with the discordant counts $u, v$ and
    $n = 8400$; the permuted labels may miss 50% by 1.6 points (three standard errors).
  - Balance \$7.53; listed price still \$0.021 per million.
- 2026-12-25 22:42: all 7,800 reviews done without an error, \$2.1233 (with the probe \$2.34). Scored once with the frozen programs.
- 2026-12-26 05:47: Teymur: "Yes, change it". The documented panel (ADR 0003 and the learned-aggregation spec) names `jev-1.16` in all
  three seats; its RocksDB example is `panel116_rdb.json` of this folder. Each project needs a new calibration on 1.16.

## Result

**No difference shown, and a loss of more than one point is excluded. By the rule above: switch to Jev 1.16 for its price, as long as
the discount holds.**

| Rule | Old versions | Jev 1.16 | Gain (points) | Right alone, exact $p$ |
|---|---|---|---|---|
| **PANEL3 (primary)** | 75.88% | 76.65% | $+0.77$ $[-0.04, +1.59]$ | 643 : 578, $p = 0.067$ |
| MOS (secondary) | 78.08% | 78.99% | $+0.90$ $[+0.28, +1.53]$ | 395 : 319, Holm $p = 0.005$ |
| One Jev, calibrated | 74.63% | 75.11% | $+0.48$ | 715 : 675, $p = 0.30$ (descriptive) |
| No labels | 74.06% | 76.12% | $+2.06$ | 749 : 576, $p = 2\cdot10^{-6}$ (descriptive) |

- **Panel against one Jev on 1.16 (secondary):** PANEL3 beats the calibrated BOUNDARY seat by 1.55 points (399 : 269, Holm $p = 10^{-6}$).
- **Not better than its best seat (exploratory):** LOCATE alone reaches 76.55% on 1.16; the panel is ahead by 0.11 points
  (360 : 351, $p = 0.76$). On the old versions it was 0.25 points ($p = 0.47$).
- **Gates:** all passed; permuted labels gave 49.0% (PANEL3) and 50.0% (MOS).
- **Second program** (`recompute116.py`, no shared code): the same counts; with 12 other fold splits the gain of PANEL3 is $+0.73$ to
  $+0.86$ points.
- **Per project (PANEL3):** Cataclysm-DDA $+2.65$, PPSSPP $+1.50$, Blender $+0.25$, Krita 0, RocksDB $-0.12$, DuckDB $-0.50$.
- **Report:** Chapter 9 of `reports/2026-12-22_warf-recalibration/warf_recalibration_report.pdf` in the workspace.
