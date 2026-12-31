# The update of the worker skill after climb batches 36b, 37 and 37b (29 November to 5 December 2026)

## The days, before I opened the account

**What it is about.** After each climb batch a landing workflow brings the record in line with the new tree, and then the worker skill (`fortress-repo`), its orientation part `revival-changes.md`, the page of skill changes and the public revival page. For three landings only the record was done. Workers were taught the workarounds of defects that were already fixed, from 29 November to 5 December.

**How it was lost.**
- On 24 November, 22:14, the curator commented on a page about running the *consolidation of the record* in batches: "probably we will skip the additional skill updates and the revival page at the moment". The coordinator noted it rightly at first: "the consolidation's run leaves out …".
- On 29 November, 17:20, it rewrote the boot note before a compaction, without the quote. The subject became "the landing leaves out …" (`9cf18c91fc`).
- At 21:22 the curator asked only whether merging and splitting of entries were in the landing workflow (bf8cea84). The coordinator answered with a set of eight changes. The third was that the run ends at the record's push, and that the skill's update becomes a second run, "which you said to leave out for now"; it also saves 70 of 130 minutes (b1f2404f). He answered "Yes to that set" (4b1634b5). A worker cut the script at 21:56 (`daf4ebafe8`).
- The landing of 36b was then reported with "eight sentences of the worker skill false", and again "which you said to leave out for now" (17c42eb1). The reports on the landing of 37 say nothing of the skill's update (7924793d). Both runs of batch 37 were launched on the stale skill, although the note of 24 November had said that the update must end before the next batch launches.

**How it came out.** On 30 November the review of 37b counted three stale passages, "with those from the two runs before" (d516b249). At 09:08 the coordinator asked whether the update *may* run, since "On 24 November you said to leave it out" (0a9121ab). The curator did not recognise this: it had been removed only for the consolidation, he had always been told that nothing had changed, and he asked for a scout and for the record to state it (d28340fb). The scout set quotes and commits in order, without a conclusion (`b89631ca10`). The coordinator then said "the fault is mine" and proposed two things: run the three skipped second runs, oldest first, and make the workflow one run again (386a188f).

**Why it still took five days.** The curator agreed to one workflow (de96d7fb). The coordinator took this as his word for the catch-up too (258db672), while its boot note that day said that he had not answered. In the evening the coordinator wanted the catch-up before the pass over the FACTS openings (60a69a34). He reversed that: first the pass on the workflow that landings will use, then one tool, then the catch-up (de5ec096, e6f81c46). So it waited behind the consolidation. The one-run form, with a `late` mode for landings that had missed their second half, was written in the night of 4 December (`3c6a58624b`) and landed at his yes that day (2c962c13, 6555607d).

On 5 December batch 38 was already planned, and the boot note again blamed his pause. He refused the go and asked whether "at least 3 runs across 2 batches" had to catch up (81c18265). A scout confirmed nine owed steps, three for each landing (e8bf7e65). The coordinator recommended to run 36b alone first, he chose all three (0e5f7f4a).

**What came of it.** The runs went one after another from 19:47 to 22:45, about 7.0M tokens (40527945, 7d150560, 8b65b687). `asFloat` gave way to `x.asRR64`, and the traps of rows fixed since left the compiler, library, interpreter and orientation parts. Skill passages that cite a closed row went from 14 to 1, and that one is history. Batch 38's record was then checked against the new skill and corrected (036ae83a).

Left open: a line on tuple binders that a run had to settle (it stayed: the defect was still there, 0d73839b), a missing rule on asserting a library `fail`, and the orientation's size. The runs left it at 34K characters against a budget of 8K to 12K, since an update touches only what the landing changed. The consolidation of 7 December halved it.

**What I would tell a successor.** A yes to a list covers what he was told truly, so a premise put in his mouth is not his decision. Keep his words with their subject when a note is rewritten. A step that is cut off needs an owner and a date, since here nothing in the tool or the report counted it as owed. A late update is made oldest first, and before the next batch is planned.

## The account against these days

The account tells the same story as my page: the same cause, the same turning points, the same end. I checked its statements on the cut, the 72 of 133 minutes, the scout's task, the plan and review of batch 37, the 18 false sentences and the wrong list of 5 December against the sources. They hold. The points below are in order of weight.

**What it lacks or has wrong**

1. **Why the update waited from 30 November to 5 December.** The account says that the first proposal "was planned with it and not started", and that the catch-up came later "in the plan of the following days". It does not say who put it there. In the evening of 30 November the coordinator wanted the catch-up before the pass over the FACTS openings (60a69a34). The curator turned this round: first the pass, then the workflow as one tool, then the three landings (de5ec096), and the coordinator accepted (e6f81c46). The curator would miss this decision of theirs. A stranger takes the five days for neglect, where they were mostly a chosen order: the catch-up was to run on the corrected tool. None of the three messages is in `from`.
2. **The false cause came back on 5 December.** The account says only that the list of what was owed was wrong. The coordinator also wrote that the workflow "has been paused since 29 November" (b0ca7545), and its boot note laid the gap to the curator's pause, which had been about the consolidation only (e8bf7e65 admits it). So the very mistake that the account explains happened once more, five days after it had been cleared up and written down. That is the strongest evidence for its own lesson, and it is missing.
3. **"Nearly lost again" is too strong as told.** In the same message the coordinator asked whether the landings of 37 and 37b should be caught up first, and recommended it. What would have been lost is 36b, and with it `asFloat`. The account leaves the recommendation out, so the coordinator looks as if it had wanted to launch without any catch-up.
4. **The size of the orientation.** The judges of 36b and 37 both noted that it stayed at about 34K characters against a budget of 8K to 12K, because an update rewrites only what the landing touched. The account tells of the orientation's update at length and not of this limit. Somebody who plans a late run would expect more of it than it can do. The consolidation that followed on 7 December brought it to 17.6K.
5. **The two open passages were closed the next morning.** On 6 December a run showed that 37b had not repaired the tuple binders, so the advice stayed, with exact messages (0d73839b), and the rule on a library's `fail` was added (8061e544). This lies a day outside the episode. But a reader months later finds "a run was still to show" and may look for work that is done. Half a sentence would settle it.
6. **A small overstatement.** "The coordinator told the curator all this" follows on the launches of batch 37 on the stale skill and on the reviewer's objection. The message of 09:30 (386a188f) names neither.

**What it has that these days need less**

The part `late_update` describes the stages of a late run. Most of it stands in the README and the briefs of the workflow, which the account names under `docs` and which a worker must read anyway. There it is kept up to date, here it ages. Two sentences would do: that 37b's orientation step fell away because nothing was admitted, and that the writer had to cut workarounds and add none. The room could go to points 1 and 2.

**What it has better than my page**

- It shows that the gap was in plain sight. The plan of batch 37 counted on the update before the launch, the review of its first run objected, and the second run went out with one line of warning in its brief. I had only the launches.
- It names the earlier, honest reason for the cut, the length of a run, proposed on 24 November. So the cut was a sound idea, joined to a false premise.
- It says how the scout was set to work: neither side taken as right, quotes and dates only. This can be repeated.
- It says where the right list lay on 5 December, in the plan of the consolidation, and that nobody looked there.
- It says that the count of closed rows misses every workaround that names no row, and that nothing stops a launch while an update is owed.

## The three answers

**Would somebody who was there find the days again?** Yes, nearly all of them: the question of 30 November, the scout, the widened sentence, the yes to the set, the three late runs. They would miss the curator's own ordering of the work in the evening of 30 November, and the second time that the gap was laid to the curator's word.

**What would somebody with the like work do differently because of it?** They would carry a word of the curator's together with its quote and its subject. They would not rest an ask on "as you said" without looking the words up. They would find out what is owed from commits and folders, landing by landing and step by step, and not from a note. They would run late updates one at a time from the oldest on, and check the next batch's plan afterwards. They would not learn that a late update leaves the orientation's size as it is.

**Grade: 4.** It is right in its main line and useful. Points 1 and 2 should be mended, and 3 and 5 take a few words each.

**What in its build brought the faults about.** The course is told along the question of who caused the cut. What does not serve that question, such as the curator's order of work, shrinks to "in the plan of the following days", with no person in it. The field `open` stops at the last day of the episode, so what was settled one morning later stays open for good. And the separate field for the late run invited a description of the tool where the days themselves had more to tell.
