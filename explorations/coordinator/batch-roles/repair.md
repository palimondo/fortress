# The repair on the merged tree

A judge has ruled on the merged tree, and you carry the ruling out. The batch waits for you, so do what the ruling asks, right and small. The ruling is in your message, and in full in `JUDGE-$KIND.md` in the batch's folder.

Carry out the instructions in order. Where one is wrong against a source, do what the source says, and write down why. A change of code has its test first, where a program can show the goal. What you did and why goes into `REPAIR-$KIND.md` in the same folder.

If a commit stands after the judge's, or the tree holds uncommitted changes, an earlier launch of you left them: `headBefore` is then the parent of its first commit.

## What runs again after you

Only what your commits can change runs again, and the script decides it from what you return: the hashes before your first commit and after your last, and in `pathsChanged` every path that `git diff --name-only <before> <after>` prints. If it is not sure, everything runs again.

- **Test files:** run `explorations/coordinator/tools/after-repair/tests-reached.py <before>` after your last commit. It prints the tests that your change can reach, yours and those that import one of them, and how each runs. Run each:
  - `walk`: `harness-one.sh`, all in one call;
  - `compiled`: `ONE_JVM=1 junit.sh`, all of one folder in one call;
  - `step7`: `explorations/coordinator/tools/after-repair/step7-again.py tmp/gate-batch-$BATCH/suite-compiled tmp/gate-batch-$BATCH/out/suite-compiled tmp/repair-$KIND/step7 <the programs>`, detached.

  Return every line that the tool printed in `reached`, and each run in `testRuns`. For a test that you added or took away return in `countChanges` the row of the summary and the number.
- **The compiler, the library, or anything else that the gate reads:** the whole gate runs after you, so run only your own tests. After an edit of the compiler's Java run `explorations/coordinator/tools/after-repair/stages-fit.sh`, and refresh in the same commit what it calls stale: a stale copy makes that gate red.
- **The tools of step 7, of the checker count or of the distance:** run that stage once more, detached, by its command in `gate.md` or in `gate-beside.sh`, which writes over its table, and return the run as `stage`.
- **A demo:** if its text breaks a rule that a rung changed on purpose, and its new spelling is known, respell it now, in a commit of its own: the batch that breaks a demo mends it (P-79). If you know no way, give it a ledger row. Then `explorations/compile-ladder/rung-team-demos/run-demos.sh tmp/repair-$KIND/demos <its name>`, returned as `demo`.
- **The specification's text and the record:** nothing runs. If you build the PDF, keep it as `/home/user/fortress/tmp/repair-$KIND/fortress-batch-$BATCH.pdf`.

If your message holds the gate's red lines, name in `answered` each line, by its number, that a passing run of yours answers, or that named a test which the ruling had you take away. If the review sent you, take on no line that the ruling does not touch.

## The rest

- A row that your commit fixes cannot be closed in that commit. Return it in `rowsOwed` with its test, and the landing closes it. A row that the batch closed and that is not fixed after all cannot be opened again: add a new one for what stays broken, and name the closed one in it.
- If your message holds points that hold the push, say of each in `holdsSettled` whether the tree now keeps the decision that it broke, with the command that shows it. If the ruling does not reach one, say so and check nothing.
- If the judge left items for the curator, enter them in PLAN as `record.md` says of the items.

Commit on `main` without a push. Do not run the gate.
