<!-- How the probe branches takes, members and dispatch are put together on probe/together-2, 31 December 2026: each conflict, how it was solved and why, what Git does not see, what was run, and what was found, so that a batch that lands them as rungs can do the same. By an Opus worker. -->

# The probes `takes` and `members` on one branch

## The two questions

**The two branches answer two questions, and each has one place now.** `Signature` (`scala_src/overloading/Signature.scala`) says what a declaration takes. `Members` (`scala_src/typechecker/Members.scala`) says which declarations a type has. `Members` has to compare what two methods take, to know which one replaces the other, and for that it asks `Signature`. The other way there is no question.

The branch starts at `probe/takes`, `68bf734684`, and merges `probe/members`, `2952e78c6f`. `probe/members` had merged the first rung of `takes` already (`c99bc08940`), so much was joined there.

## How a batch takes it

| commit | what |
|---|---|
| `07a473a50c` | the merge: three conflicts, and what has no caller after them |
| `1c0bca72ef` | the join that Git does not see: `Members` asks `Signature` how many values two methods take, and compares over the variables of a `where` clause |
| `b7dea03c64`, `0e8db79d6e` | the second join: an object expression in a declaration whose `where` clause introduces a variable. Test, then code |
| `0c975024fd` | the test of the first join, and an expected failure that is promoted |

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

**1. How many values two methods take.** The two branches had solved it in two ways. `takes` compared functional methods with self in its place at one type, so that a pair beside self is not two values. `members` compared without self, and counted the parameters first. The second way stands, and the count is in `Signature.takesAsMany` now. The reader of `takes` gave the reason (`163cd6891b` on `wip/read-takes`): only without self can two bodies together cover one parameter's type through its `comprises` clause. So `Signature.domainAtAnySelf` goes. When the reader's fix comes in, `AbstractMethodChecker` stands as it is here. I ran the reader's two programs on this branch, `AbstractMethodCoveredPairs` and `XXXAbstractFunctionalTwoByPair` as they stand on `34bfcfe16a`: the first runs, and the second gets the three errors that its test names.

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
