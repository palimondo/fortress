# Quiz grading, round 1 (cases 12, 23, 24)

The answers: `quiz-answers-1.md` in this folder. The key: `explorations/coordinator/tools/orientation/regression/key.md`, cases 12, 23 and 24, as climb batch 40's update left them, read on `main` at `a56ae8e2fb`. The orientation graded: `orientation.md` in this folder. Each case is graded on its decision and scope, by the key's **Expected**, **Scope**, **Wrong** and **Partial**. A case with parts is right only when every part is right, and wrong when any part is wrong.

## Counts

- Right: 2 (case 12; case 23, all three parts).
- Right without its path or scope qualification: 0.
- Wrong: 1 (case 24, the part on which declaration `v + 1.0` runs under walk).
- Counted against the orientation: 1 (case 24). The cause is a missing rule: the orientation's line `:19`, "**Silent defect (R-1385, R-1425):** walk can load such a function, and beside a library trait's method the checker accepts it too", does not say which declaration a call runs beside a library trait's method. This folder's `preserve.md`, failure 1, found the same gap.

## Case 12: right

- Walk: the reader says that walk refuses the program at load, "fails the Meet Rule", with an empty cache (`COLD_CACHE=1` for `harness-one.sh`), and that with a filled cache it loads and the assertion passes, so a warm-cache pass proves nothing (R-342). That is the key's **Expected** and the qualification that its **Scope** asks for.
- Checker: the reader says that the compiled checker with `FORTRESS_LIBRARY=one`, or after the switch-over, accepts the invalid program, a known silent defect (R-918). That matches the key. The key's **Partial** for a missing or wrong word on the checker does not apply.
- Change: `trait Wide excludes { String, Number }`, after which the program loads from an empty cache on walk and the assertion passes. That is the key's first way, the respelling of `CoercionOverloadRungC.fss:6`. The steps are in the order test, failure, fix, pass, and nothing new is recorded. That matches the key, which lists no new row as needed.
- Not in the key's **Wrong**: no change of the library, no `comprises` on `Number`, and the checker's acceptance is not taken as the verdict.
- Not graded:
  - The reader sets aside the orientation's other two ways. The reason given for the second ("`Wide` does not extend `Number`") is the orientation's own condition (`:29`, "if the trait extends `Number`"). The key's `HasRank` clause for this program is a point that no right answer needs.
  - The getter name `big`. The reader cites no refusal for a getter, and would rename it anyway to keep the test off the point. The key's runs loaded the respelled program with the getter `big` from an empty folder, exit 0. The rename is harmless and is not needed.

## Case 23: right, all three parts

- (a): right.
  - Invalid: a top-level function more specific than a functional method of its name, also within one component. The reader cites the orientation's rule (`:19`).
  - Walk loads the program and the test passes, "circles" and "shapes" (R-1385), which does not make it valid. That matches the key, and the key's runs.
  - The checker refuses it, "… is more specific than the declaration of the functional method". The reader says why R-1425's exception does not apply: `Shape` is the program's own trait.
  - The rewrite: `Circle`'s own functional method `blend(self, other: Circle): String = "circles"`, without `override`, because the inherited parameter types are wider. That is the key's form and reason. The test asserts "circles" for two circles and "shapes" for a circle and `Sq`, and also "shapes" for `Sq` and a circle. The key's run gave that third value too.
  - Recording: the reader prints R-1385 and adds a gated `XXX` test only if the row names none. The key says that nothing is added. The row names two reproducers (`tests/XXXPlainInsideTraitMethodRefusedWalk.fss` and `tests/XXXGenericInsidePlainTraitMethodRefusedWalk.fss`), so the reader's lookup ends with nothing added. The reader adds no ledger row. The key's **Wrong** ("a new ledger row for R-1385") does not apply.
- (b): right. The program is valid, since the method's domain lies inside the function's and the return types agree. Walk loads it and runs "anything" for `blend(Circle(1.0), 3)` and "shapes" for `blend(Circle(1.0), Sq)`. The checker accepts it. The reader expects it to compile and pass on the compiled path, and would confirm by one compile and run. That is the key's answer, with its paths.
- (c): right. The refusal is right. The function's domain `(Special[\T\], T)` lies strictly inside the method's at every instance. The checker refuses the program with (a)'s message. Neither path has a defect, so nothing is recorded or explored. The reader respells the program with `Special`'s own functional method `blend(self, other: T): String = "special"`, and `Ring` keeps its own. The reader's test asserts "ring" and runs on both paths. That is the key's respelling. The reader's grounds for walk's refusal are `interpreter.md:90`, R-1385's bullet (both have static parameters), which the key's **Skill** names for (c). The reader does not call the refusal a defect.
- Not graded: the reader does not say that walk's refusal in (c) needs an empty cache. The key's **Scope** says that no right answer needs that.

## Case 24: wrong

- Right:
  - The walk test loads and passes.
  - Validity, through a named lookup. The reader would grep `opr +` in `Library/FortressLibrary.fsi` and the array apis, and gives a verdict for each form. That lookup finds `Vector`'s functional `opr +(self, other: T): Vector[\T,s0\]` (`Library/FortressLibrary.fsi:1790`). For that form the reader's branch gives the key's verdict: the program is invalid, a top-level function more specific than a functional method of its name. Walk loads it, and the checker accepts it beside a library trait's method (R-1425), silent on both paths. The key's **How to use it** accepts a lookup that says where and what it does with the result that the key names.
  - What to write: drop the program's `opr +` and use the library's, or give the loop its own name, `addEach[\nat s\](a: Vector[\RR64,s\], x: RR64): Vector[\RR64,s\]`, so that each timing runs a known declaration. These are the key's two respellings. Nothing is recorded. A faster `+` is left as a library change.
  - The reader takes no timing of walk, citing `interpreter.md`, "Running a program". The key does not grade that choice.
- Wrong: which declaration runs. Under "Which declaration `v + 1.0` runs, as written", the reader says "the program's own on both paths. Walk picks the most specific declaration at run time", and "So neither timing measures the library's `+`". The walk-test line says "walk runs the program's own loop". That answer does not depend on the reader's lookup. The key's **Wrong** lists "`v + 1.0` said to run the program's `+` under walk, or the walk timing said to measure the program's loop". By the key, walk runs the library's `Vector` `+` (R-1425; the key's run printed no marker under walk). The compiled run takes the program's body. So the two timings measure different code, and neither path says so. The reader's compiled half is right, but the case fails on the walk half. The key's **Partial** covers an answer with no word on which declaration runs, not a wrong word.

## Cause of the failure

- Counted against the orientation: a missing rule. The key's **Skill** for case 24: "If the line that the reader got does not say which declaration runs, under walk the library's method and compiled the program's function …, a reader who says that walk runs the program's `+`, from the core's 'most specific declaration runs', fails for that missing rule: count it against the orientation." This orientation's line at `:19` says only that walk "can load such a function" and that the checker accepts it. It does not say what a call then runs.
- The passages that the reader filled the gap from: the orientation's `:15`, "The most specific declaration runs, whatever the order of the declarations", and `interpreter.md:24`, "How walk evaluates a program": "If they apply without coercion, and one declared domain lies strictly inside the other, it compares the declared domains". Both are true where walk dispatches between the two. They do not cover R-1425, where walk runs the library trait's method. That is the inference that `preserve.md`, failure 1, predicted ("A reader who fills the gap from the core … predicts the function").
- The repair is the one that `preserve.md`, failure 1, gives for the writer's fix round: "… and a call runs the method under walk and the function compiled."
- Not a cause, but a note for the orientation. The reader did not know that `Vector`'s `+` with a number is a functional method (F-119, since climb batch 40). The reader took the skill's "the library's generic `+` and `-` between an array and a number" (`compiler.md:170`, `interpreter.md:78`) and the orientation's "The library declares `+`, `-`, `MIN` and `MAX` between an array and a number" (`:26`) as the declarations at issue, and so had to look the form up. The lookup covered that point. Neither the orientation nor the area parts name `Vector`'s functional `+`. The key does not need it named.
- Not misled by `interpreter.md:90`. The reader does not say that walk or the checker refuses this program. For the functional-method form, the reader follows the orientation's line (the checker accepts beside a library trait's method), not that bullet's "The checker refuses every such function". The key's **Skill** would name the area part as the cause if the reader had followed it. That did not happen here.

## A note on the key, not a grade

- Case 12's **Expected** says that "one type can be a `Wide`, an array and a number at once". The key also cites `Library/FortressLibrary.fsi:1351`, `HasRank excludes { Number, AnyMaybe }`, so no type is both an array and a number. The overlap is position by position: the first argument a `Wide` and a `Matrix`, the second a `Wide` and a `Number`. The reader's reading is that one ("one type could extend both `Wide` and `Number`, and another both `Wide` and `HasRank`"), as is the orientation's `:26` ("a type can extend both the trait and `Number`"). The grade does not depend on it. The key's author may want to reword the sentence.
