# Rungs that come with a finished patch, 23 to 24 December 2026

## The days, before the account was opened

All times are UTC. The curator directs the project, the coordinator plans and sends the workers.

**What brought it up.** Three entangled pieces were being built by probes for climb batch 44: the disk caches, the checker's kept answers, and the gate's last step in one Java process. On 23 December at 16:54 the curator said that the pieces should be finished and checked beforehand, so that the run only applies the patch and nobody improvises in it. They expected enough trouble from integrating complex changes (037815e4-fb1a). The coordinator agreed and offered a rehearsal: one worker puts all chosen patches on one tree, builds it and runs their tests before the launch (ba04dcbc-00c7). The curator said yes (de49d567-948d).

**The question.** One minute later the curator remarked that earlier runs with prepared patches had not been short, and asked for a measurement from batch 38 on: were such rungs faster, and if not, what took so long (92a84dda-1d83)? The coordinator said that it did not know, and sent a worker (badee79a-c6ed).

**The answer, 17:10** (e75a6dcd-3ab8; `explorations/reviews/prebuilt-rungs-2026-12-23/REPORT.md`), over 91 rungs:
- A finished patch for the whole change, 12 rungs: the worker took 27 minutes in the median, against 77 without a patch.
- A patch for a part of the change, 7 rungs: 121 minutes. It saved nothing.
- The time went into repeats that the briefs ordered. In batch 41 the code was done after 35 to 53 minutes, and whole suites followed for 66 to 109. In batch 43 one worker spent 22 of 67 minutes compiling the library on the old code to see a test fail.
- No finished patch needed mending when it was applied. The skeptics still found seven faults in 3 of the 12.
- Shorter rungs can't shorten the merge, the gate and the landing: the rungs were 112 of batch 43's 296 minutes. And the probes had cost as long as the rungs or longer, so the gain is in the run, not in the sum.

**The decision, 17:20.** The coordinator recommended to move the skeptic's attack into the rehearsal, so that the run only applies the result. The curator refused (fb5b4c77-42bb). The worker writes the test, sees it fail, applies the patch and sees it pass, and the skeptic attacks in the run, as before. The rehearsal was ordered for one reason: these pieces may interact, and "they change different files" had not convinced the curator. They don't want everything done in probes: "what's the point of the climb batch?" The coordinator admitted that "different files" shows only that patches can be merged, and named three places where the pieces could meet (892e6ddd-6449). Each piece stays a patch of its own, and a rehearsal is not a rule for every batch. The two confirmed it at 17:38 (4a416c94-b9b9). At 18:01 the batch script got a field `finishedPatch` and a short text for such a worker, `batch-roles/rung-patch.md`, which forbids to run again what the probe ran (f2b202c4ad).

**The rehearsal** ran that evening, after the go for the batch (2412d076-9b29). Report: `explorations/coordinator/evidence/climb-batch-44-rehearsal.md`. It found one fault where two pieces meet: a counter that nobody gave back after a compile inside a compile. It was repaired in the patch of the caches. One text conflict was settled in advance for the merge. Three gate tools took the wrong Java, and were mended. The gate's last step passed all 496 programs. Run 1 was launched at 21:30 (8e463bed-fff7).

**How it went.** Run 1 had three rungs, because the fourth piece was already finished and nothing took its place (07dfa712-5a95). The workers took 52, 24 and 82 minutes, the skeptics 56, 105 and 97. Next morning the curator asked what a skeptic had done for an hour and a half after a prepared patch (8155a505-3bfb). It had repaired three faults, among them a valid program that compiled in only 12 of 40 tries. The gate would not have caught it. About 15 to 20 minutes of confirming afterwards could have gone (9cc2bc03-a8bb). The review counts thirteen faults that workers and skeptics found in or around the three patches, though all were built, tested and rehearsed, and Fable had read the plan. It says that "finished patch" is no measure of time where a patch changes what the compiler remembers (`reviews/batch-44-review.md`, section 1 and finding 9). The patches had cost about 15M tokens before the launch, the landing 5.6M.

**The other side of "don't repeat".** Run 2 brought most repairs as finished patches, also tried together on one tree. Its gate was red twice on 24 December, both times from one step of rung G. The probe had claimed something from reading and had written that it had not run the last step's programs. The record then said that no checks were left, and the worker was told to repeat nothing. So nobody ran the 32 programs that hold the construct, about two minutes of work (`reviews/batch-44b-review.md`, section 2).

**What I would hand on.** A finished patch shortens the worker, not the skeptic, and not the probe before it. It counts as finished only when it holds the whole change with its tests. The brief names what the probe did not run. What a patch claims about a construct has to be run on the programs that hold it. Patches that may touch each other go on one tree first.

## The account against the days

The account is `12-23-finished-patches.yaml`. I checked it against the messages, the report of the 91 rungs, the rehearsal's report, both batch reviews, the batch record, the role files at their commits, and the brief of rung G's worker. Its numbers and its chain of causes are right almost everywhere. The points are in order of weight.

**1. What it calls open was settled the morning after.** The account ends with the question whether a patch that changes a construct has to name the search for the programs that hold it. Since 25 December, 10:25 (b9612da229), step 4 of `batch-roles/rung-patch.md` answers yes. The section or the probe's report names the search and says which programs have run, the worker runs the others, and if no search is named the worker makes one. A reader months later would discuss it again, or take the text of the first evening for the present one. The days end on the 24th, so the account need not tell the change at length. One clause under "open" is enough.

**2. The curator's reason is missing, and with it the limit of the whole practice.** The account says that the curator refused to have the attack before the launch. It does not say why: they don't want everything done in probes and rehearsed, "what's the point of the climb batch?" (fb5b4c77-42bb). The price is missing too. The study says that the probes took as long as the rungs or longer, so the gain is in the run and not in the sum. For batch 44's first run the review counts about 15M tokens for the patches before the launch and 5.6M for the run. From "27 minutes against 77" alone, a planner would order a finished patch for every rung. That is what the curator refused. The skill has the limit today ("a plain repair goes to a rung as it is"), but not its reason in numbers.

**3. The story of rung G has two errors.**
- The account says that "Checks left" listed three checks and "nothing else". It listed one, the checker's count, on the old and the new code. The sentence is "Nothing else of 1 to 3", and 1 to 3 are the first three of the rung's six steps (`CLIMB-BATCH-44.md`, line 424).
- The account takes the case as "the other side of the short text". But rung G was no rung with a finished patch in the sense of the script. Three of its steps were finished patches and three had to be worked out, so its manifest had no `finishedPatch`, and its brief named `rung-new.md`. The worker opened `rung-patch.md` as well, of its own accord. What forbade the runs was the planner's sentence in the section. The review names both, which is probably where the account has it from.

The lesson for the planner is therefore sharper than the account's: the line "nothing else" is a claim that the probe's runs were enough, and the planner makes it. It also shows a mixed rung, which the study had just found to save nothing. This one took its worker 93 minutes.

**4. It leaves out that the probe had run a case of this kind.** One of the probe's own programs called a method on a value whose bound stands in a `where` clause, and it passed (`perf-probes/dying-programs/REPORT.md`, line 60). The account says only that the probe had concluded from reading. With this detail the reader sees why a program of one's own is not enough, and why the search goes over the programs that the gate holds.

**5. "Worker and skeptic together 52 minutes against 119" is too bright.** The account rightly takes batch 42 as the fair comparison for the workers. In that same batch the skeptics took the gain back: both agents together needed 77 minutes on a finished patch and 51 on the other rungs, which were small. In batch 44 the skeptics, with 56 to 105 minutes, were slower than the workers in every rung. The account gives the workers' 24 to 82 minutes and not the skeptics'. A planner who reckons the length of a run from it will reckon too short, as the plan of batch 44 did: three hours planned, five and a half needed, though a slow demo cost one of them.

**6. The curator's second question is not told.** On the morning of 24 December they asked what a skeptic had done for an hour and a half after a prepared patch, and what it had improved (8155a505-3bfb). The answer is the best argument for the skeptic in these days: a valid program compiled in only 12 of 40 tries, and the gate would not have seen it (9cc2bc03-a8bb). It also says what could go, 15 to 20 of the 42 minutes of confirming. The account has only "thirteen faults", without an example. Somebody who was there remembers this exchange.

**7. Small faults.**
- The three places where the pieces could meet were named by the coordinator in the talk, before the rehearsal (892e6ddd-6449), and not by the rehearsal. The fault that it found was at the second of them, a compile inside a compile.
- The rehearsal did not find the thirteen faults. Those that the review names lay each inside one piece. The account puts both facts side by side and does not say what a rehearsal can't do. Run 2's patches had been tried on one tree too, and its gate was still red.
- The three and a half hours for rung G's fault were not all its price. In 1 h 56 min of them a red line of the gate had no ruling, by a hole in the workflow that was closed the same day.
- The script's refusal of a section without the three things came with bdae203f2c, which "commits" does not name. The first version asked only for the patch files.
- "Phases" has 98 alone. The curator's question on the slow rungs, the centre of the episode, is listed in 99.

**What the account has better than my page.**
- It tells how the study told cause from accident: the check inside one batch, large changes against large changes.
- It explains rung G's fault so that a reader without the code understands it, with the form of the call and the two ways in which the programs broke.
- It says exactly what the worker does again and what it quotes, also for a test that needs the library compiled on the old code.
- "It says that patches can be merged, not that they get along" is the lesson of the rehearsal in one sentence.
- It has batch 42 as the counter-example to batch 41, with the words of the brief that made the difference.

## Verdict

**Would somebody who was there find the days again?** Yes, for the afternoon of the 23rd: the impression, the measurement, the refused proposal and the rehearsal are all there in their order. The curator's reason for refusing and the question of the next morning are missing.

**What would somebody with the like work do differently because of it?** They would order a patch for the whole change or none, forbid repeats in the brief, keep worker and skeptic in the run, put patches that may meet on one tree first, and ask of a patch which programs hold the construct that it changes. That is most of what the days have to teach. But they might order probes for everything, plan the skeptics too short, and reopen a question that has its answer.

**Grade:** 4.

**What in the way it is built brought this about.**
- "Open" is written from the last source of the days, the review, and nothing in the form asks whether the question was answered since.
- "Done" has a place for what was decided and none for the reason that the decider gave. So the refusal stands there without its ground.
- The half on 24 December rests on the review alone. "From" names no message of that day, and no message for rung G. The errors of point 3 would have shown in the batch record or in the worker's brief.
