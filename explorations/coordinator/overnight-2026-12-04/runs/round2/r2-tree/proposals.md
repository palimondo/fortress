<!-- The writer's proposals for round 2's chunk "r2-tree" of the FACTS re-sort, 2026-12-04: seven entry lines (F-373, F-374, F-112, F-162, F-283, F-23, F-235) and four rows (R-308, R-833, R-1172, R-1079), each from findings.md and assessment.md, with where each claim stands. -->

# Proposals: chunk "r2-tree"

Base: `main`. Files: `proposals.apply` (seven lines), `proposals.rewrite` (four rows), `clean.txt`, `concepts.md`. There is no `proposals.add`, no `splits/` and no `repoint.md`: no row is added, no entry splits, merges or is removed, and no line outside FACTS cites a claim that moves (`git grep -w` for F-235, F-112, F-162 and F-283 over `.claude`, PLAN, the review queue, the tools and the test folders; for F-365, as `assessment.md` reports).

Size: the seven lines hold 7,407 characters on `main` and 9,122 after the fix round (8,612 at the first round). F-235 grows by F-365's claim on the arrow memo and by the mark of the memos' design. The other entries grow only by the few words of a mark, or shrink.

Mechanical checks (`resort.md`): no opening holds `R-N`, `P-N` or `F-N`, and no row line holds `F-N` or `P-N`.

## F-373 (landed; reword)

Changed: "The two paths answer two cases differently. The specification settles neither, and the curator has not decided the compiled answers: which evaluation ... (R-1042); and what an exit is ... (R-1041)."

- Meaning: unchanged. The line before `eaa08de31` said the same ("the curator has not decided them"). R-1040 stays as walk's gap, which the specification settles.
- Source: `findings.md`, F-373; review-queue item 562, open; R-1041 and R-1042, `CONTESTED`.
- Every claim of `plan.md` stays where round 1 placed it.

## F-374 (landed; reword)

Changed: "The cell is the batch planner's default, which the curator has not decided (choice A1 of `coordinator/CLIMB-BATCH-31.md`, "Forks the batch takes")."

- Meaning: unchanged; the line before `eaa08de31` said it.
- Source: `findings.md`, F-374; `CLIMB-BATCH-31.md`, fork A1, "Default: so."; review-queue item 578.

## F-112 (held at round 1; it stays)

Round 1 removed the entry. It stays here, at the default of the curator's question "Do F-112 and F-162 leave FACTS?" (`QUEUE.md`), as `findings.md` and `judge/FJ-harness.md` ask.

Where each claim stands:

1. Kept: "The test corpora cite the specification by file and section, never by line." (the opening, word for word; the skill's `sources.md` cites it by title).
2. Kept: the heading, and the trait or method entry in the library chapters.
3. Kept as it stands: "A rung that renames or removes a cited section updates the citation in the same commit." Its owner is a question for the curator (below).
4. Kept, with `:12-14` cut from `IntLiteralWrapRepairR2.fss`. The quoted `:400-401` is the thing described, not a citation, so it stays.
5. **Kept as claim 2's evidence**, not sent to the history. The map's fate is "cut" and `findings.md` sends it to the history. But `resort.md` keeps "a claim of history that a decision needs ... as evidence", and the grep shows only that no line number is left, not that each test names a heading. The commit's message states the heading rule ("replaced by the file and the name of the heading ... and in the library chapters the trait and the method entry"). Without it, claim 2 states no evidence. Read in `git log -1 dc0eee2fe`.
6. Removed: the pointer to the skill's `tests-writing.md`. No entry names a skill. The decision looked for: a worker who writes a test comment. That worker has the skill loaded, which gives the rule. No live file cites F-112 for the pointer.

Added: "Evidence: the grep, observed; that a test names the heading, read in the message of `dc0eee2fe` ...". It tells a reader what to rerun and what is only read.

## F-162 (held at round 1; it stays)

Stays, as F-112 does. Claims 1 to 4 kept.

- Changed: `structure.tex:25-31` became `structure.tex`, "Structure of the Fortress Libraries" (the chapter, read at its line 12), by F-112's own rule.
- Added (evidence kind, which `assessment.md` found missing): "Read in `structure.tex`, in `Specification/library/default-libraries.tex`, which inputs the listings, and in `Specification/fortress/build.xml`, whose `library.api.home` and `library.builtin.home` name the two folders." Each was read: `default-libraries.tex` inputs `\home/library/apis/FortressLibrary.tex` and `FortressBuiltin.tex`; `build.xml` defines both properties and runs over their files.
- Removed: claim 5, the pointer to the skill's `specification.md`. No entry names a skill. A worker who edits an `.fsi` file has the skill loaded, which states the rule. No live file cites F-162 for it.

## F-283 (held at round 1; reword)

Round 1's text, with two changes:

- The skill clause is cut, as `findings.md` asks: "The demos run in no suite; P-79 keeps them running." The skill's `sources.md:860` cites F-283 and P-79 for that passage, so the pointer would run in a cycle.
- "(R-986: the cause; run it again)" became "(R-986, its cause)". "Run it again" is the row's workaround, which leaves the entry (`assessment.md`). The reader's decision, that one stop is not a regression, stays in the sentence.

Round 1's other changes stand, as `assessment.md` checked them: the three files by name in place of `FileTests.java:810-819`; "still" cut; `Generator2Demo`'s cause left to R-986. `PLAN.md:242` cites F-283 "by P-79" for running the demos after a rung that edits walk or the library; the entry's "P-79 keeps them running" still supports that citation through P-79.

## F-23 (held at round 1; reword)

Round 1's text, with "and" for "so": "The parser's `createSpan` steps back over spaces only, and a declaration that ends in `end` is unaffected (R-359, the defect and its example)." Neither R-359 nor D1 gives the step back as the cause of the `end` exemption. Round 1's evidence sentence stays. This settles the queue item "Does F-23 take the re-sort's rewrite?" with no decision of the curator.

## F-235 (held at round 1; reorganized)

Round 1's text, repaired. Where each claim stands:

1. The three memos: in the opening, which now names the arrow memo too (round 1's opening), and in a sentence each.
2. The key rule: "The first three memos' keys hold every input that their answers read." The size rule is now bounded: "These two memos mark an answer that read the context, and keep none that opened a size", after the reduction and exclusion memos. I did not write the finding's "The first three": in the code, the lookup by name (`TraitTable.typeCons`, `declaredTypeCons`) reads only the name, marks nothing and checks no size. The reduction memo (`TypeAnalyzer.scala`, `cacheReduce`) and the exclusion memo (`cacheExclusions`) check `traits.contextReads` and `openedSizeCount`; read in the code. The report states the rule for those two only (`rung-solver-speed/REPORT.md` section 1).
3. The switches: kept, with the arrow memo's (`fortress.analyzer.normalize.arrow.cache`, read at `TypeAnalyzer.scala`, `cacheNormalizeArrow`).
4. The timing: kept, "with the first three".
5. **Removed:** "A new memo of the checker follows the same rule." The map's fate is "stays"; round 1 cut it because the skill holds the audit, a ground that the rules refuse. By the decision test: a worker who adds a memo of the checker. The export gate's trace (`tests/export/gate.md`, gate 1, E5) found that both new readers gave a new memo its own switch, default on, from the memo sentences and the code, with no loss. So the reader decides the same without it. The report gives no source for it as a rule. No live file cites F-235 (`git grep -w F-235`).
6. Tests: kept, and the arrow memo's test added: round 1's "no test gates it" was false. `compiler_tests/GenericFunctionAsValueSameNameCompiled` gates the key (the skeptic's finding, "Taken: (b), with the memo's key").
7. The report pointer: kept, with the skeptic's file for the arrow memo.

Comes in: F-365's claim 7, from the giver's words in the head of `plan.md`: "The memo of normalized arrow types keys an arrow type by its static parameters too, so that a generic function's type and an instance written alike are not taken for each other (`normalizeArrowTypeMemo`, `TypeAnalyzer.scala`; gated by ...; ... SKEPTIC.md, its finding on the memo)." I split its test and its report pointer into the entry's test and detail sentences. The opening names "the normalization of arrow types", so it leads a reader who searches for the arrow memo here. F-365 keeps the claim until this chunk lands. The applier then cuts it from F-365 by the words above.

Added sentences, each with the decision that it changes:

- "It marks an answer that read the context, but keeps every answer, opened size or not." Read in `walkArrowType` (`markNorm`; no check of `openedSizeCount`). Without it, a worker could take the size rule for all four memos, as the old line's wording suggested, and rely on the arrow memo to drop an answer that opened a size.
- "The first three memos are a worker's choice that the curator has not decided (`compile-ladder/rung-solver-speed/REPORT.md` section 13)." The rule asks to mark a choice that the entry states as a property. Section 13, decision 1, says "No decision of the curator covers the choice among these"; decisions 2 to 5 give each way not taken. Without the mark, a worker could take the memos' design as settled and not weigh another way.

## F-290 (its line stays; R-308, R-833, R-1172)

F-290's line stays as round 1 wrote it, and has no line in `proposals.apply`.

- **R-308**: round 1's line, with "Under the compile command's bound `Object` they give 685 (R-412)" corrected to "Under the bound `Object`, the extends-`Object` switch on, they gave 685 on climb batch 22's code (R-412)". The compile command's `Shell.useCompilerLibraries()` sets the switch off (read: `setExtendsObjectPreDesugaring(false)`), so its implicit bound is `Any`. F-111 owns the measurement, taken with the switch on. I kept the sentence, corrected, rather than cutting it, since `findings.md` allows both and the row then still says why the bound matters (R-412, `FIXED`, is the evidence of what the bound did).
- **R-833**: round 1's line, with "the curator's step for walk after the switch-over" shortened to "the curator's step after the switch-over" (claim cell 294 bytes, within 300). Two more corrections, from `assessment.md` and a bounded read:
  - "siblings: 69" became "siblings: R-69", and "rows 470, 731" became the cite form.
  - "its open departures (rows 470, 731)" became "its open departure R-470": R-731 is `FIXED` (`d159b7197`), so it is no open departure. R-470 is `NEGATIVE-VERIFIED`.
- **R-1172**: round 1's line, with "The record counts it as `File`'s one error by the distance stage's driver" cut. The error that the count gives `File` is another one, the export check's at `File.fsi:19` (`plan-31/probes/model-closure-check.md`, "1. The counts"). "The rehearsal met it in `FlatData` (...)" stays.

## F-229 (its line stays; R-1079)

F-229's line stays, with no line in `proposals.apply`.

- **R-1079**: round 1's line, with "Not reproducible on main yet, where `Arr` and `Dot` stop at R-994 and R-1091 against the one library." replaced by "`Arr` and `Dot` run against the one library (`one_library_tests/OneLibraryArr.test`, `OneLibraryDot.test`); their classes there are not counted." Both rows are `FIXED`, and the two tests exist.
- To keep the notes within 700, I also cut "in turn, `ZZ32` first" from the notes: the claim cell already says that the `typecase` tests one arm after another, `RR64` last. The notes hold 697 characters by `ledger.py`'s count (Python string length). `wc -c` gives 705, because the four brackets `⟦` and `⟧` take 3 bytes each.

## The fix round (from `check.md` and `cold-read.md`)

Each wording that `check.md` proposed was checked at its source before I wrote it.

- **F-112, fidelity (the evidence's scope).** The evidence now reads: "that a test names the heading, read in the message of `dc0eee2fe`, which gave each line citation of `tests`, `compiler_tests` and `library_tests` its heading; not checked over the tests written since, some of which cite a file alone." Read: the commit's message names those three folders; `tests/NumberMixedEqualityWalk.fss:111` cites "numbers.tex" with no heading (added `a97d60dc6`, 2026-11-07) and `tests/LexicoUnorderedWalk.fss:1` cites "comparison.tex" alone (added `c94f7cefc`, 2026-11-30). Decision: a worker who renames a section and searches the tests by its heading would miss a file-only citation. Wording: the grep's folders now read "over `ProjectFortress/`'s `tests`, ...". Claim 3 stays word for word; its owner is still the curator's question.
- **F-162, wording.** Added "; `Specification/library/apis/` is absent, observed", the evidence of "the listings are not in the tree".
- **F-283, wording.** "(R-986, its cause and its workaround)": the reader's decision on a run that reads 51 turns on the row's workaround, "run it again", which stays in the row. "Of the 52, the compiled checker refuses `trips.fss` (R-817)": `trips.fss` is one of the 52 (`rung-team-demos/REPORT.md` section 3).
- **F-23, fidelity (a limit that the source states).** Added "though only diagnostics and the names derived from a location change" (D1: "Nothing but diagnostics and location-derived names depends on it"; R-359's notes). Wording: "steps back over the space character only, so a comment after the declaration, on its line or after a blank line, stays in the span" (D1: the probe's second `f`, "followed by a blank line and a block comment, spans `6:1~8:41`"; "steps back ... over space characters only, so a comment consumed at the end of a production stays inside the span"). The evidence now says that the spans were observed and `createSpan` read in the code.
- **F-235, wording.**
  - "An exclusion question asked from an empty cycle history is memoized ...": `dExc` skips the memo when the history is not empty (`TypeAnalyzer.scala`, read).
  - "the analyzer's subtype and excludes memos (`fortress.analyzer.subtype.cache`, `fortress.analyzer.excludes.cache`) and its other normalize memos are not stated here": the old words could not be told apart from `cacheExclusions` (switches read in `TypeAnalyzer.scala`).
  - "(read in `walkArrowType`)" gives the evidence kind of the arrow memo's size sentence.
  - Added "The arrow memo is the team's (read in the history)": `git log -S normalizeArrowTypeMemo` finds its first commit, `5a68404fd` (David Chase, 2012-07-19). The decision that it changes: beside the mark on the first three memos, a reader asked whether the arrow memo was decided; a worker who weighs changing the memos treats the team's design apart from a worker's choice.
- **R-308, wording.** "the distance stage reads" became "read": the value is of climb batch 22's landing, and the distance now checks fourteen components.
- **R-1079, rule.** "which saves the classes it makes" became "which saves its classes". The notes are now 696 bytes by `wc -c`, under 700 by either count.

### Not fixed, with the reason

- **F-373 and F-374** (the arm wording, the label's value and its evidence, `Indexed.indexOf`, R-322's condition; the batch concepts). `check.md` places all of them in text that landed at round 1 and that no finding names, "for a later pass". The brief says to change nothing that no finding names. The concepts are listed in `concepts.md`.
- **F-112, "left as it was"**: no decision turns on it (`check.md`).
- **F-235, the arrow memo's key holding every input**: no source states it either way (`check.md`).
- **F-235, claim 5's removal**: `check.md` passes it and leaves a note for the judge (the E5 trace was read on round 1's wording).

## Questions for the curator

1. Whose is F-112's claim 3, "A rung that renames or removes a cited section updates the citation in the same commit": your decision, or the coordinator's rule of work? The skill's source list gives its origin as the manual's "Shared prefix", which `climb-batch-workflow.md` no longer holds. Its text stays as it is until you answer. Does it stay in FACTS?
2. Do F-112 and F-162 leave FACTS (`QUEUE.md`)? This run writes the default, that both stay.

## For the coordinator

- Review-queue item 562's default line (`review-queue.md:111`) says that "on R-1042 ... the compiled path takes the specification's reading". R-1042 says "Unsettled: which reading stands", and F-373 says that the specification settles neither case.
