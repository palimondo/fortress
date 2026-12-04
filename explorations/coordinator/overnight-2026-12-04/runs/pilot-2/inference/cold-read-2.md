<!-- Cold read 2 of the inference slice (clean.txt): each entry restated from the entry alone, with CLAUDE.md and the fortress-repo skill (core and allowed references) as the only context. -->

# Cold read 2: the inference entries

Read: `clean.txt` (26 entries: 25 numbered facts, one entry without a number). Context used: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, and in `references/` only `library.md`, `records.md`, `compiler.md`, `interpreter.md`, `tests-writing.md` and `gate.md` (term lookups). Nothing else was read. All 26 entries are facts; none is a position.

## Across the entries

These obstacles recur, so each entry below names them only briefly.

1. **Cited decisions are not restated.** Most entries say "It builds P-48", "under P-49", "follows P-78", without saying what the decision is. Some can be pieced together from other entries (P-74 is promotion of a `ZZ32` to wider types, a `ZZ64` into `RR64` only written out; P-48 is "an unfixed type parameter takes its bound"). Others cannot: P-46, P-50, P-59, P-76, P-124, P-173. For P-151, two entries cite it for two different things: in F-242 it keeps the fusion, and in F-243 it moves `addLeft` and `addRight` into `List`. One decision on both subjects, or a wrong number? Unclear wording, or a missing cross-reference.
2. **"the distance" as a noun** (F-85 "on the distance", F-242 "no site of the distance", F-285 "the distance holds no site"). The skill defines only the *distance stage* (`compiler.md`): the gate stage that runs the checker over fourteen components and prints an error table. I read "on the distance" as "among the errors that the distance stage reports". Unclear wording, resolvable by guess.
3. **"rung", "skeptic", "coordinator"** (F-85, F-141, F-143, F-228, F-221, F-365). The skill uses "rung" only in folder names (`compile-ladder/rung-*`) and in "When a rung needs it" (`library.md`). It never defines "rung", "the rung's skeptic" or "the coordinator", and it names only the curator as a decision-maker. So when an entry says "the coordinator's choice" (F-228), "a worker's choice" (F-78, F-141) or "the generator-slips rung's choice" (F-85), I cannot tell whether a worker must keep that rule like a curator decision, or may change it. Unclear status, not a language concept.
4. **"join" has two meanings.** It means the least common supertype in F-228, F-137, F-141, F-114 and F-143, and the skill defines it that way. In F-144, "it stops at its first join" plainly means the reduction's combining step (`simpleJoin`). Unclear wording.
5. **"lone type parameter"** (F-137, F-141, `InferLone*` in F-173). It is not defined where it is first used. F-73 and F-173 describe the idea: a type parameter that is the whole declared type of one or more parameters, and that nothing else fixes. Project jargon, resolvable.
6. **"plain-bounded" against "bound names its parameter"** (F-221, F-228, F-285, F-364, F-144). Not in the skill, but the contrast between the two is clear: an F-bounded big operator such as `SUM`, against `BIG AND`, `BIG OR` and `BIG ||`. Resolved.
7. **Conflict with the skill (F-367).** `references/interpreter.md`, "How walk evaluates a program", says that under walk "an immutable top-level variable of arrow type, an object's field of arrow type and a declared arrow return type keep the generic value" (R-1019, R-1176, R-1036). F-367 says that "a top-level variable of arrow type, mutable or not" receives the instance. One of the two is out of date. F-367 also says nothing about fields or return types.

---

## F-28: Walk instantiates a generic declaration declared to return `Any`

- **Established:** Under walk, a generic function whose declared return type is `Any` can be called. `MakeInferenceSpecific` is the walk visitor that processes the declared return type when walk infers static arguments, and it now handles `Any` as it handles a trait type. Any type form that the visitor has no case for still stops walk with the internal error "Missing visitor for". Of the forms without a case, only the dimension and unit types (`TaggedDimType`, `TaggedUnitType`) can be written as a return type.
- **Conditions:** Walk only. The dimension and unit gap does not matter today: walk cannot evaluate a dimension type at all, because dimensions are not built (R-26; the skill lists them as specified but not built).
- **Consequence:** A generic declaration may return `Any` under walk. A "Missing visitor for" error from a return type means a dimension or unit type, which is blocked by R-26 anyway. Any other form reaching that error would be a new gap.
- **Evidence:** `tests/GenericReturningAny.fss`. The list of missing cases was read in the code, at no stated file (presumably the visitor's). Detail: `compile-ladder/rung-walk-dispatch/REPORT.md` section 3.
- **Could not resolve:** "the missing cases read in the code": the sentence lacks a verb ("were read"?), and it names no file. Unclear wording, minor. The entry implies, without saying, that `Any` used to be one of the missing cases.

## F-51: Under walk, the array-scalar and matrix-scalar operators take a `ZZ32` scalar with `RR64` elements

- **Established:** Under walk, a library operator that combines an array or matrix of `RR64` elements with a scalar accepts a `ZZ32` scalar and converts it to `RR64`. This covers `+` and `-` with the scalar on either side, `MIN` and `MAX`, the juxtaposition of a matrix and a scalar on either side, and a matrix's `DOT` with a scalar. The conversion works because the container fixes the element type variable `T` at `RR64`, and the scalar's parameter, typed `T`, then converts the narrower argument (F-137's rule).
- **Conditions:** Walk only; the entry says nothing about the compiled path. Elements must be `RR64` and the scalar `ZZ32`.
- **Consequence:** Under walk, a model line may write `2 m` or `a + 1` with a `ZZ32` scalar against `RR64` containers, without converting the scalar by hand.
- **Evidence:** `tests/InferCoercionRungK.fss`. Detail: `reviews/numeric-hierarchy-integration-review/row388-container-probe.md`.
- **Could not resolve:**
  - Which operators hold for arrays and which only for matrices? I read `+`, `-`, `MIN` and `MAX` as holding for both, and juxtaposition and `DOT` for matrices only. Is a plain array's juxtaposition with a scalar unsupported, or just not covered? Unclear wording.
  - For `MIN`, `MAX` and `DOT`, which side may the scalar be on? Only `+`, `-` and juxtaposition say "either side". Unclear wording.
  - "the probe that first showed the refusal": no earlier sentence mentions a refusal. It seems to mean an older refusal by walk, now fixed. History leaking into a present-tense entry. Unclear wording.

## F-73: The compiled checker infers a generic call's static arguments with coercion

- **Established:** Take a type parameter that is the whole type of each parameter it appears in (`T` in `pick[\T\](x: T, y: T)`). The checker gives it the narrowest type that every matching argument converts into and that its bound allows. It looks for that type among the arguments' static types, their coercion targets and its bound. The bound is a candidate only if it is a trait type other than `Object` or `Any`. When another argument fixes `T` through a type such as `Box[\T\]`, a narrower argument converts at a `T` parameter: `scale(b, 3)` with `b: Box[\RR64\]` takes `T = RR64` and converts `3`. The call's expected type also takes part (F-78). A parameter that only numerals fix, with no expected type, takes the narrowest default type that holds all of them (F-342). In overload resolution, a declaration that needs a coercion ranks below one that needs none. A tie among declarations that all need coercion is refused, "Ambiguous coercion", with two kinds of exception. In three narrow cases the checker keeps the first candidate of its sort. And when the tied declarations differ only at positions where the call passes a numeral, the numeral is read as `ZZ32`, or as `ZZ64` or `ZZ` when its value does not fit, and that settles the tie (P-173's rule).
- **Conditions:** Compiled checker. Walk also infers with coercion, but from run-time types (F-137). Limits: in the coercion attempt, a call with an untyped function argument is refused (R-507), and so is a call with more than 64 combinations of candidate types (R-506).
- **Consequence:** A worker can rely on mixed-width numeric arguments to a generic function being widened to the narrowest common type on the compiled path. A worker must expect "Ambiguous coercion" for coerced ties, except in the numeral case. To avoid the R-507 and R-506 refusals, give a function argument a type, and keep the candidate combinations small.
- **Evidence:** the numeral tie, `compiler_tests/InferNumeralTie`; the ambiguity exceptions, `compiler_tests/XXXInferAmbiguousCoercion` and `XXXInferSigmaTie`; the main rule (I think), `NatLitArgChecker`, `CoercionGenericFnCompiledRungC` and `InferCoercionShapes`. The entry names no source file for the rule. Detail: `compile-ladder/rung-inference-checker/REPORT.md` section 3.2.
- **Could not resolve:**
  - "the three narrow cases where the checker keeps the first candidate of its sort": the cases are not named, and "its sort" can be read two ways: the sorted order of candidates, or the candidate's kind. Unclear wording.
  - The XXX tests for those cases are expected failures. Do they mean that keeping the first candidate is a defect against the specification? The entry does not say. Unclear wording.
  - "Refused: a call with an untyped function argument, in the coercion attempt (R-507)": is the whole call refused, or only the coercion attempt, so that another attempt (F-78) can still accept it? F-78 supports the second reading. Two readings; unclear wording.
  - The last "Gated by" list follows the "Refused" sentence. Do those tests gate the refusals or the whole rule? Unclear wording.
  - "the narrowest default that holds them all (F-342)": "default" is not explained here. The numeral-tie sentence suggests `ZZ32`, then `ZZ64`, then `ZZ`. Resolvable by guess.
  - "Sigma" in `XXXInferSigmaTie`: probably `SUM` (Σ). Only a test name.

## F-78: The compiled checker instantiates an unfixed type parameter at the intersection of its upper bounds

- **Established:** On the compiled checker, a type parameter that nothing at a call fixes takes the intersection of its declared upper bounds, never `BottomType`. Without a declared bound its bound is `Any` (on both paths, F-296), so it takes `Any`. Where the call has an expected type, the checker tries four attempts in order:
  1. subtyping without the expected type, kept if its result converts to the expected type;
  2. subtyping with the expected type;
  3. coercion with it;
  4. coercion without it.

  The second attempt lets a call type-check when only the expected type fixes its untyped function argument, which the coercion attempts cannot check (R-507). An argument of intersection type fixes a parameter at the whole intersection, not at one of its parts.
- **Conditions:** Compiled checker. The first and third attempts are decided by P-49; the second and fourth are "a worker's choice" (decision record D4). On the compiled path, every instance at an intersection type dies when its class loads (R-559). So a parameter with two or more bounds, or one instantiated at a bound met with the expected type, type-checks but dies at run time.
- **Consequence:** A program for the compiled path should not leave a parameter with several bounds unfixed, nor rely on the meet with the expected type, until R-559 is fixed. The order of attempts is fixed for 1 and 3; for 2 and 4, see "Could not resolve".
- **Evidence:** `compiler_tests/InferResultOnly*`, `InferContextKeepsFit`, `CoverageReturnInferred` (intersection argument). The order is read in the list `attempts` in `scala_src/typechecker/impls/Functionals.scala`. Detail: `compile-ladder/rung-instance-bound/REPORT.md` sections 1 and 7; `decision-record.md` D4.
- **Could not resolve:**
  - "P-49 decides the first and the third": does P-49 decide that these attempts exist, or where they come in the order? And may a worker reorder or drop the second and fourth? Unclear status (see note 3 under "Across the entries").
  - "this one and the meet of a bound with the expected type among them": "this one" can mean the intersection of upper bounds (the title's instance) or the intersection-type argument of the sentence just before. Also, the entry never says where "the meet of a bound with the expected type" arises (in attempt 2?). Unclear wording.

## F-85: The library's generator, `Condition` and reduction declarations pass the compiled checker through forms the library already uses

- **Established:** In the interpreter's library, the generator, `Condition` and reduction declarations type-check under the compiled checker. This includes `__bigOperator2`'s fused branch: the `typecase` branch that runs a nested big operator through `generate2`. Two forms make this so.
  1. That branch casts its result to its declared result type, `cast[\O0\]`. This is the library's usual device for a `typecase` arm whose type the checker cannot see (F-264; `__builtinFactory1`'s `N[\0\]` arm does the same). Without the cast, the checker types the body as `OR(I0,O0)`.
  2. Each `Condition` method body that calls `cond` writes the call's result type as the static argument, as in `cond[\Maybe[\G\]\]`.

  With both forms, none of these declarations has an error in the distance stage.
- **Conditions:** The interpreter's library, checked by the distance stage. `__bigOperator2` is reached only by direct calls: no desugaring calls it (as `library.md` also says).
- **Consequence:** A worker editing these declarations keeps the `cast[\O0\]` and the written `cond[\...\]` static arguments, or the checker errors return. For a similar arm elsewhere, use the same cast device.
- **Evidence:** the distance stage; `tests/GeneratorDeclarations.fss` and `tests/NestedReductionFusion.fss`, which call `__bigOperator2` directly and run its fused branch. Detail: `compile-ladder/rung-generator-slips/REPORT.md` sections 5 and 8; `compile-ladder/rung-body-arguments/REPORT.md` section 9.
- **Could not resolve:**
  - "the generator, `Condition` and reduction declarations": which declarations? `trait Generator`, `trait Reduction` and their implementations? The set is vague. Unclear wording.
  - "fused branch" and "fusion": not in the skill; guessed as running a nested reduction in one pass. Language or library concept I lack.
  - "an arm whose type the `typecase` cannot show": I read it as "an arm where the checker cannot see that the value has the declared type, although the `typecase` establishes it". Unclear wording.
  - "no site of these declarations is on the distance": see note 2 under "Across the entries".
  - "the generator-slips rung's choice": is this binding on a worker? See note 3.

## F-87: The contexts in which the compiled checker gives a call its expected type

- **Established:** When the checker infers a call's static arguments, it passes down the call's expected type in these contexts, among others:
  - the right-hand side of a typed declaration;
  - a clause of an `if` without `else`, whose expected type is `()`;
  - a block's last expression, which keeps the block's expected type even after local declarations;
  - a `typecase` clause;
  - a juxtaposition;
  - an operator repeated between three or more operands;
  - a `label` body, and each value that an `exit` gives the `label`;
  - another call's argument.

  In a juxtaposition or a repeated operator, the whole expression's expected type goes to the application it becomes. So `f(x)`, which the parser builds as a tight juxtaposition, keeps the expected type. So do method calls and operators. The `SJuxt` case with `fnApp` true in `scala_src/typechecker/impls/Operators.scala` is reached only by desugarings. So editing that case alone does not change how `f(x)` is checked. At another call's argument, the checker retries the enclosing call against each declaration's parameter type (P-51, F-221).
- **Conditions:** Compiled checker. The list is not complete. The specification lists every context: `Specification/basic/inference.tex`, "The Static Arguments of a Call", paragraph "The expected type". The `label` contexts follow P-50.
- **Consequence:** A worker can rely on these contexts to infer a generic call's result-only static arguments. To change how `f(x)` gets its expected type, look beyond the `fnApp`-true case of `SJuxt`.
- **Evidence:** `compiler_tests/InferResultOnly*` (with the type-check-only test `InferResultOnlyLabelBody`), `Infer*Context`, `InferCoercionShapes`. Detail: `compile-ladder/rung-checker-contexts/REPORT.md` section 1; for `f(x)`, `reviews/numerics-plan-coordinator/measure-D.md` section 1.
- **Could not resolve:** Nothing that blocks. Minor: P-50's content is not given (note 1). The entry implies that the parser builds `f(x)` with `fnApp` false, but does not say so.

## F-221: The compiled checker retries a call that is another call's argument against each enclosing declaration's parameter type

- **Established:** If an enclosing call is not accepted otherwise, the checker types an argument that is itself a call again, using each candidate declaration's parameter type as the argument's expected type. Because of P-49's order, a declaration that accepts the call as written is never passed over for one that only the retry accepts. Two consequences follow.
  - A reduction desugars to `__bigOperator(BIG OP(), ...)`, so its big operator is an argument of `__bigOperator`. If the big operator is plain-bounded, it takes the reduction's expected type through the retry. If its bound names its parameter, it follows F-364 instead.
  - A chain `a OPLUS b OPLUS c` that only the retry makes acceptable to a multifix declaration runs the multifix declaration, not the binary one, as the specification's multifix rule asks.
- **Conditions:** Compiled checker only. Walk gives such an argument no expected type (R-705).
- **Consequence:** On the compiled path, a nested generic call can take its static arguments from the outer call's parameter type, but the two paths can differ for such calls, because of R-705.
- **Evidence:** `compiler_tests/InferCallArgument*`, `InferBigOperatorExpectedType`. Detail: `compile-ladder/rung-argument-context/REPORT.md` sections 1, 5 and 8, and its `SKEPTIC.md` finding 5.
- **Could not resolve:**
  - "A reduction's plain-bounded big operator, an argument of `__bigOperator` once desugared, so takes the reduction's expected type": hard to parse; the reading above is reconstructed. It also seems to conflict with F-285 ("plain-bounded big operators ..., which the checker takes at their bound") and with F-364 (the call as written, "where the big operator typed alone has an instance (a plain bound ...)"). I reconcile them as: the retry, and so the expected type, applies only when the call at the bound is not accepted. The entry does not say this. Unclear wording.
  - "multifix declaration": not in the skill. I take it to be an operator declaration that takes a whole chain of operands at once (`chained-multifix.tex`). Language concept I lack, partly guessable.
  - "It builds P-51 under P-49": P-51's content is given only by F-364 ("a call's argument has no expected type where the call is accepted without one"). Resolvable.

## F-59: `SUM` and `PROD` take their identity from their static argument

- **Established:** `SUM` gets its zero, and `PROD` its one, from the library's `additiveIdentity` and `multiplicativeIdentity` at the reduction's static argument (P-78). These use a "witness `typecase`": a `typecase` over a `() -> T` function, with one clause per number type. A type that no clause names reaches the fallback `else => cast[\T\](0)` (or `(1)`), which casts a numeral to `T`; the fallback exists so that the compiled checker accepts it. So under walk, an empty or filtered `SUM` over an additive group that is not a number type ends in `CastError` (R-436). When the static argument is unwritten, the checker (F-364, F-221) and walk (F-228) infer it. The flat model program has one clause-form sum, `∑[j <- 0#i] matCount(j)` in `matOffset`. It writes no static argument, and it is the body of a top-level function declared `ZZ32`, so both paths sum at `ZZ32`. The team's tests and the library's own sites write the argument (F-285). `SUM e` over a collection, and `x DOT y`, need no static argument (P-78): under walk, `SUM <|1, 2, 3|>` is 6, its list typed `ZZ32` (F-344).
- **Conditions:** The `CastError` holds under walk, for non-number groups when the sum is empty or filtered. The entry does not say what the compiled path does there.
- **Consequence:** For a user-defined additive group, do not rely on an empty or filtered `SUM`. A model line's clause-form `SUM` inside a function whose declared return type is a number type needs no written argument on either path.
- **Evidence:** the witness and the plain-bound case, `compiler_tests/WitnessIdentityRungG` and `InferBigOperatorUnwritten`; an unwritten reduction whose bound names its parameter, `compiler_tests/InferBigOperatorSelfBound`. Detail: `perf-probes/where-clauses/REPORT.md` A.2.3 and A.4.
- **Could not resolve:**
  - "Gated, for the witness and a plain bound": `SUM` is not plain-bounded (F-285), so which reduction does "a plain bound" refer to here? Unclear wording.
  - "filtered `SUM`": I take it to be a sum with a filter clause, where a subrange can be empty and needs the identity. Guessed.
  - "witness `typecase`": defined inline adequately.

## F-60: The number coercions carry a sum's zero and a product's one into each wider type

- **Established:** When a number type converts into a wider one, the narrower type's 0 becomes the wider type's 0, and its 1 the wider type's 1. So the coercions need no special rule for identities. A maximum's identity is its type's least element, and a coercion does not carry that: `ZZ32`'s least value is not `ZZ64`'s. `ZZ` and `QQ` have no least element. The library's generic `BIG MAX` and `BIG MIN` have no identity, so an empty one raises `EmptyReduction`. A reduction makes its identity at its own type (P-78).
- **Conditions:** Both paths. The carrying follows from the arithmetic and was measured once per path; no gated test holds it. The empty `BIG MAX` was measured raising only under walk.
- **Consequence:** A worker need not add identity handling to coercions. Do not expect an empty `BIG MAX` or `BIG MIN` to return a value; it raises.
- **Evidence:** the judgement's probes (no gated test for the carrying); `tests/simpleSum` asserts the empty `BIG MIN`; the empty `BIG MAX` per `reviews/flattening-questions-ways.md`, "Question 1", section 2. Detail: `reviews/max-min-identities-judgement.md` sections 1 and 2.
- **Could not resolve:**
  - "A coercion keeps the arithmetic on both paths": this can mean that a coercion preserves sums and products (a homomorphism), or that arithmetic is unchanged after a coercion. The first fits the argument. Unclear wording.
  - The example `s: ZZ64 = SUM[j <- 0#0] j` may involve no conversion at all. If `s` is a local variable, walk instantiates the `SUM` at `ZZ64` from the declared type (F-228), and the checker writes `ZZ64` from the expected type (F-364), so the zero is made at `ZZ64` directly. Only if `s` is a top-level variable (which F-228 says does not direct walk) is a `ZZ32` zero converted. Two readings; the example may not show what it claims.
  - "the judgement's probes": "the judgement" is named only later, in the Detail. Minor.

## F-228: Under walk, an unwritten clause form takes its instance from a declared type, else from its elements' join

- **Established:** Under walk, a reduction or comprehension that writes no static argument instantiates its big operator at a declared type if there is one, and otherwise at the join of its elements' run-time types. The declared type comes from a local variable's type, or a top-level or local function's declared return type, also when the clause form is the last expression of a block in those places. These do not direct it: a method's return type, a top-level variable, a field, an assignment, a function expression, a branch, a call's argument, and another clause form's body. With no declared type, walk runs the clauses once into `__elemsOf`, which collects the elements in order at their join. Walk then instantiates the operator at that join and reduces over the collected elements, so each body runs once. A declared type or join that does not satisfy the bound falls back to the no-hint instance: a plain-bounded parameter takes its bound, and an F-bounded one stays open (F-143). So a `SUM` over `ZZ32` and `RR64` values, whose join `Number` is outside the bound, runs each `+` at its operands' own types. The same happens with no elements and no declared type. A big operator whose declared result is a trait of its own is read through the `BigReduction`, `Comprehension` or `BigOperator` that the trait extends.
- **Conditions:** Walk only. Open defects:
  - an empty clause form with no declared type takes the bound or stays open (R-716);
  - a comprehension nested in another clause form is built at its own join, which the outer instance can refuse (R-717);
  - a clause form that is a call's argument gets no declared type (R-510, R-705).
- **Consequence:** For a predictable instance under walk, put the clause form where a local variable or function return type declares its type, or write the static argument. Do not count on a method's return type, a field or a top-level variable to direct it. That is also where the paths differ (F-364, R-1008).
- **Evidence:** `tests/UnwrittenListMapComprehensionWalk`, `UnwrittenComprehension*Walk`, `ComprehensionTypedBindingWalk`, `UnwrittenSetBigOperatorsWalk`, `UnwrittenEmptyFloatSumWalk`, `IntMapComprehensionTypedWalk`, `UserBigOperatorResultTraitWalk`. Detail: `compile-ladder/rung-walk-elements/REPORT.md` sections 1, 5 (5.3), 10, decision 6; `compile-ladder/rung-walk-overload-if/REPORT.md` section 1, "R-718".
- **Could not resolve:**
  - "the declared type and the join are the coordinator's choice": "the coordinator" is not defined in the skill, which names only the curator as decision-maker. So is this rule binding on a worker? Unclear status (note 3).
  - The sentence on `body(i: I): L` ("walk runs it only because the big operator is so instantiated, not at `BottomType`") says why, but not what a worker should do with it. I read it as a warning that an instance at `BottomType` would break `__bigOperator`'s local function. Unclear purpose.
  - "is read through the `BigReduction` ... that the trait extends": I read this as walk finding the instance through the library supertrait. Partly clear.
  - "a branch": an `if` or `case` arm, I assume.

## F-242: `SUM`'s fusion with `MAX` and `MIN` runs through `SumReduction`'s two `distribute` overloads

- **Established:** Fusion computes the maximum or minimum of sums in one pass. It goes through the pairs `MaxSumReductionPair` and `MinSumReductionPair`, which `Generator2` uses, and through two `distribute` overloads on `SumReduction`. Beside these, `SumReduction` inherits `ActualReduction`'s generic `distribute`. The checker reports no error for these in the distance stage:
  - a `where` condition on each of the two overloads clears four errors of unmet bounds;
  - the two overloads return a pair over `Maybe[\T\]`, and the generic `distribute` returns `PossibleReductionPair[\K\]` over its own `K`, so the overloads pass the Return Type Rule (F-75), which clears two return-type errors.

  The team's commented-out version, returning `PossibleReductionPair[\R\]`, would only move those two errors to the generic. Under walk, the generic `distribute`, which replaced the library's catch-all `distribute(r: Any)`, keeps every fused result the same: `GeneratorDeclarations` and microGPT's two quick checks keep their answers, and `MAX` and `MIN` over `SUM`, and `SUM` over `PROD`, still fuse. The team's spelling `r.distribute[\L1\](q)`, left commented out in `Library/Generator2.fss`, would stop every fused pair under walk (R-744). The fusion stays (P-151).
- **Conditions:** The library's `Generator2` fusion, on both the checker (distance stage) and walk.
- **Consequence:** Do not uncomment the team's `r.distribute[\L1\](q)` or its `PossibleReductionPair[\R\]` return type. Keep the `where` conditions and the generic `distribute`. Do not remove the fusion.
- **Evidence:** the distance stage; `tests/GeneratorDeclarations.fss`, which runs the fusion pairs under walk. Detail: `perf-probes/where-clauses/REPORT.md` A.1 and A.2.1; `perf-probes/generic-distribute/REPORT.md` sections 3, 4 and 5.
- **Could not resolve:**
  - What `distribute` does, and what a reduction "pair" is: not in the skill. I can follow the entry's type argument without knowing them. Library concept I lack.
  - "They hold no site of the distance": "they" can mean the fusion pairs or the two overloads, and "site of the distance" is note 2. Unclear wording.
  - "SUM over PROD" fusing is outside the title (SUM with MAX and MIN), and no pair is named for it. Minor.
  - "The fusion stays (P-151)": P-151 is also cited by F-243 for a different subject (note 1).

## F-243: `AnyList`'s `addLeft` and `addRight` stay in `AnyList`

- **Established:** `addLeft` and `addRight` are still declared and defined in `AnyList`, not `List`. They are written in terms of `AnyList`'s active `comprises { List[\E\] } where [\E\]` clause (their types use `E`, I assume). P-151 says to move them into `List`. Because the tree has not done so, the placement is contested (R-799).
- **Conditions:** `Library/List.fsi` and `Library/List.fss`.
- **Consequence:** Unclear. The skill says to carry out the curator's decisions as stated, which would mean moving the methods. The entry calls the placement "contested", which suggests the decision itself is in question and a worker should not move them yet.
- **Evidence:** reading `Library/List.fsi` and `Library/List.fss`; no test or command is given.
- **Could not resolve:**
  - "respelled under its live ... clause": "respelled" how, and does "live" mean uncommented or something else? `compiler.md` and `interpreter.md` mention members whose type names `E` in `AnyList`, which supports the reading above. Unclear wording.
  - "so the placement is contested": two readings. Either P-151 is disputed (contested in the ledger's sense), or P-151 is simply not yet carried out. They lead to opposite actions. Unclear wording.
  - P-151 is cited for a different subject in F-242 (note 1).

## F-285: The library writes the static argument of every F-bounded clause form and every list comprehension

- **Established:** In the fourteen components that the distance stage checks, the interpreter's library writes the static argument of every clause form whose big operator's bound names its parameter, and of every list comprehension (following P-78). The clause forms it leaves unwritten are of plain-bounded big operators (`BIG ||`, `BIG AND`, `BIG OR`), which the checker takes at their bound, or of `BIG LEXICO`, which has no static parameter. So the distance stage reports no error from an unwritten argument. The checker could infer such an argument itself (F-364), but the library's sites stay written. Under walk, because the comprehension's argument is written, `List`'s strided subscript returns a `List[\E\]`, and `PureList`'s strided subscript, which also writes it, returns a `List[\E\]` too.
- **Conditions:** The fourteen components. Compiled under the one library, a pure list's range subscript, strided or not, is refused (R-1159).
- **Consequence:** In the library, write the static argument at these sites (as `library.md` also says). Do not remove the written arguments, even though the checker could infer them.
- **Evidence:** the distance stage (`explorations/coordinator/tools/distance/run.sh`, typecheck kind 0); `tests/WrittenReductionArgumentsWalk`, `tests/NestedReductionFusion`, `tests/PureListStridedSubscriptWalk`, `tests/PureListStridedSubscriptObjectsWalk`. Detail: `compile-ladder/rung-body-arguments/REPORT.md` sections 3, 5, 7 and 9.
- **Could not resolve:**
  - "its typecheck kind 0": "kind" here is not a Fortress kind; it seems to be a mode of the distance script. Not in the skill. Unclear wording.
  - "the distance holds no site of an unwritten argument": note 2.

## F-344: Under walk, the four string objects are read at `String` when walk infers a static argument

- **Established:** When walk infers a static argument from a value of `FlatString`, `CatString`, `EmptyString` or `SubString`, it uses the trait `String`, also inside tuple types. So `Cell("s")` is a `Cell[\String\]`. Walk's printed type text also shows `String`, but `ilk` still reports the object's own name, such as `FlatString`. Walk recognises the four by the component that declares them (`interpreter/evaluator/types/LanguageTypes.java`), at three places in `EvaluatorBase` and in `FTraitOrObject.toString`. Numbers need no such rule, because `ZZ32`, `ZZ64`, `ZZ`, `NN64` and `RR64` are objects of their own names (F-379). So `Cell(3)` is a `Cell[\ZZ32\]`, and `<|1, 2, 3|>` an `ArrayList[\ZZ32\]`.
- **Conditions:** Walk only; at static-argument inference and type printing, not at `ilk`.
- **Consequence:** Under walk, a generic container of a string literal is typed `String`, not the hidden object type. A test that inspects `ilk` will still see `FlatString`.
- **Evidence:** `tests/LanguageTypeInstancesWalk`. Detail: `compile-ladder/rung-walk-language-types/REPORT.md`, "What changed and why".
- **Could not resolve:**
  - "ilk": not in the skill. I take it to be the operation that gives a value's run-time type. Language concept I lack.
  - "`EvaluatorBase`'s three reads": which three? Only matters to an implementer. Unclear wording, minor.

## F-364: The compiled checker instantiates an unwritten reduction by its expected type, else by its body's type

- **Established:** For `__bigOperator(BIG OP(), clauses)` with no static argument written, `reductionApplication` (`scala_src/typechecker/impls/Functionals.scala`) works in steps.
  1. It checks the call as written. This works when the big operator, typed alone, has an instance: it has a plain bound, or no static parameter.
  2. If that is not accepted, or its type does not convert to the expected type, it writes the static argument as the expected type.
  3. If that fails, it writes the static argument as the body's type.

  Each written form is tried only if that type satisfies the bound of the big operator's single static parameter. The checker takes the first form that is accepted and converts, and converts the elements to that instance. A reduction that is accepted as written is unchanged. A call's argument has no expected type when the call is accepted without one (P-51), so a reduction there runs at its body's type. So `SUM`, `PROD`, `BIG MIN` and `BIG MAX` need no written static argument for the checker.
- **Conditions:** Compiled checker. Limits:
  - a big operator with two or more static parameters is refused (R-1007);
  - where the bound names its parameter, a type error in the body is reported as the big operator's refusal (R-1015; `compiler.md` gives the message);
  - the two paths give different instances at a method's return type, a field, a top-level variable and an assignment (R-1008).
- **Consequence:** A program for both paths writes the static argument at a method return type, a field, a top-level variable or an assignment. To see a body's real type error, write the argument. The library keeps its written arguments (F-285), and the flat program's one sum does not need one (F-59).
- **Evidence:** `compiler_tests/InferBigOperatorSelfBound`; `InferBigOperatorExpectedType` and `InferBigOperatorUnwritten` still pass. Observed once: in copies with the argument removed, the library's two `BIG MIN` sites, its list comprehension and the flat program's sum gave no error. Detail: `compile-ladder/rung-static-argument-inferred/REPORT.md`, "Step 1, R-731: the reduction", "5. Old against new" and "7. The stages and the checker's time".
- **Could not resolve:** "where the type meets the bounds": other entries use "meet" as the lattice operation (F-78, F-141). Here it must mean "satisfies". Unclear wording, minor. Otherwise clear.

## F-365: The compiled checker instantiates a reference to a generic function by the receiving arrow type, and refuses one it leaves open

- **Established:** A reference to a function with one declaration that has static parameters, written without static arguments where an arrow type is expected, takes the static arguments that make its instance a subtype of that arrow type (`instantiatedReference`, `Functionals.scala`). As a call's argument, it is typed again in the retry against each candidate's parameter type (`retypable`). A static parameter that the arrow type's domain does not fix is refused, with the quoted message: for example, one that only the return type mentions. An arrow type that carries its own static parameters is a subtype of no arrow type and coerces to nothing (`TypeAnalyzer.scala`, `CoercionOracle.scala`). A variable bound to such a reference without a declared type keeps the static parameters: where it is applied, the call is refused with a message; where it is never applied, the checker stops (R-1010). A function's own static parameter counts as unbound even when the kind environment holds the same name for another declaration's parameter (`carriesOwnStaticParams`). The memo of normalized arrow types includes static parameters in its key, so a generic function's type and an instance written alike are not confused (`normalizeArrowTypeMemo`).
- **Conditions:** Compiled checker. Limits:
  - Refused: a reference to a name with several declarations of which one is generic (R-1009).
  - Accepted, then dead at run time: a reference whose expected type is not an arrow type, such as a parameter of type `Any` (R-1012); and a functional method of a generic trait passed as a value inside the trait (R-1013).
  - Untested: the tests pass a sized generic function to a callee that is not generic. No test compiles the model's row lift, `rows(rmsn, x)`, where the callee is generic and its other argument fixes the sizes.
- **Consequence:** On the compiled path, pass a generic function only where an arrow type that fixes all its static parameters receives it. Do not pass one at `Any`, or bind one to an untyped variable. Whether the model's row lift compiles is not established.
- **Evidence:** `compiler_tests/GenericFunctionAsValueCompiled`, `GenericFunctionAsValueSameNameCompiled`, `XXXGenericFunctionAsValueOpenCompiled`, `XXXGenericFunctionAsValueUntypedCompiled`; for the memo, `compile-ladder/rung-static-argument-inferred/SKEPTIC.md`. Detail: `compile-ladder/rung-static-argument-inferred/REPORT.md`, "Step 2, R-758: the reference to a generic function" and "5. Old against new".
- **Could not resolve:**
  - "the call is refused with a message (`XXXGenericFunctionAsValueUntypedCompiled`)": the test is an XXX test, which asserts the specification's answer and fails today. So is the refusal a defect, with the specification wanting the call accepted? The entry does not say. The same question applies to `XXXGenericFunctionAsValueOpenCompiled` against the "refuses one the arrow type leaves open" in the title. Two readings.
  - "the checker stops (R-1010)": a crash or a refusal? Unclear wording.
  - "kind environment": the checker's table of static parameter names in scope, I assume. Not in the skill. Compiler-internals term.
  - "row lift": a model-program idiom, not defined in the skill; F-367 gives enough to guess it. Minor.

## F-114: `ant testSpecData` runs 130 of the specification's 135 examples under walk, and all pass

- **Established:** As a gate step, `ant testSpecData` (`SpecDataJUTest`) runs the specification's extracted examples from `SpecData/examples/basic`, `preliminaries` and `advanced` under walk: 130 examples, all passing. The five in `library/` are not run. `testFast` does not include this target. Five of the 130 write no static argument on a generic big operator whose bound names its parameter. Each is a nonempty clause form over `ZZ32` elements, so walk instantiates it at the elements' join (F-228). This was read in the source; no run traced the instances.
- **Conditions:** Walk; the gate (P-124). The instance claim for the five examples is inferred, not measured.
- **Consequence:** A change that breaks a specification example shows in the gate's `testSpecData` step, not in `testFast`. The five unwritten examples depend on F-228's join rule.
- **Evidence:** the last landed gate's `summary.txt` (count and time); reading the five examples' source.
- **Could not resolve:** "so walk instantiates it at the elements' join" assumes that none of the five has a declared type, which would come first under F-228. The entry does not say. Minor. P-124's content is not given (note 1). Otherwise clear.

## F-137: Under walk, a generic call's static arguments are inferred with coercion

- **Established:** Under walk, static-argument inference uses P-74's promotion, also for the declaration that an overloaded call picks (P-46). A lone type parameter takes the narrowest type that admits every argument, chosen among the arguments' run-time types, their coercion targets and its bounds. Examples:
  - `ZZ32` with `ZZ64` gives `ZZ64`;
  - `ZZ64` with `RR64` gives the declared bound, because `ZZ64` converts into `RR64` only explicitly (P-74).

  With no narrowest candidate, it takes its bound or the join (F-141). As in the checker (F-73), when another argument fixes `T` through `Box[\T\]`, a narrower argument converts at a `T` parameter. Because walk promotes from run-time types, the paths can instantiate differently when a static type is wider than its value. This is a deliberate departure under P-59 (R-509).
- **Conditions:** Walk. Not reached:
  - a static argument that only the result mentions, at a typed binding (R-510);
  - a varargs parameter (R-511) or tuple parameter (R-1211) over mixed widths;
  - by reasoning, not measured: a numeral that fits `ZZ32`, passed alone, for a parameter whose bound `ZZ32` neither extends nor coerces into, since walk reads such a numeral as `ZZ32` (P-76).
- **Consequence:** Under walk, mixed-width numeric arguments widen to the narrowest common type. `ZZ64` with `RR64` does not give `RR64`. The paths can differ where a value is statically wider than it is at run time.
- **Evidence:** `tests/InferCoercionRungK.fss`. Detail: `compile-ladder/rung-inference-walk/REPORT.md` sections 2 and 9.
- **Could not resolve:**
  - "lone type parameter": note 5.
  - "by inference and not measured": in an entry about type inference, "by inference" can mean "by walk's type inference" or "by reasoning". The second fits "not measured". Two readings; unclear wording.
  - "over mixed widths": does it qualify both varargs and tuple parameters, or only the tuple? Minor.

## F-141: Under walk, an unfixed type parameter takes its declared bound

- **Established:** Under walk, a type parameter that nothing at a call fixes takes its declared bound (P-48). A lone parameter with no narrowest candidate (F-137) takes its bound when every argument is below the bound, and the arguments' join when some argument is not. A parameter that the declared parameter types mention only in function domains, an odd number of arrows deep and never inside a static argument (as `T` in `g: T -> ZZ32`), is bounded by the arguments only from above. Where nothing bounds it from below, it takes the meet of its declared bound and those upper bounds. A parameter whose bound mentions itself stays open (F-143). Clause forms follow F-228. Two rules are defaults of a decision record, "workers' choices":
  - D3: a parameter that only another fixed parameter's bound mentions takes that parameter's instance. `ap[\T, A extends T\](a: A)` gives `T` the type of `a` (deliberate; R-592).
  - D5: a lone parameter whose bound mentions another static parameter has the arguments' supertypes among its candidates, so it takes their narrowest common supertype, never its bound.
- **Conditions:** Walk. Open defects, each with an expected failure:
  - two bounds that walk cannot meet (R-591);
  - a bound only from above that mentions another static parameter keeps `BottomType` (R-612);
  - two upper bounds from two function arguments that walk cannot meet (R-616);
  - a parameter fixed only by the result of a function expression without a declared return type takes `BottomType` (R-587);
  - a generic declaration passed over at dispatch when the arguments have several minimal common supertypes (R-589).
- **Consequence:** Under walk, an unfixed parameter gets its bound, or the join when an argument exceeds the bound. That means walk can instantiate outside the declared bound. Avoid the five defect forms in programs.
- **Evidence:** `tests/Infer*Walk.fss`. Detail: `compile-ladder/rung-walk-instance/REPORT.md` section 2 and its `decision-record.md` section 2; `compile-ladder/rung-walk-meet/REPORT.md` section 1.
- **Could not resolve:**
  - "workers' choices, defaults of the walk-instance rung's decision record": may a worker change D3 and D5, and how do they stand against P-48? Unclear status (note 3).
  - "the arguments' join where some argument is not [below the bound]": the text is clear, but I could not confirm that walk is meant to instantiate above the bound. It reads like a deliberate rule, but nothing says so. Minor.

## F-143: Under walk, a self-bounded type parameter that nothing fixes is left open, printed `OPEN`

- **Established:** Under walk, a type parameter whose bound mentions itself and that nothing at a call fixes stays open, printed `OPEN`: for example, `T` in `mk[\T extends Cmp[\T\]\]()` called as `mk()`. The open type is below every type, and every value matches it. A clause form reaches it only when neither a declared type nor the elements' join fixes it (F-228). When overloads are compared, a tuple, arrow or generic type that contains the open type admits no more than it would with `BottomType` there (R-663, contested). In one probe, not gated, a method declared over `T` in an object whose `T` stayed open was the most specific, and so was chosen for every argument. A list comprehension written at such an open parameter, and `List`'s range subscript at a stride other than 1 on a list of that open element type, end in `CastError` (R-825, contested).
- **Conditions:** Walk; only for self-bounded (F-bounded) parameters that nothing fixes.
- **Consequence:** Under walk, an open parameter makes dispatch and comprehensions behave oddly. Fix the parameter (write it, or give a declared type) where it matters. Two of the behaviours are contested in the ledger, and one is only probed.
- **Evidence:** `tests/InferUnfixedFBoundedWalk.fss`, `OpenTupleDispatchWalk.fss`, `OpenParameterListComprehensionWalk.fss`. Detail: `compile-ladder/rung-walk-open-param/REPORT.md` sections 1 and 11; its `SKEPTIC.md` section 3, finding 3; `compile-ladder/rung-body-arguments/SKEPTIC.md` section 3.
- **Could not resolve:** "the rung's skeptic": a project role, not defined in the skill (note 3). It does not block understanding. Otherwise clear.

## F-367: Under walk, a generic function is a value, received at the arrow type of its parameter or variable

- **Established:** Under walk, a function with static parameters has a value type of its own (`FTypeGenericArrow`), below `Any` and below each arrow type it can be received at. These places receive the instance that a direct call with arguments of the arrow's domain types would run (`Fcn.java`, `received`; `EvaluatorBase.java`, `instanceReceivedAt`):
  - a parameter of a function or a constructor;
  - a local variable declared with an arrow type;
  - a top-level variable of arrow type, mutable or not;
  - a variable of arrow type at an assignment.

  A generic callee's static parameters are fixed by its other arguments first, so the row lift `rows(rmsn, x)` runs with a sized `rmsn`. The value stays generic, and each application infers its own static arguments, in these places: where the arrow type leaves a static parameter open; at `Any`; at a type parameter; at an untyped place. An overloaded name keeps its whole overload set as a value, generic overloads included. So `pick(twice)` runs the `pick` declared over an arrow type, not `pick(x: Any)` (`OverloadedFunction.type()`); no test pins this choice.
- **Conditions:** Walk. The checker refuses the forms that stay generic (walk's departure, R-1021), except at `Any`, where it accepts them and the compiled run dies (R-1012; F-365). Where another argument fixes the callee's type parameter as its whole type, walk fixes it at that value's run-time object type and refuses the function (R-1018). A size fixed inside the other argument's type, as in the row lift, is not affected. A function with its own static parameters declared inside a block does not run under walk, called or passed (R-1020).
- **Consequence:** The model's row lift works under walk. For both paths, pass a generic function only where an arrow type fixes every static parameter. Declare generic functions at the top level. Write the static argument where another argument fixes the type parameter as a whole type (the skill's `appT(half[\3\], v)`).
- **Evidence:** `tests/GenericFunctionAsValueWalk.fss`, `GenericFunctionRowLiftWalk.fss`, `GenericFunctionAssignedWalk.fss`, `GenericFunctionTopLevelVariableWalk.fss`. Detail: `compile-ladder/rung-generic-function-value/REPORT.md`, "The rule as built" and "Runs to report, not tests".
- **Could not resolve:**
  - **Conflict with the skill** (note 7): `references/interpreter.md` says an immutable top-level variable, an object's field and a declared arrow return type keep the generic value under walk (R-1019, R-1176, R-1036). F-367 says a top-level variable, "mutable or not", receives the instance. I cannot tell which is current. The test `GenericFunctionTopLevelVariableWalk.fss` suggests that F-367 is the newer. F-367 is silent on fields and return types, so I cannot tell whether "a parameter of a constructor" (that is, an object's value parameter, which is a field) contradicts the skill too.
  - "row lift" and "sized `rmsn`": model-program idioms, not defined; guessable. Minor.

## F-173: The specification's type-inference chapter states the rule the checker builds

- **Established:** `Specification/basic/inference.tex` states the rule: choose the declaration first, then infer its static arguments (P-46, P-48, P-49).
  - A type parameter that a parameter's type mentions inside another type (`List[\T\]`) is fixed by the argument there.
  - One that is the whole declared type of one or more parameters, and that nothing else fixes, takes the narrowest type within its bounds that every such argument has or converts into: `ZZ64` for a `ZZ32` and an `NN32`.
  - Where there is no such type and no numeral settles the tie, it takes its bound, narrowed by what the expected type requires of the return type (P-48). So does a parameter that neither an argument nor the expected type fixes.
  - Inference never gives `BottomType`.

  The compiled path departs from the chapter, among other ways, here: the compiler's prelude lacks the coercion of `NN32` into `ZZ64`, so a `ZZ32` and an `NN32` instantiate at `ZZ`, not `ZZ64`. No callout names this departure (R-442). The chapter's `revival-inference` callouts beginning "The interpreter has no static types" and "The compiled type checker instantiates a type parameter" give walk's departures, such as the `BottomType` return type of a function expression without one (R-587).
- **Conditions:** The specification's rule; the departures are partial ("among others").
- **Consequence:** A worker can cite the chapter as the source of the checker's rule. On the compiled path, expect `ZZ` for `ZZ32` with `NN32` until R-442 is fixed.
- **Evidence:** plain tests on both paths for a lone parameter at its bound: `compiler_tests/InferLone*`, `tests/InferLone*Walk.fss`; the `NN32` departure observed by `compiler_tests/XXXInferPromoteNN32` (`compile-ladder/rung-inference-checker/REPORT.md` section 5). Detail: the chapter's section "The Static Arguments of a Call"; `compile-ladder/rung-instance-bound/REPORT.md`.
- **Could not resolve:** "Its prelude lacks the coercion": the compiler's prelude, so does this end at the switch-over to the one library? Not said; `compiler.md` points that way (R-442 "until the switch-over"). Minor. Otherwise clear.

## F-271: The POPL 2019 paper gives P-48's instance rule

- **Established:** The type group's POPL 2019 paper gives the rule that a type parameter which the arguments do not fix takes the intersection of its upper bounds (P-48's rule). Its soundness proof does not cover the library's F-bounded big operators such as `SUM` and `BIG MAX`. Its calculus forbids a method type parameter in an upper bound, and it leaves out top-level functions and functional methods, among other limits. The paper is later than both the specification and the team's unfinished restart of it, `Documentation/Specification/` (F-166).
- **Conditions:** The paper's calculus.
- **Consequence:** The paper supports P-48 but gives no soundness guarantee for F-bounded big operators, top-level functions or functional methods; do not cite it as such.
- **Evidence:** reading `research/extracts/ParkPOPL2019-extract.md`, sections 1, 6 and 8; `reviews/decisions-review/popl-recheck.md` checks the curator's decisions against it.
- **Could not resolve:**
  - "The type group": the team's type researchers, I assume (`Papers/`). Not defined. Minor.
  - What follows from the paper being later than the specification: does it take precedence? Not said. Minor.

## F-273: The specification gives the run-time instance of a generic declaration that dispatch reaches by the POPL rule

- **Established:** When dispatch at run time reaches a generic declaration that the static call did not select, the specification gives its instance by the POPL 2019 rule (P-48). A declaration that the static call did select runs at the call's inferred instance (F-173). Where an argument's value fixes a type parameter (a `Tag[\X\]` value fixes `X`), the rule and both paths agree. Where the type parameter is a parameter's whole type, the argument's run-time type only bounds it from below, so the rule gives the declared bound, narrowed by what the call's static type requires of the return type. The dispatch paragraph's callout says that both paths take the argument's run-time type instead. Walk always will, since it has no static types. On the compiled path this is an open defect (R-538). The callout also says that the compiled path does not run the paragraph's second example: a generic declaration beside a plain one, reached through an argument of static type `Any` (R-496).
- **Conditions:** Run-time dispatch to a generic declaration that the static call did not select.
- **Consequence:** Expect both paths to instantiate at the argument's run-time type there. That is accepted for walk and a defect for the compiled path. Do not rely on the second example compiling.
- **Evidence:** `compiler_tests/XXXGenericInstanceUnfixed` (expected failure for R-538). Detail: `Specification/basic/overloading.tex`, "Overloading Resolution", its `revival-dispatch` callout; `compile-ladder/rung-spec-overloading/decision-record.md` sections 5 and 6.
- **Could not resolve:**
  - "Walk always will, since it has no static types (P-48)": does P-48 itself allow walk this departure? Elsewhere P-48 is the bound rule. Unclear citation.
  - "does not run" (R-496): fails how? Minor.

## F-144: Under walk, the identity-less reductions run at their element type

- **Established:** Under walk, the reductions without an identity, those that extend `AssociativeReduction`, run at their element type. Walk refuses at load a reduction that declares `simpleJoin` at `Any` rather than at its element type. A reduction with static parameters escapes that check, because walk's check of an inherited abstract method skips generic objects (R-665), and it then stops at its first combining step. With the element type unwritten, `BIG MINMAX` and the four tuple forms (`BIG MIN_MIN`, `BIG MIN_MAX`, `BIG MAX_MIN`, `BIG MAX_MAX`) run. A plain-bounded monoid operator with no static argument is instantiated by the clause-form rule (F-228), so `List`'s `BIG CONCAT` runs, also over a list of list comprehensions.
- **Conditions:** Walk. `BIG SQCUP` and `BIG SQCAP` ran in one measurement each, with no gated test. `PrefixSet`'s `BIG UNION` and `PureList`'s `BIG CONCAT` were not measured.
- **Consequence:** Declare `simpleJoin` at the element type. A generic reduction that gets this wrong is not caught at load, and fails at run time. The listed operators can be used without a written element type under walk.
- **Evidence:** `tests/UnwrittenBigMinMaxWalk`, `UnwrittenTupleMinMaxWalk`, `UnwrittenBigOperatorsWalk`, `UnwrittenComprehensionElementsWalk` (`List`'s `BIG CONCAT`), `ReductionSimpleJoinAtAnyWalk` (the refusal at `Any`). Detail: `compile-ladder/rung-reduction-types/REPORT.md` sections 1 and 8; `compile-ladder/rung-walk-elements/REPORT.md` section 7.
- **Could not resolve:**
  - "it stops at its first join": "join" here means the `simpleJoin` call, not the least common supertype that F-228, cited in the same entry, means by "join" (note 4). Unclear wording.
  - `simpleJoin`: not in the skill; read as the binary combining method. Library concept, guessable.

## (no number): The identity-less reductions lift to `Maybe[\R\]`

- **Established:** The library's reductions that extend `AssociativeReduction[\R\]` lift their elements to `Maybe[\R\]`, and their `simpleJoin` and every `lift` take an `R`. A program that names the lifted type as a static argument writes `Maybe[\R\]`, as in `generate[\Maybe[\R\]\](...)`. Written as `AnyMaybe`, the non-generic trait that `Maybe` extends, the call stops under walk.
- **Conditions:** Walk is the path gated. The entry says nothing about the compiled path.
- **Consequence:** Write `Maybe[\R\]`, never `AnyMaybe`, as the static argument for such a reduction's lifted type.
- **Evidence:** reading `Library/FortressLibrary.fss`; `tests/UnwrittenBigMinMaxWalk`, `UnwrittenBigOperatorsWalk`. Detail: `compile-ladder/rung-reduction-types/REPORT.md` sections 1 and 8.
- **Could not resolve:**
  - **The entry has no number,** so it cannot be cited as the record requires (`records.md`: each entry starts with its permanent number). It also overlaps F-144 in subject (identity-less reductions). Is it a split from F-144 that is waiting for a number?
  - "lift": not defined in the skill. I read it as mapping each element `r` into `Maybe[\R\]`, with `Nothing` as the identity. Library concept, guessable.
  - "that call stops under walk": fails at run time, I assume.
