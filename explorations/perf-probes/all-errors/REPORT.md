<!-- Every error of a compile (piece 1 of the clean-up batch): the code generator goes on after a declaration that it refuses, the static check is a list of stages with what each needs, follow-up errors are not shown, one function gives each command its settings, and the distance and the checker count use the compiler as it is. Which tests changed and why, the two tools compared with the patched ones on one tree, the byte oracle and the class check, the merges with the other branches. R-1286, R-1292. -->

# Every error of a compile

Piece 1 of `explorations/reviews/cleanup-batch-candidates-2026-12-24.md`. Base: `edd573470`. Base build: `/home/user/fortress-base-main`. Java and Scala paths are under `ProjectFortress/src/com/sun/fortress/`, tests under `ProjectFortress/compiler_tests/`.

Words used here. To *refuse* a declaration is to report an error about it. The code generator also *dies* on some: it stops with an exception that is no message of its own. A *stage* is one step of the static check of one api or component, such as the overloading check. A *follow-up* is an error that an earlier one can have made, and that can go when the earlier one is repaired.

## 1. What the branch brings, and how a rung takes it

**The piece is finished.** Merge `probe/all-errors`. Section 6 has the conflicts with the other branches and how each is resolved.

| file | what changes |
|---|---|
| `compiler/codegen/Refusals.java`, new | what the code generator refused in one component: `add` notes it with its place, `report` throws all of it at the end |
| `compiler/codegen/CodeGen.java` | the inner class `EachDeclaration` compiles each declaration by itself. `forComponent`, the members of a trait (`dumpTraitDecls`) and those of an object (`forObjectDeclPrePass`) go through it; `fieldsAlone` for the fields; `generateTopLevelOverloads` notes a refused set and goes on |
| `exceptions/CompilerError.java` | one error can list several (`errors()`) |
| `compiler/StaticChecker.java` | `STAGES`, the list; `Check`, one unit's check with a method for each stage; `Listener`, who is told what each stage finds |
| `scala_src/typechecker/FollowUps.scala`, new | which errors are follow-ups |
| `scala_src/typechecker/STypeChecker.scala`, `impls/Decls.scala` | `checkAlone`: a declaration that the type check dies on does not end the check of the others |
| `scala_src/typechecker/impls/Functionals.scala`, `DeclarationChoice.scala`, `exceptions/AmbiguousCall.java` (new) | an ambiguous call says which declarations it ties. The held ties (F-408) are gone, and `ErrorLog`'s part for them |
| `scala_src/typechecker/ExportChecker.scala`, `VarianceChecker.scala`, `nodes_util/MultiSpan.scala` | an export error can lose the entries that are follow-ups; the variance check reports each error, not the first; an error at two places gives both |
| `compiler/phases/{Phase,PhaseOrder,TypeCheckPhase}.java`, `compiler/typechecker/TypeCheckerResult.java`, `useful/Useful.java` | a phase that finds errors returns them, and the later ones do not run |
| `repository/GraphRepository.java` | `refreshGraph` checks the component also where an api has errors (`checkAgainst`), and goes on to the next component of a link. After a refusal it keeps nothing of what it makes, so a program whose link is refused stays as it was |
| `Shell.java` | `useSettingsOf(command)`: the one place that gives a command its library, switches and phases |
| `explorations/coordinator/tools/check-stages/CheckStages.java`, new | listens to the check and prints a line for each thing that it is told. Both tools run it |
| `tools/distance/run.sh`, `table.py`, `errors.py`, `compare.sh`, `test_classify.py`; `tools/checker-count/run.sh`, `test_run.py` | the two tools on the compiler as it is |
| deleted | `tools/distance/{add-patch.py,shadow-patch.py,DistanceMulti.java}`, `tools/checker-count/{WorldFlip.java,shadow-src/}`, `tools/after-repair/stages-fit.sh` |
| `tools/gate-functions.sh`, `workflow-scenarios.js`, `climb-batch-workflow.js`, `batch-roles/{gate,gather,judge-tree,repair}.md` | nothing asks any more whether a patched copy still fits |
| fifteen new and seven changed files of tests | section 4 |

**What the rung must not repeat.** The tests were seen to fail on the old code (section 4). The tools were compared on two trees (section 5). The oracle, the class check, the comparison of 1,675 programs and the runs of all expected failures stand in section 5.

**What a change of these files no longer costs.** No tool finds a line of `CodeGen.java`, `StaticChecker.java`, `TypeCheckPhase.java` or `DesugarPhase.java` by its text.

**What is left open:**

- What the code generator refuses is still thrown as an exception, with a Java trace, and not printed as `File X has N errors.` All tests with a `compile_exception_*` key compare it so. The change is small now (`CompilerError.errors()` has the list), but it rewrites those tests.
- One refusal for each function body and each field: the code generator stops at the first refused expression of a body.
- An error before the check (the parse, the binding of names, the grammars) still ends the command, as it did.
- Where an api's own errors stop the command `compile`, the component is checked and no code is made. A component whose check finds errors gets no code either, so its refusals by the code generator come once the check is clean.

## 2. How the code generator goes on

`EachDeclaration.accepts(declaration, step)` runs the step on a visitor. If the step throws, three things follow:

1. `Refusals.add` notes what was thrown, at the place that the error names, else at the declaration's.
2. The declarations after it are compiled by a copy of the visitor as it was before the first of the list. So no name in scope, open method, class writer or flag of the refused one is left.
3. The places of numerals that the refused one had noted for the component's initializer are taken out. The copies share this list, and code is made of it at the end of the component. What else they share goes into the jar, which is not written.

A trait or an object with a refused member is itself refused, once all its members were tried (`end`). A constructor with a refused field is followed by each field's value by itself, from the visitor as it was before the constructor (`fieldsAlone`).

`forComponent` ends with `refusals.report()`, before the jar is written, so a component with a refusal leaves no jar. A single refusal is thrown as it came: same class, same text. Several are thrown as one `CompilerError` that lists them in the order of the places, each once. An exception that is no `CompilerError` is reported with its class at the declaration, and is attached, so its trace is printed.

An `OutOfMemoryError` and the JVM's other lacks of a resource end the compile at once. A stack that ran over does not (`Useful.canGoOnAfter`).

**The code generator's one follow-up.** The overload sets that the overload rewrite declares are built before any code. Where one is refused, a declaration that names it has nothing to refer to, so what is thrown there is not shown. Nothing else is hidden. A call of a refused function compiles, since it needs the callee's header alone.

## 3. How the check goes on

`StaticChecker.STAGES` gives for each stage its name, whether it runs over apis, components or both, and the stages that it needs: some *clean*, without an error, the others only *over*.

| stage | of | needs clean | needs over |
|---|---|---|---|
| linking | apis | | |
| hierarchy | both | linking | |
| apiextract | components | hierarchy | |
| normalize | both | hierarchy | apiextract |
| acyclic | both | | normalize |
| wellformed1 | both | | normalize |
| thunker | components | | normalize |
| typecheck | components | | thunker |
| leftover | both | acyclic, wellformed1, typecheck | normalize |
| wellformed2 | both | | normalize, typecheck |
| overloading | both | | acyclic, typecheck |
| export | components | | acyclic, typecheck |
| variance | both | | normalize, typecheck |

The hierarchy must have no cycle, since every later stage climbs it. All else goes on. A stage that dies is not over, so what needs it does not run.

**How a follow-up is told from an error of its own.** The stages are of two kinds.

- *Those that judge each place by itself*: linking, hierarchy, acyclic, the two well-formedness checks and the type check. Their errors are shown, all of them. Within the type check, an expression that is refused already gives no second error around it; that is the team's rule, and it is unchanged.
- *Those that compare declarations*: overloading, export and variance. Their errors rest on the headers of the declarations at their places, and on those of the types that these headers name, at any depth. Such an error is a follow-up where an earlier error refused one of these: where it lies in the header; or in the body, if the declaration's type is not written and comes of the body; or if the type check found no type for it at all.

Everything else that a comparing stage finds is shown. An export error lists several declarations, and loses only those of its entries that are follow-ups.

Two more rules:

- An ambiguous call is a follow-up of an overloading error whose declarations are all among the ones that the call ties. The repair of the set repairs the call.
- Beside apis with errors, the component is checked against the apis as they are. An error of it is a follow-up where the code at its place, or its text, names a declaration that is refused in an api.

What the check dies on is reported only where no error is shown, since the error can be its cause. It is then thrown as before.

`programs/FoundTypes.fss` shows the rule: `g`'s type comes of its refused body, two `h` are compared at `g`'s type, and a method's type comes of another refused body. The program has three errors, and three are shown, none about `h` or the method's override.

## 4. The tests

**New, each seen to fail on the old code.** Command, with the base build: `echo "Expected failure:"; $OLD /home/user/fortress-base-main <tree>/tmp/old-caches junit <the .test files>`, where `OLD=explorations/coordinator/tools/old-fortress.sh`.

| test | what it holds | the old code |
|---|---|---|
| `XXXRefusedDeclarationsAllReported` | nine refusals of the code generator: in a trait's methods, an object's fields and methods, functions and a variable, with good ones between them | the one at 18:9 |
| `XXXErrorsOfEveryStage` | seven errors, of five stages | two |
| `XXXFollowUpErrorsNotShown` | five errors, and no word of the follow-ups | three |
| `XXXErrorsOfApiAndComponent` | errors of an api and of the component that imports it | the api's |
| `XXXRefusedInBothComponents` | a link, each of whose two components has refused code | that of one |
| `XXXRefusedCodeBesideTypeError` | a link, one component with refused code and one with a type error | the refused code |

```
F. compile ProjectFortress/compiler_tests/ErrorsOfEveryStage …
File ErrorsOfEveryStage.fss has 2 errors.
 Saw failure, but did not satisfy compile_err_equals; expected …
File ErrorsOfEveryStage.fss has 7 errors.
FAILURES!!!
Tests run: 4,  Failures: 4,  Errors: 0
```

The first form of `XXXRefusedDeclarationsAllReported` was in that run; its present form and the two links were run after: `Did not satisfy compile_exception_equals`, and `Tests run: 2,  Failures: 2,  Errors: 0` with `Did not satisfy link_exception_equals`.

**Changed.** Four tests of refusals changed. In each the program has more errors than the old compiler showed; the text of each error is as it was. They too were seen to fail in their new form on the old code (`Tests run: 5,  Failures: 5`, with the first form of the test above).

| test | was | is | why |
|---|---|---|---|
| `XXX0v` | 1 error | 2 | the component also lacks the `run` that `Executable` asks for. The old check left out the export check after an overloading error |
| `XXXCoercionTieEachTime` | 4 errors | 5 | the two coercions into `K` that make the calls ambiguous are themselves an invalid pair |
| `XXXGenericMethodNoMeetTieBesideTypeError` | the call is ambiguous | the set is refused: `Invalid overloading of tb in object Both` | the call is the follow-up. This is R-1286 |
| `XXXOverrideReturnTypeTieNoValueCall` | the call is ambiguous | the override's refusal, and the call's error | the set's error was never reached. This is R-1292 |

`compiler_tests/{CoercionTieEachTime,GenericMethodNoMeetTieBesideTypeError,OverrideReturnTypeTieNoValueCall}.fss`: their first comments say what is reported now.

`DeclarationChoiceJUTest` (the revival's) lost the argument for held ties.

**What a program with several errors shows now.** `programs/HeadersIllFormed.fss`: the old compiler shows its four ill-formed types; the new one also the override of `p` with a return type that does not fit and the object without a body for `p`. `programs/RefusedFields.fss`: nine refusals in place of one.

## 5. What shows that nothing else changed

**The two tools, on one tree with errors.** `evidence/seeded-errors.patch` puts slips into `FortressLibrary.fss`, `List.fsi` and `Stream.fsi`: wrong return types, two functions of one signature, an argument outside its bound, declarations that no component has. The patched tools ran on it with the base's compiler, the new ones with the branch's, as it was before its last two edits, which are in `CodeGen.java` and `GraphRepository.java` and which neither tool's run comes to: no stage of the check changed after.

- *Distance:* the same table, row by row, but for `#shadow`, which is gone, and the same `errors.tsv`: `#total 15`, in classes M1 2, O1 1, R3 4, X1 3, V1 2, NM 1, OT 2, `#crash none` (`evidence/distance.txt`).
- *Checker count:* the patched tool's table has `#total 5` and `#locations 4`, the new one `#total 12` and `#locations 13` (`evidence/checker-count.txt`). Every place and text that the old one reports is among the new one's. The rest are the errors that the early returns hid: the count now shows what a programmer sees. Its `#api` rows are now the errors that are shown, each once: `List` 3 and `Stream` 3. The old rows had repeats: `List` 6 for its 3 errors, `Stream` 8 for the 2 that it came to.

**The two tools on the branch's own tree.** Distance `#total 0`, `#crash none`; count `#total 0`, `#locations 0`, `#crash none`: the patched tools' tables but for the row `#shadow`. So the distance and the count of the last landed gate stand, and at 0 the two countings agree.

What the tools' settings were, `CheckStages` gets from the compiler: `Shell.useSettingsOf("typecheck")` and `-Dfortress.library=one`. The distance's `-Dprobe.*` switches are gone.

**Their own tests:** `checker-count/test_run.py` OK, `distance/test_classify.py` OK, `test_gate_beside.py` and `workflow-scenarios.js` `problems: 0`.

**1,675 programs, compiled by the old and by the new compiler** (`4e9e77081`, which differs from the last code for links alone), each in one JVM, and what each command prints compared: 1,244 on the compiler's prelude (`compiler_tests/`, `other_compiler_tests/`, `library_tests/`, `parser_tests/`), and 431 on the one library (`one_library_tests/` and the library's components). 1,645 give the same text. Of the other 30:

- 12 differ in the path of the tree alone.
- 11 show more refusals of the code generator: `AccessorTypeWhereBound`, `Compiled3.k`, `3.m`, `3.p`, `6.ao`, `6.av`, `EnsuresOutcomeBound`, `VarargsExpansionMeetThird`, `VarargsMethodLowerTraitAtNoArgument`, `OneLibraryNumeralArrayInTuple`, `TryAtomicExprNumeralArms`. On `Compiled6.ao` and `6.av` the generator dies. The old compiler printed `OptionUnwrapException` with no place; the new one names the declarations.
- 6 have more errors of the check: the four of section 4, `CoercionTieAmbiguous` (1 error, now 2) and `patternMatching1` (1, now 3). The test of the fifth asks with `contains` and passes; the sixth is only in `AfterDisambiguate.test`, which stops before the check.
- `XXXOprParamTwoObjectsOneInstance` names its two declarations in the other order. Compiled alone, both compilers give one order; in a JVM that has compiled others it varies.

**The class files.** None changed. On `b28d26e33`, `explorations/coordinator/tools/byte-oracle/oracle.sh /home/user/fortress-base-main /home/user/fortress-all-errors tmp/oracle`, exit 0:

```
TOTAL jars 339, entries 33994, classes 26367, jars differing 0
FLIPS 52, caught 52
```

The class check, `tools/link-check/link-check.sh`, over the prelude's and the one library's folders of both halves of that run: the same counts for the base and the branch, and `new: none` in all four (one library: 2,355 classes, 51,116 calls and field accesses; prelude: 495 classes, 8,463, with the known R-1698).

**The suites' tests that it can reach,** on `b28d26e33`:

```
ONE_JVM=1 …/merged-tests/junit.sh xxx ProjectFortress/compiler_tests <all 611 XXX*.test, and the 65 that link for them>
OK (677 tests)
FORTRESS_LIBRARY=one ONE_JVM=1 …/junit.sh xxxone ProjectFortress/one_library_tests <all 33 XXX*.test, and 10 that link for them>
OK (44 tests)
…/rung-inference-walk/harness-one.sh tmp/h1 <the 234 .test of tests/ with their programs, and all XXX*.fss>
OK (377 tests)
```

`library_tests/XXXRR32EqualityRungV.test` with the test that links for it: `OK (2 tests)`. These hold every expected failure of `compiler_tests/` and `one_library_tests/`, each folder in one JVM, and walk's refusals, at load and at the run. Unit tests, each class OK: `DeclarationChoiceJUTest` (4), `ComponentStoreJUTest` (26), `NeighbourCompilesJUTest` (14), `ComponentFactsJUTest` (4), `TreeReadBackJUTest`, `SiblingFolderJUTest`, `SyntaxAbstractionJUTest`. On `4e9e77081`, which lacks one condition of `GraphRepository.java`: `KeptChoiceJUTest`, `ConstraintJUTest`, `TypeAnalyzerJUTest`, `STypesUtilJUTest`, `MethodSizeJUTest`, `NumeralCoercionFoldJUTest`, `OpenedSizeTableJUTest`, `LocalTransactionCheckJUTest`, `ForkByWorkJUTest`, `ArmInLineJUTest`, and the six on the order of the code generator's output (`DispatchOrder…`, `ClosureTableOrder…`, `GenericFinderOrder…`, `NarrowingBridgeOrder…`, `DispatchInferenceOrder…`, `ForwarderOrder…`). The build leaves `TopLevelEnvGenJUTest` out as broken (`build.xml:1397`). No whole suite was run.

**Programs written to break it.** `programs/`, compiled with the branch. For each, every error shown was looked at in the source, and every error put there was looked for.

| program | what it tries | result |
|---|---|---|
| `CycleBesideBody` | a cycle of traits beside a type error of a body | the cycle's 2 errors; the check cannot climb such a hierarchy |
| `FoundTypes` | types that come of refused bodies, at any depth | 3 errors, no follow-up |
| `HeadersIllFormed` | ill-formed types in headers, and functions that use them; two errors that rest on neither | 7 errors: the old compiler's 4, the override's 2 (one for each instance of the trait, as the old compiler gives alone) and the missing body |
| `DeathBesideErrors` | R-756's program, on which the type check dies, with two errors beside it | 3 errors, and no word of the death; the old compiler shows the death alone |
| `RefusedMembers` | refused bodies in generic objects and functions, numerals before and after them | 4 refusals, no false one |
| `RefusedFields` | refused fields one by one and in a tuple, a refused overload, a refused variable that others read | 9 refusals, no false one |

These, the 1,675 programs and `ComponentStoreJUTest` found five faults of the branch's own first form, all repaired: an object's second refused method was not shown; the variance check no longer ran over apis (`XXXObjectParameterVarianceImported` compiled); a follow-up export error was shown where the first error's place lies in an api (`Compiled5.y`); a refused constructor hid its later fields; a link with a refused part still kept the new code of the program, which then ran with the part's old code (`testARefusedLinkLeavesTheProgramAsItWas`).

## 6. The merges

Tried as merges of text, not built. `evidence/onto-together.py` makes the resolutions of the table in one step; run on `b28d26e33` and `0dddd369e` it left no conflict, and no name that this branch or another took away is still used in the merged sources or tools. `probe/together` (`0dddd369e`) holds `entry`, `native-node`, `tree-check`, `class-plan-switch` and `one-evaluator`, so one merge of this branch into it meets what the gather meets:

| file | the conflict | the resolution |
|---|---|---|
| `CodeGen.java`, `generateTopLevelOverloads` | `entry` calls `os.generateAnOverloadDefinition(cw)`, without `s2` | this branch's `try` around the whole, with `entry`'s call; `s` and `s2` go |
| `CodeGen.java`, the orphaned functional methods | `entry` has `functionalMethodWrapper(ofm.ast())` for the body | `entry`'s body, after this branch's `if (refusals.isEmpty())` before the line that is printed |
| `CodeGen.java`, `forComponent` | `class-plan-switch`'s loop `if (ClassPlan.SHOW) …` stands where `EachDeclaration each` is made | both, its loop first |
| `Shell.java`, `subMain` | `native-node` takes out `BuiltinPrimitiveRewriter.setEnabled(false)`, which this branch moved | this branch's text; delete that line in `useSettingsOf`, or the build fails, since the class is gone |
| `tools/distance/shadow-patch.py` | changed by `tree-check`, deleted here | deleted: its reason, the tolerant mode, is gone |

`StaticChecker.Check.noneOpen` can then be the call of `assertAfterTypeChecking` alone, since `tree-check`'s throws itself.

Alone against this branch: `runtime-alone` and `one-evaluator` have no conflict. `place-and-form-build` (`02d0e6205`) has five in `CodeGen.java`: the two above of `entry`; `forChainExpr` is deleted beside `EachDeclaration`, which stays; `instanceInitForObject` takes `params` too, inside this branch's `try`; the body of `emitNumeralSiteInitializer` stays for one place, with its `compile(site.whole, Wanted.ANY)`. There `fieldsAlone` must call `g.compile(init, Wanted.ANY)` in place of `init.accept(g)`, which no conflict shows. `class-check-gate` (`4f967eed5`) has three, in `batch-roles/{gate,repair}.md` and `workflow-scenarios.js`: its new text, without its sentences and constants on stale shadows and `stages-fit.sh`.

`entry` and `native-node` conflict with each other in three generated files of `nodes/`: the generator writes them again. `entry` and `class-plan-switch` conflict in `OverloadSet.java`; `probe/together` has that resolved.

## 7. For the record

**Rows that the branch closes.** R-1286 and R-1292, each by the test that its row names (section 4).

**Entries that it makes false:**

- F-42, "The compiled checker skips a compilation unit's overloading check …". Draft: *The compiled checker runs the stages of a unit's check as a list, each once the stages that it needs are over (`StaticChecker.STAGES`), so an error of one stage keeps no other from running, but for a cycle in the hierarchy. An error of the overloading, export or variance check that rests on a declaration that an earlier error refused is not shown (`FollowUps`). An api's errors do not end the component's check. The code generator reports each declaration that it refuses.* Limits: the parse, the name binding and the grammars still end the command; one refusal for each body.
- F-408: its words on held ties. An ambiguous call among a unit's own declarations is reported at once, and left out where the overloading check refuses the set that it ties.
- F-53: the count shows each unit's errors after the follow-ups are left out, no longer those before the first failing stage; and there are no stale shadows. At 0 its numbers stand.
- F-111: `WorldFlip` and `DistanceMulti` are one program, `tools/check-stages/CheckStages.java`, which takes the settings of the command `typecheck` from `Shell.useSettingsOf`.
- F-295: no patched copies. `CheckStages` prints the `@@SC` lines from what `StaticChecker.Listener` is told; `table.py` still turns `#total` into `none:` where an api has errors that the component's check hides, and gives a crash row of kind `api`.

**New, for FACTS:** none beyond the draft of F-42.

**Sentences of the specification made false:** none.

**Defects found and not repaired:** none new. The check prints lines such as `This domain: ()` to the output where an object lacks a body (`AbstractMethodChecker.scala:112`), before and after the branch. An operand's error in an `if`'s condition gives a second error, `Filter expressions in generator clauses must have type Boolean`, on both.

**Rules for the skills:**

- `fortress-repo`, `references/compiler.md`, "The checker's time": the paragraph "The checker checks every api first, and the component only if no api has an error …", its list of stages and "So the count misses the errors of the later stages" are false now. In their place: the check goes on over errors; the stages and their needs are in `StaticChecker.STAGES`; the count and the distance differ in the components that they check and in that the distance counts the follow-ups too.
- The same part, for whoever changes the code generator: throw a refusal where it is met, and leave the visitor as it is. A new list that all copies of `CodeGen` share, and that makes code at the end of the component, must lose a refused declaration's entries in `EachDeclaration.accepts`.
- For whoever adds a stage to the check: a row in `STAGES`, and its name in `COMPARING` if it compares declarations.

**Commands.** `java -Dfortress.library=one -cp <classpath>:<classes> CheckStages <file>…` gives every stage's errors of any file, the hidden ones too. Its header explains the lines.

## 8. Decisions

1. **A single error is shown as before, several by the code generator as one exception.** Printing them as `File X has N errors.` is the other way. It changes every test with `compile_exception_*`, which the brief keeps.
2. **A follow-up is told by what an error rests on, not by its text or its order.** The other ways are to show everything, or to stop at the first failing stage of a declaration. The first repeats: in `FollowUpErrorsNotShown` it shows errors that go with the repair of others. The second hides a type error of a body from an overloading error of its header, which have nothing to do with each other.
3. **The type check's errors are not hidden, but for the ambiguous call of section 3,** also where a well-formedness error is in a header that they read. `FollowUps` cannot say which of them rest on it, and an error too many costs less than one that is missing.
4. **What the check dies on is hidden beside an error.** It can come of the error, as an unchecked name in a type does. The tools see it always, by the listener.
5. **The count's `#total` stays what the programmer is shown,** and the distance's stays all errors of all stages. So the tools still answer two questions. No decision on record asks for one or the other.
6. **The components of a link are each compiled, also after one is refused.** The brief asks for "every one" of the code generator's; a link is one compile.

**Questions for the curator:** none.

**For the record of the work.** One command was refused by the session's safety check, for a clean-up line with `rm -rf` in its text; the tools' own clean-up lines stand as they were, without the names of the deleted folders.
