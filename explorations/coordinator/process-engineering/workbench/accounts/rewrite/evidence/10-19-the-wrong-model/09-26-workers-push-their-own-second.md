# Workers commit and push their own files, and the permission check refuses them (26 September)

## What the days were (written before the account was opened)

All times are UTC on 2026-09-26.

**Before.** Since 18 September the agents of a batch committed and pushed to their own `wip/` branches, on the curator's yes, so that a dead container loses nothing. The workers that the coordinator launches by hand with the Agent tool were told "Commit nothing", and the coordinator committed their files after review.

**What brought it up.** Batch 4 ran overnight. Beside it two hand-launched workers ran: S1 (how the specification marks a change) and S2 (which examples of the specification the new rule refuses). Their uncommitted files set off the stop hook again and again, and the coordinator answered it with a bare `.`. At 01:52 the curator wrote: "Workers should be committing themselves as they go, focused their files only. Protects against container failures and stops from harness bothering you about uncommitted files, that you are hiding under `.` replies." (f8677d2d-b2a7). He followed with "Want that a standing protocol?!" (8b21b13a-f0e7).

**The rule.** Within a minute the coordinator wrote it into `explorations/protocol.md` § 5 and POSITIONS (`45570dc0a4`) and told both running workers by message (eeabe7da-ddf3). A worker commits only the paths that it wrote, in one command, and pushes `main` and the container branch. Before a push it looks at `git log origin/main..main`. If commits of others are there, it only commits, because a batch's gather puts rungs on the local `main` before their gate has passed. The coordinator then searched the record for "workers commit nothing" and admitted that the rule stood nowhere in the curator's words. It was the coordinator's own practice, probably grown out of the 85M of caches that reached `main` on 19 September, and carried across compactions as if it were the curator's (0e2c6f5a-5c82).

**The refusals.** Within twenty minutes the automatic permission check of Claude Code refused workers three times, each time as "Modify Shared Resources".
- 01:54: S1's commit went through (`9e288c508`), its `git push origin main` was refused. It stopped and reported.
- 02:13: S2's commit of its probes was refused, and seconds later its next probe run too. 8 of 22 probes stayed unrun. S2's brief still said "Commit nothing"; the new rule had reached it only as a message from the coordinator.

The coordinator held its own pushes as well, since any push of `main` would have carried S1's commit, and asked for one yes: workers commit, the coordinator pushes (5c85a39c-6909). After S2 it asked more widely: may it commit and push what the check refused the workers, with the probes unrun unless the curator says so (46818c0b-13a2)? The curator was away, so this stood for five hours.

**The morning.** At 07:05 batch 4 was done and its push was held on another question, rung C's stop. The coordinator said that this push would also carry S1's note (d25fa933-d997). "(a), push" (583918f3-69e3), then "Also push everything to main." (a548270e-0263). The coordinator committed S2's files (`609053b6f`) and announced: "From now on, I'll commit and push any worker output the permission system refuses them" (bb46f029-5e25). That reads a standing permission out of a sentence about what lay there; the curator did not object. At 07:31 he quoted the line on the 8 probes and had them run (1a96a0ef-62e4). The coordinator ran them itself, and found on the way that the probe runner's compiled step was broken. All morning the briefs said: commit your own paths as you go, do not push, and if the commit is refused do not retry or work around it. Some ten workers worked so, and the coordinator pushed for them.

**Noon.** Batch 5 was running. The brief for the Fable worker on `SUM` told it to push to `main`, and this time the check refused the launch itself (12:29). The coordinator proposed a worker that writes into the scratchpad and commits nothing. It said that this breaks the curator's rule and risks the work if the container dies, and named a permission rule in the settings as the other way (8142af4b-f3e9). The curator: "I'm giving explicit permission to push. Tell the auto classifier to fuck off." (47f11702-1e2c). The coordinator launched again at 12:35 with these words quoted at the head of the brief. The launch passed, and at 13:19 the worker committed and pushed both branches by itself (0322ee9b-88af, `d53bd8d452`, f9ca0230-596b).

**The last piece.** The next Fable worker (on the `MAX` and `MIN` identities, launched 15:48) had the same permission and the same check before the push. At 16:12 it found rung Z's ungated commit on `main`, committed (`b0f48231d`) and did not push. So the check did what it was written for. But its commit now lay between two rungs of batch 5, and the coordinator said that the brief should not have allowed even a commit on `main` while a gather might run (821fb387-88aa). It went out with the batch.

**What came of it.** The rule that workers commit their own files has stood since. What the check lets through was learned only by cases: a commit passed for one worker and was refused to another, and a push and a launch were refused until the curator's own words stood in the brief. No permission rule was set in the settings on that day. Today `fortress-repo` has one fixed push command that the settings allow, and says that a refusal goes into the report and is not worked around.

## The account against the days

I checked the account against the transcripts of all workers launched by hand that day, the briefs, the commits and the boot notes. Its counts are right. Thirteen workers were told to commit and not to push, and none of their commits was refused. Nine later briefs gave the push commands, and no launch and no push of theirs was refused. The two noon briefs differ exactly where the account says. My own page says "some ten workers" and should say thirteen.

**What falls short, the weightiest first**

1. **It ends on a state that no longer holds, and does not say so.** `open` says "Nobody added a permission rule to the settings". That is true of the day. But on 2026-10-19 the curator had allow rules for the pushes added (`100e40b7b4`), and on 2026-11-30 one for the atomic push (`c455506e49`). Today `fortress-repo`, `references/committing.md`, gives one fixed push command that these rules match, and `references/session.md` says what to do after a refusal. The account has a whole section on "the brief that passed", with two separate push commands. A reader with the like work could copy that brief and quote the curator's old sentence as the key, although the lasting answer was the rule in the settings. One sentence with the later commits would prevent it.

2. **It does not say why the refusal at noon happened at all.** It gives both halves: the boot note said that workers commit and the coordinator pushes, and § 5 of the protocol still said that workers push. It also says that the launch came just after a compaction. It does not join them. The transcript shows the link. The boot note said since 07:12 "Workers are now briefed to commit and not push, since the permission system refuses their pushes", and it still said so at noon. After the compaction the coordinator read only the beginning and the last 5,000 characters of that long note, and this sentence was in neither part, nor in anything else that it read before the launch. It told the curator that it had read "everything in the boot order" (729f5f62-a0b9). So it wrote a brief by the protocol and ran into what it had already learned in the night. The lesson for the next coordinator is to correct the rule itself when practice departs from it, since a remark in a boot note can go unread. The account leaves the reader to find this.

3. **The cost of the five hours is not told.** The account says that nothing was pushed to `main` from the night until 07:11, and its `kind` line says "work held up without need". Nothing in the text supports "without need". What matters is that S2's note, 22 probes and 28 captures lay uncommitted all that time, which is the very loss that the curator's order was to prevent. Also missing is that the coordinator asked at 01:56 and 02:26, when the curator had gone, and that an ask at night waits until morning.

4. **The curator's reproach is softened.** He wrote that the coordinator was "hiding" the reminders "under `.` replies" (f8677d2d-b2a7). The account tells the dots with their excuse, the curator's word of 19 September, and leaves out that he now held them against the coordinator. His sentence at noon about the "auto classifier" is also only paraphrased as "explicit permission". Somebody who was there remembers the day by these two sentences. The excuse itself is true (1512a282-90af) and worth keeping.

5. **One order of events is turned round.** The account has the coordinator search the record first and then write the rule. It wrote the rule at 01:53 and searched at 01:54:46, after the curator's second message had asked about a standing protocol. This changes little, but the rule was written before the coordinator knew that the old practice was its own invention.

6. **A small gap.** "At 07:11 the curator let batch 4 be pushed" does not say that the push was held for another reason, three tests whose output had changed. A reader may think that it was held by the refusals.

**What it has better than my page**

- It reads the curator's second message rightly, as the question whether this was not a standing rule already. The coordinator's answer, "Yes, in its essence", fits only that.
- It follows all later briefs of the day and shows that three launches passed with the commands alone. So it says honestly that nobody knows what made the check let the noon launch pass. My page comes close to saying that the curator's words in the brief did it, and the day does not prove that.
- It notes that the noon brief was the first to contain push commands, and that S1 and S2 had a brief that said the opposite of the message they got later.
- It draws the limit of the look at `origin/main..main`: it protects the push, and the commit still lands in the middle of the batch.

Nothing in it is foreign to the topic. The faulty probe runner is a side matter, but it is short and belongs to the 8 probes that were refused.

## Verdict

**Would somebody who was there find the days again?** Yes. The night, the three refusals, the wait, the morning's order, the noon launch and the withheld push of the afternoon are all there, in order and with the right numbers. They would miss the curator's voice.

**What would somebody with the like work do differently?** They would let workers commit their own files by an explicit list, look at `origin/main..main` before a push, and keep a worker's commits off `main` while a gather may run. They would report a refusal and not work around it. They would not learn from it that the settings now allow the push, nor that a rule which practice has overtaken must be corrected where it stands.

**Grade: 4.** It is accurate and careful, and needs a few sentences, not a new build.

**What in its build brought the shortfalls about.** The account stops at the end of its day, and `open` is written as of that day without a date, so a settled matter reads as open. `course` tells each step with its facts but seldom says what followed from what, so the cause of the noon refusal stands in two paragraphs and is never stated. The judgement "held up without need" stands only in the `kind` line, where no reader can check it.
