# Finished patches in a climb batch, 23 and 24 December 2026

## The days, told before the account was opened

**What brought it up.** On the afternoon of 23 December three pieces for the next batch were being worked out by probes: the caches on disk, the speed of the checker, and one JVM for the gate's last step. The coordinator wanted to leave a small related defect to the batch. The curator objected (`037815e4-fb1a`, 16:54 UTC): let the probe finish it, "so that we in the run just apply the patch and do not let it improvise … We will have enough problems integrating two complex changes, I believe." The coordinator agreed and proposed one step more: before the launch, one worker puts all the patches on one tree, builds it and runs their tests (`ba04dcbc-00c7`). "yes, do the rehearsal before the launch" (`de49d567-948d`).

**The curator's doubt.** A minute later the curator said that runs with patches made beforehand had not seemed short, and asked for a measurement from climb batch 38 on: were such rungs faster, and if not, what took so long (`92a84dda-1d83`). A worker measured 91 rungs (`explorations/reviews/prebuilt-rungs-2026-12-23/REPORT.md`; told in `e75a6dcd-3ab8`, 17:10).

- With a finished patch for the whole change (12 rungs) the worker took 27 minutes in the middle case, without a patch 77. With a patch for a part of the change (7 rungs) it took 121, so that saved nothing.
- The time went into repeats that our own briefs ordered. In batch 41 the code was done after 35 to 53 minutes, and whole suites ran for 66 to 109 minutes after it. In batch 43 one worker spent 22 of 67 minutes compiling the library on the old code, to see one test fail.
- No finished patch needed mending when it was applied. Yet the skeptics found seven faults, in 3 of the 12.
- The rungs were only 112 of batch 43's 296 minutes. Shorter rungs cannot shorten the rest.

**The decision.** The coordinator recommended moving the skeptic's attack into the rehearsal, so that the run would only apply, test and land. The curator refused (`fb5b4c77-42bb`, 17:20): the attack stays in the run. The worker writes the test, sees it fail, applies the patch and sees it pass; the skeptic attacks and mends. The rehearsal was ordered because these pieces may interact, and "different files" had not convinced the curator that they do not. "I don't want to do everything in probes … what's the point of the climb batch?" The coordinator took it so (`892e6ddd-6449`): only the repeats go, the rehearsal is for cases like this one and no rule for every batch, each piece stays a patch of its own, and tests are added for the places where the pieces meet. "Okay, we are aligned on the rehearsal" (`4a416c94-b9b9`). The same evening the workflow got the field `finishedPatch: true` and a short role text, `batch-roles/rung-patch.md`, which forbids running again what the probe ran (`f2b202c4ad`). The report, which still advised a skeptic before the launch, was corrected (`eda7431b-7868`).

**How it went.** The rehearsal ran from about 20:10 to 21:45 (`explorations/coordinator/evidence/climb-batch-44-rehearsal.md`). It found one text conflict, whose solution it left for the gather, and one fault where two pieces meet (a counter that nobody gave back), which it repaired with a test. The gate's last step passed all 496 programs. Run 1 of batch 44 started at 21:30 with three rungs (`8e463bed-fff7`). A fourth had been finished on its own before the launch and nothing took its place; the curator noticed the idle lane (`c007e1be-01d0`, `07dfa712-5a95`). The lane served to fit run 2's finished patches onto run 1's tree.

**What came of it.** The rungs were not short. By the times of the agents, the workers took 24, 53 and 82 minutes and the skeptics 105, 56 and 97. The curator asked in the morning what a skeptic did for an hour and a half after a patch that was applied in some 21 minutes (`8155a505-3bfb`). The answer (`9cc2bc03-a8bb`; report of the copy `af68916e5cfba0c73`): it found a valid program that compiled in 12 of 40 tries, an error message that changed from compile to compile, and a leftover after a crash. The gate would not have caught them. About 15 to 20 of its last 42 minutes, spent on confirming, could go. The review of the run counts thirteen faults that workers and skeptics found in patches that had been built, tested, rehearsed and read by Fable, and says that "finished patch" is no measure of time where the patch changes what the compiler remembers (`explorations/reviews/batch-44-review.md`, finding 9).

Run 2 showed the other side on 24 December. One of its rungs applied a finished patch whose report claimed something that had been read and not run. The rung's "Checks left" said nothing was left, and the new role text forbade repeats, so nobody ran the gated programs with a `where` clause. The gate was red twice, and that cost three and a half hours. A search for the construct would have found both in two minutes (`explorations/reviews/batch-44b-review.md`, section 2). The role text asks for this search today.

At the end of 24 December the question of a trial on one tree came back for batch 45. The probe session had two more finished pieces. The curator let the trial merge decide: "Five if the trial merge holds, otherwise three" (`52076dc4-3f6f`, `7830be44-c4b9`).

**What I would tell a colleague.** Have the probe finish the whole change, with tests, or do not count on saving time. Forbid the repeats by name, but let the brief name what the probe did not run, above all the programs that hold the changed construct. Try patches on one tree first if they may touch each other. Keep the skeptic in the run and plan one to two hours for it where the patch changes what the compiler keeps in memory.

---

## The account, held against the days

Read after the page above was saved: `tmp/rewrite/account/12-23-finished-patches.yaml`.

**A correction to my own page first.** I wrote that the new role text forbade repeats and that so nobody ran the programs with a `where` clause in run 2. The review says the same (`batch-44b-review.md:57`), and it is wrong. That rung, G, held three finished patches and three steps to be worked out. It did not say `finishedPatch`, and its worker's brief names `rung-new.md`, not `rung-patch.md` (`workbench.py --brief a8c29e615bc9567ef`; `plan-44/manifest/lists44.py` sets `finished` for C, J and D alone). What kept the worker from the programs was the paragraph in its own section, "Nothing else of 1 to 3". The account gives exactly that cause and does not repeat the review's error. It is better than my page here.

### What the account lacks or has wrong, the weightiest first

1. **It does not say that rung G was not run by the method that it describes.** The account tells rung G as an example of "what can go wrong when nothing is repeated", and then gives the method of `rung-patch.md` with its flag. A reader will take the two for one and conclude that the method failed on 24 December. In truth the method had been used only by the three rungs of run 1. Rung G was a mixed rung. The study of 23 December had just advised against such rungs: "One worker does one patch. A rung with 'and the next row too, where small' is a part patch" (section 6, point 7). The account tells of the six steps and does not draw this line. One sentence would mend it: the rung was mixed, so it went without the flag and by the text for new work, but its section carried the same "Checks left".

2. **The method and the open point are out of date for a reader who comes later, and the account does not warn of it.** `open` says that the search for the programs which hold a construct "was not yet in the worker's text". That is right for 24 December. It has stood in step 4 of `rung-patch.md` since 25 December, 10:25 UTC (`b9612da229`). The account knows the file and says "since the evening of 23 December", which sounds like today. Somebody with a batch before them could plan by the four steps and miss the search, or propose it again. The account may stay within its days, but it should say that the file has the valid form, or name the commit that closed the point.

3. **It hides what the workers found, and why one of them was slow.** It says that "workers and skeptics found thirteen faults". By the review the workers found five of them and the skeptics eight. The worker of 82 minutes, for the checker, spent about 50 of them comparing kept answers with fresh ones, a check of its own. It repaired two faults of the patch, the first of them 23 minutes after its start (`81ed400f52`). So the long time was no repeat, and a planner should know that a worker who tests a finished patch in its own way also finds faults. The account explains only the skeptic's time, so 82 minutes stands there without a reason, beside a median of 27.

4. **It leaves out how the trial on one tree went on.** While run 1 ran, a worker also tried the finished patches of run 2 together, on run 1's tree (`evidence/climb-batch-44-run-2-patches/README.md`). It reported that none hurts another. The merge of run 2 then still found two pairs of rungs whose texts fitted and whose behaviour clashed, and it took 51 minutes (`bc3f35a3-9d0d`, `78b09f65-1ce5`). One of the two, the type of a name in a `typecase` clause, lay between a finished patch and a step that was still to be worked out; I infer this from the sections of the rungs. So a trial covers only what is finished before it. In the last hour of 24 December the curator let such a trial decide whether run 2 of batch 45 takes five pieces or three (`52076dc4-3f6f`, `7830be44-c4b9`). The topic names "what is tried before the launch", so this belongs here. The account cites the message on the merge among its sources and tells nothing of the clashes.

5. **A small one: the curator's own reason for finishing patches first is there, but the fallback is not.** When a fourth piece was finished before the launch, its rung fell out and a lane stood empty, which the curator noticed (`c007e1be-01d0`). It is a cost of finishing pieces early. It may be told in another account of this night; if so, nothing is missing here.

### What it has that is not of these days' matter

Nothing of weight. The two sentences on the judge who ruled on one of two red lines belong to the story of the gate, but they keep the reader from charging all three and a half hours to the patch, so they earn their place.

### What it has better than my page

- The cause of rung G's failure, as said above, with the probe's one program that had such a bound and passed. A reader sees how a sound-looking claim got through.
- The third limit of the measurement: the probes took as long as the rungs or longer, so "the gain is in the run, not in the sum", and the 15M tokens before the run against 5.6M in it. I had left both out, and they decide whether a probe is worth it.
- Why the curator refused to move the attack, and why "different files" is a weak answer. Both are told as reasons and not only as a ruling.
- The three places where the pieces could meet, and that the tests were seen to fail on a tree broken for the purpose. That is something a worker can copy.

I checked the numbers against the report, the reviews and the agents' times. They hold: 27, 77 and 121 minutes, 66 to 109, 22 of 67, 112 of 296, the times of run 1, 12 of 40, 1,151 programs, 32 programs, three and a half hours.

### The three things at the end

**Would somebody who was there find the days again?** Yes. The doubt about the short runs, the refusal of the attack in the rehearsal, the reason for the rehearsal, the question about the skeptic's hour and a half and the red gate of run 2 are all there, in order and with their reasons. The curator would miss only the question about the 50 minutes of merging and the word on the trial merge for batch 45.

**What would somebody with the like work do differently because of it?** They would have the probe finish the whole change with its tests, write the brief so that nothing of the probe runs again, and keep the skeptic. They would plan long hours where a patch changes what the compiler remembers, try pieces that may touch on one tree with a test for each place where they meet, and hold "Checks left" against what the patch changes. That is the right lesson. They would not learn that a mixed rung is the thing to avoid, or that the search for programs is already a rule.

**Grade: 4.** It needs three or four sentences and no rebuilding: the mixed rung and its missing flag, a pointer to the valid form of the role text, the workers' share of the thirteen faults with the reason for the 82 minutes, and the clashes that the trial could not see.

**What in its build brought the gaps about.** The course follows the first run closely and then jumps to the one failure of the second, so what lay between them, the second trial and the merge, fell out, though its source is cited. The method stands as a block of its own after the story, with a date for its start and none for its state, so nothing shows that the failed rung ran by another text and that the text has changed since.
