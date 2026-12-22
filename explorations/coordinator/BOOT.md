<!-- The boot note: what is in flight, for the coordinating session after a compaction, a clear, a stop or a lost container; what waits on the curator; and what the session is to do next. Rewritten whole only before a compaction or a clear (coordinator SKILL.md, "The boot"), and pushed. The note before this one: `git show HEAD~1:explorations/coordinator/BOOT.md` at this note's commit. -->

# Boot note

**State at 19:35 UTC on 2026-12-22** (20:35 his time, CET). Climb batch 42 is finished: its run 4, climb batch 42d, landed at 19:03 UTC, `386ad87512`, eleven rungs of eleven, the gate green at its first run.

## The aim (his words, 16:33 UTC on 12-22)

"No, we do not bring me yet the roadmap to optimizing because we do not have designed the benchmark suite, and I'm not in the mood for that. We need to put in known fixes like the checker, and you need to ask me those review queue questions. But I need to make sure you are a good coordinator and that the forking practice is, the clone, that it is followed without me telling you to do it."

1. **Work by the copy, unasked.** Before the first search, send it; a second look of your own means that a copy was due.
2. **The next batch holds known fixes as a fixed list for his go,** the checker's repeated comparisons first. Its input: the list for the next planning in `reviews/batch-42d-review.md` (14 items ready, 13 to probe first), PLAN's lines on the checker's growth, the disk caches (S1, S2) and the technical debt, and the numeral rule's rung. **He signed the rule off** after 19:30 UTC on 12-22: "The A, B, and C are right. The wording you wrote as positions in your words, I fully embrace this." So when the record-landing workflow has ended, the entries take that wording, which he read: "A numeral has no type of its own. It gets one from where it stands: 1. Beside a value, it takes the value's type. This holds in every call, for operators and functions alike, not only for `=`. 2. At a declared type, it takes that type. 3. With neither, it takes the machine default." And a, b and c: the value on the numeral's left decides, and only where none stands there the one on its right, so of two typed values of different types the left one decides; with no value beside it, the numeral in a call picks the most specific declaration that can take it, `k(5)` running `k(x: NN32)`, not `k(x: Any)`; a value held in a variable typed `Any` or `Number` is no known type, so the numeral keeps its default there. P-46, P-49 and P-173 hold the substance since `93323e73e0`, but not which value decides. Apart from the rule, by his question of the same message, stand two things. The 82 `=` between two number types (item 712, about values, not numerals): his yes at 20:2x UTC, "Option 1 is correct", they go and the general `=` becomes generic, with his condition that "compile library and interpreter must give the same answer", and no probe of it before he is aligned; for P-165 after the workflow. And `n SEQV 7` (item 713), still his. No speed roadmap and no benchmark design until he asks.
3. **Ask him the review queue's questions, one in a message,** each drafted by a copy. The order, the coordinator's: 713 (`n SEQV 7`), 711, 710, 675, and 712's open part (whether the 82 `=` between two number types leave the library). He had a long explanation of 712 on 12-22; do not press it.

## His rules of 2026-12-22, in his words

- **His usage and context screens are notes.** "it is my standard practice to note the spend in the transcript". Answer "noted".
- **No page to say that I did what he asked.** "I know what I just sent you." One line.
- **Search the index before a brief or an answer.** "You already have reports in index that should cover that."; "Just get that context so that we don't reinvent the wheel here."
- **Argue from the full context, neither law nor surrender.** "stand your ground, get full context and get to a reasoned position, not just abdicate."; "I need you to be a partner in the design discussion."
- **Pragmatic, from cases.** "you were being dogmatic and I think we should be more pragmatic".
- **Fix now what can be fixed now.** "Why it fix it now?" (read as "why not").
- **Tests cost.** "I'm not on unlimited Anthropic budget."
- Still easy to break: a launch go covers the whole batch; a batch's rungs are fixed when it is planned (P-207); do not ask him again for a rule that he has already given (712: he had given it three times).

## In flight

- **The record-landing workflow of climb batch 42d,** `{batch: '42d', base: 'e95e207f4e', landing: '386ad87512'}`; its run ID is in `/tmp/claude-0/s/942566632896/scratchpad/batch42d/checkins.txt`. It writes FACTS, POSITIONS, INDEX, PLAN, the review queue and `fortress-repo`, and pushes; until it ends, write none of these, and start no skill task on `fortress-repo`. Estimate: 1.8M to 2.5M tokens, 1 to 1.5 hours.
- **A probe,** agent `a7ed8d7e59c2e52fb`: how a compiled call reaches another component's functional method (`perf-probes/dispatch-functional-methods/`), about 0.5M tokens.

## When the record-landing workflow ends

1. Read its commits (`references/batch.md`, "The landing", step 4), and the rows of `rungs.csv` (step 5).
2. Check that `fortress-repo`'s `revival-changes.md`, its sentence on a numeral at a call, no longer cites P-46 for the old rule: P-46, P-49 and P-173 hold his own rule since `93323e73e0`, and the tree does not do it yet (R-1628).
3. Check that two of the batch's questions have a home: R-1649 (`Map` compares keys and `Key` has no bound; the review found the team's answer of 2012, `ProjectFortress/BirdyLib/Map.fsi:29`, `Key` bounded by `StandardTotalOrder`, so it goes to research, not to him) and R-1638 (which fields can be assigned from outside; the review calls it a specification edit).
4. One chat message to him, with the line for the page of `fortress-repo` changes, and a push notification. Tell him then that version 44 of that page holds change 341, who runs the demos.
5. One task for the skill writer on the coordinator skill: the rules above that no skill holds, and the lines of `HELD.md` of 12-19 to 12-22.
6. The fixed list for the next batch, for his go: the proposal of fifteen rungs is `/tmp/claude-0/s/942566632896/scratchpad/next-batch-proposal.md`, with what two probes add and what they owe the record: the component facts (done, `c0ff4f3ef3`) and compiled dispatch to other components' functional methods (R-1307, agent `a7ed8d7e59c2e52fb`).

## Waiting on him, not to be pressed

- The review queue's questions above, and the rest of the ranked seven in the queue.
- Whether `model-check.sh`'s boot check should let a compacted headless worker go on with its brief (asked in one line at 19:1x UTC; the change is in `/tmp/claude-0/s/942566632896/scratchpad/once-at-the-end/9-compaction-hook.patch`, its middle part, not landed).
- The role files (PLAN, "The roles' texts out of the batch script").
- Three small word changes in the coordinator skill: `SKILL.md:125` and `:134`, "is consequential" to "is the curator's to decide"; `batch.md`, "Each run of a batch goes through these stages and its own landing."; "Put first the question" to "Put to the curator first the question".
- Held: 702 to 705, and the script that counts the coordinator's own reading. Not in the queue: racing writes, `/tmp/claude-0/s/942566632896/scratchpad/repr-types/A4-item-draft.md`.
- The worktrees `fortress-cacheprobe`, `fortress-checkerprobe` and, after a check of their uncommitted files, `fortress-sizeprobe` and `fortress-wordprobe`: removed only at his word.

## Quota, machine, pages

- Weekly quota: 9 % used at 18:4x UTC; reset Friday 12-25, 10:00 UTC; twice the usage until 4 January. Keep the separate Fable reset (until 9 March). Model Opus 5.6.
- VM started 10:35:46 UTC on 12-22, so the next process stop comes about 23:35 UTC. Disk 28 GB free at 19:06. No check-ins armed.
- Worktrees that stay: `fortress-transcripts-blinded` (backup), `fortress-base42d`.
- Pages: skill drafts https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr (version 77); `fortress-repo` changes https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P (version 44); the checker https://claude.ai/artifact/SrDZcecKRy7KbCaQiQCRUm (not watched); revival https://claude.ai/artifact/8Gg1f2ZRXg462qmhcwx1T5; Arrays https://claude.ai/artifact/7TVTSHjAtY6AvZjDztnq8q.
- Push, in a Bash call of its own: `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`. Footer: `Co-Authored-By: Claude <noreply@anthropic.com>` and the session line, no model name.
- The coordinator's transcript of 2026-11-07 to 2026-12-06 is in the backup's git history only: commit `077ca259a5` of `transcripts-blinded`.
