<!-- Climb batch 42d, rung D4: the skeptic's check of operator parameters, their second rung: four fixes of walk's half, each with its test, and the cause of R-342. -->

# D4, rung-operator-parameters-second: the skeptic's report

Verdict: **approved**. The rung's approach is right and its goal is met; the change as the worker left it refused, dropped or crashed on valid programs that the base ran, in walk's half, and four fixes repair that. Each fix is settled by the section, the specification or a decision on record; none is contested.

- Judged: the worker's head `52eaddbb7f`, on the base `e95e207f4e`. No earlier launch of this role worked the rung.
- My programs ran under walk and `fortress typecheck` on the one library with the rung's build, and on the old code with `/home/user/fortress-base42d` through `old-fortress.sh`. Paths below `skeptic/` are not in the tree; each program that a finding rests on is quoted or is a test.
- Machine: nproc 4; `Intel(R) Xeon(R) Processor @ 2.10GHz`; boot `2026-12-22 10:35:46` (`uptime -s`); JDK 25.0.5.1; load 13 to 42 from the batch's other agents.

## 1. What holds

- **The tests came first.** The worker's transcript: walk's two tests, 'Expected failure:' echoed and both red on `e95e207f4e` at 22:42:44Z (call N12jg7), R-1596's again from the filled cache at 22:43:38Z (bVs3qG), before the first edit of a source (23:03:12Z) and the first build (23:28:11Z); the three compiled tests echoed and red at 23:13:51Z (KVSBHN), run on the base's build (`implementation.stamp` of 15:43) while two edits stood in the tree unbuilt. The passing runs are on the worker's last code (`ant testSystem` on `a83474f2e2`, `ant testOneLibrary` on `7035bd5b6f`).
- **R-1598 and R-1599** are repaired where the name is wrong, and hold beyond the tests: an importer through a second api (`trait Sub[\opr OQ\] extends Baz[\OQ\]` and `trait Fix extends Baz[\OTIMES\]` in api SkB, importer SkTrans), an explicit import (SkExpl), and a component with its own `Baz` beside an api that declares one (SkSame) all typecheck with exit 0 and run under walk. A wrong use stays refused on both paths: `Qux + 3` for `object Qux extends Baz[\OCIRC\]`, 'Could not check call to operator +' and 'Failed to find any matching overload'.
- **The new check calls the load check's pair rules and copies none** (`BuildEnvironments.java:1193`, `OverloadedFunction.completeOverloadingCheck`).
- **The count stage**, run by me on the base build and on the worker's head (a worktree seeded and built at `52eaddbb7f`): base 10m04.044s (user 4m41.083s, 11:48Z, load 13 at the start), head 6m58.010s (user 3m40.762s, 12:38Z, load 28), under the load of the batch's other agents, which moves these times: no slowdown shows. `diff` of the two tables prints nothing, nor does that of the two `run.txt` files with each tree's path replaced; my head's table and `run.txt` equal those of the worker's `change`. A first run of the head, at a lower priority under load 37, was stopped by the stage's own limit of 900 s after 3m03 of processor time (rc=124) and gave no table; it is no result.
- **The worker's stages** are of its last checker code: the count at `35dc93fa5a` (00:19Z), after which only `interpreter/evaluator/` and a test changed; the distance on `a83474f2e2` (03:17Z). `count/base.txt`, `count/change.txt` and the gate's `climb-batch-42c/gate/checker-count.txt` are equal; `distance-postedit.txt` reads `#total 0`.
- **The text**: no sentence of the team's changed; the two callouts say what review-queue item 698's answer (b) and F-573 say; the labels resolve. The Effect of the Appendix I entry named too few departures (section 3).

## 2. The fixes

Four defects of the change, each a program that the worker's head gets wrong; three of them ran on the base, so they are regressions. All are in walk's half. Each test was seen failing on the worker's head, first on the worker's own build, then, as the tests stand now, in the worktree built at `52eaddbb7f` (`harness-one.sh`, empty cache), with the expected failures echoed in the command:

    Expected failure, on the worker's head 52eaddbb7f, of the tests as they stand now: OprParamInstanceFixesOperatorWalk red, Qux[\opr OP\].OP(self:Qux[\OP\],y:Mark) and OTIMES 'fails the Meet Rule'; OprParamTraitImportedWalk red, 'Failed to find any matching overload' for "a" OTIMES "b"; OprParamNoInstanceAbstractRefused red, refused at the library's juxtaposition, not at OTIMES; OprParamBesideGenericMethodWalk red, 'Missing type T'
    Tests run: 4,  Failures: 4,  Errors: 0

and passing after the last fix (`harness-one.sh`, empty cache, the rung's other two walk tests with them): `OK (6 tests)`.

### Fix 1, `ba8581b483`: a generic object's constructor is an instance (settled)

- Finding: `nodes_util/TypeInstances.java` read an `FnRef` and a `VarRef` with static arguments. Walk rewrites such a reference to a `_RewriteFnRef` over a `VarRef` before its load check (`interpreter/rewrite/RewriteInPresenceOfTypeInfoVisitor.java:41`), so walk never saw `Q[\ODOT\](3)`: it took `Q` as instantiated nowhere, read its method at every operator and refused a valid program. SkMeetC, `object Q[\opr OP\](v: ZZ32)` with `opr OP(self, y: Any): String`, beside `opr OTIMES(a: Any, b: ZZ32): String`, with `q = Q[\ODOT\](3)`: the base prints `loaded`, `fortress typecheck` exits 0, the worker's head refuses it, 'Overloading of Q[\opr OP\](uninstantiated)... and OTIMES(...) fails the Meet Rule'.
- The fix reads the rewritten reference too. Only walk makes that node (`grep make_RewriteFnRef`), so the checker's reading is unchanged.
- Settled by review-queue item 698's answer (b), "over the type's parameters at every operator of the unit only where no instance fixes the operator" (`explorations/reviews/run3-questions-2026-12-20.md`, section 2.4; the section's mission).
- Test: `ProjectFortress/tests/OprParamInstanceFixesOperatorWalk.fss`, which also holds the acceptance of an extends entry's instance, held by no test before. On the worker's head: 'Overloading of Qux[\opr OP\](uninstantiated)[\opr OP\].OP(self:Qux[\OP\],y:Mark)... and OTIMES(a:Any,b:Tok)... fails the Meet Rule'. After: `PASS`, 'OK'.

### Fix 2, `39b278df0c`: an api's operator that has the name of an opr parameter stays in the importer's set (settled)

- Finding: `BuildTopLevelEnvironments.importedOprParameterMethod` left a member out of the importer's sets by its name, so where an api declares `trait T[\opr OTIMES\]` with a method `opr OTIMES(self, y: ZZ32)` and an operator `opr OTIMES(a: String, b: String): String`, walk dropped the operator too. SkImpOwn, an importer with an `OTIMES` of its own at `ZZ32`: the base prints `api OTIMES` and `own OTIMES`, the worker's head stops, 'Failed to find any matching overload, args = ("a","b")'. The team names `opr` parameters by real operators (`other_compiler_tests/OprPa3.fss`: `opr <=, opr >`), so the shape is natural.
- The cause is in name binding, which gives walk every `opr`-parameter method in scope, by its parameter's name, for each operator reference (`ExprDisambiguator.opRefHelper`). My first repair, a skip by the declaration in `BuildTopLevelEnvironments`, then joined the api's `OTIMES` to the importer's set for `juxtaposition`, refused from an empty cache. The fix as committed leaves the imported ones out of the list that walk alone reads (the interpreter's overloadings) and keeps the checker's list, so the worker's reason against a drop in name binding, that it would hide the method from the checker (its decision 3), does not reach it. `BuildTopLevelEnvironments.java` is the base's again.
- Settled by the section's step 4, "walk loads an importer of such an api and runs its first call", and `Specification/basic/components/source-code.tex`, "Import Statements": a name is imported on demand where a reference to it appears in the component. It keeps the worker's decision that an importer's sets hold no imported `opr`-parameter method. `ExprDisambiguator.scala` is a file the section does not name; G3 edits other declarations of it (from `:1022` on).
- Test: `ProjectFortress/tests/OprParamTraitImportedWalk.fss`, its api with a trait `Caz[\opr OTIMES\]` and an `OTIMES` at `String`. On the worker's head: 'Failed to find any matching overload, args = ("a","b"), overload = { }'. After: `PASS`.

### Fix 3, `fad2bc09bc`: an abstract opr-parameter method is held too (settled)

- Finding: walk's check read only methods and operators with a body. SkAbs, R-1596's program with `opr OP(self, y: ZZ32): ZZ32` abstract, loaded, where the checker refuses it at `OTIMES` and walk's own load check refuses the same pair declared plainly (SkAbsPlain) or in a trait with a type parameter (SkAbsPlainG). The report's decision 6 gives as evidence that D3's `checkOprParameterMethods` reads the same set; it reads abstract methods too.
- Settled by "such an operator method declaration must satisfy the overloading rules ... with every operator declaration in the same component" (`Specification/basic/trait-parameters.tex:278-284`) and the section's step 5, "at every operator of the unit".
- Test: `ProjectFortress/tests/OprParamNoInstanceAbstractRefused.fss` with its `.test`, a program of its own since walk shows one refusal a program (fork X18). On the worker's head: 'Refused at load, but did not satisfy load_exception_matches' (refused at the library's juxtaposition). After: 'OK Saw expected refusal at load'. The compiled checker refuses it, 'For OTIMES, the return type of (Baz[\OTIMES\], ZZ32)->ZZ32 ...'.

### Fix 4, `b05a9d4ab8`: one maker of a functional method (settled)

- Finding: the check made each functional method again by its own choice of class (`BuildEnvironments.functionalMethod`), beside the one that walk's scan makes (`FTraitOrObjectOrGeneric.initializeFunctionalMethods`), and left out the scan's third case, a method with static parameters of its own. SkOwnGen, an uninstantiated `Baz[\opr OP\]` beside `trait Daz` with `opr OTIMES[\T extends Object\](self, y: T): ZZ32`: the base prints `loaded`, the checker accepts it, the worker's head stops at load, 'Missing type T'.
- The fix moves the choice into one place, `FTraitOrObjectOrGeneric.functionalMethod`, which the scan and the check both read (the drift check's rule).
- Settled by the program's validity (`Specification/basic/overloading.tex`, "Principles of Overloading": the two parameter lists exclude) and by the record's drift check, "by moving the decision into the place that makes it". `FTraitOrObjectOrGeneric.java` is a file the section does not name; no rung of the batch edits it.
- Test: `ProjectFortress/tests/OprParamBesideGenericMethodWalk.fss`. On the worker's head: 'OprParamBesideGenericMethodWalk.fss:12:42: Missing type T'. After: `PASS`.

No fix is contested.

### Suites on the final code (`b05a9d4ab8`; the commits after it change prose and one list)

The fixes change walk, name binding (a phase that both paths share) and a class that the checker reads, so each suite that they reach ran once, after the last fix:

- `ant testSystem` (`b05a9d4ab8`, 11:48Z): 'BUILD SUCCESSFUL', 49 minutes 34 seconds; `Tests run: 274, Failures: 0`, `286, 0`, `285, 0`, `265, 0`: 1,110 tests, the worker's 1,107 and the three new files. The rung's six walk tests each 'OK' or 'OK Saw expected refusal at load'.
- `ant testSpecData` (12:38Z): 'BUILD SUCCESSFUL'; `Tests run: 130, Failures: 0`.
- `ant testQuick` (12:42Z): 'BUILD SUCCESSFUL'; `Tests run: 105, Failures: 0`, `69, 0`, `1697, 0`.
- `ant testOneLibrary` (13:15Z): 'BUILD SUCCESSFUL', 48 minutes 8 seconds; `Tests run: 897, Failures: 0`.
- The demos, by the driver of `rung-team-demos/REPORT.md`: 'demos: 52 run, 52 reached their end'.
- The interpreter's suite on the compiled path, over the three new walk tests and the changed one under both libraries (`suite-compiled/run.sh`): `LISTED 8  PASS 8  FAIL 0`.

No count or distance stage ran after the fixes: the report's tables are those of the worker's head, and the gate's on the merged tree are the record. The fixes' code that the stages compile is `ExprDisambiguator.opRefHelper`, whose list for the checker is unchanged.

## 3. Corrections, `d7c8c2fce7` and `27b723d910`

- `Specification/appendices/changes.tex`, the entry's Effect: walk's departures now name the instance that passes a parameter of the declaration around it, the cache (row 342) and NEW-D4-3, and the compiled path's NEW-D4-4; an abstract method is named. The specification builds on the corrected text: both commands 'BUILD SUCCESSFUL', and the grep for undefined or doubled labels prints 0.
- `REPORT.md`: the provenance lines `deviation` and `historical` for the landed tree, and a paragraph that says which statements of the sections below no longer describe it. The worker's decisions stand as written.
- `record.md`: findings 3, 4 and 5 and the FACTS paragraph for the fixes; findings 8, 9 and 10; NEW-D4-1 widened by the forwarded instance; NEW-D4-3 and NEW-D4-4; R-342 rewritten with its cause; the closes' commits.
- `explorations/compile-ladder/gate/suite-compiled.tsv`: the three new walk tests under the one library.

## 4. Walk's refusal of operators and its cache

The worker's REPORT says that walk refuses R-1596's program with an empty cache as with a filled one. That holds for the library's cache; the second run of the same program loads it. The cause is older than the rung and is that of R-342: `OverloadedFunction.OverloadComparisonResult.compare` (`interpreter/evaluator/values/OverloadedFunction.java:516-519`) takes two operators as excluding where their fixity objects are not one object. The parser's names share one (`nodes_util/NodeFactory.java:1865`); `Unprinter.java:573` makes a new one for each name that it reads from the cache. SkAbsPlainB is a plain trait's `opr OTIMES(self, y: ZZ32): ZZ32` beside `opr OTIMES(a: Any, b: ZZ32): String`; SkIdent is the same pair named `h`:

    walkold SkAbsPlainB   (run 1)  ... SkAbsPlainB.fss:6:1-43: and ...    rc=1
    walkold SkAbsPlainB   (run 2)  loaded    rc=0
    walk SkIdent          (runs 1, 2 and 3)  Overloading of h(a:Any,b:ZZ32) ... and h(self:Baz,y:ZZ32) ...    rc=1

With `equals` in place of `!=`, in a scratch copy of the class ahead of the build, the second run refuses SkFixity (SkAbsPlainB renamed) too; the built code on the same caches loads it. The section keeps the pair rules unedited and W4 edits that file, so the repair is for the batch after. It brings R-1520's refusals to a filled cache, so R-1520 goes first.

## 5. The drift check

- **Which instances a unit makes** (a declaration that a check reads): `nodes_util/TypeInstances.java`, read by the checker's `oprInstancesWalked` and walk's check. Searched `ProjectFortress/src` for walks over extends entries and references with static arguments: `OverloadingChecker.objectExpressions`, `TypeHierarchyChecker`'s finders and `TypeWellFormedChecker` read other things (object expressions, the hierarchy, each type's use). One place, once walk's rewritten reference is in it (fix 1).
- **What an instance passes for an opr parameter**: `OverloadingChecker.passedOperators` alone. Walk's check reads no instance's operator; it skips a type that the component instantiates. No third reading.
- **The class of a functional method under walk**: `FTraitOrObjectOrGeneric.functionalMethod`, since fix 4. `GenericFunctionalMethod.newClosure` makes an instance's, as before.
- **The api of an imported name**: `TopLevelEnv.addApi`; the api of an imported trait's index, `OverloadingChecker.providedBy`. No other reverse look-up from an index.
- **Which operator methods an opr parameter names**: three places. `IndexBuilder.scala:504-512` decides it and marks the method a `ParametricOperator`; `OverloadingChecker.isOprParameterMethod` (`:743-747`, D3's) decides it again by the parameters' texts, where the class says it; walk's `BuildEnvironments.oprParameterMethod` decides it over the syntax tree, since walk has no index. The second is a finding for the batch after, below: its move edits a member of D3's that the section does not name.
- **The pair rules**: `OverloadedFunction.completeOverloadingCheck`, called, not copied.
- **Two fixities alike**: `OprUtil.equal` decides it (`nodes_util/OprUtil.java:134`), and `compare`'s identity test decides it otherwise (section 4).

## 6. My programs, old against new

Each under walk and `fortress typecheck` with `FORTRESS_LIBRARY=one`. New is the final code.

| program | what it holds | walk, base | walk, worker's head | walk, final | checker, final |
|---|---|---|---|---|---|
| SkMeetC | an object's instance by its constructor | `loaded` | refused, the Meet Rule | `loaded` | accepts |
| SkMeetN | the same object with no instance | `loaded` | refused | refused | refuses |
| SkMeetS, SkSing | a singleton's instance `Q[\ODOT\]` | `loaded` | `loaded` | `loaded` | accepts |
| SkObjE, SkObjEF | an object expression's instance, in `run` and in a generic function | not run | `loaded` | `loaded` | accepts |
| SkAbs | an abstract method, no instance | not run | `loaded` | refused at `OTIMES` | refuses |
| SkOwnGen | beside a method with its own static parameter | `loaded` | 'Missing type T' | `loaded` | accepts |
| SkImp | an importer of an operator named like a parameter | R-1597's stop | 'Failed to find any matching overload' | `api OTIMES` | accepts |
| SkImpOwn | the same with the importer's own `OTIMES` | `api OTIMES`, `own OTIMES` | the same stop | `api OTIMES`, `own OTIMES` | accepts |
| SkFwd | an instance that passes a parameter around it | not run | `loaded` | `loaded` | refuses: NEW-D4-1 |
| SkOwnName | the component's own operator named like a parameter | refused at the library's juxtaposition | not run | the same | accepts: NEW-D4-3 |
| SkFancy, SkFancyD | a function more specific than the method, at `OTIMES` and at `ODOT` | not run | refused | refused (SkFancy) | refuses |
| SkPre, SkTwoOT, SkExcl | a prefix method beside a generic; two types' methods; an excluding trait | not run | `loaded` | `loaded` | accepts |
| SkObjO, SkObjG, SkObjP | an object's method beside `OTIMES(a: Any, ...)`, with an `opr` parameter, a type parameter, none | not run | all `loaded` | not run | refuses SkObjO and SkObjP: walk's reading of object types, R-697, not this rung's |
| SkSelfT | a self-typed `Baz[\T extends Baz[\T, OP\], opr OP\]` beside `OTIMES(a: String, b: Any)` | not run | `loaded` | refused | refuses |

The programs of the compiled test folders with an `opr` static parameter, each under walk on the old code and the new (`compiler_tests/Compiled10.m`, `OpParam3`, `OpParam4`, `OprArmDispatch`, `OprParamOnlyObjectCompiled`; `other_compiler_tests/OprPa1`, `OprPa2`, `OprPa3`; `one_library_tests/ExportOprStaticArg`, `OprParamImportedTrait`; `parser_tests/XXXparenOpArg`): the output is the same for each.

Compiled and run against the one library's jars (`ant testOneLibrary`'s caches, copied): SkImpOwn prints `api OTIMES` and `own OTIMES`, as walk does; SkTrans prints `own`. SkUseO, `object Qux extends Baz[\OCIRC\]` with `Qux OCIRC 5` and the trait in the component, prints `got 5`. SkUse, the same with the trait from an api, stops the code generator:

    Exception in thread "main" java.lang.NullPointerException: Cannot invoke "com.sun.fortress.compiler.index.TypeConsIndex.staticParameters()" because "tst_tci" is null
    	at com.sun.fortress.compiler.codegen.CodeGen.forFunctionalRef(CodeGen.java:5588)

The checker refused the program before R-1599's repair ('Operator not found'), so the rung uncovers it and does not make it; the section keeps the code generator out of the rung. NEW-D4-4. Under walk both stop, 'Expect all oprefs to be top level OCIRC' (R-1519), SkUseO on the base too, SkUse there at R-1597's stop.

The diff holds no mutable state, so no run compares thread counts.

## 7. The failure-mode question

Two loud failures become acceptances. R-1599's 'Operator not found' and R-1598's crash stopped every importer that wrote an operator or made an instance; the checker now accepts such an importer, also one whose instance breaks the overloading rules with the importer's own operator, which neither path refuses (NEW-D4-2, the worker's row; the declarations that a component declares or imports must satisfy the rules, `Specification/basic/components/source-code.tex`, "Import Statements"). A call of the instance's own operator then stops the code generator (NEW-D4-4), loudly. No wrong value was seen.

## 8. The curator's three criteria

- **Speed.** Walk's check returns after one pass over a component's declarations where no type has an `opr` parameter, as in every component of the library; elsewhere it reads each `opr`-parameter method with each declaration of each operator of the component, the pairs that the rule names. `getParametricOperators` builds one set for each operator reference, as before; the worker's profile gives it 3 of 26,856 samples. `providedBy` searches the apis once for each instance of an imported type. Fix 2 removes a scan of an imported api's declarations for each member of each operator set at every load.
- **The smallest change.** The checker's two repairs are at their causes. `TypeInstances` replaces D3's walker and saves walk one of its own. Fix 2 takes 25 lines out of `BuildTopLevelEnvironments` and adds five to `opRefHelper`; fix 4 replaces two makers by one. I found nothing else to trim.
- **Correct.** With the four fixes walk and the checker give one verdict on every program of section 6 but those of NEW-D4-1, NEW-D4-3 and R-697.

## 9. Left open

- Settled fixes for the batch after: NEW-D4-1, NEW-D4-2 (the worker's), NEW-D4-3, NEW-D4-4, and R-342's cause with R-1520 before it (section 4).
- Settled fix, a consolidation: `OverloadingChecker.isOprParameterMethod` (`OverloadingChecker.scala:743-747`) reads the class `ParametricOperator` that `IndexBuilder.scala:511-522` gives such a method, in place of deciding it again (section 5).
- No question for the curator.
