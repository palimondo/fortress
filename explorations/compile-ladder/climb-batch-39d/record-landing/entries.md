<!-- The record-landing workflow's evidence of the entries: each FACTS and POSITIONS entry that 4fda056c1..2e30118be added, changed or removed (the batch 39d, landed at f7f7f7edc, and the landing's own steps to 2e30118be), written by evidence.py. -->

# The entries that the range changed

- The batch, 4fda056c1..f7f7f7edc: 27 entries: F-53, F-227, F-232, F-239, F-240, F-255, F-266, F-273, F-294, F-315, F-350, F-354, F-368, F-370, F-371, F-372, F-373, F-382, F-388, F-395, F-401, F-417, F-432, F-468, F-469, F-470, F-471
- After the landing, f7f7f7edc..2e30118be: 0 entries
- Now over 600 characters: 26 of 27: F-53, F-227, F-232, F-239, F-240, F-255, F-266, F-273, F-294, F-350, F-354, F-368, F-370, F-371, F-372, F-373, F-382, F-388, F-395, F-401, F-417, F-432, F-468, F-469, F-470, F-471

Each entry below: its size at the base, at the landing and now, its section now, its line at the base and now, the history blocks of the range (oldest first, each with who wrote it and its note), and the report sections that it or a block cites, as numbers [S1], [S2] ... into the last part, "The cited sections". Print an entry's whole history with `facts-extract.sh 'history:F-N'`.

## F-53, changed

- Size: at the base 1906 characters; at the landing 1906 characters; now 1906 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-53 **At the last landed gate, climb batch 39c's, the distance to the switch-over is 0 errors and the checker count is 0.** The distance counts the compiled checker's distinct errors over fourteen components of the interpreter's library and their apis: twelve, and `List`'s two imports, `CovariantCollection` and `OneShotFlag` (F-288). It runs every checker stage of each component whatever the earlier stages reported. It classes the errors by root cause in the `#class` rows of its table, which `tools/distance/classify.py` assigns, such as X1 for an export error, BR for a big operator's body and OT for the other body errors; at a distance of 0 there are none. At that gate the distance checks `value object Char` and the `FortressLibrary` component to their end, and its table reads `#crash none` (F-334, the checker's new order). The checker count checks only the `FortressLibrary` component, with the apis it imports, and each unit stops at its first failing checker stage, save a held tie (F-42). The component's run ends clean, which the count stage reads as 0 (`tools/checker-count/run.sh`), and its table reads `#crash none`. A rise in either is reported and turns no gate red on its own (P-39, the count never red). The count stage turns the gate red on three faults: a crash line that no rung declared in its manifest (`expectedCheckerCrash`); a table with no total; and a stale shadow, when the tracked `StaticChecker` no longer matches the checksum that `run.sh` records for its instrumented copy (`checker-count/shadow-src/`). The last landed gate's tables are that batch's `compile-ladder/climb-batch-<N>/gate/distance.txt` and `checker-count.txt`, and the per-site list `compile-ladder/gate/distance-sites.tsv` holds the last landed gate's sites, none now. Evidence: the two tables of climb batch 39c's gate. Detail, for the classes: `perf-probes/prelude/distance-triage.md` section 2.

Now:

- F-53 **At the last landed gate, climb batch 39d's, the distance to the switch-over is 0 errors and the checker count is 0.** The distance counts the compiled checker's distinct errors over fourteen components of the interpreter's library and their apis: twelve, and `List`'s two imports, `CovariantCollection` and `OneShotFlag` (F-288). It runs every checker stage of each component whatever the earlier stages reported. It classes the errors by root cause in the `#class` rows of its table, which `tools/distance/classify.py` assigns, such as X1 for an export error, BR for a big operator's body and OT for the other body errors; at a distance of 0 there are none. At that gate the distance checks `value object Char` and the `FortressLibrary` component to their end, and its table reads `#crash none` (F-334, the checker's new order). The checker count checks only the `FortressLibrary` component, with the apis it imports, and each unit stops at its first failing checker stage, save a held tie (F-42). The component's run ends clean, which the count stage reads as 0 (`tools/checker-count/run.sh`), and its table reads `#crash none`. A rise in either is reported and turns no gate red on its own (P-39, the count never red). The count stage turns the gate red on three faults: a crash line that no rung declared in its manifest (`expectedCheckerCrash`); a table with no total; and a stale shadow, when the tracked `StaticChecker` no longer matches the checksum that `run.sh` records for its instrumented copy (`checker-count/shadow-src/`). The last landed gate's tables are that batch's `compile-ladder/climb-batch-<N>/gate/distance.txt` and `checker-count.txt`, and the per-site list `compile-ladder/gate/distance-sites.tsv` holds the last landed gate's sites, none now. Evidence: the two tables of climb batch 39d's gate. Detail, for the classes: `perf-probes/prelude/distance-triage.md` section 2.

History blocks of the range:

- Written by the commit stage: 2026-12-10 08:15Z · rewritten · by climb batch 39d commit stage: climb batch 39d's gate: compile-ladder/climb-batch-39d/gate/distance.txt line 1 (14 components), line 2 (#total 0) and line 12 (#crash none); checker-count.txt line 16 (#total 0) and line 18 (#crash none); the batch number in the title and the evidence

## F-227, changed

- Size: at the base 1590 characters; at the landing 1738 characters; now 1738 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-227 **The compiled checker replaces a closed trait among an intersection's conjuncts by those of its listed types that no other conjunct excludes, only where that excluding conjunct names no type variable or inference variable.** So `K ∩ R[\T\]` stays as written. Below a union, an inference variable takes the whole union as one upper bound, and a type variable is tried through its bound as well as against each member. The code is `normConjunct` and, for the union cases, `pSubInner`, in `scala_src/types/TypeAnalyzer.scala`. So a call through a parameter bounded by a closed trait and a bound that excludes one of its listed types checks, and a generic declaration so bounded, beside a declaration on the closed trait, is a valid overloading. A call whose argument's type only carries the parameter, `Box[\T\]`, under a ground second bound, stays refused (R-712). The checker accepts such an overloading, valid by the reduction that reads the static parameters' bounds (P-157), and walk loads it too (F-258, walk's exclusion at the meet, which reads the closed trait's `comprises` clause there); Appendix I lists the question among the passages not yet revised. No bound in the library pairs a closed trait with another conjunct now that `Number` has no `comprises` clause (F-151), so the array family no longer meets this case (read). Gated by `compiler_tests/OverloadTwoBoundsClosed*`, `*TwoBoundsClosedTrait` and `*TwoGroundBounds*ClosedTrait`. Detail: `compile-ladder/rung-checker-bounds/REPORT.md` sections 1 and 6; `compile-ladder/rung-array-bound/REPORT.md` sections 1 and 9.

Now:

- F-227 **The compiled checker replaces a closed trait among an intersection's conjuncts by those of its listed types that no other conjunct excludes, only where that excluding conjunct names no type variable or inference variable.** So `K ∩ R[\T\]` stays as written. Below a union, an inference variable takes the whole union as one upper bound, and a type variable is tried through its bound as well as against each member. The code is `normConjunct` and, for the union cases, `pSubInner`, in `scala_src/types/TypeAnalyzer.scala`. So a call through a parameter bounded by a closed trait and a bound that excludes one of its listed types checks, and a generic declaration so bounded, beside a declaration on the closed trait, is a valid overloading. A call whose argument's type only carries the parameter, `Box[\T\]`, under a ground second bound, stays refused (R-712). The checker accepts such an overloading, valid by the reduction that reads the static parameters' bounds (P-157), and walk loads it too (F-258, walk's exclusion at the meet, which reads the closed trait's `comprises` clause there); Appendix I's "Passages not yet revised" states the question settled: two parameter types exclude each other where every static argument at which they could meet is one that a bound rules out (the triage's item 9). No bound in the library pairs a closed trait with another conjunct now that `Number` has no `comprises` clause (F-151), so the array family no longer meets this case (read). Gated by `compiler_tests/OverloadTwoBoundsClosed*`, `*TwoBoundsClosedTrait` and `*TwoGroundBounds*ClosedTrait`. Detail: `compile-ladder/rung-checker-bounds/REPORT.md` sections 1 and 6; `compile-ladder/rung-array-bound/REPORT.md` sections 1 and 9.

History blocks of the range:

- Written by the gather: 2026-12-10 06:18Z · rewritten · from `explorations/compile-ladder/rung-spec-triage-export/REPORT.md`, "1. What changed and why" · by climb batch 39d gather: rung A's record.md, its FACTS sentences that name a passage it rewrote, folded at its landing (cites [S1])

## F-232, changed

- Size: at the base 1640 characters; at the landing 1715 characters; now 1715 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-232 **The syntax tree's node hashes start from their class names, not from the JVM's identity hashes.** Every generated node's hash starts from the hash of its class's name: makeAST's post-processing of ASTGen's output writes that start, and so do the in-repo generators (`build.xml`). A field whose type holds an `Option` is hashed by `NodeHash.of` (`nodes_util/NodeHash.java`), since the PLT `Option` classes hash by identity. So hash maps and sets of nodes that hold neither kind of value below iterate in one order whatever code asked for an identity hash before, and so do the apis that `StaticChecker.checkApis` takes in turn. Two kinds of value still hash through identity hashes, and so do the nodes that hold them. An inference variable's id is a bare `Object` (`NodeFactory`), but no output of the count stage moves through its hash. Walk's `_WrappedFValue` hashes its `FValue` by walk's own hash, which can be an identity hash (R-430, walk's ambiguity message order). `DeclaredFunction`s, entries of the checker's index and not nodes, also hash by identity, but no choice of `ApiTypeExtractor` depends on their order (F-370), and no choice among a call's declarations does (F-408), nor the code generator's choice among a bridge's candidates, which takes them by place (`compiler_tests/BridgeTieByPlaceCompiled`); the order in which it writes a class's methods and a dispatch method's tests between excluding arms still follows the identity hashes (F-354, R-996). Gated by `NodeHashJUTest`, and `ApiTypeExtractor`'s choice by `OmittedReturnTypeFromApi`. Detail: `compile-ladder/rung-ast-hashes/REPORT.md` sections 4.2 to 4.4.

Now:

- F-232 **The syntax tree's node hashes start from their class names, not from the JVM's identity hashes.** Every generated node's hash starts from the hash of its class's name: makeAST's post-processing of ASTGen's output writes that start, and so do the in-repo generators (`build.xml`). A field whose type holds an `Option` is hashed by `NodeHash.of` (`nodes_util/NodeHash.java`), since the PLT `Option` classes hash by identity. So hash maps and sets of nodes that hold neither kind of value below iterate in one order whatever code asked for an identity hash before, and so do the apis that `StaticChecker.checkApis` takes in turn. Two kinds of value still hash through identity hashes, and so do the nodes that hold them. An inference variable's id is a bare `Object` (`NodeFactory`), but no output of the count stage moves through its hash. Walk's `_WrappedFValue` hashes its `FValue` by walk's own hash, which can be an identity hash (R-430, walk's ambiguity message order). `DeclaredFunction`s, entries of the checker's index and not nodes, also hash by identity, but no choice of `ApiTypeExtractor` depends on their order (F-370), and no choice among a call's declarations does (F-408), nor the code generator's choice among a bridge's candidates, which takes them by place (`compiler_tests/BridgeTieByPlaceCompiled`); the order in which it writes a component's closure-table fields, some bridges and a generic function class's locals still follows the identity hashes (F-354, R-996); a dispatch method's tests and a trait's forwarders do not. Gated by `NodeHashJUTest`, and `ApiTypeExtractor`'s choice by `OmittedReturnTypeFromApi`. Detail: `compile-ladder/rung-ast-hashes/REPORT.md` sections 4.2 to 4.4.

History blocks of the range:

- Written by the gather: 2026-12-10 06:11Z · rewritten · from `explorations/compile-ladder/rung-compiled-exits-tasks/REPORT.md`, "What changed and why" · by climb batch 39d gather: rung E's record.md, folded at its landing; R-1403 is walk's late exit (cites [S2])

## F-239, changed

- Size: at the base 1304 characters; at the landing 1182 characters; now 1182 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-239 **Under walk, an `if` clause that binds no name takes a `Boolean` by its value, an object named `Just` of a trait named `Maybe` as true and one named `Nothing` as false, and refuses every other value, "If clause did not return boolean".** Such a clause is not the generator form `if x <- e then`. Walk tests the names only, so a `Just` is true whatever it holds, and a program's own `Just` below its own trait `Maybe` counts too. The refused values are a number, a string, `()`, a tuple, a function, and an object that is neither a `Just` nor a `Nothing`. A refusal while a top-level variable is initialised counts as a refusal at load. The reading departs from the specification's `if` chapter, which allows a `Boolean` only (`Specification/basic/expressions/if.tex:54`), as the team's 2012 restart does (`Documentation/Specification/Prose/Language/Expressions/if.tick:43`): a defect of walk, since a `Maybe` is tested by a binding, `if r <- b` (R-746). The compiled checker refuses such a clause on a value that is not a `Boolean`. The team's tests `maybeTest` and `naturalsTest` write `if` on a `Maybe`. Gated by `tests/IfClauseObjectWalk`, `IfClauseNumberWalk`, `IfClauseStringWalk`, `maybeTest` and `naturalsTest`. Detail: `compile-ladder/rung-walk-overload-if/REPORT.md` section 1, "R-673".

Now:

- F-239 **Under walk, an `if` clause that binds no name takes a `Boolean` by its value and refuses every other value, a `Maybe` among them, "If clause did not return boolean".** Such a clause is not the generator form `if x <- e then`. The refused values are a number, a string, `()`, a tuple, a function, and every object that is not a `Boolean`, a `Just` and a `Nothing` among them (`Evaluator.ifValue`). A refusal while a top-level variable is initialised counts as a refusal at load. So it follows the specification's `if` chapter, which allows a `Boolean` only (`Specification/basic/expressions/if.tex:54`), as the team's 2012 restart does (`Documentation/Specification/Prose/Language/Expressions/if.tick:43`), and as the compiled checker does: a `Maybe` is tested by a binding, `if r <- b`, as the team's tests `maybeTest` and `naturalsTest` now write it. Gated by `tests/IfMaybeClauseRefusedWalk`, `IfClauseObjectWalk`, `IfClauseNumberWalk`, `IfClauseStringWalk`, `maybeTest` and `naturalsTest`. Detail: `compile-ladder/rung-walk-overload-if/REPORT.md` section 1, "R-673"; the `Maybe`, `compile-ladder/rung-walk-rules-triage/REPORT.md`, "1. What changed and why, row by row".

History blocks of the range:

- Written by the gather: 2026-12-10 06:16Z · rewritten · from `explorations/compile-ladder/rung-walk-rules-triage/REPORT.md`, "1. What changed and why, row by row" · by climb batch 39d gather: rung H's record.md, its sentences of FACTS made false and its folds, at its landing; rung E's R-1403 repaired by H's late exit (cites [S3])

Report sections that the entry cites: [S3] `compile-ladder/rung-walk-rules-triage/REPORT.md`, "1. What changed and why, row by row".

## F-240, changed

- Size: at the base 732 characters; at the landing 734 characters; now 734 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-240 **The checker's count stage takes about 75 s and its distance stage 132 s at the last landed gate, climb batch 39c's.** The count table records no seconds, so its time is read from the file times of the gate's log. The distance table's `#seconds` row gives 132 s for its 14 components, 86 s of them for `FortressLibrary`. The distance stage started at a load of 0.25, then ran beside the first minutes of `testFast`, so its time is one under that suite's load. Load can lengthen a stage more than twofold. So a time compares only with one taken under a like load. Source: the file times of the gate's log, and `compile-ladder/climb-batch-39c/gate/distance.txt`. Detail: `reviews/batch-16-review.md`, section 2, for the load.

Now:

- F-240 **The checker's count stage takes about 130 s and its distance stage 235 s at the last landed gate, climb batch 39d's.** The count table records no seconds, so its time is read from the file times of the gate's log. The distance table's `#seconds` row gives 235 s for its 14 components, 153 s of them for `FortressLibrary`. The distance stage started at a load of 0.20, then ran beside the first minutes of `testFast`, so its time is one under that suite's load. Load can lengthen a stage more than twofold. So a time compares only with one taken under a like load. Source: the file times of the gate's log, and `compile-ladder/climb-batch-39d/gate/distance.txt`. Detail: `reviews/batch-16-review.md`, section 2, for the load.

History blocks of the range:

- Written by the commit stage: 2026-12-10 08:15Z · rewritten · by climb batch 39d commit stage: the count stage's seconds from the file times of the gate's log, checker-count/javac.txt 08:07:42 to checker-count/run.txt 08:09:53, 131 s (step 7's log written before the stage's start); the distance stage's from compile-ladder/climb-batch-39d/gate/distance.txt, line 1 (14 components), line 13 (#seconds 235, FortressLibrary 153), line 14 (#machine load at start 0.20), the stage beside the first minutes of testFast; the batch number in the title and the path

## F-255, changed

- Size: at the base 3491 characters; at the landing 3585 characters; now 3585 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-255 **The compiled checker reads conditional extension in its subtype relation, in the readers of a type's parents, and in each provider's overloading check.** A trait or object that extends a type under a `where` clause that binds no variable and holds trait constraints only is a subtype of that type exactly where the constraints hold. The `extends` entry itself, an object's value parameters and every member are checked with the constraints holding. The static parameters, the declaration's own `where` clause, its `excludes` and `comprises` clauses and its other `extends` entries are checked without them. The disambiguator drops every trait's and object's `throws` clause and contract, so these are not checked at all (R-781). A clause that binds a variable, or that holds a constraint that is not a trait constraint, is read as an unconditional parent, at every instance. `STypesUtil.providedAndOverridden`, which decides what an `override` overrides, reads the condition (F-88). Limits: a member checked under the condition stays callable where the condition fails (R-773), and walk and the compiled run time read the extension at every instance (R-774). The readers of a type's parents read a conditional parent where its constraints hold at the instance: `TypeAnalyzer.ancestors` adds it, so instantiation exclusion, the overloading checker's `above` and the solver see it there, and the inherited `excludes` clauses are read through those ancestors, a conditional parent's only where its constraints hold (`TypeAnalyzer.excludesClause` follows the unconditional parents alone, the exclusion test's `checkEC` adds the held ones). The acyclicity checks, the self-parameter check and the extender checks of a `comprises` clause read the entry as extended. The overloading check of each provider checks the declarations of a name in readings, one for each set of the conditional entries' constraints under which it reaches a declarer, closed under union, with those constraints holding; a reading is skipped only where another reading, whose constraints are among its own, provides the same declarations (`OverloadingChecker.checkProvider`). In the library, `List` extends `LexicographicOrder[\List[\E\],E\]` only where `E extends StandardTotalOrder[\E\]`; its `ZeroIndexed[\E\]` entry and its own element-wise `opr =` stand outside the condition, so every list keeps them (`Library/List.fss`, trait `List`). Tests: `compiler_tests/CondExtendChecker`, `XXXCondExtendRefuseChecker`, `XXXCondExtendUnconditionalEntryChecker`, `XXXCondExtendExcludesChecker`, `XXXCondExtendComprisesChecker`, `XXXCondExtendParamBoundChecker`, `XXXCondExtendExcludesWhereChecker`, `CondExtendInheritedMember` (a type that inherits through a conditional parent compiles: the code generator's analyzer reads the parent at every instance), `ConditionalParentExclusionChecker`, `ConditionalParentExcludesChecker`, `OverloadConditionalExtensionChecker`, `XXXOverloadConditionalExtensionTwoPathsRefused`, `tests/XXXConditionalExtensionTypeTestWalk`. Detail: `compile-ladder/rung-checker-conditional-extension/REPORT.md`, sections 1, 6 and 10; for the override and the overloading check, `compile-ladder/rung-checker-overriding-export/REPORT.md`, "What changed and why", items 2 and 5; for the ancestors, the inherited `excludes` clauses and a provider's readings, `compile-ladder/rung-checker-conditional-parents/REPORT.md`, "What changed and why", and the readings as landed, its `SKEPTIC.md`, "The fix".

Now:

- F-255 **The compiled checker reads conditional extension in its subtype relation, in the readers of a type's parents, and in each provider's overloading check.** A trait or object that extends a type under a `where` clause that binds no variable and holds trait constraints only is a subtype of that type exactly where the constraints hold. The `extends` entry itself and every member are checked with the constraints holding; an object's value parameters are checked with the header, without them (`compiler_tests/XXXCondExtendValueParamsCompiled`). The static parameters, the declaration's own `where` clause, its `excludes` and `comprises` clauses and its other `extends` entries are checked without them. The disambiguator drops every trait's and object's `throws` clause and contract, so these are not checked at all (R-781). A clause that binds a variable, or that holds a constraint that is not a trait constraint, is read as an unconditional parent, at every instance. `STypesUtil.providedAndOverridden`, which decides what an `override` overrides, reads the condition (F-88). Limits: a member checked under the condition stays callable where the condition fails (R-773), and walk and the compiled run time read the extension at every instance (R-774). The readers of a type's parents read a conditional parent where its constraints hold at the instance: `TypeAnalyzer.ancestors` adds it, so instantiation exclusion, the overloading checker's `above` and the solver see it there, and the inherited `excludes` clauses are read through those ancestors, a conditional parent's only where its constraints hold (`TypeAnalyzer.excludesClause` follows the unconditional parents alone, the exclusion test's `checkEC` adds the held ones). The acyclicity checks, the self-parameter check and the extender checks of a `comprises` clause read the entry as extended. The overloading check of each provider checks the declarations of a name in readings, one for each set of the conditional entries' constraints under which it reaches a declarer, closed under union, with those constraints holding; a reading is skipped only where another reading, whose constraints are among its own, provides the same declarations (`OverloadingChecker.checkProvider`). In the library, `List` extends `LexicographicOrder[\List[\E\],E\]` only where `E extends StandardTotalOrder[\E\]`; its `ZeroIndexed[\E\]` entry and its own element-wise `opr =` stand outside the condition, so every list keeps them (`Library/List.fss`, trait `List`). Tests: `compiler_tests/CondExtendChecker`, `XXXCondExtendRefuseChecker`, `XXXCondExtendUnconditionalEntryChecker`, `XXXCondExtendExcludesChecker`, `XXXCondExtendComprisesChecker`, `XXXCondExtendParamBoundChecker`, `XXXCondExtendExcludesWhereChecker`, `CondExtendInheritedMember` (a type that inherits through a conditional parent compiles: the code generator's analyzer reads the parent at every instance), `ConditionalParentExclusionChecker`, `ConditionalParentExcludesChecker`, `OverloadConditionalExtensionChecker`, `XXXOverloadConditionalExtensionTwoPathsRefused`, `tests/XXXConditionalExtensionTypeTestWalk`. Detail: `compile-ladder/rung-checker-conditional-extension/REPORT.md`, sections 1, 6 and 10; for the override and the overloading check, `compile-ladder/rung-checker-overriding-export/REPORT.md`, "What changed and why", items 2 and 5; for the ancestors, the inherited `excludes` clauses and a provider's readings, `compile-ladder/rung-checker-conditional-parents/REPORT.md`, "What changed and why", and the readings as landed, its `SKEPTIC.md`, "The fix".

History blocks of the range:

- Written by the gather: 2026-12-10 06:13Z · rewritten · from `explorations/compile-ladder/rung-checker-declarations-triage/REPORT.md`, "1. What changed and why, row by row" · by climb batch 39d gather: rung C's record.md, its sentences of FACTS made false, folded at its landing (cites [S4])

Report sections that the entry cites: [S5] `compile-ladder/rung-checker-overriding-export/REPORT.md`, "What changed and why"; [S6] `compile-ladder/rung-checker-conditional-parents/REPORT.md`, "What changed and why"; [S7] `SKEPTIC.md`, "The fix".

## F-266, changed

- Size: at the base 746 characters; at the landing 954 characters; now 954 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-266 **The compiled checker refuses a local function's parameter that has no type, with 'Missing parameter type for' the parameter, as it refuses a top-level function's.** Write the type: the specification asks for inference of a type that a declaration leaves out, and does not describe it (`Specification/appendices/changes.tex`, "The type of a parameter that a declaration leaves out"). F-370 gives the other untyped parameters: those that no exported api types are refused (R-405), and an object's value parameter stops the checker (R-1032). The code: `STypeEnv`'s `extendWithBindingsFromFnList` (local) and `extractNodeBindings` (top level). Gated by `compiler_tests/XXXLocalFunctionUntypedParam` and `XXXLocalFunctionUntypedParamInLoop`.

Now:

- F-266 **The compiled checker refuses a local function's parameter that has no type, with 'Missing parameter type for' the parameter, as it refuses a top-level function's.** Write the type: the specification asks for inference of a type that a declaration leaves out, and does not describe it (`Specification/appendices/changes.tex`, "The type of a parameter that a declaration leaves out"). A method that implements an abstract declaration takes the type from it instead (`Specification/basic/traits.tex`, "Method Declarations"; F-469). F-370 gives the other untyped parameters: those that no exported api and, for a method, no implemented abstract declaration types are refused (F-469; R-405), and an object's value parameter stops the checker (R-1032). The code: `STypeEnv`'s `extendWithBindingsFromFnList` (local) and `extractNodeBindings` (top level). Gated by `compiler_tests/XXXLocalFunctionUntypedParam` and `XXXLocalFunctionUntypedParamInLoop`.

History blocks of the range:

- Written by the gather: 2026-12-10 06:13Z · rewritten · from `explorations/compile-ladder/rung-checker-declarations-triage/REPORT.md`, "1. What changed and why, row by row" · by climb batch 39d gather: rung C's record.md, its sentences of FACTS made false, folded at its landing (cites [S4])
- Written by the gather: 2026-12-10 06:18Z · rewritten · from `explorations/compile-ladder/rung-spec-triage-export/REPORT.md`, "1. What changed and why" · by climb batch 39d gather: rung A's record.md, its FACTS sentences that name a passage it rewrote, folded at its landing (cites [S1])

Report sections that the entry cites: [S8] `Specification/appendices/changes.tex`, "The type of a parameter that a declaration leaves out"; [S9] `Specification/basic/traits.tex`, "Method Declarations".

## F-273, changed

- Size: at the base 1273 characters; at the landing 1781 characters; now 1781 characters, over 600.
- Section now: "The specification and the repository's lineage".

At the base:

- F-273 **The specification gives the run-time instance of a generic declaration that dispatch reaches, and that the static call did not select, by the POPL 2019 paper's rule.** A declaration that the static call selected runs at the instance inferred for the call (F-173). Where an argument's value fixes a type parameter, as a value of `Tag[\X\]` fixes `X`, the rule and both paths agree. Where a type parameter is a parameter's whole type, the argument's run-time type only bounds it from below. The rule then gives it its declared bound, narrowed by what the call's static type requires of the return type. The dispatch paragraph's callout says that both paths take the argument's run-time type there instead. Walk always will, since it has no static types, a departure that P-48 states. The compiled path does so too, an open defect (R-538, the expected failure `compiler_tests/XXXGenericInstanceUnfixed`). It builds P-48, on a type parameter that a call does not fix. Read in the specification's dispatch paragraph and its callout; R-538's case observed in its expected failure. Detail: `Specification/basic/overloading.tex`, section "Overloading Resolution", its `revival-dispatch` callout; `compile-ladder/rung-spec-overloading/decision-record.md` sections 5 and 6.

Now:

- F-273 **The specification gives the run-time instance of every generic declaration to which a call dispatches, the one that the static call selected included, by the POPL 2019 paper's rule; the instance inferred for the call gives the call its static type, which bounds that instance.** Where an argument's value fixes a type parameter, as a value of `Tag[\X\]` fixes `X`, the rule and both paths agree. Where a type parameter is a parameter's whole type, the argument's run-time type only bounds it from below. The rule then gives it its declared bound, narrowed by what the call's static type requires of the return type. The dispatch paragraph's callout says that walk takes the argument's run-time type there, and the compiled path the checker's instance for the selected declaration and the run-time type for any other. Walk always will, since it has no static types, a departure that P-48 states. The compiled path's is an open defect, the rule's instance only where the call's static type fixes the parameter (R-538, the expected failure `compiler_tests/XXXGenericInstanceUnfixed`; `compile-ladder/rung-spec-triage-export/probes/ProbeDispatchInstanceStatic.fss`, `ProbeDispatchInstanceStaticOverloaded.fss`). It builds P-48, on a type parameter that a call does not fix. Read in the specification's dispatch paragraph and its callout; R-538's case observed in its expected failure, and the selected declaration's instance in the probes on both paths. Detail: `Specification/basic/overloading.tex`, section "Overloading Resolution", its `revival-dispatch` callout; `compile-ladder/rung-spec-overloading/decision-record.md` sections 5 and 6; the selected declaration, `compile-ladder/rung-spec-triage-export/REPORT.md`, section 5, and its `SKEPTIC.md`, "Findings and fixes".

History blocks of the range:

- Written by the gather: 2026-12-10 06:18Z · rewritten · from `explorations/compile-ladder/rung-spec-triage-export/REPORT.md`, "1. What changed and why" · by climb batch 39d gather: rung A's record.md, its FACTS sentences that name a passage it rewrote, folded at its landing (cites [S1])

Report sections that the entry cites: [S10] `Specification/basic/overloading.tex`, "Overloading Resolution"; [S11] `SKEPTIC.md`, "Findings and fixes".

## F-294, changed

- Size: at the base 1231 characters; at the landing 1463 characters; now 1463 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-294 **The specification's export rule asks a component to declare each field and method of an api's trait or object, the abstract ones at their header with a body or without one.** The Working Draft asked no declaration of an abstract method (`Specification-1.0-frozen/basic/components/source-code.tex`, "Export Statements"). The revision follows P-158, an abstract api member declared in the component (`Specification/basic/components/source-code.tex`, "Export Statements"; Appendix I, "An abstract method of an exported trait"). `apis.tex`, "Component and API Identity", asks no body of an abstract member, and stays. The compiled check departs from the rule in two ways, which the Appendix I entry's Effect names. It takes an object's value parameter written `var` in the component, which the team's library writes (`Library/OneShotFlag.fss:15`) and the team's parser refuses in an api (R-838), so the rule's "same header" is owed that exception (R-844). For a method that is not abstract it asks the same header, return type included, where the rule takes a narrower return type (R-1348). Read in the source; the method's refusal also seen in a probe's run (`compile-ladder/plan-39/probes/owed-three/REPORT.md`, section 3).

Now:

- F-294 **The specification's export rule asks a component to declare each field and method of an api's trait or object, the abstract ones at their header with a body or without one, and a method that is not abstract with a body, also in a trait whose `comprises` clause lists types that define it.** The Working Draft asked no declaration of an abstract method (`Specification-1.0-frozen/basic/components/source-code.tex`, "Export Statements"). The revision follows P-158, an abstract api member declared in the component (`Specification/basic/components/source-code.tex`, "Export Statements"; Appendix I, "An abstract method of an exported trait"). `apis.tex`, "Component and API Identity", asks no body of an abstract member, and stays. The compiled check departs from the rule in two ways, which the Appendix I entry's Effect names. It takes an object's value parameter written `var` in the component, which the team's library writes (`Library/OneShotFlag.fss:15`) and the team's parser refuses in an api (R-838), so the rule's "same header" is owed that exception (R-844). For a method that is not abstract it asks the same header, return type included, where the rule takes a narrower return type (R-1348). The rule for a method that is not abstract is the team's 2012 rule, which the compiled export check builds (F-471). Read in the source; the method's refusal also seen in a probe's run (`compile-ladder/plan-39/probes/owed-three/REPORT.md`, section 3).

History blocks of the range:

- Written by the gather: 2026-12-10 06:18Z · rewritten · from `explorations/compile-ladder/rung-spec-triage-export/REPORT.md`, "1. What changed and why" · by climb batch 39d gather: rung A's record.md, its FACTS sentences that name a passage it rewrote, folded at its landing (cites [S1])

Report sections that the entry cites: [S12] `Specification-1.0-frozen/basic/components/source-code.tex`, "Export Statements"; [S13] `Specification/basic/components/source-code.tex`, "Export Statements"; [S14] `apis.tex`, "Component and API Identity".

## F-315, changed

- Size: at the base 527 characters; at the landing 555 characters; now 555 characters.
- Section now: "The checker and the one library".

At the base:

- F-315 **The code generator compiles a `try` with a `forbid` clause.** An exception of a listed type that no `catch` clause took is thrown again as a `ForbiddenException` chained to it, made by the library's own constructor. Limit: the `finally` clause does not run then (R-890). Tests: `compiler_tests/ForbidClauseCompiled.test`; for R-890, `XXXFinallyOnEscape.test`. Detail: `compile-ladder/rung-codegen-walls/REPORT.md` sections 1 and 2; `reviews/batch-25-review.md`, "Where the text, the brief or the principles split", 4.

Now:

- F-315 **The code generator compiles a `try` with a `forbid` clause.** An exception of a listed type that no `catch` clause took is thrown again as a `ForbiddenException` chained to it, made by the library's own constructor. The `finally` clause runs on that way out too, before the `ForbiddenException` leaves the `try`. Tests: `compiler_tests/ForbidClauseCompiled.test`, `FinallyOnEscape.test`. Detail: `compile-ladder/rung-codegen-walls/REPORT.md` sections 1 and 2; `reviews/batch-25-review.md`, "Where the text, the brief or the principles split", 4.

History blocks of the range:

- Written by the gather: 2026-12-10 06:11Z · rewritten · from `explorations/compile-ladder/rung-compiled-exits-tasks/REPORT.md`, "What changed and why" · by climb batch 39d gather: rung E's record.md, folded at its landing; R-1403 is walk's late exit (cites [S2])

Report sections that the entry cites: [S15] `reviews/batch-25-review.md`, "Where the text, the brief or the principles split".

## F-350, changed

- Size: at the base 3062 characters; at the landing 3703 characters; now 3703 characters, over 600.
- Section now: "Execution model".

At the base:

- F-350 **Each path forks parallel work by a rule of its own: the arms of a parallel `do`, the elements of a tuple, the operands of an operator, the arguments of a call and the blocks of a split range.** Walk starts a task for a tuple's elements, an operator's operands and a call's arguments only where `TupleTask.worthSpawning` judges it worth it, and makes every block of a `do … also do … end` a task, with no such check (`Evaluator.forDo`, by `TupleTask.invokeAll`). Compiled, a tuple's elements, an operator's operands and a call's arguments fork only where `ParallelismAnalyzer` marks them (for a function call and a dotted method call, the argument tuple: `CodeGen.evalArg`), and every group, a `do`'s arms among them, goes through one method, `CodeGen.genParallelExprs`, which offers each arm after the first to `BaseTask.forkIfProfitable` and joins every arm that it forked before an exception leaves the group. The exception that leaves is that of the first arm, in the arms' order, that threw; when an exception leaves, an arm not yet forked is not run, and a `VirtualMachineError` leaves without the joins (`BaseTask.joinIfForked`). The analyzer marks no call written in the prelude's files, so the prelude's reductions run in sequence (R-982); it marks a tuple, an operator's operands or an argument tuple where two or more elements are calls that it counts, and it counts a call by where its function is declared, not by its work, so it skips a function declared later in the file (R-987). A `for` loop over a range without `seq` runs by splitting the range into `do … also do … end` blocks. The one library, which walk runs, splits a parallel `ZZ32` range only where it holds more than `grainSize`, 16, elements, and splits a range with a stride down to single elements (`Library/RangeInternals.fss`). Compiled, the first block runs in place, and each other block forks only where `BaseTask.forkIfProfitable` judges it worth it; the compiler prelude's `parloop` splits down to `FORTRESS_LOOP_CHUNK` elements, 1 by default. So compiled against the one library, a reduction over more than 16 elements splits into two halves, a call's two arguments, which can fork, and an exception leaves no arm running. It builds P-175: a call's arguments fork, and the range stops its split at a grain. `FORTRESS_THREADS` sizes the pool of worker threads (the `fortress-repo` skill, "Parallelism and mutable state"). By reading, not run: microGPT's vectors are 16, 16, 4 and 4 wide (`explorations/run-c4/src/MicroGptFlat.fss`), so a reduction over one of these vectors forks nothing on either path (the matrix product splits further: F-356). Walk's forks are read in the code (`interpreter/evaluator/Evaluator.java`, `forDo`). Tests: `compiler_tests/AlsoArmThrowsJoinsCompiled`, `CallArgumentsForkCompiled`, `tests/ParRangeGrainWalk`. Detail: `compile-ladder/rung-forked-arguments/REPORT.md`, "What changed and why" and "Points to report reached"; the model's widths against the grain: `reviews/batch-30-review.md`, "2. The three forks that landed at a default".

Now:

- F-350 **Each path forks parallel work by a rule of its own: the arms of a parallel `do`, the elements of a tuple, the operands of an operator, the arguments of a call and the blocks of a split range.** Walk starts a task for a tuple's elements, an operator's operands and a call's arguments only where `TupleTask.worthSpawning` judges it worth it, and makes every block of a `do … also do … end` a task, with no such check (`Evaluator.forDo`, by `TupleTask.invokeAll`). Compiled, a tuple's elements, an operator's operands and a call's arguments fork only where `ParallelismAnalyzer` marks them (for a function call and a dotted method call, the argument tuple: `CodeGen.evalArg`), and every group, a `do`'s arms among them, goes through one method, `CodeGen.genParallelExprs`, which offers each arm after the first to `BaseTask.forkIfProfitable` and joins every arm that it forked before an exception leaves the group. The exception that leaves is that of the first arm, in the arms' order, that threw; when an exception leaves, an arm not yet forked is not run, and where a `VirtualMachineError` leaves, the arms that this thread forked and that have not started are taken back and not run, and the rest are joined (`BaseTask.unforkIfNotStarted`; `compiler_tests/GroupJoinsOnJvmErrorCompiled`). The analyzer marks no call written in the prelude's files, so the prelude's reductions run in sequence (R-982); it marks a tuple, an operator's operands or an argument tuple where two or more elements are calls that it counts, and it counts a call where its function does work: runs a `while` or `for` loop, a reduction or a comprehension, or calls a function of the component that does, recursion included, wherever it is declared (`compiler/codegen/ForkByWorkJUTest`); a function whose only work is a call of another component's function does not count, since the analyzer reads only its own component's functions. A `for` loop over a range without `seq` runs by splitting the range into `do … also do … end` blocks. The one library, which walk runs, splits a parallel `ZZ32` range only where it holds more than `grainSize`, 16, elements, and splits a range with a stride down to single elements (`Library/RangeInternals.fss`). Compiled, the first block runs in place, and each other block forks only where `BaseTask.forkIfProfitable` judges it worth it; the compiler prelude's `parloop` splits down to `FORTRESS_LOOP_CHUNK` elements, 1 by default. So compiled against the one library, a reduction over more than 16 elements splits into two halves, a call's two arguments, which can fork, and an exception leaves no arm running. It builds P-175: a call's arguments fork, and the range stops its split at a grain. `FORTRESS_THREADS` sizes the pool of worker threads (the `fortress-repo` skill, "Parallelism and mutable state"). By reading, not run: microGPT's vectors are 16, 16, 4 and 4 wide (`explorations/run-c4/src/MicroGptFlat.fss`), so a reduction over one of these vectors forks nothing on either path (the matrix product splits further: F-356). Walk's forks are read in the code (`interpreter/evaluator/Evaluator.java`, `forDo`). Tests: `compiler_tests/AlsoArmThrowsJoinsCompiled`, `CallArgumentsForkCompiled`, `tests/ParRangeGrainWalk`. Detail: `compile-ladder/rung-forked-arguments/REPORT.md`, "What changed and why" and "Points to report reached"; the joins on a JVM error and the count by work, `compile-ladder/rung-compiled-exits-tasks/REPORT.md`, "What changed and why", and the count of a `for` loop and a reduction, its `SKEPTIC.md`, "The fix and the corrections", item 1; the model's widths against the grain: `reviews/batch-30-review.md`, "2. The three forks that landed at a default".

History blocks of the range:

- Written by the gather: 2026-12-10 06:11Z · rewritten · from `explorations/compile-ladder/rung-compiled-exits-tasks/REPORT.md`, "What changed and why" · by climb batch 39d gather: rung E's record.md, folded at its landing; R-1403 is walk's late exit (cites [S2])

Report sections that the entry cites: [S16] `compile-ladder/rung-forked-arguments/REPORT.md`, "What changed and why"; [S2] `compile-ladder/rung-compiled-exits-tasks/REPORT.md`, "What changed and why"; [S17] `SKEPTIC.md`, "The fix and the corrections"; [S18] `reviews/batch-30-review.md`, "2. The three forks that landed at a default".

## F-354, changed

- Size: at the base 2018 characters; at the landing 2458 characters; now 2458 characters, over 600.
- Section now: "The harness and the gate".

At the base:

- F-354 **A comparison of jars cannot show that a change of the compiler left the compiled code as it was.** Two compiles of one source by different builds need not give the same bytes: the order in which the code generator writes a class's methods and a dispatch method's tests follows the JVM's identity hashes (R-996). Two cold compiles by one build gave equal classes for `832f7d0d91`'s code, since the default identity hash is the same sequence in each run. With probe Y's patch applied to that code, two compiles of `CompilerBuiltin` by one build differed in 16 of 312 classes. On `d06e4710e5`, two cold compiles of `CompilerBuiltin` by one build, one under `-XX:hashCode=0`, differ in 17 of 241 classes, 16 in a dispatch method's order of tests between excluding arms and 1 in its methods' order. These measures cover the compiler's prelude only: no run compared the one library's components under two hash modes. By reading the code, the order changes the bytes and no method that runs, for an overload set that the rules of overloading accept: two arms that neither is more specific than the other either exclude each other, or a third arm covers their meet and the dispatch method tests it before both (`compiler/OverloadSet.java`, `split`). For a pair that the checker accepts against those rules, whose overlap no arm covers, the order could decide which method runs, as for R-918's pair; no run shows it. So the tests, not the bytes, show that a change of the compiler left the prelude undisturbed, and a result that depends on the order can come and go between builds. Measured on `832f7d0d91`'s code and probe Y's patch of it, and on `d06e4710e5` (`compile-ladder/rung-compiled-transaction-numerals/REPORT.md`, "R-996: a bridge's candidates in their declarations' places"). Detail: `compile-ladder/plan-31/probes/probe-y.md`, "6. A finding beside the question: the prelude's jars change with any change of the compiler"; the reading, `reviews/batch-39c-review.md`, "R-996 at the curator's word, judged".

Now:

- F-354 **A comparison of jars cannot show that a change of the compiler left the compiled code as it was.** Two compiles of one source by different builds need not give the same bytes: the order in which the code generator writes a component class's closure-table fields, some classes' bridge methods and a generic function class's locals follows the JVM's identity hashes (R-996); a dispatch method's tests and a trait's forwarders take one order (`compiler/codegen/DispatchOrderJUTest`, `ForwarderOrderJUTest`). Two cold compiles by one build gave equal classes for `832f7d0d91`'s code, since the default identity hash is the same sequence in each run. With probe Y's patch applied to that code, two compiles of `CompilerBuiltin` by one build differed in 16 of 312 classes. On `d06e4710e5`, two cold compiles of `CompilerBuiltin` by one build, one under `-XX:hashCode=0`, differed in 17 of 241 classes, 16 in a dispatch method's order of tests between excluding arms and 1 in its methods' order; at `85e5eb1568`, with the dispatch method's and the forwarders' one order, they differ in 3 of its 241 classes, and two such compiles of the one library's fourteen components in 37 of 2,189 classes (161 of 2,211 on `4fda056c14`). By reading the code, the orders that still follow the hashes change the bytes and no method that runs. A dispatch method tests two arms that neither is more specific than the other in one order, by `OverloadSet.split`'s comparator (`ARM_ORDER`: the name, the static parameters with their bounds, the return type, the line and column, the file's name), so the method that a pair the checker accepts against the rules of overloading runs, as R-918's, no longer varies between builds (read in the code). So the tests, not the bytes, show that a change of the compiler left the prelude undisturbed, and a result that depends on the order can come and go between builds. Measured on `832f7d0d91`'s code and probe Y's patch of it, and on `d06e4710e5` (`compile-ladder/rung-compiled-transaction-numerals/REPORT.md`, "R-996: a bridge's candidates in their declarations' places"), and at `85e5eb1568` (`compile-ladder/rung-compiled-exits-tasks/REPORT.md`, "R-996: the two compiles under the two hash modes"). Detail: `compile-ladder/plan-31/probes/probe-y.md`, "6. A finding beside the question: the prelude's jars change with any change of the compiler"; the reading, `reviews/batch-39c-review.md`, "R-996 at the curator's word, judged".

History blocks of the range:

- Written by the gather: 2026-12-10 06:11Z · rewritten · from `explorations/compile-ladder/rung-compiled-exits-tasks/REPORT.md`, "What changed and why" · by climb batch 39d gather: rung E's record.md, folded at its landing; R-1403 is walk's late exit (cites [S2])

Report sections that the entry cites: [S19] `compile-ladder/rung-compiled-transaction-numerals/REPORT.md`, "R-996: a bridge's candidates in their declarations' places"; [S20] `compile-ladder/rung-compiled-exits-tasks/REPORT.md`, "R-996: the two compiles under the two hash modes"; [S21] `compile-ladder/plan-31/probes/probe-y.md`, "6. A finding beside the question: the prelude's jars change with any change of the compiler"; [S22] `reviews/batch-39c-review.md`, "R-996 at the curator's word, judged".

## F-368, changed

- Size: at the base 3415 characters; at the landing 3748 characters; now 3748 characters, over 600.
- Section now: "The library's arrays and algebra".

At the base:

- F-368 **Under walk an array literal is built into a library array, at the element type that its place declares, else at the narrowest type that holds its elements.** A place declares the element type where its declared type is an array type: a typed binding, a top-level variable, an object's field, a parameter, an assignment to a variable and a declared return type, and a tuple's element where the tuple's declared type names that array type (`Coercions.coerce`). Inside a tuple bound at a tuple type, also over an `if`, `Coercions.coerceTuple` builds the literal at its element's array type, also where its numerals are not their default, as `t: (RR64[2], ZZ32) = ([1 2], 3)`. As a call's argument the literal is built where the parameter's type converts it, so `sumA([1 2 3])` for `sumA(a: RR64[3])` builds it at `RR64`; an overloaded call builds it at its elements' default before it chooses a declaration. An untyped literal's elements, numerals and typed values alike, meet at the narrowest type that holds them, else at their join (`Numerals.pasteDefault`). A `var` bound in a block to a literal is mutable (`tests/ArrayLiteralLocalVar.fss`). At the top level the literal is built in the variable's cell: `LazilyEvaluatedCell.getValueNull` builds an immutable variable's literal when the cell is first forced, so a reader above the declaration, an importer and `forVarDecl4`'s type check all see the array; `BuildEnvironments.forVarDecl4` builds a `var` variable's. Both call `LHSEvaluator.topLevelArray`, which runs `libraryArray`, the code that builds a literal in a block and in a tuple. The declared size is checked at the top level by `forVarDecl4` and in a block by `LHSEvaluator.forLValue`, with one message (`tests/BlockArrayLiteralSize.fss`). So under walk a table of the model can be a top-level literal with a declared type, as `shp: ZZ32[9] = [...]`; such a line does not compile, since the code generator has no case for an array literal (R-1245). A literal's written static arguments are read by none, so `[[\RR64\] 1 2 3]` is a `ZZ32` array, with no error (R-12). A rank-3 literal puts its horizontal elements on index 1, as the team's library prints an `Array3`, where the specification's rule puts them on the last index; which order holds is the curator's to decide (R-1387). The untyped literal's meeting departs from `Specification/basic/expressions/aggregate.tex`, "Array Expressions", which types such a literal at the union of its elements' types: a worker's choice, which the curator has not decided (`compile-ladder/rung-walk-numeral-places/REPORT.md` section 9, decision 4). Tests: `tests/ObjectFieldArrayLiteral.fss`, `tests/TopLevelArrayLiteral.fss`, `TopLevelArrayLiteralSize.fss`, `TopLevelArrayLiteralElement.fss`, `TypedTupleArrayLiteralWalk.fss`, `ArrayLiteralAssigned.fss`, `ArrayLiteralReturnDeclaredWalk.fss`, `ArrayLiteralArgument.fss`, `ArrayLiteralUntypedWalk.fss`. Detail: `compile-ladder/rung-toplevel-array-literal/REPORT.md`, "What changed and why"; the array literal in a tuple, `compile-ladder/rung-walk-evaluator-where/REPORT.md`, "1. What changed and why", and the runs at `RR64[2]`, its `SKEPTIC.md`, "4. My programs, old code against new", and `compile-ladder/plan-39/probes/owed-rows/REPORT.md`, "2. R-1323: closed"; the places that declare the type and the untyped literal, `compile-ladder/rung-walk-numeral-places/REPORT.md`, "1. What changed and why".

Now:

- F-368 **Under walk an array literal is built into a library array, at the element type that its place declares, else at the narrowest type that holds its elements.** A place declares the element type where its declared type is an array type: a typed binding, a top-level variable, an object's field, a parameter, an assignment to a variable and a declared return type, and a tuple's element where the tuple's declared type names that array type (`Coercions.coerce`). Inside a tuple bound at a tuple type, also over an `if`, `Coercions.coerceTuple` builds the literal at its element's array type, also where its numerals are not their default, as `t: (RR64[2], ZZ32) = ([1 2], 3)`. As a call's argument the literal is built where the parameter's type converts it, so `sumA([1 2 3])` for `sumA(a: RR64[3])` builds it at `RR64`; an overloaded call builds it at its elements' default before it chooses a declaration. An untyped literal's elements, numerals and typed values alike, meet at the narrowest type that holds them, else at their join (`Numerals.pasteDefault`). A `var` bound in a block to a literal is mutable (`tests/ArrayLiteralLocalVar.fss`). At the top level the literal is built in the variable's cell: `LazilyEvaluatedCell.getValueNull` builds an immutable variable's literal when the cell is first forced, so a reader above the declaration, an importer and `forVarDecl4`'s type check all see the array; `BuildEnvironments.forVarDecl4` builds a `var` variable's. Both call `LHSEvaluator.topLevelArray`, which runs `libraryArray`, the code that builds a literal in a block and in a tuple. The declared size is checked at the top level by `forVarDecl4` and in a block by `LHSEvaluator.forLValue`, with one message (`tests/BlockArrayLiteralSize.fss`). So under walk a table of the model can be a top-level literal with a declared type, as `shp: ZZ32[9] = [...]`; such a line does not compile, since the code generator has no case for an array literal (R-1245). A literal's one written static argument is its element type, so `[[\RR64\] 1 2 3]` is an `RR64` array (`Evaluator.forArrayElements`; `tests/ArrayLiteralStaticArgsWalk.fss`); other static arguments are refused; the compiled checker refuses the form, reading the static arguments as the array type's whole list (R-1410). A rank-3 literal puts its horizontal elements on index 1, as the team's library prints an `Array3`, where the specification's rule puts them on the last index; which order holds is the curator's to decide (R-1387). The specification types an untyped literal at the narrowest type that each element is or converts into, as a type parameter's arguments meet, and at the union of their types where none is narrowest (`Specification/basic/expressions/aggregate.tex`, "Array Expressions"); walk departs at a typed value beside a numeral that does not convert into its type, `[k 2.5]` at `Number` (R-1413), and takes the join where none is narrowest (R-1414). Tests: `tests/ObjectFieldArrayLiteral.fss`, `tests/TopLevelArrayLiteral.fss`, `TopLevelArrayLiteralSize.fss`, `TopLevelArrayLiteralElement.fss`, `TypedTupleArrayLiteralWalk.fss`, `ArrayLiteralAssigned.fss`, `ArrayLiteralReturnDeclaredWalk.fss`, `ArrayLiteralArgument.fss`, `ArrayLiteralUntypedWalk.fss`. Detail: `compile-ladder/rung-toplevel-array-literal/REPORT.md`, "What changed and why"; the array literal in a tuple, `compile-ladder/rung-walk-evaluator-where/REPORT.md`, "1. What changed and why", and the runs at `RR64[2]`, its `SKEPTIC.md`, "4. My programs, old code against new", and `compile-ladder/plan-39/probes/owed-rows/REPORT.md`, "2. R-1323: closed"; the places that declare the type and the untyped literal, `compile-ladder/rung-walk-numeral-places/REPORT.md`, "1. What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-10 06:16Z · rewritten · from `explorations/compile-ladder/rung-walk-rules-triage/REPORT.md`, "1. What changed and why, row by row" · by climb batch 39d gather: rung H's record.md, its sentences of FACTS made false and its folds, at its landing; rung E's R-1403 repaired by H's late exit (cites [S3])
- Written by the gather: 2026-12-10 06:18Z · rewritten · from `explorations/compile-ladder/rung-spec-triage-export/REPORT.md`, "1. What changed and why" · by climb batch 39d gather: rung A's record.md, its FACTS sentences that name a passage it rewrote, folded at its landing (cites [S1])

Report sections that the entry cites: [S23] `Specification/basic/expressions/aggregate.tex`, "Array Expressions"; [S24] `compile-ladder/rung-toplevel-array-literal/REPORT.md`, "What changed and why"; [S25] `compile-ladder/rung-walk-evaluator-where/REPORT.md`, "1. What changed and why"; [S26] `SKEPTIC.md`, "4. My programs, old code against new"; [S27] `compile-ladder/plan-39/probes/owed-rows/REPORT.md`, "2. R-1323: closed"; [S28] `compile-ladder/rung-walk-numeral-places/REPORT.md`, "1. What changed and why".

## F-370, changed

- Size: at the base 2061 characters; at the landing 2158 characters; now 2158 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-370 **The compiled checker takes each type that a component's declaration leaves out from the exported api's declaration of it.** This covers a function's and a method's parameters and return type, an object's value parameters, a field and a top-level variable. A method is covered only where the api's declaration of its own trait or object lists it. So a component may leave all its types to its api on both paths; the checker checks the bodies with the api's types. A function or method that leaves out its return type takes it from the one api declaration of its name whose parameter types are its own; a varargs parameter, whose type the declaration writes, is kept as written, and the function takes its return type as any other (`one_library_tests/VarargsReturnFromApi`). `ApiTypeExtractor` compares them as the export check does (`ExportChecker.equalTypes`), and a parameter that the function leaves untyped matches any type. With no match or several, it takes none, and the declaration is left as written. So the choice does not depend on the JVM's identity-hash order of the declarations, and no output of the count or distance stage is known to move with that order (F-232). Where no api gives the type, the compiled checker refuses a function's or method's parameter, as it refuses a local function's (F-266); R-405 gives the case on both paths. An object's untyped value parameter stops the checker with a Java exception (R-1032, its repair the curator's to decide). Walk compares no component with its api (R-841). Evidence: observed, a component that writes no type prints the same two lines as its api's types give, compiled and under walk; read in `scala_src/typechecker/ApiTypeExtractor.scala`. `compiler_tests/OmittedReturnTypeFromApi` and `OmittedMethodReturnTypeFromApi` gate the return type; no test gates the whole. Detail: `reviews/omitted-types-intent-2026-11-16.md`, "2. The api states the types. Built on both paths." and "The team's code"; for the return type, `compile-ladder/rung-checker-four-rows/REPORT.md`, sections 1 and 5.

Now:

- F-370 **The compiled checker takes each type that a component's declaration leaves out from the exported api's declaration of it.** This covers a function's and a method's parameters and return type, an object's value parameters, a field and a top-level variable. A method is covered only where the api's declaration of its own trait or object lists it. So a component may leave all its types to its api on both paths; the checker checks the bodies with the api's types. A function or method that leaves out its return type takes it from the one api declaration of its name whose parameter types are its own; a varargs parameter, whose type the declaration writes, is kept as written, and the function takes its return type as any other (`one_library_tests/VarargsReturnFromApi`). `ApiTypeExtractor` compares them as the export check does (`ExportChecker.equalTypes`), and a parameter that the function leaves untyped matches any type. With no match or several, it takes none, and the declaration is left as written. So the choice does not depend on the JVM's identity-hash order of the declarations, and no output of the count or distance stage is known to move with that order (F-232). Where no api gives the type, a trait's or object's method's parameter takes the type of the one abstract declaration that it implements (F-469); otherwise the compiled checker refuses a function's or method's parameter, as it refuses a local function's (F-266; R-405). An object's untyped value parameter stops the checker with a Java exception (R-1032, its repair the curator's to decide). Walk compares no component with its api (R-841). Evidence: observed, a component that writes no type prints the same two lines as its api's types give, compiled and under walk; read in `scala_src/typechecker/ApiTypeExtractor.scala`. `compiler_tests/OmittedReturnTypeFromApi` and `OmittedMethodReturnTypeFromApi` gate the return type; no test gates the whole. Detail: `reviews/omitted-types-intent-2026-11-16.md`, "2. The api states the types. Built on both paths." and "The team's code"; for the return type, `compile-ladder/rung-checker-four-rows/REPORT.md`, sections 1 and 5.

History blocks of the range:

- Written by the gather: 2026-12-10 06:13Z · rewritten · from `explorations/compile-ladder/rung-checker-declarations-triage/REPORT.md`, "1. What changed and why, row by row" · by climb batch 39d gather: rung C's record.md, its sentences of FACTS made false, folded at its landing (cites [S4])

Report sections that the entry cites: [S29] `reviews/omitted-types-intent-2026-11-16.md`, "2. The api states the types. Built on both paths.".

## F-371, changed

- Size: at the base 1353 characters; at the landing 1471 characters; now 1471 characters, over 600.
- Section now: "The specification and the repository's lineage".

At the base:

- F-371 **The team's texts describe no inference of the types that a declaration leaves out, beyond copying them from the exported api.** For a method's types taken from the declaration that it implements, the Working Draft holds one sentence and two printed examples, and no rule. The examples are `catalyze(reaction)` in trait `Enzyme`, with the sentence that it implements `Catalyst`'s abstract method, and `append(xs)` in object `Cons`. The Working Draft's chapter on whole-program inference is a heading and notes (F-169, on static-argument inference, reads the same chapter). The 2012 restart's chapter is a heading, and the type group's papers, the POPL 2019 paper among them, infer only a call's type arguments and write every parameter type. So R-405's gap, an untyped parameter that no exported api types, and a parameter whose type only its uses could give, as in the overview's `f(x) = x^2 + sin x - cos 2 x`, have no design of the team to build: a citation for them cites examples, not a rule. Evidence: read in the specification, the restart and `Papers/`; not searched: the 2012 patents, the printed versions 1.0 alpha and beta, and an email of 2007 that the draft's note cites. Detail: `explorations/reviews/omitted-types-intent-2026-11-16.md`, "What the designers' texts and code say" and "The team's own examples that leave types out".

Now:

- F-371 **The team's texts describe no inference of the types that a declaration leaves out, beyond copying them from the exported api.** For a method's types taken from the declaration that it implements, the Working Draft holds one sentence and two printed examples, and no rule; the revised specification states the rule (`Specification/basic/traits.tex`, "Method Declarations"; F-469). The examples are `catalyze(reaction)` in trait `Enzyme`, with the sentence that it implements `Catalyst`'s abstract method, and `append(xs)` in object `Cons`. The Working Draft's chapter on whole-program inference is a heading and notes (F-169, on static-argument inference, reads the same chapter). The 2012 restart's chapter is a heading, and the type group's papers, the POPL 2019 paper among them, infer only a call's type arguments and write every parameter type. So R-405's gap, a function's untyped parameter that no exported api types, and a parameter whose type only its uses could give, as in the overview's `f(x) = x^2 + sin x - cos 2 x`, have no design of the team to build: a citation for them cites examples, not a rule. Evidence: read in the specification, the restart and `Papers/`; not searched: the 2012 patents, the printed versions 1.0 alpha and beta, and an email of 2007 that the draft's note cites. Detail: `explorations/reviews/omitted-types-intent-2026-11-16.md`, "What the designers' texts and code say" and "The team's own examples that leave types out".

History blocks of the range:

- Written by the gather: 2026-12-10 06:13Z · rewritten · from `explorations/compile-ladder/rung-checker-declarations-triage/REPORT.md`, "1. What changed and why, row by row" · by climb batch 39d gather: rung C's record.md, its sentences of FACTS made false, folded at its landing (cites [S4])
- Written by the gather: 2026-12-10 06:18Z · rewritten · from `explorations/compile-ladder/rung-spec-triage-export/REPORT.md`, "1. What changed and why" · by climb batch 39d gather: rung A's record.md, its FACTS sentences that name a passage it rewrote, folded at its landing (cites [S1])

Report sections that the entry cites: [S9] `Specification/basic/traits.tex`, "Method Declarations"; [S30] `explorations/reviews/omitted-types-intent-2026-11-16.md`, "What the designers' texts and code say".

## F-372, changed

- Size: at the base 2396 characters; at the landing 2466 characters; now 2466 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-372 **The code generator writes each inherited method once into a trait's or an object's class, from the lowest type that declares it, with a forwarder to a body that an imported api's trait holds.** For the class of a trait or an object, the code generator leaves out each declaration whose method a type strictly below the declaring type declares again at the same parameter types, self apart. A dispatch method's gathering still compares declarations as schemas over each trait's own bounds, not at the instance. So the choice is a relation between two declarations, not the order of the gathered methods, and the library's shape of P-47, `MAX` in `StandardMinMax`, `StandardTotalOrder` and a type below, loads. A method that an imported api's trait declares without `abstract` counts as a body in that trait's class, so a trait that is not first in an extends clause gives its body, plain, generic and functional methods alike. The api's body follows the export check, which refuses a component whose method lacks a body where the api's method is not `abstract` (R-770), so such an api method always has its body (forks M1 and M2 of `coordinator/CLIMB-BATCH-31.md`, section 3; the report's decisions 1 and 3 say how each reading is built, `compile-ladder/rung-method-forwarders/REPORT.md`, "Decisions"). By the traits chapter's text (`Specification/basic/traits.tex:584-590`), an object that reaches one method along two paths, one through a trait that declares it again, inherits both declarations, and the lower one runs, being strictly more specific by its receiver; the code generator writes it, and the checker accepts it, also where the traits are self-typed and generic, the lower declaration being more specific by its plain receiver (`OverloadingChecker.lowerByReceiver`); elsewhere the checker orders a self-typed trait's dotted method by its self type (R-1391). A functional method with self not first is written once, not again beside the dispatch method of the same name, so such a class loads, and its dispatch method reads each argument at its own local (F-399). Tests: `compiler_tests/TraitOwnMethodBesideInheritedCompiled`, `ApiTraitMethodNotFirstCompiled`, `TraitMethodDiamondRedeclaredCompiled`, `TraitMethodDiamondRedeclaredGenericCompiled`, `FunctionalMethodMeetNarrowedSelfNotFirst`. Detail: `compile-ladder/rung-method-forwarders/REPORT.md`, "What changed and why".

Now:

- F-372 **The code generator writes each inherited method once into a trait's or an object's class, from the lowest type that declares it, with a forwarder to a body that an imported api's trait holds.** For the class of a trait or an object, the code generator leaves out each declaration whose method a type strictly below the declaring type declares again at the same parameter types, self apart. A dispatch method's gathering still compares declarations as schemas over each trait's own bounds, not at the instance. So the choice is a relation between two declarations, not the order of the gathered methods, and the library's shape of P-47, `MAX` in `StandardMinMax`, `StandardTotalOrder` and a type below, loads. A method that an imported api's trait declares without `abstract` counts as a body in that trait's class, so a trait that is not first in an extends clause gives its body, plain, generic and functional methods alike. The api's body follows the export rule, which refuses a component whose method lacks a body where the api's method is not `abstract` (`Specification/basic/components/source-code.tex`, "Export Statements"; F-471), so such an api method always has its body (forks M1 and M2 of `coordinator/CLIMB-BATCH-31.md`, section 3; the report's decisions 1 and 3 say how each reading is built, `compile-ladder/rung-method-forwarders/REPORT.md`, "Decisions"). By the traits chapter's text (`Specification/basic/traits.tex:584-590`), an object that reaches one method along two paths, one through a trait that declares it again, inherits both declarations, and the lower one runs, being strictly more specific by its receiver; the code generator writes it, and the checker accepts it, also where the traits are self-typed and generic, the lower declaration being more specific by its plain receiver (`OverloadingChecker.lowerByReceiver`); elsewhere the checker orders a self-typed trait's dotted method by its self type (R-1391). A functional method with self not first is written once, not again beside the dispatch method of the same name, so such a class loads, and its dispatch method reads each argument at its own local (F-399). Tests: `compiler_tests/TraitOwnMethodBesideInheritedCompiled`, `ApiTraitMethodNotFirstCompiled`, `TraitMethodDiamondRedeclaredCompiled`, `TraitMethodDiamondRedeclaredGenericCompiled`, `FunctionalMethodMeetNarrowedSelfNotFirst`. Detail: `compile-ladder/rung-method-forwarders/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-10 06:18Z · rewritten · from `explorations/compile-ladder/rung-spec-triage-export/REPORT.md`, "1. What changed and why" · by climb batch 39d gather: rung A's record.md, its FACTS sentences that name a passage it rewrote, folded at its landing (cites [S1])

Report sections that the entry cites: [S13] `Specification/basic/components/source-code.tex`, "Export Statements"; [S31] `compile-ladder/rung-method-forwarders/REPORT.md`, "Decisions"; [S32] `compile-ladder/rung-method-forwarders/REPORT.md`, "What changed and why".

## F-373, changed

- Size: at the base 2295 characters; at the landing 2287 characters; now 2287 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-373 **The compiled path runs `label` and `exit`: an exit is a thrown `LabelExit` that names one evaluation of its label block, and reaches it from a loop's body and from another task.** `CodeGen.forLabel` makes a new target for each evaluation of the block and takes, in a handler, the exits that name it; `CodeGen.forExit` throws `LabelExit.of(value, target)` (`runtimeSystem/LabelExit.java`). A function expression or a task whose body exits captures the target as it captures any immutable variable. A group of forked arms joins the arms that it forked before the exit passes it: at four threads every forked iteration of a parallel `for` runs to its end or to its own exit, and the label's value is the exit of the first arm in the arms' order; at one thread the iterations after the exit do not run. An exit out of an `atomic` block commits the block's transaction (F-401). So the one library's `Indexed.indexOf` compiles unchanged (copied into the test as `Holder.indexOf`). The specification's reading of an exit, which completes abruptly with its value and runs only the `finally` clauses on its way (`Specification/basic/expressions/label.tex:39-78`), settles three cases where a path departs: an exit leaves the evaluation of its label block in which it was made, as compiled, where walk leaves the innermost one running (R-1042); an exit after its label block has completed throws the libraries' `LabelException` (`Library/FortressLibrary.fss:2007`), which a `catch` may take and which, as an exception, discards an enclosing `atomic` block's writes, where compiled it is an uncaught `LabelExit` that ends the program (R-1041); and no `catch` clause takes an exit, where walk lets a `catch` of `Exception` take one (R-1040). Two limits stand, each with its test: a `finally` clause on the exit's way does not run (R-890); a label block as a call's later argument fails verification (R-322). A label block whose value joins a numeral with a number compiles and runs, the numeral at the label's expected type (P-50; `compiler_tests/LabelNumeralValueCompiled`). Test: `compiler_tests/LabelExitCompiled`, which fails with 'Can't compile Label' without `forLabel` and `forExit`. Detail: `compile-ladder/rung-label-exit/REPORT.md`, "What changed and why" and "Points to report reached".

Now:

- F-373 **The compiled path runs `label` and `exit`: an exit is a thrown `LabelExit` that names one evaluation of its label block, and reaches it from a loop's body and from another task.** `CodeGen.forLabel` makes a new target for each evaluation of the block and takes, in a handler, the exits that name it; `CodeGen.forExit` throws `LabelExit.of(value, target)` (`runtimeSystem/LabelExit.java`). A function expression or a task whose body exits captures the target as it captures any immutable variable. A group of forked arms joins the arms that it forked before the exit passes it: at four threads every forked iteration of a parallel `for` runs to its end or to its own exit, and the label's value is the exit of the first arm in the arms' order; at one thread the iterations after the exit do not run. An exit out of an `atomic` block commits the block's transaction (F-401). So the one library's `Indexed.indexOf` compiles unchanged (copied into the test as `Holder.indexOf`). The specification's reading of an exit, which completes abruptly with its value and runs only the `finally` clauses on its way (`Specification/basic/expressions/label.tex:39-78`), settles three cases, each built on both paths: an exit leaves the evaluation of its label block in which it was made (`tests/LabelEvaluationIdentityWalk`); an exit after its label block has completed throws the libraries' `LabelException` (`Library/FortressLibrary.fss:2007`), which a `catch` may take and which, as an exception, discards an enclosing `atomic` block's writes (`compiler_tests/ExitAfterLabelCompletedCompiled`, `tests/LateExitDiscardsAtomicWalk`); and no `catch` clause takes an exit (`tests/ExitThroughCatchWalk`; walk's exits, F-470). One limit stands, with its test: a label block as a call's later argument fails verification (R-322); a `finally` clause on the exit's way runs (`compiler_tests/FinallyOnEscape`). A label block whose value joins a numeral with a number compiles and runs, the numeral at the label's expected type (P-50; `compiler_tests/LabelNumeralValueCompiled`). Test: `compiler_tests/LabelExitCompiled`, which fails with 'Can't compile Label' without `forLabel` and `forExit`. Detail: `compile-ladder/rung-label-exit/REPORT.md`, "What changed and why" and "Points to report reached".

History blocks of the range:

- Written by the gather: 2026-12-10 06:11Z · rewritten · from `explorations/compile-ladder/rung-compiled-exits-tasks/REPORT.md`, "What changed and why" · by climb batch 39d gather: rung E's record.md, folded at its landing; R-1403 is walk's late exit (cites [S2])
- Written by the gather: 2026-12-10 06:16Z · rewritten · from `explorations/compile-ladder/rung-walk-rules-triage/REPORT.md`, "1. What changed and why, row by row" · by climb batch 39d gather: rung H's record.md, its sentences of FACTS made false and its folds, at its landing; rung E's R-1403 repaired by H's late exit (cites [S3])

Report sections that the entry cites: [S33] `compile-ladder/rung-label-exit/REPORT.md`, "What changed and why".

## F-382, changed

- Size: at the base 1163 characters; at the landing 1317 characters; now 1317 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-382 **On both paths, a `typecase` arm whose name names no type in scope is a static error, 'X is undefined.'.** The disambiguator, which both paths run, resolves a clause's type as it resolves every other type: a bare arm `Id =>`, or a name in an arrow type or a static argument inside the arm, that names no type variable in scope and no declared type is a static error at the name (`compiler/disambiguator/TypeDisambiguator.java`). So a binder over every value is written `x: Any =>`, and an arm at a type parameter in scope tests against its static argument. The exception is an element of a tuple of names, as `(x, y) =>`: the disambiguator spares it and rewrites the arm into a pattern that binds it, a form of the team's own tests, so under walk an undefined name there takes a value of every type (R-1064, contested). Tests: `tests/TypecaseUndefinedArmWalk.fss`, `TypecaseUndefinedNameInArmTypeWalk.fss`, `TypecaseTypeParamArmWalk.fss`; `compiler_tests/XXXTypecaseUndefinedArmCompiled`, `XXXTypecaseUndefinedNameInArmTypeCompiled`, `TypecaseTypeParamArmCompiled`. Detail: `compile-ladder/rung-typecase-unbound-arm/REPORT.md`, "1. What changed and why".

Now:

- F-382 **On both paths, a `typecase` arm whose name names no type in scope is a static error, 'X is undefined.'.** The disambiguator, which both paths run, resolves a clause's type as it resolves every other type: a bare arm `Id =>`, or a name in an arrow type or a static argument inside the arm, that names no type variable in scope and no declared type is a static error at the name (`compiler/disambiguator/TypeDisambiguator.java`). So a binder over every value is written `x: Any =>`, and an arm at a type parameter in scope tests against its static argument. An element of a tuple of names is read as a type too, and one that names no type is refused, 'X is undefined.'; a name is bound only by a binder pattern, as `(x: ZZ32, y: ZZ32) =>`. Tests: `tests/TypecaseTupleArmUndefinedNameRefusedWalk.fss`, `compiler_tests/XXXTypecaseTupleArmUndefinedNameRefusedCompiled`, `tests/TypecaseUndefinedArmWalk.fss`, `TypecaseUndefinedNameInArmTypeWalk.fss`, `TypecaseTypeParamArmWalk.fss`; `compiler_tests/XXXTypecaseUndefinedArmCompiled`, `XXXTypecaseUndefinedNameInArmTypeCompiled`, `TypecaseTypeParamArmCompiled`. Detail: `compile-ladder/rung-typecase-unbound-arm/REPORT.md`, "1. What changed and why"; the tuple arm, `compile-ladder/rung-checker-declarations-triage/REPORT.md`, "1. What changed and why, row by row".

History blocks of the range:

- Written by the gather: 2026-12-10 06:13Z · rewritten · from `explorations/compile-ladder/rung-checker-declarations-triage/REPORT.md`, "1. What changed and why, row by row" · by climb batch 39d gather: rung C's record.md, its sentences of FACTS made false, folded at its landing (cites [S4])

Report sections that the entry cites: [S34] `compile-ladder/rung-typecase-unbound-arm/REPORT.md`, "1. What changed and why"; [S4] `compile-ladder/rung-checker-declarations-triage/REPORT.md`, "1. What changed and why, row by row".

## F-388, changed

- Size: at the base 1941 characters; at the landing 2090 characters; now 2090 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-388 **The compiler's prelude declares its seven number types as value objects, whose classes the code generator writes over the run time's payload classes.** `ZZ32`, `ZZ64`, `ZZ`, `NN32`, `NN64`, `RR32` and `RR64` are `value object`s in `CompilerBuiltin`; each object's class extends the abstract payload class `compiler/runtimeValues/F<T>`, which holds the JVM value. Descriptors, stamped instances and the RTTI's `className()` name the type by the payload class, while the RTTI's class stays the object's, so that the type lies below its traits at run time; a dotted call casts its receiver to the object's class; `F<T>.make` reaches the object's class's `make` by the name that `LibraryNames` gives: its first set names the prelude's seven, and with `FORTRESS_LIBRARY=one` the code generator writes the one library's seven over the same payload classes, named by its second set (F-396). So a program's object below a number type is refused at the compile, an overloading at `ZZ32` beside one at a program's trait is valid, a `typecase` clause at such a trait over a number is refused as unreachable, a static error that the specification's `typecase` section does not name (R-1081), and a number type named as a value does not compile (R-1082). The team first wrote these types as objects and made them traits later, to nest them and to hold the literal objects; both reasons are gone, and P-178 decides the object form (read in the history and the team's texts). Tests: `compiler_tests/NumberObjectsCompiled.test`, `compiler_tests/XXXNumberTypeExtendRefusedCompiled.test`, `compiler_tests/ComprisesMeetGenericTrait.test`. Detail: `compile-ladder/rung-number-payload-objects/REPORT.md`, "The design as built (a point to report)"; `compile-ladder/rung-first-run-one-library/REPORT.md`, "The design as built (a point to report)"; for the types' history, `reviews/carriers-ways-2026-11-13.md`, "What the team's texts say, by provenance".

Now:

- F-388 **The compiler's prelude declares its seven number types as value objects, whose classes the code generator writes over the run time's payload classes.** `ZZ32`, `ZZ64`, `ZZ`, `NN32`, `NN64`, `RR32` and `RR64` are `value object`s in `CompilerBuiltin`; each object's class extends the abstract payload class `compiler/runtimeValues/F<T>`, which holds the JVM value. Descriptors, stamped instances and the RTTI's `className()` name the type by the payload class, while the RTTI's class stays the object's, so that the type lies below its traits at run time; a dotted call casts its receiver to the object's class; `F<T>.make` reaches the object's class's `make` by the name that `LibraryNames` gives: its first set names the prelude's seven, and with `FORTRESS_LIBRARY=one` the code generator writes the one library's seven over the same payload classes, named by its second set (F-396). So a program's object below a number type is refused at the compile, an overloading at `ZZ32` beside one at a program's trait is valid, a `typecase` clause at such a trait over a number is refused as unreachable, a static error that the specification's `typecase` section does not name (R-1081), and a number type named as a value is a static error, 'ZZ32 is a type of many values, not a value.' (`compiler_tests/XXXNumberTypeAsValueCompiled.test`), as are `Boolean` and `Char` with `FORTRESS_LIBRARY=one`. The team first wrote these types as objects and made them traits later, to nest them and to hold the literal objects; both reasons are gone, and P-178 decides the object form (read in the history and the team's texts). Tests: `compiler_tests/NumberObjectsCompiled.test`, `compiler_tests/XXXNumberTypeExtendRefusedCompiled.test`, `compiler_tests/ComprisesMeetGenericTrait.test`. Detail: `compile-ladder/rung-number-payload-objects/REPORT.md`, "The design as built (a point to report)"; `compile-ladder/rung-first-run-one-library/REPORT.md`, "The design as built (a point to report)"; for the types' history, `reviews/carriers-ways-2026-11-13.md`, "What the team's texts say, by provenance".

History blocks of the range:

- Written by the gather: 2026-12-10 06:13Z · rewritten · from `explorations/compile-ladder/rung-checker-declarations-triage/REPORT.md`, "1. What changed and why, row by row" · by climb batch 39d gather: rung C's record.md, its sentences of FACTS made false, folded at its landing (cites [S4])

Report sections that the entry cites: [S35] `compile-ladder/rung-number-payload-objects/REPORT.md`, "The design as built (a point to report)"; [S36] `compile-ladder/rung-first-run-one-library/REPORT.md`, "The design as built (a point to report)"; [S37] `reviews/carriers-ways-2026-11-13.md`, "What the team's texts say, by provenance".

## F-395, changed

- Size: at the base 1301 characters; at the landing 1666 characters; now 1666 characters, over 600.
- Section now: "Execution model".

At the base:

- F-395 **Walk registers a native singleton's constructor with its values' class as it binds the singleton, so no line of a library needs to name a native object as a value for walk.** In the first pass over a component, `BuildNativeEnvironment.forObjectDecl1` applies the constructor of each singleton of a native component, `FlatString`, `Boolean`, `Char`, `NN32` and `RR32`, and `BuildEnvironments.forObjectDecl1` that of each native number object of `FortressLibrary` (`isNativeNumberObject`), `ZZ32`, `ZZ64`, `ZZ`, `NN64` and `RR64`. It does so after the run's reset of the native constructors and before any top-level variable is initialised, so a value made before the object's name is read, as a string that a native function answers, has its type. `Library/FlatString.fss` holds no `ignore(FlatString)`, so the compiled path's refusal to compile such a type's name as a value, which R-1082 holds for the number types, has no site there. The constructor objects `ReflectCollection()` and `ReflectMethod()` register theirs only when called, which `Library/Reflect.fss` does in its top-level `emptyCollection` and `placeholderMethod`. Test: `ProjectFortress/tests/NativeStringsReadyAtLoadWalk.fss`. Detail: `explorations/compile-ladder/rung-flatstring-name/REPORT.md`, "1. What changed and why".

Now:

- F-395 **Walk registers a native singleton's constructor with its values' class as it binds the singleton, so no line of a library needs to name a native object as a value for walk.** In the first pass over a component, `BuildNativeEnvironment.forObjectDecl1` applies the constructor of each singleton of a native component, `FlatString`, `Boolean`, `Char`, `NN32` and `RR32`, and `BuildEnvironments.forObjectDecl1` that of each native number object of `FortressLibrary` (`isNativeNumberObject`), `ZZ32`, `ZZ64`, `ZZ`, `NN64` and `RR64`. It does so after the run's reset of the native constructors and before any top-level variable is initialised, so a value made before the object's name is read, as a string that a native function answers, has its type. The seven number types' names are then bound to `BuildEnvironments.TypeOfManyValues`, which `Evaluator.forVarRef` refuses as a value, 'ZZ32 is a type of many values, not a value.' (`tests/NumberTypeAsValueRefusedWalk.fss`, `NumberTypeAsValueBuiltinRefusedWalk.fss`); `Boolean` and `Char` stay bound to their objects, so their names answer `true` and the character 0 (R-1409). `Library/FlatString.fss` holds no `ignore(FlatString)`, so the compiled checker's refusal of such a type's name as a value, which covers every payload object, has no site there. The constructor objects `ReflectCollection()` and `ReflectMethod()` register theirs only when called, which `Library/Reflect.fss` does in its top-level `emptyCollection` and `placeholderMethod`. Test: `ProjectFortress/tests/NativeStringsReadyAtLoadWalk.fss`. Detail: `explorations/compile-ladder/rung-flatstring-name/REPORT.md`, "1. What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-10 06:13Z · rewritten · from `explorations/compile-ladder/rung-checker-declarations-triage/REPORT.md`, "1. What changed and why, row by row" · by climb batch 39d gather: rung C's record.md, its sentences of FACTS made false, folded at its landing (cites [S4])
- Written by the gather: 2026-12-10 06:16Z · rewritten · from `explorations/compile-ladder/rung-walk-rules-triage/REPORT.md`, "1. What changed and why, row by row" · by climb batch 39d gather: rung H's record.md, its sentences of FACTS made false and its folds, at its landing; rung E's R-1403 repaired by H's late exit (cites [S3])

Report sections that the entry cites: [S38] `explorations/compile-ladder/rung-flatstring-name/REPORT.md`, "1. What changed and why".

## F-401, changed

- Size: at the base 1600 characters; at the landing 1697 characters; now 1697 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-401 **An exit out of an `atomic` block commits the block's transaction and keeps its writes, on both paths.** Compiled, the block's handler `BaseTask.leaveTransaction` commits on a `LabelExit` as `endTransaction` does at a normal end; walk's `FortressTaskRunner.doItOnce` commits on a `LabelException` as at a normal end. A commit that fails runs the block again, as at a normal end, and an exception other than an exit still discards the writes. A nested block's commit hands its writes to the outer one, whose commit on the same exit stores them. Neither path tells an exit to an enclosing label from one to a label block that has completed, so such a late exit also commits the atomic blocks it passes (R-1041, the exit after its label block has completed). Under walk a `tryatomic` block runs the same `doItOnce`, inside an `atomic` block as a nested transaction (F-466, walk's nested transactions), and passes an exit and a Fortress exception out as they are, so the exit reaches its label with the writes kept and a `catch` around it takes the exception with the writes discarded (`Evaluator.forTryAtomicExpr`). So a program may exit out of an atomic block (`Specification/basic/expressions/atomic.tex`, "Atomic Expressions"). Tests: `tests/ExitOutOfAtomicWalk.fss`, `compiler_tests/ExitOutOfAtomicCompiled`, `tests/ExitOutOfTryAtomicWalk.fss`, `tests/ThrowOutOfTryAtomicWalk.fss`. Detail: `compile-ladder/rung-exit-out-of-atomic/REPORT.md`, "What changed and why" and "The tests: failing on the base, passing after". For `tryatomic`: `compile-ladder/rung-walk-tryatomic-rethrow/REPORT.md`.

Now:

- F-401 **An exit out of an `atomic` block commits the block's transaction and keeps its writes, on both paths.** Compiled, the block's handler `BaseTask.leaveTransaction` commits on a `LabelExit` as `endTransaction` does at a normal end; walk's `FortressTaskRunner.doItOnce` commits on the Java `LabelException` of an exit to a running label as at a normal end. A commit that fails runs the block again, as at a normal end, and an exception other than an exit still discards the writes. A nested block's commit hands its writes to the outer one, whose commit on the same exit stores them. A late exit, one whose label block has completed, throws the library's `LabelException` as a Fortress exception on both paths, which discards the writes of the atomic blocks it leaves (`compiler_tests/ExitAfterLabelCompletedCompiled`, `tests/LateExitDiscardsAtomicWalk`). Under walk a `tryatomic` block runs the same `doItOnce`, inside an `atomic` block as a nested transaction (F-466, walk's nested transactions), and passes an exit and a Fortress exception out as they are, so the exit reaches its label with the writes kept and a `catch` around it takes the exception with the writes discarded (`Evaluator.forTryAtomicExpr`). So a program may exit out of an atomic block (`Specification/basic/expressions/atomic.tex`, "Atomic Expressions"). Tests: `tests/ExitOutOfAtomicWalk.fss`, `compiler_tests/ExitOutOfAtomicCompiled`, `tests/ExitOutOfTryAtomicWalk.fss`, `tests/ThrowOutOfTryAtomicWalk.fss`. Detail: `compile-ladder/rung-exit-out-of-atomic/REPORT.md`, "What changed and why" and "The tests: failing on the base, passing after". For `tryatomic`: `compile-ladder/rung-walk-tryatomic-rethrow/REPORT.md`.

History blocks of the range:

- Written by the gather: 2026-12-10 06:11Z · rewritten · from `explorations/compile-ladder/rung-compiled-exits-tasks/REPORT.md`, "What changed and why" · by climb batch 39d gather: rung E's record.md, folded at its landing; R-1403 is walk's late exit (cites [S2])
- Written by the gather: 2026-12-10 06:16Z · rewritten · from `explorations/compile-ladder/rung-walk-rules-triage/REPORT.md`, "1. What changed and why, row by row" · by climb batch 39d gather: rung H's record.md, its sentences of FACTS made false and its folds, at its landing; rung E's R-1403 repaired by H's late exit (cites [S3])

Report sections that the entry cites: [S39] `Specification/basic/expressions/atomic.tex`, "Atomic Expressions"; [S40] `compile-ladder/rung-exit-out-of-atomic/REPORT.md`, "What changed and why".

## F-417, changed

- Size: at the base 3124 characters; at the landing 3211 characters; now 3211 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-417 **A `typecase` clause whose pattern is a tuple binds its names to the elements of a tuple value, by position, on both paths.** Under walk this holds where the clause has no name of its own before the pattern, as `p:` in `p: (s: String, ZZ32) =>`, the pattern is a tuple of two or more elements with no type name before it (unlike `Leaf(i)`), and the value is a tuple. There each plain name binds to its element, a type pattern binds no name, and a nested pattern binds inside its element. So `(s: String, ZZ32) => s` gives the string, and `(first, ZZ32) => first` gives `"s"` for `("s", 3)`. Where the pattern or the value is not such a tuple, the pattern's one name binds to the whole value, since a tuple type has two or more elements (`Specification/basic/types-vals-vars.tex:324-325`), so `(s: String)` is `s: String` (fork W1 of `coordinator/CLIMB-BATCH-37.md`, section 3; `rung-walk-evaluator-small-defects/REPORT.md`, "Decisions", 2). Under walk, two `_` names in one pattern stop the run (R-1164), and so does a pattern that types one name and leaves another untyped, as `(x, y: ZZ32)` or `(x: ZZ32, y)`: 'typecase match failure!' (R-964), observed in runs. On the compiled path, `CodeGen.forTypecase` binds each name written with its type, as `(s: String, n: ZZ32)`, and each name inside the nested tuple pattern of an element, as `s` in `(ZZ32, q: (s: String, ZZ32))`, also where the element itself is named `_`. The compiled checker reads a tuple pattern nested at an element whose static type is no tuple type and does not exclude a tuple, as `Any`, as reachable, and one at an element whose type excludes a tuple, as `ZZ32`, as unreachable (`getTypeAndIdTyList`, read in the code; tested at `Any` and `ZZ32`). Limits on the compiled path: a nested pattern of one parenthesized typed name, as `(ZZ32, q: (s: String))`, is refused by the checker, where walk binds `s` (R-1301). A pattern that mixes a name without a type and a typed one, or nests a tuple of names beside a type, as `((a, b), ZZ32)`, stops the code generator (R-964); `(x, y)` and `(x, ZZ32)` compile, their names bound over `Any` (R-1064), and a call on such a name can then fail the JVM's verification at run (R-1067), observed in runs. No test calls a method on such a name typed by an intersection, the form of the one library's `app`'s arms 2 and 3 (F-386, the cast that compiles such a call). Source: `interpreter/evaluator/Evaluator.java`, `forTypecase`, `bindByPosition`, `bindNested`. Tests: `tests/TypecaseTypeOnlyElementWalk.fss`, `tests/TypecaseTupleArmMixedBinderWalk.fss`; compiled, `compiler_tests/TypecaseTupleNamesCompiled.test`, `TypecaseNestedPatternNameCompiled`, `TypecaseNestedTupleUnderAny`, `XXXTypecaseNestedTupleExcluded`. Detail: `compile-ladder/rung-walk-evaluator-small-defects/REPORT.md`, "What changed and why"; `compile-ladder/rung-kind-env-generic/REPORT.md`, "What changed and why"; the nested names, `compile-ladder/rung-codegen-fields-verification/REPORT.md`, "What changed and why"; the nested pattern's reachability, `compile-ladder/rung-checker-expressions/REPORT.md`, "What changed and why", item 4.

Now:

- F-417 **A `typecase` clause whose pattern is a tuple binds its names to the elements of a tuple value, by position, on both paths.** Under walk this holds where the clause has no name of its own before the pattern, as `p:` in `p: (s: String, ZZ32) =>`, the pattern is a tuple of two or more elements with no type name before it (unlike `Leaf(i)`), and the value is a tuple. There each plain name binds to its element, a type pattern binds no name, and a nested pattern binds inside its element. So `(s: String, ZZ32) => s` gives the string, and `(first: Any, ZZ32) => first` gives `"s"` for `("s", 3)`; `(first, ZZ32)` is refused, 'first is undefined.' (F-382). Where the pattern or the value is not such a tuple, the pattern's one name binds to the whole value, since a tuple type has two or more elements (`Specification/basic/types-vals-vars.tex:324-325`), so `(s: String)` is `s: String` (fork W1 of `coordinator/CLIMB-BATCH-37.md`, section 3; `rung-walk-evaluator-small-defects/REPORT.md`, "Decisions", 2). Under walk, two `_` names in one pattern stop the run (R-1164), and so does a pattern that types one name and leaves another untyped, as `(x, y: ZZ32)` or `(x: ZZ32, y)`: 'typecase match failure!' (R-964), observed in runs. On the compiled path, `CodeGen.forTypecase` binds each name written with its type, as `(s: String, n: ZZ32)`, and each name inside the nested tuple pattern of an element, as `s` in `(ZZ32, q: (s: String, ZZ32))`, also where the element itself is named `_`. The compiled checker reads a tuple pattern nested at an element whose static type is no tuple type and does not exclude a tuple, as `Any`, as reachable, and one at an element whose type excludes a tuple, as `ZZ32`, as unreachable (`getTypeAndIdTyList`, read in the code; tested at `Any` and `ZZ32`). Limits on the compiled path: a nested pattern of one parenthesized typed name, as `(ZZ32, q: (s: String))`, is refused by the checker, where walk binds `s` (R-1301). A pattern that mixes a name without a type and a typed one, or nests a tuple of names beside a type, as `((a, b), ZZ32)`, stops the code generator (R-964); `(x, y)` and `(x, ZZ32)` are refused where `x` and `y` name no type (F-382); a call on a binder typed above its element's type can fail the JVM's verification at run (R-1067), observed in runs. No test calls a method on such a name typed by an intersection, the form of the one library's `app`'s arms 2 and 3 (F-386, the cast that compiles such a call). Source: `interpreter/evaluator/Evaluator.java`, `forTypecase`, `bindByPosition`, `bindNested`. Tests: `tests/TypecaseTypeOnlyElementWalk.fss`, `tests/TypecaseTupleArmMixedBinderWalk.fss`; compiled, `compiler_tests/TypecaseTupleNamesCompiled.test`, `TypecaseNestedPatternNameCompiled`, `TypecaseNestedTupleUnderAny`, `XXXTypecaseNestedTupleExcluded`. Detail: `compile-ladder/rung-walk-evaluator-small-defects/REPORT.md`, "What changed and why"; `compile-ladder/rung-kind-env-generic/REPORT.md`, "What changed and why"; the nested names, `compile-ladder/rung-codegen-fields-verification/REPORT.md`, "What changed and why"; the nested pattern's reachability, `compile-ladder/rung-checker-expressions/REPORT.md`, "What changed and why", item 4.

History blocks of the range:

- Written by the gather: 2026-12-10 06:13Z · rewritten · from `explorations/compile-ladder/rung-checker-declarations-triage/REPORT.md`, "1. What changed and why, row by row" · by climb batch 39d gather: rung C's record.md, its sentences of FACTS made false, folded at its landing (cites [S4])

Report sections that the entry cites: [S41] `rung-walk-evaluator-small-defects/REPORT.md`, "Decisions"; [S42] `compile-ladder/rung-walk-evaluator-small-defects/REPORT.md`, "What changed and why"; [S43] `compile-ladder/rung-kind-env-generic/REPORT.md`, "What changed and why"; [S44] `compile-ladder/rung-codegen-fields-verification/REPORT.md`, "What changed and why"; [S45] `compile-ladder/rung-checker-expressions/REPORT.md`, "What changed and why".

## F-432, changed

- Size: at the base 1043 characters; at the landing 1043 characters; now 1043 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-432 **Walk's check of value types refuses at load a trait or object that is not a value type below a value type.** It passes the symbolic type that walk makes for a type parameter, so a type parameter bounded by a value object, such as `NN32`, loads (`FTraitOrObject.enforceValueness`, which returns at once for a `SymbolicType`). That pass follows the rule, which speaks of declarations, "all subtraits of that trait must also have the modifier value, and all objects extending that trait are required to be value objects" (`Specification/basic/traits.tex:957-960`), and a type parameter is neither (fork V1 of `coordinator/CLIMB-BATCH-31.md`, section 3). Tests: `ProjectFortress/tests/NonValueBelowValueTypeWalk.fss`, which asserts the refusal, 'non-value subtype of value type Stamp'; `TraitGenericMethodValueBoundWalk.fss` and `OverloadedGenericValueBoundWalk.fss`, which load a type parameter bounded by a value object. Detail: `compile-ladder/rung-walk-value-bound/REPORT.md`, "What changed and why", item 1, and "Decisions", item 1.

Now:

- F-432 **Walk's check of value types refuses at load a trait or object that is not a value type below a value type.** It passes the symbolic type that walk makes for a type parameter, so a type parameter bounded by a value object, such as `NN32`, loads (`FTraitOrObject.enforceValueness`, which returns at once for a `SymbolicType`). That pass follows the rule, which speaks of declarations, "all subtraits of that trait must also have the modifier value, and all objects extending that trait are required to be value objects" (`Specification/basic/traits.tex:980-983`), and a type parameter is neither (fork V1 of `coordinator/CLIMB-BATCH-31.md`, section 3). Tests: `ProjectFortress/tests/NonValueBelowValueTypeWalk.fss`, which asserts the refusal, 'non-value subtype of value type Stamp'; `TraitGenericMethodValueBoundWalk.fss` and `OverloadedGenericValueBoundWalk.fss`, which load a type parameter bounded by a value object. Detail: `compile-ladder/rung-walk-value-bound/REPORT.md`, "What changed and why", item 1, and "Decisions", item 1.

History blocks of the range:

- Written by the gather: 2026-12-10 06:30Z · rewritten · by climb batch 39d gather: citation re-mapped: git diff -U0 4fda056c14 HEAD -- Specification/basic/traits.tex, hunk @@ -694,0 +695,23 @@ (rung A's rule for a method's left-out types, 4fb4cbd293) moves :957-960 to :980-983, the same four lines

Report sections that the entry cites: [S46] `compile-ladder/rung-walk-value-bound/REPORT.md`, "What changed and why".

## F-468, added

- Size: at the base none; at the landing 1536 characters; now 1536 characters, over 600.
- Section now: "Landed semantics".

Now:

- F-468 **A compiled `try`'s `finally` clause runs on every way out of the `try` block and its clauses, and a compiled `exit` after its label block has completed throws the library's `LabelException`.** On the compiled path, under both libraries. The ways out: a normal completion, a taken `catch`, a `catch` clause that throws, an exception that no clause takes, a `forbid` clause's `ForbiddenException`, and an exit to an enclosing label; `CodeGen.forTry` runs its one copy of the `finally` block after the label that a normal completion and a taken `catch` reach, and by a handler of every `Throwable` over the block and its clauses on the other ways, and a `try` with only a `finally` clause installs no `FException` handler. Each evaluation of a label block records that it has completed, normally, by its exit or by a throw (`CodeGen.forLabel`, `runtimeSystem/LabelExit.java`); an exit from a completed evaluation throws `LabelException` as an `FException` (`LabelExit.of`; for the prelude, `compiler/runtimeValues/LibraryNames.java`'s `exceptionClass` names `CompilerLibrary`'s), which a `catch` takes and which discards an enclosing `atomic` block's writes, as any exception does. Walk's late exit: F-401. The choice a worker would get wrong without it: relying on a `finally` clause being skipped compiled, or on a late exit ending the program. Tests: `compiler_tests/FinallyOnEscape`, `TryFinallyNoCatch`, `ExitAfterLabelCompletedCompiled`. Detail: `compile-ladder/rung-compiled-exits-tasks/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-10 06:11Z · added · from `explorations/compile-ladder/rung-compiled-exits-tasks/REPORT.md`, "What changed and why" · by climb batch 39d gather: rung E's record.md, its hand-over (cites [S2])

Report sections that the entry cites: [S2] `compile-ladder/rung-compiled-exits-tasks/REPORT.md`, "What changed and why".

## F-469, added

- Size: at the base none; at the landing 2061 characters; now 2061 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-469 **A method takes a parameter type that it and the exported api leave out from the one abstract declaration that it implements: on the compiled path a trait's or object's method, under walk an object's or object expression's.** On the compiled path, after the api's types (F-370), `ApiTypeExtractor.fromImplemented` types each untyped parameter of a trait's or object's method, other than `self`, from the single abstract declaration of its name, of as many parameters and no static parameters of its own, that the types its `extends` clause names declare or inherit, at the instance that clause gives (`StaticTypeReplacer`); the parameters that the method types must match (`ExportChecker.equalTypes`). A method is abstract by its modifier, or where it has no body outside an api. No such declaration, or several distinct ones, leave the parameter untyped and refused, 'Missing parameter type for' (R-405, a function's). The return type that the method leaves out is still its body's. A method with static parameters of its own, an object expression's method and a local function are not read (`compiler_tests/XXXObjectExpressionMethodTypesFromImplemented`). So the specification's `Cons` (`SpecData/examples/basic/Object.Decl.Cons.fss`) is refused only at `cons(x)`, which implements nothing. Walk does the same for a method without static parameters of its own that an object or an object expression declares, at the object's construction (`values/Constructor.java`, `typedFromImplemented`), the return type staying the method's own; a method that a trait declares keeps `Any` there, so an object that inherits it is refused at load, 'does not define an abstract method declared in type' (R-405; `tests/XXXTraitMethodTypesFromImplementedWalk`). Tests: `compiler_tests/MethodTypesFromImplementedCompiled`, `tests/MethodTypesFromImplementedWalk`. Detail: `compile-ladder/rung-checker-declarations-triage/REPORT.md`, "1. What changed and why, row by row"; the limits of a generic method and an object expression's, its `SKEPTIC.md`, "Findings and fixes".

History blocks of the range:

- Written by the gather: 2026-12-10 06:13Z · added · from `explorations/compile-ladder/rung-checker-declarations-triage/REPORT.md`, "1. What changed and why, row by row" · by climb batch 39d gather: rung C's record.md, its FACTS hand-over with its skeptic's limits (cites [S4])
- Written by the gather: 2026-12-10 06:16Z · rewritten · from `explorations/compile-ladder/rung-walk-rules-triage/REPORT.md`, "1. What changed and why, row by row" · by climb batch 39d gather: rung H's record.md, its sentences of FACTS made false and its folds, at its landing; rung E's R-1403 repaired by H's late exit (cites [S3])

Report sections that the entry cites: [S4] `compile-ladder/rung-checker-declarations-triage/REPORT.md`, "1. What changed and why, row by row"; [S11] `SKEPTIC.md`, "Findings and fixes".

## F-470, added

- Size: at the base none; at the landing 1484 characters; now 1484 characters, over 600.
- Section now: "Landed semantics".

Now:

- F-470 **Under walk an exit leaves the evaluation of its label block in which it was made, passes every `catch` clause, and after that evaluation has completed throws the library's `LabelException`.** Each evaluation of a label block is a `LabelEvaluation` bound in its body's environment, so a function or object made in the body, called later or deeper, exits the evaluation that made it (`Evaluator.labelValue`, `forExit`, `ExitTo`). Only `finally` clauses run on the exit's way: neither a `catch` nor a `forbid` clause sees it (`Evaluator.tryValue`). An exit to an evaluation that has completed, or that finds none, throws `LabelException` as a Fortress exception, which a `catch` may take and which discards the writes of an atomic block that it leaves; an exit to a running evaluation commits the atomic blocks it passes (F-401). The choice a worker would get wrong without it: a `catch` of `Exception` around an exit does not see it. Limit: an uncaught exit without a label prints 'FortressException: LabelException', not a static error (`tests/XXXExitWithoutEnclosingLabel`). Tests: `tests/ExitThroughCatchWalk.fss` (with its `forbid` case), `tests/LabelEvaluationIdentityWalk.fss`, `tests/LateExitDiscardsAtomicWalk.fss`, `tests/LabelTest`, `tests/objectCC_label`. Detail: `compile-ladder/rung-walk-rules-triage/REPORT.md`, "1. What changed and why, row by row", items 2 and 3; the `forbid` case, its `SKEPTIC.md`, "7. Fixes, each a correction (tests and records; no code)".

History blocks of the range:

- Written by the gather: 2026-12-10 06:16Z · added · from `explorations/compile-ladder/rung-walk-rules-triage/REPORT.md`, "1. What changed and why, row by row" · by climb batch 39d gather: rung H's record.md, its FACTS hand-over (cites [S3])

Report sections that the entry cites: [S3] `compile-ladder/rung-walk-rules-triage/REPORT.md`, "1. What changed and why, row by row"; [S47] `SKEPTIC.md`, "7. Fixes, each a correction (tests and records; no code)".

## F-471, added

- Size: at the base none; at the landing 1397 characters; now 1397 characters, over 600.
- Section now: "The specification and the repository's lineage".

Now:

- F-471 **The specification's export rule refuses a component's method without a body for an api's method that is not abstract.** `Specification/basic/components/source-code.tex`, "Export Statements", with its box `revival-export-bodiless`: a method declaration of an exported trait or object declaration without the modifier `abstract` is not satisfied by a method declaration without a body, even in a trait whose `comprises` clause lists only types that define the method; the draft note that allowed it (its item 2) is out, its items 3 and 4 stand. The compiled export check builds it, 'due to different method', the team's rule of 2012 (`9f26d81d64`, `aadfc4befe`); walk compares no component with its api (R-841). The cover of the note beside the rule is stated for top-level functions only; for methods the compiled check matches header for header, and whether the text extends the cover to methods is the curator's open question (fork A1 of `coordinator/CLIMB-BATCH-39.md`; R-1348 and R-834 its siblings at the return type). Beside it, the export check refuses a component's trait member without a body that the api does not declare and that is not private, where the text allows members the api does not export (R-1417). Test: `compiler_tests/XXXApiFunctionalMethodOfComprisedObject`, a program rightly refused. Detail: `compile-ladder/rung-spec-triage-export/REPORT.md`, sections 1 to 3.

History blocks of the range:

- Written by the gather: 2026-12-10 06:18Z · added · from `explorations/compile-ladder/rung-spec-triage-export/REPORT.md`, "1. What changed and why" · by climb batch 39d gather: rung A's record.md, its FACTS hand-over (cites [S1])

Report sections that the entry cites: [S13] `Specification/basic/components/source-code.tex`, "Export Statements".

# The cited sections

Each cut at 2500 bytes. Print one whole with the query under its heading, from the worktree.

## [S1] explorations/compile-ladder/rung-spec-triage-export/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-spec-triage-export/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-spec-triage-export/REPORT.md:11-20, 2980 bytes, cut at 2500.

~~~~
## 1. What changed and why

1. **R-770, note 2 (`b3b3e1de3d`).** `source-code.tex:438-444`: "A method declaration of an exported trait or object declaration that does not include the modifier abstract is not satisfied by a method declaration without a body, which is an abstract method declaration (§methods), even where the satisfying declaration is a trait declaration whose comprises clause lists only types that declare the method with a body." Box `revival-export-bodiless` at `:445-454`. The draft note's item 2 is taken out; items 3 and 4 stand (`:479-483`). Appendix I gains "A method without a body that satisfies an exported method" (`changes.tex:6920-6994`); the covering entry's sentence on the note (`changes.tex:3602-3604`) says it held the changed words until this change. Why: the curator let the export check's refusal stand on 2026-12-08; the team's 2012 code enforces `abstract` (`9f26d81d64`, `aadfc4befe`); the note is a hidden 2009 draft that no code built (`explorations/reviews/bodiless-export-636-archaeology-2026-12-08.md`, sections 1, 3 and 6).
2. **Fork A1 (`aee8c12836`, probes only).** Both readings remain; no sentence is written (section 3, and "Decisions not taken").
3. **Item 3, the dispatch paragraph (`3fbb1f42f7`).** `overloading.tex:316-323`: "The declaration to which a call dispatches, whether or not the static call selected it, runs at the instance in which each type parameter is the intersection of the upper bounds placed on it ... The instance inferred for the call (§static-arg-inference) gives the call its static type, which bounds that instance through the return type." `:331` speaks of the declaration to which a call dispatches. The box (`:333-356`) gains the amendment and says what each path runs. `inference.tex:68-72` and `:294-301`, which said that the call invokes and runs the inferred instance, follow, with a box. Appendix I's `revival-dispatch` entry (`changes.tex:3426`) records it: Affected sections `:3430-3431`, Change `:3447-3457`, Rationale `:3479-3493`, Effect `:3497-3517`.
4. **Item 593, names in a typecase clause (`7f79f03e90`).** `typecase.tex:66-74` (grammar), `:98-113` (prose, box); `concrete-syntax.tex:1066-1072`; Appendix I "The names inside a typecase clause" (`changes.tex:6995-7068`).
5. **Item 551, an implemented method's left-out types (`9841b43d17`).** `traits.tex:695-716`, `objects.tex:252-259`, `type-inference.tex:52-53`; Appendix I's `revival-paramtype` entry (`changes.tex:4193-4195`, `:4217-4221`, `:42
~~~~

## [S2] explorations/compile-ladder/rung-compiled-exits-tasks/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-exits-tasks/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-compiled-exits-tasks/REPORT.md:11-31, 7592 bytes, cut at 2500.

~~~~
## What changed and why

| step | row | commit | file and member | test |
|---|---|---|---|---|
| 1 | R-890, R-891 | `a135d47f86` | `CodeGen.forTry` (`CodeGen.java:3048`) | `compiler_tests/FinallyOnEscape` (promoted from `XXXFinallyOnEscape`), `TryFinallyNoCatch` (promoted from `XXXTryFinallyNoCatch`) |
| 2 | R-1041 | `0d37c02012` | `CodeGen.forLabel` (`:2576`), `forExit` (`:2624`); `LabelExit.of`, `completed`, `leave` (`runtimeSystem/LabelExit.java:45-64`); `LibraryNames.exceptionClass` (`compiler/runtimeValues/LibraryNames.java:39`) | `compiler_tests/ExitAfterLabelCompletedCompiled`, rewritten |
| 2 | R-1403 | `08b29740aa` | none (walk's half, measured) | `tests/XXXLateExitDiscardsAtomicWalk.fss` |
| 3 | item 501 | `90f4dff953` | `CodeGen.joinForkedArms` (`:2435`); `BaseTask.unforkIfNotStarted` (`BaseTask.java:137`) | `compiler_tests/GroupJoinsOnJvmErrorCompiled` |
| 4 | R-876 | `729d4a2527` | `BaseTask.joinOrRun` (`:175-196`) | `compiler_tests/DrandomScheduleFreeCompiled` |
| 5 | R-987 | `e5c65dcc46` | `ParallelismAnalyzer.forComponentDoFirst`, `for_RewriteFnAppOnly` (`compiler/codegen/ParallelismAnalyzer.java:202`, `:218`) | `compiler/codegen/ForkByWorkJUTest` |
| 6 | R-1349 | `8267b60524` | `CodeGen.forObjectDecl`'s field loop, step 4 (`:6061`) | `compiler_tests/FieldInitializerReadsEarlierField` (promoted from `XXXFieldInitializerReadsEarlierField`) |
| 7 | R-996 | `60eda9af65` | `OverloadSet.split`, `ARM_ORDER` (`compiler/OverloadSet.java:394`, `:502`) | `compiler/codegen/DispatchOrderJUTest` |
| 7 | R-996 | `85e5eb1568` | `CodeGen.dumpMethodChaining`, `inWrittenOrder` (`CodeGen.java:1107`, `:1193`) | `compiler/codegen/ForwarderOrderJUTest` |

1. **R-890.** `forTry` emitted the `finally` block once, after the label that the block's normal completion and a taken `catch` reach; the rethrow and `throwForbiddenException` threw before it, an exit (a `LabelExit`, no `FException`) passed it, and a `catch` body that threw skipped it. Now one copy of the `finally` block runs after the normal ways, and a handler of every `Throwable` (type `null`) over the block and its clauses, written after the clauses' code so that nested entries come first, keeps the escaping throwable in a compiler local, runs the same copy, and throws it on. A `try` with only a `finally` clause no longer installs the `FException` handler that fell into the `finally` block with the exception on the stack, which was R-891's `VerifyError`. One copy, not one per way out as javac writes, sinc
~~~~

## [S3] explorations/compile-ladder/rung-walk-rules-triage/REPORT.md, "1. What changed and why, row by row"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-rules-triage/REPORT.md#1. What changed and why, row by row'`

explorations/compile-ladder/rung-walk-rules-triage/REPORT.md:15-27, 5255 bytes, cut at 2500.

~~~~
## 1. What changed and why, row by row

Each row has its commit on `wip/rung-walk-rules-triage`, in the section's order.

1. **R-746, an if clause of a Maybe** (3a4efb023a). `Evaluator.ifValue` took a value whose type is named `Just` of a trait named `Maybe` as true and `Nothing` as false; a clause without a binding "must be an expression of type Boolean" (`if.tex:54`), and a `Maybe` is tested by a binding. `maybeType` goes; any non-`Boolean` clause is refused, 'If clause did not return boolean'. The team's `maybeTest.fss` and `naturalsTest.fss`, lines 21-22, are respelled (section 6).
2. **R-1040, an exit through a catch** (ed8d068f7c). `Evaluator.tryValue` caught an exit as the library's object `LabelException` and offered it to the catch clauses. Each evaluation of a label block is now a `LabelEvaluation`, bound in its body's environment under `$label NAME` (and `$label ` for the innermost), running while its body runs. `forExit` looks it up in its own environment, where a function or an object made in the body finds the evaluation in which it was made, and throws `ExitTo`, a `NamedLabelException` that carries the evaluation, while that evaluation runs; `tryValue` no longer catches an exit, so only its finally clause runs on the exit's way (`label.tex:39-78`). An exit whose evaluation has completed, or that finds none, throws the library's `LabelException` as a Fortress exception (`FortressError`), which a catch clause may take and which, as an exception, discards an enclosing atomic block's writes (`FortressTaskRunner.doItOnce` commits only on a `LabelException` of Java), as the triage's item 562 answers and rung E builds compiled.
3. **R-1042, a label's evaluation** (1c32814b23). `labelValue` took any exit of its label's name; it now takes only an `ExitTo` whose target is its own `LabelEvaluation`. The recursive `descend` of `compiler_tests/LabelEvaluationIdentityCompiled` gives 102 under walk too.
4. **R-941's walk half, an abstract declaration by type assumption** (b7161ff9c7). `tag(O asif S, "d" asif String)`, where the assumed types choose `S`'s abstract `tag`, stopped with an `InterpreterBug` in `MethodClosure.applyMethod`. A declaration without a body now raises a `ProgramError` at the call: 'The call selects the abstract declaration tag(self:S,s:FortressLibrary.String):FortressLibrary.String…, which has no body to run'. The `InterpreterBug` stays for any other closure without a body.
5. **R-405's method half under walk** (531224faff). Walk ty
~~~~

## [S4] explorations/compile-ladder/rung-checker-declarations-triage/REPORT.md, "1. What changed and why, row by row"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-declarations-triage/REPORT.md#1. What changed and why, row by row'`

explorations/compile-ladder/rung-checker-declarations-triage/REPORT.md:14-35, 8546 bytes, cut at 2500.

~~~~
## 1. What changed and why, row by row

| row | commit | file and member | test |
|---|---|---|---|
| item 177 | 7386b4c4fa | `TypeWellFormedChecker.walk`, the `SObjectDecl` case: the value parameters walked with the header's analyzer | `compiler_tests/CondExtendValueParamsCompiled` with `XXXCondExtendValueParamsCompiled.test` |
| item 463 | 3f31fb2eee | `TypeWellFormedChecker.parameterTypeSpans` (the coercions' and operators' spans apart) and `numeralTypeWritten` | `compiler_tests/NumeralTypeParameterRefused` with `XXXNumeralTypeParameterRefused.test`; `XXXLiteralTypeUnwritable.test`; walk's half `tests/XXXNumeralTypeParameterWalk` |
| R-1082 (item 599) | a077da99ef | `impls/Misc.scala`, the `SVarRef` case | `compiler_tests/XXXNumberTypeAsValueCompiled.test` over `NumberTypeAsValueCompiled` |
| R-941 (item 422) | 1a3d745b4c, fe08a1a1a0 | `impls/Functionals.scala`: `selectsAbstractByAssumption`, `isAbstractMethod`, the `S_RewriteFnApp` and `SOpExpr` cases, `checkMethodInvocation` | `compiler_tests/AsIfAbstractDeclarationRefused` with `XXXAsIfAbstractDeclarationRefused.test` |
| R-405's method half (item 551) | 4408f489b4, 03d961ffc5 | `ApiTypeExtractor`: `inExtends`, `baseTypes`, `traitIndex`, `isSelf`, `implemented`, `fromImplemented`, the walk's trait, object and `SFnDecl` cases | `compiler_tests/MethodTypesFromImplementedCompiled` (link and run) |
| items 34 and 461 | 798b60d5aa | `TypeWellFormedChecker`: `sizesReadAsValues`, `readsAsValue`, the `SFunctionalRef` case | `compiler_tests/SizeAsValueTooLargeRefused` with `XXXSizeAsValueTooLargeRefused.test` |
| R-1064 (item 592) | 0d45b62e57 | `TypeDisambiguator`: `handleTypeName`'s undefined branch, `forTypecaseClause`; `typecaseTupleNames`, `tupleElementNames`, `addTupleElementNames`, `rewriteTypecaseClause` and `typeToPatternBinding` removed | `tests/TypecaseTupleArmUndefinedNameRefusedWalk` (renamed from `...BindsWalk`); `compiler_tests/TypecaseTupleArmUndefinedNameRefusedCompiled` with `XXXTypecaseTupleArmUndefinedNameRefusedCompiled.test` |
| R-1350 | e956b3f92f | `impls/Misc.scala`, the `SObjectExpr` case | `compiler_tests/ObjectExpressionFieldWithoutType` (promoted, `typecheck`) |
| R-1407 (found) | 5593b2503b | none | `compiler_tests/XXXCondExtendDottedMemberCall` |

- **Item 177.** The constructor takes its value parameters at every instance (`objects.tex:224-226`), and a conditional extension's condition scopes the extension and its members (P-151). The object's case now walks `params` beside the
~~~~

## [S5] explorations/compile-ladder/rung-checker-overriding-export/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-overriding-export/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-checker-overriding-export/REPORT.md:11-19, 2642 bytes, cut at 2500.

~~~~
## What changed and why

Commits on `wip/rung-checker-overriding-export`, in order:

1. `e7f8a7c74`, R-1094 (first launch). `checkOverridingReturnType` read a dotted method's receiver from the index's self type, the meet `T & X` of a self-typed or comprising trait, so at equal parameter types it refused an object's narrower return type. It now reads each receiver as the type that declares it, as `getterArrow` reads a getter's: `declaredReceiverArrow`, `OverloadingChecker.scala:241-250`, called at `:871`. The exclusion test keeps the meet (P-157). Appendix I's two sentences that stated the departure are out.
2. `23ee127db`, R-1107. `STypesUtil.providedAndOverridden` (`STypesUtil.scala:1701-1781`) compared an `override` with a declaration that the type inherits through a conditional `extends` entry without the entry's `where` clause, so `override f(x: ZZ32)` in `trait G[\T\] extends A[\T\] where { T extends ZZ32 }` overrode nothing of `A`'s `f(x: T)`. It now reads what an entry brings under the entry's conditions on the type's static parameters (`heldFor`, `:1743-1751`, from `TypeAnalyzer.conditionalParents`), and keeps a declaration out only where an own declaration excludes it under each entry that brings it (`:1762-1772`). Appendix I's clause that stated the refusal is out.
3. `38fa5fb24`, R-1108 and R-570, one mechanism. The per-provider loop visited only `compilation_unit.typeConses`. It now also visits each object expression of a component (`OverloadingChecker.scala:484-499`), found with the static parameters of the declarations that enclose it (`objectExpressions`, `:548-567`, as `TypeHierarchyChecker`'s finders read them), its methods gathered from its index (`IndexBuilder.buildObjectExprIndex`) as `allMethods` gathers a named type's (the new overload `STypesUtil.allMethodsOfObjectExpr(oi, analyzer)`, `STypesUtil.scala:1947-1958`). The loop's checks moved, unchanged, into one method, `checkProvider` (`OverloadingChecker.scala:527-543`), which both visits call. `providedAndOverridden` takes the index of a type that the trait table does not know (`self`, `indexOf`, `STypesUtil.scala:1713-1714`). The receiver of an object expression's own declaration is the object expression's type, its methods' self type (`receiverOf`, `OverloadingChecker.scala:254-263`): without it the Return Type check, which now reads declaring types, crashed on the first object expression that redeclares an inherited getter or dotted method, 'Not in the trait table: <object express
~~~~

## [S6] explorations/compile-ladder/rung-checker-conditional-parents/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-conditional-parents/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-checker-conditional-parents/REPORT.md:11-22, 4627 bytes, cut at 2500.

~~~~
## What changed and why

Commits, in order, each a row with its test:

1. `84c0217f7d`, R-1240. `TypeAnalyzer.ancestors` (`TypeAnalyzer.scala:1049-1053`) went through `parents`, which drops every conditional entry (`:981-986`), so a conditional parent was an ancestor at no instance. It now adds `heldConditionalParents(t)` (`:1044-1045`): each conditional parent whose constraints hold at the instance, each constraint read by `holds` (`:1039-1040`) through the subtype relation's own `condition` (`:1029-1035`, its bound parameter widened from `BaseType` to `Type`), a constraint on a type variable that the analyzer does not bind held, as there. Instantiation exclusion's `checkP` (`:553-565`) and the overloading checker's `above` (`OverloadingChecker.scala:146-152`) read it, unchanged. Test: `compiler_tests/XXXConditionalParentExclusionChecker` promoted to `ConditionalParentExclusionChecker` (`.fss` renamed, `.test` rewritten): a link and a run that prints `3`, `run_out_equals=3\n`.
2. `da09461552`, R-1302. Run once after commit 1, the expected-failure test still showed the refusal (below), so the fix is in `checkProvider` (`OverloadingChecker.scala:527-608`). It checked every declaration a provider provides with one oracle at the provider's static parameters. It now walks the provider's hierarchy once (`reach`, `:544-569`), noting for each declarer the sets of conditional entries' constraints under which the provider reaches it; the readings are the closure of those sets under union (`:576`); for each name, the declarations provided in each reading are checked together, with the reading's constraints holding (an analyzer extended by them as a where clause, `:570-573`, `:586-589`, as `heldFor` builds it), a reading that adds no declaration skipped, and a pair refused in an earlier reading reported once (`:598-601`). `typeAnalyzer` and `staticParamsInScope` are swapped for the reading and restored, so `toFunctionalMethodArrows` and the overload memo's key read them. Test: `compiler_tests/XXXOverloadConditionalExtensionChecker` promoted to `OverloadConditionalExtensionChecker`, a typecheck that passes.
3. `98de856308`, R-1252. `TypeAnalyzer.excludesClause` (`:1088-1103`) gathered the `excludes` clauses of every `extends` entry, so a type inherited a conditional parent's clause at every instance. It now follows `parents` only (`:1097`), so its memo (`TraitTable.memoExcludesClause`) stays a function of the type, and the exclusion test's `checkEC` (`:531-538`) reads
~~~~

## [S7] SKEPTIC.md, "The fix"

`facts-extract.sh 'doc:SKEPTIC.md#The fix'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 312 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#The fix                                     NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#The fix -> no such file: SKEPTIC.md

facts-extract: end of part 1 of 1

## [S8] Specification/appendices/changes.tex, "The type of a parameter that a declaration leaves out"

`facts-extract.sh 'doc:Specification/appendices/changes.tex#The type of a parameter that a declaration leaves out'`

Specification/appendices/changes.tex:4192-4257, 3948 bytes, cut at 2500.

~~~~
\subsection{The type of a parameter that a declaration leaves out}
\seclabel{revival-paramtype}

\begin{description}
\item[Affected section] \secref{type-inference-components}.
\item[Change] One box after the paragraph of \secref{type-inference-components}
that says that type inference is performed over all program constructs that
still include elided types; the paragraph is unchanged.
The box says that the compiled type checker does not yet infer the type of a
parameter that a function declaration leaves out, at top level, in a trait or
object, or local to an expression block, and refuses the component with the
message ``Missing parameter type for'' followed by the parameter's name; and
that the inference the paragraph asks for is not yet described.
Since 10~December 2026 the box also says that a method that implements an
abstract method declaration takes such a type from it instead, by the rule of
\secref{revival-implemented-types}.
\item[Rationale] This change does not follow from route~A; it follows the
revival's decision of 8~October 2026 that a local function whose parameter
type is left out is refused with a message, as a top-level function is,
instead of stopping the compiled type checker.
The inference the paragraph asks for is not described:
\chapref{type-inference} names the inference over a whole program of the types
that declarations elide among what it does not yet describe.
Before this change the compiled type checker refused such a parameter of a
top-level function or a method with that message, which no passage stated
(row~405 of the revival's gap ledger), and stopped on such a parameter of a
local function, with ``Type is not inferred'', ``TryChecker returned an untyped
expr'' or ``Result of typechecking still contains intermediate nodes'' (rows~620
to 622).
A stop of the checker is no answer that the text gives; the refusal names the
parameter, and departs from the text as the refusal at top level already did.
Inferring the types, from the uses of the parameter or from an arrow type that
the context expects, is the repair, which waits until the text describes the
inference.
The full reasoning is in
\nolinkurl{explorations/compile-ladder/rung-checker-overloading/decision-record.md}
in the revival's repository.
\item[Effect] The compiled path refuses a component that leaves out the type
of a parameter of a function declaration other than the self parameter of a
method, unless the declaration is a method of a trait or object declaration
tha
~~~~

## [S9] Specification/basic/traits.tex, "Method Declarations"

`facts-extract.sh 'doc:Specification/basic/traits.tex#Method Declarations'`

Specification/basic/traits.tex:424-716, 12359 bytes, cut at 2500.

~~~~
\section{Method Declarations}
\seclabel{methods}

\note{
hidden without settable is a static error
only within traits
not  within objects !!!
-- Sukyoung}

\note{Accessing a field by a ``naked'' identifier reference
within trait declarations are not allowed.
We require a dotted field access by a ``self.'' prefix. (08/11/08)
-- Sukyoung}

\note{Getters must always be called with the special syntax:
\EXP{\VAR{receiver}.\VAR{getterName}
}

A getter is required to have a type consistent with a corresponding setter.}

\begin{Grammar}
\emph{MdDecl} &::=& \emph{MdDef} \\
&$|$&
\option{\KWD{abstract}} \option{\emph{MdMods}} \option{\KWD{getter}}
\emph{MdHeaderFront} \emph{FnHeaderClause} \\

\emph{MdDef}  &::=& \option{\emph{MdMods}} \option{\KWD{getter}}
\emph{MdHeaderFront} \emph{FnHeaderClause}
\EXP{=} \emph{Expr} \\

\emph{AbsMdDecl} &::=&
\option{\KWD{abstract}} \option{\emph{AbsMdMods}} \option{\KWD{getter}}
\emph{MdHeaderFront} \emph{FnHeaderClause} \\

\emph{MdMods} &::=& \emph{MdMod}$^+$\\

\emph{MdMod} &::=& \emph{FnMod} $|$ \KWD{override}\\

\emph{FnMod} &::=& \emph{AbsFnMod} $|$ \KWD{private}\\

\emph{AbsFnMod} &::=& \emph{LocalFnMod} $|$
\KWD{test}\\

\emph{LocalFnMod} &::=& \KWD{atomic} $|$ \KWD{io}\\

\emph{AbsMdMods} &::=& \emph{AbsMdMod}$^+$\\

\emph{AbsMdMod} &::=& \emph{AbsFnMod} $|$ \KWD{override}\\

\emph{GetterSetterDecl} &::=& \emph{GetterSetterDef} \\
&$|$& \option{\KWD{abstract}} \option{\emph{FnMods}}
\emph{GetterSetterMod} \emph{MdHeaderFront} \emph{FnHeaderClause} \\

\emph{GetterSetterDef}  &::=& \option{\emph{FnMods}} \emph{GetterSetterMod}
\emph{MdHeaderFront} \emph{FnHeaderClause}
\EXP{=} \emph{Expr} \\

\emph{GetterSetterMod} &::=& \KWD{getter} $|$ \KWD{setter}\\

\emph{AbsGetterSetterDecl} &::=& \option{\KWD{abstract}} \option{\emph{AbsFnMods}}
 \emph{GetterSetterMod} \emph{MdHeaderFront} \emph{FnHeaderClause} \\

\emph{MdHeaderFront}  &::=& \emph{NamedMdHeaderFront}\\
&$|$& \emph{OpMdHeaderFront} \\

\emph{NamedMdHeaderFront} &::=&
\emph{Id} \option{\emph{StaticParams}} \emph{MdValParam} \\

\emph{MdValParam} &::=& \texttt( \option{\emph{MdParams}} \texttt) \\

\emph{MdParams}
&::=&
(\emph{MdParam}\EXP{,})$^*$ \options{\emph{Varargs}\EXP{,}} \emph{MdKeyword}(\EXP{,}\emph{MdKeyword})$^*$\\
&$|$&
(\emph{MdParam}\EXP{,})$^*$  \emph{Varargs}\\
&$|$& \emph{MdParam}(\EXP{,} \emph{MdParam})$^*$\\

\emph{MdKeyword} &::=& \emph{MdParam}\EXP{=}\emph{Expr} \\

\emph{MdParam} &::=& \emph{Param} \\
&$|$& \KWD{self} \\

\emph{Param} &::=& \emp
~~~~

## [S10] Specification/basic/overloading.tex, "Overloading Resolution"

`facts-extract.sh 'doc:Specification/basic/overloading.tex#Overloading Resolution'`

Specification/basic/overloading.tex:291-412, 7139 bytes, cut at 2500.

~~~~
\section{Overloading Resolution}
\seclabel{resolving-overloading}

\note{
Victor: Does this paragraph, other than the last sentence,
really belong in this section?}

To evaluate a given functional call,
it is necessary to determine which functional declaration
to dispatch to.
To do so,
we consider the declarations that are applicable to that call at run time.
If there is exactly one such declaration,
then the call dispatches to that declaration.
If there is no such declaration,
then the call is \emph{undefined}, which is a static error.
(However, see \secref{applicability-with-coercion}
for how coercion may add to the set of applicable declarations.)
If multiple declarations are applicable to the call at run time,
then we choose an arbitrary declaration among the declarations such that
no other applicable declaration is more specific than them.
A declaration with static parameters is applicable to a call at run time, as
to a static call, when some instance of it whose static arguments satisfy
their bounds is applicable to the call, so the declaration to which a call
dispatches may be one that the static call did not select.
The declaration to which a call dispatches, whether or not the static call
selected it, runs at the instance in which each type parameter is the
intersection of the upper bounds placed on it: its declared bound, \TYP{Any} if
it has none (\secref{type-param}), and the bounds that the dynamic types of the
arguments place on it through the parameter types and that the static type of
the call places on it through the return type.
The instance inferred for the call (\secref{static-arg-inference}) gives the
call its static type, which bounds that instance through the return type.
Where the type parameter is a static argument of a parameterized trait in a
parameter type, as \VAR{X} is in \EXP{t\COLON\TYP{Tag}\llbracket{}X\rrbracket},
the value of the argument fixes it, since no value belongs to two
instantiations of one parameterized trait (\secref{trait-types}); where it is
the whole type of a parameter, the dynamic type of the argument is only a
lower bound, and the type parameter is its bound under the static type of the
call.
The type parameters of the declaration to which a call dispatches are never
instantiated with \TYP{BottomType}, nor with the union of the types of the
arguments.
\revision{revival-dispatch}{The Working Draft of February 2011 did not say at
which instance a declaration with static parameters runs when dispatch reaches

~~~~

## [S11] SKEPTIC.md, "Findings and fixes"

`facts-extract.sh 'doc:SKEPTIC.md#Findings and fixes'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 323 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#Findings and fixes                          NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#Findings and fixes -> no such file: SKEPTIC.md

facts-extract: end of 

## [S12] Specification-1.0-frozen/basic/components/source-code.tex, "Export Statements"

`facts-extract.sh 'doc:Specification-1.0-frozen/basic/components/source-code.tex#Export Statements'`

Specification-1.0-frozen/basic/components/source-code.tex:288-434, 6638 bytes, cut at 2500.

~~~~
\subsection{Export Statements}
\note{
Victor's email on March 7, 2009 1:28:48 AM EST
titled "Re: Exposing a partial type hierarchy in an API"

Because the extends clause of a trait declaration in a component must be
the same as in an API exported by the component, the type hierarchy
above any trait can be determined simply by looking at the API declaring
that trait, and those APIs it imports. Fortress does not allow
components to contain private supertypes for traits in an exported API.
}

Export statements specify the APIs that a component exports.
One important restriction on components is that no \apiN\ may be both
imported and exported by the same component. This restriction helps to
avoid some (but not all) accidental cyclic dependencies.

Every component implicitly imports the Fortress core APIs;
every fortress has at least one component implementing all of these \apisN.
A \emph{preferred} component exporting these \apisN\ (configurable by the user)
is implicitly linked to
every component installed in the fortress.


A component must provide a declaration, or a set of declarations,
that \emph{satisfies} every top-level declaration in any API
that it exports, as described below.
A component may include declarations
that do not participate in satisfying any exported declaration
(i.e., a declaration of any exported API), and in particular,
no declaration modified by \KWD{private}
participates in satisfying any exported declaration.
Such declarations are not visible from outside the component.

Type aliases and dimension, unit, test and property declarations
are satisfied only by declarations that are the same.\footnote{The
declarations are compared after ASCII conversion and scanning,
and differences in the characters within whitespace elements
is permitted
provided they do not change whether the whitespace element
is line-breaking.
}
\note{Victor: what about trait/object/etc declarations with test modifier?}

A top-level variable declaration declaring a single variable
is satisfied by any top-level variable declaration
that declares the name with the same type
(in the component,
the type may be inferred).
A top-level variable declaration declaring multiple variables
is satisfied by a set of declarations (possibly just one)
that declare all the names with their respective types
(which again, may be inferred).
In either case,
the modifiers including the mutability of a variable must be the same in
the exported and satisfying declarations.
A top-level var
~~~~

## [S13] Specification/basic/components/source-code.tex, "Export Statements"

`facts-extract.sh 'doc:Specification/basic/components/source-code.tex#Export Statements'`

Specification/basic/components/source-code.tex:288-482, 9088 bytes, cut at 2500.

~~~~
\subsection{Export Statements}
\seclabel{export-statements}
\note{
Victor's email on March 7, 2009 1:28:48 AM EST
titled "Re: Exposing a partial type hierarchy in an API"

Because the extends clause of a trait declaration in a component must be
the same as in an API exported by the component, the type hierarchy
above any trait can be determined simply by looking at the API declaring
that trait, and those APIs it imports. Fortress does not allow
components to contain private supertypes for traits in an exported API.
}

Export statements specify the APIs that a component exports.
One important restriction on components is that no \apiN\ may be both
imported and exported by the same component. This restriction helps to
avoid some (but not all) accidental cyclic dependencies.

Every component implicitly imports the Fortress core APIs;
every fortress has at least one component implementing all of these \apisN.
A \emph{preferred} component exporting these \apisN\ (configurable by the user)
is implicitly linked to
every component installed in the fortress.


A component must provide a declaration, or a set of declarations,
that \emph{satisfies} every top-level declaration in any API
that it exports, as described below.
A component may include declarations
that do not participate in satisfying any exported declaration
(i.e., a declaration of any exported API), and in particular,
no declaration modified by \KWD{private}
participates in satisfying any exported declaration.
Such declarations are not visible from outside the component.

Type aliases and dimension, unit, test and property declarations
are satisfied only by declarations that are the same.\footnote{The
declarations are compared after ASCII conversion and scanning,
and differences in the characters within whitespace elements
is permitted
provided they do not change whether the whitespace element
is line-breaking.
}
\note{Victor: what about trait/object/etc declarations with test modifier?}

A top-level variable declaration declaring a single variable
is satisfied by any top-level variable declaration
that declares the name with the same type
(in the component,
the type may be inferred).
A top-level variable declaration declaring multiple variables
is satisfied by a set of declarations (possibly just one)
that declare all the names with their respective types
(which again, may be inferred).
In either case,
the modifiers including the mutability of a variable must be the same in
the exported and satisfying 
~~~~

## [S14] apis.tex, "Component and API Identity"

`facts-extract.sh 'doc:apis.tex#Component and API Identity'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 331 bytes, about 200 tokens.
Asked for, and where it is:
  doc:apis.tex#Component and API Identity                    NOT FOUND: no such file: apis.tex.md
Not found (1): doc:apis.tex#Component and API Identity -> no such file: apis.tex.md

facts-extract:

## [S15] explorations/reviews/batch-25-review.md, "Where the text, the brief or the principles split"

`facts-extract.sh 'doc:explorations/reviews/batch-25-review.md#Where the text, the brief or the principles split'`

explorations/reviews/batch-25-review.md:173-187, 5350 bytes, cut at 2500.

~~~~
### Where the text, the brief or the principles split

**1. Shared helpers repaired the prelude's values, where P-38's title says its defects are not repaired (rung U; fork 5).** P-38: "The compiler prelude's defects are not repaired: they go with it at the switch-over." (`POSITIONS.md:35`). Rung U fixed `simpleUnsignedLongArith.unsignedLongToString` and `unsignedLongWrappingNeg`, which the one library's bindings now name and the prelude binds too, so the prelude's `NN64` printing and its prefix `BOXMINUS` changed with them: 'BOXMINUS 1: 1' became 'BOXMINUS 1: 18446744073709551615' (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:825`, `:832`; `RECORD.md`, "Points to report", U; F-313). Fork 5 names the change (`CLIMB-BATCH-25.md:84`), and the record's "No question for the curator" says no fork bends a decision of his (`:72-74`); neither it nor the Fable review weighs P-38. The decision's body names the prelude's own text, its `Maybe` block, its `REM` guard and its reversed spellings, which stand; the helpers and the run-time classes `FNN32` and `FNN64` outlive the prelude, and the one library needs them right (P-58; P-37, "settles which files survive, not the designs inside them"). Climb batch 24's rung K did the same for the prelude's compiled `CHOOSE` (R-521 and R-855), read under P-37 (`reviews/batch-24-review.md`, rung K, standard 3). Default: as landed. So P-38's title is false in effect for R-326's and 860's prelude halves, and for 521 and 855 before them; the decision stands for the prelude's text (finding 4).

**2. `nextUp` and `nextDown` at a signed zero (rungs D and P; R-880).** IEEE 754-2008's nextUp of `-0.0` is the smallest positive subnormal, as Java's `Math.nextUp` gives; the team's `DirectedRounding.nextUp`, which both glue classes and both rungs' helpers call, gives the successor in IEEE's totalOrder, `0.0` (`ProjectFortress/src/com/sun/fortress/numerics/DirectedRounding.java:111-127`, its `float` twin `:25-41`). The specification names no `nextUp`; its one word on the signed zeros, "-0 is considered to be smaller than +0", is said of `MIN` and `MAX` (`Specification/basic/operators/opr-overview.tex:252`; skeptic D, "Homes"). R-880 is `CONTESTED`, and `ProjectFortress/tests/FloatNextUpSignedZeroWalk.fss` pins today's values. D.worker.1 with P.worker.2 (`PLAN.md:669`). Default: today's values.

**3. The `test` modifier on a method (rung C; its D6).** The specification's note gives `test` to a top-level function of type `() -> ()` (`Spec
~~~~

## [S16] explorations/compile-ladder/rung-forked-arguments/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-forked-arguments/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-forked-arguments/REPORT.md:14-20, 2385 bytes.

~~~~
## What changed and why

1. **Every forked arm joined** (R-947, fork P1). `CodeGen.genParallelExprs` (`compiler/codegen/CodeGen.java:1692-1774`) marks the start of the group's code, arm 0 and the joins, and ends by calling the new `joinForkedArms` (`:1645-1690`, directly above it). That method writes the handler: it stores the exception, calls `joinIfForked` on every task of the group in the arms' order, and throws the exception on. `BaseTask.joinIfForked` (`runtimeSystem/BaseTask.java:113-131`, directly above `unsafeWorthSpawning`) returns at once for a task that was never forked, and otherwise joins quietly, with the worker's current task saved and restored as `joinOrRun` does. The task locals are now disposed after the handler, not inside the join loop, so that the handler's frame still holds them.
2. **A task arm's own slot and an empty stack** (R-497 and R-322's arm case, fork P4). `CodeGen.generateTaskCompute` (`:5234-5264`) calls `mv.reserveSlot0()`, as `forFnExpr`'s `apply` does (`:3693`), and loads `this` after the arm's body, with a `SWAP`, for the result's `PUTFIELD`; before, `this` lay under the body's value across the whole body.
3. **A call's arguments forked** (R-951, forks P2 and P3). `CodeGen.evalArg` (`:7123-7196`) hands a tuple argument's elements to `forExprsParallel` where `pa.worthParallelizing` holds for the tuple (`:7135-7139`). `ParallelismAnalyzer` is not changed: it already marks an argument tuple with two compute-intensive elements, of a function call and of a method call alike (`forTupleExprOnly`, `compiler/codegen/ParallelismAnalyzer.java:186-192`).
4. **The grain** (fork G, way (a)). `Library/RangeInternals.fss:18-20` declares `private grainSize: ZZ32 = 16`; in `CompactFullParScalarRange`, `generate` (`:1320-1321`) and `loop` (`:1337-1338`) run a range of at most that many elements by `CompactFullSeqScalarRange(lo,hi).generate[\T\](red,body)` and `.loop(body)`.
5. **A correction of 1, found by a probe of R-640.** With the joins made for every `Throwable`, a stack overflow inside a join left an arm that nothing would run, and the handler waited for it without end (thread dump: one worker in `ForkJoinPool.helpJoin` under `BaseTask.joinIfForked`, 314 s of CPU; three parked). The handler now throws a `VirtualMachineError` on without the joins (`CodeGen.java:1669-1674`), which is what the base did for every exception.
~~~~

## [S17] SKEPTIC.md, "The fix and the corrections"

`facts-extract.sh 'doc:SKEPTIC.md#The fix and the corrections'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 332 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#The fix and the corrections                 NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#The fix and the corrections -> no such file: SKEPTIC.md

facts-extract

## [S18] explorations/reviews/batch-30-review.md, "2. The three forks that landed at a default"

`facts-extract.sh 'doc:explorations/reviews/batch-30-review.md#2. The three forks that landed at a default'`

explorations/reviews/batch-30-review.md:62-87, 4522 bytes, cut at 2500.

~~~~
### 2. The three forks that landed at a default

**Fork G, the grain size: landed as the plan's way (a).**
- `Library/RangeInternals.fss:20`: `private grainSize: ZZ32 = 16`, a private top-level constant beside `printLimit` (`:16`).
- In `object CompactFullParScalarRange`, `generate`'s `loop'` (`:1320-1321`) and `loop`'s `lop` (`:1337-1338`) run a range for which `0 <= (hi DOTMINUS lo) < grainSize` holds, at most 16 elements, by `CompactFullSeqScalarRange(lo,hi).generate[\T\](red,body)` and `.loop(body)`. The split above a chunk is unchanged.
- Against the plan: the same. The planner's trial wrote `hi - lo < 16`; the landed test uses the file's own wrapping operator, so a range of more than 2^31 elements does not raise (P's decision 9).
- Not changed, by plan: `StridedFullParScalarRange` still splits to single elements (`:1498-1585`).
- The count and the distance on P's tree and at the gate: 0 and 0.

**What it does to microGPT's two quick checks, from the record's measurements.**
- Both stay 7 of 7 in every run on record: the planner's probe at one thread (`compile-ladder/plan-30/PROBES.md`, probe 2), rung P at one thread and at four ('VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS' four times), rung N and its skeptic, and the commit stage on the merged tree (`climb-batch-30/gate/summary.txt`, `# microgpt-walk`).
- The losses' last bits move. In the probe the first loss equals its golden where it differed by 4.4e-16, the second differs by 4.4e-16 where it was equal, and the parameters after Adam differ by 2.8e-16 where they differed by 8.3e-17. The tolerance is 1e-12.
- No time is a measurement: walk's time decides nothing (P-29), and each pair ran under a different load (the probe 38 s and 42 s before, 33 s and 39 s after; P 40 s and 34 s at one thread, 61 s and 49 s at four under a load of 8.9; the commit stage 33 s and 39 s).
- **By reading, not run: at 16 the model's own vectors no longer split.** The flat program's sizes are `nEmbd` 16, `blockSize` 16, `nHead` 4, `headDim` 4 and `vocabSize` 27 (`explorations/run-c4/src/MicroGptFlat.fss:17`). A range of sixteen elements or fewer now runs in sequence, so a `SUM`, a `DOT` or a `BIG MAX` over a vector of the model's width forks nothing, and a range of 27 splits once, into 16 and 11. P-175's ground is that "the model's parallelism is its reductions". Finding 1.

**Fork N1, R-971 and R-979: landed by the plan's mechanism, and wider in reach than the plan's words.**
- The mechanism is the plan's default: a pool of
~~~~

## [S19] explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md, "R-996: a bridge's candidates in their declarations' places"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md#R-996: a bridge's candidates in their declarations' places'`

explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md:112-135, 3362 bytes, cut at 2500.

~~~~
### R-996: a bridge's candidates in their declarations' places (`d06e4710e5`)

`narrowingBridges` (`CodeGen.java:1590`) takes the candidates of each name in the order `byPlace` gives (`:1288`): file, then line, then column of the declaration, then the providing type's name, as the checker takes a tie's candidates (`CoercionOracle.scala:353-359`; F-408). Of two candidates neither below the other it keeps the first so met. The passes beside it that choose among the same candidates take the same order: `laterSupertraitBridges` (`:1375`, the first lowest declaration), `tupleElementsMethods` (`:1462`, the first method written at a descriptor) and `overrideBridges` (`:1318-1330`, the instance of each declaration and the first override of a declaration). `dumpOverloadedMethodChaining` chooses among the type's own declarations, which cannot tie at one parameter type, and keeps its order. `useful/MultiMap.java` is unchanged.

The test's program is a tie of its own: twelve objects `BothN() extends { Wide[\(ZZ32, ZZ32)\], Pairs }`, where `Wide[\I\]` declares `m(x: I): Wide[\I\]` with a body and `Pairs` declares `m(a: ZZ32, b: ZZ32): Pairs` with a body, both below `Top[\I\]`'s `m(x: I): Top[\I\]`; `viaTop(t: Top[\(ZZ32, ZZ32)\]) = t.m(1, 2).name()`. Each object's class is a separate draw on the base. A probe that prints the twelve, compiled on the base build under each identity-hash mode:

    default: pairs  wide  wide  pairs  pairs  pairs  wide  wide  pairs  wide  wide  wide  PASS
    hash0:   pairs  wide  pairs  pairs  wide  pairs  pairs  pairs  pairs  pairs  wide  pairs  PASS

and on this code (`d06e4710e5`'s build):

    hash0:   wide  wide  wide  wide  wide  wide  wide  wide  wide  wide  wide  wide  PASS
    default: wide  wide  wide  wide  wide  wide  wide  wide  wide  wide  wide  wide  PASS

The program breaks the Meet Rule for dotted methods, as `LeftRange2D` did, and the checker accepts it (R-1382): by the reading of section 2 of this report's R-1280, no program that the rules accept has a tie at a bridge, so the test can only be such a program. When R-1382 is fixed, its program becomes a refusal, and the test a test of that refusal.

Two cold compiles of `LibraryBuiltin/CompilerBuiltin.fss` by `d06e4710e5`'s build, into private copies of the caches without its entries, one under `-XX:+UnlockExperimentalVMOptions -XX:hashCode=0`: 17 of 241 classes differ; after the constant pool's indices are blanked and each class's methods sorted, 1 differs in the order of
~~~~

## [S20] explorations/compile-ladder/rung-compiled-exits-tasks/REPORT.md, "R-996: the two compiles under the two hash modes"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-exits-tasks/REPORT.md#R-996: the two compiles under the two hash modes'`

explorations/compile-ladder/rung-compiled-exits-tasks/REPORT.md:155-165, 2266 bytes.

~~~~
## R-996: the two compiles under the two hash modes

Cold compiles of `LibraryBuiltin/CompilerBuiltin.fss` (into a copy of the build's caches without its entries) and of the one library's fourteen components (`OneLibraryComponents.test`'s list and order, `FORTRESS_LIBRARY=one`, into an empty caches folder), once under the default identity hashes and once under `-XX:+UnlockExperimentalVMOptions -XX:hashCode=0`, by `old-fortress.sh` for the base and by the tree's `bin/fortress`, each run's classes compared by bytes and then by `javap -c -p` with the constant-pool indices blanked (members compared as a multiset for "order only"):

| code | prelude `CompilerBuiltin` | the one library's 14 components |
|---|---|---|
| base | 14 of 241 differ (1 order only) | 161 of 2,211 differ |
| `60eda9af65` (dispatch order) | 7 of 241 (4 order only) | 64 of 2,189 |
| `85e5eb1568` (and forwarders) | 3 of 241 | 37 of 2,189 |

The one library's classes fall from 2,211 to 2,189 with R-987's change: fewer task classes. The classes that still differ at `85e5eb1568`: in the prelude, `fortress/CompilerBuiltin.class` (its closure-table fields and static initializer) and two generic function classes, `CompilerBuiltin⚙$...Condition☝nest...` and `...Some☝nest...`; in the one library, `CovariantCollection.class`, `List.class`, `RangeInternals` (14: bridges in `LeftScalarRange`, `OpenScalarRange`, `ExtentScalarRange`, `RightRange2D`, `RightRange3D`, `StridedFullSeqScalarRange` and the range traits' `DefaultTraitMethods`, and `BoundedRange2D`'s, `BoundedRange3D`'s and a function expression's code), `fortress/FortressBuiltin.class`, `fortress/FortressLibrary.class`, 3 `DefaultTraitMethods` or object classes in order only (`Condition`, `ImmutableArray`, `SimpleMappedIndexed`), and 11 generic function classes (`+`, `-`, `=` twice, `CAP`, `FORWARD_CMP`, `SQCAP` four times, `SQCUP`, `ProdReduction.distribute`, `SumReduction.distribute`, counting the `List` one). Where a "code" class's instructions are the same, its offsets moved with its constant pool (an `ldc` against an `ldc_w`), which follows its members' order. On the base, the one library's 161 included 117 of `FortressLibrary`'s, most of them dispatch orders. By reading, none changes which method runs.
~~~~

## [S21] explorations/compile-ladder/plan-31/probes/probe-y.md, "6. A finding beside the question: the prelude's jars change with any change of the compiler"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-31/probes/probe-y.md#6. A finding beside the question: the prelude's jars change with any change of the compiler'`

explorations/compile-ladder/plan-31/probes/probe-y.md:125-137, 1804 bytes.

~~~~
## 6. A finding beside the question: the prelude's jars change with any change of the compiler

To see whether the second set disturbed the first, the five prelude jars of this tree were compared with the base build's, class by class, after the tree's path was rewritten in each class's constants.

    base build's jars against the base build's code, compiled again cold:        590 classes, 590 equal
    base build's jars against the base build's code over this tree's sources:    590 equal
    base build's jars against this tree's jars:                                  558 equal, 32 differ
    this tree's CompilerBuiltin, compiled twice:                                 312 classes, 16 differ
    the base build's code with -XX:hashCode=0, and with =1:                      312 classes, 18 differ each

The classes that differ hold the same methods in another order, and their dispatch methods test the same types in another order (`javap` of `CompilerBuiltin$EqualTo` and `CompilerBuiltin`). So the order in which the code generator writes methods and dispatch tests follows the JVM's identity hashes. The base's code gives the same bytes on each compile only because the default identity hash is the same sequence in each run; a changed hash mode moves the order, and this tree's code gives a different order on each compile. Which of the tree's edits unsettles it was not traced. The rehearsal saw the same for the one library ("Which copy comes first is not stable from one compile to the next", its W6).

For probe Y it means that a comparison of bytes cannot show that the prelude is undisturbed; the tests have to. For the work it means that a compiled test can pass or fail with the order (the rehearsal's W6 was such a case), and that no two builds of different code give comparable jars.
~~~~

## [S22] explorations/reviews/batch-39c-review.md, "R-996 at the curator's word, judged"

`facts-extract.sh 'doc:explorations/reviews/batch-39c-review.md#R-996 at the curator's word, judged'`

explorations/reviews/batch-39c-review.md:156-170, 6297 bytes, cut at 2500.

~~~~
#### R-996 at the curator's word, judged

**His word.** At 15:07:33 UTC: "If like you said that the fix for R996 goes into later batch, so let's make it the next one, run 3, if possible. And if not, then the very next one." (o, the coordinating session's transcript at `2026-12-09T15:07:33Z`). The "you said" is the coordinator's message of 14:58:11: "a row filed earlier (R-996) records that the code generator chooses between two equal bridge methods in an order that varies from build to build ... R-996's fix goes into a later batch" (o). At that moment R-996's row read "the order in which the code generator writes a class's methods and a dispatch method's tests follows the JVM's identity hashes, so two compiles of one source can differ in bytes" (o, `git show 2f1b01c2d1:explorations/fortress-gap-ledger.md`, its line 1272); the ledger worker rewrote it to the bridge tie before run 3 (`08dfd400fe`) (h). So his word covered both: the bridge's choice, which he was told of, and the byte order, which the row held (i).

**What D built.** The bridge passes take a name's candidates by place (section 1). Its test, `compiler_tests/BridgeTieByPlaceCompiled`, has twelve objects, each its own draw; on the base 'pairs wide wide pairs pairs pairs wide wide pairs wide wide wide' by default and 'pairs wide pairs pairs wide pairs pairs pairs pairs pairs wide pairs' under `-XX:hashCode=0`, and twelve 'wide' under both on D's code (D's REPORT.md, R-996) (h). The behaviour that took the slice off the list, a bridge that calls an abstract method on one compile and a body on another, is gone, and the test showed both draws on the base as the record asked (D2) (h, i).

**What remains, and its site.** R-996's landed line: two cold compiles of `LibraryBuiltin/CompilerBuiltin.fss` on `d06e4710e5`, one under `-XX:hashCode=0`, differ in 17 of its 241 classes, 16 in a dispatch method's order of tests between excluding arms (`GreaterThan` before or after `Unordered`; `FZZ32`, `FZZ64`, `FNN64`), 1 in the order of its methods; no method that a call reaches changes (o, `facts-extract.sh 'R-996'`). Two limits of that line (i):
- It measures the compiler's prelude, which the switch-over deletes, not the fourteen components of the one library that the compiled path moves onto; no run compared those under two hash modes (h: D's REPORT.md, R-996, names only `CompilerBuiltin`).
- It names no site. Read in the code, no run shows it: `OverloadSet.split` fills `pofuns` in the iteration order of `less
~~~~

## [S23] Specification/basic/expressions/aggregate.tex, "Array Expressions"

`facts-extract.sh 'doc:Specification/basic/expressions/aggregate.tex#Array Expressions'`

Specification/basic/expressions/aggregate.tex:117-217, 4489 bytes, cut at 2500.

~~~~
\subsection{Array Expressions}
\seclabel{array-expr}

Array element expressions are enclosed in brackets. Element expressions
along a row are separated only by whitespace.
Two dimensional array expressions are written by separating rows with
newlines or semicolons.  If a semicolon appears, whitespace before
and after the semicolon is ignored.
The parts of higher-dimensional array expressions are separated
by repeated-semicolons, where the dimensionality
of the result is equal to one plus the number
of repeated semicolons.
The type of a $k$-dimensional array expression is
\EXP{\TYP{Array}k\llbracket{}T, 0, n_{\mathrm{0}}, \cdots,
         0, n_{k-1}\rrbracket},
where $n_0, ..., n_{k-1}$
are the sizes of the array in each dimension\footnote{
As of March 2008, the Fortress library provides \EXP{\TYP{Array}k} types for
$1 \le k \le 3$.}, and where \VAR{T}, for an expression that writes no
static argument, is as follows.
Where the expression stands at a place whose declared type is an array type,
\VAR{T} is that type's element type, and each element expression is of that
type or converts into it, as a value does at a place of that type, a numeral
from its exact value.
Elsewhere \VAR{T} is the narrowest type that each element expression is or
converts into, chosen as for the arguments of a type parameter that is the
whole type of the parameters at which they are passed
(\secref{static-arg-inference}), numerals alone at the narrowest default that
holds every one of them; where there is no such narrowest type, \VAR{T} is the
union type of the types of the element expressions, each numeral at its
default.
\revision{revival-array-element-type}{The Working Draft of February 2011 gave
\VAR{T} as the union type of the types of the element expressions.
A numeral's own type is no element type, and the type of an argument that a
type parameter meets is chosen among the types into which the arguments
convert; the revival decided on 8~December 2026 that the elements of an array
expression meet by that rule.}
This type can be abbreviated as
\EXP{T [n_{\mathrm{0}}, \cdots, n_{k-1}]}.




A $k$-dimensional array \VAR{A} is indexed by placing a sequence of
$k$ indices enclosed in brackets, and separated by commas, after an expression
evaluating to \VAR{A}.
Thus, the index is rendered as a subscript.
By default, arrays are indexed from 0.  The
horizontal dimension of an array is the last dimension mentioned in the
array index.  For example:
\input{\home/basic/examples/Expr.Array
~~~~

## [S24] explorations/compile-ladder/rung-toplevel-array-literal/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-toplevel-array-literal/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-toplevel-array-literal/REPORT.md:9-22, 2779 bytes, cut at 2500.

~~~~
## What changed and why

Commit 06b90ba6cf, on `wip/rung-toplevel-array-literal`, cut from db352c1776. Three files of walk, four tests.

Walk evaluates an array literal to a paste, an `IUOTuple` (`Evaluator.forArrayElements`). In a block, `LHSEvaluator.forLValue` builds a paste into a library array when the variable has a declared type that is the array trait of the paste's rank. At the top level nothing built it: an immutable variable's cell (`LazilyEvaluatedCell`) kept the paste, and `BuildEnvironments.forVarDecl4` then compared the paste with the declared type and stopped.

1. `LHSEvaluator.libraryArray(paste, declared, at)` (`LHSEvaluator.java:120-152`) is the block's building code, moved out of `forLValue` unchanged: the element type from the declared type, the factory `arrayK[\T, sizes\]()` at the paste's extents, the copy. It returns null where the declared type is not the array trait of the paste's rank. `forLValue` calls it (`:204-206`) and keeps its other arms as they were.
2. `LHSEvaluator.topLevelArray` (`:154-168`) calls it for a top-level variable: it returns the paste itself where nothing is built, so that `forVarDecl4`'s 'Type mismatch binding' stays the report, and it reports an element that the array refuses as 'Unification error: ...' at the literal, as `Evaluator.invokeMethod` and `Fcn.functionInvocation` do for a call (`Evaluator.java:1047-1053`). Without the wrap the run printed `null`: no call encloses a top-level binding, and the `UnificationError` lost its message on its way out of the task pool.
3. `LazilyEvaluatedCell.getValueNull` (`LazilyEvaluatedCell.java:71-74`) builds the literal of an immutable variable declared with a type when the cell is first forced, before the coercion to the declared type that the cell already made. So every reader sees the array: an initializer above the declaration, a function, an importer, and `forVarDecl4`'s check, which now passes, or refuses an array of another size.
4. `BuildEnvironments.forVarDecl4`, mutable arm (`BuildEnvironments.java:764-767`), builds a `var` variable's literal before its type check. `forVarDecl3` (`:718-723`) gives the cell that a `var` holds before its initialization the declared type, so that an initializer above it that subscripts the variable sees the array and not the paste.

A field declaration takes the same passes (`BuildObjectEnvironment` extends `BuildEnvironments`), so a field of a singleton or of a constructed object that is declared with an array type and boun
~~~~

## [S25] explorations/compile-ladder/rung-walk-evaluator-where/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-evaluator-where/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-walk-evaluator-where/REPORT.md:12-27, 3724 bytes, cut at 2500.

~~~~
## 1. What changed and why

Commits on `wip/rung-walk-evaluator-where`, each pushed:

| commit | row | file and member |
|---|---|---|
| `b1d4abb81e` | R-1163 | `interpreter/evaluator/Evaluator.java`, `forMathPrimary(MathPrimary, boolean)` (`:1235-1262`): the refusal 'an exponentiation should not be immediately followed by a postfix operator' (base `:1255-1259`) goes; the loop's refusal of a subscripting or an exponentiation after an exponentiation (`:1248-1251`) stays; the comment above it says the rule as it now holds. |
| `db390ed9e8` | R-1105 | `interpreter/evaluator/values/Coercions.java`, `coerceTuple` (`:320-339`) and a new `arrayAt` (`:340-353`): a tuple element that is an array literal, at an element type that is the library's array of its rank, is built at that type by `LHSEvaluator.libraryArray`; where it is not, or an element does not fit, the element converts by coercion as before, or the tuple does not convert, and the binding's own check refuses it. |
| `22412b08b1` | R-1256 | `interpreter/evaluator/values/FGenericFunction.java`, the instance factory `Factory.make` (`:108-115`) calls a new `checkWhere` (`:119-152`): at an instance whose static arguments are not symbolic, each constraint `T extends S` of the function's own where clause on one of its type parameters must hold, else 'Ob must subtype A'; a where clause that introduces variables of its own is not checked. A call of an overload set catches the refusal as any instantiation failure and skips the declaration (`OverloadedFunction.java:2691-2695`), so the other declaration runs. |
| `be824e3ded` | R-1248 | `interpreter/evaluator/values/GenericFunctionOrMethod.java`, `GenericComparer.compare` (`:73`) ends with a new `compareWhere` (`:82-94`), over the `T extends S` constraints that the symbolic instance reads (`SingleFcn.createSymbolicInstantiation`), by `extendsOf` and `whereOf` (`:96-115`); `FGenericFunction.getSymbolic` (`:49-51`) and `GenericConstructor.getSymbolic` (`:172-181`) lose the team's TODO, and the constructor reads its object's where clause where its symbolic instance is made, through a new `GenericConstructor.getWhere` (`:196-198`). |
| `08a1c4ead0` | R-1247 | `interpreter/evaluator/EvaluatorBase.java`, `BoundingIntervals.joinPut` (`:144-150`): a type joined into a type parameter's interval that shares no subtype with its upper end is a unification error, 'Cannot unify ZZ32 with Shape, the bound of T', where the lattice's meet stopped with '** bug! Meet(ZZ32, Shape) not 
~~~~

## [S26] SKEPTIC.md, "4. My programs, old code against new"

`facts-extract.sh 'doc:SKEPTIC.md#4. My programs, old code against new'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 341 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#4. My programs, old code against new        NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#4. My programs, old code against new -> no such file: SKEPTIC.md

fact

## [S27] explorations/compile-ladder/plan-39/probes/owed-rows/REPORT.md, "2. R-1323: closed"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-39/probes/owed-rows/REPORT.md#2. R-1323: closed'`

explorations/compile-ladder/plan-39/probes/owed-rows/REPORT.md:42-63, 1640 bytes.

~~~~
## 2. R-1323: closed

**History.**
- R-1323 was measured at `0c906b96d7`.
- `d371fc0b91` (rung E of climb batch 38c) made `Coercions.coerceTuple` build an array literal inside a typed tuple. Its test is `tests/TypedTupleArrayLiteralWalk.fss`, which asserts the `ZZ32[2]` case.
- No other commit since then touches `Coercions.java` or `LHSEvaluator.java`: `git log 0c906b96d7..690f0eaa69` on those files lists only `d371fc0b91`.
- Rung E's skeptic ran `(RR64[2], ZZ32) = ([1 2], 3)` on the old and new code: 'Type mismatch binding' or 'not assignable' before, `3.0` after (`compile-ladder/rung-walk-evaluator-where/SKEPTIC.md`, section 4).

**At `690f0eaa69`, under walk:**

    bin/fortress explorations/reviews/numeral-places-audit/walk/NpArr1.fss  ->  ... arr.14 t: (RR64[2], ZZ32) = ([1 2], 3) [0][0]: RR64 1.0, exit 0
    bin/fortress TupleRR64ArrayLiteral.fss                                 ->  PASS, exit 0

`TupleRR64ArrayLiteral.fss` asserts the element's type and values in four places: a block, the top level, and a tuple binding in each.

**The compiled path** (one) refuses the same program at the checker:

    :8:24-32   Right-hand side has type (Array1[\ZZ32,0,2\], NaturalNumeral[\1,10,3\]), but declared type is (Array1[\RR64,0,2\], ZZ32).
    :9:31-33   Right-hand side has type Array1[\ZZ32,0,2\], but declared type is Array1[\RR64,0,2\].   (R-1151's own message)
    (the same at lines 11 and 16; 4 errors, exit 255)

The tuple-type form at lines 8 and 11 is filed as **R-1334**. For contrast, `t: (ZZ32[2], ZZ32) = ([1 2], 3)` passes the checker and stops at the code generator: 'Can't compile ArrayElements' (R-1245).
~~~~

## [S28] explorations/compile-ladder/rung-walk-numeral-places/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-numeral-places/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-walk-numeral-places/REPORT.md:15-40, 5027 bytes, cut at 2500.

~~~~
## 1. What changed and why

The audit's walk mechanism, built in its two halves (fork W1), then the join of numerals alone. Row by row, each with its commit on `wip/rung-walk-numeral-places`:

| Row | Commit | Fix, by file and member | Test |
|---|---|---|---|
| R-1025 | 00be6b4ecf | `Coercions.coerce` builds an array literal's paste at a place's array type (`arrayAt`) | `ArrayLiteralAssigned` (promoted from `XXXArrayLiteralAssigned`) |
| R-1322 | e8a0abd6dc | `Numerals.hasNumeral` counts a paste, so `Numerals.atReturn` (from `FunctionClosure`, `MethodClosure`) builds it at the return type | `ArrayLiteralReturnDeclaredWalk` |
| R-1323 | 8ce9da153e | none: the `RR64[2]` cell gated | `TypedTupleArrayLiteralWalk` (a cell added) |
| R-1320 | a9be999f48 | `NonPrimitive.buildEnvFromParams`: a varargs argument converts at the element type through `Coercions.coerce` before the put, its numeral's mark kept until then | `NumeralVarargsConvertsWalk` |
| R-1319, R-977 | 2303fd7008 | `Numerals.meet`, the one meeting rule; `Numerals.forInference` groups whole-type, varargs and tuple-element positions and reads each numeral as a stand-in (`DummyValue`) of the met type | `NumeralMeetingRuleWalk` |
| R-511 | 4f9283a95d | `EvaluatorBase.inferWithCoercionOrFail`: a varargs `T...` is a whole type (`addLone`) | `InferVarargs` (promoted from `XXXInferVarargsRungK`) |
| R-1249 | 37b3139414 | `EvaluatorBase.inferWithCoercionOrFail`: a tuple parameter's elements, each at its element type (`wholeTuple`) | `InferTupleMixedWidthsWalk` |
| R-395 | 923585580b | `Coercions.coercionFor` gives a `TupleCoercion`, `Coercions.apply` runs `coerceTuple`; `OverloadedFunction.bestMatchWithCoercion` keeps no choice that converts a tuple holding a numeral | `CoercionTupleOverload` (promoted from `XXXCoercionTupleOverloadRungC`) |
| R-1211 | 89567ccbb9 | none beyond R-395's and the meeting rule | `TupleOrderMixedWalk` (from `TupleOrderMixedRefused`, rewritten) |
| R-510 | e023d2a9f5 | `Evaluator.evalAt` applies a call under its expected type (`expectedCall`, `expecting`, `finishFunctionInvocation`, `invokeMethodAt`, `forOpExpr`, `applyRewriteFnApp`); `EvaluatorBase.expectResult`, `takeExpectedResult`, `inferAtExpected` and the expected type in `inferWithCoercionOrFail`; taken by `GenericFunctionOrConstructor.applyInnerPossiblyGeneric` and `DottedMethodApplication.instanceFor`, dropped by `NonPrimitive.buildEnvFromParams` and `OverloadedFunction.applyInnerPossiblyGeneric`; sources: `BuildLetEnvironm
~~~~

## [S29] explorations/reviews/omitted-types-intent-2026-11-16.md, "2. The api states the types. Built on both paths."

`facts-extract.sh 'doc:explorations/reviews/omitted-types-intent-2026-11-16.md#2. The api states the types. Built on both paths.'`

explorations/reviews/omitted-types-intent-2026-11-16.md:43-100, 2105 bytes.

~~~~
### 2. The api states the types. Built on both paths.

The api, `Shapes.fsi`, states every type once:

```fortress
api Shapes

object Rect(w: ZZ32, h: ZZ32)
    tag: String
    area(): ZZ32
    scaled(k: ZZ32): ZZ32
end

describe(r: Rect, title: String): String
origin: ZZ32

end
```

The component, `Shapes.fss`, states none:

```fortress
component Shapes
export Shapes

object Rect(w, h)                         (* left out: both types.  In full: object Rect(w: ZZ32, h: ZZ32) *)
    tag = "cm"                            (* In full: tag: String = "cm" *)
    area() = w h                          (* In full: area(): ZZ32 = w h *)
    scaled(k) = k w h                     (* In full: scaled(k: ZZ32): ZZ32 = k w h *)
end

describe(r, title) = title || " " || r.area().asString || r.tag
                                          (* In full: describe(r: Rect, title: String): String = ... *)
origin = 0                                (* In full: origin: ZZ32 = 0 *)

end
```

The program:

```fortress
component UseShapes
import Shapes.{...}
export Executable
run(): () = do
    r = Rect(6, 7)
    println describe(r, "area")
    println (r.scaled(2) + origin)
end
end
```

- What the words promise: fields, method parameters and return values without written types. This program leaves out all three kinds, and an object's parameters too.
- What is inferred, and from where: every type, from the api's declaration of the same name. This is the one rule that the team wrote down (below).
- Today: walk prints `area 42cm` and `84`. Compiled (`fortress compile Shapes.fss`, `fortress link UseShapes.fss`, `fortress run UseShapes`) prints `area 42cm` and `84`.
- The difference between the paths: the compiled checker really gives `k` the type `ZZ32` and checks the body with it (the answer to note 9 measured this: a wrong body is refused). Walk never compares a component with its api (ledger R-841). It runs because it checks nothing.

This answers the question of note 9 for a component: nothing defaults to `Any`. The signature is stated once, in the interface, and not repeated in the implementation.
~~~~

## [S30] explorations/reviews/omitted-types-intent-2026-11-16.md, "What the designers' texts and code say"

`facts-extract.sh 'doc:explorations/reviews/omitted-types-intent-2026-11-16.md#What the designers' texts and code say'`

explorations/reviews/omitted-types-intent-2026-11-16.md:284-322, 10291 bytes, cut at 2500.

~~~~
## What the designers' texts and code say

### The specification

- The sentence itself: "Although Fortress is statically and nominally typed, types are not specified for all fields, nor for all method parameters and return values. Instead, wherever possible, type inference is used to reconstruct types. In the examples throughout this specification, we often omit the types when they are clear from context." (`Specification-1.0-frozen/preliminaries/intro/nutshell.tex:76-84`; `Specification/preliminaries/intro/nutshell.tex` has the same words). The answer to note 8 records that versions 1.0 alpha, 1.0 beta and 1.0 print it too (`explorations/coordinator/tools/spec-html/answers-2026-11-15.md`, "Note 8"). Two phrases matter for the favourable reading: "wherever possible" and "when they are clear from context".
- The grammar lets the type be left out in these places: a parameter (`PlainParam ::= BindId IsType?`, `Specification-1.0-frozen/basic/functions.tex:85`), a return type (`FnHeaderClause ::= IsType? FnClauses`, `:90`; in a trait, `basic/traits.tex:385-388`), an object's parameter (`basic/objects.tex:111`), a function expression's return type (`basic/expressions/function.tex:30`).
- A variable: "`id = expr` declares `id` to be an immutable variable whose value is computed to be the value of the expression `expr`; the static type of the variable is the static type of `expr`" (`basic/variables.tex:68-75`). In a tuple of variables the types may be given "optionally eliding types that can be inferred from context" (`:107-108`). A field declaration "is syntactically identical to a top-level variable declaration ..., with the same meanings" (`basic/objects.tex:275-277`).
- A parameter with a default value: "If no type is declared for a keyword parameter, the type is inferred from the static type of its default expression." (`basic/functions.tex:171-172`).
- Where a type must be written: a varargs parameter ("cannot be omitted", `basic/functions.tex:183`); an abstract function declaration ("parameter types cannot be omitted", `:385-386`); an abstract method declaration ("parameter types cannot be omitted except for the self parameter", `basic/traits.tex:513-514`); every declaration in an api ("these declarations must include types for all variables, functions, fields, and methods; otherwise the APIs that declare them are not well-formed", `basic/components/type-inference.tex:34-36`). So the design has a clear rule for where types are stated in full: in interfaces
~~~~

## [S31] explorations/compile-ladder/rung-method-forwarders/REPORT.md, "Decisions"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-method-forwarders/REPORT.md#Decisions'`

explorations/compile-ladder/rung-method-forwarders/REPORT.md:152-161, 2769 bytes, cut at 2500.

~~~~
## Decisions

1. **The lower type's declaration replaces, not the path-wise `providedMethods`.** Ways: (a) the checker's `providedMethods`, the specification's inheritance path by path; (b) the team's rule, a declaration of a strict subtype replaces, with the comparison repaired; (c) keep `allMethodsNotIdenticallyCovered` and drop a second method of one name and descriptor as it is written. I built (a) first: it passed the two tests and then wrote `m` twice into `object O extends { X, A, B }` of the plain diamond (`ClassFormatError: Duplicate method name "m" ... in class file PDiamond$O`), a program that prints B on the base and under walk. (b) keeps that program and repairs R-990. (c) is the rehearsal's hack, whose choice depended on the order. Chosen: (b).
2. **A new function, not a repair of `removeIdenticallyCoveredMethods`.** Ways: repair the shared helper, which also feeds the dispatch methods' gathering (CodeGen.java:499, :1147 on the base) and `methodsNamed`; or a new function for the forwarders only. Chosen: the new function. The shared helper's other callers decide which declarations a dispatch method holds, a reserved point, and no test of this rung fails through them.
3. **The api's body by the checker's reading.** Ways: forward to every body-less declaration of an api's trait; forward to those without the modifier `abstract`; read the exporting component's index for a body. Chosen: the second, the checker's `isAbstractFnDecl`, with a field's getter and setter left out, since a trait's field never has a body. The third is exact but needs the component's index, which a compile against an api does not hold.
4. **The looked-up signature removes parameter 0 only where not narrowing.** Ways: remove parameter 0 in every case; or leave the narrowing call as it is. Chosen: the second. The narrowing call's signature has no leading self and its own TODO ('Buggy if narrowing self and not-self', CodeGen.java:861); no test of mine fails through it.
5. **Step 1's test shaped round R-695,** as the section above says. Way not taken: keep the object below `Tord` and wait for rung K, which would leave the test red in this rung.
6. **R-573's kin as an expected failure with a rewrite of R-573, not a new row.** The defect is R-573's by its message and its site; the new program is its self-second case, which R-571's note named.
7. **The diamond as a plain test and a new row (home 3).** The plain diamond's answer is the base's and walk's; the test guards the rule of 
~~~~

## [S32] explorations/compile-ladder/rung-method-forwarders/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-method-forwarders/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-method-forwarders/REPORT.md:11-17, 2509 bytes, cut at 2500.

~~~~
## What changed and why

Three edits of the code generator, in the members that the rung's section names.

1. **One method once (R-990; fork M1).** `CodeGen.dumpMethodChaining` gathered its candidates with `STypesUtil.allMethodsNotIdenticallyCovered`, which drops a declaration that a declaration of a strict subtype covers with an equivalent domain. It compared the two domains as schemas over each declaring trait's own static parameters, bounds included (`fullyReplacedMethodDomain`, STypesUtil.scala:1599). For `mx(self, other: T): T` in `Mmx[\T extends Mmx[\T\]\]` and in `Tord[\T extends Tord[\T\]\]` the two schemas differ in the bound, so neither covered the other, both stayed, and each got a forwarder under one name and descriptor. The gathering now calls the new `STypesUtil.allMethodsNotReplaced` (STypesUtil.scala:1748; CodeGen.java:980): a declaration is left out when another of the same name and kind, with self at the same position, is declared by a type strictly below its own and has the same parameter types without self, compared at the instance that the extends clauses give (`paramsWithoutSelfApart`, STypesUtil.scala:1780, the comparison of `providedAndOverridden`). The rule is a property of pairs of declarations, so the result does not depend on the order in which the methods are gathered.
2. **A body in an api's trait (R-732; fork M2).** The loop skipped every declaration without a body. A declaration read from an imported api never has one. `hasBodyInItsTrait` (CodeGen.java:1051) now keeps a body-less declaration whose declaring trait is named with an api and which has no `abstract` modifier, the reading of the checker's `isAbstractFnDecl`; a field's getter or setter stays skipped. The forwarder that `generateForwardingFor` then writes calls the static body, or for a generic method the closure finder, in the api trait's class of default methods, which the exporting component's jar holds.
3. **Self not first (R-571).** `generateForwardingFor` looks a forwarder up among the names and signatures of the object's dispatch methods, so as not to write it beside one. It built the signature to look up by removing parameter `selfIndex` from the static body's signature, whose self is always first; with self second it removed the first argument instead and found nothing, and the forwarder was written beside the dispatch method of the same name and descriptor. Where it is not narrowing it now removes parameter 0 (CodeGen.java:870-873). The narrowing call is u
~~~~

## [S33] explorations/compile-ladder/rung-label-exit/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-label-exit/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-label-exit/REPORT.md:12-20, 2029 bytes.

~~~~
## What changed and why

`CodeGen.java` gets two members directly above `defaultCase` (`compiler/codegen/CodeGen.java:1800-1881`), and the runtime one class, `runtimeSystem/LabelExit.java`.

- `forLabel` (`CodeGen.java:1817`) makes a new `LabelExit.Target` for each evaluation of the block and keeps it in an immutable local under the label's name. The body is compiled in a nested scope that holds that local. An exception-table entry for `LabelExit`, written after the body's code so that the entries of a label, a `try` or an `atomic` block nested in the body come first, leads to a handler that calls `LabelExit.valueAt(target)`: it answers the exit's value where the exit names this evaluation and throws every other exit on. The value is cast to the label's type.
- `forExit` (`CodeGen.java:1862`) evaluates the `with` value, or pushes `()`, loads the target's local, and throws `LabelExit.of(value, target)`.
- `LabelExit` (`runtimeSystem/LabelExit.java:14`) is a Java `Error` that is no `FException`, without a stack trace. `LabelExit.Target` (`:19`) is an `FValue`, so that a closure holds it as it holds any immutable variable.

How an exit reaches its label from a loop's body. The body of a `for` is a function expression, and an arm of a parallel group a task; each takes the variables of the enclosing block that its body names from `FreeVariables`, in which every identifier counts (`compiler/codegen/FreeVariables.java:98`), the target of an exit among them. So the closure's class gets a field for the label's local with no change to `forFnExpr`, `delegate` or `forLetFn`. The checker lets no variable in scope share a label's name ('Cannot use an existing identifier … for a 'label' expression', `scala_src/typechecker/impls/Misc.scala:704`), so the name is free in the code generator's environment of locals. The exit thrown in the closure passes the library's code, and a group of forked arms joins the arms that it forked before it throws the exit on (`CodeGen.joinForkedArms`, `CodeGen.java:1681`; P-175).
~~~~

## [S34] explorations/compile-ladder/rung-typecase-unbound-arm/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-typecase-unbound-arm/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-typecase-unbound-arm/REPORT.md:13-32, 3469 bytes, cut at 2500.

~~~~
## 1. What changed and why

`TypeDisambiguator`, the part of the phase that binds names, which walk and the compiler both run (`explorations/coordinator/map/modules-and-phases.md`, "B.4 Disambiguation"), resolved a `typecase` clause's type with a flag, `forTypecaseClause`, that let every name in the clause's type that names no type pass silently and set `rewriteTypecaseClause` (base `TypeDisambiguator.java:392-393`). Then `forTypecaseClause` made a bare arm `Id =>` the binder `Id: Any =>` (base `:246-250`), and a tuple arm a pattern of binders (`:251-258`), each element by `typeToPatternBinding`. A name in any other place of the arm's type, as in `NoSuch -> ZZ32` or `Maybe[\NoSuch\]`, was left unresolved: walk failed when the arm ran, 'Missing type NoSuch', and the compiled path refused the arrow form, 'Unbound type: NoSuch', but compiled the static-argument form with no message (section 5).

The edit (`TypeDisambiguator.java:59-61`, `:241-275`, `:398-406`):

- the flag becomes `typecaseTupleNames`, the set, by identity, of the names that are elements of a tuple arm, at any depth of nested tuples: exactly the names that `typeToPatternBinding` turns into binders (`:262-275`);
- `handleTypeName` spares only such a name; every other name that binds no type variable in scope and no declared type gets 'X is undefined.' at its span, the message of every undefined type name (`:401-406`);
- the bare-name binder rewrite is removed: a bare arm that names no type is now refused, so that branch would be reached only after the error.

A type variable in scope still binds the arm: `handleTypeName` asks `_env.hasTypeParam(n)` first and takes such a name as the variable before it looks for a declaration (`:392-393`); the clause keeps the `VarType`, which tests the value against the static argument, as the library's `instanceOf[\T\]` does (`Library/FortressLibrary.fss:39-43`).

The harness (`FileTests.java:868-878`): `InterpreterTest.thrownAtLoad` counted only an exception under `Driver.evalComponent` as a refusal at load, so the promoted test's `.test`, `load_exception_contains=NoSuchTypeHere is undefined`, read 'Failed after load' though walk refused the program as named: on the edit's first build, before this change, `harness-one.sh ... TypecaseUndefinedArmWalk.fss TypecaseUndefinedArmWalk.test` printed ' Failed after load' over '    NoSuchTypeHere is undefined.'. It now also counts a `StaticError` in the exception's chain: a static error of the phases refuses the progr
~~~~

## [S35] explorations/compile-ladder/rung-number-payload-objects/REPORT.md, "The design as built (a point to report)"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-number-payload-objects/REPORT.md#The design as built (a point to report)'`

explorations/compile-ladder/rung-number-payload-objects/REPORT.md:40-46, 1684 bytes.

~~~~
## The design as built (a point to report)

- **The payload classes:** `FZZ32`, `FZZ64`, `FZZ`, `FNN32`, `FNN64`, `FRR32`, `FRR64` in `compiler/runtimeValues/`, each `abstract` over `FValue`, holding `int`, `long`, `BigInteger` (made from its digits), `int`, `long`, `float`, `double`.
- **The table of payload objects:** `NamingCzar.payloadObjects` (`NamingCzar.java:615-623`), seven rows of the prelude's api `CompilerBuiltin`.
- **What the code generator writes for such an object:** a final class `fortress/CompilerBuiltin$T` extending the payload class and implementing the traits of its `extends` clause and `ValueObjectMark`; a constructor `(payload)V`; `static make(payload)` answering the payload class's type; forwarders for every trait's bodies; its own methods as instance methods; `getRTTI()` and the static `RTTI` field; an RTTI class whose `javaRep` is the object's class and whose `className()` names the payload class.
- **How Java code makes a value:** `FZZ32.make(int)` (and its siblings), which the wrapper generator (`compiler/nativeInterface/FortressMethodAdapter.java:139-155`), the helpers and the class loader's sizes (`FZZ32.makeSize`) call, reaches `fortress.CompilerBuiltin$ZZ32.make` through the method handle that `LibraryNames.factory` finds, by name, with the payload class's loader, without initialising the class.
- **The one name of a payload object's type:** the payload class, `com/sun/fortress/compiler/runtimeValues/FZZ32`, in every descriptor, in every stamped instance (`Box⟦com|sun|fortress|compiler|runtimeValues|FZZ32⟧`) and in the RTTI's `className()`. Only the class that holds the methods and the static `RTTI` field is the object's.
~~~~

## [S36] explorations/compile-ladder/rung-first-run-one-library/REPORT.md, "The design as built (a point to report)"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-first-run-one-library/REPORT.md#The design as built (a point to report)'`

explorations/compile-ladder/rung-first-run-one-library/REPORT.md:17-25, 4795 bytes, cut at 2500.

~~~~
## The design as built (a point to report)

- **The second set and how the class path chooses it.** `ProjectFortress/src-one` holds `FBoolean`, `FCharacter`, `FJavaString` (payload classes over `boolean`, `int`, `String`), `FJavaBufferedReader`, `FJavaBufferedWriter`, `FJavaArrayStore`, `FJavaRR64ArrayStore` (each over the one library's trait, its Java value in a field), `FValue`, `MutableFValue` and `FException` (the first set's, `asString` typed at `FValue`), `LibraryNames`, and `fortress/FortressLibrary.java`, a stub of the four traits that those classes extend. `ant compileAll` compiles it into `ProjectFortress/build-one` after the first set, and whole again when the first set changed (`build.xml:853-872`); the stamp of the implementation and the sources' fingerprint cover both folders (`build.xml:402`, the two macros), and `ant clean` deletes it. `bin/fortress_classpath:27-39` puts `build-one` before `build` where `FORTRESS_LIBRARY=one`, so the compile, the run (`bin/run_classpath` builds on it) and `junit.sh` pick it; the onelibrary track's JVM takes it by `fastTrack`'s new attribute `classesFirst` (`build.xml:1236-1251`, `:1180`, `:1310`). At a run the jars come first (`bin/run_classpath`), so the stub's classes give way to `FortressLibrary`'s.
- **The payload table's rows** (`NamingCzar.java:637-655`): the prelude's seven as before, and `FortressLibrary`'s `ZZ32`, `ZZ64`, `ZZ`, `NN64`, `RR64`, `FortressBuiltin`'s `NN32`, `RR32`, `Boolean` (payload `Z`), `Char` (`I`), and `FlatString`'s `FlatString` (`Ljava/lang/String;`). A lookup answers only a row of the library that the compile reads, FlatString counted as one of the one library's apis under the selection (`:661-675`).
- **The carried types' rows** (`NamingCzar.java:612-624`): under the selection only, since each row also enters the bare name: `FortressLibrary`'s five numbers, `JavaBufferedReader`, `JavaBufferedWriter`, `JavaArrayStore`, `JavaRR64ArrayStore`, `FortressBuiltin`'s `Char` and `FlatString`'s `FlatString` (`Boolean`, `NN32`, `RR32` are `fortLib`'s rows there). The run's copy is `runtimeSystem/Naming.java:307-322`, keyed by library. A carried parent of an `extends` clause is named by its interface (`NamingCzar.java:911`), for `FortressBuiltin`'s private objects below `JavaArrayStore` and `JavaBufferedReader`.
- **The names that the second set's LibraryNames gives** (`ProjectFortress/src-one/com/sun/fortress/compiler/runtimeValues/LibraryNames.java`): `fortress.FortressBuiltin$NN32`, `
~~~~

## [S37] explorations/reviews/carriers-ways-2026-11-13.md, "What the team's texts say, by provenance"

`facts-extract.sh 'doc:explorations/reviews/carriers-ways-2026-11-13.md#What the team's texts say, by provenance'`

explorations/reviews/carriers-ways-2026-11-13.md:313-373, 7937 bytes, cut at 2500.

~~~~
## What the team's texts say, by provenance

The dates are git's. The conversion of the history cut parent links, so a specification file's first commit is often Ryu's reorganisation of autumn 2009, not its writing (`research/authorship.md`, the caveats).

**The interpreter's library, 2007 to 2008: the team's earlier word on the shape.**

- `object Boolean`: Maessen, 2007-01-04 (`72ae6881b1`). `object Char`: Allen, 2007-11-06 (`54a128283d`). Both made `value` by Maessen, 2008-09-14 (`8a6c6aa9aa`).
- `object Float extends RR64`, `object Long extends ZZ64`: Maessen, 2008-04-15 (`900bff59b6`): "Moves all numeric types across to the new native types story."
- `value object RR32`: Ryu, 2008-07-09 (`9a842ffca9`). `BigNum`: Flood with Steele, 2008-07-10 (`e704c736f0`). `value object NN32`, `UnsignedLong`: Steele, 2008-07-21 (`dc41d50003`).
- `ZZ32` split into a trait with `Int` and `IntLiteral`: Maessen, 2008-07-15 (`fca589bbb0`). His message names the cost, which is W12: "when you stuff the results into a polymorphically-typed container (such as Maybe or List) the type variable will invariably be dynamically instantiated with Int, rather than ZZ32 as you'd expect."
- The same cost, written into the library in 2010 (`e40544c318`): "`List[\Float\]` is not type-compatible to `List[\RR64\]` and we will get the unification error" (`Library/ReflectiveQuickCheck.fss:234-236`).

Maessen wrote most of the library and of walk's glue (`research/authorship.md`, "Who wrote what").

**The specification, the Working Draft of February 2011: earlier, and the language's word.**

- A primitive is a value object: "An object declaration with the modifier value declares a value object that is called in many languages a primitive value" (`Specification/basic/objects.tex:370-371`). Booleans, floats and "integers of every precision" are value objects, and "an implementation may freely copy value objects" (`:40-46`).
- An api shows a built-in type as a trait whose comprised types are hidden: `trait Boolean ... comprises { ... }` (`Specification/basic-lib/booleans.tex:18-37`); the three dots are allowed only in an api (`Specification/basic/traits.tex:161-162`).
- A native component's meaning is the implementation's (`Specification/basic/components/source-code.tex:513-518`).

This is the shape of the interpreter's library: a trait in the api, value objects below, in a native component. It speaks for way C. It does not say whether a trait has one object or several.

**Chase's plan for unbox
~~~~

## [S38] explorations/compile-ladder/rung-flatstring-name/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-flatstring-name/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-flatstring-name/REPORT.md:11-22, 3020 bytes, cut at 2500.

~~~~
## 1. What changed and why

Walk's native objects keep their constructor in a static field of their values' Java class, which `makeNativeObject` sets (`ProjectFortress/src/com/sun/fortress/interpreter/glue/prim/FlatString.java:32-35`), and a value's type is read through it (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/FNativeObject.java:38-40`). A native singleton's `makeNativeObject` ran only when its lazily evaluated cell was first read: when walk's fourth pass forced it (`BuildEnvironments.java:650`), or earlier by a read of its name. A string that a native function answers exists before that: the component's own top-level variable `lineSeparator: String = LineSeparator()` (`Library/FlatString.fss:23`) is a native string, and its typed cell checks its type. So the team's library named the object first: `FlatString;`, respelled by the revival `ignore(FlatString);` (`Library/FlatString.fss:29-30` at 639eef1806, under the comment "This initializes the constructor for FlatString before its type is used (in the next line)"; the team's spelling at a874948ac, the same line).

The change, in two files:

- `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BuildNativeEnvironment.java:161-163` (`forObjectDecl1`, the branch of a singleton without static parameters): the native constructor is applied as soon as it is bound, `if (cl instanceof NativeConstructor) cl.applyConstructor(Collections.<FValue>emptyList());`, as `BuildEnvironments.forObjectDecl1` does for the native number objects (`BuildEnvironments.java:531-533`). Two imports (`:26`, `:33`).
- `Library/FlatString.fss`: the two lines taken out, the call and the end of its comment; `LineSeparator()` keeps its `do` block (`Library/FlatString.fss:28-30`).

Why it is ready there: `Driver.evalComponent` resets every native constructor first (`ProjectFortress/src/com/sun/fortress/interpreter/Driver.java:81`, `Init.java:44`, `NativeApp.java:273-276`), then makes the first pass over every component (`Driver.java:218-222`), and only then the passes that build types, functions and the top-level variables (`Driver.java:224-249`). `FNativeObject.type()` reads only the constructor's `selfType`, which the constructor holds from its making (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Constructor.java:144`). Each native singleton's `makeNativeObject` only registers the constructor and answers a static value (`FlatString.java:32-35`, `Boolean.java:30-33`, `Char.java:33-3
~~~~

## [S39] Specification/basic/expressions/atomic.tex, "Atomic Expressions"

`facts-extract.sh 'doc:Specification/basic/expressions/atomic.tex#Atomic Expressions'`

Specification/basic/expressions/atomic.tex:12-106, 4798 bytes, cut at 2500.

~~~~
\section{Atomic Expressions}
\seclabel{atomic}

\note{Modifiers on functionals such as \KWD{atomic} and \KWD{io} are not yet supported.}

\begin{Grammar}
\emph{FlowExpr} &::=&  \KWD{atomic} \emph{AtomicBack}\\
&$|$& \KWD{tryatomic} \emph{AtomicBack} \\

\emph{AtomicBack}
&::=& \emph{AssignExpr}\\
&$|$& \emph{OpExpr}\\
&$|$& \emph{DelimitedExpr}\\

\end{Grammar}

As Fortress is a parallel language, an executing Fortress program consists
of a set of threads (See \secref{threads-parallelism} for a discussion of
parallelism in Fortress).  In multithreaded programs,
it is often convenient for a thread to evaluate some expressions
\emph{atomically}.  For this purpose, Fortress provides \KWD{atomic}
expressions.


An \KWD{atomic} expression consists of \KWD{atomic}
followed by a \emph{body expression}.  Evaluating an \KWD{atomic}
expression is simply evaluating the body expression.  All reads and
all writes which occur as part of this evaluation will appear to occur
simultaneously in a single atomic step with respect to \emph{any}
action performed by any thread which is dynamically outside.  This is
specified in detail in \chapref{memory-model}.  The value and type of an
\KWD{atomic} expression are the value and type of its body expression.

A \KWD{tryatomic} expression consists of \KWD{tryatomic} followed by
an expression.  It acts exactly like \KWD{atomic} except that in
certain circumstances (see \secref{transactions}) it throws
\TYP{TryAtomicFailure} and discards the effects of its body.

A function or method with the modifier \KWD{atomic} acts as if its entire
body were surrounded in an \KWD{atomic} expression.
However, it is a static error if an API declares a functional \VAR{f}
with the modifier \KWD{atomic} but a component implementing the API
defines \VAR{f} whose body is an \KWD{atomic} expression without the
modifier.  Functionals with the modifier \KWD{io} cannot be called
within an \KWD{atomic} expression.  Thus, a
functional must not have both \KWD{atomic} and \KWD{io} modifiers.

When the body of an \KWD{atomic} expression completes abruptly, the
\KWD{atomic} expression completes abruptly in the same way.  If it
completes abruptly by exiting to an enclosing \KWD{label} expression,
writes within the block are retained and become visible to other
threads.  If it completes abruptly by throwing an uncaught exception,
all writes to objects allocated before the \KWD{atomic}
expression began evaluation are discarded.  Writes to newly
allocated objects are
~~~~

## [S40] explorations/compile-ladder/rung-exit-out-of-atomic/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-exit-out-of-atomic/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-exit-out-of-atomic/REPORT.md:11-18, 2506 bytes, cut at 2500.

~~~~
## What changed and why

Commits on `wip/rung-exit-out-of-atomic`: `eb2f652487` (the tests and the fix), `8bd7cfcf0a` (the expected failure of a sibling defect, R-1110), and the commit that adds this report and `record.md`.

- Compiled (`BaseTask.leaveTransaction`, `BaseTask.java:284-323`). Every compiled `atomic` block's handler takes every throwable of its body or its commit and calls `leaveTransaction` (`CodeGen.forAtomicBlock`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:2148-2181`, unchanged). An exit is a thrown `LabelExit` (F-373). `leaveTransaction` now commits the block's transaction when what leaves is a `LabelExit` (`BaseTask.java:303-309`): `transaction.TXCommit()` and `ftr.recordEndTransaction()`, the two calls of `endTransaction`. A commit that fails throws `TransactionAbortException`, which the branch takes as `t`, and the existing abort code then runs the block again where the abort names this transaction, or throws it on to the block of the ancestor that it names (`BaseTask.java:317-322`), as at a normal end, where the commit's abort reaches the same handler. Any other exception still goes through `TXLeave` and discards the writes (`:310-316`). The exit is thrown on after a commit that succeeds, so the label's handler takes it as before. A nested block's commit hands its reads and writes to its parent (`Transaction.TXCommit`, `ProjectFortress/src/com/sun/fortress/runtimeSystem/Transaction.java:302-307`), so an exit that leaves a nested block and its outer one commits the inner into the outer, then the outer.
- Walk (`FortressTaskRunner.doItOnce`, `FortressTaskRunner.java:122-148`). Walk runs an atomic block in `doItOnce`, which committed only after a normal end and gave the transaction up uncommitted in its `finally`, so the cells kept the block's writes under a transaction that stayed active and was then aborted by the next reader (`interpreter/env/ReferenceCell.java`, `getValue`). A `catch (LabelException exit)` now commits as the normal end does and throws the exit on (`:133-141`); a commit that fails aborts the transaction and throws `AbortedException`, so that `doIt` runs the block again, as at a normal end. `NamedLabelException`, walk's exit with a target, extends `LabelException`. `forAtomicExpr` and `forTryAtomicExpr` both run `doItOnce` (`interpreter/evaluator/Evaluator.java:189`, `:216`).

The code generator is unchanged, so no compiled jar changes; the edit is in the runtime, which every compiled program 
~~~~

## [S41] rung-walk-evaluator-small-defects/REPORT.md, "Decisions"

`facts-extract.sh 'doc:rung-walk-evaluator-small-defects/REPORT.md#Decisions'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 413 bytes, about 300 tokens.
Asked for, and where it is:
  doc:rung-walk-evaluator-small-defects/REPORT.md#Decisions  NOT FOUND: no such file: rung-walk-evaluator-small-defects/REPORT.md
Not found (1): doc:rung-walk-evaluator-small-defects/REPORT.md#Deci

## [S42] explorations/compile-ladder/rung-walk-evaluator-small-defects/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-evaluator-small-defects/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-walk-evaluator-small-defects/REPORT.md:11-21, 3975 bytes, cut at 2500.

~~~~
## What changed and why

Each row has its own commit on `wip/rung-walk-evaluator-small-defects`, in the section's order.

1. **R-1006** (`a66192a107`). `Evaluator.forOpExpr`'s postfix case refused an operand that is an exponentiation, 'Syntax Error: an exponentiation should not be immediately followed by a non-expression element.' The branch, the comment sentence that read the specification as refusing `a^b!`, and the helper `isExponentiation` that only it called are deleted (`Evaluator.java:954-969` now). `juxtameaning.tex:150-151` makes a static error only of an exponentiation followed by a subscripting or an exponentiation; its refusal stays (`Evaluator.java:1249`). The other refusal that the section keeps (`:1255-1259`) is not of that rule: it refuses a math primary that ends in an exponentiation where a postfix operator follows, so `a[1]^2!` stays refused, 'an exponentiation should not be immediately followed by a postfix operator.' (skeptic's correction; R-1163, `tests/XXXPostfixAfterSubscriptPower.fss`). The deleted helper also answered true for a postfix application, so `x!!` is no longer refused either; the specification does not refuse it. Test: `PostfixAfterExponentiation` (promoted from `XXXPostfixAfterExponentiation`), `n^2!` is 1009 and `n^T!` 1103, the compiled path's values in R-1006.
2. **R-1068 and R-1065** (`9b5488b4e0`). `forTypecase` paired a pattern's collected names with the elements from the first, and bound a single name to the whole value. Now, where the clause has no name, its pattern is a tuple (no type name, more than one binding: `isTuplePattern`, `Evaluator.java:1485-1488`) and the value an `FTuple`, `bindByPosition` (`:1492-1509`) binds each plain pattern's name to the element at its position, binds no name for a type pattern, and binds a nested pattern inside its element (`bindNested`, `:1511-1517`). A pattern that is no tuple keeps today's binding of a single name to the whole value. Tests: `TypecaseTypeOnlyElementWalk` (promoted from `XXXTypecaseTypeOnlyElementWalk`); `TypecaseTupleArmMixedBinderWalk`, whose first assert now asserts the element. R-1064, whether an undeclared name in a tuple arm is a binder, is not settled by this: the test keeps today's reading of that form.
3. **R-1022 and R-1024** (`836dba2d5e`). `LHSEvaluator.forLValue` stored the array that `libraryArray` builds with `putValue`. It now refuses it where `!outerType.typeMatch(theArray)`, with `forVarDecl4`'s message (`LHSEvaluator.java:206-215`), and bi
~~~~

## [S43] explorations/compile-ladder/rung-kind-env-generic/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-kind-env-generic/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-kind-env-generic/REPORT.md:9-17, 3698 bytes, cut at 2500.

~~~~
## What changed and why

Three edits of `CodeGen.java`, at commit `18d5b51578` (tests first in `33f3e89713`):

1. **The constructor** (`CodeGen.java:498-502`). For each type of the component, the code generator reads the methods that the type inherits, to find the functional methods it must emit for it (`STypesUtil.properlyInheritedMethodsNotIdenticallyCovered`). It read them with the component's analyzer, whose kind environment holds no static parameter. Where a supertype's `comprises` clause lists a type at a `where`-clause variable, the subtype test that compares two inherited methods' owners opens that variable and compares it with the type's own parameter (`TypeAnalyzer.pSubInner`, `scala_src/types/TypeAnalyzer.scala:208` and `:225`, through `:281` and `:298`), and the lookup of that parameter stops: `TypeAnalyzer.scala:1102`. The edit reads them with the type's static parameters and `where` clause in the kind environment. This is R-812's site (`P812b`, below: 'Y is not in the kind env', `Y` the object `Ci`'s own parameter).
2. **A generic function's or generic method's body** (`GenericMethodBodyMakerFnDecl.generateGenericMethodBody`, `CodeGen.java:2749-2756`). The template's body was compiled by a `CodeGen` whose analyzer held only the enclosing trait's or object's parameters, never the function's own. The edit compiles it in a nested `CodeGen` whose analyzer holds the declaration's static parameters and `where` clause; for a generic method the declaration is `convertGenericMethodToClosureDecl`'s, whose parameters are the receiver's parameter, the method's own and the trait's (`CodeGen.java:2890-2893`). Behind the constructor's wall stood this one: a dotted call, in a generic body, of a member of a type below a `where`-clause `comprises`, at a type that names the function's parameter, stops in `methodsNamed` (`CodeGen.java:7077`), from `callTakesTupleBoxed` (`P812g`, below), the path that F-34 names behind `ArrayList` (`genericMethodTakesOneParameter` reaches `methodsNamed` too).
3. **`forTypecase`** (`CodeGen.java:2541-2546`, new members `namesTupleElements` and `bindElementsAndGenerateClauseBody` at `:2578-2610`). The code generator bound a clause's own name (`x: T =>`, R-351's repair) but left unbound the names of a clause's tuple pattern, `(a': T, b': U) =>`. A read of such a name fell to `forVarRef`'s fresh-import path, which treats the name as a top-level variable and normalizes its type (`CodeGen.java:6941`): in a generic function, where the t
~~~~

## [S44] explorations/compile-ladder/rung-codegen-fields-verification/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-codegen-fields-verification/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-codegen-fields-verification/REPORT.md:9-79, 10923 bytes, cut at 2500.

~~~~
## What changed and why

Three of the six rows are fixed, each with its test first and its own commit; three are reported not small (fork X3) and stay open, each with its whole new line in `record.md`.

- **R-1104** (af4710c9e). `forObjectDeclPrePass` put each field of a tuple binding into the object's instance fields with the whole right side as its initializer, unless the right side was a tuple expression of as many elements. A call there was run once per field, and the whole tuple stored into a field of an element type failed verification. A binding whose right side is no such tuple expression is now one entry, `TupleBindingFields`, a `VarCodeGen` whose `assignValue` takes the tuple on the stack, gives each field its element through the tuple's typed getters, then pops it (`CodeGen.java:349-379`); `forObjectDeclPrePass` makes it after its loop over the binding's names (`:5437-5486`). The constructor's code, `instanceInitForObject`, is unchanged: the entry's type is the right side's tuple type, so `forExprsSerial` and `genParallelExprs` evaluate it once and call its `assignValue`, as for any field. A `var` field goes through its cell's `firstWrite`, as before.
- **R-1158** (5ebe827b8). `generateTypeReference` built a tuple or arrow static argument from its elements, but an element that was neither a trait type, a type variable nor `Any` went back to `generateTypeReference` with a null name. The two cases are now `generateTupleTypeReference` and `generateArrowTypeReference`, and each element goes through `generateElementTypeReference`, which handles a trait type, a type variable, `Any`, a tuple and an arrow, and refuses any other with the method's own `CompilerError` ("Only handling some static args of generic types in extends clause") (`CodeGen.java:6899-6904`, `:6983-7034`).
- **R-1258** (fc4c20d5c). `bindElementsAndGenerateClauseBody` bound each top-level name of a clause's tuple pattern to its element and skipped the nested pattern of an element, so a name inside it was compiled as a reference to a top-level variable, a class that does not exist. `bindElements` binds the nested pattern's names to the elements of the element, recursively, keeping the element itself for the element's own name; `namesTupleElements` (with `namesNestedElements`) counts a nested name, so a clause whose element is named `_` binds its nested names too (`CodeGen.java:2788-2844`).
- **R-724** (not small; `Specification/appendices/changes.tex:3150-3153`, 50dc03071). See "R-724" 
~~~~

## [S45] explorations/compile-ladder/rung-checker-expressions/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-expressions/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-checker-expressions/REPORT.md:15-25, 8347 bytes, cut at 2500.

~~~~
## What changed and why

Each row in its own commit, its test with it, on the branch `wip/rung-checker-expressions` from dc5a8bd2c.

1. **R-1156, a `try` with a `finally` clause** (65aebf9ce). The `STry` case of `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Misc.scala` (`:799-850`) joined the finally block's type into the `try`'s, as its team comment said ('the resulting type is the join of try, catches, and finally', `:786` at dc5a8bd2c; `:755` at the team's a874948ac). It now checks the finally block at `()`, `checkExpr(b, Types.VOID, errorString("A finally clause"))` (`:844`), and types the `try` as the join of its block's and its `catch` clauses' types, as `Specification/basic/expressions/try.tex:87` ("The type of this expression block must be ()") and `:103` (the `try`'s type "is the union of the type of the try block and the types of all the right-hand sides of the catch clauses") give. The four numeral joins of `impls/Functionals.scala`, `tupleJoin` (`:1508`), `numeralResult` (`:1538`), `joinNumerals` (`:1561`) and `joinInto` (`:1594`), matched a `try` only without a `finally` clause (`STry(..., None)`); they now take one with a `finally` clause by its block and `catch` clauses and keep the clause, so `y = try 4 catch e Exception => 5 finally println("fin") end` binds the `ZZ32` 4. The team's `compiler_tests/Compiled9.af.fss`, `z := try ... finally 4 end`, is now refused at its finally clause; its `XXX9af.test` keeps the three errors and respells the third. Test: `compiler_tests/TryFinallyValueCompiled`, promoted from `XXXTryFinallyValueCompiled`, a link and a run with the block's value and the numeral case.
2. **R-1151, a numerals' array literal at a declared number array type, in part** (2e5c9aa0f). The `SArrayElements` case (`Misc.scala:887-`) typed the literal at the join of its elements' types, for numerals the union of their numeral types. A new member, `numeralsAtDefault` (`:994-1015`), converts each element of an outermost literal without static arguments whose every element is a numeral, through nested rows, into the narrowest default that holds them all, `Functionals.numeralDefault`, by the numeral's own coercion where its type is not already a subtype, as `Functionals.numeralInto` does; the case's own code then types the literal from the converted elements. To reach `numeralDefault`, `Misc`'s self type names `Functionals` (`:59`). Test: `one_library_tests/OneLibraryNumeralArrayLiteral`, a typecheck, with `g: RR64[3] = 
~~~~

## [S46] explorations/compile-ladder/rung-walk-value-bound/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-value-bound/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-walk-value-bound/REPORT.md:11-16, 2300 bytes.

~~~~
## What changed and why

1. `FTraitOrObject.enforceValueness` (ProjectFortress/src/com/sun/fortress/interpreter/evaluator/types/FTraitOrObject.java:102-103) returns at once for a `SymbolicType`. The check refuses a type that is not a value type below a value type. The symbolic type that walk makes for a type parameter is a trait type that extends its bound, and where the bound is a value object the check refused it. A declared type that is not a value type is still refused below a value type.
2. The load check, `completeOverloadingCheck` (OverloadedFunction.java:513-527). The team's shortcut takes two parameter lists to exclude where every parameter at which they differ is an object type of one of them. For an own generic beside a declaration without static parameters whose domain lies inside the generic's declared domain (`plainInsideGeneric`, :837), the pair is now first read on its declared domains (`validOnDeclaredDomains`, :792). A reading that names a rule refuses the pair with that rule's message. A valid reading, and a reading that does not read the pair, leave the pair accepted as before. A Return Type Rule reading against a more specific declaration that writes no return type (`writesReturnType`, :862) is not acted on.
3. The reading on declared domains, plain declaration inside the generic one (OverloadedFunction.java:814-820). It was: the plain result below the generic result, its type parameters standing for themselves. It is now that, or `returnRuleAtObjectArguments` (:882): each static parameter that the generic's return type mentions is fixed by a static argument of one of its parameter types, or the generic returns that type parameter itself and the plain declaration has, at a parameter whose type in the generic is that type parameter, an object type below which its result lies; and the plain result lies below the result of the instance that holds the plain domain. An argument at an object type has that type itself, so every instance of the generic that applies returns a type at or above it. Below a trait type a lower argument selects a lower instance, so a trait type gives nothing.
4. `Specification/basic/inference.tex:267-268`: the box names the declared return type and the field of an object, R-1036, beside the immutable top-level variable.
~~~~

## [S47] SKEPTIC.md, "7. Fixes, each a correction (tests and records; no code)"

`facts-extract.sh 'doc:SKEPTIC.md#7. Fixes, each a correction (tests and records; no code)'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 374 bytes, about 300 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#7. Fixes, each a correction (tests and records; no code) NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#7. Fixes, each a correction (tests and records; no code) 
