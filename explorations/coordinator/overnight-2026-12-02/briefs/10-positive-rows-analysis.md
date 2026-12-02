<!-- The brief of the Opus worker that analyses how the ledger's 117 POSITIVE-VERIFIED rows came into it, whether a process gap still sends positive findings there, and which of them belong in FACTS. -->

# The positive rows of the ledger: the analysis

Read `explorations/coordinator/overnight-2026-12-02/briefs/00-common.md` first. Tier: Opus, effort high. You write an analysis; you change no row, entry or rule.

## The problem

The gap ledger holds 117 open rows of status `POSITIVE-VERIFIED`: findings that the tree does something right, among 650 open rows. The curator's questions (held list, 2026-12-01, the 05:0x item):

- How do positive findings come to be ledger rows? A fault of the briefing, or no home at the time?
- Do some belong in FACTS, the file of what is established about the tree?
- Is there a gap in the process that still sends workers' positive findings to the ledger?
- Closing them would balance the rows that tonight's splits add: "which seems like fine with me".

A Sonnet scout fetched the evidence: `/home/user/fortress/tmp/overnight/positive-scout/rows.tsv` (each row, the commit and task that added it, and whether FACTS or POSITIONS names it) and `sources.md` (when FACTS and the status began, and the passages that told workers where a positive finding goes). Take its facts as found; check a fact at its source only where your conclusion rests on it alone.

## What you do

- Answer the first and third questions from the evidence, and today's rules: `fortress-repo`'s `references/records.md` (what a finding, a fact and a row are), the ledger's row template (`explorations/coordinator/tools/facts-extract.sh 'doc:explorations/fortress-gap-ledger.md#The row template'`), and the ledger pass's dispositions (`explorations/coordinator/tools/ledger-pass/README.md`).
- For each of the 117 rows, one disposition, with its reason in a line: a fact for FACTS (what it would state, and the test or command that shows it, from the row); covered already by a FACTS entry (which); stale or no longer true, to retire; or stays in the ledger (why). Read each row with `ledger.py show N`. Measure nothing: where a row's claim needs a run to confirm, say so.
- Name what a move to FACTS would cost: the entries it adds, and the references to each row that would need repointing (the tools worker's query that lists who cites a row, from `explorations/coordinator/process-engineering/row-citations/REPORT.md`).

## Output

`explorations/coordinator/process-engineering/positive-rows-2026-12-02.md`, with an INDEX line: the answers to his four questions; the counts by disposition; the process gap, if any, with the passage that causes it and the smallest change of its words; your decisions; the questions for the curator, in the form of `fortress-repo`'s `references/records.md`. The table of 117 dispositions in `evidence/positive-rows.tsv`, under `explorations/coordinator/process-engineering/positive-rows-2026-12-02/`, with the scout's two files copied beside it. Commit them with the INDEX line, and push.

## Your final message

The report's path and commit; the answers in one line each; the counts by disposition; the questions for the curator, one line each.
