<!-- The places in the code at which the seven decisions of ../REPORT.md are made today, read in main at 5e64b9da04 on 31 December 2026: numerals, the number of values, where clauses, the run time's generic arms, the kinds of static arguments, the members of a type, the reach of an import. Paths under ProjectFortress/src/com/sun/fortress/. -->

# Where the decisions are made today

All read in the code of `main` at `5e64b9da04`. "Forms" says what a place takes into account.

## How many values a call hands over (arity)

In the checker, `scala_src/`:

1. `useful/STypesUtil.scala:1140-1175`, `typeIterator`, `zipWithDomain`: pairs arguments with parameters. One argument takes the whole domain; too many are dropped (R-691).
2. `useful/STypesUtil.scala:1192`, `enoughElementsForType`: a binding of several names. No parameter of any number of values, no union (R-1713, R-1841).
3. `typechecker/impls/Functionals.scala:709`, `checkApplicableWithoutInference`: reads arguments as one value only for a domain `Any` (R-805).
4. `typechecker/impls/Functionals.scala:1751-1780`, in `preDefault`: whether a type parameter takes the arguments whole (R-1315).
5. `typechecker/DeclarationChoice.scala:211`, `inVarargs`.
6. `typechecker/CoercionOracle.scala:502`, `checkCoercionTuple`: no pair as the one value of a parameter of any number (R-1849).
7. `typechecker/OverloadingChecker.scala:1020-1135` and `:1172`, `varargsArity`, `atOneParameter`: the rules at each number of arguments.
8. `typechecker/AbstractMethodChecker.scala:194`, `domainApart`: without `self` (R-1776).
9. `useful/STypesUtil.scala:1570`, in `reachedOverloadings`: keeps the checker's set where such a parameter is there (R-1308).
10. `useful/STypesUtil.scala:2238`, in `providedAndOverridden`: whether an override has as many parameters (R-1724).

In the code generator, `compiler/`:

11. `codegen/CodeGen.java:9075`, `partitionByArgCount`: groups the declarations by their number of parameters, up to the most that one has (R-1310, R-1726).
12. `OverloadSet.java:210-251`, `VarargsExpansion`: functions without static parameters only (R-1086, R-1228).
13. `OverloadSet.java:1380-1410`, in `generateCall`: a pair as elements or as one value.
14. `codegen/ClassPlan.java:239`, `expanded`: a method's parameter of any number read for one argument (R-1810).
15. `codegen/CodeGen.java:7849`, `:7909`, `evalVarargs`, `varargsCallDispatches`.
16. `codegen/CodeGen.java:1056-1073`, an override of or by such a method: refused (R-1725).

Walk: `interpreter/evaluator/values/OverloadedFunction.java:888-896`, `expandedTo`, `expansion`; eight more places there give up with `NOT_READ` or `false` where `hasRest` holds (`:964`, `:980`, `:1029`, `:1178`, `:1206`, `:1312`, `:1346`, `:1399`). The post-batch review of climb batch 46, section 4, items 3 and 4, names five places for the pair and three for the local.

## What a numeral becomes (numeral)

Each place knows some of five forms: a numeral alone, a constant that the compiler computed, the results of an `if` or a block, a numeral inside a pair, a union of pairs.

- `typechecker/impls/Functionals.scala:1726`, `preDefault`: alone, results, pairs. Not a computed constant.
- `typechecker/DeclarationChoice.scala:677`, `numeralAttempt`: alone only (R-1705, R-1843).
- `typechecker/DeclarationChoice.scala:589`, `decideByNumerals`: alone and computed. Not results, not pairs (R-1769).
- `typechecker/STypeChecker.scala:624-790`, `foldedQuotientAt`, `foldedNegativeAt`, `roundedQuotientAt`, `placedAt`: computed, at float types (R-1452, R-1737).
- `typechecker/impls/Functionals.scala:1556-1670`, `numeralJoinInto`, `joinInto`: results and pairs.
- `typechecker/CoercionOracle.scala:291`, `:774`, the refusal of a number that does not fit; `:606` on, the table of the library's number types by name (R-1627, R-1131).
- `typechecker/impls/Misc.scala:611`, `findWinningClause`, the team's: the blocks of an `if` (R-1541); `:1102`, `:1145`, array literals.
- `compiler/desugarer/IntegerLiteralFoldingVisitor.java:227`, `written`: writes a computed constant back as operators, which the checker has to recognise again (R-956, R-1449, R-1456, R-1699, R-1375).
- Three tests of "is this a numeral": `NumeralConversion.isNumeral` (`CoercionOracle.scala:633`, by the node), `Functionals.isNumeral` (`:684`, by the type), `foldedConstant` (`STypeChecker.scala:642`).
- Walk, a second time: `interpreter/evaluator/values/Numerals.java`, `OverloadedFunction.java:3238-3530`, `LHSEvaluator.java`, `NonPrimitive.atValuesBeside`, `EvaluatorBase.inferWithCoercion`.

## Whether a condition holds (where)

Checker: `typechecker/staticenv/KindEnv.scala:65` and `:194` (what a body may assume), `:212` (which variables are bound), `:281-291` (the conditions of an `extends` entry); `useful/STypesUtil.scala:229-271` (what a call must meet), `:517` (a coercion's); `typechecker/impls/Functionals.scala:239` (sizes at a call), `:1873` (a method's condition on its object); `typechecker/CoercionOracle.scala:317` (a coercion's, sizes only: R-1752); `typechecker/TypeWellFormedChecker.scala:398-431` (a written type); `types/TypeAnalyzer.scala:944`, `:999`, `:1037` (a type's parents, a listed type's variables); `typechecker/OverloadingChecker.scala:651`, `:713`, `:1611`.

Walk: `BuildEnvironments.processWhereClauses` (`:1056`); `EvalType.checkConditions` (`:229`), sizes, called from three places; `OverloadedFunction.java:2011`, `:2644` (a declaration with a clause is passed over); `SingleFcn.java`, `Constructor.genericKey` (the clause is not read: R-1394).

Compiled code: sizes at a type's instance (`NamingCzar.addSizeConditions`, called at `CodeGen.java:5172` and `:5760`). The dispatch, `OverloadSet.generateCall`, asks no condition (R-1587, R-1821).

`nodes_util/SizeConditions.java` is one evaluator for sizes on both paths. There is none for `T extends U`.

## At which static arguments a generic declaration runs (arm, walkinfer)

The same question has three engines: the checker's (`typechecker/Formula.scala`, `Functionals.scala:279` and `:476`), walk's (`EvaluatorBase.java`, `inferWithCoercion`, `inferByUnification`), and the dispatch method's, which the code generator writes out as bytecode for each arm (`OverloadSet.generateCall`, `:1337-1830`). The third one reads the values alone. It takes no expected type (R-538, R-699), no two places of different types (R-1437), no condition, no operator.

## What a static argument is (kind)

Types are handled at each place, sizes at most, operators and booleans at few. The gaps:

- booleans: `TypeAnalyzer.scala:599` (R-406), `KindEnv.scala:212` (R-1282), `SizeConditions.java:75` (R-1538), `OverloadSet.java:1122` (R-1845), `CodeGen.forVarRef` (R-1844), `CodeGen.java:6488`, `:6515`, `:6646`;
- operators: `OverloadSet.java:1085-1125` (R-1568), `:1877` (R-1749), `FreeVarTypes.java` (R-1763), `STypesUtil.gatherMethods` (R-1569), `AbstractMethodChecker.scala:104` (R-1243), `ExprDisambiguator.scala:1075` (R-1520, R-1644); walk's `FTypeOpr.unifyStaticArg` (R-1367), `Evaluator.getOp` (R-1519);
- sizes: `CodeGen.mentionsTypeVariable` (`:8087`, R-1754).

## What a type gives its values (members)

- A call on a value: `typechecker/impls/Common.scala:46-83`, `findMethodsInTraitHierarchy`, `traitTypesCallable`, over `STypesUtil.commonInheritedMethods` (`:2439`).
- A name in a body: `STypesUtil.exprProvidedMembers` (`:2562`), `exprInheritedMethods` (`:2498`).
- The rules of overloading: `STypesUtil.providedAndOverridden` (`:2140`), over `gatherMethods` (`:2093`).
- An object expression: `STypesUtil.allMethodsOfObjectExpr` (`:2359`).
- After the choice, once more: `DeclarationChoice.decideByOverride` (`:512`), which drops an overridden declaration only where the overriding one ties with it (R-1817), and compares trait names as text (R-1760).

## What an import brings in (scope)

`architecture-debt-2026-12-22/evidence/phases.md`, item 7, lists seven places. Read again: `compiler/disambiguator/TopLevelEnv.java:324-470`, `OverloadingChecker.scala:343-510`, and walk's `BuildTopLevelEnvironments.java:179`, which adds an import's declaration as already checked. Three of the 21 rows are one rule in `TopLevelEnv`, that all names offered are joined: R-1659, R-1777, R-1778.

## When a variable at the top level gets its value (toplevel)

One decision: the code generator puts each initializer into the start of a class (`CodeGen.java:6712-6724` for a variable, the object's own class for an object), and the JVM runs it at the first read. R-313, R-1011, R-1344 and R-1751 follow from it. R-1345 has no such class at all.
