<!-- The check of the re-sort's round-2 chunk "r2-numbers" (facts: F-79, F-342, F-345, F-67, F-140, F-268, F-315 and its new entry, F-322, F-332), by the clarity workflow's checker: each rewritten entry against main's line, round 1's text and its sources; the cold reader's answers against the source meaning; coverage of each claim of plan.md, the rules of resort.md, what each entry adds; each failure classed. Nothing run but grep, sed, git and facts-extract.sh. -->

# Check: chunk "r2-numbers"

Base: `main` as the worktree holds it. "The old line" is the entry on `main`; "round 1" is its text in `runs/chunks/<chunk>/proposals.apply` (F-315's split in `runs/chunks/sizes/splits/F-315/`). Paths are from the repository's root unless they start with `compile-ladder/` or `reviews/` (under `explorations/`).

A word diff of round 1 against `clean.txt`: F-79, F-140, F-315's `kept.md` and `new-1.md` are round 1's word for word; F-342, F-345, F-67, F-268, F-322 and F-332 change only where `proposals.md` says. So round 2's own changes are the ones below; round 1's sentences were checked again against their sources where the cold reader stumbled or a claim moved.

## The mechanical checks

- `cat proposals.apply splits/*/*.md | perl ...` (openings holding `R-N`, `P-N`, `F-N`): prints nothing.
- `grep -nE '^\|.*\b[FP]-[0-9]+' proposals.rewrite proposals.add`: prints nothing; neither file exists (no row rewritten or added).

## What each entry adds: lengths in characters (the line without `- F-N `)

| Entry | Old | New | Opening old | Opening new |
|---|---|---|---|---|
| F-79 | 1353 | 1219 | 319 | 171 |
| F-342 | 2139 | 2485 | 179 | 84 |
| F-345 | 1631 | 2032 | 111 | 90 |
| F-67 | 989 | 1403 | 67 | 78 |
| F-140 | 1713 | 1106 | 169 | 95 |
| F-268 | 879 | 1210 | 201 | 138 |
| F-315 (kept) | 1375 | 519 | 160 | 59 |
| F-315's new entry | (from F-315) | 820 | | 67 |
| F-322 | 847 | 986 | 198 | 131 |
| F-332 | 2413 | 2690 | 131 | 131 |
| Total | 13339 | 14470 | | |

Sentences new against the old line (moves and rewordings not listed), with where each came from and the test:

| Entry | Sentence | From | Verdict |
|---|---|---|---|
| F-342 | "It types a numeral by its own numeral type: `Types.INT_LITERAL` ..." | F-79's claim 4, moved in | keeps; `Types.java` read by the assessment |
| F-342 | "... since a folded quotient of integer numerals is a `QQ` (F-339; ...)" | reader's question (round 1), narrowed at round 2 | keeps; true: `IntegerLiteralFoldingVisitor.written`, a `QUOTIENT` constant is `n / d`, a `RADIX_POINT` one a decimal or `p.0 / d` (read) |
| F-342 | "A tie among declarations at a numeral is F-366's." | round 1, in place of F-73's claim 5 | keeps; F-366 holds the tie rule ("the one at which the numeral's default needs none runs") |
| F-342 | "Where nothing fixes a type, a radix-point numeral that rounds to an infinity ... (R-980, contested, the curator's to decide)." | round 1 from R-980; the few words at round 2 | keeps; R-980's notes end "Open: whether the default refuses it; the curator's." |
| F-345 | "Evidence: one measurement at the rung, not a gated test: ... `fortress.log` held no undefined reference, multiply defined label or undefined control sequence." | the map's point (claim 8); the grep's patterns at round 2 | keeps; `rung-static-numerals-spec/REPORT.md`, "The failing and the passing run": the `grep -c` of those three patterns printed 0 |
| F-67 | "A size parameter read as a value is a `ZZ32` (...); one of a numeral coercion's four numbers is not a size, and is a `ZZ` ... (F-342)." | F-342's claim 6 with its condition, moved in | keeps; `KindEnv.getType` (read: `KindInt` and inexact `KindNat` give `sizeValueType`, `ZZ32`; an exact `KindNat` gives `ZZ`). Its report section did not come with it (coverage, below) |
| F-67 | "It builds P-40, the curator's decision that sizes are checked and that a size which inference leaves unknown is an error only where it is used." | round 1, the shape's subject words | keeps; P-40's opening words. The cold reader stumbled on it (comprehension, below) |
| F-140 | "... `NatRtBigSize`, which compiles and dispatches in-range sizes above 2^31-1" | round 1, a fix (it is no refusal) | keeps; assessment: the test runs to `PASS` |
| F-268 | "The specification lets no program write `Bottom` and has no `Self` type, and dimensions and units are not built (R-26)." | round 2, why the refusal is a limit | keeps: a worker who meets the refusal would otherwise file a row or repair it. True: `types-vals-vars.tex:107` ("they cannot be written in a program"); no `\TYP{Self}` in `Specification/`; `SelfType` is an internal node (`Fortress.ast`); `dimensions.tex:15`, R-26 |
| F-268 | "An array type there reaches the code generator as a trait type, such as `Array1`, since the checker normalizes it (`TypeNormalizer`); whether it compiles there is not run." | round 2, against round 1's "an abbreviated type" and `compiler.md:84` | keeps; `StaticChecker` runs `TypeNormalizer` over the whole unit (`StaticChecker.java:210`), whose comment maps array types to `Array1`..`Array3` and `Matrix`; `ArrayType` is `OutAfterTypeChecking` (`Fortress.ast:1090`) |
| F-322 | "No binding of the one library declares a helper parameter `String`, so the difference has no site." | round 1, review item 15 | keeps; a grep of `Library/*.fss` for a helper binding with a `String` parameter finds none |
| F-322 | "After the switch-over, the compiled code needs a Java string out of the one library's values (`reviews/string-natives-2026-11-05.md`, item 15)." | round 2, cut from round 1's last sentence | **fails** (fidelity, F-322 below) |
| F-332 | "The Java `FortressBufferedWriter` under every writer holds a `java.io.BufferedWriter` that each `fileOps` factory builds, so a buffer of `BufferedWriter`'s own would be a second one over the same bytes (read in ...)." | natives' ruling, round 2 | keeps; `FortressBufferedWriter.java:24` (`final BufferedWriter writer`), `fileOps.java:80`, `:88`, `:93` (each `new FortressBufferedWriter(name, new BufferedWriter(...))`); the compiled `FJavaBufferedWriter` (`src-one`) holds the same class; `rung-io-writer/REPORT.md`, "Decisions" 8 |
| New entry | "... in F-34's measure, by which the code generator refuses no declaration of the one library" | round 1, F-315's claim 9 rewritten | keeps; F-34's opening says the same of the fourteen components (F-396: the one library's fourteen) |

## F-79

- **Fidelity: pass.** Round 1's text, unchanged. Read again: `Library/FortressLibrary.fsi:451-466` (`Numeral extends Number`; `AnyNaturalNumeral extends Numeral excludes { AnyRadixPointNumeral }`; the four traits end with no member; no `opr =` names a numeral type). Claim 4 moved to F-342; the line number `:458-466` is cut by rule.
- **Coverage: pass.** Claims 1 to 3 and 5 stand; 4 is F-342's second sentence; 6 stands but for "the count stage's 0", removed by "a value that each landing replaces": F-53 holds the checker count at the last gate. The decision looked for: a worker who edits the numeral types and must keep the count at 0; the gate runs the stage, and F-53 gives its value. No live file cites F-79 for it (`git grep -w F-79` over `.claude`, PLAN, the review queue, the tools, `ProjectFortress`).
- **Rule: pass.** One opening claim; no line number; no restated row.
- **Comprehension.** The reader's account matches the source but for two points:
  - "the four numbers": the reader lacked them, and so read the opening, "traits whose static parameters are the four numbers", as false for `NaturalNumeral`, which has three. The source (`FortressLibrary.fsi:451-455`; P-174): the digit count `n`, the digits after the radix point `m`, the radix `r`, and the digits read as one integer `v`; `NaturalNumeral` has no `m`. **Concept**: the four numbers, with `m` a radix-point numeral's alone; define in the `fortress-repo` core, "Numbers" (as `concepts.md` proposes; add that `NaturalNumeral` lacks `m`, which makes the opening read true).
  - "In the interpreter's library" (opening) and "In the one library" (next sentence) read as a contrast; they are one library. **Wording**: "In that library (`Library/FortressLibrary.fsi`), `NaturalNumeral` lies below ...". The other points (`Numeral` a subtype of `Number`; "none" covering all five traits) the reader read right.

## F-342

- **Fidelity: pass.** Round 2's three changes hold:
  - "a folded quotient of integer numerals is a `QQ`": `IntegerLiteralFoldingVisitor.java`, `kind`/`join` keep `RADIX_POINT` when either operand has it; `written` writes `QUOTIENT` as `n / d` and `RADIX_POINT` as a decimal or `p.0 / d` (read; `4/2` too stays `n / d`, a `QQ`).
  - "(R-980, contested, the curator's to decide)": R-980's notes, "Open: whether the default refuses it; the curator's."
  - Claim 6 cut with `NatValueZZ32Compiled` and "and P-40's size value"; "Source:" serves claim 7 alone. `NatValueZZ32Compiled` tests claim 6 only (`rung-numeral-checker/REPORT.md:145`).
- **Coverage: pass in F-342** (claims 1 to 5 and 7 to 13 where `proposals.md` says; 6 to F-67, whose report section fails there).
- **Repoints: pass.** `repoint.md` lists `sources.md:1205`, `:1247`, `:1259`, the lines that cite F-342 for claim 6, each checked at its line. Review-queue item 441 (`review-queue.md:1356`, "(R-486 closed; F-342)") cites it for claim 6 too, but sits under "Answered by a decision of his", a finished record that keeps its citation. No FACTS or POSITIONS entry cites F-342 for claim 6 (F-140's old line, in this chunk, now cites F-67).
- **Rule: pass.**
- **Comprehension.** The reader matches the source but for:
  - "bounded number type": **concept**, a number type of fixed range (`ZZ32`, `ZZ64`, `NN32`, `NN64`, `RR32`, `RR64`, not `ZZ` or `QQ`); define in the core, "Numbers".
  - "the conversion into the default ranks as no coercion": **concept**, how a numeral's conversion counts when the checker ranks declarations at a call; define in the core, "Numbers", beside the numeral exception it already states ("A numeral is the one exception ...").
  - "a join": **wording**, "the branches of a join, as an `if`'s" (`rung-numeral-checker/REPORT.md:131`, "a join's branches"; `XXXNumeralJoinBeyondRange.test`). Mild.
  - `tests/expTest.fss`, in walk's folder, cited for a compiled claim: the reader could not tell that it runs compiled. **Wording** (the assessment allowed it; the writer declined since no finding names it): "`tests/expTest.fss`, a team test that passes compiled against the one library". Source: F-342's history, 2026-11-29, batch 36b's C23 ("which passes compiled against the one library (step 7's list)"). Optional: the claim stands on F-339 without it.
  - The pointers (F-366, F-407, P-173, P-174) the reader took as pointers, which they are: no failure.

## F-345

- **Fidelity: pass.** "no `asRR64` on a numeral type": `numbers.tex:61-63` ("the numeral types declare no \VAR{asRR64}"); `asFloat` only in the box `revival-asfloat` (`:72-75`). "from the folded constant's default type": `literals.tex:267-270`, the same words. The grep sentence: the report's `grep -c` patterns are undefined references (`LaTeX Warning: Reference`), multiply defined labels and `! Undefined control sequence`; it printed 0. No skill is named.
- **Coverage: pass.** Claims 1 to 9 where `proposals.md` says; the line numbers of claims 3 to 5 cut by rule.
- **Rule: pass.** No number in the opening (P-174, P-176, P-171 moved to the body).
- **Comprehension.** The reader's account is right in substance; it differs where the text is hard to parse, each a **wording** failure carried from the old line:
  - "a program's type receiving a numeral as written, its minus on the coercion's result": "its" read as the numeral's or the type's. Source (`literals.tex:265-267`): the type's own prefix `-` applied to the coercion's result. Wording: "a program's type receiving a numeral as written through its coercion, and `-3` as the type's own prefix `-` on the coercion's result for `3`".
  - "each converted where it stands, and folded, one value per place": Wording: "each numeral converted where it stands, an expression of numerals alone folded first, and one value made for each place".
  - "The numeral declarations of the chapter on binary words ... are expressible now and left out": read as removed from the chapter. Source (`advanced-lib/binary.tex:925-932`): the declarations stand as the Working Draft gives them, with a box saying that the revival's numeral type could express them and that no library declares them. Wording: "The chapter on binary words keeps its declarations over `NaturalNumeral` as the Working Draft gives them, with boxes: they are expressible now, and no library declares them (`advanced-lib/binary.tex`)."
  - "one measurement at the rung": **concept**, a rung (one unit of the revival's work, with its report under `compile-ladder/rung-*/`); define in the short orientation that replaces the revival part. "static numerals" likewise (the numeral design of P-174 and P-176): **concept**, with "numeral type" in the core, "Numbers". Mild.

## F-67

- **Fidelity: pass.** "refuses to infer a `bool`, `dim` or `unit` static argument, a defect (R-307, ...)": R-307's claim ("refuses by name to infer"), status `NEGATIVE-VERIFIED`, class implementation gap. The cut of "reports it at the declaration's parameter rather than the call": R-307's notes hold it ("at the declaration's parameter, not the call"). "(F-48, R-406, a part of P-40)": P-40, "boolean arguments count too once the checker has boolean parameters". The claim that came in: `KindEnv.getType` (read, `KindEnv.scala:67-77`, `:107-136`).
- **Coverage: fails, one.** F-342's claim 6 came without its report section. Its detail is `compile-ladder/rung-numeral-checker/REPORT.md`, "1. What changed and why", the paragraph "The size read as a value (P-40, fork C5, R-486)" (`:37`), and `NatValueZZ32Compiled` came in with commit `53a6074ed`, that rung's; F-67's "Detail: `compile-ladder/rung-nat-checker/REPORT.md` section 1" is an earlier rung's and says nothing of it. resort.md: "A claim takes its own conditions, meaning, tests, evidence and report section with it ... A report pointer that serves claims on both sides is copied." **Coverage**: add to F-67's "Detail:" "`compile-ladder/rung-numeral-checker/REPORT.md`, "1. What changed and why", for a size read as a value".
- **Rule: pass.**
- **Comprehension.** The reader's account matches but for three points, each **wording**:
  - "A call that leaves a size unknown is refused" beside P-40's subject "an error only where it is used": the reader found them contradictory. P-40: a size that inference leaves unknown "is an error only when it reaches a type, a name or a value. So a declaration may declare a size that none of its types uses, and pass. A call that cannot fix a size of the declaration that it would choose is refused". Wording: "It builds P-40, the curator's decision that sizes are checked and that a size which inference leaves unknown is an error only when it reaches a type, a name or a value."
  - "in the exclusion of instantiations": the reader could not tell which check. Wording: "It compares no `bool` arguments in the rule that no type extends two instantiations of one generic trait, so ...".
  - "(F-48, R-406, a part of P-40)": read as either "P-40 decides the repair" or "P-40 built it". Wording, keeping whose the repair is: "(F-48; R-406, its repair a part of P-40)".
  - "one of a numeral coercion's four numbers is not a size": the reader did not know that they are `nat` parameters too. Wording: "one of a numeral coercion's four numbers, a `nat` parameter too, is not a size". With the core's "size" (`concepts.md`), the concept is the core's.

## F-140

- **Fidelity: fails, one.** Round 1 dropped a condition. Old line: "Walk refuses it at run time, where it binds the size to a static parameter." New: "walk refuses one where it binds it to a static parameter." The reader asked "at load or at run time". Source: `rung-size-range/REPORT.md`, section 6: walk's `EvalType.bindGenericParameters` refuses it, when the binding runs. A worker who writes a walk test of the refusal, or expects walk to refuse an unreached instantiation, decides on "at run time". **Wording**: "walk refuses one at run time, where it binds it to a static parameter."
- **Coverage: fails, one.** The words that say whose R-962's question is were cut. The old line: "Also open (R-962, contested): ... where P-173 makes it a `ZZ32` and no decision says where such a size is refused". "No decision says" is the record's way of saying that the curator has not decided it; the active review-queue item 461 (`review-queue.md:41`, ":482") lists the question for him ("No default on record"). Round 1 cut the sentence as a plan (claim 10, the map's cut), which R-962's "Open: ..." holds, but resort.md keeps whose a decision is beside the pointer "even where the row says them too", and the checker's part counts the cut of those words as coverage. The writer declined them ("neither the row nor the old line says whose"); I read the old line as saying it. **Coverage**: "...; contested, not decided by the curator (R-962)." F-20 and F-129, outside the chunk, carry the same pointer without the words; for the judge's "For the chunks that follow". This also answers the writer's question for the curator: the words come from the old line, not only from item 461.
- Claims 4, 8 and 11 stand in F-20 (read: F-20 holds walk's exact reading, `NatBigSizeWalk`, R-527, and the `ZZ32`-declared return); claim 10 is the row's; the other claims where `proposals.md` says. Who cites F-140 (F-146, F-222, P-40, `sources.md:1193`, review item 461) cites it for claims that stay.
- **Rule: pass.**
- **Comprehension.** Besides "at run time" (above): the reader took the `XXX` tests that pass because their program is refused as defect tests, by the skill's definition ("Gated expected failure. It asserts the answer that the specification gives, and fails today", `tests-writing.md:12-13`). Here the refusal is the right answer and the test stays. **Concept**: an `XXX` test whose program is refused by design; define in `tests-writing.md`, "`XXX` test". The entry says it rightly.

## F-268

- **Fidelity: pass.** Read: `CodeGen.generateAnyTypeReference` calls `generateTypeReference` with `Any`'s id and no arguments, which emits `GETSTATIC` of `Naming.stemClassToRTTIclass(...)`'s `Naming.RTTI_SINGLETON` (`"ONLY"`, `Naming.java:145`); the `SelfType`, `BottomType` and `AbbreviatedType` branches are empty and fall to `throw new CompilerError("Only handling some static args of generic types in extends clause")` (`CodeGen.java:6796-6817`). `AbbreviatedType`'s kinds are `ArrayType`, `MatrixType` (both `OutAfterTypeChecking`), `TaggedDimType` and `TaggedUnitType` (`Fortress.ast:1084-1110`). No new row: by resort.md, a limit where neither the specification nor the team's design asks for the case. The map's row is departed from, and `proposals.md` says why. Note, not a failure: the branch's final `else` falls to the same throw for any other type; no written type reaches it that I could name, and the old line listed none.
- **Coverage: pass.** Claims 1 to 6 where `proposals.md` says; F-315's claim 6 in the limit, narrowed to what the code refuses.
- **Repoints: pass.** `repoint.md` and `splits/F-315/repoint.md`: `sources.md:1007` (its first F-315 to the new entry, its second to F-268) and `:1023` (F-268 beside F-315), each at its line.
- **Rule: pass.**
- **Comprehension.** The reader saw the entry contradict `compiler.md:84` (a tuple holding `Any` crashes, R-889; an array type is refused) and could not tell which is current. The entry is: R-889 is fixed and `ExtendsGenericAtTupleOfAny` runs. **Concept** (the skill): `concepts.md`, "For the skill writer", lists both sentences of `compiler.md:84`. The reader also could not tell whether the arrow case is gated: `ExtendsGenericAtTupleOfAny.fss:14` (`FnHolder extends Holder[\Any -> ZZ32\]`) gates it. **Wording**: "Tests: `compiler_tests/ExtendsGenericAtAnyCompiled.test`, `ExtendsGenericAtTupleOfAny.test` (a tuple and an arrow), ...".

## F-315 and its new entry

- **Fidelity: pass.** Round 1's text, word for word. `CodeGen.fnDeclCompilableModifiers` (`CodeGen.java:3469-3472`: `GetterSetter`, `IO`, `Private`, `Abstract`, `Test`, `Override`). F-34's opening agrees with "the code generator refuses no declaration of the one library".
- **Coverage: pass.** Claim 1 cut (F-268's claim 1, with `ExtendsGenericAtAnyCompiled.test`); 2, 3, 11 in `kept.md`; 4, 5, 7, 8, 9 in `new-1.md`; 6 in F-268; 10 copied by test.
- **Rule: fails, one** (`splits/F-315/note.txt`, new at this round). It says "F-315 keeps the forbid clause (claims 2, 3, 9 as F-34's pointer left it, 11)", but `kept.md` holds no F-34; claim 9 stands in `new-1.md` ("in F-34's measure"), as `proposals.md` says, and the note's NEW1 list ("claims 4, 5, 7, 8") omits it. The note is the history's record of where each claim went (resort.md, "splits/F-N/"). **Wording**: "F-315 keeps the forbid clause (claims 2, 3, 11) ...; NEW1 takes the test and override modifiers (claims 4, 5, 7, 8, and 9, F-34's pointer, beside F-34's measure) ...".
- **Comprehension.** F-315: the reader matches. The new entry: the reader matches; its "no F- number" is the split's (`record.py split` numbers it). "the selection of the one library": **concept** (`concepts.md`, beside "one library"). What a compiled `test` declaration is at run time: **concept**, the `test` modifier; define where the skill names `fortress test`. Mild.

## F-322

- **Fidelity: fails, one** (uncertain at first; settled). Round 2's last sentence: "After the switch-over, the compiled code needs a Java string out of the one library's values (`reviews/string-natives-2026-11-05.md`, item 15)." The review (2026-11-05) gives the need; it predates R-874's fix. Today, under the one library's selection, the code generator gives a helper's Java `String` a Java string out of the one library's value: `FortressMethodAdapter.stringTraitConverter` casts the argument to `FJavaString`, `FlatString`'s payload class, and calls its `getValue` (`compiler/nativeInterface/FortressMethodAdapter.java:76-96`, read); R-874 is `FIXED` at `f6469d96e`; `compile-ladder/rung-first-run-one-library/REPORT.md`, the opening ("the converters"); F-396 (`FlatString` over a payload class). The cold reader concluded that it is "still to build", more than the evidence shows. The writer kept it for review-queue item 360; that item sits under "Settled or stale: these leave the lists" and cites F-322 for "that they bear on the switch-over's design", which round 1 cut and the judge released, so the sentence does not serve it either; PLAN.md:90 cites F-322 for claim 3, which stays. **Wording**: cut the sentence, as the assessment's better reading; "Detail:" keeps the review. If the judge keeps a sentence on the compiled side, its source-true form: "Under the one library's selection, the code generator gives a helper's Java `String` the string of a `FlatString`, casting the argument to `FlatString`'s class (`FortressMethodAdapter`, `stringTraitConverter`, read in the code)."
- **Pointer: fails, one.** "`reviews/string-natives-2026-11-05.md`, item 15" (in the sentence above and in "Detail:", round 1's): the review numbers its paragraphs per section, and four paragraphs are numbered 15 (`:63`, `:156`, `:216`, `:322`). The one meant is section 2.4's (`:156`). **Wording**: "section 2.4, item 15".
- **Coverage: pass.** Claims 1 to 6 where `proposals.md` says; claim 3 a limit with no row (the map departed from, with the reason). `StaticNativeApp.javaForParameter` (read: `"String".equals(t) ? null : ...`).
- **Rule: pass.**
- **Comprehension.** "Where it checks the one library, as the count and distance stages do": the reader read "as ... do" either as the whole list or as examples, and the skill (`compiler.md:109`, `:123`) told it that a compile reads a Java `String` as `JavaString`. Source: the table applies wherever the library in use is the one library: `NamingCzar.fortressTypeForForeignJavaType` takes `oneLibraryTypeForForeignJavaType` when `WellKnownNames.fortressBuiltin()` is `FortressBuiltin`, and `Shell.useCompilerLibraries` sets it so under the selection (`Shell.java:381-383`, read); the rung's recorded failure under `FORTRESS_LIBRARY=one` names the one library's `String` at a helper's Java `String` (`rung-first-run-one-library/REPORT.md`, opening; commit `f6469d96e`'s message). **Wording**: "Where it checks the one library, in the count and distance stages and in a compile under the one library's selection, ...". **Concept** (the skill): `compiler.md:109`'s "In a compile, it reads ... `String` as `JavaString`" holds against the prelude only; add to "For the skill writer".

## F-332

- **Fidelity: pass.** The added sentence holds (table above), and the pointer "(`rung-io-writer/REPORT.md`, "Decisions" 8)" names the item that holds both the choice and the sentence's ground.
- **Coverage: pass.** The landed line stays but for the sentence.
- **Rule: pass.**
- **Comprehension.** The reader has the decision the ruling asked for (no second buffer; the choice a worker's). It stumbled on the landed text, each **wording** or **concept**, none new at this round:
  - "the checker's walk-world table": **concept**, walk's world, the checker checking the interpreter's library (the count and distance stages, and a compile under the selection: F-322 above); define in `compiler.md`, "Natives".
  - "`File` and `Reader` are plain components": `Reader` is a component and an object in it (`Library/Reader.fss:12`, `:24`). Wording: "The components `File` and `Reader` are plain Fortress, and each of their objects holds its Java-backed value in its field `under`."
  - "its loader takes the trait by its name": wording, "walk's loader".
  - "a choice of the reader's judge": **concept**, a rung's judge; define in the short orientation. "the one library's selection": **concept** (`concepts.md`).

## For the skill writer (to add to `concepts.md`)

- `.claude/skills/fortress-repo/references/compiler.md:109`: "In a compile, it reads ... `String` as `JavaString`": under `FORTRESS_LIBRARY=one` a compile reads a helper's Java `String` as the one library's `String`, as the count and distance stages do (`NamingCzar.fortressTypeForForeignJavaType`, `Shell.useCompilerLibraries`; F-322).
- `.claude/skills/fortress-repo/references/tests-writing.md:12-13`: "`XXX` test ... fails today ... red when the defect is fixed": the record also gates a refusal that is the right answer by an `XXX` test that stays (F-140).

## Per entry

- F-79: comprehension: concept (the four numbers, `NaturalNumeral` lacking `m`, core "Numbers"); wording ("In the one library" beside "the interpreter's library").
- F-342: pass on fidelity, coverage and rule; comprehension: concept (bounded number type; a numeral's conversion in ranking); wording (a join; `expTest.fss` compiled, optional).
- F-345: pass on fidelity, coverage and rule; comprehension: wording (the type's minus; each converted; the binary chapter's declarations), concept (rung; static numerals).
- F-67: coverage (claim 6's report section, `rung-numeral-checker/REPORT.md` section 1, not carried); comprehension: wording (P-40's "only when it reaches a type, a name or a value"; the exclusion rule named; R-406's few words; the four numbers `nat` too).
- F-140: fidelity (dropped "at run time"); coverage (the cut of whose R-962's question is: "not decided by the curator"); comprehension: concept (`XXX` for a lasting refusal).
- F-268: pass on fidelity, coverage and rule; comprehension: concept (the skill's `compiler.md:84`, listed); wording (the arrow's test).
- F-315 and its new entry: rule (`note.txt` puts claim 9 in F-315); comprehension: concept (the selection; the `test` modifier).
- F-322: fidelity (the need sentence, met by R-874's converter: cut); wording (the review's "item 15" is section 2.4's; "in a compile under the one library's selection"); concept (the skill's `compiler.md:109`).
- F-332: pass on fidelity, coverage and rule; comprehension: concept (walk's world; a rung's judge), wording (`File` and `Reader`; "its loader").
