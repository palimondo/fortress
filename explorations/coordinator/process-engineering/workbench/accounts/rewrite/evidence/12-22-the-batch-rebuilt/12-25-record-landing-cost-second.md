# The record landing, 25 December 2026: what it costs and what it is good for

## The days, before the account was opened

The record landing is the workflow (`explorations/coordinator/tools/record-landing/`) that runs after each climb batch. It brings the facts file, the curator's decisions, the plan and the review queue in line with what landed, then the worker skill with its chapter on how our Fortress differs, then two pages. Its design was approved on 2 November.

**What brought it up.** Batch 45's landing was running that morning. At 11:04 UTC its last step stopped, because a file that the coordinator had written had no line in INDEX. A clone added the line and pushed, and the second half was started as a run of its own. Just then the curator asked why the landing is "so long and costly token-wise", said "We must be doing something very wrong here", and wanted the purpose first, from the time of the design, then the real spend of each phase and whether the phases pay for themselves, by a separate worker (52fe9382-be61). They saw two runs in the app and asked whether there were two procedures (9131c64c-f23e, cb382c0a-ff09). There is one, which had broken in the middle (bc7df2f0-abed, 2b7487b3-024a). They then asked for a breakdown: the skill, or the pages for them? What holds it up? Can parts run side by side? (b9ec5a8a-ecfd). This went to the running worker word for word (332214d0-165e).

**The answer** came at 11:35 (661caa70-2381; `process-engineering/record-landing-2026-12-25/REPORT.md`, fa8d015624). Means of eleven whole landings, 8 to 24 December: 146 minutes, 5.9M tokens written, 3.8 % of a normal week.

- The record: 71 minutes, 56 %. The chapter with its quiz: 48 minutes, 27 %. The rest of the skill: 12 minutes, 6 %. The page of skill changes: 13 minutes, 9 %. The revival page and pushes: 2 minutes, 1 %.
- For 111 of the 146 minutes a single agent thinks and writes. The record's steps are a true chain. The rest waits only because the script puts it last. Side by side it would take about 85 minutes and save no tokens.
- It pays: finding and correcting what the batch made false (about 14 serious places), clearing finished lines from the plan, one check, the revival page.
- It does not pay, by the study: the second polish of the facts, since the batch has had its own record writer since batch 44 (53 % of 874 facts needed nothing); the chapter's own run (something new in 3 of 16 landings); much of the checking (92 of 145 failures stood in text that the same landing had just written); the page of skill changes.
- The other half of the purpose, a record that stays small, "never worked": the facts file went from 277K to 955K characters.

**The proposal and its end.** The coordinator asked to take out the chapter's own run and the page: 61 minutes, 36 %. The curator did not understand the replay that was mentioned beside it and asked how it would work and what it would cost (1491ddab-1c19). The coordinator separated the two: two steps leave now; a landing with two agents in place of 26 is tried later on batches 45 and 42d, for about 3M tokens (deeab6db-4bad). At 12:05 the curator refused: "You're not taking anything out of the lending yet" (7e81fced-b705). No reason was given. The same message turned to the growth of the facts file, which had startled them at 11:52 (767c4f86-a7a9), and called the coordinator's reply on that full of false premises. The landing stayed as it was (81d1ecac-b49f). The replay was never run.

**How it went on.** The growth became the talk of the afternoon. For the landing it brought these things:

- "Never worked" is true and blames the wrong place. Over 90 % of the growth comes in before the landing sees it (f2748de8-a532). The landing's rewrites of 75 batch facts left them 1.5K longer altogether. Facts from probes and reviews mostly never reach it (9c6bf1ad-bb50).
- The curator described what they had meant it to be: workers write as it comes, and the landing cuts and compresses for clarity (a33c4f22-7f5d). That job had a reusable tool, the clarity workflow, which the coordinator had to be sent to find (46d938b4-fd28).
- One part does what it was meant to: warnings about closed gaps leave the skill, 139 of 139, because the rule is written down and checked (e79f2594-ade2).
- In the evening the curator turned a clean-up of 16 facts that only the landing had rewritten into a test of the landing: if the clarity workflow changes them, there is a gap to mend (428cf20d-5785). In 11 of 16 a sentence would have misled a reader, and the landing could have seen 10 of the 12 faults. Nobody in it holds a standing sentence against its source (48d5aad5-6b0f).
- The repair, a stricter checker for about 0.5M tokens a landing, was tried blind on two old landings. It was expected to catch four faults and caught none, so it did not go in. The trial cost 1.2M (38411436-db6c).

**What came of it.** Nothing was cut from the landing or added to its checker. Batch 46's landing ran whole in the night, from 02:27 to about 04:36. What changed stands around it: the clarity workflow now runs on the batch's own facts before the landing, and on those from beside the batches after it. In its first run 14 of 26 new facts held a misleading sentence (93341bbe-4f38). That run wrote 5.9M tokens for 29 entries, as much as a whole landing. So the day that asked why this work is so dear ended with it dearer and the facts truer. The study's cuts are still a proposal without a yes.

For somebody who takes this over: the shares of the phases are firm; the claim that the polish is useless rests on wording and not on truth, and the evening's test qualifies it; and a change to the checker has to be replayed on old landings before it is believed.

## The account held against the days

I checked its numbers and its story against the talk, the study's report, the evening's evidence (`question-walkthrough-2026-12-25/evidence/18-…` and `19-…`) and the commits. I found nothing in it that is plainly wrong. What follows is mostly what it leaves out, the weightiest first.

**What it lacks**

1. **The price of the step that was added, and what that step found.** The outcome ends with one sentence: the clarity workflow "was set before the landing for the facts that a batch writes". It doesn't say that the first run, that same night, wrote 5.9M tokens for 29 entries, as much as a whole landing, and that the landing waited for its longest part, 68 minutes. Nor does it say that 14 of the 26 facts of batch 46 held a sentence that would have misled a reader, and that the texts became 21 % longer (93341bbe-4f38; evidence 19; ead13210a2). This is an account of what the work after a batch costs. Somebody who was not there takes 146 minutes and 5.9M as today's price, when the work on the record after a batch now costs about twice that. They also miss the best measured reason for paying it.
2. **The purpose, told in one place.** The curator asked for the purpose first, and the topic names it. The account says that they asked, and then gives only two reasons that no longer held and one that did. It leaves out two others that the report found in the curator's words: the work was to be taken off the coordinator's full context, and the rungs' own record keeping was to stay minimal so that they keep to the code. It also leaves out how the curator put it again that afternoon: workers write whatever comes naturally, and the landing cuts and compresses it for clarity (a33c4f22-7f5d). Those two reasons still hold. Whoever shortens the landing without knowing them could push the work back onto the workers or the coordinator.
3. **The one part that was shown to work as meant.** Of 139 warnings about closed gaps in the worker skill, all 139 had gone, because the rule is written down and each landing checks it gap by gap (e79f2594-ade2). The account lists "the rest of the skill" as paying and gives no ground. This would be the ground, and also the pattern to copy: a named rule with a check on each item worked, while a general order to compare did not.
4. **What the failed trial did find.** The account says that the changed checker found none of its four faults. It leaves out that the two readers reported 48 other faults, that 19 entries still had such a fault on 26 December, and that these were corrected (evidence 18, section 6; 680e900510). Without this, a reader concludes that a second look for truth finds nothing. In fact it finds other things than the ones expected.

**What is not of these days' matter:** nothing that should go. The repair of the public page's script is a side matter, but it belongs to one of the phases and is short.

**What could mislead**

- "The second pass over the wording of facts" stands under what does not pay, and the evening's finding stands two fields earlier. Item 5 of the method does join them, but a reader who goes straight to the result sees only the study's verdict. One clause there would do: the pass over the wording can go, but the reading for truth can't, and nobody in the landing did it.
- The script of the public page is said to have stopped because the form of a line had changed. By the commit (b2bbe54ebb), one of the six stops was a landing commit that git did not know. This changes little.

**What it has better than my page**

- It says that this was the fifth complaint since November, that numbers had been given twice, and that nothing had been done. This explains the tone of the question, and I had left it out.
- It explains why the premise failed: the design had left consolidation to another tool, and the curator had not been told so when they said yes to it. That is the most useful finding of the day about how the workflow came to be, and my page lacks it.
- The method can be used again as it stands: a test for "it pays", the look at whether a refused passage was written by the same run, and the warning that a phase's own verdict cannot test that phase.
- It keeps the accidental trial of one landing for three batches, and the small proposals that are still open, with their numbers.
- It says plainly that the refusal came without a reason, and "for now and not for good". It doesn't invent a motive.

## The three things

**Would somebody who was there find the days again?** Yes. The two runs in the app, the questions passed on while the worker was at work, the two proposals mixed in one paragraph, the refusal, and the turn to the growth of the facts are all there, in their order and with their causes. They would miss their own sentence on what the landing was for, and the night's result, which was the first thing reported to them the next morning.

**What would somebody with the like work do differently because of it?** They would look for the purpose before they measure, and measure over many runs. They would not take a phase's own verdict as proof that the phase is needless. They would put one proposal in a question and not two. They would not cut the landing without a new yes, and they would know which replay to run first. But they would reckon with a price that is half of the present one, and they would not know that the reading for truth has since been bought separately and what it brought.

**Grade: 4.** It is true, well ordered and useful. It needs three or four added sentences, not a new telling.

**What in the way it is built brought the gaps about.** The account follows the study closely, and its fields for cost and result are filled from the study's report alone, which was finished at 11:35. What the afternoon and the night added stands in the last paragraph of the course and in one sentence of the outcome, without its numbers. The sources listed for the outcome end at 22:58 UTC on the 25th, so the message of the next morning that gives the result of the change was not used, although the commit that made the change is named. And no field asks for the purpose by name, so it was spread over the course as reasons that failed.
