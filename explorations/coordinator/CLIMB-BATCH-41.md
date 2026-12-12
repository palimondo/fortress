<!-- The record of climb batch 41, one run, for the coordinating session, the curator and the batch's workers: microGPT's three programs compiled and run on the one library, their quick checks 7 of 7 with no workaround, and the naive costs of the compiled step removed, by PLAN's order (P-33, phase 4, step 2, its second target; phase 6's measured costs) at the curator's word of 07:59 UTC on 2026-12-11 ("pack the next batch to the rim ... so that we get everything compiled ... all the 3 programs compiled and running relatively fast-ish") and his choice of one run ("I'm still leaning 1 run with everything"). Six rungs, no two of them editing one declaration: K, the code generator's dispatch through a later supertrait and a table at each call at an opened size (R-1435, R-1457, R-1460, R-1455 where small, and the two full checks' one line each, R-1463); C, the checker's capture of a static parameter's name (R-1436, R-1458, R-470 where small); A, the grammar's templates under the compiled checker and the expansion's parentheses (R-1063, R-1441, R-291, R-1202, R-290 and R-1177 where small); T, the compiled run time's arms run in line where nothing forks, each in its place in the pedigree (R-1461; P-187, P-176); P, the prelude's two designs that the curator moved into the one library, CONVERSE (P-188) and the deterministic random numbers on both paths (P-187); G, one grain knob for the scalar ranges, the strided ranges and the matrix product (P-186; R-609 and R-522 where small). -->
<!-- History. Drafted 2026-12-11 and 12 by the planning worker of climb batch 41, on Opus, on the branch `plan-41-2026-12-11` cut from `main` at `2f5f914eec`, with `main` merged at `45684610cc` for P-188 at the coordinator's message; the batch's base build is `/home/user/fortress-base41`, detached at `734c73269f`, `main`'s head when the planning began, whose code equals climb batch 40b's landing `f0dc7e8ab3` and the probes' tree `f3a61e53ab` (`git diff --stat f3a61e53ab 734c73269f -- ProjectFortress Library` prints nothing). Every line citation of this record is of `734c73269f`. -->
<!-- The go. The curator, 07:59 UTC on 2026-12-11, quoted above, and his choice of one run with everything, since the probes measured each fix on patched trees; his decisions of the same day: P-186 (one run-time grain knob), P-187 (`drandom` and `drandomZZ32` into the one library, with the pedigree), P-188 (`INVERSE` renamed `CONVERSE` everywhere, sent by the coordinator after the brief). Two forks are consequential and the batch builds their defaults (section 3). -->
<!-- Sources: the planner's brief, `compile-ladder/plan-41/planner-brief.md`; the probes `compile-ladder/plan-41/probes/r1435/REPORT.md`, `r1436/REPORT.md`, `apl-compiled/REPORT.md` and `prelude-harvest/REPORT.md`, `perf-probes/naive-costs/REPORT.md` and `perf-probes/microgpt-compiled/REPORT.md` (section 8, the matrix product's leaf); the planner's own probe, `compile-ladder/plan-41/probes/composition/notes.md`; climb batch 40b's review, `reviews/batch-40b-review.md` (section 6, Part 1, Part 2's process findings 1 to 3, Part 4); PLAN's phase 4, step 2, phase 5 and phase 6; POSITIONS P-33, P-37, P-87, P-175, P-176, P-180, P-186, P-187, P-188; FACTS F-350, F-356, F-456, F-474, F-488, F-489, F-490, F-491, F-492, F-493; `CLIMB-BATCH-40.md`, run 2's sections, its form; the manual `climb-batch-workflow.md`, "The manifest and the scatter", "Preparing a batch record" and "Before the launch". -->
<!-- The planner's reads and runs: each row's whole text by `facts-extract.sh`; each site that a rung's fix edits, by `grep -n` at `734c73269f`; the specification by `grep -rn` for each row taken (no sentence names one); `ledger.py find --open --all --cites` for each file a rung edits; the base build; the composition probe in two trees seeded from it (section 9). -->

# Climb batch 41

## 1. The manifest, rung by rung

The batch's generator writes the manifest from this section. Each rung's `section` is its section 4 heading, word for word without its backticks. The batch is one run, climb batch 41, with the six rungs K, C, A, T, P and G in that order. A rung's id is a capital letter. No two rungs edit one declaration, method, trait body or operator; three pairs of rungs edit one file each, each in declarations of its own (section 4, "The rule the rungs keep"). The expected minutes order the scatter only. REC stands for `doc:explorations/coordinator/CLIMB-BATCH-41.md#`, SPEC for `doc:Specification/`, and SRC for `code:ProjectFortress/src/com/sun/fortress/`. A briefing key marked (check) is also in the rung's `checks` list, which its skeptic, a judge and a repair round read. Every key was checked with `facts-extract.sh --check` on this branch, each key matching one place, REC's on this record as committed.

| id | slug | title | expected minutes |
|---|---|---|---|
| K | `rung-compiled-later-supertrait-dispatch` | The code generator's dispatch through a later supertrait, and a table at each call at an opened size | 230 |
| C | `rung-checker-static-name-capture` | The checker's capture of a static parameter's name | 190 |
| A | `rung-grammar-templates-compiled` | The grammar's templates under the compiled checker, and the expansion's parentheses | 220 |
| T | `rung-compiled-arms-in-line` | The compiled run time's arms run in line where nothing forks | 260 |
| P | `rung-library-prelude-designs` | The prelude's two designs in the one library: CONVERSE and the deterministic random numbers | 300 |
| G | `rung-library-grain-knob` | One grain knob for the ranges, the strided ranges and the matrix product | 250 |

Fields common to the six rungs:

- **path:** `/home/user/fortress-<slug without its rung- prefix>`, as `/home/user/fortress-compiled-later-supertrait-dispatch`; **branch:** `wip/<slug>`.
- **writes state:** T and P; the others no. T changes the compiled run time's tasks and P walk's, both the pedigree that a task carries, so their skeptics run each program at one thread and at four.
- **joins the gate:** none: every new or promoted test is in a gated folder. **expected moves:** none.
- **lands only with:** none. Every rung lands on its own: each rung's tests pass on its own tree, and they meet on the merged tree (section 4, "The rule the rungs keep").
- **its test is the stage:** no. **the stages:** C, A, P and G run the count stage and the distance stage once on their final trees, as a step of their sections: C and A edit the checker's Scala, so they time the checker too, and P and G edit the one library, which both stages read; K and T run neither and list their files (`STAGE_BLIND`): their edits are in the code generator, the compiled run time and two of microGPT's check programs, which the stages do not read.
- **expected checker count:** none declared; the count stays 0 and the distance 0 with `#crash none`, as the last landed gate leaves them (F-53). **expected checker crash:** none.

### K
- **slug:** `rung-compiled-later-supertrait-dispatch`
- **worktree:** `/home/user/fortress-compiled-later-supertrait-dispatch`
- **section:** `K. The code generator's dispatch through a later supertrait, and a table at each call at an opened size: an overload reached through a supertrait not the first, its generic half, a fresh instance table at each call at an opened size, an RTTI at a computed size, and the full checks' one line (R-1435, R-1457, R-1460, R-1455 and R-1463)`
- **blurb:** C4's compiled wall and the largest naive cost of its step: a class extends only its first supertrait's class and writes a dispatch only for names its type declares, so CompactFullRange2D's bounds compare by Range's body, false, and m[:] := n fails (R-1435, R-1457); and openedSizeCall makes a fresh instance table at every call at an opened size, so each call goes to the class loader, 21 % of C4's step (R-1460). Both fixes are written and tested in today's probes. Then the generic half of R-1457 where small, R-1455 where small, and the full checks' one ill-typed line each, after which C4's full check runs compiled. One row at a time, each with its test first.
- **points to report:**
  - Each row's fix as made, by file and member.
  - Each test, failing on the base and passing after; each expected failure promoted, by its old and its new name.
  - The library jars whose methods change, by `jar-methods.py`, against the R-1435 probe's 22 dispatch methods of RangeInternals.
  - The generic half of R-1457: its expected-failure test, and its fix or what stands in its way.
  - C4's quick check and full check compiled on the one library after your fixes, and the APL program's quick check where your tree lets it run: each verdict and first failure.
  - The two full checks' line, before and after, by file, and the walk check of both full checks.
  - Each row that turned out not to be small, with what you found and the row's whole new line.
  - Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).
  - The files you edited, for STAGE_BLIND; a file edited beyond those named.
- **briefing** (16 keys, 11 checks):
  - ledger:1435 (check): C4's wall, two ranges of one shape unequal compiled, which closes.
  - ledger:1457 (check): the general gap, an overload reached through a later supertrait; its plain half closes, its generic half where small.
  - ledger:1460 (check): a fresh instance table at each call at an opened size, 21 % of C4's step, which closes.
  - ledger:1455: an RTTI writer that takes no size computed from the object's sizes, which closes where small.
  - P-180: a defect fixed as the work goes, and its workaround dropped.
  - F-490 (check): the compiled class's dispatch, and the first supertrait.
  - F-456: a call at an opened size and how the code generator instantiates its callee.
  - SPEC `basic/overloading.tex#Overloading Resolution` (check): the most specific declaration runs, whatever the order of an extends clause.
  - SPEC `basic/expressions/if.tex#If Expressions`: an if without else has clauses of type (), the full checks' line.
  - SRC `compiler/codegen/CodeGen.java#    private Map<IdOrOpOrAnonymousName, MultiMap<Integer, Functional>> dumpOverloadedMethodChaining(String [] superInterfaces, boolean includeCurrent) {` (check): R-1435's site, the dispatch written only for the type's own names.
  - SRC `compiler/codegen/CodeGen.java#    private boolean openedSizeCall(_RewriteFnApp x, FnRef fn, Expr arg) {` (check): R-1460's site, the fresh table at the call.
  - `doc:explorations/compile-ladder/plan-41/probes/r1435/REPORT.md#4. The fix` (check): the probe's fix, its scope and its size.
  - `doc:explorations/compile-ladder/plan-41/probes/r1435/REPORT.md#8. What the fix leaves`: the generic half and its probe program.
  - `doc:explorations/perf-probes/naive-costs/REPORT.md#2. Cost (a): a fresh table of instances at every call at an opened size` (check): the cause, the team's static tables, the fix and its gain.
  - `doc:explorations/compile-ladder/plan-41/probes/composition/notes.md#3. The full checks and C5's check beside C4, on the same tree` (check): the full checks' line under the checker and its respelling.
  - REC `Forks the batch takes` (check): the defaults you build.

### C
- **slug:** `rung-checker-static-name-capture`
- **worktree:** `/home/user/fortress-checker-static-name-capture`
- **section:** `C. The checker's capture of a static parameter's name: a generic functional method's own static argument named like its type's parameter, a receiver's argument named like the method's own, and a written static argument's bound (R-1436, R-1458 and R-470)`
- **blurb:** C5's compiled wall: the checker instantiates a generic type's generic functional method in two substitutions by name, so an own static argument named like one of the type's parameters is captured, the call keeps no overloading, and the run dies naming a template that no jar holds, as C5's a v in Gpt.step does at e := c (R-1436); the probe's one substitution fixes it and C5's quick check runs 7 of 7. Then its sibling, a receiver's static argument named like the method's own parameter, refused (R-1458), and where small a written static argument checked against its bound at a top-level call (R-470). The count stage and the distance stage, with the checker's timing.
- **points to report:**
  - Each row's fix as made, by file and member.
  - Each test, failing on the base and passing after; each expected failure promoted, by its old and its new name.
  - C5's quick check and its check beside C4 compiled on the one library after your fixes: each verdict and first failure.
  - The count's and the distance's tables after your change, against the last landed gate's, and the checker's timing before and after.
  - Each row that turned out not to be small, with what you found and the row's whole new line.
  - Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).
  - Each sentence of the specification that your change makes false, before and after.
- **briefing** (12 keys, 9 checks):
  - ledger:1436 (check): C5's wall, a generic functional method's own static argument captured by the type's lifted parameter, which closes.
  - ledger:1458 (check): its sibling, a receiver's static argument named like the method's own parameter, which closes.
  - ledger:470: a written static argument at a top-level call unchecked against its bound, which closes where small.
  - P-180: a defect fixed as the work goes, and its workaround dropped.
  - F-474 (check): how a generic functional method of a generic type compiles and is named.
  - SPEC `basic/traits.tex#Method Declarations` (check): a functional method with static parameters of its own, in a generic trait or object.
  - SRC `scala_src/useful/STypesUtil.scala#  def isDynamicallyApplicable(overloading: Overloading,` (check): R-1436's site, the two substitutions.
  - SRC `scala_src/useful/STypesUtil.scala#  def inferLiftedStaticParams(fnType: ArrowType, argType: Type,` (check): R-1458's site.
  - SRC `scala_src/useful/STypesUtil.scala#  private def instantiateMethodApart(m: Method, as: JList[StaticArg]): Method = {`: the renaming apart that R-627's dotted form took, the precedent for R-1458.
  - `doc:explorations/compile-ladder/plan-41/probes/r1436/REPORT.md#3. The fix and its test` (check): the probe's fix, its test and its neighbours.
  - `doc:explorations/compile-ladder/plan-41/probes/r1436/REPORT.md#5. The sibling: a receiver's argument named as the method's own parameter` (check): R-1458's program and its place.
  - REC `Forks the batch takes` (check): the defaults you build.

### A
- **slug:** `rung-grammar-templates-compiled`
- **worktree:** `/home/user/fortress-grammar-templates-compiled`
- **section:** `A. The grammar's templates under the compiled checker, and the expansion's parentheses: the checker's walks of an api into its grammar, a template's parenthesized gap, a template naming the program's function, a typed lambda in a template, a whole template unparenthesized, and a name read through an Id gap (R-1063, R-1441, R-291, R-1202, R-290 and R-1177)`
- **blurb:** the APL program's two compiled walls before C4's: three of the compiled checker's walks of an api enter its grammar declaration, where a template gap of a concrete class is rebuilt from its null fields and crashes the checker (R-1063); behind it, the expansion drops the parentheses that a template writes round a gap, so the binding template arrives unparenthesized and the checker refuses the step's function expression (R-1441). Both fixes are written and tested in the APL probe. R-1063's test also compiles R-291's and R-1202's templates; then, where small, R-290's whole-template case and R-1177's name read through an Id gap. The count stage and the distance stage, with the checker's timing.
- **points to report:**
  - Each row's fix as made, by file and member.
  - Each test, failing on the base and passing after; each expected failure promoted, by its old and its new name.
  - The APL program's quick check compiled on the one library after your fixes: its verdict and first failure, R-1435 expected there on your tree.
  - The team's grammar programs under walk, before and after your change of the expansion, which both paths run.
  - The count's and the distance's tables after your change, against the last landed gate's, and the checker's timing before and after.
  - Each row that turned out not to be small, with what you found and the row's whole new line.
  - Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).
  - Each sentence of the specification that your change makes false, before and after.
- **briefing** (14 keys, 8 checks):
  - ledger:1063 (check): the checker's crash on a grammar api's Id gap, the APL program's first wall, which closes.
  - ledger:1441 (check): the binding template refused, the parentheses round a gap lost in the expansion, which closes.
  - ledger:291: a template naming the program's function, which closes with R-1063's test under the one library.
  - ledger:1202: a typed lambda in a template, which closes with R-1063's test under the one library.
  - ledger:290: a whole template unparenthesized, which closes where small.
  - ledger:1177: a name read through an Id gap, which closes where small.
  - P-180: a defect fixed as the work goes, and its workaround dropped.
  - F-492 (check): the checker's three walks of an api, and the Walker's template gap.
  - F-493 (check): a template's parenthesized gap at the parse and at the expansion.
  - SRC `syntax_abstractions/phases/Transform.java#    public Node forTemplateGapOnly(TemplateGap that,` (check): where the expansion gives a gap its value.
  - `doc:explorations/compile-ladder/plan-41/probes/apl-compiled/REPORT.md#2. Wall 1: R-1063` (check): the cause, the fix and its test.
  - `doc:explorations/compile-ladder/plan-41/probes/apl-compiled/REPORT.md#3. Wall 2: R-1441` (check): the cause, the fix and its test, and the walk runs.
  - `doc:explorations/compile-ladder/plan-41/probes/composition/notes.md#2. The base, and the four wall fixes together`: the APL program 7 of 7 compiled with the four fixes and no hack.
  - REC `Forks the batch takes` (check): the defaults you build.

### T
- **slug:** `rung-compiled-arms-in-line`
- **worktree:** `/home/user/fortress-compiled-arms-in-line`
- **section:** `T. The compiled run time's arms run in line where nothing forks: a parallel group asks before it makes a task, and an arm run in line keeps its place in the pedigree and its numerals' one value (R-1461, with P-187 and P-176)`
- **blurb:** the second naive cost of the compiled step: genParallelExprs makes every arm's task after the first before forkIfProfitable asks whether to fork, so where nothing forks, always at one thread, each arm's task is made, run in line and dropped, 10 to 12 % of C4's and C5's step at one thread (R-1461). The naive-costs probe's fix asks first and runs the arm in line under a stand-in that takes the task's pedigree at the group's start, so DeterministicRandom draws as before (the curator's P-187); you build it test first, with a program's own numerals made once in an arm that is now compiled twice (P-176). Then R-640 run once.
- **points to report:**
  - The fix as made, by file and member, and its size.
  - Each test, failing on the base and passing after, and the runs at FORTRESS_THREADS=1 and =4.
  - The pedigree: DrandomScheduleFreeCompiled at one thread and at four, before and after.
  - A program's own numeral coercion in an arm run in line: how many times it runs, before and after.
  - The compiled tests of groups, exits, atomic arms and forked arguments, run once on your final tree.
  - R-640 run once after your fix: its runs at four threads, before and after.
  - Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).
  - The files you edited, for STAGE_BLIND; a file edited beyond those named.
- **briefing** (13 keys, 8 checks):
  - `doc:explorations/compile-ladder/plan-41/rows-to-file.md#D-2: every arm after the first is made a task before it is offered` (check): the row that you close, R-1461, its runs and its probe.
  - P-187 (check): the pedigree stays, and an arm run in place keeps its place in it.
  - P-176 (check): a numeral at a place denotes one value, made once.
  - P-175: the compiled path forks a call's arguments and a group's arms, and the range stops at a grain.
  - ledger:640: a deep forked recursion that overflows a worker's stack at four threads, run once after your fix.
  - F-350 (check): how each path forks its groups, its tuples and its arguments.
  - SPEC `basic/evaluation/parallelism.tex#Threads and Parallelism`: implicit threads, and a group that completes abruptly.
  - SRC `compiler/codegen/CodeGen.java#    private void genParallelExprs(List<? extends Expr> args, Type domain_type, List<VarCodeGen> vcgs, boolean clearStackAtEnd) {` (check): the site, the arms' tasks made at the group's start.
  - SRC `runtimeSystem/BaseTask.java#    private static boolean unsafeWorthSpawning() {`: the question that forkIfProfitable asks.
  - `doc:explorations/perf-probes/naive-costs/REPORT.md#3. Cost (b): a task object for every arm, also where nothing forks` (check): the cause, the team's reasons, the fix and the pedigree's order.
  - `doc:explorations/perf-probes/naive-costs/REPORT.md#6. What a rung could take test first` (check): the tests that (b) needs and its open points.
  - `code:ProjectFortress/compiler_tests/DrandomScheduleFreeCompiled.fss#draws(d: ZZ32): ZZ32 =`: the pedigree's test, at four threads in the suite.
  - REC `Forks the batch takes` (check): the defaults you build.

### P
- **slug:** `rung-library-prelude-designs`
- **worktree:** `/home/user/fortress-library-prelude-designs`
- **section:** `P. The prelude's two designs in the one library: the comparison's flip named CONVERSE everywhere, and the deterministic parallel random numbers drandom and drandomZZ32, with the tasks' pedigree, on both paths (P-188 and P-187)`
- **blurb:** two of the compiler prelude's designs that the curator moved into the one library on 2026-12-11: the comparison's flip, which the one library spells INVERSE and the team's later word CONVERSE, renamed everywhere, so that the team's library_tests/ComparisonTest1 runs on the one library as written (P-188); then drandom and drandomZZ32, the team's last library design, a draw that mixes the current task's pedigree, so that it depends on the task's place in the fork tree and not on the schedule (P-187): declared in the one library over the helpers that the prelude binds, and run on both paths, so walk's tasks carry a pedigree too. The count stage and the distance stage once.
- **points to report:**
  - Each line renamed, by file, the team's lines among them, before and after.
  - ComparisonTest1 compiled on the one library, failing on the base and passing after, and any name it still lacks.
  - The declarations of drandom and drandomZZ32 as made, in the api and the component, and the helper's change.
  - Walk's pedigree as made, by file and member: where a child takes its place, and what a block or an element run in sequence takes.
  - Each test, failing on the base and passing after, on each path, at one thread and at four.
  - The value of the team's schedule-free sum under walk, beside the compiled path's 4114035 (fork R1).
  - The count's and the distance's tables after your change, against the last landed gate's.
  - Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).
  - Each sentence of the specification that your change makes false, before and after.
- **briefing** (12 keys, 8 checks):
  - P-188 (check): the comparison's flip named CONVERSE, and INVERSE renamed everywhere.
  - P-187 (check): drandom and drandomZZ32 into the one library, with the pedigree that they read.
  - F-350: how each path forks, which decides each task's place in its path's fork tree.
  - `code:Library/FortressLibrary.fsi#    abstract opr INVERSE(self): Comparison` (check): the first of the names that you rename, in the api.
  - `code:ProjectFortress/library_tests/ComparisonTest1.fss#component ComparisonTest1` (check): the team's test that then runs on the one library as written.
  - `code:ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss#drandom(i : RR64) : RR64 = jDeterministicRandomDouble(i)` (check): the prelude's binding that the one library takes.
  - SRC `nativeHelpers/DeterministicRandom.java#    public static double deterministicRandomDouble(double exclusiveMax) {` (check): the helper, which reads the compiled task's pedigree.
  - SRC `runtimeSystem/BaseTask.java#    public BaseTask(BaseTask parent) {` (check): the compiled pedigree, taken in the child's constructor.
  - SRC `interpreter/evaluator/tasks/BaseTask.java#    public BaseTask(BaseTask p) {`: walk's task, which has no pedigree yet.
  - SRC `interpreter/evaluator/Evaluator.java#    <T extends Expr> List<FValue> evalExprListParallel(List<T> exprs) {`: walk's elements in parallel or in sequence, by worthSpawning.
  - `code:ProjectFortress/compiler_tests/DrandomScheduleFreeCompiled.fss#draws(d: ZZ32): ZZ32 =`: the compiled test of the pedigree's schedule-freedom.
  - REC `Forks the batch takes` (check): the defaults you build.

### G
- **slug:** `rung-library-grain-knob`
- **worktree:** `/home/user/fortress-library-grain-knob`
- **section:** `G. One grain knob for the ranges, the strided ranges and the matrix product: the knob read on both paths, the scalar range's grain from it, the strided ranges' grain, the matrix product's leaf, and two strided-range rows (P-186, R-609 and R-522)`
- **blurb:** the largest cost of the compiled step and of walk's: the one library's matrix product recurses to single elements, about two thirds of the compiled step, and the strided ranges split to single elements too, while the scalar range stops at a constant grain of 16. By the curator's P-186, one run-time knob, read on both paths through nativeHelpers runtime.loopChunk(), sets the grain that the scalar ranges, the strided ranges and the product take: a dimension of at most N elements runs in sequence, N 16 where the knob is unset, and the product's leaf adds in the recursion's order, so no value moves. Then R-609 and R-522 where small. The count stage and the distance stage once.
- **points to report:**
  - The knob as made: its helper, its default, where each path reads it, and what a run of each path reads with the variable unset and set.
  - The leaf and the strided grain as made, by file and member.
  - Each test, failing on the base and passing after, on each path.
  - Each test of the compiled prelude that the knob's default reaches, its line before and after and the value it keeps.
  - The three quick checks under walk after your change, their difference lines against the base's.
  - Each row that turned out not to be small, with what you found and the row's whole new line.
  - The count's and the distance's tables after your change, against the last landed gate's.
  - Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).
  - Each sentence of the specification that your change makes false, before and after.
- **briefing** (16 keys, 9 checks):
  - P-186 (check): one run-time grain knob, read on both paths, which the scalar ranges, the strided ranges and mul take.
  - P-175 (check): the one library's parallel range stops its split at a grain, not at single elements.
  - ledger:609: an implicit strided subscript completed from the wrong end, which closes where small.
  - ledger:522: a strided range that overflows at its construction, which closes where small.
  - F-350 (check): how each path forks, and the range's grain of 16.
  - F-489: where the compiled step's time goes, the product first.
  - SRC `nativeHelpers/runtime.java#    public static int loopChunk()  { return FortressExecutable.loopChunk;}` (check): the knob's reader, which P-186 names.
  - SRC `runtimeSystem/FortressExecutable.java#    static int getLoopChunk() {` (check): the knob's environment variable and its default of 1 today.
  - `code:Library/CompilerLibrary.fss#    loopChunk = jLoopChunk()`: the prelude's parloop, which reads the same knob.
  - `code:Library/RangeInternals.fss#private grainSize: ZZ32 = 16` (check): the scalar range's constant grain.
  - `code:Library/FortressLibrary.fss#        mm(a:ZZ32,i:ZZ32,b:ZZ32,j:ZZ32,c:ZZ32,k:ZZ32):() =` (check): the product's recursion that the leaf stops.
  - SPEC `advanced/parallelism-locality/defining-generators.tex#Use and Definition of Generators`: the blocked range, whose blocks below a size run in sequence.
  - `doc:explorations/perf-probes/microgpt-compiled/REPORT.md#8. Follow-up: a leaf for the matrix product, on walk and compiled` (check): the leaf, its order of additions, its gains, the strided grain.
  - `doc:explorations/compile-ladder/plan-41/probes/composition/notes.md#4. Every planned code change together`: the leaf at 16 a dimension with every other change, its values unchanged compiled.
  - `doc:explorations/compile-ladder/plan-41/probes/prelude-harvest/REPORT.md#1.5 The run time's knobs`: the run time's knobs that the prelude's code reads.
  - REC `Forks the batch takes` (check): the defaults you build.

## 2. For the curator

### The words this record uses

- **Walk** is the interpreter. The **compiled path** first checks a program's types with the **checker**, then writes JVM bytecode with the **code generator**, and the **run time** runs it.
- The **one library** is the interpreter's library. At the **switch-over**, the compiled path moves onto it for good; until then a compile reads it with `FORTRESS_LIBRARY=one`.
- microGPT has three programs: **C4**, the flat program; the **APL program**; and **C5**, the Fable form. Each has a **quick check**, two training steps against the reference values, 7 checks; C4 and the APL program also have a **full check**, five steps, 40 checks, and C5 a check beside C4, 14 checks. A **model line** is a line of a program; a check's line is not one.
- A **row** is one known defect in the gap ledger. A **draft row** is one that this record asked to be filed, D-1 to D-4 (`compile-ladder/plan-41/rows-to-file.md`), filed before the launch: D-1 as R-1460's rewrite, D-2 as R-1461, D-3 as R-1462 and D-4 as R-1463.
- A **rung** is one piece of work, built by one worker and checked by a second, the skeptic. A **run** is one launch of the batch workflow; this batch is one run. The **gate** is the full test pass before the run lands.
- A **wall** is the first failure that a program meets. A **naive cost** is a cost of the compiled step that the code pays for no reason of the design, which the probes of 11 December measured.
- The **grain** is the size below which the library's parallel work runs in sequence instead of splitting further. The **pedigree** is a task's place in the tree of forked tasks, which the team's deterministic random numbers read.
- A **fork** is a choice that the batch makes. Its **default** is the way it builds unless you say otherwise.

### The go

Your word of 07:59 UTC on 11 December: "pack the next batch to the rim with smart decisions, eliminating naive work, eliminating all the gaps, rows that were detected that are blocking us, so that we get everything compiled. I mean, all the 3 programs compiled and running relatively fast-ish", and your choice of one run with everything. With it, your three decisions of the same day: one grain knob (P-186), the random numbers into the one library (P-187), and `CONVERSE` (P-188).

**The target:** the quick checks of C4, C5 and the APL program, 7 of 7 each, compiled on the one library with no workaround; and the naive costs of the compiled step gone.

### Where the model stands today

The batch's base is `734c73269f`, whose code is climb batch 40b's landing. Compiled on the one library, each program stops at a wall (F-491), as the planner's probe ran them again on the base:

- **C4** stops in its first step: two ranges of one shape compare unequal, so `m[:] := n` fails, 'Can't assign indexed with bounds ([0,1,2,3,... 15] BY [0,1,2,3,... 15]) to differently-sized subarray' (R-1435).
- **The APL program** does not link: the checker crashes on its grammar, 'Parameter 'apiName' to the IdOrOpOrAnonymousName constructor was null' (R-1063); behind it the checker refuses its binding template (R-1441), and behind that it meets C4's wall.
- **C5** dies in its first step, 'Unable to read serialized data for MicroGpt?$juxtaposition…' (R-1436).

Four probes of 11 December traced each wall and wrote a fix with its test; each fix alone passed its program. The planner applied the four together to the base and ran all three: **each quick check passes 7 of 7 compiled, with no workaround, the APL program's included**, and C5's check beside C4 passes 14 of 14. The full checks of C4 and the APL program each stop at one line of the check itself, an `if` without `else` whose branch is not `()`, which the specification refuses; with that line written as `ignore(...)`, each passes 40 of 40 compiled (`compile-ladder/plan-41/probes/composition/notes.md`, sections 2 and 3). This batch lands those four fixes, test first, and the full checks' two lines.

How fast, today: with one-line workarounds past the walls, a compiled training step took about 27 ms (C4) and 20 ms (C5) at one thread, about 150 to 200 times the pure-Java step, and four threads were slower than one (F-488). Most of it is the library's matrix product, which splits down to single numbers (F-489). The probes measured three fixes: a table rebuilt at every call takes 21 % of C4's step; a task object made for every parallel arm, also where nothing forks, 10 to 12 % of both; and the product's split to single numbers, which a leaf at its bottom makes 1.3 to 1.8 times faster at one thread and 1.6 to 2.9 times faster at four, with every value unchanged (`perf-probes/naive-costs/REPORT.md`; `perf-probes/microgpt-compiled/REPORT.md`, section 8). This batch lands all three.

### The six rungs

Each program is shortened to the lines that matter. "Today" is the base.

**K. The code generator: an overload through a later supertrait, and a table at every call.**

    trait Wide  pairKind(self, other: Wide): String = "wide" end
    trait Narrow extends Wide  pairKind(self, other: Narrow): String = "narrow" end
    object NarrowLater extends { Plain, Narrow } end
    pairKindAtWide(NarrowLater, NarrowLater)        (* called from another component *)

- Today, compiled: "wide". A compiled class takes only its first supertrait's class as its parent and writes a choice among overloads only for names its own type declares, so the narrower declaration that comes through a later supertrait is never chosen; walk prints "narrow", as the specification asks. This is why C4's ranges compare unequal: the library's 2-D range gets its `=` through its second supertrait (R-1435, R-1457). After: "narrow", and C4's quick check passes 7 of 7 compiled. Of the library's compiled classes, only the ranges' gain 22 choice methods.
- Its other rows: a call at a size known only at run time builds its table of instances afresh each time, so every call asks the class loader: about 240 calls a step, 21 % of C4's step (R-1460); after, one table per call site, kept, as the team's own tables are. The same kind of choice where the overloads are generic, where small; an object whose type argument is a computed size, where small (R-1455); and the full checks' one line each, after which C4's full check runs compiled.

**C. The checker: a static parameter's name captured.**

    object Bx[\nat p, nat r\](v: ZZ32)
      opr juxtaposition[\nat e\](self, b: Bx[\r,e\]): Bx[\p,e\] = Bx[\p,e\](v + b.v)
    end
    productAt[\nat k, nat m, nat r\](a: Bx[\k,m\], b: Bx[\m,r\]): Bx[\k,r\] = a b

- Today, compiled: the run dies, 'Unable to read serialized data'. The checker fills in the method's own size `e` with `r`, then the object's parameters, and the second step also replaces the `r` it has just written, because one of the object's parameters is named `r` too. C5's attention meets it at `a v` (R-1436). After: the run gives 13, as walk does, and C5's quick check passes 7 of 7 compiled.
- Its other rows: the mirror case, where the receiver's argument is named like the method's own parameter, which the checker refuses today (R-1458); and, where small, a written type argument checked against its bound (R-470).

**A. The checker and the grammar: the APL program's templates.**

    grammar G extends { Expression, Identifier }
      Expr |:= bindv x:Id gets e:Expr inv b:Expr endv <[ (fn x => (b))((e)) ]>
    end
    twice(k: ZZ32): ZZ32 = bindv n gets k + 1 inv n + n endv

- Today, compiled: the checker crashes on the grammar, then, past that, refuses the expansion: 'Could not determine all parameter types of function expression.' The checker walks into the grammar's templates, where nothing should look before expansion; and the expansion drops the parentheses that the template writes round `e`, so the function is no longer applied to a parenthesized argument. Walk runs it. After: `twice(3)` is 8 compiled, and the APL program links and, with K's fix, passes 7 of 7.
- Its other rows: two template defects that the same fix cures (R-291, R-1202); and, where small, a whole template's parentheses (R-290) and a name read through a template's identifier (R-1177).

**T. The run time: a task only where a fork can pay.**

    do  left()  also do  right()  end

- Today, compiled, at one thread: the code makes a task object for `right()`, asks whether to fork it, hears no, runs it in place and drops the object. The matrix product does this at every split, 10 to 12 % of the step. After: it asks first, and where the answer is no, runs `right()` in place under a reusable stand-in that takes the task's place in the pedigree, so your deterministic random numbers (P-187) draw the same values; a number of your own written in such an arm still makes its one value (P-176). No value changes; at four threads most arms fork as before.

**P. The library: CONVERSE, and the deterministic random numbers on both paths.**

    assert(CONVERSE LessThan = GreaterThan)
    s = SUM[d <- 0#4] drandomZZ32(1000)

- Today: the one library spells the first `INVERSE`, so the team's `ComparisonTest1` does not compile on it; and it has no `drandom`, only a random source that differs from run to run. After: `CONVERSE` everywhere (P-188), the team's test compiled on the one library and stopping, by reading, at its `SQCAP` of two comparisons, which the one library lacks (fork P0); and `drandom` and `drandomZZ32` in the one library, each draw a function of the task's place in the fork tree, the same at one thread and at four, on both paths (P-187). On the compiled path the team's code reads the pedigree already; walk's tasks get one. The two paths fork differently, so a program's draws may differ between them; fork R1 below.

**G. The library: one grain knob.**

    m = matrix[\RR64,16,64\]() ;  n = matrix[\RR64,64,16\]()
    p = m n

- Today: the product splits down to single numbers, each step a closure call with six boxed indices and a task object; the strided ranges split to single elements too; the plain range stops at a fixed 16. After: one knob, `FORTRESS_LOOP_CHUNK`, read when the program starts, 16 where it is unset, sets the grain of all three (P-186): a dimension of at most 16 runs in sequence, so `m n` runs as four plain loops of 16 by 16 by 16, adding in the same order, so every value stays to the last bit. You can set the knob per run. The prelude's own loops read the same knob; some of its tests of parallel loops over 17 elements or fewer then run their loop in sequence, and are respelled with their values kept.
- Its other rows, where small: a strided subscript counted from the wrong end under walk (R-609), and a strided range that overflows at its construction (R-522).

### The merge

- **No two rungs edit one declaration.** Three files are shared, each by two rungs in declarations of their own, and the probe applied the patches together without a conflict: `CodeGen.java` (K's dispatch and table, T's parallel group), `STypesUtil.scala` (C's substitution and inference, A's post-check walk), `Library/FortressLibrary.fss` (P's comparison, its `Range` comparison and its random numbers, G's matrix product).
- The gather applies the rungs in the script's order: of two rungs that share a file, the one whose lowest edited line is lower goes first, so K before T, C before A and P before G; the others keep the manifest's order, K, C, A, T, P, G.
- **No rung edits the specification**: no sentence of it names a row of this batch or the library's grain (a `grep` of `Specification/` for each row and for the grain), and the specification has neither `drandom` nor `INVERSE`. Each rung still reports a sentence that its change makes false.
- **No model line changes.** K changes one line of each of the two full checks, which are check programs, not model lines (R-1463).

### The measures

- **microGPT compiled, the target.** After the landing, the gate's new step (below) compiles and runs the three quick checks on the landed tree: **expected 7 of 7 each**, by the planner's run of the four wall fixes together on this base with no workaround (section 9). C5's check beside C4: expected 14 of 14, by the same run. The full checks: expected 40 of 40 each after K's line, by the same run with the line in its laid-out copies; C4's runs compiled on K's tree, the APL program's after the landing.
- **The gate's new step.** The review of climb batch 40b found that no stage compiles microGPT. Its design is `compile-ladder/plan-41/gate-step.md`: after the walk check, the commit stage compiles and runs the three quick checks on the one library, one after another, report-only, about 2 to 4 minutes, a line per program beside the walk check's line in the gate's summary. The coordinator applies it before the launch.
- **Speed.** No rung times anything; the probes' measurements stand, each taken with one-line workarounds past the walls: (a) took 5.6 ms of C4's 26.9 at one thread; (b) 2.7 ms of C4's and 2.2 of C5's 20.0; the product's leaf 1.3 to 1.8 times at one thread and 1.6 to 2.9 at four (F-489; the two reports). Together they are expected to take C4's step from about 27 ms to well under 20 at one thread, and to make four threads faster than one for the first time, by the leaf's four-thread figures; that is a bound, not a measurement. The planner's run of every change together (section 9) checked the values, not the time, since other agents' timed probes ran on the machine.
- **microGPT under walk.** No model line changes. G's leaf changes walk's product too: the speed probe's leaf made walk's quick-check step 1.4 to 2 times faster, with every value unchanged. The commit stage's walk check, 7 of 7 each, with each program's time beside its last landing's line (P-30).
- **The checker count and the distance** stay 0 and 0; C, A, P and G run them.
- **Rows closed:** up to 16 of the ledger's (K 4, C 3, A 6, G 2, T R-640 only where its runs pass) and the two rows filed before the launch that rungs close, R-1461 (T) and R-1463 (K); none by P, whose work is two of your decisions. A row that turns out larger is reported and stays open with its text corrected.

### What the batch leaves out

Section 5 gives each its home.

- **By your brief:** the array design and the unboxing work, which two probes measure beside this batch (`perf-probes/unboxing-plan/`); the harvest's D3 and D4, which waited for you; and the switch-over's own step. Since the brief, P-188 took `CONVERSE` out of D3 into this batch, and P-73 answered D4 (the saturating operators into the one library before the switch-over, `6ef2a10267`): this record does not take D4, since your brief leaves it out and the coordinator's message brought only P-188; the coordinator, asked in section 8, keeps D4 out of this batch.
- **Walk's `do … also do` without the spawning test** (the naive-costs probe's (c)): the team's own test, but walk's quick checks showed no gain at one thread and a loss at four, and no program can tell the two forms apart. Its row is filed (R-1462).
- **The rows that climb batch 40b opened and no rung's file holds:** seven of the checker's (numerals and overloading), six of walk's, four of the code generator's and one of the library's, each on PLAN's line for its area.
- **A dynamic grain at each point of use,** the second half of P-186, "later".

### The forks that wait for you

Three forks are consequential, each built at its default; none holds the launch, and each is in the review queue, with this batch as the work that needs it (G1 item 658, P0 item 659, R1 item 660):

- **G1. What the knob's number means for the matrix product.** (a) **Default:** a dimension of at most N runs in sequence, the coordinator's reading, so the product's leaf is a block of at most N by N by N, 4,096 multiply-adds at N = 16; at microGPT's sizes nearly every product is one to four leaves, the form that gained most in the speed probe on both paths and at both thread counts. (b) The leaf is a block of at most N multiply-adds in all, the speed probe's form: at 16 it gained 1.3 times compiled, and at 64 nothing. For microGPT: (a) is the faster by the probe's figures; neither changes a value or a line.
- **P0. `SQCAP` on comparisons, which the team's `ComparisonTest1` also uses.** P-188 says that the team's test then runs on the one library as written; by reading, it also combines comparisons with `SQCAP` (16 asserts), which the prelude declares on `Comparison` in the same block as `CONVERSE`, under one comment that states both rules (`LibraryBuiltin/CompilerBuiltin.fsi:671-673`, `.fss:1426-1445`), and which the one library declares only on its `Maybe` types (`Library/FortressLibrary.fsi:1084-1177`). (a) **Default:** the rename alone, with tests of its own; `ComparisonTest1` compiled once on the one library and its first refusal reported, expected at `SQCAP`, since the harvest's D3, the prelude's late vocabulary, waits for you and your brief leaves it out. (b) `SQCAP` on `Comparison` and its subtypes from the prelude's block, so that the team's test runs as written. For microGPT: none.
- **R1. Whether walk's random draws equal the compiled path's.** The two paths fork differently (the compiled path keeps a group's first arm in its parent and forks only the calls that its analysis marks; walk forks every block and every argument where it judges it worth it; F-350). (a) **Default:** each path is schedule-free on its own tree: a program's draws are the same at one thread and at four on each path, and may differ between the paths; the rung reports the team's test's sum under walk beside the compiled 4114035. (b) Both paths follow the specification's implicit threads, every arm and argument a child, forked or not: the draws would agree, but the compiled hot path would number a child at every argument it does not fork, and the team's test's value would change. (c) Walk follows the compiled path's tree. For microGPT: none; the model draws no random number.

### Cost and time

The agents run on the regular tiers. The rates are climb batch 40b's (`reviews/batch-40b-review.md`, sections 7 and 8, and process finding 7): a code rung's worker about 65 to 70 thousand a row and its skeptic about 0.43 to 0.8 million; the fixed roles 1.46 million; the rung stage at 0.51 of the longer lane's table minutes.

- **About 8.6 million tokens written, 9.9 million with the reserve. The range is 7.0 to 12.5 million. About 8 hours 30 minutes, 11 hours with the reserve, and up to 13 hours if the rung stage runs at 0.74 of the table, as some of climb batch 39's runs did.**
  - K about 0.85 million: four rows and the full checks' line, two of the fixes written and tested in the probes.
  - C about 0.95 million: three rows, the count stage and the checker's timing twice.
  - A about 1.05 million: six rows, two of them written, two closed by their test, two where small, with the stages and the timing.
  - T about 1.35 million: one item that is not small, three files and tests at one and four threads, 0.2 million of it a guess for the numerals' one value.
  - P about 1.6 million: a rename and a library design on two paths, 0.3 million of it a guess for walk's pedigree.
  - G about 1.3 million: the knob, three takers, the prelude's tests that its default reaches, two rows where small, 0.15 million of it a guess for those tests.
  - The fixed roles about 1.5 million, six branches; the reserve, two rulings, two repairs and a second gate, about 1.35 million and 2 hours 30 minutes.
  - The table's 1,450 minutes at two agents at a time, P, then K, then C on one lane and T, then G, then A on the other: the longer about 730 minutes, 12 hours 10 minutes before the skeptics' share; at climb batch 40b's 0.51, 6 hours 10 minutes, and at 0.74, 9 hours; the fixed roles about 2 hours 20 minutes after.
- **The landing's own work** comes on top, about 1.5 to 7.5 million by the last reviews.
- **The disk.** The script stops the run under 1.5 GiB a rung plus 4 GiB: 13 GiB. `df -P /home/user` showed 23,567,028 blocks of 1,024 bytes available at the planning, which the `cloud-container` skill warns can mislead; the planner's two probe trees and the base build of climb batch 40 can go.

### Your review list from this record

- **The three forks above,** G1, P0 and R1, at their defaults.
- **The full checks' line** (K): `if s = 0 then ignore(g0.assign(fn (i: ZZ32): RR64 => g[i])) end`, in C4's and the APL program's full checks, a check's line, not a model line.
- **The team's lines that change** (P and G): the team's tests and library lines that `CONVERSE` renames; the compiled prelude's tests that the knob's default reaches, each with its value kept.
- **Walk's random numbers** (P): the team's schedule-free sum under walk, beside the compiled 4114035.

## 3. The forks, with their defaults

**Consequential** means what the `coordinator` skill's `SKILL.md`, "The curator's role and decisions", gives: it reverses, bends or reads anew a decision on record; it touches microGPT's lines, speed or readability; it chooses among ways that the record does not settle, where the three principles split or are silent; or it cannot be undone.

### The consequential forks

- **G1. What the knob's number means for the matrix product** (rung G). P-186 decides one run-time knob that the scalar ranges, the strided ranges and `mul` take, read by `nativeHelpers/runtime.loopChunk()`; the coordinator's proposal for its meaning, not the curator's decision, is "a dimension of at most N elements runs in sequence", so that `mul`'s leaf is a block of at most N by N by N. Ways: (a) per dimension, as proposed: the scalar range keeps its meaning today, a range of at most N elements runs in sequence (`Library/RangeInternals.fss:1348`, `0 <= (hi DOTMINUS lo) < grainSize`), a strided range likewise counts its elements, and `mm` and `mma` run `leaf` where `i <= N AND j <= N AND k <= N`; (b) by work: the leaf where `i j k <= N`, the speed probe's form (`perf-probes/microgpt-compiled/matrix-leaf.patch`), so that a leaf is at most N multiply-adds while a range's block is at most N elements; (c) by the result block, `i k <= N`. **Default: (a).** One knob read with one meaning by its three takers is the plain reading of P-186's "one runtime knob", and the specification's blocked range is a bound on each generator's block, element by element (`advanced/parallelism-locality/defining-generators.tex`, "Use and Definition of Generators"). What each way changes for microGPT: under (a), at N = 16, microGPT's products, of which the largest is 16 by 64 by 16, run as one to four leaves of at most 4,096 multiply-adds, close to the speed probe's "whole product as one leaf", which gained most on both paths and at both thread counts (×1.39 and ×1.79 compiled at one thread, ×2.87 and ×2.34 at four, ×1.99 and ×1.88 on walk); under (b), at 16, blocks of 2 by 2 by 4, ×1.31 and ×1.37 compiled, and at 64 nothing compiled, a figure the probe did not explain; (c) lies between them. No way changes a value: each leaf adds in the recursion's order. The planner's composition probe ran (a) at 16 with every other change of the batch, and the three quick checks gave the same 21 difference lines as without it, compiled and under walk (`compile-ladder/plan-41/probes/composition/notes.md`, sections 4 and 5). Reversible by the knob's meaning in two lines of `mul`, and per run by the knob's value. Consequential, since it touches microGPT's speed; it is review-queue item 658, and the batch launches on its default.
- **P0. `SQCAP` on comparisons, which the team's `ComparisonTest1` also uses** (rung P). P-188 renames the comparison's flip to `CONVERSE` and says that `library_tests/ComparisonTest1.fss` then runs on the one library as written. By reading, it does not: the test also writes `SQCAP` between two comparisons in 16 asserts (`ComparisonTest1.fss:72-87`), which the prelude declares on `Comparison` in the same block as `CONVERSE`, under one comment that states both rules (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:671-673`; `CompilerBuiltin.fss:1426-1445`), and which the one library declares only on its `Maybe` types (`Library/FortressLibrary.fsi:1084-1177`); its `LEXICO:` the one library has (`Library/FortressLibrary.fss:5046`). No run shows the refusal: the planner read it. Ways: (a) the rename alone, with tests of its own on both paths, and `ComparisonTest1` compiled once on the one library, its first refusal reported, expected at `SQCAP`; (b) with the rename, `SQCAP` on `Comparison` and its subtypes in the one library, as the prelude's block gives it, so that the team's test runs as written. **Default: (a).** The brief leaves out the harvest's D3, the prelude's late vocabulary, which waits for the curator, and `SQCAP` on comparisons is of that vocabulary, though the harvest did not list it. For microGPT: none. Consequential, since it reads P-188 anew; it is review-queue item 659. If the curator takes (b) before the launch, P's step 1 takes it, small, the rung's section unchanged but for that step.
- **R1. Whether walk's random draws equal the compiled path's** (rung P). A draw mixes the current task's pedigree, its place in the tree of forked tasks (P-187). The two paths fork differently: compiled, a group's first arm runs in its parent and the later arms are children, and a call's arguments fork only where `ParallelismAnalyzer` marks them; walk makes every block of a `do … also do` a task and forks a tuple's elements and a call's arguments where `TupleTask.worthSpawning` judges it worth it (F-350). So their trees differ, and a program's draws can differ between the paths. Ways: (a) each path schedule-free on its own tree: a draw depends on the task's place in that path's fork tree and on nothing else, so a program's draws are the same at one thread and at four on each path, walk's tree counting a child wherever walk forks or would fork; (b) both paths follow the specification's implicit threads, every arm and every argument of a call a child, forked or not (`Specification/basic/evaluation/parallelism.tex`, "Threads and Parallelism"): the draws agree, but the compiled code numbers a child at every argument that it does not fork, on the step's hot path, and the team's `DrandomScheduleFreeCompiled` asserts another value than 4114035; (c) walk follows the compiled path's tree, its first arm in its parent and its arguments by the compiled analysis. **Default: (a),** P-187's own words: "a draw ... depends on that place and not on the schedule". The rung reports the team's sum under walk beside the compiled 4114035, and where they differ, the difference is filed as a row, `NEW-P-2`, whose repair is the curator's choice between (b) and (c). For microGPT: none; the model draws no random number. Consequential, since the record does not settle it; it is review-queue item 660.

What the record settles, and so is no fork:

- **That these defects are fixed now:** the curator's word of 07:59 UTC on 2026-12-11 for this batch's target; P-180 for each row in a file that a rung edits and that needs no decision.
- **R-1435's fix in the code generator, not the library:** the R-1435 probe's decision 1, by `basic/overloading.tex`, "Overloading Resolution", where the order of an `extends` clause plays no part, and P-180 for both paths agreeing; the library's text stays.
- **R-1457's generic half where small:** `overloading.tex` settles it, as for the plain half; the probe's question 1 is a question of effort, not of rule, which fork X3 answers.
- **R-1436's fix in the checker:** the R-1436 probe's cause, in `STypesUtil.isDynamicallyApplicable`; R-1436's row already names the checker, rewritten at the probes' merge.
- **R-1458 with R-1436, in rung C:** the R-1436 probe's question 1, way (b): one mechanism, one file, `basic/traits.tex`, "Method Declarations", binding a static parameter's name in its own declaration.
- **R-1063 by skipping grammar declarations, R-1441 in the expansion:** the APL probe's decisions, by the disambiguator's own way (`ExprDisambiguator.scala:321`) and the checker's rule that an argument is parenthesized (`impls/Operators.scala:241-243`).
- **The naive costs (a) and (b):** P-180, and P-187's words for (b): "a change that runs a task's arm in place keeps that arm's place in the pedigree".
- **The knob's variable and default:** P-186 names `runtime.loopChunk()`, which reads `FORTRESS_LOOP_CHUNK`; its default is the one library's grain on record, 16 (P-175; F-350), since a default of 1 would split every range to single elements. The prelude's `parloop` reads the same helper (`Library/CompilerLibrary.fss:357-369`), so its blocks grow from two elements to seventeen; P-37 keeps the prelude's text unchanged, and the compiled tests that the change reaches keep their values with their lines respelled.
- **CONVERSE everywhere:** P-188, `Library/Relation.fsi`'s `INVERSE` of a relation among the names, which is the converse relation in mathematics' own word, and the copy of the comparison traits in `compiler_tests/Compiled17ee.fss`.
- **The full checks' line:** `basic/expressions/if.tex`, "If Expressions", "If there is no else clause in an if expression, then every clause must have type ()"; a check's line, not a model line (P-87 names the programs and their loaders), respelled with every checked value kept, as climb batch 40's rung Y respelled walk tests that the static rules refuse (R-1377, R-1397).
- **Walk's `do … also do` test, the naive-costs probe's (c), left out:** its measurement shows no gain and a loss at four threads, and no Fortress program can observe it (the probe's section 4); its row is filed (R-1462).

No rung edits a line of `explorations/run-c4/src/MicroGptFlat.fss`, `FlatArrays.fss`, `FlatData.fss`, `explorations/apl/mg/MicroGptApl.fss`, `AplMg.fss`, `AplMgSyntax.fsi`, `FlatArrays2.fss`, `FlatData2.fss` or `explorations/run-c5/fable/src/` and `lib/`. K edits one line of `explorations/run-c4/src/MicroGptFlatCheck.fss` and one of `explorations/apl/mg/MicroGptAplCheck.fss`.

### Forks the batch takes

Each fork below builds within a decision on record or chooses where the record leaves an implementation open, and each can be undone.

1. **X1. One run, six rungs, no two on one declaration.** The curator chose one run with everything. Its rungs are grouped by mechanism and sized so that no two edit one declaration: three files are shared by two rungs each, in declarations of their own, `CodeGen.java` by K (`dumpOverloadedMethodChaining`, a new method beside it, `openedSizeCall` and its table, the fields that number the tables, and R-1455's RTTI writer where small) and T (`genParallelExprs` and the arm's in-line path beside it), `STypesUtil.scala` by C (`staticInstantiation`, `inferLiftedStaticParams`, `isDynamicallyApplicable`) and A (`assertAfterTypeChecking`'s `outFinder`), and `Library/FortressLibrary.fss` by P (the comparison traits, `Range`'s `FORWARD_CMP`, `random`'s neighbours) and G (the matrix product and its knob). The planner applied the probes' patches of K, C, A, T and G together on the base with no conflict (section 9). **Default: so.** Way not taken: two runs, the walls first and the costs after, which the curator declined for one run.
2. **X2. What the batch takes.** The three programs' compiled walls (R-1435, R-1436, R-1063, R-1441); by P-180 and one mechanism with them, R-1457, R-1458, R-291 and R-1202; the naive costs (a) and (b) (R-1460; R-1461) and the grain (P-186); the curator's P-187 and P-188; the full checks' line (R-1463); and in the rungs' files, where small, R-1455 (K), R-470 (C), R-290 and R-1177 (A), R-609 and R-522 (G), with R-640 run once after T's fix. **Default: so.**
3. **X3. One row at a time.** Each rung takes its rows in its section's order, each with its test first and its own commit. A row that turns out not to be small, because its fix reaches past the members that its section names or its test cannot be written as the section gives it, is reported: its row stays open, with its whole new line in `record.md`, and the rung goes on to its next row. **Default: so.** For P-180, each rung lists the open rows that cite the files it edits (`ledger.py find --open --all --cites FILE`) and says in its report why each stays; the rung fixes no row beyond its section's.
4. **K1. The dispatch, its generic half, the table and the RTTI.** R-1435 and R-1457's plain half by the probe's fix: for a name that the type does not declare and whose more specific overload comes through a supertrait not its first, the type's class gets the dispatch method that `dumpOverloadedMethodChaining`'s own loop writes, ahead of the forwarders, skipping declarations with static parameters of their own, parametric operators and domains that name a static parameter. The generic half where small, by the same loop over the generic declarations, at the instance that the receiver gives the trait; else its expected-failure test, from the probe's `ExpGenMain.fss`. R-1460 by one static table for each call site at an opened size, made at the site's first run by a synchronized static method beside it, as `genericNumeralPlace` keeps a value per instantiation, keyed by the team's hash of the static arguments' descriptors; a site in an interface keeps the fresh table. R-1455 where small, by the RTTI writer emitting a computed size as the class loader's size arithmetic gives it. The full checks' line as `ignore(...)`. **Default: so.** Way not taken for R-1435: the library's `extends` clauses reordered, which works round one instance of a gap in the code generator.
5. **C1. One substitution, and the method's own parameters renamed apart.** R-1436 by the probe's patch: `isDynamicallyApplicable` instantiates the lifted and the own static parameters in one substitution (`staticInstantiationLiftedAndUnlifted`, with `staticInstantiation`'s replacement factored out as `replaceStaticParams`). R-1458 by renaming the method's own static parameters apart before the receiver's arguments are put into its arrow in `inferLiftedStaticParams`, as `instantiateMethodApart` renames them for R-627's dotted form. R-470 where small: a written static argument at a top-level call checked against its parameter's bound as `staticInstantiationForApp` checks a dotted call's. **Default: so.**
6. **A1. The walks skip a grammar; the expansion keeps a gap's parentheses.** R-1063 by `TypeWellFormedChecker.walk`, its `parameterTypeSpans` finder and `outFinder` each leaving a `GrammarDecl` as it is, as the disambiguator does; a template is checked where it expands. R-1441 by `makeInParentheses` marking a gap parenthesized and `forTemplateGapOnly` giving a parenthesized gap's value its parentheses. R-291 and R-1202 close with R-1063's test, which holds their templates under the one library; under the prelude R-288 stops any grammar first and goes with the prelude. R-290's whole-template case and R-1177 where small, each traced first. **Default: so.** Way not taken for R-1063: a case for a template gap in the generated `Walker`, which reaches every walker and still checks a template before its expansion.
7. **T1. Ask first; the arm in line in its pedigree place; its numerals made once.** The naive-costs probe's final form: `BaseTask.armInLine()` asked at the group's start, the child's gamma taken there by `childGamma()`, the arm run at its join under a reusable stand-in (`enterArmInLine`, `leaveArmInLine`) that `BaseTask(BaseTask)` would have made, an arm with a `try`, `label` or `atomic` keeping its task; the arm's code compiled a second time, in line, with each numeral site and each closure table that it holds shared between the two copies, so that a program's own numeral coercion runs once for its place (P-176). **Default: so.** Way not taken: each task's body as a static method that both its `compute()` and the in-line path call, which compiles the arm once but needs a new kind of captured variable (the probe's decision 5); the rung takes it instead only where sharing the numeral sites is not small, and says so.
8. **P1. The rename, then the random numbers.** `INVERSE` renamed `CONVERSE` in every file that names it outside the compiler's own, the library's api and components, `Relation`, the walk tests and `Compiled17ee`'s copy, each team line reported; its own tests, a one-library test of the four comparisons' `CONVERSE` and a string's `CMP`, which reaches it, and the walk tests renamed; `ComparisonTest1` compiled once (fork P0). **Default: so.**
9. **P2. The random numbers in the one library, on both paths.** `drandom(i: RR64): RR64` and `drandomZZ32(x: ZZ32): ZZ32` declared in `FortressLibrary` beside `random`, at the prelude's headers, each a `builtinPrimitive` binding of `nativeHelpers/DeterministicRandom`, `drandomZZ32`'s through a helper of its one argument or a private binding of the two-argument one; the helper reads the current task's pedigree on either path, through one small interface that both paths' tasks implement, with no reference from `nativeHelpers` to walk's classes; walk's tasks keep the pedigree as the compiled `BaseTask` does, a child's gamma taken where walk makes the child, at a group's start, and an element or a block that walk runs in sequence where it judged a task not worth it run in the child's place that its task would have taken, as T's stand-in does compiled. Fork R1 at its default. **Default: so.** Way not taken: a glue class for walk, which only walk runs and which the skill keeps for a type that no Java type carries.
10. **G2. The knob's helper, its default, its readers.** `FORTRESS_LOOP_CHUNK`, read once from the environment by a holder that starts no compiled pool, so that walk's first read does not initialise `FortressExecutable` and its task-runner group; `runtime.loopChunk()` returns it, 16 where unset, a value below 1 read as 1; `FortressExecutable.loopChunk` reads the same holder; each of `RangeInternals` and `FortressLibrary` binds the helper privately and reads it once into a component variable, the api unchanged. **Default: so.** Way not taken: a knob declared in the api, which reserves a name in every program.
11. **G3. The leaf in the recursion's order, the strides by their elements.** `mul`'s local `leaf` runs a block whose three dimensions are each at most the knob by nested `while` loops, each result the sum of its products from left to right, starting from what `res` holds in `mma`, as the speed probe's `matrix-leaf.patch` does, so every value stays to the last bit; each of the strided range's four `lop` functions runs a block of at most the knob's elements as the sequential strided range, from `hi` down for a negative stride, as the probe's `strided-grain.patch` does. **Default: so.** Way not taken: a leaf that sums each block apart and adds it at the end, which moves the last bits.

## 4. The rungs

Each rung's section is its worker's brief. The briefing keys of section 1 give the decisions, rows and code that the rung rests on. A line citation is of `734c73269f`, the batch's base, whose code equals climb batch 40b's landing and `f3a61e53ab`, the tree on which today's probes ran; each probe's patch applies to the base (`git apply --check`, run by the planner). The record's forks are section 3's. The skill is cited by its sections.

Every rung works its rows in its section's order, one at a time (fork X3): for each row, its test first, seen failing on the base through the harness with the expected failure echoed (`tests-writing.md`, "The order"), then its fix, its test passing, and its own commit. A probe's patch is a starting point that its probe ran: apply the test part first and see it fail, then the fix, and read both against this section and the decisions it names. A row that turns out not to be small is reported, not widened. Each promoted expected-failure test keeps its files, renamed without `XXX` and its keys rewritten to the behaviour after the fix (`tests-writing.md`, "Promoting an `XXX` test"). A one-library run test goes in `one_library_tests/`, as a `link` and `run` test with `run_out_contains=PASS`, its program asserting its values inside; it runs against the one library's fourteen jars, which a build that empties the caches sends you to compile again (`tests-running.md`, "Compiled tests"). microGPT's three quick checks compiled on the one library run as the planner's probe ran them: `explorations/compile-ladder/plan-41/probes/composition/run3.sh <your tree> <label>`, after the setup of the call and with your tree's `default_repository/caches-one` holding the fourteen jars; its last lines give each program's verdict and every exit status, and with `FULL=1` it runs the full checks and C5's check beside C4 in their place. On your own tree the other rungs' walls stand: C4 and the APL program stop at R-1435 where K's fix is absent, the APL program at R-1063 where A's is, and C5 at R-1436 where C's is.

### K. The code generator's dispatch through a later supertrait, and a table at each call at an opened size: an overload reached through a supertrait not the first, its generic half, a fresh instance table at each call at an opened size, an RTTI at a computed size, and the full checks' one line (R-1435, R-1457, R-1460, R-1455 and R-1463)

**The mission.** C4's compiled wall and the largest naive cost of its step, both in the code generator. A compiled trait's or object's class extends the class of its first supertrait only (`compiler/codegen/CodeGen.java:5970` for an object, `:7017` for a trait), and `dumpOverloadedMethodChaining` (`:1772`) writes a dispatch method among a method's overloads only for a name that the type declares itself (`nameToFSets`, `:1850-1867`). So where a more specific overload comes through a supertrait not the first, a call that reaches the object at the wider declaration's method runs the wider body, where walk runs the more specific one, as `basic/overloading.tex`, "Overloading Resolution", asks (R-1457). The one library's `CompactFullRange2D` and `CompactFullRange3D` reach `Range2D`'s and `Range3D`'s `=` through their second supertrait (`Library/RangeInternals.fss:1420-1421`, `:1456-1457`), so the subarray assignment's `a0.bounds = s0.bounds` (`Library/FortressLibrary.fss:2471`) runs `Range`'s `=`, `false`, and C4's `m[:] := n` at `explorations/run-c4/src/FlatArrays.fss:123` fails (R-1435). The R-1435 probe traced it and wrote a fix and its tests (`explorations/compile-ladder/plan-41/probes/r1435/`); with them C4's quick check runs 7 of 7 compiled with no workaround, and only `RangeInternals.jar` changes among the library's jars, by 22 dispatch methods. Its fix leaves the generic half: a domain that names a static parameter, as in a generic object (`probes/ExpGenMain.fss`). Beside it, `CodeGen.openedSizeCall` (`:9728`) makes a new `BAlongTree` at each call of a generic function at an opened size (`:9795-9797`), so every such call takes `RTHelpers.loadClosureClass`'s miss path to the class loader, where the team keeps every such table in a static field (`:2942-2979`, `:3786-3871`): 9,628 misses in 40 steps of C4, 21 % of its step (R-1460; the naive-costs probe's (a), with its fix and its JUnit test, `explorations/perf-probes/naive-costs/`). Then, where small, an RTTI writer that stops on a size computed from an object's own sizes (R-1455). Last, the two full checks' one line each, which the compiled checker refuses by `basic/expressions/if.tex`, "If Expressions", an `if` without `else` whose clause is not of type `()` (R-1463); with the four walls' fixes and that line, both full checks run 40 of 40 compiled (`plan-41/probes/composition/notes.md`, section 3). You fix the rows one at a time, with the JVM's verifier on.

**The decisions this rung builds.** P-180. Section 3's forks X1, X2, X3 and K1.

**What you build, in order.**
1. **R-1435, with R-1457's plain half.** The tests, from the probe's `tests.patch`: promote `one_library_tests/XXXOneLibraryRunMatrixBoundsEquality.test` with its `Link` file to `OneLibraryRunMatrixBoundsEquality`, its rank-3 case added (`array3[\RR64,2,2,2\]`, `t.bounds = u.bounds`, `t[:] := u`), and add `compiler_tests/OverloadThroughLaterSupertrait.fss` with its `.test` and its helper `OverloadLaterWide.fsi` and `.fss`, which compile against the prelude: the gap is the code generator's on either library. Both fail on the base as the probe's section 5 shows them. The fix (fork K1): the probe's `fix.patch`, `laterSupertraitOverloadNames` and its five lines in `dumpOverloadedMethodChaining`, read against this section. Then the probe's `jar-methods.py` over the one library's fourteen jars and the prelude's five, before and after: only `RangeInternals.jar` gains methods, its 22 dispatch methods, or each other change named; the neighbouring tests of the probe's section 5 once, `XXXCrossComponentDispatchMethod` still an expected failure (R-1307, another gap); and C4's quick check compiled, `explorations/compile-ladder/plan-41/probes/r1435/run-c4-quick.sh <your tree> k`, 7 of 7.
2. **R-1457's generic half,** where small. The test first, an expected failure: `compiler_tests/XXXOverloadThroughLaterSupertraitGeneric.fss` with its two `.test` files, `OverloadThroughLaterSupertraitGenericLink.test` and `XXXOverloadThroughLaterSupertraitGeneric.test` (`tests-writing.md`, "Writing an `XXX` test"), from the probe's `ExpGenA.fsi`, `ExpGenA.fss` and `ExpGenMain.fss`, its helper beside it, printing `REACHED` before the call through the later supertrait. Then the fix where small: the same loop over a name whose domain names the type's static parameters, at the instance that the type's `extends` clause gives the supertrait, as `narrowingBridges` and the dispatch arms of a generic type do; the test promoted where it passes. Else the test stays, and R-1457's whole new line names the generic half alone.
3. **R-1460, a table at each call site.** The test: the naive-costs probe's `a-test-OpenedSizeTableJUTest.patch`, `compiler/codegen/OpenedSizeTableJUTest.java`, in the form of `ForkByWorkJUTest`: it compiles the program of `compiler_tests/NatOpenRun.fss`, whose `opened(): ZZ32 = size(mk())` opens a size, reads the method `opened` from the jar, and asserts that it makes no `BAlongTree` and reads one from a static field; on the base, 'Tests run: 2, Failures: 2'. The fix (fork K1): the probe's `a-opened-size-table.patch`, `openedSizeTable()` and its counter of field names. Then `compiler_tests/NatOpenRun` and the one-library track's `OneLibraryRunArrayRunTimeSize` once. No program can observe the fix; the bytecode test is its test, and the probe's counting run its measure (its section 2).
4. **R-1455, an RTTI at a size computed from the object's sizes,** where small. The test: `compiler_tests/ExtendsClauseSizeArithCompiled.fss` with its `.test` (`link`, `run`, `run_out_contains=PASS`), the row's two objects, `object Blocks[\nat p, nat r\]() extends Sized[\p r\]` and `object Padded[\nat p\]() extends Sized[\p + 2\]`, each made and its size asserted as walk gives it (`tests/ExtendsClauseSizeArithWalk.fss`); on the base the compile stops, 'CompilerError: Only emitting RTTI for types right now' (`CodeGen.java:7745`). The fix: the RTTI writer's static arguments emit a sum or a product of sizes by the class loader's size arithmetic (P-41's descriptors), where small; else the row's whole new line.
5. **The full checks' line (R-1463).** `explorations/run-c4/src/MicroGptFlatCheck.fss:71` and `explorations/apl/mg/MicroGptAplCheck.fss:73`, each `if s = 0 then g0.assign(fn (i: ZZ32): RR64 => g[i]) end`, written `if s = 0 then ignore(g0.assign(fn (i: ZZ32): RR64 => g[i])) end`, in one commit, which checks no other value. Then `FULL=1 explorations/compile-ladder/plan-41/probes/composition/run3.sh <your tree> kfull`: C4's full check compiled, 'VERDICT: 40 PASS, 0 FAIL of 40 -- ALL PASS'; the APL program's and C5's lines stop at their walls on your tree, which you quote. And once, in the background while you work, the full checks under walk, `explorations/coordinator/tools/mg-run.sh <your tree>/tmp/mg-full k full`, 40 of 40 each, as on the base. Your report gives the line before and after, by file, and why: a check's line, not a model line (P-87), its value unchanged.
6. **The whole tracks once,** `ant testQuick` and `ant testOneLibrary`, on your final code.

**The stages.** None: your edits are in the code generator and two of microGPT's check programs. List your files (`STAGE_BLIND`).

**Rows.** The gather closes each fixed row through `ledger.py close`: 1435 with `OneLibraryRunMatrixBoundsEquality`; 1457 where its generic half's test passes too, else its whole new line at the generic half; 1460 with `OpenedSizeTableJUTest`; 1455 where its test passes; 1463 with C4's full check's run, its notes naming the APL program's full check for the coordinator's run after the landing.

**Specification.** No sentence names your rows; `grep -rni 'first supertrait\|later supertrait' Specification/` finds none. Report any sentence that your change makes false.

**For the landing.** FACTS entries that name your rows: F-490 (R-1457), F-491 (R-1435, C4's wall), F-488 and F-489 (R-1435's workaround, R-1460's share), F-456 (R-1460). Quote in `record.md` each sentence of theirs that your change makes false, with the words that make it true; edit no FACTS entry. The skill's `references/compiler.md`, "What the two paths share", "Dispatch", and "Traps of the compiled path", the line that the compiled path dispatches no overload that comes through a later supertrait: list them for the skill writer.

**Files.** `compiler/codegen/CodeGen.java` (`dumpOverloadedMethodChaining` and the new method beside it, `openedSizeCall` and `openedSizeTable`, the fields that number the tables, and the RTTI writer's static arguments for R-1455), `compiler/OverloadSet.java` only where the generic half's arm needs it, `explorations/run-c4/src/MicroGptFlatCheck.fss` and `explorations/apl/mg/MicroGptAplCheck.fss` at their one line; your tests and the tests promoted. Not: `genParallelExprs` and the in-line arm beside it, which are T's, in the same file; the checker, the library, walk.

**Reserved points.** A model line: none. A program of the compiled tracks that changes its verdict, besides your tests. A library jar that gains or loses a method other than the dispatch methods that your fix writes.

**Overlaps by file.** T: `CodeGen.java`, where T edits `genParallelExprs` and adds the arm's in-line path beside it, and you edit `dumpOverloadedMethodChaining`, `openedSizeCall`, the RTTI writer and the class's fields; no declaration is shared, and the gather applies you first.

### C. The checker's capture of a static parameter's name: a generic functional method's own static argument named like its type's parameter, a receiver's argument named like the method's own, and a written static argument's bound (R-1436, R-1458 and R-470)

**The mission.** C5's compiled wall, in the compiled checker, not the code generator, and not across components. `STypesUtil.isDynamicallyApplicable` (`scala_src/useful/STypesUtil.scala:1184-1215`) instantiates a generic functional method's overloading type in two substitutions by name: first the method's own static parameters at the call's own static arguments (`:1193-1196`), then the type's lifted parameters at the receiver's (`:1198-1204`). Where an own argument is a name of one of the type's parameters, the second substitution replaces it too, the instantiated domain no longer lies above the call's, the call's one overloading is dropped, and the code generator names a template of the calling component that no jar holds: 'Unable to read serialized data for MicroGpt?$juxtaposition...', at C5's `a v` in `Gpt.step`, `e := c` beside `Blocks`' own `c` (R-1436). The R-1436 probe traced it and wrote a fix, one substitution, and its test (`explorations/compile-ladder/plan-41/probes/r1436/`); with it C5's quick check runs 7 of 7 compiled at one thread and at four. Its sibling runs the other way: a receiver's static argument that names one of the method's own static parameters is captured in `inferLiftedStaticParams` (`:1103`), where `inferStaticParamsHelper` puts the receiver's arguments into an arrow that still binds the method's own parameter, and the checker refuses the call, '... is not applicable to an argument of type ...', which walk runs (R-1458; the probe's section 5, read in the code, not traced). Last, where small, a static argument written at a top-level call is not checked against its parameter's bound, `staticInstantiation` matching kinds only (`STypesUtil.scala:688-741`, called at `scala_src/typechecker/impls/Functionals.scala:2268`), where a dotted call checks it (`staticInstantiationForApp`) (R-470). You fix the rows one at a time.

**The decisions this rung builds.** P-180; P-148. Section 3's forks X2, X3 and C1.

**What you build, in order.**
1. **R-1436, one substitution.** The test, from the probe's `r1436-fix.patch`: the case added to `compiler_tests/GenericObjectFunctionalMethodCompiled.fss` (`glueAt` and `productAt`, each call's static argument `e` named `r`, the name of `Bx`'s second static parameter, asserting 3 and 13) and its `.test`'s comment; red on the base, 'Unable to read serialized data for GenericObjectFunctionalMethodCompiled?$glue???$?fortress/AnyType$Any'. The fix (fork C1): the patch's `STypesUtil.scala` part, `staticInstantiationLiftedAndUnlifted` and `replaceStaticParams`, read against this section. Then the probe's fourteen neighbouring tests once (its section 3), and C5's quick check compiled, `explorations/compile-ladder/plan-41/probes/composition/run3.sh <your tree> c`, C5's lines 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS'.
2. **R-1458, the method's own parameters renamed apart.** The test: `compiler_tests/GenericFunctionalMethodReceiverArgOwnName.fss` with its `.test` (`compile`, `link`, `run`, `run_out_contains=PASS`), the probe's `XXXGenericFunctionalMethodReceiverArgOwnName.fss` under a plain name, since you fix it here: `glueAt[\nat e, nat m\](a: Bx[\e,m\], b: Bx[\m,4\])` calling `glue(a, b)` and `a b`, each value asserted as walk gives it; on the base the checker refuses it, '[\nat e\](Bx[\p,r\], Bx[\r,e\])->Bx[\p,e\] is not applicable to an argument of type (Bx[\e,m\], Bx[\m,4\])'. The fix (fork C1): rename the method's own static parameters apart before the receiver's arguments enter its arrow in `inferLiftedStaticParams`, as `instantiateMethodApart` (`STypesUtil.scala:2076`) renames them for R-627's dotted form; where that is not small, the test goes in as `XXX` and the row's whole new line names the site.
3. **R-470, a written static argument against its bound,** where small. The test: `compiler_tests/XXXStaticArgBoundTopLevelCall.test`, a compile test with `compile_err_contains`, the row's `n[\String\]("d")` for `n[\T extends Number\](s: String): T`, promoted to a plain refusal test where your fix refuses it; on the base it compiles, 'Saw wrong failure'. The fix: the top-level call's `staticInstantiation` checks each written argument against its parameter's bound and `where` clause as `staticInstantiationForApp` does; the count stage shows whether the library writes such an argument against a bound. Else the row's whole new line.
4. **The stages** once on your final tree, and the checker's timing before and after (P-148).
5. **The whole tracks once,** `ant testQuick`, on your final code.

**The stages.** Both, once, with the checker's timing (`compiler.md`, "The checker's time"): your change is in the checker's Scala, which both stages run.

**Rows.** The gather closes 1436 with `GenericObjectFunctionalMethodCompiled`, 1458 with `GenericFunctionalMethodReceiverArgOwnName` where it passes, and 470 where its test refuses the row's call; else their whole new lines.

**Specification.** No sentence names your rows. Report any sentence that your change makes false.

**For the landing.** FACTS entries that name your rows: F-474 (R-1436, R-1458), F-491 (C5's wall), F-488 and F-489 (C5's workaround past R-1436), F-291, F-70, F-250, F-256 and F-433 (R-470). Quote in `record.md` each sentence of theirs that your change makes false, with the words that make it true; edit no FACTS entry. The skill's `references/compiler.md`, "The checker's gaps", the bullet on a static argument written at a top-level call (R-470): list it for the skill writer where you close the row.

**Files.** `scala_src/useful/STypesUtil.scala` (`staticInstantiation` and the replacement factored out of it, `staticInstantiationLiftedAndUnlifted`, `inferLiftedStaticParams` and `inferStaticParamsHelper`, `isDynamicallyApplicable`), `scala_src/typechecker/impls/Functionals.scala` at the top-level call's static instantiation for R-470; your tests. Not: `assertAfterTypeChecking`'s `outFinder` in the same file, which is A's; the code generator; walk; the library.

**Reserved points.** A program of the compiled tracks that the checker newly refuses or accepts, besides your tests. A refusal that R-470's check brings to the one library, which the count shows.

**Overlaps by file.** A: `STypesUtil.scala`, where A edits `assertAfterTypeChecking`'s `outFinder` and you edit `staticInstantiation`, `inferLiftedStaticParams`, `inferStaticParamsHelper` and `isDynamicallyApplicable`; no declaration is shared, and the gather applies you first.

### A. The grammar's templates under the compiled checker, and the expansion's parentheses: the checker's walks of an api into its grammar, a template's parenthesized gap, a template naming the program's function, a typed lambda in a template, a whole template unparenthesized, and a name read through an Id gap (R-1063, R-1441, R-291, R-1202, R-290 and R-1177)

**The mission.** The APL program's two compiled walls before C4's. First, under the one library, three of the compiled checker's walks of an api enter its `grammar` declarations, where the disambiguator stops (`scala_src/disambiguator/ExprDisambiguator.scala:321`): `TypeWellFormedChecker.walk` (`scala_src/typechecker/TypeWellFormedChecker.scala:475`), its `parameterTypeSpans` finder (`:61`), reached where the api writes a numeral type, and `assertAfterTypeChecking`'s `outFinder` (`scala_src/useful/STypesUtil.scala:2374`). The generated `Walker` has no case for a template gap, so a `TemplateGapId`, an `Id` gap as `i` in `fn i => b`, matches the `SId` case and is rebuilt from its null `apiName`, and the checker crashes, 'IllegalArgumentException: Parameter 'apiName' to the IdOrOpOrAnonymousName constructor was null' (R-1063). Behind it, the expansion drops the parentheses that a template writes round a gap: `ExprFactory.makeInParentheses` gives a `TemplateGapExpr` an `ExprInfo` without the parenthesized flag (`nodes_util/ExprFactory.java:1978-1981`), and `Transform.forTemplateGapOnly` returns the gap's value as it is (`syntax_abstractions/phases/Transform.java:541-555`), so the APL grammar's binding template `(fn n => (r))((e))` arrives as `(fn n => (r)) e`, the tight juxtaposition's rule for an applied function expression (`scala_src/typechecker/impls/Operators.scala:341-348`) does not fire, and the checker refuses the step's and Adam's first bindings, 'Could not determine all parameter types of function expression.' (R-1441). The APL probe traced both and wrote the fixes and their tests (`explorations/compile-ladder/plan-41/probes/apl-compiled/`); with them and K's fix, the APL program's quick check runs 7 of 7 compiled with no workaround (`plan-41/probes/composition/notes.md`, section 2). R-1063's test also compiles and runs R-291's template, a call of the program's function, and R-1202's, a typed lambda, under the one library. Then, where small, R-290's whole template, which arrives unparenthesized unless its text wraps itself, and R-1177's name read through an `Id` gap, which `Transform.forVarRef` never substitutes (`Transform.java:122-124`). The expansion is a phase that both paths run, so your change of it reaches walk too. You fix the rows one at a time.

**The decisions this rung builds.** P-180; P-148. Section 3's forks X2, X3 and A1.

**What you build, in order.**
1. **R-1063, with R-291 and R-1202.** The test, from the probe's `r1063.patch`: `one_library_tests/GrammarApiTemplatesUse.test` (`compile`, `link`, `run`, `run_out_contains=BOUND`) over `GrammarApiTemplates.fsi`, `GrammarApiTemplates.fss` and `GrammarApiTemplatesUse.fss`: an `Id`-gap binder, R-291's `<[ (userDouble(a)) ]>`, R-1202's `<[ ((fn (w: ZZ32): ZZ32 => (a) + w)(10)) ]>`, and an object with a numeral coercion for the finder, each value asserted; on the base its compile fails, 'Parameter 'apiName' to the IdOrOpOrAnonymousName constructor was null', 'Tests run: 3, Failures: 3' (the probe's section 2 gives the old code's command). The fix (fork A1): each of the three walks leaves a `GrammarDecl` as it is, the patch's `TypeWellFormedChecker.scala` and `STypesUtil.scala` parts. Then the same program under walk, as before.
2. **R-1441, a gap's parentheses kept.** The test, from the probe's `r1441.patch`: `one_library_tests/GrammarParenGapUse.test` over `GrammarParenGap.fsi`, `.fss` and `GrammarParenGapUse.fss`, `bindv n gets k + 1 inv n + n endv` asserting `twice(3) = 8`; with step 1's fix alone, 'Could not determine all parameter types of function expression.' at `GrammarParenGap.fsi:1:2-66`. The fix (fork A1): the patch's `ExprFactory.java` and `Transform.java` parts. Then, since both paths expand: the team's grammar programs `syntax_abstraction_tests/ForUse.fss`, `CaseUse.fss` and `GeneratorClauseUse.fss` under walk, on the old code and on yours, their outputs the same once Rats!'s lines are cut; and the microGPT quick checks under walk, `explorations/coordinator/tools/mg-run.sh <your tree>/tmp/mg a`, 7 of 7 each.
3. **The APL program compiled,** `explorations/compile-ladder/plan-41/probes/composition/run3.sh <your tree> a`: on your tree it links and runs to K's wall, R-1435, 'Can't assign indexed with bounds ...', past its loader and corpus checks; quote its lines.
4. **R-290's whole template,** where small, traced first: `<[ (a) ]>` at `println(parp(| k |))` and `<[ 42 ]>` at `println((bare(| |)))` (the probe's `probes/templates/G2Par.fss` and `G2Bare.fss`), refused, 'Argument to function must be parenthesized.'. The test: a one-library test of the two templates, red on step 2's tree; the fix in the expansion where it loses the whole template's parentheses; else the row's whole new line with the place traced.
5. **R-1177, a name read through an `Id` gap,** where small: `<[ q03ref n ]>` read in the template's body. The test: a one-library test of a template that reads a name through a juxtaposed `Id` gap, its value asserted, which walk runs; the fix in `Transform.forVarRef`, which substitutes a gap inside a `VarRef` as the paper's substitution into any term position asks; else the row's whole new line.
6. **The stages** once on your final tree, and the checker's timing before and after (P-148).
7. **The whole tracks once,** `ant testQuick`, `ant testOneLibrary` and `ant testSystem`, on your final code: your change of the expansion reaches walk's programs too.

**The stages.** Both, once, with the checker's timing: your change is in the checker's Scala, which both stages run.

**Rows.** The gather closes 1063 and 1441 with their tests; 291 and 1202 with `GrammarApiTemplatesUse`, each with a note that under the prelude R-288 stops any grammar first and goes with the prelude; 290 and 1177 where their tests pass, else their whole new lines.

**Specification.** No sentence names your rows. Report any sentence that your change makes false.

**For the landing.** FACTS entries that name your rows: F-491 (the APL program's walls), F-492 (R-1063, R-291, R-1202), F-493 (R-1441, R-290), F-58 and F-487 (the APL program's site under the checker, R-1441). Quote in `record.md` each sentence of theirs that your change makes false, with the words that make it true; edit no FACTS entry. The skill's `references/compiler.md`, "The checker's gaps", "Inference", the sentence 'Where a DSL grammar expands to that form, the checker refuses it ... (ledger R-1441)', and the `switch-over` walls that name R-1063: list them for the skill writer.

**Files.** `scala_src/typechecker/TypeWellFormedChecker.scala` (`walk` and its finder), `scala_src/useful/STypesUtil.scala` (`assertAfterTypeChecking`'s `outFinder`), `nodes_util/ExprFactory.java` (`makeInParentheses`), `syntax_abstractions/phases/Transform.java` (`forTemplateGapOnly`, `forVarRef`, and the place of R-290's loss where it is there); your tests. Not: `staticInstantiation`, `inferLiftedStaticParams`, `inferStaticParamsHelper` and `isDynamicallyApplicable` in the same file, which are C's; the code generator; the library; microGPT's programs.

**Reserved points.** A team program under walk whose output changes with your change of the expansion. A grammar program of the compiled tracks that changes its verdict, besides your tests.

**Overlaps by file.** C: `STypesUtil.scala`, where C edits `staticInstantiation`, `inferLiftedStaticParams`, `inferStaticParamsHelper` and `isDynamicallyApplicable` and you edit `assertAfterTypeChecking`'s `outFinder`; no declaration is shared, and the gather applies C first.

### T. The compiled run time's arms run in line where nothing forks: a parallel group asks before it makes a task, and an arm run in line keeps its place in the pedigree and its numerals' one value (R-1461, with P-187 and P-176)

**The mission.** The second naive cost of the compiled step. Every group of parallel parts, the arms of `do ... also do ... end`, which also carry the one library's split of a parallel range and its matrix product, the elements of a forked tuple and the arguments that `ParallelismAnalyzer` marks, goes through `CodeGen.genParallelExprs` (`compiler/codegen/CodeGen.java:2515-2600`). Arm 0 runs in place; for each other arm it emits at the group's start a new task object, then `forkIfProfitable` (`:2567-2574`), and at the arm's join `joinOrRun` (`:2593-2596`). The decision to fork is made only after the task exists (`runtimeSystem/BaseTask.java:165-174`, `unsafeWorthSpawning` at `:142-145`); at one thread it is always no, so every task is made, run in line and dropped, and each costs more than its bytes: its constructor reads the current task and takes its pedigree, and its `compute()` writes the worker's current task twice. In the step, these are the matrix product's arms and the ranges' splits: 25 to 27 % of the bytes allocated and 12 % of the samples at one thread (F-489), 10 to 12 % of C4's and C5's step (R-1461). The team built it so on purpose: the task is fully made before another thread can see it, and every arm after the first is a child in the pedigree that `DeterministicRandom` reads, numbered in order at the group's start (`BaseTask.java:26-37`; Claire Alvis, 2012). The naive-costs probe wrote a fix that keeps both (`explorations/perf-probes/naive-costs/b-arm-in-line.patch`, its section 3): ask first, `BaseTask.armInLine()`; where the answer is no, take the child's gamma at the group's start, `childGamma()`, and run the arm at its join under a reusable stand-in that `enterArmInLine` gives what `BaseTask(BaseTask)` would have given, and `leaveArmInLine` takes away; an arm with a `try`, a `label` or an `atomic` keeps its task. Its first form took the gamma at the join, and the team's pedigree test failed, 4110706 against 4114035; its final form passes it at one thread and at four. The curator's P-187 keeps this: "a change that runs a task's arm in place keeps that arm's place in the pedigree". One open point of the probe is yours to close: the arm's code is compiled twice, in its task class and in line, so a numeral site or a closure table inside it gets a second copy, and a program's own numeral coercion in such an arm would run twice in the component's static initializer, against P-176's one value made once (the probe's section 6). It is not small: 202 changed lines in three files, built test first in parts.

**The decisions this rung builds.** P-187; P-176; P-175; P-180. Section 3's forks X2, X3 and T1.

**What you build, in order.**
1. **The tests first.**
   - `compiler/codegen/ArmInLineJUTest.java`, in the form of `ForkByWorkJUTest`: it compiles a component whose function forks a `do ... also do` group, reads that method from the jar, and asserts that it calls `BaseTask.armInLine` before it constructs the arm's task, and that the arm's in-line path exists; red on the base.
   - `compiler_tests/ArmInLineNumeralOnceCompiled.fss` with its `.test`: a program's own number type with a numeral coercion that counts each run in a top-level `var` inside `atomic`, a numeral of that type written once inside an arm of a `do ... also do` group that a loop runs many times, and `run()` asserting the count, one for the one place (P-176); green on the base, and it must stay green after your change, at one thread and at four.
   - `compiler_tests/ArmInLinePedigreeCompiled.fss` with its `.test`: draws of `drandomZZ32` in arms of nested groups, one arm throwing an exception that a `catch` round the group takes, a draw after it, and the sum asserted at the value that the base gives at four threads; green on the base, and after your change at one thread and at four, by direct runs at `FORTRESS_THREADS=1`, since the suites run at four (`tests-writing.md`, the last bullet of "Names, comments, citations").
2. **The fix** (fork T1): the probe's final `b-arm-in-line.patch`, `armInLine`, `childGamma`, `enterArmInLine`, `leaveArmInLine`, `BaseTask.ArmInLine`, `FortressTaskRunner.pushArmInLine`, and `genParallelExprs`' two paths with `runArmInLine` and `mayRunInLine`, read against this section; then the numeral sites and closure tables of an arm compiled twice shared between its two copies, so that `ArmInLineNumeralOnceCompiled` stays green. Where sharing them is not small, the other way of fork T1, the task's body as a static method that both paths call, and say which you took.
3. **The pedigree at both thread counts.** `compiler_tests/DrandomScheduleFreeCompiled` through the harness, and run directly at `FORTRESS_THREADS=1` and `=4`: 'PASS' each, the sum 4114035; your two run tests likewise.
4. **The compiled tests of groups,** in one `ONE_JVM=1 junit.sh` call, the naive-costs probe's 21 files (its section 7, "The timed runs and the checks": `AlsoArmThrowsJoinsCompiled.test` to `LocalBindingForkedNumeralCompiled.test`), and `ant testOnly -DtestPattern=ForkByWorkJUTest`, once on your final tree.
5. **R-640, run once after your fix:** its row's command, `library_tests/TimingRungT.fss`'s run step at `FORTRESS_THREADS=4` with no `JAVA_FLAGS`, twelve runs before and twelve after, each `StackOverflowError` counted. It closes only where twelve of twelve pass after and the trace shows that your change removed its cause; else a note with the counts.
6. **The whole tracks once,** `ant testQuick` and `ant testOneLibrary`, on your final code.

**The stages.** None: your edits are in the code generator's parallel groups and the compiled run time's tasks. List your files (`STAGE_BLIND`).

**Rows.** R-1461, filed before the launch from the record's draft row D-2. The gather closes it with `ArmInLineJUTest` where your fix lands, and 640 only as step 5 gives it.

**Specification.** `Specification/basic/evaluation/parallelism.tex`, "Threads and Parallelism", lets an implementation run an implicit thread's work in its parent; no sentence names the arms' tasks or the pedigree. Report any sentence that your change makes false.

**For the landing.** FACTS entries that your change makes false or narrows: F-350 (each path's forks: compiled, an arm is a task only where it forks), F-489 (the task objects' share at one thread), F-99 (R-640, where step 5 changes it). Quote in `record.md` each sentence of theirs that your change makes false, with the words that make it true; edit no FACTS entry.

**Files.** `compiler/codegen/CodeGen.java` (`genParallelExprs`, `runArmInLine` and `mayRunInLine` beside it, and the sharing of an arm's numeral sites and closure tables where the second compilation reaches them), `runtimeSystem/BaseTask.java`, `runtimeSystem/FortressTaskRunner.java`; your tests. Not: `dumpOverloadedMethodChaining`, `openedSizeCall`, the RTTI writer and the class's table fields in the same file, which are K's; `nativeHelpers/DeterministicRandom.java` and walk's tasks, which are P's; the library.

**Reserved points.** A value that a compiled program prints that changes with your change, the pedigree's sums among them. A compiled test of groups, exits or `atomic` that changes its verdict.

**Overlaps by file.** K: `CodeGen.java`, where K edits `dumpOverloadedMethodChaining`, `openedSizeCall`, the RTTI writer and the class's fields, and you edit `genParallelExprs` and add the arm's in-line path beside it; no declaration is shared, and the gather applies K first.

### P. The prelude's two designs in the one library: the comparison's flip named CONVERSE everywhere, and the deterministic parallel random numbers drandom and drandomZZ32, with the tasks' pedigree, on both paths (P-188 and P-187)

**The mission.** Two of the compiler prelude's designs that the curator moved into the one library on 2026-12-11, before the prelude's deletion would lose them. First, the comparison's flip, the operator that turns `a CMP b` into `b CMP a`: the one library spells it `INVERSE` (Jan-Willem Maessen, 2007; `Library/FortressLibrary.fsi:109`, `:117`, `:140`, `:151`, `:161`, `:174`), and the prelude `CONVERSE`, the team's later word, with its rule stated (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:1426-1445`); the curator: "rename INVERSE to CONVERSE everywhere" (P-188). `git grep -w INVERSE` outside the compiler's own files finds 33 lines: `Library/FortressLibrary.fsi` and `.fss` (the comparison traits, `.fss:147-219`, and `Range`'s `FORWARD_CMP`, `:4456`), `Library/FlatString.fss:75`, `:78`, `Library/Relation.fsi:24` and `Relation.fss:43`, `:46`, `:109`, `:246` (a relation's inverse, the converse relation in mathematics' own word), `ProjectFortress/compiler_tests/Compiled17ee.fss:42-104` (a copy of the comparison traits), and the walk tests `ExclusionRemainderRungH.fss:42-44`, `RangeTest.fss:33` and `SetTest.fss:18`. The team's `library_tests/ComparisonTest1.fss` uses `CONVERSE`, and by reading also `SQCAP` between comparisons, which the one library lacks (fork P0). Second, the deterministic parallel random numbers, the team's last library design (Claire Alvis, 2012): `drandom(i: RR64): RR64` and `drandomZZ32(x: ZZ32): ZZ32` (`CompilerBuiltin.fsi:742-743`, `.fss:1591-1592`), over `nativeHelpers/DeterministicRandom.java`, which mixes the current task's pedigree, so that a draw depends on the task's place in the fork tree and not on the schedule; every compiled `BaseTask` keeps the pedigree, set in its constructors (`runtimeSystem/BaseTask.java:69-111`). The one library has only `random`, over a source that differs from run to run (`Library/FortressLibrary.fss:4839`). The curator: "The parallel random numbers stay in one library. We need to move it from the compiler library to the one library" (P-187). Walk's tasks have no pedigree (`interpreter/evaluator/tasks/BaseTask.java`), and the helper casts the current thread to the compiled `FortressTaskRunner` (`DeterministicRandom.java:51-56`), which walk's threads are not; so under walk a call would end the run. Both paths are to run the one library's declarations (P-180), so walk's tasks get a pedigree too, numbered where walk forks: every block of a `do ... also do`, and a tuple's elements and a call's arguments where `TupleTask.worthSpawning` judges a task worth it (`interpreter/evaluator/Evaluator.java:252-295`, `:350-376`; F-350); an element that walk runs in sequence takes the place that its task would have taken, or its draws would depend on the schedule. You do the rename first, then the random numbers.

**The decisions this rung builds.** P-188; P-187; P-180. Section 3's forks X2, X3, P0, P1, P2 and R1.

**What you build, in order.**
1. **CONVERSE (fork P1).** The tests first: the walk tests `ExclusionRemainderRungH.fss`, `RangeTest.fss` and `SetTest.fss` with `INVERSE` written `CONVERSE`, each value kept, which then fail on the base, 'CONVERSE is undefined'; and `one_library_tests/OneLibraryComparisonConverse.fss` with its `.test` (`link`, `run`, `run_out_contains=PASS`): `CONVERSE` of the four comparisons and a string's `CMP` both ways, which reaches `FlatString`'s, each asserted; red on the base. Then the rename in every file above, `Compiled17ee.fss`'s copy among them, in one commit, and the tests pass, `Compiled17ee` through the harness. Then the team's `library_tests/ComparisonTest1.fss` compiled once on the one library, `FORTRESS_LIBRARY=one`, with a private copy of your tree's `caches-one`: quote its first refusal, expected at `SQCAP` (fork P0), and file it as `NEW-P-1` in `record.md` in the row template's form, a library gap against the prelude's design, its repair the curator's (fork P0).
2. **drandom and drandomZZ32 compiled (fork P2).** The test first: `one_library_tests/OneLibraryRunDrandomScheduleFree.fss` with its `Link` and run `.test` files, the program of `compiler_tests/DrandomScheduleFreeCompiled.fss` compiled against the one library, asserting 4114035, with `drandom(1.0)` asserted in [0, 1); red on the base, where `drandomZZ32` is undefined. Then the declarations in `Library/FortressLibrary.fsi` and `.fss` beside `random`, at the prelude's headers, each a `builtinPrimitive` binding of a `DeterministicRandom` helper with the Java types that carry them (`interpreter.md`, "Natives"); the test passes at one thread and at four.
3. **Walk's pedigree (fork P2, fork R1 at its default).** The tests first: `tests/DrandomScheduleFreeWalk.fss`, the same program under walk, and `tests/DrandomRangeWalk.fss`, `SUM[i <- 0#1000] drandomZZ32(1000)` and a nested group, each asserting the value that it gives at `FORTRESS_THREADS=1` on your fixed code, which the harness then runs at four; on the base walk refuses each, as the name is undefined. Then walk's `BaseTask` keeps the pedigree as the compiled `BaseTask` does, a child's gamma taken where walk makes the child; the sequential path of `evalExprListParallel` runs each element after the first in the child's place that its task would have taken; `DeterministicRandom` reads the current task's pedigree on either path through one small interface that both paths' tasks implement, with no reference from `nativeHelpers` to walk's classes. Run each walk test directly at `FORTRESS_THREADS=1` and `=4`, and the compiled tests likewise: the same values at both.
4. **The two paths side by side.** The team's schedule-free sum, `DrandomScheduleFreeWalk`'s, beside the compiled 4114035: where they differ, file the difference as `NEW-P-2` in `record.md`, its repair the curator's choice of fork R1's ways (b) or (c).
5. **The stages** once on your final tree: the api and the components of the one library changed.
6. **The microGPT checks under walk,** `explorations/coordinator/tools/mg-run.sh <your tree>/tmp/mg p`, once on your final tree: 7 of 7 for each of the three programs, since walk's tasks changed.
7. **The whole tracks once,** `ant testQuick`, `ant testOneLibrary` and `ant testSystem`, on your final code.

**The stages.** Both, once: the api and the components of the one library changed, which both stages read.

**Rows.** None of the ledger's closes: your work is two of the curator's decisions. The gather adds `NEW-P-1` and `NEW-P-2` where you file them.

**Specification.** The specification names neither `INVERSE` nor `CONVERSE`, nor `drandom` (`grep -rln` over `Specification/`). Report any sentence that your change makes false.

**For the landing.** FACTS entries that your change makes false or narrows: F-350 (walk's forks, which now number a pedigree). No FACTS entry names `INVERSE`, `CONVERSE`, `drandom` or the pedigree. The skill's `references/interpreter.md`, "Natives", on a helper's binding under walk, where your interface changes what walk carries: list it for the skill writer.

**Files.** `Library/FortressLibrary.fsi` and `.fss` (the comparison traits, `Range`'s `FORWARD_CMP`, and the declarations beside `random`), `Library/FlatString.fss`, `Library/Relation.fsi` and `.fss`, `nativeHelpers/DeterministicRandom.java` and the interface it reads, `interpreter/evaluator/tasks/BaseTask.java`, `TupleTask.java`, `EvaluatorTask.java` and `FortressTaskRunner.java` where the pedigree is taken, `interpreter/evaluator/Evaluator.java` (`evalExprListParallel`'s sequential path, `forDo` where it makes the blocks' tasks); `ProjectFortress/compiler_tests/Compiled17ee.fss`, `ProjectFortress/tests/ExclusionRemainderRungH.fss`, `RangeTest.fss` and `SetTest.fss` at their `INVERSE` lines; your tests. Not: the compiled `BaseTask` and `FortressTaskRunner`, which are T's; the matrix product in `FortressLibrary.fss`, which is G's.

**Reserved points.** A line of the team's code or tests that the rename changes, each listed. A compiled value of a team program that changes. A walk program whose output changes with walk's pedigree.

**Overlaps by file.** G: `Library/FortressLibrary.fss`, where G edits the matrix product `mul` and the knob's binding before `trait Matrix`, and you edit the comparison traits, `Range`'s `FORWARD_CMP` and the declarations beside `random`; no declaration is shared, and the gather applies you first.

### G. One grain knob for the ranges, the strided ranges and the matrix product: the knob read on both paths, the scalar range's grain from it, the strided ranges' grain, the matrix product's leaf, and two strided-range rows (P-186, R-609 and R-522)

**The mission.** The largest cost of microGPT's compiled step, and of walk's. The one library's matrix product, `Matrix.mul` with its local functions `mm` and `mma` (`Library/FortressLibrary.fss:3141-3199`), recurses down to single elements, each call taking six boxed indices and each `do ... also do` split a task: about two thirds of the compiled step (F-489). The strided ranges split to single elements too (F-350); only the scalar range stops at a constant grain of 16 (`Library/RangeInternals.fss:20`, read at `:1348` and `:1365`; P-175). The curator decided one run-time knob, read on both paths, which the scalar ranges, the strided ranges and `mul` take (P-186), read by `nativeHelpers/runtime.loopChunk()` (`nativeHelpers/runtime.java:26`), which answers `FortressExecutable.loopChunk`, the environment variable `FORTRESS_LOOP_CHUNK`, 1 where unset (`runtimeSystem/FortressExecutable.java:28`, `:53-57`), Christine Flood's knob of 2011, which only the prelude's `parloop` reads today (`Library/CompilerLibrary.fss:357-369`, a block of at most chunk + 1 elements). Its meaning is fork G1's default: a dimension of at most N elements runs in sequence, so a range's block is at most N elements and `mul`'s leaf a block of at most N by N by N. The speed probe wrote the leaf and the strided grain at a constant (`explorations/perf-probes/microgpt-compiled/matrix-leaf.patch`, `strided-grain.patch`): the leaf adds each result's products from left to right, as the recursion does, so every value stays to the last bit, on walk and compiled. Reading `FortressExecutable.loopChunk` initialises `FortressExecutable`, whose static fields make the compiled task-runner group (`:29-30`); under walk the knob is read through a holder that makes no group. Then, where small, two strided-range rows in the same file: an implicit strided subscript `:b:c` completed by counting back from `b` (R-609, `RangeInternals.fss:873-877`) and a strided range that raises `IntegerOverflow` at its construction where a difference of its bounds leaves `ZZ32` (R-522, `:195-202`, `:1045-1055`, `:1458-1460`). You make the knob first, then its three takers, one at a time.

**The decisions this rung builds.** P-186; P-175; P-37; P-180. Section 3's forks X2, X3, G1, G2 and G3.

**What you build, in order.**
1. **The knob (fork G2).** The tests first: `tests/GrainKnobDefaultWalk.fss`, whose own private binding of `runtime.loopChunk` returns the knob, asserting 16 with the variable unset; and `compiler_tests/GrainKnobDefaultCompiled.fss` with its `.test`, the same binding against the prelude, asserting 16; each red on the base, which answers 1. Then the holder: `FORTRESS_LOOP_CHUNK` read once, 16 where unset, a value below 1 read as 1; `runtime.loopChunk()` and `FortressExecutable.loopChunk` read it; nothing in it makes a task-runner group. Both tests pass; a direct run of each with the variable at 4 prints 4.
2. **The scalar range takes it.** `RangeInternals`' `grainSize` read once from a private binding of the helper; `tests/ParRangeGrainWalk.fss` and the one library's range tests pass as before, and a direct run of `ParRangeGrainWalk` with `FORTRESS_LOOP_CHUNK=1` and `=64` passes too.
3. **The strided ranges take it (fork G3).** The test: `tests/StridedGrainWalk.fss`, the speed probe's `StridedGrainCheck.fss` as a gated walk test, nine strided ranges of both signs, below and above the grain, each parallel range's sum, concatenation and loop against the sequential range's, 27 checks; green on the base, a guard. The fix: the probe's `strided-grain.patch` at the knob, each of the four `lop` functions. Then the test passes; changed for one run to give the block in the wrong order, it fails, and is restored.
4. **The matrix product takes it (forks G1 and G3).** The tests: `tests/MatrixProductLeafWalk.fss` and `one_library_tests/OneLibraryRunMatrixProductLeaf.fss` with its `Link` and run `.test` files, products at sizes below the grain, across it and above it in each dimension (2 by 3 by 4, 16 by 64 by 16, 20 by 17 by 33), each element asserted equal, by `=`, to its sum from left to right by plain loops; green on the base, a guard of the order. The fix: the probe's `leaf` in `mul`, its test `i <= g AND j <= g AND k <= g` for the knob's value `g`, read once into a component variable beside `trait Matrix` from a private binding. Both tests pass; changed for one run to sum each block apart, they fail, and are restored.
5. **The compiled prelude's tests that the knob reaches.** `ant testQuick`: the prelude's `parloop` now runs a block of at most seventeen elements in sequence where it ran two. Each compiled test whose program relies on a split of a range of seventeen or fewer, as `compiler_tests/RuntimeOwnOperationsCompiled.fss:41`'s `for i <- 0#4` reads a loop's task chain, is respelled with the value that it checks kept, as a longer range; list each line before and after. A team test among them is a reserved point.
6. **R-609, an implicit strided subscript,** where small. Promote `tests/XXXSubscriptImplicitStridedRange.fss`. The fix: `RightScalarRange`'s completion of `:b:c` counts from the left end of the axis that it subscripts, as `l:b:c` (`RangeInternals.fss:873-877`), so `"abcdef"[:3:2]` is `"ac"`.
7. **R-522, a strided range's span,** where small. Promote `tests/XXXStridedSpanWalk.fss`. The fix in `RangeInternals`: the stride's sign tested before the bounds' difference (`imposeStride`), the divisibility without leaving `ZZ32` (`ScalarRange.check`), the size's difference likewise, each with the checked operators kept.
8. **The stages** once on your final tree: the one library's `RangeInternals` and `FortressLibrary` changed.
9. **The microGPT checks under walk,** `explorations/coordinator/tools/mg-run.sh <your tree>/tmp/mg g`, once on your final tree: 7 of 7 for each of the three programs, each difference line the same as the base's (the planner's run of the leaf at 16 a dimension gave the same 21 lines, `plan-41/probes/composition/notes.md`, section 5).
10. **The whole tracks once,** `ant testQuick` (step 5's run, once your last change is in), `ant testOneLibrary` and `ant testSystem`, on your final code.

**The stages.** Both, once: the one library's components changed, which both stages read.

**Rows.** The gather closes 609 and 522 where their promoted tests pass, else their whole new lines. No row holds the knob, the strides' split or the product's recursion: your work there is the curator's decision.

**Specification.** No sentence of the specification gives the library's grain: `grep -rni 'grain' Specification/` finds none in the text of a generator or a range. R-609's rule is `basic/expressions/ranges.tex`'s; report any sentence that your change makes false.

**For the landing.** FACTS entries that your change makes false or narrows: F-350 (the range's grain of 16 and the strided ranges' split), F-356 and F-489 (the product's split to single elements), F-83 (R-609), F-133 (R-522). Quote in `record.md` each sentence of theirs that your change makes false, with the words that make it true; edit no FACTS entry. The skill's `references/compiler.md`, "Traps of the compiled path", "A compiled parallel `for` runs its bodies at once: use it in a test of parallelism", now true only for a range longer than the knob; `references/tests-writing.md`'s "a parallel range of sixteen elements or fewer ... runs its bodies in index order", now at the knob's value; and the skill's "Silent defect (R-609)" among its implementation limits, where it closes: list them for the skill writer.

**Files.** `nativeHelpers/runtime.java`, `runtimeSystem/FortressExecutable.java` and the holder's class; `Library/RangeInternals.fss` (`grainSize` and its binding, the strided ranges' `lop` functions, `RightScalarRange`'s completion, `imposeStride`, `ScalarRange.check`, `StridedFullScalarRange.size`); `Library/FortressLibrary.fss` (the knob's binding before `trait Matrix`, and `mul`); the compiled tests that step 5 respells; your tests and the tests promoted. Not: the comparison traits, `Range`'s `FORWARD_CMP` and the declarations beside `random` in `FortressLibrary.fss`, which are P's; `Library/CompilerLibrary.fss`, whose text stays (P-37).

**Reserved points.** A value that a program prints that changes with the leaf or the strides' grain, under either path. A team test whose line step 5 respells. A walk program whose output changes with the knob.

**Overlaps by file.** P: `Library/FortressLibrary.fss`, where P edits the comparison traits, `Range`'s `FORWARD_CMP` and the declarations beside `random`, and you edit `mul` and the knob's binding before `trait Matrix`; no declaration is shared, and the gather applies P first.

### The rule the rungs keep, and how they meet

- **The run.** No two rungs edit one declaration of the code, the library, the tests or microGPT's programs; three files are shared, each by two rungs in declarations of their own: `CodeGen.java` by K and T, `STypesUtil.scala` by C and A, `Library/FortressLibrary.fss` by P and G. No rung edits the specification; each reports a sentence that its change makes false. K edits two of microGPT's check programs at one line each; no rung edits a model line. The planner applied the probes' patches of K, C, A, T and G together to the base, in that order, with no conflict.
- The gather's order is the script's: of two rungs that share a file, the one whose lowest edited line is lower goes first, so K before T (`CodeGen.java`: K's table fields near `:305`, T's group at `:2515`), C before A (`STypesUtil.scala`: C's `staticInstantiation` at `:688`, A's `outFinder` at `:2374`) and P before G (`FortressLibrary.fss`: P's comparison traits at `:147`, G's binding near `:3120`); the others keep the manifest's order, so the gather is expected to apply K, C, A, T, P, G (`climb-batch-workflow.md`, "Gather", "The order").
- If a rung's cause lies in a member that another rung names, it reports it and builds its repair outside it.
- **They meet on the merged tree:** the suites, the atomic runs and the two stages; the gather's demos; the commit stage's microGPT walk check and its new compiled check (`compile-ladder/plan-41/gate-step.md`), where K's, C's and A's fixes together let the three quick checks pass compiled; T's arms in line and P's one-library `drandom`, whose test then runs with T's in-line path at four threads in the onelibrary track; G's leaf and K's dispatch in the matrix assignments of C4 and the APL program.

## 5. The candidates, and what waits

### What the record owes

The planner's brief, piece by piece, with its home here.

- **The base build first:** `/home/user/fortress-base41`, detached at `734c73269f`, built as the manual's "Before the launch", step 2, gives it (section 9; `compile-ladder/plan-41/probes/composition/notes.md`, section 1).
- **The target and its inputs:** section 2, "The go" and "Where the model stands today"; the probes' reports, each read and each patch checked to apply on the base; the planner's composition probe (section 9).
- **One run, rungs sized so that no two edit one declaration, and how the gather orders the four wall fixes and the table in `CodeGen.java`, the checker and the parser:** section 4, "The rule the rungs keep, and how they meet"; fork X1.
- **The model's text:** no rung changes a model line; K changes one line of each full check, a check's line (R-1463).
- **Not in this batch:** "Left out, each with its home" below.
- **The forks:** section 3; three consequential at their defaults.
- **P-186 and the coordinator's reading of the knob:** fork G1, at that reading.
- **P-187:** rung P, with fork R1.
- **P-188, at the coordinator's message:** rung P's first step, with fork P0.
- **The gate's step that compiles the three quick checks:** `compile-ladder/plan-41/gate-step.md`, for the coordinator to apply before the launch.
- **PLAN:** `compile-ladder/plan-41/plan-change.md`, for the coordinator to apply after the landing.
- **Rows to file:** `compile-ladder/plan-41/rows-to-file.md`, D-1 to D-4, the naive-costs probe's three among them, filed before the launch as R-1460's rewrite and R-1461 to R-1463.
- **The rows of P-180:** "The open rows of the rungs' files" below.
- **The generator:** `compile-ladder/plan-41/manifest/` (section 6).

### The rows, one by one

- **The walls, in the order met, by the planner's run on the base (section 9):** R-1435 (C4, and the APL program behind its two), R-1063 and R-1441 (the APL program), R-1436 (C5). K, A, A and C.
- **By P-180, one mechanism with a wall:** R-1457 (K, the general gap of which R-1435 is the library's instance, its plain half with R-1435's fix and its generic half where small); R-1458 (C, R-1436's sibling, the same capture the other way); R-291 and R-1202 (A, closed by R-1063's test under the one library).
- **The naive costs of the compiled step:** R-1460, (a) (K, its row rewritten by draft row D-1); R-1461, (b) (T); the grain, P-186 (G); (c), R-1462, left out.
- **The curator's decisions of 2026-12-11:** P-186 (G), P-187 (P), P-188 (P).
- **The planner's probe:** R-1463, the full checks' line (K).
- **In the rungs' files, where small (P-180):** R-1455 (K, `CodeGen.java`'s RTTI writer); R-470 (C, `STypesUtil.scala`'s `staticInstantiation`); R-290 and R-1177 (A, the expansion in `Transform.java`); R-609 and R-522 (G, `RangeInternals.fss`'s strided ranges); R-640 run once after T's fix (`BaseTask.java`).
- **Climb batch 40b's review, its lists for the batch after** (`reviews/batch-40b-review.md`, Part 4, "The probes' results, for the next batch's planner"; "Corrections owed in the record"): the four fixes, each test first, are K's, C's and A's; R-1436's rewrite to its cause is done (its row names the checker); the probes' draft rows are filed (R-1457, R-1458, R-1460) or written here (D-1 to D-4, filed before the launch as R-1460's rewrite and R-1461 to R-1463); process finding 1, a stage that compiles microGPT, is `gate-step.md`; process finding 3, a checker rung running step 7's listed programs, is the coordinator's (section 8).

### Rows filed by plan

Four drafts, D-1 to D-4, in `compile-ladder/plan-41/rows-to-file.md`, each in the row template's form, checked on a copy of the ledger (`ledger.py rewrite` and `add` with `--ledger` and `--history` on copies, which numbered them and wrote nothing to the tree's ledger): D-1 rewrites R-1460 with the naive-costs probe's per-site fix and its JUnit test, since the probe's draft (a) is R-1460's gap and a new row would duplicate it; D-2 and D-3 are the probe's (b) and (c); D-4 is the full checks' line. The coordinator filed them before the launch, each after its reproducer's run on code that `main` holds (D-4's C4 half run again on the base build, the APL half behind R-1063 there): D-1 as R-1460's rewrite, D-2 as R-1461, D-3 as R-1462 and D-4 as R-1463, their numbers written into this record in place of the drafts'. A rung's new rows go in its `record.md` as `NEW-<rung>-<n>`: `NEW-P-1` (fork P0's `SQCAP`) and `NEW-P-2` (fork R1's difference) where P's runs show them.

### Left out, each with its home

- **The array design and the unboxing work** (`perf-probes/unboxing-plan/PLAN.md`; P-84, P-85): the brief leaves them out; two probes measure them beside this batch. Home: PLAN's phase 5 and phase 6 lines, the box costs and the store.
- **The harvest's D3** (the prelude's late vocabulary, H10 to H17, less `CONVERSE`, which P-188 took into rung P), and with it `SQCAP` on comparisons (fork P0's other way): the brief leaves D3 for the curator. Home: the review queue, with fork P0.
- **The harvest's D4** (R-348's saturating test lines; R-797): the brief leaves it out as waiting for the curator; he answered it after the brief, in P-73's rewrite (`6ef2a10267`): the one library declares the specification's saturating operators over the existing saturating helpers, before the switch-over, and the prelude's saturating test lines are respelled to them. The coordinator's message brought P-188 alone into this batch, so this record leaves D4 out, and the coordinator, asked in section 8, keeps it out. Home: PLAN's phase 4, step 4, and R-797.
- **The switch-over's own step** (P-33): the brief. Home: PLAN's phase 4, step 4.
- **Walk's `do ... also do` without the spawning test,** the naive-costs probe's (c): no gain at one thread, a loss at four, no observable difference, and the skill forbids editing walk to make it faster; P's walk pedigree must also not depend on it. R-1462 records it. Home: PLAN's walk line.
- **A dynamic grain at each point of use,** P-186's second half, "later". Home: PLAN's phase 6.
- **Four threads at the knob's value:** the probes measured four threads slower than one before the leaf; whether 16 is the right value at four threads is a measurement of phase 6 after the landing (PLAN's "the grain's value, his 'right forking constants'", review-queue item 500). Home: PLAN's phase 6.
- **The rows that climb batch 40b opened in files that no rung edits** (each on PLAN's line where 40b's review put it): the checker's R-1438, R-1439 and R-1440 (`OverloadingChecker.scala`), R-1444, R-1449, R-1452 and R-1456 (the numerals' meeting in `impls/Functionals.scala`, which C touches only at R-470's call site, if it reaches R-470) and R-1454 (sizes in the Return Type Rule); walk's R-1443, R-1445, R-1446, R-1450, R-1451 and R-1453; the code generator's R-1437 (`OverloadSet.java`'s dispatch inference), R-1442 (not traced) and R-1459 (a unit cast's `VerifyError`, the unboxed-store probe's); the library's R-1448 (`List` and `Map` beside each other). Not blocking microGPT, each in a file or a member that no rung of this batch edits, or not traced. Home: PLAN's lines for their areas.
- **R-288** (no grammar compiles against the prelude): goes with the prelude (P-38). Home: PLAN's phase 4, step 4.
- **`InstantiatingClassloader.history`, a `Vector` searched linearly at every load:** the speed probe read it in the code; no run shows it costing apart from R-1460's misses, which K's table removes. Home: none; the speed probe's "Defects".
- **P-30's two minutes** (review-queue item 657): the curator's question, which no rung touches.

### The open rows of the rungs' files, by P-180

Each rung lists in its report the open rows that cite the files it edits and says why each stays (fork X3). The planner's reading, `ledger.py find --open --all --cites FILE` on this branch:

- **`compiler/codegen/CodeGen.java`** (K and T; 38 open). Taken: R-1457, R-1460 and R-1455 (K). Left, as `CLIMB-BATCH-40.md`'s section 5 gives them: a construct or modifier without a case (R-375, R-353, R-1245, R-304, R-1203, R-1204, R-701, R-1255), the type assumption's forms (R-1088, R-1217, R-1218, R-1219, R-1251), `typecase` and `try` (R-964, R-1067, R-1070, R-526), the tuple convention at a call (R-1055, R-1001), dispatch across components (R-1257, R-1310), generic overrides (R-1106, R-1230), the top-level initialisers (R-1344, R-1345), the names and the linker (R-320, R-995, R-377), a function value at no receiving parameter (R-1420, R-1422), R-594, R-1212 and R-1389 left by climb batch 40b's D as not small, the checker's rows that cite the file as a site (R-406, R-352), each its own mechanism.
- **`compiler/OverloadSet.java`** (K only where R-1457's generic half needs it): R-509, R-854, R-851, R-538, R-499, R-724, R-1086, R-1228, R-1212, R-1354 and R-1437, each its own mechanism, as `CLIMB-BATCH-39.md` gives them.
- **`runtimeSystem/BaseTask.java`** (T): R-640, run once after T's fix. **`FortressTaskRunner.java`, `FortressExecutable.java`, `nativeHelpers/runtime.java`, `nativeHelpers/DeterministicRandom.java`:** none open.
- **`scala_src/useful/STypesUtil.scala`** (C and A): taken R-1436, R-1458 and R-470 (C), R-1063 and R-291 (A); left R-307 (a `bool`, `dim` or `unit` static parameter refused by name), R-853 (a specificity that holds by a `Bottom` instance), R-1306, R-1307 and R-1308 (a call that never runs another component's more specific declaration, PLAN's code generator line), each its own member.
- **`scala_src/typechecker/impls/Functionals.scala`** (C only at R-470's call site): 23 open, R-470 taken; the rest the checker's numerals, inference and overloading, as `CLIMB-BATCH-40.md`'s section 5 gives them, and climb batch 40b's R-1444 and R-1456.
- **`scala_src/typechecker/TypeWellFormedChecker.scala`** (A): taken R-1063 and R-1202; left R-776 (a nested call's ill-formed result reported at the inner call) and R-1010 ('F is not in the kind env'), each its own mechanism.
- **`nodes_util/ExprFactory.java` and `syntax_abstractions/phases/Transform.java`** (A): taken R-1441, R-290 and R-1177; left R-693 (walk's `override` check, which cites the factory as a site); R-201 and R-204 are `POSITIVE-VERIFIED`.
- **`Library/RangeInternals.fss`** (G): taken R-609 and R-522; left R-416 (walk's overloading check, which cites the file's ranges as its example), R-659 (a rank-2 or rank-3 range strided both ways, a design limit), R-719 (a comprehension over a long sequential generator, whose chain is `CovariantCollection`'s), R-1435 (K's, its fix in the code generator).
- **`Library/FortressLibrary.fss` and `.fsi`** (P and G; 66 and 51 open, many citing both): none taken beyond the batch's work; the rest as `CLIMB-BATCH-40.md`'s section 5 groups them, and R-462, the comparison against `Unordered` on which walk's library and the prelude disagree, in the traits that P renames but at another operator, its rule undecided by its own notes.
- **`Library/FlatString.fss`** (P): R-138, R-141, R-912, R-913 and R-914, the strings' `indexOf`, `split` and their 16-bit units, each its own mechanism.
- **`Library/Relation.fsi` and `.fss`, `compiler_tests/Compiled17ee.fss`, `tests/RangeTest.fss` and `SetTest.fss`** (P): none open. **`tests/ExclusionRemainderRungH.fss`** (P): R-462, above.
- **Walk's `interpreter/evaluator/Evaluator.java`** (P, `evalExprListParallel` and `forDo` only): R-144, R-29, R-919, R-1318, R-50, R-480, R-1164 and R-1085, each its own mechanism, PLAN's walk line. **Walk's `tasks/`:** none open.
- **`explorations/run-c4/src/MicroGptFlatCheck.fss`** (K): R-342 (walk's overload check skipped on a cached component), which cites the check as an example. **`explorations/apl/mg/MicroGptAplCheck.fss`:** none open.

## 6. How it is run

The batch runs on the workflow of climb batches 22 to 40b: `coordinator/climb-batch-workflow.js` and its manual. Section 4 is each worker's brief word for word; section 1 holds the rest of the manifest.

### The generator

`compile-ladder/plan-41/manifest/` is made from `compile-ladder/plan-40/manifest/` for this record: `lists41.py` holds the briefings of section 1, `gen41.py` writes the block from the record, and `check41.js` checks the block in a scratch copy of the script and, with `--write`, splices it. The batch is one run, so neither takes `--run` or `--with`; `--without <rung>` leaves a rung out, given alike to both, which run in pairs: the check reads the block that the generator last wrote under `OUT41`, and stops on one written for other rungs.

- `BATCH` `41`, the folder `compile-ladder/climb-batch-41/`, the rungs K, C, A, T, P, G in that order;
- no `landsOnlyWith`;
- `writesState` true for T and P, false for the others (section 1's common fields);
- the briefings and checks of section 1, with their reasons; no key holds a backtick, a backslash, a dollar sign or a double quote;
- no rung declaring a count, a crash or a move;
- K and T `STAGE_BLIND`; C and A naming the two stages in a step of their sections with the checker's timing (P-148), P and G naming them in a step without it;
- three pairs of rungs sharing one file each, each section's "Overlaps by file." naming the other rung and the file;
- section 4's characters: ASCII only.

### What every agent reads first

This run is climb batch 41, the one run of the record CLIMB-BATCH-41.md: microGPT's three programs compiled and run on the one library, their quick checks 7 of 7 with no workaround, and the naive costs of the compiled step removed. Its rungs:

- K, the code generator's dispatch through a later supertrait, and a table at each call at an opened size;
- C, the checker's capture of a static parameter's name;
- A, the grammar's templates under the compiled checker, and the expansion's parentheses;
- T, the compiled run time's arms run in line where nothing forks;
- P, the prelude's two designs in the one library: CONVERSE and the deterministic random numbers;
- G, one grain knob for the ranges, the strided ranges and the matrix product.

A request that stands before your brief and does not name your rung is not yours to act on, and it goes into no result of yours. If work of your own role on this rung exists when you start, an earlier launch of your role worked this rung: read the branch's log and the uncommitted files, run nothing again whose log is whole, and say in your report that two launches worked the rung. Each rung holds one to six rows or items, each a wall of microGPT's compiled path, a naive cost of its compiled step, a decision of the curator of 2026-12-11 or a row in the rung's files, with its cause read and, for most, a probe's fix and test beside it: take them one at a time, each with its test first, failing on the base, and its own commit, and report a row that turns out not to be small instead of widening its fix. A test file that you write holds one comment line, which says what the test checks. No two rungs edit one declaration of the code, the library, the tests or microGPT's programs; three files are shared, each by two rungs in declarations of their own: CodeGen.java by K and T, STypesUtil.scala by C and A, and FortressLibrary.fss by P and G. No rung edits the specification; each reports the sentences that its fix makes false. C, A, P and G run the count stage and the distance stage once, C and A with the checker's timing; K and T run neither. No model line changes; K changes one line of each of the two full checks, and runs both under walk once. A, P and G run the microGPT quick checks under walk themselves, which stay 7 of 7, and K, C and A run the compiled quick checks that their fixes reach. The gather runs the demos on the merged tree, and the commit stage the microGPT quick checks under walk and then compiled. For each reserved point of a rung's section, the rung's skeptic runs one program on the base's code and on the rung's, whatever the worker's report says. The gather applies the rungs in the script's order, expected K, C, A, T, P, G.

### Before the launch

The coordinator:

1. **The draft rows filed:** D-1 to D-4 from `compile-ladder/plan-41/rows-to-file.md`, after their runs on the base (each run is the file's), D-1 by `ledger.py rewrite 1460`, the others by `ledger.py add` in their sections; their numbers written into this record in place of D-2 and D-4, in sections 1, 2, 4 and 5 and in `lists41.py`'s keys, where the key names the rows file's heading and so stays.
2. **The gate's new step:** `compile-ladder/plan-41/gate-step.md` applied to the script, the manual and the tools, with `tools/workflow-scenarios.js` passing on the result; the coordinator's one check of `fortress junit` under `FORTRESS_CACHES` that the design asks.
3. **The check of this record by a fresh reader on Fable,** its changes in place, with a go in advance (`references/batch.md`, "The go").
4. **The forks:** G1, P0 and R1 to the review queue at their defaults (items 658, 659 and 660, filed); if the curator answers P0 with (b) before the launch, P's step 1 takes `SQCAP` on comparisons, and the record says so.
5. **The generator,** its checks and the splice, as the manual's "Before the launch", step 4, gives them: `python3 -B explorations/compile-ladder/plan-41/manifest/lists41.py`, then `gen41.py` and `check41.js`, then `check41.js --write`. At this record's commit, `lists41.py` gives 'bad lists 0', `gen41.py` and `check41.js` give 'problems: 0' with a note of the comparand's figures, climb batch 40b's gate, the last landed, and `tools/workflow-scenarios.js` gives 'problems: 0' on the generator's spliced copy (`$OUT41/wf-spliced-41.js`), before the gate's new step. The base is `main`'s head after the splice's commit.
6. **The base build:** `/home/user/fortress-base41`, at `734c73269f`, built with the one library's fourteen jars (section 9), serves if no commit that changes the code, the library or the tests lands on `main` before the splice; else a base build at the new base. Its trial seed (the manual's step 3).
7. **The gate's comparand:** climb batch 40b's, which `last_landed_summary` names (`compile-ladder/climb-batch-40b/gate/summary.txt`), its figures in "The gate", below.
8. **The disk:** 13 GiB or more free for six rungs; `git status --porcelain` empty in the main tree; the planner's probe trees `/home/user/fortress-probe41` and `/home/user/fortress-probe41b`, and `/home/user/fortress-base40` and `/home/user/fortress-base40b`, removed, and today's probes' trees (`fortress-p1435`, `fortress-p1436`, `fortress-papl`, `fortress-pharvest`, `fortress-pnaive`, `-a`, `-b`, `-abc`, `fortress-probe-mg`) once their branches are merged.
9. **The launch from a turn that no message of the curator's started,** a check-in's turn, and **check-ins** for about 13 hours, the bound of "Cost and time", 45 minutes apart, in `<scratchpad>/batch41/checkins.txt`.

### The launch arguments

`Workflow({scriptPath: 'explorations/coordinator/climb-batch-workflow.js', args: {base: '<the full hash of main after step 5>', baseBuild: '/home/user/fortress-base41'}})`, where step 6 lets it serve. The arguments are kept byte for byte.

### The gate, and what it should show

The comparands are climb batch 40b's, in `compile-ladder/climb-batch-40b/gate/`, its figures read there at the planning: 4,333 tests in 73 suites, none failing, among them `CompilerJUTest` 2,094, `OneLibraryJUTest` 220, `OtherCompilerJUTest` 263, `LibraryJUTest` 86, `ParserJUTest` 191, the four system shards 1,038 and `SpecDataJUTest` 130 (`summary.txt`); 72 of 72 atomic runs `PASS`; the count 0 and the distance 0, each with `#crash none`; step 7's list 395 programs, 394 passing, one leaving by an undeclared promotion and 10 joining; microGPT's quick checks under walk 7 of 7 each.

- `testFast`: the compiler track gains K's, C's, T's and G's tests and promotions, and the onelibrary track K's, A's, P's and G's; two suites are new in the misc track, K's `OpenedSizeTableJUTest` and T's `ArmInLineJUTest`.
- `testSystem`: P's and G's walk tests, and their promotions and renamed lines.
- The atomic runs: unchanged, the script's two lists as climb batch 38c leaves them.
- Step 7, the interpreter's suite on the compiled path: no rung declares a program leaving its list. P's and G's new walk tests are tried under both libraries; the walk tests that P renames keep their verdicts; a program of the list that G's knob or leaf reaches compiled keeps its values, since the leaf adds in the recursion's order.
- The checker count: 0; the distance: 0, `#crash none`; reported, never red.
- The team demos at the gather. At the commit stage, microGPT's quick checks under walk, 7 of 7 each, and, by the new step, compiled on the one library, 7 of 7 each (`compile-ladder/plan-41/gate-step.md`).
- K's `OpenedSizeTableJUTest` and T's `ArmInLineJUTest` are suites of their own in `testFast`'s misc track, as climb batch 40's `ClosureTableOrderJUTest` was.

### The ledger

New rows go into the ledger only through `ledger.py add`: D-1 to D-4 by the coordinator before the launch (R-1460's rewrite and R-1461 to R-1463, filed), and a rung's `NEW-<rung>-<n>` by the gather.

- **Closed:** 1435 and 1460, and 1457 where its generic half's test passes, 1455 where its test passes, and 1463 with C4's full check's run (K); 1436, and 1458 and 470 where their tests pass (C); 1063, 1441, 291 and 1202, and 290 and 1177 where their tests pass (A); 1461, and 640 only as T's step 5 gives it (T); 609 and 522 where their promoted tests pass (G); none by P.
- A row that its rung reports not small stays open, with the rung's whole new line; R-1457 at its generic half where K's step 2 does not land.

### After the landing

- **microGPT compiled:** the commit stage's new step gives the three quick checks' verdicts; the coordinator runs once, after the landing, the full checks compiled and C5's check beside C4 compiled (`FULL=1 compile-ladder/plan-41/probes/composition/run3.sh <the landed tree's base build> landed`), expected 40, 40 and 14 of each by the planner's runs (section 9), and reports them to the curator.
- **The speed:** a session of the naive-costs probe's 300-step drivers on the landed tree, unhacked now, C4 and C5 at one and four threads, against the probes' figures, with nothing beside it (`perf-probes/naive-costs/run.sh <tree> steps`), for phase 6's first line; reported, as a measurement of the landed code.
- **The ladder** run again on the landed build (`compile-ladder/plan-38/probes/ladder.sh`), its count and its walls reported to the curator.
- **PLAN:** `compile-ladder/plan-41/plan-change.md`, applied after the landing.
- **The review queue:** forks G1, P0 and R1, consequential, at their defaults (items 658, 659 and 660); `NEW-P-1` and `NEW-P-2` where P files them, with their forks.
- **The post-batch review.**

### For the record-landing workflow

No rung edits a FACTS or POSITIONS entry. After the landing, these name a closed row as open or state a departure that the batch removes: F-490 (K, R-1457), F-491 (K, C and A: the three walls), F-488 and F-489 (K, C and T: the workarounds past the walls, the lookup's share and the task objects' share), F-456 (K, R-1460), F-474 (C, R-1436 and R-1458), F-291, F-70, F-250, F-256 and F-433 (C, R-470, where it closes), F-492 (A, R-1063, R-291, R-1202), F-493 (A, R-1441, R-290), F-58 and F-487 (A, the APL program's checker site), F-350 (T, P and G: each path's forks, the arms' tasks, walk's pedigree, the range's grain), F-356 (G, the product's split), F-83 (G, R-609), F-133 (G, R-522), F-99 (T, R-640, where it changes).

P-33, P-37, P-87, P-175, P-176, P-180, P-186, P-187 and P-188 stay true. P-186's first half is built; its second half, a dynamic grain at each point of use, waits.

### For the skill writer: the passages of `fortress-repo` this batch makes false or needless

The batch writes no skill text. After the landing, the record-landing workflow's skill writer removes or rewrites these passages, each as on this branch; the writer finds each by its words.

- `references/compiler.md`, "What the two paths share", the "Dispatch" bullet: a later supertrait's more specific overload now runs compiled, where K closes R-1457 (its plain half, or both).
- `references/compiler.md`, "Traps of the compiled path", "The compiled path dispatches no overload that comes through a later supertrait": gone where K closes R-1457.
- `references/compiler.md`, "The checker's gaps", "Inference", the sentence on a DSL grammar's expansion refused (R-1441), where A closes it; and phase 4's "walls that only the switch shows" in PLAN that name R-1063 (the coordinator's).
- `references/compiler.md`, "The checker's gaps", the third sub-bullet of a `where` clause's constraint, "a static argument written at a top-level call, against its parameter's bound (ledger R-470)", where C closes it.
- `references/compiler.md`, "Traps of the compiled path", "A compiled parallel `for` runs its bodies at once: use it in a test of parallelism": true now only for a range longer than the knob's value, 16, under either library (G).
- `references/tests-writing.md`, "Names, comments, citations", the last bullet's "a parallel range of sixteen elements or fewer, as `0#16`, runs its bodies in index order": at the knob's value, 16 by default (G).
- `references/revival-changes.md`, "Implementation limits", "Silent defect (R-609)", where G closes it.
- Any other sentence that names a closed row of this batch, found by the rows' numbers at the landing.

## 7. Files cited, with their links

- Records: [POSITIONS.md](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/POSITIONS.md), [FACTS.md](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/FACTS.md), [PLAN.md](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/PLAN.md), [the gap ledger](https://github.com/palimondo/fortress/blob/main/explorations/fortress-gap-ledger.md), [CLIMB-BATCH-40.md](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/CLIMB-BATCH-40.md), [the planner's brief](https://github.com/palimondo/fortress/blob/main/explorations/compile-ladder/plan-41/planner-brief.md), [the gate step](https://github.com/palimondo/fortress/blob/main/explorations/compile-ladder/plan-41/gate-step.md), [the rows to file](https://github.com/palimondo/fortress/blob/main/explorations/compile-ladder/plan-41/rows-to-file.md), [PLAN's change](https://github.com/palimondo/fortress/blob/main/explorations/compile-ladder/plan-41/plan-change.md), [climb batch 40b's review](https://github.com/palimondo/fortress/blob/main/explorations/reviews/batch-40b-review.md), [climb-batch-workflow.md](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/climb-batch-workflow.md).
- Probes: [R-1435](https://github.com/palimondo/fortress/blob/main/explorations/compile-ladder/plan-41/probes/r1435/REPORT.md), [R-1436](https://github.com/palimondo/fortress/blob/main/explorations/compile-ladder/plan-41/probes/r1436/REPORT.md), [the APL program compiled](https://github.com/palimondo/fortress/blob/main/explorations/compile-ladder/plan-41/probes/apl-compiled/REPORT.md), [the prelude's harvest](https://github.com/palimondo/fortress/blob/main/explorations/compile-ladder/plan-41/probes/prelude-harvest/REPORT.md), [the naive costs](https://github.com/palimondo/fortress/blob/main/explorations/perf-probes/naive-costs/REPORT.md), [the compiled step's time](https://github.com/palimondo/fortress/blob/main/explorations/perf-probes/microgpt-compiled/REPORT.md), [the planner's composition probe](https://github.com/palimondo/fortress/blob/main/explorations/compile-ladder/plan-41/probes/composition/notes.md).
- Code: [CodeGen.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java), [STypesUtil.scala](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala), [TypeWellFormedChecker.scala](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/scala_src/typechecker/TypeWellFormedChecker.scala), [Transform.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/syntax_abstractions/phases/Transform.java), [BaseTask.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/runtimeSystem/BaseTask.java), [DeterministicRandom.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/nativeHelpers/DeterministicRandom.java), [runtime.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/nativeHelpers/runtime.java), [RangeInternals.fss](https://github.com/palimondo/fortress/blob/main/Library/RangeInternals.fss), [FortressLibrary.fss](https://github.com/palimondo/fortress/blob/main/Library/FortressLibrary.fss).

## 8. For the coordinator: two lists

### The rows found stale, or whose text is wrong, and the questions of form

- **P-188's last sentence:** "The team's test `library_tests/ComparisonTest1.fss` then runs on the one library as written." By reading, it also needs `SQCAP` between comparisons, which the one library lacks (fork P0); no run shows it, and P's step 1 runs it. A question for the curator, before the launch where it can be: does P-188 take the prelude's `SQCAP` on comparisons with `CONVERSE` (fork P0, way (b))?
- **P-73's answer to D4** (`6ef2a10267`) landed after the brief, which leaves D4 out as waiting for the curator. The record does not take it, since the coordinator's message added P-188 alone. A question for the coordinator: R-797's declarations, the saturating operators over the existing helpers, would be a library rung of this batch's form, in `FortressLibrary.fsi` and `.fss` at the integer types' operators, in declarations that neither P nor G edits; the respelling of R-348's 65 test lines needs those tests compiled against the one library, which they are not until the switch-over. Either a rung of the batch after, or a seventh rung here before the launch. The coordinator's answer, before the launch: P-73 now answers D4 (`6ef2a10267`), and D4 stays out of this batch, for a rung of a batch after it (PLAN's phase 4, step 4, and R-797).
- **R-1460's reproducer** names the speed probe's `run.sh`, whose counting run needs a shadow; the naive-costs probe's JUnit test is the gated form: draft row D-1 rewrote the row to it before the launch.
- **R-1436** names the checker since the probes' merge, as the R-1436 probe's question 2 asked; no rewrite is owed.
- **R-1435's notes** say "Met by the APL program's compiled quick check too ... as `assign` it passes 7 of 7"; with R-1435's fix the APL program needs no `assign` (section 9). The note stands as the record of that probe; K's close carries the fix.
- **F-491's and the APL probe's "three walls" of the APL program:** with the four fixes together the APL program passes, its third wall being R-1435's; no wall stands behind (section 9).
- **The review of climb batch 40b, process finding 3** (a rung that changes the checker runs step 7's listed programs under the one library, `tools/suite-compiled/run.sh`, about 8 minutes): C and A change the checker; the record does not ask them for it, since the manual does not yet, and the gate's step 7 runs them; the coordinator's to adopt in the manual before the launch, and then C's and A's skeptics run it.
- **The naive-costs probe's draft rows** numbered 1457 to 1459 on a copy of the ledger of their day; the ledger has since given 1457 to R-1435's general gap and 1459 to the unboxed-store probe's row. D-2 and D-3 took the next free numbers, R-1461 and R-1462.

### The walls that the next batch would take, in the ladder's order

After this batch, by the planner's runs:

1. None on microGPT's three quick checks, full checks and C5's check beside C4, where the batch lands as planned (section 9); the commit stage's new step and the coordinator's runs after the landing show it.
2. The speed of the compiled step: phase 6's measured costs after this batch's three, the boxes and the store (decisions A and B, the unboxing probes), the transaction checks, the grain's value at four threads, a dynamic grain (P-186's second half).
3. Beside the target: R-1457's generic half where K does not land it; climb batch 40b's open rows on PLAN's lines; fork P0's `SQCAP`, fork R1's difference; the harvest's D3 and D4 for the switch-over; R-288 with the prelude.

## 9. The planner's probe

The batch's base build, and every change of the batch that today's probes wrote, together on the base. No edit of the original tree. Its notes and script are in `compile-ladder/plan-41/probes/composition/`: `notes.md` gives the trees, the commands, each run's lines and the machine; `run3.sh` compiles and runs the three quick checks, or with `FULL=1` the full checks and C5's check beside C4, each with a private copy of a tree's one-library jars.

- **The base build:** `/home/user/fortress-base41` at `734c73269f`: `ant compileAll` 'BUILD SUCCESSFUL', the library order's five jars, `OneLibraryComponents.test` 'OK (14 tests)', `bin/fortress ProjectFortress/tests/BooleanOps.fss`, `git status --porcelain` empty.
- **The walls on the base:** C4 at R-1435, 'Can't assign indexed with bounds ([0,1,2,3,... 15] BY [0,1,2,3,... 15]) ...'; the APL program at R-1063, 'Parameter 'apiName' to the IdOrOpOrAnonymousName constructor was null'; C5 at R-1436, 'Unable to read serialized data for MicroGpt?$juxtaposition...'.
- **The four wall fixes together** (the R-1435 probe's `fix.patch` and `tests.patch`, the R-1436 probe's `r1436-fix.patch`, the APL probe's `r1063.patch` and `r1441.patch`), applied with no conflict: the three quick checks compiled on the one library, no program hack, 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS' each; C5's check beside C4, 'VERDICT: 14 PASS, 0 FAIL of 14 -- ALL PASS'; the full checks refused at one line each, `if s = 0 then g0.assign(...) end`, 'An 'if' clause without corresponding 'else' has type Array1[\RR64,0,4192\] instead of type ().', and with that line as `ignore(...)`, 'VERDICT: 40 PASS, 0 FAIL of 40 -- ALL PASS' each.
- **Every planned code change together** (the four, the naive-costs probe's (a) and (b), the leaf at 16 a dimension and the strided grain), applied with no conflict: the three quick checks compiled 7 of 7 each, their 21 difference lines the same as with the four alone; the walk check 7 of 7 each, its 21 lines the same.
- **Defects:** draft row D-4, filed as R-1463. **Decisions:** no timing, since other agents' timed probes ran on the machine; the leaf in the probe at the per-dimension reading of fork G1.
