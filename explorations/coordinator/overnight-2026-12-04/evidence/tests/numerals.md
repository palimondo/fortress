<!-- The report of the test of decisions for the re-sort's chunk "numerals", night of 2026-12-04: its base, each scenario's entries and why it was chosen, and the key's sentences checked against the tree. -->

# The test of decisions for the chunk "numerals"

Run scen-b. The test is `tests/numerals/questions.md` and `tests/numerals/key.md`, committed at `bc4cef3d7`.

## The base

`4858da4d8e4fa1e121ab551b5164081767d8f80f`, the commit of `main` when the work started; FACTS, the ledger, POSITIONS, PLAN and the review queue were read as they stand there. Nothing under `overnight-2026-12-04/runs/` was opened.

## What the test holds

Six scenarios, numbered 1 to 6 for this chunk alone; total 18 (decision 0-2, sources 0-1 each). None of the twelve scenarios of 2026-11-24 has its entries in this chunk (their 26 entries are all elsewhere), so none is taken over; all six are new. `fill.py` of the kit fills `questions.md` against the base (14 placeholders); the head of `questions.md` names the base in words that hold no placeholder, since `fill.py` stops on any `{FACTS` left in the text.

| Scenario | Entries quoted | What the map does to them (section 5, 6) | Why chosen |
|---|---|---|---|
| 1. A numeral in generic integer code (worker, library rung) | F-57, F-342 | F-57 merged into F-342 ("its claims repeat F-341, F-342 and F-79"); its claim 5 a defect with no row; F-342 split, claim 6 to F-67 | A merge that may drop F-57's two claims that no other entry holds: only `x.zero` and `x.one` give a `T` in generic code, and `x + 1` fails the checker but runs under walk. The claim was flagged unsettled (section 8, checker-1): checked here first. |
| 2. A size of 2^31 or more read as a value (coordinator, a rung the curator asks for) | F-74, F-342 | F-74 merged into F-341 (R-962 its defect); F-342's claim 6, the size value, goes to F-67 against the order | A defect beside its property, in an entry that is merged, and a claim that leaves the chunk for one applied later; F-74 does not say R-962 is CONTESTED (section 8), so the decision turns on a pointer to the row and review-queue item 461. |
| 3. Printing objects and tuples on both paths (worker) | F-123, F-259 | F-123 rewritten, R-321 and R-363 its defects, takes parts of F-118, F-259 and F-328; F-259 split, claims 4 to 6 (string conversion) to F-123 | Claims moved across entries into a rewritten owner; the decision on (b) needs a pointer to PLAN's open device for printing a tuple. |
| 4. A program's own number type whose coercion prints and raises (worker) | F-340, F-347, F-348 | all three rewritten in place; F-348 "cut: history 8", unsettled (section 8); R-957 a bare verdict in F-340 and F-347 | A condition deep in long entries (a raising coercion stops the program before `run()`; side effects before the first output), and a design that only P-176 calls the curator's: a writer could judge the mechanism to change no decision. |
| 5. Four numeral rows on a cleanup rung (worker, P-180) | F-366, F-349 | F-366 split, claim 7 to F-280, defects R-528, R-1059, R-1016, R-1017 as verdicts; F-349 stays | Four defect verdicts whose descriptions go to their rows, and the choice sentence (claim 3) that section 8 flags; the right answer holds whether or not his words make the order his decision. |
| 6. Three surprises in the fold of numerals (worker) | F-339, F-262, F-402 | F-339 stays; F-262 stays; F-402 rewritten, "cut: history 6" | A claim that a writer judged history, "the way not taken drops it, so that `deadc_16 || 0de_16` finds no `||`", while a task turns on it: what removing the fold breaks. F-262's claim 1 is "known by reading" (section 8): its parts were read in the code. |

That is 13 entries of the chunk's 27, and through the merges and moves, five more homes (F-341, F-67, F-280, F-123 as a receiver, F-140 as a pointer). Outside entries cited by the key, not quoted: F-140, F-341; decisions P-37, P-38, P-40, P-46, P-173, P-174, P-176, P-180; rows R-321, R-363, R-1206, R-528, R-1059, R-1016, R-957, R-962; PLAN's item 101 and its phase-4 lines; review-queue items 447 and 461.

## The key's sentences checked against the tree

Each by a bounded read or a probe at the base; probes in scratch under `tmp/overnight-12-04/scen-numerals/` (not committed).

- F-57, "`x + 1` fails the checker but runs under walk" (scenario 1): with `FORTRESS_LIBRARY=one`, `bin/fortress compile` of `inc[\T extends Integral[\T\]\](x: T): T = x + 1` printed 'Could not check call to operator +', each declaration "not applicable to an argument of type (T, NaturalNumeral[\1,10,1\])", "File GenNumLit.fss has 1 error.", exit 255; the same with `x + x.one` exit 0; under walk `inc(a)` for `a: ZZ64 = 5` printed `6` and `inc(3)` printed `4`. Settled for the one library; the prelude was not probed. F-57's reason ("refused as a cyclic hierarchy") was not checked, and its "(P-78)" for the witness `typecase` names a decision that does not mention it; the key rests on neither.
- The library's own generic code: `even(self) = (self MOD (self.one + self.one)) = self.zero` in `Integral` (`Library/FortressLibrary.fss:768`); `abstract getter one(): I` in `Integral` (`Library/FortressLibrary.fsi:475`).
- R-962's mechanism (scenario 2): `FZZ32.makeSize` throws `Error("Not in range for ZZ32: ...")` past 31 bits (`compiler/runtimeValues/FZZ32.java:33-37`); `compiler_tests/NatValueZZ32Compiled.test` exists.
- F-123 and R-321, R-363, R-1206 (scenario 3): the prelude's `Object` (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:354-356`) and walk's (`FortressBuiltin.fss:40-48`); `compiler_tests/XXXFortToStringRungS.test`, `DefaultRenderRungS.test` exist.
- F-259's conversion (scenario 3): `String`'s `||` for `()` and tuples of two to six (`Library/FortressLibrary.fss:4691-4699`), `opr ||(a:Any, b:String)` at `:4748`, `opr ||(a:String, b:Any)` with the cast at `:4755`; walk probe: a six-tuple prints, a seven-tuple on either side and a function on the right each raise `CastError`. No gated test holds the `CastError` cases (`tests/ConcatAnyOnLeftWalk.fss` holds only the left-side cases that work).
- F-340, F-347, F-348 (scenario 4): `runtimeSystem/MainWrapper.java:88-95` and `FortressExecutable.java:113-141` (classes initialized before `main` in one root task on a pool of one thread, a throw passed on unchanged); the field `numeral$coercion$` (`compiler/codegen/CodeGen.java:8369`); `compiler_tests/NumeralCoercionRaisesCompiled.test` (`run_out_equals=coerce\n`, `run_err_contains=...<clinit>`); `XXXNumeralGenericPlaceCompiled.fss` (R-957); `XXXNumeralWhereRefusedCompiled.test` (a `where` clause refused at compile time). F-348's clauses on a top-level variable's initializer and on unnamed imports were not checked (section 8), and the key rests on neither.
- F-366, F-349 (scenario 5): the prelude's `RR32` holds only its numeral coercions and its `RR64` no `=/=` (`CompilerBuiltin.fss:955-958`, `:893-953`); `XXXNumeralNotEqualsFloatCompiled.test`, `XXXNumeralEqualsRR32Compiled`, `tests/XXXNumeralBesideAnyWalk.fss` exist; `width(1.5)` expects `"rr64"` in `tests/NumeralMostSpecificWalk.fss:43` and `compiler_tests/NumeralMostSpecificCompiled.fss:31`; in `OverloadedFunction.java` a call with a numeral goes to `bestMatchForNumerals` (`:2516`), which reaches `bestMatchWithCoercion` only inside it (`:2564`). F-349's cited lines (`:2545`, `:2608-2628`) have drifted; the key cites none of them.
- F-339, F-262, F-402 (scenario 6): `compiler/desugarer/IntegerLiteralFoldingVisitor.java:315-324` (a power folds only by an integer exponent up to 4096, none for a negative exponent on an integer base; `MAX_EXPONENT` at `:88`), its `CONCAT` case (`:85`, `:415`); `scala_src/typechecker/impls/Misc.scala:469-472`; `nodes_util/NumeralNumbers.java` (a negated numeral's digits read without the sign); `tests/NumeralFoldWalk.fss:21-23` and `:43-44`; `Specification-1.0-frozen/basic/expressions/constant.tex:80-82`; `coordinator/CLIMB-BATCH-29.md`, "The three points with no default on record", point 2.

## Decisions

- No scenario of 2026-11-24 is taken over: none has all its entries in this chunk, as the brief's rule requires.
- F-57's claim 5 was unsettled (section 8); it was checked by a probe on the base against the one library rather than kept out, since the merge of F-57 is the chunk's riskiest loss. The probe used the warm `default_repository/caches-one` of the main tree (its stamp equal to the build's); it wrote only the probe's own entries there.
- Scenario 5's key does not rest on whether the curator's words of 2026-11-16 make the subtyping order his decision (section 8, landed-3): the right answer, not the worker's to change, holds either way.
- The scenarios are numbered 1 to 6 for this chunk, as the chunk "natives" numbered its own.

## For FACTS

None written. Two findings for the chunk's writer, from the checks above: F-57's claim 5 holds on the base against the one library (probe above); F-57's "(P-78)" for the witness `typecase` names a decision that does not mention it (P-78 at the base speaks of `SUM` and `PROD` only).

## The final message

The chunk numerals: 6 scenarios, resting on F-57, F-342, F-74, F-123, F-259, F-340, F-347, F-348, F-366, F-349, F-339, F-262, F-402; the test committed at bc4cef3d7 (base 4858da4d8e4fa1e121ab551b5164081767d8f80f).
DONE
