# Label audit: are the errors every seat makes wrong labels?

Written 2026-12-06, 00:07, before any auditor starts. It is not changed after the first auditor starts, except
where marked; later changes are added below with their date and reason and never enter the primary result.

Teymur chose this step on 2026-12-05 in the yes/no test's next-step box: "Label audit". The proposal he chose
(2026-12-04): one paper (arXiv 2612.02380) finds that when strong models all agree against the answer key, the key
itself is often wrong; about half of PANEL3's errors are made by every seat; "Checking around 50 of those per class
would tell us how much of Jev's apparent ceiling is wrong labels. The pool of examples for the second test would
need cleaning anyway."

No Jev call. Nothing is written to the repo's `.warf/`, `warf/` or `tools/`; nothing is committed.

## The labels being audited

The 6,000 frozen changes of the large test (`../big-test/README.md`, "The sets"; `FROZEN.sha256` of each set):
- **defective:** B-SZZ candidates confirmed by two Claude judges (A, then B on A's yes without A's verdict; Opus 5.5
  at effort max), each judging the change and the later fix with the project's `judge_prompt.md` and read-only git
  on a clone of the project.
- **clean:** matched controls from the survival screen (every added non-blank line still blamed on the commit at the
  default branch, not a fix, not a candidate's commit). No one has judged these.

## Groups (from the stored answers)

Repetition 0 of `../big-test/score.py` (its folds and Platt fits). PANEL3 decides by `score.py`'s `predict`; each
seat alone decides by its own Platt fit on the nine training folds at the change's tau, as in the README's
exploratory single-seat table.
- **ERR:** PANEL3 wrong, and BOUNDARY, LOCATE and CHECKLIST each wrong alone.
- **REF:** PANEL3 right, and each seat right alone.

Sizes, counted before this file was written. Nothing else about the groups was looked at.

| | Cataclysm-DDA | Blender | Krita | summed |
|---|---|---|---|---|
| defective: PANEL3 wrong / ERR / REF | 285 / 173 / 609 | 236 / 146 / 634 | 305 / 214 / 572 | 826 / 533 / 1,815 |
| clean: PANEL3 wrong / ERR / REF | 275 / 169 / 587 | 278 / 162 / 549 | 297 / 176 / 563 | 850 / 507 / 1,699 |

Every seat is wrong on 65% of PANEL3's missed defects and 60% of its false alarms; the proposal's "about half" was
read from the earlier sets.

## Sample (`select_audit.py`, `random.Random(20261206)`, draws in the order written here)

1. Per class (defective, then clean): **50 from ERR** by simple random sampling over the three projects pooled
   (pool in project order Cataclysm-DDA, Blender, Krita, each in `items.jsonl` order).
2. Per class: **50 from REF**, with as many per project as the ERR sample holds, drawn at random within each project.
3. **Known-answer items** (controls, outside the primary analysis), per project, 4 per class:
   - for the defective batches, 4 candidates that judge A called `no` (not in the set; B never judged them);
   - for the clean batches, 4 of the project's 40 history defects (confirmed by both judges, used only for the
     defect profile, not among the 6,000), shown as a change without its fix.
4. One batch per project and class: that project's ERR and REF draws and known-answer items, in random order.
   Six batches, about 31 to 44 items each.

## Auditors

- **Two auditors per item, A and B, independent.** Each batch is read by one fresh Claude agent per auditor (Opus 5.5,
  effort max, as the judges): 12 agents. A and B read the same batch file. No auditor sees the other's verdict, the
  seats' answers, the group, the stored label or which items are controls.
- The repositories are cloned again (default branch, full history, 2026-12-06) to the paths the judge prompts name;
  the auditors use read-only git, as the judges did.
- **Batches with a fix (the defective class):** the project's `judge_prompt.md`, copied unchanged to `prompts/`, and the
  judges' input block unchanged (`judge.py`'s `block`: the change, the later fix cut at 8,000 characters, their
  commits). `select_audit.py` checks that every block is byte-identical to the block the judges read.
- **Batches without a fix (the clean class):** `prompts/<name>_change.md`, the judge prompt's defect definition for a
  change shown alone, with the repository's later history allowed as evidence. It adds the fields `evidence`
  (`later_fix`, `code`, `none`) and `fix`.
- Brief: `audit_agent_brief.md`, from the judges' brief. File names carry no group and no class word.

## Verdicts

Per auditor, an item's stored label is:
- defective class: **wrong** if `introduced` is `no`, **right** if `yes`, **unsure** otherwise;
- clean class: **wrong** if `introduced` is `yes`, **right** if `no`, **unsure** otherwise.

Per item: **WRONG** if both auditors call the label wrong, **RIGHT** if both call it right, **DISPUTED** otherwise.

## Primary analysis

WRONG items in ERR (100) against REF (100), both classes pooled; Fisher's exact test, two-sided. Claim rule:
**"WRONG LABELS CONCENTRATE IN THE COMMON ERRORS"** if ERR has more WRONG items and p < 0.05; **"not shown"** if ERR
has more with p >= 0.05; **"no case"** otherwise. The test is pooled because both classes have 50 per group.
Power, simulated: 0.90 for true shares 25% against 8%, 0.64 for 20% against 8%, 0.45 for 20% against 10%.

## The estimate (descriptive, the reason for the audit)

- Per class and group, the share of WRONG items with its Wilson 95% interval.
- Extrapolated to the 6,000 changes, pooled over the projects: PANEL3's balanced accuracy on the stored labels
  (72.1%), and with labels flipped: (a) ERR's WRONG share in all of ERR (the most the labels could hide, if the
  auditors are right); (b) as (a), and REF's WRONG share in all of REF (the auditors taken as the truth in both
  groups); (c) only ERR's excess over REF in all of ERR (if REF's WRONG share is the auditors' own error rate). A
  flipped defective in ERR becomes a correct approval of a clean change, a flipped clean in ERR a correct rejection
  of a defect, and the reverse in REF. The groups not audited (PANEL3 wrong with a seat right, or right with a seat
  wrong) are left as they are.

## Secondary (fixed now)

- Per class: the same Fisher test, the shares and intervals.
- A lenient rule (at least one auditor calls the label wrong), and each auditor alone.
- Agreement of A and B per class: raw agreement and Cohen's kappa over wrong / right / unsure.
- Defective class: the judges' stored visibility (`diff`, `needs_other_file`, `not_visible`, `split`) on all of ERR
  (533) against all of REF (1,815), no audit needed; and the auditors' visibility in the sample.
- Clean class: among the WRONG items, how many with evidence `later_fix` and how many with `code`.
- Per project counts (no test).

## Controls

Before any auditor starts (`select_audit.py`, `select_audit.log`):
1. **Frozen sets:** each set's `FROZEN.sha256` passes.
2. **Reproduction:** PANEL3's balanced accuracy equals `../big-test/score.json` (rep 0); each seat alone equals the
   exploratory table (BOUNDARY 72.7 / 72.9 / 69.6%, LOCATE 70.3 / 73.2 / 68.9%, CHECKLIST 71.8 / 71.2 / 68.7%);
   the group sizes equal the table above.
3. **Same input as the judges:** every block of a batch with a fix is byte-identical to the block of the same
   candidate in the project's `judge_inputs/A_*.md`.
4. **Blinding:** outside the code fences a batch holds only the block headers (`## base:`, the commit line, `file:`,
   `### The change`, `### The later fix`); every item of a batch with a fix has a fix section, none of a batch
   without. The sha256 of every batch and prompt is logged.

After the audit, read before the primary result:
5. **Can the audit detect a wrong label?** Per class, the known-answer items should get the expected verdict:
   `no` for judge A's `no` candidates, `yes` for the history defects. If both auditors give it on fewer than 6 of the
   12, that class's result is reported as uninformative (the audit could not find what it looks for).

## Stop rules

- A verdict file with a missing, extra or invalid line: its agent is asked once to fix it; a batch still incomplete
  is read by a new agent. Nothing is scored until all 12 files pass the check.
- A usage limit: the agent is resumed by message after the reset, as the judges were.
- A clone is skipped if it would leave less than 15 GB free; that project's batches wait.
- An agent that reports reading another file under `.warf-experiments` has its batch read again by a new agent.

## Known limits

- The auditors are the judges' model. On the defective class they ask the judges' question again, so they can
  share the judges' blind spots; the audit measures how stable the labels are, not their truth.
- On the clean class the question is new, and an auditor told to look for a defect may find one too readily. The
  REF group carries that rate, so the evidence is the excess of ERR over REF, not ERR's share alone.
- The history defects are easier to find than a mislabelled clean change: a later fix changed their lines, which
  `git blame` and `git log` show, while a clean change's lines survive by construction. Control 5 therefore bounds
  the clean audit's sensitivity from above.
- 50 per group: a share of 30% has a 95% interval of about plus or minus 13 points.
- Cost: no Jev call; 12 Claude agents at effort max, about as much Claude usage as 12 judge batches.

## Files (this folder)

- `README.md` (this file); `select_audit.py` (groups, sample, batches, controls 1 to 4; writes `sample.jsonl`,
  `inputs/`, `prompts/`, `select_audit.log`); `audit_agent_brief.md`; `score_audit.py` (`--check` per verdict
  file; then control 5, the primary, the estimate and the secondaries; writes `score_audit.log`, `score_audit.json`);
  `verdicts/<A|B>_<name>_<fix|change>.jsonl`, written by the auditors.
- `sample.jsonl` holds the groups and is never given to an auditor.

## Status

- 2026-12-06 00:05: the three clones started (`C:\workdir\warf\repos\clone_audit_20261206.log`; Cataclysm-DDA,
  then Blender, then Krita; 48 GB free before the first). Cloning reads nothing of the audit.
- 00:07: this preregistration written; group sizes counted before it (above), nothing else looked at.
- 00:11: `select_audit.py`, first run: controls 1 to 3 passed; control 4 failed on `cataclysm_fix`. Its first
  version toggled an in-fence state on every ``` line, and a fix commit's message there holds a ``` fence of its
  own (fix 4ddc33e, inside the fix diff the judges read). Control 4 now checks each block against its fixed
  structure (headers, the change, the fix). Rerun at 00:12: **CONTROLS PASS**; the draws are unchanged (the same
  sha256 for all six batches, listed in `select_audit.log`). Batches: `cataclysm_fix` 34 items, `cataclysm_change`
  44, `blender_fix` 32, `blender_change` 34, `krita_fix` 46, `krita_change` 34 (ERR and REF as many each, plus 4
  known-answer items).
- Between 00:12 and 00:14: self-test of the checks and the scorer (scratch folder, nothing written here). Control 4 fails on a group
  word in a header, on a change block with a fix section and on a fix block without one. Control 3 fails on a block
  with another fix cut or another subject. On synthetic verdicts, the scorer gives 29 vs 10 (p 0.0011, "WRONG
  LABELS CONCENTRATE IN THE COMMON ERRORS") for a planted concentration and 6 vs 10 ("no case") for a null one,
  with the counts the test computed itself. It scores nothing when a verdict file is missing.
- 00:14, before any auditor: "The estimate" gained (c), and (b)'s description was corrected. (b) takes the auditors as
  the truth in both groups; it does not subtract their own rate, which (c) does. `score_audit.py` changed with it,
  and the self-test was run again and passes.
- 00:32: Cataclysm-DDA cloned (exit 0, 12 GB, HEAD 72dee61 of 2026-12-05); all 112 commits named in its two batches
  are in the clone. Blender's clone started at 00:36 with 36 GB free.
- 00:37: **first auditors started**: judges A and B on `cataclysm_fix` (34) and `cataclysm_change` (44), one fresh
  agent each (Opus 5.5, effort max; ids in the session's agent list). From here on the sections above are frozen.
- 00:41: Blender cloned with its full history (1.4 GB pack, HEAD 2c94f41 of 2026-12-05; all 98 commits named in its
  batches are in the clone), but git's checkout stopped with exit 128: the GitHub mirror's large-file (LFS) store
  lacks one .blend asset (404). The checkout was completed without large files (`GIT_LFS_SKIP_SMUDGE=1 git restore
  --source=HEAD --staged --worktree :/`, LFS pointer files in place of binary assets); `git status` is clean. The
  auditors read code through git, which this does not touch. Krita's clone started at 00:44 with 34 GB free.
- 00:46: judges A and B started on `blender_fix` (32) and `blender_change` (34), one fresh agent each (Opus 5.5, effort
  max).
- 00:52 and 00:55: `B_cataclysm_fix` and `A_cataclysm_fix` written (34 lines each, `score_audit.py --check` OK).
  Judge A checked its file with a script it wrote to the session scratchpad and then deleted; it opened no other
  file under `.warf-experiments`, so its verdicts are kept.
- 00:58 to 13:56: the PC slept (Kernel-Power 42, reason 4, "Application API": a manual Sleep, as on 2026-12-04),
  pausing every running auditor and the Krita clone. On waking, judge B of `cataclysm_change` stopped on the
  agent watchdog ("no progress for 600s") before writing any line; it was resumed by message with its own context.
  The Krita clone's connection had died (its 8.4 GB partial pack unchanged since 00:58): stopped, the partial
  folder deleted, and cloned again from 13:59 with 35 GB free. The session now keeps the PC from idle sleep (a
  manual Sleep still stops it).
- 14:00 to 14:12: the other six Cataclysm-DDA and Blender files written; `score_audit.py --check` OK on all eight
  (`A_blender_fix`, `B_blender_fix` 14:00; `A_cataclysm_change` 14:03; `B_cataclysm_change` 14:04, the resumed
  agent; `B_blender_change` 14:11; `A_blender_change` 14:12). What the agents reported besides their verdicts:
  judge B of `blender_fix` listed the audit folder and `verdicts/` once to see that its output folder existed
  (file names carry no group or verdict) and opened no other file; judge A of `blender_fix` wrote a list of the
  batch's bases to the system temp folder for its check and deleted it; judge B of `blender_change` left its check
  script in the session scratchpad; judge A of `cataclysm_change` had one long `git log` search moved to the
  background by the agent harness. None opened another file under `.warf-experiments`; all verdicts are kept.
- 14:19: Krita cloned again (exit 0, 8.5 GB, HEAD 14d1992 of 2026-12-06; all 126 commits named in its batches are in
  the clone; `git status` clean). 14:21: judges A and B started on `krita_fix` (46) and `krita_change` (34), one
  fresh agent each (Opus 5.5, effort max).
- 14:39 to 14:46: the four Krita files written (`A_krita_fix`, `B_krita_fix`, `A_krita_change`, `B_krita_change`).
  Judge B of `krita_fix` wrote a list of the batch's bases to the session scratchpad for its check and deleted it;
  none opened another file under `.warf-experiments`. **All 12 files pass `score_audit.py --check`**; the analysis
  is run once below.
- 14:49, after the scoring: the three clones deleted (nothing in them was modified; the audit needs them no more),
  as the large test did with its clones; 48 GB free.

## Result (2026-12-06)

`score_audit.py` was run once at 14:46, after all 12 verdict files passed the check (`score_audit.log`,
`score_audit.json`).

**Control 5 passes for both classes.** Both auditors gave the expected verdict on 12 of 12 of judge A's `no`
candidates and on 11 of 12 history defects. The one history defect both called `no` is Blender 5b73f79: they hold
that the crash needed a later commit.

**Primary, both classes pooled: WRONG in ERR 11 of 100, in REF 2 of 100; Fisher two-sided p = 0.018. By the claim
rule: WRONG LABELS CONCENTRATE IN THE COMMON ERRORS.** The whole effect sits in the clean class:

| Label overturned by both auditors | ERR (every seat wrong) | REF (every seat right) | Fisher p |
|---|---|---|---|
| defective | 0 of 50 (95% 0-7%) | 0 of 50 (0-7%) | 1.0 |
| clean | 11 of 50, 22% (13-35%) | 2 of 50, 4% (1-13%) | 0.015 |

- **The defect labels hold.** No sampled defect was overturned (0 of 100; 95% upper bound 3.7%). Three REF defects
  were disputed: one auditor said `no` for "already wrong before this change" (2) or a typo-level fix (1). The
  defects every seat misses are real defects. What sets them apart is that they need more than the diff: the
  judges marked 53% of all 533 `needs_other_file`, against 29% of the 1,815 defects every seat catches (`diff` 40%
  against 66%).
- **About one in five of the false alarms every seat raises is a real defect.**
  - Of the 11 overturned clean labels, 5 have a later commit that repairs the defect, the same one named by both
    auditors. Examples: Blender c0afb85, whose message names the change as the cause; Krita c989941, seven minutes
    after a stray `}` broke the build.
  - The other 6 rest on the code alone and are still at HEAD (for example Krita's `recentDocuments()` off-by-one, and
    `airbrushingInterval()` returning a bool).
  - They passed the survival screen because the fix added lines or changed other lines, which B-SZZ does not
    trace, or because no fix came.
  - By project: Krita 7 of its 15 ERR clean, Cataclysm-DDA 2 of 20, Blender 2 of 15.
- **What this means for Jev's ceiling (the estimate, descriptive).** PANEL3's pooled balanced accuracy is 72.1% on
  the stored labels. Corrected, it becomes:
  - 73.9% with ERR's overturned share flipped (a);
  - 73.6% with only ERR's excess over REF flipped (c);
  - 72.9% with the auditors taken as the truth in both groups (b).

  Wrong labels hide about 1 to 2 points. Most of the common errors are real: about 78% of the false alarms and all
  the sampled misses.
- **Secondary.**
  - Agreement of A and B: clean class 96% raw, kappa 0.84. Defective class 97% raw, kappa 0.00, because nearly every
    verdict is "right" and the 3 disagreements carry the whole kappa.
  - Lenient rule (at least one auditor): pooled 14 vs 5 (p 0.051), clean 14 vs 2 (p 0.002).
  - Each auditor alone: A 12 vs 2 (p 0.010), B 13 vs 5 (p 0.081).
- **Not preregistered (descriptive):** extrapolated to all 3,000 clean changes, about 7% to 12% of the clean labels
  would be wrong. The range depends on whether the 794 unaudited clean changes (PANEL3 and the seats split) have
  REF's rate or ERR's.

Limits, as preregistered: the auditors are the judges' model, so the defect labels are shown stable rather than
true. The six code-only clean verdicts are the auditors' judgement, with no fix to confirm them. With 50 per group
the intervals are wide.

What follows from this is Teymur's decision. The result does not change WaRF's configuration. It bounds how much
of Jev's apparent ceiling is wrong labels: about 1 to 2 points, almost all of it on the clean side.

### Decision (2026-12-06)

- 2026-12-06: Teymur stopped the Jev-only improvement line after this audit, relayed by the parent session: "Stop here". PANEL3
  stays as it is; the similar-labelled-examples test is not run.
