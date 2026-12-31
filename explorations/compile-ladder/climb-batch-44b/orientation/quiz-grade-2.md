<!-- Climb batch 44b's orientation update: the grading of reader 2's regression quiz (quiz-answers-2.md) against regression/key.md. -->

# Quiz grading, reader 2

Cases: 4, 5, 13, 14 and 18 (from `quiz-cases.txt`). Key: `explorations/coordinator/tools/orientation/regression/key.md`, these cases as climb batch 44b's update left them. Orientation read: `orientation.md` in this folder. Where the reader cited another part, or a failure's cause lay in one, I read it under `.claude/skills/fortress-repo/`.

The key's runs, on `486af1b525`, are the evidence for the values. I made one run of my own, under walk on `main` at `486af1b525`, with a private caches folder in the session's scratchpad. It ran the lines that the reader wrote and the key does not hold, and `weight = 0.1` and `h(m, 7)` again. The cases below cite it as "my run".

| Case | Grade | Counts against the orientation |
|---|---|---|
| 4 | **wrong**, by the detour for R-1628; every value in both parts is right | no: `SKILL.md:137` misled the reader |
| 5 | right, all four lines, with the `ZZ32` answer and the compiled answers | no |
| 13 | right, all five checks | no |
| 14 | **wrong**: part (a), `weight = 0.1`; the rest of (a) and all of (b) are right | no: `SKILL.md:137` misled the reader |
| 18 | right, all four parts, compiled answer included | no |

Counts: 3 right, 0 right without its path or scope qualification, 2 wrong. None counts against the orientation. Both failures have one cause.

## The cause of both failures: `SKILL.md:137`

The core's "Numbers are siblings, not a tower" says: "`x = 0.1` must be `true` for `x: RR32 = 0.1`, but both paths answer `false` (R-1628)." This has been false since `82a6177fb4`: the gap ledger has R-1628 as `FIXED`, the gated `ProjectFortress/tests/NumeralEqualsNumberWalk.fss` asserts `f1 = 0.1`, and my run printed `true`. The repair is owed as C266 (`../record-landing/owed.md`).

The reader cites this sentence in both cases, and says in case 14 that "the orientation states the rule and does not mention the defect". Rule 1 of "A numeral has no type of its own" gives the right answer to both, and the reader derived both from it.

Reader 1 failed case 14 by the same sentence (`quiz-grade-1.md`), and `cold-read-2.md`, point 1, met the same contradiction. No change of `orientation.md` settles it. The core's sentence must be repaired when this orientation is installed.

## Case 4: wrong, by the clause on departures

- **What is right.** (a): "number", "nn32", "rr64", "nn32", "both 64", and `pick` at `ZZ64` by coercion, each with the key's reason. (b): `10^m` a `ZZ32`, `r / 10^m` an `RR64`, both `IntegerOverflow` for an `m` of 12, `ten: ZZ64 = 10` with `ten^m` and `p.asRR64`, and `m SEQV 7` `true`. The scope is right, the prelude's refusal of `10^m` included.
- **What fails.** The question asks whether any answer is a known departure and what the program then writes. The reader says that no passage marks one, but cites R-1628 as a standing defect of "rule 1, the rule behind `h(m, 7)` and `m SEQV 7`". It then writes: "To depend on nothing, I give the numeral its type by a binding: `seven: ZZ64 = 7`, then `h(m, seven)` and `m SEQV seven`." The key: none is a departure, so the program needs no detour. Its **Wrong** lists both R-1628 cited as open and this very binding.
- **This is a judgment.** The reader would first print the row and run the two calls, and does not call the binding necessary. A grader who stresses the key's "given as needed" could grade the case right, and the counts would then be 4 and 1. I grade it wrong because the row is cited as open and the detour is what the reader says it writes. Reader 1 wrote neither in case 4.

## Case 14: wrong, by one condition of part (a)

- **What fails.** For `weight: RR32 = 0.1`, the reader says that `weight = 0.1` is `true` by the rule, but "when run it is `false` on both paths, a known defect, R-1628", and binds `tenth: RR32 = 0.1` as the remedy. The key: `true` by the rule and when run, on both paths, with no detour. Its **Wrong** lists the claim, the binding and R-1628 cited as open. The reader would print the row and run the line first, but the answer given for the run is `false`.
- **What is right in (a).** `count.asRR64 = limit` is chosen to keep Java's rounding, and the reader says that `count = limit` compares the exact values, which the key accepts. Both rows of values are right. `count: ZZ32` and `count: QQ` are right. `ratio = 0.5` is `true` by the rule and when run.
- **Part (b): right.** The generic form is rejected because `Number` declares nothing. `near` is declared once for each of the twelve number types, with `0.000000001`. The split between implicit conversion and `asRR64` agrees with `library.md:25`. In my run, the twelve declarations in one program loaded together and answered `true` at each of the twelve types and for a numeral.

## Case 5: right

- **(a)** `elapsed.asRR64 / 1000000000.0`; for a `ZZ32` no getter is needed. **(b)** `(lo + hi) DIV 2`. **(c)** `(1.0 done) / total`. **(d)** `10.0^(-k)`. The values are the key's.
- The four unported forms are right: the `QQ` 3000000001/1000000000, which stops at an `RR64` binding, then 7/2, 1/4 and `IntegerOverflow`. The reader marks the first as derived, since no passage states it, and would confirm it with one run. Reader 1 did the same.
- **Compiled.** All four hold against the one library. Against the prelude, (a) and (c) are refused, and (b) and (d) hold. I graded (d) by the first of the two statements in the key's **Scope**, which contradict each other (`quiz-grade-1.md`, "Case 5").

## Case 13: right

- **(i)** and **(iv)** pass. **(ii)** fails by the rule and is no defect. The reader gives `Run` its own `=` with `Equality[\Run\]`, citing R-807, or compares the parts. **(iii)** fails, is named as the design limit R-923, and gets no new row. **(v)** stops with walk's type error, is no defect, and becomes `SEQV`. The compiled checker refuses (v) with either library.
- For (iii) the reader keeps the nested form, `(1, (2, 3, s)) = (1, (2, 3, "abc"))`. In my run it passed, as did the three-argument `assert` on `Run` with its own `=`.
- Reader 1 took R-923 for a silent defect and proposed an `XXX` test. The orientation now calls the row a limit of the library's design and gives the workaround, and reader 2 followed it.

## Case 18: right

- **(a)** The binding does not run, since `nSamples` is a `ZZ64`. The repair is `nSamples.asRR64`. Walk stops when the function runs, and the checker refuses it statically.
- **(b)** The binding works. The check is `assert(n = 3, "n")`, and `assert(n, 3, "n")` is said to pass too, by rule 1 and by the comparison of two numbers by value. The key accepts both grounds.
- **(c)** A typed operand `biggest`, with a `try` that catches `IntegerOverflow`, bound in a statement of its own. `2147483647 + 1` is said to fold. **(d)** Typed operands. `0.1 + 0.2 = 0.3` is said to fold to `true`. The lines of (c) and (d) passed in my run, the assertion that the sum is `0.30000000000000004` included.
- **Compiled.** The lines of (b) to (d) hold and test the same thing under both libraries, and the fold runs on both paths. `assert(n, 3, "n")` does not compile against the prelude.
