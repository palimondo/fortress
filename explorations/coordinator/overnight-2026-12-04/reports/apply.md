<!-- The applier's report of the night of 2026-12-04: one section per chunk of the FACTS re-sort applied to the record on main, with its commit, holds, adjustments, measures and refusals. -->

# The chunks applied

## integers

- **Verdict and ruling.** `tests/integers/gate.md`: PASS WITH HOLDS F-305, F-403, F-411, FABLE yes. `judge/FJ-integers.md` (03:39 UTC): LAND WITH HOLDS F-305, F-403, F-411, no ruling different from the checker's.
- **Holds.** F-305 (gate 5: its overflow region drops the fold of `k`), F-403 and F-411 (gate 1: "a worker's choice" loses "which the curator has not decided"), with F-411's new row of `final.add` held beside it; the judge's group G1 (F-124, F-125, F-132, F-261, F-263, F-331, F-172), left out of `final.apply`. Their old lines stand.
- **Adjusted.** Nothing: `git diff 832988d7c 705a8b452` on FACTS, POSITIONS, the ledger, `PLAN.md`, `review-queue.md` and `sources.md` is empty, no chunk had landed, and the script's guard passed. `apply.sh` ran as K tried it, `HOLD = {'F-305', 'F-403', 'F-411'}`.
- **Step 7.** The script's report: nothing owed yet (no receiver or giver of the chunk's lines "For the chunks that follow" has landed). Those lines wait for inference (F-131's `SUM` sentence), overloading (F-403's `AplCore` sentences, held in the old line; F-379's load-check sentence), arrays (F-90's claim 8) and numerals (F-366's claim 7).
- **The chain** (head before `705a8b452`): `apply.sh`, `record.py check --base`, `ledger.py landing-check`, `check-index.sh` (no line gained against its run before the apply). The script's output:

    guard: held F-305, F-403, F-411; 16 entries and 5 rows as at 832988d7c; 2 repoint lines once; no row to add (held with F-411)
    row 1083: rewritten (996 characters); its earlier line is in fortress-gap-ledger-history.md
    row 501: rewritten (1022 characters); its earlier line is in fortress-gap-ledger-history.md
    row 700: rewritten (923 characters); its earlier line is in fortress-gap-ledger-history.md
    row 1115: rewritten (859 characters); its earlier line is in fortress-gap-ledger-history.md
    row 908: rewritten (1039 characters); its earlier line is in fortress-gap-ledger-history.md
    apply.py: 5 changes
    F-313: rewritten
    F-126: rewritten
    F-128: rewritten
    F-130: rewritten
    F-131: rewritten
    F-138: rewritten
    F-139: rewritten
    F-280: rewritten
    F-316: rewritten
    F-324: rewritten
    F-326: rewritten
    F-359: merged into F-388
    F-388: F-359 merged in, rewritten
    F-361: merged into F-379
    F-379: F-361 merged in, rewritten
    F-168: rewritten
    written: 2 repoints in 2 files
    ledger.py check: fortress-gap-ledger.md, 1235 rows, 0 fail the template
    step 7: nothing owed yet
    apply.sh: done. Paths to commit, with the chunk folder (no logs) and tests/integers/:
      explorations/coordinator/FACTS.md explorations/coordinator/FACTS-history.md
      explorations/fortress-gap-ledger.md explorations/fortress-gap-ledger-history.md
      explorations/coordinator/PLAN.md explorations/coordinator/review-queue.md
      explorations/coordinator/overnight-2026-12-04/runs/chunks/integers/ explorations/coordinator/overnight-2026-12-04/tests/integers/

- **Measures**, before and after (FACTS bytes, characters and entries; the openings' bytes by `facts-extract.sh 'titles:'`, and the bold openings' characters):
  - before: `FACTS bytes=440961 chars=440812 entries=348 titles_bytes=64021 bold_chars=61649`
  - after: `FACTS bytes=438998 chars=438849 entries=346 titles_bytes=62977 bold_chars=60619`
- **Refusals.** None.
- **Step 5.** `concepts.md` merged into `overnight-2026-12-04/CONCEPTS.md`, its section "For the skill writer" appended to `tmp/overnight-12-04/for-skill-writer.md`; `queue.md` appended to `overnight-2026-12-04/QUEUE.md`; in the commit after this one.
