<!-- Cold read of round 2's r2-whose clean.txt: what each of the ten FACTS entries says to a worker who has only CLAUDE.md and the fortress-repo skill. -->

# Cold read: r2-whose/clean.txt

Read with `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md` and the references `records.md`, `interpreter.md`, `compiler.md`, `library.md`, `exploring.md`, `specification.md` and parts of `tests-writing.md`. Nothing else was read. All ten entries are facts (no position), so each gets the fact form.

## Points common to several entries

- **Whose choice, and what a worker does with it.** Seven entries label a behaviour as someone's choice that the curator has not decided. The labels vary: "the coordinator's" default (F-375, F-225), "the batch planner's" (F-375), "the batch plan's default" (entry 2, F-391, F-372, F-406, F-377), "a default of a batch's plan" (F-225), "a batch's choice at a default" (F-277), "a worker's choice" (F-375, F-75, F-406), "a worker's choice beyond the plan" (F-377), "the rung's choices" (F-75). I read them all as the same thing in practice: the tree does this now, and the curator has not ruled on it. I cannot tell whether the different owners carry different weight, for example whether a coordinator's default binds a worker more than a worker's choice does. No entry says what a worker must do with such a default. One reading: keep it, as the tree's behaviour, and send any work that depends on it to the curator. The other: `exploring.md`, "The choices that are yours", lets a worker change a choice that changes one area, no model line and no curator's decision, and that can be undone, and an undecided default seems to meet all four. The entries do not say which reading applies. This is unclear wording, not a language concept.
- **"fork X of `coordinator/CLIMB-BATCH-N.md`, section 3".** The skill does not define "fork". I read it as a named decision point in a batch's plan, with alternatives listed there. The entries give the chosen alternative and sometimes the one not taken (F-406), but mostly not the alternatives.
- **"It builds P-NN".** I read this as "it implements the curator's decision P-NN". The decision's text is not given, so a reader cannot check that the fact matches the decision.
- **"the (five / built-in) number types merged with their objects (P-178, F-379)"** (F-375, F-75). The skill does not say what this merge is or which five types it covers. The skill lists eight number types. This is a project concept the skill lacks.

## Entry 1: F-375, "Walk's load check reads a generic declaration beside a plain one over an object type by the Return Type Rule."

**Established:** At load, walk now compares a declaration without static parameters (a "plain" one) with a generic declaration of the same name whose declared domain contains the plain one's domain. It compares them on their declared domains by the Return Type Rule, even where the two parameter lists differ only at object types. The team's old check took such lists to exclude each other, so it never applied the rule to them. The pair loads if the plain declaration's return type is below the generic one's by any of three readings. Where none of the three holds, walk refuses the pair with a message that names the Return Type Rule (`OverloadedFunction.returnRuleAtObjectArguments`). A tuple return type is compared element by element, because tuple types are covariant.

**Conditions:**
- It applies only to a generic declaration beside a plain one.
- A plain declaration that writes no return type is not judged, so such a pair loads (R-1044).
- No `comprises` clause is read. So, as `interpreter.md` says, a valid pair over a trait that comprises one object is refused.
- Two plain declarations keep the team's shortcut, also over the number types. So `f(x: Number): ZZ32` beside `f(x: ZZ64): String` loads, though it breaks the Subtype Rule (R-697).
- Since the five number types were merged with their objects (P-178, F-379), every generic-beside-plain pair over them is read on its declared domains. So a valid pair at `ZZ64` loads.
- Four choices stand at defaults, and the curator has decided none of them:
  - the coordinator's: read no `comprises` clause;
  - the coordinator's: leave unjudged a declaration that writes no return type;
  - the batch planner's: make one step that both refuses the invalid pair that used to load and loads the valid pair that used to be refused;
  - a worker's: the three readings.

**Consequence:**
- In a walk program or in the library, a generic overload beside a plain one that differs only at object-typed parameters must meet the Return Type Rule. Otherwise walk refuses every program that loads the pair.
- Write the plain declaration's return type. Walk does not check a pair whose plain declaration omits it.
- Do not rely on a `comprises` clause to make such a pair valid under walk.
- Do not rely on walk to catch a Return Type error between two plain declarations: only the checker refuses it.

**Evidence:** These tests:
- `ProjectFortress/tests/GenericBesidePlainObjectReturnRuleWalk.fss`;
- `GenericBesidePlainObjectValidWalk.fss`;
- `GenericBesidePlainEveryInstanceWalk.fss`;
- `GenericBesidePlainTupleReturnWalk.fss`.

Three reports, which run the changed pairs on the old code and on the new.

**Could not resolve:**
- "three readings that the report gives": the entry does not state them. So a reader cannot tell from the entry which plain return types pass, which is the core of the fact. This is missing content (unclear wording), not a language concept.
- "an own generic's declared domain": "own" is unclear wording. I read it as "a generic declaration of the same name", but it could mean one in the same component or the same type.
- "the Subtype Rule": the skill names the No Duplicates, Meet and Return Type Rules, not a Subtype Rule. The entry uses both "Return Type Rule" and "Subtype Rule". I cannot tell whether the Subtype Rule is the specification's name for the return-type condition between two plain declarations or a different rule. This is a language concept I lack.
- "the five number types merged with their objects": which five, and what the merge is (see the common points). This is a concept I lack. It also leaves unclear why the merge moves a pair "at `ZZ64`" from one reading to the other.
- "the team's shortcut": the entry does not define it. `interpreter.md` does (two lists read as excluding where every differing parameter is an object type), so it is resolvable.
- "Choices, each at a default" and the three owners: see the common points.

## Entry 2: no number, "Walk's check of value types refuses a declared type that is not a value type below a value type."

**Established:**
- Walk refuses a type that is not a value type but lies below a value type. The test's message is 'non-value subtype of value type Stamp'.
- The check (`FTraitOrObject.enforceValueness`) returns at once for a `SymbolicType`. A `SymbolicType` is the stand-in type that walk makes for a type parameter when it checks a generic declaration once for all its instances (`interpreter.md`, "What walk checks").
- So a type parameter bounded by a value object, such as `T extends NN32`, loads, although its symbolic type sits below a value type without being one.

**Conditions:**
- It is walk only. The entry does not say what the compiled path does with either case.
- The pass for symbolic types is the batch plan's default, which the curator has not decided (fork V1 of `coordinator/CLIMB-BATCH-31.md`).

**Consequence:**
- A trait or object that extends a value type must itself be a value type, or walk refuses it.
- Under walk, a type parameter may be bounded by a value object such as `NN32`.
- The pass may change if the curator decides fork V1 otherwise.

**Evidence:**
- `ProjectFortress/tests/NonValueBelowValueTypeWalk.fss` asserts the refusal and its message.
- `TraitGenericMethodValueBoundWalk.fss` and `OverloadedGenericValueBoundWalk.fss` load a type parameter bounded by a value object.
- Report: `compile-ladder/rung-walk-value-bound/REPORT.md`.

**Could not resolve:**
- The entry has no `F-` number, so it cannot be cited as `records.md` asks. This is a form problem, not a wording one.
- "a declared type that is not a value type below a value type" can be read two ways. It could mean a type that the program declares (a trait or object) that is not a value type and extends one. It could mean a type written in a declaration, such as a variable's or parameter's type. The test's message ('non-value subtype') supports the first reading. This is unclear wording.
- "value type": the skill defines a value object (`SKILL.md`, "Parallelism and mutable state"), not a value type. I read "value type" as a trait or object with the `value` modifier, or one below such a trait. The entry does not say whether a non-value trait below a value trait is the refused case, or only an object. Objects are leaves, so nothing declared can extend `NN32`. This is a language concept that the skill covers only in part.
- When the check runs (at load, or when a value is built) is not stated. I assume load, from the test's description, but the entry does not say so.

## Entry 3: F-62, "The tower closure, `AnyIntegral`'s `comprises` clause, checks as written on the compiled checker, under the specification's reading of `comprises`."

**Established:**
- The live `comprises` clause of `AnyIntegral` lists `ZZ32`, `ZZ64`, `ZZ`, `NN32` and `NN64`. The compiled checker accepts it as written, and it implements P-44.
- The checker admits `Integral[\I\]`, which the clause does not list, by the rule for a generic subtrait of a closed trait (F-72). The revised specification states that rule (F-171). The frozen 1.0 draft (`Specification-1.0-frozen/`) would refuse it.
- The team's own spelling, `comprises Integral[\I\] where [\I\]`, stays a comment beside the live clause.
- As written, the team's spelling is ill-formed: `where [\I\]` gives `I` no bound, but `Integral` requires `I extends Integral[\I\]`. The checker says so with 'Ill-formed type: Integral[\I\] The static argument I does not satisfy the corresponding bound Integral[\I\]'. Before the checker runs, the front end refuses such a clause on a trait that declares a coercion (R-831).
- With the bound written, `comprises Integral[\I\] where [\I extends Integral[\I\]\]`, the checker finds 0 errors in every api of the one library. But the `FortressLibrary` component's overloading and export checks run out of memory at the stages' 4 GB heap, in `TypeAnalyzer.ancestors`. They finish clean at 11 GB.
- Of the team's commented `comprises ... where` clauses, only `AnyList`'s is live (P-151).

**Conditions:**
- It holds on the compiled checker. Walk does not read a `comprises` clause declared outside the main component, so it does not read the library's clause at all (R-551).
- The memory figures come from a probe on a clause that is not live on `main`. No test checks them.

**Consequence:**
- Leave the live list as it is.
- Making the team's spelling live would reopen P-44, so that change is the curator's to decide. It would also need the probe's `CoercionLifter` fix past R-831 and the heap that the stages give.
- Under walk, nothing refuses an extender of `AnyIntegral` that the clause does not list.
- I infer that a new integer type must be added to the list, but the entry does not say so.

**Evidence:**
- `compile-ladder/rung-comprises-checker/REPORT.md` section 4.
- For the team's spelling, `perf-probes/anyintegral-comprises-where/REPORT.md` sections 1 and 5. The probe measured the message and the memory; no test checks either.
- The entry names no test for its main claim, that the live clause checks. `records.md` says that each fact names its test.

**Could not resolve:**
- "the tower closure": unclear wording, though the appositive (`AnyIntegral`'s `comprises` clause) fixes what it refers to.
- "under the specification's reading of `comprises`" and "the rule for a generic subtrait of a closed trait": the entry does not state the rule. It lives in F-72 and F-171. Without them, I cannot tell which unlisted types the checker admits beyond `Integral[\I\]`. This is a language concept I lack, and the skill does not have it. I read "closed trait" as a trait with a `comprises` clause.
- "the front end": which phase is not stated. This is minor unclear wording.
- "the stages' 4 GB heap": I read it as the count stage and the distance stage of `compiler.md`. It is resolvable.

## Entry 4: F-225, "In a self-typed trait, the compiled checker types `self` in the method bodies as the trait met with the implementing type, read from the trait's F-bound."

**Established:**

A self-typed trait is `C[\X\]` with `X extends C[\X\]`. The checker's treatment of `self` depends on where `self` appears:

- **In the trait's method bodies:** where the trait has no `comprises` clause, or one that lists only `...`, the checker types `self` as `C[\X\] & X`. This implements P-146.
- **In the method signatures:** `self` stays at the plain `C[\X\]`. There are two exceptions:
  - the overloading check's exclusion test, which reads the meet (F-277);
  - the Return Type check of a dotted method redeclared below the trait, which also reads the meet, a departure from P-146 and P-157 (R-1094).

The Return Type check behaves differently for dotted methods and getters:

- It refuses an object's dotted method that redeclares the trait's method at the same parameter types with a narrower return type.
- A getter redeclared the same way is read at the plain type and compiles (F-394).

What the checker accepts as an extender of a self-typed trait:

- **Another type:** refused. `object Bad extends Integral[\ZZ32\]` is refused, since `Bad` is not a `ZZ32`.
- **A trait that passes on its own parameter:** accepted. This is a trait whose own parameter is bounded by the self-typed trait and which extends it at that parameter, as the team's `Containment` mixins do. This is the coordinator's default, not decided by the curator.

A trait whose `comprises` clause lists types:

- In its bodies, `self` is the trait met with the union of the listed types.
- Its signatures keep the plain type, and its exclusion test reads the meet.
- This reading is a batch plan's default (fork K1 of `CLIMB-BATCH-36.md`), since P-146 names only self-typed traits.
- An object that such a clause lists may declare a functional method at a narrower return type than the trait's, and it checks, since the signatures read `self` at the trait (F-408).

Further facts:

- The rule accepts every self-typed body of the library except `Integral`'s `numerator`, which each integer type declares instead.
- Walk has no such rule and loads what the checker refuses.
- The compiler's prelude spells the self type as `comprises T` on `StandardTotalOrder` and `Equality`. The one library does not follow that spelling.

**Conditions:**
- It holds on the compiled checker only.
- The two exceptions in the signatures are listed above. The R-1094 refusal is a defect.
- The `Containment` acceptance and the reading of listed-type traits are undecided defaults.

**Consequence:**
- A type that extends a self-typed trait `C[\A\]` must be an `A`. Walk will not catch it if it is not (`interpreter.md`, R-893).
- In a body, `self` can be used at `X`, but a signature's `self` is only `C[\X\]`.
- Do not give an object's redeclared dotted method a narrower return type in a self-typed trait. The checker refuses it (R-1094), though a getter may have one.
- In the one library, write the self type as an F-bound, not as the prelude's `comprises T`.
- For how such bodies run, see F-377 and F-385.

**Evidence:**
- Tests: `compiler_tests/SelfType*` and `XXXSelfType*`.
- Reports: `rung-self-type/REPORT.md` sections 1, 2, 4 and 7, and `rung-self-type-exclusion/REPORT.md` section 1.
- Sources for the spelling: Naden's `justificationOfRTR.tex` and Steele's commit message on `655e65d53`.

**Could not resolve:**
- "a departure from P-146 and P-157 (R-1094)": the sentence can attach the departure to both exceptions, or only to the Return Type check. I read it as the Return Type check only, since the exclusion test is P-157's own reading (F-277). This is unclear wording.
- "at a narrower return type than its trait's type": "its trait's type" is unclear wording. I read it as the return type of the trait's declaration of that method.
- "That spelling does not bind the one library": "bind" can mean "is not binding on" or something about name binding. I read the first. The argument that follows is also hard to follow. Naden suggests that the self type be a separate construct, used only in bounds. Steele gives the self type as the trait met with the `comprises` clause. Then "which this rule reads from the F-bound". I cannot tell whether the two sources support the F-bound reading or merely do not support the prelude's. This is unclear wording.
- "a `comprises` clause that lists only `...`": the skill does not explain an ellipsis in a `comprises` clause. I read it as an open clause that lists no type. This is a language concept I lack.
- "the team's `Containment` mixins": I do not know them, but the description beside them is enough.

## Entry 5: F-377, "The compiled code casts `self` where the checker reads it as a listed type or as the self-type parameter."

**Established:** `CodeGen.castToTypeBelow` casts a value of self's type to a declared trait type, or to a type variable, strictly below self's trait. The checker's representation of self's type is `TraitSelfType` with a non-empty list, which covers two kinds of trait:
- a trait whose `comprises` clause lists types;
- a self-typed trait.

The cast happens at these places:
- the argument of a one-argument call (calls with several arguments already cast each one), including where the chosen declaration takes `self` at a listed type, as `QQ`'s calls on `self` that take `Ratio`'s declarations (F-408);
- a typed binding and an assignment;
- a method's returned value;
- each arm of a conditional or `case` expression, and "the conditional's type";
- a function expression's or local function's result, also where the value is a typecase whose arms are all of self's type.

So these verify and run:
- `den(self)` for `den(r: R)` in `trait Q comprises { R }`;
- `twin(self): S = self`;
- `mx(...)` returning `self` or `other`;
- the one library's `QQ comprises { Ratio }`, and `MIN` and `MAX` of `StandardTotalOrder`;
- a default body that returns `self` at the self-type parameter, also when that parameter is an object type (`object Pt extends Shape[\Pt\]`).

Some shapes need no cast, or get none:
- Arms that are pairs holding `self` (the `MINMAX` shape) need no cast, because the tuple type is a JVM interface and the caller converts.
- An all-`self` typecase is a one-element union, and is cast.
- No cast is added where the value's type is below the target by `extends`.
- An assignment from outside to an object's `var` field passes the value at the field's type (F-406).

Two casts are redundant for the verifier, which checks no interface type:
- the cast at a declared trait type strictly below self's trait (the batch plan's default, fork K1 of `CLIMB-BATCH-31.md`);
- the cast at a `self` arm of a conditional typed at a trait, such as `checkcast R` in `atQ` (a worker's choice beyond the plan).

The curator has decided neither.

**Conditions:**
- Only `self` gets the listed-type reading. A variable declared at the trait is refused where a listed type is expected.
- Not cast:
  - a typecase with `self` in one arm and another value in the other (R-1070);
  - a trait that lists a type at a `where`-clause variable, of a size or a type (R-1173 for the size).

**Consequence:**
- Compiled code may return or pass `self` where a listed type or the self-type parameter is expected, in the places above.
- Avoid two shapes:
  - a typecase that mixes `self` with another value;
  - passing `self` of a trait that lists a type at a `where`-clause variable.
- The two redundant casts may be removed if the curator decides so.

**Evidence:**
- Tests in `compiler_tests/`:
  - `ComprisesValueAtListedTypeCompiled`
  - `ComprisesValueAtConditionalArmRun`
  - `ComprisesValueFromClosureRun`
  - `SelfTypeReturnSelfRun`
  - `SelfTypeReturnSelfAtTraitRun`
  - `SelfTypeArmRun`
  - `SelfTypeFromClosureRun`
  - `VarFieldAssignedSubtypeRun`
  - `ComprisesSelfListedTypeCompiled`
  - `ComprisesSelfAbstractFunctionalMethodCall`
- Four reports, cited by section.

**Could not resolve:**
- "at each arm of a conditional or a `case` expression, at the conditional's type": I cannot tell whether "at the conditional's type" is a further place (the whole conditional's value) or the type that each arm is cast to. This is unclear wording.
- "also where the value is a typecase whose arms each have self's type": it is unclear whether this attaches only to the function expression's and local function's result, or to every place in the list. This is unclear wording.
- "gets none, of a size or of a type (R-1173, for the size)": the type case seems to have no row. I cannot tell whether it is a known defect without a row or not a defect. The entry also does not say what a missing cast leads to. I infer a JVM verification failure from `compiler.md`'s note on R-1173, but the entry does not say so for R-1070. This is unclear wording.
- "`atQ(...): Q = if c then self else R(0, 0) end` gains `checkcast R`": why an arm at trait type `Q` is cast to `R` is not explained. I accept it as stated.

## Entry 6: F-391, "The code generator gathers a trait's methods with entries that name each trait as the trait table finds it, so a method of an imported api's trait is found by its api."

**Established:**
- When the code generator gathers a type's methods, it now names each trait the way the trait table found it.
  - `STypesUtil.gatherMethods` names the trait of a type's own declarations by the name that the table was asked for.
  - When `OverloadingOracle.lteq` compares a functional method's arrow, the arrow names its trait with the api of its self type (`STypesUtil.nameBySelfType`).
- As a result, a method of an imported api's trait is found under that api's name. These compile:
  - an object's overload beside a method inherited from an api's trait;
  - a call at an assumption (`asif`) of such a trait;
  - the one library's `Array1`.
- What such a call runs, and where it stops, is in F-325.

**Conditions:**
- The trait table still searches the prelude's four components for a bare name that the component does not declare. This stays until the prelude goes.
- That search is the batch plan's default (fork R1 of `CLIMB-BATCH-33.md`), not decided by the curator. No compiled test reaches it.

**Consequence:**
- A compiled program can now overload or call through a trait imported from an api.
- A worker should not expect such a program to run correctly in every case: see F-325, which the entry does not summarise.
- The prelude-name search is unguarded by tests.

**Evidence:**
- Tests:
  - `compiler_tests/ApiTraitOverloadCompiled.test`
  - `ApiTraitShadowedNameCompiled.test`
  - `AsIfApiTraitCompiled.test`
  - `IntersectionApiTraitCompiled.test`
  - `one_library_tests/OneLibraryArray1.test`
- Report: `rung-api-method-index/REPORT.md`.

**Could not resolve:**
- "trait table": the skill does not define it. `compiler.md` only quotes the error 'Not in the trait table'. This is a concept of the compiler I lack.
- "entries that name each trait as the trait table finds it": unclear wording. I read it as gathered method entries that carry the trait's qualified name (api versus component) under which the table found it.
- "the prelude's four components": the skill says that the prelude is three files (`CompilerBuiltin`, `CompilerLibrary`, `CompilerAlgebra`), plus `CompilerSystem` as the compiled `System`. I cannot tell which four are meant. This is unclear wording.
- "what such a call runs, and where it stops, is F-325's": the content is not in the entry. So a reader does not know from the entry whether these compiled programs run.

## Entry 7: F-372, "The code generator writes each inherited method once into a trait's or an object's class, from the lowest type that declares it, with a forwarder to a body that an imported api's trait holds."

**Established:**
- In a trait's or object's JVM class, the code generator leaves out each declaration that a type strictly below the declaring type declares again at the same parameter types, ignoring `self`. Each inherited method is written once, from the lowest declaring type.
- A dispatch method still gathers declarations by comparing them as schemas over each trait's own bounds, not at the instance.
- The choice of which declaration to write is a relation between two declarations, not an order of the gathered list. So the library's shape of P-47 loads: `MAX` in `StandardMinMax`, in `StandardTotalOrder` and in a type below.
- A method that an imported api's trait declares without `abstract` counts as a body. So a trait that is not first in an `extends` clause supplies its body, through a forwarder, for plain, generic and functional methods alike.
- A functional method whose `self` is not first is written once, not again beside the dispatch method of its name. So such a class loads, and its dispatch method reads each argument from its own local (F-399).

**Conditions:**
- Two readings are the batch plan's defaults, not decided by the curator (forks M1 and M2 of `CLIMB-BATCH-31.md`):
  - the lower type's declaration wins;
  - an api trait's non-`abstract` method is a body.
- An object that reaches one method along two paths, one through a trait that redeclares it, inherits both declarations by the traits chapter's text. The code generator writes only the lower one. The checker refuses that form for generic self-typed traits (R-1037).

**Consequence:**
- In compiled code, a redeclaration lower in the hierarchy takes over the class's method.
- A body in an api's trait is used even when the trait is not first in `extends`.
- Do not rely on the two-path diamond form. The paths and the specification disagree on it, and `compiler.md` says to assert neither answer.

**Evidence:**
- Tests in `compiler_tests/`:
  - `TraitOwnMethodBesideInheritedCompiled`
  - `ApiTraitMethodNotFirstCompiled`
  - `TraitMethodDiamondRedeclaredCompiled`
  - `FunctionalMethodMeetNarrowedSelfNotFirst`
- Report: `rung-method-forwarders/REPORT.md`.

**Could not resolve:**
- "A dispatch method's gathering still compares declarations as schemas over each trait's own bounds, not at the instance": "schemas" is not defined in the skill. I read it as generic declarations taken with their static parameters unfixed. What "still" contrasts with (the class's own method choice?) is not said. This is unclear wording.
- "By the traits chapter's text, ... inherits both declarations": `compiler.md` ("The checker's gaps", Inheritance) says the specification's "Method Declarations" section "does not settle which is right" for R-1037's form. The entry reads the text as settling it ("inherits both"). I cannot tell which is meant. This is a disagreement between the entry and the skill.
- "a trait that is not first in an extends clause gives its body": this implies an earlier limit (only the first trait gave bodies), which the entry does not state. It is resolvable by inference.
- "reads each argument at its own local": I read "local" as a JVM local variable slot. It is resolvable.

## Entry 8: F-406, "The code generator compiles two calls on a class's members: a setter's call, at the field's type, and a call that the checker leaves several declarations, through an overload method that the class holds."

**Established:**
- **Setter call.** The desugarer makes `c.t := v` the dotted call `c.t(v)`. Unlike every other call, this call carries no arrow type from the checker.
  - The code generator now passes `v` at the setter's parameter type, at the receiver's instance (`CodeGen.setterParamType`).
  - It does so also where the receiver is typed by a type variable whose bounds hold the setter.
  - Where `v` has self's type, it casts `v` below self's trait (F-377).
- **Call the checker leaves several declarations.** Where the checker leaves a call several declarations, the code generator writes:
  - the overload method that the call names, "its set split with its principal member" (`CodeGen.for_RewriteFnOverloadDecl`);
  - where the call's arrow differs from the principal member's, a forwarding method at the call's signature (`CodeGen.forwardToPrincipal`).
- **What this makes work.** These run compiled:
  - `c.t := High`;
  - `s.r := self` at a listed type;
  - `num(R)` beside a trait's `num(self)`;
  - a call on `self` in such a trait;
  - a call that one declaration takes without coercion and another with one.
- The one library's `FortressLibrary` holds the overload methods `numerator{...}` and `denominator{...}`.

**Conditions:**
- Writing the overload method in the class is the batch plan's default (fork M2 of `CLIMB-BATCH-35.md`).
- The forwarder is a worker's choice.
- The curator has decided neither. The alternative not taken was to make each such call through the trait.

**Consequence:**
- Compiled code may assign to a `var` field at a subtype of its type, and may make calls that the checker leaves to dispatch among several declarations, as listed.
- These rely on overload methods written in the class, which an undecided default could change.

**Evidence:**
- Tests in `compiler_tests/`:
  - `VarFieldAssignedSubtypeRun`
  - `FunctionalMethodComprisedObject`
  - `ComprisesSelfAbstractFunctionalMethodCall`
  - `CoercionAnyOverloadRungC`
- Report: `rung-compiled-missing-methods/REPORT.md`, sections 1 and 5.

**Could not resolve:**
- "its set split with its principal member": "principal member" of an overload set, and what "split" means, are not in the skill. This is a compiler concept I lack.
- "which carries no arrow, the type that the checker gives every other call": the sentence parses with effort. I read "arrow" as the arrow type that the checker records on a call. This is unclear wording.
- "a class's members": "class" here is the JVM class, not a Fortress construct, since Fortress has none (`SKILL.md`). It is resolvable.
- The entry holds two subjects, setter calls and overload methods, whose claims could change apart. `records.md` asks one subject per entry. This is a form point, not a wording one.

## Entry 9: F-75, "The compiled checker checks the Return Type Rule over every instance of two overloads, and a positional rule for two generic declarations in the more-specific relation."

**Established:**
- **Every-instance check.** The compiled checker checks the Return Type Rule over every instance of two overloads.
- **Positional rule.** It adds a rule for two generic declarations of which one is more specific. Where both declare as many static parameters of their own, the parameters must agree in kind position by position. The more specific return type must then be a subtype of the other once the other's parameters are renamed to its own by position. This implements P-45.
- **Instances that cannot meet.** The Return Type Rule sets aside the less specific declaration's instances whose domain cannot meet the other's in only one case: where the less specific declaration has a type parameter as a whole parameter type and the more specific one has an object type there.
  - So `ident[\T\](x: T): T` beside `ident(x: Circle): Circle` is accepted, and runs (F-376).
  - At a tuple of object types, the rule still compares those instances. So it wrongly refuses the `(Circle, Circle)` pair (R-1048).
- **The interpreter's library.** In the interpreter's library, after the number-type merge (P-178, F-379), neither rule refuses any pair. The distance stage shows no return-type or overloading error (F-53).

**Conditions:**
- These are choices, not decided by the curator:
  - the equal-count scope and the comparison of kinds (the rung's choices);
  - the width of the set-aside, type parameter versus object type (a worker's choice).
- The type group's 2011 paper sets aside every instance whose domain is `Bottom`, which is wider.

**Consequence:**
- On the compiled path, a pair of generic overloads must satisfy the Return Type Rule at every instance, except in the one case above.
- Do not write a generic beside a plain overload over a tuple of object types. The checker refuses it wrongly (R-1048).
- Two generic overloads with equal counts of static parameters must agree in kind by position.

**Evidence:**
- Accepting tests: `compiler_tests/OverloadGeneric*`, `OverloadBoundNamesForced` and `OverloadReturnObjectDomain`.
- Tests that pin the rules' right refusals:
  - `XXXOverloadReturnEveryInstance`
  - `XXXOverloadReturnObjectDomainOtherType`
  - `XXXOverloadGenericObjectDomainByPosition`
  - `XXXOverloadPermutedStaticParams`
- A test that pins R-1048's wrong refusal: `XXXOverloadReturnTupleDomain`.
- Reports: `rung-return-type-rule/decision-record.md` and `rung-return-rule-object/REPORT.md`.

**Could not resolve:**
- "when the two declare as many static parameters of their own, those parameters agree in kind by position": I cannot tell whether "agree in kind" is part of the condition (the rule applies only when kinds agree) or a requirement (the pair is refused when they do not). "the comparison of kinds" being a choice, and `XXXOverloadPermutedStaticParams` pinning a refusal, suggest a requirement. The entry also does not say what governs two generics with different counts. This is unclear wording.
- "whose domain cannot meet the other's" versus the paper's "whose domain is `Bottom`": I read these as the same idea, the instance's meet with the other's domain being `Bottom`, applied narrowly by the tree and generally by the paper. The entry does not say so outright. This is unclear wording.
- "the built-in number types merged with their objects": see the common points. This is a concept I lack.
- "the distance": I read it as the distance stage's table (`compiler.md`). It is resolvable.

## Entry 10: F-277, "The compiled checker's overloading exclusion test reads the self type of an F-bounded trait and the declared bounds of the static parameters."

**Established:**
- **Self type.** In the test of whether two overloads' domains exclude each other, the checker reads `self` of an F-bounded (self-typed) trait as `C[\X\] & X`. This implements P-157. It reads `self` of a trait whose `comprises` clause lists types as the trait met with their union. That second reading is a batch's choice at a default, not decided by the curator (F-225).
- **Static parameters.** It reads each static parameter "at the top of the two domains' meet" as its declared bounds. `compiler.md` makes this concrete: the meet of the bounds replaces the parameter where it is a whole parameter type, a tuple element or an intersection or union member, but not inside a static argument.
- **Other rules.** Every other overloading rule keeps the plain signatures.
- **Functional methods.** For a functional method, the test also reads a second arrow made from the declaration's own parameters (`FunctionalMethod`'s `ast`), where those differ from `parameters()`.
- **The bounds in the reduction.** The bounds also enter one more conjunct of the reduction's constraint, alone and never beside the parameter (`meetEmptyWithBounds`, "a third way to be valid" in `OverloadingOracle.excludes`).

**Conditions:**
- `tint` stays refused, since `Box[\Bottom\]` is an instance of both domains (R-786). Which reading is right is the curator's to decide.
- R-713's pair is accepted and runs compiled, but walk refuses it at load. That too is the curator's to decide.
- Walk also loads "the vector pairs' shape" in a program's own component, reading `self` the same way in its own exclusion test (F-318).

**Consequence:**
- Two overloads on a self-typed trait can be told apart by the implementing type.
- A static parameter's bounds count toward exclusion, except inside a static argument.
- For R-786 and R-713, assert neither path's answer (`compiler.md`, `interpreter.md`).

**Evidence:**
- Tests: `compiler_tests/Exclusion*`, `XXXExclusion*` and `OverloadTwoBoundsClosedTraitExclusion`.
- Report: `rung-self-type-exclusion/REPORT.md` sections 1, 2 and 4.

**Could not resolve:**
- "each static parameter at the top of the two domains' meet as its declared bounds": this is unclear alone. "at the top" is resolvable only with `compiler.md`'s "The checker's gaps", first item.
- "the bounds are read in one more conjunct of the reduction's constraint, alone and never beside the parameter" and "a third way to be valid": this is implementation wording that I cannot turn into a rule a worker could apply. Which reduction, what "alone" excludes, and what "valid" means (proved to exclude?) are all unstated. This is unclear wording, and the skill does not cover it.
- "walk loads the vector pairs' shape": "the vector pairs" has no antecedent in the entry or the skill. This is unclear wording.
- "reading `self` so in its exclusion test": walk reads `self` as the meet in its exclusion test, yet F-225 says that walk "has no such rule". I read F-225's sentence as about bodies only. The two entries do not say so. This is unclear wording across entries.
