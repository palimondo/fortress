# Climb batch 42b, rung S: the comparisons' meet renamed SQCAP everywhere (P-189; R-1473)

- problem: R-1473, the one library names the product order's meet of two comparisons only `SYMMETRIC_PARTIAL`, so the team's `ComparisonTest1` does not compile on it ('Could not check call to operator SQCAP', 16 errors, the first at `:72:10`) and walk finds no `SQCAP` for two comparisons — `explorations/fortress-gap-ledger.md:1006`
- spec: none — `grep -rn SYMMETRIC_PARTIAL Specification` prints nothing; the specification lists `SQCAP` (U+2293) only as an operator glyph, `Specification/appendices/operators.tex:354`
- precedent: P-188's rename of the flip, commit 080ccf9dd6 (same files, same form); the one library's own `SQCAP` on the `Maybe` types, `Library/FortressLibrary.fsi:1095`; the prelude's spelling, `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:1459`
- deviation: none from the prelude's spelling, declaration for declaration; one from the section: the team's `ComparisonTest1` is linked, not run, on the one library (its run stops on two gaps the rename does not touch) — `ProjectFortress/one_library_tests/ComparisonTest1OneLibrary.test:1`
- historical: `Library/FortressLibrary.fsi`, `Library/FortressLibrary.fss`, `Library/RangeInternals.fss`, `ProjectFortress/compiler_tests/Compiled17ee.fss`, `CompilerLibrary/FortressLibrary.fsi`, `ProjectFortress/library_tests/Comparison.test` (edited), and `ProjectFortress/library_tests/ComparisonTest1.fss` (moved unchanged) — each in the team's last commit a874948ac

## What changed and why

The curator's P-189: the operator that combines two comparisons axis by axis, spelled `SYMMETRIC_PARTIAL` in the interpreter's library (2007) and `SQCAP` in the compiler's prelude (2011, its rule stated at `CompilerBuiltin.fss:1438-1440`), is `SQCAP` everywhere. Commits on `wip/rung-library-sqcap-rename`, base 2350a5d511:

1. **348130e17c, the rename, with R-1473's expected failure promoted.** `git grep -nw SYMMETRIC_PARTIAL -- . ':!explorations'` printed 42 lines in six files on the base; each is renamed, 45 occurrences on 41 lines of five files plus the promoted test's comment, and the same command now prints nothing. Every value is kept: each line computes what it computed (`git diff --word-diff=porcelain` shows only `-SYMMETRIC_PARTIAL`/`+SQCAP` pairs and the test's two lines). `tests/XXXComparisonSqcapWalk.fss` (no `.test`) became `tests/ComparisonSqcapWalk.fss`, component renamed, its comment stating the rule without the old spelling. The doc comment of the meet in `Library/FortressLibrary.fss:141-144` names no spelling and stays.
2. **ed799fcf8e, the team's test named in place** (`tests=../library_tests/ComparisonTest1`, `link`): the section's form, without its `run` (below). Superseded by step 4.
3. **c57fa04b8e, step 7's list:** `tests/ComparisonSqcapWalk.fss` joins `explorations/compile-ladder/gate/suite-compiled.tsv` under the one library.
4. **bd55efb79b, fork X6's fall-back:** the team's `library_tests/ComparisonTest1.fss` moves unchanged into `one_library_tests/`, `library_tests/Comparison.test` keeps `ComparisonTest2`, and `one_library_tests/ComparisonTest1OneLibrary.test` links it (`tests=ComparisonTest1`, `link`) under the one library.

No Java, Scala or grammar changed; the library's only change is the rename.

**The goal, and what shows it met.** The change makes true: the one library spells the comparisons' meet `SQCAP`, so that `LessThan SQCAP GreaterThan` is `Unordered` on both paths under the one library, and no file outside `explorations/` spells it `SYMMETRIC_PARTIAL`. A program observes the first half: `tests/ComparisonSqcapWalk.fss`, R-1473's expected failure, promoted and seen red on the base and green after, under walk and compiled on the one library; and the team's `ComparisonTest1`, whose 16 `SQCAP` asserts now check and link on the one library. No program observes the second half, a name's absence: `git grep -nw SYMMETRIC_PARTIAL -- . ':!explorations'` printing nothing shows it. As the section says, no test of the new name was written first; the promoted test existed.

## The runs

All times UTC on 2026-12-19, nproc 4, Intel Xeon @ 2.30GHz, `FORTRESS_THREADS=4` in the harness.

**The promoted test, red on the base's library, before any library edit** (the skill's promotion step; the section asks no test first, and this run detects nothing beyond the old name's absence):

    echo "Expected failure: the harness reports ComparisonSqcapWalk red (FAILURES!!!, 1 failure): on the base's library walk finds no SQCAP for two comparisons at the first assert, 'Failed to find any matching overload, args = (LessThan,LessThan)'"
    explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-library-sqcap-rename/h1 ProjectFortress/tests/ComparisonSqcapWalk.fss      # 08:54:09
    tmp/rung-library-sqcap-rename/h1/tests/ComparisonSqcapWalk.fss:6:10-16:
    Failed to find any matching overload, args = (LessThan,LessThan), overload = {
    FAILURES!!!
    Tests run: 1,  Failures: 1,  Errors: 0

**After the rename** (08:54:40), the same command: `. interpret .../ComparisonSqcapWalk`, ` OK (time = 14350ms)`, `OK (1 test)`.

**Compiled, step 7's runner** (`explorations/coordinator/tools/suite-compiled/run.sh tmp/rung-library-sqcap-rename/suite-list.tsv - tmp/rung-library-sqcap-rename/suite tmp/rung-library-sqcap-rename/suite-out`, 09:05:51 to 09:10:56, the list holding the promoted test once under each library):

    tests/ComparisonSqcapWalk.fss	one	listed	PASS
    tests/ComparisonSqcapWalk.fss	prelude	listed	FAIL	compile exit 255: File ComparisonSqcapWalk.fss has 4 errors.

The prelude's four errors are its `assert`, which takes no two comparisons ('Could not check call to function assert ... (ZZ32, ZZ32, String)->() is not applicable to an argument of type (Comparison, LessThan, String).'), the prelude's known limit; so the program joins the list under the one library only (c57fa04b8e).

**`compiler_tests/Compiled17ee`, through the harness** with a scratch `.test` (`tests=../../../ProjectFortress/compiler_tests/Compiled17ee`, `compile`), since no `.test` names it (08:55:12):

    . compile tmp/rung-library-sqcap-rename/c17ee/../../../ProjectFortress/compiler_tests/Compiled17ee ProjectFortress/compiler_tests/Compiled17ee.fss:21:22:
        Syntax Error
    Tests run: 1,  Failures: 1,  Errors: 0

The file does not parse, at a line the rename does not touch (R-1470, a static parameter named `Self` with a bound); rung P recorded the same before and after its rename (`compile-ladder/rung-library-prelude-designs/REPORT.md`, "The passes"). No run can observe its eight renamed lines; they are renamed as text, as P-189's "everywhere" asks. `CompilerLibrary/FortressLibrary.fsi`, the team's 2010 api, is on no source path and no suite reads it: its six lines are renamed as text too.

## ComparisonTest1 on the one library: the attempts, the form, the verdict

1. **Named in place, link and run** (the section's form; `FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh onelib-ct1 ProjectFortress/one_library_tests OneLibraryComponents.test ComparisonTest1OneLibrary.test`, 08:55:38 to 08:59:31, the test file `tests=../library_tests/ComparisonTest1`, `link`, `run`, `run_out_WIcontains=PASS`):

        . link ProjectFortress/one_library_tests/../library_tests/ComparisonTest1  OK (time = 8309ms)
        . run ProjectFortress/one_library_tests/../library_tests/ComparisonTest1 (147ms)
        Could not load ...library_tests.ComparisonTest1
        java.lang.ClassNotFoundException: ///library_tests/ComparisonTest1
        Tests run: 16,  Failures: 1,  Errors: 0

   The link passes: the team's 16 `SQCAP`, 32 `LEXICO` and 4 `CONVERSE` asserts check and compile on the one library. The run cannot load a program named by a path: `FileTests.TestTest` runs `bin/fortress run <the tests key's token>` (`ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:552-555`), and `MainWrapper.main` turns the path's separators into dots (`ProjectFortress/src/com/sun/fortress/runtimeSystem/MainWrapper.java:81-97`, `sepToDot`), a class name that does not exist. So fork X6's fall-back applies.
2. **Moved, link and run** (the same command, 09:00:10 to 09:00:33, the file in `one_library_tests/`, `tests=ComparisonTest1`):

        . link ProjectFortress/one_library_tests/ComparisonTest1  OK (time = 12318ms)
        . run ProjectFortress/one_library_tests/ComparisonTest1 (1152ms)
        FAIL: Assertion failed!
        FortressException: class fortress.FortressLibrary$FailCalled with string FAIL: Assertion failed!
        Tests run: 16,  Failures: 1,  Errors: 0

   Walk stops at the same place: from `ProjectFortress/`, `../bin/fortress library_tests/ComparisonTest1.fss` (09:04:39) prints `FAIL: Assertion failed!` with the context `.../library_tests/ComparisonTest1.fss:28:3-37:`, rc=1. A probe program printing the four comparisons' getters, compiled with `FORTRESS_LIBRARY=one` and under walk, prints the same on both paths:

        asString: Unordered LessThan EqualTo GreaterThan
        asExprString: no expression for Unordered no expression for LessThan no expression for EqualTo no expression for GreaterThan
        asDebugString: a Unordered: Unordered a LessThan: LessThan a EqualTo: EqualTo a GreaterThan: GreaterThan

   The team's test, written for the prelude, asserts `U.asExprString = "Unordered"` (`:28-31`) and `U.asDebugString = "Unordered"` (`:33-36`): the prelude's `Comparison` declares `getter asExprString(): String = self.asString` (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:1451`), which the one library's `Comparison` lacks (NEW-S-1), and the prelude's `Object` answers `asDebugString` by `self.asString` (`CompilerBuiltin.fss:356`), where the one library's answers the article form (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:41-46`; R-363). Neither is the rename's.
3. **The rest of the team's test passes on both paths.** A copy without the eight `asExprString` and `asDebugString` lines (56 asserts: 4 `asString`, 32 `LEXICO`, 16 `SQCAP`, 4 `CONVERSE`), compiled with `FORTRESS_LIBRARY=one` and run at `FORTRESS_THREADS=1` and `=4`, and under walk (09:04:13 to 09:04:32): `PASS`, rc=0 each time.
4. **The form landed** (bd55efb79b): the file moved, as fork X6's fall-back gives where the harness cannot run the program in place, and `ComparisonTest1OneLibrary.test` with `tests=ComparisonTest1` and `link` only. Its run waits for the rung that gives the one library's `Comparison` the prelude's `asExprString` (NEW-S-1) and for the curator's answer on the team's four `asDebugString` lines (the ask below); that rung adds `run` and `run_out_WIcontains=PASS`, seen failing first. The verdict: link green on the one library; run red on the one library at `:28` for reasons outside the rename.

## The suites and the other runs

**The onelibrary track**, the skill's rule after an edit of a component that `OneLibraryComponents.test` compiles (`ant testOneLibrary`, on bd55efb79b, 09:16:51 to 09:23:40; the build kept both caches, no code having changed):

    [junit]  link /home/user/fortress-library-sqcap-rename/ProjectFortress/one_library_tests/ComparisonTest1  OK (time = 6107ms)
    [junit] Tests run: 251, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 403.708 sec
    BUILD SUCCESSFUL
    Total time: 6 minutes 46 seconds

R-1472's `XXXOneLibraryRunRangeAgainstLeftRange`, whose range `CMP` reaches the renamed meet's neighbourhood, stays an expected failure (`Saw expected failure (Exit code != 0)`), and `OneLibraryComparisonConverse` passes.

**A program's own `SQCAP` beside the one library's** (the reserved point of a refusal that the new overloads bring): the team's `other_compiler_tests/TestComparison1`, `2` and `3`, whose `TestComparisonLibrary` declares `SQCAP` on its own comparison types, compiled, linked and run with `FORTRESS_LIBRARY=one` (`junit.sh onelib-testcmp ProjectFortress/other_compiler_tests TestComparison1.test TestComparison2.test TestComparison3.test`, 09:23:55): `. run ... TestComparison1 (734ms) PASS`, the same for 2 and 3, `OK (9 tests)`. Probe X ran them passing under the one library at b8fccfd90d (none is in `perf-probes/switchover-inventory/probe-x/failures-b8fccfd90d.tsv`).

**The demos**, the skill's rule after an edit of the interpreter's library (`bash tmp/run-demos.sh tmp/demos`, started 09:24:22 on bd55efb79b): ended 09:50:18, its last line `demos: 52 run, 52 reached their end`; every line of `summary.tsv` is `END`.

## Where the fix belongs, and the precedent search

The comparison types live in the one library's prelude, `Library/FortressLibrary.fsi:101-175` and `.fss:133-220` (`explorations/coordinator/map/spec-to-implementation.md:327`, "comparison traits"), and `RangeInternals` compares ranges' corners and strides by the meet. The precedent is P-188's rename (080ccf9dd6, climb batch 41's rung P): the same files' declarations of the comparison types, the team's copy in `Compiled17ee.fss` and the 2010 api, one commit, values kept. Other sites of the same kind: the one library already spells the `Maybe` types' meet `SQCAP` at 10 lines of `FortressLibrary.fsi` (`:1095`, `:1118-1120`, `:1145-1146`, `:1164`, `:1189`, `:1202`, `:1204`) and 12 of `FortressLibrary.fss`; after the rename the one library has one spelling of the meet. The ways the language offers: rename the declarations (taken, P-189); declare `SQCAP` beside `SYMMETRIC_PARTIAL` as R-1473's deliberate fix did for one run (two names of one operation, against P-189's "everywhere"); an alias of an operator name (the language has none).

The parser reads `SQCAP` as the glyph U+2293 (`ProjectFortress/src/com/sun/fortress/parser/Literal.rats:286`) and gives it a precedence (`parser_util/precedence_resolver/Operators.java:176`, `:1837`, `:2127`, `:2339`), where `SYMMETRIC_PARTIAL` had none. Every renamed use is fully parenthesized (`RangeInternals.fss:122`, `:127`, `:136`, `:141`, `:217`, `:274`, `:344`, `:532`, `:574`, `:607`, `:1143`, `:1241`, `:1331`; `FortressLibrary.fss:146`'s right operand is a call), so each parses as before; `FortressLibrary` and `RangeInternals` compile on the one library (the onelibrary runs above) and walk loads them.

## What the specification settles

Nothing names the operation: `grep -rn 'SYMMETRIC' Specification Documentation` prints nothing, and `SQCAP` appears only as an operator glyph (`Specification/appendices/operators.tex:354`, `basic/operators/precedence.tex:125`) and in commented lines of `advanced-lib/algebraic-constraints.tex:1002-1004`, `:1150-1165`. The name follows P-189.

## The stages

Both on c57fa04b8e, whose library and implementation are the final tree's (bd55efb79b moves only a test; no code changed after the stages started). The before is the last landed gate's tables, `explorations/compile-ladder/climb-batch-42/gate/checker-count.txt` and `distance.txt`.

- **Count** (09:11:16 to 09:13:01): `diff explorations/compile-ladder/climb-batch-42/gate/checker-count.txt tmp/.../checker-count-postedit.txt` prints nothing: every api 0, `#total 0`, `#locations 0`, `#crash none`.
- **Distance** (09:13:10 to about 09:16:30): `explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-42/gate/distance.txt tmp/.../distance-postedit.txt` prints `DISTANCE SAME   0`; `#total 0`, every kind 0, `#crash none`, `#seconds 152 FortressLibrary 97`. `dist-post/errors.tsv` holds its header only, and `explorations/compile-ladder/gate/distance-sites.tsv` holds none: no site moved.

No checker timing: the checker is unchanged (the section).

## Old against new

- `ProjectFortress/tests/ComparisonSqcapWalk.fss` through the harness: red on the base's library (08:54:09), green after (08:54:40), above.
- The base's `ComparisonTest1` on the one library is the record's (R-1473's notes, 16 errors at 080ccf9dd6), not run again.

## Sentences made false

Of the specification: none. `grep -rn '~1473' Specification --include=*.tex` prints nothing; no sentence of the specification names `SYMMETRIC_PARTIAL`, the meet of comparisons, or `ComparisonTest1`.

Of the record (for the landing; `record.md` quotes each with the words that make it true): P-188's last sentence and P-189's sentence that the team's `ComparisonTest1` runs on the one library as written; F-522's class "other prelude-only names or declarations 27/55", which counts `ComparisonTest1` for `SQCAP` on `Comparison`; `explorations/coordinator/PLAN.md:56`; R-1473's claim, closed by the gather.

## Points to report

1. **Each line renamed, by file, the team's lines among them, before and after** (348130e17c). 41 lines, each `SYMMETRIC_PARTIAL` → `SQCAP` and nothing else; "team" marks a line whose text is the team's (blamed to the 2012 tree), "revival" one that the revival last rewrote, from the team's text, with the commit:
   - `CompilerLibrary/FortressLibrary.fsi:118` (team): `opr SYMMETRIC_PARTIAL(self, other:Comparison): Comparison` → `opr SQCAP(self, other:Comparison): Comparison`
   - `CompilerLibrary/FortressLibrary.fsi:151` (team): `opr SYMMETRIC_PARTIAL(self, other:LessThan): LessThan` → `opr SQCAP(self, other:LessThan): LessThan`
   - `CompilerLibrary/FortressLibrary.fsi:152` (team): `opr SYMMETRIC_PARTIAL(self, other:EqualTo): LessThan` → `opr SQCAP(self, other:EqualTo): LessThan`
   - `CompilerLibrary/FortressLibrary.fsi:161` (team): `opr SYMMETRIC_PARTIAL(self, other:GreaterThan): GreaterThan` → `opr SQCAP(self, other:GreaterThan): GreaterThan`
   - `CompilerLibrary/FortressLibrary.fsi:162` (team): `opr SYMMETRIC_PARTIAL(self, other:EqualTo): GreaterThan` → `opr SQCAP(self, other:EqualTo): GreaterThan`
   - `CompilerLibrary/FortressLibrary.fsi:173` (team): `opr SYMMETRIC_PARTIAL(self, other: Comparison): Comparison` → `opr SQCAP(self, other: Comparison): Comparison`
   - `Library/FortressLibrary.fsi:108` (team): `opr SYMMETRIC_PARTIAL(self, other:Comparison): Comparison` → `opr SQCAP(self, other:Comparison): Comparison`
   - `Library/FortressLibrary.fsi:149` (team): `opr SYMMETRIC_PARTIAL(self, other:LessThan): LessThan` → `opr SQCAP(self, other:LessThan): LessThan`
   - `Library/FortressLibrary.fsi:150` (team): `opr SYMMETRIC_PARTIAL(self, other:EqualTo): LessThan` → `opr SQCAP(self, other:EqualTo): LessThan`
   - `Library/FortressLibrary.fsi:159` (team): `opr SYMMETRIC_PARTIAL(self, other:GreaterThan): GreaterThan` → `opr SQCAP(self, other:GreaterThan): GreaterThan`
   - `Library/FortressLibrary.fsi:160` (team): `opr SYMMETRIC_PARTIAL(self, other:EqualTo): GreaterThan` → `opr SQCAP(self, other:EqualTo): GreaterThan`
   - `Library/FortressLibrary.fsi:173` (team): `opr SYMMETRIC_PARTIAL(self, other: Comparison): Comparison` → `opr SQCAP(self, other: Comparison): Comparison`
   - `Library/FortressLibrary.fss:145` (team): `opr SYMMETRIC_PARTIAL(self, other:Comparison): Comparison = Unordered` → `opr SQCAP(self, other:Comparison): Comparison = Unordered`
   - `Library/FortressLibrary.fss:146` (team): `opr SYMMETRIC_PARTIAL(self, other:()->Comparison): Comparison = self SYMMETRIC_PARTIAL other()` → `opr SQCAP(self, other:()->Comparison): Comparison = self SQCAP other()`
   - `Library/FortressLibrary.fss:156` (team): `opr SYMMETRIC_PARTIAL(self, other:()->Comparison): Comparison = Unordered` → `opr SQCAP(self, other:()->Comparison): Comparison = Unordered`
   - `Library/FortressLibrary.fss:192` (team): `opr SYMMETRIC_PARTIAL(self, other:LessThan): LessThan = LessThan` → `opr SQCAP(self, other:LessThan): LessThan = LessThan`
   - `Library/FortressLibrary.fss:193` (team): `opr SYMMETRIC_PARTIAL(self, other:EqualTo): LessThan = LessThan` → `opr SQCAP(self, other:EqualTo): LessThan = LessThan`
   - `Library/FortressLibrary.fss:203` (team): `opr SYMMETRIC_PARTIAL(self, other:GreaterThan): GreaterThan = GreaterThan` → `opr SQCAP(self, other:GreaterThan): GreaterThan = GreaterThan`
   - `Library/FortressLibrary.fss:204` (team): `opr SYMMETRIC_PARTIAL(self, other:EqualTo): GreaterThan = GreaterThan` → `opr SQCAP(self, other:EqualTo): GreaterThan = GreaterThan`
   - `Library/FortressLibrary.fss:218` (team): `opr SYMMETRIC_PARTIAL(self, other: Comparison): Comparison = other` → `opr SQCAP(self, other: Comparison): Comparison = other`
   - `Library/RangeInternals.fss:122` (team): `(ai SCMP bi) SYMMETRIC_PARTIAL (aj SCMP bj)` → `(ai SCMP bi) SQCAP (aj SCMP bj)`
   - `Library/RangeInternals.fss:127` (revival, 631fb867e3): `(ai SCMP bi) SYMMETRIC_PARTIAL ((aj SCMP bj) SYMMETRIC_PARTIAL (ak SCMP bk))` → `(ai SCMP bi) SQCAP ((aj SCMP bj) SQCAP (ak SCMP bk))`
   - `Library/RangeInternals.fss:136` (team): `(ai PCMP bi) SYMMETRIC_PARTIAL (aj PCMP bj)` → `(ai PCMP bi) SQCAP (aj PCMP bj)`
   - `Library/RangeInternals.fss:141` (revival, 631fb867e3): `(ai PCMP bi) SYMMETRIC_PARTIAL ((aj PCMP bj) SYMMETRIC_PARTIAL (ak PCMP bk))` → `(ai PCMP bi) SQCAP ((aj PCMP bj) SQCAP (ak PCMP bk))`
   - `Library/RangeInternals.fss:217` (revival, b872d65a16): `((self.stride SCMP other.stride) SYMMETRIC_PARTIAL` → `((self.stride SCMP other.stride) SQCAP`
   - `Library/RangeInternals.fss:274` (revival, b872d65a16): `((self.stride SCMP other.stride) SYMMETRIC_PARTIAL` → `((self.stride SCMP other.stride) SQCAP`
   - `Library/RangeInternals.fss:344` (revival, b872d65a16): `((self.stride SCMP other.stride) SYMMETRIC_PARTIAL` → `((self.stride SCMP other.stride) SQCAP`
   - `Library/RangeInternals.fss:532` (revival, b872d65a16): `((self.extent.get PCMP ext) SYMMETRIC_PARTIAL` → `((self.extent.get PCMP ext) SQCAP`
   - `Library/RangeInternals.fss:574` (revival, b872d65a16): `((self.extent.get PCMP ext) SYMMETRIC_PARTIAL` → `((self.extent.get PCMP ext) SQCAP`
   - `Library/RangeInternals.fss:607` (revival, b872d65a16): `((self.extent.get PCMP ext) SYMMETRIC_PARTIAL` → `((self.extent.get PCMP ext) SQCAP`
   - `Library/RangeInternals.fss:1143` (revival, b872d65a16): `((other.left.get PCMP self.left.get) SYMMETRIC_PARTIAL` → `((other.left.get PCMP self.left.get) SQCAP`
   - `Library/RangeInternals.fss:1241` (revival, b872d65a16): `((other.left.get PCMP self.left.get) SYMMETRIC_PARTIAL` → `((other.left.get PCMP self.left.get) SQCAP`
   - `Library/RangeInternals.fss:1331` (revival, b872d65a16): `((other.left.get PCMP self.left.get) SYMMETRIC_PARTIAL` → `((other.left.get PCMP self.left.get) SQCAP`
   - `ProjectFortress/compiler_tests/Compiled17ee.fss:40` (team): `opr SYMMETRIC_PARTIAL(self, other:Comparison): Comparison = Unordered` → `opr SQCAP(self, other:Comparison): Comparison = Unordered`
   - `ProjectFortress/compiler_tests/Compiled17ee.fss:41` (team): `opr SYMMETRIC_PARTIAL(self, other:()->Comparison): Comparison = self SYMMETRIC_PARTIAL other()` → `opr SQCAP(self, other:()->Comparison): Comparison = self SQCAP other()`
   - `ProjectFortress/compiler_tests/Compiled17ee.fss:51` (team): `opr SYMMETRIC_PARTIAL(self, other:()->Comparison): Comparison = Unordered` → `opr SQCAP(self, other:()->Comparison): Comparison = Unordered`
   - `ProjectFortress/compiler_tests/Compiled17ee.fss:79` (team): `opr SYMMETRIC_PARTIAL(self, other:LessThan): LessThan = LessThan` → `opr SQCAP(self, other:LessThan): LessThan = LessThan`
   - `ProjectFortress/compiler_tests/Compiled17ee.fss:80` (team): `opr SYMMETRIC_PARTIAL(self, other:EqualTo): LessThan = LessThan` → `opr SQCAP(self, other:EqualTo): LessThan = LessThan`
   - `ProjectFortress/compiler_tests/Compiled17ee.fss:90` (team): `opr SYMMETRIC_PARTIAL(self, other:GreaterThan): GreaterThan = GreaterThan` → `opr SQCAP(self, other:GreaterThan): GreaterThan = GreaterThan`
   - `ProjectFortress/compiler_tests/Compiled17ee.fss:91` (team): `opr SYMMETRIC_PARTIAL(self, other:EqualTo): GreaterThan = GreaterThan` → `opr SQCAP(self, other:EqualTo): GreaterThan = GreaterThan`
   - `ProjectFortress/compiler_tests/Compiled17ee.fss:103` (team): `opr SYMMETRIC_PARTIAL(self, other: Comparison): Comparison = other` → `opr SQCAP(self, other: Comparison): Comparison = other`
   And the promoted test, the revival's: `ProjectFortress/tests/XXXComparisonSqcapWalk.fss:1` `(* SQCAP combines two comparisons by the product order, the team's later name for SYMMETRIC_PARTIAL, as the compiler's prelude states its rule. *)` → `ProjectFortress/tests/ComparisonSqcapWalk.fss:1` `(* SQCAP combines two comparisons by the product order: two of one sense or EqualTo give that sense, any other pair Unordered. *)`; `:2` `component XXXComparisonSqcapWalk` → `component ComparisonSqcapWalk`. The team's other lines that the rung changes: `ProjectFortress/library_tests/Comparison.test:10` `tests=ComparisonTest1 ComparisonTest2` → `tests=ComparisonTest2` (bd55efb79b), and `ProjectFortress/library_tests/ComparisonTest1.fss` moved whole, unchanged, to `ProjectFortress/one_library_tests/ComparisonTest1.fss`.
2. **The promoted test by its old and its new name:** `ProjectFortress/tests/XXXComparisonSqcapWalk.fss` → `ProjectFortress/tests/ComparisonSqcapWalk.fss` (no `.test`), red on the base's library and green after through `harness-one.sh` ("The runs"), and passing compiled under the one library, on step 7's list since c57fa04b8e (`explorations/compile-ladder/gate/suite-compiled.tsv:57`).
3. **ComparisonTest1 compiled and run on the one library:** the form of its gated run is a link, `ProjectFortress/one_library_tests/ComparisonTest1OneLibrary.test:2-3` (`tests=ComparisonTest1`, `link`), over the team's file moved to `one_library_tests/` (fork X6's fall-back, the harness unable to run it in place, NEW-S-2); verdict: link green in the onelibrary track (`Tests run: 251, Failures: 0`); run red on both paths at `ProjectFortress/one_library_tests/ComparisonTest1.fss:28`, `FAIL: Assertion failed!`, from NEW-S-1 and then R-363 at `:33-36`; its other 56 asserts, the 16 `SQCAP` among them, pass on both paths in a probe copy. Not gated: its run, which waits for NEW-S-1's rung and the curator's answer on `:33-36`.
4. **The count's and the distance's tables after the change, against the last landed gate's:** both identical, all 0 (`diff` empty; `DISTANCE SAME 0`), on c57fa04b8e ("The stages").
5. **The drift check's places** (section 3, "The drift check, for every skeptic"). The diff adds or widens one kind of decision site: the declarations that a call `a SQCAP b` runs. The functional operator `SQCAP` (U+2293) of `FortressLibrary` held the `Maybe` types' overloads (`Library/FortressLibrary.fss:1845`, `:1875-1877`, `:1905-1906`, `:1927`, `:1953`, and their api lines `FortressLibrary.fsi:1095-1189`); it now also holds the comparison types' eight (`Library/FortressLibrary.fss:145-146`, `:156`, `:192-193`, `:203-204`, `:218`; `.fsi:108`, `:149-150`, `:159-160`, `:173`), each a dispatch arm of one overload set on both paths. No code site: no Java or Scala changed, and the compiled method names come from the code generator's general mangling of the glyph, no naming-table entry. The search for the thing the site decides: `git grep -n SQCAP -- ProjectFortress/src ProjectFortress/astgen` prints only the parser's spelling (`parser/Literal.rats:285-286`, `:435`) and its precedence (`parser_util/precedence_resolver/Operators.java:176`, `:1036`, `:1822`, `:1837`, `:2127`, `:2339`), which decide how the name is read, not which declaration runs; `git grep -nw SYMMETRIC_PARTIAL` prints nothing outside `explorations/`; walk's code names neither. In the library, `SQCAP` is declared only in `FortressLibrary`: `git grep -l 'opr SQCAP' -- Library` also prints the compiler's `CompilerLibrary.fsi:225` and `.fss:531`, each a commented-out `Maybe` line, and `Library/incomplete/advanced/Fortress.Operators.fsi.INCOMPLETE`, on no source path. No second place decides it.
6. **Each open row that cites a file edited, beyond the section's, and why it stays** (`ledger.py find --open --all --cites FILE`, P-180; fork X3). None cites a renamed line for the meet but R-1473, which closes:
   - `Library/FortressLibrary.fsi`: R-147, R-1347, R-300, R-343, R-1275, R-145, R-214, R-225, R-249, R-255, R-465, R-383, R-429, R-700, R-792, R-797, R-1115, R-330, R-880, R-1000, R-1092, R-1277, R-100, R-661, R-35, R-53, R-58, R-224, R-254, R-292, R-293, R-466, R-729, R-798, R-1161, R-1183, R-1184, R-1276, R-1342, R-138, R-141, R-965, R-75, R-305, R-314, R-316, R-344, R-1159, R-1273, R-1346, R-1480, R-162. Each cites another declaration (the nearest, R-255, `:180`, `RR64`'s `<`); the line-less ones (R-1347, R-429, R-797, R-305, R-314, R-316, R-162, R-249, R-75) name no comparison operator but R-162, whose "comparison" is of numbers. The rename changes none of their declarations.
   - `Library/FortressLibrary.fss`: R-25, R-747, R-1077, R-357, R-928, R-30, R-37, R-735, R-785, R-807, R-923, R-381, R-525, R-797, R-174, R-189, R-330, R-440, R-462, R-795, R-1000, R-1148, R-1152, R-1232, R-100, R-160, R-221, R-436, R-458, R-661, R-716, R-53, R-54, R-56, R-58, R-150, R-169, R-170, R-246, R-281, R-294, R-729, R-1161, R-1356, R-192, R-369, R-374, R-913, R-914, R-1207, R-463, R-1209, R-75, R-76, R-339, R-1159, R-1472, R-120, R-123, R-162, R-639, R-986, R-298, R-299, R-1079. The one inside the comparison types, R-462 (`:167-168`, `TotalComparison`'s `<` and `CMP` against `Unordered`, walk against the prelude), is another operator's answer, and stays: which governs is undecided there. The rest cite other declarations.
   - `Library/RangeInternals.fss`: R-416 (`:125-172`, which holds three renamed lines: its claim is walk's instantiation exclusion and why `checkSelection` is named by rank, not the meet), R-659, R-719, R-1474, R-1472 (`:717-730`, `LeftScalarRange.FORWARD_CMP`'s closure, a code generator defect; its expected failure stays expected in the onelibrary track). Each stays: the rename changes none of their causes.
   - `ProjectFortress/compiler_tests/Compiled17ee.fss`: R-1470 (`:21`, a static parameter named `Self` with a bound, the line that stops the file's parse); stays.
   - `CompilerLibrary/FortressLibrary.fsi`: R-1346 (`:249`, the checker's 'I is not in the kind env'); stays.
   - `ProjectFortress/library_tests/Comparison.test`, `ComparisonTest1.fss`, `tests/XXXComparisonSqcapWalk.fss`: no open row but R-1473.
7. **Each sentence of the specification that the change makes false, before and after:** none ("Sentences made false").

## Decisions

1. **The rename's reach: the six files that `git grep -nw SYMMETRIC_PARTIAL` names, by word, nothing else.** The doc comment of the meet (`Library/FortressLibrary.fss:141-144`, "Symmetric comparison (total orders only)...") names no spelling and stays. Ways not taken: rewording the comment to the prelude's text (`CompilerBuiltin.fss:1438-1440`), a change beyond the rename; leaving the team's dead copies (`Compiled17ee.fss`, `CompilerLibrary/FortressLibrary.fsi`) as they are, against P-189's "everywhere" and P-188's precedent, which renamed them. Evidence: P-189; 080ccf9dd6.
2. **The promoted test's name, `ComparisonSqcapWalk`,** the expected failure's name without its prefix, as `tests-writing.md`, "Promoting an XXX test", gives; its comment states the rule without the old name. Way not taken: a new topic name, which would hide the promotion from the record's search.
3. **The promoted test run through the harness on the base's library before the rename,** the skill's promotion step, though the section asks no test first (the curator's ruling of 01:42 UTC on 2026-12-16 in P-102's history): one run of 15 s that shows the plain-named test red on the base. Way not taken: skipping it, which the section allows. It is not a test written first: the test existed as R-1473's expected failure.
4. **ComparisonTest1's gated form: moved, linked, not run.** Taken: fork X6's fall-back, the file moved unchanged with `library_tests/Comparison.test` keeping `ComparisonTest2`, and a test file with `link` only. Ways not taken, each tried or weighed:
   (a) the section's form, named in place with `link` and `run`: the harness cannot run a program so named (attempt 1, NEW-S-2); a link-only file named in place landed in ed799fcf8e and was superseded by bd55efb79b, since X6 moves the file where its run cannot be had in place;
   (b) the moved file with `run` and `run_out_WIcontains=PASS`: red, the run stopping at `:28` on NEW-S-1, which the gate would report;
   (c) the run-time pair, a plain link file and an `XXX` run file keyed on `Assertion failed!`: fork X18 has a case that a defect still breaks wait for the rung that fixes it, its row carrying its probe, and the team's program prints no `REACHED`;
   (d) the eight string asserts respelled to the one library's text: changes the values that a team test checks, which no decision allows (P-38 lists the prelude tests that are respelled), and the four `asDebugString` lines are the curator's ask below;
   (e) the program left in `library_tests/` under the prelude, its run there passing, and only a one-library link added in place (ed799fcf8e): keeps the prelude's run of the team's 52 operator asserts, but departs from X6's fall-back, and the prelude's run checks only the prelude's declarations, which the switch-over deletes (P-37).
   The cost of the form taken: the library track loses `ComparisonTest1`'s link and run under the prelude (two JUnit cases), and the onelibrary track gains its link (one; 250 → 251).
5. **`Comparison`'s `asExprString` not added in this rung.** One line in each of the one library's api and component would carry the prelude's getter and turn `:28-31` green, but it reaches past the members the section names (fork X3), needs its own test first, and the run would still stop at `:33-36`. Filed as NEW-S-1, a settled fix for the batch after.
6. **Step 7's list:** `ComparisonSqcapWalk` under the one library only; under the prelude its compile stops at the prelude's `assert`, which takes no two comparisons, the prelude's known limit (`tests-writing.md`), no row.
7. **`Compiled17ee` run through the harness with a scratch `.test` under `tmp/`,** since no `.test` names it; no `.test` added for it, since it does not parse (R-1470) and fork X18 adds no file for a case a defect breaks.
8. **No walk program run apart beyond the rung's own,** as the section asks: the four walk tests that name the `Maybe` types' `SQCAP` (`ExclusionRemainderRungH`, `ExportAlignedMembersWalk`, `GeneratorDeclarations`, `RangeDeclarations`) are the gate's. The demos and the onelibrary track ran, as the skill asks after an edit of the interpreter's library and of a component of `OneLibraryComponents.test`.
9. **The rows.** NEW-S-1 filed `NEGATIVE-VERIFIED`, `silent`, as R-1473, its precedent for a design of the prelude that the one library lacks; R-363 takes a note, not a new row, since its notes already hold the team's `Comparison1.fss:33-36` with the same asserts and its mechanism is the one that stops `:33-36` (the brief's rule: an open row that holds the case keeps it); NEW-S-2 filed for the harness, `implementation gap (tests)`.

## Defects, each with its home

- **R-1473** (the one library's meet named only `SYMMETRIC_PARTIAL`): home 1, repaired by 348130e17c; `ProjectFortress/tests/ComparisonSqcapWalk.fss`, promoted. The gather closes it.
- **NEW-S-1** (the one library's `Comparison` has no `asExprString` of its own, `no expression for LessThan`): home 3, a row only. No rule of `revival-changes.md` or the specification settles it, only the team's api comment (`FortressBuiltin.fsi:36`) and the decision that the one library takes the prelude's later designs; fork X18 keeps the case for the rung that fixes it, test first, its row carrying the probe; the tree's program that shows it is the team's `ComparisonTest1`, linked and not yet run on the one library.
- **R-363** (`Object`'s `asDebugString`, the prelude's `self.asString` against the one library's article form), met at `ComparisonTest1.fss:33-36`: its existing row, a note.
- **NEW-S-2** (a `.test` file's `run` cannot load a program named by a path): home 3, a row only, the harness's code read and one run quoted; no Fortress program can observe it.
- **The prelude's `assert` takes no two comparisons** (`ComparisonSqcapWalk` under the prelude): the prelude's known limit, stated in `tests-writing.md`, "A test program"; no row, the prelude's text staying (P-37).

## Competing declarations (step 9)

`git grep -n 'ComparisonSqcapWalk\|ComparisonTest1OneLibrary' -- ProjectFortress` prints only the test's own component line. `git grep -l 'opr SQCAP'` over `ProjectFortress/` and the model's sources prints the prelude, the team's copies with their own comparison or `Maybe` types (`compiler_tests/Compiled17ee.fss`, `other_compiler_tests/TestComparisonLibrary.fs?`, `other_compiler_tests/MaybeTest15a.fss` and `library_tests/MaybeTest9.fss` with theirs commented out, and nine files of `not_working_*`, which nothing runs); of those that a gated test runs, `TestComparison1` to `3` pass under the one library beside the renamed declarations ("The suites and the other runs"). The model's three programs name `SQCAP` nowhere. The moved `ComparisonTest1` shares its name with no other component.

## Commands worked out

- A program named in place by a test file's `tests` key, compiled and linked under the one library: a `.test` file in `one_library_tests/` with `tests=../library_tests/ComparisonTest1` and `link`, run by `FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh <label> ProjectFortress/one_library_tests OneLibraryComponents.test <file>.test`.
- A compile of a test that no `.test` file names, through the harness: a scratch `.test` under `tmp/` whose `tests` key is the relative path from it to the program, with `compile`, run by `junit.sh <label> $PWD/tmp/<folder> <scratch>.test`.

## Rules for the skills

- A compiled `.test` file can name a program by a relative path for `compile` and `link`, never for `run`: the run loads the key's token as a class name (NEW-S-2). Put a program that a run test runs in the `.test` file's own folder. Evidence: `FileTests.java:552-555`, `MainWrapper.java:81-97`, attempt 1 above.

## For FACTS

Two entries, in `record.md`, "For FACTS": the one library's `SQCAP` on comparisons with `ComparisonTest1`'s state on it, and the harness's limit on a program named by a path.

## Questions for the curator

- **Ask: the team's four `asDebugString` asserts of `ComparisonTest1` (`ProjectFortress/one_library_tests/ComparisonTest1.fss:33-36`).** They assert `U.asDebugString = "Unordered"`, the prelude's `Object.asDebugString = self.asString` (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:356`), beside which the prelude keeps the article form commented out (`:357-`); the one library answers the article form, `a Unordered: Unordered` (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:41-46`), which R-363 files as the reference and P-91 reads as the place of a debug marker. P-188 and P-189 say the test runs on the one library as written; with NEW-S-1 fixed it still cannot. Two answers: respell the four lines to the one library's text, changing the values a team test checks (beyond P-38's list); or give the one library's comparisons, or its `Object`, the prelude's `asDebugString`, against R-363's class and P-91's reading. Default if none is given: the test stays linked and unrun on the one library.
