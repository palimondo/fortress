<!-- The re-sort pilot, chunk "inference", 2026-12-04: the review-queue items that the judge files. No entry is held, so each item is an open question that proposals.md writes for an applied entry. -->

# Chunk "inference": queue

1. **Should the specification's five `library/` examples join the gate?** `ant testSpecData` runs the 130 extracted examples of `SpecData/examples/basic`, `preliminaries` and `advanced` under walk. The five of `library/` run in no suite. P-124 says that every example is a gate step and must pass, and leaves to F-114 which ones run.
   - Entry: F-114 (with P-124).
   - The default that stands: the five run in no suite; F-114 states it as a limit.
   - The other way: `SpecDataJUTest` also runs `SpecData/examples/library`, and any of the five that fails is fixed in the implementation, as P-124 asks.
   - Sources: F-114; P-124; `assessment.md` in this folder, "F-114"; `explorations/coordinator/sorting-map-2026-12-02/MAP.md`, section 8, F-114.
   - Needed by: no planned work.

2. **Under walk, does a lone integer numeral reach a type parameter whose bound a `ZZ32` neither extends nor coerces into?** F-137 says, reasoned from the code and not measured, that walk's inference with coercion does not reach this case, since walk reads such a numeral as a `ZZ32` (P-76). An example is `f[\T extends RR32\](x: T)` called `f(3)`. The compiled checker converts the numeral there. No ledger row holds the case. A second question goes with it: does P-173's "a place fixes a type when its declared type has a coercion from the numeral type" count a type parameter's bound as such a place?
   - Entry: F-137.
   - The default that stands: F-137's sentence as it stands, marked as reasoned and not measured, with no row.
   - The other way: one run on each path settles the behaviour. If walk refuses the call, a ledger row of class `implementation gap (walk)` holds it and F-137 names the row. If walk runs it, the sentence is cut.
   - Sources: F-137; P-76; P-173; `assessment.md` in this folder, "F-137"; `compile-ladder/rung-inference-walk/REPORT.md` sections 2 and 9.
   - Needed by: no planned work.

3. **Under walk, at which cast does a list comprehension written at an open type parameter stop?** With `emptyOf[\T extends SelfBound[\T\]\](): List[\T\] = <|[\T\] |>`, the comprehension `<|[\T\] x | x <- xs |>` ends in `CastError`. R-825 places the stop at `upward`'s cast, `Library/CovariantCollection.fss:17`. The old text of F-143 placed it at the list comprehension's unwrap, `cast[\CovariantCollection[\T\]\](cc)` in `Library/List.fss`. Both casts exist, and nothing read settles which one the test's run reaches.
   - Entry: F-141, which takes F-143's text and now cites R-825's verdict without the place.
   - The default that stands: F-141 names no place; R-825 keeps `upward`'s cast.
   - The other way: a run of `tests/OpenParameterListComprehensionWalk.fss` with the stack trace shows the cast; if it is the unwrap's, R-825's claim and notes are corrected.
   - Sources: R-825; F-141; F-143's last line in `FACTS-history.md`; `assessment.md` in this folder, "F-143"; `compile-ladder/rung-walk-open-param/REPORT.md` sections 1 and 11.
   - Needed by: no planned work.
