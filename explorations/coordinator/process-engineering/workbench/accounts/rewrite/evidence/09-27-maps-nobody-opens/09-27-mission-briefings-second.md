# The workers of the climb batches and the project's record, 27 to 29 September

## My own page, written before I opened the account

**What brought it up.** On the morning of the 27th the curator ordered FACTS to be consolidated before each batch starts, because "workers read these and pay the cost", and asked whether that was right (c9c874ee, 6993b49a). The coordinator answered that 11 of batch 6's 18 agents had never opened FACTS (71801c55). The curator was alarmed: the maps, FACTS and INDEX exist so that nobody searches blindly; when did this slip (0e0f1ebc)? The figure was wrong, since it counted only reads of the whole file: 14 of 18 had used FACTS, and INDEX was the real gap (c11448d5).

**The cause.** An archaeology found no single break. The batch script had only ever advised the lookup. Map use had fallen from about 80% of agents to about 30%, and INDEX use to almost nothing, partly before the change of worker model (0626b6e2, 9fac2184). The curator wanted the 80% back (e5e7f436).

**The first remedy and the quarrel about its worth.** The coordinator made a lookup step 1 of every role: a shared global map and the rung's FACTS entries (59583766, 9e0c8d58, b3cab855). The curator proposed something better: the planner, who has the whole map, writes a mission briefing for each rung into the manifest (4cf7ddcb). Two studies followed. One found that the workers' choices were still local, about one escaped miss a rung: the library's own device overlooked, the ledger not searched, a decision on record contradicted (1ca120e2). The other weighed a briefing by the tokens it saves and found it barely worth it (571b5ef5). The curator rejected that measure: agents who find nothing that is on record are "in a dark room with a searchlight", and the point is learning Fortress in context (431f5a05). So relevance decides what goes in, not size, and the briefing grew to hold decisions, ledger rows, rulings, whole sections of the specification, probe notes and precedent code (b30573d7, f6681a97).

**Who decides.** On the way the coordinator had added a standing review, new skeptic checks and a gather rule on its own. The curator stopped that: propose, don't decide (1de9fcd9, 3995ede5).

**Three required questions, refused.** The coordinator proposed that each worker prove in its report how it had searched the library, the ledger and the decisions (f29f06ed, 2c0054d9). The curator refused: "side quests that it's graded on" (30fba54f), "not Java, not Scala, you are in unfamiliar territory", then let it work (e915d598), and without the curator's name everywhere (b5b1a42e). The neutral wording landed as `2bfe8f0555`. The three checks went to the skeptic, who examines the result (a5787969).

**The way back.** Batch 6's review found that PLAN held one of its eight open questions. The curator approved that every role returns its open items in a field and the gather files them in PLAN (1f497118, 86561999, `e840949598`). An older case of the same gap: the numeral question had sat in ledger row 79 and was never put to the curator (0c7d567d).

**What the batches showed.**
- 6b had the lookup but neither the new wording nor the filing (62d9c07f). From batch 7 on, all rung workers and skeptics read their briefing (cc8143fe).
- The process review of 6b, 7 and 7R (62c5f173, `reviews/process-review-6b-7-7R.md`): searching stayed at about a quarter of the cost, and the briefing added 9%. A worker's briefing was 54K tokens, not 29K. 5 of 17 misses were of something printed in the agent's own briefing. What helped were the skeptics' new checks, 12 of 17 caught against 6 of 20 before. Of 15 points that only the later review found, about 12 were routing.
- The curator asked what cures the misses of briefed facts. The answer was honest: nothing proven (cd24532d, 1da5e3f1). Each item was to say why it is there, and briefings were to shrink if that failed. The misses went on in 7C (3 of 7), 6.5, N and 6.5b, so it stayed unproven to the end. INDEX stayed near zero, because the briefings held no key for it.
- The curator took the review after every batch, as one combined pass that also checks the routing (cd24532d, 1ae52c73).
- Re-measuring: a brief that said "verify, do not trust" sent a worker to measure again what was on file (038e8b28, 2503c678). Since then a brief hands over findings to cite and names the one new thing to measure (de918828, `75b87fee39`). Rungs take the landed gate's tables as their "before".

**Where the way back failed again.** Batch 6.5's gather filed item 30 as "no default on record", though the curator had settled most of it an hour before. The coordinator took the line at its word and spent a clean worker and a Fable judgement on it; the curator noticed (73e56c95, 9c0c0759). Since then a new PLAN item is checked against POSITIONS and INDEX's notes before anyone calls it open. On the 29th the coordinator launched 6.5b before batch N's results had been folded into FACTS, because it followed its own shortened boot note; entries with false titles stood there (a4fce18a, fb2353d6, 28941d07). The steps after a landing are now written in order in the manual.

**The end.** On the evening of the 29th the curator held everything until FACTS and POSITIONS were consolidated, since the briefings cite them, and defended INDEX against being cut to a token target: it tells people where to look (0999afdc, e9160067). The INDEX check then found 14 notes without a line (7e03a02a). Both files were consolidated by relevance, not size (3548537f). The post-mortem's new batch practice kept the briefing as step 1, and 7b was launched on it at 22:52 (6aa71558).

**What I would tell a successor.** Put into the worker's first step what the record holds for that very task, chosen by somebody who knows the whole, with a line on why each piece is there. Don't make the worker prove that it read it. Let somebody else hold the result against library, ledger and decisions, since having a fact is not using it. And at the landing check every open item both ways: does it have a place in PLAN, and is it perhaps already decided?

## The account, held against the days

I checked its figures and quotations against the talk, the reviews of batches 6b to 6.5b, and the script at several commits. Nearly all hold, including those that it computed itself: 8 of 24 and 16 of 50 mistakes about something in the agent's own briefing, 5 of the 16 misled by the reason line, and INDEX reaching one of 28.

### What it lacks, weightiest first

1. **The curator did order a review after every batch, one day later.** Step 7 tells that the coordinator added such a review stage on its own and the curator objected. There the matter ends. On 28 September, with the process study in hand, the curator said: "Yes, run the conformance review after every batch", and had it joined with the process measures into one pass (cd24532d-1ede, 1ae52c73-b21e; POSITIONS, 2026-09-28, on reviews after a batch). This pass also checks whether every open item has a place in PLAN. The case for it was that about 12 of the 15 points which only the later reviews had found were items without a place (62c5f173-fb8e). So it is a part of the way back, and the account's own `outcome` and `open` lean on "the reviews" without saying where they came from.
   - The one who was not there takes from step 7 that the curator does not want such a review, which is the opposite of what holds.
   - The one who was there misses the turn from "my call" to "after every batch".
   - Repair: one or two sentences after step 10.

2. **Bringing FACTS up to date before each launch was decided, and then missed.** The account opens with this wish of the curator's and never says what became of it. It was made a rule on the 27th and kept for the next batches. On the 29th the coordinator launched batch 6.5b before the results of batch N had been folded into FACTS. It had followed its own shorter boot note and not the rule, and at least one entry had a title that was now false on both paths. The curator noticed (a4fce18a-b262, fb2353d6-2bd9, d5feaa59-3e1a, 28941d07-4071). Since then the manual holds the steps after a landing in their order, and says that a boot note's shorter list does not replace them. Step 12 tells only of the evening, so it reads as if FACTS had first been brought up to date then. A coordinator with the like work would profit from this case more than from most of the figures.

3. **What a brief says about findings on file.** On the 28th a brief with the words "verify, do not trust" sent a worker to measure again what a rung had measured hours before. The curator had the rule written: hand over findings to be cited, and name the one new thing to measure (038e8b28-60da, 2503c678-183f, de918828-5c79; `75b87fee39`). From the same day a rung takes the tables of the last landed gate as its "before", after four rungs had spent 87 minutes on repeating them (1da5e3f1-346e). This belongs to "what they take from the record". The first worker was not a batch worker, so another account may tell it. If one does, a pointer is enough.

### What it has wrong

4. **Step 11: "cost 0.7M tokens before the curator noticed".** The curator's remark was sent at 19:53:17 and read at 19:54:33. The worker's list was done by then (0.40M), but the Fable judgement (0.30M) had only just started. The coordinator offered to stop it, and the curator let it finish (494f1b9d-d326, 73e56c95-6632). So 0.7M is what the case cost, not what was spent unnoticed. The step also leaves out that the coordinator had put the question to the curator as open and got a yes for the judgement. That is the real harm: a settled question went back to the one who had settled it.

5. **The last sentence of step 9 is hard to read.** "On the condition of the changed proposal that nothing waits for a missing line" means: the coordinator had changed its proposal so that no batch waits for such points, and the curator accepted that. As it stands, a stranger does not learn who set the condition.

6. **"A line of reason beside each entry did not help" is a little too sure.** The shares are equal (a third before, a third after), but the later batches had larger briefings and other rungs, and other reviewers counted. "The share stayed the same" is what the figures carry.

7. **Step 5 gives the 9 percent without its basis.** It came from 8 agents labelled by hand and did not count the ledger and earlier reports as "on record" (84df46e0-265b, which the account names among its sources). A reader who wants to use the figure should know that. The story does not depend on it.

### What it has that is not of these days' matter

Nothing of weight. The details of the extracting tool (parts of 28 KB, 30,000 characters) help only somebody who builds the tool again.

### What it has better than mine

- `briefing` and `filing` say how the thing is made: what the list holds and in what order, why it names places by title and never by line, who reads which part, and what the skeptic does. Somebody could build it again from this. My page only says that it existed.
- It followed the reason lines through the last four batches and found that the line itself had misled in 5 of 16 cases. I had only "unproven to the end".
- It explains why the lists of the rungs were lost: the prompt itself excepted them, "they reach him with the landing", and they did not. I had missed this.
- It shows that the wrong "no default on record" came back in batches N and 6.5b, and why: nobody tells the gather to search POSITIONS.
- It says what became of INDEX: the planners use it now, so a note without a line stays out of the briefings too.
- Step 6 gives the turn of the whole episode, the two readings of the 9 percent, clearly and without blame.

## The three things at the end

**Would somebody who was there find the days again?** Yes, for the 27th almost entirely: the false number, the archaeology, the searchlight, the refused questions, the seven questions that never reached PLAN. For the 28th and 29th in part. The yes to the review after every batch and the launch before FACTS was folded are missing, and both are things that the curator said and would look for.

**What would somebody with the like work do differently because of it?** They would write a briefing for each task out of the record, by somebody who knows the whole, and not hope that a pointer is followed. They would not make the worker prove its search, but have another one check the result. They would write beside an entry what to check in the rest of it, and not only what to take. They would give every open point a field that a stage carries on, and hold it against the decisions before calling it open. On two points they would go wrong or unwarned: they would think that a standing review after each batch was refused, and they would not know that a launch can overtake the upkeep of FACTS.

**Grade: 4.** Sound, exact and useful. It needs two short additions (1 and 2) and one corrected sentence (4).

**What in the way it is built brought the gaps about.** The course follows one thread, the coordinator's proposal of the 27th with its parts, and closes each part where it was first answered. The review stage was answered on the 27th with "propose, don't decide", so its later yes has no step to stand in. In the same way the wish about FACTS serves only as the occasion in `matter`, and nothing at the end asks what became of it. A last look at each thing that `matter` and `course` open, with the question how it stood on the last day, would have found both.
