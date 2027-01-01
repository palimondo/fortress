<!-- How the probe branches takes, members and dispatch are put together on probe/together-2, 31 December 2026: each conflict, how it was solved and why, what Git does not see, what was run, and what was found, so that a batch that lands them as rungs can do the same. By an Opus worker. -->

# The probes `takes`, `members` and `dispatch` on one branch

`takes` and `members` were put together first, then `dispatch` came on top, then the last commit, which `takes` had left for this branch. The report has its parts in that order.

## The two questions

**The two branches answer two questions, and each has one place now.** `Signature` (`scala_src/overloading/Signature.scala`) says what a declaration takes. `Members` (`scala_src/typechecker/Members.scala`) says which declarations a type has. `Members` has to compare what two methods take, to know which one replaces the other, and for that it asks `Signature`. The other way there is no question.

The branch starts at `probe/takes`, `68bf734684`, and merges `probe/members`, `2952e78c6f`. `probe/members` had merged the first rung of `takes` already (`c99bc08940`), so much was joined there. Then the repairs of the two readers came in, by a merge of each branch (`151a472c96`, `68c7e7d1f7`).

## How a batch takes it

| commit | what |
|---|---|
| `07a473a50c` | the merge: three conflicts, and what has no caller after them |
| `1c0bca72ef` | the join that Git does not see: `Members` asks `Signature` how many values two methods take, and compares over the variables of a `where` clause |
| `b7dea03c64`, `0e8db79d6e` | the second join: an object expression in a declaration whose `where` clause introduces a variable. Test, then code |
| `0c975024fd` | the test of the first join, and an expected failure that is promoted |
| `151a472c96` | `probe/takes` again, `705681368d`: its reader's repairs, and R-1048 refused again. Three conflicts, each where the join stands already |
| `68c7e7d1f7` | `probe/members` again, `08aa324956`: the repairs of the reader of the object expressions. No conflict |

| `db67089802` | `probe/dispatch`, `1faa72284a`: its three groups. The conflicts are below |
| `1c02277200`, `f0392f159f` | `probe/dispatch` again, `776f8cce1c`, and two expected failures that pass where the three stand together |
| `79defb6310` | `probe/dispatch` again, `65f6155f7f`. No conflict |
| `c569b53bfb`, `093f4a2720` | the last commit: tests, then code |
| `274f51fa47` | `probe/dispatch` again, `2b4a9e06d7`. No conflict |
| `d83a00d355` | `probe/members` again, `ab8f89bd29`: its third rung, R-773, and its repairs of the unit tests. Two conflicts, below |
| `016a481c43`, `db31aa5669`; `8493097898` | the last commit's check of the overloading rules, for a function of one parameter too; and its repair, for a method that replaces an inherited one |
| `9a3ad1e352`, `8b549f6073` | a member whose `where` clause fails leaves the inherited one in its place: tests, then code |
| `29792204f1` | `probe/members` again, `eb9cee43d0`: its report alone. No conflict |
| `3ac6eaf003` | `probe/dispatch` again, `072dff21b9`, with its reader's repairs. One conflict, below |
| `8525138d31`, `1af3c7fa48` | two tests: `WhereBoundOverrideShapes` for the prelude too, and a pair of a generic type held at `Any` |
| `a6813556da` | `probe/dispatch` again, `e152219521`: the elements of one value held at `Any`, at the call too, and the order of the arms. No conflict |
| `fcc32bcaa5` | `probe/members` again, `d442eb38e3`: the repairs of its third rung's reader. Three conflicts, below |
| `137e9fd50d`, `da5ad14ad1` | the class plan compares two members where the clauses of both hold: test, then the patch of that reader |
| `2c6c8bfa33` | the repairs of this branch's own reader, `387ae48ba0` (`READER.md`). No conflict |
| `5781310914`, `7c03e6639c` | a functional method of a generic type as a value: tests, then code |

The merge `07a473a50c` alone is not right: it needs `1c0bca72ef`, as the two tests below show. In a batch, the rung that lands second takes both commits.

## The conflicts of `takes` and `members`

| file | which side stands | why |
|---|---|---|
| `AbstractMethodChecker.scala` | `members` | It asks `Members` for an object's methods and their parameters. The reading of a method's parameters that `takes` had changed here, `domainApart`, does the same as `Members.parameters`, so it goes. So do the methods for object expressions, which are declared objects now |
| `OverloadingChecker.scala`, `toFunctionalMethodArrows` | `members` | Which abstract declaration is implemented comes from `Members`. `implemented` and `paramsWithoutSelf` go. What `takes` says of a declaration's arrow and its self, `Declared`, stands on both sides |
| `STypesUtil.scala`, `commonInheritedMethods` | `members`: it goes | Its callers ask `Members` |
| `STypesUtil.scala`, `instantiateMethodApart` | both | public, as in `members`, whose table calls it; its body is that of `takes`, which renames the variables of a `where` clause apart too |

**What has no caller after the merge goes:** `Signature.atOneVararg`, whose last callers were the listings that `Members` replaces, and `STypesUtil.makeArrowWithoutSelfFromFunctional`. The second is the team's. What it was for, the parameter types without self, lives on in `Signature.domainWithoutSelf`, and the comment in `OverloadingOracle` that named it names that now. `NodeUtil.isTraitType`, the team's too, lost its callers on `probe/members` itself. I left it, since that is not of this join.

R-1825's two commits stand on both branches, and Git merged them as one.

## What Git does not see there

**1. How many values two methods take.** The two branches had solved it in two ways. `takes` compared functional methods with self in its place at one type, so that a pair beside self is not two values. `members` compared without self, and counted the parameters first. The second way stands, and the count is in `Signature.takesAsMany` now. The reader of `takes` gave the reason (`163cd6891b` on `wip/read-takes`): only without self can two bodies together cover one parameter's type through its `comprises` clause. So `Signature.domainAtOneSelf`, which was `domainAtAnySelf`, goes. The reader's repair says the same in `AbstractMethodChecker` itself, by its own `signatureApart`, `domainBesideSelf` and `takesAsMany`. A batch may take it in either place, as long as it takes the count: `probe/members`' side alone does not ask it there, only where one method replaces another. With both readers' repairs in, `AbstractMethodCoveredPairs` runs, and `XXXAbstractFunctionalTwoByPair` and `XXXWhereVariableOverloadRules` are refused as their tests say.

The reader of `members` made the same merge in a tree of its own (`explorations/perf-probes/members/merge-with-takes.patch`, built with both libraries, 184 cases). It keeps the three methods in `AbstractMethodChecker`. In the two other files it has what stands here.

**2. The variables of a `where` clause in the table.** `Members` compared two methods over their own static parameters alone. After `takes`, the variables that a method's `where` clause introduces are inferred at a call as well, so the comparison is over them too (`Signature.ownAndVariables`).

Both show on the merge without `1c0bca72ef` (its three files compiled alone before the build):

| test | there |
|---|---|
| `compiler_tests/XXXAbstractFunctionalTwoByPair` | the program compiles, and has to be refused |
| `compiler_tests/WhereVariableMemberReplacedCompiled` | 'Invalid overloading of m in object B', and five more: no declaration replaces the inherited one |

**3. An object expression inside a declaration whose `where` clause introduces a variable.** `members` gives an object expression the static parameters and the `where` clauses around it. `takes` makes the variables of a function's or a method's clause its last static parameters, at the code generator's door (`codegen/WhereVariables`). So the object had the variable only in a clause that no compiled class reads. The program compiled, and the run stopped at 'NumberFormatException: For input string: "n"'. Now the object takes these variables as static parameters, and both places ask `Signature.variablesAtCall` which they are. The test is `compiler_tests/ObjectExpressionWhereVariable`: in a function, a method and a coercion, and called from a generic function.

**No join where only the words are the same:**

- `Signature.readings(n)` are the ways in which a declaration takes n values. `Members.readings` and `readingsOf(name)` are the sets of conditions under which a type has other methods. If one is to be renamed, I would take `Members`': "states", or "cases".
- `Signature.whereClauseOf(f)` is the one place for a declaration's clause, and `members` added the getters and setters there. The type's own clause, which `Members` reads from the header, is another one.
- `ClassPlan.Member.withoutSelf` builds a method's parameter types from the parameters, by the plan's own names for static parameters. It is a third place for what `Signature` says. I left it, because `dispatch` changes the file.
- Name binding lists methods before types are known (`ExprDisambiguator`, `exprProvidedMembers`). `members` says why it stays.

## `dispatch` on top

The conflicts of `db67089802`:

| file | which side stands | why |
|---|---|---|
| `OverloadSet.java` | `dispatch` | Its `Arm` finds the static arguments of a member. So `inferenceOrder` of `takes`, and `Signature.isVariableOf`, which only that called, go |
| `ClassPlan.java`, `Member` | both | The member is built from the declaration that `Members` gives. Its types are those of `Signature.besideSelf`, since `dispatch` compares declarations whatever their numbers of values, and it keeps their plain part and their varargs part. `Members.besideSelf` gives them, in place of `STypesUtil.paramsBesideSelfApart` |
| `STypesUtil.scala` | `members` | The block that `Members` replaced stays out |
| `CodeGen.java`, `checkCompilable` | it goes | `members` had it for refusals that `dispatch` ended |
| `CodeGen.java`, one method that two types of an object have at one instance | `dispatch` | It compares by `OverloadingOracle.equiv` without the place of self |
| `CodeGen.java`, the stub of a generic functional method | `takes`, its reader's `58b87ac592` | The stub keeps its varargs part where self is not the first parameter. Without it `OneLibraryVarargsGenericMethod` dies, `ClassCastException` |
| `FnNameInfo.java` | `dispatch` | |
| `Signature.scala` | all three | `takesAsMany`, `domainWithoutSelf` and `besideSelf`. `atOneVararg` goes |

**What Git does not see:** a `FunctionalRef` has a tenth field since `dispatch`, `staticArgsWritten`. `SExprUtil.withOverloadings` and `withStaticArgs` hand it on, and the constructor call that `ObjectExpressions` makes says that its static arguments are written. The compiler names each pattern with a field too few, so nothing of it stays hidden.

**The tests that both had added** ask what both asked: `OprParamThroughSubtrait`, `OprParamTwoObjectsOneInstance`, `OneLibraryVarargsGenericMethod`.

**Two expected failures pass only where the three stand together,** and are promoted in `f0392f159f`: `FunctionalMethodTypeConditionCompiled` of `dispatch`, and `GenericDottedBesidePairCompiled` of `takes`. So the row that `takes`' `record.md` drafts for the second is not opened if all three land.

**The conflicts of `d83a00d355`:** `Signature.mentioned` takes any list of nodes, as in `members`, and one type too, as the last commit needs. In `ObjectExpressions` a type's own `where` clause is read alone, as in `members`, and a function's with the variables that `takes` makes static parameters, as here.

**The conflict of `3ac6eaf003`,** `OverloadSet.ArmCalls`: both branches had given a varargs declaration the elements of one value that is a tuple, `dispatch` in `e854bd24c5` and I in the last commit. `dispatch`'s way stands, `oneIsMore`, and my field and `RTHelpers.values(Object[])` go. Three things stay from here:

- A set with a self takes no value apart. Beside self a value is one of two arguments, so `two(H, t)` with a pair `t` held at `Any` gives the pair as one value. Walk does the same, and `OneLibraryVarargsTakesTuple` has the case (`besideSelf`). `dispatch` has it since `551964eea6`, with a test of its own.
- Where one value is taken apart, the arms know no type of the values, since these can be the elements of the tuple and not the value of the declared type. By the worker of `dispatch`, no program can show it on that branch alone, so the branch does not have it. The case here, `boxAtAny` in `OneLibraryVarargsTakesTuple`, is that worker's too, and I did not run it without the line: the varargs declaration takes `Box[\ZZ32\]`, and the pair holds a `Box[\String\]`, which the generic declaration beside it takes.
- `takesTogether` says where an arm takes all the values as one tuple, and so whether the method keeps its list of the values. `dispatch` made that list depend on the arms (`6cad1c8ea9`).

**The conflicts of `fcc32bcaa5`,** as the account of `members`' reader says: in `Signature` both sides had `withAsked`, and one stays. `CoercionOracle` has the imports of both. `OverloadingChecker.boundedStaticParameters` gives a trait's parameters the bounds that the clause asks of them, as in `members`, and has the variables of the clause after a declaration's own, as in `takes`.

## The last commit

`takes`' report names its parts. `c569b53bfb` has the tests, `093f4a2720` the code.

**1. A varargs declaration stands for each of its expansions** (`basic/overloading.tex`, "Applicability for Functionals with Varargs and Keyword Parameters").

- The checker reads a function, too, at the expansion to the call's number of values. This ends R-1510 and R-1581, and R-1507 runs since `dispatch` (`OneLibraryVarargsExpansionOrder`).
- The expansion to one parameter takes all the values of a call as one tuple. `DeclarationChoice` tries it as a candidate of its own, unless the values fit one by one and that expansion is the more specific, as `(Any, Any)` is than `Any`. This ends the compiled half of R-1723 and R-1331's second half (`OneLibraryVarargsTakesTuple`). Walk's half stays, with `tests/XXXVarargsExpansionTakesPair`.
- **The choice stands in the tree.** The argument of such a call is a tuple expression whose only element is the one tuple (`STypesUtil.asOneArgument`). The code generator hands over the elements of a tuple expression, so it chooses nothing itself. I took this rather than a new field of the call: the tree's text form, its fingerprints and every phase between stay as they are, and `TreeCheck` holds the call against that expansion. Its cost: a phase that would drop a tuple expression around a single element would lose the choice. None does.
- Two expansions that no order tells apart make the call ambiguous, `f(x: (Any, String), ys: Any...)` with two values (`XXXOneLibraryVarargsExpansionsTie`).
- **The overloading rules hold for that expansion too** (`OverloadingChecker`, `Declared.ofOneTuple`; `XXXOneLibraryVarargsOneTupleRules`). This was not among the parts. Without it the checker would accept what then goes wrong: with `f(x: Any, ys: ZZ32...): ZZ32` beside `f(a: String, b: String): String`, a call with two `Object`s is a `ZZ32` for the checker, and the dispatch would run the second. The generic function of one parameter beside a varargs one, which `takes`' `record.md` drafts as a row, `f[\U\](x: U): U` beside `f(xs: ZZ32...): ZZ32`, is of the same kind, and `db31aa5669` refuses it as well. The check needed one repair (`8493097898`): a varargs method that is the lower by its receiver, and has the inherited method's parameters at that number, leaves no call to the pair (`OneLibraryVarargsBelowInheritedPair`).

**2. A pair held at `Any` is two values beside a varargs declaration as well.** The dispatch method takes a lone value that can be a tuple apart before it asks its arms. With this R-1310 has no case left that I know.

**3. R-1048's pairs run.** `37d1ebb46c` is turned back. With the arms of `dispatch`, `GenericBesideTwoObjectsWithin` chooses right, and `GenericBesidePairAtWiderPair` needed R-1827, which was small: where a template casts a value to a static parameter, and the instance is a tuple or an arrow type, the class loader now converts the value, as the code generator does where the type is written (`MethodInstantiater.visitTypeInsn`). That ends R-1827 (`VariableBelowVariableAtArrow`, with a pair too).

**4. The pair that R-1544 cost** (`DottedReturnsItsOwnTuple`): the Return Type Rule reads `U`, where it is one whole parameter and stands only covariantly in the result, as the tuple of fresh parameters below the other declaration's parameter types (`OverloadingOracle.openedTuples`). The least instance that takes values of the types `X` and `Y` is `U = (X, Y)`, and what lies below the result there lies below it at every other. The two functions are accepted too. So the row that `takes`' `record.md` drafts for it is not opened.

**Rows that end if the three branches and this commit land:** 1507, 1510, 1581, 1310, 1048, 1827, and of 1723 and 1331 the compiled half. 1723 stays open for walk.

## A member whose `where` clause fails

A quiet wrong answer that only the branches together can end. Compiled, a member whose own `where` clause does not hold at an instance ran there all the same, in place of the one that it overrides: `Bag[\Plain\](Plain).size()` gave `bag`, where walk gives `sized`. `members` had it as `XXXWhereBoundOverrideCompiled`.

The class plan kept the replacing member alone. Since `dispatch`, a dispatch method tests a declaration's condition, so what was missing was the inherited member beside the other one. `8b549f6073` gives the plan both, where the clause of the one can fail at an instance that has the other (`Members.leaves`, `ClassPlan.replacesAtSome`). Then they are two overloads like any others.

The two can have the same name and descriptor in the class. The slot stays the replacing member's, and the last arm calls the inherited one's code where the class of its trait has it, as a static method (`ClassPlan.Member.besideItsReplacer`).

- **Tests:** `WhereBoundOverrideCompiled`, promoted, and `WhereBoundOverrideShapes`: among overloads, below a wider parameter type, with static parameters, with a narrower return type, in a trait and in the object below it, two clauses one below the other. `programs/OverD.fss` of `members` stands as `WhereBoundOverloadsCompiled`, and passes since the two branches stand together.
- **Cost:** no class file of either library changes.
- **Of two overloads, one can be the more specific only where its clause holds,** `kind(a: V) where { V extends Shape }` over an inherited `kind(a: Shape)`. The plan compared them without the clause, so the first got no arm and the second ran, silently (the reader of `members`' third rung, finding 1). `da5ad14ad1` compares them where the clauses of both hold (`WhereBoundMemberOrderCompiled`, promoted).
- `explorations/perf-probes/members/plan-versus-table.sh` compares the plan with the checker's table of the members that run. Where the plan has both members, it can print a difference, which is then this one.

**A type assumption in generic code,** `(self asif Bag[\T\]).size()`, where nothing says whether the clause holds at `T`, ran the inherited member at every instance, silently. I found it here, and it is of `members`' third rung. It is refused now with a message (`members`, `70c4db8e7d`), until a test at the run stands in its place (`probe/together-2-asif`).

**What a member with a clause shares with R-774:** a member that comes through an `extends` entry with a clause runs at each instance on both paths, as on the base. `object B[\T\](x: T) extends { Sized, Fancy where { T extends Shows } }`, where `Fancy extends Sized` declares `size` again, gives `fancy` at `B[\Plain\]`, and `sized` is right. That is one more program for that row, not a new one.

## A functional method of a generic type as a value

`f: Holder[\Word\] -> String = told`, for `told(self): String where { T extends Shows }` in `object Holder[\T\](x: T)`, ran on the base, and `takes` refused it: a valid program lost. The base took the parameter of a clause for the method's own, and so found its argument from the arrow type. `takes` leaves it a parameter of the type, and for those the checker never looked there.

So the base had the wider gap: it refuses a functional method of a generic type as a value that has no clause, with a bound in the type's header and without one. Walk runs all of them. `7c03e6639c` ends both: `instantiatedReference` infers the type's arguments too, and the argument retry checks such a reference again. A size condition is asked at them (`unmetAtReference`), since no call fixes them any more. Tests: `FunctionalMethodAsValueCompiled`, `XXXFunctionalMethodAsValueRefused`. I searched the ledger for "as a value" and found no row of it.

## The unit tests

Every class that `build.xml`'s misc track holds, once, on `db31aa5669`: 94 classes, 691 tests, no failure, 11 minutes. Before that, on `79defb6310`, five classes were red. None was red by `takes`:

| class | by | mended |
|---|---|---|
| `ComponentStoreJUTest` | `members`, `1b706049d2` | `ea905a9c8b` |
| `NeighbourCompilesJUTest` | `members`, `acb173e41b` | `7db68516ac` |
| `GenericFinderOrderJUTest` | `members` | the test is changed, `7db68516ac` |
| `StaticChoiceJUTest` | the branches together, at the `-out` switch | `12e7179e89` |
| `RunTimeAloneJUTest` | `dispatch`, `dc77d19c1b` | `43058de2ff` |

Not among them: the classes that run the suites, and `TopLevelEnvGenJUTest` and `tools/AstJUTest`, which `build.xml` leaves out of every track.

## What was run on the way

On `0c975024fd`; its code is that of `0e8db79d6e`.

- **Both libraries** compile. Compared with the build of `d1bbbfa4ca`: of the prelude's 24 jars none differs. Of the one library's 35, five class files differ, and they are the five that `members` explains: `FortressLibrary$QQ$DefaultTraitMethods`, `List$AnyList$DefaultTraitMethods`, and the local functions of `RangeInternals` at the lines 1401, 1587 and 1609.
- **`compiler_tests/`**, 990 test files: every expected failure, each test that one of the branches added or changed, and the nearest tests of `takes`. 1269 runs. One was not as expected, `XXXFunctionalMethodWhereStaticArgument`, and it is promoted, below. **`one_library_tests/`**, 141 files, chosen in the same way: 285 runs, all as expected.
- **Under walk**, 400 programs of `tests/` in one run: every `XXX`, those that hold an object expression, those that a branch added or changed, and the walk list of `takes`. All are as expected but one, below.
- **Programs of `tests/` compiled against the one library**, 81: those that a branch changed, and the last list of `takes`. 80 run, or are refused as their `.test` says. `DottedVarargsMethodChoiceWalk` is not compiled, 'Can't compile a varargs method beside another of its name with as many parameters yet', which is R-1086.
- **The 48 programs of the two compiled folders that a branch added or changed, under walk,** against the base. 44 print the same. Two name the two declarations of the same refusal in the other order, `OperatorParameterMethods` and `OverrideOfImportedTrait`. `CoercionWhereBoundCondition` runs further, to the call `beyondShape`, where walk differs by P-59 (the report of `takes`). `XXXOverloadDottedReturnTupleInstance` is refused at load now, as the checker does (the first rung of `takes`).
- `explorations/perf-probes/members/plan-versus-table.sh`, with the three `where` tests beside the libraries: 941 types, 33,229 declarations, no difference.
- `SignatureJUTest`, `OverloadingJUTest`, `MethodSizeJUTest`, `STypesUtilJUTest`, `DeclarationChoiceJUTest`, `KeptChoiceJUTest`, `TreeCheckJUTest` and `TypeAnalyzerJUTest` pass. The count stage has 0 errors and no crash.
- **After the two merges of the readers' repairs,** on `68c7e7d1f7`: both libraries compile, with the same five class files that differ. 173 test files of `compiler_tests/`, 29 of `one_library_tests/` and 35 programs of `tests/` under walk, those that the merges changed and the nearest. All are as expected but three, which are red on `probe/members` too: `XXXCondExtendRefuseChecker`, `XXXWhereClauseMemberImplementsAbstract` and `OneLibraryRunListOfPairsEquality`. `5da53d7511` brings them alone, before the code of their rule (the condition that a member states itself).
- **Not run:** the other compiled tests, the other programs of `tests/`, `library_tests/`, `parser_tests/`, `other_compiler_tests/`, and nothing for time.

## Found beside it

- **`XXXFunctionalMethodWhereStaticArgument` runs on both branches together, and is promoted** (`FunctionalMethodWhereStaticArgument`). A functional method whose `where` clause constrains its object's static parameter, called with its own static argument written, was refused on `probe/members`. With the reading of the clause that `takes` has, it runs. So the row that `members`' `record.md` drafts for it is not opened.
- **`tests/XXXObjectExpressionImportedTraitWalk` fails or passes by what ran before it in the same JVM.** Alone it fails as it should, 'Missing value: gtag in environment', three times out of three. In the run of 400 programs it passes. The cause is not found. The gate runs its shards in one JVM each, so it can turn red there. The fault is walk's, or the harness's.
- **A functional method with varargs that a subtype declares again at the same varargs stops the compile:** `g(self, xs: ZZ32...)` in a trait `V` and in `object W extends V`, `IndexOutOfBoundsException` in `TypeSchemaAnalyzer.makeParamFromDomain`, from `OverloadSet`. It is so on `d1bbbfa4ca` too, and no ledger row has it. The third group of `dispatch` replaces that code: see below.
- **A generic method that another one replaces with another number of static parameters of its own dies at the call through the trait:** `m[\V\](u: V, w: Any)` over `m[\U, W\](u: U, w: W)`, `NoClassDefFoundError`. The reader of `takes` has the same with programs of its own (`Ro3`, `Ro4`), and `takes`' `record.md` drafts the row.
- **`NodeUtil.isTraitType`,** the team's, has no caller since `probe/members`. It says whether a type is a trait's. I left it, since that is that branch's to say.
