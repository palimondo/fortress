# Test first in the batch workflow script: the draft change, 2026-12-18

**Applied** on 2026-12-19 (`b052d72a28`), and overtaken since: the rebuilt workflow of 2026-12-23 holds each role's instructions in a file of its own, `explorations/coordinator/batch-roles/`. What follows is the draft.

A draft for the curator. The batch workflow script, `explorations/coordinator/climb-batch-workflow.js`, and its manual, `explorations/coordinator/climb-batch-workflow.md`, still ask every rung for a test seen failing first. P-102, as the curator restated it today (`explorations/coordinator/tools/facts-extract.sh 'P-102'`; `POSITIONS.md:150`), says otherwise: work starts from its goal; where a Fortress program can observe the goal, the test that observes it comes first, and the worker says how it will fail, sees it fail that way, makes the change and sees it pass; where no program can observe the goal, no test is made up for it, and the worker says what shows the goal met; sense decides where the practice applies, not the rule's letter. The `fortress-repo` skill says the same since `138ab709b4` and `378aeead0d` (`SKILL.md`, "Rules for every task"; `references/tests-writing.md`, "The order").

Nothing here is applied: the curator sees the words of any change to the script before it is made. Each passage below gives where it is (the function or constant, and its line at `a2c2e06c74`), its current words and the words that would replace them. A passage that changes in two places has two spans, (a) and (b). A script span is quoted as the source holds it, with its `\'` escapes; a manual span as the Markdown holds it. Each current span occurs once in its file. All the spans below, applied in order to copies of the two files, leave a script that `node --check` accepts and that holds no backtick and no non-ASCII character (the script's own rule, its header). Under each passage, one line says what it makes a worker, a skeptic or another role do differently on a rung that fixes a defect and on a pure consolidation such as K1 (climb batch 42b, `CLIMB-BATCH-42.md`, "K1": proved by the byte oracle, no test first).

Revised 2026-12-19, at the coordinator's message, after a check of the patched script: each option applied to copies of the two files at `main`'s head, every span found once at its line, the copies read passage by passage in place, and `tools/workflow-scenarios.js` run on each patched script, 'problems: 0' on each before and after the revision. The revision adds one span and changes four: S3 (a)'s new words keep the clause "and nothing the build already runs catches" (`84f3077666`, the curator's word of 2026-12-17) and give "the essence of the defect" its antecedent again; S7 gains a span, (b), which keeps check 2's reading of the failing run whole for the test that comes first and for no other, and its former (b), now (c), adds that a test which does not come first is no defect for passing on the base; S14's span now reaches "one you do not gets home 2 or 3", reworded so that it cannot be read as a defect that no program can observe; M5 restates S7 (c), as the manual matches the script. The sentences that the check found and that the draft leaves, each with why, are under "Found by the check of the patched script, and left".

Count: 22 passages in the script's prompt texts, 9 in the manual; and, apart, 6 in the script's own description and comments, which no agent reads.

## What was read, and what stays

Every prompt text of the script outside its `MANIFEST` block: the head, the rung worker (`rungRole`, `stagesStep`, `briefingStep`), the skeptic (`skepticRole`), the judge (`judgeRole`), the repair round (`repairPrompt`), the gather, the review, the gate and its second run, the stages sent back, the repair on the merged tree with its steps, the commit stage, the retry and resume lines (`recover*`, `resumedStep`, `retryHead`), and the schemas' descriptions, which the agents read. Then the manual whole.

Read and left as they are:

- The judge's text (`judgeRole`) asks no rung for a test; "which takes its test with it" describes what a revert does.
- `rungRole` step 3's branch for a rung whose test is the stage, and the skeptic's check 1 in that branch: they speak of the walk tests that the rung's section names, which observe goals. Only "as for any rung" changes (S1).
- `stagesStep`, "the failing-then-passing test of a library site is the stage": a stage rung's proof; no rung of batch 42 is one.
- The skeptic's trim, "its behaviour unchanged, so that no test can fail first": it already says what P-102 says.
- `rungRole` step 8, "The first XXX test you add is shown red on a deliberate fix": the procedure of an `XXX` test, not test first.
- `RUNG_SCHEMA.recordedPass`: not a required field; a rung with no test leaves it out.
- "Commit each fix with its test in one commit" (the skeptic): read after S11 (b), it binds only a fix that has a test.
- The `MANIFEST` block (`BATCH_INTRO` and the rungs' sections): the batch's generator writes it from the batch record for each run, and it says rung by rung where a test comes first (run 1's U: "with no test first and no fix"; run 2's K1 in `CLIMB-BATCH-42.md`, section 3). It is outside this draft.
- The gather, the gate, the gate's second run, the stages sent back and the commit stage: no passage on test first.

## Found by the check of the patched script, and left

- The `MANIFEST` block's `BATCH_INTRO` (script line 925 at `a2c2e06c74`, run 1's intro): "Take each step in its section's order, each test with its expected failure echoed and seen before its change, each step its own commit". The generator writes it from the batch record's section 6, "What every agent of run N reads first" (`compile-ladder/plan-42/manifest/gen42.py`), so it is corrected in the record, not in the script: run 2's intro in `CLIMB-BATCH-42.md` now asks the test first where a Fortress program can observe a step's goal, and no test made up where none can (`3415c162f8`), and reaches the script at run 2's splice. Run 1's intro is the record of what run 1 read.
- The manual's "Rung worker", line 113, "... and the run must fail that way": left, since the bullet opens "Where a test comes first" (M3), which scopes it.
- The manual's "What a batch commits", line 37, "Whether a worker wrote its test first and saw it fail is read in its transcript": left, since it says where the order is read and asks nothing of a rung.
- `RUNG_SCHEMA.rowsClosed`, line 1426, "each row the rung fixes, with the test that closes it": left, since it asks for no failure seen first, and `ledger.py close` takes none for its test, with a note giving the reason, where no program observes a row's fix (`ledger.py`, `close_test`).
- The skeptic's "Commit each fix with its test in one commit", line 1296: left, since, read after S11 (b), it binds only a fix that has a test (above).

## The script's prompt texts

### S1. `stagesStep`, the branch for a rung whose test is the stage, line 1104

```current
Beside it, the walk tests your section names, each through the harness, test first as for any rung.
```

```new
Beside it, the walk tests your section names, each through the harness, test first as step 3 says.
```

Defect: no change; K1: no change. It reaches only a rung whose test is the checker count or the distance stage (none in batch 42), whose named walk tests then follow step 3 and not a rule for any rung.

### S2. `rungRole`, step 1, the take-over after a kill, line 1136

```current
take over from that head, its commits yours to verify, not to redo, and test first still holding.
```

```new
take over from that head, its commits yours to verify, not to redo, and test first still holding where step 3 asks for it.
```

Defect: no change, since step 3 asks for the test. K1: a resumed or repair-round K1 worker is no longer told that a test-first order binds the work it takes over.

### S3. `rungRole`, step 3, the test, line 1141

(a)

```current
3. The test, first, where your change fixes a wrong outcome that a program can show and nothing the build already runs catches, as the skill\'s tests-writing.md says ("The order"; "Promoting an XXX test"):
```

```new
3. Your goal, and its test first. Say what your change makes true: its goal. Where a Fortress program can observe the goal, the test that observes it comes first, written into the suite or found there, as the skill\'s tests-writing.md says ("The order"; "Promoting an XXX test"). Where your change fixes a defect, a wrong outcome that a program can show and nothing the build already runs catches, you write that test:
```

(b)

```current
A rung whose change no program can observe writes no test first: a pure clean-up proved by the byte oracle, a rename that an existing test already exercises, a move of tests that pass in their new place. Its section names the proof, and you run it.
```

```new
Where no program can observe the goal, make up no test for it: say in REPORT.md what shows the goal met, the proof your section names where it names one, and run that. Sense decides where this practice applies, not the rule\'s letter: where these lines do not fit your change, judge what the practice asks of it, and say why in REPORT.md.
```

Defect: the worker first states the goal, the defect fixed; where nothing the build already runs catches the defect, it writes the test and keeps today's order (the expected failure echoed, the test seen failing on the base through the harness, the fix, the pass), and where a test already in the suite observes the goal, such as an `XXX` test to promote, that test serves. (a) keeps today's clause "and nothing the build already runs catches", the curator's word of 2026-12-17 (`84f3077666`), and its "a defect" is the antecedent of "the essence of the defect", which follows it in the file. K1: the worker states the goal, judges that no program can observe it, writes no test and reports the byte oracle as what shows the goal met, by the principle and not by finding K1 in a list; where it judges otherwise, it says why.

### S4. `rungRole`, step 5, the edit, line 1143

```current
5. The edit, as small as the test needs,
```

```new
5. The edit, as small as its goal needs,
```

Defect: no change in practice, since its test observes the goal. K1: the edit is sized by its goal, not by a test it has none of.

### S5. `rungRole`, "What you write", `REPORT.md`, line 1166

```current
the failing run\'s lines and the passing run\'s line, each with its command;
```

```new
the failing run\'s lines and the passing run\'s line, each with its command, or, where no program can observe the goal, what shows it met;
```

Defect: no change. K1: `REPORT.md` gives the byte oracle's run in the place of the run lines, as asked and not as a gap.

### S6. `skepticRole`, the take-over after a kill, line 1252

```current
a program whose output is whole is not run again, and test first still holds.
```

```new
a program whose output is whole is not run again, and test first still holds where a program can observe a fix\'s goal.
```

Defect: no change. K1: a resumed skeptic does not look for a failing run of a fix that no program can observe.

### S7. `skepticRole`, check 2, line 1270

(a)

```current
'2. Test first, read in the worker\'s transcript, each point by its time and call id:
```

```new
'2. The goal, and its test first. Judge first, by sense and not by the rule\'s letter, whether a Fortress program can observe the rung\'s goal, as the worker\'s step 3 asks. Where one can, read in the worker\'s transcript that the test came first, each point by its time and call id:
```

(b)

```current
A test the transcript does not show failing on the base\'s code,
```

```new
A test that comes first, one that observes the goal, which the transcript does not show failing on the base\'s code,
```

(c)

```current
is a defect of the change, which you fix ("What you do with a finding"). A rung that edits only prose has no failure to see: its text is checked against the tree and the decisions on record.',
```

```new
is a defect of the change, which you fix ("What you do with a finding"), and so is a goal that a program can observe and that no test observes. Where no program can observe the goal, no test is owed: check that what REPORT.md says shows the goal met does show it. A test that does not come first, one a rung adds where no program can observe its goal or one that guards behaviour that already holds (a guard case beside a fix or a consolidation, a case that passes today written into its family), passes on the base as on the head, and its pass on the base is no defect: check that it passes on the head and exercises what it is there to show (check 5). A rung that edits only prose has no failure to see: its text is checked against the tree and the decisions on record.',
```

Defect: the skeptic reads the order in the transcript as today for the test that observes the goal, and now also holds as a defect a goal that a program could observe and that the worker left with no test; a guard case beside the fix, green on the base and on the head (run 1's C had five beside its four red tests), is no longer a defect by the letter of check 2. K1: the skeptic no longer finds K1's missing failing run a defect to fix (today only a prose rung is spared here); it checks that the byte oracle's run shows the goal met, and that K1's guard cases (A13 to A15), like run 1's U's cases, pass on the head, with no defect found in their passing on the base. (b) was added at the revision of 2026-12-19: without it, "A test the transcript does not show failing on the base's code ... is a defect of the change" stood outside the "Where one can" sentence and held every test.

### S8. `skepticRole`, check 3, line 1271

```current
only that, as small as its test needs,
```

```new
only that, as small as its goal needs,
```

Defect: no change. K1: the skeptic judges the edit's size against its goal.

### S9. `skepticRole`, check 5, line 1273

```current
'5. The test exercises the defect;
```

```new
'5. The test exercises what it is there to show, a fix\'s test the defect;
```

Defect: no change. K1: the skeptic checks that K1's guard cases exercise the shapes that K1's rewrite touches, not a defect that K1 does not fix.

### S10. `skepticRole`, "What you do with a finding", a correction, line 1295

```current
An assertion or a test you add is seen failing through the harness on the base\'s code, run with the old code tool (the skill\'s worktrees.md, "Running the old code"), and passing on the head: the fix is already in the tree, so the base is where it fails.
```

```new
An assertion or a test you add that observes the rung\'s goal is seen failing through the harness on the base\'s code, run with the old code tool (the skill\'s worktrees.md, "Running the old code"), and passing on the head: the fix is already in the tree, so the base is where it fails; any other is seen passing on the head.
```

Defect: no change; an assertion of the fixed value still fails on the base first. K1: an assertion the skeptic adds to K1's guard is seen passing, not required to fail on a base where it cannot.

### S11. `skepticRole`, "What you do with a finding", a defect of the change, line 1296

(a)

```current
Fix it, test first: the program that measured it becomes
```

```new
Fix it, test first where a program can observe your fix\'s goal: the program that measured it becomes
```

(b)

```current
after your last fix (the skill\'s tests-running.md). Commit each fix with its test in one commit
```

```new
after your last fix (the skill\'s tests-running.md). Where no program can observe your fix\'s goal, make up no test for it, and say in SKEPTIC.md what shows the fix right. Commit each fix with its test in one commit
```

Defect: a defect that a program measured is fixed test first, as today; one found only by reading, such as a copy left in place or a decision site made twice (the drift check), is fixed with no made-up test and its proof in `SKEPTIC.md`. K1: the same, and most of a consolidation's findings are of the second kind.

### S12. `skepticRole`, "Your verdict", line 1304

```current
its test\'s failing and passing lines and its commit,
```

```new
its test\'s failing and passing lines, or what shows it right where no program can observe its goal, and its commit,
```

Defect: no change. K1: `SKEPTIC.md` gives each such fix's proof where today it would owe run lines that do not exist.

### S13. `repairPrompt`, the ruling carried out, line 1391

```current
No second skeptic follows: your own test first, the merged-diff review and the gate are its check.
```

```new
No second skeptic follows: your own test first where step 3 asks for one, the merged-diff review and the gate are its check.
```

Defect: no change. K1: a repair round on K1 is not told that a test of its own, first, is part of its check.

### S14. `repairPrompt`, the instructions, line 1397

```current
Every defect you repair gets its assertion in a gated test, seen failing first, as step 3 says; one you do not gets home 2 or 3.
```

```new
Every defect you repair gets its assertion in a gated test, seen failing first, where a program can observe the repair\'s goal, as step 3 says; a defect you leave unrepaired gets home 2 or 3.
```

Defect: no change. K1: a defect the repair round repairs that no program can observe, such as a copy left in place, gets no made-up gated test. The span was widened at the revision of 2026-12-19: after the inserted clause, "one you do not" could be read as a defect that no program can observe, where it means one the round does not repair.

### S15. `RUNG_SCHEMA`, `landed`, line 1415

```current
'true if the edit is in place and its test passes'
```

```new
'true if the edit is in place and its test passes, or, where no program can observe its goal, its proof shows the goal met'
```

Defect: no change. K1: a resumed or repair-round K1 worker can return true on the byte oracle; with today's words it could return false for want of a test, which the script reads as stopped or dropped (`climb-batch-workflow.js:2777`, `:2817`).

### S16. `RUNG_SCHEMA`, `recordedFailure`, line 1420

```current
for a rung that edits only prose, none and why'
```

```new
where no program can observe the rung\'s goal, none, and what shows the goal met'
```

Defect: no change. K1: the field takes "none" and the byte oracle's run, where today only a prose rung has a "none".

### S17. `SKEPTIC_SCHEMA`, `fixes`, `test`, line 1447

```current
and its passing line, each with its command'
```

```new
and its passing line, each with its command; where no program can observe the fix\'s goal, none, and what shows the fix right'
```

Defect: no change for a measured defect. K1: a fix found by reading returns its proof here, not an empty test.

### S18. `SKEPTIC_SCHEMA`, `failureWasRecorded`, line 1457

```current
false for a rung that edits only prose'
```

```new
false where no program can observe the rung\'s goal'
```

Defect: no change. K1: false is the field's stated answer, not a lapse reported.

### S19. `reviewRole`, check 2, line 1714

(a)

```current
a defect fix has its test,
```

```new
a defect fix whose goal a program can observe has its test,
```

(b)

```current
never whole); a settled fix
```

```new
never whole), and one whose goal none can, what its maker says shows it right; a settled fix
```

The merged-diff review. Defect: no change. K1: the review does not mark a skeptic's or a repair's fix found by reading as lacking a failing test; it reads its maker's proof.

### S20. `mergedRepairRole`, line 2105

```current
Every edit of code is test first, as the skill\'s tests-writing.md says;
```

```new
Every edit of code starts from its goal, its test first where a program can observe the goal, as the skill\'s tests-writing.md says;
```

The repair on the merged tree. Defect: no change. On an edit that no program can observe, such as a consolidation's leftover copy deleted, it makes up no test and says what shows the edit right, as the skill's "The order" asks.

### S21. `recoverRung`, the lines of a second attempt, line 2573

```current
'Test first still holds: if the earlier attempt
```

```new
'Test first still holds where step 3 asks for it: if the earlier attempt
```

Defect: no change. K1: a second attempt at K1's worker is not told to see a test fail on the base.

### S22. `recoverSkeptic`, the lines of a second attempt, line 2592

```current
that its test was seen failing before it and passing after;
```

```new
that its test, where a program can observe its goal, was seen failing before it and passing after;
```

Defect: no change. K1: a second attempt at K1's skeptic does not look for a failing run of a fix that no program can observe.

## The manual

No agent's brief carries the manual; the gather and the review read its rules when they file an item for the curator (`ITEM_RULE`). Each change below keeps it matching the script passage it restates, and makes no agent act otherwise by itself.

### M1. The opening paragraph, line 10

```current
In one paragraph: each rung's worker does its rung test first in its own seeded worktree. Its skeptic checks it and fixes what it finds, test first.
```

```new
In one paragraph: each rung's worker does its rung in its own seeded worktree, from its goal, the test that observes the goal first where a Fortress program can observe it (P-102). Its skeptic checks it and fixes what it finds by the same practice.
```

Restates S3, S7 and S11.

### M2. "Rung worker", the order of work, line 111

```current
read the briefing; the test first (`tests-writing.md`, "The order");
```

```new
read the briefing; the goal, and the test that observes it first where a program can observe it (`tests-writing.md`, "The order");
```

Restates S3.

### M3. "Rung worker", the order read in the transcript, line 113

```current
- The test and the fix may share a commit; the order is read in the transcript (P-102, "Test first, the test kept.").
```

```new
- Where a test comes first, the test and the fix may share a commit; the order is read in the transcript (P-102, "Test first, a pragmatic practice.").
```

Restates S3, with P-102's title as `POSITIONS.md:150` holds it now.

### M4. "Rung worker", the rung with no test, line 128

```current
A rung that edits only prose has no test and no failure to see.
```

```new
A rung whose goal no Fortress program can observe writes no test for it, and its `REPORT.md` says what shows the goal met; sense decides where the practice applies, not the rule's letter (P-102). A rung that edits only prose has no test and no failure to see.
```

Restates S3 (b) and S5.

### M5. "Skeptic", check 2, line 139

```current
2. test first, read in the transcript by time and call id: the `Expected failure:` line echoed in the command that first ran the test, and the run failing that way;
```

```new
2. the goal and its test: where a Fortress program can observe the goal, test first, read in the transcript by time and call id: the `Expected failure:` line echoed in the command that first ran the test, and the run failing that way, an observable goal with no test a defect; where none can, what `REPORT.md` says shows the goal met; a test that does not come first, such as a guard of behaviour that already holds, no defect for passing on the base;
```

Restates S7; its last clause, S7 (c)'s, was added at the revision of 2026-12-19.

### M6. "Skeptic", a correction, line 154

```current
An assertion or a test it adds is seen failing on the base's code through the old code tool and passing on the head (`worktrees.md`, "Running the old code"): the fix is already in the tree, so the base is where it fails.
```

```new
An assertion or a test it adds that observes the rung's goal is seen failing on the base's code through the old code tool and passing on the head (`worktrees.md`, "Running the old code"): the fix is already in the tree, so the base is where it fails; any other is seen passing on the head.
```

Restates S10.

### M7. "Skeptic", a defect of the change, line 155

```current
- **A defect of the change** it fixes test first: a gated test or assertion seen failing on the worker's head, the fix, one build, the test seen passing, and the whole suite the fix reaches once after its last fix.
```

```new
- **A defect of the change** it fixes test first where a program can observe the fix's goal: a gated test or assertion seen failing on the worker's head, the fix, one build, the test seen passing, and the whole suite the fix reaches once after its last fix. Where none can, it makes up no test, and `SKEPTIC.md` says what shows the fix right.
```

Restates S11 and S12.

### M8. "Judge and repair round", the repair round, line 183

(a)

```current
It carries out the instructions in order, test first, and updates
```

```new
It carries out the instructions in order, test first where a program can observe a step's goal, and updates
```

(b)

```current
No skeptic follows it: its own test, the review and the gate check it.
```

```new
No skeptic follows it: its own test where it writes one, the review and the gate check it.
```

Restates S13 and S14.

### M9. "Review beside the gate", check 2, line 211

```current
it does what its finding says, its test seen failing on the worker's head and then passing in its maker's transcript, a settled fix's citation, a reverted fix gone.
```

```new
it does what its finding says, its test, where a program can observe its goal, seen failing on the worker's head and then passing in its maker's transcript, else what its maker says shows it right, a settled fix's citation, a reverted fix gone.
```

Restates S19.

## Apart: the script's own description and comments

No agent reads these: `meta` is what the Workflow tool shows of the run, and the comments are the script's. Left as they are, they would still say every rung is done test first. Offered for the same change, or to leave.

### O1. The header comment, lines 13 and 14

(a)

```current
// The shape since the redesign of 2026-10-08: each rung's worker does the rung test first;
```

```new
// The shape since the redesign of 2026-10-08: each rung's worker does the rung from its goal, test first where a program can observe it (P-102);
```

(b)

```current
// its skeptic checks it and fixes what it finds, test first; a judge rules only on a fix
```

```new
// its skeptic checks it and fixes what it finds, by the same practice; a judge rules only on a fix
```

### O2. `meta.description`, line 37

```current
each rung done test first by its worker
```

```new
each rung done from its goal by its worker, test first where a program can observe it,
```

### O3. `meta.phases`, "Rung", line 40

```current
the rung done test first in its own seeded worktree
```

```new
the rung done from its goal, test first where a program can observe it, in its own seeded worktree
```

### O4. `meta.phases`, "Skeptic", line 41

```current
what it finds it fixes, test first, and it marks
```

```new
what it finds it fixes, test first where a program can observe the fix\'s goal, and it marks
```

### O5. The comment above the skeptic, line 1203

```current
// context: it fixes, test first, builds its own fix once
```

```new
// context: it fixes, test first where a program can observe the goal, builds its own fix once
```

### O6. The comment above `repairPrompt`, line 1382

```current
// No second skeptic follows it: its own test first, the merged-diff review, which reads every
```

```new
// No second skeptic follows it: its own test first where one applies, the merged-diff review, which reads every
```
