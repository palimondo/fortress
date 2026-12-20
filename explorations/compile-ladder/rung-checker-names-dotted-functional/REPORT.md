# Rung G2: names refused by name binding on both paths

problem: R-1511, R-1516, R-1557 (`explorations/fortress-gap-ledger.md:802`, `:804`, `:816`), the dispatch edge-case suite's K3 and K9 (`explorations/reviews/dispatch-edge-suite-2026-12-17.md:162`, `:168`); run 2's G's settled fix (`explorations/compile-ladder/rung-checker-getter-beside-method/REPORT.md`, section 9).
spec: `Specification/advanced/overloading.tex:37-55` ("Principles of Overloading": the two shadowing rules and "must not have a functional method declaration and a dotted method declaration with the same name, either directly or by inheritance"); `Specification/basic/declarations.tex:476-533` (shadowing, "Reach and Scope of Declarations"); `Specification/basic/traits.tex:555`, `:584-591`.
precedent: `ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala:1024-1079` (run 2's G, `checkAccessorsBesideInherited`, a refusal at name binding beside `partitionDecls`); walk's copy of the rule, `interpreter/evaluator/values/OverloadedFunction.java:2587-2599` at the base.
deviation: the call that a dotted method shadows is refused by the type check and by walk's call, not with name binding's own words, since name binding has no types: name binding binds the call to the dotted methods alone, `ExprDisambiguator.scala:713-736`; the rule on a dotted and a functional method of one name refuses only a pair with an inherited member, the narrower reading of fork X29 that keeps the team's `compiler_tests/XXX9c` valid, `ExprDisambiguator.scala:1084-1130`; step 5, what a type provides read once, not taken (section 5), `STypesUtil.scala:2311-2407`.
historical: `ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala`, `ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java`, `ProjectFortress/tests/DottedMethodScopeInheritance.fss` (a case added).

Commits on `wip/rung-checker-names-dotted-functional` from the base `47ec9dd496`: `66d08dc894` (tests first), `3fb6a3d708` (step 2, R-1557), `6b32f9b1b5` (step 3, R-1511), `37f2bfac35` (step 4, R-1516, walk's copy deleted), `9afea5308b` (the checker's second pass), `c7fe70e323` (a field case, later withdrawn), `3f7d8ea903` (a hidden field counted as its accessors), `49a2dd7b5b` and `01aa56927b` (R-1336's two shapes held in the families), `55114c94f4` (fork X29's narrower reading, the final code), and the commit of this report. One launch worked the rung.

## 1. What changed and why

**R-1557, step 2.** The getter rule's reading of what a type inherits (`STypesUtil.exprProvidedMembers`, `ExprDisambiguator.checkAccessorsBesideInherited`) let an own member keep out an inherited one of its name and number of parameters, so a settable field `x: ZZ32`, whose setter takes one parameter, kept out an inherited `x(s: String)`, and the overlap loaded on both paths. Each member is now a `ProvidedMember` with its parameter types where name binding knows them (`STypesUtil.scala:2311-2361`: written, neither varargs nor keyword, naming only traits, objects and static parameters, `knownToNameBinding`; at the instance that the extends clause names, by `StaticTypeReplacer`), and an own member keeps an inherited one out only where the lists are one by `NodeComparator` (`keepsOut`, `sameParameters`). Where either list is not known (a type alias, which expansion has not yet replaced; a declaration with static parameters of its own), their number decides, as before, so the reading never refuses more than the types say. Functional methods join the members, with their self position, for step 4.

**R-1511, step 3.** In a trait's, object's or object expression's body, the scope that `extendWithMethods` makes answered a name's unambiguous names with the body's dotted methods and every declaration outside (the team's `LocalFnEnv.unambiguousFunctionNames`, `compiler/disambiguator/LocalFnEnv.java:51-66`), so the checker chose among the dotted method, a top-level function and another type's functional method, and ran the shadowed function. The body's scope now answers an unqualified identifier that its dotted methods declare with those methods alone (`ExprDisambiguator.scala:713-736`), as `declarations.tex` shadows the others. A call that they do not take is a type error, 'Could not check call to function m - String->String is not applicable to an argument of type ZZ32.'; walk already called the dotted method alone and stops the call, 'Unification error ... m param 1 (x:String) got arg'. The same change makes the compiled path run an object's dotted method where a top-level function of its name also takes the call, where the checker said 'Ambiguous call' (R-1336's two shapes). `extendWithFns`, left without a caller, is deleted.

**R-1516, step 4.** `ExprDisambiguator.checkDottedBesideFunctional` (`:1084-1130`, called at `:165`, `:255`, `:346`) refuses a trait, object or object expression that has a functional and a dotted method of one name where one of the two, or both, is inherited, at the type's name, unless one supertrait provides both (it is refused itself): 'O has a functional method and a dotted method named m, and a trait or object declaration or object expression must not have a functional method declaration and a dotted method declaration with the same name, either directly or by inheritance.' A getter, a setter and a field that declares one are dotted methods: a field unless hidden, or hidden and settable or mutable (as `DesugaringVisitor.java:301-345` makes accessors). Names: identifiers and operators that `NodeUtil.validOp` admits, as walk's check read them. Walk's copy, the first loop of `FunctionalMethodMeets.check`, is deleted with the dotted members that it collected (`OverloadedFunction.java:2499-2626`); `BuildEnvironments` keeps calling the class for the Meet Rule for Functional Methods.

The first code state of step 4 (`37f2bfac35`) refused a pair of one body too, the specification's letter. `ant testQuick` on `3f7d8ea903` turned the team's `compiler_tests/XXX9c` red, 'Saw wrong failure. compile': its key pins the 36 errors of `Compiled9.c.fss`, whose table of named entities (2009, `:14-24`) allows a functional method beside a field and beside a dotted method of one name, and whose `ObjFunctional` (`:77-87`) declares `x(self)` beside the field `x` and `m(self)` beside `m(y: ZZ32)`; the refusal added two errors at `:77:8-19`. Fork X29 lands the narrower reading that keeps a team test valid, so the final code refuses only a pair with an inherited member (`55114c94f4`), and the one-body pair and the field case wait with their probes (section 6). Walk's copy stays deleted, so walk now loads a one-body pair that it refused on the base, as the compiled path does (section 6).

The second pass (P-148) read what the extends entries provide once for both checks, by entry from one memo (`9afea5308b`). 205 lines added, 74 removed, in the three source files.

## 2. The tests

Five walk programs in `ProjectFortress/tests/`, four of them refusals whose keys the gate's step 7 also judges compiled:

- `DottedMethodShadowsRefused` (R-1511, R-1336): a trait's dotted `m(x: String)` beside a top-level `m(x: ZZ32)`; a trait's dotted `k(x: String)` beside another type's functional `k(self)`; an object's dotted `p(x: ZZ32)` beside a top-level `p(x, y)`. Key: walk's words, or the checker's three refusals.
- `DottedAndFunctionalOneNameRefused` (R-1516): an object that inherits the two from two traits. Key: the specification's words, name binding's on both paths.
- `SettableFieldBesideInheritedMethodRefused` (R-1557), new: `object O(var x: ZZ32) extends Q`, `Q` declaring `x(s: String)`. Key: 'Getter/setter declarations should not be overloaded with method declarations.'
- `HiddenFieldBesideFunctionalMethod`, new, a plain program: a hidden field `j` beside an inherited functional `j(self, x)` loads and runs, the boundary of step 4's count of fields.
- `DottedMethodScopeInheritance`, the scope family's home, gains the object case `Os` (R-1336's second shape): `m(n)` inside `Os` runs `Os.m(x: ZZ32)` beside the top-level `m(x: ZZ32)`.

The failing runs on the base's code, each with its echoed line:

    echo "Expected failure: on the base's code under walk, DottedAndFunctionalOneNameRefused is red, 'Refused at load, but did not satisfy load_exception_matches', ...; SettableFieldBesideInheritedMethodRefused is red, 'Missing expected refusal at load', walk printing 5 and s; DottedMethodShadowsRefused passes under walk ...; FAILURES!!! Tests run: 3, Failures: 2."
    explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-checker-names-dotted-functional/h1 <the three .fss and .test>
    . interpret .../SettableFieldBesideInheritedMethodRefused
    5
    s
     Missing expected refusal at load
     Refused at load, but did not satisfy load_exception_matches; expected
    Tests run: 3,  Failures: 2,  Errors: 0

    echo "Expected failure: on the base's code the driver judges each of the three programs FAIL under the one library and under the prelude, since the compiled checker accepts each ...: six FAIL lines, LISTED 6 PASS 0 FAIL 6, EXIT=1."
    explorations/coordinator/tools/suite-compiled/run.sh tmp/rung-checker-names-dotted-functional/list-base.tsv - tmp/.../suite-base tmp/.../suite-base-out
    LISTED	6	PASS 0	FAIL 6	LEAVES 0	GONE 0
    FAIL	one	tests/DottedMethodShadowsRefused.fss	compiled, not refused as its .test names
    FAIL	one	tests/DottedAndFunctionalOneNameRefused.fss	compiled, not refused as its .test names
    FAIL	one	tests/SettableFieldBesideInheritedMethodRefused.fss	compiled, not refused as its .test names
    EXIT=1

The two cases added after the fix was built, seen on the base's code through `old-fortress.sh` (the skill's "Running the old code"):

    echo "Expected failure: on the base's code the compiled checker on the one library accepts DottedMethodShadowsRefused with its object case, exit 0 and no refusal, ...; walk stops the first call, 'Unification error ... param 1 (x:String) got arg', exit non-zero, its alternative met as before."
    FORTRESS_LIBRARY=one old-fortress.sh /home/user/fortress-base42c <tree>/tmp/old-caches compile DottedMethodShadowsRefused.fss
    old compile rc=0
    Unification error: Closure/Constructor for m param 1 (x:String) got arg 3: ZZ32 of type ZZ32
    old walk rc=1

    echo "Expected failure: on the base's code the compiled checker on the one library refuses DottedMethodScopeInheritance with its new case, 'Ambiguous call to function m: ... ZZ32->String; ZZ32->String.', exit non-zero, so the listed program fails the gate's step 7; walk runs it clean, its answer the rule's."
    FORTRESS_LIBRARY=one old-fortress.sh /home/user/fortress-base42c <tree>/tmp/old-caches compile DottedMethodScopeInheritance.fss
        Ambiguous call to function m: of the declarations applicable to an argument of type ZZ32, none is more specific than every other: ZZ32->String; ZZ32->String.
    old compile rc=255

`HiddenFieldBesideFunctionalMethod` passes on the base's code (`old-fortress.sh ... HiddenFieldBesideFunctionalMethod.fss`, rc 0): it holds what the base already did, as the boundary of a refusal that the rung adds.

The passing run, on `55114c94f4`, the final code:

    explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-checker-names-dotted-functional/h11 <the five programs, their .test files, and G's three tests>
    . interpret .../DottedMethodShadowsRefused  OK Saw expected refusal at load
    . interpret .../DottedAndFunctionalOneNameRefused  OK Saw expected refusal at load
    . interpret .../SettableFieldBesideInheritedMethodRefused  OK Saw expected refusal at load
    . interpret .../HiddenFieldBesideFunctionalMethod  OK (time = 572ms)
    OK (8 tests)

Compiled, on the one library (`FORTRESS_LIBRARY=one bin/fortress compile tests/DottedMethodShadowsRefused.fss`), the three refusals:

    tests/DottedMethodShadowsRefused.fss:10:28-30:
        Could not check call to function m
        - String->String is not applicable to an argument of type ZZ32.
    File DottedMethodShadowsRefused.fss has 3 errors.

The interpreter's suite on the compiled path (step 10): after the edit, on `55114c94f4`, the driver over the rung's list (`tmp/rung-checker-names-dotted-functional/list-after.tsv`: the three refusal programs and `HiddenFieldBesideFunctionalMethod` under each library, `DottedMethodScopeInheritance` under the one library, where step 7 lists it):

    explorations/coordinator/tools/suite-compiled/run.sh tmp/rung-checker-names-dotted-functional/list-after.tsv - tmp/rung-checker-names-dotted-functional/suite tmp/rung-checker-names-dotted-functional/suite-out
    LISTED	9	PASS 9	FAIL 0	LEAVES 0	GONE 0
    CANDIDATES	0	JOINS 0
    EXIT=0

`suite-out/verdicts.tsv` gives "refused at compile as its .test names" for each refusal program under both libraries. The four new or changed programs join `explorations/compile-ladder/gate/suite-compiled.tsv` under the one library, in the report's commit: `DottedAndFunctionalOneNameRefused`, `DottedMethodShadowsRefused`, `HiddenFieldBesideFunctionalMethod`, `SettableFieldBesideInheritedMethodRefused`. No listed program leaves.

## 3. Programs run old against new

| program | old | new |
|---|---|---|
| `explorations/compile-ladder/plan-39/probes/static-hyperparameters/ShpShadow.fss` (R-1336), compiled, one library | accepted, prints PASS (the row) | 'Could not check call to function pick - ZZ32->ZZ32 is not applicable to an argument of type (ZZ32, ZZ32, NaturalNumeral[\3,10,100\]).' |
| `explorations/compile-ladder/rung-tests-dispatch-edge-suite/probes/DottedOwnBesideShadowed.fss` (R-1336), compiled | 'Ambiguous call to function m' | compiles, exit 0 |
| `explorations/compile-ladder/rung-walk-load-check-overloads/probes/FieldBesideFunctionalMethod.fss`, walk | refused at load, walk's copy | loads, prints 5, 3 (the narrower reading, section 6) |
| `explorations/reviews/dispatch-edge-suite-2026-12-17/probes/RvDottedAndFunctionalOneBody.fss`, walk | refused at load, 'Invalid overloading of m in T: ... must not have a functional method and a dotted method' | loads, prints dotted, functional (section 6) |
| an object with a hidden field `j` beside its own functional `j(self, x)`, walk | 4 | 4 |
| `compiler_tests/XXX9c.test` (`bin/fortress junit`) | OK | OK on `55114c94f4`; 'Saw wrong failure' on `3f7d8ea903` |

## 4. Where the fix belongs

`explorations/coordinator/map/modules-and-phases.md`, B.4: name binding, `ExprDisambiguator`, which both paths run, where run 2's G put the getter rule (fork X15) and where fork X19 names the dotted and functional methods' refusal ("the dotted and functional methods refused in the disambiguator, which would serve both paths but is G's file in this batch"). The ways the tree offers, for each:

- R-1511: the scope that name binding builds for a type's body (taken); the type checker's choice among a call's overloadings, `Functionals.getCandidatesForFunction`, which would leave walk's tree and the FnRef's overloadings as they are and decide scope in the checker (not taken); `LocalFnEnv.unambiguousFunctionNames` itself, outside the section's files, which `LetFn` shares (not taken: an override in `extendWithMethods`, the one place that builds a type body's scope, changes only that scope).
- R-1516: name binding (taken); the overloading check, compiled path only, with walk's copy kept (not taken: P-180 and the section's step 4); walk's copy alone (the base).
- R-1557: name binding's reading by types where it knows them (taken); the checker's `providedAndOverridden` with the type analyzer, which walk does not run (not taken).

Precedent search: run 2's G added the refusal beside `partitionDecls` at the three sites; step 4 follows it at the same three sites (`:163-165`, `:253-255`, `:344-346`), and the second pass makes the three sites read what the extends entries provide once.

## 5. What a type provides, read once: the step stopped

Step 5 asked that `exprProvidedMembers`, `providedAndOverridden`, `allMethodsNotReplaced` and `Constructor.checkOverrides` read one function for what a declaration overrides and what a type provides, each keeping its signature and types, their copies deleted. It is not small, and I stopped after step 4, as the section allows. The readers differ in what keeps an inherited member out, not only in their types:

| reader | what keeps an inherited member out | types |
|---|---|---|
| `STypesUtil.exprProvidedMembers` (`STypesUtil.scala:2363-2407`), name binding | an own member of its name, self position and parameter types, or number where types are not known | syntax, `NodeComparator` |
| `STypesUtil.providedAndOverridden` (`:1926-2006`), the overloading check and `overriddenNotProvided` | an own member of equal types, or an own `override` at wider types; a conditional extension read under its conditions; per path, memo by type | `TypeSchemaAnalyzer` |
| `STypesUtil.allMethodsNotReplaced` (`:2021-2041`), the code generator's forwarders | any declaration of a type strictly below at equal types, over the flattened methods, not per path | `TypeSchemaAnalyzer`, `analyzer.lteq` on declaring types |
| walk's `Constructor.providedByTrait` and `checkOverrides` (`Constructor.java:703-720`, `:773-797`) | only an own `override` (`overriddenBy`); equal types do not keep a member out | walk's `FType` |
| walk's `OverloadedFunction.FunctionalMethodMeets.providedBy` and `inherited` (`OverloadedFunction.java:2599-2626`, `:2644-2668`) | equal parameter types, or an `override` at wider ones | walk's `FType` |

One function for the five would change what at least one of them answers (the code generator's flattened rule against the per-path rules; walk's override-only rule against equal types), across Scala and Java over three representations of types: a change of behaviour of three paths, each needing tests first, the byte oracle for the code generator, and the suites, which is no consolidation and reaches past the members that the section names (fork X3). What step 2 did is the part that the section's precondition asks ("where step 2 has made the readings agree"): name binding's reading now compares types where it can, as the checker's does. The five places are listed for the batch after (forCurator, a settled fix).

## 6. Fork X29 and the reserved points

- **A team test that the refusal reaches.** `compiler_tests/XXX9c.test` (the team's, 2009, over `compiler_tests/Compiled9.c.fss`) pins `ObjFunctional`'s field `x` beside `x(self)` and dotted `m(y: ZZ32)` beside `m(self)`, one body, as valid. The wider reading (`37f2bfac35` to `3f7d8ea903`) refused both, at `Compiled9.c.fss:77:8-19`: `ant testQuick` there, "Tests run: 1688, Failures: 1" in the compiler track, `XXX9c` 'Saw wrong failure. compile', its diff two added lines 'ObjFunctional has a functional method and a dotted method named m, ...' and '... named x, ...' and 'File Compiled9.c.fss has 38 errors.' for 36. What X29 did: the narrower reading landed (`55114c94f4`), a pair with an inherited member refused, a one-body pair not; no team test changed. The wider reading's sites: `compiler_tests/Compiled9.c.fss:77-87`; the probes `explorations/reviews/dispatch-edge-suite-2026-12-17/probes/RvDottedAndFunctionalOneBody.fss` and `explorations/compile-ladder/rung-walk-load-check-overloads/probes/FieldBesideFunctionalMethod.fss`. R-1516 is rewritten to the one-body half (record.md).
- **Walk's one-body refusal, lost with its copy.** Walk's `FunctionalMethodMeets.check` refused the one-body pair and the field beside a functional method on the base (R-1517's claim, closed by W1); the narrower reading leaves walk's load to load them, as the compiled path does (section 3). The paths agree (P-180); the specification's letter refuses both. The curator's answer to the question decides both paths at once in `checkDottedBesideFunctional`.
- **Declarations of either library that a refusal reaches.** None: the count stage on the final code equals the base's and the last gate's (section 7), and `ant testQuick`, `ant testOneLibrary` and `ant testSystem` compile and load both libraries (section 7).
- **A member that a path counts as provided otherwise after step 5.** Step 5 was not taken; step 2 changed only name binding's reading (section 1).

## 7. The suites, the stages and the checker's time

On `55114c94f4`, the final code, each once, the skill's rule for a change of name binding, a phase that both paths run:

    ant testQuick
        [junit] Tests run: 105, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 154.318 sec
        [junit] Tests run: 69, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 160.024 sec
        [junit] Tests run: 1688, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 564.644 sec
    BUILD SUCCESSFUL
    ant testOneLibrary
        [junit] Tests run: 892, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 1,052.432 sec
    BUILD SUCCESSFUL
    ant testSystem
        [junit] Tests run: 275, Failures: 0 ... 271, Failures: 0 ... 272, Failures: 0 ... 273, Failures: 0
    BUILD SUCCESSFUL

An earlier `ant testQuick`, on `3f7d8ea903` (the wider reading of step 4), ended "Tests run: 1688, Failures: 1" in the compiler track, the team's `compiler_tests/XXX9c` (section 6); the runs above are on the code that followed it. Two runs of `testQuick` and one of the distance stage on `9afea5308b` were stopped when a correction of code followed their start (the hidden field, `3f7d8ea903`); none of their results is cited.

The team demos (the driver of `explorations/compile-ladder/rung-team-demos/REPORT.md`, section 13, saved as `tmp/run-demos.sh`), once after the last edit of code, on `55114c94f4`: `bash tmp/run-demos.sh tmp/rung-checker-names-dotted-functional/demos` printed `demos: 52 run, 52 reached their end`.

The count stage, `explorations/coordinator/tools/checker-count/run.sh`, on `55114c94f4`, the final code: its table equals the last landed gate's, `explorations/compile-ladder/climb-batch-42b/gate/checker-count.txt` (`diff` prints nothing), `#total 0`, `#locations 0`, `#crash none`.

The distance stage, `explorations/coordinator/tools/distance/run.sh`, on `55114c94f4`, against the last gate's table:

    explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-42b/gate/distance.txt tmp/rung-checker-names-dotted-functional/distance-postedit.txt
    DISTANCE SAME   0

`dist-post/errors.tsv` holds its header only, as `explorations/compile-ladder/gate/distance-sites.tsv` does: no site moved.

The checker's time (P-148; the skill's `compiler.md`, "The checker's time"), one session, the machine: nproc 4, `Intel(R) Xeon(R) Processor @ 2.10GHz`, cpu family 6, model 207, cpu MHz 2100.000, booted 2026-12-19 23:45:30, OpenJDK 25, `FORTRESS_THREADS=1`; each run by `time explorations/coordinator/tools/checker-count/run.sh <out> <scratch>`:

| run | tree | load at start | real | user |
|---|---|---|---|---|
| base | `/home/user/fortress-base42c`, `47ec9dd496` | 1.93 | 98.6 s | 148.8 s |
| change | `37f2bfac35`, step 4 | 2.45 | 104.3 s | 155.7 s |
| pass | `9afea5308b`, the second pass | 3.48 | 103.3 s | 152.2 s |
| final | `55114c94f4` | 3.04 | 100.3 s | 162.7 s |

The `base` and `change` tables are equal (`diff` prints nothing), and their `run.txt` files are byte for byte the same once each tree's path is replaced by `TREE` (`cmp` prints nothing; neither holds a path). `pass` and `final` give the same table and the same `run.txt` as `change` and `base`. The second pass started from a JFR profile of the count stage on `37f2bfac35` (`JDK_JAVA_OPTIONS=-XX:StartFlightRecording=...,settings=profile`, read by `jfr print --events jdk.ExecutionSample` and `jfr view hot-methods`): of 6,112 samples, 74 have a frame of `ExprDisambiguator`, 20 of `checkAccessorsBesideInherited`, 15 of `checkDottedBesideFunctional`, 32 of `exprProvidedMembers` (5 in `knownToNameBinding`, 5 in `atInstance`, 7 in `keepsOut`); the top self frames are the generated `Walker.walkCases7$` (10.0 %), `ASTGenHelper.scalaify` (5.6 %) and `walkCases4`, `walkCases5`, `walkCases2`. The gain taken: the two checks read the extends entries' members once, by entry from one memo (`9afea5308b`). The count of `pass` is its proof that the results are the same; `ant testQuick` and `ant testOneLibrary` ran once on the final code, after the pass (section 7's suites). The pass memoises nothing across calls, so step 5 of "The checker's time" asks no audit.

## 8. The drift check's places

The diff adds or widens three decision sites:

1. **The declarations that a call in a type's body reaches** (`extendWithMethods`'s scope). Searched `ProjectFortress/src` for `unambiguousFunctionNames` and the scope builders (`grep -rn 'unambiguousFunctionNames\|new LocalFnEnv' ProjectFortress/src`): `LocalFnEnv` (its own union, which `LetFn` still uses, where a local function cannot share an outer function's name, so the union adds nothing there), `TopLevelEnv`, `DelegatingNameEnv`; walk's scope is its own lexical environment, which already gave the dotted method alone. No other site decides a type body's scope.
2. **Which types may have a dotted and a functional method of one name** (`checkDottedBesideFunctional`). Searched for the rule's words and for checks of a functional beside a dotted method (`grep -rn -i 'dotted method with the same name\|functional method and a dotted\|functional method declaration and a dotted' ProjectFortress/src`): only the new site. Walk's copy is deleted; `OverloadingChecker.scala` reads dotted and functional methods as separate sets and decides nothing of the rule.
3. **What a type inherits, by parameter types** (`exprProvidedMembers`, `keepsOut`). Four other places decide what a type provides (section 5): a finding, not moved, since the move edits `providedAndOverridden` and `allMethodsNotReplaced` (the code generator's, which K2's `CodeGen.java` calls) and walk's `Constructor`, and changes what three of them answer; reported for the batch after.

4. **Which fields declare a getter or a setter** (`checkDottedBesideFunctional`'s count of fields). Searched for the modifiers' reads (`grep -rn 'isHidden' ProjectFortress/src/com/sun/fortress/compiler ProjectFortress/src/com/sun/fortress/scala_src`): the desugarer decides it (`DesugaringVisitor.java:301-345`: a getter unless hidden, a setter where settable or mutable), and the new site follows it; `partitionDecls` and run 2's `checkAccessorsBesideInherited` count every field, hidden ones too (G's decision 7). A finding: a hidden field beside an inherited method of its name is refused on both paths, on the base too (NEW-G2-1, section 12); its move edits G's declarations, outside this section's steps, and is reported for the batch after.

## 9. The specification, and sentences made false

`advanced/overloading.tex:37-55` and `basic/declarations.tex:476-533` give the rules; `traits.tex:555`, `:584-591` the getter rule and "inherits". No sentence of the specification is made false: no `\revision`, `\note` or Appendix I effect says what walk or the compiled path does with a shadowed call, a dotted and a functional method of one name, or a field beside an inherited method (`grep -n -i 'dotted method\|shadow\|getter' Specification/appendices/changes.tex`, and the two chapters). `grep -rn '~1511\|~1516\|~1557\|~1513' Specification --include=*.tex` prints nothing. The specification's own sentence on a one-body pair stands; the narrower reading departs from it for now (section 6).

## 10. Open rows that cite the files edited

`python3 explorations/coordinator/tools/ledger.py find --open --all --cites` each file: `ExprDisambiguator.scala`: R-92, R-147, R-167, R-852, R-50 (shadowing checks of locals and parameters, comprehensions), each at declarations this rung does not edit. `STypesUtil.scala`: R-307, R-1465, R-1539 (Z3's), R-853, R-1306, R-1307, R-1308, R-1492, R-1479 (inference, specificity, the post-check), at lines this rung does not touch. `OverloadedFunction.java`: R-416, R-97, R-384, R-539, R-589, R-697, R-779, R-785, R-787, R-788, R-806, R-893, R-999, R-1044, R-1187, R-1221, R-1270, R-1271, R-1289, R-1503, R-1549, R-1551, R-1558, R-615, R-1016, R-458 and R-611: walk's pair rules, the choice at a call and the Meet Rule for Functional Methods, none about a dotted beside a functional method; W3 holds the load check. Each stays (P-180; fork X3). R-1336 (it cites no edited file) is reached and fixed, and its two shapes are held (record.md).

## 10a. Points to report, in the brief's list

- Each test, failing on the base with its expected failure echoed, and passing after, on each path: section 2.
- Each refusal as made, by file and member, and its words; walk's copy deleted, with its callers: section 1 (R-1511: the type check's 'Could not check call to function m - ...', walk's 'Unification error'; R-1516: `ExprDisambiguator.checkDottedBesideFunctional`, ':... has a functional method and a dotted method named m, and a trait or object declaration ...'; R-1557: `checkAccessorsBesideInherited`'s 'Getter/setter declarations should not be overloaded with method declarations.'); walk's copy deleted from `FunctionalMethodMeets.check`, its callers `BuildEnvironments.java:1140`, `:1155`, `:1511` unchanged.
- The reading of what a type provides: section 5, the step stopped, each reader and why.
- The suites that a change of name binding asks: section 7, each green.
- The count's and the distance's tables, the checker's timing: section 7.
- The drift check's places: section 8.
- Each declaration of either library or team test that a refusal reaches: section 6 (`compiler_tests/XXX9c`, the narrower reading; no library declaration).
- Each open row that cites a file I edited: section 10.

## 11. Decisions

1. **R-1511's refusal is the type check's and walk's call's, name binding's part the binding.** Ways not taken: a refusal with name binding's own words, which needs the argument's type, which name binding does not have; the checker's choice among the FnRef's overloadings, which leaves name binding's tree wrong for walk and for later phases. The key names walk's words or the checker's three refusals (the design's form R).
2. **The scope change in `extendWithMethods`, an anonymous `LocalFnEnv` that overrides `unambiguousFunctionNames` for identifiers.** Ways not taken: `LocalFnEnv` itself (outside the section's files; `LetFn` shares it); operator names too, which would bind an operator that a type's dotted method names, inside the type, to that method alone, a reach no case asked for.
3. **Fork X29's narrower reading for R-1516: a pair with an inherited member refused, a one-body pair not.** Ways not taken: the specification's letter, which turns the team's `XXX9c` red (section 6); the narrower reading with walk's copy kept for one body, which keeps the paths apart (P-180) and the copy that the section deletes; fields left out of the rule, which keeps only `ObjFunctional`'s field case valid and not its `m`.
4. **A field counts as a dotted method where it declares an accessor**, as the desugarer makes them. Ways not taken: every field, as G's getter rule counts them (its decision 7), which refused a hidden field beside a functional method that walk loaded on the base (`3f7d8ea903`); fields left out.
5. **Non-cascading report**: a type is refused where no single supertrait provides both. Way not taken: G's cascade, one error a type below a refused trait.
6. **Parameter types compared by `NodeComparator`, after the supertrait's static arguments are put in, only where every name resolves to a trait or object.** Ways not taken: `equals`, which compares spans; types with aliases compared after a local expansion, which name binding runs before the expansion phase; no fall-back to the count, which refuses an alias-typed redeclaration.
7. **`exprProvidedMembers` answers by extends entry, one memo** (the second pass). Way not taken: two readings a body, the step 4 state.
8. **The section's step 5 not taken** (section 5).
9. **R-1336's shapes held in the two families' homes**, `DottedMethodShadowsRefused` (object `R`) and `DottedMethodScopeInheritance` (object `Os`). Way not taken: no case, which leaves a fixed row with no gated test; a new file, which the families' rule forbids.

## 12. Defects and their homes

- R-1511, a call that a trait's dotted method shadows, run as the top-level function or another type's functional method by the compiled path: home 1, `tests/DottedMethodShadowsRefused`.
- R-1557, a settable field beside an inherited method of another parameter type, loaded on both paths: home 1, `tests/SettableFieldBesideInheritedMethodRefused`.
- R-1516's inherited half, accepted by the checker: home 1, `tests/DottedAndFunctionalOneNameRefused`.
- R-1516's one-body half, and the field beside a functional method of one body, now loaded by both paths: the specification settles it, a team test pins the other answer, the narrower reading by fork X29: home 3, R-1516 rewritten to it (record.md), its probes in its notes, the question the curator's.
- R-1336, an object's dotted method beside a top-level function of its name, compiled: home 1, `tests/DottedMethodShadowsRefused` and `tests/DottedMethodScopeInheritance`.
- The step 4 state that refused a hidden field beside a functional method: fixed in the rung, home 1, `tests/HiddenFieldBesideFunctionalMethod`.
- A hidden field beside an inherited method of its name, refused by the getter rule on both paths, on the base too: the specification settles it valid (a hidden field declares no getter, `traits.tex`, "Abstract Field Declarations"); deferred, outside the section's steps: home 3, NEW-G2-1 (record.md), its reproducer `none`, its command in its notes. Run, under walk, `bin/fortress HiddenFieldBesideInheritedMethod.fss` (`object O(hidden x: ZZ32) extends Q`, `Q` declaring `x(s: String)`), on the rung's code and through `old-fortress.sh` on the base's:

      .../HiddenFieldBesideInheritedMethod.fss:6:17:
          Getter/setter declarations should not be overloaded with method declarations.
      new rc=255 ... old rc=255

  It is no gated `XXX` test, since fork X18 keeps a case that waits in its row with its probe.

## 13. Commands worked out

- A JFR profile of the count stage, counted by frame: `JDK_JAVA_OPTIONS=-XX:StartFlightRecording=filename=F,settings=profile explorations/coordinator/tools/checker-count/run.sh ...`, then `jfr print --events jdk.ExecutionSample --stack-depth 400 F` and an awk over its event blocks, and `jfr view hot-methods F`.
- The diff of a pinned `compile_err_equals` against a compile: compile the program into a private caches folder, then a short Python that unescapes the `.test` value and `difflib`s it with the output, each path replaced.
