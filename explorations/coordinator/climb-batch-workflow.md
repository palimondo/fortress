<!-- The manual of coordinator/climb-batch-workflow.js: the order of its stages, what the coordinator does before and after a
     run, and where each role's instructions stand. Rewritten 2026-12-23 with the script. The manual before it, with the history
     of every rule, is in git at 21a392e542. What must stay true of the workflow, each point with its reason, is in
     reviews/workflow-redesign-2026-12-23/REPORT.md, section 2. -->

# The batch workflow

A climb batch is a set of changes that agents make side by side and that land together. One change is a rung.

| Stage | Who | What it leaves |
|---|---|---|
| Disk | one small agent | the free disk, whether the base build holds the compiled one library, the first count of killed programs |
| Rungs, side by side | for each rung a worker, then its skeptic; a judge only where the two cannot settle a point; one round of repair only on the judge's word | a branch for each rung, with `REPORT.md`, `record.md` and `SKEPTIC.md` |
| Gather | one agent | the approved rungs on `main`, one commit each, and each commit builds; the merged code built, with both libraries, and every expected failure of the suites run once on it (`tools/expected-failures.sh`); `main` pushed |
| Gate | one agent | every test run once on that code; `green`, or the red lines |
| beside it: Record, then Review | one agent each, one after the other | the project's record brought in line; the whole change read once |
| Judges and repairs of the merged tree | only for a finding that touches code, or a red gate | a ruling; a repair, and only what it can change run again |
| Landing | one agent | the gate's tables in place, microGPT checked under walk, both pushed; the batch counts as landed |

The script holds this order, the data that passes between the stages and what each returns. **Each role's instructions are a file** in `explorations/coordinator/batch-roles/`:

| File | Read by |
|---|---|
| `planner.md` | the planner, before the launch: the record that it reads first, and what it does with it |
| `every-role.md` | all agents of a run: what an agent may decide, how it works, what it does with work that is already there |
| `main-tree.md` | each role that works in the main tree: what the gate reads, how a role commits and pushes |
| `rung.md`, and `rung-new.md` or `rung-patch.md` | the worker: a change that it works out, or a finished patch |
| `skeptic.md`, `judge-rung.md` | the rung's skeptic and judge |
| `gather.md`, `record.md`, `reviewer.md`, `gate.md`, `judge-tree.md`, `repair.md`, `landing.md` | the roles of the merged tree |

An agent gets a message with the names of its files, the values of the run as shell variables, which the files use by name, the results of the stages before, and for a rung its briefing and its section of the batch's record. It reads the files itself, from the main tree. So a corrected file reaches every agent that starts later, also in a run that is under way, and a resume still finds the finished agents, since their messages have not changed. An agent that a stop had cut reads it again only by itself ("A resume"). Correct a file only by a commit, and not while the gather works in the main tree. The study has the old texts sentence by sentence, with the place of each in the new files or the reason why it went: `reviews/workflow-redesign-2026-12-23/evidence/10-build/where-each-went.tsv`.

The practice behind the stages, and what each cost and gave, is in `process-engineering/batch-redesign.md` and in the study. Every agent runs on Opus but a judge's second ruling on the same rung or tree, which runs on Fable (the `coordinator` skill's `references/batch.md`, "The roles").

## The manifest and the scatter

Everything that a batch changes stands between the script's `MANIFEST` and `END MANIFEST` lines, which the batch's generator writes (`explorations/compile-ladder/plan-<N>/manifest/`). For each rung:

- `id`, `slug`, `path` (its worktree), `branch` (`wip/<slug>`) and `title`;
- `blurb`, one line for the table that every agent reads;
- `section`, the rung's section of the batch's record word for word, which every role on the rung reads;
- `pointsToReport`, the kinds of change that the curator reviews after the landing;
- `briefing`, the `facts-extract.sh` keys that the worker reads first, with `reasons`, one line for each key, both as the batch's record has them (`batch-roles/planner.md`, "Each rung's briefing");
- `checks`, the part of the briefing that the skeptic, a judge and a round of repair read;
- `expectedMinutes`, which only orders the scatter: the longest worker starts first;
- `finishedPatch: true` for a rung that applies a finished patch ("Preparing a batch record");
- `stackedOn`, for finished patches that edit the same methods and were merged one on another before the launch: `start`, the commit on which this rung begins, and `rungs`, the patches that it holds. The rung's agents get this commit as `$BASE`, so they see its own change alone. The gather puts the stack on in its order, each piece from its own start. A piece that is not approved stays out, and those above it still land;
- `writesState`, `testIsStage`, `gateJoins` (a step that the rung brings into the gate, such as `testSpecData`), and, if needed, `landsOnlyWith`, `expectedCheckerCount` and `expectedCheckerCrash`. A test that a rung takes away, or a program that leaves the list of the gate's step 7, has no field. The rung's section names it, if the planner knows it. The gate is red on it, and its judge reads the reason in the rung's report and in `SKEPTIC.md`.

The script refuses at its start a rung without its required fields, a key with a character that a shell would read, a `checks` key that is not in the briefing, `reasons` that are not one for each key, and a `finishedPatch` whose section lacks what its worker needs.

The rungs' work runs in lanes, 4 or `args.lanes`: a freed lane goes to the next agent in the queue. No agent is told the number, so it can change at a resume. A rung that `landsOnlyWith` another is withheld if that one is not approved, and reaches the record as not landed. Only the landing is tied: its worker builds on the base, without the other's change.

## What a batch commits

On a `wip/` branch it commits what it commits on `main`, and nothing else: the change to Fortress (source, library, tests, the specification's text), its reports, the batch's `RECORD.md`, the lines of the record, and a script that is reusable. No captured output, log or probe program. Nothing under `.claude/`: the skill writer takes each rung's section "Revival change" from `RECORD.md` after the landing (`reviews/skills-agenda-audit.md`), and the landing names a path there that changed all the same.

## Preparing a batch record

An Opus planning worker drafts `CLIMB-BATCH-<n>.md`. Its brief names `batch-roles/planner.md`. A Fable reviewer edits it in place with one reason per change. The coordinator reads the diff and brings the record's questions to the curator one per message. A fork of the record passes the test of an item for the curator (`batch-roles/every-role.md`, "What you may decide"): where one answer remains, the record builds it as the rung's way, with what settles it, and names no fork. Climb batch 38's record kept R-1151 open as fork T1, where the declared type fixes the numeral, an answer the curator called the only rational reading (`HELD.md`, 2026-12-08, 07:3x). The batch launches on the answers or on the standing go (the `coordinator` skill's `references/batch.md`, "The go").

The planner builds each rung's briefing as in-context learning: the agents were not trained on Fortress, and the language was never finished (the `coordinator` skill's `references/batch.md`, "Planning it"). A briefing holds what the rung has to know: the facts of FACTS.md that its task needs; the decisions and earlier rulings it rests on, its ledger rows, with the open ones of the files that it edits (`ledger.py find --defects --cites FILE --all`), the specification's sections whole by their headings, the notes on the subject by section, and the library code that is the precedent. Process positions and harness facts stay out, because the roles' files and the skill carry them. Where to look for faults in a finished patch is told to the skeptic alone, never in the text that the worker reads too: at climb batch 46 the workers did the skeptic's search, and three quarters of their time went into it. Each key goes through `facts-extract.sh --check` on the base, every key matching exactly one place. Each carries one line on why it is there. The planner marks the `checks` sub-list: the decisions and rows the checks need, and the sections and precedent code they compare against.

A rung that changes what an implementation does is briefed with the Appendix I Effects and the specification's notes that its change makes false, found by a grep while the record is prepared. Batch 9's record gave rung K none, and Appendix I's `comprises` Effect was that batch's one blocking finding (`reviews/batch-9-review.md`, finding 3).

A rung's section that asks for a refusal, or for a declaration's place, quotes the sentence of the specification or the library that it rests on. The search for that sentence shows the planner a demand that the sources refuse. Climb batch 42d's record asked rung Z4 to refuse a constructor call that the specification leaves to the instance (`Specification/basic/trait-parameters.tex:436`), and rung I2 for one body in `Integral`, a form that refuses `floorAverage` of a `ZZ32` and a `ZZ64`. Both rungs departed from their sections, at one ruling and about 0.3M tokens (`reviews/batch-42d-review.md`, finding 11).

A record asks a rung for no corpus-wide output comparison, no ladder before-run, no microGPT check and no specification build log (P-103, "The suite's verdict is the check."; the `coordinator` skill's `references/delegating.md`, "When you write the brief"). Nor does it ask a rung for a whole suite, a suite's verdict lines or a run of all the team demos: in a batch, the gate runs the suites and the demos, once, on the merged tree, and every other agent runs its own tests and the tests that name or use the mechanism that it changed (the skill's `tests-running.md`, "Outside the gate" and "When to run a whole suite"). A count of the programs a change reaches, when a decision needs one, is the planner's probe, taken before the record is written. A named one-time count of changed outputs is asked only where a decision of the curator's names it for that rung. The coordinator starts its base pass before the launch (`tools/count-run/count-run.sh`).

A ledger note that the record briefs fits its row: the planner reads the row with `ledger.py show N` against the tool's limits (notes 700 characters, the row 1,200) and, where the note does not fit, briefs the row's whole new line. Climb batch 26's record briefed rung S a note to R-440, whose notes held 676 of 700 characters (`reviews/batch-26-review.md`, process finding 6).

Where a section's test catches a failure of the library or asserts what a program prints, the planner reads the harness's green rule (`fortress-repo`'s `tests-writing.md`, "Where a test goes, and how it passes": a plain walk test whose output holds `FAIL` is red) against what the fixed code prints, as the library's `fail`, which prints `FAIL:` before it throws (`Library/FortressLibrary.fss:54-57`); and the check before the launch, which runs the test's form on the base, says by reading whether that form can pass after the fix. Climb batch 37's record gave R-932 a test form that could only fail once fixed, checked on the base alone, and the worker caught it (`reviews/batch-37-review.md`, Part 1, finding 5, and process finding 4; F-415).

A record read again on a landed tree, as the record of a second run is, folds into a rung's section, with its file in the section's lists, each step that the landing's review routed to a rung of the record, or names its later home in its list of what it leaves out. Climb batch 37's review-routed.1, owned by its words by "the next rung that edits the interpreter's library or its tests", fell on run 2's rung N, whose section did not hold it (`reviews/batch-37-review.md`, Part 1, finding 4, and process finding 5); the review names the owner of each step it routes.

The record's cost prices each rung at the measured rate a row, worker with skeptic, that the last runs' post-batch reviews give (their section on the rungs' size), times its rows, and adds for each unknown it names a stated sum, saying which part of the price is a guess. Climb batch 38's record set run 3's rung D at 2.1M, "as the least known and the largest", raised by an amendment and measured by nothing; D took 1.07M with its skeptic, near its six rows at the 146K to 166K a row that runs 2 and 3 measured, and its worker 74.5 minutes against the record's 4 hours 40 minutes, and the run came in 22 % under its estimate (`CLIMB-BATCH-38.md:641-642`; `reviews/batch-38c-review.md`, sections 7 and 8, and process finding 3).

The record's section on how it is run gives the manifest's fields rung by rung, the intro every agent reads, and the launch steps. It holds no copy of the block: the batch's generator writes the block from the record.

The record's "The measures" states the expected verdicts of the gate's compiled check of microGPT only as a probe ran them without a program hack, or as a bound; climb batch 40's two runs forecast compiled outcomes that no run had shown, run 1's held by composition only and run 2's failed (`reviews/batch-40b-review.md`, Part 1, finding 2). Its "After the landing" asks the coordinator for no compiled quick check by hand, which every gate runs.

The record's "After the landing" has its forks recorded in FACTS, and only its consequential ones filed in the review queue (the `coordinator` skill's `SKILL.md`, "The curator's role and decisions"); it does not file "this record's forks as new items", as the records through climb batch 35 did (`reviews/batch-35b-review.md`, process finding 5).

**A rung whose patch is finished,** built and run by a probe, says `finishedPatch: true` in the manifest. Its section names the patch files and the probe's `REPORT.md`, and in a paragraph "**Checks left.**" the checks that the probe did not run, or that there are none. The script refuses a section that lacks one of these three. The section also says what became of each open ledger row whose fault lies in the patch's files: the probe has mended it, or says why it stays (P-180). Its worker then works by `batch-roles/rung-patch.md`: the test first, seen to fail, the patch, the test seen to pass, those checks, the report. The section asks for nothing that the probe ran, for no whole suite, and for no library compiled on the old code. Its skeptic stays. A patch that is only a part of the change is no finished patch: it saved no time in climb batches 38 to 43 (`reviews/prebuilt-rungs-2026-12-23/REPORT.md`). Patches that may touch one another are tried together on one tree before the launch. If their edits meet in the same methods, the merge of each stands as one commit on the one before, and the rungs start from these commits (`stackedOn`). So nobody resolves again what that merge resolved, and each piece keeps its worker and its skeptic. The record says for each piece what git does if it is left out, tried beforehand, and has the tree without it ready where git cannot do it. The first such stack is `plan-45/manifest/stack45.py`.

## Before the launch

Two things hold since climb batch 44's run 1, and ask nothing of you:

- **The gate's step 7 compiles in one JVM.** `tools/suite-compiled/CompileSuite.java` compiles all programs of a library one after another, and the step then runs them two at a time. It takes about 15 minutes. Nothing is cleared between two programs, so one that passes alone and fails there shows a defect of the compiler. A line `SLOW` names a compile of more than 60 seconds, half of its limit.
- **The store of components tells a stale entry.** A compile uses only what was made from these very sources, by this build, with this library, and no date counts. So an edited api needs no `touch`, neither in the gather nor in a repair of the merged tree.

The workflow's tools ran on a real tree in the rehearsal of climb batch 44 (`evidence/climb-batch-44-rehearsal.md`, "The workflow's tools on the real tree"). `testFast` starts its longest track first since that batch's run 1, which saves about four minutes.

The coordinator, in this order:

1. The script, the roles' files, this manual and the batch's generator on `main`. The base is `main`'s head after them, by its full hash: `args.base`.
2. The batch's one base build, a worktree at the base outside the main tree, built once, from nothing, and then left alone. Every rung's tree is seeded from it, and the old code runs from it. About 6 minutes:

        git -C /home/user/fortress worktree add --detach /home/user/fortress-base<N> <base>
        cd /home/user/fortress-base<N>      # then set up the call as the skill's build-and-caches.md says
        ant compileAll                      # BUILD SUCCESSFUL
        explorations/coordinator/tools/library-build.sh       # both libraries, the prelude and the one library
        bin/fortress ProjectFortress/tests/BooleanOps.fss     # one run under walk, which warms walk's caches
        git status --porcelain              # empty: the seed refuses a base build that is not clean

   Its path is `args.baseBuild`, without which the script does not start. With the one library in it no worker compiles that library on code that nobody changed. At climb batch 42d four of eight did.
3. One trial seed proves the base build, about 3 s: `explorations/coordinator/tools/seed-worktree.sh /home/user/fortress-base<N> /home/user/fortress-seedcheck - <base>`, then `git -C /home/user/fortress worktree remove /home/user/fortress-seedcheck`. One `old-fortress.sh /home/user/fortress-base<N> /home/user/fortress-seedcheck-caches ProjectFortress/tests/BooleanOps.fss`, run from the main tree, proves that the old code runs. Its folder is removed after.
4. The briefings checked on the base (`python3 explorations/compile-ladder/plan-<N>/manifest/lists<N>.py`). The block generated (`gen<N>.py`), checked in a scratch copy and spliced (`check<N>.js`, then `check<N>.js --write`), and the run's name and its line for the curator put into the script's `meta`. That line, `CARD` in `check<N>.js`, says which batch and which run this is and what it brings, in plain words: "Climb batch 44, run 2 of 2: ten repairs, among them pairs, sizes, fields and = by exact value". The app titles every card by the script's file name, so the line is where the curator sees which batch runs; `workflow-scenarios.js` refuses a script whose line is missing or another run's. Between two batches the block is empty, and the script refuses to start. The last generator, `plan-44/manifest/gen44.py`, writes the fields of this manual; make the next from it. Then `node explorations/coordinator/tools/workflow-scenarios.js`: 0 problems. Then `python3 explorations/coordinator/tools/revival-page/update.py --running <N> --rungs <K>`, which tells the curator's phone that a run is in progress and with how many rungs. Then the launch commit, with all of it, pushed. The usual update at the landing takes the word back, and `--running none` does it for a run that is given up.
5. `df -P /home/user`: at least 1.5 GB free for each rung and 4 for the main tree, which the script asks for again and stops under. `git status --porcelain` empty in the main tree, and nobody else writing there from the gather's start to its push. After it, others commit and push there as always, and leave alone only what the gate reads (`batch-roles/main-tree.md`). The gather, the gate and the landing each look whether the tested code changed.
6. Check-ins armed for the run's length, 45 minutes apart (the `coordinator` skill's `references/delegating.md`, "Watching a run"). Each one runs `tools/run-status.sh <run ID>`, two lines on the run, the disk and the backup.

The launch:

    Workflow({scriptPath: 'explorations/coordinator/climb-batch-workflow.js',
              args: {base: '<full hash>', baseBuild: '/home/user/fortress-base<N>'}})

More args: `lanes: <n>`, and `holdSkeptics: true`, which ends the run once every worker has returned, so that a resume without it goes on with the skeptics. The base build stays until the landing.

**A dropped rung that takes others along.** Where rungs land only with others, the judge of a rung is told how many a drop holds back. If more than half of the run's rungs are withheld, the run ends before the gather, with every branch pushed, and a gate and a landing are not paid for the rest. Read `JUDGE.md` of the rung that fell. Then either have it mended on its branch and resume with `mended: ['<id>']` beside the launch's args: it counts as approved, and those above it go on. Or resume with `gatherAnyway: true`, and the approved ones land alone. Neither changes a message of an agent that has finished.

### A step that waits for the curator

A rung can hold a step that cannot be undone, or that acts against a decision on record (`staysOpen`). Whoever works last on the rung says so, its skeptic or the worker of its repair round. Then the rung's state is `waits-for-curator`. It stays on its pushed branch, the rungs that land only with it are withheld, and all others are gathered and land, however few they are. Only if no approved rung is left does the run end before the gather. `tools/run-status.sh` names the step at the next check-in, the log when the last rung has returned, and the result in `heldBy`. The coordinator puts it to the curator at once.

After his go, or after a no once the rung is mended on its branch:

- **The gather has not begun,** or the run ended before it: resume with `answered: ['<id>']` beside the launch's args. The steps of these rungs count as settled, and they are gathered with the others. No message of an agent that has finished changes.
- **The gather has begun:** the rung and those that wait for it land with the next run, as finished patches. Never add `answered` then: it would change the gather's message, and the gather would start again on a tree that holds its merges.

### A resume

After a stop, in this order:

1. `df -P /home/user`: 4 GB free at least. The first agent's reading comes back from the journal, so nobody else looks before the gather or the gate starts.
2. Leave the main tree as it is. What lies there is the work of the agent that was cut. Do not clean it by a stash.
3. If the launch's script has changed since, run `node explorations/coordinator/tools/workflow-replay.js <run ID>`. It renders every message of the launch's script and of the present one with the journal's results, starts nobody, and names each finished agent that would work again. If it names one that you want to keep, take the script of the launch: `git show <launch commit>:explorations/coordinator/climb-batch-workflow.js`.
4. `Workflow` with `resumeFromRunId`, that script, and the launch's `base` and `baseBuild` to the letter.

A batch that ended without landing, such as one that a judge stopped, goes on in the same way once the script or a role's file is mended: every agent before the change comes back from the journal.

**What may differ from the launch, and what may not.** The tool knows a finished agent by its message, its model and effort, and the calls before it. One changed word in the first message makes every finished agent work again (the trial of 23 December, in the study's `evidence/10-build/NOTES.md`, section 9). So change nothing that a message holds, and do not switch `tier-mode.sh` while a run is open. `args.lanes` and `args.holdSkeptics` stand in no message, and they change the order only between rungs, which no key takes in: these two may differ. The same notes have the trial: launched on 3 lanes and resumed on 1, every finished agent came back. The files of `batch-roles/` may be corrected, since a message holds only their names.

**What a cut agent does.** Since 23 December it goes on in its own conversation. It sees that a call was interrupted, and tends to send that call again. Before that a new agent began with the same message. Each role's instructions hold for both. So a corrected file reaches at once every agent that had not started. It reaches a cut one in two ways. `every-role.md` tells an agent whose call was interrupted to read its files again, before anything else. And the coordinator has a way without any message: write a line into `/home/user/fortress/tmp/to-the-agents.txt`, such as "gate.md was corrected at 18:40 UTC: read it again", before the resume. `wait.sh` shows it at the end of every wait, also to agents that were never cut. Delete the file when they have seen it.

**What a resume costs beyond the cut agents.** A role that came back with nothing and then succeeded at a second attempt has no result under its first message. A resume starts there again, with all that follows it in its rung, and after the scatter.

## While the merged tree is worked on

**The record beside the gate.** No step of the gate reads the record, so the gate starts as soon as the merged code is committed and built, and the record's writer and then the review work beside it. Their results name each path that they changed outside `explorations/`. If the gate reads one of these, the whole gate runs again. If the record's writer comes back with nothing three times, the gate comes to its end and the run stops, with the merged code pushed and the batch not landed. A review that never comes is listed as `review-missing.1`, and the batch lands without it.

**The gate** runs the suites, the atomic runs and step 7 one after another. Beside them `tools/gate-beside.sh` runs one job at a time at the lowest share of the processors: the distance, the two libraries compiled from nothing, the checker count, the compiled check of microGPT, the class check of these three programs, and the 52 demos where a rung can have changed them. The demos run two at a time, and up to four where processors stand idle. Once the suites have ended the gate gives what is left the usual share (`gate-beside.sh full`). Between `testFast` and `testSystem` the class check, `tools/class-check.py`, reads the classes of both libraries and of the programs of the compiled suites, and after step 7 it reads those of that step's programs. It is red on a call, a field or a method that the JVM will refuse and that `tools/link-check/known.tsv` does not hold. Everything in the gate runs on the incremental build of the libraries (`tools/library-build.sh`). The build from nothing is there to be compared with it, class file by class file, and a difference is red (P-211).

**A red line** goes to a judge, who looks what is really the case. A line that the judge can show to be no fault is cleared, with the proof, and needs no change and no new run. If all are cleared, the batch lands. Else what is broken is repaired, and what the repair can change runs again. If the gate is then red, the next round begins: a judge, a repair, a gate, until it is green (the curator, 2026-12-24: "Everything broken needs to be repaired"). A batch stops only where a judge rules that the curator has to decide, or drops a rung, or after eight rounds, which are there for a repair that goes round in circles. A repair that the review ordered takes on the gate's red lines too. Before that day one repair was all, and climb batch 44b stopped at a line that its first gate had shown and that no judge had been asked about.

**After a repair** only what it can change runs again, and the script decides that by the changed paths (`runsAgain`). Test files alone: these tests and those that import one of them, by `tools/after-repair/tests-reached.py`, which the repair runs itself. The tools of step 7, of the count, of the distance or of the class check: that stage. A demo: that demo. The record and the specification's text: nothing.

Anything else that the gate reads, such as the compiler or the library, needs the tree built again, and then the steps of the gate that the repair can reach. The judge names them, with common sense (the curator, 2026-12-24: "make the judge use common sense and run only what changed after such repair in a gate"): with each repair it says in `gateAgain` of each step whether it runs again, and why. The repair adds a step that its change reaches after all. The script adds one that a missing or failed run of the repair asks for. What is left stands as it ran: its log and tables stay, and the landed summary has a line `# stands` for it, with the gate that it ran in, the commit and the reason. A step of which the judge says nothing runs again. The class check is no step of its own there: each of its parts goes with the step whose classes it reads. The whole gate runs if the judge let nothing stand, if the repair returned nothing, or if the record's writer or the review changed code as well. The ground: climb batch 44b's last gate took 72 minutes after a repair of the code generator and the checker. Its demos ran 39 of them, though they run under walk, which has neither.

**The pushes.** The gather pushes `main` once the merged code builds. Each role after it pushes its commits at once, and the landing pushes last what it made itself. If the gather ends without a tree that builds, it pushes nothing, and the main tree stays closed until the coordinator has dealt with what lies there.

**Points that stand open** after the gather hold nothing, since the merged code is on GitHub by then. A rung that reported such a step before it was not gathered ("A step that waits for the curator"). They are a step that cannot be undone, or that still acts against a decision on record after the repairs; a red line that the judge let pass without a word on it; and code that changed after the gate's run and that no run answers for. The review and the repairs report such a step with `staysOpen`. A repair can settle one with its evidence, in `openSettled`, unless it cannot be undone. The landing writes the others into `RECORD.md`, "Open after the landing.". The run's result has them in `openPoints`. The curator is told of the first kind at once, and the next commit repairs it. Nothing waits for that, the record landing neither. The others go to the post-batch review (the `coordinator` skill's `references/batch.md`, "The landing").

**Items for the curator** are returned by each role and placed in `PLAN.md` by the record's writer. The result lists those that are placed nowhere.

**Killed programs.** Each agent returns the system's count of the programs that it stopped for memory. The run logs a rise and lists it in `killedBySystem`. Where the system does not count them, as on macOS, it says nothing.

## After the landing: the coordinator's routing

What the coordinator does after a landing, and in which order, is in the `coordinator` skill's `references/batch.md`, "The landing" and "What the record landing leaves to you". The record-landing workflow (`tools/record-landing/README.md`) does the filing. This rule of its routing stands here, under its old number, since its briefs read it:

2. The routing: every open row and question for the curator filed with a batch or as a parked line of `PLAN.md`; a record default that is not consequential closes as landed, and only a question goes in the review queue. Each is checked against POSITIONS and the notes `INDEX.md` lists before it is called open, put to the curator or briefed. In the same pass the routing moves out of `PLAN.md` each item the batch built or answered, and any item it finds stale: word for word, into `PLAN-history.md`, under the landing's dated heading and the heading the item stood under. The batch's own line in its phase moves too: its landing is written in `PLAN-history.md`, under the landing's heading, in the landed form that the revival page's script reads, and `PLAN.md` keeps no landed batch's line; a row or step that the batch leaves joins the phase's step that its work belongs to, not a batch's line. An open item whose text also stands in another home (a `review-queue.md` entry, a ledger row, a FACTS or POSITIONS entry) becomes one line in `PLAN.md`: what is asked, its default, and a pointer to that home. No other step takes an item out of `PLAN.md`, which held 519K characters before its consolidation of 2026-10-15, 54 % of them closed (`evidence/plan-map.md`, sections 2 and 4), and 293K before its consolidation of 2026-12-07, after a month in which each landing kept its batch's line and the lists hung on it, and the parked lists' settled items waited for a consolidation. The record-landing workflow takes this step, and its check fails a finished line left in `PLAN.md` (`tools/record-landing/routing.md`).

The next batch starts only after the record landing has ended, so that its workers read the record and the skill as they are then.

## An agent that comes back with nothing

Every call goes through `callAgent`. A null result and a thrown error are treated alike, and the role runs up to two more times, told that an attempt before it may have left work. `every-role.md`, "If you start on work that is already there", says what it does then, and each role's file by which signs it knows its own work. The same holds for an agent that a stop had cut ("A resume").

A worker whose branch lacks its `REPORT.md` or `record.md` counts as one that returned nothing, since no stage writes them for it. Its skeptic finds that first and returns at once. The worker runs again, told what is missing, and then a skeptic.

The run stops, and decides nothing, if an agent meets a usage limit, if a worker, a skeptic, a judge or the record's writer returns nothing after three attempts, or if a branch still lacks a file after three. The error says how to go on. After the last case the journal holds the skeptic's finding, so it asks for a new launch with the same args, whose agents take over the branches. A gather that is unresolved ends the run. A gate that returns nothing runs once more.

## How the script is checked

Nothing is launched to check it. `node explorations/coordinator/tools/workflow-scenarios.js` runs the script as the harness runs it, with stand-ins for the agents, on a manifest of its own and once on the batch's. Its header says what it looks at. `--sizes RUN_DIR` compares the briefs with a real run's, and `--dump DIR` writes every brief for reading, with its files, and beside it the message alone.

`tools/workflow-replay.js` says before a resume what comes back ("A resume").

The tools beside it have tests of their own: `test_wait.sh`, `test_gate_beside.py`, `test_run_demos.py`, `test_class_check.py`, `link-check/test_link_check.py`, `test_library_build.py`, `after-repair/test_*.py`, `suite-compiled/test_*.py`, `checker-count/test_run.py`, `test_spec_pdf.sh`.
