# The microGPT check under the interpreter, 2026-10-03 to 2026-10-08

## The days, written before the account was opened

**What the check is.** When a climb batch has landed, its commit stage starts `explorations/coordinator/tools/mg-run.sh` in the background. The script runs two programs under walk, the interpreter, and compares the model's numbers with reference values from Python. It is no part of the gate. It is there to catch a library change that breaks the model.

**What brought it up.** Batch 10 landed at about 11:00 UTC on 10-03, and the check did not run. The session's automatic permission check refused the script because it ran `rm -rf` on its own two private cache folders. The commit agent said so and did not route around it. The first landing report (96118fdc-1cbc) did not mention it. The review of the batch did (`explorations/reviews/batch-10-review.md`, finding 1): batch 10 had changed numbers, orderings, `List`, generators and reductions, so this was the one check of the landed tree still owed. It proposed two repairs: a script without the refused delete, and a step that the commit agent cannot run becomes a held item that the landing report names.

**Five days of waiting.** The coordinator told the curator at 11:24 on 10-03 (f141f375-e7f1) that a manual approval or an allow rule was needed, and that it would bring this up after another answer. `PLAN.md` recorded it as the curator's to decide, with the sentence that the script is not edited to get past the check. It then stood only in lists: as the last of several waiting points on 10-08 at 12:53 (813e732b-893f), and as point 4 at 16:04 (99b765d9-59ee), when the curator had asked when the held points would come up.

**The curator asks what really stops it.** At 16:07 (85b76a49-9b6a) they asked whether they had to change permissions, and recalled having said before that a few iterations for correctness are enough, not 20 minutes on the interpreter. The coordinator explained the `rm -rf` and offered a fresh folder for each run, with nothing deleted (d2e9b937-2912). The curator agreed at 16:20 (367df0ef-ab18): "Yes, but only if they run few iterations. Not a full training that takes ages. Adjust if needed." The script was changed within the minute (`98ed1f5c1f`, two lines). The coordinator had looked into the programs and answered that they "already fit your limit, so they need no adjustment" (f04a3074-0b39). It gave no running time. The script's own time limit was 90 minutes, and the batch script spoke of "about 80 minutes each".

**The run.** It waited for the four-thread run of the test suites, which was lost with the container and repeated, and began at 17:41 (c79e7bed-1c4a). At 17:47 the curator was angry that it had been running for five minutes (84b05923-335c). The coordinator now counted: about 30 forward-and-backward passes in each program, at roughly 10 seconds each (d62f24c3-74ee). At 17:49 the curator set the measure (d0e6fb45-efe2): two passes would do, to see that the mathematics works and that library changes do not break it, but "it needs to run under a minute, okay? That's the goal. Otherwise, it's useless waste of time." The coordinator let the nearly finished run end. Both programs passed 40 of 40 after about 11 minutes each, which paid what batch 10 owed (6b814b1d-aa08).

**What came of it.**
- The rule stands in `POSITIONS.md`, "The microGPT walk check is quick." (`cba1664bb3`).
- An Opus worker (ac130c848adc96955) wrote `MicroGptFlatQuick.fss` and `MicroGptAplQuick.fss` (`7e3fe5b7b9`). Each does two passes with one Adam step between them and makes 7 checks. The pair took 56.7 s and 55.7 s from empty caches on an idle machine. Of that, 25 to 36 s pass before the checks begin, mostly loading the library, and a pass costs about 5.5 s. With one comparison falsified, each program printed FAIL and exited with 1.
- `mg-run.sh` runs the quick pair by default, and the full pair only with the word `full`. The coordinator reported it at 18:07 (39653ca0-437a).
- The worker also named the texts that were now out of date, the batch script and the skill's `interpreter.md`. Both were corrected that evening (`e020159857`, `071b8263b5`).
- The redesigned batch script lists the check as a point for the coordinator unless both programs print ALL PASS (`29e1a68a6a`). An earlier test for the word FAIL would have tripped over the passing line "7 PASS, 0 FAIL". With this, a check that did not run is reported too.
- Batch 11 landed at 04:06 on 10-09 with the quick check run in its commit stage, 7 of 7 twice (`f9d3ec826e`, fdd1f796-2362).

**What I would tell a successor.** Two things cost the curator's patience. A refused step whose repair was two lines waited five days as a question about permissions, and was solved in minutes once the cause was put plainly. And a yes that hung on "few iterations" was answered with a description of the programs instead of a count and a time.

## The account held against the days

The account is `tmp/rewrite/account/10-03-microgpt-check.yaml`. The page above stands as it was written before I opened it. In one point the account is right and that page is wrong, as the first item says.

**1. What the account has better: the cause of the refusal.** My page repeats the reason that everybody gave in those days, the `rm -rf` in `mg-run.sh`. The account says that the way of starting was the cause: `run_bg`, a shell function that hands the command to `bash -c` in a variable, so that the safety check cannot read it. I checked this in the raw transcripts, and it holds in each part.
- Batch 9's commit agent (ab11cadacb699398e) started the same script, `rm -rf` included, with the command written out behind `nohup bash -c`, at 03:21 on 10-03. It ran.
- Batch 10's agent (afd13f605bd0f9565) had its start of the specification build refused at 10:55, and its start of the check at 10:58, both through `run_bg` and with the same message.
- In batches 9 and 10, under version 2.1.288, ten calls that defined the function and used it were refused, and none ran. The calls that took the function from a file ran.

For a reader who meets such a refusal this is the most useful part of the account. It also gives the form that works.

**2. What the account lacks, and it weighs most: its open question was answered ten hours after the last message that it tells of.** Under `open` it says that nobody had tried whether the changed script gets past the check, and that the batch script "still starts it through `run_bg`". Batch 11 tried it at 04:01 on 10-09.
- The commit agent (a13caede17b120a3e) was refused again, with a script that no longer held any `rm`. It wrote the command out behind `nohup bash -c`, and the check ran: 7 of 7 in both programs, in 52 and 44 seconds.
- The review of batch 11 counted nine refusals of `run_bg` in nine uses (`explorations/reviews/batch-11-review.md`, section 3).
- The skill's `session.md` got the written-out form in `7b3226bb29`, and the batch script in `96ea24232c`, both on 10-09.

This changes three things. It proves the account's own explanation, which now rests on inference. It shows that the repair of 10-08, the script without the deletion, did not remove the refusal. And it closes the point. As the account stands, a reader months later takes it for open, looks for a `run_bg` that is gone from the batch script, or tests again what was settled. "Neither the review nor the talk says so" is true of batch 10's review and of these days, but the next review did say so. One or two sentences with these two commits would do.

**3. The proof of the cause cannot be found from the account.** Under `from`, `the_refusal` names only d2e9b937-2912, the message in which the coordinator gives the reason that the account rejects. The transcripts that speak for the account are named only as two worker IDs in another field, without the times of the calls. A reader who doubts it, against a review, PLAN and the coordinator's own words, has to search as I did.

**4. The curator's voice is flattened at the turning point.** At 17:47 and 17:49 on 10-08 the curator was angry. The account writes that they "asked how many iterations it was computing" and that a longer check "is a waste of time". Their words were "it needs to run under a minute, okay? That's the goal. Otherwise, it's useless waste of time." (d0e6fb45-efe2). Somebody who was there remembers the moment by this. For somebody who was not, the anger shows what it cost to answer a condition without a number. The account does hold the facts of that: the yes hung on few iterations, the answer gave no running time, and the batch script gave 80 minutes for each program.

I found nothing wrong in the rest. The order of events, the numbers of the quick pair, the five days in lists and the turning round of the search for FAIL agree with the messages and commits. Nothing in it belongs to other days or another topic. The account also tells better than my page how a repair of the project's own tool became a question of permission for the curator.

## Three closing answers

**Would somebody who was there find the days again?** Yes. The skipped check, the wait, the question about permissions, the run that took too long and the one-minute rule are all there, in order and with their reasons. They would miss the curator's anger, and they would learn something that nobody knew then, the real cause of the refusal.

**What would somebody with the like work before them do differently?** They would look at how a refused command was started before they change what it runs, and write it out behind `nohup bash -c`. They would repair a tool of the project's own instead of asking for a permission. They would give a count and a time when a yes hangs on a run being short. They would look for a missing result, and not only for a failed one. But because of `open`, they might also spend time on a point that was settled the next morning.

**Grade: 4.** The account is accurate, and it corrects the record on its most useful point. It falls short of 5 because of the open question that had its answer within ten hours. The way it is built brought that about: `open` is written as things stood at the episode's last day, and nothing made the writer look whether the next days had closed the point. The missing proof comes from the field `from`, which here points into the talk, so that evidence out of a worker's transcript has no place there.
