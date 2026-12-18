# Climb batch 42, run 1: the gate's judge

- escalated by: the gate on `main`, code head `5456aba7eb`, red on one test of the onelibrary track
- decision: **repair**. Rung D's refusal stands; the test's program is respelled so that it is valid and still reaches R-1368's path
- first launch of this role: `explorations/compile-ladder/climb-batch-42/JUDGE-gate.md` did not exist and `git log cc98657cc4..HEAD` held no commit of it

## The red

`ProjectFortress/TEST-RESULTS/fast-onelibrary/TEST-com.sun.fortress.tests.unit_tests.OneLibraryJUTest.txt:2` reads 'Tests run: 250, Failures: 3, Errors: 0', and all three failures are the link test (twice) and the run test of one program. `sed -n 468,473p` of that file prints:

    .../one_library_tests/OneLibraryRunTupleElementsThroughGenericTrait.fss:10:3-37:
    .../one_library_tests/OneLibraryRunTupleElementsThroughGenericTrait.fss:7:3-34:
        Invalid overloading of pick in trait Grid:
         (Getter[\J\], J)->ZZ32 @ .../OneLibraryRunTupleElementsThroughGenericTrait.fss:7:3-34
     and (Grid[\J\], ZZ32, String)->ZZ32 @ .../OneLibraryRunTupleElementsThroughGenericTrait.fss:10:3-37

The run test then fails because the link wrote no class (`:321`, 'Could not load OneLibraryRunTupleElementsThroughGenericTrait'). Every other stage is clean (the gate's result: testSystem, testSpecData, 72 of 72 atomic runs, step 7 with no FAIL or MISSING line, the count 'COUNT SAME   0', the distance 'DISTANCE SAME   0').

The refusal comes from rung D's commit `e88e7ecd00`: the pair loop of `checkOverloading` now passes each pair through `atOneParameter` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:741`, the member at `:880`), which reads `(Grid[\J\], ZZ32, String)` beside `(Getter[\J\], J)` as `(Grid[\J\], (ZZ32, String))`, so that `J`, bounded by `Any`, meets the pair. The test came from `3a681df653` (climb batch 40, rung R), where it was promoted as R-1368's guard.

## Ruling

### The program is invalid, and the checker is right to refuse it

The program (`ProjectFortress/one_library_tests/OneLibraryRunTupleElementsThroughGenericTrait.fss:5-14`) declares `Getter[\I\]` with `pick(i: I)` and `Grid[\J\] extends Getter[\J\]` with `pick(i: ZZ32, s: String)`. A declaration with static parameters is read over every instance that its bounds admit (`Specification/advanced/overloading.tex:536-538`), and the Meet Rule asks each pair to exclude each other, to have one more specific than the other, or to have a declaration that covers their meet (`:551-553`). A dotted call passes its arguments as one tuple (`Specification/basic/overloading.tex:137-138`), and `Any` holds tuples, so `J` ranges over pairs.

Reading the receivers does not save the pair. `Grid[\X\]` lies below `Getter[\X\]`, so `Grid`'s `pick` is more specific wherever `X` holds `(ZZ32, String)`, and the two exclude wherever `X` excludes it. But `String` is an open trait with proper subtypes: `object FlatString extends { String, ... }` (`Library/FlatString.fsi:16`) and `value object EmptyString extends {String, Concatenable}` (`Library/String.fsi:28`). It also declares no exclusion (`Library/FortressLibrary.fsi:2610`). At `X = (ZZ32, FlatString)`, `Getter`'s `pick` has the narrower parameter and `Grid`'s the narrower receiver. Neither is applicable to every call of the other. They meet at a `Grid[\X\]` receiver with a `(ZZ32, FlatString)` argument, and no declaration covers that meet. The Meet Rule fails there, and it fails in the same way at `X = (ZZ32, T)` for any trait `T` of a program that does not exclude `String`. So the set is no valid overloading. This is R-1440's case (`trait W[\I\]`, pinned by `ProjectFortress/compiler_tests/TypeParameterBesideTupleDomain.fss:15-18`), with the method over `J` inherited, not declared beside the other. The checker already refused `m(x: T)` beside `m(x: String)` before the batch (D's `REPORT.md`, "Programs run, old against new", row 2), and fork X16 settles the tuple case by the same sources (D's `REPORT.md`, "What the specification settles").

D's approach is right, and dropping D is not the repair. The repair is in the test.

### What each side claimed

- **The gate** was right on every claim it made. The one failing test is `OneLibraryRunTupleElementsThroughGenericTrait`. The likely cause is `e88e7ecd00`. D's rule reads the two declarations as one domain where `J`'s bound admits `(ZZ32, String)`. The test expects the program to run and print `PASS`. D's records do not name the test.
- **Rung D** was right that the rule refuses the trait form (`REPORT.md`, decision 2, "R-1440 closes with this test"). Its sentence 'No program of the tracks is newly refused' (`REPORT.md`, "Whole suites") holds for the three tracks that `ant testQuick` runs: compiler, othercompiler and library. It does not hold for the onelibrary track, which testQuick does not run (`.claude/skills/fortress-repo/references/tests-running.md:70`, `:149-150`), and whose programs compile through the checker under `FORTRESS_LIBRARY=one`. D followed the skill's sentence. The gap is in the skill (the form item below).
- **The test's authors** were right about the code path the test guards. They were wrong to take the checker's acceptance at the time as evidence that the program is valid. `rung-runtime-tuple-names/SKEPTIC.md:13` reads the checker's 'link ... OK' on that overloading, before R-1440 was fixed.

## The repair

The repair keeps R-1368's guard and its keys. It keeps the shape of the call: a dotted call at a pair's elements, through a generic trait that an object instantiates at the pair, beside a declaration of the method that takes the pair's elements. That declaration is what reaches R-1368's path. `CodeGen.callTakesTupleBoxed` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:8987-9013`) returns false only beside a declaration that takes as many elements as the call's tuple holds (`:9009-9010`), and the call then names the interface's element method that `3a681df653` made the class loader write. Without that declaration, the call passes the pair boxed and the test passes without the fix (`explorations/compile-ladder/rung-compiled-pair-read-run-size/SKEPTIC.md:50`).

The respelling makes the pair valid by exclusion at every instance. `J` is bounded by `Index`, which holds `ZZ32` and every tuple whose element types are all `Index` types (`Library/FortressLibrary.fsi:1396-1401`; P-156, **A collection's index type extends `Index`, a trait that the ranges exclude, and a tuple of indices is an `Index`.**). The two-parameter `pick`'s second parameter is an object `Tag` of the program. `Tag` does not extend `Index`, so `(ZZ32, Tag)` is no `Index`, and every instance of `J` excludes it. The checker reads it so: a tuple type excludes the library's `Index` where one of its element types does (`ProjectFortress/src/com/sun/fortress/scala_src/types/TypeAnalyzer.scala:575-577`), and a type parameter is judged by its bound, as D's guard `object V[\T extends Object\]` shows (`TypeParameterBesideTupleDomain.fss:20-23`, accepted). `(ZZ32, ZZ32)` is still an `Index` (`TypeAnalyzer.scala:335-337`), so `G extends Grid[\(ZZ32,ZZ32)\]` stays valid, and `g.pick(1, 2)` still runs `Getter`'s body: 40·1 + 2 + 1000 = 1042.

The instructions are in the structured result. They are repeated here:

1. Work on `main` in `/home/user/fortress`, the merged tree, built by the gate's compileAll at code head `5456aba7eb`. The repair edits no Java, Scala or library file, so it builds nothing. Load the `fortress-repo` skill and read `references/revival-changes.md`, `tests-writing.md`, `tests-running.md`, `session.md` and `committing.md`. The test's red on this tree is the gate's run (`ProjectFortress/TEST-RESULTS/fast-onelibrary/TEST-com.sun.fortress.tests.unit_tests.OneLibraryJUTest.txt:468-473`). Cite it, and do not run it again.
2. Edit `ProjectFortress/one_library_tests/OneLibraryRunTupleElementsThroughGenericTrait.fss`, and nothing else in it:
   - at `:9`, `trait Grid[\J\] extends Getter[\J\]` becomes `trait Grid[\J extends Index\] extends Getter[\J\]`;
   - at `:10`, `pick(i: ZZ32, s: String): ZZ32 = 10` becomes `pick(i: ZZ32, t: Tag): ZZ32 = 10`;
   - one line `object Tag end` goes between `Getter`'s `end` (`:8`) and `Grid`;
   - the comment line `:1` stays the file's one comment line and becomes `(* A dotted call at a pair's elements, on a generic trait over Index that an object instantiates at the pair and that also declares the method at two parameters, runs the inherited method at the pair. *)`.

   `object G`, `run` and the assertion at `:18` (value 1042, its message) stay as they are. So do both `.test` files (`OneLibraryRunTupleElementsThroughGenericTrait.test:2-5`, `...Link.test:2-3`). The keys are kept, `link`, `run` and `run_out_contains=PASS`, and no message that a key pins changes.
3. Run the two tests through the harness under the one library, in the background with a log under `tmp/judge-gate-repair/` (`tests-running.md:119`; `session.md`): `FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh repair ProjectFortress/one_library_tests OneLibraryComponents.test OneLibraryRunTupleElementsThroughGenericTraitLink.test OneLibraryRunTupleElementsThroughGenericTrait.test`. Echo first what is expected: both links OK, the run PASS, 'OK (3 tests)'.
   - What wrong outcome it catches: a respelling that the checker still refuses, or one that no longer prints `PASS` at 1042.
   - Whether something already catches it: the gate's testFast only, after the repair.
   - The smallest thing that would: these two files with the fourteen components they need.

   If the checker still refuses the respelled `Grid`, stop. That is a defect of the checker against P-156 and `TypeAnalyzer.scala:575-577`. Report it with its message. Do not widen the repair.
4. Check once that the respelled call still takes R-1368's path. Compile the component with `FORTRESS_LIBRARY=one` into the caches folder that step 3 filled, or a private copy of it, under `timeout -k 5 120` (`references/compiler.md`). Then `javap -c -p` the class of its jar that holds `run`, and quote the `invokeinterface` of `pick`. Its descriptor must take two `FZZ32` (the pair's elements), not one boxed tuple.
   - What wrong outcome it catches: a respelling whose call passes the pair boxed, which passes with or without `3a681df653`'s fix, so the test would guard nothing.
   - Whether something already catches it: nothing, since the run test passes either way.
   - The smallest thing that would: this one `javap`.
5. Run the respelled program once under walk: `timeout -k 5 120 bin/fortress ProjectFortress/one_library_tests/OneLibraryRunTupleElementsThroughGenericTrait.fss`. Expected: `PASS`.
   - What wrong outcome it catches: a respelling that walk's load check refuses. W1's `5456aba7eb` changed that check on this tree, and such a refusal would be a difference between the paths, a defect (P-180).
   - Whether something already catches it: nothing, since `OneLibraryJUTest` runs this folder compiled only.
   - The smallest thing that would: this one run.

   If walk refuses the program, record the row with `ledger.py` as `tests-writing.md`, "How a defect is recorded", says, keep the respelling, and report it.
6. With `explorations/coordinator/tools/ledger.py`, add to R-1368's notes (`explorations/fortress-gap-ledger.md:1161`) one clause. It says that since climb batch 42's gate repair the test's `Grid` bounds `J` by `Index` and its two-parameter `pick` takes an object `Tag`, because R-1440's rule (`e88e7ecd0`) refuses the unbounded form beside `String`. Edit no history row.
7. Commit the test file and the ledger in one commit on `main`, with the skill's footer (`committing.md:32-35`). The message names the gate's red, rung D's rule, the respelling and steps 3 to 5's verdict lines. Push as the repair round's brief says. If the commit meets an `index.lock`, retry once after a few seconds.
8. Report the sentences that the change makes false. I found none current. The history row of R-1368 (`explorations/fortress-gap-ledger-history.md:22057`) and the reports of rungs S, R and the pair-read rung describe the program as it was, and they stay as history.

The repair edits no path that the two stages read: only `ProjectFortress/one_library_tests/` and `explorations/`. So neither the checker count nor the distance stage runs, and the gate's runs at `5456aba7eb` stand ('COUNT SAME   0, declared none', 'DISTANCE SAME   0'). The gate after the repair runs every suite again.

## The batch's respelled test lines, each kept as landed

The respelling ordered above changes a test's program so that the test keeps its key. So here is every line of the batch's test files that changed while its test kept its key, from `git diff --name-status -M cc98657cc4...HEAD` of the test folders. None needs an edit.

| Line | Rung | What it became | The rule that decides it |
|---|---|---|---|
| `ProjectFortress/compiler_tests/XXX6at.test:27-30` | C, `0b73ed09d9` | line 29's pinned error 'Could not assign an expression of type NaturalNumeral[\\1,10,3\\] to field O.s of type String.' at `:29:47` respelled 'Could not check assignment to field O.s' / 'String->() is not applicable to an argument of type NaturalNumeral[\\1,10,3\\].' at `:29:5-49`; the refusal and its count of 6 kept | an assignment to a field is judged as the dotted setter call that it is (the getter probe's finished patch, R-1073, R-1524; the batch record's C point); the line still pins the refusal of that assignment |
| `ProjectFortress/compiler_tests/RuntimeOwnOperationsCompiled.test:4` | T, `1b3d62b267` | `task[0-9]+` respelled `task@[0-9]+`, the trace's value kept | the task class name takes a character that no identifier holds (`NamingCzar.java:1007-1009`; R-1499; T.reserved.1) |
| `ProjectFortress/tests/MethodStaticArgDeclaredDomain.fss:4`, `:22`, `:28` | W1, `5456aba7eb` | `Kinder` declares `kindOf(x: Circle)` at the meet, the comment line and one assertion's message respelled, every asserted value kept | the Meet Rule for dotted methods read with the receivers: an object's own generic `kindOf` beside an inherited plain one has an uncovered meet (R-444; W1.reserved.2) |
| `ProjectFortress/tests/MeetRuleOverlapRefused.test:2` (from `TwoTraitsNoMeetWalk.test:1`) | U, `de341d88bc` | `load_exception_contains=are unrelated ...` widened to a `load_exception_matches` of walk's first refusal or the checker's count of 2; the `A`/`B` pair now follows the arrow pair | rung U's section: a refusal family is one program of several refused pairs, judged on walk by its first refusal and on the compiled path by the checker's count |
| `ProjectFortress/tests/NoDuplicatesShapesRefused.fss` (from the team's `XXXtupleTypeParam3.fss:15-21`, `:29-33`, `:36`, `:39-40`) | U, `de341d88bc` | the valid `A[\T\]`/`B` and `h` declarations and their calls `B.f(3, 4)`, `h(10, 3)` and `h((10, 3, 7))` removed, the refused `g` pair kept beside three new refused pairs | the same section, each case tested once; the removed calls never ran, since walk refuses the program at load at its first pair |

Two changes are not of this kind and are listed only so that the list is whole. `ProjectFortress/compiler_tests/NatArithBeyondRun.test:5-8` (Z) changed its key with its fix, from the defect's `-1` to the refusal (Z.reserved.1). `XXXAsIfAbstractDeclarationRefused.test` (C) and `OverloadedFnValue.fss`, `GenericBesidePlainTwoBounds.fss` and `GenericReturnRuleHoldsWalk.fss` (U, W1) gained cases and kept their lines.

## Ways not taken

- **Drop rung D.** Its rule is the specification's (above), and its trait form is R-1440's, which it was asked to settle. Dropping D would restore an acceptance that the class loader turns into `ClassFormatError` (R-1497).
- **Delete `Grid`'s two-parameter `pick`.** Then the call passes the pair boxed and the test guards nothing (`rung-compiled-pair-read-run-size/SKEPTIC.md:50`).
- **Make the test a refusal test.** That loses R-1368's only guard of the interface's element method. `OneLibraryRunMatrixRead` and `OneLibraryRunViewBelowMatrix` cover `CodeGen.tupleElementsMethods`, the non-generic form. It would also repeat D's `trait W`.
- **Bound `J` by `Index` and keep `String`.** `String` declares no exclusion of `Index` (`FortressLibrary.fsi:1401`, `:2610`), so an object extending both makes an instance at which the pair is ambiguous, and the checker's arm at `TypeAnalyzer.scala:575-577` finds no exclusion.
- **A value type such as `RR64` for the second parameter.** It excludes `Index` too, but a numeral argument can reach `RR64` by coercion (P-46). A program object keeps numerals out of the choice.

## Items left open

- **form** (the coordinator's, the skill). `.claude/skills/fortress-repo/references/tests-running.md:70` asks a change of the checker for `ant testQuick`, the compiler, othercompiler and library tracks. But the onelibrary track's programs also compile through the checker (`:20`, `:116`), and `:69` asks for "all the tests that it reaches". So a refusal of one of their programs first shows at the gate, as here. Settled by `:69`: the line names `ant testOneLibrary` beside testQuick for a checker change.
