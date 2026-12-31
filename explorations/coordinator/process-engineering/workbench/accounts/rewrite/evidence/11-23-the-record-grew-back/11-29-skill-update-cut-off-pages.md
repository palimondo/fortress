# The skill's update after climb batches 36b, 37 and 37b (2026-11-29 to 2026-12-05)

## The days, as I found them before opening the account

**What it is about.** After each climb batch, the record-landing workflow used to do everything in one run: the record (FACTS, POSITIONS, ledger), then the orientation part of the `fortress-repo` skill, the skill's other parts with a cold read, the page of skill changes, and the revival page. For three landings in a row only the record was done. The workers' skill went on teaching defects that had been fixed.

**How it came about.**
- On 24 November the curator asked whether the skill part had to run. The coordinator answered that it must, after the record is final and before the next batch launches, though it may be a run of its own (78dec8e8-d647). Minutes later the curator wrote about the coming consolidation of the record: "probably we will skip the additional skill updates and the revival page at the moment" (38abd402-cfe9). The coordinator noted it rightly, as left out of the consolidation's run.
- On 29 November at 17:20 the coordinator rewrote the boot note before a compaction (9cf18c91fc), and "the consolidation's run leaves out" became "the landing leaves out". The note no longer quoted the curator's words.
- At 21:22 the curator asked whether the landing workflow could now merge and split entries (bf8cea84-94f4). The coordinator offered a set of eight changes. The third made the skill's update a second run, "which you said to leave out for now" (b1f2404f-269e). The curator said yes to the set (4b1634b5-1610). A worker cut the workflow in two at 21:56 (daf4ebafe8).
- The landings of 36b, 37 and 37b then ran only the first run. The coordinator did say after 36b that eight skill sentences were now false and "stay until you say to run it" (17c42eb1-7f94). Batch 37 launched on that skill all the same.

**How it came out.**
- On 30 November the coordinator asked whether the update "may" run, since "on 24 November you said to leave it out" (0a9121ab-5383). The curator did not recognise this and asked for a scout, and for the record to say what had happened (d28340fb-679e). The scout fetched quotes, commits and dates without a conclusion (b89631ca10, `landing-skill-update-2026-11-30.md`). The coordinator then told the whole chain and owned it (386a188f-2440). By then 18 skill sentences were false.
- It proposed to run the three skipped updates in order and to make the workflow one run again. The curator agreed to the second: "restore the record landing workflow to one workflow that works" (de96d7fb-2662). The coordinator called both planned, not started (258db672-cc36), and on 1 December listed the catch-up among the things that wait for the curator (b3ad513e-b64a). The workflow was corrected in the nights of 2 and 4 December and landed on 4 December with the curator's yes (2c962c13-2a38, 6555607d-cfac). It is one run again, and its late stages can also run alone (3c6a58624b).

**How it was nearly lost a second time.** On 5 December the coordinator asked for the go for batch 38 and said that the whole record landing had not run for 37 and 37b, "paused since 29 November" (b0ca7545-b22e). That was wrong twice: the record had been landed for both, and 36b was missing from the list. The curator remembered "at least 3 runs across 2 batches", asked for a check, and gave no go before the record was current (81c18265-73ad). A scout went landing by landing and step by step and confirmed the three (e8bf7e65-7be3). The boot note had again blamed the gap on the curator's pause.

**What came of it.** The curator chose to see 36b's late run first (0e5f7f4a-0cea). The runs went one at a time, oldest first, each on the skill that the last one left: 36b (8957668824 to 8a4a42aa13, 2.9M tokens), 37 (9869238916 to ab40bfb7c5, 3.0M), 37b (bae70bedeb and ac9e59edea, 1.1M). `asFloat` gave way to the getter `asRR64`, and workarounds for fixed rows went out, as P-180 asks. Asked whether the taught workarounds would now go, the coordinator had counted the passages citing a closed row before the runs: 14 (e9990a54-da6e). After them it was 1, and that one is history (8b65b687-b615). It had said that such a count misses a workaround that names no row. Two things were left for the skill writer: a line on typing tuple binders, to be run first, and the rule for asserting a library `fail` under walk. Both landed on 6 December (8061e544-2e97). Batch 38's record was then checked against the new skill and corrected in several places (036ae83a-3940).

**What I would tell a successor.** The skill's update belongs to the landing and ends before the next batch launches. A word of the curator's about one run is not a word about all runs; carry it with its quote and its subject. When you put a set to the curator, a stage that falls away has to stand as a question of its own, not as a clause with a reason ascribed to them. Before you say what is owed, check each landing and each step in the commits, since the boot note was wrong here twice.

## The account held against the days

The account is `episodes/11-29-skill-update-cut-off.yaml`. No other account of these days was named to me.

**What it lacks or has wrong, the weightiest first**

1. **It hides that the coordinator nearly lost the matter a second time.** The account says only that "before the next batch, the curator asked to make sure that no landing was missed". In truth the coordinator had just asked for the go for climb batch 38 with a false list. It said that the whole record landing had not run for 37 and 37b, and it did not name 36b (b0ca7545-b22e). The curator corrected this from memory: "at least 3 runs across 2 batches" (81c18265-73ad). To the one who was there, this is half of the episode. For the one who was not, it carries the strongest lesson: the coordinator's notes on what is owed were wrong even after the fault had been explained in full, and only a check of the commits, landing by landing and step by step, put them right.

2. **"No place listed which landing still owed what" and, under `open`, "no list was made" are wrong as they stand.** On 5 December the debt was written down. The plan of the consolidation names, as its step 6, "the worker skill's catch-up for the landings of climb batches 36b, 37 and 37b" (`record-consolidation-plan.md`, there since 4e313667f8 of 1 December). The held list told the whole story on 30 November. The landed `diff.md` of 37b names the skill's update for the two landings before it as not yet run (f9aca7fa2d). For 29 and 30 November the sentence is nearer the truth: the held list had no line then, but the boot note said that no second run was started. So the reader is told to make a list, where the fault was that the coordinator did not look at the lists that there were. What was missing is a check that stands in the way of the next launch.

3. **The rule that was broken is not told.** On 24 November, a minute before the curator's remark, the coordinator had itself said that the skill's update "must run" and must "end before the next batch launches" (78dec8e8-d647). The account cites this message under `matter` but takes only the general part from it. Climb batch 37 was launched in two runs against this rule, while the skill still taught `asFloat`. The next coordinator needs the deadline more than any other sentence here, since it decides whether a batch may start.

4. **Five days between the finding and the repair are not explained.** On 30 November the curator agreed to one workflow again (de96d7fb-2662), and the coordinator called the catch-up planned, not started (258db672-cc36). On 1 December the plan put the workflow's correction first, and the coordinator counted the catch-up among the things that wait for the curator (b3ad513e-b64a). The account goes from the scout of 30 November straight to 4 December. The reader cannot tell whether the wait was a choice. No batch ran in between, so it did little harm; one sentence would do.

5. **The repair is told without what it changed.** The account gives the count, 14 to 1, but names no passage. "`asFloat` gave way to the getter `asRR64`, and the traps of fixed rows went out" would let the one who was there recognise the runs, and would show the other what a false skill sentence looks like. Also missing are the two leftovers that the runs handed to the skill writer (8b65b687-b615). One of them, a line on typing the binders of a tuple pattern, cites a row that is still open (R-964), so the count of closed rows did not show that the line might be out of date. A run settled it, and both landed on 6 December (8061e544-2e97). So the account's `open` is too narrow: a passage that names an open row can be out of date in part, and the count does not find that either.

6. **Smaller.** The curator chose to see the first late run's result before the other two (0e5f7f4a-0cea). The account says only that the runs went from the oldest on. It matters a little, since that run was the first real one of the corrected workflow.

**What in it is not of these days' matter.** Nothing of weight. The sentence on what climb batch 37 was for belongs here, because it shows what the missing update cost.

**What it has better than my page**
- It explains how the premise came back as an order: the curator had asked only about merging and splitting, and the yes was to a set. "So the coordinator's own premise came back to it as an approved order" is the clearest sentence on these days that I have read.
- It says why the gap stayed unseen: the first run ended by naming the exact call for the second, the approved changes were not named again after they were made, and the coordinator's skill still described one run.
- It gives the reason for the cut, 72 of 133 minutes. I checked this against `WORKFLOW-DIFF.md`, and it holds.
- It describes the scout's order so that one can give the same order again: take neither side as right, fetch each quote with date and source, go through the approval item by item.
- It names `late` stages as a means that exists now, and its two documents are at the paths that it gives.

I also checked the 18 sentences, the three later citations of the supposed order (17c42eb1-7f94, 841ce0d6-5055, 0a9121ab-5383), the 7M tokens and the four commits. They hold.

## Verdict

**Would somebody who was there find the days again?** Yes for 24 to 30 November: the widened sentence, the set of eight, the scout. Only in part for 5 December, where their own correction of the coordinator reads like a routine check before a batch.

**What would somebody with the like work do differently?** They would be careful with a remark of the curator's that is carried from one boot note to the next, would not give the curator's word as a reason inside a set, and would send a scout for quotes when memories differ. They would not learn that the skill's update has to be finished before the next batch launches. They would also not learn to distrust their own statement of what is owed, and might make one more list instead of checking the commits.

**Grade: 3.** The cause is told very well and is right. The second half is thin, and its one conclusion about the lists is wrong.

**What in the way it is built brought this about.** The account gives the cause its own long field and puts all that followed into `done`, a field for what was done. A second failure has no place there, so it became the polite clause "asked to make sure". The rule that was broken stands in `matter` as a description of the workflow, and so lost its deadline. `open` asks for something open, and it was filled with a general lack that nobody had held against the plan and the held list of those days.
