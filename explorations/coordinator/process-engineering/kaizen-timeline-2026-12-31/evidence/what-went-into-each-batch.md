<!-- What work went into each batch of the revival from August to 26 December 2026, and how it got in: the kinds of work, defined; thirteen periods that show by the mix and the source of the work, with the curator's words at each turn; then every batch from 1 to 46 with its dates, its rungs, where they were taken from, who chose, what it said it was for and what he said. One line for each of 374 rungs stands in what-went-into-each-batch.tsv beside it. Found: microGPT's own lines gave the work in four short stretches; from 28 September to 15 November no rung names them as its main reason. No recommendation. -->

# What went into each batch, and how it got in

31 December 2026, by a worker who took no part in the batches. It goes by the sources of the time. What is said about that time on 30 and 31 December is left out.

**How to read it.** Times are UTC. A code such as `b093c6c6-0377` is the ID of a message, and `workbench.py ID` prints it. A quotation with an ID is from that message, and the words are the curator's unless somebody else is named. In the batches, a quotation without an ID is from the batch's own record. "I found no word of his" means: none among the points of the talk that readers had marked with the topic of batches, and none in the messages around the launch. The time of a batch runs from its launch to its landing on `main`.

**Words**
- **The interpreter** runs a program without checking its types. It is also called walk.
- **The compiled path** checks a program's types with **the checker** and makes JVM bytecode.
- **The one library** is the interpreter's library. The compiled path is to use it in place of its own small one.
- **The error list** is what the checker finds wrong in the one library. Each batch's full test run writes it anew.
- **A finished probe** is a trial in a tree of its own that ends with a patch.

## The kinds of work

Each rung has one main kind: the reason that the record gives for taking it. Where two fit, the first in this list counts. The second stands in the data under `or_perhaps`.

1. **tools**: only the build, the caches, the tests or comments change. A user of the language sees no rule changed.
2. **speed**: the aim is time or memory. Every answer stays.
3. **structure**: a decision of the compiler comes into one place, or dead code goes. If programs run that died before, the record names that as a side effect.
4. **wall**: a line of microGPT, as it stands or as the specification lets one write it, does not compile, run or read as it should, and the record names that line or that program.
5. **one library**: the checker or the code generator is made to take the one library, or the library to pass them. No line of microGPT is the reason.
6. **own fault**: an earlier change of ours is wrong or not what he had chosen.
7. **leftover**: a named rung is finished that an earlier batch began.
8. **agreement**: a rule stands, by the specification or by a decision of his. The interpreter, the compiled path, the library or the text departs from it and is brought in line.
9. **hole**: a valid program is refused or dies, or a part of the language is missing.

A tenth word, **program**, is for a change of the programs that we wrote in Fortress. It stands once, as a second kind.

## The answer in short

- **365 rungs landed,** of 374 that were planned. 108 are agreement, 102 one library, 55 hole, 30 wall, 23 tools, 22 structure, 11 speed, 9 leftover, 5 own fault.
- **microGPT gave the work in four short stretches:** batches 1 and 2, single rungs of 4, 5 and 6.5, batch 32 with one rung each of 31 and 36, and batches 39 to 41. From batch N on 28 September to batch 30 on 10 November, 125 rungs landed, and none has a line of microGPT as its main reason. The road to it was drawn through the one library, and most of the work was on that road.
- **The source changed more often than the aim.** In turn it was a count of missing names, his decisions, the error list, the plan's list of natives, a trial of the library compiled, the reviews and the gap ledger, microGPT's walls, reviews of single subjects, and at last the debt map with finished patches.
- **The gap ledger was the source of one batch, 37.** The debt map was the source from batch 43 on.
- **The reviews of earlier batches gave 63 rungs.** They were the main source twice: in batches 36 and 38, 15 of 19 rungs, and in the last run of batch 42, 7 of 11.
- **Who put a rung in:** the coordinator 127 times, he himself 116 times, by naming the piece, the target or a decision, a planner 106 times, others 16 times.
- **He asked how a batch is filled** on 17 September, on 3 October three times, and on 31 October. The coordinator's answers are quoted in the periods.

## The periods

### 1. The old tree runs again, 18 to 23 August
- **Work:** nine steps from Scala 2.10 and Java 8 to Scala 2.13 and Java 25, then the same steps once more as a clean history. All tools.
- **Source:** a plan of the coordinator's. He: "I approve the above modernization plan. Continue autonomously." (19 August, 01:53, `f8857ab7-cc31`). On the compiler he had asked: "Shouldn't we be trying to get the compiler running as well?" (00:03, `cef8df97-17b5`).
- **Turn:** "And now we can go in in multiple directions from this point." (23 August, 19:13, `eae34322-c871`).

### 2. Programs in Fortress, 23 August to 16 September
- **Work:** microGPT written for the interpreter in some ten versions, some by sessions that had not seen the others, and APL written as a small language inside Fortress. The language's own code was not changed, so the data holds no line for this period. The finds went into the gap ledger from 8 September on.
- **Source:** his word. "Add microgpt.fss port to the goals ideas list and start mapping what we have and what is missing." (23 August, 22:01, `cca19888-9c7a`). On APL: "I would like to take few steps through this side quest to decide whether it is a good idea." (11 September, 08:16, `6978f404-e7fa`).
- **Turn:** "I think we should still use our focusing example of, of, of micro GPT. [...] We need to focus on, on getting this specific piece of software running fast." And: "start modifying the original repository and fixing bugs in it and filling in the missing parts" (16 September, 22:43, `0a58d73a-9627`).

### 3. Names that the compiler's library lacks, 17 to 20 September: the eight rungs, the repair, batches 1 and 2
- **Work, 19 rungs:** 12 holes, 4 walls, 2 repairs of our own faults, 1 speed.
- **Source:** 410 test programs were compiled, and the name on which most of them stopped came first. 12 rungs came from that count. For batch 1 the coordinator changed the measure: "I ranked them by what the target program itself names" (19 September, 07:16, `ab6d01a4-083d`). Three rungs came from there.
- **Turn, the repair:** "we need to fix what we broke. So, repair work needs to be done right fucking now." In the same message: "I am not sure how we selected the stuff for this first ladder climb." (17 September, 18:51, `cf4a3e5f-8f79`).
- **Turn, the end of it:** "we need to unify this. into single library" (20 September, 14:33, `d128bcaa-3948`), and the compiler's own library "is just a bootstrap and we need to get rid of it" (14:39, `6b7a61d1-3d3d`).

### 4. His decisions on the language are built, 22 to 30 September: batches 3 to 7b
- **Work, 36 rungs:** 23 agreement, 7 one library, 3 wall, 1 each of tools, hole and speed. Overflow and shifts, the number types made siblings, ranges, the inference of type arguments, the overloading rules, each with its chapter of the specification.
- **Source:** his decisions of the days before, 23 rungs. The error list 5, the reviews of batches 3 to 6 another 5.
- **At its start he asked why:** "it was not directly on, on the path towards the micro GPT [...] how have we arrived at this work and why are we organizing it this way?" (22 September, 04:52, `fe146b29-9716`). Half an hour later: "what you proposed as the work order seemed reasonable" (05:21, `c95d99f3-2ca1`).
- **The order was set on 26 September.** He had asked for the open issues "into optimal order so that we can get to the running compiler" (08:19, `9fc47b1d-38a5`). The coordinator put six phases to him: two batches, the checker at zero, the switch to the one library, microGPT compiled, microGPT fast. He: "Yes, this order and workers are go." (09:04, `11c9bacc-8d41`).
- **In the middle:** "I want to get to a compiled version of micro GPT. [...] That's our guiding star." (29 September, 12:17, `b093c6c6-0377`).

### 5. The error list to zero, 2 to 30 October: batches 8 to 22c
- **Work, 69 rungs:** 40 one library, 19 agreement, 5 hole, 3 speed, 2 tools. The list fell from 565 errors before batch 9 to 0 at batch 22.
- **Source:** the error list 22, finished probes 17, reviews 13, his decisions 10, others 7. From batch 15 on most rungs of the library came with a patch.
- **Who chose:** the planner, for 41 rungs. He had given a standing go: "we should run on my standing go phase 3, yes" (30 September, 11:38, `ebe7a100-7df7`).
- **He asked for the rule** on 3 October: "tell me the, the rule that you are using to populate uh, the batch" (04:42, `297560f0-870f`). "I am really quite ignorant about how you were organizing what goes into which batch." (07:10, `f23fa073-31ca`). "You didn't explain, and this was my question" (07:47, `1fd9843e-efe5`).
- **The coordinator's answer:** the planner sorts the error list into three piles: decided and free to fix, waiting for his decision, waiting for a probe. The first pile goes in, and to it the finds of the last review and the plan's queue. "The planner takes whatever from pile 1 fits into four non-overlapping rungs." (07:48, `da009f90-ad0e`).
- **He held things against the path:** on a question about lists of floats, "It's nowhere on the critical path to compiling microGPT that runs fast. Why/how did it even enter into the agenda if it's not affecting the distance to switchover?" (20 October, 06:18, `c2785166-4201`).
- **Turn:** "we are performing the phase 3 exit review. [...] we just need to land a few additional ranks" (26 October, 07:30, `f50d27bb-a4b7`).

### 6. The natives, 30 October to 8 November: batches 23 to 28
- **Work, 35 rungs:** 31 one library, 4 agreement. Most of them move library functions whose body is Java onto helpers that both paths can call. Five are refusals of the code generator.
- **Source:** the plan's list of families, 17; his decisions on the families that needed one, 13; others 5.
- **He asked for a say:** "how are we choosing this [...] what are the principles for picking what enters that batch? Like, I would like to have some input on that front." (31 October, 08:21, `97a9d8ac-2ab9`). He settled the scope of batch 24 in that talk.
- **He asked for more in a batch:** "we should load the next batch with tasks with highest leverage towards our current goal" (6 November, 04:45, `f0c183cb-ddde`). "if they were well defined and not in conflict, why not include all work that moves us forward in a batch?" (7 November, 05:29, `b922d577-e452`).

### 7. The numerals, 9 and 10 November: batches 29, 29b and 30
- **Work, 11 rungs:** 8 agreement, 2 own fault, 1 leftover. Batch 29 built the numerals otherwise than he had chosen, and 29b built them again.
- **Source:** his decisions on the numerals, 7 rungs; a review of parallel execution and one of walk's generics, 3; what 29b had left, 1.
- **Turn:** "are we working on the right problem given our goal?" (10 November, 13:18, `92205d07-07a0`). The review that he let run said that about half of the last ten batches was on the road to the one library, and that the other half finished design that microGPT doesn't use (the coordinator, 14:06, `b6b9d527-ed91`). He: "I like the goal of MicroGPT is used to push the whole of Fortress towards that direction. So I do not regret going wide." (14:15, `a6363c6d-3062`). The second run of batch 30 was put off for want of tokens and never ran.

### 8. microGPT's text, then the first compiled program on the one library, 15 to 21 November: batches 32, 31, 33 and 34
- **Work, 32 rungs:** 21 one library, 8 wall, 1 each of agreement, hole and leftover.
- **Source:** a trial that compiled the one library and ran into its walls, 17; microGPT's own lines, 7; his decisions 4; others 4.
- **Turn into it:** "If Fortress spec allows for some desired terse expression form and we are compromised due to implementation gaps, then these should obviously be a priority fixes" (15 November, 17:40, `936a5754-f8eb`). "I'm still losing confidence in that we are working on the right problems." (20:26, `36d6d9fd-41be`).
- **The order changed:** "if the probe y works, we will take the micro GPT slice first" (17 November, 12:34, `9ab29a48-adfb`). The next day the coordinator named the aim, a "Hello" that runs on the one library, and he took it: "Okay, let's go with that." (18 November, 07:53, `908c5e51-ef61`).

### 9. Small defects cleared, 23 November to 8 December: batches 35 to 38c
- **Work, 35 rungs:** 16 agreement, 16 hole, 2 one library, 1 wall. From batch 37 on a rung holds four to eight small defects of one area.
- **Source:** reviews of the batches before 15, ways round a defect that the worker's skill taught 8, the gap ledger 8, his decisions 4.
- **Turn into it:** "This is a signal where we should focus impl. energy: increase language coherence" (22 November, 06:19, `9a236b21-1677`). "Clean up row and workarounds the skill teaches. Fix low hanging fruit!" (23 November, 08:44, `9c6f7723-465c`). "clean up as we go, to increase the coherence of the implementation on both paths, now that we are at switchover." (08:47, `10c1b14a-8cc2`).
- **What the coordinator made of it:** a batch of its own. "The array problems and the six rows from run 2 move to the batch after it." (08:44, `ca49a39a-601f`).
- **He renewed it:** "we concentrate on fixing low-hanging fruit [...] do some cleanup before we finish the switchover" (29 November, 17:11, `959a8b67-811a`).
- **Turn out of it:** "the next patch, 39 or whatever is the next number, must focus on progressing through the walls on one library on the path to MicroGPT. I'm distraught by how were my decisions lost" (7 December, 18:19, `449a68ba-4566`). The coordinator's account: "I built each next batch from the last review's leftovers instead of from the milestone." (18:26, `b0282a80-090b`).

### 10. microGPT compiles, 8 to 12 December: batches 39 to 41
- **Work, 32 rungs:** 15 agreement, 14 wall, 2 speed, 1 one library. The walls fill the first runs of 39 and 40 and half of 41, and lead the second runs. The agreement stands beside them.
- **Source:** walls met by compiling microGPT line by line 10, answered questions of his queue 6, his decisions 5, finished probes 4, reviews 4, an audit of the numerals 3.
- **His words:** egregious errors that a review finds "go in the next batch alongside our drive towards running microGPT" (8 December, 07:49, `3259407e-b79d`). "Yes, launch the planner" on seven walls (19:33, `26a715dd-8796`). "pack the next batch to the rim [...] all the 3 programs compiled and running relatively fast-ish" (11 December, 07:59, `8ba64aaa-17f2`).
- **After it, six days without a batch:** designs and probes. Four small repairs landed alone, 15 to 17 December.

### 11. Cleaning house in a batch that grew, 18 to 22 December: batches 42 to 42d
- **Work, 42 rungs:** 14 agreement, 8 structure, 8 hole, 7 leftover, 4 tools, 1 own fault. The leftovers stand in runs 3 and 4.
- **Source:** reviews of one subject each (names that collide in the JVM, dispatch, the compiler's architecture) 18, the reviews of the run before 11, finished probes 5, others 8.
- **Turn into it:** "I fear we must perform some kind of refactoring of the existing code to simplify where things sit before we go and make the architecture more complex" (14 December, 07:56, `23b705a9-8c39`). microGPT "has fulfilled its role as a focusing lens for the compilation path" (17 December, 08:24, `b4f6690e-eb06`). "everything we've been discussing and planning, unless we explicitly said that it must wait, belongs to the batch 42 [...] we are cleaning house to get ready for the optimization work" (18 December, 05:21, `651e9868-5226`).
- **Turn out of it:** "what is it that's filling those subsequent runs with rungs?" (22 December, 07:06, `189d2968-f7fa`). The coordinator: "It also feeds itself: each run's checks find new defects, and I put them into the next run." (07:08, `8856d029-0b48`). He: "not as an ever-growing self-feeding loop" (07:18, `48d18d5b-455e`). "that number of rungs is fixed" (07:19, `00f6703c-f518`).

### 12. Finished patches on a fixed list, 23 and 24 December: batches 43 and 44
- **Work, 19 rungs:** 7 agreement, 5 hole, 3 speed, 3 tools, 1 structure.
- **Source:** the debt map of 22 December 6, finished probes 5, what had been drafted for 43 and cut 5, others 3.
- **His words:** "Can you trim it down to smaller batch with rings of obvious fixes with known solutions?" (23 December, 03:08, `ee96fb5e-f278`). "I was hoping for inclusion of the numeral rule, the generic =, the disk cache." (03:10, `88738b8f-4b9a`). To the contents of 44: "Yes." (19:06, `ae92940e-b602`).

### 13. The compiler's structure, 24 to 26 December: batches 45 and 46
- **Work, 22 rungs:** 13 structure, 6 hole, 2 tools, 1 agreement. All nine of batch 46 are structure.
- **Source:** the list of 24 December drawn from the debt map, 15 rungs, of which 9 came as finished patches; what batch 44 had left, 7.
- **His words:** he had asked on 22 December for "having better design for a well-rounded architecture within the parts that do the compiler path" (07:18, `48d18d5b-455e`). "I wanted to go and build those while we run the normal batches here, and then we will be merging the prepared probes from branches." (24 December, 13:33, `8881daa4-a7c4`). "The probes 10 patches are written against the current state of the tree. It should be the very next run." (25 December, 10:06, `fc962b65-7e95`).

## The batches

The letters are the rungs, as the data lists them. Where nothing is said of him, I found no word of his on the aim beyond the go.

**The eight rungs, 17 September, 06:52 to 14:15, one after another.** Before them a small one for speed. Equality, order, mutable variables, assert, numeral arithmetic and sums for the compiler's library. All holes, by the count of blocked test programs. He had asked for workers "to climb the ladder autonomously, self verifying" (02:03, `b6f7d99b-f16e`). Afterwards: "Like did we really fill in the gaps in the spirit of the original team's vision?" (17:21, `ade172b4-aecc`).

**The repair, 18 September, 22:57, to 19 September, 03:22.** Two rungs, both own faults of the eight: a variable outside the transaction, and a numeral that lost its value. A review found them, and he ordered it.

**Between, 19 September, 20:24.** The library's operators between arrays and numbers, a wall of microGPT's array file, landed outside a batch. He had said that what microGPT had invented needs "to go directly to the standard library in the spirit of the standard library" (18:31, `c1d3d4ac-e099`), and the coordinator launched it. The next day he wrote that "without authorization the agent embarked on work on arrays based on some of my inputs" (20 September, 06:34, `5b1a16ba-3f83`), and he had the change reviewed.

**Batch 1, 19 September, 08:24 to 11:33.** F and N wall, M and T hole. By the coordinator, at his order to take "next climb targets" and to say if the new gaps showed something more urgent (06:54, `f6432d59-ab0c`). It measured "by one program" and took what microGPT names.

**Batch 2, 20 September, 05:29 to 10:43.** X wall, W and B hole. It called itself "what can be done without waiting" for the array design, and said that microGPT would not move. He asked for its objectives (05:27, `a711aef7-fffd`) and gave the go.

**Batch 3, 22 September, 18:52, to 23 September, 04:36.** Six rungs, five landed. L one library, C tools, R agreement, S hole, M speed. P stopped. "The first batch of the library route": two rungs for the error count, four small things that he had decided in those days. He: "I am very interested in getting the benefits of batch three, four, and five and do the switchover." (05:21, `c95d99f3-2ca1`).

**Batch 3.5, 24 September, 00:13 to 04:49.** B and I, both agreement: his rules for shifts, zero and `narrow`, on both paths. The coordinator took them ahead of batch 4.

**Batch 4, 26 September, 01:31 to 07:02.** Three landed: C and K agreement, N wall, the sizes in the checker without which no sized array compiles. O stopped, and S waited for his answers. He: "Let's run batch 4 overnight." (00:32, `69aed84b-7ba3`).

**Batch 5, 26 September, 11:10 to 18:33.** D and S agreement, Z wall, sizes at run time. Three rungs, "each one you decided", says the record. It was the first phase of the order that he had taken that morning.

**Batch 6, 26 September, 23:16, to 27 September, 08:30, and 6b, 08:42 to 14:38.** F, T and R, then O. All agreement: the number types as siblings, their chapters, overflow. His decisions of 24 and 26 September. On O he asked: "What is it fixing? It's taking ages." (12:09, `b5034581-ed1e`).

**Batch 7, 27 September, 19:49, to 28 September, 04:04.** H, A and B, one library: what the new number types left refused, `fill` and written bounds. The first batch of "the checker at a true zero". The planner took them from the plan, `fill` by his answer.

**Batch 7R, 28 September, 04:32 to 11:57.** J one library, U agreement: the ranges count with one integer type. His decision "Option 1, ZZ32" (27 September, 19:23, `e2665230-c29a`).

**Batch 7C, 28 September, 12:22 to 16:48.** Y one library, X agreement: the checker reads `comprises` as the team did in 2012. His "Option 1." of that morning (08:52, `e6d0402b-3225`). He asked in the same message how the errors that it would show get resolved.

**Batch 6.5, 28 September, 17:08 to 22:12, and 6.5b, 29 September, 09:52 to 17:34.** G wall, P, E and V agreement. "The repair batch": what the reviews of batches 3 to 6 had found. G came first by his decision, since its defects lay on microGPT's compiled run. He had foreseen it: the reviews "will possibly yield other batches that go in before phase three" (27 September, 06:13, `0b0cfcf4-2feb`).

**Batch N, 28 September, 22:56, to 29 September, 09:44.** I, K, T and M, all agreement: type arguments inferred with conversion. His decisions of 27 and 28 September. Its fifth rung, the numeral's type, came in batch 8. He: "The primary goal is to land N." (29 September, 09:13, `810d185e-9a14`).

**Batch 7b, 29 September, 22:52, to 30 September, 08:08.** S, C and W agreement, L one library: the overloading rules in the text, the checker and the interpreter. His answer 9 of 26 September.

**Batch 8, 2 October, 12:55 to 20:29.** O and M one library, I and Q agreement. The first on his standing go. "The next batch of phase 3": two rungs from the error list, two from his decisions.

**Batch 9, 2 October, 21:38, to 3 October, 03:21.** R and S one library, the ranges' and the strings' errors, 272 of 565 by the record. W and K agreement, for the interpreter. He was interested in the cost: "we will see whether our efficiency improvements pay off" (20:05, `4226846c-5c05`).

**Batch 10, 3 October, 05:27 to 10:58.** C, G and N one library, W agreement. 148 of the 340 errors, those that were decided and free to fix. On this batch the coordinator explained its rule to him (07:48, `da009f90-ad0e`).

**Batch 11, 8 October, 23:42, to 9 October, 04:05.** E and L one library, C hole, W agreement. The error list, a finished probe, a review's finds. He had held it back until the worker's skill and the batch's workflow were rewritten (8 October, 10:56, `fbe62e2a-5af4`).

**Batch 12, 9 October, 10:04 to 14:39.** R, G and S one library, C hole, W agreement. The error list from 207 to 153. He wanted "a larger work pool" for it (07:08, `2764975e-487f`) and spoke of "the biggest bang for the buck" (07:10, `a44bb87e-fbba`).

**Batch 13, 9 October, 16:40 to 23:03.** N, V, O and G one library, W agreement. 75 of the 153 errors. He: "let's push forward to zero" (15:10, `ff0a40e6-8f00`).

**13b, outside a batch, 10 October, 06:21.** The checker made faster, and the half of 13's V that had waited for it. At his word.

**Batch 14, 14 October, 00:52 to 05:34.** S and L one library, A hole, W agreement, P tools. His answers of the evening before gave S and W. He asked for others that "could drive down the distance to switchover in a significant way" (13 October, 23:49, `541be1de-8502`).

**Batch 15, 14 October, 10:53 to 15:55, and 15b, outside a batch, 23:46.** C and L one library, B and O agreement; then a faster checker and one line held back. Two probes had been made for this batch. The 54 errors left fell to 49.

**Batch 16, 16 October, 10:02 to 18:32.** S speed, H tools, K and W agreement. "No site is free to fix. Every one waits on your answer, a language feature not built, or a checker project", says the record. So it took no error on purpose. He: "just tell me what is in each rung" (09:07, `b9d8690d-65cd`).

**Batch 17, 17 October, 13:29 to 18:55.** W, L and A one library, C and G agreement. He had asked for W and L: "can we do that now in the next batch?" (12:18, `c7d5c1c5-9767`). "I'll let you and Fable order and launch" the rest (12:38, `3f4948a9-be80`).

**Batch 18, 18 October, 00:46 to 04:41.** X one library, W and K agreement. The coordinator's scope: first a defect that the review of 17 had found. He: "I approved batch 17 before. I see you prepared 18. If Fable reviewed it, go for 18." (00:26, `1fbdf9c2-f462`).

**Batch 19, 20 October, 00:37 to 03:31.** P agreement, his decision of the day before; S one library, three errors. Two rungs, since the other candidates waited for a trace, an answer or a later phase.

**Batch 20, 20 October, 07:07 to 09:16.** I and A one library: the integer power and 20 array errors. Both came with patches.

**Batch 21, 23 October, 13:31 to 17:55, and 21b, 20:05 to 23:44.** S, B, X, C and E one library, N agreement, D hole. His decision that every operator is checked had uncovered 191 errors; five probes had their repairs. D made the team's 52 demos run, his decision. He on probes: "our standing practice is prototyping before we do the run in a batch" (06:14, `d6cb1199-ce78`).

**Batch 22, 24 October, 02:00 to 04:34.** E, R and T one library. "The last 5 errors", down to 0.

**Batch 22c, 29 October, 22:13, to 30 October, 02:48.** A, O, L and B one library. It "closes the plan's phase 3, so that phase 3's zero is one the switch-over can use", in his framing of 26 October. A review of the phase had named the four. In A we took back a weaker check of our own.

**Batch 23, 30 October, 04:00 to 06:55.** C and W one library: the way in which a library function names its Java helper, and the first 21 functions. Two hours after it he wrote: "We seem to be myopically focused on running the next batch." (09:06, `a6a00f3d-7a5d`).

**Batch 24, 31 October, 11:10 to 16:10.** Seven rungs, all one library: 152 natives, their guards, and `where` clauses in the code generator. The scope was settled with him that morning. He added three points.

**Batch 25, 2 November, 23:03, to 3 November, 03:49.** Seven rungs, all one library: some 115 natives, most with new helpers, and three refusals of the code generator. By the planner from the plan.

**Batch 26, 5 November, 20:16 to 22:42.** L and T one library, W and S agreement. A reduced scope: only what waited for no answer of his. He: "We just need to let the batch run [...] But I want it to be meaningful." (18:16, `e8b50ee5-52fb`).

**Batch 27, 7 November, 06:34 to 11:56.** Eight of ten landed: I, F, C, W, A and G one library, N and E agreement. S and T never started, for a full disk. He had asked: "Why didn't you put the code generator things in per default?" (6 November, 12:38, `04857d1c-8377`). So G and T came in, and A and E by his decisions.

**Batch 28, 8 November, 02:32 to 08:46.** Seven rungs, all one library: conversions, readers, the arrays' store, threads, and 27's two that had not started.

**Batch 29, 9 November, 01:23 to 08:49.** Six rungs, all agreement: numerals, their folding, strings as one object. It was for "the literals, one design on walk and on the compiled path before the switch-over". He: "I was hoping for an overnight run." (8 November, 23:31, `d6c08c5f-5f6a`). It built another form of the numerals than his.

**Batch 29b, 9 November, 20:44, to 10 November, 00:38.** A and T, own fault: the numerals as he had chosen them. He: "my word on reviving the original specification design on the numerals is implemented in both" paths (19:00, `61ff260e-1364`).

**Batch 30, 10 November, 08:40 to 12:42.** N leftover, P and X agreement. His go: "numeral batch as my go, but together with the parallelism work" (07:47, `1b1b6b38-1144`). A second run, 30b, with two rungs never ran. Sorted by title.

**Batch 32, 15 November, 23:25, to 16 November, 05:35.** Seven rungs, all wall. It ran before 31. "The model's notation": five limits that keep a line of microGPT from the short form that the specification allows, and two lines that did not compile. The two came over from 31 at his word (22:53, `e6dba240-3c58`).

**Batch 31, 17 November, 00:05 to 04:26, and 31b, 06:54 to 10:18.** M, K, L, A, V, X and O one library, T wall, E leftover. Walls "between today's tree and a compiled program on the interpreter's library", found by a trial from 10 to 13 November. T is `m[i,j]`, the wall of every matrix. O merges five number types with their objects, his decision. His go: "Approved plan for autonomously with details. I'll review afterwards." (16 November, 23:04, `45d630b4-b66a`).

**Batch 33, 17 November, 17:42 to 22:36, and 33b, 18 November, 02:10 to 06:41.** S, V, Q, I, N, W, G and R one library, D agreement, C hole. It was for "the first rungs of microGPT's slice": the compile command can now choose the one library. He asked why three pieces were left out, among them "the var args" (17:06, `250e862b-2e21`), and they came in.

**Batch 34, 20 November, 14:48 to 19:13, and 34b, 22:04 to 21 November, 01:11.** L, P, T, G, F and C, all one library. The aim that he took on the 18th: the first program compiled and run on the one library. "Hello" ran.

**Batch 35, 23 November, 09:59 to 14:31, and 35b, 17:50 to 20:59.** R, W, S and A agreement, O, E, L and M hole. "The housekeeping batch". A worker had listed the places where the worker's skill taught a way round a defect. 98 of the repairs needed no decision, and the batch took those where the two paths differ and the repair is cheap. R he had named himself.

**Batch 36, 24 November, 01:57 to 06:51, and 36b, 29 November, 17:58 to 21:44.** K, G, N, F and T agreement, C wall, Y one library, B hole. It took "the list that climb batch 35b's review left". C runs two array programs, the one step toward the matrix in this period. He held the second run back while the facts were being cut (24 November, 07:27, `c8e391fb-a318`).

**Batch 37, 29 November, 23:15, to 30 November, 03:32, and 37b, 04:32 to 08:22.** Eight rungs with 54 defects: 5 hole, 3 agreement. Six workers had sorted all 569 open rows of the gap ledger by size, and it took 54 of the 65 small ones. He: "not push small issues that are blowing the facts and ledger" (29 November, 17:11, `959a8b67-811a`).

**Batch 38, 7 December, 02:22 to 10:41, 38b, 17:33 to 8 December, 02:49, and 38c, 05:13 to 09:30.** Eleven rungs with some 64 defects: 6 hole, 4 agreement, 1 one library. The lists of four reviews, the small ones that 37 had left, and his decision that the order of declarations never decides a call. While it ran he gave the next batch another aim.

**Batch 39, 8 December, 23:04, to 9 December, 05:24, and 39b, 08:07 to 15:02.** G, P, L, K and S wall, N, W and B agreement. The aim: a matrix and the library's inner product compiled on the one library. Seven walls in the order of the arrays' ranks, his point (13:05, `63b666aa-1b15`), and the finds of a third microGPT program. The numerals stand beside.

**39c, 9 December, 18:21 to 23:14, and 39d, 10 December, 02:46 to 08:17.** Eight rungs, all agreement: his answers on transactions, and 33 answered questions of the review queue. They ride "beside its target", by his word of 8 December.

**Batch 40, 10 December, 10:59 to 16:43, and 40b, 21:58 to 11 December, 10:03.** F, R, Y, M, D and Z wall, C, N, W1 and W2 agreement. "microGPT's own programs compiled and run on the one library, as far as the walls allow." The four beside them are finds of the reviews of 39 and 40; I sorted these by their titles. He had given the go in advance: "according to our standing priorities" (9 December, 15:07, `8d6f9147-bd9f`).

**Batch 41, 12 December, 01:21 to 10:48.** K, C and A wall, T and G speed, P one library. All three microGPT programs compile and run. Four probes had the repairs. He chose one run: "I'm still leaning 1 run with everything." (11 December, 21:52, `fbdf6050-4d07`).

**Between 41 and 42, 15 to 17 December.** Four repairs outside a batch: smaller object headers, class files that no longer depend on chance or on the folder, and a crash that these had shown.

**Batch 42, 18 December, 14:21 to 23:37.** Eleven rungs: 6 hole, 2 structure, 2 agreement, 1 tools. It was "the house-cleaning before phase 6's optimization work". Four finished patches, type aliases among them, and seven from the reviews on names and dispatch. The coordinator had gathered them from the plan and the week's talk.

**42b, 19 December, 06:35 to 16:37.** Nine rungs: 4 agreement, 2 structure, 2 tools, 1 hole. Eight were planned on the 18th.

**42c, 19 December, 21:25, to 20 December, 15:38.** Eleven rungs: 5 agreement, 2 structure, 2 leftover, 1 hole, 1 tools. The 8- and 16-bit integers were his wish. The coordinator counted three follow-ups of runs 1 and 2.

**42d, 20 December, 22:33, to 22 December, 19:03.** Eleven rungs: 5 leftover, 3 agreement, 2 structure, 1 own fault. By the coordinator's count "only 2 from Friday's list" (22 December, 07:08, `8856d029-0b48`). He closed the batch with it.

**Batch 43, 23 December, 04:52 to 09:46.** Q and K speed, D and N agreement, T tools, X structure. The coordinator had proposed 16 repairs. He had it trimmed to "obvious fixes with known solutions" (03:08, `ee96fb5e-f278`), and put the numeral rule, the general `=` and the caches back. The caches were to be a second run, which never ran. X deleted 19 unused files of the team's, and they came back the same day.

**Batch 44, 23 December, 21:30, to 24 December, 03:00, and 44b, 03:08 to 15:10.** C and J tools, D speed; then ten repairs, 5 hole and 5 agreement. "The list is fixed: nothing that a run finds adds to it." The coordinator's proposal, his "Yes." He had the finished pieces tried together before the launch: "yes, do the rehearsal" (16:56, `de49d567-948d`).

**Batch 45, 24 December, 16:14, to 25 December, 05:03.** Thirteen rungs: 4 structure, 2 tools, 6 hole, 1 agreement. The clean-up of the compiler: six pieces of the list of 24 December that needed no trial, and seven repairs that 44b had left, as filler. He: "you have a standing go for the batch run after proper planning. Make sure you don't waste the probe's work" (24 December, 15:22, `68bdedcf-9fee`).

**Batch 46, 25 December, 15:43, to 26 December, 00:17.** Nine rungs, all structure: "the probe session's ten finished pieces and nothing else". The tenth, a check of class files, stood in the test run before the launch. By his word of that morning. Six of the nine also make programs run that died.

## What is doubtful

- **The kind is my judgement, and nobody has sorted a second time.** For 180 of the 365 rungs a second kind fits too, and the data names it. If each such rung goes to its second kind, the leading kind still leads in periods 3 to 7 and in 11. In 8, 9, 10, 12 and 13 it doesn't: hole then leads. So the walls of batches 31 to 34, the bundles of small defects and the structure of batch 46 can also be read as holes of the language.
- **"One library" and "wall" divide the same road.** A rung of batch 31 or 34 stands on microGPT's way, since microGPT needs the library. I counted as wall only what names a line of microGPT or stops the program itself. Whoever counts both together gets 132 of 365.
- **From batch 37 to 40 a rung is a bundle.** It has the kind of its first defect.
- **"Who chose" has no sharp edge.** Mostly the coordinator briefed a planner, the planner cut the rungs, and he said yes. The data names whoever brought the piece in.
- **22 pieces are sorted by a title or a commit's message alone:** the nine steps of August, the small one before the eight rungs, the operators of 19 September, three rungs of batch 30, four of 40b and the four repairs of December. The data marks them.
- **Not counted as rungs:** repairs made at a landing, tests of the numerals on 10 November, and edits of the specification on 16 November and 24 December.
- **"No word of his"** rests on the marks and on the messages around each launch. I did not read the whole talk.
