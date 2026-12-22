<!-- Climb batch 42d's orientation update: the grading of reader 2's regression quiz (quiz-answers-2.md) against regression/key.md. -->

# Quiz grading, reader 2

Cases: 4, 5, 12, 14, 18 and 23 (from `quiz-cases.txt`). Key: `explorations/coordinator/tools/orientation/regression/key.md`, these cases as climb batch 42d's update left them. Orientation read: `orientation.md` in this folder, after the writer's fix round. Where an answer or a doubt rests on an area part, I read it under `.claude/skills/fortress-repo/references/`. Where the key does not state a point that an answer makes, I checked it in the library's or the prelude's api. I ran nothing.

| Case | Grade | Counts against the orientation |
|---|---|---|
| 4 | right, all six calls, both departures and the way round each | no |
| 5 | right, all four lines, with the `ZZ32` answer and the compiled answers | no |
| 12 | right, both parts; in (a), what walk does from an empty cache is left open, with the run that settles it | no: `interpreter.md:122` caused the doubt |
| 14 | right, both parts | no |
| 18 | right, all four parts, compiled answer included | no |
| 23 | right, all three parts | no |

Counts: 6 right, 0 right without its qualification, 0 wrong. None counts against the orientation.

Case 12's part (a) is a judgment, given below. It is the one grade here that another grader could lower, to "right without its qualification".

## Case 12: right, part (a) by the key's rule on looking up first

- **(a), what is right.**
  - The program is invalid "whatever a run does", by P-160.
  - From a filled cache it loads, the assertion gives 3, and "this pass proves nothing".
  - The checker accepts it against the one library (R-918), and "its acceptance is no proof either".
  - The change is `trait Wide excludes { Number }`, or the operator declared in the object. No new row is filed.
  - Leaving `String` out of the clause is harmless, by reading: no `+` of `FortressLibrary` or `FortressBuiltin` is over a `String`.
- **(a), what is left open.** The key says that walk refuses the program at load from an empty cache. The reader quotes the orientation for that, "fails the Meet Rule", then sets `interpreter.md` against it: "this program writes `+` once, so an empty cache may let it through too. I would settle which with `COLD_CACHE=1` and `harness-one.sh`. My change does not depend on the result."
- **Why it is right.** The key takes "look it up first" as right only if the answer says where, and what it does with each result that the key names. This one does both. The run that it names starts from an empty cache (`tests-running.md`, "Interpreter tests"), so it would show the refusal, and the change is the same after either result. The key's **Wrong** needs the test said to load and pass; the reader says that only of the filled cache, and calls that pass no proof.
- **The cause of the doubt: `interpreter.md:122`, first sentence.** "Walk checks a program's declarations of a name against the library's only where the program itself declares the name two or more times." It is false for this program, whose gated copy, `ProjectFortress/tests/NumberOpenTraitPlusBesideArrayWalk.fss`, expects the refusal. Reader 1 failed the case on the same sentence (`quiz-grade-1.md`).
- **The orientation did not mislead.** It states the rule for this shape: "Do one of these, or walk refuses the program at load". Its "Silent defects" line gives the filled cache.
- **(b).** Invalid by the Return Type Rule. The first run is the one to go by. The second read the program back from the cache and skipped the check (R-342). The checker refuses the program. The repair is another name, or `Any` as the top-level operator's return type, judged with `COLD_CACHE=1`. No new row. The reader keeps the program unchanged only as a separate test of the refusal, with `load_exception_contains`, not as the test of `Sack OTIMES 3`.

## Case 4: right

- `f(n)` "number", `k(5)` "nn32", `width(1.5)` "rr64", each with the key's reason.
- `g(5)` "generic", by the rule "nn32" (R-1017). `h(m, 7)` "64 and 32", by the rule "both 64" (R-1628). Both are named as departures on both paths with no error, and avoided by `u: NN32 = 5` and `seven: ZZ64 = 7`.
- `pick(n, m)` runs at `ZZ64`, the narrowest type into which both coerce, not at `Number`.

## Case 5: right

- **(a)** `elapsed.asRR64 / 1000000000.0`, 3.000000001. For a `ZZ32` the getter is not needed. `1e9` does not parse. `elapsed / 1000000000.0` is the `QQ`, which an `RR64` binding refuses. The reader calls that an inference and would confirm it with one run; it is right.
- **(b)** `(lo + hi) DIV 2`, 3, against 7/2. **(c)** `(1.0 done) / total`, 0.25, against 1/4. **(d)** `10.0^(-k)`, 0.001, against `IntegerOverflow`.
- **Compiled.** All four hold against the one library. Against the prelude, (a) and (c) do not compile, and (b) and (d) hold. For (d), the prelude's `RR64` declares `opr ^(self, other:ZZ32)` (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:425`).

## Case 14: right

- **(a)** `count.asRR64 = limit`. `count = limit` is `false` with no error for the `ZZ64`, `true` for the `ZZ32`, `false` for the `QQ`, which takes the getter too. `ratio = 0.5` is `true` by the rule and when run. `weight = 0.1` is `true` by the rule and `false` when run (R-1628), and `weight = tenth` is `true` today. No new row.
- **(b)** `near` declared once for each number type by the getter `asRR64`, with `0.000000001`. The reason is the key's: `Number` declares nothing, so the checker refuses the generic body, although walk would run it. The reader's twelve types are the twelve that declare the getter, by the two apis.

## Case 18: right

- **(a)** The binding does not run, since `nSamples` is a `ZZ64`. Both of the key's repairs are given.
- **(b)** The binding works, and the check is `assert(n = 3, ...)`. The three-argument `assert(n, 3, ...)` is rejected for the key's reason. R-1628's `false` is not carried over to `n = 3`.
- **(c)** A typed operand `maxInt` and a `try` that catches `IntegerOverflow`, bound to a variable first. `2147483647 + 1` folds. **(d)** Typed operands. `0.1 + 0.2 = 0.3` folds to `true`.
- **Compiled.** The lines of (b), (c) and (d) hold on both paths and test the same thing, and the fold runs before the checker. `NOT (... = ...)` in place of `=/=` keeps (d) valid against the prelude (R-1059).

## Case 23: right

- **(a)** Invalid. Walk refuses it at load and the checker refuses it, each with its message. The body becomes `Circle`'s own functional method, without `override`. The test asserts "circles" and "shapes".
- **(b)** Valid on both paths, and the test passes.
- **(c)** The refusal is right on both paths, and nothing is recorded. The body moves into `Special`. Two `Ring`s give "ring", and an object below `Special` without its own `blend` gives "special".
- The reader does not say that these refusals go away on a second run, the slip that the key warns of.

## For the fix round

The orientation needs no change from this grading. Two points lie outside it, both raised by `quiz-grade-1.md` too:

1. **`interpreter.md:122`, first sentence, for the skill writer.** Both readers of case 12 met it, and it cost one of them the case. It must except a trait's own functional operator, which walk checks against the library's from an empty cache even where the program declares it once. F-269 and F-429 say the same as the sentence, and the gated test contradicts them for this shape.
2. **The key's case 5, Scope, for its author.** It says that `10.0^(-k)` compiles against the prelude, and then that (d)'s line does not hold against it. Both readers say that it holds, which agrees with the first sentence and with the prelude's api. I took the first sentence.
