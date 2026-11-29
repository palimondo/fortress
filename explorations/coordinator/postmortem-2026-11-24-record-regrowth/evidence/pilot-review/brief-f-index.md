<!-- Brief F: a probe. The pilot's 49 entries written as index lines, from the entry-by-entry review's verdicts, so that the test of decisions can show whether an entry's body is needed beside its homes. -->

# Brief F: the pilot's entries as index lines, for a probe

Read `brief-common.md` beside this file first, then the `coordinator` skill's `references/record.md`, "What an entry is". This is a probe for the curator's question "are we solving the right problem?". Nothing of it lands: you write an apply file and a short report in this folder, and you apply the file only in a work tree of your own.

## The finding that the probe tests

Four reviewers went through the pilot's 49 entries as the curator did (`e-part1.md`, `e-part2-round1.md`, `e-part2-round2a.md`, `e-part2-round2b.md` in this folder). Their verdict for most entries: another home already holds what the entry says, such as a revised chapter of the specification, a decision in POSITIONS, a ledger row, a report section, a test, or a part of the worker skill; a few entries hold a sentence or two that no other home holds. A measurement of five batches found that workers read few entries and that 190 of the 339 were read by no worker (`d-use.md`). If that is right, an entry's body is a copy, and what a reader needs from FACTS is to learn that the fact exists and where it is held. The probe: write the 49 entries in that form, then let the test of decisions compare readers of the old entries with readers of these.

## The form of an index line

`- F-N **Title.** Text.` on one line, as `record.py` asks, where:

- the title states the fact itself in plain words, true of the tree today (the reviews name the false or stale titles: correct them from the review's evidence);
- then, only if the review found them, the one or two sentences that no other home holds, in the review's words or closer to the source: a worker's choice that the curator has not decided, a measurement that a decision rests on, a condition that changes what a worker does;
- then one sentence that names where the rest is held, each home with a few words on what it holds: "Held in: the specification's chapter on inference, section X (the rule and its contexts); row 506 (the tie that is refused); `compiler_tests/InferCoercion*` (the tests); the rung's report, section 3 (the measurements)."

Write nothing else: no restating of what a home holds, no history, no list of tests beyond the one name or pattern that guards the fact. Plain short sentences, active voice, no sentence that starts with "So". Two limits: a fact does not name a skill as its home (the skill is written from the record), so where a review's only home is a skill part, keep the claim itself in one or two sentences and name the code or the report as its home; and keep every pointer to a decision that the old entry has, as it is. Before you write an entry's "Held in" sentence, check that each home exists and holds the claim, with a bounded read; where a home does not hold what the review says, keep the sentence in the entry and note it in your report.

## What to do

1. Make a work tree of `main`'s head outside the repository (`git worktree add --detach /home/user/rec-index HEAD`).
2. Write `index.apply` in this folder, in the form of `evidence/pilot-2/round-1.apply` (the tool's header: `python3 explorations/coordinator/tools/record.py --help`): one `set` for each of the 49 entries, merging none and removing none, so that every number stays.
3. Apply it in the work tree (`record.py apply FILE --root /home/user/rec-index`, with `--note "probe: index lines"` if the tool asks) and run `record.py check --base HEAD --root /home/user/rec-index`. Leave the tree applied and not committed.
4. Write `f-index.md` in this folder: the sizes before and after, per entry and in total; each entry where you kept more than the review said, and why; each home that did not hold what a review said.
5. Commit and push `index.apply` and `f-index.md`.

You have about 30 minutes; the test waits on you. Your final message: the total before and after, the count of entries whose home failed your check, and the path of the apply file.
