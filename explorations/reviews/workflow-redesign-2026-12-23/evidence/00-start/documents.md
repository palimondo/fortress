<!-- A catalogue of the documents that say how the climb batches are run, how long each stage takes, what runs beside what, how builds and caches are shared, how the suites and the gate came to be, and what failed; made on 2026-12-23 for the study of the climb batch workflow, so that a reader goes straight to the section that gives a reason. -->

# Documents on the batch workflow, by the question that they answer

How to read this. Paths are under `explorations/` unless they start with another folder. A date is the date of the document's first commit. SPEED marks a document that measured time, or that tried or refused to run things side by side. "Overtaken" names what no longer holds. `bash explorations/coordinator/tools/facts-extract.sh 'doc:PATH#HEADING'` prints a section, with the path from the repository's root.

The parts, in order: the ten to read first; the shape of the workflow; the gate and its steps; the suites and their parallel runs; builds, caches and worktrees; what failed, and the guard that came of it; time and cost; his words on speed and on tests; the batch records; the post-batch reviews; what only git still holds; what was looked for and not found.

The study's own workers write beside this file, and their folders are fresher than any document here: `reviews/workflow-redesign-2026-12-23/evidence/01/his-words.md` (his messages on the workflow, in order), `evidence/02/gates.tsv` and `red-gates.md` (90 gates, the 11 red ones by step), `evidence/04/` (one note for each failure), `evidence/05/` and `times.tsv` (the times by stage).

## The ten to read first, in this order

1. SPEED `coordinator/climb-batch-workflow.md`, the manual of the script. It gives today's rule for every stage, and most rules carry the event that made them. Read "The manifest and the scatter", "Gather", "Review beside the gate" with "A repair of tests and records only", "Gate", "Commit, and the push held", "Rules weighed by what they cost against what they protect", "An agent that comes back with nothing".
2. SPEED `coordinator/iteration-cost.md` (2026-09-17). The first measurement of a run, and the only place where running `testFast` and `testSystem` at once was priced and refused: section D, D-T5. The refusal rests on numbers that have changed since (below).
3. SPEED `coordinator/batched-climb-plan.md` (2026-09-17). Why there is one gate for a whole batch, why the gather composes the commits, why only the gather writes the record. Sections 1, 3, 4, 6, 7.
4. SPEED `coordinator/batched-climb-review.md` (2026-09-17). The attack on that plan, with the measurements that its rules rest on: findings 2 (builds and caches), 3 (which files conflict) and 7 (what parallel workers share), and "What the skeptics actually caught".
5. SPEED `coordinator/build-cache-exploration.md` (2026-10-02). What a cache entry holds of its path and its date, what a copy must change, how Fortress misses an edit without a word, which tools have caches of their own. Sections 1, 2, 4, 6.
6. SPEED `coordinator/process-engineering/build-efficiency.md` (2026-10-08). The rule by which the build keeps the caches, and why the suites start from empty caches on purpose: a warm start halves both suites, and can pass a broken library. Sections 2 and 8.1.
7. SPEED `reviews/disk-caches-2026-12-22/REPORT.md` (2026-12-22). Where a result depends on what is in the caches folder, and what a sound cache would let every run share. Sections 0, 2.3, 3, 4.
8. SPEED `coordinator/process-engineering/parallel-lanes-2026-12-22.md` (2026-12-22). What the machine did under eight agents and under two, what each command uses of CPU and memory, and a limit on the 4 GB JVMs that is proposed and not built.
9. SPEED `coordinator/process-engineering/batch-redesign.md` (2026-10-08). The redesign that ran from climb batch 11: what it took from six designs, what it refused, and which decision of the curator's stopped it. Sections 2, 3, 4, 9.
10. SPEED `coordinator/tools/suite-compiled/README.md` (from 2026-11-24, kept current). The gate's longest step: why the two libraries run at once, why each program starts from pristine caches, why the jars of `testFast` were not taken, and each way priced. Sections "The step", "The gate's minutes", "The first run".

After these ten: `coordinator/process-decisions-review-1.md`, decision 2(a), on the end of the run, `reviews/batch-42c-review.md`, section 6 and the practice's items 1, 4 and 5, on a red gate of today, and the last run read stage by stage, `reviews/workflow-redesign-2026-12-23/evidence/00-start/tail-of-climb-batch-42d.md`.

## The shape of the workflow

- SPEED `coordinator/ladder-workflow.js` (2026-09-17). The first script: one rung at a time, each with its own gate, on one tree. Overtaken by the two scripts below. Read it only for what a serial run did not need: worktrees, a gather, a review of the merged change.
- SPEED `coordinator/next-climb.md` (2026-09-17), sections 2 "Whether parallelism fits" and 5 "The gate for the next climb". Found that rungs can run beside each other, and that the design of the arrays had to come first. Its evidence: `coordinator/next-climb/worlds.md`, which files of one library cannot reach the tests of the other, with a rule that a planner can check by script. Overtaken in part: the compiled path now also reads the interpreter's library (P-37), so an edit of that library reaches both halves of the gate.
- SPEED `coordinator/batched-climb-plan.md` (2026-09-17). See the ten. Section 2 says that the batch's size and the number of agents at once are two numbers. Section 3 holds the revision of 2026-09-18 after a lost container: workers commit and push as they go, a judge rules on a refusal, and all stages are in one script since a run can be resumed only in its own session. Section 8 says why a shared prompt start saves no cache. Overtaken: the cap of two agents (now `args.lanes`, 4 by default), "a worktree cannot be given a warm analysed cache at all" in section 4 (false: see "Builds, caches and worktrees"), and k = 4.
- `coordinator/REPAIR-BATCH.md` (2026-09-17), section "How it is run: the batched machinery's first trial". The decision record of the first batch run in parallel worktrees. `coordinator/repair-batch-workflow.js` is its script.
- SPEED `coordinator/repair-batch-review.md` (2026-09-19). Part 2, sections 7 to 10: the first timeline of a parallel run, its waste priced, and eight changes that went into today's script.
- SPEED `coordinator/process-decisions-review-1.md` (2026-09-19). An attack on four decisions before climb batch 2. Decision 2(a): a replay shows that another order of rungs and skeptics saves 0.3 minutes, and that the end of the run, one stage after another, is the cost; so the review went beside the gate, and the longest rung starts first. 2(c): why the gate commits a small table and no log, and compares its counts with the last landed ones. Decision 3: the four-thread `atomic` runs. Decision 4(b): the stage that later became step 7. "Missing": six gaps, each with the event behind it. Overtaken: the suites now run at four threads (P-125), and nothing compares printed output any more (P-103).
- SPEED `coordinator/climb-batch-3-cost.md` (2026-09-23), sections 5 and 6. The clock of the first batch that was measured whole: no other order could have saved more than 1.8 minutes, and the stages after the rungs, one at a time, took 105.6 of 398.7 minutes.
- SPEED `coordinator/climb-batch-3-redesign.md` (2026-09-23), sections 4 and 5. The options after a run that stopped, each priced in tokens and minutes. Built from it, among others: (e), the review's judge no longer waits for the gate, though its repair does; and (f2), the gate writes under `tmp/` and the commit stage copies.
- `coordinator/postmortem-2026-09-29/synthesis.md` (2026-09-29), section 1 stage by stage, 2(a) and 2(b), 4 and 5. The practice from climb batch 7b on: no output comparison, one review, no committed scratch, what stays and the decision that keeps it. `REPORT.md` beside it (2026-10-29) says where each lesson lives now. `script-review.md` beside it: twelve findings on the script's paths after a stop or a repair, each with its scenario.
- SPEED `coordinator/process-engineering/batch-redesign.md` (2026-10-08). See the ten. Section 2, "The gate" and "The commit"; section 9, fifteen choices put up for checking; section 11, the review that let them stand. Overtaken: the fold into the skill and the cold reader inside the batch, both gone after climb batch 13; the reports taken from the run's journal, gone on 2026-12-08.
- SPEED `coordinator/process-engineering/design-pricing.md` (2026-10-03), sections 2 and 4. Six designs for one batch at one measured price. The number of agents moves the cost most. The designs are `design-batch10-*.md` beside it; only those two sections are needed.
- `reviews/batch-workflow-explained-2026-12-19.md` (2026-12-19). The workflow told for the curator: stages, roles, what each agent gets and hands on, what runs at once, how a run resumes. The best first read for someone who has not seen the script. Overtaken in "What runs at once": two agents at a time is now `args.lanes`, 4 by default, since 2026-12-21.
- `reviews/process-map-2026-12-19.md` (2026-12-19). Every process of the project, who changes it and by what review.
- `coordinator/process-engineering/batch-fallback-removal-2026-12-08.md` (2026-12-08). Why every rung's report must be on its branch, and what the script does when one is missing. Section 1.
- `coordinator/pending-script-edit.md` (2026-10-04 to 10-18). The list of script edits that waited for a landing, each with its reason, up to climb batch 18: "The gather's order" and "The build's caches rule and the four-thread suites" among them. Each section names the commit that applied it.

## The gate and its steps

- SPEED `.claude/skills/fortress-repo/references/gate.md`. Today's steps and "When to run it". Its sources are catalogued in `rules-of-the-gate-and-builds.md` beside this file.
- `coordinator/test-discipline.md` (2026-09-19), section 4. The three checks that the gate lacked: between the two paths, of the programs that already pass compiled, and of 17 dead check lines. Steps 6 and 7 come from here.
- SPEED `coordinator/checker-gate-review.md` (2026-09-23). Why the checker count is reported and never turns the gate red (P-39): it did once, over a correct edit, and the batch stood still. Sections 2 to 4. Section 1 has the curator's words with their times.
- SPEED `coordinator/process-engineering/output-comparisons-2026-11-23.md` (2026-11-23), sections 1, 3 and 6. What the old step 7, the ladder regression, protected that no suite does. It led to today's step 7 (P-103).
- SPEED `compile-ladder/suite-compiled-2026-11-24/REPORT.md` (2026-11-24). The count from which step 7's list began. Every program tried under both libraries: 31 and 21 minutes.
- SPEED `coordinator/tools/suite-compiled/README.md`. See the ten. "The gate's minutes" refuses four ways, each with its minutes. Overtaken: the times. That section has 8 min 19 s for 227 programs; climb batch 42d's step took 59 minutes for 489 in the one library's lane alone.
- `coordinator/process-engineering/gate-sum-fix-2026-12-15.md` (2026-12-15). Why the four compiled tracks are compared by their sum: a test file moved from one to another would have turned the gate red. Any new split of a suite meets this.
- SPEED `compile-ladder/plan-41/gate-step.md` (2026-12-12). The design of the compiled microGPT check: why each program has its own copy of the library's jars, why the gate keeps those jars before `testSystem` deletes them, and why the check stands after the walk check and not beside it. Sections "What the step does", "Where it runs".
- SPEED `coordinator/process-engineering/mg-same-host-2026-12-12.md` (2026-12-12), sections 1, 5 and 6. Why the walk check runs each program on the base first: the container changes between two CPUs, so no landing had given a ratio. The same pairing for the compiled check is priced and not built.
- SPEED `perf-probes/walk-check-time/REPORT.md` (2026-12-10), sections 1, 4 to 6. The gate's times over four runs, step by step, on two hosts; the slower host took 1.3 to 1.8 times as long for every step. Why the three programs run one after another at one thread.
- SPEED `coordinator/process-engineering/walk-timing-rule-archaeology.md` (2026-10-23), sections 1 and 2. How timing in pairs grew without his asking, and all his words on timing up to then. Read it beside P-206 (2026-12-20), which is later.

## The suites and their parallel runs

- SPEED `test-suite-speedup.md` (2026-08-21). The origin of the four tracks of `testFast` and the four shards of `testSystem`. Why each has caches of its own (no lock anywhere in the cache layer; a suite may wipe the folder), why the two targets must run one after the other (both delete `ProjectFortress/test-caches`), and "Dead ends": tests in threads of one JVM, the 223 child processes, one JVM for all suites. Still true in its reasons; its times and counts are of August.
- SPEED `coordinator/iteration-cost.md`, D-T5. The two suites at once: refused, since both use the same folders and four tracks filled four cores, for a gain of 29 seconds. Overtaken in its numbers: `testFast` now has a fifth track, the one library's, that outlives the others, and `testSystem` runs at four threads. The shared folders are as they were.
- `reviews/fortress-repo-rewrite-points.md` (2026-10-08), the point on `tests-running.md`. The three ways in which two test targets of `ant` break each other in one tree: each start deletes all of `test-caches`, each end deletes `test-tmp`, which the other's JVMs use, and both build the same tree.
- SPEED `coordinator/climb-batch-42-review.md` (2026-12-15), check 30, and `reviews/batch-42b-review.md` (2026-12-19), the practice's item 9. The move of 198 test files made the one library's track the longest, foreseen before and measured after. `testFast`'s time follows its longest track.
- SPEED `coordinator/process-engineering/suites-at-four-threads.md` (2026-10-08). Both suites at four threads passed with the same counts, and faster: 2 min 17 s and 8 min 47 s. "What one passing run does not show". The measurement behind P-125.
- SPEED `coordinator/process-engineering/build-efficiency.md` (2026-10-08), section 8.1. Tracks and shards from a filled cache: measured, and refused for the false green that it allows. Section 6.1: the stack overflow that four threads brought out.
- SPEED `coordinator/process-engineering/harness-cache-cost.md` (2026-10-08), "The short answer". 120 runs from an empty cache in three batches, 248 minutes, and how much of a run is the filling.
- SPEED `coordinator/process-engineering/testing-practices.md` (2026-10-08), "The short answer", practices 1 and 2, "Evidence on the open question". What the agents worked out again and again about suites and stages, and whether a rung should run a whole suite.
- SPEED `coordinator/process-engineering/fresh-jvm-commands.md` (2026-10-16), "Summary". The single commands that workers type cost little; suites, builds and stages hold 47.8 % of command time. P-150, no resident compiler, rests on it.

## Builds, caches and worktrees

- SPEED `coordinator/batched-climb-review.md`, finding 2 (2026-09-17). A build shared by a symlink makes the compiler read and write the main tree, in silence. This half still holds. Overtaken: "cannot be copied into a worktree".
- SPEED `coordinator/build-cache-exploration.md` (2026-10-02, section 6 on 2026-10-03). See the ten. `coordinator/tools/seed-worktree.sh` and `old-fortress.sh` are built from it; section 6 says why old and new code need no second copy of the base. Overtaken: the paragraphs on `ant compileAll`, which since 2026-10-08 keeps the caches where nothing changed; and it knows one library only, before `build-one` and `caches-one` (F-404).
- SPEED `coordinator/process-engineering/cache-sharing.md` (2026-10-03). Section 1: how a measured "the file names differ" became "impossible" for two weeks, and the curator's nine signals. Section 4: 245 of 425 builds could have been avoided. Section 5: the lesson. To read before writing that something cannot be shared.
- SPEED `coordinator/process-engineering/build-efficiency.md` (2026-10-08). Section 2: what the caches depend on. Section 3: each edit of `build.xml` with its reason. Section 5: before and after. Section 8.2: what else was not built.
- SPEED `reviews/disk-caches-2026-12-22/REPORT.md` (2026-12-22). See the ten. A run that is killed can leave half an entry that counts as valid. The code generator's output depends on what else is in the folder: 290 of 404 programs. Section 2.4 counts that one gate makes a library from nothing thirteen times, for the same sources. Its sections 4.2 and 4.3 are the ways to one compiled library for every run. None is landed; the first two steps are patches on file, rung S of `coordinator/CLIMB-BATCH-43.md`, planned for its run 2.
- `reviews/workflow-redesign-2026-12-23/evidence/00-start/compare-library-builds.txt` with its script (2026-12-23). The two builds of the one library in climb batch 42d's gate, file by file: every class in every jar is the same, and the jars differ in their entries' dates only.
- `perf-probes/component-summary/REPORT.md` (2026-12-22). A prototype of the file of facts that the disk-cache review asks for.
- `compile-ladder/fix-deterministic-compile/REPORT.md` (2026-12-16), sections 1 and 5. Where the order of identity hashes reached the class files, the fix, and what still varies between two compiles. Whoever wants to reuse a build needs it. F-354 and F-570 hold today's state.
- `coordinator/remote-container.md`, "Setting up a batch's worktrees". How the first batches were set up by hand. Overtaken by the seeding script.
- `coordinator/process-engineering/housekeeping-2026-12-15.md` (2026-12-15). What leftover worktrees held on disk, and how each was checked before it was removed.

## What failed, and the guard that came of it

Runs that died:

- `coordinator/remote-container.md`, "The 2026-09-17 incident", "The 2026-09-18 restart", "The 2026-09-19 interrupt". A lost container took four agents' work that nobody had committed. Since then every worker commits and pushes to a `wip/` branch as it goes. The restart a day later cost 25 minutes and nothing else.
- `coordinator/interrupt-archaeology/judgement.md` (2026-09-26), section 1. A stopped turn kills every agent in the background; a message or a compaction kills none. Its `evidence.md` has each event.
- `coordinator/resume-rule-archaeology.md` (2026-09-27). How a true rule, that no other session can resume a run, became "never resumed", and the first test, which got every finished agent back. The same kind of error as the cache's.
- SPEED `reviews/batch-7b-review.md` (2026-09-30), "3. The VM restart and the weekly limit". The usage limit gave empty answers, and the script read them as refusals, dropped three rungs and began the gather. Now a limit stops the run and decides nothing.
- SPEED `reviews/batch-13-review.md` (2026-10-09), "4. The restart, the resume, and the long waits". What a killed skeptic had committed was taken over, and what it had not committed was done again. A foreground wait of ten minutes cost 309K tokens.
- `reviews/batch-38b-review.md` (2026-12-08), section 9, with `coordinator/process-engineering/rebuild-cost-2026-12-08/REPORT.md`. A `/clear` was taken for a hang, and the coordinator stopped a live run; hours later the container was rebuilt and the run's journal was gone. About 4.2M tokens written again.
- SPEED `reviews/batch-42c-review.md` (2026-12-20), section 10. Three stops by the platform within the run, each some minutes after a check-in: a Workflow's agents do not count as a busy session. Six launches lost, 2.18M tokens.

Red gates. Each has a ruling by a judge; `evidence/02/red-gates.md` sorts all eleven by step.

- `compile-ladder/climb-batch-2/JUDGE-gate.md` (2026-09-20). A new test file moved others from shard to shard, and a count fell in one shard. Since then shards are compared by their sum.
- `compile-ladder/climb-batch-31/JUDGE-gate.md` (2026-11-17). A test whose verdict hangs on what the same JVM compiled before it. Any new order or split of a suite can bring such a test out.
- `compile-ladder/climb-batch-35/JUDGE-gate.md` (2026-11-23), with `reviews/batch-35-review.md`, section 3. The one library's track failed at the gate, and no rung had run that track.
- SPEED `compile-ladder/climb-batch-38/JUDGE-gate.md` (2026-12-07), with `reviews/batch-38-review.md`, section 6. The count stage and the distance stage patch copies of the checker's sources, and a repair had made the copies stale. The second gate then measured unchanged code for 54 minutes, which led to the partial gate.
- `compile-ladder/climb-batch-39b/JUDGE-gate.md` (2026-12-09). A program was on step 7's list by the luck of one compile. Another compile of the same code failed it.
- SPEED `reviews/batch-40b-review.md` (2026-12-11), section 6 and process findings 2 and 3. A defect of the checker that only step 7 showed. The second gate's step 7 took about two hours under the load of the coordinator's own probes.
- `compile-ladder/climb-batch-42/JUDGE-gate.md` (2026-12-18), with `reviews/batch-42-review.md`, the practice's item 1. A new refusal of the checker made a program of the one library's track invalid. The rung had run only the other three tracks.
- SPEED `compile-ladder/climb-batch-42c/JUDGE-gate.md` (2026-12-20), with `reviews/batch-42c-review.md`, section 6 and the practice's items 4 to 6. Only the specification's examples showed a defect of walk. Four steps of the second gate, about 70 of its 112 minutes, read nothing that the repair had changed. A test that needs four tasks at one moment turned the gate red with no defect.

What parallel work shares, and what broke:

- SPEED `coordinator/process-engineering/parallel-lanes-2026-12-22.md`, "What eight at once did". At least 18 processes killed for memory, and commands two to four times as long.
- `coordinator/batched-climb-review.md`, finding 7. One worker's `env.sh` deleted the parser folder of another worker's live run in `/tmp`. The guard: `coordinator/process-engineering/build-efficiency.md`, sections 4.3 and 5.5.
- `reviews/batch-27-review.md` (2026-11-07), section 7, point 2. The disk filled in mid-run: two rungs never started, the journal broke, and one rung landed with no skeptic. The disk check before the scatter comes from it.
- SPEED `coordinator/tools/suite-compiled/README.md`, "The first run". A program passed or failed by what an earlier compile had left in the caches (R-1130). So the caches are pruned after every program.
- SPEED `reviews/batch-29-review.md` (2026-11-09), process finding 5. The review ran programs beside the gate's timed stages, and in the caches folder of the tree that the gate ran in.
- SPEED `reviews/batch-32-review.md` (2026-11-16), process finding 6; `reviews/batch-36b-review.md` (2026-11-29), process finding 1; `reviews/batch-40-review.md` (2026-12-10), process finding 2. A stage of the checker timed beside `testFast`, beside step 7 and beside the review's programs. The rule that the count stage runs alone comes from the second. All three speak of the recorded seconds, none of the verdict.
- `reviews/batch-30-review.md` (2026-11-10), process finding 2, and `reviews/batch-40-review.md`, process finding 1. A commit and a push into the main tree while the gather ran, and a gather that took up the coordinator's unfinished edits.
- `coordinator/postmortem-2026-09-29/measures-6.5b.md`, "The interpreter tests that vary from run to run". The 18 programs of the team whose output changes from run to run.

## Time and cost

- SPEED `coordinator/iteration-cost.md` (2026-09-17), sections A to C. The serial climb: 8 h 37 min, 41 minutes of gate that told nothing.
- SPEED `coordinator/repair-batch-review.md` (2026-09-19), sections 7 to 9. The first parallel run: at two rungs it took longer than the serial way, 235 minutes against about 150, since three new stages came at the end.
- SPEED `coordinator/climb-batch-3-cost.md` (2026-09-23), section 5. Time in the queue, and the end of the run as the longest path.
- SPEED `coordinator/postmortem-2026-09-29/characterization.md` (2026-09-29), "The token spend of every run, by stage" and "Across all batches". The first 19 runs.
- SPEED `coordinator/process-engineering/labor.md` (2026-10-03), "The answers", "Shared and repeated reading", "Levers". What agents read twice, and eight ways to save, each with its risk.
- `coordinator/process-engineering/checking-roles-cost.md` (2026-10-07), section 4. Which refusals were worth their cost. It is why the second skeptic went.
- SPEED `coordinator/skeptic-scope-judgement.md` (2026-10-02), sections 2 and 3. What of a skeptic's work the curator had asked for, and what was repetition: the rebuilds and a second run of the distance stage.
- SPEED `coordinator/process-engineering/cache-sharing.md`, section 4 (2026-10-03). Every build of 18 runs, needed or avoidable.
- SPEED `reviews/process-review-6b-7-7R.md` (2026-09-28), section 6. Four rungs measured the base again for 87 minutes, and every table was the landed one. So a rung takes the landed tables as its "before".
- `coordinator/process-engineering/skill-effect.md` (2026-10-10), section 4, and `coordinator/process-engineering/measures-judgement.md` (2026-10-10), sections 2.1, 2.4 and 5. What the redesign saved, and that nobody measured the time that the build work saved.
- `coordinator/process-engineering/p1-cost.md` (2026-10-03) and `coordinator/process-engineering/task-list-archaeology.md` (2026-10-20). Two hidden costs: waits longer than the prompt cache lives, and reminders of other agents' tasks.
- `coordinator/process-engineering/batch-costs-14-18.md` (2026-10-19). Tokens before, in and after five runs.
- SPEED `perf-probes/checker-speed/REPORT.md` (2026-10-10), `perf-probes/checker-speed-2/REPORT.md` (2026-10-14) and `perf-probes/checker-library-growth/REPORT.md` (2026-12-22), section 1 of each. Why the two stages that run the checker were slow, and what made them fast: a memo, a method too long for HotSpot, a question asked again. The last one's four patches are rung Q of climb batch 43.
- SPEED `reviews/checker-explained-2026-12-22.md` (2026-12-22). What the checker does again in each kind of run, and what is remembered between runs.
- SPEED `coordinator/process-engineering/record-landing-workflow.md` (2026-11-02), "The cost, from the workers of 10-31". The work after the push, which is not in this study's scope.

## His words on speed and on tests

- `reviews/workflow-redesign-2026-12-23/evidence/01/his-words.md` (2026-12-23). His messages on the workflow since August, copied by a program, each with its time. Start here.
- `coordinator/POSITIONS.md`, the decisions in force: P-30 (the walk check under two minutes, each program against its own last run), P-39 (the count never red), P-102 and P-103 (tests, and the suite's verdict as the check), P-124 (the specification's examples in the gate), P-125 (four threads), P-148 (the checker's speed), P-150 (no resident compiler), P-203 (test files), P-206 (no measurement asks for a quiet machine), P-207 (a batch's rungs are fixed). `facts-extract.sh 'history:P-125'` prints the words and the times behind one.
- `coordinator/POSITIONS-history.md`, the decisions on the workflow that left POSITIONS on 2026-10-13. Their rules went to the skills; his words stand only here. `history:P-104`: "We just mechanically take the latest build and share it between each rung from the same baseline." `history:P-114`: "we have to be weighing costs and benefits", on a gate that ran again for tests alone. Also `history:P-113` (a review that still blocks does not hold a green batch) and `history:P-122` (what he expects of the practice).
- `coordinator/batched-climb-plan.md`, section 7. He agreed on 2026-09-17 that the suite runs once for a landed batch and not at each edit.
- `coordinator/postmortem-2026-09-29/archaeology-testing.md` (2026-09-29), section 1. His words on tests in order, and in section 6 where the practice had left them.
- `reviews/p102-test-first-2026-12-18.md` (2026-12-18), section 1 and the addendum. The same up to 2026-12-19, with his words on checks and measurements.
- SPEED `coordinator/process-engineering/walk-timing-rule-archaeology.md` (2026-10-23), section 2. His words on timing up to then.
- SPEED `coordinator/process-engineering/cache-sharing.md`, section 1, "PAVOL'S SIGNALS, FIT". Nine times that he asked about builds and caches, and what he was answered.
- `coordinator/checker-gate-review.md`, section 1, and `coordinator/postmortem-2026-09-19/positions-checker-gate.md` (2026-09-21). His doubts on a count as a step of the gate.
- SPEED `reviews/swift-benchmarking-method-2026-12-14.md` (2026-12-14), section 4, with its correction at the end. His own method, on which P-206 rests.
- `coordinator/process-engineering/test-rules-map-2026-12-19.md` (2026-12-19), "The map". Every text that tells an agent when to run a test. Overtaken in part: since 2026-12-22 no rung runs a whole suite.

## The batch records

Each `coordinator/CLIMB-BATCH-<n>.md` has a section "How it is run", and from climb batch 11 on the parts "Before the launch" and "The gate, and what it should show", with the counts that each rung moves. From climb batch 31 on most have "The merge", the shared files pair by pair, and "Cost and time". A designer needs these:

- SPEED `coordinator/CLIMB-BATCH-1.md` (2026-09-19), "How it is run". The rules of a batch as first used. It refused to drop `testSystem` for a saving of 127 s.
- SPEED `coordinator/CLIMB-BATCH-9.md` (2026-10-02), section 6. The first run with one base build and seeded worktrees.
- SPEED `coordinator/CLIMB-BATCH-23.md` (2026-10-24), "Question 1, consequential: the distance stage in phase 4's gates". Why the distance stage stays in every gate: about four minutes of one core beside the suites.
- SPEED `coordinator/CLIMB-BATCH-42.md` (from 2026-12-15), section 2, "The runs", "The merge", "Cost and time". Why a batch is cut into runs: a rung cannot build on another rung of its own run. The estimates beside what the runs took.
- SPEED `coordinator/CLIMB-BATCH-43.md` (2026-12-23), section 2. The planner merges the patches and runs the 52 demos before the launch, so that the gather runs none.
- `coordinator/CLIMB-BATCH-44-notes.md` (2026-12-23), section 2, "One run, and why" and "Before the launch", item 7. What a second run would cost, and the lanes.

What a run did stands in `compile-ladder/climb-batch-<n>/RECORD.md`: its opening gives the order in which the rungs were applied, and why. The gate's own table, with each target's time and the machine, is `gate/summary.txt` beside it. `compile-ladder/climb-batch-13b/RECORD.md` and `compile-ladder/climb-batch-15b/RECORD.md` are landings outside the workflow, with the gate run by hand.

## The post-batch reviews

`reviews/batch-<n>-review.md`. From climb batch 26 on each ends with numbered "Process findings", or in climb batch 42 "For the coordinator's practice"; most rules of the manual cite one. All are SPEED. By what they show of the run:

- Repeated builds and runs: `reviews/batch-8-review.md` (2026-10-02), section 4, 35 builds, 22 of them of code already built; `reviews/batch-9-review.md` (2026-10-03), sections 2 and 4, the same count after the seeding, 16 and 1. The reviews of climb batches 14 to 29 count it in "Builds and runs, repeated or not", and those from climb batch 30 on in a section on re-measuring.
- The end of the run, stage by stage: `reviews/batch-10-review.md`, section 6; `reviews/batch-11-review.md` and `reviews/batch-12-review.md`, section 4; `reviews/batch-13-review.md`, section 5.
- The gate's times against the gate before: section 2 of `reviews/batch-18-review.md` (2026-10-19) to `reviews/batch-29-review.md` (2026-11-09), and section 4 of `reviews/batch-29b-review.md`. Most changes are the machine's or the load's, by timed pairs.
- The gate grows: `reviews/batch-36-review.md` and `reviews/batch-36b-review.md` (2026-11), 33 and 47 minutes, with step 7 new; `reviews/batch-42b-review.md` (2026-12-19), the practice's item 9, 67.6 minutes, since 198 test files moved to the one library's track, which became the longest; `reviews/batch-42d-review.md` (2026-12-22), section 4, 105 minutes.
- A stage at the wrong place: `reviews/batch-41-review.md` (2026-12-12), section 5. Four rungs ran step 7's list, 37 to 75 minutes each, and it caught nothing. Since then only the gate runs it.
- `reviews/batch-42d-review.md`, section 7, "The clock". Of 44.5 hours the run worked 18.6. 20.1M of its 35.3M tokens were context written again after its cache had expired, almost all by skeptics whose waits outlasted it.

Before a launch, `coordinator/climb-batch-<n>-review.md` checks the record. `coordinator/climb-batch-42-review-2026-12-18.md`, `coordinator/climb-batch-42b-review-2026-12-19.md` and `coordinator/climb-batch-42c-review-2026-12-19.md` weigh how many rungs one run can hold.

## What git holds and the tree no longer does

- SPEED `git show cd2393a08:explorations/coordinator/climb-batch-workflow.md`. The manual before the redesign of 2026-10-08, 114 KB, with the dated history of every rule since 2026-09-19. Today's manual points to it. Its last section is "Measured, and not".
- SPEED `git show 0308671be8^:.claude/skills/fortress-repo/references/gate.md`. The gate before 2026-11-24, with "The ladder regression", the step that today's step 7 replaced, and its 235 seconds.
- `git show 9ef30490c:explorations/protocol.md`. The retired protocol's last full text; "What keeps going wrong" gives the failures behind its rules. `explorations/protocol.md` says where each rule went.
- `git show 860e3c666a^:.claude/skills/coordinator/references/agents.md`, with `delegation.md` and `decisions.md` beside it. The coordinator's rules before their rewrite: how many agents run at once, the prompt cache, how to match a launched run when it is resumed.
- `git show 9ac12b7e79^:.claude/skills/claude-session/references/long-commands.md`, with `interrupts-and-resume.md` beside it, and `git show a78e9ac373^:.claude/skills/remote-container/references/stops-and-resume.md`. The first forms of the rules on waits, on a shared machine and on stops.
- SPEED `git show 226f47b239^:.claude/skills/fortress-repo/references/checker-measurements.md`. The two checker stages as the skill once told them: what moves them, what breaks the tools.
- `git show 8bb9839cad`. A monitor of the whole library in the gate's step 9, wired on 2026-12-14 (`f2231d856c`) and taken out a day later. His words, in `coordinator/HELD.md`: "You even proposing monitoring this was an error."
- SPEED commits of `build.xml`: `4b1e500ca9` and `e0f550094e` (2026-08-21, one wipe, then four tracks and four shards), `a0fcf0a966` (2026-09-19, one thread pinned), `4e0f344216` and `840368f922` (2026-10-08, caches kept, four threads, the runs' flags), `f6469d96ec` (2026-11-21, the one library's jars in the gate). `80d2a9b806` (2026-12-23) started the longest track first, and `2268fffcaa` took it back the same night, with nothing found wrong, until this study is in.
- `9269f7bd28` and `ab067d9b6f` (2026-09-29 and 30) removed the landed batches' logs and captured output. `git show <commit>^:PATH` still reads one.

## Looked for, and not found

- No document prices `testFast` beside `testSystem` after 2026-09-17. D-T5 of `coordinator/iteration-cost.md` stands alone, on two suites of about 440 and 147 seconds.
- No document before 2026-12-23 weighs step 7 in more than one lane for each library. Its README weighs only the two libraries beside each other, at a time when each had about a hundred programs.
- No document gives a reason for the limit of 120 seconds for a compile in step 7. It came with the first ladder run (`compile-ladder/REPORT.md`, 2026-09-17), and nobody chose it for the gate.
- No document says why the atomic runs wait for the suites. Why they run three times at four threads is in `coordinator/process-decisions-review-1.md`, decision 3.
- No document measured the time that the build work of 2026-10-08 saved in a run (`coordinator/process-engineering/measures-judgement.md`, section 2.4, says so).
- The transcripts of the first climb of 2026-09-17 are on no branch (`coordinator/process-engineering/cache-sharing.md`, section 4, "What does not fit"), so `coordinator/iteration-cost.md` is the only witness of its times.

Where I looked: `coordinator/INDEX.md` whole; `coordinator/process-engineering/` and its README; each post-mortem folder with its evidence; the sections named above of every batch record and of every post-batch review; the rulings on red gates; and the deleted files of `explorations/` and `.claude/` in git. I read the ten and the documents under the first four questions at the sections named. The reviews I read by the sections named, not whole.
