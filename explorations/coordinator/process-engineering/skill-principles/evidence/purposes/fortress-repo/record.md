# What the rules on report, record, commits, session and build are for

This is for the writer who writes these four parts of `fortress-repo` anew: `records.md`, `committing.md`, `session.md` and `build-and-caches.md`. Their facts stand in `read/fortress-repo/references/`, with a line `[[record n]]` where a rule with purpose n stood.

**curator**
: Person in charge of the restoration of Fortress. He dictates, so his words hold slips of dictation. They stand here unchanged, with `…` where something is left out.

**worker**
: Agent that one of these parts is written for. It has a brief, and seldom sees the conversation.

**coordinator**
: Session that talks with him and sends the workers.

How to read a purpose:

- **Moment:** when the worker should think of it.
- **Protects against:** what happened, or would happen, without it.
- **His words:** one message each, by its ID and its time in UTC. `/home/user/fortress/.claude/skills/coordinator/scripts/workbench.py ID -C 2` shows it in its place.
- **Rests on:** whose word it is. "The coordinator's word alone" means that the sources name no message of his.
- **Without being told:** whether a strong model does it anyway. It says nothing about Fortress itself, of which a model knows almost nothing.
- **Cases:** rules of the old text that only name one case of the purpose. They need no sentence of their own, but where a case holds a number or a condition that is nowhere else, it is given.

---

## The report

### 1. What the work learned reaches the next one, who sees only the report

**Moment:** the worker notices something about the tree or the language that it did not know, during the work and not only at its end. Then again when it writes the report.

What nobody hands over is worked out again by the next worker, at full price. So the report holds what was learned, also where the brief did not ask for it: a defect in passing, a command that had to be worked out, a way of working that turned out well or badly, a sentence of the specification that is false now. What the worker did along the way is no part of it. The transcript keeps that.

It is not a second job. A small task has a small report, and an item with nothing in it stands only for FACTS ("none"), since its reader must know that it was thought of.

**Protects against:** what he called a write-only repository: heaps of reports, and workers who rediscover by search what an earlier one had found. Of batch 10's findings, some, such as a useful switch of `fortress compile`, reached neither FACTS nor the ledger nor the skill (a study of October, named in the sources).

**His words:**
- `c2153d52-dd70`, 10-08 06:21: "how do we give all the workers the enough like in context information to be efficient and not to waste tokens for rediscovering stuff that was discovered before"; on what a finding is: "I have found a file to edit it probably not a finding finding is something that deviates from … the specification or an issue that you found during building code"
- `838c1e78-504f`, 10-08 05:17, on the other side: "I was worried about every worker being distracted with her reporting task"
- `c9571461-b408`, 10-06 18:51: "I think not every worker is asked to produce a record so maybe this needs to be somehow made optional"

**Rests on:** him for the purpose, for "finding", and for the report as the opening of the part. The list of items is the coordinator's.

**Without being told:** a model reports defects. It leaves out commands, lessons and facts that the brief did not ask for.

**Cases:** the items Commands and Rules for the skills; sentences of the specification made false (one batch's only blocking fault was such a sentence, unreported); a defect that was only read.

### 2. A choice that the worker made can be seen as a choice

**Moment:** two ways are open, the brief and the record don't say which, and the worker takes one.

He carries the responsibility for this work and rarely sees its code. He can only answer for choices that he learns of. So the report says what was chosen, what else was possible and what spoke for it, apart from the findings. A choice that hides in a sentence of the findings counts as not made. A choice that is his is put to him in the report, open, with its alternatives.

Whoever reads the report brings it to him. So the worker leaves nothing out because it seems unworthy of his time.

**Protects against:** defaults that he learns of weeks later. A worker that thinks it may not raise a question at all: an early wording of the skill read so to him.

**His words:**
- `c95d99f3-2ca1`, 09-22 05:21: "I did not know what you did. I need to know what you did. And I need to be aware of, of those choices and decisions because I am the one carrying the responsibility for the consequences as a director of this revival."
- `5d1b24e8-b2b5`, 10-06 18:44: "somehow needs to be away for worker to raise a flag. That coordinator knows how to bring back to me? … That last sentence seems to set a rule against this specific crucial mechanism."
- `631c480a-fe3a`, 11-03 18:20: "It is not only about me correcting defaults, but also understanding what changes are we doing to the repository"

**Rests on:** him. That a decision buried in the findings is no decision, and that the worker does not choose what is reviewed, is the coordinator's wording.

**Without being told:** no. A model makes the choice and describes the result.

**Where else:** `exploring.md` has the same purpose for whose choice it is, and the form of a decision not taken.

### 3. The work runs to its end, and stops only before what can't be taken back

**Moment:** the work meets a point that its brief wants reported, or a step that goes against a decision.

A point to report is something that the curator wants to look at. It is no reason to stop. The worker does what the brief says for it and finishes. Two kinds of step it leaves undone and puts into the report as an open decision, with the alternatives: one that can't be undone, and one that would change a decision of his.

**Protects against:** a worker that halts at a harmless point and leaves the job half done. The points were once called "stops", and even he read that as conditions that stop the worker.

**His words:**
- `17627a62-fffb`, 10-06 17:13: "are these conditions for stopping the worker when something goes wrong"
- `8f71dd45-0043`, 10-06 17:18: "I don't think stop is a very good term … points to report is much better", and "it's briefing will brief to worker on point to report and then we do not need to define this"

**Rests on:** him for the term, and for the brief as the place that names the points. The two kinds of step that wait are the coordinator's word. They are two of the four conditions of core 2 (`exploring.md`, "The choices that are yours"), so a pointer there is enough.

### 4. A claim stands on something that ran, and the reader can check it

**Moment:** the worker writes that something is so, in a report, a row, an entry or a hand-over. Above all when it knows it only from reading the code, or from somebody's report on an older tree.

Later work builds on these sentences without asking again. So each shows its ground: the place in the tree, or the command with the few lines of its output that matter. A gap in the ledger is a claim that something fails, so somebody has seen it fail, on the tree that stands now. What was only read or inferred is worth writing down too, but it says so. What could not be seen says so too, such as a history that a shallow clone does not hold.

**Protects against:**
- Six rows filed from reading alone, with a status that claimed a run (12-04).
- R-1323: measured at 07:47, fixed at 08:20 on a branch, filed at 09:48 as an open defect, because nobody ran the draft row again on the present tree (12-08). He was "massively confused".
- A compiler defect that never was: the message looked like a known one, and nobody reduced it for eight days (12-08).

**His words:**
- `f2eb1485-bce2`, 12-04 21:45: "2", his choice of: run a reproducer for each now, and from now on a row known only by reading goes to a worker who runs it before filing (the ask is the coordinator's, `63022caa-eeec`)
- `a640137c-43c5`, 12-05 09:19: "My point is not to prevent a defect detected by reading only from landing in FACTS but to encourage writing a reproducer test case."
- `fd681e6e-d667`, 12-08 16:46: "Why didn't that happen? … There is some process gap here"
- `23028b9a-9248`, 09-29 20:53, on the ledger's rows: "Those are like our bug reports. And you write a test with the reproduction and then make it pass."

**Rests on:** him for the row that a run shows. The draft row that is run again, and the form of a citation, are the coordinator's.

**Without being told:** a strong model cites. It does not say of itself "I only read this", and it trusts a draft row.

**Cases:**
- A draft row: its reproducer runs on the worker's tree as it stands, unless the report shows that run. The result decides whether the row is added, narrowed or dropped.
- A measurement that is taken again says what changed in the code.
- Results are quoted in two to five lines, each with its command. A file under `tmp/` is never cited, since nobody else has it.
- "A fix of a row starts with its reproduction, written as a test" belongs to the purpose of test first (P-102), in `tests-writing.md`.

### 5. Two times are compared only where the difference is the code's

**Moment:** a time is written down, or set beside an older one.

The same stage once took 90 s on one host and 131 s on another with the same model name of the CPU. So a time names its machine, and old and new are timed one after the other, on the same machine since the same boot, if the difference matters. That is what the copy means by "in one run". It also means that a base time from an earlier boot, in a brief or a report, doesn't stand in for a new one, unlike every other result (core 4).

This is no call for a strict procedure. What is looked for here is a change of several times, not of some percent. So no locks, no pauses of other work, no series of runs.

**Protects against:** a slowdown that is only another host. And, from the other side, the elaborate rules for timing that he struck twice.

**His words:**
- `39762a49-53ee`, 10-17 10:28: "we are... trying to address slowdowns that are orders of magnitude. You do not need to over-engineer the measurement strictness by locking and excluding other parallel activity on the machine"
- `d31310e8-d782`, 10-17 10:29: "we don't need to run it 3 times. That's also over-engineering in this case."
- `ec90392a-74dc`, 12-14 15:42, on "you need a silent machine, nothing can run beside it": "There are all WRONG."
- `37f357f7-7408`, 12-14 16:40: "I don't want rules for benchmarking for workers. We'll design a benchmark suite later-ish."

**Rests on:** him for the limits. That a time names its machine is the coordinator's word, from a probe's measurement. By `37f357f7` even that should stay short.

---

## The record

### 6. The record is asked before the tree is dug up

**Moment:** four moments, each with its query.
- Before a choice among ways to do something: `positions:`.
- Before a behaviour of the tree is investigated: a title query of FACTS.
- A defect turns up, or a strange message: `ledger-find:`, before it is investigated.
- A file of the original tree is about to be edited: `ledger.py find --cites FILE`. The rows that the edit can change are read.

A fifth: before the worker writes that the record does not hold something. The title queries don't see the body of an entry, so a grep comes first.

The record is a map of the territory. It is also far too large to read whole, so the worker takes the slice that it needs, and the report behind an entry only when the entry is not enough.

**Protects against:** work done twice. None of batch 10's four workers asked the record anything between its briefing and its fix.

**His words:**
- `71e1948e-7063`, 09-30 05:24: "I don't want you to be searching with a flashlight in a dark room. I want to give you a map of the territory."
- `159c1bc4-590e`, 10-08 05:46, on the ledger: "it is probably not safe to start reading the ledger … this section should probably tell the agents how to deal with it safely"
- `94389008-f490`, 10-08 05:42: "there needs to be instruction like a trigger went to open it why why would worker go in there"

**Rests on:** him, also P-32. Which moment has which query is the coordinator's work, after his `94389008`.

**Without being told:** no. A model greps the tree. This is the purpose whose moment counts most.

**Cases:** a query for each entry that a brief names; the search for the message "Unable to read serialized data" (`build-and-caches.md`). `SKILL.md` says the same for a defect and an edit.

### 7. The record says how things are now, and its history stands elsewhere

**Moment:** an entry, a row or a source comment is written or corrected.

Whoever reads an entry wants to know what holds today. How it came about costs him attention and hides the state. So what became false is rewritten in place, as if it had always been so. The tools keep the earlier text in the history files. The same goes for a row whose gap has changed: a new line, not a note on the repair. And for code: the comment says what the code does, and the commit message or the report says why it was changed and where it came from.

**Protects against:** entries that are a pile of corrections. By his word, that was the bulk of FACTS' size in September.

**His words:**
- `71e1948e-7063`, 09-30 05:24: "facts should be written as a description of a status quo. What is currently true in repository. … history is the debug mode with full provenance, but the facts and positions should reflect the current state"

**Rests on:** him for the record. For comments, the project's old protocol (provenance "in commit messages and reports rather than source comments"), no message named.

**Without being told:** no. He names the instinct to keep provenance everywhere.

**Cases:** an entry's history is read only when the tree disagrees with the entry.

### 8. One subject to an entry, one gap to a row

**Moment:** the worker has something new, and an entry or row on nearly the same matter is there.

An entry or a row is cited, fixed and closed as a whole. If it holds two things, a citation is ambiguous, and a row stays open for the half that is left. So the new thing gets its own place, also if it sits in the same code.

**Protects against:** about one open row in seven held more than one defect in November, and entries that he called "a random potpourri of unrelated facts" (F-63).

**His words:**
- `c3372759-b594`, 11-30 20:40: "Each bug should have its own row. You need to update all the references to it as well"
- `bea83b07-20f1`, 11-30 21:06: "whoever is writing ledger gap doesn't combine unrelated things into one row"
- `fd6b7035-b12d`, 11-24 13:50: "Aren't these multiple statements? Like, what is uniting the things in it under one fact, other than they probably originated from the same batch?"

**Rests on:** him.

**Cases:** a row from the brief that holds more than one gap is split by the worker; another such row that it meets is named in the report under "Defects". Who splits is the coordinator's word.

### 9. Each thing has one home, and the others point to it by its number

**Moment:** the worker is about to repeat what stands somewhere else, or to cite it.

A copy grows old, and nobody finds it when the original changes. A number can be searched for, so it is written in the form that a search finds. And the pointers run one way. The specification describes the language, so it names no row. FACTS is the ground of the skill, so it cites no skill: a fact that rests on the skill rests on itself. A decision of his stands in POSITIONS, put there only by somebody who was given it to record.

**Protects against:** circles, and copies that disagree. Entries that were cut because "the skill says it already". A range of rows whose middle no search finds.

**His words:**
- `cfcaecfd-7cb2`, 12-01 09:22: "we need to start referring to rows using unique ID, like r-number"
- `24c747d8-2962`, 12-01 09:26, on ranges: "we wouldn't be able to match on the middle numbers. We need them in."
- `41d5414f-5012`, 11-24 13:41: "this rewrite creates a cyclical dependency. Facts can never cite skill."
- `db1993b9-c261`, 12-01 05:13: "no bug mentions in specs"
- `9b67a38f-1e86`, 12-24 06:50: "You can launch the specification without mentions of our gap ledger."

**Rests on:** him for the forms and for two of the three directions. That a row cites no entry of FACTS or POSITIONS, and says a decision in words, is the coordinator's.

### 10. FACTS holds what is true of Fortress and changes what a later worker does

**Moment:** the worker thinks "this should be on record".

Two questions settle it. Is it about the language or the original tree, or about how we work? How we work goes to the skill writer, by the report's item "Rules for the skills". And: what would a later worker get wrong without it? If nothing comes to mind, the hand-over says so, and the rewrite after the work decides.

If one discovery has both sides, they part: the property to FACTS, the rule to the skills.

**Protects against:** a FACTS full of conventions and of remarks that inform nobody.

**His words:**
- `0466d550-9bcc`, 12-04 21:33: "are these really facts about a Fortress repo (language spec and implementation), or more like encoding of our way of work? … how did these end up in FACTS?"
- `5f804d7d-e039`, 12-04 21:38, his go to take them out
- `04bc8f90-0936`, 12-03 23:26: "you can also remove unnecessary claims/entries from the records if they change nothing for the coordinator and workers"
- `fd6b7035-b12d`, 11-24 13:50: "How does it inform anybody about anything?"

**Rests on:** him.

### 11. A fact says how far it reaches

**Moment:** the fact is written down, right after the runs that showed it.

Only the worker knows now what its runs covered: which path, which types, which build. Later nobody can tell, and the sentence is taken to hold everywhere. So the hand-over gives the limits with the fact, and what was not tried. The wording doesn't matter, since somebody rewrites it. The content can't be added afterwards.

One limit is easily missed: the evidence came from a build that somebody had changed for a trial. If the change gave a library function by name what a program's own code does not get, the result shows nothing that may be built (P-190).

**Protects against:** a fact measured on one path that is read for both. Entries shortened until what they need is gone.

**His words:**
- `41d5414f-5012`, 11-24 13:41: "The point here is not to take long entries and strip them of all necessary information. It's the opposite."
- P-190 for the changed build, his decision of 12-12 and 12-13.

**Rests on:** him for the purpose. The items of the hand-over are the form that the coordinator and two reviews of December worked out. They are kept as facts in the text.

**Without being told:** partly. A strong model gives limits if asked, and forgets that its build was changed.

### 12. A study is found by one line that says what it found

**Moment:** a new file is made under `explorations/`.

INDEX is read to learn whether a question has an answer already. Ten lines for the parts of one study hide it. So what only feeds a report lies beside it in `evidence/`, without a line, and the line of the report says the answer in the words of somebody who searches for it.

**Protects against:** 927 lines in December, some studies with 20 or 100 of them.

**His words:**
- `c8373f02-533a`, 12-23 04:18: "They were supposed to gather evidence … there's should have been consolidated into one report. … so that this exploration has single index entry in the end."
- `f565c7a1-a692`, 12-23 04:33, on the coordinator's "fewer lines, each one a real answer, so that nobody has to dig up again what we already worked out": "That's it."
- `accf1ad9-c4aa`, 09-24 07:08, on `explorations/` as the place: "to remove confusion for any workers"

**Rests on:** him.

---

## Committing

### 13. A commit holds what `main` is to keep, and nothing else

**Moment:** `git add` is about to be typed. Also on a branch of one's own.

What is committed stays in the history for good. How the work was done is in the transcripts, and they are backed up. So logs, captured output, copies of tools and caches stay in `tmp/`. That a file is ignored by git is a sign that it does not belong. Whoever renames it to get it in has the question the wrong way round. A path that the worker names is a path that it looked at. A folder or `-A` is not.

**Protects against:** a copied caches folder of 85 MB that reached `main` on 09-19, and two commits that had to be rewritten. Weeks of captures as `.txt`, because `.out` was ignored.

**His words:**
- `df0ea447-86ad`, 09-29 20:42: "the commit discipline in a branch should not be different from what you will be committing to the main. Like don't keep temporary shit around. We are backing up the transcripts anyway from all the workers."
- `73c26132-d5a8`, 09-19 12:50: "we don't need to commit them, right? Because out is excluded in git ignore, but text would keep accumulating in the repo."
- `c632aafb-5610`, 09-19 16:52: "I don't want that shit in the repo."
- `212a090c-b062`, 10-06 18:35, on the renaming: "maybe we should like extend the description … if we want to describe the reason as well"

**Rests on:** him.

**Without being told:** a model commits its evidence, since it feels careful.

**Cases:** never `git add -A`, never a copied directory; more than a few hundred lines are staged and read before the commit; a probe commits its patch, not its edit. `SKILL.md` has a sentence for the same.

### 14. The worker's work is safe on GitHub as it goes

**Moment:** a piece is finished, however small. Not at the end.

A container can be lost with everything that lies only on its disk. So the worker commits each piece and pushes after each commit, itself, as far as its brief lets it. The report belongs to it. It is a file in the tree, and the final message is its short form. What the record gains from a piece goes in with that piece, so that no commit says one thing and the ledger another.

**Protects against:** work that was lost when a session died. Reports that lived only in a message: for weeks Claude Code refused workers a file named REPORT, and they obeyed.

**His words:**
- `f8677d2d-b2a7`, 09-26 01:52: "Workers should be committing themselves as they go, focused their files only. Protects against container failures"
- `03a47434-31ae`, 12-08 17:55: "it only creates space for failures. You are delegating the work, and pushing commits is the lowest of menial work."
- `5e1a945b-af39`, 12-08 20:04: "it should write a report to a file, and final message is just a short version of it … It should commit."
- `19d7a7c6-fc6d`, 12-08 20:55: "We should tell workers to write the report using bash and avoid the write tools limitations."

**Rests on:** him.

**Without being told:** no. A model commits at the end, and waits for leave to push.

### 15. Others work beside you, so you touch only what is yours

**Moment:** something that the worker did not make lies before it: an uncommitted edit, a commit in the list, a process, a folder, a branch.

Several agents share the machine, the scratchpad, often `main` and sometimes a tree. What looks left over may be another's work of this minute. So the worker commits its own paths, pushes its own commits, stops its own processes and deletes its own folder. It can tell them: by the path that a process runs under, and by the hash that its own commit printed. A pattern can't tell them: `pkill -f` hits the same script in another tree, and even the shell that calls it.

**Protects against:** a worker that deleted the whole shared scratchpad on 12-23, with the folder of a running worker in it.

**His words:** `f8677d2d-b2a7`, 09-26 01:52: "focused their files only". On the limit of such rules: `f30efe58-cf71`, 10-08 06:06: "organizing the situation so that the worker can safely write into this is coordinator's problem or script problem we shouldn't be bothering agents with like stressing them about."

**Rests on:** him for the commits. For processes, the scratchpad and the push of `main`, the coordinator's word, from what happened.

**Cases:**
- The push of `main` when another agent's commit stands in the list: look again shortly, since that agent pushes right after it commits. If the commit stays, push nothing and say so in the report.
- In the shared scratchpad: a folder named for the task, written and deleted by its worker alone.
- No branch is pushed that neither the text nor the brief names.

### 16. A refusal is an answer, and it goes into the report

**Moment:** the permission check, or GitHub, refuses a call.

The worker can't know why, and the way through is not its own: the curator can give leave, or a rule in the settings. So it does not look for another tool or another route to the same result, and does not try later. It says what was refused, with git's message where git refused, and what was left undone by it.

One thing first: was the command the one that the settings allow? They match it as it is written. Something added to it, or put before it in the same call, is what gets it refused.

The refusal of a tool that only has a limit is something else. The Write tool does not take a file named REPORT from a worker, and Bash is the way that he wants.

**Protects against:** a check that is walked around. And pushes that were refused because workers added `; echo rc=$?` or setup lines to the command.

**His words:**
- `c80191bc-5fcd`, 11-30 10:58: "check whether the worker skill gives them the command they should run in the form that is permitted by the permissions"
- `1745dab7-c99e`, 12-08 13:15: "look at the bash sys return code. You do not need to echo it"
- `845934da-9392`, 11-30 11:03, on how to write this: "Your instructions are making the call longer and longer. … now you tell them, don't do that, don't do this"

**Rests on:** him for the form of the command. That a refusal is not worked around, and that a refused push is reported and not repaired, is the coordinator's word, the second marked "put to the curator" with no answer named.

**Without being told:** a model tries the next route. This one needs saying.

### 17. What he has settled does not come back to him

**Moment:** the worker sees an old branch, or a commit whose footer names a model, and wants to report or mend it.

Both are known, and he has decided to live with them. He deletes branches himself when he likes. A footer that names a model is no fault. So nobody checks for these, lists them, or rewrites a commit for them.

**Protects against:** his patience spent on trifles, over and over.

**His words:**
- `aa4a6f1a-ebc3`, 11-06 12:30: "Stop reminding me about deleting branches. … I will get to them when I get to them."
- `02366cc0-797d`, 11-07 06:15, that the limit is the cloud container's: "Let's not handicap such Claude Code session with incorrect info."
- `856c865d-461c`, 11-07 05:19: "no model odd better than a lie" (odd: read "is")
- `4c754391-09d4`, 11-07 14:19: "record in the skills … that I don't fucking care."
- `d80742a2-7a36`, 11-30 20:11: "Where we need a specific model, we must write Claude Fable 5.1 into the script."

**Rests on:** him.

**A step that needs no principle:** the footer and the way to name a model are his decisions and stand as facts. In October he did not want a rule on identifiers at all, since the system prompt has one (`cc9e005a-bac9`, 10-06 18:32: "we do not need to duplicate I do not care"). So the less is said here, the better.

### 18. The public history shows whose work it is

**Moment:** a text names who made something, a file by somebody else is to go in, or a commit edits the team's tree.

The repository is public. The team made the language, and the revival is its custodian. So the revival takes no credit, and a commit that edits the original tree says so in its message, so that its changes can be told from the team's work. One third-party port, whose commit stands at the start of the revival's history, gets no credit and no mention of its author: the tree is not built on it, and the record must not lead anybody to think so. A paper or deck under copyright stays out of git. What goes in is the worker's own summary, with short quotations that name their source.

**Protects against:** a wrong account of where the tree comes from, which stood in more than ten files. Files of Oracle's that can't be taken back out of a public history.

**His words:**
- `5e277818-9e0c`, 08-23 14:17, on the port: "I don't wanna see them mentioned anywhere."
- `b6ce56f6-9e0b`, 09-23 06:33: "I still prefer that the record does not mislead you or anyone else to thinking this is built on [the port's] graft, because it is not." (The brackets stand for a name.)
- `88ec26eb-d806`, 10-10 06:44: "maybe let's make an exception to our rule for leaving the copyrighted presentations out of the repo", for an open-access paper

**Rests on:** him, and P-19. The flag in the commit message, and no self-credit, come from the project's old protocol, with no message named. The exception for an open-access paper is one paper, that of POPL 2019, whose text lies in `research/extracts/`. `research/README.md` says so. It is done, and the part needs no sentence on it.

---

## The session

### 19. A wait doesn't outlast the cache

**Moment:** the worker is about to wait for a build or a suite. Late in a long task it costs most.

An agent's cache lives five minutes. After it, the next request writes the whole context again, some hundred thousand tokens for nothing. So one wait stays under 240 s, and the next follows it. Each stands alone in its message: the calls of one message run one after another, and only the request after the last renews the cache. The usual advice to send independent calls together does not hold for waits. In the main session the cache lives an hour, so its waits stay under an hour.

**Protects against:** 361K tokens for one wait of 270 s that ended after 284 s. A worker that sent several waits in one message for an hour, at about 470K tokens a time. By the coordinator's count, 20.1M of 35.3M tokens of one run of batch 42.

**His words:**
- `fb4dcde9-99e2`, 12-23 04:59: "worker's KV cache lasts 5 minutes. Longer runs pay full write of agents context when the long tool call returns."
- `b3bad176-f6d2`, 12-22 16:04: "Are we still losing context by expired KV caches with large worker contexts?"

**Rests on:** him for the concern. The numbers are measured, and 240 s is the coordinator's margin.

**Without being told:** no.

### 20. A long command outlives the call that started it, and leaves its result behind

**Moment:** a command that can take more than a minute or two: a build, a suite, a library.

The Bash tool ends a call at its limit, and a stop of the session ends every agent. What ran inside the call is gone then, with its output. A detached command goes on, and its log with the line `EXIT=` says later how it ended. Before a very long run, a look at the disk (`df -h /`) saves the run from dying for want of space.

**Protects against:** a suite that was run again for 21.7 minutes, because its summary had gone through `tail` when the call was cut off.

**Rests on:** the coordinator's word and measurement. No message of his is named.

**Without being told:** a model uses the tool's own background mode, which dies with the session. So the command line, kept as a fact, is what matters.

### 21. Beside a batch, the batch goes first

**Moment:** the brief says that the worker runs beside a batch, and it is about to start a build or a program.

The batch's builds and tests decide when work reaches `main`. A probe can wait. The machine has 4 processors and no swap, so a second run can slow the suites or make the kernel kill one of them. The line in the text sees to both, so there is little left to think of: one command with a JVM at a time, 6 GB free before it, and a wait if there is less. After 30 minutes without the memory, the worker starts nothing and reports back.

**Protects against:** a batch's test killed for want of memory by a run that nobody waits for.

**His words,** on the other side: `90245f38-40ad`, 12-23 05:06, on a worker beside a batch that was paused as a precaution: "You are overcorrecting again." And `39762a49-53ee` (purpose 5) on timed runs: no lock, no waiting for other work.

**Rests on:** the coordinator's word and measurement (10-16, 12-23). The rule that a timed run is a plain run is his.

### 22. After a stop, the work goes on from what the disk holds

**Moment:** the worker starts again after an interrupt, a stop of the process or a lost message.

The disk is still there, and often a command still runs. So the first look is at the tree and the logs, not at the memory of the plan. What has ended on the same tree is done. What still runs is waited for. The work goes on at the first step whose log is missing, cut off or failed.

**Protects against:** a build or suite that runs twice, or two at the same time in one tree.

**His words,** on runs, for the coordinator: `7d80ac61-39dc`, 10-03 05:02: "when I said relaunch, is that a different interpretation when I wanted to say resume?" On work done twice: `fbc4de1e-9197`, 10-02 19:27: "I want to eliminate all waste of this type. Where we are re-executing stuff for no reason."

**Rests on:** him for "nothing twice". The steps are the coordinator's.

**Without being told:** mostly. What helps is how to tell an ended log from one that still grows, and that stands as a fact.

---

## Building

### 23. The run shows the code that you think it runs

**Moment:** after an edit, before a result is believed. Also when a result is surprising: is this my tree's code?

Two layers are built by different tools, and the compiled path does not see an edit of the library by itself. A run with old code gives no warning. It looks like a fix that does not work, or like one that does. So after each edit the worker makes again what the edit left out of date, and no more than that. The list of what that is, by kind of file, is the fact that this purpose needs. A `FORTRESS_HOME` left from another tree has the same effect.

**Protects against:** hours on a "defect" that was last hour's code. And the whole library compiled again for a change that did not touch it.

**His words:** `fbc4de1e-9197`, 10-02 19:27: "I want to eliminate all waste of this type."

**Rests on:** him for "no more than needed". The rest follows from how the tools work.

**Without being told:** a strong model knows the idea and not the facts. Its habit of a clean build to be safe goes against purpose 24.

### 24. A wrong result out of a kept one is repaired where it comes from

**Moment:** a build or run fails strangely, and the thought is "I'll clear the caches and try again". Some messages advise just that.

The caches know what each entry was made from, so an old entry is not used by mistake. If one is, or if a jar is missing after the library order, that is a defect of the caches or the compiler. Clearing the folder makes the sign vanish and leaves the fault for everybody. So the worker keeps the state, writes down what shows the fault, and looks for the cause or reports it. Then it goes on.

This is a reason and no taboo. Where the build itself is known not to notice something, the text says which step clears it, as `ant clean` after a source was deleted.

**Protects against:** incremental builds that never become reliable, because everybody helps himself with a clean one. Before that, from the other side, a "never wipe" that had become dogma.

**His words:**
- `6c56cab5-65fe`, 12-23 17:23: "the mechanism that makes incremental builds reliable is that we are running it all the time. If we rely on a crutch of a clean build, that shit will never work correctly. And everybody will pay for it."
- `fbee70bd-2f80`, 12-23 16:44, on a memory cleared between two compiles: "That would indicate a bug in a compiler or in how it's caching things."
- `0e873926-501f`, 10-05 04:09: "I worry that we have made a dogma of this point. It is about conserving unnecessary work."

**Rests on:** him, and P-211.

**Without being told:** no. The habit is the other way.

**Cases:** a missing jar: report the commands, their exit codes and the folder's listing, then run the library order again so that the work can go on. A failed build: repair the error, run the same command, clear nothing by hand. `NoSuchMethodError` or "Unable to read serialized data": usually a defect to record, not a skipped step. `SKILL.md` has the general sentence, on a step that passes only on a second try.

---

## Steps that belong elsewhere

- **`landing-check`, `close`, and the split of a row with its repointed citations** are the work of whoever lands. The usage could stand in the header of `ledger.py`, which has it. A worker needs `add`, `note`, `rewrite`, and `close` for its own fix.
- **What to do beside a batch** concerns only a worker whose brief says so. The text already hangs on the brief.
- **After a stop** (22): the coordinator has the same for runs. A single worker seldom comes back by itself.
- **The usage of `record.py` and `facts-extract.sh`** is in their headers and `--help`. The part repeats it so that nobody has to look. That is worth its place for the queries of purpose 6.

## Where his words pull apart

- **How much a worker is told about reporting.** 10-06: optional, and he fears distraction (`c9571461`, `838c1e78`). 10-08: the report opens the part (`c2153d52`). 12-08: every worker writes a file and commits it (`5e1a945b`). The later ones hold. The fear is met by a report as small as the job.
- **Rules against what nobody does.** `fe41d36c-c2b6`, 10-08 06:34, on a rule not to edit shared files unasked: "you are lowering about something that never happened. … I am ruling against editing such useless Kloss clause." So a ban in 15 or 16 stands only for what has happened.
- **Timings.** He wants no rules for benchmarking for workers (`37f357f7`, 12-14). The text still names the lines of a machine. It is the shortest form that keeps a time usable.

## What he wants of such a text

- `94389008-f490`, 10-08 05:42: "stated actionable instruction"
- `eba48116-c094`, 12-13 01:51: "Full tool path wastes tokens! Positions are enough."
- `cd0775bc-f673`, 10-08 04:57, on a pointer back to `SKILL.md`: "This back reference seems like waste of tokens."
- `4afdd50b-f98c`, 10-08 05:02, on words that say where an example came from: "it's just waste"

## What seemed wrong or unclear in the old text

These are for the coordinator. No fact was changed for them.

- `build-and-caches.md` says of a missing library jar: report it, then run the library order again. `sources.md` says of the same change of 12-23: "reported, and not made again (P-211)". Three lines further it says that the coordinator settled it the other way after the cold read of the same day. So the part's text is the later word: report it, then run the library order again.
- `build-and-caches.md` lets the build empty the caches when the implementation changed. By the note in P-211's history that is a step on its way out. It is still true, so it stands as a fact.
