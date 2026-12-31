<!-- Requirements for an extension of the workbench to the workers: what our earlier analyses of workers needed, so that a question like "do they do it since the skill says so?" takes a few calls. Gathered 2026-12-24, reading only; nothing is built. The ways: `pe/` = explorations/coordinator/process-engineering/, `co/` = explorations/coordinator/, `re/` = explorations/reviews/. -->

# The workbench and the workers: what our analyses needed

The question, in the curator's words of 13:19 UTC on 2026-12-24: "We've been doing several analyses of our workers, like how often workers do things that we want them to do based on the skill changes."

**Words used here**

- **Worker**: an agent of a batch run, an agent that the coordinator starts, a headless session, or a copy of the coordinator.
- **Occasion**: a place in a worker's work where the rule applied. A worker that never waited had no occasion to wait wrongly.
- **Recogniser**: the piece of script that says "this command is a whole test suite".
- **Whole suite**: one of the big test runs, such as `ant testFast`.
- **Run**: one start of the batch workflow, with all its agents.
- **(m)**: I measured it today. Everything else is cited from the analysis named.

## 1. In short

- I found 37 analyses. 23 of them recognise what a worker did by the text of its commands. No other sign comes near.
- **The present filter leaves nothing of a worker.** The version of 13:23 UTC (`cb6735c084`) drops every record of a worker on purpose. And the subset of fields made for the coordinator would drop the commands.
- **The descriptions of the calls do not replace the commands.** On Opus 5.5, 96 of 100 commands had one. Of the 252 workers on Opus 5.6, 144 wrote none at all (m). The coordinator itself still describes every command (m).
- **The version of the skill can be known exactly.** The transcript holds the skill's text as the worker got it. In 3,234 of 3,242 loads that text equals the text of a commit in git (m). The analyses went by the date, or by the batch.
- **A question like yours can be answered by script.** I tried one, on whole suites by rung workers. It gave 213 workers, the number that the study of 22 December gives. It also shows that none of the 49 rung workers and skeptics that started after the rule of 22 December started one (m).
- **But a small slip gives a wrong zero without a word.** My first try found one gate before 8 October that ran a suite, where there were 25, because of one quotation mark. I saw it only because I knew that gates run suites.

## 2. What the filter must keep of a worker's transcript

In the order of weight. Numbers in brackets are the analyses of section 6.

**F1. The command itself, not only its description.** The first 2,000 characters hold 96 of 100 commands whole (m).
*Asked for by* 1 to 5, 7, 8, 11 to 13, 15, 16, 18 to 28.
*Real question:* how did the twelve workers of 23 December write their waits? (Two pasted the skill's text, ten had shortened it.) No description tells that.

**F2. For each call, what came of it, without its output.** When it started and ended, how large the result was, whether it failed or was refused and by what, the exit code, and whether it ran in the background.
*Asked for by* 1, 7, 8, 11 to 13, 19, 25 to 28.
*Real question:* where did 45 hours of command time go? (Half in suites, builds and measuring stages.)

**F3. For each answer of the model: the four token numbers, the tokens of thinking, the model, the effort, the program's version, and which calls stood together in one message.** The model and the effort belong to the answer and not to the worker, since a resumed worker can go on with another model.
*Asked for by* 2 to 4, 6, 9, 10, 12, 14, 18, 20, 26, 30, 31.
*Real question:* how often do two waits stand in one message? (Opus 5.5: 2 of 4,449 messages. Opus 5.6: 43 of 328.)
*New:* since November every answer carries the number of its thinking tokens. It is about half of the output (m). The October studies could only infer it. The filter drops this number today.

**F4. What the worker was told, each part marked as what it is:** the brief, later messages to it, and texts that the harness adds. Three traps:
- 1,422 of 5,277 briefs are short and only name a file that holds the task (m). For 240 of them the file lay under `/tmp`. The words then stand only in the output of the worker's first read.
- 742 workflow agents got a chat message of the curator's passed on by the harness (m). It is not the brief.
- Since 23 December the instructions of a batch's roles lie in files (`co/batch-roles/`), and the message only names them.

*Asked for by* 6, 12, 16, 18, 20 to 22, 24, 25, 29, 36.
*Real question:* the probes that ran whole suites: did the brief order it? (9 of 24 ran them, 5 by order of the first brief.)

**F5. The final report, whole.** It stands in the last call (`SubagentHandback` or `StructuredOutput`).
*Asked for by* 17, 23, 24, 29, 30, 36.

**F6. Texts that were loaded: only name and version, not the words.** The core of the skill alone was loaded 3,394 times, 70 MB of the same text (m).

**F7. Of an edit: the file, the size, and whether it is a test, code, the specification or the record.** Many edits are made by Bash, so this too must be read off the command.
*Asked for by* 3, 13, 18, 23, 24, 30.

**What can go:** the outputs, the text of edits, the lists of tools, the reminders. Their IDs lead to the raw transcript. Three analyses needed the output itself: 7 (the printed times), 19 (the error messages) and 24 (which test names a worker saw). They go to the raw file for it.

## 3. The lenses that are needed

**L1. Acts: what each command did.** One line for each: build, whole suite (which), single test (which), measuring stage, own program, wait, read (which file), search, edit, commit, push, question to the record. One call can hold several, and about two thirds of the calls hold three commands or more (m).
- A command that calls a script by name must be followed into the script's text. Analysis 8 had to do that 2,442 times.
- **Each kind keeps its recogniser in one place, with cases that must be found.** Today each study wrote its own.
- *Asked for by* 1 to 5, 7, 8, 11, 13, 15, 18 to 20, 23 to 25, 30.
- *Real question:* how many rung workers ran whole suites, before and after 8 October? (2 suites by 67 workers before. After it, 409 by 213 of 273.)

**L2. What the worker had in hand, and in which version.** The skill's core, its parts (whole, in part, or only found by a search), the role's file, entries of the record, the brief. And for one sentence of a rule: did this worker get it, where, and before or after the act?
- Where a text came back whole, it names its commit by itself. Of 927 reads of a part in 200 workers, 383 did so. 529 were in part or by a search. There the tree and the time must tell the version (m).
- *Asked for by* 16 to 18, 20 to 22, 24 to 26, 28, 29, 31, 36.
- *Real question:* did the skeptics of climb batch 42d have the rule "one wait in a message"? (All five, from their first minute, and three did not keep it. The curator had first been told that the fix could not reach them.)

**L3. Occasions.** For a rule: every place where it applied, and whether it was kept, broken, or cannot be told. Without it, a count of breaks says nothing.
- *Asked for by* 10, 16, 20 to 26, 28.
- *Real question:* does a brief that names parts of the skill keep a worker from reading the others? (Of the parts that its work needed and its brief didn't name, it read 21 of 100 if the brief named others, and 30 of 100 if it named none.) "Needed" was read off the worker's own commands.

**L4. Who the worker was.** Role, rung, batch, first or second launch, and which model the coordinator ran on when it wrote the brief.
- *Asked for by* nearly all. In 9, 11 and 30 a part of it was found by hand. 205 of 3,100 roles in a run were launched more than once (m), and a count must say what it does with these.
- *Real question:* do briefs written by Opus 5.6 order whole suites more often? (1 of 9. Opus 5.5: 4 of 18. Fable 5: 2 of 6.)

**L5. Runs and their waits.** A long program is started in one call and awaited in others. The lens joins them, gives the program's true length, and marks each wait that let the cache expire.
- *Asked for by* 1, 6 to 8, 11 to 13, 25, 26.
- *Real question:* what did waiting too long cost? (91 of 479 million tokens in 75 runs.) In analysis 8, 148 waits of 6 hours in all belonged to no run that it could find.

**L6. Milestones: the order of steps.** First words of an expected failure, first test seen to fail, first change of code, last change of code, first run after it, report.
- *Asked for by* 3, 13, 18, 20, 23, 24.
- *Real question:* did the worker see the test fail before it changed the code? Each batch review counts this again, by now for at least 20 batches.
- *This is the hardest one.* I tried it with a crude script on the rungs since 20 November. It found the order kept in about half of them, where the reviews, which read each rung, found it kept in nearly all. A rung that only tidies up needs no test first, and a patch can hold tests or code. So a script can propose, and a reader must decide. **My number says nothing about the workers.**

**L7. Refusals and failures, by kind.** What was refused, by which check, and what the worker did next. The transcript holds the kind as a field in part.
- *Asked for by* 19, 20, 27, 28.
- *Real question:* did the permitted form of the push help? (Since 8 December no push of 1,072 was refused. But 744 of them had forms that nobody had permitted. So the rule cannot take the credit.)

**L8. What came out.** The commits of a rung, the changed lines, the faults that the skeptic and the review found, the rows closed.
- *Asked for by* 13, 17, 20, 23, 30.
- *Real question:* did finished patches make the rungs shorter? (27 minutes against 77.)

**L9. What the harness added by itself.** Reminders, the program's version, the system prompt.
- *Asked for by* 3, 10, 12, 26, 28.
- *Real question:* do some models put several commands in one message by themselves? All 151 workers on Fable 5.1 were told to by a reminder of the harness, and no other worker was (m). I found no analysis that mentions it.

## 4. The outputs that are needed

**O1. One rule, before and after.** Kept, broken and undecided out of all occasions, split by the version of the text that each worker had. Then also by role, model and effort. Every number opens the list of its cases, with the IDs.
- *Would have served* 16, 20 to 28.
- *Test:* "Whole suites by rung workers and skeptics, before and after `b00817dca2`" gives 213 of 275 rung workers and 68 of 254 skeptics from 8 October on, and 0 of 49 after it.

**O2. The comparison warns by itself.** It lists what else changed in the same time: the model, the effort, the program, the briefs, the workflow, the machine's load, the kind of work. It says how small the numbers are.
- *Would have served* 13, 17, 20, 26, 30.
- *Test:* on analysis 20 it says that the skill and the new workflow landed in the same hour, so the numbers cannot part them.

**O3. A second group that should not have changed,** beside the first. The best proof that we ever had was of this kind: reading how to run things fell by 70% where the skill had a part on it, and by 17% where it had none (analysis 20).

**O4. Cost by act.** Tokens and minutes by kind of work, role, batch, model and effort, with the dearest cases on top. One fixed way to count, written with each number: tokens written, or the last context, or weighted by price.
- *Would have served* 1 to 5, 7 to 9, 11 to 14, 18 to 20.
- *Test:* the 7.72M of climb batch 8, and its 36.7% for rung workers with climb batch 9.

**O5. One worker on one page.** Its steps in order, with times, sizes and milestones.
- *Real question:* "What did the skeptic do … for another hour and half?" (24 December, 06:34.) Today's tool prints "Bash x5; SubagentHandback; Bash x9" for a worker without descriptions (m).

**O6. A share for a reader who decides the doubtful cases,** without date, model or what we hope for. The coordinator's side has this already.

**O7. Trials with fresh workers, kept in one form:** the task, the text under test and its version, the answers, the key, the grades. So a later change of the skill can be tried on the same tasks. *Would have served* 32 to 37.

## 5. What is there, and where a worker differs

**What the present workbench gives already**

- A row for each worker: title, kind, run, model, effort, start and end, calls, tokens. This serves analyses 9 and 14, and the sums of 3.
- The brief and the report of a worker, one worker at a time.
- The inside of a worker in the coordinator's form. It is good where the calls have descriptions.
- Which run was which batch, and git's version of a file at a moment.
- The tool that recognises which files a command opened (`touched.py`), made for the coordinator. It is a start for L2.
- The names, the IDs, the first line of a lens that says what it is built on, the check of a reader's lines. They can stay as they are.

**What is missing:** the calls inside a worker, and so all of L1 to L3 and L5 to L7. `conversation.py` leaves 0 lines of a worker (m).

**Where a worker's transcript differs from the coordinator's**

- **There is no conversation.** In a sample of twenty, all words of the workers' own between their calls took 17 KB of 32 MB (m). What a worker does stands in its commands.
- **The descriptions are often missing.** Since 22 December only one in six commands of Opus 5.6 workers has one (m).
- **It works in another tree,** at an older commit. So "the file as `main` had it then" is often the wrong version. Its own text or its tree must tell.
- **The brief can lie outside it** (F4).
- **It is one context as a rule,** with few compactions, 54 in all (m). The cut at compactions matters little. The unit is the worker.
- **It is never open again once it has ended,** apart from the few that are resumed. So a lens is made once.
- **Many of one kind.** One asks about 300 skeptics, and seldom about one. The outputs count first and show cases second.

## 6. Sizes

- **Transcripts:** the present tool lists 5,680 workers since 8 September: 3,309 of batch and other runs, 1,908 that the coordinator started, 403 headless sessions, 60 copies. Together 8.2 GB, 415,000 calls, 1,610 million tokens written (m).
- **The coordinator's filter on a sample of twenty** (drawn by chance): 32 MB become 1.0 MB, 3.1%. For comparison, a part of the coordinator's conversation comes to 3.6%. Of this megabyte, the briefs take 29%, the IDs and times 27%, the tokens 25%, the calls 17% (m).
- **With what a worker needs besides** (commands up to 2,000 characters, size, seconds, exit code, report, version of the skill): 2.4 MB, 7.6%, or 0.6 MB packed. From 5 to 363 KB for one worker (m).
- **For all workers:** I ran the same count over all of them, in a minute and a half. The coordinator's subset gives 229 MB, 2.7%. The commands add about 150 MB, the numbers of each call with their lines 80, the reports 40. Together about 500 MB, or by the sample's ratio about 120 MB packed (m).
- 77 MB of it are briefs, and the agents of one run share much of their text. Kept once for each run, they would shrink.

## 7. What went wrong again and again

- **The recogniser.** `batch-measures.py` counted refused builds and missed those started in the background, so its counts could not be used (20). A filter skipped 466 of 499 messages when a field moved. My own trial missed 24 gates.
- **The scripts were lost.** They lay in scratch. A later worker recovered 55 from transcripts (20). One analysis (7) can never be repeated, since its worker's transcript is lost.
- **The version of a rule was taken from the date or the batch.** What a worker had really got was seldom looked at. So the curator was told that a fix could not reach the skeptics of 22 December, while the rule had been in their briefs all along (12).
- **Two things changed at once** (17, 20, 26, 30).
- **Rows were taken for the wrong run or batch** and tied by hand (9, 11).
- **Reasons are not there.** The transcripts hold no text of the thinking. All say so. Why a worker broke a rule that it had, no lens can tell.

## 8. The analyses

For each: the question. *Seen by:* how "did it" was recognised. *Compared:* before and after what, and how the version was known. *By:* what it counted by. *Trouble:* what cost effort, went wrong or was missing.

### Time and tokens

1. **`co/iteration-cost.md`, 17 September.** Where did 8 hours 37 go? *Seen by* the command, with a guard: a "build" that ended in under 20 seconds was reading about one. *Compared* nothing. *By* stage and kind of command. *Trouble:* the transcripts were lost with the container.
2. **`re/worker-context-cost.md`, 27 September.** What does gathering cost? *Seen by* the paths in 9,900 commands. *Compared* two models. *By* role. *Trouble:* in 60% of one model's answers the count of output was a snapshot. Eight workers were read by hand.
3. **`pe/labor.md`, 3 October.** Where do a batch's tokens go? *Seen by* splitting each command and sorting it by verb and path. *Compared* two batches. *By* role and kind of work. *Trouble:* thinking only inferred, scripts left in scratch.
4. **`pe/checking-roles-cost.md`, `co/skeptic-scope-judgement.md`, October.** What do skeptics and judges spend? As 3. *Trouble:* what the skill would have saved was a guess from its text.
5. **`pe/cache-sharing.md`, 3 October.** Which builds were needless? *Seen by* builds of code that another agent had built: 245 of 425. *By* batch. *Trouble:* silent thoughts, so "nobody asked" can't be proved.
6. **`pe/p1-cost.md`, 3 October.** How did one probe write 7.0M tokens against 0.5M? *Seen by* rewritten contexts after waits. *Trouble:* when a message was read.
7. **`pe/harness-cache-cost.md`, 8 October.** How long are test runs with an empty cache? *Seen by* the script's name and the printed times. *By* role and kind of run. *Trouble:* background runs were timed by the look that found them ended. Its scripts are lost.
8. **`pe/fresh-jvm-commands.md`, 16 October.** What do the starts of new JVMs cost? *Seen by* the command, with the text of 2,442 scripts looked up. *Compared* nothing. *By* role. *Trouble:* loops of unknown length, 148 waits without a run, programs started inside others.
9. **`pe/batch-costs-14-18.md`, 19 October, and the costs of plan reviews, 14 October (chat only).** What did it cost? *Seen by* the file that a worker wrote. *By* batch and model. *Trouble:* which worker belonged to which batch.
10. **`pe/task-list-archaeology.md`, 20 October.** Do to-do lists help? *Seen by* the tool, and by the last steps of users and non-users. *By* role and batch. *Trouble:* use was mixed up with date and version.
11. **`re/workflow-redesign-2026-12-23`, part 5, and `pe/parallel-lanes-2026-12-22.md`.** Where did the time go, and how many at once? *Seen by* the start of a command to the first look that showed its end. *Compared* each change of the workflow. *By* batch and step. *Trouble:* some runs tied by hand, the machine itself changed speed.
12. **The same, part 8, 23 December.** What did waits cost? *Seen by* answers more than 300 seconds apart that read nothing from the cache. *Compared* each version of the rule on waits. *By* role, model and program. *Trouble:* the clock must run from sending to sending.
13. **`re/prebuilt-rungs-2026-12-23`.** Did finished patches help? *Seen by* the brief's section, read by a person, and minutes by kind of command. *By* rung. *Trouble:* batches differed in rules, lanes and model. It took over the scripts of 11, the only one that built on another.
14. **`re/copy-practice-2026-12-24.md`.** Do the copies save context? *Seen by* the kind of worker. *Compared* before and after the rule, by its commit's time. *Trouble:* tokens shared out by length, about 10% off.

### Did they do what a rule asks

15. **`explorations/process-audit.md`, 26 August.** Was the specification consulted? *Seen by* its path in 4,309 calls, then by words of the language in the search. *Answer:* never for a question of the language.
16. **Use of the map and INDEX: chat, 27 and 28 September, and `re/process-review-6b-7-7R.md`.** Do workers read what they are given? *Seen by* the file's path, and the place of the call in the order. *Compared* before and after the briefing. *Trouble:* one count was corrected the same day (5 of 12, then 4).
17. **`re/worker-global-decisions.md`, 27 September.** Did Opus 5.5 decide better than Opus 5? *Seen by* reading findings. *By* model, taken from the first answer. *Trouble:* the briefs had changed too.
18. **`pe/context-study.md`, 8 October.** What do workers read before their first edit, and was it on record? *Seen by* the first edit, then each call by class. *Trouble:* 43 facts judged by hand. Never repeated for that reason.
19. **`pe/testing-practices.md`, 8 October.** What do they learn again each time? *Seen by* reading a script to learn how it runs, writing one, or the text of an error. *By* practice. *Trouble:* good to a quarter.
20. **`pe/skill-effect.md`, `pe/measures-judgement.md`, 10 October.** Did the new skill help? *Seen by* the scripts of 3, 4 and 19. *Compared* three batches before and three after. The version was known by the batch's start, and the skill changed twice in between. *Trouble:* the skill and the new workflow landed in the same hour. Whether workers understand the language better was never measured.
21. **`re/revival-part-use-2026-10-21.md`.** Who reads the part on the revival's changes? *Seen by* lines of the file in the result, from any version. "Whole" meant 90% of the version of that time. *By* role and batch. *Answer:* 105 of 386, 26 calls whole. *Trouble:* outputs over 30,000 characters show only a beginning. Its scripts are not kept.
22. **`co/postmortem-2026-11-16-light-boot`, section 5.** Does a brief that names parts keep workers from the others? *Seen by* names in the brief, reads, and needs shown by commands. *By* model. *Trouble:* not the same tasks; one pass over 3.4 GB.
23. **Test first: `co/test-discipline.md`, `re/test-audit-batch-32`, and section "rung by rung" of more than 20 batch reviews.** *Seen by* the line `Expected failure:` before the first edit. The line was put into the rule for this purpose. *Trouble:* read by hand for each rung, with a new script for each batch.
24. **`co/postmortem-2026-11-24-record-regrowth/evidence/test-names-use.md`.** Do workers use the test names in FACTS? *Seen by* a name in a result, and the same name in a later command. *By* where they met it first. *Answer:* 32 of 193. *Trouble:* names built by a loop are missed.
25. **Whole suites: by skeptics (chat, 22 December) and by probes (`re/workflow-redesign-2026-12-23/evidence/00-start/whole-suites-by-probes.md`).** *Seen by* the command. *Compared* each version of the rule, dug out of git. *By* role and by the model that wrote the brief. *Trouble:* half the rule had been corrected, the other half still ordered suites.
26. **Several waits in one message (12, and chat, 23 December).** *Seen by* two calls with one message ID. *By* model and program version. *Trouble:* both changed between 21 and 22 December.
27. **`pe/push-refusals-2026-11-30.md`, and the forms of the push (chat, 23 December).** What is refused, and did the permitted form help? *Seen by* the first words of the result. *Trouble:* six different texts of refusal, copies in two folders.
28. **`pe/report-file-refusal-2026-12-08.md`.** Why were report files refused? *Seen by* the error's text, joined to its call, and the next step. *By* model, version, kind of worker. *Answer:* always, 186 of 186, by the program.
29. **`pe/worker-decisions-archaeology.md`, `co/postmortem-2026-11-30-row-932`.** What does a worker do when a design question comes up? *Seen by* reading briefs, reports and the first calls. *Trouble:* the calls of three workers were opened, the rest is from reports.
30. **`re/model-comparison/metrics-2026-11-18.md`.** Do Opus or Fable rungs come out better? *Seen by* results, changed lines, faults found. *By* model. *Trouble:* one ran at extra-high effort and the other at medium, so the two can't be parted. *Missing:* what more effort brings. Nobody could answer it.
31. **`pe/opus48-review-2026-12-13.md`.** What was written while another model served? *Seen by* the model of each answer. One worker had changed models in its middle.

### Trials with fresh workers

32. **`re/skills-description-optimization.md`, 4 October.** Does the skill load when it should? 60 runs for each description. *Trouble:* with ten side by side, runs loaded each other's copy.
33. **`re/fortress-pretraining-quiz.md`, `re/skills-distillation-audit.md`, and the cold reads.** What does a model believe, and what does a reader misunderstand? *Missing:* the quiz was never run with the skill in hand.
34. **`co/tools/record-test/`, October to December.** Does one decide as well with the new entries? *Seen by* points against a key, graded blind.
35. **`co/experiment-2026-11-30-unskilled-fable`, `pe/model-regression-test`.** What does a model do without our skills? *Trouble:* default efforts differed.
36. **Three readers of the rebuilt instructions (chat, 23 December).** Each said which first two commands it would run and what it couldn't follow. It found missing tools before a batch met them.
37. **`re/self-check-readers-2026-12-19.md`.** Which reader checks best? *Seen by* 19 known problems: 17, 11 and 8 found.

## 9. Not settled

- Whether 500 MB of a cache may lie on the backup branch, or whether the workers' files are made only when a study asks.
- What stops Opus 5.6 workers from writing descriptions. A worker writes them for nearly all commands or for none. If a rule in the skill brought them back, the filter would gain much. I did not find the cause.
- Which rules to begin with. Three have a known answer to test against: whole suites (25), several waits in a message (26), the parts of the skill that are read (21, 22).
- My count of 37 is what I found by INDEX, the folders, the titles of the workers and the chat. A small one that was answered in chat without a worker can be missing.

My scripts and the list of workers: `/tmp/claude-0/s/942566632896/scratchpad/worker-req/` (`wfilter.py` the sizes, `gz.py` the sample, `scan.py` and `desc.py` the descriptions, `version.py` and `partver.py` the versions, `suites.py` and `order.py` the two trials, `batching2.py` the reminder, `think.py` the thinking tokens).
