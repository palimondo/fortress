<!-- The assessment of the re-sort's round-2 chunk "r2-numbers" (F-79, F-342, F-345, F-67, F-268, F-315, F-140, F-322, F-332), by the clarity workflow's assessor in re-sort mode: each item that plan.md, findings.md, remains.md, the map's section 8 and the checks of 2026-11-24 raise for an entry, settled by a bounded read with its source; each check that fails on the entry as main holds it, with its quoted passage; each place where the map and resort.md differ; and each entry's disposition. Nothing run but grep, sed, git log and facts-extract.sh. -->

# Assessment: chunk "r2-numbers"

Base: `main` at `5bbef4b5d`. "The old line" is the entry as `main` holds it. "Round 1's text" is its line in `overnight-2026-12-04/runs/chunks/<chunk>/proposals.apply` (F-315's split in `runs/chunks/sizes/splits/F-315/`). Paths below are under `explorations/coordinator/overnight-2026-12-04/` unless they start at the repository's root or with `ProjectFortress/`, `Specification/` or `explorations/`.

## The dispositions

| Entry | Disposition | Why not keep, in a few words |
|---|---|---|
| F-79 | reorganize | claim 4 goes to F-342 (G1); two line numbers; a count that each landing replaces |
| F-342 | reorganize | takes F-79's claim 4, gives claim 6 to F-67; a line number; round 1's quotient clause too broad |
| F-345 | reword | numbers in its opening; three line numbers; names a skill; a one-time build measured, called a test; round 1's two phrases false |
| F-67 | reorganize | takes F-342's claim 6; status words "open", "still to build" |
| F-140 | reorganize | claims 4, 8 and 11 stand in F-20 already; opening holds two claims; R-527's message restated; a test listed among refusals that runs |
| F-268 | reorganize | takes F-315's claim 6 as a limit, no new row; opening holds a defect; R-1158's message restated |
| F-315 | reorganize | split (the `forbid` clause; a new entry for `test` and `override`); opening holds three claims; a stale line number |
| F-322 | reword | opening holds two claims; a plan sentence; round 1's last sentence false |
| F-332 | reword | lacks one sentence that its `BufferedWriter` claim needs (natives' ruling) |

Counts: keep 0, reword 3, reorganize 6, investigate 0. No entry keeps: each takes or gives a claim, holds a line number, a number in its opening or a restated row, or lacks a sentence that a ruling owes it. All nine go to rewrite.

## F-79 and F-342: numerals' group G1, which lands as one

### Settlements

- **The quotient clause (findings.md; numerals `queue.md` items 1 and 2; `judge/FJ-numerals.md`, "G1").** Settled by reading `ProjectFortress/src/com/sun/fortress/compiler/desugarer/IntegerLiteralFoldingVisitor.java`: `written` writes a constant of kind `INTEGER` as an integer numeral and of kind `QUOTIENT` as `n / d`, but one of kind `RADIX_POINT` as a decimal numeral where the denominator divides a power of ten, else as `p.0 / d`; `kind(a, b)` keeps `RADIX_POINT` when either operand has it. So only a quotient of integer numerals folds to a `QQ`; `0.1 / 3` folds to `1.0 / 30`, an `RR64` by default. Round 1's "since a folded quotient of numerals is a `QQ`" says more than the code; the right words are "since a folded quotient of integer numerals is a `QQ`". F-339 (landed) agrees: "A result is an integer numeral, a decimal or prefix minus on one, `n / d`, `p.0 / d` or a boolean". Round 1's text of F-79 and F-342 otherwise stands (numerals' judge, "The rest of the rewrite holds").
- **The getter example's evidence.** `ProjectFortress/tests/expTest.fss` (`assert(xr^rz,(1/256).asRR64)`) is a team test in walk's folder; F-342's history (2026-11-29, batch 36b's C23) says it "passes compiled against the one library (step 7's list)". That is the compiled observation the entry needs. The writer may say so, since the folder alone reads as walk's.
- **F-79's claim 4 (`Types.INT_LITERAL` and `FLOAT_LITERAL`).** Read in `ProjectFortress/src/com/sun/fortress/compiler/Types.java`: both libraries' branches set `INT_LITERAL` to `NaturalNumeral` and `FLOAT_LITERAL` to `RadixPointNumeral` (the prelude's `fortressBuiltin()` and the one library's `fortressLibrary()`). It moves to F-342 in the same landing, as round 1 wrote it. `tools/orientation/regression/key.md:198` already cites "F-79, F-342" (numerals' `final-repoint.md`, applied), so no line needs a repoint for it.
- **F-79's other claims.** Read in `Library/FortressLibrary.fsi` (`Numeral`, `AnyNaturalNumeral` excluding `AnyRadixPointNumeral`, `NaturalNumeral[\nat n, nat r, nat v\]`, `RadixPointNumeral[\nat n, nat m, nat r, nat v\]`), `Library/FortressLibrary.fss` (`numeralRR64` over `simpleDoubleArith.numeralToDouble`) and `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss` (`numeralRR32`, `RR32`'s two coercions). They hold.
- **F-342's claim 6 to F-67 (plan head, "Givers"; `runs/chunks/sizes/judgement.md`, G3).** Both entries are in this chunk now, so claim 6 leaves F-342 in this landing; nothing is kept for a receiver. `KindEnv.getType` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/staticenv/KindEnv.scala`) serves claim 6 (`KindInt`, and `KindNat` not exact: `sizeValueType`) and claim 7 (`KindNat` exact: `exactValueType`), so it is copied, as the map says.
- **The map's copy of claim 11 (the tests) is too broad for one test.** `compiler_tests/NatValueZZ32Compiled.fss` tests only that a `nat` parameter used as a value is a `ZZ32` (claim 6). It goes with claim 6 to F-67 (round 1's F-67 cites it) and leaves F-342's test list; the other eight tests serve claims that stay.
- **F-342's "It builds ... P-40's size value".** It serves claim 6 alone and goes with it; F-67 already says "It builds P-40". Round 1's "Source of these two:" then names one claim; the writer rewords it.
- **What the map sends to F-342 and round 1 placed elsewhere.** The map merges F-57 into F-342 and sends F-73's claim 5 there. Round 1 kept F-57 reduced and placed F-73's claim 5 in F-366; numerals' judge ruled both and they landed (`judge/FJ-numerals.md`, gate 2 and the F-73 section). Nothing more comes to F-342 in this round but F-79's claim 4.

### Checks that fail

F-79, old line:
- Ownership: claim 4 is the checker's subject: "The compiled checker's `Types.INT_LITERAL` and `FLOAT_LITERAL` name these two types under both libraries (`compiler/Types.java:85-95`), the prelude declaring them too."
- Rule (line numbers): "(`Library/FortressLibrary.fsi:458-466`)", "(`compiler/Types.java:85-95`)".
- Present meaning: a value that each landing replaces: "and the count stage's 0".
- Opening: two claims, the types and their coercions: "..., a sibling of the number types under `Number`, and each number type converts from them by a coercion generic over the four numbers."

F-342, old line:
- Ownership: claim 6 is the sizes' subject: "A `nat` or `int` parameter read as a value is a `ZZ32`;" and "and P-40's size value".
- Rule (line number): "(`tests/expTest.fss:22`)".
- Comprehension: the getter sentence gives no reason, and a reader cannot tell which quotients it covers: "`(1/256).asRR64` is `QQ`'s".

F-342, round 1's text (what the rewrite starts from):
- Scope: "since a folded quotient of numerals is a `QQ`" (settled above: "integer numerals").
- Rule (whose decision): R-980's row ends "Open: whether the default refuses it; the curator's.", and round 1's pointer drops those words: "with no error (R-980, contested)". It should carry them, as "(R-980, contested, the curator's to decide)".

## F-345

### Settlements

- **"no `asFloat` on a numeral type" (findings.md; `judge/FJ-numerals.md`, "F-345, gate 5").** Read in `Specification/basic-lib/numbers.tex`: the conversion into `RR64` is "the getter that each of these types declares", `asRR64`, and "the numeral types declare no `asRR64`"; `asFloat` appears only in the revision box `revival-asfloat`, which records the old text. Right reading: "no `asRR64` on a numeral type". The old line's "no conversion into `RR64` on a numeral type" is also true.
- **"from the folded value's type, such as `QQ` for `1/2`".** Read in `Specification/basic/expressions/literals.tex`, "Literals": "any other static expression of numerals alone is folded first ... and reaches the type only through the type's coercion from the folded constant's default type, as `1/2` through a coercion from `QQ`". Right reading: "from the folded constant's default type", which a radix-point quotient needs (`0.1 / 3` folds to `1.0 / 30`, an `RR64` by default; see G1 above). The old line's "through its coercion from the default's type" is near the source but unclear.
- **The map's point, claim 8 ("the specification's build and its warning count were not run").** Settled from `explorations/compile-ladder/rung-static-numerals-spec/REPORT.md`, "The failing and the passing run": the build ran twice at the rung, "BUILD SUCCESSFUL", `EXIT=0`, and a `grep -c` of `Specification/fortress/fortress.log` for undefined references, multiply defined labels and undefined control sequences printed 0. It is one measurement at the rung, not a gated test. Round 1 says so; the old line says "Test:".
- **The other claims.** Read and true: the Appendix I entries `revival-numerals`, `revival-numeral-numbers` and `revival-string-literals` (`Specification/appendices/changes.tex`, and their boxes in `literals.tex` and `constant.tex`); the fold in `constant.tex`, "Types of Static Expressions"; `advanced-lib/binary.tex` exists.

### Checks that fail

Old line:
- Rule (opening holds numbers): "**The specification states, in the revision form, the static numerals (P-174, P-176) and P-171's string literals.**"
- Rule (line numbers): "(`Specification/basic/expressions/literals.tex:98-302`)", "(`constant.tex:80-126`)", "(`basic-lib/numbers.tex:47-71`)".
- Evidence (kind): a single measurement called a test: "Test: the specification's build (`ant genSource`, `ant tex`), 0 warnings by the skill's grep."
- Rule (names a skill): "by the skill's grep". Round 1's text keeps it ("succeeded with 0 warnings by the skill's grep"); numerals' judge noted it at gate 4 and let it stand only because the entry was held. The rewrite says what the grep counts (above), from the report's section, and names no skill.
- Comprehension: "through its coercion from the default's type" (whose default is not said).

Round 1's text: the two phrases above (scope; "Its ground" in findings.md), and "by the skill's grep".

## F-67 and F-140: held together at round 1

### Settlements

- **The R-406 pointer (findings.md; `judge/FJ-sizes.md`, "F-67, R07's item 5").** P-40 says: "In the rule that no type extends two different instantiations of one generic trait, ... boolean arguments count too once the checker has boolean parameters." and "The checker compares no boolean arguments (R-406)." So R-406's repair is part of a rule that the curator decided. The pointer keeps those few words: "(F-48, R-406, a part of P-40)". The old line's "open" and "still to build" are status words and leave.
- **The check of 2026-11-24 on F-67 ("status words cut ... false today"; `remains.md`, section 6; map section 8, row at `:901`).** The old line on `main` still holds "(R-406, open, a part of P-40 still to build)", so the cut did not reach F-67. Settled by the reading above: "open" and "still to build" go, "a part of P-40" stays.
- **F-342's claim 6 in F-67.** Round 1's F-67 holds it: "A size parameter read as a value is a `ZZ32` (`scala_src/typechecker/staticenv/KindEnv.scala`, `getType`; `compiler_tests/NatValueZZ32Compiled`); one of a numeral coercion's four numbers is not a size, and is a `ZZ` where nothing fixes a type (F-342)". It agrees with `KindEnv.getType` and with P-40 ("a numeral type's four static parameters ... a `ZZ` where nothing fixes a type"). F-140's round-1 pointer "The checker types a size read as a value `ZZ32` (F-67)" then resolves, and both land with G1's cut of claim 6 from F-342.
- **F-140's claims 4, 8 and 11 (plan head, "Receivers"; `remains.md`, sections 1 and 3).** F-20 (landed) holds walk's exact reading with `tests/NatBigSizeWalk`, R-527's factory, and the `ZZ32`-declared return as R-387 (claim 11's row, which the map lacked), with `rung-size-range/REPORT.md` sections 6, 8 and 12. So the tests and report sections went with the part, and claim 11's "no row" is settled: R-387. F-140 points to F-20 for them.
- **F-140's claim 9 against F-129's claim 5 (map section 8, row at `:922`: "R-962 is plain fact in one and contested in the other").** Settled at `main`: F-129 (landed) says "contested (R-962)", F-20 says "is contested (R-962)", and round 1's F-140 says "contested (R-962)". They agree.
- **F-140's claim 10 ("No decision says where such a size is refused").** R-962 holds it ("Open: whether such a read is refused where the class loads, raises `IntegerOverflow`, or is not a `ZZ32`"). Round 1 removes it; the removal holds.
- **The test list.** `compiler_tests/NatRtBigSize.test` compiles, links and runs to `PASS`: it is no refusal. The old line lists it among the refusals; round 1 corrects it ("which compiles and dispatches in-range sizes above 2^31-1").
- **A point for the writer, not a hold: whose R-962 is.** R-962's row does not say whose its question is, and neither did the old F-140, so resort.md's rule does not ask for the words. But review-queue item 461 lists it for the curator and cites F-140, and `judge/FJ-sizes.md` ("For the next pass") asks for it "beside R-962 in F-20 and F-140". If the writer adds "its reading the curator's to decide", the source is item 461; the entry names no queue item.
- **A point for the writer, not a hold: R-307 in round 1's F-67.** "The checker does not infer a `bool`, `dim` or `unit` static argument, a defect, and reports it at the declaration's parameter rather than the call (R-307, `XXXNatBoolChecker`)". The place of the report is R-307's notes ("at the declaration's parameter, not the call, hiding the component's other errors"). By resort.md's row rules the entry keeps the bare verdict, "refused (R-307)". Sizes' judge released the line as written apart from the R-406 pointer, so a cut needs its reason in `proposals.md`.

### Checks that fail

F-67, old line:
- Present meaning (status words): "(R-406, open, a part of P-40 still to build)".
- Rule (restates the row's example): "so `object F extends { Flag[\true\], Flag[\false\] }`, two instantiations of one trait, passes it, and code generation then stops on it". Round 1's general words replace it.

F-67, round 1's text:
- Ownership/rule (whose decision): the pointer drops the few words: "(F-48, R-406)". Release: "(F-48, R-406, a part of P-40)".

F-140, old line:
- Opening: two claims, the refusal and walk's exact reading: "**A size beyond `NN32` or `ZZ32` is refused by the compiled checker when it is a literal or folded from literals, and by walk when it binds one; walk reads a size exactly.**"
- Ownership: claims 4, 8 and 11 are walk's and stand in F-20: "Walk reads and computes a size exactly, with no wrap: ...", "Open under walk: an array of a static size from 2^31 to 2^32-1 ...", "under walk a `ZZ32`-declared return passes such a size on as a `ZZ64`".
- Rule (restates R-527's message): "'Closure/Constructor for makeJavaArrayStore parameter 1 (n:ZZ32) got type ZZ64'".
- Present meaning (status words): "Open under walk:", "Also open".
- Evidence: a run test listed as a refusal: "The refusals are gated by `compiler_tests/XXXNatRangeChecker`, `XXXNatArithRangeChecker` and `NatRtBigSize`".
- Present meaning (plan): "and no decision says where such a size is refused".

## F-268 and F-315: sizes' group G5, which lands as one

### Settlements

- **Is the refusal of `Bottom`, `Self` or an abbreviated type as an `extends` clause's static argument a defect for a new row, or a limit? (findings.md; sizes `queue.md` item 1; `remains.md`, section 3, F-315 (6).)** Settled by reading: **a limit, with no new row; `R-?1` is not filed.**
  - The code: `CodeGen.generateTypeReference` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`) leaves its `SelfType`, `BottomType` and `AbbreviatedType` branches empty, and each falls to `throw new CompilerError("Only handling some static args of generic types in extends clause")`. No team comment states it as a rule. No run shows it.
  - `Bottom` and `Self`: `Specification/basic/types-vals-vars.tex`, "Kinds of Types", says "Object expression types, function types and `BottomType` are not first-class types: they cannot be written in a program"; the specification has no `Self` type (no `\TYP{Self}` in `Specification/`). The specification does not ask for either case, so each is a limit (resort.md, "Defects and ledger rows").
  - The abbreviated type: the specification does admit one there. Its grammar (`Specification/basic/traits.tex`) has `StaticArg ::= ... | Type`, and `TraitType ::= TypeRef | Type [ ArraySize? ] | Type ^ IntExpr | ...`; `basic/expressions/aggregate.tex` says that `Array`k's type "can be abbreviated as `T[n_0, ..., n_{k-1}]`". But no array or matrix type reaches the code generator: `StaticChecker` runs `TypeNormalizer` over the whole component (`ProjectFortress/src/com/sun/fortress/compiler/typechecker/TypeNormalizer.java`: a one- to three-dimensional `ArrayType` becomes `FortressLibrary.Array1` to `Array3`, a two-dimensional `MatrixType` becomes `Matrix`), and `STypesUtil.assertAfterTypeChecking` reports a bug if an `ArrayType` or `MatrixType` (both `OutAfterTypeChecking` in `ProjectFortress/astgen/Fortress.ast`) is left. The only `AbbreviatedType` nodes that can reach the empty branch are `TaggedDimType` and `TaggedUnitType`, a type with a dimension or a unit. Dimensions and units are not built (R-26, whose claim and class, "design limit (specification)", hold this), and the specification says "Dimensions and units are not yet supported" (`Specification/basic/dimensions.tex`). So the abbreviated case that the code refuses is R-26's, not a new defect.
  - What the entry then says: "`Bottom`, `Self` or a type with a dimension or a unit as such a static argument is refused, read in the code (`CodeGen.generateTypeReference`); dimensions and units are not built (R-26)." Round 1's "an abbreviated type ... is refused" says more than the code: a reader takes `RR64[3]` as refused there, where it reaches the code generator as `Array1[\RR64, 0, 3\]`, a trait type, by `generateTraitTypeReference`. Whether such an `extends` clause compiles is not run; one compile would show it, and no decision here needs it.
  - The rest of round 1's split stands, as findings.md says: F-315 keeps its `forbid` clause; a new entry takes the `test` and `override` modifiers; F-315's claim 6 goes to F-268 as a limit. R-26 does not name F-268 or F-315, so no row is rewritten.
- **The checks of 2026-11-24 (line numbers gone or moved; F-268's stale `GETSTATIC` description).** F-315's `CodeGen.java:3462-3465` is stale: `fnDeclCompilableModifiers` stands later in the file, `Modifiers.GetterSetter`, `IO`, `Private`, `Abstract`, `Test` and `Override`. Round 1's new entry names the field alone. F-268's old line holds no line number; its route is `generateAnyTypeReference`, which calls `generateTypeReference` with the name `AnyType.Any` and no static arguments, so the emitted instruction is a `GETSTATIC` of that type's RTTI class's `ONLY` (`Naming.RTTI_SINGLETON`). The class name `fortress/AnyType$Any$RTTIc` is computed (`Naming.stemClassToRTTIclass`), not written in the code, so a `grep` for it finds nothing (the very finding of 2026-11-24). The writer may keep the route and the method, and drop the computed string, which no decision needs.
- **The map's point on F-315's claim 5 (map section 8, row at `:915`: a `test` method compiled once in a probe; F-34's measure not run again).** Settled as stated: round 1's new entry says "A method declared `test` compiled and ran once, in a probe, and no test gates it", and names `compiler_tests/TestModifierCompiled.test`, a top-level function declared `test` (read: it exists, a function `twice` and the component's `run`). F-34's measure is F-34's.
- **R-889.** FIXED (`e0b8983db`); F-268 cites `ExtendsGenericAtTupleOfAny.test` as evidence, not the row. The plan's note is right: R-1158 is the narrower open case.
- **Repoints (plan head, "The judges' lines").** `.claude/skills/fortress-repo/references/sources.md:1007` takes round 1's `repoint.md` and `splits/F-315/repoint.md` lines (its first F-315 to the new entry, its second to F-268), and `:1023`, which cites F-315 for "a refusal at `Bottom`, `Self` or an abbreviated type", cites F-268 too. Both lines are a skill's provenance lists; the repoint is the applier's.
- **For the skill writer (concepts.md, "For the skill writer").** `.claude/skills/fortress-repo/references/compiler.md:84` holds two sentences false by these readings: "An abbreviated type is a short form, such as `RR64[3]` for an array type." (an array type reaches the code generator as `Array1`, so the refused abbreviated type is one with a dimension or a unit, R-26; F-268 when G5 lands) and "With a tuple that holds `Any` there, the code generator crashes (ledger R-889)." (R-889 is fixed; F-268: `Holder[\(Any, ZZ32)\]` compiles and runs; the open crash is a nested tuple or arrow, R-1158).

### Checks that fail

F-268, old line:
- Rule (opening holds a defect): "... but crashes on such an element that is itself a tuple or an arrow.**"
- Rule (restates R-1158's message): "it stops with 'Cannot invoke "com.sun.fortress.nodes.IdOrOp.getApiName()" because "id_or_op" is null' (R-1158)".
- Consistency: F-315 states the limit that F-268's subject owns ("`Bottom`, `Self` or an abbreviated type as that static argument is refused; F-268 gives `Any` inside a tuple or an arrow static argument").

F-268, round 1's text:
- Evidence and rule: "Limits: `Bottom`, `Self` or an abbreviated type as such a static argument is refused, by reading of `CodeGen.generateTypeReference` (R-?1)". No new row (settled above), and "an abbreviated type" says more than the code.

F-315, old line:
- Opening: three claims on two subjects: "**The code generator compiles a trait or object that extends a generic trait at `Any`, a `try` with a `forbid` clause, and a function or a method declared `test`.**"
- Ownership: claim 1 repeats F-268's claim 1, and claim 6 is F-268's subject.
- Rule (line number, stale): "(`CodeGen.java:3462-3465`, `fnDeclCompilableModifiers`, read in the code)".

### Where the map and the rules differ

- The map sends F-315's claim 6 to F-268 as a defect with "no row named", and sizes' round 1 filed `R-?1`. By resort.md's rule (a limit where neither the specification nor the team's design asks for the case) and the reading above, it is a limit in F-268, pointing to R-26 for the dimension and unit case. The writer says so in `proposals.md`.

## F-322

### Settlements

- **Round 1's last sentence (findings.md; natives `queue.md` item 1; `runs/chunks/natives/judgement.md`, F-322).** "After the switch-over the compiled code needs a Java string out of the one library's values, so the compiled path must flatten as walk does; that is neither designed nor probed." Read: `explorations/reviews/string-natives-2026-11-05.md`, item 15, gives only the need ("After the switch-over, the compiled code needs a Java string out of the one library's values"); "must flatten" and "neither designed nor probed" are section 6, option (a), point 6, a consequence of an option that was not taken. `explorations/compile-ladder/rung-string-natives/REPORT.md`, "Decisions" 1 and 2: the library's overload over `String` flattens in Fortress (a `typecase` on `asFlatString`) and calls the native over `FlatString`; walk's loader refuses a helper parameter declared `String`. So walk does not flatten, and F-396 has the compiled path carry the one library's `FlatString` over a payload class today. The sentence is false as written. Keep at most item 15's need with its source; but the entry already says that no binding of the one library declares a helper parameter `String`, so the need changes no decision that the entry does not carry, and the better reading is to cut it. Where the writer keeps it, `proposals.md` names the decision.
- **Claim 3, "So the count and distance stages pass a binding that walk refuses", which the map sends to a new row (map section 8, row at `:954`; `remains.md`, section 3; natives' judgement: "the map's new row for it waits for F-322's next pass").** Settled by reading: **a limit kept in the entry, with no new row.** Neither the specification nor the team's design speaks to a helper's Java parameter types; P-58 asks only that "the compiled checker checks it against the helper's Java signature", which it does, reading a Java `String` as the one library's `String` (`compiler/NamingCzar.java`, `oneLibraryForeignJavaTranslations`). Walk's refusal is the revival's rung's choice (`rung-string-natives/REPORT.md`, "Decisions" 2, "The judge's note stands"), not a decision of the curator and not the team's. And no binding of the one library declares a helper parameter `String` (item 15), so no program meets the difference. No row holds it (`ledger-find` of "helper parameter declared", "String parameter", "walk refuses": only R-877 and unrelated rows; R-846 is a glue-class case). The writer says in `proposals.md` why it departs from the map.
- **Claim 4, "The two readings differ, which bears on the design of the switch-over".** A plan sentence; the map keeps it as a requirement. Round 1 replaced it by item 15's "No binding of the one library declares a helper parameter `String`, so the difference has no site", which states the present instead. That replacement holds (natives' queue item 1: "the rest of the final text is right").

### Checks that fail

Old line:
- Opening: two claims, the checker's reading and its consequence for the stages: "**..., a parameter that walk refuses at load, so the count and distance stages pass a binding that walk refuses.**"
- Present meaning (plan): "The two readings differ, and this bears on the design of the switch-over, where the compiled checker reads the one library's bindings."
- Evidence (pointer): "`reviews/string-natives-2026-11-05.md`" names no item; round 1 adds "item 15".

Round 1's text:
- Scope/evidence: the last sentence, settled above.

## F-332: landed, one sentence owed

### Settlements

- **The sentence that natives' ruling owes (findings.md; `judge/FJ-natives.md`, section 4).** Read: `explorations/compile-ladder/rung-io-writer/REPORT.md`, "Decisions" 8, "`BufferedWriter` buffers nothing of its own ... The glue's buffer was a `java.io.BufferedWriter` over the `Writer`'s own buffered stream; every program I ran prints and writes the same bytes."; `ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/FortressBufferedWriter.java`, its field `writer`, a `java.io.BufferedWriter`; `ProjectFortress/src/com/sun/fortress/nativeHelpers/fileOps.java`, `jbwOpen`, `jbwStdOut` and `jbwStdErr`, each building `new FortressBufferedWriter(name, new BufferedWriter(...))`. So the Java `FortressBufferedWriter` under every writer holds a `java.io.BufferedWriter` that each `fileOps` factory builds, and a buffer of `BufferedWriter`'s own would be a second one over the same bytes. The sentence goes beside "`BufferedWriter` keeps no buffer of its own"; its kind: read in the code and in the report. The decision it changes: whether to give the writers a buffer (natives' scenario 4: no reader of either copy had it).
- The worker's-choice pointer beside it, "(`rung-io-writer/REPORT.md`)", may name its item, "Decisions" 8, which holds both the choice and the new sentence's source.
- The rest of the line on `main` stays (findings.md). Its tests exist (`tests/NativeHelperReaderWalk`, `NativeHelperWriterWalk`, `compiler_tests/NativeHelperFamilyReaderCompiled`, `NativeHelperFamilyWriterCompiled`, `FileOpsRaiseCaughtCompiled`).

### Checks that fail

- Comprehension and scope: "`BufferedWriter` keeps no buffer of its own: each write, `flush` and `close` passes to the stream it wraps, while its api still takes a size, a worker's choice (`rung-io-writer/REPORT.md`)." A reader cannot tell from it that a Java buffer lies under every writer, so the sentence reads as a missing buffer.

## Questions left open

None blocks a rewrite. Two narrow ones, which no decision of this round needs:

- Does an `extends` clause with an array type as a generic trait's static argument, such as `trait T extends Holder[\RR64[3]\]`, compile? By reading it reaches the code generator as `Array1[\RR64, 0, 3\]`; one compile settles it.
- Should R-962's pointers in F-20, F-129 and F-140 say whose its question is (review-queue item 461 lists it for the curator)? F-20 and F-129 are outside the chunk.
