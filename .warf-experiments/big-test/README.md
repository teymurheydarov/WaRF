# Large fresh test: MULTI against PANEL3 on three new projects

Written 2026-11-19 before any project for this test was chosen, cloned, mined or judged. It is not changed after
the first judge call, except where marked; later changes are added below with their date and reason and never
enter the primary result. Teymur, 2026-11-19, after being shown the cost (about 100 judge batches per project, about
two weeks, about $6.60 of Jev credit, power 68-93% for a true +1 point): "Yes, three projects". His rules hold:
Jev is the only model; no tools of any kind; every reviewer of a comparison gets the same input.

## Why this test

`../jev-forms/README.md` H: MULTI (PANEL3 plus Jev's readings of the old code and of the reversed diff, combined by
learned weights) gained +0.3 / +1.9 / +1.0 points over PANEL3 on RocksDB / DuckDB / PPSSPP, 92 against 57
changes summed (p 0.005). Those sets are development (seen), and the two views were chosen on them. A true gain of
about one point needs about 2,000 changes per project on two to three projects (`../jev-forms/power2.log`).

## Projects

Three C++ projects not used before in WaRF's record (G+Smo, MFEM, KeePassXC, RocksDB, DuckDB, PPSSPP, Apache
Arrow). Chosen by this procedure, fixed now, before any mining for the sets:
1. Shortlist, in this order: Godot (godotengine/godot), OpenRCT2 (OpenRCT2/OpenRCT2), MuseScore
   (musescore/MuseScore), KiCad (KiCad/kicad-source-mirror), FreeCAD (FreeCAD/FreeCAD), Cataclysm-DDA
   (CleverRaven/Cataclysm-DDA), OpenCV (opencv/opencv), Blender (blender/blender).
2. A project is skipped if its default branch's clone would leave less than 15 GB free on the disk.
3. For each remaining project, in order: a clone of its default branch; the number of fix commits by the sets' rule
   before the cutoff; the number of non-merge commits touching C++ files before the cutoff; and a yield probe: the
   mining below on the first 200 fixes of the seeded order, giving candidates per fix. The probe's candidates are
   not judged and do not enter the set except as the first candidates of the same seeded list.
4. A project qualifies if (fix commits) x (candidates per fix) >= 3,500 and it has at least 30,000 non-merge commits
   touching C++ files before the cutoff. The first three qualifying projects in shortlist order are taken. The
   choice and the probe numbers are recorded below before the sets' mining starts.

## The sets (per project, in its own folder `../big-<name>/`)

The procedure of `../pp-set/` (from `../ddb-set/`, `../rdb-set/`), with these settings fixed now:
- **Defective candidates:** `../rdb-set/build_rdb.py`'s rules unchanged (fix = non-merge commit on the default
  branch whose subject matches the BUG expression, not a revert, at most 5 files, not reverted; its deleted
  non-cosmetic C++ lines blamed in its parent; a blamed (commit, file) qualifies if the fix came within 180 days,
  the commit is a non-merge, non-revert commit before the cutoff, and its WaRF input is at most 20,000 characters;
  one file per commit; fixes in a seeded random order, random.Random(20261119)); cutoff **2025-11-19** (one year
  before this test); the project's vendored code excluded (paths named when the project is chosen); up to 4,000
  candidates, each written to a stream file as it is found.
- **Judges:** `../pp-set/judge_prompt.md` with the project's name and repository, two independent Claude agents,
  A in list order, B on A's yes without A's verdict, batches of 40, `../pp-set/judge_agent_brief.md` adapted the
  same way. A B batch draws only on finished A batches (`b_guard.py`). A batch stopped by a usage limit is resumed
  by its own agent after the reset.
- **History and test:** in list order, the first 40 confirmed defects (both judges "yes") are the project's history,
  the next **1,000** the test defects. Judging stops at 1,040 confirmed or when candidates run out.
- **Clean controls, matched on file type and added lines (new):** `../pp-set/build_clean_pp.py`'s survival screen
  (non-merge, non-revert commits before the cutoff, one C++ file each, not a fix and not a candidate's commit,
  every added non-blank line still blamed on the commit at the default branch, input at most 20,000 characters,
  vendored paths excluded), drawn in a seeded random order into cells (file type, added-line bin): type source /
  header / test as `../jev-headroom/headroom.py`'s `ftype`, bins as `../rdb-set/build_clean_matched.py`, until each
  cell holds twice its test defects or the pool is exhausted. Each test defect, in date order, takes the free
  control of its own cell with the nearest commit date; if the cell is empty, of the same file type's nearest
  non-empty bin (the smaller bin on a tie); if that type has none left, of the nearest non-empty bin of any type.
  The counts per fallback are reported.
- **Project context, defect profile, checks:** written by fresh agents exactly as for PPSSPP
  (`../pp-set/context_agent_brief.md`, `profile_prompt.md`, `checks_prompt.md` with the project's name); none sees
  a test item.

## The arms (frozen now)

- **PANEL3:** BOUNDARY (`../pooled-dev/history/profiles/uniform.json`, jev-1.13), LOCATE (jev-1.14,
  `question="locate"`, `../pp-set/panel.py`'s two questions with the project's name), CHECKLIST (jev-1.14,
  `question="check"`, the project's seven checks), every seat shown the project's context; WaRF's `run_review`,
  `logodds`, every seat asked, input label "Patch under review (unified diff)".
- **MULTI:** PANEL3 plus two BOUNDARY readings derived from the change alone: the old code of its hunks
  (`../jev-regions/regions.py`, input label "Code under review", none for a new file) and the reversed diff
  (`../jev-forms/variants.py` `reverse`, the stored input label), each project's context. Combined by logistic
  regression on [PANEL3's pooled evidence, r_old, r_rev] fitted on the nine training folds (WaRF's `fit_logistic`,
  prior sd 1; a new file's r_old is the training folds' mean), decided at the change's tau, exactly as
  `../jev-forms/score_multi.py`.
- **Calibration:** within each project, stratified 10-fold cross-validation, seed 300 + repetition.

## Primary analysis

Balanced accuracy of MULTI and PANEL3 on each project's test changes (repetition 0; the mean of 5 next to it).
The exact two-sided McNemar test on the changes exactly one arm gets right, **summed over the three projects**
(repetition 0). **MULTI wins** if it is ahead in the summed count and p < 0.05; **not shown** if it is ahead with
p >= 0.05; **no case** otherwise. Only "MULTI wins" supports a claim that MULTI improves on PANEL3, and the claim
is the pooled one.

## Secondary, fixed now

Each project's own McNemar; 5-repetition means; the comparison within file types and on the pairs whose control
came from the defect's own cell; each view's AUC (BOUNDARY, LOCATE, CHECKLIST, r_old, r_rev); PANEL3+REV (MULTI
without r_old).

## When a project falls short

- Candidates run out before 1,040 confirmed defects: the project's test set keeps every confirmed defect after the
  first 40, if there are at least 500 of them. With fewer than 540 confirmed, the project is replaced, before any
  Jev call on it, by the next qualifying project of the shortlist, chosen, mined and judged as above; the
  replacement is recorded.
- Jev's endpoint out of credit (HTTP 402) or unavailable: the run stops and resumes unchanged later.

## Disk

Each clone is of the default branch only, and is deleted once its project's set is frozen and its judges are done
(the Jev run needs no clone). Before each clone at least 15 GB must stay free.

## Status

- 2026-11-19: preregistration written. No project chosen, cloned, mined or judged for this test.
- 2026-11-19, probes (`mine.py probe`, `probe.log`): Godot 11,561 fixes before the cutoff x 0.185 candidates per
  fix = 2,139 (35,103 C++ commits): does not qualify. OpenRCT2 5,756 x 0.290 = 1,669 (16,558 C++ commits): does
  not qualify. Both clones deleted. A MuseScore subject holds a character that Python's `splitlines()` splits on;
  `mine.py` and `clean.py` now split git's output on newlines only (no other change).

## Amendment (2026-11-19, before any mining for the sets and before any judging): if fewer than three qualify

The bar of 3,500 expected candidates is about twice what the earlier fresh projects had (DuckDB about 2,850,
PPSSPP about 1,900 by the same count), because this test needs 1,040 confirmed defects per project. Written after
the first two probes failed and before any further probe result: if the eight shortlisted projects give fewer than
three qualifying projects, the shortlist continues, under the same rule, with ClickHouse (ClickHouse/ClickHouse),
MAME (mamedev/mame), Krita (KDE/krita) and Wesnoth (wesnoth/wesnoth), in this order. If the twelve still give
fewer than three, the bar drops to 1,700 expected candidates (enough for the shortfall floor of 540 confirmed
defects at the earlier sets' rates, about one in three) with at least 15,000 C++ commits, applied to the whole
list in order, and the projects that reach it are taken in list order until there are three. Nothing else changes.
- 2026-11-19, probe: MuseScore 13,367 fixes x 0.275 = 3,676 expected candidates, but 27,619 C++ commits (30,000
  needed): does not qualify under the main rule (its clone is kept: the amendment's lower bar would take it).
- 2026-11-19, probe: OpenCV (branch 5.x) 5,708 fixes x 0.250 = 1,427 (18,297 C++ commits): does not qualify, not
  even under the amendment's lower bar; clone deleted.
- 2026-11-19, probes: KiCad 8,728 fixes x 0.335 = 2,924 (39,360 C++ commits): does not qualify under the main
  rule (clone kept for the amendment's lower bar). FreeCAD 4,937 x 0.180 = 889 (22,623): does not qualify, clone
  deleted. Blender 48,835 x 0.135 = 6,593 (71,116 C++ commits): **qualifies**.
- 2026-11-19, probe: MAME 10,076 fixes x 0.140 = 1,411 (58,749 C++ commits): does not qualify, not even under the
  lower bar; clone deleted.
- 2026-11-19: ClickHouse skipped by the disk rule: even its blobless clone had grown to 8.8 GB with the disk at the
  15 GB floor (Cataclysm-DDA's 12 GB clone running beside it); the clone was stopped and deleted, no probe.
- 2026-11-19, probe: Cataclysm-DDA 11,900 fixes x 0.320 = 3,808 (52,220 C++ commits): **qualifies**. So far
  Cataclysm-DDA and Blender qualify; the third is sought in the amendment's list (ClickHouse skipped by the disk
  rule, MAME does not qualify; Krita and Wesnoth next). The MuseScore and KiCad clones were deleted for disk space;
  they are cloned again if the lower bar is ever applied.
- 2026-11-19: `mine.py` gained a parallel miner (`defects_parallel`: per-fix work on 8 threads, candidates accepted
  in the seeded fix order by the same rules) because Blender's yield needs about 30,000 fixes; `mine.py check
  cataclysm` (`check_cataclysm.out`): on the first 150 fixes both miners give the same 46 candidates, identical.
- 2026-11-19, probe: Krita 15,298 fixes x 0.265 = 4,054 (50,509 C++ commits): **qualifies**.

## The three projects (fixed 2026-11-19, before any mining for the sets)

In list order the first three qualifying projects are **Cataclysm-DDA** (CleverRaven/Cataclysm-DDA, branch
master, 3,808 expected candidates), **Blender** (blender/blender, branch main, 6,593) and **Krita** (KDE/krita,
branch master, 4,054); Wesnoth is not probed. Vendored code excluded (README "The sets"), read from each tree at
its branch: Cataclysm-DDA `src/third-party/`; Blender `extern/`; Krita every path with a directory component
starting with `3rdparty` (`3rdparty/`, `3rdparty_plugins/`, `3rdparty_vendor/` and nested ones such as
`libs/image/3rdparty/`, `plugins/impex/raw/3rdparty/`; the probe had used `3rdparty/` only). Sets in
`../big-cataclysm/`, `../big-blender/`, `../big-krita/`.
- 2026-11-19: project folders written by `make_project.py` (names, paths, date, targets only); set mining started
  for all three (`mine.py candidates <name>`, the parallel miner, up to 4,000 candidates each, streamed to
  `../big-<name>/candidates_stream.jsonl`).
- 2026-11-19: context agents started for the three projects (each project's `context_agent_brief.md`, build and CI
  files at its branch only). Judging started: judge A on Cataclysm-DDA A_00, Blender A_00, Krita A_00-A_02, one
  agent per batch with the project's `judge_agent_brief.md` (filled by `judging.py brief`). No Jev call.
- 2026-11-19: `mine.py check_blame cataclysm` (`check_blame_cataclysm.out`): `blamed_batched` (one `git blame` per
  file with a -L range per run of lines, rows matched to the asked lines by position, the per-line original as
  fallback on anything unexpected) equals build_rdb's per-line `blamed()` on all 237 (fix, C++ path) pairs of the
  first 300 fixes. A first version read line numbers with a pattern that could match `0) ` inside the code; the
  check caught it (KeyError) before any use.
- 2026-11-19, 17:40: the account's 5-hour usage limit stopped seven judge agents (Cataclysm-DDA A_02, A_03; Blender
  A_03, B_00; Krita A_05, A_06, B_00); each was resumed by message with its own context after the reset, as for
  PPSSPP. Krita A_04 had written its file before the stop (40 valid lines).
- 2026-11-19: Krita's mining finished (4,000 candidates from 13,630 fixes). Blender's miner had stopped at 386
  candidates on build_rdb's `info()`: a commit with an empty subject leaves no tab after `.strip()`. `mine.py` now
  uses `info_robust` (identical when there is a subject, "" when there is none) and, for the sets' mining,
  `blamed_batched`. Blender's 386 candidates were kept as `candidates_prefix.jsonl` and its mining restarted;
  `judge.py` checks on every call that the shorter of prefix and stream is the start of the longer (DuckDB's
  mechanism), so the restart cannot change a judged candidate. Cataclysm-DDA's miner kept running (3,153).
- 2026-11-19: mining finished for all three: Cataclysm-DDA 3,614 candidates (all 12,478 fixes; the fixes ran out
  below 4,000), Blender 4,000 (40,935 fixes; its final list starts with the 386 of `candidates_prefix.jsonl`), Krita
  4,000 (13,630 fixes); each `candidates.jsonl` equals its stream. Histories fixed for Krita (within the first 105
  candidates) and Blender (88); Krita's profile and checks written, Blender's profile written.
- 2026-11-19 (evening): the 5-hour usage limit stopped eight judges again (Cataclysm-DDA A_04, A_06, A_07; Blender A_05,
  A_06; Krita A_09, A_10, B_02). Resumed on 2026-11-20 after the reset, each by message with its own context; only
  Blender A_06 had written lines (10 valid, kept).
- 2026-11-20: the 5-hour usage limit stopped seven agents for the third time (Cataclysm-DDA A_09, B_03 and its checks
  agent; Blender A_08, A_09, A_10; Krita B_04; none had written a file). Resumed on 2026-11-21 after the reset, each by
  message with its own context. Confirmed at the stop: Cataclysm-DDA 116, Blender 116, Krita 155.
- 2026-11-21: the Claude Code process restarted and stopped eight judges; Cataclysm-DDA B_03 had already written its 40
  lines (38 confirmed), the other seven had written nothing and were resumed by message with their own context.
- 2026-11-21, change of judge effort: at Teymur's request ("Switch to extra - a compromise"), to save quota, every judge
  agent started from now on runs at effort xhigh instead of max; batches already running, and stopped agents resumed
  by message, keep the effort they started with. Same model (Opus 5.5), prompt, brief and batch size of 40. First
  batch judged at xhigh: Cataclysm-DDA A_12; Blender and Krita, recorded below when they start. Labels from both
  settings are used alike: every arm is scored on the same labels, so the switch cannot favour one arm. Checked by
  comparing judge A's yes rate and judge B's confirm rate between the max and the xhigh batches (below).
- 2026-11-21: first batches judged at xhigh for the other two projects: Krita B_05 and Blender A_12
  (`xhigh_batches.txt` lists every xhigh batch; `effort_rates.py` compares the rates).
- 2026-11-21, interim effort check (`effort_rates.py`, four xhigh judge-A batches, two xhigh judge-B batches): judge A
  said yes to 91 of 160 at xhigh (56.9%) against 733 of 1,600 at max (45.8%); per project Cataclysm-DDA 53.8% vs
  47.5%, Blender 60.0% vs 48.8% (Krita has no finished xhigh A batch yet). A within-project permutation of the
  batch labels gives one-sided p 0.04 (per-batch yes counts vary from 13 to 26 at max). Judge B confirmed 79 of 80 at
  xhigh against 541 of 560 at max. Suggestive, not settled; checked again as xhigh batches accumulate. It cannot
  favour an arm (all arms share the labels), but it may let more borderline defects into the later part of the sets.
- 2026-11-22, back to max: at Teymur's request ("Back to max"), shown the interim check above, every judge runs at
  effort max again and every label in the sets comes from max judges. What was done:
  - Re-judged at max on the same input: the xhigh batches that had finished, Cataclysm-DDA A_12, A_13 and B_04, Blender
    A_12 and A_13, Krita B_05, and the xhigh batches that had written their file before the usage limit stopped their
    agent, Krita A_16 and Blender B_05 (see below for B_05).
  - Re-run at max instead of resumed: the xhigh agents the usage limit stopped mid-batch (Cataclysm-DDA A_14, A_15 and
    B_05, Blender A_14 and B_06, Krita A_17).
  - Judge B: every xhigh judge-B verdict is set aside and its batch judged again at max. Cataclysm-DDA B_04 and Krita
    B_05 drew only on max judge-A verdicts and are re-judged on the same input. Cataclysm-DDA B_05 (12 of its 40 from
    xhigh A_12) and Blender B_05 (6 from xhigh A_12) and B_06 (all 40 from xhigh A_12 and A_13) are withdrawn and
    written anew by `judge.py next B` from the max judge A's yes calls, once those batches are judged; they keep the
    numbers B_05 and B_06 but may hold other candidates.
  - Nothing deleted: the xhigh verdict files and the withdrawn B inputs are kept under `../big-<name>/xhigh/`
    (`MOVED.txt` lists them); `judge.py`, `select_defects.py` and the status tools read only `judgements/`.
  - The re-judged batches give a same-changes comparison of xhigh and max (`effort_compare.py`), recorded below
    when they are done.
- 2026-11-22: Blender A_12 and A_13 judged again at max gave the same introduced verdict as at xhigh on all 80 changes
  (23 and 25 yes; the reason texts differ in wording, none is a copy), so Blender B_05 and B_06, written anew by
  `judge.py next B 80` from the max verdicts, hold exactly the withdrawn batches' 40 + 40 candidates.
- 2026-11-22, same-changes comparison of xhigh and max, judge A (`effort_compare.py`; every xhigh judge-A batch that
  had written its file, judged again at max on the same 40 changes):

  | batch | same | xhigh yes, max no | xhigh no, max yes | other (unsure) | yes xhigh / max |
  |---|---|---|---|---|---|
  | Cataclysm-DDA A_12 | 38 | 0 | 2 | 0 | 21 / 23 |
  | Cataclysm-DDA A_13 | 35 | 4 | 0 | 1 | 22 / 18 |
  | Blender A_12 | 40 | 0 | 0 | 0 | 23 / 23 |
  | Blender A_13 | 40 | 0 | 0 | 0 | 25 / 25 |
  | Krita A_16 | 39 | 0 | 1 | 0 | 15 / 16 |
  | all | 192 of 200 | 4 | 3 | 1 | 106 / 105 |

  The effort setting did not move judge A's verdicts: 7 yes/no flips, 4 one way and 3 the other, and the same yes
  count (106 against 105). The higher xhigh yes rate of the interim check (56.9% against 45.8%) came from the changes
  those batches happened to hold: max judges give the same rate on them. The candidate order is seeded, so later
  batches are exchangeable with earlier ones, and the interim p 0.04 was a chance result. Four of Cataclysm-DDA A_13's five
  flips are judgement calls on the rubric's edge (a typo fix and a help-text rewrap called cosmetic; two defects
  traced by max to older or intermediate commits). The reason texts differ in wording throughout; no verdict is a
  copy. Judge B: recorded below when Blender B_05 and B_06 are judged again. Cataclysm-DDA B_05, written anew from the
  max verdicts, holds 38 of the withdrawn batch's 40 candidates (two swapped, from the changed A_12 and A_13 calls).
- 2026-11-22: the weekly usage limit stopped eight max judges. Cataclysm-DDA B_05 (38 of 40 confirmed), Blender A_14
  (17 yes) and Blender B_05 (39 of 40) had written their 40 lines; Cataclysm-DDA A_16, B_06 (8 lines, kept), Krita
  A_19, B_06 and B_07 were resumed on 2026-11-23 after the reset, each with its own context.
- 2026-11-23, same-changes comparison, judge B (the xhigh judge-B batches that had written their file, judged again at
  max on the same 40 changes): Cataclysm-DDA B_04 38 same (1 xhigh yes, max no; 1 to unsure; yes 39 / 37), Blender
  B_05 39 same (1 xhigh no, max yes; 38 / 39), Krita B_05 40 same (40 / 40); all 117 of 120 the same, yes 117 against
  116. Over judge A and B together 309 of 320 verdicts are the same, the yes/no flips split 5 against 4, and the yes
  counts are 223 against 221: on the same changes the effort setting made no visible difference. The re-judging is
  complete (Cataclysm-DDA A_12-A_15 and B_04-B_05, Blender A_12-A_14 and B_05-B_06, Krita A_16-A_17 and B_05 all at
  max), so every label in the sets now comes from max judges. Judges stay at max until Teymur says otherwise.
- 2026-11-23: Teymur, shown the same-changes comparison: "Stay at max". The rest of the test runs at effort max.
- 2026-11-23: PAUSED at Teymur's request ("PAUSE FOR NOW"). Krita A_22 had just finished (16 of 40 yes, checked). Seven max
  judges were stopped before writing any line, so their batches are written but unanswered: Cataclysm-DDA A_19, B_07,
  B_08; Blender A_18, A_19; Krita A_23, B_08. To resume: message each stopped agent (ids in the session's agent list) or
  start a new max judge on the same input file; nothing else is pending. Confirmed at the pause: Blender 311, Krita
  310, Cataclysm-DDA 267 (of 1,040 each); all labels from max judges.
- 2026-11-23: resumed at Teymur's request ("Proceed"): the seven paused judges were messaged with their own context,
  and Krita A_24 started; all at max.
- 2026-11-23/24: the 5-hour usage limit stopped seven max judges (Blender A_22, A_23, B_09; Cataclysm-DDA A_23, A_24;
  Krita A_27, and A_28 with 23 lines kept); resumed on 2026-11-24 at Teymur's "Proceed", each with its own context.
  Cataclysm-DDA A_22 had finished (17 of 40 yes). Confirmed then: Krita 421, Cataclysm-DDA 383, Blender 351.
- 2026-11-24: usage limit reached; the eight running max judges were stopped to save the grace allowance: Cataclysm-DDA
  A_27, A_28, B_12; Blender A_26, B_11; Krita A_31, A_32, B_12 (written, not answered; resume each agent by message or
  start a max judge on its input). Confirmed then: Cataclysm-DDA 457, Krita 456, Blender 429 (of 1,040 each).
- 2026-11-27: resumed at Teymur's "Proceed": Cataclysm-DDA A_27 had written its 40 lines before the stop (21 yes);
  the other seven stopped judges were messaged with their own context, and Blender A_27 started; all at max.
- 2026-11-27: judge B of B_12 (40 of 40 confirmed) ran one GCC syntax check on a snippet piped through stdin, to confirm a
  warning that breaks the -Werror release build (e07de42); judge A of Krita A_17 did the same once. The judge prompt
  names only read-only git; these checks add no repository information and change no file, so the verdicts are kept.
  (The no-tools rule binds the reviewers being compared, not the labelling judges.)
- 2026-11-27: the 5-hour usage limit stopped eight max judges; Cataclysm-DDA A_30 had written its 40 lines (22 yes), the
  other seven (Cataclysm-DDA A_31, A_32; Blender A_29, B_13; Krita A_35, A_36, B_14) had written nothing and were
  resumed after the reset with their own context; Cataclysm-DDA B_14 started. Confirmed then: Cataclysm-DDA 537,
  Krita 534, Blender 507.
- 2026-11-28: the 5-hour usage limit stopped eight max judges before any had written a line (Cataclysm-DDA A_35, A_36,
  B_16; Blender A_32, B_14; Krita A_39, A_40, B_16); resumed on 2026-12-01 at Teymur's "Proceed", each with its own
  context. Confirmed then: Cataclysm-DDA 616, Krita 608, Blender 546 (1,770 of 3,120).
- 2026-12-01/02: the 5-hour usage limit stopped ten max judges before any had written a line (Cataclysm-DDA A_38,
  A_39, B_18; Blender A_34, A_35, A_36, B_16; Krita A_43, A_44, B_18); resumed on 2026-12-02 at Teymur's "Proceed",
  each with its own context. Confirmed then: Cataclysm-DDA 692, Krita 687, Blender 624 (2,003 of 3,120).
- 2026-12-02: the 5-hour usage limit (reset 17:30) stopped ten max judges before any had written a line (Cataclysm-DDA
  A_40, A_41, B_19; Blender A_37, A_38, B_17; Krita A_45, A_46, A_47, B_19); resumed the same evening at Teymur's
  "Proceed", each with its own context. Confirmed then: Cataclysm-DDA 730, Krita 727, Blender 663 (2,120 of 3,120).
- 2026-12-02: usage limit reached; the eleven running max judges were stopped to save the grace allowance:
  Cataclysm-DDA A_42, A_44, B_20; Blender A_40, A_41, A_42, B_19; Krita A_48, A_49, A_50, B_20 (written, not
  answered; resume each agent by message or start a max judge on its input). Cataclysm-DDA A_43 had finished (21 yes)
  but waits for A_42 before its yes calls can go to judge B. Confirmed then: Cataclysm-DDA 769, Krita 765, Blender 739
  (2,273 of 3,120).
- 2026-12-02 22:57: resumed at Teymur's "proceed" in a new 5-hour window: the eleven stopped judges (none had written
  a line) were messaged with their own context, all at max.
- 2026-12-03: the 5-hour usage limit (reset 03:30) stopped ten max judges before any had written a line (Cataclysm-DDA
  A_47, A_48, B_22; Blender A_45, A_46, B_20, B_21; Krita A_53, A_54, B_22); Krita A_52 had finished (18 yes).
  Resumed at 11:39 at Teymur's "Proceed", each with its own context. Confirmed then: Cataclysm-DDA 843, Krita 842,
  Blender 779 (2,464 of 3,120). The last window (22:57 to 03:30) finished 19 batches.
- 2026-12-03: weekly quota: about 43 batches remained (two 5-hour windows at the last window's pace, roughly 28 to 30
  points of the weekly quota) against 24 points left until Sunday 21:00. Teymur, asked whether to add a stop rule:
  "No, run to the limit". Labelling goes on at max until a limit stops it, as before.
- 2026-12-03: the 5-hour usage limit (reset 12:30) stopped ten max judges before any had written a line (Cataclysm-DDA
  A_49, A_50, B_23, B_24; Blender A_49, A_50, B_22, B_23; Krita A_56, B_23); Krita A_55 had finished (20 yes).
  Resumed at 17:49 at Teymur's "proceed", each with its own context, and Krita B_24 started; the weekly quota stood
  at 92 % (resets Sunday 21:00). Confirmed then: Krita 882, Cataclysm-DDA 879, Blender 854 (2,615 of 3,120).
- 2026-12-03: the weekly usage limit stopped eleven max judges (Cataclysm-DDA A_51, A_52, B_25; Blender A_51, A_52,
  A_53, B_24; Krita A_57 with 16 lines kept, A_58, A_59, B_24); the others had written nothing. At 18:13 the plan
  readout showed the weekly and 5-hour windows at 0 % and requests went through again, so all eleven were resumed at
  Teymur's "proceed", each with its own context. Confirmed then: Cataclysm-DDA 958, Blender 930, Krita 920
  (2,808 of 3,120).
- 2026-12-03, deviation (batch size): near the end of judging, a B batch may hold fewer than 40 candidates (Cataclysm-
  DDA B_26 holds 36, B_27 12), so that the last confirmations need no extra A batch. B judges each candidate on its
  own and the test set is the first 1,040 confirmed in list order, so the set does not depend on the batch size;
  confirmations past 1,040 are not used.
- 2026-12-03: Blender reached 1,048 confirmed with B_26 (38 of 40). `select_defects.py` stops if any A "yes" lacks a
  B verdict, so B also judges the A "yes" left after the last full B batch (Blender B_27, 11; Cataclysm-DDA B_28, 9);
  their confirmations fall past the 1,040 and are not used. The script is unchanged.
- 2026-12-03: judging finished for all three projects, every A "yes" with a B verdict: Krita 1,046, Cataclysm-DDA
  1,054, Blender 1,059 confirmed; each gives history 40 and test 1,000 (`select_defects.py`), and each
  `history_defects.md` came out byte-identical to the file its profile agent read. `clean.py` runs for each project.
- 2026-12-03: Krita's set frozen (`big-krita/FROZEN.sha256`): 1,000 defects and 1,000 matched clean controls, own
  cell 722, same type other bin 278; added-line AUC 0.563; date gap median 2,225 days. `run_jev.py krita` started
  (log `big-krita/run_jev.log`); it stops at the first HTTP 402.
- 2026-12-03: `score.py --dry-run` (RocksDB, DuckDB, PPSSPP stored answers) reproduces ../jev-forms/score_multi.log (e.g. DuckDB MULTI vs PANEL3 30 vs 13, PPSSPP 36 vs 26, PANEL3 70.8%, MULTI 72.0%) before any big-test answer is scored.
- 2026-12-04: Blender's set frozen (`big-blender/FROZEN.sha256`): `clean.py` exhausted the pool (19,343 screens in
  18.5 hours wall clock, 12.5 of them with the PC asleep) and kept 1,255 of the 2,000 targets; 1,000 defects and 1,000 matched clean controls, own cell 544,
  same type other bin 456; added-line AUC 0.633 (median 21 vs 12); date gap median 658 days.
- 2026-12-04: Blender clone deleted; `run_jev.py blender` done (5,883 jobs, 0 errors, about $1.62).
- 2026-12-04: Cataclysm-DDA's set frozen (`big-cataclysm/FROZEN.sha256`): `clean.py` exhausted the pool (22,093
  screens; 21.5 hours wall clock, 12.5 of them with the PC asleep) and kept 1,412 of the 2,000 targets; 1,000
  defects and 1,000 matched clean controls, own cell 707, same type other bin 293; added-line AUC 0.573 (median 14
  vs 12); date gap median 1,774 days. All three sets are frozen.
- 2026-12-04: `run_jev.py cataclysm` done (5,973 jobs, 0 errors, about $1.41); Cataclysm-DDA clone deleted. Jev ran
  on all three frozen sets (17,685 jobs, 0 errors, about $4.59 in all); `sha256sum -c` passes on all three
  `FROZEN.sha256` before scoring. `score.py cataclysm blender krita` run.

## Result (2026-12-04)

**Primary (repetition 0, summed over Cataclysm-DDA, Blender, Krita): MULTI right only on 216 changes, PANEL3 only
on 184; exact two-sided McNemar p = 0.121: not shown.** MULTI is ahead, but not at p < 0.05, so by the rule above
there is no claim that MULTI improves on PANEL3. The net gain is +32 of 6,000 changes, about +0.5 points of
balanced accuracy, half of the +1 point the test was sized for (power 68-93% for a true +1 point). From
`score.py cataclysm blender krita` (`score.log`, `score.json`), after `sha256sum -c` passed on all three
`FROZEN.sha256`.

| | PANEL3 | MULTI | PANEL3+REV | MULTI vs PANEL3 (rep 0) |
|---|---|---|---|---|
| Cataclysm-DDA | 72.0% (5 reps 72.0%) | 73.2% (73.0%) | 73.0% (73.0%) | 96 vs 73, p = 0.090 |
| Blender | 74.3% (74.2%) | 74.8% (75.0%) | 74.8% (74.7%) | 94 vs 84, p = 0.500 |
| Krita | 69.9% (69.9%) | 69.8% (69.9%) | 69.8% (70.0%) | 26 vs 27, p = 1.000 |
| summed | | | 179 vs 150, p = 0.123 | **216 vs 184, p = 0.121** |

Secondary, as fixed above (none of them is a claim):
- Pairs whose control came from the defect's own cell (MULTI vs PANEL3): Cataclysm-DDA 707 pairs, PANEL3 70.6%, MULTI 72.8%,
  78 vs 46, p = 0.005; Blender 544 pairs, PANEL3 71.0%, MULTI 72.3%, 53 vs 39, p = 0.175; Krita 722 pairs, PANEL3 68.6%, MULTI 68.7%,
  18 vs 17, p = 1.000.
- Within file types (MULTI vs PANEL3): Cataclysm-DDA source 91 vs 66, header 4 vs 5; Blender source 71 vs 73,
  header 23 vs 11; Krita source 26 vs 26, header 0 vs 1.
- View AUCs (Cataclysm-DDA / Blender / Krita): BOUNDARY 0.801 / 0.803 / 0.763; LOCATE 0.781 / 0.811 / 0.752;
  CHECKLIST 0.795 / 0.793 / 0.755; r_rev 0.721 / 0.742 / 0.659; r_old 0.676 / 0.588 / 0.622.
- PANEL3+REV (MULTI without r_old) summed 179 vs 150, p = 0.123: not better than MULTI.

Exploratory, not preregistered (a reason for a new preregistered test at most, never a claim): summed over the
three projects, the own-cell pairs give 149 vs 102 (exact p = 0.004) and the pairs with a control from another
bin 67 vs 82 (p = 0.25), so MULTI's lead sits on the size-matched pairs.

Exploratory, not preregistered, run by the WaRF session from the stored answers (repetition 0): MULTI's lead does
not depend on the date gap between a defect and its control (gap of 1,095 days or more counted as over 3 years;
the pair counts reproduce from `items.jsonl`).

| Date gap | Pairs | MULTI only vs PANEL3 only |
|---|---|---|
| under 1 year | 718 | 57 vs 49, p = 0.50 |
| 1-3 years | 452 | 38 vs 37, p = 1.0 |
| over 3 years | 1,830 | 121 vs 98, p = 0.14 |

The sums give the primary result, 216 vs 184.

### Conclusion (2026-12-04)

Teymur closed the MULTI line; PANEL3 stays WaRF's configuration. His words: "Yes, close it". The reasons:
- The preregistered verdict is "not shown": 216 vs 184, p = 0.121.
- The net gain is about +0.5 points; its 95% range is roughly -0.1 to +1.2 points (32 +/- 39 on 6,000 changes).
- MULTI costs more Jev: PANEL3 asks three seats per change, MULTI adds the OLD and REV readings, so about 1.65
  times the calls and 1.3 times the input tokens (Blender: 9,883 calls against 6,000; 38.6M tokens against 28.8M).
- The same-size subgroup was chosen after seeing the data, and the pairs with a smaller control go the other way.
  A confirming test would need fresh projects and another long labelling run, which is not worth it.
- This matches the 2026-11-18 headroom finding: the Jev-only levers are worth about a point at most.

### Exploratory: PANEL3 against its single seats (2026-12-04, after the conclusion)

Not preregistered; recorded for now, no decision taken on it. From the stored answers, each seat alone is scored
like PANEL3 (Platt fit on the nine training folds, decided at the change's tau) on the same 6,000 changes. Every
seat is asked on its own, so a seat alone gives the answers it gives inside the panel.

| | Cataclysm-DDA | Blender | Krita | PANEL3 vs the seat alone, summed (rep 0) |
|---|---|---|---|---|
| PANEL3 | 72.0% | 74.3% | 69.9% | |
| BOUNDARY alone (jev-1.13) | 72.7% | 72.9% | 69.6% | 245 vs 226, p = 0.41 (+0.3 points) |
| LOCATE alone (jev-1.14) | 70.3% | 73.2% | 68.9% | 369 vs 294, p = 0.004 (+1.3 points) |
| CHECKLIST alone (jev-1.14) | 71.8% | 71.2% | 68.7% | 335 vs 246, p = 0.0003 (+1.5 points) |

PANEL3 beats its two jev-1.14 seats but not BOUNDARY alone: +0.3 points, 95% range about -0.4 to +1.0 (per
project 65 vs 79, 99 vs 71, 81 vs 76). All five repetitions agree: 243 to 247 vs 220 to 226, p 0.23 to 0.41.
BOUNDARY alone makes a third of PANEL3's Jev calls. The earlier preregistered comparison that PANEL3 won
(`../pp-set/`, DuckDB and PPSSPP pooled 77 vs 51, p 0.027) was against LO-ctx, WaRF's five persona seats, not
against a single seat.
