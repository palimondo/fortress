<!-- The combined post-batch review of climb batch 36b, run 2 of `coordinator/CLIMB-BATCH-36.md`: the getter `asRR64` in place of `asFloat` on the one library's eight number types, three run-time differences of a compiled program against the one library (a generic body's `asString`, an uncaught exception's report, a helper's raised exception object), the exclusive or, the nand, the nor and `majority` of booleans in the one library, and walk's `tryatomic` passing an exit and an exception through (four rungs, F, Y, B and T, landed at `c1e4e30855` on 2026-11-29 on the curator's go of 17:0x UTC that day, every fork at the planner's default; run `wf_9048e092-ffc`, no ruling and no repair, a green first gate), by a review worker reading only: the landed changes against the decisions on record and the library's way, each decision that a worker took sorted, the open rows of the members each rung edited, the team's tests rewritten, the count's table, the expected-failure rule, the misses, the briefing's use, re-measuring, the cost in three spans, three events, the skill writer's list, the routing, what this landing moved in climb batch 37's record, and a section for the curator that shows each rung on a small program. -->
<!-- Base `557de08c7d8ad1545b3a89a4169417c55df74e22`; base build `/home/user/fortress-base36b` at `42d2ea546c` (the same original tree); launched 17:58:26.3 UTC (the coordinator's Workflow call); landed on `main` as F `dad1b1c96f`, Y `4939f0f149`, B `8b4f8167fa`, T `95e32419c2`, the closes `e22f1d8516`, the gather's record `3815c21612`, the review's corrections `71832ba12d` and the gate's tables `c1e4e30855` (21:44:57), pushed by the commit stage in one atomic push at 21:45:13 (origin's reflog) with no hold; 13 agent transcripts, 13 starts and 13 results in the journal. Read against `main` at `7084adec1d`, whose four commits after `c1e4e30855` touch only `explorations/coordinator/` (two boot notes and the record-landing workflow's briefs). Sources for the decisions: P-165, P-161, P-79, P-37, P-38, P-172, P-173, P-174 and P-180 with its history of 2026-11-24; F-324, F-401, F-403, F-410, F-411; review-queue items 562, 616, 617 and 622; `PLAN.md:802-823`; the check before the launch (`coordinator/climb-batch-36-review.md`, "Run 2, on the landed tree, 2026-11-29"). The gate's results are cited as its agent returned them and as `compile-ladder/climb-batch-36b/gate/` holds them, and were not run again. The measures are `batch-measures.py`'s on the run's directory, `spend.py` over the live folders, and scratch scripts in /tmp/claude-0/-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d/scratchpad/batch36b/rev36b/ (copied from climb batch 36's review: calls_mod.py, brief2.py, runs3.py, coordw.py, usertext.py, taskrem.py, ef36.py, echoes.py, skill.py; new: spans36b.py, group.py, brief3.py, agents.py). Tokens are writes only (input plus cache creation, one count per message id). Besides reading, this review ran only those scripts, facts-extract.sh, ledger.py find, `uptime`, `df`, grep, sed, md5sum, git and the journal reads, which write nothing in the tree. It ran no build, suite, stage, JVM or Fortress program. -->

# Climb batch 36b, run 2: four of four rungs, six rows closed and three opened; a green first gate, the count and the distance 0, step 7 286 of 286 with none of its 20 candidates joining; a run of 2.62M, 31 % under its estimate; no decision of the batch is consequential, and no item needs his answer; row 579 now holds row 1000's cause, which climb batch 37's rung N does not fix

## What came up in this run

### 1. The landed changes against the decisions, rung by rung and path by path

Lines are `main`'s at `c1e4e30855`. Java paths are under `ProjectFortress/src/com/sun/fortress/` unless they start with `ProjectFortress/src-one/`. The gather applied F, Y, B, T, the manifest's order: F and B share three files, F's hunks lie below B's in each, and no pair is ordered both ways (`compile-ladder/climb-batch-36b/RECORD.md`, "The rungs applied, in order"). Every hunk applied cleanly; F's net change in each library file is zero lines, so B's citations stand (`RECORD.md`, "The lines that another rung's hunks moved"). The prelude, microGPT and the skill are untouched: `git diff --stat 557de08c7d c1e4e30855 -- ProjectFortress/LibraryBuiltin/CompilerBuiltin.fs? Library/CompilerLibrary.fs? Library/CompilerAlgebra.fs? explorations/run-c4/src explorations/apl/mg .claude` prints nothing.

**F, the getter `asRR64` in place of `asFloat` (no row closed; row 579 rewritten; row 1149 opened by the skeptic; F-324 rewritten). Fork F1 as the plan says but for the getters' place (D1).**
- The declarations: `getter asRR64(): RR64` in each type's block of getters, on the same natives as before: `Library/FortressLibrary.fsi:321` (`RR64`), `:412` (`QQ`, abstract), `:521` (`NN64`), `:585` (`ZZ32`), `:657` (`ZZ64`), `:727` (`ZZ`); `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:65` (`RR32`), `:131` (`NN32`); bodies at `Library/FortressLibrary.fss:422`, `:727` (`Ratio`, `num.asRR64 / den.asRR64`), `:862`, `:971`, `:1085`, `:1193`, `FortressBuiltin.fss:103`, `:280`. `asFloat` is gone with no alias.
- The uses: `RR64`'s two coercions (`Library/FortressLibrary.fss:386-387`), its `^` at an integer exponent (`:514-518`), the vector norm at seven element types (`:2893-2899`), `strToFloat`'s quotient (`:4866`), `RR32`'s `^` (`FortressBuiltin.fss:193`), `QuickCheck.fss:371-372`, `Random.fss:203` (the exact numeral `9007199254740992.0`), `String.fss:529`, `Timing.fss:30-32`; 32 test files, 18 demos and `one_library_tests/OneLibraryDot.fss:9`.
- The specification, in the revision form: `Specification/basic-lib/numbers.tex:61-63`, `:70-71`, `:72-76`; Appendix I at `changes.tex:578`, the entry `revival-asfloat` (`:2881-2971`, 22 lines longer), `:4951`, `:5350`, `:5418`.
- Decisions: P-165 held, word for word: the getter on the eight types, `x.asRR64` at every concrete type, the norm "each by its own `asRR64`", no getter on a numeral type. P-161's getter form held: the getters stand beside `asZZ64` and its siblings. P-79 held: the gather ran the 52 demos on the merged tree, "52 run, 52 reached their end" (`RECORD.md`, "The tests on the merged tree"). P-37 and P-38 held: the prelude keeps its own method `asRR64()` on `ZZ32` and `NN32` (`CompilerBuiltin.fsi:268`, `:327`). P-173 held in the rewritten tests: a numeral at an `RR64` place converts there, so `asFloat(2.0)` becomes `2.0` with the same value.
- The library's way: each getter in its type's getter block, under the doc comment that `asFloat` had, as the integer getters stand. The one departure from fork F1's words ("declared where `asFloat` is now") is forced: walk's parser refuses a getter after a method, 'Field/getter/setter declarations should come before method declarations.' (`rung-as-rr64-getter/REPORT.md`, D1).
- Paths: walk and the compiled path under the one library run the getter at all eight types (`tests/AsRR64GetterWalk.fss`, walk and step 7 under `one`; `one_library_tests/OneLibraryAsRR64Getter.test`, compile and run). Under the prelude, `AsRR64GetterWalk` is refused, 'File AsRR64GetterWalk.fss has 2 errors.' (REPORT.md, "Whole suites and the compiled suite").

**Y, three run-time differences against the one library (rows 1101, 1102, 1103 closed; F-410 added; F-336, F-396, F-353 rewritten). Fork Y1 as the plan says; the report's mechanism replaced by the skeptic's.**
- Row 1101: the second set's `FValue.asString` answers the one library's `String` through a stub interface (`ProjectFortress/src-one/com/sun/fortress/compiler/runtimeValues/FValue.java:26-28`; `ProjectFortress/src-one/fortress/FortressLibrary.java:12-16`), so a generic body's `u.asString` on a payload class resolves there and runs the object's getter. The skeptic's `SkGenAsStr` ran it at six bounds, `ZZ64` to `String`.
- Row 1102: `FValue.toString` reads `asFlatString` where `asString` answers the value itself (`FValue.java:30-42`); `FException` takes the report's text when the report first asks for it, in a root task, never at the throw (the skeptic's `546aa43fb2`).
- Row 1103: `Utility.singletonException` reads the class's static field `ONLY`, the code generator's one instance of the object, with the constructor as the fallback (`compiler/runtimeValues/Utility.java:40-56`, used at `:70` and `:88`).
- Decisions: fork Y1 and item 617 ("not consequential") held. `Specification/basic/objects.tex`, "Object Declarations", "a sole, stand-alone, singleton object", for row 1103; `Specification/basic/expressions/throw.tex`, "Throw Expressions", for the skeptic's fix. `Utility` is shared, so the prelude's raise changed too (`compiler_tests/HelperRaiseSingletonCompiled.test`): within P-38, read for a shared class of the run time as its sentence reads for a shared helper of `nativeHelpers/`, whose fix for the one library moves the prelude's value with it.
- The run time's way: the stub interface stands beside the second set's other stubs; the field `ONLY` is the code generator's singleton field (`CodeGen.java:5184-5196`, `NamingCzar.java:131`); the root task follows `FortressExecutable.initializeInRootTask` (`runtimeSystem/FortressExecutable.java:113-141`).
- Paths: compiled only, both libraries for row 1103. The first set (the prelude's) is unchanged but `Utility`. Walk's helper raises pass through the same class; three walk tests of them passed on the worker's code (REPORT.md, "The runs").

**B, `⊕`, `⊼`, `⊽` and `majority` in the one library (row 1121 rewritten and closed; row 1150 opened by the skeptic; F-411 added; F-403 cut). Fork B1 as the plan says.**
- The declarations, top-level beside `<->`, `EQV` and `NEQV`: `Library/FortressLibrary.fsi:2795-2798`, `.fss:4925-4928`. `OPLUS` is `XOR`'s own body, `NAND` and `NOR` are `NOT` of `AND` and `OR`, `majority(a, b, c)` is `if a then b OR c else b AND c end`.
- Decisions: P-37 held, the prelude gains nothing. Fork B1 is fork E1's form, which F-403 and F-411 state as "a default of the batch's plan, which the curator has not decided". `NOR` follows the trait's property `(a NOR b) = NOT (a OR b)` (`Specification/basic-lib/booleans.tex:138`) and the team's later library, `opr NOR(self, other:Boolean):Boolean = NOT (self OR other)` (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:1003`); the entry's sentence (`booleans.tex:293-294`) stays for the curator (item E.skeptic.3 of climb batch 35b, `PLAN.md:804`).
- The library's way: every boolean operator of the one library is top-level over two booleans (`Library/FortressLibrary.fsi:2784-2798`), and its `value object Boolean` holds none.
- Paths: walk and the compiled path under the one library run all four (`tests/BooleanOplusNandNorMajorityWalk.fss`, walk and step 7 under `one`; `one_library_tests/OneLibraryBooleanOplusNandNorMajority.test`). Under the prelude, `⊕`, `⊼` and `⊽` compile and `majority` is refused, 'Variable majority is not defined.' (`rung-boolean-operators-one-library/REPORT.md`, "The interpreter's suite on the compiled path").

**T, walk's `tryatomic` (rows 1110, 1111 closed; row 1041 rewritten by the skeptic's measure; F-401 rewritten). Fork T1 as the plan says.**
- The fix: one arm, `catch (RuntimeException re) { throw re; }`, after the `AbortedException` arm (`interpreter/evaluator/Evaluator.java:229-231`), the form of `forAtomicExpr` (`:196-198`).
- Decisions: fork T1 held; `Specification/basic/expressions/atomic.tex:45-48` (a `tryatomic` "acts exactly like `atomic`") and `:59-66` (an exit keeps the writes, an exception discards them).
- Paths: walk only. The compiled path cannot compile `tryatomic` (row 353), unchanged (the skeptic's `SkTaExitValue`, 'Can't compile TryAtomicExpr', on both codes).
- One answer changed beyond the two rows: a late exit (row 1041) out of a `tryatomic` is now caught by `catch e Exception` as a `LabelException`, as out of `atomic`, where it ended the run (`rung-walk-tryatomic-rethrow/SKEPTIC.md`, check 11). Row 1041 is `CONTESTED` and its question is review-queue item 562.

**The open rows of the members that each rung edited, and why each stayed.** The check before the launch took its question's default, "run 2 goes as it is scoped", and asked this review to name these rows (`climb-batch-36-review.md`, "The question", way 1). Found with `ledger.py find --open --cites FILE` and by the members' names.
- F: row 140, `strToFloat`'s sign and long mantissa (the member whose `:4866` F respelled). It needs a change of the parse beyond a rename; climb batch 37's rung N takes it (`CLIMB-BATCH-37.md`, rung N, step 5). Row 442, the prelude's missing conversions: P-38. No open row names the norm, the two coercions, `RR64`'s and `RR32`'s `^`, `genRR64`, `SystemRandomGen.random`, `avFlat` or `Timing`.
- Y: row 350, "`IntegerOverflow` carries no value", at `Utility.makeFortressException`. Its fix now needs a decision: the library declares `object IntegerOverflow` with no value parameters (`Library/FortressLibrary.fsi:1255`), and rung Y made a helper's raise give that one object, so carrying the number means another declaration of the exception; the specification is silent (row 350). The triage classes it medium (`compile-ladder/plan-37/triage/slice-4.md:68`). Row 321, the first set's `FValue.toString`: the prelude's, by P-38.
- B: none open in the new declarations' place. Row 1120 (`NOTEQUIV`) is the parser's and his question (`PLAN.md`, "Climb batch 35b, listed for his review").
- T: row 952, a `tryatomic` inside an `atomic` block runs as plain code (`Evaluator.java:211-214`), in the same method. Its fix runs the body as a nested transaction, beyond the rung's one arm; the triage classes it medium (`slice-5.md:115`); climb batch 37 takes small rows only.
- Each stays by his words of 2026-11-24, 13:08 UTC, which P-180's history keeps: "the current batch that we are in the middle of is by the skill, and then by file in hand should be the standing rule" (`POSITIONS-history.md`, P-180, 14:00Z). Climb batch 37 builds the standing rule as its fork X3.

**What the two paths still do differently after this run.**
- The conversion into `RR64`: walk and the compiled path under the one library write `x.asRR64` at the eight types; under the prelude, `i.asRR64()`, on `ZZ32` and `NN32` only, until the switch-over (P-38).
- `majority`: walk and the one library run it; the prelude refuses it.
- A program's own top-level `opr XOR(a: Boolean, b: Boolean)`, or `NAND`, beside the library's: walk runs the program's own; compiled, the code generator stops, 'malformed overload set not rejected' (row 1150; Part 1, finding 2).
- `round` of a radix-point numeral or of an `RR64` value: walk runs it; compiled under the one library, refused, 'Ambiguous coercion' or 'QQ->ZZ is not applicable' (rows 579 and 1000; Part 1, finding 1).
- `s[2:]` on a string: walk answers the rest; compiled under the one library, 'AbstractMethodError ... left()' at run time (row 1149), and so compiled `strToFloat`.
- An `RR64[3]` literal of radix-point numerals, as the team's `sequivTest.fss:36`: walk binds it; the checker under the one library refuses it (row 1151; Part 1, finding 3).
- `tryatomic`: walk passes an exit and an exception through; compiled, refused (row 353). Inside `atomic`, walk runs it as plain code (row 952).
- A late exit (row 1041): walk's `catch` of `LabelException` takes it, out of `atomic` and now out of `tryatomic`; compiled, the Java `LabelExit` that no `catch` takes.
- A failing `assert` with a message under the one library: compiled, 'AbstractMethodError' in `NativeArray`'s `map` (row 1140); walk prints its `FAIL` line.
- Rows 1098, 1131, 1132, 1133 to 1138 stand as climb batch 36's review gives them.
- Now the same, where the base differed: a generic body's `u.asString` (row 1101); an uncaught exception's report by its own `asString` (row 1102); a helper's raised `IntegerOverflow` or `FileNotFoundException` is the object itself, under either library (row 1103); `⊕`, `⊼` and `⊽` on walk and the one library (row 1121); a getter on a numeral receiver, which takes its default on both paths (Part 4, F.worker.3).

### 2. The decisions that landed, each in one line, sorted

Three kinds, as the brief asks: **settled** by a decision on record (named); a **worker's choice** that FACTS must state (the entry named, or "none" where the choice is of a test or a record's form); or **consequential** by the `coordinator` skill's rule (`SKILL.md`, "The curator's role and decisions"), which would need a review-queue item. None is consequential.

**The record's forks.**
- X1, one record in two runs: settled (the disk floor and N's lines beside F's; built as planned).
- X2, what the batch takes: settled (the go of 29 November, P-180).
- F1, the getter on the eight types, `asFloat` gone, every use rewritten: settled by P-165.
- Y1, `asString` at the library's `String`, the report by its own `asString`, the singleton: settled by item 617 and `objects.tex`; FACTS: F-410.
- B1, the four as top-level declarations: a worker's choice within fork E1's form, which climb batch 35b's review judged not consequential, "the two forms give the same answer on every program" (`reviews/batch-35b-review.md`, section 2); FACTS: F-411.
- T1, `tryatomic` passes an exit and an exception as `atomic` does: settled by `atomic.tex:45-48`; FACTS: F-401.

**Rung F's worker, D1 to D12** (`rung-as-rr64-getter/REPORT.md`, "Decisions").
- D1, each getter in its type's getter block, not at `asFloat`'s line: settled by walk's grammar rule; FACTS: none (F-324 cites the lines).
- D2, no alias for `asFloat`: settled by P-165 and fork F1.
- D3, `asFloat` of a numeral becomes the numeral where an `RR64` place takes it, and an `RR64` variable where the checker refuses the bare numeral at `round`: settled by P-173 (a numeral converts where it stands).
- D4, a `ZZ32` variable and its getter where a test needs a value computed at run time: settled by the skill's rule that a test of run-time arithmetic needs a variable operand (`revival-changes.md`, "Numbers").
- D5, `Random.fss:203` writes the exact numeral `9007199254740992.0`: settled by P-173 (exact at `RR64`, the same value); FACTS: none.
- D6, the revival's own number types in four tests declare `getter asRR64`; the team's `tests/extendNumber.fss:19` keeps its own `asFloat(self)`: settled by P-165 (no type must declare a conversion) and the rule that a team line changes only to keep its checked value.
- D7, three test files keep `AsFloat` in their names: a worker's choice; FACTS: none; not consequential (a name of a test, undone by a rename).
- D8, the prelude's tests and three Java comments keep `asFloat`: settled by P-37 and P-38.
- D9, `OneLibraryAsRR64Getter` compiles and runs, asserting a value of each type: settled by the skill's rule that a test asserts every value that matters.
- D10, Appendix I's `revival-asfloat` revised in place, its first form added to its original text: settled by the skill's revision form (`references/specification.md`).
- D11, `(genZZ64.generate(c).asRR64)` parenthesised before its juxtaposed factor: a worker's choice of spelling; FACTS: none.
- D12, row 579 rewritten whole to take the numeral's `round`: a worker's choice of the ledger's form, which took row 1000's cause into row 579 (Part 1, finding 1).

**Rung Y's worker, ten** (REPORT.md, "Decisions", and its result's tenth).
- 1, the stub interface, not bridges or a second set of payload classes: a worker's choice within fork Y1; FACTS: F-410.
- 2, the report's text taken in `FException`'s constructor: replaced by its skeptic's way, the text taken at the report in a root task, settled by `throw.tex` (a throw throws the exception value); FACTS: F-410 states the landed form.
- 3, `asFlatString` where a string's `asString` is itself: a worker's choice; FACTS: F-410.
- 4, the singleton from the field `ONLY`, the constructor as fallback: settled by `objects.tex`; FACTS: F-410.
- 5, the prelude's raise changed with the one library's, `Utility` being shared: settled by P-38, its sentence on a shared helper of `nativeHelpers/` read for a shared class of the run time; FACTS: F-410 ("under either library").
- 6, the first set's classes unchanged: settled by the rung's brief and P-38.
- 7, the promoted run tests keep their pair of files: settled by the skill's promotion rule.
- 8, a new test of a long concatenated report: a worker's choice of test; FACTS: none.
- 9, its probe list of 36 runs on the compiled path, none joining: a worker's choice; FACTS: none.
- 10, no stage run: settled by the section (`STAGE_BLIND`).
- The skeptic's way (b), and the text taken in `printStackTrace` before the stream's lock, after its own first form hung: settled by `throw.tex`; FACTS: F-410, whose detail points to the worker's form (Part 1, "Corrections owed").

**Rung B's worker, seven.**
- 1, top-level operators: within fork B1, as above; FACTS: F-411.
- 2, `majority` a top-level function returning `Boolean`, where the specification's method has no return type: a worker's choice within fork B1; FACTS: F-411.
- 3, `NOR` as `NOT (a OR b)`: settled by the trait's property and the team's later library (`CompilerBuiltin.fss:1003`); the sentence waits (E.skeptic.3).
- 4, the bodies: a worker's choice; FACTS: F-411 gives them.
- 5 to 7, the test's cases, a compile test, the list's line: settled by the skill's test rules and step 7's README.

**Rung T's worker, three.**
- 1, the atomic block's rethrow: settled by fork T1 and `atomic.tex`; FACTS: F-401.
- 2 and 3, the promoted names and comment lines: settled by the skill's promotion rule.

**The gather and the merged-diff review.**
- gather.1, E.skeptic.1's entry no longer has a default that holds: a routing (Part 4).
- The review's row 1151, filed `CONTESTED`: its program's answer is settled (Part 1, finding 3).
- The review's extension of F.worker.3 with `expTest`'s `(1/256).asRR64` (its review.1): settled by P-173, below.

**The reserved point.** B.reserved.1: a walk program over the APL experiments' `AplCore` now runs the library's four operators where the base stopped (`RECORD.md`, "The reserved point filed"). Not consequential: no gated program and no line of microGPT imports `AplCore`. The landing's one line.

**The check's question before the launch.** "Does run 2 take P-180's sentence of 24 November?", judged consequential by the check and landed at way 1: settled by his words of 13:08 UTC (section 1). It needs no queue item; the landing's one line.

### 3. The expected-failure rule, rung by rung

The form: `tests-writing.md`, "The order", step 2. Read by call from the transcripts (`ef36.py`; the call ids are the last six characters of each tool call's id).

**Every worker echoed its `Expected failure:` lines in the call that first ran its tests through the harness, before any edit of code.**
- F: `fZW7un` (18:01:14) failed another way: the test's own `third: RR64 = 1/3`, 'RHS expression type Ratio is not assignable to LHS type RR64'. The worker fixed the test before any library edit, echoed a new line in `dFqKEs` (18:01:46) and saw 'Cannot find definition for method asRR64 given receiver 7: ZZ32', 'Tests run: 1,  Failures: 1', as stated but for the line number (24, not 23). The compile test failed as stated in `xkoJfK` (18:02:00), its final form again on the base's code through `old-fortress.sh` (`xj3da8`, 18:18:37). First library edit 18:07:05 (`TvD5Xo`).
- Y: `txMnfA` (18:03:45), five lines for four tests, 'Tests run: 22,  Failures: 4', the `NoSuchMethodError`, the `FAIL` line and the placeholder as stated. First code edit 18:08:57. The prelude's test was written after the edit and seen red on the old code with its line echoed (18:21:35), as the skill allows.
- B: `uBZC5W` (18:47:05) and `RFTNAB` (18:47:22), 'Operator OPLUS is not defined.' and the compile's eight errors, as stated. First library edit 18:52:38.
- T: `zSXD7e` (18:55:25), 'Tests run: 2,  Failures: 2', both wrapped exceptions as stated. First edit 18:55:48.

**The skeptics.** Each `SKEPTIC.md` check of the order matches the transcript (F check 2, Y check 2, B check 2, T check 2). Y's skeptic echoed its lines before each of its two tests' first runs (19:21:29, 19:43:28), each red on the worker's head; F's skeptic before its expected failure of row 1149, and it turned the test red once with the defect taken out ('Did not see expected failure'). No report claims a statement that its transcript does not hold.

**Against climb batch 36,** where four of four workers stated the line: the form holds in its fifth batch.

### 4. The team's tests, the count's table and the distance

**Each line of the team's tests that a rung rewrote to keep its checked value.** Only rung F rewrote any. None of these lines is the team's own text: each `asFloat` was written by the revival in place of the team's line, as `a874948ac` shows (no file of the team's tests or demos names `asFloat` there: `git show a874948ac:<file> | grep -c asFloat` prints 0 for each). Each line below gives the team's text, the base's and the landed one.
- `tests/testRR32.fss:67`: team `assert(|\ v /|, four)`; base `assert(asFloat(|\ v /|), four)`; now `assert((|\ v /|).asRR64, four)`. The same at `:69` (`|/ v \|`, `five`), `:70` (`truncate v`, `four`), `:72` (`|\ w /|`, `nfive`), `:74` (`|/ w \|`, `nfour`), `:75` (`truncate w`, `nfour`).
- `tests/expTest.fss:22`: team `assert(xr^rz,1/256)`; base `assert(xr^rz,asFloat(1/256))`; now `assert(xr^rz,(1/256).asRR64)`. `:24` the same at `rr`.
- `tests/expTest.fss:25`: team `assert(xz^rr,256)`; base `assert((asFloat(xz))^rr,256)`; now `assert((xz.asRR64)^rr,256)`. `:27` the same at `rh` and `2`.
- `tests/sequivTest.fss:31`: team `c : RR64 = 5.0 + 40.0`; base `c : RR64 = asFloat(5) + 40.0`; now `five : ZZ32 = 5` and `c : RR64 = five.asRR64 + 40.0` (`:31-32`; D4: a bare `5` would fold with `40.0` and the value would no longer be computed).
- `tests/sequivTest.fss:34` (now `:35`): team `f : RR64 = b + e`; base `b + asFloat(e)`; now `b + e.asRR64`.
- `tests/sequivTest.fss:79` (now `:80`): team `equiv(e+0.0,f)`; base `equiv(asFloat(e)+0.0,f)`; now `equiv(e.asRR64+0.0,f)`.
- `tests/simpleBig.fss:33`: team `<| body(x + y) | x <- 1#10, y<-1#x |>`; base `<|[\RR64\] asFloat(body(x + y)) | ... |>`; now `<|[\RR64\] body(x + y).asRR64 | ... |>`.
- `tests/ArrayListQuick.fss:171` and `tests/PureListQuick.fss:164`: team `(ms/1000.0)`; base `(asFloat(ms)/1000.0)`; now `(ms.asRR64/1000.0)`.
- `tests/CovCollTest.fss:77`: team `(|\1000 tl.secs / tc.secs/| / 1000.0)`; base `(asFloat(|\...|) / 1000.0)`; now `((|\1000 tl.secs / tc.secs/|).asRR64 / 1000.0)`.
- `tests/WordCountSmall.fss:85`: team `((f-s)/10.0^6)`; base `(asFloat(f-s)/10.0^6)`; now `((f-s).asRR64/10.0^6)`.
- `tests/ReflectiveQuickCheckTest.fss:23` and `:26`: team `1.0 a + 1.0 b = 1.0 b + 1.0 a`; base `asFloat(a) + asFloat(b) = asFloat(b) + asFloat(a)`; now `a.asRR64 + b.asRR64 = b.asRR64 + a.asRR64`. Its `a` is declared `Number`, which declares no conversion (P-165): the line runs under walk, which dispatches at run time, as the base's did; the test is walk-only, needing reflection.
- Kept as the team wrote it: `tests/extendNumber.fss:19`, `asFloat(self): RR64 = 1.0 / 0.0` in its own object (D6).
- The demos, for P-79: 23 lines in 18 of the team's demos, each a revival's `asFloat(e)` made `e.asRR64` or `(e).asRR64` (`git diff 557de08c7d c1e4e30855 -- ProjectFortress/demos`); all 52 reach their end on the merged tree.
- No other rung touched a team test. F's skeptic ran `testRR32` and `expTest` on the team's base text and on the new, 'OK (2 tests)' each (`SKEPTIC.md`, "Reserved points").

**The count's table and the distance.** No row of the count's table is new or risen: the gate's table equals climb batch 36's, every component 0, `#total 0`, `#crash none` ('COUNT SAME   0, declared none'; `compile-ladder/climb-batch-36b/gate/checker-count.txt`). F and B each ran both stages once on their final trees, and each table equalled the comparand. The distance: 'DISTANCE SAME   0', every kind 0 (`gate/distance.txt`). Y and T are stage-blind; the skeptics checked the lists against their diffs.

### 5. The gate, step 7 and microGPT

**The gate, green at its first run,** on `3815c21612`'s code (20:50:28 to 21:37:21): 0 failures in 3,770 tests in 64 suites (climb batch 36's 3,754). `CompilerJUTest` 1,847 to 1,849 (Y's prelude test, whose link and run count as two), `OneLibraryJUTest` 50 to 62, the system shards 907 to 909 (F's test and row 1139's expected failure, which landed between the runs), `OtherCompilerJUTest` 263, `LibraryJUTest` 86, `SpecDataJUTest` 130. 24 atomic programs, 72 of 72 `PASS`. `gate_compare` printed nothing.

**Step 7.** 'LISTED 286 PASS 286 FAIL 0 LEAVES 0 GONE 0' and 'CANDIDATES 20 JOINS 0'. The list grew from 284 by the two programs that F and B measured and added (`AsRR64GetterWalk`, `BooleanOplusNandNorMajorityWalk`, both under `one`). The 20 candidates are tests that rung F only respelled. The merged-diff review read each one's failure and routed it: rows 355, 551, 579, 1095, 1128, 1149 and the new 1151, walk-only programs that need reflection, a difference of message that the skill records, and its two routed items (its result, `candidatesRouted`). Climb batch 36's process finding 1 held. The step ran about 23 minutes, 21:13 to 21:36.

**The stages' seconds.** The count stage about 140 s (138 s by the log's file times), the distance stage 188 s (`FortressLibrary` 119 s), against climb batch 36's 66 s and 117 s. This machine is a 2.10 GHz Xeon, run 1's a 2.30 GHz one, and the count stage ran beside step 7 (process finding 1). F-240 now holds these figures.

**microGPT's walk check** at the commit stage: 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS' for both programs.

**The gate's minutes.** 47, against climb batch 36's 33: `testFast` 12 min 40 s, `testSystem` 4 min 46 s, `testSpecData` 1 min 6 s, step 7 about 23.

### 6. The cost, by role, against the record, and in three spans

**The run wrote 2.62M over 13 transcripts, in 3 h 48 min** (17:58:26 to the commit stage's last record, 21:46:02; `batch-measures.py`). Every agent ran on Opus.

By role (writes, then share):
- Rung workers (4): 881K, 33.6 %. F 360K, Y 207K, B 181K, T 134K.
- Skeptics (4): 890K, 33.9 %. Y 389K, F 227K, B 175K, T 99K.
- Gather 284K, 10.8 %. Merged-diff review 279K, 10.6 %. Gate 116K, 4.4 %. Commit 106K, 4.0 %. Disk 66K, 2.5 %.

**Against the record:** "Run 2: about 3.8 million, 4.4 million with the reserve. The range is 3.3 to 5.0 million. About 4 hours, 4 hours 45 minutes with the reserve." (`CLIMB-BATCH-36.md`, section 2, "Cost and time"). **2.62M: 31 % under the estimate, below the range; 3 h 48 min.** By role, worker with skeptic:
- **F: 0.59M against 0.8 (−27 %).**
- **Y: 0.60M against 0.8 (−25 %).**
- **B: 0.36M against 0.55 (−35 %).**
- **T: 0.23M against 0.5 (−53 %).**
- **The four rungs: 1.77M against 2.65 (−33 %).**
- **The fixed roles: 0.85M against 1.15 (−26 %):** gather 284K, review 279K, gate 116K, commit 106K, disk 66K, against run 1's 494K, 427K, 124K, 134K and 64K.
- **The reserve: none of 0.6M.** No ruling, no repair, no second gate.
- **The minutes.** The rung stage 2 h 2 min (17:58 to 20:00), two agents at a time: workers F 55, Y 46, B 30, T 20 minutes; skeptics Y 47, F 17, B 10, T 4.5. The gather 50; the review 53 beside the gate's 47; the commit stage 2.5.

**Where the estimate and the run differ.** The estimate priced each rung from climb batch 35's run 2, whose skeptics fixed more. Here three skeptics only corrected, and the fourth (Y's) wrote most, with one fix, two tests and a cache refill of 144.5K (process finding 2). The gather and the review wrote less than in run 1: no conflict, no order cycle, three rows numbered.

**The cost in three spans, each on its own folders,** as `spend.py` from a span's start less `spend.py` from its end. A transcript counts in the span where it last changed. The folders: the session's Agent-tool workers, every workflow folder of the session, the project's folder of headless runs, `-home-user-fortress-landing-36`, `-home-user-fortress-pilot` and the scratchpad's project folders; `spend.py` leaves out the coordinating session's own transcript, which is counted apart by its messages' times (`coordw.py`).
- **Span 1, climb batch 36's landing work,** from its last commit `61b50cd34a` (2026-11-24 06:51:23) to the revival page's commit `a5ea530560` (09:25:59), after the record-landing workflow `wf_b580ea72-15e`, whose last agent ended at 09:12:16. `spend.py` printed 39.34M from 1795503083 and 31.73M from 1795512359: **7.61M over 41 transcripts, and the coordinating session's own 1.07M over 199 messages.**
  - The record-landing workflow, 25 agents (nine on Sonnet), with its four headless skill writers: 3.98M (07:23 to 09:12): the workflow 3.32M, the writers 0.66M.
  - Climb batch 36's post-batch review 0.65M; its run's commit agent 0.13M, last changed at 06:52:25.
  - The tie rule that became P-181: two studies and the record after it, 0.77M.
  - A study of his words on numerals beside the landed code, 0.43M.
  - The first part of the study of the record's regrowth: five Sonnet scouts of FACTS's growth, 1.19M, and their writer, 0.45M (07:43 to 08:16).
  - Against climb batch 35b's landing span, 4.78M (`reviews/batch-36-review.md`, section 7): 59 % more, 1.64M of it the study.
- **Span 2, the preparation,** from 2026-11-24 09:25:59 to the launch, 2026-11-29 17:58:26.3. `spend.py` printed 31.73M from 1795512359 and 4.73M from 1795975106.3: **27.00M over 134 transcripts, and the coordinating session's own 3.11M over 753 messages** (its three largest messages 438K, 417K and 387K). **The span holds the five-day study of the record's regrowth** (`coordinator/postmortem-2026-11-24-record-regrowth/`): by the transcripts' labels, about 22.7M of the 27.00M, over about 106 transcripts, with its pilots of FACTS's consolidation, its claims maps, chunk writers, scouts and judges, and six workflows (`wf_95a4b414-eb2`, `wf_d48c02f8-2aa`, `wf_cdd27709-1ef`, `wf_fa0c3ea4-699`, `wf_61ddbef4-526`, `wf_fb03e8df-592`).
  - Run 2's own preparation, 0.83M: the read of its record on the landed tree 0.43M, the Fable check 0.37M (on Fable), the base build 0.04M.
  - Climb batch 37's triage of the ledger, six workers, 0.98M.
  - The held list's triage and its scouts, 1.06M; the pages of skill drafts, the revival page, cold reads, the queue and the boot note, 0.95M; a chart page beside the batch, 0.46M.
- **Span 3, the run,** 17:58:26.3 to `c1e4e30855` (21:44:57). `spend.py` printed 4.73M from 1795975106.3 and 0.69M from 1795988697: **4.04M over 14 transcripts, and the coordinating session's own 34K over 30 messages.** Of it, the run's 12 agents to the commit stage, 2.52M; climb batch 37's planner, 1.08M (17:28 to 18:09), and its Fable check, 0.45M (18:09 to 18:35, on Fable), which last changed in the run's hours. The commit agent, 106K, last changed at 21:46:02 and counts after the span.

So climb batch 36's landing work cost 7.61M, this run's preparation 27.00M, almost all of it the record's study, and the run 4.04M, 2.52M of it the run's own agents.

**The briefing's use.**
- **8 of 8 briefed launches read their briefing, 100 %, each in one part of one. None read it in its first turn** (each first turn loaded the skill). The briefed launches are the four workers and the four skeptics; the disk check, the gather, the review, the gate and the commit stage have none by design.
- When, by call and seconds after the start: skeptic T at call 5, 18 s; skeptic B at 6, 19 s; skeptic F at 5, 21 s; skeptic Y at 5, 23 s; rung B at 6, 31 s; rung F at 7, 32 s; rung Y at 13, 51 s; rung T at 13, 62 s (`brief2.py`, `brief3.py`).
- Its results came to about 55K tokens, 2.1 % of writes.

**Other measures** (`batch-measures.py`, and by reading where it differs).
- First calls: 678K (25.8 %), 7 cold. Cache refills: 1, 144.5K (skeptic Y, at 19:38:06 after a 605 s gap). Refusal cycles: 0. Rulings and repairs on the merged tree: 0.
- Builds: rung Y 2 and a library order, rung T 1, rungs F and B none (library edits, read by walk at run time); skeptic Y 3, to move between the worker's code and its fix; the gather 1; the gate 1, which kept both caches folders.
- The skill's load, by a rough count (`skill.py`): about 481K, 18 %. `revival-changes.md` was read by 10 of the 13 launches, all but the disk check, the gate and the commit stage.
- Error results: 45.
- Per agent, in order of start (ids are the transcripts' `agent-<id>.jsonl`): disk `acfde6a1`, 66K, 0.1 min; rung F `a7908099`, 360K, 54.9; rung Y `aaab7063`, 207K, 46.2; rung B `a2c526ad`, 181K, 30.0; rung T `aa73114f`, 134K, 19.6; skeptic Y `af30fd6a`, 389K, 47.0; skeptic F `a779b9bf`, 227K, 17.0; skeptic T `a11d6ac5`, 99K, 4.5; skeptic B `a21a1868`, 175K, 10.4; gather `ad261259`, 284K, 50.3; gate `ab8a8c57`, 116K, 46.9; review `a4d3e026`, 279K, 53.0; commit `aacd46ce`, 106K, 2.5.

### 7. Re-measuring: a build, a suite or a measurement on a code state that another stage ran

By each agent's commands (`runs3.py`):
- **No suite ran twice on one code state.** F ran walk's suite on `70c02a126a` and the onelibrary track on `229aa86b0f`; T walk's suite on `754d937430`; Y the onelibrary track on its code and its skeptic on the fix; B the onelibrary track on `2a30121186`; the gate each track once on the merged code. Each was its section's.
- **The stages:** F and B once each on their final trees, as their sections ask; the gate once each. No skeptic ran a stage: none changed the checker.
- **The gather ran its one-library list twice on the merged code.** The first call left out the compile tests that two run tests need, and failed them, 'Could not load OneLibraryGenericAsString' (`RECORD.md:60`). A malformed call, minutes and few tokens.
- **The specification was built once,** by the gather; the commit stage copied its PDF. **The demos ran once,** at the gather; **the microGPT quick pair once,** at the commit stage.
- **The count stage's seconds were taken beside step 7** (process finding 1): not a repeat, but a timing that F-240 keeps.

### 8. Three events

**No agent ran twice.** The journal holds one `launched` line, 13 `started` lines and 13 `result` lines, each label once. No process stop, container restart, VM restart or usage limit fell in the run: the machine's last start is 16:18:28 UTC (`uptime -s`), 1 h 40 min before the launch.

**No commit other than the batch's fell between the gather's start and the batch's push.** The gather's first record is at 20:00:09 and its first commit, F's `dad1b1c96f`, at 20:03:12; its preconditions held, `git status --porcelain` empty and the base an ancestor of `HEAD`, then `08f132b647` (`RECORD.md:7`). The four commits between the base and that head touch only `explorations/coordinator/`: the boot note at 17:59:05 and climb batch 37's record and its check, the last at 18:34:32. `main`'s reflog from 20:03 to the push holds only the batch's eight commits, with no amend. `origin/main` moved from `08f132b647` to `c1e4e30855` by the commit stage's one atomic push at 21:45:13; the coordinator's next commit is the boot note `e522db64f6` at 21:47:36.

**No agent received text from outside its brief.**
- The first record of each transcript is the harness's '[Workflow harness — computed task]' message, the brief. Each agent but the disk check received one more text message as the user: the skill's text after its own load of the skill (`usertext.py`).
- No marker '<agent-message', 'Another Claude session' or 'sent a message while you were working' stands in any of the 13 transcripts.
- The shared task list's reminders reached every agent but the disk check, each empty (`taskrem.py`).

## Part 1. Conformance

No departure from a decision of the curator's landed. **No finding of this review would change a decision of his.** The near ones, and why each is not one:
- F.worker.3, filed "No default on record": P-173 settles it (Part 4).
- B.skeptic.1, row 1150, filed "No default on record": the specification settles its static rule (finding 2).
- F.worker.2, QQ's rounding, filed as a question: the team's own note calls the form wrong (finding 5).
- The check's question before the launch, judged consequential: his words of 13:08 UTC settle it (finding 6).

### Findings for the record, with no decision of his changed

1. **Row 579 now holds row 1000's cause, which climb batch 37's rung N does not fix.** Rung F rewrote row 579 to add "`round` of a radix-point numeral", with the reason "nor does `RR64`'s api declare the `round` of its body (`.fss:548`)" and the new reproducer `one_library_tests/XXXOneLibraryRoundNumeral.test` (D12). That cause is row 1000's claim: "the one library's `RR64` declares `round(self): ZZ64` once, in its component and not in its api". Climb batch 37's rung N closes row 579 by stating `Integral`'s brackets and `round` in its api (`CLIMB-BATCH-37.md`, rung N, step 2). A radix-point numeral does not reach `Integral`'s `round`, so `round(3.5)` stays refused after that fix, by reading: its applicable declarations stay `QQ`'s and `RR32`'s, as the reproducer's message names them ('QQ->ZZ; RR32->ZZ64'). So N's close of row 579 would leave its reproducer failing. The review's note on row 579 adds `NativeHelperFamilyFloatWalk.fss:251`, an `RR64` variable's `round`, the same cause. Owed before climb batch 37's run 2 (its read on the landed tree, which changes no rung's scope): row 579 rewritten back to `Integral`'s api, and the numeral's and the `RR64` variable's `round` with `XXXOneLibraryRoundNumeral` moved to row 1000 as its reproducer. The other way, rung N stating `RR64`'s `round` too, widens N's scope and states in the api the `ZZ64` result that P-68 replaces by `ZZ` (row 330): the coordinator's choice, not his.
2. **Row 1150's question is settled by the text for the static rule.** "The set of all declarations that are declared or imported (either explicitly or on demand) by a component must satisfy the overloading rules" (`Specification/basic/components/source-code.tex:257-259`). So a program's own `opr XOR(a: Boolean, b: Boolean)` beside the library's breaks the No Duplicates Rule (`Specification/advanced/overloading.tex:548-549`), and both paths should refuse it statically. The code generator's 'malformed overload set not rejected' is the late form of that refusal; walk's component-wins reading (row 237, whose status is `POSITIVE-VERIFIED`) departs. Owed: row 1150 `NEGATIVE-VERIFIED`, citing `source-code.tex`, with an `XXX` test of the refusal; row 237 rewritten as a departure of walk. No POSITIONS or FACTS entry names row 237, and microGPT's files declare none of these operators (`grep -rn 'opr <(\|opr =(\|opr XOR\|opr AND(' explorations/apl/mg explorations/run-c4/src` prints nothing). The APL experiments' rung 3 used the reading (row 237's reproducer); P-10 closed that sub-language.
3. **Row 1151's program has a settled answer.** The team's `g : RR64[3] = [ 0.0 1.0 3.14 ]` (`tests/sequivTest.fss:36`). If an array literal's element is a place that the declared element type fixes, each numeral converts into `RR64`; if not, each takes its default, which for a radix-point numeral is `RR64` (P-173). Either way the literal is an `RR64[3]`, so the checker's refusal at the union of numeral types is a defect. Only a literal at another element type, as `QQ[3]`, turns on the reading that the row calls open. Owed: row 1151 `NEGATIVE-VERIFIED` for the `RR64` case, with an `XXX` test, and the `QQ` case named as the open part.
4. **Items that the record settles reached his list again** (`PLAN.md:816-823`; Part 4 sorts each). Climb batch 35b's process finding 4 and climb batch 36's finding 7 named the same.
5. **QQ's `asRR64` is a defect by the team's own note, not his question.** The team wrote above `Ratio`'s conversion: "The following will be wrong if num is very large but comparable in magnitude to den. Good algorithms for this case exist ... and we ought to support them." (`Library/FortressLibrary.fss:723-726`; at `a874948ac`, `:600-603`). P-172 rounds the same rational once when it is written as a numeral at `RR64`. By reading, for a `QQ` whose numerator and denominator both pass 2^1024, the getter divides two infinities and gives `NaN` (`ZZ`'s getter is `BigInteger.doubleValue`, on `simpleArbitraryPrecisionArith.toDouble`), where the nearest `RR64` is finite. Owed: a row with an `XXX` test; its fix rounds once, as the team's note intends. Off his list.
6. **The check before the launch judged a question consequential that his recorded words settle, and routed it nowhere.** Its way 1 is his word of 13:08 UTC on 2026-11-24 (section 1). It has no queue item and no PLAN line, and needs neither: the landing's one line names it, with section 1's list of the rows that stayed.
7. **The skeptics' work was right:** one defect of the change fixed (Y's report at the throw), one test that the change had weakened repaired (F's `AnyNativesIntrinsicWalk`), one late answer measured (T's row 1041), two rows filed with their programs (1149, 1150), and four citations corrected. Y's skeptic also found and fixed a hang of its own first form before committing it.

### Corrections owed in the record

- **FACTS, false and on the record's list** (`CLIMB-BATCH-36.md`, "For the record-landing workflow", "After run 2"; the gather left them): F-323, F-311, F-151, F-168 and F-109 name the conversion as `asFloat`; F-299, F-308, F-310 and F-313 name its bindings so.
- **FACTS, false and on no list:**
  - F-345: "The numbers chapter gives the coercions, with no `=` pairs and no `asFloat` on a numeral type (`basic-lib/numbers.tex:47-71`)": the chapter now says "no conversion into \EXP{\mathbb{R}64}" (`numbers.tex:70-71`).
  - F-410's detail points to `rung-one-library-run-time-names/REPORT.md`, "What changed and why", whose item 2 gives the worker's constructor form, which the skeptic replaced; the landed form is in its `SKEPTIC.md`, "Finding, and its fix".
- **POSITIONS:** P-165 cites `Specification-1.0-frozen/basic/traits.tex:430` for a getter's unchecked exception; the sentence stands at `:431` (review.2). A correction of ground: the record-landing writes it with its history, and the coordinator names it to him in one line. P-174's "no `asFloat`" stays true and is needless now.
- **The ledger:** rows 1149, 1150 and 1151 filed; 579, 1121 and 1041 rewritten; notes on 579, 1149 and 1095; six rows closed; `ledger.py landing-check` printed 'no finding' at the gather and at the review. Owed: rows 579 and 1000 (finding 1), 1150 and 237 (finding 2), 1151 (finding 3), and a row for QQ's `asRR64` (finding 5).

## Part 2. Did the practice hold

### The practice's measures, the last five runs

(B34 run 2; B35 run 1; B35 run 2; B36 run 1; B36 run 2.) The figures before B36 run 2 are `reviews/batch-36-review.md`'s, Part 2.
- Written: 2.10M; 5.69M; 3.94M; 5.35M; 2.62M.
- The tier: Opus each; B35 run 1's second judge on the merged tree on Fable.
- Launches lost to restarts or the disk: 0 each time.
- Per landed rung: 2.10M; 1.14M; 1.31M; 1.34M; 0.66M.
- First calls: 0.52M, 7 cold; 1.18M, 13 cold; 0.63M, 7 cold; 0.87M, 9 cold; 0.68M, 7 cold.
- Cache refills: 0; 0; 1, 398K; 0; 1, 144K.
- Refusal cycles: 0; 1 rung, 175K; 0; 0; 0.
- Rulings and repairs on the merged tree: 0; 0.99M and a second gate; 0; 0.36M, no second gate; 0.
- Skeptic fix commits (defects of the change): 3 (0); 8 (1), one a trim; 12 (2), no trim; 15 (1), one a trim; 7 (1), no trim.
- Distance: 0 each time.
- Count stage at the gate: about 105 s; about 73 s; about 69 s; about 66 s; about 140 s, beside step 7 on a 2.10 GHz machine.
- Distance stage at the gate: 176 s; 127 s; 130 s; 117 s; 188 s.
- Skill's load: about 16 %; about 19 %; about 15 %; about 15 %; about 18 %.
- Briefing, estimated: 2.3 %; 2.9 %; 1.4 %; 2.2 %; 2.1 %.
- The statement of the expected failure in the call that first runs a test: 1 of 1; 5 of 5; 3 of 3; 4 of 4; 4 of 4.
- microGPT quick pair: 7 of 7 both, each time.
- Rows closed against rows opened: B35 run 1, 8 against 8; B35 run 2, 7 against 10; B36 run 1, 14 against 8; this run 6 against 3.

### Process findings

Numbered for the coordinator, who improves the batch script and the practice from them between batches.

1. **The count stage ran beside step 7, and its seconds went into F-240.** The gate's calls: step 7 started at 21:13:01 and ended about 21:36; the count stage ran 21:13:09 to 21:15:36. The manual orders step 8 after step 7 ("Gate", steps 7 and 8), and a kept timing runs with nothing beside it (`fortress-repo`'s `records.md`, "Timings and citations"). The commit stage wrote about 140 s into F-240, with a note to the coordinator only. Proposed (mine): the gate's brief starts the count stage after step 7 ends; F-240 takes a stage's seconds only from a run with nothing beside it, or says what ran beside it.
2. **A foreground run of a program that hung waited ten minutes.** Skeptic Y ran its first form's program at a 600 s timeout (call 51, 19:28:03); it hung and returned at 19:38:06, and the next call rewrote 144.5K of lapsed cache. Its next call ran under `timeout` and returned rc=124. Proposed (mine): the skill's `session.md` asks every probe program run under `timeout 120` or less, and no foreground call over 240 s.
3. **Rows were filed `CONTESTED` where the case's own answer is settled** (Part 1, findings 2 and 3). Proposed (mine): before `CONTESTED`, the row names the reading on which the case's own answer turns, and the rules that might settle it, `source-code.tex`'s sentence on imported declarations among them.
4. **A rewrite widened a row into another row's cause** (Part 1, finding 1). Proposed (mine): before a `rewrite` widens a claim, `ledger.py find --open` on its new words (here `round` and `api`), and the skeptic checks the rewritten claim against the rows it finds.
5. **Items that the record settles still reach his list,** for the fourth batch running, and routed work (review-routed.1 and .2) went under "listed for his review". Proposed (mine, as before): the gather and the review file under that heading only an item that no entry or word of his settles, naming the entry for each other; routed work goes on the list for the batch after.
6. **A FACTS entry folded from a worker's record points to the form that its skeptic replaced** (F-410). Proposed (mine): where a skeptic's fix replaces a worker's mechanism, the gather points the entry's detail at `SKEPTIC.md`.
7. **The gather ran a run test without its compile test** (section 7). Proposed (mine): the manual's "Gather" says that a one-library run test needs its compile test in the same `junit.sh` call.
8. **Of climb batch 36's process findings:** finding 1 held (the review read and routed all 20 candidates); finding 2 held in part (F ran the compiled suite over the tests it rewrote, and B's new walk test was compiled under the one library by its worker); finding 3 did not arise; finding 4 held (no cycle; the gather wrote its order by file); finding 5 held but for the malformed first call; finding 6 did not hold (finding 5 above); finding 7 held (`batch-measures.py` counts T's `nice` build).
9. **The check before the launch judged consequential what his words settle** (Part 1, finding 6). Proposed (mine): before it calls a question consequential, the check searches the entry's history for his words on it, as the `coordinator` skill asks before any ask.

### Misses, by kind

Numbered on from `batch-36-review.md`'s 1467.

Found before the launch or inside the batch:
- **The record's text wrong or short, caught before the launch:** 1468, the Fable check's nine changes (the counts of `asFloat`'s uses, the go of 29 November, the base and its build, twelve FACTS entries for the record-landing, the prelude's `i.asRR64()` for the skill passage).
- **The plan's words narrower than what landed:** 1469, fork F1's place of the getters (D1); the files beyond the sections (Y's `FException.java` and stub `FortressLibrary.java`; F's and B's lines of the gate's list; F's tests of rows 579 and 1149).
- **A defect of a change, caught before landing:** 1470, Y's report taken at the throw, so that a failing `asString` replaced the thrown exception (Y's skeptic, `546aa43fb2`).
- **A test that the change weakened, caught:** 1471, `AnyNativesIntrinsicWalk`'s computed `RR64` made a numeral (F's skeptic, `c8752ac1ca`).
- **A test's form, caught:** 1472, B's walk test with three comment lines (`b6175fb9cb`).
- **Citations off, caught:** 1473, F's record's `traits.tex:430` (`9d9d2ea409`); B's report's `fixes-36.md:19` and its `.fsi` for `.fss` (`b6175fb9cb`).
- **A defect of the tree found and filed, not the batch's:** 1474, rows 1149 (F's skeptic), 1150 (B's skeptic), 1151 (the review).
- **A measure the worker left undone, taken:** 1475, the late exit out of a `tryatomic` (T's skeptic, `90ed2c78e0`).
- **A worker's account of an untraced error, corrected:** 1476, F's D3 `NoSuchMethodError` is row 1098's `println`, not the getter (F's skeptic).
- **A plan line made stale by the landing, caught:** 1477, E.skeptic.1's entry's test path and default (the gather's gather.1, the review's fix).
- **Step 7's failing candidates, read and routed:** 1478, all 20 (the review).

Found by this review:
- 1479, row 579 holding row 1000's cause, against climb batch 37's rung N (Part 1, finding 1);
- 1480, rows 1150 and 1151 filed `CONTESTED` with a settled answer (findings 2 and 3);
- 1481, items that the record settles on his list (finding 4; Part 4);
- 1482, QQ's `asRR64` left as a question where the team's note calls it wrong (finding 5);
- 1483, the check's question before the launch, settled by his words and routed nowhere (finding 6);
- 1484, the count stage's seconds taken beside step 7 and kept (process finding 1);
- 1485, a ten-minute wait on a hung program (process finding 2);
- 1486, F-345 false on no list, and F-410's pointer to a replaced form (Corrections owed);
- 1487, rows 1149, 1150 and 1151 with no home on a list, and rows 350 and 952 homed only in the triage (Part 4);
- 1488, PLAN's "Next" naming run 2's base as `42d2ea546c` and phase 4 lacking this batch's line (Part 4).

**Against the earlier notes.** 11 misses were found before the launch or inside the batch (1468 to 1478), against climb batch 36's 13 for four rungs. No departure from a decision of his landed, and no finding goes to him as an ask.

## Part 3. For the skill writer

The sentences of `fortress-repo` that the landing makes false or needless, read on `main` at `7084adec1d`; the batch changed no file under `.claude/`, and the skill last changed at `1959157fb4`. The proposed wording is mine; the writer keeps the skill's form. The revival changes are in `compile-ladder/climb-batch-36b/RECORD.md`, "Revival changes, for the skill writer": F's, Y's, B's and T's.

**Needless or false, on the record's list, checked at their lines:**
1. `references/revival-changes.md:93`: "No numeral value exists when a program runs, so a numeral type has no getters, no `asFloat`, no `asString` and no `=` with a number type." No type declares `asFloat` now: the word goes.
2. `references/revival-changes.md:112`: "The one library departs: each declares `asFloat(self): RR64` instead, so write `asFloat(x)` (F-324). Until the switch-over, the compiler's prelude has no `asFloat` (`compiler.md`)." and "write `asFloat(x) = y` for an `RR64` `y`". Rewritten: the one library follows P-165, `x.asRR64`; until the switch-over the prelude declares a method `asRR64()` on `ZZ32` and `NN32` only (`CompilerBuiltin.fsi:268`, `:327`), so there `i.asRR64()`; and `x.asRR64 = y`.
3. `references/revival-changes.md:116`: "convert each `ZZ64` operand with the one library's `asFloat`, as `asFloat(s) / asFloat(n)`". Rewritten: `s.asRR64 / n.asRR64`.
4. `references/library.md:23`: "`ZZ64` converts into `RR64` only explicitly, by `asFloat`." Rewritten: by its getter, `x.asRR64`.
5. `references/compiler.md:144`: "Write `i.asRR64` for a `ZZ32` value `i`. The prelude has no `asFloat`, and no `isInfinite`." Against the prelude `i.asRR64` is refused, 'ZZ32 has no getter called asRR64' (`climb-batch-36-review.md`, "Run 2", rung F): rewritten to `i.asRR64()`, and the clause on `asFloat` goes.
6. `references/compiler.md:50` and `:51`: the bullets on `u.asString` in a generic body (row 1101) and an uncaught exception's placeholder (row 1102). Go; the list's lead-in stays for row 1098 (`:49`).
7. `references/compiler.md:153`: "On the compiled path, against either library, an exception object without value parameters that a helper raises is a second instance of the object ... (ledger row 1103)." Goes: the fix is in `Utility`, shared by both libraries.

**On no list:** none false. `references/compiler.md:156`, on a late exit, stays true: walk's `catch` of `LabelException` takes it, now out of a `tryatomic` too.

**New traps, which by the rule since `403a0e60cb` go to the coordinator, not the skill:** rows 1149, 1150 and 1151.

**Sentences that hold, met by the batch:** `references/tests-writing.md`'s order (section 3); `references/revival-changes.md:93`'s "a numeral type has no getters", which holds with a numeral receiver taking its default (Part 4, F.worker.3).

## Part 4. Routing

The routing check of the manual's "After the landing: the coordinator's routing", step by step.

**Step 1, each decision named in one line:** section 2. **Step 1a, the base build of the landed tree:** not made yet. `/home/user/fortress-base36b` stands at `42d2ea546c`, and 11.14 GiB are free (`df -P /home/user`, 11,676,972 blocks available); climb batch 37's record makes its base build at its own base and removes run 2's first (its "Before the launch", steps 5 and 6).

**Step 2, every open row and item filed.** Each item carries its kind in one line: a question that waits for him, or a default that only informs him.

*Items for him: `PLAN.md:815-823`, "Climb batch 36b, listed for his review". By my sort, none is a question, so the group holds nothing after the routing, and no review-queue item opens.*
- F.worker.1 and F.skeptic.1 (`:816`), the test files' names: a worker's choice (D7); a default that informs him; the landing's one line.
- F.worker.2 and F.skeptic.2 (`:817`), QQ's rounding: a defect by the team's note (Part 1, finding 5); a row for a later library rung.
- F.worker.3 (`:818`), with review.1: P-173 settles it: "`Any`, `Object`, `Number`, an unbounded type parameter and no declared type take the default", and a dotted call's receiver has no declared type. So `(1/256).asRR64` is `QQ`'s getter and `(2.5).asRR64` is `RR64`'s, on both paths (F's skeptic, `NumGet`; `expTest` in step 7's list under `one`). The untraced `NoSuchMethodError` is row 1098's `println`. Off his list; FACTS can state it, with `tests/expTest.fss:22` as its test.
- B.worker.2 with gather.1 (`:819`), the form of the boolean operators: fork B1, within fork E1's form, which climb batch 35b's review judged not consequential; F-411 states it; a default that informs him. E.skeptic.1's entry (`:802`) was built by rung B: word for word into `PLAN-history.md`.
- B.skeptic.1 (`:820`), row 1150: the text settles the static rule (Part 1, finding 2); off his list; the row with the compiled one library's next walls.
- review-routed.1 (`:821`) and review-routed.2 (`:822`): routed work, not questions; onto the list for the batch after.
- review.2 (`:823`), P-165's citation: a correction of ground, the record-landing's; named to him in one line.
- B.worker.1 and B.skeptic.2: held by E.skeptic.3 (`:804`), which stands as filed.
- B.reserved.1: the landing's one line.

*Open rows.*
- With a home: 579, 140 and 905 (climb batch 37's rung N; 579 with finding 1); 1140 (climb batch 36's line in phase 4, which keeps it, since rung Y did not take it); 1041 (item 562); 1120 and E.skeptic.3 (`PLAN.md`, "Climb batch 35b, listed for his review"); 321 (the prelude, P-38); 1098 (item 616).
- Homed only in climb batch 37's triage, classed medium: 350 (`plan-37/triage/slice-4.md:68`) and 952 (`slice-5.md:115`). Owed: a line on a list once climb batch 37 has landed.
- **With no line of their own in `PLAN.md` or `review-queue.md`:** 1149, 1150 (once off his list) and 1151. Owed (the homes are mine): with rows 1137, 1138 and 1140, the compiled one library's next walls, on climb batch 36's line in phase 4; row 1151 beside rows 1131 and 1132, the checker's numerals.
- To file: rows 579 and 1000 split back, 237 rewritten, and a row for QQ's `asRR64` (Part 1).

*Record defaults.* Forks X1, X2, F1, Y1, B1 and T1, none consequential, need no queue item: F-324, F-410, F-411 and F-401 state what F, Y, B and T built, and the batch record keeps the forks.

*Queue items that the landing built or made stale.* Item 617, the type of `FValue.asString` in each set, is built by rung Y (`CLIMB-BATCH-36.md`, "After the landing"). Items 616 and 621 stand.

*PLAN lines that the batch built or made stale.* "Next" (`PLAN.md:13`) says that run 2 "launches ... on the base `42d2ea546c`": it launched on `557de08c7d` and landed. Phase 4 has no line for climb batch 36b, its twentieth batch. The "Runs" line (`:9`) can name the compiled one-library programs that now run: `OneLibraryRunGenericAsString`, `OneLibraryRunHelperRaiseSingleton`, `OneLibraryAsRR64Getter`, and `AsRR64GetterWalk` and `BooleanOplusNandNorMajorityWalk` in step 7's list.

**Step 3, FACTS:** Part 1, "Corrections owed in the record"; the commit stage has written the landed count, the distance and the stages' seconds (F-53, F-240). **Step 4, the skills:** Part 3, through the record-landing workflow. **Step 5:** climb batch 37 launches after that. **Step 6:** this review.

**The manual and the script:** process findings 1 to 7 and 9.

## Part 5. For the batch after

The batch after is climb batch 37, the small defects (`coordinator/CLIMB-BATCH-37.md`). Its record cites lines of `main` at `e444203b2a`, whose original tree is this run's base (`git diff --stat e444203b2a 557de08c7d -- . ':!explorations' ':!docs' ':!.claude'` prints nothing). So this landing's hunks are all that moved its citations. Checked by the landing's hunks (`git diff -U0 557de08c7d c1e4e30855`) and by comparing each cited range's text on both commits (md5sum of `sed -n` of the range):

**Run 1, as its "Before the launch", step 2, names them.**
- **Rung A's sites in `Library/FortressLibrary.fsi` and `.fss`: none moved and none changed.** F's hunks net to zero lines above them, and B's four lines come below them (`.fsi:2795-2798`, `.fss:4925-4928`). Checked: `.fss:3066`, `:3083`, `:3093`, `:3104`, `:3112-3128`, `:2801-2802`, `:2253`, `:2384`, `:2457`, `:2624-2628`, `:2808-2811`, `:4010`, `:4026`, `:4574-4590`; `.fsi:1425`, `:1446`, `:1781`, `:1893`, `:2564-2577`. A's test runs of `tests/PureListQuick.fss` meet one line that F respelled in place (`:164`).
- **K's lines in `Specification/appendices/changes.tex` moved by 22,** since F's entry `revival-asfloat` grew by 22 lines between `:2887` and `:2968`: `:4836-4840` (row 839) is now `:4858-4862`; `:4841-4845` (row 842) is `:4863-4867`; `:5587-5590` (row 1074) is `:5609-5612`; `:5590-5592` (row 1075) is `:5612-5614`. Each text is the same.
- **G's clause moved by 22:** `:6593-6596` (row 366) is now `:6615-6618`.
- **The rows of its rungs that this landing rewrote or closed:** none of run 1's.
- **The gate's comparand:** this run's gate, `compile-ladder/climb-batch-36b/gate/`: 3,770 tests in 64 suites, `CompilerJUTest` 1,849, `OneLibraryJUTest` 62, `OtherCompilerJUTest` 263, `LibraryJUTest` 86, the system shards 909, `SpecDataJUTest` 130, 24 atomic programs in 72 runs, step 7's 286 programs, the count 0 and the distance 0 with `#crash none`, microGPT's pair 7 of 7 each.

**Run 2, as its "Before the launch" names them, after run 1's landing.**
- **W's `interpreter/evaluator/Evaluator.java`: every cited line moved by 3,** after T's three lines at `:229-231`: `forOpExpr`'s postfix case `:960-976` is now `:963-979`, its branch `:971-974` is `:974-977`, the comment's sentence `:963-964` is `:966-967`, the two refusals `:1261` and `:1269` are `:1264` and `:1272`; `collectIds` `:1480-1495` is `:1483-1498`; `getType` `:1497-1515` is `:1500-1518`; `forTypecase` `:1517-1569` is `:1520-1572`, its parts `:1532-1541` and `:1543-1560` are `:1535-1544` and `:1546-1563`. Each text is the same. W keeps out of `forTryAtomicExpr`, as its section says.
- **N's `Library/FortressLibrary.fsi` and `.fss`: no cited line moved.** Checked: `.fss:160-182`, `:187-189`, `:199-200`, `:207-216`, `:752-795`, `:1822-1832`; `.fsi:471-500`, `:766`, `:1071-1080`. One cited range changed its text, as N's section foresees: `strToFloat`'s `:4861-4867`, whose `:4866` now ends in `.asRR64`.
- **N's `Library/QuickCheck.fss:322`: unmoved and unchanged;** F's two lines are `genRR64`'s, at `:371-372`.
- **N's rows:** row 579 is rewritten (Part 1, finding 1), so its close needs the split first; row 140's `strToFloat` dies compiled at row 1149's subscript, which leaves N's walk test alone; row 905: F added one citation of the prelude's api, by declaration, not by line ("the value objects \EXP{\mathbb{Z}32} and \EXP{\mathbb{N}32}", `changes.tex:2902-2903`), so N's grep prints 24 lines where the base printed 23, and N's `:3927` is now `:3949` (its citations up to `:2823` stand).
- **L's and U's lines in `changes.tex`:** L's `:2419-2422` and `:2723-2727` stand; `:5525-5528` is now `:5547-5550`, `:6593-6594` is `:6615-6616`, `:6655` is `:6677`; U's `:5145-5149` is `:5167-5171`. "The rule the rungs keep" cites them.
- **The rows that this landing closed and the record left out:** 1110, 1111 and 1103 (its "Left out", which names rungs T and Y): closed.

**The list for the later batch** (climb batch 36's line in phase 4, `PLAN.md:61`) stands, with this run's rows: 1149, 1150 and 1151 beside the compiled one library's walls, and the row for QQ's `asRR64`.

## What I did not do

- I built nothing and ran no Fortress program, suite, stage or JVM. I changed no code, test, specification text or entry of the record. I wrote this file and its line of `INDEX.md`.
- I read the run's transcripts through scripts and the journal's results. For climb batch 36's landing work and the preparation, I read only the transcripts' labels, times, models and writes, and one first message.
- A workflow's journal holds no times. The run's times are the agents' first and last records, the commits' times and the reflogs.
- These are by reading, not run:
  - that `round(3.5)` stays refused after rung N's `Integral` fix (finding 1);
  - that a `QQ` with both parts past 2^1024 converts to `NaN` (finding 5);
  - that the literal of row 1151 is an `RR64[3]` under either reading (finding 3).
- I did not check each rung's reported runs against its logs; the skeptics and the merged-diff review did, and I cite them. I read the source diffs of the four rungs whole, and of the tests the programs that the decisions and findings name.
- The skill's load is a rough count, not `skill-load.py`'s. The split of the spans by purpose is by each transcript's label and times.

## The steps due before the batch after

1. **The landing's own steps** (`references/batch.md`, "The landing"): the batch's to-dos swept (no reminder held one); each decision named in one line: forks X1, X2, F1, Y1, B1, T1, the workers' decisions of section 2, B.reserved.1, and the check's question before the launch at way 1 by his words of 13:08 UTC.
2. **The record-landing workflow for run 2** (`tools/record-landing/README.md`, with `batch: '36b'`, `base: '557de08c7d8ad1545b3a89a4169417c55df74e22'`, `landing:` `c1e4e3085505fd88dbd7faf26002661ac19ac8c9`), with Part 3's list for the skill writer; FACTS F-323, F-311, F-151, F-168, F-109, F-299, F-308, F-310, F-313 and F-345; F-410's pointer; P-165's citation, which the coordinator then names to him with old and new words; item 617 built; and the fact that a numeral receiver of a getter takes its default.
3. **The record's corrections** (Part 1): rows 579 and 1000 split back, before climb batch 37's run 2; rows 1150 and 237; row 1151; a row for QQ's `asRR64`.
4. **The routing that no list holds yet** (Part 4): the group "Climb batch 36b, listed for his review" emptied, each item with what settles it, into `PLAN-history.md`; E.skeptic.1's entry out; homes for rows 1149, 1150 and 1151; "Next", phase 4's line for this batch and the "Runs" line.
5. **The base build of the landed tree** (the manual's routing, step 1a), as climb batch 37's "Before the launch", steps 5 and 6, give it: at its base, with `/home/user/fortress-base36b` removed first.
6. **Climb batch 37's record read again on this landed tree** (its "Before the launch", step 2; Part 5): K's four ranges and G's clause of `changes.tex` moved by 22 lines; rung A's sites unchanged; the gate's comparand; and for run 2, W's `Evaluator.java` lines by 3, L's, U's and N's lines of `changes.tex`, N's `strToFloat` line and its grep's count, and row 579 after its split. Then the generator's block for `--run 1`, its checks and the splice, the disk and the check-ins, as that record's "Before the launch" gives them.
7. **The script and the manual** (process findings 1 to 7 and 9), before the next launch: the gate's count stage after step 7; probes under `timeout`; the rule for `CONTESTED` and for a widening `rewrite`; his list for questions only; a FACTS pointer to the skeptic's form; the gather's paired one-library tests.

## For the curator

Run 2 of climb batch 36 ran from 17:58 UTC to 21:46 UTC on 29 November. In your time that is 18:58 to 22:46. It is pushed. All four tasks landed. No line of the model program changed. You gave the go at 17:0x UTC that day: "Do have a go for Fable reviews and launching batches. The second batch, second run of the last batch, and the next one that should clear the easy low-hanging fruit bugs." Every decision took the planner's default. None needs your answer. This section is your review of them.

The words that this section uses:
- **Walk** is the interpreter. The **compiled path** checks a program with the **checker** and then writes JVM bytecode with the **code generator**. The **run time** is the Java code that a compiled program runs on.
- The **one library** is the library of the interpreter. The compiled path also has its own small library, the **prelude**, which goes at the switch-over.
- A **task** is one change of the run. The record names it a rung. A **worker** is an agent that does one task. A **skeptic** is a second agent that examines the worker's change and fixes what it finds.
- A **getter** is a method called without parentheses, as `x.asRR64`.
- An **exception** is a value that a program throws, as `IntegerOverflow` when a sum overflows. A **singleton** object is one that exists once, as `IntegerOverflow` itself.
- A **`tryatomic`** block runs as one step or fails. An **`exit`** leaves a `label` block early.
- A **fork** is a design question with more than one way. A **default** is the way that the record chose before the run.
- A **row** is one known defect in the ledger. The **gate** is the full check before a run lands.

**What each task changed.** Each program is shortened from the tests that landed.

- **F. A number becomes a float by `x.asRR64`, as your decision P-165 says.** The library, 32 tests, 18 demos and the specification changed.

      a: ZZ32 = 7
      q: QQ = 1/2
      assert(a.asRR64 SEQV 7.0, "ZZ32 7 converts exactly")
      assert(q.asRR64 SEQV 0.5, "QQ 1/2 converts exactly")

  - Before: walk stopped, 'Cannot find definition for method asRR64 given receiver 7: ZZ32'. The library spelled it `asFloat(a)`.
  - Now: it runs, under walk and compiled with the one library, at all eight number types.
  - The prelude keeps its own form, `a.asRR64()` with parentheses, on two of the eight types, until the switch-over. That follows your decision P-38.

- **Y. Three faults of compiled programs that use the one library.** The run time changed.

      overflowIsTheObject(m: ZZ32): Boolean =
        try
          ignore(m + 1)
          false
        catch e
          IntegerOverflow => e SEQV IntegerOverflow
        end

  - Before: compiled, the caught exception was a copy of `IntegerOverflow`, so this answered `false`. Under walk it answers `true`.
  - Now: `true` on both paths, with either library.
  - Also: a generic function's `u.asString` crashed, and now gives the number's text, as `"<5>"`. An exception that nobody catches was reported as 'Bogus value from FValue.asString()', and is now reported by its own text, as 'Integer Overflow'.

- **B. Three more operators on booleans, and `majority`.** The library changed.

      assert(t OPLUS f, true, "booleans.tex, trait Boolean, opr OPLUS: true OPLUS false")
      assert(f NOR f, true, "booleans.tex, trait Boolean, opr NOR: false NOR false")
      assert(majority(t, f, t), true, "booleans.tex, trait Boolean, majority: two of three true")

  - Before: 'Operator OPLUS is not defined.', under walk and compiled with the one library.
  - Now: they run, with the specification's answers. `⊕` is exclusive or, `⊼` is not-and, `⊽` is not-or, and `majority` is true when two or three of its arguments are.
  - `⊽` follows the trait's rule, not-or. The specification's one sentence that says otherwise still waits for you (item E.skeptic.3).

- **T. Walk's `tryatomic`.** Walk changed.

      var t: ZZ32 = 0
      leave(): () = label done
          tryatomic do
            t := 3
            exit done
          end
        end done

  - Before: walk died, 'exit from nonexistent label block done'. An exception thrown inside reached no `catch` either.
  - Now: the exit reaches its label and `t` is 3. A thrown exception reaches its `catch`, and the block's writes are undone. Both behave as they do out of an `atomic` block.

**The full check.** The first full check passed: 3,770 tests, no failure. The interpreter's suite ran on the compiled path: 286 programs passed by their own checks. 20 more were tried, and none joined; each one's cause is now recorded. The two measures of the checker on the one library stay at 0. The quick microGPT check passed 7 of 7 for both programs.

**The decisions that took the planner's default.** Each one can be undone.
- **F1. Each of the eight number types has the getter `asRR64`, and `asFloat` is gone.** No other way was proposed. The getters stand among each type's other getters, because walk's parser wants getters before methods.
- **Y1. The run time answers `asString` at the one library's string, reports an exception by its own text, and gives a raised singleton itself.** No other way was proposed. The report's text is taken when the report is printed, not when the exception is thrown; the skeptic changed that, so that a throw runs no extra code.
- **B1. The four are top-level declarations beside the library's other boolean operators.** The other way: methods of `Boolean`, as the specification and the prelude write them. Both give the same answer on every valid program.
- **T1. A `tryatomic` lets an exit and an exception leave it as they are, as `atomic` does.** No other way was proposed.
- **X1 and X2. Two runs of one record, and the tasks of the list in its order.** No other way was taken.
- **The rule you added to P-180 on 24 November**, that each task also fixes the other open defects in the files that it edits: this run went as it was written, as your words of that day said ("the current batch that we are in the middle of is by the skill"). The defects that stayed in the code these tasks edited are three, each a middle-sized fix or one that needs a decision. The next batch builds your rule.

**The items on your list.** None is a question for you. The record settles each, and the coordinator takes them off your list:
- Whether `(2.5).asRR64` is valid: your rule P-173 says that a numeral with no declared type takes its default, so it is the float's getter.
- Whether a program may declare its own `XOR` on two booleans beside the library's: the specification says that a component's declarations and its imports form one set of overloads, so two declarations of one signature are a static error.
- How a rational becomes a float: the team's own note calls the present way wrong for large numbers, so it is a defect to fix.
- Three more tell you what landed: test files that keep the name `AsFloat`, the operators' form, and a line number in P-165 that is off by one.
- Two list work for a later batch: three tests to respell, and five programs whose faults need rows.

**One record correction before the next batch.** A defect row (579) now holds a cause that belongs to another row (1000). The next batch would close the first row with a fix that does not cure that cause. The coordinator moves the cause back before that batch's second run.

**What the two paths still do differently.**
- The prelude spells the conversion `x.asRR64()`, on two types only, until the switch-over.
- `majority` runs under walk and the one library, not under the prelude.
- A program's own `XOR` on two booleans runs under walk and crashes the code generator. By the specification both should refuse it.
- `round` of `3.5`, a string's `s[2:]`, and an array `[0.0 1.0 3.14]` of floats run under walk and fail compiled with the one library.
- A `tryatomic` runs only under walk; the compiled path cannot compile it yet.

**Three events.**
- **No agent ran twice.** No restart fell in the run.
- **Nothing else was committed while the run merged its tasks.**
- **No message of yours reached an agent.** You sent none during the run.

**The cost.** The run wrote 2.62M tokens. The estimate was 3.8M, and 4.4M with its reserve. The landing work of the batch before wrote 7.61M. The preparation of this one wrote 27.00M; almost all of it, about 22.7M, was the five-day study of how the record regrew.
