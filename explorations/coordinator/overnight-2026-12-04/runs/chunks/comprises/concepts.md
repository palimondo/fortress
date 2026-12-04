<!-- The re-sort's chunk "comprises": the terms that its entries use and a reader may lack, each with the entries that use it and where a worker should find it defined. -->

# Concepts for the chunk "comprises"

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

## For the skill writer

None found. No sentence of a skill that the chunk read is false by this chunk's entries.
