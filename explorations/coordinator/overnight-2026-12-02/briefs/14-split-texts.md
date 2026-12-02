<!-- The brief of each Opus agent that writes the split of gap-ledger rows that hold several defects: the new line of the row and of each new row, ready for the split command, or the finding that the row holds one defect after all. -->

# The split of a ledger row: its new lines

Read `explorations/coordinator/overnight-2026-12-02/briefs/00-common.md` first. Tier: Opus, effort high. You are one agent of a fan-out; your launch message names your rows and your output file. You write files under `/home/user/fortress/tmp/overnight/splits/`; you change no file of the tree.

## The problem

The curator's rule: one defect per gap-ledger row, and a split repoints every reference to the row. Tonight each open row that holds several defects is split with the split command that a tools worker built: read its report first, `explorations/coordinator/process-engineering/row-citations/REPORT.md`, for the command and the files that it takes. Your rows were marked by a Sonnet reader as holding several defects, or as unsure (its line for each row is in `/home/user/fortress/tmp/overnight/find/*.tsv`), or come from a sample in which an Opus worker found several. You write the lines of each split. A Sonnet reader then decides which half each reference to the row means, and the split command applies both. A Sonnet applier runs the command without judging, so your lines must be complete and pass the row template.

The worked example is the split of R-307 on 2026-11-30, by hand: R-1173 took the code generator's defect, the opened size name that it writes into a template, with its three cases, and R-307 kept the checker's refusal to infer a `bool` parameter (`git show b4ebc0adf`; `explorations/coordinator/tools/facts-extract.sh 'ledger:307'` and `'ledger:1173'`).

## For each row

1. Read the row (`python3 explorations/coordinator/tools/ledger.py show N`), its earlier lines (under "### Row N" in `explorations/fortress-gap-ledger-history.md`), the row template (`facts-extract.sh 'doc:explorations/fortress-gap-ledger.md#The row template'`), and what the row cites, where the split needs it.
2. Decide whether it holds several defects: things that separate changes to the tree would repair, so that a fix of one leaves the other open. Several symptoms of one cause are one defect, and so is one behaviour that fails on both paths. If it holds one, write `REJECTED` in its folder, with the reason in one line, and go to the next row. For a row of status `POSITIVE-VERIFIED`, read findings in place of defects.
3. Split the text as it stands: each defect, with its own conditions, cases, evidence, reproducer and notes, to its own row. Add no claim and drop none; measure and run nothing. A sentence that serves two defects goes to each, shortened to what each needs. Where the row's evidence covers only one half, give the other half the status and the reproducer that its own evidence carries, and say so.
4. The row keeps its number for the defect that its reproducer reproduces; if none or both, for the defect that its claim names first. Each other defect becomes a new row, in the same section unless its area belongs to another. The split command puts every new part of one split in one section: if a part belongs to another, give the title in `section.txt`.
5. Write the split's files in `/home/user/fortress/tmp/overnight/splits/N/`, each a single row line of eight cells: `kept.row`, the line that row N keeps (its `#` cell `N`), and `new-1.row`, `new-2.row`, ..., each new part's line (its `#` cell `?`). The split command numbers the new parts when it applies them, so no line names a new part's number: a part cites another by its label in `halves.md`, or not at all. Cite rows as `R-N`. Check the lines with the split command's dry run, which writes nothing: `cd /home/user/fortress && python3 explorations/coordinator/tools/ledger.py split N <folder>/kept.row <folder>/new-1.row ... --dry-run` (and `--section` with the title, if you wrote `section.txt`); it refuses a line that breaks the row template. Add `halves.md`: for each half, its label (`keep N` for the part that row N keeps, `NEW1` for `new-1.row`, `NEW2`, ...) and one sentence on the defect it holds, for the reader who repoints the references. Then write the marker file `WRITTEN`.

If a folder already holds `WRITTEN`, `REJECTED` or `APPLIED`, leave it.

## Output

Your output file: one line per row, `N: written into K rows`, or `N: rejected, <reason>`, or `N: not done, <reason>`; then a last line `DONE`.

## Your final message

Its first line: `DONE <chunk> written=<n> rejected=<n> not-done=<n>`. Then each rejected or not-done row, one line.

## Added at G3 (S20's check of the first seven, `84fd29ef5`), to step 2

A reading, lead or question that the row's notes keep as no row of its own (as "a reading, not a row", or "by reading, not run" beside a measured defect) is not a second defect: it stays in the notes of the part that it serves. Before you make a part of a behaviour, search FACTS for it: a behaviour that FACTS states as built is no defect.
