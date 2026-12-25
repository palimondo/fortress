# A batch

A batch changes the tree. It is planned as a list of changes, the rungs, and goes through the batch workflow in one or more runs. The script and the files of the roles do most of it. What is left to you is the planning, the go, the launch, a look at the run, the main tree, and the steps after the landing. The way of each stage stands in the manual, `explorations/coordinator/climb-batch-workflow.md`. It is long: `facts-extract.sh 'doc:explorations/coordinator/climb-batch-workflow.md#Before the launch'` prints one section. A script without a path lies in `explorations/coordinator/tools/`.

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

## Planning it

**A batch goes somewhere.** Have the planner plan each batch toward PLAN's next target: the next result that its phases set. Name the target in its brief. Have the batch record say how the batch moves toward it. The post-batch review's list for the batch after is an input to the plan, not its target. That list is long, near and easy to take up, and a batch made from it is busy and moves nothing. A decision of the curator's on what microGPT needs first was once lost in this way for three weeks.

**The code is looked at before more is built on it.** Every worker adds its case where it finds the others, and in the end nobody can change the compiler: the representation of the built-in types stood in twelve places. So before the planner starts, somebody reads the code that the target needs changed, and brings two lists. What is decided in more than one place becomes a rung that brings the places together, in a run before anything rests on it (P-204). What has no design yet that a worker could build gets a probe now (P-205).

**A rung is a task whose decisions are taken.** A worker that has to choose will choose, and everybody sees the choice when it has landed. So a question that a probe can answer is answered during the planning. If it is then still the curator's, it goes to him as an ask, and the planner takes the way that you recommend as its default. Where nobody can recommend one, the work waits for a later batch. What is hard or entangled comes as a finished patch from its probe. A plain repair goes to a rung as it is, because he does not want the batch done in probes.

**A batch is full when it starts, and closed from then on** (P-207). A run costs hours of gate and review, whether it holds three changes or fifteen. So everything goes in whose decisions are taken, that moves the project on, and that can be merged. The batch record names for each run the rungs of a later run that can move up into it, since they stand on nothing that has not landed and share no file with the others. Then a rung that falls out before the start leaves no gap. What a run finds adds nothing to the batch, or the batch feeds itself without end: a gap goes to the gap ledger, other work to PLAN's list for the next planning, where it is weighed against everything else. What the batch's own rungs broke is no such find, and is repaired now.

**Changes that meet are brought together before the run.** All rungs of a run start from the same commit and see nothing of each other. The merge comes late, and the agent there may not guess. So ask of each pair whether their edits collide, whether one has to be built on the other, and whether they pull one behaviour in two directions. Those that do go into different runs. Finished patches that may touch each other are tried on one tree first, by one worker, with a test where they meet.

**No agent has learned Fortress, and the habits of Java and Scala mislead it.** Each worker sees only its own piece, so the planner chooses what it needs, and for that has the whole record in front of it. Name `explorations/coordinator/batch-roles/planner.md` in the planner's brief. By it the planner first reads all decisions, and all facts at least by their openings. That costs about 140K tokens for each planner. Then it gathers for each rung what that rung has to know from the record, the specification and the library: its briefing. The briefing helps the worker, who need not prove that it was read. Its words are neutral: "the decisions on record", not the curator's name.

## The go

Launch the batches in PLAN's order, each on the curator's go, once its own batch record has no open question, apart from one taken at its default (below). Wait until the record landing of the batch before has ended, so that the workers read the record and the skill as they are now. In the message that asks for the go, list each default that the batch lands and each piece of the team's code that it deletes. He answers for the tree, and he can answer only for what he has seen: 19 files of the team's were once deleted in a batch, and he learned of it afterwards and had them brought back.

**A question of his does not hold up a launch, unless its answer cannot be taken back.** A choice that can be undone lands as the planner recommends. Its item stays in the review queue until he answers, and he may turn it round. That is no licence to be silent: a question that is known early goes to him early, while other work runs. What does hold up a launch is a hold, and between two runs a question on which the whole next run rests and which nobody can answer with confidence. Other work goes on meanwhile.

**The principles that you heard from him are looked at now.** The workers read POSITIONS, not the held list. So before you ask for the go, show him the candidates that you gathered there. Each is a decision of its own, and the go is no yes to it. What he takes goes into POSITIONS before the launch, and a yes or a no takes the line off the list.

**He sees on his phone which batch runs.** His app shows the script's file name for every run. The one thing that tells them apart is the line `description` in the script's `meta`, new for each run, in words that he can read: "Climb batch <N>, run 2 of 3: ten repairs of pairs, sizes and fields".

## The workflow

A run goes through these stages: the rungs side by side, each with its worker, its skeptic and, if needed, a judge and a repair; the gather; the gate, with the record's writer beside it and then the merged-diff review; judges and repairs, round after round, until the gate is green; the landing, with microGPT's check under walk and the push. Each run of a batch goes through all of them, and then through every step of "The landing".

**Nothing is built or run twice on the same code.** Hours of machine time for a result that was there already made the curator angry. One build of the starting commit serves all rungs. You build it once, in a worktree of its own, and nobody works in it. A stage uses what another one measured. One that measures again has a reason of its own, such as a skeptic that doubts the number.

**What is broken is repaired, and the batch goes on until it is.** It is not taken apart to find the green pieces. It ends without a landing when a judge rules that the curator has to decide, when a judge drops a rung, or after eight rounds, and such an end goes to him at once. If only the script or a role's file stood in the way, it is no question for him: mend that and resume the run. A red result of the gate is a sign and no verdict. One that a judge can show to be no fault is cleared, and nothing runs again for it.

**A small thing does not stop a large landing.** What can be undone lands, and he looks at it later. The batch record names the kinds of change that he wants to look at, and he is told of these and not asked. An output that nobody can explain, or that varied from run to run before, gets a row in the gap ledger, and its cause is looked for afterwards. A fault that the merged-diff review found and the repair left goes to the post-batch review. What the rungs broke is repaired without a question where the specification, the library or a decision settles how, also in a file that no rung was given.

**A lesson goes into the script, the manual or a role's file,** or the fault comes back in the next batch. In the script, one changed word of a message makes the agents of an open run work again, and between two batches it costs nothing. A role's file can be corrected at any time, since a message holds only its name (the manual, "A resume"). It says what this role is for, what it gets and gives back, and who builds, checks, commits and pushes. How a worker works stands in `fortress-repo`. If both say it, they drift apart, and a worker with a detailed file stops looking at the skill. So before a rule leaves a role's file, see that the skill has it.

**A remedy is a guess until somebody has seen it work.** Leaner briefings once were to save tokens. They lost the facts as well, and for eleven weeks nobody noticed. Whenever a commit is to put a fault of our own process right, in a skill too, its message gets a line `Remedy-test:`. The line says what will show whether it worked, and when that is looked at. The post-batch review goes through these lines.

### The roles

Every agent runs on Opus, but for a judge's second ruling on the same rung or the same merged tree, which runs on Fable. The script chooses (`judgeTier`). What each role does stands in `explorations/coordinator/batch-roles/`.

### The checker count and the distance

Both count errors of the compiled checker on the interpreter's library, and F-53 has their values. The **checker count** looks at the component `FortressLibrary` and stops in each unit at the first stage that fails. The **distance** counts every error over fourteen components, and has to be 0 before the **switch-over**, the move of the compiled path onto the interpreter's library. Until then each gate reports both. They show how much is left to do, so a rise fails no batch (P-39). But a rise that nobody can explain hides a mistake, so the post-batch review names its cause. The stage of the count turns the gate red in three cases: a crash that no rung announced, a table without a sum, and an instrumented copy of the checker that no longer matches the source.

## Before the launch

1. The review of the code, the probes, then the planner, whose brief names `explorations/coordinator/batch-roles/planner.md`.
2. Fable reviews the batch record in place of the curator's reading. It gets his own words on the target and says first whether this is the right batch (`references/delegating.md`, "Before you send somebody"). Then it edits the record, with a reason for each change. Read the diff. Its questions count as the batch record's own. Its review goes into `explorations/coordinator/evidence/`, with no line in INDEX.
3. The go.
4. The steps of the manual's "Before the launch": the base build, the briefings checked, the rungs' fields and the `description` put into the script, `workflow-scenarios.js`, the launch commit, the disk.
5. The boot note names the check-in file, `<scratchpad>/batch<N>/checkins.txt`, since the note cannot be changed from the gather on.
6. `Workflow({scriptPath: 'explorations/coordinator/climb-batch-workflow.js', args: {base: '<full hash>', baseBuild: '/home/user/fortress-base<N>'}})`. `lanes` in `args` says how many agents work side by side, 4 if it is not given. Write the arguments, the run's ID and the ID of each armed check-in into the check-in file. `list_triggers` finds a lost one.

- `landsOnlyWith`, a field of the manifest, names a rung without which this one does not land. It ties the landing alone: each worker builds without the other's change. It serves a rung that is right in its own tree and wrong on `main` without the other.
- `phase` is the phase of PLAN that the rung serves. The planner chooses it by the guide in `explorations/coordinator/process-engineering/record-growth/rungs-classification.md`.
- In the record, a later run of a batch has a letter and a folder of its own: run 2 of climb batch <N> is climb batch <N>b.

## While it runs

**From the gather's start to the batch's push, the main tree belongs to the batch.** The gate tests exactly what lies there, so any other commit is untested code or a push that fails. Before the gather, commit there as always, and leave nothing uncommitted: the gather stops if the tree holds a change, untracked files under `explorations/` excepted. From then on change nothing in it, the boot note, the review queue and the record included, and push `main` from no tree. `run-status.sh` names the agents at work, so it shows when the gather has begun. What comes up meanwhile, such as a decision of his or a promised question, goes into the check-in file, which lies outside the tree, and into the record in the first turn after the push. The boot note waits for the push, so a compaction does too: tell him so when he asks for one. He wants no finer rule than this.

**A run can be found and continued by somebody who remembers nothing.** The check-in file has its ID. What the agents did lies on their branches, `wip/...`, so a stop costs little, and no rung is given up because a limit was reached. To resume: `references/delegating.md`, "Interrupts and process stops", then the manual, "A resume".

- `explorations/coordinator/tools/run-status.sh <run>` prints two lines on the agents, the disk and the backup, for a check-in. With `--long`, for a boot, it adds a line for each agent. Nobody opens transcripts for this.
- At a boot, read the batch record's sections for the curator first. They bring you back into the matter.

## The landing

**A push that waits holds up only what needs the pushed commits.** The run's result has `pushHeld`, and `heldBy` with the reasons: a step that cannot be undone; one that still acts against a decision; a red result that a judge let pass without a word on it; code that changed after the gate and that no run tested. Steps 1 to 3 go on at once, on the local commits. Steps 4 and 5 wait, since both push `main`. If the batch's push is held, have the reviewer end its review with one line. The line names each landed change that must not reach `main`, or says that there is none. Have it commit and not push, since its commit goes out with the batch's.

On `main` stands only what was tested, goes against no decision of his, and can still be taken back. Each of these reasons says that something of this is missing. So put it to him, with what the review found, and push after his go. Where nothing of it is missing and the review names nothing, push without asking.

1. `explorations/coordinator/tools/sweep-tasks.py --delete` removes the agents' to-dos from the list that every agent of the session is shown. While another workflow runs, add `--running`.
2. Tell him that the batch has landed, or that its push is held and why. Name each decision in it in one line, so that he can stop one that he does not want.
3. Send one Opus reviewer for the post-batch review (below). It changes nothing.
4. After the push, run the clarity workflow on the facts that somebody wrote or reworded. These are the batch's own, and those that came in beside the batches, from probes, reviews and your own work. It puts them into the right form. So the record landing, and the update of `fortress-repo` inside it, read corrected text. It can run beside the reviewer. `python3 -I explorations/coordinator/tools/record-clarity/unpassed.py` lists these facts, with how much of each is new. The whole list can cost as much as a batch, so weigh first how much of it is worth that. The launch is one of those in `SKILL.md`, "The curator's role and decisions". The `README.md` beside the script has the call, the steps after the run, and what one entry costs.
5. When the review is committed and the clarity workflow's entries stand on `main`, start the record landing: `Workflow({scriptPath: '/home/user/fortress/explorations/coordinator/tools/record-landing/record-landing.js', args: {batch: '<N>', base: '<BASE>', landing: '<LANDING>'}})`, with the commit from which the batch started and its landing commit.
6. After it, see that the last rows of `explorations/coordinator/process-engineering/record-growth/rungs.csv` name the rungs that landed. The curator's widget on the phone reads this file. If they are missing, add one for each rung that `RECORD.md` says was applied, with the manifest's `phase` and title and the batch's last commit and its time. `rungs-classification.md` beside it explains the columns.

### What the post-batch review is asked

The rungs were judged one by one, by agents in a hurry to land. One fresh reader looks at all of it together, and its list is what the next planner starts from. The review is `explorations/reviews/batch-<N>-review.md`. The record landing finds four of its sections by their headings: "The routing check", "For the curator", "The list for the next planning", and one whose heading has the word "false". As long as no file holds the reviewer's brief, ask for:

- the landed changes against the decisions on record and the library's own way;
- what the agents missed, by kind, and what was measured twice;
- each place in which a rung decides something that the compiler already decides elsewhere: how a value is represented or boxed, a mangled name, a dispatch arm, a rewrite by the class loader, the code for a `builtinPrimitive` binding. It is work for the next batch;
- the faults that the merged-diff review found and the repair left;
- the cause of each new or higher row of the checker count: the edit of a rung;
- for the section "For the curator": each line of the team's tests that a rung rewrote, before and after, since it may hide that the language now behaves otherwise; and each file outside a rung's section that a repair touched;
- as the routing check: whether every open row, question and step of the batch has a home;
- the sentences of the skills that the landing made false;
- what both checks of microGPT show, compiled and under walk;
- how many of the agents that had a briefing opened it;
- each remedy to our own process since the batch before, and each that the last review left open: what its test showed, or that nobody has looked. `git log --grep '^Remedy-test:' <landing commit of the batch before>..` lists them;
- the cost, in three spans, because the curator wants to see what comes before and after a run as well: the landing work of the batch before, from its last commit to the end of its record landing; the preparation, from then to this launch; the run, from the launch to its last commit. Give the reviewer the times. `spend.py` counts from a time on, so a span is its sum from the start less its sum from the end, over the same folders, and a transcript counts where it last changed. `python3 explorations/coordinator/tools/batch-measures.py FOLDER...`, over this batch's runs and earlier ones to compare, explains the run by its roles, and does not replace the three sums.

### What the record landing leaves to you

**The workflow does the filing, and you judge the result.** It brings FACTS, POSITIONS, INDEX, PLAN and the review queue in line, then the chapter on how the revived language differs, `fortress-repo`, its page and the revival page, the one that tells where the revival stands. It commits and pushes on its own. Do not hold its work back, pick from it, or do it beside it. While it runs, write none of its files, and start no writer on `fortress-repo`. What he decides meanwhile waits in the check-in file again. Afterwards read what changed in FACTS and POSITIONS, by which you decide, and the landed `explorations/compile-ladder/climb-batch-<N>/record-landing/diff.md`, not the record. Ask: would I have done it otherwise?

- `diff.md` names each change that the workflow's judge set aside, which it calls held: run it again, file it in the queue, or leave it. In its "For the curator" stands what the workflow set by itself, such as a "Needed by". It waits for you to confirm it.
- `line`, one line with the commits and links, goes to the curator with the changes of POSITIONS (`SKILL.md`, "Quiet times"). If it names a page that could not be published, publish that by its URL.
- The writer brings the sentences of `fortress-repo` in line that the landing made false. A new rule, or a change of a rule's meaning, it only lists, in `writer-1.md` and `writer-2.md` in `explorations/compile-ladder/climb-batch-<N>/skills/`. Judge each such rule on its merits: what it protects against what it costs, its ground, and whether the skill already covers it. Then take it or drop it. What you take goes to your own skill writer, and lands after its cold read and the writer's fixes (`references/skill-rewrite.md`). What you drop, you name with the reason, in one line of the message that carries `line`.
- The sections of the chapter that were set aside in the same way lie in `explorations/compile-ladder/climb-batch-<N>/orientation/queue.md`. Decide each as any decision.
- `stopped` says where and why it stopped. The workflow's `README.md` says what to do then. A run that stopped after the record's push goes on with `late: true`.
