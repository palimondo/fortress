<!-- The re-sort's chunk "numerals", night of 2026-12-04: the review-queue items that the judge files. Items 1 and 2 are the held entries, one group held for one clause of F-342; item 3 is the question that proposals.md writes for the applied F-118. -->

# Chunk "numerals": queue

1. **Does F-342 take the re-sort's rewrite?** The final text says "`(1/256).asRR64` is `QQ`'s, since a folded quotient of numerals is a `QQ`". That holds for a quotient of integer numerals only. A quotient with a radix-point operand folds to a decimal numeral or to `p.0 / d`, which defaults to `RR64`: `0.1 / 3` is `1.0 / 30`. A reader of the final text takes `0.1 / 3` as an exact `QQ`. The rest of the rewrite holds, with F-79's claim 4 taken in.
   - Entry: F-342.
   - The default that stands: F-342 as the record holds it, with "`(1/256).asRR64` is `QQ`'s (`tests/expTest.fss:22`)" and no reason given.
   - The other way: the final text in this folder's `proposals.apply`, with the clause bounded to integer numerals, as "since a folded quotient of integer numerals is a `QQ`".
   - Sources: `compile-ladder/rung-literal-fold/REPORT.md`, "What changed and why", the forms of a folded result; `ProjectFortress/src/com/sun/fortress/compiler/desugarer/IntegerLiteralFoldingVisitor.java`, `written`; this folder's `check.md` and `cold-read-2.md`, F-342 and F-339; `judgement.md`, group G1.
   - Needed by: no planned work; the next re-sort run of group G1.

2. **Does F-79 take the re-sort's rewrite?** It is held with F-342 (item 1). Its final text gives its claim 4, that the compiled checker's `Types.INT_LITERAL` and `FLOAT_LITERAL` name the numeral types under both libraries, to F-342. Applied alone, it would drop that claim from FACTS. The final text holds otherwise.
   - Entry: F-79.
   - The default that stands: F-79 as the record holds it, with claim 4 and its line numbers.
   - The other way: the final text in this folder's `proposals.apply`.
   - Sources: `judgement.md`, group G1; `check.md`, F-79.
   - Needed by: no planned work; the next re-sort run of group G1.

3. **Does R-327's compiled reading still hold?** R-327 says that, compiled, `verifyChoose(3037000500+j, 2)` in `library_tests/ChooseTest3.fss` stops with `Not in range for ZZ32: 3037000500`, "not run on this file". The notes predate the checker's static range refusal and the numeral tie rule, under which the call may now resolve at `ZZ64` or be refused statically. One compile of the file settles it.
   - Entry: R-327, and F-118, which the rewrite no longer names in it.
   - The default that stands: R-327's notes as they are, without "(F-118)".
   - The other way: the notes say what a compile of `ChooseTest3.fss` gives today.
   - Sources: R-327; F-342 (the range refusal); F-366 (a numeral at a call); this folder's `proposals.md`, F-118, and `assessment.md`, settlement 15.
   - Needed by: no planned work.
