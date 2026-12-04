# Cold read: pilot-2, inference entries

File read: `explorations/coordinator/overnight-2026-12-04/runs/pilot-2/inference/clean.txt` (26 entries, all facts; the last has no number).

Context used: `CLAUDE.md`; `.claude/skills/fortress-repo/SKILL.md`; from `references/`: `library.md` (whole), `records.md` (whole), `compiler.md` (glossary and lines on coercion, typecase and intersections), `interpreter.md` ("How walk evaluates a program", lines 10-23), `tests-writing.md` (the `XXX` lines), `gate.md` (`summary.txt`). Nothing else.

## Points across entries

- Record jargon that the skill does not define, used in several entries: "builds P-n" (read: implements the curator's decision P-n); "on the distance" or "a site of the distance" (read: contributes an error to the distance stage's table; the skill defines only the stage); "plain-bounded" (read: a bound that does not name the parameter, against F-bounded); "lone type parameter" (read: F-73's "a type parameter that is the whole type of each parameter it occurs in"); "answer" (read: return); "a worker's choice" and "the coordinator's choice" (status unclear: may a worker change them?); "rung", "skeptic".
- Positions cited by number with no gloss: P-46, P-48, P-49, P-50, P-51, P-59, P-74, P-76, P-78, P-124, P-151, P-173. Most entries say enough around the citation; where the meaning depends on the position, I say so below.
- One conflict with the skill: F-367 against `interpreter.md` on top-level variables of arrow type (see F-367).
- One conflict with the skill: F-85 against `library.md` on whether anything reaches `__bigOperator2` (see F-85).
- The last entry has no number.

---

## F-28 "Walk instantiates a generic declaration declared to return `Any`"

- **Established:** Under walk, a generic function whose declared return type is `Any` can be called and instantiated. `MakeInferenceSpecific`, the walk class that visits the declared return type during inference, handles `Any` as it handles a trait type. A type form with no case in that visitor stops walk with the internal error "Missing visitor for".
- **Conditions:** Walk only. Among the forms with no case, only the dimension types `TaggedDimType` and `TaggedUnitType` can be written as a return type, and dimensions are not built (R-26), so walk cannot evaluate them anyway.
- **Consequence:** A worker can write a generic declaration that returns `Any` for walk. No other writable return type reaches the missing-visitor error; adding the dimension cases waits for dimensions.
- **Evidence:** `tests/GenericReturningAny.fss`; the missing cases read in the code; `compile-ladder/rung-walk-dispatch/REPORT.md` section 3.
- **Could not resolve:**
  - "Of those forms": the forms with no case are not listed, so I cannot tell what the unwritable ones are. Unclear wording.
  - Whether a generic declaration that returns a dimension type now stops with "Missing visitor for" or with an earlier dimension error. Unclear wording.

## F-51 "Under walk, the library's array-scalar and matrix-scalar operators take a `ZZ32` scalar with `RR64` elements"

- **Established:** Under walk, the library's array-scalar `+`, `-`, `MIN`, `MAX`, and the matrix-scalar juxtaposition and `DOT`, accept a `ZZ32` scalar beside a container of `RR64` elements: the container fixes the type parameter at which the scalar's parameter is typed, and by F-137's rule walk converts the narrower scalar to `RR64`.
- **Conditions:** Walk only; these operators only; inferred from F-137 and the declarations, not run. The compiled path is not stated.
- **Consequence:** A worker may expect such mixed calls to run under walk, but should run one before relying on it, since nothing measured it.
- **Evidence:** Inference from F-137 and the operators' declarations; `reviews/numeric-hierarchy-integration-review/row388-container-probe.md`.
- **Could not resolve:**
  - "array-scalar": whether the scalar-first order (`3 + a`) is included. Unclear wording.
  - "matrix-scalar ... `DOT`": I do not know which library operator takes a matrix and a scalar under `DOT`. Library concept I lack.
  - The compiled path's behaviour for these calls is not said. Unclear wording (an omission).

## F-73 "The compiled checker infers a generic call's static arguments with coercion"

- **Established:** When the compiled checker infers static arguments, it allows coercion. A type parameter that is the whole type of each parameter it occurs in (`T` in `pick[\T\](x: T, y: T)`) takes the narrowest type that every argument converts into and that its bound allows, searched among the arguments' static types, their coercion targets and the bound (the bound only when it is a trait other than `Object` or `Any`). When another argument fixes `T` through `Box[\T\]`, a narrower argument at a `T`-typed parameter is converted (`scale(b, 3)` with `b: Box[\RR64\]` gives `T = RR64`). The expected type takes part (F-78). A parameter that only numerals fix, with no expected type, takes the narrowest default that holds them all (F-342). Among overloads, a declaration that needs coercion ranks below one that does not; a tie among coerced declarations is refused, "Ambiguous coercion", except in three narrow cases. One case: when the tied declarations differ only where the call passes a numeral, the numeral is read as `ZZ32` (or `ZZ64`, or `ZZ`, if it does not fit), which implements P-173.
- **Conditions:** Compiled checker. Walk does the same from run-time types (F-137). Refused: a call with an untyped function argument in the coercion attempt (R-507), and a call with more than 64 combinations of candidate types (R-506).
- **Consequence:** Compiled programs may pass mixed widths to a generic function without explicit conversion. Avoid untyped function arguments where only coercion makes a call fit, and calls with very many candidate combinations. Expect "Ambiguous coercion" for tied coerced overloads, except a numeral tie.
- **Evidence:** `compiler_tests/NatLitArgChecker`, `CoercionGenericFnCompiledRungC`, `InferCoercionShapes`; for the ambiguity, `XXXInferAmbiguousCoercion`, `XXXInferSigmaTie`; for the numeral tie, `InferNumeralTie`; `compile-ladder/rung-inference-checker/REPORT.md` section 3.2.
- **Could not resolve:**
  - "outside three narrow cases": only one case (the numeral tie) is described; the other two are not named. Unclear wording.
  - Whether the "Ambiguous coercion" refusal is the intended rule or a defect: it is gated by `XXX` tests, which `tests-writing.md` uses to record defects, yet no ledger row is cited. Unclear wording.
  - "SigmaTie": I cannot tell what tie this test name means. Term I lack.
  - "the narrowest default that holds them all": a numeral's defaults (`ZZ32`, then `ZZ64`, then `ZZ`?) are not given here. Language concept I partly lack.
  - "64 combinations of candidate types": a combination of what (one candidate per type parameter?). Unclear wording, minor.

## F-78 "The compiled checker instantiates a type parameter that nothing at a call fixes at the intersection of its upper bounds"

- **Established:** In the compiled checker, a type parameter that nothing at the call fixes takes the intersection of its upper bounds, never `BottomType`; an unbounded one is bounded by `Any` on both paths (F-296), so it takes `Any`. With an expected type, the checker tries in order: (1) subtyping without the expected type, kept if the result converts to it; (2) subtyping with it; (3) coercion with it; (4) coercion without it. Attempt 2 lets a call type-check whose untyped function argument only the expected type fixes, since attempt 3 cannot check such an argument (R-507). The curator's P-49 decides 1 and 3; 2 and 4 are a worker's choice (decision record D4). An argument of intersection type fixes a parameter at the whole intersection, not at one conjunct.
- **Conditions:** Compiled checker. An instance at an intersection dies as it loads (R-559).
- **Consequence:** Do not expect `BottomType` from the checker. Attempts 1 and 3 follow the curator; 2 and 4 do not. Avoid instances at intersection types in compiled programs.
- **Evidence:** `compiler_tests/InferResultOnly*`, `InferContextKeepsFit`, `CoverageReturnInferred`; the list `attempts` in `scala_src/typechecker/impls/Functionals.scala`; `compile-ladder/rung-instance-bound/REPORT.md` sections 1 and 7.
- **Could not resolve:**
  - "Such an instance dies as it loads": only the instance fixed by an intersection-typed argument, or also the title's instance at the intersection of several upper bounds? Both are intersections. Unclear wording.
  - "a worker's choice": whether a worker may change attempts 2 and 4, or must keep them. Unclear status.

## F-85 "In the interpreter's library, the generator, `Condition` and reduction declarations pass the compiled checker through forms that the library already uses"

- **Established:** These library declarations give the compiled checker no errors, using the library's own idioms. `__bigOperator2`'s fused branch (the `typecase` arm that runs a nested big operator through `generate2`) casts its result to its declared result type with `cast[\O0\]`, the library's way (F-264) to type an arm whose type the `typecase` cannot show, as `__builtinFactory1`'s `N[\0\]` arm does. So the checker never types that body as `OR(I0,O0)`. Each `Condition` method that calls `cond` writes the result type as `cond`'s static argument, as `cond[\Maybe[\G\]\]`.
- **Conditions:** The interpreter's library, as the distance stage checks it.
- **Consequence:** These declarations add nothing to the distance stage. A worker writing similar code should cast a `typecase` arm with `cast[\T\]` and write `cond`'s static argument.
- **Evidence:** The distance stage; `tests/GeneratorDeclarations.fss` and `tests/NestedReductionFusion.fss`, which run the fused branch; `compile-ladder/rung-generator-slips/REPORT.md` sections 5 and 8; `compile-ladder/rung-body-arguments/REPORT.md` section 9.
- **Could not resolve:**
  - Conflict with the skill: `library.md` says "no desugaring calls the library's `__bigOperator2`", but this entry says two tests "run the fused branch" of `__bigOperator2`. I cannot tell how they reach it (a direct call?). Unclear wording.
  - `OR(I0,O0)`: I do not know what `OR` is here (a union type, a library type function?). Language concept I lack.
  - "the generator, `Condition` and reduction declarations": which declarations (the `Generator` trait and its methods, all of them?). Unclear wording.
  - "no site of these declarations is on the distance": read as "none adds an error to the distance stage". Record jargon, resolved by guess.

## F-87 "The compiled checker gives a call its expected type ... at [a list of contexts]"

- **Established:** The compiled checker passes an expected type to a call, for inferring its static arguments, at: a typed declaration's right-hand side; a clause of an `if` without `else` (expected `()`); a block's last expression (the block's expected type, also after local declarations); a `typecase` clause; a juxtaposition; an operator repeated across three or more operands; a `label` body and each `exit` value (P-50); another call's argument (with the retry of F-221, P-51). In a juxtaposition or repeated operator, the expression's expected type goes to the application it becomes. Since `f(x)` parses as a tight juxtaposition, the expected type reaches calls written `f(x)`, method calls and operators. Only desugared code reaches the `SJuxt` case with `fnApp` true in `Operators.scala`.
- **Conditions:** Compiled checker. The specification's "The expected type" paragraph lists every context.
- **Consequence:** To change expected-type handling for a call written `f(x)`, editing the `fnApp`-true `SJuxt` case alone does nothing.
- **Evidence:** `compiler_tests/InferResultOnly*` (with `InferResultOnlyLabelBody`), `Infer*Context`, `InferCoercionShapes`; `compile-ladder/rung-checker-contexts/REPORT.md` section 1; `reviews/numerics-plan-coordinator/measure-D.md` section 1.
- **Could not resolve:**
  - Whether contexts missing from the list, such as the branches of an `if` with `else`, get no expected type, or were left out of the entry. Unclear wording.
  - "gives its clause the type `()`": read as the expected type `()`. Unclear wording, minor.

## F-221 "The compiled checker retries a call written as another call's argument against each enclosing declaration's parameter type"

- **Established:** When an enclosing call is not accepted as written, the compiled checker checks an argument that is itself a call again, with each candidate declaration's parameter type as its expected type. It does this only after the as-written check (P-49), so a declaration that accepts the call as written is never passed over (P-51). A reduction desugars to `__bigOperator(BIG OP(), ...)`, so a plain-bounded big operator, as that call's argument, takes the reduction's expected type; an F-bounded one follows F-364. A chain `a OPLUS b OPLUS c` that only the retry makes acceptable to a multifix declaration runs that declaration, not the binary one.
- **Conditions:** Compiled checker. Walk gives such an argument no expected type (R-705).
- **Consequence:** The paths can differ for a call written as an argument; a program for both paths should not rely on the retry.
- **Evidence:** `compiler_tests/InferCallArgument*`, `InferBigOperatorExpectedType`; `compile-ladder/rung-argument-context/REPORT.md` sections 1, 5, 8 and its `SKEPTIC.md` finding 5.
- **Could not resolve:**
  - "multifix declaration": an operator declared over three or more operands at once? Not in the skill. Language concept I lack.
  - Why the chain sentence matters: whether running the multifix declaration is the wanted result and what would run without the retry. Unclear wording.
  - "plain-bounded": read as a bound that does not name the parameter. Record term, resolved by guess.

## F-59 "`SUM` and `PROD` take their identity from their static argument"

- **Established:** `SUM` and `PROD` get their identity from their static argument `T`, through `additiveIdentity` and `multiplicativeIdentity`, which implement P-78 with a "witness" `typecase` over a value of type `() -> T`, one clause per number type. A type no clause names falls to `cast[\T\](0)` or `cast[\T\](1)`. So under walk an empty or filtered `SUM` over a non-number additive group ends in `CastError` (R-436). An unwritten static argument is inferred by the checker (F-364, F-221) and by walk (F-228). The model's one clause-form sum, `∑[j <- 0#i] matCount(j)` in `matOffset`, writes none; it is the body of a top-level function declared `ZZ32`, so both paths sum at `ZZ32`. The team's tests and the library write the argument (F-285). `SUM e` over a collection and `x DOT y` need none; under walk `SUM <|1, 2, 3|>` is 6.
- **Conditions:** The `CastError` is stated for walk.
- **Consequence:** Avoid an empty or filtered `SUM` over a user group. The model's sum is sound at `ZZ32` on both paths.
- **Evidence:** `compiler_tests/WitnessIdentityRungG`, `InferBigOperatorUnwritten`, `InferBigOperatorSelfBound`; `perf-probes/where-clauses/REPORT.md` A.4, B.0, B.3.
- **Could not resolve:**
  - "witness `typecase`": read as "a `typecase` on a value whose type carries `T`, since a `typecase` cannot test `T` itself". Term not in the skill, resolved by guess.
  - Whether the compiled path also ends in `CastError` (the entry says "under walk"; `library.md` names no path). Unclear wording.
  - "filtered `SUM`": read as a `SUM` with a boolean clause; why it reaches the identity is not said. Unclear wording, minor.

## F-60 "The coercions between number types carry a sum's zero and a product's one into each type that they convert into"

- **Established:** On both paths, number coercions keep arithmetic, so a coerced zero is the wider type's zero and a coerced one its one. A maximum's or minimum's identity (the type's least or greatest element) is not carried by coercion, and `ZZ` and `QQ` have none. The library's generic `BIG MAX` and `BIG MIN` have no identity, so an empty one raises `EmptyReduction`. A reduction makes its identity at its own type (P-78).
- **Conditions:** The carrying is argued by reading, not tested.
- **Consequence:** A sum's or product's identity made at a narrower type and converted is correct; a max's or min's is not. Expect `EmptyReduction` from an empty `BIG MAX` or `BIG MIN`.
- **Evidence:** `tests/simpleSum` asserts the empty `BIG MIN`; an empty `BIG MAX` raised under walk when measured (`reviews/flattening-questions-ways.md`); `reviews/max-min-identities-judgement.md` sections 1 and 2.
- **Could not resolve:**
  - What the carrying is for, given that a reduction makes its identity at its own type: where does a converted identity arise? Unclear wording.
  - Whether an empty `BIG MAX` raises `EmptyReduction` on the compiled path (only walk measured). Unclear wording.

## F-228 "Under walk, a clause form that writes no static argument ... instantiates its big operator by a declared type, else by the join of its elements' run-time types, else at its bound"

- **Established:** Under walk, a reduction or comprehension with no written static argument instantiates its big operator: (1) by its value's declared type: a local variable's type, or a top-level or local function's declared return type, also where the clause form ends a block; else (2) by the join of its elements' run-time types; else (3) at the instance no hint gives. Not directing: a method's return type, a top-level variable, a field, an assignment, a function expression, a branch, a call's argument, another clause form's body. Without a declared type, the clauses run once into `__elemsOf`, which keeps the elements in order at their join; the operator is instantiated at that join and reduces the collected elements, so each body runs once. If the declared type or join does not fit the bound: a plain-bounded parameter takes its bound; an F-bounded one stays open (F-143). So a `SUM` of `ZZ32` and `RR64` values (join `Number`, outside the bound) runs each `+` at its operands' types; likewise with no element and no declared type. A user big operator returning its own trait is read through the `BigReduction`, `Comprehension` or `BigOperator` it extends.
- **Conditions:** Walk only. Open defects: R-716 (empty, no declared type), R-717 (comprehension built at the join), R-510 and R-705 (call's argument).
- **Consequence:** Under walk, declare a local variable or function return type to direct the instance. At the non-directing places, write the static argument.
- **Evidence:** `tests/UnwrittenListMapComprehensionWalk`, `UnwrittenComprehension*Walk`, `ComprehensionTypedBindingWalk`, `UnwrittenSetBigOperatorsWalk`, `UnwrittenEmptyFloatSumWalk`, `IntMapComprehensionTypedWalk`, `UserBigOperatorResultTraitWalk`; `compile-ladder/rung-walk-elements/REPORT.md` sections 1, 5, 6, 10; `compile-ladder/rung-walk-overload-if/REPORT.md` section 1.
- **Could not resolve:**
  - "the coordinator's choice": "coordinator" is not defined in the skill (the curator is), so I cannot tell whether the declared-type and join rules bind a worker like a position. Unclear status.
  - The title says "else at its bound", but the body says an F-bounded parameter stays open. The entry contradicts itself. Unclear wording.
  - R-717 calls "a comprehension ... built at its elements' join" an open defect, while the entry presents the join as the rule. I cannot tell the intended behaviour. Unclear wording.
  - "the library types `__bigOperator`'s local function, declared `body(i: I): L`, at the element type `I`": I cannot tell what this changes or why a worker needs it. Unclear wording.

## F-242 "`SUM`'s fusion with `MAX` and `MIN` runs through `SumReduction`'s two `distribute` overloads and `ActualReduction`'s generic `distribute`"

- **Established:** The fusion of `SUM` with `MAX` and `MIN` (the max or min of sums in one pass, through the team's `Generator2` and the pairs `MaxSumReductionPair`, `MinSumReductionPair`) runs through `SumReduction`'s two `distribute` overloads and the inherited generic `distribute` of `ActualReduction`. These give no distance-stage error: a `where` clause on each overload clears four unmet-bound errors, and the generic `distribute` returning `PossibleReductionPair[\K\]` (its own `K`) lets the overloads meet the Return Type Rule (F-75), clearing two errors. The team's commented-out text, returning `PossibleReductionPair[\R\]`, would only move those errors. Under walk, with the catch-all `distribute` at `Any` removed, every fused answer is kept. The team's explicit `r.distribute[\L1\](q)` stops every fused pair under walk (R-744). The fusion stays (P-151).
- **Conditions:** Walk for the run results; the distance stage for the errors.
- **Consequence:** Keep the fusion. Do not use the explicit `r.distribute[\L1\](q)`; it breaks fusion under walk.
- **Evidence:** The distance stage; `tests/GeneratorDeclarations.fss`; microGPT's two quick checks; `perf-probes/where-clauses/REPORT.md` A.1, A.2.1; `perf-probes/generic-distribute/REPORT.md` sections 3-5.
- **Could not resolve:**
  - "with the catch-all `distribute` at `Any` removed": whether the current library has removed it, or this was a probe. Unclear wording.
  - "the team's explicit `r.distribute[\L1\](q)`": whether this call is in the current library (then fusion would be stopped now, against "still fuse") or only in the team's original text. Unclear wording.

## F-243 "`AnyList`'s `addLeft` and `addRight` stay declared and defined in `AnyList`"

- **Established:** In the current library, `addLeft` and `addRight` are declared and defined in `AnyList`, rewritten under its `comprises { List[\E\] } where [\E\]` clause, and not in `List`. P-151 moves them into `List`, so the tree departs from the decision, and R-799 records the placement as contested.
- **Conditions:** `Library/List.fsi` and `Library/List.fss`, as read.
- **Consequence:** Not stated: a worker could carry out P-151 (the skill says to carry out the curator's decisions) or leave the placement while R-799 is contested.
- **Evidence:** Read in `Library/List.fsi` and `Library/List.fss`.
- **Could not resolve:**
  - What a worker must do about the placement. Unclear wording.
  - "respelled under its live ... clause": read as rewritten in terms of the `E` that the clause binds, "live" meaning not commented out. Unclear wording.
  - `where [\E\]` on a `comprises` clause: a type variable bound by a `where` clause. Language concept I lack.

## F-285 "The interpreter's library writes the static argument of every clause form whose big operator's bound names its parameter, and of every list comprehension"

- **Established:** In the fourteen components the distance stage checks, the library writes the static argument of every F-bounded big operator's clause form and of every list comprehension (P-78). Those left unwritten are plain-bounded (`BIG ||`, `BIG AND`, `BIG OR`, which the checker takes at their bound) or `BIG LEXICO` (no static parameter). So no distance-stage error comes from an unwritten argument; the checker could infer one (F-364), but the sites stay written. Under walk, the written comprehension makes `List`'s strided subscript return a `List[\E\]`, and `PureList`'s strided subscript also writes it and returns a `List[\E\]`. Compiled under the one library, a pure list's range subscript, strided or not, is refused (R-1159).
- **Conditions:** Those fourteen components.
- **Consequence:** In a library edit, write the static argument of an F-bounded big operator and of a list comprehension.
- **Evidence:** The distance stage (`explorations/coordinator/tools/distance/run.sh`, typecheck kind 0); `tests/WrittenReductionArgumentsWalk`, `NestedReductionFusion`, `PureListStridedSubscriptWalk`, `PureListStridedSubscriptObjectsWalk`; `compile-ladder/rung-body-arguments/REPORT.md` sections 3, 5, 7, 9.
- **Could not resolve:**
  - What `List`'s strided subscript would return without the written argument. Unclear wording, minor.

## F-344 "Under walk, a value of the four string objects is read at its trait `String` where walk infers a static argument"

- **Established:** When walk infers a static argument, a value of `FlatString`, `CatString`, `EmptyString` or `SubString` counts as a `String`, also inside tuple types: `Cell("s")` is a `Cell[\String\]`. Walk's printed type text also shows `String`, but "the ilk" still names the object, `FlatString`. The four are recognised through `LanguageTypes.java`, at three reads in `EvaluatorBase` and in `FTraitOrObject.toString`. Numbers need nothing like this, since `ZZ32`, `ZZ64`, `ZZ`, `NN64` and `RR64` are objects of their own names (F-379): `Cell(3)` is a `Cell[\ZZ32\]`, and `<|1, 2, 3|>` an `ArrayList[\ZZ32\]`.
- **Conditions:** Walk only.
- **Consequence:** A generic instance built from a string value is at `String`, not at the string object's type.
- **Evidence:** `tests/LanguageTypeInstancesWalk`; `compile-ladder/rung-walk-language-types/REPORT.md`.
- **Could not resolve:**
  - "ilk": I do not know this term (a run-time type name? a library function?). Not in the skill. Language concept I lack.
  - "Each is told by its declaring component": read as "each is identified by the component that declares it". Unclear wording.

## F-364 "The compiled checker instantiates a reduction that writes no static argument by its expected type, else by the type of its body, where the call as written is not accepted"

- **Established:** For a reduction `__bigOperator(BIG OP(), clauses)` with no static argument, the checker's `reductionApplication` first checks the call as written, where `BIG OP()` can be typed alone (plain bound or no static parameter). If that is not accepted, or its type does not convert to the expected type, it writes the static argument as the expected type, then as the body's type, each only where it satisfies the bound of the operator's one static parameter, and takes the first that is accepted and converts. The elements are converted to the instance. At a call's argument there is no expected type if the call is accepted without one (P-51), so a reduction there runs at its body's type. So `SUM`, `PROD`, `BIG MIN` and `BIG MAX` need no written static argument for the checker.
- **Conditions:** Compiled checker. The paths differ at a method's return type, a field, a top-level variable and an assignment (R-1008). Refused: two or more static parameters (R-1007). With an F-bound, a type error in the body is reported as the operator's refusal (R-1015).
- **Consequence:** A program for both paths writes the static argument at those four places.
- **Evidence:** `compiler_tests/InferBigOperatorSelfBound`; `InferBigOperatorExpectedType` and `InferBigOperatorUnwritten` still pass; observed once with the argument removed from the library's two `BIG MIN` sites, its list comprehension and the model's sum: no error; `compile-ladder/rung-static-argument-inferred/REPORT.md`.
- **Could not resolve:**
  - "meets the bounds": read as "satisfies", not the lattice meet that F-141 uses. Unclear wording, minor.

## F-365 "The compiled checker instantiates a reference to a generic function by the arrow type that receives it, and refuses one that the arrow type leaves open"

- **Established:** A reference to a generic function (one declaration, static parameters, none written), where an arrow type is expected, takes the static arguments that make its instance a subtype of that arrow type (`instantiatedReference`). As an argument, it is typed again in the retry with each candidate's parameter type (`retypable`). A static parameter that the arrow's domain does not fix (one that only the return type mentions) is refused with a message. An arrow type with its own static parameters is a subtype of no arrow type and coerces to nothing. The function's own static parameter counts as unbound even where the kind environment holds the same name for another declaration. The normalized-arrow memo keys on static parameters too.
- **Conditions:** Compiled checker. The tests pass a sized generic function to a non-generic callee; no test compiles the model's row lift, `rows(rmsn, x)`. Refused or stopped: an overloaded name with a generic member (R-1009), an untyped binding never applied (R-1010). Accepted, then dead at run time: an expected type that is not an arrow, as `Any` (R-1012); a functional method of a generic trait passed as a value inside the trait (R-1013).
- **Consequence:** In a compiled program, receive a generic function at an arrow type whose domain fixes every static parameter. Avoid the defect forms. The row lift's form is unproven on the compiled path.
- **Evidence:** `compiler_tests/GenericFunctionAsValueCompiled`, `GenericFunctionAsValueSameNameCompiled`, `XXXGenericFunctionAsValueOpenCompiled`, `XXXGenericFunctionAsValueUntypedCompiled`; `compile-ladder/rung-static-argument-inferred/REPORT.md`, "Step 2" and "5. Old against new".
- **Could not resolve:**
  - "The applied value of an untyped binding is refused with a message" beside "an untyped binding never applied (R-1010)": I cannot tell what "the applied value of an untyped binding" is, whether its refusal is the rule or a defect, or what the message is. Unclear wording.
  - "Refused or stopped": which of R-1009 and R-1010 is refused and which stops. Unclear wording.

## F-114 "`ant testSpecData` runs 130 of the specification's 135 extracted examples under walk, as a gate step, and all 130 pass"

- **Established:** `ant testSpecData` (`SpecDataJUTest`) is a gate step. It runs the extracted examples in `SpecData/examples/basic`, `preliminaries` and `advanced`, 130 in all, under walk, and all pass; `library/`'s five are not run. `testFast` excludes it. It implements P-124. Five of the 130 write no static argument on an F-bounded generic big operator; each is a nonempty clause form over `ZZ32`, so walk instantiates it at the join (F-228).
- **Conditions:** Walk only; the five by reading.
- **Consequence:** The specification's examples are a live gate under walk.
- **Evidence:** The last landed gate's `summary.txt` for the count and the time; the five read in the examples.
- **Could not resolve:**
  - "read in the examples, not run": the 130 do run. Read as "the instance of these five was found by reading, not observed". Unclear wording.

## F-137 "Under walk, a generic call's static arguments are inferred with coercion, by P-74's promotion"

- **Established:** Under walk, static-argument inference allows coercion, also for the declaration that dispatch picks (P-46). A lone type parameter takes the narrowest among the arguments' run-time types, their coercion targets and its bounds that admits every argument: `ZZ32` with `ZZ64` gives `ZZ64`; `ZZ64` with `RR64` gives the declared bound, since `ZZ64` converts to `RR64` only explicitly (P-74). With no narrowest candidate, F-141 applies. A parameter fixed through `Box[\T\]` lets a narrower argument convert at `T`, as in the checker. Because walk uses run-time types, the paths can instantiate differently where the static type is wider than the value: a deliberate departure under P-59 (R-509).
- **Conditions:** Walk. Not reached: a parameter only the result mentions, at a typed binding (R-510); varargs (R-511) and tuple parameters (R-1211) over mixed widths; and, by inference, a `ZZ32`-fitting numeral alone for a parameter whose bound a `ZZ32` neither extends nor coerces into (P-76).
- **Consequence:** Mixed-width generic calls run under walk; a program for both paths should not rely on static types narrower than the values.
- **Evidence:** `tests/InferCoercionRungK.fss`; `compile-ladder/rung-inference-walk/REPORT.md` sections 2 and 9.
- **Could not resolve:**
  - "lone type parameter": read as F-73's "whole type of each parameter it occurs in". Not defined here. Record term, resolved by guess.
  - "its bounds" as a candidate: whether walk, like the checker (F-73), skips `Object` and `Any`. Unclear wording.
  - "Nor does it reach ... a numeral": what happens then (a failure? an instance at `ZZ32` outside the bound?). Unclear wording.

## F-141 "Under walk, a type parameter that nothing at a call fixes takes its declared bound"

- **Established:** Under walk an unfixed type parameter takes its declared bound (P-48). A lone one with no narrowest candidate takes the bound if every argument is below it, else the arguments' join. One that appears only in function domains an odd number of arrows deep, never inside a static argument (`T` in `g: T -> ZZ32`), is bounded by the arguments only from above; with no lower bound it takes the meet of its declared bound and those upper bounds. An F-bounded one stays open (F-143). Clause forms follow F-228. Two defaults that are workers' choices: D3, a parameter mentioned only by another fixed parameter's bound takes that parameter's instance (`ap[\T, A extends T\](a: A)` gives `T` the type of `a`; deliberate, R-592); D5, a lone one whose bound mentions a static parameter has the arguments' supertypes as candidates and takes their narrowest common supertype, never its bound.
- **Conditions:** Walk. Open defects with expected failures: R-591, R-612 (keeps `BottomType`), R-616, R-587 (function expression with no declared return type gives `BottomType`), R-589.
- **Consequence:** Under walk, an unfixed parameter is at its bound, except the cases above.
- **Evidence:** `tests/Infer*Walk.fss`; `compile-ladder/rung-walk-instance/REPORT.md` section 2 and `decision-record.md` section 2; `compile-ladder/rung-walk-meet/REPORT.md` section 1.
- **Could not resolve:**
  - "the arguments' join where some argument is not [below the bound]": an instance outside the bound; what follows is not said. Unclear wording.
  - D5, "whose bound mentions a static parameter": another one, or itself too (itself is F-143's case)? Read as another. Unclear wording.
  - "workers' choices, defaults": whether a worker may change D3 and D5. Unclear status.

## F-143 "Under walk, a type parameter whose bound mentions itself and that nothing at a call fixes is left open, printed `OPEN`"

- **Established:** Under walk, an F-bounded type parameter that nothing fixes (`mk[\T extends Cmp[\T\]\]()` called `mk()`) stays open, printed `OPEN`: below every type, and matched by every value. A clause form reaches it only where neither a declared type nor the join fixes it. In comparing overloads, a tuple, arrow or generic type that holds the open type admits no more than it would with `BottomType` there (R-663, contested). In an ungated probe, a method over an open `T` in an object was the most specific and was chosen for every argument. A list comprehension at such a parameter, and `List`'s range subscript at a stride other than 1 on such a list, end in `CastError` (R-825, contested).
- **Conditions:** Walk.
- **Consequence:** Do not rely on an open parameter in overloading or in comprehensions.
- **Evidence:** `tests/InferUnfixedFBoundedWalk.fss`, `OpenTupleDispatchWalk.fss`, `OpenParameterListComprehensionWalk.fss`; `compile-ladder/rung-walk-open-param/REPORT.md` sections 1, 11 and `SKEPTIC.md` section 3; `compile-ladder/rung-body-arguments/SKEPTIC.md` section 3.
- **Could not resolve:**
  - "the rung's skeptic": "rung" and "skeptic" are not defined in the skill. Record jargon.
  - What "contested" means for a worker's next step. Unclear status.

## F-367 "Under walk a generic function is a value, received at the arrow type of its parameter or variable"

- **Established:** Under walk a generic function is a value with a type of its own (`FTypeGenericArrow`), below `Any` and below each arrow type it can be received at. At a function or constructor parameter, an arrow-typed local variable, an arrow-typed top-level variable (mutable or not), and an arrow-typed variable at assignment, it becomes the instance that a direct call with the arrow's domain types runs. A generic callee's static parameters are fixed by its other arguments first, so `rows(rmsn, x)` runs with a sized `rmsn`. Where the arrow leaves a static parameter open, and at `Any`, a type parameter or an untyped place, the value stays generic and each application infers. An overloaded name keeps its whole overload set, generic members included (`pick(twice)` runs `pick` over an arrow type, not `pick(x: Any)`; untested).
- **Conditions:** Walk. The checker refuses the generic-staying forms (R-1021), except at `Any`, where it accepts and the compiled run dies (R-1012). Defects: R-1018, R-1020 (a function with its own static parameters declared in a block does not run).
- **Consequence:** A program for both paths receives a generic function only at an arrow type that fixes all its static parameters.
- **Evidence:** `tests/GenericFunctionAsValueWalk.fss`, `GenericFunctionRowLiftWalk.fss`, `GenericFunctionAssignedWalk.fss`, `GenericFunctionTopLevelVariableWalk.fss`; `compile-ladder/rung-generic-function-value/REPORT.md`.
- **Could not resolve:**
  - Conflict with the skill: `interpreter.md`, "How walk evaluates a program", says an immutable top-level variable of arrow type keeps the generic value (R-1019, R-1176, R-1036), but this entry says a top-level variable of arrow type, "mutable or not", receives the instance. I cannot tell which is current.
  - "A callee's type parameter fixed only by a value's run-time type refuses the function (R-1018)": with `interpreter.md`'s example (`appT(half, v)` refused), read as "when another argument fixes the arrow's type parameter only by its run-time type". But the entry also says a callee's static parameters are fixed by its other arguments first, and `rows(rmsn, x)` runs. The difference between the two cases is not stated. Unclear wording.
  - "walk's departure (R-1021)": whether walk's or the checker's behaviour is the intended one. Unclear wording.

## F-173 "The specification's type-inference chapter states the rule that the compiled checker builds"

- **Established:** The specification's inference chapter states the compiled checker's rule: choose the declaration first, then infer its static arguments (P-46, P-48, P-49). A parameter mentioned inside another parameter type is fixed by the argument there. A lone one takes the narrowest type within its bounds that every argument has or converts into (`ZZ64` for a `ZZ32` and an `NN32`); with none, and no numeral to settle it, its bound narrowed by what the expected type requires of the return type. The same holds when nothing fixes it. Never `BottomType`. The compiled path departs: its prelude lacks the `NN32`-to-`ZZ64` coercion, so a `ZZ32` and an `NN32` give `ZZ` (R-442), and no callout names this. The chapter's `revival-inference` callouts give walk's departures, such as `BottomType` for a function expression with no declared return type (R-587).
- **Conditions:** The compiled path departs in more ways than listed ("among others").
- **Consequence:** The chapter is the reference for the rule; the compiled path's `NN32` gap is unrecorded in the specification.
- **Evidence:** `compiler_tests/InferLone*`, `tests/InferLone*Walk.fss`; `compiler_tests/XXXInferPromoteNN32`; `Specification/basic/inference.tex`, "The Static Arguments of a Call"; `compile-ladder/rung-inference-checker/REPORT.md` section 5; `compile-ladder/rung-instance-bound/REPORT.md`.
- **Could not resolve:**
  - "no callout names this": whether a worker should add one. Unclear wording.
  - A callout opening "The compiled type checker instantiates a type parameter" is said to give walk's departures: read as giving both paths' departures. Unclear wording, minor.

## F-271 "The type group's POPL 2019 paper gives P-48's instance rule"

- **Established:** The POPL 2019 paper gives P-48's rule: a type parameter that the arguments do not fix takes the intersection of its upper bounds. Its soundness proof does not cover the library's F-bounded big operators (its calculus allows no method type parameter in an upper bound), and it leaves out top-level functions and functional methods, among other limits. The paper is later than the specification and the team's restart (F-166).
- **Conditions:** Within the paper's calculus only.
- **Consequence:** P-48 has no soundness proof for F-bounded big operators, top-level functions or functional methods.
- **Evidence:** `research/extracts/ParkPOPL2019-extract.md`, sections 1, 6, 8; `reviews/decisions-review/popl-recheck.md`.
- **Could not resolve:**
  - "the team's restart (F-166)": I do not know what restart this is. Needs F-166. Unclear wording.

## F-273 "The specification gives the run-time instance of a generic declaration that dispatch reaches, and that the static call did not select, by the POPL 2019 paper's rule"

- **Established:** For a generic declaration that run-time dispatch reaches but the static call did not select, the specification gives its instance by the POPL rule (P-48); the selected one runs at the instance inferred for the call (F-173). Where an argument's value fixes a parameter (`Tag[\X\]` fixes `X`), the rule and both paths agree. Where the parameter is a whole parameter type, the run-time type only bounds it from below, and the rule gives the declared bound narrowed by the call's static return requirement. The callout says both paths take the run-time type there instead: walk always will (P-48); the compiled path does too (R-538). The compiled path does not run the paragraph's second example, a generic declaration beside a plain one reached through an argument of static type `Any` (R-496).
- **Conditions:** Run-time dispatch to an unselected generic declaration.
- **Consequence:** Both paths depart from the specification's rule there; programs should not depend on that instance.
- **Evidence:** `compiler_tests/XXXGenericInstanceUnfixed`; `Specification/basic/overloading.tex`, "Overloading Resolution", its `revival-dispatch` callout; `compile-ladder/rung-spec-overloading/decision-record.md` sections 5, 6.
- **Could not resolve:**
  - Whether the compiled path's use of the run-time type is a defect to fix (a ledger row with an expected-failure test suggests so) or an accepted departure like walk's. Unclear wording.

## F-144 "Under walk, the identity-less reductions, those that extend `AssociativeReduction`, run at their element type"

- **Established:** Under walk, reductions with no identity (extending `AssociativeReduction`) are instantiated at their element type. Walk refuses at load one that declares `simpleJoin` at `Any`, except one with static parameters, which escapes the check (R-665) and fails at its first join. With no static argument, `BIG MINMAX`, `BIG MIN_MIN`, `BIG MIN_MAX`, `BIG MAX_MIN` and `BIG MAX_MAX` run. A plain-bounded monoid operator with no static argument follows F-228, so `List`'s `BIG CONCAT` runs, also over a list of list comprehensions.
- **Conditions:** Walk. `BIG SQCUP` and `BIG SQCAP` ran once each, ungated; `PrefixSet`'s `BIG UNION` and `PureList`'s `BIG CONCAT` were not measured.
- **Consequence:** Declare `simpleJoin` at the element type; do not count on the unmeasured operators.
- **Evidence:** `tests/UnwrittenBigMinMaxWalk`, `UnwrittenTupleMinMaxWalk`, `UnwrittenBigOperatorsWalk`, `UnwrittenComprehensionElementsWalk`, `ReductionSimpleJoinAtAnyWalk`; `compile-ladder/rung-reduction-types/REPORT.md` sections 1, 8; `compile-ladder/rung-walk-elements/REPORT.md` section 7.
- **Could not resolve:**
  - "stops at its first join": read as a run-time failure at its first `simpleJoin`. Unclear wording, minor.

## (no number) "The library's identity-less reductions ... lift to `Maybe[\R\]`"

- **Established:** The library's identity-less reductions (`AssociativeReduction[\R\]`) lift to `Maybe[\R\]`; their `simpleJoin` and every `lift` take `R`. A static argument naming the lifted type is written `Maybe[\R\]`, as in `generate[\Maybe[\R\]\](...)`. Written as `AnyMaybe`, the non-generic trait that `Maybe` extends, the program stops under walk.
- **Conditions:** Walk, for the stop.
- **Consequence:** Write `Maybe[\R\]`, never `AnyMaybe`, at such a static argument.
- **Evidence:** Read in `Library/FortressLibrary.fss`; `tests/UnwrittenBigMinMaxWalk`, `UnwrittenBigOperatorsWalk`; `compile-ladder/rung-reduction-types/REPORT.md` sections 1, 8.
- **Could not resolve:**
  - The entry has no number, so it cannot be cited as `records.md` requires.
  - "A static argument that names the lifted type ... is `Maybe[\R\]`" reads as a tautology. Read as "is written `Maybe[\R\]`, not `AnyMaybe`". Unclear wording.
  - "the program stops": which program. Read as any program that runs such a reduction. Unclear wording.
