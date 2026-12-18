# Climb batch 42, rung W1: walk's load check reads dotted methods with their receivers, varargs pairs at their expansions, a generic of one parameter at a tuple instance, and refuses a dotted and a functional method of one name

- problem: the dispatch edge-suite design's probes and the varargs fix's probes, run on d90e35fd11 (rows R-444 `explorations/fortress-gap-ledger.md:520`, R-1515 `:626`, R-1517 `:627`, R-1518 `:628`, R-1525 `:631`).
- spec: `Specification/advanced/overloading.tex:417-430` (the Meet Rule for Dotted Methods), `:553-559` (the Return Type Rule over every instance); `Specification/basic/overloading.tex:72-75` (no functional and dotted method of one name), `:246-287` (a varargs declaration read at its expansions).
- precedent: `OverloadedFunction.methodPairValid`, two generic dotted methods read with their receivers (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java:1246` at cc98657cc4, F-435); the team's `Overload.MethodOverload`, "slightly tweaked to implement the symmetric test for dotted methods" (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Overload.java:29-44`), which nothing built a set of; `OverloadedFunction.FunctionalMethodMeets` for what a type provides (`OverloadedFunction.java:2420` at cc98657cc4).
- deviation: a generic dotted method beside one without static parameters is read with its receiver by the parameter-by-parameter check, not on declared domains (`OverloadedFunction.java:1347`, as before, R-1289); the tuple reading covers an own generic beside a declaration without static parameters, not two generics of different lengths (`OverloadedFunction.java:938`); a dotted method is matched against a functional one by name alone, a field's getter among them (`OverloadedFunction.java:2584`); the choice at a call still reads no receiver (new row NEW-W1-1).
- historical: `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java`, `Constructor.java`, `OverloadedMethod.java`, `Library/PureList.fss` (each in the 2012 tree, `a874948ac`).

## 1. What changed and why

Walk loaded four overload sets that the specification refuses and refused one that it accepts. Each was a reading that walk's load check did not make:

1. **K4, R-444.** An object's dotted methods were compared without their receivers: one `OverloadedMethod` per name of the object's provided methods (`Constructor.java:396` at the base) held plain `Overload`s, so `O.m(x: Any)` beside the inherited `T.m(x: ZZ32)` read as `(Any)` beside `(ZZ32)`, the Subtype Rule. Now `Constructor.java:399-403` builds the set of `Overload.MethodOverload`s, whose parameter types begin with the receiver, the type that declares the method, as the dotted rules read `(P0, P)`. The parameter-by-parameter check (`OverloadComparisonResult.compare`) reads the receiver as one more position; a pair that it does not accept goes to `validOnDeclaredDomains`, which reads two `MethodOverload`s by `methodPairValid` (`OverloadedFunction.java:918-922`). `methodPairValid` (`:1347-1383`) now reads two dotted methods without static parameters as it read two generic ones: inside where the receiver and the parameter types are below the other's (`methodHolding`, `:1389`); neither inside, valid where methods of the object whose receivers lie below both cover the overlap (`methodOverlapCovered`, `:1403`, through `overlapCoveredBy`), else 'fails the Meet Rule'. The generic readers read a method's parameter types without the receiver (`genericMeetCovered`, `:1795-1797`; `methodMeetCovered`). A functional method in the set stays a plain `Overload`, and two generic methods' symbolic instances, functional ones among them, are read by `methodPairValid` as before (`:919`).
2. **R-1525.** The same receiver read makes a subtrait's `m(xs: ZZ32...)` more specific than an inherited `m(x: ZZ32, y: ZZ32)` at their common expansion: `(U, ZZ32, ZZ32)` below `(T, ZZ32, ZZ32)`. The pair loads.
3. **V7, R-1518.** Two varargs declarations were compared at one count only, `l1`, where the one with more parameters takes one varargs argument. `completeOverloadingCheck` (`:383-393`) now compares them first at `l1 - 1`, the fewest arguments that both reach, where that one takes none, then as before; `l1 + k` for larger `k` reads the same pairs of types. At no arguments, `f(x: ZZ32...)` and `f(y: String...)` are both `f()`: 'fails because their parameter lists have the same types at their expansions to 0 arguments' (`atExpansion`, `:655`, after each of the team's messages at that count).
4. **A9, R-1515.** A pair of different lengths without varargs was never read. Now (`:432-440`) `validOnDeclaredDomains` reads an own generic of one parameter whose type is a type parameter beside a declaration without static parameters of two parameters or more at the generic's instance at their tuple (`:935-954`), where `instanceHolding` finds one, by the reading that the same-length pair already had: the Return Type Rule refuses `f[\T\](x: T): Box[\T\]` beside `f(a: ZZ32, b: ZZ32): Box[\ZZ32\]`. Where no instance holds the tuple, as for `g[\T extends Object\]`, the domains do not meet. For the valid twin, `returnRuleAtObjectArguments` reads a tuple of object types as it reads an object type (`objectsOnly`, `:1071`): a value of `(Pt, Pt)` has that type itself.
5. **K9, R-1517.** `FunctionalMethodMeets.providedBy` collected a type's functional methods, declared and inherited; it now collects its dotted methods too, by name (`:2625`), and `check` refuses a name that has both (`:2584-2597`): 'Invalid overloading of m in O: O provides the functional method m(self, ZZ32) of U and the dotted method m of T, and a trait or object must not have a functional method and a dotted method with the same name, directly or by inheritance'.

`OverloadedMethod`'s set constructor, which only `Constructor.java:396` called, is removed (`OverloadedMethod.java`).

Two declarations that the receiver read refuses had to change, each so that the dotted Meet Rule holds and every call runs the body it ran:
- **`Library/PureList.fss:462-464`.** Object `D1[\E\]` declares `append(f: FingerTree[\E\])` beside the inherited `FingerTree.append(f: D01[\E\])` and `D01.append(f: Deep[\E\])`: `(D1, FingerTree)` beside `(D01, Deep)` and `(FingerTree, D01)`, neither more specific, no declaration at the meet. Walk ran the inherited bodies for every argument, since every `FingerTree` is a `D0`, `D1` or `Deep` (its and `NonEmptyFingerTree`'s `comprises` clauses, `:297`, `:316`). `D1` now declares `append` at `D01` and at `Deep` with those bodies. The checker cannot reach PureList's overloading (R-1365, 64 errors first).
- **`ProjectFortress/tests/MethodStaticArgDeclaredDomain.fss`.** Its object `Kinder` declared `kindOf[\T extends Shape\](x: T)` beside the inherited `kindOf(x: Circle)`, K4's shape with a generic method. It now declares `kindOf(x: Circle)` itself, the declaration at the meet. Lines, before and after:
  - comment, before: `(* A generic dotted method and a plain one of one name, one inherited and one the object's own, are chosen between ...`; after: `(* A generic dotted method and a plain one of one name, one inherited and one the object's own or both the object's own, are chosen between ...`.
  - added in `Kinder`: `kindOf(x: Circle): String = "circle"`.
  - assertion, before: `assert(Kinder.kindOf(Circle), "circle", "the inherited plain method on Circle lies inside the object's generic method's declared domain, so a Circle takes it")`; after: `assert(Kinder.kindOf(Circle), "circle", "the object's plain method on Circle, which the Meet Rule for dotted methods asks of it beside the inherited plain one and its own generic one, lies inside the generic method's declared domain, so a Circle takes it")`. Its value and the other three assertions are kept.

A first attempt deleted `D1`'s `append(f: FingerTree[\E\])` and the `Kinder` half of the test; the automatic permission check refused that call ('Destructive or Unwanted Actions'), and nothing of it was applied. The additive form above took its place.

## 2. The tests, failing and passing

The tests, in `ProjectFortress/tests/`, committed first (373a5a837f): `DottedMethodMeetOwnWiderWalk` (K4), `ReturnRuleTupleInstanceRefused` (A9), `VarargsExpansionsMeetEmptyRefused` and `VarargsExpansionsMeetEmptyNestedRefused` (V7's two pairs), `DottedAndFunctionalOneNameRefused` (K9), each with its `.test` key, and `DottedVarargsMethodDispatch` (R-1525, form W7, a new file: no walk test held a dotted varargs method).

The failing run, on the base's code (the tree cc98657cc4 with the tests untracked), the call echoing first:

    Expected failure: on the base's code walk loads and runs K4, A9, V7's two pairs and K9, so the harness reports DottedMethodMeetOwnWiderWalk, ReturnRuleTupleInstanceRefused, VarargsExpansionsMeetEmptyRefused, VarargsExpansionsMeetEmptyNestedRefused and DottedAndFunctionalOneNameRefused red, each with no exception at load where its key asks for one; and DottedVarargsMethodDispatch red, walk refusing R-1525's pair at load, 'fails because of ambiguity in overlapping rest (...) parameters'; FAILURES!!! with 6 failures of 6

    $ explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/.../h1 <the six .fss and five .test>
    Overloading of m(x:FortressLibrary.ZZ32,y:FortressLibrary.ZZ32):FortressLibrary.String... and m(xs:FortressLibrary.ZZ32...):FortressLibrary.String... fails because of ambiguity in overlapping rest (...) parameters
    1) .../VarargsExpansionsMeetEmptyRefused(...)junit.framework.AssertionFailedError: Missing expected refusal at load. ...
    5) .../DottedMethodMeetOwnWiderWalk(...)junit.framework.AssertionFailedError: Missing expected refusal at load. ...
    FAILURES!!!
    Tests run: 6,  Failures: 6,  Errors: 0

R-1525's test first asserted `x.m(1, 2)`'s label. On the fix the program loads, but walk's choice at a call, which reads no receiver, ran `T.m` in one harness run of three and in each of five direct runs (NEW-W1-1, section 7). The test now asserts `x.m(1, 2, 3)` and `x.m(1)`, which only the varargs method takes; that form was run on the base's code through `old-fortress.sh`, as the program alone:

    Expected failure: on the base's code (old-fortress.sh, walk) the revised DottedVarargsMethodDispatch is refused at load, 'fails because of ambiguity in overlapping rest (...) parameters', exit 1
    $ old-fortress.sh /home/user/fortress-base42 <tree>/tmp/old-caches DottedVarargsMethodDispatch.fss
    Overloading of m(x:FortressLibrary.ZZ32,y:FortressLibrary.ZZ32):FortressLibrary.String... and m(xs:FortressLibrary.ZZ32...):FortressLibrary.String... fai[ls because of ambiguity in overlapping rest (...) parameters]
    exit=1

The passing runs, on the final code (ed663e994f):

    $ COLD_CACHE=1 explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/.../h1 <the rung's tests, GenericReturnRuleHoldsWalk, MethodStaticArgDeclaredDomain, the three neighbour tests>
    # harness-one ...; tree ed663e994f; ... cache empty
    OK (11 tests)

    $ ant testSystem
    [junit] Tests run: 268, Failures: 0, Errors: 0, Skipped: 0
    [junit] Tests run: 259, Failures: 0, Errors: 0, Skipped: 0
    [junit] Tests run: 261, Failures: 0, Errors: 0, Skipped: 0
    [junit] Tests run: 266, Failures: 0, Errors: 0, Skipped: 0
    BUILD SUCCESSFUL

On the first code state (85ec412382) `ant testSystem` had 8 failures of 1054: PureList's five programs (`ListNullPointer`, `PureListQuick`, `PureListStridedSubscriptWalk`, `PureListStridedSubscriptObjectsWalk`, `SkipListTest`), refused at `D1`'s `append` ('fails the Meet Rule'); `MethodStaticArgDeclaredDomain`, refused at `Kinder`; `GenericTraitFunctionalMethodsNestedWalk`, whose generic functional methods the first state no longer read by `methodPairValid`; and `ReflectTest`, which passes alone and failed only beside the PureList refusals in one JVM ('Failed to find any matching overload' at `Library/Set.fss:124:46`). Section 1 gives the repairs.

The refusals as walk makes them, each from `bin/fortress tests/<name>.fss` on the fix:
- `DottedMethodMeetOwnWiderWalk.fss:11` (`O.m`) and `:7` (`T.m`): 'Overloading of m(x:Any):FortressLibrary.String ... and m(x:FortressLibrary.ZZ32):FortressLibrary.String ... fails the Meet Rule: neither is found to be more specific than the other or to exclude it, and no declaration is found that is more specific than both and applies to every call to which both apply'.
- `ReturnRuleTupleInstanceRefused.fss:9` and `:8`: 'Overloading of f(a:FortressLibrary.ZZ32,b:FortressLibrary.ZZ32):Box[\FortressLibrary.ZZ32\] ... and f[\T\](x:T):Box[\T\] ... fails the Return Type Rule: the first is more specific, and its return type is not found to be a subtype of the return type of every instance of the second that applies to its arguments'.
- `VarargsExpansionsMeetEmptyRefused.fss:7` and `:6`: 'Overloading of f(y:FortressLibrary.String...):FortressLibrary.ZZ32 ... and f(x:FortressLibrary.ZZ32...):FortressLibrary.ZZ32 ... fails because their parameter lists have the same types at their expansions to 0 arguments'; `VarargsExpansionsMeetEmptyNestedRefused.fss:7` and `:6`, the same of `g`.
- `DottedAndFunctionalOneNameRefused.fss:12` (`O`): 'Invalid overloading of m in O: O provides the functional method m(self, ZZ32) of U and the dotted method m of T, and a trait or object must not have a functional method and a dotted method with the same name, directly or by inheritance'.

The keys of K4 and A9 also name the checker's words, form R, and the checker's output meets them (`cd ProjectFortress && FORTRESS_LIBRARY=one ../bin/fortress typecheck tests/<name>.fss`, at ed663e994f, the checker unchanged from the base):

    DottedMethodMeetOwnWiderWalk.fss:11:3-35: ... Invalid overloading of m in object O:
     (O, Any)->String @ ...DottedMethodMeetOwnWiderWalk.fss:11:3-35
     and (T, ZZ32)->String @ ...DottedMethodMeetOwnWiderWalk.fss:7:3-37
    ReturnRuleTupleInstanceRefused.fss: For f, the return type of (ZZ32, ZZ32)->Box[\ZZ32\] @ ...:9:1-49 should be a subtype of the return type of [\T\]T->Box[\T\] @ ...:8:1-35

No program of these is on step 7's list. The plain tests that pin a case valid were type-checked the same way: `DottedVarargsMethodDispatch` and the respelled `MethodStaticArgDeclaredDomain` have no error; `GenericReturnRuleHoldsWalk` has two, `pin`'s, the compiled implementation's own restriction that the specification states as one (`Specification/advanced/overloading.tex:644-653`, row 398), and `swap`'s, 'the return type of (Pt, Pt)->(Pt, Pt) ... should be a subtype of the return type of [\T\]T->T', R-1048's refusal of a valid pair in its form of two parameters: every instance of `swap[\T\]` that applies to a `(Pt, Pt)` has `T` at or above it and returns `T`, so the rule holds. The file is walk's, on no list of step 7; R-1048 takes a note (record.md).

The brief's probes, on the final code (ed663e994f), `bin/fortress <probe>.fss`: `DeOwnWiderMethodNoMeet` 'fails the Meet Rule'; `VarDotInherit` prints `2`; `RvVarargsSubtypeMeetEmpty` and `VarargsTwoEmpty` '... at their expansions to 0 arguments'; `DeReturnRuleTupleInstance` 'fails the Return Type Rule'; `RvDottedAndFunctionalOneName` '... must not have a functional method and a dotted method ...'. Their before is the brief's (d90e35fd11).

The demo driver (`tests-running.md`, "Outside the gate"), once on the final code: `bash tmp/run-demos.sh tmp/.../demos` printed 'demos: 52 run, 52 reached their end'.

## 3. The neighbours, before and after

On the base (harness; `bin/fortress` for the probes, through my tree before the first build):

    Expected: on the base the three neighbour tests are green ...; OK (3 tests)
    XXXDottedMethodMeetBothBodiesWalk, XXXDottedMethodMeetInheritedWalk: Saw expected failure: loaded and ran, not refused at load
    GenericMethodObjectWiderBoundNoMeetWalk: OK Saw expected refusal at load
    RvDottedAndFunctionalOneBody.fss: dotted / functional, exit=0
    VarargsMeetOnly.fss: '(first) b is more specific than (second) b but (first) a is less specific than (second) a', exit=1

On the final code: the three tests green in the cold run above (`OK (11 tests)`); `RvDottedAndFunctionalOneBody.fss` refused, 'Invalid overloading of m in T: T provides the functional method m(self, ZZ32) of T and the dotted method m of T, ...', exit 1; `VarargsMeetOnly.fss` refused as before, exit 1 (R-1514 unchanged). R-735's two expected failures stay green: their two declarations share one signature and only the first met is kept (`Constructor.java:182-183`, R-735's notes), so the receiver read never meets them. The dotted Meet Rule's other walk tests (`GenericMethodBoundsInheritedNoMeetWalk`, `XXXGenericMethodReceiverEqualDomainWalk`, `XXXGenericMethodSharedKeyMeetWalk`, every `GenericMethod*`/`DottedMethod*` test, 35 with the varargs and functional-method neighbours) passed in one harness run on the first code state, and all of `tests/` passed on the last.

## 4. The run with an empty cache, and the library

`COLD_CACHE=1` over the rung's tests (above): no library declaration refused. Beyond it, one program importing 41 of walk's library apis on demand and one importing `PrefixSet`, with a fresh private caches folder, loaded on the final code ('loaded'); `GeneratorLibrary` (it imports the compiler's `CompilerAlgebra`) and `PrefixMap` (refused at load on the base too, R-1188) were left out. A generic object's set is checked only at its first instance (R-1269), so a declaration of a generic library object that no test instantiates is not covered: the system suite covers those that its programs make. The one library declaration refused was `PureList`'s `D1`, reserved point, section 1.

## 5. Where the fix belongs, and the precedent

`explorations/coordinator/map/spec-to-implementation.md:214` places walk's overloading in `values/OverloadedFunction.java`. The load check's pair readers are `completeOverloadingCheck` (the team's position-by-position check) and `validOnDeclaredDomains` (the revival's reading on declared domains, which names the rule). Each change widens a reader that exists: the receiver joins the declared domain through the team's `MethodOverload`, which the dead consistency check of `FTraitOrObject` (`types/FTraitOrObject.java:376-390`) built and nothing ran; `methodPairValid`, F-435's reader of two generic dotted methods with receivers, reads two plain ones; the varargs comparison reads one more count; `validOnDeclaredDomains`'s generic-beside-plain branch reads one more shape; `FunctionalMethodMeets.providedBy` collects one more kind of method. No second rule stands beside one that it widens. The ways each could have gone:
- K4 by a receiver comparison added to `compare` beside the positions (not taken: `meetExistsIn`, `overlapCovered` and the messages read the parameter lists, and each would need the receiver again), or by `methodPairValid` alone for every dotted pair (not taken: the team's check finds exclusion, which `methodPairValid` would have to repeat).
- K9 in the disambiguator, both paths at once (fork X19, not taken: G's file in this batch), or by a walk over the type's members beside `FunctionalMethodMeets` (not taken: a second walk of what a type provides).
- A9 for two generics of different lengths too (not taken: `returnRuleAtEveryInstance` reads equal lengths, a larger step; no run shows a defect there).

## 6. What the specification settles

Each refusal and the one acceptance is the specification's: `advanced/overloading.tex:417-430` reads a dotted method as `(P0, P)`, so K4's pair, neither below the other, needs a declaration at the meet provided by `O`, and R-1525's pair, `(U, ZZ32, ZZ32)` below `(T, ZZ32, ZZ32)`, is the Subtype Rule; `basic/overloading.tex:246-287` reads a varargs declaration as its expansions, one of which, at no arguments, is `f()` for both of V7's pairs; `advanced/overloading.tex:553-559` reads the Return Type Rule at every instance applicable to an argument, `T = (ZZ32, ZZ32)` among them; `basic/overloading.tex:72-75` forbids K9's type. `PureList`'s `D1` and the test's `Kinder` are K4's shape, so the same passage refuses them as written.

No sentence of the specification names R-444, R-1515, R-1518, R-1517 or R-1525 (`grep -rn '~<row>' Specification --include=*.tex` printed nothing for each), and no sentence there describes walk's load check of these pairs: no sentence of the specification is made false.

## 7. Defects and their homes

- R-444, R-1515, R-1518, R-1517, R-1525: home 1, repaired, each by its test above.
- **NEW-W1-1**: walk's choice at a call runs `T.m(x, y)` or `U.m(xs...)` by the order of the overloads for `x.m(a, a)` at `x: U`: five direct runs printed `T.m(x, y)`; of three harness runs of the test with `x.m(1, 2)`'s label asserted, one failed, 'FAIL: J9/0:T.m(x, y) =/= J10/0:U.m(xs...); x.m(1, 2) at x: U runs U's varargs m', two passed. Home 3: the specification settles it (`basic/overloading.tex`, "Overloading Resolution", with the dotted applicability above), but no gated test can hold a choice that varies, so a row with no reproducer. Its repair is in walk's choice at a call (`OverloadedFunction.java` from `addOverload` on), W2's side of the file.
- `PureList`'s `D1` and `MethodStaticArgDeclaredDomain`'s `Kinder`: home 1, each repaired in this change (section 1), the suite's programs that use them green.
- R-1188 (`PrefixMap` never loads) was met by the library survey and holds on the base alike; no change.

## 8. Points to report

- Each test, failing on the base with its expected failure echoed, and passing after: section 2.
- Each refusal as made, by file and member, and its words: section 2.
- The neighbours before and after: section 3.
- The run with an empty cache: section 4; the library declaration refused, `Library/PureList.fss:462` (`D1.append`), reserved point, repaired at `:463-464`.
- A walk program of the suite whose output changes: `tests/MethodStaticArgDeclaredDomain.fss` (reserved point), its lines before and after in section 1; its four assertions keep their values.
- Each open row that cites a file I edited, beyond my section's, and why it stays: R-416, R-97, R-384, R-539, R-589, R-697, R-779, R-785, R-787, R-788, R-806, R-893, R-999, R-1044, R-1221, R-1270, R-1271, R-1289, R-1503, R-1016, R-458, R-611 (`OverloadedFunction.java`); R-405, R-774, R-665, R-693, R-728, R-762, R-870, R-1214, R-430, R-735, R-1268, R-1269, R-1272, R-1395 (`Constructor.java`); R-1095, R-1159, R-1365 (`Library/PureList.fss`). Each is a gap of its own that this change does not reach (P-180; fork X3): none is a load-check reading of a dotted pair's receiver, a varargs pair's fewest count, a generic of one parameter beside more, or a dotted and functional method of one name. R-1289 stays as its notes state it (a generic dotted method beside a plain one is still not read on declared domains); R-735 stays (the two declarations never meet in the set); R-1503's crash in `parameterName` stays, the receiver's position named by the new `positionName` only.
- Each sentence of the specification that the change makes false: none (section 6).
- The drift check's places: the decision site that the diff widens is the load check's reading of a dotted pair, the declarations that a call may run being decided by the rules it applies: `Constructor.java:399-403` (the receiver enters the declared domain), `OverloadedFunction.java:918-922` and `:1347-1383` (`methodPairValid` for every dotted pair), `:383-393` (the varargs counts), `:935-954` (the tuple instance), `:2584-2597` (dotted beside functional). No dispatch arm, choice at a call, naming or representation is touched.
- The files edited, for STAGE_BLIND: `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java`, `Constructor.java`, `OverloadedMethod.java`; `Library/PureList.fss`; `ProjectFortress/tests/` (the six new tests, `GenericReturnRuleHoldsWalk.fss`, `MethodStaticArgDeclaredDomain.fss`). Beyond those named: `OverloadedMethod.java` (its constructor left without a caller), `Library/PureList.fss` and `tests/MethodStaticArgDeclaredDomain.fss` (the reserved points), `tests/GenericReturnRuleHoldsWalk.fss` (the guard of the tuple reading's valid twin, section 9).
- R-1525's case, failing on the base with its expected failure echoed, and passing after: section 2.

## 9. Decisions

1. **The receiver enters a dotted method's declared domain through `Overload.MethodOverload` in the object's check set**, the team's form for "the symmetric test for dotted methods" (`Overload.java:29-44`). Ways not taken: a receiver comparison added beside the positions of `compare`; `methodPairValid` for every dotted pair (section 5). Evidence: K4's and R-1525's tests; `ant testSystem` green.
2. **`methodPairValid` reads two dotted methods without static parameters, and not a generic one beside a plain one.** Way not taken: the mixed pair on declared domains too, which needs the Return Type Rule at object arguments for a symbolic instance (R-1289's repair, not this rung's). Evidence: `tests/XXXGenericMethodBesidePlainAtTraitWalk.fss` green on the final code.
3. **Two varargs declarations are compared at the fewest arguments both reach and one more.** Ways not taken: every count up to a bound (the pairs of types repeat from `l1` on); the element types alone (fork X19: it passes one of V7's two pairs). Evidence: both V7 tests.
4. **The tuple reading is for an own generic of one type-parameter parameter beside a declaration of two parameters or more, without varargs.** Ways not taken: no arguments, `()` (the specification's `basic/functions.tex` makes `()` a case of its own; no run shows a defect); two generics of different lengths (section 5). A tuple of object types reads as an object type in `returnRuleAtObjectArguments`, so the valid twin loads; its guard is a case in the family file of valid Return Type Rule pairs, `tests/GenericReturnRuleHoldsWalk.fss` (`swap`), and not `tests/OverloadSingleParamUnbounded.fss`, A7's home, which is on step 7's list under the one library, where the checker refuses such a twin (R-1048).
5. **K9 in `FunctionalMethodMeets`, a dotted method by its name alone, getters among them** (`basic/traits.tex:538-549`: a getter is a method declaration with the modifier `getter`); a field's implicit getter is not a member `FnDecl` and is not read. Way not taken: the disambiguator (fork X19). Evidence: K9's test and the one-body probe.
6. **The library's `D1` and the test's `Kinder` declare the meet, not deleted or given `override`.** Deleting `D1`'s own `append` and the test's `Kinder` half was refused by the automatic permission check; `override` would make `D1`'s own body run for `D0`, `D1` and `Deep` arguments, a change of which body runs. The added declarations keep each call's body. Evidence: the PureList programs and `MethodStaticArgDeclaredDomain` green in `ant testSystem`.
7. **R-1525's test asserts the calls that only the varargs method takes**, the two-argument call's choice a new row (home 3). Way not taken: the choice at a call read with the receiver, W2's side of `OverloadedFunction.java` (`Files`, "Not").
8. **Neither stage is run for `Library/PureList.fss`**, which neither stage's targets import (section 10). Way not taken: the count and the distance on the final code, about 35 minutes of a core for tables that cannot move; the section's own word is "The stages. None".

## 10. The stages

Neither stage was run. Every edited path is under `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/`, `ProjectFortress/tests/` or `explorations/`, but `Library/PureList.fss`, walk's library, which the brief's list of stage-blind paths does not name. No stage reads it: the count stage checks `Library/FortressLibrary.fss` (`explorations/coordinator/tools/checker-count/run.sh:77`), the distance stage the one library's fourteen components (`explorations/coordinator/tools/distance/run.sh:87-90`), and none of them imports `PureList` (`ProjectFortress/one_library_tests/OneLibraryComponents.test`). STAGE_BLIND: the files of section 8. Decision 8 gives the way not taken.

## 11. Commands

- The library survey: a component of `import X.{...}` lines for each api of `Library/*.fsi` but `GeneratorLibrary` and `PrefixMap`, run with `FORTRESS_CACHES` set to a fresh folder under `tmp/`.
