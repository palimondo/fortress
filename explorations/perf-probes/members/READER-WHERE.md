<!-- The reading of the third rung of the probe members, a member's own `where` clause: what its maker could not see, with the program and the output for each finding, the repairs on wip/read-members-where with their tests, what probe/together-2 has to build, what stays open, and the verdict. Read at eb9cee43d0, 31 December 2026. -->

# The rung of a member's own `where` clause, read

**Verdict: ready with my commits, and only together with `probe/together-2` and `class-plan-condition.patch` on it.** Two things stay refused or dead there, and both are loud: a type assumption that the scope does not decide (2), until the piece of code named below is built, and two methods of one signature at an instance (4). The rung does what the curator decided on R-773, on both paths. But the checker now accepts programs that it refused before, or reads them more exactly, and the code generator of this branch does not follow: it holds each member in the class that all instances share. So a batch that took the third rung without `together-2` would bring quiet wrong answers that `main` does not have.

"Base" is `d1bbbfa4ca`. "Together-2" is `probe/together-2` at `8525138d31`. The programs are in `programs/reader-where/`; the first line of each says what it asks.

## By weight

| | what | seen | state |
|---|---|---|---|
| 1 | Two overloads of which one is more specific, or excludes the other, only under its clause. The base refuses them, 'Invalid overloading'. Since the rung they compile, and the less specific one runs where the clause **holds**, silently. | `NewlyWrong6`, compiled `base base base base base own own`, walk `own` seven times; `NewlyWrong4`, `shape own own` for `own own own` | a patch for `together-2`, tried, below; `XXXWhereBoundMemberOrderCompiled` |
| 2 | A call at a type assumption in a scope that does not decide the clause (the find of `together-2`'s maker, with the relatives that I found). The inherited member runs at every instance, silently; the base was right where the clause holds. | `mine sized, mine sized` for `mine bag, mine sized` | refused now, `70c4db8e7d` and `d2f64ac30f`; what `together-2` builds in its place, below |
| 3 | The narrower return type that only the clause gives. The base refuses it. Now it compiles and dies where the clause fails. | `RetDot`: `IncompatibleClassChangeError` | right on `together-2` |
| 4 | Two overloads whose parameter types become one at an instance where the clause fails. The base refuses them. Now the class of that instance does not load, on `together-2` too. | `DupAt`: `ClassFormatError: Duplicate method name "pick"` | `XXXWhereBoundOverloadDuplicateCompiled`, a draft row |
| 5 | Under walk a boolean condition was never decided, so a member ran where its clause is false. The checker refused a valid call of a function with one, and took a type whose condition is false. | `BoolsO`: `own own` for `own base`; `BoolC`: '`NOT p`, which nothing here states', for `f[\false\]()` | mended on both paths, `7e65d1e7c1`; R-1538 ends |
| 6 | Under walk a member with static parameters of its own under a size condition that fails stopped the program, although the inherited one is there. | 'Method kind is not applicable: its where clause requires 0 > 0' | mended, `04e9d2c4af` |
| 7 | The Return Type Rule read a functional method without its clause, and refused what it takes from a dotted one. | `RetHole` | mended, `1e78b5a8c8` |
| 8 | A generic member with a clause beside a more specific one: each call that both take was ambiguous. On the base too. | `Ambiguous method invocation Bag[\Word\].pick` | mended, `1e78b5a8c8` |
| 9 | Under walk a type assumption at a type whose clause fails was refused, though the inherited member is there. | 'Method size is not applicable: its where clause requires Plain to extend Shows' | mended, `c7b9d5da92` |
| 10 | Walk's check of overloads at load does not read a member's clause, and refuses the valid programs of 1 and 4. On the base too; loud. | 'fails the Meet Rule' | `tests/XXXWhereBoundMemberOrderWalk`, a draft row |

**1 to 4 are what the brief asks for:** relatives of `XXXWhereBoundOverrideCompiled` that the rung makes. In 1, 3 and 4 the checker refused the program before; in 2 a right answer became a wrong one.

## The commits

| test, seen to fail | repair | what |
|---|---|---|
| `731388b1dd`, `tests/WhereBoundMemberWalk`, `kind` | `04e9d2c4af` | `GenericMethod` no longer decides the condition where the object is made. `FunctionClosure.refuseUnmet` decides it for each instance, as for a trait constraint. |
| `485701d4e5`, `tests/WhereBoundMemberWalk`, `Flags`; `tests/BooleanConditionMethodRefusedWalk`, `tests/BooleanConditionFunctionRefusedWalk`; `WhereBoundFunctionCompiled`, `WhereBoundMemberScope`, `XXXBooleanConditionRefusedCompiled` | `7e65d1e7c1` | `SizeConditions` reads a `bool` parameter. It is the one place that decides conditions for both paths, so both have it. |
| `6803fb3692`, `WhereBoundMemberOverloads` | `1e78b5a8c8` | The Return Type Rule reads the trait's parameters with the bounds that the clause asks of them (`Signature.withAsked`, which `together-2` has too). A call that has chosen among declarations ranks them by their parameter types alone (`Signature.atReceiver`). |
| `eb04cf56e6`, `AsIfConditionalMember`, `XXXAsIfConditionalMemberCompiled`, `XXXAsIfConditionalOperatorCompiled`, `XXXAsIfSizeConditionMemberCompiled`, `tests/AsIfConditionalMemberWalk` | `70c4db8e7d`, compiled; `c7b9d5da92`, walk | "Type assumptions", below |
| `6fe376f991`, `XXXAsIfArgumentConditionalOverloadCompiled` | `d2f64ac30f` | the same section, "On an argument" |
| `28621ab9fd`, the expected failures of 1, 4 and 10; `b26778490d`, that of the function | | |
| | `40deb730f3` | The specification: a boolean constraint is a size condition too. The list of the forms of a clause names it beside the arithmetic one, and the text said of the arithmetic ones alone when they are decided. The team's first example of a member with a clause is one, `opr SQRT(self) … where { NOT negative }` (`Specification-1.0-frozen/appendices/internal-document.tex:418-480`). The way back: take out the four words and the entry's two. |

**A choice of mine in 5:** a boolean condition is called a "size condition" in the text. The other way was a paragraph of its own that says the same again.

## Type assumptions (2)

`CodeGen.emitBodyGivenBy` writes the call of one body into the code that every instance shares, and asks `Members.running` which. In `Mine[\T\]` nothing says whether `T` extends `Shows`, so the answer is the inherited member, also at `Mine[\Word\]`.

**Seen on `probe/members`** with a method, a getter, a functional method, an enclosing and an infix operator (`AsifKinds`), a size condition, a function and an overload (`AsifMore`). All printed `sized` at both instances. An assumption at a type that has the better declaration through an `extends` entry with a clause is the same case (`AsifEntry`). Where the scope decides the clause, the answer was right: by a bound, by the member's own clause, or by the assumed type's arguments (`AsIfConditionalMember`).

**On an argument:** a dotted call whose receiver has several overloads and that has an assumption at an argument is refused, on the base too (R-818). The rung no longer counted an overload whose clause the scope leaves open. So `t.take(a asif Any)` compiled and ran `take(a: Shown)`, silently. `Members.overloaded` counts it again (`d2f64ac30f`, `XXXAsIfArgumentConditionalOverloadCompiled`). On `together-2` the same program prints `shown` too, so it needs this commit as well.

**Now** `Members.undecided` gives the declarations that a call would find besides, if conditions held that name a static parameter in scope. If one of them can take the arguments, the compile stops: 'Can't compile a call of size at the type assumption Bag[\T\] yet: another declaration of it is there if T extends Shows'. This also ends an older quiet answer: `(b asif Bits[\n\]).pick(Word asif Word)` ran the less specific `pick` where the condition holds, on the base too (`XXXAsIfSizeConditionMemberCompiled`).

**What to build on `probe/together-2`,** in place of `CodeGen.refuseUndecided` (read, not tried):

1. `Members.undecided` hands out the conditions themselves and not their text. `beside` has them, in the order of their number.
2. `OverloadSet.emitConditions` takes a list of conditions and no arm. `emitDescriptor` takes a null arm already, and `emitLoadersDescriptor` pushes what the loader puts for `T`.
3. `emitBodyGivenBy` writes, above the values on the stack, one test for each reading, the one with the most conditions first. Where all its conditions hold, it calls the body that this reading gives, and jumps to the end. The last is the body that it finds today.
4. Two cases need care. The reading's declaration can have other parameter types than the one that the checker chose, as in `XXXAsIfSizeConditionMemberCompiled`, so the values need a cast. And it can have no body, where the call goes by the value.

The tests `XXXAsIfConditionalMemberCompiled`, `XXXAsIfConditionalOperatorCompiled` and `XXXAsIfSizeConditionMemberCompiled` turn red then, and are promoted. Their programs assert the right answers.

**A function has the same gap, and had it before the rung:** `f(b asif Bag[\T\])` for `f(b: Any)` beside `f[\T\](b: Bag[\T\]) where { T extends Shows }` runs the first at every instance, silently, on the base and on `together-2` too; walk gives `bag any` (`AsifArg`, `XXXAsIfFunctionClauseCompiled`). The call names the declaration that the checker chose, and the checker cannot count one whose clause is open. The condition is that of a function's own static parameter, so it is not of this rung. The same test at the run would mend it. Until then it can be refused as the member is, but `takes` and `dispatch` have changed what stands around that place, so I left it.

**Under walk** `DottedMethodApplication.make` takes the first trait above that has the name. It passes over one whose member is not there now. `AsifMore` shows what it still lacks: it takes the overloads of that one trait alone, so `(b asif Bag[\T\]).pick(a asif Shows)` finds `Bag`'s `pick(a: Word)` and not the inherited `pick(a: Shows)`. That is loud, 'Unification error', and has nothing to do with a clause.

## The order of overloads (1), for `probe/together-2`

`8b549f6073` mends the known fault there. It leaves this one: `ClassPlan.moreSpecific` compares two declarations without what their clauses state. So `kind(a: V) where { V extends Shape }` does not lie below `kind(a: Shape)`, and gets no arm. The arm itself would test the clause since `0b50f0b812`.

`programs/reader-where/together-2/class-plan-condition.patch` compares the two where both are there. It is 13 lines in `ClassPlan` and 3 in `Members`, over `8525138d31`.

**Tried** on a copy of `8525138d31`: both libraries compile, `NewlyWrong2`, `NewlyWrong4` and `NewlyWrong6` print what they should, and the 153 runs of its nearest compiled tests (clauses, conditions, conditional extension, `override`, `asif`) are as before. **Then my branch up to `28621ab9fd` merged into that copy, with the patch:** both libraries compile, and of 165 runs one is red, `XXXWhereBoundMemberOrderCompiled`, which the patch mends. With my last code, `d2f64ac30f`, added, the 61 runs on `asif` and clauses give the same single one. With the patch it is a plain test of a link and a run, and `WhereBoundMemberOrderCompiledLink` goes.

**The merge meets in three places,** all small:

- `Signature.scala`: both sides have `withAsked` now; one stays, and `domainWithoutSelf` stays away as there.
- `CoercionOracle.scala`: the imports of `overloading`, both sides'.
- `OverloadingChecker.boundedStaticParameters`: `if (lifted) s.ofTrait.map(s.withAsked(_)) ++ s.ownAndVariables else s.ownAndVariables`.

## Two methods of one signature at an instance (4)

`told(a: Plain)` and `told(a: T) where { T extends Shows }`, where `Shows` excludes `Plain`, are a valid overloading. At `T = Plain` the clause fails and the first is alone there. But the class loader writes the template's methods with the static arguments in place, so both have one name and one descriptor. I did not mend it: which of the two the loader leaves out is known only once the condition is decided, and that is the design of the instantiated classes. It is loud, and only at such an instance.

## What stays open

- **Walk's check at load (10).** `OverloadedFunction` compares the members of a trait over one symbolic `T`, which all of them share, and a clause belongs to one of them. A repair would make a symbolic instance for each declaration. I judge it not small, and walk runs the checker after the switch-over (P-12). Until then these programs run compiled alone, against P-209.
- **Two members of one signature under clauses that exclude each other** (`Complement`, `ComplementT`): the checker refuses them, 'multiple declarations'; walk runs them, and refused `ComplementT` on the base. The decision and the specification do not say whether two such members are one declaration too many. The rule against two declarations of one signature speaks for the checker.
- **A functional method with a clause, passed as a value** (`Values`): it runs here and on the base, and is refused on `probe/takes` and `together-2`, as the form with a bound is refused everywhere. For the maker of `takes`.
- **A bare name as a condition,** `where { p }`, does not parse on either path, 'Invalid boolean where constraint'. `p -> q` is not computed here and is on `dispatch`. A static argument for a `bool` parameter is not inferred by the checker, and an object that extends a trait at a boolean stops the code generator, 'Only emitting RTTI for types right now' (R-406). All are older than the rung, and loud.
- **A coercion whose clause fails** still applies on this branch. It ends with `takes`' third rung, as the report says.
- **Time:** `Members.readingsOf` grows with the sets of distinct conditions on overloads of one name. Six and ten conditions take 7 s and 8 s, fourteen take 77 s (`Many6`, `Many10`, `Many14`). No gated program comes near.

## Held against the decision and the text

- **A member without a clause is always there,** on both paths: beside a conditional entry, inherited, as a getter, a field, a functional method, an operator, in an object expression, in a trait that names itself (`CondEntry`, `CondEntryR`, `FieldGet`, `SelfNamed`, `LocalFn`, `Kinds`).
- **A member with a clause is refused,** or an overload or the inherited one is found, wherever the checker decides: by a bound that gives the condition, implies it or does not (`Infer`, `Extends`), through several types with renamed parameters (`Through`, `ThroughR`), for an abstract method (`AbstractHole`, `AbstractOk`, `ReAbstract`, `Dia`), through an api, whose clause has to be the component's (`api`, `apiR`), at a union (`Union`), and in declared types (`Formed`, `FormedR`).
- **What runs compiled** on this branch follows that only where a member with a clause neither overrides nor overloads. On `together-2` these are right: `OvlVia`, `OvlUse`, `Narrow`, `Kinds`, `Mixed`, `DirectOvr`, `DirectType`, `OvrTypeUp`, `OvrSize`, `OvrFm`, `OverrideMod`, `ObjExpr`, `Through`, `Prints`, `NewlyWrong2`, `NewlyWrong5`, `BoolsO`, `Coerce`, `Formed` and `api/UseBag`.
- **`ThroughR` and `CondEntryR` differ under walk** by R-774, which the report has.
- **The specification's new sentences** say what the decision says, and hold on both paths but for the findings above. "Is checked with it holding" did not hold for the overloads of a functional method (7), and does now.

## For the record

- **R-1538 ends,** on both paths: `tests/BooleanConditionFunctionRefusedWalk`, `XXXBooleanConditionRefusedCompiled`, `WhereBoundFunctionCompiled`. Its reproducer was `f[\true\]()`.
- **F-256's draft** and `Members.stated` say "a trait constraint or a size condition"; a boolean one belongs to the latter now.
- **New rows, drafts:**
  - under walk, two overloads of a type of which one is more specific than the other, or excludes it, only where its own `where` clause holds are refused at load, 'fails the Meet Rule': `how(self, a: Shape)` beside `how(self, a: T) where { T extends Shape }`, and in a generic object the dotted ones too | NEGATIVE-VERIFIED | implementation gap (walk) | `basic/trait-parameters.tex`, "Where Clauses" | `ProjectFortress/tests/XXXWhereBoundMemberOrderWalk.fss` | the symbolic instance leaves out a constraint on the trait's parameter (`SingleFcn.createSymbolicInstantiation`). The checker accepts them
  - compiled, of two such overloads the less specific one runs, silently, where the caller knows the argument at the wider type: `kind(a: V) where { V extends Shape }` in `Bag[\V\]` over an inherited `kind(a: Shape)` | NEGATIVE-VERIFIED | implementation gap (codegen) | the same | `ProjectFortress/compiler_tests/XXXWhereBoundMemberOrderCompiled.fss` | ends on `together-2` with `class-plan-condition.patch`. It is not to be opened if the two land together
  - compiled, two overloads whose parameter types are the same at an instance where the `where` clause of one fails give that instance's class two methods of one name and descriptor, 'ClassFormatError: Duplicate method name' | NEGATIVE-VERIFIED | implementation gap (runtime) | the same | `ProjectFortress/compiler_tests/XXXWhereBoundOverloadDuplicateCompiled.fss` | walk refuses the program at load
  - compiled, a call of an overloaded function with every argument at a type assumption passes over a declaration whose `where` clause the scope leaves open, silently: `f(b asif Bag[\T\])` | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/expressions/type-annotation.tex`, "Type Assumption" | `ProjectFortress/compiler_tests/XXXAsIfFunctionClauseCompiled.fss` | siblings: R-1251, R-1216. On `d1bbbfa4ca` too
  - compiled, a call at a type assumption is refused where the clause of a member of the assumed type names a static parameter that the scope leaves open: `(self asif Bag[\T\]).size()` | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/expressions/type-annotation.tex`, "Type Assumption" | `ProjectFortress/compiler_tests/XXXAsIfConditionalMemberCompiled.fss`, `XXXAsIfConditionalOperatorCompiled.fss`, `XXXAsIfSizeConditionMemberCompiled.fss` | siblings: R-818, R-1217. Walk is right. `together-2` can end it before it opens

## What was run

- Both libraries compile, compiled anew after each repair of the code.
- Compiled: 42 runs, the nearest tests on clauses and size conditions with my own, after `1e78b5a8c8`; 55 on `asif` and clauses, and 9 of the one library, on the last code: all as expected. The unit tests `SignatureJUTest`, `OverloadingJUTest`, `MethodSizeJUTest`, `STypesUtilJUTest`, `TypeAnalyzerJUTest` pass.
- Walk: 32 tests on clauses and size conditions after the repairs of 5 and 6, and the tests of `asif` and `WhereBound*` after `c7b9d5da92`: all as expected.
- The specification builds, with no undefined reference.
- **Not run:** the suites, the model program, the checker's time.
