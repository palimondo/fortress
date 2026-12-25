# Facts for the coordinator's parts on a batch and on planning the road

For the writer of `references/batch.md` and `references/road.md` of the coordinator skill. These are the things that a strong model needs there and cannot know. The purposes are in `../coordinator-purposes/batch.md`.

- In brackets stands the place in the old text: `b51` is line 51 of the old `batch.md`, `r6` line 6 of the old `road.md`. The old headings are in section 9.
- Paths start at `/home/user/fortress`. `C` stands for `explorations/coordinator`, `T` for `explorations/coordinator/tools`. Write them out in the new text.
- **new** marks a fact that the old text doesn't hold, looked up on 25 December in the file that is named. **changed** marks one that differs from the old text.
- `<N>` is the batch's number. A later run of a batch has a letter: run 2 of climb batch 44 is climb batch 44b, with its own folder. (**new**; `C/PLAN.md`, "Where we stand")

## 1. Terms

Definitions in the old text, in its meaning. Terms that `SKILL.md` defines already: batch, rung, fork, go, hold, default, review queue, PLAN, boot note, interrupt, process stop, tokens written.

- **batch record**: `C/CLIMB-BATCH-<N>.md`. The planner writes it before the launch. Its sections on the rungs are the workers' briefs. The other sections are for the curator. (b13-14)
- **manifest**: in the batch record, one entry for each rung with its fields, written by the planner. (b16-17) **changed:** the old text calls it the record's first section, "The manifest, rung by rung". In climb batch 45's record it is "The manifest", inside section 2, "How it is run".
- **base**: the commit from which the batch starts. (b19-20)
- **gather**: the stage that puts the passed rungs onto `main`, one commit each, and builds the merged code. (b22-23)
- **record's writer**: the agent of the run that writes what the merged rungs found into the project's record, and writes the landing record. (b25-26)
- **landing record**: `RECORD.md` in `explorations/compile-ladder/climb-batch-<N>/`. (b26, b142)
- **merged-diff review**: the review, inside the run, of the merged change, the record and the points to report. (b28-29)
- **post-batch review**: the review after the landing, by one Opus worker that the coordinator sends. The old text never defines it. The two reviews are easily mixed up. (b57, b79, b97, b121, b138)
- **repair round**: one round of mending on the merged tree, after the merged-diff review or the gate. (b31-32)
- **landing stage**: the run's last stage. It commits the gate's results, runs microGPT's check under walk, and pushes. (b34-35)
- **point to report**: a kind of change or finding that the batch record names because the curator wants to look at it, such as a line of the model beyond the approved ones. `fortress-repo`, `references/records.md`, defines it for the worker. (b37-38)
- **revival page**: tells where the revival stands. Source `C/process-engineering/revival-story.md`, rendered as `revival-story.html` beside it. Published at `PAGE_URL` in `T/revival-page/update.py`. A copy for GitHub Pages lies under `docs/revival-story/`. (b40-41)
- **checker count**: errors that the compiled checker reports on the interpreter's library, up to the first error of each component. (b43-44) **changed:** it checks the component `FortressLibrary` with the apis that it imports. Each unit stops at its first checker stage that fails. (F-53)
- **distance**: all errors of the compiled checker on the interpreter's library. It has to be zero before the switch-over. `T/distance/run.sh` counts it, in a stage of the gate. FACTS holds the value (F-53). (b46-47) **new:** both are 0 at the last landed gate, climb batch 44b's. The distance covers fourteen components.
- **switch-over**: the move of the compiled path onto the interpreter's library. (b47)
- **decision site**: code that chooses one of these: a value's representation or a boxing; a mangled name or an entry of the naming table; a dispatch arm; a rewrite that the class loader makes; the code to which a `builtinPrimitive` binding is compiled. (b131-137)
- **mission briefing**: what the planner gathers from the record, the specification and the library for one rung. (b73) **new:** in the manifest it is the field `briefing`, a list of keys for `facts-extract.sh`, with one reason for each key.
- **nine steps**: the order in which the evidence on a fork is gone through. (r5-6)
  1. what the mathematics says;
  2. what each path does today, measured;
  3. what the specification says, under every spelling;
  4. what the library does in the same family;
  5. where the designers departed from Java;
  6. what peer languages and their implementations do;
  7. what the commits say;
  8. what follows from the curator's principles in POSITIONS;
  9. the decision, the coordinator's or the curator's.

  Steps 3, 5 and 7 give the team's word, 4 the library, 6 the peers. The order gives nothing precedence. `SKILL.md` says when the peers weigh. The curator knows the term: "Fable after the nine steps" (`f9784ac0-3126`).
- **re-approval rows**: earlier decisions that go to the curator again. They are parked in PLAN, "Off the path, parked". **new:** that section says that none of them takes priority but R-41, which belongs to the switch-over's design. (r8-9)
- **wall**: a failure that blocks the next step of a phase. It can come from the run of any worker, a probe's, a ladder's or a rung's. (r15)
- **resident compiler**: a Java process in the background that serves Fortress commands, as Scala 2's `fsc` did. (r18)

## 2. Files of the batch

| What | Where | Old place |
|---|---|---|
| Script | `C/climb-batch-workflow.js` | b3 |
| Manual | `C/climb-batch-workflow.md` | b3 |
| One section of the manual | `facts-extract.sh 'doc:explorations/coordinator/climb-batch-workflow.md#<heading>'` (the script lies in `T`) | b11 |
| Instructions of the roles | `C/batch-roles/`, one file each | b3 |
| Batch record | `C/CLIMB-BATCH-<N>.md` | b14 |
| Fable's review of the record | `C/evidence/`, no line in INDEX. Last name used: `climb-batch-45-fable-review.md` (the name is **new**) | b65 |
| Landing record | `explorations/compile-ladder/climb-batch-<N>/RECORD.md` | b142 |
| Post-batch review | `explorations/reviews/batch-<N>-review.md`, with a section "For the curator" and a "list for the next planning" (**new**) | |
| Territory map | `C/map/` | b73 |
| The plan | `C/PLAN.md`: the phases and the parked items. Finds of a run that are no gap in the tree go on its "list for the next planning" | r3, b59 |
| Guide to a rung's phase | `C/process-engineering/record-growth/rungs-classification.md` | b64 |
| Landed rungs by phase | `C/process-engineering/record-growth/rungs.csv` | b141 |

Headings of the manual that the coordinator needs: "Preparing a batch record", "Before the launch", "A resume", "While the merged tree is worked on", "After the landing: the coordinator's routing". (b72, b98, b106, b121; the first and the fourth are **new**)

## 3. The stages of a run, in their order (b5-9)

1. The rungs side by side: worker, then skeptic, then a judge and a repair where needed.
2. The gather.
3. The gate. Beside it the record's writer, and after that the merged-diff review.
4. Where needed, judges and repairs, round after round until the gate is green.
5. The landing stage, with the push.

Each run of a batch goes through all of this, and then through every step after the landing. (b11, approved with draft 214)

- A batch ends without landing only where a judge rules that the curator has to decide, where a judge drops a rung, or after eight rounds. (b98) **new:** the script itself stops if a role returns nothing after three attempts, or at a usage limit (the manual, "An agent that comes back with nothing").
- The first ruling of a judge runs on Opus, the second on the same rung or the same merged tree on Fable (`judgeTier` in the script). (b80)
- A judge rules when worker and skeptic disagree, when a worker says that it can't go on, when the gate is red, and when the merged-diff review finds a fault in the code. (b81-84) It can clear a red line with evidence, and then nothing runs again for it. (b85)
- The merged-diff review happens once in each run. (b97)

## 4. Before the launch: who does what

- **The planner** (an Opus worker) writes the batch record and the manifest, the briefing of each rung and its `phase`, the phase of PLAN that the rung serves. The record names the rungs that can move up into each run. (b14, b17, b59, b64, b73)
- **Before the planner,** a reviewer of the code that PLAN's next target needs changed. It gives two lists: decisions made at more than one decision site, and work whose design needs a probe. The probes run before the planning. (b52-56)
- **Fable** reviews the record, with a go in advance, in place of the curator's reading. Its questions count as the record's. (b65) **new:** it edits the record in place, one reason for each change, and the coordinator reads the diff (the manual, "Preparing a batch record").
- **`landsOnlyWith`**: field of the manifest that names the rung without which a rung can't land. (b61) **new:** it ties only the landing. The worker builds on the base, without the other's change. A rung can't build on a rung of the same run. (the manual, "The manifest and the scatter"; PLAN, "The principle for the batches")
- Finished patches that can change each other's results: one worker puts them on one tree, a commit for each patch and a test for each place where they meet. (b62)
- A rung moves up from a later run only into a run that has not started, only if it builds on nothing that hasn't landed, and changes no file that a rung of that run changes. (b59)
- **The coordinator** builds the base once, in a worktree of its own (`args.baseBuild`), where nobody compiles or runs afterwards. Every rung's worktree is copied from it. (b72) **new:** the path is `/home/user/fortress-base<N>`; the commands are in the manual, "Before the launch", step 2.
- **The line for the curator:** `description` in the script's `meta`, one line, new for each run, in the launch commit. It names the batch and the run, and says in plain words what the run changes. The example: "Climb batch <N>, run 2 of 3: ten repairs of pairs, sizes and fields". His app shows the script's file name as the title of every run. (b60) **new:** the manifest's own script writes the line, and `T/workflow-scenarios.js` refuses a line that is missing or another run's.
- **The check-in file:** `<scratchpad>/batch<N>/checkins.txt`. The boot note names it before the launch. After the launch the coordinator writes the run's ID and the ID of each armed check-in into it. If an ID is lost, the tool `list_triggers` finds the check-in. (b104)
- **new:** free disk before the launch: 1.5 GB for each rung and 4 GB for the main tree. The script asks and stops under it.
- **new:** the launch: `Workflow({scriptPath: 'explorations/coordinator/climb-batch-workflow.js', args: {base: '<full hash>', baseBuild: '/home/user/fortress-base<N>'}})`. It takes `lanes`, 4 if nothing is given. (the manual)

## 5. While it runs

- `T/run-status.sh <run>` prints two lines. The first: how many agents are done, which are at work, and when each last wrote. The second: the free disk, the machine's last start, the backup's last pass. This is the form for a check-in. (b102)
- `T/run-status.sh <run> --long`, for a boot, adds a line for each agent: the beginning of its result if it is done, else how many seconds ago it last wrote. Whole results are in the run's journal; `references/delegating.md` says where. (b102)
- At a boot the coordinator first reads the batch record's sections for the curator. `SKILL.md`, "The boot", step 5, sends it to this place. (b102)
- The rungs work in their own worktrees. From the gather on, the run works in the main tree. (b103)
- At its first start, the gather stops if the main tree holds a change. Untracked files under `explorations/` don't count. (b103)
- Until the gather starts: commits in the main tree by named paths, and an immediate push, as always. From its start until the batch's push: no change there, the boot note included, and no push of `main` from any tree. The landing stage pushes. A compaction waits for that push. (b103)
- Workers push to branches `wip/…`. Such a branch holds only what `main` is to hold (`fortress-repo`, `references/committing.md`). (b105)
- After a process stop or at the usage limit: `references/delegating.md`, "Interrupts and process stops", then the manual, "A resume". (b106) If a role's file or the script stopped the batch, the coordinator mends it and resumes. (b98)

## 6. After the landing

**What lets a batch land:** `T/ledger.py landing-check BASE` reports no finding. The record's writer and the merged-diff review mend what it finds, inside the run. (b110)

**The result of the run** gives `pushHeld`, true or false, and `heldBy`, the list of reasons. (b112) **new:** what can stand in `heldBy`: a step that can't be undone; a step that still acts against a decision after the repairs; a red line that the judge let pass without a word on it; code that changed after the gate and that no run tested. A point to report alone doesn't hold the push. (the manual, "While the merged tree is worked on"; `holdState` in the script)

**If the push is held:** steps 1 to 3 below at once, on the local commits. Waiting: the push, the parts of step 3 that need the pushed hashes, and step 4, whose workflow pushes `main` itself. The commit of the review goes out with the push. The rule for who lifts the hold is in the purposes file, 18, with what contradicts it. (b112-117)

**The steps, in this order:**

1. `T/sweep-tasks.py --delete` removes the agents' to-dos from the session's shared list. If another workflow still runs, add `--running`: it then removes only the finished ones. (b119) **new:** without `--delete` it only counts.
2. One line for each decision that landed, to the curator. (b120)
3. One Opus reviewer, which only reads. (b121-137) What it is asked today:
   - the landed changes against the decisions on record and the library's way;
   - what the agents missed, by kind;
   - the briefing: its cost, and how many of the agents that had one read it at all (b74);
   - what was measured again;
   - the routing check (the manual, "After the landing: the coordinator's routing");
   - for each new or higher row of the checker count's table, the edit of a rung that caused it (b91);
   - each line of the team's tests that a rung rewrote to keep its checked value, before and after (b92);
   - each file outside a rung's section that a repair touched, in the section "For the curator" (b79);
   - the faults that the merged-diff review found and the repair left (b97);
   - each decision site that a rung added for a thing that is decided elsewhere, as work in the list for the next batch (b131);
   - the cost, in three spans;
   - if the push is held, a last line that names each landed change that must not reach `main`, or says that there is none (b121).
4. When the review is committed: the record-landing workflow, `T/record-landing/record-landing.js`, with its `README.md`. (b138) **new:** the call: `Workflow({scriptPath: '/home/user/fortress/explorations/coordinator/tools/record-landing/record-landing.js', args: {batch: '<N>', base: '<BASE>', landing: '<LANDING>'}})`. A run that stopped after the record's push goes on with `late: true`.
5. `rungs.csv` (below).

**The three spans of the cost.** The coordinator gives the reviewer each as two times, read from the commits and the workflow journals. (b121-127)

- landing work of the batch before: from that batch's last commit to the end of its record-landing workflow;
- preparation: from then to the launch of this batch;
- run: from the launch to the batch's last commit, pushed or not.

A span is `T/spend.py` from its start less `T/spend.py` from its end, over the same folders. A transcript counts in the span in which it last changed. (b127)

`python3 T/batch-measures.py <folder>...` prints: tokens written by role; each worker's builds; tokens written again after a prompt cache ran out; tokens written on each rung after its first skeptic. These explain the span of the run and don't replace it. The folders are those of the batch's runs, and of earlier batches to compare: `~/.claude/projects/-home-user-fortress/<session>/subagents/workflows/<run>/`. (b129)

**What the record-landing workflow does by itself:** FACTS, POSITIONS, INDEX, PLAN and the review queue in line with the landing, committed and pushed; the orientation workflow in update mode, which writes `fortress-repo`'s `revival-changes.md` anew where the landing touched it; the skill writer on the sentences of `fortress-repo` that the landing made false, a cold read, the fixes; the page of `fortress-repo` changes; the revival page. No step of the coordinator comes between. (b138) All in the README, "The skill update" and "The revival page".

**While it runs** the coordinator starts no writer task of its own on `fortress-repo`. (b138) **new:** nor does it write the files that the workflow writes (the README, "Running it").

**What comes back, and whose it is:** (b138, b140)

- `line`: one line for the curator, with the commits and the link of the page of `fortress-repo` changes, then the revival page's commit and version. The coordinator sends it by `SKILL.md`, "Quiet times" and "The curator's role and decisions". If no sentence of the skill became false and the orientation judge didn't run, the line names only the revival page.
- `stopped`: where and why it stopped. What to do: the README, "Landing its result" or "The revival page". A refused push leaves the commits on the local `main`.
- A page that an agent couldn't publish: the line names its files and URL, and the coordinator publishes it by that URL.
- New rules that the writer proposes: `writer-1.md` and `writer-2.md` in `explorations/compile-ladder/climb-batch-<N>/skills/`. The coordinator takes or drops each. What it takes goes to its own skill writer (`references/skill-rewrite.md`, "The method"). What it drops, it names with the reason in one line, in the message that carries `line`.
- Held sections of the orientation update: `queue.md`, in `explorations/compile-ladder/climb-batch-<N>/orientation/`. The coordinator decides them.
- The changes of POSITIONS: told to the curator by `SKILL.md`, "Quiet times".
- The workflow's commits on `main`: the coordinator reads them. Once this has gone well, only the changes to FACTS and POSITIONS.

**`rungs.csv`:** after the workflow has ended, look at its last rows. If the landed batch has none, add one for each rung that landed, and commit and push the file by its path. Header: `batch,landing_commit,landing_utc,rung,phase,label`. The rungs: those that `RECORD.md` says were applied, less those under "Not landed". `phase` and the title, as the label, from the manifest. Commit and time: the batch's last commit. The curator's widget on the phone reads this file. (b141-144; header and widget are **new**, from `rungs-classification.md`)

## 7. Gate and counts

- Until the switch-over lands, the gate of every batch reports both numbers, and a rise turns no gate red. (b89; P-39)
- **new:** the stage of the checker count turns the gate red in three cases: a crash line of the checker that no rung announced in `expectedCheckerCrash`, a table with no sum, an instrumented copy of the checker that no longer matches the source. (F-53)
- An output that the base already varies from run to run becomes a row of the gap ledger, and so does one that a rung can't explain. (b96)

## 8. Planning the road

- `C/PLAN.md` holds the phases and the parked items. Questions are in `C/review-queue.md`, each with the work that needs its answer. (r3)
- The order in which he is asked, and the three principles: `SKILL.md`, "The curator's role and decisions". The form of an ask: `SKILL.md`, "An ask"; its item 2 is the primer. (r13, r17)
- What the cause of a wall can be: a new row of the gap ledger; a known row, if the reduced program shows that row's gap; or a fault of the run that named it, such as a step that its script left out. The last is no wall. (r15)
- P-148: the checker's speed comes right after its correctness. P-150: no resident compiler. F-234: starting Java anew for the commands that workers type costs too little of their time, at most 1.8 %. The commands: `bin/fortress`, `harness-one.sh`, `junit.sh`. (r18; the number is **new**, from F-234)
- **new:** P-150 lets the gate's last step compile about 500 programs in one Java process for each library.
- The parked research needs no go. A new deliverable does. (r19)
- Work that needs the curator's own machine is parked. (r20)
- Decisions that a plan meets: P-204 (one place for each decision of the compiler), P-205 (a complex rung starts from a design), P-207 (the rungs of a batch are fixed), P-33 (the phases and their order), P-210 (the team's work is kept). (**new** as numbers)

## 9. What other texts look for in these parts

If one of these headings goes, the pointer has to change with it. Counts are of lines outside the skill, from `rewrite/cited.md`; more are in the skill itself.

- `references/batch.md`: "The go" (4: the manual, the review queue), "The workflow" (2), "The roles" (4), "The checker count and the distance" (3: PLAN and two test keys), "While it runs" (1: `T/ledger-pass/README.md`), "The landing" (14: BOOT, the manual, the record landing's README and others, some with "step 2" or "step 4").
- By number: "The landing", step 1 is named in the header of `T/sweep-tasks.py` ("the first step of a landing"); step 2 in the manual and the record landing's README; step 4 in that README, twice.
- Older entries of the review queue cite "Reserved points and repairs", which is "Points to report and repairs" today.
- `SKILL.md`, "The boot", step 5: loads this part if a batch runs, and reads "what its "While it runs" names".
- `SKILL.md`, "The parts": `road.md` is there "for the order of the curator's questions, a fork, a failure to put into PLAN or into a batch's target, idle time, or a plan to make the workers' commands faster".
- `references/record.md` points to `batch.md` for the record's writer and for the record-landing workflow.
- `references/road.md` has one section, "Procedures". No other file cites it by heading.
- The old headings of `batch.md`: "The go" (b49), "The workflow" (b67), "The roles" (b76), "The checker count and the distance" (b87), "Points to report and repairs" (b94), "While it runs" (b100), "The landing" (b108).
