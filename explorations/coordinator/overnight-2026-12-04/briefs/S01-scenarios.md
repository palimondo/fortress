<!-- The brief of the Opus authors of the night of 2026-12-04 who each write one chunk's test of decisions, scenarios and key, from the old entries only, before the chunk is rewritten. -->

# One chunk's test of decisions

Read `explorations/coordinator/overnight-2026-12-04/briefs/00-common.md` first. Tier: Opus, effort high. Your launch message names your chunk, its entries and your output file.

## The problem

Tonight each chunk of FACTS, as the sorting map cuts them (`explorations/coordinator/sorting-map-2026-12-02/MAP.md`, section 6), is rewritten by the re-sort: entries split, merged, rewritten in place; a defect's description sent to its ledger row; a claim that changes no decision removed. Before a chunk lands, a test of decisions compares how a fresh reader decides from the old entries and from the new (`GOAL.md`, gate 1). Earlier rewrites of FACTS lost decisions that the old entries carried (the test of 2026-11-24: old entries 35 and 36 of 36, rewrites 32 and 33). You write the test for your chunk, from the old entries alone.

## The form

The form is the record test's of 2026-11-24: `explorations/coordinator/process-engineering/record-test/2026-11-24/README.md`, `questions.md` and `key.md`. Read all three first. The pilot's chunk has a test of this form, made tonight: `record-test/2026-12-03/` beside it, whose README says how its scenarios were aimed at what the re-sort does to the chunk; follow it. Each scenario puts the reader in a role, quotes the entries that a brief would hand it as `{FACTS n}` lines, and asks a task; the key gives the right decision, the sentences it rests on, where else the facts live, whether a pointer must be followed, the wrong answers, and the rubric, decision 0 to 2 and sources 0 to 1. The kit's `fill.py` replaces each `{FACTS n}` line by the entry.

## What to write

- Four to six scenarios. Each is a decision that the coordinator or a worker makes in the coming work (`explorations/coordinator/PLAN.md`, its first section, says where the work stands), and rests on two or three entries of your chunk; an entry outside the chunk may join one when the decision needs it.
- Take first, word for word with its key, each scenario of 2026-11-24 whose entries all lie in your chunk.
- Aim the others where a rewrite can lose a decision. The map's section 5 gives each entry's disposition and section 6 your chunk's crossing parts: an entry that is split or merged, a condition or a limit deep in a long entry, a defect beside its property, an entry the map cuts heavily, and a claim that a writer could judge to change no decision while a task turns on it. Section 8 lists claims that no check settled: keep them out of a key, or check them first.
- The key quotes the old sentences that the right answer rests on, and checks each one that states a property of the tree against its source with a bounded read: a key that is wrong grades a reader wrong.
- Write at the base: the commit of `main` when you start (`git rev-parse main`). Name it in the head of `questions.md`. Read FACTS, the ledger and the reports only as they stand at that commit. Never open `explorations/coordinator/overnight-2026-12-04/runs/`, which holds the new texts.

## Your files

- `explorations/coordinator/overnight-2026-12-04/tests/<chunk>/questions.md` and `key.md`, in the kit's form; and your output file, `tests/<chunk>.md`, a short report: the base, each scenario's entries and why you chose it, and the key's sentences that you checked against the tree.
- Commit the three files and push `main`. The copies of the test delete this folder, so no reader sees your key.

## Your final message

The chunk, the number of scenarios, the entries they rest on, the commit; then a line `DONE`.
