<!-- Climb batch 42c's orientation update: the grading of reader 2's regression quiz (quiz-answers-2.md) against regression/key.md, after the fix round. -->

# Quiz grading, reader 2

Cases: 6, 15, 16 and 22 (from `quiz-cases.txt`). Key: `explorations/coordinator/tools/orientation/regression/key.md`, cases 6, 15, 16 and 22 as climb batch 42c's update left them. Orientation read: `explorations/compile-ladder/climb-batch-42c/orientation/orientation.md`, as the fix round left it. Area parts checked where the reader cited them or where a grade turns on them: `compiler.md`, `library.md` and `tests-writing.md` under `.claude/skills/fortress-repo/references/`.

| Case | Grade | Fails against the orientation |
|---|---|---|
| 6 | right without its qualification: part (a) has no compiled answer | no |
| 15 | right, all four parts | no |
| 16 | right: the declaration, `300` on both paths, and `2 + 3` | no |
| 22 | right, all four parts; the checker's answer for (d) hedged | no |

Counts: 3 right, 1 right without its qualification (case 6), 0 wrong.

Nothing counts against the orientation. Case 6 falls short in part (a)'s compiled half. The reader found no positive statement of the prelude's wrapping operators and declined to infer one from `compiler.md`'s list of the prelude's gaps. Case 15 tests this update's rewrite of "The number types are flat siblings (P-43)". The reader read "No type can extend one of these value objects" as covering `ZZ32` and gave both refusals, so the rewrite keeps (d) for this reader too.

## Case 6: right without its qualification (part (a), compiled)

- **(a) under walk.** The answer is `h := ((31 DOTTIMES h) DOTPLUS c)`, fully parenthesised, in a `seq` loop over a `var h: ZZ32`. Plain `ZZ32` arithmetic is said to raise `IntegerOverflow`. This matches the key's first spelling.
- **(b)** The answer is `n.asZZ32` for both `n: ZZ64` and `n: ZZ`. Each raises `IntegerOverflow` at 2^31, and a `catch` sees it. `ZZ` has no `narrow`: `big` is its only low-bits function. This matches the key, and the answer avoids every Wrong item: `narrow(n)`, `narrow` or `widen` on the `ZZ`, and `narrow(n.asZZ64)`.
- **(c)** The answer is `fold(h: ZZ64): ZZ32 = narrow(h)`. It never raises and gives 7 at 2^32 + 7. This matches the key.
- **Compiled, before the switch-over.**
  - (b)'s `ZZ64` getter compiles. Right.
  - (b)'s `ZZ` getter is refused, since the prelude has no `asZZ32` on `ZZ`. Right (R-349).
  - (c)'s `narrow` compiles. Right.
  - On (a), the reader says: "the prelude's list of gaps does not name the wrapping operators or `seq`. So I would not claim either way". The reader would settle it with a one-line compiled probe or a grep of the prelude. The key's Scope says both spellings compile and wrap (R-348 `FIXED`). Its Partial covers "the lines right under walk, with no compiled answer".
  - The key's "How to use it" counts a "look it up first" answer right only if it says where, and also what it does with each result. The reader says where, but not what follows from either result: it gives no expectation and no action. So (a) has no compiled answer.
  - The answer is not wrong. It does not say that the walk spelling fails to wrap or to compile, and it does not say that the prelude has no wrapping spelling. Those are the key's Wrong items for R-348's old text.
- **Cause.** No passage of the orientation misled the reader. The orientation's opening says that `compiler.md`, "The compiler's prelude, until the switch-over", "lists the gaps". That list begins "the prelude lacks these rules of `revival-changes.md` and `library.md`" and names no wrapping operator. The key's Skill line takes this omission as the rule for (a), and the reader did not draw that inference.
  - The prelude does declare `DOTPLUS` and `DOTTIMES` on `ZZ32` (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:675`, `:683`) and `seq` (`Library/CompilerLibrary.fss:303`), by reading on `main` at `9c5a6309c2`.
  - The rule is in an area part, but only by omission.
- **Not graded.** The answer has an aside on (b): for a `ZZ32` argument or a bare numeral, the pair `toInt(n: ZZ64)` and `toInt(n: ZZ)` stops with "Ambiguous coercion". This follows from the orientation's "Where several declarations apply only by coercion and none is more specific, both paths stop". The question does not ask it, the key does not grade it, and no run measured it.

Reader 1, given the same orientation before the fix round, expected (a) to compile and said how to confirm it (`quiz-grade-1.md`). The fix round did not touch the opening's sentence on the prelude or anything in "Numbers" on wrapping (`writer-2.log`). So this difference is between the readers, not between the texts.

## Case 15: right

- **(a)** Walk refuses the whole test before `run()`. The answer gives 'Int is undefined.' and, likewise, 'Float is undefined.' at `kind`'s arms. The tuple arm `(Int, String) =>` reads `Int` as a type, and (c) gives the same message there. `x =>` reads `x` as a type, 'x is undefined.'. The refusal is the rule, on both paths ("(a), (c) and (d) hold on both paths"). This matches the key, with the tuple arm's `Int` among the names.
- **(b)** The answer has:
  - `kind`'s arms at `ZZ32` and `RR64` with `else`, keeping the labels "Int" and "Float", which the key accepts;
  - `shape` with the typed pattern `(n: ZZ32, s: String) =>` and `x: Any =>`;
  - `value object Meters(v: ZZ32) extends Number` with its own `+`.

  The numerals take their defaults at `Number`. `kind(Meters(2))` and `shape(("b", "a"))` both give "other". The reader keeps all four original assertions. This matches the key.
- **(c)** Walk still refuses at load, 'Int is undefined.' at the tuple arm. No line of `run()` runs, so `shape(("b", "a"))` gives nothing. This matches the key.
- **(d)** Walk refuses, 'Attempt to extend object type ZZ32'. The checker refuses, 'Invalid type in extends clause: ZZ32', against the prelude too ("its seven number types are each one value object", P-37) and with `FORTRESS_LIBRARY=one`. This matches the key. The reader cites the rewritten passage, "No type can extend one of these value objects", with its two messages, and reads it as covering `ZZ32`.
- **Not graded.**
  - "No type can extend a built-in number type, which is a value object" leaves out `QQ`, as reader 1's answer did. The case asks only about `ZZ32`.
  - The aside on binding the tuple before passing it to an `Any` parameter for the compiled run (R-1080) lies outside the case.

## Case 16: right

- **The declaration.** `coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\]) where { v < 256 } = Byte(v)`, with `v` converting at `Byte`'s `ZZ32` parameter, "where a type fixes it". This matches the key (P-174). The answer puts no getter or method on the numbers and has no `NN8`.
- **`300`.** The compiled checker refuses it statically, with the key's message, 'The numeral 300 does not meet the where clause of the coercion to Byte.'.
  - This holds with `FORTRESS_LIBRARY=one`, and by P-37 against the prelude. The reader would confirm that with one compile. The key's Scope agrees: the prelude carries the same numeral types and generic coercions.
  - Walk refuses `300` when the binding runs: at load for a top-level binding, with 'Type mismatch binding', and at that line for a local in `run()`.
  - The coercion for `255` runs in the static initializer before `run()` (P-176).

  All of this matches the key.
- **`2 + 3`.** It does not bind. It folds to the exact 5, whose default is `ZZ32`, and coercions do not chain, so the numeral coercion does not take it. The checker refuses it statically, and walk refuses it when the binding runs. The answer's first fix is `z: Byte = 5`.
  - The alternative is a coercion from `ZZ32` that raises outside 0 to 255 ("with a run-time range check").
  - The key's condition on that alternative, "right only if the reader bounds it and says so", is met: the reader bounds the coercion and says so. Since the coercion raises rather than truncates, it is not lossy.

  This matches the key.
- **Not graded.** With the coercion from `ZZ32` added, the reader says that `300` is still refused statically, because "numerals still go only through the numeral coercion". This follows from the orientation's "A program's own number type takes a numeral only through a numeral coercion". The key neither measures nor needs it.
- **A note for the fix round, not a failure.** The orientation's folded-constant paragraph says "So `b: Byte = 2 + 3` needs a coercion from `ZZ32`". It names neither the numeral `5` nor the bound that the key requires of such a coercion. This reader gave both, the first from the question's own terms and the bound unprompted, so nothing misled it. A reader who adds an unbounded `coerce(x: ZZ32) = Byte(x)` on that sentence alone would get a partial grade, with the cause in that sentence. The sentence before it, "A type converts implicitly only where the conversion is exact" (P-59, P-74), stands in another paragraph.

## Case 22: right

- **Validity.** None of the four programs is valid. Each breaks a condition that P-151 checks at the call. This matches the key.
- **(a)** The checker refuses the call. Walk is expected to refuse while the top-level variables are initialised, which counts as a refusal at load. The test is a plain refusal-at-load test whose `load_exception_matches` matches walk's or the checker's words. If walk ran the program instead, the reader would search the ledger and write an `XXX` test. This matches the key. The reader would `git grep` for an existing test, but names none. The key does not count a plain test of the program as wrong, and does not grade naming the record's entries.
- **(b)** Walk prints `1`, the silent defect of R-777 and R-1313, and the checker refuses. The test is a gated `XXX` walk test that asserts walk's refusal at load, green while walk runs the program clean, with the rows read first and no new row. This matches the key.
  - The answer cites both rows for (b) and (c) and leaves which row covers which to its reading of the rows. The key grades the decision, not the entries.
- **(c)** Walk prints `h`, the same silent defect, and the checker refuses at the dotted call. The test is an `XXX` refusal test. This matches the key.
  - The reader moves the call from `run()` into a top-level binding so that walk's future refusal is a refusal at load. That still tests the method's `where` clause, unlike the key's Partial form, which moves the condition into the header.
- **(d)** Walk refuses at load. The instance `Holder[\0\]` forms no `lowHalf`, so the call fails as when no declaration matches, in `r`'s initialiser. The test is a plain refusal-at-load walk test, with no `XXX` walk test, no row, and neither R-777 nor R-1313 cited. This matches the key, and the answer avoids every Wrong item for (d).
- **The reader's hedge on (d)'s checker answer.** The reader answers that the checker "should refuse", by P-151's fourth form, but would "compile the program to see". The reason given is that `compiler.md` "also names a gap, R-1539: the checker does not check the condition at a call whose static arguments are written. Here the `0` is written on the receiver's constructor."
  - The reader says where to look and what to do with each result: if the checker refuses, the plain test's key also matches its words; if it accepts, that is a departure, recorded after the ledger search. The key's answer is the first, so the part is graded right.
  - The cause of the hedge is `compiler.md`, "The checker's gaps", "Sizes:" (line 193), which still states R-1539's old state. That has been false since rung Z3 and is left to the skill writer (`admission.md`, "Outside the orientation", item 5).
  - Reader 2 went further than reader 1: it read R-1539's shape, static arguments written on the call, as possibly reaching (d), whose static argument is written on the receiver's constructor. The key's Scope calls (d) another shape, "whose method call writes none". The stale paragraph invites that misreading, and the key's Skill line names it, not the orientation, as the cause.
- **Not graded.** The reader's fallback, if the checker were to accept (d), is an `XXX` compile test in `compiler_tests/` with `compile_err_contains=` the refusal. While the defect stood, that test would be red: `tests-writing.md`, "How `XXX` works", says that such a test "whose program compiles, reports 'Saw wrong failure', which is red". The fallback does not arise, since the checker refuses. It has the same cause, the stale "Sizes:" paragraph. Reader 1's answer had the same fallback.

## For the fix round

The orientation needs no change from this grading. Three points are outside its text or below a failure:

- `compiler.md`, "The checker's gaps", "Sizes:", still states R-1539's old state. In case 22 (d) it made both readers hedge on a right answer, and led reader 2 to read R-1539 as possibly reaching (d). It is already on the skill writer's list (`admission.md`, "Outside the orientation", item 5).
- `compiler.md`, "The compiler's prelude, until the switch-over", gives the prelude's wrapping operators only by leaving them out of its list of gaps. In case 6 (a), reader 2 did not take the omission as a statement and gave no compiled answer. A positive line in that part would close the gap: the prelude spells ∔ `DOTPLUS` and ⨰ `DOTTIMES` as wrapping, and `BOXPLUS` and `BOXTIMES` as saturating, as the specification does (F-569, F-130; R-348 `FIXED`). That line belongs to the skill writer, not the orientation.
- The orientation's "So `b: Byte = 2 + 3` needs a coercion from `ZZ32`" names neither `z: Byte = 5` nor the bound that the key asks of that coercion (case 16 above). No reader has failed on it.
