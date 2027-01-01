# The review of a batch's plan before the launch, batches 14 to 16 (14 and 15 October 2026)

## The days, from the sources

**What brought it up.** A climb batch is a run of several repairs ("rungs"), each built by its own worker. Its plan is called the batch record. The batch manual says that an Opus worker drafts the record and one Fable reviewer edits it in place, and batches 6 to 13 ran so. On 13 October the curator was about to leave for the evening. He did not want a Fable review of the new record store and the skill outline, because Fable "always puts in like stupid ideas like keeping everything the way it was before", and he allowed Opus checks instead (01df8cd2). That night the skill writer turned this into a standing rule in the coordinator skill: "An Opus worker is enough for a check". The coordinator closed the held point without comparing the rule with his words, and then gave batch 14's record to an Opus reviewer only.

**The correction.** At 00:15 on 14 October he gave the go for batch 14 and asked whether Fable had reviewed it (4418bf34). The coordinator said no, and cited his own word as the reason (3a4cdab0). He answered: "No. Let Fable review the batches. That was objection against Fable's conservative being the spoiler of the previous record consolidation effort. Not a blanket waiver" (830987d4). Fable then reviewed batch 14's plan after the Opus review, and the batch launched at 00:52. At 05:29 he found the sentence in the skill and asked where it came from (054103be). The coordinator traced it and named two oversteps: the writer widened his instruction, and the coordinator acted on the widened version (833d60fa). The skill was repaired at 11:43 (`cb9213556`): one Fable review reads each batch record before the launch, and the remark on Fable's conservatism now stands only under the consolidation of the record.

**The double review.** For batch 15 the coordinator repeated the accidental pair, Opus and then Fable. At 10:33 the curator asked whether this was new, what it cost, and whether the two found different things (b50e43b6). The coordinator said that it was its own doing and not the process, and that one Fable review would do from batch 16 on (a9f440fa). He then asked whether the scouting by Opus made Fable's review cheaper, since that might be worth keeping, and suggested a worker to measure it (14b58ef4). A Sonnet worker read the transcripts of batches 6 to 15 (`--report aa24fc31680badccd`).

**What was measured** (tokens written; 1f2a63e7, HELD.md at `b52799031`):

- Fable alone, ten reviews: median 486K, 11.5 changes.
- Opus first, two reviews: 495K and 473K, 12 and 10 changes. The re-check of batch 14's amended plan brought that Opus worker to 1.10M; 496K of this was its context written to the cache again after a pause.
- Fable after Opus: batch 14, 385K and 6 changes; batch 15, still running at 698K when it was reported.

The coordinator concluded that scouting saves nothing and that two reviews roughly double the cost. It added that a Fable token counts three to four times an Opus token against the limits, so Opus alone would cost about a third, and that whether Opus could take the review was the curator's call. He did not take that up in these days.

**What the figures hide.** I read the transcripts again. Batch 15's Fable review ended at 722K with four changes and a header line, and 356K of that was one call that wrote the whole context to the cache again. Batch 16's has the same: 677K, 305K of it in one such call. Without these calls the three Fable reviews of these days wrote 385K, 366K and 372K. So "already above Fable's usual cost" was an accident of the cache and says nothing about scouting. That scouting does not save reliably still holds, since batch 16's Fable review, alone, cost the same as the two scouted ones and made 13 changes. The coordinator also left out of its answer that Opus read about ten times as much from the cache (63M and 75M against a median of 6M), so "a third" counts only written tokens. The boot note gives batch 16's review as 0.42M; the transcript gives 0.68M.

**What the reviews found.**

- Batch 14, Opus: the library has four declarations that the self-type rule would refuse and that the plan had missed; and the coordinator's own widening of that rule was unsound for objects.
- Batch 14, Fable, on the corrected plan: the widened rule needs an environment that the compiler pass does not get. The landed code gives it one (`reviews/batch-14-review.md`, line 121). Also a test that would have stayed red after a right repair.
- Batch 15, Opus: ten corrections, and one call that reads past the letter of the curator's decision P-48. Fable: four small precisions, no blocker.
- Batch 16, Fable alone (01:38 to 02:11 on 15 October, launched because one review still fitted the week's limit; 9111181f, 48788e86): 13 changes. It cut row 697, whose repair would have made the interpreter refuse every `SUM`, and it kept `Maybe` values in `if` conditions because two of the team's tests use them. Both held in the run.
- What batch 16's Fable review let through: it agreed that question Q1 was the curator's, and did not say that the deciding fact, whether the library uses the shape, was unmeasured. The curator asked for exactly that (ebaec4dd). The probe also corrected a sentence that the review had added to the plan, that the compiler's library declares no abstract functional method.

**What came of it.** The process is back to one Fable review of each batch record, and batches 17, 18 and 19 had it. On 16 October the curator asked once more whether Fable's review was behind them before batch 16 started (b9d8690d). The costs of preparation stand on the held list as something he wants to understand, not to change. For batch 14 they were 2.7M beside a run of 4.82M, for batch 15 about 3.65M beside 4.44M.

---

# The account held against the days

The account tells the same story as my page, in the same order and with the same turning points. I checked its figures, its commits and most of its findings against the transcripts and the reports, and nearly all of them hold. The points below are in the order of their weight.

## What it lacks or has wrong

1. **"About a third of the cost against the limits" stands unquestioned, and it is the one figure on which the open question turns.** The coordinator said it (1f2a63e7), so the account reports it faithfully. But it compares written tokens only. The worker who measured also reported that Opus read 63M and 75M tokens from the cache, against a median of about 6M for Fable, and the held list kept this ("its cached reads about ten times Fable's", `b52799031`). The coordinator did not tell the curator, and the account does not say it either. The difference is large. At the list prices in `week.py` (of December, output left out) batch 15's Opus review comes to about 15 dollars, batch 14's Fable review to about 6, and batch 16's to about 10. How much the limit counts for a cached read is not published, so nobody knows that Opus is cheaper here. Somebody who takes up the open question from this account would start from a saving that may not exist. The account needs one sentence in "cost" with the cached reads, and one in "open".

2. **Batch 16's corrected figure is missing.** The account says that 256K of its 676K were a context written again, and then gives corrected figures only for the other groups. Corrected, it is 421K with 13 changes. This is the best comparison there is, because it is Fable alone, in the same days, on a plan of like size. It stands beside 385K and 416K for Fable after Opus, and it supports the account's "little or nothing" better than the median of 440K does. A reader can work it out, but is not told that it matters.

3. **The question that batch 16's review let through is not told.** The plan asked the curator whether the checker may refuse a certain shape of object. The Fable review agreed that this was the curator's to decide, and did not say that the deciding fact, whether the library uses the shape, had not been measured. The curator asked for that fact at once (ebaec4dd), and a probe and a detour followed, at about 1.7M tokens (`reviews/q1-abstract-sibling-detour.md`). The account mentions the probe only for the review's wrong sentence about the compiler's library. For somebody who briefs the next reviewer this is the more useful of the two: the reviewer should also check whether each question for the curator has its deciding fact.

4. **The title gives one cause for two things.** It says that the remark became a rule, "so batches 14 and 15 got an Opus review as well". For batch 14 that is right. By 15's time the curator had corrected the remark twice, and the second review came because the coordinator copied the pattern of batch 14. The course tells this correctly, but the title is what a reader sees first in a list.

5. **A small one: the cause of the second writing is given as known.** The account says that a worker's cache "runs out during a long step". In the transcripts the pauses before these steps in the Fable reviews last from about one and a half to a little over three minutes, and an agent's cache is held for five by `week.py`. Only the pause of 16 minutes in batch 14's Opus worker explains itself. The correction of the numbers is right all the same.

## What it has better than my page

- **The corrected costs.** I took the whole step of 356K out of batch 15's review and got 366K. Only 306K of it was old context, so 416K is right, and likewise 421K and not 372K for batch 16. That also explains the 0.42M in the boot note, which I had called a contradiction. The account also corrects the earlier reviews, which I had not done.
- **How the remark lost its reach.** It follows the loss step by step: the note on the held list no longer said that it was for one night, and the line directly above the new one still gave the plan reviews to Fable. It also says that the curator was told only of "a reviewer". I had the chain, but not these places where somebody could have stopped it.
- **The two causes in "outcome"**, a remark that lost its reach in a note, and a step of the work changed without saying that it was a change. Both are drawn from the events and not from a general view.
- **The warning that a review can be wrong too**, with the reason: it searched two files and not the api file beside them.

## What is not of these days' matter

Nothing of weight. The evening of 13 October is needed, since the remark fell then.

## The three answers

**Would somebody who was there find the days again?** Yes. The curator would recognize the question in passing, the "No", the find in the skill next morning, the question whether the double review was new, and the thought that the accident might be a gain. They would miss only the question of batch 16 that was put to them without its deciding fact.

**What would somebody with the like work do differently?** They would have one Fable worker review the plan and add no Opus review before it. They would not read a remark about one job as a rule for others, and would say so openly when a step departs from the manual. They would take out a context that was written twice before comparing costs. They would not learn that the cached reads may turn the comparison of Opus and Fable round, and could propose Opus alone on a saving that nobody has shown.

**Grade: 4.** The story, the findings and the lessons are right and usable. It needs two or three sentences, not a new writing.

**What in its making brought the gaps about.** The account follows the messages, and the cached reads stand only in the worker's report and on the held list, not in what the coordinator said to the curator. Its "open" part repeats the coordinator's offer without holding it against the "cost" part of the same account. And it takes "what a review finds" as a list of its corrections, so what a review passed without remark has no place in it, unless a later probe named it as a mistake.
