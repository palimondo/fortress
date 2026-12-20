# Climb batch 42c, rung D2: the checker's overloading check over varargs expansions and lone parameters

- problem: the dispatch edge-case suite's cases V7 and V8 (`explorations/reviews/dispatch-edge-suite-2026-12-17.md:87-105`) and the rows R-1501, R-1554, R-1504, R-1543 and R-1439 (`explorations/fortress-gap-ledger.md:797`, `:814`, `:799`, `:808`, `:785`), each the compiled checker reading a declaration's domain at a length other than the one at which a call meets it.
- spec: `Specification/basic/overloading.tex:246-290` ("Applicability for Functionals with Varargs and Keyword Parameters"); `Specification/basic/overloading.tex:222-238` ("Applicability to Dotted Method Calls", the call's argument type `C`, `()` for a call of no arguments); `Specification/advanced/overloading.tex:531-575` ("Declarations with Static Parameters").
- precedent: R-1485's loop over a varargs declaration's expansions beside a declaration without varargs, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:781-810` at the base `47ec9dd496`, with `varargsArity` and `expandedAt` (`:837-857` there); R-1497's grouping of a lone type-parameter method, `atOneParameter` (`:880-908` there).
- deviation: the Meet Rule's cover case, `coverageRule` (`OverloadingChecker.scala:1100`), and the memo's key, `validOverloading` (`:989`) with `validOverloadingMemo` (`:976`), edited beside the section's members, since both read the thirds that `meetRule` reads; three new helpers, `arityOf`, `readAt` and `declarationsAt` (`:816-841`); R-1504's case in `ProjectFortress/compiler_tests/VarargsExpansionMeetThird.fss:9-11` (form C, typecheck) and not in `tests/VarargsExpansionDispatch.fss` (form W7), since walk refuses the set (R-1514); two cases added beyond the section's list, `ProjectFortress/compiler_tests/XXXVarargsExpansionMeet.fss:8-10` and `ProjectFortress/tests/NullaryBesideLoneParameterRefused.fss:19-22`, each a defect measured on the base and repaired here.
- historical: `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:1`, the team's file (added `5a68404fdf`, 2012-07-19); every test file edited is the revival's.

Two launches worked this rung. The first (its transcript's commits `742c48e0aa` and `09ef8b2ff6`, and step 3's edit uncommitted and built) was stopped by a restart of the machine while its run of step 3's tests was under way; the second, this report's, took over at that head: it ran step 3's tests, committed step 3 (`8773d1c5c7`), added two measured cases (`9443766558`), and ran the stages, the timing, the suites and step 10. The machine's restart changed the host's CPU (2.30 GHz before, 2.10 GHz after), so the base's timing was taken again on the new boot (below, "The checker's time").

## 1. What changed and why

The goal: the compiled checker reads each declaration of an overload set at every number of arguments at which a call can meet it, and a domain of type `()` at length zero, as the specification and walk read them. So it refuses two varargs declarations whose expansions meet where no rule decides between them, accepts a set whose meet only a varargs declaration's expansion declares, and refuses a dotted method whose lone parameter can be `()` beside a method of no parameters.

- **Step 1, the tests** (`742c48e0aa`). The three walk refusal programs of R-1518's fix, keyed on walk's words alone, now name the checker's too, form R: `ProjectFortress/tests/VarargsExpansionsMeetEmptyRefused.test:1`, `VarargsExpansionsMeetEmptyNestedRefused.test:1`, and `VarargsExpansionsMeetFunctionalMethodRefused.test:1`, whose program gains the dotted pair of R-1554, `P.n(xs: ZZ32...)` beside `P.n(ys: String...)` (`VarargsExpansionsMeetFunctionalMethodRefused.fss:12-15`). A new refusal program, `ProjectFortress/tests/NullaryBesideLoneParameterRefused.fss`, holds R-1543's `Q[\T\]` and R-1439's `Both`, keyed on walk's first refusal and the checker's refusal of each pair. R-1504's set goes into the compiled test of its family, `compiler_tests/VarargsExpansionMeetThird` (decision 1).
- **Step 2, varargs** (`09ef8b2ff6`), in `checkOverloading(containingKindAndName, ...)` (`OverloadingChecker.scala:784-812`): every pair of the set with a varargs declaration is read at each number of arguments that both take, beside the signatures' own reading at one varargs argument: a declaration without varargs at its own number, as before, and two varargs declarations at each number from the larger's plain ones to one past the most elements that a signature of the set has, which stands for every greater number (decision 2). `readAt` (`:824-831`) reads a declaration at a number, through `expandedAt`; `declarationsAt` (`:836-841`) offers each varargs declaration's expansion at the pair's number as a third declaration to the Meet Rule (`meetRule`, `:1061`) and its cover case (`coverageRule`, `:1100`). The memo of valid pairs keys each signature with its varargs arity (`:989`), since the thirds now depend on it.
- **Step 3, `()`** (`8773d1c5c7`): `tupleParamSpread` (`:247-251`) reads a dotted method's one parameter of type `()` as no parameter, the receiver alone, as a method of no parameters is read; `atOneParameter` (`:926-930`) reads a method of no parameters beside one whose lone parameter has a type parameter's type with the empty tuple `()` as its parameter, so the pair is judged as the type parameter beside any other one parameter type (R-1497's reading, now at length zero too).
- **Two more cases** (`9443766558`), each a defect that the old code's checker showed and walk refuses, written into its family's file: `g(a: ZZ32, xs: Any...)` beside `g(a: Any, xs: ZZ32...)` and `g(a: ZZ32, b: ZZ32)` (`compiler_tests/XXXVarargsExpansionMeet.fss:8-10`), whose expansions meet at three arguments where nothing covers them; and `object R` with `p(x: ())` beside `p()` (`tests/NullaryBesideLoneParameterRefused.fss:19-22`), one domain of length zero.

The refusals' words, as the one library's compiles print them in step 7's driver, `explorations/coordinator/tools/suite-compiled/run.sh <list of the four> - <work> <out>`, on `8773d1c5c7`, the tree's path cut:

    ProjectFortress/tests/VarargsExpansionsMeetEmptyRefused.fss:6:1-23:
    ProjectFortress/tests/VarargsExpansionsMeetEmptyRefused.fss:7:1-26:
        There are multiple declarations of f with the same parameter type: ()
    ...
        Invalid overloading of m in object Q:
         (Q[\T\], T)->String @ ProjectFortress/tests/NullaryBesideLoneParameterRefused.fss:7:3-29
     and Q[\T\]->String @ ProjectFortress/tests/NullaryBesideLoneParameterRefused.fss:8:3-21
    ...
        Invalid overloading of n in object Both:
         Nullary->String @ ProjectFortress/tests/NullaryBesideLoneParameterRefused.fss:15:3-25
     and Wide[\()\]->ZZ32 @ ProjectFortress/tests/NullaryBesideLoneParameterRefused.fss:12:3-19

`VarargsExpansionsMeetFunctionalMethodRefused.fss` has 3 errors: the functional `m` pair twice, 'There are multiple declarations of m with the same parameter type: ()' and '... : T', once read in the trait without `self` and once among the component's functions with it, as the old code reports a plain duplicate functional method twice too (`FunctionalMethodPlainDuplicate`, below, 2 errors on both codes), and the dotted `n` pair once.

## 2. The tests: failing on the base, passing after

Every failing run below ran on the base's code: step 1's three in the first launch, before its first build of an edit (`ant compileAll` of step 2 ended at 23:38:54; the failing runs ended at 23:35:29 and 23:35:48), and the two later cases through the old code (`old-fortress.sh`) and a worktree seeded at the base.

The four refusal programs, compiled by step 7's driver on the base:

    $ echo "Expected failure: on the base, each of the four refusal programs FAIL under both libraries in the driver's verdicts (8 FAIL lines, EXIT=1): ..."
    $ explorations/coordinator/tools/suite-compiled/run.sh tmp/.../list-tests.tsv - tmp/.../drv-base tmp/.../drv-base-out
    LISTED	8	PASS 0	FAIL 8	LEAVES 0	GONE 0
    FAIL	one	tests/VarargsExpansionsMeetEmptyRefused.fss	refused at compile, not as its .test names: ...
    FAIL	one	tests/NullaryBesideLoneParameterRefused.fss	compiled, not refused as its .test names
    EXIT=1

On the base the one library's compile of `VarargsExpansionsMeetEmptyRefused` reports 'Ambiguous call to function f: ... (ZZ32...)->ZZ32; (String...)->ZZ32.', of the nested program 'Likely bug in static analysis, apparently malformed overload set not rejected', and of the functional-method program `edu.rice.cs.plt.tuple.OptionUnwrapException`; `NullaryBesideLoneParameterRefused` compiles and runs.

R-1504's set, on the base:

    $ echo "Expected failure: the typecheck test VarargsExpansionMeetThird is red on the base, FAILURES!!! Tests run: 1, Failures: 1, its typecheck reporting 'Invalid overloading of g in component VarargsExpansionMeetThird'"
    $ ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base ProjectFortress/compiler_tests VarargsExpansionMeetThird.test
        Invalid overloading of g in component VarargsExpansionMeetThird:
         (Any, ZZ32)->ZZ32 @ ProjectFortress/compiler_tests/VarargsExpansionMeetThird.fss:10:1-28
     and (ZZ32, Any)->ZZ32 @ ProjectFortress/compiler_tests/VarargsExpansionMeetThird.fss:9:1-28
    FAILURES!!!
    Tests run: 1,  Failures: 1,  Errors: 0

The two later cases, on the base's code:

    $ echo "Expected failure: on the old code, compiler_tests/XXXVarargsExpansionMeet.test is red, FAILURES!!! Tests run: 1, Failures: 1: the compile refuses f alone, 'Invalid overloading of f', and accepts g, so the key's g half is unmet"
    $ old-fortress.sh /home/user/fortress-base42c tmp/.../old-caches junit .../compiler_tests/XXXVarargsExpansionMeet.test
     Saw failure, but did not satisfy compile_err_matches; expected
    FAILURES!!!
    Tests run: 1,  Failures: 1,  Errors: 0

    $ echo "Expected failure: on the base's code, tests/NullaryBesideLoneParameterRefused.fss with its object R FAIL under both libraries, 'compiled, not refused as its .test names' (LISTED 2, PASS 0, FAIL 2, EXIT=1): ..."
    $ explorations/coordinator/tools/suite-compiled/run.sh tmp/.../list-nullary.tsv - tmp/.../drv-nb-base tmp/.../drv-nb-base-out   # from the worktree seeded at the base
    LISTED	2	PASS 0	FAIL 2	LEAVES 0	GONE 0
    FAIL	one	tests/NullaryBesideLoneParameterRefused.fss	compiled, not refused as its .test names
    EXIT=1

Walk's half, which the rung does not change: each refusal program refused at load as its key names, on the base's code (`harness-one.sh`, 'OK (4 tests)' at 23:31) and, with `object R`, on the rung's ('OK (1 test)', 'OK Saw expected refusal at load').

Passing, after the last change of code (`8773d1c5c7`; the commit `9443766558` after it changes tests only):

    $ echo "Expected after the change: the four refusal programs PASS under both libraries; each other program passes only where the change can make it pass"
    $ explorations/coordinator/tools/suite-compiled/run.sh tmp/.../list-final.tsv - tmp/.../suite tmp/.../suite-out
    LISTED	28	PASS 8	FAIL 20	LEAVES 0	GONE 0
    tests/VarargsExpansionsMeetEmptyRefused.fss	one	listed	PASS	refused at compile as its .test names
    tests/NullaryBesideLoneParameterRefused.fss	one	listed	PASS	refused at compile as its .test names

  The eight PASS lines of `suite-out/verdicts.tsv` are the four refusal programs, each under the one library and the prelude, `NullaryBesideLoneParameterRefused` with its `object R`; the twenty FAIL lines are step 10's other programs (section 7). The same four passed, 'PASS 8', on `8773d1c5c7`'s build before `object R` was added.

    $ echo "Expected after the fix: both tests green, OK (2 tests): XXXVarargsExpansionMeet's compile refuses f and g, VarargsExpansionMeetThird typechecks"
    $ ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh final ProjectFortress/compiler_tests XXXVarargsExpansionMeet.test VarargsExpansionMeetThird.test
        Invalid overloading of g in component XXXVarargsExpansionMeet:
     Saw expected failure
    . typecheck ProjectFortress/compiler_tests/VarargsExpansionMeetThird  OK (time = 524ms)
    OK (2 tests)

## 3. Where the fix belongs, and the precedent

The overloading check is the compiled checker's `OverloadingChecker`, the stage that `StaticChecker` runs after the type check (`ProjectFortress/src/com/sun/fortress/compiler/StaticChecker.java:289`): the feature table's row for multiple dispatch names it for the specification's overloading rules (`explorations/coordinator/map/spec-to-implementation.md:214`; its varargs row, `:212`, names `Functionals.scala`, the applicability at a call, which this rung does not touch), and the module map gives it the specification's overloading rules (`modules-and-phases.md:92`, `:97`). The arity at which the check reads a varargs declaration is decided by `varargsArity` and `expandedAt` (`OverloadingChecker.scala:869-889`), and both readers of an expansion, `readAt` and `declarationsAt`, call `expandedAt`; no other place of the checker expands a declaration for the overloading check (a grep of `scala_src/` for `varargs` and `isVarargsParam`: the other hits are applicability at a call, `CoercionOracle.scala:296`, `:457-468`, `STypesUtil.scala:192-196`, `:280-312`, `:1400-1420`, and the export check). The precedent, R-1485's fix, repaired one site, the loop of `checkOverloading(containingKindAndName, ...)` over a varargs declaration and a plain one, and offered expansions as thirds in that loop only; this rung makes the same loop read every pair with a varargs declaration and moves the offer into the Meet Rule itself, so the main loop's pairs get it too (R-1504's pair of two plain declarations). The ways the language and the code offer, and the choice, are in section 8.

## 4. What the specification settles

- A varargs declaration is read as "(possibly infinitely) many declarations, one for each set of arguments it may be called with" (`Specification/basic/overloading.tex:249-255`), and a valid overloading of such declarations is judged on the expansion (the Working Draft's sentence quoted at `Specification/appendices/changes.tex:3331-3336`). So two varargs declarations meet at every number of arguments that both take, none included, and an expansion is a declaration of the set that can cover a meet.
- A dotted call `C0.f(C)` takes its argument as one type `C` (`Specification/basic/overloading.tex:222-231`), `()` for a call of no arguments; so `m(x: ())` and `m()` are applicable to the same calls, and a declaration with static parameters is read over every instance (`Specification/advanced/overloading.tex:536-538`), `m(x: T)` in `Q[\T\]` at `T = ()` among them.
- The No Duplicates, Meet and Return Type Rules as `Specification/advanced/overloading.tex:546-558` states them decide each case; no case of this rung needs a rule that the text lacks.

## 5. Old against new

The first launch's probes, and two of this launch, run on the old code (`old-fortress.sh ... typecheck`, the base build) and on the rung's (`bin/fortress typecheck`, `8773d1c5c7`), under the compiler's prelude; walk on the rung's tree, whose walk is the base's:

| program | old checker | new checker | walk |
|---|---|---|---|
| `VarargsThreePlainMeets`: `f(a: ZZ32, xs: Any...)`, `f(a: Any, xs: ZZ32...)`, `f(a: ZZ32, b: ZZ32)` | accepts | 'Invalid overloading of f', at three arguments | refuses at load |
| `DottedUnitBesideNullary`: `object R` with `m(x: ())` beside `m()` | accepts | 'There are multiple declarations of m with the same parameter type: ()' | refuses at load, 'the same types' |
| `DottedVarargsBesideNullary`: `m(xs: ZZ32...)` beside `m()` | refuses, the same words | refuses, the same words | (not run) |
| `ObjectBoundBesideNullary`: `V[\T extends Object\]`, `m(x: T)` beside `m()` | accepts | accepts: the bound excludes `()` | (not run) |
| `OwnTypeParamBesideNullary`: `m[\T\](x: T)` beside `m()` | accepts | accepts: `m()` is the more specific | (not run) |
| `VarargsValidTwin`: V15's `f(x: ZZ32, xs: ZZ32...)` beside `f(y: String, ys: String...)` | accepts | accepts | (not run) |
| `FunctionalMethodPlainDuplicate`: a trait's `m(self, x: ZZ32)` twice | 2 errors | 2 errors, the same | (not run) |

The first two are the later cases of section 1; the rest show the reading unchanged where the rules accept or already refused.

## 6. The stages and the checker's time

The count and the distance ran once on `8773d1c5c7`, after its build (the class file `OverloadingChecker.class` at 23:44:37, its source at 23:44:17); the commit `9443766558` after them changes tests only.

- **The count** (`checker-count/run.sh tmp/.../checker-count-postedit.txt tmp/.../cc-post`): `#total 0`, `#locations 0`, `#crash none`; `diff explorations/compile-ladder/climb-batch-42b/gate/checker-count.txt` against it prints nothing.
- **The distance** (`distance/run.sh tmp/.../distance-postedit.txt tmp/.../dist-post`): every kind 0, `#crash none`, `#seconds 299`; `explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-42b/gate/distance.txt tmp/.../distance-postedit.txt` prints `DISTANCE SAME   0`; the stage's per-site errors file holds its header alone, so no site of `explorations/compile-ladder/gate/distance-sites.tsv` moved, and the one library gains no refusal.

The checker's time (P-148; the skill's `compiler.md`, "The checker's time"). The machine: 4 CPUs, `Intel(R) Xeon(R) Processor @ 2.10GHz`, cpu family 6, model 207, cpu MHz 2100.000, booted 2026-12-19 23:45:30, OpenJDK 25.0.5.1, `FORTRESS_THREADS=1`; other agents ran beside it. Each run is `time explorations/coordinator/tools/checker-count/run.sh OUT SCRATCH`:

| run | tree | load at start | real | user |
|---|---|---|---|---|
| base | a worktree seeded at the base `47ec9dd496` under the rung's `tmp/`, its `OverloadingChecker.class` byte-equal to the base build's | 2.81 | 104.7 s | 154.7 s |
| change | the rung at `8773d1c5c7` | 2.28 | 101.8 s | 156.3 s |

The first launch had timed the base on the earlier boot (its tree at `742c48e0aa`, the base's code; 83.1 s real, 123.6 s user, booted about 06:21 on 2026-12-19, a 2.30 GHz Xeon); that boot's CPU differs, so it is set beside neither run above. The base's and the change's tables are equal (`diff` prints nothing), and their `run.txt` files are equal once each run's tree path is replaced by `TREE` (`cmp` prints nothing, 34 lines each).

The second pass: a JFR profile (`-XX:StartFlightRecording=settings=profile`) of the count's checker on the change, with the count's own classes and a fresh caches folder. Of 6,654 execution samples, 1,290 hold an `OverloadingChecker` frame, and 3 one of the rung's new code (`declarationsAt`, `readAt`, `arityOf`, `expandedAt`, `varargsArity`); the hottest methods are `Walker.walkCases7$` (9.38 %), `ASTGenHelper$.scalaify` (5.95 %), `Walker.walkCases5` (4.39 %), `walkCases0` (3.68 %) and `walkCases4` (3.67 %), and the top `OverloadingChecker` frames `returnTypeCheck` (646 samples), a closure of `checkOverloading` (174) and `validOverloadingInner` (144), none of them the rung's. The profile shows no gain in the new code, so the pass changed nothing: `change`'s results stand for `pass`'s, and no memo was added (the memo's key that step 2 widened is the existing one's, read with the count's memo off).

## 7. The whole suites, and step 7's programs

- `ant testQuick` on `8773d1c5c7`: 'BUILD SUCCESSFUL', 'Total time: 11 minutes 50 seconds'; `CompilerJUTest` 'Tests run: 1688, Failures: 0, Errors: 0', `LibraryJUTest` 69, `OtherCompilerJUTest` 105, none failing.
- `ant testOneLibrary` on `8773d1c5c7`: 'BUILD SUCCESSFUL', 'Total time: 17 minutes 26 seconds'; `OneLibraryJUTest` 'Tests run: 892, Failures: 0, Errors: 0'. With `testQuick` above, the run 2 gate's counts of each track (1,688, 69, 105, 892), none failing; no library declaration and no team test is refused by the wider reading, so fork X29 had nothing to do.
- Step 10: the programs of `ProjectFortress/tests/` off step 7's list that declare a varargs parameter (a grep for `...)`; `programs.tsv` of 2026-11-24 puts each at its typecheck, link or run), with the four refusal programs, each under both libraries, 28 lines, through `explorations/coordinator/tools/suite-compiled/run.sh` on `9443766558`: 'LISTED 28, PASS 8, FAIL 20'. The four refusal programs pass under both libraries; the ten others fail as before, none by an overloading refusal (of the 28 compiles' outputs, only the four refusal programs' hold 'Invalid overloading' or 'multiple declarations'): `DottedVarargsMethodChoiceWalk` by 'Ambiguous method invocation U.m' (R-1553), `InferVarargs` by 'Any has no getter called asString', `StringTests` by 'Missing parameter type for division', `IntMapTest` by 'Invalid comprises clause', and so on. Their lines join the list at the gate (decision 8).

## 8. Decisions

1. **R-1504's set in `compiler_tests/VarargsExpansionMeetThird`, form C, a typecheck test**, beside V11's set in the file of its family ("a varargs third that covers the meet", `dispatch-edge-suite-2026-12-17.md:101`), and not in `tests/VarargsExpansionDispatch.fss` as a program that asserts each call's declaration (W7), as the section asks. Walk refuses the set at load (R-1514; on the rung's tree, whose walk is the base's: 'Overloading of (first) f(a:Any,b:FortressLibrary.ZZ32) ... fails because (first) b is more specific than (second) b but'), so the W7 case would turn `VarargsExpansionDispatch.fss` red under walk's suite until R-1514's rung. Fork X18 places a case that a defect still breaks with the rung that fixes it, and one case in one file. Ways not taken: the W7 case in the walk home (red); an `XXX` walk program beside the home (a second file for the case, which X18 forbids); a run test in `one_library_tests/` that asserts the call's declaration (a second file for the case; the prelude cannot compile a varargs parameter). When R-1514's rung lands, the case moves into `VarargsExpansionDispatch.fss` as W7 and leaves `VarargsExpansionMeetThird`, a settled fix for the batch after (the rung's result, forCurator).
2. **Two varargs declarations read at each number from the larger's plain ones to one past the set's most elements.** Ways not taken: the fewest arguments that both take alone, as walk's load check compares two varargs declarations (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java`, the skill's `interpreter.md`, "What walk checks"), which misses a meet at a larger number (`g` of `XXXVarargsExpansionMeet`, refused only at three arguments); the most arguments of the program's calls, the specification's practical bound (`basic/overloading.tex:262-264`), which a set checked once for every component that calls it cannot know. Past one more than the set's most elements, no declaration without varargs takes a number, so every expansion there adds one more element of each varargs type, and the pair's relations at that number hold at every greater one.
3. **The expansions offered as thirds in the Meet Rule itself, and in its cover case**: `declarationsAt` in `meetRule` and `coverageRule`, read at the pair's number, for the main loop's pairs as for the expansion loop's. Ways not taken: thirds offered only in the expansion loop, as R-1485's fix did, which leaves R-1504's pair of two plain declarations unchecked against the expansion; `meetRule` alone, which leaves the cover case reading the thirds as written. `coverageRule` is not among the section's members; it is the same rule's closed-trait case.
4. **The memo's key holds each signature's varargs arity** (`OverloadingChecker.scala:989`), since `declarationsAt` reads it and the memo caches a valid answer by the signatures' arrows, which read a varargs declaration and a plain one alike. Way not taken: no memo for a set with varargs.
5. **A parameter of type `()` read as the receiver alone** in `tupleParamSpread`, the form a method of no parameters has (`paramsToType(self, [])`, `:1286-1299`). Way not taken: a method of no parameters read as `(receiver, ())`, which changes every such method's signature and its messages.
6. **A method of no parameters grouped as `(receiver, ())` in `atOneParameter`** beside a lone type-parameter method, R-1497's grouping at length zero. Way not taken: `tupleParamSpread` alone, which reads only a parameter written `()`, not one whose type parameter can be `()`.
7. **The two later cases written into their families' files** (home 1), each seen red on the base's code and green after. Way not taken: leaving them to rows, which a test of this rung's own fix makes unnecessary.
8. **The refusal programs' lines on step 7's list left to the gate**: section 6 of the batch record ("The gate, and what it should show") has them tried as candidates by `run.sh`, which tries a program whose `.test` alone changed (`explorations/coordinator/tools/suite-compiled/run.sh:49-60`), and the section's "For the landing" says their lines come so. Way not taken: the brief's step 10 lines added to `explorations/compile-ladder/gate/suite-compiled.tsv` in the rung's commit, a file that D3 and G2 would then share with it, which no section's "Overlaps by file" names.
9. **The base's timing taken again on this boot**, in a worktree seeded at the base under the rung's `tmp/`, since the machine's restart changed its CPU, and the brief forbids a run in the base build itself. Way not taken: the first launch's base timing set beside this boot's change.
10. **`withDeclaredReceiver` left as it is** (`OverloadingChecker.scala:262-270`): it reads a method's count of declared parameters (`:267`), so `m(x: ())`, now the receiver alone, keeps its plain receiver where `m()` takes `receiverOf(d)`; the two differ only where a receiver's plain type and its declaring type differ, and no run shows it. It is outside the section's members; reported for the batch after (section 10).

## 9. Defects, and their homes

- R-1501, R-1554: two varargs declarations whose expansions meet at no argument, accepted. Home 1: `tests/VarargsExpansionsMeetEmptyRefused`, `VarargsExpansionsMeetEmptyNestedRefused` and `VarargsExpansionsMeetFunctionalMethodRefused` (dotted and functional), compiled by step 7.
- R-1504: a set whose meet only an expansion declares, refused. Home 1: `compiler_tests/VarargsExpansionMeetThird`.
- R-1543, R-1439: a dotted method whose lone parameter can be `()` beside one of no parameters, accepted. Home 1: `tests/NullaryBesideLoneParameterRefused`.
- Two varargs declarations whose expansions meet at three arguments where nothing covers them, accepted by the old checker (`VarargsThreePlainMeets`, section 5): R-1501's cause at another number. Home 1: `compiler_tests/XXXVarargsExpansionMeet`, its `g`.
- `m(x: ())` beside `m()` in one object, accepted by the old checker: R-1439's claim in its plain form. Home 1: `tests/NullaryBesideLoneParameterRefused`, its `object R`.
- `withDeclaredReceiver` reads `m(x: ())` with its plain receiver (`OverloadingChecker.scala:267`): read in the code; no run shows it. No row. (The skeptic's correction: a run shows it, a comprising trait's `m(x: ()): Any` beside a lower trait's `m(): String` refused; repaired by the skeptic's `624cc15315`, with `compiler_tests/NullaryBelowUnitParameterCompiled`; SKEPTIC.md.)
- Walk loads `Both`'s pair (`n(x: I)` of `Wide[\()\]` beside `Nullary`'s `n()`) and runs `Wide`'s: R-735, which stands.
- Walk refuses R-1504's valid set: R-1514, which stands; its notes' sentence that the checker refuses the set too is now false (`record.md`).

## 10. Points to report

None of these holds the push: each is reversible, and none acts against a decision on record.

- **Each test, failing on the base compiled with its expected failure echoed, and passing after:** section 2, each run with its `Expected failure:` line and its command.
- **Each reading as made, by file and member, and the refusal's words:** section 1. `OverloadingChecker.scala`: `checkOverloading(containingKindAndName, ...)` `:784-812`, `readAt` `:824-831`, `declarationsAt` `:836-841`, `arityOf` `:816-819`, `meetRule` `:1061`, `coverageRule` `:1100`, the memo's key `:989`, `tupleParamSpread` `:247-251`, `atOneParameter` `:926-930`. The words: 'There are multiple declarations of f with the same parameter type: ()', 'Invalid overloading of m in object Q', 'Invalid overloading of n in object Both', 'Invalid overloading of g in component XXXVarargsExpansionMeet', 'There are multiple declarations of m with the same parameter type: ()' for `m(x: ())` beside `m()`.
- **The count's and the distance's tables after the change, against the last landed gate's:** both equal to `explorations/compile-ladder/climb-batch-42b/gate/`'s, 0 and 0, `#crash none`; no new refusal in the one library (section 6).
- **The checker's timing:** base 104.7 s, change 101.8 s on one boot; tables and `run.txt` equal; the second pass's profile shows the new code at 3 of 6,654 samples and changes nothing (section 6).
- **The drift check's places.** The arity at which the overloading check reads a varargs declaration: decided by `varargsArity` and `expandedAt` (`OverloadingChecker.scala:869-889`); `readAt` and `declarationsAt` read through `expandedAt` and decide no arity of their own. Elsewhere, each deciding another thing: `STypesUtil.paramToType` (`scala_src/useful/STypesUtil.scala:2400-2412`) gives a signature its varargs type once, which the check reads as the signature, not edited (Z3's and G2's file); `CodeGen.partitionByArgCount`, the dispatch method's arms, the code generator's own expansion, not edited; walk's load check, walk's own path. A reading of `()` in the check: `tupleParamSpread` and `atOneParameter`, both now at length zero; `dropReceiver` (`:1206-1211`) reads a domain that is the receiver alone as `()`, as before, consistent; `withDeclaredReceiver` (`:262-270`) decides "no parameters" by the declaration's count of parameters (`:267`), so `m(x: ())` keeps its plain receiver where `m()` takes its declaring type: outside the section's members, no run shows a difference, reported for the batch after (decision 10). (The skeptic's correction: a run shows the difference, and the skeptic's `624cc15315` reads `m(x: ())` on the domain's shape there; SKEPTIC.md, "The drift check".)
- **Each declaration of either library or team test that the wider reading refuses, and what fork X29 did with it:** none: the count and the distance are 0, and `ant testQuick` and `ant testOneLibrary` pass whole.
- **Each open row that cites a file I edited, beyond the section's** (`ledger.py find --open --all --cites .../OverloadingChecker.scala`): R-545 (a question of the specification, contested), R-813 and R-814 (imports), R-817 (the demo `trips.fss`, the driver), R-835 (the export check), R-918 (the library's operators, after the switch-over), R-1096 (a crash on three components), R-1304 (walk's setter check), R-1438 (a comprising trait's receiver, `plainReceiver`), R-1544 (the Return Type Rule at a tuple instance, waiting for R-1048's repair, as its notes say): each about another rule or member than the readings at a length, so each stays (fork X3).
- **Each sentence of the specification that the change makes false:** none (section 11).
- **The reserved points:** no declaration of either library or team test is refused (above); no program of the tracks changes its verdict: the four tracks pass whole at the run 2 gate's counts.

## 11. Sentences of the specification made false

None. `grep -rn '~1501\|~1554\|~1504\|~1543\|~1439' Specification --include=*.tex` prints nothing. No Appendix I Effect or note describes the checker's reading of a varargs pair or of `()`: the varargs entry's Effect (`Specification/appendices/changes.tex:4158-4185`) speaks of applicability at a call, the parameter's type and the code generator, and stays true; the notes of `Specification/advanced/overloading.tex:630-674` and `Specification/basic/overloading.tex` name no such reading.

## 12. Commands worked out

- **A refusal program of `tests/` seen failing on the base's code through step 7's driver,** after the rung's build holds the fix: seed a detached worktree at the base under the rung's `tmp/` (`seed-worktree.sh /home/user/fortress-base42c <tmp>/basetree - <base>`), copy the program and its `.test` into its `ProjectFortress/tests/`, copy its `default_repository/caches` to `<work>/prelude/root/ladder-caches` and `pristine`, and run that worktree's `explorations/coordinator/tools/suite-compiled/run.sh <list> - <work> <out>`; the driver runs the tree it sits in. The same worktree served the base's timing of the count stage. Remove it after (`git worktree remove --force`).
- **A JFR profile of the count stage's checker:** the count's own `java` line (`explorations/coordinator/tools/checker-count/run.sh:96-98`) with `-XX:StartFlightRecording=filename=<f>.jfr,settings=profile`, the classes of a finished count run (`<scratch>/classes`) first on the class path and a fresh caches folder; then `jfr view hot-methods <f>.jfr`, and `jfr print --events jdk.ExecutionSample --stack-depth 200` counted by frame with `awk`.
