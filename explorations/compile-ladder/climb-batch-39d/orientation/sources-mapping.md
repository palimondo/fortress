<!-- The orientation workflow's sources mapping, update mode, for climb batch 39d's landing: each passage of the orientation that changed, its old words, its new words, and the entries and evidence behind the change. -->

# Sources mapping: climb batch 39d

The base is the skill's `references/revival-changes.md` at `f29a4c3911` (19,350 bytes). The first round took out 234 bytes. The fix round put back the tuple arm and a method's untyped parameter, and clarified one sentence of "Numbers". No heading is new, renamed or merged. Four passages changed.

## "Numbers": the paragraph on the team's number names

- **Removed:** "In a tuple arm, walk binds an undefined name to any element, with no message, so `(NoSuchType, ZZ32) =>` takes `("s", 3)` (R-1064). Check that each name in a tuple arm names a type."
- **Added in the fix round** (`preserve.md`, failure 2; `quiz-grade-1.md`, the note on `:84`): "A tuple arm reads each bare name as a type too, so `(first, ZZ32) =>` is refused, 'first is undefined.' Bind an element as `name: Type`, as in `(n: ZZ32, s: String) =>`. A bare name beside such an element, as `x` in `(x, k: ZZ32) =>`, draws no static message. The code generator then stops, and walk stops when the clause runs (R-1418)." Without it, `compiler.md:156` (owed C104) was the skill's only sentence on tuple arms, and it was false.
- **Entries:** F-382 (the rule and its limit, R-1418 and R-964) and F-417. The row R-1064 is `FIXED` (`4068ffc2ad`).
- **Evidence:** `ProjectFortress/tests/TypecaseTupleArmUndefinedNameRefusedWalk.fss`; `ProjectFortress/compiler_tests/XXXTypecaseTupleArmUndefinedNameRefusedCompiled`.

## "Reductions and comprehensions": the paragraph on `AssociativeReduction`

- **Old:** "Walk refuses at load a reduction without static parameters that declares `simpleJoin` at `Any` or untyped, and a generic one fails at its first join."
- **New:** "Walk refuses at load a reduction without static parameters that declares `simpleJoin` at `Any`, and a generic one fails at its first join."
- **Entry:** F-469 (walk's half). F-144 still grounds the refusal at `Any`.
- **Evidence:** `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Constructor.java:268` and `:478` (`typedFromImplemented`); `Library/FortressLibrary.fss:3600` (the abstract `simpleJoin`); `ProjectFortress/tests/MethodTypesFromImplementedWalk.fss`; `ProjectFortress/tests/ReductionSimpleJoinAtAnyWalk.fss` and its `.test`; the admission's probe (`admission.md`, "Inputs"), whose files were not kept.

## "Implementation limits": "Write every parameter type."

- **Old:** "The compiled checker refuses a parameter without a type, "Missing parameter type for", unless the exported api's declaration gives it. Walk runs it, except in a method that implements an abstract one."
- **New, after the fix round** (`preserve.md`, failures 1 and 4; `cold-read.md`, point B): "The compiled checker refuses a parameter without a type, "Missing parameter type for", unless the exported api's declaration gives it. A trait's or object's method also takes it from the one abstract declaration that it implements. Walk runs a function's untyped parameter at `Any`, and types an object's method from the abstract declaration, as the compiled path does. Under walk, a trait's such method keeps `Any`, so an object below it is refused at load, 'does not define an abstract method declared in type'. An object expression's such method runs under walk and is refused compiled. Inference of a parameter's type is not built, and the row R-405 holds these differences." The first round's narrowing to "a function's parameter" left a method's case in no part of the skill.
- **Entries:** F-469, with F-266 and F-370, which point to it. The row R-405 is open and stays cited; its function half, method half and walk half are named in `explorations/reviews/batch-39d-review.md:26`, `:36` and `explorations/coordinator/CLIMB-BATCH-39.md:766`.
- **Evidence:** `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ApiTypeExtractor.scala:283` (`fromImplemented`); `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/staticenv/STypeEnv.scala:75` and `:200` (the message); `ProjectFortress/compiler_tests/MethodTypesFromImplementedCompiled`; `ProjectFortress/compiler_tests/XXXObjectExpressionMethodTypesFromImplemented`; `ProjectFortress/tests/MethodTypesFromImplementedWalk.fss`; `ProjectFortress/tests/XXXTraitMethodTypesFromImplementedWalk.fss`.
- **Kept in the orientation, not moved out:** the claims on a method's untyped parameter. The admission sent them to `compiler.md` and `interpreter.md:101`, but no owed item carries them there.

## "Numbers": the paragraph on a numeral that runs a more specific declaration

- **Old:** "It does so where its coercion reaches a declaration whose parameter types are strict subtypes."
- **New:** "It does so where its coercion reaches a declaration whose parameter types are strict subtypes of those of the declaration that fits its default type."
- **Source:** `cold-read.md`, point Q. A wording fix; the rule is unchanged (P-46; the examples `k(5)` and `f(1.5)` in the same paragraph).

## For the skill's `sources.md`

- The line for "Implementation limits" (`sources.md:798`) and the line for the rule on parameter types (`sources.md:1348`) add F-469, for the cut in "Reductions and comprehensions" and the rewrite in "Implementation limits".
- The line for "Reductions and comprehensions" (`sources.md:1932`) needs no change.
- The removal in "Numbers" needs a dated line that names F-382 and F-417.
