<!-- The brief of the Opus worker that checks, once, the first seven splits of gap-ledger rows that hold several defects, repairs what fails, and proposes changes to the split and repoint briefs before the rest run without that check. -->

# The first seven splits, checked once

Read `explorations/coordinator/overnight-2026-12-02/briefs/00-common.md` first. Tier: Opus, effort high. You check; you repair a split that fails, and commit and push the repair.

## The problem

The curator's rule: one defect per gap-ledger row, and a split repoints every reference to the row. Tonight the open rows that hold several defects are split by a chain of workers: a Sonnet reader marked the rows (brief `briefs/01-find-several-defects.md` of this folder), an Opus writer wrote each split's lines (`briefs/14-split-texts.md`), a Sonnet reader decided which half each reference means (`briefs/18-repoint.md`), and a Sonnet applier ran the split command (`briefs/19-split-apply.md`). The first seven splits are the rows that a sample of 2026-11-30 found: R-30, R-343, R-675, R-854 and R-1036 with two defects, R-202 and R-529 with three. They are applied on `main`; their files are in `/home/user/fortress/tmp/overnight/splits/N/`, and the applier's list is `explorations/coordinator/row-splits-2026-12-02/evidence/applied-first7.md`. The curator's word: an Opus worker checks these seven once, and if they hold, the rest run without that check. You are that check.

## What you check, per split

- Each new row holds one defect, and together they hold every claim, case, piece of evidence and note of the old line (under "### Row N" in `explorations/fortress-gap-ledger-history.md`), none doubled, none lost; each passes the row template.
- The number stayed with the defect that the old reproducer reproduces, or that the claim named first.
- Each reference was repointed to the half that it means: read each one in its sentence. None was missed: the tools worker's query of who cites each number (its report, `explorations/coordinator/process-engineering/row-citations/REPORT.md`) lists nothing that means another half.
- A repoint changed the citation only, and a FACTS entry was changed only through `record.py`, with its history.

Read the find's results too: `python3 explorations/coordinator/overnight-2026-12-02/make-args.py find` prints its counts, and its "sample" line gives how the Sonnet reader did on the sample of 50 rows.

A row of the seven that its writer rejected, as holding one defect after all, has `REJECTED` in its folder: judge the rejection as you judge a split. A row that the applier's script refused (`REFUSED` in its folder, with the reason) fails: repair it by finishing its split, and say whether the refusal came from a brief or from the script `split-row.py` beside the briefs.

## When a split fails

Repair it on `main` with the tools that own the files (`ledger.py`, the split command, `record.py`), commit and push. Then say which brief made the fault: the writer's, the repoint's, or the find's. Propose the smallest change of that brief's words that would have prevented it; the coordinator puts it into the brief before the rest run.

## The report

`explorations/coordinator/row-splits-2026-12-02/CHECK.md`, with an INDEX line: per split, holds or fails, with the evidence and the repair; the find's result on the sample; the proposed changes of the briefs, each with the failure that it answers. Commit and push.

## Your final message

First line `HOLD <n> of 7`, a correct rejection counting as holding. Then each failure and its repair, one line each; each proposed change of a brief, whole, with the brief's name; the find's sample line.
