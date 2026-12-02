<!-- The brief of the Opus worker that prepares the Sonnet review of the row-citation rewrite: the list of every replaced citation, the sort of which ones a reviewer reads, the chunks, the revert script, and the re-application of the rewrite on main's head under the freeze. -->

# The rewrite's review, prepared

Read `explorations/coordinator/overnight-2026-12-02/briefs/00-common.md` first. Tier: Opus, effort high. You write scripts and working files under `/home/user/fortress/tmp/overnight/review/`, and in part B a branch in a worktree. You land nothing.

## The problem

The curator approved a rewrite of every citation of a gap-ledger row in the tree, from the form "row N" (with its lists and ranges) to `R-N`, each row written out. A tools worker built the rewrite, `explorations/coordinator/tools/rewrite-row-citations.py`, and committed its dry run, not the rewrite itself (its brief said not to apply it): read its report first, `explorations/coordinator/process-engineering/row-citations/REPORT.md`, for the command, its scope (the specification, its HTML under `docs/specification/`, the history files and the transcripts are left as they are), and what it already does about other senses of "row". Its dry run's `aid.tsv`, beside the report, lists the places that the tool itself doubts.

The tool rewrites the tree that its own copy sits in (or `--root`): run `--write` only from a worktree's own copy, `/home/user/fortress-row-citations*/explorations/coordinator/tools/rewrite-row-citations.py`, never from `/home/user/fortress`'s copy without `--root`, which would rewrite the shared checkout. Two traits of its output, seen on a trial at `97c998ac4`: where a citation runs over a line break ("ledger row" at a line's end, "41" on the next), it joins the two lines, so 19 files lost a line and line numbers shift after such a place; and it takes rows of other lists, such as `explorations/apl/gaps.md` ("apl/gaps.md row 10"), as gap-ledger rows. It also writes a history block for each FACTS and POSITIONS entry that it changes. Then a Sonnet review reads the replaced citations and reverts each one where "row" does not mean a gap-ledger row: a table row, a matrix row, a row of a grid, a row index in a program, the form described rather than cited. The curator wants no review of his; the review lands it.

The tree held about 90,000 such citations on 2026-12-01, 11,000 of them outside Markdown, too many for a reader to take one by one at a reasonable cost. So the review reads a sorted part:

- every citation in a file that a program reads or runs, or that is code or data: source, tests, the library, scripts, LaTeX, JSON, CSV, TSV, plain-text logs, HTML, patches; in a source or test file only a comment or a docstring may keep the new form;
- every place in `aid.tsv`;
- every citation in a Markdown file or a record tool's input file (`.apply`, `.rewrite`, `.add`) whose context, about 200 characters each side, holds a sign of another sense of "row". You choose the signs: read a few hundred contexts, aim to catch every other sense, and keep the part small. A sign that also fits a ledger row (its "notes cell", for instance) is weak: say how you treat it;
- a random sample, with a fixed seed, of 400 of the rest, which measures how many other senses your sort misses.

Aim for under 8,000 citations to read. Say how many your sort sends, and why, if it is more.

## Part A: now, on a branch of your own

0. Make the branch that the scripts are tried on: `git -C /home/user/fortress worktree add -b row-citations /home/user/fortress-row-citations main`, run the worktree's copy of the rewrite with `--write` and its dry run's `--out` into `/home/user/fortress/tmp/overnight/review/trial/`, and commit the result there, on that local branch only.
1. A script that lists every replaced citation between a base and a branch: an id, the file, the line, the old text, the new text, and the context window from the old line. Line numbers shift where the rewrite joined lines: take each place from the diff's hunks, not by line number alone.
2. The sort above, as a script, with its signs in one list at its head.
3. Chunk files of about 400 citations each, in a form that a reader takes in one pass: per citation, its id, its file and line, old and new, and the window with the citation marked.
4. A revert script: from verdict files (one line per id: `keep`, `revert` or `unsure`), it restores the old text of each citation marked `revert` on the branch, by its file, line and place in the line, with the line break that the rewrite removed, and refuses a line that no longer matches. In FACTS and POSITIONS, a revert leaves the history block that the rewrite wrote; say whether your script removes it or `record.py check` accepts it.
5. Arguments files for the fan-out that reads the chunks, `explorations/coordinator/overnight-2026-12-02/fanout.js`: `{ name, brief, out, model: 'sonnet', ext: 'tsv', chunks: [{ name, items: [chunk file path] }] }`, with `brief` set to `/home/user/fortress/explorations/coordinator/overnight-2026-12-02/briefs/15-rewrite-review.md` and `out` to `/home/user/fortress/tmp/overnight/review/verdicts/`; at most 12 chunks per run, so that several runs go side by side.

Try each script on `row-citations` against its base, and the revert script on a throwaway copy with a made-up verdict file. Then end part A with your final message for part A (below). The coordinator resumes you for part B.

## Part B: when the coordinator's message says "G1" and a commit

By then the small fixes have landed on `main` at that commit. From your step 1, nothing else commits on `main` until the rewrite lands.

1. Create `/home/user/fortress/tmp/overnight/MAIN-FROZEN`, holding one line: the time.
2. Wait three minutes, in one wait under 240 seconds, so that a commit that a worker began before the file existed can end.
3. Check that `git -C /home/user/fortress status --porcelain -uno` prints nothing, and that `main` is at the commit given or after it. If the status lists files, a worker may still be ending a commit: check again every three minutes for 30 minutes, then stop and name the files. If `main` is behind the commit, stop and say why. Take `main`'s head as the base, and add it to the file's line.
4. Apply the rewrite on the base as the tools worker's report says: a new branch `row-citations-2` from the base, in a new worktree `/home/user/fortress-row-citations-2`, with that worktree's copy of the tool run again, so that the branch holds everything on `main`. Commit it there; its message says that it edits the original tree (comments of tests and other sources).
5. Run steps 1 to 3 and 5 of part A against that branch, with fresh verdict and chunk folders.

## Your final message

For part A: the scripts' paths; the counts (citations listed, read by the review by reason, auto-kept, the sample); the signs, in one line; anything in the tools worker's rewrite that the review cannot catch. For part B: the branch, its base and head, the worktree, the counts again, and the arguments files' paths, one per run.
