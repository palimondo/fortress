# What the rules of SKILL.md and exploring.md are for

This is for the writer who writes the rules of `fortress-repo` anew. It gives the purposes of the rules that were taken out of `SKILL.md` and `references/exploring.md`, with the curator's messages under each. The marks `[[core n]]` in the two copies show where the rules stood. The facts are in the copies.

**curator**
: Person in charge of the restoration of Fortress. He dictates, so his words hold slips of dictation. They stand here unchanged, with `…` where something is left out.

**coordinator**
: Session that talks with him and sends the workers.

**worker**
: Agent that was sent to build, test, change, measure or review something. It is the reader of the skill. It has a brief, and cannot ask the curator.

How to read a purpose:

- **Moment:** when the worker should think of it.
- **Protects against:** what happened, or would happen, without it.
- **His words:** each line is one message, by its ID and its time in UTC. `/home/user/fortress/.claude/skills/coordinator/scripts/workbench.py ID -C 2` shows it in its place.
- **Rests on:** whose word it is. "No message found" means that the sources name none, and that nothing more was searched.
- P-N is an entry of the record. `/home/user/fortress/explorations/coordinator/tools/facts-extract.sh 'P-102'` prints it, `'history:P-102'` his words behind it.

What he asked of the text itself, which holds for all of them:

- `949c3c53-bc1b`, 10-08 04:04, on the rule to check every claim against a primary source: "As written, this looks quite dangerous to me. I think it might trigger agents on to go on fishing expeditions". A worker does what a sentence says, everywhere. So each principle needs the moment at which it holds.
- `79d3f415-83dc`, 10-07 04:55, on a rule to follow the brief and the skill: "writing a rule that changes nothing is pure waste of context token".
- `99edf3c4-42b2`, 10-07 03:37, on an earlier form of the exploring part: "It, it reads like if else spaghetti code. Like I cannot hold this in my working memory." and "you are missing some overarching concepts". The two modes, building and exploring, are the answer to this, and he accepted them.
- `f7b8e2a5-9afa`, 10-07 03:30: "I, I don't know about the negative phrasing".

---

## One purpose, several files

Six readers wrote these files, so many purposes stand two or three times. This list was made afterwards, over all six. In each line the first is the fullest account, and the others show it at their own place or add what is special there. One principle in the skill is enough for each line, mostly in `SKILL.md`.

| The purpose | Where |
|---|---|
| Decided is decided; what is open is studied, and a large choice is the curator's | core 1 and 2; record 2 and 3; library 9 |
| Nothing is found out or run twice | core 4; record 6, which has the query for each moment; compiler 4, 5 and 15; interpreter 11; library 5 |
| A claim shows its ground | record 4; core 5 and 6; library 4; interpreter 6 |
| A fault is repaired where it arises | core 7; record 24; tests 11; interpreter 2 and 14; library 3 |
| The goal first, then the failing test | tests 1; core 8 |
| A test asserts, and its verdict is the result | tests 3; core 9; interpreter 9 |
| The test is one that can show the fault | compiler 8; interpreter 4 and 5; tests 5 and 9 |
| The worker checks its own change, the gate the whole | tests 10; core 10; interpreter 8 |
| A defect that stays leaves a test behind | tests 4; interpreter 1; compiler 3 |
| Both paths give the same answer | core 11; the end of tests 12 |
| The library is extended in its own way | library 2; core 12 |
| No special case for the model program | core 13; library 1 |
| A change reaches every copy and every citation | compiler 2; interpreter 13; library 11; core 14 |
| An answer that is kept is given only to the same question | compiler 7; interpreter 3 |
| Speed is measured only where it decides something, and then roughly | compiler 11 and 12; record 5; interpreter 7 |
| The team's work is kept, and the credit is theirs | core 15 and 16; record 18; tests 8 and 13; library 7 |
| A commit holds what `main` is to keep | record 13; core 17 |
| What was found reaches whoever acts on it | record 1; core 18; compiler 14; tests 12; library 12 |

They don't contradict each other in these places, though it can look so:

- **Work around a limit, or repair it?** A gap of the library is closed in the library (library 3), and a fault of either path is mended (tests 4, P-180). Only a limit that goes away with the prelude, or one that is not the subject of the work, is met in the program (compiler 3), and then a test keeps it visible.
- **Cite the earlier result, or run again?** A result holds until the code changes (core 4). A time is different: it holds only for its machine and its boot. So the base's time is taken anew beside the change's (record 5, compiler 11).
- **How careful?** A claim that others build on needs a run that shows it (record 4). A time needs one run (compiler 12). The whole suite is the gate's (tests 10, which also names the one way out).

---

## The two modes

### 1. What is decided is built on. What is not decided is studied, and not settled in passing

**Moment:** the work meets something that the brief and the record do not answer: something missing or broken that nobody knew, two of the team's sources that disagree, or evidence that speaks against a decision. And, on the other side, the moment at which the worker finds a decision odd and begins to argue with it.

Most of the time the worker builds. Then it stands on what the project has established and decided. It neither checks nor argues it again, since each decision was made on evidence that the worker mostly has not seen.

When it meets something open, its task changes for a while. It gathers evidence, writes down what it found, and goes back to its task. The danger is that it does not notice the change: it takes a choice as given, or fits one source to the other because that is the shortest way.

Evidence against a decision is welcome, if the decision did not know it. The entry of the decision and the notes that it names show what it knew.

What the worker builds on while a question waits is left unsaid on purpose. He found that it differs from case to case.

**Protects against:** three things that a study of the batches up to October found (`explorations/coordinator/process-engineering/worker-decisions-archaeology.md`): a decision that stood in the brief and was not applied, a choice that nobody saw as a choice, and workers that contradicted a decision on record.

**His words:**
- `fc804827-0111`, 10-07 02:54: "The point there is not to relitigate it unless it discovers a genuinely new contradicting information. So this is tricky to balance right."
- `85534e94-d2d7`, 10-07 03:11: "when they discover something that is undecided, etc., their mission changes slightly and they are supposed to gather evidence and surface it."
- `f7b8e2a5-9afa`, 10-07 03:30: "it should question the decision when a new evidence emerges"
- `6bb0f79b-a25a`, 10-07 03:44: "the agent needs to know, it needs to know when to switch to exploring mode" and "to keep the worker focused on the job and, and just know when to trigger it and then lazy load that part of the manual for exploring"
- `bdebe40e-5a6f`, 10-07 04:44, on going back to building: "I think I'd rather leave it unsaid. It's on a case by case basis."

**Rests on:** him. The three triggers and the definition of new evidence are the coordinator's wording, inside the frame that he called correct. That the triggers stand in `SKILL.md` and the way of exploring in a part of its own is his.

**Rules that name one case of it:** to go back to building when the record or `revival-changes.md` settles the question, and to read a decision's entry before arguing with it.

### 2. A small choice is the worker's to make. A large one goes to the curator, ready to be decided

**Moment:** the evidence is gathered, and there is more than one way to go on.

The work does not stop for a question. A choice that is small and can be undone is made, on the way of least resistance, and reported as a decision, so that somebody can still see it. A choice that reaches further is his, because it binds others: the specification, the library and the two paths all have to agree in the end, and a worker sees one of them. The conditions that part the two stand in the copy.

A question that goes to him must be one that he can decide from the page: he has not read the specification or the library. So he gets the question, what each source says and when it was written, each way with what it changes, and which way leaves things as they are. If some evidence could not be got, the report says what and how to get it, so that the next one need not find out again.

A worker never settles a conflict of the team's sources by itself, and never revises the specification to a later source on its own reading.

**Protects against:** decisions with only local sight. He named this as one of the great faults of the early runs. And a question that comes to him without its context, which he then can't answer.

**His words:**
- `fc804827-0111`, 10-07 02:54: "gives it clear instructions on when it is free to decide when when it needs to get uh, gather more information when it sees the contradiction it, it is supposed to record it for creator's decision" (curator's)
- `fc804827-0111`, on why the work goes on: "we do not want to be stopping such ladder climbing"
- `bdebe40e-5a6f`, 10-07 04:44: "When there are reversible decisions, we'd like the worker to just pick a default and, and continue, like continue through the path of least resistance. And I think that's the default that happens without us stating any specific rules"
- `3d3e669d-b254`, 09-27 06:04: "one of the major failure points on the early runs was that the agents were doing local decisions"
- `5eb04423-9728`, 09-20 07:13: "We have specification, interpreter, and compiler, and they all might disagree. And when we are doing the highest Uh, risk decision is we, we are usually touching something that is in all of three parts"
- `5d1b24e8-b2b5`, 10-06 18:44, on a sentence that seemed to him to forbid it: a worker must be able "to raise a flag. That coordinator knows how to bring back to me"

**Rests on:** him, for the idea and for the choice that can be undone. The four conditions are the coordinator's draft of `c17e06ce-8fa7`, 10-07 03:15, taken from its own test for what belongs to him. `sources.md` calls them his decision of that day. The form of a question that goes to him is the coordinator's too, after forms that had worked in earlier batches (the study that is named under 1). `records.md` points to this form, so it must stay where it can be found.

**Beside it:** record 3 names two kinds of step that a worker leaves undone. They are two of these four conditions, so the conditions need to stand only once.

**Facts that stay:** the four conditions, the form, and the steps for a ledger row when the brief does not let the worker edit the ledger.

### 3. The team's intent comes first, and its later word weighs more

**Moment:** two sources of the team disagree, or a worker needs the reason of a rule.

The first specification was written before anybody had made the language run. Then the group that built the checker and the compiler learned what is possible. So where the two differ, the later word knows more. The revival knows less than either of them. The team's work after 2012, above all the paper of 2019, is part of this word, though it does not lie in the original tree.

The worker does not choose the later source by itself. It uses the weighing to see and to tell: a report that sets the team's sources beside each other says which of them is a late one. On a type rule it also names which later works were looked at, so that a gap can be seen.

**Protects against:** two judgements on the arrays in October that did not know the paper of 2019. The curator noticed it, nobody else. Also a design from the letter of a text that the team itself had left behind.

**His words:**
- `232e471e-416e`, 09-23 07:26: "The spec was written in a vacuum early on." and "the type group went in and tried to make it run. So they knew much more about what's feasible" and "when that wish met reality, then the spec must change" and "We are not Naden. We know nothing here."
- `57135116-8254`, 10-10 06:03: "I worried I saw no mention of the very last paper, the POPL 2019 uh, paper. … Why wasn't it part of that reasoning?"
- `9fa3bf4f-77ac`, 10-10 06:09: "So that the post-repo paper enter the record being used for decisions made here."

**Rests on:** him; P-26. That a report names the later works that it checked is the coordinator's step from it.

---

## Knowing and claiming

### 4. What somebody has found out is not found out again

**Moment:** the worker is about to search, to run something, to investigate a defect, or to write that something is new or does not exist.

The project has a memory, and most of what a worker stumbles on is in it. So the memory comes before the original tree. A search of the tree is long and gives a second account of the same thing. This counts most at a claim that something is missing or new: such a claim is easy to write, nobody doubts it, and it sends others to work.

A result that the brief gives or that the worker has got itself holds until the code under it changes. The tree that the worker starts from is taken as sound: the gate checks what lands. So the first thing to run is the worker's own new test, not the old ones. A new program is a new question, and no repetition.

Where two of the team's sources disagree, the first look goes to `revival-changes.md`, before the record: it says which one the revival follows, where that is settled.

The other side matters as much. This is no order to hunt for a result before each run. An earlier form of the rule said "look for its result on record", and sent a worker on a search without end. What lies ready is the business of whoever wrote the brief.

**Protects against:** two runs of the same old state by each of two workers in one batch, where none was needed (told in `365a7f70-0a65`, 09-29). A worker that wrote that three sites were shown by no table, while the table was in its briefing, and a second one that opened a ledger row for a defect that had one (both batch 7). A brief of September that told a worker not to trust what had been measured.

**His words:**
- `85534e94-d2d7`, 10-07 03:11: "first not search blindly in the repo but then first go through positions and facts and index … before they go into some long searches in the original repo"
- `ed318f36-c5bb`, 10-06 17:47: "you can assume that when you start working that test you was green before you started you do not need to remeasure it so you start with your own workbook, creative, failing test"
- `de918828-5c79`, 09-28 07:11: "It is a failure because you are wasting resources on remeasuring. I do not understand the instinct you, you had to say, verify, do not trust"
- `d8c77935-1274`, 10-08 09:04, his picture of the opposite: "letting agents, worker agents, run around with a flashlight in a dark room"

**Rests on:** him. That a search comes before each claim of absence is the coordinator's, from the study that is named under 1.

**One case of it:** the ledger's rows are looked up before a defect is investigated or a file of the original tree is edited. The reason beside the general one: the edit can make a row true or false, and P-180 wants the open rows of a file repaired when somebody works in it.

### 5. What the worker writes says where it comes from

**Moment:** a claim goes into a report, the record, the specification or a commit message.

Fortress is hardly in a model's training. What seems known is often taken from Scala, Haskell or Java, and is wrong here. A claim with its source can be looked up by the next one. The brief and the record are sources as good as the code: they need no check, only to be named.

**Protects against:** a sentence from memory that later work builds on. And the opposite: a worker that verifies all that it was given (`949c3c53-bc1b`, above).

**His words:**
- `949c3c53-bc1b`, 10-08 04:04: "not as a general rule that they would be double checking everything they've read in brief or on the record"
- `94389008-f490`, 10-08 05:42, on what the skill is for: "to take all the pre-training knowledge your agents have and guide them … to get a correct mental model of the fortress as a language"

**Rests on:** the coordinator's protocol of September, first principle, for the source beside each claim. Him, for its limit. That the training is no source here is said in `CLAUDE.md` too, which every session has.

### 6. The cause is seen, not guessed

**Moment:** something behaves in a way that the worker did not expect, and an explanation comes to mind.

First a command shows the behaviour, then comes the explanation. One thing is changed at a time, so that the result says something. If the brief shows the output already, that is enough.

**Protects against:** an explanation that fits the code as read, and not what it does. The sources name no case for this rule. One that fits stands under record 4: in December a message looked like that of a known defect, and for eight days nobody reduced the program. The fault was in a script of ours, not in the compiler.

**His words:** none found.

**Rests on:** the coordinator's protocol of September, second principle ("One variable per step; reproduce before explaining"). A strong model does both without being told. What it may need is the limit: not to run again what the brief shows. That is purpose 4.

### 7. A fault is repaired where it arises

**Moment:** a step fails, and then passes: at the second try, in an emptied folder, after a build from nothing. The worker is glad and wants to go on.

The fault is still there. It has only been hidden, and the next one meets it, a user of the language too. An incremental build that is right becomes so only because everybody relies on it all the time. So the worker looks for the cause and repairs it there. If that is not its job, it records the defect. The same holds for a script of ours that hides a fault by cleaning first: it goes into the report.

**Protects against:** a proposal to empty a folder at each gate, since an old library had stayed in it after a repair. He refused it.

**His words:**
- `6c56cab5-65fe`, 12-23 17:23: "the mechanism that makes incremental builds reliable is that we are running it all the time. If we rely on a crutch of a clean build, that shit will never work correctly. And everybody will pay for it."

**Rests on:** him; P-211. That this holds for each step that passes at the second try, and that a script which hides a fault is reported, is the skill writer's extension.

**Facts that stay:** `ant clean` after a source file was deleted is right, because the build keeps the old class files (`build-and-caches.md`). The skill says of a few places which cleaning is right; elsewhere it is not.

---

## Changing the tree

### 8. A change begins with what it is to make true, and where a program can show that, the test comes first

**Moment:** before the first edit of source code. And again when the test fails: is this the failure that was expected?

The worker says what will be true after the change. If a Fortress program can observe it, the program is written first, as a test. It says how the test will fail, and sees it fail in this way. A test that fails for another reason shows nothing yet. Then comes the change, and the test passes and stays, so that every later build asks the question again. That is the point of it: a proof made once, by a script of one's own, is gone the next day.

It is a practice and not a religion. Where no program can see the difference, as with a refactoring, no test is invented. Then something else shows the goal met, and the report says what.

**Protects against:** the script that shows once that walk and the compiled path agree, and is never run again. And in December the other extreme: a plan that asked for a failing test of a refactoring and of a renaming.

**His words:**
- `850e7deb-f2d7`, 09-17 16:50: "such a uh, one-off proof that does not leave a permanent check in the gate is not an acceptable process"
- `ada22f19-5d31`, 11-18 15:49: "you should be writing the test case, state what the expected failure is, then run it. If it matches your expected failure, then you can start working on the implementation. If it fails for a different reason than you expected, you need to deal with those cases."
- `aa30ea50-4c78`, 11-20 14:36: "Test first is not a dogmatic religion, but a pragmatic practice. Deal with it!"
- `e5265aa9-3630`, 12-16 01:42: "this JUnit cargo cult"
- `b5a979b5-8df8`, 12-18 11:51: "The purpose was TDD. You start with the goal, observable test when needed. But there are cases where it doesn't apply … Like, you apply common sense"
- `4c327757-f3f6`, 10-06 17:28, on what counts: "what is editing Java, Scala and library which is in Fortress"

**Rests on:** him; P-102 in the wording that he chose on 12-18 (`427c6612-896a`, "Option 2").

**For the writer:** the group `tests` has the same purpose for `tests-writing.md`, "The order". One home is enough, with a sentence in `SKILL.md`, since this one must come to mind before any part is opened.

### 9. A test says by itself whether all is well

**Moment:** the worker wants to know whether a run was right, and is about to compare its output with something.

A suite that is run and comes out green answers the question, if each value that matters is asserted in the test. A comparison of printed text with an earlier run needs a second run, a stored file and somebody who reads the difference. What a test prints beside its checks does not count.

**Protects against:** "before" outputs that each worker made of the same tree. The offer of files with expected output, which he refused.

**His words:**
- `365a7f70-0a65`, 09-29 18:52: "what is the purpose of a test suit that you just cannot run it and get a green?" and "Those values must be part of the test."

**Rests on:** him; P-103. This is a decision, not a matter to weigh: no comparison with an earlier run, no files with expected output, and neither is proposed again.

### 10. The worker checks its own change. The whole is checked once, by the gate

**Moment:** the change is made, and a run of all tests seems careful.

The gate runs all suites once, over everything that came together. The work is split so that this cost is paid once, at the end. A worker that runs a suite repeats it and slows all others on the same four processors. It runs its own tests and those that use what it changed.

**Protects against:** a probe that ran a whole suite for 45 minutes on an overloaded machine (12-23). Turns that waited on suites until their cache was gone (12-22).

**His words:**
- `e04ad373-3622`, 12-22 13:49: "the workers should be running only code that change in them, not the whole suit"
- `7b3fd593-7221`, 12-22 13:50: "we work in parallel and then amortize the cost of the whole should run only at the end"
- `65aa661e-3886`, 12-23 04:01: "Probes aren't supposed to run whole suites!?!"
- `ed318f36-c5bb`, 10-06 17:47: "when you are changing one thing, you shouldn't not read on all tests unless there is a good reason for it"

**Rests on:** him. In October he still held that an edit of the library or the checker needs more runs, since it reaches far (the same message). The gate does this now; `sources.md`, "One principle for the whole suites, 2026-12-23", has how that came about.

**For the writer:** `tests-running.md`, "When to run a whole suite", is the home of this, with the one exception.

### 11. Both paths give the same answer, and a fix on one is no fix on the other

**Moment:** an edit touches something that both paths run. Or a new defect is found and written down.

The interpreter and the compiled path share little code, but they must agree. So an edit of what they share is tried on both. A new defect is run on the other path too, if its program can run there, since a difference between the two is what the record has to show.

It is not an order to look at the other path at each fix. A worker sent to repair the interpreter leaves the compiler alone.

**Protects against:** a defect that is recorded for one path and found anew on the other. On the other side, workers that go fishing in a part that is not theirs. He feared this when an earlier sentence asked it of every fix. A review of batch 11 found that it had not happened, and that the one find had come from running the same program on the other path, not from reading its code.

**His words:**
- `062f0345-fdfe`, 12-22 20:22: "the main rule is compile library and interpreter must give the same answer"
- `caf57d79-d642`, 10-09 04:01: "only when it discovered a new defect in one part of the code then it makes sense to check the other so that we track of the discrepancies between them" and "we can operate under an assumption that things worth by default" (work)

**Rests on:** him; P-209.

### 12. The library is extended in its own way

**Moment:** the worker has an idea how a piece of the library could look.

The library is large and has a style. Most problems of a new piece have been solved there once, for another type or another rank. So the worker looks first how the library does this kind of thing, and does it so. When a rule of the checker stands in the way, the library shows how the team got around it. A design from the specification alone, or from what one program needs, does not fit.

**Protects against:** the diagonal matrix. The library's own way, to override one method, was not seen by the coordinator or the workers. He had to find it.

**His words:**
- `c1d3d4ac-e099`, 09-19 18:31: "the worker that does it should like study the existing parts of the fortress library meticulously, and use those patterns for extending the standard library in the native way"
- `6c2d6300-c228`, 09-24 18:30: "why the fuck did I have to invent this solution? Why wasn't it obvious to you or the workers?"
- `4c1e5d6b-5ba9`, 09-20 07:20: "As long as the extensions that we did have a precedent in the library itself, I, I'm fine with that."

**Rests on:** him; P-27.

**For the writer:** `library.md`, "Designing a change", has the same purpose. It is needed in `SKILL.md` only if a worker could begin a design without that part.

### 13. The language is made whole, not one program fast

**Moment:** a worker designs a structure that others will build on, or sees a way to make microGPT faster.

microGPT was the lens that got the compiler to work. It works, and microGPT is now only the measure. A shortcut that serves this program is a debt with no gain. So each speed comes from a rule that every program gets, and nothing in the compiler knows a name of the model or treats a type of the library better than a user's own.

A structure on which much will rest is thought through for everything that the team specified for it, even if only a part is built now. Then it either holds, or measurements show that it does not. What is built is still what the brief asks for. The design is wide, the change is not.

**Protects against:** special code for the library's number types in the checker, which a user's own number type does not get. He suspected it on 12-22 and ordered a probe.

**His words:**
- `b4f6690e-eb06`, 12-17 08:24: "There is no longer a point in cherry picking special cases for MicroGPT." and "This should be building generic structure. There are no longer shortcuts for MicroGPT that would help us in any way. It would only create technical debt for no benefit."
- `9ce272ff-0348`, 12-17 08:16: "We either manage to push through and validate the soundness of original team's design direction, or it will buckle/crumble and force us to abandon it and redesign, … it will be grounded in measured facts, not speculations in the abstract."
- `45411327-df03`, 12-22 12:04: "whatever is defined in the standard library is available also to userland defined types" and "we should not be including special cases and hacks for these kind of things"

**Rests on:** him; P-198 and P-190. The list of such structures is the record's (P-198) with the names of the tree. That no code is keyed to the model's names, vocabulary or lines is the skill writer's form of it.

### 14. A consolidation leaves one place

**Moment:** several places that do the same are brought into one.

The gain is that the others are gone. So the copies are deleted in the same change, and with them what then has no caller. To see that something has no caller, the search has to go through all languages of the tree, because a string can name a Java method.

**Protects against:** one more place beside the old ones. In December a plan for a consolidation did not say that the dead code goes.

**His words:**
- `161718e8-09b4`, 12-17 19:00: "the main purpose of consolidation is to end up with one place, and usually this reveals the opportunity to reuse and remove duplication" and "you nowhere said that the dead code will be removed, like, do I need to spell it out?"

**Rests on:** him, for the copies. What was the team's own falls under 15, which came six days later and narrows this.

**Facts that stay:** the prelude and the classes under `src-one` are copies that wait for the switch-over.

### 15. The team's work is kept

**Moment:** the worker finds code of the team's that is unfinished, or that nothing calls, and wants to clean up. Or it lists dead code for somebody else.

We are the keepers of what they left. An unfinished piece shows how they meant to do a thing, and it hurts nobody. What would be lost is the idea, not the lines. So first the question is what the piece was for. If the idea lives on in what took its place, the piece may go. If not, it stays, and the report names it with its idea. Whoever builds something in the place of a solution of the team's looks at theirs first. Whether ours replaces it is for the curator to judge, with both before him. A list of dead code says of each piece of the team's where its idea lives, or that it was found nowhere else.

**Protects against:** the deletion of 19 source files of the team's in batch 43, because nothing used them. They were brought back.

**His words:**
- `e7440cba-d036`, 12-23 13:18: "I want them to be brought back. They hurt nothing. They show the original team's way. Clearing them achieved what? We lost their legacy."
- `1bb85f68-c80b`, 12-23 13:25: "We are the custodians of their legacy. You do not go to a museum with a broom and swipe the pieces of a vase into a garbage."
- `1bb85f68-c80b`, the same message, on what may replace the team's: "If you say you have superior ideas that replace theirs, perfect. Let's discuss what they are. Let me judge them. And we can replace their solutions with better ones."
- `4afafc84-adb0`, 12-23 13:29: "if her superseded idea is still in place, improved upon, that's fine"

**Rests on:** him; P-210. That it holds for each piece of the team's, that the idea is what counts, and what a list says of each piece, are conclusions of the coordinator and a worker. The history of P-210 marks them so. That the curator judges before a solution of the team's is replaced is in P-210 and in his words. The old skill did not say it, so if the writer gives it a sentence, he says that it was added.

**Facts that stay:** when such code may be deleted. It is the decision's condition, and not to be weighed. `records.md` tells how to know the team's code from the revival's.

### 16. The credit is theirs

**Moment:** a sentence about who did something, or about how good or new the revival's work is, goes into a file that is committed.

The revival is a keeper, not an author. It does not praise itself. Where git does not say who wrote something, that is found out from the history, not guessed and not left out.

**Protects against:** a line in the first texts of August that called the revival's result "the first in this lineage". He had it taken out.

**His words:**
- `97bac674-7434`, 08-22 00:24: "Drop. No self congratulatory tone. We are humble custodians here. We deserve no credit."

**Rests on:** him, for the tone. The reconstruction of authorship is from the coordinator's protocol, first principle. 15 and 16 have one root and could stand as one.

---

## Handing over

### 17. What is committed is what `main` is to keep

**Moment:** the commit.

The tree is read by others, for years. The logs of how the worker got there are of no use to them, and the transcripts are kept anyway. Others also work in the same tree, so a commit takes only what the worker wrote itself. A file that is ignored is ignored for a reason; to rename it so that git takes it goes against this.

**Protects against:** logs, raw outputs and copies of scripts that batches had committed as evidence up to September. None of it was his wish. Captured outputs were given the ending `.txt`, since `.out` is ignored.

**His words:**
- `df0ea447-86ad`, 09-29 20:42: "the commit discipline in a branch should not be different from what you will be committing to the main. Like don't keep temporary shit around. We are backing up the transcripts anyway from all the workers."

**Rests on:** him. The ban on the renaming is the coordinator's, from the study of that case.

**For the writer:** `committing.md` is its home, with the exact commands. A probe's patch, report and programs are no scratch: he said so on 11-08.

### 18. What was found reaches whoever acts on it

**Moment:** a defect or a fact turns up along the way, and at the end the last message is written.

A finding that stays in the worker's context is lost. A defect that others can meet is recorded with its test, a fact that others build on goes into the record. The report names the defects, what the worker decided among several ways, and what the brief asked to be told. A decision that is hidden in the middle of the findings is seen by nobody. If the brief keeps the worker out of the ledger, the row stands ready in the report.

A report is no diary. He worried early that workers are drawn away from their work by reporting.

**Protects against:** a choice nobody saw as a choice (see 1). A finding that the next worker makes again.

**His words:**
- `c9571461-b408`, 10-06 18:51: "I think not every worker is asked to produce a record so maybe this needs to be somehow made optional"
- `838c1e78-504f`, 10-08 05:17: "I was worried about every worker being distracted with her reporting task"
- Later, and so what holds: `5e1a945b-af39`, 12-08 20:04: "it should write a report to a file, and final message is just a short version of it"

**Rests on:** him, that a finding is raised and brought to him (`5d1b24e8-b2b5`, under 2). What the report holds is the coordinator's. `records.md`, "What every report holds", is its home.

### 19. First the words, then the record

**Moment:** the worker has read its brief, and the brief gives a command that prints a slice of the record.

The entries are written in the project's terms. A worker that has read the parts of its area understands what the command prints. One that runs the command first reads it without the terms, and has the worse context for all that follows.

**Protects against:** a briefing that is read and not understood. No case is named.

**His words:**
- `571c3e84-297d`, 10-08 04:53: "this skill gives them the vocabulary to better contextual understand the thing from the facts and we do not want them to like first run the script and then load the parts of this skill"

**Rests on:** him.

---

## For the writer

**What a strong model does without a rule**

- It carries out what the brief and the record say (the first half of 1).
- It reproduces, and changes one thing at a time (6).
- It writes a last message that says what it did (18).
- It commits by path once it is told that others work in the tree (17).

**What it does not do by itself, going by what happened**

- It runs the whole suite to be careful (10), and measures again what it was given (4).
- It writes that something is new or missing without having looked in the record (4).
- It is content when the second try passes (7).
- It takes a rule about tests by its letter (8).
- It cleans away what nothing calls (15).
- It does not notice that it is choosing (1, 2).
- It designs from the text or from one program, and not from the library (12, 13).

**What only names one case of a purpose**

- To report a script of the tree that hides a fault: 7.
- To look for a defect's rows before the work on it: 4.
- To put the team's dead code into the report with its idea: 15.
- To name the later works on a type rule: 3.
- The steps "go back to building": 1.

**What belongs elsewhere**

- That a refactoring of the checker or the code generator is shown by the same class files is in `compiler.md`, "Testing an edit here", with the tool.
- The steps for a report's draft row would stand better in `records.md`, beside the other commands of `ledger.py`. The group `record` has that file.
- Nothing here belongs to a role's file. The skill names no roles of a batch, on purpose: the brief says who builds, gates and pushes. He asked for this on 10-06 (`2650f961-33fd`).

**What stays in the copies though it sounds like a rule**

- The setup of each call, the step after an edit, long commands in the background, and no `ant` through `tail`: the Bash tool and the build set them.
- Which part a task needs, and that `revival-changes.md` is read whole by a task that reads or changes the original tree or reviews such a change. The coordinator settled that scope on 11-03, after only 9 of 20 agents of batch 25 had read it. He wants the skill to correct what the training brings along (`94389008-f490`).

**Where two purposes pull apart**

- 4 and 5 against thoroughness. He feared both: work done again, and claims from nowhere. The answer is the moment. The source is named when something is written. Nothing given is checked.
- 14 and 15. The copies go, the idea stays. The later word, 15, narrows the earlier.
- 13, wide design, and the brief's bounds. What is built is what was asked for. The width is in the design.
- 2 lets a worker choose when the choice can be undone. A few things look small and are his: P-193 has each design that would let a program see how a value is stored, or would tie the language to one store, put to him before it lands. No part of the skill names P-193.
