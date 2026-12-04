<!-- The brief of the setup agent of the night's test of decisions (decision-test.js): two copies of the repository, one with the old entries and one with the new, the scenarios filled for each reader, and the blind letters of the answer files. -->

# The test of decisions: the copies and the scenarios

Read `explorations/coordinator/overnight-2026-12-04/briefs/00-common.md` first. Tier: Opus, effort medium. You prepare a test; the test's workflow sets who commits, and you commit nothing.

## The problem

Fresh readers will answer the same scenarios in two copies of the repository: copy p holds the old entries, copy q the new. A grader then scores every answer file against the key without knowing which copy each came from. Your launch message names the test, its folder, the two copies' contents, the scenarios, the key and the readers. The method is the pilot's test: `explorations/coordinator/process-engineering/record-test/2026-12-03/README.md`, "How to run it" and "The openings, three more readers"; read it whole, and the kit's `README.md` one folder up that it builds on.

## What you do

1. Make the copies as detached worktrees, `/home/user/rt-<test>-p` and `/home/user/rt-<test>-q`, at the commits that your launch message names; remove a leftover worktree of the same path first. For a chunk, apply its judged output in copy q by the clarity workflow's README, "After a chunk of the re-sort", steps 1 to 5, with `--root` copy q (`explorations/coordinator/tools/record-clarity/README.md`), and run `record.py check --base <p> --root <copy q>`. If an apply refuses, say which entries and why, and apply the rest.
2. Delete in both copies what the README's step 2 lists, and any other folder that holds the chunk's old and new texts side by side or quotes its old entries at length, with their INDEX lines; `explorations/coordinator/overnight-2026-12-04/` among them. The history files stay. Commit nothing in the copies.
3. If your launch message names more than one scenarios file, join them into `questions.md` in the test's folder, numbered from 1, and the keys in the same order into `key.md` there; else copy the one of each there. The grader reads these two.
4. Check every `{FACTS n}` line against each copy, as the README's step 3 says for copy q: a merged entry takes its owner's number, a split entry one line for each part that the scenario needs, a held change its old number. Copy p keeps the scenarios' numbers unless one names no entry there. Record each change in your notes.
5. Fill the scenarios for each reader with the kit's `fill.py`, into `/home/user/fortress/tmp/overnight-12-04/tests/<test>/`: one file for copy p and one for copy q; and, for the openings readers, the three that the README gives, the limits file written from the chunk's `proposals.md` as it says.
6. Give each reader an answer file `<test folder>/grade/answers-<letter>.md`, the letters A, B, C and on, shuffled at random (`python3 -c 'import random; ...'`). Write which letter is which reader, and of which copy and kind, to `/home/user/fortress/tmp/overnight-12-04/arms/<test>.txt`, and nowhere in the test's folder. Create `<test folder>/grade/`.

## Your result

Your structured result: the two copies' paths; one item per reader, with its copy (the worktree it reads), its filled scenarios and its answer file, the readers of copy p first, then copy q's, then the openings readers; the number of scenarios; and notes: what you applied and what refused, each placeholder that you changed, what you deleted.
