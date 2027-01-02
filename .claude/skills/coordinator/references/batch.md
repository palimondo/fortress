# A batch

A batch changes the tree. It is planned as a list of changes, the rungs, and goes through the batch workflow in one or more runs. The script and the files of the roles do most of it. The way of each stage stands in the manual, `explorations/coordinator/climb-batch-workflow.md`. It is long: `facts-extract.sh 'doc:explorations/coordinator/climb-batch-workflow.md#Before the launch'` prints one section. A script without a path lies in `explorations/coordinator/tools/`.

**planner**
: Opus worker that writes the batch record before the launch.

**batch record**
: `explorations/coordinator/CLIMB-BATCH-<N>.md`: how the batch is run, a section for each rung, which is its worker's brief, and sections for the curator.

**manifest**
: Fields of each rung in the batch record, from which the script takes them.

**gather**
: Stage that puts the passed rungs onto `main`, one commit each, builds the merged code and pushes it.

**skeptic, judge**
: The skeptic attacks a rung after its worker, and mends it. A judge rules where the two disagree, and where the merged code fails.

**merged-diff review**
: Review inside the run, of the merged change, by the role `reviewer.md`.

**post-batch review**
: Review after the landing, by one Opus worker that you send.

## Planning it

**A batch goes somewhere.** Have the planner plan each batch toward PLAN's next target: the next result that its phases set. Name the target in its brief. Have the batch record say how the batch moves toward it. The post-batch review's list for the batch after is an input to the plan, not its target. That list is long, near and easy to take up, and a batch made from it is busy and moves nothing. A decision of the curator's on what microGPT needs first was once lost in this way for three weeks.

**The code and the known gaps are looked at as one question.** Every worker adds its case where it finds the others, and in the end nobody can change the compiler: the representation of the built-in types stood in twelve places. Several gaps can come from one decision that is scattered so, and end when it stands in one place (P-213). So before the planner starts, somebody reads the code that the target needs changed, with the open rows whose fault lies there, and brings two lists. One holds the decisions that stand in more than one place, the one with the most gaps first. Each becomes a rung that brings the places together, in a run before anything rests on it (P-204). The other holds what has no design yet that a worker could build. Each gets a probe now (P-205). Before either list is made, `batches.py` shows what we changed there before, and what came back to it (`references/analysis.md`, "Finding out what happened"), so that no rung repeats a repair that failed.

**A rung is a task whose decisions are taken.** A worker that has to choose will choose, and everybody sees the choice when it has landed. So a question that a probe can answer is answered during the planning. If it is then still the curator's, it goes to him as an ask, and the planner takes the way that you recommend as its default. Where nobody can recommend one, the work waits for a later batch. What is hard or entangled comes as a finished patch from its probe. The probe also mends the open ledger rows whose fault lies in the files that the patch edits, or says why a row stays (P-180), since the rung's worker only applies the patch. A plain repair goes to a rung as it is, because he does not want the batch done in probes.

**A batch is full when it starts, and closed from then on** (P-207). A run costs hours of gate and review, whether it holds three changes or fifteen. So everything goes in whose decisions are taken, that moves the project on, and that can be merged. The batch record names for each run the rungs of a later run that can move up into it, since they stand on nothing that has not landed and share no file with the others. Then a rung that falls out before the start leaves no gap. What a run finds adds nothing to the batch, or the batch feeds itself without end: a gap goes to the gap ledger, other work to PLAN's list for the next planning, where it is weighed against everything else. What the batch's own rungs broke is no such find, and is repaired now.

**Changes that meet are brought together before the run.** All rungs of a run start from the same commit and see nothing of each other. The merge comes late, and the agent there may not guess. So ask of each pair whether their edits collide, whether one has to be built on the other, and whether they pull one behaviour in two directions. Those that do go into different runs. Finished patches that may touch each other are tried on one tree first, by one worker, with a test where they meet.

**No agent has learned Fortress, and the habits of Java and Scala mislead it.** Each worker sees only its own piece. The planner sees the whole, and gathers for each rung what that rung has to know from the record, the specification and the library: its briefing. So the planner's brief names `explorations/coordinator/batch-roles/planner.md`. That file has the planner first read all decisions, all facts at least by their openings, and the list of the open gaps, for about 200K tokens. The briefing helps the worker, who need not prove that it was read. Its words are neutral: "the decisions on record", not the curator's name.

## The go

Once the planner has brought its choice of rungs, and before anybody works it out or reviews it, tell the curator what the batch is for and why it has these rungs and not others, so that he can still have a say. Launch the batches in PLAN's order, each on the curator's go, once its own batch record has no open question, apart from one taken at its default (below). Wait until the record landing of the batch before has ended, so that the workers read the record and the skill as they are now. In the message that asks for the go, list each default that the batch lands and each piece of the team's code that it deletes. He answers for the tree, and he can answer only for what he has seen: 19 files of the team's were once deleted in a batch, and he learned of it afterwards and had them brought back.

**A question of his does not hold up a launch, unless its answer cannot be taken back.** A choice that can be undone lands as the planner recommends. Its item stays in the review queue until he answers, and he may turn it round. That is no licence to be silent: a question that is known early goes to him early, while other work runs. What does hold up a launch is a hold, and between two runs a question on which the whole next run rests and which nobody can answer with confidence.

**The principles that you heard from him are looked at now.** The workers read POSITIONS, not the held list. So before you ask for the go, show him the candidates that you gathered there. Each is a decision of its own, and the go is no yes to it. What he takes goes into POSITIONS before the launch, and a yes or a no takes the line off the list.

**He sees on his phone which batch runs.** His app shows the script's file name for every run. The one thing that tells them apart is the line `description` in the script's `meta`, new for each run, in words that he can read: "Climb batch <N>, run 2 of 3: ten repairs of pairs, sizes and fields".

## The workflow

A run goes through these stages: the rungs side by side, each with its worker, its skeptic and, if needed, a judge and a repair; the gather; the gate, with the record's writer beside it and then the merged-diff review; judges and repairs, round after round, until the gate is green; the landing, with microGPT's check under walk and the gate's tables. Each run of a batch goes through all of them, and then through every step of "The landing".

**Nothing is built or run twice on the same code.** Hours of machine time for a result that was there already made the curator angry. One build of the starting commit serves all rungs. You build it once, in a worktree of its own, and nobody works in it. A stage uses what another one measured. One that measures again has a reason of its own, such as a skeptic that doubts the number.

**What is broken is repaired, and the batch goes on until it is.** It is not taken apart to find the green pieces. It ends without a landing when a judge of the merged code rules that the curator has to decide, when that judge drops a rung, or after eight rounds, and such an end goes to him at once. If only the script or a role's file stood in the way, it is no question for him: mend that and resume the run. A red result of the gate is a sign and no verdict. One that a judge can show to be no fault is cleared, and nothing runs again for it.

**What goes against his word waits for his go, and the rest of the batch lands.** A step that cannot be undone, or that acts against a decision of his, is his to decide. If a rung still holds one when its skeptic has finished, this rung stays on its pushed branch, with the rungs that land only with it. All others land. `run-status.sh` names the step as soon as the skeptic has returned, and `heldBy` in the result names it again. Put it to him at once, as a hold. If he says yes, the rung lands: in this run if the gather has not begun, else with the next run, as a finished patch. If he says no, have it mended on its branch first (the manual, "A step that waits for the curator").

**A small thing does not stop a large landing.** What can be undone and acts against no decision of his lands, and he looks at it later. The batch record names the kinds of change that he wants to look at, and he is told of these and not asked. An output that nobody can explain, or that varied from run to run before, gets a row in the gap ledger, and its cause is looked for afterwards. A fault that the merged-diff review found and the repair left goes to the post-batch review. What the rungs broke is repaired without a question where the specification, the library or a decision settles how, also in a file that no rung was given.

**A lesson goes into the script, the manual or a role's file,** or the fault comes back in the next batch. In the script, one changed word of a message makes the agents of an open run work again, and between two batches it costs nothing. A role's file can be corrected at any time, since a message holds only its name (the manual, "A resume"). It says what this role is for, what it gets and gives back, and who builds, checks, commits and pushes. How a worker works stands in `fortress-repo`, since such a file is a brief too (`references/delegating.md`, "When you write the brief"). Before a rule leaves a role's file, see that the skill has it.

### The roles

Every agent runs on Opus, but for a judge's second ruling on the same rung or the same merged tree, which runs on Fable. The script chooses (`judgeTier`). What each role does stands in `explorations/coordinator/batch-roles/`.

### The checker count and the distance

Both count errors of the compiled checker on the interpreter's library, and F-53 has their values. The **checker count** is the number of errors that a programmer is shown of the component `FortressLibrary`. The **distance** counts every error over fourteen components, also one that only follows from another, and has to be 0 before the switch-over. Until then each gate reports both. They show how much is left to do, so a rise fails no batch (P-39). But a rise that nobody can explain hides a mistake, so the post-batch review names its cause. The stage of the count turns the gate red in two cases: a crash that no rung announced, and a table without a sum.

## Before the launch

1. The review of the code, the probes, then the planner, by `batch-roles/planner.md`.
2. Fable reviews the batch record in place of the curator's reading. It says first whether this is the right batch (`references/delegating.md`, "Before you send somebody"). Then it edits the record, with a reason for each change. Read the diff. Its questions count as the batch record's own. Its review goes into `explorations/coordinator/evidence/`.
3. The go.
4. The steps of the manual's "Before the launch": the base build, the briefings checked, the rungs' fields and the `description` put into the script, `workflow-scenarios.js`, the launch commit, the disk.
5. `Workflow({scriptPath: 'explorations/coordinator/climb-batch-workflow.js', args: {base: '<full hash>', baseBuild: '/home/user/fortress-base<N>'}})`. `lanes` in `args` says how many agents work side by side, 4 if it is not given. Write the arguments, the run's ID and the ID of each armed check-in into the check-in file, `<scratchpad>/batch<N>/checkins.txt`, which the boot note names. `list_triggers` finds a lost one.

- `landsOnlyWith`, a field of the manifest, names a rung without which this one does not land. It ties the landing alone: each worker builds without the other's change. It serves a rung that is right in its own tree and wrong on `main` without the other.
- `phase` is the phase of PLAN that the rung serves. The planner chooses it by the guide in `explorations/coordinator/process-engineering/record-growth/rungs-classification.md`.
- In the record, a later run of a batch has a letter and a folder of its own: run 2 of climb batch <N> is climb batch <N>b.

## While it runs

**The main tree is closed from the gather's start to its push. Before and after, everybody commits and pushes there as always.** What somebody else edits or commits there meanwhile would get mixed into the merge. Leave nothing uncommitted before it: the gather stops if the tree holds a change, untracked files under `explorations/` excepted. The gather takes about 40 minutes, and `run-status.sh` shows when it begins and ends, since it names the agents at work. If it ends without a push, the tree stays closed until you have dealt with what lies there. What comes up meanwhile, such as a decision of his, goes into the check-in file, which lies outside the tree, and into the record afterwards.

**While a gate runs, nobody edits what it reads:** the code, the gate's tools and microGPT's programs (`explorations/coordinator/batch-roles/main-tree.md` has the list). A file that changes under a running test makes its answer worthless. The merged code is on GitHub by then, and a fault in it is mended by the next commit.

**A run can be found and continued by somebody who remembers nothing.** The check-in file has its ID. What the agents did lies on their branches, `wip/...`, so a stop costs little, and no rung is given up because a limit was reached. To resume: `references/delegating.md`, "Interrupts and process stops", then the manual, "A resume".

At a boot, read the batch record's sections for the curator first. They bring you back into the matter.

## The landing

What the gate ran on is tested, and an open point names what is not.

**A landed batch can leave points open.** What a repair has mended is none any more. The run's result has them in `openPoints`, and `RECORD.md` under "Open after the landing.".

- A step that cannot be undone, or that acts against a decision of the curator's, and that only the merged-diff review or a repair found. The merged code was pushed by then, so the batch has landed with it. Tell him at once, and have the next commit repair it. Nothing waits for this, the record landing neither.
- The others go to the post-batch review: a red result that a judge let pass without a word on it, and code that changed after the gate and that no run tested. What it finds nothing against is settled, and nobody asks him. What it finds something against, you have mended by a worker.

1. `explorations/coordinator/tools/sweep-tasks.py --delete` removes the agents' to-dos from the list that every agent of the session is shown. While another workflow runs, add `--running`.
2. Tell him that the batch has landed. Name each decision in it in one line.
3. Send one Opus reviewer for the post-batch review (below), with the other open points. It changes nothing.
4. Run the clarity workflow on the batch's own facts. Then the record landing, and the update of `fortress-repo` inside it, read corrected text. The workflow can run beside the reviewer. `python3 -I explorations/coordinator/tools/record-clarity/unpassed.py --batch` picks these facts, by one rule for every landing. Without `--numbers`, its last line names those that it leaves out, with few changed words. Put this line into `explorations/compile-ladder/climb-batch-<N>/RECORD.md` for the next pass over all of FACTS, since no tool names them after the record landing. The `README.md` beside the script has the call, the steps after the run, and what one entry costs. At the launch, tell him the estimate, and that the record landing and the next batch wait for this run.
5. When the review is committed and the clarity workflow's entries stand on `main`, start the record landing: `Workflow({scriptPath: '/home/user/fortress/explorations/coordinator/tools/record-landing/record-landing.js', args: {batch: '<N>', base: '<BASE>', landing: '<LANDING>'}})`, with the commit from which the batch started and its landing commit. When it has ended, `python3 explorations/coordinator/process-engineering/workbench/batches/read.py --add` adds the batch to what `batches.py` knows, for the next planning. It takes some minutes and about a tenth of a percent of the curator's week. Look at `batches.py <N>`, beside it, and commit the folder `lens/` there by its path. Nothing waits for this.
6. After the record landing, run `python3 explorations/coordinator/tools/revival-page/update.py --check --landing <N>`, which changes no file. Each line `NOT READ` names something that the revival page and the curator's widget on the phone lack, with the source and what the script expected there. If the script stops, it says why. Mend what is wrong: the source, or the script if a right source has only changed its form. A wrong manifest cannot be mended, since the script reads it at the landing commit. For it, add the rungs' rows to `rungs.csv` by hand, under that commit (`README.md` beside the script, "The state file"). Only a run writes the page and the widget's file. So after the mending, run the script with `--landing <N> --run-start base`, and take the two steps that it prints. If a phase has closed, have a worker bring the story on the revival page up to date (`references/pages.md`), since the landing updates only its state.
7. Run the clarity workflow in the same way on the facts from beside the batches, which `unpassed.py --beside` picks.

### What the post-batch review is asked

The rungs were judged one by one, by agents in a hurry to land. One fresh reader looks at all of it together, and its list is what the next planner starts from. The review is `explorations/reviews/batch-<N>-review.md`. The record landing finds four of its sections by their headings: "The routing check", "For the curator", "The list for the next planning", and one whose heading has the word "false". As long as no file holds the reviewer's brief, ask for:

- the landed changes against the decisions on record and the library's own way;
- of each open point that you gave it, what speaks against it, or that nothing does;
- what the agents missed, by kind, and what was measured twice;
- under a heading of its own, the open rows whose fault lies in a method that the batch changed, each with who kept it and why, or, if nobody looked, who should have brought it: the plan, the briefing or the worker;
- each place in which a rung decides something that the compiler already decides elsewhere: how a value is represented or boxed, a mangled name, a dispatch arm, a rewrite by the class loader, the code for a `builtinPrimitive` binding. It is work for the next batch;
- the faults that the merged-diff review found and the repair left;
- the cause of each new or higher row of the checker count: the edit of a rung;
- for the section "For the curator": each line of the team's tests that a rung rewrote, before and after, since it may hide that the language now behaves otherwise; and each file outside a rung's section that a repair touched;
- as the routing check: whether every open row, question and step of the batch has a home;
- the sentences of the skills that the landing made false;
- what both checks of microGPT show, compiled and under walk;
- how many of the agents that had a briefing opened it;
- whether the remedies to our own process worked. The reviewer looks at each test whose time has come, and says what it shows. It names those that stay open, for the next review. `git log --grep '^Remedy-test:' <landing commit of the batch before>..` lists the new ones, and the last review names the open ones. It also answers each point of `PLAN.md`, "Review points", whose time has come;
- the cost, in three spans, because the curator wants to see what comes before and after a run as well: the landing work of the batch before, from its last commit to the end of its record landing; the preparation, from then to this launch; the run, from the launch to its last commit. Give the reviewer the times. `spend.py` counts from a time on, so a span is its sum from the start less its sum from the end, over the same folders, and a transcript counts where it last changed. `python3 explorations/coordinator/tools/batch-measures.py FOLDER...`, over this batch's runs and earlier ones to compare, explains the run by its roles, and does not replace the three sums.

### What the record landing leaves to you

**The workflow does the filing, and you judge the result.** It brings FACTS, POSITIONS, INDEX, PLAN and the review queue in line, then the chapter on how the revived language differs, `fortress-repo`, its page and the revival page, the one that tells where the revival stands. It commits and pushes on its own. Do not hold its work back, pick from it, or do it beside it. While it runs, write none of its files, and start no writer on `fortress-repo`. What he decides meanwhile waits in the check-in file again. Afterwards read what changed in FACTS and POSITIONS, by which you decide, and the landed `explorations/compile-ladder/climb-batch-<N>/record-landing/diff.md`, not the record. Ask: would I have done it otherwise?

- `diff.md` names each change that the workflow's judge set aside, which it calls held: run it again, file it in the queue, or leave it. In its "For the curator" stands what the workflow set by itself, such as a "Needed by". It waits for you to confirm it.
- `line`, one line with the commits and links, goes into the message to the curator. What else that holds: `SKILL.md`, "Quiet times". If the line names a page that could not be published, publish that by its URL.
- The writer brings the sentences of `fortress-repo` in line that the landing made false. A new rule, or a change of a rule's meaning, it only lists, in `writer-1.md` and `writer-2.md` in `explorations/compile-ladder/climb-batch-<N>/skills/`. Judge each such rule on its merits: what it protects against what it costs, its ground, and whether the skill already covers it. Then take it or drop it. What you take goes to your own skill writer (`references/skill-rewrite.md`). What you drop, you name with the reason, in one line of the message that carries `line`.
- The sections of the chapter that were set aside in the same way lie in `explorations/compile-ladder/climb-batch-<N>/orientation/queue.md`. Decide each as any decision.
- `stopped` says where and why it stopped. The workflow's `README.md` says what to do then. A run that stopped after the record's push goes on with `late: true`.
