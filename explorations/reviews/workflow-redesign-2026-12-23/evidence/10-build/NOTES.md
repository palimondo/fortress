<!-- What the worker of 2026-12-23 built on the decisions of ../../REPORT.md, section 8, on the branch wip/workflow-2026-12-23: each step with its check, the list of the old sentences and where each went, the sizes, and the trials that need the Workflow tool. -->

# The workflow rebuilt: working notes

## 1. The texts moved, word for word

`make-templates.js` ran the script's text-making functions with names in the place of the values, once for each case, and merged the cases line by line into `explorations/coordinator/batch-roles/*.md`; it checks that each case gives its text back. The script now names the files and gives the values. `same-prompts.js OLD NEW` runs both scripts through all scenarios and compares each brief, as the agent has it, to the letter: 1011 briefs, none differs (old: the script of `f39d660f13`).

Two texts stayed in the script, since the next steps take them out: the gate's run of single stages after a repair, and the repair that is sent back for its two stages.

The scenarios run on a manifest of their own now (`tools/workflow-fixture.js`), and once on the script's own. Before, a batch of one rung, as climb batch 43b, could not be checked: ten scenarios failed for want of a second rung.
