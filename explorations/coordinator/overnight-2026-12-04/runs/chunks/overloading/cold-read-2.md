# Cold read 2: the overloading chunk

Read: `runs/chunks/overloading/clean.txt` (30 entries, 29 numbered and one without a number). Context used: `CLAUDE.md`, the `fortress-repo` skill's `SKILL.md`, and its `references/interpreter.md`, `compiler.md`, `records.md`, `tests-writing.md` (grepped for terms), `specification.md` and `library.md` (grepped). Nothing else.

Terms the skill gave me: walk, compiled path, one library, switch-over, the parameter-by-parameter check and its messages (`interpreter.md`, "What walk checks"), the stand-in / symbolic type, the count stage and the distance stage (`compiler.md`), `XXX` tests and gating (`tests-writing.md`), ledger rows (R-), the exclusion rule (`SKILL.md`: no type extends two instantiations of one generic trait), cold cache (`COLD_CACHE=1`).

Terms used across many entries that the skill does not define, noted once here and only repeated where they block an entry: **rung** (a unit of work whose report is cited; inferable from the paths `compile-ladder/rung-*`), **batch**, **batch planner**, **skeptic** / "the skeptic's capture", **at a default** (as in "a choice at a default"). These are process words, not language concepts; they never blocked the main claim.

---

## F-26 — Walk's choice between a generic and another applicable declaration

**Established:** When a call under walk has two applicable declarations and at least one has static parameters of its own, walk picks the one whose declared domain lies strictly inside the other's; it does not pick by textual order. A declared domain is the parameter types with each type parameter left symbolic under its bounds. If neither domain is inside the other, if they are equal, or if neither has own static parameters, walk compares the domains of the instances the call makes. A generic dotted method among its receiver's overloads is chosen the same way. After choosing a generic declaration whose instance only fits an argument by conversion, walk converts and dispatches again, so the most specific declaration for the converted values runs.
**Conditions:** Walk only. "Own static parameters" = a generic function or constructor, or a functional method with static parameters in a trait/object that has none. Exceptions: (a) two generic functional methods one inside the other in a generic trait stop with an error when an extending object's first instance is made (R-780); (b) two generic dotted methods whose bounds differ only in which api a same-named type comes from are read as one, "dropping the trait's" (R-1134); (c) no second dispatch for an overloaded dotted method, or where `Coercions.coercionFor` finds no conversion (e.g. a tuple converted element by element).
**Consequence:** A worker can rely on walk choosing the inner declared domain, not the first written; must not rely on re-dispatch after conversion in the two excepted cases.
**Evidence:** `tests/DispatchDeclaredDomain.fss`, `DispatchConvertedAgain.fss`; report sections 5.1, 5.2.
**Could not resolve:**
- "save two with static parameters of their own, one inside the other, in a generic trait" — unclear wording. The entry's own definition says a functional method has static parameters of its own only in a trait *without* any, so in a generic trait none can. Read plainly ("generic functional methods of a generic trait") it matches R-780 in `interpreter.md`; read by the definition it is empty. Two readings.
- "which walk reads as one, dropping the trait's" — unclear wording: the trait's *what* (its declaration? its bound?), and which trait (the receiver's supertrait?).
- "when one of two applicable declarations": the entry says nothing on three or more applicable declarations — limit not stated.

## F-27 — Walk's second reading of generic-beside-plain pairs and of plain pairs covered by `comprises`

**Established:** Walk's load check gives a second chance to two kinds of pair that the parameter-by-parameter check refuses: (1) a generic declaration beside a plain one, read on declared domains; (2) two plain top-level functions whose overlap other declarations cover via `comprises`. The cover test splits the overlap per position by `comprises` clauses; every combination of parts must lie inside one non-generic declaration that lies below both; several such declarations may share the cover. (1) passes if one declared domain is strictly inside the other and the inner one's return type is below the outer's; if neither is inside the other it needs the same cover, or domains that exclude read whole (F-258). Equal domains are refused (F-274). Two generic declarations are re-read too (F-252).
**Conditions:** Walk, at load. (2) is for top-level functions only, not methods. An unsettled search refuses. Walk still refuses the POPL 2019 paper's valid three-generic example (R-539).
**Consequence:** Such pairs now load under walk where they meet these tests; a worker must not expect method pairs to get the cover, nor the 2019 example to load.
**Evidence:** `tests/ComprisesMeetWalk.fss`, `ComprisesMeetViaExclusion.fss`, `ComprisesCoverReturn.fss`, `GenericBesidePlainReturnParam.fss`, expected failure `XXXGenericBesidePlainReturnRule.fss`; report sections 5.3, 5.4.
**Could not resolve:**
- "It builds under walk P-46, by which a conversion never changes which declaration runs when one already fits" — unclear how a load check builds a rule about conversion at dispatch; the link is not stated. Wording.
- `XXXGenericBesidePlainReturnRule.fss` is an expected failure, but the entry does not say what defect it pins (which generic-beside-plain pair walk wrongly loads or refuses). Wording/omission.

## F-269 — Walk checks a program's operator overloads against the library's only for two or more, and only on a cold cache

**Established:** Under walk, a program's declarations of an operator name the library also declares are checked against the library's only when the program declares two or more of that name, and only when walk analyses the library afresh (empty caches). One declaration is never checked. That check could refuse a program's more specific declarations beside the library's generic ones (it refused the `Matrix` `×` of `apl/mg/elemwise_nat_probe.fss`).
**Conditions:** The refusal was seen before R-341's fix (which admits a program's generic operator beside a self-typed trait's functional method); the probe was not run since. Cold cache per R-342; deleting the program's own cache entries does not bring the check back.
**Consequence:** A test depending on this check must run from an empty caches folder (`COLD_CACHE=1`). Whether the `×` probe is still refused today is unknown.
**Evidence:** Report sections cited (a gated run that met a warm cache; the probe's refusal). No test named.
**Could not resolve:**
- "The refusal and the probe's were observed before R-341 was fixed" — unclear wording: what are the two things ("the refusal" vs "the probe's" what)?
- "the check could refuse them … even where they are more specific" — present or past? Since the observation predates R-341's fix and nothing was re-run, I cannot tell whether a worker should still expect it. Two readings.

## F-291 — Compiled generics at tuple and arrow static arguments under the bound `Any`

**Established:** With an unbounded type parameter now bounded by `Any`, the compiled path compiles, loads and runs generics instantiated at tuple and arrow static arguments, just as it did with `extends Any` written. The generated classes and jars are identical to those programs, so the change costs no run-time work. A generic dotted method with one tuple-typed parameter runs.
**Conditions:** Measured once, on: generic functions, objects, traits, dispatch to a generic arm, `typecase`, at a pair or arrow, static argument written or inferred. Fails: `()` whatever the bound (R-339); a generic operator whose one parameter is of the type parameter's type, applied to a tuple (R-1056). Not run: the one library's own tuple instantiations, tuples of 3+, nested tuples, generic functional methods at a tuple, a native receiving a tuple. With `extends Object` written they are refused, or pass unchecked when the static argument is written (R-470).
**Consequence:** A worker can use tuple/arrow static arguments on the compiled path for the measured shapes, not `()`; should not assume the unmeasured shapes work.
**Evidence:** No gated test. Probe report sections "The shapes by setting", "What the class loader makes".
**Could not resolve:**
- "dispatch to a generic arm" — "arm" for one declaration of an overloaded name is not defined in the skill (it uses "arm" only for `typecase`). Inferable; wording.
- "as the same programs with `extends Any` written under the compile command's bound `Object`" — took two reads: the comparison is against the old setting (implicit bound `Object`) with `extends Any` spelled out. Clear once parsed.

## F-49 — Walk chooses between a value form and a function form by run-time type

**Established:** Under walk, if one name has a declaration taking a value and one taking a function, the argument's run-time type chooses; so with element type `Any`, passing a function selects the function form. The probe's `fill` on an `Any` array, given a function, stored the function's results (`c[1] = 11`), not the function. The compiled checker refused the compiled probe's equivalent pair, which wrote `E extends Any`: in a trait as invalid overloading, at top level by the rule against overloading a functional whose one parameter's type is a type parameter written `extends Any` (F-174).
**Conditions:** Observed once, by probes no longer in the tree. The one library has no such pair (`fill` takes a value, `tabulate` a function; F-158).
**Consequence:** Do not declare a value/function overload pair over `Any`; walk silently picks the function form and the compiled path refuses it.
**Evidence:** No test; `reviews/fill-overloads-ways.md`, section 2.
**Could not resolve:**
- Which `fill`: the first sentences read as the library's `fill`, the later one says the library has no such pair. Wording: it is the probe's own pair, but the entry says so only implicitly.
- What bound the walk probe (`FillWalk`) wrote. `interpreter.md` and F-174 say walk also refuses a top-level overload whose one parameter is `T extends Any` written; so either the walk probe left the bound unwritten, or it was in a trait. Not stated; I cannot tell why walk loaded it.

## F-50 — The compiled checker's overloading with static parameters, and its known refusals

**Established:** The compiled checker allows overloads that differ in static parameters, following the OOPSLA 2011 model that the specification states, and refuses as ambiguous only pairs it cannot prove unambiguous. It cannot prove: pairs over open traits (no `excludes`/`comprises` closing them); pairs whose domains exclude only via the exclusion rule plus a bound (F-277). It also refuses some pairs the paper accepts, by its Return Type Rule and its positional rule (F-75).
**Conditions:** Compiled checker. Other gaps owned elsewhere: two generic arms on a bare type variable fail compiled (F-174, R-537); walk runs an arm whose size the call leaves unfixed, with the size unbound, where the checker drops the arm or refuses the call (F-69, R-400).
**Consequence:** A worker should expect refusals in these named shapes and not treat them as new defects; close traits with `excludes`/`comprises` to get a pair accepted.
**Evidence:** No test named; `reviews/overload-static-params-ways.md` sections 2, 3.
**Could not resolve:**
- "two generic arms on a bare type variable" — "arm" undefined (see F-291); "on a bare type variable" read as "whose parameter type is just `T`". F-174 describes R-537 differently ("two generic declarations whose bounds differ"). Two descriptions of one row; I cannot tell which is the defect's shape.
- "the exclusion rule" — resolved by `SKILL.md` (no type extends two instantiations of one generic trait), but only because the skill happens to use that phrase.

## F-75 — The compiled checker's Return Type Rule over instances, and its positional rule

**Established:** The compiled checker checks the Return Type Rule over every instance of two overloads. For two generic declarations in the more-specific relation with the same number of own static parameters, it also requires (positional rule) that their parameters agree in kind by position, and that the more specific return type be a subtype of the other's once the other's parameters are renamed to its own by position. The Return Type Rule skips instances of the less specific declaration that cannot meet the other's domain, but only where the less specific has a bare type parameter at a position and the more specific an object type. So `ident[\T\](x: T): T` beside `ident(x: Circle): Circle` is accepted and runs.
**Conditions:** The equal-count scope, kind comparison and the narrow skip are workers'/rung choices, narrower than the 2011 paper (which sets aside every instance with domain `Bottom`). So at a tuple of object types it wrongly refuses (R-1048). On the interpreter's library, with number types merged with their objects (P-178, F-379), the rules refuse no pair (F-53).
**Consequence:** Expect a wrong refusal for generic-beside-plain at tuple-of-object domains; the positional rule is the compiled path's own restriction.
**Evidence:** `compiler_tests/OverloadGeneric*`, `OverloadBoundNamesForced`, `OverloadReturnObjectDomain` (accept); `XXXOverloadReturnEveryInstance`, `XXXOverloadReturnObjectDomainOtherType`, `XXXOverloadGenericObjectDomainByPosition`, `XXXOverloadPermutedStaticParams` (right refusals); `XXXOverloadReturnTupleDomain` (R-1048). Decision record sections 1, 2; report "What changed and why".
**Could not resolve:**
- "every instance whose domain is `Bottom`" — wording, two readings: an instance whose own domain is empty, or an instance whose meet with the other declaration's domain is empty. Context suggests the second.
- "the distance holds no return-type or overloading error" — "the distance" as a noun for the distance stage's result is inferable, not defined.
- The `XXX` tests "pin the two rules' right refusals": an `XXX` test is an expected failure, so a right refusal pinned by `XXX` is consistent with `tests-writing.md`, but "right refusals" next to "wrongly refuses" took a second read. Clear on reflection.

## F-76 — The compiled checker's coverage check for the `comprises` Meet Rule, and intersection typing of tied calls

**Established:** The checker accepts the specification's `comprises` Meet Rule example via a coverage check used only in overload checking, not in subtyping: several declarations below two overloads can together serve as their meet. Coverage refuses when a compared declaration has static parameters (R-546). When a call's most specific declarations tie without coercion, and the argument's static type is below closed traits and above the types they list, the checker types the call by the intersection of their return types — only if the tied declarations, and every more specific one the call may run, have no static parameters (the limit stated in Appendix I, `revival-meet`). Other ties: F-408.
**Conditions:** Compiled path: a method call on an intersection-typed value runs on the conjunct with the chosen declaration (F-386); a generic declaration instantiated at an intersection type dies at load (R-559). The checker checks a `comprises` clause only at the closed trait's immediate subtypes, so a type in another component below a generic subtrait escapes it (R-487).
**Consequence:** Coverage works only for non-generic declarations; avoid intersection-typed generic instantiations on the compiled path.
**Evidence:** `compiler_tests/*Comprises*`, `*CoverageReturn*`; decision record sections 3, 4.
**Could not resolve:**
- "the argument's static type lies below closed traits and above the types that they list" — unclear wording: which closed traits (the tied declarations' parameter types? any?), and is it the whole argument type or each position? I could build an example only by guessing.
- Why the intersection and not the union of return types is not said; I inferred it (the declaration that runs returns below both by the Return Type Rule), but the entry does not give it.
- "the boundary of the text" — wording: read as "the limit the specification text states".

## F-77 — The one library's own exclusions repair overload families the checker refused

**Established:** The one library makes the compiled checker accept overload families it once refused by adding its own `excludes` clauses: `StandardMin`, `StandardMax`, `SequentialGenerator`, `FilterGenerator` exclude `HasRank`; `String` excludes `AnyMultiplicativeRing`; `TotalComparison` extends `StandardMinMax` (P-98). The `seq` pairs pass by the functional-method rule (F-80). Marker traits were not used because two ordered types would then have several minimal common supertypes, and walk cannot dispatch a generic declaration at such arguments (R-589).
**Conditions:** The one library; these named families.
**Consequence:** When a library overload family is refused, repair it with exclusions as these do, not marker traits.
**Evidence:** `tests/LibraryOverloadFamilies.fss`; report section 4, decision D1.
**Could not resolve:** none blocking. "its `seq` pairs" — which overloads of `seq` is not said, but not needed.

## F-80 — The compiled checker's Meet Rule for Functional Methods per providing type

**Established:** The compiled checker judges two functional methods of one name (abstract ones too) by the Meet Rule for Functional Methods in each type that provides both: that type must provide their meet, compared ignoring the `self` parameter. It checks every operator, symbolic ones too (F-281). Its memo keys on the context's signatures and on dotted-vs-not (F-43), so a pair accepted at top level is re-checked in a trait that provides it.
**Conditions:** "Provides" per F-88. No Duplicates refuses an abstract method beside a concrete one with the same parameter types in one trait (F-223). Not checked: a pair only an object expression provides (R-570).
**Consequence:** Every type providing two such methods must provide their meet; object-expression-only pairs escape the check.
**Evidence:** `compiler_tests/FunctionalMethodMeet*`; refusals `XXXFunctionalMethodMeetAbstractSibling`, `XXXNoDuplicatesRuleAbstract`, `XXXFunctionalMethodMeetOperatorChecker`; report sections 5, 7 and section 1.
**Could not resolve:** none blocking.

## F-281 — The compiled checker checks overloading of every operator

**Established:** The checker's overloading check covers every operator, including symbolic ones, in its three loops (top-level set, a trait's provided methods, their overriding return types) via `isCheckedName`. The export check reads every operator too, under its declared name only (F-287). Outside its trait, a self type whose `comprises` clause lists types at a `where`-clause variable is read as the trait type, so `AnyList`'s `||` is checked.
**Conditions:** Compiled path; the distance and count stages run it (F-53). Also: a program whose trait's `comprises` lists types at a `where`-clause variable compiles where a listed generic type gives a member's body (F-384).
**Consequence:** A library or program operator overload breaking the rules is refused on the compiled path and counted in the stages.
**Evidence:** `compiler_tests/XXXSymbolicOperatorOverloadUnrelated`, `ComprisesWhereFunctionalMethodChecker`, `XXXComprisesWhereFunctionalMethodBounds`, and the stages; report sections 1, 5; batch-28 review section 1.
**Could not resolve:**
- "A program whose trait's `comprises` clause … compiles where a listed generic type gives a member's body (F-384)" — unclear why it is here and what it means: does a program *not* compile otherwise? Reads as a second subject. Wording.
- "a self type whose `comprises` clause lists types" — a self type does not have a `comprises` clause; the trait does. Wording, but resolvable.

## F-265 — No static parameter of the interpreter's library is bounded by `Object`

**Established:** No type parameter in the interpreter's library has the bound `Object`, so no library declaration hits walk's internal error when given a tuple, `()` or an arrow outside such a bound (R-471). Result-only parameters are unbounded (P-48, F-84). Six `FortressLibrary` functions write `extends Any`: `cast`, `instanceOf`, `identity`, `shared`, `localize`, `copy` (the api declares the first five so and has `copy` only in a comment).
**Conditions:** Interpreter's library (`Library/`, `ProjectFortress/LibraryBuiltin`). The specification's examples and the compiler tests do write `extends Object`.
**Consequence:** Do not add an `extends Object` bound in the library; check with the `git grep` given.
**Evidence:** `git grep -nE '\[\\[^\\]*extends +Object' -- Library ProjectFortress/LibraryBuiltin` prints nothing; report section 10.
**Could not resolve:**
- "result-only parameters" — language concept I lack: read as static parameters that appear only in the result type, not in any parameter type. Not in the skill.

## F-277 — The compiled checker's exclusion test reads `self` and bounds specially

**Established:** In its overloading exclusion test only, the checker reads `self` of an F-bounded self-typed trait `C[\X\]` as `C[\X\] & X`, reads `self` of a trait with a `comprises` list as the trait met with the union of the listed types, and reads each static parameter "at the top" of the two domains' meet as its declared bounds. All other overloading rules use the plain signatures. For a functional method it also builds a second arrow from the declaration's own parameters when they differ from `parameters()`.
**Conditions:** Compiled checker. `tint` stays refused (`Box[\Bottom\]` is in both domains; R-786, open). R-713's pair is accepted and runs; walk refuses it (open). Walk loads "the vector pairs' shape" in a program's own component, reading `self` the same way (F-318).
**Consequence:** Pairs whose exclusion depends on a self type or on bounds now pass the checker; a test must not assert either path's answer on R-786 / R-713.
**Evidence:** `compiler_tests/Exclusion*`, `XXXExclusion*`, `OverloadTwoBoundsClosedTraitExclusion`; report sections 1, 2, 4.
**Could not resolve:**
- "the bounds are read in one more conjunct of the reduction's constraint, alone and never beside the parameter" — unclear wording and a concept I lack (which reduction, what "beside the parameter" means). Implementation detail; I could not turn it into a rule.
- "at the top of the two domains' meet" — `compiler.md` line 172 resolves it (whole parameter type, tuple element, intersection/union member; not inside a static argument), but the entry does not.
- "a batch's choice at a default" — process wording; "at a default" undefined.
- "the vector pairs' shape" — undefined here; refers to F-318's example only by implication.
- "a third way to be valid in `OverloadingOracle.excludes`" — what the other two ways are is not said (F-258 names `subtypeED` and `emptyED`; inferable).

## F-296 — `fortress compile` bounds an unbounded type parameter by `Any`

**Established:** The compile command (and the other named `Shell` commands that call `useCompilerLibraries()`) read a type parameter with no `extends` clause as bounded by `Any`, as walk does (P-42). Consequences: tuple and arrow static arguments compile (F-291); the distance stage's default reads this bound (F-289); No Duplicates refuses `g[\T\](a: T)` beside `g(a: Any)` on compile.
**Conditions:** Until the switch-over, the prelude's `||`, `print`, `println` take `Object`, so a generic that concatenates or prints a value of such a type parameter must write `T extends Object` (as `CoercionGenericFnCompiledRungC` does). Under `Any`, the `override` in `XXXOverrideGenericReturnTypeNotSubtype` overrides nothing (F-400), so that test writes `T extends Object`.
**Consequence:** In compiled tests that print or concatenate a type-parameter value, write `T extends Object` until the switch-over; expect the No Duplicates refusal for `T` beside `Any`.
**Evidence:** `compiler_tests/ImplicitBoundAny`, `XXXNoDuplicatesRuleUnboundedBesideAny.test`; report sections 2, 5, 6, 9.
**Could not resolve:**
- "a generic that concatenates such a value … bounds it by `Object`" — two readings: the compiler bounds it automatically, or the program must write the bound. `compiler.md` line 133 says the program must write it; the entry alone reads like the first.
- "The other tests that pinned the bound `Object` keep their values respelled" — unclear wording: what "values" and what "respelled" (message text changed from `Object` to `Any`? the test source changed?). The next clauses ("pin the new text", "write `where [\E\]`") mix both.

## F-142 — Walk checks the Meet Rule for Functional Methods per providing type, with gaps

**Established:** At load, walk checks the Meet Rule for Functional Methods for each type that provides two such methods (provided = declared + inherited, minus what its `override`s override), across every trait, object and object expression. Generic types are checked once through a stand-in.
**Conditions:** Skipped: pairs whose parameter types mention a static parameter; pairs provided by a supertype whose type mentions one; symbolic operators such as `+` and `||` (R-611), which the compiled checker does check (F-281). A probe that included symbolic operators (on `d212b2c1f`) refused only `EmptyString`'s `||`.
**Consequence:** A program with a symbolic-operator pair breaking the rule loads under walk but is refused compiled; check such pairs on the compiled path.
**Evidence:** `tests/FunctionalMethodMeet*`; report sections 1, 7; probe report section 1.5.
**Could not resolve:**
- "refused only `EmptyString`'s `||` at load; the library declares that meet, `EmptyString`'s `opr ||(self, _: EmptyString)`" — two readings: the refusal was wrong (the meet exists, so the widened check has a defect), or the declared meet is somehow not seen as the meet. The entry does not say which, nor whether this blocks widening the check.

## F-145 — Walk refuses an object that leaves an inherited abstract method uncovered

**Established:** At load, walk refuses an object that inherits an abstract method and does not define it. Bodies at narrower parameter types count as a definition only if together they cover the abstract method's parameter types, with `comprises` clauses split position by position and every combination inside one body (P-147).
**Conditions:** An unsettled search refuses (cycle, symbolic type, unreadable type, 10,000 steps, 4,096 combinations). Generic objects are not checked (R-665). An object whose one covering body has its own static parameter is wrongly refused (R-728; the compiled path runs it). The compiled checker covers the same way, except where own static parameters stop its split (R-725).
**Consequence:** Cover abstract methods with non-generic bodies; a library edit that leaves one uncovered stops every program at load.
**Evidence:** `tests/AbstractMethod*Walk` (incl. `AbstractMethodCoverUnsettledWalk`), `compiler_tests/AbstractMethodCoveredPairs`; reports cited.
**Could not resolve:** none blocking.

## F-147 — Walk refuses an `override` that overrides nothing

**Established:** Walk refuses an `override` that overrides nothing. An inherited declaration is overridden when each of its parameter types (excluding `self`) is a subtype of the `override`'s and not all are equal (the spec's "strict subtype"). At an instance of a generic trait extended by a non-generic object, equal types still count as overridden. An object inherits nothing an `override` in a trait overrides, so an object below an abstract `override` that does not define it is refused.
**Conditions:** Walk checks a generic type's `override` once, at its declaration. Walk does not read all the bounds in an object expression's inherited static parameters or in a generic type extending under a `where` clause, so there it accepts some `override`s that override nothing (R-693, R-1214).
**Consequence:** An `override` must be at strictly wider parameter types than what it overrides (or equal at a generic instance under a plain object); an object under an abstract `override` must define it.
**Evidence:** `tests/Override*Walk.fss`, `AbstractOverrideUndefinedWalk`; `interpreter.md` "What walk checks"; report section 1.
**Could not resolve:**
- "an abstract `override` that declares no body" — wording: an abstract declaration has no body by definition; read as "an object … that declares no body for it". Resolvable.

## F-252 — Walk re-reads refused generic pairs on declared domains, and withdraws exclusions the instances do not support

**Established:** Under walk, where the parameter-by-parameter check refuses two declarations with own static parameters (or one beside a generic trait's functional method without its own), the load check re-reads them on declared domains by No Duplicates, Return Type and Meet, each over all its instances, and loads them if all three hold. Its first step reads two same-named generic functions with matching static parameters at one shared symbolic instance, and two instances of one generic object as unextendable object types; this can wrongly find exclusion (`o[\T\](x: P[\T\])` vs `o[\T\](x: Q[\T\])`), so walk re-reads such an exclusion over the instances and withdraws it where instances do not exclude, then treats the pair as refused. It keeps the exclusion when: the static arguments of two instances of one generic type cannot be equal; the pair still excludes with parameters renamed apart; or every generic type both extend forces equal static arguments (so `Array`/`ImmutableArray` exclude via `ReadableArray`). For the Meet Rule it searches for a covering third declaration only where, position by position, the types are equal, or one is a static parameter, or both are instances of one generic type matching likewise; type parameters are made fresh under their bounds (F-bounds read). Size-generic pairs one inside the other load (via `SymbolicNat.unifyStaticArg`). Pairs whose domains exclude read whole load, if neither has its own `where` clause.
**Conditions:** Walk, at load. A pair the parameter check orders is re-read only for No Duplicates (F-274). Return Type Rule detail in F-275. Varargs pairs not re-read (F-257). Plain declarations at `Tg[\3\]`/`Tg[\4\]` refused (R-416). R-539 limits the Meet search. A plain declaration inside an own generic's domain differing only at object types goes to F-375.
**Consequence:** Generic overload pairs load under walk when they satisfy the three rules on declared domains; a worker should not expect the 2019 paper's set (R-539) or `where`-clause pairs read whole (R-787) to load.
**Evidence:** Many tests listed (load and dispatch; withdrawal refusals; loading programs); expected failure `XXXOverloadExistentialMeetWalk`; `h` pair observed once at `6f93de5d4`, no test; reports cited.
**Could not resolve:**
- "As its first step, it reads …" — unclear subject: the parameter-by-parameter check or the declared-domain reading.
- "two instances of one generic object as two object types that cannot be extended, so they exclude" — wording: at a *shared* instantiation the two instances are equal, so in what case do they exclude? I read it as instances with different static arguments, but not sure.
- The entry holds several subjects (first-step exclusion and its withdrawal, the three-rule re-read, the Meet search's limits, sizes, whole-type exclusion); each is followable, but it is long enough that I could not be certain which sentences are the entry's claim and which are pointers.

## F-253 — Walk infers a generic method's own static arguments at a call

**Established:** Under walk, a call to a generic method with no written static arguments infers the method's own static arguments from the arguments' run-time types, for dotted and functional calls, alone or overloaded (choice per F-26). A trait's generic method reads its bounds and conversion targets in the trait's method environment, so it takes the same instance as an object's would (e.g. a `ZZ32` and a `ZZ64` give `Box[\ZZ64\]`, the `ZZ32` converted); an unfixed bounded type parameter takes its bound. An inherited generic functional method is chosen beside the object's plain one where only it applies.
**Conditions:** Where inference with conversion fails (argument outside a bound), walk falls back to unification; for a trait's method this reads the trait's member environment (no parent) and gives a type error 'Cannot unify …'; for an object's method it stops with an internal error '** bug! Meet(Int, Shape) …' (R-?1).
**Consequence:** Generic methods can be called without static arguments under walk; an argument outside a bound gives an internal error for an object's method instead of a type error. Lets `distribute` over `K` run nested reductions (F-248).
**Evidence:** `tests/MethodStaticArgInference.fss`, `MethodStaticArgOverloadedReceiver.fss`, `MethodStaticArgDeclaredDomain.fss`, `NestedReductionFusion.fss`, `TraitGenericMethodInference.fss`, `InheritedGenericFunctionalMethodBesidePlain.fss`; reports cited.
**Could not resolve:**
- "R-?1" — a placeholder, not a row number; a worker cannot look the defect up.
- "the trait's method environment" vs "the trait's member environment" — two walk environments with different behaviour, neither defined; I cannot tell how they differ.
- "a `ZZ32` and a `ZZ64` give `Box[\ZZ64\]`" — the method's signature is not given, so the example cannot be checked; wording.
- "the skeptic's capture" — process term, undefined.

## F-257 — Walk names the broken rule in a refusal after a declared-domain reading

**Established:** When walk's load check refuses a pair after reading it on declared domains, the message names the rule: "fails the Return Type Rule:", "fails the Meet Rule:", or "fails because their parameter lists have the same types" (No Duplicates). Pairs read this way: F-252, F-27, F-318, F-375 kinds, and two generic dotted methods' symbolic instances one inside the other (F-405). Ordered pairs are read only for No Duplicates (F-274). Pairs not read so keep the parameter check's message.
**Conditions:** Not read so: varargs, different lengths, errors while reading instances, two functional methods of generic traits (R-780), and the instance pair of an explicit instantiation (`XXXGenericOverload2`). The first two messages contain "not found" because walk's reading is narrower than the rules (R-539, R-779).
**Consequence:** A `load_exception_contains` key can name the rule; the message wording does not tell whether a pair loads.
**Evidence:** Tests listed per rule; report sections 1, 3.
**Could not resolve:**
- "The first two contain the words 'not found'" — what is "not found" (a meet? an instance?) is not said; the report has the full text. Wording, minor.

## F-258 — Both paths read exclusion over the whole parameter type, by existential reduction

**Established:** Walk and the compiled checker decide whether two declarations (one or both generic) exclude by reading the whole tuple of parameter types: a value in both domains has, at each position, one instance of each generic type there, so their static arguments are equal; the domains exclude if those equalities cannot all hold, or if at the forced instance some position's types exclude. Walk: `domainsExcludeTogether` (in the Meet branches of `genericPairValid` and the generic-beside-plain reading); it reads no `where` clause, varargs or unequal lengths, no `comprises`; at the forced instance, two types still mentioning a static parameter are apart only if an object type faces a type it cannot be, or two traits are separated by `excludes`. Checker: `OverloadingOracle.excludes` asks `emptyED` beside `subtypeED` (bounds not read) and `meetEmptyWithBounds` (F-277).
**Conditions:** On the interpreter's library `emptyED` was never reached (`subtypeED` found all 691 tested meets empty). Paths differ on: two type parameters with excluding bounds (R-786, open); such a pair with a `where` clause (walk refuses, checker accepts; R-787); a pair walk's parameter check reads apart and the checker refuses (R-788).
**Consequence:** Overloads at different instances of one generic type can be valid when the whole-type reading separates them; do not assert either path on R-786.
**Evidence:** `tests/GenericPairExcludesTogetherWalk`, `GenericPairForcedObjectApartWalk`, `compiler_tests/GenericPairExcludesTogether`, `GenericPairSharedSupertypeExclusion` (accept); `tests/GenericPairFreeArgumentWalk`, `GenericPairObjectSupertypeOverlapWalk`, `compiler_tests/XXXGenericPairFreeArgument` (refuse); report sections 2, 5, 7.
**Could not resolve:**
- "existential reduction", "the existential reduction's first premise alone" — concept from the papers that I lack; not in the skill. I followed the walk description but could not say what the checker's "first premise" checks.
- "reads bounds where `mayBeEqual` and `meetParams` read them" — implementation pointer; I cannot say where that is.
- "a type that neither the object type nor any type it extends may be" — wording; read as "a type that is not the object type or any of its supertypes".

## F-274 — Walk refuses two declarations with equal declared domains by No Duplicates

**Established:** Under walk, two declarations with equal declared domains are refused by the No Duplicates Rule when one has own static parameters and the other has its own or none, even if the parameter-by-parameter check orders them (it treats a type parameter as strictly below its bound, so it orders `h[\T extends Number\](x: T, y: T)` before `h(x: Number, y: Number)`). An `Any`-bounded type parameter counts: `g[\T\](a: T)` beside `g(a: Any)` is refused on both paths (F-296).
**Conditions:** Walk at load; message "fails because their parameter lists have the same types".
**Consequence:** Do not write a generic beside a plain declaration at its bound.
**Evidence:** `tests/GenericBesideGenericSameDomain`, `GenericBesidePlainSameDomain`, `NoDuplicatesRuleWalk`, `NoDuplicatesRuleSizeWalk`; reports cited.
**Could not resolve:** none.

## F-275 — Walk reads the Return Type Rule at one instance of the outer generic, and when that suffices

**Established:** Under walk, for two refused own-generic declarations one inside the other, the load check checks the Return Type Rule at one instance of the outer one — the instance walk infers at the inner one's parameter types — and refuses unless that instance stands for every applicable one (since an inner argument could select a smaller outer instance). It stands for all when: (1) every static parameter the outer return type names is fixed by a static argument of one of its parameter types; or (2) the outer returns one of its own type parameters and the inner either returns its own type parameter that is the whole type of at least one of its parameters and appears in no other parameter type except at positions where the outer's type is that returned parameter, or has, at such a position, an object type below which its return type lies.
**Conditions:** Walk at load. Both examples (`Shape`/`Round`/`Circle`) are refused, and the compiled checker refuses both too.
**Consequence:** Write such pairs to fit case 1 or 2 or expect "fails the Return Type Rule".
**Evidence:** `tests/GenericReturnRuleOuterParamWalk`, `GenericReturnRuleInvariantWalk` (refused), `GenericReturnRuleHoldsWalk` (load and dispatch); skeptic section 2.
**Could not resolve:** none blocking; case 2's condition needed two reads, and I checked it against both examples successfully.

## F-318 — Walk reads an own generic beside a generic trait's functional method as two own generics

**Established:** Under walk, where the parameter check refuses an own generic function beside a functional method (without own static parameters) of a generic trait, walk reads the pair as two own generics on declared domains, the trait's static parameters standing for the method's. In `domainsExcludeTogether`, `self` of a directly self-typed trait (`X` bounded by the trait at `X`, no `comprises` or only `...`) is read as `C[\X\] & X`. So a program's generic operators between an array of a number type and a number load and run beside a self-typed additive group's own, as on the compiled path.
**Conditions:** Not read so: a trait self-typed through another self-typed trait, and a method with its own static parameters (R-999, R-1221). Walk applies no extender rule (P-146), so an object extending a self-typed trait at a type it is not a subtype of loads and runs one of two fitting declarations (R-893). The checker refuses a generic function more specific than such a method that walk loads (R-894, open).
**Consequence:** Vector/scalar operator overloads load under walk; make each extender of `T[\A\]` an `A` (`interpreter.md`).
**Evidence:** `tests/ExclusionVectorScalarWalk`, `ExclusionArrayScalarLibraryShapeWalk`, `GenericBesideTraitMethodInsideWalk`, `GenericInsideTraitMethodWalk`; refusals `ExclusionVectorScalarOverlapWalk`, `GenericInsideTraitMethodReturnRuleWalk`; report sections 1, 2, 4.
**Could not resolve:**
- "a `comprises` clause … that lists only `...`" — language concept I lack (`comprises { ... }` as an open/elided list); not in the skill.
- "the extender rule of P-146" — resolved only through `interpreter.md` line 74 (an extender of `T[\A\]` must be an `A`).

## F-375 — Walk reads generic-beside-plain over object types by the Return Type Rule

**Established:** Under walk, a plain declaration whose domain is inside an own generic's declared domain is read on declared domains even when the two lists differ only at object types (which the team's shortcut treated as excluding): it loads if the plain result is below the generic's by one of three readings, else is refused naming the Return Type Rule. Tuple results at object arguments compare element-wise. Two plain lists keep the team's shortcut, so `f(x: Number): ZZ32` beside `f(x: ZZ64): String` still loads (R-697). `FTraitOrObject.enforceValueness` refuses a declared type that is not a value type below a value type. With the number types merged with their objects, every generic-beside-plain pair over them goes through this reading.
**Conditions:** A declaration with no written return type is not judged (R-1044); `comprises` is not read. Choices at defaults: no `comprises`, no judging without a return type, the value-type check, the three readings.
**Consequence:** Write return types on plain declarations beside generics; expect the plain-plain shortcut to still load invalid pairs.
**Evidence:** Seven tests under `ProjectFortress/tests/` listed; three reports cited.
**Could not resolve:**
- "by one of three readings that the report gives" — the readings are the rule's substance and are not stated; a worker cannot tell from the entry which pairs load.
- "against the Subtype Rule" — rule name not defined in the skill (the skill names No Duplicates, Return Type, Meet); possibly the Return Type Rule. Concept/wording.
- "refuses a declared type that is not a value type below a value type" — wording: which declared type (a trait/object declaration extending a `value` type without being one?), and how it relates to the overload reading.
- "one step that both refuses the invalid pair that loaded and loads the valid pair that was refused" — wording: which pairs.
- "the five number types" — which five of the eight sibling number types is not said.

## F-155 — Walk and overloads over instances of one generic type differing in a static argument

**Established:** Under walk, two declarations over instances of one generic type that differ only in a static argument load only if they are generic; two plain ones are refused ("are unrelated"; `Tg[\3\]` vs `Tg[\4\]`, R-416). Generic ones load where the whole-type reading finds the instances apart (F-252). A rank-specialised declaration inside an index-generic one loads and dispatches (`k[\I\](a: Array[\RR64,I\])` beside `k[\nat n\](v: Vector[\RR64,n\])`).
**Conditions:** The `k` and `h` results come from single runs with no test. The probe's `×` was refused beside `MultiplicativeRing.×` before R-341's fix, not run since.
**Consequence:** Make such overloads generic; do not count on the unmeasured shapes.
**Evidence:** No test; `apl/mg/NOTES-swap.md` item 5; report section 5.
**Could not resolve:**
- "load only where the declarations are generic" — a necessary, not sufficient, condition, as the next sentence shows; wording could mislead.
- "rank-specialised" / "index-generic" — inferred from the example (fixed-rank `Vector` vs `Array` generic in its index type), not defined.

## F-174 — The specification states the 2011 overloading model

**Established:** The specification states that declarations of one name may differ in static parameters and that a generic declaration is read as one declaration over all its instances within bounds, with the three rules (No Duplicates, Return Type, Meet). It marks one further restriction as the compiled path's, not the language's: two generic declarations in the more-specific relation with as many static parameters must declare them of the same kinds by position, and the return types must relate when parameters are matched by position. "Principles of Overloading" forbids overloading a functional whose single parameter's type is a type parameter with `extends Any` written; an unwritten bound is exempt. Both paths refuse it (`checkBoundAny`, walk).
**Conditions:** Neither path runs every set the rules allow; Appendix I names R-1048, R-537, R-539, R-779, R-780.
**Consequence:** The specification is the authority; the positional restriction is an implementation limit, not a language rule. Do not write `T extends Any` on a single-parameter overloaded functional.
**Evidence:** `Specification/advanced/overloading.tex` sections named; decision record sections 3, 4.
**Could not resolve:**
- "so the checker refuses an override whose return type reorders its static parameters" — "override" in a passage about overloads: two readings (an `override` declaration, or loosely the more specific overload). Wording.

## F-223 — The specification's No Duplicates Rule is the papers' non-strict rule

**Established:** The specification's No Duplicates Rule is the papers' (2011, 2019) non-strict one: two declarations of one name may not each be applicable to every call the other is. The compiled checker applies it, including to functional methods at any `self` position and to abstract methods, and to symbolic operators. It refuses such pairs with "There are multiple declarations of f with the same parameter type", naming the first-written declaration's domain.
**Conditions:** Builds P-26 (the papers' later rule governs). Walk's refusals by the rule: F-274.
**Consequence:** Two functional methods with the same domain at different `self` positions, or abstract beside concrete, are refused compiled.
**Evidence:** Six `compiler_tests/XXXNoDuplicatesRule*` tests listed; reports cited.
**Could not resolve:**
- "where the revival's earlier wording, 'not each more specific than the other' over a strict relation, held for every pair" — wording; I read "held for every pair" as "was satisfied by every pair, so it refused nothing", but it could mean "applied to every pair". It is also history inside an entry, which `records.md` says entries do not hold.

## F-?1 — Walk refuses an undeclared operator in a chain at load

**Established:** Under walk, an operator that nothing declares, used as in `x APPROX y`, is refused at load with the compiled path's message 'Operator APPROX is not defined.'; the checker refuses it statically.
**Conditions:** Walk; "used in a chain".
**Consequence:** A test can match that message on both paths.
**Evidence:** `tests/UndeclaredChainOperatorWalk.fss`; report section cited.
**Could not resolve:**
- "F-?1" — placeholder number; the entry cannot be cited.
- "used in a chain such as `x APPROX y`" — `x APPROX y` has one operator; I cannot tell whether the claim holds for any infix use or only where walk parses it as a chained comparison (`forChainExpr`, `interpreter.md`). Wording/limit unclear.

## (no number) — An import adds an api's declarations to the importing unit's overload set

**Established:** On both paths, importing an api adds its declarations of a name to the unit's overload set for that name, alongside the unit's own and the library's (P-181: every visible declaration). Compiled: an on-demand import adds them once and drops names in its `except` list. Walk: overloads of one name from two imported apis are checked as one family; two imported declarations of one signature both load and walk runs one by no rule (R-1147). An import alias binds nothing on either path (R-1181).
**Conditions:** Gaps: the checker still reads an on-demand api's declaration of a name the unit imports by name from another api (R-813); an `except` listing an infix operator leaves it imported on both paths (R-814). The `AplCore` observation (its `≡`/`≢` merging with the library's) was on a filled cache; on an empty cache walk refuses it at `<` vs `StandardPartialOrder` (R-342). No gated program or model line imports `AplCore`.
**Consequence:** Expect imported overloads to merge with local and library ones; avoid aliases and `except` on infix operators; walk claims are untested.
**Evidence:** `compiler_tests/OperatorPrefixInfixImport`, `ImportExceptOverload` (compiled); walk observed only; three reports cited.
**Could not resolve:**
- No entry number: cannot be cited.
- "on-demand import" — language concept I lack (read as `import A.{...}`, importing everything); not in the skill.
- "An import alias binds nothing" — wording: does the alias name stay unbound, or the original? Read as the alias stays unbound.
