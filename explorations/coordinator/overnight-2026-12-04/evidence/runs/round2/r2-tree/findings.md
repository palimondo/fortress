<!-- The findings that round 2 of the re-sort corrects in the chunk "r2-tree": for each entry and each held row that a landed entry carries, the sentence at issue, the right reading and its ground, from the gate checks and Fable rulings of the chunks harness, classes, export, arrays and runtime. -->

# Findings: chunk "r2-tree"

Paths are under `explorations/coordinator/overnight-2026-12-04/` unless they start at the repository's root. "Round 1's text" is the entry's line in its chunk's `runs/chunks/<chunk>/proposals.apply`; "the old line" is the entry as `main` holds it; "the line before the landing" is the entry at the parent of its chunk's apply commit.

## F-373 (landed)

- **The sentence at issue:** "The two paths answer two cases differently, and the specification settles neither: which evaluation an exit leaves where the block is evaluated again inside itself, compiled the one in which the exit's function was made (R-1042); and what an exit is after its label block has completed, compiled an uncaught `LabelExit` that ends the program (R-1041)."
- **The right reading:** the two compiled answers are the curator's to settle, and he has not decided them: "... and the specification settles neither; the curator has not decided them (R-1042, R-1041)". The line before the landing said "Three of the compiled answers were chosen as the path was built, and the curator has not decided them"; its third, R-1040, is walk's gap that the specification settles, and the landed text rightly says so.
- **Its ground:** F-373's line before `eaa08de31`; review-queue item 562 (consequential and open: "which of three answers does the compiled path keep"); R-1041 and R-1042, `CONTESTED`; `tests/runtime/gate.md`, gate 1; `judge/R07-pilot-2.md`, section 6, rule 5.

## F-374 (landed)

- **The sentence at issue:** "The cell is the batch planner's default, choice A1 of `coordinator/CLIMB-BATCH-31.md`, "Forks the batch takes"."
- **The right reading:** "..., which the curator has not decided", as the line before the landing said ("The batch's planner chose the cell as a default, and the curator has not decided it").
- **Its ground:** F-374's line before `eaa08de31`; review-queue item 578 ("F-372 to F-377 state what its rungs built"); `tests/runtime/gate.md`, gate 1 (applied since both new readers kept the owner; the form keeps the words).

## F-112 (held)

- **What is at issue:** round 1 removed the entry, on the ground that the skill holds its rule. Its claims 1, 2 and 4 are facts of the tree's test corpora, shown by a command; claim 5 is history; claim 6 points to the `fortress-repo` skill.
- **The right reading:** the entry stays, in the form: claims 1, 2 and 4 kept (the corpora cite the specification by file and section, never by line; a test names the heading, in the library chapters the trait or method entry too; the grep over the five corpora prints nothing, one bare `:400-401` left in `compiler_tests/IntLiteralWrapRepairR2.fss`); claim 5, the strip's commit, to the history; claim 6, the skill pointer, cut (no entry names a skill). Claim 3, that a rung which renames a cited section updates the citation in the same commit, is a rule of work whose owner the map left open (the coordinator's manual or the curator): it keeps its text, and the question goes to the curator.
- **Its ground:** `judge/FJ-harness.md`, section 1, "The next run of both"; `coordinator/postmortem-2026-11-24-record-regrowth/HIS-WORDS.md`, 5.3 (that the skill holds a point is no ground to cut it from a fact); `runs/chunks/harness/plan.md`, "Points that the map left open". Whether F-112 and F-162 leave FACTS is the curator's question (`QUEUE.md`, "Do F-112 and F-162 leave FACTS?"); its default, that both stay, is what this repair writes.

## F-162 (held)

- **The right reading:** the entry stays, in the form: claims 1 to 4 kept (citing the generated api listings as an independent standard is circular; the team says that the library part is generated from the API code, `Specification/structure.tex`; the build renders the listings from the `.fsi` files, by `default-libraries.tex` and `build.xml`'s `library.api.home`, and they are not in the tree; so an `.fsi` edit cites the `.fsi` line); claim 5, the skill pointer, cut.
- **Its ground:** `judge/FJ-harness.md`, section 1; `QUEUE.md`, as for F-112.

## F-283 (held)

- **The sentence at issue** (round 1's text): "P-79 keeps them running, and the skill's `tests-running.md`, "Outside the gate", says after which changes to run the driver."
- **The right reading:** "The demos run in no suite; P-79 keeps them running." No entry names a skill, and the skill's `sources.md` gives that passage's sources as F-283 and P-79: the pointer would run in a cycle.
- **Its ground:** `judge/FJ-harness.md`, "F-283, gate 4"; `tests/harness/gate.md`, "The holds"; `HIS-WORDS.md`, 5.3.

## F-23 (held)

- **The sentence at issue** (round 1's text): "The parser's `createSpan` steps back over spaces only, so a declaration that ends in `end` is unaffected (R-359, the defect and its example)."
- **The right reading:** "and", not "so": neither R-359 nor the report's D1 gives the stepping over spaces as the cause of the `end` exemption.
- **Its ground:** R-359's notes; the rung's report, D1 ("one ending in `end` is not affected"); `judge/FJ-classes.md`, "F-23, gate 5"; `runs/chunks/classes/queue.md`, item 1.

## F-235 (held)

- **The sentences at issue** (round 1's text): "Gated by `ReductionMemoJUTest`, `ExclusionMemoJUTest` and `TraitTableMemoJUTest`; the arrow memo's key is read in `scala_src/types/TypeAnalyzer.scala`, and no test gates it." and, after the arrow memo, "An answer that read the context is marked, and one that opened a size is not kept."
- **The right reading:** the arrow memo's key is gated by `compiler_tests/GenericFunctionAsValueSameNameCompiled` (the skeptic's finding on the memo), as F-365 says; and the size rule is the first three memos': "The first three mark an answer that read the context, and keep none that opened a size." The arrow memo's code checks no opened size (`walkArrowType` keeps every answer). F-365's claim 7 comes in (plan head, "Givers").
- **Its ground:** `compile-ladder/rung-static-argument-inferred/SKEPTIC.md`, its finding on the memo ("Taken: (b), with the memo's key"); F-365's landed line; `tests/export/gate.md`, gate 5 and "The holds"; `judge/FJ-export.md`, "F-235".

## F-290 (its line stays; the rows that name it)

F-290's line on `main` stays as round 1 wrote it. The three rows that name it land rewritten, without any entry's number:

- **R-308** (`FIXED`), the sentence at issue: "Under the compile command's bound `Object` they give 685 (R-412, F-111)". **The right reading:** the compile command's own setting turns the extends-`Object` switch off (`Shell.useCompilerLibraries()`), so its implicit bound is `Any`, and the 685 were measured with the switch on: "Under the bound `Object`, the extends-`Object` switch on, they gave 685 on climb batch 22's code (R-412, fixed)", or the sentence cut, since F-111 owns the measurement. "F-53", "F-111" and "F-290" leave the row. **Ground:** `tests/export/gate.md`, gate 5 ("R-308, held"); `judge/FJ-export.md`, "R-308" (either repair keeps the row true).
- **R-833**, the fault: round 1's rewrite put "the curator's step for walk after the switch-over" for "P-12's step after the switch-over", and the claim cell grew to 301 characters, past the template's 300. **The right reading:** round 1's line with the step worded within 300 characters (without "for walk" it holds 292). **Ground:** `runs/chunks/export/judgement.md`, "R-833: held" and "For the coordinator"; `ledger.py rewrite`'s refusal ("claim-length: 301 characters; at most 300").
- **R-1172**, the sentence at issue (round 1's rewrite): "The record counts it as `File`'s one error by the distance stage's driver". **The right reading:** the error that the record counts for `File` is another, the export check's at `File.fsi:19` ("`FileReadStream` at `File.fsi:19`, 'different extends clauses, missing members'"); cut the sentence, or say that the count's `File` error is the export check's. The rehearsal's meeting of R-1172's error in `FlatData` stays. **Ground:** `compile-ladder/plan-31/probes/model-closure-check.md`, "1. The counts"; `compile-ladder/plan-31/probes/switch-rehearsal.md`, section 4; `runs/chunks/export/judgement.md`, "R-1172: held".

## F-229 (its line stays; the row that names it)

- **R-1079**, the sentence at issue (its notes): "Not reproducible on main yet, where `Arr` and `Dot` stop at R-994 and R-1091 against the one library." **The right reading:** both rows are fixed (`3a0bae976`), and `one_library_tests/OneLibraryArr.test` and `OneLibraryDot.test` run `Arr` and `Dot` against the one library; whether `Dot` makes the eight types' classes on `main` is not measured. Round 1's other changes stand ("(F-229)" and "The compiled path only." cut, the citations pinned). **Ground:** R-994's and R-1091's notes; `tests/arrays/gate.md`, gate 5; `judge/FJ-arrays.md`, "R-1079".
