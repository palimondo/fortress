# Rung Y: the one library's run-time names (rows 1101, 1102, 1103)

- problem: explorations/compile-ladder/plan-36/probes/fixes-36.md:30-40 (section 3: 'REACHED', then 'java.lang.NoSuchMethodError' for OneLibraryGenericAsString; 'FAIL: the caught IntegerOverflow is the object IntegerOverflow', then '... with string Bogus value from FValue.asString()' for OneLibraryHelperRaiseSingleton)
- spec: Specification/basic/objects.tex:213-217 ("Object Declarations": "A singleton declaration declares a sole, stand-alone, singleton object", row 1103); Specification/basic/expressions/field-access.tex, "Dotted Field Accesses" (row 1101); none for row 1102: the specification does not say how a program's abrupt completion is reported (grep -rn -i 'uncaught exception' Specification --include=*.tex prints only comprehensions.tex:19 and atomic.tex:63, neither on a report)
- precedent: ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:5184-5196 (the code generator keeps an object's one instance in its static field ONLY, NamingCzar.SINGLETON_FIELD_NAME, NamingCzar.java:131); ProjectFortress/src-one/fortress/FortressLibrary.java:18-24 (the stub interfaces of the one library's traits that the second set's classes name)
- deviation: the second set's FException takes the text of the exception's asString where it is made, not where it is reported (src-one/.../FException.java:32-42), since the report runs outside the task pool (MainWrapper.java:125); the first set's FException is unchanged
- deviation: Utility.makeFortressException is one class for both sets, so the prelude's helper raise also gives the object itself (ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/Utility.java:46-56)
- historical: ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/Utility.java:46-88 (added 2012-07-19 at 5a68404fdf, its raise by getConstructor() at :47 there)

## What changed and why

Commit 52efa47178 on wip/rung-one-library-run-time-names (fork Y1 of CLIMB-BATCH-36.md, "Forks the batch takes"; item 617, the type of FValue.asString in each set, not consequential).

1. Row 1101. The second set's `FValue.asString` is typed at the one library's `String`, `fortress.FortressLibrary.String`, not at `FValue` (`ProjectFortress/src-one/com/sun/fortress/compiler/runtimeValues/FValue.java:26-28`). A generic body at `U extends ZZ32` calls `asString()Lfortress/FortressLibrary$String;` on the payload class `FZZ32` (the run's message: 'NoSuchMethodError: 'fortress.FortressLibrary$String com.sun.fortress.compiler.runtimeValues.FZZ32.asString()''). The payload class is compiled once, against the first set, so the JVM resolves the call in its superclass, the second set's `FValue`; with that descriptor there, resolution succeeds and dispatch selects the `asString` getter that the code generator wrote in the one library's `ZZ32` class. The payload classes are not edited. The stub `fortress/FortressLibrary.java` gains `interface String` with `asString()` and `asFlatString()` (`src-one/fortress/FortressLibrary.java:12-16`), whose descriptors are those of the jar's `fortress.FortressLibrary$String` (javap of the one library's jar: 'public abstract fortress.FortressLibrary$String asString();', '... asFlatString();'). `MutableFValue.asString` in the second set is typed so too (`src-one/.../MutableFValue.java:38-40`).
2. Row 1102. With `asString` typed at the library's `String`, every one-library object's getter `asString` now overrides `FValue.asString` (the exception's getter answers the library's `String`: javap 'public fortress.FortressLibrary$String asString();' in `FortressLibrary$IntegerOverflow`). `FValue.toString` gives the text of `asString`; where a string's `asString` is the string itself, as a `CatString`'s, it takes the text of `asFlatString`, so it does not recurse (`src-one/.../FValue.java:30-42`; the ledger's note on row 1102 had the recursion as a `StackOverflowError`). The second set's `FException` reports `error`'s text, taken in its constructor (`src-one/.../FException.java:28-47`): the library's `asString` can run library code (`FailCalled`'s `"FAIL: " s` reads `String`'s `var maxLeafSize`), which needs a task thread; the report is printed by `MainWrapper.main` outside the pool. My first form read the text in `toString`, and the long fail's run died: 'java.lang.ClassCastException: class java.lang.Thread cannot be cast to class com.sun.fortress.runtimeSystem.FortressTaskRunner', at 'BaseTask.inATransaction(BaseTask.java:256)' ... 'FException.toString(FException.java:36)' ... 'MainWrapper.main(MainWrapper.java:125)' (`FORTRESS_LIBRARY=one ../bin/fortress run OneLibraryUncaughtLongFail`, by hand, on that first form). The constructor already concatenated `v.asString()` into its message on the base, so the work per raise is the same call.
3. Row 1103. `Utility.makeFortressException(name)`, and `(name, msg)` for an exception without a constructor over the library's `String`, give the object's one instance, the class's public static field `ONLY` of its own type, and fall back to the constructor without parameters for a class without one (`ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/Utility.java:40-56`, `:70`, `:88`). javap of the one library's jar shows the field: 'public static final fortress.FortressLibrary$IntegerOverflow ONLY;'. `Utility` is one class that both sets use, so the prelude's raise changes too.

## The runs

Failing, on the base's code, before any build of the edit (the tree at 557de08c7d with the tests only edited):

    echo "Expected failure: OneLibraryRunGenericAsString red, its run dying with java.lang.NoSuchMethodError on FZZ32.asString after REACHED, no PASS; OneLibraryRunHelperRaiseSingleton red, 'FAIL: the caught IntegerOverflow is the object IntegerOverflow', no PASS; OneLibraryUncaughtRaise red, run_err_contains unmet, its report 'with string Bogus value from FValue.asString()'; OneLibraryUncaughtLongFail red, run_err_WImatches unmet, its report the same placeholder; the compile tests and OneLibraryComponents green"
    FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base ProjectFortress/one_library_tests OneLibraryComponents.test OneLibraryGenericAsString.test OneLibraryHelperRaiseSingleton.test OneLibraryRunGenericAsString.test OneLibraryRunHelperRaiseSingleton.test OneLibraryUncaughtRaise.test OneLibraryUncaughtLongFail.test   (started 2026-11-29T18:03:45Z)

    Caused by: java.lang.NoSuchMethodError: 'fortress.FortressLibrary$String com.sun.fortress.compiler.runtimeValues.FZZ32.asString()'
    FAIL: the caught IntegerOverflow is the object IntegerOverflow
    FortressException: class fortress.FortressLibrary$IntegerOverflow with string Bogus value from FValue.asString()
    FortressException: class fortress.FortressLibrary$FailCalled with string Bogus value from FValue.asString()
    Tests run: 22,  Failures: 4,  Errors: 0

The prelude's test, on the old code (the edit built in the tree):

    echo "Expected failure: HelperRaiseSingletonCompiled red on the old code, its run printing 'FAIL: the caught IntegerOverflow is the object IntegerOverflow' and no PASS; its link green"
    explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base36b <tree>/tmp/rung-one-library-run-time-names/old-caches junit <tree>/ProjectFortress/compiler_tests/HelperRaiseSingletonCompiled.test   (2026-11-29T18:21:35Z)

    . link .../compiler_tests/HelperRaiseSingletonCompiled  OK (time = 4778ms)
    . run .../compiler_tests/HelperRaiseSingletonCompiled (456ms) FAIL:  the caught IntegerOverflow is the object IntegerOverflow
    Tests run: 2,  Failures: 1,  Errors: 0

Passing, on the final code (52efa47178's code; ant compileAll, then):

    FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh fix2 ProjectFortress/one_library_tests OneLibraryComponents.test OneLibraryGenericAsString.test OneLibraryHelperRaiseSingleton.test OneLibraryRunGenericAsString.test OneLibraryRunHelperRaiseSingleton.test OneLibraryUncaughtRaise.test OneLibraryUncaughtLongFail.test OneLibraryCatchHelperRaises.test
    FortressException: class fortress.FortressLibrary$IntegerOverflow with string Integer Overflow
    OK (24 tests)

    ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh prelude ProjectFortress/compiler_tests FileOpsRaiseCaughtCompiledLink.test FileOpsRaiseCaughtCompiled.test HelperRaiseMessageCompiled.test NumeralCoercionRaisesCompiled.test HelperRaiseSingletonCompiled.test   (after the library order, five compiles rc=0)
    OK (9 tests)

    ant testOneLibrary
    [junit] Tests run: 52, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 366.792 sec
    BUILD SUCCESSFUL

The JVM's verifier is on in every run: no `-Xverify` or `-noverify` in `bin/run`, `bin/fortress` or `FileTests.java` (grep prints nothing). The compiled tests of exceptions, `git ls-files 'ProjectFortress/compiler_tests/*Raise*.test' 'ProjectFortress/compiler_tests/*Exception*.test'`, are the four of the prelude run above with the new `HelperRaiseSingletonCompiled.test`; all pass in one JVM. Walk calls the same `Utility` from its helpers; `harness-one.sh` on `tests/FixedWidthOverflowRungB.fss`, `tests/ChooseHelperWalk.fss` and `tests/NativeHelperReaderWalk.fss` gives 'OK (3 tests)' on the final code.

## The tests

- `one_library_tests/OneLibraryRunGenericAsString.test`, promoted from `XXXOneLibraryRunGenericAsString.test` (git mv): `run`, `run_out_contains=PASS`; its program `OneLibraryGenericAsString.fss` now asserts `bracketed[\ZZ32\](5) = "<5>"`.
- `one_library_tests/OneLibraryRunHelperRaiseSingleton.test`, promoted from `XXXOneLibraryRunHelperRaiseSingleton.test`: `run`, `run_out_contains=PASS`; the program unchanged.
- `one_library_tests/OneLibraryUncaughtRaise.test`: the pinned report is now '... with string Integer Overflow', the exception's own `asString` (`Library/FortressLibrary.fss:2039-2041`); the program's comment says so.
- `one_library_tests/OneLibraryUncaughtLongFail.fss`/`.test`, new: an uncaught `fail` of a 603-character concatenated string; `run_err_WImatches=.*with string FAIL: (abcdefghij){60}END.*`. It checks the report of a `CatString` text, the recursion that row 1102's note names, and the report outside the task pool.
- `compiler_tests/HelperRaiseSingletonCompiled.fss`/`.test`, new: under the prelude, `catch e IntegerOverflow => e === IntegerOverflow` after a `ZZ32` sum's overflow (`CompilerBuiltin.fss:673`, `jIntOverflowingAdd`).

No `XXX` test is added, so none is shown red on a deliberate fix.

## Where the fix belongs, and the precedent search

The brief's files: `compiler/runtimeValues/Utility.java`, `FValue.java`, `MutableFValue.java` and their copies under `src-one`; `compiler.md`, "The compiler's prelude, until the switch-over": the classes that name a library's types come in two sets. The first set's `FValue` already types `asString` at its library's `String` (`ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/FValue.java:21`, 'public fortress.CompilerBuiltin.String asString()'); the second set's now follows it at the one library's. The stub of `fortress/FortressLibrary.java` follows its own four interfaces (`src-one/fortress/FortressLibrary.java:18-47`) and the prelude's stub `src/fortress/CompilerBuiltin.java`, which declares `interface String`. For the singleton, the code generator's field `ONLY` is the only home of an object's one instance; the run time reads no other (grep -rn 'getField("ONLY")' src/com/sun/fortress prints nothing before the edit). No precedent repaired the same defect, so there are no other sites to count; `Utility` has two raises without a message, both changed (`:70`, `:88`).

Ways the language and the run time offer, for each fix:
- 1101: (a) type the second set's `FValue.asString` at the library's `String` (taken); (b) add a bridge to each payload class, which are compiled once against the first set and cannot name the one library's classes; (c) have the code generator name the object's class, not the payload class, as a generic body's receiver: the code generator is out of the rung's files; (d) a second set of payload classes: seven more files in `src-one` against the brief's "the payload classes only where row 1101's method lives".
- 1102: (a) the report's text taken in the constructor, in the task (taken); (b) taken in `toString`, which died outside the pool (above); (c) run the report inside a task in `MainWrapper`: a change of the runtime system beyond the brief's files; (d) the `CatString` recursion stopped by calling `asFlatString` (taken), against (e) a walk of the `CatString`'s two halves in Java, which repeats the library.
- 1103: (a) read the field `ONLY` (taken); (b) a table of singletons in `LibraryNames`, per set: the field already holds it; (c) the code generator calling the exception's object at the helper's site: the helpers are Java, raised by name.

## What the specification settles

Row 1103: `objects.tex:214-217`, a singleton declaration declares a sole object; the raise now gives it. Row 1101: `field-access.tex`, "Dotted Field Accesses": `u.asString` is the getter's call on the value. Row 1102: silent; the report follows the prelude's form, the exception's `asString`, and walk's.

grep -rn '~1101\|~1102\|~1103' Specification --include=*.tex prints nothing: no sentence of the specification names the three rows.

## Programs run old against new

- The four one-library tests and `HelperRaiseSingletonCompiled`, through the harness, on the base and on the fix (above).
- The suite on the compiled path (brief, step 10): `tmp/rung-one-library-run-time-names/suite-list.tsv`, the 18 programs of `tests/` that stopped at run under the one library in `explorations/compile-ladder/suite-compiled-2026-11-24/programs.tsv` and are not in `explorations/compile-ladder/gate/suite-compiled.tsv`, each under both libraries: `explorations/coordinator/tools/suite-compiled/run.sh <list> - tmp/.../suite tmp/.../suite-out` printed 'LISTED	36	PASS 0	FAIL 36'. None passes, so the gate's list gains none. The one library's reports now give the exceptions' own text, as 'FortressException: class fortress.FortressLibrary$CastError with string Cast error' (tests/XXXTupleSevenRungS.fss) and '... MatchFailure with string Match failure' (tests/XXXcaseTest.fss), where the run of 2026-11-24 had 'with string Bogus value from FValue.asString()' (its analysis.txt:234-236). The run exits 1 because every program of the list is listed; the list is mine, not the gate's.

## The stages

None, as the rung's section says; Y runs neither stage. The edit changes no checker, no code generator and no library text: `git diff --name-only 557de08c7d..HEAD` is `ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/Utility.java`, four files under `ProjectFortress/src-one/` and tests under `ProjectFortress/one_library_tests/` and `ProjectFortress/compiler_tests/`, with this folder.

STAGE_BLIND, the files edited: `ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/Utility.java`; `ProjectFortress/src-one/com/sun/fortress/compiler/runtimeValues/FValue.java`, `MutableFValue.java`, `FException.java`; `ProjectFortress/src-one/fortress/FortressLibrary.java`. Beyond the files that the brief names: `src-one/.../FException.java` (the report, row 1102) and `src-one/fortress/FortressLibrary.java` (the stub interface that the new type names).

## Sentences the change makes false

- Specification: none (the grep above; no Appendix I Effect or note names these behaviours).
- Skill text, for the skill writer: `.claude/skills/fortress-repo/references/compiler.md:50` (row 1101) and `:51` (row 1102), in "What the compiled path cannot compile yet", and `:153` (row 1103, "against either library ... a second instance"), in "Traps of the compiled path".
- Record: FACTS.md F-336 ("and so is a second instance of the object (row 1103)"), F-396 (its list of departures names rows 1101, 1102 and 1103), F-353 ("except for the asString bridge ... (row 1101)"); record.md gives the new text.

## Points to report

- Each fix as made: `Utility.singletonException`, `makeFortressException(String, String)` and `makeFortressException(String)` (`ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/Utility.java:46-56`, `:70`, `:88`), one class for both sets; second set: `FValue.asString` and `FValue.toString` (`src-one/.../FValue.java:26-42`), `MutableFValue.asString` (`src-one/.../MutableFValue.java:38-40`), `FException(FValue)`, its new private constructor and `toString` (`src-one/.../FException.java:28-47`), the stub `FortressLibrary.String` (`src-one/fortress/FortressLibrary.java:12-16`). First set: no class changed but the shared `Utility`.
- The expected failures promoted: `XXXOneLibraryRunGenericAsString` and `XXXOneLibraryRunHelperRaiseSingleton`, each failing on the base and passing after, the verifier on (the runs above).
- The onelibrary track: `ant testOneLibrary`, 'Tests run: 52, Failures: 0, Errors: 0', BUILD SUCCESSFUL, on 52efa47178's code.
- The files edited for STAGE_BLIND, and the two beyond those named (above).

None holds the push: every step is a commit that a later one can take back, and none acts against a decision on record.

## Decisions

1. The second set's `asString` typed at the one library's `String` through a stub interface in `src-one/fortress/FortressLibrary.java`, not bridges in the payload classes, not a code-generator change, not a second set of payload classes (fork Y1; the payload classes are compiled once against the first set; the code generator is outside the brief's files).
2. The report's text taken in `FException`'s constructor, not in `toString`, not by a task in `MainWrapper` (the measured `ClassCastException` outside the pool, above).
3. `FValue.toString` reads `asFlatString` where `asString` is the value itself, not a Java walk of a `CatString` (`String`'s getter `asFlatString`, `Library/FortressLibrary.fsi:2590`, in the jar's interface).
4. The singleton read from the field `ONLY` of the class's own type, with the constructor kept as the fallback, not a table in `LibraryNames` (the code generator's field is the object's one instance, `CodeGen.java:5184-5196`).
5. The prelude's raise changed with the one library's, as `Utility` is shared, and a prelude test added, not a split of `Utility` into the two sets (row 1103's claim is "on the compiled path", both libraries; walk answers true).
6. The first set's `FValue`, `MutableFValue` and `FException` left as they are: the prelude's strings are `FJavaString`s, whose `toString` gives the text, and its `asString` is already typed at its `String` (the brief: the first set must stay the prelude's).
7. The promoted run tests keep the existing three-file pair (`OneLibraryGenericAsString.test` compiles, the renamed run file runs), not one file with `compile` and `run`, so that the program's compile test stays as it was.
8. A new test for the `CatString` report (`OneLibraryUncaughtLongFail`), as the ledger's note on row 1102 names the recursion and my first form met the task-thread failure there.
9. The suite list's candidates: the one library's run-phase stops of 2026-11-24, not the 196 link stops of row 1091, which batch 36's rung C repaired and which my change does not reach before their links.

## Defects and their homes

- Row 1101 (generic `asString`): home 1, `one_library_tests/OneLibraryRunGenericAsString.test`.
- Row 1102 (the placeholder report): home 1, `one_library_tests/OneLibraryUncaughtRaise.test` and `OneLibraryUncaughtLongFail.test`.
- Row 1103 (a second instance): home 1, `one_library_tests/OneLibraryRunHelperRaiseSingleton.test` and `compiler_tests/HelperRaiseSingletonCompiled.test`.
- The task-thread failure of a report read outside the pool: met only by my first form, never landed; home 1, `OneLibraryUncaughtLongFail.test` holds it.
- No new defect: each of the 36 suite failures is a stop of another kind that this change does not reach (an `AbstractMethodError`, `spawn`, a cast or match failure, a program's own `FAIL`, a refusal at compile); only the text of the one library's reports changed, from the placeholder to the exception's own.

## Provenance of this run

One launch worked the rung: the worktree did not exist at the start (`ls` refused it). The seed exited 0.
