<!-- The writer's proposals for the re-sort's round-2 chunk "r2-numbers": for each entry, its clean text (by its line in clean.txt), the meaning, where each claim of plan.md stands, each sentence added or corrected with its source and the decision it changes, each departure from the map, and the questions for the curator. -->

# Proposals: chunk "r2-numbers"

Each entry starts from round 1's text (`runs/chunks/<chunk>/proposals.apply`; F-315's split from `runs/chunks/sizes/splits/F-315/`), as the assessment says. Each change from round 1 is a correction that `findings.md` names, or a rule of `resort.md` that the assessment found broken. The clean entries are in `clean.txt`, one a line, in the order below. Where round 1's placement of a claim stands, it is given in short; round 1's `proposals.md` gives it in full.

## F-79 (clean.txt, line 1)

- **Meaning:** unchanged from round 1; one wording fixed at the fix round (below).
- **Claims:** 1 in the opening and the next sentence; 2 in the sentence on `AnyNaturalNumeral`; 3 in the sentence on the conversions; 4 moved to F-342, its sentence "It types a numeral by its own numeral type: ..."; 5 in "Under walk a numeral reaches these declarations ... (F-341)"; 6 in "Tests:", with "the count stage's 0" removed at round 1 (a value that each landing replaces; the checker count's owner holds it).
- **Lands with F-342** (numerals' group G1): claim 4 leaves F-79 and enters F-342 in the same landing.

## F-342 (clean.txt, line 2)

- **Meaning: changed in one clause, from its source.** "since a folded quotient of numerals is a `QQ`" became "since a folded quotient of integer numerals is a `QQ`". Source: `IntegerLiteralFoldingVisitor.written` keeps `Kind.RADIX_POINT`, so `0.1 / 3` folds to `1.0 / 30`, an `RR64` by default; numerals' `queue.md`, items 1 and 2; `judge/FJ-numerals.md`, "G1". Decision it changes: a worker who calls a getter on a folded quotient with a radix point would expect `QQ`'s getter.
- **R-980's pointer:** "(R-980, contested)" became "(R-980, contested, the curator's to decide)". The row ends "Open: whether the default refuses it; the curator's." `resort.md`, "The shape of an entry", keeps these words beside the pointer where the row says them. Decision it changes: a worker would otherwise take the infinity as settled, or repair it.
- **Claim 6 moved to F-67:** the sentence "A `nat` or `int` parameter read as a value is a `ZZ32`." is cut. With it go `NatValueZZ32Compiled` (which tests claim 6 alone: assessment, "The map's copy of claim 11") and "and P-40's size value" from the "It builds" sentence. F-67 holds the claim with `KindEnv.getType` and the test. Both entries are in this chunk, so nothing is kept for a receiver.
- **"Source of these two:" became "Source:"**, since it now serves claim 7 alone. `KindEnv.getType` serves both claim 6 and claim 7, so it stays here and is copied to F-67, as the map says.
- **Claims:** 1 in the default sentence; 2 in the type-parameter sentence; 3 in the range sentence; 4 in "A program's type with no coercion ..."; 5 in "`NaturalNumeral` and `RadixPointNumeral` are written ..."; 6 moved to F-67; 7 in "Each of a numeral coercion's four numbers ..."; 8 in "It builds ..." (P-40 left with claim 6); 9 in the `typecase` sentence (R-963); 10 in "Source:"; 11 in "Tests:" (eight tests; `NatValueZZ32Compiled` to F-67); 12 in "Detail:"; 13 in the getter sentence. F-79's claim 4 comes in as the second sentence; a reader who searches "the checker's numeral types" finds it under the opening's "compiled checker" and "numeral".
- **Taken at the fix round:** the note that `tests/expTest.fss` passes compiled against the one library (F-342's history), since the cold reader could not tell it (below, "The fix round").

## F-345 (clean.txt, line 3)

- **Meaning: changed in two phrases, from their sources.**
  - "no `asFloat` on a numeral type" became "no `asRR64` on a numeral type". Source: `Specification/basic-lib/numbers.tex`, "the numeral types declare no `asRR64`"; `asFloat` stands only in the revision box. Decision it changes: a worker who edits or checks the numbers chapter would search for the wrong getter.
  - "through its coercion from the folded value's type" became "through its coercion from the folded constant's default type", the words of `Specification/basic/expressions/literals.tex`, "Literals". A radix-point quotient folds to a decimal or `p.0 / d`, whose default type is `RR64`, so "the folded value's type" misled.
- **"by the skill's grep" replaced** by what the grep counted: "`Specification/fortress/fortress.log` held no undefined reference, multiply defined label or undefined control sequence". Source: `rung-static-numerals-spec/REPORT.md`, "The failing and the passing run". Rule: no entry names a skill (`resort.md`, "Pointers run one way"). Decision it changes: a worker who repeats the measurement needs to know what was counted.
- **Claims:** 1 in the opening and the second sentence; 2 and 3 in the literals sentences; 4 in the constant sentence; 5 in the numbers sentence; 6 in the binary sentence; 7 in the Appendix I sentence; 8 in "Evidence: one measurement at the rung, not a gated test" (the map's point, settled at round 1); 9 in "Detail:".

## F-67 (clean.txt, line 4)

- **Meaning: unchanged.** Two changes of form.
- **R-406's pointer:** "(F-48, R-406)" became "(F-48, R-406, a part of P-40)". Source: findings.md, "F-67 and F-140"; P-40: "boolean arguments count too once the checker has boolean parameters". These words say whose the repair is: the curator decided the rule. The old line's "open" and "still to build" stay out: they are status words.
- **R-307's sentence:** "The checker does not infer a `bool`, `dim` or `unit` static argument, a defect, and reports it at the declaration's parameter rather than the call (R-307, `XXXNatBoolChecker`)" became "The checker refuses to infer a `bool`, `dim` or `unit` static argument, a defect (R-307, `XXXNatBoolChecker`)". The place of the report is R-307's notes ("at the declaration's parameter, not the call"). `resort.md`, "Defects and ledger rows": the row's message and cause leave the entry. Decision looked for: a worker who meets the error reads the row by its number; the entry's reader decides the same without the place. "Refuses to infer" is R-307's own claim, and is the old line's claim 3.
- **Claims:** 1 in the opening; 2 in the size sentences (F-146); 3 in the R-307 sentence; 4 in the R-406 sentence; 5 in the "Could not infer" sentence (F-69); 6 in "Gated by". F-342's claim 6 comes in as "A size parameter read as a value is a `ZZ32` (`KindEnv.scala`, `getType`; `NatValueZZ32Compiled`)", with F-342's condition on the four numbers. A reader who searches "a `nat` parameter as a value" finds it under the opening's "`nat` and `int` static parameters, the sizes".
- **Lands with F-140** (it cites F-67 for this claim) and with F-342's cut of claim 6.

## F-140 (clean.txt, line 5)

- **Meaning:** round 1's meaning, with two parts of the old line put back at the fix round: walk refuses "at run time", and R-962's question is "not decided by the curator" (below, "The fix round").
- **Claims:** 1 in the opening and the next two sentences; 2 in "It builds P-40"; 3 in "walk refuses one where it binds it"; 4, 8 and 11 stand in F-20 (sizes, landed: walk's exact reading with `NatBigSizeWalk`, R-527, and the `ZZ32`-declared return as R-387), and F-140 points to F-20 for walk's reading; 5 in "The checker types a size read as a value `ZZ32` (F-67)"; 6 in the R-675 sentence; 7 in "Gated by", with `NatRtBigSize` no longer called a refusal; 9 in the R-962 sentence, pointing to F-129 and F-20; 10 removed at round 1 (R-962 holds the open question of where such a size is refused, so a worker reads it there); 12 in "Detail:".
- **Taken at the fix round:** "contested, not decided by the curator (R-962)". The old line's "no decision says where such a size is refused" said whose the question is; `check.md` reads it so, and review-queue item 461 lists the question for the curator. F-20 and F-129, outside the chunk, carry the same pointer without the words: for the judge's "For the chunks that follow".

## F-268 (clean.txt, line 6)

- **Meaning: changed in the limit that F-315's claim 6 brings, from its source.** Round 1 wrote "`Bottom`, `Self` or an abbreviated type as such a static argument is refused, by reading of `CodeGen.generateTypeReference` (R-?1)". The new text: "`Bottom`, `Self`, or a type with a dimension or a unit, as such a static argument is refused, read in `CodeGen.generateTypeReference` and not run. The specification lets no program write `Bottom` and has no `Self` type, and dimensions and units are not built (R-26). An array type there reaches the code generator as a trait type, such as `Array1`, since the checker normalizes it (`TypeNormalizer`); whether it compiles there is not run."
  - Source: `CodeGen.generateTypeReference`, whose `SelfType`, `BottomType` and `AbbreviatedType` branches are empty and fall to 'Only handling some static args of generic types in extends clause' (read). `Specification/basic/types-vals-vars.tex`, "Kinds of Types": `BottomType` "cannot be written in a program"; no `Self` type in `Specification/`. `ProjectFortress/astgen/Fortress.ast`: `ArrayType` and `MatrixType` are `OutAfterTypeChecking`; `TypeNormalizer` makes them `Array1` to `Array3` and `Matrix`. So the abbreviated types that reach the branch are `TaggedDimType` and `TaggedUnitType`. `Specification/basic/dimensions.tex`: "Dimensions and units are not yet supported."
  - Why no new row, against the map and round 1's `R-?1`: `resort.md`, "Defects and ledger rows": a case that the code does not handle is a limit where neither the specification nor the team's design asks for it. The specification asks for no `Bottom` or `Self` there. The dimension and unit case is R-26's. Findings.md asked for this bounded read; the assessment made it.
  - Decisions it changes: a worker who meets the refusal would file it, or try to repair `Bottom` and `Self`; a worker who writes an array type in an `extends` clause would think it refused. The array sentence corrects the reading that round 1's "an abbreviated type" gave, and `compiler.md:84` gives (concepts.md, "For the skill writer").
- **The `GETSTATIC` sentence:** "`GETSTATIC fortress/AnyType$Any$RTTIc.ONLY`" became "a `GETSTATIC` of the `ONLY` field of `Any`'s RTTI class". The class name is computed (`Naming.stemClassToRTTIclass`), so a search for the string finds nothing, which is the check of 2026-11-24. The route and the method stay.
- **Claims:** 1 in the opening; 2 in the `GETSTATIC` sentence; 3 in the R-1158 sentence; 4 in "Tests:"; 5 in "Detail:"; 6 in the `Holder` clause. F-315's claim 6 comes in as the limit above, with `rung-codegen-walls/REPORT.md`, section 1, already in "Detail:". A reader who searches "a static argument in an `extends` clause" finds it under the opening.
- **Lands with F-315's split** (sizes' group G5), and with the repoints of `sources.md:1007` and `:1023` (`repoint.md`).

## F-315 and its new entry (clean.txt, lines 9 and 10; `splits/F-315/`)

- **Meaning:** unchanged from round 1. Round 1's split stands (findings.md, "The rest of round 1's split stands"). `kept.md` and `new-1.md` are round 1's, word for word.
- **Claims:** 1 removed (F-268's claim 1 states the same emission); 2 and 3 in `kept.md`; 4, 5, 7 and 8 in `new-1.md`; 6 in F-268, as a limit; 9, F-34's pointer, in `new-1.md` beside F-34's measure; 10 copied to both sides by test; 11 in `kept.md` ("Where the text ... split", 4) and in `new-1.md` (item 3).
- `splits/F-315/note.txt` and `repoint.md` are new at this round. `section.txt` is not needed: the new entry stays in F-315's section.

## F-322 (clean.txt, line 7)

- **Meaning: changed; its last sentence is cut.** Round 1: "After the switch-over the compiled code needs a Java string out of the one library's values, so the compiled path must flatten as walk does; that is neither designed nor probed."
  - Why: walk does not flatten. The library's overload over `String` flattens in Fortress and calls the native over `FlatString`, and walk's loader refuses a `String` parameter (`rung-string-natives/REPORT.md`, "Decisions" 1 and 2). "Must flatten" and "neither designed nor probed" come from the review's section 6 (a), point 6, an option that was not taken.
  - Why the need is cut too (fix round, `check.md`, fidelity): the review predates R-874's fix. Under the one library's selection the code generator already gives a helper's Java `String` the string of a `FlatString`: `FortressMethodAdapter.stringTraitConverter` casts the argument to `FJavaString` and calls `getValue` (read); R-874 is fixed at `f6469d96e`; F-396. Review-queue item 360, which cited F-322 for the switch-over's design, stands under "Settled or stale", so no live file needs the sentence. PLAN.md:90 cites F-322 for claim 3, which stays.
  - The pointer "and finding 6" left "Detail:". "item 15" became "section 2.4, item 15": the review numbers four paragraphs 15.
- **Wording (fix round):** "as the count and distance stages do" became "in the count and distance stages and in a compile under the one library's selection". Source: `NamingCzar.fortressTypeForForeignJavaType` takes the one library's table when `FortressBuiltin` is the builtin library, and `Shell.useCompilerLibraries` sets it so under the selection (`check.md`, F-322, read there; `rung-first-run-one-library/REPORT.md`, opening). A worker would otherwise trust `compiler.md:109`'s `JavaString` reading under the selection.
- **Claims:** 1 in the opening and the `NamingCzar` sentence; 2 in the walk sentence (F-299); 3 in "So the count and distance stages pass a binding that walk refuses", a limit with no site, not a new row, against the map (round 1's settlement; assessment, F-322, claim 3); 4 in "No binding ... has no site" and the need sentence; 5 in "Read in the code"; 6 in "Detail:".

## F-332 (clean.txt, line 8)

- **Meaning: one sentence added, owed by natives' ruling.** "The Java `FortressBufferedWriter` under every writer holds a `java.io.BufferedWriter` that each `fileOps` factory builds, so a buffer of `BufferedWriter`'s own would be a second one over the same bytes (read in `FortressBufferedWriter.java` and `fileOps.java`)."
  - Source: `rung-io-writer/REPORT.md`, "Decisions" 8; `FortressBufferedWriter.java`, field `writer`; `fileOps.java`, `jbwOpen`, `jbwStdOut` and `jbwStdErr`, each `new FortressBufferedWriter(name, new BufferedWriter(...))` (read).
  - Decision it changes: whether to give the writers a buffer (natives' scenario 4: no reader had it from the entries).
- The worker's-choice pointer now names its item: "(`rung-io-writer/REPORT.md`, "Decisions" 8)".
- **Claims:** every claim of the landed line stays where it stands; nothing else changed.

## Places where this round departs from the map

- F-315's claim 6: the map sends it to F-268 as a defect with no row; round 1 filed `R-?1`. Here it is a limit in F-268, with R-26 for the dimension and unit case, and no row is added (F-268, above).
- F-322's claim 3: the map asks for a new row. It stays a limit with no site, as round 1 settled.
- F-342's claim 11: the map copies the whole test list to F-67. Only `NatValueZZ32Compiled` goes, since it tests claim 6 alone.

## Rows

None rewritten, none added. `proposals.rewrite` and `proposals.add` are not written. Round 1's `R-?1` (sizes' `proposals.add`) is not filed.

## The fix round: the other points of `check.md`

Each sentence below was checked at its source before it was written.

- **F-79 (wording):** "In the one library (`Library/FortressLibrary.fsi`)" became "In that library (...)": the opening's interpreter's library and the one library are one library. The four numbers, and that `NaturalNumeral` lacks `m`, go to `concepts.md`.
- **F-342 (wording):** "a join" became "the branches of a join, as an `if`'s" (`rung-numeral-checker/REPORT.md`, "a join's branches"; `XXXNumeralJoinBeyondRange.test`). `tests/expTest.fss` is now "a team test that passes compiled against the one library" (F-342's history, 2026-11-29: "passes compiled against the one library (step 7's list)"); a reader could not tell that a test in walk's folder runs compiled. "Bounded number type" and the ranking of a numeral's conversion go to `concepts.md`.
- **F-345 (wording), from `literals.tex` and `binary.tex`:**
  - "each converted where it stands, and folded, one value per place" became "each numeral converted where it stands, an expression of numerals alone folded first, and one value made for each place".
  - "a program's type receiving a numeral as written, its minus on the coercion's result" became "a program's type receiving a numeral as written through its coercion, and `-3` as the type's own prefix `-` on the coercion's result for `3`" (`literals.tex`, "A numeral as written under the prefix operator `-`, as `-3`, is that operator of the type applied to the coercion's result").
  - "The numeral declarations of the chapter on binary words ... are expressible now and left out" became "The chapter on binary words keeps its declarations over `NaturalNumeral` as the Working Draft gives them, with a revision box: they are expressible now, and no library declares them". `check.md` proposed "boxes"; `binary.tex` holds one box (`revival-numerals`), so the text says "a revision box".
  - "rung" and "static numerals" go to `concepts.md`.
- **F-67 (coverage):** "Detail:" now carries claim 6's report section: "for a size read as a value, `compile-ladder/rung-numeral-checker/REPORT.md`, "1. What changed and why"".
- **F-67 (wording):**
  - "in the exclusion of instantiations" became "in the rule that no type extends two instantiations of one generic trait" (P-40's words).
  - "(F-48, R-406, a part of P-40)" became "(F-48; R-406, its repair a part of P-40)". This keeps whose the repair is and stops the reading "P-40 built it".
  - "an error only where it is used" became P-40's own "an error only when it reaches a type, a name or a value". The reader had found it at odds with the refused call.
  - "one of a numeral coercion's four numbers, a `nat` parameter too, is not a size" (`FortressLibrary.fsi`: `nat n, nat r, nat v`).
- **F-140 (fidelity):** "walk refuses one where it binds it" became "walk refuses one at run time, where it binds it", the old line's condition (`rung-size-range/REPORT.md` section 6: `EvalType.bindGenericParameters`).
- **F-140 (coverage):** "contested, not decided by the curator (R-962)" (above). The `XXX` tests that pass because their program is refused go to `concepts.md`, and the skill's `tests-writing.md` goes to "For the skill writer".
- **F-268 (wording):** "`ExtendsGenericAtTupleOfAny.test` (a tuple and an arrow)": the test's program declares `FnHolder extends Holder[\Any -> ZZ32\]` too.
- **F-315 (rule):** `splits/F-315/note.txt` now puts claim 9 in NEW1, beside F-34's measure, and lists F-315's claims as 2, 3 and 11.
- **F-322:** above.
- **F-332 (wording):** "its loader" became "walk's loader". "`File` and `Reader` are plain components, and each object holds" became "The components `File` and `Reader` are plain Fortress, and each of their objects holds" (`Library/Reader.fss`: a component and an object in it). Walk's world and a rung's judge go to `concepts.md`.

## Questions for the curator

- None blocks this chunk. The question on R-962 is settled from the old line's own words (F-140, above). One narrow point no decision needs now: whether `trait T extends Holder[\RR64[3]\]` compiles. By reading it reaches the code generator as `Array1[\RR64, 0, 3\]`; one compile would show it.
