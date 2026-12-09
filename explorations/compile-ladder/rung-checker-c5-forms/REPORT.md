<!-- Climb batch 39, rung K (rung-checker-c5-forms): five forms of the compiled checker that the C5 draft and the plan-39 owed-rows probe met, each repaired in the checker's Scala with its test first; two launches of the worker role worked the rung. -->

# Rung K: the checker's forms that C5 met

- problem: the C5 draft's and the owed-rows probe's refusals and misses, the ledger rows R-837 (`explorations/fortress-gap-ledger.md:1208`), R-1174 (`:1007`), R-1341 (`:434`), R-1339 (`:301`) and R-1332 (`:433`), at the base `d503b733f2`
- spec: `Specification/basic/objects.tex:258` ("Field Declarations"); `Specification/basic/inference.tex:45` ("The Static Arguments of a Call"); `Specification/basic/components/source-code.tex:288` ("Export Statements"); `Specification/basic/components/type-inference.tex:12` ("Type Inference for Components")
- precedent: the declaration check's typing of a variable without a type from its right-hand side (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Decls.scala:294-352` at the base); the Return Type Rule's instance of a generic declaration by `TypeSchemaAnalyzer.subEDsolution` (`ProjectFortress/src/com/sun/fortress/scala_src/overloading/OverloadingOracle.scala:83-90`); the subscript read's one tuple index (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:1888-1915` at the base); `NodeUtil.getParamType`'s varargs tuple (`ProjectFortress/src/com/sun/fortress/nodes_util/NodeUtil.java:342-358`)
- deviation: R-1174 is repaired in the method-invocation check (`impls/Functionals.scala:1902-1921`), not in `impls/Operators.scala:502-528`, which no compile reaches, since the desugaring before the checker writes the assignment as a method call (`ProjectFortress/src/com/sun/fortress/compiler/desugarer/AssignmentAndSubscriptDesugarer.scala:118-121`, run from `compiler/PreTypeCheckDesugarer.java:111-114`)
- deviation: `compiler/index/FieldGetterMethod.java` is not edited: the getter of a field without a type takes the type through the index's own `putThunk`, from `Thunker.scala:93-96`
- deviation: R-1341's test is `one_library_tests/VarargsReturnFromApi`, not under `compiler_tests/`, since the prelude declares no type for a varargs parameter's sequence (`ProjectFortress/compiler_tests/XXXVarargsBodyIterates.test:3`), so a body that reads the parameter, the row's generic form, checks only against the one library
- deviation: R-1339's test is over a program's own sized `Box`, not `Vector`, since `compiler_tests/` checks against the prelude, which declares no `Vector` (`ProjectFortress/compiler_tests/GenericReferenceBesideGenericCall.fss:5`)
- deviation: R-1332 takes a second test beside the section's, `compiler_tests/ExportCoverGenericSameReturn`, the generic cover at the same return type kept (`ProjectFortress/compiler_tests/ExportCoverGenericSameReturn.fss:5`)
- historical: `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/Thunker.scala:1`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Decls.scala:1`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:1`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ApiTypeExtractor.scala:1`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:1`

Two launches of the worker role worked this rung. The first made every commit, ran the stages, the checker's timing and the whole tracks, and was ended by a restart of the machine (`uptime` at the second's start: 'up 1 min', 2026-12-09T00:27Z) while the interpreter's suite on the compiled path ran; the second took over at its head `9abeabe369`, read its logs and commits, ran nothing again whose log was whole, found the build current (`ant compileAll`: 'Caches ... kept', 'BUILD SUCCESSFUL'), ran the compiled suite (section 9) and finished this report. The worktree was seeded from `/home/user/fortress-base39`, whose head `690f0eaa69` holds the same code as the base `d503b733f2` (`git diff --name-only 690f0eaa69 d503b733f2 -- ProjectFortress Library build.xml bin` prints nothing).

## 1. What changed and why

Five commits of code, each with its test, and one commit of a test alone:

| Row | Commit | Fix, by file and member |
|---|---|---|
| R-837 | `ea97aa4fd4` | `Thunker.scala`: `Thunker.typedFields` (new) types each field that leaves out its type from its initializer, by a try checker that sees the object's value parameters and the fields before it; the thunk walk's object case extends its checker with these names in place of the refusal 'Must provide type for initializer', and puts the type as the thunk of the field's implicit getter. `impls/Decls.scala`, the object case of `checkDecls`: the methods' checker is extended with `Thunker.typedFields`, and each later field's checker with the type that the field's own check gives it. |
| R-1174 | `acf75742e3` | `impls/Functionals.scala`: the method-invocation case's body moves, unchanged, into `checkMethodInvocation`; before it, `subscriptAssignmentAtOneIndex` (new) tries a subscripted assignment of two or more subscripts as written, and where it does not check, checks `a._[_]:=((v, (p, q)))`, whose argument fits a declaration that takes one index. |
| R-1341 | `2e1ff85998` | `ApiTypeExtractor.scala`: `forParams` types the plain parameters from the api's tuple elements and keeps a varargs parameter as written. |
| R-1339 | `f6a2731832` | `impls/Functionals.scala`: `retypedApplication` runs its candidates a second time, as `counted(true)`, where none counts at first, a generic candidate's parameter types instantiated also by the first types of the arguments checked again that are calls. |
| R-1332 | `aed4b72afa` | `ExportChecker.scala`: `returnBelow` reads, where either declaration has static parameters, the covering declaration's return type at the instance that the covered one's parameter types give it (`returnBelowAtInstance`, new). |
| R-1350 | `2cff389f21` | none: the expected failure `compiler_tests/XXXObjectExpressionFieldWithoutType`. |

**R-837.** An object's field may be written `BindIdOrBindIdTuple = Expr` (`Specification/basic/objects.tex:264`), "syntactically identical to a top-level variable declaration ... with the same meanings attached" (`:295-297`), so its type is its initializer's, as a variable's is. Three places bound the field from its untyped lvalue: the thunk walk threw 'Must provide type for initializer' (`Thunker.scala:91` at the base), and the declaration check extended the methods' and the later fields' checkers with it (`impls/Decls.scala:162-165` and `:178` at the base), which `STypeEnv.extractNodeBindings` refuses, 'Cannot handle (LValue ...' (`staticenv/STypeEnv.scala:212`). The getter of such a field had no type (`FieldGetterMethod.java:31-34`), so `p.sz` was refused, 'Pair has no getter called sz'. Typed fields are untouched: `typedFields` answers each declaration's names as written where every field has its type, so the extensions are the same as before; the try check runs only for a field without one. A field whose initializer does not check is left out of the extension, and its own check reports the error.

After the fix, `Library/PureList.fss` compiled under the one library no longer stops at `:499`'s `ls = leafSize(a) + leafSize(b)`: the checker reads the whole component and reports 64 errors at 63 lines, from `:101` ('No such method CovariantCollection.AnyCovColl.toImmutableArray.') and `:127` (a tuple binding of an `OR` type) to `:979`, among them 'FingerTree[\E\] has no getter called isEmpty' and 'Function body has type FTStructure[\E\], but declared return type is D23[\E\].'; none names a field without a type.

    cd ProjectFortress && FORTRESS_LIBRARY=one FORTRESS_CACHES=<scratch>/caches ../bin/fortress compile ../Library/PureList.fss
    /home/user/fortress-checker-c5-forms/Library/PureList.fss:101:49-68:
        No such method CovariantCollection.AnyCovColl.toImmutableArray.
    ...
    File PureList.fss has 64 errors.

PureList is not one of the fourteen components that the stages check, so neither stage moves with it.

**R-1174.** The desugaring before the checker writes `a[p,q] := v` as the call `a._[_]:=((v, p, q))` (`AssignmentAndSubscriptDesugarer.scala:118-121`), and the checker refuses it as a method invocation, 'Could not check method invocation Array[\ZZ32,(ZZ32, ZZ32)\]._[_]:=', where `opr[i:I]:=(v:E)` at `I = (ZZ32, ZZ32)` takes `(ZZ32, (ZZ32, ZZ32))`. The read `a[p,q]` is the call `a._[_]((p, q))`, whose argument tuple fits the one index, a tuple of `Index` types being an `Index` (P-156). So the assignment passes its subscripts as that one tuple where the call does not check as written. Trying the call as written first keeps every assignment that checks today as it was, `Array2`'s `opr[x:ZZ32,y:ZZ32]:=(v:T)` among them (`Library/FortressLibrary.fsi:1872`). The case of `impls/Operators.scala:502-528` that the record named is reached by no compile: `Shell.useCompilerLibraries` and `useInterpreterLibraries` both set the assignment desugaring (`Shell.java:380`, `:393`), which rewrites every subscripted assignment, compound and tuple ones included, before the checker. The try of the call as written goes through `checkMethodInvocation` on a try checker, not through `checkExpr`, so that it does not try the nesting again.

The compiled run of the test's program waits for R-1173, as the section says: compiled and run by hand on this code, it dies at the array's reflected size, not at the assignment:

    cd tmp/rung-checker-c5-forms/p1174 && FORTRESS_LIBRARY=one ../../../bin/fortress run UnsizedRankTwoSubscriptAssign
    java.lang.NoClassDefFoundError
    Caused by: java.lang.NoClassDefFoundError: n#87$RTTIc

**R-1341.** `ApiTypeExtractor.forParams` read the api's parameter type as `NodeUtil.getParamType` writes it: for a lone varargs parameter the varargs type itself, which `forParam` then wrote as the parameter's type beside its varargs type, so the declaration no longer equalled the api's ('does not define all declarations'); for several parameters a tuple whose elements are the plain parameters' types alone, which it zipped with every parameter, so it dropped a varargs parameter after a plain one ('Variable 'ys' not found.'). The fix types the plain parameters from the elements and keeps a varargs parameter, whose type the declaration writes, as written; the function then takes the api's return type (F-370).

**R-1339 (fork K1, default (a)).** The retry gave `app`'s `k` no instance in `app(half, same(v))`, since both arguments are checked again and the candidate was instantiated by the arguments not checked again and the call's expected type alone. Where no candidate counts so, the generic candidates are now tried once more, each parameter type instantiated also by the types, as first checked, of the arguments checked again that are calls; the generic references among them, whose first type names their own static parameters, do not instantiate it. So `k` is 3 from `same(v)`'s `Box[\3\]`, and `half` takes its static arguments from `Box[\3\] -> Box[\3\]`, as in `app(half, v)`. The second attempt runs only where the first keeps no candidate, so a call that the retry kept before is kept as before. C5's probe `explorations/run-c5/probes/C5GenericRef.fss` type checks under the one library on this code (`FORTRESS_LIBRARY=one bin/fortress typecheck C5GenericRef.fss`, no error, exit 0).

**R-1332.** The text asks each satisfying declaration's return type to be a subtype of the exported one's (`source-code.tex`, "Export Statements"), and the cover's reading at a generic declaration is the instance that the covered declaration's argument fixes (R-1333's notes; the batch record's check, section 1, "S"). `returnBelowAtInstance` takes that instance with `TypeSchemaAnalyzer.subEDsolution`, as the Return Type Rule takes it (`OverloadingOracle.satisfiesReturnTypeRule`), with the covered declaration's own static parameters in scope, and compares the covering return type there. So `f[\T\](x: T): Object` no longer covers `f(x: ZZ32): ZZ32`, and `f[\T\](x: T): T` still does. Where no instance is found, or it leaves a static parameter open in the covering return type, the cover keeps the Return Type Rule's clause alone, as before; no run shows such a pair. `ExportChecker.uncoveredAbove`, which the code generator reads, reads the same cover; `CodeGen.apiDeclarationAbove` still reads plain declarations only (R-1333, run 2's).

## 2. The failing runs and the passing runs

All five tests were written, and run on the base's code through the harness, before the first build of an edit (the worktree held the base's build until the first build of R-837's edit). The field test's program then changed, its earlier-field read moved to a test of its own (section 6), and that form was run failing on the old code.

R-837, R-1339, R-1332, on the base's build in the worktree, 2026-12-08T23:12:15Z:

    echo "Expected failure: ObjectFieldWithoutType red at its compile case, the checker's 'Must provide type for initializer'"
    echo "Expected failure: GenericReferenceBesideGenericCall red at its typecheck case, 'Could not check call to function app ... is not applicable to an argument of type (Box[\n\]->Box[\n\], Box[\3\])'"
    echo "Expected failure: XXXExportCoverGenericWiderReturn red, its component compiles: 'Saw wrong failure' or no failure"
    echo "Expected pass (a guard, no fix): ExportCoverGenericSameReturn compiles"
    ONE_JVM=... explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base ProjectFortress/compiler_tests ObjectFieldWithoutType.test GenericReferenceBesideGenericCall.test XXXExportCoverGenericWiderReturn.test ExportCoverGenericSameReturn.test

    . compile ProjectFortress/compiler_tests/ObjectFieldWithoutType ProjectFortress/compiler_tests/ObjectFieldWithoutType.fss:7:5-19:
        Must provide type for initializer List(twice)
    . typecheck ProjectFortress/compiler_tests/GenericReferenceBesideGenericCall ProjectFortress/compiler_tests/GenericReferenceBesideGenericCall.fss:14:18-34:
        Could not check call to function app
        - [\nat k\](Box[\k\]->Box[\k\], Box[\k\])->Box[\k\] is not applicable to an argument of type (Box[\n\]->Box[\n\], Box[\3\]).
    1) ProjectFortress/compiler_tests/XXXExportCoverGenericWiderReturn(...)junit.framework.AssertionFailedError: Saw wrong failure. compile
    . compile ProjectFortress/compiler_tests/ExportCoverGenericSameReturn  OK (time = 2288ms)

R-1174 and R-1341, the same build, 2026-12-08T23:12:36Z:

    echo "Expected failure: UnsizedRankTwoSubscriptAssign red at its compile case, 'Could not check method invocation Array[\ZZ32,(ZZ32, ZZ32)\]._[_]:=' with '(ZZ32, (ZZ32, ZZ32))->() is not applicable to an argument of type (ZZ32, ZZ32, ZZ32)'"
    echo "Expected failure: VarargsReturnFromApi red at its compile case, 'does not define all declarations' and the varargs parameter 'not found' in a body"
    FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base ProjectFortress/one_library_tests UnsizedRankTwoSubscriptAssign.test VarargsReturnFromApi.test

    Could not check method invocation Array[\ZZ32,(ZZ32, ZZ32)\]._[_]:=
    - (ZZ32, (ZZ32, ZZ32))->() is not applicable to an argument of type (ZZ32, ZZ32, ZZ32).
    ProjectFortress/one_library_tests/VarargsReturnFromApi.fss:6:39:
        Variable 'ys' not found.
    - String->ZZ32 is not applicable to an argument of type (String, NaturalNumeral[\1,10,4\], NaturalNumeral[\1,10,5\]).

VarargsReturnFromApi failed partly another way: its two forms after a plain parameter lost the varargs parameter, and those type errors stop the checker before the export check, which reports the lone varargs form. The cause was settled before the edit by that form alone, in a scratch copy, through the harness on the same build:

    echo "Expected failure (VarargsReturnFromApi's first form alone, a scratch copy): red at its compile case, 'does not define all declarations' with 'Missing declarations: {count(xs:ZZ32...):ZZ32'"
    FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base1 tmp/rung-checker-c5-forms/single VarargsSingleFromApi.test
        Missing declarations: {count(xs:ZZ32...):ZZ32 at tmp/rung-checker-c5-forms/single/VarargsSingleFromApi.fsi:2:1-3:1}
    FAILURES!!!
    Tests run: 1,  Failures: 1,  Errors: 0

The field test as committed, on the old code (`old-fortress.sh`, `/home/user/fortress-base39`), after the first build:

    echo "Expected failure (old code, the test as now written): ObjectFieldWithoutType red at compile and link, 'Must provide type for initializer', and its run 'Could not load'"
    explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base39 <tree>/tmp/rung-checker-c5-forms/old-caches junit <tree>/ProjectFortress/compiler_tests/ObjectFieldWithoutType.test ...
        Must provide type for initializer List(diff)
    Could not load ObjectFieldWithoutType
    FAILURES!!!
    Tests run: 5,  Failures: 3,  Errors: 0

The passing runs, each after its row's last change of code:

| Test | Command | Verdict |
|---|---|---|
| `compiler_tests/ObjectFieldWithoutType`, `FieldInitializerReadsEarlierFieldLink`, `XXXFieldInitializerReadsEarlierField` | `ONE_JVM=1 .../junit.sh f837b ProjectFortress/compiler_tests ...` | `OK (5 tests)` |
| `one_library_tests/UnsizedRankTwoSubscriptAssign` | `FORTRESS_LIBRARY=one ONE_JVM=1 .../junit.sh f1174 ProjectFortress/one_library_tests ...` | `OK (1 test)` |
| `one_library_tests/VarargsReturnFromApi`, after `OneLibraryComponents` | `FORTRESS_LIBRARY=one ONE_JVM=1 .../junit.sh f1341 ProjectFortress/one_library_tests OneLibraryComponents.test VarargsReturnFromApi.test` | `OK (17 tests)`, its run `PASS` |
| `compiler_tests/GenericReferenceBesideGenericCall` | `ONE_JVM=1 .../junit.sh f1339 ProjectFortress/compiler_tests ...` | `OK (1 test)` |
| `compiler_tests/XXXExportCoverGenericWiderReturn`, `ExportCoverGenericSameReturn`, `XXXExportCoverWiderReturn` | `ONE_JVM=1 .../junit.sh f1332 ProjectFortress/compiler_tests ...` | `OK (3 tests)`, the first 'Saw expected failure' |
| `compiler_tests/XXXObjectExpressionFieldWithoutType` | `ONE_JVM=1 .../junit.sh objexpr ProjectFortress/compiler_tests ...` | `OK (1 test)`, 'Saw expected failure' |

The whole tracks on the final code are in section 8.

The first expected failure that the rung adds, `XXXFieldInitializerReadsEarlierField`, was run red once on a deliberate fix, its field initializer changed for one run to `twice: ZZ32 = a + b + a + b`, then restored (`git diff` prints nothing for it):

    echo "Expected: with the earlier-field read removed for this one run, XXXFieldInitializerReadsEarlierField red (its run passes)"
    ONE_JVM=1 .../junit.sh xxxred ProjectFortress/compiler_tests FieldInitializerReadsEarlierFieldLink.test XXXFieldInitializerReadsEarlierField.test
    Did not see expected failure
    FAILURES!!!
    Tests run: 2,  Failures: 1,  Errors: 0

## 3. Where each fix belongs, and the precedent search

`map/modules-and-phases.md`'s B.6 (type checking) places each site in the checker's Scala, the brief's files. Where the record's site and the run disagreed, the run decided: R-1174's refusal is the method invocation's message, so the fix is at the method invocation.

- R-837: the declaration check already types a variable without a type from its right-hand side (`impls/Decls.scala:294-352` at the base); the field is typed by that check, through a try checker where the type is needed before the field's own check. The object expression's case (`impls/Misc.scala:403-406`, `:416-418`) has the same defect, outside this rung's files: R-1350.
- R-1174: the read's case passes its subscripts as the call's argument tuple (`impls/Functionals.scala:1888-1915` at the base); the precedent repaired no assignment, and no other site writes `_[_]:=` (`grep -rn '":="' ProjectFortress/src/com/sun/fortress` prints the desugarers, walk's `LHSEvaluator.java:54` and `Operators.scala:516`).
- R-1341: `forParam`'s other caller is the object's value parameters (`ApiTypeExtractor.scala`, `walk`'s trait and object cases), which take `forParams` and gain the same handling; a value parameter of varargs type is not in the grammar of a trait header.
- R-1339: the retry's one site, `retypedApplication`.
- R-1332: the Return Type Rule's instance (`OverloadingOracle.satisfiesReturnTypeRule`), the one precedent for a generic declaration's instance at another's domain; its file is rung L's, so the export check calls `TypeSchemaAnalyzer.subEDsolution` itself.

## 4. What the specification settles

- R-837: `objects.tex`, "Field Declarations": a field declaration is a variable declaration, whose type may be left to its initializer.
- R-1174: P-156, a tuple of `Index` types is an `Index`, and review-queue item 579, which the batch record quotes (section 3): "`m[i, j] := v` passes `(i, j)` to a subscripted assignment's tuple index, as `m[i, j]` passes it to the subscript".
- R-1341: F-370 and `components/type-inference.tex`, "Type Inference for Components".
- R-1339: `inference.tex`, "The Static Arguments of a Call", read with P-51 as fork K1's default; the text's sentence on the retry's instantiation says "alone" (section 5).
- R-1332: `source-code.tex`, "Export Statements": each satisfying declaration's return type a subtype of the exported one's.

## 5. Sentences of the specification that the change makes false

`grep -rn '~837\b\|~1174\b\|~1341\b\|~1339\b\|~1332\b' Specification --include=*.tex` prints nothing, before and after.

1. `Specification/basic/inference.tex:149-155` (R-1339), before: "and as an argument of a call that this section does not accept with its arguments typed without an expected type, where the argument is itself a call with inferred static arguments, the parameter type at the argument's position of each declaration of the enclosing call in turn, instantiated, where that declaration has static parameters, by the arguments that are not so typed and by the expected type of the enclosing call alone, as described below." False for the compiled checker. After, for example: "..., instantiated, where that declaration has static parameters, by the arguments that are not so typed and by the expected type of the enclosing call, and, where no declaration is then applicable, also by the types of the arguments so typed that are calls, as they are typed without an expected type, as described below."
2. `Specification/appendices/changes.tex:2519-2525` (R-1339), the Appendix I entry's third revision: "instantiated, where that declaration has static parameters, by the arguments not so typed and the expected type of the enclosing call". Not false, since it does not say "alone", but now incomplete in the same way; the gather may add the same clause.
3. `Specification/appendices/changes.tex:4920-4923` (R-1332), an Effect, before: "The cover drops an exported declaration only where its covering declaration answers a subtype of its own return type, as the return clause asks; where either declaration has static parameters, it asks only that the two satisfy the Return Type Rule." False. After: "...; where either declaration has static parameters, it reads the covering declaration's return type at the instance that the covered declaration's parameter types give it, and asks only that the two satisfy the Return Type Rule where it finds no such instance."

No sentence of `objects.tex`, of `components/type-inference.tex` or of an Appendix I entry speaks of a field without a type, of a varargs parameter's return type from an api, or of a subscripted assignment on either path.

## 6. Defects, each with its home

| Defect | Home | Where |
|---|---|---|
| R-837, a field without a type refused | 1, repaired | `compiler_tests/ObjectFieldWithoutType` |
| R-1174, `a[p,q] := v` on the unsized Array refused | 1, repaired | `one_library_tests/UnsizedRankTwoSubscriptAssign` |
| R-1341, an exported varargs function without its return type | 1, repaired | `one_library_tests/VarargsReturnFromApi` |
| R-1339, a generic reference beside a generic call | 1, repaired | `compiler_tests/GenericReferenceBesideGenericCall` |
| R-1332, the cover's return clause unread at a generic declaration | 1, repaired | `compiler_tests/XXXExportCoverGenericWiderReturn` (its form: a refusal) |
| R-1349, a field initializer that reads an earlier field dies compiled, 'NoClassDefFoundError: CONST' | 2, deferred: the text puts every earlier field in scope of an initializer (`objects.tex:305-308`); the code generator's, outside this rung | `compiler_tests/XXXFieldInitializerReadsEarlierField` with `FieldInitializerReadsEarlierFieldLink`; R-1349 |
| R-1350, an object expression's field without a type refused, 'Cannot handle (LValue ...' | 2, deferred: `objects.tex`, "Field Declarations"; its site `impls/Misc.scala` is outside this rung's files, rung N's in run 2 | `compiler_tests/XXXObjectExpressionFieldWithoutType`; R-1350 |

R-1349, on the old code, typed fields (`TypedFieldReadsField.fss`, `sz: ZZ32 = a + b; twice: ZZ32 = sz + sz`):

    explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base39 <tree>/tmp/rung-checker-c5-forms/old-caches run TypedFieldReadsField
    java.lang.NoClassDefFoundError
    Caused by: java.lang.NoClassDefFoundError: CONST

and on this code, untyped, the run names the constructor: `at ObjectFieldWithoutType$Pair.<init>(.../ObjectFieldWithoutType.fss:7)`. Walk prints `REACHED` and `PASS` for the test's program. R-1350 on this code (`fortress typecheck ObjectExprFieldWithoutType.fss`): 'Cannot handle (LValue ... _text="sz"))', 'File ObjectExprFieldWithoutType.fss has 1 error.'; walk prints `PASS`.

## 7. The stages and the checker's time

Both stages ran once, on `aed4b72afa`, whose code is the final head's: the later commit `2cff389f21` adds a test alone.

The count (`checker-count/run.sh tmp/rung-checker-c5-forms/checker-count-postedit.txt tmp/rung-checker-c5-forms/cc-post`): `#total 0`, `#locations 0`, `#crash none`. Against the last landed gate's table, `explorations/compile-ladder/climb-batch-38c/gate/checker-count.txt`, `diff` prints nothing.

The distance (`distance/run.sh tmp/rung-checker-c5-forms/distance-postedit.txt tmp/rung-checker-c5-forms/dist-post`): `#total 0`, every `#kind` 0, `#crash none`, `#seconds 446 FortressLibrary 346`. `explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-38c/gate/distance.txt tmp/rung-checker-c5-forms/distance-postedit.txt` prints `DISTANCE SAME   0`. `dist-post/errors.tsv` holds its header alone, as `explorations/compile-ladder/gate/distance-sites.tsv` does: no site moved, and no library site is read further and refused.

The checker's time, the count stage, one run each in this session, `time explorations/coordinator/tools/checker-count/run.sh <out> <scratch>`; machine: nproc 4, Intel(R) Xeon(R) Processor @ 2.10GHz, 2100.000 MHz, openjdk version "25.0.5.1" 2026-11-17, FORTRESS_THREADS=1:

| Run | Tree | Load at start | real | user |
|---|---|---|---|---|
| base | `/home/user/fortress-base39` (code of `d503b733f2`) | 4.23 | 128.5 s | 164.6 s |
| change | this tree at `aed4b72afa` | 7.12 | 144.6 s | 187.3 s |

Other agents ran beside both runs. The two tables are equal (`diff tmp/count/base.txt tmp/rung-checker-c5-forms/checker-count-postedit.txt` prints nothing), and the two `run.txt` files are equal after each run's tree path and scratch path are replaced by one word (`diff` prints nothing).

The second pass: a profile of the count stage's checker on this code (JFR, `settings=profile`, through `JAVA_TOOL_OPTIONS` on the stage's JVM, a run neither timed nor compared) holds 12,398 execution samples, of which none is inside `Thunker.typedFields`, `subscriptAssignmentAtOneIndex` or `retypedApplication`, one inside `returnBelowAtInstance`, and 97 inside `checkMethodInvocation`, the method invocation's check moved unchanged. The top frames are the generated walker's: `Walker.walkCases7$` 6.64 %, `Walker.walkCases4` 4.58 %, `walkCases0` 4.36 %, `walkCases2` 4.33 %, `walkCases5` 3.91 %, `walkCases3` 3.73 %, `walkCases1` 3.67 %, `walkCases6` 3.08 %, then `List.prependedAll` 2.80 % and `BoxesRunTime.equals2` 2.68 % (`jfr view hot-methods`). The profile shows no gain in the changed code, so the pass changed nothing; `change`'s results stand for `pass`'s, and no reuse was added.

## 8. Whole suites

The change is in the checker's Scala, so `ant testQuick` ran once, on `aed4b72afa`'s code (the head's, section 7), and `ant testOneLibrary` once after it, as the section asks:

    ant testQuick
        [junit] Tests run: 86, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 439.803 sec
        [junit] Tests run: 263, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 605.194 sec
        [junit] Tests run: 2002, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 1,636.969 sec
    BUILD SUCCESSFUL
    Total time: 27 minutes 30 seconds

    ant testOneLibrary
        [junit] Tests run: 89, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 354.516 sec
    BUILD SUCCESSFUL
    Total time: 6 minutes 0 seconds

The library, othercompiler and compiler tracks, then the onelibrary track; the machine was loaded by other agents (load average 10 to 16 on 4 cores), which the times show. No expected failure turned red, so no other test pinned a refusal that the change removes.

## 9. The interpreter's suite on the compiled path

The rung's change is in the checker, on the compiled path. The list of candidates that the run below takes holds the programs of `ProjectFortress/tests/` that the gate's list (`explorations/compile-ladder/gate/suite-compiled.tsv`) does not hold, that stopped at typecheck in `explorations/compile-ladder/suite-compiled-2026-11-24/programs.tsv`, and whose source a grep finds holding an object's field without a type or a subscripted assignment of two or more subscripts: 26 programs, each on two lines, once under each library. R-1341's and R-1332's forms are an api's, and no program of `tests/` exports an api of its own with them; R-1339's form is a call, which no grep finds, and the two programs of `tests/` that pass generic functions as values, `GenericFunctionAsValueWalk` and `GenericFunctionRowLiftWalk`, are among the 26.

The first launch's run was ended by the restart of the machine (its log empty); the second launch ran it once, detached, on this code (`ant compileAll` current at head `9abeabe369`, code of `aed4b72afa`):

    explorations/coordinator/tools/suite-compiled/run.sh tmp/rung-checker-c5-forms/suite-candidates.tsv - tmp/rung-checker-c5-forms/suite tmp/rung-checker-c5-forms/suite-out
    LISTED	52	PASS 4	FAIL 48	LEAVES 0	GONE 0
    CANDIDATES	0	JOINS 0
    FAIL	one	tests/Array2SubscriptInBounds.fss	compile exit 255: File Array2SubscriptInBounds.fss has 1 error.
    ...
    EXIT=1

The exit 1 is the judge's for a listed program that fails, since the candidates' list is passed as the list.

- **Passing:** `tests/NumeralTypeStaticArgumentWalk.fss` and `tests/NumeralTypeWrittenWalk.fss`, under both libraries, 'refused at compile as its .test names' (`load_exception_contains=RadixPointNumeral cannot be written in a program except as a parameter's type`, and the same for `NaturalNumeral`). They join the gate's list under the one library, in the commit of this report (`explorations/compile-ladder/gate/suite-compiled.tsv`, two lines, in the list's sorted order). Their refusal is `TypeWellFormedChecker.scala:294`'s, a file the rung does not edit, so they pass on the base's code too: read in the code, no run of the base shows it. `programs.tsv` gives each as stopped at typecheck, pass `no`, on `4b0e3abd6a`'s code, though the message is the checker's since `53a6074ed7`, two weeks before; this report does not settle why that count did not pass them.
- **No failure is one of the rung's forms.** No compile output under either library holds 'Must provide type for initializer', 'Cannot handle (LValue', 'does not define all declarations' or a three-argument `_[_]:=` (`grep -l` over `tmp/rung-checker-c5-forms/suite/*/raw/tests/*`; the one `_[_]:=` it prints is `XXXHashtable`'s 'The return type of _[_]:= is required.' and, under the prelude, `ho`'s 'No such method Matrix[\ZZ32,n,1\]._[_]:=.', the prelude's missing matrix). Each one-library compile's first error is another wall: `subarray` on the unsized rank-2 Array (`Array2SubscriptInBounds`, `ArrayRangeCornerBounds`), 'Any has no getter called asString' (`ArrayElementAlgebra`, `InferCoercionRungK`), a sized-array type at a declared `Vector` or `Matrix` (`GenericFunctionAsValueWalk`, `GenericFunctionRowLiftWalk`), an ill-formed type or static argument (`LibraryMeetDeclarations`, `RandomTest`, `ho`, the five `XXX...Walk` numeral programs), and others.
- **`tests/SkipListTest.fss` under the one library** compiles and its run dies, 'Unable to read serialized data for SkipList$SkipList??' with 'Resource not found : SkipList$SkipList??.xlation': the library's `SkipList` component is not among the fourteen that the run's caches hold, and the driver links only a program that imports a helper of `test_library/` (`explorations/compile-ladder/repair-r1-atomic-static/run-subset.sh:91-96`). The grep chose it by `database1:SkipList[\String,ZZ32,2\] :=`, a false match. The base's checker accepts it too, so the change does not move it:

      echo "Expected (old code): SkipListTest compiles under the one library, no error, exit 0, if the base already accepted it"
      FORTRESS_LIBRARY=one explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base39 <tree>/tmp/rung-checker-c5-forms/old-caches-one typecheck SkipListTest.fss
      EXIT=0

  Linked by hand on this code, so that the link builds what it imports, it stops at `Library/PureList.fss`'s 64 errors, the same that section 1 gives, and its run dies as before:

      FORTRESS_LIBRARY=one FORTRESS_CACHES=<scratch>/caches bin/fortress link SkipListTest.fss
      /home/user/fortress-checker-c5-forms/Library/PureList.fss:979:54-63:
          Function body has type FTStructure[\E\], but declared return type is D23[\E\].
      File SkipListTest.fss has 64 errors.
      LINK-RC=255

  On the base the same link would stop at `PureList.fss:499`'s field without a type (the row's notes): the program stays out of the list either way.

## 10. Programs run old against new

- `TypedFieldReadsField.fss` (typed fields, an initializer reading an earlier field): old code, compiled and run, 'NoClassDefFoundError: CONST'; the same on this code, whose code generator is the base's (the test's runs, section 2).
- `ObjectFieldWithoutType`: old code refused at compile, 'Must provide type for initializer List(diff)'; this code, `PASS`.

## 11. Points to report

- Each row's fix, by file and member: section 1's table.
- Each test failing on the base and passing after: section 2. The expected failure promoted: `compiler_tests/XXXObjectFieldWithoutType` to `compiler_tests/ObjectFieldWithoutType`.
- A row not small: none. Every row's fix stayed in its member.
- Lines of a test whose asserted value or pinned message changed: the promoted test only. Before: `compile_err_contains=Must provide type for initializer`, and the program `sz = a + b; total(): ZZ32 = sz` with `assert(Pair(2, 3).total(), 5, ...)` (`git show d503b733f2:ProjectFortress/compiler_tests/XXXObjectFieldWithoutType.fss`, lines 5-13). After: keys `compile`, `link`, `run`, `run_out_contains=PASS`, and the program `sz = a + b; diff = b - a; total(): ZZ32 = sz + diff` with `assert(p.total(), 6, ...)` and `assert(p.sz, 5, ...)` (`ProjectFortress/compiler_tests/ObjectFieldWithoutType.fss:5-15`). A team test or library line that the checker now refuses or accepts: none in the gated tracks (section 8), none at either stage (section 7) and none among the compiled suite's 26 candidates (section 9); `Library/PureList.fss`, which no stage checks, is now read past `:499` (section 1).
- The stages' tables against the comparand and the checker's timing: section 7, no change.
- Sentences of the specification made false: section 5, two, with one made incomplete.
- Open rows that cite an edited file, beyond the section's (P-180, fork X3), each staying for the reason the batch record gives (its section 5, "The open rows of the rungs' files"), checked on this tree with `ledger.py find --open --all --cites FILE`:
  - `Thunker.scala`, `ApiTypeExtractor.scala`: none beyond R-837.
  - `impls/Decls.scala`: R-773 (the condition's scope, not small), R-1010 (R-1009's family), R-781 (the disambiguator).
  - `impls/Functionals.scala`: R-400, R-446, R-470, R-480, R-482, R-506, R-507, R-579, R-705, R-756, R-764, R-805, R-1007, R-1008, R-1009, R-1012, R-1015, R-1017, R-1085, R-1286, R-1292, R-1296, R-1298, R-1324, R-1325: the record's list, less R-1328, which this find does not print.
  - `ExportChecker.scala`: R-769, R-770, R-834, R-835, R-836, R-844, R-1264, as the record lists, and R-1348, filed after the record's read: `CONTESTED`, the export rule's sentence for methods, rung A's question (fork A1).
- A file edited beyond those named: of the code, the library and the tests, none. `compiler/index/FieldGetterMethod.java` and `impls/Operators.scala`, named, are not edited (decisions 1 and 2). Under `explorations/`, beside this report and `record.md`, the gate's list `explorations/compile-ladder/gate/suite-compiled.tsv` gains two lines, `tests/NumeralTypeStaticArgumentWalk.fss` and `tests/NumeralTypeWrittenWalk.fss` under the one library, as the brief's step 10 asks for each program that passes (section 9).
- Competing declarations of the names the rung adds: none. Each test's name is found only in its own files (`git ls-files 'ProjectFortress/*' | grep -c NAME`: 2 or 3 for each of the eight), and `typedFields`, `subscriptAssignmentAtOneIndex`, `checkMethodInvocation` and `returnBelowAtInstance` each have one definition under `ProjectFortress/src/com/sun/fortress/` (`Thunker.scala:139`, `impls/Functionals.scala:1902`, `:1923`, `ExportChecker.scala:647`).

## 12. Decisions

1. **R-837's getter through the index's thunk, not `FieldGetterMethod.java`.** Taken: `Thunker`'s object case puts the field's type as the implicit getter's thunk, through `InferredTypeIndex.putThunk`, the mechanism by which a method that leaves out its return type gets one. Not taken: a type computed in `FieldGetterMethod`'s constructor, which has no checker to type an initializer; a thunk that checks the initializer lazily, which would need the object's scope at the getter's first use. Evidence: `FieldGetterMethod.java:31-34`, `InferredTypeIndex.java:38-41`; the test's `p.sz` passes.
2. **R-1174 at the method invocation, not `impls/Operators.scala:502-528`.** Taken: `Functionals.scala`'s method invocation case. Not taken: the Operators case, which no compile reaches (`Shell.java:380`, `:393`; `PreTypeCheckDesugarer.java:111-114`); the desugarer (`AssignmentAndSubscriptDesugarer.scala:118-121`), a phase that both paths run and outside this rung's files, which cannot see the declarations. The record's own message, 'Could not check method invocation', names the site.
3. **R-1174: the call as written first, then the nested tuple, per call.** Taken: so every assignment that checks today keeps its candidate. Not taken: choosing by each candidate's arity, which mixes the two shapes in one candidate set; nesting always, which would pass Array2's flat declaration over for the inherited one-index declaration and change today's results.
4. **R-1339: the second attempt only where the first counts no candidate, and only the calls' first types.** Taken. Not taken: instantiating by the retyped arguments' types in the first attempt, which could drop a candidate that counts today; including a generic reference's first type, which names the reference's own static parameters and fixes nothing. Fork K1's default (a), the coordinator's reading of P-51.
5. **R-1332: the instance by `subEDsolution`, the Return Type Rule's way.** Taken. Not taken: every instance up to the bound (the owed-rows probe's reading 2, which the batch record's check sets aside); an edit of `OverloadingOracle.scala`, rung L's file. Where no instance is found the old answer stands, so no pair that the cover kept and no run shows is newly refused.
6. **R-1341: keep a varargs parameter as written.** Taken: its type is written by the declaration, and `sameParamTypes` already matched it with the api's. Not taken: writing the api's varargs type into the parameter, which the declaration already has.
7. **The tests' places:** R-1341's under `one_library_tests/` and R-1339's over a program's own `Box`, the deviations above; R-1332's second test `ExportCoverGenericSameReturn`, so that the repair is shown not to refuse the cover that R-1333's call needs.
8. **New defects met on the way recorded, not repaired:** R-1349 is the code generator's (rungs G's and P's files); R-1350 is in `impls/Misc.scala`, outside this rung's files (fork X3).

## 13. Revival change

See `explorations/compile-ladder/climb-batch-39/RECORD.md`, "Revival changes, for the skill writer", "Rung K" (the gather folded `record.md`).
