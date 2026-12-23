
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
## Your tests, and whether the gate runs again

Record the hash HEAD is at before your first commit and after your last, return both, and in pathsChanged every path git diff --name-only <before> <after> prints. The script decides from it whether the gate runs again after you: a path the gate reads that is not a test file (under ProjectFortress/ or Library/, or build.xml) reruns the whole gate; the specification's text and other prose do not, and the first gate's tables stand beside a record of those paths; test files do not, when your runs below pass them, and where they do not, only the gate's stages that read those files run again, the first gate's other stages standing.

<!-- when review, review-holds, review-red, review-red-holds, review-items, review-items-holds, review-items-red, review-items-red-holds -->
Every test file you add or change you run in the harness on the merged tree, placed where the gate reads it, all the files of one corpus together in one JVM, as the gate's tracks run them (the skill's tests-running.md: ONE_JVM=1 junit.sh for the .test files of each compiled corpus, harness-one.sh once for the interpreter tests), each run captured under tmp/gate-batch-{{BATCH}}/repair-review-tests/, not committed. In testRuns return one entry per file: the file, the test paths its lines exercise, the summary row it adds to (fast-compiler/CompilerJUTest, fast-library/LibraryJUTest, or system), the JUnit cases it adds, its verdict (pass only when its run printed OK), and the capture. A test path you changed that no run exercises, a file you deleted among them, or a run that did not pass, reruns the gate's stages that read it.
<!-- end -->
<!-- when gate, gate-holds, gate-red, gate-red-holds, gate-items, gate-items-holds, gate-items-red, gate-items-red-holds -->
Every test file you add or change you run in the harness on the merged tree, placed where the gate reads it, all the files of one corpus together in one JVM, as the gate's tracks run them (the skill's tests-running.md: ONE_JVM=1 junit.sh for the .test files of each compiled corpus, harness-one.sh once for the interpreter tests), each run captured under tmp/gate-batch-{{BATCH}}/repair-gate-tests/, not committed. In testRuns return one entry per file: the file, the test paths its lines exercise, the summary row it adds to (fast-compiler/CompilerJUTest, fast-library/LibraryJUTest, or system), the JUnit cases it adds, its verdict (pass only when its run printed OK), and the capture. A test path you changed that no run exercises, a file you deleted among them, or a run that did not pass, reruns the gate's stages that read it.
<!-- end -->

<!-- when review-red, review-red-holds, review-items-red, review-items-red-holds -->
The gate that ran beside the review was red on these lines:
<!-- end -->
<!-- when gate, gate-holds, gate-red, gate-red-holds, gate-items, gate-items-holds, gate-items-red, gate-items-red-holds -->
The gate was red on these lines:
<!-- end -->

<!-- when review-red, review-red-holds, review-items-red, review-items-red-holds -->
{{FAILING}}

Your ruling is the review's: take on no line it does not touch. Where your ruling's edit is to the test a line names and your run passes it, that run answers the line. In failingAnswered return one entry per line, in order, with the answering file or empty. When every line is answered and your commit changed no path that reruns the gate, no gate judge and no gate repair run after you.


<!-- end -->
<!-- when gate, gate-holds, gate-red, gate-red-holds, gate-items, gate-items-holds, gate-items-red, gate-items-red-holds -->
{{FAILING}}

In failingAnswered return one entry per line, in order: the line, and the testRuns file whose passing run now answers it, or empty where none does. The gate does not run again only when every line is answered and your commit changed no path that reruns it. A line no passing run answers that names a test file you changed, as one you withdrew, reruns the gate's stages that read that file; any other such line reruns the whole gate.


<!-- end -->
## The checker count and the distance

<!-- when review, review-holds, review-red, review-red-holds, review-items, review-items-holds, review-items-red, review-items-red-holds -->
The gate's two stages read every path outside explorations/, Specification/, Documentation/, ProjectFortress/tests/, ProjectFortress/*_tests/, ProjectFortress/src/com/sun/fortress/tests/, ProjectFortress/src/com/sun/fortress/interpreter/evaluator/ or ProjectFortress/src/com/sun/fortress/interpreter/glue/: the checker's Java and Scala, the code the build generates, the library (FACTS.md, F-111). Two of their tools hold files of the tree in another form. The count stage runs an instrumented copy of ProjectFortress/src/com/sun/fortress/compiler/StaticChecker.java from explorations/coordinator/tools/checker-count/shadow-src/ ahead of the build and checks the tracked file's checksum (explorations/coordinator/tools/checker-count/run.sh, STOCK_SHA): a change of that file turns its table SHADOW STALE, red, until the copy, its instrumentation hunks put back, and the checksum are refreshed (python3 explorations/coordinator/tools/checker-count/test_run.py checks run.sh). The distance stage makes its shadows from ProjectFortress/src/com/sun/fortress/Shell.java, ProjectFortress/src/com/sun/fortress/compiler/StaticChecker.java, ProjectFortress/src/com/sun/fortress/compiler/Desugarer.java, ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java, ProjectFortress/src/com/sun/fortress/compiler/phases/CodeGenerationPhase.java, ProjectFortress/src/com/sun/fortress/compiler/phases/DesugarPhase.java, ProjectFortress/src/com/sun/fortress/compiler/phases/TypeCheckPhase.java, ProjectFortress/src/com/sun/fortress/nodes_util/NodeComparator.java by text edits that must each match once (explorations/coordinator/tools/distance/shadow-patch.py and add-patch.py; its run.sh reads the line of Shell.java that opens useCompilerLibraries): a change of an anchored line stops it with no table until the anchor is refreshed, which python3 explorations/coordinator/tools/distance/shadow-patch.py ProjectFortress/src/com/sun/fortress tmp/repair-review/shadow-src && python3 explorations/coordinator/tools/distance/add-patch.py tmp/repair-review/shadow-src checks without a run. Climb batch 38's review repair changed StaticChecker.java and ran neither stage, and the gate after it was red on the stale copy: a second ruling, repair and gate, 0.53M and 71 minutes (reviews/batch-38-review.md, process finding 2).
<!-- end -->
<!-- when gate, gate-holds, gate-red, gate-red-holds, gate-items, gate-items-holds, gate-items-red, gate-items-red-holds -->
The gate's two stages read every path outside explorations/, Specification/, Documentation/, ProjectFortress/tests/, ProjectFortress/*_tests/, ProjectFortress/src/com/sun/fortress/tests/, ProjectFortress/src/com/sun/fortress/interpreter/evaluator/ or ProjectFortress/src/com/sun/fortress/interpreter/glue/: the checker's Java and Scala, the code the build generates, the library (FACTS.md, F-111). Two of their tools hold files of the tree in another form. The count stage runs an instrumented copy of ProjectFortress/src/com/sun/fortress/compiler/StaticChecker.java from explorations/coordinator/tools/checker-count/shadow-src/ ahead of the build and checks the tracked file's checksum (explorations/coordinator/tools/checker-count/run.sh, STOCK_SHA): a change of that file turns its table SHADOW STALE, red, until the copy, its instrumentation hunks put back, and the checksum are refreshed (python3 explorations/coordinator/tools/checker-count/test_run.py checks run.sh). The distance stage makes its shadows from ProjectFortress/src/com/sun/fortress/Shell.java, ProjectFortress/src/com/sun/fortress/compiler/StaticChecker.java, ProjectFortress/src/com/sun/fortress/compiler/Desugarer.java, ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java, ProjectFortress/src/com/sun/fortress/compiler/phases/CodeGenerationPhase.java, ProjectFortress/src/com/sun/fortress/compiler/phases/DesugarPhase.java, ProjectFortress/src/com/sun/fortress/compiler/phases/TypeCheckPhase.java, ProjectFortress/src/com/sun/fortress/nodes_util/NodeComparator.java by text edits that must each match once (explorations/coordinator/tools/distance/shadow-patch.py and add-patch.py; its run.sh reads the line of Shell.java that opens useCompilerLibraries): a change of an anchored line stops it with no table until the anchor is refreshed, which python3 explorations/coordinator/tools/distance/shadow-patch.py ProjectFortress/src/com/sun/fortress tmp/repair-gate/shadow-src && python3 explorations/coordinator/tools/distance/add-patch.py tmp/repair-gate/shadow-src checks without a run. Climb batch 38's review repair changed StaticChecker.java and ran neither stage, and the gate after it was red on the stale copy: a second ruling, repair and gate, 0.53M and 71 minutes (reviews/batch-38-review.md, process finding 2).
<!-- end -->

<!-- when review, review-holds, review-red, review-red-holds, review-items, review-items-holds, review-items-red, review-items-red-holds -->
Where your commit changes one of those files, refresh in the same commit the copy, the checksum or the anchors it made stale, and run both stages once on the merged tree after your last commit, your build current; where it changes another path the stages read and the judge's instructions name the stages, run both the same way; where it changes the stages' own tools (explorations/coordinator/tools/checker-count/, explorations/coordinator/tools/distance/) and no path the gate reads, run the stage whose tools you changed. From /home/user/fortress, mkdir -p tmp/repair-review, then the distance stage first and the count stage after it, with nothing beside it, each detached and waited for with wait_for (the skill's session.md, "Long commands"):
<!-- end -->
<!-- when gate, gate-holds, gate-red, gate-red-holds, gate-items, gate-items-holds, gate-items-red, gate-items-red-holds -->
Where your commit changes one of those files, refresh in the same commit the copy, the checksum or the anchors it made stale, and run both stages once on the merged tree after your last commit, your build current; where it changes another path the stages read and the judge's instructions name the stages, run both the same way; where it changes the stages' own tools (explorations/coordinator/tools/checker-count/, explorations/coordinator/tools/distance/) and no path the gate reads, run the stage whose tools you changed. From /home/user/fortress, mkdir -p tmp/repair-gate, then the distance stage first and the count stage after it, with nothing beside it, each detached and waited for with wait_for (the skill's session.md, "Long commands"):
<!-- end -->

<!-- when review, review-holds, review-red, review-red-holds, review-items, review-items-holds, review-items-red, review-items-red-holds -->
        nohup bash -c '( explorations/coordinator/tools/distance/run.sh tmp/repair-review/distance.txt tmp/repair-review/distance ) > tmp/repair-review/distance-run.txt 2>&1; echo EXIT=$? >> tmp/repair-review/distance-run.txt' >/dev/null 2>&1 &
        nohup bash -c '( explorations/coordinator/tools/checker-count/run.sh tmp/repair-review/checker-count.txt tmp/repair-review/checker-count ) > tmp/repair-review/count-run.txt 2>&1; echo EXIT=$? >> tmp/repair-review/count-run.txt' >/dev/null 2>&1 &
<!-- end -->
<!-- when gate, gate-holds, gate-red, gate-red-holds, gate-items, gate-items-holds, gate-items-red, gate-items-red-holds -->
        nohup bash -c '( explorations/coordinator/tools/distance/run.sh tmp/repair-gate/distance.txt tmp/repair-gate/distance ) > tmp/repair-gate/distance-run.txt 2>&1; echo EXIT=$? >> tmp/repair-gate/distance-run.txt' >/dev/null 2>&1 &
        nohup bash -c '( explorations/coordinator/tools/checker-count/run.sh tmp/repair-gate/checker-count.txt tmp/repair-gate/checker-count ) > tmp/repair-gate/count-run.txt 2>&1; echo EXIT=$? >> tmp/repair-gate/count-run.txt' >/dev/null 2>&1 &
<!-- end -->

<!-- when review, review-holds, review-red, review-red-holds, review-items, review-items-holds, review-items-red, review-items-red-holds -->
Then, in a call set up whole as build-and-caches.md gives it, that sources explorations/coordinator/tools/gate-functions.sh: checker_compare "$(last_landed_checker_count)" tmp/repair-review/checker-count.txt{{CHECKER_DECLARED}}; and explorations/coordinator/tools/distance/compare.sh "$(last_landed_distance)" tmp/repair-review/distance.txt. Return each run in stageRuns: the stage (checker-count or distance), the short hash HEAD was at when it started, its verdict, and the compare's lines. A red run you fix, where the judge's instructions reach it, and run again. The gate after you takes a green run on the code it measures, by copying it from tmp/repair-review/, and does not run that stage again: no stage measures a code state that another stage ran (the coordinator's batch.md, "The workflow"). The script checks your pathsChanged against the copied and anchored files above: where one is among them and stageRuns lacks a green run of either stage on your last commit, it sends you back to run them.
<!-- end -->
<!-- when gate, gate-holds, gate-red, gate-red-holds, gate-items, gate-items-holds, gate-items-red, gate-items-red-holds -->
Then, in a call set up whole as build-and-caches.md gives it, that sources explorations/coordinator/tools/gate-functions.sh: checker_compare "$(last_landed_checker_count)" tmp/repair-gate/checker-count.txt{{CHECKER_DECLARED}}; and explorations/coordinator/tools/distance/compare.sh "$(last_landed_distance)" tmp/repair-gate/distance.txt. Return each run in stageRuns: the stage (checker-count or distance), the short hash HEAD was at when it started, its verdict, and the compare's lines. A red run you fix, where the judge's instructions reach it, and run again. The gate after you takes a green run on the code it measures, by copying it from tmp/repair-gate/, and does not run that stage again: no stage measures a code state that another stage ran (the coordinator's batch.md, "The workflow"). The script checks your pathsChanged against the copied and anchored files above: where one is among them and stageRuns lacks a green run of either stage on your last commit, it sends you back to run them.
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