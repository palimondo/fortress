# 3 October 2026: one workflow script for every climb batch, or a design for each

## My page, written before I opened the account

**What brought it up.** It was the morning after climb batch 9. The curator had just learned that probe P1 had written about 7M tokens without their knowing what it was, and they were asking where the weekly token pool goes. At 05:24 they asked about "the Opus and Fable experiments when we ask them to design the workflow", and wanted them designed, not run (75be9a4d-7e9f). At 06:26, in a long message mostly about P1 and token use, they put the question itself: is "the rigid structure of the batch", reused for each step of the climb, the wrong approach, and what would Opus or Fable devise if they got only the batch's goals (a4feba64-496e)? The coordinator offered three things: a measurement of where tokens go, two designs, and a comparison by Fable (8fc0eb90-bd3f). The curator took all three, first for batch 10 alone, which was already running, and the whole project afterwards (b74fce7a-fb42).

**First pair (06:44 to 07:05).** The designers were told not to open the script. But they were given sections 1 to 5 of batch 10's record, which carried batch 9's cost by stage and lines of the pipeline, and POSITIONS, with the rule on which model does what. Both came back with our pipeline, trimmed after the rungs: Fable 5.2M, Opus 4.3M (ffa9cbf2-a601, 649c2e11-4d25). The curator saw it from the results. "They both expect savings in the landing" sounded to them like a brief to improve on what we have, so not blind (f23fa073-31ca). The coordinator confirmed it (afd759f8-3826). The curator also asked for a readable page, and got one (849fffad-06b7).

**Blind pair (07:47 to 08:40).** The curator said "you have spoiled the experiment" and asked whether to run it again. They also asked for the second time how a batch's content is chosen (1fd9843e-efe5). That answer, errors of the checker sorted into three piles, went into PLAN (da009f90-ad0e, `ee8a2c526`). For the rerun a Sonnet worker wrote a brief of content only: the work, five rules, the machine's facts and prices, no word of the pipeline, no past cost. CLAUDE.md still reached the designers (f3a95197-a61e). The results were unlike ours and unlike each other: Fable 48 agents and 7.1M (822306f3-ac50), Opus 18 agents and 3.3M (32d14531-8ff3). Neither had a judge or a review of the merged tree (18344254-e55b). The blind Opus designer also saw two risks in batch 10's content. One of them, the missing `ImmutableArray`, was what a running worker had hit, and its partial guard led to a refusal (`reviews/batch-10-review.md`, section 5).

**Ultracode pair (10:43 to 17:24).** The curator read the page and asked who had made the estimates, since nobody knew whether they were right or off by a factor of ten, and since asking for them changes the design (78a02b35-cda0). The designers had made them, because the brief asked (f9eda3cb-3e6e). So all four designs were made under a cost constraint. At 10:59 the curator asked for a pair without one, priced afterwards by somebody else, and said what they were weighing: drop the fixed workflow and let a coordinator design one for each batch. Their worry was that such a designer would have to reinvent how to work safely in this repository, since no skill held that (d62dfbbd-c5d2). The coordinator gave this back in its own words and proposed the skill first (96118fdc-1cbc). The curator's yes at 16:12 was "create `fortress-repo` skill" (3f902948-2a32). The two designs followed (634ebd87-13ec).

**The prices.** One worker priced all six by one method, on batch 10 as measured: 6.3M, 21 agents, 5 h 33 min (33efad87-f2e5, `050ee4007`).

| Design | Agents | Price | Its own estimate |
|---|---|---|---|
| First Fable | 18 | 5.3M | 5.2M |
| First Opus | 15 | 5.2M | about 4.4M |
| Blind Fable | 46 | 7.5M | 7.1M |
| Blind Opus | 18 | 4.5M | 3.3M |
| Ultracode Opus | about 220 | about 31M, 27 h | none asked |
| Ultracode Fable | about 211 | about 37M, 36 h, 33M of it Fable | none asked |

The number of agents drives the cost: each pays 40K to 95K before its task, and a piece of split work repeats about a third of the whole. These are prices, not runs: no design was ever run. What each design would have found was never compared, though the curator had asked for that too (78a02b35-cda0).

**What came of it.** The day ended with the question open: "keep the fixed batch workflow, or let a coordinator design a workflow for each batch" (4df0237f-63cd). I found no answer of the curator's to it. On 8 October they wanted "the best of all these worlds" (63d242a6-69f1) and the redesign before batch 11 (fbe62e2a-5af4). `batch-redesign.md` then took parts from three of the six and kept one fixed script: the skeptic repairs what it finds, a judge rules only on a contested fix, there is no second skeptic, and briefs are short and point to the skill. It ran from batch 11 on. The study's README, closed on 10 October, still lists the question as waiting for the curator. The lasting gains are the `fortress-repo` skill, that redesign, and a way to ask for a design: content only, no past costs, no estimate, pricing by another.

**What I would tell a successor.** If you want to know what somebody would design afresh, what you hand over decides the answer. Costs and process words in the brief brought our own process back. A request for an estimate made it a cheap design. Knowledge of the repository has to come without the shape of the process, or the designer either copies us or starts from nothing.

## The account held against the days

I read only `10-03-batch-designs.yaml`. I did not open the neighbouring accounts, so where I say that something is missing, another account may tell it. This one names none.

**1. It does not say what came of the designs, and that is its weightiest gap.** Under `worked` it says that the designs "gave ideas that could be taken one by one", and it stops there. They were taken. On 8 October `coordinator/process-engineering/batch-redesign.md`, section 3, went through the six designs, said for each what was taken and why the rest was not, and the script changed: the skeptic repairs what it finds, a judge rules only on a contested fix, the second skeptic is gone, the briefs are short. The study's README says that batches 11 to 13 ran on it and wrote 5.0M, 5.4M and 7.2M, and that the second round fell from 20 to 28 percent of a batch to 3 to 6 percent. The account names neither file. Somebody who thinks about changing the batch script reads it as an experiment without consequence, and may set out to harvest the six designs again. Somebody who was there misses the reason why the day mattered.

**2. `open` is right, but it leaves the reader with less than is known.** I too found no answer of the curator's, and the README still listed the question as waiting when the study was closed on 10 October. But the account does not say that the work went on with one fixed script, redesigned, nor what that script then cost beside the 31M and 37M. A reader who has to raise the question again needs exactly this. It also leaves out that only cost was compared. The curator had asked at 10:43 to compare what each workflow would find, and whether its workers would keep adding to the gap ledger (78a02b35-cda0). Nobody did that.

**3. One of the ideas is credited to the wrong source.** `worked` lists "a checker that mends what it finds" among what the designs gave. In the first Opus design the checker may commit only "a correction that touches no code", and each refusal goes to a separate repair agent. In both blind designs a separate agent makes the fix too. That the skeptic itself repairs the code is the curator's proposal of 7 October (answered in b62e2670-4e50). `batch-redesign.md` is the likely source of the slip: its section 3 credits the first Opus design with it, while its section 2 says that this design used a separate agent. The other three ideas do stand in the designs.

**4. The lesson for the next such experiment has to be put together by the reader.** The account tells well how the first brief spoiled the answer and how the second and third were made. It never says the rule in one sentence: what is in the brief decides the design. Past costs and process words bring back the present process, a request for an estimate brings a cheap design, and knowledge of the repository has to come without the shape of the process. The parts lie in `wrong`, `method` 1 and `method` 2, and the reason for leaving out the estimate is a half sentence.

**5. The blind pair's designs are not described.** The account gives their price and number of agents. It does not say that, freed from our words, both dropped the judge and the review of the merged tree, cut the work finer, and gave the mechanical jobs to Sonnet (18344254-e55b, 822306f3-ac50, 32d14531-8ff3). That was the answer to the curator's question of what a model would design by itself. As it stands, the reader learns that the blinding was repaired, but not what it showed.

**6. Smaller points.**
- "What the most expensive designs bought" fits the Opus design for 31M. The dearest, Fable's for 37M, bought something else: two independent diagnoses of every group of errors, and three approaches with a judge for the hard ones (`design-pricing.md`, section 4).
- "The designers could open nothing else of the coordinator's files" says too much. They were told not to. The account itself shows, with the first pair, that a file can come into view all the same.
- The lasting product, the project's skill `fortress-repo`, appears as "a first skill", without its name. It began here, as the condition for the third pair (d62dfbbd-c5d2, 3f902948-2a32).
- How a batch's content is chosen, which the curator asked twice that day, is not told. It is in PLAN, so a word would do.

**What it has better than my page.**
- It starts at the right place. The question came up at 04:35, when the curator asked whether their own corrections of the script had spoiled what a model would do by itself (e45ae90e-b7d9). My page starts at 05:24 and misses this.
- It says how the curator noticed the spoiled blinding, and why that sign was proof: a designer who knew nothing of the workflow could not know that its landing is dear.
- It explains the pricing so that one can use it again, with the example of a third of a rung priced at 57 percent.
- It says what the blind Opus designer's hint was worth, why it came too late, and what the fault cost.

I checked its other figures against `design-pricing.md`, the batch 10 review and the messages, and found them right: the 7.7M and 6.9M, the 31 percent, all six prices with agents and hours, the errors of the estimates, and the 0.65M. All of its matter belongs to these days.

## The three things at the end

**Would somebody who was there find the days again?** Mostly yes. The three pairs, the spoiled blinding, the prices and the open question are there in the right order of cause. They would miss what the blind designs looked like, and that the skill and the redesigned script came out of this.

**What would somebody with the like work do differently because of it?** They would write a brief of content only, search it for process words, keep past costs out of it, let another worker price the result, and distrust a designer's own estimate. They would think twice before splitting work among many agents. But they would not know that the harvest was already brought in, nor what the redesigned script cost.

**Grade: 3.** It is sound, almost free of error and clear in its method, but it breaks off before the outcome.

**What in its build brought this about.** The account is bounded by its day, and every source in `from` is of 3 October, so what came of the matter five days later had no place. The fields add to this: `result` holds the prices, `worked` holds what the designs were good for, and none asks what was done with it. The nearest is `open`, which invites a sentence on what is lacking. Point 3 seems to come from the same cause: the list of ideas reads like the later redesign's list, taken over without saying that it is one. A sentence or two in `worked` and `open`, with `batch-redesign.md` and the study's README under `docs`, would close most of the gap.
