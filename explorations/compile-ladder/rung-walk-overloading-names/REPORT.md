# Rung V (`rung-walk-overloading-names`): walk's overloading checks and the names of its native objects

problem: the triage's walk answers (items 356, 466, 469, 539, 579), R-1314 on the curator's list, and run 2's review routing R-1359, R-1358 and R-713 to this rung: `explorations/reviews/review-queue-triage-2026-12-08.md:45-52`, `explorations/coordinator/CLIMB-BATCH-39.md:1187`
spec: `Specification/basic/overloading.tex:80-84` (R-894); `Specification/advanced/overloading.tex:531` "Declarations with Static Parameters" (R-1314, R-713, R-1358); `Specification/basic/conversions-coercions.tex:524` "Coercion Resolution" (R-1359); `Specification/basic/expressions/aggregate.tex:146-148` (item 539); items 466, 469 and 579: none, `grep -rn -i 'ilk' Specification --include=*.tex` prints only the natives' list at `appendices/changes.tex:5064` and `:5081`
precedent: `OverloadedFunction.moreSpecificDeclaration` (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java:3094` at 229ff3c188, R-1359); `FGenericFunction.checkWhere` (`values/FGenericFunction.java:127-152`, R-1314); `GenericMethod.Factory.make` (`values/GenericMethod.java:67-78`, R-1358's `boundsHold`); `LanguageTypes.OBJECTS` (`interpreter/evaluator/types/LanguageTypes.java:29-32`, items 466, 469); `NonPrimitive.fixupArgCount` (`values/NonPrimitive.java:318-337`, item 579); the checker's `checkFancyRule` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:635-646`, R-894)
deviation: R-894's refusal is read only for a top-level generic function beside a generic trait's functional method, and after the three rules, where `checkFancyRule` reads every top-level function first; the plain case stays (NEW-V-1); item 539 and R-1367 not made (not small); `GenericMethodWrittenBoundBrokenWalk` failed on the rung's build before `DottedMethodApplication.java`'s change was built, not on the base build: `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java:981`
historical: `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java`, `values/DottedMethodApplication.java`, `interpreter/evaluator/LHSEvaluator.java`, `interpreter/glue/prim/ObjectPrims.java`, `ProjectFortress/tests/StringTests.fss` (each in `a874948ac`)

One launch worked this rung. Base `229ff3c188`; seeded from `/home/user/fortress-base39c` (`2f1b01c2d1`, whose code equals the base's: `git diff --name-only 2f1b01c2d1 229ff3c188 -- ProjectFortress Library build.xml` prints nothing). The rung's code ends at `d0991fccc6`; later commits hold tests and this record only. Line numbers below are at `d0991fccc6` unless they name another commit.

## 1. What changed, row by row

| row or item | fix, by file and member | commit | test |
|---|---|---|---|
| R-894 | `OverloadedFunction.traitMethodPairValid`, new `topLevelInsideMethod`, `DomainReading.TOP_LEVEL_INSIDE_METHOD` and its `ruleFailure` message (`OverloadedFunction.java:966-1010`, `:1081-1083`) | acbf0480f7 | `tests/GenericInsideTraitMethodRefusedWalk.fss` + `.test` (was `GenericInsideTraitMethodWalk.fss`) |
| R-1314 | `OverloadedFunction.instanceHolding` returns only an instance at which `withinWhere` holds (`:3173-3229`) | ce192a0c22 | `tests/GenericWhereBesideUnboundedWalk.fss` (was `XXXGenericWhereBesideUnboundedWalk.fss`) |
| item 466 | `ObjectPrims.ilk` reads an object through `LanguageTypes.traitName` (`interpreter/glue/prim/ObjectPrims.java:49-67`) | 6ee9b8b1ad | `tests/StringIlkWalk.fss` |
| item 469 | `LanguageTypes.OBJECTS` adds `Ratio` of `FortressLibrary` at `QQ` (`interpreter/evaluator/types/LanguageTypes.java:13-48`) | d93f1b21bf | `tests/RatioReadAtQQWalk.fss` |
| item 579 | `LHSEvaluator.forSubscriptExpr` and new `takesOneIndex` (`interpreter/evaluator/LHSEvaluator.java:43-89`) | f2af80cdfb | `tests/SubscriptAssignTupleIndexWalk.fss` (was `XXXSubscriptAssignTupleIndexWalk.fss`) |
| item 539 | not made: not small (section 5) | 7ccacb5a6a | `tests/XXXRankThreeLiteralOrderWalk.fss`, new |
| R-1359 | `OverloadedFunction.bestMatchWithCoercion`, `mostSpecificThroughOthers` (now three: by candidates, by instances, by a matrix), new `coercedMoreSpecific` (`:2819-2955`) | f4d17ad3ef | `tests/CoercedTieGenericInstanceWalk.fss` |
| R-713 | `OverloadedFunction.excludesAtMeet`, new `boundsMeetNoValue` (`:1359-1440`) | e23ab09e5e | `tests/OverloadTwoBoundsClosedTraitExclusionWalk.fss`, its `.test` deleted |
| R-1358 | `DottedMethodApplication.typeApply` and `genericOverloadsAt`, new `sameDomain` and `boundsHold` (`values/DottedMethodApplication.java:153-266`); new `OverloadedFunction.declaredStrictlyBelow` (`:3065-3071`) | d0991fccc6 | `tests/GenericMethodWrittenBoundsWalk.fss` (was `XXXGenericMethodWrittenBoundsWalk.fss`), `tests/GenericMethodWrittenBoundBrokenWalk.fss` + `.test` |
| R-1367 | not made: not small (section 5) | none | `tests/XXXGenericArmBoolOprWalk.fss` stays |
| R-323 | the row's whole new line (`record.md`) | none | none |

Commit `acbf0480f7`'s message calls `GenericInsideTraitMethodWalk` "a team-era test"; it is the revival's (`c41c3d2b06`, 2026-11-05), and the commit edits the original tree in `OverloadedFunction.java` alone.

**R-894.** Walk's check at load reads a top-level own generic beside a generic trait's functional method as two own generics (`genericPairValid`). Where that reading leaves the pair valid (or does not read it) and the top-level function's declared domain lies strictly inside the method's, the pair is refused: 'Overloading of … fails: the top-level function is more specific than the functional method'. The rule: "It is a static error if any top-level function declaration is more specific than any functional method declaration" (`Specification/basic/overloading.tex:80-81`), "This rule actually applies to declarations in a single component as well" (`basic/components/source-code.tex:264-265`); the checker's `checkFancyRule` refuses the same. Read after the three rules, a pair that breaks the Return Type Rule keeps its message, so `tests/GenericInsideTraitMethodReturnRuleWalk.test` stands (decision 2).

**R-1314.** `instanceHolding` found `f[\T\](x: T) where { T extends A }`'s instance at `T := U` holding `f[\U\](x: U)`'s symbolic domain, since the inference reads no `where` constraint and `FGenericFunction.checkWhere` skips symbolic arguments (`FGenericFunction.java:132`); so each declaration seemed inside the other, the No Duplicates Rule. `withinWhere` now checks each `T extends S` of the function's own clause at the instance's static arguments, a symbolic one by its bounds, as `checkWhere` does for a concrete one. Every reader of `instanceHolding` sees it, the dispatch's `declaredBelow` among them, so `f(Oa)` runs the clause's declaration.

**Items 466 and 469.** Walk's type text already named the four string objects by `String` (`FTraitOrObject.toString`, through `LanguageTypes.traitName`), and its inference read them at `String` (`LanguageTypes.traitOf`); only the ilk named the object. Now the ilk reads through the same table, and `Ratio` joins it at `QQ`, so the inference makes `Cell(q)` a `Cell[\QQ\]`, as the checker types it, and the type text prints `QQ`.

**Item 579.** The read `m[i, j]` passes two arguments to a subscript of one parameter, which `NonPrimitive.fixupArgCount` packs into one tuple; the write passed the value and two indices to `_[_]:=`, whose declaration takes two parameters, the value and the tuple index, and stopped: 'The number of parameters (2) does not match with the number of arguments (3).' `takesOneIndex` reads the arities of the operator's declarations on the receiver: where none takes the value and each index apart (or a varargs) and one takes two, the indices go as one tuple. The library's `Array2` and `Array3` keep their flat forms (`Library/FortressLibrary.fss:2953` and `:3413`, the team's, from `5a68404fdf`), which forward to the one-index form: walk passes the indices flat to them while they exist, and no longer needs them to reach `opr[i:I]:=(v:E)` (read, not run, since removing them edits the library).

**R-1359.** `bestMatchWithCoercion` kept `best` by `Coercions.moreSpecific` on the instances' domains; for `pick(i, b)` the generic's instance at `RR64` and the plain declaration have one domain, so neither was more specific, and `mostSpecificThroughOthers`, by the same comparison, found none: 'Ambiguous coercion'. `coercedMoreSpecific` compares as `moreSpecificDeclaration` does: where one candidate is an own generic and exactly one declared domain lies inside the other (`memoDeclaredBelow`), the inner one; else the instances' domains. The plain one wins; its `CoercedCall` converts `i` and dispatches again, where `bestMatchInternal` picks it too. The numeral's own search below the declaration that fits as is (`OverloadedFunction.java:2797`; `:2728` at 229ff3c188) keeps the comparison of instances, through the old one-argument `mostSpecificThroughOthers`.

**R-713.** The pair reaches `validOnDeclaredDomains`' generic-beside-plain branch, then `domainsExcludeTogether`, whose last step asks `excludesAtMeet(T, Z)`: each bound of `T` alone, `K` and `R[\T\]`, meets `Z`, so it said no. `boundsMeetNoValue` reads the bounds together: a bound with a `comprises` clause, without an ellipsis, whose every listed type excludes `Z` or another bound (`A`, `B` by `Z`'s `excludes`; `C`, an object, by not being an `R`), leaves no value in both. Only for two bounds or more: a single bound's clause is read already by `excludesOther` on ground types.

**R-1358.** The trace, section 4.

## 2. The runs: each test failing on the base, then passing

The failing runs, in one harness call on the base's code (the seeded build, before any edit was built), at 18:30:44 UTC:

    Expected failure: GenericInsideTraitMethodRefusedWalk red: walk loads the pair and runs, no load exception 'is more specific than the functional method'
    Expected failure: GenericWhereBesideUnboundedWalk red: refused at load, 'fails because their parameter lists have the same types'
    Expected failure: StringIlkWalk red: assertion fails, the literal's ilk is FlatString
    Expected failure: RatioReadAtQQWalk red: assertion fails, Cell[\Ratio\] for Cell[\QQ\]
    Expected failure: SubscriptAssignTupleIndexWalk red: c[i, j] := 7 finds no declaration that takes value and pair (wrong number of arguments)
    Expected failure: CoercedTieGenericInstanceWalk red: 'Ambiguous coercion' at pick(i, b)
    Expected failure: OverloadTwoBoundsClosedTraitExclusionWalk red: refused at load, 'fails the Meet Rule'
    Expected failure: GenericMethodWrittenBoundsWalk red: an assertion fails, O.n[\ZZ32\](4) or O3's calls running the other declaration
    Expected failure: GenericArmBoolOprWalk red: an assertion fails, the plain declaration runs for a BoolBox or an OpBox
    Expected failure: XXXRankThreeLiteralOrderWalk green, Saw expected failure: cube[0,0,1] is 5, not 2
    Expected failure: XXXPlainInsideTraitMethodRefusedWalk green, Saw expected failure: walk loads hop(x: Pl) and runs

`explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/rung-walk-overloading-names/h1` on the eleven programs (and the two `.test` files), first line '# harness-one 2026-12-09T18:30:44Z; tree 229ff3c188; … cache empty'; its lines:

    FAIL: J13/0:Cell[\Ratio\] =/= J10/0:Cell[\QQ\]; Cell(q) for q: QQ is a Cell[\QQ\]
    FAIL: J10/0:FlatString =/= J6/0:String; a string literal's ilk is String
    ** bug! The number of parameters (2) does not match with the number of arguments (3).
    … f[\T extends K R[\T\]\](x:T) … fails the Meet Rule: neither is found to be more specific than the other …
    3
     Missing expected refusal at load
    FAIL: a ZZ32: 1 =/= a ZZ32: 2; overloading.tex, section "Overloading Resolution": the bool arm takes a BoolBox
    Ambiguous coercion, args = (0: ZZ32,Box[\RR64\]), applicable with coercion = {coerced pick[\T extends FortressLibrary.Number\](x:T,b:Box[\T\]) …
    FAIL: a ZZ32: 5 =/= a ZZ32: 2; the second horizontal element is on the last index
     OK Saw expected exception
    FAIL: J1/0:b =/= J1/0:a; overloading.tex, section "Declarations with Static Parameters": a ZZ32 breaks B's bound and takes A's
     Saw expected failure: loaded and ran, not refused at load
    Overloading of f[\U\](x:U):FortressLibrary.ZZ32 … and f[\T\](x:T):FortressLibrary.ZZ32 … fails because their parameter lists have the same types
    FAILURES!!!
    Tests run: 11,  Failures: 9,  Errors: 0

Each failed as its line expected. `GenericArmBoolOprWalk`, R-1367's test tried as promoted, was renamed back to `XXXGenericArmBoolOprWalk` when its trace found the fix not small (section 5); the rename is in no commit.

The first `XXX` test added, `XXXRankThreeLiteralOrderWalk`, changed for one run to assert today's order (`cube[0,0,1]` 5, `cube[1,0,0]` 3), then restored:

    Expected failure: XXXRankThreeLiteralOrderWalk changed for one run to assert today's order (5 and 3): the harness reports it red, 'Missing expected failure'-style, since the program now passes
     Missing expected failure
    1) …/XXXRankThreeLiteralOrderWalk(com.sun.fortress.tests.unit_tests.FileTests$InterpreterTest)junit.framework.AssertionFailedError: Expected failure or exception
    Tests run: 1,  Failures: 1,  Errors: 0

`GenericMethodWrittenBoundBrokenWalk`, written after R-1358's trace, failed on the rung's build of `e23ab09e5e` (`build7`), whose `DottedMethodApplication.class` (18:47:52) predates the edit of its source (18:50:20); the build held no change of that path:

    Expected failure: GenericMethodWrittenBoundBrokenWalk red, 'Missing expected refusal at load': the build holds no change of DottedMethodApplication, and walk runs Q.n[\ZZ32\](4)
    Expected failure: XXXGenericWrittenBoundsTopLevelWalk green, Saw expected exception: 'fails because their parameter lists have the same types' at g[\String\]
    . interpret …/GenericMethodWrittenBoundBrokenWalk
    q
     Missing expected refusal at load
    Tests run: 2,  Failures: 1,  Errors: 0

The one library's expected failure, `XXXObjectIlkAtTraitOneLibrary` (NEW-V-4), through `FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh ilk ProjectFortress/one_library_tests ObjectIlkAtTraitOneLibraryLink.test XXXObjectIlkAtTraitOneLibrary.test`:

    Expected failure: ObjectIlkAtTraitOneLibraryLink green (links); XXXObjectIlkAtTraitOneLibrary green, the run fails after REACHED: 'FlatString =/= String'
    . run ProjectFortress/one_library_tests/XXXObjectIlkAtTraitOneLibrary (1399ms) REACHED
    FAIL: J10/0:FlatString =/= J6/0:String; a string literal's ilk is String
    Saw expected failure (Exit code != 0)
    OK (2 tests)

The passing run, the last after the last change of code (`d0991fccc6`), all of the rung's walk tests and the tests it respelled in one call at 19:10:23 UTC (`harness-one.sh <tree>/tmp/rung-walk-overloading-names/h1 …`, 19 programs):

    . interpret GenericInsideTraitMethodRefusedWalk
     OK Saw expected refusal at load
    . interpret GenericMethodWrittenBoundBrokenWalk
     OK Saw expected refusal at load
    … GenericWhereBesideUnboundedWalk, RatioReadAtQQWalk, SubscriptAssignTupleIndexWalk, CoercedTieGenericInstanceWalk, OverloadTwoBoundsClosedTraitExclusionWalk, GenericMethodWrittenBoundsWalk, StringIlkWalk, StringTests, StringPieces, StringMembersPromisedWalk, ExportAlignedMembersWalk, FlatTowerRungF: OK (time = …)
    OK (19 tests)

The whole track, `ant testSystem`, on `d0991fccc6` (the code since): `BUILD SUCCESSFUL`, `Total time: 6 minutes 49 seconds`; its four shards `Tests run: 255`, `249`, `242`, `237`, each `Failures: 0, Errors: 0` (983 in all).

Between the fixes, each fix's test ran passing beside the tests of its neighbourhood, one call each: R-894 with the generic-beside-method tests, 'OK (7 tests)'; R-1314 with the 20 `where` and duplicate tests, 'OK (20 tests)'; items 466 and 469 with 24 tests that name a string object or `Ratio`, where five failed on their ilk lines (section 6) and passed respelled, 'OK (3 tests)' at the end; item 579 with 40 tests that write a subscript, 'OK (40 tests)'; R-1359 with 25 coercion files, 'OK (22 tests)'; R-713 with 71 exclusion, meet and comprises files, 'OK (48 tests)'; R-1358 with 36 generic-method files, 'OK (31 tests)'.

## 3. Where each fix belongs, and the precedent

`explorations/coordinator/map/spec-to-implementation.md` and the skill's `interpreter.md` ("Where a fix of walk belongs") put walk's overloading checks at load and its dispatch in `values/OverloadedFunction.java`, its dotted calls in `values/DottedMethodApplication.java`, its assignments in `LHSEvaluator.java`, and its natives in `glue/prim/`. No desugaring phase is involved: each fix is walk-only, and the compiled path is untouched.

- R-894: the place is the one reading of a generic beside a generic trait's method, `traitMethodPairValid`, which the brief names; the precedent is the checker's `checkFancyRule` (`OverloadingChecker.scala:635-646`), `oracle.lteq` of each declared function against each functional method. Ways: the rule read first, for every pair it reaches; read after the three rules (taken); read for every top-level function and functional method in the pair check, plain ones included (not taken, decision 1).
- R-1314: `genericPairValid`'s two `instanceHolding` calls, which the brief names, or `instanceHolding` itself (taken, decision 3). Precedent: `FGenericFunction.checkWhere`, the same reading at a concrete instance.
- Items 466 and 469: `ObjectPrims.ilk`, with `LanguageTypes`' table as the one place that says which library objects stand for a trait, as `FTraitOrObject.toString` already reads it (`types/FTraitOrObject.java:189-197`). One other site reads an object's name for the ilk: none (`grep -rn "ilk(" ProjectFortress/src/com/sun/fortress/interpreter` prints only `ObjectPrims`).
- Item 579: `LHSEvaluator.forSubscriptExpr`, the brief's site. Ways: always nest two or more indices (breaks `Array2`'s flat form while it exists); try the flat call and retry nested on failure (an error inside the body would retry); read the declarations' arities (taken, decision 6). Precedent: the read's `fixupArgCount`, which packs only for a one-parameter function.
- R-1359: the brief's two members. Precedent: `moreSpecificDeclaration` (`OverloadedFunction.java:3094` at 229ff3c188), whose shape `coercedMoreSpecific` copies, and `memoDeclaredBelow`, which it reuses. The same comparison of instances has one more site, the numeral's search (`:2797`), left as it is (decision 7).
- R-713: `excludesAtMeet`'s static-parameter branch, the one step where `domainsExcludeTogether` meets a type parameter at the meet. Precedent: `FType.excludesOther`'s reading of transitive `comprises` clauses for ground types (`types/FType.java:283-299`), and the checker's `TypeSchemaAnalyzer.meetEmptyWithBounds` (P-157).
- R-1358: `genericOverloadsAt` and `typeApply`'s one-declaration branch, where the trace leads (section 4). Precedent: `GenericMethod.Factory.make` for the environment a bound is read in, and `methodDeclaredBelow` for a method's declared domain.

## 4. R-1358's trace

Program (the rung's `tmp/`, not committed): `trait A` with `n[\T extends Object\](x: T): String = "a"`, `trait B extends A` with `n[\T extends String\](x: T): String = "b"`, `object O extends B`, `object O3 extends { Other, B }`, and `trait Q1` with only `n[\T extends String\](x: T): String = "q"`, `object Q extends Q1`. Run on the rung's build before the fix (`bin/fortress WrittenBoundsTrace.fss`, private caches):

    O.n[String](s)   a
    O.n[ZZ32](4)     a
    O3.n[ZZ32](4)    a
    O3.n[String](s)  a
    O.n(s) inferred  b
    O.n(4) inferred  a
    Q.n[ZZ32](4)     q

The member: `DottedMethodApplication.typeApply` (`DottedMethodApplication.java:149-169` at 229ff3c188) sends a call with written static arguments on an overloaded method to `genericOverloadsAt` (`:183-205`), which admits every generic method whose static parameters take the arguments in number and kind (`OverloadedFunction.compatible`, `OverloadedFunction.java:3238-3251`), reads no bound, and blesses an `OverloadedMethod` of the instances; at `[\String\]` both instances have the domain `(String)`, so the dispatch's comparison of the instances (`moreSpecificDeclaration`, neither an own generic) finds no order and the first in the overload order runs, A's here. On a single method (`_cl instanceof MethodInstance`, `:157-165`), `GenericMethod.typeApply` makes the instance at any arguments: `Q.n[\ZZ32\](4)` runs. The fix was small: `boundsHold` reads each type parameter's bounds in an environment binding the written arguments, as the instance factory binds them; `genericOverloadsAt` leaves out a method whose bound fails, and of two instances equal in domain keeps the one whose declaration lies strictly inside the other's (`declaredStrictlyBelow`, through `methodDeclaredBelow`); the single branch refuses, 'No matches for instantiation of method … a bound is not met'. After it, `GenericMethodWrittenBoundsWalk` passes all four calls.

The same at a top-level call (the instance factory `OverloadedFunction.Factory.make`, `OverloadedFunction.java:3187-3228` at 229ff3c188) is a refusal, not a choice: `g[\String\]("s")` beside `g[\T extends Object\](x: T)` and `g[\T extends String\](x: T)` stops, '… fails because their parameter lists have the same types' (probe `WrittenBoundsTopLevel.fss`). It is outside R-1358's row and member: NEW-V-2, `tests/XXXGenericWrittenBoundsTopLevelWalk.fss`.

## 5. Rows not small

**Item 539.** The fix the brief gives, all extents and indices in reverse at every rank in `LHSEvaluator.libraryArrayAt` and `IndexedArrayWrapper` (which swaps the first two indices on every `put` and `get`, `interpreter/glue/IndexedArrayWrapper.java:49-87`, a file the brief does not name), reaches past them. The team's library prints an `Array3` with index 1 horizontal: `row(i, k)` writes `self[b0+i, b1+j, b2+k]` for `j` along the row, `plane(k)` the rows by `i`, and `;;` between planes by `k` (`Library/FortressLibrary.fss:3368-3392`). The team's tests declare their rank-3 literals at that layout: `tests/array3test.fss:15-22`, `c: ZZ32[3,4,2]` for three rows of four in two planes, its bounds `(0,0,0)#(3,4,2)` and its `asString` asserted; `tests/arrayTest2.fss:17-24`, `a: ZZ32[2,3,4]` for two rows of three in four planes, then `a[0,2,0]` read; `tests/BadBounds.fss:36-40`, `c: ZZ32[3,4,2]`. With the horizontal elements on the last index, those literals have extents `[2,3,4]`, `[4,2,3]` and `[2,3,4]`, and their assertions and reads fail (read, not run with a fix). The triage's ground is `aggregate.tex:146-148`, "The horizontal dimension of an array is the last dimension mentioned in the array index", with the example at rank 2 only (`Expr.Array.a`); the specification's rank-3 example is symmetric (`SpecData/examples/basic/Expr.Array.f.fss`). The order is asserted by `XXXRankThreeLiteralOrderWalk`; row NEW-V-3. An ask for the curator (forCurator).

**R-1367.** Traced with a program of its own (`BoolOprTrace.fss`): `onlyB(BoolBox[\true\]())` for `onlyB[\bool b\](x: BoolBox[\b\])`, alone, stops:

    Unification error: …BoolOprTrace.fss:17:20-29:
    Cannot unify BoolBox[\true\](class com.sun.fortress.interpreter.evaluator.types.FTypeObjectInstance)
      with BoolBox[\b\](class com.sun.fortress.nodes.TraitType) abm=()

So beside a plain declaration the generic arm is never a candidate (`bestMatchInternal`'s `inferByUnification` throws, `continue`), and the plain one runs. The cause is in the unifier's type classes: `FTraitOrObject.unifyNonVarGeneric` handles a `TypeArg` and a `nat` argument only, and calls `bug` for any other (`interpreter/evaluator/types/FTraitOrObject.java:303-310`), and `FTypeOpr.unifyStaticArg` is "Unimplemented" (`types/FTypeOpr.java:61-66`). The fix reaches past `OverloadedFunction`, the row's file: binding a `bool` and an `opr` parameter in the bounding map. Its whole new line is in `record.md`; its home stays PLAN's walk line, its test `XXXGenericArmBoolOprWalk`.

## 6. Lines of tests whose asserted value changed

Team lines (`git cat-file -e a874948ac:ProjectFortress/tests/StringTests.fss` holds), all in `tests/StringTests.fss`:

- `:82` `assert(hello.ilkName, "FlatString")` became `assert(hello.ilkName, "String")`.
- `:84` `assert(hw.ilkName, "CatString")` became `assert(hw.ilkName, "String")`.
- `:97` `assert(subC.ilkName, "SubString", subC, " is not a SubString")` became `kind = typecase subC of SubString => "SubString" else => subC.ilkName end` (four lines) and `assert(kind, "SubString", subC, " is not a SubString")`: the value it checks, that the piece is a `SubString`, is kept.

The revival's lines:

- `tests/StringPieces.fss` (5 lines), `tests/StringMembersPromisedWalk.fss` (7 lines) and `tests/ExportAlignedMembersWalk.fss` (1 line): each `X.ilkName` asserted equal to `"CatString"`, `"SubString"`, `"FlatString"` or `"EmptyString"` became `pieceKind(X)`, a `typecase` helper declared in each file; each asserted value is kept.
- `tests/FlatTowerRungF.fss:59`, `:61`, `:63`, `:65`, `:67`, `:117`, `:125`, `:135`, `:136`, `:137`: `"… : Ratio"` became `"… : QQ"`.
- `tests/OverloadTwoBoundsClosedTraitExclusionWalk.fss`: its `.test`, `load_exception_contains=fails the Meet Rule`, is deleted; the program's comment line states the rules' answer, and it asserts `f(B)` beside `f(A)` and `f(C)`.
- `tests/GenericInsideTraitMethodWalk.fss` (load and dispatch asserted) became `tests/GenericInsideTraitMethodRefusedWalk.fss` with `load_exception_contains=is more specific than the functional method`.

## 7. The ladder programs, and other programs run

The fourteen ladder programs whose top-level declarations stand beside the library's functional methods, in one call, after every fix (`d0991fccc6`), the one library's fourteen jars filled first in the worktree (`FORTRESS_LIBRARY=one ONE_JVM=1 … junit.sh onelib ProjectFortress/one_library_tests OneLibraryComponents.test`, 'OK (14 tests)'):

    explorations/compile-ladder/plan-38/probes/ladder.sh . V05Times V06DivArr V07DivScalar V08Greater V09Sqrt V10Exp V11Log V15TransposeOp V16TransposeOp3 V15bTransposeOpApi V16bTransposeOp3Api V23Batched V24PlusPlanes W04Forward
    V05Times walk=0 compile=0 run=0 same=yes stage=passes
    …
    V16bTransposeOp3Api walk=0 compile=0 run=0 same=yes stage=passes
    V23Batched walk=0 compile=255 run=- same=- stage=checker
            Could not check call to function plane
    V24PlusPlanes walk=0 compile=0 run=0 same=yes stage=passes
    W04Forward walk=0 compile=0 run=0 same=yes stage=passes

All fourteen load and run under walk; thirteen pass compiled and `V23Batched` stops at the checker, as on the base (`compile-ladder/plan-39/probes/ladder-after-run-2.md`, section 5). Walk checks a program's declarations against the library's only when it analyses the library (R-342), and `ladder.sh` runs each program on the tree's caches, so the same fourteen also ran each with an empty private caches folder (`FORTRESS_CACHES=<empty> bin/fortress P.fss`, the rung's `coldwalk.sh`), after R-894's fix (`acbf0480f7`) and again on `d0991fccc6`: each `walk-cold=0`. None is refused at load.

Other programs, each on the rung's code, under `timeout -k 5 120`: `PlainInsideMethod.fss` (a plain function beside a plain functional method; prints 2 and 1: NEW-V-1); `HeaderBoundBesideUnbounded.fss` (a header bound beside an unbounded generic loads and runs, 1 and 3: the header form R-1314 matches); `WrittenBoundsTrace.fss` and `WrittenBoundsTopLevel.fss` (section 4); `BoolOprTrace.fss` (section 5); R-323's three programs (`record.md`, R-323's line): the field reader 'Attempt to find type of uninitialized variable: thunk (IntLiteralExpr @…:8:15 … _text="5")', the immutable control 'Holder.f = 5', the typed top-level reader 'Failed to find any matching overload, args = (thunk (IntLiteralExpr …'.

Compiled, under `FORTRESS_LIBRARY=one` (`bin/fortress compile` then `run`, the rung's `compiled.sh`), for the other path of each new row: `XXXPlainInsideTraitMethodRefusedWalk` refused, 'Overload violation: the declaration of top-level function hop … is more specific than the declaration of the functional method hop'; `XXXGenericWrittenBoundsTopLevelWalk` 'java.util.zip.ZipException: duplicate entry: XXXGenericWrittenBoundsTopLevelWalk?$g…' (R-537's kind); `XXXRankThreeLiteralOrderWalk` 'Can't compile ArrayElements'; `StringIlkWalk` 'FAIL: J10/0:FlatString =/= J6/0:String'; `RatioReadAtQQWalk` 'FAIL: J5/0:Ratio =/= J2/0:QQ; the ilk of a QQ' (its `Cell(q)` line passed). The last two are NEW-V-4.

`fortress typecheck` under `FORTRESS_LIBRARY=one` on the plain tests that assert an overloading's validity: `CoercedTieGenericInstanceWalk`, `OverloadTwoBoundsClosedTraitExclusionWalk`, `GenericMethodWrittenBoundsWalk` and `SubscriptAssignTupleIndexWalk` exit 0; `GenericWhereBesideUnboundedWalk` exits 255, 'There are multiple declarations of f with the same parameter type: T', R-871's refusal, the checker's half, rung O's. Read against the specification: a `where` condition on a function's own static parameters bounds them (P-151), so the first declaration's declared domain is `A`, strictly inside the second's (P-45, `advanced/overloading.tex`, "Declarations with Static Parameters"); the test pins a valid pair.

## 8. The stages, and the compiled suite

None, as the brief says: every path the rung adds or changes (`git diff --name-only 229ff3c188` and `git status --short`) is under `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/`, `ProjectFortress/src/com/sun/fortress/interpreter/glue/`, `ProjectFortress/tests/`, `ProjectFortress/one_library_tests/` or `explorations/`:

- `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java`
- `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/DottedMethodApplication.java`
- `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/LHSEvaluator.java`
- `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/types/LanguageTypes.java`
- `ProjectFortress/src/com/sun/fortress/interpreter/glue/prim/ObjectPrims.java`
- the tests of section 1 and 6, and `ProjectFortress/one_library_tests/XXXObjectIlkAtTraitOneLibrary.fss`, `.test`, `ObjectIlkAtTraitOneLibraryLink.test`
- `explorations/compile-ladder/gate/suite-compiled.tsv` (two lines renamed, kept in sorted order: `tests/SubscriptAssignTupleIndexWalk.fss` and `tests/GenericMethodWrittenBoundsWalk.fss`, both `one`), and this folder.

No code file beyond those the brief names; test files beyond them: `StringPieces`, `StringMembersPromisedWalk`, `ExportAlignedMembersWalk`, `FlatTowerRungF` (section 6) and the one library's pair. The change is not on the compiled path, so the compiled suite was not run (step 10); the two renamed lines' programs compiled and printed PASS before as their `XXX` names (`227259bb9d`'s message, and P-45's declaration on the compiled path, R-1358's notes).

## 9. Sentences of the specification made false

`grep -rn '~894\b\|~1314\b\|~323\b\|~1359\b\|~1358\b\|~713\b' Specification --include=*.tex` prints two lines, both R-713's, and both are made false:

- `Specification/appendices/changes.tex:3245-3247`: "and \VAR{C} extends \VAR{Z} but not \VAR{R}, which the interpreter refuses at load as failing the Meet Rule (row~713 of the revival's gap ledger)." The words that make it true: "and \VAR{C} extends \VAR{Z} but not \VAR{R}, which the interpreter loads and runs too, reading the bounds of \VAR{T} together through the \KWD{comprises} clause of \VAR{K}."
- `Specification/appendices/changes.tex:6906-6908`: "leaves the meet empty, as for row~713's pair, which the interpreter refuses at load; it reads no bound…" The words: "leaves the meet empty, as for row~713's pair, which the interpreter loads too; it reads no bound…"

No other sentence names the rows. The rule of R-894 (`basic/overloading.tex:80-84`, `basic/components/source-code.tex:264-265`) now holds under walk for a generic top-level function and stays a rule the plain case breaks; no Appendix I sentence says walk loads it. `appendices/changes.tex:3259-3261` (the interpreter refuses a pair excluding only together where one has a `where` clause, row 787) stays true: `domainsExcludeTogether` still reads no clause, and `XXXGenericPairWhereExcludesTogetherWalk` stays an expected failure. No specification sentence names walk's ilk, `Ratio` or the pair write.

## 10. Points to report

- Each row's fix by file and member: section 1.
- Each test failing on the base and passing after, each expected failure promoted: section 2; promoted `XXXGenericWhereBesideUnboundedWalk` → `GenericWhereBesideUnboundedWalk`, `XXXSubscriptAssignTupleIndexWalk` → `SubscriptAssignTupleIndexWalk`, `XXXGenericMethodWrittenBoundsWalk` → `GenericMethodWrittenBoundsWalk`; `GenericInsideTraitMethodWalk` → `GenericInsideTraitMethodRefusedWalk` (a refusal test now).
- Rows not small: item 539 and R-1367 (section 5), with R-1367's whole new line and NEW-V-3 in `record.md`.
- Test lines whose asserted value or pinned message changed, team lines respelled: section 6 (`StringTests.fss:82`, `:84`, `:97`, the team's; the revival's in four files; the deleted `.test` of `OverloadTwoBoundsClosedTraitExclusionWalk`).
- The ladder programs after R-894's fix: all fourteen load and run under walk, cold and warm (section 7).
- R-1358's trace: `DottedMethodApplication.genericOverloadsAt` and `typeApply`'s single branch; the fix was small (section 4).
- Sentences of the specification made false: section 9, `appendices/changes.tex:3245-3247` and `:6906-6908`.
- Open rows that cite an edited file beyond the section's: section 12.
- Files edited, for STAGE_BLIND: section 8; no code file beyond those named, four test files beyond them.

## 11. Decisions

1. **R-894 refused for a generic top-level function only.** Taken: the rule in `traitMethodPairValid`, the member the brief names, for a top-level own generic beside a generic trait's functional method. Not taken: the rule for every top-level function and functional method in the pair check, plain ones included, which the specification's sentence covers but which reaches past the named member (fork X3); the plain case is recorded (NEW-V-1, `XXXPlainInsideTraitMethodRefusedWalk`). Evidence: `PlainInsideMethod.fss` loads and prints 2.
2. **R-894's rule read after the three rules.** Taken: a pair that breaks the Return Type Rule, the No Duplicates Rule or the Meet Rule keeps that rule's message, and the new refusal applies where the reading leaves the pair valid or does not read it. Not taken: the new rule first, which changed `GenericInsideTraitMethodReturnRuleWalk`'s pinned message (measured: 'Refused at load, but did not satisfy load_exception_contains; expected fails the Return Type Rule', in the first build). Both refuse the same programs.
3. **R-1314 read in `instanceHolding`.** Taken: every reader of `instanceHolding` reads the clause, the dispatch's `declaredBelow` among them. Not taken: the clause in `genericPairValid`'s two calls only, the brief's site, which would load the pair but leave `f(Oa)` to the dispatch, which compares the declared domains through `instanceHolding` too (read in the code: `moreSpecificDeclaration` → `memoDeclaredBelow` → `declaredBelow` → `instanceHolding`). Evidence: the 20 `where` and duplicate tests pass.
4. **Item 466 through `LanguageTypes`, all four string objects.** Taken: the brief's reading, `CatString`'s ilk at `String` too, and the revival's tests that told pieces by their ilk respelled with a `typecase`, each value kept. Not taken: `FlatString` alone, the triage's words, which would leave a `CatString`'s ilk differing from its type text; asserting `"String"` in those tests, which would drop what they check.
5. **Item 469 in the table, not in the ilk alone.** Taken: `Ratio` in `LanguageTypes.OBJECTS`, so the inference, the type text and the ilk read it at `QQ`, as the triage's ground (`Cell[\QQ\]`) asks. Not taken: the ilk alone, which leaves `Cell(q)` a `Cell[\Ratio\]`.
6. **Item 579 by the declarations' arities.** Taken: nest where no declaration takes the indices apart and one takes one index. Not taken: always nest (breaks the library's flat `Array2` and `Array3` forms while they exist); flat first, nested on failure (an error in the body would be retried).
7. **R-1359's comparison only where coercion makes the call applicable.** Taken: `coercedMoreSpecific` in `bestMatchWithCoercion` and its `mostSpecificThroughOthers`. Not taken: the numeral's search below the declaration that fits as is (`OverloadedFunction.java:2797`), which compares instances below one domain and is not the row's site.
8. **R-713 for two bounds or more.** Taken: `boundsMeetNoValue` where a static parameter has at least two bounds. Not taken: reading `comprises` clauses in `excludesAtMeet`'s two-trait branch, whose comment says no clause is read there and which reaches every pair. A single bound's clause is read already by `excludesOther` on ground types.
9. **R-1358's single declaration refused.** Taken: `typeApply`'s single branch refuses a written argument that breaks the one declaration's bound, as the checker does ('No such method Q.n.', the row), with its refusal test. Not taken: leaving it, which the row's notes name as part of the defect. The top-level call's same defect left to NEW-V-2 (another member).
10. **The ladder after every fix.** Taken: one `ladder.sh` call on the final code, with each program also run cold after R-894's fix and on the final code. Not taken: `ladder.sh` right after R-894's fix only, whose walk runs reuse the caches after the first program (R-342), and whose compiled half needed the one library's jars, which every later build emptied.
11. **The broken bound's failing run on the rung's build.** Taken: through the harness, on a build whose `DottedMethodApplication.class` predates the edit. Not taken: the base build, where the brief allows only `old-fortress.sh`, which runs no harness.
12. **NEW-V-4 recorded with an expected failure in `one_library_tests`.** Taken: home 2, P-167's rule settles it. Not taken: a ledger row alone.

## 12. Open rows citing the files edited (P-180; fork X3)

`python3 explorations/coordinator/tools/ledger.py find --open --all --cites FILE` for each file. Each stays: each is a defect of its own, none in this rung's section, and X3 fixes no row beyond the section's.

- `OverloadedFunction.java`: R-416 (instantiation exclusion), R-97 (design limit), R-384 (stringified self argument), R-539 (the POPL 2019 set), R-589 (several minimal supertypes), R-697 (object types read as excluding), R-779 (generic functional methods one inside the other), R-785 (more specific without a return type), R-787 (`domainsExcludeTogether` reads no `where`), R-788, R-806, R-893, R-999, R-1044, R-1221, R-1270, R-1271, R-1289, R-786 (the checker's), R-1016 (design limit), R-458 (library), R-611 (symbolic operators), R-1367 (not small, section 5), R-1187 and R-615 (positive rows, no defect); R-1359, R-1314 and R-713 close.
- `LHSEvaluator.java`: R-1318 (a tuple assignment's numerals, `Evaluator.forAssignment`, rung T's file), R-104 (a runtime-sized literal type).
- `LanguageTypes.java`: R-272 (positive).
- `DottedMethodApplication.java`, `ObjectPrims.java`: none.

## 13. Defects and their homes

- R-894, R-1314, R-1359, R-713, R-1358, items 466, 469 and 579's walk half: home 1, each by its plain test (section 1).
- NEW-V-1, a plain top-level function more specific than a functional method: home 2, `XXXPlainInsideTraitMethodRefusedWalk` (the specification's rule), with a row.
- NEW-V-2, a top-level call's written static argument's bounds: home 2, `XXXGenericWrittenBoundsTopLevelWalk` (P-45, F-433), with a row.
- NEW-V-3, item 539's order: home 2, `XXXRankThreeLiteralOrderWalk` (the triage's answer), with a row; the ask in forCurator.
- NEW-V-4, the compiled ilk under the one library: home 2, `one_library_tests/XXXObjectIlkAtTraitOneLibrary` (P-167), with a row.
- R-1367: stays home 2, `XXXGenericArmBoolOprWalk`, its line rewritten with the trace.
- R-323: stays home 3, a row with no reproducer, its line rewritten.

## 14. Commands worked out

- Cold walk loads of chosen ladder programs: for each, an empty folder as `FORTRESS_CACHES` for one `bin/fortress P.fss` from a copy of the ladder's folder (`coldwalk.sh` in the rung's `tmp/`).
- Walk tests on the compiled path one at a time: `FORTRESS_LIBRARY=one bin/fortress compile P.fss` then `bin/fortress run P` in a copy of the test (`compiled.sh`).
