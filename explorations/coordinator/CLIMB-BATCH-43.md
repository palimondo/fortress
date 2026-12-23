<!-- The record of climb batch 43, two runs of obvious fixes with known solutions, both fixed on 2026-12-23 at the curator's words of about 03:10 UTC ("Can you trim it down to smaller batch with [rungs] of obvious fixes with known solutions?") and of about 03:14 ("I was hoping for inclusion of the numeral rule, the generic =, the disk cache"), of which run 1 landed and run 2, the disk caches, never ran and is dropped: what they give him, how they are run, and each rung's section, which is its worker's brief word for word. The rest of what was drafted for it is CLIMB-BATCH-44-notes.md. -->

# Climb batch 43

**Closed with its run 1, which landed at 09:46 UTC on 2026-12-23 (`c6a052e766`).** Run 2, climb batch 43b, never ran and is dropped: it was planned for the disk caches in our own design, and the curator chooses between that design and the team's from `reviews/cache-designs-compared-2026-12-23/`. The caches go to the planning of climb batch 44. The close is the coordinator's bookkeeping, not a decision of the curator's. The text below stays as it was planned.

## 1. For the curator

Two runs, fixed now. The first is six fixes that are each a finished patch. The second follows by the same go once the first has landed: the disk caches.

**Run 1, climb batch 43.**

- **N.** Your rule for numbers: a number written beside a value takes the value's type. For `f: RR32 = 0.1`, `f = 0.1` becomes `true`. And your decision on `=`: the library's 82 comparisons between two number types go, for one general `=`. In a power such as `10^n` the 10 keeps its own type, as you preferred ("2 sounds better").
- **D.** A compiled call finds the most specific version of a function also where another file declares it, as the interpreter does. Today it can run a less specific one with no error.
- **Q.** The type checker stops asking the same questions again and again. Its work on the library falls to about a fifth, with every answer the same.
- **T.** Seventeen test programs of the revival's run on the compiled path too. The integer operations of the last batch then have a compiled test in the gate.
- **K.** Loading a class no longer spends most of its time in ten slow lines. The first array of a new length costs a tenth of a second today, and about half of that after.
- **X.** 19 files that nothing uses, about 1,800 lines, are deleted.

**Run 2, climb batch 43b, after it.**

- **S.** `fortress run` runs the program that you just compiled. Today, after an edit, a type check and a compile, the old text prints. And a changed library no longer leaves old constants in your compiled program.

**Questions for you:** none. Two cases of the numeral rule stay as they are today, and nothing here decides them: `n SEQV 7`, and `=` between two numbers that no type can hold both, such as a `ZZ64` and an `RR64`.

**Left out,** each kept for the next planning: everything else that refuses a program or reads a rule.

**Time and tokens.** Run 1: about four to four and a half hours from its launch to the push. The rungs take about 90 minutes, the merge 30, the gate 95 to 105 (105 at the last landing), the checks of the three model programs and the push 25. About 8M to 10M tokens: the last run paid 1.38M a rung with its share of the merge and the gate, and three of these six are small. Run 2: about four and a half hours. The rung takes about 130 minutes by the size of its patches, the merge about 25, the gate about 90 and the last stage about 10, as at run 1, whose gate ran from 07:05 to 08:33 UTC. A red gate adds about an hour, as it did there. About 2M to 3M tokens, a rough figure: at climb batch 42d the merge, the review, the gate and the last stage took 2.7M for eleven rungs, and a worker 0.4M for each of its launches.

## 2. How it is run

`explorations/compile-ladder/plan-43/manifest/`: `lists43.py` holds each rung's one line, points to report and briefing; `gen43.py --run N` writes the block of the script from this record and those lists; `check43.js --run N` checks it and splices it with `--write`. The minutes only order the start.

| run | rung | slug | title | phase | minutes |
|---|---|---|---|---|---|
| 1 | Q | `rung-checker-answers-asked-once` | The checker's repeated comparisons, answered once, by four patches | 4 | 60 |
| 1 | D | `rung-compiled-call-reaches-functional-method` | A compiled call reaches another component's functional method and its generic declaration, by the probe's patch | 4 | 55 |
| 1 | N | `rung-numeral-beside-value-generic-equals` | A numeral beside a value takes the value's type, and one generic = replaces the library's 82 between number types, by five patches | 4 | 70 |
| 1 | T | `rung-tests-else-clause-compiled` | Seventeen test programs respelled so that the compiled path runs them | 4 | 35 |
| 1 | X | `rung-dead-files-deleted` | Nineteen files that nothing uses and two cache folders deleted | 6 | 25 |
| 1 | K | `rung-loader-ten-slow-lines` | The class loader's ten slow lines | 6 | 24 |
| 2 | S | `rung-cache-records-component-facts` | Each cache entry with a record that one function judges, then the facts that a component publishes | 6 | 130 |

Fields common to the rungs: no rung writes state, brings a gate step, lands only with another, declares a checker count or a crash, or has the stage as its test. No program leaves step 7's list.

**The merge of run 1.** The gather applies the rungs in the order Q, D, N, T, X, K. The planner did so on `bffa3893cc`: no conflict, and the coordinator did the same with S's two patches after them. The shared files, each at declarations of its own: `CoercionOracle.scala` and `Functionals.scala` (Q, N), `STypesUtil.scala` and `OverloadingOracle.scala` (Q, D), `CodeGen.java` (D, N), `Naming.java` (N, K), `tests/RR32SiblingRungV.fss` (N, T).

**What ran on the merged patches.** All six rungs' patches build on `bffa3893cc`, and apply cleanly on `08a71b7fdb`, the asDebugString change that landed since.
- *The 52 demos*, on all six on `bffa3893cc`: 52 of 52 reached their end, exit 0 and no "fail". 50 ended within the driver's 600 s. `Generator2Demo` and `BirdCount1z` hit that limit at a load of 15 to 30, with no error, and ended when run again with 2,400 s.
- *The byte oracle*, on Q, K, X, T and D on `08a71b7fdb`, beside `main` there: every step exits 0, 339 jars, 35 differing, the control's 52 flips caught. Every difference is D's or a name. In the one library's jars, the 26 classes that D's probe names (its report, section 4) and no other: 17 in `FortressLibrary`, 6 in `String`, 2 in `FlatString`, 1 in `List`. In the instructions, 25 of them, the two CC64 programs' main classes and the 41 stamped classes that differ change only in the called name of an `=` or a `||`, now D's set. `List`'s class differs in the checker's running numbers alone (`E#160` is `E#156`). `FirstLoadThreadsRungG`, `FlatArrays2`, `FlatArrays` and `ArrayAlgebra` differ in a table's name that holds the folder that the run started from, and are the same without it. No prelude jar differs. So Q, K, X and T change no class file but for those running numbers.

### What every agent of run 1 reads first

This run is climb batch 43, run 1 of the record CLIMB-BATCH-43.md: six finished fixes. A rung is meant to take about 90 minutes, its worker and its skeptic together. Each rung applies patches or a list that are on file and builds nothing beyond them. If a patch does not do what the section says, stop and report it: no rung repairs a patch's design, and none takes an open row beyond its section's, whatever file it edits. Commit the applied patches first, before your tests are complete, so that your skeptic can read them early.

The runs that a section cites were made on this batch's code by a probe or by the planner. They stand: run none of them again. No rung runs a whole suite or a demo, and no rung makes a second pass for the checker's speed: Q is that pass. The gather runs no demo either: the planner ran the 52 on the six rungs' patches merged (section 2 of the record).

Every wait is under 240 s, and the call that waits is the only call of its message. No more than one 4 GB JVM of yours runs at a time.

A skeptic here checks that the landed code is the patch on file, that the rung's tests fail on the base and pass on the change, and the points of the section's line for the skeptic; it looks for no wider work.

The gather applies the rungs in the order Q, D, N, T, X, K, which is known to merge cleanly.

For the gate's agent alone, and only where its role is the whole gate, steps 1 to 9: two things beside those steps.

1. Before step 3's copies, look into `default_repository/caches/bytecode_cache/`. It must hold `fortress.AnyType.jar`, `fortress.CompilerBuiltin.jar`, `fortress.CompilerLibrary.jar`, `fortress.CompilerAlgebra.jar` and `CompilerSystem.jar`. If one is missing, run the library order, whatever step 2's build printed: a repair's own build may have emptied the caches before yours.
2. If `tmp/gate-batch-43/` holds the started- mark of another gate, that gate ran on other code, and your step 7 would find its one library and reuse it: a false green. So after your step 1 and before your step 2, move its outputs aside, with M the name of your own mark: `G=tmp/gate-batch-43; mkdir -p $G/before-$M && find $G -mindepth 1 -maxdepth 1 ! -newer $G/$M ! -name 'started-*' ! -name 'before-*' -exec mv -t $G/before-$M {} + ; mkdir -p $G/out`. It moves only what is older than your mark, so a resumed launch can run it again without harm. Say in your result what it moved.

A gate that runs again only the stages that a repair's files touch moves nothing: its step 7 needs the copies that stand there.

### What every agent of run 2 reads first

Run 2 never ran and is dropped (the head of this record). Launch nothing from its three parts: this one, "Before the launch of run 2" and rung S.

This run is climb batch 43b, run 2 of the record CLIMB-BATCH-43.md, on run 1's landed tree: one rung, S, the disk caches, two patch series on file, the second on the first. The rung applies them on what run 1 landed and proves them; it repairs no patch's design. If the second series fails, the first lands alone.

The runs that the section cites stand: run none of them again. The rung runs no whole suite, no demo and no second pass for the checker's speed: its edit of the checker is one counter and one table.

On a tree that holds the rung, the caches follow a new rule, and the manual still gives the old one. An entry counts where its record holds, by content. So `touch` forces no compile: change the text, or delete the program's record, `analyzed_cache/P-*.rec`. After an edit of a library source, `fortress compile` of that component is enough. `fortress compile -debug repository 1` says why an entry did not count.

Every wait is under 240 s, and the call that waits is the only call of its message. No more than one 4 GB JVM of yours runs at a time.

The rung deletes four Java sources, and no step of the build removes the classes of a deleted source (R-1680). So the gather runs `ant clean` once in the main tree, after it has applied the rung and before anything is built there. It deletes the caches too, and the next build fills them again only by the library order. The rung deletes no test file: a suite whose count falls is a fault.

For the gate's agent alone, and only where its role is the whole gate, steps 1 to 9: two things beside those steps.

1. Before step 3's copies, look into `default_repository/caches/bytecode_cache/`. It must hold `fortress.AnyType.jar`, `fortress.CompilerBuiltin.jar`, `fortress.CompilerLibrary.jar`, `fortress.CompilerAlgebra.jar` and `CompilerSystem.jar`. If one is missing, run the library order, whatever step 2's build printed: a repair's own build may have emptied the caches before yours.
2. If `tmp/gate-batch-43b/` holds the started- mark of another gate, that gate ran on other code, and your step 7 would find its one library and reuse it: a false green. So after your step 1 and before your step 2, move its outputs aside, with M the name of your own mark: `G=tmp/gate-batch-43b; mkdir -p $G/before-$M && find $G -mindepth 1 -maxdepth 1 ! -newer $G/$M ! -name 'started-*' ! -name 'before-*' -exec mv -t $G/before-$M {} + ; mkdir -p $G/out`. It moves only what is older than your mark, so a resumed launch can run it again without harm. Say in your result what it moved.

A gate that runs again only the stages that a repair's files touch moves nothing: its step 7 needs the copies that stand there.

### Before the launch of run 1

1. `asDebugString`'s small change landed on `main`, or held back until the batch's push. Until the push, nothing else goes to `main`'s library, sources or tests.
2. The base build at `main`'s head, `/home/user/fortress-base43`, by the manual's "Before the launch", steps 2 and 3.
3. The disk: the script's floor for six rungs is 13 GiB, and `df` shows 26 available.
4. The block of run 1 is in the script (`check43.js`'s last lines say so). If this record changes, run `lists43.py`, `gen43.py` and `check43.js --write` again, then `workflow-scenarios.js`.

The launch: `Workflow({scriptPath: 'explorations/coordinator/climb-batch-workflow.js', args: {base: '<full hash of main's head>', baseBuild: '/home/user/fortress-base43', lanes: 4}})`.

### Before the launch of run 2

1. Run 1 landed and pushed, `c6a052e766`. None of its review's findings touches a file of S but by the two folders that X deleted, which the section no longer names.
2. The base is the commit that holds this record, the patches and the spliced script. The base build is `/home/user/fortress-base43b`, by the manual's "Before the launch", steps 2 and 3.
3. The block of run 2 is in the script (`check43.js --run 2`'s last lines say so), and so are its name and the number of agents that run at a time. If this record changes, run `lists43.py --run 2`, `gen43.py --run 2` and `check43.js --run 2 --write` again, then `workflow-scenarios.js`. Ten of that checker's scenarios name a second rung, which this block lacks, so it runs on `two-rungs.py`'s copy of the script, where rung K of run 1 (the script at `c6a052e766`) stands beside S.
4. The disk: the script's floor for one rung is 5.5 GiB.

The launch, on the curator's word that names it: `Workflow({scriptPath: 'explorations/coordinator/climb-batch-workflow.js', args: {base: '<the full hash of the base>', baseBuild: '/home/user/fortress-base43b', lanes: 4}})`. With one rung, the number of lanes changes nothing.

**Why one rung and not two.** The second series applies only on the first: without it, eight files conflict. The script cuts every branch from the base, so a second rung would hold the first series again, and the gather would meet those edits twice, once with the first skeptic's corrections and once without. It would save no time, since its tests need the first series built, and it would pay a second worktree, build and reading of the nine files that the two share. By the probe's measure the two are 1.25 rungs of patches on file. What two rungs would give, that the first lands if the second is refused, the section gives: its commits stand apart, and come out alone.

**What was tried on run 1's code.** On the landed tree the seven patches apply in this order with no conflict, the distance stage's two scripts run to their end on the result, and the count stage's checksum is that of the new `StaticChecker.java`. The caches' worker built run 1's code with its six patches at `084ebfb544`, from which the landed tree differs by one new test file, and ran the three classes and the one library's fourteen components on it, all green (the report's sections 6 and 8). The two stages themselves, the oracle, `MethodSizeJUTest` and every suite have not run on it.

### The gate, and what it should show

Run 1's comparands are climb batch 42d's (`compile-ladder/climb-batch-42d/gate/`): 4,551 tests, 72 of 72 atomic runs, the count 0 and the distance 0, step 7's list 477 programs. The new tests raise the counts of `testFast` and `testSystem`; no suite loses one, but for the four expected failures that N promotes or moves and the three that D does. Step 7 tries T's seventeen programs and N's changed ones, and gains those that pass, `FixedWidthOverflowRungB`, `NumeralOwnTypeWalk`, `SumSignAccumulator`, `longPrim` and `simpleSum` with them by the probe's count. The count stage takes less time than before.

Run 2's comparands are run 1's (`compile-ladder/climb-batch-43/gate/`). `testFast` gains the twelve methods of `CacheRecordsJUTest` and three of `ComponentFactsJUTest`. No suite loses a test: S deletes and renames no test file. Step 7's list and the count stay as they are. The distance stage says that every shadow edit matched.

### After the landing

- `rungs.csv`: the phases of the table above.
- FACTS, POSITIONS, PLAN and the queue, which this planning does not edit. N: items 713 and 714 stay open; 715 is answered; P-173 gains the words on a value that counts as beside a numeral, and P-165 and P-173 lose those on what the tree still does; F-69, F-324, F-341, F-342, F-349, F-366, F-571, F-599 and F-622 change. D: F-444 and F-603. X: F-591 names two folders that are gone. PLAN's list loses the lines of N, D and Q and the test edits of R-1293, and keeps the rest of the dead code and the array factories' witness.
- D's programs that its section leaves out go into the family's file, `tests/CrossComponentDispatchWalk.fss`, in a later rung.
- S, before any later batch is launched: the manual's sentences that the rung's report lists, in `build-and-caches.md`, `compiler.md`, `worktrees.md` and `tests-running.md`. Until then each worker is told to `touch` what a `touch` no longer compiles. FACTS: F-589 turns round, F-591 and F-100 lose a sentence, and one is new. Queue and PLAN: the disk caches' lines.

## 3. The rungs

### Q. The checker's repeated comparisons, answered once, by four patches

**Wrong today.** The checker's work over the library grew from 383.0 to 602.7 million tree nodes walked with the four small integer types. At every use it asks three questions again: which of a name's declarations are alike, which coercions a type has, and which of a call's candidates is more specific.

**Right after.** 130.4 million nodes, every answer the same.

**What you do, in order.**

1. The four patches of explorations/perf-probes/checker-library-growth/patches/, `git apply` in order, one commit each, one build after the last.
2. Two unit tests of the amount, in `TypeSchemaAnalyzerJUTest` and in a test of `TypeAnalyzer.answered` in the form of `ReductionMemoJUTest`: `removeDuplicates` over 2n types of n outlines makes at most n comparisons of written types; and a judgement on two types asked again is not computed again. They catch the defect itself, an amount that nobody watched. Run the first on the base build too, where it fails by its count; the second needs the memo of patch 2, which the base lacks.
3. The unit classes that the probe's report names in its section 5, with your two, by `ant testOnly`. Then, in one JVM against the prelude, the `.test` files of `compiler_tests/` whose keys name an ambiguous call or coercion, 'Invalid overloading', 'multiple declarations' or 'the return type of', about 110: they catch a refusal that an answer reused wrongly would lose.
4. The count stage on the base build and on your tree: the two tables and outputs equal, and the seconds.

**Already shown, not yours to run again.** The probe's audit of 6.4 million reused answers, none different, and the checked trees of the library's 15 units, equal. The byte oracle on the merged patches (section 2 of the record).

**What this rung does not do.** No other memo, no profile, no change of a patch.

**For the skeptic.** The first test fails on the base for its count; the count stage's tables are equal.

**Files.** `types/TypeSchemaAnalyzer.scala`, `types/TypeAnalyzer.scala`, `typechecker/CoercionOracle.scala`, `typechecker/TraitTable.scala`, `overloading/OverloadingOracle.scala`, `useful/SExprUtil.scala`, `useful/STypesUtil.scala`; the unit tests.

**Rows.** None: the slowdown has no row.

**Reserved points.** An answer of the checker that changes. None is expected.

### D. A compiled call reaches another component's functional method and its generic declaration, by the probe's patch

**Wrong today.** With an api's `choose(s: S)` and another api's `trait V extends S` that declares `choose(self)`, the compiled `choose(s)` at a `V` held as an `S` runs `choose(s: S)`; walk runs `V`'s (R-1307). The same with a more specific generic declaration (R-1635). Three more faults of the same dispatch: R-1662, R-1663, R-1664.

**Right after.** Each prints what walk prints.

**What you do, in order.**

1. explorations/perf-probes/dispatch-functional-methods/prototype.patch, `git apply`, one commit, one build.
2. The tests, all compiled tests in `ProjectFortress/compiler_tests/`, each run on the base build first, where it must fail as its row says:
   - the three expected failures renamed without the `XXX`, their components too, their keys now those of a passing run: `XXXCrossComponentDispatchMethod`, with `CrossComponentDispatchMethodLink.test` folded into it, `XXXOverloadTwoGenericBare` and `XXXOverloadExistentialMeet`;
   - four programs of explorations/perf-probes/dispatch-functional-methods/ and beside it, with an `assert` in place of each `println`: `DfmMethOne` (R-1662), `DfmTwoOwn` (R-1663), `DfmFwRun` with its two helper components (R-1664), and R-1635's `GenBelowPlain` with `GenBelowA` of explorations/compile-ladder/rung-compiled-generic-call-reaches-plain/probes/skeptic/. Walk's lines in the report's section 3 are the values to assert. Give each a name that says what it checks;
   - in `one_library_tests/`, one program that asserts for a `ZZ16` 3 and an `RR64` 3.0 that `a = r` and `a =/= r` are not both true, and nothing about which one is.
   They catch a call that runs a less specific declaration with no error, and three crashes or wrong bodies; the three expected failures hold only some of the forms.
3. The tests of step 2 on your tree, and the tests of `compiler_tests/` named for a cross-component dispatch, in one JVM. The count stage on the base build and on your tree, its tables equal, and the seconds.

**Already shown, not yours to run again.** On this code the probe ran 235 compiled tests, 204 programs under walk, `ant testOneLibrary`, and the comparison of the class files: its report, sections 3 and 4.

**What this rung does not do.** The probe's other programs do not move into the family's file here. No defect of walk (R-1665, R-1666).

**For the skeptic.** The patch as landed is the file; each new test fails on the base and passes; `XXXGenericBoundsMeet` stays, by R-537. Leave the gather one program for the merged tree, `InGeneric.fss` of explorations/perf-probes/generic-equals/programs/: there rung N's generic `=` is the chosen declaration, and `Plain`'s own `=` runs below it, as under walk. If it does not, the gather writes the row; it holds nothing.

**Files.** `useful/STypesUtil.scala` (`reachedOverloadings`), `overloading/OverloadingOracle.scala` (`lteq` of two functionals), `compiler/OverloadSet.java`, `compiler/codegen/CodeGen.java`, `compiler/OverloadRewriteVisitor.java`; the tests.

**Rows.** The gather closes 1307, 1635, 1662, 1663 and 1664, and rewrites 537: its half with a generic principal member is cured, and `XXXGenericBoundsMeet`, a set with no principal member, stays.

**Reserved points.** A test of the compiled suites whose verdict changes, beyond the three promoted.

### N. A numeral beside a value takes the value's type, and one generic = replaces the library's 82 between number types, by five patches

**Wrong today.** `f = 0.1` is false for `f: RR32 = 0.1`, on both paths; `r = 3000000001` is true for `r: RR64 = 3000000000`; `300 + c` for `c: NN8 = 200` overflows compiled; `i = u` is false for a `ZZ32` 1 and an `NN32` 1, though `i <= u` is true.

**Right after.** The curator's rule (P-173): beside a value a numeral takes the value's type, in every call. A value counts as beside a numeral only where the declaration takes both at one type, his answer to item 715 ("2 sounds better"). And his decision on `=` (P-165): one generic `opr =[\T\](a: T, b: T) = a SEQV b` beside each type's own, and conversion does the rest.

**The brief that this section rests on** is section 14 of explorations/perf-probes/generic-equals/REPORT.md, "For the rung's worker: patches 1 to 4 and the second way", written by the worker who made the patches: the order, what each test shows, what ran on this form and what did not, the traps. Where it differs from an earlier section of that report, it holds. This section adds only what follows.

**What stays as it is today, and your report says so.** `n SEQV 7` is false for `n: ZZ64 = 7` (item 713), and `=` between the ten pairs of number types that no type takes both, as a `ZZ64` and an `RR64`, is false (item 714). `5-seqv-not-decided.patch` is not applied.

**What you do, in order.**

1. The five patches, `1-integer-default`, `2-numeral-beside-value`, `3-meeting`, `4-generic-equals` and `6-one-type`, `git apply` in this order, one commit each, then one build. Push them before anything else, so that your skeptic can read.
2. The tests that failed before the patches: on the base build, only `NumeralEqualsNumberWalk` and `NumberMixedEqualityWalk` with their new cases, which fail as the report's section 4 quotes. They catch a numeral read at another type than its neighbour's, and a pair of number types that no longer meets.
3. What did not run on this form and is yours: each test of `compiler_tests/` and `one_library_tests/` that the patches change or add, and the prelude's tests whose names or programs hold numerals, coercions, overloading, inference or equality, in one JVM, once (the report's section 4 gives the two lists). They catch an answer of the prelude's that `6-one-type` changes. The rest that did not run is the gate's: `ant testOneLibrary` with the whole of `testFast`, step 7, the count stage on the merged tree, microGPT.
4. The answers: the table of the report's section 3 on your tree on both paths, by its programs, as section 14 corrects it at the powers and the shifts; `n SEQV 7`; and `PairsMatrix`.
5. The specification: the twelve passages of the report's section 8 with its new words, and the changes and the three more passages of its section 14, under two new entries of Appendix I, revival-numeral-beside and revival-generic-equals, with a callout at each passage.
6. The count stage on the base build and on your tree: the tables, and the seconds.

**What this rung does not do.** No other row of numerals, though it lies near: R-1669 to R-1672 stay. No change of a team test: `tests/generatorTest.fss:39` stays as it is.

**For the skeptic.** Both paths at `10^n`, `1 LSHIFT n`, `n SEQV 7`, `n = x` for a `ZZ64` and an `RR64`, and a call with two typed values of different types beside one numeral, against section 14. The new words of the specification against what the code does. The drift: one place decides a numeral's type at a call, `typedApplicationOfChecked`, and one in walk.

**Files.** The 32 of the patches, `Library/Format.fss` not among them in the end; two thirds of the lines are in `typechecker/impls/Functionals.scala`, `interpreter/evaluator/values/OverloadedFunction.java` and `Numerals.java`. The specification: the passages of step 5.

**Rows.** Three expected failures that open rows name go or are renamed by the patches, `XXXNumeralBesideTypeParameterWalk` (R-1017), `XXXInferComboCap` (R-506) and `XXXOneLibraryFixedWidthOverflowRungB` (R-1277). So your `record.md` holds, for the gather, the close of 1017, 1444, 1566, 1628, 1661 and 506 with each one's test, and the whole new line of 1277, which stays open, narrowed to `k(W, 40)` (the report's section 6), and of 1449, 528, 1016, 1307 and 1166, as the report's section 9 says; 1307 closes with rung D.

**Reserved points.** An answer of the library, the suites or microGPT that changes beyond the report's sections 3 and 14. A line of the team's changed beyond the library's declarations of `=`, `=/=`, `assert` and `deny` of two values.

### T. Seventeen test programs respelled so that the compiled path runs them

**Wrong today.** Seventeen programs of `ProjectFortress/tests/`, all the revival's, end a `typecase` over an `Any` with `else => v.asString || ...`. `Any` declares no `asString`, so the compiled checker refuses each file (R-1293), and no gated compiled test holds the integer operations that climb batch 42d carried.

**Right after.** The compiled path accepts the line, and step 7 of the gate takes each file that passes.

**What you do, in order.** Tests alone; no source, no library.

1. explorations/compile-ladder/plan-43/patches/T-else-clauses.patch, `git apply`: in each of the seventeen, `else => v.asString || ...` becomes `else => "" || v || ...`, which gives the same text. One commit.
2. `tests/ArrayFactoryNumberTypes.fss:40` (R-1653): `b DOT b` moves into a `typecase` that names `b` a vector, `typecase b of v: Vector[\ZZ32,2\] => v DOT v else => 0 end`, and the assertion keeps its value 8.
3. Each of the eighteen files under walk through the harness, and compiled against the one library as step 7 does, by its tool over a list of them. A file that another line still stops keeps its respelling: report the line, change nothing more. `NativeHelperShiftPowerWalk` is expected to stop on your tree at its shifts of a `ZZ64` or an `NN64` by a written numeral (R-1277): rung N cures them, so step 7 tries the file on the merged tree.

**The test first.** None: this rung is tests. What it catches from now on is an integer operation of climb batch 42d that breaks compiled, which nothing holds today. Its proof is step 3.

**What this rung does not do.** No other respelling, no change of an asserted value, no team file.

**For the skeptic.** The diff changes no assertion's value and drops none.

**Files.** The seventeen of the patch and `tests/ArrayFactoryNumberTypes.fss`.

**Rows.** The gather closes 1293 and 1653.

**Reserved points.** None.

### X. Nineteen files that nothing uses and two cache folders deleted

**Wrong today.** 19 source files have no caller, about 1,800 lines, and the repository makes two folders in every caches folder, `presyntax_cache` and `syntax_cache`, that no code reads or writes (F-591).

**Right after.** They are gone and nothing else changes.

**What you do.**

1. Search each name of the patch once more on your base, as a whole word, over `ProjectFortress`, `Library`, `bin`, `build.xml` and `explorations/coordinator/tools`. The planner's search of 2026-12-23 found the hits that the patch edits and no other: `MethodSizeJUTest`'s and `huge-methods.known`'s entry of `HygienicRenamer`, a commented block in `FortressTransformer.java`, and the two folders' lines in `ProjectProperties.java` and `.gitignore`. The name `OverloadingChecker` also names the live class of `typechecker/`, and `Common` a Scala trait: the deleted ones are those of `scala_src/overloading/` and `compiler/codegen/`.
2. explorations/compile-ladder/plan-43/patches/X-dead-files.patch, `git apply`, one commit, one build.
3. `ant testOnly -DtestPattern=MethodSizeJUTest`, and one compile and run of a program into an empty caches folder, which shows that no command needs the two folders.

**The test first.** None: a deletion that a program could observe would be a wrong one. Its proof is the build, and the byte oracle on the merged patches (section 2 of the record).

**What this rung does not do.** No dead method, branch or comment beyond the patch.

**For the skeptic.** The search of step 1 on five of the names, chosen by you.

**Files.** Those of the patch.

**Rows.** None.

**Reserved points.** A command or a tool that worked and no longer does.

### K. The class loader's ten slow lines

**Wrong today.** `Naming.mangleIdentifier` spells a name for the JVM by nine calls of `String.replaceAll`, each of which compiles a regular expression, for every name in every instruction: 51 % of the time of making classes. `InstantiatingClassloader` keeps the names that it has loaded in a `Vector` and searches it from the start at every load: 18 %. The first array of each new length costs 112 ms, and took 48 ms on a scratch copy with these ten lines changed (explorations/reviews/architecture-debt-2026-12-22/runtime.md, T1).

**Right after.** The same names and the same classes, sooner.

**What you do.**

1. explorations/compile-ladder/plan-43/patches/K-loader-lines.patch, `git apply`, one commit, one build: the nine calls become `replace` of plain text, and the `Vector` a concurrent set.
2. A check of the nine replacements in a scratch class under your `tmp/`: the base's method and yours give the same text for each class and method name of the one library's fourteen jars, and for a name that holds each of the nine characters.
3. The size program of runtime.md's appendix at 200 lengths, once on the base and once on your tree: the seconds, as the cause's confirmation. Nothing more is measured.

**The test first.** None: no program can see it. Its proof is step 2 and the byte oracle on the merged patches (section 2 of the record).

**What this rung does not do.** The array factories' witness, a failed class's first error and the kept exceptions wait for the next planning.

**For the skeptic.** The set is safe where two threads load two classes at once, as the `Vector` was: `loadClass` holds a lock for each name, not one for all.

**Files.** `runtimeSystem/Naming.java` (`mangleIdentifier`), `runtimeSystem/InstantiatingClassloader.java` (`history`).

**Rows.** None.

**Reserved points.** A name that is spelled otherwise. None is expected.

### S. Each cache entry with a record that one function judges, then the facts that a component publishes

**Wrong today.** `fortress compile` judges an entry by file dates and never looks at the jar, so the old program can run with no word (R-757, R-1612 to R-1619). And the code generator takes facts out of other components' entries and tells nobody: a program keeps the constant that a changed coercion gave it (R-1611), and one source gives two sets of class files (R-1576).

**Right after.** Deleting an entry may cost time and never changes a result; an entry counts only if a new compile would make the same one now; one function says so; what was read is recorded, by content (explorations/reviews/disk-caches-2026-12-22/REPORT.md, section 4.1).

**The brief that this section rests on** is explorations/perf-probes/disk-cache-record/REPORT.md, by the worker who made the patches: the record's lines (section 1), each row's test and what it said on the base (2), what went and what stays (3), what a user notices (4), the second series (6), the traps (7). This section adds only what follows.

**Two series, one rung.** The first is `patches/` of that folder: the record and its judge. The second is `s2/`: the facts. If the second fails a proof that you cannot mend in half an hour, take its commits out, say so, and the first lands alone with its nine rows.

**What you do, in order.**

1. The first series, `patches/0001` to `0004`, then the second, `s2/0001` and `s2/0002`, `git apply --index` in this order, a commit each. Then explorations/compile-ladder/plan-43/patches/S-1-distance-anchor.patch: 0001 changes a call that the distance stage's `shadow-patch.py` looks for. After the last, `ant clean` and one build: the series deletes four sources, `PathTaggedApiName`, `DerivedFiles`, `IO` and `IOAst`, and no build step removes their classes (R-1680). Push, so that your skeptic can read.
2. The three classes, by `ant testOnly`, once: `CacheRecordsJUTest`, twelve methods, `ComponentFactsJUTest`, three, and `NumeralCoercionFoldJUTest`, ten; then `MethodSizeJUTest`, which reads every class of the build and which no run of the series holds yet. The first catches an old program that runs after an edit, a copy, a killed run or a change of library with no word; the second a constant that outlives its source, and a component that is checked twice or made from a kept tree that differs. No suite shows any of it, since each starts from an empty folder. How they fail without the patches stands in the report, sections 2 and 6, on code that run 1 leaves as it was: quote it, and run none of it again.
3. The compiled tests of `compiler_tests/` and `one_library_tests/` that are named for a numeral, a coercion or an opened type, in one JVM: they catch a constant that is lost with no error where run 1's numeral rule and the facts meet, two changes whose programs never ran together.
4. The byte oracle once, on the final code, the base build beside your tree. What may differ, and nothing else: the numerals that are constants now, 90 of them in 63 classes of `FortressBuiltin` on run 1's code (explorations/perf-probes/component-summary/tools/class-diff.py shows the kind of each line), and such numerals in the classes stamped from them; the numbers of `List`'s two opened names; a table's name that holds the start folder. The base's order of compiles hangs on identity hashes, so its `FortressLibrary` can differ in numerals too (R-1540). If another class differs, find the series that did it.
5. The count stage once: the landed total, no crash, `#shadow` that matches. Not the distance: `shadow-patch.py` and `add-patch.py`, run on your sources, end with no `AssertionError`, and the gate runs the stage.

**Already shown, not yours to run again.** The first series, before run 1: the prelude's five jars and 405 programs of `compiler_tests/`, byte for byte the base's; 13 of the one library's 14 jars; a worktree seeded from it; the linker's rewriting (the report's section 8). The second: the 405 programs over a folder without the library's trees (section 6). On run 1's code: the build, the three classes, which you run once more only because your tree is the one that lands, and the one library's fourteen components, `OK (28 tests)`, 12 jars the same (section 6).

**Traps.** `touch` forces no compile any more, though the manual still says so: change the text, or delete the program's record, `analyzed_cache/P-*.rec`. A program whose class files you compare lies outside both trees (R-1668). A test that copies the library puts it in a folder named `LibraryBuiltin` or `Library`.

**What this rung does not do.** `fortress run` still judges nothing, so the build goes on emptying the caches, and `build.xml`'s macros stay. No R-342. No class headers in the facts (R-1610), no refusal by `run`. The saving that the report's section 5 names is not taken.

**For the skeptic.** Whether the landed code is the patches. Read whole what came last and rests on reading in part, the table of opened types and `GraphRepository.namesOpenedType` (the report's section 6). A search for a ninth place that judges an entry by a date, a hash or a stamp: `ManglingClassWriter.componentJar` is known, and why it stays is the report's section 3. By a program each: two components that each declare what the other's code asks for; a compile that is refused after one that passed; a compile over a folder that the base build filled. In each, what `run` prints is what the sources say, or it stops.

**Files.** The 44 of the patches: `repository/` (`CacheRecord`, `FileState`, `ComponentFacts` and `CacheRecordsJUTest` new, `DerivedFiles`, `IO` and `IOAst` gone), `compiler/PathTaggedApiName.java` (gone), `useful/WholeFile.java`, `compiler/FactsPublisher.java` and `compiler/phases/PublishPhase.java` (new), `compiler/codegen/CodeGen.java`, `NumeralCoercionFold.java` and `ComponentFactsJUTest.java`, `compiler/phases/`, `Shell.java`, `compiler/StaticChecker.java`, `scala_src/typechecker/Formula.scala` and `staticenv/KindEnv.scala`, `bin/fortress_classpath`, `bin/run_classpath`, `build.xml`, `seed-worktree.sh`, `harness-one.sh`. The two stages' tools. No test file is deleted or renamed, so no suite's count falls.

**Rows.** Your `record.md` holds, for the gather, the close of 757 and 1612 to 1619 with each one's method, and with the second series of 1576, 1611, 1667 and 1540; the new line of 1242, which can no longer come back with no word (the report's section 2); and the new text of F-589, F-591 and F-100 with the new fact of the report's section 9. Your `REPORT.md` holds the list of the manual's sentences that go, from that section, corrected to what landed.

**Reserved points.** A command that now compiles again where it did not, in a use that a script or a test of ours relies on. A program that compiled and is now refused, or the other way round. A component that a compile now checks where it checked none: which, and for which question.
