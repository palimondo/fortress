<!-- The brief of the Sonnet scout that lists every mention of a gap-ledger row in the specification's sources with the commit that wrote it, and the skill text and briefs of the time that asked for such mentions. -->

# The specification's mentions of ledger rows: the archaeology

Read `explorations/coordinator/overnight-2026-12-02/briefs/00-common.md` first. Tier: Sonnet. You fetch facts from git and the files; an Opus worker turns them into the analysis. You judge nothing and edit no file of the tree.

## The problem

The specification's LaTeX sources (`Specification/`) mentioned gap-ledger rows in 223 places on 2026-11-30. The curator's ruling of 2026-12-01: the specification never points to the gap ledger; a ledger row may point to the specification as the ground of its defect, never the other way. He wants to know how the practice came about. Tonight's rewrite of row citations leaves the specification's mentions in their old form, "row N" and its lists and ranges.

## What you fetch

1. Every mention in `Specification/`: file, line, the text of the line, the row numbers it names, and the LaTeX construct it sits in (an Appendix I entry in `Specification/appendices/changes.tex`, a `\revision` box, a `\note{}` box, a comment, plain text). Use `git grep -n -E` with the forms "row N", "rows N and M", "rows N, M", "rows N to M"; a table row is not a mention.
2. For each mention, the commit that wrote it: `git log -S` on its words, or `git blame -w`, with the commit's hash, UTC date and first line of its message, and the batch, rung or task that the message or its folder names.
3. The earliest mentions: the first ten commits that wrote one, in date order.
4. What told the workers to write them: the history of `fortress-repo`'s specification part, `.claude/skills/fortress-repo/references/specification.md` (`git log -p --follow` on it, searched for "row" and "ledger"), of `Specification/appendices/changes.tex`'s own instructions, if any, and of the batch briefs that the first commits name (`explorations/coordinator/CLIMB-BATCH-*.md`, the batch scripts under `explorations/coordinator/`). Quote each passage that asks for, allows or shows a row citation in the specification, with its file, commit and date.

## Output

`/home/user/fortress/tmp/overnight/spec-scout/mentions.tsv`, one line per mention: `file<TAB>line<TAB>rows<TAB>construct<TAB>commit<TAB>date<TAB>message's first line<TAB>batch or task`. And `/home/user/fortress/tmp/overnight/spec-scout/sources.md`: items 3 and 4, each passage quoted with its source. Each file's last line: `DONE`.

## Your final message

The two paths; the count of mentions by construct and by month; the first commit that wrote one, with its date and message.
