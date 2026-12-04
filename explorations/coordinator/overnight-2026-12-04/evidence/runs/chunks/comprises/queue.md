<!-- The re-sort's chunk "comprises", night of 2026-12-04: the review-queue items that the judge files. No entry is held, so each item is an open question that proposals.md writes for an applied entry. The writer's fourth question (the source of F-225's "choice of a batch's plan") is settled in judgement.md and files no item: review-queue item 621 holds its question already. -->

# Chunk "comprises": queue

1. **Is the Working Draft's bare `Nothing` still future work, now that the specification bars a `where`-clause variable from an `extends` clause's static arguments?** P-90 says that the bare `Nothing` is future work: it needs a `where` clause that binds a type variable in an `extends` clause, which neither path implements, and it is not tried before then. F-167 says that the revised specification bars such a variable from an `extends` clause's static arguments, and refuses the bare form in any case, by instantiation exclusion, marked "Not allowed" (P-97). F-21 states both, so a reader cannot tell what the future work would wait for.
   - Entry: F-21 (with P-90 and F-167).
   - The default that stands: P-90 as it stands. F-21 states the paths' refusal, the specification's bar and P-90's sentence side by side.
   - The other way: P-90 drops its sentence on future work, since the specification now refuses the bare form twice over, and F-21's sentence on P-90 is cut with it.
   - Sources: F-21; F-167; POSITIONS P-90 and P-97; R-17's notes ("the revised specification forbids a where-clause variable as a static argument in an extends clause"); `check.md` and `cold-read-2.md` in this folder, "F-21".
   - Needed by: no planned work.

2. **Is `NEGATIVE-VERIFIED` the right status for a new row that is known by reading only?** The chunk files five new rows. Two of them are known by reading the code or the text, and no run measured them: R-?2, the compiled checker's other readers of `extends` ignore a conditional parent (F-255), and R-?4, Appendix I still states R-547's departure though R-547 is fixed (F-171). The other three were measured by probes that are gone. The ledger's template gives `NEGATIVE-VERIFIED` as "the specification settles it and the reproducer confirms it"; rows known by reading already stand at that status, such as R-1115 and R-501.
   - Entries: F-255 and F-171, which name the two rows.
   - The default that stands: each row `NEGATIVE-VERIFIED`, its notes saying "By reading".
   - The other way: a row known by reading only takes another status until a run measures it, or a run measures each before it is filed.
   - Sources: `final.add` in this folder; `proposals.md` in this folder, "Rows"; R-1115; R-501; `explorations/fortress-gap-ledger.md`, the status words above its first table.
   - Needed by: no planned work.

3. **Should R-803's notes name route C's overflow as a second way into the same recursion?** F-46 measures the checker's stack overflowing on the patents' `comprises T` over the nested number tower, under a probe's patched checker: the mutual recursion of `Formula.tImplies` and `primImp` through `TypeAnalyzer.excludes`. R-803 holds the same recursion, met under another probe's shadow, and names only its own trigger, an intersection that holds an inference variable beside its F-bound. No program is known to reach it on the tree's checker, and the tree's checker cannot be measured on route C's library copy without the probe's stack, so the writer filed no new row.
   - Entry: F-46.
   - The default that stands: R-803 unchanged; F-46 names it for the recursion, with route C's case as F-46's own.
   - The other way: a note on R-803: route C's shadow checker also meets the recursion, on the nested tower's `comprises T` (`explorations/reviews/mie-probes/route-c-experiment.md` section 2b).
   - Sources: F-46; R-803; `explorations/reviews/mie-probes/route-c-experiment.md` section 2b; `proposals.md` in this folder, "F-46".
   - Needed by: no planned work; route C is the alternative not taken (P-43).
