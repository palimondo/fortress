<!-- The live lines outside FACTS, POSITIONS and the ledger that the chunk "step" changes: the pointers to F-512, merged into F-513. F-509 and F-518 have no live citation. -->

# Repoint for the chunk "step"

## F-512, merged into F-513

- `explorations/coordinator/pages/arrays-in-fortress.html:1420`: "Every call of the library’s bounds check in the step comes from a subscript in the programs’ vocabularies ... The library’s product reads by `get` and makes none (F-512)." Now F-513. The line's counts, "114K a step in C5 and 40K in C4", stand in no entry now: for them, `perf-probes/sized-bounds/REPORT.md`, "Where `offset` runs".

## Counts that leave an entry which the line cites

- `explorations/coordinator/pages/arrays-in-fortress.html:723`: "194K of 497K a step ... 123K of 438K (F-499)." Keep F-499, and for the counts and the two shares add `perf-probes/unboxing-sliceH/REPORT.md`, "6. The boxes left, by site, and the reach of the reads".
- `explorations/coordinator/pages/arrays-in-fortress.html:1845`: "0.98 ms (17 %) off C5’s step in one boot and 0.58 ms (10 %) in another ... (F-513)." Keep F-513, which gives one range, and for the two figures add `perf-probes/sized-bounds/REPORT.md`, "The numbers", and `perf-probes/offset-cost/REPORT.md`, "4. The numbers".

## F-512, the lists that name it beside F-513

- `explorations/coordinator/pages/arrays-in-fortress.html:1510`: "The bounds checks: FACTS F-512, F-513, F-516 and F-517." Cut F-512.
- `explorations/coordinator/pages/arrays-in-fortress.html:1869`: "FACTS F-512, F-513, F-516 and F-517." Cut F-512.
- `explorations/coordinator/pages/arrays-in-fortress.html:2095`: "F-499, F-502, F-512, F-513, F-516 and F-517." Cut F-512.

## F-509 and F-518, removed

No live file cites them. PLAN holds what F-509 counted and names the report. Finished reports, reviews and batch records keep their citations.

## FACTS and POSITIONS, for the applier

None. No other entry points to F-512, F-509 or F-518, and each pointer to another entry of the chunk still finds its claim: F-488 and F-491 to F-508; F-500 to F-499.

## Live lines whose claim, not whose number, is out of step

For the coordinator; they are not repointed.

- `explorations/coordinator/PLAN.md:176`: "its text in document 2 still repeats the inference that F-513 refutes, that the cost is the call (`representation-design/02-loader-pass.md:351`), which the design documents owe a correction." Document 2, section 9.1, now states the cause from F-513 and the plain form from F-514. The clause can go.
- `explorations/coordinator/pages/arrays-in-fortress.html:1845`: "The probe infers that the cost is the call, not the test. Rung F8l, in batch B5, measures that." F-513 refutes the inference, and the plain form is measured (F-514).
- `explorations/coordinator/pages/arrays-in-fortress.html:723`: "In C4, 39 % of the reads inside the product go through a program’s view ... In C5, 28 %". These are the shares on the scratch floor F1. In the tree the views' share is larger (F-499, inferred).
