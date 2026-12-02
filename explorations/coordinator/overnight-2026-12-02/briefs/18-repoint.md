<!-- The brief of each Sonnet agent that decides, for each reference to a gap-ledger row that is being split, which of its halves the reference means, and writes the repoint file that the split command takes. -->

# Which half does each reference mean?

Read `explorations/coordinator/overnight-2026-12-02/briefs/00-common.md` first. Tier: Sonnet. You are one agent of a fan-out; your launch message names your rows and your output file. You write files under `/home/user/fortress/tmp/overnight/splits/`; you change no file of the tree.

## The problem

Each of your rows of the gap ledger holds several defects, and is being split into one row per defect. An Opus writer wrote the split: in `/home/user/fortress/tmp/overnight/splits/N/`, the new lines and `halves.md`, which gives each half's number or placeholder and the defect that it holds. The curator's rule: a split repoints every reference to the row, so that each reference names the row of the defect that it means. You decide, for each reference, which half. The split command, which a tools worker built, applies your decisions: read its report first, `explorations/coordinator/process-engineering/row-citations/REPORT.md`, for the query that lists who cites a row and for the form of the repoint file.

## For each row

1. Skip a row whose folder lacks `WRITTEN`, or holds `REJECTED`, `REPOINTED` or `APPLIED`.
2. Read `halves.md` and the split's lines.
3. List every reference to the row with the tools worker's query.
4. For each reference, read its sentence and, where it needs it, the sentence before. Decide: the half that it means; every half, where it cites the row as a whole, such as in a list of rows or in its history; or none of them, where the reference is not to this row. One reference is one decision, on its own sentence: do not decide by file.
5. Write the repoint file in the form of the report, in the row's folder, and the marker file `REPOINTED`.

## Output

Your output file: one line per row, `N: <references> references, <n> to each half, <n> to every half`, or `N: skipped, <reason>`; then a last line `DONE`.

## Your final message

Its first line: `DONE <chunk> rows=<n> references=<n>`. Then each reference that you found hard, with its file and line, one line each.
