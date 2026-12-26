<!-- The question walkthrough of 25 December 2026: why FACTS keeps growing although it is cleaned up again and again, asked one question at a time, each picked by the answer before it. It holds the questions in their order with the answers, the questions that were wrong and why, the numbers that were corrected on the way, what the curator decided, and what is open: where new facts come in (batches 57 %, work beside them 35 %, the landing 7 %), who shortens them (nobody), which ones changed later work (about a third), what a fact is for (the coordinator picks by the bold sentences, the worker gets the body by number in the briefing), and the process that takes facts by number (record-clarity). The reports are in evidence/. -->

# The question walkthrough: why does FACTS keep growing?

Asked on 25 December 2026, from 15:50 UTC on, between the curator and the coordinator. Times are UTC. A fact's **opening** is its bold title, and its **body** is the rest. The **landing** is the workflow that brings the record in line after a batch. A **clone** is a copy of the coordinating session that finds one answer and brings it back.

**How it went.** One claim or question is on the table. Only what it needs is looked up, by a clone. The answer picks the next question. The curator steps in where they would have asked something else. Before a verdict comes the question: what would I need to know to judge the answer?

**Status of the numbers.** The counts come from git and the transcripts. Each sorting by content is one reader's, and nobody has checked it. The reports say how sure each point is.

## The trigger

The coordinator had written in a report on the landing: "The second half never worked: the facts file grew from 277K characters in early November to 955K today." The curator quoted it and asked: "is another record consolidation due?!"

Three answers missed the trigger, because they took the number for it. The trigger was "never worked", and "another": we clean up, it grows back, and the step that should prevent it runs after every batch.

## The questions, in order

**1. Was the landing ever built to keep the record small?** Not at first. The curator had ordered it for that. Its design of 2 November left consolidation to another tool, and the question that the curator approved did not say so. A removal rule came on 4 December. At its first test, on 7 December, the file grew, and the coordinator did not tell the curator. [`evidence/01-never-worked.md`](evidence/01-never-worked.md)

**2. What would I need to know to judge this?** The curator's questions, all at once: what generates the facts, at what rate and size, what is the cause, what purpose do they serve, which remedies were tried, what was expected, did they work? [`evidence/02-what-makes-facts-grow.md`](evidence/02-what-makes-facts-grow.md)

- About twice as much work lands per day as in autumn, and the file grows four times as fast.
- Facts hardly ever leave. 422 rows of the gap ledger were closed since 4 December, and three of the older facts went.
- Of six remedies, five worked on wording or after the fact was in. The one of 2 October, a few hundred bytes for a rung's fact, worked where facts come in. It fell out of the batch script six days later.
- So a consolidation alone would grow back, as October's did.

**3. Which of the new facts have changed what a later worker did?** About a third, by a sample of 35 from early December. The true share could lie between a fifth and a half. [`evidence/03-which-facts-changed-work.md`](evidence/03-which-facts-changed-work.md)

**4. What adds facts that do not go through the landing, and did anybody shorten those?** Probes and reviews outside the batches: 85 of 231 new facts, 35 % of the growth. The landing's list takes only what changed on `main` during a batch. Nobody shortened them. By the skill it was the coordinator's job. The landing does not compress the batches' facts either. [`evidence/04-facts-beside-the-landing.md`](evidence/04-facts-beside-the-landing.md)

**5. Is it the openings that fill the coordinator's context, or the facts read whole?** Mostly the facts read whole, those on which a decision rests: from 27K to 54K tokens since 5 December. The openings went from 15K to 27K. Only a fifth of the file's growth reaches the coordinator's start. [`evidence/05-openings-against-whole-facts.md`](evidence/05-openings-against-whole-facts.md)

**6. What is wrong with the facts that came in beside the landing?** 46 of them were never rewritten by any landing. They are not too many, and none stands there twice. But several answer one question, and they carry dates, machine data and measured values that grow old. The landing would refuse them, and where it ran, facts got longer. [`evidence/06-what-is-wrong-with-them.md`](evidence/06-what-is-wrong-with-them.md), with their numbers

**7. What is a fact for, between the coordinator and a worker?** The openings are for the coordinator, to know what exists and when to read a fact whole. The body is for the worker, who gets it by number in the briefing. A fact that a briefing gives is read whole, and 77 % of these are named later in the work, against 33 % of those met in another way. [`evidence/07-what-a-fact-is-for.md`](evidence/07-what-a-fact-is-for.md)

The chain is broken in the middle: an Opus planner writes the briefings, never gets the openings, and works by a manual whose list of what a briefing holds does not name facts.

**8. Why do we write down how something works once we have built it?** The curator's reason: "If we change something, you need to learn it in context." But since the first batch the instruction asks each rung for "the FACTS entry that the change earns", whether or not a model would get it wrong. [`evidence/08-why-we-record-what-we-built.md`](evidence/08-why-we-record-what-we-built.md)

**9. How did the process come about that can be called outside a landing, and why did nobody call it?** It exists: `explorations/coordinator/tools/record-clarity/`, since 22 October, for facts by number. On 4 December it took the line numbers of code from 123 of 348 facts down to 2. Today they are in 108 of 533. Nobody has the job of calling it, and "evergreen" stands in no skill as a rule. [`evidence/09-the-reusable-process.md`](evidence/09-the-reusable-process.md)

## The questions that were wrong

- **"When I forgot something, was it missing from my context, or did I not use it?"** The question at hand was the facts file, and what the coordinator forgets is hardly ever a fact.
- **"How would I notice if the size hurt us?"** It starts from the size, past the trigger.
- **"Did the removal rule let facts through that it should have stopped?"** The curator set it aside: nobody could judge its answer without knowing what a fact is for, what brings facts in and how much growth is normal.
- **"What purpose does the file serve?"** No question at all. Both skills say it, and both stood in the coordinator's context.

## Numbers corrected on the way

- **43 % from outside the batches** was wrong. It held the batch's own record writer. It is 35 %.
- **"New facts stay as long as first written"** was wrong. They grew by another fifth.
- **"One kind of fact stands out as unused"** does not hold. Facts on how something works shaped later work about as often as the others.
- **The step from opening to body, taken in 15 % of the cases,** measures nothing. No worker is meant to browse the openings.

## Decided by the curator

- The facts that came in beside the landing go through the process (17:24 UTC): "we definitely need to run that process through them so that they don't contain what they do not need to contain. They point to reports where they need to, etc. They mustn't contain things that go easily out of date. They must be evergreen."
- The landing stays as it is for now.

Both are in review-queue item 724.

## Open

- **That run** began at 21:18, on all 46 and without a sample for the curator, at his word ("If it's the same process, just run it").
- **Why was the clarity workflow forgotten, and why did the skill not give it as a duty?** Answered at 21:28: the tool and the duty stood in the skill, never together and without a moment, and the adjustment of 24 November that would have joined them was promised and dropped. Since then a step after each record landing. [`evidence/13-why-the-clarity-workflow-was-forgotten.md`](evidence/13-why-the-clarity-workflow-was-forgotten.md)
- **When and why did the briefings lose the facts?** Answered at 20:55: by the redesign of the batch workflow on 2026-10-08, not by a rewrite of a skill. Climb batches 7 to 10 had 7 to 13 facts in a briefing, climb batch 11 had 1.8. The three of climb batches 39 and 40 were a high point after the loss. [`evidence/10-where-the-briefings-lost-the-facts.md`](evidence/10-where-the-briefings-lost-the-facts.md)
- **Is it still the practice that a briefing gives facts by reference?** Asked at 22:20. Yes, in every batch since 27 September: a briefing is a list of numbers, and a script prints them for the worker. The numbers above count how many of these references are facts: 8.5 for each rung until 3 October, 1.5 after the redesign of 8 October, and between 0.5 and 2.3 since. [`evidence/16-facts-by-reference.md`](evidence/16-facts-by-reference.md)
- **Once something works the way anybody would expect, what does its fact still tell the planner that the test does not?** Traced at 21:08, on his question whether a fact lacks an end state that only its history keeps: yes. A gap that is repaired gets closed, and its fact is born at that moment. Nothing asks later whether it is still needed. By the titles, some 33 facts say only that something works now, 5 % of the file. [`evidence/11-no-end-state-for-a-fact.md`](evidence/11-no-end-state-for-a-fact.md)
- **Does a warning leave the worker skill once its trap is repaired, and did the skill grow with FACTS?** Answered at 21:12: the warnings leave, all 139 that named a gap which closed, mostly on the same day. The part on the revived language grew by 37 % since 7 December, by rules and not by warnings. [`evidence/12-do-repaired-traps-leave-the-skill.md`](evidence/12-do-repaired-traps-leave-the-skill.md)
- **Where does the instruction stand that asks each rung for a fact, and whose is it?** Answered at 21:40: in `batch-roles/rung.md`, "The FACTS entry that the change earns", the coordinator's words since 17 September, not the curator's. They were there so that parallel rungs hand their lines over without a collision. Of 288 rungs none ever took "earns" as leave to hand in none. [`evidence/14-the-entry-that-the-change-earns.md`](evidence/14-the-entry-that-the-change-earns.md)
- **How did he come to this way of working, and which of its premises hold?** A side quest of 16:10, answered at 16:17. The large start is the remedy for one conduct of the coordinator's: it says that it will look something up, and doesn't. That holds by our numbers. That a full context makes the coordinator worse does not show between 250K and 785K. Which part of the load does the work, nobody has measured. [`evidence/15-why-we-work-this-way.md`](evidence/15-why-we-work-this-way.md)
- **Would the facts that the briefings lost have prevented faults?** The curator's question of 22:43, answered at 22:55: hardly. Of forty faults drawn at random, one would have been prevented, at most two, and for 27 no fact came near. It counts faults of the workers alone. Whether the facts make better plans, it does not say. [`evidence/17-would-the-facts-have-helped.md`](evidence/17-would-the-facts-have-helped.md)
- **Does the landing leave faults of meaning in the facts?** The curator's test of 22:05: run the clarity workflow over sixteen facts that only the landing had rewritten, and what it changes shows the gap. Answered at 22:58: yes, eleven of the sixteen would have misled a reader, since nobody in the landing holds a standing sentence against its source. The first repair, a sharper check, was tried on two old landings and caught none of the four faults that it was made for, so it did not go in. [`evidence/18-what-the-landing-leaves.md`](evidence/18-what-the-landing-leaves.md)
- **And the facts that a batch writes itself, before any landing?** Answered on 26 December, from the first run of the clarity workflow between a batch's push and its record landing. Of the 26 entries that climb batch 46 wrote new or whole, 14 would have misled a reader, and for nine of these another entry or row said otherwise. An entry costs about 200K tokens. The entries came out right, but longer by a fifth, so this does not stop the growth of FACTS. [`evidence/19-the-batchs-own-facts.md`](evidence/19-the-batchs-own-facts.md)
- **Do facts about the JVM alone belong in FACTS?** 11 of the 46 are such.

## The night after

At 23:35 UTC the curator ordered the mends and a new case study, "always go from the workbench using annotations and get what I really wanted". What came of it, filed at their word of 26 December: "This project is agentic coding research done fully in public."

- **What did he order, and what stands?** Eleven gaps, from 617 marked orders. Four break the chain of the design: the planner without the record, two processes for the facts in place of one, instructions that put into facts what grows old, and no end for a fact whose gap is closed. [`evidence/20-what-he-ordered.md`](evidence/20-what-he-ordered.md)
- **What does Fable see, who read the talk alone?** The same two gaps first. [`evidence/21-fables-reading.md`](evidence/21-fables-reading.md)
- **Where does his word get lost?** In the talk, and at a higher price on the way into the texts by which the work runs. All lenses looked at the talk. A new one holds a text against his orders. [`evidence/22-where-his-word-gets-lost.md`](evidence/22-where-his-word-gets-lost.md), its finds and its two scripts in `evidence/22-lens/`
- **What does the walkthrough add to the study of how he asks?** The question about the question, the end of a thing, and an order for one matter from its first word to the mended text. [`evidence/23-how-he-asks-update.md`](evidence/23-how-he-asks-update.md)

## The scripts

`evidence/scripts/` holds them as they ran, for whoever wants to count again. Some read files that a run before them made, and paths of this machine. `grow.py` made `evidence/openings-by-day.txt`, `form.py` the counts of question 6, `entrances.py` those of question 4, and the others those of questions 3 and 7.
