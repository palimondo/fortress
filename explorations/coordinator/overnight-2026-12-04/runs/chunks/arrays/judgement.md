<!-- The re-sort's chunk "arrays", night of 2026-12-04: the judge's verdict on each of its 27 entries after the second cold read, with the source checked; each merge, split and move ruled as one group; the scratch run of the final files; the chunk's measures; and the lines for the chunks that follow. 27 apply, 0 hold. -->

# Chunk "arrays": judgement

Base: `main` at `58a8739b9`. FACTS, POSITIONS and the ledger are unchanged since the assessor's `a8e937ab8` (`git diff a8e937ab8 HEAD` on the three files is empty). Read: `proposals.md`, `proposals.apply`, `clean.txt`, `splits/F-84/`, `proposals.rewrite`, `repoint.md`, `concepts.md`, `assessment.md`, `check.md`, `cold-read-2.md`, `plan.md` (its head and each entry's claims), `resort.md`, `GOAL.md`; each entry's old line; the rows R-254, R-298, R-299, R-342, R-416, R-480, R-522, R-609, R-611, R-729, R-805, R-806, R-1079, R-1211; P-48, P-52, P-53, P-54, P-56, P-77, P-84, P-85, P-89; F-53, F-85, F-245, F-259, F-281, F-421; the sources named below; and the judgements and final files of the chunks classes, comprises, integers, numerals and overloading and of the pilot's chunk inference, for the parts that cross into this chunk. F-151 is not in this run: the assessor kept it as it stands.

**Verdicts: 27 apply, 0 hold.** Every entry applies, with its group. No question goes to the curator (`queue.md`).

`final.apply` is every block of `proposals.apply`, copied exactly and in its order. `final-splits/F-84/` is a copy of `splits/F-84/`. `final.rewrite` holds R-729 and R-1079; R-416 is left out, since the chunk overloading's judged `final.rewrite` rewrites the same row (see "Rows"). There is no `proposals.add`, so no `final.add`. `final-repoint.md` is every line of `repoint.md`. `concepts.md` gains eight terms from the second cold read, under "Added by the judge".

`proposals.md` still carries two sentences of the first round that the fix round overtook: "No new entry, no new row, no split folder" ("Across the chunk") and, under F-84, "The assessment keeps it here; I followed it. See question 1." The fix round's list at its head, the header of `proposals.apply` and `splits/F-84/` are the final text: `MatchFailure` is a new entry, and question 1 is withdrawn.

## The groups

- **G1, F-159 merged into F-229.** F-229 takes F-159's witness, the probes' runs on both paths with their condition (the compiled runs used the compiler's prelude), the written static arguments, the plain `RR64` factory beside the generic one, walk's present load check (by reading), array decision A and the probes' place in the history. Claim 3 (the probes' own names) is cut as the map gives; F-229's claim 9 (the distance stage turns no gate red) is removed, since F-53 states it. No live file cites F-159. Applied.
- **G2, F-84's split.** F-84 keeps the unbounded result-only parameters and the prelude's `Zilch`; claim 4, `MatchFailure` unchecked, becomes a new entry in F-84's section, "The checker and the one library". The dry run of `record.py split` lists one citation of F-84, F-265's (FACTS.md:122), for the result-only parameters: kept as F-84. Applied.
- **G3, F-82's claim 4 and F-90's claim 6 into F-133.** F-133's opening now names the strided and the mapped ranges; each claim comes with its test and report section (`tests/RangeDeclarations.fss` copied, `tests/IntegerOrderNumerals.fss` moved). Applied with F-82 and F-90.
- **G4, F-90's claim 7 into F-83.** `String`'s `left` and `right`, with `tests/StringPieces.fss` and P-53. Applied with F-90.
- **G5, F-421's claim 1 into F-92**, from a giver outside the chunk (natives). F-92 joins it at "Unordered deciding elements give `false`, or `Unordered` for `CMP`", with its specification section, source, test and report. Applied; F-421 keeps the claim until this chunk lands.
- **G6, rows.** R-729 (names F-151) and R-1079 (names F-229): each loses its `F-N`, and its line citations are pinned to `835caab15`. Applied. R-416 (names F-91): left to the chunk overloading's line (see "Rows").
- **F-90's claim 8**, kept for the receiver F-131 (chunk integers), whose judge rules it removed, not taken in (see "For the chunks that follow").

## Each entry

- **F-81: apply.** The check's wording is in: one reason serves both sentences, the report's own ("Two functional methods with `self` at different positions satisfy neither the Subtype nor the Incompatibility Rule, and the text admits no meet for them"), and the `||` families' pair is said in the past. "Inherited ones included" is the report's case of `Maybe`, below `Condition` and `ZeroIndexed`. The removal of claim 7 against the map holds: F-85 states the `__bigOperator2` cast at the base, and the pilot's run held F-85, so its base line stands; its proposed line states the cast too. The distance's pointer goes to F-53, which gives 0. The second reader's doubt on juxtaposition's three parameter types changes no action. Checked: `rung-library-meets/REPORT.md` section 1; F-85 (base and `pilot-2/inference/proposals.md`); F-281; F-53.
- **F-82: apply.** "The range types' declared types" as the check asked; claim 4 is in F-133 with its test copied. The second reader's two readings of "the pairs that the compiled checker checks" are the old text's; with F-81 and F-281 the checker checks every such pair, and a worker adds the meet either way. Checked: old F-82; F-133's final line.
- **F-83: apply, G4.** R-609's verdict is in the row's words ("counting back from `b` in steps of `c`"; the repair completes from "the left end of the axis"), arrays and lists named as the row shows them. F-259's pointer has words, and the numerals chunk's final F-259 still states `FlatString`'s api header and `String`'s `||` over `Any`. The `rangeContains` claim cites the report that holds it (R-607's repair, `rung-library-arrays-strings` section 1, item 2). Claims 1 and 2 are removed: with the distance at 0 (F-53) "no site" is true of every component, and the form of a past repair decides nothing. Checked: R-609; `numerals/final.apply`, F-259; P-53; `assessment.md` settlement 12.
- **F-84: apply, G2.** The check's rule finding is closed: `MatchFailure` is on another subject, the library's exceptions, that no entry owns, and it changes a decision, since `catch e CheckedException` no longer takes a failed `typecase`. The new entry holds to its sources: `object MatchFailure extends UncheckedException` (`Library/FortressLibrary.fsi`), "(MatchFailure is an unchecked exception)" (`typecase.tex`), R-590's before and after in the report's section 7, and its test exists. The kept line names the Types chapter's file and marks the ruling as the foundations review's ("It does not bind: the later L1 word contradicts it"; "Walk cannot evaluate `Zilch`"). Claims 2, 5 and 6 are removed: 25 of 60 sites is a past rung's count, and 5 and 6 served it. The second reader's question whether a review's ruling binds is a term of the record (`concepts.md`). Checked: `final-splits/F-84/`; `rung-number-order-slips/REPORT.md` sections 1, 4 and 7; `reviews/foundations/judgement.md` section 3; `Specification/basic/expressions/typecase.tex`.
- **F-89: apply.** The opening is the check's, one claim, and it holds: `LeftRange2D`, `RightRange2D` and `FullRange2D` extend `BoundedRange2D` (`Library/RangeInternals.fsi`). The evidence is corrected by settlement 11. The second reader's range kinds, `FORWARD_CMP`, compact kinds and prefix `#` are terms (`concepts.md`). Checked: `RangeInternals.fsi`; `assessment.md` settlement 11.
- **F-90: apply.** The body no longer restates the opening: "The distance stage finds no site in them (F-53, the distance)". The `QQ` sentence, kept for its receiver, reads "P-54's rule until the switch-over (P-54 gives the rule after it)", and P-54 does ("After the switch-over, `QQ` follows the float ruling"). The status words are cut. Checked: P-54; F-53; `check.md` F-90; `integers/judgement.md` G5.
- **F-91: apply.** The meet over an `OpenRange` is said as the report says it. Claim 4's removal holds: P-56 states `(:)`'s five cutting methods with their tests, and no live file cites F-91 for them. Checked: P-56; R-416.
- **F-92: apply, G5.** The opening holds one claim; the bound is marked as the report gives it ("at the default of `explorations/reviews/tuple-comparisons-judgement.md`, way 1b, on the curator's standing go, listed for his review"). "With `Unordered` on the right, ... `EqualTo` gives `Unordered`" agrees with the report's reading of the specification's table and with F-421's claim. R-1211 is the row that `plan.md`'s head settles. The second reader's doubt whether the bound is settled is the record's term "a worker's choice" (`concepts.md`); review-queue item 213 already holds the open question. Checked: `rung-tuple-orders/REPORT.md` sections 1 and 1.2; F-421; `plan.md`, "Givers".
- **F-93: apply.** The inverted "which" is gone: "A type that declares its own `|self|` keeps its own" is section 1.1's "A type with its own `|self|` keeps it". "One for each of the three shapes" is right: the report's shapes A, B and C are the size, the relational predicate and the default pairs, the entry's three claims. Checked: `rung-generator-size/REPORT.md` sections 1 to 1.3.
- **F-276: apply.** Claim 2 is a pointer to F-249, its owner. Claims 3 and 4 (54 errors on climb batch 21's base; the list of landed fixes) are removed by the decision test alone, as the overloading judge asks: the fixes are in, the distance is 0 (F-53), and a regression shows in the distance stage. R-342's and R-611's words are the rows'. The second reader's "who refuses" is the old text's; the action, `excludes { String }` or the meet, is the same either way. Checked: R-342; R-611; `overloading/judgement.md`, "For the chunks that follow".
- **F-278: apply.** The check's wording holds against its source: "The qualified name matters on the compiled path and in the desugarer's reading", and walk refuses a program's own `Index` since "the library's new trait name is reserved in every program, as every library type name is" (`rung-index-bound/SKEPTIC.md`). R-805 and R-806 are classed as the rows class them. Claim 3 (191 to 67) is removed. Checked: `SKEPTIC.md` findings; R-805; R-806.
- **F-119: apply.** The bounds and `I extends Index` read so in the api's block. Checked: `Library/FortressLibrary.fsi`, the scalar extension.
- **F-133: apply, G3.** The fidelity fix holds: the full sequential ranges declare `map[\G\](f: ZZ32 -> G): SimpleMappedSeqIndexed[\ZZ32, G, ZZ32\]` (`Library/RangeInternals.fsi`, `CompactFullSeqScalarRange` and `StridedFullSeqScalarRange`), so a mapped range's elements are of any type and its index is `ZZ32`. "Under walk" bounds the mapped example to the walk test. "Clauses' values" is R-480's guard: `case x of r =>` with `r: R`, `R` bounded by a range. Checked: `RangeInternals.fsi`; R-480; R-522; R-661.
- **F-230: apply.** The limit and its evidence are settlement 4's, from the team's comments on each `UPLUS` and `Map`'s `fromCopiedArray`. The second reader's "limit, not a departure" is a term (`concepts.md`). Checked: `assessment.md` settlement 4; `check.md` F-230.
- **F-249: apply.** The condition holds against its source: "Inside FortressLibrary, `"s" || 5` still reached FlatString's own `||`, because FortressLibrary imports FlatString's api, which declares it". Claim 6 (the probe's depth 1) is removed: the report's section 12, decision 3, which the entry names, holds the way not taken. Checked: `perf-probes/symbolic-operators/REPORT.md` section 2.4.
- **F-152: apply.** The element bound is the whole bound, `T extends { Number, MultiplicativeRing[\T\] }`, and the api has `Vector` and `Matrix` extend `AdditiveGroup` and exclude `AnyMultiplicativeRing`. R-293 is a `design limit`. Checked: `Library/FortressLibrary.fsi`, `Vector` and `Matrix`; R-293.
- **F-154: apply.** R-254 holds the message, the `ProgramError` and the catchable workaround (a `requires` contract). Checked: R-254.
- **F-156: apply.** The limit is settlement 8's. The second reader's doubt (add them, or leave them) is answered by the skill's `library.md`, to which the entry points; no row is to be filed. Checked: `assessment.md` settlement 8.
- **F-157: apply.** "(R-299, whose 54 its own timings do not give)" is true: R-299's own timings at n = 64, 1379 to 1499 against 22 to 26 ms, pair as 63 and 58, the ratios that `diag-override.md` gives. The measurements stay, bounded to `b176a4b79`; R-298 and R-299 are for the coordinator to close. Checked: R-298; R-299; `check.md` F-157.
- **F-158: apply.** R-467 is cut (`FIXED`) and its property kept. The array diamond is in `concepts.md`.
- **F-159: apply, merged into F-229, G1.**
- **F-229: apply, G1.** The check's three findings are closed: the written static arguments are back, "each with its static argument written"; half of claim 3 is back, "Their compiled runs used the compiler's prelude, not the one library", which bounds what the checker's acceptance shows for decision A; and the bound's text with why `Number` fails. "(P-84, decision A; P-85, its return after the switch-over)" follows P-85's own words ("return after the switch-over with the array decisions A, B and D"). Settlement 6 is said as "by reading". Checked: old F-159 and F-229; `check.md` F-159 and F-229; P-84; P-85.
- **F-264: apply.** The `CastError` case's kind is stated ("observed in the rung's review, and no test asserts it"). Claim 10, the walk comparison made when the casts landed, is removed: the casts' values have their test. Checked: `check.md` F-264.
- **F-279: apply.** Only line numbers leave.
- **F-284: apply.** The line numbers give way to the specification's section, whose name the check read.
- **F-317: apply.** Kept against the map's "not about the tree": the rule keeps evidence of the team's intent, and a worker on array decision A (P-84, P-85) would otherwise cite the revival's comment as the team's. Checked: `assessment.md` settlement 13 and difference 1.
- **F-170: apply.** R-485 is cut (`FIXED`), the sections are named, and the two examples are named from settlement 10.

Every removal passes the test of "What stays, and what is removed": F-81's 5, 6 and 7 (F-278, the past rung's declared types, F-85), F-83's 1 and 2 (the distance at 0; a past repair's form), F-84's 2, 5 and 6 (a past rung's count and its two satellites), F-91's 4 (P-56), F-276's 3 and 4, F-278's 3 (one run's counts; the distance at 0), F-249's 6 (a way not taken, in the report), F-159's 3 (the probes' names), F-229's 9 (F-53), F-264's 10 (a landing's comparison), F-279's 2 (line numbers). The checker searched for live citers of each and found none; F-245's citation of F-276 is `final-repoint.md`'s line.

## Rows

- **R-729 and R-1079: applied.** By word diff against the ledger, each loses only its `F-N` and has its line citations refreshed and pinned to `835caab15` (`FortressLibrary.fsi:1782`, `:1901`; `array1` at `FortressLibrary.fss:2854-2865`, `array2` at `:3250-3261`), which I read at `HEAD`; the `Library` folder has not changed since `835caab15`. R-1079 also loses "The compiled path only.", which its claim's "compiled" says. Lengths with `wc -c` on the row's line, without its newline: R-729 1,161 bytes, its notes cell 684; R-1079 1,104 bytes, notes 686. Both are within 1,200 and 700. No row names an `F-N` or a `P-N`.
- **R-416: not applied here.** The chunk overloading's judged `final.rewrite` rewrites the same row: it cuts F-155 and F-91 and says F-155's substance in words ("Generic pairs so typed can load, where walk's whole-type reading finds the instances apart"). This chunk's line cuts the two numbers too, but says only "Generic pairs load." `ledger.py rewrite` takes whichever lands last, so landing both would lose those words. Gate 4 holds with overloading's line, and F-91's new line does not depend on R-416's text. This chunk's line also refreshes the line citation, `Library/RangeInternals.fss:129-172` at `835caab15`, where overloading's line keeps `:125-172` without a commit; that is for a later pass of R-416.
- **To close**, for the coordinator: R-298 and R-299, both `POSITIVE-VERIFIED` measurements, which F-157 keeps as measurements.

## The scratch run

On a copy at `/home/user/fortress/tmp/judge-arrays/` (FACTS, POSITIONS, the ledger and their histories copied at their paths; the rest of the tree linked in), with `--root`:
- `ledger-clarity/apply.py` on this folder: "row 729: rewritten (1161 characters)", "row 1079: rewritten (1096 characters)"; "apply.py: 2 changes".
- `record.py split F-84 final-splits/F-84/kept.md final-splits/F-84/new-1.md --dry-run`: one pointer to F-84 in the tracked files, F-265's (`FACTS.md:122`, "The library's result-only parameters are unbounded, as P-48 decides (F-84)"), for the claim that F-84 keeps. With a repoint file that keeps it: "F-84: split; F-422 new; 0 pointers repointed, 1 kept". F-422 lands in "The checker and the one library", F-84's section.
- `record.py apply final.apply --by 'the re-sort, chunk arrays'`: the 25 lines rewritten, "F-159: merged into F-229", "F-229: F-159 merged in, rewritten".
- `record.py check` and `record.py check --base HEAD`: "FACTS.md 348 entries, POSITIONS.md 107 entries; 0 failures; reported: from 34, size 2", the same as `main`'s check. `ledger.py check`: 1,235 rows, "0 fail the template". `ledger.py landing-check a8e937ab8`: "no finding". The copy's FACTS and POSITIONS hold no pointer to F-159.

Nothing on `main` was changed: `git status` shows no tracked file changed.

## Measures

- **Entries:** 27 at the base; 27 after (F-159 merged into F-229; one new entry split off F-84).
- **Characters:** 27,845 become 28,978. **Openings:** 5,139 become 3,417. Python `len` of each line, old at `main`, new from the scratch copy. The growth is the claims that come in: F-92 takes F-421's claim and the marked choice, F-133 takes three claims, and F-229 with F-159 goes from 3,288 to 2,869.
- **Claims** (197 in `plan.md` for the 27 entries; F-151's 13 are not in this run): kept 160; moved 15; sent to a row 4; kept for a receiver's chunk 1; removed 17.
  - Moved: F-82's 4 and F-90's 6 (F-133); F-90's 7 (F-83); F-84's 4 (the new entry); F-276's 2 (a pointer to F-249, which holds it); F-159's 1, 2 and 4 to 11 (F-229).
  - Sent to a row, a bare verdict kept: F-83's 7 (R-609's example), F-92's 3 (R-1211's example), F-133's 5 (R-480's cause), F-154's 2 (R-254's message and class).
  - For a receiver: F-90's 8 (F-131, chunk integers).
  - Removed: F-81's 5, 6 and 7; F-83's 1 and 2; F-84's 2, 5 and 6; F-91's 4; F-276's 3 and 4; F-278's 3; F-249's 6; F-159's 3; F-229's 9; F-264's 10; F-279's 2.
  - From a giver outside the chunk: F-421's claim 1, now in F-92.
- **Rows:** 2 rewritten (R-729, R-1079); R-416 proposed and left to the chunk overloading; 0 added.
- **Entries over 600 characters:** 22 of 27 old; 25 of 27 new (F-284 and the new entry are under).
- **Tokens that the writer stream wrote:** 209,387 (`writer-1.log`, context 209,387) and 40,896 (`writer-2.log`, context 381,281), 250,283 in all.
- **Each entry's length, old and new, and its opening's.** "Check" is the checker's table in `check.md`, on the text before the fix round; "New" is the final text, from the scratch copy.

| Entry | Old | Check | New | Opening old | Opening new |
|---|---|---|---|---|---|
| F-81 | 1,100 | 817 | 867 | 177 | 141 |
| F-82 | 853 | 620 | 631 | 199 | 142 |
| F-83 | 1,327 | 1,463 | 1,568 | 259 | 153 |
| F-84 | 1,454 | 1,216 | 1,199 | 397 | 185 |
| F-84's new entry | | | 506 | | 123 |
| F-89 | 592 | 650 | 695 | 135 | 131 |
| F-90 | 1,753 | 1,211 | 1,229 | 678 | 209 |
| F-91 | 602 | 673 | 757 | 114 | 114 |
| F-92 | 581 | 1,137 | 1,458 | 169 | 114 |
| F-93 | 518 | 848 | 904 | 191 | 76 |
| F-276 | 1,428 | 802 | 859 | 208 | 164 |
| F-278 | 1,557 | 1,425 | 1,506 | 288 | 187 |
| F-119 | 830 | 931 | 931 | 147 | 147 |
| F-133 | 1,229 | 1,844 | 1,934 | 54 | 114 |
| F-230 | 768 | 1,004 | 1,004 | 152 | 74 |
| F-249 | 1,131 | 934 | 1,070 | 169 | 115 |
| F-152 | 641 | 885 | 943 | 119 | 81 |
| F-154 | 965 | 954 | 954 | 142 | 86 |
| F-156 | 569 | 660 | 660 | 101 | 101 |
| F-157 | 1,111 | 1,125 | 1,148 | 212 | 120 |
| F-158 | 630 | 622 | 622 | 91 | 91 |
| F-159 | 1,735 | merged | merged | 207 | |
| F-229 | 1,553 | 2,575 | 2,869 | 191 | 148 |
| F-264 | 2,099 | 1,849 | 1,913 | 253 | 253 |
| F-279 | 913 | 871 | 871 | 110 | 110 |
| F-284 | 456 | 489 | 489 | 90 | 90 |
| F-317 | 763 | 705 | 705 | 187 | 108 |
| F-170 | 687 | 686 | 686 | 99 | 40 |
| Total | 27,845 | 26,996 | 28,978 | 5,139 | 3,417 |

## For the coordinator

- **Rows to close:** R-298 and R-299 (`POSITIVE-VERIFIED`). If R-299 is rewritten before it closes, its "13-54×" is to read 58 to 63 at n = 64 (`run-c4/probes/vocabulary/diag-override.md`, "Timings against R-299").
- **R-416:** see "Rows". The chunk overloading's line stands; its unpinned `:125-172` is for a later pass.
- **F-151** is not in this run. The comprises judge asks this chunk whether F-151's pointer to F-227 for the checker's acceptance of `squaredNorm(me)` stays, since F-227's final line says that the array family no longer meets its case. With F-151 unchanged here, the pointer stands as at the base; a later pass on F-151 rules it.
- **The new entry's number:** `record.py split` gives it at landing (F-422 on this copy; the classes chunk's copy also gave F-422, so the real numbers depend on the order of landing).
- **For the skill writer** (`concepts.md`, "For the skill writer"): `sources.md:654` cites a section of `revival-changes.md` on `IntMap`'s `UPLUS` that does not exist; the property is F-230's.

## For the chunks that follow

- **Kept in a giver for a receiver's chunk:** F-90's sentence "`QQ`'s `ceiling` and `truncate` raise `DivisionByZero` at +∞, −∞ and 0/0, P-54's rule until the switch-over (P-54 gives the rule after it); `tests/NumberOrderListDeclarations.fss` checks it.", for F-131, chunk integers. The integers judge rules it removed, not taken into F-131 (`integers/judgement.md`, G5): P-54 and R-795 hold it. Once both chunks have landed, the applier cuts that sentence from F-90 by these words. The test is not lost: F-84 keeps it for its own claim. Note that the integers judge quotes the base's words ("P-54's present rule"); the words above are the ones in F-90's final line.
- **Claims of a giver outside the chunk that now stand in this chunk too:** F-421's claim 1, now in F-92. The natives chunk keeps it in F-421 as "The one library's `CMP` agrees with `<`, and `LEXICO` at `Unordered` follows the specification's table: a total comparison gives itself, and `EqualTo` gives `Unordered`." (`natives/proposals.apply`). Once this chunk lands, the applier cuts it from F-421 by the natives judge's line.
- **Claims whose home departs from the map or lies outside the chunk:** F-84's claim 4 is a new entry, not kept in F-84. F-81's claim 7 is removed against the map's "stays": F-85 (chunk inference) holds it, in its base line and in its proposed line. F-84's claims 5 and 6 and F-91's claim 4 are removed against the map's "stays". F-157's claims 4 and 5 stay in F-157 as measurements, against the map's move to R-298 and R-299. F-317 stays against the map's removal. F-90's claim 9 is not copied to F-133 or F-83, against the map. F-90's claim 8 is removed, not moved to F-131 (the integers judge's ruling, above).
- **Waiting for a later pass of F-276:** the numerals judge keeps in F-259 two sentences whose home is F-276 ("`opr ||(a:Any, b:String)` is ... `FlatString`'s api states its component's header, with no `opr ||(a:FlatString, self)`." and "So a tuple or `()` concatenates on the left of a string, ..."). This chunk's `plan.md` does not name them, so this run did not take them into F-276; they stay in F-259. When a pass takes them, it repoints F-83's "(F-259, the `extends Any` rule and `String`'s `||` over `Any`)" to F-276 and `sources.md:741` as the numerals judge says.
- **Waiting for the pilot's chunk inference:** its judge sends F-51's claim 2 to F-119 and F-151, held there with its group. This run did not add it; F-51 keeps it.
- **`repoint.md`'s part for the applier**, applied (`final-repoint.md`): F-245's "the library's known fixes clear 54 (F-276)": cut the pointer, since F-276 no longer names the known fixes. Once the chunk overloading has landed this is moot: it merges F-245 into F-281 and cuts that breakdown.
- **The chunk overloading's lines on this chunk:** F-81, F-276 and F-278 in `final.apply` cite no F-245, as overloading's `final-repoint.md` asks. If its `record.py merge F-245` runs first and rewrites their "F-245" to "F-281", this chunk's `record.py apply` replaces those three lines whole, so nothing is left to cut.
- **R-416:** the chunk overloading's line, not this chunk's (see "Rows").
