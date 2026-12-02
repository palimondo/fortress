<!-- The brief of the Sonnet worker that sweeps the files committed after the row-citation rewrite landed for ledger-row citations still in the old form, and rewrites those that cite a ledger row. -->

# The last sweep of the old citation form

Read `explorations/coordinator/overnight-2026-12-02/briefs/00-common.md` first. Tier: Sonnet. You judge each place by one rule and rewrite the citations that it covers; you write no prose.

## The problem

Tonight every citation of a gap-ledger row moved from the form "row N" to `R-N`, by a rewrite that landed at the commit that your launch message names, G2. Work committed after it was briefed to write the new form, but a worker can slip. Find the old form in what changed after G2, and bring each citation of a ledger row to the new form.

## What you do

1. The files: `git -C /home/user/fortress diff --name-only <G2> HEAD`, leaving out `Specification/`, `docs/specification/`, every `*-history.md` and every transcript, which keep the old form.
2. The places: the lines that those commits added, `git diff <G2> HEAD -U0 -- <files>`, holding the old form.
3. Judge each place by `explorations/coordinator/overnight-2026-12-02/briefs/15-rewrite-review.md`, "How to decide": `keep` there means that the place cites a ledger row and takes the new form here.
4. Rewrite those places one by one, in the form of the tools worker's report (`explorations/coordinator/process-engineering/row-citations/REPORT.md`): each row written out as `R-N`. Do not run the rewrite tool on a whole file: it would also rewrite the places that the review reverted before G2. In FACTS or POSITIONS, rewrite the entry with `record.py set`; in the ledger, the row with `ledger.py rewrite`; elsewhere, edit the line.
5. Check: `python3 explorations/coordinator/tools/ledger.py check`, `python3 explorations/coordinator/tools/record.py check --base <G2>`, and the same old-form search, which must find only the places that you judged not to cite a ledger row.
6. Commit the changed paths in one commit, and push `main`.

If step 2 finds nothing, change nothing.

## Your final message

First line `SWEPT <n> places in <m> files` or `NOTHING`, then the commit, then each place judged not a ledger row, one line each.
