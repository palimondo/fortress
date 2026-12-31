<!-- What changed after climb batch 42 that took the share of missed rows in the ledger study's report from 11 to 50 %: the line that asked each rung to list the open rows of its files, and say why they stay, dropped out of the batch records with climb batch 43's trimmed record of 23 December 2026. By batch, with what each was given. The number shows less writing down and not more gaps left; the role files' rewrite of the same day is not the cause, as the report says. Found on 30 December by a clone of the coordinator. -->

# What changed after climb batch 42?

My task: what took the share of overlooked rows from 11 to 50 % after climb batch 42.

**Answer: the line that asked each rung to list its open rows dropped out of the batch records on 23 December, with batch 43. The number mostly shows less writing down. Rungs left about as many known gaps beside them as before.**

**By batch (missed of all times a row was left)**
- 42: 7 of 33 (21 %)
- 42b: 3 of 29 (10 %)
- 42c: 4 of 43 (9 %)
- 42d: 7 of 47 (15 %)
- 43: 7 of 15 (47 %)
- 44: 9 of 13 (69 %)
- 44b: 26 of 40 (65 %)
- 45: 20 of 40 (50 %)
- 46: 15 of 47 (32 %)

The 11 % is the share over 36b to 42d.

**What they were given**
- **37 to 42d:** the "Points to report" of the rungs' sections held "Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3)". It went on from record to record. No standing text had it: not the batch script, its manual or the role texts (searched in the word-for-word copy `b85d964e26`).
- **43 (record 23 Dec, 03:07 to 03:19 UTC):** the first draft still had a form of it: such a row "is yours only if its repair is as known and as small as your section's steps; else say in one line why it stays" (`64b86bac61`). At 03:08 he asked for a smaller overnight batch "of obvious fixes with known solutions" (`ee96fb5e`). The trimmed version says "none takes an open row beyond its section's, whatever file it edits" (`b81a4e33d7`). The duty to say why was gone with it. He didn't ask for that.
- **44 to 46:** the records don't name P-180 and don't ask for the list. Many rungs applied finished patches: all nine in 46, all three in 44.
- **The role files' rewrite of 23 Dec, 17:35 (`e26f6a9bd4`), didn't remove it,** since it was never there. It came after batch 43 had landed. The order entered the role files for the first time on 28 Dec (`af119126ac`).

**More overlooking, or less writing?**
- 42 to 42d: 42 rungs left a row 152 times, 21 of them missed. 43 to 46: 41 rungs, 155 times, 77 missed. So the total for each rung is the same, 3.6 and 3.8. What moved is the split between "left with a reason" and "nobody named it".
- The reasons were often thin. In 65 of the 131 kept times of batch 42 the reason is, by a word search, the rung's own section.
- Mending didn't get worse: 42 to 42d closed 36 of 899 open rows that cite their files (4 %), 43 to 46 closed 109 of 1,041 (10 %).
- The loss is still real: a row that nobody names can't be weighed by the skeptic, the review or him. By the judges' reasons, climb batches 43 (N: R-807, R-1558), 44b (B: R-1148, R-1232), 45 (N: R-446; T: R-1315) and 46 (A: R-1764; C: R-1369) rewrote the very lines or the place of a gap without a word on it. At R-507 and R-691 a rung changed the method around the gap, and not necessarily that line.

**Wrong in the report:** "after the role files had left that out", and in PLAN, BOOT and what he was told ("my rewrite of the role files on 23 December left the order out"). It should say: the order stood only in the batch records, and batch 43's record dropped it.

**Not checked:** whether the planner or the coordinator worded batch 43's trimmed sentence. I read the record's versions, not that agent's transcript.
