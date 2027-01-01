<!-- How the probe branches takes, members and dispatch are put together on probe/together-2, 31 December 2026 and 1 January 2027: each conflict, how it was solved and why, what Git does not see, what was run, and what was found, so that a batch that lands them as rungs can do the same. By an Opus worker. -->

# The probes `takes`, `members` and `dispatch` on one branch

`takes` and `members` were put together first, then `dispatch` came on top, then the last commit, which `takes` had left for this branch. The report has its parts in that order.

## The two questions

**The two branches answer two questions, and each has one place now.** `Signature` (`scala_src/overloading/Signature.scala`) says what a declaration takes. `Members` (`scala_src/typechecker/Members.scala`) says which declarations a type has. `Members` has to compare what two methods take, to know which one replaces the other, and for that it asks `Signature`. The other way there is no question.

The branch starts at `probe/takes`, `68bf734684`, and merges `probe/members`, `2952e78c6f`. `probe/members` had merged the first rung of `takes` already (`c99bc08940`), so much was joined there. Then the repairs of the two readers came in, by a merge of each branch (`151a472c96`, `68c7e7d1f7`).

## In which order it lands

**Taken whole, this branch needs no order.** For a batch that takes it in rungs, this is the order, by the three reports ("How a rung takes it") and by what I met here. It is also the order in which the branches came in, and I built and ran after each of the steps 1 to 4. But the repairs that came later belong to earlier steps, and with them no step was built but the whole. So the gate of such a batch is the first run of each step as it stands in this table.

| step | what | what goes with it from here |
|---|---|---|
| 1 | **`takes`,** its rungs in the order of its report. Needs nothing | nothing. What was found here and belongs there stands there in its rung: a functional method as a value, here `5781310914`, `7c03e6639c` and the last reader's `e02a2e1a0e`, `ed07711915`, `68a24dbc74`; an own method beside an inherited varargs one, here `f1cc3f3859`. It ends at `fc448065b9` |
| 2 | **`members`, the first two rungs,** up to `75384132be` on `wip/members-two-rungs`, which is `12e7179e89` and the repair at an inherited varargs method. By itself it needs nothing. In `Members.replaces` the lines of `f1cc3f3859` stand once `takes` is there | the three conflicts of `07a473a50c`, `1c0bca72ef` with its test in `0c975024fd`, and `b7dea03c64` with `0e8db79d6e` for the object expressions |
| 3 | **`dispatch`,** its rungs in the order of its report. Its third rung holds the dispatch's half of the last commit now: a dispatch tries a varargs declaration in both ways, and the overloading rules hold for that. **In one batch with step 4** | the conflicts of `db67089802` and of `56214606ec`, and the promotions of `f0392f159f`. With its third rung `3afdeff9a0`, which stands there as `83a737fd13` |
| 4 | **the static half of the last commit:** the checker chooses a varargs declaration at each of its expansions, at all values as one tuple too. Needs steps 1 and 3, and lands with step 3 | of `093f4a2720` what the next table says, with its tests `c569b53bfb`, `1af3c7fa48`; `335ef76a3c`, `9ebc5f54ef`; of `1a3fed9ef9` the calls without a value held at `Any`, `0119f72513`. In one rung, `9ebc5f54ef` above all |
| 5 | **`members`' third rung,** a member's own `where` clause, with its reader's commits, up to `d442eb38e3`. Needs steps 2, 3 and 4 | the conflicts of `d83a00d355` and `fcc32bcaa5`; `9a3ad1e352`, `8b549f6073`, `8525138d31`; `137e9fd50d`, `da5ad14ad1`; an overload under a clause that ran where its clause fails, `f16c0bd3ff`, `7e3db34342`, `78191dc19b`; the type assumption, `7432011232`, `0f888abb36`; `6255c4652c`, `417dc979cb`; `5116803e72`, `43e619acff`, `10a70ec5ec`. In one rung too |
| any | a call at a pair of an overloaded name, a fault older than the probes | `50f252b36f`, `308b5c1e3b` |

**Where the commits on varargs declarations go.** Each of them stands on this branch under the first name. `dispatch` has taken over what its dispatch needs, under the second:

| here | what | lands |
|---|---|---|
| `093f4a2720`, in `OverloadSet`, `OverloadingOracle`, `Signature` and `OverloadingChecker`; `db31aa5669`, `8493097898`, `26b3192a7e`; `d8745c59a7`; the readers' `11f6f529ea`, `9b317e9715`, `6d930ebed0`, `d67ae4d536`, `93cc09a6fc`; their tests `016a481c43`, `ca9a7ca9a0`, `97585c4fac`, `ac0c50b602`, `9564d57896`, `20f0f9e330` | the two ways in a dispatch, in the class plan and in the overloading rules | step 3, as `a8d79aa17b`, `0f0f52bb92` |
| `519add2fe2`; `a96517552a`, `e957f7f3fb` | the `()` at methods; an own method of one parameter that holds a tuple | step 3, as `d686d6e70d`, `49153d5de2`, `ee763e2656` |
| `03159e570f`, `9525c11ad9` | an operator's varargs method beside one of two parameters | step 3, as `04a6350857`, `bf7cec834e` |
| `f4c598055c`, in `OverloadingChecker` and `Members` | the overloading rules at a tuple of more values than a declaration has parameters | step 3, as `5f2e50f1e8`, `cb3bc68f8c`. Its line in `STypesUtil` goes into `Members` |
| none | the descriptor of an `Any` within a parameter type; an own functional method beside an inherited one that takes a pair | step 3, as `b11eba22c5`, `fb11173340`; of `26164a0db9`, `7859bf8b46` the test alone, since step 1 refuses the set already |
| `d211b25fe4`, `a6996e94e9`, `58b88bbbfd` | the check at one pair for a method that takes pairs beside one of type `Any`; the return type of an own varargs method in an inherited one's place | step 3, in this branch's text. The first is a fault of `probe/dispatch` too, and is not mended there. The second arises only where `Members` is there |
| `3ebf4cb17e`, `f1cc3f3859` | an own method without a varargs parameter does not stand for an inherited varargs one | each branch has it in the form of its code: step 1 `bfae482670`, `1a92433ff5`; step 2 `96beb8c27f`, `75384132be`; `dispatch` `5e0a65c4b6`, which falls away after step 1 |
| `093f4a2720`, in `DeclarationChoice`, `STypesUtil.asOneArgument`, `CodeGen`, `TreeCheck`, `MethodInstantiater`, `RTHelpers` and `Misc`; `0119f72513`; `335ef76a3c`, `9ebc5f54ef` | the choice at a call, and the cast at a tuple type in the run time | step 4 |
| `37d1ebb46c` of `takes` turned back, a part of `093f4a2720` in `OverloadingOracle.meetingInstances` and `Declared` | R-1048's pairs are accepted | step 4 |

**`9ebc5f54ef` never lands after `093f4a2720`'s static half, but with it.** Without it a call that the checker reads as one tuple keeps the tuple where the values turn out to fit one by one, and a program that was refused before runs with the wrong number of values (`READER-ORDER.md`, 1).

**Steps 3 and 4 go in one batch, with the texts of this branch. `probe/dispatch` does not land by itself.** Its overloading check has the fault that `a6996e94e9` mends here: an own `m(x: Any)` beside an inherited `m(ps: (Any, String)...)` is accepted, and one pair on one object then runs two bodies, without a word. The repair does not merge there, and nobody has written it there. Its check stands on other signatures than `takes`' `Declared`, too, so step 3 alone would be a state that nobody has built.

**One thing is worse than on `main`, known, and not mended, by the coordinator's decision:** a dotted `m[\T\](x: Object, ys: T...)` beside `m(a: Any, b: String, c: ZZ32)` (`programs/check/B5.fss`). On `main` it dies with a `VerifyError`, and here one of the two runs, without a word, though neither is the more specific. The check should refuse the set. The cause is older than the probes, `Formula.reduceOnce`, and the same set without varargs runs so on `main` too. `record.md` has the draft row.

**On `takes` and on `members` alone, so after the steps 1 and 2, `programs/check/A1.fss` stops the compiler:** a `ClassCastException` in `ClassPlan.joined` (run on `fc448065b9` and on `probe/members`, `7e0a37b0a2`). An own `m(x: Any, ys: ZZ32...): Shape` stands there in the place of an inherited `m(x: Any): Circle`. `main` refuses it with a message on the return type. There the checker of both branches accepts it. `58b88bbbfd` ends that, in the batch of the steps 3 and 4. It was not written on the two branches, by the coordinator's decision: the program does not compile on `main` either, and only the message is worse. The valid set beside it, with one return type, stops `main` with the same exception, and runs here.

**`members`' third rung is no rung before `dispatch`.** The checker then accepts programs that it refused before, and the code generator without the other steps runs some of them wrong, without a word, where `main` refuses them (`../members/READER-WHERE.md`, its verdict). It needs the arms of `dispatch`, which test a condition, and from here the class plan that keeps the inherited member (`8b549f6073`) and compares two members where the clauses of both hold (`da5ad14ad1`).

**R-1048 ends with step 4, and not before.** `takes` refuses its pairs, since the dispatch of its time ran some of them wrong, and `dispatch` refuses them too. The check that has to be there with them, of the return types at each number of values (`26b3192a7e`; `READER.md`, 1 and 2), lands with step 3.

**`3afdeff9a0` belongs to `dispatch`'s third rung,** since `RTHelpers.tuple` is wrong there alone: `put[\T\](p: (T, String))` beside `put(xs: Any...)` dies on that branch, by its report.

**What whoever lands second leaves out.** I compared the test files and the rows that each branch changes:

| of | the second leaves out |
|---|---|
| `takes` and `members` | R-1825: the row, the test `ConditionBetweenOneArgument` and the code, with `tests/XXXMutualConstraintsOverloadWalk`. They are the same two commits on both |
| `takes` and `dispatch` | R-1764: the row and the test `OneLibraryVarargsGenericMethod`. Of the code, `dispatch`'s stands, but for the stub of a generic functional method, where `58b87ac592` of `takes` stands |
| `members` and `dispatch` | R-1486: the row, and the tests `OprParamTwoObjectsOneInstance` and `OprParamThroughSubtrait`. In `OperatorParameterMethods` the cases of both stand |

**If `dispatch` lands before `takes`,** the promotion of `GenericDottedBesidePairCompiled` goes with `takes`, and so do the conflicts in `Functionals` and `SExprUtil` that `takes`' report names. If `dispatch` lands before `members`, the conflict in `ClassPlan.Member` goes with `members`. I did not build either.

## The commits here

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
| `4507eb27a2` | this report as it stood then |
| `7b2dfe3f8b` | `probe/takes` again, `6fd3d8e422`: its report alone |
| `097a478fa5` | `probe/dispatch` again, `102a79894f`: its last repairs. One conflict, below |
| `97585c4fac`, `d8745c59a7` | each of the two ways of a varargs declaration has a place of its own in a dispatch method: tests, then code |
| `d301bf167c` | `probe/together-2-asif`, `912d36f057`: a type assumption is decided where the code runs. One conflict, below |
| `fb1be3762c` | `probe/dispatch` again, `d52f9e83cc`: texts alone |
| `6255c4652c`, `417dc979cb` | a type assumption beside a varargs declaration: tests, then code |
| `73a4f065da` | the reader of the order of varargs declarations, `343765586b`: nine finds, each mended with a test (`READER-ORDER.md`). No conflict |
| `716a7e2b8c` | the last reader, `b84c53152b`: three repairs and seven draft rows (`READER-LAST.md`). No conflict. It holds the three commits on values that `takes` has too |
| `56214606ec` | `probe/dispatch` again, `0f0f52bb92`: it has the dispatch's half of the last commit now. Ten conflicts between two forms of one text, below |
| `f4c598055c`, `05394ce04f` | `probe/dispatch` again, `fb11173340` and `7859bf8b46`: the overloading rules where a tuple holds more values than a declaration has parameters. Five conflicts, below. The first of the two changes code |
| `335694d77f` | `probe/dispatch` again, `8a55c25418`: its texts |
| `dfaef3614f` | the reader of the overloading check, `f7e281407f`: two repairs (`READER-CHECK.md`). No conflict. **The last commit of code** |

The merge `07a473a50c` alone is not right: it needs `1c0bca72ef`, as the two tests below show.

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

**The conflict of `097a478fa5`,** `OverloadSet.ArmCalls.arms`: `dispatch` adds an arm to the list through `add`, which puts the two declarations without an order between them side by side. The arm for the whole tuple goes through it too.

**The conflict of `d301bf167c`,** the constructor of `OverloadSet.ArmCalls`: whether the method keeps a list of its values is asked of its turns, as here, and the first free local lies behind the descriptors of the assumed types, as on the asif branch. What Git does not see there is below, "A type assumption beside a varargs declaration".

**The conflicts of `56214606ec`.** `dispatch` took over from here what its dispatch needs, so each conflict stands between two forms of one text, and the code of this branch did not change by the merge. `Signature`, `OverloadSet` and `ClassPlan` say the same on both sides, and here they have the parts of the other probes besides: the assumed arguments, the conditions of both, `Signature.readings` of a bare type. In `OverloadingChecker` the same check stands on `Declared`, `takes`' form of a signature. The two lines of `5e0a65c4b6` in `STypesUtil` are `f1cc3f3859` in `Members`. Of five test files both sides stand.

**The conflicts of `f4c598055c` and `05394ce04f`.** `dispatch`'s worker had held random sets of declarations against the specification and found kinds of sets that the overloading check let through though no declaration was the most specific, and one valid kind that it refused. This branch had the same faults.

- `OverloadingChecker`: the repair of `cb3bc68f8c` is written on `Declared`. Each varargs declaration keeps its parameters as they are written, a dotted one of a tuple type too, and each of its expansions has that tuple's elements where the signature has them (`Declared.spread`).
- The line on `m(x: Any, ys: Any...)` beside an inherited `m(ps: (Any, Any)...)` stands in `Members.replaces`.
- Nothing of `fb11173340` is needed here. The test of an `Any` within a parameter type reads the descriptor rightly since the type assumption (`0f888abb36`).
- Nothing of `7859bf8b46` is needed either. `takes` compares two methods with the varargs parameter as it is written, and not at one value of it, so an own `m(self, x: Any, ys: String...)` does not stand for an inherited `m(self, p: (Any, String))`.

## The last commit

`takes`' report names its parts. `c569b53bfb` has the tests, `093f4a2720` the code.

**1. A varargs declaration stands for each of its expansions** (`basic/overloading.tex`, "Applicability for Functionals with Varargs and Keyword Parameters").

- The checker reads a function, too, at the expansion to the call's number of values. This ends R-1510 and R-1581, and R-1507 runs since `dispatch` (`OneLibraryVarargsExpansionOrder`).
- The expansion to one parameter takes all the values of a call as one tuple. `DeclarationChoice` tries it as a candidate of its own, unless the values fit one by one and that expansion is the more specific, as `(Any, Any)` is than `Any`. This ends the compiled half of R-1723 and R-1331's second half (`OneLibraryVarargsTakesTuple`). Walk's half stays, with `tests/XXXVarargsExpansionTakesPair`.
- **The choice stands in the tree.** The argument of such a call is a tuple expression whose only element is the one tuple (`STypesUtil.asOneArgument`). The code generator hands over the elements of a tuple expression, so it chooses nothing itself. I took this rather than a new field of the call: the tree's text form, its fingerprints and every phase between stay as they are, and `TreeCheck` holds the call against that expansion. Its cost: a phase that would drop a tuple expression around a single element would lose the choice. None does.
- Two expansions that no order tells apart make the call ambiguous, `f(x: (Any, String), ys: Any...)` with two values (`XXXOneLibraryVarargsExpansionsTie`).
- **The overloading rules hold for that expansion too** (`OverloadingChecker`, `Declared.ofOneTuple`; `XXXOneLibraryVarargsOneTupleRules`). This was not among the parts. Without it the checker would accept what then goes wrong: with `f(x: Any, ys: ZZ32...): ZZ32` beside `f(a: String, b: String): String`, a call with two `Object`s is a `ZZ32` for the checker, and the dispatch would run the second. The generic function of one parameter beside a varargs one, which `takes`' `record.md` drafts as a row, `f[\U\](x: U): U` beside `f(xs: ZZ32...): ZZ32`, is of the same kind, and `db31aa5669` refuses it as well. The check needed one repair (`8493097898`): a varargs method that is the lower by its receiver, and has the inherited method's parameters at that number, leaves no call to the pair (`OneLibraryVarargsBelowInheritedPair`).

**The two ways of a varargs declaration have two places in a dispatch method** (`97585c4fac`, `d8745c59a7`). Another declaration can stand between them. Of `f(x: Any, ys: ZZ32...)` and `f(a: Any, b: Any)`, the first takes two values one by one as `(Any, ZZ32)`, which is the more specific, and as one tuple as `Any`, which is the less specific.

- The last commit tried both ways at the place of the first. So for a pair `(3, "b")` held at `Any` the varargs declaration ran, where the base and walk run the pair. No test showed it. It was a regression of mine, and it came out only when `dispatch`'s last repairs were merged and its programs run again.
- Now `ArmCalls` has a list of turns, each a declaration and one of its ways. `OverloadingOracle.beforeTogether` says where the second way stands. `before` orders two declarations by the values one by one, where that gives an order.
- Whether a declaration can be left out of a method for another one is a different question: it must take less at every way. `OverloadingOracle.replaces` answers it, for the class plan and for the set of a call's declarations.
- Tests: `OneLibraryVarargsTakesTuple`, `between…`, and `OneLibraryVarargsBetweenImported` across two components. `programs/MixedOrder.fss` gives walk's answer in every line. `OneValueAnotherTakes.fss` of `dispatch`, which that branch leaves wrong, gives walk's answers here.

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

**A type assumption in generic code,** `(self asif Bag[\T\]).size()`, where nothing says whether the clause holds at `T`, ran the inherited member at every instance, silently. I found it here, and it is of `members`' third rung. `70c4db8e7d` refused it with a message, and since `0f888abb36` the code tests the clause where it runs (`../members/ASIF.md`).

**What a member with a clause shares with R-774:** a member that comes through an `extends` entry with a clause runs at each instance on both paths, as on the base. `object B[\T\](x: T) extends { Sized, Fancy where { T extends Shows } }`, where `Fancy extends Sized` declares `size` again, gives `fancy` at `B[\Plain\]`, and `sized` is right. That is one more program for that row, not a new one.

## A functional method of a generic type as a value

`f: Holder[\Word\] -> String = told`, for `told(self): String where { T extends Shows }` in `object Holder[\T\](x: T)`, ran on the base, and `takes` refused it: a valid program lost. The base took the parameter of a clause for the method's own, and so found its argument from the arrow type. `takes` leaves it a parameter of the type, and for those the checker never looked there.

So the base had the wider gap: it refuses a functional method of a generic type as a value that has no clause, with a bound in the type's header and without one. Walk runs all of them. `7c03e6639c` ends both: `instantiatedReference` infers the type's arguments too, and the argument retry checks such a reference again. A size condition is asked at them (`unmetAtReference`), since no call fixes them any more. Tests: `FunctionalMethodAsValueCompiled`, `XXXFunctionalMethodAsValueRefused`. I searched the ledger for "as a value" and found no row of it.

## A type assumption beside a varargs declaration

What no conflict showed when the asif branch came in.

- `f(p asif Any)`, for a pair `p`, is one value, also where a declaration that takes two values stands beside the varargs one. An assumed argument beside a pair held at `Any` chooses right too. `OneLibraryVarargsAsIf` has thirteen cases, and walk gives the same answers.
- **A dotted call at an assumed receiver was wrong, without a word:** `(O asif Takes).takes(p)`, for `takes(x: Any, ys: ZZ32...)` beside `takes(a: Any, b: Any)` and a pair held at `Any`. `CodeGen.AssumedMethod.isBelow` ordered the two by their types alone, so the varargs one ran. It asks `OverloadingOracle.replaces` now. Then the call is refused with the message that stands there for a declaration that takes its arguments together, `XXXOneLibraryAsIfVarargsMethod`. Walk runs it. It is one more program for the second draft row of `ASIF.md`.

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

## The run of everything

**On `dfaef3614f`, the last commit of code,** once, on 1 January 2027, with nothing else on the machine. No code changed after it. For each suite I compared what ran with the names and keys of its files, so none dropped out.

| what | files | tests | failed |
|---|---|---|---|
| `compiler_tests/` | 1404 `.test`, 618 of them `XXX` | 2247 | 0 |
| `one_library_tests/` | 425 `.test`, 35 of them `XXX` | 1014 | 0 |
| the unit test classes of `build.xml`'s misc track | 94 | 691 | 0 |
| walk's `tests/`, `ant testSystem` | 1216 programs, 199 of them `XXX`, and one script | 1217 | 0 |
| the three quick checks of microGPT under walk | 3 | 21 checks | 0 |
| the same, compiled against the one library | 3 | 21 checks | 0 |
| `library_tests/` | 19 `.test` | 69 | 0 |
| `other_compiler_tests/` | 13 `.test` | 105 | 0 |
| `parser_tests/` | 43 `.test`, 41 of them `XXX` | 43 | 0 |
| `SpecDataJUTest`, `ant testSpecData` | | 130 | 0 |
| `SyntaxAbstractionJUTestAll` | | 17 | 0 |

**Two unit test classes are red, here and on `d1bbbfa4ca`.** `build.xml` leaves both out of every track:

| class | here | on `d1bbbfa4ca` |
|---|---|---|
| `TopLevelEnvGenJUTest` | 10 of 10, `FileNotFoundException` | 10 of 10 |
| `tools/AstJUTest`, which writes each program as text and parses it again | 1418 of 1426 | 1396 of 1404 |

In `AstJUTest` the same files fail on both, and beside them the programs of `tests/` that the branch adds or renames.

**The class files of both libraries against `d1bbbfa4ca`.** Each one that differs is byte for byte the one of `probe/dispatch` or of `probe/members`, whose reports give the reasons ("The class files" in each). I compared with the builds in their trees:

| | prelude | one library |
|---|---|---|
| entries of the jars, and classes among them | 606, 492 | 3566, 2374 |
| as on `d1bbbfa4ca` | 576 | 3240 |
| as `dispatch` has it | 12 changed, 18 new | 294 changed, 26 new, 4 gone |
| as `members` has it | 0 | 3 changed: `FortressLibrary$QQ$DefaultTraitMethods`, `List$AnyList$DefaultTraitMethods`, and the closure of `List` at the lines 126, 21 to 46 |
| changed by both | 0 | 3: the closures of `RangeInternals` at the lines 1401, 1587 and 1609 |

So `takes`, the static half of the last commit and the last reader's repairs change no class of either library.

**Not run:** the demos, the nightly tests, `BlasJxTest`, the interpreter's suite on the compiled path, and nothing for time.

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

**On `3ac6eaf003`,** after the repairs of `dispatch`'s reader:

- `compiler_tests/`, the whole folder, 1019 files and 1358 runs, and `one_library_tests/`, 146 files and 303 runs: all as expected.
- 423 programs of `tests/` under walk, every `XXX` and those that a branch touched: all as expected.
- 116 programs of `tests/` compiled against the one library: 101 pass. Of the 15 others 12 stop with the message that the base gives. `IntMapTest` and `IntMapUplusManyEntry` I did not run on the base. They stop with the message of `IntMapSymdiffManyEntry`, which the base gives too. The fifteenth is `DottedVarargsMethodChoiceWalk`, which runs since.
- The 130 programs of the compiled folders that a branch changed, under walk, against the base: 16 differ, each for a reason that a report names. Six pass now that did not. `CoercionWhereBoundCondition` (P-59), `MethodConditionInDispatch` and `WhereBoundMethodOverloadCompiled` (R-1313) run further or say more. Four `XXX` are refused as their tests ask. Three name the two declarations of a message in the other order, or choose by R-1505.

**On `db31aa5669`:** both libraries against the base: two jars of the prelude and nine of the one library differ, for the reasons that `dispatch` and `members` give.

**On `7c03e6639c`:** 525 runs of `compiler_tests/`, 147 of `one_library_tests/`, all as expected.

**On `417dc979cb`:**

- Both libraries stand. Against `probe/dispatch` six classes of the one library differ, those that `members` explains, and none of the prelude.
- 848 tests of `compiler_tests/`, those with a varargs parameter, an arrow, `asif`, an overloading, a dispatch, a `where` clause, a condition, a value, an override, a member or a method in their name: as expected. One failed, my own new one, since the prelude has no varargs. It is in `one_library_tests/` now and passes.
- The whole of `one_library_tests/`, 998 tests: as expected.
- Ten unit test classes: `StaticChoice`, `RunTimeAlone`, `Signature`, `DeclarationChoice`, `TreeCheck`, `Overloading`, `ArmInLine`, `Entry`, `KeptChoice`, `STypesUtil`.

**After each later merge** the same list again, both libraries, the nearest tests of `compiler_tests/`, the whole of `one_library_tests/` and the ten classes, all as expected: on `73a4f065da` 847 and 1005 tests, on `56214606ec` 858 and 1009, on `f4c598055c` 860 and 1012.

**Random sets of varargs declarations with tuples,** on the code of `05394ce04f`, with `tuple_sets.py` of `dispatch`'s worker, which works out from the specification which declaration each call has to run. 240 sets, seeds 1 to 6: the checker accepts the 121 valid ones and refuses the 119 others. Of the valid ones 51 have a declaration of a trait or a function that takes one `Any`. I ran these with their values held at `Any`: 768 calls, each as worked out.

## What the record takes over

`record.md` beside this report: the rows that end, those that the other three `record.md` draft and that are not to be opened, new rows, and the facts whose text changes.

## Found beside it

- **`XXXFunctionalMethodWhereStaticArgument` runs on both branches together, and is promoted** (`FunctionalMethodWhereStaticArgument`). A functional method whose `where` clause constrains its object's static parameter, called with its own static argument written, was refused on `probe/members`. With the reading of the clause that `takes` has, it runs. So the row that `members`' `record.md` drafts for it is not opened.
- **`tests/XXXObjectExpressionImportedTraitWalk` fails or passes by what ran before it in the same JVM.** Alone it fails as it should, 'Missing value: gtag in environment', three times out of three. In the run of 400 programs it passes. The cause is not found. The gate runs its shards in one JVM each, so it can turn red there. The fault is walk's, or the harness's.
- **A functional method with varargs that a subtype declares again at the same varargs stops the compile:** `g(self, xs: ZZ32...)` in a trait `V` and in `object W extends V`, `IndexOutOfBoundsException` in `TypeSchemaAnalyzer.makeParamFromDomain`, from `OverloadSet`. It is so on `d1bbbfa4ca` too, and no ledger row has it. The third rung of `dispatch` replaced that code: on `417dc979cb` such a program runs, and as under walk `W`'s own method answers, at `W` and through `V`.
- **A generic method that another one replaces with another number of static parameters of its own dies at the call through the trait:** `m[\V\](u: V, w: Any)` over `m[\U, W\](u: U, w: W)`, `NoClassDefFoundError`. The reader of `takes` has the same with programs of its own (`Ro3`, `Ro4`), and `takes`' `record.md` drafts the row.
- **`NodeUtil.isTraitType`,** the team's, has no caller since `probe/members`. It says whether a type is a trait's. I left it, since that is that branch's to say.
- **A map display whose one pair holds two pairs is read as two entries,** on both paths: `{ a |-> b }` for `a` and `b` of the type `(String, ZZ32)`, at `opr {|->[\K, V\] xs: (K, V)... }`, gives `|xs|` 2 (`programs/MapTwoPairs.fss`). The pair `(a, b)` is taken for two values. By `basic/expressions/aggregate.tex`, "Map Expressions", it is one entry.
- **Two objects that inherit one operator method at two bounds stop the compile,** 'Two arms of a dispatch method that their order cannot tell apart': `Five[\T extends Object\]` and `Six[\T extends Any\]` below `Holds[\T, OTIMES\]` (`programs/TwoBounds.fss`). `main` does so too. R-1486 was the same at one instance. Walk stops at it as well, 'Expect all oprefs to be top level OTIMES' (the message of R-184; R-1519 is the nearest row).
- **The generic method that another one replaces with fewer static parameters** has a smaller program, `programs/OverOtherCount2.fss`. Called at the object it runs, through the trait it dies. Walk refuses the object at load.
- **Walk does not take two values as one tuple,** the open half of R-1723. Three programs more: `programs/TwoWhole.fss`, `q(3, true)` for `q(xs: (Any, Any)...)` beside `q(x: Any, ys: ZZ32...)`; `programs/AsifTuple.fss`, both arguments assumed to be an `Object`; and its load check lets a set pass that the checker refuses for that expansion. Compiled, `programs/AsifTuple2.fss`, one assumed argument and one not, is refused, 'Can't compile a dispatched call whose arguments are not all type assumptions' (R-818).
- **`Library/Map` does not compile against the one library,** on `main` either (R-1649). And `<| (1, 2) |>`, a list of one pair of numerals, stops the compile, "NaturalNumeral cannot be written" (R-1670).
- **A function expression with open parameter types is no element of a whole tuple:** the last commit does not try it there.
