<!-- Cold read 2 of r2-whose/clean.txt: what each of the ten entries means to a reader with only CLAUDE.md and the fortress-repo skill. -->

# Cold read 2: `r2-whose/clean.txt`

Context read: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, and from its `references/`: `records.md`, `interpreter.md`, `compiler.md`, `exploring.md`, `library.md`, plus greps of `tests-writing.md` and the other parts for single terms. Not read: `revival-changes.md`, `sources.md`, the record, git, any report.

All ten entries are facts. Entry 2 has no `F-` number.

## Points across entries

- **Whose defaults, and what a worker does with them.** Most entries name a choice as "the batch plan's default", "a batch's choice at a default", "a default of the coordinator's", "the batch planner's", "a worker's choice" or "the rung's choices", each "which the curator has not decided". I understand that none of them is a POSITIONS entry. No entry says what follows for a worker: keep the default while building, or treat it as open and switch to exploring if the work meets it. `exploring.md` makes a choice the worker's only if it changes no curator decision and can be undone. These defaults are not curator decisions, so a worker could read them as changeable. The entries do not say whether that reading is right.
- **The roles are not defined in the skill.** "Coordinator" appears only as the coordinating session in `CLAUDE.md`. "Batch planner", "batch plan", "a batch's plan", "fork V1/K1/M1/M2/R1" and "rung" do not appear in the skill. I can only infer them from file names (`coordinator/CLIMB-BATCH-NN.md`, `compile-ladder/rung-*`). F-375 names "the coordinator's" and "the batch planner's" as two separate attributions, so they seem to be two different actors. Elsewhere "the batch plan's default" is given with no actor. Fork labels repeat across batches: K1 of CLIMB-BATCH-31 (F-377) and K1 of CLIMB-BATCH-36 (F-225, F-277) are different choices, and so are M2 of CLIMB-BATCH-31 (F-372) and M2 of CLIMB-BATCH-35 (F-406). So a bare "fork K1" is ambiguous without its file.
- **"plain" has several senses.** It means a declaration without static parameters (F-375), the trait type without the meet (F-225, F-277 "plain signatures"), the arrow from `parameters()` (F-277 "the plain one"), and probably an ordinary dotted method (F-372 "plain, generic and functional methods"). Each can be resolved in context.
- **"builds P-NN"** means "implements the curator's decision P-NN". I understood it, but the entries never say what the decision is beyond what the fact shows.

---

## Entry 1: F-375, "Walk's load check reads a generic declaration beside a plain one over an object type by the Return Type Rule."

**Established:** At load, walk checks a non-generic declaration whose domain lies inside the declared domain of a generic declaration of the same name by the Return Type Rule, on the two declared domains. It does so even where the two parameter lists differ only at object types. The team's older check (the "shortcut", which `interpreter.md` describes for R-697) treated such lists as excluding and skipped them. The pair loads if the non-generic return type lies below the generic's by one of three readings, and is refused with a "fails the Return Type Rule" message if none holds (`OverloadedFunction.returnRuleAtObjectArguments`). A tuple result is compared element by element, because tuple types are covariant.

**Conditions:** The check covers only a generic declaration beside a non-generic one. It does not judge a declaration that writes no return type (R-1044) and does not read `comprises` clauses. Two non-generic declarations still get the team's shortcut, also over the number types: `f(x: Number): ZZ32` beside `f(x: ZZ64): String` loads, though it breaks the "Subtype Rule" (R-697). Now that the five number types are merged with their objects (P-178, F-379), every generic-beside-plain pair over them is checked on declared domains, so a valid pair at `ZZ64` loads.

**Consequence:** A library or program pair of this shape can now stop walk at load if the result types do not nest. Write the return type on the non-generic declaration, or the check is skipped. Three choices are defaults that the curator has not decided: the coordinator's (read no `comprises`; skip a declaration with no written return type), the batch planner's (one step that both refuses the invalid pair that used to load and loads the valid pair that used to be refused), and a worker's (the three readings).

**Evidence:** Tests `ProjectFortress/tests/GenericBesidePlainObjectReturnRuleWalk.fss`, `GenericBesidePlainObjectValidWalk.fss`, `GenericBesidePlainEveryInstanceWalk.fss` and `GenericBesidePlainTupleReturnWalk.fss`. The reports run the changed pairs old against new. Detail is in three reports (rung-walk-value-bound, rung-number-objects, rung-walk-load-check-generic-numeral, the R-1058 section).

**Could not resolve:**
- "an own generic's declared domain": "own" can mean the generic of the same name, or a generic of the program's own component. Unclear wording.
- "one of three readings that the report gives": the entry does not state the readings. So I cannot tell which pairs load without opening the report. The entry does not stand alone here.
- "the plain result lies below the generic's": the generic's result at which instance? The entry does not say. Unclear wording.
- "Subtype Rule": not in the skill. The skill names the No Duplicates, Meet and Return Type Rules. The same entry uses "Return Type Rule" for the generic pair and "Subtype Rule" for the plain pair. Is that one rule under two names, or two rules? This is a language concept I lack.
- "the five number types merged with their objects": which five types (the eight siblings minus which three?), and what "merged with their objects" means (a built-in type and a library object that were separate before?). This is an implementation concept I lack. "so a valid pair at `ZZ64` loads" implies such a pair was refused before the merge, and the entry does not say why.
- "the batch planner's, one step that both refuses ... and loads ...": a choice about how the change was made (one step, perhaps one commit or one rung). It does not say which pairs, and it does not say what a worker would do differently. It reads as history, not as a present fact. Unclear wording.
- The parenthetical "(`rung-walk-value-bound/REPORT.md`, "Decisions")": does it cover all three attributions or only the worker's? Unclear scope.

## Entry 2 (no number): "Walk's check of value types refuses at load a trait or object that is not a value type below a value type."

**Established:** At load, walk refuses a trait or object that has no `value` modifier and lies below a value type, with the message 'non-value subtype of value type X'. It exempts the symbolic type that walk makes for a type parameter (`FTraitOrObject.enforceValueness` returns at once for a `SymbolicType`). So a type parameter bounded by a value object, such as `T extends NN32`, loads.

**Conditions:** Walk only. The exemption for symbolic types is the batch plan's default (fork V1 of `coordinator/CLIMB-BATCH-31.md`, section 3), which the curator has not decided. The entry does not say whether the compiled checker has the same check, or whether the check reaches the library's declarations.

**Consequence:** Give every type below a value type the `value` modifier, or walk refuses the program. A type parameter may be bounded by a value object such as `NN32`.

**Evidence:** `ProjectFortress/tests/NonValueBelowValueTypeWalk.fss` asserts the refusal 'non-value subtype of value type Stamp'. `TraitGenericMethodValueBoundWalk.fss` and `OverloadedGenericValueBoundWalk.fss` load a type parameter bounded by a value object. Detail: rung-walk-value-bound report, "What changed and why" item 1 and "Decisions" item 1.

**Could not resolve:**
- The entry has no `F-` number, so it cannot be cited as `records.md` requires.
- "That pass": it means the exemption, not a compiler pass. With "passes" in the line before, this reads clearly, but "pass" has both senses in this repository. Minor wording.
- "below a value type": since objects are leaves, only a value trait can have an object or trait below it. The example (a type parameter below the object `NN32`) is the one case where something lies below an object. I understood this, but nothing states it.

## Entry 3: F-62, "The tower closure, `AnyIntegral`'s `comprises` clause, checks as written on the compiled checker, under the specification's reading of `comprises`."

**Established:** `AnyIntegral`'s live `comprises` clause lists `ZZ32`, `ZZ64`, `ZZ`, `NN32` and `NN64`. The compiled checker accepts it. The unlisted generic `Integral[\I\]` extends `AnyIntegral` and is admitted by the rule for a generic subtrait of a closed trait (F-72). The current specification states that rule (F-171); the frozen 1.0 draft would refuse it. This builds P-44. Walk does not read `comprises` clauses outside the main component, so it does not read the library's (R-551).

**Conditions:** The team's spelling, `comprises Integral[\I\] where [\I\]`, is kept as a comment beside the live clause (P-44), and making it live is the curator's call. As written it is ill-formed: the checker rightly refuses `I` for lacking its bound ('Ill-formed type: Integral[\I\] ...'). Before the checker runs, the front end refuses a `comprises ... where` clause on a trait that declares a coercion (R-831). With the bound written (`where [\I extends Integral[\I\]\]`) and a front-end patch to `CoercionLifter`, the checker finds 0 errors in every api of the one library. But `FortressLibrary`'s overloading and export checks run out of memory at a 4 GB heap (in `TypeAnalyzer.ancestors`) and finish clean at 11 GB. Among the team's commented `comprises ... where` clauses, only `AnyList`'s is live (P-151).

**Consequence:** Do not make the team's spelling live: that reopens P-44. Anyone who tries the bounded form must expect the R-831 refusal and a heap beyond 4 GB.

**Evidence:** A probe measured the message and the memory. No test checks either, since neither clause is live on `main`. The probe's `CoercionLifter` fix and its clause are at the end of its report. Detail: rung-comprises-checker report section 4; `perf-probes/anyintegral-comprises-where/REPORT.md` sections 1 and 5.

**Could not resolve:**
- "tower closure": not in the skill, which says the numbers are "siblings, not a tower". The appositive defines it as this clause, so I could read past it. The term itself is unexplained.
- "checks as written ... under the specification's reading": "checks" here means "passes the check". The qualifier means it passes only because the checker uses the current specification's rule for generic subtraits. I read it so after the third sentence; the title alone reads two ways.
- "the stages' 4 GB heap": which stages? The count and distance stages of `compiler.md`, or the checker's own stages (type, overloading, export)? Since '#total 0' and '#crash none' are count-stage rows, I take it as the count stage, but the wording is unclear.

## Entry 4: F-225, "In a self-typed trait, the compiled checker types `self` in the method bodies as the trait met with the implementing type, read from the trait's F-bound."

**Established:** In a self-typed trait (`C[\X\]` with `X extends C[\X\]`) that has no `comprises` clause, or one that lists only `...`, the compiled checker types `self` inside method bodies as `C[\X\] & X`. This builds P-146. Method signatures keep `self` at `C[\X\]`, with two exceptions: the overloading exclusion test (F-277), and the Return Type check of a dotted method redeclared below the trait. The second departs from P-146 and P-157 (R-1094): it refuses an object's dotted method that redeclares the trait's method at the same parameter types with a narrower return type. A getter redeclared so reads the plain type and compiles (F-394). The checker refuses an extender at another type (`object Bad extends Integral[\ZZ32\]`). It accepts a trait `D[\Y extends C[\Y\]\] extends C[\Y\]`, as the team's `Containment` mixins are written. In a trait whose `comprises` lists types, `self` in bodies is the trait met with the union of the listed types, with the same signature and exclusion-test treatment. Every self-typed body in the library checks except `Integral`'s `numerator`, which each integer type declares instead (P-146). Walk has no such rule and loads what the checker refuses.

**Conditions:** Two defaults that the curator has not decided: accepting `Containment`-style extenders (the coordinator's, rung-self-type report section 7), and the listed-types reading (a batch plan's default, fork K1 of `CLIMB-BATCH-36.md`). A comprised object's functional method at a narrower return type checks (F-408).

**Consequence:** In a self-typed trait's body, `self` can be used as an `X`. Make every extender of `C[\A\]` an `A`. Do not copy the prelude's `comprises T` spelling of the self type (`Library/CompilerAlgebra.fsi`) into the one library. Write an object's redeclaration of a self-typed trait's dotted method at the same return type (R-1094), or as a getter. F-377 and F-385 say how such bodies run when compiled.

**Evidence:** Gated by `compiler_tests/SelfType*` and `XXXSelfType*`. Sources: Naden's `justificationOfRTR.tex`, "Exception for selfless types", and Steele's message on `655e65d53`. Detail: rung-self-type report sections 1, 2, 4 and 7; rung-self-type-exclusion report section 1.

**Could not resolve:**
- "a departure from P-146 and P-157 (R-1094)": does "departure" attach only to the Return Type check, or also to the exclusion-test exception? Since F-277 says the exclusion test builds P-157, I take it as the Return Type check only. The sentence reads two ways.
- "A comprised object's functional method at a narrower return type than its trait's type": "its trait's type" can mean the trait itself, or the return type of the trait's declaration of that method. I take the latter. Unclear wording.
- "lists only `...`": a `comprises` clause with an ellipsis is not explained in the skill. This is a language concept I lack, though I can guess (an open clause).
- "That spelling does not bind the one library": "bind" means "is not obligatory for", not name binding. The argument from Naden's and Steele's texts is compressed. I take its conclusion to be "don't write `comprises T` for the self type", but the entry does not state that.

## Entry 5: F-377, "The compiled code casts `self` where the checker reads it as a listed type or as the self-type parameter."

**Established:** `CodeGen.castToTypeBelow` inserts a cast where a value has self's type (the checker's `TraitSelfType` with a non-empty list: a trait whose `comprises` lists types, or a trait with a self-type parameter) and is used at a declared trait type or type variable strictly below its trait. The sites are:
- a one-argument call's argument, including where the chosen declaration takes `self` at a listed type (as `QQ`'s calls on `self` that take `Ratio`'s declarations, F-408);
- a typed binding and an assignment;
- a method's returned value;
- each arm of a conditional or `case`, and "the conditional's type";
- a function expression's or local function's result;
- also where the value is a typecase whose arms all have self's type.

So `den(self)` in `trait Q comprises { R }`, `twin(self): S = self`, `mx(...)` in a self-typed trait, the library's `QQ comprises { Ratio }`, and `StandardTotalOrder`'s `MIN` and `MAX` verify and run. A default body that returns `self` runs also where the self-type parameter is an object, as in `object Pt(…) extends Shape[\Pt\]`. Arms that are pairs holding `self` (`MINMAX`'s shape) need no cast, because the tuple type is a JVM interface. An all-`self` typecase is a one-element union and gets a cast.

**Conditions:** Only `self` gets this reading: a variable declared at the trait is refused where a listed type is expected. There is no cast in these cases: a typecase with `self` in one arm and another value in the other (R-1070); a trait that lists a type at a `where`-clause variable, size or type (R-1173 for size); and where the value's type is already a subtype by `extends`. An outside assignment to a `var` field casts `self` to the field's type (F-406). Two casts are added that the verifier does not need, and the curator has decided neither: the cast at a declared trait type strictly below self's trait (batch plan default, fork K1 of `CLIMB-BATCH-31.md`), and the cast at a `self` arm where the conditional stands at a trait type (a worker's choice beyond the plan).

**Consequence:** Compiled bodies may return or pass `self` at a listed type or at the self-type parameter. Do not rely on a cast where `self` meets another value in a typecase (R-1070), or at a `where`-clause variable (R-1173).

**Evidence:** Tests: `compiler_tests/ComprisesValueAtListedTypeCompiled`, `ComprisesValueAtConditionalArmRun`, `ComprisesValueFromClosureRun`, `SelfTypeReturnSelfRun`, `SelfTypeReturnSelfAtTraitRun`, `SelfTypeArmRun`, `SelfTypeFromClosureRun`, `VarFieldAssignedSubtypeRun`, `ComprisesSelfListedTypeCompiled` and `ComprisesSelfAbstractFunctionalMethodCall`. Detail: rung-comprises-cast, rung-self-arm-closure, `reviews/model-comparison/probe-2026-11-18.md` Points 1 and 2, and rung-checker-most-specific.

**Could not resolve:**
- "at each arm of a conditional or a `case` expression, at the conditional's type": I cannot tell what "at the conditional's type" adds. It could mean each arm is cast to the conditional's type, or that the conditional as a whole is cast. Unclear wording.
- "also where the value is a typecase whose arms each have self's type": its scope is unclear. Does it qualify only the last site (function expression and local function result) or every site?
- The `atQ` example: "at an arm that is `self` where the conditional stands at a trait type, as `atQ(c: Boolean): Q = if c then self else R(0, 0) end` gains `checkcast R`". `R(0, 0)` is a constructor call, so `R` is an object, and the cast goes to `R`, not to the trait `Q`. This seems to conflict with the first sentence ("to a declared trait type or type variable strictly below its trait"). It also leaves unclear why a conditional with `self` and another value gets a cast while a typecase of the same shape gets none (R-1070). Unclear wording, or a concept I lack.
- "the caller converts the result" for the pair arms: converts how? Not explained. I take it from the compiled tuple convention (F-378) and cannot confirm.

## Entry 6: F-391, "The code generator gathers a trait's methods with entries that name each trait as the trait table finds it, so a method of an imported api's trait is found by its api."

**Established:** When the code generator gathers a type's methods (`STypesUtil.gatherMethods`), it names the trait of a type's own declarations by the name under which the trait table was asked. In `OverloadingOracle.lteq`, a functional method's arrow names its trait by the api of its self type (`STypesUtil.nameBySelfType`). So these compile: an object's overload beside a method inherited from an imported api's trait, a call at an assumption (`asif`) of such a trait, and the one library's `Array1`. What such a call runs, and where it stops, is in F-325.

**Conditions:** The trait table still searches the prelude's four components for a bare name that the current component does not declare. This stays until the prelude is deleted. It is the batch plan's default (fork R1 of `CLIMB-BATCH-33.md`), which the curator has not decided. No compiled test reaches that search.

**Consequence:** Methods inherited from an imported api's trait compile and overload. For whether they run, read F-325. The prelude fallback search is untested and is the batch plan's default.

**Evidence:** Tests `compiler_tests/ApiTraitOverloadCompiled.test`, `ApiTraitShadowedNameCompiled.test`, `AsIfApiTraitCompiled.test`, `IntersectionApiTraitCompiled.test` and `one_library_tests/OneLibraryArray1.test`. Detail: rung-api-method-index report, "What changed and why" and "The trait table's search by the prelude's names".

**Could not resolve:**
- "trait table": the skill uses the words only in one error message ('Not in the trait table: ...'). I take it as the compiled path's map from qualified names to trait declarations. This is an implementation concept I lack.
- "the prelude's four components": the skill says the prelude is three files (`CompilerBuiltin`, `CompilerLibrary`, `CompilerAlgebra`), with `CompilerSystem` named separately, and `build-and-caches.md` lists five prelude jars counting `AnyType`. Which four? Unclear wording, or a count that disagrees with the skill.
- The entry does not say whether that fallback search also runs under `FORTRESS_LIBRARY=one`.

## Entry 7: F-372, "The code generator writes each inherited method once into a trait's or an object's class, from the lowest type that declares it, with a forwarder to a body that an imported api's trait holds."

**Established:** In a trait's or object's class, the code generator leaves out a declaration if a type strictly below the declaring type redeclares the method at the same parameter types, `self` aside. The gathering for a dispatch method still compares declarations as schemas over each trait's own bounds, not at the instance. So the choice is made pairwise between two declarations, not by the order of gathering. P-47's library shape (`MAX` in `StandardMinMax`, `StandardTotalOrder` and a type below) loads. A non-`abstract` method of an imported api's trait counts as a body in that trait's class. So a trait that is not first in an `extends` clause supplies its body, through a forwarder, for plain, generic and functional methods alike. A functional method with `self` not first is written once, not again beside its dispatch method, and the dispatch method reads each argument from its own local (F-399).

**Conditions:** Both readings are batch plan defaults that the curator has not decided (forks M1 and M2 of `CLIMB-BATCH-31.md`): write the lower type's declaration, and treat a method of the api's trait as a body. By the traits chapter's text, an object that reaches a method along two paths, one through a trait that redeclares it, inherits both declarations. The code generator writes only the lower one. The checker refuses that form for self-typed generic traits (R-1037).

**Consequence:** Classes with redeclared inherited methods, diamonds and non-first api traits load. An object that inherits a method along two paths runs the lower declaration on the compiled path.

**Evidence:** Tests `compiler_tests/TraitOwnMethodBesideInheritedCompiled`, `ApiTraitMethodNotFirstCompiled`, `TraitMethodDiamondRedeclaredCompiled` and `FunctionalMethodMeetNarrowedSelfNotFirst`. Detail: rung-method-forwarders report, "What changed and why" and "Decisions" 1 and 3.

**Could not resolve:**
- "By the traits chapter's text, ... inherits both declarations, where the code generator writes the lower one": this reads as a departure from the specification. `compiler.md` says, for the same form and R-1037, that the section "does not settle which is right". So I cannot tell whether the code generator departs from the specification or follows one possible reading. The wording reads two ways.
- "compares declarations as schemas over each trait's own bounds": "schemas" (type schemas) is not in the skill. I take it to mean generic declarations compared with their parameters still bound, not instantiated. This is a concept I lack in part.
- "the choice is a relation between two declarations": which "choice"? I take it as the choice of which declaration is written. The referent is not stated.

## Entry 8: F-406, "The code generator compiles two calls on a class's members: a setter's call, at the field's type, and a call that the checker leaves several declarations, through an overload method that the class holds."

**Established:** The desugarer turns `c.t := v` into the dotted call `c.t(v)`. That call carries no arrow, the type that the checker gives every other call. The code generator passes `v` at the setter's parameter type at the receiver's instance (`CodeGen.setterParamType`). It does so also on a receiver typed by a type variable whose bounds hold the setter, with a cast below self's trait where the value has self's type (F-377). Where the checker leaves a call several declarations, the code generator writes the overload method that the call names, its set split with its principal member (`CodeGen.for_RewriteFnOverloadDecl`). Where the call's arrow differs from the principal member's, it also writes a forwarding method at the call's signature (`CodeGen.forwardToPrincipal`). So these compile and run: `c.t := High`, `s.r := self` at a listed type, `num(R)` beside a trait's `num(self)`, a call on `self` in such a trait, and a call that one declaration takes directly and another by coercion. The one library's `FortressLibrary` holds the overload methods `numerator{...}` and `denominator{...}`.

**Conditions:** The written overload method is the batch plan's default (fork M2 of `CLIMB-BATCH-35.md`). The forwarder is a worker's choice. The curator has decided neither. The alternative not taken was to make each call through the trait.

**Consequence:** Setter calls and statically unresolved overloaded calls on class members compile. The overload method's shape and the forwarder are defaults that may be revisited.

**Evidence:** Tests `compiler_tests/VarFieldAssignedSubtypeRun`, `FunctionalMethodComprisedObject`, `ComprisesSelfAbstractFunctionalMethodCall` and `CoercionAnyOverloadRungC`. Detail: rung-compiled-missing-methods report, "1. What changed and why", "5. Programs run on the old code and on the new" and "8. Decisions" 3 and 4.

**Could not resolve:**
- "its set split with its principal member": I cannot tell what is split, how, or what a "principal member" is (the most general declaration? the first?). Not in the skill. This is a concept I lack, and the wording is unclear.
- "the overload method that the call names": I take it as the synthetic method that the OVERLOADREWRITE phase names, as `numerator{...}`. The skill names the phase but not these methods. This is a concept I lack in part.
- "cast below self's trait where it has self's type": the subject ("it") could be the receiver or the value. F-377 says the value. The wording reads two ways.
- "two calls" in the title means two kinds of call. Minor.

## Entry 9: F-75, "The compiled checker checks the Return Type Rule over every instance of two overloads, and a positional rule for two generic declarations in the more-specific relation."

**Established:** The compiled checker applies the Return Type Rule over every instance of two overloaded declarations (P-45). It also applies a positional rule to two generic declarations of which one is more specific. When both declare the same number of static parameters of their own, those parameters must agree in kind by position, and the more specific return type must be a subtype of the other once the other's parameters are renamed by position. The Return Type Rule leaves out instances of the less specific declaration whose domain cannot meet the other's. It does so only where the less specific one has a bare type parameter as a whole parameter type and the more specific one has an object type there. So `ident[\T\](x: T): T` beside `ident(x: Circle): Circle` is accepted and runs (F-376). At a tuple of object types the rule still compares non-meeting instances and wrongly refuses `ident(x: (Circle, Circle)): (Circle, Circle)` (R-1048). With the built-in number types merged with their objects (P-178, F-379), neither rule refuses any pair in the interpreter's library: the distance stage shows no return-type or overloading error (F-53).

**Conditions:** Three choices are open: the equal-count scope and the comparison of kinds (the rung's, `rung-return-type-rule/decision-record.md` section 2), and the width of the non-meeting exemption (a worker's, rung-return-rule-object report, "Decisions" item 2). The curator has decided none of them. The type group's 2011 paper sets aside every instance whose domain is `Bottom`.

**Consequence:** Expect refusals for generic pairs whose returns do not nest at some instance. Expect a wrong refusal for a generic beside a non-generic declaration over a tuple of objects (R-1048).

**Evidence:** Gated by `compiler_tests/OverloadGeneric*`, `OverloadBoundNamesForced` and `OverloadReturnObjectDomain`, which are accepted. `XXXOverloadReturnEveryInstance`, `XXXOverloadReturnObjectDomainOtherType`, `XXXOverloadGenericObjectDomainByPosition` and `XXXOverloadPermutedStaticParams` pin correct refusals. `XXXOverloadReturnTupleDomain` pins R-1048. Detail: decision-record sections 1 and 2; rung-return-rule-object report, "What changed and why".

**Could not resolve:**
- "those parameters agree in kind by position, and the more specific return type is a subtype ...": is agreement in kind a requirement (pairs with mismatched kinds are refused) or a condition for the rule to apply (mismatched pairs are not judged)? "The comparison of kinds" as a scope choice suggests the second; "pin ... right refusals" with `XXXOverloadPermutedStaticParams` suggests the first. Unclear wording.
- "The type group's 2011 paper ... sets aside every instance whose domain is `Bottom`": the entry does not say whether this supports the worker's width or shows that it is narrower than the paper. The sentence's role is unclear.
- "the rung's choices": every other entry names a person or a plan ("a worker's", "the batch plan's"). "The rung" is a unit of work, so who chose is unclear. This is inconsistent with the other attributions.
- "the distance": I take it as the distance stage's table (`compiler.md`). Inferable.
- "the built-in number types merged with their objects": the same gap as in F-375.

## Entry 10: F-277, "The compiled checker's overloading exclusion test reads the self type of an F-bounded trait and the declared bounds of the static parameters."

**Established:** In the overloading exclusion test only, the compiled checker reads `self` of an F-bounded trait as `C[\X\] & X`. It also replaces each static parameter at the top level of the two domains' meet by its declared bounds (`compiler.md`: as a whole parameter type, a tuple element, or an intersection or union member, but not inside a static argument). Every other overloading rule uses the plain signatures. This builds P-157. It also reads `self` in a trait with a listed `comprises` as the trait met with the union of the listed types (a batch default, F-225). For a functional method, the test also reads a second arrow, built from the declaration's own parameters, where these differ from `parameters()` (`scala_src/typechecker/OverloadingChecker.scala`, `exclusionArrows`). The bounds enter one more conjunct of the constraint, "alone and never beside the parameter" (`TypeSchemaAnalyzer.meetEmptyWithBounds`), which gives a third way to be valid in `OverloadingOracle.excludes`.

**Conditions:** `tint` stays refused, because `Box[\Bottom\]` is an instance of both domains (R-786). Which reading is right is the curator's to decide. R-713's pair is accepted and runs on the compiled path, and walk refuses it at load (R-713, also the curator's to decide). Walk loads "the vector pairs' shape" in a program's own component too, reading `self` the same way (F-318).

**Consequence:** Overloads in F-bounded or comprises-listed traits can exclude through the `self` meet. Do not assert either path's answer for `tint` or R-713's pair in a test.

**Evidence:** Gated by `compiler_tests/Exclusion*`, `XXXExclusion*` and `OverloadTwoBoundsClosedTraitExclusion`. Detail: rung-self-type-exclusion report sections 1, 2 and 4.

**Could not resolve:**
- "each static parameter at the top of the two domains' meet as its declared bounds": "at the top of" reads as "at the top level of" only after `compiler.md`'s P-157 paragraph. Alone, it could read as "at the top type of the lattice". Unclear wording.
- "the bounds are read in one more conjunct of the reduction's constraint, alone and never beside the parameter": "reduction" is not the big-operator reduction of the skill. I take it as the reduction of the exclusion test's constraint, but this is not explained. "Alone and never beside the parameter" reads two ways: the bounds replace the parameter, or the bounds are a separate conjunct that never mentions the parameter. "A third way to be valid": the other two ways are not named. Unclear wording, and a checker concept I lack.
- "the vector pairs' shape": not explained here. It needs F-318.
