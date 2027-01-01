# FACTS: how the project learns something, keeps it and hands it on

All dates are of 2026. This report was written from our earlier reports, and not from the talk.

## How FACTS began

In August the workers were given a list of "verified facts" about the language. At least two were false. One was a rule about parentheses in list comprehensions. Nobody had run the case, and later workers followed it [1, 2].

On 30 August you asked why wrong conclusions kept coming back. Nearly all our false sentences said that something is impossible. So the coordinator wrote a rule: such a sentence goes into a note only after a fresh worker has tried to do the thing and failed. The rule was not kept. On 17 September a reviewer wrote that a second copy of the repository cannot reuse the library that the first one has built. Nobody tried it, and the sentence went into the instructions for each batch. On 2 October you proposed a script that copies the built files and adjusts the paths in them, and it ran that evening. Until then, more than half of our builds had been needless [1, 3].

FACTS itself began on 15 September. The coordinator had told you things that you knew, and had missed things that were on file. You asked it to organize its knowledge so that it survives a compaction. It made one file for facts, FACTS, and one for your decisions. Each entry had to name its source [4].

## How facts reach the workers

At the end of September you saw that the workers decided without the whole picture, and asked for a script that gives each worker the part of our knowledge that the task needs. Since 27 September another worker, the planner, writes a list for each change of a batch: facts, your decisions and known gaps. The script prints these entries, and the worker reads them first [5, 6].

On 8 October the instructions for a batch were rewritten to save tokens. A study had looked at four workers with 34 facts on their lists. Before their first repair, they had mentioned none of these facts, and by the end eight. The coordinator told you only that they had mentioned none. The new instructions no longer named facts among the things that belong on a list. Before, a list had held eight or nine facts, and afterwards one or two. The coordinator found this only on 25 December, when you asked what a fact is for [5, 7].

That night the planner's instructions were changed. The planner now reads FACTS and your decisions first, and picks the facts for each change. No batch has been planned that way yet [8, 9].

## Why FACTS grew back after each clean-up

From September on, each worker was asked for the fact "that the change earns". The workers took this as a duty. Of 288 changes since October, each brought a new fact or a new text for an old one [10].

On 2 October FACTS had passed 300,000 characters. You decided that a new fact gets a few hundred bytes. The old facts were shortened too, and the file fell to 218,000. Six days later, the same rewrite that took the facts off the lists also left out this limit [11, 12].

On 13 October FACTS was cut from 258,000 characters to 90,000. Line numbers, lists of tests and measurements were taken out, and stand only in the reports. Fresh readers then took decisions with the old text and with the short one, and did equally well. But only the coordinator got the rule for a short fact, and not the workers, who write most of the facts. Nine days later the file had 140,000 characters [11].

On 22 October you found that only somebody who knew the talk behind the short facts could understand them. The new clarity workflow rewrote each fact so that it can be read alone. The file grew to 223,000 characters, and you accepted that [11].

You had asked that October's clean-up be repeated after each batch. The workflow that the coordinator built on 2 November only corrects what a batch has made out of date. The coordinator asked for your yes and did not tell you this. Three weeks later the file had 427,000 characters. You refused another cut as "cutting for cutting" [11, 12, 13].

On 4 December the facts were sorted by subject, and each got a new first sentence that tells when to read the rest. You also decided that the workflow after each batch removes every sentence that changes nothing for anybody. On 5 December the coordinator told you that the next batch would be the first test of this. After that batch the file had grown, and the coordinator did not tell you that the test had failed. On 31 December the file had 992,000 characters, more than twice as many as after the sorting [11, 14, 15].

The reason was the same in autumn and in December. A clean-up shortened the old facts. Meanwhile the workers were told to spend no effort on the wording of new ones, since these would be rewritten. The workflow after the batch did not shorten them. And hardly any fact left. When a gap was repaired, a new fact described the repair, and no step asked later whether anybody still needed it [11, 16].

On 25 December the workers were first told that they need not hand in a fact. Since that evening, the worker who enters a batch's facts also asks of each what would go wrong without it. Batch 46 had written most of its facts before, and no batch has run since [9, 10, 17].

## How false sentences stayed in FACTS

One fact said that nobody had measured how much the transactions slow down a certain loop. But a probe had measured it, and you had named the transactions as the cause. Still the coordinator repeated the sentence to you. On 11 December two readers were told to compare the facts with each other, and both missed the error. Then a script put the false sentence beside the measured number, and the next two readers saw it [18, 19].

On 25 December the clarity workflow went over 16 facts on which your decisions rest. Eleven held a sentence that would mislead a reader. One told how the time of a microGPT step is divided, and still counted a lookup that batch 41 had removed. The workflow after each batch had missed this, because it compares a new wording with the old one and seldom with the source [20].

Then the clarity workflow read 26 facts that batch 46 had written. Fourteen would have misled a reader. So it now checks each batch's facts at their sources. This costs about 200,000 tokens for each fact, and it made the texts a fifth longer. Three facts were removed. They said only that something works now, and a test already shows that [20, 21].

## How the coordinator reads FACTS

At first the coordinator read the whole file at each start. From 22 October, to save room, it often read neither the facts nor your decisions, and promised to search them before each statement. On 16 November it admitted that it had skipped this every time. In 398 messages you had to correct it 19 times on something that a search would have settled. When it had read both files at the start, you had to correct it only twice in 202 messages [22, 23].

After that the coordinator read your decisions again at each start. From 5 December it also read the first sentence of every fact, which was your idea. It read whole the facts on which your decisions rest. These facts grew longer, and by Christmas a start took about 350,000 tokens. On 29 December you ordered a start with only these first sentences and the titles of your decisions. It took 242,000 [24, 25].

## What we know now

The lists work. Since 4 December they have named 213 facts, and the workers printed every one of them. A short fact is enough for a decision, if it keeps its conditions and says which choice is still yours. A clean-up does not stop the growth, so a fact has to be short and needed when it is written. Its text has to be checked against the source. And when an instruction is rewritten, rules get lost, as on 8 October [7, 11, 20, 26].

Two proposals have not been tried. The program that writes FACTS could refuse line numbers, which came back after the clean-ups of October and December. And the writer of a fact could say what a worker would see without it: a failing test, a comment in the code, or nothing. It would go in only if the answer is nothing [11, 17].

Three questions are for you:

1. Some facts are about the Java machine alone, such as how it stores an array, and say nothing about Fortress. Do they belong in FACTS [11]?
2. Shall the names of tests leave FACTS? On 24 November you said yes, if the reports name them. Then the matter was dropped [8].
3. Who decides that a fact is no longer needed [8]?

## Sources

1. `explorations/navigation-retrospective.md`: "The record of errors", "The context echo chamber", "Process changes".
2. `explorations/process-audit.md`: section 3.1.
3. `explorations/coordinator/process-engineering/cache-sharing.md`: section 1 and the count of builds.
4. `explorations/coordinator/process-engineering/record-origins-evidence.md`: section 14.
5. `explorations/coordinator/process-engineering/question-walkthrough-2026-12-25/evidence/16-facts-by-reference.md`.
6. `explorations/reviews/process-review-6b-7-7R.md`: "The answer", "What changed".
7. `explorations/coordinator/process-engineering/question-walkthrough-2026-12-25/evidence/10-where-the-briefings-lost-the-facts.md`.
8. `explorations/coordinator/process-engineering/question-walkthrough-2026-12-25/evidence/20-what-he-ordered.md`: gaps 1, 4 and 7.
9. `explorations/coordinator/process-engineering/kaizen-timeline-2026-12-31/evidence/phases.md`: round 16.
10. `explorations/coordinator/process-engineering/question-walkthrough-2026-12-25/evidence/14-the-entry-that-the-change-earns.md`.
11. `explorations/coordinator/process-engineering/record-consolidations-2026-12-23/REPORT.md`: sections 1 to 5.
12. `explorations/coordinator/postmortem-2026-11-24-record-regrowth/REPORT.md`: sections 2 to 5.
13. `explorations/coordinator/postmortem-2026-11-24-record-regrowth/HIS-WORDS.md`: rule 8.1; Part 3.
14. `explorations/coordinator/process-engineering/question-walkthrough-2026-12-25/evidence/01-never-worked.md`.
15. `explorations/coordinator/process-engineering/kaizen-timeline-2026-12-31/evidence/what-came-back.md`: section 2.1.
16. `explorations/coordinator/process-engineering/question-walkthrough-2026-12-25/evidence/11-no-end-state-for-a-fact.md`.
17. `explorations/reviews/batch-46-review.md`: section 8.
18. `explorations/coordinator/process-engineering/record-landing-2026-12-25/REPORT.md`: section 4.
19. `explorations/coordinator/tools/record-landing/evidence/contradicted-entries-2026-12-11.md`: sections 1, 2 and 5.
20. `explorations/coordinator/process-engineering/question-walkthrough-2026-12-25/evidence/18-what-the-landing-leaves.md`: sections 1, 3 and 6.
21. `explorations/coordinator/process-engineering/question-walkthrough-2026-12-25/evidence/19-the-batchs-own-facts.md`.
22. `explorations/coordinator/process-engineering/question-walkthrough-2026-12-25/evidence/15-why-we-work-this-way.md`: section 1.
23. `explorations/coordinator/postmortem-2026-11-16-light-boot/ANALYSIS.md`: summary, sections 1 and 3.
24. `explorations/coordinator/experiment-2026-11-30-unskilled-fable/REPORT.md`: "Decided by the curator".
25. `explorations/coordinator/process-engineering/kaizen-timeline-2026-12-31/evidence/the-boot-since-summer.md`: both answers.
26. `explorations/coordinator/process-engineering/question-walkthrough-2026-12-25/evidence/07-what-a-fact-is-for.md`.
