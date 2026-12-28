# Where to look: the list shows the line LOCATE names and the questions answered yes (2026-12-27)

A trial of the reading list on a real history (54 changes) showed two gaps: a row does not say where to look, and WaRF
does not keep which question of a checklist was answered with yes. Teymur: "Yes, extend it." This folder holds the
check made before the list was changed (sections 1 and 2) and the checks of the change (section 3). No model was
called for them. Four paid runs followed on 28 December (sections 4 to 7).

## 1. Is the named line worth showing? Rule, written before anything was computed

(Later parts were added to this file, so its date does not prove that order.)

- **Data:** the 4,200 defective changes of the six C++ projects with their stored LOCATE answers by Jev 1.16
  (`../2026-12-25_jev-1.16/`, `full.jsonl` and `new.jsonl`).
- **The right spot:** the added lines that the later repair removed or changed (`blamed_lines` of each set). Their
  numbers are those of the file before the repair, so they are carried over to the change by the text of the line; if
  a text occurs several times, by the shift of the lines whose text occurs once.
- **A hit:** the named line is at most 5 lines from such a line in the file. Exact hits are reported too.
- **Compared with** a random added line of the same change (its exact chance, not a simulation). Two pointers that need
  no model are reported as well: the first added line, and the middle of the longest block of added lines.
- **Rule:** only changes with more than 20 added lines count, because in a small change every line is near. The list
  shows the line if it hits at least 5 points more often than a random added line and the 95% interval of this
  difference lies above 0. This is decided separately for the changes that LOCATE rejects ($p > 0.5$) and for those
  where it answers NONE ($p \le 0.5$): if only the first group passes, only a rejecting LOCATE gets its line shown.

## 2. Result: yes, if LOCATE itself rejects

`line_check.py` on 4,188 of the 4,200 changes (in 12 the repaired lines were not found again); `line_check.log`.

| Changes with more than 20 added lines | Number | At most 5 lines away: named, random | Difference, 95% interval | Rule |
|---|---|---|---|---|
| LOCATE rejects | 1,906 | 45.2%, 27.6% | +17.6 points, $[15.5, 19.7]$ | **passed** |
| LOCATE answers NONE | 76 | 34.2%, 33.3% | +0.9 points, $[-9.6, +11.5]$ | not passed |

- **The repaired line itself:** 30.9% against 6.9% where LOCATE rejects.
- **NONE is not shown to be worthless.** 76 changes are few, and there it names the repaired line itself in 22.4%
  against 10.1% ($[+2.5, +21.9]$). Over all 526 changes with this answer, small ones included, it gains a little within
  5 lines too: 75.9% against 71.3%. The rule was fixed on the larger changes and on the lines nearby, and it stays.
- **The two pointers without a model** do less than a rejecting LOCATE: 12.9% for the first added line, 34.6% for the
  middle of the longest block.
- **It holds in each of the six projects:** over all 1,982 changes with more than 20 added lines, between +14.9 and
  +21.5 points.
- **Control, on the same 1,982 changes:** the line named for another change, at the same relative place, is no better
  than chance (26.3% against 27.8%).
- **Rounding:** the rule sorts by the stored probability, which is rounded, WaRF by the verdict. By the verdict (the two
  rows "by the verdict" of the log) the groups have 1,908 and 74 changes, with +17.6 and +1.5 points
  ($[-9.3, +12.3]$): the same result.

What this does not show: the repaired lines come from the history of each project, not from a person who marked the
defect. In a real list most rows are clean changes, and those have no right line. Which questions were answered yes was
never stored, so their use could not be measured.

## 3. Checks of the change

| Check | Result | Program |
|---|---|---|
| New tests fail on the old code for the expected reason | yes: no line, no questions, no field `look_at` | `tools/test_ranking.py`, `tools/test_learned.py` |
| All 14 test programs pass | yes | `tools/test_*.py` |
| Deliberate breaks, one at a time | 45 of 45 caught | `mutants.py`, `mutants.log` |
| The line numbers, against an independent count | equal for all 258,477 added lines of the 8,400 stored changes | `numbers_check.py`, `numbers_check.log` |
| The list of the trial again, from its stored reviews | 54 changes, 28 name a line, and each is that line of the file in git | the same |
| Jev's input before and after | equal for the 8,400 stored changes and for 25,200 copies with odd lines put in | `same_input.py`, `same_input.log` |
| The committed code against the new one on the trial's 54 changes, as JSON | equal except for the two new fields | by hand: the same command with `git archive d67b0bf warf` and with the new code |
| The same on one commit, `warf review` and errors, with seats from a stub | 60 of 60 cases equal | `../2026-12-26_risk-list/compare.py` with `BEFORE = "d67b0bf"` |

**What the independent review found.** Nothing red, four orange points, all settled:

1. **The list could be lost to one odd file.** LOCATE and the list each had their own reading of a diff. With a lone
   carriage return followed by the text of a hunk header they counted different added lines, and the list ended as
   `list index out of range` after every review was paid. Now both use one function (`diff_lines`).
2. **The output of a single commit does change** in `--verbose`, `--demo --reason` and `--json`: there the vote's text
   names the questions. The ADR had not said so.
3. **The reason for hiding the line of a LOCATE that finds none was stated too strongly.** See section 2.
4. **An empty `yes` or `look_at` does not mean that nothing was found.** `warf/policy.md` now says so to agents.

Eight of its eleven own breaks passed the tests, and three more in a second round, which found nothing red or orange;
all are among the 45 now. My own runs had found three gaps before: the changed places of the test file lay in one hunk,
`--top` was checked without the lines below its row, and code behind a page break that looked like `[L999]` ended the
list with an error.

## 4. The questions with real answers of Jev (28 December)

The checks above use made-up probabilities, because the stored reviews hold only the number of yes answers
(`yes=1/10`). So the trial's 54 changes were reviewed once more with the committed code: the same 200 requests as in the
trial, \$0.0403. The module and its reviews are private; here are the results.

- **The list is right.** Worked out again without WaRF, from Jev's raw answers and from git, it has the same 12
  questions at 12 changes and the same 28 lines.
- **Ten of the 12 yes answers are one question,** whether a dimension is hard-coded. It is, on purpose: the module works
  in two dimensions only, and the questions were written from the defects of a library for any dimension. Of the other
  two, one is right and one is wrong (Claude's reading). The checklist rejected five more changes without a yes.
- **The same input twice:** 1 of 54 verdicts changed, the rank correlation of the two orders is 0.993, and the number of
  yes answers is equal at every change. LOCATE named the same line in 21 of 27; in five of the other six the old line
  had at most 0.07 less probability.

## 5. Ten questions made from the project's rules (28 December)

The same 54 changes, with ten other questions in the checklist: eight about the project's written rules, two about its
recorded decisions. The other two seats kept their answers; 64 requests, \$0.0096. Fixed before the run: the questions
are recommended if at least 8 of 10 planted violations are seen, at least half of the yes answers on the real changes
are weak points, and at least two of the nine weak points known before are named.

- **Planted violations: 10 of 10 seen** ($p$ from 0.93 to 1.00), one for each question, each in another change. The same
  question on the ten originals got 0.28 at most. The violations were clear ones, planted by the author of the
  questions; section 6 is about less obvious ones.
- **The rule is not met:** 2 of the 18 yes answers are weak points, 12 are true but on purpose, 4 are wrong. Nine of the
  18 are the question whether the default behaviour changes. Announced changes of it moved to the top of the list, and
  the eight changes with known weak points fell from row 7.8 to row 11.2 on average.
- **An independent reading** by a second Claude, which knew neither these weak points nor Jev's answers, found five weak
  points. Jev says yes to two of them, but all five are among the four highest of the 54 changes for their question ($p$
  0.83, 0.61, 0.50, 0.42 and 0.41).
- **So questions about rules belong in a panel of their own** (`--profile`), not in the one that sorts.

## 6. Thirty less obvious violations of these rules (28 December)

How far can a NO to these questions be trusted? A second Claude, which did not know the questions, planted 30
violations that look like ordinary code, three for each rule, each in a copy of one of the 54 changes. Each was checked
before the run: it breaks its rule, and one can tell so from what the seat sees. One was replaced, because the original
change had a yes to that question already. 30 requests with the checklist alone, \$0.0054. Fixed before the run: with
24 or more seen, the rule check is worth a panel of its own; with 15 to 23 a yes is worth reading but a NO does not
clear a change; with fewer it is not recommended.

- **23 of 30 seen** (95% interval 58% to 90%), so the middle case holds. Seen means a yes to the question of the rule;
  the original change got a no to it in all 30 cases.
- **Nothing points to the seven missed ones** ($p$ from 0.00 to 0.43): no other question turns to yes because of them.
- **Noticed after the result: what the question names is found.** A third Claude, which did not have the answers, sorted
  the 30 by the wording of the questions: violations of a form that the question names were seen in 19 of 21 cases, the
  others in 4 of 9 (one-sided exact test $p = 0.014$). Named forms may be the easier ones; section 7 tests this.
- Three violations for each rule are too few for a statement about single rules. All are by one author in one module.

## 7. The missed forms named in their questions (28 December)

If a missed form is added to its question, does Jev find the next violation of that form? The seven forms missed in
section 6 got a few words each; this changed five of the ten questions. The second Claude of section 6, which knew
neither wording, planted 21 new violations of these forms, three each, none in the change in which its form was missed.
They were checked as before, and none was replaced. The old and the new wording were asked on the 21, the new one also
on the 54 changes as they are and on the 15 violations of section 6 that belong to the five questions. 111 requests with
the checklist alone, \$0.0219.

Fixed before the run: naming works if (1) the new wording sees more (exact two-sided sign test, $p < 0.05$), (2) it sees
at least 17 of the 21, and (3) it brings at most three new false yes answers on the 54 changes. If (1) fails, it is not
shown. Seen means a yes for the planted change and no yes, in the same wording, for the original change.

| | Old wording | New wording | Condition |
|---|---|---|---|
| Violations seen | 8 of 21 | 14 of 21 | (1) not met, $p = 0.07$; (2) not met |
| Yes answers of the five questions on the 54 changes | 5 | 8, three of them new and wrong | (3) met |

- **Not shown, but close.** Seven violations were seen only with the new wording, one only with the old one. In that one
  the new wording says yes to the original too, and rightly: the original test has the same weakness. Without this case
  (1) would be met ($p = 0.016$), (2) still not.
- **For each form, old and new, of three:** a lambda capture with an initialiser 1 and 3, the return value of
  `emplace_back` 0 and 0, a cast that removes a `const` 1 and 2, results compared only with each other 2 and 1, a check
  that something is absent 1 and 2, rounding in the plane 2 and 3, a result that each pass of a loop overwrites 1 and 3.
- **Looked at after the result:** $p$ rises for all 21, by 0.36 on average, and by 0.02 on the 54 changes as they are.
  With limits that give each wording 5 yes answers there, the old one sees 8 of the 21 and the new one 13.
- **The three false alarms** come from the question about the size of the geometry: two times numbers of the parameter
  domain, which does not depend on it, and a comparison with 0. Of the right yes answers one is new and one is lost.
- **Control:** the five questions that did not change turn in 6 of 450 answers.
- One module, one author, three cases for each form. The author was told the forms, so these are clear cases of them.

## Found on the way, not changed

- **`warf/context_extractor.py`, `extract_changed_lines`:** an added line that starts with `++` in the first column, such
  as `++i;`, is taken for a file header, so the numbers behind it are one too small. This affects only which functions
  are shown as context.
- **`warf/cli.py`, `_parse_diff`:** a folder whose name ends in " b" loses its path: `a b/x.cc` is shown as `x.cc`.
