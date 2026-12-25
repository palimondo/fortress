<!-- Rung E of climb batch 46: the checked tree holds the declaration that a method call, a field read or an assignment to a field chose, and one function, Entry.of, says in which JVM method a declaration's code stands. Eight rows close, function values of several declarations run, and no class file of either library changes. -->

# Rung E, `rung-chosen-declaration-kept`: a call keeps its declaration, and one function says where its code stands

The change is the finished patch of the probe `perf-probes/entry/REPORT.md` (below: the probe's report), as the commit `66e152e8aa` has it. This report says what was put on, what ran on this tree, and what I decided. For the design, read the probe's report, sections 2 to 5. Paths without a folder are under `ProjectFortress/src/com/sun/fortress/`. Lines are those of this rung's tree.

## 1. What was wrong, and what changed

The checker finds which declaration a method call, a field read or an assignment to a field runs, and kept only its type. The code generator then searched again, in about a dozen ways and often by the text of a name. Where two of these places differed, a valid program died, and in one case a less specific declaration ran without an error.

- **The tree.** `MethodInvocation` and `FieldRef` hold `Option<Overloading> overloading` in place of a type and a schema (`ProjectFortress/astgen/Fortress.ast`): the declaration's unambiguous name, with its api where an api declares it (`compiler/index/Method.java`, `nameAtCalls`), its arrow type at the call, and its schema. The checker writes it in one method, `Functionals.chosenMethod`. The desugarer hands it on where it makes a field read or an assignment into a call. A function call has held its declarations so since the team.
- **The entry.** `Entry.of(declaration, place, instance)` (`compiler/codegen/Entry.java`) answers the class, the name, the signature, the kind of JVM call, and the form of each parameter and of the result. Each writer of a method, each arm of a dispatch method and each function value asks it.
- **Function values.** A name of several generic declarations with written static arguments runs as a value, and so does a name whose declarations take different numbers of arguments. The second is one object that joins a closure for each number (`compiler/runtimeValues/OverloadedFunction.java`). A value dispatches as a call of the name does, also over another component's declarations.
- **Tuples at a dispatch.** An arm with static parameters whose parameter is a tuple tests each element that names no static parameter on the element itself (`OverloadSet.TypeStructure.emitPlainElementsInstanceOf`). It read the types at which the tuple was made.

Of the compiler's own files, `CodeGen`, `OverloadSet`, `NamingCzar` and `FnNameInfo` lose 1,836 lines and gain 757. `Entry.java` has 410.

**The way of the team that it follows.** An `Overloading` in the node is how the team kept the choice of a function call. A template's name is built as they built it, from the static parameters and the declaration's own arrow type, and their comment on it stands at `Entry.Template` now.

## 2. The specification

`Specification/basic/functions.tex:212-221`, "Function Applications", governs the function values and the choice at a call:

> An overloaded function has multiple arrow types in its function type, and it associates a declaration with each constituent arrow type. When an overloaded function of type T is called with an argument of type A, the call is "dispatched" to the declaration associated with the most specific type of T applicable to A

`Specification/advanced/overloading.tex:536-541`, "Declarations with Static Parameters", governs the silent case:

> A declaration with static parameters is read as one declaration whose parameter type ranges over every instance of it whose static arguments satisfy their bounds. A declaration d1 is more specific than a declaration d2 when d2 is applicable to every call to which d1 is applicable, and not the other way round

So `one[\T extends Any\](x: (T, ZZ32))` is more specific than `one(x: Any)`, and runs for `p: (ZZ32, Object) = (1, 3)`.

**Sentences made false: none.** I searched the chapters and Appendix I for what they say of the compiled path or the code generator about a function as a value, a reference, a type assumption, an inherited method and a dispatch. `advanced/overloading.tex:639-646` says that the code generator hands a call's written static arguments by position to whichever declaration it dispatches to. That still holds.

## 3. The patch as applied

| Commit | What |
|---|---|
| `cdf6774f2f` | `1-tests.patch`, 44 files |
| `d977a71226` | `2-code.patch`, 49 files, 22 of them generated nodes |
| `00c8bd76b0` | four expected failures of mine (section 5) |

Both patches went on whole. After them, and again after the build, `git diff 66e152e8aa370f5d3a9ae4f2db2f44f10cc04b84 -- ProjectFortress Library default_repository/configuration` printed nothing. No line of the patch is changed by me. The skeptic changed one line of `CodeGen.overloadedValue` and one test (`SKEPTIC.md`).

## 4. The tests

**The failing run**, on the base build `ad3f58c981`:

    explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base46 <caches> junit <the 13 .test files of compiler_tests that 1-tests.patch adds>

`Tests run: 29,  Failures: 18`. Each of the 13 fails, and in the way that I had written down before the run. So climb batch 45 has closed none of these cases.

| Test | On the old code |
|---|---|
| `GenericFunctionalMethodSelfSecond` | `NoSuchMethodError: 'java.lang.Object GenericFunctionalMethodSelfSecond$Shape.\=tag…(long, java.lang.String)'` |
| `OverloadedGenericMethodTuple` | `ClassCastException: class OverloadedGenericMethodTuple…=Obj…two… cannot be cast to class =Arrow…Tuple…` |
| `OverloadedGenericFnValue`, `WrittenReferenceOverloadedGeneric`, `GenericBoundsMeet`, `GenericOverloadedValueAtWritten` | `Unable to read serialized data for …Intersection…Arrow…` |
| `OverloadedImportedMethod` | `NoClassDefFoundError: OverloadedImportedMethod$Base$DefaultTraitMethods` |
| `OverloadedFnValueArities` | the link is refused: "Can't compile an overloaded function as a value that no arrow type receives yet …" |
| `FunctionalMethodValueGenericTraitCompiled` | `NoSuchMethodError: '…FZZ32 FunctionalMethodValueGenericTraitCompiled.fm(…$\=Tr…, …FZZ32)'` |
| `GenericTupleElementDispatch` | "FAIL:  Any =/= ZZ32; a function beside one of Any" |
| `CrossComponentDispatchValue` | "FAIL:  left =/= both; the value at S -> LeftResult, called at V" |
| `ImportedGenericAtOwnType` | the compile: "Can't find the body that ImportedGenericAtOwnTypeApi.Base[\Own\] gives m at …" |
| `AsIfGenericTraitParamCompiled` | the compile: "Can't find the body that Tagged[\String\] gives stamp at …" |

`one_library_tests/XXXOneLibraryVarargsGenericOverloaded` was red there too: "Did not satisfy compile_exception_contains", with `OptionUnwrapException` in place of the refusal that the test now asks for.

`ChosenDeclarationJUTest` and `EntryJUTest` cannot run on the old code: they ask `nameAtCalls` and `Entry`, which it lacks.

**The passing run**, on `d977a71226` after one `ant compileAll` and `library-build.sh`:

| Command | Verdict |
|---|---|
| `ONE_JVM=1 …/climb-batch-N/merged-tests/junit.sh E ProjectFortress/compiler_tests` with the 13 files and `WhereVariableBoundReceiverCompiled.test` | `OK (31 tests)` |
| `FORTRESS_LIBRARY=one ONE_JVM=1 …/junit.sh E1 ProjectFortress/one_library_tests XXXOneLibraryVarargsGenericOverloaded.test` | `OK (1 test)` |
| `ant testOnly -DtestPattern=EntryJUTest` | `Tests run: 9, Failures: 0, Errors: 0` |
| `ant testOnly -DtestPattern=ChosenDeclarationJUTest` | `Tests run: 1, Failures: 0, Errors: 0` |
| `ant testOnly -DtestPattern=MethodSizeJUTest` | `Tests run: 2, Failures: 0, Errors: 0` |

`WhereVariableBoundReceiverCompiled` is the test at which the gate of climb batch 44b turned red.

## 5. My checks

- **Class files of the libraries.** `byte-oracle/jarcmp.py` on the caches of the base build and of this tree: each of the prelude's 5 jars and of the one library's 14 is `same`, "0 differ, 0 in one only". It reads files that stood already, and took a second.
- **The class check** (`link-check.sh`) of both libraries, the one library's with `tests/GenericMethodBoundSameNameWalk.fss` linked into it: "new: none". No finding of R-1696 is left, where `known.tsv` still has its line (decision 3).
- **A method that two imported traits hand down.** A program with methods, generic methods and methods of a generic trait, from two apis, in both orders of the `extends` clause, through a trait between, and beside the object's own: the same 13 lines on this tree, on the base and under walk. All its argument types exclude each other: where they overlap without a declaration at the meet, both paths refuse the object, as the Meet Rule asks.
- **A method that a chain of two imported traits hands down**, called at `Object`: this tree runs all 20 lines, where the base dies at line 7 with `NoClassDefFoundError: Chain$Tc$DefaultTraitMethods`. Five of the 20 differ from walk: an object that declares nothing itself runs the upper trait's generic method where the lower trait has a more specific one, with no error. The base prints the two of these that it reaches in the same way. That is R-1464, and rung M closes it.
- **A receiver whose type is a type parameter with a `where` clause**, its bound's trait in another component: a getter, a field, a method with an own body below, a call inside a function expression, a receiver read from another object's field: the same 8 lines on the base.
- **The four new expected failures.** The code generator refuses two forms of function value and one of a type assumption, and one row had no test and another lost its test to the promotion. `compiler_tests/XXXAsIfTupleStaticArgumentCompiled` and `XXXOverloadedFnValueNoPrincipal`, `one_library_tests/XXXOneLibraryOverloadedFnValueGeneric` and `XXXOneLibraryOverloadedFnValueVarargs`: `OK (2 tests)` in each folder, and walk prints PASS for each program. With `pick(x: Any)` added for one run, the harness reported `XXXOverloadedFnValueNoPrincipal` red, "Saw wrong failure". The code that refuses is in the last commit of the stack, `3442966af2`, line for line, so I expect them to fail there too; no run shows it.

**The search for gated programs with these constructs** I did not make again. The gate before the launch ran every gated program on the tree of all pieces, and every expected failure of all folders ran on its last tree (`compile-ladder/plan-46/before-the-launch.md`). The checker's count and the distance are 0 and 0 there. Nobody times in this batch.

## 6. Decisions

The probe's own seven are in its report, section 8.3. Mine:

1. **Four expected failures added**, which the patch does not have. Not taken: rows whose reproducer is `none` or a file of the probe. What decided it: a defect that stays gets a gated test (`tests-writing.md`, "How a defect is recorded"). So `git diff 3442966af2 -- ProjectFortress Library` at the gather shows these eight files beside the skeptics' repairs. The skeptic added two more, `XXXOverloadedFnValueTupleBesideElements` and `tests/XXXManyLocalVariables`.
2. **The third draft row of the probe is dropped.** Its program, a call of an `if` whose value is an overloaded function, prints `ZZ32` on this tree, on the base and under walk. Climb batch 45 repaired it with R-1422 and R-1719.
3. **`known.tsv` keeps the line of R-1696**, though this rung repairs the row and `rung.md` asks that the line goes with the repair. Not taken: to delete it here. What decided it: the batch's plan gives the four lines to M (`CLIMB-BATCH-46.md`, "What `wip/process-46` changes", 1), whose patch deletes this line with its neighbours, so a second deletion would only make a conflict. **If M does not land, this line has to go:** its row is closed, and nothing meets it any longer.
4. **The union that a function expression captures (draft row 1) has no gated test here.** Not taken: an expected failure. What decided it: rung R's patch repairs it and brings the test, `compiler_tests/UnionTypeValue`, so mine would turn red at the merge.

## 7. Points to report

**A class file of a library that changes: none** (section 5).

**A program that runs another declaration than before, beside those of the rows:**

- A name of declarations in two components, passed at a parameter of an arrow type: the value runs the other component's more specific declaration, as a call does. Before, the chosen declaration alone ran, without an error. `compiler_tests/CrossComponentDispatchValue`; on the base "FAIL:  left =/= both".
- The silent case that the batch's record names, a generic declaration at a tuple beside one of `Any`: `compiler_tests/GenericTupleElementDispatch`.
- A program that ran and is refused now: `f = pair` for `pair(p: (ZZ32, ZZ32))` beside `pair(x: Any, y: Any)`. On the base `f(1, 2)` ran the second without an error, where walk runs the first (R-1310). `compiler_tests/XXXOverloadedFnValueTupleBesideElements`.
- Programs that were refused and die at run time now, by a defect that has its row: a name of one and of two parameters passed to `idy[\T\](x: T)` or put in a tuple (R-559), and `h = pr`, `h((1, 2))` for `pr(p: (ZZ32, ZZ32))` beside `pr(x: Any)` (R-1708).

**The team's methods that go, and where the idea of each lives on:**

| Gone | What it was for | Where that lives |
|---|---|---|
| `NamingCzar.jvmSignatureFor`, seven of ten forms | the JVM signature of a declaration, from its parameters, with or without self | `Entry.parameters` and `Entry.result`; the descriptors of a parameter type, `NamingCzar.jvmParameters` |
| `CodeGen.genericMethodClosureName`, five forms, which nothing called | a name for a generic method's closure, from the dotted name and the schema | the closure's class: `Entry.of` at `BODY`. The same rule for the finder's name, with the same comment of theirs, stands in `NamingCzar.genericMethodName` |
| `CodeGen.nonCollidingClosureName`, two forms, and `nonCollidingSingleName` | a declaration's own name beside a dispatch method that takes the plain one | `Entry.own`, through `NamingCzar.ownName` |
| `CodeGen.resolveMethodAndSignature` | the method that a call names: a declaration's, or an overloaded function's by its intersection type | a call: `callStaticSingleOrOverloaded`; a value: `CodeGen.overloadedValue` |
| `CodeGen.genericDecoration`, and one of two forms of `functionalMethodWrapper` | a template's static parameters in its name; the function that passes a call on to a functional method | `Entry.templateData` and `Entry.owner`; the form that stays |
| `OverloadSet.compute_overload_name`, `addExtraKeys` | the name under which a set's dispatch stands in its scope, so that a declaration's own method keeps away | `OverloadSet.takeItsName`, by `Entry.nameAtInstance` |
| `OverloadSet.getSignature`, `getRange`, `getParamType` twice, `overloadedDomainSig`, `matchingCount`, `actuallyOverloaded`, over an intersection of arrow types | the signature of an overloaded function whose declarations are known by their types alone: each parameter at the join of theirs | the set's members are known now, and the value is the dispatch among them (`CodeGen.memberValue`, `OverloadSet.entryAmong`). The join itself stays in the set's own `overloadedDomain` and `getRange` |
| `OverloadSet.instanceArrowSchema`, `functionName`, `jvmSignatureFor`, `chooseName`, each with its form for a type, and `closureClassNameForGenericOverloadArm` | how an arm names its target | `OverloadSet.entry` and `ForTraitOrObject.entry` |
| `OverloadSet.ForTraitOrObject.invokeParticularMethod` | the arm's call in a type's set | the one in `OverloadSet`, since the entry has the kind of call |
| `OverloadSet.oMangle` | a mangling of an overloaded name, which answered its argument | `NamingCzar.ownName` |

`CodeGen.paramCount` is written, and what read it here is gone. Rung M deletes it.

## 8. Defects

| Defect | Where it is recorded |
|---|---|
| A captured variable of a union type dies when the closure is made | `NEW-E-1`; rung R closes it |
| A call under a type assumption at a static argument that is a tuple type is refused | `NEW-E-2`, `XXXAsIfTupleStaticArgumentCompiled` |
| An overloaded name as a value, with a generic or a varargs declaration, or with none that is less specific than each other one, is refused | R-1420, R-1574, with the three other new expected failures |
| An overloaded name of which one declaration takes a tuple and another its elements, as a value, is refused | R-1310, `XXXOverloadedFnValueTupleBesideElements` |
| A value or a call that writes its static arguments runs a declaration that they leave out | R-1257 |
| A block of more than about 175 local variables crashes both paths | `NEW-E-3`, `tests/XXXManyLocalVariables` |
| Of two generic methods of a chain of traits the less specific runs, with no error, in an object that declares neither | R-1464; rung M closes it |

## 9. For FACTS

`record.md` has two new entries, F-473 written anew, and the corrections of sixteen entries that name what this rung takes away or repairs.

## 10. For a skill

- `compiler.md`, "What the compiled path cannot compile yet", is false now in two places: a call at an assumption of a generic trait whose method's parameter has the trait's type parameter runs, but where the static argument is a tuple type (`NEW-E-2`, not R-1088); and a generic varargs function beside another declaration of its name is refused with a message, and no longer stops with `OptionUnwrapException` (R-1228).
- A capital name of two letters or more is an operator, as `AB`: `object AB` parses, and `AB.m(3)` is a syntax error at the parenthesis. I lost two runs to it, and `tests-writing.md` does not say it.
- `byte-oracle/jarcmp.py` on two trees' caches folders compares both libraries in a second, where both are built. That is a cheap first look after a change that should leave them alone.
