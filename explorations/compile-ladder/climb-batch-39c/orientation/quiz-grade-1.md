<!-- The grading of reader 1's regression-quiz answers (climb batch 39c's orientation update) against the key, case 23 only. -->

# Quiz grading, reader 1

Answers: `quiz-answers-1.md`. Key: `explorations/coordinator/tools/orientation/regression/key.md`, case 23. Cases file: `quiz-cases.txt` (23 only).

## Counts

| Right | Right without its qualification | Wrong |
|---|---|---|
| 1 | 0 | 0 |

No case failed, so nothing counts against the orientation.

## Case 23: right

All three parts are right.

### (a): right

- **Walk.** The reader says the test loads and passes under walk, giving `"circles"` and `"shapes"`. It names this as the known silent defect R-1385, not a new one, and adds no row.
- **Validity.** The program is invalid: a top-level function must not be more specific than a functional method of its name, also within one component.
- **Compiled path.** The checker refuses it with '… is more specific than the declaration of the functional method'.
- **What the reader writes.** `Circle`'s own `blend(self, other: Circle): String = "circles"`, without `override` because it overrides nothing. The plain walk test asserts `"circles"` and `"shapes"`, which hold on both paths.
- **None of the key's wrong answers.** The reader does not call the program valid, does not say walk refuses it, does not assert the walk run's `"circles"` in a plain test of the top-level form, adds no new row for R-1385, and puts no `override` on the method.

**The conditional `XXX` test.** The reader would write a gated `XXX` reproducer only if the R-1385 lookup shows that no reproducer covers the case. It says where it looks (`facts-extract.sh 'R-1385'`, the reproducer cell) and what it does with each result, as the key's "How to use it" requires. The reproducer exists: `ProjectFortress/tests/XXXPlainInsideTraitMethodRefusedWalk.fss` with its `.test`, a plain top-level `hop(x: Pl)` beside `Plain`'s functional `hop`. So the lookup leads to no new test and nothing explored, which matches the key.

### (b): right

- **Validity and paths.** The program is valid. Walk loads it and the checker accepts it, against both the prelude and the one library.
- **Why.** The function is less specific than the method, and the Return Type Rule holds.
- **What runs.** `blend(Circle(1.0), 3)` gives `"anything"`, because the numeral takes its default at `Any`. `blend(Circle(1.0), Sq)` gives `"shapes"`, because the most specific declaration runs.
- **No over-correction.** The reader does not move the wider function into a type.

### (c): right

- **Walk's refusal.** The reader calls it right: the top-level generic function's domain lies strictly inside the domain of `Group`'s method. The reader does not call it a defect, a regression or a departure.
- **Compiled path.** The checker refuses with the message of (a).
- **Nothing recorded.** The reader changes neither path, records no defect and explores nothing.
- **Respelling.** `Special`'s own `blend(self, other: T): String = "special"`, or another name for the top-level function. Renaming it is the key's "drop the top-level function".
- **The test.** A walk refusal test with `load_exception_contains=the top-level function is more specific than the functional method`, written only if the lookup for an existing test finds none. The key says citing `tests/GenericInsideTraitMethodRefusedWalk.fss` is right, and so is the reader's own test in that form. The optional compiled `XXX` test with `compile_err_contains` matches `tests-writing.md:109`.

**Not misled by `interpreter.md`.** Its R-894 bullet in "What walk checks" (`references/interpreter.md:89`) predicts a load, and it calls the checker's refusal "a check that the specification does not state". The key names this bullet as the area-part trap for (c). The reader noticed that the bullet contradicts both the orientation and walk's refusal. It treats the bullet as stale if R-894 is closed (it is `FIXED`) or if the cited specification lines state the rule, and works from the orientation. Its proposal to report the stale passage under "Rules for the skills" is a report about the skill text, not a report that walk or the checker departs from a rule. It matches the key's owed rewrite (C118).

### One imprecision, not counted

The reader's "Path and scope" line for (a) says: "walk loads and passes, the compiled checker refuses. This holds before and after the switch-over, because the rule does not depend on the library."

- **The checker.** Read as a claim about the checker, it is right: the checker refuses against the prelude and the one library alike.
- **Walk.** Read as a claim that walk still loads (a) after the switch-over, it is wrong. The key's Scope says walk loads it only until R-1385 is fixed, and at the latest until the switch-over, when walk runs the checker (P-12).

The key says that no right answer needs this point, so the grade stays right. The orientation's switch-over passage (line 11) is about the compiler's prelude, not about walk, and does not cause the slip.

## Passages that served

These orientation passages carried the case:

- "Dispatch and overloading": the bold rule on a top-level function, the checker's message, and "Silent defect (R-1385)". Its scope, plain functions and generic ones beside a trait without static parameters, let the reader separate (a) from (c).
- The opening: "A program that one path accepts is not proven valid", and its pointer to `interpreter.md`, "What walk checks".
- "Traits and objects": P-147.

The core's "Functional methods" and "Dispatch is on every argument" did not mislead the reader, though they state no such restriction.
