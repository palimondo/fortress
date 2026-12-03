<!-- The clarity workflow: rewrite POSITIONS or FACTS entries so that each reads on its own, with a cold read and a fidelity check, as a Workflow run; how to run it and what to do with its output. -->

# The clarity workflow

`record-clarity.js` rewrites record entries so that a reader who knows the language, but never saw the conversation or the batch behind an entry, can tell what it says. It is the process of the clarity pilot of 2026-10-22 (`positions-audit/clarity/`, ten POSITIONS entries, approved and applied at `6b560762f`), run as a Workflow, in the shape of the `fortress-repo` skill rewrite of 2026-10-08 (Workflow run `wf_185878c8-0fb`: writers, cold readers, a fix round). Its standard is Astra's review, `explorations/reviews/revival-record-synthesis.md`.

## What runs, for each chunk of about ten entries

1. **Assess** (FACTS only): Astra's rubric over every entry (`assess.md`); a disposition each: keep, reword, reorganize or investigate. Only reword and reorganize go on.
2. **Write**: the stream's headless Opus writer (`writer-stream.sh`, the skill writer's standing brief) with `writer.md`. For POSITIONS its evidence is the provenance audit's, by `entries.py`; for FACTS, the assessment and each entry's cited sources. A Sonnet step only runs the command and waits (`wait.py`).
3. **Cold read**: an Opus reader with only the `fortress-repo` skill's core and area parts, never its revival part (`coldread.md`).
4. **Check**: fidelity against the sources, and the reader's answers against the source meaning (`check.md`).
5. **Fix**: the writer's second round (`fix.md`), in the same stream, so it resumes the session that wrote the chunk with its evidence in the cache.
6. **Reread**: a second cold read of the fixed entries.
7. **Judge**: once, per entry, apply or hold (`judge.md`), so that no chunk loops; it writes `final.apply` and `queue.md`.

**The writer stream.** One headless Opus session per Workflow run takes its chunks in turn (`flock`), resumed while its context stays under 400K tokens written and its cache is warm (under 50 minutes idle), and started fresh otherwise. In the pilot its fix round wrote 61K tokens, where a fresh writer would read everything again. The Workflow tool runs at most two agents at once in each run, not on the machine: run several runs side by side, each with its own stream.

## Running it

    Workflow({ scriptPath: '/home/user/fortress/explorations/coordinator/tools/record-clarity/record-clarity.js',
               args: { kind: 'positions' | 'facts', out: '/abs/folder/', stream: 'name', chunks: [{ name: 'c1', entries: ['P-7', 'P-8'] }] } })

`from: 'judge'` runs only the judge, on chunks written before the judge existed.

To correct what a review found, put `findings.md` in each chunk's folder before the run: one block per entry, each finding with the sentence at issue, the right reading and its ground.

Each chunk's files land in `out` + its name: `proposals.md`, `clean.txt`, `proposals.apply`, `concepts.md`, `cold-read.md`, `check.md`, `cold-read-2.md`, `judgement.md`, `final.apply`, `queue.md`, the writer's logs, and for FACTS `assessment.md`. Resume a killed run with the same script path, `resumeFromRunId` and the same args, byte for byte.

## After a chunk

The coordinator's part is mechanical:
- apply the judge's `final.apply` on a copy of the record, `record.py check --base`, then on `main`, and commit the record with the chunk's files;
- file `queue.md` in `review-queue.md` (a worker, for several chunks at once);
- merge `concepts.md` into the concepts list that the orientation workflow reads.

POSITIONS entries need the provenance audit's evidence first: for entries it has not traced, run the mining workflow (`positions-audit/README.md`).

## The re-sort of FACTS

The re-sort of FACTS that the curator ordered on 2026-12-01 (`../../record-consolidation-plan.md`, "The order he set", step 3, with the openings of step 4 in the same pass) runs through this workflow, one chunk of the sorting map at a time, with `kind: 'facts'`. A chunk is in re-sort mode when its folder holds `plan.md`: then every role reads `resort.md`, the rules of the re-sort, and the writer writes the files that it names beside its own. The chunks are the twelve of the map's section 6 (`../../sorting-map-2026-12-02/MAP.md`), in its order of application.

**Before the run**, for each chunk, write its `plan.md` in `out` + its name:

1. A head, by hand: the chunk's name; its receivers, each entry outside the chunk that takes a claim from an entry of the chunk, with the claims (the map's section 6, "Order and the parts that cross chunks", and `map.json`'s `cross_chunk_parts`, the rows whose `from_chunk` is the chunk); its givers, each entry outside the chunk that sends one (the rows whose `to_chunk` is the chunk); and each part that an earlier chunk's run already wrote into a receiver of this chunk, so that it is not written twice.
2. The map's lines for the chunk's entries, by the helper of the batch mode's draft, which keeps the head: `python3 -I ../../postmortem-2026-11-24-record-regrowth/adjustments/record-batch/map-lines.py ../../sorting-map-2026-12-02/ OUT/NAME/plan.md F-n ...` (paths from this folder), with the chunk's entries in the map's order.

Then launch as above, `kind: 'facts'`, one run for each stream. In the run, the assessor adds the receivers to the entries to rewrite.

**After a chunk of the re-sort**, besides "After a chunk" above, in this order, first in a copy of the tree (a detached worktree of `main`, with `--root` for `record.py` and `ledger.py`), then on `main`:

1. `final.add`: for each row line, `ledger.py add ROWFILE --section TITLE`, its title from the `## ` line above it; then replace its label (`R-?1`, from the comment line above it) by the row's number in `final.apply`, `final.rewrite`, `final-splits/` and `final-repoint.md`.
2. `final.rewrite`: `python3 ../ledger-clarity/apply.py CHUNK_FOLDER`.
3. `final.apply`: `record.py apply` with `--by 'the re-sort, chunk NAME'`.
4. Each folder of `final-splits/`: `record.py split F-N kept.md new-1.md ... [--section TITLE] --dry-run > repoint.txt`; every line of `repoint.txt` is `keep`; for each line of the folder's `repoint.md`, found in `repoint.txt` by its file and its words (its line number may have moved in step 3), write the number that the dry run gives to `new-1.md` for `NEW1`, and so on; then the same command with `--repoint repoint.txt` in place of `--dry-run`.
5. `final-repoint.md`: change each line that it lists, in place.
6. `record.py check --base`, `ledger.py check` and `ledger.py landing-check BASE`; and the chunk's openings, `facts-extract.sh 'titles:'`, measured against the base for its entries.

Commit the record files, the ledger and their histories, the repointed files and the chunk's folder in one commit, and push. A chunk that takes a claim from a chunk applied later leaves the claim in both entries until that chunk runs; a chunk that gives one to a receiver has written the receiver, which the receiver's own chunk then finds done (step 1 of "Before the run").
