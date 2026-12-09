# Compiler diagnostics as input for Jev (development)

Written 2026-11-18 before any compile of this folder. Teymur's rule since 2026-11-18 is "No, Jev only": no second
model as a seat. A compiler's output that Jev reads keeps Jev the only reader (section 4, kind 1 of
`../jev-headroom/README.md`); a compiler as a separate voter was not asked and is not built here.

## Why

`../jev-headroom/misses.log`: build breaks (by the judges' wording) are 157 of RocksDB's 400 test defects, and 50
of PANEL3's 98 misses there (DuckDB 21 of 91, PPSSPP 13 of 115). The confident misses include errors any compiler
reports (a missing template argument, a type that does not exist, `"text" + ex.what()`). Jev reads the diff in one
pass and does not compile it; a compiler's diagnostics are information it does not have, and their errors are not
Jev's.

## Step 1: feasibility probe (`probe_compile.py`), no Jev call

Can GCC on this machine (MSYS2 ucrt64 g++ 13.2) see build breaks at historical RocksDB commits, and how often does
it flag a clean change? RocksDB first: it has the most build breaks, and the record names its flags.

- **Items** (seeded, random.Random(18) on the sorted ids): 12 build-break defects PANEL3 misses, 12 build-break
  defects PANEL3 catches, 12 other defects, 12 clean changes, from `../rdb-set/items.jsonl` (build-break wording
  and PANEL3's decisions as in `../jev-headroom/misses.py`).
- **Checkout:** a blobless clone of github.com/facebook/rocksdb in `C:\workdir\warf\repos\rocksdb`, one worktree,
  `git checkout -f` of the commit's parent, then of the commit.
- **Compile:** the changed file alone, `g++ -std=c++17 -fsyntax-only` (a header as `-x c++`), RocksDB's warning
  flags `-W -Wextra -Wall -Wsign-compare -Wshadow -Wno-unused-parameter -Wunused-variable -Woverloaded-virtual
  -Wnon-virtual-dtor -Wno-missing-field-initializers`, defines `-DROCKSDB_PLATFORM_POSIX -DROCKSDB_LIB_IO_POSIX
  -DOS_LINUX -DNDEBUG`, includes `-I. -Iinclude` and the tree's `third-party/gtest-*/fused-src`; a system header
  MinGW lacks is replaced by an empty stub (both versions alike), up to 30 stubs per compile; 120 s per compile.
- **New diagnostic on an added line:** a warning or error of the new version whose source line (stripped) is an
  added line of the change and whose (message without line numbers, source line) pair is not among the old
  version's diagnostics.
- **Measured:** per group, how many changes get at least one new diagnostic on an added line; how many compiles
  reached the changed lines (no fatal error before the first changed line); time per compile.

**Go rule (fixed now):** the full lever (all 800 RocksDB changes, the diagnostics put in a Jev seat's input, then
DuckDB and PPSSPP) is built only if at least 4 of the 12 missed build breaks (33%) get a new diagnostic and at
most 1 of the 12 clean changes does. Otherwise this folder ends with the probe.

## Result of step 1 (2026-11-18, `probe_compile.py`, `probe_compile.jsonl`, `probe_compile.log`)

| group (12 changes each) | new diagnostic on an added line | both compiles ran to the end |
|---|---|---|
| build breaks PANEL3 misses | 3 | 12 |
| build breaks PANEL3 catches | 6 | 12 |
| other defects | 0 | 12 |
| clean changes | 0 | 12 |

**Go rule: NO GO** (3 of 12 missed build breaks, 4 needed; 0 of 12 clean). The full lever is not built; this
folder ends with the probe. Compiles took about 1 s each; stubs were needed for 8 headers (endian.h, dlfcn.h,
linux/, sys/, gflags, jni.h and the generated JNI headers).

What the 24 build breaks show (judge sentences next to the diagnostics, read after the result):
- GCC 13 on MinGW sees the kinds Jev already sees: half of the caught breaks (a `%lu` format mismatch, a missing
  semicolon, an NDEBUG-only unused variable, an undeclared member), but only one missed break for its own reason
  (`metadata.h`: -Wshadow in a new public header).
- The missed breaks are mostly other configurations: a 32-bit `off_t`, MSVC's uint64-to-double warning, a
  size_t-to-uint32 narrowing (clang/MSVC), `%llu` for uint64_t (Linux, where it is `unsigned long`), GCC 4.7's
  looser throw specifier, a template defined only in an internal header (a link-time break), a private field
  unused (clang).
- Three flaws of the probe's rule, found after the result: (a) a new header compiled alone always gets "#pragma
  once in main file", counted as a hit (2 of the 3 missed-break hits list it first; `metadata.h` also has the
  real -Wshadow hits); (b) a sign-compare inside `ASSERT_EQ` is reported in gtest's header, with "required from
  here" pointing at the test line, so the rule cannot see it (3 of the 12 missed breaks are of this kind); (c) an
  empty stub for `jni.h` makes every new JNI line an error (the two JNI hits among the caught breaks are this).
  Fixing all three would plausibly give 4 of 12 (metadata.h and the three ASSERT_EQ sign-compares).
- Even so the lever is small: about a third of RocksDB's 50 missed build breaks, about +2 points there if no
  clean change is flagged, and under +1 on DuckDB (21) and PPSSPP (13), where build breaks are fewer. That is
  below what a fresh project can detect, and building it needs a compile environment per project. Not pursued.
- In real use, a CI build log already covers the project's own platforms; giving Jev its diagnostics on the
  changed lines would be cheap there, but such breaks also fail the CI itself.

The RocksDB clone (`C:\workdir\warf\repos\rocksdb`, worktree `rocksdb-wt`, stubs `rocksdb-stubs`) is kept while
`../jev-combined/` needs it, then deleted.

- 2026-11-18: the clone, its worktree and the stubs were deleted after `../jev-combined/`'s run.

## Out of scope since 2026-11-19

Asked through the WaRF session whether tools may be used, as voters or as Jev's input, Teymur answered: "No, in
case of a normal review with Claude and Jev tools are not assumed, so it would be an unfair compariosn". This
probe ran before that answer; its no-go result stands for the record, and no compiler, build, test run or static
analyser is used in later work.
