# Batch designs, 2026-10-03: held against the days

## The days, written before the account was opened

**What brought it up.** Batch 9 had just cost 6.9M tokens and the curator feared running out of the week. At 04:35 (e45ae90e-b7d9) they asked something wider than cost: they had steered the batch script by feedback after every round. Had that bent a design that the model would have made better from the goals alone? The coordinator wrote this down as an experiment for later (a99ffc34-00ef, E2 and E3). At 05:24 the curator checked that the designs would only be written and not run (75be9a4d-7e9f, 1dab9aa3-9d66). At 06:26 they asked it plainly: is "the rigid structure of the batch that we are using and reusing for each climb" the wrong approach, and what would Opus or Fable plan from the goals (a4feba64-496e)? At 06:42 they chose the scope: batch 10 first, because it was running and could be compared, the whole project afterwards (b74fce7a-fb42, c827c8eb-2956).

**First pair, 06:44 to 07:05.** Both designs kept our workers, skeptics and repair round and cut the landing: Fable 5.2M, Opus 4.3M by their own estimates (ffa9cbf2-a601, 649c2e11-4d25). The curator asked how the two had been briefed, and noticed that designers who "expect savings in the landing" must have known our process (f23fa073-31ca). They had. The coordinator had called them "blind to our pipeline", but the brief sent them to the batch record's sections 1 to 5, with batch 9's cost by stage and lines for the skeptic in them, and to POSITIONS with our rule on model tiers (afd759f8-3826). The curator: "you have spoiled the experiment" (1fd9843e-efe5). They also had to ask twice how a batch's content is chosen (da009f90-ad0e).

**Blind pair, 07:51 to 08:28.** A Sonnet worker wrote a brief of content only: the four pieces of work, five rules, the machine's facts and prices. No word of our pipeline, no past costs, no rule on tiers; only CLAUDE.md still leaked (9aedf099-aa3b, f3a95197-a61e). Now the two went apart: Fable 48 agents and 7.1M, Opus 18 agents and 3.3M (822306f3-ac50, 32d14531-8ff3). Reading for the design, Opus also named two risks in batch 10's content. One of them (`ImmutableArray` is missing from the compiler's library) was what batch 10's rung C really was refused over (`reviews/batch-10-review.md`, section 5).

**Ultracode pair, 10:43 to 17:24.** The curator asked who had made the estimates (78a02b35-cda0). The briefs had demanded them and gave a price sheet, so all four were designs under a cost constraint (f9eda3cb-3e6e). That was not what they wanted to weigh. They wanted designs with cost no constraint, priced afterwards by somebody else, in order to decide: "what if I dropped our existing workflow" and let a coordinator design one for each batch? Their worry was that such a designer would reinvent how to build, test and recover in this repository, since no skill held that (d62dfbbd-c5d2). The coordinator proposed to write the skill first (96118fdc-1cbc). The yes came at 16:12 (3f902948-2a32), and `fortress-repo` was born of it, with the pipeline's shape kept out so that designers stay unsteered (8bcc0816-399a). Both designs were in by 16:55 (634ebd87-13ec).

**The price** (33efad87-f2e5; `design-pricing.md`, 050ee40073), one method, calibrated on batch 10 as it ran (6.3M, 21 agents, 5 h 33 min): first Fable 5.3M, first Opus 5.2M, blind Fable 7.5M, blind Opus 4.5M, ultracode Opus about 31M (220 agents, 27 h), ultracode Fable about 37M (211 agents, 36 h, 33M of it Fable). The number of agents costs most: each pays 40K to 95K before its task, and splitting work repeats about a third of it. Self-estimates were 1.3 to 2 times too long in time, and both Opus designs priced checking too low. Ultracode Opus bought checks that batch 10 lacked, such as a last judge who walks through what "done" means. No design was ever run; these are prices, not measurements.

**How it ended.** At 17:24 the question stood open: keep the fixed workflow, or design one for each batch (4df0237f-63cd). The curator did not answer it that day. Several of their thoughts of 10:43 were put on a list and not answered: run the designs on branches, merge the first pair into a third, is batch 10 representative, would blind workers feed the gap ledger.

**What came of it later.** On 10-08 the curator asked for "the best of all these worlds" (63d242a6-69f1), and `batch-redesign.md` improved the fixed workflow from the designs: from first Opus the checker's findings are fixed without a second checker, a judge rules only on what is contested, from blind Opus short briefs. Batches 11 to 13 ran on it at 5.0M to 7.2M. On 10-10 an Opus judgement called the question settled for the fixed workflow, to be closed at the curator's word (918f3931-408f). I found no such word.

**To hand on.** What a designer is shown decides what the design looks like; whoever reads "blind" should check the brief. A designer asked for an estimate designs to a cost. Let somebody else price, on a measured run.

## The account held against the days

I checked the account's numbers and its sentences on the designs against the messages, the briefs, the six designs, `design-pricing.md` and the review of batch 10. I found one imprecise phrase (point 2) and no wrong fact. The points stand in the order of their weight.

**1. It lacks what became of the question.** The account ends with "no answer came that day", and its `open` lists the Fable comparison and the whole-project designs as "still to come". That is true of 3 October. A reader months later, about to decide how to run a batch, takes the question for untouched and may order the same experiment again. The sources say more:
- On 8 October the curator asked for the best of all six designs (63d242a6-69f1).
- `coordinator/process-engineering/batch-redesign.md`, section 3, says what was taken from each design and what was not. The fixed script was kept and changed: the skeptic fixes what it finds, a judge rules only on a contested fix, there is no second skeptic, and the briefs are short.
- Batches 11 to 13 ran on it at 5.0M to 7.2M tokens. On 10 October a judgement by Opus called the question settled for the fixed script, to be closed at the curator's word (918f3931-408f). I found no such word.
- The study's README counts the Fable comparison as done by that redesign and has dropped the whole-project designs from its order.

These events lie outside the account's day. One sentence in `open` that names `batch-redesign.md`, or that file in `docs`, would be enough. If a later account tells of the redesign, a pointer to it does the same.

**2. One phrase can mislead somebody who knows the project.** Point 5 of the course says that for a library repair "the test is the checker's count of errors". The project has two measurements. The "count" is the short one, which stood at 1 before and after batch 10. The one meant here is the "distance", the errors that the checker still reports on the one library, which fell from 340 to 253. A worker who takes "count" at its word runs the measurement that does not move. "The number of errors that the checker reports on the library, called the distance" would be right.

**3. It lacks the middle way that the curator thought of.** At 10:43 (78a02b35-cda0) the curator said that perhaps the best strategy is to have a content-only brief gathered for every batch and a workflow designed for the shape of that batch. They gave a reason for doubt too: our script was shaped to cover every kind of work met so far, while the blind designers fitted theirs to this one batch. The account keeps only "whether batch 10 is a fair sample of the work". For somebody who weighs the question again, this is the strongest argument on both sides, and it costs one sentence.

**What it has that is not of these days' matter:** nothing that disturbs. The last paragraph of `outcome`, on how a batch's content is chosen, is a side matter, but the curator asked for it twice in this talk and the pointer to PLAN is useful.

**What it has better than my page:**
- The price of blinding. Leaving out the words about the workflow also left out a decision, and four designers then asked the curator something already decided. I had missed this as a lesson. Whoever writes the next blind brief will use it.
- How the blind brief was made: three files, a list of forbidden words, two searches. That can be done again from the account alone.
- The caution that each brief was tried once with each model and that more than one thing changed from pair to pair. My page states "what a designer is shown decides what the design looks like" more firmly than the days allow.
- The method of pricing with its 35 percent rule, which makes the prices understandable and repeatable.
- The story of `ImmutableArray` told to its end: the worker had met the wall hours before, and the hint came too late to save the refusal.
- What `/ultracode` is, in four sentences.

## Verdict

**Would somebody who was there find the days again?** Yes. The order of the three pairs, the curator's objection after each, and what each objection changed are all there and rightly attributed. They would miss only the thought in point 3.

**What would somebody with the like work do differently because of it?** They would check what a brief gives away before calling a designer blind, and go through the decisions that the blinding removes. They would ask no estimate of a designer whose design is to be free of cost, and have a separate worker price it on a measured run. They would hold the number of agents down, and take single ideas from a design instead of the whole. What they could not learn is that this last step has already been taken, and how it went.

**Grade: 4.** It is accurate, complete for its day and useful. It needs the pointer to what followed and the corrected phrase, and gains from one more sentence on the curator's middle way.

**What in its build brought the shortfall about.** The account is closed at the end of its one day, and `open` is written as of that evening. For an episode that ends with a question put and not answered, this leaves out the part that a later reader needs most.
