# Running and reviewing a batch

The batch workflow is `explorations/coordinator/climb-batch-workflow.js`, with its manual, `climb-batch-workflow.md`, beside it. Each role's instructions are its file in `explorations/coordinator/batch-roles/`. The stages run in this order:

1. The rungs, side by side: worker, then skeptic, then a judge and a repair where needed.
2. The gather.
3. The gate. At the same time the record's writer works, and then the merged-diff review.
4. Where needed, the judges and the repairs, round after round until the gate is green.
5. The landing stage.

Each run goes through these stages and then every step of "The landing". Read a section of the manual when your work reaches it: `facts-extract.sh 'doc:explorations/coordinator/climb-batch-workflow.md#<heading>'`.

**batch record**
: `explorations/coordinator/CLIMB-BATCH-<N>.md`, written by the planner before the launch. Its rung sections are the workers' briefs; its other sections are for the curator.

**manifest**
: Batch record's first section, "The manifest, rung by rung", written by the planner: one entry for each rung, with its fields.

**base**
: Commit that the batch starts from.

**gather**
: Stage that merges onto `main` the rungs that their skeptic or a judge passed, one commit each, and builds the merged code.

**record's writer**
: Agent that writes what the merged rungs found into the record, and writes the landing record, `RECORD.md`.

**merged-diff review**
: Review of the gathered diff, the record and the points to report.

**repair round**
: One round of fixes on the merged tree, after the merged-diff review or the gate.

**landing stage**
: Last stage, which commits the gate's results, checks microGPT under walk and pushes.

**point to report**
: Kind of change or finding that the batch record names (`fortress-repo`, its records part), such as a model line beyond the approved ones.

**revival page**
: Page that tells where the revival stands: `explorations/coordinator/process-engineering/revival-story.md` and its rendered `revival-story.html`, published at the URL that `explorations/coordinator/tools/revival-page/update.py` names, with a GitHub Pages copy under `docs/revival-story/`.

**checker count**
: Errors that the compiled checker reports on the interpreter's library, up to each component's first error.

**distance**
: All the compiled checker's errors on the interpreter's library, which must reach zero before the switch-over, the move of the compiled path onto the interpreter's library. The gate's distance stage counts them (`explorations/coordinator/tools/distance/run.sh`), and FACTS holds the current value.

## The go

- Launch the batches in PLAN's order, each on the curator's go, once the batch before it has landed and its own batch record has no open question, apart from one taken at its default (below). In the message that asks for the go, list each default that the batch lands and each piece of the team's code that it deletes.
- Before a batch is planned, have the code that PLAN's next target needs changed reviewed for its quality and its architecture. Ask the reviewer for two lists:
  - each decision that the compiler makes at more than one decision site ("The landing", step 3);
  - the work whose design needs a probe.

  Run the probes, then give the planner the review and their results. A rung that brings a decision into one place comes before a rung that builds on it. The two share a batch only by the rule for a pair of rungs, below.
- Have the planner plan each batch toward PLAN's next target: the next result that its phases set. Name the target in its brief. Have the batch record say how the batch moves toward it. The post-batch review's list for the batch after is an input to the plan, not its target.
- Pack the batch record with all the well-defined work on PLAN's road that moves the project forward and can merge. Work is well defined when its decisions are taken.
- The batch's launch fixes its rungs. Until then, the batch record's reviews may change them. If a rung leaves a run that has not started, move a rung of a later run into its place, also after the batch's launch. The moved rung builds on no rung that has not landed, and changes no file that a rung of this run changes. If none fits, launch the run without one. Have the batch record name the rungs that can move into each run. Add no rung to a run that has started. For what a run finds, add no rung and no further run. The next planning weighs each finding against all the other work. A resume after a stop is no further run. A finding that the batch's own rungs do not repair becomes a ledger row if it is a gap in the tree. Otherwise, it becomes a line of PLAN's "list for the next planning".
- Before you launch each run, replace the last run's `description` in the batch script's `meta` with one line for this run, in the launch commit. The line names the batch and the run, and says in plain words what the run changes. An example: "Climb batch <N>, run 2 of 3: ten repairs of pairs, sizes and fields". In the curator's client, every run's entry has the script's file name as its title, so the curator learns only from this line which batch runs.
- A new deliverable still waits for its go (`SKILL.md`, "The curator's role and decisions"). Work that is not well defined, or that would put the batch's merge at risk, waits for a later planning. Two rungs put it at risk if their edits do not merge cleanly. If a rung needs another's result, or two rungs change one behaviour in different ways, put them in one batch only with the manifest's `landsOnlyWith`. It names the rung that a rung cannot land without.
- If two finished patches can change each other's results, have one worker put them on one tree before the launch. The worker makes a commit for each, and a test for each place where they meet.
- If a question that the batch record raises is the curator's to decide (`SKILL.md`), take its recommended default, and launch. Otherwise decide it. A question that is the curator's goes in the review queue, with the batch as the work that needs it. If that default would reverse a decision of the curator, hold that batch, and launch the repair batch (`explorations/coordinator/REPAIR-BATCH.md`) in its place.
- Have the planner give each rung of the manifest a `phase` field. The field names the phase of PLAN that the rung's work moves forward. The planner chooses it by the guide in `explorations/coordinator/process-engineering/record-growth/rungs-classification.md`.
- Have one Fable review read each coming batch record before the launch, with a go in advance. It is written for the curator in place of reading the record. Treat its questions as the batch record's. The review's file goes in `evidence/` beside the batch record, and gets no INDEX line.

## The workflow

- Between batches, improve the script, the manual and the roles' files where a batch showed a problem.
- Keep in a role's file only the batch's own: the role's task, inputs and outputs, and who builds, checks, commits and pushes. Every other rule of how a worker works belongs to `fortress-repo`. Before you cut such a rule from a role's file, check that `fortress-repo` holds it and that the role's agent loads it.
- Let every step spend the fewest workers that it needs. Unless a role has its own reason, have its file ask for no build, suite or measurement that another stage ran on the same code.
- Build the base once, yourself, in a worktree where nobody compiles or runs (`args.baseBuild`; the manual, "Before the launch"). Every rung worktree is seeded from it, never built clean.
- Let the planner give each rung its mission briefing, from the territory map (`explorations/coordinator/map/`), in neutral words: "the decisions on record", not the curator's name. Require no answers from the worker about how it searched.
- At each landing, report the share of briefed agents that read the briefing at all. Aim for all of them. By the brief's order, none reads it in its first turn.

## The roles

- The skeptic looks for faults in a rung's result, and repairs them itself.
- If the specification, the library or a decision on record settles how to repair a fault, the repair lands. It lands also where it reaches a point to report, or a file that the rung's section does not name. The post-batch review's section "For the curator" lists such a file.
- A judge rules in these cases. The first ruling runs on Opus, a second on the same rung or tree on Fable (`judgeTier`):
  - worker and skeptic disagree;
  - a worker reports that it cannot go on;
  - the gate is red;
  - the merged-diff review finds a fault in the code.
- The gate's judge can rule that a line that made the gate red shows no fault. It gives its evidence, and nothing runs again for that line.

## The checker count and the distance

Until the switch-over lands, the gate of every batch reports the checker count and the distance. Neither number turns the gate red.

- The post-batch review ties every new or risen row of the count's table to a named rung edit.
- It lists each line of the team's tests that a rung rewrote to keep its checked value, with its before and after.

## Points to report and repairs

- A point to report that can be undone does not stop the batch, which lands with the point's default (`SKILL.md`, "Landed, then asked"). Its push can still be held ("The landing"). A point that is no decision becomes a ledger row, such as an output that a rung cannot explain or that the base already varies from run to run.
- A fault in the code that the merged-diff review found and the repair round left does not stop a batch whose gate is green. Give it to the post-batch reviewer, for the list that the next planner reads. The merged-diff review happens once in each run.
- Everything broken gets repaired: a red gate goes to a judge and a repair, and then to the next gate, until it is green. A batch ends without landing only where a judge rules that the curator has to decide, or drops a rung, or after eight rounds. Put such a batch to the curator at once, as a hold. If a role's file or the script stopped it, and no question of the curator's, mend that and resume the run (the manual, "A resume").

## While it runs

- At a boot, read the batch record's sections for the curator. Then run `explorations/coordinator/tools/run-status.sh <run> --long`, with the run's ID from the check-in file (below). For an agent that has finished, it prints how the result begins. For any other agent, it prints how many seconds ago the agent last wrote. The whole results are in the run's journal (`references/delegating.md`). At a check-in, run it without `--long`. It then prints two lines. The first says how many agents are done, which are at work, and when each last wrote. The second gives the free disk space, the machine's last start and the backup's last pass.
- The rungs work in their own worktrees. From the gather on, the batch works in the main tree. At its first start, the gather stops if that tree holds a change, untracked files under `explorations/` excepted. Until then, commit there as usual, by named paths, and push at once from there. From the gather's start until the batch's push, change nothing there, the boot note included. In that time, push `main` from no tree: the landing stage pushes it. A compaction ask waits for the push.
- Before the launch, name the check-in file in the boot note: `<scratchpad>/batch<N>/checkins.txt`, where `<N>` is the batch's number. After the launch, write the run's ID and each armed check-in's ID in that file. If the scratchpad loses a check-in's ID, find the check-in again with `list_triggers`.
- Workers push to their own `wip/` branches as they go. A branch holds only what `main` is to hold (`fortress-repo`, its committing part).
- If a process stop or the usage limit ends the run, resume it by `references/delegating.md`, "Interrupts and process stops", then the manual, "A resume". The limit drops no rung.

## The landing

A batch lands only when `ledger.py landing-check BASE` reports no finding. The record's writer and the merged-diff review repair what it finds.

If the batch's result gives `pushHeld` true, take steps 1 to 3 at once on the local commits. Only these wait: the push, the parts of step 3's routing check that need the pushed hashes, and step 4, since the record-landing workflow pushes `main` itself. `heldBy` lists the reasons:

- If each reason is a point to report that can be undone and does not act against the curator's word, this is the standing go. When the last line of step 3's review names no change, push the batch. When it names one, put it to the curator as a hold, and push only after the curator's go.
- If any reason is another one, put it to the curator as a hold, and push only after the curator's go.

The review's commit goes with that push. Then run step 4.

1. Sweep the batch agents' to-dos from the session's shared task list: `explorations/coordinator/tools/sweep-tasks.py --delete`. If another workflow still runs, add `--running`, which removes only the completed tasks. The agents write these to-dos themselves, and the harness shows the whole list to every agent.
2. Name each decision that landed in one line.
3. Have one Opus reviewer, which only reads, check the landed changes against the decisions on record and the library's way; measure misses by kind, the briefing's use and cost, and re-measuring; and run the routing check (the manual, "After the landing: the coordinator's routing"). If the batch's push is held, have the reviewer end its review with one line. The line names each landed change that must not reach `main`, or says that there is none. Have the review's section on cost count the tokens written in three spans, each on its own. Give the reviewer each span as two times, read from the commits and the workflow journals:

   - the landing work of the batch before: from that batch's last commit to the end of its record-landing workflow;
   - the preparation: from then to the launch of the batch under review;
   - the run: from that launch to the batch's last commit, pushed or not.

   Have the reviewer count a span as `spend.py` from its start less `spend.py` from its end, over the same folders. A transcript then counts in the span where it last changed.

   Give the reviewer also the folder of each Workflow run of the batch, `~/.claude/projects/-home-user-fortress/<session>/subagents/workflows/<run>/`, and those of earlier batches to compare. Have the reviewer run `python3 explorations/coordinator/tools/batch-measures.py <folder>...` on them. It prints the tokens written by role, and each worker's builds. It also prints the tokens written again after a prompt cache expired, and those written on each rung after its first skeptic. These numbers explain the span of the run. They do not replace it.

   Have the reviewer report each decision site that a rung added for a thing that code elsewhere already decides. The reviewer puts each in its list for the batch after. Each is work that moves the decision into the place that already makes it. The compiled path then keeps one place for each decision, not special cases. A decision site is code that chooses one of these:

   - a value's representation, or a boxing;
   - a mangled name, or a naming-table entry;
   - a dispatch arm;
   - a rewrite that the class loader makes;
   - the code that a `builtinPrimitive` binding is compiled to.
4. After the post-batch review is committed, run the record-landing workflow (`explorations/coordinator/tools/record-landing/README.md`). It brings FACTS, POSITIONS, INDEX, PLAN and the review queue in line with the landing. Its Land stage, the step that lands its commits on `main`, also pushes them. Then it runs the orientation workflow in update mode itself, on the entries that the landing added or changed. The orientation workflow writes new text for each section of `fortress-repo`'s `revival-changes.md` that these entries touch. Next, the workflow has the skill writer install the sections that the orientation judge accepts. The writer also brings in line the sentences of `fortress-repo`'s `SKILL.md` and other parts that the landing's changes to FACTS and POSITIONS made false, and no others. A new rule, or a change of a rule's meaning, is not made in the workflow: the writer lists it for you in its reports, `writer-1.md` and `writer-2.md` in `explorations/compile-ladder/climb-batch-N/skills/`. After the workflow ends, judge each such rule on its merits: what it protects against what it costs, its ground, and whether the skill already covers it. Then take it or drop it. Give the rules that you take to your own skill writer. They land after their cold read and the writer's fixes (`references/skill-rewrite.md`, "The method"). Name the rules that you dropped, with their reasons, in one line of the message that sends the curator the one line for the page of `fortress-repo` changes (below). The workflow runs a cold read of the writer's changes, and the writer fixes its flags. Then it has a worker update the page of `fortress-repo` changes (`references/skill-rewrite.md`, "The method", step 7), and pushes the writer's commits, as its Land stage pushes the record's. Last, if every push went through, it updates the revival page with `update.py`, commits and pushes the files that the script names, and republishes the page. No step of yours comes between. Its result gives one line: the commits and the link of the page of `fortress-repo` changes (the README, "The skill update"), then the revival page's commit and version (the README, "The revival page"). If the landing made no sentence of the skill false and the orientation judge did not run, no writer starts, and the line names only the revival page. While the workflow runs, start no skill-writer task of your own on `fortress-repo`.

   Then read the workflow's commits on `main`, as the README's "Landing its result" says. If the result's `stopped` is set, take the step that the README gives for it there, or, for the revival page, in "The revival page": a stopped push leaves the commits on the local `main`, for you to push or take off. If a page's agent could not publish, the line names that page's files and URL: publish them yourself by that URL. Decide each held section of the orientation update, in its `queue.md`, as any decision: only one that is the curator's goes in the review queue. Ask whether you would have done anything differently. Tell the curator of its POSITIONS changes as `SKILL.md`, "Quiet times", says. Send the curator the one line for the page of `fortress-repo` changes (`SKILL.md`, "The curator's role and decisions") when "Quiet times" allows: while the curator is away, hold it with the reports of skill changes. Once the reviews show the workflow sound, read only its changes to FACTS and POSITIONS.
5. After the record-landing workflow ends, read the last rows of `explorations/coordinator/process-engineering/record-growth/rungs.csv`. If the file holds no row of the landed batch, append one row for each landed rung, in the form of the header. Commit and push the file by its path. Take the values from these places:
   - the rungs: the landing record that the record's writer writes, `explorations/compile-ladder/climb-batch-<N>/RECORD.md`, its rungs applied, less those under "Not landed". Not every rung in the manifest lands;
   - each rung's `phase`, and its title as the label: the manifest;
   - the landing's commit and UTC time: the batch's last commit.
