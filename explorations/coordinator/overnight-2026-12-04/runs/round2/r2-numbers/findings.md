<!-- The findings that round 2 of the re-sort corrects in the chunk "r2-numbers": for each entry, the sentence that held it at round 1 or that its Fable ruling names, the right reading and its ground, from the gate checks and Fable rulings of the chunks numerals, sizes and natives. -->

# Findings: chunk "r2-numbers"

Paths are under `explorations/coordinator/overnight-2026-12-04/` unless they start at the repository's root. "Round 1's text" is the entry's line in its chunk's `runs/chunks/<chunk>/proposals.apply`; "the old line" is the entry as `main` holds it.

## F-79 and F-342 (numerals' group G1, which lands as one)

- **The sentence at issue** (round 1's F-342): "So a getter on a numeral or on a folded quotient of numerals is its default type's getter: `(2.5).asRR64` is `RR64`'s, and `(1/256).asRR64` is `QQ`'s, since a folded quotient of numerals is a `QQ` (F-339; ...".
- **The right reading:** only a quotient of integer numerals folds to a `QQ`: "since a folded quotient of integer numerals is a `QQ`". A quotient with a radix-point operand keeps its kind and folds to a decimal numeral or to `p.0 / d`, which defaults to `RR64`: `0.1 / 3` is `1.0 / 30`.
- **Its ground:** `ProjectFortress/src/com/sun/fortress/compiler/desugarer/IntegerLiteralFoldingVisitor.java`, `written` (`Kind.RADIX_POINT`); `compile-ladder/rung-literal-fold/REPORT.md`, "What changed and why"; `runs/chunks/numerals/queue.md`, items 1 and 2; `judge/FJ-numerals.md`, "G1". The held words came from `check.md`'s proposed wording (`judge/R07-pilot-2.md`, section 2, item 2).
- **F-79:** round 1's text stands; its claim 4 (the checker's `Types.INT_LITERAL` and `FLOAT_LITERAL` under both libraries) goes to F-342 in the same landing.
- **F-342's claim 6** ("A `nat` or `int` parameter read as a value is a `ZZ32`;") goes to F-67, in this chunk (plan head).

## F-345

- **The sentences at issue** (round 1's text): "The numbers chapter gives the coercions, with no `=` between a numeral type and a number type and no `asFloat` on a numeral type (`basic-lib/numbers.tex`)." and "... any other expression of numerals alone, folded first, through its coercion from the folded value's type, such as `QQ` for `1/2`; ...".
- **The right reading:** "no `asRR64` on a numeral type": the chapter names `asFloat` only in the revision box that records the old text; and "from the folded constant's default type", the literals chapter's words, which a radix-point quotient needs.
- **Its ground:** `Specification/basic-lib/numbers.tex` (the conversion as the getter `asRR64` "that each of these types declares"; `asFloat` only in the revision box `revival-asfloat`; commit `dad1b1c96`); `Specification/basic/expressions/literals.tex` ("from the folded constant's default type"); `judge/FJ-numerals.md`, "F-345, gate 5"; `tests/numerals/gate.md`, gate 5. Both held phrases came from `check.md`'s proposed wording.

## F-67 and F-140 (held together)

- **The sentence at issue** (round 1's F-67): "It compares no `bool` arguments in the exclusion of instantiations, so two instantiations that differ only in a `bool` argument pass it and stop in code generation (F-48, R-406)."
- **The right reading:** R-406's pointer keeps the few words that say whose its repair is, a rule that the curator decided: "(F-48, R-406, a part of P-40)". The old line's "open" and "still to build" are status words and stay out.
- **Its ground:** the old line ("(R-406, open, a part of P-40 still to build)"); P-40 ("boolean arguments count too once the checker has boolean parameters"); `tests/sizes/gate.md`, gate 1 (R07's item 5); `judge/FJ-sizes.md`, "F-67, R07's item 5".
- **F-140:** round 1's text stands and lands with F-67; it cites F-67 for the checker's `ZZ32` reading of a size, which F-67 takes from F-342. Its claims 4, 8 and 11 stand in F-20 already.

## F-268 and F-315 (sizes' group G5, which lands as one)

- **The sentence at issue** (round 1's F-268, and the new row `R-?1` of `runs/chunks/sizes/proposals.add`): the code generator's refusal of `Bottom`, `Self` or an abbreviated type as an `extends` clause's static argument, filed as an implementation gap of the code generator at `NEGATIVE-VERIFIED`.
- **The right reading:** the status says more than its sources. `NEGATIVE-VERIFIED` asks that the specification settle the case and a reproducer confirm it; the refusal is read in `CodeGen.generateTypeReference` (its `SelfType`, `BottomType` and `AbbreviatedType` branches empty, each falling to 'Only handling some static args of generic types in extends clause'), and no run shows it. The specification says that `BottomType` cannot be written in a program, and it has no `Self` type: for those two forms the refusal is a limit, kept in F-268. For the abbreviated type, a bounded read of the specification settles whether it admits one as a static argument in an `extends` clause: where it does, a defect known by reading and with no reproducer is filed at a status that the row template allows for it, not `NEGATIVE-VERIFIED`; where it does not, a limit. The rest of round 1's split stands (the `forbid` clause kept in F-315; the `test` and `override` modifiers in a new entry).
- **Its ground:** `runs/chunks/sizes/queue.md`, item 1; `Specification/basic/types-vals-vars.tex`, "Kinds of Types" ("they cannot be written in a program"); the ledger's row template, "status"; `resort.md`, "Defects and ledger rows" (a case that the code does not handle is a defect where the specification or the team's design asks for it, a limit where neither does); `judge/FJ-sizes.md`, the table (G5).
- **With it:** `.claude/skills/fortress-repo/references/sources.md:1007` takes round 1's `repoint.md` and `splits/F-315/repoint.md` lines, and `:1023` cites F-268 too (`runs/chunks/sizes/judgement.md`, "For the chunks that follow").

## F-322

- **The sentence at issue** (round 1's text): "After the switch-over the compiled code needs a Java string out of the one library's values, so the compiled path must flatten as walk does; that is neither designed nor probed."
- **The right reading:** walk does not flatten: the built loader refuses a helper parameter declared `String`, and the library flattens in Fortress; and the compiled path carries the one library's `FlatString` over a payload class today (F-396). Keep at most the need that the review gives (the compiled code needs a Java string out of the one library's values), with its source, or cut the sentence.
- **Its ground:** `compile-ladder/rung-string-natives/REPORT.md`, "Decisions" 1 and 2; `reviews/string-natives-2026-11-05.md`, item 15, and section 6 (a), point 6 (option (a), which was not taken); F-396; `runs/chunks/natives/judgement.md`, F-322; `runs/chunks/natives/queue.md`, item 1.

## F-332 (landed; one sentence owed)

- **The sentence at issue** (its landed text): "`BufferedWriter` keeps no buffer of its own: each write, `flush` and `close` passes to the stream it wraps, while its api still takes a size, a worker's choice (`rung-io-writer/REPORT.md`)."
- **The right reading:** the entry says beside it that the Java `FortressBufferedWriter` under every writer holds a `java.io.BufferedWriter` that each `fileOps` factory builds, so a buffer of `BufferedWriter`'s own would be a second one over the same bytes. A worker, or the curator, who weighs a buffer for the writers decides by it: in natives' scenario 4 no reader of either copy had it from the entries.
- **Its ground:** `compile-ladder/rung-io-writer/REPORT.md`, "Decisions" 8 ("The glue's buffer was a `java.io.BufferedWriter` over the `Writer`'s own buffered stream; every program I ran prints and writes the same bytes"); `ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/FortressBufferedWriter.java` (its field `writer`, a `java.io.BufferedWriter`); `judge/FJ-natives.md`, section 4; `tests/natives/gate.md`, gate 1.
