<!-- Climb batch 42, run 2 (42b), rung W2: the skeptic's check of walk's choice at a call (R-1309, R-1508, R-1550), its one fix, its corrections and its verdict. -->

# Rung W2: the skeptic's check

Head judged: `d9d1f3a609`, the worker's last commit. Head after: the commit of this file. One launch of the skeptic worked the rung; no earlier `SKEPTIC.md` was on the branch.

Verdict: **approved**. The change does what the section asks; one defect of its tuple reach is fixed (settled by P-46), the record is corrected in three places, and one pre-existing case of R-1508's words that the rung leaves is filed as NEW-W2-1.

## 1. The stages

Neither stage ran, and none had to: `git diff --name-only 2350a5d511c4210636eaf4522940b0dbe9884a6d...HEAD` lists only `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java`, `.../values/Overload.java`, four files of `ProjectFortress/tests/` and files under `explorations/` (STAGE_BLIND). No table to read against the worker's files.

## 2. The goal and its tests first

A program observes each of the three goals (a call's answer), so each test had to come first. Read in the worker's transcript (`agent-a6543e2db5992aae2.jsonl`), by time and call id:

- N1, `10:01:05` (`5QWy86`): its `Expected failure:` line echoed in the command, then `harness-one.sh .../h-n1 ProjectFortress/tests/NumeralMostSpecificWalk.fss` on tree `2350a5d511`, 'cache empty': 'FAIL: J3/0:any =/= J4/0:pair; ...', 'FAILURES!!!', 'Tests run: 1,  Failures: 1,  Errors: 0', as echoed.
- N6, `10:01:43` (`6s9N45`): the file red at N1's assert alone, so N6's three asserts passed on the base, as a case that passes today must.
- R-1550, `10:02:06` (`RhHBMa`, 'cache empty') and `10:02:21` (`q3yQwa`, 'cache filled', after its `Expected failure:` line): 'FAIL: J9/0:T.m(x, y) =/= J10/0:U.m(xs...); x.m(n, n) at x: U runs U's varargs m', 'FAILURES!!!' at both calls. The first call's echo expected a pass; REPORT.md says so; the second call, from the cache, is the one the section asks for.
- The coerced case, `10:05:07` (`EY21rG`): 'Ambiguous coercion, args = (3: ZZ32,3: ZZ32), ...', 'FAILURES!!!', before the first edit of code at `10:05:52` (`nsRuNg`) and the first build at `10:06:38`.
- V3 as it stands, `10:02:37` (`irqhz5`): 'OK Saw expected exception', 'OK (1 test)'.
- The pass, `10:22:08` (`kFDeZe`), after the last edit of code (`10:21:22`, `6JTxNG`) and its build (`10:21:36`, 'BUILD SUCCESSFUL'): 'OK (4 tests)' for QuickCheckTest, NumeralMostSpecificWalk, VarargsExpansionDispatch and ReturnRuleTupleInstanceRefused; 'OK (1 test)' twice for DottedVarargsMethodChoiceWalk, 'cache empty' then 'cache filled'.

The promotion keeps the file's comment and changes its component line alone (`git diff -M --name-status 2350a5d511 HEAD`: 'R090 ProjectFortress/tests/XXXVarargsBesidePlainWalk.fss ProjectFortress/tests/VarargsExpansionDispatch.fss'), as the section's step 4 allows. The respelled key needs no failing run; walk's harness meets it on the head (`h-q`, and my `h-own` below).

## 3. The diff, read against the section and the decisions

- `atCall` reads a varargs declaration at its expansion to the call's count and one tuple parameter as its elements; `moreSpecificDeclaration` compares two plain dotted methods as (receiver, parameter tuple). That is the section's step 4 and `basic/overloading.tex`, "Applicability for Functionals with Varargs and Keyword Parameters" and "Applicability to Dotted Method Calls". The tuple form equals `Overload.MethodOverload`'s flat form wherever the two parameter lists have one length, since a tuple type is a subtype of another element by element (`FTypeTuple.subtypeOf`); it differs only where a one-parameter method takes the call's arguments as one tuple, where the flat form cannot compare at all (the worker's decision 2, its QuickCheckTest run).
- `coercedMoreSpecific` reads the receivers flat, as `Coercions.moreSpecific` reads every domain position by position; at one length the two forms agree.
- `belowByNumerals` admits a tuple of numerals at a pair parameter. **Defect, fixed (below):** it took the tuple by `Coercions.coercionFor`, which converts each element by any one coercion (`Coercions.admits`, `Coercions.java:209-223`), so a value beside the numerals converted too. P-46: "A conversion only makes a call possible: it never changes which declaration runs when one already fits, except a numeral's own conversion"; the method's own comment says "every other argument as it is".
- Where I differ from the worker's account: its decision 4 says that dropping the size guard "admits the same declarations". It does not: without the guard, `g(p: (NN32, NN32))` beside `g(p: Any)` would be admitted at `g(1, 2)` (normalized sizes 2 and 1), which P-46 asks for and which walk does not do on the base or on the head (NEW-W2-1). The guard as the worker left it keeps the base's reach for two parameters, which the section's words, "as it reaches one of two parameters", ask for; so the case is a row, not a fix here (below, section 7).

## 4. Where the fix belongs, and the precedent

The worker's precedents are right and cited at lines that say what it claims (each opened with `sed -n`): `Overload.java:38-41` at the base prepends `getDefiner()`; `OverloadedFunction.java:1355-1364` splits plain from generic pairs and reads both receivers; `Coercions.java:441-442` reads a position by `clampedGet(...).deRest()`; `OverloadedFunction.java:3096-3098` at the base keeps a tuple of numerals out of the dispatch cache. My fix follows `argsMatchTypes` (`OverloadedFunction.java:3599-3613`) for an element taken as it is, and the loop of `belowByNumerals` (`:3027-3044`), which refuses an argument that is no numeral and does not fit, for each element of the tuple.

## 5. The tests read against the specification

- `VarargsExpansionDispatch`: `f(n)` at `ZZ32` beside `f(xs: Object...)` runs `f(x: ZZ32)`, since `ZZ32` lies strictly below `Object` at the expansion to one argument. Compiled on the one library (old code, base build): compiles, runs clean; the base's `XXXVarargsBesidePlainWalk` the same.
- `NumeralMostSpecificWalk`: N6 (`k(4294967295)` NN32, `k(4294967296)` Any, `same(1, 4294967296)` Any) and N1 (`onePair(1, 2)` the pair, `onePair(z, z)` Any) as the section and P-46 give them; my `wideFirst(z, 1)` Any by P-46. Compiled on the one library, the base's file and the head's each print 'PASS', exit 0: the checker accepts every pair and agrees on every case.
- `DottedVarargsMethodChoiceWalk`: the receiver `U` lies below `T`, so `U`'s varargs `m` and `w` are more specific at two arguments (R-1550, R-1553, F-435; `advanced/overloading.tex`, "The Meet Rule for Dotted Methods" reads the pair). The checker refuses its three calls (R-1553, the worker's driver run), which is why the program is off step 7's list (fork X28). One comment line, citations by file and section.

## 6. My programs

Each under walk on the old code (`old-fortress.sh /home/user/fortress-base42b <tmp>/old-caches-sk P.fss`) and the rung's (`bin/fortress P.fss`, a private `FORTRESS_CACHES`), `FORTRESS_THREADS=1`; compiled by the old code, which the rung does not change. The diff adds no mutable state, field, atomic block or library write, so no four-thread column; the harness runs above are at four threads.

- `SkTupleValueCoercion`: `pp(p: (ZZ64, NN32))` beside `pp(a: Any, b: Any)`, `qq(a: ZZ64, b: NN32)` beside `qq(a: Any, b: Any)`. Walk, base: 'pp(z, 1) = any', 'qq(z, 1) = any', 'pp(1, 1) = any'. Walk, worker's head: 'pp(z, 1) = pair', 'qq(z, 1) = any', 'pp(1, 1) = pair'. Compiled, prelude and one library: 'pp(z, 1) =  any', 'qq(z, 1) =  any', 'pp(1, 1) =  pair'. Walk, `a72e2d6a8d`: 'pp(z, 1) = any', 'qq(z, 1) = any', 'pp(1, 1) = pair'. The defect, and the fix.
- `SkNumeralPairSibling`, `SkNumeralTwoSibling` (committed as `probes/NumeralPairBesideAnyParam.fss`): walk, base and head alike: 'g(1, 2): g(p: Any)', 'h(1, 2): h(p: Any)'. Compiled, both libraries: 'Error trying to close method scope' (R-1080); `FORTRESS_LIBRARY=one fortress typecheck` exits 0. NEW-W2-1.
- `SkOverrideWiden` (`override m(x: Any)` in a subtrait over `T.m(x: ZZ32)`): 'U.m(Any)' at `x.m(n)` and `O.m(n)`, base and head.
- `SkPlainBesideVarargsTail` (`f(x: ZZ32)` beside `f(x: ZZ32, xs: ZZ32...)`), `SkEmptyBesideVarargs` (`g()` beside `g(xs: ZZ32...)`): refused at load on base and head, 'Overloading of ...', so the expansion's ties at these counts cannot reach a call.
- `SkDottedTupleParam` (`T.m(p: (ZZ32, ZZ32))`, `U.m(x: ZZ32, y: ZZ32)`): 'U.m(x, y)' base and head.
- `SkGenericTraitDotted` (`Bx[\E\].m(x: E, y: E)`, `VBx[\E\].m(xs: E...)`, `object Ob extends VBx[\ZZ32\]`): base 'Bx.m(x, y)', head 'VBx.m(xs...)', at `x.m(n, n)` and `Ob.m(n, n)`: the receiver rule reaching a generic trait's plain methods, as it must.
- `SkVarargsBesideAny` (`f(xs: ZZ32...)` beside `f(x: Any)`): 'varargs' at `f(n, n)`, `f(t)` for a pair `t`, `f(n)`; 'any' at `f(s)`; base and head.
- `SkDottedNumeralPair` (`T.m(a: Any, b: Any)`, `U.m(p: (NN32, NN32))`): base 'x.m(1, 2) = T.m(a, b)', head 'x.m(1, 2) = U.m(p)'; 'T.m(a, b)' at `x.m(n, n)` on both. P-46 and the receiver both give `U.m(p)`.
- `SkDottedNumeralTie` (`T.m(a: Any, b: Any)`, `T.m(p: (NN32, NN32))`, `U.m(a: NN32, b: NN32)`): 'U.m(a, b)' at `x.m(1, 2)` and `x.m(u, u)`, base and head.
- The programs of `compiler_tests/` and `one_library_tests/` whose names name the mechanism (varargs, dotted, receiver, tuple parameter, overloaded method, most specific, numerals in a tuple or pair): 65 programs, each under walk, old and new; the outputs, paths aside, are identical for all 65 (49 exit 0 on both, 16 non-zero on both).
- `tests/MapTest.fss` (`Map.member(x)` and `member(x, v)`, the library's dotted methods that the worker's first form broke): exit 0 and the same output on base and head.
- The neighbours, each twice from one private caches folder, base and `a72e2d6a8d`: `DeVarargsBesideGenericOne` `f[T](x: T)` at all five calls; `DeVarargsBesideTwoAny` varargs, `(Any, Any)`, varargs, varargs, varargs; `RvVarargsValidTwin` ZZ32s, Strings, ZZ32s, Strings; `DeNumeralVarargs` `(Any, Any)`, `(Any, Any)`, varargs; `RvNumeralBeyondRange` nn32, any, any, nn32: each the same on both. `DeNumeralTupleParam`: base `f(a: Any, b: Any)` at `f(1, 2)`, head `f(p: (NN32, NN32))`. `DottedVarargsTwoArgumentCall`: base 'T.two' twice, head 'U.var' twice. `DottedVarargsConverseCall`: base 'T.var | T.var | T.var' then 'T.var | T.var | U.two', head 'T.var | T.var | U.two' twice: the base runs the third call either way (R-1550's notes), the head `U.two`, more specific by its receiver. REPORT.md's sentence that no neighbour's answer changed is corrected.

## 7. Defects and their homes

- The tuple's value converted (found here, made by the rung): home 1, `wideFirst(z, 1)` in `tests/NumeralMostSpecificWalk.fss`.
- Two numerals beside a declaration of one parameter of type `Any` reach neither a pair parameter nor two parameters of `NN32` (found here, on the base and the head alike): P-46 settles it, so its home would be 2; the batch's fork X18 keeps a case that a defect still breaks out of a second file beside its family's home, and its family's home, `tests/NumeralMostSpecificWalk.fss`, is on step 7's list, where the call stops the code generator (R-1080). So a row with its probe, NEW-W2-1 in `record.md`, `probes/NumeralPairBesideAnyParam.fss`. `ledger.py find --open` on "numeral reach parameter Any one" and "numerals coercion two parameters one parameter" prints R-1508 and R-1510 alone; R-1508's words hold the `g` case, and the gather closes R-1508 with its own case, so `record.md` says that NEW-W2-1 takes the `g` case with `h`'s, one cause.
- The rest as REPORT.md, section 11, gives them; I agree.

## 8. The ledger and the sibling sites

`ledger.py find --open` on "numeral tuple coercion value", "numeral own coercion tuple", "varargs expansion more specific walk" and "receiver dotted call choice" prints R-340, R-1505, R-1509, R-1502, R-1510, R-1553, R-1507, R-1550, R-694, R-1535 and R-1508: none holds the tuple's value conversion. The siblings: the other path for each row (R-1308, R-1553, the compiled path right on R-1508); generic dotted methods (R-1271, its own expected failure, left by fork X3); the coerced comparison (the worker's `x.w` case); `belowByNumerals`' own comparison of the overloads below (`mostSpecificThroughOthers(applicable)`), which reads no receiver, cannot be reached with two plain dotted methods of equal domains, since such a pair is an override (`SkDottedNumeralTie`), and with a varargs one is R-1509's. The rows the worker rewrites (R-1308, R-1553) I read against the template and the rules: each whole line keeps its claim, R-1553's added case, the coerced call, was searched first (`find --open --all Ambiguous coercion method`, `C8VF3h`).

## 9. The report

The five provenance lines open at lines that say what they claim (`fortress-gap-ledger.md:606`, `:626`, `:638`; `overloading.tex:246`, `:222`, `:362-367`; `conversions-coercions.tex:793`; `Overload.java:38-41` and `OverloadedFunction.java:3096-3098` at the base; `OverloadedFunction.java:1361-1364`, `Coercions.java:441-442`). No sentence of the specification is made false (REPORT.md, section 7); `overloading.tex:365-367` is a wording to tighten, which the worker files as a settled fix. The whole suite: the worker's `ant testSystem` on `1fbb3c7f87`, 'BUILD SUCCESSFUL', 260 + 282 + 280 + 263; mine on `a72e2d6a8d`, below. `record.md`'s F-435 sentence and its replacement are right; F-366's "A value's coercion is not ranked so" stays true with the fix, and was false under walk on the worker's head for a value inside a tuple.

## 10. Competing declarations

`onePair`, `wideFirst`, `DottedVarargsMethodChoiceWalk`, `VarargsExpansionDispatch`, `atCall`, `plainDottedMethod`, `withReceiver`, `numeralsAlone`: `grep -rlw` over `ProjectFortress/tests`, the four compiled test folders, `ProjectFortress/src/com/sun/fortress`, `Library` and `LibraryBuiltin` finds each in its own file only, besides a local Scala `def onePair` (`STypesUtil.scala:1742`) and a local Scala `def numeralsAlone` (`Functionals.scala:476`), other scopes of another language.

## 11. The failure-mode question

The rung turns one loud failure into a value: `x.w(n, n)` at two `ZZ32` values beside `U.w(xs: ZZ64...)` and `T.w(x: ZZ64, y: ZZ64)` stopped, 'Ambiguous coercion', and now runs `U.w`, the declaration that the receiver makes more specific among those applicable with coercion (`basic/conversions-coercions.tex`, "Coercion Resolution"; `basic/overloading.tex`, "Applicability to Dotted Method Calls"). It also turns two run-dependent answers (R-1550's call and its converse) into the more specific declaration's. My fix turns a quiet wrong value into the right one.

## 12. The curator's three criteria

- Speed: the choice now builds, per comparison of two candidates, a list for a varargs expansion and one for a receiver, through `FTypeTuple.make`, which memoizes each list of types (`FTypeTuple.java:48-55`); the comparisons run once per argument-type key, since the dispatch cache keeps the choice, except where a numeral's own coercion or a tuple of numerals is read, as on the base. `numeralsAlone` is one pass over a tuple, only where a tuple with a numeral misses its pair type. No search grows beyond the base's linear scan of the overloads.
- Smallest: the worker's diff is as small as its three readings need, in the file's own forms (`clampedGet(...).deRest()`, `getNormalizedDomain`, one receiver function); my fix is one condition and one helper of eleven lines.
- Correct: with the fix, yes, by the tests above, the suite and the differential; the open cases are rows (R-1271, R-1505, R-1509, NEW-W2-1).

## The drift check

Decision sites that the diff adds or widens, each "the declaration that a call runs":

- `OverloadedFunction.atCall` (new): a declaration's domain at a call, a varargs parameter expanded to the call's count. Searched `ProjectFortress/src` for `FTypeRest` and `deRest()`: the load check's expansion at the fewest arguments both take (`OverloadComparisonResult`, `OverloadedFunction.java:344-425`, W1's side); `Coercions.moreSpecific`, which reads positions by `clampedGet` and so expands too (`Coercions.java:438-447`); `belowByNumerals` and `bestMatchWithCoercion`, which read positions for applicability, not for a comparison; `FTypeTuple.subtypeOf`'s rest rule (`FTypeTuple.java:92-134`), which atCall's expansion now keeps out of the choice. Two comparisons of the choice expand in two forms, `atCall`'s list and `Coercions.moreSpecific`'s positions; one form for both would rewrite `Coercions.moreSpecific`, which the worker declines (its decision 9) and which I leave.
- `OverloadedFunction.plainDottedMethod` (new): which methods the choice reads with receivers. The load check decides the same split in its own terms, `methodPairValid` (`OverloadedFunction.java:1355-1359`): a finding whose move edits W1's side, reported for the batch after.
- `Overload.MethodOverload.withReceiver` (new): the receiver is `getDefiner()`. The load check reads it itself at `OverloadedFunction.java:1361-1362`, `:1406-1407`, `:1413`, `:1847-1848`, `:1854` (`grep -rn 'getDefiner()'` under `interpreter/`): findings whose move edits W1's side, reported for the batch after (the worker's item, widened with the split above).
- `OverloadedFunction.numeralsAlone` (mine): a tuple reaches a pair type by its numerals alone. The same rule for the call's arguments is `belowByNumerals`' loop (`:3027-3044`), of which the helper is the element-wise case; `Coercions.admits` and `coercionFor` decide a tuple's reach by any coercion, a different decision, for `bestMatchWithCoercion`. The compiled checker's rule is the other path's (`Functionals.scala`, `numeralAttempt`).
- `moreSpecificDeclaration`, `coercedMoreSpecific`, `belowByNumerals`, `mostSpecificThroughOthers(applicable)`: widened in place; no second rule beside them.

## Fixes, corrections and their commits

1. **`a72e2d6a8d`, Skeptic's fix: only the numerals of a tuple convert where they reach a pair parameter** (defect; settled by P-46, "A conversion only makes a call possible: it never changes which declaration runs when one already fits, except a numeral's own conversion", POSITIONS.md, "The one library and the compiled checker"; and by `belowByNumerals`' own words, "every other argument as it is"). `OverloadedFunction.belowByNumerals` takes a tuple only where `numeralsAlone` holds; `tests/NumeralMostSpecificWalk.fss` asserts `wideFirst(z, 1)` is "any". On the worker's head, after `echo "Expected failure: on the worker's head (its build of 1fbb3c7f87), the harness reports NumeralMostSpecificWalk red (FAILURES!!!, Tests run: 1, Failures: 1) at the new assert, 'FAIL: J4/0:pair =/= J3/0:any; ...'"`, `harness-one.sh .../skeptic/h-wide ProjectFortress/tests/NumeralMostSpecificWalk.fss`:

        # harness-one 2026-12-19T13:32:04Z; tree d9d1f3a609; ... FORTRESS_THREADS=4; cache empty
        FAIL: J4/0:pair =/= J3/0:any; a ZZ32 value beside the numeral does not convert to reach the pair parameter
        FAILURES!!!
        Tests run: 1,  Failures: 1,  Errors: 0

    After the fix, built (`ant compileAll`, 'BUILD SUCCESSFUL'), `harness-one.sh .../skeptic/h-own NumeralMostSpecificWalk.fss VarargsExpansionDispatch.fss QuickCheckTest.fss ReturnRuleTupleInstanceRefused.fss ReturnRuleTupleInstanceRefused.test`: 'OK (4 tests)'; `harness-one.sh .../skeptic/h-dot DottedVarargsMethodChoiceWalk.fss` twice: 'cache empty', 'OK (1 test)'; 'cache filled', 'OK (1 test)'. Compiled on the one library, the file prints 'PASS'.
2. **`8ffd197858`, Skeptic's correction** (correction): REPORT.md, sections 1 and 6; record.md, finding 1, the FACTS entry, R-1508's line and the new row NEW-W2-1 with its probe, `probes/NumeralPairBesideAnyParam.fss`.

No fix is contested: P-46 settles the first, and the worker's report argues for the tuple's numerals reaching the pair parameter, not for a value beside them converting.

The suite my fix needs, once after it: `ant testSystem` on `a72e2d6a8d`, 'BUILD SUCCESSFUL', 'Total time: 9 minutes 59 seconds', 'Tests run: 260', '282', '263', '280', 'Failures: 0' each, the worker's sum. The demos, once after it, on `a72e2d6a8d`: the driver of `rung-team-demos/REPORT.md`, "Commands worked out" (`tmp/run-demos.sh`), `bash tmp/run-demos.sh tmp/rung-walk-choice-varargs-numerals/skeptic/demos`: 'demos: 52 run, 52 reached their end', 'EXIT=0'. No count or distance stage after the fix: the report's stages are none (STAGE_BLIND), and the gate's tables on the merged tree are the record.

## Items left open

- Settled fix, for the gather or the batch after (the worker's): `tests/ReturnRuleTupleInstanceRefused.fss\tone` in `explorations/compile-ladder/gate/suite-compiled.tsv`, M2's file this run; step 7 takes as candidates only `.fss` files the batch changed (`explorations/coordinator/tools/suite-compiled/run.sh:48-54`).
- Settled fix, for a specification rung (the worker's): `Specification/basic/overloading.tex:365-367` worded as the pair.
- Settled fix, for the batch after (the drift check, the worker's item widened): the load check's own receiver reads and its plain/generic split, `OverloadedFunction.java:1355-1362`, `:1406-1407`, `:1413`, `:1847-1848`, `:1854`, moved onto `Overload.MethodOverload.withReceiver` and `plainDottedMethod`.
- Settled fix, for a later walk rung: NEW-W2-1, the size guard of `belowByNumerals` (`OverloadedFunction.java:3023`), its case a walk program off step 7's list while R-1080 stands.

