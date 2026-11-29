<!-- Brief D: how FACTS is read, by whom, and what its size and its errors cost. -->

# Brief D: how FACTS is used, and what its size costs

Read `brief-common.md` beside this file first. An earlier measurement is `explorations/coordinator/postmortem-2026-11-24-record-regrowth/evidence/test-names-use.md` (45 workers; an entry supplied 10 of the 450 tests that they ran): read how it found the worker transcripts, and build on its method.

The curator asks whether the size of FACTS is the right problem. Measure what the record costs and gives, from the transcripts of the workers and of the coordinating session (the session's own under `/root/.claude/projects/-home-user-fortress/`, with its `subagents/` folders; the backup `/home/user/fortress-transcripts-blinded` holds earlier parts). Never print a transcript: count with scripts, and bound every output.

1. **The workers.** For the rung workers, planners, judges and reviewers of the last five batches (climb batches 34 to 36 with their second runs): how many times does a worker query the record (`facts-extract.sh`), with which kinds of query, how many entries and how many characters does it get, and what share of its whole input is that? Which entries are read most, and how many of the 339 were read by nobody in those batches? How many characters of FACTS does a brief quote or name on average?
2. **The coordinator.** What does the coordinating session read of FACTS, when, and how many characters: at a boot (the entries that POSITIONS cites), at a batch landing (FACTS whole), at the record-landing workflow? Per batch, how many tokens is that?
3. **What a reader does with an entry.** In a sample of 20 worker reads of an entry, read the worker's next steps: did the entry change what the worker did (it chose a way, skipped a measurement, found a row or a test), did the worker open the cited report or code anyway, or did nothing follow? Give the 20 as a table with one line each.
4. **Errors against size.** `evidence/stale-claims.md` found 93 false or stale claims in 70 entries. In the transcripts of those batches, is there a case where a worker acted on a stale or false entry, or where a worker found an entry wrong and said so? Search the workers' reports for such words.
5. **So what costs.** From 1 to 4: what would a FACTS of half the size save per batch, in tokens and as a share of a batch's whole spend? What would the same effort spent on false and stale claims, or on entries that nobody reads, change?

Your report: `explorations/coordinator/postmortem-2026-11-24-record-regrowth/evidence/pilot-review/d-use.md`. Your final message: the answers to 1 to 5 in a few lines each, with the numbers, and what you could not measure.
