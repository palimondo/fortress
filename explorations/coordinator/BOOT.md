<!-- The boot note: what is in flight, for the coordinating session after a compaction, a clear, a stop or a lost container; what waits on the curator; and what the session is to do next. Written whole by the coordinator at 13:19 UTC on 2026-12-29, for the compaction that the curator asked about at that time. The note before it: `git show 4c5be3ed63:explorations/coordinator/BOOT.md`. -->

# Boot note

**State at 13:19 UTC on 2026-12-29** (one hour later his time). `<old>` is the scratchpad `/tmp/claude-0/s/942566632896/scratchpad`, `<new>` is `/tmp/claude-0/s/118795807115/scratchpad`.

## 0. How we work

**The clones go on.** His words at 22:30 UTC on 25 December: "triple underline that this practice continues in this diligent form after compaction". Each ask of his that needs a look goes to a clone before my first look: `subagent_type: "fork"`, "You are a clone. Finish the ask and inform the main coordinator.", and its own question in a few words when several run or when his last message alone does not say it. I look myself where one short command is the answer. What comes back goes to him in plain words, the answer first.

**What he corrected on 28 and 29 December, and what binds me from it:**
- "Do you need my permission to undo your wrong interpretation and do as I told you the first time?" No. What restores his own order starts at once, and he hears of it.
- What a reviewer brings, Fable too, I weigh by the skill's own texts before it goes into anything or to him. I passed on "filing every find makes the ledger grow", and he asked: "What kind of argument is this?" Nothing that makes a count smaller without mending a gap is proposed again.
- "We don't play this blame game. We wrote it, it has a bug in it, it's ours." No excuse, no special case that moves a fault of ours to somebody else.
- "No, if this, then that." Process texts are motivation and process.

## 1. What runs (written at 10:07 UTC on 31 December; the rest of this note is of the 29th, and `HELD.md`, 2026-12-29, has all that came since)

- **The probe session,** `session_01DVPMEiwBWTwQy19cfnL7dd`, woken at 10:00 UTC on 31 December for the four probes of `probes-2026-12-31/README.md`. Its state: `git show origin/probe/session:explorations/coordinator/PROBE-STATUS.md`.
- **The episodes, all 32 stretches in five runs side by side,** without his go: the coordinator took his plan for what comes next (`587f9612-8335`) for a launch, where the first three were to be looked at before the others ("No, I was talking about what to plan next after this"). He has not asked to stop them; script `process-engineering/workbench/accounts/episodes.js`, estimate 45M tokens written, some eleven points of the week. A run resumes with its own arguments:
  - `wf_6a85672b-b41`, launched 16:39 UTC: `{"ids": ["09-19-a-lean-boot", "10-19-the-wrong-model", "11-23-the-record-grew-back"]}`
  - `wf_b0da3bb3-227`: `{"ids": ["08-21-first-rules", "08-30-claims-and-fair-runs", "09-17-the-first-batches", "09-20-decided-without-them", "09-23-what-a-batch-costs", "09-27-maps-nobody-opens", "09-29-true-to-the-spirit"]}`
  - `wf_93ebb3e2-541`: `{"ids": ["10-02-the-leaner-batch", "10-03-the-worker-skill", "10-08-the-ledger-made-safe", "10-10-the-great-cut", "10-13-questions-they-can-decide", "10-20-whose-decisions", "10-29-rules-pages-and-landing"]}`
  - `wf_82a56d4f-f1e`: `{"ids": ["11-16-rules-loaded-not-followed", "11-18-is-it-the-model", "11-23-dead-ends-and-ritual", "12-01-the-landing-corrected", "12-07-a-lost-decision", "12-11-claims-that-come-back", "12-14-how-to-measure", "12-14-promises-in-the-chat"]}`
  - `wf_017f5389-796`: `{"ids": ["12-16-settled-from-the-sources", "12-18-context-and-copies", "12-22-the-batch-rebuilt", "12-23-a-project-memory", "12-24-the-workbench", "12-25-what-facts-are-for", "12-28-why-the-ledger-grows"]}`
  - When they end: `python3 episode.py` over all; matters told twice are joined; `later.yaml` names episodes that no longer exist; five of different kinds go to him for his spot check.
- **What comes after them, his plan in the same message, no go yet:** the episodes on facts are combined; from them the skills are mended "in principled way to reflect what we need from the record", and the batch workflow and its prompts conform to what the episodes teach; the next batch runs "after the probes are done, and the prompts for the batch workflow are improved, and the process is the correct one". `HELD.md` has it whole.
- The skills are settled (`process-engineering/next-steps-2026-12-31/skills-settled.md`, for his later review), and the lens on the batches stands (`process-engineering/workbench/batches/README.md`).
- **Waits for his yes:** the workflows of our process move beside the coordinator skill, their prompts into files, the shared ones once (his order of 31 December, reflected back at about 08:30 UTC).
- **Held back by him:** `process-engineering/next-steps-2026-12-31/DRAFT.md`, what comes next. The meta goal in his account: `next-steps-2026-12-31/his-account.md`.

## 2. What waits for him

- **His review of what was settled in the skills,** at his own time: `next-steps-2026-12-31/skills-settled.md`, with three questions that his words leave open.
- **The go for the next batch.** It belongs to phase 6 now, and is planned after the study.
- **Three choices of ours that he was told and can take back:** the roles say "rows whose fault lies in the files" where P-180 says "cite"; the status for "it works" is gone from the ledger; the landing's push is held for nothing any more.
- Review-queue item 726. The older questions: `HELD.md`, 2026-12-26, "His to say, one at a time, not pressed".

## 3. Done since the last note

- **The phases:** 6 is the consolidation, 7 is microGPT fast (P-33, PLAN, the page, the widget's state file; `f7118d81b4`). He got a line for the widget chat, which needs a seventh colour.
- **The gap ledger:** how it came about, by his words (`evidence/how-the-ledger-came-about.md` in the study's folder); one definition of a gap in `records.md`; a row for each defect that waits, and its program in the suite for good, also when it is repaired at once (`ff545eb811`, `10beef906f`); the planner reads the open rows; 127 rows that only said that something works are closed.
- **The way to `records.md`** stands in `fortress-repo`'s main page again (`90d2c807b3`).
- **Committing and pushing:** his rule is back everywhere (`29dc3e4092`). The main tree is closed only while a gather merges.
- **The widget's state file** had lost its counts at climb batch 46's landing; the script adds a landing's rungs itself now (`eee7ce1671`).
- The inventory runs by itself, and what it finds without a home gets one.

## 4. What is left, not urgent

`HELD.md` has it: the page of `fortress-repo`'s changes and both skills' pages lack all of 28 and 29 December; 176 open rows that nothing in the tree shows; 80 rows marked as settled beside a silent specification; `design limit` rows that have an `XXX` test; what is owed after the next batch (the counts of the `Remedy-test:` lines). Then, older:
- 17 facts from beside the batches without a clarity pass (`unpassed.py --beside`, about 3.4M tokens). The orientation part, 24.2K characters against his 8 to 12K.
- `wip/study-scripts` (`4549c7f066`) and `wip/context-trial` to `main`. The rewritten skills' test, rounds 2 and 3. The skeptic's guard against new places that decide a value's representation. The sources check on the pattern parameters. `workbench.py --named Q-N` looks for settled items in the wrong file. An effort in the `OPUS` line of the landing's and the orientation's scripts.
- What parallel work costs, and why four threads run slower than one, promised on 25 December at 10:32: `<old>/studies/agreements/checked.md`, 1.1.
- Fable may judge a sharpened principle, and its words are never taken over: "That I'd allow, if its words aren't applied verbatim. But I'd need the page update to check that." What he hopes for from the skills and their pages: "for me to learn how to work in Fortress repo myself. An orientation for agents and humans alike."
- Whether his reading of the page on both skills old against new settles the older changes 78 to 387 on the page of `fortress-repo` changes. The lenses permanent or not. A large Opus run outside a batch. Items 703, 705, 722. The benchmark suite, designed with him before phase 7.
- `clone-at-arrival.py` is on trial since 25 December, 10:03 UTC; the count is owed after about five contexts and 150 messages (`HELD.md`, 09:35).

## Session

- Model Opus 5.6. The machine started at 09:41 UTC on 12-29; the process stops at about 22:40. The week: 33 % used at 13:19 UTC (`workbench.py --week`); it ends on 1 January at 10:00 UTC.
- Push, in a Bash call of its own: `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`. Footer: `Co-Authored-By: Claude <noreply@anthropic.com>` and the session line, no model name.
- The team's original tree stands built in `/home/user/fortress-sealed`, for the study.
- Pages: both skills old against new, https://claude.ai/artifact/RxLsTaXcB4PEvBTHFfbWrR and https://claude.ai/artifact/1aRCwcFuXZhycC4cB2F4GL ; how he asks, https://claude.ai/artifact/ESHYAEYp3Zp9yQmmtHbL4m ; where agreements slip, https://claude.ai/artifact/RvjyKCciX3sGyuEKVt1s7W ; mistakes that come back, https://claude.ai/artifact/Rs555e6VKVQ5cxtWiW9inN ; skill drafts, https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr ; `fortress-repo` changes, https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P ; revival, https://claude.ai/artifact/8Gg1f2ZRXg462qmhcwx1T5 ; the checker, https://claude.ai/artifact/SrDZcecKRy7KbCaQiQCRUm .
- **Everything in this project is public.** It is agentic coding research done fully in public, with all session transcripts.
- What a safety check stopped is not run again, on no model. A headless session or a side worker runs no whole suite.
- Worktrees that go only at his word: `fortress-cacheprobe`, `fortress-checkerprobe`, `fortress-sizeprobe`, `fortress-wordprobe`; also left alone: `fortress-geq`, `fortress-harvest`.
