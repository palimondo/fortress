# Rung D of climb batch 42: a method over a type parameter beside one over a tuple domain, refused by the checker (R-1497)

- problem: R-1497, the review of colliding JVM names, finding 3: `object Q[\T\]` with `m(x: T)` beside `m(a: ZZ32, b: ZZ32)` accepted by the checker, then `ClassFormatError: Duplicate method name "m"` as `Q[\(ZZ32, ZZ32)\]` loads (`explorations/reviews/jvm-name-collisions-2026-12-17/loader-runtime-verified.md:34-49`; `explorations/fortress-gap-ledger.md:784`)
- spec: `Specification/basic/overloading.tex:137-138` ("a functional has a single parameter, which may be a tuple (a dotted method has a receiver as well)"), `Specification/basic/types-vals-vars.tex:153` (`Any` comprises tuple types) and `:324-354`, with `Specification/advanced/overloading.tex:531-563` ("Declarations with Static Parameters": a declaration read over every instance)
- precedent: `OverloadingChecker.tupleParamSpread`, a dotted call's arguments read as one tuple (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:242`), and the varargs loop's arrow read at another count with its exclusion arrow kept beside it (`:798`)
- deviation: the type parameter cannot be spread, its count unknown, so the other declaration's parameters are grouped into one tuple instead (`OverloadingChecker.scala:887-915`); the Return Type Rule's message at such a pair prints the grouped domain (`:781-782`); the test holds four types, R-1440's trait form and a guard beside the section's two, so its count is 3, not 2 (`ProjectFortress/compiler_tests/TypeParameterBesideTupleDomain.fss:15-23`)
- historical: `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:2` (the team's file, "Copyright 2009,2012, Oracle")

## What changed and why

The overloading check builds a dotted method's signature as its receiver followed by its parameters, a one tuple-typed parameter spread into its elements (`toMethodArrows`, `tupleParamSpread`, `OverloadingChecker.scala:209-249`). So in `object Q[\T\]`, `m(x: T)` is `(Q[\T\], T)` and `m(a: ZZ32, b: ZZ32)` or `m(p: (ZZ32, ZZ32))` is `(Q[\T\], ZZ32, ZZ32)`. The exclusion test of `validOverloadingInner` (`:985`) then finds the two excluded, since tuple types of different lengths exclude (`types-vals-vars.tex:352-353`; `TypeAnalyzer.scala`, `pExcInner`'s tuple cases). But a dotted call passes its arguments as one tuple (`basic/overloading.tex:137-138`), `T` is bounded by `Any`, which holds tuples (`types-vals-vars.tex:153`), and a declaration with static parameters is read over every instance that its bounds admit (`advanced/overloading.tex:536-538`): at `T = (ZZ32, ZZ32)` each `m` applies to every call that the other does. Neither is more specific, they do not exclude, and no declaration lies at their meet, so the specification refuses the set, as the checker already refuses `m(x: T)` beside `m(x: String)`.

The fix, one new member and two changed lines of `OverloadingChecker.scala`:

- `atOneParameter` (`:877-915`): for a pair of dotted methods, neither with varargs, one of whose signatures is its receiver and one parameter of a type variable's type, the other's parameters, two or more, are grouped into one tuple: `(Q[\T\], ZZ32, ZZ32)` is read as `(Q[\T\], (ZZ32, ZZ32))`. The grouped signature's exclusion arrow, the self-typed receiver's form (P-157), is grouped too and kept beside it, as the varargs loop keeps an expanded arrow's (`:798`).
- `checkOverloading(containingKindAndName, ...)`'s pair loop (`:748-749`, `:781-782`) judges the grouped pair by every rule, specificity, the Meet Rule, exclusion and coverage (`validOverloading`), and by the Return Type Rule (`returnTypeCheck`). The refusal's message keeps the declarations as written (`invalidOverloadingError(..., first._1, second._1)`, `:776`).

What follows:

- the object's own type parameter `T`, unbounded or bounded by `Index` (which a tuple of indices extends), beside a method of the tuple's elements: refused, 'Invalid overloading of m in object Q', as beside `String`;
- a type parameter whose bound excludes the tuple, as `T extends Object` or `I extends Number`: the exclusion test still finds the two excluded, today's answer;
- a method's own type parameter beside a method of the tuple's elements, as `m[\U extends Index\](x: U)` beside `m(i: ZZ32, j: ZZ32)`: the second is more specific, as `m(x: String)` is beside `m[\U\](x: U)`, so the pair is valid, and the Return Type Rule now reads it: a result that does not fit the generic's instance at the tuple is refused;
- a trait's own type parameter, R-1440's `trait W[\I\]` with `m(x: I): ZZ32` beside `m(a: ZZ32, b: ZZ32): String`: refused, 'Invalid overloading of m in trait W';
- not read so: a varargs declaration, which the expansion loop (`:789-816`) reads at each count; functional methods and top-level functions, whose argument tuple holds `self` or is the parameter list itself, so their counts do not hide a tuple; a method of no parameters, whose domain is the receiver alone (NEW-D-1, below).

## The test, failing on the base and passing

`ProjectFortress/compiler_tests/TypeParameterBesideTupleDomain.fss`, a plain component: `object Q[\T\]` with `m(x: T)` beside `m(a: ZZ32, b: ZZ32)`, `object R[\T\]` with `n(x: T)` beside `n(p: (ZZ32, ZZ32))`, `trait W[\I\]` with R-1440's pair, and `object V[\T extends Object\]` with `m(x: T)` beside `m(a: ZZ32, b: ZZ32)`, which stays valid. `ProjectFortress/compiler_tests/XXXTypeParameterBesideTupleDomain.test`: `compile`, `compile_err_contains=File TypeParameterBesideTupleDomain.fss has 3 errors.` and a `compile_err_WImatches` of three lookaheads, one for each refusal's words, the form of `compiler_tests/XXXAsIfAbstractDeclarationRefused.test`.

On the base's code (the worktree's seeded copy of the base build, before the edit was built), at 2026-12-18T14:57:49Z:

    echo "Expected failure: on the base the checker accepts Q, R and W, so the compile finds no error and the XXX compile test is red ('Saw wrong failure' or 'Expected failure or exception, saw none'); JUnit ends FAILURES!!! with 1 failure of 1 test"
    ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh basefail ProjectFortress/compiler_tests XXXTypeParameterBesideTupleDomain.test

     Saw failure, but did not satisfy compile_err_contains; expected
    File TypeParameterBesideTupleDomain.fss has 3 errors.
    1) ProjectFortress/compiler_tests/TypeParameterBesideTupleDomain(...FileTests$CommandTest)junit.framework.AssertionFailedError: Saw wrong failure. compile
    FAILURES!!!
    Tests run: 1,  Failures: 1,  Errors: 0

The same base code, `bin/fortress typecheck compiler_tests/TypeParameterBesideTupleDomain.fss`: no output, exit 0 (all four types accepted).

On the fix, committed as `95a97936e0`, as the last run after the last change of code:

    echo "Expected: as committed, on the fix's build, the compile reports 3 errors, Q, R and W refused; 'Saw expected failure'; OK (1 test)"
    ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh final ProjectFortress/compiler_tests XXXTypeParameterBesideTupleDomain.test

    File TypeParameterBesideTupleDomain.fss has 3 errors.
     Saw expected failure
    OK (1 test)

The refusals as made (the first run on the fix): 'Invalid overloading of m in object Q:  (Q[\T\], T)->String @ ...:6:3-29 and (Q[\T\], ZZ32, ZZ32)->String @ ...:7:3-38', 'Invalid overloading of n in object R:' and 'Invalid overloading of m in trait W:' in the same form; `V` is not refused.

The test red on a deliberate change, through the harness: with `R`'s tuple method removed for one run and then restored, `junit.sh deliberate ...` printed 'File TypeParameterBesideTupleDomain.fss has 2 errors.', 'Saw wrong failure. compile', 'FAILURES!!!', 'Tests run: 1,  Failures: 1'. The base run above is the run in which the refusals do not show.

## Whole suites

`ant testQuick` once, on `95a97936e0`, after the last edit of code: 'BUILD SUCCESSFUL', 'Total time: 12 minutes 55 seconds'; the compiler track 'Tests run: 2120, Failures: 0, Errors: 0', the othercompiler track 'Tests run: 263, Failures: 0, Errors: 0', the library track 'Tests run: 86, Failures: 0, Errors: 0' (`ProjectFortress/TEST-RESULTS/fast-*/`); the new test there: 'compile .../compiler_tests/TypeParameterBesideTupleDomain  Saw expected failure'. No program of the tracks is newly refused.

## The stages, and the checker's time (P-148)

Both stages on `95a97936e0`, the final code; no change of code followed either.

- The count stage, `explorations/coordinator/tools/checker-count/run.sh tmp/.../checker-count-postedit.txt tmp/.../cc-post`: '#total 0', '#locations 0', '#crash none'. `diff` against `explorations/compile-ladder/climb-batch-41/gate/checker-count.txt`, the last landed gate's table, prints nothing. No new refusal in the one library.
- The distance stage, `explorations/coordinator/tools/distance/run.sh tmp/.../distance-postedit.txt tmp/.../dist-post`: '#total 0', every '#kind' 0, '#crash none', '#seconds 184 FortressLibrary 115'. `explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-41/gate/distance.txt <post>` prints 'DISTANCE SAME   0'. `dist-post/errors.tsv` holds its header alone, as `explorations/compile-ladder/gate/distance-sites.tsv` does: no site moved.

The checker's time, `time explorations/coordinator/tools/checker-count/run.sh $W/tmp/.../<N>.txt $W/tmp/.../<N>`, one run each, in one session, both in this worktree (the base run on its seeded copy of the base build `cc98657cc4`, before the edit was built; the brief keeps `/home/user/fortress-base42` for `old-fortress.sh` alone). Machine: nproc 4; model name 'Intel(R) Xeon(R) Processor @ 2.10GHz', cpu family 6, model 207, cpu MHz 2100.000; booted 2026-12-18 10:00:25; openjdk 25.0.5.1; FORTRESS_THREADS=1.

| run | code | started (UTC) | load at start | real |
|---|---|---|---|---|
| base | `cc98657cc4` | 14:58:12 | 0.66 3.91 3.29 | 105.8 s |
| change | `95a97936e0` | 15:08:29 | 9.53 5.03 3.74 | 128.3 s |

Another rung's agent loaded the machine during the change run; the difference is within what that load explains and far from several times. The two tables are equal (`diff` prints nothing), and the two `run.txt` files are equal after each tree path is replaced with `TREE` (both runs were in one tree; `diff` prints nothing, 34 lines each).

The second pass. A JFR profile of the count stage on the change (`JDK_JAVA_OPTIONS="-XX:StartFlightRecording=filename=.../change.jfr,settings=profile"` before the same command; table '#total 0'): 6,424 execution samples, of which one names `atOneParameter`, through `varargsArity` and `DeclaredMethod.parameters()`. The top frames, `jfr view --width 200 hot-methods change.jfr`:

    com.sun.fortress.scala_src.nodes.Walker.walkCases7$(Walker, Object)     622   9.68%
    com.sun.fortress.scala_src.nodes.Walker.walkCases5(Object)              267   4.16%
    com.sun.fortress.scala_src.nodes.Walker.walkCases4(Object)              253   3.94%
    scala.collection.immutable.List.prependedAll(IterableOnce)              204   3.18%
    scala.runtime.BoxesRunTime.equals2(Object, Object)                      194   3.02%

The profile shows no gain in the new code: it costs one sample in 6,424, and the pair loop makes no oracle call that it did not make before. The pass changed no code, so `change`'s results stand for `pass`'s, and neither the count nor `ant testQuick` ran again. The new code adds no memo, so there is no reuse to audit.

## Where the fix belongs, and the precedent search

`explorations/coordinator/map/spec-to-implementation.md:214` places overload checking in `typechecker/OverloadingChecker.scala` with `OverloadingOracle.scala`; `modules-and-phases.md`, B.7, puts the refusal before the shared rewrite and both dispatchers. The overloading check is the one place that decides which overloads stand (the drift check). The precedents in the file that read a dotted method's signature at another count are two: `tupleParamSpread` (`:242`, commit `21eeec2f38`, a declared tuple parameter read at its elements) and the varargs loop (`:789-816`, commits `c39d3ee3f5` and `b1767ebc6a`, a varargs declaration read at the other's count). One other site still lets the count decide where a parameter can hold the other's argument: `tupleParamSpread` spreads no `()` (R-1439), and the type-parameter form at `()` (NEW-D-1). The library's way does not apply: no library source changes.

## What the specification settles

The specification settles the case, and fork X16 records it as settled by the sources: `advanced/overloading.tex:536-538` reads a declaration with static parameters over every instance, `:547-553` gives the No Duplicates Rule and the Meet Rule over such instances, `basic/overloading.tex:137-138` makes a dotted call's argument one tuple, and `types-vals-vars.tex:153` puts tuple types under `Any`. It also settles that a tuple type has two or more elements (`types-vals-vars.tex:324-325`), which is why the grouping reads two or more parameters and leaves `()` (NEW-D-1). Walk refuses the instance only where it is made, its known departure (the skill's `interpreter.md`, "What walk checks"), left as it is.

## Programs run, old against new

Each under `timeout -k 5 120`, `bin/fortress typecheck` unless named; the old code through `old-fortress.sh` with a private caches folder.

| program | old | new |
|---|---|---|
| the test, prelude | exit 0, no error | 3 errors: Q, R, W |
| `object Q[\T\]`: `m(x: T)` beside `m(x: String)`, prelude and one library | refused (the review's table, `loader-runtime-verified.md:42`) | refused, 'Invalid overloading of m in object Q', 1 error, both libraries: unchanged |
| `object Q[\I extends Index\]`: `m(x: I)` beside `m(a: ZZ32, b: ZZ32)`; `object N[\I extends Number\]` the same, one library | exit 0 | Q refused, 'Invalid overloading of m in object Q'; N accepted; 1 error |
| `object O`: `m[\U extends Index\](x: U): String` beside `m(i: ZZ32, j: ZZ32): String`; `object P` the same with `m[\U extends Index\](x: U): U`, one library | exit 0 | O accepted; P refused, 'For m, the return type of (P, (ZZ32, ZZ32))->String @ ...:10:3-38 should be a subtype of the return type of [\U extends Index\](P, U)->U @ ...:9:3-35'; 1 error |
| `object Q[\T\]`: `m(x: T)` beside `m()`, `run` making `Q[\String\]` and `Q[\()\]` and calling `q.m()`; compile, run and walk, prelude | not run: the new code leaves this pair as it was | compile: 'Ambiguous method invocation Q[\()\].m: of the declarations applicable to an argument of type (), none is more specific than every other: T->String; ()->String.'; walk: 'Q[String] made: generic', then 'Overloading of m() ... and m(x:T) ...' at the instance |

The last program, NEW-D-1's:

    component DVoidInstance
    export Executable
    object Q[\T\]
      m(x: T): String = "generic"
      m(): String = "none"
    end
    run(): () = do
      r = Q[\String\]
      println("Q[String] made: " || r.m("x"))
      q = Q[\()\]
      println("Q[()] made: " || q.m())
    end
    end

## Sentences of the specification made false

None. `grep -rn '~1497\|~1440' Specification --include=*.tex` prints nothing. The Appendix I effect at `Specification/appendices/changes.tex:3409-3414` (a type parameter without a bound instantiated with a tuple or `()`, rows 339 and 1056) stays true: it names neither row. No `\revision` or `\note` of `advanced/overloading.tex` or `basic/overloading.tex` says what the checker does with a tuple instance of a type parameter.

## Points to report

1. The test failing on the base with its expected failure echoed, and passing after: above, "The test".
2. The refusal as made: `OverloadingChecker.scala`, `checkOverloading(containingKindAndName, ...)`'s pair loop (`:748-749`) through `atOneParameter` (`:887`), `validOverloading` (`:947`) and `invalidOverloadingError` (`:830`), words 'Invalid overloading of m in object Q:' with the two declarations as written; the refusal beside `String` unchanged, words and count, on both libraries.
3. The count's and the distance's tables after the change equal the last landed gate's; no new refusal in the one library.
4. The checker's timing: base 105.8 s, change 128.3 s under another agent's load; the tables and `run.txt` files equal; the second pass changed nothing, its profile above.
5. The drift check's places: one decision site added, in the overloading check (`:748`, `:887-915`); no second place in the loader, the code generator or walk. The class loader's late form (`runtimeSystem/Instantiater.java:187-189`) is left to K1.
6. Open rows that cite `OverloadingChecker.scala`, beyond R-1497, by `ledger.py find --open --all --cites`: R-1440 closes with this test (its trait form, the same rule); the rest stay, each its own mechanism: R-545 (a mixed family over closed traits, contested in the specification), R-813 and R-814 (imports read on demand and `except`), R-817 (a demo refused past its own error), R-835 (the export check), R-918 (a program's operator against the library's), R-1096 (a crash on three components no stage checks), R-1304 (walk's setter check), R-1438 (a comprising trait's receiver), R-1439 (`()` not spread), and R-1073, R-1534 (rung C's) and R-1494 (rung G's).
7. Sentences of the specification made false: none, above.

Reserved points: none reached. No declaration of the one library and no program of the tracks is refused anew (count 0, distance 0, testQuick green); no run of step 7's list, as the section asks; no slowdown of several times; no declaration of rung C's touched.

## Decisions

1. **The pair is read with the other's parameters grouped into one tuple, for every rule and the Return Type Rule** (`atOneParameter`, called from `checkOverloading`'s pair loop). Ways not taken: the exclusion test alone made blind to the count in `validOverloadingInner`, which would refuse `object O`'s valid pair above, where the specificity test, still reading the count, would miss that `m(i: ZZ32, j: ZZ32)` is more specific than `m[\U extends Index\](x: U)`; dotted signatures built unspread in `toMethodArrows`, rung C's declaration and every rule's input; the type analyzer's tuple exclusion changed, though it is right for tuple types (`types-vals-vars.tex:352-353`); `checkBoundAny` widened to the enclosing type's parameters, which refuses valid pairs (fork X16); the class loader's check at `Instantiater.visitMethod`, K1's and the late form (fork X16).
2. **The test holds R-1440's trait form and a guard beside the section's two forms, count 3.** The change refuses R-1440's case by the same rule, and a refusal that no test pins is unchecked; the section leaves R-1440 to stay "unless small", and pinning it costs one type in the same file. `V`, bounded by `Object`, pins X16's "a bound that admits no such tuple keeps today's answer". Way not taken: the section's two forms alone, count 2, with R-1440's case refused and untested.
3. **The test's home is the file the section names.** The dispatch edge-case design gives the case's family file as `compiler_tests/MeetRuleDottedTupleParamRefused` (`explorations/reviews/dispatch-edge-suite-2026-12-17.md:78`), a `typecheck` test of the same pair across two supertraits; the section, the later text, names `TypeParameterBesideTupleDomain` and the gather closes R-1497 by that name. Way not taken: the cases folded into `MeetRuleDottedTupleParamRefused`, its count raised from 1 to 4. Listed for the coordinator below.
4. **Tuples of two or more parameters only; a method of no parameters is not grouped.** A tuple type has two or more elements (`types-vals-vars.tex:324-325`), and fork X16 names a tuple; the `()` reading is R-1439's open question. Way not taken: `m()` read as `(Q[\T\], ())`, which reaches R-1439 beyond the section. Recorded as NEW-D-1.
5. **Varargs declarations are not grouped**; the expansion loop reads them at each count (`:789-816`). Way not taken: grouping them too, which would read `m(xs: T...)` at its one-argument signature against a pair the loop judges at the pair's count.
6. **The refusal's message shows the declarations as written; the Return Type Rule's message at a grouped pair shows the grouped signature.** Way not taken: the written arrows threaded into `returnTypeCheck`, a change of its signature for a message.
7. **No second-pass change**: the profile gives the new code one sample in 6,424. Way not taken: `varargsArity` moved after the shape test, the one sample's frame, a gain inside the noise that would cost another count run and another testQuick.
8. **The base timing ran on this worktree's seeded copy of the base build, before the edit was built**, not in `/home/user/fortress-base42`, which the brief reserves for `old-fortress.sh`.

## Defects and their homes

- R-1497, the checker accepting `m(x: T)` beside a method of the tuple's elements in a generic object: home 1, repaired, pinned by `XXXTypeParameterBesideTupleDomain` (Q, R).
- R-1440, the same in a generic trait: home 1, repaired, pinned by the same test (W).
- NEW-D-1, the checker accepting `m(x: T)` beside `m()` in `object Q[\T\]`, then refusing `Q[\()\].m()` as ambiguous: the specification settles it as it settles R-1439 (home 2); by the curator's rule for test files (CLIMB-BATCH-42.md, fork X18) the case waits for the rung that fixes it, and its row carries the program, given above.

## Commands worked out

- A JFR profile of the count stage without editing its script: `JDK_JAVA_OPTIONS="-XX:StartFlightRecording=filename=<f>.jfr,settings=profile" explorations/coordinator/tools/checker-count/run.sh <out> <scratch>`; the `java` launcher reads `JDK_JAVA_OPTIONS`, `javac` does not. Then `jfr view --width 200 hot-methods <f>.jfr`, and `jfr print --events jdk.ExecutionSample <f>.jfr | grep -c <method>` for a method's samples.
