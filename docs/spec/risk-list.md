# Spec: the reading list of a range (`warf review-commit A..B`)

Status: implemented 2026-12-26, where to look added 2026-12-27. Why this way: [ADR 0004](../adr/0004-risk-list.md).
Code: `warf/ranking.py` (the order, `where_to_look`), `warf/cli.py` (`_review_commit_inner`, `_print_reading_order`,
`_ranking_json`), `warf/vcs.py` (`is_range`, `range_commits`); for the errors `warf/providers.py` (`InputTooLong`),
`warf/orchestrator.py` (`AllAbstained`) and `warf/context_extractor.py` (`_lines`).
Tests: `tools/test_ranking.py`; `tools/test_vcs.py`, `tools/test_systemone.py` and `tools/test_learned.py` for their
modules.

## 1. What

`warf review-commit A..B` reviews every change of a range of git commits and ends with the list of these changes,
riskiest first. It is for a reader who cannot read them all. A change is one supported file in one commit.

The list is an order, not a verdict. Verdicts, thresholds, exit codes (policy.md §2) and the session log are those of
single commits. The list takes no extra model call and no labels.

## 2. The range

- **Which commits:** `git rev-list --reverse --no-merges A..B`, oldest first. The commits a merge brings in are in the
  range themselves, so with the merge they would be reviewed twice. What only the merge changes, such as a resolved
  conflict, is not reviewed; `review-commit <merge>` does that.
- **What is a range:** a text with `..` that git does not read as one commit. A search text (`:/text`, `^{/text}`) or a
  date (`@{date}`) can hold `..` and still name one; it can also be an end of a range (`:/text..HEAD`). `A...B` means
  what it means in git. Git's short forms without `..` (`X^-`, `X^@`) are still taken for one commit; for `X^-` write
  `X^1..X`.
- **Each change is cut from its own commit's diff,** so a seat sees what `review-commit <sha>` shows it. Until
  2026-12-26 a range was read as one diff: with C++ files the run stopped with an `IndexError`, with Python files the
  last patch of a commit carried the header of the next one (author, e-mail address, message) to the model.
- **Lines are counted as git counts them.** Until 2026-12-26 a form feed (a page break in old C and Python files) ended
  a line too. The numbers behind it were then wrong, and such a C++ file could end the run with an `IndexError`, for a
  single commit too.
- **Nothing is reviewed twice:** an earlier session on the same input counts, as for one commit (policy.md §1), and so
  does a review earlier in the same range (a change applied, reverted and applied again). One exception: until
  2026-12-29 the changed functions followed the diff even if it showed them whole. A change reviewed with such a
  repetition has another input now and is reviewed once more.
- **More than 20 changes:** at a terminal WaRF asks before it starts, as for a directory. The question counts changes,
  not their size, and says how many are already reviewed; if all are, there is no question. A Windows job whose input is
  `NUL` looks like a terminal: nobody answers, nothing is reviewed, and the exit code is 2. Such a job needs `--json`.
- **Errors:** three in a row stop the run, also across commits. What was not reviewed is named and counts as an error,
  so the exit code is 2. The same command then goes on from there.
  - **Finished reviews are kept,** for a single commit too. A reused review ends a row of errors like a new one, and the
    finished changes behind a stop are listed with their verdicts. Until 2026-12-26 a rerun called them not reviewed,
    and errors that came back could stop it at the same place each time. A file replaced by a link has two patches in
    its commit; behind a stop both now count.
  - **Errors of the file itself are not among the three.** They come back on every run, so three in a row would stop
    each rerun at the same commit. There are three kinds: the file is too long for the model, it cannot be prepared, or
    every seat abstains (a panel of LOCATE seats only, on a change without added lines). In a single commit they count.
  - **Too long** is, for Jev and OpenAI-style endpoints, HTTP 413, or 400 with `max_tokens_exceeded` (Jev) or
    `context_length_exceeded` (OpenRouter and others). WaRF does not know other permanent refusals, the 413 of the
    Anthropic API among them, so they count. If three of them block a range, start it behind them: `<that commit>..B`.
    The other files of that commit, which the first run names, then stay without a review: `review-commit <that commit>`
    stops at the same three. For Jev behind OpenRouter the message now gives the same advice as for Jev itself, in every
    review.
  - **A file that cannot be prepared** is one error, for a single commit too. Until 2026-12-26 it ended the run. An
    error without a message counts as well; before, it was missing from the exit code.
- **Options:** `--oracle` is refused, because one verdict for many changes would be a guess. `--commit-context` shows a
  change the rest of its own commit. The others work as for one commit. The abbreviation `--p` no longer works for
  `review-commit`, because it can mean `--profile` or `--per-line`.
- **Git only.** A range of SVN revisions is refused with a message.

## 3. The order

The risk of a change is

$$\rho = \tau_d - \frac{1}{n}\sum_{s=1}^{n}\ln\frac{1-p_s}{p_s},$$

where $p_s$ is the probability of REJECT that seat $s$ stated, limited to $[0.01, 0.99]$ as in the calibration, $n$ is
the number of seats that stated one, and $\tau_d$ is the threshold of the domain in log-odds (`engine.logodds_tau`).

- **Which seats count:** those whose answer is the readout of a decision model (Jev, Laya). A text agent (Claude, GPT)
  states no probability. A seat that abstained (LOCATE on a change without added lines) or was not asked does not count
  either.
- **After a debate** its votes count, the ones behind the verdict (policy.md §8).
- **If no seat stated a probability,** the change has no risk. In a panel of both kinds this can be a clear REJECT: the
  text agents may settle a change before a decision model is asked.

With `--per-line` the list is sorted by the risk per line to read instead,

$$\frac{1}{\ell+1}\left(1+e^{-\rho}\,\frac{1-q}{q}\right)^{-1},\qquad q = 0.02,$$

where $\ell$ is the number of added and removed lines and $q$ the assumed share of defective changes. A change without
such a line (a file only renamed) has nothing to read: it gets 0 and comes last.

Equal changes keep the order of the review. Those without a risk stand below the others, the rejected ones first.

Compare risks only within one panel: other seats or another model give another scale. An earlier review counts whatever
version of the panel made it, so a list can hold two of them. If the probabilities of a seat come from more than one
model or persona, a remark below the list names the seat; `--force` reviews all again. Not noticed are reviews made with
other `--agents`, or before a seat was added, removed or replaced by one of another name.

## 4. Output

**Text.** The list is the last thing printed: place, risk $\rho$, lines $\ell$, verdict, commit and file. `--top N` sets the
number of rows (20 by default, 0 for all). Below it, if there are any, stand the changes without a risk and those not
reviewed, each group with at most as many rows. The list replaces the block "Flagged" of a single commit.

**Where to look.** Below a change stands what its question seats point at (seats asked `locate` or `check`,
[learned-aggregation.md](learned-aggregation.md) §2):

- `line N: <code>`, the added line that LOCATE names, by its number in the file as of that commit. If LOCATE finds none
  ($p \le 0.5$), its likeliest line is not shown (§5).
- `yes: <question>`, each question of a checklist answered yes. A checklist can reject a change without a single yes,
  when several questions are close.

These lines do not count for `--top`. Each is cut to 100 characters, and control characters of the code become spaces.

An empty place does not mean that nothing was found. The panel may have no such seat, or the review may have stopped
before it was asked. A review logged before 2026-12-27 has the line but not the questions, because the log held only
their number; `--force` reviews it again.

For a single commit or a file the questions stand only in the vote itself, as in the log: in `reasoning` of `--json`,
and where the text shows the seats' answers (`--verbose`, `warf review <file>`; `--demo --reason` shows the first one).

**JSON.** `mode` is `"range"`, and the envelope carries `range` and `repo`. `reviews` stays in the order of the review. A
reused session keeps the `artifact` of its first review; `ranking` always names the change itself. The remark on two
versions of the panel is text only: each vote in `reviews` names its `model` and `persona`. Two fields are new:

| Field | Content |
|---|---|
| `sorted_by` | `"risk"`, or `"risk_per_line"` with `--per-line` |
| `ranking` | every reviewed change in the order of the list, whatever `--top` says: `session_id`, `commit` (full hash), `file`, `risk` (four decimals; `null` if no seat stated a probability), `lines`, `decision`, `confidence`, `look_at` (the named lines, each `line`, its number in the file, and `text`, up to a page break in it and at most 120 characters) and `yes` (the questions answered yes, in full); both can be empty for the reasons above |

`--top` and `--per-line` with a single commit are an error (exit code 2), not ignored.

## 5. What it brings

Share of the defects in the first part of the list: 8,400 stored reviews of six C++ projects, weighted to 2% defective
changes, by the recommended panel (three seats on Jev 1.16) without labels.

| Order | 5% of the changes | 10% | 20% | 5% of the lines | 10% | 20% |
|---|---|---|---|---|---|---|
| **by risk** (default) | **35.0%** | **51.5%** | **70.5%** | 14.5% | 24.7% | 38.3% |
| **`--per-line`** | 16.3% | 25.9% | 44.7% | **24.0%** | **37.4%** | **53.8%** |
| largest change first | 26.4% | 40.1% | 58.5% | 1.0% | 4.7% | 11.4% |

- **Which one to use:** the default if the limit is the number of changes, `--per-line` if it is the number of lines.
- **It finds no more defects than REJECT** for the same number of changes: REJECT marks 30% of the changes with 81.4%
  of the defects, the first 30% of the list hold 81.5%. It puts the likely ones first.
- **Most rows are clean:** with 2% defects about 1 in 7 of the first 5% carries one, and 1 in 10 of the first 10%.
- **A short list gives less:** of 100 changes with 2 defects, the first 10 rows hold 1.05 on average, the first 20 hold
  1.41.

**The named line.** In the defective changes of the same reviews: how often is it one that the later repair removed or
changed, and how often at most 5 lines from such a line? In brackets a random added line of the same change
(`.warf-experiments/2026-12-27_where-to-look/`).

| Defective changes | Number | The line itself | At most 5 lines away |
|---|---|---|---|
| LOCATE rejects | 3,662 | 47.7% (20.2%) | 63.0% (47.2%) |
| LOCATE rejects, more than 20 added lines | 1,906 | **30.9%** (6.9%) | **45.2%** (27.6%) |
| LOCATE finds none | 526 | 61.0% (43.8%) | 75.9% (71.3%) |
| LOCATE finds none, more than 20 added lines | 76 | 22.4% (10.1%) | 34.2% (33.3%) |

- **A place to start, not the place of the defect:** in a larger change the line is off by more than 5 lines more often
  than not, and a clean change has no right line.
- **A LOCATE that finds none** calls no line wrong. The rule looked at the changes with more than 20 added lines, because
  in a small one every line is near. There its likeliest line was not shown to be nearer than a random one (difference
  within 5 lines: 95% $[-9.6, +11.5]$ points, few changes), so the list leaves it out.
- **Not always the same line:** in a trial of 54 changes the same input was sent twice, and in 6 of 27 changes LOCATE
  named another line.
- **The questions were not measured,** because the stored reviews hold only the number of yes answers.
- **A question that is true of the project on purpose says nothing,** and it comes up again and again. The module of the
  same trial works in two dimensions only: 10 of its 12 yes answers were the question whether a dimension is
  hard-coded. Reword such a question or leave it out. The same goes for a rule that announced changes break on purpose
  ("the default behaviour stays as it is"): with ten questions made from the project's rules, it gave 9 of 18 yes
  answers and moved the announced changes to the top of the list.

## 6. Limits

- **Exploratory:** these changes have been scored several times, and Jev 1.16 may know later fixes of the six projects
  from its training.
- **Hardly any real sequence of commits was tried:** in the measurement the defects were sampled apart from the clean
  changes. One trial, on 54 changes of a private C++ module, had something real in five of the first ten rows, as read
  by Claude.
- **Not in the measurement:** files only renamed and changes that only delete lines. LOCATE abstains on them, so their
  risk comes from the other seats.
- **Refusals of a file too long** were tested on a local stand-in only, for OpenRouter with the name its documentation
  gives.
- **Lines with a carriage return of their own** (old Mac files, or CR CR LF) are counted wrongly, and so are the risk per
  line of such a change and the number of its named line; the text of that line is right. A commit that repairs or
  rewrites them can end as the error `list index out of range` on every run; the other changes of a range are still
  reviewed.
- **`warf review src/` gets no list,** because the order was measured on changes, not on whole files. The MCP server has
  no range.
- **`--aggregate learned` with fewer than 20 labelled sessions per class** runs and is logged as `logodds`, so a rerun
  in `learned` mode finds no earlier session and reviews again, as for one commit.
