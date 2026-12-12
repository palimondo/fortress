<!-- The change of PLAN.md that climb batch 41's record needs, for the coordinator to apply, line by line, each old line moved word for word to PLAN-history.md; the planner edits no PLAN line itself (its brief). Written against PLAN.md at `45684610cc`; each place is found by its words, since the coordinator's own commits may move its line numbers. -->

# PLAN's change for climb batch 41

Move each line that this change rewrites or removes, word for word as it then stands, to `explorations/coordinator/PLAN-history.md`, under the heading **"Moved at climb batch 41's plan, 2026-12-11"**, with this note under the heading: "The planner of climb batch 41 wrote the change (`compile-ladder/plan-41/plan-change.md`); the coordinator applied it. His word of 07:59 UTC on 2026-12-11, 'pack the next batch to the rim with smart decisions, eliminating naive work, eliminating all the gaps, rows that were detected that are blocking us, so that we get everything compiled', and his choice of one run." (Quote his words as the record quotes them: `coordinator/CLIMB-BATCH-41.md`, section 2, "The go".)

Sections 1 and 2 go in before the launch; sections 3 to 6 after the landing, where the landing bears them out, each sentence that says what the batch did corrected to what it did.

## 1. "Where we stand", the line that starts `- **Next.**`

Replace the whole line with:

> - **Next.** Climb batch 41, one run, phase 4's step 2, its third target, at his word of 07:59 UTC on 2026-12-11 and his choice of one run: microGPT's three programs compiled and run on the one library, their quick checks 7 of 7 with no workaround, and the naive costs of the compiled step removed (`coordinator/CLIMB-BATCH-41.md`). With the four wall fixes of the probes of 11 December together, the planner ran the three quick checks 7 of 7 compiled and C5's check beside C4 14 of 14, and the full checks 40 of 40 once each had one line respelled (`compile-ladder/plan-41/probes/composition/notes.md`). Before its launch: the draft rows D-1 to D-4 filed (`compile-ladder/plan-41/rows-to-file.md`); the gate's step that compiles the three quick checks applied to the workflow (`compile-ladder/plan-41/gate-step.md`); the record's Fable check; forks G1, P0 and R1 to the review queue at their defaults; the generator spliced; the base build `/home/user/fortress-base41`. What is in flight, and the steps due before each launch, is `coordinator/BOOT.md`.

## 2. Phase 4, step 2: the batch's line

After the bullets of the paragraph that starts `**Step 2, its second target. Climb batch 40:`, and before the paragraph that starts `The step's other walls`, insert:

> **Step 2, its third target. Climb batch 41: microGPT's three programs compiled and running, and the naive costs of the compiled step removed.** His word of 07:59 UTC on 2026-12-11, and his choice of one run with everything, since the probes had measured each fix on patched trees. One run, six rungs, no two on one declaration (`coordinator/CLIMB-BATCH-41.md`):
> - K, the code generator's dispatch through a later supertrait and a table at each call at an opened size (R-1435, R-1457, R-1460, R-1455 where small, and the full checks' one line, draft row D-4); C, the checker's capture of a static parameter's name (R-1436, R-1458, R-470 where small); A, the grammar's templates under the compiled checker and the expansion's parentheses (R-1063, R-1441, R-291, R-1202, R-290 and R-1177 where small); T, the compiled arms run in line where nothing forks, in their place in the pedigree (draft row D-2; P-187, P-176); P, `CONVERSE` and the deterministic random numbers in the one library on both paths (P-188, P-187); G, one grain knob for the scalar ranges, the strided ranges and the matrix product (P-186; R-609 and R-522 where small).
> - The commit stage compiles and runs the three quick checks on the landed tree, report-only, beside the walk check (`compile-ladder/plan-41/gate-step.md`), from this batch on.

## 3. Phase 4, step 4, the bullet that starts `- The walls that only the switch shows and that stand`

Replace its last sentence, ``R-1063 is traced, with a fix that skips `GrammarDecl` in the checker's three walks of an api (F-492; `compile-ladder/plan-41/probes/apl-compiled/r1063.patch`), and it is the APL program's first compiled wall (F-491).``, with:

> R-1063, the APL program's first compiled wall (F-491), is fixed by climb batch 41's rung A, which skips `GrammarDecl` in the checker's three walks of an api (F-492).

And after the bullet that starts `- \`Reflect\`'s 28 bindings stay on walk's glue`, insert:

> - The prelude's designs that the one library takes before the deletion: `CONVERSE` for `INVERSE`, everywhere (P-188), and the deterministic random numbers `drandom` and `drandomZZ32`, with the tasks' pedigree, on both paths (P-187): climb batch 41's rung P. `SQCAP` on comparisons, which the team's `ComparisonTest1` also uses, waits with the harvest's D3 (fork P0 of `coordinator/CLIMB-BATCH-41.md`; review queue). D4, R-348's saturating test lines, has his answer in P-73: the one library declares the specification's saturating operators over the existing helpers, before the switch-over (R-797).

## 4. Phase 5

- In the bullet that starts `- The model's static types (decision D).`, replace `Under the checker C4 now has no site, and the APL program one, at its grammar's binding template (R-1441; F-58).` with `Under the checker C4 now has no site, and the APL program none since climb batch 41's rung A fixed its grammar's binding template (R-1441; F-58).`
- In the sub-bullet that starts `  - Which program the phase's exit means is not stated here:`, replace `under the checker the APL program keeps one site, at its grammar's binding template (R-1441; F-58), and compiled it stops first at R-1063 (F-491).` with `since climb batch 41 all three programs pass their quick checks compiled on the one library (the commit stage's compiled check), and C4's and the APL program's full checks pass 40 of 40 compiled.`

## 5. Phase 6

- In the paragraph that starts `Timed once, compiled on climb batch 40b's tree`, append: `Climb batch 41 removes the three largest naive costs that the probes of 11 December measured, each below, and the speed after it is measured once on the landed tree, the programs unhacked (`coordinator/CLIMB-BATCH-41.md`, section 6, "After the landing").`
- In the bullet that starts `- The library's own splits:`, replace its last sentence, `` `mul` gets its grain with the first compiled kernel, since no performance decision rests on anything but a compiled timing (P-29; review-queue item 523, settled at the triage of 2026-12-08). `` with: `` His P-186: one run-time knob, `FORTRESS_LOOP_CHUNK` through `runtime.loopChunk()`, read on both paths, 16 where unset, which the scalar ranges, the strided ranges and `mul` take, a dimension of at most N elements running in sequence (fork G1's default): climb batch 41's rung G. A dynamic choice at each point of use, his "later", and the knob's value at four threads, measured on the landed tree, come after. ``
- In the bullet that starts `- The lookup table rebuilt per call:`, replace `Its row: R-1460.` with `Its row: R-1460, fixed by climb batch 41's rung K, one static table for each call site.`
- In the bullet that starts `- The task objects where nothing forks:`, append: `Climb batch 41's rung T asks before it makes the task, and runs an arm that does not fork in line under a stand-in that keeps its place in the pedigree (P-187; draft row D-2). Walk's `do … also do` makes every block a task with no spawning test, which costs walk nothing measurable and is left (draft row D-3).`

## 6. "Beside the steps", the lines of the checker, walk and the code generator

After the landing, the record-landing workflow drops from these lines each row that the batch closed, as it does at every landing; this change adds nothing to them. The rows that climb batch 40b opened and this batch leaves stay on their lines (`coordinator/CLIMB-BATCH-41.md`, section 5, "Left out, each with its home").
