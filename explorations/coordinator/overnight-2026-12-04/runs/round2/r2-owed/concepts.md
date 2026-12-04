<!-- The concepts that the entries of round 2's chunk "r2-owed" use and that no entry should define, with where each should be defined for every worker, 2026-12-04. -->

# Concepts: chunk "r2-owed"

- **default that the curator has not decided**: a choice that is built and gated while the curator's answer is pending; it can be undone if he decides otherwise. Used by F-92, F-93, F-237, F-298, F-417, F-146, F-176. Define it in the `fortress-repo` core, beside "worker's choice", since every worker meets it in FACTS and must not treat it as a settled rule.
- **judgement** (as in "the tuple-comparisons judgement", "the generator-size judgement"): a review under `explorations/reviews/` that compares ways to build one thing and recommends one. Used by F-92, F-93. Define it in the short orientation that replaces the revival part.
- **coordinator**: the coordinating session, which plans the batches, briefs the workers and keeps the record. Used by F-237 ("the coordinator's choice"). Already listed for the short orientation (`runs/pilot-2/inference/concepts.md`); add F-237 to its users.
- **contested** (a row's status, `CONTESTED`): a ledger row whose behaviour no decision settles. No entry of this chunk uses it after the fix round (F-146's use was cut). Already listed by the sizes chunk (`runs/chunks/sizes/concepts.md`); define it with the gap ledger's statuses in the `fortress-repo` core.

## For the skill writer

None found.
