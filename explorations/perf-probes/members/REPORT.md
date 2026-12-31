<!-- Report of the probe members, its methods rung, 31 December 2026: what the branch brings and how a rung takes it, how each test fails before it, what was run and compared, what the curator has to decide on R-773, and what is left open. Beside it: DESIGN.md, the design; record.md, what the record takes over; plan-versus-table.sh, the check of the class plan; way-a.patch, the trial for R-773. trial-members.patch is the design's trial, and the code replaces it. By an Opus worker. -->

# Members: which methods a type has

The branch is `probe/members`, from `d1bbbfa4ca`. This is its first rung, the methods. The second, the object expressions, is not on it yet.

## What the branch brings

**The compiled checker has one answer to which methods a type has.** `Members` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/Members.scala`) gives each declaration with the type that declares it, its component or api, the static arguments, what replaced it, and the condition under which the type has it. It answers for a trait, an object, an object expression, an instance, a type variable, an intersection, a union and `self`.

**The checks, the calls and the code generator read it:**

| who | what it asks |
|---|---|
| `OverloadingChecker`: overloads, return types, `override`, the names of operator methods | `readings`, `named`, `all` |
| `AbstractMethodChecker` | the same, and `parameters` |
| a dotted call, a field access, an assignment (`Common`, `Misc`) | `Members.dotted` |
| a call of a functional method (`DeclarationChoice.isThere`) | `Members.has`, for the argument at `self` |
| the methods that a body can name (`Decls`, `Thunker`, `Misc`) | `inherited` |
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

Each pair is the tests alone, then the code. The rung lands so without `takes`. `9a77f54ee1`, a merge commit, fits it onto the first rung of `takes` ("On top of `takes`", below).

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
- **The one library:** 3544 compared, 4 differ.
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

**Way (a), tried here** (`way-a.patch`, no commit on this branch): a member that redeclares only what comes under the condition is there only under it. Every other member is always there, and its body is checked without the condition.

| what | with (a) |
|---|---|
| both libraries | compile. Beside this rung's differences one class differs, the closure in the body of `List`'s `=` |
| `one_library_tests/XXXOneLibraryRunListOfPairsEquality` | right on both paths: `PASS`. Without (a) the compiled run dies |
| `List`'s `=` | its body checks without the condition, so (a) does not fall |
| `Lst` (`programs/R773.fss`) | refused, 'No such method Lst[\Fn\].lt.' |
| `CondArg` (`programs/CondArg.fss`) | refused at each of its five bodies that use the condition |
| the 33 gated tests with a conditional extension | pass, none changes |

**What a reader of P-151 may not expect,** which says that "its members are checked with the condition holding":

- `programs/WayA1.fss`: `Bag`'s `size(): ZZ32 = 1` needs no condition, but `Sized` declares `size`. So `Bag[\Fn\](…).size()` is refused, 'No such method'. Walk runs it. Who adds a method to `Sized` takes it from `Bag[\Fn\]`.
- `programs/WayA2.fss`: `isEmpty(): Boolean = size() = 0` in `Bag` is refused, also at `Bag[\One\]`, where the condition holds. For `isEmpty` is always there, and `size` is not.
- `programs/WayA3.fss`: `tag(): String = "of " a.name()` in `Lst`, whose condition says that `E` has a name, is refused, since `tag` redeclares nothing. Walk runs it. On `main` it compiles.

So (a) is safe, and refuses some bodies that P-151 lets in. Whoever wants `tag` writes the condition at the method itself, `tag(): String where { E extends { Ord[\E\], Named } }`. That compiles and runs on `main`; with the patch I did not try it. What is missing there is R-1821: a call among overloads does not test such a condition. The text of `basic/trait-parameters.tex`, "Where Clauses" ("The constraints hold while the entry itself and the declaration's members are checked"), would change with (a).

**The patch is a trial:** where a body names such a member bare, the message is poor ('Variable '_|…' not found.'), and it has no tests of its own.

**The other ways:** (b) every member of such a type is there only under the condition, which takes `size` from every list of functions. (c) As today, with R-773 open.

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
- **`Members.has` says yes where it does not know** that the argument's type lies below the declaring trait. So a functional method that a conversion or a wider bound brings stays a candidate.
- **`Members` compares parameters once for a declared type, not at each instance.** Two declarations that become equal only at an instance are both provided, as before.
- **What I tried with one program each:** a union, an intersection and a type variable over an imported trait and one of the program's own (`programs/NearUnion.fss` with `FarTraits`), and a type that reaches one trait along three lines under different conditions (`programs/CondLines.fss`). Both paths answer alike. No gated test holds them.

## For FACTS, the skills, the specification

`record.md` has the facts and the sentences of the skills that change, and the team's pieces that go with their ideas. No sentence of the specification becomes false: the rung builds what `basic/traits.tex`, "Method Declarations", says.

**A rule for the skills:** a test that asks what a compile prints passes when the caches hold the compiled program already. To see it fail on the base, compile it there under another name.

**Commands:** `explorations/perf-probes/members/plan-versus-table.sh FOLDER [TEST.fss …]`, about 6 minutes; it exits 1 at a difference.
