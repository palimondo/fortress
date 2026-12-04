<!-- The re-sort's chunk "overloading", night of 2026-12-04: the judge's verdict on each of the 31 entries after the second cold read, with the source checked; each merge, split and move ruled as one group; the scratch run of the final files; the chunk's measures; and the lines for the applier. 31 apply, 0 hold. -->

# Chunk "overloading": judgement

**Verdicts: 31 apply, 0 hold.** F-405, the assessment's `keep`, is not this judge's entry and has no line. F-419 applies unchanged: the fix round returned it to its base line, and it has no block.

Each merge, split, removal and move is ruled as one group with the entries that give and take it, its rows and its repoints. Every group keeps gates 2 to 6 of `overnight-2026-12-04/GOAL.md`, so every group applies: `final.apply` is every block of `proposals.apply` in its order (only the header comment is mine), `final.rewrite` every line of `proposals.rewrite`, `final.add` every line of `proposals.add` with its section and label lines, `final-splits/F-281/` a copy of `splits/F-281/`, and `final-repoint.md` every line of `repoint.md`. `clean.txt` is the same text as the applied lines and the split's new entry (a sorted diff), so the second cold read was on the final text. `concepts.md` gains six terms from the second cold read.

## The groups

- **G1, F-26's group: applied.** F-26 becomes the one home of walk's choice of a generic dotted method among its receiver's overloads (F-253's claims 2 and 3, which now point to F-26) and of F-252's claim 17, which F-26 already stated; R-1134 stays F-405's, named from F-26. F-26's claim 9 (a `where` clause left out of the symbolic instance) leaves F-26 for the new row R-?2; F-253's claim 8 (the object's internal error) is the bare verdict of the new row R-?1. R-539 loses "F-252". `sources.md:711` and `:721` cut F-252.
- **G2, F-281's group: applied.** `record.py split F-281` with `final-splits/F-281/` makes the new imports entry from F-281's claims 5 to 7, F-155's claim 5 (its first half; the sentence "So two such vocabularies cannot stand in one component" removed) and F-403's claims 7 to 9 (chunk integers, which keeps them until this chunk lands). Then F-245 merges into F-281: its claim 2 is F-281's opening, its claims 5 and 6 are F-142's (the probe's measurement with its source), its claims 1, 3 and 4 are removed. R-416 loses "F-155" and "F-91"; R-572 loses "F-142". `key.md:258` and `:264` cut F-245; `sources.md:1001` cites the new entry; F-81, F-276 and F-278 (chunk arrays) are the applier's.
- **G3, F-296's group: applied.** F-292 merges into F-296: claims 4 to 7 (the tests that pin the bound, and why two write `T extends Object`) are F-296's sentences with sections 2 and 9; claims 1 to 3 are removed. F-291 points to F-296 for the compile command's bound; F-274 points to F-296 for the checker's refusal of `g[\T\](a: T)` beside `g(a: Any)`; `key.md:172` cites F-296.
- **G4, F-274's group: applied.** F-27's refusal of equal declared domains and F-223's walk refusals by the No Duplicates Rule point to F-274, which holds them with the same tests. R-936 loses "F-27".
- **G5, F-375 takes F-379's claims 7 and 8 (chunk integers): applied.** Against the map's F-252, since F-375's opening leads to a pair over the number types read as objects and F-252's does not. The integers judge kept the sentence in F-379 for this chunk.
- **G6, F-416's claim 7 (chunk classes) becomes the new entry F-?1: applied.** Against the map's F-419, whose opening could hold it only as a second claim; the two refusals change apart (`FTraitOrObject.visitTrait` against the operator's lookup). The classes chunk keeps the sentence in F-416 until this chunk lands.
- **G7, the claims kept for receivers: applied.** F-76 keeps its sentences on R-559 and R-487, and F-281 its sentences on the export check and on `TypeAnalyzer.selfComprised`, each word for word and cuttable, until the receivers' chunks land.
- **G8, a row of a single entry: applied.** R-499 (F-75) says "the checker's positional rule" for "F-75's positional rule".

## Each entry

- **F-26: apply, G1.** Both wording faults of the check are fixed: R-1134 is an exception again ("which walk reads as one, dropping the trait's", as R-1134's claim gives it: "the trait's is dropped"), and the nested case names its row, R-780. The second reader saw that "two with static parameters of their own ... in a generic trait" crosses the entry's own definition (a functional method has static parameters of its own only in a trait without any); read plainly it is R-780's case, which he found, and the row named beside it holds the program, so no worker acts wrongly. A later pass should write R-780's words, "two generic functional methods" (For the coordinator). Claim 9's removal passes: no test or library declaration reaches the case, and R-?2 holds it. Checked: old F-26, R-780, R-1134, R-478, F-405.
- **F-27: apply, G4.** The five tests exist under `ProjectFortress/tests/`; `XXXGenericBesidePlainReturnRule.fss` says "Must be refused at load", a right refusal (`concepts.md`). The reader's "how a load check builds P-46" is the base's words. Checked: the test files, `rung-walk-dispatch/REPORT.md` section headings.
- **F-269: apply.** Claim 6 is back in R-342's words, which closes the check's coverage failure; claim 5, the route of the entry's claim, stays (R-342's notes: "The check runs only when walk analyses the library again"). The commit went to the history. The reader still finds "The refusal and the probe's" unclear, since C4's `MAX` pair left with its referent, and cannot tell whether the probe is refused today; the entry says that it was not run since R-341's fix, which is what is known, and the question is queue item 1. Claim 3's removal passes: R-341's closing note ran C4's pair, rc 0. Investigate: claim 1 stays as it stood, queue item 3. Checked: old F-269, R-341, R-342, `key.md:339`.
- **F-291: apply, G3.** The check passed it. "Arm" is in `concepts.md`. Checked: old F-291.
- **F-49: apply.** The reason beyond the source is cut, and the trait's message is quoted as the review gives it, 'Invalid overloading of fill in trait Filler'; the top-level refusal narrowed to the written bound is `checkBoundAny`'s reading. The reader's question on the walk probe's bound is about a gone probe; the entry says the probes are gone and observed once. Checked: `reviews/fill-overloads-ways.md`, "2. What each path does today, measured".
- **F-50: apply.** The false example is cut (`Library/RangeInternals.fsi`: the ranges take no static parameters, as the check read). Investigate: the `DifferMIE` shape is queue item 2. Checked: old F-50, the check.
- **F-75: apply, G8.** The opening holds the two rules only; the width's pointer is `rung-return-rule-object/REPORT.md`, "Decisions", item 2 ("Only an object type at a whole parameter position is read"), and the equal-count scope and kinds are the decision record's section 2, both read. Checked: both sections.
- **F-76: apply, G7.** The intersection sentence puts its conditions first; meaning unchanged by word diff. The two sentences kept for the chunk comprises stand alone. The reader's "which closed traits" is the base's words. Checked: old F-76.
- **F-77: apply.** The measured stop is cut: decision D1 of `rung-overload-families/REPORT.md` gives walk's join stop (R-555), not R-589's case, and the sentence now stands on R-589's claim ("a generic declaration is not applicable at dispatch where its arguments have several minimal common supertypes"), which is open. Checked: R-589, R-555, decision D1.
- **F-80: apply.** "In the same trait" is back, and the memo's key names the context's signatures (F-43). Checked: old F-80.
- **F-245 (merge into F-281): apply, G2.** Claims 1, 3 and 4 are removed by the test: one run's breakdown on climb batch 21's tree, whose full-check stage no longer matches the tree; F-53 holds the values, and a worker who weighs the library's errors reads them there. Claim 5 is F-142's sentence, claim 6 F-142's measurement with `perf-probes/symbolic-operators/REPORT.md` section 1.5. The live citers are repointed. Checked: old F-245, F-142's new line.
- **F-265: apply.** The check passed it; the stop's route is R-471's (its notes: `abm.meetPut`). Checked: old F-265, R-471.
- **F-277: apply.** "A second arrow" is now made from the declaration's own parameters beside the plain one, only where they differ from `parameters()`, as the comment above `exclusionArrows` and its test (`!own.equals(fm.parameters)`) give (`OverloadingChecker.scala`, read). R-786 and R-713 are CONTESTED and marked open. Claim 6's removal passes: P-157 holds why, and the values changed since. Checked: the code, R-786, R-713.
- **F-281: apply, G2, G7.** Claim 9 has its `where`-clause condition again, from R-812's claim and F-384. The reader asks why the R-812 sentence is here; it is the map's claim kept in F-281, about the same programs. Claims 2 and 10 are removed: F-53 holds the values. Checked: old F-281, R-812, F-384.
- **F-292 (merge into F-296): apply, G3.** Claims 1 to 3 are removed: one tree's `ant testQuick`, and claim 3 is false today. Checked: old F-292, the tests named in F-296 (each in `compiler_tests/`).
- **F-296: apply, G3.** The commands are "among them"; the refusal of `g`'s pair, its message and its test are here (`XXXNoDuplicatesRuleUnboundedBesideAny.test`, its `compile_err_matches`). The reader reads "bounds it by `Object`" two ways; the words are the base's, and the new sentence on `CoercionGenericFnCompiledRungC` shows that the test writes the bound. Checked: old F-292 and F-296, the test files.
- **F-142: apply, G2.** The probe is a probe now ("A probe that widened the check to them, on the tree of `d212b2c1f`"), and the stand-in's pointer is `BuildEnvironments`, not F-145. The reader cannot tell whether the probe's refusal stands beside the declared meet; the probe report answers it ("With EmptyString's meet line added. The library loads."), and the line landed after the probe (`557cabb04`, 2026-10-23, against `d212b2c1f`, 2026-10-17). A worker who widens walk's check runs the library and sees it load, so no action goes wrong; the next pass says so (For the coordinator). Checked: `perf-probes/symbolic-operators/REPORT.md` section 1.5, R-611, `Library/String.fss`.
- **F-145: apply.** The check passed it; removing the back-pointers to F-147 and F-142 changes no decision. Checked: old F-145.
- **F-147: apply.** The check passed it; "Method Declarations" holds "strict subtype". Checked: `Specification/basic/traits.tex`, `\section{Method Declarations}`.
- **F-252: apply, G1.** The four sentences are reworded; the self-naming bound follows decision 4 of `rung-walk-overload-if/REPORT.md` and the size unification its `SKEPTIC.md` section 2, both read. "Walk keeps the exclusion in three cases" keeps the base's three cases. The reader finds the entry long and its first step's subject unclear; the map keeps one subject, and he followed each sentence. Checked: both reports, old F-252.
- **F-253: apply, G1.** The object's message is the skeptic's capture as it stands, '** bug! Meet(Int, Shape) not a singleton: []' (`rung-walk-trait-method-bounds/SKEPTIC.md`, `SkFail*`), the same in R-?1. The reader's environments are in `concepts.md`. Checked: `SKEPTIC.md` section 3, R-?1.
- **F-257: apply.** The four pointers each name their case. Checked: old F-257.
- **F-258: apply.** The reading at the forced instance now holds the `excludes` case, which `excludesAtMeet` has ("two trait types without a comprises clause where excludesOther finds an excludes clause that separates them", read); the 691 is bounded to the rung's measure. "Existential reduction" is in `concepts.md`. Checked: `OverloadedFunction.excludesAtMeet`.
- **F-274: apply, G3, G4.** The check passed it; claim 2 is a condition. Checked: old F-274.
- **F-275: apply.** The opening holds one claim; the limit is the first sentence. Checked: old F-275 by word diff.
- **F-318: apply.** Claim 5's removal passes: the gate runs those programs on today's library. R-894 is CONTESTED and marked open. Checked: old F-318, R-894.
- **F-375: apply, G5.** The opening holds one claim; the choices are marked by actor with `rung-walk-value-bound/REPORT.md`, "Decisions" (it exists); "both directions" are named. The reader's "three readings" and "which five" are the base's words ("the five number types" is in `concepts.md`). Claim 10's removal passes: walk's suite of that day is history. Checked: old F-375, F-379's claims in `plan.md`, the report headings.
- **F-419: apply, unchanged, G6.** No block; F-416's claim went to F-?1.
- **F-155: apply, G2.** The opening covers R-416's pair and the element type; the rank-specialised pair keeps its general words. The reader notes that "only where generic" is necessary, not sufficient; the next sentence gives the condition. Investigate: claim 4 is put in the past with R-341's status, queue item 1. The removed sentence passes: the new imports entry's "checked as one family" and R-1181 lead a worker who imports two vocabularies to the same decision. Checked: old F-155, `apl/mg/NOTES-swap.md` item 6, R-1181.
- **F-174: apply.** The check passed it; "override" is right (R-398). Checked: old F-174.
- **F-223: apply, G4.** "It builds P-26" is the report's word ("POSITIONS P-26 ... governs", section 4), and the earlier wording "held for every pair" is the report's ("the rule held for every pair (R-696)"). Checked: `rung-popl-examples/REPORT.md` section 4.
- **The new imports entry (split from F-281): apply, G2.** R-814's case is an infix operator, and the tests gate the compiled claims only. R-1147's sentence and the filled-cache condition are read in their sources (R-1147's claim; `rung-boolean-equivalence/REPORT.md`, "R-184's own program, and the other programs": "With an empty private caches folder, walk refuses at load ... 'fails the Meet Rule'"). "On-demand import" is in `concepts.md`. Checked: R-813, R-814, R-1147, R-1181, the report.
- **F-?1 (new): apply, G6.** From F-416's words; `tests/UndeclaredChainOperatorWalk.fss` exists. The reader's doubt on "in a chain" is F-416's opening's words. Checked: old F-416.

## Rows

- R-416, R-539, R-936, R-499 and R-572 keep their claim, status and class; each cuts its `F-N`, R-416 also narrows "Generic pairs load" to "can load, where walk's whole-type reading finds the instances apart", as F-252 and F-155 limit it. `ledger.py rewrite` counts 1,177, 1,154, 984, 1,123 and 709 characters; the notes cells are 700, 651, 486, 639 and 261.
- R-?1 and R-?2, `wc -c` on each line: 1,102 and 838 bytes (with the newline); claims 271 and 170, notes 636 and 495 characters. No `F-N` or `P-N` stands in either file. Their status is queue item 4.

## The scratch run

On a copy of FACTS, POSITIONS, the ledger and their histories under `/home/user/fortress/tmp/judge-overloading/`:
- `ledger-clarity/apply.py` with `--ledger` and `--history` on the copies rewrote the five rows.
- `ledger.py add` put R-?1 and R-?2 in "4. Operators and overloading under walk", numbered 1237 and 1238 on the copy; the labels were replaced in a copy of `final.apply`.
- `record.py split F-281 kept.md new-1.md --dry-run --root` listed 9 pointers to F-281, all in FACTS, all for claims that F-281 keeps; the split with that file wrote "F-281: split; F-422 new; 0 pointers repointed, 9 kept".
- `record.py apply` of `final.apply`: 27 lines rewritten (F-296's with the merge of F-292), F-281's line equal to the split's and taken by the merge ("F-281: F-245 merged in"), "F-245: merged into F-281", "F-292: merged into F-296", F-?1 added as F-423, and "F-245: pointers rewritten in F-81, F-276, F-278".
- `record.py check --root` and `check --root --base 54cd5a759`: 0 failures, FACTS 348 entries, POSITIONS 107. The reports are the copy's missing report files and the sizes. `ledger.py landing-check 54cd5a759` on the copies: "no finding". No FACTS line of the copy names F-245 or F-292.
- The cited report sections of the applied lines and the new entry resolve in the tree (a script over the lines, and the `.tex` headings read). Nothing on `main` changed.

## Measures

- Entries: 31 lines become 31 (29 kept or rewritten, two merged away, two new). Characters: 49,965 become 48,565. Openings, inside the bold: 6,630 characters become 5,122. Python `len` of each line, old at `main` (`54cd5a759`, FACTS unchanged since the assessment's base), new from the scratch copy, where R-?1 is R-1237 (F-253 1,997 there, 1,995 in the table with its label). FACTS in all: 439,705 to 438,305.
- Claims, 272 in `plan.md` for the 31 entries: kept 218; moved 24 (F-80's 3 and 5; F-245's 2, 5, 6 and 7; F-281's 5, 6 and 7; F-292's 4 to 7; F-296's 3; F-252's 17; F-253's 2 and 3; F-257's 2; F-274's 5; F-155's 2 and 5; F-223's 4, 5 and 6); sent to a row 11 (F-26's 9 to R-?2; F-253's 8 to R-?1 with its verdict; F-265's 2 and 3 to R-471; F-145's 7 to R-725; F-147's 6 to R-693 and R-1214; F-258's 8 to R-788; F-174's 9 to 12 to their rows); kept for a receiver's chunk 4 (F-76's 6 and 7; F-281's 4 and 8); removed 14 (F-269's 3; F-245's 1, 3 and 4; F-277's 6; F-281's 2 and 10; F-292's 1 to 3; F-296's 7; F-145's 8; F-318's 5; F-375's 10), and F-155's sentence on two vocabularies within its claim 5; gone at the base 1 (F-76's 8). From givers outside the chunk: 6 placed (F-403's 7 to 9 in the new imports entry, F-379's 7 and 8 in F-375, F-416's 7 in F-?1).
- Rows: 5 rewritten, 2 added.
- Entries over 600 characters: 31 of 31 old, 30 of 31 new (F-?1, 367, is under).
- Tokens that the writer stream wrote: 185,531 (`writer-1.log`, context 446,550) and 106,596 (`writer-2.log`, context 375,447), 292,127 in all.
- Each entry's length, old and new, and its opening's (inside the bold); "imports" is the split's new entry, F-422 on the copy, and F-?1 is F-423 there:

| Entry | Old | New | Opening old | Opening new |
|---|---|---|---|---|
| F-26 | 2,075 | 1,988 | 213 | 182 |
| F-27 | 1,767 | 1,928 | 322 | 322 |
| F-269 | 1,190 | 1,158 | 180 | 180 |
| F-291 | 1,314 | 1,258 | 298 | 148 |
| F-49 | 646 | 990 | 189 | 189 |
| F-50 | 1,031 | 1,012 | 221 | 182 |
| F-75 | 1,993 | 2,061 | 417 | 168 |
| F-76 | 1,553 | 1,594 | 449 | 162 |
| F-77 | 618 | 730 | 161 | 107 |
| F-80 | 1,247 | 1,153 | 168 | 168 |
| F-245 | 1,326 | merged | 194 | |
| F-265 | 1,261 | 907 | 338 | 72 |
| F-277 | 1,525 | 1,482 | 279 | 279 |
| F-281 | 1,523 | 1,083 | 161 | 86 |
| F-292 | 917 | merged | 205 | |
| F-296 | 1,145 | 1,621 | 91 | 91 |
| F-142 | 956 | 1,154 | 76 | 76 |
| F-145 | 1,407 | 1,174 | 82 | 82 |
| F-147 | 1,447 | 1,364 | 213 | 213 |
| F-252 | 4,320 | 4,717 | 304 | 304 |
| F-253 | 2,239 | 1,995 | 146 | 146 |
| F-257 | 2,188 | 2,082 | 167 | 167 |
| F-258 | 2,824 | 2,470 | 163 | 163 |
| F-274 | 1,194 | 1,039 | 239 | 239 |
| F-275 | 1,811 | 1,810 | 300 | 218 |
| F-318 | 2,088 | 1,842 | 193 | 141 |
| F-375 | 2,480 | 2,461 | 163 | 109 |
| F-419 | 684 | 684 | 45 | 45 |
| F-155 | 1,113 | 1,049 | 221 | 193 |
| F-174 | 2,189 | 1,956 | 239 | 239 |
| F-223 | 1,894 | 1,624 | 193 | 126 |
| imports | | 1,810 | | 154 |
| F-?1 | | 367 | | 171 |

## For the coordinator

- F-26: "save two with static parameters of their own, one inside the other, in a generic trait" uses the entry's own term against its definition; R-780's words, "two generic functional methods of a generic trait", say it plainly. A wording for the next pass; the row named beside it holds the case.
- F-142: "the library declares that meet" does not say that the meet was missing on the probe's tree and that the probe's library loads with it (`perf-probes/symbolic-operators/REPORT.md` section 1.5; the line came back in `557cabb04`). A wording for the next pass.
- F-269: "The refusal and the probe's" lost its first referent when C4's `MAX` pair left; it means the one refusal of the probe. A wording for the next pass.
- The labels: R-?1 and R-?2 are numbered when `final.add` goes through `ledger.py add`; the labels in `final.apply` (F-253's line and its note, F-26's note) are replaced then. The split's new entry and F-?1 take their numbers from `record.py split` and `record.py apply`; the copy's 1237, 1238, F-422 and F-423 are not the landing's, since other chunks add rows and entries first.
- Order: `record.py split F-281` with `final-splits/F-281/` (its `repoint.md` sends `sources.md:1001` to the new entry), then `record.py apply final.apply`; the run above shows that the merge into F-281 takes the split's line.

## For the chunks that follow

- Kept in a giver for a receiver's chunk:
  - F-76 (this chunk) keeps "On the compiled path, a generic declaration instantiated at an intersection type dies as it loads (R-559)." The map's receiver is F-377; the comprises judge placed it in F-386 instead (chunk comprises, applied there). Once both chunks land, the applier cuts the sentence from F-76.
  - F-76 keeps "The checker checks a `comprises` clause only at the closed trait's immediate subtypes, so a type in another component below a generic subtrait escapes it (R-487)." Receiver F-72, chunk comprises, which holds it as its sentence on R-487. Cut from F-76 once both land.
  - F-281 keeps "The export check reads every operator too, each under its declared name only (F-287)." Receiver F-282, chunk export. Cut once that chunk lands.
  - F-281 keeps "Outside its trait, a self type whose `comprises` clause lists types at a `where`-clause variable is read as the trait type (`TypeAnalyzer.selfComprised`), so `AnyList`'s `||` is checked." The map's receiver is F-250; the comprises judge placed it in F-251. Cut from F-281 once both land; then `.claude/skills/fortress-repo/references/sources.md:856` cites F-251, not F-250 as `repoint.md` says.
- Claims of givers outside the chunk that now stand here too, to be cut from the giver once this chunk lands:
  - F-403's claims 7 to 9 (`AplCore`'s `≡` and `≢` in one overload set with the library's; no gated program imports `AplCore`; P-181's one set), chunk integers: in the split's new imports entry, not F-26 as the map gives. Each line that cites F-403 for them then cites the new entry.
  - F-379's claims 7 and 8 (walk's load check over the five number types read as objects; R-1044; R-697 with its example), chunk integers: in F-375, not F-252 as the map gives.
  - F-416's claim 7 (an undeclared operator in a chain refused at load, 'Operator APPROX is not defined.'), chunk classes: the new entry F-?1 under "Landed semantics", not F-419 as the map gives. The classes chunk's kept line of F-416 still holds it.
- Homes that depart from the map: F-281's claims 5 to 7 and F-155's claim 5 in the new imports entry, which holds both paths, where the map named "the checker: imports"; F-245's claim 5 in F-142, not F-281; F-26's claim 9 in the new row R-?2.
- Chunk arrays: its writer removes claims of F-276 and F-278 (the 54 known fixes and the 124 subscript errors on climb batch 21's base) partly because "F-245 holds" them; this chunk removes those claims from F-245 as one run's history, so the arrays judge rules those removals by the decision test alone (the whole text stays in the history either way).
- `repoint.md`'s part for the applier: F-81, F-276 and F-278 (chunk arrays) cite F-245 for that breakdown; `record.py merge` rewrites them to F-281, which does not hold it, so the applier cuts each "F-245" (or "F-281" after the merge) there, unless the arrays chunk's lines already cut it.
