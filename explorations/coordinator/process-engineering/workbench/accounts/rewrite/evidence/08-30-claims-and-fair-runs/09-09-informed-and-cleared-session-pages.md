# The coordinator's own microGPT (Run B2) beside Run B, 9 to 10 September 2026

## The days, from the sources

**What brought it up.** The curator wanted a last, best microGPT in Fortress: matrix-level autodiff, definitions that typeset like the papers' formulas, everything learned so far given to the worker. That was Run B. It was to run in the session of the earlier blinded run, which the curator cleared with `/clear` and started with one line (7294fe7c). Three minutes later they asked the coordinator: "Do you want to do your own attempt here given your context? After compaction?" (98514e2d).

**The terms.** The coordinator said yes, and said why it was the worse candidate: it was "the most anchored agent that exists for this problem" (b31cd441). Two runs under one brief from opposite ends would be a second sample: if both reached one form, that form was probably canonical. It set three conditions: an own folder, `explorations/run-b2/`; it reviews neither run, independent workers do; probes go to Opus workers, while reading, design and program stay in its own thread, with the design state committed because of compaction. It wrote this and a five-step list for afterwards into `explorations/microgpt-run-b-handover.md` (fb9638c127), was compacted, and resumed on the curator's word (5ca0f001).

**The run, 01:06 to 02:05.** First an inventory of mechanisms from the specification's table of contents, then three autodiff skeletons, each checked by finite differences and rendered before the choice. It chose functional backprop: `value object Node(data, pullback)`, nothing mutable. The program matched the Python reference to 9e-16 over two training steps and three replayed samples (9383d85b). The article was published at 01:49, before the worker who replicated its language claims had reported; that worker then disproved one of them (`w |hs|` is no syntax error), and the article went out again twice. At 01:10 the curator had sent a reminder of the agreed delegation to workers (49f4f88d); it was read only at 01:51. The coordinator looked the agreement up in its own transcript and gave the gap table to a worker too (454fafa6). Run B, in the other session, finished at 02:26 (01a57f71). It had built the functional shape as well, measured it as exponential in fan-out depth (6.9 s against 0.2 s at depth 10), and taken a tape.

**The detour over the integration.** Asked to describe the integration before starting (bf5f5fd0), the coordinator listed import, reviews, comparison, ledger. The curator doubted it and had a worker find out how the earlier runs had been integrated (647feed0). The findings showed that the handover had kept the names of the steps and lost their content, and proposed the full strict review again (f9b49701). That was not what the curator meant: they wanted the exploration record of each run kept, and a lighter review later (0e2a14da). Out of it came eight process records in one format, and this shape for the reviews: one per run, each with a table of the earlier reviews' adopt lists, then one comparison of B with B2 and a short look at the field, no four-way comparison (0d98fdb5, "Go" 6a170d92).

**What came of it** (25ddc493; `explorations/reviews/run-b-phase1.md`, `run-b2-phase1.md`, `run-b-vs-run-b2.md`).
- By eye B2 won 6 pairs, B 5, with 4 ties; yet B was judged the stronger artifact. It covers more of the reference, checks the engine that ships by finite differences, and worked through the adopt lists with reasons. Against all earlier runs the two together were better on 12 pairs, equal on 2, worse on 1.
- B2 had the best engine, one-line attention and heads, and the better evidence: 102 committed probe outputs, where B had lost its own to the root `.gitignore`. It took 60 minutes against 91 and 44% of the main thread's output tokens.
- B2's faults were claims made and not tried: "no row broadcasting" as a reason for entry-by-entry code, a range subscript called blocked, Adam "identical line by line". It left no record of working the adopt lists, which the brief demanded and which came out of reviews that it had commissioned itself.
- The reviewer's sentence on the two conditions: the prepared session's advantage is "visible in cost and invisible in quality", and two specimens settle nothing. The conditions also differed by accident: the built table of contents is gitignored, so only B2 had it.
- The two runs met almost disjoint gaps: of the 55 ledger rows that they found, they share 10 (`explorations/gap-cross-run.md`).

**The end, 10 September.** The coordinator had asked whether to add the missing adopt-list table to B2's article. The curator did not understand the question (fa0cb2a5). Explained, the coordinator advised leaving the article as the run had left it, since strategies were being compared; the curator said "Write it" (fb713a6c). It was written in as a section marked as added after the review, and the three claims were corrected (d1ea5524, 4c199391d9). One blemish: "a fast pre-check", which the review counts as missed, stands there as rejected with a reason.

**Afterwards.** The pattern was used again on 14 September: Run C3 was to be to C2 "as B2 was to B", compacted and resumed from a handover (950ba089, 21372c78).

---

# The account held against the days

What I checked: the talk of 8 September 21:30 to 10 September 23:59, the brief, the handover, the three reviews, the process record of B2, the cross-run gap analysis, and the commits. I read only this one account. The briefs of the review workers could not be fetched any more, so what the account says that the comparing worker "was told" I could check only against the review's own text, which fits it.

## What it lacks, weightiest first

1. **The two runs came to different designs, and the account does not say so.** The second sample was justified by one question: do both sessions land on the same form (b31cd441)? They did not. The cleared session built a tape with a mutable slot for the gradient. The coordinator built nodes of a value and a pullback, with nothing mutable. Run B had built that second shape too and dropped it after measuring that its cost grows exponentially with fan-out depth (6,950 ms against 198 ms at depth 10). The coordinator named the repeated work in its design note as "a small constant factor, measured later", and its full step then took about 10 s against 1 s for the forward pass. The reviewer still called its engine the best rendered one in the tree. The account says only that six pairs went to the coordinator, and not which. Somebody who was there misses the heart of B2; somebody who was not does not learn that the choice between the two shapes was open, nor what each costs.

2. **The gain of a second run is missing.** Of the 55 gaps that the two runs found, they share 10. In the words of the analysis, two ports of one program "met almost disjoint halves of the language" (`explorations/gap-cross-run.md`, 25ddc493). Against the best earlier versions, the two runs together were better on 12 pairs, equal on 2 and worse on 1. The account mentions that this was compared and gives no outcome. Both numbers bear on the question with which a later reader comes: is a second run by the same brief worth its hour?

3. **The lesson came back five days later, and the account ends before it.** On 14 September the pattern was repeated on purpose, Run C3 beside Run C2 (950ba089, 21372c78). `explorations/reviews/run-c2-vs-run-c3.md` ends: "The lesson for the coordinator is the one B2 already taught and this session did not fully apply: three of C3's 'Fortress cannot' rulings were habits, not probes, and a blinded round without those habits did the things." This is the best evidence that there is for the account's own point, and it softens its `open`, "two specimens settle nothing". It lies outside the two days, but one sentence with the path would do.

4. **The morning's talk about the integration is not told.** Between the end of the runs and the reviews lie two and a half hours in which the curator stopped the coordinator's plan. A worker found that the handover had kept the names of the review steps and lost their content in the compaction (f9b49701). The coordinator then wanted the full strict regime back, and the curator corrected that: they wanted the record of each run's exploration, and a lighter review later (0e2a14da). The form of the reviews that the account describes under `method` is the result of this talk (0d98fdb5, 6a170d92); the account gives it as if it had been so from the start. Somebody who was there would look for this. It may have an account of its own, which I have not looked for; then a pointer is enough.

5. **How the coordinator prepared itself is thin.** Before the compaction it wrote its conditions and a five-step list into the handover, and it committed its design state as it went. The curator's reminder about delegation to workers was sent at 01:10 and read only at 01:51 (49f4f88d), and brought the gap table to a worker. For somebody who is to make such an attempt again, the handover is the part to copy, and it was copied for C3. The account gives neither its path, `explorations/microgpt-run-b-handover.md`, nor that of the brief, `experiment/RUN_B_BRIEF.md` at 848dfd9f20.

## What it has wrong

1. **"The first two cost the coordinator the two pairs that it lost most heavily."** Only the first did. The entry-by-entry calculation on rows cost the pairs RMSNorm and softmax. The claim about the range led to the `positions` list in the embedding, a pair that the coordinator won. The mistake is the reviewer's own, in the closing judgement (section I); the same review has it right in section E, points 1 and 2. The account took over the summary and not the finding.

2. **"The article was published twice before the workers who were to reproduce its claims had come back. One of them then refuted a claim."** The order was another. It was published at 01:49 with the claims not yet reproduced. The worker refuted one, the program and the article were corrected at 01:53, and the second publication at 01:56 already carried the correction. Still out at that time was the worker who compiled the list of gaps, and it found one more overstatement, which led to the third publication at 02:05. The fault stands, but it was one early publication on the claims, not two. This too comes from a sentence of the reviews; their own record numbers and the commits show the order.

3. **`why` is given as a cause.** It is the reviewer's reading of one pair, and the next paragraph of the same review limits it. The account does name the reviewer and has the limit under `open`, so this is minor. But its title states the result without the limit, and the title is what most readers see.

4. Small: the correction of 10 September says "five missed" and "one rejected" over a table that shows three missed. The "fast pre-check", which the review counts as missed, was given a reason after the fact there, though the section promises not to do that. The account passes this correction on as clean.

## What it has that is not of these days' matter

Nothing of weight. All of it belongs here.

## What it has better than mine

- It sets out the conditions of the comparison, what was equal and what differed, in an order that somebody could repeat. Mine scatters this over the story.
- It tells the adopt lists of both sides in numbers, 18 items each, and so shows the plainest difference between the two runs. Mine gives only one side.
- It adds the workers' tokens to the coordinator's, so "cheaper" is a fair statement.
- It explains its terms. A reader without the days can follow every sentence, and the faults are told plainly as the coordinator's own.
- Its numbers are right wherever I checked them.

## The three things

**Would somebody who was there find the days again?** In part. The question, the terms, the verdict, the faults and the curator's "Write it" are there and recognisable. The two designs, the curator's correction of the integration plan and their late-read reminder are not. What is left reads as a clean experiment, and the days were an hour of building followed by a morning of finding out what was wanted from it.

**What would somebody with the like work do differently because of it?** They would try to achieve a thing before writing that it can't be done, write down a verdict for each item of a list that the brief names, and publish only after the claims have been reproduced. They would not expect that an informed session does better work by being informed. These are good effects, and they have to draw them themselves, since no sentence says them. They would not learn that a second run finds other gaps, that an informed session's habits are where its false "can't" come from, or what the functional engine costs.

**Grade: 3.** It is clear, fair and mostly right, and it would mislead nobody badly. It lacks the outcome of the question for which the second run was made, and has one wrong cause and one wrong order.

**What in the way it is built brought this about.** Its `result`, `wrong`, `why` and `worked` rest almost wholly on the closing judgement of one review and on one message of the coordinator's (25ddc493). So it repeats the two slips of that review, which a look at the sections and times behind it would have shown, and it leaves out what the review treats elsewhere. The title poses the days as a contest between two conditions. Whatever is not a point for one side, such as the differing designs, the gaps and the talk about the integration, then had no field to stand in. And the limit to two days cut off the repetition on 14 September, which answers part of its `open`.
