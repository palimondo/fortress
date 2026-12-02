<!-- The brief of the Opus worker that sorts the tests' mentions of gap-ledger rows by whether each test file runs in the gate's suites or is a probe outside them. -->

# The tests' mentions of ledger rows

Read `explorations/coordinator/overnight-2026-12-02/briefs/00-common.md` first. Tier: Opus, effort medium. You read and write a report; you edit no test.

## The problem

Test files under `ProjectFortress/` mentioned gap-ledger rows in 488 places on 2026-11-30. The curator thinks they are probably fine, as reproducers: a test that reproduces a row's defect names its row. He asks which tests the mentions are in: the gate's suites, which run before every landing, or probes and other programs that no suite runs.

## What you do

- List every mention with a script: file, line, the row's number and its status today (`python3 explorations/coordinator/tools/ledger.py heads`). Tonight the citation form moves from "row N" to `R-N`; read whichever form the tree holds when you run. A table or matrix row is not a mention.
- Place each file: in which suite or track the gate runs it, by `fortress-repo`'s `references/tests-running.md` and `references/gate.md`, or outside every suite, and then what it is (a probe, a demo, a helper, an expected failure marked `XXX`).
- For each mention, whether the row it names is the defect that the test reproduces, a neighbour, or a row that is closed. A test that names a closed row as the defect it reproduces is a finding: say whether it now passes for the fix or still expects the failure.

## Output

`explorations/coordinator/process-engineering/row-mentions-2026-12-02/tests.md`, with an INDEX line: the counts first (mentions, files, by suite or outside, by the row's status), then the answer to his question, then the findings. The full list in `evidence/tests-mentions.tsv` beside it. Commit both with the INDEX line, and push.

## Your final message

The report's path and commit; the counts; the answer in two lines; the findings, one line each.
