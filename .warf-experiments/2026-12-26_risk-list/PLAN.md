# Plan: a list of changes sorted by risk in WaRF

2026-12-26. Teymur: "Yes, plan it", in answer to: shall I plan the risk-sorted list for WaRF? **Nothing in WaRF is changed yet.**
The evidence is in `../2026-12-26_recheck-1.16/README.md`. The checks for this plan are `checks.py`, `prototype.py` and
`range_today.py`, each with its log: stored answers or a stub, no model call.

## In short

- **What you get:** `warf review-commit A..B` reviews every change of a range of commits and ends with a list, riskiest change first.
  Today the command is made for one commit.
- **Why a range:** in gismo6, 54% of the commits change a single source file. A list pays off only over many commits.
- **What it brings:** the first 10% of the list hold 51% of the defects, the first 20% hold 71%. It needs no labels and no extra Jev
  call.
- **What stays the same:** verdicts, thresholds, exit codes, the session log, and what `warf review` and `warf review-commit <sha>`
  print today, except for one rare error (see the rules for a range).
- **Cost:** building it is free except for one live test with Jev, under \$0.01. In use, 1,000 changes cost about \$0.27 at today's
  price and take about 20 minutes.

## What you would see

```
  Read in this order, riskiest first (a score for ordering, not a probability)
     #   risk  lines  verdict          commit   file
     1  +4.12     99  REJECT  MEDIUM   560906a  examples/rocksdb_backup_restore_example.cc
     2  +3.61    333  REJECT  MEDIUM   cf3da89  table/cuckoo_table_builder.cc
     3  +2.66     86  REJECT  MEDIUM   7842920  db/write_controller.cc
     4  +2.58     54  REJECT  MEDIUM   be7703b  db/experimental.cc
     5  +2.45      2  REJECT  MEDIUM   ebab2e2  utilities/blob_db/blob_log_writer.cc
   ...
  180 more: --top 0 shows all
```

These are real stored answers: 200 RocksDB changes, 4 of them with a known defect, drawn once with a fixed seed. The defects stand at
places 2, 14, 21 and 45. REJECT marks 54 of the changes and catches 3 of the 4.

A single large commit `X` can have a list too: `X~1..X` is a range of one commit.

## How the order is made

The risk of a change is

$$\rho = \tau_d - \frac{1}{n}\sum_{s=1}^{n} \ln\frac{1-p_s}{p_s},$$

where $p_s$ is the probability of REJECT that seat $s$ states, $n$ the number of seats that stated one, and $\tau_d$ WaRF's threshold
for the domain. With `--per-line`, the list is sorted by the risk per line to read instead,

$$\frac{1}{\ell + 1}\left(1 + e^{-\rho}\,\frac{1 - 0.02}{0.02}\right)^{-1},$$

where $\ell$ is the number of added and removed lines. Both orders are needed, because each is good for one kind of reader only:

| Your limit is | By risk (default) | `--per-line` |
|---|---|---|
| the number of changes: you read 10% of them | **51.5%** of the defects | 25.9% |
| the number of lines: you read 10% of them | 24.7% | **37.4%** |

## Decisions and their reasons

| Question | Choice | Reason |
|---|---|---|
| Where does the list appear? | at the end of a range review | A separate command on the session log would need new log fields (repository, full commit, size) and could not show what was never reviewed |
| Which score? | the seats' own log-odds, never $\Lambda$ | Without labels, 39% of the defects share one value of $\Lambda$. With labels, $\Lambda$ is not measurably better (52.3% against 51.5%), and its scale shifts with every new label |
| Does the early stop stay? | yes | A calibrated panel skips the third seat for 42% of the changes. The first 5% then hold 32.8% instead of 35.0% of the defects, the first 10% hold 51.0% instead of 51.5% |
| May reviews by an older Jev version be in the list? | yes | Half old and half new gives 49.0%, between 46.5% (old) and 51.5% (1.16) |
| Which defect rate for `--per-line`? | fixed at 2% | Any rate from 0.2% to 10% gives 36.0 to 37.4% |
| Merge commits? | left out | A merge repeats the changes of its branch, so they would be reviewed twice |
| Seats that state no probability (Claude, GPT)? | not part of the score; a change with no other seat is named below the list | A bare yes or no sorts worse than size (35% against 40%) |
| How many rows? | 20; `--top N` for more, `--top 0` for all | `--json` always holds all |
| A large range? | asks before it starts if there are more than 20 changes | the same rule as for a directory |

## What changes in the code

| File | Change | Lines, about |
|---|---|---|
| `warf/ranking.py` (new) | risk, risk per line, changed lines of a patch | 50 |
| `warf/vcs.py` | the commits of a range, without merges | 12 |
| `warf/cli.py` | review of a range, the list, JSON, two options; the code for one commit is split so that both use it | 110 |
| `tools/test_ranking.py` (new) | the tests below | 250 |
| `docs/spec/risk-list.md` and `docs/adr/0004-risk-list.md` (new) | the rules, and why this way | 120 |
| `README.md`, `warf/policy.md` | how to call it and how to read the list | 25 |

Rules for a range:

- **Errors:** three in a row stop the run, also across commits. What was not reviewed is named, and the exit code is 2. A file that
  cannot be prepared counts as one error. This is the one change for a single commit too: today it ends the whole run (exit code 2
  in both cases).
- **Interrupted runs:** a rerun reuses the finished reviews, so it continues where it stopped.
- **`--oracle` is refused:** one verdict for all changes of a range would be a guess and would spoil the weights.
- **`--top` and `--per-line` need a range.** With one commit they give an error instead of being ignored.
- **Dashboards** are refreshed once at the end, not per commit (1.3 s each with 7,800 sessions in the log).
- **Git only:** a range of SVN revisions gets a clear message.
- **JSON:** `mode` is `"range"`. `reviews` stays in the order of the review; the new field `ranking` holds the sorted list with session,
  commit, file, risk and lines.

**A bug this fixes.** Today a range is not refused, but it does not work (`range_today.log`):

- **With C++ files** the run stops with an `IndexError` and exit code 2. Nothing is reviewed.
- **With Python files** it runs, but the last patch of a commit carries the header of the next commit. The author's name, e-mail
  address and commit message are sent to the model.

The first test reproduces both before the code changes. Reviews of single commits are not affected.

## Tests (no model, no network)

1. **The bug:** a range of C++ files is reviewed, and no input contains the header of another commit. Both fail today.
2. **Commits:** every commit of the range once, oldest first, merges left out; one file changed twice gives two rows.
3. **Risk:** exact values for given probabilities in all three domains; a seat that was not asked, abstained or states no probability
   does not count.
4. **Orders:** by risk and per line, with cases where the two differ; equal risks keep the order of the review.
5. **Line count:** headers, context and "no newline" marks are not counted.
6. **Errors:** three in a row across commits stop the run; the rest is named; exit code 2.
7. **Rerun:** asks no seat again and prints the same list.
8. **JSON:** `ranking` is complete and sorted; stdout holds nothing else.
9. **Exit codes** 0, 1 and 2 follow `--fail-on` as for one commit.
10. **Refusals:** `--oracle` with a range, `--top` or `--per-line` without one, a range on SVN.

## When it counts as done

| Check | Passes if |
|---|---|
| The 13 existing test programs | all pass |
| The new tests | all pass, and each of about 12 deliberate breaks of the code is caught |
| One commit, old code against new code | identical output and JSON in six cases (normal, rerun, error, stopped, no source file, merge) |
| The 8,400 stored sessions through the new code | exactly 35.0 / 51.5 / 70.5% by risk and 24.0 / 37.4 / 53.8% per line (the prototype gives these numbers) |
| Cold review by a fresh agent | no open red or orange finding |
| Live test: ten changes from the last commits of WaRF, which are public, on Jev 1.16 | the list appears, and a second run asks Jev nothing; under \$0.01 |

## What the list does not do

- **It finds no more defects than REJECT** for the same number of changes. It puts the likely ones first.
- **Most rows are still clean.** With 2% defects, about 1 in 7 of the first 5% carries one, and 1 in 10 of the first 10%.
- **Short lists give less.** Of 100 changes with 2 defects, the first 10 rows hold 1.05 defects on average, the first 20 hold 1.4.
- **Measured on six C++ projects only,** between 44% (DuckDB) and 59% (RocksDB) of the defects in the first 10%. It has not been tried on a
  real sequence of commits or on whole files (`warf review src/` gets no list).
- **Two kinds of changes were not in the measurement:** files that are only renamed (7% of the changes in gismo6) and changes that only
  delete lines (5%). They are reviewed as today and appear in the list.

## Not part of this plan

- **A trial on your own code:** the last 100 changes of gismo6 (about 34 commits, \$0.03), where you judge the first 20 rows. It sends
  gismo6 code to Jev, so it needs its own yes.
- **Showing the line that LOCATE names.** Whether this is the defective line has not been measured. It could be checked on stored
  answers for free.
- **Several reviews at the same time,** the MCP server and the dashboards.

## Steps

1. After your yes: tests first, then code, documents and the checks above, about 30 minutes of my time.
2. The change stays uncommitted. You get the diff and the commit commands.
