<!-- The held list: the points the curator raised while reading, turn by turn or on a page, each a line in the coordinator's words with the UTC time of his message, the transcript holding his exact words; and the smaller items he still owns. Worked through one at a time when he says he is done; being on this list answers nothing. Its own home since 2026-10-12, at his word, moved from postmortem-2026-09-19/held-list.md with its sections as they stood. Read at boot after BOOT.md. -->

# Held list

## Held from his page comments on the page of skill drafts, version 45 (2026-12-07)

His reading paused at 22:3x UTC: "Skill review pause at item 99."

- 22:32 **On change 97, `SKILL.md`, "The standing goal": the rewrite shifted the meaning.** His words: "there were verb nouns in the original, meaning give the task of performing the activities to workers (don't waste coordinator's context on menial labor). Whereas the new text reads to me as if you were instructing coordinator about what kind of points it's supposed to [give] to [workers] in their briefs." Answered on its thread: the rewrite did shift it. For the skill writer when the reading is done: restate the list as activities that workers do, and the coordinator acts on their summaries.

- 22:35 **On change 98, `SKILL.md`, "The standing goal" ("Improve a tool or a workflow that exists. Never design a new one in its place."): too categorical.** His words, a page comment not sent to Claude: "This seems too categorical to my tastes. Can you soften it?" Found on the page at version 46 (2026-12-08 03:3x UTC). The rule came from his own words in chat at 07:2x UTC on 2026-12-01. For the skill writer when the reading is done: soften it.

## Held from his page comments on the page of `fortress-repo` changes, version 12 (2026-12-08)

His reading in progress. Read so far: change 266 (16:17 UTC, "Read nothing else but this change") and change 42 (16:32 UTC, "reviewed and can be removed"); both go at the next update.

- 16:39 **On change 59: too much in a fixed-width code font, and too much context to judge.** His words, cleaned: "It feels like there's simply too much written in these sections that are typed as a code in a code font ... Maybe it is because it is a folding of several edits and it kept expanding ... I don't have enough context to judge what is this even trying to tell me. So we need to strike some balance." Answered on its thread (what the change says; the one cold read found it unclear too; 18 code spans in about 700 words against 6 in 150 on the frozen page; no brief tells the page workers when to use code font). The coordinator's proposal, not his: code font only for code a reader would type, never for file names, row numbers or quoted messages; and when a later fold replaces an earlier fold's sentence, the earlier fold's reason shrinks to one line. For the skill writer (`coordinator` `SKILL.md`, "Pages", and the page workers' briefs) when he says his reading is done.

## Held in chat (2026-12-08)

- 15:2x **His rule on asks during a discussion:** "I will tell you when to launch the Climb Batch Planner. We are discussing how to make it, so stop pushing." The coordinator had ended two replies in the array discussion with the planner's launch ask. For the skill writer (`coordinator` `SKILL.md`, "Talking to the curator", an ask; waits for his yes to its words): while he discusses a subject, put no ask that he has deferred; he says when.

- 07:3x **For analysis, at his words "We are analyzing this case as failure to apply correct judgement. Do you understand why am I pissed?":** R-1151, `g: RR64[3] = [0 1 3]`, whose answer he called the only rational reading ("Of course, on 637, the type of the numerals is RR64."; "Type declaration on the array variable tells you what the expected type. That is the fixing the numeral."). The climb batch 36b review filed it as his question (2026-11-29), climb batch 38's plan kept it open as fork T1 with the coordinator's approval, rung T and its skeptic left it `CONTESTED`, the post-batch review sent it to the review queue, and at 07:1x the coordinator told him "no text settles it". The coordinator's reading, not his words: each step read the letter of the record (P-173 had dropped the specification's "no expected type"; no list named an array element) where the design's intent and common sense settled it, and a settled point reached him as a fork. The same shape as his rebuke over item 616 (2026-12-07) and the boot's "lawyeristic" leaving out of a running batch (07:0x today). At 08:0x he asked what the Fable review did and why the coordinator answers for the planner's and the reviewers' work. Found: the Fable check of batch 38's record (`climb-batch-38-review.md:24`, `:73`, `:87`, 2026-12-05) found R-1151's open case wider than the record said, widened it, and wrote "it decides nothing"; it looked for forks the record did not name, not for named forks that the evidence settles. The coordinator's reading, not his words: no brief in the chain (the post-batch review, the planner, the record's Fable check, the rung and skeptic, the coordinator's sort) asks whether a named open question is really open; for the analysis, that check added to those briefs. At 08:2x he called this framing of the coordinator's good: the skills tell agents to send him any fork "where the record does not settle" it; agents read that literally, so every gap in the text becomes his question; nothing tells them first to reason from the design's intent and plain sense, and to send him only what stays open after that.

## Held in chat (2026-12-07)

- 17:3x **His point that the session's visible output is not good communication.** He quoted back the run of lines he saw: "Freeing disk for run 2's base build: removing the superseded gate scratch of the landed run 1.", "Now the base build for run 2 at dc5a8bd2c.", then "." three times, and asked: "Is that good communication?!?" The coordinator's reading, not his words: the "." replies follow `coordinator` `SKILL.md`, "Quiet times" (at a check-in during a batch, reply "." alone; in the skill since `c74f01d5a`, 2026-10-14), and the lines between tool calls answer the harness's prompts to say what it is doing; to him both read as noise. Which form a check-in's reply takes is his to set (held as a question to him, 17:3x). For the skill writer: `coordinator` `SKILL.md`, "Quiet times" and "Talking to the curator" (waits for his yes).

## Held in chat (2026-12-01)

- 07:4x to 09:2x **The skills' source map, `sources.md`, for the review of the landing: his points of the morning, consolidated.**
  - Its purpose, as its header states it: "It says where each fact in the parts came from, so that the skill can be re-checked when the tree changes." His reading (08:1x): that is its reason to exist, as a FACTS entry names the test that guards it. His word for the pattern (08:1x): provenance.
  - His questions: does any step of the landing read it, or do the writers only append to it; is its form fit for that work; does it need rewriting into a useful form, perhaps keyed. "this was fully vibe coded part. I never defined what should be in there except like a wake [?] instruction for the worker when we designed this, that it should be akin to the facts history and positions history, I believe" (his recollection, to be checked in the transcripts).
  - His rule: keep what works and apply it alike to every kept text and its provenance, in FACTS, POSITIONS, the ledger and the skills. "It feels to me like we are repeating the same pattern in all those parts, and like we should keep what works, apply the best practices."
  - His point on the tier (08:3x): whether a passage contradicts a landed change is a small, mechanical judgement on a small context, which Sonnet can make; the rule that hands large judgements to Opus does not need to apply. He believes an early stage of the landing or clarity workflow already runs on Sonnet, and its job should include this check; if the coordinator disputes Sonnet's ability, it is tested. For the review: which stage that is.

- 23:1x **His question whether the orientation's regression quiz drives the landing's time, re-run over and over.** Found: in update mode the quiz author adds or updates only the cases the landing's admitted findings touch, and only those run (2 to 4 cases at climb batches 33 to 36, none at 34b; `tools/orientation/quiz-author.md`); each run costs six Opus agents (author, reader and grader, before and after the fix round), and the author edits a key of 255K characters. The quiz's share of the update's 46 minutes is not measured: the journals hold no times; the agents' transcripts do. For the review. The two changes to the quiz for the evidence test (a question per passage, a reader with only the main file and the orientation) served that test and are withdrawn with it; he called them "least of my worries".

- 07:5x **His ask for a hard look at the landing workflow's time and its agents, from the analysis already made:** found at `postmortem-2026-11-24-record-regrowth/WORKFLOW-DIFF.md`, section 6, "The length of a run: findings for him" (15 runs, climb batches 26 to 36). The review of the landing workflow takes it as its input, with the count of agents per stage, which that section does not give.

- 05:1x **His points on the ledger count and the pointers into the ledger, read from the coordinator's reply of 2026-11-30 on rows that hold several defects.** For the session that recaps the record-consolidation plan (`explorations/coordinator/record-consolidation-plan.md`):
  - The 117 positive findings: how do positive findings come to be ledger rows? A briefing fault, or no home at the time? Do some belong in FACTS? Is there a gap in the process that sends workers' positive findings to the ledger? Closing them would balance the about 115 rows that splitting adds: "which seems like fine with me".
  - Asks whether the low-hanging fruit is exhausted after climb batch 37, or whether splitting rows will show a new batch of easy fixes.
  - The skills' 657 mentions of ledger rows: an inventory of the unique rows that the skills cite, against the open rows. Does the skill teach a workaround for each, or send a worker to the row? "Is that the same symptom in a different form?" as the workaround passages that started the consolidation.
  - The specification's 223 mentions of ledger rows: "That is horrifying." The specification must never point to the gap ledger; a ledger row may point to the specification as the ground of its defect, never the other way. "Desinsectization. Like no bug mentions in specs." Wants an analysis of how the practice emerged, a guard rule on the direction of pointers between the record's parts, and a pass that cleans the specification.
  - Yes to building the split tool, to splitting as part of the work (a planner or rung splits a row it takes and repoints its references, as R-307 was), and to a split step in the ledger pass. But the order is wrong: "we cannot rewrite the openings unless we have finished the splitting ... first split the ledger, then we must split the facts, references, find them correct home, and then we can do the openings rewrite. I think that's the dependency chain."

## Held in chat (2026-11-30)

- 21:0x **His reading of the coordinator's record-consolidation plan (the repost of its second half), points held until he says the reading is done:**
  - All the quality problems must be addressed; entries that hold several subjects is the biggest, since it blocks clear openings, and it is the same problem as ledger rows that hold several defects. The rules must stop whoever writes a ledger row or an entry from combining unrelated things: in the skill writer's or the record-landing workflow's rules. Each entry goes to its right home, grouped by topic. One pass of resorting and ordering, over both the ledger and the FACTS entries.
- 20:0x **His decision on the revival part: the orientation stays a small part that every worker reads whole, and Astra's admission test must be in the writer's instructions and guard against unchecked growth.** His words: "orientation kept as a small part that every worker reads whole. Does the skill writing part correctly encode what Astra suggested as a test for when it can enter the orientation? That must be in the writer's instructions and guard against unchecked growth." He chose it over the on-demand form of 2026-10-08. For the orientation workflow's briefs (`explorations/coordinator/tools/orientation/`) and `fortress-repo`'s `SKILL.md`, "The parts". The part is 34.5K characters against the tool's budget of 8K to 12K.

## Held in chat (2026-11-24)

- 09:4x **For analysis, the coordinator's own entry, beside the lines of 11-23 on P-103 and on `Byte(v.asZZ32)`:** it defended the boot note's rule to him with a premise that it had not checked, that after a process stop it resumes from the note, though the `cloud-container` skill's core in its context, the `coordinator` skill's glossary and the boot note's own record of last night's restarts all said that the session goes on with its context. It looked up the rule's words and not the fact under its defence, and opened the stops part only after he contradicted it. His question: "why didn't you consult it before you were trying to reason about it?"

## Held in chat (2026-11-23)

- 12:5x to 13:2x **For analysis, at his words "You're gaslighting me" and "I really hate when you're gaslighting me!":** on `Byte(v.asZZ32)` the coordinator set his memory against the record's wording ("read as values ... `ZZ`") and gave "what each side got right", where the record had lost his intent of 11-09, constant folding with no method invocation; the rule "take neither side" was applied as a defence of the record's words. The same shape as item 513 on 11-17. His decisions that followed are in P-174 and P-165 (rewritten at 15:0x). To analyse beside the process review's dead end 3 (copies that drift).

## Held from his page comments on the page of `fortress-repo` changes, version 32 (2026-11-22 and 2026-11-23)

His reading, in chat at 08:3x UTC on 11-23: "I read until, but not including change 42." He sent no comment to Claude, "to batch your reading". The threads are on the page, not activated, so the answers go in chat.

- 06:19 on 11-22, change 39 (a type without its own `=` compares by `SEQV`): "Mostly LGTM." Walk's tuple comparison should work on tuples of any length, as the specification defines it (R-923), so that the caveats go and the skill gets simpler: "This is a signal where we should focus impl. energy: increase language coherence."

## Held from his page comments on the page of skill drafts, version 27 (2026-11-17)

The page of skill drafts (https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr , version 27) held the landed items 34 to 37 and drafts 38 to 40. Only the comment of 06:25 was sent to Claude; the other three threads are open and not sent to Claude, so no reply can go on them.

- 06:23 **On draft 39 (the default of an ask):** "LGTM, but I worry about the second cut sentence. Was this due to lack of space? Because it now doesn't explain the thing about when things move between interpreter and compiled path, which seemed important to me. And generally, like, are all the changes going only into the main skill and nothing goes into the sections? That doesn't seem right. It seems like a recipe for oversized skills MD. No action right now, but put it on a held list that we need to review the skill evolution. Like, what is the distribution of instructions between the router, skill MD, and the subpages? Because I guess we have a major imbalance on our hands here that needs an intervention later on." The second cut is the definition ", the move of the compiled path onto the interpreter's library," in the sentence "Say whether the path to the switch-over needs its answer"; the writer cut it to pay for the draft's added words, since the task said that `SKILL.md` must not grow. The coordinator's reading, not his words: a yes to the draft's new sentence on the default, with the definition kept. **Held at his word, no action now: a review of the skills' evolution, the distribution of their instructions between the router, `SKILL.md` and the parts.**

## Held from his page comments on the answers page (2026-11-16)

The page is the answers to his specification notes 3 to 15 (https://claude.ai/artifact/1pVL2hVUB5s6pFaKQNGXh6 ; source `explorations/coordinator/tools/spec-html/answers-2026-11-15.md`). Each comment is a thread on the page with his exact words and its answer. At 13:17 he ended the reading: "Can you take everything we discussed here into some actionable plan, and we can retire this artifact and close all these threads? I don't care about this anymore."

- 12:28 On dispatch on every argument: "how do you implement this multiple dynamic dispatch efficiently at runtime? This seems like performance nightmare to optimize correctly. Am I missing something?" Answered from a scout's reading of the compiled dispatcher and one compiled run; no note in the tree.

## Held in chat (2026-11-15)

- 23:1x His word on the blackboard letters, after a run showed that both paths refuse `x: ℤ32 = 3` ("ℤ32 is undefined": the parser reads ℤ as a letter of a name of its own, and the specification gives the double-struck letter only as the rendering of `ZZ32`): "Keep ZZ32 in the Unicode view. But I guess this is something we should implement right away when we add support for type aliases. See my Swift complex numbers Mandelbrot toy." His toy writes `typealias ℂ = ComplexNumber` (`explorations/swift-vs-fortress-explainer.md`). So the walk-through's Unicode view keeps `ZZ32`. The second sentence is a lean, in his word "I guess", not a decision: when type aliases are built (gap ledger R-18: a `type` alias stops its component on both paths), the library may declare the blackboard names, such as `ℤ32` and `ℝ64`, as aliases of the number types. For a record writer: a line beside R-18 in PLAN's parked items, with these words; no entry of his decisions.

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

- 10:39 Three asks, delegated: did the accidental Haiku 5.5 period produce the weakened export check (R-816) or the bent entries, and what was its root cause, from the evidence on file first; whether the records of this one process since the exit review, now in several folders, should be consolidated in one place; and, after the recovery, whether the coordinator's delegation has declined since the early Fable sessions, when it delegated far more. Practice delegation: let workers brief the coordinator; keep its context for high-level decisions (for the skill writer: `SKILL.md`, "The standing goal"; `delegating.md`).

## Held while he reads (2026-09-27)

Each point is a line in the coordinator's words with the UTC time of his message in the session transcript (`fe616d40`, backed up on `transcripts-blinded`), which holds his exact words: an index, not a copy. Worked through one at a time when he says he is done reading; being on this list answers nothing.

Reacting to the coordinator's account of batch 6.5b's cost and files (2026-09-29, 18:25 UTC):

- He wants to understand the tests added, e.g. why `PowChooseLcmRungE` has 50 checks; in the same message he withdrew a full review ("Maybe I don't need a full review"), so what is owed is the answer to the 50 checks.

## Smaller items he still owns

- 2026-09-21: the two noise commits on `main` (the revert `8fcca6703` of the library-route recording and its undoing `3e85b709c`, both from a misread of an autocorrected message) are left for the cleaner pass on his word ("Eh. OK"); the harness refuses the rewrite here.
- The history rewrite that drops the four verbatim transcript files from main's history: the harness's classifier refused it here; the command is in the conversation of 2026-09-20 (`git filter-branch … -- dc0bc2bd6..main`, then force-push with lease), or it waits for his planned cleaner pass that moves the whole process record to its own branch.
- Ledger R-321 (`asString` rendering), the gate's thread count, R-348 from batch 2, the class-name half of R-320 (now live work under one library).
