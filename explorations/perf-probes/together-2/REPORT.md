<!-- How the probe branches takes, members and dispatch are put together on probe/together-2, 31 December 2026: each conflict, how it was solved and why, what Git does not see, what was run, and what was found, so that a batch that lands them as rungs can do the same. By an Opus worker. -->

# The probes `takes` and `members` on one branch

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

The merge alone is not right: it needs `1c0bca72ef`, as the two tests below show. In a batch, the rung that lands second takes both commits.

## The conflicts

| file | which side stands | why |
|---|---|---|
| `AbstractMethodChecker.scala` | `members` | It asks `Members` for an object's methods and their parameters. The reading of a method's parameters that `takes` had changed here, `domainApart`, does the same as `Members.parameters`, so it goes. So do the methods for object expressions, which are declared objects now |
| `OverloadingChecker.scala`, `toFunctionalMethodArrows` | `members` | Which abstract declaration is implemented comes from `Members`. `implemented` and `paramsWithoutSelf` go. What `takes` says of a declaration's arrow and its self, `Declared`, stands on both sides |
| `STypesUtil.scala`, `commonInheritedMethods` | `members`: it goes | Its callers ask `Members` |
| `STypesUtil.scala`, `instantiateMethodApart` | both | public, as in `members`, whose table calls it; its body is that of `takes`, which renames the variables of a `where` clause apart too |

**What has no caller after the merge goes:** `Signature.atOneVararg`, whose last callers were the listings that `Members` replaces, and `STypesUtil.makeArrowWithoutSelfFromFunctional`. The second is the team's. What it was for, the parameter types without self, lives on in `Signature.domainWithoutSelf`, and the comment in `OverloadingOracle` that named it names that now. `NodeUtil.isTraitType`, the team's too, lost its callers on `probe/members` itself. I left it, since that is not of this join.

R-1825's two commits stand on both branches, and Git merged them as one.

## What Git does not see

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

## What was run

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
