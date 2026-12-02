<!-- The brief of the Opus worker that applies the review's reverts to the row-citation rewrite on its branch, settles the unsure places and the sample, runs the stated checks and writes the review's record. -->

# The rewrite's reverts, applied and checked

Read `explorations/coordinator/overnight-2026-12-02/briefs/00-common.md` first. Tier: Opus, effort medium. You commit on the local branch `row-citations-2`, in the worktree `/home/user/fortress-row-citations-2`, and push nothing. `main` is frozen.

## The problem

The rewrite of every gap-ledger row citation to the form `R-N` is applied on the branch `row-citations-2`. A preparing worker listed every replaced citation, sorted out the part that a reviewer reads (with a random sample of 400 of the rest, to measure what the sort misses) and wrote a revert script: its final message, which follows your launch message, names the scripts and the folders. Sonnet reviewers marked each place they read `keep`, `revert` or `unsure`, in `/home/user/fortress/tmp/overnight/review/verdicts/`, by the brief `explorations/coordinator/overnight-2026-12-02/briefs/15-rewrite-review.md`. Read the tools worker's report too: `explorations/coordinator/process-engineering/row-citations/REPORT.md`.

## What you do

1. Check that every chunk has a verdict file that ends with `DONE`. If one is missing, stop and name it.
2. Decide each `unsure` place yourself, from its context and the file.
3. The sample: count the places of the sample marked `revert`. If any, add the signs that they show to the sort, sort again, and read the places that it newly sends yourself if they are 300 or fewer. If more, stop: name the new chunk files, for one more run of the review.
4. Apply every `revert` with the revert script, and commit on the branch.
5. Run the checks below on the branch against its base, and compare each with the same check on the base. A check that fails because of the rewrite is fixed on the branch, with the tool that owns the file (the worktree's own copy of `ledger.py` or `record.py`), and committed; say what you fixed. A failure that the base already has is no blocker.
6. Write the review's record (below), and commit it on the branch.

## The checks

- a. `python3 explorations/coordinator/tools/ledger.py check`, and `ledger.py landing-check <base>`.
- b. `python3 explorations/coordinator/tools/record.py check --base <base>`. Besides its failures, compare its count of `from` reports with the base's: a heading that the rewrite changed breaks each pointer that quotes the heading's words (on a trial, the count rose from 34 to 68). For each new report, revert the rewrite in the heading that it quotes, and list it.
- c. The tools' own tests: `python3 -m unittest` on every `test_*.py` under `explorations/coordinator/tools/`.
- d. `python3 explorations/coordinator/tools/skills-lint.py` on each changed file under `.claude/skills/`.
- e. `explorations/coordinator/check-index.sh | head -30`.
- f. The tools worker's own check of the rewrite, if its report gives one.
- g. `git diff --stat <base>..row-citations-2` touches no file under `Specification/` and no `*-history.md`.
- h. Every changed line in a code file (`.fss`, `.fsi`, `.java`, `.scala`, `.py`, `.js`, `.sh`, `.rats`, `.test`) lies in a comment: list them with a script and read each. Data and text files (`.txt`, `.csv`, `.tsv`, `.json`, `.apply`, `.rewrite`, `.html`, `.patch`) were judged by the review.
- i. `explorations/coordinator/tools/facts-extract.sh 'R-307+'` prints R-307 and the entries that cite it.
- j. Each tool under `explorations/coordinator/tools/` whose code reads row citations: does it read the `R-N` form now? List those that read only the old form; tonight's drafts of the workflow corrections take up `record-landing/evidence.py` if it is one. A tool that reads only the old form blocks the landing only if check a or i needs it.

No suite run is due: the rewrite changes only comments in test files (check h), and `fortress-repo`'s `references/tests-running.md`, "When to run a whole suite", asks for none after such a change. If check h finds code changed, revert it.

## The review's record

`explorations/coordinator/process-engineering/row-citations/review/REVIEW.md`, with an INDEX line, committed on the branch: the counts (places listed, read, kept, reverted, unsure and how you settled them, the sample and what it found); the sort's signs; the reverts by kind, with three examples each; each check with its command and its verdict lines; the tools that read only the old form. In `evidence/` beside it: the verdict files and the scripts.

## Your final message

The branch's head; the counts; each check's verdict in one line; blockers, if any.
