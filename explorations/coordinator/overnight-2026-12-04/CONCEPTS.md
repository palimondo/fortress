<!-- The concepts list of the night of 2026-12-04 that the orientation workflow reads: the terms that the re-sort's chunks, as each landed, leave to the skill, merged from each chunk's concepts.md without its lines for the skill writer. -->

# Concepts left to the skill by the re-sort

## From the chunk "integers" (`runs/chunks/integers/concepts.md`)

- **switch-over**: the step at which the compiled path stops checking against the compiler's prelude and checks against the one library, and the prelude goes. Used by F-326, F-331 and the rows R-908, R-441, R-453, R-523. Define it in the `fortress-repo` core, beside "compiled path".
- **compiler's prelude**: `Library/CompilerLibrary.fss` and `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss`, the library that the compiled path checks against until the switch-over. Used by F-124, F-126, F-130, F-132, F-138, F-139, F-263, F-305, F-313, F-326, F-331, F-388, F-403, F-411. Define it in the `fortress-repo` core, beside "one library".
- **glue classes**: walk's Java classes under `interpreter/glue/prim/` that hold a built-in type's native values and operations. Used by F-305, F-313, F-379. Define it in the interpreter area part (`references/interpreter.md`).
- **argument transfer**: the conversion that the natives' rewrite (`compiler/BuiltinPrimitiveRewriter.java`) puts between a declared Fortress type and the Java type of a helper's parameter or result, as for `NN32`, `NN64` and `Char`. Used by F-305, F-313. Define it in the compiler area part (`references/compiler.md`).
- **payload class**: the abstract class `compiler/runtimeValues/F<T>` that holds a number's JVM value, which the class of each number type's value object extends. Used by F-388. Define it in the compiler area part.
- **the gate's suite list**: `compile-ladder/gate/suite-compiled.tsv`, the walk tests that the gate also runs compiled, each with its library. Used by F-403, F-411. Define it in the gate part (`references/gate.md`).
- **low-bits names**: the conversions `narrow`, `widen`, `signed`, `unsigned` and `big`, which keep the bits and raise nothing. Used by F-132, F-331. F-331 defines it; the library part (`references/library.md`) can name it with the getters.
- **rung**: one step of a climb batch, with its own report under `compile-ladder/rung-*/`. Used by F-403 and F-411 ("the rung's choice") and by the report paths of every entry. Define it in the short orientation that replaces the revival part.

- **a row with several faces**: a ledger row that lists several parts of one gap, such as R-442, which lists the conversions and operations that the prelude lacks; F-124 cites it for shifts, F-138 for `NN32` into `ZZ64`. Used by F-124, F-138. Define it in `references/records.md`, where the row is described.
- **the tuple coercion**: the coercion of a tuple element by element, with its rules for varargs and keyword elements (`basic/conversions-coercions.tex`). Used by F-128. Define it in the short orientation, with the coercion rules.
- **`MINMAX`, `MAXNUM`, `MINNUM`**: the order operators beside `MIN` and `MAX`; `MINMAX` answers the pair. Used by F-138. Define them in `references/library.md`, with the order operators.
- **`AnyIntegral`**: the trait that lists the five integer types. Used by F-324. Define it in `references/library.md`, with the number types.
- **`===` and `≣`**: other spellings of `SEQV`. Used by F-326. Define them in the `fortress-repo` core, "Fortress as a language", or in `references/library.md`.
- **stamped instances, the RTTI and its `className()`, `LibraryNames`'s two sets**: the compiled run time's names for a value's type, beside the payload class. Used by F-388. Define them in `references/compiler.md`, "The compiled runtime".

Added by the judge, from the second cold read:

- **a guard test**: a test that asserts the same values through the library's operator, beside the tests that call a helper directly (`rung-natives-choose/REPORT.md`, section 2: "The guard `tests/ChooseZZ32Walk.fss`: the same checks on the library's operator"). Used by F-305. Define it in `references/tests-writing.md`.
- **the list literal `<|1, 2, 3|>`**: a `List` written element by element. Used by F-131's sentence kept for chunk inference. Define it in the `fortress-repo` core, "Fortress as a language", or `references/library.md`.
- **the Subtype Rule**: the words of F-379's sentence kept for chunk overloading, for the rule that the skill calls the Return Type Rule (`references/interpreter.md` files R-697 under it). The receiver's chunk writes it with the skill's name.

## From the chunk "comprises" (`runs/chunks/comprises/concepts.md`)

- **closed trait**: a trait with a `comprises` clause. Used by F-29, F-62, F-64, F-72, F-171, F-227. F-29 defines it; the library part (`references/library.md`) or the checker part (`references/compiler.md`) should define it for every worker.
- **multiple instantiation exclusion** (the exclusion rule): no type extends two different instantiations of one generic trait. Used by F-44, F-45, F-46, F-47, F-48, F-167, F-386. Define it in the checker part, beside the Return Type Rule.
- **self-typed trait**: a trait `C[\X\]` whose parameter `X` extends `C[\X\]`. Used by F-45, F-46, F-225, F-377. F-225 defines it; the checker part should name it.
- **opening a value**: giving a listed type's `where`-clause variable or size a fresh type or size of its own for one call. Used by F-251, F-270, F-29 (walk's reading), F-377. F-251 defines it; the checker part (`references/compiler.md`, "The checker's gaps") names the fresh size and type.
- **conditional extension**: an `extends` entry under a `where` clause, which holds only where its constraints hold. Used by F-255. Define it in the checker part.
- **route A, route C**: the two answers to the exclusion rule: route A keeps the rule and flattens the number tower (P-43); route C keeps the nested tower under the patents' forest rule and a return-type rule. Used by F-46, F-47. Define them in the short orientation that replaces the revival part, or in Appendix I's "Route C, the alternative not taken", which the entries can cite.
- **specialisation hole**: a specialised declaration that runs for a value at a narrower level of a chain and returns a type that the caller does not expect. Defined in F-45; F-46 uses it.
- **shadow checker**: a patched copy of the checker that never landed, used by a probe. Used by F-45, F-46. F-45 defines it.
- **relational predicate**: a condition built from a relation over a generator, which `filter` fuses. Used by F-44. Define it in the library part.
- **the distance**: the count of the compiled checker's distinct errors over the one library's components, that the switch-over waits on. Used by F-44. Defined in F-53; the gate part (`references/gate.md`) should define it.
- **way 4a**: the array design's answer for a size known only at run time: the checker reads such a size as fixed for one call. Used by F-270, PLAN.md and the review queue. F-270 gives its meaning beside the name.

- **an `XXX` compile test that gates a right refusal**: an `XXX` compile test with `compile_err_contains` gates a refusal that is right, the compile "failing" as named. Used by F-48, F-64, F-250, F-251, F-255, F-256. Define it in `references/tests-writing.md`, in its definition of an `XXX` test, which now says only "fails today".
- **whose choices bind**: what a later worker does with a choice that the record marks as a worker's, the coordinator's or a plan's, beside the curator's decisions. Used by F-225, F-377, and by the integers chunk's F-403 and F-411. Define it in the `fortress-repo` core or `references/records.md`, beside `exploring.md`, "The choices that are yours".
- **"It builds P-N"**: the record's form for "carries out the curator's decision P-N". Used by F-62, F-72, F-167, F-171, F-225. Define it in `references/records.md`.
- **record paths without a root**: a path such as `reviews/...`, `compile-ladder/...` or `perf-probes/...` is under `explorations/`. Used by every entry. Define it in `references/records.md`.
- **`...` in a `comprises` clause**: an api's clause may end with `...`, and the component may add further listed types. Used by F-64, F-225. Define it in the core's "Traits and objects".
- **the 2012 `covariant` modifier**: the team's modifier, which passes the compiled checker and dies at run time (R-404; P-97 names it). Used by F-47. Define it in the core's "Static parameters", beside "Generics are invariant".

Added by the judge, from the second cold read:

- **a template dispatcher, and a dispatcher's arms**: a dispatch method with static parameters of its own, compiled as a template and instantiated at the call site's static arguments; its arms are the overloads that it tests and calls (F-136 states the call at its static parameters). Used by F-45, F-46. Define it in the compiled part (`references/compiler.md`), beside the core's "The compiled runtime", which names one dispatch method for each overloaded name.
- **meet, "met with"**: the intersection of two types, `A & B` (`A ∩ B`). Used by F-62, F-225, F-227, F-377. The core uses "their meet" in "Dispatch is on every argument" without defining it; define it there.
- **Amin and Tate's 2016 unsoundness example**: the shape of their paper on Java and Scala, written in Fortress as `trait Witness[\A,T\] comprises { Constrain[\A,T,B\] } where [\B extends A\] { T extends B }`: a value of it would be evidence that `T` is below `A` for unrelated types (`explorations/perf-probes/where-clauses/REPORT.md`, "Amin and Tate's shape"). Used by F-251. Define it in the compiled part, where the opened type of a `where`-clause variable is named.
- **the count stage's 900-second limit**: the count stage stops a component's check after 900 seconds (`explorations/coordinator/tools/checker-count/run.sh`, its `timeout 900`). Used by F-94, and by F-65, which takes F-94's claim. Define it in the compiled part, where the count stage is described.
- **Welterweight**: the team's calculus of Fortress's types and overloading rules (`Papers/Welterweight/`), one of the team's texts beside Luchangco's Types chapter. Used by F-72. A name only; the specification part may name it beside the papers.

## From the chunk "inference" (`runs/pilot-2/inference/concepts.md`)

- **clause form**: a reduction or a comprehension written with generator clauses, as `SUM[i <- xs] e` or `<| e | x <- xs |>`, which desugars to a call of `__bigOperator`. Used by F-59, F-114, F-141, F-143, F-144, F-228, F-285 and F-364. Define it in the `fortress-repo` core, beside walk and the compiled checker, since both paths treat it apart from `SUM e` over a collection.
- **F-bound, F-bounded; plain-bounded**: an F-bound is a bound of a type parameter that mentions the parameter itself, as `T extends AdditiveGroup[\T\]`; a plain bound does not mention it. Used by F-114, F-141, F-143, F-221, F-228, F-271, F-285 and the row R-1175. Define both in the `fortress-repo` core.
- **lone type parameter**: a type parameter that is the whole declared type of some argument and that no other argument fixes through a type such as `List[\T\]`. Used by F-137 and F-141, which both defined it. Define it in the area part on inference (the walk part or the checker part, whichever holds static-argument inference), once for both paths.
- **the open type, `OPEN`**: walk's type for an F-bounded parameter that nothing fixes; below every type, and every value matches it. F-143 owns it and states it; F-141, F-228 and the rows R-663, R-716, R-825 and R-1175 use it. Define it in the walk part, with a pointer to F-143.
- **the distance, a site of the distance**: the distance stage is already defined in `compiler.md` ("distance stage"). A site of the distance is one error location in that stage's table. Used by F-85, F-242 and F-285. Define the site beside the distance stage.
- **fusion, a fused pair**: the library's computing of two nested reductions in one pass, as the maximum of sums, through `distribute` and `__bigOperator2`'s fused branch. Used by F-85 and F-242. Define it in the library part.
- **ilk**: walk's name for a value's own run-time object type, as against the type text that it prints. Used by F-344. Define it in `interpreter.md`.
- **multifix declaration**: an operator declared with three or more operands, which a chain of that operator applies at once (`Specification/basic/operators/chained-multifix.tex`). Used by F-221, and F-87's "an operator repeated between three or more operands" leans on it. Define it in the `fortress-repo` core, "Fortress as a language", in the juxtaposition and operators bullet.
- **rung, decision record, skeptic**: a rung is one worker's step of the climb, with its `REPORT.md`; its decision record lists the choices that the worker made at a default; its skeptic is the agent that checks the rung's work after the worker. Used by F-78, F-85, F-141 and F-143. Define them in the short orientation that replaces the revival part.
- **"It builds P-N"**: the entry's behaviour carries out the curator's decision P-N. Used by most entries of the chunk. Define it in the `fortress-repo` core's records part (`records.md`), with the entry's other marks.
- **a worker's choice, the coordinator's choice, a `deliberate` row**: a choice made at a default by a worker or by the coordinator, not by the curator. Used by F-78 (D4), F-85, F-141 (D3, D5) and F-228. Define in `records.md` what a worker does with one: keep it, and report a change of it as a decision. The coordinator skill holds the rule; the worker's skill does not.
- **a `CONTESTED` row**: a row whose rule is unsettled; a worker builds on neither reading until the curator settles it. Used by F-143 (R-663, R-825) and F-243 (R-799). Define it in `records.md`, beside the seven status words.
- **an `XXX` compile test of an intended refusal**: in the compiled test folders, an `XXX` test with `compile_err_contains` also gates a refusal that the specification asks for, not only a defect's expected failure. Used by F-73 (`XXXInferAmbiguousCoercion`, `XXXInferSigmaTie`), F-365 (`XXXGenericFunctionAsValue*Compiled`) and F-273 (`XXXGenericInstanceUnfixed`). Define it in `tests-writing.md`, beside the definition of an `XXX` test.
- **the coordinator**: the session that directs the workers and keeps the record; a choice of the coordinator's is not the curator's. Used by F-228. Define it in the short orientation.
- **the model program, the flat program, microGPT's quick checks**: the core's glossary already defines the model program, as both programs, and the quick checks. The entries say "the flat program" where they mean `explorations/run-c4/src/MicroGptFlat.fss` alone (F-59, F-364). Nothing to add.
