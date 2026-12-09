# Blender set of the large test

The preregistration, the arms and the analysis are in `../big-test/README.md`; this file holds only this set's
status, written as it is built. Mining: `../big-test/mine.py candidates blender`; judging files from `../pp-set/` by
`../big-test/make_project.py`.

## Status

- 2026-11-19: mining started (`candidates_stream.jsonl`, `run_build.log`); context agent started; judge A started.
- 2026-11-19: `blender_context.md` written by the context agent (790 characters, 6 lines; it read only build, CI,
  assert, logging and test files at origin/main). Two facts checked by hand: `-Werror=return-type` (CMakeLists.txt
  lines 1968, 2031, 2154) and unity builds (`WITH_UNITY_BUILD`, `blender_set_target_unity_build` in
  build_files/cmake/macros.cmake). The agent named its unsure claims (macOS arm64 only; clang-cl on Windows; which
  tests CI runs); the text stands as written.
- 2026-11-19: mining stopped at 386 candidates (empty commit subject in build_rdb's `info()`); restarted with
  `info_robust` and the batched blame, the 386 kept as `candidates_prefix.jsonl` (`run_build_v1.log`).
- 2026-11-19: the crash reproduced before the restart was trusted: build_rdb's `info()` raises the same `ValueError:
  not enough values to unpack (expected 2, got 1)` on 2243ab5 (2012-11-13), one of Blender's 30 commits with an
  empty subject; `info_robust` gives ('2012-11-13', '') there and the same answer as `info()` on all 386 old
  candidates' commits. The restarted miner's stream (395 when checked) starts with exactly the 386 old candidates
  (`candidates_prefix.jsonl`), so the fix changed no accepted candidate.
- 2026-11-19: history fixed by `write_history.py` (`history_defects.md`): the first 40 confirmed defects lie within the
  first 88 candidates (judge A had judged 200, judge B 80; 78 confirmed). The profile agent started on it.
- 2026-11-19: mining done: 4,000 candidates from 40,935 of the fixes (`build.log`, `candidates.jsonl`, identical to the
  stream, whose first 386 are `candidates_prefix.jsonl`).
- 2026-11-19: `defect_profile.md` written by the profile agent (1,279 characters, six kinds covering the 40: mismatch
  with related code 9, compile failures 7, unguarded edge values 7, wrong condition or name 7, buffer size or index 5,
  lifetime and ordering 5).
- 2026-11-19 (evening): the 5-hour usage limit stopped eight judges (Blender A_05 and A_06); resumed each by its own agent
  on 2026-11-20 after the reset (A_06 had written 10 valid lines and keeps them). Checks agent started.
- 2026-11-20: `checks.md` written by the checks agent (seven questions of 38 to 43 words, the profile's order; the
  most frequent kind split into two questions). `panel.py` loads: PANEL3 = BOUNDARY (jev-1.13), LOCATE and CHECKLIST
  (jev-1.14, seven checks).
- 2026-11-20: judge A of A_06 (20 of 40 yes; its first 10 lines from before the usage limit kept) read "lies in lines
  this change added or changed" per file, not per commit, and said so for three header candidates (ad310b5, 1edebb7,
  9827a3e) whose defect sits in another file of the same commit. Other judges have read it per commit. The prompt is
  fixed and allows both readings; a candidate counts only where both judges say yes, so the stricter reading can
  only drop defects.
- 2026-11-22: judges back to max effort (`../big-test/README.md`); xhigh verdicts and withdrawn B inputs moved to
  `xhigh/` (`xhigh/MOVED.txt`), those batches judged again at max.
- 2026-11-23: judge B of B_07 (38 of 40 confirmed) also ran one `git status` on the clone; it reported 20,968 staged deletions,
  which is the state of the clone as made (no checkout: an empty working tree, read through `git show`). Nothing changed.
- 2026-11-24: judge A of A_23 (17 yes, 22 no, 1 unsure) reported that its line for 2c5531c says visible "diff" where
  it meant "not_visible" (valid C++ that one compiler rejected). The visible field is not used by the preregistered
  analysis; the line is left as written.
- 2026-12-02: judge B of B_17 (37 of 40 confirmed, 2 no, 1 unsure) also looked at `git status` on the clone and saw
  the same 20,968 staged deletions as noted on 2026-11-23 (no checkout); it changed nothing.
- 2026-12-03: judge A of A_49 (22 of 40 yes) once wrote lines of a Blender diff to a temporary file outside the
  experiment (/tmp/ignore_none) and deleted it at once (checked gone). The copy held only what git show prints; the
  verdicts are kept.
- 2026-12-03: judge B of B_24 (40 of 40 confirmed) also looked at `git status` on the clone and saw the staged
  deletions noted on 2026-11-23 (no index, no checkout); it changed nothing.
- 2026-12-03: judge A of A_52 (15 of 40 yes) ran one `git status --porcelain` at the end; it showed the same staged
  deletions. Nothing changed.
- 2026-12-03: judging done: 1,059 confirmed by both judges (B_26 38 of 40, B_27 11 of 11); every A "yes" has a B
  verdict. `select_defects.py`: 4,000 candidates (1,840 not judged), history 40, test 1,000, beyond 19; test defects'
  visibility diff 522, needs_other_file 409, not_visible 11, split 58. `history_defects.md` came out byte-identical
  to the file the profile agent read. `clean.py blender` started.
- 2026-12-04, set frozen: `clean.py blender` (18.5 hours wall clock, 12.5 of them with the PC asleep, 00:40 to 13:11) screened 19,343 of 104,169 drawn (commit, C++ file)
  pairs (pool exhausted); it kept 1,255 of the 2,000 cell targets (large added-line bins ran short: source 19+ 156/166, 28+ 66/170,
  41+ 36/138, 61+ 10/156, 91+ 5/112, 136+ 0/74, 201+ 0/104; header 19+ and up 24 of 122). `match_controls.py
  blender`: 1,000 defects matched, own cell 544, same type other bin 456, other type 0; date gap median 658 days, max
  7,043; added lines median 21 (defective) vs 12 (clean), AUC 0.633; types source 802, header 192, test 6 on both
  sides. items.jsonl 2,000 lines. sha256: items.jsonl b2be095e...6c14, defects.jsonl 642c7866...141e, history.jsonl
  e0e3dccd...14b5, clean_matched.jsonl 8a1c62be...8c89, history_defects.md fd8fe3fa...12e2; full hashes in
  `FROZEN.sha256` (check with `sha256sum -c FROZEN.sha256`).
- 2026-12-04: Blender clone deleted (1.4 GB; set frozen, judges done; the Jev run reads only the frozen items and
  context).
- 2026-12-04: `run_jev.py blender` done: 5,883 jobs (2,000 PANEL3 reviews, 1,883 OLD and 2,000 REV readings), 0
  errors, 38.6M input tokens (about $1.62). Not scored yet: `score.py` runs once all three projects are done.
