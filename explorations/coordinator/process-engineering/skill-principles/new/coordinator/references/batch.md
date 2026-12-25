# A batch

A batch changes the tree. It is planned as a list of changes, the rungs, and goes through the batch workflow in one or more runs. The script and the files of the roles do most of it. What is left to you is the planning, the go, the launch, a look at the run, the main tree, and the steps after the landing. The way of each stage stands in the manual, `explorations/coordinator/climb-batch-workflow.md`. It is long: `explorations/coordinator/tools/facts-extract.sh 'doc:explorations/coordinator/climb-batch-workflow.md#Before the launch'` prints one section.

**planner**
: Opus worker that writes the batch record before the launch.

**batch record**
: `explorations/coordinator/CLIMB-BATCH-<N>.md`: how the batch is run, a section for each rung, which is its worker's brief, and sections for the curator.

**manifest**
: Fields of each rung in the batch record, from which the script takes them.

**gather**
: Stage that puts the passed rungs onto `main`, one commit each, and builds the merged code.

**skeptic, judge**
: The skeptic attacks a rung after its worker, and mends it. A judge rules where the two disagree, and where the merged code fails.

**merged-diff review**
: Review inside the run, of the merged change, by the role `reviewer.md`.

**post-batch review**
: Review after the landing, by one Opus worker that you send.

**point to report**
: Kind of change or finding that the batch record names because the curator wants to look at it.

## Planning it

**A batch goes somewhere.** Have the planner plan each batch toward PLAN's next target: the next result that its phases set. Name the target in its brief. Have the batch record say how the batch moves toward it. The post-batch review's list for the batch after is an input to the plan, not its target. That list is long, near and easy to take up, and a batch made from it is busy and moves nothing. A decision of the curator's on what microGPT needs first was once lost in this way for three weeks.

**The code is looked at before more is built on it.** Every worker adds its case where it finds the others, and in the end nobody can change the compiler: the representation of the built-in types stood in twelve places. So before the planner starts, somebody reads the code that the target needs changed, and brings two lists. What is decided in more than one place becomes a rung that brings the places together, in a run before anything rests on it (P-204). What has no design yet that a worker could build gets a probe now (P-205).

**A rung is a task whose decisions are taken.** A worker that has to choose will choose, and everybody sees the choice when it has landed. So a question that a probe can answer is answered during the planning. If it is then still the curator's, it goes to him as an ask, and work whose decisions are open waits for a later batch. What is hard or entangled comes as a finished patch from its probe. A plain repair goes to a rung as it is, because he does not want the batch done in probes.

**A batch is full when it starts, and closed from then on** (P-207). A run costs hours of gate and review, whether it holds three changes or fifteen. So everything goes in whose decisions are taken, that moves the project on, and that can be merged. If a rung falls out before its run starts, one from a later run of the batch moves up, if it stands on nothing that has not landed and shares no file with the others. The launch fixes the list. What a run finds adds nothing to it, or the batch feeds itself without end: a gap goes to the gap ledger, other work to PLAN's list for the next planning, where it is weighed against everything else. What the batch's own rungs broke is no such find, and is repaired now.

**Changes that meet are brought together before the run.** All rungs of a run start from the same commit and see nothing of each other. The merge comes late, and the agent there may not guess. So ask of each pair whether their edits collide, whether one needs the other, and whether they pull one behaviour in two directions. Those that do go into different runs. Finished patches that may touch each other are tried on one tree first, by one worker, with a test where they meet.

**No agent has learned Fortress, and the habits of Java and Scala mislead it.** The planner knows the whole field, so it gathers for each rung what that rung has to know from the record, the specification and the library: its briefing. That is a help and no test, in plain neutral words. A briefing that nobody opens helps nobody, so the post-batch review counts who read it.

## The go

Launch the batches in PLAN's order, each on the curator's go, once the batch before it has landed and its own batch record has no open question, apart from one taken at its default (below). In the message that asks for the go, list each default that the batch lands and each piece of the team's code that it deletes. He answers for the tree, and he can answer only for what he has seen: 19 files of the team's were once deleted in a batch, and he learned of it afterwards and had them brought back.

**A question of his does not hold up a launch, unless its answer cannot be taken back.** A choice that can be undone lands as the planner recommends. Its item stays in the review queue until he answers, and he may turn it round. That is no licence to be silent: a question that is known early goes to him early, while other work runs. A batch waits for a choice that goes against his word or cannot be undone. A run waits for one on which it rests and which nobody can answer with confidence. While one batch is held, other work goes on.

**The principles that you heard from him are looked at now.** The workers read POSITIONS, not the held list. So before the launch, send him the candidates that you gathered there, in one message, as a list and not as an ask. The launch follows his look. If his go says to launch without another word, the list goes with the message that tells of the launch. What he takes, an Opus writer adds to POSITIONS, and a yes or a no takes the line off the list.

**He sees on his phone which batch runs.** His app shows the script's file name for every run. The one thing that tells them apart is the line `description` in the script's `meta`, new for each run, in words that he can read: "Climb batch <N>, run 2 of 3: ten repairs of pairs, sizes and fields".

## The workflow

A run goes through these stages: the rungs side by side, each with its worker, its skeptic and, if needed, a judge and a repair; the gather; the gate, with the record's writer beside it and then the merged-diff review; judges and repairs, round after round, until the gate is green; the landing, with microGPT's check under walk and the push. Each run of a batch goes through all of them, and then through every step of "The landing".

**Nothing is built or run twice on the same code.** Hours of machine time for a result that was there already made the curator angry. One build of the starting commit serves all rungs. You build it once, in a worktree of its own, `/home/user/fortress-base<N>`, and nobody works in it. A stage uses what another one measured. One that measures again has a reason of its own, such as a skeptic that doubts the number.

**What is broken is repaired, and the batch goes on until it is.** A batch is not taken apart to find the green pieces. It ends without landing only if a judge rules that the curator has to decide, if a judge drops a rung, or after eight rounds. Such an end goes to him at once. If only the script or a role's file stood in the way, mend that and resume the run, which is no question for him. A red line is a sign and no verdict: a line that a judge can show to be no fault is cleared, and nothing runs again for it.

**A small thing does not stop a large landing.** What can be undone lands, and he looks at it later. A point to report is told, not asked. An output that nobody can explain, or that varied from run to run before, becomes a row of the gap ledger. A fault that the merged-diff review found and the repair left goes to the post-batch review. A repair that the specification, the library or a decision settles is work and no question, also in a file that the rung was not given.

**A lesson goes into the script, the manual or a role's file,** or the fault comes back in the next batch. Change them between two batches, since a run that is open must find its messages as they were. A role's file says what this role is for, what it gets and gives back, and who builds, checks, commits and pushes. How a worker works stands in `fortress-repo`. If both say it, they drift apart, and a worker with a detailed file stops looking at the skill. So before a rule leaves a role's file, see that the skill has it.

### The roles

Every agent runs on Opus, but for a judge's second ruling on the same rung or the same merged tree, which runs on Fable. The script chooses (`judgeTier`). A judge rules when a worker and its skeptic disagree, when a worker says that it cannot go on, when the gate is red, and when the merged-diff review finds a fault in the code. What each role does stands in `explorations/coordinator/batch-roles/`.

### The checker count and the distance

Both count errors of the compiled checker on the interpreter's library, and F-53 has their values. The **checker count** looks at the component `FortressLibrary` and stops in each unit at the first stage that fails. The **distance** counts every error over fourteen components, and has to be 0 before the **switch-over**, the move of the compiled path onto the interpreter's library. Until then each gate reports both. They show how far the road goes, so a rise fails no batch (P-39). But a rise that nobody can explain hides a mistake, so the post-batch review names for each new or higher row the edit that caused it. The stage of the count turns the gate red in three cases: a crash that no rung announced, a table without a sum, and an instrumented copy of the checker that no longer matches the source.

## Before the launch

1. The review of the code, the probes, then the planner.
2. Fable reviews the batch record in place of the curator's reading, and edits it with a reason for each change. Read the diff. Its questions count as the record's. Its review goes into `explorations/coordinator/evidence/`, with no line in INDEX.
3. The go.
4. The steps of the manual's "Before the launch": the base build, the briefings checked, the line for the curator, `workflow-scenarios.js`, the launch commit, the disk.
5. The boot note names the check-in file, `<scratchpad>/batch<N>/checkins.txt`, since the note cannot be changed later.
6. `Workflow({scriptPath: 'explorations/coordinator/climb-batch-workflow.js', args: {base: '<full hash>', baseBuild: '/home/user/fortress-base<N>'}})`. Write the arguments, the run's ID and the ID of each armed check-in into the check-in file. `list_triggers` finds a lost one.

- `landsOnlyWith`, a field of the manifest, names the rung without which a rung cannot land. It ties the landing alone: each worker builds without the other's change. It serves two rungs that are each right in their own tree and wrong on `main` without the other.
- `phase`, set by the planner, is the phase of PLAN that the rung serves.
- A later run of a batch has a letter and a folder of its own: run 2 of climb batch 44 is climb batch 44b.

## While it runs

**From the gather's start to the batch's push, the main tree belongs to the batch.** The gate tests exactly what lies there, so any other commit is untested code or a push that fails. Before the gather, commit there as always. From then on change nothing in it, the boot note, the review queue and the record included, and push `main` from no tree. What comes up meanwhile, a decision of his or a promised question, stays in your context and is written in the first turn after the push. So a compaction waits for the push too. The curator wants no finer rule than this.

**A run can be found and continued by somebody who remembers nothing.** The check-in file has its ID. What the agents did lies on their branches, `wip/...`, so a stop costs little, and no rung is given up because a limit was reached. To resume: `references/delegating.md`, "Interrupts and process stops", then the manual, "A resume".

- `explorations/coordinator/tools/run-status.sh <run>` prints two lines on the agents, the disk and the backup, for a check-in. With `--long`, for a boot, it adds a line for each agent. Nobody opens transcripts for this.
- At a boot, read the batch record's sections for the curator first. They bring you back into the matter.

## The landing

**A push that waits holds up only itself.** The run's result has `pushHeld`, and `heldBy` with the reasons: a step that cannot be undone; one that still acts against a decision; a red line that a judge let pass without a word on it; code that changed after the gate and that no run tested. Steps 1 to 3 go on at once, on the local commits. What needs the pushed commits waits, and so does step 4, whose workflow pushes `main` itself. If the batch's push is held, have the reviewer end its review with one line. The line names each landed change that must not reach `main`, or says that there is none. If there is none, and the reason for the hold can be undone and does not go against the curator's word, push without asking. In every other case he decides.

1. `explorations/coordinator/tools/sweep-tasks.py --delete` removes the agents' to-dos from the list that every agent of the session is shown. While another workflow runs, add `--running`.
2. Name each decision that landed in one line to the curator, so that he can stop one that he does not want.
3. Send one Opus reviewer for the post-batch review (below). It changes nothing.
4. When its review is committed, start the record-landing workflow: `Workflow({scriptPath: '/home/user/fortress/explorations/coordinator/tools/record-landing/record-landing.js', args: {batch: '<N>', base: '<BASE>', landing: '<LANDING>'}})`.
5. After it, look whether the last rows of `explorations/coordinator/process-engineering/record-growth/rungs.csv` name the rungs that landed. The curator's widget on the phone reads this file. If they are missing, add one for each rung that `RECORD.md` says was applied, with the manifest's `phase` and title and the batch's last commit and its time. `rungs-classification.md` beside it explains the columns.

### What the post-batch review is asked

The rungs were judged one by one, by agents in a hurry to land. One fresh reader looks at all of it together, and its list is what the next planner starts from. The review is `explorations/reviews/batch-<N>-review.md`, with a section "For the curator". As long as no file holds its brief, ask for:

- the landed changes against the decisions on record and the library's own way;
- what the agents missed, by kind, and what was measured twice;
- each place in which a rung decides something that the compiler already decides elsewhere: how a value is represented or boxed, a mangled name, a dispatch arm, a rewrite by the class loader, the code for a `builtinPrimitive` binding. It is work for the next batch;
- the faults that the merged-diff review found and the repair left;
- the cause of each new or higher row of the checker count;
- for the section "For the curator": each line of the team's tests that a rung rewrote, before and after, since it may hide that the language now behaves otherwise; and each file outside a rung's section that a repair touched;
- whether every open row, question and step of the batch has a home;
- how many of the agents that had a briefing opened it;
- the cost, in three spans, because the curator wants to see what comes before and after a run as well: the landing work of the batch before, from its last commit to the end of its record-landing workflow; the preparation, from then to this launch; the run, from the launch to its last commit. Give the reviewer the times. A span is `spend.py` from its start less `spend.py` from its end, over the same folders. `python3 explorations/coordinator/tools/batch-measures.py FOLDER...` explains the run by its roles, and does not replace the three sums.

### What the record-landing workflow leaves to you

**The workflow does the filing, and you judge the result.** It brings FACTS, POSITIONS, INDEX, PLAN and the review queue in line, then the chapter on how the revived language differs, `fortress-repo`, its page and the revival page, the one that tells where the revival stands. It commits and pushes on its own. Do not hold its work back, pick from it, or do it beside it. While it runs, write none of its files, and start no writer on `fortress-repo`. Afterwards read its commits and ask: would I have done it otherwise? When that has gone well for some time, read only what changed in FACTS and POSITIONS, by which you decide.

- `line`, one line with the commits and links, goes to the curator with the changes of POSITIONS (`SKILL.md`, "Quiet times"). If it names a page that could not be published, publish that by its URL.
- The writer brings the sentences of `fortress-repo` in line that the landing made false. A new rule, or a change of a rule's meaning, it only lists, in `writer-1.md` and `writer-2.md` in `explorations/compile-ladder/climb-batch-<N>/skills/`. Judge each such rule on its merits: what it protects against what it costs, its ground, and whether the skill already covers it. Then take it or drop it. What you take goes to your own skill writer (`references/skill-rewrite.md`). What you drop, you name with the reason, in one line of the message that carries `line`.
- Held sections of the chapter lie in `explorations/compile-ladder/climb-batch-<N>/orientation/queue.md`. Decide each as any decision: only one that is the curator's goes in the review queue.
- `stopped` says where and why it stopped. The workflow's `README.md` says what to do then. A run that stopped after the record's push goes on with `late: true`.
