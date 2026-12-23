<!-- The adversarial review of colliding JVM names, run at the curator's go of 2026-12-16 ~23:2x UTC ("Go"), after the determinism fixes: the plan of the run, for the coordinator after a stop or a compaction. -->

# Colliding JVM names: the adversarial review

At the curator's go (2026-12-16, ~23:2x UTC), after the determinism fixes (R-1484, R-1487; `compile-ladder/fix-deterministic-compile/`).

1. Four Opus reviewers, one per area, each writing its report here: `codegen-dispatch.md`, `loader-runtime.md`, `checker-handoff.md`, `generated-names.md`; probes under `probes/`.
2. As each report lands, one Opus verifier tries to refute each finding by its probe and the code, and ranks the survivors: wrong result, then crash, then bytes only; within each, nearest to microGPT and the representation work first. Its verdicts go in `<area>-verified.md`.
3. The confirmed findings are packed into climb batch 42 as fix rungs where they edit no declaration that another rung edits; the rest get ledger rows for the next batch.

Budget: about 5 points of the all-models weekly limit, with about 15 % left at the go.
