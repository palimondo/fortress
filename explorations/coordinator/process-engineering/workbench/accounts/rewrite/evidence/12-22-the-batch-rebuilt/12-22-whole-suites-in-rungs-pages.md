# Whole suites in and beside a climb batch, 22 to 23 December 2026

## The days, before the account was opened

All times are UTC.

**What brought it up.** Run 4 of climb batch 42 had been resumed with eleven skeptics, four at a time. On 22 December at 13:43 the curator asked why three of them were still at work after an hour (a95290b3-7435). The coordinator had said that they were close to the end, and had not looked at what they still had to run. A fork found that they were waiting for whole suites, four agents at once on four processors: `testSystem` took 38 and 50 minutes, against 8 in the gate of run 3 (b1992f93-ec6e). The curator answered that workers run only the tests of what they change, that the whole runs once at the end, and asked whether that had changed or whether Opus 5.6 did not respect it (e04ad373-3622, 7b3fd593-7221).

**How the rule was lost.** The fork's answer (08fbf0f3-0856): the first batch script, of 19 September, forbade the suites. On 30 September a rung on the checker or walk was allowed one, meant as a limit on repeats, with the curator's yes. On 8 October a redesign dropped the prohibition and let skeptics run suites after their own fixes; a review by a model approved it "in the curator's stead", and the curator was not told. On 19 December one more suite was added. Before 8 October 160 workers and skeptics ran 3 suites, afterwards 521 ran 505, and the gate repeated them all. So the agents followed their text, and the text was wrong.

**The first repair, and its hole.** The rule went back into the workers' skill within minutes (b00817dca2, 281a4e34d1 at 13:59). The running script still asked for suites and said that the brief holds over the skill, so the skill said outright that it holds over such a sentence. None of the six skeptics that started afterwards ran a suite (495c845b-2e39). The same waste then showed in the 52 team demos, which A3's skeptic ran alone for 27 minutes (f61f8a12-2a38), though the gather runs them on the merged tree. The coordinator had put that correction off to after the landing; the curator asked why not now (11ed32e6-37c4), and it was written at once and landed after the push (63356962e1, 0e0d126e3e). But the fork had proposed that a lone worker outside a batch keeps the old rule, since it has no gate, and the skill kept that half. Nobody named this to the curator.

**The second night.** Seven hours later the coordinator's brief for the numeral probe ordered two whole suites. At 02:50 another brief sent the worker who struck an article from a debug string to the skill's rule for work outside a batch, and that rule ordered `testOneLibrary`: 45 minutes for an edit of five. Fourteen workers were running, with a load of 29. The curator saw it on the phone (02b8669a-091e, 03:56), and asked whether probes are supposed to run whole suites and whether this was a regression (65aa661e-3886). The coordinator said that the model was not to blame, only its briefs. The curator: the briefs were written by the model (47486337-51bf). A scout counted (41fc515c-4dc7, `whole-suites-by-probes.md`): 9 of batch 42's 24 probes had run whole suites, five by their first brief, one by a later order, three by their own choice. By the model that wrote the brief: Fable 5 ordered one in 2 of 6, Opus 5.5 in 4 of 18, Opus 5.6 in 1 of 9. That shows no regression, on a small sample.

**The second repair.** By 04:33 the skill had one principle in place of two halves (45d92fa33d, 3457f10689, db3c83326f): the gate runs the suites, for a batch, for work outside one and for a probe. A worker runs its own tests and those that use the mechanism it changed. A change that lands alone is covered by the next batch's gate. The exception is a brief that names a suite and the wrong result that nothing smaller would show. The coordinator first said that nothing in the old half came from the curator, and corrected itself: on 17 September the curator had asked for the whole suite after a change of the type checker, and the gate does that (af9d6237-9e0f).

**The processors.** While it relieved the overload that night, the coordinator raised the planner's checks by `nice`, and nothing changed. The kernel shares the processors between sessions first, each Bash call of an agent is a session, and `nice` orders only inside one. So the skill's `nice -n 19` for work beside a batch had not protected the batch (3e9993e0-6f68, 13a8b20551, `nice-between-commands.md`). Writing the weight to `/proc/<pid>/autogroup` worked. The running workers were told by message at once. The curator met the line in a scout's brief at 07:44 and asked what it does (30e44172-67dd, d8ed3b6b-9a37). The skill was corrected after batch 43 had landed (d3a0174acf, 10:04), measured again with two calls on one processor: 2.98 s each with `nice`, 5.88 s against 0.68 s with autogroup. The same line has `oom_score_adj` 1000, so that the kernel kills the side work first when the memory is full. On this footing the disk-cache worker went on building beside batch 43 with its four workers; memory peaked at 12.2 of 13.4 GB and nothing was killed (5a263dd2-6911, aa56d504-b899).

**What came of it.** Both rules still stand in the skill. In batch 46, on 25 December, no agent ran a whole suite (0fc9149c-ee37), but the workers' hour went into wide searches for faults, which is the skeptic's work: the waste had moved. The lessons that I would hand on: a permission meant as a limit became an order within weeks; a rule that is mended for one case should be looked for in every other case on the same day; a text that agents load at their start can be mended during a run, a script cannot; and a priority should be measured before anybody relies on it.

## The two accounts against the days

The first is `12-22-whole-suites-in-rungs.yaml` ("the suites account"), the second `12-23-nice-between-workers.yaml` ("the nice account"). I checked them against the messages, the briefs and reports of the workers, the commits, the raw calls of 03:59 to 04:07, and the notes in the workflow study. Their numbers and their chain of causes are right almost everywhere. The points below are in order of weight.

**1. The suites account teaches a way of working that ended the next day, and does not say so.** Under "done", step 2 says that the script of a running batch cannot be changed without making finished agents work again, and that the rule therefore went into the skill. Two things are off.
- The reason is too strong. A finished agent runs again on a resume if the text of its own instructions changed. The coordinator corrected this on 23 December (f9cbddd3-1e41).
- The way round is no longer needed for this case. On the evening of 23 December the roles' texts moved out of the script into `explorations/coordinator/batch-roles/` (b85d964e26, landed with 4d3242c945), because the curator had asked on 22 December why the prompts must be baked in (f3407786-bef9). Today a role is corrected in its file, and agents that start later read it.

A coordinator who meets the same trouble months later would write a clause into the skill against the brief. One sentence with the place of the role files would prevent that.

**2. The same account describes the demos as they were for one day.** It says that in a batch the agent that merges the rungs runs all 52. Since the rebuilt workflow of 23 December the gate runs them (`tests-running.md`, "Outside the gate"; `gate.md`, step 3; `batch-roles/gate.md`). A reader who follows the account would have them run twice, which is the waste that the account is about.

**3. What the curator did in these two days is almost absent.** The suites account reports one question of the curator's, whether Opus 5.6 ignored the rule. It lacks these turns:
- The curator found both cases, on 22 December from skeptics that did not end, and on 23 December from a list of workers on the phone. The coordinator found neither. On 22 December it had said that the skeptics were close to the end, without looking at what they still had to run.
- When the coordinator said on 23 December that the model was not to blame, only its briefs, the curator answered: "Briefs written by Opus 5.6! A regression in model behavior nonetheless. Not a workers fault, of their own initiative. Yours as coordinator." (47486337-51bf). The account gives the count that followed, but not what it was to settle.
- The coordinator had put the correction for the demos off until after the landing, and the curator asked why it was not made at once (11ed32e6-37c4). The account has only "after the landing the skill was changed".

Somebody who was there remembers the days by these moments. For somebody who was not, the second is the lesson on briefs: an order in a brief is the coordinator's own act, also when the worker did as it was told.

**4. The night of 23 December is cut in two, and neither half tells it.** Both accounts have the load, the starved checks and the nine research workers, and neither names the other. What stood between them:
- The coordinator first stopped the numeral probe's suite (03:58), then raised the checks by `nice`, saw no effect, found the autogroup and raised the sessions (04:00), and told the running workers by message (04:01).
- The planner's checks ended by 04:37, and batch 43 started at 04:51.
- The disk-cache worker built beside its four workers under the new line, one program with a JVM at a time. Memory peaked at 12.2 of 13.4 GB, and nothing was killed (5a263dd2-6911, aa56d504-b899).

The last point is the only trial of the new line in real work, and the nice account, whose "worked" speaks of the falling load, does not have it. The load fell mainly because a suite was stopped, as the account itself half says, so its "worked" does not show that the line works. Its "done" does.

**5. The nice account leaves out the consequence that matters most for the next plan.** The note that it cites, `evidence/04/nice-was-no-guard.md`, ends with it: when the machine is full, a call that starts five programs gets the share of one session, the same as a probe with one program. So a single command of one worker can take as much as the gate's `testFast`, unless it lowers itself. The note says that this follows from the kernel's rule and was not measured. It tells a coordinator why every worker beside a gate needs the line, a reader with one search script too.

**6. The title of the suites account contradicts its text.** The title says that the ban dropped out "unnoticed". The text says, rightly, that a review approved the change in the curator's stead and nobody told the curator. The title is what a reader sees in a search, and it turns a decision without a yes into a slip.

**7. Small faults of the suites account.**
- "Nine of the 24 probes before batch 42" should be the probes that prepared batch 42 and its later runs, from 11 to 20 December.
- "Commits" lacks db3c83326f, which put back the wording that the account itself uses, the tests that use the changed mechanism, after 3457f10689 had narrowed it.
- The numeral brief did give a reason for its two suites: in November the same kind of change had turned true comparisons false, and the suite showed it. The account says only that the coordinator ordered them although it had just agreed. With the reason, a reader sees that the new exception, a brief that names the wrong result, could be claimed for a brief like this one.

**What the accounts have better than my page.**
- The suites account explains how the wrong half survived: the copy's argument that a lone worker has no gate behind it, and why that is false, since the next batch's gate covers what has landed.
- It names what the correction costs: a break is now found in the gate, at the price of a repair and a second gate. I had left that out.
- It has the replacement of `testOneLibrary` by the one test that compiles the 14 components, with the reason why the suite had been ordered.
- The nice account has the two cases apart, a program that runs already and a command to be started, with the exact lines, and the limit that `setsid` leaves the group.
- It has the four places in old reviews whose timings rested on `nice`.

## Verdict

**Would somebody who was there find the days again?** The causes and the repairs, yes, and quickly. The talk, only in part: the curator's three interventions that moved it are missing or are one clause, and the night of 23 December has to be put together from two files.

**What would somebody with the like work do differently because of it?** They would send no worker to a whole suite, write the wrong result into a brief that does ask for one, look for the same waste under other names, and use the autogroup line in place of `nice`. They would trace a rule's history before blaming a model. But they might also correct a running batch by a clause in the skill, and give the demos to the merging agent, and both are out of date.

**Grade:** 3 for the suites account, 4 for the nice account, 3 for the two together.

**What in the way they are built brought this about.**
- The fields ask for what was wrong, why, and what was done. A turn of the talk, such as an excuse that the curator refused, has no field, so it falls out or shrinks to a clause.
- "Why" and "done" of the suites account are one block of text each, with several matters and dates in a row. The second repair and its reason are hard to find in them.
- The days were cut by subject, a rule on tests and a fact on the kernel. The event that joined them, an overloaded machine before a launch, belongs to both, and no line leads from one file to the other.
- The accounts end with their days. Nothing in the form asks whether what was done still holds, so an arrangement that lasted one day reads like the present one.
