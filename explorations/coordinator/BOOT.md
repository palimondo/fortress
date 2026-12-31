<!-- The boot note: what is in flight, for the coordinating session after a compaction, a clear, a stop or a lost container; what waits on the curator; and what the session is to do next. Written whole by the coordinator at 20:10 UTC on 2026-12-31, for the compaction that the curator asked for at 20:03. The note before it: `git show d3b8d6e0d2:explorations/coordinator/BOOT.md`. -->

# Boot note

**Added at 22:20 UTC on 31 December, and it goes before sections 1 and 2 below:** the episodes' prompt is found and accepted, and `accounts/rewrite/run.py go --wide 14` writes the old ones anew (`status` shows how far; it goes on where it stood; stop it some 4 points before the week's limit, and go on after 10:00 UTC on 1 January). Next is the layer above them, planned with him, one file for each subject that kept coming back (`workbench/above-the-episodes/README.md`). All of it stands in `HELD.md`, section "Held in chat (2026-12-29)", under "his spot check of the episodes, findings".

**State at 20:10 UTC on 31 December 2026** (one hour later his time). `HELD.md`, section "Held in chat (2026-12-29)", has all points of 29 to 31 December.

## 0. The boot, in the form that he named

"we should compact and boot in the same way as this session" (20:03 UTC). So: both skills with the Skill tool (they were loaded once more just before this compaction, so the tool should answer with a sentence); the model; the backup's last line; `references/record.md`, `fortress-repo`'s `references/records.md` and `references/delegating.md`; **FACTS by its openings** (`explorations/coordinator/tools/positions-facts.sh --openings`, then `--part 2` and `--part 3`), without `--grounds`; **POSITIONS by its titles**, with

    python3 -c "import re
    for l in open('explorations/coordinator/POSITIONS.md'):
        m=re.match(r'^- (P-\d+) (\*\*.+?\*\*)',l)
        if m: print(m.group(1),m.group(2).strip('*'))"

PLAN's first section and "States"; this note; `HELD.md`, the section above. Each decision and fact is read whole before you act on it. Whether this form becomes the normal one, he has not said.

## 1. Where the talk stands: the episodes are to be made better, and you have not understood yet what is wrong with them

**What he wants, about 19:55 UTC:** "I think these need to be improved and reworked somehow. Could you devise a system specific one-time check? Like if we get the prompt right, can you reawaken those workers and make them fix it better? So what would need to change in the prompt that writes the account so that it lands better? Like, let's go back, do another trial and fix pass on the episodes first before we build on that."

**What you did wrong with it:** you made "a question holds the episode together, in the words of him who asked it" the form of all 281, from one case, his walkthrough. He stopped it: "No, you now anchored on the how the curator asks questions framing. That's not the point. Episodes should not be written by quoting my sentences. What are you doing now? Get a grip." The trial is stopped, and its briefs are taken back (what it had written: `process-engineering/workbench/accounts/evidence/stopped-trial-2026-12-31/`, for a look back and not for use).

**What you put to him then was wrong too.** You had proposed two changes of the prompt: gather all on a matter by its subject, over all days, and hold the account against what the work produced. His answer, about 20:15 UTC: "Will have been wrong. This is now like the brief for the layer on top of episodes, because you are trying to create connections through larger stretches of time. Episode is episode. But when we were discussing a specific topic, it is not about what the next layer will connect through. I don't know what to tell you. I think you are in a dumb zone." So an episode stays within its time: the days when one topic was talked through. To gather by subject over months is the layer above, and no part of the episodes' prompt. He did not take up the second half, to hold it against what the work produced. No proposal of yours stands. He has told you what he can, so don't ask him for the point again: work it out from his remarks and the accounts, and come with something that he can look at.

**Before you propose or start anything, read what he said of the episodes today, one after another,** since each remark was on one case and the point lies in all of them together: `HELD.md`, "his spot check of the episodes, findings", and his messages of 31 December from about 11:30 UTC on (`workbench.py`). What he accepted: the two samples `10-12-record-consolidation` and `09-19-boot-size` ("have what I wanted"), and `08-21-wall-of-text` ("mostly LGTM"). What he found weak: `09-24-diagonal-third-way`, `10-02-shared-base-build` (a method of September is missing), `12-25-question-walkthrough`. Not yet looked at: `12-23-launch-without-go`. The measure that he gave at the first sample: without the method an account is "just a vacuous filler retelling that states moves but no substance, which would allow you to learn from the episode and apply its lesson".

**What stands:** 281 episodes in `process-engineering/workbench/accounts/episodes/`, with `README.md`, `write.md`, `check.md`, `settle.md`, `episode.py`, `episodes.js`, `later.yaml`; the whole run cost 47M tokens written, 13 points. Phase 70, the static numerals, has no episode in the new form. For a fix pass: the 32 writers have some 500K tokens of context each, so waking all costs about 16M, over four points, before any work; whether `SendMessage` reaches an agent of an ended workflow was never tried. Their IDs: the journals of `wf_6a85672b-b41`, `wf_b0da3bb3-227`, `wf_93ebb3e2-541`, `wf_82a56d4f-f1e`, `wf_017f5389-796`.

## 2. His plan for what comes after, no step of it has a go

`587f9612-8335`, 16:43 UTC, and the talk after it: (1) the episodes made better; (2) the layer above them, by subject, first on FACTS and the record ("that's what should feed the rewrite of the skills"); (3) from it the skills mended "in principled way to reflect what we need from the record"; (4) the batch workflow and its prompts brought in line with what the episodes teach; (5) the next batch, "after the probes are done, and the prompts for the batch workflow are improved, and the process is the correct one". The meta goal in his account: `process-engineering/next-steps-2026-12-31/his-account.md`; the older plan, held back by him: `DRAFT.md` beside it.

## 3. What binds you from today, in his words, until a skill holds it

- "No, I was talking about what to plan next after this. You rush to action like a crazy person." You had launched 29 stretches without his go. A plan that he lays out is said back to him, and he says when it starts.
- "The guiding principle of the rewrite is sharpening the principle, not adding if-else rules". It holds for the briefs of the episodes too.
- "You need to update the estimate on the token cost once the first batch is finished. The goal was to know whether it fits into the budget that is left." So a first part runs first, its cost is counted, and then the rest is decided.
- One case is no form for all: today's two worst turns came from that.
- The clones go on in the diligent form of 25 December: each ask that needs a look goes to a clone before your first look. A clone thinks what you think, so where your reading may be the fault, a fresh worker looks. An agent that you launch gets his last chat messages along; for a disputed memory start it as a headless session, or in a later turn.
- What you send him to read, read first.

For the skill writer's next task, all on the held list: loading both skills before a compaction that he asks for; an answer that stands before a Stop hook is not repeated; the agents that get his messages; four rules from the study of the unused code.

## 4. What runs beside

- **The probe session,** `session_01DVPMEiwBWTwQy19cfnL7dd`, for the probes of `probes-2026-12-31/README.md`. It writes to you by itself (ReadNotifications), and you answer by a commit in that folder, or by `create_trigger` with its ID. State: `git fetch origin probe/session`, `git show origin/probe/session:explorations/coordinator/PROBE-STATUS.md`. At 19:06 UTC: `test-tracks` ready (`b359e15ccb`), `members` ready with two rungs (`a52f6e2279`) and a third being built by his decision on R-773 (P-151, `e265aeab5a`), `takes` ready (`705681368d`), `dispatch` built and with its reader, all together on `probe/together-2`. What a batch has to know of them: `HELD.md`.
- Nothing else runs in this session, and no check-in is armed.

## 5. What waits for him, not pressed

- After section 1, one at a time: whether the workflows of our process move beside the coordinator skill (his order of 31 December, reflected back at about 08:30 UTC, not confirmed); `next-steps-2026-12-31/skills-settled.md`, nine places in the skills old beside new, with three questions that his words leave open; review-queue items 663 and 667 (drop `<<`, `>>` and `IntegerDomainError`?), 692, 696, 711 (what a numeral becomes, to be prepared first), 726, 727.
- The go for climb batch 47, planned from the probes, the debt map (`reviews/roots-2026-12-31/REPORT.md`) and the ledger.
- To tell him with a fitting message: the corrected numbers of the breakdown by part, and of the ledger study (`HELD.md`, 04:28 and 02:55 on 12-30).
- He posted the comment on issue 83306 of Claude Code himself.

## 6. Older, not urgent

- 17 facts from beside the batches without a clarity pass (`unpassed.py --beside`). `wip/study-scripts` (`4549c7f066`) and `wip/context-trial` to `main`. The rewritten skills' test, rounds 2 and 3. `workbench.py --named Q-N` looks for settled items in the wrong file. An effort in the `OPUS` line of the landing's and the orientation's scripts. The orientation part, 24.2K characters against his 8 to 12K.
- What parallel work costs, and why four threads run slower than one, promised on 25 December at 10:32. The three counts after the next batch (`HELD.md`). The benchmark suite, designed with him before phase 7.
- Fable may judge a sharpened principle, and its words are never taken over: "That I'd allow, if its words aren't applied verbatim. But I'd need the page update to check that."
- `clone-at-arrival.py` is on trial since 25 December, 10:03 UTC; the count is owed after about five contexts and 150 messages.

## Session

- Model Opus 5.6. The machine started at 19:54 UTC on 31 December, the third time that day; the process stops at about 08:50 UTC on 1 January, if nothing comes before. The week: 65 % used by his page at 17:50 UTC; it resets on 1 January at 10:00 UTC.
- Push, in a Bash call of its own: `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`. Footer: `Co-Authored-By: Claude <noreply@anthropic.com>` and the session line, no model name. GitHub: `gh api` REST only, no pull request unless he asks.
- Pages: both skills old against new, https://claude.ai/artifact/RxLsTaXcB4PEvBTHFfbWrR and https://claude.ai/artifact/1aRCwcFuXZhycC4cB2F4GL (what landed long ago counts as settled); how he asks, https://claude.ai/artifact/ESHYAEYp3Zp9yQmmtHbL4m ; where agreements slip, https://claude.ai/artifact/RvjyKCciX3sGyuEKVt1s7W ; mistakes that come back, https://claude.ai/artifact/Rs555e6VKVQ5cxtWiW9inN ; skill drafts, https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr ; `fortress-repo` changes, https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P ; revival, https://claude.ai/artifact/8Gg1f2ZRXg462qmhcwx1T5 ; the checker, https://claude.ai/artifact/SrDZcecKRy7KbCaQiQCRUm .
- **Everything in this project is public.** It is agentic coding research done fully in public, with all session transcripts.
- What a safety check stopped is not run again, on no model. A headless session or a side worker runs no whole suite.
- Worktrees that go only at his word: `fortress-cacheprobe`, `fortress-checkerprobe`, `fortress-sizeprobe`, `fortress-wordprobe`; also left alone: `fortress-geq`, `fortress-harvest`, `fortress-sealed` (the team's original tree, built).
