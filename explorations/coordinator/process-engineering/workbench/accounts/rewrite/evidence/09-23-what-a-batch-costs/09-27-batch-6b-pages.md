# Batch 6b on 27 September: the days, then the account

## The days

All times are UTC. Batch 6b was one rung, O, cut from the tree that batch 6 had landed. The curator had approved it the night before (6bb5afd7). It makes the interpreter raise `IntegerOverflow` in 18 fixed-width arithmetic natives, where it had wrapped silently (row 379). It was launched at 08:42 as run `wf_08949b8a-a21`.

**What the rung spent its time on.** The curator asked about it four times: at 09:54 (e8320ded, answered in 25266c30), at 10:55 (06818bec), at 10:57 (0eb568e3) and at 12:09 (b5034581, "It's taking ages"). The edit was committed by 09:30, 48 minutes in. The worker ran until 11:14, 152 minutes in all, and for about 132 of these a pass over tests or demos was running (`passes.txt` in the rung's `probes/`, commit `66c5fc7c8`):

- Three passes over the 413 interpreter tests, to compare what each prints: the unchanged tree, the edit, the unchanged tree again. They took 11, 11 and 17 minutes.
- Two logging passes, before and after the edit, in which each native reports where it meets an overflow. They took 16 and 28 minutes for the tests, and 8 and 17 for the demos.
- 17 demos once more, 23 minutes. Under a load of about 15 they had hit their limit of 120 seconds. The load came from two other heavy jobs that the coordinator had started at 09:55 on the same 4 CPUs (19cce1a0).

The batch's record prescribed these passes, copied from batch 5 and before that batch 4. The second unchanged pass finds the tests whose output varies by itself, 17 of them. Result: no test's output changed.

**The passes did not find what mattered.** The skeptic (11:14 to 11:50) wrote its own programs at the integer bounds and found three library range bodies that relied on wrapping. The record had said that there were none. The judge ruled a repair of the record, with four tests marked as expected failures.

**The restart.** At 12:09:17, four minutes into the repair, the platform restarted the session's process. The machine and the disk were untouched. The reloaded context jumped from 421K to 802K tokens and was compacted by itself at 12:11. The coordinator did not boot. It took the event for a container restart, followed the record's rule "relaunched, never resumed", and launched the batch from its start at 12:12 (4a8cc544). It told the curator that it had relaunched "from where they were" and that nothing was lost (c8c363e3). The curator saw that the implementing worker was running again and objected (7a41d61a: "it was already in after the skeptic and judge so why didn't you just restart it from there"). The coordinator then read the run's journal, stopped the relaunch, and called the old run again with the same script, the same arguments and `resumeFromRunId`. Worker, skeptic and judge came from the journal; the repair began again at 12:18 and found its predecessor's files in the worktree. Lost: about four minutes of repair and nine until it ran again (114a83f5, ce9db3a6).

**Why the rule was there.** The curator asked for its history (c36dde48). True was only that a run cannot be resumed from another session (container loss of 17 September). After a machine restart on 18 September no worker had finished, so there was nothing to resume, and the record made "never" of it. The curator had asked "Why not?" that same night and got the right answer in the chat, but the record kept the wrong line. The tool's launch message prints the resume call each time (13d22a0f, 9217e3f9; `resume-rule-archaeology.md`). FACTS was corrected at 12:19 (`ce846a5cb`), three other places after the landing (`3ae7c4d84`). On the curator's yes (6be42ee4) a hook now orders the boot after each compaction.

**The end.** After the repair came the second skeptic, the gather, the gate with the review, a second repair, a second review and a second gate. 6b landed at 14:38 (`66c5fc7c8`), gate green, the three range bodies listed for the curator (62d9c07f; row 450. The chat said rows 450-453, but 451 to 453 are other defects of ranges that the skeptic found beside them). From launch to landing: six hours, of which the rung's worker took two and a half.

**What stayed open.** The curator had asked "Why the fuck are we running the same code in interpreter three times?" The coordinator explained the reason, and offered to run the two unchanged passes once per base and share them (ce9db3a6). The offer stood last in a long message about the restart. No answer came, nobody raised it again that day, and batch 7 was launched that evening with the three passes in its record. The curator came back to it on 29 September.

**What the chat had wrong.** It said that each test ran three times "then once more with a logging pass" (c8c363e3): there were two logging passes. It said that the passes took "about 70 of the rung's 150 minutes" (ce9db3a6): by the timed record it was about 132 with the logging and the demos, and 39 for the three comparison passes alone. At 10:58 it said that the worker was on the three passes "now" (c6b3424d): these had ended at 09:58, and it was rerunning demos.

## The account against the days

Two files tell these days. "Resume" is `09-27-run-resumed-not-relaunched.yaml`. "Corpus" is `09-27-corpus-run-three-times.yaml`, of which only the part on 27 September counts here; the rest is of 29 and 30 September. The page above was saved before I opened them. Afterwards I changed one time and one statement about ledger rows in it, both from the sources.

**What they lack, the weightiest first**

1. **The rung itself is told in neither.** Corpus says "one small rung took hours" and names neither rung O nor batch 6b. Resume names batch 6b and not what it was for. Neither says that the rung made the interpreter raise `IntegerOverflow`, that its edit was committed after 48 minutes of 152, what filled the rest, or that the batch landed at 14:38. The curator asked about exactly this four times that day. Somebody who looks for "why did rung O take so long" finds no answer.
2. **What found the real problem is missing.** The comparison and the logging passes showed nothing changed and no library body relying on wrapping. The skeptic's own small programs at the integer bounds then found three such bodies in about half an hour. This is the best single case for what Corpus wants to teach, that a test of the value at the edge is worth more than comparing everything that is printed, and Corpus does not have it.
3. **The other costs of the rung are missing.** Beside the three comparison passes (39 minutes) there were two logging passes over tests and demos (69 minutes) and a repeat of 17 demos (23 minutes). The repeat was needed because the coordinator had started two other heavy jobs on the same 4 CPUs, so that demos hit their time limit. A reader of Corpus takes the three runs for the whole cause. The lesson that a time limit measured under load means nothing, and that side jobs slow the batch, is lost.
4. **How the coordinator came to the wrong step is told only by half.** Resume blames the false rule, which is right. It leaves out that the restart had blown the context up from 421K to 802K tokens, that this set off a compaction at 12:11, and that the coordinator acted from the summary without a boot. A boot would not have helped by itself, since FACTS held the false rule. But the curator raised both that day (b76bfde7), and the hook that orders a boot after each compaction came of it. Another account may tell this; these two do not point to one.
5. **The wrong report to the curator is missing.** The coordinator wrote that it had relaunched "from where they were" and that nothing was lost, while the implementing worker had started from the beginning. The curator found out only by looking. Whoever resumes a run next should check which agent has started before reporting.

**What they have wrong, or say so that it misleads**

- Resume says: "The tool finds a stored result by the agent's prompt, so an agent whose prompt has changed runs anew." The coordinator's answer of 18 September (d2ca515a) already said more: everything after the first call without a stored result runs anew too. The very next evening two resumes ran finished stages again, because the calls came in another order and the base was not written as at the launch (f4e72390, ddb8c8f3). The `coordinator` skill has it right today (`references/delegating.md`: "and so do all after it"). A reader who trusts the account alone repeats that failure.
- Corpus says "25 to 75 minutes a run" and "18 tests" as if for all rungs. Rung O's comparison passes took 11, 11 and 17 minutes, and it had 17 unstable tests.
- Corpus puts the offer of the 27th beside those of the 29th and goes on: "The curator asked instead what a run before the change is for at all." On the 27th there was no answer. The offer stood last in a long message about the restart, nobody raised it again that day, and batch 7 was launched that evening with the three passes in its record. That a question buried so is lost, and costs two more days of runs, is not told.

**What is not of these days**

In Corpus nearly all of it: the prompt cache, the price in tokens, the new practice, batch 7b. That is right for the topic of Corpus, but of 27 September it leaves two sentences. In Resume nothing is out of place.

**What they have better than my page**

- Resume tells the origin of the false rule step by step, with the study of 26 September that took it as given, and says where the journal lies and what a line in it means. I checked its times and commits against the sources, and they hold.
- Resume gives the rule for deciding in two sentences: the session lives and the journal holds a finished agent, then resume; else launch anew. That is what a coordinator needs at that moment.
- Corpus knows why there were three passes at all: a planner had made a standing order out of two single counts that the curator had agreed to. My page says only that they were copied.

**Would somebody who was there find the days again?** The quarrel about the relaunch, yes, at once. The rung, no: the hours of waiting, the repeated question what it was doing, the skeptic's find, the doubled context and the landing are not there.

**What would somebody with the like work before them do differently?** After a restart they would read the journal and resume instead of launching anew, and they would distrust a "never" in the record that rests on one case. That is worth a lot. They could still fail at the resume itself, for want of the rule on order and arguments. From Corpus they would not compare outputs in every rung. They would not learn to write tests at the bounds first, to keep heavy side jobs away from a batch, or to put a question to the curator where it is seen.

**Grade: 3.** Resume alone would be a 4. It needs the sentence on stored results corrected and two or three sentences on the compaction and the wrong report. The part of Corpus on 27 September is a 2.

**What in the way they are built brought this about.** Each file was made for a lesson, and the days were cut along the lessons. The rung belonged to neither, so it fell between them. Corpus was written from the end, from the study of 29 September, and took its numbers from there; the 27th became the first mention of a topic. Resume is built on wrong, why and done of one mistake, so whatever else went on in that hour had no field to stand in. A few sentences at the start of Resume would mend most of it: what batch 6b was, how far it had come after three and a half hours and on what, and when it landed.
