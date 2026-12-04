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

## the pilot (inference, second run)

- **Verdict and ruling.** `tests/pilot-2/gate.md`: OPEN, gates 2 to 7 PASS WITH HOLDS F-60, F-51, F-55, F-73, F-78, F-137, F-85, F-285, F-271, FABLE yes. `judge/R07-pilot-2.md`: PROVEN, second line of its final message "APPLY WITH HOLDS F-141, F-60, F-51, F-55, F-73, F-78, F-137, F-85, F-285, F-271". So the second run (`runs/pilot-2/inference/`) lands and the first does not.
- **Holds.** F-141 (R07, gate 1: its new end drops R-589's "the curator's to decide"), F-60 (K, gate 5), and the judge's F-51, F-55, F-73, F-78, F-137 with R-510 and `sources.md:795` (G1), F-85 and F-285 (G4), F-271, and the rows R-717 and R-1008. Their old lines stand.
- **Adjusted.** `tests/pilot-2/apply.sh`: `HOLD = {'F-60', 'F-141'}` (it was `{'F-60'}`), and its head comment says so; tried again on a scratch worktree of `main` at `f0dc9a47a` (removed after): guard passed (22 entries and 6 rows as at `832988d7c`, 5 repointed lines once each), F-141's line unchanged, `record.py check --base` 0 failures, `ledger.py check` and `landing-check` clean. No entry or row that the pilot writes had changed on `main` since `832988d7c`, though integers and comprises had landed. The split of F-144 takes the next number on `main` (the script's dry run gives it and repoints F-85's pointer).
- **Step 7, owed with integers and comprises landed, done in the same chain** (`tmp/overnight-12-04/A-apply/step7-pilot.sh`, after `apply.sh`), by the lines of `runs/pilot-2/inference/judgement.md` and `runs/chunks/integers/judgement.md`, "For the chunks that follow", and R07 section 4:
  - F-131: its sentence "Under walk `SUM <|1, 2, 3|>` ... dies (R-436)" cut by its words (`record.py set`); F-59 states it. No live line cites F-131 for that sentence (`grep` of FACTS, POSITIONS, PLAN, the review queue and the skills: F-61, F-168, item of `review-queue.md:286` and `sources.md:795`, `:1090`, `:1190` cite F-131 for the tower, its coercions or numerals), so none is repointed.
  - F-243: retired as merged into F-242 (`record.py merge`, F-242 kept), since comprises' F-251 holds its one line; review-queue item 188 changed by hand, its three lines from F-243 to F-251 ("and F-251 holds climb batch 17's departure"; "`AnyListElementTypeWalk` and F-251"; "Home: POSITIONS, P-151; FACTS F-251; R-799").
  - F-250: cites F-59 for the casts at the identities' fallbacks. Decision: the pointer is split, "and F-59's (`additiveIdentity`'s ... `cast[\T\](1)`) and F-85's (`embiggen` typed `BigReduction[\T,T\]`)", so that the casts cite F-59 (R07: "nothing else in its line") while `embiggen` keeps its pointer as it stands (the pilot judge: "`embiggen` keeps its pointers as they stand"); nothing else in the line changed.
  - Still waiting: F-73's lines for export and numerals and F-365's for export (their chunks have not landed); F-253's repoint to F-242 is done by `record.py merge` of F-248.
- **The chain** (head before `f0dc9a47a`): `apply.sh` and step 7, `record.py check --base`, `ledger.py landing-check`, `check-index.sh` (no line gained by the apply). The output:

    guard: 22 entries and 6 rows as at 832988d7c; 5 repointed lines once each; held: F-141, F-60; the split's new entry goes to "The checker and the one library"
    row 592: rewritten (1139 characters); its earlier line is in fortress-gap-ledger-history.md
    row 825: rewritten (1093 characters); its earlier line is in fortress-gap-ledger-history.md
    row 589: rewritten (1191 characters); its earlier line is in fortress-gap-ledger-history.md
    row 1175: rewritten (848 characters); its earlier line is in fortress-gap-ledger-history.md
    row 663: rewritten (968 characters); its earlier line is in fortress-gap-ledger-history.md
    row 716: rewritten (1065 characters); its earlier line is in fortress-gap-ledger-history.md
    apply.py: 6 changes
    F-28: rewritten
    F-56: merged into F-87
    F-87: F-56 merged in, rewritten
    F-221: rewritten
    F-59: rewritten
    F-220: merged into F-228
    F-228: F-220 merged in, rewritten
    F-248: merged into F-242
    F-242: F-248 merged in, rewritten
    F-243: rewritten
    F-344: rewritten
    F-364: rewritten
    F-365: rewritten
    F-114: rewritten
    F-143: rewritten
    F-367: rewritten
    F-173: rewritten
    F-273: rewritten
    F-300: removed
    F-248: pointers rewritten in F-253
    split repoint file: F-85 -> F-422; 528 citations of F-144 kept
    F-144: F-422 split off, rewritten
    F-422: added, split off F-144
    F-144: pointers repointed to F-422 in F-85
    F-144: split; F-422 new; 1 pointer repointed, 528 kept
    written: 4 repoints in 3 files
    ledger.py check: fortress-gap-ledger.md, 1240 rows, 0 fail the template
    step 7: owed:
      F-251 changed since 832988d7c (chunk comprises landed?): retire F-243 as merged into F-242 (its one line is F-251's R-799 claim); repoint review-queue item 188: cut F-243 from "F-243 and F-251" (two lines) and cite F-251 for "FACTS F-243"; and in F-250 cite F-59, not F-85, for the casts at the identities' fallbacks
      F-131 changed since 832988d7c (chunk integers landed?): cut from F-131 its sentence "Under walk `SUM <|1, 2, 3|>`, with no static argument, is 6, ... dies (R-436)", which F-59 now states, and repoint each line that cites F-131 for it to F-59
    apply.sh: done. Paths to commit, with the chunk folder (no logs) and tests/pilot-2/:
      explorations/coordinator/FACTS.md explorations/coordinator/FACTS-history.md
      explorations/fortress-gap-ledger.md explorations/fortress-gap-ledger-history.md
      explorations/coordinator/review-queue.md explorations/coordinator/tools/orientation/regression/key.md
      .claude/skills/fortress-repo/references/sources.md
      explorations/coordinator/overnight-2026-12-04/runs/pilot-2/inference/ explorations/coordinator/overnight-2026-12-04/tests/pilot-2/
    step 7: review-queue item 188, 3 lines repointed from F-243 to F-251
    F-131: rewritten
    F-243: merged into F-242
    F-242: F-243 merged in
    F-250: rewritten
    0

- **Measures**, before and after (FACTS bytes, characters and entries; the openings' bytes by `facts-extract.sh 'titles:'`, and the bold openings' characters):
  - before: `FACTS bytes=436573 chars=436426 entries=343 titles_bytes=60643 bold_chars=58308`
  - after: `FACTS bytes=434351 chars=434204 entries=339 titles_bytes=59405 bold_chars=57097`
- **Refusals.** None.
- **Step 5.** `concepts.md` merged into `overnight-2026-12-04/CONCEPTS.md`, its section "For the skill writer", if any, to `tmp/overnight-12-04/for-skill-writer.md`; `queue.md` appended to `overnight-2026-12-04/QUEUE.md`; in the commit after this one.

## numerals

- **Verdict and ruling.** `tests/numerals/gate.md`: PASS WITH HOLDS F-345, R-327, FABLE yes. `judge/FJ-numerals.md`: LAND WITH HOLDS F-345, R-327; one ruling differs from the checker's, on two step-7 repoints of `sources.md`.
- **Holds.** F-345 (gate 5), R-327 (gates 4 and 5; so the ledger and its history are not written), and the judge's G1, F-79 and F-342 (gate 5), left out of `final.apply`. F-120 and F-420 keep their lines. Their old lines stand.
- **Adjusted.** `tests/numerals/apply.sh`'s step-7 repoints, to the Fable ruling (section 3): `sources.md:795` takes F-366 beside F-73 ("F-55, F-73, F-366, F-128, ..."), not in F-73's place; `:1190` ("folded in: F-57, F-73, F-74, ...", a provenance list) stays as written, its line cut from the script. Tried again on a scratch worktree of `main` at `1d80e0170` (removed after): guard passed, 4 step-7 repoints, `record.py check --base` 0 failures, `landing-check` no finding. Nothing else: K had tried the script after the pilot landed.
- **Step 7**, in the script: F-366's claim 7 cut (F-280 states `Equality`'s own `=/=`, integers' line) and `compiler_tests/InferNumeralTie` added; F-73's claim 5 cut (F-366 states the tied numeral, the pilot's line, home F-366 by this chunk's judge since F-342 is held); review-queue items 470 and 209 and `sources.md:795` and `:810` repointed. Waiting: sizes (F-342's claim 6, held), arrays (F-259's two `||` sentences), natives (F-328's claims 3 and 4).
- **The chain** (head before `1a9daf5c6`): `apply.sh`, `record.py check --base`, `ledger.py landing-check`, `check-index.sh` (no line gained by the apply). The output:

    guard: held F-345 (and G1: F-79, F-342) and rows R-327; 22 entries and 0 rows as at 832988d7c; 8 repoint lines once; 14 pointers resolve; step 7: F-280 holds F-366's claim 7, F-73 holds its claim 5, 5 citing lines once
    apply.py: 0 changes
    F-348: rewritten
    F-57: rewritten
    F-74: merged into F-341
    F-341: F-74 merged in, rewritten
    F-118: rewritten
    F-122: rewritten
    F-123: rewritten
    F-259: rewritten
    F-262: rewritten
    F-329: rewritten
    F-339: rewritten
    F-304: merged into F-340
    F-340: F-304 merged in, rewritten
    F-343: rewritten
    F-347: rewritten
    F-349: rewritten
    F-366: rewritten
    F-380: rewritten
    F-397: rewritten
    F-402: rewritten
    F-407: rewritten
    F-272: rewritten
    F-74: pointers rewritten in F-263, P-76
    written: 8 repoints in 2 files
    F-366: rewritten
    F-73: rewritten
    written: 4 step-7 repoints (review-queue items 470 and 209, sources.md two lines)
    ledger.py check: fortress-gap-ledger.md, 1240 rows, 0 fail the template
    step 7, the rest: nothing owed yet
    apply.sh: done. Paths to commit, with the chunk folder (no logs, no *.done) and tests/numerals/:
      explorations/coordinator/FACTS.md explorations/coordinator/FACTS-history.md
      explorations/coordinator/POSITIONS.md (P-76: the merge repoints it; POSITIONS-history.md is not written)
      explorations/fortress-gap-ledger.md explorations/fortress-gap-ledger-history.md (only where HOLD_ROWS is lifted)
      explorations/coordinator/review-queue.md explorations/coordinator/tools/orientation/regression/key.md
      .claude/skills/fortress-repo/references/sources.md
      explorations/coordinator/overnight-2026-12-04/runs/chunks/numerals/ explorations/coordinator/overnight-2026-12-04/tests/numerals/

- **Measures**, before and after (FACTS bytes, characters and entries; the openings' bytes by `facts-extract.sh 'titles:'`, and the bold openings' characters):
  - before: `FACTS bytes=434351 chars=434204 entries=339 titles_bytes=59405 bold_chars=57097`
  - after: `FACTS bytes=432963 chars=432816 entries=337 titles_bytes=58276 bold_chars=55981`
- **Refusals.** The first run of the chain, from `1d80e0170`, stopped at `check-index.sh` and restored every file: its lists gained only their first line, "INDEX.md check — <head>", whose commit had moved while the chain ran (another worker's commit). The chain now ignores that line; the second run is the one above.
- **Step 5.** `concepts.md` merged into `overnight-2026-12-04/CONCEPTS.md`, its section "For the skill writer", if any, to `tmp/overnight-12-04/for-skill-writer.md`; `queue.md` appended to `overnight-2026-12-04/QUEUE.md`; in the commit after this one.

## harness

- **Verdict and ruling.** `tests/harness/gate.md`: PASS WITH HOLDS F-283, FABLE yes (the removals of F-112 and F-162). `judge/FJ-harness.md`: LAND WITH HOLDS F-283, F-112, F-162; the removals ruled the other way: both held, their old lines stay, and the five repoints of `final-repoint.md` (the skill's `sources.md`), which serve only the removals, are not applied.
- **Holds.** F-283 (the judge's, gate 4), F-112 and F-162 (the Fable ruling). Their old lines stand.
- **Adjusted.** `tests/harness/apply.sh`: `HOLD='F-112 F-162'` (it was empty), and with both held the five repoints are skipped (the repoints file emptied, so the guard checks none and step 5 writes none); its head comment says so. Tried again on a scratch worktree of `main` at `753ccdcc4` (removed after): guard passed (21 entries, 4 rows as at `832988d7c`, 13 pointers resolve), `record.py check --base` 0 failures, `landing-check` no finding; `sources.md` not written. No step 7 is owed with the chunks landed (integers, comprises, the pilot, numerals): none has a line for this chunk, nor this chunk for them.
- **The new entry.** `final.apply`'s F-?1 (F-416's claim 8, the parser's folder) takes F-423 on `main`, since the pilot's split took F-422. The chunk classes' line for F-416's claim 8 ("the new entry F-?1 of the chunk harness") reads it as F-423.
- **Waiting (step 7):** runtime (F-9's sentence kept for F-7; P-12's pointer to F-7) and classes (F-416's claim 8 and its test clause, now F-423's).
- **The chain** (head before `619bd7b09`): `apply.sh`, `record.py check --base`, `ledger.py landing-check`, `check-index.sh` (no line gained by the apply). The output:

    guard: held F-112, F-162; 21 entries, 4 rows and 0 repoints as at 832988d7c; 13 pointers resolve; one row to add
    row 1242, in "14. Contracts, tests and tools"
    rows that cite the same files: 1071
    row 18: rewritten (905 characters); its earlier line is in fortress-gap-ledger-history.md
    row 122: rewritten (899 characters); its earlier line is in fortress-gap-ledger-history.md
    row 440: rewritten (1135 characters); its earlier line is in fortress-gap-ledger-history.md
    row 746: rewritten (998 characters); its earlier line is in fortress-gap-ledger-history.md
    apply.py: 4 changes
    F-7: rewritten
    F-17: rewritten
    F-237: rewritten
    F-98: rewritten
    F-99: rewritten
    F-100: rewritten
    F-102: rewritten
    F-104: rewritten
    F-113: rewritten
    F-203: rewritten
    F-234: rewritten
    F-383: rewritten
    F-404: rewritten
    F-239: rewritten
    F-163: rewritten
    F-166: rewritten
    F-169: rewritten
    F-319: rewritten
    F-371: rewritten
    F-182: rewritten
    F-185: rewritten
    F-423: added
    apply.sh: the new entry F-?1 is F-423: in judgement.md's lines and the classes chunk's line for F-416's claim 8, F-?1 means F-423
    written: 0 repoints in 0 file
    ledger.py check: fortress-gap-ledger.md, 1241 rows, 0 fail the template
    step 7: nothing owed yet (runtime and classes have not landed)
    apply.sh: done. Paths to commit, with the chunk folder (no logs, no *.done) and tests/harness/:
      explorations/coordinator/FACTS.md explorations/coordinator/FACTS-history.md
      explorations/fortress-gap-ledger.md explorations/fortress-gap-ledger-history.md
      .claude/skills/fortress-repo/references/sources.md
      explorations/coordinator/overnight-2026-12-04/runs/chunks/harness/ explorations/coordinator/overnight-2026-12-04/tests/harness/

- **Measures**, before and after (FACTS bytes, characters and entries; the openings' bytes by `facts-extract.sh 'titles:'`, and the bold openings' characters):
  - before: `FACTS bytes=432963 chars=432816 entries=337 titles_bytes=58276 bold_chars=55981`
  - after: `FACTS bytes=435761 chars=435614 entries=338 titles_bytes=58036 bold_chars=55734`
- **Refusals.** None.
- **Step 5.** `concepts.md` merged into `overnight-2026-12-04/CONCEPTS.md`, its section "For the skill writer", if any, to `tmp/overnight-12-04/for-skill-writer.md`; `queue.md` appended to `overnight-2026-12-04/QUEUE.md`; in the commit after this one.

## classes

- **Verdict and ruling.** `tests/classes/gate.md`: PASS WITH HOLDS F-23, F-372, F-406, FABLE yes. `judge/FJ-classes.md`: LAND WITH HOLDS F-23, F-372, F-406; no ruling differs from the checker's.
- **Holds.** F-23 (the judge's, gate 5), F-372 and F-406 (gate 2, R07 item 5: "a worker's choice" for a default the curator has not decided). Their old lines stand, F-406's less its claim 7 (step 7, F-225 states it).
- **Adjusted.** `apply.sh` ran as K tried it (`HOLD = {'F-372', 'F-406'}`); tried again on a scratch worktree of `main` at `6084d7f76` (removed after), since numerals and harness had landed after K's try: guard passed (26 entries, 3 rows and 12 repoints as at `832988d7c`, 11 pointers resolve), with the script's warning that F-182 and F-100 changed since the start, the harness chunk's lines, which take nothing of this chunk (harness's judgement, G3 and G4: F-416's claims 1 and 2 stay out of F-182, claim 8 goes to its new entry, not F-100). New numbers on `main`: rows R-1243 to R-1245; F-424 (split off F-362) and F-425 (split off F-416).
- **Step 7.** In the script: F-406's claim 7 cut from its held old line (comprises landed; F-225 states it). Owed with harness landed, done in the same chain (`tmp/overnight-12-04/A-apply/step7-classes.sh`, after `apply.sh`): F-416's claim 8 ("`RatsUtil.getTempDir` deletes its `fortress<random>rats` folder by a shutdown hook, ...") and its test clause ("; for the parser's folder, `syntax_abstractions/rats/RatsTempDirJUTest.java`") cut by their words with `record.py set`; harness's new entry F-423 holds both. No live line cites F-416 for that claim (F-403 cites it for `APPROX`), so none is repointed. Waiting: overloading (F-416's claim 7 to its new entry; F-292's "(F-400)" to F-88; F-403's pointer to F-416), runtime (F-414's claim 3, F-181's claim 8, F-352's claim 8).
- **The chain** (head before `6084d7f76`): `apply.sh` and step 7, `record.py check --base`, `ledger.py landing-check`, `check-index.sh` (no line gained by the apply). The output:

    apply.sh: warning: changed since 832988d7c (a giver, a receiver or a pointer of the chunk; see gate.md, "For the applier"): F-182, F-100
    guard: held F-372, F-406 (and F-23 by the judge); 26 entries, 3 rows and 12 repoints as at 832988d7c; 3 new rows not in the ledger; 11 pointers resolve
    row 1243, in "2. Types: generics, static parameters, inference and coercion" (R-?1)
    row 1244, in "12. The compiled path: constructs, crashes and the switch-over" (R-?2)
    row 1245, in "12. The compiled path: constructs, crashes and the switch-over" (R-?3)
    row 701: rewritten (1107 characters); its earlier line is in fortress-gap-ledger-history.md
    row 1089: rewritten (1098 characters); its earlier line is in fortress-gap-ledger-history.md
    row 1171: rewritten (868 characters); its earlier line is in fortress-gap-ledger-history.md
    apply.py: 3 changes
    F-22: rewritten
    F-39: rewritten
    F-88: rewritten
    F-226: rewritten
    F-267: rewritten
    F-320: rewritten
    F-325: rewritten
    F-338: rewritten
    F-391: rewritten
    F-392: rewritten
    F-393: rewritten
    F-394: rewritten
    F-409: rewritten
    F-387: merged into F-363
    F-363: F-387 merged in, rewritten
    F-398: merged into F-369
    F-369: F-398 merged in, rewritten
    F-378: rewritten
    F-399: rewritten
    F-400: rewritten
    F-414: rewritten
    F-368: rewritten
    F-181: rewritten
    F-362: F-424 split off, rewritten
    F-424: added, split off F-362
    F-362: split; F-424 new; 0 pointers repointed, 220 kept
    F-416: F-425 split off, rewritten
    F-425: added, split off F-416
    F-416: split; F-425 new; 0 pointers repointed, 315 kept
    written: 12 repoints in 3 files
    ledger.py check: fortress-gap-ledger.md, 1244 rows, 0 fail the template
    F-406: rewritten
    step 7: F-406's claim 7 cut; nothing else owed yet
    apply.sh: done. Paths to commit, with the chunk folder (no logs, no *.done) and tests/classes/:
      explorations/coordinator/FACTS.md explorations/coordinator/FACTS-history.md
      explorations/fortress-gap-ledger.md explorations/fortress-gap-ledger-history.md
      explorations/coordinator/review-queue.md explorations/coordinator/tools/orientation/regression/key.md
      .claude/skills/fortress-repo/references/sources.md
      explorations/coordinator/overnight-2026-12-04/runs/chunks/classes/ explorations/coordinator/overnight-2026-12-04/tests/classes/
    F-416: rewritten

- **Measures**, before and after (FACTS bytes, characters and entries; the openings' bytes by `facts-extract.sh 'titles:'`, and the bold openings' characters):
  - before: `FACTS bytes=435761 chars=435614 entries=338 titles_bytes=58036 bold_chars=55734`
  - after: `FACTS bytes=434738 chars=434589 entries=338 titles_bytes=57123 bold_chars=54816`
- **Refusals.** None.
- **Step 5.** `concepts.md` merged into `overnight-2026-12-04/CONCEPTS.md`, its section "For the skill writer", if any, to `tmp/overnight-12-04/for-skill-writer.md`; `queue.md` appended to `overnight-2026-12-04/QUEUE.md`; in the commit after this one.

## export

- **Verdict and ruling.** `tests/export/gate.md`: PASS WITH HOLDS F-235, R-308, FABLE yes. `judge/FJ-export.md`: LAND WITH HOLDS F-235, R-308; no ruling differs from the checker's (one reading of R-308's later repair: the next pass may cut its 685 sentence rather than reword it, F-111 owning the measurement).
- **Holds.** F-235 (gate 5), R-308 (gate 5, R07 item 3; its old line kept, its pointer to the retired F-289 repointed to F-111 inside it), and the judge's R-833 and R-1172. Their old lines stand.
- **Adjusted.** Nothing: `apply.sh` ran as K wrote it; tried again on a scratch worktree of `main` at `8d84e9994` (removed after), since classes, harness and numerals had landed after K's try: guard passed (28 entries, 3 rows, R-308, P-39 and 13 repoints as at `832988d7c`, 22 pointers resolve), `record.py check --base` 0 failures, `landing-check` no finding. None of the chunks landed since K's try has a line for this one, nor this one for them.
- **Step 7, in the script.** Comprises' line: F-94 retired as merged into F-227. The pilot's line: F-73's claim 3 cut, with "and the refusal of a tie by `XXXInferAmbiguousCoercion`" (F-408 holds both). The pilot's line for F-365's memo sentence does not apply: F-235 is held, so no entry of this chunk took it, and F-365 keeps it. Waiting: F-281's claim 4 (overloading; F-282 holds it), F-396's claim 14 (runtime; F-408 holds it).
- **Written beyond the record**, by `final-repoint.md` as the judge applies it: P-39's pointer (F-66 to F-53, with its history block), `PLAN.md`, `review-queue.md`, `climb-batch-workflow.md`, `tools/distance/run.sh` (a comment's pointer), and the two skills' `references/sources.md`.
- **The chain** (head before `3d606b0e2`): `apply.sh`, `record.py check --base`, `ledger.py landing-check`, `check-index.sh` (no line gained by the apply). The output:

    guard: 28 entries, 3 rows and R-308, P-39 and 13 repoints as at 832988d7c; 22 pointers resolve
    row 430: rewritten (1045 characters); its earlier line is in fortress-gap-ledger-history.md
    row 399: rewritten (956 characters); its earlier line is in fortress-gap-ledger-history.md
    row 1113: rewritten (1095 characters); its earlier line is in fortress-gap-ledger-history.md
    apply.py: 3 changes
    row 308: rewritten (757 characters); its earlier line is in fortress-gap-ledger-history.md
    P-39: rewritten
    F-42: rewritten
    F-43: rewritten
    F-54: merged into F-53
    F-53: F-54 merged in, rewritten
    F-66: removed
    F-63: rewritten
    F-65: rewritten
    F-231: rewritten
    F-232: rewritten
    F-236: rewritten
    F-240: rewritten
    F-254: merged into F-370
    F-370: F-254 merged in, rewritten
    F-266: rewritten
    F-282: rewritten
    F-286: rewritten
    F-287: rewritten
    F-288: rewritten
    F-289: merged into F-111
    F-111: F-289 merged in, rewritten
    F-290: rewritten
    F-294: rewritten
    F-297: rewritten
    F-334: rewritten
    F-408: rewritten
    F-108: rewritten
    F-295: rewritten
    F-354: rewritten
    F-289: pointers rewritten in F-296
    written: 13 repoints in 6 files
    ledger.py check: fortress-gap-ledger.md, 1244 rows, 0 fail the template
    F-94: merged into F-227
    F-227: F-94 merged in
    F-73: rewritten
    step 7: F-365 keeps its memo sentence: F-235 is held, so no entry of this chunk took it; the pilot's own step-7 line ("cut it from F-365 ... to F-65") does not apply
    step 7, waiting for their chunks: F-281's claim 4 (chunk overloading; F-282 holds it), F-396's claim 14 (chunk runtime; F-408 holds it)
    apply.sh: done. Paths to commit, with the chunk folder (no logs, no *.done) and tests/export/:
      explorations/coordinator/FACTS.md explorations/coordinator/FACTS-history.md
      explorations/coordinator/POSITIONS.md explorations/coordinator/POSITIONS-history.md
      explorations/fortress-gap-ledger.md explorations/fortress-gap-ledger-history.md
      explorations/coordinator/PLAN.md explorations/coordinator/review-queue.md explorations/coordinator/climb-batch-workflow.md
      explorations/coordinator/tools/distance/run.sh
      .claude/skills/coordinator/references/sources.md .claude/skills/fortress-repo/references/sources.md
      explorations/coordinator/overnight-2026-12-04/runs/chunks/export/ explorations/coordinator/overnight-2026-12-04/tests/export/

- **Measures**, before and after (FACTS bytes, characters and entries; the openings' bytes by `facts-extract.sh 'titles:'`, and the bold openings' characters):
  - before: `FACTS bytes=434738 chars=434589 entries=338 titles_bytes=57123 bold_chars=54816`
  - after: `FACTS bytes=432204 chars=432055 entries=333 titles_bytes=55644 bold_chars=53369`
- **Refusals.** None.
- **Step 5.** `concepts.md` merged into `overnight-2026-12-04/CONCEPTS.md`, its section "For the skill writer", if any, to `tmp/overnight-12-04/for-skill-writer.md`; `queue.md` appended to `overnight-2026-12-04/QUEUE.md`; in the commit after this one.

## arrays

- **Verdict and ruling.** `tests/arrays/gate.md`: PASS WITH HOLDS R-1079, FABLE yes (gate 1, one point short, every loss traced away from the new text). `judge/FJ-arrays.md`: LAND WITH HOLDS R-1079; no ruling differs from the checker's.
- **Holds.** R-1079 (gates 4 and 5). No entry is held.
- **Adjusted.** Nothing: `apply.sh` ran as K wrote it; tried again on a scratch worktree of `main` at `d2cf1f313` (removed after), with integers, comprises, the pilot, numerals, harness, classes and export landed: guard passed (27 entries and 1 row as at `832988d7c`, 18 pointers resolve), `record.py check --base` 0 failures, `landing-check` no finding. The split of F-84 takes F-426 on `main`.
- **Step 7, in the script.** Integers' line: F-90's claim 8 cut (P-54 and R-795 hold it). F-421's claim 1 (`CMP` and `LEXICO` at `Unordered`, now in F-92) stays in F-421 until natives lands; natives' applier cuts it then. Numerals' two `||` sentences stay in F-259: this chunk's plan did not take them into F-276 (its judgement, "Waiting for a later pass of F-276"), so nothing is owed. Comprises' question on F-151's pointer to F-227: it stands (arrays' judge). The pilot's F-51 claim 2 is held with the pilot's G1. Waiting: overloading (F-245's "(F-276)").
- **The chain** (head before `dd84a56a4`): `apply.sh`, `record.py check --base`, `ledger.py landing-check`, `check-index.sh` (no line gained by the apply). The output:

    guard: held no entry and R-1079; 27 entries and 1 rows as at 832988d7c; 18 pointers resolve; F-90's QQ sentence cut (integers landed)
    row 729: rewritten (1161 characters); its earlier line is in fortress-gap-ledger-history.md
    apply.py: 1 changes
    F-81: rewritten
    F-82: rewritten
    F-83: rewritten
    F-89: rewritten
    F-90: rewritten
    F-91: rewritten
    F-92: rewritten
    F-93: rewritten
    F-276: rewritten
    F-278: rewritten
    F-119: rewritten
    F-133: rewritten
    F-230: rewritten
    F-249: rewritten
    F-152: rewritten
    F-154: rewritten
    F-156: rewritten
    F-157: rewritten
    F-158: rewritten
    F-159: merged into F-229
    F-229: F-159 merged in, rewritten
    F-264: rewritten
    F-279: rewritten
    F-284: rewritten
    F-317: rewritten
    F-170: rewritten
    # record.py split F-84: F-84 keeps the line of /home/user/fo
    F-84: F-426 split off, rewritten
    F-426: added, split off F-84
    F-84: split; F-426 new; 0 pointers repointed, 371 kept
    ledger.py check: fortress-gap-ledger.md, 1244 rows, 0 fail the template
    step 7: F-421 owes nothing now (natives not landed, or F-92 held)
    apply.sh: done. Paths to commit, with the chunk folder (no logs, no *.done) and tests/arrays/:
      explorations/coordinator/FACTS.md explorations/coordinator/FACTS-history.md
      explorations/fortress-gap-ledger.md explorations/fortress-gap-ledger-history.md
      explorations/coordinator/overnight-2026-12-04/runs/chunks/arrays/ explorations/coordinator/overnight-2026-12-04/tests/arrays/

- **Measures**, before and after (FACTS bytes, characters and entries; the openings' bytes by `facts-extract.sh 'titles:'`, and the bold openings' characters):
  - before: `FACTS bytes=432204 chars=432055 entries=333 titles_bytes=55644 bold_chars=53369`
  - after: `FACTS bytes=433140 chars=432997 entries=333 titles_bytes=53919 bold_chars=51647`
- **Refusals.** None.
- **Step 5.** `concepts.md` merged into `overnight-2026-12-04/CONCEPTS.md`, its section "For the skill writer", if any, to `tmp/overnight-12-04/for-skill-writer.md`; `queue.md` appended to `overnight-2026-12-04/QUEUE.md`; in the commit after this one.

## natives

- **Verdict and ruling.** `tests/natives/gate.md`: PASS WITH HOLDS F-330, F-332 (G3, F-330's merge into F-332), FABLE yes. `judge/FJ-natives.md`: LAND; the hold of G3 lifted (the two lost points of scenario 4 are readers' slips with the fact in neither copy, gate 1's "recorded, not failed"); F-421 lands as written, its `isNothing` sentence a carried claim whose home the coordinator decides; the judge's hold of F-322 stands.
- **Holds.** F-322 (the judge's, gate 5), out of `final.apply`. Its old line stands.
- **Decision on the wait.** The verdict came at 04:12 UTC; the weekly usage limit stopped the night at about 04:20, and the coordinator relaunched the Fable rulings after the reset at 10:00. I read the brief's 30 minutes as counting from that relaunch, not across the stop, and applied by the ruling, which came at 10:24.
- **Adjusted.** `tests/natives/apply.sh`: `HOLD_G3=0` (it was 1), by the ruling: F-330 merged into F-332 with the judge's files whole and K's added repoint (`sources.md:1096` to F-332). Tried again on a scratch worktree of `main` at `f9ce17087` (removed after), with eight chunks landed: guard passed (30 entries, P-162, P-164, 2 rows and 29 lines as at `832988d7c`, 41 pointers resolve), `record.py check --base` 0 failures, `landing-check` no finding. The splits take F-427 (off F-299) and F-428 (off F-308) on `main`.
- **Step 7.** In the script: numerals' line, F-328's claims 3 and 4 cut (F-123 holds them), claim 5 kept, `PLAN.md:85` and `sources.md:1089` repointed to F-123; F-331 repointed. Owed with arrays landed, done in the same chain (`tmp/overnight-12-04/A-apply/step7-natives.sh`, after `apply.sh`): F-421's claim 1 cut by the natives judge's words ("The one library's `CMP` agrees with `<`, and `LEXICO` at `Unordered` follows the specification's table: ..."), F-92 holding it with its source and test. Decision: only the sentence is cut, as the judges' lines word it; F-421 keeps `comparison.tex` among its sources and `tests/LexicoUnorderedWalk.fss` among its tests, which now serve only F-92's claim: owed to F-421's next pass. No live line cites F-421 for the claim. F-421's claim 4 (`isNothing`) stays, no taker (the ruling). Waiting: runtime (F-301's two sentences into F-11, F-333's one into F-351).
- **Written beyond the record**, by `final-repoint.md` and the script: P-162 and P-164's pointers, `PLAN.md`, `review-queue.md`, `tools/plan-consolidate/brief-A.md` and `brief-common.md`, `tools/revival-page/update.py` (it reads the count from F-32's body once F-299 is split) and its `README.md`, the skill's `references/interpreter.md` and `references/sources.md`.
- **The chain** (head before `f9ce17087`): `apply.sh` and step 7, `record.py check --base`, `ledger.py landing-check`, `check-index.sh` (no line gained by the apply). The output:

    apply.sh: warning: receivers changed since 832988d7c (a chunk landed; see step 7 below): F-123, F-92, F-21
    guard: G3 applied; 30 entries, P-162, P-164, 2 rows and 29 lines as at 832988d7c; 41 pointers resolve
    row 845: rewritten (1029 characters); its earlier line is in fortress-gap-ledger-history.md
    row 885: rewritten (990 characters); its earlier line is in fortress-gap-ledger-history.md
    apply.py: 2 changes
    F-24: rewritten
    F-301: rewritten
    F-395: rewritten
    F-32: rewritten
    F-293: rewritten
    F-298: rewritten
    F-303: rewritten
    F-306: rewritten
    F-307: rewritten
    F-309: rewritten
    F-310: rewritten
    F-311: rewritten
    F-312: rewritten
    F-314: rewritten
    F-321: rewritten
    F-323: rewritten
    F-327: rewritten
    F-328: rewritten
    F-330: merged into F-332
    F-332: F-330 merged in, rewritten
    F-333: rewritten
    F-336: rewritten
    F-337: rewritten
    F-106: rewritten
    F-421: rewritten
    F-180: rewritten
    F-183: rewritten
    F-330: pointers rewritten in F-299, P-164
    written: 20 repoints in 8 files
    F-299: the new entry is F-427; 6 citations repointed to it, every other kept
    F-299: F-427 split off, rewritten
    F-427: added, split off F-299
    F-299: pointers repointed to F-427 in P-162
    F-299: split; F-427 new; 6 pointers repointed, 1942 kept; written: explorations/coordinator/PLAN.md, explorations/coordinator/review-queue.md
    F-308: the new entry is F-428; 3 citations repointed to it, every other kept
    F-308: F-428 split off, rewritten
    F-428: added, split off F-308
    F-308: split; F-428 new; 3 pointers repointed, 794 kept; written: explorations/coordinator/PLAN.md, explorations/coordinator/review-queue.md, explorations/coordinator/tools/plan-consolidate/brief-A.md
    P-164: rewritten
    F-331: rewritten
    step 7: F-328's claims 3 and 4 cut (F-123 holds them), claim 5 kept; PLAN.md:85 and sources.md:1089 repointed to F-123
    F-328: rewritten
    step 7: F-331 repointed; nothing else owed yet
    ledger.py check: fortress-gap-ledger.md, 1244 rows, 0 fail the template
    apply.sh: done. Paths to commit, with the chunk folder (no logs, no *.done) and tests/natives/:
      explorations/coordinator/FACTS.md explorations/coordinator/FACTS-history.md
      explorations/coordinator/POSITIONS.md explorations/coordinator/POSITIONS-history.md
      explorations/fortress-gap-ledger.md explorations/fortress-gap-ledger-history.md
      explorations/coordinator/PLAN.md explorations/coordinator/review-queue.md
      explorations/coordinator/tools/plan-consolidate/brief-A.md explorations/coordinator/tools/plan-consolidate/brief-common.md
      explorations/coordinator/tools/revival-page/update.py explorations/coordinator/tools/revival-page/README.md
      .claude/skills/fortress-repo/references/interpreter.md
      .claude/skills/fortress-repo/references/sources.md
      explorations/coordinator/overnight-2026-12-04/runs/chunks/natives/ explorations/coordinator/overnight-2026-12-04/tests/natives/
    F-421: rewritten

- **Measures**, before and after (FACTS bytes, characters and entries; the openings' bytes by `facts-extract.sh 'titles:'`, and the bold openings' characters):
  - before: `FACTS bytes=433140 chars=432997 entries=333 titles_bytes=53919 bold_chars=51647`
  - after: `FACTS bytes=432218 chars=432075 entries=334 titles_bytes=52973 bold_chars=50694`
- **Refusals.** None.
- **Step 5.** `concepts.md` merged into `overnight-2026-12-04/CONCEPTS.md`, its section "For the skill writer", if any, to `tmp/overnight-12-04/for-skill-writer.md`; `queue.md` appended to `overnight-2026-12-04/QUEUE.md`; in the commit after this one.

## sizes

- **Verdict and ruling.** `tests/sizes/gate.md`: PASS WITH HOLDS F-67, F-140, FABLE yes. `judge/FJ-sizes.md` (10:26 UTC, relaunched after the usage limit's stop): LAND WITH HOLDS F-67, F-140; no ruling differs from the checker's.
- **Holds.** F-67 (gate 1, R07 item 5: its R-406 pointer drops "a part of P-40") and F-140 (its new line cites F-67's new line); the judge's G5 (F-268, F-315, the split of F-315, R-?1, `sources.md:1007`), out of the judge's files. Their old lines stand.
- **Adjusted.** Nothing: `apply.sh` ran as K wrote it (`SIZES_HOLD` unset, `HOLD = F-67 F-140`); tried again on a scratch worktree of `main` at `7351ed867` (removed after), with arrays and natives landed since K's last try: guard passed (21 entries and 5 rows as at `832988d7c`, 1 repoint line once), `record.py check --base` 0 failures, `landing-check` no finding.
- **Step 7.** In the script: F-12's pointer to F-40 (merged into F-129 here) cut, runtime not having landed. Numerals' line for F-342's claim 6 waits: F-67 is held, so its new line does not hold the clause, and F-342 keeps it. F-74's pointer is gone with its merge in numerals. Waiting: runtime (F-12's own line), G5's landing after its answer.
- **The chain** (head before `a58310f5d`): `apply.sh`, `record.py check --base`, `ledger.py landing-check`, `check-index.sh` (no line gained by the apply). The output:

    guard: held F-140, F-67 (and the judge's G5: F-268, F-315); 21 entries and 5 rows as at 832988d7c; F-12: its pointer to F-40 to cut; 1 repoint line once
    row 307: rewritten (817 characters); its earlier line is in fortress-gap-ledger-history.md
    row 763: rewritten (853 characters); its earlier line is in fortress-gap-ledger-history.md
    row 764: rewritten (1000 characters); its earlier line is in fortress-gap-ledger-history.md
    row 962: rewritten (1032 characters); its earlier line is in fortress-gap-ledger-history.md
    row 1052: rewritten (596 characters); its earlier line is in fortress-gap-ledger-history.md
    apply.py: 5 changes
    F-12: rewritten
    F-18: rewritten
    F-20: rewritten
    F-25: rewritten
    F-35: rewritten
    F-36: rewritten
    F-37: rewritten
    F-38: rewritten
    F-40: merged into F-129
    F-129: F-40 merged in, rewritten
    F-69: rewritten
    F-71: rewritten
    F-376: rewritten
    F-134: rewritten
    F-136: rewritten
    F-146: rewritten
    F-222: rewritten
    F-382: rewritten
    F-384: rewritten
    F-385: rewritten
    F-417: rewritten
    F-176: rewritten
    written: 1 repoint(s)
    ledger.py check: fortress-gap-ledger.md, 1244 rows, 0 fail the template
    step 7: nothing owed yet
    apply.sh: done. Paths to commit, with the chunk folder (no logs) and tests/sizes/:
      explorations/coordinator/FACTS.md explorations/coordinator/FACTS-history.md
      explorations/fortress-gap-ledger.md explorations/fortress-gap-ledger-history.md
      explorations/coordinator/review-queue.md
      explorations/coordinator/overnight-2026-12-04/runs/chunks/sizes/ explorations/coordinator/overnight-2026-12-04/tests/sizes/

- **Measures**, before and after (FACTS bytes, characters and entries; the openings' bytes by `facts-extract.sh 'titles:'`, and the bold openings' characters):
  - before: `FACTS bytes=432218 chars=432075 entries=334 titles_bytes=52973 bold_chars=50694`
  - after: `FACTS bytes=433297 chars=433152 entries=333 titles_bytes=52217 bold_chars=49944`
- **Refusals.** None.
- **Step 5.** `concepts.md` merged into `overnight-2026-12-04/CONCEPTS.md`, its section "For the skill writer", if any, to `tmp/overnight-12-04/for-skill-writer.md`; `queue.md` appended to `overnight-2026-12-04/QUEUE.md`; in the commit after this one.

## runtime

- **Verdict and ruling.** `tests/runtime/gate.md`: PASS, FABLE no. No Fable ruling is due.
- **Holds.** None (F-373, F-374 and F-352 weighed and lifted by the check).
- **Adjusted.** `tests/runtime/apply.sh`'s guard: the chunk sizes landed first and cut F-12's pointer "(F-40, what a size costs at run time, whose sized loop pays the same check)", F-40 being merged into F-129, the cut that this chunk's F-12 line also makes (sizes' gate, "For the applier"); the guard now passes F-12 when its line is the start's with that pointer cut, and this chunk's F-12 line stands. Tried again on a scratch worktree of `main` at `2747a9e7e` (removed after), with step 7 below: guard passed (29 entries, 3 rows and 11 repoints as at the start, 38 pointers resolve, the script's step 7 cuts found), `record.py check --base` 0 failures, `landing-check` no finding. The new row takes R-1246.
- **Step 7, in the script** (harness, classes and export landed): F-9's sentence cut (F-7) and P-12's pointer to F-7; F-414's claim 3 cut (F-117); F-181's claim 8 cut (the new row); F-396's claim 14 cut (F-408); F-352 retired into F-396 (classes' line: its claim 8 is in F-391), P-33 repointed.
- **Step 7, owed with natives landed, done in the same chain** (`tmp/overnight-12-04/A-apply/step7-runtime.sh`, after `apply.sh`), by the natives judge's words: F-301's claims 6 and 7 cut ("Escape analysis then removes every temporary box, ..." and "The library's form and the prelude's allocate the same."), F-11 holding them; F-333's claim 4 cut ("The compiled transaction keys an element of `FortressArrayStore` by array and index (`TXReadSlot`, `TXWriteSlot`)."), F-351 holding it; `sources.md:1147` and `:1158` cite F-351 beside F-333, as `final-repoint.md` ("Once the givers' chunks land") allows. F-40's "(F-301)", which the judge's line repoints to F-11, is gone: sizes merged F-40 into F-129 and removed that claim. The new F-11 no longer cites F-301.
- **The chain** (head before `2747a9e7e`): `apply.sh` and step 7, `record.py check --base`, `ledger.py landing-check`, `check-index.sh` (no line gained by the apply). The output:

    apply.sh: warning: changed since 832988d7c (natives landed? its lines are owed at step 7; see gate.md): F-301, F-333, F-40
    guard: held none; 29 entries, 3 rows and 11 repoints as at the start; the new row not in the ledger; 38 pointers resolve; step 7's 4 cuts found, their receivers hold them
    row 1246, in "12. The compiled path: constructs, crashes and the switch-over" (R-?1)
    row 604: rewritten (1111 characters); its earlier line is in fortress-gap-ledger-history.md
    row 1017: rewritten (1195 characters); its earlier line is in fortress-gap-ledger-history.md
    row 1076: rewritten (431 characters); its earlier line is in fortress-gap-ledger-history.md
    apply.py: 3 changes
    F-9: rewritten
    F-11: rewritten
    F-12: rewritten
    F-19: rewritten
    F-350: rewritten
    F-302: rewritten
    F-351: rewritten
    F-355: rewritten
    F-356: rewritten
    F-357: rewritten
    F-358: rewritten
    F-418: rewritten
    F-34: rewritten
    F-58: rewritten
    F-61: rewritten
    F-86: rewritten
    F-335: rewritten
    F-381: rewritten
    F-390: rewritten
    F-353: merged into F-396
    F-396: F-353 merged in, rewritten
    F-410: rewritten
    F-97: rewritten
    F-109: rewritten
    F-117: rewritten
    F-373: rewritten
    F-374: rewritten
    F-401: rewritten
    written: 11 repoints in 4 files
    F-352: merged into F-396
    F-396: F-352 merged in
    F-352: pointers rewritten in P-33
    F-9: rewritten
    F-396: rewritten
    F-414: rewritten
    F-181: rewritten
    P-12: rewritten
    ledger.py check: fortress-gap-ledger.md, 1245 rows, 0 fail the template
    step 7, F-301: owed now (chunk natives landed?): cut F-301's claims 6 and 7 (escape analysis removes the temporary boxes; one box stays per assignment, 16 and 24 bytes; the library's form and the prelude's allocate the same), F-11's now, which copies claim 8; F-40's "(F-301)" for the boxes of its mutable variables then cites F-11
    step 7, F-333: owed now (chunk natives landed?): cut F-333's claim 4 (the compiled FortressArrayStore's elements keyed by array and index, TXReadSlot, TXWriteSlot), F-351's now; sources.md:1147 and :1158 then cite F-351 for it
    apply.sh: done. Paths to commit, with the chunk folder (no logs, no *.done) and tests/runtime/:
      explorations/coordinator/FACTS.md explorations/coordinator/FACTS-history.md
      explorations/coordinator/POSITIONS.md explorations/coordinator/POSITIONS-history.md
      explorations/fortress-gap-ledger.md explorations/fortress-gap-ledger-history.md
      explorations/coordinator/PLAN.md explorations/coordinator/review-queue.md
      .claude/skills/fortress-repo/references/sources.md explorations/coordinator/tools/orientation/regression/key.md
      explorations/coordinator/overnight-2026-12-04/runs/chunks/runtime/ explorations/coordinator/overnight-2026-12-04/tests/runtime/
    step 7: sources.md:1147 and :1158 cite F-351 beside F-333
    F-301: rewritten
    F-333: rewritten

- **Measures**, before and after (FACTS bytes, characters and entries; the openings' bytes by `facts-extract.sh 'titles:'`, and the bold openings' characters):
  - before: `FACTS bytes=433297 chars=433152 entries=333 titles_bytes=52217 bold_chars=49944`
  - after: `FACTS bytes=432082 chars=431932 entries=331 titles_bytes=50692 bold_chars=48433`
- **Refusals.** None.
- **Step 5.** `concepts.md` merged into `overnight-2026-12-04/CONCEPTS.md`, its section "For the skill writer", if any, to `tmp/overnight-12-04/for-skill-writer.md`; `queue.md` appended to `overnight-2026-12-04/QUEUE.md`; in the commit after this one.

## overloading

- **Verdict and ruling.** `tests/overloading/gate.md`: PASS WITH HOLDS F-277, F-375, FABLE yes. `judge/FJ-overloading.md`: LAND WITH HOLDS F-277, F-375; no ruling differs from the checker's (each hold gains a ground: the choice each marks is an item at its default on the curator's list); F-75 lands, by R07's exception.
- **Holds.** F-277 and F-375 (gate 1, R07 item 5). Their old lines stand; F-379 keeps its load-check sentence, F-375 being held.
- **Adjusted.** Nothing: `apply.sh` ran as K wrote it (`HOLD='F-277 F-375'`); tried again on a scratch worktree of `main` at `b2ff3bd0b` (removed after), with every other chunk landed: guard passed (28 entries and 5 rows as at `832988d7c`, F-253, F-296 with the numbers that the pilot, export and classes retired, 6 repointed lines once each), `record.py check --base` 0 failures, `landing-check` no finding. The two new rows take R-1247 and R-1248; the split of F-281 takes F-429 and the new entry F-430. Runtime, the one chunk landed after K's last try, has no line for this chunk, nor this chunk for it.
- **Step 7, in the script:** comprises' lines (F-76's claims 6 and 7, F-281's claim 8 cut; `sources.md`'s self-type line to F-251); arrays' (F-245 merged into F-281, so its "(F-276)" is moot); classes' (F-416's claim 7 to the chain operator's new entry; F-292 merged into F-296, its "(F-400)" made F-88); integers' (F-403's old line, held there, cites the chain operator's new entry for `APPROX`; its `AplCore` sentences stay until integers' hold on F-403 is released); the pilot's (F-253's "(F-248)" made F-242); export's (F-281's claim 4, F-282 holding it).
- **Owed, not done here:** F-142's "on the tree of `d212b2c1f`" should read `d19ade2fb` (the checker's one-phrase correction, which the ruling leaves owed); in `QUEUE.md`.
- **The chain** (head before `b2ff3bd0b`): `apply.sh`, `record.py check --base`, `ledger.py landing-check`, `check-index.sh` (no line gained by the apply). The output:

    guard: 28 entries and 5 rows as at 832988d7c, F-253 with F-248 made F-242, F-296 with F-289 made F-111, F-296 with F-400 made F-88; 6 repointed lines once each; held: F-277, F-375
    row 1247, in "4. Operators and overloading under walk" (R-?1)
    row 1248, in "4. Operators and overloading under walk" (R-?2)
    row 416: rewritten (1177 characters); its earlier line is in fortress-gap-ledger-history.md
    row 539: rewritten (1154 characters); its earlier line is in fortress-gap-ledger-history.md
    row 936: rewritten (984 characters); its earlier line is in fortress-gap-ledger-history.md
    row 499: rewritten (1123 characters); its earlier line is in fortress-gap-ledger-history.md
    row 572: rewritten (709 characters); its earlier line is in fortress-gap-ledger-history.md
    apply.py: 5 changes
    split repoint file: sources.md (R-814) -> F-429; 879 citations of F-281 kept
    F-281: F-429 split off, rewritten
    F-429: added, split off F-281
    F-281: split; F-429 new; 1 pointer repointed, 879 kept; written: .claude/skills/fortress-repo/references/sources.md
    F-26: rewritten
    F-27: rewritten
    F-269: rewritten
    F-291: rewritten
    F-49: rewritten
    F-50: rewritten
    F-75: rewritten
    F-76: rewritten
    F-77: rewritten
    F-80: rewritten
    F-245: merged into F-281
    F-281: F-245 merged in
    F-265: rewritten
    F-292: merged into F-296
    F-296: F-292 merged in, rewritten
    F-142: rewritten
    F-145: rewritten
    F-147: rewritten
    F-252: rewritten
    F-253: rewritten
    F-257: rewritten
    F-258: rewritten
    F-274: rewritten
    F-275: rewritten
    F-318: rewritten
    F-155: rewritten
    F-174: rewritten
    F-223: rewritten
    F-430: added
    written: 5 repoints in 2 files
    ledger.py check: fortress-gap-ledger.md, 1247 rows, 0 fail the template
    step 7, done:
      F-76: rewritten
      F-76: rewritten
      F-281: rewritten
      sources.md: "the self type read as the trait type outside the trait", F-281 made F-251
      F-281: rewritten
      F-403: rewritten
      F-379: keeps its load-check sentence, F-375 being held
      F-416: rewritten
      F-403: rewritten
    step 7, waiting or owed:
      F-81 changed since 832988d7c (chunk arrays landed): owed: nothing: the arrays apply wrote F-81, F-276 and F-278 without "F-245", and its line on F-245's pointer to F-276 is moot with F-245 merged (runs/chunks/arrays/judgement.md, "For the chunks that follow")
      F-403: when integers' hold on F-403 is released, its new line drops the three AplCore sentences and cites the chain operator's new entry, as its old line does after this step
    apply.sh: done. Paths to commit, with the chunk folder (no logs) and tests/overloading/:
      explorations/coordinator/FACTS.md explorations/coordinator/FACTS-history.md
      explorations/fortress-gap-ledger.md explorations/fortress-gap-ledger-history.md
      explorations/coordinator/tools/orientation/regression/key.md .claude/skills/fortress-repo/references/sources.md
      explorations/coordinator/overnight-2026-12-04/runs/chunks/overloading/ explorations/coordinator/overnight-2026-12-04/tests/overloading/

- **Measures**, before and after (FACTS bytes, characters and entries; the openings' bytes by `facts-extract.sh 'titles:'`, and the bold openings' characters):
  - before: `FACTS bytes=432082 chars=431932 entries=331 titles_bytes=50692 bold_chars=48433`
  - after: `FACTS bytes=429533 chars=429383 entries=331 titles_bytes=49238 bold_chars=46979`
- **Refusals.** None.
- **Step 5.** `concepts.md` merged into `overnight-2026-12-04/CONCEPTS.md`, its section "For the skill writer", if any, to `tmp/overnight-12-04/for-skill-writer.md`; `queue.md` appended to `overnight-2026-12-04/QUEUE.md`; in the commit after this one.

# Round 2

The six chunks of round 2 of the re-sort (`runs/round2/`), at the curator's go of 13:4x UTC, applied in the order in which each became ready; their verdicts in `tests/<chunk>/gate.md`, their Fable rulings, where due, in `judge/FJ-<chunk>.md`.

## r2-owed

- **Verdict and ruling.** `tests/r2-owed/gate.md` (14:45 UTC): PASS, FABLE no. No ruling due.
- **Holds.** None.
- **Adjusted.** Nothing: `apply.sh` ran as K wrote and tried it at `1f068ba65`. Since then no chunk had landed and `git diff 1f068ba65 9eb235e1e` over FACTS, POSITIONS and the ledger is empty; the script's guard passed on `main` as it stood. The chunk writes no row, split or repoint, and no judge's line "For the chunks that follow" names it, so step 7 has nothing.
- **The chain** (head before `9eb235e1e`): `apply.sh`, `record.py check --base`, `ledger.py landing-check`, `check-index.sh` (no line gained by the apply). The output:

    guard: 7 entries as at 6c2502b6a; 7 pointers resolve (F-140, F-146, F-180, F-222, F-301, F-308, F-386)
    F-92: rewritten
    F-93: rewritten
    F-237: rewritten
    F-298: rewritten
    F-417: rewritten
    F-146: rewritten
    F-176: rewritten
    ledger.py check: fortress-gap-ledger.md, 1251 rows, 0 fail the template
    apply.sh: the seven entries stand as final.apply writes them
    apply.sh: done. Paths to commit, with the chunk folder (no logs, no *.done) and tests/r2-owed/:
      explorations/coordinator/FACTS.md explorations/coordinator/FACTS-history.md
      explorations/coordinator/overnight-2026-12-04/runs/round2/r2-owed/ explorations/coordinator/overnight-2026-12-04/tests/r2-owed/

- **Measures**, before and after (FACTS bytes, characters and entries; the openings' bytes by `facts-extract.sh 'titles:'`, and the bold openings' characters):
  - before: `FACTS bytes=429594 chars=429444 entries=331 titles_bytes=49238 bold_chars=46979`
  - after: `FACTS bytes=430173 chars=430023 entries=331 titles_bytes=49238 bold_chars=46979`
- **Refusals.** None.
- **Step 5.** `concepts.md` merged into `overnight-2026-12-04/CONCEPTS.md`, its section "For the skill writer" ("None found") appended to `tmp/overnight-12-04/for-skill-writer.md`; `queue.md` ("None") appended to `overnight-2026-12-04/QUEUE.md`; in the commit after this one.

## r2-tree

- **Verdict and ruling.** `tests/r2-tree/gate.md` (14:53 UTC): PASS WITH HOLDS F-235, FABLE no. No ruling due.
- **Holds.** F-235 (the judge's, confirmed by K: gate 5, "The arrow memo is the team's" says more than its source), with F-365's claim 7 on the arrow memo, which stays in F-365. `final.apply` already leaves F-235 out, so `HOLD` stays empty. Its old line stands; its release is `queue.md` item 1.
- **Adjusted.** Nothing: `apply.sh` ran as K wrote it. K tried it on scratch worktrees of `main` at `1f068ba65` and again at `33342640b`, after r2-owed landed; between `33342640b` and `12a09d823` FACTS, POSITIONS and the ledger did not change. The guard passed on `main` as it stood.
- **Step 7.** Nothing owed: every round-1 chunk landed before the run's start, no other round-2 chunk writes an entry or a row of this one, and the plan's line that cuts F-365's claim 7 into F-235 lapses with F-235's hold.
- **The chain** (head before `12a09d823`): `apply.sh`, `record.py check --base`, `ledger.py landing-check`, `check-index.sh` (no line gained by the apply). The output:

    guard: held none; 6 entries, F-235, F-365 and 4 rows as at the start; F-365 holds its arrow-memo claim; 9 entry and decision pointers and 17 row pointers resolve
    row 308: rewritten (825 characters); its earlier line is in fortress-gap-ledger-history.md
    row 833: rewritten (1177 characters); its earlier line is in fortress-gap-ledger-history.md
    row 1172: rewritten (947 characters); its earlier line is in fortress-gap-ledger-history.md
    row 1079: rewritten (1108 characters); its earlier line is in fortress-gap-ledger-history.md
    apply.py: 4 changes
    F-373: rewritten
    F-374: rewritten
    F-112: rewritten
    F-162: rewritten
    F-283: rewritten
    F-23: rewritten
    ledger.py check: fortress-gap-ledger.md, 1251 rows, 0 fail the template
    step 7: none owed; F-365's claim 7 on the arrow memo stays in F-365 while F-235 is held (queue.md, item 1)
    apply.sh: done. Paths to commit, with the chunk folder (no logs, no *.done) and tests/r2-tree/:
      explorations/coordinator/FACTS.md explorations/coordinator/FACTS-history.md
      explorations/fortress-gap-ledger.md explorations/fortress-gap-ledger-history.md
      explorations/coordinator/overnight-2026-12-04/runs/round2/r2-tree/ explorations/coordinator/overnight-2026-12-04/tests/r2-tree/

- **Measures**, before and after (FACTS bytes, characters and entries; the openings' bytes by `facts-extract.sh 'titles:'`, and the bold openings' characters):
  - before: `FACTS bytes=430173 chars=430023 entries=331 titles_bytes=49238 bold_chars=46979`
  - after: `FACTS bytes=430909 chars=430759 entries=331 titles_bytes=49243 bold_chars=46984`
- **Refusals.** None.
- **Step 5.** `concepts.md` merged into `overnight-2026-12-04/CONCEPTS.md`, its section "For the skill writer" (three lines: `sources.md:238`, `library.md:62`, `tests-running.md:62`) appended to `tmp/overnight-12-04/for-skill-writer.md`; `queue.md` (three items; its item 3 is QUEUE.md's "Do F-112 and F-162 leave FACTS?", to be filed once) appended to `overnight-2026-12-04/QUEUE.md`; in the commit after this one.

## r2-numbers

- **Verdict and ruling.** `tests/r2-numbers/gate.md` (14:58 UTC): PASS, FABLE no. No ruling due.
- **Holds.** None.
- **Adjusted.** Nothing: `apply.sh` ran as K wrote it (`HOLD` unset). K tried it on scratch worktrees of `main` at `5549ddbcd` and again at `a86a51944`, after r2-tree landed; between `a86a51944` and `2b2126e5d` FACTS, POSITIONS, the ledger and `sources.md` did not change. The split's new entry takes the next number on `main`, which the script reads from the split's dry run.
- **Step 7.** Nothing owed: every round-1 chunk landed before the run's start, the chunk keeps no claim for a receiver, and its two crossings (F-342 and F-67, F-268 and the split of F-315) land inside it. Its five `sources.md` repoints are in the script.
- **The chain** (head before `2b2126e5d`): `apply.sh`, `record.py check --base`, `ledger.py landing-check`, `check-index.sh` (no line gained by the apply). The output:

    guard: held none; 9 entries as at 6c2502b6a; F-20, F-129, F-48 hold their claims; 5 sources.md lines found once; 29 entry and decision pointers and 9 row pointers resolve
    F-79: rewritten
    F-342: rewritten
    F-345: rewritten
    F-67: rewritten
    F-140: rewritten
    F-268: rewritten
    F-322: rewritten
    F-332: rewritten
    split repoint file: sources.md (the `test` modifier) -> F-431; 748 citations of F-315 kept
    F-315: F-431 split off, rewritten
    F-431: added, split off F-315
    F-315: split; F-431 new; 1 pointer repointed, 748 kept; written: .claude/skills/fortress-repo/references/sources.md
    written: 5 repoints in .claude/skills/fortress-repo/references/sources.md
    ledger.py check: fortress-gap-ledger.md, 1251 rows, 0 fail the template
    apply.sh: 8 entries stand as final.apply writes them
    step 7: none owed
    apply.sh: done. Paths to commit, with the chunk folder (no logs, no *.done) and tests/r2-numbers/:
      explorations/coordinator/FACTS.md explorations/coordinator/FACTS-history.md
      .claude/skills/fortress-repo/references/sources.md
      explorations/coordinator/overnight-2026-12-04/runs/round2/r2-numbers/ explorations/coordinator/overnight-2026-12-04/tests/r2-numbers/

- **Measures**, before and after (FACTS bytes, characters and entries; the openings' bytes by `facts-extract.sh 'titles:'`, and the bold openings' characters):
  - before: `FACTS bytes=430909 chars=430759 entries=331 titles_bytes=49243 bold_chars=46984`
  - after: `FACTS bytes=432549 chars=432399 entries=332 titles_bytes=48759 bold_chars=46493`
- **Refusals.** None.
- **Step 5.** `concepts.md` merged into `overnight-2026-12-04/CONCEPTS.md`, its section "For the skill writer" (four lines: `compiler.md:109`, `compiler.md:84` twice, `tests-writing.md:12-13`) appended to `tmp/overnight-12-04/for-skill-writer.md`; `queue.md` ("No item"; it answers numerals' items 1 and 2, natives' 1 and sizes' 1 of `QUEUE.md`) appended to `overnight-2026-12-04/QUEUE.md`; in the commit after this one.

## r2-inference

- **Verdict and ruling.** `tests/r2-inference/gate.md` (14:58 UTC): PASS, FABLE no. No ruling due.
- **Holds.** None.
- **Adjusted.** Nothing: `apply.sh` ran as K wrote it (`HOLD` unset). K tried it on scratch worktrees of `main` at `cd78ee5c8` and `b734102c8`, and read r2-tree's landing against its guard. Since then r2-numbers landed (`338a78a25`): it rewrote F-342, which F-73 cites for the numeral default, and five other lines of `sources.md`. The script's guard checks both, F-342's claim and `sources.md:795` by its words, and passed on `main` as it stood, so no adjustment was owed and no second try was needed.
- **Step 7, in the script.** F-250 (chunk comprises) loses "F-85's" before `embiggen`'s type, the words staying its own. F-51's claim 2 waits for a later pass on F-119 or F-151; F-51 keeps it as its whole line until then.
- **The chain** (head before `60070048b`): `apply.sh`, `record.py check --base`, `ledger.py landing-check`, `check-index.sh` (no line gained by the apply). The output:

    guard: held none; 10 entries, F-228, F-250 and 3 rows as at the start; sources.md:795 and F-250's pointer once each; F-342 holds the numeral default; 23 entry and decision pointers and 20 row pointers resolve
    row 510: rewritten (1198 characters); its earlier line is in fortress-gap-ledger-history.md
    row 717: rewritten (1160 characters); its earlier line is in fortress-gap-ledger-history.md
    row 1008: rewritten (1192 characters); its earlier line is in fortress-gap-ledger-history.md
    apply.py: 3 changes
    F-51: rewritten
    F-55: merged into F-73
    F-73: F-55 merged in, rewritten
    F-78: rewritten
    F-137: rewritten
    F-60: rewritten
    F-85: rewritten
    F-285: rewritten
    F-141: rewritten
    F-271: rewritten
    written: 1 repoint(s) outside the record
    ledger.py check: fortress-gap-ledger.md, 1251 rows, 0 fail the template
    F-250: rewritten
    step 7: F-51 keeps its claim 2 (the array-scalar and matrix-scalar operators under walk) as its whole line until a later pass on F-119 and F-151 takes it; then retire F-51 as merged into the entry that holds it
    apply.sh: done. Paths to commit, with the chunk folder (no logs, no *.done) and tests/r2-inference/:
      explorations/coordinator/FACTS.md explorations/coordinator/FACTS-history.md
      explorations/fortress-gap-ledger.md explorations/fortress-gap-ledger-history.md
      .claude/skills/fortress-repo/references/sources.md
      explorations/coordinator/overnight-2026-12-04/runs/round2/r2-inference/ explorations/coordinator/overnight-2026-12-04/tests/r2-inference/

- **Measures**, before and after (FACTS bytes, characters and entries; the openings' bytes by `facts-extract.sh 'titles:'`, and the bold openings' characters):
  - before: `FACTS bytes=432549 chars=432399 entries=332 titles_bytes=48759 bold_chars=46493`
  - after: `FACTS bytes=432879 chars=432729 entries=331 titles_bytes=47969 bold_chars=45708`
- **Refusals.** None.
- **Step 5.** `concepts.md` merged into `overnight-2026-12-04/CONCEPTS.md`, its section "For the skill writer" ("None found") appended to `tmp/overnight-12-04/for-skill-writer.md`; `queue.md` (one item, F-137's numeral case, for a worker's probe) appended to `overnight-2026-12-04/QUEUE.md`; in the commit after this one.

## r2-integers

- **Verdict and ruling.** `tests/r2-integers/gate.md` (14:58 UTC): PASS WITH HOLDS F-124, F-125, F-132, F-261, F-263, F-331, F-172, FABLE no. No ruling due.
- **Holds.** The judge's group G1, confirmed by K (gate 5, F-263's added sentence): F-124, F-125, F-132, F-261, F-263, F-331 and F-172 keep their lines; `final.apply` already leaves them out, so the script's `HOLD` stays empty. Their release is `queue.md` items 1 to 7.
- **Adjusted.** Nothing: `apply.sh` ran as K wrote it. K tried it on scratch worktrees of `main` at `cd78ee5c8` and `1a9be5f47`. Since then r2-tree, r2-numbers and r2-inference landed; none writes F-305, F-326, F-403 or F-411, and none retires an entry or decision that the new lines cite (F-341, F-343, F-403, P-37, P-38, P-73); inference's one retirement, F-55, is cited by no line of this chunk. The guard passed on `main` as it stood. The new row takes the next number on `main`.
- **Step 7.** Nothing owed: the judge's lines "For the chunks that follow" wait with G1 or name landed chunks whose lines are met (F-313's `CHOOSE` binding, F-403's claims in F-429 and F-430).
- **The chain** (head before `9bfc455e4`): `apply.sh`, `record.py check --base`, `ledger.py landing-check`, `check-index.sh` (no line gained by the apply). The output:

    guard: held nothing; 4 entries as at 6c2502b6a; 6 pointers resolve (F-341, F-343, F-403, P-37, P-38, P-73); one row to add in "4. Operators and overloading under walk"
    row 1253, in "4. Operators and overloading under walk"
    rows that cite the same files: 184, 1121, 1231
    F-305: rewritten
    F-326: rewritten
    F-403: rewritten
    F-411: rewritten
    ledger.py check: fortress-gap-ledger.md, 1252 rows, 0 fail the template
    apply.sh: the 4 entries stand as the apply file writes them
    step 7: nothing owed
    apply.sh: done. Paths to commit, with the chunk folder (no logs, no *.done) and tests/r2-integers/:
      explorations/coordinator/FACTS.md explorations/coordinator/FACTS-history.md
      explorations/fortress-gap-ledger.md
      explorations/coordinator/overnight-2026-12-04/runs/round2/r2-integers/ explorations/coordinator/overnight-2026-12-04/tests/r2-integers/

- **Measures**, before and after (FACTS bytes, characters and entries; the openings' bytes by `facts-extract.sh 'titles:'`, and the bold openings' characters):
  - before: `FACTS bytes=432879 chars=432729 entries=331 titles_bytes=47969 bold_chars=45708`
  - after: `FACTS bytes=433328 chars=433178 entries=331 titles_bytes=47628 bold_chars=45367`
- **Refusals.** None.
- **Step 5.** `concepts.md` merged into `overnight-2026-12-04/CONCEPTS.md`, its section "For the skill writer" (none false in a skill; one tool file, `orientation/regression/key.md:661`, for the coordinator) appended to `tmp/overnight-12-04/for-skill-writer.md`; `queue.md` (seven items, one per entry of G1) appended to `overnight-2026-12-04/QUEUE.md`; in the commit after this one.

## r2-whose

- **Verdict and ruling.** `tests/r2-whose/gate.md` (15:04 UTC): PASS, FABLE no. No ruling due.
- **Holds.** None.
- **Adjusted.** Nothing: `apply.sh` ran as K wrote it (`HOLD` unset). K tried it on scratch worktrees of `main` at `fccd4f961` and again at `4fa42ffd3`, after every other round-2 chunk had landed; between `4fa42ffd3` and `c5c7d34a9` FACTS, POSITIONS, the ledger and the review queue did not change. The split's new entry takes the next number on `main`, which the script reads from the split's dry run and writes into review-queue items 517 and 578.
- **Step 7, in the script.** F-379 (chunk integers) loses its load-check sentence, which F-375's kept line now states, gated on F-375's words.
- **The chain** (head before `c5c7d34a9`): `apply.sh`, `record.py check --base`, `ledger.py landing-check`, `check-index.sh` (no line gained by the apply). The output:

    guard: held none; 10 entries as at the start (F-62, F-75, F-225, F-277, F-372, F-375, F-377, F-379, F-391, F-406); the review-queue lines once each; 27 entry and decision pointers and 12 row pointers resolve
    F-62: rewritten
    F-225: rewritten
    F-377: rewritten
    F-391: rewritten
    F-372: rewritten
    F-406: rewritten
    F-75: rewritten
    F-277: rewritten
    split: the new entry is F-432; every citation of F-375 kept
    F-375: F-432 split off, rewritten
    F-432: added, split off F-375
    F-375: split; F-432 new; 0 pointers repointed, 658 kept
    review-queue.md: items 517 (twice) and 578 now name F-432 beside F-375
    ledger.py check: fortress-gap-ledger.md, 1252 rows, 0 fail the template
    step 7: F-379: rewritten
    apply.sh: done. Paths to commit, with the chunk folder (no logs, no *.done) and tests/r2-whose/:
      explorations/coordinator/FACTS.md explorations/coordinator/FACTS-history.md
      explorations/coordinator/review-queue.md
      explorations/coordinator/overnight-2026-12-04/runs/round2/r2-whose/ explorations/coordinator/overnight-2026-12-04/tests/r2-whose/

- **Measures**, before and after (FACTS bytes, characters and entries; the openings' bytes by `facts-extract.sh 'titles:'`, and the bold openings' characters):
  - before: `FACTS bytes=433328 chars=433178 entries=331 titles_bytes=47628 bold_chars=45367`
  - after: `FACTS bytes=434548 chars=434398 entries=332 titles_bytes=47584 bold_chars=45316`
- **Refusals.** None.
- **Step 5.** `concepts.md` merged into `overnight-2026-12-04/CONCEPTS.md` with its section "For the coordinator"; its section "For the skill writer" (`SKILL.md:113` on value objects, `exploring.md`'s "The choices that are yours") appended to `tmp/overnight-12-04/for-skill-writer.md`; `queue.md` ("None") appended to `overnight-2026-12-04/QUEUE.md`; in the commit after this one.
