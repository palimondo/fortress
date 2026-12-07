# Climb batch 38, rung W: walk's load check of generic methods

- problem: four expected failures of walk's load check of generic methods, the second item of the list for the batch after since climb batch 36 (R-780, R-1139, R-1133, R-1134): `explorations/reviews/batch-36-review.md:410`
- spec: none in `Specification/basic` beyond the redeclaration of a method (`Specification/basic/traits.tex:424`, "Method Declarations"; `grep -n "Meet Rule\|No Duplicates" Specification/basic/*.tex` prints nothing); the rules are `Specification/advanced/overloading.tex:531` ("Declarations with Static Parameters") and `:417-430` ("The Meet Rule for Dotted Methods")
- precedent: two own generic functions read on their declared domains (`genericPairValid` and `genericMeetCovered`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java:1089` and `:1457` on the base, `:1089` and `:1470` on the branch); a method's parameters without `self` (`MethodClosure.adjustParameterList`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/MethodClosure.java:56`)
- deviation: the pair is read where the object's `Constructor` is made, for a generic object at its first instance, not when the trait is loaded (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Constructor.java:388`); `domainsExcludeTogether` does not read generic methods (`OverloadedFunction.java:1211`); the key's symbolic instantiation stays in the object's environment (`Constructor.java:216`); a plain method, or a generic beside a plain one, is still compared without its receiver (`OverloadedFunction.java:798-800`)
- historical: `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/GenericMethod.java:219`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java:1132`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Constructor.java:956`, `Specification/appendices/changes.tex:3157`

One launch worked this rung. The worktree was seeded by `seed-worktree.sh` from `/home/user/fortress-base38` (exit 0, 4 s) and the branch pushed. Commits on `wip/rung-walk-generic-method-load` from da7e3d7eb:

    fb556b23c Walk: two nested generic functional methods of a generic trait read on their declared domains (R-780)
    8fa7cfed3 Walk: an inherited pair of generic dotted methods with nothing at their meet refused at load (R-1139)
    14d0140dd Walk: generic dotted methods whose overlap a third covers load (R-1133)
    a1f557042 Walk: a generic method's key writes each bound's names with their apis (R-1134)
    126bf3d44 Tests: R-1134's helper answers the api's Foo, so the checker accepts its calls
    4f5f8af9a Tests: five walk tests respelled to what the specification and the checker allow
    7e57ef192 Tests: XXXGenericMethodSameBoundsDuplicateWalk, two generic dotted methods of one key and one domain (NEW-W-1)
    1e977f748 Appendix I: the clauses of rows 780, 1133 and 1134 taken out of their effects
    b5cedf461 Tests: XXXGenericFunctionalMethodsExcludingWalk promoted, its row fixed by R-780's fix (R-1123)
    0f96b533f Tests: GenericMethodObjectWiderBoundNoMeetWalk, an object's wider generic method beside an inherited one refused at load
    986dc0d27 Tests: XXXGenericTraitMethodsReturnRuleAtLoadWalk, a generic trait's methods checked only in an object's instance (NEW-W-2)

The last change of code is a1f557042; every commit after it changes tests, the test library or the specification.

## 1. What changed and why

**R-780 (fb556b23c).** An object holds a trait's two generic functional methods `which[\T extends Shape\](self, x: T)` and `which[\U extends Round\](self, x: U)` as two symbolic instances in one overloaded method (`Constructor.java:388`). The load check reads such a pair in `methodPairValid`, which asks walk's inference whether an instance of one holds the other's declared domain (`methodInstanceHolding`). A method's declared domain, and the arguments that a call of it passes, hold no `self` (`MethodClosure.adjustParameterList`); the generic method's parameters, as the inference reads them, held it (`GenericMethod.getParams`). The inference matched the untyped `self` against the first type and threw: a run with a debug print in `methodInstanceHolding` showed `ts=[T@...:15:1-37] ex=...GenericTraitFunctionalMethodsNestedWalk.fss:11:7-10` for both. By reading, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/EvaluatorBase.java:1053-1056` raises 'Parameter needs type for generic resolution' there. So the pair was not read, and the parameter check refused it. `GenericMethod.getParams` (`GenericMethod.java:213-222`) now leaves out a functional method's `self`, as its instances' parameters do. The same inference serves a call: `FunctionalMethod.getApplicableClosure` asks the object's overloaded method, which infers each symbolic instance from the call's arguments, `self` removed (`OverloadedFunction.bestMatchInternal`, `genericOf`). So the fix makes the load check read the pair and the call choose among the two. It also fixes R-1123, whose call failed there (section 6).

**R-1139 (8fa7cfed3).** `object Both extends { Ta, Tb }` inherits `tb[\U extends Number\](y: U)` from `Ta` and `tb[\U extends ZZ32\](y: U)` from `Tb`. `methodPairValid` compared the two without their receivers, found `Tb`'s inside `Ta`'s, and read the pair as valid by the Return Type Rule. The Meet Rule for Dotted Methods reads a dotted method with the trait that provides it (`Specification/advanced/overloading.tex:417-430`): neither `(Ta, U extends Number)` nor `(Tb, U extends ZZ32)` is below the other. `methodPairValid` (`OverloadedFunction.java:1132-1157`) now reads each symbolic instance with its receiver, the type that declares it (`MethodClosure.getDefiner`): one declared domain lies inside the other only where its receiver is below the other's. A pair neither inside the other is refused in the name of the Meet Rule. Walk's message: 'Overloading of tb[\U extends FortressLibrary.ZZ32\](y:U):... and tb[\U extends FortressLibrary.Number\](y:U):... fails the Meet Rule: neither is found to be more specific than the other or to exclude it, and no declaration is found that is more specific than both and applies to every call to which both apply'. The test's key named the checker's words, 'Invalid overloading of tb'; it is now walk's, the method and the rule: `load_exception_matches=(?s).*Overloading of tb.*fails the Meet Rule.*`, after the form of an existing key (`grep -h "_matches" ProjectFortress/tests/*.test` prints `load_exception_matches=(?s).*NoSuchNamedType is undefined.*`).

**R-1133 (14d0140dd).** An object's `m[\A extends ZZ32, B extends Number\]`, `m[\A extends Number, B extends ZZ32\]` and `m[\A extends ZZ32, B extends ZZ32\]`: the first two are neither inside the other, and the third holds their overlap. The Meet Rule's reader `genericMeetCovered` read two `FGenericFunction`s only. It now reads two generic dotted methods' symbolic instances too (`OverloadedFunction.java:1470-1517`): each generic method over its symbolic instance's static arguments (`symbolicStatics`), its bounds read in the environment of its types (`GenericMethod.getTypeEnv`, through `typeEnvOf`, `:1558`); `meetParams` takes any generic declaration (`:1574`). The third declaration is found by `methodMeetCovered` (`:1527-1546`): a method other than the two, its receiver below both receivers, its declared domain inside both, holding their overlap. Two symbolic instances that share a static argument are not read. `methodPairValid` asks `genericMeetCovered` for a pair neither inside the other (`:1152`).

**R-1134 (a1f557042).** `Constructor.genericKey`'s `BoundWriter` wrote a name without its api, so `m[\U extends Foo\]` over the test component's `Foo` and `Wd`'s `m[\U extends Foo\]` over the api's `Foo` shared one key and one symbolic instance, and the trait's was dropped as redeclared. It now writes the api (`Constructor.java:954-956`). A run with a debug print in `genericKey` showed the two keys: `m[KindType (VarType(Id Foo BoundSameNameTrait)),]` for the trait's, declared in `test_library/BoundSameNameTrait.fss:7`, and `m[KindType (VarType(Id Foo)),]` for the object's. The trait's own component writes its `Foo` with the api that it exports, as a component that imports the api names it, so a redeclaration through the api still keys alike and hides the trait's: the new `tests/GenericMethodBoundRedeclaredThroughApiWalk.fss` asserts that. The section's second step, each key's symbolic instantiation made in the environment that declares the method, was not taken: the api-qualified bound resolves to the api's type in the object's environment, and the test passes without it (decision D4).

**The routed tests (4f5f8af9a).** Each keeps the value that it checks; section 9 gives each line before and after.

**The test helper (126bf3d44).** `fooHere` in `ProjectFortress/test_library/BoundSameNameTrait.fsi:9` and `.fss:10` answered `Any`; fortress typecheck refused `Obj.m(fooHere())` in R-1134's test at that static type ('[\U extends BoundSameNameTrait.Foo\]U->ZZ32 is not applicable to an argument of type Any'). It answers `Foo`, the api's, now.

## 2. The failing runs and the passing runs

All four failing runs ran on da7e3d7eb, before the first build of an edit (the first build started after them), through the harness, with the tests already renamed:

    Expected failure: the harness reports GenericTraitFunctionalMethodsNestedWalk red (FAILURES!!!), walk stopping at H[\ZZ32\]() with 'at least one pair of parameters must have excluding types'
    $ explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-walk-generic-method-load/h780 ProjectFortress/tests/GenericTraitFunctionalMethodsNestedWalk.fss
    # harness-one 2026-12-07T03:32:14Z; tree da7e3d7eb; nproc=4; load 3.46 5.32 6.44; openjdk version "25.0.4.1" 2026-08-18; FORTRESS_THREADS=4; cache empty
    with generic type, at least one pair of parameters must have excluding types
    FAILURES!!!
    Tests run: 1,  Failures: 1,  Errors: 0

    Expected failure: the harness reports GenericMethodBoundsInheritedNoMeetWalk red (FAILURES!!!): walk loads the object Both and runs it, printing 3, with no refusal at load 'Invalid overloading of tb'
    $ explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-walk-generic-method-load/h1139 ProjectFortress/tests/GenericMethodBoundsInheritedNoMeetWalk.fss ProjectFortress/tests/GenericMethodBoundsInheritedNoMeetWalk.test
    # harness-one 2026-12-07T03:32:36Z; tree da7e3d7eb; ...
    3
     Missing expected refusal at load
    Tests run: 1,  Failures: 1,  Errors: 0

    Expected failure: the harness reports GenericMethodBoundsMeetWalk red (FAILURES!!!), walk refusing the object Meet at load with 'at least one pair of parameters must have excluding types'
    $ explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-walk-generic-method-load/h1133 ProjectFortress/tests/GenericMethodBoundsMeetWalk.fss
    # harness-one 2026-12-07T03:32:54Z; tree da7e3d7eb; ...
    with generic type, at least one pair of parameters must have excluding types
    FAILURES!!!
    Tests run: 1,  Failures: 1,  Errors: 0

    Expected failure: the harness reports GenericMethodBoundSameNameWalk red (FAILURES!!!): the trait's m is dropped, and Obj.m(fooHere()) stops with 'Meet(Foo, Foo) not a singleton'
    $ explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-walk-generic-method-load/h1134 ProjectFortress/tests/GenericMethodBoundSameNameWalk.fss
    # harness-one 2026-12-07T03:33:11Z; tree da7e3d7eb; ...
    ** bug! Meet(Foo, Foo) not a singleton: []
    FAILURES!!!
    Tests run: 1,  Failures: 1,  Errors: 0

Two tests changed after their failing run, and were run on the old code directly, since the automatic permission check refused the base build's harness (`FORTRESS_HOME=/home/user/fortress-base38 .../harness-one.sh ...`; section 13):

- R-1139's key, respelled after the fix: the program loads on the base, so any key fails there, as the run above shows ('Missing expected refusal at load'); not run again.
- R-1134's test with `fooHere(): Foo` (126bf3d44), the test and its helper copied into `tmp/rung-walk-generic-method-load/old1134` and run by `old-fortress.sh /home/user/fortress-base38 <tree>/tmp/old-caches GenericMethodBoundSameNameWalk.fss`: `** bug! Meet(Foo, Foo) not a singleton: []`, rc=1.

The passing run, after the last change of code (a1f557042) and every test edit, all of the rung's tests in one harness call:

    $ explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-walk-generic-method-load/hfinal <16 files: the five promoted, the three new, the five routed, with their .test files>
    # harness-one 2026-12-07T04:12:04Z; tree 1e977f748; nproc=4; load 11.55 8.20 5.93; openjdk version "25.0.4.1" 2026-08-18; FORTRESS_THREADS=4; cache empty
    . interpret GenericMethodObjectWiderBoundNoMeetWalk
     OK Saw expected refusal at load
    . interpret XXXGenericMethodSameBoundsDuplicateWalk
     Saw expected failure: loaded and ran, not refused at load
    . interpret GenericMethodBoundsInheritedNoMeetWalk
     OK Saw expected refusal at load
    OK (13 tests)

`XXXGenericTraitMethodsReturnRuleAtLoadWalk`, added after that call, ran alone on the same code: 'Saw expected failure: loaded and ran, not refused at load', `OK (1 test)` (2026-12-07T04:15:05Z).

The first expected failure that the rung adds, `XXXGenericMethodSameBoundsDuplicateWalk`, shown both ways through the harness:

    Expected failure: the harness reports XXXGenericMethodSameBoundsDuplicateWalk green, 'Saw expected failure: loaded and ran, not refused at load': walk keeps one of the two m and prints 1
    1
     Saw expected failure: loaded and ran, not refused at load
    OK (1 test)
    Expected failure: with two top-level generic functions dup of the same bounds added for this run, walk refuses the program at load in the No Duplicates Rule's words, and the harness reports the XXX test red, 'Refused at load as its keys name'
     Refused at load as its keys name
    FAILURES!!!
    Tests run: 1,  Failures: 1,  Errors: 0

The file was restored from its copy after the second run (`grep -c dup` prints 0).

## 3. Where the fix belongs, and the precedent

`explorations/coordinator/map/modules-and-phases.md` puts walk's load check under `interpreter/evaluator/values/`; the section names `OverloadedFunction.java` and `Constructor.java`. The precedent is the reading of two own generic functions: `genericPairValid` and its Meet Rule readers. Ways the code offered, for R-780: leave out `self` where the generic method gives its parameters to the inference (taken); add a dummy `self` in `methodInstanceHolding` only (the call would still fail, R-1123's failure); let `EvaluatorBase.inferByUnification` skip an untyped `self` of a method (a file outside the section's list, and a call of the object's method passes no `self` to skip). For R-1139: read the receiver in `methodPairValid` (taken); wrap the methods in `Overload.MethodOverload`, which prepends the definer to the parameters (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Overload.java:35-49`), which would change every plain pair too, R-444's (left to that row). For R-1133: extend `genericMeetCovered` and `meetParams` to generic methods (taken, as the section asks); a separate reader for methods (two copies of one reading). Of the two Meet Rule readers that the section names, only `genericMeetCovered` was extended (decision D3).

## 4. What the specification settles

The three rules of "Declarations with Static Parameters" (`Specification/advanced/overloading.tex:531-574`) read each declaration over its instances; the Meet Rule for Dotted Methods reads a dotted method with the trait or object that provides it (`:417-430`). They settle each row: R-780's pair is valid (one declared domain inside the other, the return types equal); R-1139's is not (no declaration provided by `Both` at the meet); R-1133's is (the third holds the overlap); R-1134's two are two declarations, the object's not a redeclaration of the trait's (`Specification/basic/traits.tex:424`, "Method Declarations"). The compiled checker agrees on each (section 7).

## 5. Programs run old against new

Each under `timeout -k 5 120`, the old code through `explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base38 <tree>/tmp/old-caches`; the programs are in `tmp/rung-walk-generic-method-load/probes/`:

- A generic trait's pair that breaks the Return Type Rule (`which[\T extends Shape\](self, x: T): T` beside `which[\U extends Round\](self, x: U): Round`), the object made in `run()` after `println("before")`: old, 'before', then 'with generic type, at least one pair of parameters must have excluding types'; new, 'before', then '... fails the Return Type Rule: the first is more specific, ...'. Both stop at the first instance (NEW-W-2).
- The same with both bounds `Shape`: old and new print `a` (NEW-W-1's functional form).
- R-1139's set with plain methods, `tb(y: Number)` in `Ta` and `tb(y: ZZ32)` in `Tb`: new prints 3 (R-444's kind, left).
- R-1133's object without the third declaration: new, 'fails the Meet Rule'.
- R-1139's set where `Both` declares `tb[\V extends ZZ32\]`, and where it declares `tb(y: ZZ32)`: new prints 4 and 2 for a `ZZ32` and a `ZZ64`.
- `trait Tm` with `m[\T extends ZZ32\](x: T)`, `object Om extends Tm` with `m[\U\](x: U)`: old prints 1 and 2; new, 'fails the Meet Rule' (gated by `GenericMethodObjectWiderBoundNoMeetWalk`).
- Two generic dotted methods of an object over `P[\T\]`/`Box[\T\]` and `Q[\U\]`/`Box[\U\]`, `T extends Number`, beside the same two top-level functions: old and new print `oP oQ oP oQ`.
- `m[\A extends Number\](x: A)` beside `m[\B extends Number\](x: B)` in one object: old and new print 1 (NEW-W-1).
- `GenericFunctionalMethodsExcludingWalk` on the old code: 'Failed to find any matching overload, args = (4: ZZ32,"a")', rc=1.

## 6. Walk's suite

`ant testSystem` once, on the final code (HEAD 1e977f748, code of a1f557042), in `tmp/rung-walk-generic-method-load/testSystem.txt`:

    BUILD FAILED
    Total time: 5 minutes 2 seconds
    system-0: Tests run: 238, Failures: 1;  system-1: 226, 0;  system-2: 235, 0;  system-3: 231, 0

930 programs, one failure: `XXXGenericFunctionalMethodsExcludingWalk`, 'Expected failure or exception, saw none.' Cause: R-1123's call `fm(O, 4, "a")` failed in the object's overloaded method's inference of a generic functional method, which R-780's fix repairs (section 1). The test was promoted to `GenericFunctionalMethodsExcludingWalk.fss` (b5cedf461), and passes through the harness (section 2). No other program changed its verdict: no library type holds a set that the receivers' reading refuses. The suite was not run again: the code did not change after it.

## 7. The checker on the rung's tests

`FORTRESS_LIBRARY=one bin/fortress typecheck` on each test, with this build (`tmp/rung-walk-generic-method-load/tc/run-tc.sh`):

- no error: `GenericTraitFunctionalMethodsNestedWalk`, `GenericMethodBoundsMeetWalk`, `GenericMethodBoundSameNameWalk` and `GenericMethodBoundRedeclaredThroughApiWalk` (after 126bf3d44), `NativeHelperFamilyUnsignedWalk`, `NativeHelperFamilyZZ32Walk`, `NativeHelperFloatMixedWalk`.
- refused as the test asserts: `GenericMethodBoundsInheritedNoMeetWalk` ('Invalid overloading of tb in object Both: [\U extends Number\](Ta, U)->ZZ32 ... and [\U extends ZZ32\](Tb, U)->ZZ32'), `GenericMethodObjectWiderBoundNoMeetWalk` ('Invalid overloading of m in object Om'), and the programs of the two new expected failures ('There are multiple declarations of m with the same parameter type: (A)'; 'the return type of [\S, U extends Round\](Holds[\S\], U)->Round ... should be a subtype of the return type of [\S, T extends Shape\](Holds[\S\], T)->T').
- still refused at lines not routed here: `FlatTowerRungF.fss:84:45-51` ('Could not check call to operator juxtaposition ... not applicable to an argument of type (T, T)', `a_i b[i]` over `T extends Number`, P-165); `ExclusionRemainderRungH.fss:89:12-25` ('No such method Maybe[\ZZ32\].getDefault', R-1167) and `:93:23-41` (a numerals' array literal at `ZZ32[10]`, R-1151). The routed lines, `FlatTowerRungF.fss:6` and `ExclusionRemainderRungH.fss:102`, draw no error.

## 8. Sentences of the specification made false

The grep `grep -rn '~780\|~1139\|~1133\|~1134' Specification --include=*.tex` printed on the base `Specification/appendices/changes.tex:3162`, `:3165`, `:3167` and `:6590`; none for 1139. Edited (1e977f748):

- `changes.tex:3158-3167`, before: "Of two generic functional methods one of whose declared domains lies inside the other's, it refuses at load the pair that a trait or object without static parameters declares, as failing the Meet Rule, where it loads the same two functions (row~779), and it refuses the pair that a trait with static parameters declares when an object that extends the trait is first made, finding no pair of their parameter types that exclude each other (row~780). Of generic dotted methods of one name that differ only in their bounds, it refuses at load a set in which neither of two declared domains lies inside the other's and a third declaration holds their overlap (row~1133), and it reads two whose bounds name a type of the object's component and an api's type of the same simple name as one declaration and its redeclaration (row~1134)." After: "Of two generic functional methods one of whose declared domains lies inside the other's, it refuses at load the pair that a trait or object without static parameters declares, as failing the Meet Rule, where it loads the same two functions (row~779)."
- `changes.tex:6590`, before: "departs on two generic functional methods of one type (rows~779 and~780)." After: "departs on two generic functional methods of one type (row~779)."

Made false and not edited, outside the section's lines (`:3158-3167` and `:6590`), for the gather: `Specification/appendices/changes.tex:3168-3171` on the base (`:3161-3164` on the branch), "Of two generic functional methods of one name and number of parameters in an object whose parameter types exclude each other at a parameter whose type holds no static parameter, it never chooses the one declared second, so that a call that only that one fits fails, finding no matching overload (row~1123)." R-1123 is fixed (section 6). The entry's effect names no row for NEW-W-1 or NEW-W-2, whose numbers the gather gives.

## 9. Points to report

- Each row's fix, by file and member: R-780, `GenericMethod.getParams` (`GenericMethod.java:213-222`); R-1139, `OverloadedFunction.methodPairValid` (`:1132-1157`); R-1133, `OverloadedFunction.genericMeetCovered`, `methodMeetCovered`, `whereOf`, `typeEnvOf` and `meetParams` (`:1470-1560`, `:1574`) and `methodPairValid` (`:1152`); R-1134, `Constructor.BoundWriter.forAPIName` (`Constructor.java:954-956`).
- Each test, failing on the base and passing after, each expected failure promoted: `XXXGenericTraitFunctionalMethodsNestedWalk.fss` to `GenericTraitFunctionalMethodsNestedWalk.fss`; `XXXGenericMethodBoundsInheritedNoMeetWalk.fss` and `.test` to `GenericMethodBoundsInheritedNoMeetWalk`; `XXXGenericMethodBoundsMeetWalk.fss` to `GenericMethodBoundsMeetWalk.fss`; `XXXGenericMethodBoundSameNameWalk.fss` to `GenericMethodBoundSameNameWalk.fss`; and, beyond the section, `XXXGenericFunctionalMethodsExcludingWalk.fss` to `GenericFunctionalMethodsExcludingWalk.fss` (R-1123). New: `GenericMethodBoundRedeclaredThroughApiWalk.fss` (passes before and after), `GenericMethodObjectWiderBoundNoMeetWalk` (loads on the base, printing 1, run directly), `XXXGenericMethodSameBoundsDuplicateWalk` (NEW-W-1), `XXXGenericTraitMethodsReturnRuleAtLoadWalk` (NEW-W-2).
- A row that turned out not to be small: none. R-1134 took one of its two steps (D4).
- Each line of a test that changed, before and after, and the value it checks:
  - `GenericMethodBoundsInheritedNoMeetWalk.test:1`: `load_exception_contains=Invalid overloading of tb` to `load_exception_matches=(?s).*Overloading of tb.*fails the Meet Rule.*`; the refusal of `Both` at load by the Meet Rule.
  - `NativeHelperFamilyUnsignedWalk.fss:7` and `NativeHelperFamilyZZ32Walk.fss:7`: `f()` to `ignore(f())`; whether `f` raises `IntegerOverflow`.
  - `FlatTowerRungF.fss:6`: `shown(v: Any): String = v.asString || " : " || v.ilkName` to `shown(v: Object): String = ...`; each value's text and its type's name.
  - `ExclusionRemainderRungH.fss:102`: `assert(relational[\ZZ32\](g.p), true, ...)` to `stays = typecase g of g': FilterGenerator[\Generator[\ZZ32\]\] => relational[\ZZ32\](g'.p) else => false end` and `assert(stays, true, ...)` (`:102-106`); that the predicate of two filters is relational.
  - `NativeHelperFloatMixedWalk.fss:54`, `:55` and `:57` on the base (`:59`, `:60`, `:62` on the branch): `flatConcat("ab", char(99))`, `flatConcat("", char(931))`, `flatConcat("a", char(66560))` to `flatConcat(asFlat("ab"), ...)`, and so on, with `asFlat(s: String): FlatString` added at `:6-9`; `flatConcat`'s answer at a `Char`.
  - `test_library/BoundSameNameTrait.fsi:9` and `.fss:10`: `fooHere(): Any` to `fooHere(): Foo`; R-1134's test's call at the api's `Foo`.
- Walk's suite on the final code: one test failed, `XXXGenericFunctionalMethodsExcludingWalk`, its cause R-780's fix (section 6). This is also a reserved point: a program of walk's suite that changes its verdict, besides the section's tests.
- Each sentence of the specification made false, before and after: section 8.
- Each open row that cites an edited file, beyond the section's, and why it stays: section 12.
- The files edited, for STAGE_BLIND: section 11.

## 10. Decisions

- **D1. R-780: the generic method's parameters leave out `self` (`GenericMethod.getParams`).** Ways not taken: a dummy `self` in `methodInstanceHolding` alone, which reads the load check and leaves the call failing as R-1123 records; a skip of an untyped `self` in `EvaluatorBase.inferByUnification`, outside the section's files, which a call of the object's method gives no `self` to skip. Evidence: the debug run (section 1) and `FunctionalMethod.getApplicableClosure`'s call of `OverloadedMethod.getApplicableMethod` with `self` removed (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/FunctionalMethod.java:54-68`). It fixes R-1123 too, rung V's row in run 2.
- **D2. R-780: the pair is read where the object's `Constructor` is made, not moved to the trait's load.** Fork W1 says "when the trait or object is loaded, not at an instance". The check of an object's methods runs in its `Constructor`, at load for an object without static parameters and at the first instance for a generic one (`GenericConstructor.makeAConstructor`); the stand-in for every instance makes no `Constructor` (`BuildEnvironments.symbolicInstance`). Reading the pair on its declared domains there makes R-780's valid pair run; moving the check to load needs a `Constructor` for the stand-in, a change past `methodPairValid` that no test of the section needs. The departure that stays, an invalid pair found only at the first instance and never where no object is made, is recorded as NEW-W-2 with its expected failure. Way not taken: building the stand-in's `Constructor` in `BuildEnvironments`.
- **D3. `domainsExcludeTogether` is not extended to generic methods.** The section names it beside `genericMeetCovered`. A pair reaches the Meet Rule's readers only where the parameter check finds no excluding parameter, and for two symbolic instances it reads `excludesOther` without the withdrawal that two own generics get, so it finds the exclusion of `P[\T\]`/`Box[\T\]` beside `Q[\U\]`/`Box[\U\]` itself: that object loads and runs on the base and here (section 5). No program showed a pair of generic methods that only the reading of the whole tuple accepts, so no test can show the extension, and it was left. Way not taken: extending it as `genericMeetCovered` was.
- **D4. R-1134: the key writes the api; the symbolic instantiation stays in the object's environment.** The section asks for both. The debug run showed the trait's bound written `BoundSameNameTrait.Foo`, and the test passes with the key's change alone: the qualified name resolves to the api's type in the object's environment, against the row's note "by reading, ... a key that wrote the api would not part them alone". Way not taken: `createSymbolicInstantiation` in the declaring method's environment (`Constructor.java:216`), which would also reach R-762 (a bound naming the trait's static parameter), a row outside the section; the brief's fork X3 keeps each rung to its rows.
- **D5. R-1139's key respelled to walk's words**, by `load_exception_matches`, which names the method and the rule in one key, after the one existing key of that form. Way not taken: `load_exception_contains=fails the Meet Rule`, the form of eight tests, which names the rule only.
- **D6. The receiver is read for a pair of two generic methods' symbolic instances only.** Way not taken: `Overload.MethodOverload` for every pair of an object's methods, which would also refuse R-444's plain pair, a row outside the section.
- **D7. R-1123's expected failure promoted on this branch.** Its row is in rung V's section of run 2. R-780's fix makes it pass, and a passing expected failure turns walk's suite red; the fix cannot be kept from it, since R-780's test calls the same dispatch. Way not taken: leaving the test red for V. P-180 asks a defect fixed as the work goes; no decision on record is crossed, and the step can be undone.
- **D8. Two new tests beside the section's.** `GenericMethodObjectWiderBoundNoMeetWalk` gates the receivers' reading in the subtype direction, a verdict this rung changes (section 5); `GenericMethodBoundRedeclaredThroughApiWalk` gates the cross-component redeclaration that the key's api could have split, which no test exercised (`explorations/compile-ladder/rung-walk-bounds-tuple-numeral-type/REPORT.md:143`). Each has one comment line and one case.
- **D9. The routed tests**: `FlatTowerRungF`'s `shown` takes `Object`, the type the test passes, which declares `asString` and `ilkName` (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:32-34`), not the library's string conversion (`"" || v`), which would leave `ilkName` on `Any`; `ExclusionRemainderRungH` keeps its assertion, respelled through a `typecase` at the api's `FilterGenerator`, which declares `p` (`Library/FortressLibrary.fsi:2314-2317`), not dropped; `NativeHelperFloatMixedWalk` passes a `FlatString` by the library's `typecase` on `asFlatString` (`Library/File.fss:18-21`), not testing the helper through `||`, which line 61 already asserts.

## 11. The stages and the files

Neither stage was run (the section: "The stages. None."). The files edited: `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/GenericMethod.java`, `OverloadedFunction.java` and `Constructor.java`; `Specification/appendices/changes.tex`; under `ProjectFortress/tests/`: `GenericTraitFunctionalMethodsNestedWalk.fss`, `GenericMethodBoundsInheritedNoMeetWalk.fss` and `.test`, `GenericMethodBoundsMeetWalk.fss`, `GenericMethodBoundSameNameWalk.fss`, `GenericFunctionalMethodsExcludingWalk.fss` (each renamed from its `XXX` name), `GenericMethodBoundRedeclaredThroughApiWalk.fss`, `GenericMethodObjectWiderBoundNoMeetWalk.fss` and `.test`, `XXXGenericMethodSameBoundsDuplicateWalk.fss` and `.test`, `XXXGenericTraitMethodsReturnRuleAtLoadWalk.fss` and `.test`, `NativeHelperFamilyUnsignedWalk.fss`, `NativeHelperFamilyZZ32Walk.fss`, `FlatTowerRungF.fss`, `ExclusionRemainderRungH.fss`, `NativeHelperFloatMixedWalk.fss`; and `ProjectFortress/test_library/BoundSameNameTrait.fsi` and `.fss`, a folder outside the brief's step 7 list, which neither stage reads (`grep -rn test_library explorations/coordinator/tools/checker-count/ explorations/coordinator/tools/distance/` prints nothing). `GenericMethod.java` is named in the section's files for another reason (the symbolic instance's environment); the edit is of its `getParams`. The code is walk's alone; the compiled path's suite (step 10) does not apply.

## 12. Open rows that cite an edited file

`python3 explorations/coordinator/tools/ledger.py find --open --all --cites FILE`, each row beyond the section's, each staying for fork X3 unless said:

- `OverloadedFunction.java`: R-395, R-416, R-97, R-384, R-539, R-589, R-697, R-723, R-760, R-779, R-785, R-787, R-788, R-806, R-893, R-999, R-1044, R-1187, R-1221, R-615, R-713, R-786, R-1257, R-1016, R-458, R-611 (each a pair or a dispatch that `methodPairValid` and `genericMeetCovered` do not read: functions, a generic beside a plain one, `where` clauses, coercion; R-779 is two functional methods of a type without static parameters, read as own generics, not as an object's symbolic instances, and its line is rewritten in record.md; R-723 is a generic beside a plain one); R-1133, fixed.
- `Constructor.java`: R-774, R-665, R-693, R-728, R-762, R-870, R-1214, R-430, R-444, R-735, R-1109 (overrides, abstract methods, `where` clauses, plain pairs; R-762 is decision D4's; R-444's line is rewritten in record.md; R-1109 is rung V's); R-780 and R-1134, fixed.
- `GenericMethod.java`: R-723, R-760 (a generic method beside a plain one: the plain one is no symbolic instance; walk's suite keeps their expected failures green).
- `changes.tex`: R-405, R-893, R-537, R-538, R-713, R-1212, R-1241 (other entries).

## 13. The permission refusal

The automatic permission check refused one call: the base build's harness run with `FORTRESS_HOME=/home/user/fortress-base38`, to see R-1139's respelled key fail on the old code ('Permission for this action was denied ... [Destructive or Unwanted Actions]'). It was not tried another way through the harness; the old code ran the changed programs directly through `old-fortress.sh` (section 2), as for the rung's probes.

## 14. Defects and their homes

- R-780, R-1139, R-1133, R-1134: home 1, each repaired and asserted by its promoted plain test.
- R-1123: home 1, repaired by R-780's fix, asserted by `GenericFunctionalMethodsExcludingWalk`.
- NEW-W-1, two generic dotted methods of one object with one key and one declared domain read as one: home 2, the No Duplicates Rule settles it; `XXXGenericMethodSameBoundsDuplicateWalk`.
- NEW-W-2, a generic trait's invalid pair checked only in an object's instance: home 2, the Return Type Rule settles it; `XXXGenericTraitMethodsReturnRuleAtLoadWalk`.
- `FlatTowerRungF.fss:84`, juxtaposition over `T extends Number`, which the checker refuses (P-165): a test that walk runs and the specification refuses, not routed here; for the next review's routing, no row.
- `ExclusionRemainderRungH.fss:89` and `:93`: R-1167 and R-1151 hold them.

## 15. Commands worked out

- `FORTRESS_LIBRARY=one timeout -k 5 400 bin/fortress typecheck tests/X.fss`, run from `ProjectFortress/`, a few seconds each once the one library's analysis is cached (20 s for the first): the checker's verdict on a walk test against the one library.
