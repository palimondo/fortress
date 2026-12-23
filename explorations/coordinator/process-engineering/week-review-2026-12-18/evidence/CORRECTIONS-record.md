<!-- The record worker's report on the week review of 2026-12-18 (w1.md to w6.md beside it): each finding whose need was a correction of POSITIONS, FACTS, HELD, the gap ledger, the representation design notes, the review notes, research/authorship.md or an evidence file, carried out or left with why; the record items owed since before the reset (BOOT.md, "Owed to the record"); the operator diamond review's rows at the coordinator's message; what would change a decision of his; and the points for the skill writer. Every quote of his was checked in the live transcript (fe616d40-…jsonl); times are UTC. -->

# Week review corrections: the record

Base: `a8f4bd61f2`. My commits: `aa688f3214` (POSITIONS, FACTS), `37c466b0bf` (HELD, the two Fable answers, the scouts' reports), `d17675df43` (the operator diamond rows), `0b8ac2c5c9` (design notes, reviews, authorship), `0725b3ba71` (the owed rows, R-18, the probes), `3510498019` (the owed facts, the Valhalla review), `dcbcd2a547` (the failed-`atomic` rows), `939da5a5e7` (HELD: one home for the model-check question). `record.py check --base a8f4bd61f2`: 0 failures before each record commit; `ledger.py landing-check a8f4bd61f2`: no finding.

## POSITIONS changes, old and new words

Each by `record.py`, its history block naming the finding and his words with their times.

- **P-29** (w5 23). Removed, as the coordinator's reading of 2026-12-17 13:22Z, told to him at 13:24 ("This one is my reading, not your words") and not answered: "C4, the flat microGPT program, is not edited for speed: microGPT runs compiled (F-491), and its speed comes from the language's general structure, not from edits of the model (P-198)." Nothing in its place. His ban of 2026-09-19 ran "until microGPT runs compiled", a condition met.
- **P-9** (the same reading). Old: "whose data layout follows Aaron Hsu's flat style of APL (P-29: C4 is not edited for speed)." New: "whose data layout follows Aaron Hsu's flat style of APL."
- **P-187** (w1 A8). Old: "The parallel random numbers stay in one library." New: "The [parallel] random numbers stay in one library." (his dictated "Perl", 2026-12-11 16:40:25).
- **P-190** (w2 R4). Removed, as the coordinator's sentence outside his yes of 2026-12-13 00:05:40 ("Good up until "So fork 8's checker table""), asked at 00:09 and not answered: "Why: the goal is a language that runs fast for any program, measured by microGPT (P-7), not an implementation tuned to the functions that microGPT calls today."
- **P-193** (w3 A4). Removed, as the coordinator's phrasing (07:32 on 12-14; held at 07:58 "marked as my phrasing you engaged, not your words"): "The invariant: behaviour follows the type, never the representation." The history note also gives his words' times, 07:22:22 and 07:29:19, for "about 06:3x to 07:1x".
- **P-195** (w5 15). Removed, as the writer's addition told to him at 06:23 on 12-17 and not answered: "It builds P-66, the integer principle: the correction is exact, so the JVM does not prevent a correct implementation here." Kept, and named in the history as the writer's reading of "this part of the specification": the round-to-nearest forms in the list. The note gives his times 06:01, 06:19 and 06:21 for "04:1x, 04:3x, 04:4x".
- **P-196** (w6 A3, w5 6). Old: "the curator decides only when: now, with the representation program, so that the table holds their `byte` and `short` kinds from its first rung, and is not first built for five kinds." New: "the curator decides only when: now, in his words "We should build them now ... and then it forces us to have the representation for those short types", so the table holds their `byte` and `short` kinds; and they do not wait for the binary words: "the small numerics should be trivial. I mean the 8 and 16 sizes for NN and ZZ. The bits will be trickier"." History: his 05:10 "This was already agreed on!" and 05:14 "fuck yes!" on 12-18. "A rung of batch 42" stays in PLAN, since an entry holds no plan.
- **P-33** (w6 B1). Added after its phase 6 sentence: "Before phase 6's optimization work, which starts with the representation program, the tree is cleaned up and brought into its best shape for that work, and the consolidation comes before it; in his words: "everything else we've been discussing here is prep work to clean up and get to the best shape for doing the optimization work, which starts with the representation. And before that, we must do the consolidation."" Quoted whole, since condensed it reads two ways (w6 B2). His rule that everything discussed belongs to batch 42 is a plan, held by PLAN.
- **P-191** (w2 R5, R3), noted, text unchanged: the template clause stands on his question of 00:28:29 on 12-13, answered yes by the coordinator; he did not answer the condensation; his times are 00:28 and 00:54, not "00:5x and 01:0x".
- **P-192** (w2 R3), noted, text unchanged: his framing is of 22:05:40, not "about 21:5x"; his words as he wrote them, for the block's cleaned quotes.
- **P-102** (w4 W4-2), noted, text unchanged: his rulings of 12-16 00:32, 00:59, 01:24 and 01:42 and the cases they cover; the general rule's wording is the Fable reader's.

## FACTS changes

- F-293 (w3 A2): "which the curator meant for the whole second library" marked as the triage's reading, not confirmed by him, with his doubt of 12:31 on 12-14.
- F-326: the NaN flaw now shown by a run, R-1530. F-502: the comment's line, `CodeGen.java:6280`.
- Added F-539 to F-547 (owed; below).

## Findings carried out, by id

- w1 A1: HELD, 12-11: a 21:57 line (his words, the 19:41 sentence); the 12-17 07:09 line names it and his question of 12-08 21:06 as earlier instances.
- w1 A3: HELD, 12-12: "15:5x" to "23:11". Kept first in its section, since the sections run newest first.
- w1 A4: `representation-design/02-loader-pass.md`, 9.1, restated from F-513 and F-514 (C2 already inlines `offset`; the plain `<` form measured; the shape test changed); `00-rungs.md`, F8l's row, the measured form.
- w1 A5: HELD, 12-12: a 09:48 to 11:17 line, the two promises and the breach.
- w1 A6: HELD, 12-11 21:24: marked overtaken (the automatic compaction of 00:33 on 12-12; his asks of 09:49 and 12:20; his question unanswered).
- w1 A8: P-187, above.
- w1 D: HELD, 12-11 15:48: both rules landed (`df2927ec45`, `d8869e320a`).
- w2 R3: P-191 and P-192 noted blocks, above.
- w2 R4: P-190, above. w2 R5: P-191, above.
- w2 R6: HELD, principle candidates: his 21:25 words of 12-13 on a concrete design.
- w2 R7: HELD, 12-17 07:39 line: his 03:39 words of 12-13 on the coordinator's tier.
- w2 R8: HELD, 12-13: the Arrays page's owed section on immutable arrays.
- w2 R9: probes `AtomicNewArrayRetained.fss`, `AtomicNewObjectRetained.fss` on both paths; rows R-1532 (walk) and R-1533 (the compiled path), wider than read: a `var` field of an object made in the block is lost too, and walk's read of it stops with a NullPointerException; `03-store-and-semantics.md` points to them.
- w2 R12: HELD, 12-13: his question on the cost of tasks at several threads, unanswered.
- w3 A2: F-293, above.
- w3 A3: `00-rungs.md`'s probe X note: the four defaults marked as the coordinator's, his "Agreed." to the recommendation, his doubt on the fourth; HELD 18:31 (12-14): the fault is the proposal, his "Agreed." quoted the clause.
- w3 A4: P-193, above; HELD's candidate line names P-193 and the removal.
- w3 A5: HELD, the November-17th line: P-198 overtakes the reading.
- w3 A7: HELD: "five" to "eleven" (F-519); the declined test-first candidate removed; 16:40's dead pointer replaced by his words and the skill line that holds the rule.
- w3 A8: HELD, 12-14 register line: his 14:19 words and the coordinator's 14:20 reason.
- w3 B3 (HELD part): HELD 11:5x: the narrowing to representations marked as the coordinator's.
- w4 W4-1 (record part): `00-rungs.md`'s A1 lines no longer "unobjected" or "cleared": his objection of 16:54 on 12-15 quoted, unanswered.
- w4 W4-2 (record part): P-102 noted.
- w4 W4-3 (HELD part): HELD, 12-15: the six boot-gap rules, for the skill writer and his yes.
- w4 W4-4: HELD: the study's "Done or stale" points removed, each checked (listed in `37c466b0bf`'s message): 12-16 01:15, 01:30, 01:34; 12-15 ~06:2x; 12-14 about 09:0x, 08:1x, about 14:1x, 10:4x, 08:3x; 12-13 00:1x; 11-30 21:0x; 11-16 12:28 with its section. Kept where a newer finding asks an edit (12-12 23:11, 12-11 21:24, 12-14 11:5x).
- w4 W4-5 (HELD part): HELD, 12-15 06:03: the phase classification rule.
- w4 W4-6: HELD, 12-15 16:36: his words.
- w4 W4-7 (HELD part): as w3 A7.
- w4 W4-9: as w3 A7.
- w4 W4-10: the two Fable answers committed (`process-engineering/evidence/held-list-loop-2026-12-16-fable-answer-1.md`, `-2.md`); HELD 00:32 and 01:24 point to them.
- w5 3: VarDotInherit re-run on the tree, R-1525.
- w5 6: P-196, by w6 A3's form.
- w5 9: HELD, principle candidates: his rule for test files (02:30 to 02:33 on 12-17).
- w5 10 (HELD part): 00:5x to 00:48, 07:2x to 07:09, 19:0x to 18:57, 19:1x to 19:00, 08:0x to 08:16; also 07:4x to 07:39.
- w5 11: HELD 08:16: settled by P-198.
- w5 15: P-195, above.
- w5 23: P-29 and P-9, above.
- w5 D: HELD 19:00 (12-17): addressed by `fortress-repo`'s rule, since `e51f0248a7`.
- w6 A1 (record part): `reviews/size-conditions-design-2026-12-18.md`, decision 1 marked answered by his 04:59 word.
- w6 A2: HELD, 12-18 01:38 (masked recipe, for the skill writer) and a principle candidate (01:48 and 01:59, consistency across the widths).
- w6 A3: P-196, above.
- w6 A6 (record part): `reviews/small-integer-conversions-2026-12-18.md` quotes his 01:48 sentence whole.
- w6 A7: `research/authorship.md:68` cites the 2026-10-31 exchange and `reviews/integer-conversions-2026-11-06.md`, section 3.2; "likely external" kept.
- w6 A8: HELD, 12-18 00:40 and 00:56 line; the scouts' reports saved, `context-scouts-2026-12-18.md` beside this file.
- w6 A11: the small-integer note lists the evidence prompts' times as sent against his UTC times; its heading and the fourth answer's header corrected to 02:30 and 02:34.
- w6 B1 (record part): P-33, above; HELD's consolidation candidate gains his 05:21 restatement.
- w6 B3 (record part): dated lines in the size-conditions and small-integer notes; the link design already carries them (`06e459fa52`).
- The coordinator's message on the operator diamond: rows R-1519 and R-1520, its draft rows as written (their runs at `059a990bb5`, whose source is HEAD's); notes on R-1486 and R-1502 that walk's refusal is a walk defect.

## Owed to the record since before the reset

- The raise-69 probe's two facts: F-539, F-540; its draft row, R-1531 (the numeral places' `static final` write), which both facts cite.
- The size-conditions design's fact: F-547, narrowed by the runs: the compiled path reads no other size condition; walk stops at load on one of a trait or object (R-1522).
- The size-conditions probe's three defects, each on a probe of mine run on the tree: R-1521 (`<=` and `>=` do not parse in a `where` clause, both paths), R-1522 (walk stops at load on a trait's or object's size condition), R-1523 (walk forms a member's types as it makes the object).
- The walk gap of its finish: a run shows it (`probes/RetCoerceGenericWalk.fss`: walk fails at a generic and at a non-generic declared return type alike; compiled prints 5, 6, 7), and it is R-387's gap, so no new row. R-387's notes are full (4 characters left), so no note either.
- The getter probe's setter defect: R-1524 (`probes/SetterObjectInherited.fss`; compiled refuses, walk runs B's setter).
- The NaN row: R-1530; F-326 cites it.
- The inventory's rows and facts: R-1526 to R-1529 (`ZZ8` to `NN16`; `ZZ128`, `NN128`; the binary chapter's types; the complex types), F-544 (the JDK's sub-word array access); its second fact is the rows.
- The Valhalla facts: F-545, F-546 (`perf-probes/valhalla-mixed/`). The overview's JDK facts: F-541 to F-543.
- R-18's stale path: rewritten to `TypeAnalyzer.scala:716`.
- F-502's citation: `CodeGen.java:6280`.
- The Valhalla review's 8-byte Boolean: a correction under its table (`reviews/valhalla-state-2026-12-14.md`): 2 bytes for a one-`boolean` class, 4 for a `short` or `char`.
- The judge's three held changes of 40b (F-487, F-58, F-450; w3 A1): already made by the passes of 12-11 21:43Z and 12-12 12:19Z (F-487's history); nothing left.

## Findings and items left, with why

- The alias TraitTable crash: no row. It shows only once an api keeps an alias declaration, which the probe's patch made; on the tree the index builder refuses the alias first (R-18), and the same patch fixes the crash.
- R-343's claim and class (w3 A1): its compiled half's cause is not traced, so its class cannot be chosen without a probe; batch 42's rung M2 takes the row.
- w2 R10: R-1356's notes are full (6 characters left), and "its fix adds a `Vector` leg" is a plan; PLAN's library line is its home (the other worker's).
- w4 W4-4's small tasks: the 16:40 strike into POSITIONS: not written, since it is a rule of the coordinator's work and `coordinator` `SKILL.md` ("The curator's role and decisions") holds it since `ee2e802658`; P-165's history: his words of 2026-11-09 are in neither the live transcript (from 12-06) nor the main session's backup parts (to 11-07, then from 12-06), so the held line stays; R-923's PLAN line and the R-18 line: PLAN's, and R-18's is overtaken by P-197.
- Times in POSITIONS histories with no attribution fault, left by the brief (histories as they are, but for attribution fixes): P-43's "01:1x" (his (c) is 01:02:24, w2 R3); P-38's "01:5x" and "02:0x" (his 01:36 and 01:38, w4 W4-8); P-73's "01:0x" and "04:0x" (00:55, 05:58), P-197's "about 08:0x" and "about 08:1x" (08:16, 08:20) (w5 10). Where I wrote a block for an entry anyway (P-191, P-192, P-193, P-195), its note gives the right times.
- Finished reports left as they are: the determinism report's missing diff (w4 W4-10), the strings review's moved line numbers (the overview's "Citations that moved"), the harvest report's H4 (w3 A2).
- `00-rungs.md`'s batch list (B0 "K1, alone", NC at B2; w4 W4-12, W4-13) and the rung table's batch column: placements that PLAN's consolidation decides; they need the same pass once it settles batch 42.
- Everything in PLAN, the review queue, `CLIMB-BATCH-42.md`, `BOOT.md` and `climb-batch-workflow.js`: the other workers'.

## To align (for the coordinator)

- Review-queue item 691 (P-29's clause) has the default "as P-29 reads, the coordinator's reading"; P-29 no longer reads so: the sentence is in its history, by the brief's rule. The item's default wants restating, or his word.
- `pages/arrays-in-fortress.html:1549` states "Behaviour follows the type, never the representation" as P-193's; the page source is not mine.
- HELD's lines moved: a text that cites HELD by line number (PLAN, `CLIMB-BATCH-42.md`) may now point to the wrong line.

## Would change a decision of his

- w4 W4-2: P-102 reworded by its reason (item 693). Not done; the noted block only.
- w4 W4-17 and w3 B2: the principles review before batch 42's launch against his go of 01:3x on 12-18 "with no further word" (item 694).
- w6 B2: reading "then the representation" as a part of batch 42 would change his order; P-33 quotes his sentence whole to keep the one reading.
- w6 C1: the size conditions' Step 3 revises P-55 (item 685).
- w6 A1: the `narrow` and `widen` way "nowhere" amends P-161 and retires P-72.
- w5 23: P-29 returned to his words; whether C4 stays unedited for speed is his (item 691).

## For the skill writer

- w1 A1, `coordinator` `SKILL.md`, "Talking to the curator" (beside "Never quote an entry's bold title as the curator's words"): say whose words are whose. His words, 21:57 UTC on 2026-12-11: "First, you seem to be putting your words into my mouth. I hate that taste."; 07:09 UTC on 2026-12-17: "Be extra careful. You are putting specification's work into my mouth. I strongly dislike the taste!!!"
- w1 A5, `coordinator` `references/batch.md`, the commit stage: another agent's timed work waits while the gate and the commit stage run. His words, 09:48 UTC on 2026-12-12: "OK, then we'll wait for until other things finish, since they are so near to being so."
- w3 B3, `climb-batch-workflow.js`, the skeptic's brief (a workflow brief, not a skill): a standing check that names each decision site a diff adds or widens. His words, 11:52 UTC on 2026-12-14: "Shouldn't the skeptic pass of the climb-batch be given guiarding and fixing this as its responsibility in the workflow prompt?"
- w4 W4-3, `coordinator` `SKILL.md`, the boot's calibration check and the asks: the six rules of `process-engineering/boot-gap-2026-12-15.md`, section 5, each for his yes. His words, 15:49 UTC on 2026-12-15: "Now, I want to make sure that I don't have to remind you of these facts."
- w4 W4-5, `coordinator` `references/batch.md`: each batch's manifest classifies its rungs by phase, and the landing appends `rungs.csv`. His words, 06:03 UTC on 2026-12-15: "when we are planning the next batch workflow, we'll going forward, we'll classify each rank as belonging to phases 4, 5, and 6". Also, with no words of his: `fortress-repo` `references/gate.md:41` (a suite whose count fell makes the gate red; since `62978c980a` the gate sums the four compiled tracks); the jar comparison's path replacement across trees (the frames report, "Rules for the skills"); a `cloud-container` note on the model picker's greying, marked "possibly".
- w4 W4-6, `coordinator` `SKILL.md`, "The standing goal": the coordinator loads the context of his decisions itself. His words, 16:36 UTC on 2026-12-15: "Okay, but this is the part where I want Fable, you, coordinator, to get all the necessary context loaded into you so that you help me make those decisions. This part is, maybe you can use delegation to get a map, but then you need to read it yourself."
- w5 8, `coordinator` `references/delegating.md`, "Which tier runs what": `xhigh` for the coordinator and every Opus worker, checked after a model change; Fable 5 beside Fable 5.1. His words, 10:01 UTC on 2026-12-17: "Switching now to `xhigh` effort, which is my default of Opus 5.5 as coordinator and workers."; 10:02: "Not needed. This is not a change, it is the standing practice and shoudl already be the case. Isn't it?"; 07:39: "Fable 5.1 or even 5, those that aren't assholes like 5.2 in being RL trained into oblivion."
- w5 10, the source maps' times: `coordinator` `references/sources.md:629` "07:2x UTC 2026-12-17" is 07:09; `fortress-repo` `references/sources.md:2166` "19:1x UTC 2026-12-17" is 19:00.
- w6 A2, `fortress-repo` (its numbers or library part): no masked recipe taught as a conversion. His words, 01:38 UTC on 2026-12-18: "I was just saying that is no way, or not a nice way to do conversions. If we would require a thing like that, I already imagine you are writing this to the Fortress repo skill as, hey, this is the way how to do this".
- w3 A1, 40b's landing points (`compile-ladder/climb-batch-40b/record-landing/diff.md`, C100 to C105): `compiler.md:88` (R-1300), `interpreter.md:45` (R-1384), `:75` (W1's forms), `:90` (R-1385), `revival-changes.md:19` (R-1425 alone), `:122` (R-1428); R-342's scope; the regression key's case 23. No words of his.
