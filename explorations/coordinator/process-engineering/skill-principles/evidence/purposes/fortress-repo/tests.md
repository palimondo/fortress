# What the rules of the three parts on tests are for

This is for the writer of `references/tests-writing.md`, `references/tests-running.md` and `references/gate.md`. The copies under `read/fortress-repo/references/` hold the facts, with a mark `[[tests n]]` where a rule stood. The numbers are those below.

**curator**
: Person in charge of the restoration of Fortress. He dictates, so his words hold slips of dictation. They stand here unchanged, with `…` where something is left out.

**coordinator**
: Session that talks with him and sends the workers.

**worker**
: Agent that does one task. It is the reader of the parts. It has a brief, and cannot ask the curator.

**reviewer**
: Agent that checks a worker's change before it lands. The batch's file for it is `explorations/coordinator/batch-roles/skeptic.md`.

**`XXX` test**
: Test that is expected to fail. It asserts the right answer, which the tree does not give yet. The suite counts it as passed while it fails, and turns red when the defect is gone.

How to read a purpose:

- **Moment:** when the worker should think of it.
- **Protects against:** what happened, or would happen, without it. Where the sources name no case, it says so.
- **His words:** each line is one message, by its ID and its time in UTC. `/home/user/fortress/.claude/skills/coordinator/scripts/workbench.py ID -C 2` shows it in its place.
- **Rests on:** whose word it is. "No message found" means that the sources name none, and that nothing more was searched.
- P-N is an entry of the record. `/home/user/fortress/explorations/coordinator/tools/facts-extract.sh 'P-102'` prints it, `'history:P-102'` his words behind it.

What he asked of the text on tests, which holds for all of them:

- `c65fb9c0-016b`, 11-19 06:23, on a list of the kinds of failure that a test can show: "It sounds like a recipe for ever growing rules section in a skill, whenever a new specific edge case that wasn't in the list is discovered. I find such writing style counterproductive."
- `ce56a148-5bd6`, 10-02 15:48: "Like why the fuck are you so obsessed with cargo cult testing? Practices that you do not know what they stand for." So each practice stands with what it is for.

1, 2, 3, 10 and 13 rest on the curator's word. 4, 6, 7 and 9 rest on it in part. 5, 8, 11, 12 and 14 rest on the coordinator.

---

## Writing a test

### 1. The test shows that the change did what it was for

**Moment:** the worker knows what its change is to make true, and has not touched the code yet. And again when the test fails: is this the failure that was meant?

A test that was seen to fail, and then passes, shows that the change did it. A test that was written afterwards and passes shows only that it passes. The failure counts only if it is the one that the worker foresaw. So the worker says how the test will fail before it runs it. If the test fails in another way, or passes, then the worker has not understood something: the test, the harness or the defect. That comes first, and the change waits.

What happens in the order: the test is written, with a plain name. Its first run is through the harness, on the code as it was. The line with the expected failure stands before that run. Then comes the change. The last run, after the last edit of code, passes.

Where the goal holds already, or no program can see it, nobody makes up a test. Then something else shows the goal met, and the report says what. Sense decides where the practice fits, and not the rule's letter.

**Protects against:** a test that failed for a reason of its own, and was taken for the proof of the defect. The curator raised it on 11-18, since the coordinator argued like a lawyer that a test had failed, and so the rule was kept. On the other side, tests for their own sake: on 12-16 a brief of the coordinator's asked for a failing test of a property of the build, which could pass by luck on the broken compiler, and a plan asked for a failing test of a renaming.

**His words:**
- `850e7deb-f2d7`, 09-17 16:50: "The workers should be writing the failing test, verifying that it is failing, doing the fix, and proving that it is working."
- `ada22f19-5d31`, 11-18 15:49: "if test fails for unexpected reason, that is not passing the test first rule. … state what the expected failure is, then run it. If it matches your expected failure, then you can start working on the implementation. If it fails for a different reason than you expected, you need to deal with those cases."
- `301c2905-6c49`, 10-04 01:08, on a commit for the test alone: "I would worry about increasing the ceremony burden."
- `c6ef401f-a93c`, 10-06 17:19, on edits of the specification: "the agents were confused about how to write test for specification edits"
- `b5a979b5-8df8`, 12-18 11:51: "The purpose was TDD. You start with the goal, observable test when needed. But there are cases where it doesn't apply … Like, you apply common sense"

**Rests on:** him; P-102, in the wording that he chose on 12-18. The line `Expected failure:` in the command before the run is the coordinator's form (11-20). It answers his question of 11-18 whether a reviewer can see the statement in the transcript. The reviewer's file looks for this very line, so its form stays in the copy as a fact. That the first run of all goes through the harness came from a fresh reader's flag of 11-20, settled by the coordinator.

**Rules that name one case of it:** to run the old code first if the tree holds the fix already; to state the failure again at each new run; to find out why, if the test passes at once.

**For the writer:** `SKILL.md` has the same purpose (core 8), and it must come to mind there, before any part is opened. This part then needs only the way to do it: what counts as the old code, the line, the harness.

### 2. The test holds the heart of the defect, and not the shape in which somebody met it

**Moment:** the worker has the program that showed the defect, and is about to copy it into the suite.

A probe finds a defect by chance, inside a program that was about something else. The worker asks what the core of the problem is, and writes that, as small and clean as it can. Such a test still says something when the program that it came from has long changed. It also finds the same defect in another dress.

**Protects against:** pieces of a probe or of microGPT in the suite, from which nobody can see what is being tested. The sources name no single test.

**His words:**
- `6bb5eee1-d028`, 09-29 20:55: "it is not about picking the specific case or shape of the problem that was discovered during some C4 exploration … Now I write it as a clean minimal version into the test suite and then I fix it. Like do not blindly transpose the issue from the probe like think about it what's the core problem and capture that"

**Rests on:** him.

### 3. A check that was worth making once is made at every gate, and says itself whether all is well

**Moment:** the worker wants to know whether something works, and is about to write a script, print two results and compare them, or put a program where no suite runs it.

A proof that was made once is gone the next day. As a test in a folder that the suites run, the same question is asked again at every later change. So what a Fortress program can check goes into such a test. The value that matters is asserted in it, so that the suite says green or red, and nobody has to read what was printed.

A check that no program can make, and a task that only measures, may still use a script. This stands in the copy.

**Protects against:** scripts that showed once that walk and the compiled path agree, and that nobody ran again. Outputs of the old state, made by each worker to compare with. And tests in a folder that nothing runs: the copy lists seven.

**His words:**
- `850e7deb-f2d7`, 09-17 16:50: "such a uh, one-off proof that does not leave a permanent check in the gate is not an acceptable process"
- `365a7f70-0a65`, 09-29 18:52: "Like, what is the purpose of a test suit that you just cannot run it and get a green? … why would you have to compare some values that it outputs? Those values must be part of the test."
- `059f97db-2d07`, 10-06 17:32: "when we are instructing it to write test than the test should become part of the test shoot that's the whole point" (suite)

**Rests on:** him; P-102 and P-103. That a new test goes into a folder that a suite runs, and none into `other_compiler_tests/`, follows from the tree as it is. The coordinator settled which folder is for what (10-08).

**For the writer:** core 9 has the assertion, and that no comparison with an earlier run is proposed. Here it is enough to say where the test goes and by what means it asserts.

### 4. A defect that was seen leaves something behind that notices when it is gone

**Moment:** a run shows something wrong, and it isn't what the worker came for. Or the worker is about to leave a defect for a later change.

Told only in a report, a defect is forgotten and found again. So whoever has seen it run wrong leaves a test in the suite: if the right answer is settled, an `XXX` test that asserts it. The day somebody repairs the defect, even by accident, this test turns red and says so. If the right answer is open, a test of today's behaviour holds the place, and a ledger row holds the question. The worker writes the test in the same change, also if a later one is to mend the defect, since it has the case before it now.

A repair comes before both. He wants defects mended as the work goes on, and not swept into the ledger. P-180 says it of the open rows that cite a file which the worker edits: those that need no decision are mended with the change, or the report says why a row stays.

This also holds for a defect that the run of a new test meets by the way, for one that a wrong compile in the gate's step 7 shows, and for a worker that may not edit the original tree. That worker leaves the ledger row, and its report says which of the three ways the defect needs.

**Protects against:** knowledge of a defect that ends in a report. A study of 10-22 found two rows of the ledger, R-336 and R-848, that had no test though the specification settles them.

**His words:**
- `bdebe40e-5a6f`, 10-07 04:44, on the three ways: "conflict between the text and the implementation now gets a ledger row and test of current behavior is, is correct. Uh, turning it in, into XXX test, that's too specific. That, that happens usually during the repair work, where we explicitly decide that, okay, for, for example, for, for a moment, we will tolerate the …" (marked)
- `10c1b14a-8cc2`, 11-23 08:47: "Position: clean up as we go … Don't just document and swipe issues under carpet in the gap ledger."

**Rests on:** him for the idea of the three ways and for repair first (P-180). The exact three, that each measured defect has to have one of them, and that the test comes in the change that met the defect, are the coordinator's, from the batch manual of September.

**For the writer:** the three ways stay in the copy as they are, since 13 places in the repository cite this heading. `compiler.md` 3 and `interpreter.md` 1 say the same of their area: this part is the home. A row needs a run that shows the gap (`records.md`).

### 5. An `XXX` test fails because of its defect, and because of nothing else

**Moment:** the worker has written an `XXX` test, runs it, and it is green.

Green means only that it failed. A slip in the test program fails just as well, and then the test stays green for ever, also after the repair. So the test names what it expects: the message of the refusal, the text of the exception, or that the program came as far as the failing part. To see that it can turn red, the worker takes the defect away for one run, and puts it back.

Once in a change is enough. The first `XXX` test shows that the worker has the mechanism right.

**Protects against:** an `XXX` test that watches nothing. The sources tell of workers that did it well in September (`explorations/compile-ladder/rung-inference-checker/REPORT.md`, "The `XXX` files shown red on a deliberate local fix"), and of none that went wrong.

**His words:** none that asks for it. On 09-20 at 06:02 he asked what the "XXX red demonstration" of a worker was (`75e90b56-946f`), and the coordinator explained it.

**Rests on:** the coordinator, from the batch manual of September.

**Facts that stay:** which keys the harness reads, the two files of a defect at run time, `REACHED`, and how the two runs are made. These forms are set by the harness.

### 6. A red `XXX` test is a question: was the defect repaired, or did the change break something?

**Moment:** an `XXX` test turns red. Or, better, before the edit: the worker looks which `XXX` tests hold the defect that it is about to mend.

If the change mends the defect, the test that waited for this is the worker's own failing test. So nothing new has to be written. It gets its plain name first, is seen to fail, and passes after the change. Then it guards what it waited for.

But some `XXX` tests of the compiler assert that a wrong program is refused. If one of these turns red, the refusal is lost, and the change is at fault. To rename such a test would hide it. No ledger row of an open defect names such a test: this tells the two apart.

**Protects against:** a second test of the same thing beside the old one. A lost refusal that is taken for a repair. The sources name no case of the second.

**His words:** the end of `bdebe40e-5a6f`, under 4.

**Rests on:** him, that the prefix goes with the repair. The order, name first, is the coordinator's, from batch 10. The warning about the refusals came in on 12-19 with the skill writer (F-48, F-140).

**One case of 1:** that the renamed test is seen to fail before the edit.

### 7. A test is found where one looks for it, and read at a glance

**Moment:** the worker names a test, adds a case, writes a message or a comment.

A test is read by somebody whose change has just turned it red. He wants to see what is checked, in one line. So the test is named by its topic and not by the batch that wrote it. One comment line says what it checks. The message of an assertion is short, and a reason that several of them share stands once, above them. The record's numbers don't go into it: they belong to the revival, and the test to the language.

A case that is asserted in one place can be found and changed there. So a new case goes to its like, and a second copy is wrong.

A citation of the specification must still be right when the text above it has grown. So it names the section and not the line. This stands in the copy as a fact.

**Protects against:** messages of two lines in the tests of numerals, and cases of one kind in two files (both 11-10). Line numbers that had moved: in autumn one commit had to take them out of all tests (`dc0eee2fe`).

**His words:**
- `c803c56a-5f9a`, 11-10 18:15: "those other cases from the specifications were already in the numeral tests, so they should stay just there. I don't want the same test case in several files. That's wrong."
- `1ee1fcee-998f`, 11-10 17:54: "can't you write something leaner? Who wants to write read error message from two lines? Let's keep it simple."

**Rests on:** him, for one place and for short messages. The name by topic, the one comment line without a pointer to the record, and the citation by section are the coordinator's.

### 8. The team's tests go on saying what the team wanted to know

**Moment:** a change makes a line of a test of the team's fail or no longer compile, and the shortest way is to change the line until it passes.

The line may have to be written differently, because the language is now stricter. What it checks stays: the same value, and every assertion. The report shows each such line before and after, since otherwise nobody notices that a check has grown weaker.

**Protects against:** a green suite that asks less than before. It came up in September, when the new number types broke lines of the team's tests.

**His words:** none that speaks of it. `9cd01a4d-258d`, 09-26 11:08, "Batch 5 go", let the batch run whose plan had it. The message that he answered tells of rewritten lines in six of the team's tests, but not of this rule.

**Rests on:** the coordinator. The entry that held it, P-123, was struck in October as a go that was used up. In spirit it follows from core 15, the team's work is kept.

### 9. What runs in parallel is tried in parallel, and once alone

**Moment:** the change touches what several tasks can write or load at once: a mutable variable, a field, an `atomic` block, library code that writes shared state, or the Java of tasks, transactions or the class loader.

At four threads a race can show. At one thread it can't, so a run at one thread says nothing about it. The run at one thread tells the other half: if the answer is wrong there too, it isn't a race. The two together also catch code that waits for a second thread. The harness always runs at four, so the run at one thread is the one that the worker has to add.

A test that fails only now and then has found something. Either the test lacks an `atomic`, or the tree has a defect. To run it at one thread only hides it.

**Protects against:** the suites ran at one thread until 10-08, and nobody noticed that they never tried the parallel part of a parallel language.

**His words:**
- `291b1375-3111`, 10-08 15:53: "by setting the thread to one, we turned off parallelism, which is the native part of Fortress. … We, we basically activated a blind spot" and "if parallelism makes something flaky, then the test is written wrong. Something needs to be atomic."

**Rests on:** him, for the parallel run and for a flaky test; P-125. That both counts of threads are run after such a change is the coordinator's, from the batch script. What the run at one thread tells is this reader's understanding: the sources give no reason.

---

## Running tests

### 10. The worker asks what its own change can have broken. The gate asks the rest, once

**Moment:** the change is made, and a run of everything seems careful. Or a brief, or habit, names a whole suite.

The work is split so that the cost of the whole is paid once, at the end, over everything that came together. A worker that runs a suite does the gate's work a second time, and slows everybody on the same four processors. It learns more from the few tests that use what it touched.

Which these are is a question of judgement, and the copy lists where to look. If they fill most of a folder, the worker takes those whose assertions depend on its change, and leaves the others. They run after the last edit of code, since an earlier run says nothing about the code that lands.

One way out was left. If a brief names a suite and says which wrong result only that suite would show, the worker runs it. If the brief names a suite without such a result, the worker leaves it and says so in its report.

The gate itself is run by whoever's brief asks for it, and by nobody else.

**Protects against:** four reviewers that ran whole suites at once in batch 42d: one took 50 minutes in place of 8. A probe that ran a suite for 45 minutes on an overloaded machine (12-23). Eight of eleven workers of that batch who each ran the demos in their own tree.

**His words:**
- `e04ad373-3622`, 12-22 13:49: "we have a gate step when we are running the suit, and the workers should be running only code that change in them, not the whole suit."
- `7b3fd593-7221`, 12-22 13:50: "we do not do work sequentially, but we work in parallel and then amortize the cost of the whole should run only at the end"
- `329c9103-c8f5`, 10-03 06:37, on a probe: "it shouldn't run the whole interpreter suite"
- `65aa661e-3886`, 12-23 04:01: "Probes aren't supposed to run whole suites!?!"
- `ed318f36-c5bb`, 10-06 17:47: "when you are changing one thing, you shouldn't not read on all tests unless there is a good reason for it" (rerun all)

**Rests on:** him. The way out and the narrowing of a full folder are the coordinator's (12-23).

**For the writer:** core 10 is the same purpose, and this part is its home. The older text named batch, landing and probe one by one, and said of each that the rule holds. These were answers to test readers: the purpose covers them. The copy keeps, for the first and the last, which gate then checks the change.

### 11. A test that passes alone and fails among others has found a defect

**Moment:** a test fails in a run of several, the worker runs it by itself, and it passes.

The suites run a whole folder in one JVM, so what one compile leaves behind can reach the next. A compiler that gives a different answer because of what it did before is wrong. So the worker runs its new tests together, as the suite will. If one fails only there, it notes which files ran, and records the defect. The run alone is no way around it. The same holds in the gate's step 7: a program whose compile gives something else there than alone shows a defect of the compiler, and its red line stays.

**Protects against:** state that stays in the compiler between two compiles. Batch 44 made the compiles in one JVM independent of each other. Before that, a refused `import java` could reach the next compile (R-1299), and the skill told workers how to live with it.

**His words:** the sources name none for tests. The larger purpose has them: core 7, a fault is repaired where it arises (`6c56cab5-65fe`; P-211).

**Rests on:** the coordinator, from a finding of batch 44, by P-211. It is one case of core 7.

### 12. The report shows what was checked, and what nobody has checked

**Moment:** the worker writes its report.

Whoever lands the change has to see on what it stands. So the report shows the failure that was expected, the failing run and the passing one, each with its command and a few lines of output, and the commit that it ran on, if the code is committed. If a run failed in another way than foreseen, the report gives the cause. A check by script has its command and its output there. For a goal that no program can observe, or that held already, it says what shows it.

What no suite looks at matters as much. The copy lists it: the bytecode optimizer, most grammars, `unparse`, reading a tree back, and races that one run doesn't hit. If the change is there, the worker's own tests are all that there is, and only the worker knows it. The same holds for a new case that runs only under walk, since then nothing asks the compiled path. A suite that a brief asked for and that was not run belongs here too.

**Protects against:** a green gate that is taken for a check of something that the gate never sees.

**His words:** none found for this part. He worried about the other side, that reporting draws workers away from their work (`838c1e78-504f`, 10-08; see core 18).

**Rests on:** the coordinator. What the suites do not check was gathered by a study, and he approved that it goes into the skill (page of 10-08).

**For the writer:** what a report holds has its home in `records.md` (record 1 and 4). Here only two things are needed: the runs around the change, and the gap in the net. A strong model reports its runs without being told. It does not say by itself that nobody else will check a thing.

### 13. The team's demos keep running

**Moment:** the change can alter what a program does under walk: walk itself, the parser, a phase that both paths run, or the interpreter's library. Or a demo has stopped, and looks old.

The demos are the programs with which the team showed its language. No suite runs them, so nobody notices when one stops. They are kept running. They are no tests that pin a value: a demo that reaches its end is well. If a change makes a line of a demo wrong and the right line is known, the demo is brought along in the same change.

The driver runs once after the last edit. Whoever runs the gate gives it `demos` in its place. In a batch the gate does this for all, so there a worker runs only a demo that it has edited or that tries its change.

**Protects against:** `tennisRanking`, which had stopped in batch 39d and was found by the driver on the merged tree. On the other side, 32 minutes of demos in the tree of each worker.

**His words:**
- `4f8c05e6-ae76`, 10-20 11:52: "Rewrite these demos to make them work, since we know how. … Now generally I would prefer we maintain them all in running state as we are making changes in the unsealed tree."
- `6aa66f7d-4ba7`, 11-23 23:30, on programs that he took for the demos: "We want to keep them running. We don't want to break them running. But you are not supposed to treat them as unit tests that pin values or something like that."

**Rests on:** him; P-79. Who runs the driver, and when, is the coordinator's, from his words on the whole suites (under 10).

---

## The gate

### 14. A gate says what is true of this tree, whole, and others build on it

**Moment:** a step of the gate has failed, and it seems pointless to go on. Or a red line has a harmless explanation.

Others decide from the summary whether the tree lands, and the next gate compares itself with it. So it holds the result of every step, also after one has failed: whoever repairs wants to see all faults at once and not one for each hour. A red line stays red. That the reason is known, or that the program isn't at fault, goes beside it. A changed count of tests is right only if each change comes from a test that was moved, added or deleted: this stands in the copy.

**Protects against:** a gate of an hour that is run again for each fault. A test that is gone, because a `.test` file was lost, and a suite that is green without it.

**His words:** none found.

**Rests on:** the coordinator, from the batch script.

**A step that belongs to a role's file:** the batch has its own, `explorations/coordinator/batch-roles/gate.md`, which holds there where the two differ, and which says who judges a red line. The skill's part is for a gate outside a batch, and for a reader who wants to know what the gate looks at. Apart from this purpose the part is steps and commands, so nearly all of it stands in the copy.

---

## For the writer

**What a strong model does without a rule**

- It writes a small test, and sees it pass after the change (part of 1 and 2).
- It names a test sensibly, and reports its commands (7, 12).
- It runs all steps that a list gives (14).

**What it does not do by itself, going by what happened**

- It takes any failure for the right one (1). And it takes the rule about tests by its letter (1).
- It compares outputs, and wants files with expected output (3).
- It runs the whole suite to be careful (10).
- It runs a failing test alone, sees it pass, and goes on (11).
- It writes long messages, and a second copy of a case (7).

**What only names one case of a purpose**

- The old code first, if the tree already holds the fix; the failure stated again at a new run: 1.
- A second defect that a test's run meets, a wrong compile in step 7: 4 and 11.
- To rename the `XXX` test before the edit: 6, and that is 1.
- Batch, landing by itself and probe, each named with the rule that no suite is run: 10.
- To report each operation of a new case under walk that no compiled test asserts: 12, and core 11.

**What belongs elsewhere**

- Which lines of a run the report quotes, two to five of them: the batch's roles ask for their own form, and `records.md` has what each report holds.
- That the reviewer reads the expected failure in the transcript is a step of the reviewer's file, and stands there. The copy mentions it, because it is the reason why the line has a fixed form.

**What stays in the copies though it sounds like a rule**

- All that the harness, the parser, the checker or the property file sets: names of components, keys, the two files of a pair, doubled backslashes, a variable operand, `Never use run_out_contains=PASS`.
- One suite at a time in a tree, a scratch folder with nothing else in it, `ant compileAll` before the scripts, the tree's own `junit.sh`: the tools set them.
- When the newest gate still holds, and what is run then. That the results land in a commit of their own: the check compares from that commit on.
- That an edit of prose has no test, and that a goal which holds already or that nobody can observe gets none: P-102.

**Where two purposes pull apart**

- 1 asks for a test, and 10 for few runs. The test's own runs are never the cost: he complained about suites, and not about a test that ran twice.
- 4 wants an `XXX` test for each settled defect that is left, and P-180 wants the defect mended. Mending goes first. `bdebe40e-5a6f` sounds as if an `XXX` test were only for the time of a repair. The practice since then is wider, and nothing in the sources shows that he objected.
- 7, one place for each case, and the two paths: a case under walk and its like on the compiled path are two tests by need, since each suite runs only its own path. The gate's step 7 lessens this.
