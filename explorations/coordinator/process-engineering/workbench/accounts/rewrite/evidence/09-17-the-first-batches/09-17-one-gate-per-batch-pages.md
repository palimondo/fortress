# The days: where a climb's hours go, and one gate for a batch (17 to 19 September)

Written from the talk, the reports and the commits, before the account was opened.

**What brought it up.** A climb is a run in which workers add missing pieces to the compiled path, one rung after another. The climb of eight rungs ended on 17 September after 8 h 37 min. The curator was worried about the time on the clock, not the tokens: are we waiting on clean builds, and is there a quicker way to iterate? A worker should analyse it before the next run (884781ed-8ba1).

**The measurement** (1dd809d0-b66b; `iteration-cost.md`, commit 1ef07c6ed). Of 517 minutes, the full test run ("the gate") took 130.5, a quarter. `ant compileAll` took about two. 58% of the agents' time lay inside tool calls, 42% was the model thinking. No two of the 36 agents ever overlapped. 41 gate minutes told nobody anything: three runs were repeated because `ant` had been piped through `tail`, and two skeptics gated an unchanged tree again. 417 lookups found out again what an earlier agent had known. The worker priced that at 57 minutes from a correlation; the coordinator marked the figure as a ceiling.

**The plan.** The curator asked whether the rungs depend on each other and could run in parallel (e0b259e8-71fb). Mostly they don't, but parallel rungs gain nothing while each ends in a gate that fills all four cores. So the gate leaves the rung: each rung works in its own worktree and runs only its own test and its ladder subset, the rungs are merged, and one gate checks them all (cf91b029-f9ce, 2af0e7ff-6f4f, 21874c29-3f6a). The curator had meant the test suite all along, and asked for only the affected tests to run (8ca98702-7618). The coordinator answered that nearly every compiled test depends on the prelude.

The curator had the plan written and attacked by an independent worker (0e133d42-ec03). The attack (48e16ab3-3f0b) found:
- Only two agents run at once on this machine. That limits the width, not the size of the batch (e8975eea-bb41).
- A new worktree starts with a cold cache, 145 s, and a symlinked build silently uses the main tree's caches.
- The record files conflict in every pair of rungs, the sources in none of 21.
- The honest saving is 58 minutes for eight rungs (77.6 to 19.4), not 111.

Three corrections came from the curator:
- "The suite stays green" was about writing the failing test first and keeping it for good, so one gate per batch is in line with it (850e7deb-f2d7).
- The skeptic does not get weaker, since it judges the change and the gate checks the interactions (afb9cb68-abdc). The evidence agreed: 25 gate runs, none red, and no objection of a skeptic rested on a suite failure (c96d74f5-369e).
- A red gate is diagnosed and repaired on the merged tree, not bisected (c61064a7-8e2a).

The plan's own guess for eight rungs was "about two hours", marked as an estimate (`batched-climb-plan.md`, section 9).

**The first batch: two repairs** (cf4a3e5f-8f79). The coordinator first launched workers by hand, then kept merge, review and gate for itself. The curator objected twice: these are stages of the script (58b49fbe-a65c, e7897bdb-ea2d). That run was lost with its container (83b0cf54-8c67). The next one was cut by a restart of the machine after 25 minutes; pushed `wip/` branches saved the work (78db2f7b-8466). The relaunch took 3 h 55 min (0a5f65ad-66ee). The review measured 235 minutes, where the old loop would have needed about 150 for the same two rungs (71d73dc3-5485; `repair-batch-review.md`). The gate fell to 5% of the clock. The time went into deeper work (2.3 times the calls per rung, 68 probe programs), a judge and a second round after one refusal (59 minutes), and the stages gather, review and commit (45 minutes). In return the specification was read, and decisions were named.

**The second: climb batch 1, four rungs.** A message of the curator's that arrived during a check-in killed the first launch after 31 minutes, and the coordinator had just called it healthy, from the branches alone (a22a3e04-2c62). The relaunch took 3 h 11 min, with a gate of 830 s (3b6e5bbd-0962). That is about 50 minutes a rung against 65 in the climb (my division; the rungs differ). One agent ran alone for 55% of the span.

**What came of it.** The coordinator wanted to change which agent gets a free slot, since a skeptic had started 42 minutes after its rung ended. A reviewer replayed the batch: 128.7 minutes as run, 128.4 with the change. The refused rung sets the length, and 71 of the 111 lonely minutes are the serial tail of gather, review, gate and commit. So the change was dropped, and the gate now runs beside the review, about 15 minutes less a batch (f7b88309-9b45; `process-decisions-review-1.md`). The curator could not take in the text and gave a "go" to a plain version (d18ec6b7-2330, 893e4b94-e79c; `POSITIONS.md`, 24a7da450). The script was changed the same day (a0fcf0a96). Batch 2 ran on the 20th.

**What I would tell a successor.** Moving the gate out of the rung did what it promised, and the clock still did not fall as hoped, because the gate was only a quarter of it. What is long now is the refused rung's chain and the serial tail. Measure before changing the order of the work, and replay a proposal on the last run's times.

# The account, held against the days

I checked the numbers against `iteration-cost.md`, `batched-climb-review.md`, `repair-batch-review.md`, `process-decisions-review-1.md` and FACTS as it stood on 19 September. I found no wrong number. What follows is what the account lacks or says loosely, the weightiest first.

## What it lacks

1. **The curator's ruling that one gate per batch is allowed.** The attack found that the plan broke an order of the curator's, "the full suite stays green", if that meant after each edit. The coordinator stopped and asked (48e16ab3-3f0b). The curator answered that the order is about tests: the worker writes the failing test first, sees it fail, and the test stays in the suite for good, in place of a one-off check. One gate per batch is in line with that (850e7deb-f2d7; written into `POSITIONS.md` with 3cbcfffb6). The whole method rests on this answer, and the account does not mention it. Somebody who was there misses the turning point of the afternoon. Somebody who was not may ask the same question again. It would also give step 3 of the method its reason.

2. **The answer to the curator's own question.** Under "why" the account asks why the whole suite runs again for a change that touches one small part. It says that this "was cleared up", but not what the answer was. There were two parts. Within the compiled tests a selection hardly works, since nearly every test depends on the compiler's prelude (33f865cc-0386). Between the two suites it does work: a survey of the same evening found that a batch may leave out `ant testSystem`, about 148 seconds, if it changes only the eight library files of the compiler and meets three further conditions (`next-climb.md`, section 5, commit 18e4b0c51). Both batches had Java in them, so both ran the whole gate. A reader with the like work before them would look for exactly this.

3. **What the longer time bought.** The account counts "30 for deeper work" and gives only the number of calls. By the same review, the chapters of the specification were opened in 56 of 955 calls against 7 of 1,638, and 22 decisions were named as such against none. The skeptics wrote 38 probe programs, and the refusal of the first repair came from such a program. Without this the repair batch looks like a plain loss, and a reader could cut the part that was worth its time. One sentence is enough, since another account of these days, to judge by its file name, is about the specification.

4. **The starts that were lost.** The account mentions one killed start, of batch 1. The repair batch had two: one was lost with its container on 17 September, one was cut by a restart of the machine after 25 minutes, and the 235 minutes leave both out. The account adds the 30 lost minutes for batch 1 and says nothing of the kind for the repair batch, so the two are not reckoned alike. The method also lacks the step that saved the later work: workers push each milestone to a `wip/` branch, and a new worker checks what it finds there and goes on from it (78db2f7b-8466, a22a3e04-2c62). The review priced this at 2.5% of the clock. File names show that other accounts tell of the lost container and of the interrupt, so half a sentence in the method would do.

## What it says loosely

5. **Step 3 of the method** says that the worker runs "the few programs that the change can affect". That is not what it runs. The ladder subset is the programs that the missing name had been blocking (`batched-climb-plan.md`, section 3). The programs that a change to the prelude can affect are nearly all, and this is why the gate at the end is needed. A reader who takes the sentence at its word would believe that the rung has already shown that nothing else broke.

6. **"The four rungs are built in two rounds of two"** was the plan's expectation. In batch 1 it came to four rounds, workers first and skeptics after them, as FACTS notes. The account tells of the 42 minutes later, under "not taken", but does not connect the two.

7. **The judge** appears first in a sum of minutes ("15 for the judge who ruled on a refusal"). The method does not say what happens after a refusal: a judge rules, the rung is repaired once, and a second skeptic looks at it. The replay showed that this chain sets the length of a batch. The account gives the replay's two numbers, but not this reason. It is the most useful thing that the replay found.

## What it has better than my page

- The method, as steps with a reason for each. Somebody could set up a batch from it, and my page only tells that it was done.
- How the attack was ordered: check each claim, take the author for an optimist, name the places where a fault is expected. This can be used again for any plan.
- The one kind of fault that only a full run shows, and the cheap search that took its place.
- The care with the comparison. It says that these were other rungs, that nobody reckoned what four rungs would have taken the old way, and that the question stays open. It uses 60 minutes a rung for the climb, without the first reading and the final run. That is fairer than my 65.
- The last part, "open", says plainly that the changes of 19 September had not been tried.

Nothing in it belongs to other days or another topic.

## The three answers

**Would somebody who was there find the days again?** Mostly yes: the measurement, the attack, the skeptic question, the refused bisecting, both batches and the replay are there and right. They would miss the question about "the suite stays green" and its answer, and the answer to their own question about running fewer tests.

**What would somebody with the like work do differently because of it?** They would take the gate out of the single change, copy the build folder and not link it, keep the shared record files away from the workers, have the plan attacked with a sharp brief, and replay a change of schedule on measured times before building it. They would not promise a faster climb. They would not learn that part of the gate can be left out for some batches, nor that the refused rung and the serial tail are what to shorten next, unless they put the scattered numbers together themselves.

**Grade: 4.** It is correct and useful, and needs a few sentences and not a new text.

**What in its build brought the gaps about.** The account is sorted by headings (wrong, why, method, test, not taken, worked, open), and each of them asks about the way of working. A ruling of the curator's that permits the way has no heading of its own, and so it fell out. A question that was raised under "why" was answered two hours later in another report, and no heading leads back to it. The reason for the length of a batch is spread over "not taken" and "worked", so that neither states it.
