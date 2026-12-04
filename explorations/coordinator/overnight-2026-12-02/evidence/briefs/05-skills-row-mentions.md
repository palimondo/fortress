<!-- The brief of the Opus worker that inventories the skills' mentions of gap-ledger rows and judges, passage by passage, whether each teaches a workaround or sends a worker to the row. -->

# The skills' mentions of ledger rows

Read `explorations/coordinator/overnight-2026-12-02/briefs/00-common.md` first. Tier: Opus, effort high. You read and write a report; you edit no skill.

## The problem

The project's skills (`.claude/skills/fortress-repo/`, `coordinator/`, `cloud-container/`) mentioned gap-ledger rows in 657 places on 2026-11-30. The consolidation of the record began when the `fortress-repo` skill was found teaching workers to live with defects; the curator's decision P-180 says a defect is fixed, not taught as a workaround, and the skill drops each passage that taught one. He now asks of the skills' row mentions:

- an inventory of the unique rows that the skills cite, against the open rows;
- for each passage, whether it teaches a workaround (how to work with or around the defect) or sends a worker to the row (to look it up, fix it or cite it);
- in his words, whether this is "the same symptom in a different form" as the workaround passages that started the consolidation.

Read P-180 with `explorations/coordinator/tools/facts-extract.sh 'P-180'`. The skills' `references/sources.md` files are read only by maintainers, to re-check the skills when the tree changes; count and judge their mentions apart from the parts that workers read.

## What you do

- List every mention with a script: file, line, the row's number, its status today (`python3 explorations/coordinator/tools/ledger.py heads`). Tonight the citation form moves from "row N" to `R-N`; read whichever form the tree holds when you run, both if both. A row-like number that is a table or matrix row is not a mention.
- Judge each passage that mentions an open row, and say what else a passage can be if neither kind fits. A passage that mentions a closed row is a finding of its own: say what it still tells a worker.
- Known already: four `fortress-repo` passages cite R-307 for the leaked opened size, which moved to R-1173 when R-307 was split on 2026-11-30: `references/revival-changes.md:85`, `references/compiler.md:184`, `references/sources.md:988` and `:995` (the held list, 2026-11-30, 20:3x). Take them in; the skill writer corrects them tonight.

## Output

`explorations/coordinator/process-engineering/row-mentions-2026-12-02/skills.md`, with an INDEX line: the counts first (mentions, unique rows, open and closed, by skill and by part, the passages by kind), then the answer to his question with the evidence that carries it, then the passages that teach a workaround, each with its row and what a fix of the row would remove. Put the full list of mentions, with each judgement, in `evidence/skills-mentions.tsv` beside it. Commit both with the INDEX line, and push.

## Your final message

The report's path and commit; the counts; the answer to his question in three lines; the questions for the curator, in the form of `fortress-repo`'s `references/records.md`.
