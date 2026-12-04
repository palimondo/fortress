# Cold read 2: the `comprises` chunk

Read: `clean.txt` (24 entries, all facts), with `CLAUDE.md`, the `fortress-repo` skill's `SKILL.md`, and these references for terms: `compiler.md` (count stage, distance stage, prelude, the `comprises`/`where` and Return Type notes), `interpreter.md` (walk's load checks), `tests-writing.md` (gated, green, red, `XXX` test), `specification.md` (Working Draft, restart's Types chapter), `exploring.md` (the exclusion rule, the patents), `records.md` (ledger rows with `?`).

Terms used across the chunk and how I read them:

- "builds P-N": the fact is the built state of position P-N. Never defined; readable from use.
- "R-?1" to "R-?5": rows with no number yet (`records.md` writes `?` in a new row's number cell). The entries never say so, and a worker cannot look these rows up.
- "by reading", "(read)", "inferred": established by reading code or text, not by a run.
- "the one library", "walk", "compiled path", "count stage", "distance stage", "the compiler's prelude", "switch-over", "gated", "`XXX` test": as the skill defines them.
- "route A", "route C", "the forest rule", "the specialisation hole": defined only inside F-45 and F-46, and "route A" only by inference (the flat tower that keeps the exclusion rule).

A pattern that blocks a reader across entries: the skill defines an `XXX` test as an expected failure that asserts the specification's answer and fails today, red once the defect is fixed. Several entries gate a correct refusal with an `XXX` compiled test (F-48 `XXXNatExcludeChecker`, F-250 `XXXWhereBoundFunctionCall`, F-251 `XXXOpenTypeEscapeChecker` and the rest, F-255 `XXXCondExtend*`, F-256 `XXXWhere*`). `tests-writing.md` line 77 suggests why (in a compiled folder any compile exception of an `XXX` component counts as expected), but no entry says that these tests pin a correct behaviour rather than record a defect.

---

## F-21: the Working Draft's bare `Nothing`

**Established:** The February 2011 draft's `Nothing`, a single non-generic object meant to be the empty `Maybe` for every element type `T`, cannot be compiled or run on either path.
**Conditions:** As written it stops at a syntax error at `excludes`, since an object may not have an `excludes` clause. With that clause removed, both paths stop with `T is undefined` at the `T` in `extends Maybe[\T\]`: a `where`-clause variable is not bound in an `extends` clause. The specification now bars this too (F-167), and refuses the form anyway under instantiation exclusion, marking it "Not allowed" beside the parametric `Nothing[\T\]` that the interpreter's library uses.
**Consequence:** Do not try to restore the bare `Nothing`. Use the parametric `Nothing[\T\]`. P-90 defers the bare form.
**Evidence:** Measured, `reviews/spec-refused-examples.md` E4; the draft's text in `Specification-1.0-frozen/basic-lib/convenience.tex`; detail in `compile-ladder/rung-maybe/REPORT.md` section 5.
**Could not resolve:**
- "P-90 leaves the bare `Nothing` to future work that waits for such `where` clauses": unclear wording. The same entry says the specification now bars a `where`-clause variable from an `extends` clause and refuses the form by instantiation exclusion. So what would the future work wait for? Either a later change to the specification, or `where` clauses that bind a variable elsewhere. I cannot tell which, or whether the future work can happen at all under the current specification.

## F-29: walk's load check of `comprises` clauses

**Established:** When walk loads a program, it refuses a trait or object that extends a closed trait (one with a `comprises` clause) declared in the program's main component, if the clause does not allow that extender. Allowed means allowed by the specification's reading (F-171).
**Conditions:** The check reads every trait and object of every component, the library's included, as a possible extender, but checks only clauses declared in the main component. It reads a listed type's `where`-clause size as any size, the same size at each place it occurs; at a call, walk binds the argument's actual size. Limits: it ignores clauses declared outside the main component (R-551), the `extends` clause of an object expression (R-597), and it does not check that each listed type extends the trait at every instantiation (R-598).
**Consequence:** Do not extend the check to the library's clauses yet. Such a check would refuse every program that imports `Reflect` (R-595), and the team's tests and demos whose objects extend `Exception` directly (R-596). The repairs of those two rows must land first.
**Evidence:** Gated by `tests/ComprisesUnlistedExtender`, `ComprisesGenericChildUnlistedExtender`, `NatOpenWalk`, `NatOpenUnlistedExtender`, and by the `XXX` tests of R-487, R-551, R-597 and R-598, which stay green while walk still loads those programs. Detail: `compile-ladder/rung-walk-load-check/REPORT.md` section 5; sizes, `compile-ladder/rung-size-expressions/REPORT.md` section 1.
**Could not resolve:**
- "each row's repair, the curator's, comes before such a check": unclear wording. It could mean the curator has chosen each repair, or that each repair waits for the curator's decision. A worker cannot tell whether the repairs are ready to build.
- "the `XXX` tests of R-487 … R-551, R-597 and R-598": the tests are named by ledger row, not by file, so the entry does not say where they are.
- The parenthesis on R-487 ("a program's type below the library's generic subtrait `Integral` of the closed `AnyIntegral`, R-551's case under walk") took two reads. I read it as: R-487's compiled-checker hole is, under walk, an instance of R-551 (a library clause that walk does not read).

## F-44: the compiled checker enforces the multiple instantiation exclusion rule

**Established:** The compiled checker refuses any type that extends two different instantiations of one generic trait. Two other parts depend on this. First, the checker's Return Type Rule: with the exclusion rule relaxed alone, a program passes the checker and dies with `IncompatibleClassChangeError`. Second, the JVM type mapping: because no type's supertypes name one generic at two static arguments, each instantiation's class can carry the subtype relations as Java ones. Walk enforces no exclusion: it accepts such a type, and its overloading check does not treat the two instantiations as excluding (R-416).
**Conditions:** The kinds of static argument compared are in F-48. P-43 keeps the rule. Beyond the flat number tower, the one library meets the rule through three changes: `TotalComparison` extends `Comparison` and `StandardMinMax[\TotalComparison\]` instead of `StandardTotalOrder[\TotalComparison\]`; `AnyMaybe` extends only `AnyUniqueItem`, no longer also `Equality[\AnyMaybe\]`; `andCondCombine` picks `andRelCond` by a `typecase` instead of a second `ANDCOND`.
**Consequence:** Do not relax the rule, and do not write library types that extend two instantiations. Under walk, a program's `p1 ANDCOND p2` of two relational predicates is no longer itself a relational predicate (R-458). The distance (stage) shows no exclusion error (F-53).
**Evidence:** A probe the tree no longer holds, `reviews/multiple-instantiation-exclusion.md` sections 1 to 3. `Papers/Implementation/TypeMapping.tex`, "Instantiated (invariant) generic types", read. `Library/FortressLibrary.fsi` and `.fss`.
**Could not resolve:**
- "relational predicate", `ANDCOND`, `andRelCond`, "a second `ANDCOND`": a library concept I lack and could not find in the skill. I cannot tell what the second `ANDCOND` was declared at, or why it broke the rule.
- "The distance holds no exclusion error": "the distance" is not defined; I read it as the distance stage's table (`compiler.md`). Unclear wording.
- Why "under walk" only for R-458: presumably because the compiled path still uses its prelude by default, but the entry does not say so.

## F-45: without the exclusion rule, dispatchers would need the call site's static arguments

**Established:** If the exclusion rule were dropped, each generated dispatch method would have to call its generic overloads at the static arguments of the call site, not at static arguments read from the run-time value. The class loader already passes a generic dispatcher the call site's static arguments. A call at the dispatcher's static arguments is built for template dispatchers (F-136), but by reading not for one with an `opr` or `nat` static parameter. No published work settles run-time dispatch for a value that belongs to two instantiations of one generic. The team's 2012 patents allow one exception, the forest rule: a self-typed generic (one that comprises exactly its parameter) may be extended at several instantiations along one chain of subtypes. The forest rule alone leaves a specialisation hole. A specialised declaration at one level of the chain also runs for a value at a narrower level, and returns its own level's type where the caller expects the narrower type. Under a shadow checker that implements the forest rule (a patched copy that never landed), such a program dies with `IncompatibleClassChangeError`. The tree's checker refuses it.
**Conditions:** Holds on the compiled path. The `opr`/`nat` limit is by reading only.
**Consequence:** Any route that drops the exclusion rule needs the call-site fix in every dispatcher. The forest rule alone is unsound; route C adds a return-type rule that closes the hole (F-46).
**Evidence:** `reviews/mie-probes/scope-call-site-dispatch.md` section 3; `compile-ladder/rung-generic-runtime/REPORT.md` section 9; `reviews/mie-probes/literature.md`; `reviews/mie-probes/patents-forest-rule.md` sections 1 and 3.
**Could not resolve:**
- "template dispatchers": not defined. I read it as a dispatcher that is itself compiled as a template class, that is, the dispatcher of a generic name.
- "its generic arms": I read "arms" as the dispatcher's generic overloads. This is jargon, but readable.
- "Route C": named here before F-46 defines it.

## F-46: route C closes the specialisation hole, but a nested tower needs more

**Established:** Route C is the patents' forest rule plus a return-type rule checked at every level of the chain. It closes F-45's hole. Moving back to a nested number tower under route C would take more than a checker change. Route A flattened the tower (P-43). On a library copy without the `DistributesOver` markers of `SumReduction` and `ProdReduction`, a route-C shadow checker refused 25 pairs at 21 of the nested tower's declarations: specialisations that a lower level does not cover. Completing the tower needs seven more declarations and treating `Integral[\ZZ32\]` as the same type as `ZZ32`. The patents' `comprises T` on self-typed traits would license that identification, but it overflows the checker's stack (in the mutual recursion of `Formula.tImplies` and `primImp` through `TypeAnalyzer.excludes`, code the tree shares). R-803 records the same recursion under another probe's checker; no known program reaches it on the tree's checker.
**Conditions:** Measured on probe copies of the checker, not the tree's. A separate hierarchy check could enforce the identification instead; none exists.
**Consequence:** Leaving route A for route C needs all of these: the tower nested again; the call-site fix in every dispatcher (F-136); a code-generator method for each middle level of a chain (without it, by the error text, such a chain dies with `AbstractMethodError`); walk to accept the specialised pairs without overflowing on `comprises T`; and, for the identification, a way past the checker's overflow, or the hierarchy check.
**Evidence:** `reviews/mie-probes/route-c-experiment.md` sections 2 to 5.
**Could not resolve:**
- "run on a library copy without the `DistributesOver` markers": unclear wording. The entry does not say why the markers were removed. Was it needed for route C to run at all? Are the 25 refusals therefore a lower bound? Would route C also need to drop or change them?
- "by the error text": I read it as the missing method being inferred from the `AbstractMethodError` message, not from a run with the method added.
- "route A": never defined; inferred as the flat tower that keeps the exclusion rule (P-43).

## F-47: the exclusion rule refuses some of the specification's own examples

**Established:** Examples E1 to E10 of the specification break the exclusion rule. Among them are three `where`-clause examples, the Working Draft's `Nothing`, the nested number tower and `RationalQuantity`. The three `where`-clause examples fail earlier on both paths, at name resolution (`T is undefined`). Two alternative shapes run on both paths as user programs that declare their own types: a parametric object with a factory (`object Empty[\T\]` with `emptyList[\E\]()`), and a widening function (`widen[\T, S extends T\](c: C[\S\]): C[\T\]`). A marker object with a `coerce` in the generic trait (`AltEmptyCoerce` in `SList[\T\]`) also runs compiled. Walk applies such a coercion since R-389's fix, but that is inferred: the probe ran before the fix, and the fix's test uses a different form.
**Conditions:** The library's `Nothing[\String\]` does not run on the compiled prelude (R-331, F-167). The 2012 `covariant` keyword passes the compiled checker and dies at run time (R-404). The checker refuses `coerce[\S extends T\](c: C[\S\])`, a coercion between two instantiations with its own static parameter, as a cyclic hierarchy (R-?1). By inference from the forest rule, route C would rescue only the tower (E5) and the algebra of the root `Object` (E7). It would not rescue the `where`-clause examples, `Nothing`, or E8 (the internal appendix's "Disjunctive Constraints").
**Consequence:** Where a specification example is refused, write it as a parametric object with a factory or as a widening function. Do not use `covariant`, or a coercion with its own static parameter between instantiations.
**Evidence:** `reviews/spec-refused-examples.md`, "What was found"; `tests/CoercionGenericTraitRungC.fss` (R-389's test).
**Could not resolve:**
- The 2012 `covariant` keyword: a language concept I lack. The skill says generics are invariant and names no such keyword.
- "R-?1": a row with no number; it cannot be looked up.
- `AltEmptyCoerce` and `SList[\T\]`: no file is named. I take them to be in the probe's programs under "the same note".
- "the internal appendix": I read it as the Internal Document appendix (`exploring.md`). This is a mild ambiguity.

## F-48: what the compiled checker's exclusion rule compares

**Established:** The checker's exclusion test compares type arguments. It compares sizes only when both are literals. Two `bool` arguments never count as excluding (R-406), and neither does a static parameter beside another argument (R-414). Two different literal sizes do exclude: `object V extends { Vec[\3\], Vec[\4\] }` is refused with "Types Vec[\3\] and Vec[\4\] exclude each other".
**Conditions:** The compiled checker only. Size expressions that are not literals are not compared.
**Consequence:** A type that extends two instantiations differing only in a `bool` argument, or in a static parameter, passes the checker though the rule forbids it. A worker must not rely on the checker to catch these cases.
**Evidence:** Gated by `compiler_tests/XXXNatExcludeChecker` (the two-literal refusal). Code: `TypeAnalyzer.checkP`, local `cP`, with the team's "Todo: Handle bool args". Detail: `reviews/spec-refused-examples-judgement.md` section 6.
**Could not resolve:**
- "a static parameter beside another argument": I read it, from F-167, as one instantiation whose argument is the object's own static parameter, beside another instantiation. Readable only with F-167.
- `XXXNatExcludeChecker` gates a correct refusal under an `XXX` name (see the cross-entry note above).

## F-62: `AnyIntegral`'s `comprises` clause, the tower closure

**Established:** The live clause, `AnyIntegral comprises { ZZ32, ZZ64, ZZ, NN32, NN64 }`, passes the compiled checker under the specification's reading. The checker admits the unlisted generic subtrait `Integral[\I\]` by F-72's rule, which the current specification states (F-171) and the frozen 1.0 draft refuses. This builds P-44. The team's own spelling, `comprises Integral[\I\] where [\I\]`, stays a comment (P-44). As written it is ill-formed: `where [\I\]` binds `I` without the bound `I extends Integral[\I\]` that `Integral` requires, and the checker says so correctly. The front end refuses it even earlier, on a trait that declares a coercion (R-831). With the bound added, the checker finds 0 errors in every api of the one library. But the `FortressLibrary` component's overloading and export checks run out of memory at the stages' 4 GB heap (in `TypeAnalyzer.ancestors`), and finish clean at 11 GB.
**Conditions:** Walk does not read this clause, since it is outside the main component (R-551). The message and the memory were measured by a probe only. No test checks either, since neither alternative clause is live.
**Consequence:** Keep the listed clause. Moving to the team's `where` form needs R-831 fixed (the probe has a fix in `CoercionLifter`) and the memory problem solved. Of the team's commented `comprises … where` clauses, only `AnyList`'s is built (P-151).
**Evidence:** `compile-ladder/rung-comprises-checker/REPORT.md` section 4; `perf-probes/anyintegral-comprises-where/REPORT.md` sections 1 and 5.
**Could not resolve:**
- "It builds P-44": jargon. I read it as "this is P-44 as built".
- "the stages' 4 GB heap": I read it as the count stage's and distance stage's heap. This is a mild inference.

## F-64: an api's types under a `comprises` clause with `...`

**Established:** When the compiled checker checks an api, it refuses every type that extends a trait whose `comprises` clause contains `...`, listed or not. Refusing a listed type is a defect (R-354). Components are not affected. The specification allows `...` in an api's clause and allows an extender that the clause lists. Only a draft note refuses the api's own declaration of an extender, and release builds omit draft notes.
**Conditions:** Only when an api is checked.
**Consequence:** A fix that stops refusing listed types will turn `compiler_tests/XXX3q` and `XXX10p` red, so they must be updated with it.
**Evidence:** `Specification/basic/traits.tex`, "Trait Declarations"; the two tests; `compile-ladder/rung-library-defects/REPORT.md`, "Defects and their homes".
**Could not resolve:**
- `...` in a `comprises` clause: a language concept I lack and could not find in the skill. I guess it marks the clause as open in the api, its remaining types given in the component, but the entry does not say.
- Whether the refusal of an unlisted extender in an api is correct or also a defect. The entry says only that the refusal of a listed one is a defect.

## F-70: static arguments at a dotted method call are checked against bounds

**Established:** At a dotted call such as `x.m[\A\](…)`, the compiled checker substitutes the written static arguments into each parameter's bound and refuses the call, "No such method", if an argument misses its bound. At a top-level function call it only matches kinds (R-470).
**Conditions:** Compiled checker; dotted calls only.
**Consequence:** Do not rely on bound checking of written static arguments at top-level calls.
**Evidence:** Gated by `compiler_tests/MethodStaticArgsBoundNamesOther*` (acceptance). The refusal is shown by a probe only, `compile-ladder/rung-checker-contexts/REPORT.md` section 6, with no test. Detail: same report, section 1.
**Could not resolve:** Nothing.

## F-72: a generic subtrait may extend a closed trait unlisted

**Established:** The compiled checker lets an unlisted generic subtrait extend a closed trait if the trait table knows at least one type that immediately extends the subtrait, and every such type is below a listed type. This follows the team's 2012 texts (Luchangco's Types chapter, Welterweight) and builds P-44. The refusal under `...` of F-64 is unchanged.
**Conditions:** Only extenders known in the closed trait's own compilation unit are seen, so a type in another unit below the subtrait escapes the check (R-487, the hole that P-44 leaves). The verdict changes if the extender renames its type variable (R-489). Extenders are found by the simple text of the trait's name (R-490).
**Consequence:** Do not count on the checker to catch an extender in another unit, and expect name-sensitive results.
**Evidence:** Gated by `compiler_tests/ComprisesGenericSubtrait`. Detail: `compile-ladder/rung-comprises-checker/REPORT.md` section 6.
**Could not resolve:**
- R-487 is described two ways. Here it is "a type in another unit below a generic subtrait escapes it". In F-171 it is "it checks only the closed trait's immediate subtypes". Both may be true of one row, but a reader cannot tell which limit R-487 records, or whether "immediately extends" here is a second limit.
- "Welterweight": a calculus I do not know. A name only, so it does not block.

## F-94: a memo on the trait table

**Established:** A memo (I read it as a memoisation cache) on the compiled checker's trait table keeps the count stage within a 900-second limit (R-688).
**Conditions:** Not stated.
**Consequence:** Do not remove the memo. Beyond that, the entry gives a worker nothing to act on.
**Evidence:** `compile-ladder/rung-array-bound/REPORT.md` sections 1 and 9.
**Could not resolve:**
- "the 900-second limit": unclear wording. `compiler.md` says the count stage takes 80 to 180 seconds and names no 900-second limit. Whose limit is this: a timeout of the stage script, of the gate, or of the Bash tool?
- "A memo on the trait table": which code holds the memo, and what it caches, is not said. No test is named, so a regression would show only as a slow stage.
- What R-688 records: the slowness, or the memo's own defect.

## F-225: the type of `self` in a self-typed trait

**Established:** A self-typed trait is `C[\X\]` whose parameter `X extends C[\X\]`. Inside its method bodies, the compiled checker types `self` as `C[\X\] & X`, read from the F-bound, where the trait has no `comprises` clause or one that lists only `...`. In a trait whose `comprises` clause lists types, `self` in bodies is the trait met with the union of those types. In both cases, method signatures keep `self` at the plain trait type `C[\X\]`. There are two exceptions. The overloading check's exclusion test reads the meet (F-277). The Return Type check of a dotted method redeclared below the trait reads it too, which departs from P-146 and P-157 (R-1094): it refuses an object's dotted method that redeclares the trait's method at the same parameter types with a narrower return type, though a getter redeclared so compiles (F-394). The checker refuses an extender at another type (`object Bad extends Integral[\ZZ32\]`). It accepts a trait whose own parameter is bounded by the self-typed trait and which extends it at that parameter (the `Containment` mixins). This builds P-146.
**Conditions:** The listed-types reading is a batch plan's choice, not P-146, which names only self-typed traits. The `Containment` acceptance is the coordinator's choice. Every self-typed body of the library checks except `Integral`'s `numerator`, which each integer type declares instead. Walk has no such rule and loads what the checker refuses. The compiler's prelude spells the self type `comprises T` on `StandardTotalOrder` and `Equality`. That spelling does not bind the one library, per Naden's text and Steele's message on `655e65d53`.
**Consequence:** Make every extender of `C[\A\]` an `A`. Do not narrow the return type of a dotted method redeclared from a self-typed trait in an object (R-1094). Do not follow the prelude's `comprises T` spelling in the one library. For casts at run time see F-377; for default bodies calling a method on the self-type parameter see F-385.
**Evidence:** Gated by `compiler_tests/SelfType*` and `XXXSelfType*`. `Papers/Types/journal/justificationOfRTR.tex`, "Exception for selfless types". Detail: `compile-ladder/rung-self-type/REPORT.md` sections 1, 2, 4, 7; `compile-ladder/rung-self-type-exclusion/REPORT.md` section 1.
**Could not resolve:**
- "met with": I read it as intersection (meet, `&`). This is jargon, not defined, but consistent.
- "the coordinator's choice" and "the choice of a batch's plan": the entry marks these as not the curator's decisions. It does not say whether a worker may treat them as settled or must raise them. This is unclear status rather than unclear wording.
- When a self-typed trait also has a `comprises` clause that lists types, I read the listed-types reading as the one that applies. The entry implies this ("where it has no `comprises` clause") but does not say it.

## F-227: closed traits inside intersections

**Established:** In an intersection, the compiled checker replaces a closed trait by those of its listed types that no other conjunct excludes. It does so only when that other, excluding conjunct names no type variable or inference variable, so `K ∩ R[\T\]` stays as written. Below a union, an inference variable takes the whole union as one upper bound, and a type variable is tried through its bound as well as against each member. As a result, a call through a parameter bounded by a closed trait and by a bound that excludes one of its listed types checks. A generic declaration so bounded is a valid overloading beside a declaration on the closed trait.
**Conditions:** A call whose argument's type only carries the parameter (`Box[\T\]`), under a ground second bound, stays refused (R-712). The checker accepts the overloading on a question that Appendix I lists as unsettled; walk refuses it at load (F-277; R-713, whose rightness is open). No library bound now pairs a closed trait with another conjunct, since `Number` has no `comprises` clause (F-151). So the array family no longer meets this case.
**Consequence:** Assert neither path's answer on R-713's pair in a test (`interpreter.md` says so too).
**Evidence:** Code `normConjunct` and `pSubInner` in `scala_src/types/TypeAnalyzer.scala`. Gated by `compiler_tests/OverloadTwoBoundsClosed*`, `*TwoBoundsClosedTrait`, `*TwoGroundBounds*ClosedTrait`. Detail: `compile-ladder/rung-checker-bounds/REPORT.md` sections 1 and 6; `compile-ladder/rung-array-bound/REPORT.md` sections 1 and 9.
**Could not resolve:**
- The first sentence and the "So …" sentence pull two ways. The first says no replacement happens when the excluding conjunct names a type variable (`K ∩ R[\T\]` stays). The "So" sentence says a call through a parameter bounded by a closed trait and an excluding bound checks. The example in `interpreter.md` is `T extends { K, R[\T\] }`, which names `T`. I cannot tell whether that case checks through the replacement or through the union rules, or which kinds of second bound the "So" covers. Unclear wording.
- "A call whose argument's type only carries the parameter, `Box[\T\]`, under a ground second bound": I cannot reconstruct the program shape. Whose parameter is it, and which bound is "ground"? Unclear wording.

## F-250: a `where` clause's trait constraint as a bound

**Established:** Inside a declaration, the compiled checker treats a `where`-clause constraint `X extends B` as a bound of `X`. A constraint on the declaration's own static parameter is added to that parameter's bound in the declaration's function type (its arrow), so calls are checked against it. A method's constraint on its trait's or object's static parameter bounds that parameter in the method body. A call that breaks a function's own constraint is refused (`g("s")`).
**Conditions:** A static argument written at a top-level call is not checked against the bound, so `g[\String\]("s")` is accepted (R-470). The other places where constraints are read, and their limits, are in F-256. Library edits that landed with this reading are F-242's (the generic `distribute`, and `where` conditions on `SumReduction`'s `distribute` for `MAX` and `MIN`) and F-85's (`cast[\T\](0)` and `cast[\T\](1)` fallbacks for `additiveIdentity` and `multiplicativeIdentity`, and `embiggen` typed `BigReduction[\T,T\]`).
**Consequence:** A worker may write `where` trait constraints and expect them enforced at inferred calls and inside bodies, but not at a top-level call with written static arguments.
**Evidence:** `compiler_tests/WhereBoundMethodChecker`, `compiler_tests/XXXWhereBoundFunctionCall`. Detail: `compile-ladder/rung-library-distribute/REPORT.md` section 1.
**Could not resolve:** Nothing beyond the `XXX` naming of a correct refusal (see the cross-entry note).

## F-251: opening a type `where`-clause variable of a `comprises` clause

**Established:** To open a variable is to give it a fresh type of its own for one call. The compiled checker does this for a type variable bound by a `comprises` clause's `where` (as `Box[\E\] where [\E\]`), as it already does for sizes (F-146). The fresh type is bounded by the binding's bound and the clause's constraints (F-256). It is refused where another declared type is expected, two values get two fresh types, and the shape of Amin and Tate's 2016 unsoundness example is refused. Outside the trait, a functional method of such a trait is read as a method of the trait type (`TypeAnalyzer.selfComprised`). The library's `AnyList` now has `comprises { List[\E\] } where [\E\]`, once a comment, and its `||` checks through the opened type.
**Conditions:** The trait is not opened where the checker reaches it as a parent (R-752). `AnyList`'s `addLeft` and `addRight` stay in `AnyList`, though P-151 moves them into `List` (R-799). Walk binds the variable as a symbolic type at load, and `AnyList`'s element types under walk did not change.
**Consequence:** P-151 is not complete: moving `addLeft` and `addRight` into `List` remains.
**Evidence:** `compiler_tests/OpenTypeChecker`, `XXXOpenTypeEscapeChecker`, `XXXOpenTypeTwoChecker`, `XXXOpenTypeBoundEvidenceChecker`, `ComprisesWhereFunctionalMethodChecker`; `tests/OpenTypeWalk`, `AnyListElementTypeWalk`. Detail: `compile-ladder/rung-anylist-comprises/REPORT.md`; `perf-probes/where-clauses/REPORT.md` B.1 and B.6.
**Could not resolve:**
- "the shape of Amin and Tate's 2016 unsoundness example": a concept I lack. The paper and its example are not in the skill, so I cannot tell what program shape is refused.
- "where it reaches it as a parent (R-752)": `compiler.md` describes R-752 instead as "none for an extender that the clause does not list". These may be the same case, but the entry alone does not let me tell.

## F-255: conditional extension in the compiled checker

**Established:** A trait or object can extend a type under a `where` clause that binds no variable and holds only trait constraints. It is then a subtype of that type exactly where the constraints hold. The checker checks the `extends` entry, an object's value parameters and every member with the constraints assumed. It checks the static parameters, the declaration's own `where`, `excludes`, `comprises` and other `extends` entries without them. A `where` clause that binds a variable, or holds a constraint that is not a trait constraint, is read as before: the parent holds at every instance.
**Conditions:** The disambiguator drops every trait's and object's `throws` clause and contract, so these are never checked (R-781). A member checked under the condition stays callable where the condition fails (R-773). Walk and the compiled run time treat the extension as unconditional (R-774). The checker's other readers of `extends` ignore the condition, with no effect on the library so far (R-?2). Those that go through parents (`TypeAnalyzer.ancestors`) see a conditional parent at no instance. Those that read the clause directly (`TypeAnalyzer.excludesClause`) see it at every instance. In the library, `List` extends `LexicographicOrder[\List[\E\],E\]` only where `E extends StandardTotalOrder[\E\]`. Its `ZeroIndexed[\E\]` entry and its element-wise `opr =` are outside the condition.
**Consequence:** Do not rely on the condition at run time or under walk, or to block calls of members.
**Evidence:** `compiler_tests/CondExtendChecker`, `XXXCondExtendRefuseChecker`, `XXXCondExtendUnconditionalEntryChecker`, `XXXCondExtendExcludesChecker`, `XXXCondExtendComprisesChecker`, `XXXCondExtendParamBoundChecker`, `XXXCondExtendExcludesWhereChecker`, `CondExtendInheritedMember`, `tests/XXXConditionalExtensionTypeTestWalk`; `Library/List.fss`. Detail: `compile-ladder/rung-checker-conditional-extension/REPORT.md` sections 1, 6, 10.
**Could not resolve:**
- "R-?2": a row with no number.
- "ignore the condition", followed by two different results (no instance, every instance): the wording first says "ignore" and then gives two readings. The colon explains them, but "ignore" alone could be read as "treat as unconditional". Minor.

## F-256: where `where` constraints are checked

**Established:** At a dotted call, the compiled checker does not apply a candidate whose `where` clause constrains its trait's or object's static parameter if the receiver's static argument breaks the constraint (message quoted). If a function's or method's `where` clause has a trait constraint, its `nat` and `int` variables become static parameters of its arrow and are inferred at the call. A constraint naming such a variable is met if some value of it meets every constraint, and the solver retries when only size constraints remain. A trait's or object's own constraint is checked wherever the type is used, constructor calls included. A `comprises` clause's type variable is bounded by its binding and the clause's constraints, where opened and when an extender is checked. In a bound that names the variable itself (`E extends StandardTotalOrder[\E\]`), the opened type stands for it.
**Conditions:** Both paths refuse a function's or method's type `where`-clause variable at name binding (R-?3), so the inference above applies to sizes only. Not read: at a dotted call, a constraint on the trait's parameter whose bound names the method's own static parameters or `where` variables; at a type's use, a constraint whose bound names a `where` variable; a static argument written at a top-level call (R-470). Walk runs a dotted call that breaks a method's condition (R-777). Under walk, a `comprises` clause's `where` variable captures a same-named static parameter in another declaration's bound (R-778).
**Consequence:** Avoid giving another declaration's static parameter the same name as a `comprises` clause's `where` variable. Do not rely on walk to enforce method conditions.
**Evidence:** The eight tests listed in the entry; `compile-ladder/rung-checker-where-checks/REPORT.md` sections 1 and 6, and `SKEPTIC.md`.
**Could not resolve:**
- "R-?3": a row with no number.
- "When the type variables' solutions leave only size constraints, the solver tries once more to solve them": I read it, but cannot tell what makes the first attempt fail or what the second does differently. This is vague, but does not block.

## F-270: opening a `where`-clause size of a `comprises` clause

**Established:** For a trait like `trait NatParam comprises { N[\n\] } where [\ nat n \]`, the compiled checker gives each listed type's `nat`/`int` `where`-clause sizes a fresh name at each call. Passing a `NatParam` where `N[\$n\]` is expected binds the inference variable `$n` to that fresh size, and the result type carries it. An opened size is not known to differ from any size. This is the array design's way "4a" for a size known only at run time: fixed for the call, not unknown. P-85 leaves open, with no default, whether a factory for a run-time size returns the unsized `Array[\E,I\]`. Way 4a is the only way built on this opening.
**Conditions:** The checker also opens such a trait as a function type's result, one size for all results, so it accepts a function whose results have two sizes (R-751). The code generator compiles such a trait, but a compiled call that opens its value to the size dies at load (R-1173). The checker refuses a function at such a trait beside a generic one at its listed type, as two declarations of one parameter type; walk runs the pair (R-682). Walk's reading is F-29's. F-251 is the same for type variables.
**Consequence:** On the compiled path, do not run code that opens such a value: it fails at load. The array factory question remains with the curator (P-85).
**Evidence:** Gated by `compiler_tests/NatOpenChecker`; `compiler_tests/XXXNatOpenRun` with `NatOpenRunLink.test`. Detail: `compile-ladder/rung-size-expressions/REPORT.md` sections 1 and 12.
**Could not resolve:**
- "one size for all the function's results, so it accepts a function whose results have two sizes": unclear wording. Two readings: (a) the result type is opened to one fresh size, and since that size "is not known to differ from any size", returns of `N[\3\]` and `N[\4\]` both pass; (b) something else lets two sizes through. The "so" does not make the cause plain.
- "the array design", "way 4a", "the third question": they refer to a design document that the entry does not cite by path, except through the Detail report. I can read the one question that is stated, but not what the other ways were.

## F-377: casts of `self` in compiled code

**Established:** The code generator (`CodeGen.castToTypeBelow`) casts a value of self's type to a declared trait type or type variable strictly below its trait. Self's type is the checker's `TraitSelfType` with a non-empty list: a trait whose `comprises` lists types, or a self-typed trait. The cast happens at these places: a one-argument call's argument (multi-argument calls already cast), including a declaration chosen at a listed type; typed bindings and assignments; a method's return value; each arm of a conditional or `case`, and the conditional's type; a function expression's and a local function's result; a `typecase` whose arms all have self's type. So `den(self)`, `twin(self): S = self` and `mx(…)` verify and run, as `QQ comprises { Ratio }` and `StandardTotalOrder`'s `MIN` and `MAX` need. A default body returning `self` at an object-type parameter also runs.
**Conditions:** Pairs that hold `self` (`MINMAX`'s shape) need no cast, because the tuple type is a JVM interface. An all-`self` typecase has a one-element union, which is cast. Only `self` is read this way: the checker refuses a variable declared at the trait where a listed type is expected. No cast is made for a typecase with `self` in one arm and another value in the other (R-1070), or for a trait listing a type at a `where`-clause variable (R-1173). An assignment from outside to a `var` field casts `self` to the field's type (F-406). No cast is made where the value's type is a subtype by `extends`. Two casts are added that the verifier does not need. One is at a declared trait type strictly below self's trait (the planner's choice). The other is at a `self` arm when the conditional stands at a trait type (a worker's choice beyond the plan).
**Consequence:** A worker can return or pass `self` at a listed type or at the self-type parameter on the compiled path. Avoid mixing `self` with another value in a `typecase` (R-1070). To get a local at a listed type, bind `self`, not a trait-typed variable.
**Evidence:** The ten `compiler_tests` the entry lists; `compile-ladder/rung-comprises-cast/REPORT.md` (incl. point 8); `compile-ladder/rung-self-arm-closure/REPORT.md` (section 8, point 4); `reviews/model-comparison/probe-2026-11-18.md` Points 1 and 2; `compile-ladder/rung-checker-most-specific/REPORT.md`.
**Could not resolve:**
- "gets no cast (R-1070)": the entry does not say what then happens (a `VerifyError`, a wrong run, or nothing). The consequence for a worker is unclear.
- "at the conditional's type", beside "at each arm": I cannot tell whether this is a separate cast on the whole conditional's value. Minor.
- `TraitSelfType`: an internal checker type; the parenthesis explains it well enough.

## F-386: dotted calls on an intersection type

**Established:** Take a value whose static type is an intersection where no conjunct is below another. Such types arise from calls typed by an intersection of return types (F-408) and from `typecase` binders. A dotted call on such a value compiles as a call on the conjunct that holds the declaration the checker chose. The receiver is cast to that conjunct: the most specific where several qualify, else the first in order. The value's own method runs, as under walk. Getters, overloaded methods across conjuncts and generic methods compile too.
**Conditions:** For two instances of one generic (`List[\E\] ∩ List[\T\]` in the library's `app`), the choice changes no answer, by reading of the exclusion rule. No test calls such a method. The checker refuses a method of a type parameter's bound on such a value when a conjunct is that parameter (R-1072). A generic declaration instantiated at an intersection type dies as it loads (R-559).
**Consequence:** Do not instantiate a generic at an intersection type. Do not call a bound's method through an intersection that includes the parameter.
**Evidence:** `compiler_tests/CoverageReturnMethodCall.test`, `compiler_tests/TypecaseBinderMethodCall.test`. Detail: `compile-ladder/rung-intersection-receiver/REPORT.md` sections 1 and 5.
**Could not resolve:**
- "On the one library this emits `__filter`": unclear wording. I cannot tell what `__filter` is (a generated method, a library method) or why the fact mentions it. Does it mean the one library contains one such call, to `__filter`?

## F-167: the specification states instantiation exclusion

**Established:** The specification now states the exclusion rule. Every example the rule refuses stays in the text, marked "Not allowed". The calculi of Appendix A carry a callout that they predate the rule. The specification also bars a `where`-clause variable from an `extends` clause's static arguments. The covariance example, the empty list, the empty optional value, and `Object`'s algebraic supertraits each stand beside the library's working shape. That shape runs on both paths, except `Nothing[\String\]` on the compiled prelude (R-331). The Working Draft's `trait C extends D[\T\] where {T extends Object}` stays as the counterexample that introduces the rule. The internal appendix's refused examples each get a callout. This builds P-97.
**Conditions:** The checker misses two cases of the rule: instantiations differing only in a `bool` argument (R-406), and an instantiation whose argument is the object's own static parameter (R-414).
**Consequence:** Cite the specification's rule for exclusion, and do not rely on the checker for those two cases.
**Evidence:** `compile-ladder/rung-spec-route-a/decision-record.md` sections 2, 3 and 4.2.
**Could not resolve:** Nothing.

## F-171: the specification's reading of `comprises`

**Established:** The specification reads `comprises` as the restart's Types chapter does: every value of the trait is a value of a listed type. An extender must be below a listed type, with two exceptions. A trait with its own `comprises` may stay unlisted if each of its listed types is below a listed type of the closed trait. A trait with static parameters may stay unlisted if at least one type extends it and every type that extends it is below a listed type. A listed type may be an instantiation at the trait's static parameters or `where` variables. The text is silent on a bare type variable as a listed type. Walk overflows its stack on one, as on the compiler library's `comprises I` idiom, which the checker accepts (R-407). Every passage reads `comprises` at the level of values (P-60; Appendix I entry). So a call whose argument's static type lies between two closed traits and above their listed types runs the declaration that covers its value. Its type is the intersection of the most specific declarations' return types, where F-408's conditions hold.
**Conditions:** The compiled checker departs in four ways: it checks only immediate subtypes (R-487), reads the clause in the subtrait's own type-variable names (R-489), finds extenders by simple name text (R-490), and refuses the Meet Rule's closed-trait example when its declarations have static parameters (R-546). Appendix I still names R-547 as a departure though it is fixed; that stale sentence is R-?4. The team's commented `comprises Integral[\I\] where [\I\]` is ill-formed as written (F-62).
**Consequence:** Write extenders below listed types, or as an unlisted generic subtrait whose extenders are all below listed types. Avoid listing a bare type variable (walk overflows).
**Evidence:** `compile-ladder/rung-spec-comprises/decision-record.md` section 2; `Specification/basic/traits.tex`; `Specification/appendices/changes.tex` (two entries); `compile-ladder/rung-spec-overloading/decision-record.md` sections 8 and 9.
**Could not resolve:**
- "every type that extends it is below a listed type": does this mean immediately or transitively? F-72's checker rule says "immediately", and R-487 is called "checks only the closed trait's immediate subtypes", so the specification's rule presumably means transitively. The text does not say.
- "R-?4": a row with no number.
- "the Meet Rule's example for closed traits": which example is not named. Minor.
- "the compiler library's `comprises I` idiom" against F-225's "`comprises T`": I read them as the same idiom with different letters.

## F-184: a generic object named without static arguments

**Established:** Naming a generic object with no static arguments and no call (`Box`, `Empty`) fails on both paths. The compiled checker keeps the reference at its uninstantiated type and never uses the expected type (`Misc.scala`, the `SVarRef` case of `checkExpr`, team TODO "handle missing static args"). So `b: Box[\ZZ32\] = Box` fails as an ill-formed type, and a bare `Empty` as an argument or field default stops with an internal error (R-?5). Walk fails on both forms.
**Conditions:** The specification leaves these static arguments for the program to write (`basic/inference.tex`, closing list). A bare `Nothing` compiles only against the compiled prelude's own `Nothing` (R-331, P-90).
**Consequence:** Always write the static arguments, as `Box[\ZZ32\]`.
**Evidence:** Measured by probes; `compiler-probes/maybe-inference/inference.md`.
**Could not resolve:**
- "The specification leaves the static arguments of a generic object named without a call to the program": unclear wording, a garden path. It first reads as "named without a call to the program". Only on a second reading does it parse as "leaves … to the program".
- "R-?5": a row with no number.
