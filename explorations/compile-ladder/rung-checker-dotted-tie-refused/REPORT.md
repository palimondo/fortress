<!-- Climb batch 42c, rung Q2: the compiled checker refuses a dotted call whose applicable declarations tie unless an override decides it (R-1535, by its audit's patch); the checker's words for an unfixed instance; the specification's sentence on a dotted declaration's specificity worded as one tuple. -->

# Rung Q2: a dotted tie refused unless an override decides it

- problem: the compiled checker accepts `x.s(Dog)` and `x.w := Dog` through `X extends { A, B }` for `s(d: Dog)` in `A` and `s(a: Animal)` in `B`, neither more specific (R-1535; the base's test run, section 2): `explorations/fortress-gap-ledger.md:807`
- spec: a dotted declaration is more specific only where its receiver and its parameter types, read as one tuple, lie below the other's, and an ambiguous call is a static error: `Specification/basic/overloading.tex:364-367` (at the base), `Specification/advanced/overloading.tex:418-420`
- precedent: the condition by which `tieType` already takes a tie of declarations whose parameter types exclude each other out of the comprises tie (P-181), one more conjunct with its reason in the comment: `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:1211-1216` at the base (commit `9dac09d54e`)
- deviation: none from the audit's patch (the landed lines are `fix.patch`'s, compared line by line); the checker's words take "and the call must write them" where the specification's mirror case says "and the reference writes them": `Specification/basic/inference.tex:255-256`
- historical: `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala`, `ProjectFortress/src/com/sun/fortress/exceptions/ApplicationError.scala`, `Specification/basic/overloading.tex`, `Specification/appendices/changes.tex`, each of the 2012 tree (`git cat-file -e a874948ac:<path>`): `ProjectFortress/src/com/sun/fortress/exceptions/ApplicationError.scala:2`

One launch worked this rung. Commits on `wip/rung-checker-dotted-tie-refused`, each its own step:

| Step | Commit | What |
|---|---|---|
| 1, 2 | `683838fffe` | `fix.patch` whole: the test's four cases and `tieType`'s condition |
| 3 | `850ad7ce2a` | the checker's words and the respelled key; the last commit of code |
| 4 | `800713330a` | the specification's sentence, its box, its Appendix I entry and the decision record |
| reports | this commit | `REPORT.md`, `record.md` |

## 1. What changed and why

**`tieType` takes no tie among dotted methods.** `Functionals.scala:1222-1224`: `def dotted(c: Ranked) = c._1.fnl.exists(_.isInstanceOf[Method])` and `!top.exists(dotted)` among `tieType`'s conditions, with the reason in its comment (`:1216-1221`). `Method` is the index class of dotted methods, getters and setters (`compiler/index/Method.java:33`); a functional method's is `FunctionalMethod`, a `Function`, so functions and functional methods keep the comprises tie. The cause, from the audit (`explorations/compile-ladder/plan-42/probes/r1535-audit/REPORT.md`, section 1): the comparison already reads the receivers with the parameter types (`CoercionOracle.moreSpecificDeclared`, `OverloadingOracle.lteq`), but `tieType`'s tests read a tie by its parameter types alone and took two incomparable dotted declarations as P-60's comprises tie, keeping the first by place. The overloading check never accepts a dotted method's set by coverage (`OverloadingChecker.scala:1058`, `if (fsp != gsp || (isMethod && fsp.isEmpty)) false`), so no dotted tie is the comprises tie. Such a tie now goes on to `decideByOverride` (`Functionals.scala:1308-1311`), else to 'Ambiguous method invocation', 'Ambiguous setter assignment' or 'Ambiguous getter read' (`:1514-1517`).

**The checker's words for an unfixed instance.** `ApplicationError.scala:206`, `AmbiguousInstanceError`:

    before: ... and no rule chooses one: nothing static fixes its static arguments, and the call writes them.
    after:  ... and no rule chooses one: nothing static fixes its static arguments, and the call must write them.

and the key of `compiler_tests/XXXOverloadedFnValueGenericArrow.test:5`, whose two spellings of the words read `and the call writes them[.]` and now `and the call must write them[.]`; its six refusals and its count, 'has 6 errors.', are unchanged. No other `.test` file pins the words (`grep -rln 'the call writes them' ProjectFortress/*tests/`).

**The specification's sentence** (section 6).

## 2. The test first, its failure, and the passes

The test is `fix.patch`'s `compiler_tests/XXXTwoBoundsMemberAmbiguousChecker.fss` and `.test`, applied first alone (`git apply --include='ProjectFortress/compiler_tests/*'`), run on the base's code before the change was built:

    Expected failure: on the base's code the compile reports 4 errors (none for the setter assignments and the calls of s), so the harness reports the XXX compile test red: 'Saw failure, but did not satisfy compile_err_contains', its key 'has 8 errors.' unmet; Tests run: 1, Failures: 1
    $ explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base42c $W/tmp/old-caches junit $W/ProjectFortress/compiler_tests/XXXTwoBoundsMemberAmbiguousChecker.test
    File XXXTwoBoundsMemberAmbiguousChecker.fss has 4 errors.
     Saw failure, but did not satisfy compile_err_contains; expected
    File XXXTwoBoundsMemberAmbiguousChecker.fss has 8 errors.
    Tests run: 1,  Failures: 1,  Errors: 0

(04:54 UTC; the change was first built at 04:57.) With the change, `ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh fix ProjectFortress/compiler_tests XXXTwoBoundsMemberAmbiguousChecker.test` on `683838fffe`'s code:

    ProjectFortress/compiler_tests/XXXTwoBoundsMemberAmbiguousChecker.fss:26:44-53:
        Ambiguous setter assignment X.w: of the declarations applicable to an argument of type Dog, none is more specific than every other: Dog->(); Animal->().
    ProjectFortress/compiler_tests/XXXTwoBoundsMemberAmbiguousChecker.fss:28:44-49:
        Ambiguous method invocation X.s: of the declarations applicable to an argument of type Dog, none is more specific than every other: Dog->ZZ32; Animal->ZZ32.
    File XXXTwoBoundsMemberAmbiguousChecker.fss has 8 errors.
     Saw expected failure
    OK (1 test)

and, on the final code `850ad7ce2a`, in `ant testQuick`: `compile .../compiler_tests/XXXTwoBoundsMemberAmbiguousChecker  Saw expected failure`. The test asserts a correct refusal (`tests-writing.md`, "How `XXX` works"): green while the checker refuses the eight, red on the base.

The respelled key, a rewording with no test first: as a control that the key reads the words, on the base's code (`old-fortress.sh ... junit $W/ProjectFortress/compiler_tests/XXXOverloadedFnValueGenericArrow.test`), echoed 'Expected failure (a control of the respelled key, not a test first): ... the WImatches key is unmet ...':

    File OverloadedFnValueGenericArrow.fss has 6 errors.
     Saw failure, but did not satisfy compile_err_WImatches; expected
    Tests run: 1,  Failures: 1,  Errors: 0

and on `850ad7ce2a`'s build (`junit.sh words ProjectFortress/compiler_tests XXXOverloadedFnValueGenericArrow.test`): '... nothing static fixes its static arguments, and the call must write them.', 'File OverloadedFnValueGenericArrow.fss has 6 errors.', ' Saw expected failure', 'OK (1 test)'; in `ant testQuick`, `compile .../compiler_tests/OverloadedFnValueGenericArrow  Saw expected failure`.

## 3. Where the fix belongs, and the precedent

- The place: the call's choice among its candidates, `typedApplicationOfChecked` and its local `tieType` in `scala_src/typechecker/impls/Functionals.scala` (the map's B.6 type checking). The audit located the cause there and not in the comparison (`moreSpecificDeclared`, `lteq`), which this rung leaves alone, as the section asks.
- The precedent: `tieType` already takes the tie of declarations whose parameter types exclude each other out of P-60's (P-181), a conjunct of its condition with its reason in the comment (`9dac09d54e`); this rung adds one more conjunct in the same form. `tieType` is the file's one site that decides whether a tie is P-60's; its three callers (`callType`, `:1319`; the resolution's chain, `:1506` and `:1519`) read it, so no other site needed the change. The coercion oracle's tie (`CoercionOracle.scala:386-400`) is a tie of coercions, functions, which keeps P-60's coverage test.
- The ways the language and the tree offered: (a) dotted ties taken out of `tieType`, exact since the overloading check never admits a dotted set by coverage (taken, the audit's patch); (b) a coverage test of the tied declarations with their receivers (`OverloadingOracle.coversOverlap`), which would also serve functional methods but reads a new computation at every tie and would admit a covered dotted tie that the overloading check refuses anyway; (c) the receivers read in `sameTypes` and the exclusion test, which the audit shows would accept `x.m()` too, since `(A)` and `(B)` differ (its section 1); (d) a change of the comparison, which is not the cause.

## 4. What the specification settles

`basic/overloading.tex`, "Overloading Resolution", with the Meet Rule for Dotted Methods (`advanced/overloading.tex:417-430`): a dotted declaration is more specific than another only where its receiver and its parameter types, as one tuple, lie below; the Meet Rule for Dotted Methods admits no covering declarations, which only the Meet Rules for functions and for functional methods admit (`advanced/overloading.tex:310-322`, `:505-510`). So a dotted call with no most specific declaration is ambiguous, a static error (P-181), unless an override decides it: the overriding type does not inherit the overridden declaration (`basic/traits.tex`, "Method Declarations"). P-60's tie is justified by coverage alone, which no dotted set has.

## 5. The suites, the stages and the checker's time

The suites that a change of the checker asks, once, on `850ad7ce2a`, the final code (the specification's commit after it changes no code):

    ant testQuick        BUILD SUCCESSFUL, Total time: 9 minutes 40 seconds
        CompilerJUTest       Tests run: 1688, Failures: 0, Errors: 0, Skipped: 0
        LibraryJUTest        Tests run: 69, Failures: 0, Errors: 0, Skipped: 0
        OtherCompilerJUTest  Tests run: 105, Failures: 0, Errors: 0, Skipped: 0
    ant testOneLibrary   BUILD SUCCESSFUL, Total time: 16 minutes 41 seconds
        OneLibraryJUTest     Tests run: 892, Failures: 0, Errors: 0, Skipped: 0

The audit's guards in them: `typecheck .../compiler_tests/OverrideFunctionalMethodWiden  OK`; `link .../compiler_tests/OverrideModifierCodeGeneration  OK` and its `run ... Passed` (its `run_out_equals=f PASS\ng PASS\n`); `ComprisesBetweenTwoClosed` and `CallerParamTwoBoundsClosedTrait` compile, link and run passed, and the other `Comprises*` tests with no failure in the track; `GenericMethodNoMeetTieBesideTypeError` (R-1286) and `OverrideReturnTypeTieNoValueCall` (R-1292) 'Saw expected failure', their keys unchanged. In the onelibrary track, `typecheck .../one_library_tests/OverrideAbstractMethodWiden  OK`. The guards of `tests/` (`disp0` and `OverrideInTraitWalk`, compiled, and `DottedMethodMeetOwnWiderWalk`'s refusal) are on the gate's step 7 list under the one library (`explorations/compile-ladder/gate/suite-compiled.tsv:79`, `:230`, `:369`) and walk is unchanged, so `testSystem` and step 7 are the gate's. `MethodSizeJUTest` was not run: the change adds one local `def` and one conjunct, and no method of `Walker`.

**The count stage**, on `850ad7ce2a` (`checker-count/run.sh tmp/.../checker-count-postedit.txt tmp/.../cc-post`): `#total 0`, `#locations 0`, `#crash none`, every api 0; `diff` against `explorations/compile-ladder/climb-batch-42b/gate/checker-count.txt`, the newest landed gate's, prints nothing. No declaration of either library is refused: the audit's count of the library's 2,195 dotted call sites found none moved, and the count stage shows none.

**The distance stage**, on `850ad7ce2a`: `explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-42b/gate/distance.txt tmp/.../distance-postedit.txt`:

    DISTANCE SAME   0

`dist-post/errors.tsv` holds its header alone, and the per-site list `explorations/compile-ladder/gate/distance-sites.tsv` holds no site: no site moved.

**The checker's time** (`compiler.md`, "The checker's time"), one session, on 4 CPUs, `model name: Intel(R) Xeon(R) Processor @ 2.10GHz`, `cpu family: 6`, `model: 207`, `cpu MHz: 2100.000`, booted `2026-12-19 23:45:30`, OpenJDK 25.0.5.1, `FORTRESS_THREADS=1`, other agents' work beside it:

| run | commit | load at start | real | user |
|---|---|---|---|---|
| base | `47ec9dd496` (the base build) | 2.82 | 122.0 s | 169.5 s |
| change | `850ad7ce2a` | 4.12 | 107.9 s | 162.8 s |

The base's command, from the base build, `time explorations/coordinator/tools/checker-count/run.sh $W/tmp/count/base.txt $W/tmp/count/base`; the change's, from this tree, the stage's own command above under `time`, so that the change's timed run is the count stage. `diff` of the two tables prints nothing; the two `run.txt` files, each tree's and scratch folder's path replaced by one word, are equal (`diff` exit 0, 34 lines each).

The second pass: a JFR profile of the count stage on `850ad7ce2a` (`JAVA_TOOL_OPTIONS=-XX:StartFlightRecording=filename=...,settings=profile`; its table equal to the change's), 7,070 execution samples. `jfr view hot-methods`: `Walker.walkCases7$` 7.93 %, `ASTGenHelper$.scalaify` 6.03 %, `Walker.walkCases5` 4.51 %, `Walker.walkCases4` 4.47 %, `Walker.walkCases3` 3.28 %. Of the 7,070 samples read at a stack depth of 300 (`jfr print --stack-depth 300`), 981 hold a frame of `Functionals`, and none holds `tieType` or the new `dotted`. The change adds one conjunct that ends the test early for a dotted tie, so the profile shows no gain to take: the pass changed no code, and `change`'s results stand for `pass`'s. No memo, so no audit.

## 6. The specification

The sentence, `Specification/basic/overloading.tex`, "Overloading Resolution", before (`:365-367` at the base, the Working Draft's `Specification-1.0-frozen/basic/overloading.tex:283-285`):

    Similarly, a declaration $\Ps_0.\f(\Ps)$ is more specific than a declaration $\Qs_0.\f(\Qs)$
    if $\Ps_0 \strictsubtype \Qs_0$ and $\Ps \strictsubtype \Qs$.

after (`:365-369`), with the box `revival-dotted-specificity` (`:370-375`):

    Similarly, a declaration $\Ps_0.\f(\Ps)$ is more specific than a declaration $\Qs_0.\f(\Qs)$
    if $(\Ps_0, \Ps) \strictsubtype (\Qs_0, \Qs)$, that is, if
    $\Ps_0 \Ovrsubtype \Qs_0$ and $\Ps \Ovrsubtype \Qs$ and the receiver type or the
    parameter type differs.

Its Appendix I entry, before: none; after: `Specification/appendices/changes.tex:7458-7528`, "The specificity of a dotted method declaration", in the revision form: the change, the rationale (the Meet Rule for Dotted Methods' tuple, the restrictions' guarantee, `revival-self-comprises`'s reading at `:4646-4649`; a dotted call that no declaration or override orders is a static error, since no dotted set is valid by coverage), the way back, the effect with its departures (R-1438, R-1553, R-1271), the original text and route C. The full reasoning is `decision-record.md` beside this report. The preamble's paragraph on the revision (`Specification/fortress/preamble.tex:60-70`) stays true. The specification builds: both `./ant genSource` and `./ant tex` 'BUILD SUCCESSFUL', and the log's count of reference, label and undefined-sequence warnings is 0.

What the box and the entry say that the paths do, each run on `850ad7ce2a`:

- both paths order two dotted methods of one trait by their parameter types, a program written for this check and not kept (its comment line left out here):

      component DottedSameReceiver
      export Executable
      trait T
        m(x: ZZ32): String = "ZZ32"
        m(x: Object): String = "Object"
      end
      object O extends T end
      run(): () = do
        n: ZZ32 = 3
        println(O.m(n))
        println(O.m("s"))
      end
      end

  `bin/fortress DottedSameReceiver.fss` prints 'ZZ32', 'Object', rc 0; `bin/fortress compile DottedSameReceiver.fss` rc 0 and `bin/fortress run DottedSameReceiver` prints 'ZZ32', 'Object', rc 0;
- the compiled checker refuses the dotted tie: the test, section 2;
- the interpreter loads a program that holds such a call: `bin/fortress XXXTwoBoundsMemberAmbiguousChecker.fss` (a copy of the test program) prints 'PASS', rc 0.

## 7. Programs run old against new

| Program | Base's code | This rung's code |
|---|---|---|
| `compiler_tests/XXXTwoBoundsMemberAmbiguousChecker.test` | 'has 4 errors.', red | 'has 8 errors.', 'Saw expected failure' |
| `compiler_tests/XXXOverloadedFnValueGenericArrow.test`, respelled | the old words, red | the new words, 'Saw expected failure' |
| the count stage | `#total 0`, table T | `#total 0`, the same table and `run.txt` |

Run on this rung's code only: `FmTwoBounds.fss` (draft row A's reproducer; its base run is the audit's), `DottedSameReceiver.fss` and the test program under walk (section 6).

## 8. Sentences of the specification made false

- `Specification/basic/overloading.tex:365-367` at the base, the sentence that this rung rewords: it described the comparison as each relation strict, which neither path makes; it is the one sentence edited.
- None other. Read and kept:
  - `Specification/advanced/overloading.tex:203-208`, the Subtype Rule for Dotted Methods, "If $\Ps_0 \strictsubtype \Qs_0$, $\Ps \strictsubtype \Qs$, and $\Us \Ovrsubtype \Vs$ then ... a valid overloading": a sufficient condition, still true, narrower than the pair (a settled fix for a later specification rung, forCurator).
  - `Specification/appendices/changes.tex:4646-4649` (`revival-self-comprises`): "its declared parameter types, a dotted method's receiver among them, are strict subtypes of the other's", the tuple reading, now in agreement with the sentence.
  - `Specification/advanced/overloading.tex:700-704`, a static call's type as the intersection of the return types of several most specific declarations: no dotted call has such several, since no dotted set is valid by coverage.
  - `Specification/basic/inference.tex:252-256`, the mirror case's "nothing static fixes its static arguments, and the reference writes them", which the checker's old words copied: not made false, but it reads as the checker's words did (forCurator, a settled fix for a later specification rung).
- `grep -rn '~1535' Specification --include=*.tex` prints nothing: no sentence names the row.

## 9. Points to report

- **The apply**: `git apply --check explorations/compile-ladder/plan-42/probes/r1535-audit/fix.patch` on the base, exit 0 ('APPLY-CHECK-OK'); then the test paths alone, then `Functionals.scala`. `git diff --stat 47ec9dd496 -- <the patch's paths>`: `XXXTwoBoundsMemberAmbiguousChecker.fss | 15 ++++++++++++++-`, `XXXTwoBoundsMemberAmbiguousChecker.test | 4 ++--`, `Functionals.scala | 10 ++++++++--`, '3 files changed, 24 insertions(+), 5 deletions(-)'; its added and removed lines are `fix.patch`'s, line for line.
- **The test**, red on the base with its expected failure echoed, green after (section 2).
- **The suites** (section 5): testQuick and testOneLibrary green; no call beyond the audit's eight moved in them: every guard keeps its verdict, and the audit's tally over the same tracks, the library, `tests/` and microGPT is the before (no change of code or test between the audit's base `09528d13be` and this base: `git diff --stat 09528d13be 47ec9dd496 -- ProjectFortress/src ProjectFortress/tests ProjectFortress/compiler_tests ProjectFortress/one_library_tests Library ProjectFortress/LibraryBuiltin` prints nothing).
- **The checker's words and the respelled key**, before and after (section 1); **the specification's sentence and its Appendix I entry**, before and after (section 6).
- **The count's and the distance's tables** after the change, and **the checker's timing** with its second pass (section 5).
- **The audit's draft rows A and B and R-1535's replacement notes**, for the gather: `record.md`, "Ledger".
- **The drift check's places** (section 10).
- **Open rows that cite the files edited** (section 11).
- **The reserved points**: no call of the tracks or the library moved beyond the audit's eight, and no declaration of either library is refused (the count stage, the distance stage and the suites); fork X29 is not reached.

## 10. The drift check's places

The site that the diff adds: the declaration that a dotted call runs where its candidates tie, `Functionals.scala:1222-1224` (`dotted`, and `tieType`'s conjunct). After the change, the comprises tie is decided by `tieType` for functions and functional methods, and a dotted tie by `decideByOverride` (`:1308-1311`) or the ambiguity (`:1514-1517`). The search for the thing that it decides, whether a tie among a call's candidates is P-60's tie: `grep -rn 'tieType\|comprises tie\|P-60' ProjectFortress/src --include=*.scala --include=*.java` finds `tieType`'s three readers in `Functionals.scala` (`:1319`, `:1506`, `:1519`), the coercion oracle's tie of coercions (`CoercionOracle.scala:386-400`), which are functions and keep the coverage test, and walk's comment at `OverloadedFunction.java:1642` on the checker's reduction, which decides no tie; and for what a dotted candidate is, `isInstanceOf[Method]` or `Some(m: Method)`, only `declaredOf` (`Functionals.scala:1197`), which builds a dotted member's declared arrow and decides no tie. The one place that states the same premise is the overloading check's `coverageRule` (`OverloadingChecker.scala:1058`), which refuses coverage to a dotted set: it decides whether a set is valid, not a call's tie, and the new comment names it as the premise, so that a change of one is read with the other (the audit's boundary note, its section 6). No second test of a dotted tie: none found.

## 11. Open rows that cite the files edited (P-180; fork X3)

`ledger.py find --open --all --cites` for each edited file:

- `Functionals.scala`: R-506, R-507, R-756, R-764, R-805, R-1007, R-1012, R-1015, R-400, R-1009, R-1286, R-1292, R-1390, R-1535, R-579, R-1017, R-1444, R-1456, R-1008, R-480, R-482, R-1085, R-1298. R-1535 closes. Each other stays: they hold other code of the file (coercion attempts, inference, sizes, numerals, reductions, `case` and extremum expressions, spreads, a call of an `Any` value), which the conjunct does not reach. R-1286 (`Both.tb(n)`, generic dotted methods) and R-1292 (a functional method's override) are ties that `tieType` already left alone, by their static parameters and by being functional; their tests keep their verdicts in testQuick.
- `ApplicationError.scala`, the two `compiler_tests` files: no open row.
- `Specification/basic/overloading.tex` and `Specification/appendices/changes.tex`: 43 open rows, R-1535 among them, which closes, and 6, each other of another passage or entry; R-1438, R-1553 and R-1271 are named as departures in the new entry, and stay.

## 11b. Names added

`grep -rnw 'dotted' ProjectFortress/src/com/sun/fortress --include=*.scala --include=*.java`: the new `def dotted` (`Functionals.scala:1222`) is the only `dotted` in its file; the others are locals of `GraphRepository.java:406` and `OverloadedFunction.java:2589`, in other classes. The test's new names, `Animal`, `Dog`, `w` and `s`, are the component's own, and the component's name is in one place (`ls ProjectFortress/*tests*/` lists its `.fss` and `.test` alone). The label `revival-dotted-specificity` is defined once, and the specification's build reports no label defined twice.

## 12. Decisions

1. **The test: the four cases in `XXXTwoBoundsMemberAmbiguousChecker`, as `fix.patch` gives them.** Ways not taken: a new test file, which the curator's rule for families forbids (fork X18). Evidence: the test already asserts this kind of refusal (R-1113's cases).
2. **The change: `fix.patch`'s conjunct, dotted ties taken out of `tieType`.** Ways not taken: a coverage test of the tied declarations; the receivers read in `sameTypes` and the exclusion test; the comparison changed (section 3). Evidence: `OverloadingChecker.scala:1058`; the audit's sections 1, 4 and 6.
3. **The checker's words: "and the call must write them", the smallest change that says what is meant.** Ways not taken: "so the call must write them"; "the call's static arguments" in place of "its static arguments", the brief's paraphrase, which would also change the clause that the specification's mirror case shares. No decision of the curator words the message; the reading acted on is the skill writer's point (`compile-ladder/climb-batch-42b/skills/writer-2.md:85`).
4. **The sentence: the tuple written as the advanced chapter writes it, `$(\Ps_0, \Ps) \strictsubtype (\Qs_0, \Qs)$`, with its meaning spelled out in words.** Ways not taken: the formula alone, which leaves a reader to work out strictness over a tuple; only the words, which loses the advanced chapter's notation. Evidence: `advanced/overloading.tex:418-420`; W2's settled fix (`rung-walk-choice-varargs-numerals/REPORT.md`, section 7).
5. **The Appendix I entry: a new entry, `revival-dotted-specificity`, before "Passages not yet revised".** Ways not taken: an edit of `revival-self-comprises`'s sentence at `:4646-4649`, which already reads the tuple and is another entry; a box without an entry, which the revision form does not allow.
6. **The Subtype Rule for Dotted Methods and the inference chapter's mirror sentence left as they stand**, as the section edits one sentence; each reported as a settled fix for a later specification rung.
7. **The change's timed run is the count stage itself**, the stage's command under `time`, so the count runs once on the final code. Way not taken: a separate timed run beside the stage, which repeats the count.
8. **Step 10's list is empty, and the suite on the compiled path was not run.** Of the programs that the change moves (the audit's section 4), `disp0`, `OverrideInTraitWalk` and `DottedMethodMeetOwnWiderWalk` are on the list already (`suite-compiled.tsv:79`, `:230`, `:369`); `OverrideKeepsOtherOverloadsWalk` stops at the code generator's wall 'Can't compile an override of or by a method with static parameters of its own yet', on the base too (the audit's section 5), which a change of the checker cannot pass; no other program of `tests/` moved (the audit's tally of all 1,088). A change that refuses more makes no listed or unlisted program pass, but for a program keyed on the refusal, and none is.

## 13. Defects, and their homes

- **R-1535**, a dotted tie taken as the comprises tie: home 1, repaired by this change, asserted by `compiler_tests/XXXTwoBoundsMemberAmbiguousChecker.test`.
- **The functional-method form of R-1535** (draft row A, NEW-Q2-1): `s(x, Dog)` through `T extends { A, B }`, `fortress typecheck FmTwoBounds.fss` on `850ad7ce2a` against the prelude, rc 0, no error. Home: a ledger row whose reproducer is the audit's probe, by fork X18's rule that a case that a defect still breaks waits for the rung that fixes it with its row carrying its probe; its fix needs a coverage test and its own audit (the audit's section 6).
- **The static choice at a functional method's override** (draft row B, NEW-Q2-2): no program observes it, so home 3, a ledger row with reproducer `none` and the audit's instrumented command and output in its notes.
- **The inference chapter's mirror sentence and the Subtype Rule for Dotted Methods** read as each relation strict and as "writes them": not defects of a path; settled fixes of the text for a later specification rung (forCurator).

## For FACTS

`record.md`, "FACTS.md".

## Commands

- The count stage's run as the timed `change` run: `nohup bash -c '( time explorations/coordinator/tools/checker-count/run.sh <out> <scratch> ) > <log> 2>&1; echo EXIT=$? >> <log>' >/dev/null 2>&1 &`.
- A profile's samples by frame at full depth: `jfr print --stack-depth 300 --events jdk.ExecutionSample <file>.jfr`, then count the events whose text holds a method's name; `jfr view hot-methods` shows only the top frame.

## Rules for the skills

- `jfr print` cuts each stack at five frames unless `--stack-depth` is given, so a count of the samples that hold a method of the checker below the walker's frames reads far too low at the default depth: give `--stack-depth 300`. Evidence: the profile above, 73 of 7,070 samples holding a frame of `Functionals` at the default depth, 981 at 300.

## Questions for the curator

None. The items left open are in the result's forCurator: settled fixes for later rungs.
