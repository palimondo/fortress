# Cold read 2: the export chunk (`clean.txt`)

Read with only `CLAUDE.md`, the `fortress-repo` skill's `SKILL.md`, and its references other than `revival-changes.md` and `sources.md`. No record, history, git or report was read. All 25 entries are facts.

## Cross-cutting points (each repeated briefly under the entries it touches)

- **X1. The skill's export rules contradict F-282.** `references/library.md`, "Designing a change", says an api field is matched only by a component field ("A component's getter does not match it, so declare a field in the component too (ledger R-842)") and an object's value parameter "by its type and its modifiers other than `var`, but not by its name". `references/compiler.md`, "Traps of the compiled path", says "The export check compares no value parameter's name ... (ledger R-839)". F-282 says a non-`hidden` field *is* met by a getter, and value parameters are matched "by their names in order". A worker cannot tell which holds; I read the entry as the newer state, but nothing in my context says so.
- **X2. Whether the count and distance stages are part of the gate.** `references/gate.md` lists the gate's seven steps and none is a count or distance stage. `references/compiler.md` calls the distance stage a "Stage of the gate". F-43, F-53 and F-240 speak of "the gate's count and distance stages", the count stage turning "the gate red", and the distance stage running "beside the first minutes of `testFast`". The worker's skill does not say how or when those stages run inside a gate; F-53 points to the `coordinator` skill, which a worker does not load.
- **X3. Undefined project terms:** "climb batch", "rung", "landed gate" (as a noun for a batch), a rung's "manifest" and `expectedCheckerCrash`, "per-site list", "probe Y". The skill uses `climb-batch-N` only as a folder name and "rung" once without definition.
- **X4. An `XXX` test as the gate of a positive property.** The skill defines an `XXX` test as an expected failure that asserts the specification's answer and fails today. F-43, F-65 and F-286 (and F-266, F-282, F-287 in part) name `XXX` tests as what "gates" or "checks" a memo or an alignment. I cannot tell what such a test turning red would say about the property the entry states.
- **X5. "Context" in the memo entries** (F-43, F-65, F-235): "contexts with the same key", "answers that read no context", "an answer that read the context is marked". The checker's notion of a context is not defined in the skill; I read it as the typing environment (static parameters in scope and their bounds), but cannot confirm.

---

## F-42 — The checker skips a unit's overloading check after an earlier stage's error

- **Established:** Inside one compilation unit (an api or a component), the compiled checker's stages short-circuit. If the type-well-formedness check or anything before it reports errors, the overloading check, with its return-type (Return Type Rule) checks, does not run for that unit. If the overloading check reports errors, a component's export check does not run.
- **Conditions:** Per unit, in the ordinary checker (`StaticChecker.checkCompilationUnit`); the export check exists only for components. The distance stage is exempt: F-53 says it runs every stage whatever earlier stages report.
- **Consequence:** Fixing an early error can expose later ones, so the checker count can rise after a correct fix; a rise after such a fix is not by itself a regression.
- **Evidence:** Read in the code; no test is named. Detail in `perf-probes/nat/zero.md`.
- **Could not resolve:**
  - "`TypeWellFormedChecker` or an earlier stage" — `compiler.md` lists three stages, the first being "The type hierarchy and the type check". I cannot tell whether `TypeWellFormedChecker` is that first stage, part of it, or a stage before it, nor which "earlier stage" is meant. Unclear wording (against the skill's list).
  - The skill also says the component is checked only if no api has an error; the entry says nothing of this cross-unit skip, so I cannot tell whether "each unit's early return" is meant to cover it. Unclear scope.

## F-43 — The overloading checker's memo reuses a "valid" verdict only under the same key

- **Established:** The overloading checker caches its judgement that a pair of overloaded declarations is valid, and reuses it only where the key matches. The key holds both signatures as instantiated at the check, their `self` positions, every signature in that context, whether they are dotted methods, and the static parameters in scope; the context's "oracle" is built from those static parameters, so the key determines it. One known hole: the exclusion test also reads a self-typed trait's own signatures, which the key omits; no run has shown a wrong reuse from it.
- **Conditions:** On by default (`cacheOverloadChecks`, `scala_src/typechecker/OverloadingChecker.scala`); `-Dfortress.analyzer.overload.cache=false` turns it off. The gate's count and distance stages run with it off; ordinary compiles and the harness run with it on.
- **Consequence:** The count and distance numbers say nothing about the memo's correctness, since they run without it. Anyone changing the key, or what the exclusion test reads, must keep the key complete; a memo-on/memo-off comparison of the count stage is the check that was used.
- **Evidence:** One run, when the key was repaired, gave the same count-stage errors on and off; none since. Gated by `compiler_tests/XXXFunctionalMethodMeetJoinOfClosedTraits`, compiled with the memo on. Detail in two reports.
- **Could not resolve:**
  - "context", "every signature of that context" — what a context is (a trait, an object, a component's top level?). Unclear wording / implementation concept not in the skill (X5).
  - "oracle" — not defined in the skill; I read it as the exclusion/subtype oracle the check consults. Implementation concept I lack.
  - "a hit" — read as a cache hit. Unclear wording, resolvable.
  - How an expected-failure `XXX` test gates the memo (X4). Unclear wording.
  - "the gate's count and distance stages" — not among `gate.md`'s steps (X2).
  - "When the key was repaired" — a past event in a present-tense entry; the reader does not know what the repair was. Unclear wording.

## F-53 — At the last landed gate (climb batch 37b) the distance is 0 and the checker count is 0

- **Established:** Both measures read 0 at the newest landed gate. The distance counts distinct compiled-checker errors over fourteen library components and their apis (twelve plus `List`'s imports `CovariantCollection` and `OneShotFlag`), running every checker stage of each component regardless of earlier stages, and classes errors by root cause (`#class` rows from `tools/distance/classify.py`, e.g. X1 export, BR big-operator body, OT other body). It reaches the end of `value object Char` and `FortressLibrary`, `#crash none`. The count checks only the `FortressLibrary` component and the apis it imports, each unit stopping at its first failing stage; it ends clean (read as 0), `#crash none`.
- **Conditions:** True of climb batch 37b's gate; will change at the next landed gate. A rise in either number is reported but does not by itself make a gate red (P-39). The count stage makes the gate red on: a crash line no rung declared in its manifest (`expectedCheckerCrash`); a table with no total; a stale shadow (tracked `StaticChecker` no longer matching the checksum `run.sh` records for its instrumented copy in `checker-count/shadow-src/`).
- **Consequence:** A rung measured by either stage starts from that batch's `compile-ladder/climb-batch-<N>/gate/distance.txt` and `checker-count.txt`, and from `compile-ladder/gate/distance-sites.tsv` (empty now). Any new error is a rise from 0. A worker who edits `StaticChecker` must expect the stale-shadow fault.
- **Evidence:** The two tables of climb batch 37b's gate. Detail in the `coordinator` skill's `references/batch.md` and `perf-probes/prelude/distance-triage.md`.
- **Could not resolve:**
  - "climb batch", "rung", "landed gate" (X3) — project terms not defined in the worker's skill.
  - "a crash line that no rung declared in its manifest (`expectedCheckerCrash`)" — where a manifest lives and what it looks like. Project term I lack (X3).
  - "twelve" — the twelve components are not named; `library.md` points to `one_library_tests/OneLibraryComponents.test` for the fourteen, but the entry does not. Unclear wording.
  - How the count stage "turns the gate red" when `gate.md` lists no such step (X2).
  - The Detail points to the `coordinator` skill, which the worker's skill says is not for workers. Not a reading problem, but the detail is out of a worker's reach.

## F-63 — The one library's apis declare `String`'s `split` pair, `List`'s `zip`, `Condition.map` and `QQ`'s `comprises` in the forms the export rules ask

- **Established:** `String`'s `split` and `splitWithOffsets` are each declared once, `abstract` (F-286's rule). `List`'s api declares no `zip`; the inherited `ZeroIndexed.zip` serves. `Condition`'s `map` returns `Condition[\G\]` in both files, because the compiled export check demands identical return types (the specification would allow a narrower one in the component, R-834). `QQ` is closed by `comprises { ... }` because its only value type `Ratio` is private to the component and an api may hide a private type only with `...`; nothing in an api extends `QQ`, so F-64's refusal does not arise.
- **Conditions:** The export check runs in the count and distance stages, comparing `FortressLibrary` with its api. The claim that another `Condition.map` return type would be refused is read in the code, not run; the `Condition.map` error itself was seen only under a checker change that did not land.
- **Consequence:** Do not change these four declarations' forms (e.g. re-add `zip` at `List`, narrow `Condition.map`'s return type in the component, list `Ratio`) without expecting the export check to refuse them.
- **Evidence:** Earlier forms (pair declared twice; `List`'s own `zip[\F\]`) were measured refused by the count stage. No test named; detail in `rung-library-defects/REPORT.md`.
- **Could not resolve:**
  - "The other forms tried, the plain pair kept once and a `zip` narrowed to `ZeroIndexed`, read the same count, so the export rules chose" — I cannot tell what "the plain pair" is (kept once but without `abstract`?), what "the same count" is compared with, or what "the export rules chose" means (that the rules, not the count, decided between equal-count forms?). Unclear wording.
  - "`Condition`, the sequential generator trait" and `Condition[\G\]` — what `Condition` is and what `G` is (the type parameter of `map`'s function result?). Language/library concept I lack; not in the skill.
  - `comprises { ... }` — the ellipsis form of `comprises` is not in the skill (only `comprises {A, B}`). Language concept I lack; the entry explains its use but not its meaning.
  - "the refusal of a type that extends a trait closed by `...` (F-64)" — refused by which path, and why. Needs F-64. Unclear wording.

## F-65 — The trait table memoizes `parents`, `excludesClause` and context-free subtype/exclusion answers

- **Established:** The checker's trait table caches `TypeAnalyzer.parents` and `excludesClause` (which depend only on the table and the type, so caching changes no answer), and caches subtype and exclusion answers that read no context (`cacheGround`), shared by every analyzer over the table.
- **Conditions:** `-Dfortress.analyzer.clauses.cache=false` turns off the first; `-Dfortress.analyzer.ground.cache` controls the second, on by default. Timing figures are old (climb batch 7C and 13b); current times are in F-240.
- **Consequence:** Turning the clauses memo off makes the count stage blow its 900-second limit (1,149 s vs 112 s at batch 7C); the ground memo is what kept the count stage under the limit at batch 13b. Don't turn these off for a timed run. The exclusion memo keyed by renamed inference variables is a different memo (F-235).
- **Evidence:** Clauses memo: argument by reading, plus one differential at batch 7C (same errors at same sites: 626 distance, 75 count). Ground memo: the count stage, and `compiler_tests/XXXBoundCheckSameNameTwoScopes` checks that it answers exactly. Detail in three reports.
- **Could not resolve:**
  - "trait table", "analyzer" — checker data structures not described in the skill. Implementation concept I lack (resolvable in outline).
  - "answers that read no context" (X5) — two readings: answers about ground types (no type variables), or answers that did not consult the environment's bounds. Unclear wording.
  - How an `XXX` test "checks that the memo answers exactly" (X4). Unclear wording.
  - Whether the clauses memo is on by default is implied (a `=false` property turns it off) but not stated. Unclear wording, minor.

## F-231 — `Walker.walk` is split into methods under HotSpot's 8,000-byte limit

- **Established:** The generated AST walker, which every checker substitution and normalization runs through, is split (by `WALKER_CASES_PER_METHOD` in `ScalaAstGenerator`) into methods small enough for HotSpot to JIT-compile. As one 31,704-byte method it ran interpreted.
- **Conditions:** Measured at climb batch 15 on an idle machine; current times in F-240.
- **Consequence:** Keep every `Walker` method under 8,000 bytes; if `WalkerJUTest` fails, lower `WALKER_CASES_PER_METHOD` (as `compiler.md` also says). The split made the count stage about 2.7x and the distance stage about 2.5x faster with identical output.
- **Evidence:** Gated by `WalkerJUTest` (method-size limit `HUGE_METHOD_LIMIT`, plus the split walker's answers). Detail in `checker-speed-2/REPORT.md`.
- **Could not resolve:** Nothing that blocks. "the repair that lets the checker check a block's local functions" names a code state I cannot identify, but it only qualifies a past measurement.

## F-232 — Node hashes start from class names, not JVM identity hashes

- **Established:** Every generated syntax-tree node's hash is seeded from its class name, and fields holding a PLT `Option` are hashed by `NodeHash.of` (since those `Option` classes hash by identity). So hash maps and sets of nodes iterate in a stable order regardless of earlier identity-hash requests, and `StaticChecker.checkApis` checks apis in a stable order. Remaining identity-hashed values: an inference variable's id (a bare `Object`), walk's `_WrappedFValue` (via walk's own hash, R-430), and `DeclaredFunction` index entries (not nodes); the entry says none of these moves a count-stage output, an `ApiTypeExtractor` choice, or a call's choice.
- **Conditions:** Holds for nodes that contain none of the identity-hashed values.
- **Consequence:** Checker output order is reproducible; a moved order is a real difference (matches `compiler.md`). A change that introduces a new identity-hashed field in a node breaks this.
- **Evidence:** Gated by `NodeHashJUTest`; `ApiTypeExtractor`'s choice by `OmittedReturnTypeFromApi`. Detail in `rung-ast-hashes/REPORT.md`.
- **Could not resolve:**
  - "makeAST's post-processing of ASTGen's output" vs "the in-repo generators (`build.xml`)" — what makeAST and ASTGen are, and whether they are two tools or two steps. Implementation concept I lack (the skill says only that `Fortress.ast` generates the nodes).
  - "PLT `Option`" — the PLT library is not named in the skill. Implementation concept I lack; inferable.
  - "Two kinds of value still hash through identity hashes" — then three items follow (inference-variable id, `_WrappedFValue`, `DeclaredFunction`). I read the third as outside the count because it is "not nodes", but the count of two reads as wrong at first. Unclear wording.
  - "whatever code asked for an identity hash before" — cryptic; read as "regardless of which objects had earlier requested identity hashes". Unclear wording, resolvable.

## F-235 — The checker memoizes formula reduction, exclusion questions, type lookup by name and arrow-type normalization

- **Established:** Four memos, each switchable and on by default: formula reduction on the analyzer (`cacheReduce`, `fortress.analyzer.reduce.cache`); exclusion questions with inference variables renamed apart, from an empty cycle history (`cacheExclusions`, `fortress.analyzer.exclusion.cache`), shared through the trait table when context-free (`sharedExclusions`); type lookup by name once per trait table (`cacheTypeCons`, `fortress.analyzer.typecons.cache`); arrow-type normalization on the analyzer, keyed also by static parameters (`normalizeArrowTypeMemo`, `fortress.analyzer.normalize.arrow.cache`). The first three keys hold every input their answers read.
- **Conditions:** Context-dependent answers are marked; answers that "opened a size" are not kept. Other memos: trait table's in F-65, overloading in F-43; the analyzer's subtype/exclusion and other normalization memos are not covered.
- **Consequence:** The first three took the count stage from 437 s to 97 s with identical output, and an audit recomputing every reused answer found 0 differences. The arrow memo has no test; its key is only read in `TypeAnalyzer.scala`, so a change there is unguarded.
- **Evidence:** Gated by `ReductionMemoJUTest`, `ExclusionMemoJUTest`, `TraitTableMemoJUTest`; the arrow memo by none. Detail in `rung-solver-speed/REPORT.md`.
- **Could not resolve:**
  - "formula reduction" — what formulas the checker reduces (inference constraints?). Implementation concept I lack.
  - "from an empty cycle history" — two readings: only questions asked with no cycle history are memoized, or the memo always recomputes from an empty history. Unclear wording; "cycle history" itself is an implementation concept I lack.
  - "An answer that read the context is marked" — marked for what effect (not shared? not reused across contexts?). Unclear wording (X5).
  - "one that opened a size is not kept" — what opening a size means (instantiating a fresh size variable?). Unclear wording / concept I lack.
  - "are not stated here" — whether those other memos are stated elsewhere in the record or nowhere. Unclear wording.
  - Whether the arrow memo's key is complete: the first sentence claims completeness only for the first three. I cannot tell whether that is a deliberate caveat. Unclear wording.

## F-236 — Every method of the build is under 8,000 bytes but twelve listed ones

- **Established:** `MethodSizeJUTest` (misc track) reads every class in `ProjectFortress/build` and fails on any unlisted method over 8,000 bytes, and on a listed method that has gone or shrunk under the limit. Twelve methods are listed: `NodeReader.readNode`, three parsers' `pCharLiteralContent$1`, `ExprDisambiguator.walk`, `Misc.checkExprMisc`, `HygienicRenamer.walk` (never constructed), `MagicNumbers.<clinit>`, and four `DirectedRoundingTestData` data methods no suite runs.
- **Conditions:** Each list entry carries its size and what runs it. `Walker` is guarded separately by `WalkerJUTest`.
- **Consequence:** A new oversized method fails the misc track; shrinking a listed one also fails until it is delisted.
- **Evidence:** `MethodSizeJUTest`. Detail in `rung-solver-speed/REPORT.md` section 8.
- **Could not resolve:**
  - `compiler.md` says to list a method "only if nothing in the checker or a compiled run calls it". `ExprDisambiguator.walk` is the disambiguator, which both paths run, and `NodeReader.readNode` and the parsers plausibly run in compiles too. The entry does not say why these are listed despite that rule. Tension with the skill, unclear wording.
  - "the three parsers" — which three. Unclear wording, minor.
  - Whether `ProjectFortress/build-one` is also read. Unclear scope, minor.

## F-240 — The count stage takes about 110 s and the distance stage 199 s at climb batch 37b's gate

- **Established:** At the last landed gate, the count stage took about 110 s (from the gate log's file times; its table has no seconds) and the distance stage 199 s (128 s of it for `FortressLibrary`), measured partly under `testFast`'s load. Batch 37's gate gave 196 s (123 s) at load 0.58.
- **Conditions:** Load matters: one example shows 217 s at load 3.3 vs 574 s at 4.6–5.3 for nearly the same code. A time compares only with one taken under like load.
- **Consequence:** Don't read a time difference as a regression unless the loads match; record the load with any timing.
- **Evidence:** Gate log file times, `reviews/batch-37b-review.md`, the gate's `distance.txt`; batch 16 review for the load example.
- **Could not resolve:**
  - "That stage started at a load of 0.23, then ran beside the first minutes of `testFast`" — read as the distance stage (the nearer antecedent), but it could be either. Unclear wording.
  - That the distance stage runs concurrently with `testFast` inside a gate is not in `gate.md` (X2).

## F-266 — The checker refuses a local function's untyped parameter, as it refuses a top-level function's

- **Established:** A local function whose parameter has no type is refused with 'Missing parameter type for' that parameter, the same refusal as for a top-level function's untyped parameter (when no api supplies the type, F-370).
- **Conditions:** Compiled checker only. Code: `STypeEnv.extendWithBindingsFromFnList` (local) and `extractNodeBindings` (top level). An object's untyped value parameter instead crashes the checker (R-1032); top-level untyped parameters typed by no exported api are refused (R-405).
- **Consequence:** Write the parameter's type. The specification asks for inference of omitted types but does not describe it (Appendix I entry named).
- **Evidence:** Gated by `compiler_tests/XXXLocalFunctionUntypedParam` and `XXXLocalFunctionUntypedParamInLoop` (expected failures: I read them as asserting the specification's acceptance and failing on today's refusal).
- **Could not resolve:** Nothing that blocks.

## F-282 — The compiled export check matches each api member with a component member of the same name and header

- **Established:** Matching rules: a field by name, non-`var` modifiers and type; an object's value parameters by names in order, non-`var` modifiers and types; a function's parameter names ignored. A non-`hidden` api field is also met by a component getter of its name and type (no parameters), and a `settable` or `var` one by such a getter plus a setter taking the field's type; a `hidden` field only by a field. `bool` static arguments match by value (both literals) or by name (both parameters); `opr` ones by operator; `dim`/`unit` ones never (R-26). A top-level variable by type, mutability (`var` or `:=`) and other modifiers. Top-level operators under their declared names (F-287). Each `abstract` api member must be declared in the component at its header, body optional; an abstract getter may also be met by a non-`hidden`, non-`private` field (F-297).
- **Conditions:** Accepting a component value parameter written `var` is a worker's choice held in R-844, not a curator decision.
- **Consequence:** Write component members at the api's exact headers, value parameters with the api's names in order; never use `dim`/`unit` static arguments in an exported header.
- **Evidence:** Twenty `compiler_tests/` tests (listed) and the distance stage's per-site list. Detail in six reports.
- **Could not resolve:**
  - **Conflicts with the skill (X1):** `library.md` says a component getter does *not* meet an api field (R-842) and value parameters are matched "not by its name"; `compiler.md` says "The export check compares no value parameter's name" (R-839). The entry says the opposite on both. I cannot tell which is current. Contradiction between the entry and the worker's skill.
  - "Taking a value parameter written `var` in the component is a worker's choice (R-844, which holds it)" — whether "worker's choice" means an unratified choice that may be reversed, and what "which holds it" means (the row records it? the row is open on it?). Unclear wording.
  - "it compares the component's abstract members against the api's" — in which direction, and with what effect (is a component abstract member absent from the api refused?). Unclear wording.
  - Gating "by the distance stage's per-site list" — how a list gates, given F-53 says a rise turns no gate red. Unclear wording.
  - `settable` — modifier not in the skill. Language concept I lack; inferable.

## F-286 — The fourteen components' apis state the same members at the same headers as their components

- **Established:** `FortressLibrary.fsi` marks `abstract` every member its component leaves bodiless, and restates the others at the component's headers; the component declares every api-`abstract` member. Unbuilt subscripts are left out of the api. Where the api's type is the contract, the component adopts it (`RR64.truncate` at `ZZ64`). `String`'s 14 api-`abstract` members (listed) are bodiless in the component's `String` trait and defined in `FlatString`, `CatString`, `EmptyString`, `SubString`. `String`'s `excludes { Number, Char, AnyMultiplicativeRing }` matches; `AnyList` states its exclusion of `String`. The twelve apis' 157 top-level operators match; 9 that differed are now aligned (`#` and `:` at the api's `CompactFullRange` types, `BIG ||`/`BIG |||` generic, `List`'s api at the component's comprehension type). `CovariantCollection`'s api matches its component.
- **Conditions:** All fourteen components of the distance.
- **Consequence:** The export check finds no difference, so the distance has no export error (F-53). When editing any of these, keep both files at the same headers and `abstract` marks.
- **Evidence:** The distance stage's per-site list, `compiler_tests/ExportOperatorMatch`, `XXXExportOperatorHeader`, `ExportVarObjectParameter`; walk's values by three `tests/` programs. Detail in five reports.
- **Could not resolve:**
  - "restates the other members at the component's headers, which the first two reports of the Detail list" — whether the reports list the restated members or the headers. Unclear wording.
  - "the subscripts that the component never built" — which subscripts (subscripting operators of which types?). Unclear wording.
  - "Where the api's type is the contract" — the criterion is not given; `library.md`, "Designing a change", gives three cases, which may be what is meant. Unclear wording, partly resolved by the skill.
  - "each define all 14 under walk" — two readings: they define all 14 (shown by walk tests), or they define them only for walk. Unclear wording.
  - "`AnyList` states its exclusion of `String` itself" — whether "itself" means in `AnyList`'s own declaration rather than only through `String`'s clause. Unclear wording.
  - "The 9 that differed are stated once on both sides" and "`List`'s api at its component's comprehension type" — what "stated once" means, and the three groups named do not visibly add up to 9. Unclear wording.
  - "its `upward` takes its target type from its first argument" — what `upward` and its "target type" are. Library concept I lack.
  - An `XXX` test among the gates (X4).

## F-287 — The export check reads every top-level operator of an api under its declared name

- **Established:** `ExportChecker.scala` admits a name via `isCheckedName` and reads only keys where a declared function is filed by its own name, never the span-based key the index also uses. A narrower return type in the component is refused at the api's header, though the specification accepts it (R-834). An api operator is not satisfied by a component functional method (R-835) or by a declaration naming its static parameters differently (R-836), as for named functions.
- **Conditions:** Compiled export check only.
- **Consequence:** Declare each exported operator in the component as a top-level operator at the api's header, with the same static-parameter names and the same return type.
- **Evidence:** `compiler_tests/XXXExportOperatorHeader`, `ExportOperatorMatch`, the per-site list. Detail in `rung-export-operators/REPORT.md`.
- **Could not resolve:** "the span key that the index also files each function under" — the index and its span key are implementation concepts not in the skill (`library.md`, "Editing", mentions an "unambiguous name made from the span", which may be it). Concept I lack, not blocking.

## F-288 — The fourteen components the distance checks are closed under import

- **Established:** `List` imports `CovariantCollection` and `OneShotFlag`; both are distance targets (`tools/distance/run.sh`) and import nothing. Every `ArrayList` holds `OneShot` fields and every list comprehension uses `covariantCompr`, so after the switch-over `List` compiles only with both.
- **Conditions:** The distance measures the checker, not the code generator.
- **Consequence:** The distance's set of fourteen needs no further component to be complete.
- **Evidence:** "Test: the distance stage." Detail in `rung-list-imports/REPORT.md` and `batch-28-review.md`.
- **Could not resolve:**
  - The title claims closure for all fourteen, but the body shows it only for `List`'s two imports; whether the twelve import only one another is not stated. Unclear wording.
  - "the distance measures the checker, not the code generator" — whether this is a caveat (distance 0 does not mean `List` compiles) or the reason for including the two. Unclear wording.
  - How "the distance stage" tests closure (what would fail if an import were missing from the targets). Unclear wording.

## F-290 — The checker finds errors in library components and apis outside the distance

- **Established:** At climb batch 22, the distance's driver over the library's 40 other components (excluding the compiler's three prelude files and `GeneratorLibrary`) found 624 component errors in 30 components, at least 92 api errors in 10 apis, and 25 crashes. `Avl.fss` stops at name binding on both paths (R-830). MicroGPT's imports at batch 22: `System` 2, `File` 4, `FileSupport` 24, `FortressAst` 1. At commit `832f7d0d91`: `System` 0 (F-321), `File` 1 (an export error), `FileSupport` 24 — all outside the fourteen. `CovariantCollection` and `OneShotFlag` have since joined the fourteen and read 0.
- **Conditions:** Measured once; api counts stop at the first failing stage (a lower bound).
- **Consequence:** Distance 0 does not mean the whole library checks; microGPT's `File` and `FileSupport` still have checker errors.
- **Evidence:** "No test checks it." Detail in four notes.
- **Could not resolve:**
  - The "40" includes the two components that have since joined the fourteen, so the current number outside is unclear (38?). Unclear wording.
  - Whether `832f7d0d91` is later than climb batch 22, and `FortressAst`'s count at that commit. Unclear wording.

## F-294 — The specification's export rule asks the component to declare every field and method of an api's trait or object

- **Established:** The revised specification requires each api trait/object field and method to be declared in the component, abstract ones at their header with or without body (following P-158). The Working Draft required no declaration of an abstract method. `apis.tex`, "Component and API Identity", requires no body for an abstract member and is unchanged.
- **Conditions:** The compiled check departs in two ways named in the Appendix I entry's Effect: it accepts a component value parameter written `var` (a worker's choice, R-844), and for a non-abstract method it requires the identical header including return type where the rule accepts a narrower return type (R-834's method half).
- **Consequence:** Follow the specification for intent, the compiled check for what passes.
- **Evidence:** Read in the specification source.
- **Could not resolve:** "a worker's choice (R-844)" — as in F-282. "R-834's method half" — the row's other half is not named (functions/operators, per F-287?). Unclear wording, minor.

## F-297 — The compiled export check asks the component to declare each api member written `abstract`

- **Established:** `equalListMembers` counts every api member and matches an abstract one through `equalAbstractMember` / `equalFnHeaders(..., true)` (the team's 2009 comparison). A missing one is refused 'missing members of the trait/object in the component', one at another header 'different method'. An abstract getter is also met by a non-`hidden`, non-`private` component field of its name and type, since a trait's field declaration declares its abstract getter (`traits.tex`).
- **Conditions:** Compiled path only; walk compares no component with its apis (R-841).
- **Consequence:** Declare each api-`abstract` member in the component at the api's header.
- **Evidence:** Five `compiler_tests/` tests and the distance's per-site list. Detail in two documents.
- **Could not resolve:** Nothing that blocks. Matches `library.md`.

## F-334 — The checker orders candidates and ancestors by a linear extension of their partial order

- **Established:** Call candidates, coercion candidates and a trait's ancestors are ordered by `PartialOrder.scala`'s `minimal` and `linear`, replacing comparison sorts in `Functionals.scala`, `CoercionOracle.scala` and `Formula.scala`. So a call with 32 or more candidates no longer crashes the checker. The old sort's crash in `value object Char` ("Comparison method violates its general contract!", R-929) is gone; on the one library the errors are otherwise unchanged.
- **Conditions:** A call's candidates follow the order of their declarations' places; tie handling is F-408's.
- **Consequence:** The distance reaches the end of `Char`.
- **Evidence:** `compiler_tests/PartialOrderCandidatesCompiled`, `TieAmongMostSpecificCompiled`, `PartialOrderJUTest`, the distance stage.
- **Could not resolve:**
  - "read once a pair" — read as "each pair compared once". Unclear wording, resolvable.
  - How the linear extension and the order of places combine (place order among incomparables?). Unclear wording.

## F-370 — The checker takes a component's omitted types from the exported api

- **Established:** Omitted parameter and return types of functions and methods, object value parameter types, field types and top-level variable types are taken from the exported api's declaration — for a method only where the api's declaration of its trait/object lists it. An omitted return type comes from the one api declaration of the same name whose parameter types match (compared like `ExportChecker.equalTypes`; an untyped parameter matches anything); with none or several, nothing is taken. So the choice is independent of identity-hash order.
- **Conditions:** Where no api gives a parameter's type, the checker refuses it (F-266, R-405). An object's untyped value parameter crashes the checker (R-1032, repair unsettled). Walk compares no component with its api (R-841).
- **Consequence:** A component may leave types to its api on both paths; the checker checks bodies with the api's types.
- **Evidence:** Observed (same output with and without written types, compiled and walk); read in `ApiTypeExtractor.scala`. `OmittedReturnTypeFromApi` and `OmittedMethodReturnTypeFromApi` gate return types; nothing gates the whole.
- **Could not resolve:**
  - "An object's untyped value parameter stops the checker" — two readings: only when no api types it (as placed after "Where no api gives the type"), or always, which would contradict "a component may leave all its types to its api". Unclear wording.
  - "With no match or several, it takes none, and the declaration is left as written" — what follows for the declaration (refused, or return type inferred from the body?). Unclear wording.
  - "R-405 gives the case on both paths" — which case. Unclear wording.

## F-408 — The checker chooses among a call's declarations by declared signatures, in order of place

- **Established:** Builds P-45 (choice by declared parameter types) and P-60's tie (several most specific declarations under a closed trait), `self` in signatures per F-225. Candidates are ordered by file, line, column. In a tie, duplicates count once and one more specific than every other on its declared arrow wins. P-60's tie is typed by its intersection when no relevant declaration has static parameters. Other ties are 'Ambiguous call ...', except where the overloading check reports them (within the unit being checked, or among duplicates); an undecided tie among the unit's own declarations in a set the overloading check accepts is kept by place with no error (R-1136). Uncoerced beats coerced; a tie among coerced ones is "Ambiguous coercion" except in three cases. The code generator casts `self` where the chosen declaration takes a listed type (F-377).
- **Conditions:** Where place order decides a call, the tree departs from P-181 (R-1136, R-1143, R-1145).
- **Consequence:** Call choice no longer depends on identity hashes; `QQ`'s calls on `self` take `Ratio`'s declarations. A worker should not rely on place order deciding a call, since P-181 asks for a rule or a static error.
- **Evidence:** Five `compiler_tests/` tests and `XXXInferAmbiguousCoercion`. Detail in `rung-checker-most-specific/REPORT.md`.
- **Could not resolve:**
  - "P-60's tie, several most specific declarations under a closed trait" — what makes a tie "under a closed trait" (declarations at each `comprises`-listed type?). Language concept I lack; not in the skill.
  - "the one more specific than every other on its declared arrow decides" — how a tie can contain one more specific than the others (a tie by instantiated signature but not by declared arrow?). Unclear wording.
  - "save a tie that the overloading check reports instead: among the declarations of the unit, the component being checked, or among duplicates" — parses only after the next sentence; "the unit, the component being checked" leaves out apis, which F-42 calls units too. Unclear wording.
  - "outside three narrow cases" — the cases are only in the report. Unclear (deferred) wording.
  - "with `self` in the signatures as F-225 gives" — needs F-225. Not blocking.

## F-108 — Under three JVM flags together, walk's ambiguity message has a fixed order for a given library

- **Established:** With `-XX:+UseSerialGC -XX:TieredStopAtLevel=1 -XX:ActiveProcessorCount=1`, walk's overload-ambiguity message names its two declarations in an order fixed for a given library; a library edit can flip it. Which flag fixes it is unknown. Without them (as `bin/fortress` and the suites run) the order varies (R-430).
- **Conditions:** Walk only.
- **Consequence:** Never pin or compare the order; the harness reads only that the `XXX` test fails, and no gate stage compares the message (P-103).
- **Evidence:** Observed, `rung-wrap-operators/JUDGE.md`.
- **Could not resolve:** `interpreter.md` says "On one core, the order is fixed", attributing it to one core, where the entry says the responsible flag is unknown. Minor tension with the skill; does not change what to do.

## F-111 — The count and distance stages run only the compiler's phases up to the type check over the library

- **Established:** Both stages run the phases up to the type check over the interpreter's library (count via `WorldFlip -stop check`, cutting `PhaseOrder.compilerPhaseOrder`; distance via `DistanceMulti -order check`, the same six phases written out). None is walk's own. So edits under `Specification/`, `Documentation/`, the test corpora, `interpreter/evaluator/`, `interpreter/glue/`, or `explorations/` outside `tools/checker-count/` and `tools/distance/` cannot move their counts. Glue-class strings are resolved only by walk; `nativeHelpers/` helpers are read through the compiled path's parse-time rewrite and checked against their Java signatures (F-298, F-299). The distance stage's default `compile` setting takes the extends-`Object` switch from `Shell.useCompilerLibraries()`'s first line, which turns it off: unbounded type parameters are bounded by `Any`.
- **Conditions:** Read in code, not measured, except the setting, observed in the stage's output.
- **Consequence:** After edits only in those folders, the stages need not be rerun. With the extends-`Object` switch on, the twelve gave 685 errors at batch 22, 580 from the `Object` bound — so the switch must stay off.
- **Evidence:** Read in `WorldFlip`, `DistanceMulti`, `Shell.useCompilerLibraries`, `PhaseOrder`; the stage's own output line quoted.
- **Could not resolve:**
  - "the same six phases" — the skill lists seven phase names up to and including TYPECHECK (`compiler.md`), so which six is unclear (parse excluded?). Unclear wording.
  - "under the compile command's own setting" in the title — opaque until the last sentences explain the `compile` setting. Unclear wording, resolvable.
  - "the extends-`Object` switch" — not in the skill; read as a switch that bounds unbounded type parameters by `Object` instead of `Any`. Implementation concept, inferable.

## F-295 — The distance stage counts each api's own errors and crashes

- **Established:** The distance stage's patched checker copies print tagged lines: `add-patch.py`'s `StaticChecker` prints `@@SC` lines (per-stage errors and counts per unit, caught crashes); `shadow-patch.py`'s copies print `@@TC` lines (per-unit error counts and errors, unit and declaration crashes). `tools/distance/table.py` replaces `#total` with `none:` naming an api whose `@@TC API` line has `errors=` > 0 but which printed no `@@SC` line, and turns `@@TC API-CRASH` into a `#crash` row of kind `api`. It ignores `@@TC COMPONENT-CRASH` lines.
- **Conditions:** Distance stage only.
- **Consequence:** An api error seen only by a later target cannot hide. A component crash outside the stages `add-patch.py` catches does not appear in the table.
- **Evidence:** `tools/distance/test_classify.py`, `Readings`. Detail in `rung-list-imports/REPORT.md`.
- **Could not resolve:**
  - "turns `#total` into `none:`" — what this marks and what follows: I guess it makes a table "with no total", which F-53 says makes the gate red, but the entry does not say so. Unclear wording.
  - "an error in an api that only a later target checks" and "printed no `@@SC` line of its own" — when an api is checked only by a later target and why it would print `@@TC` but not `@@SC`. Unclear wording.
  - The title says the stage "counts" each api's errors, but the body says such an api replaces the total with a marker; whether its errors enter any count is unclear. Unclear wording.
  - "shadow" here (`shadow-patch.py`, distance) vs F-53's shadow (`checker-count/shadow-src/`, count) — whether they are the same mechanism. Unclear wording (X3).
  - Whether a worker must look for `COMPONENT-CRASH` lines by hand, since the table drops them. Not stated.

## F-354 — A jar comparison cannot show a compiler change left the compiled code unchanged

- **Established:** The code generator's order of a class's methods and of a dispatch method's tests follows JVM identity hashes (R-996), so compiles by different builds can differ in bytes. Two cold compiles by one build gave equal classes at `832f7d0d91` (the default identity-hash sequence repeats per run); with probe Y's patch, two compiles of `CompilerBuiltin` by one build differed in 16 of 312 classes.
- **Conditions:** Measured once.
- **Consequence:** Use tests, not byte comparison, to show a compiler change left the prelude undisturbed; an order-dependent result can come and go between builds.
- **Evidence:** `plan-31/probes/probe-y.md`, section 6.
- **Could not resolve:**
  - Why one build gave different bytes across two compiles once probe Y's patch was applied, when the previous sentence says one build's compiles are equal. Whether those two compiles were cold is not said. Unclear wording.
  - "probe Y" — unknown to the reader (X3).
