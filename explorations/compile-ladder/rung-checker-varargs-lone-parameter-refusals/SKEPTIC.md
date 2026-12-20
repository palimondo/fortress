# Climb batch 42c, rung D2: the skeptic's check

The rung's worker left `0fe5f34cbf`; this check ends at the commit that adds this file. The worker's head holds both `REPORT.md` and `record.md`.

Two launches of the skeptic worked the rung. The first (its transcript `agent-a9ab401ba911c6a98`, 05:55 to 06:42 UTC on 2026-12-20) read the change, ran the count stage on the base and on the worker's head, ran the programs of section 4 but the last five, made the three fix commits (`624cc15315`, `daa993bff9`, `ba4d9f44e5`) and the correction (`25f80dec6b`), and ran `ant testQuick`; a restart of the machine at 06:43 stopped it during its `ant testOneLibrary`, before it committed this file, whose draft it left under the rung's `tmp/`. The second launch took over at `25f80dec6b`: the disk was whole (`git status` clean, the branch equal to `origin`, the build's `OverloadingChecker.class` of 06:18:52 newer than the source's last edit of 06:18:10, the code of `daa993bff9`), so nothing was built again. It verified the first launch's fixes in its transcript, each test's failing and passing lines by call (section 3), ran `ant testOneLibrary` again on the final code state, since the first run's log was cut, ran five programs of its own (section 4, the last rows), ran step 7's driver over the listed programs that the rung's readings reach on the base and on the head (section 11, the reserved points), and committed this file. No `SKEPTIC.md` had been committed before.

**Verdict: approved.** The rung's readings are right and its record is honest but for one claim, "no run shows a difference", which a run refutes. Two defects of the change, each a valid program that the base accepts and the rung refused, are fixed here with their tests (`624cc15315`, `daa993bff9`, `ba4d9f44e5`); both fixes are settled, none is contested. `REPORT.md` and `record.md` are corrected where the fixes made them false, and a new row, NEW-D2-1, is drafted for the gather.

## 1. The stages and the checker's time

The worker's count and distance ran on `8773d1c5c7`, its last change of code: the source's last edit at 23:44:17, its build's `OverloadingChecker.class` at 23:44:37, the count's run from 23:57:10, the distance's from 00:05, each in the worker's scratch folder. Read from its files: the count `#total 0`, `#locations 0`, `#crash none`, and `diff` against `explorations/compile-ladder/climb-batch-42b/gate/checker-count.txt` prints nothing; the distance `#total 0`, every kind 0, and

    $ explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-42b/gate/distance.txt tmp/.../distance-postedit.txt
    DISTANCE SAME   0

These tables are those of the worker's head. The skeptic's fixes change the checker after them; as the brief asks, no stage ran again, and the gate's tables on the merged tree are the record.

The count stage, run by the skeptic on the base and on the worker's head in one session (4 CPUs, `Intel(R) Xeon(R) Processor @ 2.10GHz`, cpu family 6, model 207, cpu MHz 2100.000, booted 2026-12-19 23:45:30, OpenJDK 25.0.5.1, `FORTRESS_THREADS=1`, other agents beside it), each `time explorations/coordinator/tools/checker-count/run.sh OUT SCRATCH`; the base from a worktree seeded at `47ec9dd496` under the rung's `tmp/`, its `OverloadingChecker.class` `cmp`-equal to the base build's:

| run | tree | load at start | real | user |
|---|---|---|---|---|
| base | seeded at `47ec9dd496` | 3.04 | 115.1 s | 171.4 s |
| change | the worker's head `0fe5f34cbf` (code of `8773d1c5c7`) | 3.79 | 116.3 s | 171.0 s |

The worker's, on the same boot: base 104.7 s, change 101.8 s. Same order of size. The two tables are equal (`diff` prints nothing), the two `run.txt` files are equal once each tree's path is `TREE` (`cmp` prints nothing, 34 lines each), and both equal the worker's `change` table and `change-run-norm.txt` (`diff`, `cmp` print nothing). The worker's second pass changed nothing, so its `change` stands for `pass`, as it reports.

## 2. The tests, and their order

A Fortress program observes every goal of the rung: each refusal and each acceptance is the checker's answer on a program. The worker's transcripts (two launches, `agent-a6e79db5b898fd727` then `agent-a3f78d524c928223a`) show the order:

- Step 1's programs, written 23:29:32 to 23:31:02; the walk half seen green on the base's walk at 23:31:13 (`bywii5`, 'OK (4 tests)'); the driver run on the base's build, its `Expected failure:` echoed in the call that started it (`4zonXH`, 23:31:32), ended 23:35:32: 'LISTED 8 PASS 0 FAIL 8', 'FAIL one tests/NullaryBesideLoneParameterRefused.fss compiled, not refused as its .test names', 'EXIT=1'; `VarargsExpansionMeetThird` on the base's build, echoed (`7k7jou`, 23:35:46): 'Invalid overloading of g in component VarargsExpansionMeetThird', 'Tests run: 1, Failures: 1'. The first edit of code is at 23:37:44 (`WhbrE7`) and its first build at 23:38:30, after both runs ended.
- The two later cases, each seen red on the base's code with its line echoed: `XXXVarargsExpansionMeet`'s `g` through the old code at 00:17:56 (`g4PW3Y`, 'Saw failure, but did not satisfy compile_err_matches', 'Tests run: 1, Failures: 1'); `object R` through a worktree seeded at the base at 00:18:18 (`a5LQkH`, 'LISTED 2 PASS 0 FAIL 2').
- Passing after the last change of code: the driver on `9443766558`, 'LISTED 28 PASS 8 FAIL 20', the eight the four refusal programs under both libraries; `junit.sh final` at 00:18:06 (`wQmb86`), 'OK (2 tests)'.

The order holds as the skill's `tests-writing.md`, "The order", asks; `recordedFailure` and `recordedPass` quote these lines.

The tests' content, read against the specification: each refused set is refused by a rule (`advanced/overloading.tex`, "Declarations with Static Parameters": No Duplicates for the varargs pairs at no argument and `p(x: ())` beside `p()`; the Meet Rule for `Q[\T\]` at `T = ()` and for `Both`, whose two `n` meet at `Both` and no declaration of `Both` covers them; fork X16 settles the reading over every instance of `T`). The driver's compile on `ba4d9f44e5` prints the checker's three refusals of `NullaryBesideLoneParameterRefused` as the worker quotes them. `VarargsExpansionMeetThird`'s `g` set is valid: its meet `(ZZ32, ZZ32)` is the varargs declaration's expansion. Each file holds one comment line, cites the specification by file and section, and is named by its topic.

R-1504's case is in `compiler_tests/VarargsExpansionMeetThird` (form C), not in `tests/VarargsExpansionDispatch.fss` (form W7) as the section's step 1 asks (the worker's decision 1). The skeptic agrees: walk refuses the set on the base's code (`SkVarargsMeetOnlyWalk`, below: 'fails because (first) b is more specific than (second) b but (first) a is less specific than (second) a'), so the W7 case would turn walk's suite red until R-1514's rung; the section's own words "accepts R-1504's set where the expansion declares the meet (R-1514 holds walk's own refusal of it, a later run's)" disagree with themselves there. The compiled dispatch of the set is right under the one library: `g(y,y)=3 g(y,s)=1 g(y)=3 g()=3` (`SkVarargsMeetOnlyWalk`, compiled and run with `FORTRESS_LIBRARY=one` on `624cc15315`). The move of the case into the W7 home with R-1514's repair is in R-1514's rewrite line (`record.md`).

## 3. The diff, the precedent, and where the fix belongs

`git diff 47ec9dd496...0fe5f34cbf` changes `OverloadingChecker.scala` at the section's members (`checkOverloading(containingKindAndName, ...)`'s expansion loop, `tupleParamSpread`, `atOneParameter`, `meetRule`), its `coverageRule` and the memo's key (decisions 3 and 4, each reading the thirds that `meetRule` reads), and three new helpers. The precedent is R-1485's loop (`c39d3ee3f5`), which the rung widens from a varargs declaration beside a plain one to every pair with a varargs declaration. The bound of the numbers read (decision 2) is right: past one more than the set's most elements no declaration without varargs takes a number, and every expansion adds one more element of each varargs type at a position whose pair of types is already read, so the pair's specificity, exclusion and thirds hold as at that number (`SkVarMeetPastUncovered`, refused at six arguments where five plain declarations cover two to five, and `SkVarMeetPastCovered`, accepted with a varargs third from six, below). The memo's key widened by each signature's varargs arity is needed, since `declarationsAt` reads that arity and the arrows alone do not hold it.

Two defects of the change, both found by the skeptic's programs and fixed here:

- **F1. `withDeclaredReceiver` read `m(x: ())` at length one** (`OverloadingChecker.scala:267` at `0fe5f34cbf`: `case _ if d._1.parameters.isEmpty => receiverOf(d)`). Step 3 reads such a method as the receiver alone, but the declared arrow, which the duplicate test and the Return Type Rule read for a lower declaration (`lowerByReceiver`), kept the method's self type as receiver. So a comprising trait's `m(x: ()): Any` beside a lower trait's `m(): String` (`SkComprisingUnitBesideNullary`) was refused, the rule read the wrong way round:

      $ bin/fortress typecheck SkComprisingUnitBesideNullary.fss    # 0fe5f34cbf
      the return type of (Top & {O})->Any @ ...:4:3-23 should be a subtype of the
          return type of Mid->String @ ...:7:3-21
      $ old-fortress.sh ... compile SkComprisingUnitBesideNullary.fss && old-fortress.sh ... run SkComprisingUnitBesideNullary
      Mid

  Walk prints `Mid` too. The base reads the two at different lengths and accepts the valid set; the rung refused it. The worker's decision 10 left the member as it is, outside the section's named members, "no run shows a difference"; this run shows one. Fix `624cc15315`: the member reads the domain's shape, as `atOneParameter`'s new case reads it (`:268`). Test `compiler_tests/NullaryBelowUnitParameterCompiled` (link and run), echoed and red on `0fe5f34cbf`, 'the return type of (Top & {O})->Any ... should be a subtype of the return type of Mid->String', 'Tests run: 2, Failures: 2'; green on the base's code, 'OK (2 tests)'; green after the fix, '. run ProjectFortress/compiler_tests/NullaryBelowUnitParameterCompiled (433ms) PASS', 'OK (2 tests)'. Settled: the section's step 3, "A domain of type () read at length zero ... so that m(x: T) beside m() and m(x: I) at I = () beside m() are read at one domain", and its "For the skeptic", "a reading of () at length one left elsewhere in the check, is a finding"; the lower declaration is the more specific by its receiver (`advanced/overloading.tex`, "Declarations with Static Parameters", "more specific"; the main loop's `lowerByReceiver`).
- **F2. The expansion loop called two equivalent expansions duplicates without asking `lowerByReceiver`**, as the main loop asks (`:727-731`, `:773-775`). Step 2 reads two varargs methods at each number, and at no argument a comprising trait's `m(xs: ZZ32...)` and a lower trait's `m(ys: String...)` are both the receiver alone, equivalent read at their self types (R-1438's reading). So the valid set `SkComprisingVarargsLowerOneArg` was refused:

      $ bin/fortress typecheck SkComprisingVarargsLowerOneArg.fss    # 624cc15315
      There are multiple declarations of m with the same parameter type: ()
      $ old-fortress.sh ... typecheck SkComprisingVarargsLowerOneArg.fss
      rc=0
      $ old-fortress.sh ... SkComprisingVarargsLowerOneArg.fss    # walk
      Top Mid

  R-1485's loop had the same omission for a varargs method beside a lower trait's plain one, which the base refuses too (`SkComprisingVarargsBesideNullary`, 'There are multiple declarations of m with the same parameter type: ()' on both codes before the fix; walk prints `Mid`). Fix `daa993bff9`: `readAt` expands the declared-receiver arrow beside the plain one, and the loop asks `lowerByReceiver` for the duplicate test and reads such a pair's return types at the declared receivers (`:801-814`, `:829-838`). Test `compiler_tests/VarargsMethodLowerTraitAtNoArgument` (typecheck), echoed and red on `624cc15315`, 'There are multiple declarations of m with the same parameter type: ()', 'Tests run: 1, Failures: 1'; green on the base's code before its second set was added; its second set, `n(xs: ZZ32...)` beside a lower `n()` (`ba4d9f44e5`), echoed and red on the base's code, 'There are multiple declarations of n with the same parameter type: ()'; the whole file green after the fix, 'OK (1 test)'. (A first run of the second set failed another way, 'Syntax Error': its object was named `ON`, a word of capitals, which is an operator name; renamed `P`, and the expected failure echoed again.) Settled: the section's step 2, "The check reads each varargs declaration at each number of arguments that the set's calls can meet, beside a varargs declaration as beside a plain one", read with the main loop's rule that the declaration declared lower is the more specific by its receiver.

The order of each fix, read by the second launch in the first's transcript (`agent-a9ab401ba911c6a98`, the times UTC, each call by the last six characters of its id):

- F1: the test written and its expected failure echoed in the command that first ran it, red on `0fe5f34cbf` at 06:08:45 (`cXBgJi`: 'For m, the return type of (Top & {O})->Any ... should be a subtype of the return type of Mid->String', 'FAILURES!!!', 'Tests run: 2,  Failures: 2,  Errors: 0'); green on the base's code at 06:08:57 (`G5sdsE`, 'OK (2 tests)'); the edit at 06:09:08 (`Q6UEv6`), its build after it; green at 06:11:09 (`YzbhW1`, '. run ProjectFortress/compiler_tests/NullaryBelowUnitParameterCompiled (433ms) PASS', 'OK (2 tests)').
- F2: red on `624cc15315` at 06:17:26, echoed (`yGJNuW`: 'There are multiple declarations of m with the same parameter type: ()', 'Tests run: 1,  Failures: 1,  Errors: 0'); green on the base's code at 06:17:33 (`XtJjeu`, 'OK (1 test)'); the edits at 06:18:01 and 06:18:05 (`En2BYE`, `hTSJ4p`), built at 06:18:18 to 06:18:52; green with the rung's compiled tests at 06:19:54 (`KwnSgp`, 'OK (5 tests)'). The second set: 'Syntax Error' at 06:21:10 (`EVSsCZ`), its cause found (`ON`) and the expected failure echoed again in the next command, red on the base's code at 06:21:21 (`CPuQNx`, 'There are multiple declarations of n with the same parameter type: ()', 'Tests run: 1,  Failures: 1,  Errors: 0'); green on `daa993bff9`'s code at 06:21:29 (`cgb1Aw`, 'OK (1 test)').

No trim: the condition that a varargs declaration of `d` elements takes `n` arguments (`n >= d - 1`) stands in the loop's filters and in `declarationsAt`, as R-1485's code had it in its loop and its thirds; moving it into `expandedAt` would save two conditions and is not worth a new code state.

## 4. The skeptic's programs: old code against new

Each program is the skeptic's own, kept in the rung's scratch folder and not committed, run with `timeout -k 5 120`: `typecheck` under the compiler's prelude on the old code (`old-fortress.sh`) and on the rung's, and walk on the old code, whose walk the rung does not change. "new" is the final code (`daa993bff9`, the code of `ba4d9f44e5`) unless a cell names a commit.

| program | the set | old checker | new checker | walk |
|---|---|---|---|---|
| `SkVarPrefixExclude` | `f(a: ZZ32, xs: ZZ32...)`, `f(xs: String...)` | accepts | accepts | `f(y)=1 f(y,y)=1 f()=2 f(s)=2` |
| `SkVarMeetCovered` | `h(a: ZZ32, xs: Any...)`, `h(a: Any, xs: ZZ32...)`, `h(a: ZZ32, b: ZZ32, xs: ZZ32...)`, valid | refuses, 'Invalid overloading of h' | accepts | refuses (R-1514) |
| `SkDottedVarMeetCovered` | the same as `O`'s methods | refuses | accepts | refuses (R-1514) |
| `SkVarMeetPastUncovered` | two varargs and plain `k` of 2 to 5 parameters, nothing at 6 | accepts | refuses at six, 'Invalid overloading of k' | refuses |
| `SkVarMeetPastCovered` | the same with `k(a..f: ZZ32, xs: ZZ32...)` | accepts | accepts | refuses (R-1514) |
| `SkVarargsMeetOnlyWalk` | R-1504's set | refuses | accepts | refuses (R-1514) |
| `SkLoneBoundNumber` | `V[\T extends Number\]`, `m(x: T)` beside `m()` | accepts | accepts | `m() m(x: T)` |
| `SkInheritedUnitBesideNullary` | `A`'s `m(x: ())`, `B`'s `m()`, `C extends { A, B }` | refuses the call, 'Ambiguous method invocation C.m' | refuses, 'Invalid overloading of m in object C' | `1` (R-735) |
| `SkInheritedUnitMeetDeclared` | the same, `C` declaring `m()` | accepts | accepts | `3` |
| `SkComprisingUnitBesideNullary` | F1's set | accepts | refused at `0fe5f34cbf`; accepts | `Mid` |
| `SkComprisingNullaryBoth` | the same with `m()` in both | accepts | accepts | `Mid` |
| `SkComprisingVarargsLowerOneArg` | F2's set | accepts | refused at `624cc15315`; accepts | `Top Mid` |
| `SkComprisingVarargsBesideNullary` | F2's set with a lower `m()` | refuses, duplicates at `()` | accepts | `Mid` |
| `SkComprisingVarargsLower` | F2's set, calling `O.m()` | refuses the call | refuses the call (R-1553) | `Mid` |
| `SkPlainVarargsLower`, `SkSelfTypedVarargsLower` | two varargs methods, the lower `B`'s or `Again`'s, calling `m()` | refuses the call | refuses the call (R-1553) | `B`, `Again` |
| `SkReturnRuleNullary` | `m[\T\](x: T): String` beside `m(): ZZ32` | accepts | accepts (R-1544) | `7` |
| `SkDottedParamAnyNullary`, `SkDottedParamAnyTwo` | `m(x: Any): String` beside `m(): ZZ32`, or beside `m(a: ZZ32, b: ZZ32): ZZ32` | accepts | accepts (NEW-D2-1) | `7` |
| `SkGenericVarargsBesidePlain` | `g[\T\](xs: T...)` beside `g(ys: String...)`, one domain `()` at no argument | accepts | refuses, 'There are multiple declarations of g with the same parameter type: ()' | refuses at load, 'Overloading of g(ys:FortressLibrary.String...):FortressLibrary.ZZ32' and `g[\T\](xs:T...)` |
| `SkVarargsBesideTupleParam` | `f(xs: ZZ32...)` beside `f(p: (String, String))` | accepts | accepts | `f(y,y)=1 f(s,s)=2 f()=1` |
| `SkComprisingUnitBesideVarargs` | a comprising trait's `m(x: ()): Any` beside a lower trait's `m(ys: String...): String`, F1 and F2 at once | accepts | accepts | `Mid Mid` |
| `SkComprisingVarargsBesideUnitLower` | a comprising trait's `m(xs: ZZ32...): Any` beside a lower trait's `m(x: ()): String` | no overloading error | no overloading error | `Mid Top` |
| `SkUnitBesideVarargsSameObject` | `m(x: ())` beside `m(ys: String...)` in one object, one domain `()` | accepts | refuses, 'There are multiple declarations of m with the same parameter type: ()' | refuses at load, 'Overloading of m(ys:FortressLibrary.String...):FortressLibrary.String' and `m(x:())` |

The last five rows are the second launch's, each `typecheck` under the prelude on the old code and on the final code (`25f80dec6b`, the code of `daa993bff9`) and walk on the old code, under `timeout -k 5 120`. Each answer of the final checker is the specification's: a varargs declaration is read as one declaration for each number of arguments (`basic/overloading.tex`, "Applicability for Functionals with Varargs and Keyword Parameters"), so the generic and the plain varargs `g` are both `g()` at no argument, neither more specific, as `m(x: ())` and the expansion of `m(ys: String...)` are; and the lower trait's declaration is the more specific by its receiver where its domain meets a comprising trait's at `()`. In `SkComprisingVarargsBesideUnitLower` both checkers stop at the program's own `println(O.m() " " O.m(3))`, a juxtaposition of a `String` and an `Any`, after the overloading check, which reports nothing on either; the pair is valid as `SkComprisingUnitBesideNullary`'s is.

Compiled and run under the one library on `624cc15315` (`FORTRESS_LIBRARY=one`, a copy of the onelibrary track's caches): `SkVarargsMeetOnlyWalk` prints `g(y,y)=3 g(y,s)=1 g(y)=3 g()=3`, right; `SkVarMeetCovered`, `SkVarMeetPastCovered` and `SkVarPrefixExclude` compile and die, 'NoSuchMethodError: ... h(FZZ32)' and alike (R-1507, whose notes hold two varargs declarations at one argument); `SkDottedVarMeetCovered` stops the code generator, `OptionUnwrapException` (R-1086). The rung makes the first two newly valid, as the specification reads them; their run is the code generator's open row. No program touches mutable state, so none ran at a second thread count.

## 5. Defects, and their homes

- F1 and F2: home 1, the skeptic's tests above.
- The Return Type Rule at the instance `()`: `SkReturnRuleNullary` typechecks at `daa993bff9`, though at `T = ()` the more specific `m()` returns a `ZZ32`; walk prints `7`. R-1544's claim, a dotted pair the Return Type Rule refuses at a tuple instance, holds it; its notes are full.
- Two varargs methods at no argument, the lower more specific by its receiver, refused at the call: `SkPlainVarargsLower`, 'Ambiguous method invocation C.m: ... (ZZ32...)->String; (String...)->String', on both codes; walk prints `B`. R-1553's cause; its notes are full.
- A lone parameter of type `Any` beside `m()` or `m(a, b)`: both paths load a set that the Return Type Rule refuses. New row NEW-D2-1 in `record.md`, home 3 by fork X18; its Return Type Rule half waits with R-1544.
- The compiled runs above: R-1507 and R-1086. Walk's refusals: R-1514.

## 6. The drift check

Each decision site that the diff adds or widens, and what the search of `ProjectFortress/src` found:

- **The numbers at which a pair with a varargs declaration is read** (the expansion loop, `OverloadingChecker.scala:785-815` at `ba4d9f44e5`, with `arityOf` `:820` and the bound `past`). Elsewhere: walk's load check compares two varargs declarations at the fewest arguments that both take (`interpreter/evaluator/values/OverloadedFunction.java`; the skill's `interpreter.md`, "What walk checks"), walk's own path, whose refusals of valid sets are R-1514's; `CodeGen.partitionByArgCount` expands for the dispatch method's arms, which the section leaves alone. No other place of the checker.
- **The expansion of a varargs declaration** (`expandedAt` `:886`, through `readAt` `:829` and `declarationsAt` `:843`): no second expansion; `paramToType` gives the signature's one varargs element, unedited (Z3's and G2's file).
- **The reading of `()` as no parameter** (`tupleParamSpread` `:247`, `atOneParameter`'s new case). The search for the other places that decide "no parameters" in the check found `withDeclaredReceiver`, by the count of parameters (`:267` at `0fe5f34cbf`), F1, fixed by the skeptic's `624cc15315`; `dropReceiver` (`:1213`) reads a domain that is not a tuple as `()`, consistent; `varargsArity` (`:876`) counts parameters for another thing, the place of the varargs parameter. No other `parameters.isEmpty` test in `scala_src/`.
- **The receiver's precedence at an expansion** (the skeptic's `daa993bff9`): the main loop's `lowerByReceiver` reused, no copy.

None of the five kinds of the coordinator's list is touched: no representation, mangled name, dispatch arm, loader rewrite or `builtinPrimitive` binding.

## 7. The report and the record

The five provenance lines hold, each cited line opened: the suite's V-cases at `dispatch-edge-suite-2026-12-17.md:87-105`, the rows at the ledger's lines, the specification's sections at `basic/overloading.tex:222-223`, `:246-247` and `advanced/overloading.tex:531-532`, the base's members as named. The specification has no sentence that the change makes false: no Appendix I Effect or note speaks of the overloading check's reading of a varargs pair or of `()`, and `changes.tex:4158-4185` speaks of applicability at a call. The line citations of `REPORT.md` and `record.md` are at `8773d1c5c7`; at `ba4d9f44e5` the members stand at the lines of section 6.

Corrected by the skeptic, in its own commit: `REPORT.md`'s two sentences that no run shows `withDeclaredReceiver`'s difference; `record.md`'s finding 6 (now F1's fix), a finding 7 (F2's), the FACTS hand-over's limits and tests, the reading of F-483's last sentence (its clause on the Meet Rule's thirds stays true of the grouping, whose thirds are not grouped), the ledger paragraph (NEW-D2-1, and R-1544, R-1553, R-1507, R-1086 for the measured cases they hold) and the hand-over line. The worker's decisions are left as it wrote them; the skeptic differs from decision 10 only, as F1 says.

## 8. The suites after the last fix

The skeptic's fixes change the checker's Scala, so the suites that a checker edit reaches ran once, after the last fix (`daa993bff9`; `ba4d9f44e5` and `25f80dec6b` change no code), on its build (`OverloadingChecker.class` of 06:18:52, after the source's last edit at 06:18:10), with `FORTRESS_THREADS=1` exported and each suite's own JVMs at four threads:

    $ ant testQuick > tmp/.../skeptic/testquick.txt    # started 06:27:00 on ba4d9f44e5, the first launch
    BUILD SUCCESSFUL
    Total time: 10 minutes 21 seconds
    $ grep -h 'Tests run' ProjectFortress/TEST-RESULTS/fast-{compiler,library,othercompiler}/*.txt
    Tests run: 1691, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 617.467 sec
    Tests run: 69, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 135.354 sec
    Tests run: 105, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 129.227 sec

    $ ant testOneLibrary > tmp/.../skeptic/testonelib.txt    # started 06:45:54 on 25f80dec6b, the second launch
    BUILD SUCCESSFUL
    Total time: 26 minutes 40 seconds
    $ grep -h 'Tests run' ProjectFortress/TEST-RESULTS/fast-onelibrary/*.txt
    Tests run: 892, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 1,587.981 sec

The compiler track's 1,691 are the worker's 1,688 and the skeptic's three (`NullaryBelowUnitParameterCompiled`'s link and run, `VarargsMethodLowerTraitAtNoArgument`'s typecheck). The first launch's `ant testOneLibrary`, started at 06:37:53, was cut by the machine's restart at 06:43 (its log kept as `testonelib-cut.txt`, no verdict), so the second launch ran it again from the start; its time is long since other agents' runs shared the machine (load 8.5 on 4 CPUs at 07:04). No `ant testSystem`: the rung and the fixes edit no code of walk or of a shared phase.

## 9. The curator's three criteria

- **Speed.** For each pair with a varargs declaration the loop reads at most the numbers from the larger plain count to one past the set's most elements, each a pair check whose thirds `declarationsAt` lists in one pass: a set of `k` declarations of at most `m` elements costs `O(k^2 m)` pair checks, where the base read one number per such pair; no library set has many varargs declarations, and the count's time is unchanged (section 1). The skeptic's fixes add two map look-ups per expanded arrow and a `lazy` receiver test, read only where two expansions are equivalent or the signatures unordered.
- **Smallest.** The rung's change is the two readings and the helpers they need; the skeptic's fixes are one line and eleven.
- **Correct.** With the two fixes, yes: every program of section 4 that the specification reads as valid is accepted, every one it refuses is refused, but for the open rows named.

## 10. The failure mode

The change turns the code generator's stops ('Likely bug in static analysis, apparently malformed overload set not rejected', `OptionUnwrapException`) on the refused sets into the checker's refusals, and the checker's refusal of R-1504's valid set into an acceptance. No loud failure becomes a quiet value.

## 11. The reserved points, each run on the base's code and on the rung's

- **A declaration of either library or a team test that the wider reading refuses (fork X29).** The count stage, which compiles the one library's components through the checker, run by the skeptic on the base and on the worker's head (section 1): both tables 0 in every row, equal, `#crash none`. The team's tests: `ant testQuick` and `ant testOneLibrary` pass whole on the final code (section 8), as they passed at the base's gate. Not reached: fork X29 had nothing to do.
- **A program of the tracks whose verdict changes.** The worker's and the first launch's driver runs held the four refusal programs and ten programs off step 7's list; neither ran a listed program. The second launch ran step 7's driver over every program of `explorations/compile-ladder/gate/suite-compiled.tsv` that declares a varargs parameter or a parameter of type `()` (a `grep` of each listed file for `...)` and for `: ()`), ten, each under the one library, on the head and, in the worktree seeded at the base under the rung's `tmp/`, on the base:

      $ explorations/coordinator/tools/suite-compiled/run.sh tmp/.../skeptic/list-listed-varargs.tsv - tmp/.../skeptic/drvL tmp/.../skeptic/drvL-out    # 25f80dec6b
      LISTED	10	PASS 10	FAIL 0	LEAVES 0	GONE 0
      CANDIDATES	0	JOINS 0
      $ explorations/coordinator/tools/suite-compiled/run.sh .../basetree/tmp-list-listed-varargs.tsv - .../basetree/tmp/drvL .../basetree/tmp/drvL-out    # 47ec9dd496
      LISTED	10	PASS 10	FAIL 0	LEAVES 0	GONE 0
      CANDIDATES	0	JOINS 0

  The ten: `AsIfOverloadedMethodWalk`, `DottedVarargsMethodDispatch`, `InferUnfixedBoundWalk`, `NoDuplicatesShapesRefused` ('refused at compile as its .test names'), `NumeralVarargsConvertsWalk`, `VarargsExpansionDispatch`, `overloadTest6`, `restTest`, `restTest2`, `restTest2a`. No verdict changes; with the whole suites passing, none of the tracks' programs changes its verdict but the rung's and the skeptic's own tests, which turn green. Not reached.
