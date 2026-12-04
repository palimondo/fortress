# Cold read 2: r2-inference/clean.txt

Read with only `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, and these parts of its `references/`: `compiler.md`, `interpreter.md`, `library.md`, `exploring.md`, `tests-writing.md`, `records.md` (term look-ups only; not `revival-changes.md`, not `sources.md`). Nine entries, all facts.

Terms I took from the skill: walk, compiled path, the one library, switch-over, distance stage (fourteen components of the interpreter's library, `compiler.md`), gated test and `XXX` test (`tests-writing.md`), ledger row `R-n` (`records.md`), the type group and its late positions, the POPL 2019 paper among them (`exploring.md`). "Bound only `Any`" for an unbounded parameter, Bottom, "stays open", and walk's rule for a reduction without static arguments come from SKILL.md, "Static parameters". `ZZ64` going into `RR64` only explicitly comes from `library.md`.

Terms used across entries that the skill does not define:

- **rung**: used in `library.md` ("When a rung needs it") but never defined. I read it as a named unit of work on the compile ladder (the folders `compile-ladder/rung-*`), whose worker makes the "rung's choice". Unclear wording, but it can be inferred.
- **coordinator**: not defined in the skill. From `CLAUDE.md`, I take it to be the coordinating session.
- **P-n positions** are cited by number. Most come with a gloss: P-46, P-48, P-49 and P-74 are clear. P-59 and P-76 get no gloss. P-78 gets two different glosses (F-60 and F-285, below).
- **"lone type parameter"** (F-137, F-141): see F-137.
- **"clause form"** (F-285, F-141): see F-285.

---

## F-51: Under walk, array-scalar and matrix-scalar operators take a `ZZ32` scalar with `RR64` elements

**Established:** Under walk, the library's operators between an array or matrix of `RR64` and a scalar accept a `ZZ32` scalar. Walk converts the scalar to `RR64`. This covers:
- `+` and `-`, with the scalar on either side;
- `MIN` and `MAX`;
- a matrix juxtaposed with the scalar (scalar multiplication), on either side;
- a matrix's `DOT` with the scalar.

It works because the operator is generic: the container's element type fixes the type parameter of the scalar's parameter, and a narrower argument then converts at that parameter (the `Box[\T\]` rule of F-137).

**Conditions:** Walk only. The listed operators only. Element type `RR64` and scalar type `ZZ32` only.

**Consequence:** In a walk program, a worker can write `a + i` or `m i` for an `RR64` array `a`, an `RR64` matrix `m` and a `ZZ32` value `i`, without converting `i` first. A worker should not assume the same on the compiled path, or for a `ZZ64` scalar. `library.md` says `ZZ64` goes into `RR64` only explicitly.

**Evidence:** Gated by `tests/InferCoercionRungK.fss`. Detail in `reviews/numeric-hierarchy-integration-review/row388-container-probe.md`, the probe that saw both paths refuse this conversion before the repair.

**Could not resolve:**
- "both paths refused this conversion before its repair": unclear wording. I cannot tell whether the repair reached the compiled path too, or whether the compiled path still refuses. The title says walk only, so I take the compiled path as unstated.
- "for `MIN` and `MAX`": unclear wording. It does not say which side the scalar may be on, or whether this covers arrays, matrices or both.
- "its `DOT` with it": unclear wording. It reads as matrix `DOT` scalar only, with no mention of scalar `DOT` matrix.
- Array (not matrix) juxtaposition with a scalar is not listed. I cannot tell whether that is a deliberate limit or an omission.

## F-73: The compiled checker infers a generic call's static arguments with coercion

**Established:** When the compiled checker infers a generic call's static arguments, it allows implicit conversion (coercion), not only subtyping.
- **Rule 1.** A type parameter that is the whole type of every parameter it appears in (as `T` in `pick[\T\](x: T, y: T)`) takes the narrowest type that every argument converts into and that its bound allows. The candidates are the arguments' static types, the types those types coerce to, and the bound. The bound counts only when it is a trait type other than `Object` or `Any`.
- **Rule 2.** If another argument fixes the parameter through a type such as `Box[\T\]`, an argument at a parameter typed plainly `T` may be narrower and is converted. With `b: Box[\RR64\]`, `scale(b, 3)` gives `T = RR64` and converts `3`.
- **Rule 3.** If only numerals fix the parameter and there is no expected type, it takes the narrowest numeral default that holds all of them (F-342).
- The call's expected type also takes part (F-78).
- This implements two of the curator's decisions. P-74: mixed integer widths take the narrowest type all the arguments coerce into. P-49: try subtyping first, coerce only if that attempt is not kept.
- Walk also infers with coercion, but from run-time types (F-137).

**Conditions:** Rule 1 is limited to a parameter that appears only as a whole parameter type. The coercion attempt refuses two kinds of call:
- a call with a function argument that has no written parameter type, as `fn x => x` (R-507);
- a call with more than 64 combinations of candidate types (R-506).

I read "refuses" as limited to the coercion attempt: by F-78, such a call can still type-check through a subtyping attempt.

**Consequence:** A worker can rely on the checker accepting a generic call with mixed numeric arguments, by picking the narrowest common target, and on converting a plain `T` argument once a container fixes `T`. A worker must not expect the coercion attempt to type an untyped `fn x => ...` argument. Such an argument needs the expected type, or a written parameter type. Very many candidate combinations also fail.

**Evidence:** Gated by `compiler_tests/NatLitArgChecker`, `CoercionGenericFnCompiledRungC` and `InferCoercionShapes`. I assume all three are in `compiler_tests/`. Detail in `compile-ladder/rung-inference-checker/REPORT.md` section 3.2.

**Could not resolve:**
- "the narrowest default that holds them all": this is a language concept I lack. The numerals' default types and their order are in `revival-changes.md`, "Numbers", which I may not read. From `interpreter.md` I know only that `RR64` is a radix-point numeral's default. My guess is `ZZ32`, then `ZZ64`, and so on, but I could not confirm it.
- "refuses a call": unclear wording, with two readings. Either the whole call is a static error, or only the coercion attempt gives up. I chose the second, because F-78 says the second attempt covers `fn x => x`.
- R-506 and R-507: unclear wording. I cannot tell whether these limits are defects awaiting repair or deliberate limits.

## F-78: The compiled checker gives a type parameter that nothing fixes the intersection of its upper bounds

**Established:**
- When nothing at a call fixes a type parameter, the compiled checker instantiates it at the intersection (meet) of its upper bounds, never at `BottomType`. An unbounded parameter is bounded by `Any` on both paths (F-296), so it gets `Any`.
- This implements P-48 (an unfixed parameter takes its bound) and P-49 (subtyping before coercion).
- When the call has an expected type, the checker tries four attempts in order:
  1. subtyping without the expected type, kept only if its result converts to the expected type;
  2. subtyping with the expected type;
  3. coercion with the expected type;
  4. coercion without it.
- Attempt 2 is what lets a call with an untyped function argument (`fn x => x`) type-check when only the expected type fixes that type. The coercion attempts cannot check such an argument (R-507).
- P-49 decides the relative order of attempts 1 and 3. Attempts 2 and 4 are a default chosen by a worker, which the curator has not decided (rung-instance-bound decision record, D4).
- An argument of intersection type fixes the parameter at the whole intersection, not at one of its parts.
- On the compiled path, every instance at an intersection type dies when its class loads (R-559). That includes the instance that an intersection-typed argument fixes, and the meet of an unfixed parameter's bound with an unrelated expected type.

**Conditions:** The four-step order applies only where the call has an expected type. The intersection instances type-check, but on the compiled path they fail at load, at run time.

**Consequence:** A worker can rely on the checker never inferring `Bottom` for an unfixed parameter. A worker must not write compiled programs that instantiate a generic at an intersection type: they type-check and then die at class load. Attempts 2 and 4 are not curator-decided, so changing them is an open question and not a breach of a position. Because they are only a worker's default, I would put such a change to the curator rather than treat it as mine.

**Evidence:**
- Gated by `compiler_tests/CoverageReturnInferred` (intersection argument) and `compiler_tests/InferResultOnly*` and `InferContextKeepsFit`.
- The order is read from the list `attempts` in `scala_src/typechecker/impls/Functionals.scala`.
- Detail in `compile-ladder/rung-instance-bound/REPORT.md` sections 1 and 7.

**Could not resolve:**
- "a worker's choice that the curator has not decided": unclear wording, with two readings. Either an earlier worker chose it as a default, or the choice is open to any worker. I read the first.
- "kept when its result converts to it": understood. But it does not say whether attempt 2 is kept on the same condition.
- No test is named for the death of intersection instances at load. Unclear whether it is gated (an `XXX` test) or only recorded in R-559.

## F-137: Under walk, a generic call's static arguments are inferred with coercion, also for the declaration an overloaded call chooses

**Established:**
- Walk infers a generic call's static arguments allowing conversion. For an overloaded call it first chooses the declaration, then instantiates it.
- This implements two of the curator's decisions:
  - P-74: mixed integer widths take the narrowest common coercion target.
  - P-46: choose the declaration first, then instantiate. So a conversion never changes which declaration runs when one already fits, except a numeral's own conversion.
- A "lone" type parameter takes the narrowest candidate that admits every argument. The candidates are the arguments' run-time types, their coercion targets and the parameter's bounds. Examples:
  - `ZZ32` with `ZZ64` gives `ZZ64`.
  - `ZZ64` with `RR64` gives the declared bound, because a `ZZ64` goes into `RR64` only when the conversion is written out (P-74).
- If no candidate is narrowest, the parameter takes its bound or the arguments' join, as F-141 says.
- As in F-73, a parameter fixed through `Box[\T\]` by another argument lets a narrower argument convert at a plain `T`.
- Walk uses run-time types. So where a value's static type is wider than its run-time type, walk and the compiled path instantiate differently. This is a deliberate departure under P-59 (R-509).

**Conditions:** The rule does not reach:
- a static argument that only the result type mentions, at a typed binding (R-510);
- a varargs parameter over mixed widths (R-511);
- a tuple parameter over mixed widths (R-1249);
- by reasoning, not measurement: a numeral that fits `ZZ32`, passed alone for a parameter whose bound a `ZZ32` neither extends nor coerces into. Walk reads that numeral as a `ZZ32` (P-76).

**Consequence:** Under walk, a worker can expect mixed-width generic calls to run at the narrowest common type, and container-fixed parameters to convert narrower arguments. A worker must not expect walk and the compiled path to agree where a static type is wider than the value; that difference is deliberate. A worker should not rely on coercion-based inference in the four cases above.

**Evidence:** Gated by `tests/InferCoercionRungK.fss`. Detail in `compile-ladder/rung-inference-walk/REPORT.md` sections 2 and 9. The numeral case is explicitly inference only, not measured.

**Could not resolve:**
- "A lone type parameter": unclear wording, with two readings. It could mean (a) the declaration's only static parameter, or (b) a parameter that stands alone as the whole type of each parameter it appears in, as F-73 puts it. F-141's "a lone one whose bound mentions another static parameter" rules out (a), so I read (b). The entries never define it.
- "a static argument that only the call's result mentions, at a typed binding": understood as a limit. But it does not say what walk does instead: the bound (F-141), Bottom, or a failure.
- The numeral case does not say what happens: a refusal at dispatch, or a wrong instance.
- P-59 and P-76 are not glossed. I inferred P-59 as "walk instantiates from run-time types" and P-76 as "walk reads a numeral that fits as a `ZZ32`", from the surrounding words.

## F-60: Coercions between number types carry a sum's zero and a product's one

**Established:**
- Converting a number type's zero gives the target type's zero, and converting its one gives the target's one. This holds for every coercion between number types, on both paths, because coercion preserves the arithmetic.
- This does not hold for a maximum's identity, which is the type's least element. Coercion does not map one type's least element to another's. `ZZ` and `QQ` have no least element at all.
- The library's generic `BIG MAX` and `BIG MIN` have no identity, so an empty one raises `EmptyReduction`.
- A reduction makes its identity at its own type (P-78), so coercions need no special rule about identities.

**Conditions:** Zero and one only. Maximum and minimum identities are excluded. "Generic" `BIG MAX` and `BIG MIN` only.

**Consequence:**
- A worker can rely on a converted zero or one staying the identity.
- A worker must not rely on a converted least or greatest element being an identity.
- A worker should expect `EmptyReduction` from an empty `BIG MAX` or `BIG MIN`.
- A worker should not add identity rules to coercions.
- No gated test holds the carrying of zero and one, so a change to coercion that broke it would not be caught by the suites.

**Evidence:**
- The carrying of zero and one is derived from the arithmetic that coercion keeps, and was measured once on each path, in the probes of `reviews/max-min-identities-judgement.md` (sections 1 and 2). No gated test.
- `tests/simpleSum` asserts that an empty `BIG MIN` raises `EmptyReduction`.
- An empty `BIG MAX` raised under walk when measured (`reviews/flattening-questions-ways.md`, "Question 1", section 2).

**Could not resolve:**
- "A coercion keeps the arithmetic": unclear wording. I cannot tell whether it claims exact preservation of `+` and `*` (false in general for `ZZ64` to `RR64`, which rounds), or only that a coercion keeps the value. The derivation of zero and one needs only the weaker claim.
- "The library's generic `BIG MAX` and `BIG MIN`": unclear wording, with two readings. "Generic" may mean that non-generic, per-type versions with identities also exist, or it may just describe the only versions.
- P-78: unclear wording. Here it is glossed as "a reduction makes its identity at its own type". In F-285 it is glossed as "a reduction written with generators writes its static argument where nothing at the call fixes the element type". These may be one decision seen two ways, but I cannot tell what P-78 says.
- On which path `tests/simpleSum` runs: I assume walk, since it is in `tests/`. Whether an empty `BIG MAX` raises on the compiled path is not stated.

## F-85: The library's generator, `Condition` and reduction declarations pass the compiled checker through forms the library already uses

**Established:**
- In the interpreter's library, the compiled checker accepts the declarations of the generators, `Condition` and the reductions, including `__bigOperator2`'s fused branch. Each passes through a form the library already uses elsewhere.
- The fused branch is the `typecase` arm that runs a nested big operator through `generate2`. It casts its result to the declared result type `O0` with `cast[\O0\]`. A `typecase` cannot show the type of such an arm, and this cast is the library's device for that case (F-264), used also in `__builtinFactory1`'s `N[\0\]` arm. Without the cast, the checker typed the arm's body as the union `OR(I0,O0)`. With it, the distance stage counts no error at these declarations.
- Each `Condition` method body that calls `cond` writes the call's result type as its static argument, as in `cond[\Maybe[\G\]\]`.
- Who decided what:
  - The repairs of the generator, `Condition` and reduction declarations were the generator-slips rung's own choices, each following a library precedent.
  - The fused branch's cast was the coordinator's call, a default that the curator has not decided.
  - The alternative is to widen the branch's `typecase` pattern to `BigOperator[\I0,O0,I0,L0\]`. That would change when the branch fuses, and it is the curator's to decide.

**Conditions:** The interpreter's library, checked by the compiled checker (the distance stage). No desugaring calls `__bigOperator2`, so only direct calls reach the fused branch.

**Consequence:**
- A worker must keep these forms: the cast, and the written static argument of `cond`.
- A worker must not switch to the widened `typecase` pattern without the curator.
- A worker can reuse `cast[\T\]` for an arm whose type a `typecase` cannot show.
- A regression would show as errors in the distance stage, or as failures of the two tests.

**Evidence:**
- The distance stage, and `tests/GeneratorDeclarations.fss` and `tests/NestedReductionFusion.fss`. Both tests call `__bigOperator2` directly and run its fused branch.
- Detail in `compile-ladder/rung-generator-slips/REPORT.md` sections 5 and 8, and `compile-ladder/rung-body-arguments/REPORT.md` sections 3 and 9.

**Could not resolve:**
- "fuses", "fused branch": a language/library concept I lack. The entry defines the fused branch as the arm that runs a nested big operator through `generate2`, which is enough to read it. What fusion means for the run (one traversal instead of two?) is not in the skill.
- `I0`, `O0`, `L0`: these static parameters of `__bigOperator2` are not explained. I read `O0` as the declared result type, from the entry; `I0` and `L0` I could not place.
- "the generator ... declarations": unclear wording. The entry does not list which generator declarations (which traits or methods) are covered.
- "the coordinator's call, at a default that the curator has not decided": clear enough. I read it as an open question that the record holds for the curator.

## F-285: The library writes the static argument of every clause form of an F-bounded big operator, and of every list comprehension, in the fourteen components the distance checks

**Established:**
- In the fourteen components that the distance stage checks, the interpreter's library writes the static argument explicitly in two kinds of site:
  - every generator form (as I read "clause form") of a big operator whose bound names its own parameter, as `SUM`'s does;
  - every list comprehension.
- This follows P-78.
- The only clause forms left without a written argument are of two kinds:
  - big operators with a plain bound (`BIG ||`, `BIG AND`, `BIG OR`), which the checker instantiates at their bound;
  - `BIG LEXICO`, which has no static parameter.

  So the distance holds no site of an unwritten argument.
- The checker can now infer such arguments itself (F-364), but the library's sites stay written.
- Under walk, the written comprehension makes `List`'s strided subscript return a `List[\E\]`. `PureList`'s strided subscript also writes it, and also returns a `List[\E\]`.
- On the compiled path with the one library, the checker refuses a pure list's range subscript, strided or not (R-1159).

**Conditions:** Only the fourteen distance-checked components. Only F-bounded big operators and list comprehensions.

**Consequence:**
- A worker adding such a big operator or list comprehension to those components should write its static argument, as `library.md` also says: "In the library, write it, as its own sites do".
- A worker must not remove the written arguments even though the checker can infer them.
- A worker must not expect a compiled pure-list range subscript to type-check.

**Evidence:** The distance stage (`explorations/coordinator/tools/distance/run.sh`, its typecheck kind 0), and these tests:
- `tests/WrittenReductionArgumentsWalk`
- `tests/NestedReductionFusion`
- `tests/PureListStridedSubscriptWalk`
- `tests/PureListStridedSubscriptObjectsWalk`

Detail in `compile-ladder/rung-body-arguments/REPORT.md` sections 3, 5, 7 and 9.

**Could not resolve:**
- "clause form": a language concept I lack, not in the skill. I read it as a big operator or comprehension written with generator clauses (`SUM[i <- ...] e`), as opposed to a plain call. F-141's "a clause form that writes no static argument" and SKILL.md's rule for "a reduction or a comprehension without static arguments" support that reading, but it is a guess.
- "its typecheck kind 0": unclear wording, and not in the skill. I cannot tell what a "kind" of the distance stage is, or what kind 0 selects.
- "the distance holds no site": unclear wording. I read "distance" as the code that the distance stage checks.
- "every list comprehension" against P-78's "where nothing at the call fixes the element type": unclear wording, with two readings. Either every list comprehension is written, or only those where nothing fixes the type.
- P-78 has two different glosses (see F-60).
- "`PureList`'s strided subscript ... answers a `List[\E\]`" and not a `PureList[\E\]`: I cannot tell whether this is intended or a recorded oddity.
- "strided subscript": a language concept that is not in the skill. I read it as a subscript by a range with a step.

## F-141: Under walk, a type parameter that nothing fixes takes its declared bound

**Established:**
- Under walk, a type parameter that nothing at a call fixes takes its declared bound. This implements P-48.
- **No narrowest candidate (F-137).** A lone type parameter takes its bound if every argument is below the bound. Otherwise it takes the arguments' join.
- **Contravariant only.** A type parameter that the declared parameter types mention only in function domains, an odd number of arrows deep and never inside a static argument (as `T` in `g: T -> ZZ32`), gets only upper bounds from the arguments. If nothing bounds it from below, it takes the meet of its declared bound and those upper bounds.
- **Self-referential bound.** A parameter whose bound mentions itself stays open (F-143). Every value passes it.
- **Clause form without a static argument.** It follows its own rule (F-228). SKILL.md gives that rule: the declared type of its value, else the join of the elements' run-time types.
- **Two workers' defaults** from the walk-instance rung's decision record:
  - (D3) A parameter that only another fixed parameter's bound mentions takes that parameter's instance: `ap[\T, A extends T\](a: A)` gives `T` the type of `a`. This is deliberate, and recorded as R-592.
  - (D5) A lone parameter whose bound mentions another static parameter counts the arguments' supertypes among its candidates. So it takes their narrowest common supertype, never its bound.

**Conditions:** Walk only. Open defects, each with an expected-failure test:
- R-591: two bounds that walk cannot meet;
- R-612: an upper-only bound that mentions another static parameter, which still gets `BottomType`;
- R-616: two upper bounds from two function arguments that walk cannot meet;
- R-587: a parameter fixed only by the result of a function expression with no declared return type, which gets `BottomType`;
- R-589: a generic skipped at dispatch when its arguments have several minimal common supertypes. Its repair would change which declaration runs, so it is the curator's to decide.

**Consequence:**
- Under walk, a worker can expect an unfixed parameter to take its bound, and a contravariant-only parameter to take a meet.
- A worker should avoid, or expect failure in, the five defect cases.
- A worker must not repair R-589 without the curator.
- D3 and D5 are defaults, not curator decisions.

**Evidence:** Gated by `tests/Infer*Walk.fss`. Detail in `compile-ladder/rung-walk-instance/REPORT.md` section 2 and its `decision-record.md` section 2, and `compile-ladder/rung-walk-meet/REPORT.md` section 1.

**Could not resolve:**
- "lone type parameter" (see F-137): unclear wording. I read it as a parameter that is the whole type of each parameter it appears in.
- "workers' choices, defaults of the walk-instance rung's decision record": unclear wording. I read it as "chosen by a worker and not decided by the curator", by analogy with F-78. The entry does not say the curator has not decided them.
- "deliberate, R-592": unclear wording. A deliberate choice that has a ledger row reads oddly, and I cannot tell whether R-592 records a defect or the departure from P-48.
- "where some argument is not [below the bound]": I read this as possible only because walk does no static check, so an ill-typed call can reach it. This is not stated.
- "a generic passed over at dispatch": understood as dispatch not considering the generic declaration applicable.

## F-271: The POPL 2019 paper gives the rule that an unfixed type parameter takes the intersection of its upper bounds

**Established:**
- The type group's POPL 2019 paper states the same instance rule as P-48: a type parameter that the call's arguments do not fix takes the intersection of its upper bounds.
- The paper's soundness proof does not cover the library's F-bounded big operators, such as `SUM` and `BIG MAX`. Its calculus allows no method type parameter in an upper bound.
- The calculus also leaves out top-level functions, functional methods, closed types (`comprises`), nominal exclusion (`excludes`) and modularity.
- The paper is later than both the specification and the team's unfinished restart of it in `Documentation/Specification/` (F-166).

**Conditions:** The proof's guarantee is limited to the calculus's features. P-48 applied to F-bounded big operators, or to the left-out features, has no proof from the paper.

**Consequence:** A worker can cite the paper as support for P-48. It is one of the type group's late positions, which weigh more than the specification's earlier text (`exploring.md`). A worker must not cite its soundness proof for `SUM`, `BIG MAX`, top-level functions, functional methods, `comprises`, `excludes` or modules.

**Evidence:**
- The paper's extract, `research/extracts/ParkPOPL2019-extract.md`, sections 1, 6 and 8.
- The check of the curator's decisions against the paper, `reviews/decisions-review/popl-recheck.md`.

**Could not resolve:** Nothing blocking. "F-bounded" is not in the skill, but it is the standard type-theory term: a bound that mentions the parameter itself, as `T extends AdditiveGroup[\T\]`. I read it so.
