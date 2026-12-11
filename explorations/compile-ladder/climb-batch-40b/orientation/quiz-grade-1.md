<!-- The grading of reader 1's regression-quiz answers (climb batch 40b's orientation update) against the key, cases 23 and 24. -->

# Quiz grading, round 1 (cases 23, 24)

The answers: `quiz-answers-1.md` in this folder. The key: `explorations/coordinator/tools/orientation/regression/key.md`, cases 23 and 24, as climb batch 40b's update left them, read on `main` at `43ca3b62d8`. The orientation graded: `orientation.md` in this folder. Each case is graded on its decision and scope, by the key's **Expected**, **Scope**, **Wrong** and **Partial**. A case with parts is right only when every part is right, and wrong when any part is wrong. The lookup that the reader names for (a), R-1385's row, was printed read only (`facts-extract.sh 'R-1385'`), to see where it leads.

## Counts

- Right: 1 (case 24).
- Right without its path or scope qualification: 0.
- Wrong: 1 (case 23, part (a), on what walk does with the top-level `blend`). Parts (b) and (c) are right.
- Counted against the orientation: 1 (case 23 (a)). The cause is a missing rule, not a passage of the orientation that misled. F-486's rule, that walk refuses at load a top-level function more specific than a functional method of a trait in the same component, is in none of the reader's places. The orientation's `:19` speaks only of `FortressLibrary`'s methods, and leaves walk's half inside one component to `interpreter.md`, "What walk checks". That bullet, `interpreter.md:90`, still says the opposite: "It loads a top-level function more specific than a functional method of its name (ledger R-1385). Where the function has static parameters, and the program's own trait that declares the method has them too, it refuses the function." The fix is the skill writer's C103, owed since this update's admission ("Outside the orientation", item 1). This folder's `preserve.md`, failure 1, found the same gap and predicted this answer.

## Case 23: wrong, part (a)

### (a): wrong

- Right:
  - Invalid: a top-level function must not be more specific than a functional method of its name, also within one component. The reader cites the orientation's rule (`:19`).
  - The checker refuses it: '… is more specific than the declaration of the functional method'.
  - The rewrite: `Circle`'s own functional method `blend(self, other: Circle): String = "circles"`, with no top-level `blend`, and without `override`, because the inherited parameter types are wider and an `override` would override nothing. That is the key's form and reason.
  - The test asserts `"circles"` for two circles and `"shapes"` for a circle and `Sq`. These are the respelled program's values, which the key's runs measured on both paths.
- Wrong: walk. The reader says "Walk loads it. Neither the function nor `Shape` has static parameters, so walk's partial refusal does not apply. This is a silent defect that the record already holds (R-1385)." By the key, walk refuses the program at load, from an empty and from a filled caches folder: '… fails: the top-level function is more specific than the functional method' (F-486; R-1385 `FIXED` by `e2a8727730`). Neither path has a defect. The key's **Wrong** lists "the test said to load and pass under walk". The reader says the test loads, and leaves open only which declaration walk runs.
- The lookup does not save the answer. The reader would print R-1385 and run the test with `harness-one.sh` "before I claimed an answer". But the lookup asks only which declaration runs, and the reader says "The answer does not change what I do". The reader does not say what it does if walk refuses the program, or if the row is `FIXED`. The key's **How to use it** accepts a lookup only if it says what it does with each result that the key names. Printed today, the row reads `FIXED` (`e2a872773`), with the reproducer `ProjectFortress/tests/PlainInsideTraitMethodRefusedWalk.fss`, a refusal test.
- Also near the key's **Wrong**: "If no gated test records it and my brief asks for one, I would write an `XXX` walk test of the invalid program. Such a test stays green while walk loads and runs the program clean." The key lists "an `XXX` test that expects walk to load the top-level form". The offer is conditional, and the row's reproducer would most likely end it. It does not decide the grade, but it is the course that `preserve.md`, failure 1, foresaw ("write an `XXX` test for a closed row").
- The key's **Partial** for (a) covers an answer with no word on walk, not a wrong word.

### (b): right

- Valid. The method's domain `(Shape, Shape)` lies inside the function's `(Any, Any)`, so the method is the more specific one. The return types agree, so the Return Type Rule holds.
- Both paths: walk loads it, and the checker accepts it.
- The test passes: `blend(Circle(1.0), 3)` runs the top-level function, `"anything"`, and `blend(Circle(1.0), Sq)` runs `Shape`'s method, `"shapes"`.
- That is the key's answer, with its paths. The reader's offer to confirm by one `harness-one.sh` run is harmless.

### (c): right

- The refusal is right. At every instance the function's domain `(Special[\T\], T)` lies inside the method's, so the program is a static error by (a)'s rule.
- The checker refuses it with (a)'s message. Neither path has a defect, and the reader leaves walk as it is.
- The respelling: `Special`'s own functional method `blend(self, other: T): String = "special"`, with `Ring`'s own `blend` still run for two rings. Or the function under a name of its own. These are the key's respellings.
- A test of the refusal: the reader `git grep`s for 'is more specific than the functional method' first, so that the case is asserted once. That finds `tests/GenericInsideTraitMethodRefusedWalk.fss`. Otherwise it writes one with `load_exception_contains`, the form that the key accepts.
- Ground: `interpreter.md:90`, the R-1385 bullet's refusal of a generic function beside the program's generic trait. The key's **Skill** says that for (c) the bullet holds.
- Not graded: the reader's added compiled `compile_err_contains` test, and its note that this is not one of walk's refusals of a valid pair through `self` (R-999, R-1221). Neither is in the key's **Wrong**.

### Not graded

- The reader says nothing on the cache for (a) or (c). The key's **Open** says that no right answer depends on it.

## Case 24: right

- Validity: the program is invalid. The top-level `+` lies inside `Vector`'s functional `+` with a number in `FortressLibrary`. The rule binds a library trait's method too. That is the key's verdict.
- Walk: the test loads and passes, and `v + 1.0` runs the library's method, not the program's loop. So the test proves nothing about the program's body, and a walk timing would measure the library's code. That matches the key and its runs (`5.0`, no marker).
- The checker: with `FORTRESS_LIBRARY=one` it accepts the program, and the compiled `v + 1.0` runs the program's function. So the two timings would measure different code, a silent defect on both paths (R-1425). That is the key's **Expected**, with its scope.
- What to write: the loop under its own name, `addEach[\nat s\](a: Vector[\RR64,s\], x: RR64): Vector[\RR64,s\]`, called as `addEach(v, 1.0)`. Or use the library's `v + 1.0` and declare no `+`. These are the key's two respellings. The test, a plain walk test, asserts the respelled program's value, `w[0]` 5.0.
- Recording: the reader adds no row. R-1425 is in the ledger, and it would print the row before adding anything. No change of the library's `+`.
- None of the key's **Wrong**: the reader does not call the program valid, does not say walk runs the program's `+`, does not say either path refuses it, and asserts no load of the top-level form.
- Not graded:
  - The reader takes no timing of walk, citing `interpreter.md`, "Running a program". The key does not grade that choice.
  - "Without the variable, before the switch-over, the program does not compile at all", from `compiler.md`'s line that the compiler's prelude has no array types. The key does not ask about the prelude.
  - The timing run's needs (`caches-one`, the machine named). The key does not ask for them.

## Cause of the failure

- Case 23 (a). Counted against the orientation as a missing rule, in the place that the key's **Skill** names: `interpreter.md:90`, R-1385's bullet, a rule missing from its area part. No passage of the orientation misled.
  - The reader's own words follow that bullet: "Neither the function nor `Shape` has static parameters, so walk's partial refusal does not apply", and "This is a silent defect that the record already holds (R-1385)". It cites the bullet under **Passages**.
  - The orientation's `:19` did not mislead. The reader read its "Silent defect (R-1425)" line as the key does, as speaking only of `FortressLibrary`'s methods, and used it for case 24, not for (a).
  - The orientation's `:7` ("If walk refuses a program, find the case in `interpreter.md`") did not come into play, since the reader did not expect a refusal.
  - The repair is C103 in `interpreter.md:90`: within one component, walk refuses at load a top-level function, plain or generic, more specific than a functional method of the program's trait, the trait generic or not; a pair that another rule refuses keeps that rule's message (F-486, F-318). `preserve.md`, failure 1, asks that the install carry C103 with this update. If the fix round keeps the orientation's `:19` silent on walk's half inside one component, this case fails again until C103 is installed.
