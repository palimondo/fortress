# 25 December: the workers of climb batch 46, their finished patches, and the rounds of checks

## What these days were (written before the account was opened)

**Before.** On 23 December the curator had asked why rungs whose patch was finished were not short. The answer (`e75a6dcd-3ab8`): batch 41's workers had run whole suites for 66 to 109 minutes because our instructions said so. The coordinator proposed to move the skeptic's attack in front of the launch, into the rehearsal. The curator refused and gave the division of work (`fb5b4c77-42bb`): the worker "creates the test, sees it fail, applies the patch, sees it pass, and then if the skeptic finds issues with it and fixes it, that's its role". The coordinator answered "Decided", and named as the only change that the repeats stop (`892e6ddd-6449`). The role file `batch-roles/rung-patch.md`, written that evening, forbade the repeats. It did not say that the search for faults is not the worker's.

**The batch.** On 25 December the curator put the probe session's ten finished pieces at the head of the queue (`fc962b65-7e95`). They became nine rungs. Before the launch a whole gate and two extra readers found 11 faults. The plan, `CLIMB-BATCH-46.md`, quoted the curator's sentence, but only in its section on cost. It gave every rung a paragraph "Where to look", which worker and skeptic both read. Fable's review had said of five of the workers: "Their job is apply, fail, pass, report." The curator gave the go at 13:45 (`53343182-a989`), and the batch ran from 15:43.

**The question.** At 20:16 the coordinator reported all nine pieces built (`65a3093b-7eaa`). At 20:54 the curator asked (`4e2a4a5d-c089`): "These all had patches ready. Why is it taking them almost hour per worker rung?" The curator suspected whole suites again, "Against my orders?", and asked for a trace of where the process broke.

**The first answer** (`0fc9149c-ee37`, 20:58, from a clone's report, agent `a6f2f00f635280fd0`). Nobody ran a whole suite and nobody was told to. A worker took 54 minutes on average. The patch was on and its tests green after 11 to 19 of them. In the rest the workers looked for faults with programs of their own; six of nine found and mended some, and three ran wide checks. The coordinator called this the skeptic's job done twice. It named the chain: the curator's word, only half of it in the role file, "Where to look" in the plan, and Fable's warning, which it had read and passed over. Commit `4cf165b7bc` mended two texts: `rung-patch.md` ends the job at the green tests and leaves the search to the skeptic, and the manual keeps "where to look" out of what workers read. It came too late for this batch.

**The second question.** At 23:02 the curator quoted that answer (`2536cfad-1009`): "So, we'll now have 3 rounds of QA on this. It should be studied whether skeptics still find something", and also what the workers found that the probe session's workers had missed.

**The second answer** (`d8316158-c962`, 23:05, from agent `a21815e773503926b`). There were five rounds: each probe worker on its own piece (not counted), the trial merge (4 faults), the gate and two readers before the launch (11), the workers (14), the skeptics (29, in all nine rungs, 21 of them brought in by the pieces). The skeptics found about four more in each rung that a worker had already searched, and different ones. The price per fault was near equal, 26 minutes against 33. What got through were rare combinations that no test covers; random programs found many. So the coordinator took back "the same search twice" and doubted its own mend of two hours before. The clone's report adds what the message left out: of the workers' 14 only seven came with the pieces, and a worker's own mend had once turned a crash into a compile that says nothing and ends with 0.

**How it ended.** The curator did not answer this message and went on to the facts at the boot (`cd7109a6-022d`). The mend stayed, with its doubt. Two questions stayed open: whether the skeptics alone would have found the workers' 14, which only the next batch with finished patches can show, and why pieces leave the probe session with so many faults, when until the trial merge only their builder checks them. Batch 46 landed whole at 00:19. Its review found no fault that the batch had brought and not written down, and said that the skeptics "earned" their cost. No batch has run since, so nothing has been tested.

**What I would tell a colleague.** A finished patch is not a checked patch. The worker applies and shows, the skeptic searches, by the curator's word. A word of the curator's has to stand in the text that the worker reads, and not in the plan's section on cost. "The same work twice" is a claim to count before one mends by it: here the count came two hours after the mend and spoke against its reason.

## The account held against the days

I checked its numbers, names and commits against the two clones' reports, `before-the-launch.md`, three of the skeptics' reports, the plan at its commits and the messages. Nearly all of them hold. The points below are in order of weight.

**What it lacks**

1. **How the batch ended.** The account stops at "At the day's end the batch had not landed". It landed at 00:19 UTC, about three quarters of an hour after the last message that the account draws on (`94781862-6aa5`), with all nine pieces. The post-batch review ran some 1,900 old programs and about as many generated calls. It found no fault that the batch had brought and not written down itself, and said of the skeptics' cost that they "earned it: they mended 29 faults in finished pieces" (`reviews/batch-46-review.md`, sections "For the curator" and 6). The account's whole question is whether so many rounds pay, and this is the last part of the answer: what got past all five. The reader who was not there is left with 43 faults and does not learn that the last search found nothing new of the batch's. One sentence would do it.

2. **The curator's own words.** The only quotation in the whole account is Fable's. Two sentences of the curator's turn the day: "These all had patches ready. Why is it taking them almost hour per worker rung?" (`4e2a4a5d-c089`) and "So, we'll now have 3 rounds of QA on this. It should be studied whether skeptics still find something" (`2536cfad-1009`). A third is the order that everything hangs on, "creates the test, sees it fail, applies the patch, sees it pass, and then if the skeptic finds issues with it and fixes it, that's its role" (`fb5b4c77-42bb`). They are retold correctly, but somebody who was there would look for them first. The retelling of the second also loses its tone: the curator was dismayed that the same thing was checked three times, and the count then answered that dismay.

3. **Why the curator's order was in the plan and still did not work.** The plan did quote the sentence, but only in its section on cost, which no worker reads. The first clone says so. The account says that the role file held half of the order and that the paragraph "Where to look" sent the workers searching. It leaves out that the right words stood in the same document, in the wrong place. For somebody who writes the next plan this is the most useful detail of the trace.

**What it has wrong**

1. "All of it was mended in the patches" (course, 1). The reader of the methods left four older faults unmended, as expected failures (`before-the-launch.md`, "four more, not mended"). The 11 mended faults under `measured` are right.

2. "Three of these finds lay right beside a worker's mend, which had covered one form and missed the next." This holds for two of the three places (the lost casts and the native operations). In the third, the rung that shows every error, the worker's repair had itself made a new fault: a crash became a compile that says nothing and ends with 0. That is the strongest single reason why somebody else has to look after a worker's mend, and the account smooths it away.

**What is not needed**

- The gate's six red lines with their three causes, and the curator's question about tokens at 10:58, belong to the preparation of the launch. They explain how the third round came about, but they take most of the first step, and the hour of the workers begins only after them. Two sentences would be enough. The reader who looks for the workers' hour has to read past them.

**What it has better than my page**

- The remedy did not simply stay for want of an answer, as I wrote. In the night a clone and Fable each held the new text against the curator's words, and both let it stand (`20-what-he-ordered.md`, point 9; `21-fables-reading.md`). My page misses this.
- It gives the figure for comparison, 27 minutes at the median for a worker with a finished patch, against 77 without one. So the reader sees why 54 minutes was a surprise.
- It separates the faults that the pieces had brought from the older ones in every round, which the coordinator's message did not.
- The section on how the skeptics found their faults is the most useful part for later work: random programs that carry their own answer, the same program on old code, new code and the interpreter, errors put in on purpose, and rare forms by hand. My page has one clause on it.
- It sets the curator's two sentences of 23 December against each other, "we can double check it, and then it can go into the run" and the attack "in the run, as today". It names the open question that follows from them.
- It says what the rule rests on now: the curator's order, and not the reason that was first given.

## The three questions

**Would somebody who was there find the days again?** Yes, in the order in which they went: the surprise at the hour, the trace, the mend, the second question, the count, the doubt. They would miss the curator's own sentences and the landing.

**What would somebody with the like work do differently because of it?** They would keep hints on where to look out of the text that a worker with a finished patch reads. They would keep the skeptic, however many rounds went before. They would give the skeptic a generator and a comparison with the old code, and look closely at every place that a worker has just mended. They would count before calling two searches the same work. At the next batch with finished patches they would count what the skeptics find alone. They would not learn from it that an order has to stand in the text that the worker reads and not elsewhere in the plan.

**Grade: 4.** It is correct in nearly everything, it tells the chain, and it would change what a reader does. Before it is final it needs one sentence on the landing and the review, the curator's two questions in their words, the two corrections above, and a shorter first step.

**What in the way it is built brought the shortfall about.** The limit of the account is the calendar day, so the landing 19 minutes after midnight counts as another day's matter, although the topic's question is answered only there. And the text retells every message in one even voice. That makes it clear, but the two questions that turned the day look like any other step.

One note on my reading: a search in the talk also showed me a message of 31 December about the accounts in general, and another a line of `HELD.md` on this topic. The brief says to leave both alone. I have used neither here.
