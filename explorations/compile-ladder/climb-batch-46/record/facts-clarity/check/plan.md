<!-- The plan of the chunk "check" (10 entries of FACTS) of the clarity workflow's re-sort mode (tools/record-clarity/resort.md): the entries that climb batch 46 wrote new or rewrote whole, and with them those from beside the batches that no pass had taken. By the coordinator's clone, 2026-12-26, at `a390230655`; review-queue item 724. -->

# The plan of the chunk "check": the check of a unit, the stages that count its errors, the caches and a run's parts

**Why this run.** The batch's record writer brought these entries in line with what the batch built. The curator wants every new or reworded entry put through this one process, "so that they don't contain what they do not need to contain. They point to reports where they need to". They "mustn't contain things that go easily out of date. They must be evergreen." So the processor, the boot time, the load, the JDK's build, flags, counts to the unit and line numbers stand in the report that the entry names. The entry keeps the claim, its limits, and one size of an effect where a decision turns on it. A measurement stays as the measurement of the commit that it was taken at.

**What the run is for, beside the entries.** Each sentence is read at its source: the code of `main` as it stands, the rung's `REPORT.md` and `SKEPTIC.md`, and the entry or the row that it names, in its text of today. The assessment says for each entry whether a sentence would have a reader act or decide wrongly, and gives it with the words of its source.

**What a decision takes from an entry stays in it,** with its conditions. POSITIONS itself does not change here.

**The map does not know these entries.** The sorting map of 2026-12-02 and the checks of 2026-11-24 were made before them. This plan stands in their place. It gives no fate for a single claim: nobody has read these entries at their sources yet. The test of `resort.md` decides each. A fact whose gap is closed, and which says only that something works now, stays only if a worker or the planner would do something wrong without it. If all of an entry fails that test, it is removed, and its history keeps it.

## Receivers and givers outside the chunk

None. The chunks `dispatch`, `natives` and `check` run side by side, and no claim crosses from one into another by this plan. If an entry of one belongs with an entry of another, say it in `proposals.md` and leave both. On the same morning 16 other entries get a new text (F-443, F-444, F-489, F-491, F-497, F-498, F-502, F-519, F-536, F-537, F-538, F-589, F-592, F-599, F-634, F-646): look at an entry that one of these points to in `FACTS.md`, not in a copy.

## The entries

- F-665: rewritten in place, split, merged or removed, as the test finds. Subject: that of its opening.
- F-42: rewritten in place, split, merged or removed, as the test finds. Subject: that of its opening.
- F-111: rewritten in place, split, merged or removed, as the test finds. Subject: that of its opening.
- F-295: rewritten in place, split, merged or removed, as the test finds. Subject: that of its opening.
- F-100: rewritten in place, split, merged or removed, as the test finds. Subject: that of its opening.
- F-673: rewritten in place, split, merged or removed, as the test finds. Subject: that of its opening.
- F-348: rewritten in place, split, merged or removed, as the test finds. Subject: that of its opening.
- F-233: rewritten in place, split, merged or removed, as the test finds. Subject: that of its opening.
- F-261: rewritten in place, split, merged or removed, as the test finds. Subject: that of its opening.
- F-663: rewritten in place, split, merged or removed, as the test finds. Subject: that of its opening.

### F-665
- The plan's line: F-665 · as the test finds.
- Decisions that cite it: none.
- Its claims, word for word (C1 is the opening):

~~~
C1. After the type check and after the desugaring, `TreeCheck` asks every node of a component's tree for what the code generator reads of it, and stops the compile at a node that breaks a rule, unless its kind is in `TreeCheck.OPEN`.
C2. `compiler/TreeCheck.java`, called by `compiler/phases/DesugarPhase.java`.
C3. The message is 'A defect of the compiler, found in the tree that the type check left' or '... that the desugaring left', with the node's place: the phase that it names, or one before it, wrote the node wrong, and not the program and not the code generator.
C4. The rules: an expression has a type, solved, in normal form and in scope; a call holds the declaration that the checker chose; a node's type fits its parts'.
C5. Limits: the compiled path alone, since walk checks no types; an api is asked only for nodes that a phase should have replaced; a type that is well formed and wrong in the same way at every node passes; and a kind in `OPEN` breaks its rule in good programs, each for the cause that the list gives.
C6. The choices a later worker would get wrong: to guard against a missing or raw type where it is read, and not to repair the phase that wrote it; to make a node with a factory of `ExprFactory` that leaves the type out (`makeBlock(span, exprs)`, `makeTupleExpr(span, exprs)`, `makeVarRef(span, id)`); and to read a node's type as that of the value that its code leaves.
C7. An ascription is dropped after the check (`TypeAscriptionDesugarer`), so its value stays at its own type inside a block or an atomic expression that has the ascribed one, and that of a call of an ascribed function at the function's own range; what a compiled expression left is what `CodeGen.compile` answers (F-640).
C8. Tests: `scala_src/typechecker/TreeCheckJUTest`; good programs that it must let pass, `compiler_tests/AscriptionPassedOn`, `OpenTypeCallsCompiled`, `TypecaseClauseNamePassedOn`, `TypecaseNameOfTwoTypesInUnion`.
C9. Detail: `perf-probes/tree-check/REPORT.md`, "2. What each node holds" and "4. The causes, and what repairs each"; the ascription, `compile-ladder/rung-check-of-checked-tree/REPORT.md`, "3. The mend: what an ascription and a join leave above a value".
~~~

### F-42
- The plan's line: F-42 · as the test finds.
- Decisions that cite it: none.
- Its claims, word for word (C1 is the opening):

~~~
C1. The compiled checker runs the steps of a unit's check as a list, each once the steps that it needs are over, so an error of one step keeps no other from running, and it leaves out an error that only follows from another.
C2. A unit is an api or a component.
C3. `StaticChecker.STAGES` gives each step its name, whether it runs over apis, components or both, and the steps that it needs: some without an error, the others only over.
C4. A cycle in the type hierarchy still ends the check, since every later step climbs the hierarchy.
C5. A step that dies is not over, and what it died on is reported only where no error is shown.
C6. The overloading, the export and the variance check compare declarations: an error of theirs is a follow-up, and not shown, where an earlier error refused a declaration at its place, or a type that such a declaration's header names, at any depth (`scala_src/typechecker/FollowUps.scala`, which says what each kind of error refuses).
C7. The type check's errors are shown, but for an ambiguous call whose declarations the overloading check refuses, and a component's error where it uses a declaration that is refused in an api; an api's errors do not end the check of the component that imports it.
C8. The code generator goes on after a declaration that it refuses and throws all its refusals at the end as one exception (`codegen/Refusals.java`), and a link compiles every component, also after a refused one.
C9. Limits: an error of the parse, the name binding or the grammars still ends the command; the code generator stops a body at its first refusal; it makes no code where the check found an error, so its refusals come once the check is clean; a member is known by its name, so an error whose code calls another type's method of a refused method's name is hidden where the declaration around names a type that has the refused one; the statements of a block after a variable whose type is not written and whose value is refused are not checked, since the variable has no type.
C10. The choice a later worker would get wrong: to end the check at an error by hand.
C11. A new step of the check is a row in `STAGES`, and its name goes into `COMPARING` if it compares declarations.
C12. Tests: `compiler_tests/XXXErrorsOfEveryStage`, `XXXFollowUpErrorsNotShown`, `XXXErrorsOfApiAndComponent`, `XXXMissingBesideRefusedMember`, `XXXLocalFunctionErrorReported`, `XXXErrorsBesideRefused`, `XXXErrorsBesideRefusedApi`, `XXXErrorsBesideUnseenApi`, `XXXMissingParameterTypeReported`, `XXXBranchErrorsReported`, `XXXRefusedDeclarationsAllReported`, `XXXRefusedInBothComponents`, `XXXRefusedCodeBesideTypeError`.
C13. Detail: `perf-probes/all-errors/REPORT.md`, "3. How the check goes on"; `compile-ladder/rung-every-error/REPORT.md`, "1. What was wrong, and what changed", and its `SKEPTIC.md`, "What was wrong, and the repairs".
~~~

### F-111
- The plan's line: F-111 · as the test finds.
- Decisions that cite it: none.
- Its claims, word for word (C1 is the opening):

~~~
C1. The checker-count and distance stages run the compiler as it is, up to the type check, over the interpreter's library, with the settings of the command `typecheck`.
C2. So an edit under `Specification/`, `Documentation/`, the test corpora, walk's evaluator and natives (`interpreter/evaluator/`, `interpreter/glue/`), or `explorations/` outside the stages' own folders cannot move their counts.
C3. Those folders are `explorations/coordinator/tools/check-stages/`, `checker-count/` and `distance/`.
C4. Both stages check the library, not the tests.
C5. Both run one program, `tools/check-stages/CheckStages.java`: it takes the library, the switches and the phases from `Shell.useSettingsOf("typecheck")` and the property `fortress.library=one`, and prints what the checker's listener is told (`StaticChecker.Listener`), with no copy of the compiler and no text edit of it.
C6. None of the phases is walk's own: walk's `OVERLOADREWRITE_FOR_INTERPRETER` is not among them, and walk's evaluator is not a phase.
C7. Compiler code that names walk's classes, such as `SimpleClassLoader`, was read and does not change what the checker reports.
C8. The library names walk's natives in strings: a glue class, which only walk resolves, or a helper of `nativeHelpers/`, whose binding the checker sets against the helper's Java types (F-298, F-666).
C9. A type parameter without a bound is bounded by `Any`, as in a compile (F-296).
C10. Evidence: read in `CheckStages`, `Shell.useSettingsOf` and `PhaseOrder`; on a library with errors put into it the stages gave the counts of the patched copies that they replace, the checker count those and the errors behind them (`perf-probes/all-errors/REPORT.md`, section 5).
C11. Tests: `tools/checker-count/test_run.py`, `tools/distance/test_classify.py`.
~~~

### F-295
- The plan's line: F-295 · as the test finds.
- Decisions that cite it: none.
- Its claims, word for word (C1 is the opening):

~~~
C1. The distance stage counts every error that a step of the check finds, an api's and a follow-up too, and names each crash.
C2. So an error in an api that only a later target checks cannot hide, and neither can one that the programmer is not shown.
C3. `tools/check-stages/CheckStages.java` prints a line for each step of each unit's check with its number of errors (`@@SC STAGE`), for each error (`@@SC ERR`), for a step that died (`@@SC CRASH`), for a declaration on which the type check died (`@@TC DECL-CRASH`), and for a unit's end with the number of errors that the programmer is shown (`@@SC UNIT`).
C4. `tools/distance/table.py` counts the distinct errors of the `@@SC ERR` lines and gives a `#crash` row of kind `stage`, `decl` or `target`.
C5. Its `#total` is `none:` where a target stopped before the checker reached its component, with errors that print no such line, as a parse error.
C6. Tests: `tools/distance/test_classify.py`, `Readings`; `tools/checker-count/test_run.py`.
C7. Detail: `perf-probes/all-errors/REPORT.md`, sections 1 and 5.
~~~

### F-100
- The plan's line: F-100 · as the test finds.
- Decisions that cite it: P-211.
- Its claims, word for word (C1 is the opening):

~~~
C1. `ant compileAll` leaves the caches folders as they are, and nothing takes what another build of the compiler made.
C2. The folders are `default_repository/caches`, `local_repository/caches` and `default_repository/caches-one`.
C3. The build's stamp is in the name of each entry (F-589), so a compile, a link and walk find none of another build's, and after a build that changed the implementation each component is made again when it is next asked for.
C4. `fortress run` compiles nothing, and refuses a program with a part or a wrapper of another build (F-673).
C5. So an old library jar in a folder is no sign that a build failed to clean.
C6. `explorations/coordinator/tools/library-build.sh`, run after such a build, makes both libraries.
C7. Then it takes out of the tree's two folders the names of `bytecode_cache/` that lead to another build's code, each with the folder of a linked program's parts, `NAME.parts`, and the wrappers that another build made, so that a reader of the whole folder, as the gate's class check, finds this build's code alone.
C8. A program that lost its name so is not found by a run, 'Could not load NAME', until it is compiled or linked again.
C9. The older code stays in `analyzed_cache/` until the store drops it.
C10. The folders grow with the builds: one worktree held 42 and 74 MB when it was seeded, and 140 and 216 MB after two builds with both libraries and some unit tests (measured once).
C11. A folder that a compiled run has used also holds the linker's `global.map`, which git does not track; the linker writes a missing one again, as four zero bytes (`RepoState.initRepoState`).
C12. A file `implementation.stamp` in a caches folder is an older build's, and nothing reads it.
C13. `ant cleanCache` deletes the three folders.
C14. `Shell.resetRepository` empties the calling run's caches folder (`ProjectProperties.CACHES`): `CompilerJUTest`, `LibraryJUTest` and `OneLibraryJUTest` call it unless `fortress.junit.reset` is false, as `testFast` sets it, and `NightlyCompilerJUTest`'s `main` calls it always.
C15. Evidence: `build.xml`, "The caches and the implementation" (read); a program that was run after a second build, before and after `library-build.sh` (observed).
C16. Tests: `repository/ProgramPartsJUTest.testAnotherBuildAndAnotherLibrary`, `explorations/coordinator/tools/test_library_build.py`.
C17. Detail: `compile-ladder/rung-parts-that-fit/REPORT.md`, "3. The runs" and "5. Points to report".
~~~

### F-673
- The plan's line: F-673 · as the test finds.
- Decisions that cite it: none.
- Its claims, word for word (C1 is the opening):

~~~
C1. `fortress run` compares the parts of a program before its first statement, and refuses parts that were not made for each other.
C2. The parts are the program's code, that of each component whose classes the parts' classes name, at any depth, and the library's root components.
C3. They fit if this build of the compiler made them all, for this run's library; if they saw one text of each api and one version of each imported Java class; if each fact that a part's code was made for (F-630) is what the other part publishes now, where it was not nothing: code that was compiled while the other component was not written yet, or did not pass its check, rests on nothing of it and fits it; if each component that the code names has code; and if each wrapper of a Java class that the code calls is there and this build's.
C4. A run that refuses exits with 1 and prints on standard error 'The parts of P do not fit together, so it is not run.', at most six lines that name what does not fit, and the command 'fortress link P.fss'.
C5. It compares what lies beside the parts' code in the store, `.fingerprint` and `.asked` (F-589), and reads no source and no jar.
C6. A part's code is the jar in which the class loader finds the component's class, and not the one to which the component's name leads by then: the JVM follows the names of the class path once, as it starts, and a compile can end between that and the judging (observed).
C7. A linked program is judged by the parts that it was linked to, so a later compile of a part does not touch it.
C8. Limits: a program can be refused that would run to its end, where an api's text differs in a comment alone, where a part's numeral coercion has another body and the same value, or where the run would never come to a missing component; code with nothing beside it, made by hand, is not judged; after a build of Fortress that failed, which has no stamp, nothing is said of builds; what a tool writes over a jar is not seen; and where the files beside a part go away while the run reads them, the program starts unjudged (the last four read in the code).
C9. The choice that a later worker would get wrong: to take the message for a fault of the caches and to empty a folder, where `fortress link` of the program is the step; if it is refused after a link, that is a defect.
C10. Source: `runtimeSystem/ProgramParts.java`, `NativeWrappers.java`, `MainWrapper.main`.
C11. Tests: `repository/ProgramPartsJUTest`, against the prelude in `testFast`'s misc track and against the one library in `OneLibraryJUTest`.
C12. Detail: `compile-ladder/rung-parts-that-fit/REPORT.md`; `perf-probes/facts-fields/REPORT.md`, "3. The check at `run`" and "4. Decisions".
~~~

### F-348
- The plan's line: F-348 · as the test finds.
- Decisions that cite it: none.
- Its claims, word for word (C1 is the opening):

~~~
C1. A compiled program initializes the class of every component that it uses before `run`, in a root task on a pool of one thread.
C2. The root task is one task that initializes every class in turn, on a pool of one thread made for it and shut down after.
C3. The classes are the program's component class, then that of each component whose declarations its classes name, at any depth, by the names that lie beside each component's code since its compile (`ProgramParts.classes`).
C4. The program's arguments are set before it.
C5. Where a numeral's value is no JVM constant, the numeral's coercion makes it once and a static field keeps it (F-347, a numeral's one value at its place).
C6. Such a numeral at a type that names no type parameter is converted by the root task, with no transaction, in an imported component too, and the coercion's side effects come before the program's first output.
C7. A coercion that raises there ends the program before `run`, also where a `try` in `run` surrounds the numeral's place (observed for an imported component).
C8. A coercion whose body puts two calls of the program's own functions in one operator or one argument list, as `small(n) - small(m)` does, forks a task; in the root task such tasks run in place, one after another.
C9. A numeral at a type that names a type parameter is converted at its first evaluation.
C10. A top-level variable's initializer is not in the class's initializer: it runs at the variable's first use, inside the transaction of an `atomic` block that reads it first (R-1751).
C11. A component that is imported and whose declarations no class names is not initialized.
C12. The initialization of the imported components costs each start about 30 ms of processor time on the prelude and 130 to 180 ms on the one library, the median and the least of 15 runs.
C13. Source: `runtimeSystem/`, `MainWrapper.main`, `FortressExecutable.initializeInRootTask`, `ProgramParts.classes`.
C14. Tests: `compiler_tests/NumeralPlaceFilledBeforeRun`, `NumeralCoercionSpawnCompiled`.
C15. `NumeralCoercionSpawnImported` passes also where the imported component waits for its first use: its coercion's work is too short to show it.
C16. Detail: `compile-ladder/rung-parts-that-fit/REPORT.md`, "1. What was wrong, and what stands there now"; the program that stopped for good, `reviews/batch-45-review.md`, "1.2 An imported component is not initialized before `run`"; the root task, `compile-ladder/rung-numeral-leftovers/REPORT.md`, "1. What changed and why" and "10. Points to report"; the cost, `perf-probes/facts-fields/REPORT.md`, "3. The check at `run`".
~~~

### F-233
- The plan's line: F-233 · as the test finds.
- Decisions that cite it: none.
- Its claims, word for word (C1 is the opening):

~~~
C1. The compiled checker types a block's local functions with their group in scope.
C2. So a local function with no written return type whose body calls another member of its group, as `Array3`'s `asString` does, checks; one that calls itself is refused for its reference cycle, as a top-level function is.
C3. Gated by `compiler_tests/LocalFunctionSiblingInLoop`, `one_library_tests/LocalFunctionSiblingCall` and `compiler_tests/XXXLocalFunctionRecursiveUntypedReturn`.
C4. Detail: `compile-ladder/rung-checker-bounds/REPORT.md` section 6.
~~~

### F-261
- The plan's line: F-261 · as the test finds.
- Decisions that cite it: none.
- Its claims, word for word (C1 is the opening):

~~~
C1. Under walk, `unsigned` reinterprets the bits, so a negative exponent converted for an unsigned power overflows at run time.
C2. `unsigned(-1)` is `4294967295`, and `2^unsigned(-1)` raises `IntegerOverflow`, not a sign error.
C3. No test checks it.
C4. Detail: `reviews/integer-power-fable-judgement.md` sections 8 and 9.
~~~

### F-663
- The plan's line: F-663 · as the test finds.
- Decisions that cite it: none.
- Its claims, word for word (C1 is the opening):

~~~
C1. An import's alias can be used for a type or an object without parameters on both paths, for a function or an object with parameters under walk alone, and for a variable or an operator on neither path.
C2. Compiled, a call of a function by its alias, or the construction of an object with parameters by its alias, as `Car(4)` after `import A.{ Bar => Car }`, compiles and dies (R-1775).
C3. An alias of a variable or an operator binds nothing (R-1181).
C4. A type is refused by its alias where another import offers the type's own name, the library's import among them (R-1777).
C5. The own name of an aliased function still binds beside the alias, so a call of that name stops where the unit declares a function of that name at the same parameter type (R-1779).
C6. By the specification the alias takes the place of the declared name (`Specification/basic/components/source-code.tex`, "Import Statements"), so each of these is a defect.
C7. Evidence: observed in tests, `tests/ImportAliasTypeWalk` (a type and an object without parameters, on both paths), `tests/ImportAliasFunctionWalk` (walk), and the rows' expected failures; the alias of a variable and the compiled `Car(4)`, observed in runs that no test holds.
C8. Detail: `compile-ladder/rung-walk-imports-and-overloads/REPORT.md`, "Imports (R-1692, R-1731, R-1665)" and "5. Defects found".
~~~

