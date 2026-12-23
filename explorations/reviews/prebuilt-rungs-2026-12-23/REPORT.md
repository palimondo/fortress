<!-- Whether rungs whose brief carried a probe's patch were shorter, climb batches 38 to 43, 91 rungs, and what their time went into: a finished patch for the whole change cut the worker's time to about a third, a patch for a part of it saved nothing; the time went to proving again what the probe had proved, to compiling the one library and to tests and words that the patch lacked; what the skeptics still found; what share of a run shorter rungs can save; what a patch and a brief must be for the next batch; measured from the transcripts on 2026-12-23. -->

# Did finished patches make the rungs shorter?

A rung is one change of a batch. A worker makes it, then a second agent, the skeptic, attacks it. The gate is the one full test run at the end.

**What was decided on it** (the curator, 2026-12-23, 17:21 UTC; `../workflow-redesign-2026-12-23/REPORT.md`, 8.14)

- A rung with a finished patch keeps its worker and its skeptic in the run: the test seen to fail, the patch, the test seen to pass, then the skeptic's attack. So points 2 and 3 of "For the next batch", below, are not taken as they stand: no skeptic before the launch, and the test is seen to fail in the run.
- Taken: the worker repeats nothing that the probe ran, and no rung runs a whole suite. The brief names the checks that are left.
- A rehearsal, all patches on one tree before the launch, is made where the pieces may interact. Climb batch 44's run 1 is the first.

**Your impression is half right.** Since climb batch 38, 19 of 91 rungs had a patch in their brief.

- In 12 of them the patch was the whole change. The worker took 27 minutes in the middle case (11 to 67). Without a patch it was 77.
- In 7 the patch was only a part of the change. Those workers took 92 to 345 minutes. The patch saved them nothing.

**The cases that show it best**

- *Batch 41.* Five of its six rungs carried part patches. Their code was done after 35 to 53 minutes. Then each worker ran whole test suites for another 66 to 109 minutes, because its brief ordered them. No code changed after that.
- *Batch 42.* Two finished patches of 490 and 1,080 lines took their workers 11 and 15 minutes. The patches held their own tests, and the briefs said: the probe has run this code, do not run it again.
- *Batch 43, the fix of compiled calls.* The patch was in after one minute, and the worker still took 67. Of these, 22 went to compiling the library on the old code, to see one new test fail there.

**Where the time went.** Applying took about a minute, and no finished patch needed mending. The time went to proving again what the probe had proved, to compiling the library, and to writing the tests and words that the patch lacked.

**The skeptics were worth it, but late.** In 3 of the 12 finished patches they found 7 faults, most of them crashes or wrong programs accepted. Found inside the run, such a fault costs the run a repair and new tests, once more than an hour and a half.

**The whole run.** In batch 43 the rungs took 112 of 296 minutes. The merge, the gate, a false red line and the landing took the rest. So shorter rungs can save at most 112 minutes there.

**For the next batch**

1. A patch counts as finished when it holds its tests, the specification's words and the lines for the record.
2. A skeptic attacks it before the launch, on the rehearsal's tree.
3. The brief then says only: apply it, build, show that the code is the rehearsed code, cite its runs. No run on the old code, no whole suite, no count of the checker's errors. The rehearsal has seen the first, and the gate runs the rest.
4. The build that all rungs copy holds the compiled library.

I expect rungs of about 30 minutes then, and a run of about two and a half hours, or two with the gate's new last step. That is an estimate. The work does not vanish: it moves to before the launch, where nothing waits for it.

## 1. How it was measured

- **The rungs:** the 91 that landed from climb batch 38 to 43's first run. `evidence/rungs.tsv` has a line for each, `evidence/runs.tsv` one for each run, `evidence/summary.txt` the medians. `evidence/README.md` says how to make them again.
- **Time:** from an agent's first answer to its last line, all its launches added. Exact.
- **Kinds of work:** by script, from each call's command, or for a wait from the job whose log it reads. The time in which the model answers goes to the call that follows. I checked the twelve workers with a finished patch by eye. Good to a few minutes a rung, no better.
- **What the brief carried,** read in each rung's section of the batch record:
  - *Finished patch, 12:* 40b Z; 42 A, C, F, Z; 42c Q2; 43 D, K, N, Q, T, X. The worker applies files that hold the whole change of code. Beside it stand only tests, words, checks or one-line steps.
  - *Part, 7:* 40 Y; 41 A, C, G, K, T; 42d C6. A patch for some of the rung's items, the others to be written.
  - *None, 72.* I do not split these into "design only" and "neither". The briefs that I read name the cause and the place of each repair, also where no probe had run, so the line would be my taste. 39b S names a probe's trial as a pattern and stands here too.
- **Climb batch 42d** started eight agents at once and lost commands to full memory (`coordinator/process-engineering/parallel-lanes-2026-12-22.md`). Medians "without 42d" leave it out.

## 2. Were they faster?

Minutes, the median and the range, without 42d:

| Brief | Rungs | Worker | Skeptic | Both | Changed lines, median |
|---|---|---|---|---|---|
| finished patch | 12 | 27 (11 to 67) | 22 (9 to 142) | 52 | 606 |
| part | 6 | 115 (92 to 162) | 22 (18 to 46) | 140 | 448 |
| none | 62 | 72 (15 to 161) | 39 (10 to 126) | 119 | 390 |

With 42d the workers' medians are 27, 121 and 77.

**Like with like.**

- *Inside climb batch 42,* one launch, two agents at a time: the four finished patches landed 488 to 1,600 lines in 11, 15, 23 and 28 worker minutes. The two other rungs of more than 300 lines took 31 (tests alone) and 89. The smallest rungs of that run, 34 and 43 lines, took 15 and 17.
- *There the skeptics took the gain back.* On the four finished patches they took 19, 32, 83 and 142 minutes, on the other seven 22 in the median. So both agents together took 77 minutes on a finished patch and 51 on the others, which were small.
- *Climb batch 41 against 42* is nearly an experiment. Same tools, two agents at a time, patches from probes in both. In 41 each brief ordered the whole suites and the gate's step 7 list (`CLIMB-BATCH-41.md`, section 4, "The whole tracks once" and "The listed programs"). In 42 the rule was to cite the probe's runs (`CLIMB-BATCH-42.md`, fork X22). Workers: 121 against 19 minutes. The patches differ too: 41's held 8 to 62 % of what landed, 42's 71 to 100 %.

**What is not alike.** Five of the twelve would have been short anyway: 43 K (22 lines), T (tests), X (deletions), 42c Q2 (one condition) and 40b Z (programs under `explorations/` alone). Without them the median is still 27. Since the evening of 22 December no rung runs a whole suite, and 43's agents were of a newer model version, four at a time. So 43 mixes several causes, and 42 is the cleaner proof.

**How sure.** That a finished patch shortens the worker: sure. In 90 of 100 pairs the worker with it was the faster. By how much for the next batch: a factor of two to four. That a part patch saves nothing: fairly sure, six rungs, five of them of one batch.

## 3. Where the worker's time went

Mean minutes for a worker:

| Work | Finished, 12 | Part, 41's five | None, 62 |
|---|---|---|---|
| Reading: skills, record, code | 5 | 15 | 16 |
| Applying the patch | 1 | 1 | 0 |
| Writing code | 1 | 3 | 5 |
| Builds | 2 | 4 | 4 |
| Own tests and programs | 9 | 22 | 13 |
| The checker's count and distance | 3 | 2 | 3 |
| Whole suites, step 7's list, byte comparison, model programs | 7 | 72 | 28 |
| Report, record, commits | 4 | 6 | 6 |
| All | 31 | 124 | 74 |

**Mending a patch to a changed tree: nothing.** Each finished patch applied as it was. The skeptics compared the code with the file and found it equal. In no finished rung was a launch cut.

**How much of the landed change was the patch** goes with the time (lines equal to the patch's, as a share of the landed lines):

| Rung | Patch's share | Worker | What the worker added |
|---|---|---|---|
| 42 F | 100 % | 11 | nothing |
| 43 X | 100 % | 13 | nothing |
| 42 C | 99 % | 15 | nothing |
| 40b Z | 88 % | 36 | checks that import the changed files; 22 minutes of model programs |
| 43 K | 86 % | 26 | nothing (the skeptic moved two names into imports); 12 minutes compiling the library, to compare names |
| 42 Z | 74 % | 28 | the specification's words |
| 43 N | 73 % | 59 | 354 lines of specification; the prelude's tests, 13 minutes; the count twice |
| 42 A | 71 % | 23 | test cases; 100 lines are the skeptic's repairs |
| 43 T | 60 % | 35 | tests; 20 minutes of step 7's tool, most of it compiling the library |
| 43 Q | 53 % | 27 | two unit tests, the count twice |
| 43 D | 42 % | 67 | all tests |
| 42c Q2 | 25 % | 38 | words of the specification; 16 minutes of suites |

The part patches made 8 to 62 % of what landed.

**Climb batch 43's minutes.** Workers and skeptics worked 374. Two things ate about a third:

- *Compiling the one library, about 77 minutes.* D twice (22 and 13), K 12, T 14, N 4, N's skeptic 11. The base build held no compiled library (known: the workflow study, defect 14). The base build for run 2, `/home/user/fortress-base43b`, holds none either. Alone at the gate this build takes 207 seconds. Beside three other agents it took 13 to 15 minutes, and in T it met its limit of 900 seconds.
- *The checker's count, about 40 minutes.* The old code was counted six times, by three workers and three skeptics (also in `reviews/batch-43-review.md`, finding 12). The gate counts the merged code anyway.

**Climb batch 42d's C6,** the longest rung of all, 345 minutes and 273 for its skeptic. It is a part patch with a new step on top. The patch was first built at minute 52, after half an hour of waits for runs on the old code. Eight agents crowded the machine. In its second launch about two and a half hours of 203 minutes were the suites, the distance stage and the demos.

**After the last change of code.** On the branches of 41's five part patches the last commit of code stands at minute 53, 36, 35, 36 and 35 (A, C, G, K, T). After it came 109, 66, 74, 85 and 90 minutes. In the rungs without a patch the median is 37 minutes to the last code and 34 after it.

## 4. What the skeptics still found

- **Finished patches:** 464 minutes over twelve rungs. In three they found faults of the code, seven in all.
  - 42 A, four: an alias in an `extends` clause crashed both paths; an alias of a tuple crashed; an alias with the name of another type was accepted, in a component and in an api.
  - 42 Z, one: walk refused a valid object.
  - 43 D, two: a call died at run time; a declaration ran where its `where` clause forbade it.
- **Part patches:** faults in 3 of 7 rungs, C6 with three repairs for six cases. **No patch:** in 41 of 72.
- So a finished patch is cleaner than a fresh change, 25 % of the rungs against 57 %. It is not clean. The probes' own test runs had passed on each of the three.
- **What it cost.** Where nothing was wrong a skeptic took 19 minutes in the median. In 42 A it took 142: about 105 of them were whole suites, step 7 and the demos after its repairs. One of these suites was needed, since it caught a fault in a repair. In 42 Z about 55 of 83 were suites.
- **What got past them:** in 43 N, zero tests in generic code went silently wrong. The rung reported it, the review after the batch weighed it (`reviews/batch-43-review.md`, section 2).

## 5. The run as a whole

| Run | Rungs | At work, min | Rungs' part | Share | Longest rung with its skeptic |
|---|---|---|---|---|---|
| 40b | 6 | 724 | 410 | 57 % | 211 |
| 41 | 6 | 567 | 448 | 79 % | 185 |
| 42 | 11 | 555 | 425 | 77 % | 168 |
| 42b | 9 | 603 | 479 | 79 % | 149 |
| 42c | 11 | 1,094 | 780 | 71 % | 238 |
| 42d | 11 | 1,116 | 945 | 85 % | 618 |
| 43 | 6 | 296 | 112 | 38 % | 110 |

- **Until 42d the rungs were the long part,** so short rungs would have saved much. The length was all agents' minutes divided by the two places, not the longest rung.
- **In 43 it turned.** Six rungs, 374 agent-minutes, four places. Now the longest rung set the time: D and N took 110 minutes each, with their skeptics. To shorten one of them alone would have saved nothing.
- **From 41 to 43,** six rungs each, the rungs' part fell by 336 minutes. About 260 of these are shorter rungs, since 374 minutes at two places would be at least 187. The rest is the four places.
- **What is left in 43:** the merge 20, the gate with the review 88, a judge, a repair and a second gate for a red line that was no fault 64, the landing 12. Without that red line 231 minutes, of which the rungs are 48 %.
- **So for the next batch,** from 231 minutes: rungs of 30 minutes save about 80. The gate's last step in one JVM, 15 minutes for 52, saves about 37 (the workflow study, section 10, point 10). No false red line saves about 65 more, where it would have come.

## 6. What a short rung needs

By what the runs show, in the order of what it saves:

1. **The brief forbids repeats, and orders none.** 72 minutes a worker in climb batch 41. The probe's runs count where the code is the same: `git apply` on the base must give the tree that the probe or the rehearsal tested. One command shows it: the skeptics of 42 A, C and Z applied the patch to an index of the base and compared the tree's hash.
2. **The skeptic comes before the launch.** The rehearsal puts all patches on one tree, builds it and runs their tests. A skeptic with programs of its own belongs there, one for each patch. Its repairs go into the patch, and the suites they need run where no gate waits.
3. **No red run on the old code in the run.** The probe quotes it. For the library on the old code alone 43 D waited 22 minutes and 42d C6 15.
4. **The base build compiles the one library once,** before the launch. The tool that copies the base build already takes that folder along where it exists (`tools/seed-worktree.sh:101-104`). Only the step is missing in the manual, `climb-batch-workflow.md`, "Before the launch", step 2.
5. **The patch holds tests, words and record lines.** The three that did took 11, 13 and 15 minutes.
6. **The checker's count is the gate's.** A worker or a skeptic runs it only after changing the checker.
7. **One worker does one patch.** A rung with "and the next row too, where small" is a part patch, and those did not gain.
8. **The byte comparison belongs to the rehearsal.** In rungs it took 6 to 95 minutes.

**The price.** The finished patches cost their time before. By the coordinator's list of workers, waits included: the probe of compiled calls 2 h 4 min, the one of the numerals 7 h 10 min, the aliases 19 minutes and then 2 h 4 min to finish (`../workflow-redesign-2026-12-23/evidence/05/others.tsv`). That is as long as the rungs or longer. The gain is in the run, not in the sum.

## 7. What the report hands on

**Decisions of mine.** "Finished" and "part" are my reading of the briefs, one by one, in `evidence/common.py`. No decision of the curator covers it. The time while the model answers goes to the call that follows. The other way, a kind of its own, would hide what the thinking was for; `rungs.tsv` has that sum in the columns `w_model` and `s_model`.

**A question for the curator, not decided here.** Does a patch that a skeptic has attacked on the rehearsal's tree still need a worker and a skeptic inside the run?

- (a) *Yes, both short,* about 30 minutes: the script stays as it is.
- (b) *No:* the merging agent applies the rehearsed patches, builds, and the gate starts. Saves those 30 minutes and two agents a rung. It holds only if no code changed since the rehearsal. The script has no such way today.
- I would take (a) for the next batch and (b) once it has been seen that such rungs find nothing.

**Defects:** none measured. **For FACTS:** none. **Sentences of the specification made false:** none.

**Rules for the skills.** For the coordinator's skill, on briefs: the eight points of section 6, first the one on repeats. The evidence is climb batch 41 against 42.
