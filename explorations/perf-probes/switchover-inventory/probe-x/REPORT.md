<!-- Probe X at climb batch 41's code (`b8fccfd90d`), 2026-12-14: the prelude's three compiled JUnit tracks (2,463 tests) and step 7's 110 prelude-only programs run report-only under `FORTRESS_LIBRARY=one`, every failure classed, and the compiled tests' move onto the one library sized in rungs; run by an Opus worker in a worktree seeded from the base build `/home/user/fortress-base41` (`/home/user/fortress-probex`, detached at `b8fccfd90d`, private caches); no source and no test changed. -->

# Probe X: the prelude's compiled tests under the one library

## In short

- **Everything the brief named ran, whole.** The compiler, othercompiler and library tracks (2,114 + 263 + 86 = 2,463 JUnit tests) ran as `testFast` runs them, but with `FORTRESS_LIBRARY=one`; step 7's 110 prelude-only programs ran under the one library by the gate's own driver. Nothing was left out, and nothing is extrapolated.
- **As run, 978 of 2,463 fail (1,485 pass, 60 %).** 740 of the 911 compiler-track failures are one cascade, R-1299's: once a link fails on a Java import of a prelude-only type (the first is `Compiled2`, which imports `CompilerSystem`), every later link in the same JVM fails with 'FortressBuiltin.StringVector is undefined'. Rerun outside the cascade, 440 of the 552 failing compiler programs pass.
- **Without the cascade, 238 fail and 2,225 pass (90.3 %)**, in line with F-496's 38 of 40. By program, 144 fail:

| class | programs | JUnit tests | what |
|---|---|---|---|
| (a1) R-348's reversed operators | 5 | 13 | `Integer3`, `Integer4`, `ShiftTest2`, `IntSemanticsRungB`, `XXXBoxDotSpellingsRungW` |
| (a2) other prelude-only names or declarations | 27 | 55 | `Character`, `makeCharacter`, `NothingObject`, `GeneratorZZ32`, `<<`/`>>`/`<<<` on integers, `SQCAP` on `Comparison`, `+` on strings, `nanoTime(): RR64`, `substring`, `Equality`'s default `=`, two name collisions |
| (a3) a pinned diagnostic whose text changes | 8 | 8 | `XXX9ad`..`XXX9ag`, `XXX6at`, and three `XXX` texts |
| (a4) an `XXX` test whose pinned failure is gone | 27 | 27 | 14 compiles now succeed, 13 runs now reach their end (`XXXShiftDeclRungI` among them, P-38's) |
| (b) imports `CompilerSystem` | 22 | 34 | `Compiled2*`, `Compiled4*`, `Compiled5*`, `Compiled7`, `Compiled260`, `IntegrationStats` |
| (b2) the prelude's own files, or one imported by name | 6 | 7 | `CompilerBuiltinComponent`/`API`, `CompilerLibrary`'s two, `Compiled6.u`, `MaybeTest16` |
| (c) `JavaString`, `ZZ32Vector`, `StringVector` | 33 | 76 | 23 native-helper tests that bind helpers at `JavaString`, 8 calls of `asJavaString`, `XXXVecCtorLoad`, `DefaultRenderRungS` |
| (d) value differences | 12 | 12 | 10 pin R-76's spaced string juxtaposition (`GenMet*`, `TreapAndTest`); `x^3 = x (x x)` for an `RR64`; `L CMP U` |
| (e) real gaps of the one library | 4 | 6 | R-343, R-1000, R-661, R-701: each held by a row |
| (f) harness or infrastructure | 440 | 740 | R-1299's cascade |
| **total** | **584** | **978** | |

- **Step 7's 110: 107 pass under the one library as written.** The three that fail are real gaps: R-1277, R-747 and one new, drafted below.
- **The move, sized:** about 6 to 8 mechanical rungs, plus 0 to 7 rungs of real gaps, which is **1 to 2 batches** if the 7 gaps move as `XXX` tests and **2 to 3** if each is fixed first. P-38 settles R-348's respelling (5 failing programs here) and the promotion of `XXXShiftDeclRungI`. All the rest is new: 134 programs in the tracks, the 107 list moves, and R-1299.

## 1. What ran, and how

### 1.1 The tree and the settings

- **The tree.** The brief named the base build `/home/user/fortress-base41`, at `b8fccfd90d`, which is built and clean. Its tests' keys name `${FORTRESS_AUTOHOME}/ProjectFortress/compiler_tests` (487 `STATIC_TESTS_DIR` lines), so a test reads its files only in the tree that `FORTRESS_HOME` names. The skill lets a base build run nothing but `old-fortress.sh`'s calls, so I seeded a worktree from it (`seed-worktree.sh /home/user/fortress-base41 /home/user/fortress-probex - b8fccfd90d`, 7 s). That gives the same commit, a copy of the same build, and its `caches-one` with the one library's 14 jars. Every run below used a private copy of that `caches-one` under `/home/user/fortress-probex/tmp/px/`, with `FORTRESS_CACHES` set to it.
- **A track as `testFast` runs it.** `track.sh` beside this report runs the track's class, as `build.xml`'s `fastTrack` does:
  - `java -Xmx768m -Xss32m -Dfortress.junit.reset=false -Dfortress.caches=<private>`;
  - the class path from `bin/fortress_classpath`, which puts `ProjectFortress/build-one` first under the selection;
  - `FORTRESS_CACHES=<private>`, `FORTRESS_THREADS=4`, `JAVA_FLAGS="-Xmx4g -Xss64m ..."`, and `FORTRESS_LIBRARY=one`.
- **The control.** The library track ran under the prelude with the same script, at the same time: `OK (86 tests)`, as at climb batch 41's gate (`fast-library/LibraryJUTest 86`, 0 failures). So the script alone fails nothing.

        explorations/perf-probes/switchover-inventory/probe-x/track.sh /home/user/fortress-probex CompilerJUTest one-compiler one
        Tests run: 2114,  Failures: 911,  Errors: 0        real 10m24.890s
        ... OtherCompilerJUTest one-other one    Tests run: 263,  Failures: 35,  Errors: 0     real 4m55.653s
        ... LibraryJUTest one-library one        Tests run: 86,  Failures: 32,  Errors: 0      real 3m0.944s
        ... LibraryJUTest pre-library prelude    OK (86 tests)                                 real 2m8.046s

The four tracks ran at once on `nproc` 4, Intel(R) Xeon(R) Processor @ 2.30GHz (cpu family 6, model 173), boot 2026-12-14 07:04:07, OpenJDK 25.0.5.1. Another session's work shared the machine (load 4.3 to 5.3 during the reruns). The times are wall times, not measurements.

### 1.2 The cascade, found and removed

In the compiler track, 538 of the failing links print the same error, 'Internally generated library name, in source code NamingCzar.:0:0: FortressBuiltin.StringVector is undefined.' The first comes right after `Compiled2`'s link, which fails on `Library/CompilerSystem.fsi:15`'s `StringVector`, and every link after it fails the same way. Reproduced on two programs:

    FORTRESS_LIBRARY=one FORTRESS_CACHES=<fresh copy of caches-one> bin/fortress link compiler_tests/InferBigOperatorSelfBound.fss     # alone: no error; its run prints PASS
    ... fortress junit compiler_tests/Compiled2.test compiler_tests/InferBigOperatorSelfBound.test                                   # one JVM:
    . link compiler_tests/InferBigOperatorSelfBound Internally generated library name, in source code NamingCzar.:0:0:
        FortressBuiltin.StringVector is undefined.

A second link in a new JVM, with the same caches folder, passes, so the state is held in the JVM, not on disk. This is R-1299, "a compile whose Java import is refused leaves the refusal in its JVM". By reading the code, the state is `ForeignJava.only`, a singleton (`repository/ForeignJava.java:45`) whose `augmentApiMap` adds every foreign api that the JVM has seen to each repository's api map (`repository/GraphRepository.java:167-169`). No run traced it further.

To get each failing program's own verdict, every `.test` that held a failing compiler program (629 files) was run again:

- **The clean batch:** 574 `.test` files in one `fortress junit` JVM (`junit-list.sh`), with no file whose program or keys name `CompilerSystem`, `CompilerBuiltin`, `CompilerLibrary` or `CompilerAlgebra`, or whose program names `JavaString`, `ZZ32Vector` or `StringVector`. My first attempt left in `CompilerBuiltinComponent.test`, which compiles `../LibraryBuiltin/CompilerBuiltin` and poisoned the JVM in the same way (242 lines). So I stopped that run and dropped such files, by the rule above.
- **The rest:** the 55 `.test` files that hold such a program, each in a JVM of its own (`single.sh`).

        junit-list.sh /home/user/fortress-probex b2-clean <574 files>     Tests run: 1236,  Failures: 78,  Errors: 0     real 15m36.949s   (no 'Internally generated' line)
        single.sh /home/user/fortress-probex 0 1 <55 files>              55 JVMs: 192 tests, 93 failures

Every (program, step) that fails in a rerun also failed in the whole track: 168 of them, and no new one. Of the 552 failing programs, 112 fail again and 440 pass. These 440 are class (f), and their 740 JUnit failures come off the count. I took this rerun as the move's measure because the move removes the trigger: the (b), (b2) and (c) programs are respelled or deleted. A program that passed in the whole track was not run again, since the cascade only adds failures.

The other two tracks show no cascade: no 'Internally generated' line, and each failure there has its own cause (section 2).

### 1.3 Step 7's 110

`explorations/compile-ladder/gate/suite-compiled.tsv` holds 110 programs under `prelude`. I made a copy of the list with those 110 lines marked `one`, and ran the gate's own driver over it:

    explorations/coordinator/tools/suite-compiled/run.sh tmp/px/s7/list110.tsv - tmp/px/s7/work tmp/px/s7/out
    LISTED	110	PASS 107	FAIL 3	LEAVES 0	GONE 0
    FAIL	one	tests/FixedWidthOverflowRungB.fss	compile exit 255: File FixedWidthOverflowRungB.fss has 2 errors.
    FAIL	one	tests/GenericMethodOverloadSetWalk.fss	run exit 1: java.lang.ClassCastException
    FAIL	one	tests/emptyLoop.fss	compile exit 255: File emptyLoop.fss has 6 errors.
    real 14m51.491s

The verdicts are in `step7-110-one-b8fccfd90d.tsv`.

### 1.4 The classes

The rules are in `classify.py`. A program takes the first that matches:

1. **(f)**: it failed in the whole track and passes in its rerun.
2. **The hand table**: 31 entries. Each was read in its failure and its source, and names what was read.
3. **(b)**: the program imports `CompilerSystem`.
4. **(b2)**: it compiles the prelude's own files or imports one by name.
5. **(a1)**: R-348's operators appear in the program and an 'Operator ... is not defined' in the failure.
6. **(c)**: the failure names a prelude-only type, or `asJavaString`.
7. **(a4)**: an `XXX` compile that succeeds alone (14 programs, each compiled alone under the one library with no error), or an `XXX` run that prints `REACHED`.
8. **(a2)**: the failure names a prelude-only name.
9. **(d)**: R-76's spaced juxtaposition.

No program is left unclassed. A program's JUnit failures count under its class. The table is `classes-b8fccfd90d.tsv`, and each failing step's first message is in `failures-b8fccfd90d.tsv`.

## 2. The failures, class by class

### (a) The prelude's spellings: 67 programs

- **(a1) R-348's reversed operators: 5 programs.**
  - `Integer3` and `Integer4` (prefix `⊟`, `⊞`, `BOXCROSS`, `BOXDOT`, `DOTCROSS`); `ShiftTest2` (`BOXCROSS`); `IntSemanticsRungB` (`DOTCROSS`, and `<<<`); `XXXBoxDotSpellingsRungW` (`⊞`), the test of R-348 itself.
  - Of the inventory's 11 programs by grep, 7 have a `.test`. `AverageTest` fails first on `floorAverage` and is counted in (a2). `NativeHelperFamilyIntegersCompiled` passes under the one library. The one library declares those operators with the specification's meaning, so its asserts hold either way. That was not checked further.
- **(a2) Other names or declarations only the prelude has: 27 programs.**
  - Prelude-only names: `Character` (4), `makeCharacter` (3), `NothingObject` (2), `GeneratorZZ32` (3), `StringConcatenation`, `floorAverage`, `javaDigit`.
  - Prelude-only operators: `<<`, `>>` and `<<<` on integers (`IntegralOpsRungN`, `ShiftTest`), where the one library has `LSHIFT` and `RSHIFT`; `SQCAP` on `Comparison` (`ComparisonTest1`; `CompilerBuiltin.fsi:671`), where the one library and the specification have `LEXICO`; `+` on two strings (`Compiled3.u`, `Compiled6.bi`).
  - Prelude signatures: `nanoTime(): RR64` (`CompilerBuiltin.fsi:23`), against the one library's `ZZ64` (`FortressLibrary.fsi:2716`), in three tests; the prelude's `String.substring` method; `k.asRR64()` called with parentheses on what the one library declares a getter; `Equality`'s default `=` (`CompilerAlgebra.fss:26`), which the one library declares `abstract` (`FortressLibrary.fsi:74`; `MaybeTest9`).
  - Two name collisions: a program's own `CastError` (`patternMatching1`) and own `Char` (`XXXNativeHelperOwnCharCompiled`) against the one library's.
- **(a3) A pinned diagnostic whose text changes: 8 programs.**
  - `XXX9ad` to `XXX9ag` (`compile_err_equals`): the one library's `Exception` comprises its two kinds, so a direct subtype is refused first.
  - `XXX6at`.
  - `XXXIllFormedTypeAtDeclarationOnce`.
  - `XXXVarargsParamNotItsElement`, whose pin is R-604's text.
  - `XXXWhileGeneratorClause`, which stops first at `NothingObject`.
- **(a4) An `XXX` test whose pinned failure is gone: 27 programs.**
  - 14 compiles succeed where the test expects a refusal: `XXXShiftDeclRungI` (P-38's), four varargs tests (R-604's pins, which the one library's `ImmutableArray` answers), three native-helper tests, `XXXNNGcdLcmRungP`, `XXXNNShiftRungP`, `XXXZZNarrowRungP`, `XXXIfGeneratorClause`, `XXXNumeralEqualsRR32Compiled` and `NumeralNotEqualsFloatCompiled`.
  - 13 runs reach their end: the `XXXPow*CompiledRungE` three, `XXXRange{Eq,In}RungJ`, `XXXSeq{HashBounds,Midpoint}RungO` (R-453's), `XXXRR32EqualityRungV`, and five more.
  - Each closes at the move, by promotion or deletion. Whether each then passes as a positive test was not run.

### (b) `CompilerSystem`: 22 programs

These are the importers of review-queue item 319's set that the tracks run. Each stops at 'StringVector is undefined' in `Library/CompilerSystem.fsi:15`, and its compile and link both fail. The inventory counts 22 run of 27 live. The other five have no `.test`, or are commented out.

### (b2) The prelude's own files: 6 programs

`CompilerBuiltinComponent.test` and `CompilerBuiltinAPI.test` compile `../LibraryBuiltin/CompilerBuiltin`, and two more compile `CompilerLibrary`. `Compiled6.u` and `MaybeTest16` import `CompilerAlgebra` by name. Each stops at 'Type name may refer to: CompilerAlgebra.StandardTotalOrder, FortressLibrary.StandardTotalOrder'. These tests go with the deletion.

### (c) Prelude-only types: 33 programs

- 23 native-helper tests bind helpers at `JavaString` (`NativeHelperFamily*Compiled`, `NativeHelperBindingCompiled`, `NativeHelperProgramArgs*Compiled`, `AnyNativesIntrinsicCompiled`, `FileOpsRaiseCaughtCompiled` and others).
- 7 `SimpleOverload*` and `Compiled0` call `String`'s `asJavaString`.
- `XXXVecCtorLoad` uses `ZZ32Vector`.
- `DefaultRenderRungS` uses `makeStringVector` and the prelude's `None`.
- `HelperRaiseMessageCompiled` calls `makeJavaBufferedReader` with a `String`, which the one library binds at `FlatString`.

Of the moves, these are the least mechanical: a helper bound at `JavaString` must be bound at the one library's carriers.

### (d) Value differences: 12 programs

- **R-76: 10 programs.** `GenMet0` to `GenMet9` but `GenMet7` (9, other track: 'bcat' where `run_out_equals` pins 'b cat'), and `TreapAndTest` ('{0|->Azero1|->Aone…}' where it pins '{0|->Azero 1|->Aone …}'). They pin the prelude's defect R-76, string juxtaposition that inserts spaces. The one library's value is the specification's, so the expected text is respelled.
- **`NumeralMostSpecificCompiled`:** `assert(x^3 = x (x x), "the integer power of an RR64 multiplies: …")` for `x: RR64 = 1.3`. The one library's `^` gives 2.197 and the product gives 2.1970000000000005, on both paths:

      walk:                          x^3=2.197 x(xx)=2.1970000000000005 eq=false
      compiled, FORTRESS_LIBRARY=one: x^3=2.197 x(xx)=2.1970000000000005 eq=false

  The one library's `opr ^(self, b:ZZ32):RR64` binds `simpleDoubleArith.doublePowInt` (`Library/FortressLibrary.fss:512-513`). I found no row for the last-bit difference. The brief's "R-495's `^` last bits" does not match the ledger: R-495 is a dispatch row, FIXED. Which value is right is a decision (questions, below).
- **`ComparisonTest2`:** 'FAIL: Wanted (L CMP U) = L'. `CMP` between two `Comparison` values is the prelude's (`CompilerBuiltin.fsi:676`, "This stuff ought to be provided by StandardPartialOrder"). The one library compiles the call and answers another value. Not traced.

### (e) Real gaps of the one library: 4 programs in the tracks, 3 in step 7

Each was searched with `ledger-find:` before it was classed.

| program | its gap | row |
|---|---|---|
| `ExportVarRungX` | the exported variable collides with the library's `shared` | R-343 (F-496's) |
| `RR64FunctionsRungF` | `round` of an `RR64` refused: the one library declares it only in its component | R-1000 |
| `XXXStridedRangeRungT` | `seq(0:10:3)`: a strided range is a `Range[\ZZ32\]`, no generator; the test pins R-514's prelude text | R-661 |
| `XXXVarargsContractUse` | the code generator refuses a function with a contract once the one library's `ImmutableArray` lets the checker through: 'Don't know how to compile this kind of FnDecl' | R-701 |
| `tests/FixedWidthOverflowRungB.fss` (step 7) | 'Ambiguous coercion in call to operator LSHIFT' on `ZZ64 LSHIFT 31` | R-1277 |
| `tests/emptyLoop.fss` (step 7) | 'ZZ32->()->() is not applicable to any type of the form _->_' on a `for` whose body ends in `fail(...)` | R-747, whose notes give the same message for `maybeTest.fss:36` |
| `tests/GenericMethodOverloadSetWalk.fss` (step 7) | `ClassCastException` at run | none: draft row below |

The new one, narrowed:

    FORTRESS_LIBRARY=one FORTRESS_CACHES=<copy of caches-one> bin/fortress compile GmK.fss; bin/fortress run GmK
    (object Statics: g[\T\](t: T): T = t; g[\T, V\](t1: T, t2: V): V = t2;  run: assert(Statics.g(1, "two"), "two", "k"))
    java.lang.ClassCastException: class fortress.FortressLibrary$ZZ32 cannot be cast to class fortress.FortressLibrary$NaturalNumeral?1,10,1?
    the same with g[\T, V\] alone: PASS;  with z: ZZ32 = 1 and Statics.g(z, "two"): PASS;  under walk: PASS

### (f) Harness or infrastructure: 440 programs, 740 JUnit failures

All of them are R-1299's cascade (section 1.2), and nothing else falls here. The two other tracks and the reruns show no timeout, no lost JVM and no disk fault.

## 3. The move, sized

Unit: a rung. A batch is 4 to 6 rungs. Everything below is an estimate from the counts, not a plan.

| part | programs | kind | rungs |
|---|---|---|---|
| R-348's operators (a1) | 5 | mechanical, the respelling list that P-38 settles | with (a2) and (a3) |
| other prelude spellings (a2) | 27 | mechanical where the one library has the name (`Char`, `Nothing[\T\]`, `LSHIFT`, `LEXICO`, `\|\|`, the getter); about 6 test prelude-only features (`<<<`, `floorAverage`, `javaDigit`, `StringConcatenation`, `GeneratorZZ32`, `substring`) and are rewritten or deleted | (a1) to (a3) together: 1 to 2 |
| pinned diagnostics (a3) | 8 | mechanical: new text | (with the above) |
| `XXX` pins that the one library passes (a4) | 27 | promote or delete each, checking that the positive test passes | 1 |
| `CompilerSystem` importers (b) | 22 | mechanical once item 319 is answered (most likely the one library's `System`) | 1, after the answer |
| tests of the prelude's own files (b2) | 6 | delete with the prelude | in the deletion's landing |
| prelude-only types (c) | 33 | 23 helper bindings at `JavaString` rebound at the one library's carriers; 9 `asJavaString` calls respelled | 1 to 2 |
| value differences (d) | 12 | 10 expected texts respelled (R-76); 2 decisions: `^` of an `RR64`, and `CMP` between comparisons | 1, after the two answers |
| real gaps (e) | 4 + 3 | each its own rung if fixed first: R-343, R-1000, R-661, R-701, R-1277, R-747, the draft; or each moved as an `XXX` test under the one library, inside the rungs above | 0 to 7 |
| step 7's 107 that pass | 107 | the list's library column: one edit | inside any rung |
| the tracks themselves | | `build.xml`'s three tracks run with `library="one"`, and the onelibrary track's first file (`OneLibraryComponents.test`) ahead of them | with the names' flip (N-a of the inventory) |
| R-1299 | 440 / 740 | gone once (b), (b2) and (c) are moved; fixing the row is separate | 0, or 1 to fix it |

- **The move without fixing the gaps:** about 6 to 8 rungs, **1 to 2 batches**.
- **The move with the 7 gaps fixed first:** about 13 to 15 rungs, **2 to 3 batches**.

This replaces the inventory's "1 to 3 batches, unsized".

**What P-38 already settles, and what is new.**

- P-38 settles:
  - R-348's respelling: 5 failing programs here, 13 JUnit failures;
  - R-381 and R-383;
  - `XXXShiftDeclRungI`'s promotion, which section 2 confirms: its compile now succeeds;
  - the search for `shift` binders: none (the inventory).
- New:
  - (a2), 27 programs: prelude spellings beyond R-348's operators;
  - (a3), 8 programs: pinned texts;
  - (a4), the other 26 `XXX` closures;
  - (b), which waits on item 319;
  - (b2);
  - (c), 33 programs, the biggest non-mechanical part;
  - (d), 12 programs, with two decisions;
  - (e), 7 gaps, one without a row;
  - R-1299's cascade, which makes the tracks look three times worse than they are;
  - step 7's 107.

## Defects

The rows that the runs met, all held: R-1299 (the cascade), R-343, R-1000, R-661, R-701, R-1277, R-747, R-76, R-604, R-348, R-453.

**Draft row (e), one new gap**, for the coordinator to file. The brief lets this probe write no ledger. `ledger.py check --rows` passes it except for its `?` number cell. Its run is section 2, (e):

| ? | against the one library a call of an overloaded generic dotted method at a numeral dies at run: with `g[\T\](t: T): T` beside `g[\T, V\](t1: T, t2: V): V` in an object, `Statics.g(1, "two")` raises `ClassCastException`, a `ZZ32` cast to `NaturalNumeral[\1,10,1\]`; walk runs it | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/overloading.tex`, "Overloading Resolution" | `ProjectFortress/tests/GenericMethodOverloadSetWalk.fss` | probe X, the switch-over's test move | siblings: R-495, R-1354, R-957. At b8fccfd90d, `FORTRESS_LIBRARY=one`: `fortress compile` then `run` of a program holding only that object and `assert(Statics.g(1, "two"), "two", "k")` raises it at run; with `g[\T, V\]` alone, or with the argument a `ZZ32` variable, it prints PASS; under walk it passes. The gate's step 7 runs the test under the prelude, where it passes. Not traced: where `T` is fixed at the numeral's type while the argument arrives coerced. Workaround: a typed variable for the numeral. |

**Met and not drafted.**

- `g[\T\](t: T): T` beside `g[\T, V\](t1: T, t2: V): V` as top-level functions is refused at compile under both libraries: 'V is not in the kind env' (`GmM.fss` in the scratch folder). No test of the corpora shows it. R-789 or R-1046's kin, not traced.
- The `^` last-bit difference, class (d), has no row: whether it is a defect waits on the question below.

## Sentences of the specification made false

None: nothing was changed.

## Decisions

1. **A seeded worktree in place of the base build itself.** The tests' keys read files through `FORTRESS_AUTOHOME`, and the skill lets a base build run only `old-fortress.sh`'s calls. So I seeded `/home/user/fortress-probex` from `/home/user/fortress-base41` at the same commit, and ran everything there with private caches. The alternative, `old-fortress.sh junit` over the base build's own test files, would have run in the base build's test folders. No decision of the curator covers it.
2. **The tracks run by their classes, not by `ant`.** `fastTrack` sets `FORTRESS_LIBRARY` from its `library` attribute, empty for these three tracks, so `ant testQuick` cannot select the one library without an edit of `build.xml`. `track.sh` repeats its JVM settings, and the control (86 of 86 under the prelude) shows that they match.
3. **The cascade taken out by a rerun.** The alternative was to count the 740 as the move's cost. They vanish once their trigger is moved. Each failure is classed by its program's own verdict outside the cascade (section 1.2), and the raw count is kept beside it.
4. **Program-level classes**, with JUnit counts beside them. One `XXX` program can fail compile, link and run, and these count once.
5. **`XXX` tests with a vanished failure as (a4)**, not (d) or (e): the move closes them. The pinned failure was the prelude's, or a compiled defect that the one library does not show.
6. **Step 7's three failures counted under (e) only**, apart from the tracks' 144, so the tracks' counts stay those of the 2,463 tests.

## Points to report

The brief's points: what ran (section 1); the pass count (2,225 of 2,463 outside the cascade, 1,485 as run; step 7 107 of 110); the per-class counts (the table above); the sized move and what P-38 settles (section 3); each defect drafted with its run (Defects). All were reached.

## For FACTS

1. **Under the one library, 2,225 of the prelude's 2,463 compiled JUnit tests pass outside R-1299's cascade; as run, 1,485.**
   - The fact: on `b8fccfd90d`, the compiler, othercompiler and library tracks run as `testFast` runs them but with `FORTRESS_LIBRARY=one` fail 911, 35 and 32 tests. 740 of the 911 are R-1299's cascade after `Compiled2`'s failed link on `CompilerSystem`'s `StringVector`. Rerun outside it, 238 fail in 144 programs: (a1) 5, (a2) 27, (a3) 8, (a4) 27, (b) 22, (b2) 6, (c) 33, (d) 12, (e) 4.
   - Limits: one run at `FORTRESS_THREADS=4`. A program that passed in the whole track was not rerun. The (a4) tests were not run as positive tests.
   - The choice a later worker would get wrong: reading the 978 failures as the move's size, or running the moved tracks in one JVM while a (b), (b2) or (c) test stays in them.
   - The number a decision rests on: 144 programs, 117 of them mechanical or closing, 33 the helper bindings, 7 real gaps with step 7's (R-343, R-1000, R-661, R-701, R-1277, R-747 and the draft).
   - Evidence: `track.sh`, `junit-list.sh` and `single.sh` beside this report, with the commands of section 1. Measured on `nproc` 4, Intel Xeon @ 2.30GHz, family 6, model 173, boot 2026-12-14 07:04:07, OpenJDK 25.0.5.1. Detail: sections 1 and 2; the classes in `classes-b8fccfd90d.tsv`.
2. **Step 7's 110 prelude-only programs: 107 pass under the one library as written.**
   - The three that fail: R-1277 (`FixedWidthOverflowRungB`), R-747 (`emptyLoop`) and the draft row (`GenericMethodOverloadSetWalk`).
   - The choice a later worker would get wrong: reading the list's `prelude` column as "fails under the one library". Its header says "as last tried".
   - Evidence: `suite-compiled/run.sh` over the list with the 110 marked `one`: `LISTED 110 PASS 107 FAIL 3`. Detail: section 1.3, and `step7-110-one-b8fccfd90d.tsv`.
3. **R-1299's cascade, measured at the scale of a whole track.**
   - The fact: one `CompilerSystem` importer's failed link makes 538 later links of the compiler track fail, 740 JUnit tests in all.
   - The trigger: a compile or link that reads `CompilerSystem`, or the prelude's own `CompilerBuiltin` (`CompilerBuiltinComponent.test` did it too).
   - Its row: R-1299, whose notes say "217 compiler-track tests" from an `XXX` test; this run adds a second trigger.
   - Evidence: section 1.2's two-test run.

F-496 stands: its 38 of 40 matches the 90.3 % outside the cascade, since it ran each test alone.

## Commands

- `track.sh <tree> <class> <label> <one|prelude>`: one compiled JUnit track's class, as `fastTrack` runs it, under the chosen library, with a private caches folder `<tree>/tmp/px/caches-<label>`.
- `junit-list.sh <tree> <label> <list>`: one `fortress junit` JVM over a list of `.test` files under the one library, with private caches.
- `single.sh <tree> <worker> <n> <list>`: each `.test` of the list, in a JVM of its own, for worker `<worker>` of `<n>`.
- `failures.py <log> [tsv]`: the failing steps of any of these logs, by JUnit's own failure list.
- `testmap.py <ProjectFortress> <dir>...`: each program and its `.test` file.
- `classify.py <ProjectFortress> <out> <track tsvs> -- <rerun tsvs>`: the classes.
- Step 7's prelude-only programs under the one library: copy `suite-compiled.tsv` with the `prelude` lines marked `one`, then `suite-compiled/run.sh <copy> - <work> <out>`.

## Rules for the skills

- **A compiled track cannot run under the one library through `ant`.** `fastTrack`'s `library` attribute sets `FORTRESS_LIBRARY` for the track, and it is empty for the prelude's three. Run the class directly, as `track.sh` does. Evidence: `build.xml`'s `fastTrack` macro and the control run.
- **The prelude's compiled tests run only in the tree they are in.** Their keys name `${FORTRESS_AUTOHOME}/ProjectFortress/...`, so a test cannot be run from a copy against another build. Seed a worktree from the base build instead. Evidence: 487 `STATIC_TESTS_DIR` lines in the four corpora.
- **In one JVM under the one library, put no test that reads the prelude before other tests.** A test that compiles or links `CompilerSystem` or `CompilerBuiltin` fails every later link in the JVM (R-1299). Evidence: section 1.2.

## Questions for the curator

1. **`RR64`'s integer power: the one library's `Math.pow` value (2.197 for `1.3^3`), or repeated multiplication (2.1970000000000005), which `NumeralMostSpecificCompiled` asserts?** Default: the one library's value, with the test's assert respelled. Evidence: section 2, (d).
2. **`CMP` between two `Comparison` values, which the prelude declares, "ought to be provided by StandardPartialOrder": keep the one library's answer and respell `ComparisonTest2`, or delete the test with the prelude?** Default: delete with the prelude, since the specification declares no such operator. Not checked in the specification beyond `advanced-lib/comparison.tex`'s `LEXICO`.
3. **The 7 real gaps: fix each before the move, or move each as an `XXX` test under the one library?** That choice is the difference between 1 to 2 and 2 to 3 batches. Default: move as `XXX` tests, since none is on microGPT's path.
4. **Review-queue item 319, `CompilerSystem`**, which (b)'s 22 programs wait on, is still unanswered.
