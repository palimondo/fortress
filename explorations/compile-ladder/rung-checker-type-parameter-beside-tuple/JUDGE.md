# Judge of rung D (`rung-checker-type-parameter-beside-tuple`), climb batch 42, run 1

Head judged: `1e1babab7e`, the skeptic's verdict. One launch of the role worked the rung. One contested fix, `6659c41856`: **upheld**. No revert. Decision: **stands**, the rung landing as the branch holds it with this file.

## The contested fix: `6659c41856`, the Return Type Rule reads a dotted pair as written

What it changes: the pair loop of `checkOverloading(containingKindAndName, ...)` calls `returnTypeCheck(name, first, second, oracle)` and `(name, second, first, oracle)` again (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:781-782`), as at the base, while `validOverloading` keeps the grouped arrows of `atOneParameter` (`:748-749`). The test gains `object Circle` and `object Ident` (`ProjectFortress/compiler_tests/TypeParameterBesideTupleDomain.fss:25-30`), a guard that the checker accepts; the key stays 'File TypeParameterBesideTupleDomain.fss has 3 errors.' (`XXXTypeParameterBesideTupleDomain.test:4`).

**Ruling: uphold.**

### What the worker had right

- The specification reads the Return Type Rule, like the other two rules, over every instance of a declaration with static parameters: `Specification/advanced/overloading.tex:536-538` ("read as one declaration whose parameter type ranges over every instance of it") and `:555-560` (the rule quantifies "for every instance of $d_2$ that is applicable to it"); POSITIONS P-45, "Overloaded declarations may differ in their static parameters": "It checks the Return Type Rule over every instance of a generic declaration that the argument types allow". Read at the grouped pair, as X16 reads the pair "as `m(x: T)` beside `m(x: String)` is", the rule refuses `object P` (REPORT.md, "Programs run, old against new") and the five programs of step 7's list. For example `ProjectFortress/tests/GenericMethodOverloadSetWalk.fss:22-23`, `g[\T\](t: T): T` beside `g[\T, V\](t1: T, t2: V): V`: at the argument type `(ZZ32, String)` the first's instance at `T = (ZZ32, String)` returns the pair, and every instance of the more specific second returns a `V` at or above `String`, none a subtype of the pair. The skeptic agrees ("The step-7 programs are refused rightly by the rule", SKEPTIC.md, "The Return Type Rule at the grouped pair").

### What the worker had wrong

- That the reading could be taken in this rung. The checker computes the Return Type Rule's instances with `meetingInstances` (`ProjectFortress/src/com/sun/fortress/scala_src/overloading/OverloadingOracle.scala:140`), which reads `T` as its union with an object type only where both domains have as many positions: R-1048, whose expected failure is `compiler_tests/XXXOverloadReturnTupleDomain.test`. At the grouped pair the plain declaration's domain is a tuple of object types, R-1048's shape, so the worker's head refuses a valid program that the base compiles. The skeptic's run, on the worker's head with the guard added:

      ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh skhead ProjectFortress/compiler_tests XXXTypeParameterBesideTupleDomain.test
          For ident,
      File TypeParameterBesideTupleDomain.fss has 4 errors.
      1) ProjectFortress/compiler_tests/TypeParameterBesideTupleDomain(...FileTests$CommandTest)junit.framework.AssertionFailedError: Saw wrong failure. compile

  and `SkReturnTupleDotted` under `bin/fortress typecheck`: base rc 0, `95a97936e0` 'For ident, the return type of (O, (Circle, Circle))->(Circle, Circle) ... should be a subtype of the return type of [\T\](O, T)->T', 2 errors, `6659c41856` rc 0 (SKEPTIC.md, its table). `Ident` is valid: tuple types are covariant (`Specification/basic/types-vals-vars.tex:330-333`) and `Circle` is an object, so every instance of `ident[\T\]` that takes a `(Circle, Circle)` has `T` at or above it and returns a supertype of `(Circle, Circle)`, which the plain declaration returns (`advanced/overloading.tex:555-560`; R-1048's own reading). The worker's report ran no program of this shape (REPORT.md, "Programs run, old against new").
- So the worker's head traded a valid program newly refused for invalid programs newly refused. The base accepts both kinds; the skeptic's fix keeps the base's answer on both, and the rung's own refusals (Q, R, W) stand, since they come from `validOverloading` alone. The skeptic's build of `6659c41856`:

      ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh skfix ProjectFortress/compiler_tests XXXTypeParameterBesideTupleDomain.test
      File TypeParameterBesideTupleDomain.fss has 3 errors.
       Saw expected failure
      OK (1 test)

  with `ant testQuick` on it: 'Tests run: 2120, Failures: 0, Errors: 0', 'Tests run: 263, Failures: 0, Errors: 0', 'Tests run: 86, Failures: 0, Errors: 0'.
- The repair that would make the reading safe is R-1048's, in `meetingInstances`. The section's Files name the overloading check's own members and "the oracle's exclusion test where the rule needs it there", not the oracle's instance computation, and fork X3 has a step that reaches past the members that the section names reported, not widened. So the reading waits, as NEW-D-2 (record.md, "Ledger"), after R-1048.

### What the skeptic had right

- The finding, its evidence and its cost: the grouped reading reaches R-1048 and refuses `Ident`; the pairs that the rule owes a refusal stay accepted, as at the base, NEW-D-2, whose repair is R-1048's and then the grouped reading (SKEPTIC.md, "Contested").
- The X3 argument, as above.
- The guard. `Ident` is right by the specification now and after NEW-D-2's repair, and a refusal of it raises the count past the key's 3, so the key pins it. It is not R-1048's case held twice: R-1048's test is a top-level declaration of one tuple parameter (`compiler_tests/XXXOverloadReturnTupleDomain.fss`), the guard a dotted method of two parameters that the grouping reads as one, which only this rung's reading reaches; it belongs to this family's file.

### What the skeptic had wrong, without changing the ruling

- "a reserved point the worker did not run": the section told the worker to run no program of step 7's list ("*No run of step 7's list.* ... Nothing is put in."), and a reserved point reached is a point to report, which lands (the brief, "Points to report"). The five verdicts, each right by the specification, would not by themselves ground the fix; the refusal of `Ident` does.
- "a rule that the section does not ask for": X16 states the overloading check's reading over every instance, and the Return Type Rule is one of the check's three rules (`advanced/overloading.tex:544-560`); what keeps the grouped reading out of this rung is R-1048, not X16's words.

### The tree after the ruling

For a pair that the grouped specificity orders, a method's own type parameter beside a tuple's elements, `validOverloading` finds the plain declaration more specific and `returnTypeCheck` sees two signatures of different lengths and checks no return type: the base's verdict on every such pair, the gap stated in record.md, finding 2, the FACTS entry and NEW-D-2. record.md, which the gather reads, states the code at `6659c41856`; REPORT.md's decision 1, decision 6, the third bullet of "What follows" and its row for `object P` describe `95a97936e0` and stand as the worker's record of its head, as SKEPTIC.md, item 9, notes.

## Respelled lines

None in the rung. `git diff --stat cc98657cc4..1e1babab7e` touches two new test files, `OverloadingChecker.scala` and the rung folder's three files; no existing test's line, call or pinned message changed. The new test's key holds each of its types at the specification's verdict: Q, R and W refused; V and Ident accepted.

## For the curator

Nothing: no fork and no ask remains. One settled fix not made, for a later batch (P-180): R-1048's repair in `meetingInstances` (`OverloadingOracle.scala:140`), then the Return Type Rule at `atOneParameter`'s grouped pair (NEW-D-2), with walk's half, since walk loads the five programs of step 7 that the rule refuses (P-45: "Walk and the checker must accept the same pairs"); those five team tests then change verdict, a point to report of that rung.
