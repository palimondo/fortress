# Skeptic of rung D (`rung-checker-type-parameter-beside-tuple`), climb batch 42, run 1

Head judged: `bce99814ab` (the worker's code at `95a97936e0`). Head after: this file's commit. One launch of the role worked the rung. Verdict: **contested** (one fix, `6659c41856`, contested; below).

## What was checked

1. **The stages.** The worker's count table equals climb batch 41's gate table (`diff explorations/compile-ladder/climb-batch-41/gate/checker-count.txt <worker's post-edit table>` prints nothing), and its distance table compares 'DISTANCE SAME   0' (`explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-41/gate/distance.txt <worker's table>`). Both stages started after the last change of code (count at 15:08:29, distance at 15:10:52; last edit 15:04:28, a whitespace restore). The count stage run here, in one session, machine nproc 4, 'Intel(R) Xeon(R) Processor @ 2.10GHz', cpu family 6, model 207, cpu MHz 2100.000, booted 2026-12-18 10:00:25, openjdk 25.0.5.1, FORTRESS_THREADS=1:

   | run | code | started (UTC) | load at start | real |
   |---|---|---|---|---|
   | base | `cc98657cc4`, the base build (`FORTRESS_HOME=/home/user/fortress-base42`, scratch in this worktree) | 17:22:42 | 1.40 | 93.8 s |
   | change | `95a97936e0`'s build, this worktree | 17:24:31 | 1.31 | 95.0 s |

   `time .../checker-count/run.sh <out> <scratch>` for each: 'real 1m33.815s' and 'real 1m34.982s'. The two tables are equal ('#total 0', '#locations 0', '#crash none'), the two `run.txt` files are equal after each tree path is replaced with `TREE` (34 lines), and both equal the worker's tables and its change run's `run.txt`. The worker's times (105.8 s and 128.3 s, the second under another agent's load) are of the same size. No count or distance stage ran after the skeptic's fix: the report's tables are those of the worker's head, and the gate's tables on the merged tree are the record.

2. **Test first**, read in the worker's transcript. The test was written at 14:57:36 (call `Xb4vg9`); the call `w1oaEW` at 14:57:49 echoed "Expected failure: on the base the checker accepts Q, R and W, so the compile finds no error and the XXX compile test is red ('Saw wrong failure' or 'Expected failure or exception, saw none'); JUnit ends FAILURES!!! with 1 failure of 1 test" before `ONE_JVM=1 .../junit.sh basefail ProjectFortress/compiler_tests XXXTypeParameterBesideTupleDomain.test`, on the seeded base build (stamp `d51f0023d0`, the base build's), and saw 'Saw wrong failure. compile', 'FAILURES!!!', 'Tests run: 1,  Failures: 1,  Errors: 0'. The first edit of code was at 15:01:05 and its build at 15:01:24 (`coJ5Cb`). The last run, `ocz6Rn` at 15:28:27 after the last change of code (15:04:28), printed 'File TypeParameterBesideTupleDomain.fss has 3 errors.', ' Saw expected failure', 'OK (1 test)'. The order holds.

3. **The diff, line by line.** `atOneParameter` (`OverloadingChecker.scala:887-915`) groups the other declaration's two or more parameters into one tuple where one dotted method's signature is its receiver and one type variable; `validOverloading` then reads the pair at one parameter (`:748-749`), which is X16's rule: the count no longer excludes, and the bound decides as beside `String`. The second edit, `returnTypeCheck` at the grouped pair (`:781-782` at `95a97936e0`), is broader than X16 states and than the test needs, and it refuses valid programs and five programs of step 7's list: the finding below, fixed in `6659c41856`. The rest is as small as the forms around it: the exclusion arrow is kept beside the grouped arrow as the varargs loop keeps its own (`:798`).

4. **Precedent.** `tupleParamSpread` (`:242`) and the varargs loop (`:788-816`) are the file's two readings of a dotted signature at another count; the worker followed them and found the other site, `()` (R-1439, NEW-D-1). Rung C's patch applies beside this one: `patch --dry-run` of this branch's diff of `OverloadingChecker.scala` on rung C's head's file: 'Hunk #1 succeeded at 738 (offset -7 lines).', 'Hunk #2 succeeded at 867 (offset -7 lines).'. C's setters, now dotted members of one parameter, are read by `atOneParameter` as one value, which is what a setter's argument is.

5. **The test against the specification.** `cd ProjectFortress && ../bin/fortress typecheck compiler_tests/TypeParameterBesideTupleDomain.fss` on the worker's build: 'Invalid overloading of m in object Q:', 'Invalid overloading of n in object R:', 'Invalid overloading of m in trait W:', 'File TypeParameterBesideTupleDomain.fss has 3 errors.'. Each refusal is the specification's: at `T = (ZZ32, ZZ32)` the two declarations are one domain, and read over every instance with the receiver neither is more specific, they meet, and nothing covers the meet (`advanced/overloading.tex`, "Declarations with Static Parameters"). `V[\T extends Object\]` is valid: a tuple type excludes `Object` (`basic/types-vals-vars.tex`, "Tuple Types"). Each test file holds one comment line; the program cites no specification line.

6. **Programs, old against new**: below. No program runs mutable state, so one thread is the runs' setting; the harness runs of the test are at four threads.

7. **Homes.** R-1497 and R-1440: home 1, the test. The skeptic's measurements: the dotted form of R-1048's valid pair, home 1 (`Ident` in the test); NEW-D-2 to NEW-D-5, ledger rows drafted in `record.md` with their programs here, by fork X18 (a case that a defect still breaks waits for the rung that fixes it).

8. **The ledger and the sibling sites.** `ledger-find` on "type parameter tuple", "tupleParamSpread", "exclude lengths", "Invalid overloading object", "ClassCastException NaturalNumeral", "numeral castTo", "numerals generic declaration", "pair numerals generic" and "walk generic object type parameter every instance": R-1439, R-1440, R-1482, R-1017, R-1508, R-1315, R-1269, R-788, R-444 bear on the programs; none holds NEW-D-2 to NEW-D-5's cases (each row's notes name its siblings). No row is filed CONTESTED. Sibling sites: functional methods and top-level functions keep their counts rightly (a functional method's argument tuple holds `self`, so `f(v, (1, 2))` and `f(v, 1, 2)` differ; `SkFunctional` below), varargs declarations are read at their expansions and refused as before (`SkVarargs`), an inherited declaration is grouped as an own one (`SkInherited`).

9. **The report.** The five provenance lines open as cited (`basic/overloading.tex:137-138`, `types-vals-vars.tex:153`, `:324-325`, `:352-353`, `advanced/overloading.tex:531-563`; `OverloadingChecker.scala:242`, `:798`, `:887`; the test's `:15-23`; the file's `:2`, 'Copyright 2009,2012, Oracle'). No sentence of the specification becomes false (`appendices/changes.tex:3409-3414` names neither row). Its account of `:781-782` describes `95a97936e0`; record.md is corrected to the code at `6659c41856` (`6b34db669f`).

10. **Competing declarations.** `atOneParameter` is declared once and called once (`grep -rn atOneParameter ProjectFortress/src`); no other test or file bears the test's name.

11. **The failure mode.** The rung turns a loud failure late (the loader's `ClassFormatError`) into a static refusal: no quiet value. The skeptic's fix keeps the base's silence on NEW-D-2's pairs: at run time a call of such a pair can answer the more specific declaration's `ZZ32` where the generic's instance at the pair answers a pair; walk prints `o.m(1, 2) = 3` for `SkOwnGenericRet`.

12. **The curator's three criteria.** Speed: the count stage is 93.8 s on the base and 95.0 s on the change; `atOneParameter` does a constant amount of work for each pair that the loop already visits, and it adds no oracle call (the worker's profile: 1 sample of 6,424). Smallest: one new member and one changed call, after the fix; the second changed call was not needed by any test and is removed. Correct: with the fix, yes; without it, the rung refused valid programs (below).

## The drift check

One decision site is widened: which overloads stand, decided in the overloading check's pair loop (`OverloadingChecker.scala:748`, through `atOneParameter`, `:887`). No second place decides it: the class loader's late form (`runtimeSystem/Instantiater.java:187-189`) is untouched and left to K1, and the code generator and walk are untouched. The worker's second site, the Return Type Rule at the grouped pair (`:781-782` at `95a97936e0`), widened the rule's reach; the fix returns it to the base's reading.

## The Return Type Rule at the grouped pair

**Finding.** At `95a97936e0` the pair loop hands the grouped arrows to `returnTypeCheck` too. The section's refusals come from `validOverloading` alone; the Return Type Rule at the grouped pair reaches only pairs that the grouped specificity orders, a method's own type parameter beside a tuple's elements, and there the checker's Return Type Rule refuses a valid pair whose domain is a tuple of object types (R-1048). Run with the worker's `OverloadingChecker.scala` compiled into a scratch folder ahead of the build (`java -cp "$CP" scala.tools.nsc.Main ... -d <wk>/classes <95a97936e0's file>`, then `java ... -cp "<wk>/classes:$CP" com.sun.fortress.Shell typecheck P`), against this fix's build and the old code:

| program | `95a97936e0` | `6659c41856` | base |
|---|---|---|---|
| `SkReturnTupleDotted` (below): `ident[\T\](x: T): T` beside `ident(a: Circle, b: Circle): (Circle, Circle)`, and beside `ident(p: (Circle, Circle))` | 'For ident, the return type of (O, (Circle, Circle))->(Circle, Circle) ... should be a subtype of the return type of [\T\](O, T)->T', 2 errors | rc 0 | rc 0 |
| `tests/GenericMethodBesideAbstract1.fss`, `2`, `3` (step 7, prelude) | 'For g, the return type of [\T\](U, (T, T))->T ... should be a subtype of the return type of [\T\](U, T)->T', 1 error each | rc 0 | rc 0 |
| `tests/genericMethod4.fss` (step 7) | 'For g, the return type of [\T, V\](U, (T, T))->T ...', 1 error | rc 0 | rc 0 |
| `tests/GenericMethodOverloadSetWalk.fss` (step 7) | 'For g, the return type of [\T, V\](Statics, (T, V))->V ...', 1 error | rc 0 | rc 0 |

The first is valid by the Return Type Rule: every instance of the generic that takes a `(Circle, Circle)` has `T` at or above it, so returns a supertype of the plain result (R-1048's reading, the design's A10). The step-7 programs are refused rightly by the rule (at `T = (X, X)` the generic answers the pair, the more specific declaration an `X`), but they are five programs of step 7's list whose verdict the rung would change, a reserved point that the worker did not run, by a rule that X16 does not state.

**Fix, `6659c41856`.** `returnTypeCheck(name, first, second, oracle)` and `(name, second, first, oracle)` again at `:781-782`; the grouped arrows stay with `validOverloading`. The test holds `object Ident`, the dotted form of R-1048's valid pair, as a guard beside `V`. Its failing run on the worker's head, before the edit:

    echo "Expected failure: on the worker's head the checker also refuses object Ident, the dotted form of R-1048's valid pair, by the Return Type Rule read at the grouped pair, so the compile has 4 errors, not 3, and the XXX compile test is red: 'Saw wrong failure. compile', FAILURES!!! 1 of 1"
    ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh skhead ProjectFortress/compiler_tests XXXTypeParameterBesideTupleDomain.test

        For ident,
    File TypeParameterBesideTupleDomain.fss has 4 errors.
     Saw failure, but did not satisfy compile_err_contains; expected
    1) ProjectFortress/compiler_tests/TypeParameterBesideTupleDomain(...FileTests$CommandTest)junit.framework.AssertionFailedError: Saw wrong failure. compile
    Tests run: 1,  Failures: 1,  Errors: 0

Built (`ant compileAll`, 'BUILD SUCCESSFUL', then the library order), then `junit.sh skfix ...`: 'File TypeParameterBesideTupleDomain.fss has 3 errors.', ' Saw expected failure', 'OK (1 test)'. `ant testQuick` on `6659c41856`: 'BUILD SUCCESSFUL', 'Total time: 20 minutes 19 seconds'; 'Tests run: 2120, Failures: 0, Errors: 0', 'Tests run: 263, Failures: 0, Errors: 0', 'Tests run: 86, Failures: 0, Errors: 0'; the test there 'Saw expected failure'.

**Contested** (the worker's report argues for the behaviour, decision 1: "for every rule and the Return Type Rule"). The worker's argument: a declaration with static parameters is read over every instance, so the Return Type Rule, like the other rules, reads the pair at one tuple; it refuses `object P`, `m[\U extends Index\](x: U): U` beside `m(i: ZZ32, j: ZZ32): String`, which the rule refuses, and the dotted forms then answer as the top-level forms do. The skeptic's argument: X16 states the refusal of the pair by the overloading rules, 'Invalid overloading of m in object Q', and the section's test needs no more; the Return Type Rule at the grouped pair reaches R-1048's defect and refuses a valid program that the base compiles, and changes five verdicts of step 7's list, a reserved point; X3 has such a widening reported, not taken. Its cost: the pairs that the rule owes a refusal stay accepted, as at the base, NEW-D-2, whose repair is R-1048's and then this reading.

`6b34db669f` corrects record.md to the code at `6659c41856` (finding 2, the FACTS entry, the handover line) and adds NEW-D-2 to NEW-D-5, and `5950c5fe28` names the builds in NEW-D-3's note: corrections that follow the fix and the programs.

## Programs run, old against new

Each under `timeout -k 5 120`, from `tmp/.../skeptic/progs`: the new code with this worktree's `bin/fortress` (`compile` and `run` on the prelude, `typecheck` with `FORTRESS_LIBRARY=one`, walk), the old code through `old-fortress.sh` with a private caches folder. "New" is `95a97936e0`'s build, on which every row ran; "fix" is `6659c41856`'s, on which `SkOwnGenericRet` (both libraries, and compiled), `SkTT`, `SkInherited`, `SkReturnTupleDotted` (`typecheck`), `SkBox`, `SkNumAlone` and `SkNumTop` (compiled) ran again, with the answers of the new build but where the table says otherwise. The fix changes only the Return Type Rule's reading, so only the rows that it reaches differ between the two.

| program | old compiled | new compiled | walk, old and new |
|---|---|---|---|
| `SkTwoKinds`: `object Q[\T\]`, `m(x: T)` beside `m(a: ZZ32, b: String)` | rc 0; 'q.m(s) = generic', 'q.m(1, a) = pair' | refused, 'Invalid overloading of m in object Q', both libraries | 'generic', 'pair' |
| `SkOwnGeneric`: `object O`, `m[\U\](x: U): String` beside `m(a: ZZ32, b: ZZ32): String`; `o.m(1, 2)` | rc 0; 'o.m(s) = generic', then `ClassCastException` (NEW-D-4) | the same; accepted, both libraries | 'generic', 'pair', 'pair' |
| `SkOwnGenericRet`: `m[\U\](x: U): U` beside `m(a: ZZ32, b: ZZ32): ZZ32` | rc 0; 'o.m(5) = 5', 'o.m(1, 2) = 3' | new: 'For m, the return type of (O, (ZZ32, ZZ32))->ZZ32 ... should be a subtype of the return type of [\U\](O, U)->U'; fix: `typecheck` rc 0, both libraries, and compiled 'o.m(1, 2) = 3' (NEW-D-2) | '5', '3' |
| `SkInherited`: `trait T1` with `m(a: ZZ32, b: ZZ32)`, `object O[\T\] extends T1` with `m(x: T)` | rc 0; 'generic', 'pair' | refused, 'Invalid overloading of m in object O', both libraries; fix the same | 'generic', 'pair' |
| `SkTT`: `object Q[\T\]`, `m(x: T)` beside `m(a: T, b: T)` | rc 0; 'one', 'two' | refused, 'Invalid overloading of m in object Q', both libraries; fix the same | 'one', 'two' (NEW-D-3) |
| `SkBox`: `m(x: T)` beside `m(x: Box[\T\])` | refused, 'Invalid overloading of m in object Q' | the same | 'one', 'box' (NEW-D-3) |
| `SkVarargs`: `m(x: T)` beside `m(xs: ZZ32...)` | refused | the same | 'generic', 'varargs' |
| `SkFunctional`: `f(self, x: T)` beside `f(self, a: ZZ32, b: ZZ32)` in `trait W[\T\]` | rc 0; 'generic', 'three' | the same | the same |
| `SkMeetThird`: `m[\U\](x: U)`, `m(ZZ32, Object)`, `m(Object, ZZ32)`, `m(ZZ32, ZZ32)` in `object O` | rc 0; `ClassCastException` at `o.m(1, s)` (NEW-D-4) | the same | 'generic', 'left', 'right', 'both' |
| `SkObjBound`: `m[\U extends Object\](x: U)` beside `m(a: ZZ32, b: ZZ32)`; `k[\U\](x: U)` beside `k(a: T, b: T)` in `Q[\T\]` | rc 0; 'generic', 'pair', 'generic', 'pair' | the same | the same |
| `SkNumAlone`: `m[\U\](x: U): String` alone in `object O`; `o.m(1, 2)` | `ClassCastException` (NEW-D-4) | the same | 'generic' |
| `SkNumVar`: `SkOwnGeneric` with `a: ZZ32 = 1`, `b: ZZ32 = 2`, `o.m(a, b)` | 'pair' | the same | 'pair' |
| `SkNumTop`: top-level `m[\U\](x: U)` beside `m(a: ZZ32, b: ZZ32)`; `m(1, 2)` | 'generic' (NEW-D-5) | the same | 'pair' |
| `SkNumTopVar`: the same with `ZZ32` variables | not run | 'pair' | 'pair' |
| `SkReturnTupleDotted`: above (`typecheck`, prelude) | rc 0 | new: refused, 2 errors; fix: rc 0 | not run |

The new refusals read against the specification: `SkTwoKinds` and `SkInherited` are the section's rule (R-444's shape, which both libraries refuse, for `SkInherited`); `SkTT` is refused by the rule that the checker already applies to `SkBox` at the base, read over the object's type parameter with the receiver; `SkOwnGenericRet` by the Return Type Rule, the reading that the fix returns to the base's.

The programs of the rows (`SkTT` is `SkBox` with `m(a: T, b: T): String = "two"` for the second `m` and `q.m(1, 2)` for the second call):

    component SkOwnGenericRet
    export Executable
    object O
      m[\U\](x: U): U = x
      m(a: ZZ32, b: ZZ32): ZZ32 = a + b
    end
    run(): () = do
      o = O
      println("o.m(5) = " || o.m(5))
      println("o.m(1, 2) = " || o.m(1, 2))
    end
    end

    component SkBox
    export Executable
    object Box[\T\](v: T) end
    object Q[\T\]
      m(x: T): String = "one"
      m(x: Box[\T\]): String = "box"
    end
    run(): () = do
      q = Q[\ZZ32\]
      println("q.m(1) = " || q.m(1))
      println("q.m(Box(2)) = " || q.m(Box[\ZZ32\](2)))
    end
    end

    component SkNumAlone
    export Executable
    object O
      m[\U\](x: U): String = "generic"
    end
    run(): () = do
      o = O
      println("o.m(1, 2) = " || o.m(1, 2))
    end
    end

    component SkNumTop
    export Executable
    m[\U\](x: U): String = "generic"
    m(a: ZZ32, b: ZZ32): String = "pair"
    run(): () = do
      println("m(1, 2) = " || m(1, 2))
    end
    end

`SkNumAlone`'s trace on the compiled path: 'Caused by: java.lang.ClassCastException: class fortress.CompilerBuiltin$ZZ32 cannot be cast to class fortress.CompilerBuiltin$NaturalNumeral?1,10,1?', 'at \=ConcreteTuple?fortress\|CompilerBuiltin\%NaturalNumeral?1,10,1?,fortress\|CompilerBuiltin\%NaturalNumeral?1,10,2??.castTo(Unknown Source)'.

## Points to report

- The test, failing on the base with its expected failure echoed and passing after: the worker's runs (item 2), and the guard's failing and passing runs above.
- The refusal as made: `checkOverloading`'s pair loop (`OverloadingChecker.scala:748`) through `atOneParameter` (`:887`) and `validOverloading` (`:947`), 'Invalid overloading of m in object Q:' with the declarations as written; beside `String`, unchanged (the worker's probe, both libraries).
- The count's and the distance's tables: those of the worker's head, equal to climb batch 41's gate (item 1); no new refusal in the one library.
- The checker's timing: item 1; the worker's second pass changed nothing (profile: `atOneParameter` in 1 of 6,424 samples).
- The drift check: above.
- The open rows that cite `OverloadingChecker.scala`: the worker's list stands; R-1048 is added to the rows that the fix's reading waits on.
- Sentences of the specification made false: none.
- Reserved points: none reached by the head after the fix; the worker's head reached "a program of step 7's list whose verdict changes" for five programs, which the fix removes.

## For the curator

None. NEW-D-2 to NEW-D-5 are settled by the specification and are work for later rungs (the forCurator list of the result names them as settled fixes).
