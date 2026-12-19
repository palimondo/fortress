<!-- Climb batch 42, run 2 (42b), rung W2: walk's choice at a call reads a varargs declaration at its expansion, a numeral's coercion through one pair parameter, and a dotted method's receiver (R-1309, R-1508, R-1550). -->

# Rung W2: walk's choice at a call

- problem: the dispatch edge-case suite's cases V3 and N1 and run 1's R-1550, each failing on the base through the harness (section 2); explorations/fortress-gap-ledger.md:606, explorations/fortress-gap-ledger.md:626, explorations/fortress-gap-ledger.md:638
- spec: Specification/basic/overloading.tex:246 ("Applicability for Functionals with Varargs and Keyword Parameters"), Specification/basic/overloading.tex:222 ("Applicability to Dotted Method Calls"), Specification/basic/overloading.tex:362-367 (more specific, dotted methods), Specification/basic/conversions-coercions.tex:793 ("Coercions for Tuple and Arrow Types")
- precedent: the load check's reading of a dotted method with its receiver, ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Overload.java:38-41 at the base (Overload.MethodOverload), and methodPairValid's receivers read beside the parameter types, ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java:1361-1364; a domain's position read by `Useful.clampedGet(d, j).deRest()`, ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Coercions.java:441-442; a tuple's numerals converted element by element, ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java:3096-3098 at the base (bestMatchWithCoercion)
- deviation: the plain comparison reads a dotted method's receiver beside its parameter type as one tuple, where MethodOverload.getParams reads the receiver before each parameter; the two agree wherever both methods have as many parameters, and the flat form cannot compare a one-parameter method that takes the call's arguments as one tuple (section 5, decision 2); ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java:3547-3555
- deviation: generic dotted methods are read without their receivers at a call, as before (R-1271 stays; decision 1); ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java:3563-3566
- historical: ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java:1, ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Overload.java:1

## 1. What changed and why

Walk chose among the declarations that apply to a call by `FTypeTuple.moreSpecificThan` on their domains as declared (the team's line, `OverloadedFunction.java:837` at `a874948ac`; `moreSpecificDeclaration`, `OverloadedFunction.java:3511` at the base). Three readings were missing:

- A varargs declaration's domain is `[T...]`, a rest type that is a subtype of no tuple and of no plain type but `Any`, so beside `f(x: ZZ32)` neither declaration was more specific at `f(n)`, and the overloads' order ran `f(xs: Object...)` (R-1309).
- A dotted method's domain was read without its receiver, so at `x.m(n, n)` for `x: U` the subtrait's `m(xs: ZZ32...)` and the inherited `T.m(x: ZZ32, y: ZZ32)` were equal at the expansion, and the order of the object's methods ran either, an order that follows whether the run analysed the component or loaded it from walk's cache (R-1550). Where the arguments convert, as `w(xs: ZZ64...)` beside `w(x: ZZ64, y: ZZ64)` at two `ZZ32` values, the coerced comparison found the two equal and stopped, 'Ambiguous coercion'.
- A numeral's own coercion reached only a declaration with as many parameters as the one that fits the numerals at their default (`belowByNumerals`, its `domain.size() != asIsDomain.size()` guard), so `f(1, 2)` ran `f(a: Any, b: Any)` beside `f(p: (NN32, NN32))`, which the numerals reach element by element (R-1508).

The edit, in walk's choice at a call only (`OverloadedFunction.java`, between `addOverload` and `make`), and the receiver's one reading in `Overload.java`:

- `Overload.MethodOverload.withReceiver(mc, params)` (`Overload.java:43-52`): the parameter types with the receiver, the type that declares the method, first. MethodOverload's constructor, the load check's reading, calls it, and so does the choice.
- `atCall(f, inf, n, receiver)` (`OverloadedFunction.java:3535-3556`): a declaration's parameter types as a call of `n` arguments compares them: one tuple parameter as its elements (`getNormalizedDomain`), a varargs parameter at its expansion to the call's arguments; for two dotted methods, the receiver first and the parameter type, the tuple of those, second.
- `plainDottedMethod(f)` (`OverloadedFunction.java:3558-3566`): a dotted method without static parameters of its own, the methods whose receivers the choice reads.
- `moreSpecificDeclaration` (`:3517-3533`) compares `atCall` domains, with receivers where both declarations are plain dotted methods; `preferredDeclaration` (`:3311`) and `bestMatchInternal` (`:3268`) pass the call's number of arguments.
- `coercedMoreSpecific` (`:3214-3218`) reads the receivers of two plain dotted methods, element by element as that comparison reads every domain.
- `belowByNumerals` (`:3023`, `:3031-3038`) admits an overload of one tuple parameter that takes the call's arguments as one tuple, its numerals converted element by element by `Coercions.coercionFor`'s tuple coercion, the guard reading normalized domains; a choice that converts such a tuple is not kept in the dispatch cache, as `bestMatchWithCoercion` does for a tuple of numerals. The skeptic's fix `a72e2d6a8d` admits such a tuple only where each element that the pair type does not take as it is is a numeral (`numeralsAlone`, after `argsMatchTypes`): the first form converted a `ZZ32` value beside the numeral too, so `wideFirst(z, 1)` ran `wideFirst(p: (ZZ64, NN32))` beside `wideFirst(a: Any, b: Any)`, against P-46 and the compiled path (`SKEPTIC.md`). `mostSpecificThroughOthers(applicable)` (`:3156-3169`) compares the overloads below by their normalized domains, so a pair parameter ranks beside a declaration of two parameters.

R-1309's expected failure is promoted, `git mv tests/XXXVarargsBesidePlainWalk.fss tests/VarargsExpansionDispatch.fss`, its component line changed, no other line; git reads it as a rename (`git diff -M --name-status 2350a5d511 HEAD`: 'R090 ProjectFortress/tests/XXXVarargsBesidePlainWalk.fss ProjectFortress/tests/VarargsExpansionDispatch.fss'). `tests/ReturnRuleTupleInstanceRefused.test`'s key reads the checker's line-broken words, `should be a subtype of the\\s+return type of`.

Commits on `wip/rung-walk-choice-varargs-numerals`: `3e84408344` N1 (test first), `49efec9beb` N6, `9255cf8dd5` R-1550's test, `397b4c7b1b` its coerced case, `9196206c40` the choice and the promotion, `2c8b3d6ba1` the key, `1fbb3c7f87` the receiver beside the parameter type as one tuple (section 5, decision 2), `b316e1f63a` this report, `f434896400` the promoted file's comment restored (decision 7).

## 2. The tests, failing and passing

Every run below is from the worktree's root after the skill's setup lines; `H=explorations/compile-ladder/rung-inference-walk/harness-one.sh`.

**N1 (R-1508), test first.** On the base's code (HEAD `2350a5d511`, nothing built since the seeding), 10:01 UTC:

    echo "Expected failure: the harness reports NumeralMostSpecificWalk red (FAILURES!!!, Tests run: 1, Failures: 1): walk runs onePair(a: Any, b: Any) at onePair(1, 2), so the assert of \"pair\" fails, its message naming 'any'."
    $H $PWD/tmp/.../h-n1 ProjectFortress/tests/NumeralMostSpecificWalk.fss
    FAIL: J3/0:any =/= J4/0:pair; conversions-coercions.tex, section "Coercions for Tuple and Arrow Types": the numerals reach one pair parameter element by element
    FAILURES!!!
    Tests run: 1,  Failures: 1,  Errors: 0

**N6, no test first.** Its three asserts stand before N1's, so a base run reaches them; on the base (HEAD `3e84408344`, the base's code) the file failed at N1's assert alone, 'FAIL: J3/0:any =/= J4/0:pair', so N6 passed there. After the fix the whole file passes (below).

**R-1550's case, test first, from walk's cache.** Two calls of the harness with one scratch folder, on the base's code (HEAD `49efec9beb`):

    echo "First call, from an empty cache, which analyses the program: expected to pass (OK (1 test)), since a run that analyses the component runs U's varargs m (R-1550's notes); it fills the cache for the second call."
    $H $PWD/tmp/.../h-dot ProjectFortress/tests/DottedVarargsMethodChoiceWalk.fss
    # harness-one 2026-12-19T10:02:06Z; tree 49efec9beb; ... FORTRESS_THREADS=4; cache empty
    FAIL: J9/0:T.m(x, y) =/= J10/0:U.m(xs...); x.m(n, n) at x: U runs U's varargs m
    FAILURES!!!

    echo "Expected failure: second call, from the cache that the first call filled (its first line 'cache filled'): the harness reports DottedVarargsMethodChoiceWalk red, FAILURES!!!, at the assert of x.m(n, n), 'J9/0:T.m(x, y) =/= J10/0:U.m(xs...)': walk runs T's plain m."
    $H $PWD/tmp/.../h-dot ProjectFortress/tests/DottedVarargsMethodChoiceWalk.fss
    # harness-one 2026-12-19T10:02:21Z; tree 49efec9beb; ... FORTRESS_THREADS=4; cache filled
    FAIL: J9/0:T.m(x, y) =/= J10/0:U.m(xs...); x.m(n, n) at x: U runs U's varargs m
    FAILURES!!!

The first call failed too, against my echoed expectation of a pass: in this program the object's methods came in the order that runs `T.m` in an analysing run as well, where W1's probe printed `U.var` in such runs. The defect shows either way; the second call is the run from the cache that the section asks for.

**The coerced case, test first** (`x.w(n, n)` over `ZZ64`, added in `397b4c7b1b`). On the base's code, a copy of the program without the two `m` asserts, so that the run reaches `x.w`:

    echo "Expected failure: ... the harness reports the copy red, FAILURES!!!, with 'Ambiguous coercion' at x.w(n, n), ..."
    $H $PWD/tmp/.../h-w tmp/.../wonly/DottedVarargsMethodChoiceWalk.fss
    Ambiguous coercion, args = (3: ZZ32,3: ZZ32), applicable with coercion = {coerced w(x:FortressLibrary.ZZ64,y:FortressLibrary.ZZ64):FortressLibrary.String...,coerced w(xs:FortressLibrary.ZZ64...):...
    FAILURES!!!
    Tests run: 1,  Failures: 1,  Errors: 0

**V3 (R-1309), its expected failure as it stands.** On the base's code:

    echo "Expected failure: tests/XXXVarargsBesidePlainWalk.fss as it stands: its program fails under walk on the base ('varargs =/= ZZ32'), which the harness reports green as an XXX test, OK (1 test)."
    $H $PWD/tmp/.../h-v3 ProjectFortress/tests/XXXVarargsBesidePlainWalk.fss
    FAIL: J7/0:varargs =/= J4/0:ZZ32; f(n: ZZ32 = 3)
     OK Saw expected exception
    OK (1 test)

After the fix was built, the same call: ' Missing expected failure', 'FAILURES!!!'. Then the promotion; the plain-named file under the old code (`old-fortress.sh /home/user/fortress-base42b <tmp>/old-caches VarargsExpansionDispatch.fss`): 'FAIL: J7/0:varargs =/= J4/0:ZZ32; f(n: ZZ32 = 3)', exit 1.

**The last runs, on the final code** (the code state committed as `1fbb3c7f87`, built; the harness line names HEAD `2c8b3d6ba1`, the edit then uncommitted):

    $H $PWD/tmp/.../h-q ProjectFortress/tests/QuickCheckTest.fss ProjectFortress/tests/NumeralMostSpecificWalk.fss ProjectFortress/tests/VarargsExpansionDispatch.fss ProjectFortress/tests/ReturnRuleTupleInstanceRefused.fss ProjectFortress/tests/ReturnRuleTupleInstanceRefused.test
    OK (4 tests)
    $H $PWD/tmp/.../h-dot2 ProjectFortress/tests/DottedVarargsMethodChoiceWalk.fss    # cache empty
    OK (1 test)
    $H $PWD/tmp/.../h-dot2 ProjectFortress/tests/DottedVarargsMethodChoiceWalk.fss    # cache filled
    OK (1 test)

**The system suite**, once after the last edit, on `1fbb3c7f87`: `ant testSystem`, 'BUILD SUCCESSFUL', 'Total time: 5 minutes 32 seconds'; its shards 'Tests run: 260, Failures: 0', 'Tests run: 282, Failures: 0', 'Tests run: 280, Failures: 0', 'Tests run: 263, Failures: 0'. Its first run, on `2c8b3d6ba1`, was red at `tests/QuickCheckTest.fss` alone (section 5, decision 2), which the commit `1fbb3c7f87` repaired.

**The demos**, after the last edit of code, on `1fbb3c7f87`: the demo driver of `rung-team-demos/REPORT.md`, "13. Commands worked out", saved as `tmp/run-demos.sh`, `bash tmp/run-demos.sh tmp/demos`: 'demos: 52 run, 52 reached their end', 'EXIT=0'.

## 3. The compiled runs (section step 7, and brief step 10)

The gate's driver over a list of my own, `explorations/coordinator/tools/suite-compiled/run.sh <list> - <work> <out>`, under the one library, on `2c8b3d6ba1` (the later commit `1fbb3c7f87` edits walk's `OverloadedFunction.java` alone, which no compile reads):

    LISTED	2	PASS 2	FAIL 0	LEAVES 0	GONE 0
    tests/VarargsExpansionDispatch.fss	one	listed	PASS
    tests/ReturnRuleTupleInstanceRefused.fss	one	listed	PASS	refused at compile as its .test names

The respelled key, judged as step 7 judges it (`judge.unmet`, the command of `reviews/dispatch-edge-suite-2026-12-17.md`, section 9) against that compile's output, whose lines read '... should be a subtype of the' and, on the next line, '    return type of [\T\]T->Box[\T\] @ ...': the key before, `...|should be a subtype of the return type of).*`, unmet (the judge returns the key); after, `...|should be a subtype of the\\s+return type of).*`, met (`None`). Walk's harness still meets the key's first half (the `h-q` run above).

The two other programs, by the same driver on `1fbb3c7f87`:

    LISTED	2	PASS 1	FAIL 1	LEAVES 0	GONE 0
    tests/NumeralMostSpecificWalk.fss	one	listed	PASS
    tests/DottedVarargsMethodChoiceWalk.fss	one	listed	FAIL	compile exit 255: File DottedVarargsMethodChoiceWalk.fss has 3 errors.

`NumeralMostSpecificWalk`, on step 7's list under the one library, passes with N1 and N6. `DottedVarargsMethodChoiceWalk` is off the list (fork X28): the checker refuses its three calls, 'Ambiguous method invocation U.m: ... none is more specific than every other: (ZZ32, ZZ32)->String; (ZZ32...)->String.', the same at `O.m`, and 'Ambiguous coercion in method invocation U.w: ... (ZZ64, ZZ64)->String; (ZZ64...)->String.' Read against the specification: each call has one most specific declaration, the varargs one, whose receiver `U` lies below `T` (`basic/overloading.tex`, "Applicability to Dotted Method Calls" and the definition of more specific, `:362-367`; `advanced/overloading.tex:539-542`: `T.m` applies to every call that `U.m` expanded at two arguments takes, and not the other way round). So the refusal is R-1553's defect; the third, with coercion, is the same case, given to R-1553's notes (record.md). The program does not join step 7's list.

## 4. Where the fix belongs, and the precedent search

The map gives walk's dispatch to `OverloadedFunction.bestMatch` (`explorations/coordinator/map/spec-to-implementation.md:214`, `:357`; `modules-and-phases.md:371`). The section confines the edit to the choice at a call (fork X19), and the receiver's reading to Overload.MethodOverload's.

Precedents searched:

- The receiver: MethodOverload prepends `mc.getDefiner()` (`Overload.java:40` at the base); the load check's `methodPairValid` reads `getDefiner()` of the two methods beside their parameter types (`OverloadedFunction.java:1361-1364`), and `methodOverlapCovered` and `methodMeetCovered` read it for a third (`:1406-1413`, `:1847-1854`). The choice now calls `withReceiver`. Those load-check reads are W1's side (fork X19) and stay.
- The expansion: the tree reads a varargs declaration's j-th position by `Useful.clampedGet(d, j).deRest()` in seven places of the choice and the coercions (`OverloadedFunction.java:3004`, `:3028`, `:3100`, `:3380`, `:3602`; `Coercions.java:441-442`, `:538`); `atCall` builds the expansion by the same idiom. The load check's expansion is index arithmetic in `OverloadComparisonResult` (`OverloadedFunction.java:344-425`), W1's.
- The pair parameter: `SingleFcn.getNormalizedDomain` reads one tuple parameter as its elements (`SingleFcn.java:53-63`), the reading of `Overload.getParams`; `Coercions.coercionFor` converts a tuple element by element (`Coercions.java:65-67`), as `bestMatchWithCoercion` uses it (`OverloadedFunction.java:3096-3098` at the base).

No precedent repaired the same defect in this file: the choice's comparisons were `moreSpecificDeclaration`, `coercedMoreSpecific`, `belowByNumerals` with `mostSpecificThroughOthers`, and `bestMatchForNumerals`' order between the declaration that fits as written and the one at the default; the first four are edited, the fifth (`:2949-2953`) compares two declarations that both take the numerals as written and is left.

Ways the language and the tree offer, and the choice, are in section 5.

## 5. Decisions

1. **The receiver is read between two dotted methods without static parameters of their own** (`plainDottedMethod`). Ways not taken: (a) every dotted method, generic ones too, which reaches R-1271's call: read in `methodDeclaredBelow` it fixes R-1271, a row beyond the section (fork X3), whose expected failure would turn red; read only at the instance comparison it makes R-1271's call run either method by the overloads' order (`(Om, Number)` against `(Tm, ZZ32)`), against P-181; (b) the receivers read by making the object's overloads MethodOverloads (`Constructor.addMethodsToEnv`, `OverloadedMethod`), files outside the section. The load check reads the same restriction: `methodPairValid` reads a pair both generic or both without static parameters (`OverloadedFunction.java:1355-1359`).
2. **In the plain comparison, the receiver beside the parameter type as one tuple; in the coerced comparison, element by element.** The first form (`9196206c40`) gave the flat list of MethodOverload.getParams to `moreSpecificThan`; then `Map.member(x: Key)`, which takes `member(k, 0)`'s two arguments as one tuple, and `member(x: Key, v: Val)` were `(Map, Any)` against `(Map, Any, ZZ32)`, no longer ordered, and the first ran: `tests/QuickCheckTest.fss` failed in `ant testSystem`, 'Failed to find any matching overload, args = (Nothing[\ZZ32\],1: ZZ32)' at `Library/QuickCheck.fss:1082`. `1fbb3c7f87` gives `withReceiver` the parameter type as one tuple, as `moreSpecificThan` compares a domain as one tuple type, and as `methodPairValid` reads the receivers beside the parameter types. The coerced comparison keeps the flat form, since `Coercions.moreSpecific` reads every domain position by position, coercion-aware. Way not taken: the flat form with a one-parameter method's tuple spread to the call's count, which reads `Any` as `(Any, Any)` and needs a rule of its own.
3. **The coerced comparison reads the receivers too**, with its own case in the new test (`x.w`). Way not taken: the plain comparison alone, which leaves the same cause stopping a converting call with 'Ambiguous coercion'.
4. **A numeral reaches a pair parameter by the normalized-domain guard in `belowByNumerals`, not by `atCall`.** `atCall` there would also expand a varargs declaration and fix R-1509's walk half (`f(1, 2)` beside `f(xs: NN32...)`), the dispatch suite's N2, which the section gives to a later rung with its compiled half, its home being on step 7's list. Ways not taken: `atCall` in `belowByNumerals`; the size guard dropped, which admits the same declarations but says less. The guard reads one tuple parameter as its elements, the reading of `Overload.getParams`; R-1509's answer is unchanged (section 6).
5. **A choice that converts a tuple of numerals is not cached**, as `bestMatchWithCoercion` does (`:3096-3098` at the base). Way not taken: `Numerals.ownCoercionFrom` element by element, more precise and more code, the tuple's elements being the call's own keyed arguments.
6. **N6 reuses the file's `k` and `same`**, which are the design's `k` and `kk`; its asserts stand before N1's so that a base run reaches them. Way not taken: new names for the same declarations, a case held twice.
7. **The promoted file keeps its comment**, its component line alone renamed, so that git reads the promotion as a rename (90 % alike) and the gate's step 7 judges the listed program under its new name (`suite-compiled/run.sh`, its renames). The first form (`9196206c40`) widened the comment to name the varargs family, and git then read a deletion and an addition; `f434896400` restored it. Way not taken: the widened comment, which the family's later cases can carry when they come.
8. **The promotion after the fix**, as the section's step 4 orders it; the skill's order (`tests-writing.md`, "Promoting an XXX test") renames first. The brief holds; the plain-named file was also run on the old code (section 2).
9. **The expansion built in `atCall` by the tree's position idiom**, and `Coercions.moreSpecific` left reading positions itself. Way not taken: `Coercions.moreSpecific` rewritten over `atCall` lists, which changes the coercion comparison beyond the section's need.

## 6. Programs run old against new

Each probe twice from one private caches folder, the old code by `old-fortress.sh /home/user/fortress-base42b <tmp>/old-caches`, the new by `bin/fortress` with `FORTRESS_CACHES` a fresh folder, on `1fbb3c7f87`:

| probe | row | base, both runs | final, both runs |
|---|---|---|---|
| `DeVarargsBesideGenericOne` | R-1505 | `f[T](x: T)` at all five calls | the same |
| `DeVarargsBesideTwoAny` | V4 | varargs, `(Any, Any)`, varargs, varargs, varargs | the same |
| `RvVarargsValidTwin` | V15 | ZZ32s, Strings, ZZ32s, Strings | the same |
| `DeNumeralVarargs` | R-1509 | `f(1, 2)`: `(Any, Any)`; `f(a, a)`: `(Any, Any)`; `f(1)`: varargs | the same |
| `DottedVarargsConverseCall` | R-1550's converse | T.var, T.var, U.two | the same |
| `DeNumeralTupleParam` | R-1508 | (by the test) | `f(1, 2)`: `f(p: (NN32, NN32))`; `f(a, a)`: `(Any, Any)` |
| `DottedVarargsTwoArgumentCall` | R-1550 | (by the test) | U.var, U.var |

No neighbour's answer changed but `DottedVarargsConverseCall`'s third call, `x.m(n, n)`, which the base runs either way (R-1550's notes): the skeptic's two base runs from one caches folder printed `T.var` then `U.two`, and two runs of the final code `U.two` each (`SKEPTIC.md`). R-1308's program, `one_library_tests/XXXOneLibraryCrossComponentVarargsReach.fss` with its two apis copied to one folder, under walk: 'REACHED', 'PASS' on the base and on the final code.

## 7. Sentences of the specification made false

None. `grep -rn '~1309\|~1508\|~1550' Specification --include=*.tex` prints nothing; the notes on the interpreter in `basic/overloading.tex:346-348`, `advanced/overloading.tex:640-643`, `basic/conversions-coercions.tex:729-738` and Appendix I's lines on dotted methods (`appendices/changes.tex:3201-3206`, row 1271, which still holds) and on numerals (`appendices/changes.tex:5715-5790`) say nothing that the change makes false. `appendices/changes.tex:5734-5736` ("It converts a numeral at a parameter of the declaration that a call chooses, also one passed through a tuple or a varargs parameter, element by element") holds and now also holds for the choice of a pair parameter.

One sentence reads otherwise if taken literally, though the change does not make it false: `Specification/basic/overloading.tex:365-367`, "Similarly, a declaration $\Ps_0.\f(\Ps)$ is more specific than a declaration $\Qs_0.\f(\Qs)$ if $\Ps_0 \strictsubtype \Qs_0$ and $\Ps \strictsubtype \Qs$." Read with both relations strict, it does not order `U.m` over `T.m` at the expansion, whose parameter types are equal. The text whole orders them: the Meet Rule for Dotted Methods compares the pair "$(\Ps_0, \Ps)$" (`advanced/overloading.tex:418-420`), which here needs no meet, and "Restrictions on the definition of overloaded functionals ... guarantee that among all applicable declarations, one is more specific than all the others" (`basic/overloading.tex:370-373`); `advanced/overloading.tex:539-541` defines more specific by applicability, by which `T.m` applies to every call that `U.m` takes at two arguments and not the other way round. The record reads it so (R-1550, R-1553, F-435). The sentence's wording, "$(\Ps_0, \Ps) \strictsubtype (\Qs_0, \Qs)$", is a settled fix for a specification rung (forCurator).

## 8. Points to report

- The tests: section 2 (each failing on the base with its echo, passing after; N6 before and after; R-1550's case failing from the cache, passing in two runs, the second from the cache).
- The choice as made: `OverloadedFunction.moreSpecificDeclaration`, `atCall`, `plainDottedMethod`, `coercedMoreSpecific`, `belowByNumerals`, `mostSpecificThroughOthers(applicable)`, `preferredDeclaration`, `bestMatchInternal`; `Overload.MethodOverload.withReceiver` (section 1).
- The promotion: `tests/XXXVarargsBesidePlainWalk.fss` to `tests/VarargsExpansionDispatch.fss` (`9196206c40`).
- The walk probes of R-1505 and R-1509 before and after: unchanged (section 6).
- The renamed program and ReturnRuleTupleInstanceRefused compiled on the one library: PASS, PASS; the key unmet before, met after (section 3).
- The drift check's places: section 9.
- Open rows citing an edited file beyond the section: section 10.
- STAGE_BLIND: every path the rung changes is under `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/`, `ProjectFortress/tests/` or `explorations/`: `interpreter/evaluator/values/OverloadedFunction.java`, `interpreter/evaluator/values/Overload.java`, `tests/NumeralMostSpecificWalk.fss`, `tests/DottedVarargsMethodChoiceWalk.fss`, `tests/VarargsExpansionDispatch.fss` (from `tests/XXXVarargsBesidePlainWalk.fss`), `tests/ReturnRuleTupleInstanceRefused.test`, and this folder. Neither the count stage nor the distance stage can move; neither ran. No file beyond those the section names; `Coercions.java` is not edited.
- Beyond the section's list, a finding: the coerced variant of R-1550's cause ('Ambiguous coercion'), fixed with its case in the new test; and its checker half, given to R-1553's notes.

## 9. The drift check's places

Decision sites the diff adds or widens, all of the kind "the declaration that a call runs":

- `OverloadedFunction.atCall` (`:3535-3556`, new): a declaration's domain at a call. Searched for the other readings: the position idiom `clampedGet(d, j).deRest()` (section 4, seven places, each reading one position for applicability or conversion, not a comparison of two declarations, except `Coercions.moreSpecific`, kept, decision 9); `getNormalizedDomain` (`SingleFcn.java:53`, called); the load check's expansion (`OverloadedFunction.java:344-425`, W1's).
- `OverloadedFunction.plainDottedMethod` (`:3558-3566`, new): which methods are read with receivers. The load check's restriction is `methodPairValid`'s (`:1355-1359`), the same split, written there in its own terms.
- `Overload.MethodOverload.withReceiver` (`Overload.java:43-52`, new): the receiver is `getDefiner()`. Other places that read a dotted method's receiver: `OverloadedFunction.java:1361-1362`, `:1406-1407`, `:1413`, `:1847-1848`, `:1854` (the load check, W1's side; moving them into `withReceiver` edits declarations outside the section, so they are reported for the batch after, not moved).
- `moreSpecificDeclaration` (`:3517-3533`), `coercedMoreSpecific` (`:3205-3221`), `belowByNumerals` (`:3023`, `:3031-3038`), `mostSpecificThroughOthers(applicable)` (`:3156-3169`): widened. The compiled checker's choice (`Functionals.scala`, `STypesUtil.scala`) is the other path's, out of scope.

## 10. Open rows that cite an edited file, and why each stays

`ledger.py find --open --all --cites` on each edited file:

- `OverloadedFunction.java`, rows citing the load check (`:226-2773`, W1's side by fork X19): R-416, R-97, R-539, R-697, R-779, R-785, R-787, R-788, R-806, R-893, R-999, R-1044, R-1187, R-1221, R-1270, R-1289, R-1503, R-1549, R-1551, R-615, R-611. They stay: the section confines the rung to the choice (X3, X19).
- `OverloadedFunction.java`, rows on the choice: R-1271 (generic dotted methods' receivers; decision 1, X3); R-384 (an eager error message in `EvaluatorBase`, walk's speed, which the skill leaves); R-589 (the inference's bound, `EvaluatorBase.inferByUnification`); R-1016 (a design limit of walk, which has no static types); R-458 (the library's predicate fusion). None is the section's.
- `XXXVarargsBesidePlainWalk.fss`: R-1309 (closes) and R-1308 (the compiled path's; its notes' sentence on walk becomes false and is rewritten, record.md).
- `NumeralMostSpecificWalk.fss`: R-1508 (closes). `Overload.java`, `ReturnRuleTupleInstanceRefused.test`: none.

## 11. Defects and their homes

- R-1309, walk's varargs beside a plain declaration: home 1, `tests/VarargsExpansionDispatch.fss`.
- R-1508, numerals through one pair parameter: home 1, `tests/NumeralMostSpecificWalk.fss`.
- R-1550, a dotted call's choice without receivers, and its coerced form ('Ambiguous coercion', found here): home 1, `tests/DottedVarargsMethodChoiceWalk.fss`.
- The checker's coerced form of R-1553, 'Ambiguous coercion in method invocation U.w': home 3, R-1553's notes (the same row's case, record.md); its program is the walk test above, off step 7's list.
- The first form's regression, `Map.member`'s one-parameter overload chosen at two arguments: never landed; `tests/QuickCheckTest.fss` holds it (its classifying properties reach `freqmap.member(collected, 0)` in every run).

## 12. For FACTS, commands, rules

FACTS: record.md. Commands: the judge's one-liner of `reviews/dispatch-edge-suite-2026-12-17.md`, section 9, to read a key before and after against one compile output. Rules for the skills: a `.test` key that names the checker's words must allow the checker's line break, as `\\s+` (record.md).

## 13. Items left open

- Settled fix, for the gather or the batch after: the line `tests/ReturnRuleTupleInstanceRefused.fss	one` in `explorations/compile-ladder/gate/suite-compiled.tsv` (M2's file in this run). The program passes the gate's driver under the one library with the respelled key (section 3), but step 7 tries as a candidate only a `.fss` that the batch added, changed or renamed (`explorations/coordinator/tools/suite-compiled/run.sh:48-54`), and this rung changed its `.test` alone.
- Settled fix, for a specification rung: `Specification/basic/overloading.tex:365-367` worded as the pair, "$(\Ps_0, \Ps) \strictsubtype (\Qs_0, \Qs)$", as the text whole reads it (section 7).
- Settled fix, for the batch after (the drift check): the load check reads a dotted method's receiver by `getDefiner()` itself at `OverloadedFunction.java:1361-1362`, `:1406-1407`, `:1413`, `:1847-1848`, `:1854`, beside `Overload.MethodOverload.withReceiver`; moving them edits W1's side of the file (fork X19).

