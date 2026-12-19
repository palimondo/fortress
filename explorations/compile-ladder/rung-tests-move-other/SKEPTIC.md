# Climb batch 42b, rung M2 (rung-tests-move-other): the skeptic's check

Head judged: `ac4578d7e5` (the worker's last commit). Head after my commits: the commit of this file, after `21a71cb5a8`. One launch of this role worked the rung; no earlier `SKEPTIC.md` was on the branch.

## What I checked

1. **The stages.** The report declares no table and says neither stage ran. `git diff --name-only 2350a5d511...HEAD` lists paths under `ProjectFortress/other_compiler_tests/`, `library_tests/`, `compiler_tests/`, `one_library_tests/` and `explorations/` only (the brief's filter prints nothing outside them), so STAGE_BLIND stands and no stage was owed; none ran after my fixes either, which change test placement and prose only.
2. **The goal and its test.** No Fortress program can observe a move, so no test comes first (the batch record's section 3, "A pure consolidation, a rename, a moved test or a property of the build takes no test written first", `explorations/coordinator/CLIMB-BATCH-42.md:856`). What the report says shows the goal met does: the before run of the listed tests at their old place, `OK (199 tests)` (`tmp/rung-tests-move-other/before-run.txt`, read: 36 compile, 80 link and 79 run lines), and each gap's and step 7's expected failure. In the worker's transcript each of the seven expected-failure runs (call ids ending `wqSqB8`, `w1bEPy`, `73NbzS`, `TBHL3R`, `1d6szT`, `ZGL5vp`, `x4LwWL`) echoes its `Expected failure:` line before the `junit.sh` command, and each log ends as the line says (`Saw expected failure` or `OK Saw expected exception`, `OK (15 tests)` or `OK (16 tests)`; R-1482's attempt `Tests run: 16, Failures: 1`, as its line foresaw). The first `XXX` test, R-343's, was turned red on a deliberate fix (`gap343-fix.txt`: 'Saw wrong failure. link', `Tests run: 15, Failures: 1`) and the three files restored (`git diff 2350a5d511 -- ProjectFortress/compiler_tests/ExportVarRungX*` is empty).
3. **The diff**, file by file: 113 renames with no line changed, one rename (`RR64FunctionsRungF.fss` to `XXXRR64FunctionsRungF.fss`) with its `component` line only, three `.test` files rewritten at their keys, three new in-place `.test` files of one comment line and their keys, and 107 lines of `explorations/compile-ladder/gate/suite-compiled.tsv` from `prelude` to `one` (a script over the base's and the head's list: 107 lines changed, each `prelude` to `one` with its path and the rest unchanged, the header untouched; each of the 107 is `PASS` in `tmp/rung-tests-move-other/s7-out/verdicts.tsv`; the list holds 433 `one` and 3 `prelude`). One defect (finding 1).
4. **Where it belongs.** `one_library_tests/` is the folder that the onelibrary track runs under the one library; the in-place form follows `ProjectFortress/one_library_tests/OneLibraryComponents.test:2`, and the keys the folder's precedents (`compiler_tests/XXXFunctionContractCodeGeneration.test:3`, `compiler_tests/XXXExportVarRungXLinked.test:3`). The harness checks `compile_exception_contains` against the exception's whole text (`ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:351-367`, `testFailed` with `ex.toString()`), so R-701's green `OK Saw expected exception` meets its key, though the log prints only the first line. Decision 1 (`ExportVarRungX` held in place) is right: `ExportVarRungX.fss:4` imports only `ExportVarRungXApi`, which `XXXExportVarRungXFrozen.fss:4` imports too, and the compiled path looks an import up in the file's own folder first (`Shell.java:1186-1199`; `default_repository/configuration:44`), so the move's rule, clause 6, keeps it.
5. **The tests.** Each new `.test` file has one comment line that says what it checks, and no specification citation. Each key matches the failure that probe X quotes (`explorations/perf-probes/switchover-inventory/probe-x/REPORT.md:151-170`), and my own runs below reproduce the R-661 and R-343 failures on the base's code and the rung's.
6. **My programs** (below, "The reserved points").
7. **The homes.** R-343, R-1000, R-661, R-701, R-1277 and R-747 are held by gated one-library expected failures; R-1482 by its note, since the harness runs no program named by a path (`FileTests.java:552-555`; the worker's attempt). My runs measured no new defect.
8. **The ledger.** The nine whole new lines of `record.md` pass `ledger.py check --rows` (9 rows, 0 fail the template, after my correction); the two notes pass `ledger.py note N TEXT --check` (row 1277: 12 characters of the notes left; row 1482: 24). The open rows that cite the moved files: R-330 and R-514 only (my correction `21a71cb5a8` lists them in the report). `ledger.py landing-check 2350a5d511` on the branch now: rows 330, 514 and 73, whose reproducers name moved files and whose new lines `record.md` gives; at the worker's head it would also have flagged row 346, whose reproducer `record.md` did not route (finding 1; inferred from the check's rule, not run at that head).
9. **The report.** The five provenance lines were opened: probe X's `REPORT.md:70-81` and `:151-170`; `Specification/appendices/changes.tex:5767` names `library_tests/XXXRR32EqualityRungV.fss`, which stays, and no other specification or documentation file names a moved test (a grep of the moved stems); the precedents as cited; `FileTests.java:552-555` passes the `tests=` name to `fortress run`, `:278-283` demands PASS where no `run_out` check is given; the historical count, `git cat-file -e a874948ac:<path>`, now 109 of the 111 files moved from the two folders. No sentence of the specification is made false. The counts were wrong after finding 1 and are corrected (`95e2cc4b1b`).
10. **Competing names.** `XXXExportVarRungX`, `XXXOneLibraryFixedWidthOverflowRungB`, `XXXOneLibraryEmptyLoop`, `XXXRR64FunctionsRungF`, `XXXStridedRangeRungT` and `XXXVarargsContractUse` each name one file set (`git ls-files`), and nothing under `ProjectFortress/src`. Against rung M1's branch (`wip/rung-tests-move-compiler` at `b3e94dbd05`, 383 paths added to `one_library_tests/`) no file name is shared, and M1 moves none of the gap files. Rungs S, B and Z2 each add one line to step 7's list; a three-way `git merge-file` of each with this rung's list over the base's applies cleanly.
11. **The failure mode.** No loud failure becomes quiet: no code changed. Each moved expected failure is keyed on its gap's own words, so it cannot pass for another reason, except R-1000's run key, whose 'Could not load' follows from its link's failure, which its link key holds.
12. **The curator's three criteria**, below.

## Finding 1, a defect: two moved tests break a citation that clause 5 keeps

The move's rule, clause 5: "No line of `FACTS.md`, `POSITIONS.md`, the ledger, ... or the skills names its file, with or without its folder" (`explorations/coordinator/CLIMB-BATCH-42.md:880`). Two of the 31 moved test files fail it:

    $ grep -n -o -P '(?<![_\w])(other_compiler_tests|library_tests)/[A-Za-z0-9_.*]+' <clause 5's files>   (then each hit's stem against the moved files)
    HIT explorations/coordinator/FACTS.md:161:other_compiler_tests/Go1a.fss
    HIT explorations/fortress-gap-ledger.md:828:library_tests/IntConversionsRungW.test

F-265 (`FACTS.md:161`) writes "`ProjectFortress/other_compiler_tests/Go1a.fss`", a program of `Go.test`; row 346 (`fortress-gap-ledger.md:828`) has `ProjectFortress/library_tests/IntConversionsRungW.test` as its reproducer. The cause is in the list script (`REPORT.md`, appendix, `cites`): its pattern opens with `(?<![\w./-])`, which refuses a `/` before the folder, so a citation written from `ProjectFortress/` never matched, against the worker's own reading (decision 7 counts a token with its folder). With that one rule changed to `(?:(?<![\w./-])|(?<=ProjectFortress/))`, the script over the base's four folders (`git archive 2350a5d511`) moves exactly the worker's set less these two:

    == other_compiler_tests: 39 test files, 26 move
    kept, by each clause: {'1': 5, '3': 3, '4': 1, '5': 5, '7': 1, '9': 1}
    == library_tests: 23 test files, 3 move
    kept, by each clause: {'1': 10, '2': 3, '3': 3, '5': 15, '8': 2, '9': 8}
    Go.test	5:other_compiler_tests/Go1a.fss@explorations/coordinator/FACTS.md:161

**Fix `50af132a61`**, settled by clause 5 (`CLIMB-BATCH-42.md:880`): `Go.test` with `Go0a`, `Go0b`, `Go1a`, `Go1b`, `Go1c` and `GenObjClosure`, and `IntConversionsRungW.test` with its program, moved back by `git mv` to the folders they had on the base, byte for byte (`git diff 2350a5d511 --` on the nine paths prints nothing). No program can observe it, so no test: what shows it right is the grep above run again after the fix, which hits only the gap files that the section moves and `record.md` routes (`FACTS.md:297`, the ledger's `:898`, `:1049`, `:1314`, `:1340`), and the corrected script's list. The nine files are those that ran in the prelude tracks at the base, unchanged and in place, so no run is owed. The section's counts become 26 and 3 test files, 111 files; the JUnit tests by their keys (`junitcount.py` over each folder): `other_compiler_tests/` 105, `library_tests/` 71, `one_library_tests/` 428, `compiler_tests/` 2,101, so the four compiled tracks' sum still rises by 3, to 2,748.

## Corrections

- **`95e2cc4b1b`**: `REPORT.md` and `record.md` give the counts and lists after `50af132a61` (finding 1 of `record.md`, its "For the landing" lines for F-522 and F-496, its hand-over, the report's lists, counts, points to report and provenance), with the corrected clause 5 output. R-701's new line writes `WhereBound*Compiled` without `compiler_tests/`: rung M1 moves four of those seven tests into `one_library_tests/` (`WhereBoundBesideUnboundedCompiled`, `WhereBoundMethodCompiled`, `WhereBoundObjectCompiled`, `WhereBoundTraitMethodCompiled`, at `b3e94dbd05`), and the line describes the tree after the gather, which applies M1 first; settled by the skill's rule that a citation in a text that describes the tree now is repointed (`.claude/skills/fortress-repo/references/records.md:123`). The line still passes the template.
- **`21a71cb5a8`**: the report lists the open rows that cite the files the rung moves, as fork X3 asks (`CLIMB-BATCH-42.md:822`): R-330 and R-514, both rewritten by `record.md`, both staying open.

## The reserved points: one program each, the base's code against the rung's

Base side: `FORTRESS_LIBRARY=one /home/user/fortress-base42b/explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base42b tmp/rung-tests-move-other/skeptic/old-caches-one ...`, the private folder first filled with the one library's fourteen by `junit /home/user/fortress-base42b/ProjectFortress/one_library_tests/OneLibraryComponents.test` ('OK (14 tests)', 'Time: 267.085'), each program copied from `git show 2350a5d511:<path>` into `tmp/rung-tests-move-other/skeptic/base-prog/`. Rung side: the worktree's `bin/fortress`, `FORTRESS_LIBRARY=one`, a private folder filled the same way from the worktree ('OK (14 tests)', 'Time: 273.485'), each program at its new place. Each command under `timeout -k 5 120` (`tmp/rung-tests-move-other/skeptic/rp.sh`, output `rp-out.txt`), at 2026-12-19T12:45Z:

- **A listed test that fails at its old place under the one library: not reached.** `Funmet` (`Funmet0` with its helpers `Funmet1` and `Funmet2`, api and component each), whose key is `run_out_WImatches=2 3`:

      -- base: link Funmet0.fss / exit=0 ; -- base: run Funmet0 / 2 / 3 / exit=0
      -- head (one_library_tests): link Funmet0.fss / exit=0 ; run Funmet0 / 2 / 3 / exit=0

- **A gap whose one-library failure is not the one probe X quotes: not reached.** R-661 and R-343:

      -- base: compile XXXStridedRangeRungT.fss / ... is not applicable to an argument of type Range[\ZZ32\]. / File XXXStridedRangeRungT.fss has 1 error. / exit=255
      -- head (one_library_tests): compile XXXStridedRangeRungT.fss / (the same lines) / exit=255
      -- base: link ExportVarRungX.fss / Variable 'shared' not found. (three times) / File ExportVarRungX.fss has 3 errors. / exit=255
      -- head (one_library_tests): link ../compiler_tests/ExportVarRungX.fss / (the same three) / exit=255

- **A program of step 7's 107 that fails under the one library: not reached.** `tests/GenericBesidePlainTwoBounds.fss`, the one that run 1's rung U changed:

      -- base: compile GenericBesidePlainTwoBounds.fss / exit=0 ; run / PASS / exit=0
      -- head: compile GenericBesidePlainTwoBounds.fss / exit=0 ; run / PASS / exit=0

No run left a file in the tree (`git status --short --ignored` over `one_library_tests`, `compiler_tests`, `tests` and `Library` prints nothing) or in the base build (`git -C /home/user/fortress-base42b status --porcelain` prints nothing). No program of mine touches mutable state, so no run at one thread was owed; the rung changes no code of walk, so no walk differential was owed.

## The drift check

The rung's diff adds or widens no decision site of the five kinds (a representation or boxing, a mangled name or naming-table entry, a dispatch arm or the declaration a call runs, a class loader rewrite, a `builtinPrimitive` binding's code): it moves test files, rewrites four tests' keys and turns step 7's library column. The one thing it decides is which library step 7 compiles each listed program under. Searched: `explorations/coordinator/tools/suite-compiled/run.sh:4-16` reads it from the list alone, `judge.py:37` names the two libraries, and `climb-batch-workflow.js` names the list's path only; no other list, script or code under `ProjectFortress/src` holds a per-program library (a grep for `suite-compiled.tsv`, `emptyLoop` and `GenericBesidePlainTwoBounds` over `explorations/coordinator/tools`, the workflow script and the gate folder). Nothing to move.

## Where I differ from the worker

- Decision 7 (clause 5's bare words) is sound as a reading, but its script did not apply it to a citation written from `ProjectFortress/` (finding 1). Its other decisions I checked and agree with: 1 (clause 6 keeps `ExportVarRungX`, and fork X9's in-place form holds the gap); 2 (fork X9's own words for R-1482); 3 (`run_out_does_not_contain=PASS` with `run_err_contains`, since the harness demands PASS where no `run_out` check is given and the section keeps the keys' count); 4 (a gated test that shows R-661 belongs in its reproducer cell); 5; 6 (the rows' history keeps what each cut, `full text: history`).
- The report's "For the curator: Nothing" and its two forCurator items: both items pass the test of "Points to report" as settled fixes for the batch after; I add a third (below).

## The curator's three criteria

- **Speed.** No code changes, so neither the compiler nor the run time can slow. The onelibrary track runs 178 JUnit tests more and the othercompiler and library tracks 158 and 15 fewer; the four tracks' sum rises by the three in-place expected failures. The onelibrary track starts when another track ends (`tests-running.md`), so the gate's wall time can grow by the moved tests' share; that is the section's design, not a fault.
- **Smallest.** Moves by `git mv` with no program line changed; four keys rewritten where the one library's failure differs; three one-key in-place files. Nothing beyond the section, but the in-place R-343 file, which clause 6 forces and the report argues.
- **Correct.** With `50af132a61` the move is the rule's: every moved test passed under the one library at its old place, none breaks a citation of the record or the skills, and the expected failures each hold their gap's words.

## Verdict

**approved.** One defect (finding 1) and two corrections, each settled by the section or the skill's rule; none contested. The report's tables are none, as the worker's head declared them; the gate's onelibrary track, its summed count and its step 7 judge the moved tests in place.
