# Rewriting entries, a few or all

This part is for work on entries of FACTS or POSITIONS, or on rows of the gap ledger. It can be a handful of facts or a whole file. What a good entry is stands in `references/record.md`.

**The record landing and the clarity workflow are one process with two ways in.** The rules of an entry and the checks are the same. The landing takes what a batch changed. The clarity workflow takes any entries by their numbers, such as the facts of one probe. After each landing it runs on the facts that came in beside the batches (`references/batch.md`, "The landing", step 6).

## A consolidation

**A large rewrite is tried small, seen by the curator, and tested by what its readers decide.** A whole record in a form that he then rejects is lost work, and only he can say whether the form is right. So three or four entries come first, their new texts beside the old ones on a page (`references/pages.md`). The rest follows on his go, and is checked without him.

**The test is whether fresh workers decide as well by the new text as by the old.** For a piece of the work, a worker writes a quiz of the choices that its entries bear on, with a key. At least two fresh Opus workers answer it from the old entries and two from the new. If the new ones score lower, look where the point was lost. If all readers of the new text missed it and all of the old one had it, the rewrite dropped or changed what they needed. It is mended and passes before it goes in. Keep the test small and use what is at hand: it must not cost more than the rewrite.

**No claim ever stands nowhere.** Pieces may run side by side, each a run of its own that writes only its own entries. A claim that moves to another piece stays in its old entry until that piece has landed. For a while it may stand twice.

**A worker gets only what it can hold in its context.** For the ledger this is his decision: many small workers, each with some of its rows. Before rows are corrected, a script finds those that may be out of date, so that nobody reads all of them, and doubles are looked for, because they tell which rows become one. If the ledger is to get other sections or views, he sees that before it starts. The scripts lie in `explorations/coordinator/ledger-health-2026-10-22/scripts/`, each run with `python3 -I`:

- `signals.py`: rows that cite a file that is gone, or whose defect a commit says is fixed. About a minute.
- `unpinned.py`: rows of open defects that cite a line of the tree and no commit for it.
- `sizes.py COMMIT`: rows near the allowed 1,200 characters, and how the ledger has grown since that commit.

## The consolidation tools

**A process that worked is run again as it is, and put right where it fails.** The ways were found over months and then put into workflows. Choose the one that fits, give it the arguments and files that its README names, and no rules of your own. If one does not do its job:

1. A worker finds out why, from its runs and its post-mortems (`references/analysis.md`).
2. The correction is shown to work in a pilot, and proposed to the curator with that result.
3. The corrected workflow runs over the whole record.
4. Every later landing runs the very same briefs and checks. A process that is put right for one landing only fails again at the next.

The workflows, under `explorations/coordinator/`, each with a `README.md`:

- `positions-audit/`: whether an entry of POSITIONS comes from the curator's words, or from an agent's summary or default. Its writer changes only a sentence that is false, stale or not his. It runs before the clarity workflow on entries that it has not traced.
- `tools/record-clarity/`: the clarity workflow. It makes entries read on their own, with their meaning kept. For FACTS it first judges each entry by the checks below. With `plan.md` in a piece's folder it also moves each claim to the entry that owns it. With `findings.md` there, it corrects what a review found, and only that. It leaves two files for you: `queue.md`, open questions, and `concepts.md`, terms for the orientation workflow. The README has the size of a piece and the steps after one.
- `tools/ledger-clarity/` and `tools/ledger-pass/`: rows of the ledger. `tools/plan-consolidate/`: PLAN.
- `tools/orientation/`: the part of `fortress-repo` on what the revival changed, `references/revival-changes.md`, short enough to be read whole. It is brought up to date after each landing. Its consolidate mode runs when a cold read or its quiz shows that the part no longer reads whole, or when an update goes past the README's budget.
- `tools/record-landing/`: brings the record in line after a batch, without a pilot (`references/batch.md`, "The landing").

Decide the open questions of the runs as any decision: only one that is the curator's goes in the review queue.

Fable does not review entry by entry.

## The checks of a fact

The clarity workflow uses these words. Only a check that fails or cannot be settled is written down, with the passage. No score is given.

- **scope**: title and text agree on the path, the conditions and the limits, and claim no more than the evidence shows;
- **present meaning**: a reader can tell a property of today from a measurement tied to its day, without a batch's history;
- **evidence**: the cited support exists and holds the claim, and the entry says its kind and its uncertainty;
- **comprehension**: a reader can say the fact, and what it means, in own words;
- **ownership**: one subject, and no repair history or copied count hides it;
- **consistency**: entries on the same subject agree, or say how their scopes differ, or that they conflict.

Each entry then gets one of four words. **keep**: every check passes. **reword**: the meaning holds, and the wording or the stated scope fails. **reorganize**: detail moves out, or the entry is merged or split. **investigate**: the support or the consistency is not settled, and that question comes first. An entry that fails scope, evidence or consistency does not stay as it is.

Five worked examples, about 9,000 tokens, to read before the first entries: `facts-extract.sh 'doc:explorations/coordinator/process-engineering/record-rule-draft.md#Worked examples'`.
