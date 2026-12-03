<!-- The brief of the Opus workers of the night of 2026-12-04 who each write the plan.md of chunks of the FACTS re-sort, so that the chunks can run side by side in the clarity workflow's re-sort mode. -->

# The chunks' plans, for runs side by side

Read `explorations/coordinator/overnight-2026-12-04/briefs/00-common.md` first. Tier: Opus, effort high. Your launch message names your chunks, one item each.

## The problem

The re-sort of FACTS runs through the clarity workflow's re-sort mode: a chunk's folder that holds `plan.md` makes every role follow `explorations/coordinator/tools/record-clarity/resort.md`. How a `plan.md` is made: the tool's README, "The re-sort of FACTS", "Before the run", a head by hand and the map's lines by `map-lines.py`. The pilot's, for the chunk `inference`, is the worked example: `explorations/coordinator/resort-pilot-2026-12-03/evidence/inference/plan.md`, and its making in `process-engineering/resort-pilot-prep-2026-12-03.md`, section 3.6.

The README's head assumes that the chunks run one after another: the giving chunk writes each receiver in another chunk, and the receiver's chunk, run later, finds that part done. Tonight the eleven chunks run side by side, and `inference` beside them; a receiver would then be written twice, by its own chunk and by the giver. So tonight each part that crosses chunks is written once, by the chunk that holds the receiver:

- in the head of the receiver's chunk, each giver outside the chunk, with the claims that it gives, from the giver's text at the base: the writer adds them to the receiver;
- in the head of the giver's chunk, each receiver outside the chunk, with the claims that leave: the writer does not write the receiver, and keeps those claims in the giver; the applier cuts them once the receiver's chunk has landed;
- the pilot's chunk, `inference`, follows the same rule in its second run.

The parts: the sorting map, `explorations/coordinator/sorting-map-2026-12-02/MAP.md`, section 6, "Order and the parts that cross chunks", and `map.json`'s `cross_chunk_parts`.

## What you do, for each of your chunks

1. Write `explorations/coordinator/overnight-2026-12-04/runs/chunks/<chunk>/plan.md`: the head, by the rule above, each claim in the entry's own words, checked against the claims files; then the map's lines, by `map-lines.py` as the README gives it, with the chunk's entries in the map's order (section 6).
2. Check each entry of the chunk for changes since the map's base, `274357bd3`: a word diff of its line, as the pilot's head did. Name in the head any that changed more than its row citations.
3. Commit the plans and your output file, and push `main`.

## Your output file

A short report: for each chunk, its receivers and givers with their claims, the entries changed since the map's base, and anything that the map left open for the chunk's writer (section 8). Last line: `DONE`.

## Your final message

One line per chunk: its plan's path, its receivers and givers by number; then a line `DONE`.
