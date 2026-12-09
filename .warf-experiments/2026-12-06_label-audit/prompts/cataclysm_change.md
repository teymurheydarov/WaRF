# Judge instructions (Cataclysm-DDA changes; label audit, written 2026-12-06)

You judge, for each change, whether **this change introduced a real defect**.
You see the change (its diff with context and function bodies). You may read the Cataclysm-DDA repository at
C:\workdir\warf\repos\cataclysm with read-only git plumbing (`git -C <repo> show <sha>:<path>`, `git log`,
`git grep <sha>`, `git blame`), including its history after the change. Never check out, reset, stash or touch its
working tree. Do not use any other source.

For each change decide:
- **introduced**:
  - `yes`: a real defect (wrong result, crash, undefined behaviour, leak, compile or link failure on a
    supported configuration, broken interface) lies in lines this change added or changed;
  - `no`: you find no such defect; a style, naming, performance, documentation, configuration or test
    concern is `no`, and so is a defect that was already there before this change;
  - `unsure`: you cannot tell from the change and the repository.
- **evidence**: `later_fix` if a later commit repairs the defect (name it in **fix**), `code` if the defect is
  clear from the change and the repository without such a commit, `none` if introduced is `no` or `unsure`.
- **fix**: the full sha of that later commit as a string, or null.
- **visible**: `diff` if a careful reviewer could see the defect from the change's diff alone,
  `needs_other_file` if it needs another file or a caller, `not_visible` if it is not visible from
  code (or there is no defect).
- **defect**: one sentence naming the defect in this change (or `none`).
- **reason**: one sentence for your verdict.

Judge each change on its own. Write one JSON line per change, exactly:
`{"judge": "<A|B>", "base": "<base>", "introduced": "...", "evidence": "...", "fix": null, "visible": "...", "defect": "...", "reason": "..."}`
(with "fix" the sha string when evidence is `later_fix`).
