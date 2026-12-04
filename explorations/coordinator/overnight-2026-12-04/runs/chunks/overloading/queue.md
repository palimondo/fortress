<!-- The re-sort's chunk "overloading", night of 2026-12-04: the review-queue items that the judge files. No entry is held, so each item is an open question that proposals.md writes for an applied entry; its fourth question (R-478's `where`-clause case) is settled by the new row R-?2 and files no item. -->

# Chunk "overloading": queue

1. **Does walk still refuse the `Matrix`-specialised elementwise `×` of `apl/mg/elemwise_nat_probe.fss` beside the library's `MultiplicativeRing.×`, on an empty caches folder?** The refusal was observed before R-341 was fixed. That fix admits a program's generic operator beside a self-typed trait's functional method, which is the probe's shape (`×[\T extends Number, I\]`). The probe was not run since. R-341's closing note ran two other pairs, C4's `MAX` pair and a sized `Vector` `+` pair, and both ran.
   - Entries: F-269 and F-155, both marked investigate.
   - The default that stands: both entries say that the refusal was observed before R-341's fix and that the probe was not run since.
   - The other way: one walk run of the probe from an empty caches folder. If it loads, the probe's sentence leaves F-269 and F-155. If it is refused, the refusal needs a new row, since R-341 is closed.
   - Sources: F-269; F-155; R-341; R-342; `compile-ladder/rung-walk-generic-pairs/REPORT.md` section 5; `proposals.md` in this folder, "Questions for the coordinator", 1.
   - Needed by: no planned work.

2. **Does the compiled checker now accept two generic declarations whose domains exclude only through an ancestor and a bound (the review's `DifferMIE` shape)?** F-50 says that the checker cannot prove such a pair unambiguous, and so refuses it. F-277 says that the exclusion test now reads each static parameter at the top of the meet as its declared bounds (`meetEmptyWithBounds`), so the claim may be narrower today. Nothing measured the shape since that change.
   - Entry: F-50, marked investigate.
   - The default that stands: F-50's sentence as it stood, without the false library example (the ranges take no static parameters).
   - The other way: compile the review's probes `DifferMIEMethod` and `DifferMIEPotemkin` on today's tree; if the checker accepts them, F-50's sentence names only the shapes that it still refuses.
   - Sources: F-50; F-277; `reviews/overload-static-params-ways.md` sections 2 and 3; `proposals.md` in this folder, "Questions for the coordinator", 2.
   - Needed by: no planned work.

3. **Under walk, is a program's single declaration of a library operator name checked against the library's declarations?** F-269 says that walk checks a program's declarations of a library operator name only when the program declares two or more of that name. But the orientation quiz's key records a program with one declaration of `+`, a trait's functional `+`, that walk refuses at load through the harness (`tests/NumberOpenTraitPlusBesideArrayWalk.test`). The record does not say whether that run was on a cold cache, and does not reconcile the two. P-181 puts every visible declaration of a name in one overload set, so a single unchecked declaration would be a defect.
   - Entry: F-269, marked investigate.
   - The default that stands: F-269's claim as it stood, "only when the program declares two or more of that name".
   - The other way: one run of a program with one top-level declaration of a library operator name beside the library's generic one, on an empty caches folder. If walk refuses it, F-269's claim narrows to what the run shows. If walk loads it and the specification refuses the pair, a new row holds the defect under P-181.
   - Sources: F-269; R-342; POSITIONS P-181; `tools/orientation/regression/key.md:339`; `compile-ladder/rung-number-open/REPORT.md`, "The tests: failing on the base, passing after"; `proposals.md` in this folder, "Questions for the coordinator", 3.
   - Needed by: no planned work.

4. **Is `NEGATIVE-VERIFIED` the right status for the two new rows, R-?1 and R-?2?** No reproducer in the tree shows either row. R-?1, the object's internal error at an argument outside a bound (F-253), was captured by a skeptic's probes that were not kept. R-?2, two generic overloads whose `where` clauses differ sharing one symbolic instantiation (from F-26), is known by reading the code and the team's TODO only. The ledger's template gives `NEGATIVE-VERIFIED` as "the specification settles it and the reproducer confirms it". The chunk comprises files the same question for its rows known by reading (its queue item 2).
   - Entries: F-253, which names R-?1; F-26, whose claim R-?2 now holds.
   - The default that stands: both rows `NEGATIVE-VERIFIED`, reproducer `none`, their notes saying how each is known.
   - The other way: a row known by reading only, or by a gone probe, takes another status until a run measures it, or a run measures each before it is filed.
   - Sources: `final.add` in this folder; R-478; `rung-walk-trait-method-bounds/SKEPTIC.md` section 3; `explorations/fortress-gap-ledger.md`, "The row template"; `proposals.md` in this folder, "Questions for the coordinator", 5.
   - Needed by: no planned work.
