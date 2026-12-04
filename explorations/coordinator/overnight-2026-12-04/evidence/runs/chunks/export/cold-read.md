<!-- Cold read of runs/chunks/export/clean.txt: 25 FACTS entries, read with only CLAUDE.md and the fortress-repo skill (core and references other than revival-changes.md and sources.md). -->

# Cold read: export chunk (25 entries)

Context used: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, and from its `references/`: `compiler.md` (count stage, distance stage, "The checker's time", "Traps of the compiled path", the natives' rewrite), `gate.md`, `records.md`, `library.md` ("Designing a change"), `interpreter.md` (walk's export and ambiguity-order notes), `tests-running.md` (tracks), `tests-writing.md` (`XXX` test). Nothing else.

## Points that cut across entries

1. **"the twelve"** (F-53, F-286, F-290, F-111). No entry names the twelve components. The skill names "fourteen" and says `one_library_tests/OneLibraryComponents.test` lists them, so a worker can derive the twelve as the fourteen minus `CovariantCollection` and `OneShotFlag`, but only by inference. Unclear wording.
2. **Conflict with the skill on the export check.** F-282 says the check matches an object's value parameters "by their names in order" and that a component getter meets an api field that is not `hidden`. The skill says the opposite: `library.md`, "Designing a change": value parameter "by its type and its modifiers other than `var`, but not by its name", and a field is not met by a component getter ("declare a field in the component too", R-842); `compiler.md`, "Traps of the compiled path": "The export check compares no value parameter's name" (R-839). A worker holding both cannot tell which is current. The entries are self-consistent (F-282, F-286, F-297); the skill looks stale, but a cold reader cannot settle it.
3. **`XXX` tests named as gates of a correct behaviour** (F-43, F-65). The skill defines an `XXX` test as an expected failure that asserts the specification's answer and fails today. How such a test "gates" a memo's correctness, or "checks that the memo answers exactly", is not explained. Unclear wording, or a missing link.
4. **"context"** (F-43, F-65, F-235): "answers that read no context", "every signature of that context", "an answer that read the context is marked". Never defined; the skill has no checker sense of the word. Read as the typing environment (bounds of type variables in scope) or as the scope in which a pair is checked, which are not the same thing. Implementation concept I lack.
5. **"rung", "climb batch", "manifest", "worker's choice"** are project terms. "climb batch N" reads as a named landed batch (the skill's `climb-batch-` folders); "rung" as one unit of work under `compile-ladder/`; neither is defined. "manifest" (a rung's manifest, F-53) is not defined at all.

## F-42

- **Established:** In the compiled checker, `StaticChecker.checkCompilationUnit` checks each api or component in stages and stops early: if the type well-formedness check (or any stage before it) reports errors, the overloading check is skipped; if the overloading check reports errors, a component's export check is skipped.
- **Conditions:** Per compilation unit. Holds in the compiled checker as called by `checkCompilationUnit`; the distance stage runs every stage regardless (F-53), so this governs the count stage and a plain compile.
- **Consequence:** A unit's count shows only its first failing stage's errors; later stages' errors are hidden, and fixing an early error can raise the count (the skill, `compiler.md`, says this; the entry does not).
- **Evidence:** Read in the code. Detail: `perf-probes/nat/zero.md`, before section 1.
- **Could not resolve:**
  - "overloading and return-type checks" (title): is the return-type check a separate stage, or the Return Type Rule inside the overloading check? The skill says the overloading check "also compares the overloads' return types", so probably the latter. The body never mentions return types, and the title omits the export check that the body adds. Unclear wording.
  - "or an earlier stage": which stages precede `TypeWellFormedChecker`, and is the type check itself one of them? The skill's stage 1 is "the type hierarchy and the type check" together. Unclear wording.

## F-43

- **Established:** The overloading checker caches "valid" verdicts for a pair of overloaded declarations and reuses one only in a context with an identical key: the two signatures as instantiated there, their `self` positions, all signatures of that context, whether each is a dotted method, and the static parameters in scope. The exclusion oracle is built from those static parameters, so the key determines it. One input is not in the key: a self-typed trait's own signatures, read by the exclusion test.
- **Conditions:** On by default (`cacheOverloadChecks`); off with `-Dfortress.analyzer.overload.cache=false`. The missing key input has not produced a wrong hit in any run, which is not a proof. Memo-on and memo-off gave the same count-stage errors in one run, after the key was corrected, and never compared since.
- **Consequence:** The memo is believed safe but rests on one comparison and one known gap in its key; a worker who changes the exclusion test or self-typed traits should treat the gap as live.
- **Evidence:** One count-stage comparison; `compiler_tests/XXXFunctionalMethodMeetJoinOfClosedTraits`, compiled with the memo on. Detail: `rung-overloading-checker/REPORT.md` section 7; `postmortem-.../f43-settled.md` section 2.
- **Could not resolve:**
  - "the gate's count and distance stages set it": set the property to `false` (so the stages run with the memo off), or merely pass it? Read most naturally as "run with the memo off", but then the gate's tables never exercise the memo, and only the harness does. Unclear wording.
  - "When the key was fixed": repaired, or held constant? Probably repaired. Unclear wording (and a history word).
  - "context", "oracle", "the pair": see cross-cutting 4; "oracle" (exclusion oracle?) is a checker concept I lack.
  - How an `XXX` (expected-failure) test gates the memo: cross-cutting 3.

## F-53

- **Established:** At climb batch 37b's gate, the last landed, both checker measures are 0. The distance stage checks fourteen library components (twelve plus `List`'s imports `CovariantCollection` and `OneShotFlag`) with their apis, runs every checker stage regardless of earlier failures, classifies errors by root cause (`#class` rows: X1 export, BR big-operator body, OT other body, ...), and showed none, with `Char` and `FortressLibrary` checked to the end and `#crash none`. The count stage checks only `FortressLibrary` and its imported apis, stopping each unit at its first failing stage; it read 0 (clean run) and `#crash none`.
- **Conditions:** A rise in either number is reported but does not by itself turn the gate red (P-39). The count stage does turn the gate red on: a crash line not declared by any rung's manifest (`expectedCheckerCrash`); a table without a total; a stale shadow (the tracked `StaticChecker` no longer matches the checksum `run.sh` recorded for its instrumented copy in `checker-count/shadow-src/`).
- **Consequence:** A rung measured by either stage compares against the last landed gate's `distance.txt`, `checker-count.txt` and `compile-ladder/gate/distance-sites.tsv` (empty now). After editing `StaticChecker`, the instrumented shadow must be refreshed or the gate goes red.
- **Evidence:** The two tables of climb batch 37b's gate. Detail: `coordinator` skill `references/batch.md`; `perf-probes/prelude/distance-triage.md` section 2.
- **Could not resolve:**
  - "twelve": cross-cutting 1.
  - "rung", "manifest": cross-cutting 5. What a rung's manifest is and where it lives is not given; a worker cannot declare an expected crash from this entry.
  - "the crash in `Char` that this closed: F-334": "this" is the gate, the batch, or F-334's change? Probably F-334's change. Unclear wording.
  - "distinct errors": distinct by text and site, or by text alone? Unclear wording, minor.
  - Whether a `#stopped` table (the skill, `compiler.md`) is the same fault as "a table with no total". Probably yes. Unclear wording, minor.

## F-63

- **Established:** In the one library's apis: `String` declares `split` and `splitWithOffsets` once each, as `abstract`; `List`'s api declares no `zip` (the inherited `ZeroIndexed.zip` is used); `Condition.map` returns `Condition[\G\]`, matching the component exactly; `QQ` is closed with `comprises { ... }` because its only value type, `Ratio`, is private to the component and an api may omit a private type only through `...`. No api type extends `QQ`, so F-64's refusal does not apply.
- **Conditions:** The earlier forms (pair declared twice; `zip[\F\](other: List[\F\])`) were refused by the checker. Alternatives (the pair kept once, not `abstract`; a `zip` narrowed to `ZeroIndexed`) gave the same count as the chosen forms, so the count did not decide; the export rules did. The `Condition.map` error was seen only under an unlanded checker change. That another return type would be refused was read in code, not run.
- **Consequence:** Keep these four forms; do not reintroduce `List.zip` in the api or change `Condition.map`'s return type.
- **Evidence:** Count-stage measurements of the earlier and alternative forms; code reading for `Condition.map`. Detail: `rung-library-defects/REPORT.md`, "Summary", "Decisions", "Defects and their homes".
- **Could not resolve:**
  - "The one library's api" (title): the library has many apis (`FortressLibrary.fsi`, `List.fsi`, ...). Which one is meant, or all of them? Unclear wording.
  - Title says these are "the forms that the specification's export rules ask", but `Condition.map`'s form is justified by the compiled export check ("asks the api's own return type", R-834), and F-294 says the specification's rule accepts a narrower return type where the compiled check does not. So for `Condition.map`, is it the specification or the compiled check that asks this form? Unclear wording / apparent contradiction.
  - "the export check, which the count and distance stages run over the api to its end": the skill says the export check runs in the component only, comparing it with its apis; and the count stage stops at the first failing stage. What "over the api to its end" means is unclear. Unclear wording.
  - "comprises { ... }": the meaning of `...` in a `comprises` clause is not in the skill; the entry's own gloss (an api may leave out a private type only by `...`) is enough to act on. Language concept, partly resolved by the entry.

## F-65

- **Established:** The checker's trait table caches `TypeAnalyzer.parents` and `excludesClause`, plus subtype and exclusion answers that read no context, shared by every analyzer over that table. The `parents`/`excludesClause` memo cannot change an answer, since both depend only on the table and the type.
- **Conditions:** `-Dfortress.analyzer.clauses.cache=false` turns off the `parents`/`excludesClause` memo; `cacheGround` (`-Dfortress.analyzer.ground.cache`) is the context-free answer memo. One off/on comparison on climb batch 7C's tree: same errors at same sites (626 distance, 75 count). Off, the count stage exceeded its 900 s limit (1,149 s vs 112 s on). The ground memo brought the count stage to 387 s at 13b. Neither time is current (F-240).
- **Consequence:** Leave both memos on; turning the clauses memo off makes the count stage time out.
- **Evidence:** Code reading for the clauses memo; one differential; timings. Tests: the count stage, and `compiler_tests/XXXBoundCheckSameNameTwoScopes`. Detail: `rung-analyzer-memo/REPORT.md`; `reviews/row-488-probe.md`; `perf-probes/checker-speed/REPORT.md` sections 6 and 7.
- **Could not resolve:**
  - "answers that read no context": cross-cutting 4. The entry hinges on it.
  - "Its test is the count stage": "its" is the ground memo or the whole entry? Probably the ground memo. Unclear wording.
  - An `XXX` test "checks that the memo answers exactly": cross-cutting 3.
  - The ground memo's default (on?) and the value that turns it off are not stated, unlike the clauses memo's. Unclear wording, minor.

## F-231

- **Established:** The generated `Walker.walk` (in `FortressAst.scala`, written by `ScalaAstGenerator`) is split into several methods by `WALKER_CASES_PER_METHOD`, each under HotSpot's 8,000-byte compile limit. As one 31,704-byte method it was never JIT-compiled, and every checker substitution and normalization runs through it.
- **Conditions:** Measured on climb batch 15's code on an idle machine: count stage 911 s to about 340 s, distance 2,375 s to 931 s, identical output. Current times are in F-240.
- **Consequence:** If a `Walker` method grows past the limit, lower `WALKER_CASES_PER_METHOD`.
- **Evidence:** The timings; `WalkerJUTest` (size limit `HUGE_METHOD_LIMIT` and the split walker's answers). Detail: `perf-probes/checker-speed-2/REPORT.md` sections 2 and 6.
- **Could not resolve:** nothing.

## F-232

- **Established:** Syntax-tree node hashes are deterministic: each generated node's hash is seeded with its class name's hash (written by makeAST's post-processing of ASTGen's output and by the in-repo generators in `build.xml`), and fields whose type contains a PLT `Option` are hashed through `NodeHash.of`, because `Option` hashes by identity. So hash collections of nodes, and the order of `StaticChecker.checkApis`'s apis, iterate the same way in every run.
- **Conditions:** Exceptions: an inference variable's id is a bare `Object` (identity hash), as are nodes holding one, though no count-stage output depends on it; walk's `_WrappedFValue` can hash by identity (R-430); `DeclaredFunction`s (index entries, not nodes) hash by identity, but neither `ApiTypeExtractor`'s choice (F-370) nor a call's choice of declaration (F-408) depends on their order.
- **Consequence:** A checker output order that moves between runs is a defect to report, unless it passes through one of the listed exceptions.
- **Evidence:** `NodeHashJUTest`; `OmittedReturnTypeFromApi` for `ApiTypeExtractor`. Detail: `rung-ast-hashes/REPORT.md` sections 4.2 to 4.4.
- **Could not resolve:**
  - The title says node hashes "do not depend on the JVM's identity hashes", but the body says nodes that hold an inference variable's id do. Title overstates. Unclear wording.
  - "no output of the count stage moves through its hash": only the count stage? What of the distance stage or a plain compile? Limit unclear.
  - "Two kinds of value" followed by three items (the third marked "also" and "not nodes"). Readable, but the count misleads. Unclear wording, minor.
  - "makeAST", "ASTGen", "PLT `Option`": tool names not in the skill; context makes them readable as the AST generators and the PLT utility library. Minor.

## F-235

- **Established:** Four further checker memos, each keyed by every input its answer reads: formula reduction on the analyzer (`cacheReduce`); exclusion questions with inference variables renamed apart and an empty cycle history (`cacheExclusions`), shared through the trait table when context-free (`sharedExclusions`); type lookup by name once per trait table (`cacheTypeCons`); arrow-type normalization on the analyzer, keyed also by static parameters (`normalizeArrowTypeMemo`).
- **Conditions:** Each has a switch, default on (`fortress.analyzer.reduce.cache`, `.exclusion.cache`, `.typecons.cache`, `.normalize.arrow.cache`). An answer that read the context is marked; one that "opened a size" is not cached. The arrow memo's key is checked only by reading; no test gates it.
- **Consequence:** Keep them on; the count stage went from 437 s to 97 s with equal tables and outputs, and audits recomputing every reused answer found 0 differences.
- **Evidence:** That session's timings and audits; `ReductionMemoJUTest`, `ExclusionMemoJUTest`, `TraitTableMemoJUTest`. Detail: `rung-solver-speed/REPORT.md` sections 1, 4, 6, 7.
- **Could not resolve:**
  - "one that opened a size is not kept": what is it to open a size? (Unpack a `nat` parameter? Introduce a size inference variable?) Checker concept I lack.
  - "is marked": marked for what effect (not shared through the trait table?). Unclear wording.
  - "from an empty cycle history": what history, and why empty matters. Checker concept I lack.
  - "formula reduction": formulas of type inference, presumably. Checker concept I lack; does not block reading.
  - "the context": cross-cutting 4.

## F-236

- **Established:** All methods in `ProjectFortress/build` are under the 8,000-byte limit except twelve listed in `MethodSizeJUTest` (misc track): `NodeReader.readNode`, three parsers' `pCharLiteralContent$1`, `ExprDisambiguator.walk`, `Misc.checkExprMisc`, `HygienicRenamer.walk` (unused), `MagicNumbers.<clinit>`, and four unrun `DirectedRoundingTestData` methods.
- **Conditions:** The test fails on any unlisted method over the limit, and on a listed one that is gone or back under it. Each listed entry records size and what runs it.
- **Consequence:** A new oversize method must be split, or listed only per the skill's rule; a shrunk listed method must be delisted.
- **Evidence:** `MethodSizeJUTest`. Detail: `rung-solver-speed/REPORT.md` section 8.
- **Could not resolve:** "the three parsers" are not named. Minor; does not block.

## F-240

- **Established:** At climb batch 37b's gate the count stage took about 110 s and the distance stage 199 s (128 s of them on `FortressLibrary`).
- **Conditions:** The count stage's time is inferred from log file times (its table has no seconds). The distance stage started at load 0.23 but overlapped the start of `testFast`, so it is a loaded time; batch 37's gate gave 196 s (123 s) at load 0.58. Load can more than double a time (217 s at load 3.3 vs 574 s at 4.6 to 5.3 on batch 16's code).
- **Consequence:** Compare a stage time only with one taken under similar load.
- **Evidence:** Log file times; `reviews/batch-37b-review.md`; `climb-batch-37b/gate/distance.txt`; `reviews/batch-16-review.md` section 2.
- **Could not resolve:** nothing.

## F-266

- **Established:** The compiled checker refuses an untyped parameter of a local function ("Missing parameter type for i"), as it refuses one of a top-level function.
- **Conditions:** The specification calls for inferring an omitted type but does not describe the inference. For top-level and other declarations, F-370 governs: a type from the exported api is taken; with none, the parameter is refused (R-405); an object's untyped value parameter crashes the checker (R-1032).
- **Consequence:** Write the parameter's type.
- **Evidence:** Code: `STypeEnv.extendWithBindingsFromFnList` (local), `extractNodeBindings` (top level). Tests (expected failures, asserting inference): `XXXLocalFunctionUntypedParam`, `XXXLocalFunctionUntypedParamInLoop`.
- **Could not resolve:** "as it refuses a top-level function's" holds only where no api gives the type (F-370); the entry's pointer to F-370 resolves it. Clear enough.

## F-282

- **Established:** The compiled export check matches each api member with a component member of the same name and header. Fields: name, modifiers other than `var`, type. Object value parameters: names in order, modifiers other than `var`, types. Function parameter names do not count. A non-`hidden` api field is also met by a no-argument getter of its name and type; a `settable` or `var` one by that getter plus a setter taking the field's type; a `hidden` one only by a field. Static arguments: `bool` by value (both literals) or by name (both parameters); `opr` by operator; `dim` and `unit` never (R-26). Top-level variables: type, mutability (`var` or `:=`), other modifiers. Operators under their declared names (F-287). Each `abstract` api member must be declared at its header, body or not; an abstract getter may be met by a field that is neither `hidden` nor `private` (F-297).
- **Conditions:** Accepting a component value parameter written `var` is a worker's choice recorded in R-844, not a curator's decision.
- **Consequence:** Give a component the api's exact headers, value-parameter names and order; do not use `dim` or `unit` static arguments in exported headers.
- **Evidence:** Twenty listed compiler tests and the distance stage's per-site list. Detail: six report sections listed.
- **Could not resolve:**
  - Contradicts the skill (cross-cutting 2) on value parameter names and on a getter meeting an api field. Which is current cannot be settled from the worker's context.
  - "it compares the component's abstract members against the api's": in which direction, and what does it refuse (a component abstract member that the api lacks? one the api states non-abstract?). Unclear wording.
  - `bool` static arguments where one is a literal and the other a parameter: not covered. Limit unclear, minor.
  - "a worker's choice (R-844, which holds it)": cross-cutting 5; readable as "chosen by a worker, recorded in R-844".

## F-286

- **Established:** The library's apis state their components' members at the components' headers. `FortressLibrary.fsi` marks `abstract` each member the component leaves without a body and restates the rest at the component's headers; the component declares every api-`abstract` member; the api omits subscripts never built; where the api's type is the contract, the component adopts it (`RR64.truncate` at `ZZ64`). `String`: 14 api-`abstract` members (listed), all 14 declared bodiless in the component's `String` trait and defined in `FlatString`, `CatString`, `EmptyString`, `SubString`. `String`'s `excludes` is `{ Number, Char, AnyMultiplicativeRing }` on both sides; `AnyList` states its own exclusion of `String`. The twelve apis' 157 top-level operators match their components; 9 earlier mismatches were unified. `CovariantCollection`'s api states its component's members and headers.
- **Conditions:** Scope is the members the export check reads, in the distance's components.
- **Consequence:** The export check finds no difference there and the distance has no export error (F-53). Keep api and component headers identical when editing either.
- **Evidence:** Distance per-site list; `ExportOperatorMatch`, `XXXExportOperatorHeader`, `ExportVarObjectParameter`; walk tests `StringMembersPromisedWalk.fss`, `ExportAlignedMembersWalk.fss`, `CovariantCollectionArmsWalk.fss`. Detail: five report sections listed.
- **Could not resolve:**
  - Title says "The library's apis" without limit, but the body's counts are for "the twelve apis" (cross-cutting 1), and F-290 reports an export error in `File`, outside them. Scope unclear: all apis, or the fourteen components' apis? Unclear wording.
  - "which the first two reports of the Detail list": attaches to "the other members" (the reports list which were restated)? Unclear wording, minor.
  - "each define all 14 under walk": does "under walk" mean the definitions are exercised by walk tests, or that only walk accepts them? Unclear wording.
  - "its `upward` takes its target type from its first argument": what `upward` is and why this matters for the export match is not said. Unclear wording.
  - "Where the api's type is the contract": when is that? Readable via `library.md`'s cases. Minor.

## F-287

- **Established:** The export check reads each api top-level operator under its declared name: it admits names via `isCheckedName` and reads only the key under which a declared function is filed by its own name, never the span key the index also uses.
- **Conditions:** A narrower component return type is refused at the api's header, though the specification accepts it (R-834). As for named functions, an api operator is not met by a component functional method (R-835), nor by a declaration naming its static parameters differently (R-836).
- **Consequence:** Declare each exported operator in the component as a top-level operator with the api's exact header, static-parameter names and return type.
- **Evidence:** `XXXExportOperatorHeader`, `ExportOperatorMatch`, the distance per-site list; code in `ExportChecker.scala`. Detail: `rung-export-operators/REPORT.md` sections 1, 2, 5.3.
- **Could not resolve:** "which the text accepts": "the text" read as the specification. Clear with that reading.

## F-288

- **Established:** The distance's fourteen components import nothing outside themselves. `List` imports `CovariantCollection` and `OneShotFlag`; both are distance targets (`tools/distance/run.sh`) and import nothing. `List` needs both after the switch-over (every `ArrayList` has `OneShot` fields; list comprehensions use `covariantCompr`).
- **Conditions:** Holds for the current target list and imports.
- **Consequence:** Adding an import to any of the fourteen needs the imported component added to the distance's targets.
- **Evidence:** The distance stage. Detail: `rung-list-imports/REPORT.md` sections 1 to 3; `reviews/batch-28-review.md` section 1.
- **Could not resolve:**
  - The evidence covers only `List`'s imports; that the other twelve import only among the fourteen is asserted, not shown. Unclear wording.
  - "the distance measures the checker, not the code generator": its role in the argument is unclear (why does it follow from, or bear on, `List` needing both?). Unclear wording.
  - "import nothing": presumably apart from the implicit `FortressLibrary`/builtins. Minor.

## F-290

- **Established:** Outside the distance's components, the compiled checker finds many errors in the library. Measured once on climb batch 22's code, with the distance driver over the 40 other components (excluding the compiler's three prelude files and `GeneratorLibrary`), apis counted only to their first failing stage: 624 component errors in 30 components, at least 92 api errors in 10 apis, 25 crashes. `Avl.fss` stops at name binding on both paths (R-830). MicroGPT's imports, alone, on that code: `System` 2, `File` 4, `FileSupport` 24, `FortressAst` 1. On `832f7d0d91`: `System` 0 (F-321), `File` 1 (export error), `FileSupport` 24. `CovariantCollection` and `OneShotFlag` moved into the fourteen (now 0).
- **Conditions:** One measurement, on old code; partial re-measurement on `832f7d0d91`.
- **Consequence:** Not stated. Presumably: microGPT's imports (`File`, `FileSupport`, perhaps `FortressAst`) still have checker errors that the distance does not see, and must be cleared before microGPT compiles on the one library.
- **Evidence:** The measurement; no test. Detail: four report sections listed.
- **Could not resolve:**
  - The consequence for a worker is not stated. Unclear wording.
  - "On `832f7d0d91`": how this commit relates to the last landed gate (37b) is not said, and `FortressAst` was not re-measured there. Limit unclear.
  - "`File`, a plain component since F-332": what it was before, and why it matters. Unclear wording.
  - "the twelve": cross-cutting 1.

## F-294

- **Established:** The revised specification's export rule requires a component to declare every field and method of an exported api's trait or object, abstract ones at their header with or without a body. The Working Draft (`Specification-1.0-frozen`) did not require declaring abstract methods; the revision follows P-158 (`Specification/basic/components/source-code.tex`, "Export Statements"; Appendix I, "An abstract method of an exported trait"). `apis.tex`, "Component and API Identity", already asks no body of an abstract member and is unchanged.
- **Conditions:** The compiled check departs from the rule twice, named in the Appendix I entry's Effect: it accepts a component value parameter written `var` (R-844, a worker's choice); for a non-abstract method it requires the same header including the return type, where the rule accepts a narrower one (R-834's method half).
- **Consequence:** Follow the compiled check's stricter rule for return types; do not treat its two departures as specification.
- **Evidence:** Read in the specification source.
- **Could not resolve:** "R-834's method half": implies R-834 has a non-method half (F-287 suggests operators/functions). Readable. Clear enough.

## F-297

- **Established:** The compiled export check requires the component to declare every api member written `abstract`, at the api's header, with or without a body. `equalListMembers` counts all api members and matches abstract ones via `equalAbstractMember` / `equalFnHeaders(..., true)` (the team's 2009 comparison). Missing: "missing members of the trait/object in the component"; other header: "different method". An abstract getter is also met by a component field of its name and type that is neither `hidden` nor `private`.
- **Conditions:** Compiled path only; walk compares no component with its apis (R-841).
- **Consequence:** Declare every api-abstract member in the component at the api's header; a plain field can stand for an abstract getter.
- **Evidence:** `XXXExportAbstractMemberAbsent`, `XXXExportAbstractMemberOtherHeader`, `ExportAbstractMemberBodyless`, `ExportAbstractMemberDefined`, `ExportAbstractGetterField`, the distance per-site list. Detail: `rung-abstract-declared/REPORT.md` sections 1, 3, 5; `JUDGE.md` section 1.
- **Could not resolve:** nothing. (The skill's `library.md` agrees on this part.)

## F-334

- **Established:** The checker orders call candidates, coercion candidates and trait ancestors by a linear extension of their partial order, comparing each pair once (`useful/PartialOrder.scala`: `minimal`, `linear`, replacing sorts in `Functionals.scala`, `CoercionOracle.scala`, `Formula.scala`). A call's candidates are in declaration-place order; ties per F-408.
- **Conditions:** On the one library, results equal those of the replaced sort; that sort crashed on `value object Char` ("Comparison method violates its general contract!", R-929), and the distance now checks `Char` to its end with `#crash none`.
- **Consequence:** No call crashes the checker at 32 or more candidates.
- **Evidence:** `PartialOrderCandidatesCompiled`, `TieAmongMostSpecificCompiled`, `PartialOrderJUTest`, the distance stage. Detail: `rung-checker-partial-order/REPORT.md` sections 1, 2, 6, 8.
- **Could not resolve:**
  - "results are those of the sort it replaced" vs the replaced sort crashing in `Char`: the results cannot be equal where the old sort crashed. Presumably "equal wherever the old sort finished". Unclear wording.
  - "32 candidates or more": the link to Java's sort (which uses a different algorithm from 32 elements up) is not stated; a reader without that knowledge cannot see why 32. Unclear wording, minor.
  - "read once a pair": read as "each pair compared once". Minor.

## F-370

- **Established:** When a component's declaration omits a type, the compiled checker takes it from the exported api's declaration: function and method parameters and return types, object value parameters, fields, top-level variables. A method is covered only if the api's declaration of its trait or object lists it. Bodies are checked with the api's types. An omitted return type comes from the unique api declaration of that name whose parameter types equal the function's (compared as `ExportChecker.equalTypes`, an untyped parameter matching anything); with zero or several matches, nothing is taken.
- **Conditions:** With no api type: a function or method parameter is refused (R-405, as F-266); an object's untyped value parameter crashes the checker with a Java exception (R-1032, repair unsettled). Walk compares no component with its api (R-841). The choice is independent of identity-hash order (F-232).
- **Consequence:** A component may leave its types to its api; otherwise write them. Never leave an object's value parameter untyped without an api type.
- **Evidence:** Observed: a typeless component prints the same two lines as with the api's types, compiled and under walk; read in `ApiTypeExtractor.scala`. `OmittedReturnTypeFromApi` and `OmittedMethodReturnTypeFromApi` gate the return type; nothing gates the rest. Detail: `reviews/omitted-types-intent-2026-11-16.md`; `rung-checker-four-rows/REPORT.md` sections 1 and 5.
- **Could not resolve:**
  - "With no match or several, it takes none, and the declaration is left as written": and then? Is the function refused for a missing return type, or is its return type inferred from the body? Unclear wording.
  - "refused ... on both paths (R-405)": walk has no static types and compares no component with its api, so how walk refuses an untyped parameter is unclear; and "on both paths" may attach either to the refusal or to "a local function's". Unclear wording.

## F-408

- **Established:** The checker chooses among a call's declarations (with or without coercion) by their declared signatures, considering candidates in source-place order (file, line, column). It implements P-45 (choice by declared parameter types) and P-60's tie rule, with `self` per F-225. In a tie, a declaration met twice counts once, and one more specific than all others on its declared arrow wins. P-60's tie is typed by the intersection when the tied declarations (and every more specific one the call may run) have no static parameters. Other ties: "Ambiguous call ...", except ties the overloading check reports instead. A tie no rule decides among the unit's own declarations is kept by place, without error (R-1136). Coerced declarations rank below uncoerced ones; a tie among coerced ones is "Ambiguous coercion" except in three narrow cases. The code generator casts `self` when the chosen declaration takes a listed type (F-377).
- **Conditions:** Where place order decides a call, the tree departs from P-181 (a language rule or a static error) (R-1136, R-1143, R-1145).
- **Consequence:** Choice and type no longer depend on identity hashes; calls on `self` in `QQ` take `Ratio`'s declarations. A worker must not rely on place order to resolve a call; it is a known departure.
- **Evidence:** `GenericTiesDeclaredCompiled`, `ComprisesSelfListedTypeCompiled`, `ComprisesFunctionalMethodNarrowedReturn`, `CoverageReturnGenericFamily`, `OverloadGenericObjectTwoParams`, `XXXInferAmbiguousCoercion`. Detail: `rung-checker-most-specific/REPORT.md`, "What changed and why".
- **Could not resolve:**
  - "P-60's tie": what tie P-60 defines is not said; the entry depends on it. Unclear wording (missing gloss).
  - "among the declarations of the unit, the component being checked, or among duplicates": two cases (unit = component being checked, appositive) or three? Unclear wording.
  - That clause says the overloading check reports a tie among the unit's declarations, but the next sentence says a tie among the unit's own declarations is kept by place with no error. These read as contradicting each other unless one is a subset of the other, which is not stated. Unclear wording.
  - "a listed type" (F-377): listed in a `comprises` clause, presumably. Minor.

## F-108

- **Established:** With `-XX:+UseSerialGC -XX:TieredStopAtLevel=1 -XX:ActiveProcessorCount=1` together, walk's overload-ambiguity message names its two declarations in a fixed order for a given library; a library edit can flip it. Without them (as `bin/fortress` and the suites run), the order varies per run (R-430).
- **Conditions:** Which of the three flags fixes the order is unknown.
- **Consequence:** Do not pin or compare the order; the harness checks only that the `XXX` test fails, and no gate stage compares the message (P-103).
- **Evidence:** Observed: `rung-wrap-operators/JUDGE.md` sections 3 to 5.
- **Could not resolve:** nothing.

## F-111

- **Established:** The count and distance stages run the compiler's phases only up to the type check, over the interpreter's library (not the tests): count via `WorldFlip -stop check` (`PhaseOrder.compilerPhaseOrder` cut after the type check), distance via `DistanceMulti -order check` with the same six phases listed, both through `Shell.compilerPhases`. No walk-only phase runs (`OVERLOADREWRITE_FOR_INTERPRETER` is absent; the evaluator is not a phase). Library strings naming glue classes are resolved only by walk; strings naming `nativeHelpers/` helpers are rewritten at parse into calls checked against the helper's Java signature (F-298, F-299). The distance's default setting, `compile`, reads the extends-`Object` switch from the first line of `Shell.useCompilerLibraries()`, which turns it off, so the implicit bound is `Any`.
- **Conditions:** Edits under `Specification/`, `Documentation/`, the test corpora, `interpreter/evaluator/`, `interpreter/glue/`, or `explorations/` (other than `tools/checker-count/` and `tools/distance/`) cannot move the stages' counts. Read in code, not measured. With the switch on (batch 22), the twelve gave 685 errors, 580 on the bound `Object`.
- **Consequence:** A worker can skip the count and distance stages after an edit confined to those folders; an edit of a `nativeHelpers/` helper or of compiler code can move them.
- **Evidence:** Code reading of `WorldFlip`, `DistanceMulti`, `Shell.useCompilerLibraries`, `PhaseOrder`; the stage's own run prints `### order=check setting=compile (extendsObject=false ...)` and `#total 0`. Detail: `rung-bound-any/REPORT.md` section 6.
- **Could not resolve:**
  - Title's "under the compile command's own setting" is opaque until the last sentences explain the extends-`Object` switch. Unclear wording, resolved by the body.
  - "the twelve": cross-cutting 1.

## F-295

- **Established:** The distance stage counts each api's own errors and crashes. Two patched checker copies print tagged lines: `@@SC` per stage (`add-patch.py`), `@@TC` per unit (`shadow-patch.py`). `tools/distance/table.py` turns `#total` into `none:` (naming the api and its count) for an api whose `@@TC API` line has `errors=` above 0 and which printed no `@@SC` line of its own, and turns `@@TC API-CRASH` into a `#crash` row of kind `api`. It ignores `@@TC COMPONENT-CRASH` lines.
- **Conditions:** Applies to apis checked within distance targets.
- **Consequence:** An api error cannot go uncounted because only a later target checks that api.
- **Evidence:** `explorations/coordinator/tools/distance/test_classify.py`, `Readings`. Detail: `rung-list-imports/REPORT.md` sections 1 and 2.
- **Could not resolve:**
  - "turns `#total` into `none:`": what the reader of the table sees, and what follows. If it means the table has no total, F-53 says that turns the gate red; the entry does not draw the link. Unclear wording.
  - "an error in an api that only a later target checks cannot hide": "later target" (in the stage's target order) and how an error would have hidden before are not explained. Unclear wording.
  - That `table.py` ignores `COMPONENT-CRASH` lines: is a component crash then uncounted (a gap), or counted another way? Consequence not stated. Unclear wording.

## F-354

- **Established:** The compiled code's bytes are not reproducible across compiler builds: the code generator's order of a class's methods and of a dispatch method's tests follows the JVM's identity hashes (R-996). So comparing jars cannot show a compiler change left the output unchanged.
- **Conditions:** Two cold compiles by one build gave equal classes for probe Y's base build's code (the default identity hash is the same sequence each run). For the tree's own `CompilerBuiltin`, two compiles differed in 16 of 312 classes. Measured once, on `832f7d0d91`.
- **Consequence:** Use the tests, not the bytes, to show a compiler change left the prelude undisturbed; a result that depends on the order can appear and disappear between builds.
- **Evidence:** One measurement. Detail: `compile-ladder/plan-31/probes/probe-y.md`, section 6.
- **Could not resolve:**
  - "For the tree's own `CompilerBuiltin`, two compiles differed": by one build or by two? If by one build, it contradicts the sentence before; if by two, the sentence should say so. Unclear wording.
  - "probe Y's base build": what probe Y is and how its base build relates to `832f7d0d91`. Unclear wording, minor.
