<!-- Evidence of WALKTHROUGH.md, 25 December 2026. The question: What is a fact for, between the coordinator and a worker? The report as a copy of the coordinating session gave it, without the pointers to local files, then its working notes. -->

## The report

Task: find out what a fact is for between the coordinator and a worker, from the record parts of both skills, the way a batch is planned, and the curator's words by the annotations. Read-only, no commits.

**What the parent misunderstood**
- It measured workers by whether they go from the bold sentence to the body. Nobody designed that step for workers.
- **The bold sentences are for the coordinator.** It holds them all in its head, so it knows what exists and when to fetch a whole fact.
- **The body is for the worker.** The coordinator picks the facts that a task needs, reads them whole, and hands them over by number in the briefing. A script then prints them whole for the worker.
- So "they come straight to the body, by a number that a briefing gives them" is the design at work. The 15 % says nothing about it.

**His words (by the annotations)**
- 27 September: the worker needs "a mission briefing from the map", "because you have the full map" (`4cf7ddcb-0b70`).
- 7 October: it's the coordinator's job "to surface the relevant project memory records for the worker" (`b12f9cb5-08d5`).
- 13 October: facts and positions "are pointers we are using to coordination with workers. When we are briefing them" (`04810d95-7af0`).
- 30 November, where the bold sentences were decided: the coordinator's session is the only one that is supposed to read facts whole. "Its purpose is to brief workers by reference from these facts." The headers are there "so that it knows when to read what" (`b7a7ea62-2a37`, `bc4dfa5c-8516`).

**What happens today: the chain is broken in the middle**
- **The coordinator** loads the bold sentences but doesn't choose the workers' facts. An Opus planner does.
- **The planner** never gets the bold sentences. None of the ten planners since batch 38 ran the script that prints them. In 97 to 464 calls each, they saw 3 to 23 facts.
- **The planner's manual** lists what a briefing holds: decisions, gaps, specification, notes and library code. Facts aren't on the list (`climb-batch-workflow.md:61`).
- **Facts per worker's briefing** fell from about 2.7 in batches 39 and 40 to 0.3 in batch 44's second run. They stand at 1.7 in batch 46. In batch 44's second run, 8 of 10 briefings held none.

**When a briefing gives a fact, it works.** In 222 batch workers since 4 December:

| How the worker met the fact | Facts | Read whole | Named later in the work |
|---|---|---|---|
| Given by the briefing | 213 | all | 77 % |
| Met any other way | 1,468 | about half | 33 % |

Part of that gap is natural, since a planner gives what fits the task.

**He had asked about exactly this.** On 5 December, two hours after the new start landed, he asked whether the batch had been planned with it, "with loading all the openings and then loading the bodies on demand?" (`81c18265-73ad`). The coordinator answered: "The new regime changes only my own reads", and that planners search as before (`5963afb0-0446`). It told him the gap as a side remark and didn't call it one. No skill says today that the bold sentences are there to pick a worker's facts by.

**How sure this is**
- His words are quoted from the messages. The marks led to them, but I didn't read every mark on the subject.
- The counts on planners and briefings come from the transcripts and launch scripts. The 222 workers are those whose transcripts are still on this disk.
- "Named later" shows a use only where the worker writes the number.

The scripts: `scripts/`.

## Working notes

His words, in order: 37cf5626-61e6 (09-27, a script that gives each rung its subset), 4cf7ddcb-0b70 (09-27, "mission briefing ... because you have the full map"), b12f9cb5-08d5 (10-07, the coordinator's job "to surface the relevant project memory records for the worker"), 0503e90a-6da1 (10-10), 04810d95-7af0 (10-13, "pointers we are using to coordination with workers. When we are briefing them"), 58d92596-c740 (10-13, compressed record in context, more detail fetched when writing a brief), b7a7ea62-2a37 (11-30, "Its purpose is to brief workers by reference from these facts"; headers "so that it knows when to read what"), bc4dfa5c-8516 (11-30, decided: the headers; fetch the full entry; needed for judging the landing and planning the next batch), 6418241e-0df6 (12-05), 81c18265-73ad (12-05, asked whether the planning used it) with the coordinator's answer 5963afb0-0446.

Skills: SKILL.md "Look first whether it is known" (opening, then whole before use); batch.md "Planning it" (the planner gathers the briefing); delegating.md "Point to what is written" (by number). None says that the openings are there to pick a worker's facts by. climb-batch-workflow.md:61 lists what a briefing holds: decisions, rows, specification, notes, library code; facts are not named.

Counts: ../facts-used/planners.py (ten planners, batches 38 to 46: 3 to 23 facts seen, none ran positions-facts.sh); ../facts-used/briefings2.py (facts per rung in each launch script); ../facts-used/ways.py (222 batch workers, transcripts on this disk since 4 December: 213 facts given by the briefing, all printed whole, 163 named later; 1,468 met otherwise, 481 named).
