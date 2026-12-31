<!-- What the reader of the probe members, rung of the object expressions, found, 31 December 2026: each finding with its output, the repairs with their commits and tests, what a merge with the probe takes must say and was built with, what stays open, the attacks and their programs, and what in record.md a batch corrects. By an Opus reader. -->

# Members, the object expressions, read

I read the commits of the object expressions of `probe/members`, to `2952e78c6f`. My commits are on `wip/read-members-objects`, from there.

**Ready, with my commits.** Compiled, the rung makes a declared object of each expression, and that holds: what I found on the compiled path a declared object, or a function expression, meets too. But an object expression meets two of these faults in ordinary generic functions, so they had to go first. Under walk three more programs gave another answer than the compiled path, or none. Those faults are older than the probe.

The programs are in `programs/reader-objects/`. "The rung" is `2952e78c6f`, "before" is `d1bbbfa4ca`.

## Findings, mended

By weight. Each test was seen to fail on the rung first.

| | what was wrong on the rung | path | test | repair |
|---|---|---|---|---|
| 1 | An exit out of an object expression to a label around it died at run time in every generic function | compiled | `5ab47dd309` | `8f39d82e76` |
| 2 | A generic functional method that overrides one of its trait stopped the checker, or was refused | compiled | `267b5fb9d2` | `f8247e02cd` |
| 3 | An object expression lacked a static parameter that only it names, and each size that a type names | walk | `357d711819` | `a2b3b228ce` |
| 4 | A compound assignment to a field evaluated its receiver twice, and died where that holds an object expression | walk | `17ff2d17d5` | `59ec8db63c` |

**1. The exit.** `label out … object extends S step(k) = exit out with t … end out` in `outOf[\T\](t: T)`:

    java.lang.NoClassDefFoundError: java/lang/Object$RTTIc

An exit becomes a function that never returns, so its result type is `BottomType`. The code generator writes that type as `java/lang/Object`, and no run-time type class stands for it. This is R-1826, whose program is a function expression with a throw in a tuple. The same hole gave a quiet wrong answer before the probe: a `typecase` of `fn (n: ZZ32) => throw Stop` against `ZZ32 -> ZZ32` took the `else` (`Bt1`). Now `BottomType` has a run-time type below every other, `RTTIbottom`. **R-1826 ends.** Tests: `ObjectExpressions` (`outOf`) and `ThrowInFunctionResult`, which was `XXXThrowInFunctionResultTuple`.

**2. The override.** For `trait Tagged` with `tag[\K\](self, k: K)`, and a generic type that overrides it:

    ** bug! Number of args does not equal number of parameters in StaticTypeReplacer

`OverloadingOracle.satisfiesPositionalRule` put the static arguments of one declaration in the place of the other's by position, those of the types that declare the methods among them. So it stopped where the two types have different numbers of them, for a declared object too, before the probe (`Rl7`). An object expression has the static parameters of all that stands around it, so each one in a generic function met it (`Rl6`). Where the numbers agree and the order does not, `Turned[\C, D\] extends Two[\D, C\]`, a valid pair was refused (`Rm1`). Now the rule reads the type's own parameters from the subtype relation, and only the methods' own by position. Wrong pairs are refused as before (`Sd2`). Tests: `GenericTraitFunctionalMethodOverride`, and `ObjectExpressions` (`tagging`).

**3. Static parameters under walk.** `sizeOf[\nat m\](): Vec[\m\] = object extends Vec[\m\] …`:

    Missing type m

Walk makes an object expression generic in the parameters that are used around it, but it read them before it visited the expression, and it never counted a size or a boolean that a type names. `expressions/object.tex`: "Object expressions may include free static variables". Walk's rewriter now notes first what the expression names, and what the bounds of those name. I did not give it all parameters in scope: an expression that names none stays plain, and walk has rows for faults of generic ones (R-665, R-693). Test: `tests/ObjectExpressionStaticParametersWalk`, which also runs compiled.

**4. The receiver, under walk.** `(pick()).v += 7` ran `pick` twice, and the compiled path runs it once. `expressions/bindings.tex`, "Assignments": "compound assignment evaluates its subexpressions exactly once". With an object expression in the receiver, walk stopped with a bug message, since it met the expression twice (`Wa3`). Test: `tests/CompoundAssignReceiverOnceWalk`.

## Beside `takes`

**The line of `toMethodArrows`, where both land:**

    declared(f, sparams, t => replacer.replaceIn(apart(t)), Some(d._3)) }

It takes the third element of the declaration from this rung, and nothing else from `takes`: `receiverOf` and `objectExprChecked` go, because an object expression is a declared object now, with a type of its own.

I merged `origin/wip/read-takes` (`410b9d57db`) into `f8247e02cd` in a scratch tree. `merge-with-takes.patch` is the result for the three files that conflict, against `f8247e02cd`:

- **`OverloadingChecker`.** In `toFunctionalMethodArrows` this side's line stands. The filter `implemented` and `paramsWithoutSelf` of `takes` go.
- **`STypesUtil`.** `instantiateMethodApart` has the body and the comment of `takes`, which renames the variables of a `where` clause too. It must not be private, since `Members` calls it. `commonInheritedMethods` goes.
- **`AbstractMethodChecker`. The report says that this side replaces it. That no longer holds.** The reader of `takes` put `signatureApart`, `domainBesideSelf` and `takesAsMany` there, and they stay, in this side's loop over `byPlace`. The import of `Signature` stays with them. `domainApart`, `traceObjectExprMethods`, `checkObjectExpression` and `walk` go.

The merged tree builds, with both libraries. Of 123 `.test` files there, all those that the two sides changed and the nearest of mine, 184 cases ran, and one is not as expected: **`XXXFunctionalMethodWhereStaticArgument` passes with `takes`**, its program prints `PASS`. So a batch that takes both promotes it, and does not open the row that `record.md` drafts for it. My commits after `f8247e02cd` are walk's, and no file of theirs is in `takes`.

With `dispatch` and `test-tracks` my commits add no conflict to those of `2952e78c6f`.

## What a batch does otherwise than the papers say

- R-1826 closes, at `8f39d82e76`, with `ThrowInFunctionResult.test`. The old name of the test stands in the skill `fortress-repo`: `references/tests-writing.md` and `references/sources.md`, as the example of a key for the run's error output. They need another example.
- `record.md`, F-625 and the limits of the object expressions: R-774 holds for them too. A condition of a conditional `extends` is not asked at run time, on either path. So the case `loaded` of `ObjectExpressions` shows what the checker knows, not what a `typecase` answers.
- The merge with `takes`, above.

## Rows to open

- **Under walk a compound assignment to a tuple of left sides applies the operator to each pair of elements.** `(a, b) += (10, 20)` with a `+` on pairs gives `11 22`, and compiled `21 12`. `expressions/bindings.tex`, "Assignments", applies the operator to the two tuples. A quiet wrong answer. `ProjectFortress/tests/XXXCompoundAssignTupleOperatorWalk.fss`. `DesugaringVisitor.forAssignment` takes the tuple apart before the operator. I left it: without a `+` on tuples, programs that walk runs today would then be refused, as they are compiled.
- **R-1445 is wider than its text.** `pick[\ZZ32\](Same(…), 2)` stops under walk with 'Failed to find any matching overload' also where only a second generic object declares `pick`, with no top-level function (`We1`). Without the written argument it runs (`Wa2`).

## What stays open, without a row

- The generated name is seen by a program: compiled, `asString` of an object expression without one of its own prints `object✎25_9`, and walk `*objectexpr_ObjectToStringTest.fss:25:9-17`. No source says what it should print.
- `ExportAlignedMembersWalk`, linked with the one library, stops with 'Overloading instanceof match failure' in `DelegatedIndexed.size`. It holds no object expression. I did not run it before the probe.
- `test tst[i <- 0#3] = …` at the top level runs on neither path.

## Attacked, and sound

Compiled at one thread and at four, against walk; no answer differed between the thread counts. Where walk stops, it is at a fault of its own that has a row or is above.

| asked | programs |
|---|---|
| Does each evaluation have its own fields, and do all share a captured variable that changes? In loops, parallel loops, `also do`, `atomic`, closures over it | `Rb1`, `Rc5`, `Rd2`, `Rk3`, `Sb4` |
| `self` and members of the expression, of the object around it, at depth; a name of the expression that hides one around it | `Rb2`, `Rc2`, `Rg3` |
| Exits, with a value, a tuple, `()`, through a closure, to two labels, from a loop | `Rc3`, `Sb3`, `Rh1` |
| Types, sizes, operators, booleans and conditions around it, in generic functions, generic methods of generic traits, nested; conditional `extends`; `where` on accessors | `Rd1`, `Re2`, `Rk2`, `Sa1`, `Sa2`, `Sb1`, `Sb2`, `Sb5`, `Ri1` |
| Places: a field's initial value, a trait's default body, a passed function, a test at the top level, an argument of overloaded calls and coercions, an expression that the compiler writes twice | `Rb3`, `Rd2`, `Re3`, `Rf1` to `Rf4`, `Ri3`, `Sa5` |
| Another component: default bodies and generic functions of an imported one, a variable of an api's component; the imported one compiled again with its expressions on other lines, and the program not | `Re1`, `ObjLib` |
| Generic methods, varargs, overrides in the expression | `Rl1`, `Rl3`, `Rl6`, `Rl7`, `Rm1`, `Sd1` |
| Wrong programs, all refused with the place: 15 wrong expressions in `Rg1`, six wrong uses of accessors in `Sa3`, names declared again, wrong overrides | `Rc1`, `Rc4`, `Rg1`, `Ri2`, `Sa3`, `Sd2` |
| The one library: generators, a reduction, an array captured | `Rj1` |

- **Names.** Two expressions on one line get a counter, and two components have their own packages. A second compile from the cached tree writes the same classes, byte for byte.
- **The merge `dab0b900fa`** joined rightly: `DeclarationChoice` and `Members` are those of `9557a9ab24` but for what served the old way of object expressions.
- **`record.md`** on this rung agrees with the code, but for the points above.

## What I ran

- After repairs 1 and 2: both libraries compile. 85 `.test` files of `compiler_tests/` near them, and `RunTimeAloneJUTest`, `CompiledNameJUTest`, `OverloadingJUTest`. The three changed tests also with the one library.
- After 3 and 4: the 47 programs of `tests/` that hold an object expression, the 6 with a compound assignment to a field or near it, and my programs under walk, against walk's answers on the rung: three differ, and are those that were mended.
- Not run: whole suites, the gate, the count stage, timings.
