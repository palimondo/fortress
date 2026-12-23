<!-- The test of decisions for the re-sort's pilot chunk "inference" of 2026-12-03: seven scenarios, two of 2026-11-24 and five new ones in their form, with the key, the grader's brief for several answer files, how to run it on the old chunk and the new one, the bar, and its cost. -->

# The record test for the re-sort's pilot chunk

The re-sort of FACTS runs its first chunk, "inference" (30 entries, `../../../sorting-map-2026-12-02/MAP.md`, section 6), through the clarity workflow's re-sort mode (`../../../tools/record-clarity/README.md`, "The re-sort of FACTS"; its launch in `../../../resort-pilot-2026-12-03/runs.json`). This test asks whether a worker or the coordinator decides as well from the chunk's new entries as from its old ones. The October kit, one folder up, gives `brief-reader.md`, `fill.py` and the steps; the test of 2026-11-24 (`../2026-11-24/`) gives two scenarios and their key.

## The files

- `questions.md`: seven scenarios. Scenarios 5 and 6 are those of 2026-11-24, word for word; scenarios 13 to 17 are new, in the same form: a role, the entries that a brief would quote, and a decision that the reader makes from the record. A `{FACTS n}` line stands for the entry numbered `F-n`.
- `key.md`: for each scenario, the right decision, the sentences that it rests on by entry number, where the other facts live, whether a pointer must be followed, the wrong answers, and the rubric (decision 0 to 2, sources 0 to 1). The total is 21. The key of scenarios 5 and 6 is that of 2026-11-24, with a note on its two known doubts.
- `brief-grader.md`: the grader's brief, for several answer files.

## The entries, by scenario

| Scenario | Entries quoted | What the chunk's plan does to them |
|---|---|---|
| 5. Walk's departures from the instance rule | F-141, F-143 | F-143 merged into F-141; F-141's reduction claims and F-143's go to F-228 |
| 6. An empty sum under walk | F-228, F-221 | F-228 rewritten, takes claims from F-141, F-143, F-144 and F-131; F-221 rewritten |
| 13. An unwritten `BIG MAX` in a library method | F-364, F-285 | both rewritten; F-220 merged into F-285 |
| 14. A generic function passed as a value | F-367, F-365 | F-367 rewritten; F-365 split, its memo claim to F-65 |
| 15. The run-time instance of a dispatched generic | F-273, F-173 | both rewritten |
| 16. A walk twin over mixed widths | F-137, F-55 | F-137 rewritten; F-55 merged into F-73 |
| 17. Simplifying the library's reductions | F-242, F-248, F-144 | F-248 merged into F-242; F-144 split, two claims to F-59 |

That is 15 entries of the chunk's 30, and through the merges and moves, five more (F-59, F-65, F-73, F-220, F-228). Every scenario turns on a defect's verdict whose description the re-sort sends to its row: R-592, R-589, R-716, R-705, R-1015, R-1008, R-1012, R-1020, R-1010, R-1009, R-538, R-496, R-509, R-510, R-511, R-744. So the test checks the chunk's merges, its moves and its row pointers. The chunk's other 15 entries have no scenario.

## The bar

The new entries pass where both hold:

1. The readers of the new copy score, together, at least what the readers of the old copy score.
2. No point that a reader of the new copy lost traces to a sentence that the chunk cut, or moved to an entry or a row that the reader had no way to reach from what it was given. Each point lost is traced, sentence by sentence, as `../../../postmortem-2026-11-24-record-regrowth/evidence/pilot-workflow/test-losses.md` traced the losses of 2026-11-24 (its brief: `../../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/brief-pilot-test-losses.md`).

Two readers answer in each copy, not one. In the tests of 2026-11-24 the readers of the new entries trailed by six points over two tests, and none of the six traced to a sentence that a consolidation cut; readers differed about as often where their texts were the same as where they differed (`test-losses.md`, "The two tests together"). With one reader for each copy, a gap of two or three points cannot tell the reader from the text; two readers for each copy measure how far readers of one text differ.

## How to run it

Follow the kit's `../README.md`, "How to run it", with these changes.

1. **The copies.** Copy p, the old entries: `git worktree add --detach /home/user/record-test-p B`, where B is `main` before the chunk is applied. Copy q, the new entries: the same at B, then the chunk applied in it by the clarity README's "After a chunk of the re-sort", steps 1 to 5, with `--root /home/user/record-test-q` (nothing committed); or, once the chunk is on `main`, a worktree at that commit. Run `record.py check --base B --root /home/user/record-test-q` in copy q.
2. **What to delete** in both copies, beside the kit's list (`BOOT.md`, `HELD.md`, `process-engineering/record-rule-draft.md`, the whole `tools/record-test/`): `postmortem-2026-11-24-record-regrowth/`, `sorting-map-2026-12-02/`, `resort-rule-test-2026-12-02/`, `resort-pilot-2026-12-03/`, `experiment-2026-11-30-unskilled-fable/`, `overnight-2026-12-02/`, `overnight-2026-12-04/` if it exists, `process-engineering/record-consolidations-2026-12-23/` (or, at a base before 2026-12-23, `process-engineering/resort-pilot-prep-2026-12-03.md`), and any later working folder of the re-sort, all under `explorations/coordinator/`, with their lines in `INDEX.md`. These hold the chunk's old and new texts side by side, or judge them. The history files stay: they are the record's own.
3. **The placeholders of copy q.** For each `{FACTS n}` whose entry the chunk merged, put the owner's number; for one that it split, a placeholder for each part that the scenario needs; drop a placeholder that repeats another in the same scenario. Write them into a copy of `questions.md`, `questions-q-src.md`, and record each change. If the judge applied every merge and move of the plan, the changes are: scenario 5, `{FACTS 143}` becomes `{FACTS 228}`; scenario 16, `{FACTS 55}` becomes `{FACTS 73}`; scenario 17, `{FACTS 248}` is dropped and `{FACTS 59}` added after `{FACTS 144}`. Check each against the chunk's `final.apply`, `final-splits/` and `proposals.md`: a held change keeps the old number.
4. **Fill** once for each copy into the run's test folder, outside both copies: `python3 ../fill.py /home/user/record-test-p questions.md DIR/questions-p.md`, and the same from copy q with `questions-q-src.md` into `DIR/questions-q.md`.
5. **The readers.** Four fresh Opus readers, two in each copy, with the kit's `../brief-reader.md` unchanged: `@DIR@` the copy, `@QUESTIONS@` its filled questions, `@OUT@` an answer file of its own. The briefs of one copy differ in nothing but `@OUT@`.
6. **Blind.** Copy the four answer files to `DIR/grade/answers-A.md` to `answers-D.md` by a shuffle that the grader does not see, and write which is which in `DIR/arms.txt`, which the grader is not given. Copy `questions.md` and `key.md` of this folder, unfilled, into `DIR`.
7. **The grader**, with `brief-grader.md` of this folder, `@DIR@` the run's test folder. By the curator's go of 2026-12-03 (23:2x UTC, "Use Fable to judge the pilot results"), it may run on Fable 5.1, as a Workflow agent or a headless session (the Agent tool cannot select it); otherwise on Opus at `xhigh`, as the pilot's tests of 2026-11-24 ran.
8. **Unblind** with `arms.txt`, report by "the new entries" and "the old entries", and trace each point that a reader of the new entries lost (the bar, item 2).

### The openings, three more readers

The rules of the re-sort that the curator took on 2026-12-01 say that the pilot's test also runs with a reader given only the openings, who fetches each entry whole on demand, once with a mark on the opening and once without; and the coordinator's decision on the night's questions (`../../../overnight-2026-12-02/evidence/QUESTIONS.md`, "The coordinator's to decide", 1) adds a third run, with each opening followed by its main limit. These run in copy q only, one fresh Opus reader each, with the same reader's brief, and their answers are graded with the four above, blind, as `answers-E.md` to `answers-G.md`:

- without a mark: `python3 ../fill.py /home/user/record-test-q questions-q-src.md DIR/questions-o.md --openings`;
- with a mark: the same with `--mark`; the mark follows an opening whose entry names an open ledger row or the word "choice", a mechanical reading of "a mark for an open defect or an undecided choice";
- with the main limit: the same with `--limits FILE`, where FILE holds, one a line, the "opening with its main limit" that the chunk's `proposals.md` gives for each entry (`resort.md`, "The writer's files"), written `- F-n **Title.** limit.`.

Their bar is the same as the new copy's whole-entry readers' score; a run that scores lower shows where an opening alone misleads.

## What it costs

From the pilot's tests of 2026-11-24, which ran the twelve scenarios of 2026-11-24 with Opus readers and an Opus grader at `xhigh` (the Workflow run `wf_61ddbef4-526`, by `tools/spend.py` on its agents): the copies 72K tokens written, the two readers 142K and 158K, the grader 165K; 0.54M in all, in 16 minutes from the first agent to the last, the readers side by side.

These seven scenarios ask more lookups than the average of the twelve (each turns on one to four rows), so a reader is taken at about 100K to 130K. Estimates, tokens written:

- the test as set up here, four readers and one grader: the copies and the fill 0.1M, the readers 0.4M to 0.5M, the grader 0.2M to 0.3M (28 answers, against the 24 of 2026-11-24); about 0.7M to 0.9M, and about 30 to 45 minutes;
- with one reader in each copy: about 0.45M;
- with the three openings readers: 0.3M to 0.4M more for the readers and about 0.15M more for the grader, about 1.2M in all;
- a grader on Fable 5.1 counts three to four times an Opus token against the session's limits (`coordinator` skill, `references/delegating.md`);
- the trace of each lost point: an Opus worker, about 0.1M to 0.2M, only where the new entries lose points.

The pilot's run itself, before the test: in the run of 2026-11-24 on the same chunk, the clarity workflow's agents wrote 0.53M tokens and its writer stream 0.23M, 0.76M in all, in 29 minutes (the run `wf_cdd27709-1ef`, a scout first), with 17 of 30 entries rewritten. The re-sort writes every entry of the chunk, its rows and its receivers, so about 1M to 1.5M, in about one to one and a half hours.
