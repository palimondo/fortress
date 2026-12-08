# Cold read of the rewritten entries (climb batch 38b, record landing)

File read: `explorations/compile-ladder/climb-batch-38b/record-landing/clean.txt`, 25 entries (24 facts, 1 position).
Context used: `CLAUDE.md`, the `fortress-repo` skill's `SKILL.md`, and its `references/` `compiler.md`, `gate.md`, `records.md`, `interpreter.md` ("What walk checks"), `tests-running.md`, `tests-writing.md` and `library.md` (by search). No record file, history, git or report was read. Cross-references to entries outside this file (F-42, F-288, P-60 and so on) could not be followed; where an entry's meaning depends on one, I say so.

## F-53

- **Established:** The latest landed gate is climb batch 38b's. At that gate the compiled checker finds no errors on two measures of the interpreter's library. (1) The distance to the switch-over is 0. It counts the checker's distinct errors over fourteen components and their apis, runs every checker stage on each component whatever the earlier stages found, and sorts the errors into root-cause classes (`#class` rows, assigned by `tools/distance/classify.py`). At 0 there are no classes and no sites. (2) The checker count is 0. It covers only `FortressLibrary` and the apis it imports, and stops each unit at its first failing stage, except for a "held tie". The run ends clean, and both tables read `#crash none`.
- **Conditions:** The numbers belong to the tree at that gate. The title ("the last landed gate") stops being true when the next gate lands, unless the entry is rewritten. A rise in either measure is reported but never makes the gate red by itself. The count stage does make the gate red in three cases: a crash line that no rung's manifest declares (`expectedCheckerCrash`), a table with no total, or a stale shadow. A stale shadow means the tracked `StaticChecker` no longer matches the checksum that `run.sh` keeps for its instrumented copy in `checker-count/shadow-src/`.
- **Consequence:** The baseline for both measures is 0, so a worker reports any error that a change adds. A change that makes the checker crash on the library has to declare the crash in its rung's manifest, or the gate goes red. A change to `StaticChecker` has to bring the shadow copy and its checksum up to date, or the gate goes red. The entry does not say how to do that. The comparison tables are `compile-ladder/climb-batch-38b/gate/distance.txt` and `checker-count.txt`. The site list, `compile-ladder/gate/distance-sites.tsv`, is empty.
- **Evidence:** The two tables of climb batch 38b's gate. Detail on the classes is in `perf-probes/prelude/distance-triage.md` section 2.
- **Could not resolve:**
  - "twelve, and `List`'s two imports, `CovariantCollection` and `OneShotFlag`": the twelve are not named, so I cannot list the fourteen components from this entry. Unclear wording (it depends on F-288).
  - "the distance checks `value object Char` and the `FortressLibrary` component to their end": `Char` is a declaration, not a component, and I cannot tell why it is singled out or what "to their end" is set against (an earlier crash, an earlier stop?). It depends on F-334, "the checker's new order", which I cannot read. Unclear wording.
  - "save a held tie (F-42)": the entry does not define "held tie". The skill's `compiler.md` ("The checker's time") describes the case, where 'Ambiguous call' errors among a component's own declarations let the overloading check run anyway, so I could resolve it there. The term itself is not in the skill.
  - "a crash line that no rung declared in its manifest": the skill does not define "rung" or "manifest", so I cannot tell where a manifest lives or who writes it. This is a workflow concept I lack.
  - "stale shadow": the entry defines it but does not say why an instrumented copy exists or how a worker refreshes the checksum. The consequence is unclear.
  - "a table with no total": `compiler.md` says a `#stopped` table (no `#total`) also makes the gate red. I cannot tell whether this item means that case or a missing table. Two readings.

## F-71

- **Established:** There are three `typecase` forms that might give a variable a clause's type:
  - The clause-binding form, `typecase e of y: T => ...`, gives its binder type `T` at every clause, on walk and on the compiled path. The library writes it this way (its `cast`).
  - The shorthand, `typecase x of T => ...`, with no binder, works on both paths. On the compiled path, the checker rebinds `x` at type `T` at each clause whose guard is a type (not a pattern) strictly below `x`'s type. `x` must be immutable, not `self`, and "unqualified".
  - The binding form, `typecase x = e of ...`, gives the type on neither path. The parser reads `x = e` as an equality, so the selector is a comparison. Only the specification's grammar has this form, and a team note there says the section awaits a pattern-matching proposal.
- **Conditions:** The shorthand has limits on the compiled path:
  - At a clause type that `x`'s type does not extend (the meet is an intersection), `x` keeps its own type, so using it as a `T` is refused. Walk runs the program (R-1294, a defect).
  - A tuple of variables is not narrowed. This was read in the code, and no run shows it.
  - A clause that does not use `x` as a `T`, as in the library's `instanceOf`, is accepted.
- **Consequence:** Use the clause-binding form `x': T =>` wherever the clause type is a trait that the variable's type does not extend. The shorthand is safe only for clauses below the variable's type. Do not write the binding form: its reading is the curator's to decide (R-1209).
- **Evidence:** Tests `compiler_tests/TypecaseNarrowsVariable`, `TypecaseUnrelatedClauseMembers` and `TypecaseUnrelatedClauseRuns`. `XXXTypecaseNarrowsToIntersection` records the refusal at an intersection. No test gates the binding form.
- **Could not resolve:**
  - The title says the shorthand gives the type "on both paths", but the body limits it on the compiled path (intersections, tuples). Read alone, the title overstates the claim. Unclear wording.
  - "immutable unqualified variable": I read "unqualified" as a plain local name, not `a.b` and not an api-qualified name. Unclear wording.
  - "no test gates the binding form's refusal": "refusal" conflicts with "parses as the equality `x = e`". Is a program in that form refused (by which phase, with what message), or does it compile as a `typecase` over a Boolean? Two readings.
  - "a clause whose meet with the variable's type is an intersection": every meet can be written as an intersection. I read it as "the clause type is neither below nor above the variable's type". This is a language concept (how the checker forms meets) that I lack.
  - The entry does not describe how walk gives the shorthand its type. It is only implied by "both paths".
  - The Detail heading "R-1128's rebinding at an intersection breaks programs the base runs (fixed, contested)": I cannot tell what is fixed and what is still contested. I infer from the limits that the rebinding at an intersection was taken out.

## F-80

- **Established:** On the compiled path, when a type provides two functional methods of one name (abstract declarations included), the checker applies the Meet Rule for Functional Methods in that type. The type must also provide a declaration at their meet, with the parameter lists compared without the `self` parameter. In addition, the No Duplicates Rule refuses an abstract functional method beside a concrete one with the same parameter types in the same trait (F-223). The check covers every operator, symbolic ones included (F-281). The checker's overloading memo keys each verdict on the context's signatures and on whether the pair is of dotted methods (F-43). So a pair accepted at the top level is checked again in a trait that provides it.
- **Conditions:** Compiled checker only. The entry says nothing about walk. The skill's `interpreter.md` says walk checks this rule only for identifiers and for operators named by a word.
- **Consequence:** A type that has two functional methods of one name, declared or inherited, must provide their meet. Symbolic operators are not exempt. Do not put an abstract functional method beside a concrete one with the same parameter types in one trait. What a type provides is F-88's subject; object expressions are F-442's.
- **Evidence:** Gated by `compiler_tests/FunctionalMethodMeet*`, and by the refusals that the specification asks for: `XXXFunctionalMethodMeetAbstractSibling`, `XXXNoDuplicatesRuleAbstract` and `XXXFunctionalMethodMeetOperatorChecker`.
- **Could not resolve:**
  - "Meet Rule for Functional Methods": the skill names the rule but does not state it. "Must provide their meet, compared without the `self` parameter" is terse. The meet of what, the two parameter lists? And does "without the `self` parameter" mean that the self position is dropped from the comparison, or that `self`'s type is ignored? A language concept I lack.
  - "It checks every operator, symbolic ones included": "It" can mean the No Duplicates Rule (the sentence before) or the checker's Meet Rule check. Unclear antecedent.
  - "the context's signatures": I cannot tell what the context is (the providing type? the enclosing unit?). Unclear wording.
  - These `XXX` tests stand for refusals the specification asks for, so they record correct behaviour. The skill's definition of an `XXX` test ("fails today") would make a cold reader take them for defects. `tests-writing.md`, "Writing an `XXX` test", resolves it: a compile-time refusal is written as an `XXX` test. Still, an `XXX` name alone does not say whether it records a defect or the specification's answer, and this entry is one where the reader needs to know.

## F-88

- **Established:** The compiled checker uses the traits chapter's inheritance to work out what a trait or object provides, and what an `override` overrides:
  - A type provides its own methods and those of its immediate supertypes, less any that its own declarations override or repeat at the same parameter types. So an object below a trait that redeclares an inherited method as abstract must define that method.
  - It checks an overriding declaration's return type against the one it overrides.
  - It refuses an `override` that overrides nothing ('Invalid override of f in object B: ... does not override any inherited declaration.'). That includes an `override` at the inherited declaration's own parameter types, which overrides nothing. Walk does the same (F-147).
  - A declaration inherited through a conditional extension is read under the extension's `where` clause. So an `override` that overrides it only by the clause's bound does override it.

  The code generator uses the same reading (F-400). Object expressions are F-442's.
- **Conditions:** Compiled checker, using `STypesUtil.providedAndOverridden`.
- **Consequence:** Do not mark a redeclaration at identical parameter types `override`. An object under a trait that re-abstracts an inherited method must give it a body. An overriding return type must fit the overridden one.
- **Evidence:** Gated by `compiler_tests/Override*` and `XXXOverrideNothingCompiled`. Detail in three reports (`rung-checker-overloading`, `rung-override-compiled`, `rung-checker-overriding-export`).
- **Could not resolve:**
  - "its immediate supertypes'": the supertypes' own declarations, or everything they provide, transitively? I assume the latter. Unclear wording.
  - "less those that an own declaration overrides or repeats in its parameter types": I read "repeats in its parameter types" as "redeclares at the same parameter types". Unclear wording.
  - "It refuses an `override` that overrides no inherited declaration by `STypesUtil.providedAndOverridden`": "by" can attach to "refuses" (the code that refuses) or to "overrides". Unclear wording.
  - The entry never says when one declaration overrides another on the compiled path. Equal parameter types do not; F-147 states the strict-subtype rule only for walk. Whether the compiled checker uses the same rule is left to inference. Missing condition.
  - "an `override` that overrides it only by the clause's bound overrides it": cryptic, with no example. I read it as "the override's parameter type relates to the inherited one only once the `where` clause's bound on a static parameter is assumed". Unclear wording.

## F-255

- **Established:** The compiled checker's subtype relation reads conditional extension. Take an `extends` entry with a `where` clause that binds no variable and states only trait constraints, as in `List[\E\] extends LexicographicOrder[...] where { E extends StandardTotalOrder[\E\] }`. The type is a subtype of that parent exactly where the constraints hold.
  - Checked with the constraints assumed: the `extends` entry itself, an object's value parameters, and every member.
  - Checked without them: the static parameters, the declaration's own `where` clause, `excludes`, `comprises`, and the other `extends` entries.
  - A clause that binds a variable, or that holds a constraint other than a trait constraint, makes the parent unconditional.
  - An inherited declaration is read under the parent's condition for `override` (F-88).
- **Conditions:** Limits and departures:
  - A member checked under the condition can be called where the condition fails (R-773).
  - Walk and the compiled run time treat the extension as unconditional (R-774).
  - Code that goes through a type's parents, such as `TypeAnalyzer.ancestors`, never sees the conditional parent (R-1240).
  - Code that reads the clause itself, such as `TypeAnalyzer.excludesClause`, sees it at every instance (R-1252).
  - Neither of those last two changes a result on the library.
  - The overloading check reads an inherited declaration without the condition. It therefore refuses a generic trait's method beside a conditionally inherited one that the condition's bound would make exclusive; walk runs it (R-1302).
  - The disambiguator drops every trait's and object's `throws` clause and contract, so neither is checked (R-781).
- **Consequence:** The library can use conditional extension, as `List` does. Its `ZeroIndexed[\E\]` entry and its element-wise `opr =` stand outside the condition. Do not rely on the condition at run time, in ancestor queries, in `excludes` reasoning, or to separate an overload from a conditionally inherited method.
- **Evidence:** Tests `compiler_tests/CondExtendChecker`, seven `XXXCondExtend*Checker` refusals, `CondExtendInheritedMember`, and `tests/XXXConditionalExtensionTypeTestWalk`. Detail in two reports.
- **Could not resolve:**
  - "read as before: as a parent at every instance": "before" refers to an earlier state of the code, which a present-tense record should not need. I read it as "unconditionally". Unclear wording.
  - "holds trait constraints only": the entry does not define "trait constraint". `compiler.md` ("Conditional extension") gives the form `T extends SomeTrait`, so the skill resolves it.
  - The `throws`/contract sentence concerns every trait and object, not conditional extension. I cannot tell whether it limits this rule or is an aside. Unclear placement.
  - "those that go through the type's parents, as `TypeAnalyzer.ancestors`": "as" means "such as", so the entry names only one example of a class whose full extent it leaves open.
  - "neither moved a result on the library": I read it as "changes no checker result on the interpreter's library". Whether programs can see a difference is not said.
  - "reads an inherited declaration at the trait's static parameters alone": I read it as "with only the static parameters' declared bounds, not the extension's added constraint". Unclear wording.

## F-225

- **Established:** A self-typed trait is `C[\X\]` with `X extends C[\X\]`. Where such a trait has no `comprises` clause, or only `comprises ...`, the compiled checker gives `self` the type `C[\X\] & X` inside its method bodies.
  - Method signatures keep `self` at the plain trait type `C[\X\]`, also in the Return Type check of a redeclared getter or dotted method (F-394). The overloading check's exclusion test is the exception: it uses the meet (F-277).
  - The checker refuses an extender at a type other than itself: `object Bad extends Integral[\ZZ32\]` is refused, since `Bad` is not a `ZZ32`.
  - It accepts a trait whose own parameter is bounded by `C` and that extends `C` at that parameter, as the team's `Containment` mixins do. This is a default of the coordinator's that the curator has not decided.
  - In a trait whose `comprises` clause lists types, `self` in the bodies is the trait met with the union of those types. The signatures stay plain and the exclusion test uses the meet. This is a batch plan's default that the curator has not decided (fork K1).
  - In the library, the rule accepts every self-typed body except `Integral`'s `numerator`, which each integer type declares instead.
  - Walk has no such rule, and loads what the checker refuses.
- **Conditions:** Compiled checker only. Two parts are provisional defaults (the `Containment` extenders and the `comprises` reading). The prelude spells the self type `comprises T` on `StandardTotalOrder` and `Equality`. The entry says that spelling does not bind the one library.
- **Consequence:** Make every extender of a self-typed trait an instance at itself. In a body, `self` can be used as an `X`. In a signature, `self` is only the trait type. Do not copy the prelude's `comprises T` spelling into the one library. Compiled bodies that return `self` or call methods on an `X` value run by F-377's and F-385's mechanisms.
- **Evidence:** Gated by `compiler_tests/SelfType*` and `XXXSelfType*`. Detail in the `rung-self-type` and `rung-self-type-exclusion` reports.
- **Could not resolve:**
  - "a `comprises` clause ... that lists only `...`": the skill does not explain `comprises { ... }`, an elided or open comprises. A language concept I lack.
  - "a default of the coordinator's" and "a default of a batch's plan": I cannot tell whether a worker must follow these as if decided, or may depart from them. The skill says to carry out the curator's decisions and is silent on defaults. Unclear status.
  - "The rule accepts every self-typed body of the library but `Integral`'s `numerator`, which each integer type declares instead": one reading is that the rule refuses `numerator`'s body in `Integral`, so the library moved it to each integer type. The other is that `numerator` is exempt. I lean to the first. Unclear wording.
  - "That spelling does not bind the one library: Naden's last text suggests ... and Steele's message ... gives the self type as the trait met with the `comprises` clause, which this rule reads from the F-bound": I cannot follow the argument. How does Naden's proposal (a separate construct, only in bounds) show that the spelling does not bind? Does "does not bind" mean "is no precedent the one library must follow"? Unclear wording.
  - "A comprised object's functional method at a narrower return type than its trait's type checks": "its trait's type" probably means the return type declared in the trait. Unclear wording.

## F-242

- **Established:** The library fuses `SUM` with `MAX` and `MIN` through `SumReduction`'s two `distribute` overloads. Beside them stands `ActualReduction`'s generic `distribute`, which `SumReduction` inherits. Through the pair types `MaxSumReductionPair` and `MinSumReductionPair`, `Generator2` computes the maximum or minimum of sums in one pass.
  - This code adds no site to the distance. A `where` condition on each overload clears their four unmet bounds.
  - The generic `distribute` answers `PossibleReductionPair[\K\]` over its own `K`, so the two overloads, which answer a pair over `Maybe[\T\]`, pass the Return Type Rule.
  - The team's commented-out signature (`PossibleReductionPair[\R\]`) would only move those two errors to the generic.
  - Under walk, the generic (which replaced a catch-all `distribute(r: Any)`) keeps every fused answer. `MAX` and `MIN` over `SUM`, and `SUM` over `PROD`, still fuse.
  - The team's commented-out call `r.distribute[\L1\](q)` would, under walk, run only the generic, so nothing would fuse (F-433). This is inferred by reading; no run shows it.
- **Conditions:** Walk runs the fusion. The compiled checker only type-checks it, through the distance. No compiled run is claimed.
- **Consequence:** Keep the `where` conditions and the generic `distribute`. Do not restore the team's commented-out signature or call spelling. The fusion stays (P-151).
- **Evidence:** Gated by the distance stage and `tests/GeneratorDeclarations.fss` (walk). microGPT's two quick checks keep their answers. The commented spelling's effect is inferred from `tests/DottedStaticArgsPlainBesideGenericWalk.fss`.
- **Could not resolve:**
  - "fusion", "fuse", `distribute`: the entry does not say what it means for two reductions to fuse, or what `distribute` does, and the skill's `library.md` does not cover it. "`SUM` over `PROD` still fuse" is opaque to me. A library concept I lack.
  - "clears their four unmet bounds": which bounds (static-parameter bounds at which use?) and where they were unmet is not said. Unclear wording.
  - "answer a pair over `Maybe[\T\]`": I read "answer" as "return", and "a pair over `Maybe[\T\]`" as a reduction-pair type instantiated at `Maybe[\T\]`. Unclear wording.
  - "The fusion stays (P-151)": the skill ties P-151 to `where`-clause constraints. I cannot tell whether P-151 decides that the fusion stays, or only the `where` conditions it uses.
  - The title, "runs through", names no path. Only the body shows that the running is walk's. Unclear wording.

## F-268

- **Established:** The code generator emits an `extends` clause's static argument that is `Any`, a tuple type or an arrow type, including such types nested in each other.
  - `Any` is emitted as a `GETSTATIC` of the `ONLY` field of `Any`'s RTTI class. This was read in the code.
  - `Holder[\(Any, ZZ32)\]` and `Holder[\Any -> ZZ32\]` compile and run.
  - A method call and a `typecase` on such an object run.
  - A generic dispatch that reads the instance's RTTI at a tuple or arrow static argument dies (R-1300).
  - `Bottom`, `Self`, and a type with a dimension or unit are refused there. This was read in `CodeGen.generateTypeReference` and not run.
  - An array type written as its trait (`Array1[\RR64,0,3\]`, `Vector[\RR64,3\]`) compiles and runs with `FORTRESS_LIBRARY=one`. The abbreviation `RR64[3]` is refused by the checker on either library (R-1260).
- **Conditions:** Observed with an object that extends such a trait; no trait that extends one was run.
- **Consequence:** A worker can write `Any`, tuple and arrow static arguments in `extends`. Do not dispatch generically on such an instance's RTTI. Write array types in full, against the one library.
- **Evidence:** Tests `compiler_tests/ExtendsGenericAtAnyCompiled.test`, `ExtendsGenericAtTupleOfAny.test` and `ExtendsGenericAtNestedTuple.test`. `XXXTupleStaticArgDispatchCompiled` records the dispatch. Detail in three reports and a `SKEPTIC.md`.
- **Could not resolve:**
  - The entry conflicts with the skill. `compiler.md` ("What the compiled path cannot compile yet") says the code generator crashes where a tuple element or arrow part is itself a tuple or arrow (R-1158). The entry says such nesting compiles. I take the entry as current, but a worker reading both gets two answers.
  - "the object has the type of that instance": which object and which instance? I read it as "an object that extends `Holder[\(Any,ZZ32)\]` has that instantiated type at run time". Unclear wording.
  - "a generic dispatch that reads the instance's RTTI": I cannot tell which calls count (a call of a generic function whose static argument is inferred from the object?). A compiled run-time concept I lack.
  - "Observed in runs of an object that extends such a trait": "such a trait" could mean the array traits only, or every case above. Unclear scope.

## F-342

- **Established:** The compiled checker types a numeral at its own numeral type (`NaturalNumeral`, `RadixPointNumeral`) under both libraries. Where the place fixes no type, the numeral becomes its default:
  - The places that fix no type: an untyped binding, `Any`, `Object`, `Number`, an unbounded type parameter, a receiver, or a result with no declared return type.
  - The default is `ZZ32`, else `ZZ64` or `ZZ` by its value, or `RR64` with a radix point. A folded quotient of integer numerals is a `QQ`. So `(2.5).asRR64` is `RR64`'s getter and `(1/256).asRR64` is `QQ`'s.
  - A type parameter fixed only by numerals, and the branches of an `if` or `try` that end only in numerals, take the narrowest default that holds them all. Walk binds the numeral actually taken at its own default instead (R-1296, the curator's to decide).
  - The conversion into the default ranks as no coercion.

  Other rules:
  - Against the one library, an array literal of numerals only, with no static argument written, takes the narrowest default. One with a typed value or a negated numeral among its elements is refused at a `ZZ32` array type (R-1295). A declared element type other than the default is refused, though walk binds it (R-1151, the curator's). Array literals are only type-checked, because the code generator has none (R-1245).
  - Out of range, or rounding to an infinity, at a bounded number type is a static error, also inside a tuple and in result positions of `if`, `case`, `do` and `try`. Where nothing fixes a type, a radix numeral that rounds to an infinity at `RR64` is that infinity (R-980, the curator's).
  - A type with no coercion from the numeral's type refuses a numeral.
  - The numeral types may be written only as a parameter's type, never extended.
  - A numeral coercion's four numbers are `ZZ` where nothing fixes them (F-407).
  - A `typecase` selector keeps its numeral type (R-963).
- **Conditions:** Compiled checker (`KindEnv.getType`, `CoercionOracle.buildCoercion`, `Misc.scala` `numeralsAtDefault`). It builds P-173 and P-174, except P-174's four numbers at a call and across components.
- **Consequence:** Expect numeral defaults in untyped places. Do not bind a numeral array literal at a non-default element type, or a literal with a negative or typed element at a `ZZ32` array type. Do not extend the numeral types. Out-of-range numerals at bounded types fail the compile. Ties at a numeral are F-366's.
- **Evidence:** Tests `compiler_tests/LiteralDefaultCompiled` and `LiteralDefaultResultCompiled`, the `XXXNumeral*`/`XXXLiteralTypeUnwritable` refusals, `NumeralStaticDesignCompiled`, three `one_library_tests` array-literal tests, and `tests/expTest.fss` (a team test that passes compiled).
- **Could not resolve:**
  - "a literal with a typed value or a negated numeral among its elements is refused at a `ZZ32` array type, as `[k 2 3]` or `[-1 2 3]`": refused when bound at a declared `ZZ32` array type, or refused because its default would be `ZZ32`? Read the first way, `[-1 2 3]` at `ZZ32[3]` is refused, which is surprising, but R-1295 suggests it is a defect. Two readings.
  - "Each of a numeral coercion's four numbers": `library.md` shows four static parameters only for `RadixPointNumeral`'s coercion (`n, m, r, v`) and three for `NaturalNumeral`'s. "Four" fits only one of them. A language concept I partly lack.
  - "P-174's four numbers except at a call and across components (F-407)": I cannot tell what is not built at a call and across components. Unclear wording.
  - "where walk binds the taken numeral at its own default, its answer the curator's to decide": "its answer" could be walk's answer or the question's. I read it as "which path is right is the curator's to decide".
  - The entry holds many subjects (defaults, array literals, range errors, numeral-type writing, coercion numbers). It is hard to tell which limit belongs to which claim.

## F-380

- **Established:** On the compiled path, a numeral that ends a block, a `case`, an atomic expression or a `try`, or that stands in a tuple, is converted where it stands.
  - At a declared type (a return type, a typed binding, a parameter, an `if`'s other branch), the checker converts each of these by the type's own coercion of the numeral, so the code generator folds it into a constant: a numeral that ends a block after a local declaration, and each numeral element of a tuple. Out of range, such a numeral is a static error.
  - A numeral that is the value of an `atomic` or `tryatomic` expression, or stands in its body's result positions, converts inside the transaction. `tryatomic` is only checked, because the code generator stops there (R-353).
  - Where nothing fixes a type, these take the numeral's default type: a numeral ending a block after a local declaration or local function; a tuple's numeral elements; a `try`'s ending numerals, with or without `finally`, also after a declaration (F-440); and the elements of a `case`'s, `try`'s or atomic expression's numeral tuples at an untyped tuple binding.
- **Conditions:** Compiled checker. `tryatomic` is checked only.
- **Consequence:** A worker can end a block, `try`, `case` or atomic expression with a numeral at a typed or untyped place on the compiled path. An out-of-range value at a bounded type is a compile error.
- **Evidence:** Tests `NumeralEndsBlockAfterDeclarationCompiled`, `BlockEndsInTupleOfNumeralCompiled`, `TupleBindingIfBranchesCompiled`, `NumeralJoinBeyondRange` with its `XXX` file, four untyped-place tests, and three atomic-expression tests. Detail in two reports and their `SKEPTIC.md` files.
- **Could not resolve:**
  - The title names a `case`, but the declared-type paragraph lists only blocks, tuples and atomic expressions. I cannot tell whether a `case` or a `try` that ends in a numeral at a declared type converts in place. F-342 says only that such a numeral out of range is a static error. Unclear coverage.
  - "an `if`'s other branch" as a declared type: I read it as "one branch's type fixes the type of a numeral in the other branch". Unclear wording.
  - "converts where it stands": I read it as "the numeral itself is converted, not the block's value afterwards". The title's key phrase is left implicit.
  - "the four numeral joins of `impls/Functionals.scala`": the Detail pointer uses "numeral join" without defining it. Unclear wording.

## F-394

- **Established:** Take a getter or dotted method that a trait or object redeclares at the same parameter types as an inherited one. The compiled checker checks its return type against the declaration it hides, by the Return Type Rule (message 'should be a subtype of the'). Each receiver is read as the plain type that declares it (P-146, P-157). So a narrowing redeclaration below a self-typed trait compiles, and a widening one is refused, for getters also where the return type is inferred. Object expressions are checked too (F-442).
- **Conditions:** Compiled checker only. Walk does not check the pair, and runs a widening getter or dotted method (R-1305). In the one library's fourteen components, no getter widens: `NN32`'s `zero` and `one` and thirteen others return their inherited types. The library's other components still hold widening getters (R-1095).
- **Consequence:** Do not widen an inherited getter or dotted method; narrowing is allowed. Programs that walk accepts can fail this check when compiled.
- **Evidence:** Tests `XXXGetterReturnTypeNotSubtype`, `XXXInferredGetterReturnTypeNotSubtype`, `SelfTypedGetterNarrowedReturn`, `SelfTypedMethodNarrowedReturn`, `XXXSelfTypedMethodWidenedReturn` and two object-expression `XXX` tests. Detail in two reports and a `SKEPTIC.md`.
- **Could not resolve:**
  - "the declaration that it keeps from being inherited": a roundabout way of saying "the inherited declaration it hides". I understood it only on a second reading. Unclear wording.
  - The entry conflicts with the skill. `compiler.md` ("The checker's gaps", Return Type Rule) says the checker refuses a narrower return type where an object redeclares an abstract dotted method of a self-typed trait (R-1094). It also says object expressions' getters and dotted methods are not checked (R-1097). This entry says the opposite of both. A worker reading the skill and the record gets two answers.
  - "`NN32`'s `zero` and `one` and thirteen more getter declarations answer their inherited types": I cannot tell why these are named (did they once widen?) or what "answer their inherited types" adds beyond "do not widen". Unclear wording.

## F-396

- **Established:** The one library compiles to jars over a second set of run-time classes, and a program compiled against those jars runs on the compiled path with the JVM verifier on. Programs shown running: `Hello`, a varargs call, a range reduction and a string comparison.
  - Under `FORTRESS_LIBRARY=one`, the onelibrary track first compiles the fourteen components in one `.test` file (`OneLibraryComponents`).
  - The run-time classes that name library types come in two sets under one set of names: `ProjectFortress/build` for the prelude, and `ProjectFortress/build-one`, built by `ant compileAll` from `src-one`, for the one library. The second set goes first on the class path when the variable is set.
  - `src-one` holds twelve classes: `FBoolean`, `FCharacter`, `FException`, `FJavaArrayStore`, `FJavaBufferedReader`, `FJavaBufferedWriter`, `FJavaRR64ArrayStore`, `FJavaString`, `FValue`, `LibraryNames`, `MutableFValue` and `fortress.FortressLibrary`.
  - The one library's seven non-`QQ` number types, `Boolean`, `Char` and `FlatString` are objects whose classes the code generator writes over payload classes. All are value objects except `FlatString`, a reference object.
  - The number types need no class of the second set (F-388).
- **Conditions:** Holds for the programs that the listed tests run. F-?1 lists where runs still die or the checker refuses.
- **Consequence:** A change to one of the twelve classes needs the same change in its `src-one` copy (as `compiler.md` also says). A one-library run test belongs in `one_library_tests/` and depends on the fourteen components compiling first.
- **Evidence:** Eleven `one_library_tests/OneLibrary*.test` files. Detail in two reports. Those reports also cover a reduction over a zip, a `Vector`'s `copy` and `s[2:]`, which run.
- **Could not resolve:**
  - "which the class path puts first under the selection": "the selection" means `FORTRESS_LIBRARY=one`, which `compiler.md` makes clear. The entry's own wording is opaque. Unclear wording.
  - "F-?1": a placeholder number. It resolves to the last entry of this file, but it cannot be cited or looked up as written.

## F-34

- **Established:** Against the interpreter's library (the one library), the code generator refuses none of the declarations of the fourteen components that the distance stage checks. The measure runs in the distance stage's setting: checker failures caught per declaration, and "the bound `Any`". It ran on commit `f3439cf7ce` under `FORTRESS_LIBRARY=one`, without the measure's patch (`measure-hacks.patch`), and gave 0 refused, 754 emitted, no component failure. That matches the earlier result on `285efad802` with the patch.
- **Conditions:** The script has three blind spots:
  - It skips dispatch methods. So it does not reach `String`'s two `concatAndBalanceIfNecessary` calls with `s1 asif String`. `String`'s real compile ends clean, and both calls run the `(String, String)` body (F-325).
  - It counts a refused declaration only at its first wall, so a count above 0 can hide a second wall.
  - It runs no class it emits, so it cannot see a class that fails to load or fails the JVM verifier (F-?1).

  The measure was taken once on each code state.
- **Consequence:** The gate's `one_library_tests/OneLibraryComponents.test`, run first in the onelibrary track, compiles the fourteen to jars. A declaration the code generator refuses therefore turns the gate red (F-396). A worker needs runs, not this measure, to find load and verification failures. The command to repeat the measure is given: `FORTRESS_LIBRARY=one explorations/compile-ladder/plan-31/probes/planner/codegen-measure.sh <scratch-worktree> <out-dir>`.
- **Evidence:** Measured once on each code state. Detail in the `rung-first-run-one-library` report, `plan-34/probes/measure-285efad802.txt` and `plan-31/PROBES.md` section 3.
- **Could not resolve:**
  - "the checker's failures caught per declaration, and the bound `Any`": I cannot tell what is bounded by `Any` (each static parameter instantiated at `Any`? an `extends` argument?). Unclear wording.
  - "the naming tables, converters and trait-table search of the switch-over rehearsal": names for parts of a patch that I cannot place. What the patch did, and why its absence matters, is implied only by "as on `285efad802` with the patch": the patch is no longer needed. Unclear wording.
  - The title says "Against the interpreter's library", while the measure ran under `FORTRESS_LIBRARY=one`. The skill makes these the same library, but a cold reader has to make that connection.

## P-33 (position)

- **Decided:** The work toward a compiled microGPT follows phases 3 to 6 in the order the curator approved. These are work phases, not compiler phases.
  - Phase 3 ends when the compiled checker reports no error on the components and apis that the distance counts (F-53). The library's other components are cleared before the first program that needs each one, and at the latest before walk runs the checker (P-12). So `System` must be cleared by the switch-over, because the compiler's tests need it (F-293).
  - Phase 4 is the switch-over: first the natives (the `builtinPrimitive` bindings made to run compiled), then the compiled path reads the interpreter's library and the prelude is deleted.
  - Phase 5: microGPT compiles (its static types, the array design, the code generator's gaps).
  - Phase 6: microGPT runs fast.
  - The rest of phase 4 takes "microGPT's slice" first. The compile command can already select the one library beside the prelude, with one build serving both (F-381). So each wall that only a one-library tree shows is met as its own rung, with its own test on `main` under the gate. Moving the compiled tests and deleting the prelude come last. The reason: the walls stand one behind another (F-?1), and landing the whole switch-over at once would leave its parts ungated.
  - Code-generator work goes on alongside, under either library (P-37).
  - R-320 (an api implemented by a component of another name does not link) is part of the switch-over's design.
- **Applies:** To all planning and landing toward the switch-over and microGPT compiled.
- **Requires:** Do not land the switch-over in one piece. Each one-library wall gets its own rung and gated test on `main`. Leave the move of the compiled tests and the prelude's deletion for last. Clear a non-distance component before the first program that needs it, and `System` before the switch-over.
- **Unfinished:** The natives. The one-library walls (F-?1). The move of the compiled tests. The prelude's deletion. R-320's handling. Then phases 5 and 6. Phase 3's condition appears met (F-53 gives a distance of 0), but the entry does not say which phase is current.
- **Could not resolve:**
  - The current phase is not stated. I can infer that phase 3 is done only by combining this entry with F-53. Unclear status.
  - "first the natives ..., then the compiled path reads the interpreter's library" and then "The rest of phase 4 takes microGPT's slice first": I cannot tell whether "the rest" is everything after the natives, or whether the slice comes before the natives. "microGPT's slice" is not defined (the part of the switch-over that microGPT needs?). Unclear wording.
  - "met as one rung": the skill does not define "rung". I take it to mean one unit of work landed through the gate. A workflow concept I lack.
  - "R-320 ... is part of the switch-over's design": two readings. Either R-320 must be fixed during the switch-over, or the failure to link is deliberate in the design. Unclear wording.
  - "the move of the compiled tests": moved from where to where is not said. Unclear wording.

## F-400

- **Established:** The code generator compiles the `override` modifier from the checker's table of what an override keeps from being inherited.
  - The class of a trait or object holds the override and, at each hidden declaration's JVM signature, a bridge that runs the override. No method runs the hidden declaration.
  - A dispatch over the override and the same-name declarations it does not override is still written (`STypesUtil.overriddenNotProvided`, `CodeGen.overrideBridges`, `CodeGen.dumpOverloadedMethodChaining`).
- **Conditions:** The code generator refuses an override of or by a method with its own static parameters (R-1230). It also refuses one in a generic type whose parameter types name a static parameter (R-1106).
- **Consequence:** A valid `override` compiles wherever no static parameter is involved. The checker's refusals are F-88's, and walk's reading is F-147's.
- **Evidence:** Tests `compiler_tests/OverrideModifierCodeGeneration` and `OverrideBridgesCompiled`. Detail in the `rung-override-compiled` report.
- **Could not resolve:**
  - "the checker's table": I read it as the result of `STypesUtil.providedAndOverridden` and `overriddenNotProvided`. The entry does not say so. Minor unclear wording. Otherwise clear.

## F-147

- **Established:** Walk refuses an `override` that overrides nothing. An inherited declaration is overridden where each of its parameter types (not counting `self`) is a subtype of the `override`'s, and not all are equal. This is the traits chapter's "strict subtype".
  - At an instance of a generic trait that an object without static parameters extends, equal parameter types still count as overridden.
  - An object's `override` hides the inherited declarations it overrides and keeps the others of its name, as the compiled path does.
  - An `override` with its own static parameters overrides the inherited declarations inside its declared domain. The exception is a trait where its bound names a type: there it overrides nothing (R-1291).
  - Walk checks the `override` of a generic trait, object or object expression once, at its declaration.
  - An object inherits nothing that a trait's `override` overrides. So an object below an abstract `override` that has no body is refused at load ('does not define an abstract method declared in type W').
- **Conditions:** Walk only. Walk does not read all the static parameters' bounds in an object expression, or in a generic trait or object that extends a type under a `where` clause. There it accepts some `override`s that override nothing (R-693, R-1214).
- **Consequence:** An `override` must be strictly wider than the declaration it overrides, at least at one position and nowhere narrower; equal types override nothing. An object below an abstract `override` must define the method.
- **Evidence:** Gated by `tests/Override*Walk.fss` (with `OverrideKeepsOtherOverloadsWalk.fss` among them), `OverrideGenericInstanceEqualTypesWalk` and `AbstractOverrideUndefinedWalk`. Detail in a report and a `SKEPTIC.md`.
- **Could not resolve:**
  - The direction of overriding. Read literally, "each of its [the inherited declaration's] parameter types ... is a subtype of the `override`'s" makes the override the wider declaration. That is the reverse of what a Java or Scala reader expects. F-408's "the overridden parameter type be strictly narrower" agrees, so I took this reading, but neither entry states the direction in plain words. A language concept I lack, not in the skill.
  - "save in a trait where its bound names a type": every bound names a type. I read it as "a bound other than `Any`" or "a bound naming a declared trait", but cannot tell. Unclear wording.
  - Equal types count as overridden at a generic instance under walk, but F-88 says equal types override nothing on the compiled path. Whether the compiled path makes the same exception at a generic instance is not said. Two readings across entries.
  - "Walk checks ... once, at its declaration": the skill's `interpreter.md` says walk checks some generic members only where an instance is made. I cannot tell whether that applies to `override`s too. Unclear.

## F-405

- **Established:** Walk runs the generic dotted methods of one name that a trait or object declares together. Each runs as its instance at symbolic static arguments, one symbolic instantiation for each key.
  - The key is the method's name plus, for each static parameter, its kind and bounds. In the bounds, the method's own static parameters are compared by position, and types are written with their api (`Constructor.genericKey`).
  - So an object's redeclaration at the same bounds, with renamed parameters, hides the trait's method. Two methods that differ in bounds, even by types of one simple name from two components, are overloads.
  - At load, walk checks two such instances by the three overloading rules (F-435).
  - A call with no static arguments infers them and dispatches among the instances, the inner declared domain first, read without the receiver. So where the two declared parameter types are equal, the inherited method can run before the object's (R-1271).
  - A call with static arguments instantiates each generic method that can take them and chooses by the arguments (F-433).
  - A call on a receiver assumed at the trait (`asif`) runs these as on the object. A generic method that is the only one of its name dies on such a receiver (R-922).
- **Conditions:** Walk only. Walk refuses at load a generic method beside a plain one whose parameter type is a trait inside the generic's domain, such as `g[\U\](x: U)` beside `g(x: Number)` (R-1289). An object dies where it is made ('Missing api name') where an inherited generic method's bound names an api that the object's component does not import (R-1272).
- **Consequence:** Under walk, overloads of generic dotted methods work when their bounds differ. Renaming the static parameters does not make an overload. Beware R-1271's order when parameter types are equal. Import the api of any type named in an inherited generic method's bound.
- **Evidence:** Six `tests/Generic*Walk.fss`/`GenericMethodOverloadArity.fss` tests, and two `AsIf*Walk.fss` tests. Detail in five reports and a `SKEPTIC.md`.
- **Could not resolve:**
  - "symbolic static arguments": partly resolved by `interpreter.md`'s "stand-in" with a symbolic type for each static parameter.
  - "the inner declared domain first, read without the receiver, so that where the two declared parameter types are equal the inherited one can run before the object's": I cannot square this with "an object's redeclaration ... at the same bounds ... hides it". Does R-1271 apply only where the bounds differ but the parameter types are equal? Unclear wording.
  - "alone or beside others of the name": I cannot tell whether this claim depends on the method being overloaded. Minor.

## F-408

- **Established:** The compiled checker decides a call by the declared signatures of its candidates, coerced or not. It refuses a call that no rule decides with 'Ambiguous call', whether the declarations are the unit's own or imported. A declaration met twice counts once. The order of decision:
  1. The candidate that the declared signatures put above every other.
  2. Otherwise one of three ties, each resolved to its first candidate by place (which the code generator calls): P-60's tie (several most specific declarations under a closed trait, with `self` as F-225 gives); a tie among duplicates (the overloading check reports it); or a tie among arrows without a declaration.
  3. Otherwise a tie that an override decides, where the overridden candidate gives way (by the `override` modifier, a declaring type below, or `self` at one position).
  4. Otherwise 'Ambiguous call'.

  Further rules:
  - P-60's tie is typed by the intersection of its return types, where no tied (or more specific runnable) declaration has static parameters and no two tied declarations exclude. At excluding parameter types the tie is 'Ambiguous call'.
  - A tie among the unit's own declarations is 'Ambiguous call' where the overloading check refuses nothing. Otherwise the check's refusal replaces the error, whatever the order of the declarations.
  - A coerced candidate ranks below an uncoerced one. A tie among coerced candidates is 'Ambiguous coercion', outside three cases.
  - Of a value's coercions into one type, the most specific is chosen, or the first by place of a covered tie, else 'Ambiguous coercion in coercion to K'.
  - Candidates are ordered by file, line and column, so results are stable across runs. `StaticChecker` holds an own-declaration call error until the overloading check has run (F-42).
- **Conditions:** Limits:
  - The override step ignores the specification's strict-narrowing condition, though no accepted program differs.
  - A numeral at a generic trait's `self` (R-579).
  - Beside another type error, a tie among own declarations is reported as ambiguous (R-1286, the curator's).
  - A P-60 tie whose intersection has no value (`String & ZZ32`) makes a later library call 'Ambiguous call', which stops the checker before the overloading check reports the set (R-1292, the curator's).
  - Across components, tie-by-place departs from P-181 (R-1143).

  It builds P-45, P-60's tie and P-181.
- **Consequence:** A worker can predict which declaration a compiled call runs. Avoid relying on tie-by-place across components. Expect 'Ambiguous call' where no rule decides.
- **Evidence:** Twelve `compiler_tests` (generic ties, comprises, tie error order, no-value tie, override over static parameters, inherited bounds) and three coercion tests. Detail in four reports and reviews.
- **Could not resolve:**
  - "the candidate that the declared signatures put above every other on its declared arrow": "on its declared arrow" is unclear (is it judged by the candidate's whole arrow type, return type included?). Unclear wording.
  - "P-60's tie, several most specific declarations under a closed trait": "closed trait" is not in the skill. I assume a trait with a `comprises` clause. The tie's exact condition depends on P-60, which I cannot read.
  - "a tie among arrows without a declaration": I cannot tell which calls this means (calls of function values of arrow type?). Unclear.
  - "(the modifier `override`, a declaring type below, `self` at one position)": "`self` at one position" is cryptic. I cannot tell how `self`'s position makes one declaration override another. Unclear wording.
  - "The type that the checker judges against the call's context, where it tries the call with that context, is the decided declaration's": I read it as "when retrying a call with an expected type, the checker uses the decided declaration's return type". Unclear wording.
  - "outside three narrow cases": the cases are not given. Not self-contained.
  - "a numeral at a generic trait's `self` (R-579)": the entry does not say what goes wrong. Unclear.
  - "a tie that the type's other coercions cover": "cover" is not defined for coercions. Unclear.
  - The entry holds several subjects: call decision, error reporting order, coercion choice, determinism. That makes it hard to tell which limit applies to which.

## F-417

- **Established:** A `typecase` clause whose pattern is a tuple binds its names to a tuple value's elements by position, on both paths.
  - Under walk this holds where the clause has no name of its own, the pattern is a tuple of two or more elements with no type name before it (unlike `Leaf(i)`), and the value is a tuple. Plain names bind elements, type patterns bind nothing, and nested patterns bind inside their element. So `(first, ZZ32) => first` gives `"s"` for `("s", 3)`.
  - Otherwise, the pattern's one name binds the whole value. This is a rung brief's default that the curator has not decided (fork W1).
  - Compiled: `CodeGen.forTypecase` binds each typed name and each name inside a nested tuple pattern, even under an element named `_`. The checker treats a nested tuple pattern at an `Any` element as reachable, and at an element whose type excludes tuples as unreachable.
- **Conditions:**
  - Walk: two `_` in one pattern stop the run (R-1164). A pattern that mixes typed and untyped names stops it ('typecase match failure!', R-964).
  - Compiled: a nested pattern of one parenthesised typed name, `(ZZ32, q: (s: String))`, is refused, while walk binds `s` (R-1301). Mixed or nested-names-beside-a-type patterns stop the code generator (R-964). `(x, y)` and `(x, ZZ32)` compile with names bound at `Any` (R-1064), and a method call on such a name can fail JVM verification (R-1067).
  - No test calls a method on such a name typed by an intersection, the form of the one library's `app`'s arms 2 and 3 (F-386).
- **Consequence:** Give every binder in a tuple pattern a type. Avoid `_` twice, mixed binders, and one-element nested typed patterns.
- **Evidence:** `tests/TypecaseTypeOnlyElementWalk.fss`, `TypecaseTupleArmMixedBinderWalk.fss`, and four compiled tests (`TypecaseTupleNamesCompiled`, `TypecaseNestedPatternNameCompiled`, `TypecaseNestedTupleUnderAny`, `XXXTypecaseNestedTupleExcluded`). Source: `Evaluator.forTypecase`, `bindByPosition`, `bindNested`.
- **Could not resolve:**
  - "where the clause has no name of its own": I cannot tell how a `typecase` clause has a name of its own (a binder before the tuple pattern, `p: (s: String, ZZ32)`?). Language syntax I lack.
  - "the pattern's one name binds to the whole value": what happens when a pattern has several names but the value is not a tuple? Unclear wording.
  - "and each name inside the nested tuple pattern of an element, ... under an element named `_` too": I read it as "the nested pattern's names bind even if the element itself is named `_`". Unclear wording.
  - The title says "on both paths", but on the compiled path untyped names bind at `Any` and some forms stop the code generator. The title overstates.

## F-433

- **Established:** A call that writes static arguments reaches only the declarations of its name whose static parameters can take those arguments, by number and kind. A plain declaration is no candidate. The compiled checker types function and dotted calls this way (the filter in `Functionals.scala`), and walk runs top-level and dotted calls this way. Beside `f(x: ZZ32): String` and `f[\T\](x: T)`, `f[\ZZ32\](n)` is typed, and run under walk, at the generic instance. The specification is silent (`overloading.tex:149-151`). The rule is the one that the type group's checker states. Reading it as the language's rule is the coordinator's choice, which the curator has not decided.
- **Conditions:** Departures: the compiled run time runs the plain declaration where the checker typed the generic, at top-level and dotted calls (R-1257). Walk runs the plain functional method at a call of a functional method (R-1290). The rule has been run only with one plain and one generic declaration at a type argument; not with a `nat` argument, not with several generic kinds beside a plain one, and not under `FORTRESS_LIBRARY=one`.
- **Consequence:** Writing static arguments selects among generic declarations only. A compiled call that writes them can still run the plain body at run time (R-1257), so do not rely on which body runs.
- **Evidence:** Runs at `0920e46a3b`. Compiled, `s: String = f[\ZZ32\](n)` beside `f[\T\](x: T): Any` is refused ('Right-hand side has type Any'), as is `Ob.m[\ZZ32\](n)`. Walk prints 'generic'. Compiled, both forms print 'plain'. Also `tests/DottedStaticArgsPlainBesideGenericWalk.fss`.
- **Could not resolve:**
  - "the type group's checker": "type group" is not defined in the skill (the team's type-system group, whose checker is the Scala checker?). Unclear wording.
  - "the coordinator's choice, which the curator has not decided": whether a worker treats it as binding is not said. Unclear status (as in F-225).
  - "walk runs the plain functional method at a call of a functional method (R-1290)": presumably at a call that writes static arguments, but the entry does not say. Unclear scope.

## F-429

- **Established:** On both paths, an import adds an api's declarations of a name to the importing unit's overload set for that name, beside the unit's own and the library's. That joint set is the one P-181 asks for.
  - Compiled checker, imports: an on-demand import adds an api's declarations once, and an `except` clause leaves out the names it lists.
  - Compiled checker, names brought only by on-demand imports from two or more apis (names the unit neither declares nor imports by name): the overloading check judges them as one set, so duplicates are refused and a set that breaks the Meet Rule is refused.
  - Compiled checker, the implicit library: it judges the unit's own declarations against it by the No Duplicates Rule only. A component's own `opr`, function or `assert` at a library declaration's exact parameter types is refused ('There are multiple declarations of'). The Meet and Return Type Rules are not checked against the implicit library, though walk checks them at load (R-918).
  - Compiled checker, defects: it still reads an on-demand api's declaration of a name that the unit imports by name from another api (R-813). An `except` that lists an infix operator leaves the operator imported on both paths (R-814).
  - Walk, where the unit refers to the name: the joined set checks the unit's own pairs with every declaration of the set as a cover, and checks an imported overloaded name's declarations against the others. An api's single declaration is taken as already checked and compared with none. So two imports of one signature load (R-1147), and two on-demand imports with nothing at their meet load (R-1267), with walk running one body by no rule.
  - Walk, where the unit never refers to the name: it checks the unit's own set alone, and refuses it where only an import covers its pair's meet (R-1146).
  - An import alias binds nothing on either path (R-1181).
  - Example: under walk with a filled cache, `AplCore`'s `≡` and `≢` join the library's. On an empty cache, walk refuses the program at load (R-342). No gated program and no microGPT line imports `AplCore`.
- **Conditions:** Each claim is per path, with the defects listed above.
- **Consequence:** Do not declare a component's own `opr`, function or `assert` at a library declaration's parameter types: rename it. Use `except` to separate two on-demand imports of one name. Do not rely on `except` for infix operators, or on aliases to separate families. Under walk, test imported overloads on an empty cache.
- **Evidence:** Compiled claims are gated by five `compiler_tests` (`OperatorPrefixInfixImport`, `ImportExceptOverload`, `XXXOnDemandImportsDuplicate`, `XXXOnDemandImportsMeet`, `XXXOwnOperatorAtLibraryTypes`). The walk cover is gated by `tests/ImportedCoverMeetRuleWalk.fss`, and walk's departures by three `XXX` walk tests. The `AplCore` run is observed only, with no test. Detail in six reports and notes.
- **Could not resolve:**
  - "Checking that declaration refuses `Library/QuickCheck.fss` and two team tests until they are repaired (R-1287, R-1288)": two readings. Walk refuses them today, or walk would refuse them if it checked the single imported declaration (the repair of R-1147 and R-1267). The surrounding text suggests the second. Unclear tense.
  - "checks ... an imported overloaded name's declarations against the others": against the unit's own declarations, or against each other? Unclear wording.
  - "An import alias binds nothing": I cannot tell what an import alias is (`import A.{f => g}`?) or whether "binds nothing" means the alias name is unbound or the import is lost. A language concept I lack.
  - The entry holds many subjects (compiled imports, the implicit library, walk's joined set, aliases, `AplCore`). It is long and hard to scan for the rule that applies.

## F-440

- **Established:** The compiled checker types a `try` by its block and `catch` clauses. Its `finally` clause is checked at type `()` and gives the `try` no value. A `finally` clause of another type is refused: 'A finally clause has type ..., but it must have () type.', as `try.tex` asks of that block.
- **Conditions:** Compiled checker (`Misc.scala`, `STry` case). The entry says nothing about walk.
- **Consequence:** Never take a `try`'s value from `finally`. Make the `finally` clause end in `()`.
- **Evidence:** Read in the code, and observed in `compiler_tests/TryFinallyValueCompiled` (a link and a run). Detail in the `rung-checker-expressions` report, item 1.
- **Could not resolve:**
  - "with the block's value and a numeral at its end": I cannot tell whether the `try` block ends in a numeral, and what the test asserts about it. Minor unclear wording. Otherwise clear.

## F-442

- **Established:** The compiled checker checks each object expression as a provider, as it checks a named object. That covers its overloads, the Meet Rule for its functional methods, its `override`s, the return types of its redeclared getters and dotted methods, and its setters' parameter types against its getters' return types. These are checked at the static parameters of the declarations that enclose it, with its own receiver read as its type (`OverloadingChecker.checkProvider`, `checkSetters`, `objectExpressions`; `STypesUtil.allMethodsOfObjectExpr`).
- **Conditions:** The code generator still stops at 'Can't compile ObjectExpr' (R-375), so no compiled program runs one. The checker does not check that an object expression defines the abstract methods it inherits (R-1303).
- **Consequence:** An object expression is no way around the overloading rules, but it is still a way around the abstract-method check (R-1303).
- **Evidence:** Five `XXXObjectExpression*`/`XXXFunctionalMethodMeetObjectExpression` refusal tests. Detail in a report and in the skeptic's fix `168a1c58e`.
- **Could not resolve:**
  - The entry conflicts with the skill. `compiler.md` ("The checker's gaps", Return Type Rule) says that in an object expression the checker checks no getter or dotted method against the inherited one (R-1097). This entry says it does. Two answers.
  - "its own receiver read as its type": an object expression has no declared type name, so I cannot tell what "its type" is (the anonymous object type? the join of its supertypes?). Unclear wording.

## F-106

- **Established:** The native-wrapper generator writes the compiled path's Fortress wrappers for a class that `import java` names.
  - It wraps every public, protected and package-private method, static or instance.
  - It skips private methods, constructors, static initialisers, and any method with a Java `byte`, `short` or array type in its parameters or result.
  - A wrapped method with a type that has no Fortress counterpart gets the whole import refused. If a public method's type is from another Java package (`Class<?>`, `java.util.List<?>`, `java.io.File`), the import itself refuses it. Otherwise the generator does, as for a type of the helper's own package (R-368).
  - A refused import also fails every later link in the same JVM. So a gated test of such a refusal fails every compiled test after it in its track (R-1299).
- **Conditions:** Only classes that an `import java` names are bound by this. `systemHelper.setFinalStatic(Field, Object)` does not map, and is harmless because no import names its class.
- **Consequence:** A `com.sun.fortress.nativeHelpers` class that a library component names in `import java` must give every method that is wrapped (not private, not skipped) a signature that maps to Fortress. Do not add a gated test that expects such an import to be refused.
- **Evidence:** Observed in a rebuild (`rung-default-rendering` report, "The repair round") and in compiles of climb batch 38b's rung M and its skeptic (`rung-codegen-fields-verification` report, "R-1250"). The skips were read in `FortressMethodAdapter.visitMethod` and `SignatureParser.unsayable`. `compiler_tests/NativeHelperPrivateUnmappedCompiled` gates the skip of a private method.
- **Could not resolve:**
  - Does a `builtinPrimitive` binding count as an `import java` that names the class? `compiler.md` ("Natives") says the rewrite makes a generated `import java`, so I think it does, but the entry speaks only of `import java` written in a component. Two readings.
  - The skill's `compiler.md` says the generator wraps "every method ... except a method declared `private`", with no mention of the `byte`, `short` and array, constructor or initialiser skips. The entry is more exact and does not contradict it, but the two are not aligned.
  - "by the import itself ... and otherwise by the generator": I cannot tell what difference a worker sees between the two (a different message? a different phase?). Minor unclear wording.

## F-?1

- **Established:** Against the one library, a compiled program can still die at run time, or be refused by the checker, where walk runs it.
  - A run dies at: `println` of a number or boolean (R-1098, repair by P-182); a `Vector`'s `+` and `-` (R-643, cause not traced); a failing `assert` with a message (R-1140); `CovariantCollection`'s `APPCOV` ('ClassCastException', R-1278); `tests/StrictEquivalenceRuleWalk.fss` ('ClassCastException', R-1279); and `every` of a rank-2 left range ('AbstractMethodError', R-1280).
  - The checker refuses: a numeral array literal at a non-default declared element type (R-1151, the curator's; F-342); a list's or pure list's open-range subscript `l[#]` (R-1273, R-1159), while a string's `s[2:]` runs; a list's range subscript `l[1#2]` (R-1283); a program importing `QuickCheck`, whose `Random` api it finds ill-formed (R-1233); and a numeral at an `AnyIntegral` parameter beside a declaration that a coercion reaches (R-1277; F-366).
  - A built-in type carried by a hand-written class (other than an object over a payload class) has two names at run time (R-995), which no program shows yet.
  - The walls stand one behind another. A rehearsal in a scratch tree met them one at a time, each found only once a hack passed the one before it.
- **Conditions:** One library, compiled path. Each row's reproducer was observed.
- **Consequence:** In a one-library compiled program or test, avoid the listed constructs. Write them as `XXX` tests naming the row. Expect further walls behind each fixed one.
- **Evidence:** Each row's reproducer, observed in runs, and the rehearsal, observed in its scratch tree. Detail in two reports, a `SKEPTIC.md` table and `plan-31/probes/switch-rehearsal.md` sections 2 and 6.
- **Could not resolve:**
  - "F-?1": the entry has no number yet, so other entries (F-396, F-34, P-33) cite a placeholder. Not a wording problem in the text itself, but no reader can look it up.
  - "whose varargs array holds no `map` at `Generator`'s schema": opaque to me. A compiled run-time concept I lack, or unclear wording.
  - "'ClassCastException' at a class named at `ConcreteTuple`": "a class named at" is unclear. Unclear wording.
  - "a list's or a pure list's": "pure list" (a library type, `PureList`?) is not in the skill. A library concept I lack.
  - "a numeral at an `AnyIntegral` parameter beside a declaration that a coercion reaches": I cannot tell what program this is. Unclear wording.
  - "A built-in type that a hand-written class carries ... has two names at run time, its RTTI naming the trait's interface and its descriptors the carrying class, which no program shows yet (R-995)": "carries" and "two names" are unclear to me. "No program shows yet" conflicts with "Evidence: each row's reproducer, observed in runs". How is R-995 known, by reading the code? Unclear wording, and the evidence does not fit.
  - "before `main` had its selector": "selector" presumably means `FORTRESS_LIBRARY=one`. It is history inside a present-tense entry. Whether the list is complete, or in the order met, is not said.
