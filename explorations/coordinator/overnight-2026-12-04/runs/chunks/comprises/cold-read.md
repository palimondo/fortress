# Cold read: chunk `comprises` (24 entries, all facts)

Read with only `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md` and its references (`records.md`, `compiler.md`, `interpreter.md`, `specification.md`, `tests-writing.md`, `exploring.md`, `library.md`), never `revival-changes.md` or `sources.md`.

## Points that recur across entries

- **R-?1 to R-?5.** F-47, F-255, F-256, F-171 and F-184 cite rows as `R-?1` to `R-?5`. `records.md` defines a citation as `R-<number>`; these cannot be looked up, and nothing says what the `?N` stands for (a row still to be numbered, a closed row, an elided one). Unclear wording, not a language concept.
- **Relative note paths.** `reviews/...`, `compile-ladder/...`, `perf-probes/...` and `compiler-probes/...` have no stated base. The skill's own `doc:` queries name `explorations/...`, so I read them under `explorations/`. Minor.
- **"builds P-NN".** Read as "is the implementation of the curator's decision P-NN" (from the skill's sense of "building"). Resolved by inference, not defined.
- **`XXX` tests that pin a refusal.** `tests-writing.md` defines an `XXX` test as one that asserts the specification's answer and fails today. Several entries gate a refusal that they present as correct with an `XXX` compile test (F-48 `XXXNatExcludeChecker`, F-250 `XXXWhereBoundFunctionCall`, F-251, F-255, F-256 lists; F-64 `XXX3q`, `XXX10p`). With the harness rule "any compile exception of a component whose name contains `XXX` is expected", I read these as "green while the checker refuses", not as defects. But a reader who takes the skill's definition literally would read each as a defect to fix. Unclear wording at the level of the skill/record pair.
- **Whose choices bind.** F-225 cites "the coordinator's choice" and "the choice of a batch's plan"; F-377 cites "the planner's choice" and "a worker's choice beyond the plan". The skill names only the curator's decisions (POSITIONS) as binding; "coordinator", "batch", "planner" and "plan" are not defined there (only `session.md` mentions a batch as a run of agents). I cannot tell whether a worker must keep these choices as if they were P-entries or may revisit them under "The choices that are yours". Unclear wording.

## F-21 "The February 2011 Working Draft's bare `Nothing` ..."

- **Established:** The Working Draft's single, non-generic `Nothing` object, declared as one object that is a `Maybe[\T\]` for every `T` (`object Nothing extends Maybe[\T\] excludes Just[\T\] where {T extends Object}`), is refused by both walk and the compiled path.
- **Conditions:** As written, both paths stop with a syntax error at `excludes`, because an object cannot have an `excludes` clause. With that clause removed, both report `T is undefined` at the `T` in `extends`, because the specification bars a `where`-clause variable from the static arguments of an `extends` clause (F-167). Even if that were allowed, today's specification would refuse it by instantiation exclusion, and it marks the form "Not allowed" next to the parametric `Nothing[\T\]` that the interpreter's library uses.
- **Consequence:** Use the parametric `Nothing[\T\]`. The bare form is left to future work (P-90).
- **Evidence:** Measured, `reviews/spec-refused-examples.md` E4; detail in `compile-ladder/rung-maybe/REPORT.md` §5; specification `Specification-1.0-frozen/basic-lib/convenience.tex`.
- **Could not resolve:** "P-90 leaves the bare `Nothing` to future work that waits for such `where` clauses": the entry says that the specification bars such clauses *and* that instantiation exclusion would refuse the form anyway. So I cannot tell what the future work would be, or whether it could ever make the form legal without also reversing the exclusion rule (P-43/P-97). Unclear wording.

## F-29 "Under walk, the load check refuses a trait or object that extends a closed trait ..."

- **Established:** At load, walk refuses a trait or object that extends a closed trait (a trait with a `comprises` clause) declared in the program's main component, when that clause does not allow it. Every trait and object in every component, the library's included, counts as a possible extender, and the allowed extenders are the ones that the specification allows (F-171).
- **Conditions:** A `where`-clause size in a listed type is treated as any size, but as the same size wherever it occurs. At a call, walk binds the size to the argument's own size. Limits: walk does not check clauses declared outside the main component (R-551) or an object expression's `extends` clause (R-597). It also does not check that each listed type extends the trait at every instantiation (R-598). The library's clauses are deliberately not read, because doing so would refuse every program that imports `Reflect` (R-595) and the team tests and demos whose objects extend `Exception` directly (R-596).
- **Consequence:** A program whose own closed trait gets an unlisted extender is refused at load. Do not expect the library's closed traits, or another component's, to be enforced under walk.
- **Evidence:** Tests `tests/ComprisesUnlistedExtender`, `ComprisesGenericChildUnlistedExtender`, `NatOpenWalk` and `NatOpenUnlistedExtender`, and the `XXX` tests of R-487, R-551, R-597 and R-598, which stay green while walk loads those programs. Detail: `compile-ladder/rung-walk-load-check/REPORT.md` §5 and `rung-size-expressions/REPORT.md` §1.
- **Could not resolve:**
  - "R-487 (an extender in another component)" seems to contradict "reads every trait and object of every component ... as a possible extender". If walk reads extenders in all components, an extender in another component should be refused and R-487's `XXX` test would be red. I cannot tell whether the R-487 case is really a closed trait declared in another component (R-551's case), or a compiled-checker test whose program walk also loads. Unclear wording.
  - "the same at each of its places": I read this as one size for every occurrence of the variable inside a listed type. It could also mean one size for every listed type that names it. Unclear wording.

## F-44 "The compiled checker enforces the multiple instantiation exclusion rule ..."

- **Established:** The compiled checker refuses any type that extends two different instantiations of one generic trait. Two other parts depend on this rule: the checker's Return Type Rule (`OverloadingOracle.satisfiesReturnTypeRule`) and the team's JVM type mapping, under which each instantiation's template class carries its supertype relations as Java ones.
- **Conditions:** With the rule relaxed alone, a program passes the checker and dies with `IncompatibleClassChangeError`. Walk applies no such rule: it accepts the type, and its overloading check does not treat two instantiations as excluding (R-416). F-48 gives which kinds of argument are compared. To meet the rule, the one library made three changes besides the flat number tower: `TotalComparison`'s and `AnyMaybe`'s parents changed, and `andCondCombine` now picks `andRelCond` by a `typecase` instead of through a second `ANDCOND`.
- **Consequence:** Keep the rule (P-43). Under walk, `p1 ANDCOND p2` of two relational predicates is no longer itself a relational predicate (R-458). The distance stage reports no exclusion error (F-53).
- **Evidence:** A probe that the tree no longer holds (`reviews/multiple-instantiation-exclusion.md` §2); `Papers/Implementation/TypeMapping.tex`, read; detail in that note §§1–3, `Library/FortressLibrary.fsi` and `.fss`.
- **Could not resolve:**
  - `ANDCOND`, `andRelCond`, "relational predicate" and "a second `ANDCOND`" (a second overload of the operator?): library concepts that the skill does not give. Language/library concept lacked.
  - "So under walk": I cannot tell why the consequence is stated for walk only, or what the compiled path does with the same expression. Unclear wording.
  - "The distance holds no exclusion error": the skill defines the *distance stage*, not "the distance". I read it as the stage's table. Minor wording.

## F-45 "Without the exclusion rule, every dispatcher would have to call its generic arms ..."

- **Established:** Without the exclusion rule, a value could belong to two instantiations of one generic. Every dispatch method would then have to call its generic declarations (its "arms") at the call site's static arguments, instead of static arguments read from the value.
- **Conditions:** The loader already passes the call site's static arguments to a generic dispatcher. Calling the arms at those arguments is built for template dispatchers (F-136). By reading only, it is not built for a dispatcher with an `opr` or `nat` static parameter. No published work resolves such a value under run-time dispatch. The team's 2012 patents allow a self-typed generic (one that comprises exactly its parameter) at several instantiations along one chain of subtypes: the "forest rule". Alone, the forest rule leaves a "specialisation hole": a more specific declaration can run for a value at a narrower level and return a type that the caller does not expect. Compiled with a forest-rule shadow checker (a patched checker that never landed), such a program dies with `IncompatibleClassChangeError`; the tree's checker refuses it.
- **Consequence:** Relaxing the rule needs the call-site dispatch fix everywhere, and the hole closed (route C, F-46).
- **Evidence:** `reviews/mie-probes/scope-call-site-dispatch.md` §3; `compile-ladder/rung-generic-runtime/REPORT.md` §9 (by reading); `reviews/mie-probes/literature.md`; `reviews/mie-probes/patents-forest-rule.md` §§1, 3.
- **Could not resolve:**
  - The hole's sentence, "a specialised declaration ... runs for a value at a narrower level of the chain ... and returns a type that a caller typed at that narrower level does not expect": I cannot tell at which level the specialised declaration is declared and at which level the caller is typed. As written, a caller typed at the narrower level would seem to expect that level's result. Unclear wording.
  - "Route C" appears here before it is defined (F-46). Route A is only implied as the flat tower (P-43), and no route B appears. Unclear wording, resolvable only through F-46.
  - "template dispatchers": I read this as dispatchers compiled as template classes for a generic overloaded name. Not defined in the skill.

## F-46 "Route C, the patents' forest rule with a return-type rule over every level of a chain ..."

- **Established:** Route C, the forest rule plus a return-type rule applied at every level of a chain, closes the specialisation hole. Going back to a nested number tower under route C needs much more than the checker change.
- **Conditions:** As a shadow checker run on a library copy with the nested tower, route C refuses 25 pairs at 21 of the tower's declarations: specialisations that the level below does not cover. Completing the tower needs seven more declarations, and `Integral[\ZZ32\]` treated as the same type as `ZZ32`. The patents' `comprises T` would license that, but it overflows the checker's stack in the mutual recursion of `Formula.tImplies` and `primImp` through `TypeAnalyzer.excludes`. The tree's checker shares that recursion, and R-803 reaches it by another path. No separate hierarchy check that could enforce the identification is built.
- **Consequence:** Leaving route A (the flat tower) for route C needs all of these: the tower nested again; the call-site fix in every dispatcher (F-136); a code-generator method for each middle level of a chain, without which such a chain dies with `AbstractMethodError`; walk accepting the specialised pairs without overflowing on `comprises T`; and a way past the checker's overflow, or the hierarchy check.
- **Evidence:** A shadow checker run through "the zero probe's stack"; `reviews/mie-probes/route-c-experiment.md` §§2–5.
- **Could not resolve:**
  - "the zero probe's stack" and "the zero probe's copy of the checker": no zero probe is defined. "Stack" could be its tool stack or the JVM stack that overflows. Unclear wording.
  - "a library copy without the reduction markers": "reduction markers" is not defined. Language/record concept lacked.
  - "by another route" (R-803) next to "route C": an ordinary use of "route" beside the named routes. Two readings possible. Minor wording.
  - "whose absence, by the error text, makes such a chain die with `AbstractMethodError`": I cannot tell whether the death was observed, or inferred from an error message. Unclear wording.

## F-47 "The exclusion rule refuses some of the specification's own examples."

- **Established:** Instantiation exclusion refuses ten of the specification's examples, E1 to E10. Among them are three `where`-clause examples, the Working Draft's `Nothing`, the nested number tower and `RationalQuantity`. Each has a replacement that runs as a user program on both paths: a parametric object with a factory (`object Empty[\T\]` with `emptyList[\E\]()`), or a widening function (`widen[\T, S extends T\](c: C[\S\]): C[\T\]`).
- **Conditions:** The `where`-clause examples already stop on both paths at name resolution (`T is undefined`), before the rule applies. The library's `Nothing[\String\]` does not run on the compiled prelude (R-331, F-167). A marker object with a `coerce` in the generic trait (as `AltEmptyCoerce` in `SList[\T\]`) runs compiled. Walk applies such a coercion since the fix of R-389; that rests on the fix's test, not on the probe. The 2012 `covariant` keyword passes the checker and dies at run time (R-404). A coercion with its own static parameter between two instantiations is refused as a cyclic hierarchy (R-?1). By inference from the forest rule, route C would rescue only the tower (E5) and `Object`'s algebra (E7), not the `where`-clause examples, `Nothing` or E8 ("Disjunctive Constraints").
- **Consequence:** Write a parametric object with a factory, a widening function, or a marker object with a `coerce`, in place of a refused form. Do not use `covariant`, or a generic `coerce` between instantiations, in compiled code.
- **Evidence:** `reviews/spec-refused-examples.md`, "What was found"; R-389's test `tests/CoercionGenericTraitRungC.fss`.
- **Could not resolve:**
  - "the 2012 `covariant` keyword": the skill says generics are invariant, with no `+T`/`-T`, and does not mention this keyword. Language concept lacked.
  - `AltEmptyCoerce` and `SList[\T\]`: I cannot tell whether they are in the library or only in the note's programs. Unclear wording.
  - R-?1: not a row number (see above).
  - "the internal appendix": read as the Internal Document appendix that `exploring.md` mentions. Resolved by lookup.

## F-48 "The compiled checker's exclusion rule compares type arguments, and sizes only when both are literals."

- **Established:** When the checker tests whether two instantiations of one generic differ, and so break the exclusion rule, it compares type arguments, and compares sizes only when both are literals. Two literal sizes do count: `object V extends { Vec[\3\], Vec[\4\] }` is refused ("Types Vec[\3\] and Vec[\4\] exclude each other").
- **Conditions:** Two instantiations that differ only in a `bool` argument are not refused (R-406). Nor are two where one argument is a static parameter (R-414). Non-literal sizes are not compared. The code is `TypeAnalyzer.checkP`'s local `cP`, with the team's "Todo: Handle bool args".
- **Consequence:** Expect the refusal only for type arguments and literal sizes. The `bool` and static-parameter cases are known misses.
- **Evidence:** Gated by `compiler_tests/XXXNatExcludeChecker` (the refusal of two literal sizes); `reviews/spec-refused-examples-judgement.md` §6.
- **Could not resolve:** Whether the refusal of `Vec[\3\]`/`Vec[\4\]` is correct, or a defect that the `XXX` test records (see the `XXX` point above). Unclear wording.

## F-62 "The tower closure, `AnyIntegral`'s `comprises` clause, checks as written ..."

- **Established:** `AnyIntegral`'s live clause, `comprises` `ZZ32`, `ZZ64`, `ZZ`, `NN32`, `NN64`, passes the compiled checker under the specification's reading of `comprises`. It implements P-44. The unlisted `Integral[\I\]` is admitted by F-72's rule, which the specification now states (F-171); the frozen 1.0 draft would refuse it.
- **Conditions:** Walk does not read this clause, because it is outside the main component (R-551). The team's spelling, `comprises Integral[\I\] where [\I\]`, stays as a comment. It is ill-formed, because `I` lacks the bound `I extends Integral[\I\]`, and the checker says so correctly. Before the checker, the front end refuses such a clause on a trait that declares a coercion (R-831). With the bound written in place of the list, every api checks clean. But the `FortressLibrary` component's overloading and export checks run out of memory at the stages' 4 GB heap (in `TypeAnalyzer.ancestors`) and finish clean at 11 GB.
- **Consequence:** Keep the explicit list. Do not switch to the `where` form without solving the memory use and R-831. Of the team's commented `comprises ... where` clauses, only `AnyList`'s is built (P-151).
- **Evidence:** A probe, with no test, since neither alternative is live; `compile-ladder/rung-comprises-checker/REPORT.md` §4; `perf-probes/anyintegral-comprises-where/REPORT.md` §§1, 5.
- **Could not resolve:**
  - "the probe's fix of the lifter": no lifter is defined. I guess it is what gets past R-831's front-end refusal, but the entry does not say so. Language/implementation concept lacked.
  - "A probe measured both": both what? The ill-formed error and the memory use, or the two clauses? Unclear wording.

## F-64 "In an api, the compiled checker refuses every type that extends a trait whose `comprises` clause has `...` ..."

- **Established:** When the checker checks an api, it refuses every type that extends a trait whose `comprises` clause contains `...`, even a type that the clause lists. It does not do this when it checks a component (R-354).
- **Conditions:** The specification allows `...` in an api's clause, and allows an extender that the clause lists. Only a draft `\note{}` refuses the api's own declaration of an extender, and a release build hides that note.
- **Consequence:** The refusal of a listed type departs from the specification's text. A fix that skips it for listed types turns the team's `compiler_tests/XXX3q` and `XXX10p` red, so such a fix must deal with those tests.
- **Evidence:** `Specification/basic/traits.tex`, "Trait Declarations"; the two `XXX` tests; `compile-ladder/rung-library-defects/REPORT.md`, "Defects and their homes".
- **Could not resolve:**
  - What `...` means in a `comprises` clause (presumably "and further types not shown in the api"): not in the skill. Language concept lacked.
  - Whether a worker should promote or respell `XXX3q`/`XXX10p` when fixing this, or treat the refusal as the team's intent. Unclear wording.

## F-70 "The compiled checker checks a static argument written at a dotted method call against its parameter's bound."

- **Established:** At a dotted method call with written static arguments, the checker substitutes them into each parameter's bound. If an argument does not meet its bound, it refuses the call with "No such method". At a top-level function call, it checks only that the kinds match (R-470).
- **Conditions:** Only written static arguments at dotted calls.
- **Consequence:** Bound checks of written static arguments are reliable at dotted calls only.
- **Evidence:** `compiler_tests/MethodStaticArgsBoundNamesOther*` (acceptance). No test pins the refusal; a probe showed it (`compile-ladder/rung-checker-contexts/REPORT.md` §6; detail §1).
- **Could not resolve:** none.

## F-72 "The compiled checker lets a generic subtrait extend a closed trait when ..."

- **Established:** The checker accepts a generic trait that extends a closed trait without being listed, if the trait table knows at least one type that immediately extends the subtrait, and each such type is below a listed type. This reading follows the team's 2012 texts (Luchangco's Types chapter, Welterweight) and implements P-44.
- **Conditions:** The refusal under `...` (F-64) is unchanged. The check reads only the closed trait's immediate subtypes, so a type in another compilation unit below a generic subtrait escapes it (R-487, the hole that P-44 leaves). The verdict changes if the extender renames its type variable (R-489), and extenders are matched by the simple text of the trait's name (R-490).
- **Consequence:** Rely on the check within one compilation unit only, and beware renamed variables and name clashes.
- **Evidence:** `compiler_tests/ComprisesGenericSubtrait`; `compile-ladder/rung-comprises-checker/REPORT.md` §6.
- **Could not resolve:**
  - "reads the closed trait's immediate subtypes only" against the rule's own condition on "types that immediately extend the subtrait", which are two levels down. I cannot tell how a deeper chain (subtrait, then another generic subtrait, then an object) is judged. Unclear wording.
  - "Welterweight": a citation (a calculus or paper) that the skill does not describe. Not needed for the fact.

## F-94 "A memo on the trait table keeps the compiled checker's count stage within its 900-second limit (R-688)."

- **Established:** Memoising lookups on the checker's trait table keeps the count stage under 900 seconds.
- **Conditions:** Not stated.
- **Consequence:** Do not remove the memo. A change that slows the trait table can break the limit.
- **Evidence:** Only `compile-ladder/rung-array-bound/REPORT.md` §§1, 9. No test or command is named, although `records.md` asks for one.
- **Could not resolve:**
  - "its 900-second limit": whose limit (the stage script's timeout, the gate's)? `compiler.md` gives the stage 80–180 s and no limit. Unclear wording.
  - What the memo memoises, and whether R-688 is the slowness or something else. Unclear wording.

## F-225 "In a self-typed trait, the compiled checker types `self` in the method bodies as the trait met with the implementing type ..."

- **Established:** A self-typed trait is `C[\X\]` with `X extends C[\X\]`. When it has no `comprises` clause, or one with only `...`, the checker types `self` in its method bodies as `C[\X\] & X`, reading `X` from the F-bound. This implements P-146.
- **Conditions:**
  - Method signatures keep `self` at plain `C[\X\]`, except in the overloading check's exclusion test (F-277) and in the Return Type check of a dotted method redeclared below the trait (R-1094). That check therefore refuses an object's dotted method that redeclares the trait's method with a narrower return type. A getter redeclared that way compiles (F-394).
  - An extender at another type is refused (`object Bad extends Integral[\ZZ32\]`).
  - A trait whose own parameter is bounded by the self-typed trait, and which extends that trait at that parameter (the team's `Containment` mixins), is also accepted.
  - In a trait whose `comprises` clause lists types, `self` in the bodies is the trait met with the union of those types. Signatures and the exclusion test behave as above.
  - A comprised object's functional method with a narrower return type checks (F-408).
  - Every self-typed body in the library is accepted except `Integral`'s `numerator`, which each integer type declares instead.
  - Walk has no such rule and loads what the checker refuses.
  - The compiler's prelude spells the self type `comprises T` (`CompilerAlgebra.fsi`). That spelling does not bind the one library, per Naden's last text and Steele's message on `655e65d53`.
- **Consequence:** Every extender of a self-typed trait must be its parameter's type. Expect narrower dotted-method returns below a self-typed trait to be refused. F-377 and F-385 cover how such bodies run compiled.
- **Evidence:** `compiler_tests/SelfType*` and `XXXSelfType*`; `compile-ladder/rung-self-type/REPORT.md` §§1, 2, 4, 7; `rung-self-type-exclusion/REPORT.md` §1; `Papers/Types/journal/justificationOfRTR.tex`.
- **Could not resolve:**
  - "It also takes a parameter bounded by a self-typed trait that the trait extends at that parameter": I reconstructed the reading above, but "takes" (accepts as an extender? accepts as an argument?) and the two uses of "the trait" read more than one way. Unclear wording.
  - "the coordinator's choice" and "the choice of a batch's plan": binding status unknown (see above).
  - "So that check refuses ...": I cannot see why reading `self` as the meet in the Return Type check causes a narrower return to be refused, while the getter "reads the plain type". The causal "So" is not explained. Unclear wording.

## F-227 "The compiled checker replaces a closed trait among an intersection's conjuncts by those of its listed types that no other conjunct excludes ..."

- **Established:** In an intersection, the checker replaces a closed trait by the listed types that no other conjunct excludes. It does this only when that other conjunct names no type variable or inference variable, so `K ∩ R[\T\]` stays as written. With a union as the supertype, an inference variable takes the whole union as one upper bound, and a type variable is tried through its bound and against each member (`normConjunct`, `pSubInner` in `TypeAnalyzer.scala`).
- **Conditions:** A call through a parameter bounded by a closed trait and by a bound that excludes one of its listed types checks. Such a generic declaration beside one on the closed trait is a valid overloading. A call whose argument type only carries the parameter (`Box[\T\]`) under a ground second bound stays refused (R-712). Appendix I lists the overloading question as not settled, and walk refuses the pair at load (F-277; R-713, rightness open). No library call meets this case, since `Number` has no `comprises` clause (F-151).
- **Consequence:** Assert neither path's answer on R-713's pair. Do not expect the replacement through variable-carrying conjuncts.
- **Evidence:** `compiler_tests/OverloadTwoBoundsClosed*`, `*TwoBoundsClosedTrait`, `*TwoGroundBounds*ClosedTrait`; `compile-ladder/rung-checker-bounds/REPORT.md` §§1, 6; `rung-array-bound/REPORT.md` §§1, 9.
- **Could not resolve:**
  - "Below a union": read as "when the supertype in a subtype test is a union". Unclear wording.
  - "A call whose argument's type only carries the parameter, `Box[\T\]`, under a ground second bound": I cannot reconstruct the program shape (which parameter, whose second bound). Unclear wording.

## F-250 "Inside a declaration, the compiled checker reads a `where` clause's trait constraint `X extends B` as a bound of `X`."

- **Established:** A `where`-clause constraint `X extends B` on a declaration's own static parameter is added to that parameter's bound in the declaration's arrow type. Calls are checked against it, and a method's condition on its trait's or object's parameter bounds that parameter inside the method's body.
- **Conditions:** A static argument written at a top-level call is not checked against the bound: `g[\String\]("s")` is accepted (R-470). F-256 gives the other places the checker reads constraints, and their limits. The library edits that landed with this reading are F-242's (`distribute`, `SumReduction`'s `MAX`/`MIN` conditions) and F-85's (`cast[\T\](0)`/`(1)` fallbacks, `embiggen` at `BigReduction[\T,T\]`).
- **Consequence:** A call such as `g("s")` that breaks a function's own constraint is refused. Do not rely on the check where static arguments are written at a top-level call.
- **Evidence:** `compiler_tests/WhereBoundMethodChecker`, `XXXWhereBoundFunctionCall` (refuses `g("s")`); `compile-ladder/rung-library-distribute/REPORT.md` §1.
- **Could not resolve:** "joins that parameter's bound": the skill uses "join" for the least common supertype, which would be the opposite reading. From context I read it as "is added to" (a meet). Unclear wording.

## F-251 "The compiled checker opens a type `where`-clause variable of a `comprises` clause at a call, as it opens a size."

- **Established:** At a call, the checker gives a type `where`-clause variable of a `comprises` clause a fresh type of its own (it "opens" it), as it does for sizes (F-146). For an argument whose trait lists `Box[\E\] where [\E\]`, `E` becomes a fresh type bounded by the binding's bound and the clause's constraints (F-256).
- **Conditions:** The fresh type is refused where a different declared type is expected, and two values get two different fresh types. The shape of Amin and Tate's 2016 unsoundness example is refused. The checker does not open the trait where it reaches it as a parent (R-752). Outside its trait, a self type whose clause lists types at a `where`-clause variable is read as the trait type (`TypeAnalyzer.selfComprised`). The library's `AnyList` now has `comprises { List[\E\] } where [\E\]`, and its `||` checks through the opened type. Walk binds the variable as a symbolic type at load, unchanged.
- **Consequence:** `addLeft` and `addRight` are still in `AnyList`, though P-151 moves them into `List` (R-799).
- **Evidence:** `compiler_tests/OpenTypeChecker`, `XXXOpenTypeEscapeChecker`, `XXXOpenTypeTwoChecker`, `XXXOpenTypeBoundEvidenceChecker`, `ComprisesWhereFunctionalMethodChecker`; `tests/OpenTypeWalk`, `AnyListElementTypeWalk`; `compile-ladder/rung-anylist-comprises/REPORT.md`; `perf-probes/where-clauses/REPORT.md` B.1–B.3, B.6.
- **Could not resolve:**
  - "Its `addLeft` and `addRight` stay in `AnyList`, where P-151 moves them into `List`": "where" must mean "whereas" (the decision is not carried out). It could be misread as a place. Unclear wording.
  - "Outside its trait, a self type ...": I cannot tell where a self type occurs outside its trait (`self` escaping through a return?). Unclear wording.
  - "its element types did not change with the clause": whose element types (`AnyList`'s, under walk)? Minor wording.

## F-255 "The compiled checker reads conditional extension in its subtype relation."

- **Established:** When a trait or object extends a type under a `where` clause that binds no variable and holds only trait constraints, the checker makes it a subtype of that type exactly where the constraints hold. The `extends` entry itself, an object's value parameters and every member are checked with the constraints assumed. The static parameters, the declaration's own `where`, `excludes` and `comprises` clauses, and its other `extends` entries are checked without them.
- **Conditions:** A clause that binds a variable, or has a non-trait constraint, is read as an unconditional parent. Limits: a member checked under the condition stays callable where it fails (R-773); walk and the compiled run time treat the extension as unconditional (R-774). Other readers of `extends` ignore the condition, with no effect on the library so far (R-?2): `TypeAnalyzer.ancestors` sees the parent at no instance, and `excludesClause` applies inherited `excludes` at every instance. The disambiguator drops `throws` clauses and contracts, so they are not checked (R-781). In the library, `List` extends `LexicographicOrder[\List[\E\],E\]` only where `E extends StandardTotalOrder[\E\]`; its `ZeroIndexed` parent and element-wise `=` are unconditional.
- **Consequence:** A program may rely on conditional subtyping at check time only. At run time, either path treats the parent as always present.
- **Evidence:** `compiler_tests/CondExtendChecker` and the `XXXCondExtend*` list, `CondExtendInheritedMember`, `tests/XXXConditionalExtensionTypeTestWalk`; `compile-ladder/rung-checker-conditional-extension/REPORT.md` §§1, 6, 10.
- **Could not resolve:**
  - "ignore the condition": the two examples disagree with each other. `ancestors` drops the parent everywhere, which is not ignoring the condition, while `excludesClause` treats it as unconditional. Unclear wording.
  - R-?2: not a row number.

## F-256 "The compiled checker checks a `where` clause's trait constraints where they apply."

- **Established:** The checker enforces `where`-clause trait constraints in these places:
  - At a dotted call, a candidate whose clause constrains the receiver's static parameter is not applicable when the receiver's argument breaks it.
  - In a function's or method's clause with a trait constraint, `nat`/`int` variables become static parameters of the arrow, inferred at the call; a constraint naming them is met if some value meets all of them, and the solver retries size-only constraints once.
  - A trait's or object's own constraint is checked where its type is used, also at a constructor call.
  - An opened `comprises` variable is bounded by its binding and constraints, with the opened type standing for the variable in self-referring bounds.
- **Conditions:** Type `where`-clause variables of functions and methods are refused at name binding on both paths (R-?3), so the inference applies only to sizes. Not checked: at a dotted call, a constraint whose bound names the method's own static parameters or `where`-clause variables; at a type's use, a constraint whose bound names a `where`-clause variable; and written static arguments at top-level calls (R-470). Walk runs a dotted call that breaks a method's condition (R-777).
- **Consequence:** Expect these refusals on the compiled path only. Do not use type `where`-clause variables on functions.
- **Evidence:** `compiler_tests/XXXWhereBoundDottedCallChecker` and the seven others listed; `compile-ladder/rung-checker-where-checks/REPORT.md` §§1, 6, and `SKEPTIC.md`.
- **Could not resolve:**
  - R-?3: not a row number.
  - "with the bound's message": read as the checker's usual unmet-bound message. Minor wording.

## F-270 "The compiled checker opens a value of a trait whose `comprises` clause lists a type at a `where`-clause size ..."

- **Established:** For a trait such as `trait NatParam comprises { N[\n\] } where [\ nat n \]`, the checker gives each `nat`/`int` `where`-clause size a fresh name at each call. Passing a `NatParam` where `N[\$n\]` is expected binds the inference variable `$n` to that fresh size, and the result type carries it. The fresh size is treated as fixed but unknown, and not as known to differ from any size. This is the array design's way "4a" for a size known only at run time.
- **Conditions:** The checker also opens such a trait in a function type's result, once for all results (R-751). The code generator compiles the trait, but a compiled call that opens the value dies at load (R-1173). A function at such a trait beside a generic one at its listed type is refused as a duplicate, where walk runs the pair (R-682). Walk's reading is F-29's. F-251 is the type-variable analogue. P-85 leaves the array design's three questions open.
- **Consequence:** Size-opening checks but does not run compiled yet. Do not use it in a compiled run test except as `XXX`.
- **Evidence:** `compiler_tests/NatOpenChecker`; `XXXNatOpenRun` with `NatOpenRunLink.test`; `compile-ladder/rung-size-expressions/REPORT.md` §§1, 12.
- **Could not resolve:**
  - "the third stands on this ground": I cannot tell what the array design's third question is, or how it "stands on" the opening. The array design and its "ways" are not in the skill (only `compiler.md`'s pointer to `positions:array design`). Record concept lacked.
  - "once for all results": one fresh size for every call of the function, or one per result position? Unclear wording.

## F-377 "The compiled code casts `self` where the checker reads it as a listed type or as the self-type parameter."

- **Established:** `CodeGen.castToTypeBelow` casts a value of self's type (`TraitSelfType` with a non-empty list) to a declared trait type or type variable strictly below its trait. It does this at:
  - a one-argument call's argument, including where the chosen declaration takes `self` at a listed type;
  - typed bindings and assignments;
  - returned values;
  - each arm of a conditional or `case`, and the conditional's type;
  - function-expression and local-function results, including a typecase whose arms all have self's type.

  So the library's `QQ comprises { Ratio }` and `StandardTotalOrder`'s `MIN`/`MAX` verify and run.
- **Conditions:** Pairs that hold `self` (`MINMAX`'s shape) need no cast, because tuple types are JVM interfaces. An all-`self` typecase is cast. Only `self` gets this reading: a variable declared at the trait is refused where a listed type is expected. No cast: a typecase with `self` and another value (R-1070); a trait listing a type at a `where`-clause variable (R-1173); a value already a subtype by `extends`. Two casts are added that the verifier does not need: one at a declared trait type strictly below self's trait (the planner's choice), and `checkcast R` on a `self` arm of a conditional typed at a trait (a worker's choice). A `var` field assigned from outside gets `self` cast to the field's type (F-406).
- **Consequence:** Bodies returning or passing `self` at a listed type or self-type parameter run compiled. Avoid R-1070's mixed typecase and `where`-variable traits.
- **Evidence:** The ten `compiler_tests` named; `compile-ladder/rung-comprises-cast/REPORT.md`, `rung-self-arm-closure/REPORT.md`, `reviews/model-comparison/probe-2026-11-18.md`, `rung-checker-most-specific/REPORT.md`.
- **Could not resolve:**
  - "as `QQ`'s calls on `self` that take `Ratio`'s": elliptical. `Ratio`'s what (declarations? arguments?). Unclear wording.
  - "the planner's choice" and "a worker's choice beyond the plan": binding status unknown (see above).

## F-386 "A dotted call on a value whose static type is an intersection in which no conjunct lies below the others ..."

- **Established:** When a dotted call's receiver has an intersection type with no conjunct below the others, the code generator casts the receiver to the conjunct that holds the checker's chosen declaration. That is the most specific such conjunct, or else the first in order. The value's own method then runs, as under walk.
- **Conditions:** Such types come from calls typed by an intersection of return types (F-408), and from typecase binders whose arm type is neither above nor below the selector's. For two instances of one generic (`List[\E\] ∩ List[\T\]` in `app`), the choice cannot matter, by reading, since exclusion forces `E = T`; no test calls it. Getters, methods overloaded across conjuncts and generic methods compile. The checker refuses a bound's method where a conjunct is the type parameter (R-1072). A generic instantiated at an intersection dies at load (R-559).
- **Consequence:** Such calls compile and run. Avoid R-1072's and R-559's shapes.
- **Evidence:** `compiler_tests/CoverageReturnMethodCall.test`, `TypecaseBinderMethodCall.test`; `compile-ladder/rung-intersection-receiver/REPORT.md`.
- **Could not resolve:** "On the one library this emits `__filter`": I cannot tell what is emitted (a call to `__filter` compiled this way? a method named `__filter`?). Unclear wording.

## F-167 "The specification states instantiation exclusion and keeps each example that the rule refuses, marked 'Not allowed'."

- **Established:** `Specification/` now states the instantiation exclusion rule. It keeps each refused example, marked "Not allowed", and adds a callout to Appendix A's calculi saying that they predate the rule. This implements P-97. It also bars a `where`-clause variable in an `extends` clause's static arguments.
- **Conditions:** Four examples stand beside the library's way of writing them, which runs on both paths except `Nothing[\String\]` on the compiled prelude (R-331): covariance, the empty list, the empty optional value, and `Object`'s algebraic supertraits. Each refused example in the internal appendix gets a callout. The checker misses two cases of the rule: instantiations that differ only in `bool` (R-406), and an argument that is the object's own static parameter (R-414).
- **Consequence:** Cite the specification for the rule. Write the library's shapes, not the refused ones.
- **Evidence:** `compile-ladder/rung-spec-route-a/decision-record.md` §§2, 3, 4.2.
- **Could not resolve:** "A subtrait of every instantiation stays as the counterexample that introduces the rule": I cannot tell what example this names (a trait extending every instantiation of a generic?). Unclear wording.

## F-171 "The specification reads a `comprises` clause as the restart's Types chapter does ..."

- **Established:** The specification reads `comprises` at the level of values: every value of the trait is a value of a listed type. So each extender must be below a listed type, with two exceptions:
  - a trait with its own `comprises` clause, each of whose listed types is below a listed type;
  - a generic trait with at least one extender, every one of which is below a listed type.

  A listed type may be instantiated at the trait's static parameters or `where`-clause variables. This implements P-60, recorded in Appendix I.
- **Conditions:** The text is silent on a bare type variable as a listed type. Walk overflows on one (and on the compiler library's `comprises I`), which the checker accepts (R-407). The checker departs in four ways: immediate subtypes only (R-487), the subtrait's own variable names (R-489), simple-name matching (R-490), and refusing the Meet Rule's closed-trait example with static parameters (R-546). The team's commented `Integral` clause is ill-formed (F-62).
- **Consequence:** A call whose argument type "stands between two closed traits" runs the declaration that covers its value, typed as the intersection of the most specific return types where F-408 holds.
- **Evidence:** `compile-ladder/rung-spec-comprises/decision-record.md` §2; `Specification/basic/traits.tex`; `Specification/appendices/changes.tex` entries; `compile-ladder/rung-spec-overloading/decision-record.md` §§8, 9.
- **Could not resolve:**
  - "stands between two closed traits": below both? An intersection of them? Between them in a chain? Unclear wording.
  - "a third departure whose row is fixed (R-?4)": "fixed" could be the ledger status `FIXED` (then Appendix I names a departure that no longer exists) or "determined". R-?4 is not a row number. Unclear wording.

## F-184 "A generic object referenced without its static arguments fails on both paths."

- **Established:** A reference to a generic object without static arguments (for example `Box` or `Empty`) fails on both paths. The compiled checker keeps the reference at its uninstantiated type and never consults the expected type (`Misc.scala`, `SVarRef` in `checkExpr`, team TODO "handle missing static args").
- **Conditions:** `b: Box[\ZZ32\] = Box` fails as an ill-formed type. A bare `Empty` as an argument or a field default stops with an internal error (R-?5). Walk fails on both. No passage of the specification infers a generic singleton's static arguments. A bare `Nothing` compiles only against the compiled prelude's own `Nothing` (R-331, P-90).
- **Consequence:** Always write the static argument on a generic singleton.
- **Evidence:** Probes; `compiler-probes/maybe-inference/inference.md`; `basic/inference.tex`, `basic/expressions/var-ref.tex`.
- **Could not resolve:** R-?5 is not a row number. Otherwise clear.
