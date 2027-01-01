# The record landing's cost, 25 December 2026

## The days, before the account was opened

**What brought it up.** On the morning of 25 December the record landing of climb batch 45 was running. (It is the workflow that brings facts, decisions, plan, review queue and the worker skill in line after a batch.) At 11:07 UTC the curator asked why it is "so long and costly token-wise". He gave the order of the analysis himself: first the purpose, out of the time when it was designed, then the real tokens of each phase, and whether each pays for itself. A separate worker should do it (`52fe9382-be61`).

**The two runs.** He then saw a second run in the app and asked whether there are two procedures (`9131c64c-f23e`, `cb382c0a-ff09`). There is one. The first run had stopped at its last step, because a note that the coordinator had written that morning had no line in INDEX. The rest was started as a run of its own (`bc7df2f0-abed`, `2b7487b3-024a`). At 11:15 he asked for more: is most of it the skill or the pages for him, what holds the clock, can parts run in parallel (`b9ec5a8a-ecfd`). The coordinator passed that on to the worker and gave the times it knew (`332214d0-165e`).

**What the worker found** (`process-engineering/record-landing-2026-12-25/REPORT.md`, commit `fa8d015624`; told in `661caa70-2381`). Means of eleven whole landings, 8 to 24 December: 146 minutes, 5.9M tokens written, 3.8 % of a normal week.

| Phase | Minutes | Cost | Does it pay? |
|---|---|---|---|
| The record (sort, write, check, fix, judge) | 71 | 56 % | Yes for what a batch made false (about 14 serious places), for clearing PLAN, and for one check. No for polishing facts: 53 % of 874 needed nothing |
| The chapter `revival-changes.md` with its quiz | 48 | 27 % | Not as a run of its own: something new in 3 of 16 landings |
| The rest of the worker skill | 12 | 6 % | Yes |
| The page of skill changes | 13 | 9 % | No, the curator's last comment was ten days old |
| The revival page, last pushes | 2 | 1 % | Yes |

For 111 of the 146 minutes one agent works alone. In parallel it would take about 85 minutes and save no tokens. Of 145 failures that the check found, at least 92 stood in text that the same landing had just written. Two premises of November had failed: the landing never kept the record small (FACTS went from 277K to 955K characters), and since batch 44 the batch has a record writer of its own.

**The proposal and the answer.** The coordinator asked to take out the chapter's own run and the page (61 minutes, 36 %). A landing with two agents in place of 26 was to be tried later by a replay of batches 45 and 42d. The curator didn't understand how that would work and what it would cost (`1491ddab-1c19`), and the coordinator explained (`deeab6db-4bad`). At 12:05 he wrote: "You're not taking anything out of the lending yet" (`7e81fced-b705`). He gave no reason. The landing stayed as it was (`81d1ecac-b49f`). I found no later message that takes the cut or the replay up again, and on 31 December the script still has both parts.

**Where the talk went instead.** One half sentence of the report caught him: "The second half never worked: the facts file grew …" (`767c4f86-a7a9`). The coordinator answered with a consolidation, and he rejected its premises. In the afternoon the coordinator saw what had set him off: not the size, but that a step which should prevent the growth runs after every batch and doesn't (`100f5bf3-34b1`, "Bingo" in `226f8321-8eaa`). Counting then showed that the sentence blamed the wrong place. The landing makes only 7 % of the growth; 57 % comes with the batches and 35 % from probes and reviews (`f2748de8-a532`, corrected in `9c6bf1ad-bb50`).

**What the evening added about the landing's worth.** The curator had the clarity workflow run on 16 facts that had only had the landing's pass, as a test of the landing (`428cf20d-5785`). In 11 of the 16 a sentence would have misled its reader; the landing could have seen 10 of the 12 mistakes (`48d5aad5-6b0f`). A stronger check, estimated at 0.5M tokens for each landing, was tried on two old landings with blind readers. It caught none of the four known mistakes and was not put in (`38411436-db6c`). Instead the clarity workflow now takes the batch's own facts before the landing (commit `2c91720c6b`). At batch 46 it found 14 of 26 facts misleading (`93341bbe-4f38`). So "the polish doesn't pay" was half right: polishing the wording doesn't, holding old sentences against their source does, and the landing did not do that.

**What came of it.** The report, no cut, and one small repair: the script of the revival page no longer stops when a sentence of PLAN is reworded (`b2bbe54ebb`). For whoever takes this over: the cut is refused for now, not decided for good, and the replay was never run.

## The account held against the days

I held `episodes/12-25-record-landing-cost.yaml` against the talk, the report `fa8d015624`, the worker's brief and its last message. Every figure that I checked stands in the report as the account gives it. The points below come in the order of their weight.

**1. It stops at noon, and the same evening changed what its main verdict means.** The account says that the second pass over the wording of facts does not pay, and leaves open whether that pass ever helped anybody. That evening the curator had the clarity workflow run on 16 facts that had only had the landing's pass, expressly as a test of the landing (`428cf20d-5785`). In 11 of the 16 a sentence would have misled its reader, and the landing could have seen 10 of the 12 mistakes (`48d5aad5-6b0f`). The report on it takes up this very study and agrees "in part": the work on wording found none of the twelve, but "a second reader is still worth having, for truth and not for wording" (`question-walkthrough-2026-12-25/evidence/18-what-the-landing-leaves.md`, section 5). A stronger check for the landing was tried on two old landings and caught none of four known mistakes (`38411436-db6c`). Since commit `2c91720c6b` the clarity workflow takes the batch's facts before the landing. Somebody who was not there and reads only this account would cut the pass over the facts and believe that nothing is lost. The evening may be told in another account, which I did not open. Then this one needs one sentence and a pointer to it.

**2. The title promises a split by phase, and the text does not give it.** The curator's own question was whether most of it is the skill or the pages (`b9ec5a8a-ecfd`), and the answer was: neither, 56 % of the cost is the record itself. That sentence is missing. The account has the 71 minutes of the record under `why` and the 48 of the chapter under `worked`. It gives no share for either, and nothing for the rest of the skill (12 minutes, 6 %) or for the page alone (13 minutes, 9 %). One line would do: record 71 minutes and 56 %, chapter 48 and 27 %, rest of the skill 12 and 6 %, page of skill changes 13 and 9 %, public page and pushes 2 and 1 %.

**3. It does not say how things stand now.** The refusal was "yet" (`7e81fced-b705`), and the account says "for the time being", which is right. A reader months later needs the next sentence: I found no later message that takes up the cut or the replay, and on 31 December the script still runs the chapter and the page. So the proposal can be put to the curator again, and it was neither carried out nor turned down for good.

**4. The growth of FACTS has too small a place.** The account gives "it never had" kept the record small as a failed reason, and closes with growth that the landing "will not stop". It lacks the count of the same day that puts this right: only 7 % of the growth comes from the landings, 57 % with the batches, 35 % from probes and reviews (`9c6bf1ad-bb50`). It also lacks that this half sentence of the report was what caught the curator (`767c4f86-a7a9`, `226f8321-8eaa`), and that it turned the talk away from the cut. Somebody who was there remembers the day by that. For the other reader the 7 % is enough.

**5. One link is firmer than its source.** The account says that the curator wanted the plan for consolidating the record thought through "first". The message refuses the cut in one sentence and then asks for a better proposal on the consolidation, as the focus beside the next batch. It gives no reason for the refusal and no order between the two.

**6. Smaller gaps.**
- The curator did not understand the proposal at first (`1491ddab-1c19`), because the question about two cuts and the idea of a replay stood in one paragraph. "Asked for a yes twice" hides that, and it is a lesson for whoever puts the cut to the curator again.
- "About half of these places" were named by nobody else: the report adds that at the landing of that very day it was 1 of 11, and counts this among the things it is least sure of.
- `measure.py` and `stages.tsv` beside the report repeat the whole measurement. Whoever has the like work would want them named.
- The landing of that day broke off at its last step over a line missing in INDEX that was not its own, and ran in two halves. The report proposes the repair. The account has nothing of it.

**What it has better than my page.** Its `method` is the best part: purpose first, then the price over enough runs, then the test by who used the result, with cases sought on both sides, and a brief that left open whether anything was wrong. I had passed over that, and it is what carries over to other work. It also has the unplanned trial of batches 43, 44 and 44b with one landing, the reason why the design never made the landing keep the record small, and the short landing step by step. Nothing in it is foreign to the topic.

**Would somebody who was there find the days again?** The forenoon up to 12:05, yes: the question, the report, the proposal and the refusal are all there and right. They would miss the two runs that confused the curator, and what the report set off in the afternoon and evening.

**What would somebody with the like work do differently because of it?** They would ask of each phase who used its result, before making it faster, and would know that running things in parallel saves time and no tokens. They would not propose the two cuts as if they were new. They could also drop the pass over the facts too lightly, for want of point 1.

**Grade: 4.** What it says is right, and its method is of use. Points 1 to 3 need about four sentences.

**What in its build brought the gaps about.** The account is cut to one phase of the talk (105), and its sources end with the refusal at 12:05. What tested the verdict lies in later phases under other topics, and no field asks what became of a finding afterwards. The figures by phase are spread over `wrong`, `why`, `worked` and `not_taken`, because the form sorts by the role of a statement and not by the phases that the topic is about. So nobody saw that the split itself is missing.
