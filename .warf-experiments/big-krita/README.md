# Krita set of the large test

The preregistration, the arms and the analysis are in `../big-test/README.md`; this file holds only this set's
status, written as it is built. Mining: `../big-test/mine.py candidates krita`; judging files from `../pp-set/` by
`../big-test/make_project.py`.

## Status

- 2026-11-19: mining started (`candidates_stream.jsonl`, `run_build.log`); context agent started; judge A started.
- 2026-11-19: `krita_context.md` written by the context agent (787 characters, 7 lines; CI, CMake, assert, logging and
  test files at origin/master only). Two facts checked by hand: no `-Werror` anywhere in CMakeLists.txt or cmake/;
  `-DQT_NO_SIGNALS_SLOTS_KEYWORDS` (CMakeLists.txt line 954). The agent noted that Krita's README declares a
  moratorium on using AI tools to develop Krita; this test develops nothing for Krita (it reads its public history).
- 2026-11-19: mining done: 4,000 candidates from 13,630 of the fixes (`build.log`, `candidates.jsonl`).
- 2026-11-19: history fixed by `write_history.py` (`history_defects.md`): the first 40 confirmed defects lie within the
  first 105 candidates (judge A had judged 240, judge B 80; 77 confirmed). The profile agent started on it.
- 2026-11-19: `defect_profile.md` written by the profile agent (1,285 characters, six kinds covering the 40: index or
  condition 9, unchecked state 8, rewrites dropping behaviour 7, build breaks 6, contract mismatches 5, ownership 5);
  the checks agent started on it.
- 2026-11-19: `checks.md` written by the checks agent (seven questions of 33 to 40 words, the profile's order; the
  most frequent kind split into an index and a condition question). `panel.py` loads: PANEL3 = BOUNDARY (jev-1.13),
  LOCATE and CHECKLIST (jev-1.14, seven checks).
- 2026-11-19 (evening): the 5-hour usage limit stopped eight judges (Krita A_09, A_10, B_02, none with a file yet);
  resumed each by its own agent on 2026-11-20 after the reset.
- 2026-11-22: judges back to max effort (`../big-test/README.md`); xhigh verdicts and withdrawn B inputs moved to
  `xhigh/` (`xhigh/MOVED.txt`), those batches judged again at max.
- 2026-12-02: judge B of B_18 (40 of 40 confirmed; resumed after the usage limit) listed the judgements folder to see
  that its output did not exist yet; it opened no other file there. File names carry no verdicts, so the verdicts are
  kept.
- 2026-12-02: judge B of B_19 (38 of 40 confirmed) ran one `git status --porcelain` on the clone; it shows staged
  deletions, which is the state of the clone as made (no checkout, read through `git show`). Nothing changed.
- 2026-12-02: judge A of A_49 (24 yes, 15 no, 1 unsure) ran `git status` twice to confirm it changed nothing; it saw
  the clone's staged deletions noted above. Nothing changed; the verdicts are kept.
- 2026-12-03: judging done: 1,046 confirmed by both judges (B_26 40 of 40, B_27 7 of 7); every A "yes" has a B
  verdict. `select_defects.py`: 4,000 candidates (1,600 not judged), history 40, test 1,000, beyond 6; test defects'
  visibility diff 602, needs_other_file 325, not_visible 14, split 59. `history_defects.md` came out byte-identical
  to the file the profile agent read. `clean.py krita` started.
- 2026-12-03, set frozen: `clean.py krita` screened 8,229 of 48,899 drawn (commit, C++ file) pairs and kept 1,473
  of the 2,000 cell targets (large added-line bins ran short); `match_controls.py krita`: 1,000 defects matched,
  own cell 722, same type other bin 278, other type 0; date gap median 2,225 days, max 7,354; added lines median 18
  (defective) vs 15 (clean), AUC 0.563; types source 890, header 102, test 8 on both sides. items.jsonl 2,000 lines.
  sha256: items.jsonl 624e9114...e6bb5c, defects.jsonl 217d9639...aef2, history.jsonl 425fb7ee...a8b5,
  clean_matched.jsonl 4574e9da...3c6b.
- 2026-12-03: full hashes of the frozen files in `FROZEN.sha256` (check with `sha256sum -c FROZEN.sha256`).
- 2026-12-03: Krita clone deleted (7.7 GB; set frozen, judges done; the Jev run reads only the frozen items and context).
- 2026-12-03: `run_jev.py krita` done: 5,829 jobs (2,000 PANEL3 reviews, 1,829 OLD and 2,000 REV readings), 0 errors, 37.1M input tokens (about $1.56). Not scored yet: `score.py` runs once all three projects are done.
