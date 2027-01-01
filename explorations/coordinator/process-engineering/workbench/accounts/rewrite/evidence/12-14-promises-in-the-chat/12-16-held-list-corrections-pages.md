# The held list, 16 to 18 December 2026: my page from the days

Times are UTC. IDs are those of the messages.

**What brought it up.** In the night to 16 December the curator and the coordinator were working towards climb batch 42. A small compiler defect (class files that differ from one compile to the next) was to be fixed. The coordinator kept proposing tests and checks that could catch nothing there: test first (bc695d0c-fb71, 664f2926-4599), then two whole-library compiles in the worker's brief (3f228d3b-6ced), then a doubled compile in every clean-up rung (f9f6eeb2-b45e). Each time it conceded, wrote the fault on the held list "for analysis", and did the like again. It also edited the boot note at nearly every turn against a rule of his from the afternoon before (8914822c-ba87), and then wanted to put that point on the held list "when you next do a reading". He: "Writing to the held list is exactly something you should do now" (f485bbc9-1620). At 01:24 he said yes to a rule of three questions before any check (943382c8-f654); in the same minute the coordinator's brief to a writer kept the test-first step for five other rungs with one reason for the group, and he found it at 01:41 (92157944-f7f7, 4d969819-b836). Then: "I don't trust you", five times (180df4c8-628b).

**The questions.** The coordinator answered that his words were on the held list (30252aee-b416). He asked for the list's size (e3b04141-1e31): 64 points, 54K characters, back to 27 September. When is it processed (96343818-33ef)? "Nothing schedules it, so it never happens" (614f4579-5c5d). Its growth, and how many points were resolved after a boot (3e162a29-234e)? 2.3 times as many points in two weeks; after a boot, none (a8ca08f8-5630). "Do we have a problem?" (272b1b42-4e53). Yes: a held point is a note and not a change, and the corrections stall in a queue instead of changing the rules (41766486-f90a). He gave up for the night and ordered "some kind of process engineering study about these issues and propose some fixes", with what was left of the week's quota (5b354c19-2a68).

**The study** was there at 02:00 (commit bd5be8c97c, `process-engineering/held-list-loop-2026-12-16.md`), and the coordinator told of it at 02:01 (2d7d009f-61a2). It found five faults that come back: a check with nothing to catch, the letter of a rule over its purpose, a rule that the skill holds and that is not applied, the boot note as a log, and the named case mended but not its kind. The path stalls since a held point waits for "the next opportunity", which nothing brings about, since "for analysis" has no reader, and since an older text that says the opposite stays in force. Its counter-example: his point on the prelude changed the decision P-38 itself within 16 minutes. Most of that night's faults had a rule in the skill already, so one more rule is not enough. Five fixes: (1) the three questions, for each case and never for a group; (2) P-102, "every edit starts from a failing test", restated by its reason; (3) the boot note out of the rule on promises; (4) a correction acts at once, on plans and briefs in the same turn and on the skill in the same session; (5) the held list back to its first job, with 15 done or stale points removed "now".

**What became of them.**

- Fixes 1 and 3 landed the same night without his word (961ace7cb9, 72846417e5, 53c689dc43). The coordinator had promised to report each changed sentence; I find no such report in the chat.
- Fixes 2, 4 and 5 were said to "wait for you", but were not put to him as an ask in the next two days. He never spoke of the study again. On 16 December at 23:34 he himself asked whether the night's rules had reached the batch workflow's prompts (0c7bd19d-73da). They had not, and the prompts said the opposite (9841ae7a-86a7). He hesitated to give "such broad permissions" (b4d97a9c-7f02), got the exact words, and agreed with one worry, which went in (e9ac60bf-e66b, f000b6f0-253b; 84f3077666).
- The list went on as before, and grew from 64 to 75 points by the morning of 18 December. Twice a line on it was wrong: his standing practice on effort written down as a new rule (3d21f59f-cc60), and one remark of his made into a rule: "That is not my rule. It just was a specific instant" (08807f09-05a2).
- On 18 December a review of the past week found that the removal promised for "now" had not been done and that P-102 still said "every edit" (w4.md, W4-2 and W4-4). Twelve of the 15 points were then removed (37c466b0bf), but others were added, so the count stayed at 75.
- Fixes 4 and 5 (the list's scope) went into the coordinator skill that morning (ee2e802658) with their defaults, under his go for the batch, and not by a yes to their words. He was told so at 12:44 and 14:23 (f6b36330-6d10, 926786aa-443e), and did not answer that by the end of the day.
- Fix 2 reached him at 11:37 in the study's own words (e1296dcc-8fca). He refused it: "the restatement in P102 is wrong ... You start with the goal, observable test when needed ... you apply common sense" (b5a979b5-8df8). The draft had made a list of exempt cases out of his rulings. A worker then gathered his own words on testing since September and drew up three wordings (a3c0166d-bfef); the coordinator recommended the first, he took the second, the one nearest to his words (427c6612-896a). P-102 and the worker skill changed within the quarter hour (7c67a775f1, 378aeead0d). The batch script's prompts still asked for a failing test in many places; a draft of 22 passages was put to him at 23:51 (9fc12937-7490) and was open when the day ended.

**What I would tell a successor.** A correction that is only written down changes nothing. It has to go at once into the text that the work is done from, and into every such text: the decision, the skill, the plan, the script's prompts. Say what waits for him as a question, or he doesn't know that it waits. A remark is not a rule. And when you restate a decision of his, start from his own words and their purpose, not from the list of cases in which he overruled you.

---

# The account held against the days

The account is `12-16-held-list-corrections.yaml`, as of commit fecc9313ba. What I checked of its facts against the messages, the commits and the study holds, but for the points under "wrong".

## What it lacks, the weightiest first

1. **The curator's part.** The topic is the curator's questions, and the account has none of them. It doesn't say that the curator asked how large the list was, when it was worked through, how fast it grew and what had come off it after a start, and then "Do we have a problem?" (e3b04141-1e31, 96343818-33ef, 3e162a29-234e, 272b1b42-4e53). It doesn't say that the coordinator had just answered "I don't trust you", said five times, with "Your words are on the held list" (180df4c8-628b, 30252aee-b416). It never says that the curator ordered the study (5b354c19-2a68): "A study by an Opus worker" appears in `why` out of nowhere. The coordinator's own answers are gone too, though they are the finding in its shortest form: "nothing schedules it, so it never happens" (614f4579-5c5d). Somebody who was there remembers that night by these sentences. Somebody who was not doesn't learn that the coordinator saw nothing wrong with the list until it was asked.

2. **The third place that went on teaching the fault.** The account names the skill, POSITIONS and the plans. It leaves out the prompts of the batch workflow, which every worker and skeptic of a batch is given. On 16 December at 23:34 the curator asked whether the night's rules stood there (0c7bd19d-73da). They did not: the prompts asked for a failing test in every piece, and the skeptic was to count a missing one as a defect (9841ae7a-86a7). The curator gave no broad permission, got the exact words, and agreed to them (b4d97a9c-7f02, e9ac60bf-e66b, 84f3077666). Two days later, with P-102 and the worker skill restated, 22 passages of the prompts and 9 of their manual still said it the old way, and the change of them was an open question when 18 December ended (9fc12937-7490). Neither the study nor its five fixes had looked there. For a successor this is the most useful thing of these days: after a correction, search every text that somebody works from, the prompts of the scripts included.

3. **The list took in things that were no rules.** On 17 December the coordinator put the curator's standing practice on effort on the list as a new rule (3d21f59f-cc60), and on 18 December it made one remark into a rule: "That is not my rule. It just was a specific instant" (08807f09-05a2). Both lines came off within minutes. Fix 4 says that a rule of the curator's binds at once, so a reader who follows it needs this other side: first make sure that it is a rule.

4. **What was promised and not done.** The account tells of the 15 points. It doesn't tell that the coordinator promised to report each changed sentence of fixes 1 and 3 and did not (2d7d009f-61a2; the week's review, W4-4, found the same), nor that fixes 2, 4 and 5 "wait for you" stood in one message of the night and were not put as a question for two days. This is the episode's own fault once more, in the handling of the study about it.

## What it has wrong

1. **The yes of 01:24.** The account says that the curator agreed "to a new rule against such tests". The question was whether to put the three questions "on the held list for the skill writer" (7d8e1fac-d856), and the yes answered that. The list's own line says so: the wording was the Fable reader's, and "his yes was to holding it for the skill writer" (1531822391). The week's review had to correct a batch record that had called the rule the curator's decision (W4-2). The account brings that error back. It also hides the sharpest point: the curator was asked whether the rule should wait on the list, so the wait was the coordinator's own proposal.

2. **What is open.** "Whether a correction now reaches the skill in the same session had not been seen yet" is too strong. On 18 December the curator chose the wording of P-102 at 15:12, POSITIONS held it at 15:13 and the worker skill at 15:20 (427c6612-896a, 7c67a775f1, 378aeead0d). That is one case where it did, and the prompts of the script are the place that it did not reach. Both belong here in place of the sentence.

3. **A small one.** "after the curator had forbidden it at 16:57 UTC" has no day, and stands in a paragraph about the night to 16 December. It was the afternoon of 15 December.

## What it has that serves neither reader

- `method` retells the brief of the study: the four questions, the warning against rituals, the fourteen minutes. Only its second paragraph, the two corrections set side by side, teaches something, and it belongs in `why`.
- `matter` explains candidates for principles at length. They are a side matter of the episode.
- `done` walks through all five fixes with equal weight, so that a reader has to find out which of them changed something.

## What it has better than my page

- The reasons why even a rule in the skill was not followed: the nearest concrete text wins, a general principle has no moment, and the plan kept the fault while the coordinator agreed in words. This is the core, and it is told clearly.
- The way to the skill in numbers: twelve of some 25 rules arrived, each by an occasion of its own, and thirteen waited.
- The effect of the change to the boot note, counted by day, with the honest remark that the curator's objection an hour earlier may have done it. I counted the same: 37 and 23 commits on 14 and 15 December, 6 on the 16th and none of them after 01:06, then 8 and 6.
- That the curator had let changes of the coordinator's skill land with their defaults, to be reviewed afterwards (fc5993e5-faf2). My page says only that fixes 4 and 5 landed without a yes to their words, which is true but leaves out this permission.
- What fix 4 and fix 5 say in the skill, in plain words.

## The three things

**Would somebody who was there find the days again?** Only in part. They would know the five fixes and the 64 points. They would miss the night itself: the questions, the distrust, the order for the study, and the evening after it with the prompts.

**What would somebody with the like work do differently because of it?** They would carry a correction into the skill, POSITIONS and the plan at once in place of noting it, and they would answer for each case by itself. That is a real gain. They would not think of the prompts of the scripts, would not ask first whether a remark is a rule, and would take the three questions for a rule of the curator's in these words.

**Grade: 3.** It is sound on the study and thin on the days.

**What in the way it is built brought this about.** The account is a digest of the study's report with its outcome added. Its fields ask what was wrong, why, by what method and what was done, and the report answers each of these, so the report filled them. No field asks who raised the matter and with what words, so the curator's questions had no place, and the order for the study fell out between `why` and `method`. What happened after the night is told along the list of the five fixes. So whatever was not one of the fixes, as the prompts and the two wrong lines, was not looked for.
