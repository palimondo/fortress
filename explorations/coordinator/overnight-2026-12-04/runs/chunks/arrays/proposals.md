<!-- The writer's proposals for the re-sort chunk "arrays" (27 entries of FACTS; F-151 stays as it is), 2026-12-04: for each entry the clean line, where each claim of plan.md now stands, each departure from the map, each sentence added, and the questions for the curator. -->

# The chunk "arrays": the writer's proposals

The clean lines are in `proposals.apply` and `clean.txt`; they are not repeated here. "Claim N" is the claim's number in `plan.md`. "Removed" names the decision that I looked for. Meaning is unchanged in every entry, except where a claim found false or beyond its support is fixed; each fix names its source.

Sizes: the 27 entries held about 28,200 bytes; the 26 new lines hold 27,046 bytes, with F-421's claim and F-159's claims taken in. `record.py check` gives each entry's length.

## The fix round, from `check.md` and `cold-read.md`

- F-81: the opening says "every Meet Rule pair of methods that one type provides, inherited ones included"; the two reasons are one, from the report's section 1: the specification admits no declaration on the meet of two functional methods with `self` at different positions; the `||` families' pair is said in the past, as functional methods.
- F-82: "The range types' declared types".
- F-83: R-609's verdict names arrays and lists too and "the axis's left end", in the row's words; F-259's pointer has words.
- F-84 (rule): `MatchFailure` goes to a new entry (`splits/F-84/`), since its subject, the library's exceptions, has no owner, and it changes a decision: whether a `catch e CheckedException` takes a failed `typecase`. Its test is `tests/TypecaseNoMatchUncheckedWalk.fss`, its source the specification's `typecase.tex`, its report sections 4 and 7. F-84 has no line in `proposals.apply` now: its kept line is `splits/F-84/kept.md`, and names the Types chapter's file. Question 1 of the first round is withdrawn.
- F-89: the opening says what the kinds extend; the evidence names the rung's review.
- F-90 (rule): the body no longer restates the opening: "The distance stage finds no site in them". The `QQ` sentence for F-131 now reads "P-54's rule until the switch-over (P-54 gives the rule after it)"; the quote below is updated.
- F-91: which meet the kinds declare, from the report.
- F-92 (rule): a one-claim opening; the bound marked as a worker's choice, at the default of the tuple-comparisons judgement, way 1b (`rung-tuple-orders/REPORT.md` section 1; review-queue item 213 holds it); "an element whose type is not a partial order, as `()`"; the declared operands' example; `LEXICO`'s side and its three answers.
- F-93 (fidelity, rule): the opening is the counted default alone; "A type that declares its own `|self|` keeps its own"; the judgement's ways said plainly.
- F-276: the `XXX` test's words (R-611).
- F-278: the checker's qualified name and walk's refusal are no longer joined as one rule; the rows' kinds named.
- F-133 (fidelity): the opening says a mapped range is indexed by `ZZ32`, since its elements are of any type (`RangeInternals.fsi`, `map`); the mapped reverse is said to hold under walk; "clauses' values" in place of "guard". This departs from the first round's opening, not from the map.
- F-249: question 2 is settled by `perf-probes/symbolic-operators/REPORT.md` section 2.4 and withdrawn; the sentence says why imports matter; "three each" named.
- F-152 (fidelity): the element bound is the whole bound, not `Number`; R-293 is a design limit.
- F-157: R-299's 54 is said to be the row's, not the timings'.
- F-229 (fidelity, coverage): the probes' written static arguments restored; their compiled runs' prelude kept, half of the map's cut claim 3, since it bounds what the checker's results show for decision A; the bound's text and why `Number` fails restored; decision A is P-84's, P-85 its return; "store" defined.
- F-264: the `CastError` case's evidence kind (the rung's review; no test).
- Rows (rule): their line citations are refreshed and pinned to 835caab15: R-416 `RangeInternals.fss:129-172`, R-729 `FortressLibrary.fsi:1782`, `:1901` and `array1`, `array2` at `.fss:2854-2865`, `:3250-3261`, R-1079 `array1` at `:2854-2865`. R-1079's "The compiled path only." is cut, which its claim's "compiled" says, to keep its notes within 700 characters.
- `repoint.md` (rule): F-245's pointer is cut, one target.
- `concepts.md`: eight concepts added.
- Not fixed: none. F-81's removal of claim 7 holds only while F-85 keeps its sentence; for the judge.

## Across the chunk

- **No new entry, no new row, no split folder.** Every move goes to an entry that exists: F-82 claim 4 and F-90 claim 6 to F-133, F-90 claim 7 to F-83, F-421 claim 1 to F-92, F-159 to F-229 (merge).
- **Rows rewritten** (`proposals.rewrite`): R-416 (cuts "(F-155)" and "F-91"), R-729 (cuts "F-151"), R-1079 (cuts "F-229"). Nothing else changes in them. Lengths: 1,162, 1,113 and 1,116 characters (`wc -m`).
- **Rows to close**, for the coordinator: R-298 and R-299, both `POSITIVE-VERIFIED` measurements, which F-157 now keeps as measurements bounded to `b176a4b79`. If R-299 is rewritten first, its "13-54×" is to read 58 to 63 at n = 64 (`run-c4/probes/vocabulary/diag-override.md`, "Timings against R-299").
- **Kept for a receiver's chunk**: F-90's sentence "`QQ`'s `ceiling` and `truncate` raise `DivisionByZero` at +∞, −∞ and 0/0, P-54's rule until the switch-over (P-54 gives the rule after it); `tests/NumberOrderListDeclarations.fss` checks it." It stays in F-90 until the chunk integers lands, then F-131.
- **Taken from a giver outside the chunk**: F-421's claim 1 (`CMP` and `LEXICO`), now in F-92. F-421 keeps it until the chunk natives lands.

## F-81

- Claim 1: the opening. Claim 2 (the checker checks every operator, F-281): moved from the opening to a sentence of the body; it tells the reader that operator pairs are in scope. Claim 3: stays. Claim 4: stays, its reason in the specification's terms. Claim 8: stays; the distance stage's pointer now goes to F-53, which holds the distance's value, where it went to F-245, a batch's measurement.
- Claim 5 (17 types' invalid subscripts, valid since the index bound): removed. A worker who changes the library's subscripts reads F-278 for the bound; the count of a past measurement changes no choice. F-245 holds the measurement.
- Claim 6 (the rung set declared types to their bodies' answers): removed. It says how a past change was made; F-82 says the ranges' declared types match, and the skill's library rules guide the next repair.
- Claim 7 (`__bigOperator2`'s cast to `O0`): removed against the map (assessment, difference 4). F-85 states it word for word, and F-81's own claim, the meets, does not need it.

## F-82

- Claims 1, 2, 3, 5: stay. The opening's second half (the declared types match the bodies) is now a body sentence, so that the opening holds one claim.
- Claim 4 (the mapped sequential range's reverse): moved to F-133, with its test (copied: `tests/RangeDeclarations.fss` gates F-82's meets too) and its source, `rung-library-arrays-strings/REPORT.md` section 1, item 3. F-82's cited `rung-range-meets` section 1 does not hold it (assessment, settlement 12). F-133's new opening names the mapped ranges.

## F-83

- Claim 3 (the trait `String` is in `FortressLibrary`): now the opening, with where the objects are. It is the fact that a worker who edits strings needs first: which file.
- Claims 4, 5, 6, 8: stay. Claim 6's source added (`rung-library-arrays-strings` section 1, item 2); the cited `rung-string-slips` section 9, item 10, says the repair was deferred.
- Claim 7: a bare verdict with R-609, now in the row's words. The old text said "completed from the axis's right end"; R-609 says "by counting back from `b` in steps of `c`", and the axis's right end is not `b`. The example `"abcdef"[:3:2]` is `bd` left the entry; R-609 holds it. This is a fix from the row, the source.
- Claim 1 (no site of the distance): removed. The distance is 0 (F-53), so the claim is true of every component and changes no decision.
- Claim 2 (the repairs are in forms the library uses): removed. It describes how a past repair was made; it changes no next step (assessment, difference 6).
- Taken from F-90, claim 7: "`String`'s `left` and `right` answer `Just(c)`: it builds P-53", with `tests/StringPieces.fss` and `rung-library-slips` sections 1 and 6. The opening names `String`, which leads a reader who searches for `left` and `right` on strings.

## F-84

- Claim 1: the opening. Claim 3: stays. Claim 4: stays as a property, R-590's number cut (fixed). Claims 7 and 8: stay; their source, `reviews/foundations/judgement.md` section 3, is added, and claim 8 is marked as that review's ruling (assessment, settlement 1). Claim 9: stays.
- Claim 2 (the rung repaired 25 of 60 sites): removed, as the map says. A worker who meets one of the left sites finds its row by the site; the count of a past rung changes nothing.
- Claims 5 and 6 (the sites left have rows; F-263 and F-255 hold the powers and `List`'s order): removed against the map (assessment, difference 5). They served claim 2 only; without it they are a list of other entries.
- The definition "A result-only parameter occurs only in the result type" is cut; the term goes to `concepts.md`.
- Line numbers cut: `CompilerLibrary.fsi:33`, `ParkPOPL2019.txt:437-438`; the date 2011-06-13 cut (the commit stays). The report sections are now 1 and 4: section 5, "The sites left, each with its row", served claims 5 and 6.
- `MatchFailure` (claim 4) is on another subject, the library's exceptions, which no entry owns. The assessment keeps it here; I followed it. See question 1.

## F-89

- Claims 1 to 3: stay; the opening holds claim 1 only. Claim 4 (the test): fixed from the tests. `tests/RangeKindBodies.fss` asserts the comparisons and `#0`; `tests/RangeDeclarations.fss` asserts that `|#(0,3)|` is 0; no test asserts `#(0,n,m)`, which the skeptic measured (`rung-range-types/REPORT.md` section 8). Assessment, settlement 11.

## F-90

- Claims 1 to 5: stay; the opening now names the six declarations, so a search for any of them finds it.
- Claim 6 (`SUFFIX_SUM`'s loop, R-661): moved to F-133 with `tests/IntegerOrderNumerals.fss` and the report. Its bare verdict there: "the compiled checker refuses `seq(a:b:c)` (R-661, with its workaround)".
- Claim 7 (`left` and `right`): moved to F-83.
- Claim 8: kept for the receiver, as quoted above; its second half, "P-54's later change, after the switch-over, is still to build", cut now (plan.md, "Receivers"; P-54 and R-795 hold the change).
- Claim 9: mended. F-53 lists no five; the sentence now reads "the distance has no site in them (F-53, the distance)". The copy to F-133 is not made: with the distance at 0 it tells the reader of `SUFFIX_SUM` nothing.
- Claim 10: kept for claims 2 to 5 and claim 8; its `String` and `SUFFIX_SUM` parts went with their claims.
- Status words cut: "(P-53, built)", "(R-661, open)", "still to build". The tuple history of `mul` ("once a tuple typed `((), ())`") cut: it tells how the code was, not how it is.

## F-91

- Claims 1, 2, 3, 5: stay. Claim 2's row now has a few words.
- Claim 4 ("`(:)`'s five cutting methods fail (P-56)"): removed against the map (assessment, difference 3). It is a claim on `TrivialOpenRange`, and P-56 holds it whole with its tests `tests/TrivialOpenRange*Stop.fss`. No live file cites F-91 for it (`git grep -w F-91`: R-416 cites F-91 for `checkSelection`'s naming only).

## F-92

- Claims 1, 2, 4, 5, 6: stay. Claim 3: a bare verdict with R-1211 and its test; the example `(1,2) < (1,2.5)` left for the row, which holds it.
- In from F-421, claim 1: "`CMP` agrees with `<`", and `LEXICO`'s table at `Unordered`, with the specification's section, the source, `tests/LexicoUnorderedWalk.fss` and the report section. It joins claim 5 at "Unordered deciding elements give `false`, or `Unordered` for `CMP`", with no repeat.
- The new opening names both halves of the subject, the order of pairs and triples and `CMP` and `LEXICO` on the comparison values, by one verb, "declares". A reader who searches for `LEXICO` or `CMP` finds it.

## F-93

- Claim 1: the opening. Claims 2 to 6: stay.
- Claim 1 was beyond its support: it stated a worker's choice as an established design. The body now says "The design is a worker's choice, built at the default of the generator-size judgement, ways 1, 3 and 6" (assessment, settlement 3). PLAN item 45 and review-queue item 39 cite F-93 for it; the entry names no queue item.
- Claim 4: "fails where it held" said as "is `false` where it was `true`" (the report's section 6).
- Sentence added: the tests `tests/RelationalPredicateTargets.fss` and `tests/IndexValuePairsDefault.fss`, which the rung runs beside `GeneratorSize.fss` (report section 2) and which exist. They gate claims 2 and 3; a worker who changes the predicate or the pairs runs them.
- "The relational predicate" now names its class, `RelationalPredicateCondition`, and `increasing` (report section 1.2).

## F-276

- Claim 1: the opening, without "as juxtaposition's are" (F-81 holds juxtaposition). Claims 6 and 7: stay.
- Claim 2 (the `typecase` route, depth 0): now a pointer to F-249, which owns the route (assessment, difference 8). The line numbers of `String.fsi` went with it.
- Claim 3 (191 to 137, the 54 errors, the count 3 and the distance 5 on climb batch 21's base): removed. F-245 holds the 54. A worker reads today's values in F-53.
- Claim 4 (the list of known fixes): removed. The fixes are landed; the list changes no decision of a worker. F-245 cites F-276 for the 54; see `repoint.md`.
- Claim 5: a bare verdict with R-342, in the row's words: walk checks such a pair only when it analyses the library again.
- Line numbers cut: `FortressLibrary.fsi:2672-2691`.

## F-278

- Claims 1, 2, 4 to 10: stay. Claim 2 is now the first body sentence, so the opening holds one claim.
- Claim 3 (124 errors gone, 191 to 67 on climb batch 21's base): removed, as the map says. F-245 holds it.
- Walk's refusal of a program's own `Index` stays as a limit: by the on-demand import rule (`basic/components/source-code.tex`) it is the language's, not a defect (assessment, F-278).

## F-119

- Claims 1 to 6: stay. The bounds' evidence is now stated: read in the api. The review gives the block only "for any element type under `Number` and any index type" (assessment, F-119). Added from the api: "`I` is bounded by `Index`". A worker who calls the block with another index type decides by it.

## F-133

- Claims 1 to 4, 6, 7, 9: stay. Claim 5: a bare verdict with R-480; the cause, "compares by `=` where the specification gives ∈", is kept in a few words as the row's subject. Claim 8 (R-522): stated once, joined to claim 3, "Open under walk" cut.
- In from F-82, claim 4 (the mapped reverse) and from F-90, claim 6 (`SUFFIX_SUM`, R-661), each with its test and report.
- The opening is now "The one library's scalar ranges, plain, strided and mapped, are over `ZZ32` alone." It names the strided and mapped ranges, so it leads a reader who searches for them. It is one claim.
- Cut as a plan: "as every compiled program will after the switch-over". `Contains` is no longer glossed; it goes to `concepts.md`.

## F-230

- Claims 1 to 7: stay. Claim 2 moved from the opening to the body.
- Claims 4 and 5 settled (assessment, settlement 4): the team's comments on each of `IntMap`'s `UPLUS` declarations state a throw on any shared key, so the same-value case is a limit. Sentence added: "The team's comments on `IntMap`'s `UPLUS` state the throw on any shared key, so the same-value case is a limit, not a departure." It changes a decision: without it, a worker reads claims 4 and 5 as a departure and files a row.
- Claim 6 fixed: the tests assert different values only; the same-value case was observed in the rung's probe (report section 6) and no test asserts it (section 9, decision 8).
- Line numbers cut; `Map`'s `fromCopiedArray` named in their place.

## F-249

- Claims 1 to 5, 7, 8: stay. Claim 6 (the probe's meet that gave depth 1): removed. It records a way not taken; a worker who wants to change the route reads the report's section 12, decision 3, which the entry names.
- "as it was while `String`'s abstract `opr ||(self, b:String)` stood (F-276)": removed. F-276 states no such thing, and the comparison is history.
- "a program that imports only the prelude": now "a program that imports no api". See question 2.
- Line numbers cut: `String.fsi:17-19`, `:29-31`.

## F-152

- Claims 1 to 7: stay. The opening's second claim, the element bound, is now a body sentence with a pointer to F-151.
- Claim 7 fixed: `reviews/array-design-ways.md` section 2 holds only the `T^n` claim. The algebra is read in the api, and the vocabulary report's "The five questions" holds it. Sentence added: "the api has them extend `AdditiveGroup` and exclude `AnyMultiplicativeRing`", the evidence for claim 2.
- Rows checked: each holds its sentence's substance (assessment, settlement 7). No row changes.

## F-154

- Claims 1, 3, 4, 5: stay. Claim 2: the message "Failed to find any matching overload" and the class `ProgramError` left for R-254, which holds them; the bare verdict says that no `catch` takes the error, which a worker who writes a `try` needs. "Each product name is overloaded" stays as the reason, since claim 3 turns on it.

## F-156

- Claims 1 to 5: stay. Claim 5 fixed: "question 5" is item (5) of "The five questions".
- Claim 1 settled as a limit (assessment, settlement 8): the specification names none of the five operations, and no row holds them. Sentence added: "The specification names none of these operations, so their absence is a limit, not a defect." It stops a worker from filing a row.
- Claim 3 stays as a pointer to the skill's rule.

## F-157

- Claims 1 to 6: stay. The opening's example (`TransposedMatrix`) and its second clause (the language's own idiom) are now the first body sentence.
- Claims 4 and 5 stay as measurements bounded to `b176a4b79`, against the map, which sends them to R-298 and R-299: both rows are `POSITIVE-VERIFIED` (assessment, difference 2). The rows are listed above for closing.

## F-158

- Claims 1 to 8: stay. R-467's number cut (fixed); its property stays.

## F-159, merged into F-229

- Claim 1: stays in F-229, without the date, as "Probes outside the library ... showed the shape on both paths".
- Claim 2 (the witness): stays in F-229 as its first body sentence. F-229's opening uses the word.
- Claim 3 (the probes' own declarations): cut, as the map says. Their names were needed only to read claim 4; F-229 says "their own array trait and two stores, one for `RR64` alone and one generic".
- Claims 4, 5, 6: stay in F-229.
- Claim 7 settled by reading (assessment, settlement 6): walk's present load check still refuses the pair, by the Return Type Rule. F-229 says so, with "was not run" and "by reading".
- Claim 8: dissolves into F-229, whose own claim it was.
- Claim 9: stays in F-229, "which is open" cut; P-85 now has a few words.
- Claims 10 and 11: stay in F-229.
- No line cites F-159 outside FACTS's history and finished reports.

## F-229

- Claims 1 to 6, 8, 10: stay. The opening holds claim 1; "at any other element type they give a plain array" is a body sentence.
- Claim 7: stays; "R-722, the same cast in `openRange`" cut, as R-722 is fixed and the reason does not need it.
- Claim 9 ("the distance stage measures the compiled checker's acceptance; it reports, and does not turn the gate red"): removed, as the map says. F-53 states it.

## F-264

- Claims 1 to 9, 11, 12: stay. Claim 10 (the comparison when the casts landed): removed, as the map says; claim 8 has its test. `SKEPTIC.md` section 2 (the four demos) went with it.
- Line number cut: `FortressLibrary.fss:33-37`.

## F-279

- Claims 1, 3 to 7: stay. Claim 2 (line numbers): cut, as the map says.

## F-284

- Claims 1, 2, 4, 5, 6: stay. Claim 3 (line numbers): the specification's section is named in their place.

## F-317

- Claims 1 to 6: stay. The map has the entry removed as not about the tree. I kept it (assessment, difference 1): the rule keeps "a claim of history that a decision needs, such as evidence of the team's intent". A worker who argues the team's intent on per-type array storage, as array decision A will when it returns (P-84, P-85), would otherwise cite the revival's own comment as the team's.
- The opening's second claim (what to cite) is now a body sentence.

## F-170

- Claims 1 to 6: stay. The behavioural claims hold against `ranges.tex`, "Ranges" (assessment, settlement 10).
- "(R-485, fixed)" cut. Line numbers of `ranges.tex` cut; the section is named.
- The opening's second half, "its own ranges over wider integer types are respelled", joined to claim 5, which names the same two examples; the examples' names added from the settlement, so a reader can find them.

## Questions for the curator

None remains. The first round's two questions are settled in the fix round: `MatchFailure` goes to a new entry by the re-sort's rule, and F-249's condition by its source.
