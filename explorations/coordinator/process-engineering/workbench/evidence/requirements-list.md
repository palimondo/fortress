<!-- The requirements of the process engineering workbench, the substrate on which the revival's studies of its own work are to run: who uses it and for what, the curator's ideas of 2026-12-24 with their words and times, twenty case studies (earlier studies, the two that wait, questions and an idea of that morning), the requirements that follow, W-1 to W-34 without W-29 and W-32, sorted by when each must hold, with a test for each, what it is not to do, what the prototype has shown, and what was decided on Fable's review (evidence/fable-review.md). DESIGN.md beside it answers them; STUDIES.md lists every earlier study. -->

# The workbench: the older list of requirements

**This list is older than `../REQUIREMENTS.md`, and that text overrules it.** It is the numbered list for the builders as it stood on 24 December, 10:15 UTC, before the curator's corrections of the same day. Where it speaks of marks, of rows for each answer and call, or of a study's marks on `main`, it no longer holds. It stays for its case studies and for the sources of the points.

**Process engineering** is the work of improving how the revival works. **The workbench** is what that work is done on. **A study** is one job on it: a post-mortem, a count of what something costs, a search for how a practice came about. **A mark** is one thing that a study found, tied to the place where it stands. Times are UTC on 2026-12-24 unless a date is given. The curator directs the project; the coordinator is the session that talks to them.

## 1. What it is for

Each study so far took what it needed out of the raw session transcripts with scripts of its own. The tree holds 59 scripts that read transcripts, and at least six of them write the same conversation as text. No skill names them. One has silently missed most of the curator's messages since 15 December. One note's scripts are lost with its worker's transcript, and four others' had to be recovered from theirs. The workbench ends that: a study starts from prepared material, and leaves something that the next one can build on.

- **A study's lead** wants the material of a period at once, facts about any moment without a script, and a way to give readers a share and get back results that can be checked.
- **A reader,** a worker with one share, wants a text that it can read whole, places that it can name exactly, and no hint of what others found.
- **The coordinator** wants to answer a question about its own work in one call, and to find when, where and in which words something was agreed.
- **A later session,** after a compaction or in a new container, wants the same without knowing what the earlier one did.
- **The curator** reads on a phone, often by ear. They want a result that they can check against the conversation, and to steer a study without reading its data.

## 2. The curator's ideas

### Decided

- **No new script for the text; the script belongs to the skill.** "I believe we already have scripts for this" (08:52). "They need to go to skills, as a script part of the skill" (08:53). → W-15.
- **The conversation is kept as clean input,** "alongside the transcripts … not in the main repo" (09:03), and "is public, same as our transcripts" (09:08). → W-16, W-17.
- **It is split where context was lost, not by days.** "The work split or a compaction as loss of context is relevant" (09:06). → W-6.
- **Provenance:** "something like a timestamp that allows you to reach it almost immediately" (09:06). → W-5.
- **The work between two messages is a signal,** kept in compressed form: how many calls, and what they were for (09:06). One line for each call or one for the stretch, they left open. → W-7.
- **No caveat that is obvious** in the files (09:12).
- **What was measured is stored, the rest is computed.** The tokens spent "at this moment is a single call to a script". Of a compaction's summary only its identifier stays (09:27). → W-8, W-9.
- **Both waiting studies wait for this:** "both of these workflows need to wait until we design this part" (09:21). They are thorough and systematic (08:39) and run many workers side by side (08:47), each with the model and effort that fit its job (08:51). → W-13, W-21.
- **What was read belongs to the record of the work.** The annotations "should carry the metadata of read files so that we know that, yes, at this point you had the right record in hand and you didn't apply something from that is in it", or that "this was the state of the repository and you didn't have this information yet", or that "it was in theory reachable through index, but you forgot to search the index" (09:36). It must be "either buildable, computable by script, or kept pre-computed". → W-33.
- **It is checked against the earlier studies:** "those studies had requirements and we should check our design against those" (09:22).
- **It has a name and a home:** "Let's give it a good name and home for what we are doing" (09:28).
- **It is designed as a system:** "this should all be concentrated as case studies for this substrate that we are building", then reviewed. "We are designing a system here, right? So let's do it properly" (09:30).
- **No mistake now that closes a route later:** "I just don't want to make a mistake now that will prevent this route in the future. And I want to build on top of the skills that you have" (09:21). → the third group of section 4.

### Thought aloud, not decided

- **Lenses:** results "that can be layered on top of the transcript", and "a higher level hierarchy of annotations": which topic a stretch is about, "what are the connections between them", so that one can "quickly find all the relevant references without searching … using keywords, like an index" (09:21). → W-11, W-12, W-26, W-27.
- **Files first, perhaps a database later.** "I don't know whether it's worth the effort" (09:21). Files leave it open.
- **Memory:** "some kind of hierarchical memory, a compressed layer on top of sessions, episodic memory … Associative memory" (09:25). It joins an older wish: "just the nugget of the information needed to move your headspace into the right context", and a mechanism for "organizing the outstanding work, weighing the trade-offs and dependencies" (06:50). → W-26 to W-28, W-30, case 8.
- **A tool or ad hoc scripts** for looking things up, and "how would we evaluate that?" (06:50). The 59 scripts answer the first half. → W-21.
- **Clean eyes first:** how a model would organize such information "on its own before we bias it towards our existing system" (06:58). → W-13, W-22.
- **Pilots** on "critical points where we know there were known failures or where known decisions I took" (09:21, a question). → W-21.
- **A second session,** one that prototypes beside one that lands. Each writes to a branch of its own; open is "keeping the searches cleanly split", or pulling the two together from time to time (07:04). → W-31.

## 3. The case studies

For each: the question, what it needs, how one sees that the workbench serves it. `STUDIES.md` has all earlier studies with what went wrong in each.

### Studies that were done

1. **Why are loaded rules not followed?** (16 November, `postmortem-2026-11-16-light-boot/`.) Which documents were in context at the first act of each kind of work after a compaction; corrections by model. *Proof:* its 33 of 192 cases again.
2. **What feeds a "wall of text spiral"?** (23 December, `process-engineering/text-spirals-2026-12-23/`.) Which text each of 1,001 points answers, when a message was sent and when it was read. *Proof:* one day's points, stored and counted again.
3. **Where do a batch's tokens go?** (October, `process-engineering/labor.md` and its three sisters.) The workers' calls and tokens, by role and kind of work. *Proof:* the 7.72M of batch 8.
4. **Where does a batch's time go, and what may run side by side?** (23 December, `reviews/workflow-redesign-2026-12-23/`.) Journals, logs and commits on one time line, and the curator's words at each turning point. Which run belongs to which batch was partly found by hand. Their aim: "so that we don't have to go archeology next time" (12-23 03:44).
5. **Do the record and the plan still say what the curator said?** (18 December, the week review.) A week's conversation whole, and the record as it stood at a moment.
6. **Is this entry the curator's decision or an agent's default?** (October, `positions-audit/`.) From an entry to the messages that it rests on, and to the text that each one answered. *Proof:* the trail of one entry.
7. **How was a design lost?** (9 November, `postmortem-2026-11-09-numerals/`.) A stretch with everything in order: messages, briefs, files written. Two attempts failed, because the readers got the coordinator's paraphrase in place of the words.
8. **What is open since a given day?** (23 December, `process-engineering/conversation-inventory-2026-12-23/`.) 663 points and 45 topics, checked against the repository: the first topic layer that was made. It names minutes, so another study cannot join its own finds to it. *Proof:* its topics hang on the workbench's places.
9. **Why did the record grow again?** (24 November.) File sizes over time from git, beside the batches; which agent wrote what.
10. **Do the coordinator's copies save context?** (24 December, `reviews/copy-practice-2026-12-24.md`.) Took a worker 14 minutes and a script. *Proof:* its main numbers from a few lines each.

### Studies that wait

11. **The failure study.** Every correction since 8 September, the state at the moment of the mistake, the good cases beside it, sorted by readers who see no date, model or explanation. If a reader proves weak, its part is read again and the rest stands.
12. **Understudy.** How the curator questions and weighs, tested on stretches that no reader has seen. Whole contexts kept back, and the state just before a message without what follows.

### Questions of this morning

13. **"What did the skeptic do … for another hour and half?"** (06:34.) A worker's work by kind and time, and what it changed.
14. **"How come we are already at 459k?"** (08:34.) The context's growth by turn and by what fed it. Took one more script.
15. **How did we name a batch's run, when was it agreed, why did it slip?** (06:34.) The answer stood in the transcripts alone, and the curator first remembered the wrong batch, so a search by words starts in the wrong place.
16. **What was tried before for a memory of the project?** (06:58.) More than twenty efforts, found by many searches.
17. **Do mistakes grow with a full context?** No answer today.
18. **Does more reasoning effort buy anything here?** (08:51.) No answer: nearly all Opus workers ran at one level.
19. **Did it know, could it have known?** (09:36.) `=` between numbers was put to the curator as open on 23 December, 19:07, hours after it had landed. Had the coordinator the decision in its context, would a list have led to it, or did it stand nowhere yet? The failure study asks this of each of its cases. *Proof:* the questions of `QUESTIONS.md` that say where the answer stood come out the same, by script.

### An idea for later

20. **Older conversation, brought to the question at hand.** The curator: "building this topic map", with "a cheap worker" that classifies "using consistent vocabulary"; then a cheap model holds the older stretches against "the relevant part of the current conversation" and throws out "irrelevant mentions"; a copy of the coordinator reasons from the richer context and comes back "with a compressed message". "A crazy idea to try later" (09:49). *Proof:* the 28 questions of `QUESTIONS.md`. → W-34.

## 4. The requirements

### From the first day: hard to change later, or needed by the first two studies

- **W-1 A place and a context each have one name that never changes,** however the transcript grows, is cut, restored, resumed or copied, and also if messages missed earlier are found. *Cases 1, 2, 8, 11: each had numbering of its own.* Test: the live files, the backup and a transcript grown in steps give the same names.
- **W-2 The words of both sides stand whole and unchanged,** the curator's with the time of sending, the time of reading, and how they came: typed, sent during a turn, a comment on a page. *2, 6, 7, 12.* Test: the quotes of earlier studies are found word for word.
- **W-3 Nobody else's words pass as the curator's:** notices, summaries, other sessions, prompts of headless sessions and of tests. Which sessions count as coordinating can be looked up. *2, 6.* Test: a day read by hand.
- **W-4 Nothing is missing in silence,** and the order is that of time. Every coordinating session since the first container, across clears, restarts and copies kept aside; what was not read, or left out, is counted where a reader sees it. *All.* Test: an independent count of messages; the fault of 15 December, put in on purpose, is reported.
- **W-5 One step leads from any place to its raw records,** in the live transcript and in the backup. Test: twenty places at random.
- **W-6 The unit is a context,** from a start, a clear or a compaction to the next; it says how it began and ended. So a reader sees the whole of one, and never a mix of two. *11, 12.*
- **W-7 The work between two messages is visible:** how much, of which kind, how long, in the words that described it then, without its output. *7, 11.* Test: a fresh reader tells what was done in a stretch.
- **W-8 What was measured is kept as measured,** for each request to the model, each call and each worker: times, tool, model, effort, tokens read and written, size of the result, failure. No derived number is stored. *3, 10, 14, 18.* Test: case 10.
- **W-33 For a piece of knowledge and a moment, a script says how near it was:** it did not exist yet; it stood only in the conversation; it stood in a file; a list or a query would have led to it; it was in the context, since when, and whole or cut; it had been there and went with a compaction. *1, 5, 6, 11, 16, 19.* Test: case 19; and the 25 cases of case 1 in which `delegating.md` was or wasn't in context.
- **W-9 The state at any moment, and the sum between two, take one call and seconds.** *10, 14, 17.* Test: the 74 messages that quote the usage panel.
- **W-10 One can go from a message to the worker that it started, and back.** *3, 7, 13.*
- **W-11 A study's marks stand apart from the text and from other studies' marks,** say which run, model and effort made them and when, and are kept like a source, since a second reading never gives the same. One study's marks can go without a change elsewhere. *8, 11.*
- **W-12 A mark can name what a study needs to name:** a place, a part of a message, a stretch, a call, a worker, a commit, an entry of the record, another mark, and a relation between two of them, such as "answers" or "reverses". *2, 6, 8.* Test: cases 2 and 8 stored without loss.
- **W-13 A reader can be kept blind:** what the script writes for it shows no model, effort, date, size of the context, later message or other reader's mark. Time stands only as the time since the context opened. The words can still name a date or a model, and the script warns of such places. *11, 12.* Test: search a share for what was to be hidden.
- **W-14 A finished part never changes, and a second run gives the same.** What a second run would not give again is a mark, not a part of the base.
- **W-15 A study finds it before it writes a script of its own, and works with it by the means that an agent has anyway:** plain search, reading, a few calls. *Ideas of 08:53 and 09:21.* Tests: a fresh worker gets a new question about the conversation and no word of the workbench, and uses it; the questions 13 to 16 are each answered in a few calls.
- **W-16 It keeps pace by itself:** current to the last finished turn with nobody's act, and a fault in it neither stops nor slows the transcripts' backup. Test: break it on purpose.
- **W-17 It holds nothing that the backup leaves out.** A study's report carries short quotes only, and nothing of the curator's health, home or other people.

### Soon: the next studies need it

- **W-18 Workers' work in the same terms:** what a worker did, by kind and time, what each step cost, and its brief. *3, 7, 13.*
- **W-19 The project as it stood at a moment:** which text a skill, the record or the plan had when it was read. *1, 5, 6.*
- **W-20 Batch runs, their stages and the commits on the conversation's time line,** with the batch and the agent that each belongs to. The tie of a run to its batch is needed from the first day. *4, 9, 11.*
- **W-21 A method can be tried where the answer is known.** Known cases, kept from the readers, so that methods, models and efforts are compared by what each finds and misses before a long run. *11, 12, 18.*
- **W-22 The practice travels with the data:** how a reader is briefed, that it gets the words and no paraphrase, how a mark is checked against them, how sorting is kept blind, what a study leaves behind. *1, 7, 11.* Test: the third study starts from it without asking the first two.
- **W-23 The prepared material can be had without the raw transcripts,** which are 9 GB. *A new container, a second session.*
- **W-24 The curator can check a report's claim against the stretch that it rests on, on the phone.**
- **W-25 Several studies run at once** without waiting for or overwriting each other.

### To stay possible: not built now, but no choice may close it

- **W-26 Further layers:** episodes, topics and the connections between them, made by models, corrected, made again.
- **W-27 Finding by subject:** all places about a thing without knowing the words that were used. *15, 16.* Test: the 28 questions of `reviews/project-memory-2026-12-24/QUESTIONS.md`; in 25 the answer, or all its pieces, stood somewhere when it was asked.
- **W-28 What is related shows itself** when a message comes, without anybody deciding to search. *1: a rule that asks for an act has not brought it about.*
- **W-30 Every higher level names the messages that it rests on,** so that it can be checked and made again from them.
- **W-31 More than one coordinating session,** searched together, each find naming its session.
- **W-34 Older conversation is found by a term and handed on short.** A mark carries a term from a fixed vocabulary, whose list has an owner and versions. A script finds the stretches of a term and prints them. The conversation that still goes on is reached in the same form as a finished one. *20.*

W-29 (a start that goes from one page down to the messages) belongs to the work on the memory. W-32 (another store) is dropped: any store can be filled from the files.

## 5. What it is not to do

- **It is no second record.** Decisions stay in POSITIONS and facts in FACTS. The workbench shows where they come from.
- **It watches nothing live.** Whether a worker is stuck or a batch still runs is another tool's question.
- **It judges nothing.** What was a mistake, or a topic, is a mark, never part of the base.
- **No model writes into the base.** What a script can take from the transcript, a script takes.
- **It changes nothing in the transcripts.**

**Constraints:** the repository and its branches are public. One machine with four processors is shared with the batches, so the workbench reads and counts, and its regular step ends in seconds. One full reading of the conversation by a model writes about 5M tokens.

## 6. What the prototype has shown

A worker built the base from all sessions (`wip/transcript-tool`, its findings of 09:20 to 09:28):

- Every message and every block of work can take its name from the raw record's own identifier, the same in the live file and the backup (W-1, W-5). Line numbers cannot serve.
- 252 contexts, 34,100 blocks, 21 MB. A pass takes about a second, the first run 12. A transcript grown in 25 steps changed no finished context (W-14).
- On a day with 987 calls, one line for each stretch of work took 69K characters, one for each call 81K. Both keep every description (W-7).
- Workers' transcripts fit the same form: about 46 MB for 5,643 files without their briefs. The launching call is known for all but headless sessions (W-10, W-18).
- The failure study's scripts match 74 quoted usage panels with a median difference of 0 (W-9).
- In the live session 1,980 of 8,372 requests to the model made no call, and 839 made several (W-8).
- The design's worker has made main numbers of five earlier studies again, among them case 10's 46 copies and case 3's tokens.
- **Not shown yet:** marks made by a reader, a study on a blind share, the step behind the running backup, and most of W-33.

## 7. Decided on the review

Fable reviewed this text and the design (`evidence/fable-review.md`). The coordinator then decided, following the curator's words of the day:

- **Memory is a use that rests on the workbench and must stay possible,** not its purpose now. "This substrate goes in the direction of what I think is missing" (09:25).
- **Episodes and topics come after the first two studies.** "Later, another idea that I have" (09:21).
- **The readable text is stored** beside the rows, as a page for the phone and for plain search.
- **Marks lie in the study's own folder on `main`,** with its report and its review.
- **A blind reader sees relative times** inside a context, and nothing else of time.
- **The first file of marks** ties each run to its batch.

**A trial answers:** which model and effort reads well enough (W-21); whether a second model finds the same topics, and what the layer costs (W-26); whether showing related places changes an answer, by replaying some of the 28 questions (W-28).
