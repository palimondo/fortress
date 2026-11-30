<!-- The held list: the points the curator raised while reading, turn by turn or on a page, each a line in the coordinator's words with the UTC time of his message, the transcript holding his exact words; and the smaller items he still owns. Worked through one at a time when he says he is done; being on this list answers nothing. Its own home since 2026-10-12, at his word, moved from postmortem-2026-09-19/held-list.md with its sections as they stood. Read at boot after BOOT.md. -->

# Held list

## Held in chat (2026-11-30)

- 04:2x to 05:0x **Found, with one line left for the skill writer: why the permission check refused workers' pushes.** He wrote "Workers should commit. You push. What do skills teach workers and coordinator?", then corrected the coordinator, which had recorded that as his rule: "Not necessarily. I'm trying to debug the refusals. ... Don't make that onto rule yet. ... Figure out which is it." The cause: on 2026-10-19, at his word, `.claude/settings.json` got six exact allow rules for the three separate pushes that the worker skill's committing part then taught (`100e40b7b4`); on 2026-11-05 that part changed to one atomic push (`8580e0100a`), and the rules did not change with it, so since then no rule matched the command and each push went to the automatic check, which refused two of about twenty in two days. He remembered the fix ("That seems like [the proper] fix. Didn't we talk about that before?") and said: "Yes, add that rule". Added at 05:0x UTC on 2026-11-30 (`c455506e49`): `Bash(git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable)`. The skills stay as they are: a worker commits and pushes. **For the skill writer, at its next task on `fortress-repo`'s `references/committing.md` or `references/session.md`:** one sentence that the allow rules in `.claude/settings.json` hold the committing part's push command word for word, so a change of that command changes the rule in the same commit, at the curator's yes. A scout's count of the refusals by day is in `process-engineering/push-refusals-2026-11-30.md` when it ends: read it for whether the refusals start after 2026-11-05.

## Held in chat (2026-11-24)

- 15:2x **For the skill writer, `references/delegating.md`, "What a brief holds":** a worker commits and pushes its own report, and a brief never tells it to commit nothing. His words: "The workers should not waste coordinators' time on commits. Like, that's a busy work that does not belong to the coordinating session. Token budget." and, on where the sentence goes if the habit is the model's own: "maybe it needs to be added to the coordinator skills briefing section." The coordinator searched the `coordinator` skill: nothing in it says "commit nothing", and the worker skill's committing part says that a worker commits and pushes when its brief says nothing; the habit was the coordinator's own.
- 09:4x **For analysis, the coordinator's own entry, beside the lines of 11-23 on P-103 and on `Byte(v.asZZ32)`:** it defended the boot note's rule to him with a premise that it had not checked, that after a process stop it resumes from the note, though the `cloud-container` skill's core in its context, the `coordinator` skill's glossary and the boot note's own record of last night's restarts all said that the session goes on with its context. It looked up the rule's words and not the fact under its defence, and opened the stops part only after he contradicted it. His question: "why didn't you consult it before you were trying to reason about it?"

## Held in chat (2026-11-23)

- 12:5x to 13:2x **For analysis, at his words "You're gaslighting me" and "I really hate when you're gaslighting me!":** on `Byte(v.asZZ32)` the coordinator set his memory against the record's wording ("read as values ... `ZZ`") and gave "what each side got right", where the record had lost his intent of 11-09, constant folding with no method invocation; the rule "take neither side" was applied as a defence of the record's words. The same shape as item 513 on 11-17. His decisions that followed are in P-174 and P-165 (rewritten at 15:0x). To analyse beside the process review's dead end 3 (copies that drift).

## Held from his page comments on the page of `fortress-repo` changes, version 32 (2026-11-22 and 2026-11-23)

His reading, in chat at 08:3x UTC on 11-23: "I read until, but not including change 42." He sent no comment to Claude, "to batch your reading". The threads are on the page, not activated, so the answers go in chat.

- 06:19 on 11-22, change 39 (a type without its own `=` compares by `SEQV`): "Mostly LGTM." Walk's tuple comparison should work on tuples of any length, as the specification defines it (row 923), so that the caveats go and the skill gets simpler: "This is a signal where we should focus impl. energy: increase language coherence."

## Held in chat (2026-11-19)

- 06:2x **His objection to the lists in the expected-failure step, a rule on how skills are written, for the skill writer and the coordinator's sorting of cold-read flags:** "I don't quite understand why we had to name examples of the failure types. It sounds like a recipe for ever growing rules section in a skill, whenever a new specific edge case that wasn't in the list is discovered. I find such writing style counterproductive. I guess it was triggered by and expanded to include the 'exit' as one extra condition by a cold reading… which shows exactly the fault case that's bothering me." The lists came from cold-read flags that the coordinator passed on; `references/skill-rewrite.md`'s opening paragraph already says that a rule states a principle, not a program of cases. The coordinator's reading, not his words: a flag whose fix is a list of cases is declined, or met by a principle. The step's lists were cut at once (skill writer, 06:2x).

## Held from his page comments on the page of skill drafts, version 27 (2026-11-17)

The page of skill drafts (https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr , version 27) held the landed items 34 to 37 and drafts 38 to 40. Only the comment of 06:25 was sent to Claude; the other three threads are open and not sent to Claude, so no reply can go on them.

- 06:23 **On draft 39 (the default of an ask):** "LGTM, but I worry about the second cut sentence. Was this due to lack of space? Because it now doesn't explain the thing about when things move between interpreter and compiled path, which seemed important to me. And generally, like, are all the changes going only into the main skill and nothing goes into the sections? That doesn't seem right. It seems like a recipe for oversized skills MD. No action right now, but put it on a held list that we need to review the skill evolution. Like, what is the distribution of instructions between the router, skill MD, and the subpages? Because I guess we have a major imbalance on our hands here that needs an intervention later on." The second cut is the definition ", the move of the compiled path onto the interpreter's library," in the sentence "Say whether the path to the switch-over needs its answer"; the writer cut it to pay for the draft's added words, since the task said that `SKILL.md` must not grow. The coordinator's reading, not his words: a yes to the draft's new sentence on the default, with the definition kept. **Held at his word, no action now: a review of the skills' evolution, the distribution of their instructions between the router, `SKILL.md` and the parts.**

## Held from his page comments on the answers page (2026-11-16)

The page is the answers to his specification notes 3 to 15 (https://claude.ai/artifact/1pVL2hVUB5s6pFaKQNGXh6 ; source `explorations/coordinator/tools/spec-html/answers-2026-11-15.md`). Each comment is a thread on the page with his exact words and its answer. At 13:17 he ended the reading: "Can you take everything we discussed here into some actionable plan, and we can retire this artifact and close all these threads? I don't care about this anymore."

- 12:28 On dispatch on every argument: "how do you implement this multiple dynamic dispatch efficiently at runtime? This seems like performance nightmare to optimize correctly. Am I missing something?" Answered from a scout's reading of the compiled dispatcher and one compiled run; no note in the tree.

## Held in chat (2026-11-17)

- 06:4x **His go for run 2 of climb batch 31, at the planner's defaults, and his rule on its forks:** "You don't need to ask me about this before the run starts. You had defaults from the planning phase. And when they land, I'll review them and they will yell [tell?] that you are stupid back then. Don't delay the launch of batch. Start it with the original planner defaults." It answered the coordinator's ask of 06:0x on fork O3 (`round` of an `RR64`), before the ask on fork O4 was sent. So forks O3 and O4 land at the planner's defaults (O3: `ZZ64`; O4: the merge does not wait for row 959), with the run's other forks, and he reviews them after the landing. The coordinator first narrowed the rule to forks that are not consequential, and put that as review-queue item 630; on 2026-11-24 he said that the record already answers it, and the narrowing is dropped. The coordinator's reading, not his words: a known fork is put to him when it is known, before the batch is briefed and while other work runs; a launch never waits for his answer, and an unanswered fork lands at the planner's default with its question kept in the review queue; only a default that cannot be undone, or that acts against his word, holds (`SKILL.md`, "The curator's role and decisions"). `references/batch.md`, "The go", bullet 3, lost "put it to the curator first" and "overnight" by the coordinator's direct edit, at his order of 15:3x UTC on 2026-11-24.

## Held in chat (2026-11-16)


## Held in chat (2026-11-15)

- 23:1x His word on the blackboard letters, after a run showed that both paths refuse `x: ℤ32 = 3` ("ℤ32 is undefined": the parser reads ℤ as a letter of a name of its own, and the specification gives the double-struck letter only as the rendering of `ZZ32`): "Keep ZZ32 in the Unicode view. But I guess this is something we should implement right away when we add support for type aliases. See my Swift complex numbers Mandelbrot toy." His toy writes `typealias ℂ = ComplexNumber` (`explorations/swift-vs-fortress-explainer.md`). So the walk-through's Unicode view keeps `ZZ32`. The second sentence is a lean, in his word "I guess", not a decision: when type aliases are built (gap ledger row 18: a `type` alias stops its component on both paths), the library may declare the blackboard names, such as `ℤ32` and `ℝ64`, as aliases of the number types. For a record writer: a line beside row 18 in PLAN's parked items, with these words; no entry of his decisions.

## Held in chat (2026-11-10)

- 16:4x His idea for the published specification, as a museum exhibit: "publish also the version from 2008 and the frozen one and then our revival specification, with jumps between them", to see "what changed between the 2008 1.0 version of the specification and the abandoned repo at 2012", "maybe have some notes on the evolution between those revisions, what was added"; "that idea of being a curator and this having a section of a museum exhibit that faithfully represents the language at those two milestones, when they release the 1.0 specification and at the closing of project"; as a learner he wants to see "how they worked, what they changed, what they added"; the coordinator prepares it. He asked whether the 1.0 revision can be taken from the repository as LaTeX or must be reconstructed from the PDF. Found at 16:4x, from git: the tag `1.0` (`0e8ede7e7f`, 2008-03-31, Sukyoung Ryu) holds only `Specification/fortress.1.0.pdf`; the LaTeX sources entered the repository on 2009-10-20 and 2009-11-05 (`5da7257089`, `d26c347121`, Ryu; 170 `.tex` files), already as the working draft; from 2011-02-02 to the team's last commit two lines changed; the 1.0β of 2007 is not in the tree; the 1.0 release's preface survives as a comment in `Specification/fortress/preamble.tex:130-146`. No worker launched for it this week.

## Held in chat (2026-11-09)

- 09:3x His word on the landing: "No, don't hold the record update. Let it land as the batch wrote it. use that as final inputs for the [Fable] review as well." The coordinator's boot-note paraphrase "P-165 included" was not his, and the record-landing quoted it as his ground for P-165's list; P-165's history is to quote these words.

## Held in chat (2026-11-06)

- 09:5x His word on the check-ins: start the check-in right at the weekly reset, 11:00 his time, 10:00 UTC, not minutes after.

## Held in chat (2026-11-03)

- 18:3x The review queue, about 100K characters and 312 open items, scared him most: it reads as a full history of consequential changes, framed as things for him to review and overturn. That framing is wrong for closing his cognitive gap on what the workers changed in the repository. The consolidation he means is of the review queue, the held list and PLAN.

## Held in chat (2026-11-02)

- 07:4x The order of the work: correcting the record after a post-mortem, and the coordinator skill's rules, comes before running the next batch, since the record affects every batch and the coordinator's own work; he must trust the process before the work runs ahead. The coordinator weighs its own context size: at about 540K it should propose when to compact, order the work so that the record lands by workers first (their quality does not depend on the coordinator's context), then compact and boot with the new skill in place, and recommend a light or a full boot for the next planning session.
- 06:51 The skills are large (several hundred kilobytes) against the aim of a minimal set that leans on the model's trained instincts; a consolidation pass through the lens of what is minimal and declarative is overdue, after the plan's consolidation. The orientation workflow and the cold reads are the processes for it.

## Held in chat (2026-10-28)

- 10:39 Three asks, delegated: did the accidental Haiku 5.5 period produce the weakened export check (row 816) or the bent entries, and what was its root cause, from the evidence on file first; whether the records of this one process since the exit review, now in several folders, should be consolidated in one place; and, after the recovery, whether the coordinator's delegation has declined since the early Fable sessions, when it delegated far more. Practice delegation: let workers brief the coordinator; keep its context for high-level decisions (for the skill writer: `SKILL.md`, "The standing goal"; `delegating.md`).

## Held while he reads (2026-09-27)

Each point is a line in the coordinator's words with the UTC time of his message in the session transcript (`fe616d40`, backed up on `transcripts-blinded`), which holds his exact words: an index, not a copy. Worked through one at a time when he says he is done reading; being on this list answers nothing.

Reacting to the coordinator's account of batch 6.5b's cost and files (2026-09-29, 18:25 UTC):

- He wants to understand the tests added, e.g. why `PowChooseLcmRungE` has 50 checks; in the same message he withdrew a full review ("Maybe I don't need a full review"), so what is owed is the answer to the 50 checks.

## Smaller items he still owns

- 2026-09-21: the two noise commits on `main` (the revert `8fcca6703` of the library-route recording and its undoing `3e85b709c`, both from a misread of an autocorrected message) are left for the cleaner pass on his word ("Eh. OK"); the harness refuses the rewrite here.
- The history rewrite that drops the four verbatim transcript files from main's history: the harness's classifier refused it here; the command is in the conversation of 2026-09-20 (`git filter-branch … -- dc0bc2bd6..main`, then force-push with lease), or it waits for his planned cleaner pass that moves the whole process record to its own branch.
- Ledger row 321 (`asString` rendering), the gate's thread count, row 348 from batch 2, the class-name half of row 320 (now live work under one library).
