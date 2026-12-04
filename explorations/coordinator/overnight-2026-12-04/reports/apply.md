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

## comprises

- **Verdict and ruling.** `tests/comprises/gate.md`: PASS, FABLE yes (F-121's claim 7 removed). `judge/FJ-comprises.md` (03:41 UTC): LAND; the removal stands. One reading differs from the checker's, the ruling not: F-255's R-?2 sentence is a restatement of the row's claim, landed since a hold brings back the same words with no row; its cut is owed at the next pass on F-255. The judge does not endorse by default the checker's proposed repair (F-62 naming item 284), since item 284 now cites F-62.
- **Holds.** None. F-52 and F-148 keep their lines, as the judge's files leave them.
- **Adjusted.** Nothing. Since the run's start only the chunk integers had landed (`218489d2a`); it writes none of this chunk's 27 entries, 5 rows or 4 repointed lines, and retires F-359 and F-361, which no line of this chunk cites. The script's guard passed on `main` as it stood, so `apply.sh` ran as K tried it.
- **Step 7.** Every line of `judgement.md`'s "For the chunks that follow" waits: none of export (F-94 into F-227), overloading and classes (F-76's claims 6 and 7, F-281's claim 8, F-406's claim 7), inference (F-250's pointer to F-85), arrays (F-151's pointer to F-227) or natives (F-421's claim 4, which has no taker) has landed. Between this chunk and integers no line is owed.
- **The chain** (head before `2f58ea4d1`): `apply.sh`, `record.py check --base`, `ledger.py landing-check`, `check-index.sh` (no line gained against its run before the apply). The script's output:

    guard: 27 entries, 5 rows and 4 repoints as at 832988d7c; 23 pointers resolve
    row 1237, in "2. Types: generics, static parameters, inference and coercion" (R-?1)
    row 1238, in "2. Types: generics, static parameters, inference and coercion" (R-?3)
    row 1239, in "2. Types: generics, static parameters, inference and coercion" (R-?5)
    row 1240, in "3. Traits, objects and components" (R-?2)
    row 1241, in "5. Overloading on the compiled path: checker and dispatch" (R-?4)
    row 406: rewritten (1176 characters); its earlier line is in fortress-gap-ledger-history.md
    row 407: rewritten (1022 characters); its earlier line is in fortress-gap-ledger-history.md
    row 470: rewritten (1189 characters); its earlier line is in fortress-gap-ledger-history.md
    row 682: rewritten (1158 characters); its earlier line is in fortress-gap-ledger-history.md
    row 1173: rewritten (1172 characters); its earlier line is in fortress-gap-ledger-history.md
    apply.py: 5 changes
    F-21: rewritten
    F-29: rewritten
    F-44: rewritten
    F-45: rewritten
    F-46: rewritten
    F-47: rewritten
    F-48: rewritten
    F-121: merged into F-62
    F-62: F-121 merged in, rewritten
    F-64: rewritten
    F-70: rewritten
    F-72: rewritten
    F-94: rewritten
    F-225: rewritten
    F-227: rewritten
    F-244: merged into F-250
    F-250: F-244 merged in, rewritten
    F-251: rewritten
    F-255: rewritten
    F-256: rewritten
    F-270: rewritten
    F-377: rewritten
    F-386: rewritten
    F-167: rewritten
    F-175: merged into F-171
    F-171: F-175 merged in, rewritten
    F-184: rewritten
    written: 4 repoints in 3 files
    ledger.py check: fortress-gap-ledger.md, 1240 rows, 0 fail the template
    apply.sh: done. Paths to commit, with the chunk folder (no logs, no *.done) and tests/comprises/:
      explorations/coordinator/FACTS.md explorations/coordinator/FACTS-history.md
      explorations/fortress-gap-ledger.md explorations/fortress-gap-ledger-history.md
      explorations/coordinator/PLAN.md explorations/coordinator/review-queue.md
      .claude/skills/fortress-repo/references/sources.md
      explorations/coordinator/overnight-2026-12-04/runs/chunks/comprises/ explorations/coordinator/overnight-2026-12-04/tests/comprises/

- **Measures**, before and after (FACTS bytes, characters and entries; the openings' bytes by `facts-extract.sh 'titles:'`, and the bold openings' characters):
  - before: `FACTS bytes=438998 chars=438849 entries=346 titles_bytes=62977 bold_chars=60619`
  - after: `FACTS bytes=436573 chars=436426 entries=343 titles_bytes=60643 bold_chars=58308`
- **Refusals.** The first run of the chain, from `2f58ea4d1`, stopped at `check-index.sh` and restored every file with `git checkout`: its lists gained `runs/chunks/natives/queue.md` among the notes without a line (and the two counts with it), a file that the natives run wrote while the chain ran, not the apply. Decision: the chain now counts a gained line against the chunk only where it names a path that the apply wrote, or is not a count line; the second run is the one above.
- **Step 5.** `concepts.md` merged into `overnight-2026-12-04/CONCEPTS.md` (its section "For the skill writer" says none found, and goes to `tmp/overnight-12-04/for-skill-writer.md` as such); `queue.md` appended to `overnight-2026-12-04/QUEUE.md`; in the commit after this one.
