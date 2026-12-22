<!-- The technical debt of the compiled path's type checker (`scala_src/`: typechecker, types, useful, overloading, and what later phases read from it): ten findings ranked by worth, each with its cost, the design proposed, its steps, its size and whether the unboxing work needs it first; then what is sound, what is dead, and nine defects seen while reading. Written on 2026-12-22 by a review worker at the curator's ask, before the next batches are planned, from the code of `main` at `70ca26b27f`. Nothing was built or run: a cost is marked as measured (by an earlier report, cited), read in the code, or judged. Paths without a prefix are under `ProjectFortress/src/com/sun/fortress/`, and Scala files are named by their place under `scala_src/`. -->

# The type checker: what makes it hard to change

## 0. In short

The checker's rules are in good shape. Subtyping, exclusion, specificity and the constraint solver each have one home. What surrounds them does not. Since the revival began to fix code (tag `sealed-tree`), the four folders grew by 7,820 lines and lost 996. The growth went into five files: `impls/Functionals.scala` from 886 lines to 2,749, `STypesUtil.scala` from 1,961 to 2,699, `OverloadingChecker.scala` from 637 to 1,566, `CoercionOracle.scala` from 365 to 867, `TypeAnalyzer.scala` from 799 to 1,183. The gap ledger holds 371 rows of the class "(checker)", 220 of them fixed.

Three things are missing, and most fixes had to work around one of them:

- **a result**: the checked tree does not say which declaration a call chose, nor the type of every name (finding 1);
- **a line between checked and unchecked**: the checker checks its own output again (finding 2);
- **a value for a declaration**: a signature at an instance, and the list of members that a type provides, are rebuilt by each rule that needs them (findings 4 and 5).

| | finding | size, rungs | risk | the unboxing work |
|---|---|---|---|---|
| 1 | the checked tree does not record what the checker decided | 2 | low | **needs it**: before C2a and C3 |
| 2 | the checker checks trees that it has already checked | 1.5 to 2 | medium | gains |
| 3 | the choice of a call's declaration is one method of 409 lines | 1 to 1.5 | low | gains |
| 4 | what a type provides is computed in eight ways | 2.5 to 3 | medium | gains, before L3a |
| 5 | a declaration's signature is rebuilt by each reader | 2 | medium | can do without |
| 6 | converting an expression at a place is written place by place | 1.5 | medium | gains |
| 7 | types are syntax nodes, and the memos rest on a hand-kept counter | 0.25, 1, then 2 or more | low, medium, high | can do without |
| 8 | the library's number types are known by bare name | 0.5, inside C1 | low | **needs it**, with C1 |
| 9 | the pipeline stops early, and no stage can be asked for alone | 0.5 to 1 | low | can do without |
| 10 | an object expression has no name | 1.5 | medium | can do without |

Sizes and risks are my judgement. Finding 4 needs finding 5's signature, and finding 2 is easier after finding 3.

Two smaller jobs come before all of them, together about half a rung: delete the dead code (section 3), and fix the defects of section 4 that have a one-line cause.

## 1. The findings

### 1. The checked tree does not record what the checker decided

**What is wrong.** The checker chooses one declaration for each call, and then drops it. The tree keeps arrow types and lists of overloadings. So each later phase finds the declaration again, by comparing rendered signatures.

- The choice itself does not know the declaration of a plain function call. `impls/Functionals.scala:2251` and `:2256` build every candidate with no index entry, and the team's comment says so: `PreAppCandidate(arrow, Some(ov), None) //DRC break here, None is wrong`. Where a rule needs the declaration, `selfDeclaration` (`:1286`) looks for the trait's method whose source position equals the candidate's.
- A dotted call does know it. `checkMethodInvocation` (`:2371`) takes `bestFnl`, makes a schema from it, and drops it.
- The code generator then searches: `genericMethodFinderName` (`compiler/codegen/CodeGen.java:3939`) renders the name of every method of the receiver until one equals the call's; `resolveMethodAndSignature` (`:2467`), `intersectionMethodOwner` (`:9049`), `typeVariableMethodOwner` (`:9088`) and `OverloadSet.memberWithSignature` do the like. `codegen.md` in this folder lists the sites from that side.
- A `typecase` clause's name has no type in the tree: the node is `TypecaseClause(Option<Id> name, TypeOrPattern matchType, Block body)` (`ProjectFortress/astgen/Fortress.ast:1668`). The checker types the name as the meet of the guard and the selector's type. The code generator stores it at the guard's type.
- The recorded type of an expression is not always in normal form. A `typecase` alone gets a raw union (`impls/Misc.scala:729`): an arm of `RR64` beside an arm that throws gives the union of `RR64` and `Bottom`, where an `if` gives `RR64`. `CodeGen.castToTypeBelow` has a loop that repairs this for one use.

**The cost.**
- R-1067, open: a clause's name at the guard's type fails the JVM's verification.
- R-1492 and R-1306: a generic call never reaches another owner's more specific declaration. The probe found that the set a call dispatches over "is decided in four places in two layers" (`compile-ladder/plan-42/probes/c6-mechanism/REPORT.md`, section 1; read in the code there, its effect shown by runs).
- R-996, fixed: two compiles of one source could write different classes, a generic call's finder among the causes, since that search took the first match of a hashed set.
- The unboxing rules fire "wherever a static type fixes the representation" (P-191). By reading: a `typecase` of `RR64` with a throwing arm would be boxed, and each new rule would need its own repair loop.

**The design.** After the checker, three things hold, and one pass asserts them:
- every expression has a type, in normal form, with no inference variable;
- every name that a pattern or a clause binds has its type in the tree;
- every call names its chosen declaration, its static arguments, and the declarations that it may dispatch to.

A declaration's identity exists already: the unambiguous name, under which the index files each function (`ExportChecker.scala`, the comment at `isDeclarationName`).

**The steps.**
1. The asserting pass, in place of `STypesUtil.assertAfterTypeChecking`, first only counting. The two libraries and the test programs show what is missing. (0.5)
2. The types: the `typecase`'s normal form, and the names' types in the tree. Closes R-1067. (0.5)
3. The chosen declaration on `FunctionalRef`, `MethodInvocation` and `FieldRef`; then the code generator's searches read it, one at a time, each proved by the byte oracle that K1 and K2 used. (1)

**The optimization work** needs steps 1 and 2 before C2a, which reads static types at every operand and local, and step 3 before C3. Where every argument's static type is a leaf type, the declaration that the checker chose is in the normal case the one that the dispatch would choose, so C3 can check its choice function against it.

### 2. The checker checks trees that it has already checked

**What is wrong.** To try a reading of an expression, the checker builds a new node around operands that it has checked, and runs the whole check on it. Nothing marks a node as checked: `checkExpr` returns only coercions and dummy expressions as they are (`impls/Misc.scala`, the last two cases). So the check runs on its own output.

```
val checkedExprs = exprs.map(checkExpr)                       // Operators.scala, a loose juxtaposition
...
tryChecker.tryCheckExpr(multiOp).map { plain =>               // the operands a second time
  if (expected.isEmpty) plain
  else tryChecker.tryCheckExpr(multiOp, expected).getOrElse(plain) }   // a third time
```

- The same shape is in the tight juxtaposition, the repeated operator, the reduction (`reductionApplication`, `Functionals.scala:833`) and the subscript assignment. There are 21 places that make a trial checker. In a tight juxtaposition, `isFunctionItem` checks every item once more, at each pass over the items.
- After the checker, the `case` desugarer calls it again (`compiler/desugarer/CaseExprDesugarer.java:101`), with the component's checker, outside the scope of the function that holds the `case`. Its comment: "This may be a bad assumption."
- On every refusal, `STypeChecker.scala:559-560` checks the expression twice more and drops both results: "Repeat calculation for debugging".

**The cost.**
- Wrong answers. The first check writes the inferred static arguments into the tree; the second reads them as written by the programmer. The C6 probe measured it: "a loose juxtaposition checks its operands twice, and the second check reads the inferred static arguments as written and drops the plain declarations again". Run 4's rung C6 patches this one case.
- R-1480, open: the `case` desugarer's second check stops the compiler at 'T is not in the kind env'.
- R-1370, open and not traced: a call compiles when it is bound to a variable first, and is refused as an operand. It fits this cause.
- `retypable` and `writesStaticArgs` (`Functionals.scala:1599`, `:1613`) exist to guess whether static arguments were inferred.
- Time. By reading, each level of nesting multiplies the work below it by two or three. No run has counted it. The probe of the slowdown can add one counter: checks per source expression.

**The design.** An expression is checked once. The choice of a declaration takes operands that are already typed, and the few that must wait for a type: a function expression, a numeral, a reference to a generic function. A trial works on those types, not on the tree. `checkExpr` on a typed node is an internal error.

`typedApplicationOfChecked` (`:1115`) already takes checked arguments, so the entry point exists.

**The steps.**
1. Delete the two debugging repeats. Add the counter.
2. The juxtapositions and the repeated operator call the choice with their typed operands. (0.75)
3. The reduction, the subscript assignment, the function expression applied where it stands. (0.5)
4. The `case` desugarer builds typed nodes, and the assertion goes in. (0.5)

The risk is medium. A numeral takes its type from the second look, so finding 6's one function should exist by step 2. The count and distance stages compare every verdict on the library before and after.

### 3. The choice of a call's declaration is one method of 409 lines

**What is wrong.** `typedApplicationOfChecked` (`impls/Functionals.scala:1115-1523`) holds about forty local functions: four attempts in order, the ranking, five rules for ties, the override rule, the numerals' second chance, and the error messages. The functions share their variables by closure. It signals errors while it decides, so a caller that wants only the answer makes a checker whose error log throws. No unit test can call it, though the solver and the type schemas below it have JUnit tests.

`CoercionOracle.checkCoercionTrait` (`:334`) carries its own version of "the most specific, else a covered tie, else ambiguous".

**The cost.** This is where fixes come back most: 32 commits since 17 September changed these lines or the lines that they came from (`git log -L`, an indication and not an exact count). About 30 checker rows speak of ties and most specific declarations; about 20 are open.

**The design.** A module of its own. In: the candidates' signatures, the arguments' types and the expected type. Out, as a value: the chosen declaration with its static arguments and converted arguments, or no applicable declaration, or a tie with its members, or a size that nothing fixes. It signals nothing. The checker turns the value into a message.

**The steps.** Move the code as it is, proved by equal class files and equal tables. Then return the value in place of signalling. Then cut it into applicability, attempts and choice, and give the coercions the same choice. Then unit tests on small sets of signatures.

**The optimization work** can do without it, but C3's "one choice function" is far easier to hold against a module than against a closure nest.

### 4. What a type provides is computed in eight ways

**What is wrong.** "Which members does this type have, and which inherited ones does a declaration of its own keep out?" is asked in nine places, and eight of them answer it their own way. The first four rows gather the supertypes' methods by one function, `gatherMethods`, and then filter them by rules of their own. The others also walk the supertypes themselves.

| where, in `useful/STypesUtil.scala` | who asks |
|---|---|
| `providedAndOverridden` (`:1944`) | the overloading and abstract-method checks |
| `allMethodsNotReplaced` (`:2039`) | the code generator's forwarders |
| `overriddenNotProvided` (`:2075`), built on the first row | the code generator's overrides |
| `removeIdenticallyCoveredMethods` (`:1831`) | the code generator, in two places |
| `inheritedMethods` (`:1645`), 140 lines | the object expression's functional methods |
| `commonInheritedMethods` (`:2258`), which keeps overridden ones | the candidates of a dotted call, and the names in a body's scope |
| `exprInheritedMethods` (`:2317`), `exprProvidedMembers` (`:2382`) | name binding |
| `implemented`, twice (`typechecker/OverloadingChecker.scala:158`, `:186`) | the top-level overloading check |
| `overrides`, `inherits`, `selfDeclaration` (`impls/Functionals.scala:1256-1304`) | the tie rule of a call |

The last one exists because the sixth keeps overridden methods. The call then has two candidates where the type provides one, and a rule must remove one again.

**The cost.** 37 rows match "inherit", "override" or "abstract method", 24 of them fixed. Many are one defect found in one walk after another: R-570, R-572, R-610, R-727, R-734, R-1073, R-1097, R-1108, R-1302, R-1382, R-1494, R-1534. R-694, R-1407 and R-1583 are open, and all three are a call that still sees an overridden or implemented declaration, the last one a functional method's.

**The design.** One member table for each type, made once and kept by the trait table. An entry holds the declaration, its signature at the type's instance (finding 5), the type that declares it, its kind, and its standing: own, inherited, overridden by which, or present only under which condition. Every reader above filters this table. A call's candidates are the provided members, so the tie rule for overrides goes away.

Name binding runs before types are known. It can share the walk, not the comparison of types.

**The steps.** The table, read first by the two checks (1). The dotted call's candidates, which should close R-694 and R-1407 (0.5). The code generator's three queries, by the byte oracle; this is the checker's half of the architecture review's N1, "one method plan per class" (1). Then delete `inheritedMethods` and `removeIdenticallyCoveredMethods`.

**The optimization work** gains: C2a and L3a add a second entry to every forwarder, and a forwarder that one walk misses is an `AbstractMethodError`.

### 5. A declaration's signature is rebuilt by each reader

**What is wrong.** A signature at an instance has five parts that are easy to get wrong: the static parameters with their `where` bounds, the varargs parameter, the position of `self`, the type at which `self` is read, and the substitution of the type's arguments. Twelve functions assemble some of these:

- in `STypesUtil`: `makeArrowFromFunctional` (`:180`) with four wrappers, `paramsWithoutSelfApart`, `fullyReplacedMethodDomain`, `paramTySchemaWithoutSelf` ("TODO: Remove this"), `paramTypeWithoutSelf`;
- in `OverloadingChecker`: `toFunctionArrows`, `toFunctionalMethodArrows`, `toMethodArrows`, `withDeclaredReceiver`, `paramsWithoutSelf`;
- `AbstractMethodChecker.domainApart`, and `declaredOf` in the choice of a call.

The result is passed as a bare triple, `(ArrowType, Option[Int], Option[JavaFunctional])`, on 51 lines of `OverloadingChecker.scala`. What does not fit the triple is kept beside it in two maps keyed by object identity: `exclusionArrows` and `declaredArrows`.

Substitution does not protect names. `StaticTypeReplacer` and `replaceStaticParams` let an argument's name be captured, so five functions rename apart first, each in its own way: `ownStaticParamsApart` (`OverloadingChecker.scala:314`), `domainApart`, and in `STypesUtil` `paramsWithoutSelfApart`, `instantiateMethodApart` and `renameStaticParamsApart`.

**The cost.**
- Name capture was found and fixed five times: R-561, R-563, R-625, R-627, and the functional methods of `cd55a35733`.
- The rule that a `where` clause bounds a parameter (P-151) is written three times: in `makeArrowFromFunctional`, in `OverloadingChecker.boundedStaticParameters` (`:1547`), and in `KindEnv.constraintBounds`.
- Varargs in overloading took three commits for R-1485 (`c39d3ee3f5`, `797e4a7763`, `b1767ebc6a`), then another rung (`53f6f57e8d`).
- F-43 records that the overloading memo's key does not hold what `exclusionArrows` adds. No run has shown a wrong hit.

**The design.** A `Signature` value: the declaration, its own static parameters with their bounds and size conditions, the receiver or `self` position, the plain parameter types, the varargs type, the result. It has one operation, `at(instance)`, which renames apart always. How `self` is read (declared, plain, or met with its bound) and how varargs are read at n arguments are methods of it, not maps and not copies.

**The steps.** The type with `at`, used first by the abstract-method check (0.5); the overloading check, whose two maps go away (1); the call's candidates and `STypesUtil`'s builders (0.5). The count and distance tables must not change. The risk is medium, since 26 commits have shaped `OverloadingChecker` and each has a case to keep.

### 6. Converting an expression at a place is written place by place

**What is wrong.** A numeral takes its type from where it stands. "Put this expression at type T" is therefore a question that every place asks. The answer is a chain: a subtype as it is, a join branch by branch, a coercion, the numeral's default, a folded quotient, a folded negative, an array literal. The chain is written out at each place, with different links:

- `STypeChecker.scala:545-551`, a declared type;
- `Functionals.scala:602-604` and `:697-700`, the arguments of a call, with and without static parameters;
- `Misc.scala:595`, the branches of an `if`; `:894`, an array's one element; `:1072`, a numeral; `:1121`, an array's elements;
- `Functionals.scala:1973-1977`, a tuple in a join; `CoercionOracle.scala:205-210`, a tuple in a coercion.

"Which expressions give this expression's value?" is written four more times: `resultLeaves` (`Functionals.scala:1871`), `joinInto` (`:1905`), `tupleJoin` (`:1801`), `outOfRangeAt` (`CoercionOracle.scala:699`). They differ already. `tupleJoin` has no case for a `typecase` or a `label`. `outOfRangeAt` skips a `try` that has a `finally` clause.

**The cost.** Of 45 checker rows about numerals, at least 20 are "at this place, or in this form, the numeral was not converted", found one place at a time: R-963, R-1060, R-1074, R-1075, R-1151, R-1295, R-1316, R-1324 to R-1327, R-1334, R-1373, R-1374, R-1378, R-1380, R-1381, R-1416, fixed; R-1375, R-1444 and R-1541, open. An audit of the numerals' places and about ten rungs went into them.

**The design.** One function, `place(expression, type)`, gives the converted expression or the reason why there is none. One function gives an expression's result positions and rebuilds it with new ones; `place` uses it, and so does every other traversal. A place in the checker then holds one call.

**The steps.** The result positions as one function, with the four traversals on it (0.5). `place`, first at the two call sites that are nearly equal, then at the declared types, then in arrays and tuples, each verdict change named and tested (1).

**The optimization work** gains: a constant becomes a bare `double` only where the checker typed it at `RR64`.

### 7. Types are syntax nodes, and the memos rest on a hand-kept counter

**What is wrong.** Three things, from cheap to expensive.

*The memo rule.* A subtype answer may be shared between analyzers only if its computation did not read the environment. The code notes each read by hand: `traits.readContext()` stands at 15 places in `TypeAnalyzer.scala`, four of them beside a direct read such as `{ traits.readContext(); env.staticParam(w.getName).isEmpty }`. A new rule that reads `env` and forgets the call compiles, passes its tests, and gives answers that depend on what was asked before. There are 19 memo tables and 14 switches for them.

*Types and schemas.* A generic function's type carries its static parameters in a field that every type has. The team wrote in `types/TypeSchemaAnalyzer.scala:45`: "The biggest weakness of this implementation is that we do not syntactically distinguish types and type schema. [...] fixing this would be a high priority." When a schema is passed where a type is meant, its parameters are free, and the checker stops with 'T is not in the kind env'. Nine checker rows name the kind environment in their claim, among them R-557, R-756, R-789, R-1010, R-1046 and R-1239.

*Types as nodes.* A type is a node of the syntax tree, with a source position, walked by the generic tree walker and compared by structure. No type is kept in normal form, so each question normalizes again.

**The cost.** Measured on the library by an earlier probe (`perf-probes/checker-speed-2/REPORT.md`, section 2.3), on the code of that time: 753 million calls of the normalizer and 231 million subtype questions for one component, most of them answered from a memo, and 215,000 analyzers made for it and its apis. Three commits since then and before each bought time with more memos (`d28cf74d09`, `3c67d5204b`, `ee6bfcb8d4`). The present slowdown is another worker's question, and I leave its cause to that report.

**The design and the steps.**
1. The environment is private to one small class, and each of its reads counts itself. The 15 calls go. (0.25, low risk, worth doing now)
2. A `Schema` type: static parameters, conditions, and a body that is a type. The schema analyzer takes schemas and the type analyzer takes types, so the compiler finds the mix-ups. (1, medium; finding 5's `Signature` is its first user)
3. A type of the checker's own, normalized when it is made and shared, so that equality is identity. This touches every file. It should wait for the slowdown probe's numbers. (2 or more, high)

### 8. The library's number types are known by bare name

**What is wrong.** `NumeralConversion` (`typechecker/CoercionOracle.scala:550`) holds the number types' names as strings, 28 of them, and what each can do: which are bounded, which hold a fraction, which are exact to 53 or 24 bits. One entry is knowledge of representation: `signedConstant` answers whether a type is one "whose constant the code generator writes with its sign, as a JVM value". `KindEnv`, `STypeChecker` and `Functionals` hold ten more strings. The set of library apis is written twice (`CoercionOracle.scala:670`, `TypeWellFormedChecker.scala:83`).

Two lookups go by text alone. `TraitTable.lookUpTypeCons` searches four apis by name, three of them the prelude's, for a type whose name has no api ("A terrible search hack", `:83`). `declaredTypeCons` is section 4's first defect.

**The cost.** Each new number type edits this object; the four small integers did (`e143d45f00`). Run 4's rung N makes the ranges one table and leaves the names. The architecture review's eleven places do not count the checker, so C1 as planned would leave a twelfth.

**The design.** C1's table answers these questions too, on its compile-time side: the kind, the bits, the range, whether a constant is written with its sign. The checker asks it by a type's qualified name. The default type of a numeral stays the checker's, since it is a rule of the language.

**The steps.** Widen C1 by this place, half a rung. At the switch-over, delete the search with the prelude.

### 9. The pipeline stops early, and no stage can be asked for alone

**What is wrong.** `StaticChecker.checkCompilationUnit` (`compiler/StaticChecker.java`) is one method of about 150 lines that runs nine stages in a fixed order. It returns at five points once an error exists. A stage cannot be asked for alone. The checks each build their own trait table and analyzer, four for one component, so their memos are not shared.

**The cost.**
- A programmer fixes type errors, and only then learns of an invalid overloading (F-42).
- A call's tie is an error only if a later stage finds nothing, so errors are "held" and moved past the return by hand (R-1285, fixed; R-1286, open).
- The gate's count and distance stages cannot use the class. They compile patched copies of it: one is a 358-line copy in `coordinator/tools/checker-count/shadow-src`, the other is made by replacing text at anchors. The copies go stale without a sign, and had to be refreshed by hand, once as a gate's repair (`2d3e3c6d0d`).

**The design.** A list of stages, each with its name and the stages whose success it needs, over one shared trait table. The driver runs every stage whose needs are met and reports all errors by stage. The gate's tools ask the driver for the list.

**The steps.** The list with today's stops as its needs, so that nothing changes; the two tools on it, their copies deleted; then the needs relaxed one at a time, each with its test.

### 10. An object expression has no name

**What is wrong.** `object extends T ... end` as an expression is not in the trait table. So every check of objects is written a second time for it or leaves it out. The team's comment: "the eventual plan is to lift all object expressions to become top-level objects with generated names" (`AbstractMethodChecker.scala:219`). That check runs its search and then does nothing, its error commented out (`:229`).

**The cost.** R-570, R-1097, R-1108 and R-1350 fixed by a second path in the checker; R-1303 and R-1312 open; and the code generator cannot compile one at all (R-375).

**The design.** The team's plan: before the checker, lift each object expression to an object with a generated name, whose value parameters are the variables that it captures. The checks and the code generator then need no case for it. This crosses into the phases' area, whose worker should judge the place.

**The steps.** The index under a generated name first, so that the checks' second paths go (0.5). Then the lifting (1). The risk is in captured mutable variables and in static parameters of the declarations around.

## 2. What is sound and should be left alone

- **The rules in `TypeAnalyzer`**: `pSubInner` and `pExcInner` follow the papers case by case, one place each. The memos added around them changed no answer, by their rungs' comparisons.
- **One specificity relation**: `OverloadingOracle.lteq` serves the checker, the coercions, the export cover and the code generator. `PartialOrder` replaced the sorts.
- **The constraint solver** (`Formula.scala`), apart from defect 7 below, with its JUnit tests.
- **The expected type passed down** as an optional type, and the two environments, which are never changed in place.
- **`checkDottedCall`**, run 1's one path for methods, getters and setters. It did its whole job. Only a dead arm is left beside it (section 3).
- **The size conditions** in `SizeConditions`, one place since run 1. The checker still asks them in two functions of the same three steps, `unmetCondition` (`Functionals.scala:235`) and `whereHolds` (`CoercionOracle.scala:268`); run 4's rung Z4 has them.
- **The export check's comparison functions** (`ExportChecker.scala:543-1140`): long, plain, and rarely wrong.
- **The generated extractors and walker.**

## 3. Dead code

The search: every `def` of `scala_src` against every word of the Java, Scala and grammar files under `ProjectFortress/src`, `src-one` and `astgen`, comments and strings removed. Fortress source cannot name these functions.

**No caller at all:**
- `scala_src/overloading/OverloadingChecker.scala`, whole, 157 lines: a second class of the same name as the real one, its rules empty lists. `grep -rn "overloading.OverloadingChecker"` prints nothing.
- `useful/KindEnvWalker.scala`, whole, 55 lines.
- `StaticTypeReplacer.argsMatchParams`, about 110 lines of Java. With it goes `typechecker/ConstraintFormula.scala`, 319 lines, the solver before `Formula`, which nothing else uses but its own test, `ConstraintJUTest`, 204 lines.
- `OverloadingOracle.compare` with `narrows`, `shadows` and `overloads`, about 55 lines, and about 80 lines of commented-out rules in that file.
- `STypesUtil`: `oldInheritedMethods` (it returns `null`), `addLhsTypes`, `makeLhsType`. `TypeAnalyzer`: `anyExclude`, `removeSelfAsSubtype`. `CoercionOracle.mostSpecific`. `Functionals.noApplicableFunctions`. `STypeChecker`: `equivalentTypes`, `getModsFromName`, `getFnIndicesFromName`. `SExprUtil`: `addSpan`, `haveTypesOrUncheckable`. `SNodeUtil.alphaRenameHeader`. `AbstractMethodChecker`'s two `trace` functions.

**Runs, and does nothing useful:**
- `AbstractMethodChecker.checkObjectExpression` (`:220`), a whole gathering of methods for a commented-out error.
- `ExportChecker.scala:292-309`: five more computations of the cover for each missing declaration, "because Scala does not play nice with the Eclipse debugger".
- `TypeError.b0` to `b5`, empty methods for a debugger, and their 13 calls.
- Five `println` lines that a refused object prints to the user before the error (`AbstractMethodChecker.scala:108-113`).

**Not reached, by reading the desugarers that run before the checker.** An assertion over one run of the suites should confirm it before the deletion, about 150 lines:
- the checker's cases for a subscript expression (`Functionals.scala:2402`, `Operators.scala:506`), a compound and a tuple assignment (`:557`, `:600`): `AssignmentAndSubscriptDesugarer` rewrites them;
- its case for `for` with its generators (`Misc.scala:651`, `handleGens`): `PreDisambiguationDesugaringVisitor.forFor` rewrites it;
- its case for a chained comparison, a `bug` over 40 commented-out lines (`Operators.scala:431`).

## 4. Defects seen while reading; no run shows them

None has an open row in the gap ledger, by the searches that I made. Each needs its test first.

1. **A type compared through another type of the same name.** `TypeAnalyzer.scala:268` finds the variance of `C[\A\] <: C[\B\]` through `declaredTypeCons(traitId_1.getText())`: the first trait of that text among the unit and every loaded api, in a hashed order. The case's own guard has just looked the type up properly. If the one found has fewer static parameters, `zip` drops the rest, and two different instances compare as equal. The fix is to use the index already in hand.
2. **Two exported apis that declare the same function pass the check that should refuse them.** In `ExportChecker.scala:127-207`, the names of an api are recorded only inside `if (already recorded)`, so never, for variables, functions, `opr` parameters, dimensions and units. Only types have the right braces, and only types are tested (`compiler_tests/XXX1i`).
3. **A second exported api's error lists the first one's declarations.** `missingDecls`, `wrongDecls` and `multipleDecls` are set before the loop over the exported apis (`:98-100`) and never emptied in it.
4. **A variance error is reported again for every later component.** `VarianceChecker.scala:48` keeps its errors in a list of the singleton object, which nothing empties, so it lives as long as the JVM. No test refuses a program by this check.
5. **An implication between operator constraints is tested backwards.** `Formula.scala:259` reads `forall(ps, os, ...)` where the lines for types and sizes read left before right. Dropping the weaker of two alternatives (`maximalCFormulas`) can then drop the wrong one.
6. **A guard that disarms itself.** `Formula.scala:307-313` counts a depth in a field and stops at exactly 10. An error thrown on the way leaves the count raised.
7. **Inference takes the first alternative that solves** (`Formula.scala:567`), in the order of a set. R-1491 was closed for calls with an overloaded function value. The root stands for the other alternatives, as those of a closed trait.
8. **Marks that outlive the compile and do not survive a copy.** `NumeralConversion.numberConversions` (`CoercionOracle.scala:643`) and `KindEnv.exact` (`KindEnv.scala:122`) are sets of tree nodes by identity, for the whole JVM, never emptied. A node that a walker rebuilds loses its mark. Finding 1's fields in the tree replace both.
9. **The two holes of finding 6**: a tuple of numerals in the arms of a `typecase` or a `label`, and a numeral out of range in a `try` with a `finally`.

## 5. An order

This is a proposal, for the plan and the curator to weigh.

1. **A clean-up rung**: section 3, the two debugging repeats, and defects 1 to 6, each with its test. About 0.75.
2. **Before the first unboxing batches**: finding 1, steps 1 and 2; finding 8 inside C1. About 1.5.
3. **Before C3**: finding 3, then finding 1's step 3. About 2 to 2.5.
4. **The structural pair**: finding 5, then finding 4, whose last step helps L3a. About 5.
5. **The expressions**: finding 6, then finding 2. About 3 to 3.5.
6. **Whenever a slot is free**: finding 7's step 1, finding 9, finding 10.

The first three come to about 4.5 rungs, and they are what the unboxing work asks of the checker. The rest is worth its price for correct verdicts and for the time that each later fix takes, not for unboxing.

The proof is the same for every step that should change no verdict: equal class files by the byte oracle, equal tables of the count and distance stages, and the suites.
