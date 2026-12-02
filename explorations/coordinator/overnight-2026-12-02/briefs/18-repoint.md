<!-- The brief of each Sonnet agent that decides, for each reference to a gap-ledger row that is being split, which of its halves the reference means, and writes the repoint file that the split command takes. -->

# Which half does each reference mean?

Read `explorations/coordinator/overnight-2026-12-02/briefs/00-common.md` first. Tier: Sonnet. You are one agent of a fan-out; your launch message names your rows and your output file. You write files under `/home/user/fortress/tmp/overnight/splits/`; you change no file of the tree.

## The problem

Each of your rows of the gap ledger holds several defects, and is being split into one row per defect. An Opus writer wrote the split: in `/home/user/fortress/tmp/overnight/splits/N/`, the lines `kept.row` and `new-1.row`, `new-2.row`, ..., and `halves.md`, which gives each half's label (`keep N`, `NEW1`, `NEW2`, ...) and the defect that it holds. The curator's rule: a split repoints every reference to the row, so that each reference names the row of the defect that it means. You decide, for each reference, which half. The split command, which a tools worker built, applies your decisions later, one split after another, so the new numbers and some line numbers are not known yet: you write labels, and `explorations/coordinator/overnight-2026-12-02/split-row.py` turns them into the command's repoint file when the split runs. Its header gives the files.

## For each row

1. Skip a row whose folder lacks `WRITTEN`, or holds `REJECTED`, `REPOINTED` or `APPLIED`.
2. Read `halves.md` and the split's lines.
3. List every reference to the row: `python3 /home/user/fortress/explorations/coordinator/overnight-2026-12-02/split-row.py draft N` writes `repoint.draft` in the row's folder, the split command's own list, each reference as `FILE:LINE keep N` under a `#` line that quotes it. Use this list, not another query: the command refuses a repoint file that does not judge exactly the references that it finds.
4. For each reference, read its sentence and, where it needs it, the sentence before. Decide: the half that it means; every half, where it cites the row as a whole, such as in a list of rows or in its history; or none of them, where the reference is not to this row. One reference is one decision, on its own sentence: do not decide by file.
5. In `repoint.draft`, change only each reference's target: leave `keep N` for the part that row N keeps, for every half, and for none of them (the citation then stays as it is); write `NEW1`, `NEW2`, ... for a new part, by `halves.md`. Change no `#` line and no `FILE:LINE`. The command takes one target per line: if one line cites the row twice with different halves, give the target of the first citation and list the line as hard. Then write the marker file `REPOINTED`.

## Output

Your output file: one line per row, `N: <references> references, <n> to each half, <n> to every half, <n> to none`, or `N: skipped, <reason>`; then a last line `DONE`.

## Your final message

Its first line: `DONE <chunk> rows=<n> references=<n>`. Then each reference that you found hard, with its file and line, one line each.

## The coordinator's rulings (2026-12-02, 00:5x UTC), over anything above that differs

- **Which citations are repointed.** Judge only the citations in the live texts: `explorations/coordinator/FACTS.md`, `POSITIONS.md`, `PLAN.md`, `review-queue.md`, `HELD.md`, `BOOT.md`, `INDEX.md` and `record-consolidation-plan.md`; `explorations/fortress-gap-ledger.md`; `.claude/skills/`; `ProjectFortress/`; `explorations/coordinator/tools/`; and the briefs and READMEs of the workflows. Every other citation, in a past report, its evidence, a decision record, a batch's folder or a probe, is `keep N` without reading: a report cites the record as it stood at its commit, and the row's history records the split.
- **The specification.** A citation under `Specification/` or `docs/specification/` is `keep N`: the specification's row citations are removed by their own pass, and none is rewritten tonight.
- **A citation of the whole row**, where it names the row's whole subject and not one half, is `keep N`; the split's history names the new rows. But where a live text's sentence names a moved part's own case beside the kept one, or is a list that must name every open defect of its kind (a phase's list in PLAN, a list of rows to close or gate), write `keep N` and list the line in your final message as `add NEW<k>: FILE:LINE`; the applier adds the new number beside R-N on that line after the split. (Replaced at G3, from S20's check, `84fd29ef5`.)
