# The microGPT check under walk at a batch's landing, 2026-10-03 to 2026-10-08

## The days, before the account was opened

**What brought it up.** After a climb batch lands, its commit stage starts `explorations/coordinator/tools/mg-run.sh` in the background. The script runs two programs in the interpreter (walk), `MicroGptFlatCheck` and `MicroGptAplCheck`. Each makes 40 comparisons of the model with reference values from Python. The run blocks nothing; somebody reads it afterwards. Batch 9's run passed 40 of 40. Batch 10 landed on 3 October at about 11:00, and the coordinator's landing message (96118fdc-1cbc) did not say that this check was missing. The review after the batch found it (`explorations/reviews/batch-10-review.md`, section 6 and finding 1): the session's automatic permission check had refused the script because it runs `rm -rf` on its own cache folders, and the commit agent had said so and not gone around it. Batch 10 had changed numbers, orderings, `List`, generators and reductions, which is just what this check is there to catch.

**How it then lay for five days.** The review named a cure that needs no permission: give the script a form without the removal. The coordinator told the curator of the gap at 11:24 (f141f375-e7f1), but only as a matter for the curator: approve that one run by hand, or add an allow rule. It would come "after your answer on the ultracode run". `PLAN.md` was given the same reading (`0cf66dbdbe`): the script is not edited to get past the check. The next mention I found in the talk is one line of a list on 8 October at 12:53 (813e732b-893f), and then point 4 of the held points at 16:04 (99b765d9-59ee).

**8 October.**
- 16:07 (85b76a49-9b6a): the curator asked what was stopping it. They had said before that a few iterations for correctness are enough, not 20 minutes of "meaningless numbers" (so already on 8 September, in an instruction to an earlier worker that they quoted in e10747b2-4411). An automatic checker could not know that, so the reason had to be another one.
- 16:09 (d2e9b937-2912): the coordinator named the `rm -rf` and proposed a fresh folder for each run, with no change to permissions, and one run of the check after the four-thread suite run.
- 16:20 (367df0ef-ab18): "Yes, but only if they run few iterations. Not a full training that takes ages. Adjust if needed." Within a minute the script was changed (`98ed1f5c1f`), and the coordinator answered that the programs "already fit your limit, so they need no adjustment" (f04a3074-0b39). It gave no running time, although the batch script said "about 80 minutes each".
- At about 17:17 the container was found replaced by a fresh one. The suites had to run again first, so the check started at 17:41 (c79e7bed-1c4a).
- 17:47 (84b05923-335c): "Jesus Christ, the micro GPT check is running for five minutes already." The answer: about 30 forward-and-backward passes per program, at roughly 10 s each (d62f24c3-74ee).
- 17:49 (d0e6fb45-efe2): the curator set the measure. Two passes; it has to show that the mathematics works and that changes to the library, such as the arrays, broke nothing; "it needs to run under a minute, okay? That's the goal. Otherwise, it's useless waste of time." This went into `POSITIONS.md` at once (`cba1664bb3`). The coordinator let the nearly finished run end and sent a worker for a quick version (a700f3b9-6e97).
- 17:53 (6b814b1d-aa08): the full pair passed, 40 of 40 each, in about 11 minutes side by side. Batch 10's changes had not broken the model, so the check owed since 3 October was paid.
- 18:07 (39653ca0-437a; worker ac130c848adc96955; `7e3fe5b7b9`): the quick pair, `MicroGptFlatQuick` and `MicroGptAplQuick`. Two passes with one Adam step between them, 7 checks each, about 56 s for both from empty caches on an idle machine. 25 to 36 s of that is spent before the first check, mostly on loading the library; a pass takes about 5.5 s. With one comparison made wrong, each printed FAIL and exited with 1. `mg-run.sh` runs this pair by default, and the 40 checks only with the word `full`.

**What came of it.** The commit stage calls the script without `full`, so it now runs the quick pair. The out-of-date "80 minutes" was noted for the redesign of the batch script (`db3e0962da`). That evening the redesign also made a check that is refused, unfinished or failed appear in the batch's list of findings unless both programs print ALL PASS (`29e1a68a6a`); the old test looked for the word FAIL, which the passing line "0 FAIL" contains and a refused run does not. Batch 11's landing on 9 October recorded the quick pair as passed, in 52 s and 44 s (`f9d3ec826e`).

**What I would tell a successor.** A step that the permission check refuses is first a question about our own script: can it do without the refused command? Only if not is it a question for the curator. A check that did not run belongs in the landing message. And when the curator sets a limit on how long something may take, answer with the time it takes, not with what it does.

## A correction to my page, from the sources read while comparing

My page above says, as the talk does, that the script was refused because it runs `rm -rf`. The transcripts say otherwise. What the permission check refused was the way in which the script was started: `run_bg`, a shell function that hands the command to `bash -c` in a variable, so that the check cannot read it. Its message says "This command passes a shell -c script that runs rm, and Claude Code could not check the script for dangerous removals". The command it judged held no `rm`.

- Batch 9's commit agent (ab11cadacb699398e, 3 October 03:21) started the same script, with the same `rm -rf`, on the same version of Claude Code, by a `bash -c` with the path written out. It ran.
- Batch 10's commit agent (afd13f605bd0f9565) was refused twice with the same message. The first time, at 10:55:44, `run_bg` was to start a build of the specification, which has nothing to do with `mg-run.sh`. The agent then started that build without `run_bg`, and it ran. The second time, at 10:58:49, `run_bg` was to start `mg-run.sh`. The agent read the script, saw the `rm -rf` there and named it as the reason. The review, the coordinator and `PLAN.md` took this over.
- Batch 11's commit agent (a13caede17b120a3e, 9 October 04:01) was refused again, although the script no longer deleted anything. It wrote the command out in the line, and the check ran.
- Batch 11's review found the cause (`explorations/reviews/batch-11-review.md`, section 3), and `96ea24232c` (9 October 06:50) replaced `run_bg` in all briefs: the check had "refused at all nine uses". The rule now stands in `fortress-repo`, `references/session.md`, "Long commands".

On 8 October itself the coordinator started the script directly, so that run could not show whether the cure held.

## The account against the days

**1. The cause is wrong, and so is the cure (`why`, `done` 1, and the heading).** The account says that the check "refused every command that runs `rm -rf`", and that "only a script that does not delete" was needed. It repeats faithfully what the coordinator told the curator (d2e9b937-2912), but the transcripts and the next batch refute it, as shown above. This weighs most. Somebody who meets such a refusal later would search their script for deletions and rewrite it, and would be refused again. The rule that helps is another: write the command out in the line, and do not pass it to `bash -c` through a function or a variable. The new account should tell the diagnosis of those days as what was believed, say that the refusal came back on 9 October with the changed script, and name the true cause with `96ea24232c`.

**2. "No batch had run with this yet" leaves the end out.** The next landing came ten hours after the episode's last day. It shows two things: the refusal came back, and the quick pair then passed, 7 of 7 each, in 52 s and 44 s (`f9d3ec826e`). A reader months later is left with an open question that the repository answers. One sentence is enough.

**3. "Nobody had looked at it that way until the curator asked" is wrong.** The review of batch 10 proposed on 3 October, in its finding 1, to give the script "a form the safety check allows", "or no removal". The coordinator put to the curator only the approval and the allow rule, and `PLAN.md` made the review's own proposal wait for the curator's word as well. So the lesson is not that the idea was missing. A repair of the project's own tool, which needed nobody's permission, was parked as a question of permission, and the question then stayed unasked for five days. That is what a coordinator can do differently.

**4. The landing message is missing.** At 11:02 on 3 October the coordinator reported batch 10 as landed (96118fdc-1cbc) without saying that a check had not run, although the commit agent's result said so plainly under "Not done". The curator heard of it 22 minutes later, from the review. The account says only that the agent "said so in its result", so the reader does not see where the news stopped.

**5. The curator's words are missing.** Somebody who was there would know these days by "Jesus Christ, the micro GPT check is running for five minutes already" and "it needs to run under a minute, okay? That's the goal. Otherwise, it's useless waste of time." The account turns both into plain report ("asked how many iterations it was computing", "set the bound"). It also leaves out that the curator had asked for few iterations before, in an instruction to an earlier worker that they quoted on 8 September (e10747b2-4411), and again at 16:07 on 8 October. With that, the running time that the coordinator did not name is no small slip: a known wish was answered with "they need no adjustment", while the batch script said "about 80 minutes each".

**6. Smaller points.**
- `done` 4 says that the last stage "lists it for the coordinator if not all comparisons pass". That is right only with a second commit, `29e1a68a6a`, four minutes after `e020159857`, which the account does not name. The first version searched for the word FAIL, so it would have listed the passing line "0 FAIL" and would not have listed a check that was refused.
- The replacement of the container at about 17:17, which delayed the run by an hour, is not told. The account's `kind` line names "container and platform" all the same. For either reader this changes little.

**What the account has better than my page.** `matter` explains in three sentences what the check is, for somebody who has never seen it. `why` puts side by side what the coordinator answered about the length and what it left out, more clearly than my page. `open` says that the full check is no longer started by anything, which I did not say. Its figures (40 of 40, eleven minutes, 56 s, 25 to 36 s, 5.5 s, some 30 passes) agree with the sources. Nothing in it belongs to other days or another topic.

## The three things

**Would somebody who was there find the days again?** Yes, mostly. The order of events, the figures and the five days of waiting are right. The curator's sharpness and the earlier request are not there, and the reason for the five days is told more kindly than it was.

**What would somebody with the like work do differently because of it?** They would say how long a check takes before they are asked, give it a quick form, and make sure that it can fail. That is worth having. But at the next refusal by the permission check they would look for `rm -rf` in the script and miss the real cause. For that part the account does harm.

**Grade: 2.** The second half, on the quick check, would earn a 4. The first half, which also gives the account its heading, rests on a refuted cause.

**What in the way it is built brought this about.**
- Its sources are the messages of the talk. The refusal itself, and the command that was refused, stand only in the transcript of the commit agent. That agent is not under `workers`, where only the reviewer and the author of the quick programs are named. The field `why` asks for one firm cause, so the coordinator's explanation became the account's own statement, with nothing to mark it as unproven.
- The account ends with the last day of the talk, and nobody looked at the next run of the thing that had been repaired. For an episode about a repair, the first later use belongs to it.
- The review of batch 10 is listed under `docs`, but its finding 1 contradicts the sentence that begins "Nobody had looked at it that way". The report was named and not held against the text.
