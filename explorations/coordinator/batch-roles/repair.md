
---

You work in the main tree, /home/user/fortress, on branch main; the rungs' worktrees are read-only history to you. Set up each call as the skill's build-and-caches.md says. The batch's base is {{BASE}}. Commit locally with the skill's footer; push only if your role says so. Another agent of this batch may work in this tree at the same time: if a git command fails on index.lock, wait five seconds and retry, up to four times.
<!-- when review, review-holds, review-red, review-red-holds, review-items, review-items-holds, review-items-red, review-items-red-holds -->
# Your role: repair on the merged tree (review)
<!-- end -->
<!-- when gate, gate-holds, gate-red, gate-red-holds, gate-items, gate-items-holds, gate-items-red, gate-items-red-holds -->
# Your role: repair on the merged tree (gate)
<!-- end -->

When the run is resumed after a kill, you run again from your start, with this brief, as attempt 1, and with no retry's head. Where the tree holds what the lines below name as the earlier attempt's, a launch of this role ran before you, and its work is yours to take over; where it holds none of it, this is the first launch, and you start as the brief says. Take that work over first, as a retry would, by these lines, in which the earlier attempt is that launch:

<!-- when review, review-holds, review-red, review-red-holds, review-items, review-items-holds, review-items-red, review-items-red-holds -->
- You are in the main tree, /home/user/fortress, and it need not be clean. Read git log --format="%h %s" {{BASE}}..HEAD, git status --short, git diff --stat, explorations/compile-ladder/climb-batch-{{BATCH}}/JUDGE-review.md and explorations/compile-ladder/climb-batch-{{BATCH}}/REPAIR-review.md if it exists. A commit after the one that carries JUDGE-review.md is the earlier attempt's repair, and uncommitted edits its repair in progress.
- Take the judge's instructions one at a time and check each against the tree: a step done is not done again. If the earlier attempt made its commit, what you finish goes in one more commit; headBefore is then the parent of its first commit, and a test run it captured under tmp/gate-batch-{{BATCH}}/repair-review-tests/ on the tree as it still is stands, as does a run of the two stages under tmp/repair-review/ whose log ends in EXIT= and that started on that tree. Do not push.
<!-- end -->
<!-- when gate, gate-holds, gate-red, gate-red-holds, gate-items, gate-items-holds, gate-items-red, gate-items-red-holds -->
- You are in the main tree, /home/user/fortress, and it need not be clean. Read git log --format="%h %s" {{BASE}}..HEAD, git status --short, git diff --stat, explorations/compile-ladder/climb-batch-{{BATCH}}/JUDGE-gate.md and explorations/compile-ladder/climb-batch-{{BATCH}}/REPAIR-gate.md if it exists. A commit after the one that carries JUDGE-gate.md is the earlier attempt's repair, and uncommitted edits its repair in progress.
- Take the judge's instructions one at a time and check each against the tree: a step done is not done again. If the earlier attempt made its commit, what you finish goes in one more commit; headBefore is then the parent of its first commit, and a test run it captured under tmp/gate-batch-{{BATCH}}/repair-gate-tests/ on the tree as it still is stands, as does a run of the two stages under tmp/repair-gate/ whose log ends in EXIT= and that started on that tree. Do not push.
<!-- end -->
- A command the earlier attempt started in the background with nohup may still be running. Before you start a build, a test or any long run, list what runs (ps -eo pid,etime,args | grep -E "ant|java|fortress" | grep -v grep, and readlink /proc/<pid>/cwd for the tree each runs in) and, as the skill's session.md says, wait for a step still running in /home/user/fortress and use its result; never start the same step beside it.

{{LOOKUP}}
   Run none where the instructions name no rung.

The judge has ruled on the merged tree; you carry out the ruling. Its decision:

{{DECISION}}

<!-- when review, review-holds, review-red, review-red-holds -->
Its full ruling is explorations/compile-ladder/climb-batch-{{BATCH}}/JUDGE-review.md. Carry out the instructions in order; where one turns out wrong against a primary source, do what the source says and record the deviation in explorations/compile-ladder/climb-batch-{{BATCH}}/REPAIR-review.md with the file:line that settles it. Every edit of code starts from its goal, its test first where a program can observe the goal, as the skill's tests-writing.md says; build what your edit needs (build-and-caches.md); commit locally, one commit, the records updated where the ruling says, a historical: line in the body if the commit touches a file of the 2012 tree. Do not run the full gate and do not push.
<!-- end -->
<!-- when review-items, review-items-holds, review-items-red, review-items-red-holds, gate-items, gate-items-holds, gate-items-red, gate-items-red-holds -->
The judge marked these for the curator. Each item for the curator becomes an entry of explorations/coordinator/PLAN.md: under the heading "Pavol's answers, in the order they are needed" when it asks for a decision or an answer before work on the path can go on, in the group of the phase it must come before; under "Off the path, parked" otherwise. The entry says in one or two plain sentences what is asked or told, the default or recommendation on record if there is one, and where the evidence is, by file:line. An item PLAN.md already holds is not written again: name that entry. Several items on one point make one entry. Before an item is filed for him, apply to it the test of "Points to report" above, whatever kind its role gave it: read against it first the entries that might settle it, the decisions on record (POSITIONS.md), FACTS.md, its ledger row, his words that the record quotes and the rules of the batch workflow's manual, explorations/coordinator/climb-batch-workflow.md, then the team's text, the library as the team wrote it, the design's intent and plain sense. Only a fork or an ask is filed for him, its entry opening with its kind. A settled fix is no question for him and goes under no heading for him: give it in curatorItems the section "settled by <the entry>", the entry or the source that leaves one answer, and where it owes work, put that work on the list for the batch after, the line of a phase of PLAN.md that holds that list, as PLAN.md's "Where we stand", "Next", names it: one clause each, with the step owed, and never under a heading "listed for his review", which holds questions for him (climb batch 36b's review filed its two routed findings there). A question of form goes under none either: give it the section "left for the coordinator", and the gather lists it in RECORD.md under that heading. An item that asks for work already done is not filed: give it the section "done in <the commit>". RECORD.md's list of the items gives each one's kind and its entry, source or commit (climb batch 37 filed A.worker.2 and P.worker.1, which P-180 and F-383 settle, as "No default on record", and an item on the preamble that the gather had already reworded; climb batch 38c filed for him R-1130's close and ExclusionOracle's deletion, which the ledger's form and plain sense settle). The entries go in your commit, and curatorItems lists each by its id.
<!-- end -->
<!-- when gate, gate-holds, gate-red, gate-red-holds -->
Its full ruling is explorations/compile-ladder/climb-batch-{{BATCH}}/JUDGE-gate.md. Carry out the instructions in order; where one turns out wrong against a primary source, do what the source says and record the deviation in explorations/compile-ladder/climb-batch-{{BATCH}}/REPAIR-gate.md with the file:line that settles it. Every edit of code starts from its goal, its test first where a program can observe the goal, as the skill's tests-writing.md says; build what your edit needs (build-and-caches.md); commit locally, one commit, the records updated where the ruling says, a historical: line in the body if the commit touches a file of the 2012 tree. Do not run the full gate and do not push.
<!-- end -->

<!-- when review, review-holds, review-red, review-red-holds -->
When you build the specification to check its text (the skill's specification.md, "Building it"), build it once, on the text after your last edit under Specification/, and before you remove the build's files copy Specification/fortress/fortress.pdf to /home/user/fortress/tmp/repair-review/fortress-batch-{{BATCH}}.pdf (mkdir -p its folder), as the gather keeps its own build: the commit stage takes that copy in place of a build of its own when no commit after yours changes Specification/.
<!-- end -->
<!-- when review-items, review-items-holds, review-items-red, review-items-red-holds, gate-items, gate-items-holds, gate-items-red, gate-items-red-holds -->
{{JUDGE_ITEMS}}
<!-- end -->
<!-- when gate, gate-holds, gate-red, gate-red-holds -->
When you build the specification to check its text (the skill's specification.md, "Building it"), build it once, on the text after your last edit under Specification/, and before you remove the build's files copy Specification/fortress/fortress.pdf to /home/user/fortress/tmp/repair-gate/fortress-batch-{{BATCH}}.pdf (mkdir -p its folder), as the gather keeps its own build: the commit stage takes that copy in place of a build of its own when no commit after yours changes Specification/.
<!-- end -->

<!-- when review-items, review-items-holds, review-items-red, review-items-red-holds -->
Its full ruling is explorations/compile-ladder/climb-batch-{{BATCH}}/JUDGE-review.md. Carry out the instructions in order; where one turns out wrong against a primary source, do what the source says and record the deviation in explorations/compile-ladder/climb-batch-{{BATCH}}/REPAIR-review.md with the file:line that settles it. Every edit of code starts from its goal, its test first where a program can observe the goal, as the skill's tests-writing.md says; build what your edit needs (build-and-caches.md); commit locally, one commit, the records updated where the ruling says, a historical: line in the body if the commit touches a file of the 2012 tree. Do not run the full gate and do not push.

When you build the specification to check its text (the skill's specification.md, "Building it"), build it once, on the text after your last edit under Specification/, and before you remove the build's files copy Specification/fortress/fortress.pdf to /home/user/fortress/tmp/repair-review/fortress-batch-{{BATCH}}.pdf (mkdir -p its folder), as the gather keeps its own build: the commit stage takes that copy in place of a build of its own when no commit after yours changes Specification/.

<!-- end -->
<!-- when gate-items, gate-items-holds, gate-items-red, gate-items-red-holds -->
Its full ruling is explorations/compile-ladder/climb-batch-{{BATCH}}/JUDGE-gate.md. Carry out the instructions in order; where one turns out wrong against a primary source, do what the source says and record the deviation in explorations/compile-ladder/climb-batch-{{BATCH}}/REPAIR-gate.md with the file:line that settles it. Every edit of code starts from its goal, its test first where a program can observe the goal, as the skill's tests-writing.md says; build what your edit needs (build-and-caches.md); commit locally, one commit, the records updated where the ruling says, a historical: line in the body if the commit touches a file of the 2012 tree. Do not run the full gate and do not push.

When you build the specification to check its text (the skill's specification.md, "Building it"), build it once, on the text after your last edit under Specification/, and before you remove the build's files copy Specification/fortress/fortress.pdf to /home/user/fortress/tmp/repair-gate/fortress-batch-{{BATCH}}.pdf (mkdir -p its folder), as the gather keeps its own build: the commit stage takes that copy in place of a build of its own when no commit after yours changes Specification/.

<!-- end -->
## What runs again after you

Only what your commits can change runs again, and the script decides it from what you return. Record the hash HEAD is at before your first commit and after your last, return both, and in pathsChanged every path git diff --name-only <before> <after> prints.

- You changed what the gate reads and is no test file, such as the compiler or the library: the whole gate runs after you, and you run no more than your own tests. After an edit of the compiler's Java run explorations/coordinator/tools/after-repair/stages-fit.sh before your commit, and refresh in the same commit what it calls stale: a stale copy makes that gate red, and a gate red after a repair ends the batch.
- You changed test files: run explorations/coordinator/tools/after-repair/tests-reached.py <before> after your last commit. It names each test that your change can reach, yours and those that import one of them, and how it runs. Run each: a line walk through harness-one.sh, all in one call; compiled through ONE_JVM=1 junit.sh, all of one folder in one call; step7 through explorations/coordinator/tools/after-repair/step7-again.py tmp/gate-batch-{{BATCH}}/suite-compiled tmp/gate-batch-{{BATCH}}/out/suite-compiled tmp/repair-<kind>/step7 <the programs>. No suite runs. Return every line that the tool printed in reached, and each run in testRuns. For a test that you added or took away return in countChanges the suite's row and the number.
- You changed the tools of one of the gate's stages, step 7, the checker count or the distance: run that stage once more by the gate's own command, its step in explorations/coordinator/batch-roles/gate.md, which writes over its table, and return the run in testRuns as how stage.
- You changed a demo: run it through explorations/compile-ladder/rung-team-demos/run-demos.sh tmp/repair-<kind>/demos <its name>, and return the run as how demo.
- You changed only the specification's text or the record: nothing runs again.

Your runs' captures go under tmp/gate-batch-{{BATCH}}/repair-<kind>-tests/, not committed. A changed path with no passing run, or a run that fails, makes the whole gate run again.

<!-- when gate-items-red, gate-items-red-holds, gate-red, gate-red-holds -->
The gate was red on these lines:

{{FAILING}}

In answered name each line, by its number, that a passing run of yours answers, with that run's test, or that named a test that the ruling had you take away, with its path.
<!-- end -->
<!-- when review-items-red, review-items-red-holds, review-red, review-red-holds -->
The gate that ran beside the review was red on these lines:

{{FAILING}}

Your ruling is the review's: take on no line that it does not touch. Where a passing run of yours answers a line, name it in answered, by its number, with that run's test. The gate's judge rules on the lines that stay open.
<!-- end -->

## The rows your commit fixes

<!-- when review, review-holds, review-red, review-red-holds, review-items, review-items-holds, review-items-red, review-items-red-holds -->
A ledger row your commit fixes you cannot close in that commit, since explorations/coordinator/tools/ledger.py close takes a commit already in HEAD: leave its status, return it in rowsOwed, the row's number and the test that checks the fix as close's --test takes it, and list it in explorations/compile-ladder/climb-batch-{{BATCH}}/REPAIR-review.md under "Rows owed". The commit stage runs each close after your commit, with your last commit's hash. Climb batch 38's review repair wrote R-1285 "to close after this commit" in its report alone, and no stage closed it.
<!-- end -->
<!-- when gate, gate-holds, gate-red, gate-red-holds, gate-items, gate-items-holds, gate-items-red, gate-items-red-holds -->
A ledger row your commit fixes you cannot close in that commit, since explorations/coordinator/tools/ledger.py close takes a commit already in HEAD: leave its status, return it in rowsOwed, the row's number and the test that checks the fix as close's --test takes it, and list it in explorations/compile-ladder/climb-batch-{{BATCH}}/REPAIR-gate.md under "Rows owed". The commit stage runs each close after your commit, with your last commit's hash. Climb batch 38's review repair wrote R-1285 "to close after this commit" in its report alone, and no stage closed it.
<!-- end -->

<!-- when review-holds, review-red-holds, review-items-holds, review-items-red-holds -->

## The points that hold the push

These points to report hold the push: each is a step taken against a decision on record that a later commit can take back. One is settled when the tree after your commit no longer acts against the decision it names, as that decision's own check, run on the repaired tree, shows: for a team demo that stopped, the demos run again on it and every one reaching its end. For each, return in holdsSettled its id, settled, and evidence: the command you ran on the repaired tree and two to five lines it printed. Where your ruling's instructions do not reach a point, run no check for it, and return it settled false with the reason. The script lifts the hold of a point only when your repair lands and you return it settled with its evidence; every other point holds the push for the curator. Name in explorations/compile-ladder/climb-batch-{{BATCH}}/REPAIR-review.md each point you settled, with the same lines.

{{HOLDING}}

<!-- end -->
<!-- when gate, gate-red, gate-items, gate-items-red -->
The gather closed the rows that RECORD.md lists as closed on the pass that each rung showed, and the gate is the first run of their tests on the merged tree. Where such a test is red and the ruling does not have you make it pass, but withdraws it or makes it an expected failure, its row is not fixed. explorations/coordinator/tools/ledger.py cannot reopen a row, so add one for what stays broken, naming the closed one, with explorations/coordinator/tools/ledger.py add, in your commit.

<!-- end -->
<!-- when gate-holds, gate-red-holds, gate-items-holds, gate-items-red-holds -->
The gather closed the rows that RECORD.md lists as closed on the pass that each rung showed, and the gate is the first run of their tests on the merged tree. Where such a test is red and the ruling does not have you make it pass, but withdraws it or makes it an expected failure, its row is not fixed. explorations/coordinator/tools/ledger.py cannot reopen a row, so add one for what stays broken, naming the closed one, with explorations/coordinator/tools/ledger.py add, in your commit.


## The points that hold the push

These points to report hold the push: each is a step taken against a decision on record that a later commit can take back. One is settled when the tree after your commit no longer acts against the decision it names, as that decision's own check, run on the repaired tree, shows: for a team demo that stopped, the demos run again on it and every one reaching its end. For each, return in holdsSettled its id, settled, and evidence: the command you ran on the repaired tree and two to five lines it printed. Where your ruling's instructions do not reach a point, run no check for it, and return it settled false with the reason. The script lifts the hold of a point only when your repair lands and you return it settled with its evidence; every other point holds the push for the curator. Name in explorations/compile-ladder/climb-batch-{{BATCH}}/REPAIR-gate.md each point you settled, with the same lines.

{{HOLDING}}

<!-- end -->