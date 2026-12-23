# Running and reviewing a batch

The batch workflow is `explorations/coordinator/climb-batch-workflow.js`, with its manual, `climb-batch-workflow.md`, beside it. Each role's instructions are its file in `explorations/coordinator/batch-roles/`. The stages run in this order:

1. The rungs, side by side: each has its worker, then its skeptic. A judge and one repair follow only where the two cannot settle a point.
2. The gather.
3. The gate. Beside it work the record's writer and, after that, the merged-diff review.
4. The judges and the repair of the merged tree, where they are needed.
5. The landing stage.

Read a section of the manual when your work reaches it: `facts-extract.sh 'doc:explorations/coordinator/climb-batch-workflow.md#<heading>'`.

**batch record**
: `explorations/coordinator/CLIMB-BATCH-<N>.md`, written by the planner before the launch. Its rung sections are the workers' briefs; its other sections are for the curator.

**manifest**
: Batch record's first section, "The manifest, rung by rung", written by the planner: one entry for each rung, with its fields.

**base**
: Commit that the batch starts from.

**gather**
: Stage that merges the approved rungs onto `main`, one commit each, and builds the merged code.

**record's writer**
: Agent that brings FACTS, the ledger, PLAN, the specification's sentences and `RECORD.md` in line with what landed, beside the gate.

**merged-diff review**
: Review of the gathered diff, the record and the points to report. It starts when the record is written, still beside the gate.

**repair round**
: One round of fixes after the merged-diff review or the gate.

**landing stage**
: Last stage, which puts the gate's tables in place, runs microGPT's check under walk and pushes.

**point to report**
: Kind of change that a batch record names for the curator's review, such as a model or APL line beyond the approved ones, or an interpreter output that a rung cannot explain.

**revival page**
: Page that tells where the revival stands: `explorations/coordinator/process-engineering/revival-story.md` and its rendered `revival-story.html`, published at the URL that `explorations/coordinator/tools/revival-page/update.py` names, with a GitHub Pages copy under `docs/revival-story/`.

**checker count**
: Errors that the compiled checker reports on the interpreter's library, up to each component's first error.

**distance**
: All the compiled checker's errors on the interpreter's library, which must reach zero before the switch-over, the move of the compiled path onto the interpreter's library. The gate's distance stage counts them (`explorations/coordinator/tools/distance/run.sh`), and FACTS holds the current value.

## The go

- Launch the batches in PLAN's order, each on the curator's go, once the batch before it has landed and its own batch record has no open question, apart from one taken at its default (below).
- Before a batch is planned, have the code that PLAN's next target needs changed reviewed for its quality and its architecture. Ask the reviewer for two lists:
  - each decision that the compiler makes at more than one decision site ("The landing", step 3);
  - the work whose design needs a probe.

  Run the probes, then give the planner the review and their results. A rung that brings a decision into one place comes before a rung that builds on it. The two share a batch only by the rule for a pair of rungs, below.
- Have the planner plan each batch toward PLAN's next target: the next result that its phases set. Name the target in its brief. Have the batch record say how the batch moves toward it. The post-batch review's list for the batch after is an input to the plan, not its target.
- Pack the batch record with all the well-defined work on PLAN's road that moves the project forward and can merge. Work is well defined when its decisions are taken.
- The launch fixes the rungs. Until then, the batch record's reviews may change them. After the launch, add no rung and no further run for what a run finds. The next planning weighs each finding against all the other work. A resume after a stop is no further run. A finding that the batch's own rungs do not repair becomes a ledger row if it is a gap in the tree. Otherwise, it becomes a line of PLAN's "list for the next planning".
- A new deliverable still waits for its go (`SKILL.md`, "The curator's role and decisions"). Work that is not well defined, or that would put the batch's merge at risk, waits for a later planning. Two rungs put it at risk if their edits do not merge cleanly. If two rungs change one behaviour two ways, or one needs the other's result, one must land only with the other (the manifest's `landsOnlyWith`).
- Only if the pieces of a batch may interact, have one worker put all their patches on one tree before the launch. The worker makes a commit for each, and writes tests for the places where they meet.
- A rung whose patch a probe has finished says `finishedPatch: true` in the manifest, and repeats nothing of the probe (the manual, "Preparing a batch record").
- If a question that the batch record raises is the curator's to decide (`SKILL.md`), take its recommended default, and launch. Otherwise decide it. A question that is the curator's goes in the review queue, with the batch as the work that needs it. If that default would reverse a decision of the curator, hold that batch, and launch the repair batch (`explorations/coordinator/REPAIR-BATCH.md`) in its place.
- Have the planner give each rung of the manifest a `phase` field. The field names the phase of PLAN that the rung's work moves forward. The planner chooses it by the guide in `explorations/coordinator/process-engineering/record-growth/rungs-classification.md`.
- Have one Fable review read each coming batch record before the launch, with a go in advance. It is written for the curator in place of reading the record. Treat its questions as the batch record's. The review's file goes in `evidence/` beside the batch record, and gets no INDEX line.

## The workflow

- Between batches, improve the script, the manual and the roles' files where a batch showed a problem.
- Keep in the roles' files only what is the batch's own:
  - each role's task, its inputs and its outputs;
  - who builds, checks, commits and pushes.

  Every other rule of how a worker works belongs to `fortress-repo`, so that each rule has one place. Before you cut a rule from a role's file, check that `fortress-repo` holds it and that the role's agent loads `fortress-repo`.
- Let every step spend the fewest workers that it needs.
- Build the base once, yourself, with both libraries, in a worktree where nobody compiles or runs (`args.baseBuild`; the manual, "Before the launch", step 2). Every rung worktree is seeded from it (`explorations/coordinator/tools/seed-worktree.sh`), never built clean.
- Unless a role's file asks for it, no stage repeats another stage's build, suite or measurement of a code state. No agent reads again a log that has not changed.
- Let the planner give each rung its mission briefing, from the territory map (`explorations/coordinator/map/`), in neutral words: "the decisions on record", not the curator's name. Require no answers from the worker about how it searched.
- At each landing, report the share of briefed agents that read the briefing at all. Aim for all of them. By the brief's order, none reads it in its first turn.

## The roles

- The skeptic attacks a rung after its worker, and mends what it finds itself.
- A settled fix, one that a source settles, lands. It lands also where it reaches a point to report or a file outside the rung's section of the batch record. The post-batch review's section "For the curator" lists such a file.
- On a rung, a judge rules on a point that worker and skeptic cannot settle, or on a worker's stop. On the merged tree, a judge rules on a red gate, and on what the merged-diff review finds wrong in the code.
- The gate's judge clears a red line that it can show to be no fault. For such a line, nothing changes and nothing runs again.
- The first ruling runs on Opus, a second on the same rung or tree on Fable (`judgeTier`).
- No batch compares the printed outputs of the suites' test programs.

## The checker count and the distance

Until the switch-over lands, the gate of every batch reports the checker count and the distance. Neither number turns the gate red.

- The post-batch review ties every new or risen row of the count's table to a named rung edit.
- It lists each line of the team's tests that a rung rewrote to keep its checked value, with its before and after.

## Points to report and repairs

- A reversible point to report does not hold the batch. The batch lands with the point's default. If the point is consequential, such as a line of microGPT, its question also goes in the review queue. A point that is no decision, such as an output that a rung cannot explain, becomes a ledger row.
- An output that the base already varies from run to run, with the test's verdict unchanged, is a ledger row.
- What the merged-diff review found, and the repair round did not mend, does not hold a batch whose gate is green. Give it to the post-batch reviewer ("The landing", step 3). The reviewer puts it in the list for the batch after: the part of its review that the next planner reads. The merged-diff review happens once in each run.
- After a repair, only what it can change runs again. The script decides that by the changed files (the manual, "While the merged tree is worked on").
- If the gate is still red after its repair, the batch does not land, unless its judge clears every red line. Put a batch that does not land to the curator at once, as a hold.

## While it runs

- At a boot, read the batch record's sections for the curator, the run's journal (`references/delegating.md`) at the run ID in the check-in file (below), and the times of its agents' transcripts in the session's `subagents/workflows/<run>/`.
- The rungs, their skeptics and their judges work in their own worktrees, and do not read the main tree. The gather and the stages after it work there, and the gather stops if `git status --porcelain` prints anything but untracked files under `explorations/`. So until the gather starts, commit in the main tree as usual, by named paths, and push at once. From the gather's start until the batch's push, change nothing there, the boot note included: a compaction ask waits for the push. Keep `origin/main` at or behind the main tree's head, or git refuses the landing stage's push. So push `main` from no other tree. From the main tree, push nothing that the batch committed: the landing stage pushes it.
- Before the launch, name the check-in file in the boot note: `<scratchpad>/batch<N>/checkins.txt`, where `<N>` is the batch's number. After the launch, write the run's ID and each armed check-in's ID in that file. If the scratchpad loses a check-in's ID, find the check-in again with `list_triggers`.
- Workers push to their own `wip/` branches as they go. A branch holds only what `main` is to hold (`fortress-repo`, its committing part).
- If a process stop or the usage limit ends the run, resume it by the manual's section "A resume". The limit drops no rung.

## The landing

The landing check is `ledger.py landing-check BASE`, run by the record's writer and by the merged-diff review on the batch's base. It reports a row that breaks the template, an `XXX` test removed while a row that is not closed names it, a row that is not closed though a commit says it fixed it, and a FACTS or POSITIONS entry that disagrees with a row's status. A finding the base already had counts too. The record's writer clears each finding, through `rewrite`, `close` or `note`, or by a reworded entry. The merged-diff review clears any that is left in its corrections commit. So a batch lands only when the check prints nothing.

The batch workflow holds the push for the reasons that the manual gives ("While the merged tree is worked on", "The push"). Its result then gives `pushHeld` true, and `heldBy` lists them. If the batch's push is held for the curator, take steps 1 to 3 at once on the local commits. Only these wait: the push, the parts of step 3's routing check that need the pushed hashes, and step 4, since the record-landing workflow pushes `main` itself. If `heldBy` names either of these, push only after the curator's go:

- a step that cannot be undone;
- a change that still acts against the curator's word.

For every other point to report, this paragraph is the standing go. For every other reason, wait for the curator's go. If the last line of step 3's review names no change, push the batch yourself, by `fortress-repo`'s committing part. If the line names a change, put it to the curator as a hold, and push only after the curator's go. The review's commit of step 3 goes with that push. Then run step 4.

1. Sweep the batch agents' to-dos from the session's shared task list: `explorations/coordinator/tools/sweep-tasks.py --delete`. If another workflow still runs, add `--running`, which removes only the completed tasks. The agents write these to-dos themselves, and the harness shows the whole list to every agent.
2. Name each decision that landed in one line.
3. Have one Opus reviewer, which only reads, check the landed changes against the decisions on record and the library's way; measure misses by kind, the briefing's use and cost, and re-measuring; and run the routing check (the manual, "After the landing: the coordinator's routing"). If the batch's push is held, have the reviewer end its review with one line. The line names each landed change that must not reach `main`, or says that there is none. Have the review's section on cost count the tokens written in three spans, each on its own. Give the reviewer each span as two times, read from the commits and the workflow journals:

   - the landing work of the batch before: from its landing stage's last commit to the end of its record-landing workflow;
   - the preparation: from then to the launch of the batch under review;
   - the run: from that launch to its landing stage's last commit, which stands also while the push is held.

   Have the reviewer count a span as `spend.py` from its start less `spend.py` from its end, over the same folders. A transcript then counts in the span where it last changed.

   Have the reviewer report each decision site that a rung added for a thing that code elsewhere already decides. The reviewer puts each in its list for the batch after. Each is work that moves the decision into the place that already makes it. The compiled path then keeps one place for each decision, not special cases. A decision site is code that chooses one of these:

   - a value's representation, or a boxing;
   - a mangled name, or a naming-table entry;
   - a dispatch arm;
   - a rewrite that the class loader makes;
   - the code that a `builtinPrimitive` binding is compiled to.
4. After the post-batch review is committed, run the record-landing workflow (`explorations/coordinator/tools/record-landing/README.md`). It brings FACTS, POSITIONS, INDEX, PLAN and the review queue in line with the landing. Its Land stage, the step that lands its commits on `main`, also pushes them. Then it runs the orientation workflow in update mode itself, on the entries that the landing added or changed. The orientation workflow writes new text for each section of `fortress-repo`'s `revival-changes.md` that these entries touch. Next, the workflow has the skill writer install the sections that the orientation judge accepts. The writer also brings in line the sentences of `fortress-repo`'s `SKILL.md` and other parts that the landing's changes to FACTS and POSITIONS made false, and no others. A new rule, or a change of a rule's meaning, is not made in the workflow: the writer lists it for you in its reports, `writer-1.md` and `writer-2.md` in `explorations/compile-ladder/climb-batch-N/skills/`. After the workflow ends, judge each such rule on its merits: what it protects against what it costs, its ground, and whether the skill already covers it. Then take it or drop it. Give the rules that you take to your own skill writer. They land after their cold read and the writer's fixes (`references/skill-rewrite.md`, "The method"). Name the rules that you dropped, with their reasons, in one line of the message that sends the curator the one line for the page of `fortress-repo` changes (below). The workflow runs a cold read of the writer's changes, and the writer fixes its flags. Then it has a worker update the page of `fortress-repo` changes (`references/skill-rewrite.md`, "The method", step 7), and pushes the writer's commits, as its Land stage pushes the record's. Last, if every push went through, it updates the revival page with `update.py`, commits and pushes the files that the script names, and republishes the page. No step of yours comes between. Its result gives one line: the commits and the link of the page of `fortress-repo` changes (the README, "The skill update"), then the revival page's commit and version (the README, "The revival page"). If the landing made no sentence of the skill false and the orientation judge did not run, no writer starts, and the line names only the revival page. While the workflow runs, start no skill-writer task of your own on `fortress-repo`.

   Then read the workflow's commits on `main`, as the README's "Landing its result" says. If the result's `stopped` is set, take the step that the README gives for it there, or, for the revival page, in "The revival page": a stopped push leaves the commits on the local `main`, for you to push or take off. If a page's agent could not publish, the line names that page's files and URL: publish them yourself by that URL. Decide each held section of the orientation update, in its `queue.md`, as any decision: only a consequential one goes in the review queue. Ask whether you would have done anything differently. Tell the curator of its POSITIONS changes as `SKILL.md`, "Quiet times", says. Send the curator the one line for the page of `fortress-repo` changes (`SKILL.md`, "The curator's role and decisions") when "Quiet times" allows: while the curator is away, hold it with the reports of skill changes. Once the reviews show the workflow sound, read only its changes to FACTS and POSITIONS.
5. After the record-landing workflow ends, read the last rows of `explorations/coordinator/process-engineering/record-growth/rungs.csv`. If the file holds no row of the landed batch, append one row for each landed rung, in the form of the header. Commit and push the file by its path. Take the values from these places:
   - the rungs: the landing record that the record's writer writes, `explorations/compile-ladder/climb-batch-<N>/RECORD.md`, its rungs applied, less those under "Not landed". Not every rung in the manifest lands;
   - each rung's `phase`, and its title as the label: the manifest;
   - the landing's commit and UTC time: the landing stage's last commit.
