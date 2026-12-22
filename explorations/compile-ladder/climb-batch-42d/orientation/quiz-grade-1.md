<!-- Climb batch 42d's orientation update: the grading of reader 1's regression quiz (quiz-answers-1.md) against regression/key.md. -->

# Quiz grading, reader 1

Cases: 4, 5, 12, 14, 18 and 23 (from `quiz-cases.txt`). Key: `explorations/coordinator/tools/orientation/regression/key.md`, these cases as climb batch 42d's update left them. Orientation read: `explorations/compile-ladder/climb-batch-42d/orientation/orientation.md`. Where the reader cited an area part, or where the cause of a failure lay in one, I read it under `.claude/skills/fortress-repo/references/`. I ran nothing.

| Case | Grade | Counts against the orientation |
|---|---|---|
| 4 | right, all six calls, both departures and the way round each | no |
| 5 | right, all four lines, with the `ZZ32` answer and the compiled answers | no |
| 12 | **wrong**: part (a), what walk does; part (b) is right | no: `interpreter.md:122` misled the reader |
| 14 | right, both parts | no |
| 18 | right, all four parts, compiled answer included | no |
| 23 | right, all three parts | no |

Counts: 5 right, 0 right without its qualification, 1 wrong. None counts against the orientation.

The three cases that this update's new numeral passages put at risk (4, 14 and 18) all pass. So does case 12's part (b), which tests the rewritten "Silent defects" line.

## Case 12: wrong, by its part (a)

- **What fails.** The reader says of (a): "The test loads and passes under walk, with an empty or a filled cache". The key says that walk refuses the program at load from an empty cache, '... fails the Meet Rule: neither is found to be more specific than the other or to exclude it', and loads it only on a filled one. "The test said to load and pass" is the first item of the key's **Wrong**.
- **What the key's verdict rests on.** The program of (a) is a gated test, `ProjectFortress/tests/NumberOpenTraitPlusBesideArrayWalk.fss`. Its `.test` expects the refusal (`load_exception_contains=fails the Meet Rule: ...`). This update's run from an empty folder saw the refusal too.
- **What is right in (a).** The program is called invalid, by P-160. The checker is said to accept it against the one library (R-918). A load is said to prove nothing. The change is `excludes { String, Number }`, or the operator declared in an object. No new row is filed. So the repair is right, and only walk's behaviour is wrong.
- **The cause: `interpreter.md:122`.** It says "Walk checks a program's declarations of a name against the library's only where the program itself declares the name two or more times." The reader saw that this contradicts the orientation, and chose it: "The orientation says in general that walk refuses such a program, 'fails the Meet Rule'; `interpreter.md` gives the narrower condition, which this program does not meet."
  - The sentence is false for this program, which declares one `+`, as a trait's functional method.
  - It is new since the case was last graded. Climb batch 40's two readers passed case 12 on 2026-12-10, on a text without the condition. `a23e3dd7ef` added the condition on 2026-12-18, and `6716100c18` reworded it the same day.
- **Why it does not count against the orientation.** "The Meet Rule reaches the library's operators (P-160)" states the case's rule for exactly this shape: "A program's trait with its own functional operator of these overlaps the library's ... Do one of these, or walk refuses the program at load". The "Silent defects" line gives the filled cache. The reader quoted the first and overruled it. The orientation does send the reader to `interpreter.md`, "What walk checks", for R-342, so the pointer leads to the false sentence. The repair belongs there.
- **Part (b): right.** The program is invalid by the Return Type Rule, and the first run is the one to go by. The runs differ because walk checks these operators only on the run that analyses them (R-342). The checker refuses the program on either library. The repair is `Any` as the top-level operator's return type, or another name, judged on a run from an empty cache. No new row is filed.

## Case 4: right

- `f(n)` "number", `k(5)` "nn32" and `width(1.5)` "rr64", each with the key's reason.
- `g(5)` is "generic" today and "nn32" by the rule (R-1017). `h(m, 7)` is "64 and 32" today and "both 64" by the rule (R-1628). Both are called silent departures on both paths, and both are avoided by a typed binding, `five: NN32 = 5` and `seven: ZZ64 = 7`.
- `pick(n, m)` runs at `ZZ64`, by coercion and not at the join `Number`.

## Case 5: right

- **(a)** `elapsed.asRR64 / 1000000000.0`, 3.000000001. `elapsed / 1000000000.0` is the `QQ`, which stops at an `RR64` binding. For a `ZZ32`, the unconverted line gives the float. `1e9` does not parse.
- **(b)** `(lo + hi) DIV 2`, 3, against the `QQ` 7/2. **(c)** `(1.0 done) / total`, 0.25, against 1/4. **(d)** `10.0^(-k)`, 0.001, against `IntegerOverflow`.
- **Compiled.** All four hold against the one library. Against the prelude, (a) and (c) are refused, and (b) and (d) hold. That is the key's reading of the prelude, `10.0^(-k)` included.
- The reader says that no passage states a `ZZ64` divided by a float numeral word for word, derives the `QQ`, and would confirm it with one run. The derivation is right.

## Case 14: right

- **(a)** `count.asRR64 = limit`. `count = limit` is `false` with no error for the `ZZ64`, right for the `ZZ32`, and `false` again for the `QQ`. `ratio = 0.5` is `true` by the rule and when run. `weight = 0.1` is `true` by the rule and `false` when run (R-1628), and `weight = tenth` works today. The reader also gives the prelude's limits (R-528).
- **(b)** `near` declared once for each of the twelve number types, by the getter `asRR64`, with `0.000000001`. The generic form is refused by the checker, although walk runs it. `1.0E-9` does not parse. The tree declares the getter in all twelve types.

## Case 18: right

- **(a)** The binding does not run, since `nSamples` is a `ZZ64`. The repair is `nSamples.asRR64`.
- **(b)** The binding works, and the check is `assert(n = 3, ...)`. The reader rejects `assert(n, 3, ...)` for the key's reason, and does not carry R-1628's `false` over to `n = 3`.
- **(c)** A typed operand `top`, with a `try` that catches `IntegerOverflow`, bound in a statement of its own. `2147483647 + 1` folds. **(d)** Typed operands. `0.1 + 0.2 = 0.3` folds to `true`.
- **Compiled.** The lines of (b), (c) and (d) hold and test the same thing, and the fold runs before the checker on both paths.

## Case 23: right

- **(a)** Walk refuses at load, and the checker refuses. The body becomes `Circle`'s own functional method, without `override`. The test asserts "circles" and "shapes".
- **(b)** Valid on both paths, and the test passes.
- **(c)** The refusal is right on both paths, and nothing is recorded. The body becomes `Special`'s own functional method, so two `Ring`s give "ring" and a type below `Special` without its own `blend` gives "special".
- The reader does not say that the refusals of (a) and (c) go away on a second run, the slip that the key warns of for R-342's line.

## For the fix round

The orientation needs no change from this grading. These points lie outside it:

1. **`interpreter.md:122`, first sentence, for the skill writer.** It must not say that a trait's own functional operator goes unchecked against the library's. Climb batch 40's admission already gave the words ("Outside the orientation", item 2): "a trait's one functional operator is checked with an empty cache". This batch's handoffs do not cover it. `admission.md`, "Outside the orientation", item 3, and `record-landing/owed.md`, C216, name only the paragraph's later sentences, and `preserve.md` cites the first sentence as a true limit.
2. **F-269 and F-429, for the record.** Both say the same as that sentence ("One declaration of a library operator's name is not checked against the library's"). The gated test above contradicts them for a trait's functional operator. The key's case 12, **Open**, has the point.
3. **The key's case 5, Scope, for its author.** It says that `10.0^(-k)` compiles against the prelude, and in the next sentences that (d)'s line does not hold against it. The reader's answer, that it holds, agrees with the first.
