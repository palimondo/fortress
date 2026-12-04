# Cold read: overloading chunk

Read: `runs/chunks/overloading/clean.txt` (30 entries, all facts; the last has no number). Context used: `CLAUDE.md`, `fortress-repo` SKILL.md, and its `references/interpreter.md`, `compiler.md`, `records.md`, `tests-writing.md`. Nothing else.

A general point that touches several entries (F-27, F-75, F-80, F-223, F-296): the skill defines an `XXX` test as an expected failure that "asserts the answer that the specification gives, and fails today", i.e. a defect. Several entries use `XXX` compiled tests to "pin the rules' right refusals", which is a correct refusal, not a defect. The mechanics in `tests-writing.md` ("each command must fail") allow this, but the reader cannot tell from an entry alone whether an `XXX` name marks a defect or a correct refusal unless the entry says so (F-75 does; F-27 does not).

---

## F-26: under walk, a generic beside another declaration is chosen by declared domain

- **Established:** At a call where two declarations apply and at least one has static parameters of its own, walk picks the one whose declared domain (parameter types, each type parameter standing for itself under its bound) lies strictly inside the other's. Source order does not decide. In every other case (neither inside, equal, or no own static parameters), walk compares the instances that the call makes. Generic dotted methods among a receiver's overloads are chosen the same way. If the chosen declaration is generic and needs a conversion for some argument, walk converts and dispatches again, so the most specific declaration for the converted values runs; except for an overloaded dotted method, and for an argument position whose conversion `Coercions.coercionFor` does not find (e.g. a tuple converted element by element), where the first choice is kept.
- **Conditions:** Walk only. "Own static parameters" = generic function, generic constructor, or a functional method with static parameters inside a trait/object that has none. Functional methods of a generic trait/object are compared on their instance; two of them nested one inside the other stop with an error when an extending object is first instantiated (R-780).
- **Consequence:** A worker can rely on walk choosing the inner declared domain; must not rely on declaration order; must expect a re-dispatch after a conversion into a generic, except in the two named cases.
- **Evidence:** `tests/DispatchDeclaredDomain.fss`, `DispatchConvertedAgain.fss`; report `compile-ladder/rung-walk-dispatch/REPORT.md` 5.1, 5.2.
- **Could not resolve:**
  - "save two generic ones one inside the other": "generic ones" can be read as functional methods *of a generic trait* (R-780, which `interpreter.md` describes) or as functional methods *with static parameters of their own* (R-779's case). The cited row settles it only if one already knows R-780. Unclear wording.
  - "two whose bounds differ only in the api of a type of one simple name keep the object's (F-405)": I could not parse this. I guess it means two generic dotted methods (one in a trait, one in an object?) whose bounds name the same simple type name from different apis, and walk keeps the object's declaration, but "keep" (choose? keep both? override?) is unclear. Unclear wording.

## F-27: walk's load check reads two more kinds of refused pair again

- **Established:** When walk's parameter-by-parameter load check refuses a pair, it looks again at two kinds: (a) a generic declaration beside a plain one, read on declared domains; (b) two plain top-level functions whose overlap other declarations cover through `comprises` clauses. The cover test splits the overlap, position by position, along `comprises` clauses; each combination of parts must lie inside the domain of one plain declaration that lies below both; several may share the cover; an unsettled search refuses. Kind (a) passes when one declared domain lies strictly inside the other and the inner return type lies below the outer one; if neither lies inside, it needs the same cover, or declared domains that exclude read whole (F-258). Equal declared domains are refused (F-274). Walk still refuses the valid three-generic example of the POPL 2019 paper (R-539).
- **Conditions:** Walk, at load. Kind (b) is top-level functions only, not methods.
- **Consequence:** Such pairs now load if they meet these conditions; a valid three-generic set like the paper's still fails.
- **Evidence:** `tests/ComprisesMeetWalk.fss`, `ComprisesMeetViaExclusion.fss`, `ComprisesCoverReturn.fss`, `GenericBesidePlainReturnParam.fss`, expected failure `XXXGenericBesidePlainReturnRule.fss`; report `rung-walk-dispatch/REPORT.md` 5.3, 5.4.
- **Could not resolve:**
  - How this load check "builds P-46" (a conversion never changes which declaration runs when one already fits). The link between a load-time overload check and a dispatch rule about conversions is not explained. Unclear wording.
  - Whether kind (a) also applies to methods or only to top-level functions; the "not methods" limit is attached only to kind (b). Unclear wording.
  - What `XXXGenericBesidePlainReturnRule.fss` pins: under walk an `XXX` test is either a refusal walk misses or a run that fails. The entry does not say which defect (or row) it records. Unclear wording.
  - "a declaration without static parameters that lies below both": I read "below both" as "its domain lies inside both pair members' domains"; reasonable but not stated.

## F-269: walk checks a program's library-operator declarations only for two or more, and only cold

- **Established (as stated):** Under walk, a program's own declarations of an operator name that the library also declares are checked against the library's only when the program declares two or more of that name, and only with a cold cache. One such declaration is not checked. When checked, they could be refused beside the library's generic declarations even when more specific (the `Matrix`-specialised `×` of `apl/mg/elemwise_nat_probe.fss` was refused).
- **Conditions:** Cold cache (R-342): walk caches a component before running this check and skips the check for a component read back from cache. Both behaviours were observed before commit `c41c3d2b0`, which fixed R-341 (admitting a program's generic operator beside a self-typed trait's functional method); the probe was not rerun.
- **Consequence:** A test that relies on this check must run from an empty cache (`COLD_CACHE=1`, per `interpreter.md`).
- **Evidence:** observations only, no gated test; `rung-library-comments/REPORT.md` 4 (a gated run that met a warm cache), `rung-walk-generic-pairs/REPORT.md` 5.
- **Could not resolve:**
  - Whether the title still holds. "Both were observed before `c41c3d2b0`, which fixed R-341, the row that held them": if R-341 held both behaviours and is fixed, the "two or more" condition and the refusal may both be gone, yet the title states them in the present tense. I cannot tell which part is current. Unclear wording (validity).
  - "a component that it reads back": the program's component or the library's? `interpreter.md` says the check is skipped when the *library's* entries are read from cache and deleting the program's own entries does not bring it back. The entry's wording reads the other way. Unclear wording.

## F-291: under the bound `Any`, the compiled path handles tuple and arrow static arguments

- **Established:** With unbounded type parameters now bounded by `Any`, the compiled path compiles, loads and runs generics instantiated at tuple and arrow types exactly as when `extends Any` was written (same class names from the class loader, same `javap` output as the old `extends Any` programs under the old default `Object`). So the switch costs no run-time work for these shapes. A generic dotted method with one tuple parameter runs.
- **Conditions:** Measured once, on: generic functions, objects, traits, dispatch to a generic arm, `typecase`, at a pair or an arrow, static argument written or inferred. Exceptions: `()` fails whatever the bound (R-339); a generic operator whose one parameter is the type parameter, applied to a tuple, fails (R-1056). Not tested: the one library's own tuple instantiations, tuples of 3+, nested tuples, generic functional methods at a tuple, natives receiving tuples. With `extends Object` written these shapes are refused, or pass unchecked where the static argument is written (R-470).
- **Consequence:** A worker may use tuple/arrow static arguments on the compiled path for the measured shapes; must not assume the unmeasured ones work; avoid `()` as a static argument and the R-1056 shape.
- **Evidence:** no gated test; `perf-probes/bound-any-compiled/REPORT.md`.
- **Could not resolve:**
  - "generic arm": "arm" is not defined in the skill; I read it as one declaration of an overloaded set. Unclear wording (term).
  - "`()` fails": fails at which stage (compile, load, run) is not said. Unclear wording.

## F-49: under walk, a value form and a function form of one name dispatch by run-time type

- **Established:** If a name has one overload taking a value and one taking a function, walk chooses by the argument's run-time type. With an element type `Any`, a function passed as "the value" goes to the function overload: `fill` on an `Any` array, given a function, stored the function's results (`c[1] = 11`), not the function.
- **Conditions:** Walk; observed once by probes no longer in the tree. The compiled checker refused the probe's pair (`E extends Any`): in a trait as invalid overloading (an arrow is an `E`), at top level by the `extends Any` rule (F-174). The library has no such pair: `fill` takes a value, `tabulate` a function (F-158).
- **Consequence:** Do not overload one name on a value and a function at a type that admits functions; keep `fill`/`tabulate` separate.
- **Evidence:** probes `FillWalk`, `FillBoxAny` (gone); `reviews/fill-overloads-ways.md` section 2.
- **Could not resolve:**
  - Whether walk ran the *same* pair the checker refused. F-174 says both paths refuse an overloaded functional whose one parameter is a type parameter written `extends Any`; if walk's probe wrote `E extends Any` too, walk should have refused it at load. Perhaps walk's refusal covers only a function's own type parameter, not a trait's `E`, but the entry does not say. Unclear wording.
  - "a value form and a function form": inferable from the `fill` example (`fill(v: E)` vs `fill(f: I -> E)`?) but never written out. `c` is not named either. Minor.

## F-50: the compiled checker allows overloads differing in static parameters

- **Established:** The checker follows the OOPSLA 2011 model: overloads may differ in static parameters, and it refuses as ambiguous only the pairs it cannot prove unambiguous. It cannot prove: pairs over open traits (no `excludes`/`comprises` closes them), or pairs whose domains exclude only through the no-two-instances exclusion rule plus a bound (F-277). It also refuses some pairs the paper accepts, through its Return Type Rule and its positional rule (F-75).
- **Conditions:** Compiled checker. Other gaps owned elsewhere: two generic arms on a bare type variable fail compiled (F-174, R-537); walk runs an arm whose size the call leaves unfixed (size unbound) where the checker drops the arm or refuses the call (F-69, R-400).
- **Consequence:** A worker should expect refusals for pairs over open traits and should close traits with `excludes`/`comprises` to get a pair accepted.
- **Evidence:** spec states the model (F-174); `reviews/overload-static-params-ways.md` 2, 3. No test named in this entry.
- **Could not resolve:**
  - "the exclusion rule": I took it to be SKILL.md's "no type may extend two instantiations of one generic trait", which the skill calls "This exclusion rule". Resolvable with the skill.
  - "two generic arms on a bare type variable": "arm" undefined; "bare type variable" read as a parameter whose whole type is a type parameter (F-174 calls R-537 "two generic declarations whose bounds differ"). Unclear term.
  - "walk runs an arm whose size the call leaves unfixed, with the size unbound": which arm, which size, and what "the checker drops the arm" means are not explained. Unclear wording.

## F-75: the checker's Return Type Rule over every instance, and its positional rule

- **Established:** The checker checks (1) the Return Type Rule over every instance of the less specific declaration, leaving out only instances that cannot meet the other's domain, and only where the less specific one has a bare type parameter at a position where the more specific one has an object type; (2) a positional rule: two generic declarations in the more-specific relation with equally many own static parameters must agree on their kinds by position, and the more specific return type must be a subtype of the other's with parameters matched by position. So `ident[\T\](x: T): T` beside `ident(x: Circle): Circle` is accepted and runs (F-376), but the tuple form `ident(x: (Circle, Circle))` is wrongly refused (R-1048). On the interpreter's library (number types merged with their objects), neither rule refuses any pair (F-53).
- **Conditions:** The equal-count scope and kind comparison are a rung's choices; the width of the left-out instances is a worker's choice. The 2011 paper leaves out every instance whose domain is `Bottom`, which is wider.
- **Consequence:** Tuple-of-objects beside a generic is refused today (defect); the narrower-than-paper width is a choice, not a decision of the curator.
- **Evidence:** `compiler_tests/OverloadGeneric*`, `OverloadBoundNamesForced`, `OverloadReturnObjectDomain` (accept); `XXXOverloadReturnEveryInstance`, `XXXOverloadReturnObjectDomainOtherType`, `XXXOverloadGenericObjectDomainByPosition`, `XXXOverloadPermutedStaticParams` (correct refusals); `XXXOverloadReturnTupleDomain` (R-1048). Reports cited.
- **Could not resolve:**
  - Title says "save those whose domain cannot meet an object type"; body narrows this to the case where the less specific one has a type parameter as a whole parameter type opposite an object type. The title alone reads wider. Unclear wording (title vs body).
  - "the distance holds no return-type or overloading error": I read "the distance" as the distance stage's table. Probably right, not stated.
  - "rung": used as a unit of work ("the rung's choices") but not defined in the skill. Minor.

## F-76: the checker accepts the spec's `comprises` Meet Rule example by a coverage check

- **Established:** The checker accepts the specification's `comprises` example of the Meet Rule (`overloading.tex`, "The Meet Rule for Functions") via a coverage check used only in overload checking, not in subtyping. Coverage refuses a pair when a compared declaration has static parameters (R-546). A call whose argument's static type is a closed trait (below it, above its listed types) and whose most specific declarations tie without coercion is typed by the intersection of their return types, when none of the tied declarations and none of the more specific ones the call may run has static parameters. On the compiled path a method call on such an intersection-typed value runs on the conjunct holding the checker's chosen declaration (F-386); a generic instantiated at an intersection dies at load (R-559). The checker checks a `comprises` clause only at the closed trait's immediate subtypes, so a type in another component below a generic subtrait escapes (R-487).
- **Conditions:** Compiled checker; P-60's reading (several declarations below two overloads together serve as their meet); F-408 handles other ties.
- **Consequence:** A worker can rely on value-level coverage for plain declarations; must avoid generics in a covered family and intersection instantiations on the compiled path.
- **Evidence:** `compiler_tests/*Comprises*`, `*CoverageReturn*`; decision record sections 3, 4.
- **Could not resolve:**
  - "a call whose argument's static type lies below closed traits and above the types that they list by the intersection of the return types": the attachment of "by the intersection" is ambiguous on first read (to "types a call", not to "list"). Resolvable; unclear wording.
  - "the boundary of the text": I read it as "the limit stated in Appendix I's `revival-meet` entry". Probably right, not stated.

## F-77: the one library repairs its refused overload families with its own exclusions

- **Established:** The interpreter's library adds `excludes` clauses to make refused overload families acceptable: `StandardMin`, `StandardMax`, `SequentialGenerator`, `FilterGenerator` exclude `HasRank`; `String` excludes `AnyMultiplicativeRing`; `TotalComparison` extends `StandardMinMax` (P-98). Its `seq` pairs pass by the functional-method rule (F-80). Using marker traits instead would give two ordered types several minimal common supertypes, and walk then finds no generic declaration for arguments with several (R-589): a marker copy stopped walk on `same[\T\](a: T, b: T)` at a `ZZ32` and a `String`.
- **Conditions:** The one library; both paths.
- **Consequence:** Keep these exclusions; do not replace them with marker traits.
- **Evidence:** `tests/LibraryOverloadFamilies.fss`; `rung-overload-families/REPORT.md` section 4, D1.
- **Could not resolve:**
  - "refused overload families": refused by which check (checker, walk, or both) is not said. Unclear wording.
  - "Marker traits instead": what marker-trait repair was the alternative is not described; I inferred it from the consequence. Unclear wording.
  - `TotalComparison extends StandardMinMax` is listed among the "exclusions" but is an extension; why it belongs is not said. Minor.

## F-80: the checker judges functional methods by the Meet Rule for Functional Methods per providing type

- **Established:** For two functional methods of one name, abstract included, the checker requires each type that provides both to provide their meet, computed without the `self` parameter. The No Duplicates Rule refuses an abstract functional method beside a concrete one with the same parameter types (F-223). All operators, symbolic included, are checked (F-281). A pair provided only by an object expression is unchecked (R-570).
- **Conditions:** Compiled checker; "provides" per F-88.
- **Consequence:** A type that inherits two overlapping functional methods must declare their meet.
- **Evidence:** `compiler_tests/FunctionalMethodMeet*`, `XXXFunctionalMethodMeetAbstractSibling`, `XXXNoDuplicatesRuleAbstract`, `XXXFunctionalMethodMeetOperatorChecker` (refusals the spec asks for); reports cited.
- **Could not resolve:**
  - "The checker's overloading memo keys a verdict on whether the pair is of dotted methods ... so a pair accepted at the top level is not reused unchecked in a trait that provides it": the entry is about functional methods, which are not dotted; the consequence (top level vs in a trait) only follows if "dotted methods" means "methods" in general. Read two ways. Unclear wording.

## F-281: the checker checks overloading of every operator, symbolic ones included

- **Established:** All three loops of the checker's overloading check (top-level set, a trait's provided methods, their overriding return types) admit every operator via `isCheckedName`. The export check reads every operator too, each under its declared name only (F-287). Outside its trait, a self type whose `comprises` clause lists types at a `where`-clause variable is read as the trait type, so `AnyList`'s `||` is checked. The count and distance stages run this check.
- **Conditions:** Compiled checker.
- **Consequence:** Symbolic operator overloads must satisfy the overloading rules on the compiled path (unlike walk, F-142).
- **Evidence:** `compiler_tests/XXXSymbolicOperatorOverloadUnrelated`, `ComprisesWhereFunctionalMethodChecker`, `XXXComprisesWhereFunctionalMethodBounds`, and the stages; reports cited.
- **Could not resolve:**
  - "each under its declared name only": under which other name could an operator be read? (An alternate spelling? An alias?) Unclear wording.
  - "a self type whose `comprises` clause lists a generic type that gives a member's body also compiles (F-384)": "a generic type that gives a member's body" I could not parse with confidence. Unclear wording.
  - "(F-53, their values)": minor; I read it as "F-53 gives the stages' values".

## F-265: no static parameter of the interpreter's library is bounded by `Object`

- **Established:** The interpreter's library writes no `extends Object` bound on any static parameter, so no library declaration hits walk's internal error for a tuple, `()` or arrow outside such a bound (R-471). Result-only parameters are unbounded (P-48, F-84). Six `FortressLibrary` functions write `extends Any`: `cast`, `instanceOf`, `identity`, `shared`, `localize`, `copy` (the api declares the first five so and holds `copy` in a comment). The spec's examples and the compiler tests do write `extends Object`.
- **Conditions:** Interpreter's library (`Library`, `ProjectFortress/LibraryBuiltin`).
- **Consequence:** Do not add an `Object` bound to the library; do not copy one from spec examples or compiler tests.
- **Evidence:** `git grep -nE '\[\\[^\\]*extends +Object' -- Library ProjectFortress/LibraryBuiltin` prints nothing; `rung-result-bounds/REPORT.md` 10.
- **Could not resolve:** none ("result-only parameters" read as static parameters that appear only in the return type).

## F-277: the checker's exclusion test reads `self` and top-level static parameters specially

- **Established:** In the overloading *exclusion test only*, the checker reads `self` of a trait self-typed through its F-bound as `C[\X\] & X`, and each static parameter at the top of the two domains' meet as its declared bounds; every other overloading rule uses the plain signatures. In a trait whose `comprises` lists types, `self` is also read as the trait met with the union of those types (F-225). `tint` remains refused because `Box[\Bottom\]` is in both domains (R-786, open); R-713's pair is accepted and runs while walk refuses it (open).
- **Conditions:** Compiled checker; builds P-157.
- **Consequence:** Self-typed trait operators beside a program's generic functions can be accepted on the compiled path; R-786 and R-713 remain open with no settled answer.
- **Evidence:** `compiler_tests/Exclusion*`, `XXXExclusion*`, `OverloadTwoBoundsClosedTraitExclusion`; `rung-self-type-exclusion/REPORT.md` 1, 2, 4.
- **Could not resolve:**
  - "The second arrow is made from the declaration's own parameters ... only where they differ from `parameters()`": no first arrow is mentioned; what the "arrow" is and why there are two is not explained. Unclear wording.
  - "the bounds are read in one more conjunct of the reduction's constraint, alone and never beside the parameter": "the reduction" (presumably F-258's existential reduction) and "alone and never beside the parameter" I could not resolve. Unclear wording, and a language/paper concept I lack.
  - "a batch's choice at a default": I read as "a choice a batch made where no decision existed". Probably right.
  - "the vector pairs' shape": not defined here; F-318 seems to describe it. Unclear wording.
  - "F-bound" / "self type comes from its F-bound": a language concept not in the skill, though "self-typed trait" is (`AdditiveGroup[\T\]`). Resolvable by inference.

## F-296: `fortress compile` bounds an unbounded type parameter by `Any`

- **Established:** `Shell.useCompilerLibraries()` turns off the extends-`Object` pre-desugaring, so all commands that call it (`compile`, `link`, `build`, `typecheck`, `api`, `compare`, `parse`, `unparse`, `disambiguate`, `desugar`, `grammar`, `test-coercion`) read an empty `extends` as `Any` (P-42). Consequently `g[\T\](a: T)` beside `g(a: Any)` is refused by the No Duplicates Rule. Until the switch-over, a generic that prints or concatenates a value of such a parameter onto a `String` must write `T extends Object` (prelude's `||`, `print`, `println`). `XXXOverrideGenericReturnTypeNotSubtype` writes `T extends Object` because under `Any` its `override` would override nothing.
- **Conditions:** Compiled-path commands; the prelude limit lasts until the switch-over.
- **Consequence:** In compiled tests, write `T extends Object` for printing/concatenating generics; expect the No Duplicates refusal for `T` beside `Any`.
- **Evidence:** `compiler_tests/ImplicitBoundAny`, `XXXNoDuplicatesRuleUnboundedBesideAny.test`; `rung-bound-any/REPORT.md` 2, 5, 6, 9.
- **Could not resolve:**
  - "The distance stage's default setting, `compile`, reads that bound at each run (F-289)": what a "setting" of the distance stage is, and that one is named `compile`, is not in the skill. Unclear wording.
  - "keep their values respelled: `XXX6bu`, `XXX6bv` and `XXXInferCallArgumentControls` pin the new text": I read it as "the tests keep what they check, with their expected message text updated". Probably right.

## F-142: walk checks the Meet Rule for Functional Methods at load, per providing type

- **Established:** At load, walk checks every trait, object and object expression: each pair of functional methods it provides (declared or inherited, minus what its `override`s override) must have their meet provided. A generic type is checked through one stand-in type. The check skips pairs whose parameter types mention a static parameter, pairs provided by a supertype whose type mentions one, and symbolic operators (`+`, `||`), which the compiled checker does check (R-611, F-281).
- **Conditions:** Walk, at load.
- **Consequence:** Symbolic-operator meets are enforced only on the compiled path; the library already declares `EmptyString`'s `opr ||(self, _: EmptyString)`.
- **Evidence:** `tests/FunctionalMethodMeet*`; `rung-walk-meet/REPORT.md` 1, 7; `perf-probes/symbolic-operators/REPORT.md` 1.5.
- **Could not resolve:**
  - "Widened to them at `d212b2c1f`, the check refused only `EmptyString`'s `||` at load": read two ways. Either the widening to symbolic operators landed at that commit (then the earlier "Symbolic operators ... are skipped" is wrong), or it was a probe commit that did not land (consistent with `interpreter.md`). Unclear wording.
  - "(F-145)" as the source for the stand-in: F-145 says only that a generic object is not checked for abstract coverage. The pointer seems off; `interpreter.md` describes the stand-in. Minor.

## F-145: walk refuses an object that leaves an inherited abstract method uncovered

- **Established:** At load, walk refuses an object whose bodies at narrower parameter types do not together cover an inherited abstract method's parameter types, with `comprises` clauses read (each position split along the clauses; every combination of parts must fall inside one body). An unsettled search refuses (cycle, symbolic type, unreadable type, 10,000 steps or 4,096 combinations). Generic objects are not checked (R-665). An object whose one covering body has a static parameter of its own is wrongly refused (R-728; the compiled path runs it). The checker covers the same way and within the same bounds, except where own static parameters stop its split (R-725).
- **Conditions:** Walk at load (P-147); non-generic objects.
- **Consequence:** Cover inherited abstract methods by plain bodies; avoid a generic body as the only cover under walk.
- **Evidence:** `tests/AbstractMethod*Walk` (incl. `AbstractMethodCoverUnsettledWalk`), `compiler_tests/AbstractMethodCoveredPairs`; reports cited.
- **Could not resolve:** none.

## F-147: walk refuses an `override` that overrides nothing

- **Established:** An inherited declaration is overridden when each of its parameter types (not `self`) is a subtype of the `override`'s and not all are equal (the traits chapter's "strict subtype"). At an instance of a generic trait extended by a non-generic object, equal types still count. Walk checks a generic type's `override` once, at its declaration. An object inherits nothing that a trait's `override` overrides, so an object below an abstract `override` with no body is refused ("does not define an abstract method declared in type W"). Walk misses some bounds in object expressions and in generic types extending a type under a `where` clause, so there it accepts some `override`s that override nothing (R-693, R-1214).
- **Conditions:** Walk at load.
- **Consequence:** An `override` must be strictly wider than what it overrides, except at a ground instance of a generic trait; an abstract `override` needs a body below it.
- **Evidence:** `tests/Override*Walk.fss`, `AbstractOverrideUndefinedWalk`, `OverrideGenericInstanceEqualTypesWalk`; `rung-walk-override/REPORT.md` 1.
- **Could not resolve:** none.

## F-252: walk reads a refused pair of own generics again on its declared domains

- **Established:** When walk's parameter check refuses two declarations with own static parameters, or one beside a generic trait's functional method without its own, walk re-reads the pair over all instances of each by the No Duplicates, Return Type (F-275) and Meet Rules, and loads it if they hold. Its first step reads two same-named generic functions with one static-parameter list at one shared symbolic instantiation, and two instances of one generic object as non-extendable object types; such exclusions are then re-checked over the instances and withdrawn when the instances do not exclude (e.g. `o[\T\](x: P[\T\])` beside `o[\T\](x: Q[\T\])` with `P[\T\] excludes { Q[\T\] }` is refused, since a type can extend `P[\ZZ32\]` and `Q[\String\]`). A withdrawn pair is then read on declared domains. Plain declarations on two ground instances of one generic type (`Tg[\3\]`, `Tg[\4\]`) are refused (R-416); generic ones so typed load where F-258 finds them apart. For the Meet Rule, walk only looks for a covering third declaration under narrow positional conditions (R-539). Varargs pairs are not re-read (F-257).
- **Conditions:** Walk at load. Exceptions noted: a plain declaration inside an own generic's declared domain differing only at object types is read on declared domains (F-375); a pair the parameter check orders is re-read only for No Duplicates (F-274); a pair excluding when read whole loads if neither has its own `where` clause (R-787).
- **Consequence:** Valid generic pairs mostly load; expect refusals for R-416 and R-539 shapes.
- **Evidence:** many tests (load and dispatch, withdrawal refusals, loads) listed in the entry; `rung-walk-generic-pairs/REPORT.md` 1, 5; `rung-walk-overload-if/REPORT.md` 1, 9; one `h` pair observed once at `6f93de5d4` with no test.
- **Could not resolve:**
  - "two generic functions of one name and one list of static parameters": "one list" meaning identical names, identical bounds, or same count? Unclear wording.
  - "Instances of one generic type exclude only where ... Any other exclusion stands where ... Or, read at the shared instantiation, it stands where ...": the logical structure (which conditions are alternatives, which apply to which kind of exclusion) took several readings; I believe: same generic type → static args must be unequal; otherwise → exclusion survives renaming apart, OR every shared generic supertype forces equal args. Unclear wording.
  - "This search reads a bound that names its own parameter from the declarations, so two such bounds meet": could not parse. Unclear wording.
  - The `SymbolicNat.unifyStaticArg` sentence: its role in this fact (a condition? a mechanism? a defect?) is not stated. Unclear wording.

## F-253: walk infers a generic method's own static arguments from run-time types

- **Established:** Under walk, a call of a generic method without written static arguments infers them from the arguments' run-time types, for dotted calls as for generic functions, alone or among overloads (choice per F-26). A trait's generic method reads its bounds and conversion targets in the trait's method environment, so it takes the same instance as the same method in an object (a `ZZ32` and a `ZZ64` give `Box[\ZZ64\]`, the `ZZ32` converted; an unfixed bounded parameter takes its bound). A generic functional method inherited from a trait is chosen beside the object's plain one where only it applies. When inference with conversion finds no instance (argument outside a bound), walk falls back to unification: for a trait's method this gives walk's type error 'Cannot unify ...'; for an object's method it gives an internal error '** bug! Meet(...) not a singleton' where a type error is due.
- **Conditions:** Walk.
- **Consequence:** Generic method calls can omit static arguments under walk; the team's generic `distribute` can run nested reductions (F-248).
- **Evidence:** `tests/MethodStaticArgInference.fss`, `MethodStaticArgOverloadedReceiver.fss`, `MethodStaticArgDeclaredDomain.fss`, `NestedReductionFusion.fss`, `TraitGenericMethodInference.fss`, `InheritedGenericFunctionalMethodBesidePlain.fss`; reports cited.
- **Could not resolve:**
  - "(R-?1)": a placeholder, not a ledger row number. The internal-error defect has no citable row here. Unclear wording (broken reference).
  - "the trait's method environment" vs "the trait's member environment, which has no parent": two environments, not defined in the skill; I inferred that the first has the bounds and the second does not. Language-implementation concept I lack.
  - "`distribute` over `K`": `K` is not defined. Minor.

## F-257: walk names the broken rule when a declared-domain reading refuses a pair

- **Established:** When walk refuses a pair after reading it on declared domains (cases in F-252, F-27, F-318, F-375, and two generic dotted methods nested by declared domain, F-405), the message names the rule: "fails the Return Type Rule:", "fails the Meet Rule:" (both contain "not found", since walk's reading is narrower than the rules, R-539, R-779), or "fails because their parameter lists have the same types". Pairs not read on declared domains keep the parameter check's message (e.g. "with generic type, at least one pair of parameters must have excluding types"): varargs, different lengths, an error while reading instances, two functional methods of generic traits (R-780), explicit-instantiation pairs (`XXXGenericOverload2`). The message does not decide which pairs load.
- **Conditions:** Walk at load.
- **Consequence:** A `load_exception_contains` key can match the rule's name; the message is not evidence of validity.
- **Evidence:** tests listed per rule; `rung-walk-trait-method-bounds/REPORT.md` 1, 3.
- **Could not resolve:** none.

## F-258: both paths read exclusion of generic pairs over the whole parameter type

- **Established:** For two declarations with static parameters, both paths decide exclusion over the whole parameter tuple: a value in both domains must, at each position, have one instance of each generic type the two parameter types are or extend, forcing static arguments equal; the domains exclude if these equalities cannot all hold, or if at the forced instance some position excludes. Walk does this in `domainsExcludeTogether` (no `where`, varargs or different lengths). The checker uses `emptyED` (no bounds) beside `subtypeED`, plus `meetEmptyWithBounds` (F-277). On the library, `emptyED` was never reached (all 691 meets the count stage tests were shown empty by `subtypeED`). The paths differ on: bounds that exclude (R-786, open), a pair with a `where` clause (R-787), and a pair walk's parameter check reads apart but the checker refuses (R-788).
- **Conditions:** Pairs with static parameters; listed differences.
- **Consequence:** Do not assert either path's answer on R-786; expect walk to refuse a `where`-clause pair.
- **Evidence:** `tests/GenericPairExcludesTogetherWalk`, `GenericPairForcedObjectApartWalk`, `compiler_tests/GenericPairExcludesTogether`, `GenericPairSharedSupertypeExclusion` (accept); `tests/GenericPairFreeArgumentWalk`, `GenericPairObjectSupertypeOverlapWalk`, `compiler_tests/XXXGenericPairFreeArgument` (refused); `rung-existential-reduction/REPORT.md` 2, 5, 7.
- **Could not resolve:**
  - "existential reduction" and "the existential reduction's first premise": a type-theory concept from the papers, not in the skill. Language concept I lack.
  - "an object type apart from a type that neither it nor a supertype of it may be, and no `comprises` clause": I could not parse the conditions confidently (one side an object type, the other a type the object cannot be, and no `comprises` clause involved?). Unclear wording.

## F-274: walk refuses equal declared domains by the No Duplicates Rule

- **Established:** Under walk, two declarations with equal declared domains (one with own static parameters, the other with or without) are refused, "fails because their parameter lists have the same types", even when the parameter check orders them (it reads a type parameter as strictly below its bound, so it would order `h[\T extends Number\](x: T, y: T)` before `h(x: Number, y: Number)`). `Any` as an implicit bound counts: `g[\T\](a: T)` beside `g(a: Any)` is refused on both paths.
- **Conditions:** Walk at load; the checker agrees for the `Any` case (F-296).
- **Consequence:** Do not overload a generic beside a plain declaration over its bound.
- **Evidence:** `tests/GenericBesideGenericSameDomain`, `GenericBesidePlainSameDomain`, `NoDuplicatesRuleWalk`, `NoDuplicatesRuleSizeWalk`; reports cited.
- **Could not resolve:** none.

## F-275: walk's Return Type Rule for nested generics at one instance of the outer one

- **Established:** When walk's parameter check refuses two own-generic declarations one inside the other, walk checks the Return Type Rule at one instance of the outer one (the one its inference finds at the inner one's parameter types), and refuses unless that instance stands for all applicable instances. It does in two cases: (1) every static parameter in the outer return type is fixed by a static argument of one of its parameter types; (2) the outer one returns one of its own type parameters, and the inner one either returns its own type parameter that is the whole type of some parameter and appears only at positions where the outer has that returned parameter, or at such a position has an object type below which its return lies. Otherwise "fails the Return Type Rule". Examples with `Shape`/`Round`/`Circle` are refused on both paths.
- **Conditions:** Walk at load; pairs of own generics nested by declared domain.
- **Consequence:** Some valid pairs may be refused (the reading is narrower than the rule); write return types that satisfy one of the two cases.
- **Evidence:** `tests/GenericReturnRuleOuterParamWalk`, `GenericReturnRuleInvariantWalk` (refused), `GenericReturnRuleHoldsWalk` (load and dispatch); `rung-walk-generic-pairs/SKEPTIC.md` 2.
- **Could not resolve:** none (dense, but resolvable; I checked both examples against the two cases).

## F-318: walk reads an own generic beside a generic trait's functional method as two own generics

- **Established:** Where the parameter check refuses an own generic function beside a functional method of a generic trait (method without own static parameters), walk reads the pair as two own generics, the trait's static parameters standing for the method's. In the exclusion meet, `self` of a directly self-typed trait (parameter `X` bounded by the trait at `X`, no `comprises` or one listing only `...`) is read as `C[\X\] & X`. So a program's generic operators between an array of numbers and a number, beside a self-typed additive group's own, load and run as on the compiled path.
- **Conditions:** Walk at load. Not for a trait self-typed through another self-typed trait, nor a method with own static parameters (R-999, R-1221). Walk applies no extender rule of P-146 (R-893); the checker refuses a generic more specific than such a method that walk loads (R-894, open).
- **Consequence:** Make each extender of `T[\A\]` an `A`; do not assert R-894 either way.
- **Evidence:** `tests/ExclusionVectorScalarWalk`, `ExclusionArrayScalarLibraryShapeWalk`, `GenericBesideTraitMethodInsideWalk`, `GenericInsideTraitMethodWalk`, refusals `ExclusionVectorScalarOverlapWalk`, `GenericInsideTraitMethodReturnRuleWalk`; `rung-walk-vector-scalar/REPORT.md` 1, 2, 4.
- **Could not resolve:**
  - "a `comprises` clause ... that lists only `...`": the ellipsis form of `comprises` is not in the skill. Language concept I lack.
  - "extender rule of P-146": not stated here; inferable from `interpreter.md` (an extender of `T[\A\]` must be an `A`).

## F-375: walk's Return Type Rule for a generic beside a plain declaration over object types

- **Established:** A plain declaration whose domain lies inside an own generic's declared domain is read on declared domains even when the lists differ only at object types (where the team's shortcut assumed exclusion). It loads if the plain result lies below the generic's by one of three readings (in the report), else is refused in the rule's name. Tuple results compare element by element. A declaration with no written return type is not judged (R-1044); `comprises` is not read. Two plain lists keep the team's shortcut, so `f(x: Number): ZZ32` beside `f(x: ZZ64): String` loads (R-697). `FTraitOrObject.enforceValueness` refuses a declared type that is not a value type but lies below one, and accepts a type parameter's symbolic type. With the number types merged into objects, a valid generic-beside-plain pair at `ZZ64` loads.
- **Conditions:** Walk at load. Choices at defaults: the coordinator's (no `comprises`, no-return-type unjudged), the batch planner's (value check, both directions in one step), a worker's (the three readings).
- **Consequence:** Write a return type on a plain declaration beside a generic; do not rely on walk to catch R-697.
- **Evidence:** seven `ProjectFortress/tests/...Walk.fss` tests listed; reports cited.
- **Could not resolve:**
  - "against the Subtype Rule": the other entries call it the Return Type Rule; whether "Subtype Rule" is the same rule or another is not said. Unclear term.
  - "the three readings": named but not given; a worker must open the report. Acceptable, but the fact cannot be applied from the entry alone.
  - "the repair of both directions in one step": which two directions is not said. Unclear wording.

## F-419: walk refuses a cyclic hierarchy and an undeclared operator at load, with the checker's message

- **Established:** Walk refuses at load: traits that extend each other (also via generic instances, or a trait extending its own instance), 'Cyclic type hierarchy: Type X transitively extends itself.', once an instance's supertypes are computed (an uninstantiated generic pair still loads); and an operator nobody declares, 'Operator APPROX is not defined.'
- **Conditions:** Walk at load; generic cycles only once instantiated.
- **Consequence:** A refusal test can match these messages.
- **Evidence:** `tests/CyclicTraitHierarchyWalk.fss`, `CyclicGenericTraitHierarchyWalk.fss`, `CyclicSelfInstanceTraitHierarchyWalk.fss`, `UndeclaredChainOperatorWalk.fss`; reports cited.
- **Could not resolve:** none.

## F-155: under walk, array overloads differing only in element type load only when generic

- **Established (as stated):** Under walk, overloads over arrays that differ only in element type load only when generic. Plain ones are refused like `g(b: Tg[\3\])` beside `g(b: Tg[\4\])` ("are unrelated", R-416). Generic ones load where the whole-parameter-type reading finds the `Array` instances apart (F-252's `h` pair, observed once). `k[\I\](a: Array[\RR64,I\])` beside `k[\nat n\](v: Vector[\RR64,n\])` loaded and dispatched once, no test. The `apl` probe's `×` passed its own pair, then was refused beside the library's `MultiplicativeRing.×` before R-341's fix (F-269), not rerun.
- **Conditions:** Walk.
- **Consequence:** Make such array overloads generic.
- **Evidence:** observations only, no gated test; `apl/mg/NOTES-swap.md` item 5; `rung-walk-generic-pairs/REPORT.md` 5.
- **Could not resolve:**
  - The evidence does not match the title: the plain case is shown only by analogy with `Tg[\3\]`/`Tg[\4\]`, which differ in a size argument, not an element type, and `Tg` is not an array; the `k` pair is `Array` beside `Vector`, not two arrays differing only in element type. Whether two plain array overloads by element type were ever refused is not stated. Unclear wording (claim vs evidence).
  - "rank-specialised `×`" here vs F-269's "`Matrix`-specialised elementwise `×`": presumably the same probe declaration. Minor.

## F-174: the specification states the 2011 overloading model

- **Established:** The specification states that overloads may differ in static parameters and that a generic declaration is read as one declaration over all its instances within its bounds (P-45, P-42). "Declarations with Static Parameters" states the No Duplicates, Return Type and Meet Rules, plus one restriction marked as the compiled path's, not the language's: kinds agree by position, and return types are compared by positional matching. "Principles of Overloading" forbids overloading a functional whose one parameter's type is a type parameter with `extends Any` written; an unwritten bound is exempt; both paths refuse it. Appendix I's "Overloading with static parameters" lists failing sets: R-1048, R-537, R-539, R-779, R-780.
- **Conditions:** Specification text; neither path runs every set the rules allow.
- **Consequence:** The positional restriction is an implementation limit, not language; the listed rows are known gaps.
- **Evidence:** `Specification/advanced/overloading.tex` sections cited; `rung-spec-overloading/decision-record.md` 3, 4. No test named.
- **Could not resolve:**
  - "so the checker refuses an override whose return type reorders its static parameters": the paragraph is about overloads (one generic more specific than another), but says "override". Read two ways: an `override` declaration, or a more specific overload. Unclear wording.
  - "a functional": I read it as a function or functional method; the skill does not define the noun. Minor.

## F-223: the specification's No Duplicates Rule is the papers' non-strict rule; the checker applies it

- **Established:** Two declarations of one name may not each be applicable to every call the other is (the 2011 and 2019 papers' rule). The checker applies it to functional methods at any `self` positions, abstract ones included: e.g. two functional methods at different `self` positions, or abstract beside concrete, are refused, "There are multiple declarations of f with the same parameter type", naming the first-written domain. Symbolic operators too (`opr ||(self, y: S)` beside `opr ||(x: S, self)`). Walk's refusals: F-274.
- **Conditions:** Compiled checker.
- **Consequence:** Do not declare a functional method twice at the same domain by moving `self`.
- **Evidence:** `compiler_tests/XXXNoDuplicatesRule`, `XXXNoDuplicatesRuleSelfPositions`, `XXXNoDuplicatesRuleSelfPositionsPlain`, `XXXNoDuplicatesRuleAbstract`, `XXXNoDuplicatesRuleAbstractSelfPositions`, `XXXNoDuplicatesRuleSelfPositionsOperator`; reports cited.
- **Could not resolve:**
  - "non-strict": the entry does not say what the strict rule would be, so the contrast is lost; the defining sentence is clear on its own. Unclear wording (minor).

## (no number): an import adds an api's declarations to the importing unit's overload set

- **Established:** On both paths, an import puts the api's declarations of a name into one overload set with the unit's own and the library's (P-181: every visible declaration). In the checker, an on-demand import (`import A.{...}`) adds them once and leaves out names its `except` lists; but the check still reads an on-demand api's declaration of a name imported by name from another api (R-813), and an `except` listing an operator leaves it imported on both paths (R-814). Under walk, two imported apis' overloads are checked as one family, and two imported declarations of one signature load, walk running one body arbitrarily (R-1147). Import aliases bind nothing (R-1181). Importing `AplCore` under walk merges its `≡`/`≢` with the library's (booleans give `false`/`true`) on a warm cache; on a cold cache walk refuses it at AplCore's `<` (R-342). No gated program or microGPT line imports `AplCore`.
- **Conditions:** Both paths, with the listed gaps.
- **Consequence:** Avoid duplicate signatures across imported apis, operator `except`s, aliases, and `AplCore` in gated programs.
- **Evidence:** `compiler_tests/OperatorPrefixInfixImport`, `ImportExceptOverload`; reports cited.
- **Could not resolve:**
  - The entry has no F- number, so it cannot be cited. Unclear (record form).
  - "on-demand import": not defined in the entry; `compiler.md` ("Imports") defines `import A.{...}`, so resolvable.
