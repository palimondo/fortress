# Step 4: the record's state at the dates the rows were added

Dates are UTC. 115 of the 117 rows were added in September 2026 (2 in October); none before 2026-09-08.

## Dates

- The ledger file was created at b9c8ee33e, 2026-09-08 19:41:24, "Merge the three microGPT runs' gap findings into one verified ledger" (`git log --diff-filter=A -- explorations/fortress-gap-ledger.md`). It already had POSITIVE-VERIFIED in its legend and rows (e.g. row 16, row 28, row 31, row 33): the status entered the ledger on the day the ledger began, 2026-09-08. The first commit of `git log -S POSITIVE-VERIFIED` on the file is b9c8ee33e (6f97fe3af, 2026-09-09, is the next).
- The status entered the ledger's row template with ae4f8e38a, 2026-10-08 14:06, "Gap ledger rewritten to the row template in fifteen topic sections"; before that it was a legend in the file head. POSITIONS, "The gap ledger's form" was added 1632b5dfa, 2026-10-13 (git log -S; it may be a later wording of an earlier entry).
- FACTS.md was created at 8ab10d9de, 2026-09-15 10:44:13, "Coordinator's knowledge base: explorations/coordinator/ (README, FACTS with sources, POSITIONS with dates)". So 106 of the 117 rows were added before FACTS existed (20 on 09-08, 19 on 09-09, 59 on 09-14, 8 on 09-15 before 10:44); 11 after (9 on 09-16, 2 on 10-03).
- The worker skill: .claude/skills/ was created at 70736a81d, 2026-10-04 ("The three project skills"), after all but 2 of the rows; its records.md earlier name is area-records.md (26cfb123e, 2026-10-04). No skill existed when 115 rows were added.

## The legend at the ledger's birth (b9c8ee33e, 2026-09-08), explorations/fortress-gap-ledger.md lines 11-13

> One row per claim. **status** — `POSITIVE-VERIFIED` (works; ran, output recorded) · `NEGATIVE-VERIFIED` (spec settles it, reproducer confirms) · `NEGATIVE-BOUNDED` (failure reproduces; the mechanisms tried are named and are not exhaustive) · `CONTESTED` · `RETIRED` (a source claim falsified here; kept so it is not re-derived).

## Passages that told workers a positive finding goes in the ledger or carries its mark

1. 130fadf72, 2026-08-30, explorations/navigation-retrospective.md ("Process changes"): "3. **Epistemic status marks in the fact sheets.** POSITIVE-VERIFIED (ran, output recorded) vs NEGATIVE-BOUNDED (mechanisms A, B, C searched; not exhaustive). The flat 'verified facts' list gave later workers false certainty; a bounded phrasing invites the fourth mechanism instead of foreclosing it." Also "Positive ground truth, mechanically checked, is why the positive ..." (same commit, line 137 of its diff).
2. 744188b17, 2026-09-08, explorations/microgpt-run-b-handover.md, step 3 of the five-step method: "**Epistemic-status marks on every fact used.** POSITIVE-VERIFIED (ran, output recorded) vs NEGATIVE-BOUNDED (mechanisms tried, listed, not exhaustive). The gap ledger supplies the marks; the article carries them." and "Facts: explorations/fortress-gap-ledger.md (use its rows and marks rather than restating claims)".
3. 1b1cc457c, 2026-09-09, explorations/run-b/probes/worker/BRIEF.md: "explorations/fortress-gap-ledger.md is a ledger of earlier findings you may consult and cite by row number." (no instruction on where a worker's own positive finding goes).
4. 4bb9e7a2a, 2026-09-09 (process record of Run B): "The run's gap table is explorations/run-b/gaps.md: 25 rows, numbered 84 to 108 to continue explorations/fortress-gap-ledger.md, in the ledger's row format and with its status marks (16 NEGATIVE-VERIFIED, 8 POSITIVE-VERIFIED ...)": runs wrote positives into their gaps.md in the ledger's format.
5. ee036cc08, 2026-09-11, explorations/apl/gaps.md header: "Gap rows from the APL-in-Fortress side quest ... in the row format of explorations/fortress-gap-ledger.md (read its first 40 lines for the status and class vocabulary)": the APL rows 1-85, were all in gap format.
6. 3cbbc8672, 2026-09-10, explorations/apl-probes/REPORT.md: feasibility questions A-E each answered "POSITIVE-VERIFIED" and the closing table entered as ledger rows 266-283 (2026-09-15, dcf6084ac).
7. 26cfb123e, 2026-10-04, .claude/skills/fortress-repo/references/area-records.md line 45 (the earliest skill passage; records.md's earlier name): - One row per claim, with a status (`POSITIVE-VERIFIED`, `NEGATIVE-VERIFIED`, `NEGATIVE-BOUNDED`, `CONTESTED`, `RETIRED`), a class (`implementation gap`, `library gap vs spec`, `library bug`, `design limit`, `deliberate`, `typesetter`, `packaging`) and how to reproduce it, under sections by area.
8. ae4f8e38a, 2026-10-08, ledger "The row template": "POSITIVE-VERIFIED: it works; it ran and its output is recorded." and "class: ... — only for POSITIVE-VERIFIED and RETIRED."

No passage found, in the skills or in the briefs searched (git log -S on "POSITIVE", "positive finding", "gap row"), that says a positive finding does NOT go in the ledger, or names another home for it; FACTS.md did not exist until 2026-09-15.

DONE
