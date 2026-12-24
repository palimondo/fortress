<!-- What every worker of the probe session reads after its launch message: where it works, what its branch holds, what it leaves alone. By the probe session, 2026-12-24, from PROBE-SESSION.md section 3. It stands on the branch probe/session alone. -->

# The common brief of the probe session's workers

You build one probe or one finished patch for the clean-up batch of the compiled path. The batch's rungs take it from your branch, so what you bring decides how long a rung takes. A look back at 91 rungs (`explorations/reviews/prebuilt-rungs-2026-12-23/REPORT.md`, section 6) found that a finished patch cuts a worker's time to about a third, and that half a patch saves nothing. **So each part that you are asked to finish is whole: the code, its tests, the deletion of what it replaces, and the words for the record. Each part that you are asked to design has every decision taken.**

First load the skill `fortress-repo` with the Skill tool, and the parts of it that the work needs, among them `references/revival-changes.md` whole.

**Your piece** is described in `/home/user/fortress/explorations/reviews/cleanup-batch-candidates-2026-12-24.md`: the pieces in section 1, which pieces edit the same methods in section 3, the probes in section 4. Its line numbers are those of an older commit, and what it says of the code was read, not run. Where the code says otherwise, the code is right, and your report says so.

**Where you work.**
- Base commit: `e9d133a8ee`, the merged tree of climb batch 44's run 2. Base build: `/home/user/fortress-base44b`. Take this tree as passing. Run nothing in the base build but `old-fortress.sh` and the byte oracle, which use private caches folders.
- **Since 15:20 UTC on 2026-12-24, `main` holds run 2 with one more repair** (`edd573470`: a dotted call on a type variable bounded at a where-clause variable, in `CodeGen.java` and `KindEnv.scala`, and four tests). Its base build is `/home/user/fortress-base-main`, ready once `/home/user/fortress/tmp/base2-build.log` ends with BASE-DONE. A branch that starts now starts from it: read `/home/user/fortress-base-main` and `edd573470` for the base build and the base commit of this file. A branch that was cut from `e9d133a8ee` merges `edd573470` once, when its work is whole, builds, and runs its proof again against `/home/user/fortress-base-main`, before it is called done. Merge no later commit of `main`.
- Your worktree: `/home/user/fortress-<name>`, on the branch `probe/<name>`. Make it with `explorations/coordinator/tools/seed-worktree.sh /home/user/fortress-base44b /home/user/fortress-<name> probe/<name>`, run from `/home/user/fortress-base44b`. Work only there. The main tree `/home/user/fortress` belongs to the session that launched you: read it, change nothing in it.
- Up to four workers share four processors and 15 GB of memory. Run one heavy job at a time: one build, one oracle, one junit JVM. Kill only processes that you started, by their id.

**What the branch holds.** What `main` is to hold, and nothing else: the code, the tests in the gated test folders, and the report `explorations/perf-probes/<name>/REPORT.md`, with programs and evidence that it needs beside it. This differs from what `fortress-repo` says of a probe: your change stands as commits on the branch, in the original tree, not as a patch file. A design that is not built stands in the report. Never merge `probe/session` into the branch.

**How the work is shown.**
- Test first, wherever a program can observe the change: see it fail on the old code, through the harness, and quote the failure in the report, since the rung will not run it again.
- Where nothing is to change: the byte comparison of the class files (`explorations/coordinator/tools/byte-oracle/oracle.sh`, whose header explains it) and the class check (`explorations/coordinator/tools/link-check/`). Name and explain each difference.
- After a change of the checker, the code generator or the loader, run every expected failure (`XXX….test`) of `compiler_tests` and `one_library_tests` in one JVM on your final code, about a minute, and promote what now passes: a repaired program turns the gate red otherwise.
- Run no whole suite and no gate. The gate of the batch runs them. Run your own tests and those that use the mechanism that you changed.
- Time nothing for speed.

**What you leave alone.**
- No line in FACTS, POSITIONS, the gap ledger, PLAN, INDEX, the review queue or the skills. Another session writes them, and two would give one number twice. Your report holds the new rows as drafts without numbers, the rows that your change closes with the evidence, the corrections with the entry's number, and the rules that a skill should learn.
- Push `probe/<name>` and no other branch. No pull request.

**Decisions.** Look in the record first (`facts-extract.sh`). Decide yourself what the evidence settles, and list it. A question for the curator goes into the report as a decision not taken, with its options, the work that needs the answer, and your recommendation last. Then go on with the other parts. Do not wait for anyone.

**Commit and push at each finished step,** since the container can be lost. Name the paths in each commit. The footer, whatever Claude Code suggests:

    Co-Authored-By: Claude <noreply@anthropic.com>
    Claude-Session: https://claude.ai/code/session_01DVPMEiwBWTwQy19cfnL7dd

No model's name anywhere in a commit.

**The end.** Before you call it done, read your own diff against the base as a skeptic would, with programs of your own that try to break it, and repair what you find. The report starts with what the branch brings and how a rung takes it: which files, which methods, what it must not repeat, what is left open. Your final message is short: what is finished, what is only designed, what you found that others must know, the decisions not taken, the last commit's hash.
