# A range of commits with a list sorted by risk: built and checked

2026-12-26. Teymur: "Yes, build it", in answer to the plan in [`PLAN.md`](PLAN.md). The rules are in `docs/spec/risk-list.md`, the
reasons in `docs/adr/0004-risk-list.md`. This folder holds the checks.

## In short

- **`warf review-commit A..B` works as planned.** It reviews every change of the range and ends with the list, riskiest change first.
  `--per-line` sorts by risk per changed line, `--top N` sets the number of rows.
- **Every check of the plan is passed,** with one exception: the live test cost \$0.019 instead of less than \$0.01 (see below).
- **The independent review found two faults and six open points that my own tests had missed.** They are fixed or settled; a second round
  on the fixes found only small points.
- **The plan's cost figure is wrong for very large changes.** \$0.27 for 1,000 changes holds for changes like those of the six C++
  projects. In the last 100 changes of gismo6, four files with about 5,000 added lines each would cost about \$1.66, the other 96 changes
  about \$0.12.

## The checks

| Check of the plan | Result | Program |
|---|---|---|
| The 13 existing test programs pass | yes | `tools/test_*.py` |
| The new tests pass and catch about 12 deliberate breaks | 113 checks pass; 86 of 86 breaks caught | `tools/test_ranking.py`, `mutants.py` |
| One commit, old code against new code: identical | 56 of 56 cases, among them the six of the plan, directories, a single file, an SVN revision and the session log; five cases that have to differ do | `compare.py` |
| The 8,400 stored sessions give the plan's numbers | 35.0 / 51.5 / 70.5% by risk and 24.0 / 37.4 / 53.8% per line, equal to the printed digit; the plan's list of 200 RocksDB changes comes out row by row | `replay.py` |
| Cold review without an open red or orange finding | yes, after two rounds: the first found 2 red and 6 orange points, the second none | below |
| Live test on Jev 1.16: the list appears, a second run asks nothing | yes: ten changes in 26 s; the second run reuses all ten against an address where nobody answers | `live.py` |
| Live test under \$0.01 | **no: \$0.019,** because it ran twice | below |
| Not in the plan: the final code end to end | the ten changes of the live test against a stand-in for Jev on this computer: 48 requests again, a rerun sends none; stopped in the middle for lack of credit, the same command goes on and ends with the same list | `standin.py` |

## What the review found

A fresh agent got the plan and the change, but not my opinion of it. At that point all my tests passed, and they caught all 48 of my
breaks. After the fixes every check was repeated except the live test, which costs money; `standin.py` takes its place.

| | What was wrong | Now |
|---|---|---|
| red | On a rerun, errors that came back stopped the run although finished reviews lay between them, and finished changes behind the stop were called "not reviewed" | A finished review ends a row of errors, and those behind a stop are listed |
| red | WaRF had its own rule for what is a range. `:/text..HEAD` was read as one commit, so the model could see the header of another commit | Git decides |
| orange | The list could mix two versions of the panel without saying so | A remark names the seats |
| orange | Errors that a file brings on itself blocked a range at the same commit on every run | They do not count among the three |
| orange | A page break (form feed) in a C++ file stopped the review with an `IndexError`, also for a single commit; an old fault | Lines are counted as git counts them |
| orange | A range that was finished asked "Continue?" again | The question counts only what is left |
| orange | The decision record named cost and time without the condition | It names the condition and the expensive case |
| orange | "54% of the commits change a single source file" had no program behind it | Recounted: 50% (`cost.py`) |

The smaller points are fixed or named in the spec. Nine of the reviewer's own breaks slipped through my tests; the tests now catch them.

**The second round,** on the fixes, found nothing red or orange, six yellow and two smaller points:

- **One changed the code.** Before the question at the terminal, WaRF started one git process per change, also on a first run: 19 seconds
  of silence for 120 changes on the busy PC. Now it looks up only the files that the log already knows.
- **Eight of eleven new breaks slipped through,** although the code did the right thing in all eight places. Each now has a test.
- **The other points were sentences of the spec** that claimed too much or left something out. They are corrected.

This one change of the code and the new tests came after the reviewer's verdict. All checks ran again after them.

**Why my tests missed the first fault:** my test of a rerun cured all errors first. A test of a rerun has to leave them in place.

## The live test cost twice as much as agreed

Agreed was one run for less than \$0.01. One run costs \$0.0095, three times what I had expected. The first run was complete, but the
script then failed while printing and lost the screen output. I rewrote the script so that it would go on from the saved reviews. The
new version was not saved, and I had already started the run in the same step, so the old version asked Jev a second time. `live.py`
now refuses to run without `--ask`.

The second run is the one in `live.log`. The two together show how stable the list is (`two_runs.py`): places 1 to 6 and 10 are the same,
places 7 to 9 change among themselves, no verdict changes, and no risk moves by more than 0.24.

## What a range costs

LOCATE asks once per 60 added lines and sends the whole input each time. The cost of a change therefore grows with its number of lines
times its length (`cost.py`: WaRF builds the requests, they are counted and not sent):

| Changes | Requests | Cost |
|---|---|---|
| 1,000 like those of the six C++ projects | | \$0.27 |
| the ten of the live test, mostly new files of 200 to 270 lines | 48 | \$0.0095 |
| the last 100 of gismo6 | 720 | about \$1.78 |
| of these, the four largest | 352 | about \$1.66 |
| all 54 of the module myDraftCasADI, 2026-10-14 to 2026-12-07 | 200 | about \$0.04 |

Jev 1.16 takes up to 262,144 tokens per request, so files of this size are accepted and paid for. This is not new: `review-commit <sha>`
on one of these commits costs the same. A range makes it easier to overlook.

## Different from the plan

1. **Errors that a file brings on itself do not count among the three that stop a range:** it is too long for the model, it cannot be
   prepared, or every seat abstains. They come back on every run, so three in a row would stop each rerun at the same commit. The limit
   matters for Laya, whose server refuses everything above 50,000 characters; Jev 1.16 takes about 800,000.
2. **With `--per-line`, a file that is only renamed comes last.** With the formula of the plan, files without a changed line would have
   filled the first rows.
3. **Git decides what is a range,** not the two dots alone: a search text (`:/text`) or a date (`@{date}`) can hold them and name one commit.
4. **A remark below the list** names the seats whose model or persona changed between the reviews.
5. **The list shows 8 characters of the commit,** as WaRF does elsewhere, not 7.
6. **A single commit changes in five places,** where the plan says it stays the same: an error without a message counts for the exit
   code; a file that cannot be prepared is one error and does not end the run; a rerun keeps the finished reviews between and behind errors;
   behind a stop, a file replaced by a link counts with both its patches; a C++ file with a page break is reviewed. What the seats get is
   unchanged for all other files: equal for 368 changes of gismo6 and 1427 changes of WaRF (`inputs.py`).
7. **More files changed than planned:** `warf/providers.py`, `warf/orchestrator.py` and `warf/context_extractor.py`, with their tests, and
   one phrase in `OVERVIEW.md`.
8. **The plan's "54% of the commits" is 50%,** as said above.

## Files

| Program | What it does | Time |
|---|---|---|
| `mutants.py` | breaks the code in one place at a time and expects the tests to fail | 12 min on battery |
| `compare.py` | the code before (`568a564`) against the code after | 1 to 3 min |
| `inputs.py REPO RANGE` | the text the seats get for real changes, before and after | 2 to 7 min |
| `replay.py` | the stored sessions through the new code | 6 s |
| `live.py --ask` | ten changes on Jev 1.16; costs \$0.0095 | 36 s |
| `two_runs.py` | the two live runs side by side | 1 s |
| `standin.py` | the ten changes again on the final code, against a stand-in for Jev | 30 s |
| `cost.py REPO` | what a range costs, without a call | 30 s |
| `checks.py`, `prototype.py`, `range_today.py` | from the planning; `range_today.log` shows the range before this change | |

All run with Python 3.14, and each writes a `.log`. Only `live.py --ask` calls a model.
