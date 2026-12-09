# Cataclysm-DDA set of the large test

The preregistration, the arms and the analysis are in `../big-test/README.md`; this file holds only this set's
status, written as it is built. Mining: `../big-test/mine.py candidates cataclysm`; judging files from `../pp-set/` by
`../big-test/make_project.py`.

## Status

- 2026-11-19: mining started (`candidates_stream.jsonl`, `run_build.log`); context agent started; judge A started.
- 2026-11-19: `cataclysm_context.md` written by the context agent (798 characters, 6 lines; build, CI, assert, debug
  and test files at origin/master only). Two facts checked by hand: `-Werror -Wall -Wextra` and `-Wsuggest-override`
  (Makefile lines 104, 115); `cata_assert` not evaluated under NDEBUG (src/cata_assert.h). The agent noted that the
  repository's `.github/copilot-instructions.md` tells AI assistants to refuse writing C, C++ or JSON code; it
  treated that text as data, as the brief says (the judges' brief says the same of all repository text).
- 2026-11-19: mining done: 3,614 candidates from all 12,478 fixes (the fixes ran out before 4,000; `build.log`,
  `candidates.jsonl`, identical to the stream).
- 2026-11-19 (evening): the 5-hour usage limit stopped eight judges (Cataclysm-DDA A_04, A_06, A_07, none with a file
  yet); resumed each by its own agent on 2026-11-20 after the reset.
- 2026-11-20: judge A of A_04 (17 of 40 yes) reported reading the repository beyond the four git commands of its brief:
  `git archive` of two commits' data/json and data/mods into its own scratchpad (deleted afterwards), to check item
  JSON for two candidates. Read-only, the repository unchanged, no other file under .warf-experiments; its verdicts
  are kept.
- 2026-11-20: history fixed by `write_history.py` (`history_defects.md`): the first 40 confirmed defects lie within the
  first 86 candidates (judge B had judged 80 of judge A's yes verdicts, 77 confirmed). The profile agent started on it.
- 2026-11-20: `defect_profile.md` written by the profile agent (1,288 characters, six kinds covering the 40: build
  breaks 9, inverted logic 8, wrong callee or data assumptions 7, arithmetic and units 6, bookkeeping 5, order and
  lifetime 5); the checks agent started on it.
- 2026-11-21: `checks.md` written by the checks agent (resumed after the usage limit; seven questions of up to 41
  words, the profile's order; build breaks split into general and compiler-specific). `panel.py` loads: PANEL3 =
  BOUNDARY (jev-1.13), LOCATE and CHECKLIST (jev-1.14, seven checks).
- 2026-11-22: judges back to max effort (`../big-test/README.md`); xhigh verdicts and withdrawn B inputs moved to
  `xhigh/` (`xhigh/MOVED.txt`), those batches judged again at max.
- 2026-12-02: judge A of A_39 (14 of 40 yes; resumed after the usage limit) also listed the file names in
  big-cataclysm/; it opened nothing there besides its prompt, its batch and its own output. File names carry no
  verdicts, so the verdicts are kept.
- 2026-12-02: judge A of A_40 (21 yes, 18 no, 1 unsure) once wrote `git show 602d885^:src/game.cpp` to a temporary
  file outside the experiment (/tmp/g_parent.cpp), deleted it at once (checked gone) and went on with git blame. The
  copy held only what git show prints; the verdicts are kept.
- 2026-12-03: judge B of B_24 (40 of 40 confirmed) once wrote a `git show` extract of terrain.json to a temporary
  file outside the experiment (/tmp/terrain_7fb.json), deleted it at once (checked gone), and listed the judgements
  folder to see whether its output existed. Neither carries other judges' verdicts; the verdicts are kept.
- 2026-12-03: with 998 confirmed and 42 to go, B_26 takes the 36 A-yes candidates then ready (all from finished A
  batches, b_guard) instead of waiting for A_53 to fill 40; the last B batch takes only what is still needed, since
  judging stops at 1,040 confirmed.
- 2026-12-03: judge A of A_53 (21 of 40 yes) listed the file names in big-cataclysm/ to see that the judgements folder
  existed; it opened nothing else there. The verdicts are kept. B_27 takes 12 of the 21 A-yes candidates then ready,
  enough for the last few confirmations B_26 (36 cases) may leave.
- 2026-12-03: judging done: 1,054 confirmed by both judges (B_27 11 of 12, B_28 9 of 9); every A "yes" has a B
  verdict. Judge B of B_28 once wrote `git show` of player.cpp at 5bc9449^ to /tmp/p_before.cpp and deleted it at
  once (checked gone); verdicts kept. `select_defects.py`: 3,614 candidates (1,454 not judged), history 40, test
  1,000, beyond 14; test defects' visibility diff 639, needs_other_file 312, not_visible 3, split 46.
  `history_defects.md` came out byte-identical to the file the profile agent read.
- 2026-12-04, set frozen: `clean.py cataclysm` (21.5 hours wall clock, 12.5 of them with the PC asleep, 00:40 to
  13:11) screened 22,093 of 89,242 drawn (commit, C++ file) pairs (pool exhausted); it kept 1,412 of the 2,000 cell
  targets (bins from 13 added lines up ran short: source 13+ 215/234, 19+ 122/224, 28+ 74/184, 41+ 22/166, 61+
  11/134, 91+ 2/50, 136+ 3/22, 201+ 0/18; header 91+ 3/6, 201+ 0/2). `match_controls.py cataclysm`: 1,000 defects
  matched, own cell 707, same type other bin 293, other type 0; date gap median 1,774 days, max 4,716; added lines
  median 14 (defective) vs 12 (clean), AUC 0.573; types source 956, header 40, test 4 on both sides. items.jsonl
  2,000 lines. sha256: items.jsonl 84da10f9...56ba, defects.jsonl d061cfa2...67db, history.jsonl 060fc077...456b,
  clean_matched.jsonl 26ee6493...168c, history_defects.md c64ff9b7...c226; full hashes in `FROZEN.sha256` (check
  with `sha256sum -c FROZEN.sha256`).
- 2026-12-04: Cataclysm-DDA clone deleted (12 GB; set frozen, judges done; the Jev run reads only the frozen items
  and context).
- 2026-12-04: `run_jev.py cataclysm` done: 5,973 jobs (2,000 PANEL3 reviews, 1,973 OLD and 2,000 REV readings), 0
  errors, 33.5M input tokens (about $1.41).
