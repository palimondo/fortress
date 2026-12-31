<!-- Evidence of WALKTHROUGH.md, 25 December 2026. The question: Which of the facts that came in have changed what a later worker did? The report as a copy of the coordinating session gave it, without the pointers to local files, then its working notes. -->

**Later corrected: that facts on how something works go unused more often does not hold once the used ones are set beside them (08). The step from the opening to the body says nothing of the design, since the openings are there for the coordinator (07).**

## The report

Task: find out which of the facts that came in since 4 December changed what a later worker did, with the opening and the body of a fact counted apart. Read-only, no commits.

**What I looked at:** the 105 facts born between 4 and 14 December, so each has had at least eleven days. I went through the transcripts of all workers since then: batch workers, skeptics, probes and planners. I left out record upkeep. Then I drew 35 of the facts at random and sorted the traces that my filters left of them.

**The answer for the 35**
- **12 shaped later work.** For example:
  - One lists what still fails under the one library, and two batch plans took their work from it (F-443).
  - One says where the time of microGPT's step goes, and batch 41 was planned on that (F-489).
  - One gives the cost of a check at every array read, and it was the ground for an option put to the curator (F-520).
- **4 were only cited** as background.
- **19 left no trace in the work.** Workers corrected them or ran past them in a wide search.

So it's about a third. With 35 facts, the true share could lie anywhere between a fifth and a half.

**Which kind did, and which didn't**
- **The 12:** what doesn't work or where it stops, a rule for which declaration runs, and measurements that a choice rested on.
- **The 19:** 11 of them say how something works after we built or repaired it, and 6 are measurements.
- In 6 of the 12, the worker also had the report itself open. There the fact alone may not have made the difference.

**Opening and body** (all 105 facts; 890 cases of one worker meeting one fact)

| What the worker saw | Share of cases | Named the fact later in the work |
|---|---|---|
| Opening only | 19 % | 12 % |
| Part of the body | 40 % | 16 % |
| Whole body | 40 % | 54 % |

- **The body does the work.** For each of the 12 facts, at least one worker who used it had read the body, mostly whole.
- **The opening alone changed nothing that I can see.** I read all 21 cases in which a worker named a fact after seeing only its opening. They were upkeep lists and a few short cites.
- **The step from opening to body is rare.** Of 202 cases that began with the opening alone, 31 went on to the body (15 %). Mostly a worker reaches the body directly, by a number that a briefing or a ledger row gives.
- **The nuance itself:** the parent's context did hold it, in `record.md` ("The opening is there to be found, and the boot shows nothing else of most entries"). My earlier counts today didn't use it.

**How sure this is**
- It's one reader's sorting, and I'm the coordinator's copy.
- I see a use only where the worker names the fact's number. A fact that guided somebody silently counts as "no trace", so a third is a lower bound in that respect.
- I worked from the raw transcripts of the workers, not from the annotations. Those cover only the talk between the curator and the coordinator.

## Working notes

Cohort: 105 facts born 12-04 to 12-14. Workers: 1,083 transcripts from 12-04 on (rungs, skeptics, repairs, probes, planners, reviews), started after the fact's birth; gathers, judges, gates, post-batch reviews and record work left out. From the raw transcripts: the annotations cover only the talk, not the workers. Sample: 35 of the 105 (seed 1225), every naming read; sorted by one reader.
- Shaped later work, 12: F-433 F-443 F-444 F-449 F-466 F-473 F-474 F-489 F-493 F-520 F-531 F-536. The user had worked with the report itself in six (433 489 493 520 531 536).
- Cited as background, 4: F-456 F-475 F-508 F-510.
- Nothing but upkeep or a wide grep, 19: F-481 F-516 F-527 F-523 F-504 F-495 F-437 F-534 F-447 F-484 F-514 F-472 F-482 F-486 F-441 F-515 F-469 F-439 F-471 (11 say how something works after it was built, 6 are measurements; 3 are merged away since).
- Opening against body, all 105, 890 pairs of worker and fact: opening only 171, part of the body 359, whole 360. Named later in its work, upkeep lists left out as far as a filter can: 12 %, 16 %, 54 %. Of 202 pairs that first saw the opening alone, 31 went on to the body. Each of the 12 facts' users had text of the body. The 21 opening-only namings, read: lists of upkeep and a few short cites, no turn of the work.
- Scripts: births.py, ext.py, tab.py, ctx*.py, body.py, cls2.py.
