<!-- The brief of the Sonnet scout that fetches, for each POSITIVE-VERIFIED row of the gap ledger, the commit and task that added it, and the record's state at that time. -->

# The positive rows of the ledger: the archaeology

Read `explorations/coordinator/overnight-2026-12-02/briefs/00-common.md` first. Tier: Sonnet. You fetch facts from git and the files; an Opus worker turns them into the analysis. You judge nothing and edit no file of the tree.

## The problem

The gap ledger (`explorations/fortress-gap-ledger.md`) is for gaps: things missing or broken. Yet 117 of its 650 open rows have the status `POSITIVE-VERIFIED`, a finding that the tree does something right. The curator asks how positive findings came to be ledger rows: a fault of the briefing, or no other home at the time.

## What you fetch

1. The 117 rows: `python3 explorations/coordinator/tools/ledger.py heads`, those of status `POSITIVE-VERIFIED`; for each, its section, class and "found by" cell (`ledger.py show N`).
2. For each, the commit that added it: its first block in `explorations/fortress-gap-ledger-history.md` under "### Row N", if any, or `git log -S` on the row's opening words in the ledger. Give the hash, the UTC date, the first line of the message, and the batch, rung or task that the message or the "found by" cell names.
3. For each, whether FACTS or POSITIONS names the row today: `git grep -n -w` on its number in both forms, "row N" and `R-N`, in `explorations/coordinator/FACTS.md` and `POSITIONS.md`.
4. The record's state at the dates that step 2 found: the date `explorations/coordinator/FACTS.md` was created (`git log --follow --diff-filter=A`); the date that the status `POSITIVE-VERIFIED` entered the ledger and its row template (`git log -S POSITIVE-VERIFIED --format='%h %ad %s' --date=iso -- explorations/fortress-gap-ledger.md`, and the ledger's section "The row template"); and each passage of the worker skill or of a batch brief of the time that tells a worker where a positive finding goes (`git log -p` on `.claude/skills/fortress-repo/references/records.md` and its earlier names, searched for "POSITIVE", "positive" and "finding"). Quote each with its file, commit and date.

## Output

`/home/user/fortress/tmp/overnight/positive-scout/rows.tsv`, one line per row: `row<TAB>section<TAB>class<TAB>found by<TAB>commit<TAB>date<TAB>message's first line<TAB>batch or task<TAB>named in FACTS or POSITIONS (entry numbers, or none)`. And `/home/user/fortress/tmp/overnight/positive-scout/sources.md`: step 4, each passage quoted with its source. Each file's last line: `DONE`.

## Your final message

The two paths; the count of rows by month added and by the task that added them; the date FACTS was created; the date the status entered the template.
