<!-- Evidence of WALKTHROUGH.md, 25 December 2026. The question: Why do we write down how something works once we have built it? The report as a copy of the coordinating session gave it, without the pointers to local files, then its working notes. -->

## The report

Task: find out why we write down how something works once we've built it. Read-only, no commits.

**The answer: there is a good reason for it, but the instruction doesn't ask for that reason.**

1. **His reason (24 November).** "If we change something, you need to learn it in context. That's why we have facts" (`c6c2f77d-e20e`). A model knows the team's Fortress. Where ours differs, it would be wrong.

2. **What the instruction asks.**
   - Since the very first batch (19 September, `cb242a2d8c`), every piece of a batch is told to hand in "the FACTS.md line or lines this rung earns". Today it says "The FACTS entry that the change earns" (`batch-roles/rung.md:37`). That is a fact for each piece of work. Nothing there asks whether a model would get it wrong.
   - The worker skill does say to ask what a later worker would get wrong. But only the fact's own author asks that.

3. **His question is asked, but for another text.** Two items further down, the same instruction asks whether Fortress now differs from the team's, "otherwise none, with the reason". That goes into the skill's chapter on how our Fortress differs. The chapter's own test found a new correction in only 3 of 16 landings.

4. **So many facts record that a surprise is gone.**
   - Examples: an error now arrives with its right message (F-481), a whole array now prints (F-482), a type's name used as a value is refused (F-472).
   - A test usually holds that already: 101 of the 110 facts from batches since 4 December name one.
   - By title, 54 of the 110 say what a program sees, 44 how the compiler or walk does it inside, and 12 concern the build, the suites or measurements.

5. **This was known.** On 24 November he asked "what produces a fact like this?". The trace of F-63 found this very instruction. I told him at 14:11 UTC: "Batch briefs ask one entry per rung and nothing later sorts entries by subject." Splitting and merging came of it. The instruction stayed, and the rewrite of 23 December (`e26f6a9bd4`) carried it over.

**A correction to what the parent told him.** "One kind of fact stands out" doesn't hold.
- In the sample of 35, 19 facts say how something works that we built. 6 of them shaped later work, about a third. Of the other 16 it was also 6.
- The earlier count looked only at the unused facts and didn't set the used ones beside them.

**What seems to part them instead (a hint, few cases):** the built facts that got used sit where work was still open. They name 4 open gaps in the middle, the unused ones 1.

**By the right reader, the planner:** of the 76 facts from batches up to 42, 24 are named in the plan or briefings of a later batch, again about a third. Facts about the inside do no worse there (10 of 28) than those about what a program sees (13 of 45).

**How sure this is**
- The instruction's history and his words are read at the source.
- The sorting by title is one reader's, mine.
- "Named in a plan" shows only that somebody reached for the fact, not that it helped.

**What this leaves open:** once something works the way anybody would expect, what does the fact still tell the planner that the test doesn't?

## Working notes

- The curator's reason: c6c2f77d-e20e (11-24 17:29), "If we change something, you need to learn it in context. That's why we have facts." Also 2eb68b05-8293.5 (11-24 13:17).
- The order: "the FACTS.md line or lines this rung earns", in the batch script since cb242a2d8c (09-19, batch 1), by `git log -S`; "the FACTS.md entry this rung earns" since 6a9661477e (10-02); kept in e26f6a9bd4 (12-23) as batch-roles/rung.md:37. No condition stands there. Two items below, "Revival change" asks whether the tree now differs from what a source of the team says, else "none, with the reason": for the skill's chapter, since e020159857 (10-08). The chapter's admission test (tools/orientation/admission.md) asks the curator's question; by record-landing-2026-12-25/REPORT.md, a new correction in 3 of 16 landings since 7 December.
- Known before: postmortem-2026-11-24-record-regrowth/evidence/f63-traced.md, points 1 and 11; told to him 11-24 14:11, dd4efa73-b675.5 ("Batch briefs ask one entry per rung and nothing later sorts entries by subject"), his question fd6b7035-b12d (13:50). What followed was split and merge.
- 110 facts born in batches since 12-04 and standing (batchborn.json), by title, one reader: 54 what a program sees, 44 how compiler or walk do it inside, 12 build, suites, measurements. 101 name a test. 53 name no open row.
- The clone's sample of 35: built facts 19, of which 6 shaped later work (433 444 466 473 474 493), 2 cited, 11 nothing; the other 16: 6 shaped (443 449 489 520 531 536). So 32 % against 38 %: the kind does not part them. Open rows named, median: 4 in the used built ones, 1 in the unused built ones (10 that still stand).
- By the planner: of 76 born up to climb batch 42, 24 are named in a later batch's record or plan folder (visible 13 of 45, inside 10 of 28, other 1 of 3).
- Examples of a repair that took a surprise away: F-481, F-482, F-472.
