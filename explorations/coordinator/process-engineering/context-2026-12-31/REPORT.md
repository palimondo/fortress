<!-- What filled the coordinating session's context and what was spent, 29 to 31 December 2026, for the curator's question of 31 December, 11:19 UTC, by an Opus worker, from the transcripts. It judges the session that launched it, and takes nothing that the session says about its own conduct as evidence. -->

# What filled the coordinating session's context, 29 to 31 December 2026

Session `fe616d40`. All times are UTC. Sizes are tokens. A message is named by its ID.

- **Stretch A:** from the compaction of 29 December, 13:23, to the automatic compaction of 31 December. Its last call was at 09:33, and the compaction was done at 09:38.
- **Stretch B:** from there to 11:20 on 31 December, when this count was made.

## The answer

1. **B looks full because of the boot, not the talk.** The context window showed 295K. Of that, 133K was there before the first step, and the boot with its first looks brought it to 264K. The hour and a half after it added 31K.
2. **In A, clones were used a lot, but not where it counted most.** 32 clones ran, and little of their work reached the context. Yet the session built one piece of work itself, the accounts of past episodes, and that alone took 114K, a fifth of all growth after the boot.
3. **About 165K of A's 549K after the boot could have stayed out** (an estimate, section 4). A would then have ended near 620K and not at 784K, short of the automatic compaction.
4. **The week went to the workers, not to the session.** A took about 15 points of the week. The session itself took 0.7 of them, and the lens on the batches 7.4.

## 1. Size and growth

| | A | B |
|---|---|---|
| Before the first step | 120K | 133K |
| After the boot | 229K at 13:24, 234K with the decisions' titles at 13:26 | 264K at 09:52 |
| At the end | 784K at 09:33 | 295K when he asked, 297K after the answer |
| Growth after the boot | 549K | 33K |

A had three working spells, with long pauses between them:

- 29 December, 13:26 to 14:32: 234K to 293K, some 53K an hour.
- 30 December, 02:35 to 04:34: 293K to 484K, 96K an hour.
- 31 December, 06:29 to 09:33: 485K to 784K, 97K an hour.

For each message of the curator's, A grew by about 10K after the boot. From 22 to 24 December it was 12.9K (`explorations/reviews/copy-practice-2026-12-24.md`).

The compaction that ended A was automatic, at 785K. Two messages of his arrived while it ran (`86c833d1-1da3`, `acbf201b-35de`). The boot note had last been touched at 08:41 (`86f6555bea`), so it did not hold the last hour.

## 2. What filled it

### Stretch A after the boot: 549K, largest first

- **The session's own output, 210K.** Over the whole stretch it was 217K: 69K of thinking, about 34K of text for the curator, and the rest, about 114K, commands and briefs. By length, some six tenths of that last part are Bash scripts, and three tenths are prompts for workers.
- **Results of its own Bash calls, 145K.** 31 results of 3K and more, the boot's included, make three quarters of all Bash results.
- **Reports and notifications of clones, workers and workflows, 122K.** 34 notices from clones brought 53K, about 1.6K each. 17 reports of fresh workers brought 46K, about 2.7K each. Three ends of workflows brought 12K. The rest is small notices.
- **Receipts of the launches, 19K:** 0.4K for each of 47.
- **Other tools, about 13K,** such as the list of sessions and loaded tool descriptions, and the skill `workflow-authoring`, 6K.
- **Hooks, 12K.** Most of it is one text of about 750 characters, printed 31 times in A and B, at each write to the held list, the boot note or the decisions.
- **The curator's own messages, 11K,** in 55 messages.
- **Reminders of the app, 9K.**

### The boot

**A, 120K to 234K,** in the short form that he had ordered (`a9765526-469f`):

- before the first step: the system prompt and tool descriptions, 62K; the list of skills, about 9K; the rest, 50K, is mostly the summary and the old copies of both skills that the app puts back;
- the two skills, loaded again: 24K;
- the facts by their openings: 28K;
- the parts on the record and on sending workers: 20K;
- the held list: 12K. The plan and the boot note: 10K. The decisions' titles: 7K. Checks and small things: 6K;
- its own output: 7K.

**B, 133K to 264K:** the same texts. On top came the README and the four briefs for the probe session, 13K, and looks at the workbench for his question on the flow lens.

In both, the skills stand in the context twice: the copy that the app puts back (about 12K in A and 15K in B, estimated from the length) and the one that the boot loads.

### The largest single items after the boot

| Time | ID of the result | Size | What |
|---|---|---|---|
| 12-29 13:34 | `4e6b64c3-4e7d` | 11.6K | The report of the ledger study, read whole |
| 12-30 02:49 | `626ba2c2-edd1` | 7.5K | The study of how the curator asks |
| 12-31 08:12 | `070971ba-3199` | 6.3K | The skill for writing workflows |
| 12-29 13:34 | `2944ec74-84cc` | 6.1K | Final words of the study's agents, from the run's journal |
| 12-31 08:05 | `a9646d27-e7f7` | 6.0K | What the timeline's worker had read |
| 12-31 08:29 | `91327af3-ccc3` | 5.9K | First trial account, and what its checkers changed |
| 12-31 09:12 | `86f1697a-7db3` | 5.6K | Trial episodes, and what the checkers called weak |
| 12-31 08:29 | `f1ca416c-6c8a` | 5.5K | The list of phases |
| 12-30 04:22 | `98253001-b805` | 5.1K | Its own report, read again after a fresh reader's mends |

The largest turn was 31 December, 08:29: 42K. In B the largest items are all of the boot: 15.8K (`7a54e9ab-d1b1`), 13.6K (`88e3bdaf-f347`) and 12.3K (`1421bc81-5d89`).

## 3. What was spent

Tokens written, as the skill defines them, and points of the week as `week.py` reckons them.

| | A written | A, points | B written | B, points |
|---|---|---|---|---|
| The session itself | 1.3M | 0.7 | 0.2M | 0.1 |
| Clones | 4.9M | 1.8 | 0.3M | 0.1 |
| Fresh workers | 9.4M | 2.8 | 0.4M | 0.1 |
| Workflows | 9.0M | 2.1 | none | none |
| Headless sessions | 34.1M | 7.7 | 2.3M | 0.7 |
| Together | 58.7M | 15.1 | 3.2M | 1.0 |

The probe session, which this one woke at 10:00, took another 5.2M and 1.4 points in B. By this reckoning the week stood at 33 % on 29 December, 13:24, and at 50 % on 31 December, 11:21.

- **The lens on the batches** is half of A: 31.4M in headless readers, and 0.5M for the worker that ran them. With its rest in B it comes to about 33M and 7.7 points. The curator had said that the budget could be used liberally (`5d99a077-0a69`). The message that told him of the launch named no cost (`6c3ab1aa-e02e`). He heard "about seven points" when it was done (`11aa0f46-e400`).
- **The first form of the accounts** took 6.3M. 4.5M of it is the run over the other 31 stretches. It started before he had seen the two trial accounts (`dbd2017a-1428`), and he stopped it ten minutes later over their form (`8893a67f-4beb`). The returned work was kept for reuse.

**The whole context was written to the cache anew twice,** both times in A, after a pause much longer than the hour that the cache lives:

- 30 December, 02:35, after 12 hours: 231K (`e85d7251-62d9`).
- 31 December, 06:29, after 26 hours: 423K (`57e706ec-f4a6`).

That is half of what the session itself wrote in A. Nothing in its way of working caused it. Only a compaction before the long pause would have made it smaller. In B it did not happen. Each compaction also starts the cache anew, with 50K in A and 63K in B.

## 4. Judged by the skill

The skill says: "When all you need from a piece of work is its answer, a clone of you does it", and that a job which stands on its own goes to a fresh worker. The curator had asked for it once more at the start of A (`1260d74a-b820`).

### What should have gone to somebody else

The savings are estimates. A clone's launch, receipt and report took about 2.3K, and that is taken off.

1. **The accounts of episodes, 31 December, 08:12 to 09:12: 114K, some 85K too many.** The session wrote the briefs, the program that cuts the stretches, the check script and the workflow, and reworked them three times (`48b2a78f-bcce`, `240a52aa-b6fa`, `fa036911-7481`). It looked up the form of message IDs and turned a sample into YAML by hand (`7c47543a-ea78`, `755a47b6-7098`). This is a job that stands on its own. The lens on the batches, a like job that ran at the same time, went to a worker, and cost the context a brief and a report. What belonged to the session here was the talk with the curator on the form, and a look at one or two trial pieces.
2. **The second form of the ledger report, 30 December, 04:09 to 04:28: 39K, some 25K too many.** Six clones brought the finds. The session then wrote the report itself, read their notes for it, read the report again after the fresh reader, and put in one more section (`38a4ed77-a949`, `98253001-b805`, `c59e57d8-49d9`). A clone could have written it from the same finds.
3. **Seven looks for one answer each: 46K, some 30K too many.**
   - How the curator asks, 20K, for an answer of ten lines (30 December, 02:48). He objected at once (`5b23862e-4494`), and the session named the mistake itself.
   - How the batch script builds each role's message, 5.5K (04:07).
   - What the timeline's worker had read, 6.0K (31 December, 08:05).
   - How the flow lens is stored, 6.1K (09:03).
   - Three small ones: the batches around 23 November, 3.2K (`ed775bb0-3e1d`), which batches had four tools, 2.2K (`24be8d4a-1540`), how "lens" is defined, 2.9K (`38e480bf-06f5`). A clone saves little on these. A narrower command would have done.
4. **B has little of this.** Looks at the workbench's storage and at the backup script (`725d69b6-f44c`, `433af4b8-c119`) took about 4K.

### Reports longer than their use

- **Five test and cold-read reports of 31 December, 08:36 to 08:43: 18K, some 15K too many.** They tested a text that a clone was mending. The session passed them on in one message that pointed to the transcripts (`410e0b01-5950`), and filed the four answers. The testers should have written their answers into files and handed back a line each.
- **The journal of the ledger study, 6K** (`2944ec74-84cc`). The same agents' work stood in the report that was read in the same turn, and in the notice of the run's end.
- **The prompts for clones.** The skill wants one fixed sentence, and a few words for the question. The middle prompt had 1,100 characters. Over 33 clones that is some 8K that the clones knew already.
- The other clones' reports were in proportion: about 1.6K each. What the 33 clones of A and B took in and thought, 1.9M, stayed out.

### What rightly stayed

- Reading the ledger study's report and decision P-180 (16K). Three options were put to the curator on that ground.
- Reading a trial account, a trial episode and the four probe briefs before they went on: that is judging a worker's work.
- The page of settled skill changes (3.8K), since it steers how the two work together.
- Writing the held list, the boot note and the curator's own account. The skill gives that to the session alone.
- The boot. It is large, but it follows his short form.

### What the sum means

About 165K of 549K, three tenths. At the pace of that morning this is more than an hour and a half of further talk. Two thirds of it is making things, the accounts and a report, and not looking things up. The hook that asks for a clone when a message arrives counts long looks. It counted 3 by the session and 12 by clones up to 09:02 on 31 December, and it does not see that the session is building something.

## 5. How this was counted

- **Context:** the method of `explorations/coordinator/tools/turn-spend.py`. Between two calls of the model, the context grows by the output of the first and by what came after it. That growth is measured, and shared out among the items by their length. A small script on top gave each item its message ID. The sums fit: they give the 784K within the rounding.
- **What stood there before the first step** is measured as a whole. Its parts are estimated at 3 characters a token.
- **Thinking** is from the transcript's own field. The split between text and commands is by length.
- **Spend:** `workbench.py` and its `week.py`, split at the compaction's end, 09:38:54. The points are fitted to the usage pages that the curator pasted. The last one is of 29 December, so the shares are estimates.
- **A trap:** `turn-spend.py` puts a message that waited during a compaction into the stretch before it. With `--until 2026-12-31T09:38`, its sum for A ends at 827K, 43K too high.

**Not counted:** what the two compactions themselves cost, since they leave no line in the transcript; calls of the app without a line, about a twentieth by `week.py`; this worker's own cost after 11:20. Whether a clone would have found the same is not tested. The savings rest on what like jobs brought back.
