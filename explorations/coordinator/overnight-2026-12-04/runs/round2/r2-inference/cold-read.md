# Cold read: round 2, r2-inference

File read: `explorations/coordinator/overnight-2026-12-04/runs/round2/r2-inference/clean.txt` (nine FACTS entries).
Context used: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, and from its `references/`: `compiler.md`, `library.md`, `records.md`, `interpreter.md`, `exploring.md`, `tests-writing.md` (terms only). Nothing else.

Terms the skill resolved for me, so not listed below: walk, compiled path, one library, gated test, `XXX` test / expected failure, distance stage (14 components) and count stage, the type group (`exploring.md`), the class loader making an instance's class (so "dies as it loads" = fails when that class is made; `compiler.md` R-559 line), `ZZ64` into `RR64` only explicitly by `asFloat` (`library.md`), contravariance of a type in an arrow's domain (`interpreter.md`), walk's rule for a reduction or comprehension without static arguments (SKILL.md), a reduction "whose bound names its parameter, such as `SUM`" (`compiler.md`), `__bigOperator2` called by no desugaring (`library.md`), "Gated by" / "Detail" as an entry's test and report section (`records.md`).

---

## F-51 "Under walk, the library's array-scalar and matrix-scalar operators take a `ZZ32` scalar with `RR64` elements."

- **Established:** Under walk, the interpreter's library lets you combine a container of `RR64` elements with a `ZZ32` scalar: the scalar is converted to `RR64` and the operation runs.
- **Conditions:** Walk only; nothing said about the compiled path. Operators covered: `+` and `-` (scalar on either side), `MIN` and `MAX`, a matrix's juxtaposition with the scalar (either side), and a matrix's `DOT` with the scalar. The conversion works because the container's type fixes the type variable that the scalar's parameter uses (`Array[\T\]`-style, `T = RR64`), and then walk's inference with coercion (F-137) converts the narrower scalar.
- **Consequence:** A walk program can write `a + 1` or `2 m` for `RR64` containers with a `ZZ32` scalar; it need not convert the scalar first. A worker should not assume this for the compiled path from this entry.
- **Evidence:** Gated by `tests/InferCoercionRungK.fss`; detail in `reviews/numeric-hierarchy-integration-review/row388-container-probe.md`.
- **Could not resolve:**
  - "the probe that first showed the refusal": unclear wording. The entry states a working behaviour; "the refusal" has no antecedent (presumably walk once refused these calls). A reader cannot tell what was refused or whether anything is still refused.
  - "for `MIN` and `MAX`": unclear wording. With the scalar on either side, or one? For arrays and matrices, or only one of them?
  - "its `DOT` with it": unclear wording. Reads as matrix `DOT` scalar with the matrix on the left only; whether scalar `DOT` matrix holds is not said.
  - "array-scalar" vs "matrix-scalar": unclear which arrays (one-dimensional only, or any rank). Juxtaposition is listed for a matrix only, so it is unclear whether an array's (vector's) juxtaposition with a scalar is excluded or merely not stated.

## F-73 "The compiled checker infers a generic call's static arguments with coercion."

- **Established:** The compiled checker, inferring a generic call's static arguments, lets arguments convert by coercion. A type parameter that is the whole type of every parameter it appears in (as `T` in `pick[\T\](x: T, y: T)`) gets the narrowest type that all its arguments convert into and that its bound allows. Candidates: the arguments' static types, the types they coerce into, and the bound (the bound only if it is a trait type other than `Object` or `Any`). A type parameter fixed by another argument through a type such as `Box[\T\]` lets a narrower argument at a `T` parameter convert: `scale(b, 3)` with `b: Box[\RR64\]` gives `T = RR64` and converts `3`. Parameters fixed by numerals alone, with no expected type, take the narrowest numeral default that holds all of them (F-342).
- **Conditions:** Compiled checker. The call's expected type also takes part (F-78). Two limits: a call with an untyped function argument (R-507) and a call with more than 64 combinations of candidate types (R-506) are refused.
- **Consequence:** A compiled program may pass a `ZZ32` where a generic parameter's instance is wider (e.g. `RR64`), without writing the static argument; it should avoid relying on inference with coercion for calls with untyped function arguments or very many candidate combinations. The behaviour implements P-74 and P-49. Walk does the same from run-time types (F-137).
- **Evidence:** Gated by `compiler_tests/NatLitArgChecker`, `CoercionGenericFnCompiledRungC`, `InferCoercionShapes`; detail in `compile-ladder/rung-inference-checker/REPORT.md` section 3.2.
- **Could not resolve:**
  - "Refused: ... in the coercion attempt (R-507), and ... beyond 64 combinations (R-506)": unclear wording, two readings. (a) The checker reports a type error on such calls; (b) only the coercion attempt fails on them, and the call may still type-check another way (F-78 suggests (b) for R-507). Also unclear whether the 64 limit is a deliberate cap or a defect; a ledger row suggests a gap.
  - "untyped function argument": unclear wording, two readings: a function expression without parameter types, or one without a declared return type (F-141's R-587 uses the latter wording).
  - "the narrowest default that holds them all": language concept I lack. The numeral defaults are in `revival-changes.md`, "Numbers", which I may not read; the skill gives only that a radix-point numeral defaults to `RR64` (`interpreter.md`).
  - "It builds P-74 and P-49": P-49 is not glossed here; I cannot tell what the curator decided in it (F-78 says only that it "decides the first and the third" attempts). P-74 is glossed only in F-137.
  - "coercion targets": unclear whether one coercion step or chains of coercions.
  - Gate names: `CoercionGenericFnCompiledRungC` and `InferCoercionShapes` carry no folder; I read them as `compiler_tests/` too.

## F-78 "The compiled checker instantiates a type parameter that nothing at a call fixes at the intersection of its upper bounds."

- **Established:** In the compiled checker, a type parameter that no argument (and no expected type) constrains is instantiated at the intersection of its declared upper bounds, never at `BottomType`. An unbounded type parameter is bounded by `Any` on both paths (F-296), so it becomes `Any`. With an expected type, the checker tries four attempts in order: (1) subtyping without the expected type, kept if the result converts to the expected type; (2) subtyping with the expected type; (3) coercion with it; (4) coercion without it. Attempt 2 lets a call type-check whose untyped function argument only the expected type can fix, because the coercion attempts cannot check such an argument (R-507). An argument whose type is an intersection fixes the parameter at that whole intersection, not one of its parts.
- **Conditions:** Compiled checker. Attempts 1 and 3 are decided by P-49; attempts 2 and 4 are a worker's default that the curator has not decided (decision record D4). On the compiled path, every instance at an intersection type fails when its class loads (R-559), including the intersection-argument case and the meet of a bound with the expected type.
- **Consequence:** A compiled program type-checks such calls but dies at run time if the instance is an intersection type; avoid instances at intersection types in compiled programs. The order of attempts 2 and 4 may change if the curator decides; do not build on it as settled. Implements P-48 and P-49.
- **Evidence:** Gated by `compiler_tests/InferResultOnly*`, `InferContextKeepsFit`, `compiler_tests/CoverageReturnInferred` (intersection argument); the order read in the list `attempts` in `scala_src/typechecker/impls/Functionals.scala` (read in code). Detail in `compile-ladder/rung-instance-bound/REPORT.md` sections 1 and 7, and its `decision-record.md` D4.
- **Could not resolve:**
  - "this one and the meet of a bound with the expected type among them": unclear wording. "this one" can refer to the instance at an intersection argument (previous sentence) or to the title's intersection of upper bounds.
  - "the meet of a bound with the expected type": unclear wording. It appears only inside the defect sentence; the entry never states the rule that produces it (presumably the instance when only the expected type bounds the parameter). Two readings: a parameter fixed only by the expected type takes the expected type, or takes its meet with the bound.
  - "nothing at a call fixes": unclear whether the expected type counts as something "at a call". The title rule and the four-attempt order read as overlapping.
  - The order without an expected type: not stated (whether subtyping is tried before coercion). F-73 does not say either.
  - "untyped function argument": same two readings as in F-73.
  - "P-49 decides the first and the third": P-49 not glossed; I cannot tell what else it decides.
  - "a worker's choice that the curator has not decided": clear as a status, but not what a worker may do about it (keep it, change it, report it).

## F-137 "Under walk, a generic call's static arguments are inferred with coercion, also for the declaration that an overloaded call chooses."

- **Established:** Walk infers a generic call's static arguments allowing coercion, from the arguments' run-time types. A lone type parameter takes the narrowest type, among the arguments' run-time types, the types they coerce into, and its bounds, that admits every argument: `ZZ32` with `ZZ64` gives `ZZ64`; `ZZ64` with `RR64` gives the declared bound, since `ZZ64` converts into `RR64` only explicitly. With no narrowest candidate, it takes its bound or the join (F-141). As in the checker, a parameter fixed by another argument through `Box[\T\]` lets a narrower argument convert at a `T` parameter. Implements P-74 (the declared coercions between number widths) and P-46 (a conversion never changes which declaration runs when one already fits).
- **Conditions:** Walk only. Because walk uses run-time types, where a static type is wider than the value the two paths instantiate differently; this is walk's deliberate departure under P-59 (R-509). It does not apply to: a static parameter mentioned only in the call's result, at a typed binding (R-510); a varargs parameter (R-511) or a tuple parameter (R-1249) over mixed widths; and (inferred, not measured) a numeral that fits `ZZ32`, passed alone, for a parameter whose bound `ZZ32` neither extends nor coerces into, because walk reads that numeral as a `ZZ32` (P-76).
- **Consequence:** Under walk, a mixed-width call such as `pick(i32, i64)` instantiates at the wider type. Do not expect the same instance on both paths when a variable's declared type is wider than its value. For the excluded cases, write the static argument or convert explicitly (my inference; the entry does not say what to do).
- **Evidence:** Gated by `tests/InferCoercionRungK.fss`; the numeral case is by inference, not measured. Detail in `compile-ladder/rung-inference-walk/REPORT.md` sections 2 and 9.
- **Could not resolve:**
  - "a lone type parameter": undefined term (also in F-141). Two readings: F-73's "a type parameter that is the whole type of each parameter it occurs in", or a parameter that no other argument fixes through a type such as `Box[\T\]`. Unclear wording.
  - "also for the declaration that an overloaded call chooses": unclear wording, two readings: (a) inference with coercion also applies when the generic declaration is one overload among several chosen at dispatch; (b) the inference itself takes part in choosing which overload runs. P-46's gloss suggests a limit on (b), but the entry does not say how.
  - "does not reach": unclear what walk does instead in those cases (infer without coercion, take the bound, fail dispatch).
  - "`ZZ64` with `RR64` gives the declared bound, the only candidate that admits both" beside "With no narrowest candidate, it takes its bound or the arguments' join": unclear when the second case arises if the bound is always a candidate; and whether an `Any` bound counts as a candidate under walk (F-73 excludes `Object` and `Any` for the checker).
  - "walk's deliberate departure under P-59 (R-509)": P-59 not glossed; deliberate yet held in a ledger row, so unclear whether it is to be repaired.
  - "when written out": unclear wording; resolved by `library.md` as "explicitly, by `asFloat`".

## F-60 "The coercions between number types carry a sum's zero and a product's one into each type that they convert into."

- **Established:** Converting a number type's zero (or one) by its coercion gives the zero (or one) of the target type, because a coercion preserves arithmetic. So the coercions need no special rule for identities. A maximum's identity is its type's least element, which a coercion does not preserve; `ZZ` and `QQ` have no least element. The library's generic `BIG MAX` and `BIG MIN` have no identity, so an empty one raises `EmptyReduction`. A reduction makes its identity at its own type (P-78), not by converting another type's.
- **Conditions:** Holds on both paths. The carrying is a consequence of arithmetic preservation, measured once on each path, not held by a gated test. The `BIG MIN` emptiness is asserted by a test; `BIG MAX` emptiness was measured once under walk.
- **Consequence:** A worker need not add an identity rule to coercions; must not rely on coercion to supply a `MAX`/`MIN` identity; must expect `EmptyReduction` from an empty generic `BIG MAX` or `BIG MIN`.
- **Evidence:** Probes of the judgement (`reviews/max-min-identities-judgement.md` sections 1 and 2); `tests/simpleSum` for the empty `BIG MIN`; walk measurement of empty `BIG MAX` in `reviews/flattening-questions-ways.md`, "Question 1", section 2.
- **Could not resolve:**
  - "A coercion keeps the arithmetic": unclear wording. Read as "coerce(a + b) = coerce(a) + coerce(b)", but it cannot hold exactly for every coercion (rounding, e.g. into `RR32`/`RR64`); the entry does not say for which coercions it holds, or whether explicit conversions such as `asFloat` count.
  - "the judgement's probes": unclear wording; "the judgement" has no antecedent until the Detail pointer at the end.
  - "`tests/simpleSum` asserts the empty `BIG MIN`": unclear what it asserts (that it raises `EmptyReduction`?) and on which path; the empty `BIG MAX` and both on the compiled path are not stated.
  - "A reduction makes its identity at its own type (P-78)": P-78 not glossed; in F-285 P-78 appears to be about writing static arguments, so I cannot tell what this decision is.
  - Two subjects in one entry (identity carrying; empty `BIG MAX`/`BIG MIN`): the title covers only the first.

## F-85 "In the interpreter's library, the generator, `Condition` and reduction declarations, `__bigOperator2`'s fused branch among them, pass the compiled checker through forms that the library already uses."

- **Established:** The compiled checker reports no error in the interpreter's library's generator, `Condition` and reduction declarations, including `__bigOperator2`'s fused branch, and these were made to pass using forms the library already uses. The fused branch (the `typecase` arm that runs a nested big operator through `generate2`) casts its result to its declared result type `O0` with `cast[\O0\]`, the library's device for an arm whose type the `typecase` cannot express (F-264), as `__builtinFactory1`'s `N[\0\]` arm also does. So the checker no longer types that body as `OR(I0,O0)`, and the distance stage counts no error at these declarations. Each `Condition` method that calls `cond` writes the call's result type as `cond`'s static argument, e.g. `cond[\Maybe[\G\]\]`.
- **Conditions:** The repairs of generator, `Condition` and reduction declarations were the generator-slips rung's own choices, each following a library precedent. The fused branch's cast is a default chosen by the coordinator; the curator has not decided it. The alternative (widen the arm's pattern to `BigOperator[\I0,O0,I0,L0\]`) changes when the branch fuses and is for the curator.
- **Consequence:** Keep the cast and the written `cond` static arguments; do not widen the `typecase` pattern without a curator decision. A change here must keep the distance stage and the two walk tests green.
- **Evidence:** The distance stage; `tests/GeneratorDeclarations.fss` and `tests/NestedReductionFusion.fss`, which call `__bigOperator2` directly and run its fused branch. Detail in `compile-ladder/rung-generator-slips/REPORT.md` sections 5 and 8; `compile-ladder/rung-body-arguments/REPORT.md` sections 3 and 9.
- **Could not resolve:**
  - "the generator, `Condition` and reduction declarations": unclear which declarations (the traits `Generator` and `Reduction` only, or every implementation too). `Condition` and `cond` are library concepts I lack; the skill names only `__cond` for `if x <- e`.
  - "fused branch", "fuses": language/library concept I lack (presumably running a nested big operator in one traversal instead of nested `__bigOperator` calls). The skill says only that no desugaring calls `__bigOperator2`.
  - `I0`, `O0`, `L0`, `BigOperator[\I0,O0,I0,L0\]`, `generate2`: library concepts I lack; I cannot tell what each static parameter stands for, so I cannot judge what the widening would change.
  - "`__builtinFactory1`'s `N[\0\]` arm": library concept I lack.
  - "an arm whose type the `typecase` cannot show": unclear wording ("show" = let the checker infer?).
  - "no site of these declarations is on the distance": unclear wording; read as "the distance stage counts no error at them".
  - "the generator-slips rung's choice", "the coordinator's call": "rung" and "coordinator" are not defined in the skill's core (only the coordinator skill's name). I read them as a worker task and the coordinating session; unclear what authority a later worker has over such choices.
  - "at a default that the curator has not decided": clear as status, but not whether a worker may change it.

## F-285 "The interpreter's library writes the static argument of every clause form whose big operator's bound names its parameter, and of every list comprehension, in the fourteen components that the distance checks."

- **Established:** In the 14 components the distance stage checks, every big operator use whose operator is F-bounded (bound names its own parameter, like `SUM`) and every list comprehension has its static argument written. The unwritten ones are plain-bounded operators (`BIG ||`, `BIG AND`, `BIG OR`), which the checker instantiates at their bound, and `BIG LEXICO`, which has no static parameter. So the distance stage counts no error from a missing static argument. The checker can now infer such arguments itself (F-364), but the library's sites stay written. Under walk, the written comprehension makes `List`'s strided subscript return a `List[\E\]`; `PureList`'s strided subscript also writes it and returns a `List[\E\]`.
- **Conditions:** The 14 components only. Compiled under the one library, a pure list's range subscript, strided or not, is refused (R-1159).
- **Consequence:** Keep the written static arguments; write one at a new F-bounded big operator use or list comprehension in those components (follows P-78 and `library.md`). Do not rely on a pure list's range subscript in a compiled program under the one library.
- **Evidence:** Distance stage (`explorations/coordinator/tools/distance/run.sh`, typecheck kind 0); `tests/WrittenReductionArgumentsWalk`, `tests/NestedReductionFusion`, `tests/PureListStridedSubscriptWalk`, `tests/PureListStridedSubscriptObjectsWalk`. Detail in `compile-ladder/rung-body-arguments/REPORT.md` sections 3, 5, 7 and 9.
- **Could not resolve:**
  - "clause form": language concept I lack (not in the skill). Read as a big operator or comprehension written with generator clauses, `OP[...] body`, but it could also mean a specific syntactic form as against another way of calling the operator.
  - "the library's sites stay written": unclear wording, two readings: a requirement (do not remove them) or a description of today's state.
  - "strided subscript", "range subscript": language concepts I lack (presumably `l[a:b:s]` vs `l[a:b]`).
  - "the written comprehension makes `List`'s strided subscript answer a `List[\E\]`": unclear what it answers without it (presumably a join-typed list under walk).
  - "is refused (R-1159)": unclear by what (checker, code generator, class loader).
  - "its typecheck kind 0": unclear wording; read as "the stage's typecheck-kind error count is 0".
  - "It follows P-78": P-78 not glossed.

## F-141 "Under walk, a type parameter that nothing at a call fixes takes its declared bound."

- **Established:** Under walk, a type parameter not constrained by the call takes its declared bound (implements P-48). A lone parameter with no narrowest candidate (F-137) takes its bound if every argument is below it, otherwise the arguments' join. A parameter that appears only in function domains, an odd number of arrows deep and never inside a static argument (like `T` in `g: T -> ZZ32`), gets only upper bounds from the arguments; with no lower bound, it takes the meet of its declared bound and those upper bounds. A self-referencing bound stays open (F-143). A clause form without a written static argument follows F-228. Two workers' defaults (walk-instance rung decision record): D3, a parameter mentioned only in another fixed parameter's bound takes that parameter's instance (`ap[\T, A extends T\](a: A)` gives `T` the type of `a`; deliberate, R-592); D5, a lone parameter whose bound mentions another static parameter takes the arguments' narrowest common supertype, never its bound.
- **Conditions:** Walk only. Open defects, each with an `XXX` test: R-591 (two bounds walk cannot meet), R-612 (a bound only from above that mentions another static parameter gives `BottomType`), R-616 (two upper bounds from two function arguments walk cannot meet), R-587 (a parameter fixed only by the result of a function expression with no declared return type gives `BottomType`), R-589 (a generic skipped at dispatch when its arguments have several minimal common supertypes; repair is the curator's because it changes which declaration runs).
- **Consequence:** Under walk, expect the bound (or join, or meet) as described; avoid the defect cases or write static arguments; do not repair R-589 without the curator. D3 and D5 are defaults, not curator decisions.
- **Evidence:** Gated by `tests/Infer*Walk.fss`. Detail in `compile-ladder/rung-walk-instance/REPORT.md` section 2 and its `decision-record.md` section 2; `compile-ladder/rung-walk-meet/REPORT.md` section 1.
- **Could not resolve:**
  - "a lone type parameter" / "a lone one": undefined term (see F-137).
  - "the arguments' join where some argument is not [below the bound]": unclear how an argument can be outside the bound in a call walk runs; two readings: walk does not check bounds and so instantiates outside the bound, or coercion-admitted arguments count as "not below".
  - "takes its declared bound" (title) beside F-78's "intersection of its upper bounds": unclear whether walk takes the meet of several declared bounds or fails (R-591 suggests it sometimes cannot).
  - "workers' choices, defaults of the walk-instance rung's decision record": "rung" undefined in the skill's core; unclear what a worker may do with a default (follow it, change it within its own authority).
  - "(D3; deliberate, R-592)": unclear wording; deliberate yet a ledger row, so unclear whether R-592 is to be repaired.
  - "clause form": see F-285.

## F-271 "The type group's POPL 2019 paper gives the instance rule that a type parameter that a call's arguments do not fix takes the intersection of its upper bounds."

- **Established:** The type group's POPL 2019 paper states the rule that P-48 adopts: a type parameter not fixed by a call's arguments is instantiated at the intersection of its upper bounds. The paper's soundness proof does not cover the library's F-bounded big operators (`SUM`, `BIG MAX`): its calculus forbids method type parameters in upper bounds, and omits top-level functions and functional methods, among other limits. The paper postdates the specification and the team's unfinished restart of it (`Documentation/Specification/`, F-166).
- **Conditions:** The paper supports the rule but its proof does not reach F-bounded operators, top-level functions or functional methods.
- **Consequence:** A worker may cite the paper as the source of P-48's rule, and as a late position of the type group that weighs more than the specification's earlier text (`exploring.md`), but must not cite its proof as soundness for the library's F-bounded big operators, top-level functions or functional methods. `reviews/decisions-review/popl-recheck.md` holds the check of the curator's decisions against the paper.
- **Evidence:** Read in the paper's extract, `research/extracts/ParkPOPL2019-extract.md`, sections 1, 6 and 8 (reading, no run).
- **Could not resolve:**
  - "among other limits": unclear wording; the remaining limits are not named, so a worker cannot tell which other constructs the proof leaves out.
  - The entry states no consequence itself; the one above is mine, from `exploring.md`.
