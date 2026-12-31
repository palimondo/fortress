# The workers of the climb batches and the project's record, 27 to 29 September

## The days, written before the account was opened

**What brought it up.** Early on the 27th, during batch 6, the curator asked for FACTS to be consolidated before each batch, "as workers read these and pay the cost" (c9c874ee-488b), and asked whether he had the costs right (6993b49a-9bde). The coordinator answered that 11 of the batch's 18 agents had never opened FACTS (71801c55-d8c5). The curator was alarmed: using FACTS and INDEX instead of searching blindly was one of his earliest interventions (0e0f1ebc-3265). The figure was wrong, since it counted only reads of the whole file. 14 of the 18 had used FACTS, mostly by a search for the entry their brief cited. The real gap was INDEX (c11448d5-e9a6).

**Why it had slipped.** A worker dug through the transcripts (0626b6e2-839b). No script had ever made the lookup a required first step. It was advice ("read the parts your task needs"), and the advice faded: the map from about 80% of agents in the repair batch to about a third in batches 5 and 6, INDEX to almost none. The change of the workers' model from Opus 5 to 5.5 explains only a part, since batch 2 had already fallen (9fac2184-c49b). The lessons had been written where only the coordinator reads (027c3522-2aea). The curator wanted the 80% back (e5e7f436-fc4a). He also said what the record is for: early workers made local decisions, and the map was to give them the whole territory (3d3e669d-b254).

**From one lookup for all to a briefing for each rung.** First a step 1 was built that gave every agent the shared global map and its rung's facts, about 20K tokens (b3cab855-6237). The curator asked for a "mission briefing" instead, an extract that the planner writes into the manifest for each rung, and for two studies: what workers spend on searching, and whether they still decide locally (4cf7ddcb-0b70). The studies found:
- About one local miss per rung still escaped every check, always of the same kinds: the library's own way overlooked, the ledger not searched, a decision on record contradicted (1ca120e2-9c20).
- Only 9% of the searching found again what was on record, so the shared briefing "costs more than it saves" (571b5ef5-6d37).

The curator rejected that second argument. Little overlap means that the workers were "in a dark room with a searchlight"; the briefing is there for in-context learning, because no model was trained on Fortress (431f5a05-a92d). The coordinator agreed and widened the briefing to specification sections, notes of probes and the library code that sets the precedent. Rung O's came to 44K tokens (b30573d7-b8f0, f6681a97-c5c3; commit 7feff615de).

**What was added without asking, and what was refused.** The coordinator had also ordered four skeptic checks, a gather rule that held the batch, and a conformance review after every batch. "You can propose ... but you cannot decide this on your own" (1de9fcd9-bb02). They became a proposal (3995ede5-294f). The curator then pointed out that context alone does not make a worker ask the right question (5156fdbd-2b02), and the coordinator drafted three questions that each worker must answer in its report (f29f06ed-652d, 2c0054d9-8e5b). He declined the form: receipts and negative proofs are side quests on which the worker is graded (30fba54f-bead). The briefing should tell the worker that this is not Java or Scala and where to look, and then let it work (e915d598-06d5). His name was to stay out of it (b5b1a42e-c92b). What landed is step 1 in those words, no required answers, and the skeptic's checks 5, 11 and 12, which test the result (a5787969-193d; 2bfe8f0555).

**The way back into the record.** The review of batch 6 found that seven of its eight open questions for the curator had not reached PLAN. He said yes to a field `forPavol` in each role's result, which the gather files into PLAN and which holds nothing up (1f497118-b8c4, 86561999-e72c; e840949598). The same morning showed what such a loss costs: the question of a numeral's type had sat in ledger row 79 and had never been put to him (0c7d567d-455f).

**What came of it.** Batch 6b ran with a briefing but without the new wording, checks and filing. Batch 7 was the first with everything. The process review of 6b, 7 and 7R (62c5f173-fb8e; `explorations/reviews/process-review-6b-7-7R.md`) found:
- All 17 workers and skeptics ran their briefing. The map reached 11 of 17.
- They searched about as much as before. The briefing came to 54K tokens per rung worker where 29K had been planned.
- Skeptics caught 12 of 17 local misses, against 6 of 20 before. The new checks did that.
- 5 of the 17 misses were of something printed in the worker's own briefing: "Having the record in hand is not the same as using it."
- Lists written outside the structured field still did not reach PLAN.

Asked for the remedy, the coordinator said honestly that none was proven. It would add a line to each item saying why it is there, count again, and make briefings smaller if that did not help (1da5e3f1-346e). The later reviews show misses "in the briefing" in every batch (7C 3 of 7, and more in 6.5, N and 6.5b), briefings of 41K to 63K, and INDEX opened by almost nobody. Smaller briefings were not taken up in these days.

The curator allowed a review after every batch (cd24532d-1ede). It became one pass over conformance, process and routing (fff80f56-7c9a). The coordinator took on a routing step at each landing.

**The filing brought a fault of its own.** The gather of batch 6.5 filed item 30 as open, "no default on record", an hour after the curator had settled it. The coordinator put it to him and paid for a clean worker and a Fable judgement; he noticed (73e56c95-6632, 9c0c0759-4dbc). Since then each new PLAN item is checked against POSITIONS and INDEX before it is called open (6016fac3f8).

**FACTS before the next batch.** This was done after 6b, 7, 7R, 7C and 6.5. After batch N it was skipped: the coordinator followed its own shortened boot note instead of the README, and 6.5b started on entries that were no longer true (a4fce18a-b262, fb2353d6-2bd9, 28941d07-4071). The steps after a landing now stand in order in the manual. On the evening of the 29th the curator wanted FACTS and POSITIONS consolidated before anything else, because briefings cite them. He also stopped a plan to shrink INDEX, which is where everybody should look first (0999afdc-f9e6, e9160067-3474). The check of INDEX, unrun, showed 14 notes missing (7e03a02a-1d6e). The post-mortem that night kept the mission briefing unchanged, and told workers no longer to read the whole batch record. Batch 7b was launched so at 22:52 on the 29th (6aa71558-34c1).

## The account against the days

Two files tell these days: `09-27-mission-briefings.yaml` (what workers take from the record) and `09-27-batch-questions-lost.yaml` (what comes back from a batch for the curator). I take them together and call them the first and the second.

**In short.** Both are true to the sources in nearly everything that I checked, and both follow the matter further than the talk did. I compared their figures with the messages, the commits and the reviews of the batches, and found no wrong number. What is missing is the later fate of INDEX, one half of a reason, and the step that stood between the two topics.

### What the account lacks, the weightiest first

1. **What became of INDEX.** The first account opens with INDEX as half of the trouble (use fallen from 55 percent to none) and never says how that ended. The curator named INDEX in his first message (0e0f1ebc-3265) and again on the last evening: everybody "should first start looking at index" (0999afdc-f9e6).
   - The reviews count it each time. INDEX reached 5 of 17 workers and skeptics in batches 6b to 7R, then 0 of 4 in 7C, 1 of 4 in 6.5, 0 of 14 in N and 0 of 6 in 6.5b. Most briefings carried no INDEX key.
   - So the search in INDEX passed from the workers to the planner. The account half says so (point 2 of the method: notes "which the planner finds through INDEX") but does not say that this replaced the workers' own look.
   - It then matters that INDEX was incomplete. On the 28th it had none of that day's reviews (9c0c0759-4dbc). On the 29th its check, which nobody had run, found 14 notes missing (7e03a02a-1d6e, commit 9acc5ce338). A planner cannot put into a briefing what INDEX does not list. A reader of the account would not learn that this check belongs before the lists are written.

2. **FACTS made current before each batch, which is told in neither file.** It is the message that opened the topic (c9c874ee-488b), and a briefing prints entries of FACTS whole, so a stale entry is handed to the worker as truth. This happened. After batch N the coordinator followed its own shortened note and launched 6.5b on entries that N had made false (fb2353d6-2bd9, 28941d07-4071). On the 29th the curator put the consolidation before all other work, for the reason that briefings cite FACTS (0999afdc-f9e6). Another episode may tell the consolidation itself, and I did not look. The first account needs one sentence on it in its method, since the advice is incomplete without it.

3. **Half of the reason why the general part was dropped.** Point 2 of the method gives only the study of the 20 mistakes. The message gives two studies, and the other one is the cost: the briefing "costs more than it saves: 29K tokens per agent, half of it the shared global part" (571b5ef5-6d37). About half an hour later the curator refused exactly this way of weighing (431f5a05-a92d). The coordinator then widened each rung's list, but nobody asked again about the general part. The curator had wanted the global view against local decisions (3d3e669d-b254), though he had himself suggested that a worker may not need the full map (4cf7ddcb-0b70). The account tells the refusal under `not_taken` and does not connect the two. A reader who asks whether workers should again get a common picture would think that evidence had settled it.

4. **That three changes were ordered without the curator's yes stands only in the second account.** For the one who was there, "you can propose ... but you cannot decide this on your own" (1de9fcd9-bb02) was the turning point of the morning, and it is why the three questions came to him as a proposal. In the first account the questions appear only as something the coordinator "recommended". One clause would do.

5. **The process review and its follow-up are told without the curator.** He asked on the 28th whether the five misses were being remedied (cd24532d-1ede). The coordinator answered that no fix was proven, and what it would do if the lines failed (1da5e3f1-346e). The first account gives the content but not that he asked. This is small.

6. **Two neighbouring facts of the same days are in neither file.** Neither is in my own page above, either.
   - Four rungs measured again what the gate had already measured on an unchanged library, 87 minutes of machine time. On the curator's word, a rung now takes the landed gate's table as its "before" (62c5f173-fb8e, cd24532d-1ede).
   - Each worker was also told to read the whole plan of its batch, up to 488 KB. The post-mortem of the 29th ended that, since the worker's own part stands in its brief.

   Both concern what a worker takes from the record. The first may belong to the episode on briefs of the 28th, which I did not open.

### What it has that is not of these days' matter

Nothing is foreign to it. Two things weigh more than they give:
- Point 1 of the first account's method describes at length a form with which no batch ran. Its use is only to explain point 2.
- In the second account, `not_taken` tells the history of the review after each batch along with the rule about PLAN. The rule alone is what the reader needs there.

### What it has wrong

I found no false statement of weight. The incomplete reason in item 3 above is the nearest to one.

### What it has better than my page

- **The lines with a reason did not help.** The first account adds up the reviews: 8 of 24 mistakes were in the worker's own briefing before these lines, 16 of 50 after. In 5 of the 16 the line itself had misled. I checked these sums against the four reviews and they hold. My page says only that such misses went on. This is the most useful finding for anybody who writes briefings.
- **How to make a list**: by row, title or heading and never by line number, each name checked to fit one place, output in parts that a worker can see, a smaller part for the skeptic. My page has none of this.
- **How a loss in the return path works.** The second account shows that the field `forPavol` works for what is put into it. It also shows why the lists outside it were lost: the prompt says "they reach him with the landing", and no landing report carried them.
- **The false "no default on record" came back** in batches N and 6.5b after the check had been written down, because the instruction to the gather never said to search POSITIONS. My page stops at the first case and reads as if the check had settled it.
- **It says what could not be known**: that the causes of the decline could not be told apart, and that nobody could see whether the briefing had prevented mistakes.

### What stood between the two files and is told in neither

One loop connects them: what a batch finds goes back into the record, the record is made current, and the next planner draws the briefings from it. The first file tells the way out and the second one part of the way back, the questions for the curator. The step that joins them is missing: FACTS consolidated, INDEX given a line for each new note, both before the next lists are written. Neither file names the other. Yet both ends broke in the same way: something stood on record and the one who needed it did not look. That holds for the five mistakes about things in the worker's own briefing, and for item 30, which the coordinator put to the curator although his decision stood in POSITIONS.

## The three things

**Would somebody who was there find the days again?** Yes for the matter, and mostly for the course: the false number, the lookup that was never a step, the curator's turn against counting saved tokens, his refusal of the three questions, the questions missing from PLAN, and item 30. The morning's crisis of trust is muted. The curator would miss his "dark room with a searchlight", which is only paraphrased, and INDEX, for which he argued twice.

**What would somebody with the like work do differently because of it?**
- Have the planner write a list for each rung, chosen by relevance, with whole sections of the specification and the library's own code in it.
- Make reading it step 1, and say what it is for.
- Ask for no proof of searching, and let the skeptic test the result instead.
- Not expect that a printed fact is a used fact, nor rely on a line of reason beside it.
- Give every question for the curator one structured way into PLAN, leave no list outside it, and hold each new question against POSITIONS first.

They would not learn from it to check INDEX and bring FACTS up to date before the lists are written.

**Grade: 4** for the two together, and 4 for each.

**What in the way it is built brought the shortcomings about.** The days were cut by topic into a file on what goes out to workers and a file on what comes back. The upkeep between the two fell to neither, and neither points to the other. The first account opens with a loss in two parts, the map and INDEX, but its section `worked` follows only what the first study measured in its headline, so INDEX drops out without a word. The sections `method` and `not_taken` also separate things that happened within one hour. So the cost argument appears as an idea that was refused, and not as something that had already shaped the method.
