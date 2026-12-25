<!-- Evidence of WALKTHROUGH.md, 25 December 2026. The question: How did the process for the record come about that can be called outside a landing, and why did nobody call it? The report as a copy of the coordinating session gave it, without the pointers to local files, then its working notes. -->

## The report

Task: chase the history of the record process that was meant to be reusable and callable outside a landing. Read-only, no commits.

**The main thing: that tool exists, and the parent didn't name it to him.**
- It is the clarity workflow, `explorations/coordinator/tools/record-clarity/`. It has taken facts by number since 22 October and doesn't depend on a batch.
- `delegating.md`, which is read at every start, lists it. `consolidation.md` says when to use it.
- So "the landing wouldn't even take them" is true, but it was the wrong tool to ask about.
- It last ran on 4 December. No call since (searched over all Workflow calls).

**How it came about, in his words**
- **13 October:** done by hand, with scouts and one writer for each group of facts. The file went from 258K to 90K characters. He asked: "wouldn't it make sense to design this as a batch workflow?" (`5e57259e-7cc0`)
- **22 October:** "The process needs to be encoded in the skill so that we can reapply it … If the record starts drifting again." (`5a89c027-142a`) The tool was made that morning.
- **28 October and 1 November:** he wanted it "reusable when needed in the future", and also run after each landing. The landing workflow was then built for another job.
- **24 November:**
  - The two were "supposed to become one single process" (`2a0efcef-38d4`), with two modes: small at each landing, and one "full garbage collection" (`f70c9cb7-9325`).
  - "When we will land in this same situation again in the future, there will be no workflow to run. And we will have to reinvent this wheel again." (`2c099692-ab98`)
  - He also reminded me that it can be called "by naming which facts go in" (`a95e6ede-c5a5`).
- **1 December:** "make sure that the very same things are running on each incremental update" (`b4bc5d41-b37a`).
- **4 December:** the tool got the rules for sorting, merging, splitting and removing (`resort.md`), and ran over the whole file. Those rules say that every later consolidation follows them.

**It does make facts evergreen (4 December, my count by a search pattern)**

| Facts that hold | Before the run | After | Today |
|---|---|---|---|
| a line number of the code | 123 of 348 | 2 of 332 | 108 of 533 |
| a date, outside file paths | 5 | 2 | 19 |
| data on the machine | 3 | 5 | 28 |

- It also removed 154 claims, and fresh readers decided as well as before (419 points against 418).
- The file shrank only from 441K to 434K. The gain is in what the facts hold, not in the size.

**Where it broke**
1. **Nobody has the job of calling it.** The landing takes only a batch's facts. For the others the skill names me or a clone, by hand, and doesn't point to the tool.
2. **The two modes never became one.** The landing doesn't run the re-sort rules. The script that prepares a whole run (who sorts what where) was drafted on 24 November, ran once in a copy, and never moved to the tools.
3. **"Evergreen" is written down nowhere as a rule.** He asked on 24 November whether it was in the briefs. I answered that the skill has the mechanics but not the reason, and offered a sentence. That sentence is in no file today.
4. **Our own instruction brings the machine data in.** The worker skill asks for "the commit and the machine" with every measurement handed over. Outside a landing nothing takes that out again.

**What a run over the 46 side-loaded facts needs**
- A short plan for each group, saying what merges, splits or leaves. The sorting map of 2 December doesn't know the facts that came later.
- Three or four facts first, old beside new, for him to see. That is his rule since October.
- No length limit, and no brief of my own over the tool's. He refused both before.
- Cost, my estimate: 5 to 6M tokens, by 107K a fact on 22 October and 130K on 4 December, tests included.

**How sure this is:** his words are quoted from the messages, found by the annotations' topics and the November collection. I didn't read every marked point on the subject.

## Working notes

- 10-13 scouts, groups of entries, one writer a group, by hand: 258K to 90K. "wouldn't it make sense to design this as a batch workflow" (5e57259e-7cc0).
- 10-22 08:19 "The process needs to be encoded in the skill so that we can reapply it ... If the record starts drifting again." (5a89c027-142a). 08:34 tools/record-clarity/ (d568449911), takes named entries.
- 10-28 23:07 "workflow creation to make this reusable when needed in the future" (c2511074-b44d). 11-01 23:10, 23:20 the same for after a landing (134755c2-c7b6, 7765db5a-f40d).
- 11-02 the landing workflow, built for another job (HIS-WORDS.md, Part 3).
- 11-24 20:46 the two "was supposed to become one single process" (2a0efcef-38d4); 20:49 "two modes", landing and "full garbage collection" (f70c9cb7-9325); 21:28 (e34e8e38-5819); 22:27 "there will be no workflow to run. And we will have to reinvent this wheel again" (2c099692-ab98); 22:52 "parameterized by you by naming which facts go in" (a95e6ede-c5a5); 23:04 evergreen (03fd21cf-c9d6), answer e008fd40-04f3: the reason stands in no skill; my sentence for it was held and never landed (git grep).
- 11-24 record-batch.js drafted (postmortem .../adjustments/record-batch), ran in a clone; never moved to tools. 11-29 paused.
- 12-01 07:25 batch mode and incremental mode, "make sure that the very same things are running on each incremental update" (b4bc5d41-b37a).
- 12-04 the clarity workflow's re-sort mode (resort.md, "Every later consolidation of FACTS follows these rules"), 12 chunks: entries with a code line number 123 of 348 to 2 of 332; file 441K to 434K; 154 claims removed; 418/419 points. Last call 13:43 (--calls 'Workflow(*)').
- Since: line numbers in 108 of 533, a date outside a path in 19, machine data in 28 (2, 5 after 12-04), by one regex on the entries.
- Why the detail comes in: fortress-repo records.md's hand-over asks a measurement's "commit and the machine"; outside a landing nothing takes it out again.
- Needs before a run: a plan.md for each chunk (the map of 12-02 lacks the 201 later entries); 3 or 4 entries shown to him first (e.g. 12.. HIS-WORDS 4.8). Cost: 107K an entry on 10-22, 130K on 12-04 with tests: 46 entries, 5 to 6M.
