<!-- The boot note: what is in flight, for the coordinating session after a compaction, a clear, a stop or a lost container; what waits on the curator; and what the session is to do next. Written whole by the coordinator between 22:37 and 22:50 UTC on 2026-12-25, for the compaction that the curator proposed at 22:30. -->

# Boot note

**State at 22:50 UTC on 2026-12-25** (one hour later his time). `<scratchpad>` is still `/tmp/claude-0/s/942566632896/scratchpad`, since every file that this note names lies there. The log, line by line: `<scratchpad>/batch46/checkins.txt`.

## 0. How we work now: his order for after the compaction

**The clones go on, in the same diligent form. He asked for this to be underlined three times.** His words at 22:30 UTC: "triple underline that this practice continues in this diligent form after compaction"; he calls the long run without a compaction a success of it. In practice:

- **Each of his asks that needs a look goes to a clone before my first look:** `subagent_type: "fork"`, the prompt "You are a clone. Finish the ask and inform the main coordinator." I add its own question in a few words when several run, or when his last message alone does not say it. During a gather, a gate or a landing I add "commit nothing".
- **I look myself only** where one short command is the answer, or where I check the one claim that a change of mine rests on. When I dug on my own once, it cost 27K; the clone's report on the same question took 1.6K.
- **Its report goes to him in my words:** plain, the answer first, few numbers, each with what it says. No name of my own that he does not know. When he asks what a sentence meant, it was mine that was unclear.
- **A clone also sets the check-ins of a batch** (tried, works), lands what is finished, and files reports.
- The numbers of this run against earlier ones: from the /clear of 15:35 to 22:33 UTC, 65 messages of his and 31 clones. The context grew by 4.2K for each message of his, against 11.1K by the median in the 19 contexts since the clone rule of 22 December, and 15.9K in the ten before it. The clones read and wrote about 1.9M tokens, and about 30K of that came back. Script: `/tmp/claude-0/s/118795807115/scratchpad/run-count/runs.py`. What it does not show: whether the answers were better.

**The questions go on in his way:** one question at a time, and the answer gives the next. Before a verdict I ask what I would need to know to judge the answer. I do not go down a list, and I do not take his examples for the list. I start from what set him off, not from the number beside it.

## 1. Climb batch 46 runs

- **Launched at 15:43 UTC on 2026-12-25,** on his words of 13:45 ("Yes, launch batch 46.") and 14:50 ("Then you'll launch batch. It still has a go."). Run ID `wf_8fd67083-521`, task `w3tvf2az9`, `args` `{"base": "ad3f58c981ff0788c7bb004e361166e5c62dc1c6", "baseBuild": "/home/user/fortress-base46"}`. Transcripts under session `990e00dc-ebe1-4a41-be15-8dc3e221c6e9`. The script is the launch commit's, `6eebadc6ba`. Only this session can resume it.
- **Estimate:** 10 to 13 hours, so an end between 01:45 and 04:45 UTC on 12-26; 12 to 13M tokens written, not quite 5 % of a week.
- **Check-ins** every 45 minutes from 16:29 UTC on, and one after the platform's next stop of the process, about 04:21 UTC on 12-26; their IDs in the check-in file. Each: `explorations/coordinator/tools/run-status.sh wf_8fd67083-521`. A resume, and what to do if a piece is refused: `explorations/compile-ladder/plan-46/LAUNCH.md`.
- **The gather began at 22:16 UTC.** At 22:22 a clone pushed a text commit of ours in between, and the nine code commits with it. His word: "Why should push be a problem? We are pushing all the time." So no lock, and no alarm for it. The agents know by `tmp/to-the-agents.txt`, which goes after the landing.
- **Until the landing** nobody edits the `fortress-repo` skill, and nothing else that changes code goes on `main`. From the gather on, nothing is written in the main tree: what comes up goes into the check-in file (`references/batch.md`, "While it runs"). A fault in one piece holds up those above it; only F (published facts) and C (what is wanted of an expression) can drop out alone. If more than half would stay out, the run stops before the gather.
- **After the landing:** `references/batch.md`, "The landing"; `CLIMB-BATCH-46.md`, "After the landing". **The test of the remedy of 21:41 UTC (`a5a2c8e23f`), told to him:** the record writer now takes a draft for FACTS only where a later worker or planner would do wrong without it, and moves an entry into its history when its row closes and nothing in it is needed. Count in `RECORD.md` how many drafts stayed out and how many entries left, beside climb batch 45's 15 taken and one refused, and tell him the result, also if it failed. The post-batch review also answers the six questions on the rewritten worker skill: `process-engineering/skill-principles/MEASURES.md`.

## 2. The talk to go on with: the project's memory

**The walkthrough holds every question with its answer and evidence:** `explorations/coordinator/process-engineering/question-walkthrough-2026-12-25/WALKTHROUGH.md`. Read it whole before going on with him. What we learned, in short:

1. **FACTS grows where facts come in, not at the landing.** Each piece of work was asked for "the FACTS entry that the change earns", my wording since 17 September. Of 288 pieces of work, none handed in nothing. Mended at 21:41 UTC in `batch-roles/rung.md` and `record.md` (`a5a2c8e23f`).
2. **A fact had no end.** A gap is closed into its history, a fact never was when a repair left nothing in it that anybody needs. Now the batch's record writer asks this when a row closes. My choice, told to him, not confirmed by him.
3. **The bold sentences are for the coordinator, the body is for the worker, who gets it by ID in the briefing.** A fact given in a briefing is read whole, and 77 % of these are named later in the work.
4. **The briefings lost their facts on 8 October,** when I had the batch workflow redesigned: the planner's list named none any more. Mended at 21:03 (`4cf165b7bc`).
5. **The planner took over my job without my practice.** It gets the procedure and not the record. Not mended yet: the skill writer's first task (below).
6. **The clarity workflow existed, and I had forgotten it:** the duty and the tool stood in the skill, never together and without a moment. Mended: `batch.md`, "The landing", step 6. It makes facts true and evergreen, not shorter: 45 facts, 69.5K characters before, 68.4K after.
7. **Repaired traps do leave the worker skill,** 139 of 139, since that rule is written down and checked at each landing.
8. **My start grew by 55K tokens since 5 December,** mostly through the decisions and the facts under them. Of the 70 facts read whole, 29 are a ground of a decision and 36 only say how it was built. His rule of 5 December was: "Only the subset where the positions are grounded, it gets read in full." About 31K tokens at each start hang on that. **I told him that I want to take this up with him next.**
9. **What runs through all of it:** I promise a remedy and do not look at the result. The test that I owe him: how many drafts climb batch 46's record writer kept out, and how many entries left, beside climb batch 45's 15 taken and one refused.

**The clarity workflow on 16 more facts is done, judged and not applied** (`tmp/read-whole-facts/{step,classes,calls}/`, 22:43 UTC). It was a test of the landing, in his words: "if it changes them, then it will uncover a gap in the one that is running in the post landing record update. So there would be a genuine finding, and we would have to fix it." It has found false and outdated statements, not only line numbers. A fresh worker, no clone, looks since 22:43 at which of them the landing should have caught and why it did not: `<scratchpad>/landing-gap/what-the-landing-leaves.md`. Its answer goes to him, then the landing's briefs are mended. The 16 land after the batch's push, before the record landing; F-502, F-519 and F-589 are written for the code of batch 46.

**Two agents run over the compaction, and their reports come to me:**
- the fresh worker `ad59748d995fc456e` on the landing's gap (above);
- the clone `a006e18d65c8e5495` on his question of 22:43 UTC, whether the facts are needed at all, since the work went on without them on the lists: "is everything still functioning because of a miracle, or is it really proof that the facts are not needed, or we would be working so much better if the facts were in the whole time?" It draws forty faults at random from rungs since 8 October that had no finished patch, over many batches (his correction: one batch is too few, and it has to be regular work), and holds each against FACTS as it stood then: did a fact say it, was it in the briefing, did the worker look it up, would it have prevented the fault. If a report does not come, `SendMessage` with the ID wakes the agent.

**After the landing of batch 46, in this order beside `batch.md`'s steps:** the leftovers of the 46 facts (`process-engineering/side-loaded-facts-2026-12-25/README.md`); the test of point 9; then the skill writer: (a) `batch.md`, "Planning it", "The planner knows the whole field" is false: the planner loads the record as I do at my start, bold sentences, the facts under the decisions, the decisions whole, about 140K tokens, and briefs by ID; (b) in `fortress-repo`, `records.md` asks for "the commit and the machine" with a measurement, which brings machine data into facts; (c) `stops.md`: a clone arms the check-ins; (d) the three small corrections in the README named above.

**What waits for his word:**
- **The facts under his decisions** (point 8): are only the grounds read whole? Told at 21:54 UTC, not taken up yet.
- **Facts about the JVM alone:** do they belong in FACTS? (17:05 UTC; review-queue item 724.)
- **One sentence for the skill,** his yes to its words: "A process whose form he has approved, and that has not changed since, needs no new pilot, however many entries it takes. He hears what it is for and what it costs." (21:27 UTC.) By my reading he meant this with "just run it".
- Choices of mine that he can turn round: the clarity workflow runs after each record landing without a go, and the next batch does not wait for it (21:27); the batch's record writer judges when a fact has done its work (21:40); the planner loads the record as I do (22:24).
- **He scrolls back now to what he has not read.** The list with times went to him at about 22:37 UTC. When he quotes one of these messages, it is taken up.

## With him, one at a time, not pressed

- **Both skills are mended, and he took the new words** (`b4a64dc1b4`, `de7cd60b99`; about 15:11 UTC: "I like those. Also what you wrote down. […] I would prefer that correction than the reversion that I was talking about."). The clauses and exemptions of 25 December are struck, a few principles beside them are put more sharply, and corrected facts stay. What reads differently and what was struck: `<scratchpad>/skill-1225/principles.md`.
  - Fable may judge a sharpened principle, and its words are never taken over: "That I'd allow, if its words aren't applied verbatim. But I'd need the page update to check that." So the next time an Opus writer words it, and he sees it on the skill's page before it lands.
  - What he hopes for from the skills and their pages, in his words: "for me to learn how to work in Fortress repo myself. An orientation for agents and humans alike." And from the coordinator's own edits: "to monitor and get a feel for a limited form of recursive self-improvement […] To see for myself what's hype and what's real."
  - The cause of the clauses was my task to the writer ("mostly as a clause or a sentence there"), written about a minute after I had opened `skill-rewrite.md`, whose "What a skill holds" says the opposite. So this is one case for the question of section 2: I had it in front of me and did not use it.
- The four texts in `<scratchpad>/skill-1225/for-his-yes.md` have the same fault and don't go to him as they stand. What he said himself binds me already: **no account of my context names the boot; he hears of a launch once, in the last text; I say whom I sent, and why, if it is no clone.**
- The first hook to build, promised at 10:28: a small reader at each compaction that lists what stands only in the talk (`<scratchpad>/studies/hooks/REPORT.md`). It touches the matter of section 2, so it comes after that.
- What parallel work costs, and why four threads run slower than one, promised at 10:32: `<scratchpad>/studies/agreements/checked.md`, 1.1.
- Whether his reading of the page on both skills old against new settles the older changes 78 to 387 on the page of `fortress-repo` changes. The lenses permanent or not. A large Opus run outside a batch. A held push. Items 703, 705, 722. The benchmark suite, designed with him.
- Agreed today: eight unused pieces of the team's go in a later batch, by a study first (P-210). The checker's own work under a second (P-212; the general form is mine, he did not object).
- What a safety check stopped is not run again, on no model (told him, against his order).

## The hooks

`clone-at-arrival.py` on trial since 10:03 UTC. It gives the clone's prompt again since `e1260eda92`: that sentence and no more. The count is owed after about five contexts and 150 messages (`HELD.md`, 09:35).

## Owed by the coordinator, after batch 46

The orientation part, 24.2K characters against 12K. `wip/study-scripts` (`4549c7f066`) and `wip/context-trial` to `main`. The rewritten skills' test, rounds 2 and 3. The skeptic's guard against new places that decide a value's representation. The sources check on the pattern parameters. 114 ledger rows that hold good news. The pages of both skills brought in line with the text of 25 December, 15:00 UTC (`de7cd60b99`). `workbench.py --named Q-N` looks for settled items in `review-queue.md`, and they are in `review-queue-history.md`. An effort in the `OPUS` line of the landing's and the orientation's scripts, which take over a lowered session.

## Session

- Model Opus 5.6. The machine started at 15:23 UTC; the next stop of the process about 04:21 on 12-26. The week: about 16 % used at 22:33 by `workbench.py --week`, 2.6 points in the last hour, most of it the clarity runs and the readers that mark the talk; it ends on 1 January at 10:00 UTC, and the double limits on 4 January.
- Push, in a Bash call of its own: `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`. Footer: `Co-Authored-By: Claude <noreply@anthropic.com>` and the session line, no model name.
- The probe session (`session_01DVPMEiwBWTwQy19cfnL7dd`) stays on call until its pieces have landed, then it lies dormant.
- Pages: both skills old against new, https://claude.ai/artifact/RxLsTaXcB4PEvBTHFfbWrR and https://claude.ai/artifact/1aRCwcFuXZhycC4cB2F4GL ; how he asks, https://claude.ai/artifact/ESHYAEYp3Zp9yQmmtHbL4m ; where agreements slip, https://claude.ai/artifact/RvjyKCciX3sGyuEKVt1s7W ; mistakes that come back, https://claude.ai/artifact/Rs555e6VKVQ5cxtWiW9inN ; skill drafts, https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr ; `fortress-repo` changes, https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P ; revival, https://claude.ai/artifact/8Gg1f2ZRXg462qmhcwx1T5 ; the checker, https://claude.ai/artifact/SrDZcecKRy7KbCaQiQCRUm .
- This note was written without a commit, at his word, while climb batch 46 has the main tree. Commit it after the batch's push.
- What portrays or quotes him stays in `<scratchpad>` until he has approved it: the studies of how he asks, of the agreements, of the mistakes, of the hooks and the context trial, the marks, the consolidation files. None of it goes into the repository, which is public.
- Until batch 46 has landed, nothing that changes code goes on `main` beside it. A headless session or a side worker runs no whole suite.
- Worktrees that go only at his word: `fortress-cacheprobe`, `fortress-checkerprobe`, `fortress-sizeprobe`, `fortress-wordprobe`; also left alone: `fortress-geq`, `fortress-harvest`.
