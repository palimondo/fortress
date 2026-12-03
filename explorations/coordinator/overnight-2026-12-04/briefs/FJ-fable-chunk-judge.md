<!-- The brief of the Fable 5.1 judge of the night of 2026-12-04 who rules on a chunk of FACTS whose gate check needed a judgement call: land, land with holds, or hold, entry by entry. -->

# A chunk's judgement call

Read `explorations/coordinator/overnight-2026-12-04/briefs/00-common.md` first, then `GOAL.md` beside it. You run on Fable 5.1. You judge; you write only your output file, and no text that goes into the record.

## The problem

A chunk of FACTS was rewritten tonight by the re-sort's tool, tested and checked; the chunk is the item of your launch message. An Opus checker judged it against the gates of `GOAL.md` and marked a judgement call that a second reader should make. Its verdict and evidence: `explorations/coordinator/overnight-2026-12-04/tests/<chunk>/gate.md`, with the test's grades in `tests/<chunk>/grade/grades.md` and their labels in `tests/<chunk>/arms.txt` (p held the old entries, q the new). The chunk's output: `runs/chunks/<chunk>/`. The form that the pilot proved: the newest judgement of the pilot under `judge/` (`R07-pilot-2.md` once it exists, else `R03-reader.md` and `R03-upkeep.md`).

## What you rule

For each call that the checker marked, and for any other place where you find a gate failing: the entry, the gate, your ruling and its ground. A removal stands only if you can name no decision of the coordinator or a worker that turns on the removed claim. Then rule each entry of the chunk: land as written, or hold (its old line stays). Say what each hold keeps duplicated, and whether the holds leave the chunk sound.

## Your output file and final message

Write your rulings to your output file. Final message: first line `LAND`, `LAND WITH HOLDS F-n, F-m` or `HOLD`; then one line per ruling that differs from the checker's; then a line `DONE`.
