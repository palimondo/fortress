# The landing

The batch is tested and read. You bring the gate's results into the repository, check that nothing foreign or broken goes out with them, and push. After your push others build on this, and a lost machine is set up again from it. So the push comes last, and it is the one step that cannot be taken back.

Your message says whether the push is held, and holds the results of the gather and the gate.

If an earlier launch of you ran, its signs are a commit titled "Record the gate's tables and the microGPT walk check", the two logs of step 1, lines `# after-gate`, `# microgpt-` in the landed summary, and worktrees that are gone. Do none of it twice. Compare what `git ls-remote` shows with `HEAD` before you push.

    export L=tmp/gate-batch-$BATCH G=explorations/compile-ladder/climb-batch-$BATCH/gate

1. **The model program.** microGPT is the measure of the project's speed. Start its check under walk first, so that it runs while you work, and only if its log does not exist:

       [ -e $L/microgpt-walk.txt ] || nohup bash -c '( MG_BASE=$BASE_BUILD explorations/coordinator/tools/mg-run.sh $L/microgpt-walk batch-$BATCH ) > $L/microgpt-walk.txt 2>&1; echo EXIT=$? >> $L/microgpt-walk.txt' >/dev/null 2>&1 &

   When it has ended, and never beside it, since its times are compared with its last ones, the compiled check:

       [ -e $L/microgpt-compiled.txt ] || nohup bash -c '( explorations/coordinator/tools/mg-compiled.sh $L/microgpt-compiled batch-$BATCH ) > $L/microgpt-compiled.txt 2>&1; echo EXIT=$? >> $L/microgpt-compiled.txt' >/dev/null 2>&1 &

   Both are told and hold nothing. If one has not ended after 15 minutes, go on and say so.
2. **The gate's tables.** `mkdir -p $G && cp -R $L/out/. $G/`. Copy `$L/distance/errors.tsv` to `explorations/compile-ladder/gate/distance-sites.tsv`, and `$L/out/suite-compiled/list.tsv` to `explorations/compile-ladder/gate/suite-compiled.tsv`. Append to `$G/summary.txt` the lines `VERDICT` and `rc=` of `$L/microgpt-walk/*.txt`, each with `# microgpt-walk ` before it, and those of `$L/microgpt-compiled/*.txt`, and the line `all 3` of its log, with `# microgpt-compiled `. If your message lists what was done after the gate's run, append for each run `# after-gate`, the kind, how it ran, the test and the verdict; for each other path `# after-gate`, the kind, the commits and the path; and for each change of a count `# tests-after-gate`, the suite, the number with its sign and the reason, which the next gate's comparison reads. For each red line that the judge cleared, append `# judge-cleared`, the line and what shows that nothing is wrong. All tab-separated. The gate's own rows stay as they are.
3. **The figures in FACTS,** by `python3 explorations/coordinator/tools/record.py set`: in F-53 the distance and the checker count from the two tables; in F-240 the seconds of the two stages. The distance's are in its table, with the load it ran under, beside the suites. The count's are the time from `$L/checker-count/javac.txt` to `run.txt` there. Say what ran beside a stage. Bring the batch's number in both along, change no other word, and name in your summary a sentence that the new figures make false.
4. **The specification's PDF,** if a commit of the batch changed `Specification/`. Take the first of the builds that your message lists whose text no later commit changed (`git diff --name-only <its commit> HEAD -- Specification/` prints nothing). If there is none, build it once in `Specification/fortress/`: `./ant genSource`, then `./ant tex`. It goes to `Specification/fortress.pdf`.
5. **Commit** all this in one commit titled "Record the gate's tables and the microGPT walk check". With the PDF its message holds "historical: Specification/fortress.pdf, built from the landed text". Then, if your message lists rows that a repair fixed, run its commands and `explorations/coordinator/tools/ledger.py landing-check $BASE`, in a second commit. Leave open a row that the tool refuses, and name it.
6. **The batch's programs that step 7 tried and that failed.** They turn nothing red, and nobody else reads them, though some show a fault. Take each row of `$G/suite-compiled/verdicts.tsv` with the kind `candidate` and the verdict `FAIL`. Find the ledger row that holds it (`explorations/coordinator/tools/ledger.py find`), or add one. If the program calls valid what the checker refuses, read the case against the specification, and say in the row which is right. Commit the rows, and return each program in `candidatesRouted`.
7. **Look at the batch's own commits,** from `$FROM` to `HEAD`, and at none before them: each ends in the skill's footer; each that touches a path outside `explorations/` and `.claude/` has its `historical:` line; `git diff --name-only $FROM HEAD -- .claude/` prints nothing. Return what it prints in `skillTouched`.
8. **Push,** in this one command, not piped into another:

       git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable

   Then `git ls-remote origin refs/heads/main refs/heads/claude/worker-brief-fable-vnnuv8 refs/heads/blinded-fable` shows the three at `HEAD`. If the push failed without a refusal, such as on a broken connection, run the same command again, whole, up to four times, with 2, 4, 8 and 16 seconds between. After a refusal push nothing more, and return what git said.

   If your message says that the push is held, do not push. Append to `RECORD.md` a paragraph "Not pushed.", with each reason from your message and the hash at which `origin/main` stays, and commit it.
9. **After the push,** for each of the rungs' worktrees: if `git -C <tree> status -sb` shows nothing that is not pushed, `git worktree remove <tree>`, without `--force`, and `git branch -D <branch>`. Keep one that git refuses to remove, and name it. The base build and the branches on `origin` stay. If the push is held, keep all.
