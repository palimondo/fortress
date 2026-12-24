<!-- Climb batch 44b's orientation update: the grading of reader 1's regression quiz (quiz-answers-1.md) against regression/key.md. -->

# Quiz grading, reader 1

Cases: 4, 5, 13, 14 and 18 (from `quiz-cases.txt`). Key: `explorations/coordinator/tools/orientation/regression/key.md`, these cases as climb batch 44b's update left them. Orientation read: `orientation.md` in this folder. Where the reader cited another part, or a failure's cause lay in one, I read it under `.claude/skills/fortress-repo/`. I ran nothing. The key's runs, on `486af1b525`, are the evidence.

| Case | Grade | Counts against the orientation |
|---|---|---|
| 4 | right, both parts | no |
| 5 | right, all four lines, with the `ZZ32` answer and the compiled answers | no |
| 13 | right, all five checks; the check kept for (iii) is a judgment, given below | no |
| 14 | **wrong**: part (a), `weight = 0.1`; the rest of (a) and all of (b) are right | no: `SKILL.md:137` misled the reader |
| 18 | right, all four parts, compiled answer included | no |

Counts: 4 right, 0 right without its path or scope qualification, 1 wrong. None counts against the orientation.

This update's two corrections (`admission.md`) both reached the reader: what counts as a value beside a numeral (cases 4 and 18), and `=` between two number types by exact values (case 14, `count = limit`).

## Case 14: wrong, by one condition of part (a)

- **What fails.** For `if (weight == 0.1f)` with `weight: RR32 = 0.1`, the reader says: "When run, both paths answer `false` (R-1628). So I bind the numeral at `RR32` first". The remedy given is `tenth: RR32 = 0.1`, and an `XXX` test if none is gated. The key: `weight = 0.1` is `true` by the rule and when run, on both paths, and needs no detour. The key's **Wrong** lists the claim, the binding, the `XXX` test and R-1628 cited as open.
- **What the key's verdict rests on.** R-1628 is `FIXED` in the gap ledger, by `82a6177fb4`, which is in the base. The gated test `ProjectFortress/tests/NumeralEqualsNumberWalk.fss:20-21` asserts `f1 = 0.1` for `f1: RR32 = 0.1`. The proposed `XXX` test would therefore be red.
- **The cause: `SKILL.md:137`,** the core's "Numbers are siblings, not a tower": "`x = 0.1` must be `true` for `x: RR32 = 0.1`, but both paths answer `false` (R-1628)." The reader cites this sentence for the claim. It has been false since `82a6177fb4`. Its repair is owed as C266 (`../record-landing/owed.md`), and `admission.md`, "Outside the orientation", item 1, gives the new wording.
- **Why it does not count against the orientation.** Rule 1 of "A numeral has no type of its own" gives the right answer: the numeral takes the value's type, "in every call, for operators and functions alike". The orientation names no defect there. The reader derived `true` from that rule and overrode it with the core's sentence.
- **What follows.** No fix of `orientation.md` can settle this. While `SKILL.md:137` stands, a second reader can fail the same way, and the two texts contradict each other. `cold-read.md`, point 16, met the same contradiction and asks for the defect to be put back into the orientation. That would be wrong: the core is the text to repair, together with the installation of this one.
- **What is right in (a).**
  - `count.asRR64 = limit` is chosen to keep Java's rounding, and the reader says that `count = limit` compares the exact values. The key accepts this. Both tables of values are right: `true` and `true` for 3 and 3.0; `false` and `true` for 9007199254740993 and 9007199254740992.0.
  - `count: ZZ32` converts exactly. `count: QQ` behaves as the `ZZ64`.
  - `ratio = 0.5` is `true` by the rule and when run.
- **Part (b): right.** The generic form is rejected because `Number` declares nothing. `near` is declared once for each of the twelve number types, with `0.000000001`. The split between implicit conversion and the getter `asRR64` agrees with `library.md:25`, `NN32` included.

## Case 4: right

- **(a)** "number", "nn32", "rr64", "nn32", "both 64", and `pick` at `ZZ64` by coercion, each with the key's reason.
- **(b)** `10^m` is a `ZZ32`, 10000000. `r / 10^m` is an `RR64`. Both raise `IntegerOverflow` for an `m` of 12. The lines given for 12, `ten: ZZ64 = 10` with `ten^m`, `r / 10.0^m` and `r / p.asRR64`, are the key's. `m SEQV 7` is `true`.
- No answer is called a departure and no detour is given as needed. The reader would still query the ledger first, which is harmless.
- The scope is right, the prelude's refusal of `10^m` included.

## Case 5: right

- **(a)** `elapsed.asRR64 / 1000000000.0`. For a `ZZ32` the unconverted line gives the float. **(b)** `(lo + hi) DIV 2`. **(c)** `(1.0 done) / total`. **(d)** `10.0^(-k)`. The values are the key's.
- The four unported forms are right: the `QQ` 3000000001/1000000000, which stops at an `RR64` binding, then 7/2, 1/4 and `IntegerOverflow`. The reader marks the first as derived, since no passage states it, and would confirm it with one run.
- **Compiled.** All four hold against the one library. Against the prelude, (a) and (c) are refused, and (b) and (d) hold.
- **A slip in the key, not in the answer.** The case's **Scope** says that `10.0^(-k)` compiles against the prelude, and then that a full answer has (d) not hold against the prelude today. The first is right: `CompilerBuiltin.fsi:425` declares `RR64`'s power with a `ZZ32` exponent. I graded by the first.

## Case 13: right

- **(i)** passes, by `SEQV` field by field. **(ii)** fails by the rule and is no defect. The reader keeps the parts compared, or gives `Run` its own `=` with `Equality` or `assert(x = y, msg)` (R-807). **(iv)** passes. **(v)** stops with walk's type error, is no defect, and becomes `≣`. The compiled checker refuses (v).
- **(iii)** fails, and is named as the known row R-923, with no new row. This is the judgment, and another grader could lower the case to partial for it.
  - The key keeps the string compared alone with the rest as a triple, or the tuple nested. The reader keeps `(1, 2, s) = (1, 2, "abc")` in the plain test, which drops the element 3, and puts the full 4-tuple in an `XXX` test that asserts equality, unless the row already names one.
  - I grade it right, because the key's **Partial** asks only for a remedy, and the kept triple is one.
  - The `XXX` test would be a mistake in the tree. R-923 is a design limit on which the specification is silent, and its reproducer is a plain gated test that asserts `false` (`tests/StrictEquivalenceRuleWalk.fss:55`). The reader's two branches do not foresee such a row.
- **A remark on the orientation, not counted.** The `XXX` test comes from its line 58, "Silent defect (R-923)", read with line 9, "write the test as for a row". The rule at line 51 gives `false` for such a 4-tuple, since it declares no `=`, while line 58 calls that `false` a defect. A reader cannot tell which value a test is to assert. The passage is older than this update, which did not change it. "Compare the elements, or nest a pair or triple", the row's workaround, would settle what to write.

## Case 18: right

- **(a)** The binding does not run, since `nSamples` is a `ZZ64`. The repair is `nSamples.asRR64`. Walk stops when the binding runs, and the checker refuses it statically.
- **(b)** The binding works. The check is `assert(n = 3, "n")`, and `assert(n, 3, "n")` is said to pass too, by rule 1. The reader's ground, that a wider declaration is the only one, differs from the key's, one type parameter for both arguments. The answer is the same.
- **(c)** A typed operand `top`, with a `try` that catches `IntegerOverflow`, bound in a statement of its own. `2147483647 + 1` is said to fold. **(d)** Typed operands. `0.1 + 0.2 = 0.3` is said to fold to `true`.
- **Compiled.** The lines of (b) to (d) hold and test the same thing, under both libraries, and the fold runs on both paths. `assert(n, 3, "n")` does not compile against the prelude.
