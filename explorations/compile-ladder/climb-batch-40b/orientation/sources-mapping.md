<!-- The orientation workflow's sources mapping, update mode, for climb batch 40b's landing: each passage of the orientation that changed, its old words, its new words, and the entries and evidence behind the change. -->

# Sources mapping: climb batch 40b

The base is the skill's `references/revival-changes.md` at `43ca3b62d8` (20,494 bytes, 124 lines). After the fix round the file is 20,598 bytes (+104), still 124 lines. No heading is new, renamed or merged. Two paragraphs changed. The first round changed one sentence in each. The fix round added one sentence to "Dispatch and overloading" and reworded one sentence in "Implementation limits".

## "Dispatch and overloading": a top-level function more specific than a functional method

- **Old:** "**Silent defect (R-1385, R-1425):** walk loads such a function, except in the case that `interpreter.md`, "What walk checks", names. Beside a functional method of `FortressLibrary`, such as `Vector`'s `+`, the checker accepts it too. A call then runs the method under walk and the function on the compiled path."
- **New:** "**Silent defect (R-1425):** beside a functional method of `FortressLibrary`, such as `Vector`'s `+`, walk loads such a function and the checker accepts it. A call then runs the method under walk and the function on the compiled path."
- **Why:** within one component, walk now refuses such a function at load, plain or generic, whether the trait has static parameters or not. So the old first sentence was false, and R-1385 is closed. Beside a method of the library, walk still loads the function: that is R-1425, which stays.
- **Fix round, added after the checker's message:** "Beside a trait of the same component, walk refuses it at load, 'the top-level function is more specific than the functional method', unless another rule refuses the pair first."
- **Why the fix round added it:** without it, the part says what walk does only beside `FortressLibrary`. `interpreter.md`, "What walk checks", still says that walk loads such a function (R-1385). A reader then answered that walk loads a plain function beside a program's trait (`quiz-grade-1.md`, case 23 (a); `preserve.md`, failure 1; `cold-read.md`, section 2, item 6). The message and the order come from F-486: "a pair that another rule refuses keeps that rule's message". The code: `OverloadedFunction.java`, `refuseTopLevelInsideMethod` (`:597-604`), runs after every other reading of the pair; the message is at `:1144-1146`.
- **Entries:** F-486 (new); F-318 (its R-1385 sentence removed; it points to F-486). Rows: R-1385 `FIXED` (`e2a8727730`, closed by `965a7cd3bb`); R-1425 open; R-918 open, for the checker's half.
- **Evidence:**
  - The admission's probe under walk (`admission.md`, "Inputs"): `tests/PlainInsideTraitMethodRefusedWalk.fss` is refused at load, 'the top-level function is more specific than the functional method', from an empty and from a filled caches folder. `tests/XXXProgramVectorPlusBesideLibraryMethodWalk.fss` loads and prints `5.0`, the library's `Vector` `+`.
  - The refusal's code: `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java`, `refuseTopLevelInsideMethod`.
  - `gate/summary.txt:71-80` (`testSystem`, 0 failures); `RECORD.md:49` (walk, rung W1's tests).

## "Implementation limits": "Write every parameter type"

- **Old:** "Inference of a parameter's type is not built."
- **New:** "Inference of a declaration's parameter type is not built."
- **Why:** the compiled checker now types the untyped parameter of a function expression applied where it stands from its argument, and it already typed one from an expected arrow type. The sentence holds only for a parameter that a declaration leaves out.
- **Entries:** F-58, F-493. Rows: R-1428 `FIXED` (`3b3156b104`); R-405 open.
- **Evidence:**
  - `ProjectFortress/compiler_tests/FunctionExpressionAppliedWhereItStands.fss` and its `.test`: `k = (fn x => x + 1)(3)` compiles and runs; it passed on the merged tree (`RECORD.md:52-57`).
  - The specification's revision box `revival-paramtype` (`Specification/basic/components/type-inference.tex`): the checker does not yet infer a parameter type that a function declaration leaves out.

## "Implementation limits": an object expression's method (fix round)

- **Old:** "Walk gives a function's untyped parameter the type `Any`, and an object's method the abstract method's type. ... The rule covers an object expression's method: walk follows it, and the compiled checker refuses it."
- **New:** "Walk gives a function's untyped parameter the type `Any`, and an object's or object expression's method the abstract method's type. The compiled checker refuses an object expression's untyped parameter."
- **Why:** "the rule" and each "it" could refer to two things (`cold-read.md`, section 2, item 3). The meaning does not change.
- **Rows:** R-405, open: compiled, a method takes the type from the abstract declaration it implements, "not an object expression's"; walk does so for "an object's or object expression's" (`values/Constructor.java`, `typedFromImplemented`).

## For the skill's `sources.md`

- "Dispatch and overloading", 2026-12-11: F-486 and F-318; R-1385 `FIXED` at `e2a8727730`; the line keeps R-1425. The sentence on walk's refusal within one component: F-486, after the regression quiz's case 23 failed without it.
- "Implementation limits", 2026-12-11: the object expression's sentence reworded for one reading, after the cold read; R-405.
- "Implementation limits", 2026-12-11: F-58 and F-493; R-1428 `FIXED` at `3b3156b104`; the sentence narrowed to a declaration's parameter type, as the revision box `revival-paramtype` states it.
