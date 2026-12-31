# 10-03, where a batch's tokens go: the days, and then the account

## What the day was

**What brought it up.** Climb batch 9 had landed in the night with 6.9M tokens written, and probe P1 had written 7.0M beside it. At 04:35 the curator said that he had to get good results without burning the week's tokens, and asked for "a review of, of where the waste is" (e45ae90e-b7d9). The first answers cleared the obvious suspects. Sharing the build had saved machine time and hardly any tokens (ab431e79-44e0; the pricing, ce46f356-c974: 245 of 425 builds avoidable, 7.3 hours, 0.87M tokens). Inside a batch no agent of batch 9 had let its cache lapse. P1's 6.6M was 19 waits longer than the five minutes for which a worker's cache lives, in a brief written by hand without the limit that the batch script has (5164e786-269e, 75c1be78-e212). So what was left was "what agents read and how many of them check each rung".

**The question.** At 06:26 the curator put it exactly (a4feba64-496e). Checking and rechecking is a price that he accepts: "I just want to understand whether that's it. Maybe There are some shared parts that could be amortized." Although the workers get maps and full context, each still explores: is that justified, and is there a lever? In the same message he asked whether the one fixed workflow is wrong altogether. The coordinator made three studies of it (8fc0eb90-bd3f), and the yes for all three came at 06:42 (b74fce7a-fb42). The measurement is one of them; the workflow designs are the others and went their own way, to the ultracode pair priced at 31M and 37M.

**The measurement** (worker a65c4632fd664fceb on Sonnet, `process-engineering/labor.md`, 67497a77ff; told at 07:16, b1937487-cee7). 43 transcripts of batches 8 and 9, 14.6M written:
- The fixed start of the agents is 19.5%, about 1.4M a batch. About 0.9M of that is the same text in every agent. The coordinator's message runs the two figures together.
- The agents' own thinking is 27%, the largest class. Roles that check hold 43%, the workers 37%.
- A worker explores beyond its brief for 10% of its tokens, mostly by searching. A worker has written about half its tokens before its first edit.
- 29% of what is read, an earlier agent of the batch had been given. For the followers of a rung that rereading of code and diff is the checking itself, so it is a ceiling and no saving.
- Eight levers, together 1M to 1.5M a batch by the coordinator's sum. The worker recommended none, and said that they overlap and that some work against each other.

**The shared start.** The biggest lever was to have the common text read from the cache, 0.15M to 0.9M. At 07:42 the curator remembered that this had been explored, with a negative answer: the whole message has to be identical. He asked for the archaeology and then for experiments to find a way around (88faad29-cff8). He was right: `batched-climb-plan.md`, section 8, had it since 09-18, with the closing words "not worth engineering around". A probe confirmed it within two minutes (wf_23daeb57-b9f; 25a89329-6e00): the same prompt, 62K read and nothing written; another last line, 35K read and 27K written again. The way around was to put the common text into the system prompt of a project agent type. It had to wait for the restart of the process at about 12:33, since types are read only then. At 12:43 it worked (wf_e2382567-828; ee34cc83-9f5d): the first agent wrote 21K, the next two read 17K and wrote 4K each. The message then claims too much: it sets the whole 1.5M of first calls in batch 10 against this, though most of that is each agent's own brief, and part is already read from the cache. A second idea, one identical prompt with the rung's part fetched by the first call, was never tried, nor an agent that keeps the cache warm.

**What came of it.** The curator did not answer either result; the day went on to the designs and the `fortress-repo` skill. No lever was decided that day. On 10-07 the figures explained to him why a small repair costs so much (33b9918c-bc46). The batch redesign of 10-08 then cut where the measurement pointed, at the number of agents and the size of briefs, and not at the cache: no second skeptic, the skeptic fixes what it finds, a head of 4K characters in place of 47K shared. Batches 11 to 13 wrote 5.9M on average against 6.95M, and the refusal chain fell from 20–28% to 3–6% (`skill-effect.md`). Agent types were deferred there (`batch-redesign.md`, point 14) and are not built to this day. A count of 23 December bounds the gain from one shared start at about 0.4M a batch, and corrects the condition: an agent need not *start* within five minutes of another, it is enough that one of the type is at work (`workflow-redesign-2026-12-23/evidence/08-tokens-and-waits.md`). The measuring scripts had been left in a scratchpad, and on 10-09 they had to be recovered from the transcripts (5439f36f-8f39).

---

# Then the two accounts

Two files tell this talk: `10-03-where-the-tokens-go.yaml` (the count) and `10-03-shared-brief-cache.yaml` (the cache). I held both against `labor.md`, the usage records of the six probe agents, the batch reviews and the messages. Nearly every number that I checked is right. The faults are in what the numbers are said to mean, and in the end of the story.

## What is wrong or missing, the weightiest first

1. **The 29% stands without its meaning (count).** "29 percent of what agents read had been read by an earlier agent of the same batch" is the direct answer to the curator's question about shared parts, and the account leaves it as a bare figure. `labor.md` says that the followers' rereading of source, specification and diff "is the checking itself", so that their 750K are "the ceiling for that reading, not a saving". Only the briefing read twice could be saved, 0.07M to 0.12M a batch. A reader with the like work before them will take 29% for waste and set out to remove it. The same holds for the curator's main question, whether checking is all of it. `labor.md` answers with a plain no and names what is not checking: the start, the thinking, the review's loop for one sentence, the one rewritten context. The account never gives that answer.

2. **The sum of the levers stands without its condition (count).** The account says "All eight together came to 1M to 1.5M". `labor.md` says that the levers overlap, and that cutting the shared opening by role works against sharing it through the cache. It gives no sum. The sum is the coordinator's, in b1937487-cee7. The two levers stand in the account side by side as if one could have both. That is the very choice that was made five days later, for the cutting.

3. **What it was used for is told wrongly (count, `worked`).** "The count also gave the prices by which designs for the batch workflow were compared that evening." The designs were priced on batch 10's measured cost by role, from `reviews/batch-10-review.md` (`design-pricing.md`, first line; 634ebd87-13ec, which the account cites, says the same). The count of batches 8 and 9 lent the way of counting and a few factors, such as the share of thinking.

4. **Neither says how it ended.** Both stop with "nothing was built". That is true of the day, but nobody learns that no lever was put to the curator for a decision, that the curator took up only the cache, and that neither probe result got an answer. The later course matters more to somebody who picks this up. The redesign of 10-08 cut the shared opening from 47K characters to a head of 4K and took out the second skeptic. So most of the text that the agent type was to share is no longer in the briefs. The agent type was deferred there by name (`batch-redesign.md`, point 14). A reader of the cache account alone would think that up to 0.9M a batch still lies there. The count of 23 December bounds it at about 0.4M.

5. **The five minutes are tied to the start of the agents (cache).** The account says that 24 agents wrote the system prompt anew "since the agent before them had started more than five minutes earlier", and that "only agents that start close to one another would gain". Each request that reads the cache renews it, so it is enough that another agent of the type is at work. The coordinator said it wrongly on the day (ee34cc83-9f5d), and `workflow-redesign-2026-12-23/evidence/08-tokens-and-waits.md`, part 2, corrects it. A designer who believes the account would order the starts of a batch for nothing.

6. **What set the question off is missing (count).** The account opens with the curator having seen only sums. The curator's reason was the week's budget. That morning it had also come out that sharing the build had saved hours but hardly any tokens, and that no agent of batch 9 had lost its cache in a wait. That is why the search turned to what agents read and how many there are. Somebody who was there would look for this turn first.

7. **How the September finding had closed is missing (cache).** The account says that it had been "found impossible". The record had said "not worth engineering around", with 7K tokens an agent as its measure, and nobody had tried a way around. This was the same morning on which the curator had complained of exactly this in the matter of the build cache. The likeness would tell a reader more than the mechanism does: ask what a "no" on record was measured on.

8. **Smaller.** Of the third lever, a narrower form was already in the batch script at 04:11 that day, before the count (`2360baf6c0`, finding 2: the repair reads only the rungs that its ruling names). "None of the levers was built that day" hides that.

## What they have better than my page

- The cache account cuts the coordinator's 1.5M down in the right place: it says that the sum counts the whole briefs. It also saw that the start of a probe agent, 21K, was smaller than an ordinary agent's system prompt and tools alone, 35K, although it held the long text. No message of the day says so, and it may be worth more than the sharing.
- The cache account explains why a shared opening does not hit, and how an agent type is made and started, so that somebody can do it from the text. My page only names it.
- The count account says how the count was made: each message once by its ID, thinking taken as the remainder. It also says that the thinking cannot be judged by it. Somebody who counts again needs this. It lacks that the scripts exist, in `tools/transcript-study/`.
- The wait of 289 seconds against those of 292 and 297 is correct by the review of batch 8, but belongs to the account of the waits. Here it takes room from the answer.

## Between the two files

The cut is sound: one is found by a person who asks where tokens go, the other by a person who wants to share a brief. The count points to the test with "The first lever was tried the same day, on a small scale, and worked", without the name of the other file and without its limit, so alone it promises too much. Told in neither is the choice between the two ways to a cheaper start: share the text, or shorten it and start fewer agents.

## The three answers

**Would somebody who was there find the day again?** The cache test, yes, nearly whole. The count, only in part: its figures are there, but not the worry about the week that led to it, nor the plain answer to "is that it?", nor that the talk then left it.

**What would somebody with the like work do differently?** With the cache account they would not try a shared opening again, would go straight to an agent type, and would plan for the restart. That is a real gain. They would also overrate what it brings and order the starts needlessly. With the count they would know the large classes and how to count, but could set out against the 29%, or add up levers that exclude each other.

**Grade: 3 for the two together** (the cache account 4, the count 3).

**What in the build brought it about.** The count's `result` is a list of shares in the order of the report, with no place that asks what the figures answer, so the question in `matter` is never closed. `worked` asks whether something worked, which does not suit a measurement, and so it was filled with a use that the sources do not bear out. `open` is written as of the evening of the day, and no field says what became of it later. So both files leave a door open that has since been half closed.
