<!-- The record-landing checker's verdict on climb batch 39d's first round: each change of owed.md, and each line of a writer's "Not in owed.md", passed or failed by class with its passage, source and correction, then the failures of mech-1.md. -->

# The check of climb batch 39d's record-landing, round 1

Read at the worktree `/home/user/fortress-landing-39d`, AT `2e30118be`, landing `f7f7f7edc`. `record.py apply` refused `record.apply` whole (mech-1.md; below), so no FACTS entry of this round is in the worktree: each entry change is judged on its line in `record.apply`, against the entry at AT (`FACTS.md`, unchanged) and its ground. The rows (`rows.rewrite`), PLAN, PLAN-history and the review queue are judged on the worktree's diff against AT.

Counts: 130 blocks (C1 to C128, and the routing writer's two lines "Not in owed.md"); 125 pass, 5 fail: fidelity 3 (C19, C28, C39), form 1 (C20), routing 1 (C79).

## FACTS: the pass on each entry that the batch added or changed

- **C1** F-53, the pass, weight none, no line: pass. One subject (the distance and the count at the last landed gate), an opening of one claim with no number, its evidence in words (the two tables of climb batch 39d's gate) and its Detail; no skill, no account of an earlier gate. The commit stage's figures and sentences stand, as the brief keeps them.
- **C2** F-240, the pass: pass. Nothing cut; the commit stage's figures (130 s, 235 s, 153 s, the load of 0.20) and their sentences unchanged; no skill; its one pointer is a report section.
- **C3** F-240, made false: pass. Added: "The gate ran on a 2.10 GHz Intel Xeon with 4 CPUs, as the table's `#machine` row gives." (question 2: a worker comparing 130 s and 235 s with an earlier gate would report a slower checker); "and on a like host" (question 2). Ground holds: `climb-batch-39d/gate/distance.txt:14`, `#machine nproc=4; Intel(R) Xeon(R) Processor @ 2.10GHz`, which the entry's Source names. No earlier gate's host enters the entry; run 3's host is in the provenance note only.
- **C4** F-227: pass. "states the rule: ... or `BottomType`, which programmers must not write and inference never chooses" matches `Specification/appendices/changes.tex:7278-7280` at `f7f7f7edc` word for word; "(the triage's item 9)" goes to the history. The changed clause is kept by question 3 (without it the sentence never holds). One subject, evidence and detail as before.
- **C5** F-232: pass. The list of byte orders is cut to "some orders in which the code generator writes a class still follow them (F-354, the code generator's byte orders)" (question 1). "them" reads the identity-hashed `Functional`s, and `CodeGen.java:2910-2935` loops over a `Set<Functional>` at `f7f7f7edc`, so the clause holds.
- **C6** F-239: pass. The example leaves the opening for the body's list ("a `Maybe`'s `Just` and `Nothing` among them"); "now" cut. No sentence added.
- **C7** F-255: pass. Added clause: "a dotted call of an object's method that implements a conditionally inherited abstract method is refused as ambiguous where the condition holds (R-1407)" (question 2), the symptom as rows.md's R-1407 states it.
- **C8** F-266: pass. The two sentences become one: "The other untyped parameters take the types that an exported api or an implemented abstract declaration gives (F-370, F-469); where neither gives one, a parameter is refused (R-405), ..." (question 1, with question 2 for the refusal). F-469 holds the conditions (a method only, no static parameters of its own); the entry keeps its subject, a local function's untyped parameter.
- **C9** F-273: pass. The opening's second claim is now the body's first sentence, word for word (a further claim, question 3).
- **C10** F-294's opening: pass for this change. "asks a component to declare each field and method of an api's trait or object, and to give a body to each method that the api does not declare `abstract`", with "An abstract method is declared at its header, with a body or without one." as the body's first sentence (question 3), states what the two claims share; the header stays with the abstract method, as `source-code.tex:400-407` has it. "in three ways, and the Appendix I entry's Effect names the first two" holds (`changes.tex:4936-4946` name rows 844 and 1348 only). The failure in the sentence that the merge brought is C28's.
- **C11** F-315: pass. "The `finally` clause runs on that way out as on the others (F-468, the `finally` clause on every way out)" (question 1); `FinallyOnEscape.test` stays F-468's.
- **C12** F-350: pass. The skill pointer is cut and the claim kept; added "read in the code (`ParallelismAnalyzer`), and no test runs such a call" (question 4, the kind of its evidence). No skill left.
- **C13** F-354: pass. The earlier values (`832f7d0d91`, probe Y's 16 of 312, 17 of 241, 161 of 2,211) go to the history by question 6; no line of a row, a skill, PLAN or the queue cites them. Kept: `85e5eb1568`'s measure, bound "Measured once, at `85e5eb1568`" (question 4), and the reading by `ARM_ORDER`; Detail now rung E's section (question 4).
- **C14** F-368: pass. Added: "a worker's choice, which the curator has not decided (`compile-ladder/rung-walk-rules-triage/REPORT.md` section 10, decision 6)", the mark that "What an entry is" asks of a landed choice (question 2: whom to ask); decision 6 holds the choice ("build the literal at its one written type, and refuse other static arguments"). Added: "and stops at an untyped literal whose elements are arrays, which the text pastes (R-1412)" (question 2), R-1412's symptom.
- **C15** F-370, weight none: pass. One subject (the types taken from the exported api), opening of one claim, limits with R-405, R-1032 and R-841, the pointer to F-469, evidence in words (observed on both paths, read in `ApiTypeExtractor.scala`), tests and detail; no skill.
- **C16** F-371, weight none: pass. One subject, evidence in words with what was not searched, detail; no skill; "the revised specification states the rule (`traits.tex`, "Method Declarations"; F-469)" holds at `traits.tex:695-708`.
- **C17** F-372: pass. "(... "Export Statements"; the export rule, F-294)" (question 1), F-294 owning the rule after C28.
- **C18** F-373: pass. Added: "Walk's exits, with their tests: F-470." (question 1); "A `finally` clause on the exit's way runs (F-468, the `finally` clause on every way out)." (question 1), out of the limits; "(F-401, the late exit)" for the discard (question 1); the late exit's mechanism moved from F-468 (C25's); `ExitAfterLabelCompletedCompiled` among the tests and rung E's section in the Detail (question 4). One subject, the compiled `label` and `exit`.
- **C19** F-382: **fail**.
  - fidelity. Passage: "Limit: a name that names no type beside an element written with an identifier, as `x` in `(x, k: ZZ32) =>`, is accepted as a binder (R-1418)." Under the opening "On both paths", it reads that on both paths `x` binds and the clause runs. Source: rows.md, R-1418: the claim is the compiled checker's ("the compiled checker accepts a `typecase` tuple clause ..."), and its notes: "Walk stops when the clause runs, 'typecase match failure!', as the code generator does (R-964)." The limit drops that condition, so it lets a worker conclude that the form works.
  - Correction: "Limit: a name that names no type beside an element written with an identifier, as `x` in `(x, k: ZZ32) =>`, is read as a binder without a type, so neither path refuses it statically (R-1418); the code generator and walk's run then stop at the clause (R-964)." The added sentence "This is the text's rule: an element written without an identifier is a type (`typecase.tex`, "Typecase Expressions", and its box `revival-typecase-names`)" passes: `typecase.tex` at `f7f7f7edc` holds "an element written without an identifier is a type" (question 4).
- **C20** F-388, split into the new entry: **fail**.
  - form. Passage: `record.apply:51`, `- F-388**The compiler's prelude declares its seven number types ...`: no space between the number and the bold opening, so the line is no entry line. Source: mech-1.md, "record.py apply record.apply", exit 1: "line 51: not a heading, an entry line ... - F-388**The compiler's prelude ..."; "line 52: a provenance line follows an entry ... once". The whole file was refused, so no entry of this round reached the worktree.
  - Correction: `- F-388 **The compiler's prelude ...`. The content passes: the moved claim leaves F-388, and "A number type's name used as a value: F-?1." (question 1) points to the entry that owns it; no pointer to F-388 meant the moved claim (`git grep F-388`: FACTS' F-301, F-302, F-390, F-396, F-379 and the skill's `sources.md` cite the payload classes or the object form).
- **C21** F-395, split, and the new entry F-?1: pass. F-395 keeps its registration and `FlatString`'s line, with "(F-?1)" (question 1); no pointer to F-395 meant walk's refusal. F-?1, under "Landed semantics", last in the file: one subject (a built-in number type's name used as a value, on both paths), its opening a search for "as a value" or "type of many values" finds, the compiled refusal and its test, walk's binding and its tests (question 2), "Under walk the names `Boolean` and `Char` still answer their objects, true and the character 0 (R-1409)" (question 2, the row's symptom), the ground in the text's singleton declaration marked read (question 4), "Evidence: the tests, observed" and its Detail (question 4). No skill, no row's cause or workaround.
- **C22** F-401, weight none: pass. One subject, each path's handler, the late exit with its two tests, `tryatomic` with F-466, the text's ground, tests and detail; no skill, no closed row.
- **C23** F-417: pass. Added clause "the checker taking such an untyped name as a binder (R-1418)" (question 2), beside R-964, which already gives walk's and the code generator's stop.
- **C24** F-432, weight none: pass. Citation only; `traits.tex:980-983` holds the quoted rule at `f7f7f7edc`.
- **C25** F-468, split, its late exit into F-373: pass. The opening keeps the `finally` clause alone; the late exit moved to F-373 with its pointer to F-401; "The choice a worker would get wrong ..." cut by question 6 (it spoke of the defects that the fix ended). Added: "A `finally` clause that throws while an exception escapes runs too. The text then chains the earlier exception to the new one (`try.tex`, "Try Expressions"; `exceptions.tex`, "Information of Exceptions"), but neither library declares an exception's `chain` field, only `ForbiddenException(chain)` (`Library/CompilerLibrary.fss:211`), so no path chains it: read in the code, not run." (question 2, its kind question 4); rung E's `SKEPTIC.md:72` holds it, and `exceptions.tex:108-109` is "Information of Exceptions", label `chained-exceptions`, as the report says. No entry, PLAN line, queue line or skill points to F-468 (`facts-extract.sh 'F-468+'`: pointed to by none).
- **C26** F-469: pass. Added "The rule is the specification's, which covers an object expression's method too (`traits.tex`, "Method Declarations")" (question 4; the object expression, question 3), true at `traits.tex:695-708` ("or object expression"); "(R-405)" beside the object expression's limit (question 2).
- **C27** F-470: pass. The opening states what the three claims share; "The choice a worker would get wrong ..." cut (it restated a kept sentence, question 1); "What an exit does to an atomic block that it leaves: F-401." (question 1); "The reading: `label.tex`, "Label and Exit"." (question 4). The limit keeps no row, C126 the coordinator's.
- **C28** F-471 merged into F-294: **fail**.
  - Coverage passes: `record.apply` holds `merge F-471 into F-294` and F-294's whole new line; F-471's pointers (F-294, F-372) are repointed.
  - fidelity. Passage: "The note beside the rule lets a component's top-level function satisfy the api's declaration at a wider parameter type, and says nothing of methods; the compiled check matches a method's header exactly, and whether the text extends the note to methods is the curator's to decide (fork A1 ...)". Source: `Specification/basic/components/source-code.tex` at `f7f7f7edc`, the note beside the rule, `:381-390`: "it may also be satisfied by a declaration or set of declarations whose parameter type is a supertype of the exported declaration's parameter type provided that there is an overloaded exported declaration whose parameter type is a supertype of the satisfying declarations. (This comment also applied to the method declarations below. ...)"; rung A's `REPORT.md`, section 3: "(a) The note's cover for methods: the note says "This comment also applied to the method declarations below""; F-471 at AT: "The cover of the note beside the rule is stated for top-level functions only", that is, the text states it for functions (`:362-371`, its box `revival-export-cover` at `:372-380`). The new sentence is false (the note speaks of methods) and drops the condition (an api function of the same name whose parameter type covers the satisfying one). It also contradicts PLAN.md:350 and queue item 652, reading (a).
  - Correction: "The text states the cover of the note beside the rule, a declaration at a wider parameter type where the api declares a function of its name whose parameter type covers it, for top-level functions only, though the note says that it applies to methods too; the compiled check matches a method's header exactly, and whether the text states the cover for methods is the curator's to decide (fork A1 of `coordinator/CLIMB-BATCH-39.md`; R-1348 and R-834, its siblings at the return type)." The other merged sentences pass: the box `revival-export-bodiless` and the note's items (question 2), 'due to different method' by the 2012 rule with walk's R-841 (question 2), R-1417 as the third departure (question 2), the test and the Detail (question 4); one subject, the export rule and the compiled check's departures.
- **C29** F-325: pass. Added: "where that declaration is abstract, both paths refuse the call (`XXXAsIfAbstractDeclarationRefused.test`, `tests/AsIfAbstractDeclarationRefusedWalk`), since the text makes the assumed type the call's static and dynamic type (`type-annotation.tex`, "Type Assumption")" (question 2, its ground question 4), and "At a receiver assumed at a trait whose method is abstract, walk refuses a dotted call with an argument that is no assumption and a getter (...), where compiled both run the object's body (R-1411)." (question 2), R-1411's symptom. A search for `asif` reaches F-325, which already holds walk's cases.
- **C30** F-140: pass. Added: "The checker refuses it only as a written static argument of the unit's own generic function (`XXXSizeAsValueTooLargeRefused.test`); a size that it infers at the call, a method's, an imported function's or an object's, and a size written at a name of several declarations compile and raise `IntegerOverflow` (R-1408)." (question 2), as R-1408's claim and notes state.
- **C31** F-342: pass. The rule narrowed to P-174's words ("a coercion's or an operator's parameter type"), with the test and "where walk loads such a function and fails only at a call (R-1406)" (question 2).

## FACTS and POSITIONS: other entries that state what the landing changed

- **C32** F-455, weight none: pass. F-455 states the tie by place, "file then line then column", and no forwarder order; the absolute-path edge is R-996's (C38).
- **C33** F-376, weight none: pass.
- **C34** F-137, weight none: pass. F-459 is merged into F-137; R-12's entry is F-368.
- **C35** P-48, weight none: pass. No word made false; nothing owed in POSITIONS (the review's Part 4, step 3).
- **C36** P-151, weight none: pass.
- **C37** P-158, weight none: pass. "(F-294)" stays the export rule's home after C28.

## The gap ledger

- **C38** row 996: pass. The whole new line keeps the edge: "`PLACE_ORDER` compares absolute file names, so a program-library tie follows the disk layout, which no valid program reaches", and its sites at `f7f7f7edc` (`CodeGen.java:2910-2935`, the closure tables; `:1323-1333`, `PLACE_ORDER`, both checked by text). "the bridges within a name, where candidates equal by `PLACE_ORDER` ... keep the set's order" is the review's reading (section 6, "Bridges within a name": "a stable sort, so only candidates alike in file, line, column and providing type's name keep the set's hash order"). Each behaviour agrees with its owner: F-354 (one order of dispatch tests and forwarders, 3 of 241 and 37 of 2,189 at `85e5eb1568`, no method that runs changes), F-455 (the tie by place), F-232. The row names no entry; status and claim unchanged.
- **C39** row 1064: **fail**.
  - The home passes: the writer could not write a history block for a row (its files are `rows.rewrite` and `rows.add`), and `ledger.py note` would put the words in the same place, before "full text: history, R-1064"; the report names the choice. The row stays `FIXED`.
  - fidelity. Passage: "The fix removed the team's 2012 reading of such names as binders over `Any` (`typeToPatternBinding`, `rewriteTypecaseClause`; `Compiled7.PatternMatching.a`), which item 592 did not weigh against the Working Draft's types-only clause". Source: `reviews/batch-39d-review.md`, Part 1, finding 5: "The answer stands on its other grounds: the revised grammar writes a binder as `x: T` (`typecase.tex:73`), and climb batch 33 refused the bare arm on the same reading (`18240c9d85`) ... (C), for the record: R-1064's history and item 592's line say that the team's code read such names as binders and that the reading was weighed against the Working Draft". The note says less than its ground: it leaves a reader with an unweighed answer, where the review weighed it and found it stands; it also disagrees with item 592's new line (C83), which says so.
  - Correction: "... (`typeToPatternBinding`, `rewriteTypecaseClause`; `Compiled7.PatternMatching.a`), which item 592 did not weigh; climb batch 39d's review weighed it against the Working Draft's types-only clause, and the answer stands on the revised grammar's binder `x: T` (`typecase.tex:73`) and climb batch 33's refusal of the bare arm (`18240c9d85`)", sized first with `ledger.py note 1064 TEXT --check` (700 for the notes).
- **C40** row 1067: pass. The case "Also at the guard `Any` that `(x, y)` gets (R-1064) ..." is cut; both paths now refuse `(x, y)` (F-382); no typed-binder case added without a run. The claim "alone and in a tuple pattern" was the row's before that note was added (its history at `fortress-gap-ledger-history.md:11829`).
- **C41** row 959, weight none: pass.
- **C42** row 1090, weight none: pass.

## PLAN

- **C43** PLAN.md:9, "Runs.": pass. "to climb batch 39's run 4", "runs 2, 3 and 4"; the ladder after run 3, 45 of 53 as after run 2, on `5591d372a1`, as `ladder-after-run-3.md` (`18d408f2a3`) gives; the count on run 4's build the coordinator's step, citing `climb-batch-39d/RECORD.md`. Old line in PLAN-history.
- **C44** PLAN.md:10: pass. Climb batch 39d's gate (`f7f7f7edc`, run 4), distance 0, count 0, no crash row, `climb-batch-39d/gate/`; the pointer to `batch-39c-review.md` stays.
- **C45** PLAN.md:11: pass. Twenty-nine batches, to climb batch 39d (`f7f7f7edc`, 2026-12-10).
- **C46** PLAN.md:12, "Next.": pass. Rewritten to the open part: run 4's record-landing and the skill update, then the record read again against run 4's landing (the review's "The steps due before climb batch 40's launch"); the done parts cut.
- **C47** PLAN.md:44, weight none: pass. The step's heading paragraph stays while the ladder after run 4 is open.
- **C48** PLAN.md:46: pass. The ladder after run 4, running in `/home/user/fortress-ladder40`, branch `ladder-after-run-4-2026-12-10`, the review's step 2.
- **C49** PLAN.md:47, moved: pass. Built: all four runs landed, the landing's commit named in PLAN-history's heading; what each left has its home in `CLIMB-BATCH-39.md`, "Left out, each with its home".
- **C50** PLAN.md:48, the batch's own line, moved: pass. PLAN-history holds "- **Climb batch 39d**, phase 4's 29th batch, landed 2026-12-10 at `f7f7f7edc`; its review is `reviews/batch-39d-review.md`.", the landed form of climb batch 39c's line (`PLAN-history.md:4740`). PLAN keeps no line of the batch in its phase.
- **C51** PLAN.md:50: pass. "draft D-1" and "D-2" read R-1401 and R-1402.
- **C52** PLAN.md:52: pass. F's list "(R-448, R-1402, R-564, R-594, R-565)"; M's "(R-1401, ...".
- **C53** PLAN.md:53: pass. D gains R-1389; N gains R-1390 and R-1396; W gains R-1384, R-1400 and R-1395's walk half; no other new row placed (C119's).
- **C54** PLAN.md:54, weight none: pass.
- **C55** PLAN.md:58, weight none: pass.
- **C56** PLAN.md:59, weight none: pass.
- **C57** PLAN.md:61, weight none: pass.
- **C58** PLAN.md:83, the Q-walk line: pass. R-1414 added with its ground ("since walk instantiates a library array at a named type", R-1414's notes) and `RECORD.md`'s "Left for the coordinator"; `inference.tex:86-93` re-mapped to `:89-96`, the same text at `f7f7f7edc`. Items 34 and 461 stay named as the triage's answer, which settles mech-1's `LOOK PLAN.md:81`.
- **C59** PLAN.md:86: pass. The clause on the first sub-list cut; the rest stays.
- **C60** PLAN.md:88 and :90, moved: pass. Built by the four runs; those left out have their homes in `CLIMB-BATCH-39.md`, "Left out".
- **C61** PLAN.md:89, moved: pass. R-770 built (`4fb4cbd29`); the probe done, fork A1 filed as item 652. Settles plan.md's `LOOK` for `:89`.
- **C62** PLAN.md:91, "The checker:": pass. R-1350's clause cut (fixed `4068ffc2a`); each moved citation re-mapped and found by its text at `2e30118be`: `source-code.tex:459-464`, `Functionals.scala:1517`, `:1638`, `:1147`, `:1223`, `inference.tex:78-93`, `CodeGen.java:1316-1334` (`byPlace` and `PLACE_ORDER`, the span that `:1288-1306` held at the base). The gather's own citations (`ApiTypeExtractor.scala:283-300`, `Misc.scala`'s) were written on the landed tree and hold.
- **C63** PLAN.md:92, "Walk:": pass. R-12's clause and review-routed.4 cut; `inference.tex:133-136`, `:186-192`, `:378-388`, `objects.tex:297`, `Constructor.java:443` each hold the base's text. Items 34 and 461 stay named, which settles mech-1's `LOOK PLAN.md:87`.
- **C64** PLAN.md:93, "The code generator:": pass. "R-892" alone; R-1349's clause and climb batch 39c's review's R-996 clause cut; "the analyzer's count of a call of another component's function ..., its row owed" for the closed R-987. `OverloadSet.java:1898-1900`, `:1835-1899`, `:1859-1895` hold the base's text; `CodeGen.java:1157`, `:9521` (`openedSizeCall`), `:3200` ('typcase match failure!'), `:3604` (`Naming.cacheTableName`) name their members, the first three already stale at the base and re-mapped by member.
- **C65** PLAN.md:95, weight none: pass.
- **C66** PLAN.md:96, weight none: pass. Its citations (`source-code.tex:460`, `changes.tex:3787`) were written on the landed tree and hold.
- **C67** PLAN.md:118, weight none: pass.
- **C68** PLAN.md:120, weight none: pass.
- **C69** PLAN.md:126: pass. "every dispatched generic declaration, the statically selected one included"; the clause on R-699 and R-706 stays (C123). The stale `OverloadSet.java:2048`, already stale at the base, is named in the routing report for the coordinator.
- **C70** PLAN.md:128: pass. The clause on R-770 cut.
- **C71** PLAN.md:142: pass. The open rest, its row owed, pointing to phase 4's code-generator line.
- **C72** PLAN.md:36 and :38, weight none: pass.
- **C73** PLAN.md:151, weight none: pass.
- **C74** PLAN.md:192, weight none: pass.
- **C75** PLAN.md:218, moved: pass. Built, by `4068ffc2ad` (item 177 built by rung C); R-773's rest stays on the checker's line.
- **C76** PLAN.md:222: pass. R-746 and R-770 leave the list.
- **C77** PLAN.md:228: pass. "R-773" alone.
- **C78** PLAN.md:260-264, moved with its heading and intro: pass. Built the other way by `7e658f5aff` (R-746 closed), the triage's item 631; the heading's only item, so the heading goes. Settles plan.md's `LOOK` for `:264`.
- **C79** PLAN.md:358-362, "Climb batch 39d, listed for his review", weight none, writer none: **fail**.
  - routing (the sort's omission). Passage: PLAN.md:349, "- H.worker.1 and H.skeptic.1 of climb batch 39d's rung H, asked: an array literal's static arguments. The batch's fork H1 reads ... Default: H1 as landed, ... (R-1410, ...)", and PLAN.md:350, "- A.worker.1 and A.skeptic.1 of climb batch 39d's rung A, fork A1: ... Default: no sentence written, the compiled check as built." Both now stand whole as review-queue items 651 and 652 (C80, C81), and neither line names its item. Source: `climb-batch-workflow.md:316`, step 2: "An open item whose text also stands in another home (a `review-queue.md` entry, ...) becomes one line in `PLAN.md`: what is asked, its default, and a pointer to that home."; the form beside it, PLAN.md:339 ("... Review-queue item 621.") and :344 ("... Review-queue item 60.").
  - Correction (routing writer): each line cut to what is asked and its default, with its pointer: "- H.worker.1 and H.skeptic.1 of climb batch 39d's rung H, asked: an array literal's written static argument as its element type alone (fork H1) or as the array type's whole list (R-1410). Default: H1 as landed. Review-queue item 651." and "- Fork A1 of climb batch 39d's rung A: a component's method at a wider parameter type than its api's, where another api method of that name covers it, satisfies it by the note beside the export rule, or methods are matched header for header. Default: no sentence written, the compiled check as built. Review-queue item 652."; the two old lines into PLAN-history under the landing's heading and "Climb batch 39d, listed for his review", with that reason.

## The review queue

- **C80** new item 651: pass. In (b), "Sizes and arrays" (9), with its line under "No planned work" (10): the question, "Landed: fork H1 ...", "Default: fork H1, as landed", the other way (the whole list by P-26, or both forms), its cost, its home (F-368, R-1410, R-12, PLAN), "Needed by: no planned work; R-1410's repair waits for his answer (set by the landing workflow)". Open, consequential; no default invented; queue-check.py passes.
- **C81** new item 652: pass. In (b), "The specification's text" (2), with its line under the new group "Before the checker rung that takes R-1348 and R-834": reading (a) by the note ("which says that the rule also applies to method declarations"), reading (b), the probe, the default as built, cost, home F-294 (after C28), "Needed by: the checker rung that takes R-1348 and R-834 ... (set by the landing workflow)". The group's place after climb batch 40's walk rung follows the road: no batch's record names that rung.
- **C82** item 649 and its group: pass. The group and "Needed by" read climb batch 40's commit stage (set by the landing workflow); the landed line gains run 4's 93, 83 and 76 s on a 2.10 GHz host and run 3's about 55 s on a 2.30 GHz host (the review, section 6); the item stays open in (b).
- **C83** item 592: pass. Built by `4068ffc2a`; the team's 2012 reading of bare names as binders, which that run removed, weighed at the review against the Working Draft's clause, the answer standing on `typecase.tex:73` and `18240c9d85` (finding 5). C120's check under P-26 stays the coordinator's.
- **C84** item 631: pass. Built `7e658f5af`, the four team lines respelled, `tennisRanking` respelled (`358f9dbc87`).
- **C85** item 599: pass. Built on both paths; walk's `Boolean` and `Char` are R-1409.
- **C86** item 422: pass. Built (`4068ffc2a`, `7e658f5aff`); the compiled dotted call and getter are R-1411.
- **C87** item 562: pass.
- **C88** item 511: pass.
- **C89** item 501: pass. Both built (`cf04c3bed`; F-350); the other component's call the open rest, its row owed.
- **C90** item 551: pass. Built in part; a trait's method under walk and an object expression's method compiled stay in R-405.
- **C91** item 177: pass.
- **C92** item 463: pass.
- **C93** item 3: pass. The text's half built (`4fb4cbd293`; F-273).
- **C94** item 593: pass.
- **C95** item 621: pass. `:98` and `:99` read R-770 closed by climb batch 39d (`4fb4cbd29`), out of the list "closed by the default".
- **C96** item 350: pass. "R-890 held the defect ...; climb batch 39d fixed it (`cf04c3bed`), and its test is promoted to `FinallyOnEscape.test`."
- **C97** item 636: pass. "Built by climb batch 39d (`4fb4cbd29`; F-294)."
- **C98** item 552, weight none: pass.

## INDEX

- **C99** INDEX.md, weight none: pass. check-index.sh finds no note without a line.

## For the coordinator (writer none)

- **C100** `compiler.md:56`: pass; the skill writer's task, nothing owed in this round.
- **C101** `compiler.md:148`: pass; the skill writer's.
- **C102** `compiler.md:149`: pass; the skill writer's.
- **C103** `compiler.md:152`: pass; the skill writer's.
- **C104** `compiler.md:156`: pass; the skill writer's.
- **C105** `compiler.md:185`: pass; the skill writer's.
- **C106** `interpreter.md:35`: pass; the skill writer's.
- **C107** `revival-changes.md:84`: pass; the skill writer's.
- **C108** `revival-changes.md:122`: pass; the skill writer's.
- **C109** the orientation update: pass; the coordinator's. Its list should name F-294 as the merged home of F-471 and F-?1 by its number once `record.py` gives it.
- **C110** process finding 1: pass; the coordinator's.
- **C111** process finding 2: pass; the coordinator's.
- **C112** process finding 3: pass; the coordinator's.
- **C113** process finding 4: pass; the coordinator's.
- **C114** process finding 5: pass; the coordinator's.
- **C115** process finding 6: pass; the coordinator's.
- **C116** process finding 7: pass; the coordinator's.
- **C117** process findings 8 and 9: pass; the coordinator's.
- **C118** R-996's rest: pass; the coordinator's, one line to him, his word of 15:07:33 UTC on 2026-12-09 standing.
- **C119** climb batch 40's record at its re-read: pass; the coordinator's.
- **C120** item 592 under P-26: pass; the coordinator's.
- **C121** the review's new traps: pass; the coordinator's.
- **C122** the gather's faults: pass; the coordinator's.
- **C123** `PLAN.md:126`'s R-699 and R-706: pass; the coordinator's, the line kept (C69).
- **C124** R-987's rest: pass; the coordinator's. F-350 marks the count read in the code (C12) and PLAN names the row owed (C64, C71).
- **C125** the `finally` chain: pass; the coordinator's. F-468 marks it read (C25).
- **C126** an exit without an enclosing label: pass; the coordinator's. F-470's limit stays without a row until it is filed.
- **C127** R-1384's cause: pass; the coordinator's.
- **C128** the boot note: pass; the coordinator's.

## The routing writer's "Not in owed.md"

- **PLAN.md:190**, climb batch 39b's judge-gate.3, stale: pass. "Not built: the script's last change is `4fda056c14`, run 4's block spliced" holds (`git log -1 2e30118be -- climb-batch-workflow.js`); `:2336` and `:1267-1268` hold the text that `:2344` and `:1275-1276` held at `229ff3c188` (`expectedMoves` and `suiteCommand`). Old line in PLAN-history.
- **PLAN.md:174**, climb batch 12's `STAGE_BLIND`, stale: pass. `climb-batch-workflow.js:574-575` holds `STAGE_BLIND` at `2e30118be`; the item stays not built. Old line in PLAN-history.

## The failures of mech-1.md

- record.py apply record.apply, exit 1, "line 51: not a heading, an entry line ..." and "line 52: a provenance line follows ...": cause, `record.apply:51` reads `- F-388**` with no space before the bold opening, so line 51 is no entry line and line 52's provenance follows none; the change is C20 (F-388's split line). Every other check ran on the record at AT, since the apply wrote nothing: lengths.py's +0 and record.py check's pass say nothing of this round's entries, and checks.sh must run again after the fix.
