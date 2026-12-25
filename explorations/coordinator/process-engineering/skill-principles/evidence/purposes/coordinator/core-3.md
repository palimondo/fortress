# What the coordinator's sections on the record and the boot are for

For the writer of the coordinator skill. It covers `SKILL.md` from "The record: what goes where" to its end ("The boot", "The parts"), and all of `references/record.md`. The facts are in `../coordinator/core-3.md`.

**curator**
: Person in charge of the restoration of Fortress. He dictates, so his words hold slips of dictation. They stand here unchanged, with `…` where something is left out.

**coordinator**
: Session that talks with him and sends the workers. It is the reader of `SKILL.md`.

**record**
: Memory of the project in the repository: FACTS, POSITIONS and their two history files, INDEX, PLAN, the review queue, the boot note, the held list, the gap ledger.

**entry**
: Line of FACTS or POSITIONS under its permanent number, such as `F-87` or `P-48`.

How to read a purpose:

- **Moment:** when its reader should think of it.
- **Protects against:** what happened, or would happen, without it.
- **His words:** each line is one message, by its ID and its time in UTC (August to December). `/home/user/fortress/.claude/skills/coordinator/scripts/workbench.py ID -C 2` shows it in its place.
- **Rests on:** whose word it is. "The coordinator's word alone" means that the sources name no message of his.

**`record.md` has two kinds of readers.** The coordinator reads it at every boot. The roles of three workflows read its sections "What an entry is" and "The pass" as their brief, and call them "the one home of these rules" (the files are listed in the facts, section 9). They are strong models too, but they were not in the talk, and the record that they write is what everybody decides by. So this part has to say what a good entry is in full. It can't be only a reminder.

---

## What goes where

### 1. Each kind of knowledge has one home, and everything else points to it

**Moment:** the coordinator, or a worker for it, is about to write something down.

A thing that stands in two places changes in one of them. Then two readers act on two truths. With one home, a correction is made once, and a reader knows where to look.

The homes follow from who reads them and what for. Workers read FACTS and POSITIONS, so these hold the project and nothing about how the curator and the coordinator work together. What is to be done stands in PLAN. What waits for his word stands in the review queue. How to work stands in the skills. A gap between the team's design and the tree stands in the ledger.

The pointers run one way: PLAN and the review queue point to entries, entries to rows, skills to the record, rows to the specification. Nothing points back. So a landing can change the plan without touching a fact, and no fact is cut on the ground that a skill repeats it. A skill is written from the facts. If the skill then became the ground for cutting the fact, nothing would be left to check it against.

**Protects against:** entries full of "still to build". FACTS with rules of citing in it, which he found on 12-04. The 88 settled lines among the open ones on the held list.

**His words:**
- `04810d95-7af0`, 10-13 09:16: "positions and facts I believe should relate to the project only" and "every other thing about working between us needs to go to the coordinator skill"
- `f40083b4-a393`, 10-22 10:46: "we need to go to the single home for each type of information" and "the future needs to live outside of in a plan" and "the fact and position doesn't need to have a backlink"
- `c8a9904c-6d8c`, 10-22 10:23: "What is written and what is not written is not exactly my position."
- `ef342cc7-ac92`, 10-22 16:56, where the coordinator had gone too far: "Positions do refer to facts. You are now trying to force a rule that positions do not point to facts."
- `41d5414f-5012`, 11-24 13:41: "Facts can never cite skill." and "It can never be a ground for reducing what's written in the fact."
- `0466d550-9bcc`, 12-04 21:33: "are these really facts about a Fortress repo (language spec and implementation), or more like encoding of our way of work?"

**Rests on:** him. The line between a rule of work and what a fact means for the work is the coordinator's (12-04). So are the rules that a rule of work stays in its entry until a skill has it, and that a row never cites an entry.

### 2. FACTS and POSITIONS say how things are now

**Moment:** an entry is written or rewritten, and above all after a landing.

A worker decides by the entry without knowing when it was written. What was built when, what corrected what, and what comes next make it search the entry for the part that holds today. So the present stands in the entry, the past in the history file under the same number, and the future in PLAN. This costs nothing, since the tool keeps every earlier text.

Bringing an entry in line with the tree is no decision. It needs no yes of his.

**Protects against:** entries that tell the story of a repair. A coordinator that asks him to approve that the record says what is true.

**His words:**
- `f40083b4-a393`, 10-22 10:46: "positions and facts should be either timeless or describing the status quo"
- `f4a21c99-393e`, 10-31 08:19: "you don't need my approval to bring the record in line with reality" and "It is nice to be aware of what changed"
- `P-130`, now only in the history (`facts-extract.sh 'history:P-130'`): "what is true about the repository snapshot at this moment in time" and "I don't want you to be searching with a flashlight in a dark room. I want to give you a map of the territory."

**Rests on:** him.

### 3. A question or an order of work that stands only in the talk is lost

**Moment:** a question for him comes up, or he says what comes next.

The boot note is rewritten, and the context is emptied. What lives through both is an item in the review queue and a place in PLAN. So the item is opened when the question is put, and every other file carries only its number. If he sets the order of the work or its next target, PLAN's phases are changed to it, before anybody plans a batch from the old ones. The questions that the new order needs get their items then too, and the boot note's next question is the one that now comes first.

**Protects against:** his decision of 11-17, microGPT's slice first (`9ab29a48-adfb`), which stood in a note beside the phases, while the batches followed the phases. The questions of the harvest in December: they were promised, had no item, and two boots left them out until he asked.

**His words:**
- `82f83110-ef58`, 11-24 10:02: "we are specifying the review queue to be used as a single place to store open questions. It gains identifier that can be used as a reference from other places."
- `70ec11de-9876`, 12-14 10:09: "In order to make this true, it must be written down in some persistent record."
- `7bb814f3-5822`, 12-15 15:41: "we said phase 5 is basically done … and it is not reflected here in the history that you reflected back to me. So what's missing?"
- `e8bb2002-74e6`, 12-15 15:49: "This was promised to me that when we will be planning now you will be putting the questions."

**Rests on:** him, and approved in its words (see "Approved word for word"). The two sentences on the items for PLAN's new phases and on the boot note's next question are the coordinator's, from the note on the boot of 12-15.

### 4. What he says holds from that moment, and reaches the text that people act by

**Moment:** he states a decision about the project or a rule about the coordinator's work, or names a fault.

Two things are apart: the rule, which binds at once, and its wording in a skill, which takes a writer and sometimes his yes. The coordinator doesn't wait for the second. In between, the rule has to live through a compaction. So a rule that the skill doesn't hold yet is quoted in the boot note.

A decision about the project goes into POSITIONS at once, since workers read it there. A rule about the coordinator's work goes to the skill writer, together with the other points since its last task and before the next compaction or clear. His own naming of a fault is such a point too.

The held list is for what must wait: the points of a reading that he hasn't ended, and what can't be changed while something runs. It is there so that both come back to a thing. It isn't a store. A study of 12-16 found that most of his corrections were written down there and never reached the text that the coordinator acts by. Its points lay waiting for a "next opportunity" that nothing started.

Only he, or evidence that the point is settled, takes a line off the held list. A line may move to the review queue.

**Protects against:** the same correction from him three times. A rule that is known and lost at the next compaction. Points of his that disappear.

**His words:**
- `51196cfd-8c29`, 10-13 09:05: "what I am telling you didn't enter the permanent record. And didn't survive several subsequent compactions"
- `e87fc993-df15`, 11-03 06:10: "if a compaction comes in between, in order to retain this behavior, you quote that modification in the boot node … and then also at the next opportune moment, update the skill" and, on the offer to wait: "do you want to be stupid and catastrophically forget?"
- `3a5a0b18-c2a2`, 11-07 07:17: "a curator triggered update up skills should write a proposal of all skill updates from the held list as well"
- `b734ea38-9e79`, 11-24 11:58: "I am putting things on the help list so that we get back to them. You will not delete them on your own. You may move them to the review queue."
- `53241b1c-ee3f`, 11-24 12:00: "If we already addressed them, you can remove them."
- `f485bbc9-1620`, 12-16 01:09: "Writing to the held list is exactly something you should do now."

**Rests on:** him. The exact order of steps (one task before the next compaction, the words first in chat and then on the page, what waits during a reading) is the skill writer's of 12-18. It landed on his general go of that night, without his look at the words.

### 5. A line that says what he decided says that, and no more

**Moment:** the coordinator writes to POSITIONS, the held list or the boot note what he said or decided.

Workers and the coordinator decide by POSITIONS where he isn't asked. So a wrong line there is repeated in every such decision. It goes wrong in two ways. His yes is written down without what it answered. Or a proposal of the coordinator's, which he didn't take up, stands there as his.

His dictated words are not the text. They are the source against which the text is checked, and they go to the history with their time. The entry holds his meaning in few words that a fresh worker understands. Quote him only where his exact words are the decision.

A principle that the coordinator draws from the talk is no decision of his yet. It is still worth keeping, since it would help workers to choose right. So such principles are gathered on the held list, and he looks at them before a batch is launched. What he takes goes into POSITIONS.

**Protects against:** the numeral design of climb batch 29. The coordinator had written its own proposal into the held list as his decision, and a batch was built on it. Also a detail of the implementation inside a position of his, which later blocked a rung.

**His words:**
- `51196cfd-8c29`, 10-13 09:05: "I don't think it is the essential part of recording my words verbatim in positions." and "The trick is to catch when you do the lossy compression." and "So that my words do not get twisted."
- `c029e74d-1739`, 10-28 07:26: "it is not the point to keep them in my voice. The point is to extract my meaning and encode it in a way that a fresh worker understands"
- `23b705a9-8c39`, 12-14 07:56: "I want you to be proposing principles of mine that we are expressing here, maybe put them on the held list, so that we end up with a set of principles in positions when we are launching … We will review it before we launch."
- `bd7a976e-0b66`, 12-14 18:45: "you pick up only my agreement sentence and put that on the record, but the full meaning is apparent only when you check that timestamps in the transcript and see your and my messages together"
- `0c1c92d2-cc23`, 12-24 20:06: "You're not changing a word of mine, but adjusting implementation detail you added to my position."

**Rests on:** him. The hook `curator-words-reminder.sh` says the same after each write to one of the three files, in a text that he approved on 11-10. The skill doesn't name it. How the candidates are sent (one message, a list and no ask, and what happens if the go says "launch with no further word") is the coordinator's of 12-18.

### 6. A premise that he corrects is corrected wherever work still reads it

**Moment:** he corrects something that a text states.

Each place that keeps the old sentence makes the next worker act on it. The places word it differently, so a search for one wording finds only some of them: look for the subject too. Whatever records a past moment stays as it was, such as a history, a finished report or a source list. It is true of its day.

**Protects against:** his correction of 12-07 on what the running time is spent on. It reached one report. Two facts, one position, PLAN and a page kept the old premise until 12-11.

**His words:**
- `c4c8f7c9-8b29`, 12-11 15:48, to the coordinator's proposal of this rule: "YES! This sounds like changes to skill and landing workflow prompts. So yes, approved."
- `debd4f5c-0aef`, 11-09 17:20: "I think like correcting the record goes before."

**Rests on:** him, for the rule. What counts as a live text is the coordinator's.

### 7. What we know already is looked up, not worked out again

**Moment:** the coordinator is about to state or use a fact, to measure, to brief somebody, to explain how something came about, or to put something to him. And again when it is about to say that something doesn't exist.

The maps were built so that nobody has to feel their way through the dark. A search costs seconds, and a second study costs a worker's day and leaves two accounts. He met this so often that he wanted the trigger kept in words. Models don't search by themselves.

The other side is worse for his trust: to say that a rule, a run or a report is missing after a look in one place. An empty search says something about that place only. Often the thing already stands in the coordinator's own context.

The boot shows most facts by their opening sentence alone. That is enough to know that an entry exists, and not enough to act on it: the limits, the evidence and the open defects stand below. So whoever uses an entry, to decide, to tell him or to brief somebody, prints it whole first.

**Protects against:** the same report written twice. Batch runs that were "not on this disk", though the backup held all 75 of them. A rule "in no skill" that stood in this one.

**His words:**
- `f2136b89-8ebf`, 10-12 15:58: "Are we sure the models were searching before? I don't think so. The trigger to do the research was necessary I believe"
- `0e0f1ebc-3265`, 09-27 05:57: "We have invested into up to date maps, so that we don't need to rediscover things each time."
- `ec18cf9e-e505`, 12-21 01:45, on the runs that were not there: "Gaslighting me?!"
- `f5d30bc5-ddc8`, 12-22 10:47: "Are you sure? … I bet you a dollar this is already in skills."
- `5392b24c-9675`, 12-22 15:43: "You already have reports in index that should cover that."
- `68eb8e88-0329`, 12-22 15:44: "Did you fail to check the index before I pointed it out to you?"
- `7595e95e-eeb3`, 12-22 18:51: "I believe we've analyzed this. Just get that context so that we don't reinvent the wheel here."
- `f51cddc5-5969`, 12-19 10:11: "You are supposed to be searching the index" and "the documents that are being produced are supposed to save us the searching next time"

**Rests on:** him. `P-32` says the same in the record. That an entry is printed whole before it is used is the coordinator's.

### 8. A commit holds what the coordinator wrote, and it is safe only when it is pushed

**Moment:** the coordinator commits.

Others work in the same tree, and a batch gathers its files there. A commit of "everything" takes their half-done work and publishes it before it was tested. So the files are named. And the container can lose its disk, so what isn't pushed can be gone.

**Protects against:** the commit "Boot note: the next check-in" of 10-20. It took a rung's change out of the gather's index and pushed it before the gate.

**His words:**
- `4f8c05e6-ae76`, 10-20 11:52: "You must be committing only named files. Never do minus a or a dot. That's a common mistake."
- `P-116`, now only in the history: "I hope we are committing as we go because I worry that the container will get reset"

**Rests on:** him.

---

## The boot

### 9. After the boot the coordinator can decide with him as it did before

**Moment:** the session starts, or its context was just compacted.

A compaction keeps a summary. It loses the ground that the decisions stand on, and the coordinator doesn't notice what it lost. So the boot brings back what he expects it to have in mind at all times: his decisions with the facts that they rest on, where the work stands, what runs, what waits for him, and how work is given to others.

Its order has reasons. The terms come before the texts that use them. The worker's skill comes before this one, because this one builds on its terms, and a model gives a glossary another meaning when the two come the other way round. The facts come together with the decisions that cite them. The part on sending workers is loaded each time, so that the coordinator doesn't slip into doing the work itself.

What can be looked up when it is needed isn't read whole. The facts were rewritten so that their openings can be read as a short version of the whole: read the openings, and print an entry when it matters. The index is only searched. A copy of a skill from before the compaction may be cut or old, so it doesn't count.

The boot is also the largest single cost of context, about 230K tokens in late December. He wants it smaller, and said that this is for later. Whoever adds a step to it should know that.

**Protects against:** decisions made from a summary. A context that is spent on lists and on files that nobody asked for.

**His words:**
- `bc8fa1ec-f822`, 09-24 06:44: "I'm not okay with you not having the necessary context in mind."
- `12be11b5-9eb3`, 10-22 23:05: "LLM attention derives different meaning for glossary when loaded in reverse order."
- `9ef32d5e-ad53`, 11-02 07:02: "always load delegating so that the coordinator does not forget how to delegate the tasks"
- `4398634f-0793`, 11-16 22:47: "Boot up light with partitions only. You'll search facts and index as needed." ("partitions" is POSITIONS)
- `0335994b-12d3`, 11-16 22:49: "Do you think you have other parts of the skill loaded, that got cut during the compaction …? Reload them properly now."
- `d6c8d9a7-1b08`, 11-17 06:14: "the positions are not grounded. In fact, that they are referring to, which is wrong."
- `6418241e-0df6`, 12-05 13:08: "reading the facts whole means loading the whole fucking opening set" and "Only the subset where the positions are grounded, it gets read in full"
- `935587ac-12f7`, 12-08 06:50: "Why weren't the record.md parts of both skills read immediately after the core of the skills themselves …?"
- `dde175db-f87b`, 12-25 00:21: "I would prefer if we could work with smaller context from boot. But dunno how yet. Problem for later."

**Rests on:** him, nearly step by step. That he may name another form of the boot is from his orders of 10-22 and 11-16.

### 10. He sees the coordinator's picture before he relies on it

**Moment:** the boot after a compaction is done, and he is there.

The few lines after the boot do two things. They bring the coordinator back to the work. And they show him where its picture is wrong, so that he can say so before the first decision. So it is the coordinator's own picture of the goals, of where the work stands and of what comes next, taken from what the record says today. It isn't a copy of the record and no list of past batches. What runs belongs in it.

**Protects against:** a picture put together from the history of the batches, which had the phases wrong (12-15). A check that left out the running batch, so that he had to ask how it could be waiting for his go.

**His words:**
- `32552af8-8310`, 10-28 12:24: "this regrounding from time to time is probably needed for you to get back on track"
- `5a69cad3-1815`, 11-02 07:31: "its purpose of the calibration check is to detect or verify the alignment between the curator and coordinator. And if I see something amiss, I'll act on it."
- `946e23c9-2e59`, 12-08 07:02: "Of course you should mention the running batch in the boot up sequence. That's just common sense."

**Rests on:** him. The list of its six points is the coordinator's.

### 11. The boot note carries what runs and what waits across an emptied context

**Moment:** he asks whether the coordinator can be compacted or cleared.

It tells a session that remembers nothing what is in flight, what to do when that ends, and what he is waiting for. It has one reader and one moment. In between, the context itself holds the state, and it survives a stop of the process. So it is written whole once, just before it is needed, and pushed before the answer, because he compacts on that answer. A few lines go in earlier, each where a part of the skill asks for it, since after a compaction the note is all that is known of the matter: the estimate of a long job at its launch (`delegating.md`), the place of the check-in file before a batch starts (`batch.md`), a rule that no skill holds yet (purpose 4), the question that comes first after he changed the order of the work (purpose 3). The coordinator writes it itself, since only it knows what is in its context, and a clone would save nothing.

It isn't a diary, and no place for a promise or a question. These need a home that lives longer (purpose 3).

**Protects against:** tokens spent on a rewrite at every turn, three times stopped by him. A new session that doesn't know what runs.

**His words:**
- `ef18497d-662d`, 09-27 02:36: "Boot note's only propose is to instruct the post compaction Claude about what's currently in flight."
- `29579e88-a9b8`, 11-24 09:29: "I always ask you whether we can compact before I compact you. That's the point where you need to dump whatever is in the context into persistent layer."
- `3a3081f8-af30`, 11-24 09:34: "remove the compulsion to rewrite boot node too often" and "your context has always survived these restarts of the platform"
- `7117da46-d15f`, 11-24 11:30: "The original sentence about the state is good. … State principles."
- `32ed02e2-3045`, 12-15 16:57: "Only when we go for compaction or clear."

**Rests on:** him, and approved in its words. That no clone writes it rests on the review of 12-24 that he ordered (`631d76d4-0faf`).

### 12. What runs, and what was lost, is looked at before it is said

**Moment:** after an interrupt or a stop, or when he asks what runs.

A worker's silence, a file that exists and the coordinator's own memory don't show whether the worker is done. He sees the state in his app. If the coordinator says something else, it reads to him as a lie. A file is complete if it has the last part that its brief asked for.

**Protects against:** a half-written file of a stopped scout that was reported as whole. A finished job started again.

**His words:**
- `bc5b1a8a-bf82`, 11-09 13:30: "Why do you keep lying to me now? Clearly, the scout … was accidentally stopped by me, because the status is agent stopped. You then tell me that nothing was running"

**Rests on:** him, for the fault. How it is checked is the coordinator's. The new `delegating.md` has the signs of a live run ("Interrupts and process stops"), so here a pointer is enough.

### 13. The session runs on a model that he trusts with it

**Moment:** the boot, and each time the hook raises its alarm.

Three days of October ran on Haiku and nobody saw it. Everything written and decided in them had to be reviewed. A session can't feel which model it runs on. So a program looks at each turn's end, and the coordinator's part is to say it first and to stop until he has decided. This matters more than any wish for silence. Once he says to go on, one line is enough.

**Protects against:** decisions by a small model that look like the coordinator's.

**His words:**
- `92cc2e40-28db`, 10-19 21:15: "This is a disaster. I never intentionally switched to Haiku and I have noticed only now."
- `90c337fd-9b2e`, 10-19 21:43: "mechanically verify that the main coordinator session runs on Opus or Fable tier and raise all hell of it switches to Sonnet or Haiku"
- `69d961ab-8510`, 10-23 00:06, on the cheap check in place of the costly one: "Hell yes."

**Rests on:** him. The alarm's own text says what to do, so most of the old bullet repeats the hook. What the hook's text doesn't say: the alarm goes over the quiet times, a go on holds until the model changes again, and then no more push notifications. These are the coordinator's.

### 14. The transcripts are safe

**Moment:** each boot, and after a restart of the machine.

The transcripts are the only source of his words. The backup fails without a message, so somebody has to look at its log. An old last line right after a restart is normal.

**Protects against:** 18 hours without a backup in November, which a boot didn't notice.

**His words:**
- `7f58cfb9-9942`, 11-03 19:06: "Is the transcript backup restored? It is of utmost importance that this process works."

**Rests on:** him. How to look and how to repair is a fact, and its home is the `cloud-container` skill (`references/hooks.md`, `references/container-loss.md`).

---

## What an entry is

### 15. A reader acts right from the entry alone, and knows when to open the report

**Moment:** an entry is written, or its wording is checked.

The reader is a worker, or a coordinator after a boot. It knows the language and has the skills, and it was not in the talk or the batch. If it can't tell what the entry says without them, the entry is of no use, however true it is.

Several things follow. The opening is there to be found: it says the main claim in the words that somebody would search for, and carries nothing else, since the boot shows only the openings. The body gives what the reader needs to act: the limits, how the thing works, what is still broken, the evidence, and the place of the detail. A pointer carries a few words on what lies behind it, so that the reader can decide not to follow it. A word that only the old talk explains goes to the history.

Clarity may cost length. He accepted that more than once. A size is no goal.

**Protects against:** positions so short that he could not say whether they were his. "(answer 9)". Strings of bare numbers. In November, facts pressed to 600 characters until they had lost what they were for.

**His words:**
- `541bfa56-e676`, 10-22 05:28: "They are overly compressed and they usually require the knowledge of the conversation that produced them to fully comprehend them."
- `b0c6ee31-8255`, 10-22 04:53: "Does the agent that reads this know what that means? If not, then just strike that parentheses."
- `78987e80-dd90`, 10-22 05:49: "we should keep those short descriptions of what those rows are in order to facilitate readers' decision to follow the link or not"
- `76bc90a7-63f8`, 10-22 05:51, on the history: "there, pure references are perfectly fine"
- `5a89c027-142a`, 10-22 08:19: "that's just the cost we are willing to pay for Clarity"
- `41d5414f-5012`, 11-24 13:41: "The point here is not to take long entries and strip them of all necessary information. It's the opposite." and "Facts can be larger than 600."
- `bccefaef-e138`, 10-13 10:14: "this compression keeps enough information for most decisions and that you would know to follow the breadcrumbs to the source original source when needed"

**Rests on:** him. The exact shape (one sentence as the opening, no limit or number in it, the order of the body's parts) comes from the pilot of 12-04, which he had left to the coordinator with Fable as judge (`34c0ea93-d565`).

### 16. A sentence stays because somebody would act otherwise without it

**Moment:** each sentence of an entry is weighed, and whole entries too.

This is the one test. It keeps a sentence that changes what a worker does, or without which another would be misread, or that is the evidence. It takes out what a row, a test, a decision or another entry holds already, and puts a pointer there. It takes out what only the work itself needed, since the report keeps that. A sentence that changes nothing goes, and that is no loss: the history has it.

The test cuts both ways. It isn't a reason to shorten. And before a claim goes, one looks who relies on it. If a skill, a test or PLAN cites it, it changes something for somebody.

**Protects against:** a record that grows by some 14 KB with each batch. On the other side, cuts that a later worker pays for.

**His words:**
- `04bc8f90-0936`, 12-03 23:26: "you can also remove unnecessary claims/entries from the records if they change nothing for the coordinator and workers"
- `41d5414f-5012`, 11-24 13:41: "We are not supposed to be cutting for cutting." and "if the sources for growth are like duplication and restatement of the same things between facts, that must go"
- `bea83b07-20f1`, 11-30 21:06: "if it's restating the content of the row in full, then it needs to go out" and, on the short openings, "we cannot start losing meaning"
- `5e57259e-7cc0`, 10-13 16:16: "the important part was making things actionable"

**Rests on:** him. The six numbered questions are the coordinator's working-out of it. Other texts cite two of them by number (facts, section 9).

### 17. An entry claims no more than its evidence shows

**Moment:** a finding becomes an entry, and when an old entry is judged.

A worker builds on the entry without opening the report. If the entry leaves out that the thing was seen only under walk, or only for one form of call, the worker concludes more than anybody has seen. So the entry says what kind of evidence it has. That something runs is shown only by a run. When a behaviour has changed, every entry that states it is wrong from then on, also those that nobody linked.

If the evidence doesn't hold what the entry says, or can't be found, the entry is not left as it was and not deleted: the narrow question is settled first. Good prose doesn't make up for a claim without support.

One case has a decision of his behind it. A gain that was measured on a build that gives a named library function a treatment of its own is no design (P-190). The entry must say so, or somebody proposes that build again.

**Protects against:** in December a review took up such a build and recommended it, and he had to refuse it.

**His words:**
- `c029e74d-1739`, 10-28 07:26: "It is of utmost importance for these to be factually correct so that you can apply correct chain of thought reasoning"
- P-190: "Neither the checker, the code generator, the class loader nor the library gives a named function a speed … that other code cannot get by the same general rule."

**Rests on:** him, for the correctness and P-190. The kinds of evidence, the six checks and the four dispositions come from a review of October by another model, which he passed on for use (`541bfa56-e676`: "I want you to apply those here").

### 18. An entry has one subject

**Moment:** a new claim is to be added somewhere, or an entry has grown.

An entry is found by its opening and changed when its fact changes. If it holds two subjects, the second is never found and grows old unseen. So a claim goes where somebody would look for it, and gets an entry of its own if there is no such place. When an entry is split, everybody who cited it must learn which half they meant. Things that belong together are merged, too. What several entries show together is said once, in the entry that owns the subject, so that workers don't work it out again. That holds only for a conclusion that somebody has checked.

**Protects against:** entries with four and more claims, which made clear openings impossible in November.

**His words:**
- `c3372759-b594`, 11-30 20:40, on rows: "Each bug should have its own row. You need to update all the references to it as well"
- `bea83b07-20f1`, 11-30 21:06: "We must find the right home for each entry. We should group them by topics and keep related things together." and "Not only splitting, also merging."

**Rests on:** him.

### 19. A position is the smallest text from which somebody decides as he would

**Moment:** an entry of POSITIONS is written or rewritten.

It says what he decided and why, where it holds, and what it asks of the work. Somebody who has the skills and wasn't there must decide right by it. Its reason is the ground of this case, such as a passage of the specification, the library's code or a measurement. A rule that holds for every decision, such as the team's later word (P-26), explains none of them. The entry is written in the record's plain words. It may point to a fact that it rests on.

**Protects against:** a worker that applies a position where he never meant it. The same general rule as the reason of one entry after the other.

**His words:**
- `c029e74d-1739`, 10-28 07:26: "It is to capture factually correct statements in a minimal form" and "the positions and skills should be encoded as a minimal delta" and "You are building culture. You are encoding in positions, in skills, how we work here if you do not ask me for each and every micro decision."
- `aa13d2c4-8356`, 10-29 06:56: "If every position cites P26 as its reason, then it is missing a point."
- `ef342cc7-ac92`, 10-22 16:56: "Positions do refer to facts."

**Rests on:** him, with two sentences approved word for word.

### 20. A choice that he hasn't seen stays visible as somebody else's

**Moment:** a worker landed a choice of its own, and the record takes it up.

Such a choice is a fact about the tree, not a decision of his. A few words in the entry say whose it is, and a pointer says where it is explained. The next worker then knows that it may be reopened. If it is his to decide, the question stands in the review queue. When he decides, those words go, and the entry names the position that it now builds.

**Protects against:** defaults that turn into his decisions because nobody marked them. The audit of all positions in October asked of each one whether it was his or an agent's default that readers had taken for his word.

**Rests on:** the coordinator's proposal of 10-22, which he approved in its words (`d182959d-df6a`, 22:19: "Skill wording changes fully agreed and approved."). The exact form of the few words is of 12-04 and 12-24.

---

## Keeping it up

### 21. Whoever keeps the record owns the final words, and checks them at the source

**Moment:** a worker has finished, and its findings are to become entries.

The worker knows what it saw and writes that down as a draft. It shouldn't spend its effort on the form. Somebody who sees the whole record then makes it an entry, sets it against the report that it comes from, and looks which other entries it touches. This is done before anybody reads FACTS to act on it: before the next batch, before the next boot. For a batch, a role of the workflow does it. For a single worker outside a batch, it is the coordinator's step.

**Protects against:** drafts that stay in the record as they came. Two entries that disagree after a landing.

**His words:**
- `c3fb8bcd-ce73`, 10-13 11:40: "It's the coordinator's job to consolidate such records when, when worker finishes, for example." and "The usage by workers must stay there"
- `04810d95-7af0`, 10-13 09:16: "it is the coordinator's job to then rewrite such a record to match the structure"
- `d246d8f0-844f`, 10-13 17:04: "now we are doing a full garbage collection, but then like we will be doing only an incremental one"
- `c9c874ee-488b`, 09-27 05:52: "consolidation of facts skills happen before starts of batches, as workers read these and pay the cost"

**Rests on:** him. The steps of the pass are the coordinator's. The batch's role file has its own newer text of them.

### 22. A process that worked is run again as it is, and put right where it fails

**Moment:** entries need to be rewritten, corrected or traced, and the coordinator starts to think out a way.

The ways were found by trial over months and then put into workflows, so that nobody has to find them again. So the coordinator picks the one that fits the job, gives it what its README asks for, and adds no rules of its own. If one doesn't do its job, the question is why: its runs and post-mortems tell. The correction is shown to work on a small piece, then run over the whole record, and then every later landing runs exactly what was shown to work.

**Protects against:** a new way for an old job, made up from nothing, that repeats old mistakes. A process that was corrected for one landing only.

**His words:**
- `b4bc5d41-b37a`, 12-01 07:25: "We already have workflows that were supposed to do this job, but they are failing. So we need to analyze why they are failing and how to correct it. We need to prove it in the pilot. Then we need to run a batch to consolidate the whole record and make sure that the very same things are running on each incremental update."
- `5a89c027-142a`, 10-22 08:19: "The process needs to be encoded in the skill so that we can reapply it for the consolidations in the future if necessary."
- `32552af8-8310`, 10-28 12:24: "We forgot to describe them correctly. For which purpose?"
- `6f32be0f-fa80.2`, 10-22 05:31: "we have a process for giving tasks to writer. You should not be doing these rewrites yourself."

**Rests on:** him.

### 23. A large rewrite is tried small, seen by him, and tested by what readers decide

**Moment:** many entries are to be rewritten.

He looks at a few entries, old beside new, because only he can say whether the form is right. Three or four are enough. The others can be checked without him, and he wants it so. What is tested is the thing that matters: do fresh workers decide as well from the new text as from the old? If the new text made them lose something, it is mended before it goes in. The test stays small and uses what is at hand.

While pieces run side by side, a claim that moves from one to the other may stand twice for a while. It must never stand nowhere.

**Protects against:** a whole record rewritten in a form that he then rejects. A shorter text that nobody noticed was poorer. A test that costs more than the rewrite.

**His words:**
- `bccefaef-e138`, 10-13 10:14: "if we lose some of the critical functionality then we must try to find some middle ground so how would you test that scenario automatically without me"
- `af84504c-ff53`, 10-13 10:20: "This is a limited trial on the same uh, records …? Like, not that we are wasting too much time uh, designing some elaborate evaluation"
- `1d8e3b65-8762`, 10-28 21:12: "I think a pilot should be 3-4 entries, not 9."
- `daa588c7-4cd3`, 11-03 06:20, on the landing workflow, which runs without a pilot: "you should let those workers commit directly, and your review should be just looking at their commit"

**Rests on:** him. The number of readers and the way in which a lost point is traced to the new text are from the re-sort's pilot of 12-04, and the coordinator's.

### 24. The index stays something that one can search

**Moment:** a study leaves its files.

One finds a report by its line. So a line says what the note answers and what it found, in the words that somebody would search for. A study has one line, for its result. The files that it was made from lie in a folder beside it, without a line. If the check complains about such files, they are moved. The check is not taught to look away.

**Protects against:** 25 lines for the chunks of one run. Nine lines that sent a searcher the wrong way, and 42 that stopped in the middle of a sentence (the study of 12-23).

**His words:**
- `21c64df0-c753`, 10-21 21:25: "so that we do not clog the index with a lot of small archaeology findings"
- `501c3fea-bc3d`, 10-22 23:45: "When we discussed this last time the fix was to git mv the files into the evidence folder!"
- `f51cddc5-5969`, 12-19 10:11: "the size of the results is now a problem of its own"

**Rests on:** him. What a line says is the coordinator's, of 12-23.

### 25. The gap ledger is corrected from what is found, by hands that can hold their part

**Moment:** rows are to be corrected or shortened.

A script first finds the rows that may be out of date, so that nobody reads all of them. Then somebody reads each one before it is changed. A rewrite is shared among small workers, since no worker can hold the whole ledger. Doubles are looked for before that, because they tell which rows become one.

**His words:** none in a message that the sources name. `P-133`, now only in the history, held it as his decision: "split among many small workers, each with a slice of rows it can hold in context, never one worker over the whole ledger".

**Rests on:** him, through P-133. The three scripts are named since 12-24 by the coordinator. The rule to ask him before the rows are regrouped or views are derived anew comes from 09-27, when he had given no go for a proposal yet. On 11-30 he himself asked for a pass of sorting over the ledger (`bea83b07-20f1`). So it is old, and the wish behind it is only that he sees such a large change first.

---

## Approved word for word

The curator approved these sentences on his page of drafts or in chat. The writer keeps their meaning. All stand in the text today, unless said otherwise.

- **Purpose 11.** `764f211a-55fd`, 11-24 11:33, "Yes, to the second simple form": "The boot note carries the state across a compaction. Rewrite it whole when the curator asks if you can be compacted, and push it before you answer." The text of today adds the `/clear`, "only", and the sentences after it. These came on 12-16 by the skill writer, after his `32ed02e2-3045`.
- **Purpose 11, what the note holds.** `7117da46-d15f`, 11-24 11:30, "The original sentence about the state is good": "The boot note, the one home of state: what runs, with each run's ID and estimate; what to do when it ends; a question waiting on the curator; the session's model; the one next process stop; the armed check-ins, by name; and the URLs of live pages. During a batch, the run's ID and the check-ins' IDs are in the check-in file that the boot note names". In place of "a question waiting on the curator", draft 72 (`82f83110-ef58`, 10:02): "the ask put to the curator and not yet answered, or else the next question, by its review-queue number". The clause on a deferred ask is of 12-18.
- **Purposes 1 and 3.** Drafts 70 to 76, `82f83110-ef58`, 11-24 10:02, "approved as drafted": "Keep one home for each thing, and point to it from elsewhere. A question's home is its review-queue item." Draft 135, `72265392-7f9d`, 12-07 22:24, "I have approved ALL drafted changes": "Open the item when you put the question, and give its number, not its text, in every other file. A question that has no item is lost when the boot note changes." And: "When the curator decides the order of the work or its next target, rewrite PLAN's phases to it. Do it, or have a worker do it, before the planner plans another batch. The batches follow the phases, not a note beside them." And on `PLAN-history.md`: "under a heading for the change that moved them".
- **Purpose 3.** Draft 202, `a95290b3-7435`, 12-22 13:43: "compare the boot note's next question with the question that now comes first".
- **Purpose 4.** The sentences "Remove a line only when its point is addressed, with the evidence checked. You may move a question to the review queue." follow his two messages of 11-24, but he didn't approve the words themselves. Draft 32 on the held list (`761870a5-4a17`, 11-07, "Read all. LGTM") was approved, and its words were replaced on 12-18.
- **Purposes 19 and 20.** `d182959d-df6a`, 10-22 22:19, "Skill wording changes fully agreed and approved": "It may point to a fact that it rests on, in the sentence that needs it. `P-48+` finds every fact that points to it." And: "POSITIONS holds only the curator's decisions. A choice that a worker made and landed without the curator's word is a fact about the tree." What follows there today is of 12-04.
- **Purposes 20 and 22.** Draft 214 (his comment of 12-24, 07:29, "You can land all proposed changes. These LGTM."): "If the choice is the curator's to decide, its review-queue item names that entry." And: "Decide the open questions of the runs as any decision: only one that is the curator's goes in the review queue."
- **Purpose 19.** The rule on the smallest text was accepted by him early in November in another wording: "A POSITIONS entry holds the curator's meaning, not the curator's voice, factually correct. It is the smallest text from which a fresh worker or coordinator, with the skills loaded, decides right." Its first sentence was reworded on 11-02 after a cold read.

**Landed on 12-18 on a general go, not on their words** (`fc5993e5-faf2`, 01:38: "If the skill rewrite needs my approval on coordinator changes, just go with the defaults and let me know which changes should I review"): the held list's scope and its two kinds of points, the bullet on a rule that binds at once, the principle candidates, the calibration check's points, the items for PLAN's new phases.

All changes to the held list and the review queue, and any rewrite of `SKILL.md` or of a whole part, wait for his yes to the exact words. For this one rewriting he gave the yes in advance, on 12-25 at 01:05 (`5c26b273-57d3`): the new texts go in once their readers have passed them, and he reads them on a page afterwards. So nothing here has to stand word for word. The meaning of what he approved stays whole.

---

## What a strong model does without being told

- It reads a file in pages if it is too large, prints each further part when a script says that there is one, and gives a list in plain words.
- It checks an entry against its source when it is told what the source is for.
- It commits a file together with the file that belongs to it.
- It uses a tool by its own header or `--help`. The header of `record.py` and the READMEs of the workflows are good, so the skill needs only their paths and what each is for.
- "Do what it says" about a script's output, "read the new last line", "to the last".

What it doesn't do by itself, by what happened here: search before it states or measures; say "I looked in one place only"; quote him with what he answered; stop rewriting the boot note; mark its own proposal as its own; correct every place and not only the one that was named.

## Sentences that only name one case of a purpose

- Purpose 1: tools, hooks and workflows as examples of the revival's process; no PLAN phase, no review-queue item, no "Built." in an entry; a branch's or a question's text in a second file.
- Purpose 7: which query prints what (a fact), and the list of six occasions for a search. The occasions are the moments, so some of them are worth keeping: before a brief, before a measurement, before an ask, before "it is missing".
- Purpose 9: "List no directory, and bound every command's output" is one case of a boot that takes no more context than it needs.
- Purpose 15: "answer 9", a term that the reader lacks, a bare list of numbers, a row's status word.
- Purpose 16: a line number, a list of sites, a timing, a date, a batch, a correction, the earlier values of a count.
- Purpose 17: walk against the compiled path, a dotted method call against a top-level call, the range of values. These are the cases that go wrong in this project, so a writer of entries is helped by them.
- Purpose 24: no folder's name into the list of `check-index.sh`.

## What belongs somewhere else

- **The pass inside a batch:** `explorations/coordinator/batch-roles/record.md` has it whole and newer. The skill needs it for a worker outside a batch, and because the landing workflow's roles read "The pass" here.
- **The numbered steps after a chunk, the claims that cross chunks, `plan.md`, `findings.md`, `concepts.md`:** the README of the clarity workflow.
- **What the orientation workflow's two modes do, and its budget:** its README.
- **How to read the backup's log and mend it:** `cloud-container`, `references/hooks.md`.
- **What the alarm asks for:** the text of the hook itself.
- **The three scripts for the ledger:** their own headers. The skill needs one line that they exist and what for.
- **How a worker reads and edits the record:** `fortress-repo`, `references/records.md`.

## Where the texts pull apart, or are out of date

1. **P-32 against the boot.** P-32 says today that "`INDEX.md` is read whole at the coordinator's boot, at the start of each session and after each compaction". The skill says never to read it whole. His later words are with the skill: 11-16 (`4398634f-0793`) and 12-19 (`f51cddc5-5969`, "Index is no longer read in full by coordinator"). The entry needs the correction, not the skill.
2. **Two texts say where the work stands.** The boot note is called "the one home of state", and PLAN's first section "says where the work stands". The cut that fits his words: PLAN has the state of the work and of the phases, the boot note has what runs and what waits now.
3. **"The pass" exists twice,** here and in the batch's role file, in different words and with a different number of steps. And there is a third, longer shape of an entry in `record-clarity/resort.md`, which says that it wins over this part where they differ.
4. **Numbers that others cite.** `resort.md` cites "question 5" for a pointer that an entry keeps, which is nearest to question 1 today. `routing.md` and `sort.md` cite question 2, and that is right today. If the writer drops the numbers of the six questions, the landing has to change those lines.
5. **"Four Workflow scripts"** leaves out three that exist: `ledger-clarity/` and `ledger-pass/` for rows, which the new `delegating.md` names, and `plan-consolidate/` for PLAN.
6. **The size of a chunk.** This part says 20 to 32 entries, the clarity workflow's README about ten, twelve chunks for the re-sort. The READMEs of the clarity and the mining workflow also say that a run has at most two agents at once. Today it has eight (`delegating.md`).
7. **"Run no Fable review of the entries."** It rests on his remark of 10-14 (`054103be-307f`), which was about the consolidation of that time. On 12-03 he had Fable judge the pilot of the next one: "Use Fable to judge the pilot results" (`34c0ea93-d565`). What holds of both: Fable doesn't review entry by entry, and may judge the form of a pilot.
8. **"Read the harness's notice"** to learn whether a worker runs. After a `/clear` the notice may not list a workflow that still runs (the new `delegating.md`, "Interrupts and process stops"). And an interrupt no longer ends the workers in the background.
9. **The UTC time of a message** as the pointer on the held list. He wants a pointer with which the talk is found again (`b734ea38-9e79`: "put a pointer to the transcript so that you can retrieve it"). Since 12-24 each message has an ID that `workbench.py` prints in its place, and it names one message where a minute can hold several. No text asks for the ID on the held list yet.
10. **At once, and not now.** POSITIONS and live texts are changed in the same turn, but from a batch's gather to its push nobody changes the main tree. The freeze wins. In the meantime the change waits in the coordinator's context. That is safe, since a compaction waits for the batch's push too (`batch.md`, 16), and a stop of the process doesn't empty the context. It goes in in the first turn after the push.
11. **Two hooks that the skill doesn't name:** `curator-words-reminder.sh` (purpose 5), and the boot check inside `model-check.sh`, which starts with `BOOT CHECK` and sends a session that skipped its boot back to it. He asked for the second on 10-25 (`270e6c94-515a`).
12. **Models' names.** `record.md` says that the record names models on purpose, and `fortress-repo`'s `committing.md` allows the tier's name only, never the identifier. Both hold if "names" means the tier. His word on it was that nothing here needs to be censored (`c0e5f85d-da05`, 09-20). The task of this rewrite says that nothing of anybody's health, home or family goes into the public repository. No skill says that, though the held list and the histories take his words from the talk.
13. **Where the phases' states stand.** The calibration check takes them "from PLAN's first section". In PLAN they stand in the third, "The phases". So a boot that reads only the first section, as it says, doesn't have them in one place.
