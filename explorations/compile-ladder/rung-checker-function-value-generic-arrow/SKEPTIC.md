# Rung Q, the skeptic's check: an overloaded function value at a generic arrow that two of its declarations fit

Verdict: **approved**, with one fix of the change and one correction, neither contested. One launch of the skeptic worked this rung; no earlier `SKEPTIC.md` was on the branch.

- Head judged: `9c86915b53` (the worker's last commit; code state `b7162ea612`).
- Fix: `1c847e4aef` (Skeptic's fix: the refusal's words where only the attempt with coercion finds the instances).
- Correction: `725e49f579` (the report's and the record's citations after the fix, and the test's sixth refusal).

## 1. The stages

The worker's tables, read from its files: the count of `base` and of `change` equal, and equal to the last landed gate's `explorations/compile-ladder/climb-batch-42/gate/checker-count.txt` (the `#shadow` row aside); the distance on `b7162ea612` the gate's (`explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-42/gate/distance.txt <worker's distance-postedit.txt>` prints `DISTANCE SAME   0`). Each stage started after the last code change: the tuple part's edit and build at 09:48:16 to 09:48:31 UTC (calls `cjVyJc`, `6Fxiux`), the `change` count at 09:50:10 (`hwr6v5`), the distance at 10:11:54 (`8Gg8BR`); the `base` count at 09:30:21 (`1XqZ83`), on the seeded base build, before the first edit (09:33:25, `vjEaZZ`).

My own count stage, in one session, the base build (`/home/user/fortress-base42b`, `2350a5d511`) and then the worker's head, each `time explorations/coordinator/tools/checker-count/run.sh <out> <scratch>` from its tree, under `nice -n 19`, scratch and temporary files outside the base build (its `git status --porcelain` printed nothing after):

    base   real 1m28.058s   #total 0   #crash none   (load at start 4.21 5.97 4.63)
    change real 1m25.314s   #total 0   #crash none   (load at start 2.01 4.84 4.35)

Machine: nproc 4, `model name : Intel(R) Xeon(R) Processor @ 2.30GHz`, `cpu family : 6`, `model : 167`, `cpu MHz : 2300.000`, booted 2026-12-19 06:20:08, OpenJDK 25.0.5.1, FORTRESS_THREADS=1: the worker's machine and boot, its times 95.4 s and 87.1 s, the same size. `diff` of my two tables prints nothing; each equals the worker's `base.txt` and `change.txt`; my two `run.txt` files, each tree's path replaced by `TREE`, are equal, and equal to the worker's `change/run.txt` so replaced. The worker's second pass changed no code (JFR: 0 of 6200 samples in `ambiguousInstances`), so its `change` results stand for `pass`. The report's tables are those of the worker's head; my fix ran no stage again (the brief: the gate's tables on the merged tree are the record).

## 2. The goal and its test first

A Fortress program observes the goal: the compile refuses `app2(hh)` with words that ask for the static arguments. The worker's transcript shows the order (times UTC, call ids):

- 09:29:44 `S2tgke`: the `Expected failure:` line echoed, then `junit.sh qbase` on the seeded base build, before any edit: ` Saw failure, but did not satisfy compile_err_contains; expected` / `File OverloadedFnValueGenericArrow.fss has 3 errors.` / `...AssertionFailedError: Saw wrong failure. compile` / `Tests run: 1,  Failures: 1,  Errors: 0`. First code edit 09:33:25 (`vjEaZZ`), first build 09:34:44 (`1e7w1m`).
- Each growth seen red on the old code before its code: 09:37:01 `W6pD8m` (the four-case form, `has 4 errors.` not satisfied, old compile rc 0); 09:47:55 `Yxzyi3` (the tuple case, red on the old code and, with 4 errors, on `e71ed19599`'s build), before the tuple edit at 09:48:16 (`cjVyJc`).
- 09:49:53 `4eCpJt`, after the last code change and its build: `File OverloadedFnValueGenericArrow.fss has 5 errors.` / ` Saw expected failure` / `OK (1 test)`.

The recordedFailure and recordedPass lines are those runs' lines.

## 3. The diff, against the section and the decisions

`ambiguousInstances` (`scala_src/typechecker/impls/Functionals.scala:380-443`) makes the refusal at the call's inference, not in `Formula.slv` (fork X20, the section's "Not"), by inferring each choice of one arrow per overloaded value with the caller's own inference; both inference paths ask it, and `resolved` refuses the call where the ambiguous overloading is more specific on its declared domain than every applicable candidate, `NoContextError`'s form. The rule is stated as X20 states it: more than one instance that fits, no rule that ranks them, refused; nested domains refused (X20's default); a written or expected-type instance accepted. I read the coercion path's `select` against the base line by line: its body is the base's selection with `positions.zip(types)` in place of `positions`, and `return None` where the base returned `notApplicable` from the same place, which the caller maps to `notApplicable`; asked with the arguments' own types it selects what the base selected.

**Finding (a defect of the change), fixed in `1c847e4aef`.** Where only the attempt with coercion finds the instances, the call is refused, but with the attempt by subtyping's words, not the refusal's. My program `SkNumeralTwo` (`withArg[\T extends Object\](f: T -> ZZ32, x: T)`, `hh(x: ZZ32)` beside `hh(x: RR64)`, `withArg(hh, 5)`), compiled and run:

    old-fortress.sh ... compile SkNumeralTwo.fss && ... run SkNumeralTwo      ->  1
    old-fortress.sh ... compile SkNumeralTwoB.fss && ... run SkNumeralTwoB    ->  2      (hh's declarations swapped)
    bin/fortress compile SkNumeralTwo.fss   (the worker's head)
        - [\T extends Object\](T->ZZ32, T)->ZZ32 is not applicable to an argument of type (AND(ZZ32->ZZ32,RR64->ZZ32), NaturalNumeral[\1,10,5\]).
        File SkNumeralTwo.fss has 1 error.

On the base the order of `hh`'s declarations decided the instance, `T = ZZ32` or, through the numeral's conversion at `T = RR64`, `RR64`: R-1491's defect through the attempt with coercion. `T` is fixed by the argument at `f` (`Specification/basic/inference.tex`, "Instantiation", its first item), so the third item's numeral rule, for a parameter not fixed so, ranks nothing, and P-181 makes the call a static error. The head refuses it, but where no attempt holds a candidate `typedApplicationOfChecked` reports the first attempt's errors (`Functionals.scala:1331-1337` on the worker's head), the attempt by subtyping, which finds no instance at all. The section's step 2 asks for the refusal "its words asking for the static arguments" (`explorations/coordinator/CLIMB-BATCH-42.md:1322`). Ways: (1) where no attempt holds a candidate, report the first attempt that holds an `AmbiguousInstanceError` before the first attempt, one line of the fallback; (2) search the other attempts' errors inside `resolved`, a second reading of the attempts; (3) make the attempt by subtyping read the numeral, which is the attempt with coercion's work. I took (1), in the form the fallback already has (`from.find(...)`), changing which errors are reported only where no attempt holds a candidate and an attempt after the first finds two instances.

Test first, the case written into the rung's test (`compiler_tests/OverloadedFnValueGenericArrow.fss:32-36`: `rr`, `appArg`, `byCoercion(): Object = appArg(rr, 5)`, and its written form `appArg[\RR64\](rr, 5)`, which compiles), its key `has 6 errors.` and a line-35 clause asking for the words:

    echo "Expected failure: on the worker's head (9c86915b53, its build) the harness reports XXXOverloadedFnValueGenericArrow red, 'Saw wrong failure': the compile prints 6 errors, but line 35's refusal of appArg(rr, 5) reads 'is not applicable to an argument of type (AND(ZZ32->ZZ32,RR64->ZZ32), NaturalNumeral...)', not the words that ask for the static arguments, so compile_err_WImatches is not satisfied."
    ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh skhead ProjectFortress/compiler_tests XXXOverloadedFnValueGenericArrow.test
        - [\T extends Object\](T->ZZ32, T)->ZZ32 is not applicable to an argument of type (AND(ZZ32->ZZ32,RR64->ZZ32), NaturalNumeral[\1,10,5\]).
    File OverloadedFnValueGenericArrow.fss has 6 errors.
     Saw failure, but did not satisfy compile_err_WImatches; expected
    Tests run: 1,  Failures: 1,  Errors: 0

After the fix, built once (`ant compileAll`, then the library order, every compile rc 0):

    ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh skfix ProjectFortress/compiler_tests XXXOverloadedFnValueGenericArrow.test
        - [\T extends Object\](T->ZZ32, T)->ZZ32 fits the call's arguments at more than one instance, [\RR64\] and [\ZZ32\], and no rule chooses one: nothing static fixes its static arguments, and the call writes them.
    File OverloadedFnValueGenericArrow.fss has 6 errors.
     Saw expected failure
    OK (1 test)

Settled by the section's step 2 (`CLIMB-BATCH-42.md:1322`); the worker's report does not argue for the other words, and the path is the section's file. R-1390, an open row of the same attempts, is another case: there an attempt with coercion is kept, and this fix changes nothing where an attempt is kept.

No trim. The worker's `mentions` walker repeats the coercion path's local `mentioned` (`Functionals.scala:479-489`); sharing them would move that local out of `checkApplicableWithCoercion`, a refactor of the team's code for ten lines, so I left it. The two caps of 64 (`:582`, `:613`, and `ambiguousInstances`'s) bound two searches that end differently, the coercion attempt's by refusing the call (R-506), the arrows' by a fallback that refuses no valid call, so they are not one decision (section 6).

## 4. Where the fix belongs, and the library's way

The worker followed `NoContextError`'s form (`exceptions/ApplicationError.scala:178`, read in `resolved`), the overloading error that refuses a call only where its overloading is the most specific, and put the decision at the call's inference, where the argument types are; `STypesUtil.inferStaticParamsHelper` holds only a constraint closure. Every call form reaches it: my programs `SkDotted` (a dotted generic method, `Holder.ap(hh)`), `SkCtor` (a generic object's constructor, `Box(hh)`) and `SkOpr` (a generic operator, `hh ODOT 3`) compile and run on the old code (`x`, `box`, `3`) and are refused on the head, each 'fits the call's arguments at more than one instance, [\String, ZZ32\] and [\ZZ32, ZZ32\], and no rule chooses one: ...'. No device is invented where the library has one.

## 5. The test

`compiler_tests/OverloadedFnValueGenericArrow.fss` and `XXXOverloadedFnValueGenericArrow.test` each hold one comment line, are named by the topic, and cite no specification line. Each case read against the specification and the decisions: lines 24 and 25, `app2(hh)` in both orders, P-181; line 26, nested domains, X20's default; line 27, `app3(hh)` beside `app3(f: Any)`, the generic declaration more specific on its declared domain (`inference.tex`, "Declarations are compared on the parameter types they declare ... and not on an instance inferred for the call"); line 28, the tuple element; line 29, written; line 30, `Tag[\T\]` mentions `T` other than as the whole type, so the expected type fixes it (the second item of "Instantiation"); line 35, `T` fixed by `f` at two instances, the numeral's coercion reaching one. `fortress typecheck compiler_tests/OverloadedFnValueGenericArrow.fss` with the rung's build printed the six places (24, 25, 26, 27, 28, 35) and `File OverloadedFnValueGenericArrow.fss has 6 errors.`, line 35 then in the subtyping attempt's words, the finding above.

## 6. My programs, old against new

Under `tmp/rung-checker-function-value-generic-arrow/skeptic/p/` (scratch), compiled with `old-fortress.sh` from the base build and with the head's build, run after:

| program | old compiled | head compiled | walk, old and head |
|---|---|---|---|
| `SkDotted`, `Holder.ap(hh)` | `x` | refused, the words | `x` |
| `SkCtor`, `Box(hh)` | `box` | refused, the words | |
| `SkOpr`, `hh ODOT 3` | `3` | refused, the words | |
| `SkNumeralTwo`, `withArg(hh, 5)`, `hh` at `ZZ32` then `RR64` | `1` | refused (the finding; the words after the fix) | `2` |
| `SkNumeralTwoB`, the same, swapped | `2` | | `1` |
| `SkFixedArg`, `withArg(hh, 5)`, `withArg(hh, "s")`, `withArg(nn, Circle)`, `hh` at `ZZ32` and `String` | `1`, `2`, `2` | `1`, `2`, `2` on the fix's build: one instance each, accepted | |
| `SkWithArgNestedA`/`B`, `withArg(nn, Circle)`, `nn` at `Shape` and `Circle`, both orders | `Circle`, `Circle` | `Circle`, `Circle`: one instance, accepted | |
| `SkGenericArrow`, `app2(gg)`, `gg` generic beside `gg(x: String)` | `7` | `7` (F-473: the generic member is never taken) | |
| `SkWhole`, `whole(hh)` at `f: T` | compiles, dies at run: 'Resource not found : Intersection??.xlation' | the same | |
| `SkCoerceArrowA`/`B`, `a: Fw[\ZZ32\] = hh`, `b: Fw[\String\] = hh` through `coerce(f: T -> ZZ32)` | | `ZZ32 String` in both orders | |
| `SkCoerceOpenA`/`B`, `useFw(hh)` for `useFw[\T\](w: Fw[\T\])` | | refused 'not applicable' in both orders | |

`whole(hh)` is R-559, a generic instantiated at an intersection type, on both codes; the rung does not split a value at a parameter whose whole type is the static parameter, as it should not. Walk's answers follow the order of the declarations (`2` and `1`), as R-1491's notes record for `ChkOrInferA` and `B`; walk checks no static types (P-12), and the section leaves it. The coercion programs are the worker's open item (`CoercionOracle`'s `inferStaticParams`): a target type fixes the coercion's instance, and an open one is refused in both orders, so no run of mine shows that site deciding by order either. The diff holds no mutable variable, field, atomic block or library state, so no run at four threads beside one is owed; walk's code is unchanged, so no sweep of `compiler_tests` under walk.

The model programs: of the names that they and their vocabularies declare more than once, the one passed as a value to a generic function is C5's `signum` in `each(signum, a)` (`explorations/run-c5/fable/lib/ArrayAlgebra.fss:25`), at `f: RR64 → RR64`, a parameter type that mentions no static parameter, so no value there is split; `rmsn` and `sm`, passed to `rows`, are single generic declarations, the mirror case.

## 7. Homes and the ledger

R-1491: home 1, the rung's test; the gather closes it. The words' defect: home 1, the same test's line 35. R-559, measured by `SkWhole`, is open on the ledger already. `ledger.py find --open` on "first solvable branch", "order of the declarations", "attempt with coercion", "not applicable to an argument of type" and "Intersection??" prints R-1491, R-506, R-507, R-1390 and R-559 among the rows that bear on the rung; each stays: R-506 and R-507 are the coercion attempt's own limits, R-1390 the attempts' choice where one is kept, R-559 the run time's. The 23 open rows that cite `Functionals.scala` (`ledger.py find --open --all --cites ...Functionals.scala`) each hold another gap of the file, as the report says; none cites `ApplicationError.scala`. No row filed or widened, by the worker or by me.

## 8. The report and the record

Each provenance line opened with `sed -n` at the worker's head: the ledger line 322 is R-1491's row; `inference.tex:73-77` and `:252-256` say what the report says; `ApplicationError.scala:178` is `NoContextError`; `:197` and `:202-206` are the new error and its words; `Functionals.scala:582` is the coercion path's cap; `:583-644` the `select` refactor. Corrected in `725e49f579`: the citations that my fix moved (`:1401-1408`, `:1404-1406`, `:1406` in REPORT.md and `:1401-1408` in record.md now `:1404-1411`, `:1407-1409`, `:1409`), the historical line's `ApplicationError.scala:1`, a comment's first line, now `:2`, the team's copyright; and REPORT.md section 2, record.md's finding 1 and its FACTS entry now name the sixth refusal. No sentence of the specification is made false: the Appendix I entry (`Specification/appendices/changes.tex:2739-2754`) speaks of a reference to a generic function and R-1009, and nothing in `Specification/` tells how an overloaded value's instance is chosen. No sentence of FACTS or of the skill is made false: F-473 still holds for the calls that compile. The worker's suites ran on its last code state (`ant testQuick`: 86, 263 and 2147 tests, 0 failures; `ant testOneLibrary`: 250, 0 failures). Mine, after my fix, are in section 10.

## 9. The drift check

The site the diff adds is `Functionals.ambiguousInstances` (`:380-443`), of the kind "the declaration that a call or a read runs": whether a call's inference fixes one instance where an argument is an overloaded function value. It is not in `Formula.slv`, and it picks no instance. My fix's site, the fallback of `typedApplicationOfChecked` (`:1331-1340`), decides which attempt's errors a refused call reports, no dispatch. A search of `ProjectFortress/src` for other places that decide the static arguments a call's argument fixes: the callers of `inferStaticParams` and `inferStaticParamsHelper` are the two inference paths (both ask `ambiguousInstances`), `instantiatedReference` (`:965`, a generic reference's own static arguments, the mirror case), `retypedApplication` (`:1559`, which leaves out a function reference's type, `!e.isInstanceOf[FunctionalRef]`, and checks again through the same paths), `STypesUtil.scala:1120` and `:1304` (the inference itself and a dotted method's receiver), `TypeSchemaAnalyzer.scala:141` and `:194` (type schemas, no argument), and `CoercionOracle.scala:156`, `:243` and `:353`, a generic coercion's static arguments, which no run shows deciding by order (section 6; the worker's open item). `Formula.slv`'s `Or` (`Formula.scala:567`) and `TypeAnalyzer.scala:145` stay the general solver and subtyping, by the section. Walk instantiates at run time (P-12). The constant 64 appears at `:582` and `:613` (the coercion attempt's cap, R-506) and in `ambiguousInstances`: two searches with two ends, not one decision. No finding.

## 10. The whole suites, after the fix

Once, after my last change of code, on `1c847e4aef`'s code state (the correction `725e49f579` changes no code), as `tests-running.md` asks for a change of the checker, one after the other:

    ant testQuick
        [junit] Tests run: 86, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 193.312 sec
        [junit] Tests run: 263, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 273.924 sec
        [junit] Tests run: 2147, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 1,074.144 sec
    BUILD SUCCESSFUL
    Total time: 17 minutes 59 seconds

    ant testOneLibrary
        [junit] Tests run: 250, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 508.162 sec
    BUILD SUCCESSFUL
    Total time: 8 minutes 33 seconds

The counts are the worker's: the sixth refused call is a line of the same test file. No program of the tracks is refused by the fix, which changes only the words of a call that no attempt keeps.

## 11. The curator's three criteria

- **Speed.** The new code runs only where an argument's type is an intersection of two or more arrow types at a parameter that mentions a static parameter other than as its whole type, or inside a tuple there; it then runs the call's inference once per choice of arrows, at most 64, else once per arrow of each value. Every other call pays a pattern match per argument. The count stage: 88.1 s on the base, 85.3 s on the head, one run each (section 1); JFR: no sample in the new code. My fix adds one search of the attempts, only on a call that no attempt keeps.
- **The smallest change.** One function and one error class; the coercion path's selection made a function of the positions' types, which a second asking needs; `resolved` one case beside `NoContextError`'s; my fix one line of the existing fallback. Nothing over-built.
- **Correct.** Yes, with the fix: the six refused calls are refused by P-181 and X20 with words that ask for the static arguments, and the written and expected-type forms compile.

## 12. Points to report, and what the rung leaves open

- The test, failing on the base and passing after: section 2; with the sixth case, failing on the worker's head and passing on `1c847e4aef`: section 3.
- The refusal as made: `scala_src/typechecker/impls/Functionals.scala:380-443` (`ambiguousInstances`), called at `:365` and `:637`, read in `resolved` at `:1409`, reported where no attempt is kept at `:1331-1340`; `exceptions/ApplicationError.scala:190-208` (`AmbiguousInstanceError`), its words at `:202-206`.
- The count's and the distance's tables: the worker's head's, equal to the last gate's, no new refusal in the one library (section 1).
- The checker's timing: section 1.
- The drift check's places: section 9.
- Open rows that cite the edited files: section 7.
- Sentences of the specification made false: none (section 8).

Left open, neither a fork nor an ask: (1) `CoercionOracle`'s inference of a generic coercion's static arguments (`scala_src/typechecker/CoercionOracle.scala:156`, `:243`, `:353`) solves its constraint by `inferStaticParams`, so an overloaded value could fix a coercion's instance by its first branch; P-181 settles it as the same refusal, no run shows it (section 6), and it waits for a batch after one does. (2) Past 64 choices of arrows, `ambiguousInstances` tries one value's arrows at a time with the others whole, so an ambiguity that needs two values' arrows chosen at once can be missed, and such a call compiles at the instance of their first branches (`Functionals.scala:433-435`); the worker's decision 7, no run shows it.

## 13. Verdict

Approved. The change does what the section asks, test first, with its stages, timings and suites; my fix gives the refusal its words where only the attempt with coercion finds the instances, settled by the section's step 2; nothing is contested.
