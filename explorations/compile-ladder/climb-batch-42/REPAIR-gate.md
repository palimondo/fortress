# Climb batch 42, run 1: the repair of the gate on the merged tree

- role: the repair on the merged tree, carrying out `JUDGE-gate.md` (committed in `9b777ab667`)
- first launch of this role: `git log cc98657cc4..HEAD` held no commit after `9b777ab667`, the tree had no uncommitted edit, and this file did not exist
- head before: `9b777ab667`; the code head that the gate built and measured: `5456aba7eb`

## What was done, by the ruling's steps

1. The gate's red, cited and not run again: `ProjectFortress/TEST-RESULTS/fast-onelibrary/TEST-com.sun.fortress.tests.unit_tests.OneLibraryJUTest.txt:2` 'Tests run: 250, Failures: 3, Errors: 0', and `:468-473` 'Invalid overloading of pick in trait Grid: (Getter[\J\], J)->ZZ32 ... and (Grid[\J\], ZZ32, String)->ZZ32'. No build: the repair edits no Java, Scala or library file.
2. `ProjectFortress/one_library_tests/OneLibraryRunTupleElementsThroughGenericTrait.fss`: `:1` the comment line as the ruling words it; `:9` `object Tag end`, new; `:10` `trait Grid[\J extends Index\] extends Getter[\J\]`; `:11` `pick(i: ZZ32, t: Tag): ZZ32 = 10`. `object G`, `run`, the assertion (1042, its message) and both `.test` files are unchanged, so the keys `link`, `run` and `run_out_contains=PASS` are kept.
3. `FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh repair ProjectFortress/one_library_tests OneLibraryComponents.test OneLibraryRunTupleElementsThroughGenericTraitLink.test OneLibraryRunTupleElementsThroughGenericTrait.test`, at 2026-12-18T23:29:28Z on the tree at `9b777ab667` with the edit of step 2:

        . link ProjectFortress/one_library_tests/OneLibraryRunTupleElementsThroughGenericTrait  OK (time = 4319ms)
        . link ProjectFortress/one_library_tests/OneLibraryRunTupleElementsThroughGenericTrait  OK (time = 183ms)
        . run ProjectFortress/one_library_tests/OneLibraryRunTupleElementsThroughGenericTrait (1018ms) PASS
        OK (17 tests)

   The checker accepts the respelled `Grid`: no checker defect against `Index`'s exclusion (`TypeAnalyzer.scala:575-577`).
4. `cd ProjectFortress && FORTRESS_LIBRARY=one timeout -k 5 120 ../bin/fortress compile one_library_tests/OneLibraryRunTupleElementsThroughGenericTrait.fss` exited 0, then `javap -c -p` of `OneLibraryRunTupleElementsThroughGenericTrait.class` from `default_repository/caches-one/bytecode_cache/OneLibraryRunTupleElementsThroughGenericTrait.jar`, in `run()`:

        13: invokeinterface #54,  3           // InterfaceMethod "OneLibraryRunTupleElementsThroughGenericTrait$\\=Grid?Tuple?com\\|sun\\|fortress\\|compiler\\|runtimeValues\\|FZZ32,com\\|sun\\|fortress\\|compiler\\|runtimeValues\\|FZZ32??".pick:(Lcom/sun/fortress/compiler/runtimeValues/FZZ32;Lcom/sun/fortress/compiler/runtimeValues/FZZ32;)Lcom/sun/fortress/compiler/runtimeValues/FZZ32;

   The call names the interface's element method, two `FZZ32`, not one boxed tuple: R-1368's path (`CodeGen.java:9009-9010`).
5. `timeout -k 5 120 bin/fortress ProjectFortress/one_library_tests/OneLibraryRunTupleElementsThroughGenericTrait.fss` printed `PASS`, exit 0. Walk's load check, as `5456aba7eb` leaves it, accepts the respelled program; no row is owed.
6. R-1368's notes gained the clause 'since climb batch 42's gate repair the test's Grid bounds J by Index and its two-parameter pick takes an object Tag, because R-1440's rule (e88e7ecd0) refuses the unbounded form beside String' (`explorations/fortress-gap-ledger.md:1161`), by `ledger.py rewrite` (below). The row stays `FIXED`; its earlier line is appended to `explorations/fortress-gap-ledger-history.md` under "Row 1368", "rewritten"; no history row was edited.
7. One commit on `main`, not pushed: this repair round's brief says not to push, where the ruling says to push as that brief says.
8. No checker count and no distance stage: the commit changes only `ProjectFortress/one_library_tests/` and `explorations/`, which neither stage reads, so the gate's runs at `5456aba7eb` stand ('COUNT SAME   0, declared none', 'DISTANCE SAME   0'). No whole suite.
9. The batch's other respelled test lines are kept as landed, unedited and checked to read as the ruling lists them: `compiler_tests/XXX6at.test:27-30`, `compiler_tests/RuntimeOwnOperationsCompiled.test:4`, `tests/MethodStaticArgDeclaredDomain.fss:4`, `:22`, `:28`, `tests/MeetRuleOverlapRefused.test:2` and `tests/NoDuplicatesShapesRefused.fss`.

## Deviations from the ruling, each with its source

- **Step 3's verdict line.** The ruling expected 'OK (3 tests)'; the run printed 'OK (17 tests)'. `one_library_tests/OneLibraryComponents.test:2-3` names fourteen components under `compile`, each one JUnit case, so the list holds 14 + 3 cases. The three of the respelled program are the two links and the run, each OK as the ruling expected.
- **Step 6's tool command.** `ledger.py note 1368 ... --check` refused: 'ledger.py note: row 1368 is FIXED: a closed row is not edited; its full text is in the history file' (`explorations/coordinator/tools/ledger.py:932`). The tool's usage gives `rewrite` as the route that writes a closed row's line, keeping it FIXED and its earlier line in the history (`ledger.py:77-84`). So the clause went in by `ledger.py rewrite 1368` with the row's line and the clause before its 'full text' marker, as `note` would have placed it; `ledger.py check --rows` passed the line first.
- **Step 4's compile.** It wrote nothing: the link of step 3 had written the jar from the respelled source at 23:29:39, and a compile of an unchanged source whose jar exists writes nothing and exits 0 (`.claude/skills/fortress-repo/references/build-and-caches.md:144`). The `javap` read that jar, the one that step 3's run ran.

## Rows owed

None. The repair fixes no row: R-1368 stays `FIXED` by `3a681df65`, and its reproducer, `OneLibraryRunTupleElementsThroughGenericTrait.test`, is unchanged.

## Sentences that the change makes false

None current, as the ruling found. F-378 cites the test for the interface's element method (`explorations/coordinator/FACTS.md:367`), which step 4 shows the respelled program still reaches. The history row of R-1368 (`explorations/fortress-gap-ledger-history.md:22057`) and the reports of rungs S and R and of the pair-read rung (`rung-runtime-tuple-names/REPORT.md`, `rung-compiled-pair-read-run-size/SKEPTIC.md`) describe the program as it was, and stay as history. No sentence of the specification changes: the repair changes no behaviour of either path.

## Items left open

- judge-gate.1, **form** (the coordinator's, the skill): `.claude/skills/fortress-repo/references/tests-running.md:70` asks a checker change for `ant testQuick`, which leaves out the onelibrary track whose programs also compile through the checker (`:20`, `:116`); `:69` asks for all the tests that the change reaches. Left for the coordinator; no PLAN entry.
