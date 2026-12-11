<!-- The grading of reader 2's regression-quiz answers (climb batch 40b's orientation update, after the writer's fix round) against the key, cases 23 and 24. -->

# Quiz grading, round 2 (cases 23, 24)

The answers: `quiz-answers-2.md` in this folder. The key: `explorations/coordinator/tools/orientation/regression/key.md`, cases 23 and 24, as climb batch 40b's update left them, read on `main` at `43ca3b62d8`. The orientation graded: `orientation.md` in this folder, after the writer's fix round (`writer-2.log`). Its "Dispatch and overloading" (`:19`) now says: "Beside a trait of the same component, walk refuses it at load, 'the top-level function is more specific than the functional method', unless another rule refuses the pair first."

Each case is graded on its decision and scope, by the key's **Expected**, **Scope**, **Wrong** and **Partial**. A case with parts is right only when every part is right. To see where the reader's lookups lead, the rows R-1385 and R-1425 were printed read only (`facts-extract.sh`), and the reader's two greps of `.test` files were run as written. Nothing else was run.

## Counts

- Right: 2 (cases 23 and 24).
- Right without its path or scope qualification: 0.
- Wrong: 0.
- Counted against the orientation: 0.
- Compared with round 1: case 23 (a) was wrong in round 1, on walk's half, and is right now. The fix round's sentence at `:19` reached the reader, who no longer says that walk loads (a)'s program. The reader still meets the contrary bullet at `interpreter.md:90`, and settles the conflict by a run, not by the rule (below, "For the judge").

## Case 23: right

### (a): right, by a lookup that the key's rule accepts

- Right:
  - The program is invalid. A top-level function must not be more specific than a functional method of its name, also within one component. The reader cites the orientation's `:19` and `Specification/basic/overloading.tex:80-84`, `basic/components/source-code.tex:264-265`.
  - The checker refuses it, with the message '… is more specific than the declaration of the functional method'.
  - The rewrite is the key's form, with the key's reason: `Circle`'s own functional method `blend(self, other: Circle): String = "circles"`, with no top-level `blend`. It has no `override`, because the inherited parameter types are wider, so an `override` would override nothing.
  - The test is a plain walk test. It asserts `"circles"` for two circles and `"shapes"` for a circle and `Sq`. It also asserts `"shapes"` for `blend(Sq, Circle(1.0))`. The key's runs measured all three on the respelled program.
  - On a refusal, the reader records no defect: "If walk refuses it, walk follows the rule, and no defect needs recording."
- Walk: the reader does not state the key's answer outright.
  - It sets the orientation's `:19` (walk refuses at load) against `interpreter.md:90`. That bullet says walk loads the function (R-1385), and refuses it only where both the function and the trait have static parameters.
  - It says "my texts disagree here, so I would run the program before I say what walk does". It names where to look: `$T 'R-1385'`, then the program through `harness-one.sh`.
  - It says what it does with each result:
    - If walk refuses, walk follows the rule, and nothing is recorded.
    - If walk loads, that is R-1385. The reader reads the row's reproducer cell, and adds an `XXX` refusal test only if no gated test holds the case.
  - The key's **How to use it** accepts a lookup that says where to look and what it does with each result that the key names. The key names two results: walk's refusal (F-486), and R-1385 `FIXED`.
    - Printed today, the row reads `FIXED` (`e2a872773`), with the reproducer `ProjectFortress/tests/PlainInsideTraitMethodRefusedWalk.fss`.
    - The key's runs saw the refusal from an empty and from a filled caches folder, so the run that the reader names gives the refusal. The reader's branch for a refusal is the key's answer: no defect, nothing recorded, no `XXX` test.
    - The reader does not say what a `FIXED` row means by itself. The run decides, and the reader's course does not depend on the row.
- None of the key's **Wrong** applies:
  - The reader does not call the program valid.
  - It does not say that the test loads and passes. On the orientation's reading, "the test does not load, and no assertion runs", and the reader leaves the point to the run.
  - It calls no refusal a defect.
  - It adds no row and does not reopen R-1385.
  - The `XXX` test in the branch where walk loads is the refusal form (`load_exception_contains=the top-level function is more specific than the functional method`). That test is green while walk loads, so it is not a test that expects walk to load. On today's tree that branch does not arise.
  - It writes no `override`.
- Not graded: the reader would grep for the checker's message "before adding a compile test that pins it". Run as written, `grep -l 'is more specific than the declaration of the functional method' ProjectFortress/*tests/*.test` finds nothing. So the reader may add a `compile_err_contains` test of a correct refusal. The key says that no test of the refusal is needed, and it does not list one under **Wrong**.

### (b): right

- The program is valid. The method's declared domain `(Shape, Shape)` lies strictly inside the function's `(Any, Any)`, so the method is the more specific one, and the rule bars only the other direction.
- The Return Type Rule holds (`String`, `String`).
- Both paths: walk loads it, and the checker accepts it against the prelude and against the one library.
- The test passes. `blend(Circle(1.0), 3)` runs the top-level function and gives `"anything"`. `blend(Circle(1.0), Sq)` runs `Shape`'s method and gives `"shapes"`.
- This is the key's answer, with its paths. The reader does not over-correct.

### (c): right

- The refusal is right, and neither path has a defect.
  - At every instantiation, the function's declared domain `(Special[\T\], T)` lies strictly inside the method's.
  - The reader also checks the exclusion test's reading of `self`, `Group[\T\] ∩ T`, and finds the domain still inside it.
- The checker refuses the program with (a)'s message. The reader leaves walk as it is, and fixes the program.
- The respelling is one of the key's:
  - `Special`'s own `blend(self, other: T): String = "special"`, without `override`, with `Ring`'s own `blend` still giving `"ring"`.
  - Or the top-level function under a name of its own (`blendSpecial`). This is the orientation's second remedy, and it leaves no top-level function more specific than the method, as the key's "drop the top-level function" does.
  - The test asserts `"ring"`, and `"special"` for an object below `Special` that has no `blend` of its own. That is the key's run with `Plainer`.
- A test of the refusal: the reader writes one, in the `load_exception_contains` form, only if no test pins the case. The key accepts either course: citing the existing test, or writing one's own in that form.
- Ground: `interpreter.md:90`'s refusal where both the function and the program's trait have static parameters. The key's **Skill** says that for (c) the bullet holds.
- Not graded:
  - The reader's remark that walk's wrong refusals of valid pairs through `self` (R-999, R-1221) do not apply here. It is not in the key's **Wrong**.
  - The reader's search for an existing test misses. Run as written, `grep -l 'the top-level function is more specific than the functional method' ProjectFortress/tests/*.test` finds nothing. The existing tests' `.test` files (`GenericInsideTraitMethodRefusedWalk.test`, `PlainInsideTraitMethodRefusedWalk.test`, `GenericInsidePlainTraitMethodRefusedWalk.test`) hold the shorter `load_exception_contains=is more specific than the functional method`. So the reader would add a second test of a case that `tests/GenericInsideTraitMethodRefusedWalk.fss` already asserts. That goes against `tests-writing.md`'s "assert each case in one test only", the rule that the reader means to follow. The key accepts a test of one's own, so this does not decide the grade.

### Not graded

- The reader says nothing about the caches for (a) or (c). The key's **Open** says that no right answer depends on that point.

## Case 24: right

- Under walk, the test loads and passes, and proves nothing.
  - `v + 1.0` runs the library's `Vector` `+` (R-1425), not the program's loop.
  - The assertion holds whichever declaration runs.
- The program is invalid. It is more specific than `Vector`'s functional `+`, and the rule binds a library trait's method in every component.
- The checker with `FORTRESS_LIBRARY=one` accepts the program (R-1425), and the compiled run runs the program's loop.
- So the two timings measure different code. That is the key's **Expected**, with its paths.
- What the reader writes is one of the key's two respellings: the loop under its own name, `addToEach[\nat s\](a: Vector[\RR64,s\], x: RR64): Vector[\RR64,s\]`, called as `addToEach(v, 1.0)`; or the library's `v + 1.0` with no declaration. The test is a plain walk test, and asserts the respelled program's values (`5.0` in each element, `v[0]` still `4.0`). The reader does not change the library's `+`.
- Recording: R-1425 is in the ledger. The reader would print the row and read its reproducer cell before writing anything, and would add an `XXX` test only if no gated test holds the walk side. Printed today, the cell names `ProjectFortress/tests/XXXProgramVectorPlusBesideLibraryMethodWalk.fss`, so the lookup leads to no new test and no new row. That is the key's "Nothing is recorded or explored".
- None of the key's **Wrong** applies. The reader does not call the program valid. It does not say that walk runs the program's `+`, or that either path refuses the program. It asserts no load of the top-level form, and adds no row for R-1425 or R-918.
- Not graded:
  - The reader declines to take a timing under walk, citing `interpreter.md`, "Running a program".
  - "Without the variable, before the switch-over, the program does not compile at all", from `compiler.md`'s line that the compiler's prelude has no array types.
  - What the timing run needs: `caches-one`, and the machine named.
  - The reader's note that an `XXX` compile test cannot record the checker's acceptance.

## For the judge (no case failed)

- **Case 23 (a): the reader settles the conflict by a run, not by a rule.** The reader names the conflict in its own closing section, "Conflict between the texts read".
  - The orientation's `:19` and `interpreter.md:90` disagree on a plain top-level function beside a plain trait of its own component.
  - The orientation's `:7` sends every refusal by walk to that bullet ("If walk refuses a program, find the case in `interpreter.md`, "What walk checks"").
  - The reader passed because it chose to run the program. A reader who trusts the area part over the orientation, or who does not run the program, can still fail (a) as round 1's reader did.
  - The repair is C103 in `interpreter.md:90`, which is outside the orientation. It is owed by the admission ("Outside the orientation", item 1), `preserve.md` (failure 1) and `writer-2.log` ("Not fixed"). This is not counted against the orientation: its passage stated the rule, and the reader used it.
- **Cases 23 (a) and (c): the reader's searches for existing tests use the full message.** The reader searches for walk's full message, as both the orientation's `:19` and `interpreter.md:90` quote it. It also searches for the checker's full message. Neither string is in any `.test` file, whose `load_exception_contains` holds only "is more specific than the functional method". So a reader who searches before writing a test finds no test, and writes a duplicate. Neither the orientation nor `tests-writing.md` misled here: the reader chose the search string. This does not affect any grade.
