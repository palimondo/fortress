<!-- Climb batch 42b, rung Q: the compiled checker refuses a call whose overloaded function value fits a generic declaration's parameter at more than one instance (R-1491; the dispatch edge-case suite's case F4). -->

# Rung Q: an overloaded function value at a generic arrow that two of its declarations fit, refused as ambiguous

- problem: `app2(hh)`, `app2[\T extends Object, U extends Object\](f: T -> U)` with `hh(x: ZZ32)` and `hh(x: String)`, compiled with `T` fixed by the order of `hh`'s declarations, since the checker solves an `Or` by its first solvable branch, one branch per arrow (R-1491): `explorations/fortress-gap-ledger.md:322`
- spec: a static parameter that nothing static fixes is a static error, and the program writes the static arguments, the mirror case of a generic function's reference: `Specification/basic/inference.tex:252-256`; a parameter's static parameter "is fixed by the argument at that position": `Specification/basic/inference.tex:73-77`
- precedent: an overloading error that carries the overloading's candidate, so that the call is refused only where that overloading is the most specific, as `NoContextError`'s unfixed size is: `ProjectFortress/src/com/sun/fortress/exceptions/ApplicationError.scala:178`, read at `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:1404-1411`; the coercion path's cap of 64 combinations: `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:582`
- deviation: the refusal's words take the mirror case's, "nothing static fixes its static arguments, and the call writes them", with "call" for the passage's "reference": `ProjectFortress/src/com/sun/fortress/exceptions/ApplicationError.scala:202-206`
- deviation: nested domains, `nn(x: Shape)` beside `nn(x: Circle)`, are refused, which no text covers (fork X20): `ProjectFortress/compiler_tests/OverloadedFnValueGenericArrow.fss:26`
- deviation: the coercion path's selection is now a function of the positions' types, so that it can be asked again at each arrow: `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:583-644`
- historical: `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala` and `ProjectFortress/src/com/sun/fortress/exceptions/ApplicationError.scala`, both of the 2012 tree: `ProjectFortress/src/com/sun/fortress/exceptions/ApplicationError.scala:2`

One launch worked this rung. Commits: `efe11be6d2` (step 1, the test), `e71ed19599` and `b7162ea612` (step 2, the refusal; the second takes an overloaded value inside a tuple argument at its arrows too), and the commits of this report and record.md. The stages and the suites ran on `b7162ea612`'s code.

## 1. What changed and why

The goal: a call of a generic declaration whose argument is an overloaded function value, at a parameter whose type mentions a static parameter other than as its whole type, is refused where the value's declarations fit it at more than one instance; the order of the value's declarations no longer fixes the call's static arguments. A call that writes them, or whose expected type leaves one instance, compiles as before.

On the base, the value's type is the intersection of its arrows in the order of its declarations (`Functionals.scala:2400-2404` on the base), the subtype check of an intersection against an arrow makes one branch per arrow (`scala_src/types/TypeAnalyzer.scala:145`), and `Formula.slv` solves the `Or` by its first solvable branch (`scala_src/typechecker/Formula.scala:567`). So `app2(hh)` compiled at `T = ZZ32`, and the same call with `hh`'s declarations swapped at `T = String` (R-1491's notes; ChkOrInferA, ChkOrInferB).

The change, all in the call's inference (`scala_src/typechecker/impls/Functionals.scala`):

- `ambiguousInstances` (`:380-443`): one function that makes the decision. Each argument whose type is an intersection of two or more arrow types, at a parameter whose type mentions a static parameter of the declaration other than as its whole type, is taken at one of its arrows at a time; an overloaded value that is an element of a tuple argument at a tuple parameter of its size is taken so too. Each choice of one arrow for each such value is inferred apart, by the caller's own inference; more than one distinct instance (static arguments compared by type equivalence) is the refusal. Past 64 choices, the choices of one argument at a time are tried, the other arguments whole. At a parameter whose whole type is a static parameter, the value fixes it whole (`T` is the intersection), one instance, so the value is not split there.
- `checkApplicableWithInference` (`:353-367`): at the fixed point, the candidate is returned only where `ambiguousInstances` finds at most one instance; otherwise the overloading error `AmbiguousInstanceError`.
- `checkApplicableWithCoercion` (`:583-644`): its selection (the attempts and the narrowest of them) is now `select(types)`, a function of the positions' types, and the candidate it selects is refused in the same way, `select` asked again at each arrow. Without this, the call that the inference by subtyping refuses compiles through the attempt with coercion, which solves the same `Or` by its first branch (section 5, run 4).
- `resolved` (`:1404-1411`): an `AmbiguousInstanceError` whose overloading, on its declared domain, is more specific than every applicable candidate refuses the call, as `NoContextError`'s unfixed size does; where another declaration of the callee is more specific, that one is the call's.
- `exceptions/ApplicationError.scala:190-208`: the error `AmbiguousInstanceError(arrow, instances, candidate)`, its instances listed in sorted order, so that the words do not follow any order of the declarations.

The refusal's words, as the compile prints them:

    ProjectFortress/compiler_tests/OverloadedFnValueGenericArrow.fss:24:21-26:
        Could not check call to function app2
        - [\T extends Object, U extends Object\]T->U->Tag[\T\] fits the call's arguments at more than one instance, [\String, ZZ32\] and [\ZZ32, ZZ32\], and no rule chooses one: nothing static fixes its static arguments, and the call writes them.

Walk checks no static types until it runs the checker (P-12), and is unchanged.

Lines: `git diff --numstat 2350a5d511 -- ProjectFortress/src` prints `20 0 .../ApplicationError.scala` and `144 55 .../Functionals.scala`; of Functionals' 144 added lines, about 50 are the coercion path's selection moved, re-indented, into `select`.

## 2. The test: failing and passing runs

`ProjectFortress/compiler_tests/OverloadedFnValueGenericArrow.fss`, a plain component, and its refusal test `XXXOverloadedFnValueGenericArrow.test`, the form of `compiler_tests/XXXBoundCheckSameNameTwoScopes.test`: five calls refused, each in its own declaration, `app2(hh)` (line 24), `app2(kk)` with the declarations swapped (25), `app2(nn)` at nested domains (26), `app3(hh)` beside a less specific `app3(f: Any)` (27), `appPair((hh, 1), 2)`, the value inside a tuple argument (28); and two that compile, `app2[\String, ZZ32\](hh)` (29) and `fixedByExpected(): Tag[\ZZ32\] = app2(hh)` (30). The keys: `compile_err_contains=File OverloadedFnValueGenericArrow.fss has 5 errors.` and a `compile_err_WImatches` that names each refused line with its instances.

The test grew in three steps, each seen red on the base's code before its code; every failing run is through the harness.

Run 1, step 1's program (three refusals and the written and expected forms in one `run()`), on the worktree's build before any edit, which is the base's (seeded, `2350a5d511`):

    echo "Expected failure: on the base's code the harness reports XXXOverloadedFnValueGenericArrow red, 'Saw wrong failure', since the checker compiles every call of the program (0 errors) and the output does not satisfy compile_err_contains=File OverloadedFnValueGenericArrow.fss has 3 errors."
    ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh qbase ProjectFortress/compiler_tests XXXOverloadedFnValueGenericArrow.test

     Saw failure, but did not satisfy compile_err_contains; expected
    File OverloadedFnValueGenericArrow.fss has 3 errors.
    1) ProjectFortress/compiler_tests/OverloadedFnValueGenericArrow(com.sun.fortress.tests.unit_tests.FileTests$CommandTest)junit.framework.AssertionFailedError: Saw wrong failure. compile
    Tests run: 1,  Failures: 1,  Errors: 0

A direct `bin/fortress compile` of the program on the same build printed nothing and exited 0.

Run 2, after step 2's first build. The callee beside a less specific declaration, `app3(hh)`, was added to hold `resolved`'s part, first as a fourth binding in the same `do` block, seen red on the old code (the base build, `old-fortress.sh`: 'Saw wrong failure', `File OverloadedFnValueGenericArrow.fss has 4 errors.` not satisfied). On the change, that form showed 1 error of the 4: the first refused binding hid the rest, since a binding whose initialiser the checker refuses leaves its body unchecked. So each case went into its own declaration, a function whose body is the call. This form, on the old code:

    echo "Expected failure: on the old code (the base build) the harness reports XXXOverloadedFnValueGenericArrow red, 'Saw wrong failure', since the checker compiles every declaration of the final program (0 errors) and the output does not satisfy compile_err_contains=File OverloadedFnValueGenericArrow.fss has 4 errors."
    /home/user/fortress-base42b/explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base42b <tree>/tmp/old-caches junit <tree>/ProjectFortress/compiler_tests/XXXOverloadedFnValueGenericArrow.test

     Saw failure, but did not satisfy compile_err_contains; expected
    File OverloadedFnValueGenericArrow.fss has 4 errors.
    ...junit.framework.AssertionFailedError: Saw wrong failure. compile
    Tests run: 1,  Failures: 1,  Errors: 0

and a direct compile of it with the old code printed nothing, `old-compile-rc=0`. On `e71ed19599` it passed: `File OverloadedFnValueGenericArrow.fss has 4 errors.`, ` Saw expected failure`, `OK (1 test)`.

Run 3, the tuple case added (`appPair((hh, 1), 2)`), on the old code and on `e71ed19599`, before the tuple change was built:

    echo "Expected failure: on the old code (the base build) the harness reports XXXOverloadedFnValueGenericArrow red, 'Saw wrong failure', since the checker compiles every declaration of the program with the tuple case (0 errors), not satisfying compile_err_contains=File OverloadedFnValueGenericArrow.fss has 5 errors."
     Saw failure, but did not satisfy compile_err_contains; expected
    File OverloadedFnValueGenericArrow.fss has 5 errors.
    Tests run: 1,  Failures: 1,  Errors: 0

    echo "Expected failure: on step 2's build (e71ed19599) the harness reports the test red, 'Saw wrong failure', with 4 errors: the overloaded value inside the tuple argument, appPair((hh, 1), 2) at line 28, is not refused."
    ProjectFortress/compiler_tests/OverloadedFnValueGenericArrow.fss:27:23-28:
    File OverloadedFnValueGenericArrow.fss has 4 errors.
     Saw failure, but did not satisfy compile_err_contains; expected
    File OverloadedFnValueGenericArrow.fss has 5 errors.

The passing run, on `b7162ea612`, the last change of code:

    ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh qfix3 ProjectFortress/compiler_tests XXXOverloadedFnValueGenericArrow.test
    ProjectFortress/compiler_tests/OverloadedFnValueGenericArrow.fss:28:21-38:
        Could not check call to function appPair
    File OverloadedFnValueGenericArrow.fss has 5 errors.
     Saw expected failure
    OK (1 test)

Since the skeptic's fix `1c847e4aef`, the test holds a sixth refused call, `appArg(rr, 5)` (line 35), which only the attempt with coercion finds at two instances, `[\RR64\]` and `[\ZZ32\]`, and its written form `appArg[\RR64\](rr, 5)` (line 36), which compiles; its key counts `has 6 errors.` (`SKEPTIC.md`).

The test is a refusal test, not an expected failure of a defect: its `XXX` name makes the compile's failure the pass (fork X18), so the "first `XXX` test shown red on a deliberate fix" is run 3's second run, the test red on code without the tuple part of the fix.

The three questions. The test catches the instance chosen by the order of the declarations, in either order, at nested domains, inside a tuple argument and beside a less specific declaration of the callee, and an over-wide refusal of the written and the expected-type forms. Nothing that already ran passed an overloaded function value at a generic arrow that two declarations fit (the review's probes found it). The smallest thing is this one program.

## 3. Where the fix belongs, and the precedent search

The feature table's inference row and B.6 name the checker's inference; the brief names `STypesUtil.inferStaticParams`/`inferStaticParamsHelper` or `Functionals.checkApplicableWithInference`, and not `Formula.slv`, which every constraint of the checker solves (fork X20). The split needs the argument types, which only the callers of the inference hold (`inferStaticParamsHelper` takes a closure that makes the constraint), and both callers that infer a call's static arguments are in `Functionals.scala`: `checkApplicableWithInference` and `checkApplicableWithCoercion`. So the decision is one function there, `ambiguousInstances`, that each calls with its own inference.

The ways the code offers, and the choice:

1. A refusal in `Formula.slv`'s `Or`: every constraint of the checker passes there, overloading checks and coercions among them; the drift check names it a finding. Not taken.
2. The `Or`'s branches read after the constraint is made, each solved apart: `reduce` keeps only the weakest branches (`Formula.scala:459-470`), so nested domains merge into one branch, `T <: Shape` (the probes NestedA and NestedB, section 5, both `Shape` on the base), and X20's nested case would not be refused. Not taken.
3. Each arrow taken apart at the argument, inferred by the caller's own inference: one instance per arrow by the rules within one arrow, nested domains included. Taken.
4. Only the inference by subtyping: the attempt with coercion then accepts the call by the `Or`'s first branch (section 5, run 4). Not taken.

Precedent: `NoContextError` with its `unfixedSize` candidate (`ApplicationError.scala:178`, `Functionals.scala:1407-1409`), an overloading error that refuses the call only where its overloading would be the most specific; the new error is read beside it. The cap of 64 follows the coercion path's (`Functionals.scala:582`). No earlier rung repaired this defect; one site.

## 4. What the specification settles

`Specification/basic/inference.tex:73-77`: a type parameter that a parameter's type mentions other than as its whole type "is fixed by the argument at that position"; the sentence assumes one instance. `:252-256`, the mirror case: where nothing static fixes a static argument, it is a static error and the program writes it. P-181: the order of declarations never decides a call; with no rule that picks an instance, a static error (`explorations/reviews/jvm-name-collisions-2026-12-17/SETTLED.md`, "Short answer"). Nested domains, which no text covers, are refused by fork X20's default (SETTLED.md:57).

## 5. Programs run old against new

1. `ChkOrInferA` and `ChkOrInferB` are cited from the brief (compiled against the prelude: `ZZ32`, `String`); on the change their call is the test's lines 24 and 25, refused.
2. `tmp/.../probe/NestedA.fss` and `NestedB.fss` (`hh(x: Shape)` beside `hh(x: Circle)`, both orders), on the base build in this worktree before the edit, compiled and run: `app2(hh) instantiates T at Shape` both. On the change: the test's line 26, refused, `[\Circle, ZZ32\] and [\Shape, ZZ32\]`.
3. `OverloadedFnValueGenericArrow.fss`, each of its forms: 0 errors on the old code; 4, then 5 errors on the change (section 2).
4. The coercion path's part, run off: a copy of `Functionals.scala` with `select`'s check replaced by `None`, compiled into a scratch folder ahead of the build (`compiler.md`, "Testing an edit here"), at `e71ed19599`, compiling the 4-case program: `OverloadedFnValueGenericArrow.fss:26:23-28:` and `File OverloadedFnValueGenericArrow.fss has 1 error.`: only the call beside `app3(f: Any)` was refused, the three others compiled through the attempt with coercion.

## 6. The checker's count, distance and timing

Every path the edit changes is under `ProjectFortress/src/com/sun/fortress/scala_src/` or `exceptions/`, so both stages run, once, on the final code, `b7162ea612`; no change of code followed either stage's start. Their before is the last landed gate's tables, `explorations/compile-ladder/climb-batch-42/gate/checker-count.txt` and `distance.txt`.

**The count.** The timing run of the change (below) is the count on the final code: `tmp/.../count/change.txt`, the stage's `run.sh` on `b7162ea612`. Against the gate's table:

    diff <(grep -v '^#shadow' tmp/.../count/change.txt) <(grep -v '^#shadow' explorations/compile-ladder/climb-batch-42/gate/checker-count.txt)

prints nothing: every api 0, `#total 0`, `#locations 0`, `#crash none`. No declaration of the one library is refused.

**The distance.** `explorations/coordinator/tools/distance/run.sh tmp/rung-checker-function-value-generic-arrow/distance-postedit.txt tmp/rung-checker-function-value-generic-arrow/dist-post` on `b7162ea612`, rc 0:

    #total	0
    #crash	none
    #seconds	152	FortressLibrary 93

`explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-42/gate/distance.txt tmp/rung-checker-function-value-generic-arrow/distance-postedit.txt` prints `DISTANCE SAME   0`. Every kind 0, as the gate's. The per-site lists, `dist-post/errors.tsv` and `explorations/compile-ladder/gate/distance-sites.tsv`, hold only their header rows: no site moved, none to read by row.

**The checker's time** (`compiler.md`, "The checker's time", steps 1 to 6; P-148). Machine: nproc 4; `model name : Intel(R) Xeon(R) Processor @ 2.30GHz`, `cpu family : 6`, `model : 167`, `cpu MHz : 2300.000`; booted 2026-12-19 06:20:08; OpenJDK 25.0.5.1; FORTRESS_THREADS=1; each run under `nice -n 19` beside one other rung's agent. Load at the base run's start 1.76 2.15 3.05, at the change's 3.28 4.05 3.75 (`uptime`).

1. The change, correct with its tests: `b7162ea612`.
2. `base`: the worktree before any edit, which is the base build's code (seeded from `/home/user/fortress-base42b` at `2350a5d511`), so the base build itself ran nothing: `time explorations/coordinator/tools/checker-count/run.sh <tree>/tmp/rung-checker-function-value-generic-arrow/count/base.txt <tree>/tmp/rung-checker-function-value-generic-arrow/count/base`, `real 1m35.440s`. `change`, the same command named `change` on `b7162ea612`: `real 1m27.085s`. (A first `change` run on `e71ed19599`, before the tuple part, took `1m35.328s`, with the same table.)
3. The second pass: a JFR profile of the count stage's checker on `b7162ea612` (section 14's command). Top frames: `Walker.walkCases7$` 8.74%, `Walker.walkCases5` 3.97%, `List.prependedAll` 3.66%, `Walker.walkCases4` 3.63%. Of 6200 execution samples, 0 have `ambiguousInstances` on their stack, 43 `checkApplicableWithInference` and 2 `checkApplicableWithCoercion` (on `e71ed19599`: 0, 38 and 1 of 5081). The new code takes no measurable time, so the pass shows no gain and changes no code.
4. No `pass` run: the second pass changed nothing, so `change`'s results stand for it, and the suites were not run again.
5. No memo, no reuse of an answer.
6. The tables: `diff base.txt change.txt` prints nothing (`TABLES-EQUAL`); the `run.txt` files, each tree's path replaced by `TREE`: `diff <(sed "s#$W#TREE#g" base/run.txt) <(sed "s#$W#TREE#g" change/run.txt)` prints nothing (`RUNTXT-EQUAL`), 34 lines each.

## 7. The whole suites

Once, on `b7162ea612`'s code, the last change of code, as `tests-running.md` asks for a change of the checker, one after the other:

    ant testQuick
        [junit] Tests run: 86, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 105.761 sec      (fast-library)
        [junit] Tests run: 263, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 148.803 sec     (fast-othercompiler)
        [junit] Tests run: 2147, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 591.671 sec    (fast-compiler)
    BUILD SUCCESSFUL
    Total time: 9 minutes 54 seconds

    ant testOneLibrary
        [junit] Tests run: 250, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 426.255 sec
    BUILD SUCCESSFUL
    Total time: 7 minutes 8 seconds

Against the last gate's summary (`explorations/compile-ladder/climb-batch-42/gate/summary.txt:2-3`, `:73-74`): the compiler track 2146 to 2147, the new test; library 86, othercompiler 263 and onelibrary 250 as they were. No program of the tracks is refused by the new refusal. A run of `ant testQuick` on `e71ed19599`, started before the tuple case was found, was stopped partway; nothing of it is used.

Not run, as the brief says: step 7's list of the interpreter's suite on the compiled path (a refusal makes no listed program pass, and the gate judges the list), and `ant testSystem` and the demos (walk is unchanged).

## 8. Sentences of the specification made false

None. `grep -rn '~1491' Specification --include=*.tex` prints nothing. `grep -rn '1491\|overloaded function value\|more than one instance' Specification --include=*.tex` prints nothing. The inference chapter's instantiation bullets (`basic/inference.tex:66-111`) assume one instance and do not say how one is chosen among several; the Appendix I entry's effect (`appendices/changes.tex:2739-2754`) describes a reference to a generic function and R-1009's refusal, not an overloaded value's instance. The gather may add an effect sentence: since this rung, the compiled checker refuses a call whose overloaded function value fits a generic parameter at more than one instance.

## 9. Points to report

- The test, failing on the base with its expected failure echoed, and passing after: section 2.
- The refusal as made: `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:380-443` (`ambiguousInstances`), called at `:365` (`checkApplicableWithInference`) and `:637` (`checkApplicableWithCoercion`), read at `:1409` (`resolved`); the error `ProjectFortress/src/com/sun/fortress/exceptions/ApplicationError.scala:197` (`AmbiguousInstanceError`); its words in section 1.
- The count's and the distance's tables against the last landed gate's, and each new refusal in the one library: section 6.
- The checker's timing: section 6.
- The drift check's places: section 12.
- Open rows that cite the edited files: section 13.
- Sentences of the specification made false: none, section 8.

## 10. Decisions

1. **Where the refusal is made: each overloaded value taken at one arrow at a time, by the call's own inference, in one function of `Functionals.scala` that both inference paths call.** Ways not taken: a refusal in `Formula.slv`'s `Or`, which every constraint of the checker solves (the brief's "Not"; the drift check's finding); the reduced constraint's branches solved apart, which misses nested domains, since `reduce` keeps only the weakest branches (section 5, run 2: `Shape` in both orders on the base); `STypesUtil.inferStaticParamsHelper`, which holds no argument types, only a closure that makes the constraint. Evidence: sections 3 and 5.
2. **Both inference paths ask it.** Way not taken: the inference by subtyping alone. Evidence: with the coercion path's check off, three of the four refusals compiled through the attempt with coercion (section 5, run 4).
3. **The refusal is an overloading error that carries its overloading's candidate, read in `resolved` as `NoContextError`'s unfixed size is: the call is refused where that overloading, on its declared domain, is more specific than every applicable candidate.** Ways not taken: a plain not-applicable error, under which a less specific declaration of the callee, `app3(f: Any)`, would run silently where the generic one fits at two instances; a refusal at the call whatever the other candidates, which would refuse a call that a more specific declaration of the callee takes. Evidence: the test's line 27, `besideAny(): Object = app3(hh)`, refused.
4. **Compared on the declared domain** (`Some(d)` in `resolved`), not on the instance found (`NoContextError` passes `None`), so that the comparison does not follow whichever instance the order found first.
5. **Nested domains refused** (fork X20's default; `SETTLED.md:57`, "the reading that needs no new rule is the static error wherever more than one instance fits"). Way not taken: P-48's bound rule read over the disjunction, the wider instance (`Shape`), which no text gives.
6. **An overloaded value inside a tuple argument at a tuple parameter of its size is split too.** Way not taken: top-level arguments only, which left `appPair((hh, 1), 2)` accepted by the order of declarations on the inference path, while the coercion path, whose positions are flattened, would split it (section 2, run 3). P-198: the structure takes every case that the rule names.
7. **Every choice of arrows tried up to 64 choices; past 64, the choices of one argument at a time, the others whole.** Ways not taken: no cap, whose product grows with the arrows of several values; refusing the call past 64 as the coercion path's combinations do (R-506), which would refuse valid calls. The fallback finds only instances that fit, so it can miss an ambiguity of two values at once past 64 choices, never refuse a valid call.
8. **Instances compared by type equivalence (`analyzer.equivalent`), and listed in the words in sorted order.** Way not taken: the order found, which follows the declarations' order and would make the words depend on it.
9. **The words take the mirror case's** (`inference.tex:252-256`: "nothing static fixes its static arguments, and the ... writes them"), with "call" for "reference", after the instances found. Way not taken: the error text of `signalAmbiguity` ('Ambiguous call'), which names declarations, not instances.
10. **The test: one program, each refused case in its own declaration, grown twice after step 1, each growth seen red on the old code before its code.** Ways not taken: a file per case (the family rule, fork X18); the calls as bindings in one block, where the first refusal hides the rest (section 2, run 2).
11. **The count on the final code is the `change` timing run, not a third run.** It is the stage's `run.sh` on `b7162ea612`, the code that every later step ran; running it again would repeat it.
12. **Walk untouched** (P-12; the brief), and `CoercionOracle`'s inference of a generic coercion's static arguments untouched: no library declares a coercion from an arrow type, and no run shows the case (section 11).

## 11. Defects and their homes

- R-1491: fixed here, home 1, `compiler_tests/XXXOverloadedFnValueGenericArrow.test` (a refusal test over a plain component, fork X18); the gather closes the row with it.
- The overloaded value inside a tuple argument, which step 2's first commit left accepted by the order of declarations (section 2, run 3): fixed here, home 1, the same test's line 28. Never on the base's ledger: the base accepted every form.
- A site this change does not reach, read in the code, no run shows it: `CoercionOracle`'s inference of a generic coercion's static arguments (`scala_src/typechecker/CoercionOracle.scala:156`, `:243`, `:353`) solves its constraint by `inferStaticParams` too, so a program's own generic coercion from an arrow type, applied to an overloaded function value, would take the first branch. No library declares a coercion from an arrow type (`grep -n 'coerce\[\\[^)]*->' Library/*.fs? ProjectFortress/LibraryBuiltin/*.fs?` prints nothing). No row: no run shows it.

## 12. The drift check's places

The site this diff adds: `Functionals.ambiguousInstances` (`:380-443`), of the kind "the declaration that a call or a read runs": it decides whether a call's inference fixes one instance where an argument is an overloaded function value. Its two callers ask it; neither decides it again. A search of `ProjectFortress/src` for other places that decide an overloaded value's instance or the declaration it passes:

- `Formula.slv`'s `Or` (`scala_src/typechecker/Formula.scala:567`) and `TypeAnalyzer.pSubInner`'s intersection case (`scala_src/types/TypeAnalyzer.scala:145`): the general solver and subtyping, which still take the first branch for every other `Or`; not edited (the brief's "Not").
- `CodeGen.declarationReceivedAt` (`compiler/codegen/CodeGen.java:5345-5361`): the code generator's choice of the declaration that a value received at an arrow type passes (F-473). It decides which declaration the now unique instance's arrow takes, not the instance: no second decision of the same thing.
- `Functionals.instantiatedReference` (`:941` on the base, now `:953`) and R-1009's refusal: a reference to a generic function at an arrow type, the mirror case; another decision, of a generic function's own static arguments.
- `CoercionOracle`'s three `inferStaticParams` calls: section 11, not reached.
- Walk: no static instance (P-12).

## 13. Open rows that cite the edited files

`python3 explorations/coordinator/tools/ledger.py find --open --all --cites ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala` lists R-506, R-507, R-756, R-764, R-805, R-1007, R-1012, R-1015, R-400, R-1009, R-1286, R-1292, R-1390, R-1535, R-579, R-1017, R-1444, R-1456, R-1008, R-480, R-482, R-1085, R-1298. Each holds another gap of the same file (a coercion attempt's cap or its untyped function argument, sizes, reductions, a generic reference's expected type, numerals, `case` forms, a spread argument), none an overloaded value's instance; each stays (P-180, fork X3: no row beyond the section's). R-506's cap of 64 combinations stands in `select` as it stood. `ApplicationError.scala`: no row cites it.

## 14. Commands

- The JFR profile of the count stage's checker, without the stage's table: from the tree, `java $(grep -v "^#" bin/fortress_jvm_flags) -Xmx4g -Xss64m -XX:StartFlightRecording=filename=<scratch>/count.jfr,settings=profile -Dfortress.caches=<scratch>/caches -Dfortress.analyzer.overload.cache=false -cp "<count-scratch>/classes:$(bin/fortress_classpath | tail -1)" WorldFlip -stop check Library/FortressLibrary.fss`, the classes of an earlier count run's scratch holding `WorldFlip` and the instrumented `StaticChecker`; then `jfr view --width 200 hot-methods count.jfr`, and `jfr print --events jdk.ExecutionSample --stack-depth 200 count.jfr` with an awk count of the samples whose stack holds a method.

## 15. Rules for the skills

- A compiled refusal test whose cases are local bindings in one block counts one error: a binding whose initialiser the checker refuses leaves the rest of the block unchecked (section 2, run 2: 1 error of 4). Put each refused case in a declaration of its own, as a function whose body is the call.
