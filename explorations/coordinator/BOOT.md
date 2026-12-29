<!-- The boot note: what is in flight, for the coordinating session after a compaction, a clear, a stop or a lost container; what waits on the curator; and what the session is to do next. Written whole by the coordinator at 02:28 UTC on 2026-12-26 and brought up to date at 08:37, for the compaction that the curator asked for at 08:29. -->

# Boot note

**State at 08:37 UTC on 2026-12-26** (one hour later his time). Two scratchpads are in use: `<old>` is `/tmp/claude-0/s/942566632896/scratchpad`, `<new>` is `/tmp/claude-0/s/118795807115/scratchpad`. The log of the night, line by line: `<old>/batch46/checkins.txt`.

## 0. How we work

**The clones go on.** His words at 22:30 UTC on 25 December: "triple underline that this practice continues in this diligent form after compaction". Each ask of his that needs a look goes to a clone before my first look: `subagent_type: "fork"`, "You are a clone. Finish the ask and inform the main coordinator.", and its own question in a few words when several run or when his last message alone does not say it. I look myself where one short command is the answer. What comes back goes to him in plain words, the answer first.

**When he scrolls back, hold.** Four reports in twelve minutes, two of them with "is that the question you'd ask next?", ended at 23:12 UTC in "I'm asking no more questions because I'm distraught."

## 1. What runs over the compaction

**29 December, about 10:35 UTC: the second round of the ledger study's pilot runs,** `wf_e14d584d-fd4`: 40 new rows, each by Sonnet 5.6 and by Opus, about 1.3M tokens. Arguments: `<old>/ledger-study/round2/args.json`; script and brief under `process-engineering/ledger-origins-2026-12-28/tools/` stay as they are until it ends. The first round: `evidence/pilot-of-the-judges.md` there. Sonnet judges the whole run if at most 4 of the 40 are wrong, else Opus. When it ends: read each row on which the two differ against the code, tell him who was right, choose the model, mend the brief. Then the full study has his go (`6b3814f2-8a2c`): every open row and a random sample of the closed ones. What it is for: whether our process is too loose, and where he has to constrain it, so that there are fewer bugs before the optimization work. The rest of this note is of 26 December.

Climb batch 46 and its record landing are through (`a390230655`, `8411f7cbce`; the review: `reviews/batch-46-review.md`). The next batch is not planned; it waits for his go. Nothing runs.

- **Committing and pushing:** done on 28 December, at his word of about 09:50 UTC: "Do you need my permission to undo your wrong interpretation and do as I told you the first time?" Whoever makes a thing commits it by its files' names and pushes it at once. The main tree is closed only from a gather's start to its push, and no push is held. The skills, the batch's roles, the manual and the script say so. The study: `process-engineering/commit-and-push-2026-12-26/REPORT.md`.
- **The inventory** is built (`ed3430569a`): `.claude/skills/coordinator/scripts/inventory/`, step 11 of the boot, a paragraph of the skill. It fires after a compaction and at his first message after three hours. If no list comes, run `inventory.py --log` there. **What a message of mine names as a trouble has its home before the message goes out, and the message names it.**
- **Fable has checked the later changes** (`<old>/fable3/REPORT-check-3.md`): they do what he ordered, and the one thing to mend is mended (`30a91456d7`, `6af0803ae6`; the published page of the changes gets it at its next update): a promoted `XXX` test that fails in the gate's step 7 becomes a red line for the judge, by his word of 23 December.

**His word on what is public,** 26 December, about 08:37 UTC: "Please file the reports. This project is agentic coding research done fully in public. All session transcripts are backed up on my public git." So a report that quotes him goes into the evidence of its study like any other, and waits for no yes. The night's four are filed (evidence 20 to 23 of the question walkthrough). The earlier studies that lie in `<old>/studies/` for the old reason follow (`HELD.md`, 2026-12-26).

## 2. The night's order, and what became of it

**His order,** 23:33 UTC on 25 December: I apply the corrective measures by myself, with Fable as insurance, "always go from the workbench using annotations and get what I really wanted. [...] Why did I design it the way I designed it? Try to fix whatever is broken so that it is as I wanted it to have it. And then in the morning, I'll see where we go from there." And a new case study of the session, with the lenses that would catch such errors. His complaint: "You have serious instruction following issues."

**Made:** `<new>/overnight/`: `what-he-ordered.md` (a clone, from the marked orders), `fable/REPORT-fable.md` (Fable, blind), `DECISIONS.md`, `case-study/REPORT.md`, `case-study/how-he-asks-update.md`, `case-study/carried-today.md`, `for-his-yes.md`. The reports are evidence 20 to 23 of the question walkthrough.

**On `main`** (`3d82b9173c`, `f65be402a1`; Fable on the first: "Yes, as it stands"):
1. The clarity workflow takes the batch's own new and much reworded facts, after the push and before the record landing (`unpassed.py --batch`), and those from beside the batches after it (`--beside`).
2. The planner has a role file, `batch-roles/planner.md`, that begins with the load of the record. The false sentence "The planner knows the whole field" is gone.
3. The worker hands in what it found out, and the record's writer judges what the record needs.
4. No line numbers in facts: a moved one gives way to the method's name.
5. The skeptic judges the change from its code first (his word of 18 November). Losses are not declared beforehand (23 December).
6. A commit that mends our process has a line `Remedy-test:`, and the post-batch review looks at each.

**The first use of 1** (`661ef5f6a3`, `ead13210a2`): 14 of batch 46's 26 own entries would have misled a reader. 200K tokens an entry, 5.9M in all, and the entries grew by 21 %. The 16 facts of the evening are in too (`680e900510`).

**Its test at the landing:** of the 29 facts that the clarity workflow had just corrected, the landing changed five, three because of the review's news and two by a merge.

**The case study:** 52 of his 80 messages set me right. An order gets lost in the talk (my question in place of his, a yes asked for twice, something added) and, costlier, on its way into the text that the work runs by. None of our lenses sees the second kind, since all look at the talk. The new one holds an instruction text against his marked orders (`case-study/tools/orders.py`, `judge.py`): blind, it named 5 of 8 known breaks; of 26 finds in today's texts 7 hold, 2 in part.

**Told him in the morning message of 26 December, about 04:45 UTC:** what was broken, what is mended, what waits; and two corrections: (a) at about 23:07 UTC I told him that the boot runs exactly as he describes. What is read whole is right, the order is not: the script had mixed whole facts and openings, section by section, since 5 December. Mended on 26 December by his own words: `--grounds`, then POSITIONS, then `--openings` (`ae7138bb2c`). (b) At 22:25 UTC I called the rule on pushing during a gather "dragged in from other projects". It stands in my skill and follows his own word of 7 November.

**What waits for his yes, and the questions for him, one at a time:** `HELD.md`, 2026-12-26.

## 3. The talk on the project's memory

The walkthrough holds each question with its answer: `process-engineering/question-walkthrough-2026-12-25/WALKTHROUGH.md`, evidence 01 to 23. The whole talk of 25 December, 15:35 to 22:52 UTC, 39K tokens: `<new>/prev-talk/part1.txt` to `part5.txt`; he had it loaded at 23:28 UTC, so that I don't work from a summary. Since then known: of forty faults one or two would have been prevented by a fact that the worker did not get. That count says nothing about decisions and plans, for which he wants the facts.

## 4. What is left, not urgent

- **17 older facts** that came in beside the batches and had no clarity pass (`unpassed.py --beside`; about 3.4M tokens, 1.4 % of a week). Four more on its list are tonight's own (F-444, F-646, F-676, F-677): the script does not know the note under which they were applied.
- **The orientation part,** 24.2K characters against his 8 to 12K (30 November): its consolidate mode.
- **For the next planning,** by the review: first the wrong answers without a word (R-1831, R-1853, R-1843, R-773), then the four places that decide twice what unboxing has to go through. PLAN names the rows that need a gated `XXX` test.
- **Pages:** Arrays (a line in PLAN), and both skills old against new.
- **For the writer of the skills:** `consolidation.md` on the facts that a run leaves out.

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

## Owed by the coordinator, older

The orientation part, 24.2K characters against 12K. `wip/study-scripts` (`4549c7f066`) and `wip/context-trial` to `main`. The rewritten skills' test, rounds 2 and 3. The skeptic's guard against new places that decide a value's representation. The sources check on the pattern parameters. 114 ledger rows that hold good news. The pages of both skills brought in line with the text of 25 December, 15:00 UTC (`de7cd60b99`). `workbench.py --named Q-N` looks for settled items in `review-queue.md`, and they are in `review-queue-history.md`. An effort in the `OPUS` line of the landing's and the orientation's scripts, which take over a lowered session.

## Session

- Model Opus 5.6 at `xhigh`. The machine started at 15:23 UTC on 12-25; the process stopped at 03:53 UTC on 12-26, and stops again at about 16:50. The week: 25 % used at 04:19 UTC on 12-26 by `workbench.py --week`; it ends on 1 January at 10:00 UTC, and the double limits on 4 January.
- Push, in a Bash call of its own: `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`. Footer: `Co-Authored-By: Claude <noreply@anthropic.com>` and the session line, no model name.
- The probe session (`session_01DVPMEiwBWTwQy19cfnL7dd`) lies dormant: its ten pieces have landed.
- Pages: both skills old against new, https://claude.ai/artifact/RxLsTaXcB4PEvBTHFfbWrR and https://claude.ai/artifact/1aRCwcFuXZhycC4cB2F4GL ; how he asks, https://claude.ai/artifact/ESHYAEYp3Zp9yQmmtHbL4m ; where agreements slip, https://claude.ai/artifact/RvjyKCciX3sGyuEKVt1s7W ; mistakes that come back, https://claude.ai/artifact/Rs555e6VKVQ5cxtWiW9inN ; skill drafts, https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr ; `fortress-repo` changes, https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P ; revival, https://claude.ai/artifact/8Gg1f2ZRXg462qmhcwx1T5 ; the checker, https://claude.ai/artifact/SrDZcecKRy7KbCaQiQCRUm .
- **Everything in this project is public.** It is agentic coding research done fully in public: the repository, the record, the reports, and all session transcripts with every word of both, his swearing included.
- A headless session or a side worker runs no whole suite.
- Worktrees that go only at his word: `fortress-cacheprobe`, `fortress-checkerprobe`, `fortress-sizeprobe`, `fortress-wordprobe`; also left alone: `fortress-geq`, `fortress-harvest`.
