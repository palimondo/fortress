# The open questions on the morning after climb batch 19, and the review queue: 2026-10-20

All times are UTC. The curator's own time was two hours later.

## The days, from the talk and the files

**Where the asks came from.** A post-mortem of the days when Haiku had run the session had left ten questions to the curator, in one ordered list (`postmortem-2026-10-19-haiku/fable-judgement.md`, D.3). Each was one decision with a default. At 00:13 the curator asked where "all the asks" came from, whether they prepared the next batch, and whether they had missed any (ac7dfd03-86a5). The coordinator gave the list and said that the asks gate later batches, not batch 19 (fc4ffb89-5443). Ask 2, the integer power, got its yes at 00:42 (30d8e5a0-72b5). Ask 3 was taken back before it was put, because its default did not work: a library with 21 type errors left does not compile (76fff693-a8dc). The curator then held the asks until morning (bce62975-77b2) and asked for no "wall off text for breakfast" (d2ff5b39-be7e). The coordinator promised a few lines, then one ask per message (7466672e-384e).

**The morning went wrong over purpose, not over content.** The brief was short (59889d6e-e509). Ask 3 came with a measured diff and was agreed at 05:42, after one good question on where the slip came from (70e00986-7a01, 8a5e0e00-9bc2, 61cadcd1-0bf1). The coordinator then answered "does it fix all we need?" with a list headed by bare counts, "1, 6, 3, 1" (11ca8b7c-33ef). The curator wrote that they now felt "totally in the dark": are these asks information, or do they unblock the next batch, how much time do they take, what is the plan (c7164b92-8ecf). The coordinator gave the goal, the 31 errors by cause, the plan, which asks block what (none blocked batch 20), and 5 to 10 minutes for each ask (f2e263cc-1966). That reply shortened the power decision to "a negative power raises an error", and the curator did not recognise their own decision. They also asked what their answers change: do they correct Haiku, or agree with it (57cee117-923e)? The coordinator restated the rule whole and sorted the asks into four kinds: killed work, questions asked badly or never, choices that landed without being put, and how we work (2642157b-de62).

**From ask 4 to the queue.** Ask 4, whether a list of floats has an order, was answered "as landed", with the question why it was on the agenda at all if it does not touch the distance to the switch-over (8d5a9ca7-f6ad, c2785166-4201). The coordinator explained, and proposed to put asks 7 and 8 on the review list and skip them (ed409f55-3a68). The curator agreed to "later" only if it was said when: "I don't want just have things parked in a list that we never look at." They asked how long the list was and what was on it (08e339b2-bde5). It had 189 open items, 56 consequential and 133 routine, and each batch added 6 to 18. Since 2 October, 70 had closed. The coordinator named the cause: no item says when it must be answered (dd68f4ea-b926).

**The sort.** With the curator's yes (979db37f-b282) an Opus worker gave each item a line "Needed by" (`4968ba966`; worker aa49abd5c9e00bfe9). Ten were stale. Of the other 179, 7 were needed by batch 20, 22 by a named later piece of work, 12 before the switch-over, 9 before microGPT compiles, 1 before it runs fast, and 128 never. The sort also found two items that went against the curator's word and so should have come at once as holds: 43, the team's demos, and 188, which is ask 7 (6ce5ba62-0b06).

**How the items should reach the curator.** The coordinator proposed delivery by need, with the 128 on one page per phase. This stood at the end of a long report and got no answer. At noon the curator did not recall owing one, and asked for it again (205cf687-b552). It was put again as an ask with three options (a915ef3c-73d5). The curator took option 1 for batch 20's items only: "we'll decide later what we'll do with the rest" (a9e2b8d7-c8d3). So the schedule for the other 172 was never agreed. Ask 5 had meanwhile been answered against the recommendation: symbolic operators are checked before the switch-over (4f8c05e6-ae76, P-155).

**The first item broke the walk through the queue.** One of the seven was settled by the answer on the demos. The first of the other six was item 31, the bound on `Vector` and `Matrix` (5991ebcf-a021). The curator called its options 2 to 4 "cargo cult": reversals of landed work that nobody would choose, and no word on what landed or why it was a question (1aa8494d-6884). The second version rested the question on "your rule P-86" (9f0aa7d8-4d18). The curator did not recognise P-86 as their words (795d3fbd-01b6). A scout showed that it was the coordinator's summary of a one-time yes. Three fresh drafts of the ask disagreed. At 16:50 the curator stopped all batches until FACTS and POSITIONS were verified (b178bc78-0cf3). The last message on it that day found that a small decision did remain (4a24a2fd-ee64).

**What came of it.** Asks 2 to 5 were decided (P-153, P-40, P-154, P-155), and batch 20 built two of them, which took the distance from 31 to 5. Items 29, 95, 112, 113 and 165 were not put that day. Asks 6, 7, 9 and 10 were not put either, and were still open on 22 October (3ba2050b-6bbb). The "Needed by" lines stayed in use. The list kept growing, to 256 open items by 25 October, and on 29 October the curator opened it and closed it again: "Backlog for the next 10 years" (822f1227-f09b).

**What a successor should take from it.** Before a row of questions, say what they are for, what each one blocks, and how long they take. Give a question that is put off the point of work that needs it. Put a proposal that needs a yes in a message of its own. Before an item from the queue is put, check its premise against the curator's own words, and ask whether a real choice is left.

# The account held against the days

The account read is `tmp/rewrite/account/10-20-review-queue.yaml`. I checked its course against the talk, and its counts and times against `4968ba966a`, `bd33a2f8bd`, and the briefs and reports of the two workers that it names. I found no wrong fact in it. Agent a1d1a5a67e7258784's report confirms the new points after the landing and the 185 open items.

## What it lacks, the weightiest first

1. **What the answers decided.** The account tells how each question went and not what came out of it. Ask 3 appears only as "one question, which the curator answered". Ask 5 does not appear at all, although the curator answered it against the recommendation (4f8c05e6-ae76), and that answer put a new piece of work, the check of symbolic operators, before the switch-over. None of the decision numbers stands there: P-153 for the power, P-40 for ask 3, P-154 for lists of floats, P-155 for the operators. Somebody who was there misses ask 5. Somebody who was not there cannot get from the account to the decisions.
2. **The default of a prepared question can be wrong.** Ask 3 came from the post-mortem's list with a default that could not work, since a library with type errors left does not compile. The coordinator saw this before putting it, had the ways listed and measured in the night, and put a different question in the morning (76fff693-a8dc, 2642157b-de62). It was the one question of the morning that went smoothly. Beside the question on `Vector` and `Matrix`, which was put from the record unchecked and failed three times, it is the most useful comparison of the day. The account has only the second half.
3. **Where the story of the failed question goes on.** The account rightly keeps the failure on `Vector` and `Matrix` short. But it names neither P-86 nor `reviews/item31-drafts.md`, so a reader who wants to know why the premise was false has nothing to search for.
4. **What became of the list.** The account ends with 185 open items and says that the rest was undecided. By 25 October 256 were open, and on 29 October the curator opened the file and closed it again as a "backlog for the next 10 years" (822f1227-f09b). This lies after the episode's day. One sentence would still tell a later reader that the line "needed by" alone did not stop the growth.
5. **A small thing:** the "07:40 UTC" in the coordinator's reminder was wrong. The proposal went out at 07:23 (6ce5ba62-0b06). The account quotes the wrong time without saying so, and a reader who looks for the message at 07:40 does not find it.

## What it has that is not of these days' matter

Nothing of weight. The passage on the power decision belongs here, since it shows how one case came to stand for a whole decision.

## What it has wrong

No fact. One sentence goes a little too far: that the answers to the seven items "could no longer steer the batch" at the landing. For the demos it could. The push was held on that very question, and the coordinator had offered to put the team's line back (d561c919-fb12). For the other six the sentence holds.

## What it has better than my page

1. **The seven were not really due.** "Batch 20" marked what the batch built on. The batch was launched at 07:07, and the sorted queue was committed at 07:21. Four minutes after the first item went out, the filing gave all seven new points, two of them "never", and nobody told the curator. My page missed this. It is the best finding in the account, because it shows that "needed by" and "put it now" had been mixed up.
2. **Why the proposal for the delivery got no answer.** It stood in one message with two other matters, and was answered at once when it was put alone. My page says this in less detail.
3. **The method of the sort,** with the exact meaning of each point, so that it can be done again.
4. **The holes in the queue:** 55 of the 58 entries for batches 14 to 17 have no pointer into it, and no step of the landing asks for the line on a new item.

## The three questions

**Would somebody who was there find the days again?** Yes. The order, the curator's questions, the causes of the confusion and the stop at 16:50 are all there and true. They would miss ask 5 and what the morning's answers decided.

**What would somebody with the like work do differently because of it?** They would open a row of questions with the goal, what each question blocks and the time it takes. They would write out what a number counts. They would put a proposal that needs a yes alone. They would sort a long list by events of the work, and check that an item is still due before they put it. They would not learn from it to test the default of a prepared question before they put it.

**Grade: 4.** It is true, clear, and in one place sharper than my own reading of the sources. A sentence on ask 3's default, a sentence on ask 5, the four decision numbers, and a pointer to P-86 and the drafts file would make it a 5.

**What in its build brought the gaps about.** The account follows one thread, how questions reach the curator and when, and it is strong along that thread. What the questions were about was treated as the matter of other episodes and cut, but no pointer was left in its place. The `docs` and `commits` fields name only the files and commits of the queue, so the cut content cannot be found from there either.
