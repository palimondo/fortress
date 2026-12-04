<!-- The record-landing workflow's evidence of the entries: each FACTS and POSITIONS entry that 557de08c7..dcd3f310e added, changed or removed (the batch 36b, landed at c1e4e3085, and the landing's own steps to dcd3f310e), written by evidence.py. -->

# The entries that the range changed

- The batch, 557de08c7..c1e4e3085: 10 entries: F-53, F-240, F-324, F-336, F-353, F-396, F-401, F-403, F-410, F-411
- After the landing, c1e4e3085..dcd3f310e: 0 entries
- Now over 600 characters: 10 of 10: F-53, F-240, F-324, F-336, F-353, F-396, F-401, F-403, F-410, F-411

Each entry below: its size at the base, at the landing and now, its section now, its line at the base and now, the history blocks of the range (oldest first, each with who wrote it and its note), and the report sections that it or a block cites, as numbers [S1], [S2] ... into the last part, "The cited sections". Print an entry's whole history with `facts-extract.sh 'history:F-N'`.

## F-53, changed

- Size: at the base 1376 characters; at the landing 1377 characters; now 1377 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-53 **At the last landed gate, climb batch 36's, the distance to the switch-over is 0 errors and the checker count is 0.** The distance counts the compiled checker's distinct errors over fourteen components of the interpreter's library and their apis: twelve, and `List`'s two imports, `CovariantCollection` and `OneShotFlag` (F-288). It runs every checker stage of each component whatever the earlier stages reported, and classes the errors by root cause (F-54). At that gate it checks `value object Char` to its end, with no crash (F-334). The checker count checks only the `FortressLibrary` component, with the apis it imports, and each unit stops at its first failing checker stage; the component's run ends clean, which the count stage reads as 0 (`tools/checker-count/run.sh`), and nothing crashes (F-233). A rise in either is reported and turns no gate red on its own; the count stage can still turn the gate red on the faults that F-66 names, such as a crash that no rung listed (P-39). A rung measured by either takes the last landed gate's tables as its starting values: that batch's `compile-ladder/climb-batch-<N>/gate/distance.txt` and `checker-count.txt`, and the per-site list `compile-ladder/gate/distance-sites.tsv`, which holds the last landed gate's sites, none now (the `coordinator` skill's `references/batch.md`, "The checker count and the distance").

Now:

- F-53 **At the last landed gate, climb batch 36b's, the distance to the switch-over is 0 errors and the checker count is 0.** The distance counts the compiled checker's distinct errors over fourteen components of the interpreter's library and their apis: twelve, and `List`'s two imports, `CovariantCollection` and `OneShotFlag` (F-288). It runs every checker stage of each component whatever the earlier stages reported, and classes the errors by root cause (F-54). At that gate it checks `value object Char` to its end, with no crash (F-334). The checker count checks only the `FortressLibrary` component, with the apis it imports, and each unit stops at its first failing checker stage; the component's run ends clean, which the count stage reads as 0 (`tools/checker-count/run.sh`), and nothing crashes (F-233). A rise in either is reported and turns no gate red on its own; the count stage can still turn the gate red on the faults that F-66 names, such as a crash that no rung listed (P-39). A rung measured by either takes the last landed gate's tables as its starting values: that batch's `compile-ladder/climb-batch-<N>/gate/distance.txt` and `checker-count.txt`, and the per-site list `compile-ladder/gate/distance-sites.tsv`, which holds the last landed gate's sites, none now (the `coordinator` skill's `references/batch.md`, "The checker count and the distance").

History blocks of the range:

- Written by the commit stage: 2026-11-29 21:44Z · rewritten · by climb batch 36b commit stage: the last landed gate is climb batch 36b's: compile-ladder/climb-batch-36b/gate/distance.txt lines 2 and 12 (#total 0, #crash none) and checker-count.txt (total 0)

Report sections that the entry cites: [S1] `references/batch.md`, "The checker count and the distance".

## F-240, changed

- Size: at the base 2201 characters; at the landing 2204 characters; now 2204 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-240 **The checker's count stage takes about 65 s and its distance stage 117 s at the last landed gate, climb batch 36's.** At climb batch 15b's gate they took 325 s and 1,075 s; the solver's memos (F-235) make most of the difference, not load. Its rise from about 90 s at climb batch 21b's gate is the `FortressLibrary` component's check now run to its end, past its cleared type errors into the export check, not load: rung runs that stopped at those errors took 91 s and 99 s, runs past them 149 s and 151 s, one run each. Since climb batch 21b the checker checks every symbolic operator (F-281), which costs the count stage about 15 to 25 % by its rung's timings of its base and its head in one session. From climb batch 22's gate to climb batch 26's it stayed between about 150 s and 180 s. The count table records no seconds, so its time is the file times of the gate's log; the distance stage (`FortressLibrary` 75 s), over fourteen components, ran at a start load of 0.29, then beside the first minutes of `testFast`, so its time is one under that suite's load, against 130 s (85 s) at 0.55 at climb batch 35b's. Both stages about halved at climb batch 27's gate, and no run measured why: each gate ran each stage once, and neither the emptied `Number` (F-324) nor the distance's check stopped at `Char` (F-54) is shown to be the cause. Load can lengthen a stage more than twofold: climb batch 16's merged code took 217 s for the distance stage at its gate, at a load average of 3.3, and nearly the same code took 574 s at 4.6 to 5.3. So a time compares only with one taken under a like load. Source: the file times of the gate's log and `compile-ladder/climb-batch-36/gate/distance.txt`. Detail: `reviews/batch-31-review.md`, section 4; `reviews/batch-32-review.md`, section 4; `reviews/batch-27-review.md`, section 2; `reviews/batch-26-review.md`, section 2; `reviews/batch-25-review.md`, section 2; `reviews/batch-24-review.md`, section 2; `reviews/batch-23-review.md`, section 2; `reviews/batch-22c-review.md`, section 2; `reviews/batch-22-review.md`, section 2; `reviews/batch-21b-review.md`, section 2; `reviews/batch-17-review.md`, section 1; `reviews/batch-16-review.md`, section 2.

Now:

- F-240 **The checker's count stage takes about 140 s and its distance stage 188 s at the last landed gate, climb batch 36b's.** At climb batch 15b's gate they took 325 s and 1,075 s; the solver's memos (F-235) make most of the difference, not load. Its rise from about 90 s at climb batch 21b's gate is the `FortressLibrary` component's check now run to its end, past its cleared type errors into the export check, not load: rung runs that stopped at those errors took 91 s and 99 s, runs past them 149 s and 151 s, one run each. Since climb batch 21b the checker checks every symbolic operator (F-281), which costs the count stage about 15 to 25 % by its rung's timings of its base and its head in one session. From climb batch 22's gate to climb batch 26's it stayed between about 150 s and 180 s. The count table records no seconds, so its time is the file times of the gate's log; the distance stage (`FortressLibrary` 119 s), over fourteen components, ran at a start load of 0.38, then beside the first minutes of `testFast`, so its time is one under that suite's load, against 117 s (75 s) at 0.29 at climb batch 36's. Both stages about halved at climb batch 27's gate, and no run measured why: each gate ran each stage once, and neither the emptied `Number` (F-324) nor the distance's check stopped at `Char` (F-54) is shown to be the cause. Load can lengthen a stage more than twofold: climb batch 16's merged code took 217 s for the distance stage at its gate, at a load average of 3.3, and nearly the same code took 574 s at 4.6 to 5.3. So a time compares only with one taken under a like load. Source: the file times of the gate's log and `compile-ladder/climb-batch-36b/gate/distance.txt`. Detail: `reviews/batch-31-review.md`, section 4; `reviews/batch-32-review.md`, section 4; `reviews/batch-27-review.md`, section 2; `reviews/batch-26-review.md`, section 2; `reviews/batch-25-review.md`, section 2; `reviews/batch-24-review.md`, section 2; `reviews/batch-23-review.md`, section 2; `reviews/batch-22c-review.md`, section 2; `reviews/batch-22-review.md`, section 2; `reviews/batch-21b-review.md`, section 2; `reviews/batch-17-review.md`, section 1; `reviews/batch-16-review.md`, section 2.

History blocks of the range:

- Written by the commit stage: 2026-11-29 21:44Z · rewritten · by climb batch 36b commit stage: count stage 138 s from the file times of the gate's log (checker-count/javac.txt to run.txt); distance stage from compile-ladder/climb-batch-36b/gate/distance.txt lines 1, 13 and 14 (fourteen components, #seconds 188, FortressLibrary 119, load at start 0.38); compared against climb batch 36's 117 s (75 s) at 0.29

## F-324, changed

- Size: at the base 1165 characters; at the landing 1412 characters; now 1412 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-324 **The one library's `Number` declares nothing; each number type declares its own `asFloat` and an `=` at each number type it coerces from or into.** It builds P-160's second step and P-165, but for P-165's name: the types declare `asFloat`, not the getter `asRR64` (no row). `Number`'s `comprises` clause, `asFloat`, `=` and `exactValue` are struck (`Library/FortressLibrary.fss:381-382`, `.fsi:289-290`); the nine types declare `asFloat` in their apis; 42 declarations give a pair of `=` for each of the 21 coercions, so two numbers of different types compare by value where a coercion joins them, and otherwise by the fallback `a SEQV b` or a written `asFloat(x) = y`; the vector norm is declared at each of the eight types; the reflective generator chooses among the five former listed types. A program's own number type compares by its own `=` or by the fallback. Gated by `tests/NumberOwnTypeNoAsFloatWalk`, `NumberEqualityOwnTypeWalk`, `NumberMixedEqualityWalk`, `VectorNormElementTypesWalk`, `NumberOwnTypeArrayWalk`, `NumberOpenTraitPlusBesideArrayWalk` and the team's `ReflectiveQuickCheckTest`. Detail: `compile-ladder/rung-number-open/REPORT.md`.

Now:

- F-324 **The one library's `Number` declares nothing; each number type declares its own getter `asRR64` and an `=` at each number type it coerces from or into.** It builds P-160's second step and P-165. `Number`'s `comprises` clause, `asFloat`, `=` and `exactValue` are struck (`Library/FortressLibrary.fss:381-382`, `.fsi:289-290`); the eight types declare `getter asRR64(): RR64` in their apis, `QQ`'s abstract (`Library/FortressLibrary.fsi:321`, `:412`, `:521`, `:585`, `:657`, `:727`; `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:65`, `:131`), and no `asFloat`; 42 declarations give a pair of `=` for each of the 21 coercions, so two numbers of different types compare by value where a coercion joins them, and otherwise by the fallback `a SEQV b` or a written `x.asRR64 = y`; the vector norm is declared at each of the eight types; the reflective generator chooses among the five former listed types. A program's own number type compares by its own `=` or by the fallback. Gated by `tests/AsRR64GetterWalk`, `one_library_tests/OneLibraryAsRR64Getter`, `tests/NumberOwnTypeNoAsFloatWalk`, `NumberEqualityOwnTypeWalk`, `NumberMixedEqualityWalk`, `VectorNormElementTypesWalk`, `NumberOwnTypeArrayWalk`, `NumberOpenTraitPlusBesideArrayWalk` and the team's `ReflectiveQuickCheckTest`. Detail: `compile-ladder/rung-number-open/REPORT.md`, and for the getter `compile-ladder/rung-as-rr64-getter/REPORT.md`.

History blocks of the range:

- Written by the gather: 2026-11-29 20:01Z · rewritten · from `explorations/compile-ladder/rung-as-rr64-getter/REPORT.md`, "What changed and why" · by climb batch 36b gather: the getter asRR64 in place of asFloat (rung F) (cites [S2])

## F-336, changed

- Size: at the base 1405 characters; at the landing 1404 characters; now 1404 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-336 **A compiled helper's raise builds the exception of the library in use, with its message where the exception has a constructor over that library's `String`.** `Utility.makeFortressException(name, msg)`, and `(name, e)` through it, takes the exception's class by the name that the class path's `LibraryNames` gives the exception's simple name, which the helper passes: the prelude's class, or under the selection the one library's (F-396). It passes the message as an `FJavaString` to the exception's constructor over that library's `String`. An exception without that constructor, as the one library's `IOFailure` and `FileNotFoundException`, is made by its constructor without parameters, without the message (`compiler/runtimeValues/Utility.java:34-52`), and so is a second instance of the object (row 1103). So on the compiled path a helper's `FailCalled`, `FileNotFoundException` and `IOFailure` reach a `catch` against the prelude, and its `IntegerOverflow` and `FileNotFoundException` against the one library; under walk a helper's raise still becomes the library's object of the same name, without the message (F-299). Tests: `compiler_tests/HelperRaiseMessageCompiled`, `one_library_tests/OneLibraryCatchHelperRaises.test`. Detail: `compile-ladder/rung-runtime-threads/REPORT.md`, section 1; `compile-ladder/rung-first-run-one-library/REPORT.md`, "The design as built (a point to report)".

Now:

- F-336 **A compiled helper's raise builds the exception of the library in use, with its message where the exception has a constructor over that library's `String`.** `Utility.makeFortressException(name, msg)`, and `(name, e)` through it, takes the exception's class by the name that the class path's `LibraryNames` gives the exception's simple name, which the helper passes: the prelude's class, or under the selection the one library's (F-396). It passes the message as an `FJavaString` to the exception's constructor over that library's `String`. An exception without that constructor, as the one library's `IOFailure` and `FileNotFoundException`, is the object itself, the class's field `ONLY`, without the message (`compiler/runtimeValues/Utility.java:40-70`). So on the compiled path a helper's `FailCalled`, `FileNotFoundException` and `IOFailure` reach a `catch` against the prelude, and its `IntegerOverflow` and `FileNotFoundException` against the one library; under walk a helper's raise still becomes the library's object of the same name, without the message (F-299). Tests: `compiler_tests/HelperRaiseMessageCompiled`, `compiler_tests/HelperRaiseSingletonCompiled.test`, `one_library_tests/OneLibraryCatchHelperRaises.test`. Detail: `compile-ladder/rung-runtime-threads/REPORT.md`, section 1; `compile-ladder/rung-first-run-one-library/REPORT.md`, "The design as built (a point to report)".

History blocks of the range:

- Written by the gather: 2026-11-29 20:03Z · rewritten · from `explorations/compile-ladder/rung-one-library-run-time-names/REPORT.md`, "Sentences the change makes false" · by climb batch 36b gather: rung Y: rows 1101, 1102 and 1103 repaired (cites [S3])

Report sections that the entry cites: [S4] `compile-ladder/rung-first-run-one-library/REPORT.md`, "The design as built (a point to report)".

## F-353, changed

- Size: at the base 1934 characters; at the landing 1953 characters; now 1953 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-353 **One build can serve the compiled path with either library, shown in a scratch tree: the prelude's thirteen run-time value classes stay, and a second set under the same names, in a second class folder that the class path puts first, serves the one library.** The scratch tree is that of F-352 with its hacks, nine of them behind a selector that one environment variable sets at the compile and at the run. One JVM serves one library. There the one-line program runs against both libraries, and the `Array1` program and the dot loop against the one library, by hand and through `fortress junit`. A sample of 137 of the 876 files of `compiler_tests` shows no test that the second set disturbed; the whole compiled tracks and walk were not run. There the second set's sources equal the first's under a map of eight names, since the classes then differed only in the generated classes that they extend. There the classes of the build that link against a prelude class by name are the thirteen, `FValue`, `MutableFValue`, `Utility`, `FException`, `FZZ32Vector` and `FStringVector`; every other mention of the prelude in the run time and the helpers is a string, 105 raise strings among them (read in the constant pools of `ProjectFortress/build`); on `main` a raise string names the exception by its simple name (F-336). `main` has its own selector (F-381) and builds such a second set, by the same mechanism with files of its own (F-396); its seven number types need no second set, since their payload classes over `FValue` serve the object classes that the code generator writes for either library (F-388), except for the `asString` bridge that compiled generic code calls, typed at the prelude's `String` (row 1101). The scratch tree's hacks did not land as such, and no test holds its runs. Detail: `compile-ladder/plan-31/probes/probe-y.md`, "1. What ran", "2. How the library is selected" and "5. What the second set costs".

Now:

- F-353 **One build can serve the compiled path with either library, shown in a scratch tree: the prelude's thirteen run-time value classes stay, and a second set under the same names, in a second class folder that the class path puts first, serves the one library.** The scratch tree is that of F-352 with its hacks, nine of them behind a selector that one environment variable sets at the compile and at the run. One JVM serves one library. There the one-line program runs against both libraries, and the `Array1` program and the dot loop against the one library, by hand and through `fortress junit`. A sample of 137 of the 876 files of `compiler_tests` shows no test that the second set disturbed; the whole compiled tracks and walk were not run. There the second set's sources equal the first's under a map of eight names, since the classes then differed only in the generated classes that they extend. There the classes of the build that link against a prelude class by name are the thirteen, `FValue`, `MutableFValue`, `Utility`, `FException`, `FZZ32Vector` and `FStringVector`; every other mention of the prelude in the run time and the helpers is a string, 105 raise strings among them (read in the constant pools of `ProjectFortress/build`); on `main` a raise string names the exception by its simple name (F-336). `main` has its own selector (F-381) and builds such a second set, by the same mechanism with files of its own (F-396); its seven number types need no second set, since their payload classes over `FValue` serve the object classes that the code generator writes for either library (F-388), and the second set's `FValue` types the `asString` bridge that compiled generic code calls at the one library's `String` (F-410). The scratch tree's hacks did not land as such, and no test holds its runs. Detail: `compile-ladder/plan-31/probes/probe-y.md`, "1. What ran", "2. How the library is selected" and "5. What the second set costs".

History blocks of the range:

- Written by the gather: 2026-11-29 20:03Z · rewritten · from `explorations/compile-ladder/rung-one-library-run-time-names/REPORT.md`, "Sentences the change makes false" · by climb batch 36b gather: rung Y: rows 1101, 1102 and 1103 repaired (cites [S3])

Report sections that the entry cites: [S5] `compile-ladder/plan-31/probes/probe-y.md`, "1. What ran".

## F-396, changed

- Size: at the base 2363 characters; at the landing 2254 characters; now 2254 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-396 **The one library compiles to jars over a second set of run-time classes, and a program compiled against them can run on the compiled path, as one that prints a line, calls a varargs declaration, reduces over a range or compares two strings does.** Under `FORTRESS_LIBRARY=one` the onelibrary track compiles the one library's fourteen components first, in one `.test` (`OneLibraryJUTest.java:44`), and a program compiled against them runs with the JVM's verifier on, as `Hello` does. The run time's classes that name a library's types come in two sets under one set of names: `ProjectFortress/build` for the prelude, and `ProjectFortress/build-one`, built from `ProjectFortress/src-one` by `ant compileAll`, for the one library, which the class path puts first under the selection. The one library's seven number types, `Boolean`, `Char` and `FlatString` are objects whose classes the code generator writes over payload classes (`NamingCzar.java`), all value objects but `FlatString`, a reference object (`Library/FlatString.fss:32`), and a helper's raise names its exception by its simple name, which each set's `LibraryNames` maps to its library's class. Against the one library the compiled path still departs from walk, each at a row: `println` of a number or a boolean, which the export check's rule decides as much as the code generator (row 1098); `u.asString` in a generic body at `U extends ZZ32` (row 1101); the report of an uncaught exception (row 1102); a caught exception that a helper raises, which is not its object (row 1103); a reduction over a zip of two lists, or `=` of two lists (row 1137); a `Vector`'s `+` and `-` (row 643) and its `copy` (row 1138); a failing `assert` with a message, which dies with an `AbstractMethodError` in place of its `FAIL` line (row 1140). The track compiles the fourteen first since its programs use them. A call on `self` in `QQ comprises { Ratio }` takes `Ratio`'s declaration in every JVM (F-408). Tests: `one_library_tests/OneLibraryComponents.test`, `OneLibraryRunHello.test`, `OneLibraryCatchHelperRaises.test`, `OneLibraryRunStringEquality.test`, `OneLibraryVarargsArguments.test`, `OneLibraryRangeReduction.test`, `OneLibraryArr.test`. Detail: `compile-ladder/rung-first-run-one-library/REPORT.md`, "The design as built (a point to report)"; `compile-ladder/rung-one-library-run-walls/REPORT.md`.

Now:

- F-396 **The one library compiles to jars over a second set of run-time classes, and a program compiled against them can run on the compiled path, as one that prints a line, calls a varargs declaration, reduces over a range or compares two strings does.** Under `FORTRESS_LIBRARY=one` the onelibrary track compiles the one library's fourteen components first, in one `.test` (`OneLibraryJUTest.java:44`), and a program compiled against them runs with the JVM's verifier on, as `Hello` does. The run time's classes that name a library's types come in two sets under one set of names: `ProjectFortress/build` for the prelude, and `ProjectFortress/build-one`, built from `ProjectFortress/src-one` by `ant compileAll`, for the one library, which the class path puts first under the selection. The one library's seven number types, `Boolean`, `Char` and `FlatString` are objects whose classes the code generator writes over payload classes (`NamingCzar.java`), all value objects but `FlatString`, a reference object (`Library/FlatString.fss:32`), and a helper's raise names its exception by its simple name, which each set's `LibraryNames` maps to its library's class. Against the one library the compiled path still departs from walk, each at a row: `println` of a number or a boolean, which the export check's rule decides as much as the code generator (row 1098); a reduction over a zip of two lists, or `=` of two lists (row 1137); a `Vector`'s `+` and `-` (row 643) and its `copy` (row 1138); a failing `assert` with a message, which dies with an `AbstractMethodError` in place of its `FAIL` line (row 1140). The track compiles the fourteen first since its programs use them. A call on `self` in `QQ comprises { Ratio }` takes `Ratio`'s declaration in every JVM (F-408). Tests: `one_library_tests/OneLibraryComponents.test`, `OneLibraryRunHello.test`, `OneLibraryCatchHelperRaises.test`, `OneLibraryRunStringEquality.test`, `OneLibraryVarargsArguments.test`, `OneLibraryRangeReduction.test`, `OneLibraryArr.test`, `OneLibraryRunGenericAsString.test`, `OneLibraryRunHelperRaiseSingleton.test`. Detail: `compile-ladder/rung-first-run-one-library/REPORT.md`, "The design as built (a point to report)"; `compile-ladder/rung-one-library-run-walls/REPORT.md`.

History blocks of the range:

- Written by the gather: 2026-11-29 20:03Z · rewritten · from `explorations/compile-ladder/rung-one-library-run-time-names/REPORT.md`, "Sentences the change makes false" · by climb batch 36b gather: rung Y: rows 1101, 1102 and 1103 repaired (cites [S3])

Report sections that the entry cites: [S4] `compile-ladder/rung-first-run-one-library/REPORT.md`, "The design as built (a point to report)".

## F-401, changed

- Size: at the base 1336 characters; at the landing 1608 characters; now 1608 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-401 **An exit out of an `atomic` block commits the block's transaction and keeps its writes, on both paths.** Compiled, the block's handler `BaseTask.leaveTransaction` commits on a `LabelExit` as `endTransaction` does at a normal end (`runtimeSystem/BaseTask.java:303-309`); walk's `FortressTaskRunner.doItOnce` commits on a `LabelException` as at a normal end (`interpreter/evaluator/tasks/FortressTaskRunner.java:133-141`). A commit that fails runs the block again, as at a normal end, and an exception other than an exit still discards the writes. A nested block's commit hands its writes to the outer one, whose commit on the same exit stores them. Neither path tells an exit to an enclosing label from one to a label block that has completed, so such a late exit also commits the atomic blocks it passes (row 1041). Under walk an exit or an exception out of a `tryatomic` block that no `atomic` block encloses is wrapped in a `RuntimeException` and reaches neither its label nor a `catch` (rows 1110 and 1111). So a program may exit out of an atomic block (`Specification/basic/expressions/atomic.tex:59-63`). Tests: `tests/ExitOutOfAtomicWalk.fss`, `compiler_tests/ExitOutOfAtomicCompiled`. Detail: `compile-ladder/rung-exit-out-of-atomic/REPORT.md`, "What changed and why" and "The tests: failing on the base, passing after".

Now:

- F-401 **An exit out of an `atomic` block commits the block's transaction and keeps its writes, on both paths.** Compiled, the block's handler `BaseTask.leaveTransaction` commits on a `LabelExit` as `endTransaction` does at a normal end (`runtimeSystem/BaseTask.java:303-309`); walk's `FortressTaskRunner.doItOnce` commits on a `LabelException` as at a normal end (`interpreter/evaluator/tasks/FortressTaskRunner.java:133-141`). A commit that fails runs the block again, as at a normal end, and an exception other than an exit still discards the writes. A nested block's commit hands its writes to the outer one, whose commit on the same exit stores them. Neither path tells an exit to an enclosing label from one to a label block that has completed, so such a late exit also commits the atomic blocks it passes (row 1041). Under walk a `tryatomic` block that no `atomic` block encloses runs the same `doItOnce`, and passes an exit and a Fortress exception out as they are, so the exit reaches its label with the writes kept and a `catch` around it takes the exception with the writes discarded (`interpreter/evaluator/Evaluator.java:229-231`). So a program may exit out of an atomic block (`Specification/basic/expressions/atomic.tex:59-63`). Tests: `tests/ExitOutOfAtomicWalk.fss`, `compiler_tests/ExitOutOfAtomicCompiled`, `tests/ExitOutOfTryAtomicWalk.fss`, `tests/ThrowOutOfTryAtomicWalk.fss`. Detail: `compile-ladder/rung-exit-out-of-atomic/REPORT.md`, "What changed and why" and "The tests: failing on the base, passing after". For `tryatomic`: `compile-ladder/rung-walk-tryatomic-rethrow/REPORT.md`.

History blocks of the range:

- Written by the gather: 2026-11-29 20:06Z · rewritten · from `explorations/compile-ladder/rung-walk-tryatomic-rethrow/REPORT.md`, "What changed and why" · by climb batch 36b gather: rung T, rows 1110 and 1111 (cites [S6])

Report sections that the entry cites: [S7] `compile-ladder/rung-exit-out-of-atomic/REPORT.md`, "What changed and why".

## F-403, changed

- Size: at the base 1850 characters; at the landing 1749 characters; now 1749 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-403 **The one library declares `EQV` (`≡`) and `NEQV` (`≢`) over two booleans, as top-level operators beside `<->`; walk and the compiled path under the one library run them, and on a program's own objects each is a type error.** `EQV`'s body is `if a then b else NOT b end`, which calls no `=`, and `NEQV`'s is `NOT (a EQV b)`, the specification's definition of `≢` (`Specification/basic-lib/Fortress.NegatedOperators.tex`). The specification and the compiler's prelude write both as methods of `Boolean`; the one library keeps its own form, top-level operators, for the boolean operators, within P-37; that form is a default of the batch's plan, which the curator has not decided. Under walk `a ≡ b` for two objects of a program's type stops at the call, 'Unification error: Closure/Constructor for EQV param 1 (a:Boolean) got arg Pt of type Pt', and compiled it is refused, 'Could not check call to operator EQV'. Under walk, a program that imports the APL experiments' `AplCore` gets its infix `≡` and prefix `≢` over `RR64` and arrays in one overload set with the library's two: its own calls give the values that they gave without the library's two, and `t ≡ f` and `t ≢ f` of two booleans print `false` and `true`. No gated program and no line of microGPT imports `AplCore`. That one overload set is the one that P-181 asks: every visible declaration of the name. Under walk an equivalence operator that nothing declares, as `APPROX`, still loads and stops at its call with an internal error (row 1118); the one library declares none of `Boolean`'s `⊕`, `⊼` and `⊽`, and no library `majority` (row 1121). Tests: `tests/BooleanEquivalenceWalk.fss`, `one_library_tests/OneLibraryBooleanEquivalence.test`. Detail: `compile-ladder/rung-boolean-equivalence/REPORT.md`, "What changed and why" and "Row 184's own program, and the other programs".

Now:

- F-403 **The one library declares `EQV` (`≡`) and `NEQV` (`≢`) over two booleans, as top-level operators beside `<->`; walk and the compiled path under the one library run them, and on a program's own objects each is a type error.** `EQV`'s body is `if a then b else NOT b end`, which calls no `=`, and `NEQV`'s is `NOT (a EQV b)`, the specification's definition of `≢` (`Specification/basic-lib/Fortress.NegatedOperators.tex`). The specification and the compiler's prelude write both as methods of `Boolean`; the one library keeps its own form, top-level operators, for the boolean operators, within P-37; that form is a default of the batch's plan, which the curator has not decided. Under walk `a ≡ b` for two objects of a program's type stops at the call, 'Unification error: Closure/Constructor for EQV param 1 (a:Boolean) got arg Pt of type Pt', and compiled it is refused, 'Could not check call to operator EQV'. Under walk, a program that imports the APL experiments' `AplCore` gets its infix `≡` and prefix `≢` over `RR64` and arrays in one overload set with the library's two: its own calls give the values that they gave without the library's two, and `t ≡ f` and `t ≢ f` of two booleans print `false` and `true`. No gated program and no line of microGPT imports `AplCore`. That one overload set is the one that P-181 asks: every visible declaration of the name. Under walk an equivalence operator that nothing declares, as `APPROX`, still loads and stops at its call with an internal error (row 1118). Tests: `tests/BooleanEquivalenceWalk.fss`, `one_library_tests/OneLibraryBooleanEquivalence.test`. Detail: `compile-ladder/rung-boolean-equivalence/REPORT.md`, "What changed and why" and "Row 184's own program, and the other programs".

History blocks of the range:

- Written by the gather: 2026-11-29 20:04Z · rewritten · from `explorations/compile-ladder/rung-boolean-operators-one-library/REPORT.md`, "What changed and why" · by climb batch 36b gather: rung B declares the four, row 1121 (cites [S8])

Report sections that the entry cites: [S9] `compile-ladder/rung-boolean-equivalence/REPORT.md`, "What changed and why".

## F-410, added

- Size: at the base none; at the landing 1196 characters; now 1196 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-410 **Against the one library, the run time answers `asString` at the library's `String`, reports an uncaught exception by its own `asString`, and a helper's raise of an object without value parameters, under either library, is the object itself.** The second set's `FValue.asString` is typed at `fortress.FortressLibrary.String` through a stub interface beside the others of `src-one/fortress/FortressLibrary.java`, so a generic body's call of `asString` on a payload class resolves there and runs the object's getter; `FValue.toString` reads a self-answering string's `asFlatString`; `FException` takes the report's text when the report first asks for it, never at the throw, in a root task where the report prints outside the pool. `Utility.makeFortressException` reads the object's field `ONLY`. Tests: `one_library_tests/OneLibraryRunGenericAsString.test`, `OneLibraryUncaughtRaise.test`, `OneLibraryUncaughtLongFail.test`, `OneLibraryUncaughtAsStringFails.test`, `OneLibraryThrowRunsNoAsString.test`, `OneLibraryRunHelperRaiseSingleton.test`, `compiler_tests/HelperRaiseSingletonCompiled.test`. Detail: `compile-ladder/rung-one-library-run-time-names/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-11-29 20:03Z · added · from `explorations/compile-ladder/rung-one-library-run-time-names/REPORT.md`, "What changed and why" · by climb batch 36b gather: rung Y, rows 1101, 1102 and 1103 (cites [S10])

Report sections that the entry cites: [S10] `compile-ladder/rung-one-library-run-time-names/REPORT.md`, "What changed and why".

## F-411, added

- Size: at the base none; at the landing 1163 characters; now 1163 characters, over 600.
- Section now: "Landed semantics".

Now:

- F-411 **The one library declares `OPLUS` (`⊕`), `NAND` (`⊼`) and `NOR` (`⊽`) over two booleans, and `majority` over three, as top-level declarations beside `<->`, `EQV` and `NEQV`; walk and the compiled path under the one library run them.** `OPLUS`'s body is `XOR`'s, `NAND` and `NOR` are `NOT` of `AND` and `OR`, the trait's properties, and `majority(a, b, c)` is true where two or three of its arguments are. The specification writes the four as methods of `Boolean`, and the compiler's prelude the three operators; the one library keeps its own form, top-level, for the boolean operators, within P-37, the default of the batch's fork B1, which the curator has not decided. `NOR` follows the trait's property `(a NOR b) = NOT (a OR b)`, not its entry's sentence, which describes `OR` and waits for the curator. The prelude declares no `majority`, so a program that calls it compiles only under the one library. Tests: `tests/BooleanOplusNandNorMajorityWalk.fss`, `one_library_tests/OneLibraryBooleanOplusNandNorMajority.test`. Detail: `compile-ladder/rung-boolean-operators-one-library/REPORT.md`, "What changed and why" and "What the specification settles".

History blocks of the range:

- Written by the gather: 2026-11-29 20:04Z · added · from `explorations/compile-ladder/rung-boolean-operators-one-library/REPORT.md`, "What changed and why" · by climb batch 36b gather: rung B, row 1121 (cites [S8])

Report sections that the entry cites: [S8] `compile-ladder/rung-boolean-operators-one-library/REPORT.md`, "What changed and why".

# The cited sections

Each cut at 2500 bytes. Print one whole with the query under its heading, from the worktree.

## [S1] .claude/skills/coordinator/references/batch.md, "The checker count and the distance"

`facts-extract.sh 'doc:.claude/skills/coordinator/references/batch.md#The checker count and the distance'`

.claude/skills/coordinator/references/batch.md:58-65, 711 bytes.

~~~~
## The checker count and the distance

Until the switch-over lands, the gate of every batch reports the checker count and the distance. Neither turns the gate red.

- If a rung's test is the checker count or the distance, it takes the last landed gate's tables as its starting values.
- If every file that a rung changes lies outside what the two measures read, the rung runs neither and lists those files (`STAGE_BLIND`). Its skeptic checks the list against the branch's diff.
- The review after the batch ties every new or risen row of the count's table to a named rung edit.
- The post-batch review lists each line of the team's tests that a rung rewrote to keep its checked value, with its before and after.
~~~~

## [S2] explorations/compile-ladder/rung-as-rr64-getter/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-as-rr64-getter/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-as-rr64-getter/REPORT.md:11-57, 6372 bytes, cut at 2500.

~~~~
## What changed and why

P-165: "`ZZ32`, `ZZ64`, `NN32`, `NN64`, `ZZ`, `QQ`, `RR32` and `RR64` each declare the getter `asRR64`, so the written conversion into `RR64` is `x.asRR64` at every concrete type". F-324 records the departure that this rung closes: "It builds P-160's second step and P-165, but for P-165's name: the types declare `asFloat`, not the getter `asRR64` (no row)."

The declarations, as written (commit 70c02a126a):

- `Library/FortressLibrary.fsi`: `getter asRR64(): RR64` in `RR64` (`:321`), `ZZ32` (`:585`), `ZZ64` (`:657`), `NN64` (`:521`), `ZZ` (`:727`), each under its doc comment "The value as a float, the explicit conversion into %RR64%."; `abstract getter asRR64(): RR64` in `trait QQ` (`:412`).
- `Library/FortressLibrary.fss`: `RR64`'s `getter asRR64(): RR64 = self` (`:422`); `QQ`'s abstract `getter asRR64(): RR64` (`:642`); `Ratio`'s `getter asRR64(): RR64 = num.asRR64 / den.asRR64` (`:727`), below the team's note on large numerators; `ZZ32`'s (`:862`), `ZZ64`'s (`:971`), `NN64`'s (`:1085`) and `ZZ`'s (`:1193`) on their natives `intToDouble`, `longToDouble`, `unsignedLongToDouble` and `toDouble`, unchanged.
- `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:65` (`RR32`), `:131` (`NN32`); `.fss:103` and `:280`, on `floatToDouble` and `unsignedIntToDouble`.

`asFloat` goes with no alias (fork F1).

Every use rewritten, by file:

- `Library/FortressLibrary.fss`: `RR64`'s two coercions, `coerce(x: ZZ32) = x.asRR64`, `coerce(x: RR32) = x.asRR64` (`:386-387`, beside rung N's numeral coercions at `:388-389`); `RR64`'s `^` at an `AnyIntegral` exponent, `self^(c.asRR64)` five times (`:514-518`); the vector norm at seven element types, `SQRT squaredNorm(me).asRR64` (`:2893-2899`); `strToFloat`'s quotient, `(...).asRR64` (`:4866`).
- `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:193`: `RR32`'s `^`, `narrow((self.asRR64)^b)`.
- `Library/QuickCheck.fss:371`: `(genZZ64.generate(c).asRR64) (x / ... + y / ...)`, parenthesised so that the juxtaposition that follows is not read as an argument list of the getter.
- `Library/Random.fss:203`: `|\ 9007199254740992.0 (* 2^53 *) __systemRandom() /|` (the deviation above: 2^53 is an `RR64` exactly, so the value is the same).
- `Library/String.fss:529`: `narrow(ssizeField.asRR64 / numFlatField.asRR64)`.
- `Library/Timing.fss:30-32`: `duration.asRR64` three times.
- 32 test files under `ProjectFortress/tests/` (list below), the 18 demos above and `ProjectFortress/one_library_tests/OneLibraryDot.fss:9`
~~~~

## [S3] explorations/compile-ladder/rung-one-library-run-time-names/REPORT.md, "Sentences the change makes false"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-one-library-run-time-names/REPORT.md#Sentences the change makes false'`

explorations/compile-ladder/rung-one-library-run-time-names/REPORT.md:91-95, 640 bytes.

~~~~
## Sentences the change makes false

- Specification: none (the grep above; no Appendix I Effect or note names these behaviours).
- Skill text, for the skill writer: `.claude/skills/fortress-repo/references/compiler.md:50` (row 1101) and `:51` (row 1102), in "What the compiled path cannot compile yet", and `:153` (row 1103, "against either library ... a second instance"), in "Traps of the compiled path".
- Record: FACTS.md F-336 ("and so is a second instance of the object (row 1103)"), F-396 (its list of departures names rows 1101, 1102 and 1103), F-353 ("except for the asString bridge ... (row 1101)"); record.md gives the new text.
~~~~

## [S4] explorations/compile-ladder/rung-first-run-one-library/REPORT.md, "The design as built (a point to report)"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-first-run-one-library/REPORT.md#The design as built (a point to report)'`

explorations/compile-ladder/rung-first-run-one-library/REPORT.md:17-25, 4795 bytes, cut at 2500.

~~~~
## The design as built (a point to report)

- **The second set and how the class path chooses it.** `ProjectFortress/src-one` holds `FBoolean`, `FCharacter`, `FJavaString` (payload classes over `boolean`, `int`, `String`), `FJavaBufferedReader`, `FJavaBufferedWriter`, `FJavaArrayStore`, `FJavaRR64ArrayStore` (each over the one library's trait, its Java value in a field), `FValue`, `MutableFValue` and `FException` (the first set's, `asString` typed at `FValue`), `LibraryNames`, and `fortress/FortressLibrary.java`, a stub of the four traits that those classes extend. `ant compileAll` compiles it into `ProjectFortress/build-one` after the first set, and whole again when the first set changed (`build.xml:853-872`); the stamp of the implementation and the sources' fingerprint cover both folders (`build.xml:402`, the two macros), and `ant clean` deletes it. `bin/fortress_classpath:27-39` puts `build-one` before `build` where `FORTRESS_LIBRARY=one`, so the compile, the run (`bin/run_classpath` builds on it) and `junit.sh` pick it; the onelibrary track's JVM takes it by `fastTrack`'s new attribute `classesFirst` (`build.xml:1236-1251`, `:1180`, `:1310`). At a run the jars come first (`bin/run_classpath`), so the stub's classes give way to `FortressLibrary`'s.
- **The payload table's rows** (`NamingCzar.java:637-655`): the prelude's seven as before, and `FortressLibrary`'s `ZZ32`, `ZZ64`, `ZZ`, `NN64`, `RR64`, `FortressBuiltin`'s `NN32`, `RR32`, `Boolean` (payload `Z`), `Char` (`I`), and `FlatString`'s `FlatString` (`Ljava/lang/String;`). A lookup answers only a row of the library that the compile reads, FlatString counted as one of the one library's apis under the selection (`:661-675`).
- **The carried types' rows** (`NamingCzar.java:612-624`): under the selection only, since each row also enters the bare name: `FortressLibrary`'s five numbers, `JavaBufferedReader`, `JavaBufferedWriter`, `JavaArrayStore`, `JavaRR64ArrayStore`, `FortressBuiltin`'s `Char` and `FlatString`'s `FlatString` (`Boolean`, `NN32`, `RR32` are `fortLib`'s rows there). The run's copy is `runtimeSystem/Naming.java:307-322`, keyed by library. A carried parent of an `extends` clause is named by its interface (`NamingCzar.java:911`), for `FortressBuiltin`'s private objects below `JavaArrayStore` and `JavaBufferedReader`.
- **The names that the second set's LibraryNames gives** (`ProjectFortress/src-one/com/sun/fortress/compiler/runtimeValues/LibraryNames.java`): `fortress.FortressBuiltin$NN32`, `
~~~~

## [S5] explorations/compile-ladder/plan-31/probes/probe-y.md, "1. What ran"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-31/probes/probe-y.md#1. What ran'`

explorations/compile-ladder/plan-31/probes/probe-y.md:11-48, 3353 bytes, cut at 2500.

~~~~
## 1. What ran

All in `/home/user/fortress-probe-y`, after one `ant compileAll` (43 s, `BUILD SUCCESSFUL`) and the two library orders (section 5).

The three programs are the rehearsal's by its description (its section 4); its files were not kept, so they were written again. `Hello` is `run(): () = println("Hello, one library")`.

**The prelude** (no variable set, the tree's own `default_repository/caches`):

    $ ../../bin/fortress compile Hello.fss ; ../../bin/fortress run Hello
    Hello, one library                         (both exit 0)
    $ ../../bin/fortress compile Arr.fss
    Arr.fss:5:6-10: Array1 is undefined.       (exit 255; Dot.fss alike, 2 errors)

`Arr` and `Dot` cannot compile against the prelude in any build: it has no array type (row 305).

**The one library** (`FORTRESS_LIBRARY=one`, `FORTRESS_CACHES=<tree>/default_repository/caches-one`, and for each run the rehearsal's flags that switch the verifier off, its W7):

    $ ../../bin/fortress compile Hello.fss ; ../../bin/fortress run Hello
    Hello, one library
    $ ../../bin/fortress compile Arr.fss ; ../../bin/fortress run Arr
    a[5] = 25
    $ ../../bin/fortress compile Dot.fss ; ../../bin/fortress run Dot
    dot = 499500.0                             (every command exit 0)

With `-verbose:class`, the prelude's run of `Hello` loads no class whose name holds `FortressLibrary`, `FortressBuiltin` or `FlatStringC`, and the one library's run loads none whose name holds `CompilerBuiltin` or `CompilerLibrary` (each count 0).

**Through the harness, against the one library.** Three `.test` files (`link`, `run`, `run_out_contains=` the line above) for the three programs, in one `fortress junit` run with the same three settings:

    . run .../ArrOne (1375ms) a[5] = 25
    . run .../DotOne (1826ms) dot = 499500.0
    OK (6 tests)                               (16 s)

**Through the harness, against the prelude, in the same build** (`ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh`, on `ProjectFortress/compiler_tests`):

- Twelve files chosen for what the second set touches (helpers that raise, the `NN32`, integer, `Char` and `asFloat` helper families, a caught `FileNotFoundException`, two `atomic` tests, one refusal of the code generator): `OK (22 tests)`.
- Every seventh file of the folder's sorted list, 125 files: `Tests run: 205, Failures: 4`. The four are `XXXFortToStringRungS`, `XXXGenericFunctionalMethodSelfSecond`, `XXXGenericTraitGenericFunctionalMethod` 
~~~~

## [S6] explorations/compile-ladder/rung-walk-tryatomic-rethrow/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-tryatomic-rethrow/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-walk-tryatomic-rethrow/REPORT.md:11-21, 1385 bytes.

~~~~
## What changed and why

`Evaluator.forTryAtomicExpr` (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:205-236`) runs the body through `FortressTaskRunner.doItOnce` when no transaction encloses it. On the base it caught an `AbortedException` and raised `TryAtomicFailure`, and wrapped every other exception in `new RuntimeException(e)`. An `exit` is a `LabelException` and a Fortress exception a `FortressError`, both `RuntimeException`s through `FortressException` (`ProjectFortress/src/com/sun/fortress/exceptions/FortressException.java:25`, `LabelException.java:17`, `FortressError.java:18`). Wrapped, the label's handler and the `catch` clause saw neither. `doItOnce` already commits on an exit and rethrows a `FortressError` (`interpreter/evaluator/tasks/FortressTaskRunner.java:133-144`, F-401), so the wrap alone stood in the way, as rows 1110 and 1111 read.

The edit adds one arm after the `AbortedException` arm and before `catch (Exception e)`:

    catch (RuntimeException re) {
        throw re;
    }

(`Evaluator.java:229-231`). `AbortedException` is a `RuntimeException` too (`exceptions/transactions/AbortedException.java:18`), and its arm stays first, so `TryAtomicFailure` is raised as before. A checked exception still gets the wrap, as in `forAtomicExpr`. The branch inside a transaction (`Evaluator.java:211-214`, row 952) is unchanged.
~~~~

## [S7] explorations/compile-ladder/rung-exit-out-of-atomic/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-exit-out-of-atomic/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-exit-out-of-atomic/REPORT.md:11-18, 2508 bytes, cut at 2500.

~~~~
## What changed and why

Commits on `wip/rung-exit-out-of-atomic`: `eb2f652487` (the tests and the fix), `8bd7cfcf0a` (the expected failure of a sibling defect, row 1110), and the commit that adds this report and `record.md`.

- Compiled (`BaseTask.leaveTransaction`, `BaseTask.java:284-323`). Every compiled `atomic` block's handler takes every throwable of its body or its commit and calls `leaveTransaction` (`CodeGen.forAtomicBlock`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:2148-2181`, unchanged). An exit is a thrown `LabelExit` (F-373). `leaveTransaction` now commits the block's transaction when what leaves is a `LabelExit` (`BaseTask.java:303-309`): `transaction.TXCommit()` and `ftr.recordEndTransaction()`, the two calls of `endTransaction`. A commit that fails throws `TransactionAbortException`, which the branch takes as `t`, and the existing abort code then runs the block again where the abort names this transaction, or throws it on to the block of the ancestor that it names (`BaseTask.java:317-322`), as at a normal end, where the commit's abort reaches the same handler. Any other exception still goes through `TXLeave` and discards the writes (`:310-316`). The exit is thrown on after a commit that succeeds, so the label's handler takes it as before. A nested block's commit hands its reads and writes to its parent (`Transaction.TXCommit`, `ProjectFortress/src/com/sun/fortress/runtimeSystem/Transaction.java:302-307`), so an exit that leaves a nested block and its outer one commits the inner into the outer, then the outer.
- Walk (`FortressTaskRunner.doItOnce`, `FortressTaskRunner.java:122-148`). Walk runs an atomic block in `doItOnce`, which committed only after a normal end and gave the transaction up uncommitted in its `finally`, so the cells kept the block's writes under a transaction that stayed active and was then aborted by the next reader (`interpreter/env/ReferenceCell.java`, `getValue`). A `catch (LabelException exit)` now commits as the normal end does and throws the exit on (`:133-141`); a commit that fails aborts the transaction and throws `AbortedException`, so that `doIt` runs the block again, as at a normal end. `NamedLabelException`, walk's exit with a target, extends `LabelException`. `forAtomicExpr` and `forTryAtomicExpr` both run `doItOnce` (`interpreter/evaluator/Evaluator.java:189`, `:216`).

The code generator is unchanged, so no compiled jar changes; the edit is in the runtime, which every compiled progra
~~~~

## [S8] explorations/compile-ladder/rung-boolean-operators-one-library/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-boolean-operators-one-library/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-boolean-operators-one-library/REPORT.md:11-27, 2303 bytes.

~~~~
## What changed and why

The specification gives the trait `Boolean` the operators `⊕` (`OPLUS`), `⊼` (`NAND`) and `⊽` (`NOR`) and the method `majority` (`Specification/basic-lib/booleans.tex:122`, `:128-129`, `:131`). The compiler's prelude declares the three operators as methods of its `Boolean` (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:464`, `:469-470`) and no `majority`; the one library declared none of the four. So walk, and the compiled path under the one library, refused `t OPLUS f`, and the switch-over would drop the prelude's three (row 1121).

The one library now declares, beside `opr <->`, `EQV` and `NEQV` (fork B1):

    opr OPLUS(a: Boolean, b:Boolean):Boolean = if a then NOT b else b end
    opr NAND(a: Boolean, b:Boolean):Boolean = NOT (a AND b)
    opr NOR(a: Boolean, b:Boolean):Boolean = NOT (a OR b)
    majority(a: Boolean, b: Boolean, c: Boolean):Boolean = if a then b OR c else b AND c end

(`Library/FortressLibrary.fss:4925-4928`; the api's headers at `Library/FortressLibrary.fsi:2795-2798`). `OPLUS`'s body is `XOR`'s (`.fss:4914`), since the specification says `⊕` "does the same thing as" `⊻` (`booleans.tex:247`); `NAND` and `NOR` are the trait's properties (`:137-138`), as `NEQV`'s body is `NOT (a EQV b)`; `majority` is true where two or three of its arguments are (`:308-309`). The prelude gains nothing (P-37). Commits: `2a30121186` (the library and the tests), `728b29a9c4` (the suite list).

The tests:

- `ProjectFortress/tests/BooleanOplusNandNorMajorityWalk.fss`, promoted from `XXXBooleanOplusNandNorMajorityWalk.fss` (`git mv`): over all four pairs of booleans, `a OPLUS b` and `a ⊕ b` equal `a XOR b`, `a NAND b` and `a ⊼ b` equal `NOT (a AND b)`, `a NOR b` and `a ⊽ b` equal `NOT (a OR b)`; over all eight triples, `majority(a, b, c)` equals `(a AND b) OR (a AND c) OR (b AND c)`; and the XXX test's own value checks are kept (`t OPLUS f`, `t NAND t`, `f NOR f`, two `majority` calls). The XXX test's other three value checks (`t OPLUS t`, `f NAND t`, `t NOR f`) are cases of the property loops.
- `ProjectFortress/one_library_tests/OneLibraryBooleanOplusNandNorMajority.fss` and `.test`: a `compile` test that the compiled checker accepts the four under the one library, in the form of `OneLibraryBooleanEquivalence.test`.
~~~~

## [S9] explorations/compile-ladder/rung-boolean-equivalence/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-boolean-equivalence/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-boolean-equivalence/REPORT.md:13-28, 2561 bytes, cut at 2500.

~~~~
## What changed and why

Two lines in each of the one library's api and component, after `opr <->`:

    Library/FortressLibrary.fsi:2793  opr EQV(a: Boolean, b:Boolean):Boolean
    Library/FortressLibrary.fsi:2794  opr NEQV(a: Boolean, b:Boolean):Boolean
    Library/FortressLibrary.fss:4923  opr EQV(a: Boolean, b:Boolean):Boolean = if a then b else NOT b end
    Library/FortressLibrary.fss:4924  opr NEQV(a: Boolean, b:Boolean):Boolean = NOT (a EQV b)

The parser reads `EQV`, `EQUIV` and `≡` as one operator, named `EQV`, and `NEQV` and `≢` as one, named `NEQV`, by the alias table that `ProjectFortress/src/com/sun/fortress/parser_util/precedence_resolver/Operators.java` holds, generated from `operators.txt` beside it (`EQUIV` at `:1250`, `≡` and `≢` at `:2107-2108`). `ProjectFortress/src/com/sun/fortress/parser/Literal.rats:301-306` maps the same names only inside a character literal (`CharLiteralContent`, from `:198`). The specification gives `≡` on booleans: "returns true if both arguments are true or both arguments are false" (`Specification/basic-lib/booleans.tex:256-258`), and `≢` as `¬` of `≡` (`Specification/basic-lib/Fortress.NegatedOperators.tex:34-35`). The one library's boolean operators are top-level operators over two booleans; the two join them in that form (fork E1), and the prelude gains nothing (P-37).

Commits: `6ca6cee9f7` (the library edit, `BooleanEquivalenceWalk`, `OneLibraryBooleanEquivalence`), `b37bc43aa7` (the XXX test of 1118), and this report's.

### Why walk failed two ways on the base

`≡` is a chaining operator, so the parser builds `t ≡ t` as a `ChainExpr`. Walk turns the chain desugaring off (`ProjectFortress/src/com/sun/fortress/Shell.java:286-288`, `:491-492`), and the disambiguator checks the operator of an `OpExpr` (`ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala:498-503`) but not a chain's links. So the undeclared `≡` loads, and `forChainExpr` (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:437-469`) calls `getOp` (`:893-909`), which raises the bug for the unresolved reference. `≢` is not a chaining operator: it stays an `OpExpr`, which the disambiguator refuses before the run, 'Operator NEQV is not defined.' The compiled path desugars the chain first (`ProjectFortress/src/com/sun/fortress/compiler/PreDisambiguationDesugarer.java:96-97`), so its disambiguator refuses both. In the analysed tree of a probe, not kept, the `≡` link's 
~~~~

## [S10] explorations/compile-ladder/rung-one-library-run-time-names/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-one-library-run-time-names/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-one-library-run-time-names/REPORT.md:10-16, 3524 bytes, cut at 2500.

~~~~
## What changed and why

Commit 52efa47178 on wip/rung-one-library-run-time-names (fork Y1 of CLIMB-BATCH-36.md, "Forks the batch takes"; item 617, the type of FValue.asString in each set, not consequential).

1. Row 1101. The second set's `FValue.asString` is typed at the one library's `String`, `fortress.FortressLibrary.String`, not at `FValue` (`ProjectFortress/src-one/com/sun/fortress/compiler/runtimeValues/FValue.java:26-28`). A generic body at `U extends ZZ32` calls `asString()Lfortress/FortressLibrary$String;` on the payload class `FZZ32` (the run's message: 'NoSuchMethodError: 'fortress.FortressLibrary$String com.sun.fortress.compiler.runtimeValues.FZZ32.asString()''). The payload class is compiled once, against the first set, so the JVM resolves the call in its superclass, the second set's `FValue`; with that descriptor there, resolution succeeds and dispatch selects the `asString` getter that the code generator wrote in the one library's `ZZ32` class. The payload classes are not edited. The stub `fortress/FortressLibrary.java` gains `interface String` with `asString()` and `asFlatString()` (`src-one/fortress/FortressLibrary.java:12-16`), whose descriptors are those of the jar's `fortress.FortressLibrary$String` (javap of the one library's jar: 'public abstract fortress.FortressLibrary$String asString();', '... asFlatString();'). `MutableFValue.asString` in the second set is typed so too (`src-one/.../MutableFValue.java:38-40`).
2. Row 1102. With `asString` typed at the library's `String`, every one-library object's getter `asString` now overrides `FValue.asString` (the exception's getter answers the library's `String`: javap 'public fortress.FortressLibrary$String asString();' in `FortressLibrary$IntegerOverflow`). `FValue.toString` gives the text of `asString`; where a string's `asString` is the string itself, as a `CatString`'s, it takes the text of `asFlatString`, so it does not recurse (`src-one/.../FValue.java:30-42`; the ledger's note on row 1102 had the recursion as a `StackOverflowError`). The second set's `FException` reports `error`'s text, taken in its constructor (`src-one/.../FException.java:28-47`): the library's `asString` can run library code (`FailCalled`'s `"FAIL: " s` reads `String`'s `var maxLeafSize`), which needs a task thread; the report is printed by `MainWrapper.main` outside the pool. My first form read the text in `toString`, and the long fail's run died: 'java.lang.ClassCastException: class java.lang.Thread cannot be c
~~~~
