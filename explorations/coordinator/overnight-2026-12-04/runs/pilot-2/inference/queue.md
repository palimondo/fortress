<!-- The re-sort pilot's second run, chunk "inference", 2026-12-04: the review-queue items that the judge files. Items 1 to 5 are held entries and rows, each with the fix that releases it; items 6 to 8 are the open questions that proposals.md writes for entries that apply or stay. -->

# Chunk "inference", second run: queue

1. **May F-137's group land once F-137's opening carries no decision's number?** F-137's opening reads "Under walk, a generic call's static arguments are inferred with coercion, by P-74's promotion, also for the declaration that an overloaded call chooses (P-46)." The rule for an opening bars a decision's number and a term that only a pointer defines, and "promotion" is defined only by P-74. The second cold reader could not read P-46. The check passed the opening, so the fix round did not change it. F-137 takes F-51's walk half, so its group holds with it: F-55 merged into F-73, F-51's halves in F-73 and F-137, F-55's claim 5 in F-78, R-510's entry numbers cut, and `sources.md:795` repointed. The fix needs no ruling of his: an opening that states the claim alone, with P-74 and P-46 in the body.
   - Entries: F-137, F-51, F-55, F-73, F-78; the row R-510.
   - The default that stands: the five entries and R-510 as the record holds them.
   - The other way: the final texts in `proposals.apply` and `proposals.rewrite` of this folder, with F-137's opening cut to its claim.
   - Sources: `explorations/coordinator/tools/record-clarity/resort.md`, "The shape of an entry"; `judgement.md` in this folder, G1; `check.md`, "Rule"; `cold-read-2.md`, note 1; `explorations/coordinator/overnight-2026-12-04/reports/R04-tool-writer.md`, section 5.
   - Needed by: no planned work; the next pass on F-137.

2. **Whose choice is the `cast[\O0\]` of `__bigOperator2`'s fused branch, as F-85 marks it?** F-85's final text says "Each form follows a precedent of the library, the generator-slips rung's choice (`compile-ladder/rung-generator-slips/REPORT.md` section 5)", and its forms include that cast. The generator-slips rung left the arm open and named the widened pattern "a choice for Pavol". Climb batch 22's rung R took the cast, "the coordinator's call on item 46" (`compile-ladder/rung-body-arguments/REPORT.md` section 3). F-285 gives the cast's precedent to F-85, so it holds with F-85. The fix needs no ruling of his: mark the `cond` forms as the generator-slips rung's choice, and the cast as the coordinator's, with section 3 of the body-arguments report.
   - Entries: F-85, F-285.
   - The default that stands: F-85 and F-285 as the record holds them.
   - The other way: the final texts in `proposals.apply` of this folder, with the cast's choice marked to the body-arguments rung.
   - Sources: `compile-ladder/rung-generator-slips/REPORT.md` sections 5 and 8; `compile-ladder/rung-body-arguments/REPORT.md` section 3; review-queue item 46; `judgement.md` in this folder, G4.
   - Needed by: no planned work; the next pass on F-85.

3. **May F-271 land once its opening carries no decision's number?** Its final opening reads "The type group's POPL 2019 paper gives P-48's instance rule: a type parameter that a call's arguments do not fix takes the intersection of its upper bounds." The rule for an opening bars `P-N`. The check passed it. The fix needs no ruling of his: the rule in words in the opening, and P-48 in the body.
   - Entry: F-271.
   - The default that stands: F-271 as the record holds it.
   - The other way: the final text in `proposals.apply` of this folder, with P-48 moved to the body.
   - Sources: `resort.md`, "The shape of an entry"; `judgement.md` in this folder, "The groups".
   - Needed by: no planned work; the next pass on F-271.

4. **R-717's notes: are the number objects read at their trait?** The notes say "A value of the five native number objects or the four string objects is read at its trait (`LanguageTypes.java`), so the integer case holds". `LanguageTypes.java`'s table holds only `FlatString`, `CatString`, `EmptyString` and `SubString`. The number types are objects of their own names, which is why the integer case holds. The chunk's rewrite cut only "(F-228)" and kept the sentence, though the rule for a rewritten row asks it to be corrected from its source. The fix needs no ruling of his.
   - Entry: the row R-717 (named by F-228).
   - The default that stands: R-717 as the ledger holds it, with its "(F-228)".
   - The other way: the line in `proposals.rewrite` of this folder, with the sentence saying that the four string objects are read at their trait and the number objects are their own types.
   - Sources: `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/types/LanguageTypes.java`, the table `OBJECTS`; F-344; F-379; `reports/R04-tool-writer.md`, item 17; `judge/R03-reader.md`, gate 5.
   - Needed by: no planned work; the next rewrite of R-717, or the ledger pass.

5. **R-1008's notes: does walk convert the sum after?** The notes say that outside a local variable and a function's declared return type walk "sums at its elements' join, `ZZ32`, and converts after". At a method's return, the row's own example, walk converts nothing: the interpreter's return check is switched off (R-387), and F-128 lists "a value other than a numeral at a declared return" as not converted. A typed binding and an assignment do convert (F-128). The chunk's rewrite kept the sentence. The fix needs no ruling of his.
   - Entry: the row R-1008 (named by F-364).
   - The default that stands: R-1008 as the ledger holds it, with its "(F-228)".
   - The other way: the line in `proposals.rewrite` of this folder, with "converts after" limited to the places where walk converts.
   - Sources: R-387; F-128; `ProjectFortress/tests/XXXReductionDeclaredTypeMethodWalk.fss`; `reports/R04-tool-writer.md`, item 17; `judge/R03-reader.md`, gate 5.
   - Needed by: no planned work; the next rewrite of R-1008, or the ledger pass.

6. **Do the five specification examples that write no static argument pass under walk by the elements' join?** F-114 now says that each of the five is a nonempty clause form over `ZZ32` elements, so walk instantiates it at the join (F-228). This is read in the examples' source; no run traced their instance. The old text said that they pass only because walk leaves the parameter open.
   - Entry: F-114 (applied).
   - The default that stands: F-114's final sentence, marked as read and not run.
   - The other way: one run of `ant testSpecData` with a trace of the five instances; if any is open, the sentence is corrected.
   - Sources: F-114; F-228; `proposals.md` in this folder, question 1; `check.md`, F-114.
   - Needed by: no planned work.

7. **Under walk, does a lone integer numeral reach a type parameter whose bound a `ZZ32` neither extends nor coerces into?** F-137 says, by inference and not measured, that walk's inference with coercion does not reach this case, since walk reads such a numeral as a `ZZ32` (P-76). An example is `f[\T extends B\](x: T)` called `f(3)`, for a bound `B` that a numeral converts into. The specification asks for the case ("The Static Arguments of a Call": the narrowest type within the bounds that every argument converts into). No ledger row holds it. The sentence stands in F-137's current text and in its final text alike.
   - Entry: F-137 (held, item 1).
   - The default that stands: F-137's sentence as it stands, marked as not measured, with no row.
   - The other way: one run on each path. If walk refuses the call, a row of class `implementation gap (walk)` holds it and F-137 names the row. If walk runs it, the sentence is cut.
   - Sources: F-137; P-76; `Specification/basic/inference.tex`, "The Static Arguments of a Call"; `proposals.md` in this folder, question 2; `compile-ladder/rung-inference-walk/REPORT.md` sections 2 and 9.
   - Needed by: no planned work.

8. **Under walk, at which cast does a list comprehension written at an open type parameter stop?** R-825 places the `CastError` at `upward`'s `cast[\CovariantCollection[\R\]\](s)` (`Library/CovariantCollection.fss:17`). The old F-143 placed it at the unwrap's `cast[\CovariantCollection[\T\]\](cc)` in `Library/List.fss`, as the body-arguments skeptic's capture shows for `wr(x3)` and `x3[0:2:2]`. The test `OpenParameterListComprehensionWalk.fss` asserts only the `CastError`.
   - Entry: F-143 (applied), which now cites R-825's verdict without the place; the row R-825.
   - The default that stands: F-143 names no place; R-825 keeps `upward`'s cast.
   - The other way: a run of `ProjectFortress/tests/OpenParameterListComprehensionWalk.fss` with the stack trace shows the cast; if it is the unwrap's, R-825's claim and notes are corrected.
   - Sources: R-825; F-143; `compile-ladder/rung-body-arguments/SKEPTIC.md` section 3; `proposals.md` in this folder, question 3; `compile-ladder/rung-walk-open-param/REPORT.md` sections 1 and 11.
   - Needed by: no planned work.
