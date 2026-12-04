<!-- The findings that round 2 of the re-sort corrects in the chunk "r2-whose": for each entry, the sentence whose few words of whose a decision is round 1 cut or wrote wrong, the right reading and its ground, from the gate checks and Fable rulings of the chunks comprises, classes and overloading and from the sweep of round 2's preparation. -->

# Findings: chunk "r2-whose"

Paths are under `explorations/coordinator/overnight-2026-12-04/` unless they start at the repository's root. "Round 1's text" is the entry's line in its chunk's `runs/chunks/<chunk>/proposals.apply`; "the old line" is the entry as `main` holds it; "the line before the landing" is the entry at the parent of its chunk's apply commit. The rule for every block: the few words of a mark or a pointer say whose a decision is (the curator's; a worker's or the coordinator's choice; a default that the curator has not decided; deliberate), `judge/R07-pilot-2.md`, section 3, item 1, and section 6, rule 5. A review-queue item that cites the entry goes in the apply file's note line, not in the entry (`judge/FJ-comprises.md`, section 1).

## F-62 (landed; F-121 merged into it)

- **The sentence at issue:** F-121's last sentence, removed at the merge: "Whether it becomes live now that the checker opens such variables is an open question, whose default leaves it." F-62's landed text says that the team's spelling "stays a comment beside the live clause (P-44)" and nothing of whose the open question is.
- **The right reading:** F-62 keeps the few words that say whose the question is and its default: whether the team's clause becomes live is the curator's open question, its default leaving it a comment (P-44).
- **Its ground:** F-121's line before `54fa1d2e2`; review-queue item 284 (making the clause live "reads P-44 anew, so it is his"); `tests/comprises/gate.md`, gate 1 (B, a new reader, put the question to the curator again); `judge/R07-pilot-2.md`, section 6, rule 5, which came after `judge/FJ-comprises.md` let the removal stand. Arguable: FJ-comprises ruled that no decision turned on it.

## F-225 (landed)

- **The sentence at issue:** "In a trait whose `comprises` clause lists types, `self` in the bodies is instead the trait met with the union of those types, ...: P-146 names the self-typed traits only, and this reading is the choice of a batch's plan."
- **The right reading:** the reading is a batch plan's default, fork K1 of climb batch 36, which the curator has not decided; the line before the landing said "a default of a batch's plan, which the curator has not decided".
- **Its ground:** F-225's line before `54fa1d2e2`; `coordinator/CLIMB-BATCH-36.md`, section 3, fork K1; review-queue item 621 (consequential and open; "Landed: ... at its default"); `coordinator/climb-batch-36-review.md`, section 2, point 1. F-277, in this chunk, cites F-225 for this default.

## F-377 (landed)

- **The sentence at issue:** "Two casts are added where the verifier, which checks no interface type, needs none: at a declared trait type strictly below self's trait, the planner's choice (...); and at an arm that is `self` where the conditional stands at a trait type, ..., a worker's choice beyond the plan (...)."
- **The right reading:** the first cast is a planner's default, and the curator has decided neither cast, as the line before the landing said ("a planner's default; ... a worker's choice beyond the plan. The curator has decided neither."). F-377 is the record's statement of these two choices.
- **Its ground:** F-377's line before `54fa1d2e2`; review-queue items 571 and 578, left at the triage of 2026-11-23, 578 with "F-372 to F-377 state what its rungs built"; `judge/FJ-classes.md`, F-406 (the same batch's forks, the same cut, held).

## F-391 (landed)

- **The sentence at issue:** "The trait table's search of the prelude's four components for a bare name that the component does not declare stays until the prelude goes, a worker's choice (`compile-ladder/rung-api-method-index/REPORT.md`, "Decisions" 4), and no compiled test reaches it."
- **The right reading:** "the batch plan's default (fork R1)": the report calls it fork R1's default, not a worker's choice.
- **Its ground:** `compile-ladder/rung-api-method-index/REPORT.md`, "Decisions" 4; `coordinator/CLIMB-BATCH-33.md`, section 3, fork R1 ("Default: so; the worker reports whether any test still reaches it"); review-queue item 604 (run 2's forks, taken at the planner's defaults; "F-388 to F-391 state what rungs N, W, G and R built"); `tests/classes/gate.md`, gate 5; `judge/FJ-classes.md`, section 2.

## F-372 (held)

- **The sentence at issue** (round 1's text): "Both readings, the lower type's declaration and the api's body, are a worker's choice (`compile-ladder/rung-method-forwarders/REPORT.md`, "Decisions" 1 and 3)."
- **The right reading:** "the batch plan's defaults (forks M1 and M2), which the curator has not decided". The report's decisions 1 and 3 choose how to build each default, not the readings. The rest of round 1's text stands (R-1037's scope, the two-path sentence, the one-claim opening).
- **Its ground:** `coordinator/CLIMB-BATCH-31.md`, section 3, forks M1 and M2 ("Default: so"); review-queue item 559 (consequential and open, "Default: as landed"), which names F-372 as its home; `coordinator/PLAN.md`, "Climb batch 31, listed for his review", M.worker.1; `judge/FJ-classes.md`, "F-372".

## F-406 (held)

- **The sentence at issue** (round 1's text): "The written method is the batch plan's default (fork M2), and the forwarder a worker's choice; the way not taken was to make each call through the trait (...)."
- **The right reading:** round 1's text with "; the curator has decided neither" after "a worker's choice", as the old line says it. Its claim 7 stays out: F-225 states it.
- **Its ground:** the old line ("The curator has decided neither."); `coordinator/CLIMB-BATCH-35.md`, fork M2; `reviews/batch-35b-review.md`, "Record defaults" ("F-403, F-405 and F-406 state what E, L and M built"); `judge/FJ-classes.md`, "F-406".

## F-75 (landed)

- **The sentence at issue:** "...; that width is a worker's choice (`rung-return-rule-object/REPORT.md`, "Decisions", item 2)."
- **The right reading:** "a worker's choice, which the curator has not decided", as the line before the landing said ("a worker chose that width, and the curator has not decided it").
- **Its ground:** F-75's line before `9d1a7992c`; `tests/overloading/gate.md`, gate 1 and gate 5 (the dropped words were true: review-queue item 568 settles only the tuple half; scenario 19's key rests on them); `judge/R07-pilot-2.md`, section 6, rule 5. Its check applied the cut by R07's item 5's exception, the test showing the readers unaffected; the form keeps the words.

## F-277 (held)

- **The sentence at issue** (round 1's text): "It reads `self` in a trait whose `comprises` clause lists types as the trait met with the union of those types too, a batch's choice at a default (F-225)."
- **The right reading:** "a batch's choice at a default, which the curator has not decided (F-225)", as the old line says ("a batch's default that the curator has not decided (F-225)"). The rest of round 1's text stands ("(R-786, where which reading is right is open)", "(R-713, likewise open)").
- **Its ground:** the old line; review-queue item 621 (fork K1); `tests/overloading/gate.md`, "The holds"; `judge/FJ-overloading.md`.

## F-375 (held)

- **The sentence at issue** (round 1's text): "Choices, each at a default: the coordinator's, to read no `comprises` clause and to leave unjudged a declaration that writes no return type; the batch planner's, the check of value types, and one step that both refuses the invalid pair that loaded and loads the valid pair that was refused; and a worker's, the three readings (`rung-walk-value-bound/REPORT.md`, "Decisions")."
- **The right reading:** the sentence ends "; the curator has decided none of them", as the old line says.
- **Its ground:** the old line ("the curator has decided none of them"); `tests/overloading/gate.md`, "The holds"; `judge/FJ-overloading.md`.
- **With it:** F-379's load-check sentence (the giver, plan head) is cut from F-379 when F-375 lands.
