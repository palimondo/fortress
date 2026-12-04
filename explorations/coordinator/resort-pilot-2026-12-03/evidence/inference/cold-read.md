# Cold read: `evidence/inference/clean.txt`

Reader's context: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, and the skill's `references/` (`library.md`, `compiler.md`, `interpreter.md`, `tests-writing.md`, `tests-running.md`, `records.md`, `exploring.md`, `specification.md`, `gate.md`), never `revival-changes.md` or `sources.md`. Nothing else was read. All 27 entries are facts. P-numbers are taken as opaque: their content is not in the skill.

Terms used across many entries and not defined in the skill, each a matter of wording, not of language:

- **rung** (F-78, F-141, others): used in the skill only in folder names (`compile-ladder/rung-*`). Read as "one step of work, with its report and decision record". Never defined.
- **the distance**, "on the distance", "holds no site of the distance" (F-85, F-242, F-285): the skill defines only the *distance stage*. Read as "the errors that the distance stage reports".
- **answer** as a verb (F-242, F-285): read as "return".
- **clause form** (F-59, F-228, F-285, F-364): read as a big operator written with generator clauses, `SUM[j <- 0#i] e`, against `SUM e` over a collection.
- **plain-bounded** / **plain bound** (F-221, F-285, F-364): read as a bound that does not name its own parameter, the opposite of an F-bound.
- **lone type parameter**: defined twice, a little differently. F-73 (unnamed): "the whole type of each parameter it occurs in". F-137 and F-141: "the whole declared type of some argument, and no other argument fixes it". These are probably one concept, but the first says "each" and the second "some".

---

## F-28: Walk instantiates a generic declaration declared to return `Any`

- **Established:** Under walk, a generic declaration whose declared return type is `Any` is instantiated normally. `MakeInferenceSpecific`, which visits the declared return type, treats `Any` like a trait type. The visitor has no case for some type forms. Of those, only dimension types can be written as a return type, and walk cannot evaluate a dimension type in any position (R-26).
- **Conditions:** Walk only. The entry says nothing about the compiled path. A dimension type as a return type is outside the fact.
- **Consequence:** A worker can declare a generic as returning `Any` under walk. A failure in `MakeInferenceSpecific` on a return type cannot come from a missing case for a form other than a dimension type.
- **Evidence:** `tests/GenericReturningAny.fss`; detail in `rung-walk-dispatch/REPORT.md` section 3.
- **Could not resolve:**
  - The entry does not say what the visitor does when it meets a form that it has no case for (a crash? a wrong instance?). That is unclear wording, but it does not block the reading.
  - "Its visitor of the declared return type" is awkward wording. It means the visitor that walks the declared return type.

## F-73: The compiled checker infers a generic's static arguments with coercion

- **Established:** In the compiled checker, a type parameter that is the whole type of every parameter where it occurs (`T` in `pick[\T\](x: T, y: T)`) is inferred as the narrowest type that every argument converts into and its bound permits. The candidates are the arguments' static types, their coercion targets, and the bound, but the bound counts only when it is a trait type other than `Object` or `Any`. If another argument fixes `T` through a type such as `Box[\T\]`, a narrower argument at a parameter of type `T` is converted: `scale(b, 3)` with `b: Box[\RR64\]` gives `T = RR64`, and the `3` becomes an `RR64`. Walk does the same from run-time types (F-137). A parameter fixed by numerals alone, with no expected type, takes the narrowest default type that holds them all (F-342).
- **Conditions:** Compiled checker. The coercion attempt refuses a call that has an untyped function argument (R-507), and a call with more than 64 combinations of candidate types (R-506).
- **Consequence:** A call that mixes widths, such as a `ZZ32` and a `ZZ64` at `T`, type-checks at the wider type. A call that needs coercion inference must not pass an untyped function argument. A worker who meets the 64-combination limit is meeting R-506, not a new defect.
- **Evidence:** `compiler_tests/NatLitArgChecker`, `CoercionGenericFnCompiledRungC`, `InferCoercionShapes`; detail in `rung-inference-checker/REPORT.md` section 3.2, and the row388 container probe.
- **Could not resolve:**
  - "untyped function argument": this could be a function expression whose parameters have no declared types (`fn x => ...`), or any argument of function type whose type the checker does not know. Unclear wording.
  - "64 combinations of candidate types": the entry does not say what is combined, for example the product of the candidate sets across type parameters. Unclear wording.
  - The entry does not say what happens when no candidate is narrowest under an `Any` bound, as for `ZZ64` with `RR64`. F-173 and F-78 seem to answer this (the bound), but F-73 does not point to them.
  - "It builds P-74 and P-49": opaque, by design.

## F-59: `SUM` and `PROD` take their identity from their static argument

- **Established:** `SUM`'s zero and `PROD`'s one are made from the static argument `T` by a "witness `typecase`". This is a `typecase` over a `() -> T` function with one clause for each number type, in `additiveIdentity` and `multiplicativeIdentity` (`Library/FortressLibrary.fss`). A type that no clause names takes the fallback, `cast[\T\](0)` or `cast[\T\](1)`, which the checker accepts. So under walk, an empty or filtered `SUM` over a non-number additive group (a user's group) ends in `CastError` (R-436). `SUM e` over a collection and `x DOT y` need no static argument. Reductions without an identity, `AssociativeReduction[\R\]`, lift to `Maybe[\R\]`, and `simpleJoin` and `lift` take `R`. A static argument for the lifted type must be `Maybe[\R\]`: with `AnyMaybe`, walk stops the program. Where no static argument is written, the checker infers one (F-364, F-221) and walk instantiates one (F-228). C4's only clause-form sum, in `matOffset`, returns `ZZ32`, so both paths sum at `ZZ32`. The team's tests and the interpreter's library write the argument (F-285).
- **Conditions:** The `CastError` claim is stated for walk only. The `AnyMaybe` stop is walk only and has no test.
- **Consequence:** Write the static argument of a `SUM` or `PROD` whose identity matters. Do not expect an empty `SUM` over a user group to work under walk. Use `Maybe[\R\]`, never `AnyMaybe`, as the static argument of a lifted reduction. C4's sum needs no change.
- **Evidence:** `compiler_tests/WitnessIdentityRungG`, `InferBigOperatorUnwritten`, `InferBigOperatorSelfBound`. The distance stage gates the fallback casts. The lifted type was read in the library. Detail in `reviews/sum-replacement-judgement.md` section 5, measured before P-48 and before the checker inferred unwritten arguments, so it may be stale, and in `rung-reduction-types/REPORT.md` sections 1 and 8.
- **Could not resolve:**
  - "So a static argument that names the lifted type, as in `generate[\Maybe[\R\]\](...)`, is `Maybe[\R\]`": as written, this reads as a tautology. Only the next clause, about `AnyMaybe`, shows that it is meant as a requirement ("must be"). Unclear wording.
  - How a `typecase` over a `() -> T` function picks a clause: on the function's arrow type, so on `T`? This is a language mechanism that I lack, and the skill does not cover it. I took it on trust.
  - The compiled path's result for an empty `SUM` over a user group is not stated. The entry says only that the checker accepts the cast.
  - The entry runs over several subjects: the identity, the typing of reductions without an identity, which path picks the argument, and C4. The step from identity to `AnyMaybe` is hard to follow. This is wording, not a missing concept.

## F-60: A coercion between number types carries a sum's zero and a product's one

- **Established:** When one number type converts into another, the source's 0 becomes the target's 0, and its 1 the target's 1, on both paths. This is not so for a maximum's identity, the type's least element: the least `ZZ32` is not the least `ZZ64`, and `ZZ` and `QQ` have no least element. The library's generic `BIG MAX` and `BIG MIN` have no identity, so an empty one raises `EmptyReduction`. A reduction makes its identity at its own type (P-78).
- **Conditions:** Both paths for the zero and the one. `EmptyReduction` is shown for `BIG MIN` by a walk test, and for `BIG MAX` under walk in one measurement only.
- **Consequence:** Expect `EmptyReduction` from an empty `BIG MAX` or `BIG MIN`. Beyond that, I could not tell what the coercion fact lets a worker conclude or do.
- **Evidence:** `tests/simpleSum.fss`, for `BIG MIN`; one walk measurement, for `BIG MAX`. Detail in `reviews/max-min-identities-judgement.md` sections 1 and 2.
- **Could not resolve:**
  - "carries a sum's zero ... into the type that it converts into": this reads two ways. It could be a property of each coercion (the coercion maps 0 to 0), or a claim that an empty sum computed at one type and then converted is still the target's identity. I chose the first reading because of the sentence about the maximum. Unclear wording.
  - No test or command is given for the title's claim. All the cited evidence concerns `EmptyReduction`.
  - Why this matters, given that "a reduction makes its identity at its own type", is not said.

## F-78: The compiled checker instantiates an unfixed type parameter at the intersection of its upper bounds

- **Established:** In the checker, a type parameter that nothing at a call fixes takes the intersection of its upper bounds, never `BottomType`. An unbounded parameter is bounded by `Any`, so it takes `Any`, on both paths. An argument of intersection type fixes the parameter at the whole intersection. When the call has an expected type, the checker tries four attempts in order (`attempts`, `Functionals.scala`):
  1. subtyping without the expected type, kept if its result converts to the expected type;
  2. subtyping with the expected type;
  3. coercion with the expected type;
  4. coercion without it.

  The second attempt lets a call whose untyped function argument only the expected type fixes type-check, since the coercion attempts refuse such an argument (R-507). The run time has no class for an intersection type, so an instance at an intersection dies when its class loads (R-559).
- **Conditions:** Compiled checker. The attempt order applies only where an expected type exists. The run-time death applies to any instance at an intersection type.
- **Consequence:** Do not let a compiled program instantiate a generic at an intersection type. Attempts 1 and 3 are the curator's (P-49). Attempts 2 and 4, with their order, are a worker's default (D4), so they could be changed.
- **Evidence:** `compiler_tests/InferResultOnly*`, `InferContextKeepsFit`; the order was read in the code. Detail in `rung-instance-bound/REPORT.md` sections 1 and 7, and its decision record, D4.
- **Could not resolve:**
  - The entry does not say which attempts run when there is no expected type. Probably 1 and 4. Unclear wording.
  - "the instance-bound rung's": see "rung" above.

## F-85: In the interpreter's library, `__bigOperator2`'s fused branch casts its result to `O0`

- **Established:** `__bigOperator2` has a `typecase` branch that runs a nested big operator through `generate2`. That branch casts its result with `cast[\O0\]`, the library's device for an arm whose type the `typecase` cannot show (F-264), as `__builtinFactory1`'s `N[\0\]` arm does. Without the cast, the checker types the branch's body as `OR(I0,O0)` where `O0` is declared. Separately, each method of `Condition` that calls `cond` writes the result type as its static argument (`cond[\Maybe[\G\]\]`). Together, these leave no error in the library's generator, condition, reduction and nested-generator declarations for the distance stage (F-53).
- **Conditions:** The interpreter's library, as the distance stage checks it.
- **Consequence:** Keep the cast and the written `cond` arguments. Removing either brings back distance-stage errors.
- **Evidence:** `tests/GeneratorDeclarations.fss` and `tests/NestedReductionFusion.fss` run the fused branch. The distance stage gates the cast and the `Condition` bodies. Detail in `rung-generator-slips/REPORT.md` sections 5 and 8, and `rung-body-arguments/REPORT.md` section 9.
- **Could not resolve:**
  - "fused" / "fused branch": a concept I lack, which the skill never names. From F-242 I guess that it means running a nested reduction in one pass.
  - `O0`, `I0`: type parameters of `__bigOperator2`, never introduced. `OR(I0,O0)` reads as a union type as the checker prints it.
  - `library.md` says that "no desugaring calls the library's `__bigOperator2`". The entry says that two tests "run the branch fused". How the branch is reached is not said. Unclear; this could be a conflict with the skill.

## F-87: The compiled checker gives a call the expected type of its context

- **Established:** For inferring a call's static arguments, the checker passes in the expected type of the call's context. The contexts are:
  - a typed declaration's right-hand side;
  - a clause of an `if` without `else` (type `()`);
  - a block's last expression after local declarations;
  - a `typecase` clause;
  - a juxtaposition;
  - an operator repeated between three or more operands;
  - a `label` body, and each value that an `exit` gives the `label`;
  - another call's argument, by retrying the enclosing call (F-221).

  The specification's inference chapter lists every context. The call can be `f(x)`, a method call or an operator. In a juxtaposition or a repeated operator, the expression's own expected type goes to the application that it makes. The checker's `SJuxt` case with `fnApp = true` (`Operators.scala`) is reached only by desugarings, so editing that case alone does not change `f(x)`.
- **Conditions:** Compiled checker. The specification has the full list.
- **Consequence:** A call whose static arguments only its result fixes type-checks in these contexts. A worker changing inference for `f(x)` must not edit only that `SJuxt` case.
- **Evidence:** `compiler_tests/InferResultOnly*` (including `InferResultOnlyLabelBody`, a type-check-only test), `Infer*Context`, `InferCoercionShapes`. Detail in `rung-checker-contexts/REPORT.md` section 1, and `measure-D.md` section 1.
- **Could not resolve:** The entry says where an edit for `f(x)` does not belong, but not where it does belong. This is minor.

## F-221: The compiled checker retries a call written as another call's argument

- **Established:** When an enclosing call is not accepted as written, the checker retries it, giving the argument call each candidate declaration's parameter type as its expected type. So the big operator of a reduction, which becomes an argument of `__bigOperator` after desugaring, takes the reduction's expected type when its bound is plain. When its bound names its parameter, it takes that type, else its body's type (F-364). A chain `a OPLUS b OPLUS c` that only the retry makes acceptable to a multifix declaration runs the multifix declaration, not the binary one. A declaration that accepts the call as written is never passed over (P-49). Walk gives such an argument no expected type (R-705).
- **Conditions:** Compiled checker, and only when the enclosing call fails as written.
- **Consequence:** The two paths can instantiate an argument call differently. Walk does not use the context there.
- **Evidence:** `compiler_tests/InferCallArgument*`, `InferBigOperatorExpectedType`. Detail in `rung-argument-context/REPORT.md` sections 1, 5 and 8, and `SKEPTIC.md` finding 5.
- **Could not resolve:** "It builds P-51 under P-49": opaque. I read it, from the next clause, as "P-49 takes precedence".

## F-242: The compiled checker accepts `SUM`'s fusion pairs with `MAX` and `MIN`

- **Established:** The checker finds no error in `MaxSumReductionPair`, `MinSumReductionPair`, or the two `distribute` overloads of `SumReduction` that return them. Through these, `Generator2` computes the maximum or minimum of sums in one pass. A `where` condition on each overload satisfies four bounds that were otherwise unmet. `ActualReduction` has a generic `distribute[\K\]`, returning `PossibleReductionPair[\K\]`. `SumReduction` inherits it, and it replaces the team's catch-all `distribute(r: Any)`. Because of it, the two overloads, which return a pair over `Maybe[\T\]`, pass the Return Type Rule (F-75). The team's commented-out text, returning `PossibleReductionPair[\R\]`, would only move two errors to the generic. Under walk:
  - the generic `distribute` keeps every fused result: `GeneratorDeclarations` and the microGPT quick pair are unchanged;
  - `MAX` and `MIN` over `SUM`, and `SUM` over `PROD`, still fuse;
  - `NestedReductionFusion`'s `SUM` of `SUM`s over `inits`, which has no fused pair, gives 11, through walk's inference of a generic method's static arguments (F-253).

  The team's explicit `r.distribute[\L1\](q)` "stops every fused pair" (R-744). Fusion stays (P-151).
- **Conditions:** The interpreter's library, as checked by the distance stage, and walk.
- **Consequence:** Keep the generic `distribute` and the `where` conditions. Do not restore the catch-all, the commented-out text, or the explicit `[\L1\]`.
- **Evidence:** The distance stage, and under walk `tests/GeneratorDeclarations.fss` and `tests/NestedReductionFusion.fss`. Detail in `perf-probes/where-clauses/REPORT.md` A.1 and A.2.1, and `perf-probes/generic-distribute/REPORT.md` sections 3 to 5.
- **Could not resolve:**
  - "stops every fused pair": this reads two ways. It could mean that fusion is disabled and the unfused path runs, or that the program stops at every fused pair. The skill uses "stop" for a program halting. Unclear wording.
  - "their four unmet bounds" and "the two errors": the entry never says which bounds or which errors. Unclear wording.
  - "fusion pair" / "fuse": the concept is only partly explained (one pass over a nested reduction). It is not in the skill.

## F-285: The interpreter's library writes the static argument of every F-bounded clause form and list comprehension

- **Established:** In the fourteen components that the distance stage checks, every clause form whose big operator is F-bounded, and every list comprehension, writes its static argument. Clause forms of `BIG ||`, `BIG AND` and `BIG OR` stay unwritten (plain-bounded; the checker takes them at their bound), and so do those of `BIG LEXICO`, which has no static parameter. `__bigOperator`'s local `body(i: I): L` declares its parameter's type, and the checker accepts it. So no distance-stage error comes from an unwritten argument (F-53). The checker could infer the arguments (F-364), but the library keeps them written. Under walk, the written comprehension makes `List`'s range subscript at a stride other than 1 return a `List[\E\]`, and `PureList`'s, which also writes it, returns a `List[\E\]`. Compiled under the one library, any range subscript of a pure list is refused (R-1159).
- **Conditions:** Those fourteen components. The `PureList` refusal is on the compiled path with the one library.
- **Consequence:** Keep the library's static arguments written. Do not compile a `PureList` range subscript under the one library.
- **Evidence:** The distance stage; `tests/WrittenReductionArgumentsWalk`, `NestedReductionFusion`, `PureListStridedSubscriptWalk`, `PureListStridedSubscriptObjectsWalk`. Detail in `rung-body-arguments/REPORT.md` sections 3, 5, 7 and 9, and `rung-walk-elements/REPORT.md` section 6.
- **Could not resolve:**
  - The entry does not say what the strided subscript would return without the written argument, so the reason for the sentence is not clear.
  - A `PureList` subscript returning a `List[\E\]` rather than a `PureList[\E\]` may be intended or not. I could not tell.
  - "It follows P-78": opaque.

## F-344: Under walk, a value of the four string objects is read at `String` where walk infers a static argument

- **Established:** When walk infers a static argument from a `FlatString`, `CatString`, `EmptyString` or `SubString` value, including inside tuple types, it uses `String`. So `Cell("s")` is a `Cell[\String\]`. Walk's printed type text also shows `String`, while the value's ilk keeps the object's own name. Numbers need no such rule, because seven of the eight number types are objects of their own names (F-379): `Cell(3)` is `Cell[\ZZ32\]`, and `<|1, 2, 3|>` is `ArrayList[\ZZ32\]`. Walk recognises the four by their declaring component (`LanguageTypes.java`), at three reads in `EvaluatorBase` and in `FTraitOrObject.toString`.
- **Conditions:** Walk only. Only the library's four objects are covered, identified by component, so a program's own type of one of these names is presumably not affected.
- **Consequence:** Under walk, expect `Cell[\String\]` rather than `Cell[\FlatString\]`, and do not compare an inferred instance against a string object's own name.
- **Evidence:** `tests/LanguageTypeInstancesWalk`. Detail in `rung-walk-language-types/REPORT.md`, "What changed and why".
- **Could not resolve:**
  - "ilk": a language concept I lack. The skill never mentions it. I guess it is the operation that gives a value's run-time type.
  - "EvaluatorBase's three reads": the entry does not say which reads these are. Minor.

## F-364: The compiled checker instantiates a reduction with no static argument by its expected type, else its body's type

- **Established:** For `__bigOperator(BIG OP(), clauses)` with no static argument, `reductionApplication` first checks the call as written, where the big operator typed alone has an instance, that is, a plain bound or no static parameter. If that fails, or its type does not convert to the expected type, it writes the static argument as the expected type, then as the body's type, each only where the type meets the bound of the operator's one static parameter. It takes the first form that is accepted and converts, and converts the elements to the instance. A call's argument has no expected type where the call is accepted without one (P-51), so a reduction there runs at its body's type. So `SUM`, `PROD`, `BIG MIN` and `BIG MAX` need no written argument for the checker.
- **Conditions:** Compiled checker. Limits, each with a row:
  - the two paths give different instances at a method's return type, a field, a top-level variable and an assignment, so a program for both paths writes the argument there (R-1008);
  - a big operator with two or more static parameters is refused (R-1007);
  - with an F-bound, a type error in the body is reported as the big operator's refusal (R-1015).
- **Consequence:** A worker may leave the argument unwritten for the checker, but must write it at those four places in a program for both paths. To read a body's type error, write the argument.
- **Evidence:** `compiler_tests/InferBigOperatorSelfBound`, with `InferBigOperatorExpectedType` and `InferBigOperatorUnwritten` as guards. One observation, in copies with the argument removed, found no errors at the library's two `BIG MIN` sites, at its list comprehension, or at the model's sum. Detail in `rung-static-argument-inferred/REPORT.md`.
- **Could not resolve:** "Tests: X; guards Y, Z": the entry does not explain how a "guard" differs from a test. Probably "regression tests that predate the fact". Minor wording.

## F-141: Under walk, a type parameter that nothing at a call fixes takes its declared bound

- **Established:** Under walk, a lone type parameter takes its bound where there is no narrowest candidate and every argument is below the bound, and otherwise takes the arguments' join. Other kinds of parameter:
  - A parameter that occurs only in function domains, an odd number of arrows deep and never inside a static argument (`T` in `g: T -> ZZ32`), is bounded only from above. With nothing below it, it takes the meet of its declared bound and the bounds that the arguments place on it.
  - An F-bounded parameter that nothing fixes (`mk()`) stays open. The open type, printed `OPEN`, is below every type and matches every value. A reduction or comprehension with no static argument reaches it only where neither a declared type nor the join fixes it (F-228).
- **Conditions:** Contested limits of the open type:
  - in overload comparison, a tuple, arrow or generic type that holds the open type admits no more than at `BottomType`, so `pick(x: (T,T))` beside `pick(x: Any)` does not take `(1, 2)`, though a lone `one(x: (T,T))` does (R-663);
  - `<|[\T\] x | x <- xs |>` at the open type ends in `CastError`, and so does `List`'s strided range subscript on such a list (R-825).

  One skeptic's probe, with no test, found that a method declared over an open `T` was most specific and was chosen for every argument. Defects: R-591, R-612, R-616, R-587, R-589. Two rules are worker defaults:
  - D3: `ap[\T, A extends T\](a: A)` gives `T` the type of `a` (R-592, a deliberate departure);
  - D5: a lone parameter whose bound mentions a static parameter takes the arguments' narrowest common supertype, never its bound.
- **Consequence:** Under walk, expect the bound or the join for an unfixed parameter, and `OPEN` for an F-bounded one. Avoid open types in overloaded tuple, arrow or generic parameters and in comprehensions. D3 and D5 can be revisited.
- **Evidence:** `tests/Infer*Walk.fss`, including `InferUnfixedFBoundedWalk.fss`, `OpenTupleDispatchWalk.fss` and `OpenParameterListComprehensionWalk.fss`. Detail in several rung reports, decision records and SKEPTIC sections.
- **Could not resolve:**
  - The title speaks of a parameter "that nothing at a call fixes", but the first rule is about a lone parameter, which its arguments do constrain. Unclear scope.
  - "takes its bound where it has no narrowest candidate and every argument is below the bound; otherwise it takes the arguments' join": "otherwise" reads two ways. It could cover "it has a narrowest candidate", in which case it takes the join and not that candidate, against F-137. Or it could cover only "no narrowest candidate and some argument not below the bound". I chose the second. Unclear wording.
  - D5, "a lone one whose bound mentions a static parameter": this could include the parameter itself, an F-bound. That would clash with the "stays open" rule. Probably it means another parameter. Unclear wording.

## F-137: Under walk, a generic call's static arguments are inferred with coercion

- **Established:** Walk infers from run-time types, by coercion, for the declaration that dispatch chose too (P-46). A lone type parameter takes the narrowest of the arguments' run-time types, their coercion targets and its bounds that admits every argument:
  - `ZZ32` with `ZZ64` gives `ZZ64`;
  - `ZZ64` with `RR64` gives the declared bound, since `ZZ64` goes into `RR64` only explicitly (P-74).

  With no narrowest candidate, it takes the bound or the join (F-141). As in the checker, a parameter fixed by another argument lets a narrower argument convert. So the library's array-scalar `+`, `-`, `MIN` and `MAX`, and the matrix-scalar juxtaposition and `DOT`, take a `ZZ32` scalar with `RR64` elements. Where a static type is wider than the value, the two paths instantiate differently by design (R-509).
- **Conditions:** Walk. Not covered:
  - a static argument that only the result mentions, at a typed binding (R-510);
  - a varargs or tuple parameter over mixed widths (R-511, R-1211);
  - not measured: a numeral that fits `ZZ32` passed alone where a `ZZ32` neither extends nor coerces into the bound, which walk reads as a `ZZ32` (P-76).
- **Consequence:** Mixed-width calls work under walk at the wider type. Expect differences from the checker where static and run-time types differ. Avoid the uncovered forms.
- **Evidence:** `tests/InferCoercionRungK.fss`. Detail in `rung-inference-walk/REPORT.md` sections 2 and 9, and the row388 probe.
- **Could not resolve:**
  - "Nor does it reach, by inference and not measured, ...": in an entry about type inference, "by inference" reads two ways. It could mean "we reasoned, and did not measure", or something about type inference. I read the first. Unclear wording.
  - For that numeral case, the entry does not say what happens: a refusal, a wrong instance, or a failure at dispatch.
  - "by P-74's promotion": the word "promotion" is only explained by the sentence after it. Acceptable.

## F-144: Under walk, the library's reductions without an identity run where their element type is unwritten

- **Established:** These run under walk with no static argument:
  - `BIG MINMAX`;
  - the tuple forms `BIG MIN_MIN`, `BIG MIN_MAX`, `BIG MAX_MIN` and `BIG MAX_MAX`;
  - `List`'s `BIG CONCAT`, a plain-bounded monoid operator instantiated per F-228, also over a list of comprehensions.

  `BIG SQCUP` and `BIG SQCAP` ran once each, with no test. `PrefixSet`'s `BIG UNION` and `PureList`'s `BIG CONCAT` were not measured. Walk refuses at load an `AssociativeReduction` that declares `simpleJoin` at `Any`. A reduction with static parameters escapes that check, as a generic object does, and stops at its first join (R-665).
- **Conditions:** Walk. Only the named operators are tested.
- **Consequence:** Under walk, a worker can leave these operators' element type unwritten. Declare `simpleJoin` at the element type, never at `Any`.
- **Evidence:** `tests/UnwrittenBigMinMaxWalk`, `UnwrittenTupleMinMaxWalk`, `UnwrittenBigOperatorsWalk`, `UnwrittenComprehensionElementsWalk`, `ReductionSimpleJoinAtAnyWalk`. Detail in `rung-reduction-types/REPORT.md` sections 1 and 8, and `rung-walk-elements/REPORT.md` section 7.
- **Could not resolve:** "monoid operator" appears in an entry titled for reductions without an identity, and a monoid has one. The skill says the library's algebra is "not monoids over an operator parameter". I read `BIG CONCAT` as a second subject. Unclear wording, minor.

## F-228: Under walk, a reduction or comprehension with no static argument is instantiated by a declared type, else the join, else its bound

- **Established:** The declared type is a local variable's, or a top-level or local function's declared return type, also where the clause form ends a block. These places do not direct it: a method's return type, a top-level variable, a field, an assignment, a function expression, a branch, a call's argument, and another clause form's body.

  Otherwise the clauses run once into `__elemsOf`, which keeps the elements in order, typed at the join of their run-time types. The operator is instantiated at that join and reduces the collected elements, so each body runs once. A declared type or join that does not fit falls back: a plain bound is taken, and an F-bound stays open (F-141). So `SUM` of `ZZ32` and `RR64` values, whose join `Number` is outside the bound, runs each `+` at its operands' types. The same holds with no element and no declared type. `SUM <|1, 2, 3|>` gives 6. `body(i: I)` runs at the element type. A big operator whose declared result is its own trait is read through the `BigReduction`, `Comprehension` or `BigOperator` that the trait extends.
- **Conditions:** Walk. Open defects:
  - an empty unwritten clause form takes its bound or stays open (R-716);
  - a comprehension that no declared type reaches is built at its elements' join, which an enclosing declared type can refuse (R-717);
  - a clause form that is a call's argument gets no declared type (R-510, R-705).
- **Consequence:** Under walk, declare a local variable's type or a function's return type to direct an unwritten reduction. Elsewhere, write the static argument, or expect the join.
- **Evidence:** The tests listed in the entry. Detail in `rung-walk-elements/REPORT.md` sections 1, 5 and 10, decision 6, and the other reports cited.
- **Could not resolve:**
  - "The rule is the coordinator's choice, not the curator's ruling", yet "It builds P-48". The entry does not say whether a worker must treat the rule as fixed, or may revise it like a worker's default. "coordinator" is not defined in the fortress-repo skill. Unclear wording.
  - "read through the `BigReduction` ... that the trait extends": the mechanism is unclear. Minor.

## F-367: Under walk, a generic function is a value, received at the arrow type of its parameter or variable

- **Established:** A function with static parameters has its own value type (`FTypeGenericArrow`), below `Any` and below each arrow type that can receive it. These receivers get the instance that a direct call with arguments of the arrow's domain types would run:
  - a parameter of a function or a constructor;
  - a local variable declared with an arrow type;
  - a top-level variable of arrow type, mutable or not;
  - a variable of arrow type at an assignment.

  A generic callee's static parameters are fixed by its other arguments first, so the row lift `rows(rmsn, x)` runs with a sized `rmsn`. The value stays generic, with each application inferring, where the arrow type leaves a static parameter open, and at `Any`, at a type parameter, or at an untyped place. The checker refuses those forms (R-1021), except at `Any`, where the compiled run dies (R-1012; F-365). An overloaded name keeps its whole set, so `pick(twice)` runs the `pick` declared over an arrow type, not `pick(x: Any)`; no test pins this. A callee's type parameter that only a value's run-time type fixes refuses the function (R-1018). A generic function declared in a block does not run under walk (R-1020).
- **Conditions:** Walk only. The listed receivers only.
- **Consequence:** Under walk, pass generic functions at arrow-typed parameters or variables. For both paths, avoid leaving them generic, and avoid `Any`. Declare generic functions at the top level.
- **Evidence:** `tests/GenericFunctionAsValueWalk.fss`, `GenericFunctionRowLiftWalk.fss`, `GenericFunctionAssignedWalk.fss`, `GenericFunctionTopLevelVariableWalk.fss`. Detail in `rung-generic-function-value/REPORT.md`.
- **Could not resolve:**
  - **This entry conflicts with the skill.** `references/interpreter.md`, "How walk evaluates a program", says that "an immutable top-level variable of arrow type, an object's field of arrow type and a declared arrow return type keep the generic value", with the example `g: Vector[\RR64,3\] -> Vector[\RR64,3\] = half` running on a `Vector[\RR64,2\]` (R-1019, R-1176, R-1036). The entry says that a top-level variable of arrow type, "mutable or not", receives the instance, and it cites a test for it. I cannot tell which holds now.
  - The entry does not say how fields and declared arrow return types behave.
  - "row lift", `rmsn`: model-program vocabulary, defined nowhere in the skill. I read it as "apply a function to each row".

## F-173: The specification's type-inference chapter states the rule that the compiled checker builds

- **Established:** `Specification/basic/inference.tex` states that the declaration is chosen first and its static arguments are inferred after. Under that rule:
  - a parameter that occurs inside another type (`List[\T\]`) is fixed by the argument at that position;
  - a lone parameter takes the narrowest type within its bounds that every argument has or converts into, such as `ZZ64` for a `ZZ32` and an `NN32`;
  - with none, and no numeral to settle the tie, the parameter takes its bound, narrowed by what the expected type requires of the return type (P-48), and so does a parameter that nothing fixes;
  - inference never gives `BottomType`.

  The compiled path departs from the chapter, among other ways, in this one: its prelude lacks the coercion of `NN32` into `ZZ64`, so a `ZZ32` and an `NN32` give `ZZ`. No callout names this (R-442, `compiler_tests/XXXInferPromoteNN32`). The chapter's `revival-inference` callouts also give walk's departures, such as `BottomType` for a function expression with no declared return type (R-587). The chapter states P-46, P-48 and P-49.
- **Conditions:** The `NN32` departure is the prelude's. Other departures exist but are not listed.
- **Consequence:** Take the chapter as the rule the checker builds. Expect `ZZ` for `ZZ32` with `NN32` on the compiled path for now.
- **Evidence:** `compiler_tests/InferLone*` and `tests/InferLone*Walk.fss`; `rung-instance-bound/REPORT.md`; the chapter's section "The Static Arguments of a Call".
- **Could not resolve:**
  - "its bound, narrowed by what the call's expected type requires of the return type": the narrowing is not explained. Is it a meet of the bound and the expected type? Unclear wording.
  - The entry does not say whether the `NN32` departure also holds under `FORTRESS_LIBRARY=one`, or only with the prelude.

## F-271: The type group's POPL 2019 paper gives P-48's instance rule

- **Established:** The paper's rule is that a type parameter that the arguments do not fix takes the intersection of its upper bounds. The paper is later than both the specification and the team's restart (F-166). Its calculus forbids a method type parameter in an upper bound, so F-bounded method parameters, such as those of `SUM` and `BIG MAX`, are outside its soundness proof. It also leaves out top-level functions and functional methods. So a rule for an F-bounded top-level function such as `BIG MIN[\T extends StandardMin[\T\]\]` cannot rest on the paper's proof.
- **Conditions:** The limits are those of the paper's calculus.
- **Consequence:** Do not cite the paper's soundness for the library's F-bounded or top-level functions. `reviews/decisions-review/popl-recheck.md` checks the curator's decisions against the paper.
- **Evidence:** Read in the paper through its extract, `research/extracts/ParkPOPL2019-extract.md` sections 6 and 8.
- **Could not resolve:** Nothing.

## F-273: The specification gives the run-time instance of a generic that dispatch reaches by the POPL 2019 rule

- **Established:** A declaration that the static call selected runs at the instance inferred for the call (F-173). For a declaration that dispatch reaches but the static call did not select:
  - where an argument's value fixes a parameter, as `Tag[\X\]` fixes `X`, the rule and both paths agree;
  - where the parameter is a whole parameter type, the run-time type only bounds it from below, so the rule gives the declared bound narrowed by what the call's static type requires of the return type.

  The callout says that both paths take the argument's run-time type there instead. Walk always will, since it has no static types (P-48). The compiled path does so because its dispatcher does not get the call's static type (R-538, `compiler_tests/XXXGenericInstanceUnfixed`). The callout also says that the compiled path does not yet run the paragraph's second example, a generic declaration beside a plain one reached through an argument of static type `Any` (R-496).
- **Conditions:** Dispatched generic declarations that the static call did not select.
- **Consequence:** On both paths today, expect the run-time type, not the bound. The compiled path's behaviour is a recorded defect, with an `XXX` test, and walk's is permanent.
- **Evidence:** `Specification/basic/overloading.tex`, "Overloading Resolution" and its `revival-dispatch` callout; `rung-spec-overloading/decision-record.md` sections 5 and 6.
- **Could not resolve:** "narrowed by what the call's static type requires of the return type": as in F-173, the narrowing is not explained. Minor.

## F-114: `ant testSpecData` runs 130 of the specification's 135 extracted examples under walk, and all pass

- **Established:** `SpecDataJUTest` runs `SpecData/examples/basic`, `preliminaries` and `advanced`, but not `library/`'s five. `testFast` excludes it, and the gate runs it as a step. Five of the 130 write no static argument on a generic big operator whose bound names its parameter, such as `factorial(n) = PROD[i <- 1:n] i`. Each has `ZZ32` elements and no declared type to direct it, so walk instantiates it at the join, `ZZ32`, which meets the bound (F-228). This was found by reading, not by running.
- **Conditions:** Walk, and only while walk keeps F-228's join rule.
- **Consequence:** A change to walk's join rule can turn those five red.
- **Evidence:** The last landed gate's `summary.txt`, for the count and the time.
- **Could not resolve:** "It builds P-124": opaque.

## F-408: The compiled checker chooses among a call's declarations by their declared signatures, in order of their places

- **Established:**
  - **Choice:** declarations are chosen by their declared parameter types (P-45), with `self` counted in the signature (F-225).
  - **Order:** candidates are ordered by place: file, then line, then column. Where that order decides a call, the tree departs from P-181 (R-1136, R-1143, R-1145).
  - **Ties:** a declaration met twice counts once, and a declaration more specific on its declared arrow than every other tied one decides. P-60's tie is typed by the intersection of the tied declarations, where those declarations, and every more specific declaration that the call may run, have no static parameters. Any other tie is refused as 'Ambiguous call ...'. The exception is a tie that the overloading check reports instead: one among the unit's own declarations, or among duplicates. Among the unit's own declarations, where the overloading check accepts the set and no rule decides the tie, the first by place is kept with no error (R-1136).
  - **Coercion:** a declaration reached only by coercion ranks below one that needs none. A tie among declarations that need a coercion is refused as 'Ambiguous coercion', except where "all have one parameter type" or "no declaration is maximal"; there the call keeps "the first of the sort".
  - **Numerals:** a tie that differs only where the call passes a numeral is resolved by F-342.

  The code generator casts `self` where the chosen declaration takes a listed type (F-377). The choice no longer depends on JVM identity hashes, and the one library's calls on `self` in `QQ` take `Ratio`'s declarations.
- **Conditions:** Compiled checker. Hole: a silent first-by-place pick among a unit's own tied declarations (R-1136).
- **Consequence:** Results are now deterministic. A worker meeting a tie should expect 'Ambiguous call' or 'Ambiguous coercion', except in the stated cases.
- **Evidence:** `compiler_tests/GenericTiesDeclaredCompiled`, `ComprisesSelfListedTypeCompiled`, `ComprisesFunctionalMethodNarrowedReturn`, `CoverageReturnGenericFamily`, `OverloadGenericObjectTwoParams`, and `XXXInferAmbiguousCoercion`. Detail in `rung-checker-most-specific/REPORT.md` and `rung-inference-checker/REPORT.md` section 3.2.
- **Could not resolve:**
  - "P-60's tie": which kind of tie P-60 names is not said in the entry, and the entry depends on it. Opaque.
  - "where it decides a call, the tree departs from P-181": what P-181 requires, and what "it" refers to (the order by place?), are unclear.
  - "all have one parameter type": this reads two ways. Each tied declaration has exactly one parameter, or all share the same parameter types. Unclear wording.
  - "no declaration is maximal" (maximal in which order?) and "the first of the sort" (which sort: by place, or by specificity?): unclear wording.
  - "a listed type": I read it as a type that a `comprises` clause lists, from a test name. Not defined.

## F-342: The compiled checker converts a numeral where nothing fixes a type into its default

- **Established:**
  - **Default types:** where no place's type has a coercion from the numeral's type, the numeral becomes a `ZZ32` (or a `ZZ64` or `ZZ` by its value), or an `RR64` if it has a radix point. Such places are an untyped binding, `Any`, `Object`, `Number`, an unbounded type parameter, a receiver, a join, and a result with no declared return type.
  - **Getters:** a getter on a numeral is its default type's getter, so `(2.5).asRR64` is `RR64`'s and `(1/256).asRR64` is `QQ`'s.
  - **Type parameters and ties:** a type parameter fixed by numerals alone takes the narrowest default that holds them all, and that conversion ranks as no coercion. A tie that differs only at numeral positions is resolved by reading each numeral at its default type.
  - **Range:** a numeral out of a bounded number type's range, or rounding to infinity, is a static error, also in tuples and in the result positions of `if`, `case`, `do` and `try`. A program's type with no coercion from the numeral's type refuses the numeral.
  - **Numeral types:** `NaturalNumeral` and `RadixPointNumeral` may be written only as a parameter's type. A `nat` or `int` parameter read as a value is a `ZZ32`.
  - **Coercion's numbers:** "one of a numeral coercion's four numbers" is a `ZZ` where nothing fixes a type, and converts where a place fixes a bounded number type.

  A `typecase` selector keeps its own numeral type (R-963).
- **Conditions:** Compiled checker. The `typecase` selector is excluded (R-963).
- **Consequence:** Expect these defaults and refusals in compiled programs. Never write a numeral type except as a parameter's type.
- **Evidence:** The tests listed in the entry, `LiteralDefaultCompiled` and the others, with `InferNumeralTie` for the tie. Detail in `rung-numeral-checker/REPORT.md` and `rung-inference-checker/REPORT.md` section 3.2.
- **Could not resolve:**
  - "a numeral coercion's four numbers", and "P-174's four numbers save at a call and across components (F-407)": this is a language concept that I lack. The skill sends it to `revival-changes.md`, "Numbers", which I may not read. `compiler.md` shows `NaturalNumeral[\1,10,7\]` with three static arguments, so I cannot tell what the four numbers are, or what "save at a call and across components" means.
  - "It builds P-173's checker, ... P-40's size value": opaque. Minor.

## F-65: The checker memoizes `TypeAnalyzer.parents` and `excludesClause` per trait table, and the memo changes no answer

- **Established:** These two functions are cached per trait table. `FORTRESS_ANALYZER_CLAUSES_CACHE=false` turns the cache off. By reading the code, both functions depend only on the table and the type. One differential run on climb batch 7C's tree gave the same errors at the same sites with the memo on and off: 626 at the distance stage and 75 at the count stage. With the memo off, the count stage took 1,149 s, against 112 s with it on, and passed its own 900 s limit. F-240 has today's time with the memo on. Separately, `normalizeArrowTypeMemo` keys on static parameters, so a generic function's type and an instance written alike are kept apart. That was read in the code and has no test.
- **Conditions:** The differential was one run on one old tree.
- **Consequence:** Leave the memo on. Use the variable to rule it out when a checker result is suspect.
- **Evidence:** Code reading and one differential run. No gating test is named for the main claim. Detail in `rung-analyzer-memo/REPORT.md`, `reviews/row-488-probe.md`, and `rung-static-argument-inferred/REPORT.md`.
- **Could not resolve:**
  - "climb batch 7C": vocabulary not defined in the skill. The skill shows only `climb-batch-*` folders.
  - The entry names no test that fails if the memo starts changing answers, which `records.md` asks a FACTS entry to name.

## F-250: Inside a declaration, the compiled checker reads a `where` clause's `X extends B` as a bound of `X`

- **Established:** A method's `where` condition on its trait's or object's static parameter bounds that parameter in the method's body. A constraint on the declaration's own static parameter is added to that parameter's bound in the declaration's arrow type, so calls are checked against it: `g("s")`, which breaks the constraint, is refused. Hole: a static argument written at a top-level call is not checked, so `g[\String\]("s")` is accepted (R-470). F-256 covers dotted calls, a type's use, and `comprises` clauses. These library edits landed with this reading: F-242's generic `distribute` and its `where` conditions, the fallback casts of F-59, and `embiggen` typed `BigReduction[\T,T\]`.
- **Conditions:** Compiled checker. The hole is R-470.
- **Consequence:** A worker can rely on `where` bounds inside bodies and at calls with inferred arguments. A written static argument at a top-level call is not checked.
- **Evidence:** `compiler_tests/WhereBoundMethodChecker` and `XXXWhereBoundFunctionCall`. Detail in `rung-library-distribute/REPORT.md` section 1.
- **Could not resolve:** `XXXWhereBoundFunctionCall` "refuses `g("s")`". An `XXX` name usually marks an expected failure that records a defect. Here, by `tests-writing.md`, it is the convention for a refusal at compile time, so the refusal is the desired behaviour. This is readable, but it could mislead. Minor.

## F-365: The compiled checker instantiates a reference to a generic function by the arrow type that receives it

- **Established:** A reference to a function with one generic declaration, with no written static arguments and an expected arrow type, takes the static arguments that make its instance a subtype of that arrow type (`instantiatedReference`). As an argument, it is typed again in the retry with each candidate's parameter type (`retypable`). A static parameter that the arrow's domain does not fix is refused with a message, as when only the function's return type mentions it. An arrow type with its own static parameters is a subtype of no arrow type and coerces to nothing. A function's own static parameter counts as unbound also where another declaration's parameter has the same name (`carriesOwnStaticParams`). One test passes a sized generic function to a callee that is not generic. No test covers `rows(rmsn, x)`. Outcomes by row:
  - refused or stopped: a name with several declarations, one of them generic (R-1009), and an untyped binding never applied (R-1010);
  - accepted, then dead at run time: a non-arrow expected type such as `Any` (R-1012), and a generic trait's functional method passed as a value inside the trait (R-1013).
- **Conditions:** Compiled checker. One generic declaration. An expected arrow type.
- **Consequence:** Pass a generic function only where an arrow type fixes all its static parameters. Write the static arguments at `Any`. Do not rely on the model's row-lift form compiling.
- **Evidence:** `compiler_tests/GenericFunctionAsValueCompiled`, `GenericFunctionAsValueSameNameCompiled`, `XXXGenericFunctionAsValueOpenCompiled`, `XXXGenericFunctionAsValueUntypedCompiled`. Detail in `rung-static-argument-inferred/REPORT.md`.
- **Could not resolve:**
  - "The applied value of an untyped binding is refused with a message" sits beside "an untyped binding never applied (R-1010)", "refused or stopped". I cannot tell what the first sentence covers (`f = pick` then `f(3)`?), or how it differs from the row. Unclear wording.
  - "Refused or stopped, each a row": the entry does not say which of the two forms is refused and which stopped, or what "stopped" means here (a checker crash?).
  - "row lift": see F-367.

## F-?1: In the interpreter's library, `AnyList`'s `addLeft` and `addRight` stay in `AnyList`

- **Established:** The two methods remain in `AnyList`, "respelled" under its clause `comprises { List[\E\] } where [\E\]`. Neither body moved into `List`. This is a worker's choice against P-151's text, which moves them into `List`. R-799 is contested on whether the bodies should move.
- **Conditions:** The interpreter's library, until the curator settles R-799.
- **Consequence:** A worker must not assume that the bodies are in `List`. Beyond that, I could not tell what a worker must do.
- **Evidence:** `tests/AnyListElementTypeWalk.fss` runs the two methods on an `AnyList`. Detail in `reviews/batch-17-review.md` finding 6.
- **Could not resolve:**
  - "respelled" (rewritten how? `interpreter.md` warns that a member type naming `AnyList`'s `E` stops walk at load, R-755, so perhaps it avoids naming `E`) and "live clause" (live as opposed to commented out?): unclear wording.
  - The skill says a worker's choice may change no decision of the curator, yet this entry calls itself a worker's choice "against P-151's text". The entry does not say whether a worker should carry out P-151's move or keep the current state until R-799 is settled.
  - The number `F-?1` is not yet assigned.
