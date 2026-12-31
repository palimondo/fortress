# Climb batch 27 on the day it ran, 7 November: the disk, the run, the push

Written from the talk, the workers' reports, the batch's record and the commits, before the account was opened. Times are UTC.

## The days, as I would tell them to a colleague

**What brought it up.** Climb batch 27 was the fifth batch of phase 4: ten rungs that move the library's natives off glue and give `SEQV` its meaning. The curator had approved the launch in advance, and it started at 06:35. The batch record expected about 206 MB for each worktree and asked for a `df` at the launch. Nobody took one. The last reading was 5.3G, from the evening before (`explorations/reviews/batch-27-review.md`, section 7, point 2).

**The disk fills.** The rung worktrees grew to between 0.3G and 1.1G, about 5.2G in all, on top of old scratch, caches and an unpacked git store. The disk was at 416M by 08:08 and full by 08:32. Rungs T and S could not even make their worktrees (08:38). N's skeptic left an empty transcript, so N landed on its judge's reading alone. Rung C could run neither checker stage. The run went on launching skeptics, judges and a repair for rungs that did not exist, about 0.42M tokens. S's judge wrote that the coordinator must free the disk first, but no stage told the coordinator. Its check-ins at 08:51, 09:36 and 10:21 read only the journal's length and the newest file names (25138b20, 1a5093cf, af411d0e). The first gate stopped at its disk check at 10:26, with 305M free.

**It is freed because the curator asks about something else.** At 10:44 the curator asked whether the next batch could be planned (265be1d3). The coordinator then looked at the disk, removed two old test worktrees and reported 633M free, as if that were enough (858de188). The curator: "That's too little disk space. Can you run the Git consolidation?" (d8b0c15d). Deleting the pip and uv caches gave 3.5G, and packing git took its store from 3.2G to 1.6G: 5.6G free at 10:52 (5ab5081b, 07304a8f).

**The demo and the hold.** The merged-diff review found that rung N's new `=` on `ZZ32` stopped one team demo, `turnersParaffins0`, against the rule that every demo keeps running (P-79). It marked the point as holding the push. The judge had walk repaired and left the demo as the team wrote it (2bc68245). All 52 demos then ran, and the second gate was green at 11:54. The script still held the push, since it read the review's mark and never the repair's result.

**Waiting for a word.** At 12:01 the coordinator asked whether to lift the hold now, or once the post-batch review found nothing, and recommended the second (d5bd2251). The curator was away. The review found the ground gone (`209192b67`, 12:35). It also named two new checker crashes on `Char`, which the gate had reported without turning red. A probe showed that they come from an unstable sort and hide no error today; that became row 929. At 13:14 nothing stood against the push, but it still waited for a "go" (e641927d). At 13:56 the curator wrote: "What was holding the push? You have a go." (2e0114a5). It was pushed at about 14:00 at `209192b67`: eight rungs, natives on glue down from 143 to 102, S and T moved to batch 28 (ab2d1285).

**What came of it.** The curator called the hold "pretty lawyerly reading" and wanted it changed: "When it was fixed, then it should land." (e6fdf2cf). The coordinator's skill already said that a review which still blocks after its repair does not hold a green batch; the script did not follow it (7ccc4dd9). At 14:21 the script was fixed (`3ef9a5fc9`, 1aa59dd5): a point that a repair settled with evidence no longer holds, and the run reads the free disk before any rung starts, with a floor of 1.5G a rung plus 4G. For holds that still happen, the curator chose option 2 as the standing rule (fe9b7824): push once the review finds nothing. It landed in the skill that night as draft 33 (`c6122149`, 51bb6d2f). Another 5.3G came from speech-to-text packages, which the curator remembered (e3c9db08, 99b0a517), and the rung worktrees went after the push: 16G free. The coordinator also reported a model name in a commit's footer as a slip, and the curator, angry, ruled that this is never to be raised again (4c754391). At 14:37 the curator asked whether the batch had landed at all (371d37df).

**What I would pass on.** Read the disk at the launch and at every check-in, and read what the stages reported, not only that they move. Clear caches, old scratch and loose git objects before a launch. When a hold's ground is repaired and the gate is green, push.

## The account held against these days

The account and my page tell the same day in the same order, and I found no error in the main line. I checked its figures, times and causes against the review of the batch, the workers' reports, the commits and the recorded check-ins. The points below are small beside that. The weightiest come first.

**What it has better than mine.**

- It says why the check-ins saw nothing. Their stored text asked only to check the run, resume it if it had stopped and answer with a dot, and failing agents also write files, so some file had always just changed. The recorded notification of 08:51 and the commands bear this out. It is the most useful passage for somebody who watches a run, and I had only the bare fact.
- It explains the wrong figure of 206 MB: that is a worktree just made, before the test caches come.
- It tells that the reason to wait for the review was real, how the cause of the two crashes was first guessed wrongly from reading (rung C) and then measured (the sort, fed by rung N). My page passes over the wrong guess.
- It tells that the journal was damaged, so a resume would have met a broken line. I left that out.
- The part `clearing` lists what was freed, how much each gave and why it was safe. A coordinator with a full disk can work from it directly.
- The part `open` says what the review had proposed and what was not built, and that the new check looks only once.

**What it lacks.**

1. *The lesson for the watcher stands only as a gap.* `open` says that nobody proposed that a check-in read the free space or the results. That is true of the day, as far as I found. But the reader comes months later, and since 24 December `explorations/coordinator/tools/run-status.sh` prints the free disk and the state of the agents, and the manual has each check-in run it. The account does not say so, and a reader could take the gap for open and build the tool again. One sentence would do.
2. *That packing git is still missing from the skill.* The account says rightly that the way that freed much stood in the project's note and not in the skill's list for a full disk. It does not take this up under `open`. The list in `cloud-container`, `references/machine.md`, still does not name packing or the `pip` and `uv` caches today. The next coordinator with a full disk will find packing only in the project's note, as this one did after the curator's hint, or in this account.
3. *The curator's own words.* The account gives the judgement on the hold as a paraphrase, that what has been repaired should land. The curator wrote "That's some pretty lawyerly reading" and "When it was fixed, then it should land." (e6fdf2cf). The one who was there would know the scene by these words, and the one who was not would learn from them how little patience there is for a stop that has lost its ground.
4. *How the afternoon looked from the curator's side.* At 14:37 the curator asked "Did the batch land or not?" (371d37df), after a string of messages on the hold, the disk, the script and the footer. This is a consequence of the held push, and is not told. It would show the next coordinator that a short summary was due on the curator's return.

**What it has wrong, or nearly.**

- It says that the demo stopped "on a defect of the interpreter that the gap ledger already held". Row 921 was not in the ledger at the launch. Rung G of this same batch had found the defect, and the gather filed the row at 09:45 with that rung's commit (`8caa399e85`), a quarter of an hour before it ran the demos. As it stands, the sentence reads as if an old known defect had been overlooked in planning.
- The source of `matter`, `510b9d50-bb6d.6`, does not open as written, since that ID belongs to two messages of the curator's. One has to try `510b9d50-bb6d.2` and count. This costs a reader a minute, no more.

**What is not of these days' matter.** Nothing that I would cut. The paragraph on the unstable sort is long for this topic, but it is what made the wait until 13:14 reasonable.

**Left out of the account, and rightly or nearly so.** A chat message of the curator's at the moment of the launch reached every agent as "the user request" (review, section 7, point 3). It cost little and is another topic. My page does not have it either. The quarrel over the model name in a commit's footer, which my page mentions, is another topic too, though it came out of the same report at 13:14.

## The three things asked

**Would somebody who was there find the days again in it?** Yes. The full disk, the curator's question that brought it up, the demo, the hold, the wait and the go are all there, in order and with the right causes. Only the voice is missing: the curator's impatience, and their confusion at 14:37.

**What would somebody with the like work before them do differently because of it?** Before a launch they would read the free space against what worktrees grow to and not what they start at, and would clear the caches and pack git first. During the run they would open the results and not count files. When a script stops a push, they would ask whether the ground of the stop still stands, and compare the script with the skill before asking the curator. They might, though, set out to build a disk reading into the check-ins that exists since 24 December.

**Grade: 4.** It can stand as it is, and is better than my page. Two sentences under `open` (the status tool, and the skill's list that still lacks packing), a corrected clause on row 921 and one quotation would make it a 5.

**What in its build brought the shortfalls about.** The part `open` was written from the end of that day and not checked against today's tree, although its reader stands in today's tree. And the parts are told by causes and measures, which serves the lesson well but leaves no place in which people speak.
