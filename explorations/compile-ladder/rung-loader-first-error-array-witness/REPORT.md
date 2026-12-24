<!-- Climb batch 44, run 2, rung K: a class that failed to load gives its first error at each request, raised exceptions are no longer kept, array1 and array2 find a number type by a witness without a length (39 classes a new length in place of 82), the code generator builds no call stack for a debug line that nobody asked for, and a grammar read back from the caches keeps its template's parentheses (R-1468). Base 04d3f8648b; branch wip/rung-loader-first-error-array-witness. -->

# Rung K: a failed class's first error, the array factories' witness, a grammar's cached parentheses

Five independent steps, each a commit; step 1 has a second. All five landed. No microGPT line, no team test and no demo changed.

| step | commit | where |
|---|---|---|
| 1, a failed class | `c29e317c12`, `76322d8790` | `runtimeSystem/InstantiatingClassloader.java`, `loadClass` |
| 2, raised exceptions | `9794471be3` | `compiler/runtimeValues/FException.java`, in `src` and in `src-one` |
| 3, the witness | `e80b86d1eb` | `Library/FortressLibrary.fss`, `array1` and `array2` |
| 4, the debug text | `c36891282d` | `compiler/codegen/CodeGenMethodVisitor.java`, `getStackTrace` |
| 5, a grammar's parentheses | `90f7f3e149` | `nodes_util/NodeReflection.java`, `getPrintableFields` |

**The specification.** It says nothing on steps 1, 2, 4 and 5. `grep -rniE "class ?loader" Specification --include=*.tex` prints four lines, all on a size's check at load (`appendices/changes.tex:4630`, `:6975`, `:7583`, `:7616`); a search for `FException` prints none; and the chapter on grammars is a stub (`advanced/domain-specific-languages.tex:15-16`). Step 3 rests on `basic/types-vals-vars.tex:456-457`: "Arrow types are covariant in their return type and exception types and contravariant in their parameter type". So `T -> T` is a subtype of `ZZ32 -> ZZ32` only where `ZZ32` is a subtype of `T` and `T` one of `ZZ32`.

## 1. A class that failed to load

**Wrong.** `loadClassHoldingLock` adds a name to `history` before it makes the class. A second request found the name, found no class, and answered null. The JVM then threw a `NoClassDefFoundError` with no cause, in place of the first error.

**Now.** `loadClass` keeps what the first request threw, in `failures`, and throws the same object at each later request. After a `VirtualMachineError`, a full stack or a full memory, it keeps nothing and takes the name out of `history`, so that the next request tries again. Two messages for a class file that cannot be read now end in the class's name; before, only their cause named it.

**Failing,** `compiler_tests/SizeLoaderConditionTwiceCompiled.test` through `ONE_JVM=1 .../junit.sh` on the base's code, after the line "Expected failure: compile and link pass; the run dies of the second request's own error, 'NoClassDefFoundError: ...Small?5?' with no cause, so run_err_contains 'does not meet the where clause of its type: 5 < 5.' or run_err_does_not_contain fails":

    Caused by: java.lang.NoClassDefFoundError: SizeLoaderConditionTwiceCompiled$Small?5?
    Failed to satisfy run_err_contains; expected
    does not meet the where clause of its type: 5 < 5.
    Tests run: 3,  Failures: 1,  Errors: 0

The program's first form failed another way: both requests came from one closure class, whose failed initialization the JVM itself remembers with its cause ('Could not initialize class', 'Caused by: ... ExceptionInInitializerError'). So the second request is now a `typecase` clause's.

**Passing,** the same command on the change: `java.lang.Error: SizeLoaderConditionTwiceCompiled$Small?5? does not meet the where clause of its type: 5 < 5.`, `Passed`.

`runtimeSystem/ClassLoadFailureJUTest` asks twice for a class without a class file, which goes another way through the loader, a `ClassNotFoundException`, and for an instance without a template. Over the base's classes, after "Expected failure on the base: both cases fail, the second request throws nothing": 'what the second request throws expected same:<java.lang.ClassNotFoundException: IO Exception in reading class file: > was not:<null>', 'Tests run: 2,  Failures: 2'. On the change `ant testOnly -DtestPattern=ClassLoadFailureJUTest`: BUILD SUCCESSFUL.

**The retry after a full stack** is `ClassLoadFailureJUTest`'s third case: the loader's parent throws a `StackOverflowError` at the first request for a class file, and the second request makes the class. Over the base's loader: 'the class that the second request made', 'Tests run: 3,  Failures: 3'. Where a real stack ends is the machine's, so that run has no gated test: a scratch class recursed to the end of a stack of 2 MB and asked for `FZZ32`'s class from each frame on the way out. Three runs each. The base: 'got null', after 11, 81 and 11 full stacks, so the class was lost for the rest of the run. The change: 'got class ...FZZ32, stacks full 248', three times.

**One null answer stays:** where a class is asked for in the midst of its own load, before it is defined. `MethodInstantiater` relies on it: its `Class.forName` there takes the refusal as "not our problem" (`runtimeSystem/MethodInstantiater.java:285-294`).

## 2. Raised exceptions

**Wrong.** `FException`'s constructor put each exception into a static `HashMap`, from any thread, with no lock. Nothing reads it: `git grep` finds the field at its declaration and at the `put` alone, in both files. The lines are the team's, of `5a68404fdf`, 19 July 2012, or before.

**Now.** The three lines stay in both files as comments, and a comment gives their idea: the way back from an exception's Fortress value to the Java exception that carried it (P-210).

No program's result shows it. The heap does: a program that throws and catches `FailCalled` 300,000 times, run with `-Xmx2g -Xmn64m -Xlog:gc`, what the last collection left:

| library | base | change |
|---|---|---|
| the prelude | 256 MB | 2 MB |
| the one library | 274 MB | 4 MB |

With `-Xmx64m` the change prints 'caught  300000'; the base's run stood still with its old generation 98.75 % full until I stopped it.

## 3. The array factories' witness

**Wrong.** `array1` and `array2` tried twelve clauses `() -> Array1[\ZZ32,0,s0\]`, each a type that holds the length, so that each new length made the types of every clause tried.

**Now.** The patch `explorations/compile-ladder/plan-44/probes/array-witness.patch`, as it is. The witness is `__same[\T\](x: T): T = x`, which is never called, and a clause reads `ZZ32 -> ZZ32`. I added the comments: `array1`'s, which described the old witness, and the sentence of `additiveIdentity`'s that pointed to it. The library's precedent for a witness is `additiveIdentity`.

**What a new length costs.** `ManySizes.fss` beside the patch at 100 lengths and, cut, at 50, each run with `-Xlog:class+load`, lines of the log:

| | 100 lengths | 50 lengths | a length |
|---|---|---|---|
| base | 11,057 | 6,973 | 81.7 |
| change | 6,729 | 4,797 | 38.6 |

The time of `array[\RR64\](k)` for `k` from 1 to 200, one element written and the size read, on the one library at one thread, three runs each in turns: base 10.0, 11.6 and 15.2 s, change 8.4, 7.4 and 8.5 s; the process's CPU time in two of them, base 14.5 and 14.7 s, change 9.8 and 10.4 s. The second time takes 0.013 s on both. The machine: 4 CPUs, Intel(R) Xeon(R) Processor @ 2.10GHz, cpu family 6, model 207, 2100.000 MHz, booted 2026-12-23 14:38:23, JDK 25, load 11 to 14 from the batch's other workers.

**No array changed its kind.** The point to report was not reached. A program that makes an `array1` and an `array2` at 20 element types and prints whether each is a vector or a matrix gives the same 41 lines on the base and on the change, under walk and compiled: `Any`, `Object`, a trait, an object, a generic object, `String`, `Boolean`, `Char`, a pair, a nested pair, a quadruple, three arrow types, an array, a `Maybe`, `QQ` and `RR64` written, and `QQ`, `ZZ32` and `String` inferred from a value. Compiled at `()`: the same too.

**The test.** The goal holds on the base for each element type, so no test fails there. `tests/ArrayFactoryOtherTypes.fss` asserts the element types that no test held: `Any`, a program's own type, a pair of number types and an arrow type. The probe's case at `Number` stays in `ArrayFactoryAbstractNumber`, which holds it. Through `harness-one.sh` with `ArrayFactoryNumberTypes`, `ArrayFactoryAbstractNumber`, `ArrayInferredElementVectorWalk` and nine more programs of the factories: `OK (13 tests)`. Compiled, by `tools/suite-compiled/run.sh` on the first four: `LISTED 4 PASS 4 FAIL 0`. `ArrayFactoryOtherTypes` joins `explorations/compile-ladder/gate/suite-compiled.tsv`.

**The library's class files.** `jarcmp.py` on both trees' caches: the prelude's jars and thirteen of the one library's fourteen are the same; `FortressLibrary`'s differs, whose source changed and whose closures' names hold line numbers.

## 4. The debug text

**Wrong.** Eight of `CodeGenMethodVisitor`'s methods for an instruction passed `getStackTrace()` to `Debug.debug`, which built the text of the whole Java call stack before it asked whether the level was on.

**Now.** `getStackTrace` answers an empty text unless `Debug.isOnFor(2, Debug.Type.CODEGEN)`. That one place serves all its callers. `visitFieldInsn` also joined two strings for its line; it passes them apart, as the others do.

No program can see it. With the level on, `fortress compile -debug codegen 2 RaiseDbg.fss` still prints the stack under each instruction ('visitInsn:return', then 'CodeGenMethodVisitor.getStackTrace', 'visitInsn', 'voidEpilogue'). A compile of `CompilerBuiltin`, two pairs under load 15 to 17: base 43.7 and 48.4 s, change 39.9 and 32.2 s; the CPU times differ by less than their noise.

`grep getStackTrace` over the compiler and the run time finds no other text built so.

## 5. A grammar's cached parentheses (R-1468)

**Wrong.** `getPrintableFields` gave a template gap and an ellipsis only the fields that their own class declares. `_info` is `AbstractNode`'s, so the printer left it out, and the reader made a new one without the parentheses.

**Now.** `_info` is among their printed fields. The fields of the class that a gap stands for stay out: they are empty, and the reader refuses an empty one.

**Failing,** `nodes_util/TreeReadBackJUTest` over the base's code, after "Expected failure: testATreeReadBackIsTheTreeThatWasWritten fails with what a tree loses in the caches: ExprInfo._parenthesized, in For, true is read back as false":

    a tree loses in the caches {ExprInfo._parenthesized=2}, as {ExprInfo._parenthesized=in For, true is read back as false}
    Tests run: 1,  Failures: 1,  Errors: 0

**Passing:** `ant testOnly -DtestPattern=TreeReadBackJUTest`, BUILD SUCCESSFUL. The test puts `syntax_abstraction_tests/For.fsi` through walk's phases, writes it and each api that it depends on, `FortressLibrary` among them, as a cache entry is written, reads each back and compares every field but a node's number and its kept hash. It makes the trees in an empty store of its own, since a tree out of a filled one was read back already and shows no more what it lost there. It is `explorations/reviews/disk-caches-2026-12-22/scripts/RoundTrip.java`, made a unit test, and it asserts too that a gap in parentheses is among what it compares.

**The programs.** Two copies of `GrammarParenGapUse.fss` compiled one after the other in one caches folder with `FORTRESS_LIBRARY=one`: on the base the first rc=0, the second 'Could not determine all parameter types of function expression.', rc=255; on the change both rc=0, and both link and print PASS. `RoundTrip` over the grammars' apis of `syntax_abstraction_tests/` and `GrammarParenGap.fsi`, under the one library, after the compile's phases (20 files, 3 of them refused by the compile; 27 apis with those that they depend on, 106,467 nodes): on the base 8 parentheses are lost, on the change no field differs. The original `RoundTrip` also names a use's `_variables` there; that is its own fault, since it compares a map by `equals` and does not look into it.

## The other tests, all after the last edit of code

- `ant testOnly`, each BUILD SUCCESSFUL: `ClassLoadFailureJUTest`, `TreeReadBackJUTest`, `NodeHashJUTest`, `GenericInstanceTableJUTest`, `SyntaxAbstractionJUTest`.
- `ONE_JVM=1 junit.sh`, 18 files of `compiler_tests/`: the size loader's, `FirstLoadThreadsRungG`, `GroupJoinsOnJvmErrorCompiled`, those of `try`, `finally` and `forbid`, the helpers' raises, `XXXWhereVariableCallCompiled` with its link: `OK (35 tests)`.
- The same with `FORTRESS_LIBRARY=one`, 21 files of `one_library_tests/`: `OneLibraryComponents`, the four grammar tests, the throws and uncaught raises, `ForkedArgumentsStackOverflowCompiled`, eight of arrays: `OK (59 tests)`.
- `explorations/coordinator/tools/atomic-runs.sh`, since the loader changed: 72 PASS of 72.

## Decisions

1. **The history stays as it was, and the failures stand beside it.** Not taken: the name recorded only after the class is defined, as the review sketched it. A class asked for in the midst of its own load would then be made again without end, where today the null answer ends it (`MethodInstantiater.java:285-294`).
2. **The same object is thrown again.** Not taken: a new error for each request with the first as its cause. Then the message would not be the first's.
3. **A full stack or memory is not kept.** It says nothing of the class. Not taken: every error kept, which would lose a good class for the rest of the run.
4. **An ellipsis prints its info too.** Not taken: the gap alone. It is the same line, and the same fault: an entry that leaves out a field of its node.
5. **`TreeReadBackJUTest` reads through walk's phases.** The misc track runs against the prelude, under which a grammar's api does not check: `FortressAst`, which it imports, needs the one library.

## Defects found

- **NEW-K-1:** walk refuses `mk[\()\]()` for `mk[\T\]()` beside `mk[\T\](x: T)`, and so the library's `array1[\(), 2\]()`. The compiled path runs it on both libraries. It is as old as the base. Test: `tests/XXXGenericNullaryBesideOneAtVoid.fss`. Shown through `harness-one.sh`: as it is, 'OK Saw expected exception'; with the failing call taken out, 'Missing expected failure', red. It runs compiled, so it stands in step 7's list.
- Read, and no run shows it: `RTHelpers.getRTTIclass` and `RTHelpers.loadClosureClass` print a `ClassNotFoundException` and then throw an error of their own without it as the cause (`runtimeSystem/RTHelpers.java:49-54`, `:161-177`). The first error is on the error output, so nothing is lost there.

## Sentences of the specification made false

None. `grep -rn '~1468' Specification --include=*.tex` and the same for 417 print nothing.

## Points to report

None reached: no array is a vector or a matrix where it was not, or the other way round (section 3).
