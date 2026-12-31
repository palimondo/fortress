<!-- The clarity workflow: rewrite POSITIONS or FACTS entries so that each reads on its own, with a cold read and a fidelity check, as a Workflow run; how to run it and what to do with its output. -->

# The clarity workflow

`record-clarity.js` rewrites record entries so that a reader who knows the language, but never saw the conversation or the batch behind an entry, can tell what it says. It is the process of the clarity pilot of 2026-10-22 (`positions-audit/clarity/`, ten POSITIONS entries, approved and applied at `6b560762f`), run as a Workflow, in the shape of the `fortress-repo` skill rewrite of 2026-10-08 (Workflow run `wf_185878c8-0fb`: writers, cold readers, a fix round). Its standard is Astra's review, `explorations/reviews/revival-record-synthesis.md`.

## What runs, for each chunk of about ten entries

1. **Assess** (FACTS only): Astra's rubric over every entry (`assess.md`); a disposition each: keep, reword, reorganize or investigate. Only reword and reorganize go on. In re-sort mode its product is the settlement of each flagged claim (`resort.md`, "The assessor's part").
2. **Write**: the stream's headless Opus writer (`writer-stream.sh`, the skill writer's standing brief) with `writer.md`. For POSITIONS its evidence is the provenance audit's, by `entries.py`; for FACTS, the assessment and each entry's cited sources. A Sonnet step only runs the command and waits (`wait.py`).
3. **Cold read**: an Opus reader with only the `fortress-repo` skill's core and area parts, never its revival part (`coldread.md`). The workflow that writes the episodes, `../../process-engineering/workbench/accounts/episodes.js`, uses this brief too, so a change of it is held against both.
4. **Check**: fidelity against the sources, and the reader's answers against the source meaning (`check.md`).
5. **Fix**: the writer's second round (`fix.md`), in the same stream, so it resumes the session that wrote the chunk with its evidence in the cache.
6. **Reread**: a second cold read of the fixed entries.
7. **Judge**: once, per entry, apply or hold (`judge.md`), so that no chunk loops; it writes `final.apply` and `queue.md`.

**The writer stream.** One headless Opus session per Workflow run takes its chunks in turn (`flock`), resumed while its context stays under 400K tokens written and its cache is warm (under 50 minutes idle), and started fresh otherwise. In the pilot its fix round wrote 61K tokens, where a fresh writer would read everything again. The Workflow tool runs at most two agents at once in each run, not on the machine: run several runs side by side, each with its own stream.

## Running it

    Workflow({ scriptPath: '/home/user/fortress/explorations/coordinator/tools/record-clarity/record-clarity.js',
               args: { kind: 'positions' | 'facts', out: '/abs/folder/', stream: 'name', chunks: [{ name: 'c1', entries: ['P-7', 'P-8'] }] } })

`from: 'judge'` runs only the judge, on chunks written before the judge existed.

**Which entries of FACTS.** The workflow takes a batch's own entries after its push and before its record landing, and those from beside the batches after the landing (the `coordinator` skill's `references/batch.md`, "The landing", steps 4 and 7). `python3 -I explorations/coordinator/tools/record-clarity/unpassed.py` picks them, with `--batch` or `--beside`: each new entry, and each with at least as many changed words as `WORDS` in the script says. The rule is the same at every landing. The last line names the entries with fewer. `--numbers` prints the list as the `entries` want it. A `plan.md` for each chunk names what is likely to merge, split or go. It puts the chunk into re-sort mode, so the steps after it are those of "After a chunk of the re-sort", below. Without a `plan.md` they are those of "After a chunk", with `--by 'the clarity workflow, chunk NAME'`. An entry leaves the list once its history has a block of either label, and a batch's entry also at the record landing. It comes back when somebody rewords it. An entry cost 130K to 300K tokens written, tests included (4 and 25 December 2026).

To correct what a review found, put `findings.md` in each chunk's folder before the run: one block per entry, each finding with the sentence at issue, the right reading and its ground.

Each chunk's files land in `out` + its name: `proposals.md`, `clean.txt`, `proposals.apply`, `concepts.md`, `cold-read.md`, `check.md`, `cold-read-2.md`, `judgement.md`, `final.apply`, `queue.md`, the writer's logs, and for FACTS `assessment.md`. Resume a killed run with the same script path, `resumeFromRunId` and the same args, byte for byte.

## After a chunk

The coordinator's part is mechanical:
- apply the judge's `final.apply` on a copy of the record, `record.py check --base`, then on `main`, and commit the record with the chunk's files;
- file `queue.md` in `review-queue.md` (a worker, for several chunks at once);
- merge `concepts.md` into the concepts list that the orientation workflow reads.

POSITIONS entries need the provenance audit's evidence first: for entries it has not traced, run the mining workflow (`positions-audit/README.md`).

## The re-sort of FACTS

The re-sort of FACTS that the curator ordered on 2026-12-01 (`../../record-consolidation-plan.md`, "The order he set", step 3, with the openings of step 4 in the same pass) runs through this workflow, one chunk of the sorting map at a time, with `kind: 'facts'`. A chunk is in re-sort mode when its folder holds `plan.md`: then every role reads `resort.md`, the rules of the re-sort, and the writer writes the files that it names beside its own. The chunks are the twelve of the map's section 6 (`../../sorting-map-2026-12-02/MAP.md`). The second run of its pilot proved this form and these steps (`../../overnight-2026-12-04/evidence/judge/R07-pilot-2.md`); every later consolidation of FACTS runs by them. The chunks may run one after another or side by side, in runs of their own. Either way, a run writes only the entries of its chunk, and each part that crosses chunks is written once, by the chunk that holds its receiver: the giver keeps the claim until that chunk lands, and the applier then cuts it (`resort.md`, "Entries outside the chunk").

**Before the run**, for each chunk, write its `plan.md` in `out` + its name:

1. A head, by hand: the chunk's name; its receivers, each entry outside the chunk that takes a claim from an entry of the chunk (the map's section 6, "Order and the parts that cross chunks", and `map.json`'s `cross_chunk_parts`, the rows whose `from_chunk` is the chunk), each with the claim's words, the chunk that writes it, and "the giver keeps it until that chunk lands"; its givers, each entry outside the chunk that sends one (the rows whose `to_chunk` is the chunk), each with the claim's words at the base, which this chunk's writer adds to the taking entry; and the lines that the judges of chunks already run wrote for this chunk, under "For the chunks that follow". Name each entry of the chunk, and each receiver and giver, that changed since the map's base by more than its row citations (a word diff of its line).
2. The map's lines for the chunk's entries, by the helper of the batch mode's draft, which keeps the head: `python3 -I ../../postmortem-2026-11-24-record-regrowth/evidence/adjustments/record-batch/map-lines.py ../../sorting-map-2026-12-02/ OUT/NAME/plan.md F-n ...` (paths from this folder), with the chunk's entries in the map's order.

Then launch as above, `kind: 'facts'`, one run for each stream; runs side by side each have their own stream.

**After a chunk of the re-sort**, besides "After a chunk" above, in this order, first in a copy of the tree (a detached worktree of `main`, with `--root` for `record.py` and `ledger.py`), then on `main`:

0. The guard, before anything is written: each entry that `final.apply` writes, merges or removes, each row of `final.rewrite` and each line of `final-repoint.md` must stand as at the run's start commit. Where one changed since, adjust the file to `main` as it stands, and say so in the commit: a change made since stays; a claim kept for a chunk that has not landed stays where it is; a pointer to a number that a landed chunk retired is repointed. The pilot's `apply.sh` (`../../overnight-2026-12-04/evidence/tests/pilot-2/apply.sh`) is this guard as a script.
1. `final.add`: for each row line, `ledger.py add ROWFILE --section TITLE`, its title from the `## ` line above it; then replace its label (`R-?1`, from the comment line above it) by the row's number in `final.apply`, `final.rewrite`, `final-splits/` and `final-repoint.md`.
2. `final.rewrite`: `python3 ../ledger-clarity/apply.py CHUNK_FOLDER`.
3. `final.apply`: `record.py apply` with `--by 'the re-sort, chunk NAME'`.
4. Each folder of `final-splits/`: `record.py split F-N kept.md new-1.md ... [--section TITLE] --note NOTE --dry-run > repoint.txt`, with the line of the folder's `section.txt` as TITLE and that of its `note.txt` as NOTE; every line of `repoint.txt` is `keep`; for each line of the folder's `repoint.md`, found in `repoint.txt` by its file and its words (its line number may have moved in step 3), write the number that the dry run gives to `new-1.md` for `NEW1`, and so on; then the same command with `--repoint repoint.txt` in place of `--dry-run`.
5. `final-repoint.md`: change each line that it lists, in place; its part "FACTS and POSITIONS, for the applier" waits for step 7.
6. `record.py check --base`, `ledger.py check` and `ledger.py landing-check BASE`; and the chunk's openings, `facts-extract.sh 'titles:'`, measured against the base for its entries. Write these measures into the chunk's folder, beside `judgement.md`.
7. The judges' lines "For the chunks that follow", this chunk's and those of each chunk landed before it: act on each line whose two chunks have now both landed. Cut a claim kept in a giver from the giver, by its words, with `record.py set`, and repoint each line that cites the giver for it; retire a giver kept unmerged for it, as merged into the entry that holds its last claim, and repoint each line that cites it for a claim to that claim's home; change a listed pointer's number, and nothing else in its line, with `record.py set`. A line whose other chunk has not run yet goes into that chunk's `plan.md` head, in the same commit. A line whose other chunk is running waits for its landing.

Commit the record files, the ledger and their histories, the repointed files, the plans that step 7 changed and the chunk's folder in one commit, and push. Merge the "For the skill writer" lines of the chunk's `concepts.md` into the skill writer's next task, not into the concepts list. While two chunks land apart, a claim may stand in two entries, never in none.
