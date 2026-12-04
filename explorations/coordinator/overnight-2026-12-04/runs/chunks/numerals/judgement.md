<!-- The re-sort's chunk "numerals", night of 2026-12-04: the judge's verdict on each of its 25 rewritten entries after the second cold read, group by group, with the source checked; 23 apply (21 lines and 2 merges) and 2 hold (one group, held for one clause of F-342 that is broader than the fold); the dry run on a scratch copy, the measures, and the lines for the chunks that follow. -->

# Chunk "numerals": judgement

Base: `main` at `835caab15`; FACTS, POSITIONS and the ledger are unchanged since the assessment's `6a2e54fbd` (`git diff 6a2e54fbd HEAD` on the three files is empty). Read: `proposals.md`, `proposals.apply`, `clean.txt`, `proposals.rewrite`, `repoint.md`, `concepts.md`, `assessment.md`, `check.md`, `cold-read-2.md`, `plan.md` (head and each entry's claims), `resort.md`, `GOAL.md`; each entry's old line; the rows, code, tests, reports and specification lines named below. F-120 and F-420 stay as they are (assessment: keep) and are not judged here.

**Verdicts: 23 apply, 2 hold.** Applied: F-348, F-57, F-74 (merged into F-341), F-118, F-122, F-123, F-259, F-262, F-304 (merged into F-340), F-329, F-339, F-340, F-341, F-343, F-347, F-349, F-366, F-380, F-397, F-402, F-407, F-272, F-345. Held, as one group: F-79, F-342.

## The groups

- **G1, held: F-79's claim 4 (`Types.INT_LITERAL` and `FLOAT_LITERAL` name the numeral types under both libraries) into F-342.** The fix round added to F-342, from the check's proposed wording: "`(1/256).asRR64` is `QQ`'s, since a folded quotient of numerals is a `QQ` (F-339; `tests/expTest.fss`)". That holds for a quotient of integer numerals only. A quotient with a radix-point operand folds to a decimal numeral or to `p.0 / d`, of radix-point kind, whose default is `RR64`: `0.1 / 3` is `1.0 / 30` ("at an `RR64` place its one rounding is IEEE division of two exact doubles"; `rung-literal-fold/REPORT.md`, "What changed and why", the forms of a folded result; `IntegerLiteralFoldingVisitor.written`, which keeps the kind). F-339 says nothing of a `QQ`, and the skill says only "A quotient that is not whole stays `n / d` ... and defaults to a `QQ`". The second reader took the clause as written ("a folded quotient of numerals is a `QQ`"), and asked under F-339 whether `p.0 / d` is a `QQ`: a worker who writes `0.1 / 3` expecting exact arithmetic gets an `RR64`. The clause is broader than its source (gate 5). F-79 cannot apply alone: its final text drops claim 4 for F-342, and F-342 at its base text does not hold it, so the claim would leave FACTS. Every other part of G1 holds: the range refusal bounded to a place that fixes a bounded number type, with R-980's limit (read: R-980, `CONTESTED`, "the `RR64` infinity on both paths, with no error"); "At a place that fixes no type"; "Each of"; "Source of these two"; "except at a call and across components"; F-79's "no `=` is declared between a numeral type and a number type, in either order". Queue items 1 and 2.
- **G2, applied: F-74 merges into F-341; F-341's new line; the repoint of `sources.md:1193` to F-140.** F-74's claims 1 and 2 are F-341's claims 1 and 2; its decision is F-341's "It builds P-173 under walk"; claim 3 is a pointer to F-344, which holds `Cell(3)` and `<|1, 2, 3|>`; claim 4 is F-140's whole ("Also open (R-962, contested)"); claim 5 is a probe of an earlier design. The removals pass the test: a worker deciding how walk reads a size as a value goes by F-140 and R-962, and no decision rests on the earlier design's probe. `record.py merge` repoints F-263's and P-76's "(F-74)" to F-341.
- **G3, applied: F-304 merges into F-340; F-340 gives the static field's name and R-957 to F-347; F-347 gives the forked task's trigger to F-348 and removes its claim 7.** Applied together, each claim stands once: the one rounding in F-340 ("A radix-point numeral, as written or folded, is rounded once", as the check asked, F-304's scope kept; walk's half a pointer to F-79, which holds it at its base text too); `numeral$coercion$N` and R-957 in F-347; the trigger in F-348 with "in the root task such tasks run in place", the condition that the check restored. F-347's claim 7, "Under walk a folded constant at a library type converts from its exact value", is F-341's sentence; a worker deciding how walk converts a folded constant reads F-341, and no live file cites F-347 for it.
- **G4, applied: F-57, its removals and the repoints of `key.md:15`, `:198`, `:202`, `:443`, `:445`, `:450` and `sources.md:1269`.** Claim 1 is false today: `compiler/Types.java` names `NaturalNumeral` and `RadixPointNumeral` under `useCompilerLibraries` and `useFortressLibraries` alike. Claims 3, 4 and 6 stand at their owners' base text, so G4 does not wait on G1: the `Types` claim in F-79 (claim 4), walk's default and conversion in F-341, the checker's default and range refusal in F-342 ("A numeral outside a bounded number type's range, or rounding to an infinity, is a static error"). `key.md:198`'s new "F-79, F-342" holds with either text of F-79. Claims 2 and 5 are kept as they stood, with their evidence's date; the open point is a worker's probe (below, "For the coordinator").
- **G5, applied: F-262 with F-339.** F-262 cuts "up to 4096"; F-339 now gives the fold's limits from the code. Read: `IntegerLiteralFoldingVisitor`, the power case (`e.abs()` above `MAX_EXPONENT`, 4096, and the exponent times the larger of the numerator's and denominator's bit lengths above 65536, return no fold), `choose` (`min(k, n − k)` above 4096 or `n` over 64 bits), and `written` (`p.0 / d` only where both are exact doubles).
- **G6, applied: F-118 with R-327's rewrite.** Claim 7 (unsigned printing) is removed: F-313 states it with `compiler_tests/UnsignedPrintingCompiled`, also in the text that the integers chunk's judge applies. R-327 loses only "(F-118)".
- **G7, applied: F-123 with the giver F-328's claims 3 and 4.** **G8, applied: F-259, its claims 4 to 6 kept for chunk arrays.** **G9, applied: F-366, with F-73's claim 5 taken in as the decision it builds, and its claim 7 kept for chunk integers.**
- **Single entries, applied:** F-122, F-329, F-343, F-349, F-380, F-397, F-402, F-407, F-272, F-345.

## Each entry

- **F-348: apply, G3.** The check's three wording failures are fixed as it proposed: the forked tasks run in place "in the root task"; "is not found, and its class is not initialized" (report, "10. Points to report", point 4); "two series of five runs on each code" (`SKEPTIC.md`: "five runs twice: new 313, 281, ...; old 224, ..."). "Root task" is defined in the entry, its own term (report section 1, item 2). The second reader's doubts ("every component that it uses" against an imported component no class names; why a task matters; "fork" in the pointer's section title) are the old text's or change no action. Checked: old F-348, `rung-numeral-leftovers/REPORT.md` and `SKEPTIC.md`.
- **F-57: apply, G4.** The check's wording is fixed ("a number of type `T`", "The opening and the refusal of `x + 1`", "(F-47)", which holds the cyclic-hierarchy refusal of a coercion with its own static parameter). The reader's "the opening" is a term of the record: `concepts.md`. Checked: `Types.java`, F-47, F-79, F-341, F-342.
- **F-74 (merge into F-341): apply, G2.** Checked: old F-74, F-140, F-344, `sources.md:1193`.
- **F-79: hold, G1.** Its own text holds (checked: `Library/FortressLibrary.fsi`, `AnyIntegral comprises { ZZ, ZZ64, ZZ32, NN64, NN32 }`; the report's section 9 for the count stage's 0).
- **F-342: hold, G1.** The clause on a folded quotient (above). Checked: R-980, `IntegerLiteralFoldingVisitor.written`, `rung-literal-fold/REPORT.md`.
- **F-118: apply, G6.** Check passed. The reader's "a numeral" against integer numerals is the old opening's. Checked: old F-118, F-313 in `integers/final.apply`, R-327.
- **F-122: apply.** Check passed; `RR32.Round` and `simpleDoubleArith.doubleRound` read (`(long) Math.rint`). "The helper that walk's `RR64` binds" is the old text's. The reader's P-173 and P-172 point needed POSITIONS. Checked: old F-122, `RR32.java`, `simpleDoubleArith.java`.
- **F-123: apply, G7.** The opening is the base's, as the check asked. R-321 is a bare verdict; "with a zero-argument member named `toString`" keeps the row's "declaring or inheriting". The reader's "ilk" is in `concepts.md`; "bare type name" and the string static argument are the old text's. Checked: old F-123, R-321, R-1206, F-328.
- **F-259: apply, G8.** "An object expression declared so is an `Object` under walk; the compiled path cannot compile an object expression (R-375)" corrects the old opening by the report's section 6; R-375 is that wall. `extendAny`'s sentence no longer leans on the sentences kept for F-276. The reader's doubts on the `||` sentences are chunk arrays' to word. Checked: old F-259, R-375, `rung-string-conversion/REPORT.md` section 6.
- **F-262: apply, G5.** "Under walk a numeral such as `16` is its default". The reader's two forms of a folded negative are both right: an integer is a numeral node of negative value, a decimal a prefix minus on one (`rung-literal-fold/REPORT.md`, the forms of a folded result); F-262 and F-339 keep the old words. `record.py check` reports "Numerals" as two headings of `lexical-structure.tex` (below). Checked: old F-262, the report.
- **F-304 (merge into F-340): apply, G3.** Checked: old F-304, F-79.
- **F-329: apply.** The check's fidelity point is fixed from the code: `simpleChar.charToExprString` returns printable ASCII (U+0020 to U+007E) as the character alone, the five escapes as named, and the code alone for the other controls. The reader's `'` question: it is printable ASCII, so `'''`. Checked: `simpleChar.java`, `Literal.rats`'s `UnicodeHexChar`.
- **F-339: apply, G5.** The limits as read (G5); `|x|` for `|_|` (the case answers `c.num.abs()`). The reader's doubts on `p.0 / d`'s type and "into a numeral" for booleans are the old text's. Checked: `IntegerLiteralFoldingVisitor`, the report's "Decisions" 4.
- **F-340: apply, G3.** Checked: old F-340, F-347, `CodeGen` (`numeral$coercion$`), `compiler_tests/FloatNumeralOneRounding.fss`.
- **F-341: apply, G2.** The check's wording is fixed from the report (`y = 0.1`; the dispatch's coercion step); "It builds P-173 under walk" stands after the claims. The reader's conflict with `interpreter.md:29` is the skill's: R-1135 is fixed, and the two load tests exist (`concepts.md`, "For the skill writer"). Checked: old F-341, `rung-numeral-types/REPORT.md`.
- **F-343: apply.** The opening is one claim, as the check asked; the fold's condition stays in the body. The choice's pointer holds (section 11, decision 4). Checked: old F-343, `constant.tex`, review-queue item 464.
- **F-347: apply, G3.** "A place of a numeral as written" no longer contradicts R-957 in the body. Checked: old F-347, F-340, F-341.
- **F-349: apply.** "The most specific one, the head of the chain" is the skeptic's `SkChain`. The reader's `1.5 + r32` against F-366's tie: under walk, where no declaration fits, only the numeral's own coercions count (F-341), which reach `RR32`'s `+` alone; F-366's tie sentence is about two declarations that nothing orders. Both texts are the old ones there, and no action changes. Checked: `OverloadedFunction.bestMatchWithCoercion`, `mostSpecificThroughOthers`.
- **F-366: apply, G9.** "And let it stand" is back (review-queue item 528); the tie sentence keeps the old meaning (`numeralTie`'s comment: "the ones they fit without coercion first"); the decision taken in is P-173's own words ("with its default as the last resort"). The reader's doubts ("A value's coercion is not ranked so"; "on both paths" beside the prelude's refusals; the `1.0 s` pair, `QQ`'s product beside `RR64`'s) are the old text's. Checked: old F-366, `Functionals.scala`, P-173.
- **F-380: apply.** Check passed. The reader's conflict is the skill's (`compiler.md:145`, `:150`: R-1074, R-1075, R-1043 fixed): `concepts.md`. Checked: old F-380.
- **F-397: apply.** "Do not depend on leading zeros". Checked: old F-397, the report's "Decisions" 6.
- **F-402: apply.** "The chapter on binary words (`advanced-lib/binary.tex`)", which exists under `Specification/`; "One may also concatenate two natural numerals" is `constant.tex`, under "Types of Static Expressions". The reader's "planner's default" is in `concepts.md`. Checked: the specification, `CLIMB-BATCH-29.md` point 2.
- **F-407: apply.** The checker's sentence is restored to its source: "converts them only where no declaration takes them so" (`rung-numeral-coercion-body/REPORT.md`, "What changed and why"). The reader could not tell what R-1132 departs from: the row holds it (walk runs `tag(ZZ32)`, the compiled path `tag(Number)`); the few words are true. Checked: R-1131, R-1132, the report.
- **F-272: apply.** Check passed (R-394's test is gated as a `.fss` in `tests/`). Checked: old F-272.
- **F-345: apply.** The pointer names "The failing and the passing run", a section of the report; the numbers chapter's "no `=`" and "no `asFloat`". The reader's parse of the literals chapter's list changes no action: the chapter is cited. Checked: `rung-static-numerals-spec/REPORT.md` headings.

## Rows, splits and repoints

`final.rewrite` is `proposals.rewrite`'s one line, R-327, which names the applied F-118: 1,086 bytes, notes cell 675 bytes (`wc -c`), no `F-N` and no `P-N`; it changes only "(F-118)". No `final.add`: there is no `proposals.add`. No `final-splits/`: the chunk splits nothing. `final-repoint.md` is `repoint.md` whole: its lines serve G2 and G4, both applied. Applied entry lines, `wc -c` in bytes: F-348 1,698, F-57 809, F-118 1,137, F-122 969, F-123 1,151, F-259 1,218, F-262 1,320, F-329 949, F-339 1,468, F-340 1,501, F-341 2,986, F-343 1,521, F-347 1,576, F-349 1,078, F-366 3,053, F-380 2,087, F-397 1,210, F-402 861, F-407 1,463, F-272 1,162, F-345 1,941.

## The dry run

On a scratch copy at `/home/user/fortress/tmp/judge-numerals/` (FACTS, POSITIONS, the ledger and their histories copied at their paths; the rest of the tree linked in), with `--root`:
- `ledger-clarity/apply.py`: "row 327: rewritten (1086 characters)"; "apply.py: 1 changes".
- `record.py apply final.apply --by 'the re-sort, chunk numerals'`: the 21 lines rewritten, "F-74: merged into F-341", "F-304: merged into F-340", "F-74: pointers rewritten in F-263, P-76".
- `record.py check --base 835caab15`: "FACTS.md 346 entries, POSITIONS.md 107 entries; 0 failures; reported: from 34, section 1, size 2". `main`'s check: 348 entries, "reported: from 34, size 2". The one new report: "F-262: "Numerals" names more than one heading of Specification/basic/lexical-structure.tex" (lines 1062-1162 and 1475-1501). P-76 grows by one character, F-74 to F-341.
- `ledger.py check --base 835caab15`: 1,235 rows, "0 fail the template".

Nothing on `main` was changed.

## Measures

- **Entries:** the 25 judged here, 25 at the base; 23 as judged and as proposed. With F-120 and F-420, the chunk's 27: 25.
- **Characters** (whole line, `- F-N` included): 35,351 at the base; 34,660 as judged; 34,951 as proposed. The 23 applied entries: 31,844 to 31,153. With F-120 (435) and F-420 (895): 36,681, 35,990, 36,281.
- **Openings' characters:** 4,124 at the base; 2,987 as judged; 2,744 as proposed. The applied entries: 3,626 to 2,489. With F-120 and F-420 (102 and 56): 4,282, 3,145, 2,902.
- **Claims** (214 in `plan.md` for the 25; 224 with F-120 and F-420): kept 169, moved 11, sent to a row 1, kept for a receiver's chunk 4, removed 10, held 19 (F-79's 6, F-342's 13). Moved: F-74's claims 1, 2 and 3 into F-341 (3 as a pointer to F-344); F-304's claims 1 to 6 into F-340 (3 as a pointer to F-79); F-340's claim 6 (R-957) to F-347; F-347's claim 6 (the trigger) to F-348. Sent to a row: F-123's claim 3, its contrast with the one library (R-321). For a receiver: F-259's claims 4, 5 and 6 (F-276), F-366's claim 7 (F-280). Removed: F-348's 8, F-57's 1, 3, 4 and 6, F-74's 4 and 5, F-118's 7, F-347's 7, F-402's 6. Parts removed: F-259's counts (claim 7) and "the distance stage" (claim 8); F-262's "up to 4096" (F-339 holds it); F-340's static field's name to F-347. Coming in: F-328's claims 3 and 4 into F-123; F-73's claim 5 as F-366's "this builds P-173's rule ...".
- **Rows:** 1 rewritten (R-327), 0 added.
- **Entries over 600 characters:** 24 of 25 at the base; 23 of 23 as judged and as proposed. With F-120 and F-420: 25 of 27; 24 of 25.
- **Tokens the writer stream wrote:** 138,968 (`writer-1.log`, "resumed written 138968 context 400282") and 62,036 (`writer-2.log`, "resumed written 62036 context 340385").
- **The checker's table** (characters per line; the checker's new column is the first text, the final column `proposals.apply`):

| Entry | Old | Checker's new | Final | Verdict |
|---|---|---|---|---|
| F-348 | 1,444 | 1,523 | 1,698 | apply |
| F-57 | 1,466 | 736 | 809 | apply |
| F-74 | 806 | merged | merged | apply |
| F-79 | 1,360 | 1,168 | 1,226 | hold |
| F-342 | 2,147 | 2,358 | 2,572 | hold |
| F-118 | 1,363 | 1,137 | 1,137 | apply |
| F-122 | 934 | 969 | 969 | apply |
| F-123 | 1,089 | 1,213 | 1,151 | apply |
| F-259 | 1,236 | 1,206 | 1,218 | apply |
| F-262 | 1,329 | 1,301 | 1,320 | apply |
| F-304 | 579 | merged | merged | apply |
| F-329 | 833 | 852 | 948 | apply |
| F-339 | 1,090 | 1,263 | 1,468 | apply |
| F-340 | 1,348 | 1,473 | 1,501 | apply |
| F-341 | 2,737 | 2,830 | 2,986 | apply |
| F-343 | 1,532 | 1,587 | 1,521 | apply |
| F-347 | 1,733 | 1,560 | 1,572 | apply |
| F-349 | 965 | 1,043 | 1,078 | apply |
| F-366 | 2,936 | 3,016 | 3,053 | apply |
| F-380 | 2,114 | 2,087 | 2,087 | apply |
| F-397 | 1,219 | 1,198 | 1,210 | apply |
| F-402 | 994 | 819 | 861 | apply |
| F-407 | 1,312 | 1,362 | 1,463 | apply |
| F-272 | 1,146 | 1,135 | 1,162 | apply |
| F-345 | 1,639 | 1,800 | 1,941 | apply |
| Total | 35,351 | 33,636 | 34,951 | |

## For the coordinator

- G1 is held whole for one clause. The writer's text holds but for "since a folded quotient of numerals is a `QQ`" in F-342; with that clause bounded to integer numerals (a radix-point quotient folds to a decimal or `p.0 / d` and defaults to `RR64`), the group lands as written.
- F-57 keeps two claims measured on an earlier library. One generic function run under walk and compiled against the one library settles them: does the checker still refuse `x + 1` for `x: T` in a function generic over `T extends Integral[\T\]`, and do `cast[\T\]`, `asif` and `widen` give a `T` on both paths. Only a defect-or-limit verdict after it may need the curator (`proposals.md`, F-57; `check.md`, F-57).
- `record.py check` reports F-262's section "Numerals" as two headings of `Specification/basic/lexical-structure.tex`; name the first (its lines 1062-1162) more closely at the next pass on F-262.
- F-366 says "a model line may compare a number of any type with a numeral ... on both paths" just after the prelude's refusals (R-1059, R-528); the old text says the same, and it holds under the one library.
- `concepts.md`: four terms added from the second cold read (bounded number type, static number, an entry's opening, differential). Its "For the skill writer" lines (`sources.md:740`, `:741`, `:1305`, `:1306`; `interpreter.md:29`; `compiler.md:145`, `:150`) go to the skill writer's next task.
- For the POSITIONS pass: P-163 cites `Literal.rats:460-466`, which now holds other rules, and says a printable character is written "with its code", which `charToExprString` does not do for printable ASCII.

## For the chunks that follow

- **Kept for chunk sizes (F-67):** F-342 is held, so its claim 6 stays in its base text, as the first clause of a sentence: "A `nat` or `int` parameter read as a value is a `ZZ32`;". When sizes lands, its applier cuts that clause only; the clause after it (a numeral coercion's four numbers) and its source (`KindEnv.scala`, `getType`; `CoercionOracle.buildCoercion`; F-407) stay in F-342. Sizes copies the source and `NatValueZZ32Compiled`.
- **Kept for chunk integers (F-280):** F-366 keeps "`Equality[\T\]` declares `opr =/=(self, other:T)` as the negation of the type's `=` (`Library/FortressLibrary.fss`), which a type that extends `Equality` reaches before the `=/=` over `Any`." The integers judge applies F-280 with the claim. When both have landed, the applier cuts the sentence from F-366 by these words; `sources.md:1307` already names F-280 for it.
- **Kept for chunk arrays (F-276, a home outside the plan head; the assessment's difference 5, against the map's F-123):** F-259 keeps "`opr ||(a:Any, b:String)` is `("" || a) || b` and `opr ||(a:String, b:Any)` is `a || cast[\Object\](b).asString`; `FlatString`'s api states its component's header, with no `opr ||(a:FlatString, self)`." and "So a tuple or `()` concatenates on the left of a string, and a function or a tuple of seven or more elements beside one raises `CastError` (`tests/ConcatAnyOnLeftWalk.fss`)." Arrays' writer does not plan to take them. When arrays takes them into F-276, the applier cuts them from F-259 by these words, copies `tests/extendAny.fss` and `rung-string-conversion/REPORT.md` section 1 into F-276, and repoints `sources.md:741` ("A string's `||` with a value of any type"; FACTS F-259) to F-276.
- **The giver F-73 (chunk inference), claim 5:** its home is F-366, not F-342 as the map and inference's plan say (the assessment's difference 4: F-73's words are narrower than `numeralTie`, which F-366's claim 10 states). F-366 now ends that sentence "this builds P-173's rule that a numeral at a call takes its default as the last resort". When inference lands, the applier cuts F-73's sentence ("When the tied declarations differ only at positions where the call passes a numeral, ...") and repoints the lines that inference's assessment sends to F-342 for it (`review-queue.md:1351`, item 209; `sources.md:795`, `:810`, `:1190`) to F-366; `compiler_tests/InferNumeralTie`, which inference's assessment sends with the claim, goes to F-366's tests.
- **The giver F-328 (chunk natives), claims 3 and 4:** F-123 states both ("The one library's `Object.asString` is `self.ilkName`, and walk's ilk names each type by its own name, also inside static arguments, tuples and arrows (`interpreter/glue/prim/ObjectPrims.java`)."). Natives' writer keeps claims 3, 4 and 5 for F-123; F-123 takes 3 and 4 only. Claim 5 (the five numbers' objects of their own names, F-379; a string object's own name, F-344) stays in F-328 by this chunk's plan head. When both have landed, the applier cuts claims 3 and 4 from F-328.
- **Homes that depart from the map:** F-57 stays a reduced line, not merged into F-342; F-74's claim 4 is removed (F-140 holds it), not moved to F-341, and its claim 3 is a pointer to F-344; F-118's claim 7 is removed (F-313 holds it), not moved to F-123; F-259's claims 4 to 6 wait for F-276, not F-123; F-73's claim 5 goes to F-366, not F-342; F-347's claim 6 goes to F-348 and its claim 7 is removed (F-341 holds it); F-118's claim 3 and F-343's claim 4 stay limits, not new rows.
- **Held G1:** F-79 and F-342 keep their base text. The integers judge's F-131 and F-139 point to F-79 for which numeral type each number type converts from, which F-79's base text holds. F-57's removed claims stand in F-79's and F-342's base text.
- **`repoint.md`, its part for the applier:** none beyond `record.py merge`, which repointed F-263's and P-76's "(F-74)" to F-341 in the dry run.
