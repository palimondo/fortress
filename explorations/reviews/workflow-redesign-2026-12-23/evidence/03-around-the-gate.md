<!-- The stages of a climb batch from the launch to the push, and the work between two runs, read on 2026-12-23 before the workflow's redesign for speed: what each stage waits for and leaves, why it stands where it stands, what a resumed run needs, which numbers of the machine are measured, who may edit what and when, and what the scenario checker sees; each constraint with its event, whether its reason still holds, and what would break. -->

# The stages around the gate

Written on 2026-12-23. No build, suite or run was started for it.

## The first page

A climb batch has two halves. In the first, several workers each make one change, each in its own copy of the repository. In the second, one agent at a time works in the main copy: it puts the changes together, the gate tests them, and a last agent pushes them. The second half is the slow end that this study is about.

**What must hold.**

- The merged code must be committed before the gate starts. Nobody may change code, library or build file while the gate runs. If somebody does, the gate has tested another tree than the one that lands.
- Only one agent at a time may commit in the main copy. This is not about git's lock. The script asks each agent for the commits before and after its work, and reads from them which files it changed. Two agents that commit in turn would be charged with each other's files.
- A stopped agent starts again with its first instructions, and it takes every uncommitted change that it finds for its own. Two agents that write in the main copy at once would each take the other's half-done work.
- The coordinator must stay out of the main copy from the merge to the push. In three runs it did not, and the record names the result. In October and in November its push sent merged changes out before the gate had tested them. In December two of its edits landed inside a change's commit.
- The session's process is stopped often, not every thirteen hours. In 27 of 74 runs at least one agent was cut and started again. So every stage must be able to start again in the middle.

**What is independent, though it runs one after the other today.**

- The gate needs nothing that the merging agent reports. Its instructions are complete before the merge begins. It needs only the commits of the code.
- The gate reads no record file. So the record can be written while the gate runs, if the three points above on commits and restarts are solved.
- The two checks of microGPT hold nothing back, yet the push waits for them.
- The skill update and the pages after a landing hold the next launch for half an hour to an hour and a half. The next run needs the landed record sooner than that, and its agents read the skill live from the main copy at each start.

**What no longer does what it was built for.**

- The review of the merged change once ended before the gate, so that a ruling on its findings could start early. Since the end of November it waits for the gate's longest step. Each of the eighteen times since then it ended after the gate, by 1 to 10 minutes, and the last stage waited for it.
- The rule that a resumed run keeps only the agents before the first unfinished one is not what the tool does. In four runs it kept agents that came after an unfinished one.

**What the second look at finished work has caught.** The merging agent ran the changes' own tests again on the merged code, until yesterday. In the 47 runs that recorded it since October, this caught two real faults, and both were in tests, not in code. Its run of the 52 team demos caught two real faults, and nothing else runs those demos.

## How the stages came apart and together

- **2026-09-17.** Eight changes one after another, each with its own full gate of 582 seconds: 8 hours 37 minutes (`coordinator/iteration-cost.md`, sections A and B). The plan that followed is one move: the gate comes out of the change and runs once for all (`coordinator/batched-climb-plan.md`, section 1). The gather and the review of the merged change exist because of that move: somebody must put the changes together, and "nobody read the merged diff" was the hole that it opened (same file, section 7).
- **2026-09-18.** The container died with four agents' work uncommitted. Since then workers commit and push as they go, and all stages are in one script (`aebca84cf8`).
- **2026-09-19.** The review went beside the gate (`a0fcf0a966`). A replay had shown that no other order of the workers saves more than 0.3 minutes, and that the end, one stage after another, was 71 of 200 minutes (`coordinator/process-decisions-review-1.md`, 2(a)).
- **2026-09-24.** The review's judge no longer waits for the gate, and the gate writes under `tmp/` (`9ed2a2109e`; the curator's "Yes to both.", `evidence/03/his-words.md`).
- **2026-09-29, for eleven hours.** The commit stage was split into a local part and a push, with a second review beside the local part (`3c36c7ba19`). The same evening the second review went, and the split with it (`05212ab07f`). No run used it: climb batch 6.5b started before it, 7b after it.
- **2026-10-02.** One base build for the whole batch, and a skeptic that builds nothing to check (`c5d3bd401a`).
- **2026-10-08.** The skeptic repairs what it finds, and the second skeptic goes (`e020159857`). Three second skeptics of climb batch 10 had written 0.51M tokens and found two wrong citations (`process-engineering/batch-redesign.md`, section 1). A reader of new skill text, added that day beside the gate, went two days later, since the batch no longer writes skill text (`05c254085d`).
- **2026-11-07.** An agent reads the disk before any worker starts (`3ef9a5fc94`).
- **2026-12-12.** The compiled check of microGPT joined the commit stage (`7e315dfe7e`).
- **2026-12-21.** The script limits the agents at once itself (`4287802c34`, `6f3d58c5d9`).
- **2026-12-22.** The gather stopped running the rungs' tests again (`d63af182e9`), after the curator asked why it takes 54 minutes.

## The slow work that is done twice, and what the second time guarantees

- **The build of the merged code.** The gather builds it, 36 to 59 seconds, and the gate's `ant compileAll` then finds it built: 1 second at climb batch 42 (`reviews/batch-42-review.md:147`). The repeat costs nothing. It guarantees that the gate's own log ends in a successful build.
- **The rungs' own tests.** The worker runs them on its branch, the gate on the merged code. Until 2026-12-22 the gather ran them too, about 9 minutes at climb batch 42d. I searched the 47 records of gathers from climb batch 14 to 42d for a failure. The repeat caught two faults that only the merged code had. At 29, one rung's change moved an error before the line that another rung's expected failure checked, so its key was repaired (`compile-ladder/climb-batch-29/RECORD.md:48`). At 39, one rung cured a fault that another had recorded as an expected failure, so the test was promoted (`0b248f94dd`). Without the repeat each would be a red gate, a ruling, a repair and the suites that read the file again. The gate still guarantees the result. The repeat bought time in two runs and cost it in the others.
- **The 52 team demos.** Only the gather runs them, so this is no repeat. They caught `turnersParaffins0` at climb batch 27 and `tennisRanking` at 39d. In three more runs one demo stopped by its own random data (30, 38c, 40b). Drop them, and a broken demo lands unseen. Run 1 of climb batch 43 replaces them by the planner's run on the merged patches before the launch (`CLIMB-BATCH-43.md:46`).
- **The checker count and the distance.** A worker runs them on its branch where its change can move them. The gate runs them on the merged code. For a change of the checker the skeptic runs the count too. The gate's run is needed: the effects of two rungs do not add (`climb-batch-workflow.md`, "The checker count").
- **The one library's jars.** `testFast` builds them, step 7 builds them again, and the commit stage takes a copy of `testFast`'s. Reports 06 and 07 have this.
- **The specification's PDF.** Built by the gather or a repair, kept, and taken by the commit stage if no later commit changes the text. It was built twice until 2026-10-31 (`7abc5c21c8`).
- **`ledger.py landing-check`.** Run by the gather, the review, the commit stage after a repair, and the record landing. It takes seconds. Each run follows a new writer of the record.
- **microGPT under walk.** The commit stage runs each of the three programs on the base build and then on the landed code, since the machine changes between landings. About half of the 160 to 220 seconds is the base (`climb-batch-workflow.js:1940`). It guarantees a ratio on one host.
- **The base build.** After a landing the coordinator builds the landed code once more in a folder of its own. Report 07 has this.
- **Reading.** The review reads the merged diff and the record that the gather has just read and written. That is its purpose: the curator kept this review when a reviewer proposed to drop it (P-113, `facts-extract.sh 'history:P-113'`).
- **Work lost to a stop.** An agent that was cut starts again. 27 of 74 runs had one or more (`evidence/03/resumes.txt`). At climb batch 42c it was 2.18M tokens, 16 % of the run (`reviews/batch-42c-review.md`, section 10).

## The constraints

"Script" is `explorations/coordinator/climb-batch-workflow.js`, at `b81a4e33d7`. "Manual" is the `.md` beside it. Each constraint ends with its kind: hard, soft or leftover.

### Before the workers start

**1. The base and the base build are fixed at the launch, and the arguments stay the same to the letter.**
Today: the script refuses to start without the base's hash and the base build's path (script:58-67). Every worktree is seeded from that build, and the old code runs from it.
Why: workers built the base again and again, and the curator stopped it on 2026-10-02 (`evidence/03/his-words.md`). The hash goes into every brief. At climb batch 6.5 a resume gave it short, `b797d8037`: both finished workers started again until the coordinator stopped it (`evidence/03/resumes-runs.txt`, `wf_fa14416d-889`).
Holds. Remove it, and a resume loses finished agents. The build itself need not wait: the logs of the last two base builds end three minutes after the commit stage before them, at 16:41 on 19 December and 15:44 on 20 December, while the post-batch review ran.
Hard for the arguments. Soft for when the build is made.

**2. The disk is read by an agent, before the first worker, and once.**
Today: one agent runs `df`, and the script stops under 1.5 G for each rung and 4 G for the main tree (script:453, 2222-2232).
Why: a script cannot run a command. At climb batch 27 the disk ran out, 31 to 443 MB were free, and two rungs never started (`3ef9a5fc94`). The numbers are of 2026-11-07, from the size of ten worktrees.
Holds. The run lasts longer now than then, and a resume returns the first reading from the journal, so nothing reads the disk again before the gather or the gate. At climb batch 42 run 3 it fell from 12 to 6 GB between the first skeptic and the gate (`process-engineering/parallel-lanes-2026-12-22.md`). A full disk shows as a red or a stopped stage.
Soft.

**3. The rungs and all briefs are fixed from the launch to the push.**
Today: the script on `main` may change during a run, but the run and each resume use the script as launched.
Why: the tool finds a finished agent by its brief and options. A changed brief is a new agent.
Holds. A repair of the workflow itself therefore waits for the next run. What a brief only points to can change at once: 28 agents of climb batch 42 read a rule of the skill that had changed after the launch (`reviews/batch-42-review.md:260`). A tool under `tools/` is read live as well, by the gate for one.
Hard.

### Workers, skeptics and judges

**4. Each rung has its own worktree, and no rung sees another.**
Why: tests and caches of one tree cannot serve two changes. The merge is known to work: 0 conflicts in 21 pairs of source files (`coordinator/batched-climb-review.md`, finding 3).
Holds. What two rungs do to each other shows only on the merged code.
Hard.

**5. The number of agents at once is set by memory, and only for the first half.**
Today: four lanes, or `args.lanes` (script:427, 2270-2276). The gather and all later stages run outside the lanes.
Why: the tool ran two at once until 2026-12-19 and eight on 2026-12-20. Under eight, the kernel killed at least 18 programs, and no rung finished in 2 hours 22 minutes. The curator chose four on 2026-12-21. The coordinator's skill says three for workers and four for skeptics, since a worker starts more programs side by side (`process-engineering/parallel-lanes-2026-12-22.md`).
Holds. Nobody has run three or four workers at once yet: the next run is the first. The limit on two 4 GB programs that the same report proposes is not built (no `flock` in the tools). Agents of the coordinator's other work share the memory, and nothing in the script knows of them.
Hard for a limit. Soft for the number.

**6. The workers start before the first skeptic, the longest first.**
Today: script:456, 2260-2276.
Why: the longest first saves up to the shortest worker's time at the end. Workers first is only the order in which they ask.
The order saves almost nothing: 0.3 minutes at batch 1, at most 1.8 at batch 3 (`process-decisions-review-1.md`; `climb-batch-3-cost.md`, section 5). Both were replayed with two agents at once.
Soft.

**7. The skeptic is another agent than the worker, after it, and repairs what it finds.**
Today: script:719-808. It builds nothing to check. A judge rules only on a contested repair, a refusal or a worker's stop. One repair round, no second skeptic.
Why: split at the start, since a worker does not see its own fault. Joined with the repair on 2026-10-08: three refusal chains of climb batch 10 had cost 1.75M tokens, 28 % of the batch, one of them for a missing assertion (`process-engineering/checking-roles-cost.md`).
Holds. If the skeptic ran beside its worker, it would read unfinished work, and its brief could not carry the worker's result, which it carries now.
Hard for the order. Soft for the number of rounds.

**8. The gather waits for the last rung.**
Today: script:2283-2354, then 2388.
Why: three reasons in the code. A rung can be held back because another failed (`landsOnlyWith`, script:2368-2386). The order of the commits is worked out from all branches (script:1123). The gather's brief carries every rung's result.
Holds. The cost is real: at 42d the last skeptic ended at 16:15, and all others by 15:47. If the gather began early, a rung could land without the one that it needs, as rung T without F at batch 6 would have.
Hard for `landsOnlyWith`. Soft for the rest.

### The main tree

**9. From the gather's start to the push, nobody else changes the main tree.**
Today: no code enforces it. The skill's `batch.md`, "While it runs", states it. The gather checks once that `git status` is empty, and only if no earlier launch of it ran (script:1116).
Why: on 2026-10-20 the coordinator committed its boot note with the whole index and took rung A's staged change along, and pushed it before the gate (`e487cec2d3`; `compile-ladder/climb-batch-20/RECORD.md:19`). On 2026-11-10 it pushed two boot notes, and with them the gather's four commits, 35 minutes before the gate began (`reviews/batch-30-review.md`, section 6). On 2026-12-10 two of its record edits landed inside rung M's commit (`reviews/batch-40-review.md:267`). In all it committed in that span in at least 8 of 67 runs (`evidence/03/main-tree-commits.txt`). A stricter rule of November was taken back at the curator's word: only the gather is sensitive (`evidence/03/his-words.md`, 2026-11-07).
Holds. A second writer shows as foreign lines in a rung's commit, or as untested code on `origin`, from which the platform rebuilds a lost container. The check that the review of climb batch 30 proposed, a push that refuses while a gather's run is open, was not built.
Hard.

**10. The gate needs the code committed, and nothing else from the gather.**
Today: the gate starts when the gather returns (script:2450, 2479). Its brief is built from the manifest and the list of approved rungs alone: `gateRole(expectedMoves, expectedChecker, specData, null, 'gate')`. The gather's result does not enter it.
Why the commit: step 7 finds the programs to try with `git diff <base> HEAD` (`tools/suite-compiled/run.sh:57`), and the comparisons look up the last landed tables in the log.
What it reads outside the code: its own tools, step 7's list, the landed tables, and `machine.sh`, all under `explorations/`. I found no suite and no unit test that opens a record file, by a search of `ProjectFortress/src`, the `.test` files and `build.xml`.
So the gate and the record work are independent, as report 06 also found. The catalogue of the rules found no source that says the gate needs the record, and none that gives a reason for the wait (`evidence/00-start/rules-of-the-workflow.md`, sections 3 and 4.1).
Hard for the commit. Leftover for the wait on the record.

**11. A rung is one commit, and its record is in it.**
Today: script:1133.
Why: `PLAN.md` asked in September for the edit, the test and the record in one commit. A worker cannot fold the record itself (12), so the gather composes the commit (`batched-climb-plan.md`, section 3). The skill still asks to commit a ledger row with the work that it records (`committing.md`).
What uses it today: a row's close names the rung's commit; the `historical:` line is written for each commit; `rungs.csv` takes its rows from the gather's record. All three work as well if the code comes in one commit and the record in a later one. The rule that breaks is the skill's sentence.
Soft.

**12. Only the gather writes FACTS, the ledger, PLAN and the handover.**
Today: each rung writes `record.md` on its branch, and the gather folds it (script:1128, and the ban at 673).
Why: measured on eight real commits, 28 of 28 pairs conflicted on FACTS, 28 of 28 on the handover and 15 of 28 on the ledger (`batched-climb-review.md`, finding 3). New rows are numbered from the highest number, so two branches would give one number twice (`process-engineering/gap-ledger-archaeology.md`, D7).
Holds.
Hard for the rungs. It says nothing against the record being folded by another agent than the one that merges the code.

**13. Three parts of the record work reach outside the record.**
- Numbers of new rows. A text that cites a new row carries a placeholder until the gather numbers it, "before the rung's commit" (script:1128). Of 252 rung branches on `origin`, 31 hold a placeholder outside the record: all in the specification, one also in a gated test (`rung-walk-method-sargs`, 2026-10-17). A missing number in a test's message turns nothing red, but a late change of it touches a test file. At batch 4 the review took the word "provisional" out of the row numbers in eight tests' messages, and a whole gate followed (`b5acbe5912`).
- Corrected sentences of the specification (script:1129). No stage of the gate reads them.
- A gated test, where one rung's text and another's code disagree (script:1132). The gate must have this one.
Why each: batches 8 and 9 let false sentences stand and paid a ruling and a repair for each, 0.53M and 0.39M (manual, "Gather").
Hard for the test. Soft for the other two.

**14. The record comes after the code.**
Why: `ledger.py close` takes only a commit that is in `HEAD`, and the entries cite lines that a later rung's change moves. At climb batch 37 the lines of 18 entries had moved (manual, "Gather").
Holds. Fold the record rung by rung before the last merge, and the citations are done twice.
Hard.

**15. Programs that run in the main tree share its caches.**
Today: the gather builds, runs the library order and the demos there. The gate copies the same caches in its step 3, "before anything else compiles into the caches" (script:1336).
Why: at climb batch 35 the library order and the first demo started together, both made the caches folder, and one failed: 'Failed to create directory' (`compile-ladder/climb-batch-35/RECORD.md:40`).
Holds. So a demo, or a program that a skeptic left for the merged code, must not run in the main tree beside the gate's first steps. It would show as a false red, or as a foreign entry in step 7's copy.
Hard in the main tree. In another tree there is no such limit.

**16. One committer at a time, because the script reads ranges of commits.**
Today: the review returns `HEAD` before and after its commit, and every path in between that is not a record file (script:1230). A repair does the same (script:1556). The script decides from these paths whether the gate runs again (script:1685, 2507-2513). The gate commits nothing (script:1328).
Why: on 2026-09-19 the danger was seen as two agents that commit at once, and closed by a gate that commits nothing (`process-decisions-review-1.md`, 2(a)).
Holds, and more than was written. Today a second committer beside the review would put its paths into the review's range: a commit of a test file by another agent would start a second whole gate. The review's judge commits too, but after the review has returned.
Hard as the script is built.

**17. A restarted agent takes the whole uncommitted tree for its own.**
Today: `recoverGather` says that a dirty tree "is the earlier attempt's work in progress" (script:2136). `recoverReview` says the same of every uncommitted edit under `explorations/` (script:2146). `recoverMergedRepair` too (script:2152).
Why: a restarted agent gets its first brief and no word of the restart, so each brief tells it how to find its own remains (`79ce113917`). At climb batch 42 this worked: the second review kept the first one's corrections (`reviews/batch-42-review.md:258`).
Holds while one agent writes. With two writers, a stop would leave one dirty tree and two owners. Each would commit, finish or throw away the other's work. No stop has met this yet, since only the review writes beside the gate.
Hard as the briefs are written.

**18. The gate stands as long as nobody touches what it reads.**
Today: a path under `ProjectFortress/` or `Library/`, or `build.xml`, makes the gate run again; any other path nothing (script:1399-1406). After a repair, a changed test file runs only the suites that read it, or none if the repair ran it (script:1685-1723). After the review's own corrections, a changed test file still runs the whole gate (script:2508-2512).
Why: the whole gate once followed every late change. It cost 22 minutes at batch 4 for the messages of eight tests (13), 24 at batch 8 for one sentence of the specification (manual), and at batch N, with the rule on a second review, 78 (`reviews/batch-N-review.md:110`). The curator had it changed (`9caac07dac`; `evidence/03/his-words.md`, 2026-09-29).
Holds. An agent that writes the record beside the gate and edits a test would meet the review's rule: today that is a whole gate of 105 minutes. Two more edges: the script counts `ProjectFortress/demos/` as code, though no stage of the gate reads a demo, so a demo respelled after the gate starts would run the whole gate again. And see 19.
Hard for the code. The demos' part is a leftover.

**19. A resumed gate throws away good logs after a commit under `Specification/`.**
Today: it trusts a log only if it is newer than the last commit outside `explorations/` and `.claude/` (script:2171).
Why: the rule protects against a log of older code.
The review may commit a sentence of the specification beside the gate, and did in six of the last eleven runs (39, 39c, 39d, 41, 42c, 42d). It commits near the gate's end, so no stop has fallen in between. Record work beside the gate would commit such sentences early, and then one stop would cost the gate's hours again. Report 06 found the same (section 1, item 4).
Soft: one path is missing from the exclusion.

### The review and the repairs beside the gate

**20. The review runs beside the gate, reads, and builds nothing.**
Why: it was 14.7 minutes on the slow end (`a0fcf0a966`). It is the only reading of the changes together. The gate does not see a double declaration, a false entry or a respelled test that still passes.
Holds. It needs the finished record, since it checks the folded entries and runs the landing check (script:1217). Before the record is whole, that check prints findings that are no faults, and its brief tells it to repair each.
Hard for its place after the record. Soft for the rest.

**21. The review waits for step 7, so its judge no longer rules early.**
Today: check 7 waits for step 7's log, then sorts the new programs that failed (script:1221).
Why: at climb batch 36 nobody read eight failed programs, and two were findings (`5521aca6db`).
What it cost is measured: each of the eighteen times since then the review ended after the gate, by 0.6 to 10.2 minutes. Before, it ended first in 36 of 51 (`evidence/03/gate-and-review.txt`). The gain of 2026-09-24, a ruling while the gate runs, is gone: at 40b the judge began at 06:36, eight minutes after the gate had ended.
The check itself is needed. That one agent does it together with the reading of the diff is not.
Soft.

**22. A repair on the merged tree waits for the gate.**
Today: script:2504, before 2530.
Why: both build in the main tree (`9ed2a2109e`).
Holds: a build under a running suite changes the classes that it loads. In a tree of its own a repair could start at once, but then its commit must still come to `main` after the gate.
Hard in the main tree.

**23. One review, with one judge and one repair, and one repair of a red gate.**
Today: a gate that is red after its own repair stops the batch (script:2606). A review that still blocks does not (script:2535). So a run has three gates at most, as climb batches 2 and 38 had. A second whole gate works in the first one's folder, and its brief does not say to empty it. After a repair of code, step 7 would then test the repair on the old library and pass, and the library order would not run. At 42c the agent saw this and moved the old outputs aside by itself (report 06, section 1, items 1 to 3).
Why: at batch N a second review held a green batch for 54 minutes over two missing tests (`12d5525d50`, `3c36c7ba19`).
Holds: since climb batch 3.5, every run that was not lost to a stop reached its commit stage (`evidence/03/runs.txt`).
Soft.

### The commit stage

**24. The gate writes under `tmp/`, and the commit stage copies.**
Why: two reasons of September. A stopped run left untracked files, and a hook of the platform then woke the coordinator at every turn (`climb-batch-3-redesign.md`, f2). And the gate must not commit beside the review (16).
The first reason is gone: that hook is switched off since 2026-10-19 (`02ac0fb152`). The second holds. There is a third now: the gate's folder keeps the logs that a restarted gate takes over.
Soft.

**25. The push waits for two checks that hold nothing.**
Today: the walk check of microGPT, then the compiled one, then the commit with their lines, then the push (script:1936-1953). Together they took 8 of the 9 minutes at 42d.
Why this order: the walk check times each program against its last landing, so nothing runs beside it (P-30; `reviews/batch-40b-review.md`, finding 1). P-206 now says that a measurement must not need a quiet machine, but the check still compares with its own last run (`evidence/00-start/rules-of-the-workflow.md`, section 4.3). The push follows since one commit carries the tables and the lines. In September the rule was that "the commit stage does not wait on the microGPT run" (`postmortem-2026-09-29/synthesis.md`). The redesign of October made it wait and gives no reason beyond the lines in the summary (`batch-redesign.md`, section 9, decision 9).
What needs the lines: the next run's comparison reads them from the last landed summary (`tools/mg-run.sh:21`).
Soft. The lines must land before the next commit stage, not before the push.

**26. The commit stage comes last.**
Why: it copies the final tables, closes the rows that a repair fixed, which needs the repair's commit (`bbb5e72335`), checks the footers of all commits, pushes and removes the worktrees.
Holds. The figures for FACTS, the PDF and the checks of the commits need no wait for microGPT.
Hard for the push. Soft for the order inside.

**27. The push is one command, word for word, and the script can hold it.**
Today: `git push --atomic` with three refs (script:1903, 1953). A point that cannot be undone, or that goes against a decision, removes the push from the brief (script:1951).
Why: at 33b one of three single pushes printed an error although it had gone through, and with a real failure the three branches would have parted (`594909d625`). The project's settings allow this one command as written. The hold came after batches 4 and 5, where only the agent's own reading held the push (`93914bb4fe`), and was loosened on 2026-11-07: "When it was fixed, then it should land."
Holds. Another spelling of the command is refused by the permission check. The same holds for long commands: a helper function was refused at all nine uses at climb batch 11, so every long step is written out as `nohup bash -c '( ... )'` (`reviews/batch-11-review.md`, section 3).
Hard.

**28. The worktrees go only after the push.**
Why: until then a branch may hold the only copy of the work, and a held push keeps them for the curator (script:1955-1956).
Holds. It can run beside anything that does not need the disk that it frees.
Hard for the order.

### Stops and resumes

**29. What a resume needs: the same script, the same arguments, and briefs that do not depend on time.**
What the tool does, from the journals of 74 runs: a finished agent's result is found again by a key made from its brief and options. In September and October the key also held the agent's place in the order of the calls: at climb batch 13 a skeptic with the same brief got another key after a resume, because two skeptics had changed places, and at 6.5 two finished skeptics ran again for the same reason. By 2026-11-20 this was gone: at 34, 39d and 42c agents started in another order after a stop, under the same keys (`evidence/03/resumes-runs.txt`).
The tool's own text and our skill say that everything after the first unfinished agent runs again. It does not: at 7R, 16, 33b and 40b finished agents that had started after an unfinished one were kept.
So a stage that runs beside another is no problem for the journal. If the gate is cut and the record agent has finished, the record agent stays finished. This is shown for workers, skeptics and a judge, and inferred for the main tree's agents: in the three stops that hit gate and review together, both were unfinished (38b, 39, 42).
What still breaks it: a brief that holds a result which depends on which of two agents ended first.
Hard for the text of the briefs. The wrapper that forces the old order (`resumeOrder`, in the skill's `delegating.md`) is a leftover, if the tool stays as it is.

**30. Each agent of the main tree has its own sign that an earlier launch ran.**
Today: the gather a file with the `HEAD` that it started from (script:1089, 1116). The gate a file for each gate (script:1316). The review and the commit stage the title of their commit (script:2145, 2189).
Why: at 6.5b the coordinator stashed a cut gather's work, and the next one did everything again. At 23 one commit and five test results were kept, the rest again. Since 2026-12-07 the brief takes the tree over as it is (`79ce113917`). No gather has been cut since, so that path has run only in the checker.
A new agent in the main tree needs such a sign, and one that no other agent's work can set.
Hard.

**31. A stopped process does not stop its long programs. A restarted machine does.**
Why it matters: at 42 `testFast` ran on through the stop and was taken over, and at 40b step 7 did (`reviews/batch-42-review.md:258`; `reviews/batch-40b-review.md:266`). That is why each long step is started detached with a log that ends in `EXIT=`. Of the two stops at 39 both were restarts of the machine, and the gate began again.
So each step of the gate that ends in a log of its own is a point from which a restart goes on. Join two steps in one command, and the unit that is lost grows.
Hard.

**32. An agent that returns nothing runs again, up to three times, and a usage limit decides nothing.**
Today: script:2006-2069.
Why: at batch 6 a filter cut an agent after its verdict, and the rung was dropped (`9ca37fcf48`). At 7b the weekly limit returned nothing for every agent, and the script read it as refusals and drops (`7438dc0db6`).
Holds. A new stage needs its way through `callAgent` and its lines for a retry.
Hard.

### Between two runs

**33. The next run starts after the post-batch review, the record landing and the skill's update.**
Today: the manual's "After the landing" and the skill's "The landing" say so. Nobody enforces it.
Measured from climb batch 26 on (`evidence/03/between-runs.txt`): after the push the review mostly takes 15 to 45 minutes. The record is mostly on `main` 56 to 131 minutes after the push, and the skill after 113 to 209. Three times in December the next run started within ten minutes of the landing's end, so it was the landing that it waited for (39b to 39c, 39c to 39d, 39d to 40). At the other landings the plan of the next batch took longer.
Why: on 2026-09-29 a batch was launched before the record was brought in line, and the folding ran after it (manual at `e020159857^`, line 191). The skill was to be fresh for the next workers (P-131).
What happened without the wait: run 31b started while 31's landing still ran. Its commit stage then listed six skill files as its own by mistake, and that check is repaired (`8109b61c63`). Runs 37 and 37b started right after the record, with the skill's update left out, and their workers read passages that 36b had made false (`reviews/batch-37-review.md:397`). I found no fault in a rung that came of it.
What the launch needs: the record, since the next batch's sections and base rest on it. The skill it needs less: its agents read it from the main tree when each of them starts, workers in the first hours, so an update that lands during the run reaches the later ones (`reviews/batch-42-review.md:260`). But the skill's writer commits in the main tree, so it must end before the gather (9).
Hard for the record. Soft for the skill's update, the pages and the post-batch review.

**34. The record landing is one run of its own, in its own worktree.**
Today: sort, two writers side by side, two checkers side by side, one repair, a judge, then the commits onto `main`, then the skill and the pages (`tools/record-landing/README.md`).
Why one run: it was cut in two on 2026-11-29, so that the skill's part could wait. Nothing started the second part, and three landings went without it (`3c6a58624b`).
Holds. The worktree is why it can run while others commit: it puts its commits on `main` by a fast-forward or a cherry-pick, and checks again there. It is the pattern in this workflow for record work beside other work.
Hard for one owner of all parts. Soft for doing them in one go before the launch.

## The numbers of the machine and of the tool

- **Agents at once.** Two, measured on 2026-09-18 with four small agents. Eight, seen on 2026-12-20, and the tool's text now says eight. Four is chosen, not measured, for workers. For skeptics it ran once, on 2026-12-22.
- **Memory.** The shell's programs share 14,338,224,128 bytes, 13.35 GiB, read again today. One checker program takes up to 4.2 GB.
- **CPU.** Two agents used about 2.9 of the 4 CPUs in the resumed half of 42d. Fresh workers and skeptics used 2.0 to 2.5.
- **The prompt cache of an agent.** Five minutes, from the API's own records (F-204, September). A wait of 280 seconds cost one worker 461K tokens at batch 8, and two waits of 600 seconds cost a gather 708K at 25. The limit for one wait went from 480 to 270 seconds on 2026-09-29 and to 240 on 2026-11-03. The tools' limit of two minutes for a command in the foreground does not matter here, since long steps run detached.
- **The stop of the process.** The skill says 12 hours 58 minutes. That is no longer so: the last such stop was on 2026-12-09, and the four longest runs since then ended after 12 hours 30 minutes (18, 19, 20 and 22 December). Most stops are not of this kind at all. Of the 59 in the table, five are; the others came after 5 minutes to 10 hours, when the session went idle or the machine started again (`evidence/03/stops.txt`). Agents at work do not count as a busy session (`reviews/batch-42c-review.md`, section 10).
- **The disk.** 20 GB are free now. The floor for the six rungs of the next run is 13.

## What the scenario checker proves, and what it does not see

`tools/workflow-scenarios.js` runs the script with every agent replaced by a fixed answer.

It proves that the script parses as the tool parses it; that each of its 75 written cases, with three resumes beside them, calls the expected agents and ends as expected, landed or not; that briefs hold the words that past faults asked for; and that the script stops without a decision on a usage limit.

It does not see:

- **What runs beside what.** It compares the order in which agents are called. If the script waited for the gate before it called the review, the list would read the same, "gather, gate, review". Only one case would fail, L3, where the gate throws an error and the review must still have been called (line 412).
- **The first half as it is.** Its replacement of the pipeline takes one rung at a time through all stages (line 489). So it shows "worker, skeptic, worker, skeptic", where a real run starts all workers first. No case covers the lanes or `args.holdSkeptics`.
- **A stop while two agents run.** It cuts only the commit stage and the gather (lines 662, 677). The stop that has hit the main tree most often since December, gate and review at once, has no case.
- **The tool's real memory of finished agents.** Its key chains each call to the one before it (lines 456-460), as the tool did until October.
- **The tree.** It has no git, no files, no clock and no load. A brief with the right words passes, whatever an agent would do with it. The faults of 16, 17 and 19 cannot show there.

33 of its lines name the order "gather, gate, review, commit". A changed order needs them all rewritten, and that is only an edit of text.

## Leftovers, together

- The brief's head tells every agent that two agents run at a time (script:547).
- The script's name and description are still those of run 42d (script:36-37), though it holds climb batch 43.
- The wait of the gate for the record work (10).
- The early ruling of the review's judge (21).
- The hook that the gate's outputs were hidden from (24).
- `ProjectFortress/demos/` counted as something that the gate reads (18).
- The rule "longest unchanged prefix" and the wrapper `resumeOrder` in the skill (29).
- The 12 hours 58 minutes in the `cloud-container` skill.
- The switch of all tiers for one week of November (script:50-57).

## What I looked for and did not find

- A run in which the gate was cut and the review had finished, or the other way round. There is none in the 74 journals, so 29 is inferred for this pair.
- A stop that fell on a gather after 2026-12-07.
- A decision of the curator that the record must be finished before the gate starts, or against record work beside it. I searched POSITIONS and its history, the skills' sources and his messages of the days when the stages changed. On 2026-12-22 he said that he takes the gather for a merge and no more.
- A reason written down for the push to wait for the microGPT checks. The catalogue of the rules found none either, nor one for the commit stage to start after everything else, for the gather and no other agent to run the demos, or for three attempts and not two (its section 5).
- A rung that went wrong because its worker read a skill that the last landing had made false.
- A collision of two agents on git's lock file that cost anything. The briefs tell each agent to try again (script:1070), and no review names a case.
- The second landing of batch 5 I did not trace: the manual says that its push went out past a stop, while the batch's own record says that it was held (`compile-ladder/climb-batch-5/RECORD.md:284`). `CLIMB-BATCH-6.md:286` has both: held by the agent, then pushed later.

## What only a measurement would settle

- **Does the tool keep a finished review when the gate beside it is cut?** Smallest measurement: a script with two small agents side by side and a third after them; stop it when the second has finished; resume; read the journal.
- **Do four workers fit in the memory?** Read the shell's memory every 30 seconds during the next run (the loop stands at the end of `parallel-lanes-2026-12-22.md`), and count the kernel's kills.
- **How long does the gather take now?** Its tests are gone since yesterday, and in run 1 of climb batch 43 its demos too. Take its first and last commit times and the end of its build from that run, before anyone splits it.
- **What does the review do after step 7 ends?** Read the last ten minutes of the reviews of 40, 40b and 39b in their transcripts. No new run is needed.
- **How much of a landing does the next planner use?** Take the first commit of the next batch's record after each landing, and see which of the landing's files it cites.
