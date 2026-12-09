<!-- Climb batch 39, run 1, rung P (rung-compiled-pair-dispatch): the skeptic's check of the worker's head cf768bd1df (code 44676da5ae), its corrections 1c35da5da7 and 315e6bb7d2, and its verdict. -->

# Rung P: the skeptic's check

One launch of this role worked the rung; no earlier SKEPTIC.md or skeptic commit was on the branch. Head judged: `cf768bd1df`. Head after: the commit of this file. Verdict: **approved**, with two corrections, neither contested.

## What I checked

1. **Stages.** `git diff --name-only d503b733f2...cf768bd1df` lists one path outside `explorations/` and the test folders, `ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java`, the code generator, which neither the count stage nor the distance stage runs. REPORT.md says no stage ran, as the record's section asks ("The stages. None"). No checker, Scala or generated code changes, so I ran no count stage.
2. **Test first**, read in the worker's transcript (`rung:P`), by time and call id:
   - `OverloadedMethodTupleParameterCompiled`: `git mv` of the `XXX` files at 01:49:22 (`hCG5ZA`); 'Expected failure: …' echoed in the command that started the harness at 01:49:49 (`oFHHQH`), on the seeded base code; red, 'Caused by: java.lang.VerifyError: Bad local variable type', '…Pairs.get(Lfortress/AnyType$Any;)…FZZ32; @19: aload_2', 'Tests run: 3,  Failures: 1' (`dMiBZ5`); the first edit of `OverloadSet.java` at 01:54:15 (`3FHTEk`), its build at 01:54:32. The test's later forms were run red on the old code (02:02, `MmQ7hc`; 02:50:52, `RtVwJy`, '@35: aload_2'), and its `TwoPairs` case red at 02:44:49 (`i7w7ZB`, 'FAIL:  0 =/= 56') before the elements arm's edit at 02:45:11 (`F7uGNo`).
   - `OneLibraryRunMatrixSizes`, `OneLibraryRunRankThreeArray`: red at 01:50:07 (`CnqYup`), before the first edit, '…Array2?…$DefaultTraitMethods.\=_\{_\}(…) @37: aload_2', 'Tests run: 4,  Failures: 2'.
   - `OneLibraryRunCovariantAppend`: red on the old code at 02:05:15 (`fbDeLh`), 'ClassCastException: class CovariantCollection$\=Append?… cannot be cast to class CovariantCollection$CovariantCollection?T?', 'Tests run: 2,  Failures: 1', ended 02:05:29, before R-1278's edit at 02:06:26 (`beiKbx`).
   - The promoted siblings: red on the old code at 02:16 (`cpd6Ur`), each line echoed first.
   - Passing: the worker's last run after its last change of code (build ended 02:50, the run at 02:50:52, `RtVwJy`/`UYUWbD`): 'OK (11 tests)', 'OK (2 tests)' (`toops`), 'OK (8 tests)'. Then `ant testQuick` (library 86, othercompiler 263, compiler 1997, 'BUILD SUCCESSFUL') and `ant testOneLibrary` (93, 'BUILD SUCCESSFUL') on `44676da5ae`, read in the worker's logs.
   No test is shown failing another way than its line stated.
3. **The diff**, line by line, against the section, fork P1 (`explorations/coordinator/CLIMB-BATCH-39.md`, "Forks the batch takes", item 5) and F-378:
   - R-1054: where the dispatch method's descriptor takes one value (`dispatchArgCount`, `OverloadSet.java:1457-1458`), an arm whose member's one parameter is a tuple of two or more elements tests the value as the whole tuple (`:1476-1486`) and, at the call, casts it to the tuple and pushes its elements by the typed getters (`pushTupleElements`, `:1931-1947`, called at `:1904-1907`), then calls the member at its elements' descriptor. Where the dispatch method takes the elements (a tuple principal, `toops`), the arm keeps its elementwise tests and now reads them at the dispatch method's argument locals (`element_arms`, `:1550`). The partition (`CodeGen.java:1797`) is unchanged. This is P1's rule, neither narrower nor broader. The stack effect of `pushTupleElements` is right for every arity (DUP/getter/SWAP leaves e1…en in order); the triple and nested cases below run.
   - R-1278: `armResultIsCastToRange` (`:2102-2111`) now also answers yes where the range is no type variable and the arm's declared return type names the arm's own static parameters (`namesStaticParameter`, `:2113-2128`, over `f.getF().staticParameters()`); `castArmResultToRange` then casts to the dispatcher's range, and the infer branch skips the cast to the arm's own type (`:1887-1892`). This is P1's second sentence. Where the principal is generic the dispatcher is a template over its parameters (`templateStaticParams`, `:1402-1404`), so the range's class is one the template instantiates. `namesStaticParameter` reads type and size references only; a `bool` or `opr` parameter in the return type is not read (read in the code, no run shows it; F-136 has such dispatchers unbuilt).
   - No smaller form: `element_arms` and `tuple_arms` are arrays beside `type_structures`, as the method keeps its per-arm state; `generateLeafCall`, the other caller of `castArmResultToRange`, has no caller (`grep -rn generateLeafCall ProjectFortress/src` prints its declaration only). No trim.
4. **Precedent**: the unpacking follows `CodeGen.tupleElementsBridge` (`CodeGen.java:1026-1050`); the descriptor count follows `CodeGen.forwardToPrincipal` (`:9093-9095`); the cast widens `castArmResultToRange`'s condition at its one live site. A dispatch method is written only by `OverloadSet.generateCall` (its one caller, `OverloadSet.java:2331`), so the repair reaches top-level functions, objects and trait default methods alike, as the programs below show.
5. **The tests** exercise the defects: each was red on the base as its line said. The specification citations name files and sections. Every asserted value agrees with walk and with `basic/overloading.tex`, "Applicability to Dotted Method Calls" and "Overloading Resolution"; every overload set in them links on the rung's build, so the checker accepts it, and walk loads it (P-45). Two departures, corrected (finding 1).
6. **Programs of my own**, below.
7. **Homes**: each defect of REPORT.md has its home; two that my programs measured had none on the rung's tree (findings 2 and 3).
8. **Ledger**: `ledger.py find --open --all --cites ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java` prints the rows REPORT.md lists; `find --open` on `Array2`, `Array3`, `FullRange2D`, 'Bad local variable', `CVSingleton` and 'comprehension CastError' prints no open row that already holds a case or cause that R-1054's rewrite or NEW-P-1 and NEW-P-2 add (R-825, walk's comprehension, is named as NEW-P-2's sibling). No row is filed CONTESTED. Every row line of record.md passes `ledger.py check --rows` but for the `NEW-P-n` numbers.
9. **The report**: its five provenance lines open at what they claim (`ladder.md:128-129`, the first wall of 32; `overloading.tex:222`, "Applicability to Dotted Method Calls", and `:291`, "Overloading Resolution", whose callout is `:340-349`; `CodeGen.java:1028`, `tupleElementsBridge`; `OverloadSet.java:2096-2100`, `castArmResultToRange`; `:1904-1907`, the cast before the unpacking; `:1436`, `generateCall`). Its line citations of the code hold at `44676da5ae`. The ladder's table equals the worker's verdict file: 5 programs pass; of the first exceptions, 19 name `offset` (R-1234), 5 the subscript at `(FZZ32, FZZ32)` (R-1171), 2 `map` (R-1170), and `V21Unheads` 'NoClassDefFoundError: n#1$RTTIc' (R-1173). The sentences of FACTS and of the specification that record.md quotes are quoted exactly (`FACTS.md:37`, `:161`, `:181`, `:185`, `:232`, `:285`, `:317`, `:352`; `overloading.tex:347-349`; `changes.tex:3454-3455`).
10. **Competing declarations**: no other file in `ProjectFortress/` declares a component of any test name the rung or I add; `pushTupleElements`, `namesStaticParameter`, `dispatchArgCount`, `tuple_arms` and `element_arms` occur only in `OverloadSet.java`.
11. **Failure mode**: see below.

## My programs, old code against new

Each program was compiled and run on the new code (`bin/fortress compile P.fss`, `bin/fortress run P`, with a private copy of the worktree's caches) and on the old code (`/home/user/fortress-base39/explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base39 <private caches> compile P.fss`, then `run P`), against the prelude, and run under walk by each, at `FORTRESS_THREADS=1`. The diff touches no mutable state, field or `atomic` block, so no four-thread run.

| program (shape) | walk, old and new | compiled, old | compiled, new |
|---|---|---|---|
| object `get(t: (ZZ32, ZZ32))` beside `get(s: String)`, no principal, R-1054's own case | 12, 99 | 'VerifyError … Pairs.get(…) @21: aload_2' | 12, 99 |
| top-level `get` at a pair, a string and `Any`, called at `Any` | 34, 99, 0, 12 | 'VerifyError … SkTopFun.get(…) @22: aload_1' | 34, 99, 0, 12 |
| object, a triple beside a string and `Any` | 123, 0 | VerifyError at load | 123, 0 |
| object, `(ZZ32, ZZ32)` and `(String, ZZ32)` beside `Any` | 12, 1007, 0 | VerifyError at load | 12, 1007, 0 |
| object, a nested `((ZZ32, ZZ32), ZZ32)` beside `Any` | 123 | VerifyError at load | 123 |
| trait default methods, one-value form and elements form, below an object | 34, 56, 0 | VerifyError at load | 34, 56, 0 |
| top-level generic `g[\T extends Object\](p: (T, T))` beside `g(x: Any)` | 'any', 'generic-pair' | 'VerifyError: Bad local variable type' at load | 'any', then 'ClassCastException … cannot be cast to class \=AbstractArrow?java\|lang\|Object,java\|lang\|Object?' (finding 2) |
| top-level `f(t: (Any, Any))` beside `f[\T extends Object\](t: (T, T))` | 'generic-pair' twice | the same ClassCastException | the same ClassCastException (finding 2) |
| object's generic method at a pair beside `g(x: Any)` | 'generic-pair', 'any' | 'generic-pair', 'any' | 'generic-pair', 'any' |
| generic trait's generic dotted method `pick[\U\](x: Tag[\U\]): Mk[\U\]` beside `pick(x: Any)` | 'MkA[String]', 'plain' | 'ClassCastException: … MkA?…String? cannot be cast to class SkGenTraitMethod$Mk?U?' | 'MkA[String]', 'plain' |
| generic arm returning a tuple `(Tag[\U\], ZZ32)` beside `tp(x: Any): Any` | the pair, 'plain' | 'NoClassDefFoundError: U$RTTIc' | the pair, 'plain' |
| an inherited `distribute[\K\]` beside an object's `distribute(r: Mx[\T\])` (R-495's notes) | 'some', 'none' | 'some', then 'IndexOutOfBoundsException: Index 1 out of bounds for length 1' | the same (finding 3) |
| `compiler_tests/XXXGenericInstanceUnfixed` (R-538) | 'FAIL: … Box[ZZ32] =/= … Box[Number]' | 'ClassCastException: … \=Box?…FZZ32? cannot be cast to class XXXGenericInstanceUnfixed$Box?T?' | 'FAIL:  Box[ZZ32] =/= Box[Number]' (failure mode) |
| `compiler_tests/XXXGenericInstanceReturnOnly` (R-699), reserved point | 'REACHED', then walk's 'Unification error' | 'VerifyError: Bad return type' before `run()` | 'REACHED', then 'NoClassDefFoundError: P$RTTIc' |
| `compiler_tests/GenericBesidePlainStatic` (R-496), reserved point | PASS | 'ClassCastException: … \=Marker?…%Red? cannot be cast to class GenericBesidePlainStatic$Marker?X?' | PASS |

A mixed pair `(5, "x")` at `(Any, Any)` runs `f(t: (Any, Any))` compiled and the generic under walk, on the old code and the new alike: the compiled dispatcher joins two run-time types only where one is below the other, R-509's mechanism; its home is R-509.

## Findings and corrections

1. **R-1054's closing test did not hold the row's own case, and held three comment lines.** At the worker's head, `compiler_tests/OverloadedMethodTupleParameterCompiled.fss` gave `Pairs` a third member, `get(x: Any)`, for the calls at `Any`, so no gated test held the case that R-1054's row and its record.md rewrite name, `get(t: (ZZ32, ZZ32))` beside `get(s: String)` alone, a dispatch method with no principal member (the first row of the table above: VerifyError on the old code, 12 and 99 on the new); and the file held two comment lines inside `run()`, where the brief allows one. Correction `1c35da5da7`: `Pairs` is the `XXX` test's two-member object again, with 12 and 99; the calls at `Any` are on a new object `PairsAtAny`; the two inner comments go, their words being the assertions' messages. Settled by the section ("promote … to `OverloadedMethodTupleParameterCompiled`, a link and a run that asserts walk's values, 12 and 99", `explorations/coordinator/CLIMB-BATCH-39.md:857`), R-1054's claim (`explorations/fortress-gap-ledger.md:669`) and the brief ("A test file that you write holds one comment line", `CLIMB-BATCH-39.md:1407`).

       echo "Expected failure: on the old code (base d503b733f2), … OverloadedMethodTupleParameterCompiled.test is red, its run dying with java.lang.VerifyError 'Bad local variable type' in the dispatch method Pairs.get(Any), now the two-member Pairs, before PASS; …"
       old-fortress.sh /home/user/fortress-base39 <caches> junit …/OverloadedMethodTupleParameterCompiledLink.test …/OverloadedMethodTupleParameterCompiled.test …

       Caused by: java.lang.VerifyError: Bad local variable type
           OverloadedMethodTupleParameterCompiled$Pairs.get(Lfortress/AnyType$Any;)Lcom/sun/fortress/compiler/runtimeValues/FZZ32; @19: aload_2
       Tests run: 7,  Failures: 2,  Errors: 0

       ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh skhead ProjectFortress/compiler_tests OverloadedMethodTupleParameterCompiledLink.test OverloadedMethodTupleParameterCompiled.test …   (head cf768bd1df, code 44676da5ae)

       . run ProjectFortress/compiler_tests/OverloadedMethodTupleParameterCompiled (592ms) PASS
       OK (7 tests)

   Walk prints PASS on the corrected program. REPORT.md's line on the test's changed lines says so.

2. **A generic member's tuple arm dies at its call (NEW-P-3).** A dispatch method's generic arm instantiates its declaration and casts the closure to the object arrow of `f.getParameters().size()` parameters, one (`OverloadSet.java:1862-1864`), where the closure, below `AbstractArrow⟦Tuple⟦T,T⟧,String⟧`, takes the pair's elements (javap of the closure's template: `apply(T, T)`, `the_function(T, T)`). Where the dispatch method takes the elements, it died so on the base too; where it takes one value, the base failed verification at load and the rung's repair now reaches this death. It is not R-1054's verification failure, which is repaired for these sets too (the number arm runs), and its fix, the infer branch's closure arity and an unpacking where the tuple's elements are type variables, is beyond the section's rows (fork X3), so it is recorded, not repaired. Home 2: `compiler_tests/XXXDispatchGenericTupleArm` with `DispatchGenericTupleArmLink.test`, and the row NEW-P-3 in record.md (correction `315e6bb7d2`); For FACTS' limits and finding 1's conditions in record.md name it. Settled by `basic/overloading.tex`, "Overloading Resolution" (the generic declaration is the more specific that applies) and walk's answer.

       old code: XXXDispatchGenericTupleArm red, '… XXXDispatchGenericTupleArm.g(Lfortress/AnyType$Any;)Lfortress/CompilerBuiltin$String; @7: aload_1', 'Failed to satisfy run_out_contains' (no REACHED)
       head:     '. run ProjectFortress/compiler_tests/XXXDispatchGenericTupleArm (556ms) REACHED', 'Caused by: java.lang.ClassCastException: class XXXDispatchGenericTupleArm?$\=g?…FZZ32??$\=?Arrow?Tuple?T,T?,…String? cannot be cast to class \=AbstractArrow?java\|lang\|O…', 'Saw expected failure (Exit code != 0)', 'OK (7 tests)'
       head, the two failing asserts removed for one run, then restored: 'Did not see expected failure', 'Tests run: 2,  Failures: 1'

3. **R-495's close would leave a case of its notes without a row (NEW-P-4).** R-495's notes say "An inherited generic arm beside a plain method dies in `readAndExpandGenericThing`" (`explorations/perf-probes/generic-distribute/REPORT.md`, section 7). It still does, on the base and after the rung: 'IndexOutOfBoundsException: Index 1 out of bounds for length 1' at `Useful.map`, from `InstantiatingClassloader.readAndExpandGenericThing` (`InstantiatingClassloader.java:476`); walk gives 'none'. The rung closes R-495 by its renamed and reordered arms, which run. Home 2: `compiler_tests/XXXInheritedGenericBesidePlainMethod` with `InheritedGenericBesidePlainMethodLink.test`, and the row NEW-P-4 in record.md, whose Ledger section now says that R-495's close leaves this case to it (correction `315e6bb7d2`). Settled by `basic/overloading.tex`, "Applicability to Dotted Method Calls": only the inherited generic declaration applies.

       old code and head alike: '. run …/XXXInheritedGenericBesidePlainMethod (703ms) REACHED', 'Caused by: java.lang.IndexOutOfBoundsException: Index 1 out of bounds for length 1', 'Saw expected failure (Exit code != 0)'

Every test I added was run through the harness on the old code (`old-fortress.sh … junit`, 'Tests run: 7,  Failures: 2', the two red ones as stated) and on the head ('OK (7 tests)'), and under walk with the rung's build (PASS, after REACHED where printed). My corrections change no Java, so nothing was built, and no suite ran.

## The failure-mode question

R-1278's cast turns one loud failure into a quiet value. R-538's program (`compiler_tests/XXXGenericInstanceUnfixed`) died compiled with 'ClassCastException … cannot be cast to class …Box?T?'; on the rung's code the dispatched call answers `Box[\ZZ32\]`, the value's instance, where `basic/overloading.tex`, "Overloading Resolution", gives `Box[\Number\]`, the bound under the call's static return type. That is the answer walk already gives (its known departure, P-48), so the two paths now agree on it; only the expected failure's assertion, 'FAIL:  Box[ZZ32] =/= Box[Number]', still shows it, and R-538 stays open with record.md's rewrite. Elsewhere the rung turns loud failures into the right values (R-1054, R-1278, R-495, R-496), turns `TwoPairs`' quiet wrong 0 into 56, and moves R-699's death past load ('NoClassDefFoundError: P$RTTIc', still loud).

## Where I differ from the worker's account

- Decision 8 extended `Pairs` itself with `get(x: Any)`; the calls at `Any` are right, but on another object (finding 1).
- record.md closed R-495 whole; one case of its notes is a defect of its own (finding 3).
- REPORT.md's "Each row not small: none" stands for the section's two rows; NEW-P-3, a defect outside them, is filed, not repaired.

## Points to report

The worker's, as REPORT.md lists them, with these: the line of a test whose program changed, `OverloadedMethodTupleParameterCompiled` (`Pairs` kept with two members and its values 12 and 99, `PairsAtAny` added); the open rows that cite `OverloadSet.java` now include NEW-P-3, which stays (fork X3: beyond the section's rows); the files beyond those the section names include my six files of `ProjectFortress/compiler_tests/` (STAGE_BLIND). No step taken cannot be undone or acts against a decision on record.

## Verdict

**approved.** The change does what fork P1 says, its tests fail on the base and pass on its code, and the record, with the two corrections above, is true. No fix of mine is contested. The report's tables are those of the worker's head; no stage was run.
