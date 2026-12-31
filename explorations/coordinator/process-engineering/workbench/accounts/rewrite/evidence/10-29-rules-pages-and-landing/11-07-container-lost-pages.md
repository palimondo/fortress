# The container lost on the evening of 7 November, and the planning of climb batch 28

## The days, before the account was opened

**What brought it up.** Climb batch 27 had landed on 7 November. The curator had said that batch 28 was to be probed, planned, reviewed and launched without asking again (listed in 4efaf6bc-d846, 14:37 UTC). At 16:51 the coordinator launched an Opus planner for it (agent a0c30bfdb2bd407e5; the coordinator later always says "about 16:45"). The brief told it to commit its record and probe notes and not to push, and said nothing of committing along the way. Two messages later the coordinator's turns ended, at 16:55 (6c8836e7-e7b4). It armed no check-in for the planner, though it had armed them for the record landing just before.

**The loss.** Nothing happened for six hours. At 23:09 the platform reported that the container had been restarted and that the planner was lost. `uptime` showed a start at 23:09:33. The clone stood at `1de032aa8`, which was also `main`, on the branch that the session was created from. The toolchain, the backup's worktree and the scratchpad were gone. The coordinator said so at once (28aa3330-9f8e) and followed `container-loss.md` of the `cloud-container` skill:

- It fetched `main` and the backup branch, which took five minutes and overran the call's limit of two.
- It ran `explorations/experiment/setup.sh`, which took 3 min 40 s (38d626f8-dca6).
- The setup's first backup pass wrote the session's shortened transcript over the full one (`5fea714b`). The skill warned of this. The coordinator restored the full one from the commit before, under an "until 23:09" name (`d3db6f2b`).
- It relaunched the planner at 23:21 and reported (e5d12e1c-821d, boot note `c0caaf48`).

So twelve minutes passed from the loss to the relaunch. What was lost for good was the planner's work and the scratchpad: the pages' sources, the usage script, the skill writer's task files and the evidence files of the checker crash (row 929 keeps a summary). A worker had to fetch the words of drafts 32 and 33 back from the published page, because the curator approved them minutes later (83d10783-b89a).

**The curator's question.** At 23:26 the curator asked: "Can't you recover the planner's work from transcripts?" (55dd6a4e-58cb). The coordinator looked, and the answer was no (22d439ef-93c8). The backup takes a snapshot only when a turn of the coordinator's ends. The last was at 16:55, when the planner had made 44 calls, all of them reading. With no turn after that, nothing more was saved. The coordinator named two remedies: the new planner commits as it goes (a line in its brief), and a check-in every 45 minutes ends a turn and so makes a snapshot.

Nobody asked one thing. The second planner needed 55 minutes for the same task. The first had six hours and never reported, so it had probably stopped long before 23:09. A check-in would have shown that by about 17:40. This is my inference; no source says when it stopped.

**The planning.** The curator compacted the session at 23:46 while the planner ran on. It made ten commits between 23:55 and 00:16, and gave back seven rungs that would bring the glue bindings from 102 to 52, with two questions for the curator (report of a6b6b03e83a937748). At 00:13 the curator gave a standing go: with no answer 30 minutes after an ask, the default that Fable recommends holds and the batch is launched (e36721f5-7a1a). The Fable review and the generator followed.

- **Q2, the shape of the compiled array store,** was put at 00:42 with option (i), a cell per element, recommended (440ee91e-11e1). At 01:08 the curator stopped the clock: "Delay the automatic timed decision" (fb29a259-e515). By then the 30 minutes had nearly run out, and the coordinator had begun to write the defaults into the record and had to undo it.
- At 02:03 the curator rejected the ground of the recommendation. It treated unboxed storage as a matter of microGPT's `RR64` alone, while "all arrays must have the most efficient and performant implementation possible" (a35e2619-2b6b). The coordinator traced the narrowing to the record's own wording in P-84 and P-85, which the planner, the review and the ask had each repeated (f3d9900f-44ea). Both entries were widened (`bd1174a2`).
- The curator took (ii), the transaction that tracks an array and an index (bf3992a2-ee85), and asked whether the plan had to be redone. It had not, because the planner had built and measured both shapes (52c8cfc6-c3b7).
- **Q3** was option 1 (3991c492-06ce).

**What came of it.** Batch 28 was launched at about 02:32 and landed at 08:46 with all seven rungs and 52 glue bindings left (c1307d16-938f). The loss cost the evening, about six hours, and no decision. The `cloud-container` skill was not changed at the time. On 23 December the backup itself was made to keep the full transcript of a rebuilt session (`49f08f12f1`), so that step is no longer done by hand.

**What I would tell a colleague.** Give a long worker the order to commit as it goes, and to push if it may, since a commit that is not pushed dies with the disk as well. Arm a check-in whenever a worker runs and you have nothing else to do: it shows a dead worker, and it is the only thing that makes the backup save the worker's transcript.

## The account held against the days

The weightiest point stands first. The page above is left as I wrote it before I opened the account; what I checked afterwards stands here.

**1. The account misses the real cause: the session was left idle, against a rule that already stood.** On 7 November the skill's `stops.md` said that the process "also ends when the session goes idle, after a few minutes to a few hours. It runs continuously only while the curator or a check-in keeps it busy". `delegating.md` told the coordinator to arm check-ins 45 minutes apart when a long run starts. The coordinator launched the planner at 16:51, ended its last turn at 16:55 and armed none. The account says only that the coordinator "was waiting for the planner", as if that were the normal state, and brings in the check-in as a new remedy whose use is the snapshot. A reader learns that check-ins save transcripts. They don't learn that check-ins keep the session, and with it the worker, alive, nor that a known rule was passed over. No source says outright that idleness ended the container, so the account should give it as likely.

**2. "Six hours of a planner's work" in the title is not shown, and probably wrong.** Six hours is the time from 16:55 to 23:09. The backup proves 3 minutes 15 seconds of work, 44 calls that only read. The same task took the second planner 55 minutes, and the planners of batches 26 and 27 took 100 and 44 minutes. A planner that had worked on would have reported by about 18:30 at the latest, and no report came. So it most likely stopped early in the evening. What was lost for certain is the evening, not six hours of work. The title is what a searcher reads first, so the error is costly. The coordinator's own message (22d439ef-93c8) leaves the matter open, and the account closed it.

**3. The numbers under `worked` are wrong.** The account says that the second planner made its first commit 43 minutes after its launch and three more within the next ten, and that the coordinator's push carried "all four". The first commit was `dadbcc515e` at 23:55:16, 34 minutes after the launch at 23:21:13. It held the probes and their measurements, the dearest part of the work. By the coordinator's push at 00:14 there were eight commits: `dadbcc515e`, `f0b8990420`, `6c47645fde`, `6c604e7f98`, `0069c9bfce`, `6ff9e0c191`, `71a89e8030` and `11a579a104`. The list under `commits` leaves out four of them and calls `6c47645fde` the first. With the right numbers the point becomes sharper: the probes lay unpushed for 19 minutes, and a loss in that time would have taken them.

**4. Both items under `open` have been settled, and a reader months later would take them for open.**

- The backup keeps the full transcript of a rebuilt session by itself since 23 December (`ff6f255a41` on the backup's branch, `49f08f12f1` in the skill).
- Whoever commits pushes at once since 28 December (`9507654c8f`), and `delegating.md` now says that no brief says "do not push".

The account is true for its days ("in these days, as far as is seen"). But its `done` part describes a brief that forbids the push, which is now against the rules, and nothing says so. The next writer should name what settled each item, or drop the item.

**5. The planning of climb batch 28 is told in none of it.** My task names it as half of the topic. The account names the batch and its record and stops at 00:14. It lacks the standing go of 00:13 and the clock on Q2 that the curator stopped at 01:08. It lacks the curator's objection to a recommendation that rested on microGPT alone, the widening of P-84 and P-85, the choice of (ii), and the launch and landing. For somebody who was there, that night was mostly about Q2. If another account tells it, this one needs only a line that points there. I did not look, since my brief closes the other accounts to me. If none does, it is the larger lesson of these days: an ask carried a narrowing from the record through the planner and the review to the curator, and nobody weighed it against the reason of the decision.

**6. Smaller faults.**

- "The short transcript of the new session" is wrong. It was the same session, which went on from a shortened copy of its own transcript.
- "The coordinator saw it" hides that the skill already described this trap and its cure. The coordinator had read that page nine minutes before.
- "The planner had left the commit for the end" is not known. In what was saved, it had nothing to commit yet. The coordinator told the curator that the first brief ordered a commit "only at the end". The brief does not say that, and here the account is more exact than the coordinator.
- "The evidence of a test" is the evidence files of the checker's crash, row 929. With the row's number a reader could look it up.

**What the account has better than my page.** It sees that the remedy had a gap: the second brief still said "do not push", so each commit stayed on the disk until the coordinator's next push. I mentioned this only in my last paragraph. Its sentence "The longer a single worker runs undisturbed, the older the backup of its work is" is the best in either text. It is also short, and it can be read without knowing the project.

**Would somebody who was there find the days again?** The loss, yes: the hour, the curator's question, the answer and the relaunch are there and in order. The rest of the night, no.

**What would somebody with the like work do differently because of it?** They would tell a worker to commit as it goes, would not count on the transcripts to bring back a worker's work, and would look after the full transcript following a rebuild, which is no longer needed. They would not learn that a session without check-ins goes idle and takes its workers with it, and that is what would have saved the evening.

**Grade: 3.** The mechanism of the backup is right and useful. The cause is incomplete, the title claims too much, one part has wrong numbers, and the open items are out of date.

**What in the way it is built brought this about.**

- The account rests on five of the coordinator's messages and one question of the curator's (`from`). The coordinator did not say there that it had armed no check-in, and the account does not either. The skill's text of that day, the backup's log and the planner's run times were not set beside the messages.
- The part `why` asks for the cause of the loss of the work, and the account answers with the cause of the missing backup.
- The part `open` has no place for what settled a matter later, so an account written from its own days alone goes stale there.
- The commits were picked by hand. A list from `git log` between the launch and the push would have shown all eight.
