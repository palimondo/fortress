# The review of a batch's plan before the start, batches 14 to 16 (2026-10-14 and 15)

## What these days were (written before the account was opened)

**The practice before.** An Opus planner drafts the batch's plan (`CLIMB-BATCH-<n>.md`), and one Fable reviewer corrects it in place, with a reason for each change, before the batch starts. Batches 9 to 13 went this way, and the batch manual said so (`climb-batch-workflow.md:37` at that time).

**How Fable dropped out.** On 13 October, before a night of work on the record and the coordinator skill, the curator said that he wanted no adversarial review by Fable, since it "always puts in like stupid ideas like keeping everything the way it was before"; Opus checks would do (`01df8cd2-4956.1`, `.2`). He meant that night's consolidation of the record. The skill writer made a standing rule of it in `delegating.md` ("An Opus worker is enough for a check"). The coordinator closed the held point as done without comparing the rule with his words, and then gave batch 14's plan to an Opus reviewer.

**How it came out.** At his go for batch 14 he asked in passing whether Fable had reviewed it (`4418bf34-ed69`). The coordinator said no, and gave his own word as the reason (`3a4cdab0-5743`). He answered: "No. Let Fable review the batches ... Not a blanket waiver of Fable review for batches!" (`830987d4-c486`). The Fable review ran after the Opus one, told to build on it, and batch 14 started at 00:52. In the morning he found the sentence in the skill himself and asked where it came from (`054103be-307f`). The coordinator traced it: overreach twice, by the writer who widened it and by itself who acted on it (`833d60fa-fba6`).

**How one accident became two.** For batch 15 the coordinator planned both reviews again, without saying that this was new (`bc15f993-58db`, `7e0ebc85-fa58`). The curator noticed: "Is this a new edition or were we always doing this? ... maybe we've accidentally increased the cost", and did they find different things? (`b50e43b6-0ea1`). The coordinator owned it as its own doing (`a9f440fa-03db`). He then saw a possible merit in it: perhaps Fable's confidence comes cheaper if Opus scouts the path, and a worker should extract the figures (`14b58ef4-f865`).

**What was measured** (Sonnet worker `aa24fc31680badccd`, brought in `1f2a63e7-819d`; tokens written):
- Fable alone, ten reviews: median 486K, 11.5 changes. Opus alone, two reviews: 473K and 495K, 10 and 12 changes. Fable after Opus: batch 14 385K and 6 changes; batch 15 was still running, at 698K.
- A Fable token weighs three to four times an Opus token against the limits, so an Opus review costs about a third of a Fable review there.
- The answer given: Opus first does not make Fable cheaper, and the pair roughly doubles the cost. The number of changes says nothing of their worth.

**What nobody said then.** I counted the tokens in the transcripts again. Batch 15's Fable review ended at 722K, with 5 changes (one of them the header's line). In one call of 356K it read nothing from the cache and wrote its context anew, of which about 306K had been written before. Without that it wrote about 416K. Batch 14's Opus re-check has the same (496K of 608K; the worker said so, but the coordinator did not pass it on), and so has batch 16's Fable review (256K of 676K; the boot note of that night gives it as 0.42M). So "698K, above Fable's usual cost" was a lapse of the cache. Two of the ten reviews by Fable alone hold such a call too (batches 7 and 12). With all of them taken out, Fable alone has a median of about 440K, and Fable after Opus wrote 385K and 416K. The answer given still stands: Opus first spares Fable little or nothing, and its own 480K come on top. But it rests on two cases.

**What the reviews found.**
- Batch 14, Opus: the coordinator's widened self-type rule was unsound for objects; four library declarations that the rule refuses and the earlier search had missed; the count stage's time limit. Fable, after it: that same rule needs the declarations' environment, which the checker's pass does not have as built; a test that compared the wrong values.
- Batch 15, Opus: ten corrections, among them that one call reads past the letter of P-48 and is listed for the curator, and that a repeated key in a map comprehension is specified. Fable: five small precisions, nothing that changed a rung's course.
- Batch 16, Fable alone: 13 changes. It cut row 697 from the plan, because that repair would have stopped every `SUM` under walk, and it replaced a test that went against two of the team's tests (`48788e86-5839`).
- Each review was by reading and search, and a review can be wrong too. In batch 16 the Fable review wrote that the compiler's library declares no abstract functional method. A probe for the curator's question found that it does, and corrected this and two other statements of the plan before the start (`2e70473ca0`, `1c86df66-5e4f`).

**What came of it.** From batch 16 on, Fable alone. The same day the skill writer put it into the skill: one Fable review of each batch's plan before the launch, with a go in advance, and the widened sentence went out of `delegating.md` (`cb9213556b`, `c74f01d5a1`). Batch 16's planner and review ran in the last percent of the week (`f2724649-10ea`, `9111181f-7642`), and on 16 October the curator asked once more, before his go, whether Fable's review was behind them (`b9d8690d-65cd`). Whether Opus alone could take this review at a third of the weight was put as his call (`1f2a63e7-819d`). He did not answer it in these days, and I found no answer to it in the weeks after. The batches after it that I looked at, 17 to 23, had their Fable review.

**What I would tell who takes over.** One Fable review, and not two reviews. If a step is added or a model changed, say so in the same message, since the curator found all three departures himself. Before one of his words becomes a rule, read the message it came from and keep its scope. When costs of two workers are compared, take out the calls that rewrite a lapsed cache.

(The paragraph "What nobody said then" was corrected after the account was opened, when I had counted all the reviews in the same way. The rest stands as it was first saved, but for the batch numbers in the last sentence of "What came of it".)

## The account held against the days

I read one account, `episodes/10-14-second-plan-review.yaml`. I did not open its neighbours, so I cannot say whether one of them tells what is missing here.

**What it lacks or has wrong, the weightiest first**

1. **How the curator's remark became a rule is not told.** The account says that the line "An Opus worker is enough for a check" "also stood in the coordinator's new skill", as if it were a second, separate thing. The coordinator's own trace says more (`833d60fa-fba6`). The skill writer made the line out of the curator's word for one night. The coordinator closed the held point as "held by the skill", and nobody compared the line with his words. Then the coordinator applied the line to batch 14. The curator found the sentence himself the next morning and asked whose it was (`054103be-307f`). Neither message is in the account's sources. For the one who was there, this exchange is a main part of the topic. For the one who was not, it is the most useful lesson: compare a rule with the message it comes from before the message is closed. The account files itself under "rule from one case", and does not show how that rule arose.

2. **The 722K of batch 15 misleads.** The account calls it "far above" the median and builds on it the sentence that the two reviews show no saving. About 306K of it is context written a second time after the cache had lapsed. Without that the review wrote about 416K, a usual size. The account explains the same effect for the Opus worker's second look, so a reader will believe that the other figures are free of it. The 676K of batch 16 holds 256K of the same kind. The conclusion stays right: with such calls taken out everywhere, Fable alone has a median of about 440K, and after Opus it wrote 385K and 416K. But a reader could learn from the account that a second reviewer gets dearer, or could plan a Fable review at 700K. Neither is so.

3. **The question under "open" reads as if it still waited.** I found no answer of the curator's to it in the weeks after. But the skill of today names Fable as the reader of each batch's plan "by his standing order" (`delegating.md`, "Before you send somebody"; `batch.md`). Somebody with a plan in hand should learn from the account that this is the order in force.

4. **It does not say that the change went unannounced.** The coordinator named both reviews to the curator for batch 15, but not that this departed from the manual. The curator found it himself, as he had found the missing Fable review before batch 14. The account says that he noticed, and leaves out what the coordinator should have done: say it when a step is added or a model is changed.

5. **It gives no hint that a review can be wrong.** In batch 16 the Fable review stated, from a search, that the compiler's library declares no abstract functional method. A probe found that it does, and the plan was corrected before the start (`2e70473ca0`). This is small, but the account otherwise shows only what the reviews caught.

**What is not of this matter.** The last paragraph of "worked", on the 9M tokens of batch 14, comes from another question of the curator's, about probes and preparation (`6f4f21e8-8f34`). Of it, only the 2.7M for the plan with its reviews helps here.

**What it has better than my page**
- It says clearly that Fable came second and built on Opus's work, so that nobody can tell what Fable alone would have found.
- It explains in its first lines why the model matters, by the weight of a Fable token.
- It gives the cost of the Opus worker's second look with its cause. The coordinator had not told the curator that.
- It is shorter, and its findings are told without the project's inner names.

The other figures and findings that I compared with the sources are right: the ten reviews, the two by Opus, the numbers of changes, what each review found on batch 14, and the repair that was taken out of batch 16.

## The three things at the end

**Would somebody who was there find the days again?** Mostly yes. The misread remark, the two double reviews, the curator's question, the measurement and the return to one review are all there and in order. They would miss the morning of 14 October, when the curator found the sentence in the skill and the coordinator traced it.

**What would somebody with the like work do differently because of it?** They would run one Fable review of a plan, and would not put an Opus review before it to save tokens. That is the right thing to do. They would not learn to hold a new rule against the words that it comes from, or to announce a changed step. They might also take a figure for a model's cost that is really the cost of a lapsed cache.

**Grade: 4.** The course of events and the conclusion are right. Points 1 and 2 should be mended, and each needs only a few sentences.

**What in the way it is built brought this about.** The field "why" asks for the cause of the mistake, and the account answers with two causes side by side. A chain of steps, each with its own hand, does not fit there easily, and the message that holds the chain came hours after the mistake was repaired, so it fell out of the sources. The figures under "worked" were completed from the transcripts after the days, which is good, but only the one cause that the measuring worker had named was carried along.
