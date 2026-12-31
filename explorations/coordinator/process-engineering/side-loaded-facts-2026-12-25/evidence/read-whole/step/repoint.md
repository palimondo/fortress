<!-- The live lines outside the chunk "step" that its new entries touch: figures that left an entry which the line cites, one pointer's words in another entry, and claims that are out of step with an entry, 2026-12-25. -->

# Repoint for the chunk "step"

No entry is merged, retired or removed, and no claim moves to another entry. So no number changes.

## Figures that leave an entry which the line cites

- `explorations/coordinator/pages/arrays-in-fortress.html:1401`: "took 1.97 ms off C4's step and 1.45 ms off C5's at one thread, 11 to 14 % ... (F-498)". Keep F-498, which has the shares. For the milliseconds add `perf-probes/unboxing-slice3/REPORT.md`, "1. The numbers".
- `explorations/representation-design/03-store-and-semantics.md:197`: the same two figures. The line names the report already. Nothing to do.
- `explorations/coordinator/pages/arrays-in-fortress.html:238`: the optimizer's two failing steps. F-502 has them in a clause, and line 256 names the report. Nothing to do.

## FACTS and POSITIONS, for the applier

- F-517: "Plain access drops the store's volatile access and its transaction test (F-498, the price of those semantics, the curator's to decide)." The number stays. The last words are out of date: "(F-498, the price of those semantics; what the design does is the coordinator's determination, and plain or opaque access is open to the curator)".
- F-333: "neither way makes microGPT's step faster at one thread while its reads return boxes (F-497, the `double[]` stores' speed)". The number stays. The condition is missing: "and its access is volatile".

## Lines that cite F-497 for a claim that leaves it

The number stays, and the words change. F-497 no longer says that the store made the step slower.

- `explorations/coordinator/PLAN.md:158`: "since the store alone makes the step slower (F-497)". Now: "since the store alone, with the boxed store's volatile access, makes the step no faster (F-497)".
- `explorations/representation-design/00-rungs.md:19`: "The store alone makes the step slower (F-497), so no store rung lands before the reads that it serves." Now: "The store alone, with the boxed store's volatile access, makes the step no faster (F-497), so no store rung lands before the reads that it serves."

Both lines give this as the reason for an order that is the coordinator's determination. The designed store has plain access, which was not compared with the boxed store in pairs. So the coordinator says whether the reason still carries the order.

## Lines that climb batch 46 makes false

- `explorations/coordinator/pages/arrays-in-fortress.html:233`: "The code generator has the team's comment "when we unbox, this will be type-dependent" ... (F-502)". Now "had": `d53c2829b9` replaced the lines that held it.
- P-204: "written in twelve places (F-519)". Now eleven.
- The same commit took out a comment of the team that P-191 rests on. Whether P-210, the team's work is kept, asks for it back is the coordinator's to say. The sentence stands in F-502 and in the git history.

## Claims out of step, for the coordinator

These lines are not repointed.

- `explorations/representation-design/02-loader-pass.md:186`: "A store gains only with unboxed reads (F-500)." The same condition is missing.
- `explorations/coordinator/PLAN.md:154`: "What it removes, as measured: box construction, 10 % (C4) and 15 % (C5) of the compiled step's samples". This is the split at `8f138278c7`. On the floor F1 it is 16 to 19 % and 25 to 29 % (F-489).
- `explorations/coordinator/POSITIONS.md`, P-186: "the matrix product's split to single elements took about two thirds of microGPT's compiled step". Two thirds is the product with every cost below it. The recursion's own code took 30 to 33 % (F-489).
- `explorations/coordinator/pages/arrays-in-fortress.html:1353`: F-497's claim without the volatile access.
- `explorations/coordinator/pages/arrays-in-fortress.html:1234`: slice 3's floor F1 "has the same matrix product's leaf" as the landed tree. It has not (F-497).
- `explorations/coordinator/pages/arrays-in-fortress.html:1577`, `:1633`, `:1890` and `:2095`: "eleven places". F-519 has eleven too since climb batch 46, but not the same eleven: `NativeTypes` stands in place of two, and the checker's `NumeralConversion` is counted.
