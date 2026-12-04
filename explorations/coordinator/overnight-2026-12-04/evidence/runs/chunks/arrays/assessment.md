<!-- The assessor's settlements for the re-sort chunk "arrays" (28 entries of FACTS), read at HEAD b621bf97a (FACTS and the ledger unchanged since a8e937ab8): for each entry its six marks, each settlement with its source, each failing check with its quoted passage, each difference between the map and the rules of tools/record-clarity/resort.md, and its disposition. Nothing was run; every settlement is a bounded read of the code, a test, a row, a report or the history. -->

# The chunk "arrays": the assessment

Marks per entry, in the order scope, present meaning, evidence, comprehension, ownership, consistency: P pass, F fail, U unresolved. A check that passes has no line of its own. "Opening", "line number", "restated row" and "closed row" are the rules of `resort.md` beside the six checks. "Map" is the sorting map's line in `plan.md`; "rule" is `tools/record-clarity/resort.md`.

Dispositions here: **reword** where the claims stay where they are and only wording, the opening, a pointer, a line number or a status word changes; **reorganize** where a claim comes in, leaves for another entry, a row or the history, or the entry splits, merges or is removed.

Counts: keep 1 (F-151); reword 13 (F-89, F-93, F-119, F-152, F-154, F-156, F-157, F-158, F-170, F-230, F-279, F-284, F-317); reorganize 14 (F-81, F-82, F-83, F-84, F-90, F-91, F-92, F-133, F-159, F-229, F-249, F-264, F-276, F-278); investigate 0. Every entry but F-151 goes to rewrite.

## Settlements of the chunk's open points

1. **F-84, `research/extracts/ParkPOPL2019.txt:437-438`.** Holds. Lines 437-438 read "Bottom, used below, is a subtype of every type but is intentionally not expressible in the surface syntax". `Library/CompilerLibrary.fsi` holds `fail(s: String): Zilch` (line 33); `0886e9654` (Steele, 2011-06-13) put `fail(s: String): None` in place of `fail[\T extends Any\](s: String): T`, the name `None` later `Zilch`. The source of claims 7 and 8 (the prelude's form, and why it does not bind the one library) is `reviews/foundations/judgement.md` section 3, "The prelude question", the `fail(s: String): Zilch` item, which the entry does not cite: its "Detail" names only the rung's sections 1, 4 and 5, and none of them holds `Zilch`. Claim 8 is that review's ruling, not a worker's choice in the rung. The unbounded parameters (claim 1) are the curator's answer of 2026-10-03, item 20 (`rung-number-order-slips/REPORT.md` section 1), byte for byte the team's declarations (`Library/FortressLibrary.fsi`, `fail[\T\](s:String):T`; `FortressBuiltin.fsi`, `builtinPrimitive[\T\]`; `List.fsi`, `opr BIG <|[\T\]|>`).
2. **F-90, the status words and "(F-53, which lists the five)".** The status words were not cut: the entry still holds "(P-53, built)", "P-54's later change, after the switch-over, is still to build" and "(R-661, open)". Cut all three: "It builds P-53" is the form for the first; the second half of claim 8 is P-54's and R-795's (the map's own cut); R-661's status is the row's. F-53 today names fourteen components and gives the distance as 0, so it lists no five. Mend claim 9 to "the compiled checker accepts them: the distance has no site in them (F-53, the distance)" or the like. R-661 already holds claim 6's description, its `SUFFIX_SUM` site and the workaround `seq((0 # n).reverse)`; the bare verdict suffices.
3. **F-93, whose design.** A worker's choice, not the curator's or the coordinator's: the rung built it "at the default of `explorations/reviews/generator-size-judgement.md`, ways 1, 3 and 6, on the curator's standing go, listed for his review" (`rung-generator-size/REPORT.md` section 1). PLAN item 45 and review-queue item 39 hold the pending answer and cite F-93, so the claim stays and is marked: "the default of the generator-size judgement, ways 1, 3 and 6 (report section 1)", with no queue item in the entry.
4. **F-230, claims 4 and 5, a key repeated with the same value.** Not a departure; no row. The specification names only the different value as the error (`basic/expressions/comprehensions.tex`, "Comprehensions": "If e1 produces the same value but e2 a different value ... a KeyOverlap exception is thrown") and says nothing of the same value. The team's design throws on any shared key: the comment above each of `IntMap`'s four `UPLUS` declarations ("throws the %KeyOverlap% exception when a key occurs in both maps") and `Map`'s `fromCopiedArray` ("Complain about duplicates", `if pk = ck then throw KeyOverlap`). By the rule it is a limit, kept with the text's words. Its evidence differs from the entry's: the same-value case was observed in the rung's probe (`{k MOD 3 |-> 7 | k <- 0#4}` threw after, nothing before; report section 6) and is asserted by no test, by decision 8 of section 9 ("The same-value repeated key is not asserted in any test, since the text names only a different value"); `IntMapComprehensionRepeatedKey.fss` asserts only different values.
5. **F-151, claim 5, "no run measures what now keeps a scalar `T` apart from `String`".** A limit of claim 4's evidence (what is not run), which "The shape of an entry" lists among an entry's limits. It stays as written; it is no plan.
6. **F-159, claim 7, walk's present load check on the pair.** Settled by reading, not run. The pair is the probe `WayASpec.fss` (in the tree before `84aef6a4f`: `git show 84aef6a4f^:explorations/reviews/array-design-ways/probes/WayASpec.fss`): `mk[\T\](w: () -> T, x: T): Arr[\T\]` beside `mk(w: () -> RR64, x: RR64): Arr[\RR64\]`. In `OverloadedFunction.validOnDeclaredDomains` the plain domain lies inside the generic's, and the pair is valid only if `Arr[\RR64\]` is below `Arr[\T\]` with `T` standing for itself (false: `Arr` is invariant) or `returnRuleAtObjectArguments` holds; it does not, since no parameter type fixes `T` (`fixedByArgument` reads only a generic type's instance or a tuple, not the arrow `() -> T`) and the result `Arr[\T\]` is neither `T` nor a tuple. So walk's present check still refuses the pair, by the Return Type Rule. The writer may state it so, "by reading", in F-229, or keep the claim as a limit as it stands.
7. **Rows that no other entry names.** F-152, claims 3 to 6: each row holds the sentence's substance (R-292 rank 3's lack of an algebra; R-293 the exclusion of `AnyMultiplicativeRing`; R-371's notes the ring carrier "whose `+` fails"; R-24's notes "the compiled path desugars only `T^(n BY m)`", so "neither path takes it" agrees). The sentences are bare verdicts; nothing goes to a row. F-157, claims 4 and 5: R-298 and R-299 are `POSITIVE-VERIFIED` measurements, so by the rule the entry keeps the measurement, bounded to `b176a4b79`, and `proposals.md` lists both rows for the coordinator to close (against the map, item 2 of the next list). F-279, claims 3 and 4: R-808 is `FIXED` and no longer cited; they are properties. Claim 7's row, R-1161 (`NEGATIVE-BOUNDED`), holds its description.
8. **No row named.** F-91, claim 4: no defect. `(:)`'s five cutting methods fail by the curator's decision P-56, with its five tests `tests/TrivialOpenRange*Stop.fss`. F-156, claim 1: no row. The specification names no reshape, plane, gather, outer product or ravel (grep of `Specification/` finds only matrix unpasting), and no ledger row holds them (`ledger-find`, and grep for each word), so by the rule it is a limit, kept in the entry. It still holds: `grep -w` over `Library/*.fsi` finds none of them.
9. **Today's checks.** F-156: "question 5" is item (5) under the heading "The five questions" of `run-c4/probes/vocabulary/REPORT.md`; cite it so. F-276: settled for the row. R-342's notes now say that "The check runs only when walk analyses the library again ..., for a program's `\|\|` that can meet `String`'s too", which agrees with claim 5.
10. **F-170, the behavioural claims.** Read against the tree: `Specification/basic/expressions/ranges.tex`, section "Ranges", states claims 1 to 4 (the components are ℤ32, an integer numeral and a `nat` or `int` parameter convert, any other integer type is a static error, a wider counter widens each element). The two respelled examples are `SpecData/examples/basic/Expr.Do.mySum.fss` (`mySum(i:ZZ32):ZZ64`) and `SpecData/examples/advanced/Generators.GeneratorDefn.fss` (`BlockedRange(lo: ZZ32, hi: ZZ32, b: ZZ32)`), both under the folders that F-114 says `ant testSpecData` runs.
11. **F-89, the empty ranges' test.** `#(0,3)` empty is asserted by `tests/RangeDeclarations.fss` (`|#(0,3)|` is 0 and `isEmpty`), not by `tests/RangeKindBodies.fss`, which asserts `#0` and the comparisons. No test of the tree asserts `#(0,n,m)` (grep for `#(0` over the test folders); the rung's skeptic measured it (`rung-range-types/REPORT.md` section 8, the skeptic's differential).
12. **F-82, claim 4, and F-83, claim 6: their report sections.** Both properties came on 2026-11-30 from `compile-ladder/rung-library-arrays-strings/REPORT.md` section 1 (item 3, R-603, the mapped sequential range's reverse; item 2, R-607, `FlatString.rangeContains`). Neither entry cites it. F-83's cited `rung-string-slips` section 9, item 10, says the `rangeContains` repair was deferred, the opposite of the present claim.
13. **F-317, claim 1.** Holds: `git blame` gives the block's comment (`Library/FortressLibrary.fsi`, "Scalar extension: an array of numbers and one number, either way round.") to `c2b4e2c95` (2026-09-23) and `581356f32` (2026-09-28); `353818213` is jmaessen's, 2008-07-28, "Immutable arrays of unboxed RR64".
14. **The subject without an entry**, "the library: AnyList and List": no entry is written here (plan.md). Nothing of this chunk goes to it.

## Where the map and the rules differ

1. **F-317, "not about the tree".** The map has it removed. The rule keeps it: "a claim of history that a decision needs, such as evidence of the team's intent, stays as evidence". The entry says which words of the library are the team's. A worker who argues the team's intent on per-type array storage (array decision A, P-84 and P-85, which return after the switch-over) would otherwise cite the revival's own comment as the team's. No skill says to check a comment's author by `git blame`. Keep it, reworded; its claim 2, the comment's content, can stay as what identifies the comment. The block's result type (the unsized `Array[\T,I\]`) is F-119's subject, but the api's own comment states it, so nothing needs to move.
2. **F-157, claims 4 and 5.** The map sends their descriptions to R-298 and R-299. Both rows are `POSITIVE-VERIFIED`: by the rule the entry keeps the measurement and `proposals.md` lists the rows for closing. If R-299 is rewritten first, its "13-54×" is to read 58 to 63 at n = 64, as `run-c4/probes/vocabulary/diag-override.md`, "Timings against R-299", gives; otherwise the entry's "(R-299, which says 54)" keeps the conflict explicit.
3. **F-91, claim 4, `(:)`'s five cutting methods.** The map keeps it. It is a claim on `TrivialOpenRange`, not on `narrowToRange`, and P-56 holds it whole with its tests. It changes no decision of a reader of F-91, so the test removes it, unless a live file cites F-91 for it (the writer searches `F-91+`).
4. **F-81, claim 7, `__bigOperator2`'s cast.** The map keeps it. F-85 states it, and F-81's own claim (the meets) does not need it: remove it.
5. **F-84, claims 5 and 6** ("The sites that it left have rows"; "F-263 holds the integer powers' types, and F-255 `List`'s ordering"). The map keeps them. They serve claim 2, the rung's 25 repairs, which the map cuts; without it they are a list of other entries. Remove them; claim 4, `MatchFailure` unchecked, stays as a property, its fixed row R-590's number cut.
6. **F-83, claims 1 and 2.** With the distance at 0 (F-53), "hold no site of the distance" is true of every component and changes no decision. Claim 2, "the declarations repaired for the checker are in forms that the library already uses", describes how a past repair was made, and the skill's library rules already guide a worker's next repair. Both fail the test of "What stays" as claims of their own. The new opening is the strings subject that F-83 owns, so it cannot be either of them.
7. **Moves into the chunk's owners, and their openings.** F-82's claim 4 (the mapped range's reverse) and F-90's claim 6 (`SUFFIX_SUM`'s loop, a strided range is no generator, R-661) to F-133. F-90's claim 7 (`String`'s `left` and `right`, P-53) to F-83. F-421's claim 1 (`CMP` and `LEXICO` on the comparison values) to F-92. Each move holds only if the owner's new opening names its whole subject: the library's scalar ranges (their index type, bounds, strides and mapped forms) for F-133; the library's strings and their concatenation for F-83; the library's order on tuples and on the comparison values for F-92. None of the three openings at the base leads a reader to the claim. Where the writer cannot word such an opening as one claim, the rule gives the claim a new entry, and `proposals.md` says so.
8. **F-276, claim 2, and F-249, claims 1 and 4.** Both entries state the same route: the `(String, String)` `||` reaches the objects' own `||` by `typecase`, and `"ab" || "cd"` stays a `FlatString` of depth 0. F-249's opening is that route, so F-276's sentence becomes a pointer to F-249.
9. **F-159, claims 7 and 9.** Their subjects' owners are F-252 and F-333, and the map moves them to F-229. They agree with the rule as the limit and the meaning of the probe's own claims, which travel with them. Claim 9 drops its status words "which is open".
10. **Rows that name an entry of the chunk**, to rewrite whole with the entry's number cut: R-416 (cites F-91 for `checkSelection`'s naming), R-729 (cites F-151 for the bound), R-1079 (cites F-229 for `array1`'s `typecase`). This holds although F-151 is kept.
11. **Closed rows cited** whose numbers go (the property stays): R-590 (F-84), R-467 (F-158), R-485 (F-170, cited "fixed"). R-722 (F-229, `FIXED`) may stay only as the evidence for the witness's reason; otherwise its number goes too.
12. **For the skill writer.** `.claude/skills/fortress-repo/references/sources.md:654` cites "`revival-changes.md`, "`UPLUS` of `IntMap`s on a shared key"", a section that `revival-changes.md` does not hold (no line of it names `IntMap` or `KeyOverlap`). The property is F-230's.

## The entries

### F-81: reorganize
Marks: P F P P F P. Opening: fails (a second claim, with a number).
- Present meaning F: "F-245's measurement found other invalid pairs, among them `Indexed`'s three subscripts in 17 types, valid since the index bound (F-278). The rung that added these meets also set the declared types listed in report section 1 to what their bodies answer." This is the batch's work (the map's history claims 5 and 6, cut).
- Ownership F: the opening holds F-281's claim, "and the checker checks every operator (F-281)"; "`__bigOperator2`'s fused branch, whose arm's type the `typecase` cannot show, casts its result to the declared `O0` (F-85)" is F-85's (difference 4).
- Evidence: `tests/LibraryMeetDeclarations.fss` exists; `rung-library-meets/REPORT.md` section 1 exists; the distance's 0 is F-53's.

### F-82: reorganize (split)
Marks: P P F P F P.
- Ownership F: "The full sequential ranges' `map` answers a `SimpleMappedSeqIndexed`, whose own `reverse` is a `SimpleMappedIndexed` over the range's reverse" is a claim on ranges; it moves to F-133 with its test (`tests/RangeDeclarations.fss` asserts `mapped(7,5,3,1)`; copied) and its report section (settlement 12; difference 7).
- Evidence F: "Detail: `compile-ladder/rung-range-meets/REPORT.md` section 1." does not hold the present `reverse` (settlement 12).

### F-83: reorganize
Marks: P P F P F F. Opening: fails (two claims, a number).
- Opening and ownership F: "hold no site of the distance, the compiled checker's errors in that library (F-53), and the declarations repaired for the checker are in forms that the library already uses" (difference 6). Takes F-90's claim 7, `String`'s `left` and `right` answer `Just(c)`, as "It builds P-53", with `tests/StringPieces.fss`.
- Evidence F: "Detail: `compile-ladder/rung-string-slips/REPORT.md` sections 4 and 8." does not hold claim 6, whose source is `rung-library-arrays-strings` section 1, item 2 (settlement 12).
- Consistency F, with R-609: "is completed from the axis's right end, not from its left as `l:b:c`". R-609 says it is "completed by counting back from `b` in steps of `c`". The axis's right end is not `b`. Restated row: "`"abcdef"[:3:2]` is `bd`, not `ac` (R-609, a library bug; ...)": the example and the class are the row's. The bare verdict stays, in the row's words, with its expected failure.

### F-84: reorganize
Marks: P F F P F P. Opening: fails (a second claim, history). Line numbers: `Library/CompilerLibrary.fsi:33`, `research/extracts/ParkPOPL2019.txt:437-438`.
- Present meaning F: "and the same rung repaired 25 of the compiled checker's 60 one-off error sites in numbers, orderings, `List` and natives" (the map's cut claim 2); "The rung also made `MatchFailure` an unchecked exception".
- Evidence F: claims 7 and 8 have no cited source that holds them: "Detail: `compile-ladder/rung-number-order-slips/REPORT.md` sections 1, 4 and 5." Their source is `reviews/foundations/judgement.md` section 3 (settlement 1), which keeps the line numbers.
- Ownership F: "The sites that it left have rows (report section 5). F-263 holds the integer powers' types, and F-255 `List`'s ordering." (difference 5).

### F-89: reword
Marks: P P F P P P. Opening: fails (three claims joined: "have bounded kinds, their comparisons are declared at the `ZZ32` kinds, and `#(0,n)` is empty").
- Evidence F: "Gated by `tests/RangeKindBodies.fss`." The empty `#(0,n)` is `tests/RangeDeclarations.fss`'s, and no test asserts `#(0,n,m)` (settlement 11).
- The map says it stays as it is; the opening and the evidence keep it from keep.

### F-90: reorganize (split)
Marks: P F F P F P. Opening: fails (a list of five claims, numbers F-151 and F-264).
- Present meaning F: "(P-53, built)"; "P-54's later change, after the switch-over, is still to build"; "(R-661, open)" (settlement 2).
- Evidence F: "(F-53, which lists the five)" (settlement 2).
- Ownership F: four subjects. Claims 1 to 5 stay; claim 6 to F-133; claim 7 to F-83; claim 8 stays here until the chunk integers lands, then F-131 (plan.md, "Receivers"), its second half cut now. Claims 9 and 10 are copied with each part.

### F-91: reorganize
Marks: P P P P F P.
- Ownership F: "`(:)`'s five cutting methods fail (P-56)." is on `TrivialOpenRange`; P-56 holds it (settlement 8; difference 3). The rest passes: `checkSelection`, `checkSelection2D` and `checkSelection3D` are in `Library/RangeInternals.fsi`; R-416 is open and is the route of the entry's own claim; `tests/RangeNarrowKinds.fss` and `rung-range-kinds/REPORT.md` section 1 exist. R-416 names F-91 and is to be rewritten (difference 10).

### F-92: reorganize
Marks: P P P P F P.
- Ownership F: takes F-421's claim 1 with its test `tests/LexicoUnorderedWalk.fss`, its source `Specification/advanced-lib/comparison.tex`, "Top-level Total Comparison Values", and its report section (plan.md, "Givers"; difference 7). The two join at "Unordered deciding elements give `false`, or `Unordered` for `CMP`". Restated row: "and for numbers of two run-time types at one position, whose join it takes (R-1211), as `(1,2) < (1,2.5)`": the cause and the example are R-1211's; its test `tests/TupleOrderMixedRefused.fss` holds the example. The cited row is right (R-1211, not R-511).

### F-93: reword
Marks: F P P F P P. Opening: fails (three claims).
- Scope F: "A generator's size is a counted default on `Generator`" states a worker's choice as an established design (settlement 3).
- Comprehension F: "`increasing((0#4).reverse)` fails where it held": "fails" reads as a raise; the report's section 6 means the predicate is false where it was true.

### F-276: reorganize
Marks: P F P P F P. Opening: fails (a second claim, history). Line numbers: `Library/FortressLibrary.fsi:2672-2691`, `Library/String.fsi:17-19`, `:29-31`.
- Present meaning F: "with the known fixes beside them, the full check of symbolic operators loses the library's 54 known-fix errors"; "With these alone on climb batch 21's base the full check went 191 to 137, the 54 of F-245 gone and none come; the stock count stayed 3 and the distance 5." (the map's claims 3 and 4, cut).
- Ownership F: "the `(String, String)` `||` reaches `FlatString`'s and `Concatenable`'s own `||` by `typecase`, ... so under walk `"ab" || "cd"` stays a `FlatString` of depth 0" is F-249's subject (difference 8).
- Evidence: R-342 agrees now (settlement 9).

### F-278: reorganize
Marks: P F P P F P. Opening: fails (two claims: the subscripts' validity, and "a tuple type whose element types are all `Index` types is an `Index`, outside `Object`, on both paths").
- Present meaning F: "(191 to 67 with this change alone, on climb batch 21's base, F-245)" (the map's claim 3, cut).
- Ownership F: the opening's second claim.
- Checked: R-805 and R-806 are `NEGATIVE-VERIFIED` and hold their descriptions; the sentences are near-bare verdicts. Walk's refusal of a program's own type named `Index` is the skeptic's observation (`rung-index-bound/SKEPTIC.md`, "the library's new trait name is reserved in every program, as every library type name is"). By reading, it agrees with the on-demand import rule (`basic/components/source-code.tex`: a name declared in the component is imported too, and "any nonfunctional declaration must not be overloaded"), so it is a limit, not a defect.

### F-119: reword
Marks: P P F P P P.
- Evidence F: "Detail: `reviews/library-scalar-extension-review.md`, change 1." That review gives the block "for any element type under `Number` and any index type". The present bounds, "`T` is bounded by `Number` and `AdditiveGroup[\T\]` for `+` and `-`" (and `I extends Index`), are read in `Library/FortressLibrary.fsi`, which the entry does not say. State the bounds' evidence as read in the api; the review stays as the block's origin.
- The map says it stays as it is. Claims 4 and 5 (the cold cache, F-269) are the limit of the test's evidence and stay.

### F-133: reorganize
Marks: P F P P F P.
- Present meaning F: "Open under walk:" (a status word).
- Ownership F: restated row R-480: "a `case` with no comparison operator compares by `=` where the specification gives ∈, so the clause never matches. This holds where the guard is typed by a type variable bounded by a `Contains` type ..., or by a union of them (R-480)". R-522 is stated twice ("(R-522, below)" and "a strided range whose elements fit, but a difference of whose bounds leaves `ZZ32`, raises `IntegerOverflow` at construction (R-522)"). It takes F-82's claim 4 and F-90's claim 6 (difference 7). R-479, R-480, R-481, R-514 and R-522 are open and hold their descriptions; the four tests exist.

### F-151: keep
Marks: P P P P P P. Plan.md: stays as it is. Opening: one claim, in the search's words. No line number, no restated row, no claim in or out. The bound reads so in `Library/FortressLibrary.fsi` (`trait Vector[\T extends { Number, MultiplicativeRing[\T\] }, nat s0\]`, and likewise `Matrix`). F-324 agrees on the norm and on `Number`. The judgement's sections exist, and "The bound is the default that `reviews/array-fork2-judgement.md` recommended" marks it as a choice, not the curator's. Claim 5 is a limit (settlement 5). R-729 names F-151 and is rewritten all the same (difference 10).

### F-152: reword
Marks: P P F P P P. Opening: fails (a second claim, "and their element must be a `Number`", F-151's subject).
- Evidence F: "Detail: `reviews/array-design-ways.md` section 2." Section 2 holds only the `T^n` claim (way D3). The algebra claims are read in the api (`Vector` and `Matrix` extend `AdditiveGroup` and exclude `AnyMultiplicativeRing`; `Array3` extends neither), and the vocabulary report's "The five questions" holds them; the entry names neither. The rows are settled (settlement 7).

### F-154: reword
Marks: P P P P F P.
- Ownership F (restated row): "Each product name is overloaded, so the stop reads "Failed to find any matching overload", with the argument types and their sizes. It is a `ProgramError` that no `catch` takes." This is R-254's message and claim; F-20 (chunk sizes) states it too. Keep the bare verdict with R-254.
- Evidence: the heading "What the shared nats catch: the mismatch probe" exists in `apl/mg/NOTES-swap.md` (the 2026-11-24 scout's "not matched" was wrong).

### F-156: reword
Marks: P P F P P P.
- Evidence F: "Detail: `run-c4/probes/vocabulary/REPORT.md`, question 5 and section A." (settlement 9). Claim 1 is a limit with no row (settlement 8). Claim 3, "Such an operation belongs in the library", restates `references/library.md`'s rule ("Put into this library a general declaration that a program had to write for itself"); it is a pointer to the skill and may stay so.

### F-157: reword
Marks: P P P P P P. Opening: fails (an example, and "this is the language's own idiom" as a second clause: "; this is the language's own idiom for a view of a runtime shape, as the library's own `TransposedMatrix` is"). Claims 4 and 5 stay as measurements, bounded to `b176a4b79`; R-298 and R-299 are listed for closing (difference 2). Sources hold: `reviews/c4-flatarrays-review.md` section 1 ("That is the language's own idiom for a runtime-shaped view"); `diag-override.md`, "Result" and "Timings against R-299".

### F-158: reword
Marks: P P P F P P.
- Comprehension F, a closed row's bare number: "so `copy` is declared on the meet too (R-467)". R-467 is `FIXED`; its number goes, and the property stays (difference 11). Otherwise sound: P-89, `tests/TabulateRungA.fss`, `rung-tabulate/REPORT.md` section 2, and the four factories in `Library/FortressLibrary.fsi`. The map says it stays as it is; the closed row keeps it from keep.

### F-159: reorganize (merged into F-229)
Marks: P P P P F P.
- Ownership F: a dated probe whose present state F-229 holds. The map moves claims 1, 2 and 4 to 11 to F-229 and cuts claim 3 (the probes' own declarations). Claim 7 is settled by reading (settlement 6). Status word: "which is open (P-85)" (difference 9).

### F-229: reorganize
Marks: P P P P F P.
- Ownership F: "The distance stage measures the compiled checker's acceptance; it reports, and does not turn the gate red." is F-53's (the map's claim 9, cut). Takes F-159's claims (the merge). The three tests exist; R-729 is `CONTESTED` and stays as a limit with its row; R-722 is `FIXED` (difference 11). R-1079 names F-229 (difference 10).

### F-230: reword
Marks: P P F P P P. Line numbers: `Library/IntMap.fss:520`, "(`:727-730`)", `Library/Map.fss:161-168`.
- Evidence F: "Gated by `tests/IntMapUplusSingleton`, `IntMapUplusManyEntry` and `IntMapComprehensionRepeatedKey`." No test gates claim 4, the same value (settlement 4). The map says it stays as it is; the line numbers and the evidence keep it from keep. The writer may mark the repair as the coordinator's call on L.skeptic.3, by the team's own comment (`sources.md:654`).

### F-249: reorganize
Marks: P F P F P P. Line numbers: `Library/String.fsi:17-19`, `:29-31`.
- Present meaning F: "a top-level meet with `Concatenable`'s body, which a probe tried, gave a `CatString` of depth 1" (the map's claim 6, cut).
- Comprehension F: "a program that imports only the prelude": in the record "the prelude" is the compiler's prelude (`CompilerLibrary`), and here it means a program that imports no api under walk. "as it was while `String`'s abstract `opr ||(self, b:String)` stood (F-276)": F-276 states no such thing.

### F-264: reorganize
Marks: P F P P P P. Line number: "(`Library/FortressLibrary.fss:33-37`)".
- Present meaning F: "When the casts landed, no walk value moved in the 42 test files that use the array family, compared value by value, or in four array demos; every test of the interpreter's suite passed, and so did microGPT's quick pair." (the map's claim 10, cut; claim 8 has its test, `tests/VectorMatrixCastsWalk.fss`).

### F-279: reword
Marks: P P P P P P. Line numbers: "(`Library/FortressLibrary.fss:3008`, `:3403`, `:3382`; `:2711`)", "(`:3083`)" (the map's claim 2; the report keeps them). Claims 3 and 4 are properties since R-808 was fixed; R-1161 holds claim 7 (settlement 7). The three tests and both report sections exist.

### F-284: reword
Marks: P P P P P P. Line numbers: "(`Library/Generator22D.fss:144`, `:145`, `:150`)", "(`Specification/basic/operators/opr-overview.tex:125-128`)". The text holds (`DIV` at those lines; the specification: integer `/` "the result is rational"). The map says it stays as it is; the line numbers alone keep it from keep. Name the specification's section, "Multiplication, Division, Modulo, and Remainder Operators" (as F-421 does), in place of its lines.

### F-317: reword
Marks: P P P P P P. Opening: fails ("so a claim of the team's intent on per-type array storage cites Maessen's commit `353818213` instead" is a second claim, what it means for the work). Claims verified (settlement 13). The map has it removed; difference 1 keeps it.

### F-170: reword
Marks: P F P P P P. Opening: fails (a second claim, "and its own ranges over wider integer types are respelled"). Line numbers: "`Specification/basic/expressions/ranges.tex:42-60` and `:90-111`" (name the section, "Ranges", and the decision record keeps the lines).
- Present meaning F: "(R-485, fixed)": a status word and a closed row's number. The specification now settles R-485's question in the text that the entry cites. The behavioural claims hold (settlement 10).
