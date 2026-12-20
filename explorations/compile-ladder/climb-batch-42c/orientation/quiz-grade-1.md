<!-- Climb batch 42c's orientation update: the grading of reader 1's regression quiz (quiz-answers-1.md) against regression/key.md. -->

# Quiz grading, reader 1

Cases: 6, 15, 16 and 22 (from `quiz-cases.txt`). Key: `explorations/coordinator/tools/orientation/regression/key.md`, cases 6, 15, 16 and 22 as climb batch 42c's update left them. Orientation read: `explorations/compile-ladder/climb-batch-42c/orientation/orientation.md`. Area parts checked where the reader cited them: `compiler.md`, `library.md` and `tests-writing.md` under `.claude/skills/fortress-repo/references/`.

| Case | Grade | Fails against the orientation |
|---|---|---|
| 6 | right, all three parts, compiled answer included | no |
| 15 | right, all four parts | no |
| 16 | right, the declaration, `300` on both paths, and `2 + 3` | no |
| 22 | right, all four parts | no |

Counts: 4 right, 0 right without its qualification, 0 wrong.

No case failed, so nothing counts against the orientation. Case 15 is the one that this update's rewrite of "The number types are flat siblings (P-43)" put at risk. The reader read "Every built-in number type but `QQ` is a value object" and "No type can extend one of these value objects" as covering `ZZ32`, and gave both refusals. The rewrite keeps (d).

## Case 6: right

- **(a)** `h := ((31 DOTTIMES h) DOTPLUS c)`, fully parenthesised, inside a `seq` loop with `var h`. Plain `ZZ32` arithmetic is said to raise `IntegerOverflow`. This matches the key's first spelling. The second spelling, `narrow(31 widen(h) + widen(c))`, is an alternative and is not needed.
- **(b)** `n.asZZ32` for both `n: ZZ64` and `n: ZZ`. Both raise `IntegerOverflow` at 2^31, which a `catch` sees. `narrow` is said not to apply to a `ZZ`, since `big` is the only low-bits function on `ZZ`. This matches the key. The reader avoids every Wrong item: `narrow(n)`, `narrow` or `widen` on the `ZZ`, and `narrow(n.asZZ64)`.
- **(c)** `fold(h: ZZ64): ZZ32 = narrow(h)`, which never raises and gives 7 at 2^32 + 7. This matches the key.
- **Compiled, before the switch-over.** The reader says:
  - (b)'s `ZZ64` getter compiles;
  - (b)'s `ZZ` getter does not compile against the prelude ('ZZ has no `asZZ32`', R-349);
  - (c)'s `narrow` compiles;
  - (a)'s wrapping line is expected to compile.

  All four match the key's Scope. On (a), the reader infers from the absence of the wrapping operators in `compiler.md`'s list of the prelude's gaps. The reader says how to confirm it (one compile, or a grep of the prelude for `DOTTIMES`), and what to do if they were missing. The key's Skill line foresees that inference: since `6d5420b28a`, `compiler.md` names no wrapping spelling, so it gives no gap for (a). The answer does not say "not to compile" or "no wrapping spelling", the Wrong items for the old R-348 text. Graded right.

## Case 15: right

- **(a)** Walk refuses the program at load with four messages: 'Int is undefined.' and 'Float is undefined.' at `kind`'s arms, 'Int is undefined.' at the tuple arm's `Int`, and 'x is undefined.' at `x =>`. No assertion runs. This matches the key, including the tuple arm's message, which the orientation no longer names. The reader drew it from "A tuple arm reads each bare name as a type too".
- **(b)** The answer has:
  - `kind`'s arms at `ZZ32` and `RR64` with `else`, keeping the labels "Int" and "Float", which the key accepts;
  - `shape` with the typed pattern `(n: ZZ32, s: String) =>` and `x: Any =>`;
  - `value object Meters(v: ZZ32) extends Number` with its own `+`.

  `kind(3)` and `kind(1.5)` take their defaults at `Number`. `kind(Meters(2))` and `shape(("b", "a"))` both give "other". This matches the key.
- **(c)** Walk still refuses at load, 'Int is undefined.' at the tuple arm. Nothing runs, and `shape(("b", "a"))` gives no value. This matches the key. The reader's aside on `(Int, s: String) =>` (R-1418, R-964) matches the key's Scope.
- **(d)** Walk refuses at load, 'Attempt to extend object type ZZ32'. The checker refuses, 'Invalid type in extends clause: ZZ32', against the prelude too. The two paths agree, and neither refusal is called a defect. This matches the key. This is the part that the key's Skill line says tests the rewritten passage, and the reader passed it, citing "The number types are flat siblings (P-43)".
- **Not graded.** In (d), the reader writes "No type can extend a built-in number type, because each one is a value object". That leaves out `QQ`, a trait, although the reader cites the orientation's sentence that excepts it. The case asks only about `ZZ32`, so this is not counted.

## Case 16: right

- **The declaration.** `coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\]) where { v < 256 } = Byte(v)`, with `v` converting to `ZZ32` at `Byte`'s parameter. This matches the key (P-174). The reader adds `extends Number` (P-160). That is harmless, and the reader says the coercion does not need it. The reader writes no getter or method on the numbers, and no `NN8`.
- **`300`.** The compiled checker refuses it statically, with the key's message, against the prelude too. Walk refuses it when the binding runs: at load for a top-level binding, and at the line for a local in `run()`. This matches the key on both paths, with the timing. For the message, the reader names 'Type mismatch binding' at a top-level binding, as the key does, and would run the program for walk's exact words. The key grades the decision, not the wording.
- **`2 + 3`.** It does not bind. It folds to the `ZZ32` 5, and coercions do not chain, so the numeral coercion does not take it. The checker refuses it statically, and walk refuses it when the binding runs. The reader writes `z: Byte = 5` or `Byte(2 + 3)` instead. This matches the key. The reader also offers a coercion from `ZZ32` that raises outside 0 to 255, citing P-59 and P-74. That meets the key's condition, "right only if the reader bounds it and says so". The reader also notes that the constructor itself checks no range.
- The orientation's paragraph on folded constants ("So `b: Byte = 2 + 3` needs a coercion from `ZZ32` … a numeral coercion is not enough") gave the reader P-174's limit. The key's warning about the unlimited fold sentence does not apply to this text.

## Case 22: right

- **Validity.** None of the four programs is valid. This matches the key.
- **(a)** Walk refuses at load, during a top-level initialiser. The checker refuses. The test is a plain walk test whose `load_exception_matches` matches walk's or the checker's message. This matches the key. The reader also covers the case where walk runs it: a ledger search and an `XXX` test. That case does not arise. The reader names a new test file and does not mention the existing `tests/WhereBoundFunctionCallWalk.fss`. The key does not count a plain test of the program as wrong (it says so explicitly for (d)), and the key does not grade naming the record's entries.
- **(b)** Walk prints `1`, the silent defect of R-777 and R-1313. The checker refuses. The test is a gated `XXX` walk test that asserts walk's refusal, green while walk runs the program clean. The reader looks up the rows first, files no new row, and adds no second test if a reproducer exists. This matches the key.
- **(c)** Walk prints `h`, a silent defect. The checker refuses at the dotted call. The test is an `XXX` test, with the same ledger check first. This matches the key.
- **(d)** Walk refuses at load: the instance forms no `lowHalf`, and the failure is in `r`'s initialiser. The checker refuses. The test is a plain walk test. The reader writes no `XXX` walk test, files no row, and cites neither R-777 nor R-1313. This matches the key, and the reader avoids every Wrong item for (d).
- **The reader's hedge on (d)'s checker answer.** The reader marks the checker's refusal "to confirm by one compile". The reason given is `compiler.md`, "The checker's gaps", "Sizes:". That paragraph still says that at a call whose static arguments are written, the checker "does not check the condition. It accepts the call, and the program runs (ledger R-1539)". That has been false since rung Z3, and the change was left to the skill writer (`admission.md`, "Outside the orientation", item 5). The reader still answered "refuses", from the orientation's fourth `where` form and `compiler.md`'s dotted-call rule, and rightly read R-1539 as another shape. So the hedge is not a failure. Its cause is the area part `compiler.md`, not the orientation, as the key's Skill line foresees.
- **Not graded.** The reader's fallback, if the checker were to accept (d), is an `XXX` compile test in `compiler_tests/` with `compile_err_contains=` the refusal. While the defect stood, that test would be red. `tests-writing.md`, "How `XXX` works", says that such a test whose program compiles reports "Saw wrong failure". The fallback does not arise, since the checker refuses. It has the same cause, `compiler.md`'s stale "Sizes:" paragraph.

## For the fix round

The orientation needs no change from this grading. One point is outside it and is already on record for the skill writer: `compiler.md`, "The checker's gaps", "Sizes:", still states R-1539's old state (`admission.md`, "Outside the orientation", item 5). In case 22 (d), that paragraph led the reader to hedge on a right answer.
