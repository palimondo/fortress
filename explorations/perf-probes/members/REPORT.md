<!-- Report of the probe members, 31 December 2026: its methods rung, and in a part of its own, at the end, its second rung, the object expressions. For each: what the branch brings and how a rung takes it, how each test fails before it, what was run and compared, and what is left open; also what the curator has to decide on R-773. Beside it: DESIGN.md, the design; record.md, what the record takes over; plan-versus-table.sh, the check of the class plan; way-a.patch and way-d.patch, the two trials for R-773; READER.md, what the reader of the methods rung found. trial-members.patch is the design's trial, and the code replaces it. By an Opus worker. -->

# Members: which methods a type has

The branch is `probe/members`, from `d1bbbfa4ca`. This is its first rung, the methods. The second has its own part at the end, "The second rung: object expressions".

## What the branch brings

**The compiled checker has one answer to which methods a type has.** `Members` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/Members.scala`) gives each declaration with the type that declares it, its component or api, the static arguments, what replaced it, and the condition under which the type has it. It answers for a trait, an object, an object expression, an instance, a type variable, an intersection, a union and `self`.

**The checks, the calls and the code generator read it:**

| who | what it asks |
|---|---|
| `OverloadingChecker`: overloads, return types, `override`, the names of operator methods | `readings`, `readingsOf`, `named`, `all` |
| `AbstractMethodChecker` | the same, and `parameters` |
| a dotted call, a field access, an assignment (`Common`, `Misc`) | `Members.dotted` |
| a call of a functional method (`DeclarationChoice.isThere`) | `Members.isNamed`, for the argument at `self` |
| the methods that a body can name (`Decls`, `Thunker`) | `inherited`, which leaves out what comes under the condition of another type's entry |
| `ClassPlan`, for the class of a trait or an object | `all`, `inside`, `conditionsTo`, `parameters` |
| `CodeGen`, for the owner of a call and the finder of a generic method | `typesOf`, `running`, `providedOf` |

**Three places still list methods themselves:**

- Name binding (`scala_src/disambiguator/ExprDisambiguator.scala`: `exprInheritedMethods`, `exprProvidedMembers`, `keepsOut`). It runs before types are known, and so it cannot tell which declaration replaces which: for that, parameter types are compared. It lists too many. The checker now leaves out, of a name used in a body, the declarations that the type does not have (`impls/Functionals.scala`).
- `ClassPlan.providedFor` orders by receiver, among declarations that the type provides with equal parameters. That is an order, not membership. `dispatch` takes it over with `takesMore` and `moreSpecific`.
- `checkObjectExpression` in `AbstractMethodChecker` reads the table, but still reports nothing, as the team left it (R-1303). That is the second rung's.

**15 rows end,** and R-1513 on the compiled path: `record.md` has them with their tests. R-1825 is one of them. It ends here, with `5e9fe1925a` and `c9aba6ece8`, and the third rung of `takes`, where it stood, takes these two commits as they are. The choice of a call by the modifier `override`, `DeclarationChoice.decideByOverride`, is gone: a declaration that the receiver has replaced is no candidate. The code has 669 lines new and 1155 gone.

## How a rung takes it

These commits, in this order:

| commit | what |
|---|---|
| `42eda84a47`, `25413cd06f` | the tests |
| `acb173e41b` | the code, with the deletions |
| `5e9fe1925a`, `c9aba6ece8` | R-1825: its test, and one argument in `TypeAnalyzer.pExcInner`. Kept as they are, since `takes` takes them too |
| `ebb277e719`, `ab98b56e49` | a line that the code generator printed at each inherited operator method, a sibling of R-1799: the key of the test, and the code |
| `67e206f599` to `9557a9ab24`, on `wip/read-members` | the reader's: eight finds, mended, with their tests, and `READER.md` |

Each pair is the tests alone, then the code. **The rung ends at `9557a9ab24`,** the end of `wip/read-members`. I changed nothing in it, so a batch can take it there without the object expressions. Without the reader's commits it is not ready: a call on `self` in a closed trait died at run time. The rung lands so without `takes`. `9a77f54ee1`, a merge commit, fits it onto the first rung of `takes` ("On top of `takes`", below).

## How each test fails before it

On `d1bbbfa4ca`, one library where the folder says so:

| test | what the base says |
|---|---|
| `UnionReceiverMember` | `java.lang.Error`, 'You should be able to call methods on this type, OR(Pt,Box) but this is not yet implemented.' |
| `TypecaseBinderParameterBound` | 3 errors, 'No such method AND(Marked,X).name.' |
| `MethodThroughTypeVariableBound` | 5 errors, 'No such method F.n.', 'F has no getter called g' |
| `ComprisesSelfGetterCompiled` | 5 errors, '(Q & {R}) has no getter called d' |
| `CondExtendDottedMemberCall` | 3 errors, 'Ambiguous method invocation Lst[\Num\].lt' |
| `OverrideBesideOwnNarrower` | 5 errors, 3 'Ambiguous method invocation', 2 'Ambiguous coercion in method invocation' |
| `OverrideOfImportedTrait` | 2 errors, 'Ambiguous method invocation Quill.draw' |
| `one_library_tests/OneLibraryFillNumeral` | 2 errors, 'Ambiguous coercion' |
| `OperatorParameterMethods` | 4 errors, 3 'Invalid overloading of ODOT', 1 'The inherited abstract method ODOT … has no concrete implementation in the object GivenOf' |
| `OprParamTwoObjectsOneInstance` | the code generator stops, 'Two arms of a dispatch method that their order cannot tell apart' |
| `OprParamThroughSubtrait` | the class does not load, `ClassFormatError: Duplicate method name "OCIRC?"` |
| `ConditionBetweenOneArgument` | `StackOverflowError` in the checker |
| `XXXMemberNotProvided` | no refusal of `O.x`; it stops at its union with R-367's `java.lang.Error` |
| `XXXOperatorParameterMethodMeet` | the checker accepts it, and the code generator stops |
| `XXXOverrideReturnTypeTieNoValueCall` | a second error, 'Ambiguous call to function println', beside the right one |
| `XXXReabstractedMethodNotImplemented` | prints 'This domain: ZZ32' and four more lines |

Two parts do not fail before: `OverrideGenericMethodCompiled`'s new generic object, and the call `named` in `OverrideBesideOwnNarrower`. The second guards the body's scope: a first form of the rung refused both libraries there.

Walk runs all of the first twelve but `OverrideGenericMethodCompiled` (its new row) and the operator tests (R-1519). Of the four refusals it gives three too, with its own words, and runs `XXXMemberNotProvided` (R-1513).

## What was run

On the end of the rung, `ab98b56e49`:

- **Both libraries** compile.
- **Every expected failure** of `compiler_tests/` and `one_library_tests/`, with the link tests that they need: 710 and 47 runs, all as expected. Of them, 11 pass since this rung and are promoted.
- **The nearest compiled tests**, 237 files, 375 runs: all pass. I took them by the constructs that changed: `override`, `comprises`, a conditional `extends` entry, `opr` parameters, a method through a bound, unions and intersections as receivers, functional methods that meet, getters and setters, imported traits.
- **Not run:** the other compiled tests of `compiler_tests/` and `one_library_tests/`, and `other_compiler_tests/` (13), `library_tests/` (18) and `parser_tests/` (43). They hold ordinary calls, which each go through the changed choice. Walk's suites run none of the changed code, but for the two new files in `tests/`. The promoted programs I ran under walk one by one.

## The class files

Compared with the build of `d1bbbfa4ca` (`explorations/coordinator/tools/library-same.py`):

- **The prelude:** 588 compared, none differs.
- **The one library:** 3544 compared, 5 differ with the reader's commits, 4 before them.
  - `FortressLibrary$QQ$DefaultTraitMethods`, by the reader's first find: it calls `isNaN` at `Ratio`, which declares it, and not at `QQ`.
  - `RangeInternals`, the three local functions at the lines 1401, 1587 and 1609: a call of the receiver's own generic `generate` names the finder of that declaration, not that of the replaced one of `Generator`. The class has both finders, and both lead to the same code.
  - `List$AnyList$DefaultTraitMethods`: one fresh name has another number, `E#25` for `E#22`.

**The plan of the classes.** `plan-versus-table.sh` holds the plan of each compiled class of both libraries against the table. On the design's trial they disagreed on 1295 of 19,218 declarations, of 430 types: the plan called replaced what the table still provided along another line. Now they agree on all 32,954, of 891 types (run on `c9aba6ece8`; the two commits after it change one printed line). The order by receiver in `ClassPlan.providedFor` is as it was, for `dispatch`.

## On top of `takes`

`9a77f54ee1` merges `c99bc08940`, the first rung of `takes`. Three files met, `OverloadingChecker`, `AbstractMethodChecker` and `STypesUtil`, and the conflicts were small enough to solve here:

- `Members.parameters` asks `Signature` (`apart`, `domainWithoutSelf`, `own`). It was the one place of this rung that read a parameter list.
- `OverloadingChecker` keeps the readings of `takes` (`Declared`), made from the declarations that `Members` gives.
- `STypesUtil.ownStaticParamsApart` goes, since `Signature.apart` does the same. So the row on `domainApart` in `record.md` names the new place.

On this commit I ran again what the section above names, and `plan-versus-table.sh`, `SignatureJUTest`, `OverloadingJUTest` and `MethodSizeJUTest`. Both libraries compile, the same four class files differ from the base, all 1132 runs are as expected, and the plan and the table agree on all 32,954 declarations. The count stage I did not run again. `way-a.patch` still applies; I did not build it on this commit.

## The checker's time

The count stage, one run each, on `d1bbbfa4ca` and then on `c9aba6ece8`, with three other workers on the machine (load 10 to 12). So it shows that the checker is not slower, and not that it is faster:

| | seconds | processor time |
|---|---|---|
| `d1bbbfa4ca` | 98.6 | 105 |
| `c9aba6ece8` | 71.0 | 95 |

The tables are equal, 0 errors, and so are the two outputs but for their seconds. In a profile the table holds about 5% of the samples, nearly all in comparing parameter types, which it does once for each pair. There was nothing to gain. The answers it reuses were audited in a copy that computes each again: 83,137 reused, none different. `PureList` and `Generator2`, which have many calls on their own types, take as long as before (23 and 1 s, before 22 and 1 s, one run each). `MethodSizeJUTest` passes.

## R-773: what the curator has to decide

**The question.** A type extends another only under a condition, as `object Bag[\E\](e: E) extends { Sized where { E extends Num } }`. Which of its own members does it have where the condition fails? Today it has them all, and each body is checked as if the condition held. So `lt` of a list of functions can be called, and the program dies (R-773).

**Two ways are left, and with both the call that dies is refused:**

- **Way (a):** a member that redeclares only what comes in under the condition is there only under it, and is checked under it. Every other member is always there, and is checked without the condition.
- **Way (d):** every member is always there, and is checked without the condition, unless its own `where` clause states the condition. Then it is there, and is checked, exactly where the clause holds:

```
object Lst[\E\](a: E, b: E) extends { Ord[\Lst[\E\]\] where { E extends Ord[\E\] } }
  size(): ZZ32 = 2
  lt(o: Lst[\E\]): Boolean where { E extends Ord[\E\] } = a.lt(o.a)
end
```

As today, (c), is out by P-151. That every member is there only under the condition, (b), is out by the specification's `List`, whose `=` stands outside the condition.

**I would take (d).** It is the team's form: `Specification-1.0-frozen/appendices/internal-document.tex`, "`where` Clauses on Methods", has a square root of `IntegerValue` `where { NOT negative }`, and a coercion of `LinearSequence[\T, n\]` `where { T extends BinaryWord[\b\] }`, each on a parameter of its trait. And the specification has the rule for sizes already: "A member of a trait or object whose own size condition is false at an instance does not exist at that instance" (`basic/trait-parameters.tex`, "Where Clauses"). What a type has can be read off its declaration. For (a) I know no source, and it takes members away that need no condition (`WayA1`, `WayA2`). The price of (d) is 23 clauses in the tests. The libraries need none.

I tried both as patches on this branch's end, `way-a.patch` and `way-d.patch`, over one set of tests: the 28 of `compiler_tests/` and the 5 of `one_library_tests/` that have to do with a conditional extension.

| what | (a) | (d) |
|---|---|---|
| both libraries | compile, and no line changes. One class differs, the closure in the body of `List`'s `=` | the same |
| `one_library_tests/XXXOneLibraryRunListOfPairsEquality`, which dies today, with the library compiled so | right, `PASS` | the same |
| members of gated programs that need a clause | 12, in 3 programs | 23, in 8 programs, and a field that has to become a getter |
| `lt` of a list of functions (`programs/R773.fss`) | the call is refused, 'No such method Lst[\Fn\].lt.' | the body is refused until `lt` has its clause; then the call, 'its where clause requires Fn to extend Ord[\Fn\]' |
| `size(): ZZ32 = 1` in `Bag`, where `Sized` declares `size` (`WayA1`) | `Bag[\Fn\](…).size()` is refused | runs |
| `isEmpty(): Boolean = size() = 0` beside it (`WayA2`) | refused, also where the condition holds, since `isEmpty` is always there and `size` is not | runs |
| `tag(): String = "of " a.name()`, which redeclares nothing (`WayA3`) | needs the clause | needs the clause, and so does `lt` |
| six bodies that use the condition in an argument or a result (`CondArg`) | five are refused | four are refused |
| a field whose initial value uses the condition (`programs/FieldCond.fss`) | compiles, and dies at run time: the patch does not close this | refused. A field takes no clause, a getter does |
| a method added to the conditional supertype | takes that method from the subtypes where the condition fails | takes nothing from them |

**The 23 members of (d):** `CondExtendChecker` (`lt`, `plus`), `CondExtendDottedMemberCall` (`lt`, `bare`, `dotted`, `functional`, `read`, `dottedToo`), `TypeClauseBoundMemberCall` (`size` twice, `cdot`, `cfun`, `odot`, `ogen`, `ofun`, `clo`; the field `kept`), `CondExtendValueParamsCompiled` (`lt`), `XXXCondExtendRefuseChecker` (`lt`, `plus`), `AccessorTypeWhereBound` (`x`), `CondExtendInheritedMember` (`lt`), and `ObjectExpressions` (`load`, `onto`). For (a) it is those of `CondExtendDottedMemberCall` without `lt`, those of `TypeClauseBoundMemberCall` without `size`, and `x`. With the clauses written, each of these programs does under (d) what its test asks. In `TypeClauseBoundMemberCall` two calls also have to leave out a static argument, for the second defect below.

**What the trial of (d) showed besides:**

- **A member with a clause counts as the body of an abstract method that comes in under the condition,** exactly where its clause holds. The same clause or a wider one is accepted, and a narrower one refused, 'has no concrete implementation': also through a trait, and for functional methods (`programs/ImplGen.fss`, `ImplNarrow.fss`).
- **In a generic function,** the bounds of the function give the condition: `f[\T extends Num\](b: Bag[\T\]) = b.size()` runs, and without the bound the call is refused (`ImplGen`, `FnRefuse.fss`).
- **An object expression** reads its clauses in the same way, and one inside a member with a clause has that clause too (`ObjClause.fss`).
- **The two accessors:** a getter's or a setter's own clause was not read at all. That is a defect without (d) as well, so `9cb7b06ed8` mends it on this branch.
- **Among overloads at run time,** R-1821 stood in the way, and `0b50f0b812` of `dispatch` ends it. With that commit, (d) needs one line more, since the code generator reads a member under the conditions of the type's entries (`STypesUtil.analyzerInside`; it is in the patch). Then `OverD.fss` runs right.

**Defects near it, on today's code as well,** each with an expected failure in `compiler_tests/` and a draft row in `record.md`:

- **A member whose clause fails counts as an implementation.** `object Bag[\T\](t: T) extends Sized  size(): ZZ32 where { T extends Shown } = 1 end` is accepted, and `Bag[\Plain\]` runs `size` as a `Sized` (`WhereClauseMemberImplementsAbstract.test`). (d) ends this, and (a) leaves it open.
- **A generic functional method with a clause on its type's parameter** is refused where a call writes its static argument (`XXXFunctionalMethodWhereStaticArgument`). Without the written argument it runs. With `takes` the call is accepted, and the test is promoted there. Beside it stands `XXXFunctionalMethodTypeConditionCompiled` on `probe/dispatch`: a clause that names one of two parameters of the type. Both would be mended with (d).

Walk does not read a member's clause at a dotted call (R-777), so it runs `ImplNarrow`. After the switch-over the checker refuses that on both paths.

**What the specification says after it.** The paragraph on conditional extension (`basic/trait-parameters.tex`, "Where Clauses") has the sentence "The constraints hold while the entry itself and the declaration's members are checked, as if they were in the declaration's own `where` clause."

- With (d): "The constraints hold while the entry itself is checked. The declaration's members are checked without them. A member whose own `where` clause states a constraint on a static parameter of its trait or object is checked with it, and does not exist at an instance where it is false: a call of it there is a static error, and it implements no abstract method there." The paragraph on size conditions then says the same of sizes, and the two can become one.
- With (a): "The constraints hold while the entry itself is checked, and while a member is checked that redeclares only members inherited through conditional entries. Such a member does not exist at an instance where the entry's constraints are false. The other members are checked without the constraints."

Both change P-151's sentence that "its members are checked with the condition holding".

**Both patches are trials,** with no tests of their own. Some messages are poor: with (a) for a bare name ('Variable '_|…' not found.'), with (d) for a getter, a setter or an inherited method whose clause fails ('has no getter called shown'). An earlier state of this report said that no gated test changes with (a). That was wrong: the set that I ran left out `TypeClauseBoundMemberCall` and `AccessorTypeWhereBound`, and `CondExtendDottedMemberCall` had fewer members then.

## What stays, and why

Of the brief's rows:

- **R-77, R-78:** P-60 keeps cover out of the general subtype test. The programs of the two rows are refused as before.
- **R-1852:** the table has the listed type's method on `self`. The choice of the declaration then refuses the call at a size. `takes` tries it.
- **R-1513:** open for walk.
- **R-773:** the curator's, above.
- **R-1303, R-1846, R-375, R-597, R-1312:** the object expressions.

Of the open rows in the files that I edited, these are near and not mended:

| rows | why |
|---|---|
| R-1438, R-1582 | an order by receiver or by specificity, not membership: `dispatch`, `takes` |
| R-725, R-545 | whether several bodies cover an abstract method; the table gives the bodies |
| R-1776, R-1716, R-1308, R-1764, R-1085, R-604 | counting of parameters and conversions: `takes` |
| R-1742, R-751, R-752, R-756 | a type that names a variable of a `where` clause. The table finds the method; no compiled class carries the variable |
| R-1634 | the value of a reference keeps the trait's own static parameter; nothing about which declaration it is |
| R-918, R-1544, R-835, R-813, R-814 | the rules between components, and imports |
| R-1304, R-1008 | walk |
| R-1096 | does not show on `d1bbbfa4ca` any more: the check's stages over `Format`, `Generator2` and `PureList` end without a crash there and here, with the same errors. The row can end, but not by this rung |

The other rows that cite these files are about inference, coercions, sizes, or forms that the code generator does not have. Their fault lies in parts that this rung does not touch.

## For the reader

- **The checks read under the type's own `where` clause now,** as its body does. Before, the overloading check read a declaration without it. No gated program shows a difference.
- **A functional method leaves the candidates where the type at `self` has another of the call's declarations in its place** (`0d1eb9099e`, the reader's). An importer that leaves the replacing one out of its scope still calls it by the replaced one. The reader and I met this at the same time. My own way, `c7c4e325e9`, dropped the replaced declaration only for another one that fits the call too, and it went with the merge. The two differ where the replacing one is offered but does not fit: "The two ways at a replaced declaration", in the second part.
- **`Members` compares parameters once for a declared type, not at each instance.** Two declarations that become equal only at an instance are both provided, as before.
- **What I tried with one program each:** a union, an intersection and a type variable over an imported trait and one of the program's own (`programs/NearUnion.fss` with `FarTraits`), and a type that reaches one trait along three lines under different conditions (`programs/CondLines.fss`). Both paths answer alike. No gated test holds them.

## For FACTS, the skills, the specification

`record.md` has the facts and the sentences of the skills that change, and the team's pieces that go with their ideas. No sentence of the specification becomes false: the rung builds what `basic/traits.tex`, "Method Declarations", says.

**A rule for the skills:** a test that asks what a compile prints passes when the caches hold the compiled program already. To see it fail on the base, compile it there under another name.

**Commands:** `explorations/perf-probes/members/plan-versus-table.sh FOLDER [TEST.fss …]`, about 6 minutes; it exits 1 at a difference.

# The second rung: object expressions

## What it brings

**An object expression is checked and compiled as a declared object is.** Before the check it gets a name and a header: its `extends` clause, and the static parameters and `where` clauses around it. The checker's table holds it as an object of the component, so every check of objects reads it. After the check, as the last step of the desugarer, it becomes an object declaration at the top level, and a call of its constructor stands in its place. The code generator needs nothing new. All of it is in one file, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ObjectExpressions.scala`.

**This is the team's plan.** Their note in `AbstractMethodChecker` says that "the eventual plan is to lift all object expressions to become top-level objects with generated names", and that the checker "needs for object expression types to have names". Their switch, `Shell.setObjExprDesugaring`, turns it on.

**Five special copies go:** `IndexBuilder.buildObjectExprIndex`, and what `AbstractMethodChecker`, `OverloadingChecker`, `TypeHierarchyChecker` (two) and `Members.ofExpression` had for object expressions. Over the methods rung the code has 493 lines new, 293 of them this file, and 308 gone.

**A message names the expression by its place,** "object expression at 19:12", since the generated name means nothing to a reader.

## How a rung takes it

| commit | what |
|---|---|
| `c631338c5e`, `b397f87364` | a defect of declared objects that the rung met: a function in a field's initial value that writes a `var` parameter stopped at run time, `IllegalAccessError`. Test, then code |
| `21023469e1`, `4a8086e6cf` | an object expression that extends a type under a condition, "After the reader" below. Tests, then code |
| `ff46c2a61f`, `9cb7b06ed8` | the `where` clause of a getter or a setter, which the trial for R-773 met. Tests, then code. It does not need this rung |
| `45a49e01d3` | two expected failures that the same trial met |
| `53bc58634c`, `c7c4e325e9` | a mend of the methods rung that the reader made too. Its test stays, and its code went with the merge, below |
| `8795f41870`, `b06a30d23e` | the tests |
| `1b706049d2` | the code, with the deletions |
| `dab0b900fa` | the merge of `wip/read-members`, the methods rung as its reader left it |
| `5e29d095b0` | tests of what the reader asked to be tried, and two expected failures of walk |
| `267b5fb9d2` to `dffbf5dbba` | the reader of this rung: four repairs, each behind its test, one more expected failure of walk, and the account, `READER-OBJECTS.md` |

**The two rungs end here,** at the commit that brings this sentence: a batch that takes them without the third rung (a member's own `where` clause) takes this commit. It follows the reader's last one, `dffbf5dbba`, and nothing of the third rung is before it.

**What it leans on.** On the methods rung, with the reader's commits: `AbstractMethodChecker`, `OverloadingChecker` and `Thunker` read the table there, and so they need no word on object expressions. Without that rung it would be written over the older listing of a declared object's methods, which knows an object by its name too. I did not try that. On `takes` it does not lean: of its changes only one line of `OverloadingChecker.toMethodArrows` meets a line of `takes`, the receiver of a declaration. On `ab98b56e49`, the methods rung before `takes`, `git merge-tree` gives that one conflict in the code, and that side's lines are right as they stand. I did not build it there.

## The early trials

None turned the design round. "Team" is their converter of 2008 (`git show 9e6082f875^:ProjectFortress/src/com/sun/fortress/compiler/desugarer/ObjectExpressionVisitor.java`). Each runs with one answer at four threads, at one thread, and under walk (`folded` but for walk, R-1519).

| what | how the team did it | how it is here | test |
|---|---|---|---|
| inside a generic method of a generic trait, called from a generic function; with a size and an operator as static parameters | the object takes all static parameters around it: of the trait, then of the method | the same, with their `where` clauses | `Maker.make`, `second`, `folded` |
| a mutable variable, written from a parallel loop and inside `atomic` | a generated object holds the variable, and every use in its scope is rewritten to go through that | the object gets a function that reads the variable and one that writes it. They share the cell that the code generator already makes for a captured variable, so the scope stays as written | `shared` |
| a `var` field or `var` parameter of the object around it | the same container | the same two functions | `Around` |
| an exit to a label around it | the object gets a function that exits. It has the type of the exit's value, "a cheat", since the bottom type had no name | the same function, with the bottom type | `out` |
| a method of the object around it | the outer `self` becomes a parameter, and calls go to it | the same | `ofMethod`, `ofBoth` |
| one expression inside another | they count the nesting | the inner one is lifted first, and what it needs passes through the outer one | `within` |
| two evaluations are two objects | each calls the constructor | the same | `alone() SEQV alone()` |

The tests are in `compiler_tests/ObjectExpressions.fss`.

**A decision, by P-210: the cell in place of their container.** Their idea is that a variable which an object shares lives in a cell of its own. The code generator has that cell by now (`MutableFValue`), for closures. So their container would be a second one, and the rest of the scope would have to be rewritten for it. I took the cell. The cost: a read of such a variable inside the expression is a call of a function.

**Tried too, one program each, all as under walk:** an expression in the initial value of a field and of a top-level variable; as an argument, an operand and both arms of an `if`; in a comprehension and a parallel loop; in a trait with a self parameter; one that extends two traits; one that extends nothing; a `typecase` that names a captured variable again; a captured varargs parameter, tuple binding and local function, also one that calls itself through the expression; a thrown exception; and two components whose expressions stand at the same line and column.

## After the reader

**The merge.** Four places met. In `Members` and `DeclarationChoice` the reader's code stands, line for line, less what only the older way of object expressions needed. `OverrideOfImportedTrait` holds the cases of both sides. The rung asks nothing of `Members` that it did not ask before: an object expression is an object of the table, so `isNamed` and `readingsOf` serve it through the checks that call them.

**The two ways at a replaced declaration.** Both take a functional method out of a call if the type at `self` has another in its place. Mine asked that the other one fits the call, the reader's that the call offers it. So they part where the replacing one is offered and does not fit. That needs a condition of its own on it, since its parameter types take whatever the replaced one takes. In three programs of that kind (a condition on the type's size, on the method's own size, on the method's own type) both ways compile to the same class: a call does not read such a condition there. A fourth, with `override`, both refuse in the same words. So the choice was free, and I took the reader's: it stands by itself in the methods rung, and the specification says that what a type has replaced it does not have (`basic/traits.tex`, "Method Declarations"). What a type has where the condition of the replacing member fails is a part of R-773's question, below.

**The reader's first find, inside an object expression.** In a trait that lists the types below it, an object expression that takes the trait's `self` along, as `me = self`, calls the listed type's methods on it: also through a `typecase`, in a generic trait, and from an expression inside another. Right on both paths; it is in `ObjectExpressions` now (`Beast`). The `self` of the expression itself has no such trait behind it, since no expression can be listed.

**An object expression over traits of another component:** generic ones, with an abstract method, a getter, a functional method with an override, and a supertrait under a condition. It compiles and runs with both libraries, at four threads and at one, and it is in `OverrideOfImportedTrait` now (`reed`, `reedOf`). Walk stops at one of these programs, below.

**An object expression that extends a type under a condition** was wrong in two ways in the rung's first form, and I met it only in the trial for R-773. `object extends { Shape, Load[\T\] where { T extends Heavy } }` had the type `Load[\T\]` also where the condition does not hold. So a wrong use was refused as "a defect of the compiler", and so was a right one of `Shape`. And an expression inside such an expression did not know the condition. Now it has the types whose conditions hold at its place, as `basic/trait-parameters.tex`, "Where Clauses", says of a declared type (`4a8086e6cf`; `ObjectExpressions`, `loaded`). At run time a type test still takes such an entry as holding, which is R-774, on both paths.

## Its reader

`READER-OBJECTS.md` is the account. It found four faults, all older than the rung, and mended them. An exit out of an object expression died in every generic function, since `BottomType` had no run-time type (this ends R-1826). A generic functional method that overrides one in a type with other static parameters stopped the checker. Under walk, an object expression lacked a static parameter that only it names, and a compound assignment to a field evaluated its receiver twice.

**After the merge I built both libraries from these sources and compared their class files** with those of `d1bbbfa4ca`. Of the prelude's 588 none differs, and of the one library's 3544 the same five as before the reader's repairs ("What was run").

## How each test fails before it

On `d944027a41`, or on the tree named:

| test | what it says there |
|---|---|
| `ObjectExpressions`, was `XXXObjExprRungS` | 'No such method Step.up.' |
| its functional methods, `Pile` | on this rung's first form: the call `size(self)` found no declaration, and the compile ended without a word |
| `ObjectExpressionMembersRefused` | no error: R-1303 and R-1312 |
| `ObjectExpressionMethodTypesFromImplemented`, was `XXX…` | 'Missing parameter type for k' |
| `ObjectExpressions`, `loaded`, on `dab0b900fa` | the code generator stops, 'Can't find the owner of weighs' |
| `XXXObjectExpressionMembersRefused`, `ofC`, there | 'A defect of the compiler, found in the tree that the desugaring left' |
| `AccessorTypeWhereBound`, `OwnClause`, there | 'The type of the field x, T, must be a subtype of the return type of a getter with the same name, Marked.' |
| `XXXWhereBoundDottedCallChecker`, there | 2 errors in place of 4: the getter and the setter are not refused |
| `VarFieldCapturedCompiled` (one library) | `IllegalAccessError` |
| `OverrideOfImportedTrait` | 'Ambiguous coercion in call to function dip' |

**Two tests whose words change:**

- `XXX6an`, of the team. Its object expression gives no body for the abstract `m`, and the test expected no word on that, since their check was switched off. Now the error is there, so the test expects one more: 'The inherited abstract method m(self:T):() from the trait T has no concrete implementation in the object expression at 22:5 in component Compiled6.an.', and "3 errors" for "2 errors". Both errors that it had stay.
- `XXXSelfTypeObjectExprWrong`, of the revival. Before: 'An object expression extends Shape[\Pt\], whose self parameter is Pt, but the object expression is not a subtype of Pt.' Now: 'An object expression at 10:9 extends Shape[\Pt\], whose self parameter is Pt, but object expression at 10:9 is not a subtype of Pt.'

## What was run

**On the end, `45a49e01d3`:** both libraries compile. Of the prelude's class files none differs from those of `d1bbbfa4ca`, and of the one library's 5, the same as at the methods rung's end. 70 tests of `compiler_tests/`, 89 runs, pass: those whose program holds an object expression, and those on a `where` clause at a member. The eight unit test classes below pass. `ObjectExpressions` passes with both libraries at four threads and at one.

On the merge, `dab0b900fa`: both libraries, and 44 tests around the two sides' mends.

On `1b706049d2`, three other workers beside (load 8 to 12):

- **Both libraries** compile. Compared with the build of `d1bbbfa4ca`, the class files are as after the methods rung: of the prelude's 588 none differs, of the one library's 3544 the same four. The library holds no object expression.
- **Every expected failure** of `compiler_tests/` and `one_library_tests/`, with the link tests that they need: 709 and 47 runs, as expected. One passes since this rung and is promoted, `ObjectExpressionMethodTypesFromImplemented`, beside `ObjectExpressions`.
- **The nearest compiled tests** of the methods rung, 237 files, 377 runs, since the choice among candidates changed: all pass. And the tests of `compiler_tests/` whose program holds an object expression, 21 runs: all as expected.
- **Under walk**, since the name binding and the desugarer of getters are both paths': the 36 programs of `tests/` that hold an object expression, or refuse one, against `d1bbbfa4ca`. All 36 print what they printed there.
- **At four threads and at one:** `ObjectExpressions` with both libraries, `VarFieldCapturedCompiled`, and the programs of the early trials.
- **Unit tests:** `DeclarationChoiceJUTest`, `KeptChoiceJUTest`, `TreeCheckJUTest`, `SignatureJUTest`, `OverloadingJUTest`, `TypeAnalyzerJUTest`, `STypesUtilJUTest` and `MethodSizeJUTest` pass (`ant testOnly`, 46 tests).
- **The specification's examples:** `Expr.Object.a` and `Expr.Object.b` compile and run. `Expr.Object.c` is refused, as its section says: it declares a new functional method, `opr |self|`, and calls a method that the extended trait does not have. Walk runs it.
- **Not run:** the other compiled tests, the interpreter's suites, the count stage. The checker's time I did not measure: a component without an object expression is only searched for one.

## The rows

| row | |
|---|---|
| R-375 | ends: an object expression compiles and runs |
| R-1303 | ends: an abstract method without a body is refused, as walk does |
| R-1312 | ends: an object expression that extends a value trait is refused, as walk does when it evaluates it |
| R-1846 | ends: its program prints `v: 3` on both paths |
| R-597 | stays, for walk alone: compiled, its program `tests/XXXComprisesObjectExpressionUnlisted.fss` is refused, 'Invalid comprises clause: S has a comprises clause but its immediate subtype object expression at 17:9 is not eligible to extend it.' Walk prints `f(S)`. Its check at load reads declared types alone (`ComprisesCheck`) |
| R-405 | its part on an object expression ends. A function's untyped parameter, and walk's reading of a trait's method, stay |

**Limits that a program with an object expression meets, and that a declared object meets too:** a local variable without an initial value (R-1001, R-1154; the team's `tests/objectCC_label.fss` stops there, and runs with one written), a `bool` static parameter as a value (R-1844), a local function with static parameters (R-304) or two of one name (R-1203), a contract at a method (R-701), and `spawn` (R-82). A closure meets this one: a variable that changes, whose type names an operator parameter, dies at run time, `IncompatibleClassChangeError` (R-1763). One that does not change is right.

**The team's ten `tests/objectCC*.fss`:** eight run compiled, with walk's answers. `objectCC_label` stops as above. `objectCC_staticParams` is refused, and rightly: its `z(): ZZ32` redeclares a `z(): Boolean`.

## For the reader

- **A name cannot clash:** it is `object`, a mark that no program can write, and the line and column.
- **The checker can visit one expression twice,** as an argument of an overloaded call, with other types around it. So a method that gives no type has it inferred again at each visit (`Thunker.primeObjectExpression`).
- **`NestedSTypeEnv.selfOf`** says on which `self` a naked method call goes: the expression's, or one around it.
- **An expression's functional methods are found in it alone.** From outside, the traits' declarations are, and the run finds the expression's. A declared object's are found everywhere.

## Found beside it

- **Under walk, an object expression lacks functional methods at two places,** on the old code as here, and a declared object has them. Compiled, both programs run. Each has an expected failure and a draft row in `record.md`:
  - in a generic function, over a generic trait of another component: 'Missing value: gtag in environment' (`tests/XXXObjectExpressionImportedTraitWalk.fss`);
  - at other parameters than the trait's declarations of the name, called from its own methods: 'Failed to find any matching overload' (`tests/XXXObjectExpressionFunctionalOverloadWalk.fss`). `ObjectExpressions` has one such call, `grown`.
- **Walk stops at an operator that a function has as a static parameter,** '** bug! Expect all oprefs to be top level ODOT', with an object expression and without: `sq[\T extends Joins[\T, ODOT\], opr ODOT\](t: T): T = t ODOT t`. It is the place that R-1519 names, `Evaluator.getOp`. So of `ObjectExpressions` all but `folded` and `grown` runs under walk.
- **Walk counts an overridden functional method where a coercion decides,** 'Ambiguous coercion': a new expected failure, `tests/XXXOverrideBesideCoercionWalk.fss`, and a draft row in `record.md`.
- **A compile that ends with an error of no text prints nothing and exits 0,** and makes no jar. I met it when a call had no candidate left and no reason for it. The reader's find 2 is the same, with a program, and `0d1eb9099e` mends that program. The hole itself is open: an error without a text is not counted.
