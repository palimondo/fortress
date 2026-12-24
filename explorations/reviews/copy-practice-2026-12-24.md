<!-- How much the coordinating session's copies of itself limited the growth of its context since the rule of 2026-12-22, at what cost, what else feeds that context, and how well the session followed the rule without being reminded; for the curator's two questions of 2026-12-24, 06:43 UTC, by an Opus worker, from the transcripts, with the counting script beside it (copy-practice-2026-12-24/evidence/count.py). It judges the session that launched it, and takes nothing that the session says about its own conduct as evidence. -->

# The coordinator's copies of itself: what they saved, and whether it sent them on its own

The coordinator is the coordinating session. A copy is a subagent that starts with the coordinator's whole conversation, does a piece of work, and returns only its answer. The rule to work so landed in the `coordinator` skill at 07:50 UTC on 2026-12-22 (`1ada823110`), got its present words at 12:30 (`5cec424377`), and has been repeated by the message after each compaction since 19:12 (`ebbbac5b2f`). All times here are UTC.

## In short

**1. What the practice saved.**

- After the rule, up to 06:45 on 12-24, the coordinator sent 46 copies. They did 2.17M tokens of work. Their answers and the prompts that started them put 0.11M into the coordinator's context: one token for every 19 of work.
- The copies made about 4% of the context's growth outside the boots. The coordinator's own reading made 31%.
- Without the copies, the same work would have made that growth 1.5 to 1.8 times as large (an estimate).
- The context did not grow more slowly than before the rule: 12.9K tokens for each message of the curator's, against 12.8K in the week before. The copies took on work that came on top. The coordinator's own reading went up, not down.
- The extra cost is small: about 0.2M tokens written in two days. Every copy started from the coordinator's cache, and none lost its own.
- The boot after each compaction is the largest feed. The eleven boots put 2.52M into the context, as much as everything else together.

**2. How well the coordinator followed the rule on its own.**

- Partly. It sent 40 of the 46 copies without an order. But 17 of the 40 came within an hour after the curator had last spoken of copies. 23 came later than that.
- 21 times it did the search itself where a copy was due. The curator pointed out three of the 21.
- 17 of the 21 fall in one stretch, from 03:24 to 17:15 on 12-23, with two boots in it whose message repeats the rule. In those 14 hours it sent two copies, one of them ordered.
- The 21 searches cost about 0.18M of context more than copies would have: 7% of the growth outside the boots.

## 1. What the practice saved, and what it cost

### The size of the answers against the work

- Work: 2,171K tokens in 329 calls. That is what each copy's own context gained: what it read, its commands, its reasoning and its answer. All of it would have stayed in the coordinator's context.
- What came back: 72K of answers and 40K of prompts.
- The middle copy did 32K of work, answered in 1.4K, and took 1.3 minutes.
- The largest: closing the reports, 12-23 19:07, 246K of work for 1.5K; bringing the held notes into the repository, 12-23 09:50, 137K for 1.4K; the line on a run's card, 12-24 06:34, 132K for 2.7K.

Not all of the 2,171K was kept out of a context that would otherwise have held it:

- 7 copies wrote the boot note, 106K. Section 3 says why they saved little.
- 7 copies did filing or a longer job, 766K. A fresh worker could have done most of it, and then the coordinator's context would not have held it either.
- 32 copies answered a question, checked a claim or drafted a message, 1,299K of work for 77K back. This is the part that the coordinator would have done itself. So the saving is at least 1.2M, and at most 2.06M.

The growth outside the boots was 2,520K. With the smaller saving it would have been about 3.7M, with the larger about 4.6M. A context held 229K on average after its boot, so this is five to nine compactions that did not come, each with a boot of about 230K.

### The cost

- The copies wrote 2.19M tokens. The coordinator itself wrote 5.8M in the same time, and the 107 fresh workers outside the batch workflow 81M.
- Most of the 2.19M would have been written anyway, by whoever did the work. The extra is the starts, 83K in all (1.8K each), and the 112K of prompts and answers.
- Every copy's first call read the whole conversation from the coordinator's cache. The largest single write of any copy is 30K, so no copy's cache ran out.
- The copies read 173M cached tokens. That counts as almost nothing on the curator's plan. If that changed, it would be the main cost: a copy reads about 0.5M cached tokens at each call.
- For comparison, one cache of the coordinator that ran out after an idle hour, at 10:37 on 12-22, wrote 325K again. That is more than all the extra cost of the copies.
- A copy is cheaper than a fresh worker for a small job. The thirteen Sonnet scouts that fetched past words or past practice wrote 144K to 540K each, 227K in the middle. (Left out are the two large ones of 12-23 04:34, 1.1M and 2.5M, and the nine that sorted the chat.) The five copies that did such fetching wrote 16K to 59K. The scouts' tasks were partly larger, so this is an indication, not a comparison of equal jobs.

### Before and after

Growth outside the boots:

| | 12-06 to 12-14 | 12-15 to 12-21 | after the rule |
|---|---|---|---|
| contexts, from boot to compaction or clear | 20 | 13 | 11 |
| growth for each message of the curator's | 15.3K | 12.8K | 12.9K |
| growth in a turn that answers the curator, mean | 6.2K | 6.1K | 6.9K |
| the coordinator's own reading in such a turn, mean | 1.7K | 1.7K | 2.3K |
| own reading, share of the growth | 22% | 21% | 31% |
| such turns with two looks or more and 4K or more of own reading, and no copy | 11% | 10% | 15% |

- The coordinator's own reading and commands made 4.1K for each message in the week before the rule. After it, they made 5.4K, and the copies did 11.1K more. So four times as much was looked up for each message, and the copies took two thirds of it.
- Two things besides the rule changed. The model went from Opus 5.5 to Opus 5.6 at 06:22 on 12-22. And the curator's questions of these days were often about the process, whose answers lie in logs and transcripts. The only context on Opus 5.6 before the rule read 5.9K for each message, against 4.0K after it. One context is too few to conclude from.
- The rule's other half, at most 20K characters of own reading for one message, was passed in 15 of 184 turns (8%). In the two weeks before, turns of that size were 5%.

### What else feeds the context

A context starts at 117K to 124K (the system's text, the summary, the skills). The boot adds 207K to 245K. So 324K to 366K are taken before the first question. The growth after that, 2,520K over the eleven contexts:

- own reading, 790K, 31%;
- the coordinator's reasoning, 324K, 13%;
- workers' reports, 315K, 12%;
- its own commands and edits, 272K, 11%;
- briefs and messages to workers, 225K, 9%;
- results of other tools, 142K, 6%; the harness's texts and the skills, 131K, 5%; replies to the curator, 103K, 4%; notices, 66K, 3%; the curator's messages, 40K, 2%;
- the copies, prompts and answers, 107K, 4%. Two copies sent during a boot are not in this line.

The own reading of 790K, sorted by its commands:

- the 21 searches where a copy was due: 192K;
- the running batch, the machine and the backup: 189K. The rule leaves these to the coordinator. The large pieces are results read whole, such as 10.5K at 03:01 on 12-24 and 8.9K at 09:49 on 12-23;
- parts of the skills: 94K;
- workers' results that it took into the record itself on 12-22: 29K;
- about 200 other looks of about 1.3K each: 267K; and the output of commits and pushes: 20K.

So if every one of the 21 searches had gone to a copy, the growth would have been 7% smaller. The boots, the batch's results and the small looks are larger, and the rule does not touch them.

## 2. How well the coordinator followed the rule on its own

### Who started the copies

- **Ordered by the curator, 6:** what was meant by P-208 (12-22 12:23), the promises not recorded (12-23 09:14), where the question on batch 43 came from (12-23 18:39), closing the reports (12-23 19:07), and the two of 12-24 06:34.
- **Not ordered, within an hour after the curator last spoke of copies, in a remark or an order, 17:** 12-22 11:12, 11:21, 12:02, 12:18, 15:46 and 15:51; 12-23 03:22, 09:50, 17:15, 17:38, 17:44, 17:51, 18:08, 18:39, 18:40, 19:01 and 19:27.
- **Not ordered, later than an hour, 23:** 12-22 13:43, 13:49, 13:54, 14:05, 16:27, 18:07, 18:52, 18:53, 19:06, 19:24, 20:05, 20:23 (twice, the second after an accidental interrupt), 21:31 and 22:39; 12-23 02:03, 20:51, 21:45, 22:43 and 23:01; 12-24 00:00, 00:14 and 05:43.

The curator asked about the copies, or pointed out that one was missing, ten times without ordering one: 12-22 10:38, 11:14, 11:34, 12:17, 15:27, 16:28 and 16:33; 12-23 03:00, 16:45 and 17:01. At 16:28 on 12-22 the curator ordered the message after a compaction, "so that I don't have to remind you".

### The pattern: good for some hours after a reminder, then a lapse

- 12-22 08:01 to 10:59. At 08:02 the coordinator wrote that it would send a copy "for any longer research" from now on. It sent none in this context.
- 12-22 18:06 to 12-23 03:17, its best stretch: eleven copies in nine hours with no reminder. I found no search there that was due for a copy.
- 12-23 03:24 to 17:15, its worst. It answered the curator in 87 turns, and its context grew by 1.03M outside the boots. It sent two copies, and 17 searches were due for one. Both contexts of the morning filled up to the automatic compaction, at 07:57 and 13:40, the only two since the rule. It did delegate in this time: it started 50 fresh workers. The large jobs went out, and the small questions it searched itself.
- 12-23 17:15 to 19:27: eleven copies in two hours, after the remarks of 16:45 and 17:01. Two of them were ordered.

### Work that it did itself where a copy was due

I counted a search as due if one message of the curator's led to two looks or more, about 4K tokens or more, and none of the rule's exceptions held. The five worst, by what the whole turn added to the context:

- **12-22 11:12, 48K, other work of the same turn included:** whether the tests of review-queue item 709 stay. It read the item, the curator's messages, the tests and the facts itself. The curator asked at 11:14 whether a copy had done it. A copy on another question was running, and the rule says one at a time. The transcript does not show whether that was the reason.
- **12-23 08:10, 25K:** how far back the curator quotes. One listing of the transcript, with no limit on its lines, was most of 12K.
- **12-23 19:19, 24K:** how an earlier review of the chats was done, before it started five scouts.
- **12-23 08:31, 20K:** why the gate's logs are so large. Ten looks for an answer of 1,500 characters.
- **12-23 10:59, 20K:** what the 19 deleted files were.

The clearest is 12-23 03:28: 14.7K read in two looks, for an answer that fits in one sentence, that writing the record had never changed code.

The others: 12-22 15:23; 12-23 03:31, 03:36, 05:02, 05:12, 08:15, 08:40, 08:49, 14:23, 14:39, 14:46, 15:41, 16:36 and 17:00; 12-24 00:09. The curator pointed out 12-22 11:12, 12-22 15:23 (where no work was asked for at all) and 12-23 17:00.

- Together the 21 read 192K and wrote 39K of commands. Copies would have left about 2.4K each. So about 180K stayed in the context that need not have, or 7% of the growth outside the boots.
- **The cause, where the transcript shows one:** the coordinator judges each look by itself, as quick. At 03:36 on 12-23 it told the curator that a check of four steps "was quick, so I did it myself". It used the rule's exception, one quick look, for each look and not for each question. This reading of the cause is mine.
- The message after a compaction does not hold the practice up by itself. The two worst contexts both began with it.

Two other lapses:

- **12-22 08:08 to 09:33, 56K:** it took the results of three workers into the record itself. Two of those workers had been told in their briefs not to commit to `main` (06:41 and 08:44), against the skill's rule that a worker files its own result. The remedy here is the brief, not a copy.
- **12-23 16:45:** it wrote a worker's instructions and a note before it answered the curator, who pointed it out.

## 3. Copies that were not worth sending, and work that went to the wrong place

- **The boot note just before a compaction, 7 copies, 106K.** The compaction empties the context anyway. It came 1 to 15 minutes later in four cases (12-22 13:54, 12-23 18:08, 19:27 and 22:43). These copies did no harm, since they cost little more than doing it directly. They needed the longest prompts, because the coordinator dictated the state to a copy that already had it.
- **12-22 12:23, what was meant by P-208.** Ordered. 4.5K of work, all of it from the conversation. The curator wrote at 15:38 that the result was "even harder or more dogmatic", and P-208 was taken out.
- **12-22 11:21, where the context went.** It was asked what had been avoidable. The curator answered that this was the wrong question.
- **12-22 15:46 and 15:51, a study and a hook against repeated faults, 84K.** The curator turned both down. The work was unwanted. That it went to a copy was right.
- **A copy where the rule names a fresh worker:** what can run in parallel at the batch's end (12-23 03:22, 117K), the times of the gather (12-22 18:53, 48K), and closing the reports from a list on file (12-23 20:51 and 21:45, 106K). Each stood on its own. Nothing was lost by it: the context gained no more than with a worker, and a copy starts cheaper.
- **A fresh worker where a copy was the better fit:** recording what the curator had just decided in the conversation (12-22 15:56, 19:06 and 21:31). The coordinator had to write the decisions out in briefs of 3.4K to 5.6K characters. The workers wrote 253K, 340K and 476K tokens. Copies that filed or closed something wrote 30K to 247K. The skill itself asks for an Opus writer for such entries, so this follows a rule. The jobs were not equal, so the numbers are an indication.

## 4. What this points to in the rule

Named only, not designed:

- "One quick look" should count for the question, not for each look.
- Writing the boot note right before a compaction is a poor example of work for a copy.
- "One copy at a time" leaves open what to do with a second question while a copy runs.
- Small fetches of past words go to a fresh Sonnet scout by `references/delegating.md`. A copy looks several times cheaper in tokens written.
- The boot, and the batch's results read whole, feed the context more than the missed copies do. No rule limits the second.

## How it was counted

`explorations/reviews/copy-practice-2026-12-24/evidence/count.py` prints every number of sections 1 and 2, except those named under "By hand":

    python3 -I count.py ~/.claude/projects/-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d.jsonl 2026-12-24T06:45

It needs the folder of the same name beside the transcript, which holds the copies' and the workers' transcripts. The backup, on the branch `transcripts-blinded`, holds both in parts; "blinded" is only a leftover of the container's name.

- **Exact, from the usage of each call:** the size of the context at each call, a copy's work, tokens written and cached reads, the growth of each context, its boot and its start. "After the rule" starts at the boot of 08:01 on 12-22, eleven minutes after the rule landed.
- **Estimates:** the split of the growth into its feeds. New input between two calls is exact as a sum, and its parts share it by their characters. Output is split at 3.0 characters a token for text and 2.4 for tool calls, and the rest is reasoning. An image counts as 3,900 characters. Expect about 10% of error in a part. The two savings of section 1 rest on the view that the coordinator would have done the same work as the copy, which nobody can check.
- **By hand:** which copies were ordered or came after a remark; which of the 31 turns above the limits were due for a copy (20, with 12-23 16:36 added just under the limit); the sorting of the own reading by its commands. Left out of the due ones, as the rule's exceptions, or as steps and skill parts that the coordinator reads itself: 12-22 11:02 and 16:04; 12-23 03:08, 03:44, 03:58, 08:28, 08:59, 16:56, 19:00, 19:06 and 23:00. At 23:00 it read a 14K report whole, for a question that the curator wanted to discuss. That is over the 20K characters, but the rule lets it read an ask's ground itself.
- **Limits:** two days are a small sample. The model, the questions and the rule changed together. A turn's cause is known only where the coordinator wrote it, since its reasoning is not in the transcript.

Earlier reports that this one builds on: `coordinator-fork-join-2026-12-19.md` (what a copy is and what its cache does), `self-check-readers-2026-12-19.md` (a copy as a checker of the record), and `../coordinator/process-engineering/week-review-2026-12-18/evidence/context-scouts-2026-12-18.md` (what the boot holds).

For FACTS: none. Defects: none. Questions for the curator: none.
