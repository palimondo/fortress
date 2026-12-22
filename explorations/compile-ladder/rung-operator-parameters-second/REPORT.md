<!-- Climb batch 42d, rung D4: operator parameters, their second rung. Walk holds an opr-parameter method of a type that its component instantiates nowhere to the rule; an api's opr-parameterised trait imported on both paths; the specification's text of the rule's reach. -->

# D4: operator parameters, their second rung

- problem: ledger R-1596, R-1597, R-1598 and R-1599, measured by the run-3 questions research (`explorations/reviews/run3-questions-2026-12-20.md`, section 5), each seen again on the base through the harness (section 3 below).
- spec: `Specification/basic/trait-parameters.tex:278-296` ("Operator Parameters"), `Specification/basic/overloading.tex:89-98` ("Principles of Overloading", with the team's note "This restriction will be relaxed." at `:98`), `Specification/basic/components/source-code.tex:257-259` ("Import Statements").
- precedent: `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:772` (D3's `checkOprParameterMethods`, the reading that walk's new check follows); `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BuildEnvironments.java:1174` (`checkGenericFunctionalMethodMeets`, beside which the new check stands, calling the load check's pair rules as it does); `ProjectFortress/src/com/sun/fortress/compiler/disambiguator/TopLevelEnv.java:443` (`unambiguousFunctionNames`, whose qualification of an imported name with its api, `addApi` at `:417`, the parametric operators now take).
- deviation: R-1599's and R-1597's shared cause is fixed in name binding, `TopLevelEnv.getParametricOperators` (`ProjectFortress/src/com/sun/fortress/compiler/disambiguator/TopLevelEnv.java:488`), not where they surface (`Operators.checkOperators`, `scala_src/typechecker/impls/Operators.scala:58`, unedited); R-1598 is fixed in its caller `providedBy` (`OverloadingChecker.scala:751`), `STypesUtil.gatherMethods` unedited; R-1597's walk half also leaves an imported api's opr-parameter method out of the operators that walk's importer reads, in name binding (`ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala:940`, a file the section does not name; the skeptic's fix 2, in place of a skip in `BuildTopLevelEnvironments.java`); each functional method that walk's check reads is made by `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/types/FTraitOrObjectOrGeneric.java:138`, which walk's own scan reads too (the skeptic's fix 4, a file the section does not name); the instances a unit makes are read in one new place, `ProjectFortress/src/com/sun/fortress/nodes_util/TypeInstances.java:20`, which D3's `oprInstancesWalked` (`OverloadingChecker.scala:715`, a member the section does not name) now reads; walk's check is called from `ProjectFortress/src/com/sun/fortress/interpreter/Driver.java:229-231`, a file the section does not name.
- historical: `ProjectFortress/src/com/sun/fortress/compiler/disambiguator/TopLevelEnv.java:488`, `ProjectFortress/src/com/sun/fortress/interpreter/Driver.java:229`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BuildEnvironments.java:1193`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/types/FTraitOrObjectOrGeneric.java:138`, `ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala:940`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:715`, `Specification/basic/trait-parameters.tex:297`, `Specification/basic/overloading.tex:99`, `Specification/appendices/changes.tex:7542`.

**After the skeptic.** The sections below describe the worker's head `52eaddbb7f`, and their line numbers are its. The rung's skeptic changed four things in the code after it (`SKEPTIC.md` beside this file; commits `ba8581b483`, `39b278df0c`, `fad2bc09bc`, `b05a9d4ab8`), so that these statements below no longer describe the tree: section 2, item 5, and section 12 on `importedOprParameterMethod` (name binding keeps the imported method out, `ExprDisambiguator.opRefHelper`, and `BuildTopLevelEnvironments.java` is the base's); section 2, item 4, and decision 6 on declarations "with a body" (abstract ones are read too, as D3's `checkOprParameterMethods` reads them); section 3's "with an empty cache as with a filled one" (true of the library's cache; a run that reads the program itself back from walk's cache loads it, R-342). The two lists of the provenance lines above are the landed tree's.

## 1. Two launches

Two launches worked this rung. The first seeded the worktree (`seed-worktree.sh`, exit 0, at `e95e207f4e`), wrote the tests and saw them fail on the base, made steps 2 to 6 and a consolidation (commits `ee810213d1` to `a83474f2e2`), timed the count stage on the base and the change and profiled it, and started `ant testSystem` on its last code; the machine restarted at about 01:31 UTC on 2026-12-21 (`uptime`: up 1:32 at 03:03) and cut that run (its log has no `EXIT=` line). The second launch took over at `a83474f2e2`, verified the commits, found the build current (`ant compileAll`, 11 s, 'Caches ... kept'), renamed the compiled refusal test's component to the plain form (`7035bd5b6f`), and ran on the final code what had no whole log: the suites, the distance stage, the demos, the interpreter's suite on the compiled path, the first `XXX` test's deliberate red run, and the two new rows' probes (`OprAOnlyNoCall`, `OprB9`), whose last runs were on `4801d1466c`. Nothing whose log was whole ran again: the failing runs on the base, the count stage's timed pair and its profile.

## 2. What changed, and why

The goal: walk holds an opr-parameter method of a trait or object that its component instantiates nowhere to the overloading rules at every operator that the component declares (R-1596); a component that imports an api declaring a trait with an opr-parameter method loads and runs under walk (R-1597), and is checked, neither crashed on (R-1598) nor refused (R-1599), by the compiled checker; and the specification states the rule's reach as built, in the revision form. Each fix in the order of the section, each its own commit:

1. `ee810213d1`, the tests first (section 3).
2. `e85f07f083`, R-1598. `OverloadingChecker.providedBy` (`scala_src/typechecker/OverloadingChecker.scala:751-759`) named the trait or object by `STypesUtil.declToTraitType(ti.ast)`, its unqualified name, which `gatherMethods` looks up in the importer's own trait table, where an imported api's trait is not, and `toOption(...).get` threw `OptionUnwrapException`. It now names the trait as the unit's trait table finds it: by its own name where the unit declares it, else qualified with the api whose `typeConses` holds that very `TraitIndex`, as an instance written in the importer names it. With it, the restriction case of an imported trait (`OprParamImportedOneOperatorTwice`) is refused by D3's restriction check instead of crashing.
3. `24cb2d4158`, R-1599 (and the cause of R-1597). Name binding, which both paths run, lists the parametric operators in scope (`TopLevelEnv.getParametricOperators`, `compiler/disambiguator/TopLevelEnv.java:488-499`): the unit's own and each imported api's on demand. It listed the imported api's unqualified, so the disambiguator (`scala_src/disambiguator/ExprDisambiguator.scala:939`) bound the api's method name to the importer's own environment: the checker's `checkOperators` then looked it up there, 'Operator not found' (R-1599, and the same refusal for an importer that only writes a library operator, probe `OprB8`), and walk looked it up at the importer's top level, '** bug! Failed to find overload member OP' (R-1597). Each imported api's parametric operator is now qualified with its api, name and unambiguous name, by the `addApi` that `unambiguousFunctionNames` uses for an imported function (`:443-470`). The lambda `second`, left without a caller, is deleted.
4. `78b0fcec69`, R-1596. `BuildEnvironments.checkOprParameterMethodsUninstantiated` (`interpreter/evaluator/BuildEnvironments.java:1193-1260`), beside `checkGenericFunctionalMethodMeets` (`:1174`) and called from `Driver` after the `comprises` check (`interpreter/Driver.java:229-231`), reads each operator method named by an opr parameter of a trait or object that its component makes no instance of with the component's declarations, with a body, of each operator that the component declares at the method's fixity, less those that the method's own type declares or inherits within the component and the other opr-parameter methods, as one pair each, by the load check's pair rules: `OverloadedFunction.OverloadComparisonResult.completeOverloadingCheck` (`interpreter/evaluator/values/OverloadedFunction.java:385`), which it calls and does not edit, the longer parameter list first as the load check reads a pair (`:297`). The instances that a unit makes are read in one new place, `nodes_util/TypeInstances.java` (an extends entry of a trait, an object or an object expression, and a function or variable reference with static arguments, each with the static parameters around it), which the compiled checker's `oprInstancesWalked` (`OverloadingChecker.scala:715-724`) now reads in place of its own walker: one reading of a unit's instances for both paths (the drift check's site, section 12).
5. `4801d1466c`, R-1597's walk half. With step 3, walk found the imported api's method, and `BuildTopLevelEnvironments.for_RewriteFnOverloadDecl` joined it to the importer's operator set of that name, where, from an empty cache, it met the library's operators (R-1520's reach) and refused the importer's first call. A member that names, in the imported api, an operator method named by an opr parameter of its trait or object is now skipped (`importedOprParameterMethod`, `BuildTopLevelEnvironments.java:206-219`): the rule holds such a method to its own component's operators, and an instance that the importer makes brings its own method of the operator that it passes. The test's api function was respelled without an operator (`twice(n) = 2 n` became `seven(): ZZ32 = 7`), which had put the api's own uninstantiated method beside the library's juxtaposition in the api's component under R-1520; the respelled test was seen failing on the base's code by `old-fortress.sh` (section 3).
6. `35dc93fa5a`, the text (section 10), with its decision record.
7. `a83474f2e2`, a consolidation: walk's one reading of an operator method named by an opr parameter, `BuildEnvironments.oprParameterMethod` and `functionalOperatorMethods` (`:1272`, `:1287`), which steps 4 and 5 both read in place of a reading each. No behaviour changes; walk only, so no byte oracle applies (the oracle covers no walk code).
8. `7035bd5b6f`, the compiled refusal test's component renamed to the plain form (section 3).

Lines added and removed by the code commits: `git diff e95e207f4e a83474f2e2 --stat -- ProjectFortress/src`: TopLevelEnv.java 32 (16+, 16-), Driver.java 3+, BuildEnvironments.java 175+, BuildTopLevelEnvironments.java 25+, TypeInstances.java 122+ (new), OverloadingChecker.scala 59 (20+, 39-).

## 3. The tests: each failing on the base, then passing

The tests, each case in the file of its family (fork X18):

- R-1596: `ProjectFortress/tests/OprParamNoInstanceOverloadRefused.fss` with its `.test`, a refusal program of its own (form R) beside walk's family of opr-parameter refusals `tests/OprParamOverloadRefused.fss`, which is of form RF and under walk shows one refusal a program, so that its first pair would hide the new case. Its key names walk's words and the checker's: `load_exception_matches=(?s).*(OTIMES.*fails the Return Type Rule|For OTIMES,\\s+the return type of).*`.
- R-1597: `ProjectFortress/tests/OprParamTraitImportedWalk.fss` with its api `ProjectFortress/test_library/OprParamTraitImportedWalkApi.fsi` and component `.fss`. No family of imported generic declarations under walk holds an api with a trait of an opr parameter; the importer is a plain program whose first call is the api's function.
- R-1598 and R-1599: the compiled import family `ProjectFortress/one_library_tests/`, over the api `OprParamImportedTrait.fsi` (and `.fss`): `OprParamImportedInstance.test` (a compile, `object Qux extends Baz[\OCIRC\]`), `OprParamImportedOwnOperator.test` (compile, link and run, `object Qux extends Baz[\OTIMES\]` beside the importer's own `opr OTIMES(a: ZZ32, b: ZZ32): String`), and, added with step 2, the restriction case of an imported trait, `XXXOprParamImportedOneOperatorTwice.test` over the plain component `OprParamImportedOneOperatorTwice.fss` (`compile_err_contains=The opr parameters OPA and OPB of Q2 are both given OTIMES`), a compiled refusal test in the form of `compiler_tests/XXXBoundCheckSameNameTwoScopes.test`.

### The failing runs on the base

Walk, before any edit was built (2026-12-20T22:42:44Z, tree `e95e207f4e` with only the tests added):

    echo "Expected failure: OprParamNoInstanceOverloadRefused red: walk loads it with no refusal (no load exception), or with an empty cache refuses it against the library's juxtaposition by the Meet Rule, which the key's OTIMES and Return Type Rule do not match"
    echo "Expected failure: OprParamTraitImportedWalk red: '** bug! Failed to find overload member OP for _RewriteFnOverloadDecl' at its first call"
    explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-operator-parameters-second/h1 ProjectFortress/tests/OprParamNoInstanceOverloadRefused.fss ProjectFortress/tests/OprParamNoInstanceOverloadRefused.test ProjectFortress/tests/OprParamTraitImportedWalk.fss

    ** bug! Failed to find overload member OP for _RewriteFnOverloadDecl at tmp/rung-operator-parameters-second/h1/tests/OprParamTraitImportedWalk.fss:9.5
     Refused at load, but did not satisfy load_exception_matches; expected
    (?s).*(OTIMES.*fails the Return Type Rule|For OTIMES,\s+the return type of).*
    Overloading of juxtaposition[\T extends FortressLibrary.Number MultiplicativeRing[\T\],nat n\](me:Vector[\T,n\],other:T):Vector[\T,n\]Library/FortressLibrary.fss:3042:1-3043:71 and Baz[\opr OP\](uninstantiated)[\opr OP\].OP(self:Baz[\OP\],y:FortressLibrary.ZZ32):FortressLibrary.ZZ32...
    Tests run: 2,  Failures: 2,  Errors: 0

The same R-1596 test again from the filled cache (22:43:38Z), the other half of its expected failure:

    echo "Expected failure: OprParamNoInstanceOverloadRefused red from the filled cache: walk loads and runs it with no load exception"
    top-level OTIMES
     Missing expected refusal at load
    Tests run: 1,  Failures: 1,  Errors: 0

The importer test after step 5 respelled its api's function, on the base's code by the old code (23:43:40Z, run from a folder under `tmp/` holding the program, the api and its component, since the base build reads its own `test_library/`):

    echo "Expected failure: under walk on the base, OprParamTraitImportedWalk stops at its first call, '** bug! Failed to find overload member OP for _RewriteFnOverloadDecl', exit 1"
    cd $O && timeout -k 5 120 /home/user/fortress-base42d/explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base42d $PWD/../old-caches-walk OprParamTraitImportedWalk.fss
    ** bug! Failed to find overload member OP for _RewriteFnOverloadDecl at .../oldrun/OprParamTraitImportedWalk.fss:8.5
    rc=1

Compiled, against the one library, on the base's build (23:13:51Z: `git status` showed no edited source, and `ProjectFortress/build/implementation.stamp` was the seeded base's):

    echo "Expected failure: OprParamImportedInstance red: its compile crashes in the checker, edu.rice.cs.plt.tuple.OptionUnwrapException"
    echo "Expected failure: OprParamImportedOwnOperator red: its compile is refused, 'Operator not found' at OprParamImportedTrait.fsi's OP, 1 error"
    echo "Expected failure: XXXOprParamImportedOneOperatorTwice red: its compile crashes with OptionUnwrapException, so compile_err_contains 'The opr parameters OPA and OPB of Q2 are both given OTIMES' is unmet"
    FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh d4fail2 ProjectFortress/one_library_tests OprParamImportedInstance.test OprParamImportedOwnOperator.test XXXOprParamImportedOneOperatorTwice.test

    . compile ProjectFortress/one_library_tests/OprParamImportedInstance
     UNEXPECTED exception
    edu.rice.cs.plt.tuple.OptionUnwrapException
    F. compile ProjectFortress/one_library_tests/OprParamImportedOwnOperator ProjectFortress/one_library_tests/OprParamImportedTrait.fsi:5:9-10:
        Operator not found: _|ProjectFortress|one_library_tests|OprParamImportedTrait.fsi:5:5-6:1
    File OprParamImportedOwnOperator.fss has 3 errors.
    F. compile ProjectFortress/one_library_tests/XXXOprParamImportedOneOperatorTwice
     Did not satisfy compile_err_contains; expected
    The opr parameters OPA and OPB of Q2 are both given OTIMES
    edu.rice.cs.plt.tuple.OptionUnwrapException
    Tests run: 5,  Failures: 5,  Errors: 0

The R-1599 importer was expected with 1 error and got 3: after step 2 added the trait `Q2` to the shared api, each of the api's three opr-parameter methods is 'Operator not found' in that importer; the failure is the expected kind at each. The restriction case then ran as `XXXOprParamImportedOneOperatorTwice` over a component of the same name; `7035bd5b6f` renamed only its component, so the failing run stands for it.

### The passing runs on the final code

Walk, `ant testSystem` on `a83474f2e2` (section 7), the three walk tests:

    [junit]  interpret /home/user/fortress-operator-parameters-second/ProjectFortress/tests/OprParamNoInstanceOverloadRefused  OK Saw expected refusal at load
    [junit]  interpret /home/user/fortress-operator-parameters-second/ProjectFortress/tests/OprParamTraitImportedWalk  OK (time = 3278ms)
    [junit]  interpret /home/user/fortress-operator-parameters-second/ProjectFortress/tests/OprParamOverloadRefused  OK Saw expected refusal at load

The first launch also ran the walk tests through `harness-one.sh` with an empty cache on `a83474f2e2` (`h4`, 00:48:07Z): `OK (3 tests)`, `OprParamNoInstanceOverloadRefused` 'OK Saw expected refusal at load' and `OprParamTraitImportedWalk` printing `PASS`. With the new check, walk refuses R-1596's program at `OTIMES` with an empty cache as with a filled one: 'Overloading of Baz[\opr OP\](uninstantiated)[\opr OP\].OP(self:Baz[\OP\],y:FortressLibrary.ZZ32):FortressLibrary.ZZ32 ... and OTIMES(a:Any,b:FortressLibrary.ZZ32)...', before the library's juxtaposition is reached.

The compiled tests: `ant testOneLibrary` on the final code (`7035bd5b6f`, the code of `a83474f2e2`), the onelibrary track, against the one library:

    [junit]  compile .../one_library_tests/OprParamImportedOwnOperator  OK (time = 428ms)
    [junit]  link .../one_library_tests/OprParamImportedOwnOperator  OK (time = 890ms)
    [junit]  compile .../one_library_tests/OprParamImportedInstance  OK (time = 107ms)
    [junit]  compile .../one_library_tests/OprParamImportedOneOperatorTwice  Saw expected failure
    [junit]  run .../one_library_tests/OprParamImportedOwnOperator (3039ms) Passed

The first launch's own compiled pass (`junit.sh d4pass`, 2026-12-20T23:53Z) was killed by the cgroup's out-of-memory killer while it compiled `FortressLibrary` (`exit=137`; `dmesg`: 'Memory cgroup out of memory: Killed process 16093 (java)'), so the suite's run is the passing run.

The first `XXX` test the rung adds, `XXXOprParamImportedOneOperatorTwice.test`, shown red on a deliberate change, through the harness, its program changed for one run so that the restriction does not break (`Q2[\OTIMES, ODOT\]`), then restored (`git diff --stat` empty), against the onelibrary track's caches:

    echo "Expected outcome: XXXOprParamImportedOneOperatorTwice red with the defect's refusal removed for one run (Q2[\\OTIMES, ODOT\\] compiles): 'Saw wrong failure' or an unmet compile_err_contains"
    cd ProjectFortress && FORTRESS_LIBRARY=one FORTRESS_CACHES=$PWD/test-caches/fast-onelibrary ../bin/fortress junit one_library_tests/XXXOprParamImportedOneOperatorTwice.test
     Saw failure, but did not satisfy compile_err_contains; expected
    The opr parameters OPA and OPB of Q2 are both given OTIMES
    1) one_library_tests/OprParamImportedOneOperatorTwice(com.sun.fortress.tests.unit_tests.FileTests$CommandTest)junit.framework.AssertionFailedError: Saw wrong failure. compile
    Tests run: 1,  Failures: 1,  Errors: 0

As it is, it is green in the suite ('Saw expected failure', above). The changed program's compile printed the code generator's diagnostic 'Orphaned functional method, trait O, fmethod O.OTIMES(...)' (`compiler/codegen/CodeGen.java:6105`, a print of every orphaned method it writes), which is no error.

## 4. Where each fix belongs, and the precedent search

The maps (`explorations/coordinator/map/modules-and-phases.md`, B.4 disambiguation and B.7 overloading; `spec-to-implementation.md`, the row of operator parameters) put the binding of an operator parameter's method in name binding, which both paths run, the compiled rule in `OverloadingChecker`, and walk's checks at load in `BuildEnvironments` and `OverloadedFunction`.

- R-1598: the crash is in `STypesUtil.gatherMethods` (`scala_src/useful/STypesUtil.scala:1898`, its private form, `toOption(...).get` of the trait's index by an unqualified name), but the name it is given comes from D3's `providedBy`, the one caller that names a type by `declToTraitType` of an index that may be another api's. Ways: (a) qualify the name in `providedBy` (taken); (b) make `gatherMethods` fall back to the apis' tables, which would change what every caller of a shared function reads, and which Z4 and C6 share the file with (their own declarations); (c) skip imported traits in D3's restriction check, which would leave the restriction case of an imported trait unchecked (`OprParamImportedOneOperatorTwice` accepted). Precedent: an instance written in the importer names the imported trait with its api (`Baz` resolves to `OprParamImportedTrait.Baz`), the form the trait table holds.
- R-1599 and R-1597 share one cause, found by an instrumented copy of `checkOperators` and walk's cached tree: `TopLevelEnv.getParametricOperators` lists an imported api's parametric operator unqualified. Ways: (a) qualify it with its api in name binding (taken; it fixes both paths at their shared phase); (b) make the checker's `checkOperators` (`impls/Operators.scala:49-68`) look an unfound operator up in the imported apis, and walk's `for_RewriteFnOverloadDecl` likewise, two repairs of one cause at its two symptoms, against P-180's one structure. Precedent: `unambiguousFunctionNames` (`TopLevelEnv.java:443-470`) and `explicitFunctionNames` (`:432`) qualify an imported function's name with `addApi`; in `TopLevelEnv.java` the base has 3 such sites (`:432`, `:451`, `:463`), and the rung adds the fourth (`:496`), so imported operators and functions are named one way.
- R-1597's second half: once named with its api, walk joined the imported method to the importer's set of that operator. Ways: (a) leave such a member out of the importer's sets (taken): the rule reaches the method's own component's operators (`trait-parameters.tex:278-284`), and the importer's instances bring their own methods; (b) keep it in the set and narrow walk's analysis of library operators (R-1520), a later run's row by the section; (c) drop the member in name binding, which would hide it from the compiled checker too, where the import rule does read it.
- R-1596: walk checks a generic type's methods through a stand-in that it does not make for an opr parameter (`BuildEnvironments.symbolicInstance`, `:1359`), and checks an opr-parameter method only through the instances that it makes by rewriting. Ways: (a) a check of its own beside `checkGenericFunctionalMethodMeets`, which calls the load check's pair rules and edits none of them (taken, as the section asks); (b) a stand-in for opr parameters, which would read every method of every such type through the symbolic path that already misses pairs (the skill's interpreter part, "What walk checks"); (c) a copy of the Return Type, Meet and No Duplicates rules in the new check, which the drift check names a finding. The reading of which types a unit instantiates was the checker's own walker (`oprInstancesWalked`); walk needed the same reading, so it moved into `nodes_util/TypeInstances.java`, which both read, instead of a second walker in walk.

## 5. What the specification settles

- The rule: "such an operator method declaration must satisfy the overloading rules ... with every operator declaration in the same component" (`Specification/basic/trait-parameters.tex:278-284`; `basic/overloading.tex:89-96`), with the team's note "This restriction will be relaxed." (`overloading.tex:98`). Review-queue item 698, answered (b) by the research of 2026-12-20 (`explorations/reviews/run3-questions-2026-12-20.md`, section 2.4), reviewed by its Fable read (`explorations/reviews/run3-questions-fable-read-2026-12-20.md`, section 1): at each instance that the unit makes, at the operator it passes, and over the type's parameters at every operator of the unit only where no instance fixes it; an api, which makes no instance, at every operator it declares. R-1596's program makes no instance, so the rule as written applies: `opr OP(self, y: ZZ32): ZZ32` in `Baz[\opr OP\]` at `OTIMES` is more specific than `opr OTIMES(a: Any, b: ZZ32): String` and its return type `ZZ32` is not a subtype of `String`: the Return Type Rule refuses it (`basic/overloading.tex`, "Principles of Overloading").
- The importer: "the declarations that a component declares or imports must satisfy the overloading rules" (`Specification/basic/components/source-code.tex:257-259`, "Import Statements"). `OprParamImportedOwnOperator` is valid: `Qux` inherits `opr OTIMES(self: Qux, y: ZZ32): ZZ32` and the importer's `OTIMES(a: ZZ32, b: ZZ32): String` has `ZZ32` first, and `ZZ32`, a value object, excludes `Qux`. `OprParamImportedInstance` instantiates at `OCIRC`, which nothing else in the unit declares. `OprParamImportedOneOperatorTwice` breaks restriction 1 (`trait-parameters.tex:245-268`): `Q2`'s two parameters, each with an infix method, given one operator.
- The rule reaches the method's own component's operators; it does not reach an importer's. An importer's instance is judged by the import rule with the importer's declarations: the case that neither path judges yet (NEW-D4-2, section 13).

## 6. Programs run old against new

Each probe program is under the first launch's `tmp/` and its text is in the rows' notes (record.md). Old: `old-fortress.sh` on `/home/user/fortress-base42d` (`e95e207f4e`), or the research's runs on `8d7128af67`/`47ec9dd496` that the rows cite; new: the rung's code.

| program | what it holds | old | new |
|---|---|---|---|
| `OprB3` (research), api `OprA2` | an importer's `object Qux extends Baz[\OCIRC\]` | typecheck: `OptionUnwrapException` (R-1598); walk: the 'Failed to find overload member' stop | typecheck exits 0; walk (empty cache) prints `declared` |
| `OprB5` (research) | the same beside the importer's own `OTIMES` | typecheck: 'Operator not found' (R-1599) | typecheck exits 0; walk prints `t` |
| `OprB6` (research) | an importer with no instance, `println("imported")` | walk: 'Failed to find overload member OP' (R-1597) | walk prints `imported` |
| `OprB7`, api `OprA3` | an importer's `Q2[\OTIMES, OTIMES\]` | typecheck: `OptionUnwrapException` | typecheck: 'The opr parameters OPA and OPB of Q2 are both given OTIMES', 1 error; walk refuses it at the api's two `OTIMES` methods of `OprA3.Q2[\OTIMES,OTIMES\]` |
| `OprB8`, api `OprA2` | an importer writing only `x + 3` | typecheck: 'Operator not found' at `OprA2.fsi:3:7-8` | typecheck exits 0 |
| `OprAOnlyNoCall` | `Bar extends Baz[\ODOT\]`, `Qux extends Baz[\OTIMES\]`, `OTIMES(a: Any, b: ZZ32): String`, no call | walk prints `loaded` (two runs, filled cache) | walk prints `loaded` from a filled cache, refuses at the library's juxtaposition from an empty one (R-1520); typecheck refuses at `OTIMES`, the Return Type Rule: NEW-D4-1 |
| `OprB9`, api `OprA2` | an importer's `Qux extends Baz[\OTIMES\]` beside `OTIMES(a: Any, b: ZZ32): String` | met R-1598 and R-1597 first | typecheck exits 0, walk prints `loaded`: NEW-D4-2 |
| `OprB10`, api `OprA4` | a plain imported trait's `opr OTIMES(self, y: ZZ32): ZZ32` beside the same `OTIMES` | (not run) | both paths refuse: typecheck 'For OTIMES, the return type of (OprA4.Plain, ZZ32)->ZZ32 ... should be a subtype of ... (Any, ZZ32)->String', walk at load: the control for NEW-D4-2 |
| `P2NoInstCall` (research) | R-1596's shape with a call of `OTIMES` | walk prints `t` from a filled cache (R-1596, the research's run) | walk refuses it at load, 'Overloading of Baz[\opr OP\](uninstantiated)[\opr OP\].OP(...) and OTIMES(...)' |
| `TwoOps` | the method beside `OTIMES(a: String, b: ZZ32): ZZ32` | (not run) | walk refuses it at load as above; typecheck 'Invalid overloading of OTIMES' |
| `P2Call` | an instance at `ODOT`, `OTIMES(a: Any, b: ZZ32): String` and a call of it | walk prints `t` | walk prints `t`, typecheck exits 0: an instance fixes the operator, so the type is not read at `OTIMES` |

## 7. Suites, demos and the specification's examples (final code)

All on the final code, one at a time but for the distance stage and the demos, under `nice -n 19`, after `ant compileAll` (11 s, 'Caches ... kept'), each a whole log:

- `ant testSystem` (`a83474f2e2`, 2026-12-21T03:04Z): 'BUILD SUCCESSFUL', 'Total time: 11 minutes 8 seconds'; shards `Tests run: 273, Failures: 0, Errors: 0`, `285, 0, 0`, `285, 0, 0`, `264, 0, 0`: 1,107 tests.
- `ant testSpecData` (`a83474f2e2`, 03:15Z): 'BUILD SUCCESSFUL', 'Total time: 1 minute 55 seconds'; `Tests run: 130, Failures: 0, Errors: 0`. The first launch's run (00:33Z, 'BUILD SUCCESSFUL', 7 minutes 0 seconds) was on the code before `a83474f2e2`'s consolidation of walk, so it ran again.
- `ant testQuick` (`7035bd5b6f`, the code of `a83474f2e2`, 03:23Z): 'BUILD SUCCESSFUL', 'Total time: 17 minutes 2 seconds'; `Tests run: 105, Failures: 0, Errors: 0`, `69, 0, 0`, `1697, 0, 0`.
- `ant testOneLibrary` (`7035bd5b6f`, 03:40Z): 'BUILD SUCCESSFUL', 'Total time: 31 minutes 28 seconds'; `Tests run: 897, Failures: 0, Errors: 0`.
- The demos, the driver of `explorations/compile-ladder/rung-team-demos/REPORT.md`, "Commands worked out", saved as `tmp/run-demos.sh` (`a83474f2e2`, 03:18Z): 'demos: 52 run, 52 reached their end'. Its `tennisRanking` writes its output file `ProjectFortress/demos/tennis051707`, which the run left untracked in the tree and which was removed.

## 8. The stages, with the checker's timing

Both stages, since the change is in the checker's Scala (`OverloadingChecker.scala`) and in name binding (`TopLevelEnv.java`). The before is the last landed gate's tables, `explorations/compile-ladder/climb-batch-42c/gate/checker-count.txt` and `distance.txt` (gate `8d7128af67`), and the per-site list `explorations/compile-ladder/gate/distance-sites.tsv`.

**The count, with the checker's timing (compiler.md, "The checker's time", steps 1 to 6).** Step 1: the change correct with its tests, committed (`e85f07f083`, `24cb2d4158`, `78b0fcec69`, `4801d1466c`). Step 2, one session, the first launch, on the machine: nproc 4; `model name: Intel(R) Xeon(R) Processor @ 2.10GHz`, `cpu family: 6`, `model: 207`, `cpu MHz: 2100.000`; boot `2026-12-20 06:43:11` (`uptime -s`); `openjdk version "25.0.5.1" 2026-11-17`; `FORTRESS_THREADS=1`; both under the load of the batch's other agents:

    export W=/home/user/fortress-operator-parameters-second/tmp/rung-operator-parameters-second N=base   # from /home/user/fortress-base42d, set up for the base build
    time explorations/coordinator/tools/checker-count/run.sh $W/count/$N.txt $W/count/$N
    2026-12-21T00:10:45Z   load average: 20.30, 18.69, 20.68
    real	8m59.988s   user	4m41.419s   sys	0m3.409s
    # N=change, from the rung's tree at 35dc93fa5a (the code of 4801d1466c)
    2026-12-21T00:19:51Z   load average: 23.79, 21.05, 20.82
    real	8m44.068s   user	4m35.609s   sys	0m2.748s

Each table: `#total 0`, `#locations 0`, `#crash none`, every api 0. `diff base.txt change.txt` prints nothing; the `run.txt` files, each tree's path replaced by `TREE`, are equal (`diff base-run-norm.txt change-run-norm.txt` prints nothing, 34 lines each). Against the gate's table, `diff explorations/compile-ladder/climb-batch-42c/gate/checker-count.txt change.txt` prints nothing. The times are one smoke run each under a load of about 20 on 4 cores: no slowdown shows (8m44 against 8m59; user 4m35 against 4m41).

Step 3, the second pass: a JFR profile of the count stage on the change (`JAVA_TOOL_OPTIONS=-XX:StartFlightRecording:...,settings=profile`, its table equal to `change`'s). Its top frames (`jfr view hot-methods`): `Walker.walkCases7$` 8.17%, `ASTGenHelper$.scalaify` 5.90%, `Walker.walkCases2` 5.13%, `walkCases0` 5.06%, `walkCases4` 4.78%, `walkCases5` 4.48%, `walkCases3` 4.33%, `walkCases1` 3.94%, `walkCases6` 3.41%, `walkCases7` 2.70%, `BoxesRunTime.equals2` 2.11%, `Statics.anyHash` 2.00%. Of its 26,856 execution samples, 4 show a frame of the code the rung touches among the five top frames that `jfr print --events jdk.ExecutionSample` prints (3 in `DelegatingNameEnv.getParametricOperators`, which delegates to the rung's `TopLevelEnv.getParametricOperators`, 1 in `OverloadingChecker.oprInstances`); the `providedBy$1` frames it shows are `STypesUtil`'s, not the rung's. The pass shows no gain in the rung's code, and the hot frames are the walker's, outside the rung: it changed no code, so no `pass` run, and `change`'s results stand for it (step 4). Step 5: the rung adds no memo.

After the count, `a83474f2e2` changed code under `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/` only (`BuildEnvironments.java`, `BuildTopLevelEnvironments.java`), walk's, which the count does not run (the brief's list of paths that cannot move a stage), and `7035bd5b6f` a test: the count's table is of `35dc93fa5a`'s code, the checker's code of the final tree.

**The distance**, on the final code (`a83474f2e2`; `7035bd5b6f` renamed a test only), 2026-12-21T03:17:46Z, after the machine's restart (boot about 01:31 UTC), load at start 4.83:

    nohup nice -n 19 bash -c '( explorations/coordinator/tools/distance/run.sh tmp/rung-operator-parameters-second/distance-postedit.txt tmp/rung-operator-parameters-second/dist-post ) > ...'
    #total	0
    #crash	none
    #seconds	410	FortressLibrary 236
    #shadow	every shadow edit matched the tracked sources

    explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-42c/gate/distance.txt tmp/rung-operator-parameters-second/distance-postedit.txt
    DISTANCE SAME   0

No site moved: `dist-post/errors.tsv` holds its header line alone, as the per-site list `explorations/compile-ladder/gate/distance-sites.tsv` does.

## 9. The interpreter's suite on the compiled path

The rung edits the checker and name binding, so the list's programs that this change can make pass were tried: the programs of `ProjectFortress/tests/` that the list `explorations/compile-ladder/gate/suite-compiled.tsv` does not hold and that the change reaches are the rung's two walk tests; no other program of `tests/` imports an api with an `opr`-parameterised trait (section 15), and the `opr` programs that stopped at the checker (`tests/XXXextendOprParam2.fss`, `conditionalExtension.fss`; `explorations/compile-ladder/suite-compiled-2026-11-24/programs.tsv`) stop at the checker's type check of their own component's declarations, which import no api with an `opr` parameter, so the rung's two changes there (an imported api's names and traits) do not reach them and its third (`oprInstancesWalked` reading `TypeInstances`) keeps the checker's results, as the count stage shows on the library (section 8). The list, each program on two lines, once under each library, in `tmp/rung-operator-parameters-second/suite-list.tsv`, run on the final code (`7035bd5b6f`, 04:12Z):

    explorations/coordinator/tools/suite-compiled/run.sh tmp/rung-operator-parameters-second/suite-list.tsv - tmp/rung-operator-parameters-second/suite tmp/rung-operator-parameters-second/suite-out
    LISTED	4	PASS 4	FAIL 0	LEAVES 0	GONE 0
    tests/OprParamNoInstanceOverloadRefused.fss	one	listed	PASS	refused at compile as its .test names
    tests/OprParamNoInstanceOverloadRefused.fss	prelude	listed	PASS	refused at compile as its .test names
    tests/OprParamTraitImportedWalk.fss	one	listed	PASS
    tests/OprParamTraitImportedWalk.fss	prelude	listed	PASS

Both join the gate's list under the one library, where each passes (`explorations/compile-ladder/gate/suite-compiled.tsv`, in the rung's last commit). No listed program leaves it.

## 10. The text (step 6), before and after

The revision form, `35dc93fa5a`. No sentence of the team's changes. Before: `Specification/basic/trait-parameters.tex:278-296` at `e95e207f4e`, the rule and its worked example, the Working Draft of February 2011's `Specification-1.0-frozen/basic/trait-parameters.tex:231-249` in the same words ("... Therefore, such an operator method declaration must satisfy the overloading rules (described in \chapref{multiple-dispatch}) with every operator declaration in the same component. ... Therefore, the declaration of the operator \EXP{\odot} in \TYP{IdentityOp} must satisfy the overloading rules with \OPR{IDENTITY} and with \EXP{+}."); and `Specification/basic/overloading.tex:89-98`, the rule followed by `\note{This restriction will be relaxed.}`.

After:

- `Specification/basic/trait-parameters.tex:297-318`, a callout `\revision{revival-opr-parameter-reach}{...}` after the worked example: the paragraph and example kept; the rule read as relaxed as the note announces, at each instance that the component makes at the operator it passes, the instance's static arguments in place, and over the type's static parameters at every operator of the component only where no instance fixes the operator (none made, or an instance passing an operator parameter of a declaration around it); an API held to the rule as written at every operator it declares; the declarations that the method's own type declares or inherits judged by the two restrictions; the rule's reach the method's own component, an importer's instance judged by the import rule (`\secref{components}`, "Import Statements"); and the Fable read's correction, that the worked example's last sentence, with `MyIdentity`'s instance at `IDENTITY` in view, states the rule unrelaxed, the example valid either way since its self parameter's type excludes `ZZ`.
- `Specification/basic/overloading.tex:99-106`, a callout after the note: the paragraph and note kept; the relaxation in one sentence; an API held to the restriction as written.
- Appendix I, `Specification/appendices/changes.tex:7542-7631`, the entry "The reach of the rule for an operator parameter's method" (`\seclabel{revival-opr-parameter-reach}`), a new subsection before "Passages not yet revised" (`:7633`), at the appendix's end, apart from I2's entries: affected sections, change, rationale, effect with each departure and its row (NEW-D4-1, R-1520, NEW-D4-2, R-1569, R-1571, R-1570), the original text with its path and lines in `Specification-1.0-frozen/`, the way back, and its route C line.
- The front matter's paragraph on the revision (`Specification/fortress/preamble.tex`) names no passage, so no sentence of it is made false; the restatement of the rule in `Specification/advanced/overloading.tex:125-130` has no callout, and the entry says it is read the same way.
- The decision record: `explorations/compile-ladder/rung-operator-parameters-second/decision-record.md`.

The first launch built the specification on the text (`cd Specification/fortress && ./ant genSource && ./ant tex`): both 'BUILD SUCCESSFUL' (1 minute 58 seconds; 1 minute 40 seconds), and `grep -c 'LaTeX Warning: Reference\|LaTeX Warning: Label .* multiply defined\|LaTeX Warning: There were multiply-defined labels\|^! Undefined control sequence' Specification/fortress/fortress.log` printed 0; then `git clean -fXq -- Specification`.

Each sentence that says what walk or the compiled path does is shown by a program: walk's refusal of a type instantiated nowhere (`OprParamNoInstanceOverloadRefused`), the importer's load and run (`OprParamTraitImportedWalk`), the checker's restrictions at an importer's instance (`XXXOprParamImportedOneOperatorTwice`), and each departure by its row's probe (`OprAOnlyNoCall`, `OprB9`; section 6).

## 11. Sentences of the specification made false

- None outside step 6's passages. `grep -rn '~1596\|~1597\|~1598\|~1599' Specification --include=*.tex` prints nothing (each of the four rows, run as the brief gives it). No Appendix I entry or `\revision` box but step 6's speaks of an operator parameter's method under walk or of an importer of an `opr`-parameterised api: `grep -n 'opr-ident\|operator parameter' Specification/appendices/changes.tex` names only `:92` (the exclusion rule's entry, where operator arguments do not count, untouched) and the new entry.
- The new entry's Effect names two placeholders, `row~NEW-D4-1` and `row~NEW-D4-2` (`Specification/appendices/changes.tex:7607`, `:7612`), which the gather replaces with the rows' numbers.

## 12. The drift check's places

What an operator parameter names at an instance, and which instances a unit makes, is decided in these places after the change; each named for the skeptic's search:

- Which instances a unit makes: `nodes_util/TypeInstances.java:20` (`of`), read by the checker's `oprInstancesWalked` (`OverloadingChecker.scala:715`) and walk's `checkOprParameterMethodsUninstantiated` (`BuildEnvironments.java:1206`). The checker's former walker is deleted, so no third reading of a unit's instances is left; walk's evaluator makes its own instances at run time (`BuildEnvironments.symbolicInstance` and the rewriting of instances), which reads what an instance passes, as before.
- What an instance passes for an operator parameter: the checker's `checkOprParameterMethods` and `checkOprInstances` (`OverloadingChecker.scala:772`, `:839`), D3's, unedited; walk's new check reads no instance's operator (it reads only types with no instance).
- The pair rules: walk's new check calls `OverloadComparisonResult.completeOverloadingCheck` (`OverloadedFunction.java:385`), the load check's, and copies no rule.
- Which of a type's static parameters are operator parameters: the checker's `oprParameterTexts` (`OverloadingChecker.scala:726`) over a `TraitIndex`'s parameters, and walk's `oprParameterTexts` (`BuildEnvironments.java:1263`) over a declaration's, each a set of `NodeUtil.isOpParam` texts; `NodeUtil.isOpParam` decides. Walk's one reading of an operator method named by an `opr` parameter is `oprParameterMethod` (`:1287`), which the new check and the importer's skip (`BuildTopLevelEnvironments.java:214`) both read since `a83474f2e2`.
- An imported api's name for a parametric operator: `TopLevelEnv.getParametricOperators` (`TopLevelEnv.java:488`) through `addApi` (`:417`), the qualification that imported functions take (`:432`, `:451`, `:463`).
- The api of an imported trait in the checker: `providedBy` (`OverloadingChecker.scala:751-759`) finds it by the `TraitIndex`'s identity in `globalEnv`'s apis. A search for another reverse lookup of a trait's api found the disambiguator's (the first launch's reads of `TopLevelEnv` and `NameEnv`), which works on names, not indexes; no shared helper answers the question from a `TraitIndex`.

## 13. Defects and their homes

- R-1596, R-1597, R-1598, R-1599: home 1, repaired, each by its plain gated test (section 3).
- NEW-D4-1, walk reads an instantiated type's `opr`-parameter method at the instance's operator only at a call (`OprAOnlyNoCall` loads and prints `loaded` from a filled cache, on the base and the change; the checker refuses it): home 3, a ledger row, no test. The specification settles its answer, so home 2 would apply by the skill's rule; fork X18 holds a case that a defect still breaks for the rung that fixes it, its row carrying its probe, rather than a second file beside its family's home.
- NEW-D4-2, neither path judges an importer's instance of an imported api's `opr`-parameterised trait with the importer's own declarations of the operator it passes (`OprB9`: typecheck exits 0, walk prints `loaded`; the plain-trait control `OprB10` is refused on both paths): home 3, a ledger row, by fork X18 as above.
- R-1520, walk from an empty cache pairs such a method with the library's operators: the row stands, a later run's (the section); a third instance of it (`twice(n) = 2 n` in the api's own component) goes into its rewritten notes.

## 14. Open rows citing the files the rung edits (P-180; fork X3)

`python3 explorations/coordinator/tools/ledger.py find --open --all --cites FILE` for each edited file. Beyond the four rows that close:

- `TopLevelEnv.java`: R-814 (an `except` clause leaving an infix operator imported), another import rule, not the parametric operators.
- `Driver.java`: R-878 (a program named like a library component), not this rung's.
- `BuildEnvironments.java`: R-551, R-597, R-598, R-754, R-755 (the `comprises` check), R-665 (inherited abstract methods), R-1023 (top-level initialisers), R-1214 (`override`), R-1406 (numeral parameter types): each another check of the file, not the opr-parameter method's.
- `BuildTopLevelEnvironments.java`: R-1146, R-1147 (imported declarations of one signature), R-1425 (a top-level function beside a library method): import and overloading rules of plain declarations; R-1425 the skill's silent defect, not an operator parameter's.
- `OverloadingChecker.scala`: R-545, R-813, R-814, R-817, R-835, R-918, R-1096, R-1304, R-1438, R-1544, R-1582: other rules of the overloading checker or its driver; R-1569 and R-1571, the compiled path's opr rows, a later run's rung by the section (with R-1243, R-1570, R-1568, R-1572); R-1571's notes rewritten for `TypeInstances` (record.md).
- `Specification/basic/trait-parameters.tex`: 44 open rows cite it, of which the `opr` ones are R-1157, R-1243, R-1519, R-1520 (walk's instance rewriting, the compiled abstract method, an inherited method's call, the library pairing), each a later run's by the section or outside its four rows; the others are other static parameter kinds (`nat`, `bool`, `where` clauses, sizes).
- `Specification/basic/overloading.tex`: 46 open rows, of which the `opr` ones are R-1367 and R-1568 (dispatch over an `opr`-generic arm), a later run's; the others are other overloading rules.
- `Specification/appendices/changes.tex`: R-446, R-537, R-538, R-893, R-1212, R-1241: other entries' departures.
- `nodes_util/TypeInstances.java`, new: none.

## 15. Reserved points and fork X31

- A declaration of either library or a team test that walk's widened check refuses: none. The one library declares no trait or object with an `opr` static parameter (`Library/FortressLibrary.fss:3702`'s `Monoid[\ T, opr OPLUS \]` stands inside a comment, `:3700-3708`; `embiggen[\T,opr OP\]`, `:4245`, is a function), so the check returns at its first test there (`BuildEnvironments.java:1203`, no type with an `opr` parameter); `ProjectFortress/LibraryBuiltin/` declares none. Every team test with such a type passes in `ant testSystem` on `a83474f2e2` (`XXXextendOprParam2`, `conditionalExtension`, `XXXOprParamMethodWalk`, `XXXGenericArmOprWalk`, `TypeAliasExpansion`, and the revival's `OprParamOverloadRefused`), and the specification's 130 examples in `ant testSpecData`. Fork X31 had nothing to decide.
- A program of the tracks whose import of an `opr`-parameterised api now loads where it stopped: no api of the tree but the rung's test apis declares a trait or object with an `opr` parameter and a method (`git ls-files '*.fsi' | xargs grep -ln '\[\\[^]]*\bopr [A-Z]'`: `Library/FortressLibrary.fsi` and `CompilerLibrary/FortressLibrary.fsi`, each only `embiggen`; `one_library_tests/ExportOprStaticArg.fsi`, `object Opd[\opr ODOT\] end` with no method; the rung's two test apis). The research's importers `OprB3`, `OprB5`, `OprB6` load and run under walk (section 6).

## 16. Points to report reached

- Each test, failing on the base with its expected failure echoed, and passing after, on each path: section 3 (walk: `harness-one.sh` and `old-fortress.sh` on the base; `ant testSystem` on the final code; compiled: `junit.sh` on the base's build, `ant testOneLibrary` on the final code).
- Each change as made, by file and member: section 2; walk's new check, `BuildEnvironments.checkOprParameterMethodsUninstantiated` (`BuildEnvironments.java:1193`), and the pair rules it calls, `OverloadedFunction.OverloadComparisonResult.completeOverloadingCheck` (`OverloadedFunction.java:385`), unedited.
- The text, before and after, with its Appendix I entry: section 10.
- `ant testSpecData`'s and `ant testSystem`'s verdict lines on the final tree: section 7.
- The count's and the distance's tables after the change, and the checker's timing: section 8.
- The drift check's places: section 12.
- Each declaration of either library or team test that walk's widened check refuses: none (section 15).
- Each open row that cites a file the rung edited, beyond its section's, and why it stays: section 14.

No step taken cannot be undone or acts against a decision on record; nothing holds the push.

## 17. Decisions

1. **R-1598 fixed in `providedBy`, the caller that names the type.** Not taken: `gatherMethods` falling back to the imported apis' tables (a shared function whose every caller would read otherwise, in a file Z4 and C6 also edit); skipping imported traits in D3's restriction check (would accept `OprParamImportedOneOperatorTwice`, which restriction 1 refuses). Evidence: the crash's frames (`STypesUtil.scala:1898` from `providedBy`), and the instance's own resolved name, `OprParamImportedTrait.Baz`.
2. **R-1599 and R-1597's shared cause fixed once, in name binding** (`TopLevelEnv.getParametricOperators`), with the qualification that imported functions take (`addApi`, three sites at the base). Not taken: two repairs at the symptoms, `Operators.checkOperators` looking an unfound operator up in the imported apis and walk's `for_RewriteFnOverloadDecl` likewise, against one structure for both paths (P-180, P-198). Evidence: an instrumented `checkOperators` and walk's cached tree showed the api's method listed unqualified.
3. **Walk's importer leaves an imported api's `opr`-parameter method out of its operator sets.** Not taken: keeping it and narrowing walk's analysis of the library's operators (R-1520, a later run's by the section); dropping it in name binding (would hide it from the compiled checker's restrictions too). Evidence: the rule's reach is the method's own component (`trait-parameters.tex:278-284`); probes `OprB3`, `OprB5`, `OprB6` run.
4. **R-1596 by a check of its own that calls the load check's pair rules**, as the section asks. Not taken: a stand-in for `opr` parameters in `symbolicInstance` (reads every such type's methods through the symbolic path, a wider change); a copy of the rules in the new check (a drift finding). Evidence: `checkGenericFunctionalMethodMeets` (`:1174`) calls `OverloadedFunction`'s check the same way.
5. **One reading of a unit's instances, `nodes_util/TypeInstances.java`, for both paths.** Not taken: a second walker in walk (a third reading of a unit's instances, which the section's drift check names a finding); walk calling the checker's Scala (no class under `interpreter/` names `scala_src`: `grep -rln scala_src ProjectFortress/src/com/sun/fortress/interpreter/` prints nothing). It edits D3's `oprInstancesWalked`, a member the section does not name and no other rung of the run edits (W4's is `atOneParameter`).
6. **What walk's check pairs**: the component's declarations with a body of each operator that the component declares, at the method's fixity, less those the method's own type declares or inherits within the component (the restrictions judge those, `trait-parameters.tex:245-268`) and the other `opr`-parameter methods (each has no operator of its own until an instance gives one). Not taken: every declaration of the operator, which would judge a restriction case twice and pair two uninstantiated methods. Evidence: D3's `checkOprParameterMethods` (`OverloadingChecker.scala:772`) reads the same set.
7. **Test homes.** R-1596 in a refusal program of its own (form R) beside the RF family `tests/OprParamOverloadRefused.fss`, whose first pair would hide it under walk (fork X18); R-1597's importer a plain walk program with its api in `test_library/`; R-1598's and R-1599's importers compiled on the one library in `one_library_tests/`, as the section asks, with the restriction case of an imported trait beside them. Not taken: one walk program that the gate's step 7 also compiles holding every importer case, fork X18's form for a defect on both paths: R-1598 and R-1599 show on the compiled path alone and R-1597 on walk alone, so each case is held once on its own path (X18: a compiled-only defect gets one compiled test and no walk copy).
8. **The importer test's api function respelled** (`twice(n) = 2 n` to `seven(): ZZ32 = 7`), so that R-1520 in the api's own component does not stand between the test and R-1597's verdict; the respelled test was seen failing on the base by the old code before its fix's build. Not taken: keeping the juxtaposition and the test red on R-1520.
9. **The compiled refusal test's component renamed to the plain form** (`7035bd5b6f`), as fork X18 gives a compiled refusal test. Not taken: the `XXX`-named component, under which the harness takes a crash of the checker as an expected exception wherever the key is met.
10. **Two readings of which static parameters are operator parameters left as they are**, the checker's `oprParameterTexts` over a `TraitIndex` and walk's over a declaration, each a set of the texts that `NodeUtil.isOpParam` accepts. Not taken: one helper in `NodeUtil` that both read, which would edit D3's checker member and its four callers after the count stage was timed, for a three-line set comprehension over the predicate that already decides.
11. **The count not run again on `a83474f2e2`**: its change is walk's evaluator only, which the count does not run. Not taken: a third count run for the table's name.
12. **NEW-D4-1 and NEW-D4-2 as ledger rows**, home 3, by fork X18. Not taken: `XXX` tests beside the families' homes, which X18 declines.
13. **The text**: two callouts and an entry, no sentence of the team's changed; the Fable read's correction in the trait-parameters callout; no callout at `advanced/overloading.tex:125-130`, named in the entry instead. Not taken: rewriting the team's sentence (the revision form keeps it); a third callout on a restatement that the entry covers.
14. **R-1520 and R-1571 rewritten whole**: each line with its note appended passes the row limit (1,292 and 1,256 characters). Not taken: notes.

## 18. The checks, and why each

- The tests first: they catch the crash (R-1598), the valid importer still refused (R-1599), walk's importer still stopped (R-1597), and walk's method still unheld with no instance (R-1596). Nothing that ran before held an importer of an `opr`-parameterised api on either path, and walk's family held only the forms an instance reaches. The smallest thing: the research's programs as cases of their families.
- `ant testSpecData` beside `ant testSystem`: the new check widens walk's load check, and the specification's examples are the only programs that met run 3's widening of it (judge-gate.1); about two minutes on the final tree.
- `ant testQuick` and `ant testOneLibrary`: the rung edits the checker's Scala and name binding, a phase both paths run (the skill's tests-running part, "When to run a whole suite").
- The stages with the checker's timing: they catch a declaration of the one library that the checker now refuses or reads otherwise, and a slowdown. The smallest thing: one count stage timed on base and change, one distance stage.
- The demos: the rung edits walk and a shared phase; the driver checks each of the 52 demos reaches its end.
- The interpreter's suite on the compiled path: the rung edits the checker and name binding, so a listed program's verdict could move.

## 19. Commands, rules for the skills, questions

Commands worked out:

- A compiled `.test` of `one_library_tests/` run by hand after `ant testOneLibrary`, against the track's jars, with no library compile: `cd ProjectFortress && FORTRESS_LIBRARY=one FORTRESS_CACHES=$PWD/test-caches/fast-onelibrary ../bin/fortress junit one_library_tests/X.test` (section 3's deliberate red run, 2.8 s).
- The count stage profiled by JFR, its table unchanged: `JAVA_TOOL_OPTIONS="-XX:StartFlightRecording:filename=$W/jfr/rec-%p.jfr,settings=profile" explorations/coordinator/tools/checker-count/run.sh ...`, then `jfr view --width 200 hot-methods rec-<pid>.jfr` and `jfr print --events jdk.ExecutionSample rec-<pid>.jfr | grep -E '<the rung's methods>' | sort | uniq -c` (section 8).

Rules for the skills, each with its evidence:

- `junit.sh` with `FORTRESS_LIBRARY=one ONE_JVM=1` and `OneLibraryComponents.test` first can be killed by the cgroup's out-of-memory killer while it compiles `FortressLibrary` when the batch's other agents run JVMs: the first launch's `d4pass` ended `exit=137`, `dmesg` 'Memory cgroup out of memory: Killed process 16093 (java) total-vm:8005968kB, anon-rss:3886396kB'. Where `ant testOneLibrary` runs anyway, its track is the compiled tests' passing run.
- The demo driver's `tennisRanking` writes its second argument, `ProjectFortress/demos/tennis051707`, an untracked file in the tree (`tennisRanking.fss:609`, 'Usage: ... inFile outFile gamesFile'); remove it after the driver, or name an output file under `tmp/` in the driver's `tennisRanking` line.

Questions for the curator: none. Two settled fixes wait for the batch after: NEW-D4-1 (walk's check of an instantiated type's method at load, at each instance's operator) and NEW-D4-2 (an importer's instance judged by the import rule on both paths), each settled by `Specification/basic/trait-parameters.tex:278-284` with review-queue item 698's answer, and `Specification/basic/components/source-code.tex:257-259`.
