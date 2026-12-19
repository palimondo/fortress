# Climb batch 42b, rung M1: the skeptic's check

- rung: M1, `rung-tests-move-compiler`, branch `wip/rung-tests-move-compiler`
- head judged: `b99438db73` (the worker's last commit); head after: this file's commit, after the correction `e60ef8c9e2`
- launches: one; no earlier skeptic's commit or file on the branch
- verdict: **approved**, with one correction of `record.md` and no contested fix

## What I checked

1. **The stages.** `git diff --name-only 2350a5d511...b99438db73` lists only `ProjectFortress/compiler_tests/` and `ProjectFortress/one_library_tests/` (383 renames) and the rung's two files under `explorations/`: no path outside the folders that the stages ignore, so STAGE_BLIND stands, neither stage ran and none was owed; the report declares no table.
2. **The goal and its test.** No Fortress program observes a move: every moved file's text is unchanged but seven `STATIC_TESTS_DIR` lines (`git diff -M 2350a5d511 b99438db73 -- ProjectFortress | grep -E '^[-+][^-+]'` prints only those seven pairs), so no test comes first (the section; P-102's history). What the report says shows the goal met does show it: the worker's run before the move (transcript call `M9axLx`, started 07:51:55, the move's `git mv` at 08:04:34, call `JRNUnL`) ran 178 test files at their old place under the one library, and the final 169 are a subset of them (`comm -13` of the run's header list against the 169 renamed `.test` files prints nothing). Its log, `tmp/rung-tests-move-compiler/junit-before.txt`: 'Time: 598.84', 'OK (522 tests)', 'EXIT=0'; 510 result lines, none failing; the one `StackOverflowError` is `ForkedArgumentsStackOverflowCompiled`'s, which its keys expect (`run_err_contains=StackOverflowError`).
3. **The diff.** 383 renames from `compiler_tests/` to `one_library_tests/` under their own names (the two name lists from `git diff -M ... | grep '^rename from'` and `'^rename to'` are equal), 376 at 100 % and seven test files whose `STATIC_TESTS_DIR` line names `one_library_tests`; no other key of the 169 names a folder (`grep 'compiler_tests\|STATIC_TESTS_DIR\|FORTRESS_AUTOHOME'` over the moved files prints the seven lines only). `git show --stat 4c6b28a338`: '383 files changed, 7 insertions(+), 7 deletions(-)'. The build is the base's: `ProjectFortress/build/.../Shell.class` and `FileTests.class` equal the base build's by `cmp`.
4. **The list, by the worker's script and by my own checks.** `python3 tmp/rung-tests-move-compiler/movelist.py <base extract> <out> file live . 2350a5d511` gives 'moving: 169 test files, 383 files in all (214 programs and helpers)', its lists equal to the moved files; the extract equals the base (`git show 2350a5d511:<f> | cmp` of FACTS, the ledger, the workflow script and probe X's class table; 2,663 entries in `compiler_tests/` on both). My own checks, each written apart from the script:
   - clause 1: of the 184 programs that the moved `tests=` lines name, 138 are in `probe-x/classes-b8fccfd90d.tsv`, every one class (f); no moved helper is classed; no moved file changed between `b8fccfd90d` and the base (`git diff --name-status b8fccfd90d 2350a5d511 -- ProjectFortress/compiler_tests`, 57 names, none moved);
   - clause 2: none of run 1's 47 paths (`git diff --name-status cc98657cc4 a2c2e06c74` over the three folders) is moved; no moved stem is named in `CLIMB-BATCH-42.md` or the workflow script (`grep -nwF` of each stem, `api` and `parse` read by hand: only generic words);
   - clause 3 and clause 9: a whole-word grep of the eleven operator names, a search of the eight glyphs, and a grep of the seven prelude names over the 383 moved files print nothing;
   - clause 4: no moved stem is in `ATOMIC_COMPILER` or `ATOMIC_OTHER` (`climb-batch-workflow.js:1658`, `:1660`, the same on `main` at `a87e3c3c7f`);
   - clause 6: no moved `.fss` or `.fsi` imports, exports or comprises a stem that stays in `compiler_tests/`; of the files that stay in any test folder, only `compiler_tests/Compiled5.ax.A1.fss` imports a moved one, a team file that no `.test` names (the report's decision 5); every moved run-only test has its link partner moved (`ExpectedTypeChoice`, `ExpectedTypeFnChoice`, `InferResultOnlyCoerced`; `Compiled9.CompiledCoercions` builds its own);
   - clause 7: no moved file or stem is in `one_library_tests/`, `other_compiler_tests/`, `library_tests/` or `test_library/` at the base, and none is a stem of `Library/` or `ProjectFortress/LibraryBuiltin/`;
   - clause 8: no moved file holds `XXX` in its name.
5. **The counts.** `python3 tmp/rung-tests-move-compiler/junitcount.py` over the 169 moved `.test` files: 463, by `FileTests.standardCompilerTests`' rule (`ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:1202-1227`, one case a program for each command present and one for `run`); `compiler_tests/` holds 1,056 `.test` files after the move, `one_library_tests/` 324 (155 at the base, `git ls-tree`); the last gate's 2,146 and 250 (`explorations/compile-ladder/climb-batch-42/gate/summary.txt:2`, `:73`; the gate repair kept the onelibrary count) become 1,683 and 713. The 110 team files among the moved are those of `git ls-tree a874948ac`, the team's last commit (2012-08-31).
6. **Where the files go, and how the track runs them.** `OneLibraryJUTest.java:44` names `OneLibraryComponents.test` first and shuffles the rest (`FileTests.java:1007`, `:1035`), as `CompilerJUTest` shuffles `compiler_tests/`, so the moved tests already run in an unknown order today; the compile and link tests run before the run tests in either track. No unit test or tool reads a moved file by path: `grep -rn 'compiler_tests\|one_library_tests'` over `ProjectFortress/src` finds only the three tracks' classes.
7. **The ledger and the record.** `ledger.py find --open --all --cites` of each of the 383 files at either folder prints no row; `ledger.py landing-check 2350a5d511`: 'ledger.py landing-check: 2350a5d51..HEAD: no finding'; the 27 rows that name a moved test by its bare name are the report's list. F-496's 15 of 40 are `plan-41/probes/prelude-harvest/sample.txt`'s names that moved. The five provenance lines hold: `grep -rn one_library_tests Specification` prints nothing; the eleven `compiler_tests/` paths of `Specification/appendices/changes.tex` (its only eleven) are none of the moved; `OneLibraryJUTest.java:44` is the precedent line; `one_library_tests/api.test:11` is a rewritten key.
8. **Competing declarations, failure modes.** The rung adds no name; no moved component or api name is declared by another file of `one_library_tests/` (the 145 declared names against those of the 155 files that were there). No loud failure becomes a quiet value: no line of a program changes.

## My programs: the reserved points, base against head

Each reserved point, one program on the base's code (the batch's old-code tool) and on the rung's (the worktree), whatever the report says. Base side: `FORTRESS_LIBRARY=one /home/user/fortress-base42b/explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base42b tmp/rung-tests-move-compiler/skeptic/old-caches-one ...`, the one library's fourteen first compiled into that empty private folder by `junit one_library_tests/OneLibraryComponents.test` ('OK (14 tests)', 'Time: 237.539'), then each program copied from `git show 2350a5d511:ProjectFortress/compiler_tests/<f>` into `tmp/rung-tests-move-compiler/skeptic/base-prog/`, its helpers compiled, the program compiled and run. Head side: the worktree's `bin/fortress` from `ProjectFortress/one_library_tests/`, the files at their new place, `FORTRESS_LIBRARY=one`, a private copy of the worker's `caches-one-before` holding only the fourteen library jars.

- **A listed test that fails at its old place under the one library (not reached):** four moved programs whose move carries a helper or a compound api, on both sides.

      base compile CoercionsApi exit=0 ... base run Compiled9.CompiledCoercions exit=0 / OK
      base run ExportAbstractGetterField exit=0 / PASS
      base run Compiled5.ax.A exit=0 / 1
      base run RecursiveApiTest3c exit=0 / pass
      head run Compiled9.CompiledCoercions exit=0 / OK
      head run ExportAbstractGetterField exit=0 / PASS
      head run Compiled5.ax.A exit=0 / 1
      head run RecursiveApiTest3c exit=0 / pass

  Then, at the new place on the head, through the harness and its keys, 25 moved test files in one JVM (the seven with a rewritten `STATIC_TESTS_DIR` line, `api.test`'s and `parse.test`'s commands, the four helper-carrying tests above, the three run-only tests with their link tests, the two `builtinPrimitive` programs, `ForkedArgumentsStackOverflowCompiled`, `NatExportChecker`, `VarargsExportMethod`, `Compiled12.inherit`, `Compiled5.Elif`, `Compiled5.seq`): `FORTRESS_CACHES=<that copy> FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh skeptic-new-place ProjectFortress/one_library_tests AsString.test ... VarargsExportMethod.test` at `b99438db73`, 2026-12-19T12:24:00Z:

      . api ProjectFortress/one_library_tests/Compiled5.as api Compiled5.as
      . build ProjectFortress/one_library_tests/Compiled9.CompiledCoercions  OK (time = 237ms)
      . run ProjectFortress/one_library_tests/Compiled5.ax.A (1079ms) 1
      Time: 48.719
      OK (53 tests)

- **A test that stays because a helper of its is shared with a test that stays (reached, nine):** `CrossComponentDispatchArity`, whose `CrossDispTupC` and `CrossDispTupD` the staying `XXXCrossComponentDispatchTupleParam` uses, under the prelude, its track's library, on both sides (base: the tool with its default private folder, the four files copied from the base; head: the worktree's `compiler_tests/`, a private copy of its `default_repository/caches`):

      base compile CrossComponentDispatchArity exit=0 / base run exit=0 / REACHED / PASS
      head compile CrossComponentDispatchArity exit=0 / head run exit=0 / REACHED / PASS

No construct of the language is touched, so walk has no differential here (walk runs no compiled test), and no state is written: no run at one and four threads is owed.

## Where I differ from the report

**Clause 5 and a list that a `compiler_tests/` path heads.** Decision 1 counts a line as naming a file where its own token holds the name with an extension, or the path `compiler_tests/X`. Twenty-eight FACTS lines write a list whose first item carries the folder and whose later items are bare names, as F-38's 'Gated by `compiler_tests/NatRtDisp`, `NatRtDispSize` and `NatRtDispTrait`' (`explorations/coordinator/FACTS.md:95`), and three rows' notes do the same (rows 19, 322 and 340, `explorations/fortress-gap-ledger.md:122`, `:1243`, `:1245`), as does `.claude/skills/fortress-repo/references/sources.md:1422`: 45 of the moved tests are named so. Read with the heading's folder carried to the list (`tmp/rung-tests-move-compiler/skeptic/movelist-dist.py`, the worker's script with that one rule added), the rule moves 123 test files, clause 5 failing first 658. I did not move the 46 back. The rule's author counted "about 560" that a line of the record or the skills names (`explorations/coordinator/CLIMB-BATCH-42.md:1523`, M1's section), the decision 1 reading's figure exactly and not the carried reading's; a bare name still finds its test by name, in a corpus where clause 7 keeps names unique; and the citation is repointed at the landing, which edits FACTS for F-522 and F-496 already. So one answer remains, and the fix is the record's: my correction `e60ef8c9e2` names in `record.md` each FACTS line, ledger line and skill line whose heading now misplaces a moved test, for the landing, and narrows `record.md`'s sentence that no row's notes name a moved file by its folder.

Decisions 2 to 7 I check and agree with: decision 2 keeps out eight tests that pass, more than the clause's letter keeps, on the clause's own ground ("No citation breaks") for texts that describe the tree now and that no rung edits; decision 6's rewritten keys change nothing that the harness reads; decision 7's run covers the 169.

## The drift check

The diff adds or widens no decision site of the five kinds: it moves test files and rewrites seven test keys, and changes no representation, mangled name, dispatch arm, class loader rewrite or `builtinPrimitive` binding. No site, so no search follows.

## The curator's three criteria

- **Speed.** No compiler or run-time code changes. The onelibrary track gains 463 JUnit cases and the compiler track loses them; the run before the move took 598.84 s for 522 cases with the library's compiles at `-Xmx4g`. The track's JVM runs at 768 MB (`build.xml:1258`, `junitMem`, `:150`); probe X's `track.sh:21` ran the compiler track's 2,114 tests under the one library in one 768 MB JVM, so the heap holds a thousand one-library compiles; the gate's onelibrary track is the check.
- **Smallest change.** Yes: `git mv` of what the rule lists and seven one-line key rewrites, nothing else in the tree.
- **Correct.** Yes, by checks 2 to 6 and the programs above; the moved tests pass at their new place, and nothing that stays reads a moved file but the dead `Compiled5.ax.A1.fss`.

## Fixes

1. `e60ef8c9e2`, a correction of `record.md`: the FACTS lines, ledger notes and skill line whose `compiler_tests/` heading now covers moved tests, named for the landing; the ledger sentence narrowed to decision 1's reading. Settled by clause 5's ground, "No citation breaks" (`explorations/coordinator/CLIMB-BATCH-42.md:880`), and the skill's rule that a citation in a text describing the tree now is repointed (`.claude/skills/fortress-repo/references/records.md:123`). No program observes it; the lines' list is `tmp/rung-tests-move-compiler/skeptic/headed-lists.txt`, made by a scan of clause 5's files, and each line was read by hand.

No defect of the change; no trim; no contested fix; no suite run, since no fix of mine is code.

## Verdict

**approved.** The move is the rule's under decision 1's reading of clause 5, every moved test passed under the one library at its old place before the move, and the moved tests that I ran pass at their new place with the base's results.
