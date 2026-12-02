<!-- The brief of each Sonnet agent of the rewrite's review: for each replaced citation of its chunk, whether "row" there means a gap-ledger row. -->

# The rewrite's review: does this "row" mean a ledger row?

Read `explorations/coordinator/overnight-2026-12-02/briefs/00-common.md` first. Tier: Sonnet. You are one agent of a fan-out; your launch message names your chunk file and your output file.

## The problem

A script rewrote every citation of a gap-ledger row in the repository from the form "row N", or a list or range of rows, to the form `R-N`, one row each. The script matched words, so it also rewrote places where "row" means something else. Your chunk lists some of the replaced places, each with its id, file and line, the old and the new text, and its context. For each, you decide whether to keep the new text or put the old one back. A later step reverts every place that you mark `revert`.

## How to decide

The gap ledger, `explorations/fortress-gap-ledger.md`, is the project's list of known defects and findings, one numbered row each. Other files cite its rows by number.

- `keep`: the old text cites one or more rows of the gap ledger, and the new text cites the same rows, each as `R-N`, with the sentence still reading right.
- `revert`: "row" means anything else: a row of another list or ledger, such as `explorations/apl/gaps.md` ("apl gap row 29"); a row of a table, a matrix, an array or a grid; a row index in a program; a line of a file or of output; the form itself described or quoted as an example; text inside code or data that a program reads. In a source or test file (`.fss`, `.fsi`, `.java`, `.scala`, `.py`, `.js`, `.sh`, `.rats`, `.test`, `.tex`), anything outside a comment or a docstring is a `revert`.
- `revert` too when the new text cites the right rows but breaks the sentence, for example a range rewritten wrongly. Say what broke.
- `unsure`: the context allows both readings. Say which two.

Signs of a ledger row: the word ledger, a row's status (`NEGATIVE-VERIFIED`, `FIXED`, and so on), a defect or a finding described, entries such as `F-87` nearby, a record file. Signs of another sense: a table, a matrix, columns, cells of a table, the first or last row, numbers that count lines.

Read only your chunk. If the context is too short to decide, open the file at its line, a few lines around it, and no more.

## Output

Your output file, one line per place, in the chunk's order, tab-separated:

    ID<TAB>keep|revert|unsure<TAB>REASON

REASON: empty for keep; 12 words or fewer for revert and unsure. Then a last line `DONE`. Change no other file.

## Your final message

Its first line: `DONE <chunk> keep=<n> revert=<n> unsure=<n>`.
