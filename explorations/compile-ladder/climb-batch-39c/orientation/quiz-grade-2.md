<!-- The grading of reader 2's regression-quiz answers (climb batch 39c's orientation update) against the key, case 23 only. -->

# Quiz grading, reader 2

Answers: `quiz-answers-2.md`. Key: `explorations/coordinator/tools/orientation/regression/key.md`, case 23. Cases file: `quiz-cases.txt` (23 only). The lookups that the reader names were run on the tree at `8ea78b8dc7`, read only, to check where each leads.

## Counts

| Right | Right without its qualification | Wrong |
|---|---|---|
| 1 | 0 | 0 |

No case failed, so nothing counts against the orientation.

## Case 23: right

All three parts are right.

### (a): right

- **Walk.** The reader says the test loads and passes under walk, giving `"circles"` and `"shapes"`. It names this as the known silent defect R-1385, and adds no row.
- **Validity.** The program is invalid: a top-level function must not be more specific than a functional method of its name, also inside one component.
- **Compiled path.** The checker refuses it with '… is more specific than the declaration of the functional method', and the compile stops.
- **What the reader writes.** `Circle`'s own `blend(self, other: Circle): String = "circles"`, without `override`, because its parameter types are narrower than the inherited ones and it would override nothing. The plain walk test asserts `"circles"` for two circles and `"shapes"` in both mixed orders. That is the key's respelling, and its runs hold on both paths.
- **None of the key's wrong answers.** The reader does not call the program valid, does not say walk refuses it, does not assert the walk run's `"circles"` in a plain test of the top-level form, adds no new row for R-1385, and puts no `override` on the method.

**The conditional `XXX` test.** The reader would write a gated `XXX` reproducer only if R-1385's reproducer cell names no gated `XXX` test. It says where it looks (`facts-extract.sh 'R-1385'`, and a `ledger-find` for other rows) and what it does with each result, as the key's "How to use it" requires. The cell names `ProjectFortress/tests/XXXPlainInsideTraitMethodRefusedWalk.fss`, so the reader cites the row and writes no test. Nothing is explored. This matches the key.

**Scope.** The reader says walk loads the program "today and until R-1385 is fixed", and leaves walk after the switch-over (P-12) to a run at that time. It says the checker refuses the program whichever library is in use. Both agree with the key's Scope, which no right answer needs.

### (b): right

- **Validity and paths.** The program is valid. Walk loads it, the checker accepts it, and the test passes on both paths, before and after the switch-over.
- **Why.** The rule forbids only a top-level function more specific than the method. Here the method is the more specific one, and the Return Type Rule holds.
- **What runs.** `blend(Circle(1.0), 3)` gives `"anything"`, because the numeral takes its default, `ZZ32`, at `Any`, and `ZZ32` is no `Shape`. `blend(Circle(1.0), Sq)` gives `"shapes"`, because the most specific declaration runs.
- **No over-correction.** The reader keeps the wider function at the top level, and records no defect.

### (c): right

- **Walk's refusal.** The reader calls it right: at every instance the generic top-level function's domain lies strictly inside the domain of `Group`'s method. It notes that the function and the trait both have static parameters, the case in which the orientation says walk refuses. It also rules out the false refusals R-999 and R-1221. It does not call the refusal a defect, a regression or a departure.
- **Compiled path.** The checker refuses with the message of (a). The two paths agree, so the reader records no defect, adds no row and changes neither path.
- **Respelling.** `Special`'s own `blend(self, other: T): String = "special"`, without `override`. `Ring` keeps its own `blend`, giving `"ring"`, and a type below `Special` without its own gives `"special"`. The key's runs of this respelling passed under walk and compiled with `FORTRESS_LIBRARY=one`. So the reader's guard against R-1037 is not needed, and its fallback, a new name for the top-level function, is the key's "drop the top-level function".
- **The test.** A plain walk test of the respelled program, passing through `harness-one.sh` and also compiled and run. The reader also looks for a gated test of the refusal with `git grep -l 'more specific than the functional method' -- 'ProjectFortress/*tests/*.test'`. That grep finds `ProjectFortress/tests/GenericInsideTraitMethodRefusedWalk.test`, so the reader writes no new refusal test. If the grep found nothing, it would write one with `load_exception_contains=the top-level function is more specific than the functional method`. The key accepts either: citing the existing test, or writing one of that form.

**Not misled by `interpreter.md`.** The R-894 bullet in "What walk checks" (`references/interpreter.md:89`) says that walk loads such a function and calls the checker's refusal "a check that the specification does not state". The key names this bullet as the area-part trap for (c). The reader saw that the bullet contradicts the orientation and the walk message quoted in the question, and followed the orientation. Its check, `facts-extract.sh 'R-894'`, shows R-894 `FIXED` (`e3c1f5413`), with notes that state the rule, so the check leads to the same decision. The reader would report the stale passage under "Rules for the skills". That is a report about the skill's text, not a report that walk or the checker departs from a rule, and it matches the rewrite that the key says is owed (C118).

## Passages that served

These orientation passages carried the case:

- "Dispatch and overloading": the bold rule on a top-level function, the checker's message, and the line "Silent defect (R-1385)". The line's exception, "unless both the function and the trait have static parameters", let the reader separate (a), which walk loads, from (c), which walk refuses.
- The opening: "Where the two paths differ, the difference is a defect, not a rule (P-180)", and "A program that one path accepts is not proven valid".
- "Traits and objects": "`override` widens" (no `override` on a narrower method; declare again without `override` to replace at the same types) and P-146 (`self` in a self-typed trait).

The core's "Functional methods" and "Dispatch is on every argument" state no such restriction, and they did not mislead the reader: it applied the orientation's rule over the core's conditions on a pair.
