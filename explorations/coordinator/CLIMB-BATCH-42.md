<!-- The record of climb batch 42, one run, batch B0 of the representation program (PLAN, phase 6; `representation-design/00-rungs.md`), for the coordinating session, the curator and the batch's workers: the rung table's K1, the flatten consolidation, loaded to the brim at the curator's word of ~16:4x UTC on 2026-12-15 ("load the next batch to the brim"), with no timing or measurement rung, since the benchmark suite is deferred to a batch of its own at the same word. Six rungs, no two of them editing one declaration and none building on another: K1, tuple spreading as one function and descriptors chosen by role (phase 6); F, the frames fix, the rung table's F1477a, `getCommonSuperClass` answering for the class under construction (R-1477; phase 6); S, the comparisons' meet renamed `SQCAP` everywhere (P-189, R-1473; phase 4); B, the specification's saturating operators in the one library (P-73, R-797; phase 4); M1 and M2, compiled tests moved from the compiler's prelude onto the one library where they pass as written (P-37, F-522; phase 4). -->
<!-- History. Drafted 2026-12-15 from 17:0x UTC by the batch planner, on Opus, in the main tree at `9138d2f6d0`, `main`'s head when the planning began, read only: nothing built, no Fortress program run, no file of the original tree edited. `main`'s code at `9138d2f6d0` equals climb batch 41's landing `b8fccfd90d` (`git diff --stat b8fccfd90d 9138d2f6d0 -- ProjectFortress Library bin build.xml` prints nothing), the tree that probe X, the frames probe and the compiler architecture review read; every line citation of this record is of `9138d2f6d0`. A separate worker landed the compact object headers (`-XX:+UseCompactObjectHeaders` for every Fortress JVM, review-queue item 673 answered) on `main` during the planning, by the coordinator's message of 2026-12-15: `fd49387e8b` (`bin/fortress_jvm_flags`, read by `bin/fortress`, `bin/run` and `build.xml`'s test JVMs, with `JvmFlagsJUTest`), `f859968451` (the harness and stage tools), `eac8e9f7fe` (F-534) and `0640f04f4f` (the queue); they change `bin/` and `build.xml`, so the batch takes a new base build (section 6). The record was committed on `0640f04f4f`. -->
<!-- Corrected 2026-12-15 at the coordinator's message, from the fresh reader's check (`coordinator/climb-batch-42-review.md`, checks 12, 15, 21 to 23, 26 to 30): M2 lists every ledger row and FACTS line that names a moved gap file and gives R-514's new reproducer or none; K1's order-only class difference a reserved point for the judge; the drift check lists flag-passing call lines; S's walk test has no .test; the failing attempt's lines asked of S's and M2's harness fallbacks; the gate's count rule recorded as landed at `62978c980a`; the base build `/home/user/fortress-base42` at `6bd65e9026`, checked out at the base hash before the launch; the onelibrary track's growth noted for the curator. -->
<!-- The go. The curator, ~16:4x UTC on 2026-12-15: the benchmark suite is not planned now and comes later as a batch of its own, and the next batch is loaded to the brim (the boot note, "His direction of ~16:4x UTC 12-15"). His answer to item 673 at ~17:1x UTC the same day, "Just turn it on": compact object headers on from this batch's base. The planner's brief, the coordinator's message of 2026-12-15, argued the composition; this record verifies each piece against the batch rules and gives its reasons where it narrows one (section 2, "What this record changes in the composition, and the pieces not taken"). -->
<!-- Sources: the planner's brief; PLAN, "Where we stand", "The principle for the batches", "The phases" (phase 4, step 4; phase 6); `representation-design/00-rungs.md` (rows K1 and F1477, "The rules that the table keeps", "How each rung is verified", the note on the switch-over's riding rungs); `representation-design/01-table-and-codegen.md`, sections 2.5 and 4.1; `reviews/compiler-architecture-review-2026-12-14.md`, sections 1.2, 3 and 4; `perf-probes/frames-probe/REPORT.md` and `a-current-class.patch`; `perf-probes/switchover-inventory/probe-x/REPORT.md` with its `classes-b8fccfd90d.tsv`, `failures-b8fccfd90d.tsv` and `step7-110-one-b8fccfd90d.tsv`; `perf-probes/switchover-inventory/REPORT.md`, section 2; `process-engineering/pre-launch-inventory-2026-12-15.md`, section 4; `CLIMB-BATCH-41.md`, its form; `climb-batch-workflow.md`; `BOOT.md`; `HELD.md`; `review-queue.md`; `reviews/batch-41-review.md`, sections 7 and 8; POSITIONS P-37, P-58, P-73, P-188, P-189, P-191, P-192; FACTS F-130, F-354, F-378, F-496, F-521, F-522, F-536; ledger rows 343, 348, 661, 701, 747, 797, 1000, 1277, 1299, 1473, 1477, 1482, 1484. -->
<!-- The planner's reads and runs: each row, entry and section by `facts-extract.sh`, and each briefing key of section 1 checked by `facts-extract.sh --check`, one place each; each site by `grep -n` at `9138d2f6d0`; `git apply --check` of the frames probe's `a-current-class.patch` on `main` (it applies); `ledger.py find --open --all --cites` for each file a rung edits; two scratch scripts, one over probe X's classes and the record's and the skills' text for the move's sizes, one over the session's transcripts by message time for the spend's arithmetic (section 9). No composition probe: of the six rungs only F has a written patch, and K1 is unwritten. Not yet read by a fresh reader: the coordinator's step before the launch. -->


# Climb batch 42

## 1. The manifest, rung by rung

The batch's generator writes the manifest from this section. Each rung's `section` is its section 4 heading, word for word without its backticks. The batch is one run, climb batch 42, with the six rungs K1, F, S, B, M1 and M2 in that order. A rung's id is a capital letter, with a digit where the rung table's name or a pair of rungs has one, as climb batch 40b's W1 and W2. No two rungs edit one declaration, method, trait body, operator or test file; S and B edit two library files each, in declarations of their own, and M1 and M2 add files to one folder, each under names of its own (section 4, "The rule the rungs keep, and how they meet"). The expected minutes order the scatter only. REC stands for `doc:explorations/coordinator/CLIMB-BATCH-42.md#`, SPEC for `doc:Specification/`, and SRC for `code:ProjectFortress/src/com/sun/fortress/`. A briefing key marked (check) is also in the rung's `checks` list, which its skeptic, a judge and a repair round read. Every key outside REC was checked with `facts-extract.sh --check` on `9138d2f6d0`, each matching one place; REC's on this record as committed.

| id | slug | title | phase | expected minutes |
|---|---|---|---|---|
| K1 | `rung-compiled-flatten-one-function` | Tuple spreading as one function, and descriptors chosen by role | 6 | 360 |
| F | `rung-compiled-frames-current-class` | The frames fix: a join with the class under construction answered from its own header | 6 | 180 |
| S | `rung-library-sqcap-rename` | The comparisons' meet renamed SQCAP everywhere | 4 | 180 |
| B | `rung-library-saturating-operators` | The specification's saturating operators in the one library | 4 | 220 |
| M1 | `rung-tests-move-compiler` | The compiler track's plain tests that pass on the one library, moved onto it | 4 | 200 |
| M2 | `rung-tests-move-other` | The other corpora's tests, four real gaps and step 7's list, moved onto the one library | 4 | 200 |

Fields common to the six rungs:

- **path:** `/home/user/fortress-<slug without its rung- prefix>`, as `/home/user/fortress-compiled-flatten-one-function`; **branch:** `wip/<slug>`.
- **phase:** the column above, a field of its own in each manifest entry: the phase that the rung counts to, of `0` to `6`, `2b` and `process`, by the forward rule of `coordinator/BOOT.md`, "Owed still": each new batch's manifest classifies every rung by phase, and the record-landing workflow appends the landed rungs to `process-engineering/record-growth/rungs.csv` (section 6, "For the record-landing workflow"). K1 and F count to phase 6, microGPT fast, as rungs of the representation program; S, B, M1 and M2 to phase 4, the switch-over's letter, riding as filler (PLAN, phase 4, step 4).
- **writes state:** none: no rung changes how a program reads or writes mutable state.
- **joins the gate:** none: every new or moved test is in a gated folder, and F's JUnit test is a suite of its own in `testFast`'s misc track, as climb batch 41's `OpenedSizeTableJUTest` was. **expected moves:** none: no program leaves step 7's list; M2 changes the library column of 107 of its lines, which keeps each on the list.
- **lands only with:** none. Every rung lands on its own: each rung's tests pass on its own tree, and they meet on the merged tree (section 4, "The rule the rungs keep, and how they meet").
- **its test is the stage:** no. **the stages:** S and B run the count stage and the distance stage once on their final trees, as a step of their sections, with no checker timing, since neither changes the checker; K1, F, M1 and M2 run neither and list their files (`STAGE_BLIND`): K1 and F edit the code generator and the class loader, M1 and M2 test files and one list under `explorations/`. K1 edits `CodeGen.java`, which the distance stage's shadow anchors by text (`STAGE_ANCHORED`; `explorations/coordinator/tools/distance/shadow-patch.py:173-260`), so its section says what it leaves untouched there.
- **expected checker count:** none declared; the count stays 0 and the distance 0 with `#crash none`, as the last landed gate leaves them (F-53), unless S's or B's declarations show a site, which is reported, never red. **expected checker crash:** none.

### K1
- **slug:** `rung-compiled-flatten-one-function`
- **worktree:** `/home/user/fortress-compiled-flatten-one-function`
- **phase:** 6
- **section:** `K1. Tuple spreading as one function, and descriptors chosen by role: the six implementations of today's flatten made one run-time function, the call lines that choose a descriptor's form by flags given roles, jvmMethodDesc folded into jvmTypeDesc, proved byte for byte (the rung table's K1)`
- **blurb:** the first consolidation of the representation program: today a parameter of a declared tuple type travels as its elements (F-378), a decision written in six places of the code generator and the class loader and chosen at about 110 call lines by boolean flags; the representation rungs extend it to value types and would add a seventh copy. K1 makes the six one string-level function in a run-time class that the loader can load, and the call lines name a role in place of flags. It changes no behaviour, so it has no test first: its proof is the byte oracle across two builds, zero class files differing, R-1484's four RangeInternals classes excluded, and the suites. No timing.
- **points to report:**
  - The new function as made: its class, its file, its signature, its roles, and the run-time core's rule kept (no class of the checker or of `nodes` reached).
  - Each of the six places and the factory's spread, by file and member, before and after; each call line by role, counted before and after (by a grep of the call shapes).
  - The fold of `jvmMethodDesc` into `jvmTypeDesc`: each answer that the fold would change, and the role that keeps it.
  - The byte oracle's lines, base build against your tree: jars and entries compared, the path replacement used, the differing count, the four excluded classes, the `Fail over` lists, the stamped classes, each program's PASS, and the negative control.
  - Each class file that differed at any point, the ladder's step that explained it, and what you did.
  - The drift check's places (section 3, "The drift check, for the skeptics of K1 and F").
  - The text of `CodeGen.java` that the distance stage anchors, untouched, or the stage's run if an edit reached it.
  - Each open row that cites a file you edited, and why it stays (P-180; fork X3).
  - The files you edited, for STAGE_BLIND; a file edited beyond those named.
- **briefing** (18 keys, 11 checks):
  - P-192 (check): one table of representations, triggered by representation, never by a name; the flatten is the table's function.
  - P-191: decisions A and B as one mechanism, which the consolidation rungs prepare.
  - F-378 (check): today's tuple spreading, the behaviour that the rung keeps.
  - F-354 (check): two cold compiles give the same class files; R-1484's exception; no run has yet compared two builds.
  - F-521: the seven verifier fall-backs, whose Fail over list the oracle compares.
  - ledger:1484 (check): the four RangeInternals classes that every one-library byte check excludes.
  - `doc:explorations/representation-design/00-rungs.md#How each rung is verified` (check): the byte oracle and the suites as the proof, no test first, and the exclusion.
  - `doc:explorations/reviews/compiler-architecture-review-2026-12-14.md#1.2 A method's descriptor, and today's flatten (tuple spreading): 6 implementations, ~107 choosing call sites` (check): the six places and the call lines.
  - `doc:explorations/reviews/compiler-architecture-review-2026-12-14.md#3.1 The definition` (check): the oracle's steps, the comparator and the ladder for a difference.
  - `doc:explorations/reviews/compiler-architecture-review-2026-12-14.md#4.1 Needed: they block or de-risk named representation rungs`: K1's content, roles and placement.
  - `doc:explorations/representation-design/01-table-and-codegen.md#4.1 Entries, and the flatten function`: the flatten that the new function becomes.
  - `doc:explorations/representation-design/01-table-and-codegen.md#2.5 Where the table lives, and who reads it`: the run-time core's rule, no class of the checker.
  - `doc:explorations/perf-probes/frames-probe/REPORT.md#Commands` (check): a comparison of two trees' jars replaces the trees' paths first.
  - SRC `compiler/NamingCzar.java#    public static String jvmMethodDesc(com.sun.fortress.nodes.Type type,`: the clone that folds into jvmTypeDesc.
  - SRC `runtimeSystem/InstantiationMap.java#    public String getFieldDesc(String s, boolean flattening_tuples) {`: the loader's flag, one of the six places.
  - REC `The curator's principles this batch carries` (check): consolidate before complicating, and a pure consolidation proved without a test first.
  - REC `The drift check, for the skeptics of K1 and F` (check): the decision sites that the skeptic names.
  - REC `Forks the batch takes` (check): the defaults you build.

### F
- **slug:** `rung-compiled-frames-current-class`
- **worktree:** `/home/user/fortress-compiled-frames-current-class`
- **phase:** 6
- **section:** `F. The frames fix: a join with the class under construction answered from that class's own header, so that the seven verifier fall-backs go, at class-file version 50 (the rung table's F1477, its first rung F1477a; R-1477)`
- **blurb:** the class writer answers java/lang/Object for any join with the class it is writing, since ASM cannot load that class, so seven of the one library's number classes carry stack-map frames that the JVM's type-checking verifier refuses; at class-file version 50 they load through the old verifier's fall-back, and at 51 they die (R-1477, F-521). The frames probe's 78-line patch of ManglingClassWriter.java records the class at visit and answers by ASM's rule by name: the fall-backs go to zero and exactly 8 compiled classes change (F-536). Test first, the patch, the byte oracle with those 8 expected and the stamped count 887 against 894, R-1484's four RangeInternals classes excluded, the tracks. The version stays 50: its raise is the curator's.
- **points to report:**
  - The fix as made, by file and member, against the probe's patch.
  - The test, failing on the base with its expected failure echoed, and passing after.
  - The fall-backs: the Fail over lines of both CC64 programs before and after.
  - The byte oracle's lines: the 8 classes that differ, every other class equal, the stamped count of each program before and after and the seven stamped names that go, the four excluded classes, the negative control.
  - The tracks' results at version 50.
  - The drift check's places (section 3, "The drift check, for the skeptics of K1 and F").
  - Each open row that cites ManglingClassWriter.java, and why it stays (P-180; fork X3).
  - The files you edited, for STAGE_BLIND; a file edited beyond those named.
- **briefing** (12 keys, 9 checks):
  - ledger:1477 (check): the gap that the rung closes, the frames that record Object at a join.
  - F-521 (check): the seven classes, version 50, the fall-back, the version constant.
  - F-536 (check): the probe's measure of the patch: zero fall-backs, 8 classes, 887 stamped.
  - F-354: the oracle's ground, and the stamped count that changes from 894 to 887.
  - ledger:1484 (check): the four RangeInternals classes that the byte check excludes.
  - `doc:explorations/perf-probes/frames-probe/REPORT.md#3.4 What else changed: 8 classes, and 7 stamped classes fewer` (check): what the oracle expects.
  - `doc:explorations/perf-probes/frames-probe/REPORT.md#6. Rung F1477, sized` (check): F1477a's test and measure, and F1477b, which this batch does not take.
  - `doc:explorations/perf-probes/frames-probe/REPORT.md#3.5 The patch alone`: the patch alone through the tracks, at 51.
  - `doc:explorations/perf-probes/frames-probe/REPORT.md#Commands`: the cold compile, the comparison across two trees, the verification log.
  - SRC `compiler/codegen/ManglingClassWriter.java#        protected String getCommonSuperClass(String type1, String type2) {` (check): the site.
  - REC `The drift check, for the skeptics of K1 and F` (check): the decision sites that the skeptic names.
  - REC `Forks the batch takes` (check): the defaults you build.

### S
- **slug:** `rung-library-sqcap-rename`
- **worktree:** `/home/user/fortress-library-sqcap-rename`
- **phase:** 4
- **section:** `S. The comparisons' meet renamed SQCAP everywhere, so that the team's ComparisonTest1 runs on the one library as written (P-189; R-1473)`
- **blurb:** the curator's P-189: the operator that combines two comparisons axis by axis, which the one library spells SYMMETRIC_PARTIAL (2007) and the compiler's prelude SQCAP (2011), declaration for declaration the same, is renamed SQCAP everywhere: 42 lines in six files, the one library's api and component, RangeInternals' thirteen lines, the team's copy in compiler_tests/Compiled17ee and the team's dead 2010 api. Then the team's library_tests/ComparisonTest1, whose 16 asserts write SQCAP between comparisons, compiles and runs on the one library as written, and R-1473's expected failure is promoted. P-188's half, INVERSE renamed CONVERSE, landed with climb batch 41. The count stage and the distance stage once.
- **points to report:**
  - Each line renamed, by file, the team's lines among them, before and after.
  - The tests, failing on the base with their expected failures echoed, and passing after; the promoted test by its old and its new name.
  - ComparisonTest1 compiled and run on the one library: the form of its gated run, and its verdict.
  - The walk programs that name SQCAP, before and after.
  - The count's and the distance's tables after your change, against the last landed gate's.
  - Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).
  - Each sentence of the specification that your change makes false, before and after.
- **briefing** (9 keys, 6 checks):
  - P-189 (check): the meet named SQCAP, SYMMETRIC_PARTIAL renamed everywhere, and ComparisonTest1 then running as written.
  - P-188: the flip's rename, the precedent, landed by climb batch 41's rung P.
  - ledger:1473 (check): the row that closes, with its expected failure.
  - `code:Library/FortressLibrary.fsi#    opr SYMMETRIC_PARTIAL(self, other:Comparison): Comparison` (check): the first of the names, in the api.
  - `code:Library/FortressLibrary.fss#    opr SYMMETRIC_PARTIAL(self, other:Comparison): Comparison = Unordered`: the first of the bodies.
  - `code:ProjectFortress/library_tests/ComparisonTest1.fss#component ComparisonTest1` (check): the team's test that then runs on the one library.
  - `code:ProjectFortress/tests/XXXComparisonSqcapWalk.fss#(* SQCAP combines two comparisons by the product order, the team's later name for SYMMETRIC_PARTIAL, as the compiler's prelude states its rule. *)` (check): the expected failure that you promote.
  - P-37: the prelude's text stays; the rename does not touch it.
  - REC `Forks the batch takes` (check): the defaults you build.

### B
- **slug:** `rung-library-saturating-operators`
- **worktree:** `/home/user/fortress-library-saturating-operators`
- **phase:** 4
- **section:** `B. The specification's saturating operators in the one library: BOXPLUS, BOXMINUS, BOXDOT and BOXTIMES over the existing saturating helpers, on both paths, test first (P-73; R-797)`
- **blurb:** the curator's P-73: the specification gives saturating addition, subtraction and multiplication on the fixed-size integers, which stop at the type's bounds instead of overflowing, as BOXPLUS, BOXMINUS, BOXDOT and BOXTIMES; the one library declares none of them (R-797), while nativeHelpers holds a saturating helper for each operation of ZZ32, ZZ64, NN32 and NN64. Each operator is declared beside its wrapping sibling, the library's own form for DOTPLUS and its kin (F-130), each a builtinPrimitive binding of its helper (P-58), and on ZZ as the plain operation, as the specification declares it there. A walk test and a compiled one-library test first. It lands before any rung respells R-348's test lines; none is in this batch. The count stage and the distance stage once.
- **points to report:**
  - The declarations as made, in the api and the components, with each binding's helper.
  - Each test, failing on the base with its expected failure echoed, and passing after, on each path.
  - Library/Pairs.fss's own BOXPLUS on its run ranges beside the new declarations: its walk test before and after.
  - The count's and the distance's tables after your change, against the last landed gate's.
  - Each binding that the compiled path could not rewrite or that walk refused at load, as a reserved point.
  - Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).
  - Each sentence of the specification that your change makes false, before and after.
- **briefing** (12 keys, 9 checks):
  - P-73 (check): the saturating operators into the one library over the existing helpers, before R-348's lines are respelled.
  - P-58 (check): every native binding a builtinPrimitive call naming a static helper.
  - ledger:797 (check): the gap that closes.
  - ledger:348: the prelude's reversed spellings, whose test lines a later rung respells to yours.
  - F-130 (check): the wrapping operators, the library's precedent.
  - SPEC `basic/operators/opr-overview.tex#Addition and Subtraction Operators` (check): saturating addition and subtraction on fixed-size integers.
  - SPEC `basic/operators/opr-overview.tex#Multiplication, Division, Modulo, and Remainder Operators` (check): saturating multiplication, BOXDOT or BOXTIMES.
  - `code:Library/FortressLibrary.fsi#    abstract opr DOTPLUS(self,b:I):I`: the wrapping operators' abstract declarations on Integral.
  - `code:Library/FortressLibrary.fss#    opr DOTPLUS(self,b:ZZ32):ZZ32 =` (check): a wrapping binding, the form of yours.
  - `code:ProjectFortress/LibraryBuiltin/FortressBuiltin.fss#    opr DOTPLUS(self,b:NN32):NN32 =`: NN32's binding, in the builtin component.
  - SRC `nativeHelpers/simpleIntArith.java#    public static int intSaturatingAdd(int a, int b) {` (check): the saturating helpers.
  - REC `Forks the batch takes` (check): the defaults you build.

### M1
- **slug:** `rung-tests-move-compiler`
- **worktree:** `/home/user/fortress-tests-move-compiler`
- **phase:** 4
- **section:** `M1. The compiler track's plain tests that pass on the one library as written, moved onto it: about two hundred of compiler_tests, by the move's rule (P-37; F-522)`
- **blurb:** the switch-over's tests' move, riding as filler at the curator's agreement: probe X ran the compiler prelude's tracks against the one library, and outside one cascade 2,225 of their 2,463 JUnit tests pass as written (F-522). M1 moves the plain tests of compiler_tests that pass as written, by the move's rule (section 3), into one_library_tests, where the onelibrary track runs them against the one library: a script's list, the tests run there before and after, git mv, the STATIC_TESTS_DIR keys rewritten, no program line changed, the tracks' summed JUnit count kept. The rule keeps out every test that a rung of this batch touches or names an operator they change, every test of the gate's atomic lists, every test whose file a line of the record or the skills names, and every expected failure. About 200 .test files by the planner's count.
- **points to report:**
  - The list: its count, and the count that each of the rule's exclusions removed.
  - The listed tests under the one library at their old place, before the move: the run's lines, and each test that failed and was dropped.
  - The moved tests in their new place: the run's lines.
  - Each helper component or api moved, and each test that stayed because a helper of its is shared with a test that stays.
  - The JUnit counts of the compiler, othercompiler, library and onelibrary tracks before and after, and their sum.
  - The grep that shows no moved test reads the prelude.
  - The files you moved, for STAGE_BLIND.
- **briefing** (9 keys, 7 checks):
  - P-37 (check): one library becomes the library that the compiler checks, the prelude deleted, its tests kept.
  - F-522 (check): the prelude's tracks under the one library, the cascade and the classes.
  - F-496: the sample before it, 38 of 40 passing as written.
  - ledger:1299 (check): the cascade: a test that reads the prelude fails every later link of its JVM.
  - `doc:explorations/perf-probes/switchover-inventory/probe-x/REPORT.md#1.4 The classes` (check): how a failing program was classed, and the tsv files.
  - `doc:explorations/perf-probes/switchover-inventory/probe-x/REPORT.md#3. The move, sized`: the move's parts and sizes.
  - `doc:explorations/perf-probes/switchover-inventory/probe-x/REPORT.md#Rules for the skills` (check): running the tests under the one library, and the cascade's rule.
  - REC `The move's rule, for M1 and M2` (check): what moves, where, and how it is proved.
  - REC `Forks the batch takes` (check): the defaults you build.

### M2
- **slug:** `rung-tests-move-other`
- **worktree:** `/home/user/fortress-tests-move-other`
- **phase:** 4
- **section:** `M2. The other compiled corpora's tests, the four real gaps of the tracks as expected failures, and step 7's list, moved onto the one library (P-37; F-522)`
- **blurb:** the rest of the tests' move that is mechanical now: other_compiler_tests and library_tests by the move's rule, about 30 .test files; the four real gaps of the tracks (R-343, R-1000, R-661, R-701) moved as expected failures under the one library, probe X's confirmed default; the library column of the 107 programs of step 7's list that pass under the one library as written turned from prelude to one, the list's own rule; and step 7's three real gaps (R-1277, R-747, R-1482) given one-library expected failures where the harness can name their programs in place. The rows' reproducers and notes follow the moved tests.
- **points to report:**
  - The list of each corpus: its count, and the count that each of the rule's exclusions removed.
  - The listed tests under the one library before and after the move: the runs' lines, and each test dropped.
  - Each of the four gaps: its old and its new name, its keys before and after, and its expected failure echoed and seen.
  - Step 7's 107 lines turned, and the driver's run of them under the one library.
  - Step 7's three: each one-library expected failure as made, or why the harness could not name the program in place.
  - Each row's whole new line or note, as record.md gives it.
  - The JUnit counts of the four compiled tracks before and after, and their sum.
  - The files you moved or edited, for STAGE_BLIND.
- **briefing** (16 keys, 10 checks):
  - P-37 (check): one library becomes the library that the compiler checks, the prelude deleted, its tests kept.
  - F-522 (check): the prelude's tracks and step 7's 110 under the one library.
  - ledger:1299: the cascade: a test that reads the prelude fails every later link of its JVM.
  - ledger:343 (check): ExportVarRungX's gap, an exported variable beside the library's shared.
  - ledger:1000 (check): RR64FunctionsRungF's gap, round of an RR64.
  - ledger:661 (check): XXXStridedRangeRungT's gap, a strided range with no generator.
  - ledger:701 (check): XXXVarargsContractUse's gap, a function with a contract.
  - ledger:1277: FixedWidthOverflowRungB's gap in step 7.
  - ledger:747: emptyLoop's gap in step 7.
  - ledger:1482: GenericMethodOverloadSetWalk's gap in step 7.
  - `doc:explorations/perf-probes/switchover-inventory/probe-x/REPORT.md#1.3 Step 7's 110` (check): the list's 110 prelude-only programs under the one library, 107 passing.
  - `doc:explorations/perf-probes/switchover-inventory/probe-x/REPORT.md#(e) Real gaps of the one library: 4 programs in the tracks, 3 in step 7` (check): the seven gaps and their failures.
  - `doc:explorations/perf-probes/switchover-inventory/probe-x/REPORT.md#(a) The prelude's spellings: 67 programs`: the tests that do not move as written, and why.
  - `doc:explorations/perf-probes/switchover-inventory/probe-x/REPORT.md#Rules for the skills`: running the tests under the one library.
  - REC `The move's rule, for M1 and M2` (check): what moves, where, and how it is proved.
  - REC `Forks the batch takes` (check): the defaults you build.

## 2. For the curator

### The words this record uses

- **Walk** is the interpreter. The **compiled path** first checks a program's types with the **checker**, then writes JVM class files with the **code generator**; the **run time** runs them, and its **class loader** makes, while the program runs, one class for each instance of a generic declaration, such as `Box[\RR64\]`: these are the **stamped classes**.
- The **one library** is the interpreter's library. The **prelude** is the compiler's own small library, which the compiled tests still use. At the **switch-over** the compiled path moves onto the one library for good and the prelude is deleted, its tests kept (P-37). Its remaining steps ride the representation batches as **filler**, by your "Agreed." of 10:16 UTC on 14 December.
- A **descriptor** is the JVM's spelling of a method's parameter and result types. Today a parameter whose declared type is a tuple travels as the tuple's elements, one JVM parameter each (F-378): the record calls this **tuple spreading**, and the representation design calls its general form, for every value type, the **flatten**.
- A **consolidation** makes the several copies of one decision in the compiler one place, and changes no behaviour (your principle, quoted in section 3). The **byte oracle** is its proof: the batch's base build and the rung's tree each compile the prelude, the one library, the two `CC64` stress programs and microGPT's three quick checks into empty caches, run them, and every class file is compared entry by entry; zero differing class files is the verdict. Four classes of the one library's `RangeInternals` are left out of every such comparison, since two cold compiles of the one library by one build can already write them two ways (R-1484; item 672's default, below).
- **Stack-map frames** are type notes that a class file carries for the JVM's **verifier**, which checks each class as it loads. Where a class's notes are wrong, a JVM at **class-file version 50**, the version the compiler writes, falls back to an older verifier that works the types out itself (the **fall-back**); from version 51 on there is no fall-back, and the class does not load. Version 51 and above are needed for later steps such as `invokedynamic`.
- **Saturating** arithmetic stops at the type's largest or smallest value instead of overflowing: in `ZZ32`, the largest value ⊞ 1 is the largest value. **Wrapping** arithmetic goes round: the largest value ∔ 1 is the smallest. The specification spells them ⊞ (`BOXPLUS`), ⊟, ⊡ and ⊠, and ∔ (`DOTPLUS`), ∸ and ⨰.
- The **meet** of two comparisons combines them axis by axis: `LessThan ⊓ EqualTo` is `LessThan`, `LessThan ⊓ GreaterThan` is `Unordered`. Its name is `SQCAP` (⊓) by your P-189.
- A **rung** is one piece of work, built by one worker and checked by a second, the **skeptic**. A **run** is one launch of the batch workflow; this batch is one run. The **gate** is the full test pass on the merged tree before the run lands. A **row** is one known defect in the gap ledger. An **expected failure** is a test named `XXX...` that passes while its defect stands.
- The **tracks** are the parts of the fast suite that run side by side: the **compiler track** compiles the compiled tests against the prelude, the **onelibrary track** against the one library. **Step 7's list** is the gate's list of walk test programs that the gate also compiles and runs, each under the library named beside it.
- A **fork** is a choice that the batch makes; its **default** is the way it builds unless you say otherwise.

### The go

Your word of ~16:4x UTC on 15 December: the benchmark suite is not planned now, it comes later as a batch of its own after probes and prototypes, and the next batch is loaded to the brim. So no rung of this batch takes a timing: every rung proves itself by its tests, the byte oracle where it applies, and the suites. Your answer of ~17:1x UTC to the compact object headers, "Just turn it on", landed during this planning (`fd49387e8b`): every Fortress JVM runs with the flag from this batch's base on.

### The target, and how it moves toward PLAN's next result

PLAN's next result is the first batch of phase 6's representation program, batch B0, its rung K1 (PLAN, "Where we stand", "Next"). The program's goal is your P-192: a program's value type, such as `CC64`, runs as the built-in number types run, by one table of representations that the code generator and the class loader both read. Every later rung of it extends the flatten to value types: rung C1 (the table) builds on K1, and C2a, C2b, C4 and L3a extend K1's function. Without K1 they would add a seventh copy of a decision that today stands in six. So K1 lands first and alone among the compiler's representation rungs, and opens batch B1.

Beside it, the brim: F removes the seven verifier fall-backs, so that the class-file version can rise when you decide it (a precondition of `invokedynamic` and of any Valhalla step); S and B carry two of your decisions on the one library (P-189, P-73); M1 and M2 begin the compiled tests' move onto the one library, the switch-over's letter. None of them changes microGPT's lines, and none changes its speed by design: K1 changes no byte; F changes only the type notes of eight classes; the filler changes library text and tests.

### Where things stand

- microGPT's three programs compile against the one library and pass their quick checks, 7 of 7 each, since climb batch 41's landing (F-491). The steady compiled training step takes 10.81 ms for C4 and 10.05 ms for C5 at one thread, about 96 and 89 times the pure-Java step (F-508). Those figures were taken with the compact headers off; every timing on record was. Baselines are taken again in the benchmark suite's batch, not here.
- The compiler's prelude has 2,463 compiled JUnit tests; probe X ran them against the one library: outside one cascade (R-1299), 2,225 pass as written (F-522).

### The six rungs

Each in plain words; the rung's full brief is its section 4.

**K1. Tuple spreading as one function.** Today the decision whether a tuple-typed parameter travels as its elements is written in six places: three in the code generator (the descriptor functions, the bridges between the two forms, the dispatch method) and three in the class loader (its stamping, its translation of descriptors, and a closure field's two forms), and it is chosen at about 110 call lines by true-or-false flags. K1 writes one function, in a run-time class that the class loader can load, and makes the six places call it; each call line then names what it is computing, a role (a declaration's parameters, a result, a local, a field, a cast target, an interface position), not a pattern of flags. Today's exceptions become roles too. It has no test written first: a test of the new function would fail only because the function does not exist yet, which detects nothing (your word of 2026-12-16). The change comes first; then the byte oracle across two builds, zero class files differing, R-1484's four classes left out; then the suites. The oracle and the suites are its proof. A test of the function comes with the later rung that extends it to value types, which changes behaviour. It changes nothing that a program does. Sized 1.5 rungs and marked soft: the largest of the six.

**F. The frames fix.** When the compiler writes a class, it asks, at each place where two types meet in the code, for their common supertype. Where one of them is the class being written, the question cannot be answered by loading it, and today's answer is `java/lang/Object`; seven of the one library's number classes (`ZZ32`, `RR64` and five more) so carry type notes that the JVM's verifier refuses, and they load only through the fall-back (R-1477). The frames probe wrote a 78-line fix of one class that answers such a question from the class's own header, and measured it: the fall-backs go to zero, exactly eight compiled classes change, and the class loader stamps 887 classes for the stored `CC64` program instead of 894, since the old verifier no longer loads seven of its own (F-536). F lands that fix with a test written first and the byte oracle expecting exactly those eight, R-1484's four left out. It keeps version 50: the raise, and how wide, is yours (items 670 and 671, below).

**S. The meet renamed `SQCAP`.** Your P-189: the one library's `SYMMETRIC_PARTIAL` (2007) is the prelude's `SQCAP` (2011), declaration for declaration, and is renamed everywhere: 42 lines in six files, the team's lines among them. Then the team's `library_tests/ComparisonTest1`, whose 16 asserts write `SQCAP`, compiles and runs on the one library as written, and the expected failure that climb batch 41 filed for it (R-1473) becomes a passing test. The other half of your rename pair, `INVERSE` to `CONVERSE` (P-188), landed with climb batch 41.

**B. The saturating operators.** Your P-73: the one library declares the specification's saturating ⊞, ⊟, ⊡ and ⊠ on the fixed-size integers, over the saturating helpers that the compiled path's Java already has, each in the library's own binding form (P-58), beside its wrapping sibling; on `ZZ`, which never overflows, each is the plain operation, as the specification declares it. A walk test and a compiled test first, on both paths. It must land before any rung respells the prelude's test lines that assert saturation with the prelude's reversed spellings (R-348); this batch respells none.

**M1. The compiler track's plain tests moved.** The compiled tests that pass against the one library as written are moved from the prelude's corpus into the one library's (`one_library_tests/`), file for file, no line of a program changed, so that from this batch on they guard the one library: about 200 of `compiler_tests/`' 1,202 test files by the planner's count. The move takes only what is truly mechanical (the rule, section 3): no test that this batch's other rungs touch, none that names an operator they change, none the gate's concurrency runs name, none whose file a line of the record or the skills names, and no expected failure.

**M2. The rest of the mechanical move.** The same for the team's two smaller corpora, about 30 test files; the four real gaps of the one library that the prelude's tracks show (R-343, R-1000, R-661, R-701), each moved as an expected failure, probe X's default that you confirmed; and step 7's list, where 107 of the 110 programs listed under the prelude pass under the one library as written: their line changes to the one library, the list's own rule. Step 7's three real gaps get one-library expected failures where the harness can name their programs.

### What this record changes in the composition, and the pieces not taken

The batch rules (PLAN, "The principle for the batches"): two rungs of one batch may not change one declaration, and a rung cannot build on another rung of its own batch, since every rung branches from the batch's base. Each piece was checked against both.

- **K1, taken whole,** as the rung table's row gives it.
- **F, taken,** though the rung table placed F1477 in batch B2 and kept B0 to K1 alone "so that B0's oracle is clean". Those placements were the coordinator's determinations of 14 December, not your decisions, and your brim word of 15 December reopens them. The batch rules hold: F changes one class, `ManglingClassWriter.java`, which none of K1's six places is in and which calls none of the descriptor functions that K1 gives roles (a grep finds none); and F builds on nothing. B0's oracle stays clean in the sense that mattered: each rung's oracle runs on its own branch against the base, so K1's compares K1 alone. F lands under every answer to items 670 and 671: it loads no class that today's code does not load (it loads one fewer), so it takes no side of whether the frames model may load classes; the no-load registry, if you want it, comes after it as more rungs.
- **S, taken,** brought forward from batch B1, where PLAN placed it. It edits library text and tests; it shares no file with K1 or F, and no declaration with B.
- **B, taken.** It shares two files with S (`Library/FortressLibrary.fsi` and `.fss`) and no declaration: S edits the comparison types, B the integer types and their trait.
- **The test moves, taken as two rungs, narrowed by the rules.** A moved test that names an operator that S or B changes would need their result on the merged tree, so the rule keeps such tests out; the prelude's tests with R-348's reversed spellings wait for B to land first; the four harvest tests wait for your answers to items 663, 664 and 666; the 24 programs that the gate's concurrency runs name stay where the gate finds them.
- **Not taken, each with its reason:**
  - `INVERSE` renamed `CONVERSE`: done, by climb batch 41's rung P (`git grep -w INVERSE` outside the compiler's sources prints nothing).
  - The moved expected failures beyond the four gaps (about 300 in `compiler_tests/` that the rule would admit): an expected failure moved as written can pass for a different reason under the one library, so each needs its failure read against its row, which is not mechanical. They wait for a later move rung.
  - The moved tests that a line of the record or the skills names by file, about 560 in `compiler_tests/`: moving them breaks those citations, which a rung may not edit (FACTS, POSITIONS, PLAN and the skills are the landing's). They wait for a move rung that carries the citations' rewrite.
  - The prelude's tests that need a respelling (probe X's classes a1 to a3, c and d): not as written, so not filler of this kind.
  - The monitor's unwiring: done before this batch (commit `8bb9839cad`), no rung.
  - The prelude's deletion: it waits on your harvest gate (P-37; items 663 to 669).

### The merge

- No two rungs edit one declaration. Shared files: `Library/FortressLibrary.fsi` and `.fss` by S (the comparison types, `.fsi:105-175`, `.fss:140-220`) and B (`Integral` and the integer types, `.fsi:470-760`, `.fss:770-1250`). M1 and M2 add files to `one_library_tests/` under names of their own, each from a folder of its own.
- The gather applies S before B (the lower first edited line in the shared file), the others in the manifest's order: K1, F, S, B, M1, M2.
- No rung edits the specification, and no model line or check line of microGPT changes.
- **One change of the gate that the moves need, made by the coordinator after this record's first commit (`62978c980a`):** the gate compares each suite's test count with the last landed gate and is red where one falls (`tools/gate-functions.sh`, `gate_compare`'s `COUNT DOWN`). The moves take tests out of the compiler, othercompiler and library tracks and put them into the onelibrary track. So the gate now compares those four compiled tracks' counts by their sum, as it already sums the four shards of the system suite, and prints each track's before and after; each failure and an empty suite still count per suite. The move rungs report their per-track counts before and after, which the review reads against the gate's summary.

### The measures

- **No timing.** No rung's brief asks for one, and none is taken. The gate's standing microGPT checks run as at every landing: walk's, whose times P-30 bounds, and the compiled one. The walk check's pair against the base build runs with the compact headers on both sides; its line against climb batch 41's landing crosses the flag, and so is not a comparison of the code.
- **K1:** the byte oracle, zero class files differing between the base build and K1's tree, four `RangeInternals` classes excluded by R-1484's row and item 672's default (below); the verifier's fall-back list unchanged, the same seven classes.
- **F:** the byte oracle with exactly the eight classes expected to differ, the same four excluded; the fall-back list empty; the stored program's stamped classes 887, not 894.
- **S, B, M1, M2:** their tests, failing first where a test can fail first; for the moves, each moved test passing in its new place and the tracks' summed count kept.
- **The gate:** every suite green; the compiled tracks' counts summed; step 7's list with 107 lines under the one library; the checker count 0 and the distance 0. The onelibrary track gains about 230 test files from the other three compiled tracks, and the fast suite runs its tracks side by side, so the gate's longest track, and with it the gate's wall time, may lengthen; no figure is priced for it.
- **Rows closed:** R-1477 (F), R-1473 (S), R-797 (B). None by K1, whose work is a determination of the rung table, nor by the moves.
- **The compact headers** change no class file, so the oracle's method is unchanged.

### What the batch leaves out

Section 5 gives each its home: the rest of the rung table (batch B1 on: C1, S1, SA, K2, K3, K4, and the rest), F's second rung (the raise), the expected failures and cited tests of the move, the respelling of the prelude's tests, R-348's lines after B, the prelude's deletion, the benchmark suite, and the three pinning programs you queued on 14 December, whose correctness halves could ride a later batch once you say where they go.

### The questions this batch does not decide

- **Items 670 and 671, F's second rung.** Whether to raise the class-file version, and how wide (51 everywhere, a version per class, or 50 kept); and whether the frames model may load classes or must load nothing. F lands under every answer; the raise is the rung table's F1477b, at your word.
- **Item 675, A1,** what a read of a never-written array element answers. It sits in batch B1's rung S1, not here.
- **Items 663 to 669, the harvest.** Each design of the prelude that the one library lacks: carried or declined by your word, before the prelude's deletion. The batch keeps out the four tests that 663, 664 and 666 decide: `library_tests/ShiftTest`, `ShiftTest2`, `AverageTest` and `compiler_tests/IntSemanticsRungB`.
- **Built at its default, your word flips it: item 672,** whether R-1484, the one library's compile that is not reproducible in four `RangeInternals` classes, is fixed before the byte oracle runs on the one library, or its four classes excluded. As written in the rung table: excluded. K1's oracle is the first to apply it, F's the second.
- **The coordinator's, told to you, and landed (`62978c980a`):** the gate's count compared by the four compiled tracks' sum (above).

### Cost and time

`record-growth/per-batch.csv` holds each batch's growth of the record, not its tokens, so the rates are the last post-batch reviews' measurements: climb batch 41's run wrote 7.02M tokens in 9 h 28 min, its six rungs 4.86M without two launches that a restart stopped, a skeptic 320K to 452K, a code rung's worker 79K to 300K a row, the fixed roles (gather, review, gate, commit) 1.33M (`reviews/batch-41-review.md`, sections 7 and 8); climb batch 40b's landing, its record-landing and review, 6.42M (the same review, section 8, span 1).

- **About 6.0 million tokens written, 7.3 million with the reserve; the range is 5.0 to 9.0 million. About 9 hours, 11.5 with the reserve.**
  - K1 about 1.2M (worker 0.75M, skeptic 0.45M with its own oracle run): the breadth of about 110 call lines and an oracle across two builds; 0.3M of it a guess, since the row is marked soft.
  - F about 0.6M: the patch exists and applies to `main`; a test to write, the oracle, the tracks.
  - S about 0.6M: a mechanical rename and the stages; climb batch 41's rung P took 0.88M for its rename with the random numbers on both paths.
  - B about 0.75M: four operators on five types, two paths, the stages; 0.1M of it a guess for the unsigned types' bindings under walk.
  - M1 about 0.65M and M2 about 0.7M: scripted lists and moves, runs of a few hundred tests; 0.15M and 0.1M of them guesses, for the helpers that tests share and for step 7's three.
  - The fixed roles about 1.45M, the gather running the moved tests once; the reserve, a ruling, a repair and a second gate, about 1.35M and 2 h 30 min.
  - The scatter's 1,340 table minutes at two agents at a time: the longer lane about 740 minutes, at climb batch 41's 0.52 to 0.58 about 6 h 25 min to 7 h 10 min with the skeptics, and the fixed roles about 2 hours after.
- **Around it:** before the launch, the fresh Fable reader's check of this record, about 0.5M on Fable (climb batch 41's took 531K), and the coordinator's generator, splice and base build, about 0.3M; after the landing, the record-landing and the post-batch review, 5.4M to 6.4M.

**The arithmetic against your quota.** Your reading at ~19:2x UTC on 14 December: 64 % of the all-models weekly limit used, 39 % of Fable's. The week began at the reset on Friday 11 December at 10:00 UTC (the reset's day and hour are the held list's line of 6 November and the panel's of September; the coordinator checks them on the panel).

- From that reset to your reading, the session's transcripts hold about 50.2M tokens written on Opus (44.6M by agents, 5.6M by the coordinator), 4.9M on Fable (2.1M agents, 2.8M the coordinator) and 1.8M on Sonnet (a count by message time, section 9). A Fable token draws on the all-models limits at about three to four times an Opus token's share of the session limit (the `coordinator` skill's `references/delegating.md`, "Which tier runs what"; the weekly limit's ratio is not measured, so the range below counts Fable's tokens once and four times). So one point of the all-models limit is about 0.9M to 1.1M tokens, and one point of Fable's limit about 0.13M Fable tokens.
- Since your reading, to 17:3x UTC today: about 6.0M on Opus, 2.3M on Fable (2.05M of them the coordinator's) and 0.1M on Sonnet; the coordinator's figure of about 3.7M written today before this planning is the agents' part of it. That is about 10 to 14 points more (9.5 with Fable's tokens counted once, 13.8 with them counted four times): the all-models gauge near 74 to 78 %, Fable's near 57 %.
- This batch's run, about 6.0M and 7.3M with the reserve, almost all on Opus: about 5 to 8 points. The Fable check before it: 1 to 2 points of the all-models limit and about 4 of Fable's. Its landing after it: about 5 to 7 points.
- So, before the next reset on Friday 18 December at 10:00 UTC: the check and the run take the all-models gauge to about 80 to 88 %; with the landing, to about 85 to 95 %. Launched after the reset, the batch with its check and landing takes about 11 to 17 points of a fresh week. Your threshold had been about 40 % used at a launch (the boot note). These are estimates from one week's ratio, not panel readings; the coordinator reads the panel and `spend.py` before the launch ask. When to launch is yours.

### Your review list from this record

- **The composition:** F brought into batch B0 from B2, S from B1, and the move's first two rungs; the pieces not taken, above.
- **Item 672 at its default:** R-1484's four classes excluded from the byte checks.
- **The team's lines that change:** S renames the team's lines in `Compiled17ee` and the team's dead 2010 api; M1 and M2 move the team's compiled tests file for file and rewrite only each test file's folder line; M2 rewrites the expected text of four tests to the one library's failure.
- **The gate's count rule** for the compiled tracks, the coordinator's, landed at `62978c980a`.

## 3. The forks, with their defaults

**Consequential** means what the `coordinator` skill's `SKILL.md`, "The curator's role and decisions", gives: it reverses, bends or reads anew a decision on record; it touches microGPT's lines, speed or readability; it chooses among ways that the record does not settle, where the three principles split or are silent; or it cannot be undone.

### The consequential forks

No new one. The batch builds the default of one item already in the review queue:

- **Item 672. The byte oracle on the one library: R-1484 fixed first, or its four classes excluded** (rungs K1 and F). Two cold compiles of the one library by one build can write one of two forms of a `narrowToRange` dispatch in `RangeInternals`' `CompactFullRange2D`, `CompactFullRange3D`, `StridedFullRange2D` and `StridedFullRange3D`, chosen by the compile JVM's identity-hash sequence; the two forms call the same bodies (R-1484; `perf-probes/frames-probe/REPORT.md`, section 7). Ways: (a) **default, as the rung table writes it** (`representation-design/00-rungs.md`, "How each rung is verified", the F1477 note): every one-library byte check of this batch excludes the four classes, and each rung's report names them; (b) R-1484 fixed first, a rung before this batch, whose cause the probe did not locate, so its size is unknown, and K1 and F wait for it. For microGPT: none. Reversible: once R-1484 is fixed, a later oracle compares the four too. Consequential, since the record has no word of the curator's on it; it is review-queue item 672, "Before batch B0", and the batch launches on its default.

### What the record settles, and so is no fork

- **K1's content and proof:** the rung table's row K1 and "How each rung is verified" (the coordinator's determinations of 2026-12-14, from the compiler architecture review, sections 1.2, 3.1 and 4.1). Its proof is the byte oracle and the suites, with no test first: the curator's word of 2026-12-16 (section 3, "The curator's principles this batch carries").
- **F's form:** the frames probe's rung F1477a (`perf-probes/frames-probe/REPORT.md`, section 6; F-536): the patch, its test, the oracle with eight classes expected and R-1484's four left out; F1477b, the raise, at the curator's word.
- **S:** P-189, "Rename SYMMETRIC_PARTIAL to SQCAP everywhere", which reaches the team's copies as P-188's rename did (`coordinator/CLIMB-BATCH-41.md`, fork P1).
- **B:** P-73 and P-58; the specification's names and meanings (`Specification/basic/operators/opr-overview.tex`, "Addition and Subtraction Operators" and "Multiplication, Division, Modulo, and Remainder Operators"; `Specification/basic-lib/basic-integers.tex:160-174` for `ZZ`).
- **The moves:** P-37, the prelude deleted and its tests kept; the curator's "Agreed." of 10:16 UTC on 2026-12-14, the switch-over's rungs as filler; probe X's four defaults, confirmed (the rung table's note on the riding rungs); F-522 for what passes as written.
- **No timing:** the curator's word of ~16:4x UTC on 2026-12-15, the benchmark suite in a batch of its own, and his strike of 16:40 UTC on 2026-12-14, every benchmarking method to him first.
- **The compact headers:** item 673, answered at ~17:1x UTC on 2026-12-15, "Just turn it on"; the flag changes no class file.

### Forks the batch takes

Each fork below builds within a decision on record or chooses where the record leaves an implementation open, and each can be undone.

1. **X1. One run, six rungs, no two on one declaration, none building on another.** The curator's brim word reopens three determinations of the coordinator's, none of them his: that batch B0 holds K1 alone (`00-rungs.md`, "Batch B0"), that F1477 goes in batch B2 (`00-rungs.md`, "F1477 in B2"), and that P-189's rename is a rung of batch B1 (PLAN, phase 6, "The batches"). K1's and F's files are disjoint: `ManglingClassWriter.java` holds none of the compiler architecture review's six places and calls none of `jvmTypeDesc`, `jvmBoxedTypeDesc`, `jvmBoxedTypeName`, `jvmTypeDescAsTrait`, `jvmMethodDesc` or `jvmSignatureFor` (a grep at `9138d2f6d0`), and the review names F's change one declaration (its section 4.2). S and B share two library files in declarations of their own. M1 and M2 move files from folders of their own. **Default: so.** Way not taken: B0 as K1 alone, the rung table's form, with F, S, B and the moves in later batches.
2. **X2. What the batch takes.** K1; F1477a; P-189's rename; R-797; the tests' move narrowed by the move's rule (below). Not: `INVERSE` (done), the moved expected failures and the cited tests (later move rungs), the respelling of the prelude's tests, R-348's lines, the prelude's deletion. **Default: so.**
3. **X3. One item at a time.** Each rung takes its steps in its section's order, each test with its expected failure echoed and seen before its change, and its own commit. A step that turns out not to be small, because it reaches past the members that the section names, is reported, not widened. For P-180, each rung lists the open rows that cite the files it edits (`ledger.py find --open --all --cites FILE`) and says why each stays; it fixes no row beyond its section's. **Default: so.**
4. **X4. K1's function and its roles.** The function is string-level, in a new class of `runtimeSystem/` that depends on no class of the checker and none of `nodes` (document 1, section 2.5: the table's run-time core, which the loader runs in every program's JVM), so that both layers call it; rung C1 later takes it into the table. It computes today's spreading, not yet document 1's unboxed entries, which C2a adds by extending it. The roles are named in the code (one method or one enumerated value per role, the worker's choice), the call lines that choose by flags name a role, and today's exceptions are roles: the size-1 domain, a dispatch over joined parameter types that takes the tuple whole, no spreading inside an arrow (`InstantiationMap.java:234`, `:343`). `jvmMethodDesc` is folded into `jvmTypeDesc`; where the fold would change an answer (its `forTraitType` ignores static arguments where `jvmTypeDesc`'s handles them), the old answer is kept as a named role. The oracle's comparison across two trees replaces each tree's absolute path in the class bytes first (the frames probe, "Commands"), and leaves out R-1484's four `RangeInternals` classes (item 672's default). **Default: so.** Ways not taken: the function in `NamingCzar`, the compile-time front, which the loader cannot load without the checker's classes; the flags kept beside the roles.
5. **X5. F1477a alone, at version 50; R-1477 closed by it.** The fix, its test and the oracle, R-1484's four classes left out; the version constant untouched (`runtimeSystem/InstantiatingClassloader.java:78`). R-1477's claim, seven classes whose frames the type-checking verifier refuses, loading only by the fall-back, is false once the fall-backs are gone, so F closes it with its test; the raise is no row but the curator's decision (items 670 and 671). **Default: so.** Way not taken: F1477b in this batch.
6. **X6. S's reach, and ComparisonTest1's gated run.** The rename in every file that names `SYMMETRIC_PARTIAL`: the one library's api and component, `RangeInternals`, the team's copy of the comparison types in `compiler_tests/Compiled17ee.fss`, the team's 2010 api `CompilerLibrary/FortressLibrary.fsi` that no suite runs, and the comment of R-1473's expected failure. The team's `ComparisonTest1` runs on the one library through a test file in `one_library_tests/` that names the team's file where it stands, by a relative path, as `OneLibraryComponents.test` names the library's files; where the harness cannot link and run a program so named, shown by the failing attempt's command and lines in S's report, the team's file moves into `one_library_tests/` with a test file of its own, `library_tests/Comparison.test` keeping `ComparisonTest2`, and the rung lists the lines of POSITIONS (P-188, P-189) and the ledger (R-1473) that cite its old path, for the landing. **Default: so.** Way not taken: a copy of the team's file.
7. **X7. B's operators and their places.** The library's own form for the wrapping operators (F-130): binary `BOXPLUS`, `BOXMINUS`, `BOXDOT` and `BOXTIMES` and prefix `BOXMINUS`, as the library declares binary `DOTPLUS`, `DOTMINUS` and `DOTTIMES` and prefix `DOTMINUS`; each declared abstract on `Integral` beside its wrapping sibling (`Library/FortressLibrary.fsi:477-486`); on `ZZ32`, `ZZ64` and `NN64` in `FortressLibrary`, and on `NN32` in `FortressBuiltin`, each a `builtinPrimitive` binding of its type's saturating helper (`simpleIntArith`, `simpleLongArith`, `simpleUnsignedIntArith`, `simpleUnsignedLongArith`); on `ZZ`, the plain operation's body, as the specification declares `ZZ`'s saturating operators to do exactly what `+`, `-` and the products do (`basic-integers.tex:425-470`). No type outside the library extends `Integral` (a grep), so the abstract declarations break no program's own type. **Default: so.** Ways not taken: prefix `BOXPLUS`, which the library's wrapping set does not hold for `DOTPLUS` either; the operators on the four fixed-width types alone, off `Integral`, where generic code over `Integral` could not use them.
8. **X8. The move's rule** (below, "The move's rule, for M1 and M2"): what moves, where, and how it is proved. **Default: so.** Way not taken: a whole corpus moved at once, failures respelled as found, which is not filler.
9. **X9. Step 7's three real gaps.** Their programs are walk tests, which stay in `ProjectFortress/tests/` and on step 7's list under the prelude, where they pass. Each gets a one-library expected failure in `one_library_tests/` whose test file names the walk program where it stands by a relative path, keyed on the failure that probe X quotes; where the harness cannot compile (for R-1482, also link and run) a program so named, M2's report gives the failing attempt, its command and its lines, and the row keeps the failure in its notes. **Default: so.** Way not taken: a copy of each program in `one_library_tests/`.

### The curator's principles this batch carries

These lines are on the held list, his principle candidates for POSITIONS, held for his review before the first representation batch (`coordinator/HELD.md`, "Principle candidates for POSITIONS"); they are not yet POSITIONS entries. Where his review lands them in POSITIONS before the launch, the briefs cite the entries in their place.

- **Consolidate before complicating.** His words of about 07:5x UTC on 2026-12-14: "I fear we must perform some kind of refactoring of the existing code to simplify where things sit before we go and make the architecture more complex, because it will collapse under its own weight if we do not consolidate." Rung K1 is the first such consolidation of the representation program.
- **A pure consolidation has no test first**, his decision of 00:4x to 01:3x UTC on 2026-12-16. A test of the new function would fail only because the function does not exist yet, which detects nothing. A refactoring has no wrong behaviour for a test to catch: its proof is the byte oracle, no class file changed, and the suites. A test of the new function belongs to the later rung that widens it and so changes behaviour; for tuple spreading, the rung that extends it to value types. The "JUnit first" form, the coordinator's own determination of about 09:0x UTC on 2026-12-14, which he never approved, is declined.
- **The November-17th test for any proposed instrument.** His words of 19:00 UTC on 2026-12-14 on the refocusing of 17 November: "the motivation for that refocusing was we were climbing batches, and we were progressing very slowly towards compiled micro-GPT." The test, the coordinator's reading that it read back to him then: for any proposed instrument or process, "does catching it move microGPT compiled and fast?", never "would it catch something?". A rung of this batch that proposes a new check, counter, gate step or tool states its answer to that test, or does not propose it.
- **The architecture taught as it lands**, his proposal of about 11:5x UTC on 2026-12-14: as the consolidation rungs land, the skill's compiler section teaches the landed architecture, so that workers' fixes stay designed. K1's landing carries it (section 6, "For the skill writer").

### The drift check, for the skeptics of K1 and F

The curator's ask of about 11:5x UTC on 2026-12-14 (`coordinator/HELD.md`, "Held in chat (2026-12-14)"), in the coordinator's wording: the skeptic names each place where the rung's diff adds or widens where code chooses a value's representation or a store's layout. Before rung C1 lands, each such place must be a site that the design documents name (`representation-design/01-table-and-codegen.md`, `02-loader-pass.md` and `03-store-and-semantics.md`, with the rung table `00-rungs.md`, which is authoritative over them and adopts the compiler architecture review's decision-site map, its sections 1.1 and 1.2); anything else is a finding that the rung fixes. The skeptic's `SKEPTIC.md` lists each place it named, with its verdict, under a heading "The drift check".

- For K1: the new function is the flatten that document 1, section 4.1, names, a named site; a role replaces flags at a call line that already chose a form, which widens no choice; a call line that now chooses a form where it chose none, or a second function that spreads a tuple, is a finding. The skeptic also lists each call line that still passes a flag to a descriptor function, with the reason the worker gives (a reserved point of K1's section), so that no flag stays beside the roles unseen.
- For F: the class writer's answer for a join chooses no value's representation and no store's layout; a change outside `getCommonSuperClass`'s answer and the record of the class at `visit` is a finding.

### The move's rule, for M1 and M2

A test file moves only where all of these hold, each checked by a script that the rung keeps under its `tmp/` and quotes in its report:

1. **It passes as written.** Every program that its `tests=` line names passes under the one library by probe X's run (`perf-probes/switchover-inventory/probe-x/classes-b8fccfd90d.tsv`: no class but (f), the cascade's, for any of its programs), and passes again in the rung's own run before the move. `main`'s code equals probe X's `b8fccfd90d`.
2. **No rung of this batch touches it, and it waits for no answer.** It is none of: R-348's eleven programs (`compiler_tests/IntSemanticsRungB`, `IntegerLiteralsFolding`, `NativeHelperFamilyIntegersCompiled`, `XXXBoxDotSpellingsRungW`; `library_tests/Integer3`, `Integer4`, `NN32`, `NN64`, `ZZ`, `ShiftTest2`, `AverageTest`); the harvest's four (`library_tests/ShiftTest`, `ShiftTest2`, `AverageTest`, `compiler_tests/IntSemanticsRungB`; items 663, 664 and 666); S's files (`compiler_tests/Compiled17ee`, `library_tests/Comparison.test` with `ComparisonTest1` and `ComparisonTest2`); M2's four gaps, which M1 leaves to M2.
3. **It names no operator that this batch changes or whose meaning the two libraries give differently:** `SQCAP`, `SYMMETRIC_PARTIAL`, `BOXPLUS`, `BOXMINUS`, `BOXDOT`, `BOXTIMES`, `BOXCROSS`, `DOTPLUS`, `DOTMINUS`, `DOTTIMES`, `DOTCROSS`, or their glyphs, in any of its programs or the components and apis it imports from its folder.
4. **The gate finds it where it looks.** It is none of the 24 programs of the gate's concurrency runs (`ATOMIC_COMPILER` and `ATOMIC_OTHER` in `coordinator/climb-batch-workflow.js:1423-1425`), which the gate runs from `compiler_tests/` and `other_compiler_tests/` and reports `ABSENT` where it finds none.
5. **No citation breaks.** No line of `FACTS.md`, `POSITIONS.md`, the ledger, `PLAN.md`, the review queue, the boot note, the held list, the rung table or the skills names its file, with or without its folder, since no rung edits those and the batch writes no skill text.
6. **It moves whole.** Every component or api that it imports from its folder moves with it, and none of those is imported by a test file that stays; else the test stays, named in the report.
7. **No name collides.** Its files collide with no file of `one_library_tests/` and of the other mover's list (`Compiled2PreTest` is in two folders today).
8. **It is no expected failure,** except M2's four gaps: an expected failure moved as written can pass for another reason under the one library, so each waits for a rung that reads its failure against its row.
9. **It reads no prelude.** None of its programs names `CompilerSystem`, `CompilerBuiltin`, `CompilerLibrary`, `CompilerAlgebra`, `JavaString`, `ZZ32Vector` or `StringVector`, R-1299's trigger, which would fail every later link of the onelibrary track's JVM.

Where they go: into `ProjectFortress/one_library_tests/`, the folder that the onelibrary track runs against the one library (`build.xml`, the `fastTrack` with `library="one"`), by `git mv`, under their own names; each moved test file's `STATIC_TESTS_DIR` line, where it has one, names `one_library_tests` or is dropped, and no other line of a test file and no line of a program changes. How it is proved: the listed tests run under the one library in one JVM at their old place before the move and at their new place after it (`ONE_JVM=1 FORTRESS_LIBRARY=one` with the harness's `junit.sh`, `one_library_tests/OneLibraryComponents.test` named first, a private copy of the tree's `caches-one`), and the four compiled tracks' JUnit counts keep their sum. A move fixes nothing, so it has no test that fails first: its proof is each moved test passing in its new place and nothing lost (P-102 asks a test first of a fix).

## 4. The rungs

Each rung's section is its worker's brief. The briefing keys of section 1 give the decisions, rows and code that the rung rests on. A line citation is of `9138d2f6d0`, whose code equals climb batch 41's landing `b8fccfd90d`, the tree that probe X, the frames probe and the compiler architecture review read; the batch's base adds the compact object headers (`-XX:+UseCompactObjectHeaders` for every Fortress JVM, item 673), which change no class file. The record's forks are section 3's. The skill is cited by its sections.

Every rung works its steps in its section's order, one at a time (fork X3): a test first, seen failing on the base through the harness with its expected failure echoed (`tests-writing.md`, "The order"), then its change, the test passing, and its own commit. K1 is the exception: a pure consolidation, it has no test first, and its proof is the byte oracle and the suites (section 3, "The curator's principles this batch carries"). A step that turns out not to be small is reported, not widened. No rung takes a timing: none is asked, and every benchmarking method goes to the curator first (his strike of 16:40 UTC on 2026-12-14); the benchmark suite is a later batch's. A rung that would propose a new check, counter, gate step or tool states its answer to the curator's November-17th test, "does catching it move microGPT compiled and fast?" (section 3, "The curator's principles this batch carries"), or does not propose it. A one-library run test goes in `one_library_tests/`, as a `link` and `run` test with `run_out_contains=PASS`, its program asserting its values inside; it runs against the one library's fourteen jars, which a build that empties the caches sends you to compile again (`tests-running.md`, "Compiled tests").

### K1. Tuple spreading as one function, and descriptors chosen by role: the six implementations of today's flatten made one run-time function, the call lines that choose a descriptor's form by flags given roles, jvmMethodDesc folded into jvmTypeDesc, proved byte for byte (the rung table's K1)

**The mission.** The representation program's first consolidation (P-192, P-191; `representation-design/00-rungs.md`, row K1). A compiled method passes a parameter of a declared tuple type as the tuple's elements, one JVM parameter each, and bridges join them to an instance's boxed tuple (F-378). That decision is written in six places of both layers (`reviews/compiler-architecture-review-2026-12-14.md`, section 1.2): (1) `NamingCzar`: `jvmTypeDesc`'s `forTupleType` (`compiler/NamingCzar.java:1618-1631`, where boxed false spreads), `jvmSignatureFor`'s size-1 domain taken through `jvmTypeDesc` (`:1099-1100`, `:1122-1123`) where every other parameter goes through `jvmBoxedTypeDesc` (`:1104`, `:1129`), the splice variant (`:1149-1180`), and `jvmMethodDesc` (`:1712`), a second visitor, "Clone of above", whose `forTraitType` ignores static arguments where `jvmTypeDesc`'s handles them; (2) the code generator's bridges between the two forms, `tupleElementsMethods` (`compiler/codegen/CodeGen.java:1536-1605`) and `tupleElementsBridge` (`:1041-1066`); (3) the dispatch method, `OverloadSet.generateCall`'s `tuple_arms` and `element_arms` (`compiler/OverloadSet.java:1510-1551`, `:1609`, `:1930-1940`) and its count of JVM parameters (`:1515-1519`); (4) the loader's stamping, `Instantiater.visitMethod` (`runtimeSystem/Instantiater.java:136-205`); (5) the loader's translation of descriptors, `InstantiationMap.getFieldDesc(s, flattening_tuples)` (`runtimeSystem/InstantiationMap.java:102`), its flag overridden at `:234` ("Quit flattening tuples!") and `:343`; (6) the closure field's two forms, `Instantiater.visitField` (`:113-124`) and `MethodInstantiater.visitFieldInsn` (`runtimeSystem/MethodInstantiater.java:77-90`); and a seventh use, the factory's spread of a single tuple parameter (`CodeGen.java:6240-6243`). Which form a position takes is chosen at each call site by flags: at `9138d2f6d0` a grep of the call shapes finds 53 calls of `jvmTypeDesc`, 24 of `jvmBoxedTypeDesc`, 22 of `jvmBoxedTypeName`, 5 of `jvmTypeDescAsTrait` and 5 of `jvmMethodDesc` in `CodeGen`, `OverloadSet`, `VarCodeGen` and `FortressMethodAdapter` (the review counted 57, 23, 22 and 5), beside 61 lines of the `jvmSignatureFor` overloads; and `extendsClauseToInterfaces` computes two answers side by side and chooses between them (`NamingCzar.java:905-912`). The representation rungs C2a, C2b, C4 and L3a extend the flatten to value types; on today's code they would add a seventh copy. You make the six one string-level function in a new run-time class that the loader can load, and the call lines name a role in place of flags. The curator's words, which this rung carries out: "I fear we must perform some kind of refactoring of the existing code to simplify where things sit before we go and make the architecture more complex, because it will collapse under its own weight if we do not consolidate." It changes no behaviour, and the byte oracle across two builds proves it.

**The decisions this rung builds.** P-192 and P-191: one table of representations, which takes your function into its run-time core in rung C1 (document 1, sections 2.5 and 4.1). The rung table's row K1 and its "How each rung is verified": the byte oracle and the suites are the proof, and there is no test first (the curator's word of 2026-12-16). A test of the new function would fail only because the function does not exist yet, which detects nothing; a test of it belongs to the later rung that extends it to value types. Section 3's forks X1, X2, X3 and X4, its principles and its drift check.

**What you build, in order.**
1. **The function** (fork X4), string-level, in a new class of `runtimeSystem/` that depends on no class of the checker and none of `nodes`: the run-time core's rule (document 1, section 2.5). Write no test of it first: the byte oracle and the suites are this rung's proof.
2. **The six places call it,** one place a commit, in the order of the mission's list, each place's own logic of spreading removed: `NamingCzar`'s descriptor functions, `CodeGen`'s bridges and the factory's spread, `OverloadSet.generateCall`'s arms and count, `Instantiater.visitMethod` and `visitField`, `InstantiationMap.getFieldDesc` with its two overrides as roles, `MethodInstantiater.visitFieldInsn`.
3. **The call lines name a role.** Each call of the five descriptor functions and of `jvmSignatureFor` in `CodeGen`, `OverloadSet`, `VarCodeGen` and `FortressMethodAdapter` names its role, the flags gone from the call; `jvmMethodDesc` folded into `jvmTypeDesc`, where the fold would change an answer the old answer kept as a named role. A call line that you cannot give a role is a reserved point, left as it is and reported.
4. **The byte oracle, across two builds** (the compiler architecture review, section 3.1; its appendix's `trial.sh` and `jarcmp.py`; the frames probe's `moderun.sh` and `jarcmp_norm.py`). For the base build and for your tree, each with every cache in a private folder that starts empty: the library order's five prelude components; the one library's fourteen, `FORTRESS_LIBRARY=one ... fortress junit ProjectFortress/one_library_tests/OneLibraryComponents.test`; `explorations/cc64-stress/CC64Mandelbrot.fss` and `CC64MandelbrotStored.fss` compiled cold against a copy of that folder; the three quick checks as `explorations/coordinator/tools/mg-compiled.sh` lays them out. Run the two stress programs and the three quick checks at `FORTRESS_THREADS=1` with `-Dfortress.bytecodes.expanded.directory=<dir>` and `-Xlog:verification=info:file=<file>` added to `JAVA_FLAGS`. Then compare every jar of `bytecode_cache` and `nativewrapper_cache` and every `expanded.jar` entry by entry, after replacing each tree's absolute path in the class bytes, since the `SourceFile` attributes hold it: `jarcmp_norm.py` replaces paths of equal length; where your worktree's path and the base build's differ in length, rewrite each constant-pool entry with its length, or compile your side from a seeded copy at a path of the base build's length, and say which. Exclude R-1484's four classes, `RangeInternals$CompactFullRange2D`, `$CompactFullRange3D`, `$StridedFullRange2D` and `$StridedFullRange3D` (item 672's default). The sorted `Fail over` lists of the verification logs must be equal, today F-521's seven classes; each program prints `PASS`; the verdict is zero differing jars. A negative control: one bit flipped in one class of a copy of a jar, which the comparison catches. Where a class differs, climb F-354's ladder: `javap -c -p` with the constant-pool indices blanked, then the members as a multiset; an "order only" difference is a reserved point, reported with its `javap` evidence and never landed on your justification alone: the judge decides it; any other difference is a finding that you remove. The rung lands only as a consolidation, zero class files differing.
5. **The whole tracks once,** `ant testQuick` and `ant testOneLibrary`, on your final code.

**The stages.** None: your edits are in the code generator and the class loader. List your files (`STAGE_BLIND`). `CodeGen.java` is anchored by the distance stage's shadow (`explorations/coordinator/tools/distance/shadow-patch.py:173-260`: the constructor's loop over `some_traits`, up to `this.topLevelOverloads =`, and `forComponent`'s loop over its declarations): leave that text as it is; where an edit of yours reaches it, run the distance stage once on your final tree and name the anchor's refresh.

**For the skeptic.** The drift check (section 3, "The drift check, for the skeptics of K1 and F"), in `SKEPTIC.md` under its heading, with each call line that still passes a flag to a descriptor function listed among its places. Then the byte oracle once more, run by you on the head that you return, with the negative control and R-1484's four classes left out: the oracle is this rung's proof, and a fix of yours is code.

**Rows.** None closes: your work is the rung table's row K1, a determination of the coordinator's from the compiler architecture review.

**Specification.** No sentence of the specification names a JVM descriptor or a tuple's spreading. Report any sentence that your change makes false.

**For the landing.** FACTS entries that your change makes false or narrows: F-378 (the decision's places, now one function, named), F-354 ("since the fix, no run has compared two builds": your oracle is that run; give its figures). Quote in `record.md` each sentence of theirs that your change makes false, with the words that make it true; edit no FACTS entry. For the skill writer, in `record.md`'s "Revival change": the landed architecture, the curator's proposal of about 11:5x UTC on 2026-12-14 that the skill's compiler section teach it as it lands: tuple spreading is one function, its class, its name and its roles; a new site where code chooses a value's representation outside the sites that the design documents name is a defect.

**The listed programs.** After your last change, run the gate's step 7 list on your tree, as the gate will, before your skeptic: `explorations/coordinator/tools/suite-compiled/run.sh explorations/compile-ladder/gate/suite-compiled.tsv - tmp/<your slug>/listed tmp/<your slug>/listed-out`, detached (the one library needs `ant compileAll` in your worktree). Each listed program keeps its verdict; one that changes is a finding of your change, since it changes no byte.

**Files.** `compiler/NamingCzar.java` (`jvmTypeDesc` and its visitor, `jvmBoxedTypeDesc`, `jvmBoxedTypeName`, `jvmTypeDescAsTrait`, `jvmMethodDesc`, the `jvmSignatureFor` overloads, and `extendsClauseToInterfaces` at its descriptor call), `compiler/codegen/CodeGen.java` (`tupleElementsMethods`, `tupleElementsBridge`, the factory's spread, and each method at its call lines), `compiler/OverloadSet.java` (`generateCall`'s arms and count, and each method at its call lines), `compiler/codegen/VarCodeGen.java` and `compiler/nativeInterface/FortressMethodAdapter.java` at their call lines, `runtimeSystem/Instantiater.java` (`visitMethod`, `visitField`), `runtimeSystem/InstantiationMap.java` (`getFieldDesc` and the two overrides), `runtimeSystem/MethodInstantiater.java` (`visitFieldInsn`), your new class. Not: `compiler/codegen/ManglingClassWriter.java`, which is F's; `NamingCzar`'s foreign tables (`:416-497`), `payloadObjects` and `specialFortressTypes`, which are rungs C1's and K5's; the library; the checker's Scala; walk.

**Reserved points.** A class file that differs from the base's and that you cannot remove, an "order only" difference among them, with its `javap` evidence. A call line that you cannot give a role. An answer of the fold of `jvmMethodDesc` that differs from today's and that no role keeps.

**Overlaps by file.** None: no other rung of this batch edits a file of yours.

### F. The frames fix: a join with the class under construction answered from that class's own header, so that the seven verifier fall-backs go, at class-file version 50 (the rung table's F1477, its first rung F1477a; R-1477)

**The mission.** R-1477. The compiled path writes class files at version 50 with stack-map frames that ASM computes (`runtimeSystem/InstantiatingClassloader.java:78`, `JVM_BYTECODE_VERSION`). To compute a frame where two types meet, ASM asks `getCommonSuperClass`, and the compiler's `FortressClassWriter.getCommonSuperClass` (`compiler/codegen/ManglingClassWriter.java:39-57`) asks ASM's own answer, which loads both classes; the class that the writer is writing cannot be loaded, so the answer falls back to `java/lang/Object`, and seven of the one library's number classes, `FortressLibrary$ZZ`, `$ZZ32`, `$RR64`, `$ZZ64`, `$NN64`, `FortressBuiltin$NN32` and `$RR32`, carry frames that the JVM's type-checking verifier refuses: at version 50 they load through the old verifier's fall-back, and at 51 they die with `VerifyError: Bad return type` (F-521). The frames probe wrote the fix, `explorations/perf-probes/frames-probe/a-current-class.patch`, 78 lines of `ManglingClassWriter.java` alone, which applies to `main` at `9138d2f6d0` (`git apply --check`): the writer records the class at `visit`, its name, access, superclass and interfaces, and answers a join with that class by ASM's rule, by name; every other class is loaded as ASM loads it, so the patch loads no class that today's code does not load, and one fewer. With it the fall-backs go from 7 in `CC64MandelbrotStored` and 4 in `CC64Mandelbrot` to 0; exactly 8 compiled classes change, the seven and `FlatString$FlatString`; and `CC64MandelbrotStored` stamps 887 classes, not 894, the 887 byte-identical to the unpatched run's, since the old verifier loaded seven classes of its own as it merged types (F-536; the probe's sections 3.4 and 6). The version stays 50: its raise, F1477b, and how wide, are the curator's (review-queue items 670 and 671).

**The decisions this rung builds.** The rung table's row F1477, its first rung, as the frames probe sized it (`perf-probes/frames-probe/REPORT.md`, section 6); P-180. Section 3's forks X1, X2, X3 and X5, and its drift check.

**What you build, in order.**
1. **The test first.** A JUnit test beside the writer (`compiler/codegen/<YourName>JUTest.java`, in the form of `ForkByWorkJUTest`), as the frames probe's section 6 proposes it: it writes with `ManglingClassWriter` a class that extends a run-time class, as `ZZ32` extends `FZZ32`, holding a join of `this` with a value of the superclass, defines it at version 51 in a fresh class loader and calls it. On the base it fails, `VerifyError: Bad return type`; echo the failure you expect, and see it. Writing at 51 inside the test is the test's own setting; the constant stays 50.
2. **The fix:** the probe's patch, read against this section. The test passes.
3. **The fall-backs.** `CC64Mandelbrot` and `CC64MandelbrotStored` compiled on the one library and run with `-Xlog:verification=info`: no `Fail over` line, where the base gives 4 and 7.
4. **The byte oracle,** as rung K1's step 4 gives it, base build against your tree, cold, with the path replacement and the negative control, R-1484's four classes excluded (item 672's default): exactly the 8 classes above differ, every other compiled class is equal, the stored program stamps 887 classes against the base's 894, the seven that go are the probe's (`Just`, `Nothing` and `Maybe`'s default methods at `FRR32` and `FRR64`, and `Equality` at `AnyUniqueItem`'s default methods), and the 887 are equal to the base's of the same names; the `Fail over` lists go from F-521's seven to none.
5. **The whole tracks once,** `ant testQuick` and `ant testOneLibrary`, on your final code, at version 50.

**The stages.** None: your edit is in the code generator's class writer. List your files (`STAGE_BLIND`).

**For the skeptic.** The drift check (section 3, "The drift check, for the skeptics of K1 and F"), in `SKEPTIC.md` under its heading.

**Rows.** The gather closes 1477 with your test: its claim, seven classes whose frames the type-checking verifier refuses and that load only by the fall-back, is false once the fall-backs are gone (fork X5). The raise is no row.

**Specification.** No sentence names your row. Report any sentence that your change makes false.

**For the landing.** FACTS entries that your change makes false or narrows: F-521 (the seven classes and the fall-back), F-536 (a scratch patch, now landed), F-354 (its stamped count of 894, now 887 for the stored program, which every later byte oracle expects). Quote in `record.md` each sentence of theirs that your change makes false, with the words that make it true; edit no FACTS entry. For the skill writer: the skill's `references/compiler.md`, the passage that begins "The class loader rewrites a template's bytes with ASM" (`compiler.md:102` on `9138d2f6d0`): its sentences that seven classes have wrong frames and load only through the fall-back are false after your fix, and its "Do not raise the version." loses its ground, the version now waiting for the curator's answer.

**Files.** `compiler/codegen/ManglingClassWriter.java` (`FortressClassWriter.getCommonSuperClass` and the members that the patch adds beside it, and `ManglingClassWriter.visit`, where the class is recorded); your test. Not: `JVM_BYTECODE_VERSION` in `runtimeSystem/InstantiatingClassloader.java`, the raise's; any file of K1's.

**Reserved points.** A compiled class outside the 8 that differs. A `Fail over` line left. A test of the tracks that changes its verdict.

**Overlaps by file.** None: no other rung of this batch edits a file of yours.

### S. The comparisons' meet renamed SQCAP everywhere, so that the team's ComparisonTest1 runs on the one library as written (P-189; R-1473)

**The mission.** The curator's P-189: "Rename SYMMETRIC_PARTIAL to SQCAP everywhere". The operator that combines two comparisons axis by axis, so that `LessThan SQCAP EqualTo` is `LessThan` and `LessThan SQCAP GreaterThan` is `Unordered`, is spelled `SYMMETRIC_PARTIAL` in the one library (Jan-Willem Maessen, 2007; `Library/FortressLibrary.fss:145-146`, `:156`, `:192-193`, `:203-204`, `:218`) and `SQCAP` in the compiler's prelude (Steele, 2011; `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:1459-1460`, `:1482`, `:1514-1515`, `:1524`, `:1533-1534`), declaration for declaration the same; the one library already names the `Maybe` types' meet `SQCAP` (`Library/FortressLibrary.fsi:1084-1177`). `git grep -nw SYMMETRIC_PARTIAL` outside `explorations/` prints 42 lines in six files at `9138d2f6d0`: `Library/FortressLibrary.fsi` (6: `:108`, `:149-150`, `:159-160`, `:173`), `Library/FortressLibrary.fss` (8: `:145-146`, `:156`, `:192-193`, `:203-204`, `:218`), `Library/RangeInternals.fss` (13: `:122`, `:127`, `:136`, `:141`, `:217`, `:274`, `:344`, `:529`, `:570`, `:601`, `:1131`, `:1228`, `:1316`), `ProjectFortress/compiler_tests/Compiled17ee.fss` (8: `:40-41`, `:51`, `:79-80`, `:90-91`, `:103`, a team copy of the comparison types), `CompilerLibrary/FortressLibrary.fsi` (6: `:118`, `:151-152`, `:161-162`, `:173`, the team's 2010 copy of the api, which no suite runs) and the comment of `ProjectFortress/tests/XXXComparisonSqcapWalk.fss:1`. The half of the pair that renamed `INVERSE` to `CONVERSE` (P-188) landed with climb batch 41's rung P: `git grep -w INVERSE` outside the compiler's sources prints nothing. After the rename, the team's `ProjectFortress/library_tests/ComparisonTest1.fss`, whose 16 asserts write `SQCAP` between comparisons (`:72-87`), compiles and runs on the one library as written (P-189), and R-1473's expected failure, `XXXComparisonSqcapWalk`, passes.

**The decisions this rung builds.** P-189, P-188 (the precedent and its reach), P-37 (the prelude's text stays), P-180. Section 3's forks X1, X2, X3 and X6.

**What you build, in order.**
1. **The tests first.** Promote `ProjectFortress/tests/XXXComparisonSqcapWalk.fss`, and its `.test` if it has one (at `9138d2f6d0` it has none), to `ComparisonSqcapWalk` (`tests-writing.md`, "Promoting an XXX test"), its comment no longer naming the old spelling as current. Add `one_library_tests/OneLibraryComparisonSqcap.fss` with its `.test` (`link`, `run`, `run_out_contains=PASS`): `SQCAP` of each pair of `LessThan`, `EqualTo`, `GreaterThan` and `Unordered`, asserted by the product order. It fails on the base, as the name has no declaration on comparisons; echo the failure you expect, and see it. `RangeInternals`' thirteen lines, the meet in a range's `CMP` and in the tuples' `SCMP` and `PCMP` (`Library/RangeInternals.fss:120-141`, `:216-218`), are exercised by the range tests that the whole tracks run (step 6).
2. **The rename** in every file above, in one commit; the walk test and the one-library test pass, and `compiler_tests/Compiled17ee` through the harness.
3. **ComparisonTest1 on the one library** (fork X6): a test file `one_library_tests/ComparisonTest1OneLibrary.test` (`link`, `run`, `run_out_WIcontains=PASS`, as `library_tests/Comparison.test` keys it) that names the team's file where it stands, by a relative path, as `one_library_tests/OneLibraryComponents.test` names the library's files; red on the base, green after. Where the harness cannot link and run a program so named, shown by the failing attempt's command and lines in your report, the team's `ComparisonTest1.fss` moves into `one_library_tests/` with its own test file, `library_tests/Comparison.test` keeping `ComparisonTest2`, and your `record.md` lists each line of POSITIONS (P-188, P-189) and the ledger (R-1473) that cites its old path, for the landing.
4. **The walk programs that name SQCAP,** under walk on the base's code and on yours: `tests/ExclusionRemainderRungH.fss`, `ExportAlignedMembersWalk.fss`, `GeneratorDeclarations.fss` and `RangeDeclarations.fss`, the `Maybe` types' meet and `BIG SQCAP`, beside which your declarations on comparisons now stand: each passes as before. Walk's check at load and the checker's overloading check read the `SQCAP` overloads on comparisons beside those on `Maybe`; the `comprises` clauses of `Comparison` and `Maybe` make them exclude each other.
5. **The stages** once on your final tree: the one library's api and two components changed.
6. **The whole tracks once,** `ant testQuick`, `ant testOneLibrary` and `ant testSystem`, on your final code.

**The stages.** Both, once, with no checker timing: the one library's api and components changed, which both stages read; the checker is unchanged.

**Rows.** The gather closes 1473 with `ComparisonSqcapWalk`.

**Specification.** The specification names the operator `SQCAP` in its operator tables (`Specification/appendices/operators.tex`, `basic/operators/precedence.tex`, `advanced-lib/algebraic-constraints.tex`) and nowhere `SYMMETRIC_PARTIAL` (`grep -rln` over `Specification/`). Report any sentence that your change makes false.

**For the landing.** P-189 is built; no rung edits POSITIONS. FACTS entries that your change makes false or narrows: F-522, whose class of prelude-only names counts `SQCAP` on `Comparison` (probe X's (a2), `ComparisonTest1`). Quote in `record.md` each sentence that your change makes false, with the words that make it true; edit no FACTS entry.

**Files.** `Library/FortressLibrary.fsi` and `.fss` (the declarations of `Comparison`, `Unordered`, `TotalComparison`, `LessThan`, `GreaterThan` and `EqualTo`, at their `SYMMETRIC_PARTIAL` lines), `Library/RangeInternals.fss` (its thirteen lines), `ProjectFortress/compiler_tests/Compiled17ee.fss`, `CompilerLibrary/FortressLibrary.fsi`, `ProjectFortress/tests/XXXComparisonSqcapWalk.fss`, renamed, and its `.test` if it has one; your tests. Not: `Integral` and the integer types in `FortressLibrary.fsi` and `.fss`, which are B's; `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi` and `.fss`, whose text stays (P-37); the other files of `library_tests/`, which M2 reads.

**Reserved points.** A line of the team's code or tests that the rename changes, each listed. A walk program whose output changes. A refusal at load or a checker site that the new overloads bring, which the count shows.

**Overlaps by file.** B: `Library/FortressLibrary.fsi` and `.fss`, where B edits `Integral` and the integer types (`.fsi:470-760`, `.fss:770-1250`) and you edit the comparison types (`.fsi:105-175`, `.fss:140-220`); no declaration is shared, and the gather applies you first.

### B. The specification's saturating operators in the one library: BOXPLUS, BOXMINUS, BOXDOT and BOXTIMES over the existing saturating helpers, on both paths, test first (P-73; R-797)

**The mission.** The curator's P-73: the specification's saturating operators "are not in the interpreter's library; they come in a step of their own (R-797), before the switch-over: the one library declares them over the existing saturating helpers of nativeHelpers/, each a builtinPrimitive binding (P-58)". The specification gives saturating addition and subtraction on fixed-size integers as BOXPLUS and BOXMINUS, and saturating multiplication as BOXDOT or BOXTIMES: "These operations do not overflow." (`Specification/basic/operators/opr-overview.tex`, "Addition and Subtraction Operators" and "Multiplication, Division, Modulo, and Remainder Operators"). On `ZZ`, which never overflows, it declares them too, and they "do exactly the same thing" as the plain operations (`Specification/basic-lib/basic-integers.tex:160-174`, `:425-470`). The one library declares none (R-797). The helpers exist: `simpleIntArith.intSaturatingAdd`, `Sub`, `Mul` and `Neg` (`nativeHelpers/simpleIntArith.java:269-303`), `simpleLongArith.longSaturating*` (`nativeHelpers/simpleLongArith.java:247-280`), `simpleUnsignedIntArith.unsignedIntSaturating*` (`nativeHelpers/simpleUnsignedIntArith.java:124-155`) and `simpleUnsignedLongArith.unsignedLongSaturating*` (`nativeHelpers/simpleUnsignedLongArith.java:136-165`). The library's precedent is its wrapping operators, DOTPLUS, DOTMINUS and DOTTIMES (F-130): abstract on `Integral` (`Library/FortressLibrary.fsi:477-486`), and on each integer type a `builtinPrimitive` binding of a wrapping helper, as `ZZ32`'s (`Library/FortressLibrary.fss:898-914`) and `NN32`'s in the builtin component (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:312-313`). Under the compiler's prelude these spellings are reversed, its BOXPLUS wrapping and its DOTPLUS saturating (R-348); the prelude's text stays (P-37), and the respelling of its test lines to your operators is a later rung's, after yours lands.

**The decisions this rung builds.** P-73, P-58, P-37, P-180. Section 3's forks X1, X2, X3 and X7.

**What you build, in order.**
1. **The tests first.** `ProjectFortress/tests/SaturatingOperatorsWalk.fss` with its `.test`: on each of `ZZ32`, `ZZ64`, `NN32` and `NN64`, each operator at both bounds and inside them, binary BOXPLUS, BOXMINUS, BOXDOT and BOXTIMES and prefix BOXMINUS, each value asserted by the specification's rule, as `ZZ32`'s largest value BOXPLUS 1 is its largest value and `NN32`'s 0 BOXMINUS 1 is 0; and on `ZZ` each operator equal to the plain one. `ProjectFortress/one_library_tests/OneLibraryRunSaturatingOperators.fss` with its `.test` (`link`, `run`, `run_out_contains=PASS`): the same asserts, compiled on the one library. Each fails on the base, as the operators have no declaration; echo the failure you expect, and see it.
2. **The declarations** (fork X7): abstract on `Integral` beside the wrapping ones; on `ZZ32`, `ZZ64` and `NN64` in `Library/FortressLibrary.fsi` and `.fss`, and on `NN32` in `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi` and `.fss`, each a `builtinPrimitive` binding of its type's saturating helper, in the form of the wrapping binding beside it; on `ZZ`, each the plain operation's body. Both tests pass, the compiled one at `FORTRESS_THREADS=1` and at 4 by direct runs.
3. **Library/Pairs.fss's own BOXPLUS** on its run ranges: `tests/PairsRunRangesWalk.fss` under walk on the base's code and on yours, passing as before beside the library's new declarations.
4. **The stages** once on your final tree: the one library's api and components changed.
5. **The whole tracks once,** `ant testQuick`, `ant testOneLibrary` and `ant testSystem`, on your final code.

**The stages.** Both, once, with no checker timing: the one library changed, the checker did not.

**Rows.** The gather closes 797 with `SaturatingOperatorsWalk`. R-348 stays open: its test lines are respelled to your operators by a later rung.

**Specification.** No sentence is expected to become false: the specification declares the operators that you add. Report any sentence that your change makes false.

**For the landing.** FACTS entries that your change makes false or narrows: F-130 (the wrapping operators, declared beside yours now). POSITIONS P-73's sentence that the specification's saturating operators "are not in the interpreter's library" is past once you land; quote it for the landing, which no rung edits. For the skill writer: the skill's `references/compiler.md`, the bullet on the prelude's reversed spellings (`compiler.md:51` on `9138d2f6d0`), which says that the one library's DOTPLUS family wraps and can now say that its BOXPLUS family saturates.

**Files.** `Library/FortressLibrary.fsi` and `.fss` (`Integral`'s abstract operators, and the operators of `ZZ32`, `ZZ64`, `NN64` and `ZZ`), `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi` and `.fss` (`NN32`'s operators); your tests. Not: the comparison types in the same files, which are S's; `nativeHelpers/`, whose helpers exist (a helper that is missing is reported, not written); the compiler, the checker and walk's glue (a binding that the compiled path cannot rewrite, or that walk refuses at load, is a reserved point, reported, not fixed here); the prelude's files (P-37).

**Reserved points.** A binding that the compiled path cannot rewrite or that walk refuses at load. A walk program whose output changes. A checker site that the new declarations bring, which the count shows.

**Overlaps by file.** S: `Library/FortressLibrary.fsi` and `.fss`, where S edits the comparison types (`.fsi:105-175`, `.fss:140-220`) and you edit `Integral` and the integer types (`.fsi:470-760`, `.fss:770-1250`); no declaration is shared, and the gather applies S first.

### M1. The compiler track's plain tests that pass on the one library as written, moved onto it: about two hundred of compiler_tests, by the move's rule (P-37; F-522)

**The mission.** P-37: one library, the interpreter's, becomes the library that the compiler checks, and the compiler's prelude is deleted, its tests kept. The tests' move rides the representation batches as filler, at the curator's "Agreed." of 10:16 UTC on 2026-12-14 (`representation-design/00-rungs.md`, "The switch-over's riding rungs are in no row"). Probe X ran the prelude's three compiled tracks with `FORTRESS_LIBRARY=one` on `b8fccfd90d`, whose code `main` holds: 2,225 of their 2,463 JUnit tests pass as written outside R-1299's cascade, the cascade's 440 programs passing in a rerun of their own (F-522). Its classes of each failing program are in `explorations/perf-probes/switchover-inventory/probe-x/classes-b8fccfd90d.tsv`, and each failing step's first message in `failures-b8fccfd90d.tsv`; a program that the first file does not hold, or holds as class (f), passed. You move the plain tests of `ProjectFortress/compiler_tests/` that pass as written into `ProjectFortress/one_library_tests/`, where the onelibrary track runs them against the one library, by the move's rule (section 3, "The move's rule, for M1 and M2"): about 200 of its 1,202 test files by the planner's count (section 9), of which the rule keeps out about 560 that a line of the record or the skills names, about 300 expected failures, the gate's concurrency programs and the tests that this batch's other rungs touch or whose operators they change. Your count is the rule's, not this estimate. A move fixes nothing and changes no line of a program: its proof is each moved test passing in its new place, and nothing lost.

**The decisions this rung builds.** P-37; the curator's "Agreed." of 10:16 UTC on 2026-12-14; probe X's four defaults, confirmed (the rung table's note on the riding rungs); P-180. Section 3's forks X1, X2, X3 and X8, and its move's rule.

**What you build, in order.**
1. **The list.** A script under your `tmp/` that applies the move's rule to `compiler_tests/`: the test files, their programs by each `tests=` line, probe X's classes, the components and apis each imports from the folder, the operator names, the gate's concurrency programs, and a grep of the record's files and the skills for each file's name. Your report gives its count and the count that each clause removed.
2. **Before the move.** The listed test files run under the one library in one JVM at their old place: `ONE_JVM=1 FORTRESS_LIBRARY=one` with the harness's `junit.sh`, `one_library_tests/OneLibraryComponents.test` named first, with a private copy of your tree's `default_repository/caches-one` (`tests-running.md`, "Compiled tests"). Each passes; one that fails leaves the list, named with its first failure line.
3. **The move,** in one commit: `git mv` of each listed test file with its programs and the helpers that move with it; each moved test file's `STATIC_TESTS_DIR` line, where it has one, naming `one_library_tests` or dropped; no other line changed.
4. **After the move.** The moved test files in their new place, in one JVM, by the same command: each passes. Then `ant testQuick` and `ant testOneLibrary` once, and the four compiled tracks' JUnit counts read from their results before and after (`fast-compiler/CompilerJUTest`, `fast-othercompiler/OtherCompilerJUTest`, `fast-library/LibraryJUTest`, `fast-onelibrary/OneLibraryJUTest`): their sum equal to the base's.
5. **No moved test reads the prelude:** a grep of the moved programs for `CompilerSystem`, `CompilerBuiltin`, `CompilerLibrary`, `CompilerAlgebra`, `JavaString`, `ZZ32Vector` and `StringVector` prints nothing (R-1299's trigger).

**The stages.** None: your paths are test files. List your files (`STAGE_BLIND`).

**Rows.** None closes. A row whose reproducer or notes name a moved file by its folder is none, by the rule's clause 5.

**Specification.** None: no test's text changes.

**For the landing.** FACTS entries whose counts the move changes: F-522 and F-496 (the prelude's tracks now hold fewer tests); quote the sentence for the landing. For the skill writer: `references/tests-writing.md`, "Where a test goes, and how it passes", whose bullet on `one_library_tests/` says it holds "a test of a binding of the one library, or of a defect that only that library shows": it now also holds the team's compiled tests moved onto the one library.

**Files.** The moved files of `ProjectFortress/compiler_tests/` and their new places in `ProjectFortress/one_library_tests/`. Not: any other folder of tests, which are M2's; `explorations/compile-ladder/gate/suite-compiled.tsv`, M2's; `build.xml`; the files that S edits (`Compiled17ee`).

**Reserved points.** A listed test that fails at its old place under the one library, where probe X classed it passing. A test that stays because a helper of its is shared with a test that stays.

**Overlaps by file.** None: M2 moves files of other folders into the same folder, under names of their own (the rule's clause 7), and edits the step 7 list, which you do not.

### M2. The other compiled corpora's tests, the four real gaps of the tracks as expected failures, and step 7's list, moved onto the one library (P-37; F-522)

**The mission.** The rest of the tests' move that is mechanical now, by P-37 and probe X's defaults, as M1's mission gives them. First, `ProjectFortress/other_compiler_tests/` and `ProjectFortress/library_tests/`, by the move's rule: about 28 and 4 test files by the planner's count; the rule keeps out the gate's ten concurrency programs of `other_compiler_tests/` (`ATOMIC_OTHER`), `library_tests/Comparison.test` (S's and the prelude's), R-348's and the harvest's programs, and the tests that fail as written. Second, the four real gaps of the one library that the prelude's tracks show, each moved as an expected failure, probe X's default that the curator confirmed: `compiler_tests/ExportVarRungX` (R-343, the exported variable beside the library's `shared`), `library_tests/RR64FunctionsRungF` (R-1000, `round` of an `RR64`), `compiler_tests/XXXStridedRangeRungT` (R-661, a strided range with no generator; it pins R-514's prelude text today) and `compiler_tests/XXXVarargsContractUse` (R-701, a function with a contract), each failure as probe X quotes it (`explorations/perf-probes/switchover-inventory/probe-x/REPORT.md`, "(e) Real gaps of the one library"; `failures-b8fccfd90d.tsv`). Third, step 7's list (`explorations/compile-ladder/gate/suite-compiled.tsv`), which names each program with the library it runs under, "one" where it passes there, else "prelude": 107 of its 110 "prelude" programs pass under the one library as written (probe X, "1.3 Step 7's 110"; `step7-110-one-b8fccfd90d.tsv`), so their column turns to "one", the list's own rule. Its three failures, `tests/FixedWidthOverflowRungB.fss` (R-1277), `tests/emptyLoop.fss` (R-747) and `tests/GenericMethodOverloadSetWalk.fss` (R-1482), keep "prelude" and get one-library expected failures where the harness can name their programs in place (fork X9).

**The decisions this rung builds.** P-37; the curator's "Agreed." of 10:16 UTC on 2026-12-14; probe X's four defaults, confirmed, the seven real gaps moved as expected failures among them; P-180. Section 3's forks X1, X2, X3, X8 and X9, and its move's rule.

**What you build, in order.**
1. **The lists** of `other_compiler_tests/` and `library_tests/`, by the move's rule, as M1's step 1; your report gives each count and the count that each clause removed.
2. **Before, the move, after,** as M1's steps 2 to 4, for the two folders, in one commit of moves.
3. **The four gaps,** one at a time, each its own commit: the test file and its programs moved into `one_library_tests/`, named `XXX` where they are not (`XXXExportVarRungX`, `XXXRR64FunctionsRungF`; `XXXStridedRangeRungT` and `XXXVarargsContractUse` keep theirs), each test file keeping the step keys that it has (`compile`, `link`, `run`), so that its count of JUnit tests stays, and its keys gaining the failure that the one library gives (`tests-writing.md`, "Writing an XXX test"; the harness makes one JUnit test of each step key and of each run, `FileTests.java:1195-1230`); in the shell command that first runs each, the failure echoed as `Expected failure:`, and the run failing that way. Each row's whole new line or note in `record.md` names the moved test: R-343's reproducer, `none` today, becomes `XXXExportVarRungX`; R-1000's, R-661's and R-701's notes name theirs. Each gap moves whole, with the components and apis it imports from its folder (`ExportVarRungX` with `ExportVarRungXApi.fsi` and `.fss`, `ExportVarRungXLib.fss` and `ExportVarRungXLibApi.fsi`). Then, for the landing's routing, your `record.md` lists every line of the ledger and of FACTS that names a moved gap file: a grep of the ledger for `ExportVarRungX`, `RR64FunctionsRungF`, `XXXStridedRangeRungT` and `XXXVarargsContractUse` hits rows 73, 320, 330, 343, 344, 514 and 604 at `9138d2f6d0`, and of `FACTS.md` the entries F-22, F-120, F-122 and F-496; give each line's file and number, the words that name the file, and its new path or name. R-514's reproducer is `ProjectFortress/compiler_tests/XXXStridedRangeRungT.fss` by its folder, and its expected failure pins the prelude's text, which the move takes away: give R-514's whole new line in `record.md` with its new reproducer, a test that still shows R-514's gap where one does, else `none` with the reason in its notes.
4. **Step 7's list.** The 107 lines turned from "prelude" to "one" in one commit, their program paths unchanged, and the list's header comment untouched. Then the 107 run under the one library by the gate's own driver over a copy of the list that holds only them, as probe X ran it (`explorations/coordinator/tools/suite-compiled/run.sh <copy> - tmp/<your slug>/s7 tmp/<your slug>/s7-out`, detached): `LISTED 107 PASS 107`. A program that fails keeps "prelude", named.
5. **Step 7's three** (fork X9), one at a time: a test file in `one_library_tests/` for each, `XXXOneLibrary<Name>.test`, naming the walk program where it stands by a relative path, as `one_library_tests/OneLibraryComponents.test` names the library's files, keyed on the failure that probe X quotes (R-1277 and R-747 at the compile, R-1482 at the run), its failure echoed and seen; where the harness cannot compile, or for R-1482 link and run, a program so named, no file is written, and your report gives the failing attempt, its command and its lines, and the row's note.
6. **The whole tracks once,** `ant testQuick` and `ant testOneLibrary`, and the four compiled tracks' JUnit counts before and after, their sum equal to the base's.

**The stages.** None: your paths are test files and one list under `explorations/`. List your files (`STAGE_BLIND`).

**Rows.** None closes. The gather writes R-343's and R-514's whole new lines with their reproducers, the notes of R-1000, R-661, R-701, R-1277, R-747 and R-1482 that name their one-library expected failures, and the moved paths in rows 73, 320, 330, 344 and 604, as your `record.md` gives them, each linted with `ledger.py check --rows`; the FACTS lines that name a moved gap file (F-22, F-120, F-122, F-496) go to the landing, which no rung edits.

**Specification.** None: no test's text changes but four tests' keys.

**For the landing.** As M1's: F-522 and F-496; and F-522's step 7 counts, now 107 programs more under the one library. The skill's `references/tests-writing.md` passage that M1 lists.

**Files.** The moved files of `ProjectFortress/other_compiler_tests/` and `ProjectFortress/library_tests/`, the four gaps' files and their new places in `ProjectFortress/one_library_tests/`, your step 7 expected failures, and `explorations/compile-ladder/gate/suite-compiled.tsv` at its 107 lines. Not: `ProjectFortress/compiler_tests/` beyond the three gaps' files, which are M1's; `library_tests/Comparison.test`, `ComparisonTest1.fss` and `ComparisonTest2.fss` (S's, and the prelude's); the walk programs of `ProjectFortress/tests/`, which stay where they are; `build.xml`.

**Reserved points.** A listed test that fails at its old place under the one library, where probe X classed it passing. A gap whose one-library failure is not the one that probe X quotes. A program of step 7's 107 that fails under the one library.

**Overlaps by file.** None: M1 moves files of `compiler_tests/` into the same folder, under names of their own (the rule's clause 7), and does not edit the step 7 list.

### The rule the rungs keep, and how they meet

- **The batch rules.** No two rungs edit one declaration of the code, the library or the tests; no rung builds on another, each passing on its own tree from the base. K1's files and F's are disjoint: `ManglingClassWriter.java` holds none of K1's six places and calls none of the descriptor functions (a grep). S and B share `Library/FortressLibrary.fsi` and `.fss`, in declarations of their own: S the comparison types, B `Integral` and the integer types. M1 and M2 move files from folders of their own into `one_library_tests/`, under names of their own; M2 alone edits step 7's list. No mover moves a file that S or B edits, or a test that names an operator they change (the move's rule, clauses 2 and 3).
- **The gather's order** is the script's: of two rungs that share a file, the one whose lowest edited line is lower goes first, so S before B (`Library/FortressLibrary.fsi`: S's `:108`, B's from `:477`); the others keep the manifest's order, so the gather is expected to apply K1, F, S, B, M1, M2 (`climb-batch-workflow.md`, "Gather", "The order").
- If a rung's cause lies in a member that another rung names, it reports it and builds its repair outside it.
- **They meet on the merged tree:** the suites, the atomic runs and the two stages; the gather's demos; the commit stage's microGPT checks, under walk and compiled. K1's and F's byte oracles each ran on their own branch against the base, so the merged tree carries none; the coordinator's one check after the landing reads F's result on it (section 6, "After the landing"). The moved tests meet S's and B's library changes only through operators that the rule kept out of the move.

## 5. The candidates, and what waits

### What the record owes

The planner's brief, piece by piece, with its home here.

- **The target, batch B0, K1, loaded to the brim, no timing:** section 2, "The go" and "The target"; section 4, K1; "The measures".
- **K1 by the byte oracle across two builds and the suites, with no test first (the curator's word of 2026-12-16, which declines the brief's JUnit first):** section 4, K1, steps 4 and 5; the oracle's path rule (the frames probe, "Commands") in step 4; R-1484's exclusion wherever the oracle is named.
- **F1477a, not F1477b; its oracle's 8 classes and 887 against 894; the check that it touches `ManglingClassWriter.java` only and K1 does not:** section 4, F; fork X1; section 2, "What this record changes in the composition"; items 670 and 671 among the questions not decided.
- **The rename (R-1473; P-188, P-189), sharing nothing with K1's files:** section 4, S; its `INVERSE` half found done.
- **R-797 in P-58's form, test first, before any respelling of R-348's lines, none of which is here:** section 4, B.
- **One or two test-move rungs from probe X, sliced, the four harvest tests excluded:** section 4, M1 and M2; section 3, "The move's rule, for M1 and M2"; the pieces not taken in section 2.
- **Each rung classified by phase, and the landing's append to `rungs.csv`:** section 1's `phase` field; section 6, "For the record-landing workflow".
- **The drift check in the skeptic prompts of K1 and F:** section 3, "The drift check, for the skeptics of K1 and F"; each section's "For the skeptic"; their `checks` lists.
- **K1's landing carries the skill task:** section 4, K1, "For the landing"; section 6, "For the skill writer".
- **K1's brief carries the jar comparison's path rule:** section 4, K1, step 4.
- **The curator's principles quoted where needed:** section 3, "The curator's principles this batch carries"; K1's mission; section 4's opening paragraph for the November-17th test.
- **No timing:** section 2, "The measures"; section 4's opening paragraph. No rung's document asks for one: the rung table's K1 and F1477 rows name their measures as the oracle and the fall-back list.
- **The sections for the curator:** section 2.
- **Item 673, answered; the flag on from the base:** section 2, "The go" and "The measures"; section 4's opening paragraph; section 6, "Before the launch".

### The rows, one by one

- **Closed by the batch, where its rungs land:** R-1477 (F, with its test), R-1473 (S, with `ComparisonSqcapWalk`), R-797 (B, with `SaturatingOperatorsWalk`).
- **Rewritten or noted by M2:** R-343 (its reproducer, `XXXExportVarRungX`) and R-514 (its reproducer, the moved `XXXStridedRangeRungT` no longer pinning its prelude text: a new reproducer or `none`), R-1000, R-661 and R-701 (each a note naming its moved test), rows 73, 320, 330, 344 and 604 (the moved paths they name), R-1277, R-747 and R-1482 (each a note naming its one-library expected failure where M2 makes one).
- **Applied, not changed:** R-1484, excluded from every byte check (item 672's default); R-1299, the cascade's trigger that the move's rule keeps out; R-348, whose lines wait for a rung after B.

### Rows filed by plan

None. The planner found no defect that the record does not hold; the gate's count rule (section 6, "Before the launch", step 2) is a step of the coordinator's tools, not a row.

### Left out, each with its home

- **The rest of the rung table:** batch B1's C1, S1, SA, K2, K3 and K4, and the batches after it. Home: `representation-design/00-rungs.md`; PLAN, phase 6.
- **F1477b, the raise of the class-file version, and the no-load registry (F1477c and F1477d):** they wait for items 670 and 671. Home: the rung table's row F1477; the review queue.
- **The expected failures of `compiler_tests/` whose pinned failure stands under the one library, about 300 by the rule's count:** each must have its failure read against its row before it moves. Home: a move rung of a later batch; PLAN, phase 4, step 4.
- **The compiled tests that a line of the record or the skills names by file, about 560 of `compiler_tests/`:** their move carries the citations' rewrite, which the landing makes. Home: a move rung of a later batch, with the record-landing's routing.
- **The prelude's tests that need a respelling** (probe X's classes a1 to a3, c and d: R-348's operators, prelude-only names and declarations, pinned diagnostics, prelude-only types, value differences), the `CompilerSystem` importers (class b) and the prelude's own files (class b2). Home: PLAN, phase 4, step 4, the names work and the deletion.
- **R-348's respelling,** after B lands. Home: PLAN, phase 4, step 4; R-348.
- **The four harvest tests, `library_tests/ShiftTest`, `ShiftTest2`, `AverageTest` and `compiler_tests/IntSemanticsRungB`:** they wait for items 663, 664 and 666. Home: the review queue, "Before the prelude's deletion rung".
- **The prelude's deletion:** it waits on the harvest gate (P-37; items 663 to 669). Home: PLAN, phase 4, step 4.
- **The monitor's unwiring:** done at `8bb9839cad` before this batch, no rung.
- **The benchmark suite, every timing, and the baselines under the compact headers:** the curator's word of ~16:4x UTC on 2026-12-15. Home: the suite's own batch; the boot note's standing items.
- **The three pinning programs that the curator queued on 2026-12-14** (the 4,192 weights in an immutable array; `tabulate` from the pedigree draws with the knob forcing splits; SplitMix64 and LXM against the JDK): where they go is his open question (the pre-launch inventory, section 7, question 2); their correctness halves could ride a later batch as filler. Home: PLAN, phase 6, "The measures".
- **Rung NC, the compact name encoding (P-194):** its earliest batch is B2, after K1 and C1. Home: the rung table's row NC.

### The open rows of the rungs' files, by P-180

Each rung lists in its report the open rows that cite the files it edits and says why each stays (fork X3). The planner's reading, `ledger.py find --open --all --cites FILE` at `9138d2f6d0`:

- **`compiler/codegen/ManglingClassWriter.java`** (F): R-1477, which F closes.
- **`compiler/NamingCzar.java`** (K1): R-675, R-320, R-365, R-339, R-845 and R-995, each its own mechanism (names, the linker, the foreign tables), none tuple spreading.
- **`compiler/codegen/CodeGen.java`** (K1): 36 open, R-1255, R-406, R-320, R-375, R-594, R-1212, R-1257, R-1310, R-1389, R-1420, R-1422, R-352, R-353, R-526, R-304, R-377, R-701, R-964, R-995, R-1001, R-1055, R-1067, R-1070, R-1088, R-1106, R-1203, R-1204, R-1217, R-1218, R-1219, R-1230, R-1245, R-1251, R-1344, R-1345 and R-1475, each its own mechanism, as `CLIMB-BATCH-41.md`'s section 5 groups them; R-1001 and R-1055 touch the tuple convention at a call and stay, since K1 changes no behaviour.
- **`compiler/OverloadSet.java`** (K1): R-509, R-854, R-499, R-538, R-724, R-851, R-1212, R-1354, R-1437, R-1086 and R-1228, each its own mechanism.
- **`runtimeSystem/Instantiater.java`** (K1): R-1056. **`runtimeSystem/MethodInstantiater.java`** (K1): R-408, R-446 and R-1483. **`compiler/nativeInterface/FortressMethodAdapter.java`** (K1): R-368 and R-1250. **`VarCodeGen.java` and `InstantiationMap.java`:** none open.
- **`Library/FortressLibrary.fsi` and `.fss`** (S and B; 52 and 66 open, many citing both): none taken beyond the batch's work but R-1473 (S) and R-797 (B); R-462, the comparison against `Unordered` in the traits that S renames but at another operator, stays, its rule undecided by its own notes; R-348 stays (B).
- **`Library/RangeInternals.fss`** (S): R-416, R-659, R-719, R-1474 and R-1472, each its own mechanism.
- **`ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi` and `.fss`** (B): R-797, which B closes, and R-928, R-524, R-363, R-374, R-913, R-82, R-1231, R-880, R-1000, R-1092, R-849, R-865 and R-1293, each its own mechanism.
- **`ProjectFortress/compiler_tests/Compiled17ee.fss`** (S): R-1470, a static parameter named `Self`, which stays.
- **The moved test files** (M1 and M2): by the move's rule's clause 5 no row names M1's files or M2's corpora's; the four gaps' files are named by rows 73, 320, 330, 343, 344, 514 and 604 and by F-22, F-120, F-122 and F-496 (the fresh reader's grep, `coordinator/climb-batch-42-review.md`, check 26), which M2's `record.md` lists for the landing, with R-514's new reproducer or `none`.

## 6. How it is run

The batch runs on the workflow of climb batches 22 to 41: `coordinator/climb-batch-workflow.js` and its manual. Section 4 is each worker's brief word for word; section 1 holds the rest of the manifest.

### The generator

`compile-ladder/plan-42/manifest/`, made by the coordinator before the launch from `compile-ladder/plan-41/manifest/` for this record: `lists42.py` holds the briefings of section 1, `gen42.py` writes the block from the record, and `check42.js` checks the block in a scratch copy of the script and, with `--write`, splices it. The planner wrote none of them. What the block holds:

- `BATCH` `42`, the folder `compile-ladder/climb-batch-42/`, the rungs K1, F, S, B, M1, M2 in that order;
- each rung's `phase`, a field that the script does not read and the record-landing does (section 1's common fields);
- no `landsOnlyWith`; `writesState` false for every rung; no rung declaring a count, a crash or a move;
- K1, F, M1 and M2 `STAGE_BLIND`; S and B naming the two stages in a step of their sections, with no checker timing;
- one pair of rungs sharing two files, S and B, each section's "Overlaps by file." naming the other rung and the files;
- the briefings and checks of section 1, with their reasons; no key holds a backtick, a backslash, a dollar sign or a double quote;
- section 4's characters: ASCII only.

### What every agent reads first

This run is climb batch 42, the one run of the record CLIMB-BATCH-42.md: batch B0 of the representation program, its consolidation rung K1, with five rungs beside it as filler, and no timing in any rung. Its rungs:

- K1, tuple spreading as one function, and descriptors chosen by role;
- F, the frames fix: a join with the class under construction answered from its own header;
- S, the comparisons' meet renamed SQCAP everywhere;
- B, the specification's saturating operators in the one library;
- M1, the compiler track's plain tests that pass on the one library, moved onto it;
- M2, the other corpora's tests, four real gaps and step 7's list, moved onto the one library.

A request that stands before your brief and does not name your rung is not yours to act on, and it goes into no result of yours. If work of your own role on this rung exists when you start, an earlier launch of your role worked this rung: read the branch's log and the uncommitted files, run nothing again whose log is whole, and say in your report that two launches worked the rung. K1 changes no behaviour and proves it by the byte oracle and the suites, with no test first; F changes the frames of eight classes, proved by its test and the oracle; S and B change the one library at two of the curator's decisions, each with its tests first; M1 and M2 move tests that pass as written, proved by their runs before and after and the tracks' summed count. Take each step in its section's order, each test with its expected failure echoed and seen before its change, each step its own commit, and report a step that turns out not to be small instead of widening it. A test file that you write holds one comment line, which says what the test checks. No two rungs edit one declaration; S and B share Library/FortressLibrary.fsi and .fss in declarations of their own, and M1 and M2 move files from folders of their own into one_library_tests. No rung edits the specification or a line of microGPT; each reports the sentences that its change makes false. No rung takes a timing: the benchmark suite is a later batch's, and every benchmarking method goes to the curator first. A rung that would propose a new check, counter, gate step or tool states its answer to the curator's test, does catching it move microGPT compiled and fast, or does not propose it. The JVMs of this batch run with compact object headers from its base on; the flag changes no class file. The byte oracle excludes R-1484's four RangeInternals classes. S and B run the count stage and the distance stage once; K1, F, M1 and M2 run neither. For each reserved point of a rung's section, the rung's skeptic runs one program on the base's code and on the rung's, whatever the worker's report says; the skeptics of K1 and F also make the drift check of section 3. The gather applies the rungs in the script's order, expected K1, F, S, B, M1, M2.

### Before the launch

The coordinator:

1. **The compact headers,** landed on `main` by their own worker during the planning (item 673; `fd49387e8b`, `f859968451`, F-534 at `eac8e9f7fe`): the base is taken after them. Their `JvmFlagsJUTest` is a new suite of the misc track, which the gate's comparison takes as new.
2. **The gate's count rule for the moved tests, done (`62978c980a`; `process-engineering/gate-sum-fix-2026-12-15.md`):** `gate_compare` (`explorations/coordinator/tools/gate-functions.sh:67-90` after that commit) compares the four compiled tracks, `fast-compiler/CompilerJUTest`, `fast-othercompiler/OtherCompilerJUTest`, `fast-library/LibraryJUTest` and `fast-onelibrary/OneLibraryJUTest`, by the sum of their counts for its `COUNT DOWN` line, as its `key` function already sums the `system-<i>` shards; each suite's failures and an empty suite stay red per suite. Without it the gate is red by design on M1's and M2's moves. The sum keeps its value under a move, since the harness makes one JUnit test of each step key and each run of a test file wherever the file stands (`ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:1195-1230`), and the movers change no step key. The manual's "Gate", step 5, carries the sentence. Nothing remains to do here but read the gate's `COUNT SUMMED` line against the move rungs' counts.
3. **The check of this record by a fresh reader on Fable,** its changes in place, with a go in advance (`references/batch.md`, "The go").
4. **The forks:** item 672 at its default; no new item to file.
5. **The generator,** its checks and the splice, as the manual's "Before the launch", step 4, gives them: `lists42.py`, then `gen42.py` and `check42.js`, then `check42.js --write`; each key of section 1 checked again with `facts-extract.sh --check` on the base, REC's on this record as committed. The base is `main`'s head after the splice's commit.
6. **The base build:** `/home/user/fortress-base42` stands built at `6bd65e9026`, this record's first commit, whose code is identical to `main`'s head: every commit after it touches `explorations/` only. Before the launch the coordinator checks the worktree out at the base hash of step 5, so that the base build is at that commit as the manual asks (`git -C /home/user/fortress-base42 checkout --detach <base>`), and confirms it clean (`git status --porcelain` empty); nothing needs rebuilding while the code between the two commits is the same (`git diff --stat 6bd65e9026 <base> -- ProjectFortress Library bin build.xml` prints nothing). `/home/user/fortress-base41` does not serve, since the compact headers' commit changes `bin/` and `build.xml`. Its trial seed (the manual's step 3). K1's and F's oracles compile from it cold.
7. **The gate's comparand:** climb batch 41's, which `last_landed_summary` names (`compile-ladder/climb-batch-41/gate/summary.txt`), its figures in "The gate", below.
8. **The disk:** 13 GiB or more free for six rungs, the script's floor (1.5 GiB a rung plus 4); `df -P /home/user` showed 36,030,496 blocks of 1,024 bytes available at the planning, which the `cloud-container` skill warns can mislead. K1's and F's oracles each hold two cold caches of the one library, a few hundred MB each, under their worktrees' `tmp/`. `git status --porcelain` empty in the main tree.
9. **The spend:** `spend.py` and the panel read, the arithmetic of section 2, "Cost and time", brought to the hour, and told to the curator with the launch ask.
10. **R-348's spellings kept out of the moves:** in the compiler's prelude ⊞ wraps and ∔ saturates, the reverse of the specification and the one library (R-348). A compiled test that uses either spelling would flip under the one library. The coordinator checks that neither M1 nor M2 can move such a test: a grep of `compiler_tests/`, `other_compiler_tests/` and `library_tests/` for the prelude's saturating and wrapping operators, by name and by glyph (`BOXPLUS`, `BOXMINUS`, `BOXDOT`, `BOXTIMES`, `BOXCROSS`, `DOTPLUS`, `DOTMINUS`, `DOTTIMES`, `DOTCROSS`), in each test's programs and in the components and apis that it imports from its folder, each hit read against the move's rule, clauses 2 and 3. Any such test that the rule would let move is listed, by file and operator, and kept out of the move before the launch.
11. **The launch from a turn that no message of the curator's started,** a check-in's turn, and **check-ins** for about 11.5 hours, the bound of "Cost and time", 45 minutes apart, in `<scratchpad>/batch42/checkins.txt`.

### The launch arguments

`Workflow({scriptPath: 'explorations/coordinator/climb-batch-workflow.js', args: {base: '<the full hash of main after step 5>', baseBuild: '/home/user/fortress-base42'}})`. The arguments are kept byte for byte.

### The gate, and what it should show

The comparands are climb batch 41's, in `compile-ladder/climb-batch-41/gate/`, its figures read there at the planning: 4,391 tests in 75 suites, none failing, among them `CompilerJUTest` 2,114, `OneLibraryJUTest` 243, `OtherCompilerJUTest` 263, `LibraryJUTest` 86, `ParserJUTest` 191, the four system shards 1,048 and `SpecDataJUTest` 130 (`summary.txt`); 72 of 72 atomic runs `PASS`; the count 0 and the distance 0, each with `#crash none`; step 7's list 408 programs, all passing; microGPT's quick checks 7 of 7 each under walk and compiled.

- `testFast`: the compiler, othercompiler and library tracks lose the moved tests, and the onelibrary track gains them, with S's, B's and M2's new tests; the four tracks' sum rises by the batch's new tests only (step 2 above). One suite is new in the misc track, F's JUnit test.
- `testSystem`: S's promoted walk test and B's new one.
- The atomic runs: unchanged, the script's two lists, whose programs the move's rule keeps in place.
- Step 7: 107 lines under the one library where they stood under the prelude, each passing, by M2's run of them; S's and B's new walk tests tried under both libraries, B's failing under the prelude by R-348's reversed spellings, which is only counted. No program leaves the list.
- The checker count: 0; the distance: 0, `#crash none`; reported, never red.
- The team demos at the gather. At the commit stage, microGPT's quick checks under walk, 7 of 7 each, their pair against the base build taken with the compact headers on both sides, and compiled on the one library, 7 of 7 each.

### The ledger

New rows go into the ledger only through `ledger.py add`: none filed by plan; a rung's `NEW-<rung>-<n>` by the gather.

- **Closed:** 1477 (F), 1473 (S), 797 (B), where their tests pass.
- **Rewritten or noted:** R-343's and R-514's whole new lines, the notes of R-1000, R-661, R-701, R-1277, R-747 and R-1482, and the moved paths in rows 73, 320, 330, 344 and 604, as M2's `record.md` gives them.

### After the landing

- **F on the merged tree:** one run of `CC64MandelbrotStored` compiled on the one library from the landed build, with `-Xlog:verification=info`: no `Fail over` line, where climb batch 41's tree gave seven. A run of one program, not a timing.
- **The byte oracle's expected figures for batch B1's consolidation rungs:** the stored program stamps 887 classes on the landed tree, not F-354's 894, the fall-back list is empty, and R-1484's four `RangeInternals` classes stay left out until that row is fixed.
- **PLAN:** batch B0's line in the landed form, and its lines moved to `PLAN-history.md`; PLAN's "Next" names batch B1, with the rung table's B1 less P-189's rename, which this batch took.
- **The review queue:** item 672 stays open at its default or closes at the curator's word; no new item.
- **The post-batch review.**
- **No measurement:** the speed of the compiled step after the landing waits for the benchmark suite's batch.

### For the record-landing workflow

- **`process-engineering/record-growth/rungs.csv`:** the record-landing appends one row for each landed rung, `batch 42,<landing commit>,<landing UTC>,<rung>,<phase>,<label>`, its phase from section 1 and its label a few words of its title, counted from the batch's `RECORD.md`, its list of the rungs that landed, never from this record (the rung classification's rule, `process-engineering/record-growth/rungs-classification.md`, "Rules for the skills"). By `coordinator/BOOT.md`, "Owed still", the rule is not wired in `tools/record-landing/` yet: the coordinator wires it before the landing, or the landing's routing appends the rows by hand. Expected: K1 and F at phase 6; S, B, M1 and M2 at phase 4.
- **No rung edits a FACTS or POSITIONS entry.** After the landing, these name a closed row as open or state what the batch changes: F-378 and F-354 (K1: the one function, and the first oracle across two builds); F-521, F-536 and F-354's stamped count (F); F-522's prelude-only names (S); F-130 and P-73's sentence on the saturating operators (B); F-522 and F-496, the prelude's tracks and step 7's counts (M1, M2).
- **The FACTS citations that the moves change:** none of M1's, by the move's rule's clause 5; the four gaps' files, which F-22, F-120, F-122 and F-496 name and M2's `record.md` lists with their new paths; the rows' lines through M2's `record.md`.

### For the skill writer: the passages of `fortress-repo` this batch makes false or needless, and the one it owes

The batch writes no skill text. After the landing, the record-landing workflow's skill writer writes these, each as on `9138d2f6d0`, found by its words.

- **The task that K1's landing carries:** `references/compiler.md` gains the landed architecture, at the curator's proposal of about 11:5x UTC on 2026-12-14 (`coordinator/HELD.md`): tuple spreading, the flatten, is one function, its class and its roles named; a new site where code chooses a value's representation, outside the sites that the design documents name, is a defect. From K1's `record.md`, "Revival change".
- `references/compiler.md`, the passage that begins "The class loader rewrites a template's bytes with ASM" (`:102`): the seven classes' wrong frames and the fall-back are gone where F lands, and "Do not raise the version." loses its ground; the version waits for the curator's answer (items 670 and 671).
- `references/compiler.md`, the prelude's bullet "Its `BOXPLUS`, `BOXMINUS`, `BOXDOT` and `BOXCROSS` wrap." (`:51`): the one library's saturating operators now exist, where B lands.
- `references/tests-writing.md`, "Where a test goes, and how it passes", the bullet on `one_library_tests/`: it now also holds the team's compiled tests moved onto the one library (M1, M2).
- Queued already, not this batch's (`coordinator/BOOT.md`, "Standing items"): the rule that a comparison of jars across two trees replaces the trees' paths first, which K1's brief carries meanwhile.
- Any other sentence that names a closed row of this batch, found by the rows' numbers at the landing.

## 7. Files cited, with their links

- Records: [POSITIONS.md](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/POSITIONS.md), [FACTS.md](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/FACTS.md), [PLAN.md](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/PLAN.md), [the gap ledger](https://github.com/palimondo/fortress/blob/main/explorations/fortress-gap-ledger.md), [the rung table](https://github.com/palimondo/fortress/blob/main/explorations/representation-design/00-rungs.md), [design document 1](https://github.com/palimondo/fortress/blob/main/explorations/representation-design/01-table-and-codegen.md), [CLIMB-BATCH-41.md](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/CLIMB-BATCH-41.md), [climb-batch-workflow.md](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/climb-batch-workflow.md), [the pre-launch inventory](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/process-engineering/pre-launch-inventory-2026-12-15.md), [BOOT.md](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/BOOT.md), [HELD.md](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/HELD.md), [the review queue](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/review-queue.md), [climb batch 41's review](https://github.com/palimondo/fortress/blob/main/explorations/reviews/batch-41-review.md).
- Probes and reviews: [the compiler architecture review](https://github.com/palimondo/fortress/blob/main/explorations/reviews/compiler-architecture-review-2026-12-14.md), [the frames probe](https://github.com/palimondo/fortress/blob/main/explorations/perf-probes/frames-probe/REPORT.md) and [its patch](https://github.com/palimondo/fortress/blob/main/explorations/perf-probes/frames-probe/a-current-class.patch), [probe X](https://github.com/palimondo/fortress/blob/main/explorations/perf-probes/switchover-inventory/probe-x/REPORT.md), [the switch-over inventory](https://github.com/palimondo/fortress/blob/main/explorations/perf-probes/switchover-inventory/REPORT.md).
- Code: [NamingCzar.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java), [CodeGen.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java), [OverloadSet.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java), [Instantiater.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/runtimeSystem/Instantiater.java), [InstantiationMap.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/runtimeSystem/InstantiationMap.java), [ManglingClassWriter.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/compiler/codegen/ManglingClassWriter.java), [FortressLibrary.fsi](https://github.com/palimondo/fortress/blob/main/Library/FortressLibrary.fsi), [FortressLibrary.fss](https://github.com/palimondo/fortress/blob/main/Library/FortressLibrary.fss), [RangeInternals.fss](https://github.com/palimondo/fortress/blob/main/Library/RangeInternals.fss), [FortressBuiltin.fss](https://github.com/palimondo/fortress/blob/main/ProjectFortress/LibraryBuiltin/FortressBuiltin.fss), [gate-functions.sh](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/tools/gate-functions.sh), [the step 7 list](https://github.com/palimondo/fortress/blob/main/explorations/compile-ladder/gate/suite-compiled.tsv).

## 8. For the coordinator: two lists

### Questions of the record's form, and corrections

- **The brief's commit for the monitor's unwiring** names `b1570285a9`, a PLAN commit; the unwiring is `8bb9839cad` ("The struck library monitor unwired from gate step 9 and its tool retired"), as the boot note says. The record cites `8bb9839cad`.
- **The brief's rename piece** names `INVERSE` to `CONVERSE`; it landed with climb batch 41's rung P (P-188), and `git grep -w INVERSE` outside the compiler's sources prints nothing. S takes `SYMMETRIC_PARTIAL` to `SQCAP` alone.
- **`record-growth/per-batch.csv` holds no tokens:** its columns are the record's growth per batch. The cost section takes its rates from the post-batch reviews' measurements (`reviews/batch-41-review.md`, sections 7 and 8). A column of tokens written per batch, filled from the reviews, would let the next planner read them in one place; the coordinator's to weigh against the November-17th test.
- **The gate's count rule** (section 6, "Before the launch", step 2): the coordinator's process change, which the moves need, landed at `62978c980a` after this record's first commit; without it the first gate would have been red by design.
- **The forward rule on `rungs.csv`** is half wired by this record (the `phase` field); the record-landing's append is not (section 6, "For the record-landing workflow").
- **The rung table and PLAN after the landing:** the rung table's "Batch B0", "F1477 in B2" and B1's list, and PLAN's phase 6 "The batches", name B0 as K1 alone, F1477 in B2 and P-189's rename in B1; the landing's routing brings them to the landed batch.
- **The principles review:** the four lines that section 3 quotes are held-list candidates; where the curator's review lands them in POSITIONS before the launch, the briefs' keys can name the entries.

### What the next batch would take, in the rung table's order

1. Batch B1: C1 (the table, which takes K1's function into its run-time core), S1 (A1's default, item 675), SA, K2, K3 and K4, their byte oracles expecting the stored program's 887 stamped classes and an empty fall-back list, R-1484's four classes left out until that row is fixed.
2. Beside it, as filler: the next move rung, the expected failures of `compiler_tests/` read against their rows, and the cited tests with their citations' rewrite at the landing; R-348's respelling, now that B has landed; F1477b and the registry where items 670 and 671 call for them.

## 9. The planner's reads

No probe ran and nothing was built: the planner read the record, the code and the probes' results at `9138d2f6d0`.

- **The sites:** each line that section 4 cites, by `grep -n` and `sed` at `9138d2f6d0`; `git grep -nw SYMMETRIC_PARTIAL` (42 lines in six files outside `explorations/`) and `git grep -w INVERSE` (nothing outside the compiler's sources); the call shapes of the five descriptor functions in `CodeGen`, `OverloadSet`, `VarCodeGen` and `FortressMethodAdapter` (53, 24, 22, 5 and 5); `ManglingClassWriter.java` naming none of them.
- **The frames patch:** `git apply --check explorations/perf-probes/frames-probe/a-current-class.patch` on `main` succeeds; its one file is `ManglingClassWriter.java`.
- **The move's sizes,** by a scratch script over probe X's `classes-b8fccfd90d.tsv` and each corpus's test files, with the rule's clauses 1 to 4 and 7 and a grep of FACTS, POSITIONS, the ledger, PLAN, the review queue, the rung table, the boot note, the held list and the skills for each file's name: `compiler_tests/`, 1,202 test files, of which about 123 hold a failing program, 13 a concurrency program, 3 an operator of clause 3 and 558 a cited file, leaving about 198 plain and 306 expected failures; `other_compiler_tests/`, 39, leaving about 28; `library_tests/`, 23, leaving about 4. The script mapped programs to test files by each `tests=` line and probe X's program names, so the counts are estimates; the rungs count by the rule.
- **The citations:** the record's files name about 233 distinct files of `compiler_tests/` (FACTS), 434 (the ledger), 37 (PLAN) and 12 (the review queue), and the skills 86, by a grep of `compiler_tests/<name>`.
- **The spend's arithmetic,** by a scratch script over every transcript under `~/.claude/projects/` changed since the reset, each usage record counted once by message id, by its timestamp: from 10:00 UTC on 2026-12-11 to 19:25 UTC on 2026-12-14, 50.17M written on Opus (agents 44.56M, the coordinator 5.61M), 4.94M on Fable (agents 2.11M, the coordinator 2.83M), 1.76M on Sonnet; from 19:25 UTC on 2026-12-14 to midnight, 2.80M on Opus, 0.81M on Fable (the coordinator), 0.08M on Sonnet; from midnight to 17:3x UTC on 2026-12-15, 3.24M on Opus, 1.52M on Fable (agents 0.28M, the coordinator 1.24M). Written is input plus cache creation, as `spend.py` counts it.
- **The disk:** `df -P /home/user`, 36,030,496 blocks of 1,024 bytes available; `git worktree list`: the main tree, `/home/user/fortress-base41` and `/home/user/fortress-transcripts-blinded`.
- **Defects:** none new. **Decisions:** the composition and the forks of section 3, each at its default.
