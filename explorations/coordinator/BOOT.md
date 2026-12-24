<!-- The boot note: what is in flight, for the coordinating session after a compaction, a clear, a stop or a lost container; what waits on the curator; and what the session is to do next. Written whole by the coordinator at 22:05 UTC on 2026-12-24, before the compaction that the curator proposed ("I worry we'll loose out alignment in the execution"). -->

# Boot note

**State at 22:05 UTC on 2026-12-24** (23:05 his time), context 653K. `<scratchpad>` is `/tmp/claude-0/s/942566632896/scratchpad`. Everything that happened is noted line by line in `<scratchpad>/batch45/checkins.txt`: read its last fifteen lines first.

The curator is here this evening, writing between other things. They read turn by turn and ask about details; each such question today found something ("the devil is in the details and asking questions pays off. Trust but verify"). Answer from the data, not from the plan: count, show a real line, then say it short.

## The main thread: the annotations of our conversation

**The name.** "The annotations", never "index": INDEX is the record's list of notes (his word, 20:20 UTC). A single one is a mark; each kind of file is a lens of the workbench.

**What it is for, in his words:** "when we annotate the conversations, then we should be able to build tools, mechanical scripts, that extract relevant parts from the transcript to always build new contexts for reasoning for agents". Scripts cut, an agent only thinks. The nineteen questions and the values are on the page [Questions and annotations](https://claude.ai/artifact/DtYzewari4VccQuUNozwxb); his word on it at 20:51: "It looks very good."

**The form, talked through with him tonight. That it is final is the coordinator's judgement, which he asked for ("do you think we are done here?"):**
- One annotation file for each part of the conversation (compaction to compaction), beside the conversation; one line for a message, its ID once, its points in an array.
- A point: `n` (its number, given by a script, unique in the message, never given again; points can be added later, so no place as number), `at` (the range of characters; the words are not stored), `act`, further values, `to` and the other pointers as `message.n`, `subject`, `topic` in words ("Those numbers, that's going too far", on topics as numbers). Empty fields are left out.
- `says`, the reader's sentence, is a **gloss**: in a small file of its own, a line for a message, `[n, "sentence"]`. A script fetches it only where the words alone say too little.
- The model quotes the words and names the line; the script finds the range, refuses words that don't stand there, and gives ID and `n`.
- The passes: read (middle model, stretches of 38,000 characters with up to 12,000 before them to read only), cut, extras, claims, again (repetitions, over the points, within one part), topics. Changes of the form are made by script; nothing that is annotated is read again unless the reader's instruction changes.
- **His rule for what is owed:** "A line stays open until a commit or your own word closes it." The coordinator's "done" closes nothing. How a commit names it, a line `Closes: ID.n`, is a worker's choice.

**What runs, by itself:**
1. **The older talk is being annotated,** back to August, parts 8 to 17, until about 00:30 UTC. Background Bash `biwu91qlh`, two-hour limit: it is killed at about 00:01 UTC and goes on with the same command: `cd /home/user/fortress-reading/explorations/coordinator/process-engineering/workbench/reading-blocks && python3 newest.py <scratchpad>/older.json >> <scratchpad>/newest-third/run.log 2>&1` (in the background, timeout 7200000). The newest third (15 November to 24 December) is done.
2. **Storing it, his yes of 22:01 UTC:** "annotation next to as a lens on conversation should join the transcript branch as something that's being automatically backed up during our push of transcripts." Agent `a4a59c78d32fd364c` (branch `wip/index-scripts`, worktree `/home/user/fortress-index-scripts`) joins, stores, wires the backup and moves the programs to the workbench's scripts. The marks lie only in the scratchpad until then.
3. **The lens for the record's entries is done** (`wip/entries-lens`, `workbench.py --named P-58`), his idea of 21:58; agent `a4a59c78d32fd364c` lands it with the annotations. On trial, out of git and the backup, until his word.

No pilot, prototype or trial is running any more.

**Then, in this order:**
1. When the older talk is read: the join over all of it (`annotations.py --join`, in the worker's PILOT.md), stored in the backup; `wip/reading` fast-forwards to `wip/index-scripts`.
2. **A pass that joins points across compactions, by topic:** all points of one topic from August to now, in order: this repeats that, this replaced that, this broke what we had agreed, this episode carries on that one. Try it on one topic first. The coordinator's proposal. (His question of 21:47; told him that it isn't built.)
3. **The studies on top.** Tried at 20:55 on 15 to 24 December, scripts' cuts only, each judged: the mistakes, 56 of 67 known and 88 new; what we agreed and what became of it, 13 of 24 and 11 new; how he works, eight of nine moves, no episode whole. Texts, contexts and scripts: `<scratchpad>/studies-trial/`. Nearly all misses were the scripts': no one-line cuts of evidence, admissions whole, the coordinator's promises and decisions count as agreements, a no to a question is kept, faults joined by message. First mend that, then run each study over the whole conversation.
4. **New talk, his yes of 22:24 UTC:** annotated by the same readers as the old, started by the hook behind the backup whenever a stretch of about 38,000 characters has gathered, and at a compaction. Built once the annotations are stored, and shown to him before it is switched on (told him so). What is not marked yet is still in the coordinator's context: his words, "last stretch is still in models context, so this question that brings about your self-reflection should take care of it, especially if we do diligent cloning."
5. **He ordered a workflow and got a program of ours** (small `claude -p` sessions, no tools, no settings, no skills); that was not followed and not said. He sees the gain, and wants it to be run repeatedly, from a hook, and documented in one README, ordered from the worker of the storing. The topic pass is built the same way; the studies stay workflows, so that he sees their workers. Before a run starts, say how it runs and where he sees it.

**What the studies say about the coordinator's conduct** (told him): for 10 of 12 kinds of mistakes a rule or his word stood already; agreements are lost when the coordinator writes the next text from the chat: the reason drops out, one remark becomes a rule, and often the agreeing reply already held the departure, unmarked. So with each brief or plan: write from his messages, and say what is added and what is left out.

## The skills as principles

His ask of 19:07 UTC: a workflow that rewrites skills to a principle form and tests it, "But I need you first to demonstrate you understand the goal." Shown at 19:09, with the workflow on the skill-creator's practices; he has not answered yet whether that is the goal. Draft with his words by ID: `process-engineering/workbench/evidence/index-2026-12-24/SKILLS-AS-PRINCIPLES.md` (working copy `<scratchpad>/skills-as-principles.md`). Don't start before his word. Test cases can come from the 400 judged mistakes; the good moments are still to be found.

## What else runs

- **Climb batch 45, run 1 of 2,** `wf_07d73956-493`, task `wm5v1u1k5`, thirteen rungs, all workers done but the skeptics (V, U, T, L at 22:04), then gather, gate, landing; until about 03:00 UTC. Resume, if it stopped, with `resumeFromRunId` and args base `4b11603bae6703ddac9afdf65a2d5bc0f7fd4105`, baseBuild `/home/user/fortress-base45`. **From its gather to its push nobody changes the main tree, this note included.** Disk: 13 GB free, look at it before the gate.
- **Run 2 after it:** E (`probe/entry`), J (`probe/tree-check`), P (`probe/native-node`), all three ready to merge, K as filler. P has his yes (`dbabb27fb9`); told him that a program's own binding to a Java method of another number type is then refused. Before run 2: four rules for the role files (PLAN, "Script, workflow and tool changes"), and `after-run2.md` items 36 and 37 in `<scratchpad>/batch44/`.
- After run 1's landing: `references/batch.md`, "The landing": decisions in one line each, one Opus review, record landing.
- **The probe session** (`git show origin/probe/session:explorations/coordinator/PROBE-STATUS.md`) works through its list by itself.
- Check-ins armed: 22:35, 23:20, 00:05, 00:50, 01:35, 02:20 UTC. Next process stop perhaps about 04:40.

## With him, not to be pressed

- The goal of the skills workflow (above). Drafts 247 to 249 on the page of skill drafts. Review-queue items 717 and 718.
- The held list, its first lines: reports of the landing of climb batches 43 to 44b, and what stands against the letter of P-211.
- His reading back of the day; item 711; P-194's back-references; the hook on the context's size. He prefers a `/clear` to a compaction once nothing of this session runs.

## Budget, machine, pages, push

- Budget: 74 % of the week at about 22:20 UTC, 64 % at 18:52 (`<scratchpad>/budget-since.py TIME` splits the spend by what spent it), reset on 12-25 at 10:00 UTC, double usage until January 4. "Our goal is to spend it all on valuable work." No price caps of the coordinator's own ("Why a price cap?"). By list price one per cent buys about 2 times what it did before the offer. The whole of the annotations takes 3 to 5 %.
- Workflows: eight agents at once in each, 24 in three side by side, no visible memory. Agents that build or run programs: four at most in all.
- Backup `push=ok` 22:02 UTC. Model Opus 5.6.
- Pages: skill drafts, version 85, https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr ; `fortress-repo` changes, version 53, https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P ; the checker https://claude.ai/artifact/SrDZcecKRy7KbCaQiQCRUm ; revival, version 64, https://claude.ai/artifact/8Gg1f2ZRXg462qmhcwx1T5 ; inventory https://claude.ai/artifact/6sPixpRjnnXVUCEW9fgx3k ; Arrays https://claude.ai/artifact/7TVTSHjAtY6AvZjDztnq8q .
- Push, in a Bash call of its own: `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`. Footer: `Co-Authored-By: Claude <noreply@anthropic.com>` and the session line, no model name.
