<!-- The record-landing workflow's check of climb batch 40's first round (run 1): each change of owed.md and each line of the writers' "Not in owed.md", pass or each failure with its class, passage, source and correction, then the failures of mech-1.md. -->

# The check of climb batch 40's record-landing, round 1

Read: `owed.md`; `record.apply`, `rows.rewrite`, `cut-only.txt`; both reports; `mech-1.md`; `git -C /home/user/fortress-landing-40 diff 954455b25 -- explorations/ ':!explorations/coordinator/PLAN-history.md'`, and PLAN-history's gained lines for the landed form and the moves' reasons; the record through `facts-extract.sh` in the worktree; the cited report sections. AT is `954455b25`.

The rows of `rows.rewrite` after row 918 (996, 1340, 1346, 1410, 1427, 1428) are not in the worktree: `ledger-clarity/apply.py` stopped at row 918 (mech-1, below). Each is checked as written in `rows.rewrite`.

## FACTS: the pass on each entry that the batch added or changed

### C1, F-53: pass
Writer none, right: the brief limits the pass to a skill pointer or an account of earlier gates, and F-53 holds neither; figures unchanged. Subject, form, direction: one subject (the distance and the count at the last landed gate), opening of one claim with no number, evidence in words, no skill named. Its account of the count stage's red faults, a revival tool's behaviour, is C104's, for the coordinator.

### C2, F-58: pass
(a) Opening now names C5's clean result and C4's and the APL program's stop; "Their vocabularies have no site of their own" moved to the body. (b) "Before, C4 had 42 sites ... and the APL program 54 on `832f7d0d91`" and the two detail sections of the earlier counts are cut to the history, whose note records the review's 41 and 52. No pointer still cites the earlier counts (`git grep` of "42 sites", "54 sites", "41 and 52" in FACTS, POSITIONS, PLAN and the queue: none). Added: the evidence sentence "Counted once each on `2bf480581b` ... no test checks it", question 4 (`c6e938ed7d` is a descendant of `2bf480581b`, so "later" holds). One subject; rows by number with symptoms (R-1346, R-1428); no skill.

### C3, F-119: fail
- **fidelity.** Passage: "At a number type that a program declares, the two `Vector` methods and the four `Matrix` operators behave as F-264 says (F-264, the operators that cast and those built by `tabulate`)." Source: the old sentence cited the compiled run, `one_library_tests/OneLibraryVectorOwnNumberScalar` ("link, run", `compile-ladder/rung-library-loaders-comprehension/SKEPTIC.md:28`), beside the walk test; F-264 cites only `tests/VectorOwnNumberScalarWalk.fss`, and its "the compiled checker accepts all these bodies" is a check, not a run. `git grep OneLibraryVectorOwnNumberScalar` finds no entry now: the compiled run of `Vector`'s two at a program's number type left the record, so question 1 does not allow the cut. Correction: add the compiled test to F-264's clause, its home (C7): "and `Vector`'s `+` and `-` with a number (`Library/FortressLibrary.fss:2809-2810`; `tests/VectorOwnNumberScalarWalk.fss`, and compiled `one_library_tests/OneLibraryVectorOwnNumberScalar`)", a citation's change; F-119's pointer then stands.
- Otherwise pass: the opening names what its claims share; added "The sixteen are ..." (moved from the opening, question 2) and the pointer (question 1); one subject; no skill.

### C4, F-123: pass
Writer none, right. One subject, opening of one claim, the compiled clause true since R-1388's fix and gated by the test it names; rows by number with symptoms; no skill.

### C5, F-143: fail
- **form.** Passage: "admits no more than it would at `BottomType` (R-663, contested)". Source: "What an entry is": a pointer "never carries a row's status, such as `NEGATIVE-VERIFIED`, which changes when the row does", and a pointer to a choice that a decision settles says whose decision it is; R-663's status is `CONTESTED` and its notes say "Unsettled". The round rewrote F-143, and the writer saw this ("Decisions not taken") and left it. Correction: "(R-663, its reading the curator's to decide)".
- Otherwise pass: the mechanism is F-476's pointer; added the R-1432 sentence, question 2; its compiled-checker clause stays in F-143 since it settles whether walk's open instance is right, the entry's own question.

### C6, F-240: pass
Writer none, right: "nothing ran beside the count stage" carries the stage's figure and changes only where the commit stage names it false; the coordinator judges it (C86). Figures unchanged. One subject, no skill.

### C7, F-264: pass
Writer none. One subject, opening of one claim; `:2809-2810` read true; no skill. It is where C3's correction adds the compiled test.

### C8, F-290: pass
Pointer "(F-475, a program that imports `File` compiles)"; the earlier counts for `File` and `FileSupport` to the history; `System`'s and `FortressAst`'s kept. Added: the pointer, question 1. One subject.

### C9, F-344: pass
The compiled clause is now "(F-123, the compiled path's names)", question 1.

### C10, F-354: fail
- **fidelity.** Passage: "At `85e5eb1568`, before the closure-table fields took one order, two cold compiles by one build, one under `-XX:hashCode=0`, differed in 3 of `CompilerBuiltin`'s 241 classes". Source: the old line, "at `85e5eb1568`, with the dispatch method's and the forwarders' one order, they differ in 3 of its 241 classes" (`compile-ladder/rung-compiled-exits-tasks/REPORT.md`, "R-996: the two compiles under the two hash modes"). The code state that bounds the measurement lost half its condition: a reader cannot tell whether dispatch and forwarder orders were fixed then. Correction: "At `85e5eb1568`, with the dispatch method's and the forwarders' one order and before the closure-table fields took one, two cold compiles ...".
- Otherwise pass: the tie sentence matches `SKEPTIC.md`, "Findings", last paragraph, and `CodeGen.java:1321` at `eaf3b4ebc` (`tabledInWrittenOrder`); question 2, and question 4 for "read in the code"; the `d06e4710e5` and `4fda056c14` figures to the history.

### C11, F-368 split into F-448: pass
Done as the brief defines it: `record.apply` holds F-368's line without the claim and F-448's with it; `facts-extract.sh 'F-368+'` lists F-369 alone, whose pointer means walk's typed literal ("F-368, walk's typed array literal"), and no PLAN, queue or row line cites F-368 for the checker's reading. F-448's added clause (question 2), the `XXXArrayLiteralElementTypeArgChecker` test (question 4; the file exists) and the detail `rung-walk-rules-triage/REPORT.md`, "9. Defects measured, each with its home" (it holds R-1410) pass. The clause sits under F-448's opening (the compiled checker's array literal). F-368's P-185 clause stays for C99.

### C12, F-378: pass
Writer none. One subject; limits by row with symptoms; no skill.

### C13, F-443: fail
- **fidelity.** Passage: "and `AnyList`'s `||` of two lists of different element types, where walk answers a list of the three elements (R-1430)". Source: R-1430: "`a || <|[\String\] "x"|>` for `a = <|[\ZZ32\] 1, 2|>`; walk answers a list of the three elements": "three" belongs to the row's example, which the entry does not give, so it reads as a property of every such call. Correction: "where walk answers one list of both lists' elements (R-1430)".
- Otherwise pass: R-1432's clause (question 2), the evidence clause and detail (question 4; the RECORD section holds both rows), R-1396's message cut to its symptom.

### C14, F-444: pass
The R-1420 limit and the arrow-type sentence are F-473's (F-473 holds both, with `OneLibraryRunLibraryFunctionValue`); one pointer, question 1.

### C15, F-450: pass
"the loaders' import of `File` compiles (F-475)" and "A copy whose loaders read no file reached the mask": history cut, meaning kept.

### C16, F-451: pass
Writer none: a citation re-mapped, `:2811` read true.

### C17, F-456: pass
Pointer to F-477, which names `Tuple⟦…⟧` and runs `array[\(ZZ32,String)\](m)`; question 1.

### C18, F-473: pass
The rows' messages cut to their symptoms; the `getNewOverloadings()` trap kept (question 2).

### C19, F-474: pass
Writer none. One subject; limits and walk's divergence by row with symptoms; no skill.

### C20, F-475: pass
Opening of one claim; the stages and the three readings to the body; added: the evidence's kind, question 4.

### C21, F-476: pass
Opening of the mechanism alone; "where both ended in `fail` and `CastError`" to the history; pointer to F-143 (question 1); evidence's kind (question 4).

### C22, F-477: pass
R-1300's cause and R-1426's message cut to symptoms; "still" cut; evidence's kind (question 4).

### C23, F-478: fail
- **direction.** Passage: "the compiled checker judges a program's operator against the library's by the No Duplicates Rule only (R-918)". Source: R-918's claim, "the compiled checker over the one library judges a program's own operator against the library's by the No Duplicates Rule only, so it accepts pairs that the Meet Rule refuses"; F-429 states the same of the checker; `owed.md` asked only walk's reason, "(F-269)". The entry restates the row's cause where its number and a few words do. Correction: "Across the library neither path refuses such a pair: not the compiled checker (R-918; F-429, the check against the implicit library), nor walk, which does not check a program's one declaration of a library operator name (F-269; R-1427)."
- Otherwise pass: the defect left the opening; "C4's own `×` ... is such a pair" kept.

### C24, F-479: pass
F-75 holds the positional rule's refusal of the sized form beside the unsized block; one pointer, question 1.

## POSITIONS: the pass on each entry that the range added or changed

### C25, P-30: pass
Cut only (words-subset: pass). Before: "The two minutes are the curator's limit for the run of all three quick programs, raised from one minute when the Fable form of C5 joined C4 and the APL program." After: "The two minutes are the curator's limit for the run of all three quick programs." What he decided (under two minutes for the three, each against its own last run), where (the commit stage's `mg-run.sh`) and what it requires are the same.

### C26, P-87: pass
Writer none. Every fact holds of the tree; his answer to item 653 in the record's register.

### C27, P-184: pass
Writer none. His decision, example, reach and own-case reason; attribution as corrected (R-1387 agrees: Jan-Willem Maessen, 2007).

### C28, P-185: pass
Before: "Walk and the compiled checker accept the same forms." After: "Walk and the compiled checker are to accept the same forms." The decision (element type alone, or the whole list that matches), its reach (array literals on both paths) and its requirement (both paths alike) are the same; the old sentence read as a false fact of the tree (F-368, R-1410). Two words, the fewest.

## FACTS and POSITIONS: other entries that state what the landing changed

### C29, F-450: fail
- **fidelity.** Passage: "where C4 stops at its model's `+`, `-` and `×` between arrays without sizes (F-58, C4's sites)". Source: F-58: "C4 has 2 distinct sites of its own: ... `FlatData` 2 (the loaders' `parseRow`), `MicroGptFlat` 0 with three declarations ... stopped". The sentence compares the copy's vocabulary, loaders and model, which read no site, with C4, and leaves out C4's two loader sites, which the copy's loader edits cleared: it says less than F-58. Correction: "where C4 has 2 sites, its loaders' `parseRow`, and stops at its model's `+`, `-` and `×` between arrays without sizes (F-58, C4's sites)".

### C30, F-429: pass
Old: "which walk reads at load (R-918)". New: "(R-918). Walk checks a unit's declarations of a library operator name against the library's at load only where the unit declares two or more of the name, and only on a cold cache (F-269, ...), so walk too loads such a pair (R-1425, R-1427)." Matches F-269 and R-1425's notes; added sentence, question 2 (a worker who reads walk's load as the Meet Rule's check), its conditions F-269's in few words.

### C31, P-88: fail
- **fidelity.** Passage: "the library serves them: its scalar-extension block, in `Library/FortressLibrary.fss`, and trait `Vector`'s own `+` and `-` with a number." Source: `record.apply`'s own note and `owed.md` C31's ground: "a `Vector` plus or minus a number on its right runs trait `Vector`'s own functional `+` and `-`"; F-119: "the vector first"; R-1342: the number-first forms answer the unsized block. "with a number" lets a reader take both orders. Correction: "trait `Vector`'s own `+` and `-` with a number on its right".
- **fidelity.** Passage: the title, "leaves `+`, `-` and `MAX` between an array and a scalar to the library's scalar-extension block", left as it was while the body now says the block and trait `Vector` serve them: the entry contradicts itself, and its title is the sentence that the tree made false. Source: the curator's rule of 2026-10-31, which the body change already uses; the writer's question for him on the title is filed nowhere. Correction: by the same rule, the fewest words: "to the library" in place of "to the library's scalar-extension block" (a cut; what he decided, that the vocabulary declares none of the six and the library serves them, where, the vocabulary, and what it requires, stay), and the report's question goes. Quote both versions in the report. If the writer still holds it for him, the question is filed with the routing (no default on record, its "Needed by").

### C32, F-480 (new, "Execution model"): fail
- **fidelity.** Passage: "So a higher thread count does not make the walk check faster." Source: `perf-probes/walk-check-time/REPORT.md`, section 5 and section 7, "For FACTS", item 2: runs at `FORTRESS_THREADS=1` and `4` only. Correction: "So the walk check is no faster at four threads than at one."
- **form.** Passage: "Its two timed steps took no longer; the pool of four ran 11 to 13 threads with CPU, with 57 to 84 s of system CPU; the cause is not known." The report names no question for it. "Its two timed steps took no longer" is kept by question 3 and "the cause is not known" by question 2; the pool's thread count and system CPU are detail for whoever looks for the cause (question 5) and stay in section 5. Likewise the seconds by thread kind in "walk's main thread and its one pool worker used 22 to 30 s of CPU, the JVM's compiler threads 20 to 31 s, and its garbage collector 2 to 4 s": question 2 keeps that the second core is the JVM's compiler threads, not the seconds. Correction: "At one thread each program kept 1.93 to 2.07 cores busy: about one core is walk's main thread and its one pool worker, and about one the JVM's compiler threads." and "Its two timed steps took no longer, and the cause is not known."
- Otherwise pass: no entry owned it (searched `FORTRESS_THREADS`, F-350, F-99, F-203); the opening joins two measurements of one question, the CPU and time of a quick program by thread count; the figures match sections 5 and 7; evidence and detail in words; no skill named; items 3 and 4 left out as `owed.md` gives.

## The gap ledger

### C33, row 1427: pass
Added: "So its repair stops C4's walk check at load until C4's arrays carry sizes (decision D, the curator's to decide)." It names the wait and the decision in words; no entry named. Not applied (mech-1).

### C34, row 918: pass
Its added sentence, "The repair refuses C4's own `×` (`explorations/run-c4/src/FlatArrays.fss:25`) until C4's arrays carry sizes (decision D, the curator's to decide).", holds the ground. The row's other rewording fails: its line under "Not in owed.md" below, and mech-1.

### C35, row 1410: pass
"Open: ..." replaced by his rule in words, with its date; "The batch's default" became the rule's element-type form; no entry named. Not applied (mech-1).

### C36, row 1340: pass
The claim names the command's path, not F-58; "cannot reach `DataC5`" replaced by "not run since R-1172's fix". Claim 271 characters. Not applied (mech-1).

### C37, row 130: pass
Applied. "holds each since R-96's fix" matches R-96's close and F-476.

### C38, row 1346: pass
F-58 replaced by the command's path. Not applied (mech-1).

### C39, row 1428: pass
The same. Not applied (mech-1).

### C40, row 996: fail
- **fidelity.** Passage: "two tables of one name, line and column keep the sets' order (`compiler/codegen/CodeGen.java:1321` at eaf3b4ebc5), which only an orphaned functional method cloned for an `opr` parameter (`:570-603`) gives: read, not run." Source: `compile-ladder/rung-compiled-generic-functional/SKEPTIC.md`, "Findings", last paragraph: "`tabledInWrittenOrder` leaves two declarations of one name, line and column in the sets' order. Only an orphaned functional method, cloned from another file's trait for an `opr` parameter (`CodeGen.java:570-603`), could be such a pair". Three changes of meaning: "two tables" for two declarations; "gives" for "could give", which asserts that such a pair exists; "from another file's trait" dropped. Correction: "two declarations of one name, line and column keep the sets' order (`CodeGen.java:1321` at eaf3b4ebc5), which only an orphaned functional method cloned from another file's trait for an `opr` parameter (`:570-603`) could give: read, not run". With the restored clause of the line below and the three tests named as "(the three `*OrderJUTest`s)", the notes are 696 characters.

### C41, row 1326: pass
Writer none: a closed row's notes keep their close.

## PLAN

### C42, PLAN.md:9 ("Runs."): pass
To climb batch 40's run 1, its times from `climb-batch-40/gate/summary.txt` (its lines name no program, the review's process finding 3), P-30's form owed before run 2's commit stage; the ladder's count is run 4's (`ladder-after-run-4.md`, 45 of 53, on `f7f7f7edc4`, committed in `16f077ee03`), run 1's the coordinator's step.

### C43, PLAN.md:10: pass

### C44, PLAN.md:11: pass

### C45, PLAN.md:12 ("Next."): fail
- **fidelity.** Passage: "the code generator's last wall of the Fable C5, R-1300, and the rows of run 2's rungs". Source: `reviews/batch-40-review.md`, its title and section 6, "C5 compiled after run 1": "wall 7 alone by composition and not yet run on the landed tree"; PLAN's own rewritten step-2 paragraph (C46) says "expected ... not yet by a run". "Next." states as fact what is an expectation. Correction: "R-1300, the wall that the Fable C5's quick check is expected to meet last (`reviews/batch-40-review.md`, section 6), and the rows of run 2's rungs".
- Otherwise pass: run 2 on run 1's landed tree, his standing go, the steps before its launch, BOOT.md for what is in flight.

### C46, PLAN.md:48: pass
Rewritten to its open part, R-1300 hedged as the review gives it; C4's and the APL program's stop by F-58.

### C47, PLAN.md:50, moved: pass
The landed form under "## Climb batch 40's landing, 2026-12-10" as the earlier landings' ("phase 4's 30th batch, landed 2026-12-10 at `eaf3b4ebc`; its review is ..."), with the bullet of what landed matching `owed.md`.

### C48, PLAN.md:51: pass
The record's current lists with finding 7's rows; run 1's routes named as routes, since run 2's amendment (C95) is not made, the reason given in the report; R-918's checker half and R-1427 named as waiting on item 634.

### C49, PLAN.md:52: pass

### C50, PLAN.md:56, moved: pass
Built: R-1172 closed by `8b04e7417`.

### C51, PLAN.md:57: pass

### C52, PLAN.md:59: pass

### C53, PLAN.md:81 (now :77): pass
Writer none; the `LOOK` line stays with `owed.md`'s reason.

### C54, PLAN.md:87 (now :83): pass
Writer none; the `LOOK` line stays with `owed.md`'s reason.

### C55, PLAN.md:87, its R-1427 clause: pass
"whose repair waits on review-queue item 634, decision D for C4, since it refuses C4's own `×` at load ... and stops the walk check".

### C56, PLAN.md:88: pass

### C57, PLAN.md:89: pass
R-1352's and R-1383's clauses cut; R-1342's open part with item 654; R-1356's ways as the coordinator's choice; C5's vocabulary sentence cut.

### C58, PLAN.md:90: pass

### C59, PLAN.md:112: pass

### C60, PLAN.md:113, moved: pass
Built by rung M, `d093e0bbef`.

### C61, PLAN.md:114: pass

### C62, PLAN.md:115: pass

### C63, PLAN.md:123: pass

### C64, PLAN.md:159, item 103: pass
Cut to the question, its two answers, "No default on record; as landed, (ii)" and "Review-queue item 634".

### C65, PLAN.md:287, moved: pass
Stale by a landed change: R-825 closed by rung Y, `8b04e7417`, and the test of its default now asserts the comprehension's elements.

### C66, PLAN.md:289: pass
Its open part, `InferUnfixedFBoundedWalk.fss:28`'s citation.

### C67, PLAN.md:353, moved: fail
- **routing.** Passage: PLAN-history, "H.worker.1 (answered by P-185; its work is on run 2's lists)"; the report, "moved, answered by P-185". Source: the routing rule, "answered, by the curator's word on that same item, cited with its time"; `owed.md` C67: "his position of 2026-12-10T15:46:38Z on item 651". Correction: "answered by his word of 2026-12-10T15:46:38Z on review-queue item 651 (P-185)".

### C68, PLAN.md:358: pass

### C69, PLAN.md:359 (Y.1): pass
Ends "Review-queue item 654."

### C70, PLAN.md:360 (Y.2), moved: pass
The review's section 3 classes it the coordinator's by its test ("a choice of implementation that no decision of his reads"), so it is no question for him and closes off his list; its ways stand on `:89`'s R-1356 clause, nothing lost.

### C71, PLAN.md:361 (Y.3): pass

### C72, PLAN.md:362 (review.1): pass

### C73, PLAN lines that stay: pass
Writer none.

## The review queue

### C74, item 634: pass
Item 103's evidence and ways joined; "Landed: fork M1's default; as landed, (ii) below. No default on record."; cost gains R-1427's and R-918's wait; home gains PLAN item 103 and the rung's "Reserved points: sites that only a model line clears" (the heading exists); its line under "Before microGPT compiles" gains the landed state; "Needed by" unchanged; not moved to (a).

### C75, item 654: fail
- **fidelity.** Passage: "Its cost: Under (b), nothing now." Source: R-1342's claim: the scalar extension at a `Vector` answers the unsized `Array[\T,ZZ32\]` for `MIN` and `MAX`, "so to the compiled checker such a result loses its size"; under (b) that stays. Correction: "Under (b), R-1342's `MIN` and `MAX` half stays open: at a `Vector` they answer an unsized array, which the compiled checker refuses where a sized `Vector` is declared."
- Otherwise pass: filed under (b), "Overloading and the Meet Rule", and under "No planned work" in (a); "No default on record"; "as landed, unsized"; "Needed by" marked as the workflow's.

### C76, item 655: pass
"No default on record"; landed (a); home names no row (C101).

### C77, item 656: pass
"No default on record"; a new group in (a) for its "Needed by"; the P1 judgement named as no decision of his. Its cost under (a), "the walk test writes its static argument", follows from way (a) itself (the call must write its static argument).

### C78, items 539, 649, 651 and 653: pass
Writer none.

## INDEX

### C79: pass
Writer none; `check-index.sh` passes.

## For the coordinator

Each of these has writer none: nothing is owed from either writer, and neither writer touched its home.

### C80, `fortress-repo` interpreter.md:154: pass
For the skill writer; the entries report lists it.

### C81, `fortress-repo` records.md:33: pass

### C82, `fortress-repo` interpreter.md:172: pass
For the skill writer; the entries report lists it.

### C83, `cloud-container` machine.md: pass
The platform's fact stays out of F-480.

### C84, the skill writer's task: pass

### C85, `tools/mg-run.sh`: pass
Named by the routing report under "Left for the coordinator".

### C86, F-240's clause: pass
F-240 unchanged, as C6 gives.

### C87, the merged-diff review's brief: pass

### C88, the gather and the coordinator's practice: pass

### C89, FACTS' growth: pass

### C90, the planner's and the record's forks: pass

### C91, the planner's probe: pass

### C92, the planner's pricing: pass

### C93, the check-ins: pass

### C94, `CLIMB-BATCH-40.md:645`: pass

### C95, run 2's amendment: pass
C48's routed sentence waits on it, as the routing report says.

### C96, a probe for run 2's D: pass
Row 996 names no probe, rightly (a row holds no plan).

### C97, F-444's limit read in the code: pass

### C98, F-456's limits read in the code: pass

### C99, walk's row for P-185: pass
F-368 keeps its P-185 clause until the row exists.

### C100, R-1356's repair: pass
Its ways stand on PLAN's library line (C57).

### C101, a row for Y.3: pass
Item 655's home says that no row holds it.

### C102, the landing's line of defaults: pass
Written by the routing writer in PLAN-history under the landing's heading: the defaults not consequential closed as landed, Q1 answered since (item 653, P-87), M1 and M.reserved.1 as item 634's.

### C103, BOOT.md: pass
Named by the routing report for the coordinator.

### C104, F-53's account of the count stage: pass

### C105, the orientation update: pass

## Not in owed.md, the entries writer

### F-58, "is open" to "is the curator's to decide": pass
Whose decision, not status; decision D is his (P-87).

### F-475, F-476, F-477, "Test(s):" to "Evidence: observed in the test(s)": pass
States the evidence's kind; meaning unchanged.

### F-448, the expected failure and its detail section: pass
They came with the moved claim (C11).

### Row 1340, the message moved from the claim to the notes: pass
Kept whole, to fit the claim's 300 characters.

### Row 918, the rewording to fit 700 characters: fail
- **fidelity.** Passage: "'Invalid overloading of OTIMES' for a group-trait copy beside a top-level `OTIMES`". Source: the row at AT: "a copy of the group trait beside a top-level `OTIMES` over two arrays, 'Invalid overloading of OTIMES'". The condition "over two arrays", the case that the row is about, is lost. Correction: "... beside a top-level `OTIMES` over two arrays" (notes 663 to 679 characters).
- The reproducer's cut prefix fails the template: mech-1, below.

### Row 996, the measurement and "no valid program reaches it" cut: fail
- **fidelity.** Passage: "`PLACE_ORDER` compares absolute file names, so a program-library tie follows the disk layout." Source: the row at AT: "...follows the disk layout; no valid program reaches it." The cut drops the limit, so the tie reads as one that programs meet; the history is no home for a limit that stays true. Correction: restore "; no valid program reaches it", fitting 700 characters as C40's correction says. The `85e5eb1568` measurement's cut passes: F-354 keeps it with its bound.

## Not in owed.md, the routing writer

### PLAN.md:46, moved as built: pass
Built: `compile-ladder/plan-39/probes/ladder-after-run-4.md`, `16f077ee03` (45 of 53 on `f7f7f7edc4`). Its last sentence, his words of 19:4x and 19:5x UTC on 2026-12-08, bound "the batch", climb batch 39, which landed; the phase paragraph keeps the 19:4x word on timing against Java.

### PLAN.md:189, judge-gate.3: pass
Stale: the script's last change is `554283d4cc`, climb batch 40's run 1 spliced (`git log -- explorations/coordinator/climb-batch-workflow.js`); the item stays not built.

### PLAN.md:44, step 2's first paragraph, left: fail
- **routing.** Passage: PLAN.md:44 ends "... (`coordinator/CLIMB-BATCH-39.md`; `coordinator/array-discussion-2026-12-08.md`, "Related state"):", a colon that introduces nothing since the round moved `:46`; the report: "I left it as it is, since no change names it". Source: the routing rule, which moves an item that the pass finds stale; climb batch 39, whose target the paragraph names, landed at `f7f7f7edc`. Correction: end the paragraph with a period; and cut it to step 2's frame, its title and his word of 18:1x UTC on 2026-12-07, moving the rest, climb batch 39's target of seven rows, to PLAN-history under the landing's heading as built by that landing.

## The failures of mech-1.md

- ledger-clarity/apply.py rows.rewrite, FAIL: row 918's reproducer `tests/NumberOpenTraitPlusBesideArrayWalk.fss` is no path from the repository root and no test name; the entries writer cut its `ProjectFortress/` prefix to fit the row ("Not in owed.md", row 918), so apply.py stopped after row 130 and rows 996, 1340, 1346, 1410, 1427 and 1428 (C40, C36, C38, C35, C33, C39) are not in the worktree. Belongs to row 918's rewording beside C34. Correction: `ProjectFortress/tests/NumberOpenTraitPlusBesideArrayWalk.fss` (row 1153 to 1169 characters, 1185 with "over two arrays").
- words-subset.py on every POSITIONS line, exit 1: information, not a failure; P-88 and P-185 are not cut-only and are judged under C31 and C28.
- plan-moves.py's two `LOOK` lines, PLAN.md:77 (Q-walk) and :83 (Walk): each stays with `owed.md`'s reason (C53, C54); no `DONE` line.
