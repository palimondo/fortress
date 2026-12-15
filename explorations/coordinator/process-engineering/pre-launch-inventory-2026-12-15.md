# The pre-launch inventory of 2026-12-15

For the coordinating session, at the curator's word of ~16:1x UTC (`coordinator/BOOT.md`, "In flight, 2026-12-15 afternoon: the pre-launch inventory"). Read at `main` `fe3a8c5a72`. Paths are under `explorations/` unless they start otherwise; times are UTC.

Read: `coordinator/BOOT.md`; `coordinator/HELD.md`; `coordinator/review-queue.md`, "When each item is needed" and each open item's text; `coordinator/PLAN.md`, "Where we stand", phases 4 to 6 and "Pavol's answers"; `representation-design/00-rungs.md`; `coordinator/process-engineering/boot-gap-2026-12-15.md`, sections 5 and 6; `reviews/batch-41-review.md`, "The steps due before the next launch". Checked where they point: the batch script (`coordinator/climb-batch-workflow.js`), FACTS F-354, F-491 and F-508, the frames report's "Rules for the skills", the pipeline draft (`tmp/skill-writer/draft-principles-pipeline.md`), P-37's history block, `git worktree list`. Nothing changed but this file.

The queue holds 42 open items. Its bucket counts match the items.

## 1. The ordered ask list

The coordinator puts these one at a time, in this order. The planner runs after group A is answered, at his word.

### A. Before the planner runs: these gate the launch

1. **His principles review.** One message that lists ten lines, one subject seen as a whole (BOOT.md:18, :51). The lines are the nine candidates at HELD.md:13-17, :29, :33, :35 and :37, and P-193's wording (HELD.md:18). Item 160, the pipeline draft, goes beside them as their mechanism, not as a candidate. At each yes, an Opus writer lands the entry in POSITIONS before the planner runs.
   - Why first: his gate of ~07:5x 12-14, "We will review it before we launch", and "so that we end up with a set of principles in positions when we are launching" (HELD.md:11). Two candidates shape B0's own briefs: K1's test-first form (HELD.md:16) and the skeptic's guard (HELD.md:33).
2. **Item 672: R-1484 fixed first, or its four `RangeInternals` classes excluded from the byte check.** Default on record: excluded. That is the rung table's, not his word.
   - Why here: F-354's exception covers every byte oracle on the one library, not only F1477a's. K1's oracle in B0 compiles the one library (00-rungs.md:27), so B0 is the first rung to apply the exclusion. "Fix first" puts a rung before B0.
3. **Item 675 (A1): confirm the default.** The element type's zero where it has one; a catchable raise where it has none.
   - Why here: S1 in B1 builds it (00-rungs.md:43). His word of 08:50 12-14 asks only a confirmation. B0 does not need it; the planner of B1 does.
4. **Items 663, 664 and 666, then 665, 667, 668 and 669: the harvest, one at a time.** No default is on record for any of them.
   - Why here: his words of 15:49 12-15, "This was promised to me that when we will be planning now you will be putting the questions" (boot-gap report, 2.1, item 11). BOOT.md:52 also puts them "before the planner places phase 4's riding rungs".
   - By rung need, only 663, 664 and 666 touch planned work. They decide whether `library_tests/ShiftTest.fss`, `ShiftTest2.fss`, `AverageTest.fss` and `compiler_tests/IntSemanticsRungB.fss:155` move to the one library as written or respelled, and a riding rung meets that question. So those three go first.
   - No batch holds the deletion rung (BOOT.md:56).

### B. Notes the planner folds in: no answer needed

5. **P-189's rename (R-1473), a rung of B1.** Decided (P-189; PLAN.md:54).
6. **The monitor unwired before B0's gate runs.** His strike of 18:31 12-14 stands, but the script still runs the monitor at gate step 9 (`coordinator/climb-batch-workflow.js:745`, `:1519`, `:1541`). BOOT.md:17 says the unwiring "rides the first batch", and BOOT.md:55 puts it in B1. B0 is the first batch.
7. **The riding switch rungs from B1 on.** B0 is K1 alone (00-rungs.md:16, :108). They carry probe X's four defaults (00-rungs.md:78). R-797 lands one batch before the respelling of R-348's saturating lines (PLAN.md:62). The four harvest tests above stay out until 663, 664 and 666 are answered.
8. **K1's brief carries three things.** The rule that a jar comparison across two trees replaces the trees' paths first (the frames report, "Rules for the skills"; no skill holds it yet). R-1484's exclusion, or item 672's answer. The P-102 test-first form.
9. **Item 676 (A3) rides C2a's brief in B2.** C2a is the first rung that the rung table marks as awaiting A3 (00-rungs.md:49).

### C. Offered now, deferrable: these can wait

10. **The verifier discussion: items 670, 671 and 673, and 672 if he defers it.** F1477 is placed in B2; its earliest batch is B1 (00-rungs.md:52, :132).
    - Why first in this group: his words of 08:3x 12-14, "Seems like it must be confronted now" (HELD.md:41). It is also the one deferrable group that can change B1: if he wants F1477a sooner, 670 and 671 move before the planner.
11. **The form of a check-in's reply during a batch.** Held as a question to him since 12-07 17:3x (HELD.md:73). B0's check-ins meet it, and it takes one line.
12. **P-37's new words, for his confirmation.** The coordinator took the boot-gap report's question 1 itself at 16:07 (P-37's history block: "at the coordinator's decision"). The report said the change "goes to him first".
13. **Where the three pinning programs go** (section 7, question 2).
14. **Item 658.** No rung of B0 or B1 changes `mul`'s leaf or measures the knob.
15. **A4.** It has no queue item; it waits in the rung table's "Awaits" column, first at C7a in B5.
16. **Item 524**, the Java baseline. No batch needs it.
17. **The names bucket: 281 (which settles 21), 35, 30 and 212.** They wait for the names rung, the switch itself, which no batch holds.
18. **Items 652 and 656, for the checker rungs.** Item 660 stays parked at his word: no ask until he calls for it.
19. **Item 232**, for Q-walk, after the switch.
20. **The six stale "Before microGPT compiles" items.**
    - 6, 60 and 325 wait for the dispatcher and R-546, which no batch holds.
    - 37, 545 and 626 are array forks. They go only after he says he has the picture (HELD.md:45). L4a (B6) and V7 (B7) need 626.
21. **The skill-writer pile:** the boot-gap report's six rules and item 160's words, on the page of skill drafts. Nothing in them gates the launch. Rule 2 is best in place before B0's landing.
22. **No planned work:** items 215, 219, 224, 236, 403, 552, 621, 625, 627, 654, 655 and 674; the morning's measurement defaults; the page worker's two defaults.
23. **The owed reports and answers of section 5,** as one list when he asks what is owed.

## 2. The inventory, by verdict

### 2.1 Gates the launch

**The principle candidates.** Their home is the held list (HELD.md:9-18, and four lines under "Held in chat (2026-12-14)"); his gate is at HELD.md:11. The default for each: the line as held goes to POSITIONS by an Opus writer at his yes. Verdict for each: gates the launch, by his word.

- HELD.md:13, ~07:5x 12-14. The path is pinned by benchmark programs with asserted values. Needed by: every batch's workers, and the three pinning programs of PLAN.md:134, which no batch holds.
- HELD.md:14, ~07:5x. Consolidate before complicating. Needed by: B0 (K1) and B1 (C1, K2 to K4), the table's first consolidations.
- HELD.md:15, 12-14; the coordinator's phrasing, which he engaged with. Behaviour follows the type, never the representation. Needed by: S1 (B1), whose A1 default rests on it (00-rungs.md:43).
- HELD.md:16, ~09:0x; the coordinator's determination under P-102. A pure consolidation rung is tested first by a JUnit test of its new function, and the byte oracle proves that nothing else changed. Needed by: K1 (B0), K2 to K4 (B1) and K5 (B2). The rung table already carries it, marked as the coordinator's (00-rungs.md:32).
- HELD.md:17, 19:00. The November-17th lesson: the test for any instrument is "does catching it move microGPT compiled and fast?". Needed by: the planner's choices. B0 and B1 add no instrument.
- HELD.md:18. P-193's wording: landed (`4a52baa61f`), and "his review of its wording stands open like the other candidates'". Needed by: every representation rung. BOOT.md:51's candidate list leaves it out.
- HELD.md:29, 15:42. Measurement robustness comes from the system's design. Needed by: the first measurement rung (C2a, B2) and the later suite design.
- HELD.md:33, ~11:5x. compiler.md teaches the architecture as it lands, and the skeptic guards the decision sites. Needed by: B0's and C1's landings, and every representation batch's skeptic prompt. It is also a planner item (section 4).
- HELD.md:35, 11:08. Micro-benchmarks now, scaling benchmarks later. Needed by: the later suite design and the measurement rungs.
- HELD.md:37, 11:00. The performance suite rests on written-down method, never folklore. Needed by: the same.
- BOOT.md:51 says the candidates are in the "held list, first section". Five of the ten lines are elsewhere: HELD.md:18, and :29, :33, :35 and :37 under "Held in chat (2026-12-14)". The first section is now 12-15's (HELD.md:5-7).

**Queue items.**
- **Item 672** ("Before rung F1477"). R-1484 fixed first, or its four classes excluded. Default: excluded, the rung table's (00-rungs.md:33), not his word.
  - Needed by: every one-library byte oracle, by F-354's exception. That is K1 in B0 first, then C1 and K2 to K4 in B1, K5 in B2 and F1477a in B2.
  - Verdict: gates the launch, softly. B0 can run on the recorded default, but the item is consequential and B0 applies it first.
- **Item 675** ("Before rung S1 lands"). A1. Default: zero where the type has one, a catchable raise where not; the coordinator's derivation, cleared at `dfcbdb39b4`.
  - Needed by: S1 in B1.
  - Verdict: gates B1's launch. Needed before the planner only if he plans B1 with B0.
- **Items 663 to 669** ("Before the prelude's deletion rung"). Each asks to carry the design or decline it. No default on record for any.
  - 663: the shifts `<<`, `>>` and `<<<` (H10), with R-381 and R-383. Its tests: `ShiftTest`, `ShiftTest2` and `IntSemanticsRungB:155`.
  - 664: `floorAverage` and `ceilingAverage` (H11). Its test: `AverageTest`.
  - 665: `MINNUMMAX` and `MINMAXNUM` (H13). No test uses them.
  - 666: the constants `ZZ32_MIN` to `NN64_MAX` (H14). Its test: `AverageTest`.
  - 667: `IntegerDomainError` (H17). No test uses it.
  - 668: the character-category names (H15). No test uses them.
  - 669: `String`'s `backto`, `before` and `lastIndexOf` (H16). No test uses them.
  - Needed by: the deletion rung, which no batch holds and which is not a riding rung (BOOT.md:56). 663, 664 and 666 also bear on the riding rung that moves those tests.
  - Verdict: gates the launch, by his 15:49 expectation and BOOT.md:52. By rung need alone, they can wait if the planner keeps the four tests out.

### 2.2 Rides the batch

- **R-1473, P-189's rename** (PLAN.md:54). Decided. Rides B1.
- **The monitor's unwiring** (BOOT.md:17, :55; HELD.md:19). His strike stands. The script still wires the monitor (`climb-batch-workflow.js:745`, `:1519`). Rides B0's launch: edit the script before B0 launches, since a script change is made when no batch is being spliced or launched (PLAN, "Work that can start now"). Otherwise B0's gate runs the struck monitor.
- **The riding switch rungs** (00-rungs.md:78; F-522). Probe X's four defaults are confirmed. They ride from B1 as filler; B0 is K1 alone by the coordinator's determination. A riding rung that changes a declaration of a row beside it, such as the foreign tables of SA and K5, goes in another batch.
- **R-797, the saturating operators' rung** (P-73; PLAN.md:62, moved there at `a47a497cee`). It is a riding-rung candidate that no batch holds. It must land in a batch before the one that respells R-348's ~65 saturating lines, so B1 at the earliest. The planner checks its `builtinPrimitive` bindings against SA's foreign-table readings (B1) and K5's `BuiltinPrimitiveRewriter` (B2).
- **K1's brief:** the jar path-replacement rule (frames report, `perf-probes/frames-probe/REPORT.md:302`; queued for the skill writer at BOOT.md:63, and in no skill today, checked by grep); R-1484's exclusion; the P-102 test-first form.
- **Item 676 (A3).** Rides C2a's brief in B2. The item's "Needed by" names C2b and L4b only (section 3).
- **F1477a's brief:** the update of compiler.md:101 when the rung lands (BOOT.md:63). B2.
- **The forward rule:** each manifest classes every rung by phase, and the landing appends the landed rungs to rungs.csv (BOOT.md:32). It is not wired: only `coordinator/tools/revival-page/` reads rungs.csv. The planner wires it.

### 2.3 Can wait

- **Item 670** (F1477). Raise the class-file version now, and how wide. No default. It decides F1477b (51 everywhere), a per-class second rung, or F1477a alone. F1477a lands under every way. Placed in B2, earliest B1. At 51, F1477b's gate still runs `testSystem`, misc, `testSpecData`, the atomic runs and microGPT.
- **Item 671** (F1477). May the frames model load classes? No default. It decides F1477a's model: as ASM loads, or the no-load registry (F1477c and F1477d, 2 to 3 rungs more), or the first now and the second when a step needs it. B2.
- **Item 673** (F1477's bucket). Compact object headers. Default: name the flag in every timing now; adopt it and take the baselines again at the first measurement rung, under a method that he approves.
  - It decides no F1477 rung. It decides the method of the first measurement rung, C2a in B2.
  - B0 and B1 hold no timing rung, so nothing carries the default yet.
  - BOOT.md:50 says "the first batch's measurement rung", but B0 has none.
  - Whether "name the flag" counts as a timing rule under his 16:40 strike belongs to the ask.
- **Item 658** ("Before the rung that changes `mul`'s leaf"). What N means for `mul`. Default: (a), as rung G landed it.
  - No rung of B0 or B1 changes the leaf or measures the knob: none of K1, C1, S1, SA and K2 to K4 changes `mul` (SA changes the array store's api, not the product), and P-189's rename touches `SYMMETRIC_PARTIAL` only.
  - The nearest rungs are L4a (B6), which measures the store's question on C4 and C5, and V7 (B7), whose "product's leaf reads through it". PLAN.md:139's knob measurement has no batch.
  - Can wait.
- **Item 660** ("Before the rung that takes R-1469's repair"). Parked at his word of 12-13. Default: (a). For the knob, no default. The tabulate pinning program's cross-path half is an XXX test until it is answered, so nothing gates. Can wait; no ask.
- **Item 652** ("Before the checker rung that takes R-1348 and R-834"). Default: as built. No batch holds that rung. Can wait, unless the planner takes R-834 or R-1348 as filler.
- **Item 656** ("Before the checker rung that takes R-1432"). No default. No batch. Can wait.
- **Items 21 and 281** ("Before the switch-over"). Withdraw P-75 (default: withdraw); it reverses his decision, so it is his. 21 (default: not built) is settled by 281. Needed by the names rung. Can wait.
- **Item 30.** Way 4a. Default: as built. Needed by the names rung. Can wait.
- **Item 35.** R-446. No default. Needed by the names rung. Can wait.
- **Item 212.** The `Containment` mixins. Default: widened, as built. Can wait.
- **Item 232** (Q-walk). Default: as P-12 reads. After the switch. Can wait.
- **Items 6, 37, 60, 325, 545 and 626** ("Before microGPT compiles"). The bucket is stale; each item's real need is in section 3. All can wait. 37, 545 and 626 are also behind his rule of 12-13 20:1x: no array fork ask until he says he has the picture (HELD.md:45; his reading of the Arrays page, version 12, is open, BOOT.md:73).
- **Item 676 (A3).** Rides C2a's brief (B2). Can wait for B0 and B1.
- **Item 524** ("Before microGPT runs fast"). Default: the scalar program. Needed by the timing against Java; no batch. Can wait.
- **A4** (BOOT.md:61; PLAN.md:133). Racing writes that tear a multi-slot element. No queue item; no default in the files read. Needed by C7a (B5), L4b (B8) and S4b (B9). Can wait.
- **Item 160, the principles-pipeline draft** (page of skill drafts; BOOT.md:16, :18). Default: nothing lands before his yes to its words.
  - His instruction says the review covers decisions "that would help workers make the right choice", and "The instruction itself also goes to the skill writer" (HELD.md:11). The candidates gate; the pipeline's words do not.
  - BOOT.md:51 bundles the draft into the review. Its own open point, one message or one ask per candidate (the draft, "Open points"), is answered by how he takes the review.
  - Can wait.
- **The boot-gap report's six rules** (section 5; BOOT.md:33). These are coordinator-skill rules, each waiting for his yes to its exact words. None helps a worker's choice, so his gate does not cover them. None gates the launch. Rule 2, a landing's "Home:" line names its item and opens it, bears on B0's landing, not its launch. Can wait.
- **The boot-gap report's section 6.** Question 1, P-37: taken by the coordinator (`4bd3b99764`), so a confirmation is owed (section 7). Question 2: taken, seven items, with H18 decided by item 278 and F-426 (BOOT.md:54). Question 3: the six rules above.
- **The check-in reply form** (HELD.md:73, 12-07 17:3x, "held as a question to him"). No default beyond the skill as it stands, which this inventory did not read. Can wait, but B0's check-ins meet it.
- **The pinning programs** (PLAN.md:134). Three were queued at his word of 12-14: the 4,192 weights in an immutable array; `tabulate` from the pedigree draws; SplitMix64 and LXM. No batch holds them. Can wait (section 7, question 2).
- **The model check's set-model alarm proposal** (BOOT.md:62). It "still waits for his word". No planned work. Can wait.
- **No planned work** (the queue's own bucket):
  - 215: P-26's "unfinished text" sentence.
  - 219: P-43's reason.
  - 224: the bare `Nothing`.
  - 236: P-19's lineage files.
  - 403: a crash in the distance stage.
  - 552: an untyped parameter; R-1032 stays `CONTESTED` until he answers.
  - 621: fork K1, `self` in a `comprises` trait.
  - 625: the form of the page of `fortress-repo` changes.
  - 627: the pages' inventory.
  - 654: `MIN` and `MAX` at a sized `Vector`.
  - 655: `reverse`.
  - 674: `now.json`.
  - Each can wait. Each default is in the queue's section.

### 2.4 Information only

- **The steps due before the launch** (`reviews/batch-41-review.md:470-480`). PLAN.md:13 says they are done. Checked, step by step:
  1. Done. The record-landing ended at `0757d77a71` (12-12 13:28), and the skill update at `3c62750aa7`.
  2. Done. Item 657 was answered (a) at 02:29 12-13 (PLAN.md:9); item 662 is settled (PLAN.md:13); the draws and the grain went to item 660, parked at his word.
  3. Done. `/home/user/fortress-base41` is at `b8fccfd90d`, and `main`'s code has not changed since: `git diff b8fccfd90d..main` over `ProjectFortress`, `Library`, `bin` and `build.xml` is empty. So the base build serves B0.
  4. Done. 40, 40 and 14 (F-491; `compile-ladder/plan-42/probes/base-measures/REPORT.md`, section 2).
  5. Done. F-508: 10.81 and 10.05 ms. The ladder: 46 of 53 (PLAN.md:9).
  6. Done. `probe-sized-bounds-2026-12-12` is an ancestor of `main`; fork 8 is placed (item 661, closed; rows F8l, F8i-a and F8i-b).
  7. **Not done.** The housekeeping is in section 5.
- **The measurement defaults of 12-15** (BOOT.md:29): pure Python's 222 ms not chased; no five-round dzaima run; the schedule recorded only; the twin's spread not chased. Each default is leave-as-is, open to his objection.
- **The page worker's two defaults** (`reviews/revival-page-phases-2026-12-15.md:46-47`; boot-gap report, case 28): "since 17 November", and phase 5 done while R-538 is open. "Say if either should read differently."
- **The Arrays page, version 12** (BOOT.md:73). His reading is open. Nothing is owed to him; 37, 545 and 626 wait on it.
- **The decisions already taken that the launch uses:** NC (P-194), from B2 on; the switch-over gate (his "Agreed." of 10:16 12-14); probe X's defaults; item 319, closed; D4 (P-73); H12 and fork P0 (P-188, P-189); H18 (item 278, F-426).

## 3. The stale buckets

**"Before microGPT compiles"** (review-queue.md:15, :53-59; also PLAN.md:121, and PLAN.md:166 in "Pavol's answers"). Phase 5 has been reached since climb batch 41's landing (F-491), so the bucket names a milestone that has passed. Each item by what remains:

- **6** (the Meet Rule's closed-trait case for generic families). Stale bucket. What remains: keeping the text commits a checker rung for the function form (R-546), and no batch holds it. Reword: "Needed by: the checker rung that takes R-546; no batch holds it." In effect, no planned work.
- **37** (the element width; decisions A and D are answered). Stale bucket. What remains: the speed roadmap's `float` stage (PLAN.md:146), after the representation program, and any rung that writes microGPT's width; none is planned. Reword: "Needed by: the roadmap's `float` stage." It also carries an owed answer: his question why microGPT uses `RR64` (section 5).
- **60** (Answer 9's positional rule). Stale bucket. What remains: the dispatcher rung that receives the static return type (PLAN.md:117; P-48, R-538) and the walk rung that takes R-1271. No batch holds either. In effect, no planned work. A note of mine: C3 (B3) rebuilds the dispatch's arms, so B3's planner should check whether C3 meets the rule.
- **325** (P-78's F-bounded `SUM` and `PROD`). Stale bucket. What remains: the same dispatcher rung. No batch holds it. In effect, no planned work.
- **545** (array comprehensions, R-50). Stale bucket. Its default builds nothing, and no rung builds R-50. Genuinely no planned work.
- **626** (C4's layout and the vocabulary's move). Stale bucket, still gating later work. His words tie it to "when we start working on compiled arrays", which is the representation program now. V7 (B7) builds the views protocol, which is C4's one-vector-with-views layout, and L4a (B6) measures on C4. Reword: "Needed by: L4a's measurement on C4 (B6) and V7, the views protocol (B7)."

**Other "Needed by" lines that name the wrong rung:**
- **Item 672** names F1477 (B2). The exclusion governs K1's oracle in B0 first (F-354; 00-rungs.md:27, :33). Reword: "Needed by: the first one-library byte oracle, K1 in B0, and every consolidation rung after it."
- **Item 676** names C2b (B3) and L4b. The rung table's C2a (B2) awaits A3 for its measurement first (00-rungs.md:49; PLAN.md:133). Reword it to name C2a.
- **Item 673**'s default says "the first batch's measurement rung" (BOOT.md:50); B0 has none. The item's own line, "the first measurement rung of the representation batches", is right, and by the table that is C2a (B2).

**"Before the switch-over"** (items 21, 30, 35, 212 and 281). Phase 4 is finished in spirit (PLAN.md:11). What remains is the names rung, the switch itself (PLAN.md:62), with the deletion last. Reword the bucket: "Before the names rung (the switch itself; PLAN phase 4, step 4)". PLAN's "Pavol's answers" files item 30 under "Before microGPT compiles, with the array work" (PLAN.md:166-169), while the queue files it under "Before the switch-over". The two disagree.

**PLAN lines that carry asks with no open item, or a stale ask:**
- PLAN.md:69, the device that prints a tuple compiled: "Asked", but its item 190 is closed. The default is the judgement's. Needed by the names rung. It has no queue item, the boot-gap report's shape.
- PLAN.md:70, `CompilerSystem`: "Asked ... (review-queue item 319)". Item 319 was settled on 12-08, and the rung table says it is closed (00-rungs.md:78). The line is stale.
- PLAN.md:111, C5's form. It waits for "his answers to the Fable report's six questions (section 12) ... and the library candidate's design for P-27" "before this phase picks the form that compiles". Phase 5 is reached with all three programs compiling, and these asks have no queue item (grep finds none). The bucket is stale, and the asks are carried as prose only.
- PLAN.md:120, the coordinator's default of "a review of ways for reflection on the compiled path" "after microGPT compiles". Its trigger has fired, and no agenda line carries it.

**A4** has its home in the rung table's "Awaits" column only (BOOT.md:61), with no queue item, against the skill's rule that a question's home is its queue item (boot-gap report, section 4, `SKILL.md:238`).

## 4. The planner's checklist

From BOOT.md:55-56 (agenda step 4), BOOT.md:31-33 ("Owed still"), BOOT.md:60 and :63, the held list, and the checks above.

1. **Launch at his word only.** He says when the planner runs (HELD.md:67, PLAN.md:135). Put no launch ask while he discusses a subject.
2. **Plan from PLAN phase 6 and `00-rungs.md`.**
   - B0 is K1 alone.
   - B1 is C1, S1, SA, K2, K3 and K4, with P-189's rename (R-1473) and the riding switch rungs as filler.
   - NC (P-194) goes in B2 or later. F1477 is in B2 unless his verifier answers move it.
3. **Unwire the monitor before B0's gate:** remove gate step 9's invocation from `climb-batch-workflow.js` (`:745`, `:1519`, `:1541`) and retire `tools/library-monitor/`. His strike of 18:31 12-14 stands; B0 is the first batch.
4. **The skeptic drift check** goes into the representation batches' skeptic prompts (HELD.md:33). The skeptic names each place where the rung's diff adds or widens a choice of representation or layout. Before C1 that must be a site that the design documents name; after C1, the one table; anything else is a finding that the rung fixes. The script's skeptic prompt has no such check today (grep). The batch review's decision-site check (`.claude/skills/coordinator/references/batch.md:105`) is the post-batch reviewer's, not the skeptic's.
5. **The compiler.md architecture task, at B0's and C1's landings** (HELD.md:33). The passage lands with the rung that makes it true. At B0: flatten is one function. At C1: representations live in the one table, and a new representation decision site outside it is a defect.
6. **Each measurement rung's timing method goes to him before it runs** (his strike of 16:40 12-14; BOOT.md:60). B0 and B1 hold none. If the planner adds one, such as the knob's value or a pinning program's timing, its method goes to him first. Item 673 (the flag) and item 676 (the twin criterion) ride the first one, C2a in B2.
7. **The spend arithmetic.** Run `coordinator/tools/spend.py` before the launch ask. Size the batch against the remaining quota and the weekly reset, and tell him the arithmetic with the launch ask. The last figures on record, at ~19:2x 12-14: all-models 64 %, Fable 39 %. His threshold had been about 40 % all-models at a launch (BOOT.md:55). A check-in starts at the weekly reset, 10:00 UTC (HELD.md:140).
8. **The manifest classes every rung by phase** (0 to 6, 2b, process), **and the landing appends the landed rungs to `process-engineering/record-growth/rungs.csv`** (BOOT.md:32). Count a batch's rungs from its record's landed list, never from its brief (BOOT.md:63). Neither is wired today.
9. **The riding rungs.**
   - R-797's rung (P-73) lands one batch before the respelling of R-348's lines (PLAN.md:62); B1 at the earliest.
   - `ShiftTest`, `ShiftTest2`, `AverageTest` and `IntSemanticsRungB:155` stay out until items 663, 664 and 666 are answered.
   - A riding rung keeps the batch rules against its batch's rows: the foreign tables (SA, K5) and `BuiltinPrimitiveRewriter` (K5).
10. **K1's oracle.**
    - Replace the trees' paths before comparing jars (frames report, `:302`).
    - Exclude R-1484's four classes, or follow item 672's answer.
    - The `Fail over` lists must be equal: today, F-521's seven classes.
    - The base build is `/home/user/fortress-base41`; its code equals `main`'s.
11. **Filler from PLAN's "Beside the steps" lists:** take no row that waits on an open item. Those rows: R-1348 and R-834 (item 652), R-1432 (656), R-1469 (660), R-1271 (60), R-546 (6), R-446 (35), R-1342's `MIN` and `MAX` half (654), R-1032 (552).
12. **The pinning programs:** place them if he answers section 7's question 2.
13. **F1477a's brief, when it is planned:** update compiler.md:101 (BOOT.md:63), with the byte oracle's 8 classes expected to differ and the stamped count of 887.
14. **Housekeeping before the trees for B0 are seeded:** the leftover worktrees of section 5 take about 22 GB.

## 5. Undelivered promises found

Each is a report, an answer or a step that BOOT.md, HELD.md or a file they point to promises him. None of these files records its delivery.

**From the boot note:**
- BOOT.md:63. "Owed: R-343's claim and class; the judge's three held changes of climb batch 40b's landing (F-487, F-58, F-450); the skill-writer points from 40b."
- BOOT.md:62. "For analysis, held": the claimed-not-done pattern (HELD.md:23); the monitor's attribution fault (HELD.md:19); the history tool left unused (HELD.md:20); the day's register failures (HELD.md:21). No analysis is on file.
- BOOT.md:33. The six boot-gap rules are not yet on the page of skill drafts.
- BOOT.md:32. The forward rule on rungs.csv is not yet wired.
- The queue, item 37's cost line: "His own question, why microGPT uses `RR64` and not `RR32`, is owed an answer; the reason on record is the Python reference's float64 values."
- Boot-gap report, question 1. P-37's change "goes to him first" (section 4, fix 9). It landed at the coordinator's decision at 16:07 12-15 (P-37's history block). His confirmation of the words is owed.
- `reviews/batch-41-review.md:480`, step 7, the housekeeping. Not done, though PLAN.md:13 says the steps are done.
  - 22 worktrees besides `main`, `fortress-base41` and `fortress-transcripts-blinded` take about 22 GB (du). Among them are the review's named trees: the 40b rung's `fortress-checker-numerals-meeting`, with its untracked `ProjectFortress/demos/tennis051707`; the four probe trees of 11 December (`fortress-p1435`, `-p1436`, `-papl`, `-pnaive`); the unboxing slices' trees, whose branches are merged; `fortress-skills-1207`.
  - `/MethodClosure.java.orig` (12-11 01:08) is still there, "which a person removes": his.
  - BOOT.md:75 lists five of the trees.

**From the held list:**
- HELD.md:161, 09-29. "What is owed is the answer to the 50 checks" of `PowChooseLcmRungE`.
- HELD.md:153, 10-28 10:39. Three delegated asks: did the Haiku 5.5 period cause R-816 or the bent entries; should this process's records be consolidated in one place; has delegation declined since the early Fable sessions.
- HELD.md:132, 11-10 16:4x. The museum exhibit of the specification's milestones, "the coordinator prepares it". "No worker launched for it this week." PLAN does not mention it.
- HELD.md:128, 11-15 23:1x. "For a record writer: a line beside R-18 in PLAN's parked items" (the blackboard aliases). PLAN has no such line (grep for `ℤ32` and "blackboard": none).
- HELD.md:98, 11-30 20:0x. His question, "Does the skill writing part correctly encode what Astra suggested as a test for when it can enter the orientation?". No answer is recorded.
- HELD.md:87-92, 12-01 05:1x. An analysis of how the specification came to point at ledger rows, a guard rule on the direction of pointers, a pass that cleans the specification, and his question whether the low-hanging fruit is exhausted.
- HELD.md:77-85, 12-01. For the review of the landing workflow: the `sources.md` points, the quiz's share of the time, and the hard look at the workflow's time and its agents.
- HELD.md:73, 12-07 17:3x. The check-in reply form, "held as a question to him". Never put.
- HELD.md:69, 12-08 07:3x. "For the analysis, that check added to those briefs": does a named open question stay open after reasoning from intent? It covers the post-batch review, the planner, the Fable check, the rung, the skeptic and the coordinator's sort.
- HELD.md:62, 12-08 17:37. "Offered: every open item in one pass, if he wants it." Awaiting his word.
- HELD.md:59, 12-11 15:48. Rule (2): a worker finds why the landing's pass missed F-358, a pilot proves the change, then every landing runs it. Its status is not recorded.
- HELD.md:52, 12-12 13:11. "For analysis: why neither the review nor the coordinator caught it", and the skill-writer words that wait for his yes.
- HELD.md:47 and :51, 12-13 00:1x and 12-12 15:5x. For the skill writer and for analysis.
- HELD.md:7, 12-15 06:2x. For analysis: the letter-over-sense instance.
- Parked at his word, not owed now: the suite's design review (BOOT.md:60; boot-gap report, case 21); the review of the skills' evolution (HELD.md:118).
- His own items (HELD.md:165-167): the two noise commits, the history rewrite, R-321, the gate's thread count, R-348 from batch 2, and R-320's class-name half.

## 6. Rules for the skills

Proposals for the `coordinator` skill. Each touches the queue or the boot note, so each waits for his yes to its exact words.

1. **An item's "Needed by" names the earliest rung in the rung table that meets its question, not the rung that it was asked about.** Evidence: item 672 names F1477 (B2), while K1's oracle in B0 applies its exclusion first (F-354). Item 676 names C2b and L4b, while C2a (B2) awaits A3 first (00-rungs.md:49).
2. **When a phase is reached, the landing moves each item of its "Before <phase>" bucket to the work that still needs it.** Evidence: items 6, 37, 60, 325, 545 and 626 still sit under "Before microGPT compiles" three days after F-491. PLAN.md:121 and :166 keep the same heading.
3. **The pre-launch review's list is copied from the held list whole: every line marked as a candidate, and every landed entry whose wording review the list says is open.** Evidence: BOOT.md:51 leaves out P-193's wording (HELD.md:18), and points to the "first section", which now holds none of the ten lines.
4. **A line that says a rung "rides the first batch" names the batch's letter, and a struck gate instrument is unwired before the next gate runs.** Evidence: BOOT.md:17 says "the first batch" and BOOT.md:55 says B1, while B0 is first; the monitor is still wired at `climb-batch-workflow.js:1519`.
5. **A claim that a review's "steps due before the next launch" are done names the evidence for each step, housekeeping included.** Evidence: PLAN.md:13 says they are done; step 7 is not (section 5).

## 7. Questions for the curator: decisions not taken

1. **P-37's new words** (`4bd3b99764`): his harvest gate in his exact words, carried from PLAN by the coordinator's decision on the boot-gap report's question 1, not by his yes. Does he confirm them? Default: confirm as landed.
2. **Where do the three pinning programs go?** He queued them on 12-14: the 4,192 weights loaded into an immutable array; `tabulate` from the pedigree draws with the knob forcing splits; SplitMix64 and LXM against the JDK. No batch holds them, and the first candidate says they pin the path "so that the workers cannot take shortcuts". Default, the inventory's: their correctness halves (asserted values, walk against compiled, the cross-path PRNG half an XXX test until item 660) ride B1 as filler; each timing half waits for its method to go to him (16:40).
3. **Do his decided rules that bind workers join the review as lines for POSITIONS?** Two are on the held list but outside the candidates: the 16:40 strike, no timing rules for workers and every method to him first (HELD.md:27); and the 14:1x ruling that a fixed process count is folklore (HELD.md:31). Neither is in POSITIONS (grep). His instruction covers "whenever we are deciding something that would help workers make the right choice". Default: the 16:40 strike joins the review as a decided line in his words; the 14:1x ruling stays input to the suite's design.
4. **During B0, what form does a check-in's reply take?** Held since 12-07 17:3x (HELD.md:73). Default: the coordinator skill's "Quiet times" as it stands, which this inventory did not read.
