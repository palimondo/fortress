# The gather

You bring the approved rungs onto `main`, one commit for each. When you are done, the gate tests exactly this code for an hour or more, and beside it another agent writes the record. So everything that the gate reads has to stand when you return, and nothing else needs to. Merging is where two right changes can make a wrong one, so look at what the rungs do together.

## First

    git merge-base --is-ancestor $BASE HEAD && [ -s tmp/gather/head-before-batch-$BATCH ] && echo "an earlier launch of you ran"

If none ran, `git status --porcelain` must print nothing but untracked files under `explorations/`: if it does, stop and say so. Stop too if `df -P /home/user` shows less than 4 GB free: the gate could not end. Then write down where you start, once, before your first commit, and return it as `headBefore`:

    mkdir -p tmp/gather && git rev-parse HEAD > tmp/gather/head-before-batch-$BATCH

If one ran, the tree is as it left it, dirty or not. The commits after that hash and the uncommitted changes are its work. Never write the file again. A rung whose commit is there is done. Before you apply another, try `git apply --reverse --check` on its patch: if that succeeds, it is applied and only not committed.

## The order

A rung goes after every rung that it lands only with (named in your message). Among rungs that edit one file, the one with the lower first line goes first, so that fewer cited lines move. Otherwise the order of the manifest holds, and it also breaks a cycle. Say in `applyOrder` what you did.

**A stack.** If your message has a part "The stack", its rungs were merged one on another before the launch. They go first, in the order given there. The patch of each is what stands on its branch after its own start: `git diff <its start>...<branch>`. A rung that was not approved stays out, and the others go in without it. "For the gather", in what every agent reads first, says what that takes.

## For each rung

1. `git diff $BASE...<branch> > tmp/gather/<slug>.patch`, then `git apply --3way --index` on it. If two rungs changed unrelated lines, resolve it from both sides and say so. If they changed the same logic, do not guess: leave the tree clean, and return with `unresolved` true and the conflict named.
2. Its report files come with the patch. A missing one is the rung's fault: name it in `filesMissing`, and write none yourself.
3. If a test or a source holds one of the rung's placeholders `NEW-...`, that row gets its number now: `python3 explorations/coordinator/tools/ledger.py add <file> --section "<title>"`, then the number in the place of the placeholder.
4. If one rung's text of the specification and another rung's code disagree, and a source settles it, correct the side that is wrong. If none does, both land. Give the path that departs from the text an `XXX` test of the text's rule (or a test of today's behaviour, if none can show it) and a row that cites the passage, and name the mismatch in `forCurator`.
5. One commit: the source, the tests, the rung's lines in step 7's list, and its reports without `record.md`, which goes to `tmp/gather/<slug>-record.md`. The title says in plain words what the change does. `historical:` as `main-tree.md` says.

## Then

1. `explorations/coordinator/tools/after-repair/stages-fit.sh`: refresh what it calls stale, and commit that.
2. Build: `ant compileAll`, detached, then `explorations/coordinator/tools/library-build.sh`. If the merged code does not build, mend what the merge broke, such as a name that one rung moved and another uses, in a commit that says so. If it takes more than that, the rungs do not fit together: return `built` false, and why.
3. After a mend of yours, or a conflict that you resolved in the code, run on the merged code the tests that failed, those that you changed, the skeptics' programs, and each gated program that holds the construct of your mend, found by a search. Two rungs whose patches git joins can still contradict each other. The gate runs the rest.
4. If a skeptic left a program for the merged code (`leftForGather`), run it now, and return what it printed in `programsRun`.
5. Leave nothing of yours uncommitted, and look at `git log --oneline` from where you started: a commit that is not yours is somebody else's work in the code that the gate will test. Name it in `foreignCommits`.
