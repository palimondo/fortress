<!-- Every earlier effort of the revival at two problems, a memory from which a fresh or compacted coordinating session gets the right picture, and planning over the middle and the long term: for each effort what it was for and in whose words, what it made, its size then and now, what it did well and why it fell short; then what comes back each time with the causes that the evidence shows, what the curator said he wants, what worked, and the limits. Written on 2026-12-24 by a copy of the coordinator at his ask, before any new design. It designs nothing and recommends no structure. The test questions are in QUESTIONS.md beside it. -->

# The project's memory and its long-term planning: what was tried since August

## In short

- **The problem is four months old.** On 15 September the curator asked for base facts that survive a compaction. On 24 December he asks for a one-page memory and a map of the outstanding work. Between them stand more than twenty efforts.
- **The two problems are one.** What a session forgets first is not a fact. It is where the work stands, what comes next, what waits for what, and what is already decided. Most of the test questions are of that kind (`QUESTIONS.md`).
- **Nearly every effort worked on the day it landed, and nearly every store grew back.** PLAN was cut to 116K characters on 15 October and to 151K on 7 December. It holds 315K today. FACTS was cut to 90K on 13 October. It holds 891K.
- **No store holds the picture itself.** The revival has homes for facts, decisions, defects, questions and steps. "Where we stand" is a section of 8.5K characters inside PLAN, written as an account of batches.
- **For planning, eleven sorts and inventories of what is open were made by hand** since 26 September, nearly each for one need of that day. Eleven such lists were retired as dead on 23 December. No file holds how the pieces depend on each other, or what each is worth.
- **What held:** entries with permanent numbers and a history file, the decisions read whole at each start, a test of decisions before a cut lands, closing landed defaults in place of queueing them, and tools and hooks that do a step themselves.

## How to read the rest

- Times are UTC. "K" is thousand characters, unless a line says tokens. Sizes come from git: the file in the last commit of `main` before noon of the day.
- "He" is the curator. His words are quoted from the transcripts, with their time. Any message prints whole: `python3 explorations/reviews/workflow-redesign-2026-12-23/evidence/01/transcript.py show 2026-12-19T10:34`.
- A line marked **inferred** is my reading. Everything else is cited or counted.
- The terms are the record's: a boot is the reading that a session does after a compaction; a landing is a batch's commit to `main`; a rung is one task of a batch.

## 1. The efforts at a memory

**1. The first knowledge base, 15 September** (`8ab10d9de3`)
- **For:** his ask of 10:36: "organize your knowledge base so that you survive compactions and, and know how to load it when needed", and "some preamble somewhere so that we do not rehash stuff that I know".
- **Made:** FACTS (established facts with sources), POSITIONS (his decisions and what he knows) and a README. The two files and their form were the coordinator's idea; the result was his ask (`coordinator/process-engineering/record-origins-evidence.md`, section 14).
- **Size:** 86 lines then. FACTS 891K and POSITIONS 166K today.
- **Did well:** the split of facts from decisions still stands.
- **Fell short:** the same evening the coordinator told him that two earlier conclusions were not on record. Both stood in a report of 8 September that the new base did not name.

**2. INDEX, 15 September** (`cc1dd66a49`)
- **For:** that miss: one line for each note, "Search here before calling a fact absent."
- **Size:** 28K on 20 September, 482K on 18 December, 416K after a clean-up on 23 December. It was read whole at each boot until October.
- **Did well:** in 27 boots of October, 55 uses came from a note that only INDEX had named (`index-use-archaeology.md`).
- **Fell short:** 242 of its lines stood for a report that only fed another one, 226 of them caused by the coordinator. The search showed the ten oldest matches first until 23 December (`index-consolidation-2026-12-23/REPORT.md`).

**3. The territory map, 16 September**
- **For:** his ask of 22:43: "some kind of summary from all the learnings we've been probing", the "architecture of the repository, architecture of the language".
- **Made:** six surveys and a README, 370K today: modules and phases, the specification against the code, the tests, the papers, the dormant code, one compile followed through.
- **Did well:** it is the only description of the whole tree; briefs of rungs draw on it.
- **Fell short:** its surveys are of September, and its line numbers and status are stale by its own README. Five days after the ask he wrote: "Why aren't you using the map to read relevant context on demand? Is the map out of date again?" (21 September, 01:14).

**4. The boot note and the held list, 20 September**
- **For:** his ask of 22:56: "write all the held things to a persistent record … plus a message for yourself that boots you up".
- **Size:** the boot note grew to 54.5K within a week, was rewritten, and has stayed between 5K and 24K since. The held list was 8K on 14 October, 129K on 16 November, 21K on 8 December and 79K today.
- **Did well:** a session goes on with running work after a compaction.
- **Fell short:** promises that stood in the note alone went at its next rewrite: 35 of the 107 findings of the week's review of 18 December. The held list became a diary: a line has no named way out (`reviews/process-dead-ends-2026-11-23.md`, dead end 8).

**5. The first clean-ups, 19 September to 2 October**
- **For:** his asks of 24 September ("just a cleaner current state") and of 30 September, 05:24: history is "the debug mode with full provenance", the facts "should reflect the current state and be written … in a timeless manner".
- **Made:** the history files, POSITIONS split into decisions and history, and the timeless form.
- **Did well:** the history files have kept every earlier text since.
- **Fell short:** on 27 September the coordinator had written each side remark of his as a decision, 43 corrections in a day (`coordinator/postmortem-2026-09-27-record-keeping-REPORT.md`). A clean-up of 30 September took so little out of the files that he called it "pretty ridiculous" (05:24).

**6. The skills, 4 October on**
- **For:** his remark of 8 October, 06:21: "we are not building like a concentrated form of our learnings", and at 11:05: "we have a write-only repository".
- **Made:** three skills: for workers, for the coordinator, for the platform. Without their source maps they held 231K on 14 October and hold 403K today. The source maps hold 722K more.
- **Did well:** a worker starts with the rules of the tree, and need not be told them.
- **Fell short:** they grew by 45 % from 2 November to 19 December, since each fix of a cold reader's flag adds a case, and no pass has gone over the old text (`reviews/process-map-2026-12-19.md`). His word of 19 December: "spaghetti code, like if, else, then statements encoded in plain language".

**7. The cut of 13 October**
- **For:** his words of 17:23: "a goal … We have saved a significant amount of space, but not lost any reasoning capabilities".
- **Made:** a definition of an entry, a trial, a test of decisions, then nine groups rewritten. FACTS 258K to 90K, POSITIONS 103K to 34K. Fresh readers took decisions as well from the new text as from the old: 30 points against 28.
- **Did well:** the one pass that made the record small. "Looks like the consolidation payed off. 195k is good." (16 October, 06:15; tokens after a boot.)
- **Fell short:** too dense: "they usually require the knowledge of the conversation that produced them" (22 October, 05:28). The rule that kept entries short reached the coordinator's skill and never the batch's instructions.

**8. The profile of what he knows, 16 October**
- **For:** his ask of 12 October: a file on what he knows and where his gaps are.
- **Size:** 9.0K then, 9.0K today, its evidence in a file beside it.
- **Did well:** the one text of the record that is dense, short and has not grown in ten weeks.
- **Fell short:** it holds him, not the project, and the coordinator reads it once after a boot at most.

**9. The clarity rewrite and the tracing of decisions, 20 to 22 October**
- **For:** he did not recognise one of his own decisions. It was a reviewer's summary.
- **Made:** every decision traced to his words; both files rewritten so that an entry reads on its own; status words taken out. FACTS 140K to 220K, POSITIONS 38K to 74K. 64M tokens in three days.
- **Did well:** he accepted the growth: "just the cost we are willing to pay for Clarity" (08:19).
- **Fell short:** the workflow had no limit on the sum.

**10. The workflow after each landing, 2 November**
- **For:** keeping FACTS, POSITIONS, PLAN, INDEX and the skills in line without hand work.
- **Did well:** it does so at every landing. It moves finished lines out of PLAN since 7 December.
- **Fell short:** it does not shorten. In December it took out 80K of FACTS and put in 104K. It feeds five stores, and only his word empties three of them (`process-dead-ends-2026-11-23.md`, "The common cause").

**11. The light boot, 20 October to 16 November**
- **For:** a cheaper start. A full boot added about 430K tokens on 16 November; on 24 November it left 590K in the context: "Not exactly practical." (07:03).
- **Made:** a boot without FACTS and POSITIONS whole. It added 60K to 90K tokens.
- **Did well:** he sent a median of 17 messages before the next compaction, against 8 after a full boot.
- **Fell short:** corrections of his that a search would have settled came 19 times in 398 of his messages when FACTS and POSITIONS had not been read whole, and 2 times in 202 when they had (`coordinator/postmortem-2026-11-16-light-boot/ANALYSIS.md`, point 6). It ended on 16 November, after a bad night; the decisions are read whole again since.

**12. The second cut, 24 to 29 November, refused**
- **For:** the file had grown back to 427K.
- **Fell short:** the trial saved 10 to 27 %. "We are not supposed to be cutting for cutting." (13:41). "Is this even worth it? Given the gains are this small?" (29 November, 16:28). Paused.

**13. The openings, 30 November to 5 December**
- **For:** his idea of 30 November, 19:27, from Claude Code's own memory, "a title and then a file": the first sentence of each fact read at the boot, the whole entry on demand.
- **Made:** the facts sorted so that each has one subject, and every opening rewritten; the boot's one command. The night cost 54M tokens.
- **Did well:** a boot reads all openings, and whole only the facts that decisions cite.
- **Fell short:** the boot's text grew from 236K on 4 December to 359K on 23 December, and a boot adds 207K to 245K tokens today. The eleven boots since 22 December put as much into the context as all other work together (`reviews/copy-practice-2026-12-24.md`). He was not sure that it pays: "which I'm not yet sure whether it pays off in the long run" (19 December, 10:34).

**14. Pages for him, October to December**
- The page "Fortress Revival So Far" (32K of text), pages for the skills' changes, for arrays, for the checker, and an inventory of the conversation. They teach one subject each. No landing step keeps them current but the first. He had not read 186 changes on the skills' pages on 19 December.

**15. Readers that check the coordinator, 19 to 24 December**
- **For:** his idea of 19 December, 10:34: "a self-reflection loop", "Because that's where we are losing our time, rediscovering stuff that was agreed on".
- **Made:** a comparison of three readers, the week's review (107 findings), an inventory of the conversation (87 open points, ten of them in no plan and no list), and copies of the coordinator that do the searching.
- **Did well:** each found what no store held.
- **Fell short:** each was done once. No step repeats them.

## 2. The efforts at planning

**1. PLAN, 17 September** (`94cbbb9f33`): the map's next steps as a plan, 4K. It grew by a list for each batch.

**2. The inventory and the phases, 26 September**
- **For:** his ask of 08:19: "to get a good hold on all open issues and organize them into optimal order so that we can get to the running compiler."
- **Made:** an inventory of every open item from about twenty files (`coordinator/evidence/open-items-2026-09-26.md`, 40K) and a plan in phases, which he approved that day.
- **Did well:** the phases. He has used them since, and the landings are counted by them.
- **Fell short:** PLAN went from 30K to 328K in seven days and to 510K by 14 October.

**3. The review queue, 2 October**
- **For:** his ask of 15:22 to work through the lists that he should go through, which stood in several homes.
- **Size:** 31K then; 624K on 21 November with 270 open items, of which 185 were defaults that had already landed; 58 open items today in a file of 443K, 272K of it settled items.
- **Did well:** since 23 November a default that landed is closed as it lands. The open items fell from 270 to 58.
- **Fell short:** "I have opened the review queue. Scroll down and closed it. What the fuck is that? Backlog for the next 10 years." (29 October, 21:05). On 3 November he said that its framing, changes to review and overturn, is wrong for closing his gap on what changed (the held list of that day).

**4. PLAN's consolidations, 15 October, 30 October, 3 November, 7 December**
- **Made:** each moved closed items word for word into a history file. 519K to 115K on 15 October, 254K to 185K on 3 November, 293K to 151K on 7 December; the one of 30 October was small.
- **Did well:** nothing was lost, and nothing had to be asked twice.
- **Fell short:** PLAN doubled again within about two weeks, after the first as after the last. The report of 7 December counts 40 lists "listed for his review", 167K of the 293K.

**5. The sorts and inventories after that one.** Each sorted what was open for one need: asks (16 October), a closing docket (3 November), the switch-over (10 November), a decision docket of 200 items (15 November), a triage (23 November), a held-list audit (7 December), a triage of the queue (8 December), a pre-launch inventory (15 December), the conversation's inventory (23 December), the clean-up batch's candidates (24 December). On 23 December eleven such lists were moved out of sight, because the queue, PLAN and the held list alone say what is open (`82fd3252ad`).

**6. The speed roadmap, 20 November**
- **For:** his ask of 15:37: "some long term planning work regarding how to make things run fast".
- **Made:** six stages with targets, and nine decisions of his in order (`reviews/speed-roadmap-2026-11-20.md`).
- **Did well:** it answered his question on memory reuse and trading systems at once on 14 December, and it became his decision that no route to speed is ruled out.
- **Fell short:** its first stage waits for the benchmark suite, and PLAN and the coordinator's messages did not say so: "No speed roadmap?!?" (22 December, 18:51).

**7. The order restated, 17 November, 7, 15, 18 and 22 December**
- microGPT's part of the switch-over first; phases 4 and 5 as steps; phases as completion states that interleave; one order for all work before the optimization; a batch with a fixed end.
- **Did well:** each made the plan say what he had decided.
- **Fell short:** the decision of 17 November was noted in PLAN the same day, but its phases still read as the whole switch-over three weeks later. On 7 December he wrote "That's not what I recall of the updated plan" (18:06). He was right, and the phases were restated that night.

**8. The rung tables, 14 December on:** `representation-design/00-rungs.md` gives the unboxing's pieces with what each needs first. It is the one place where dependencies are written as data and not in prose, for one subject.

**9. The ranked lists of technical debt, 22 and 24 December:** 22 items from four reviews, then 31 pieces put against today's code, with a map of which pieces edit the same methods. The map of shared methods was made by hand for this one planning.

## 3. What comes back each time, and why

1. **The way in is automatic and the way out needs somebody.** Evidence: the dead ends review measured nine such stores on 23 November. The queue got 266 items in 16 days and let about 64 out. Where a way out was built in, the store shrank: the queue since November, PLAN's finished lines since December.
2. **A pass repairs the text, and the step that writes the text stays as it was.** Evidence: after 13 October and after 4 December two thirds of the growth of FACTS was new entries at the length at which they were first written. Workers are told to spend no effort on the wording, and the step after a landing does not shorten.
3. **One thing stands in several places, and the copies drift.** Evidence: a closed question was put to him as open from a stale copy (17 November); the open questions on the prelude's designs stood in a report and in one clause of PLAN (15 December); `=` was put to him as open on the evening of the day on which it had landed (23 December). The rule "one home for each thing" has stood in the skill since October.
4. **There is a home for each kind of detail and none for the picture.** Evidence: at 15:35 on 15 December the boot's summary counted batches where he wanted the state of the phases (`boot-gap-2026-12-15.md`). His words of 19 December, 10:34, name the same lack. **Inferred:** a session that reads 359K characters of details builds its own picture each time, and builds it from what it read last.
5. **To find something one must know its words.** Evidence: the coordinator searched the record in about one exchange in three (light boot analysis, point 4), and missed because the words differed or because it looked in one place: arrays on 10 December, a report on 22 December, the transcripts on 21 December.
6. **Dependencies and worth are written nowhere as such.** Evidence: each planning began with a new inventory (section 2, 5). PLAN states an order in sentences, by batch. **Inferred:** so the order cannot be asked "what is ready now?" or "what gets dearer if it waits?".
7. **Details stay because no one may drop them.** Evidence: his complaint about lost points is answered by one more place; the skills' cold reads add cases; provenance stands beside the claim. His word of 19 December: the "detrimental pre-trained habit was to put provenance in every record, which was causing it to go stale very often".
8. **A sentence in a skill does not change what a session does.** Evidence: 59 of 63 wrong INDEX lines came after the coordinator had read the rule against them. Tools and hooks held, for exactly what they name (`index-consolidation-2026-12-23/REPORT.md`).
9. **What he cannot read, he cannot steer.** Evidence: he closed the queue unread, called PLAN "huge and a mess" (16 October), and on 19 December wrote that he had "lost like the overview of how many processes are, where they are encoded".

## 4. What he said he wants

- **The aim, unchanged since September.** "The answer to our problems is not running around aimlessly, but consolidating and organizing the knowledge about this repository into a from that will be readily available to us to make informed decisions." (21 September, 01:14)
- **The coordinator's part.** "Executive assistant's main task is to help me keep the project on track, holding onto all open issues, prioritizing them etc." (27 September, 02:21). "I don't want just have things parked in a list that we never look at." (20 October, 06:34). "if you do not reflect this back to me, I'm thinking you forgot it and I'm stressing around it." (27 September, 06:13)
- **He does not want to be the project's memory.** "the boot up gave full context to session coordinator and I did not have to act as projects memory and Claude reminder" (27 September, 02:21)
- **One home, and pointers one way.** "we need to enforce some kind of single home and a cyclic [acyclic] graph type of dependencies"; "the future needs to live outside … in a plan" (22 October, 10:46)
- **Concepts, not lists.** "as humans we would build some kind of abstraction a concept that encapsulates something and then refer to it in a more concise form" (7 October, 03:37)
- **A core.** The app's memory is "very well at distilling only the key point triggers that allow you to restore a picture of me that is good enough to put you in the right frame of mind. And we need similar level of consolidation of the record in this project." (19 December, 10:34). Today: "it keeps just the nugget of the information needed to move your headspace into the right context." (06:50)
- **Planning.** "some kind of mechanism for mid and long-term planning, like organizing the outstanding work, weighing the trade-offs and dependencies between them" (today, 06:5x). Also: "try to get my attention, to pay attention to consequential decisions so that they do not land on defaults" (22 December, 11:11).
- **Something fresh.** "how would Opus 5.6 organize such information on its own before we bias it towards our existing system? But you first need to understand the problem space fully." (today, 06:58)

**Where his words changed**
- **Size.** 27 September: 125K tokens for each start is fine, and "Quality matters here much more". 13 October: a smaller record "is a goal". 22 October: growth is the price of clarity. 24 November: no "cutting for cutting", and "It is a problem when the sum is too large". So the sum matters and the length of one entry does not.
- **What is loaded.** 30 September: facts, positions and index "all in your memory at boot". 30 November: the first sentences, and the rest on demand. 18 December: "No changes to boot. I didn't ask for them." 19 December and today: a crisp core. Whether a one-page memory stands before the boot's reading or in its place he has not said.
- **Provenance.** From "sources" beside each fact (September) to history files (30 September) to a habit that makes the record stale (19 December).

## 5. What worked, and must not be lost

- His decisions, each traced to his words, under numbers that never change, read whole at each start.
- The history files and PLAN-history: a cut never destroyed anything, so cuts could be bold.
- The test of decisions: old text against new, fresh readers, a grader who does not know which is which. It judges what a reader decides, not the form; he judges the form from three or four samples.
- The phases of 26 September as the common language for "where are we".
- Closing a landed default at its landing, with one line to him.
- The list "for the batch after" in each review: by the dead ends review "the one path by which a finding reliably becomes work".
- The profile's form: 9K, graded lines, evidence in a second file.
- Tools that do a step or refuse a wrong one.

## 6. Where the outstanding work stands today

For whoever maps it. Counted on 24 December, on `main`.
- **PLAN,** 315K: the phases 163K, the list for the next planning 45K, parked work 61K.
- **The review queue:** 58 open questions.
- **The gap ledger,** 1.2M: 707 open defects (651 shown, 32 bounded, 24 contested), and 129 rows that record something that works. From 13 October to 22 December 899 rows were opened and 630 closed; the open ones went from 408 to 665.
- **The held list,** 79K: remarks of his by day, back to September, some done.
- **Design files with an order of their own:** `representation-design/00-rungs.md`; `reviews/cleanup-batch-candidates-2026-12-24.md`; `reviews/architecture-debt-2026-12-22/RANKED.md`; `reviews/speed-roadmap-2026-11-20.md`.
- **The lists in reviews:** `reviews/batch-42d-review.md`, "The list for the next planning", 29 items; `reviews/batch-44-review.md`, twelve rows without a line on PLAN.
- **The boot note:** what runs and the open threads of today.

## 7. What this history does not show

- It counts files and quotes words. It cannot show how good a session's picture was, only when it was wrong and somebody noticed.
- The causes marked as evidence rest on earlier studies, which I read and did not repeat. The tokens of a boot differ between studies by what they count.
- The transcripts before 8 September lie on another branch and were searched by words only.
- One thing changed with each effort besides the effort: the model, the batches' pace and his questions.

**The main sources,** under `explorations/`: `coordinator/process-engineering/` with `record-origins-evidence.md`, `record-consolidations-2026-12-23/REPORT.md`, `index-consolidation-2026-12-23/REPORT.md`, `plan-consolidation-2026-12-07/REPORT.md`, `boot-gap-2026-12-15.md`, `held-list-loop-2026-12-16.md`, `week-review-2026-12-18/REPORT.md`, `conversation-inventory-2026-12-23/REPORT.md`; `coordinator/postmortem-2026-11-24-record-regrowth/HIS-WORDS.md` (his rules for the record, all quoted); `coordinator/record-consolidation-plan.md`; `reviews/process-dead-ends-2026-11-23.md`; `reviews/process-map-2026-12-19.md`; `reviews/copy-practice-2026-12-24.md`.
