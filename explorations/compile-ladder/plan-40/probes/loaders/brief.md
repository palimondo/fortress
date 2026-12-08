<!-- The brief of probe B for climb batch 40, 2026-12-08, at the curator's ask: prototype the fix of R-1172, the checker's refusal of `File` against `FileSupport`, which stops microGPT's loaders on the compiled path, so that the next planner can brief it. -->

# Probe B: microGPT's loaders under the checker (R-1172)

The curator, 22:4x UTC on 2026-12-08: "probes that do heavy work, like prototyping something that's on the path to [micro]GPT, so that we can brief the next batch about how to tear down another wall."

Load the `fortress-repo` skill with its parts `references/revival-changes.md` (whole), `references/build-and-caches.md`, `references/session.md`, `references/worktrees.md`, `references/compiler.md`, `references/library.md`, `references/tests-writing.md`, `references/records.md` and `references/committing.md`.

**The wall.** R-1172 (`facts-extract.sh 'R-1172+'`): under the compiled checker, `File` against `FileSupport` stops the model's loaders, model lines 43 and 83 and all of `FlatData` (`explorations/compile-ladder/plan-39/probes/ladder.md`, section 3, wall 10). F-290 counts the library components' errors outside the distance: `File` 1, `FileSupport` 24. Climb batch 39 leaves R-1172 out.

**The task.** In a worktree that `explorations/coordinator/tools/seed-worktree.sh` seeds from the base build `/home/user/fortress-base39` (code `690f0eaa69`), at `/home/user/fortress-loaders40`:
1. Reproduce the wall with the ladder's program for it (rung 51) and with `FORTRESS_LIBRARY=one bin/fortress typecheck` on `Library/File.fss` and `Library/FileSupport.fss`.
2. Find each error's cause, and sort the errors by cause.
3. Prototype the fix, test first, as a rung would: the failing test, then the fix, then the test passing; the library's own way first (`library.md`). Measure the checker count and the distance stage on the prototype against the base, as `compiler.md` says a rung does.
4. Say what the fix needs that no decision on record settles, if anything.

Work in that worktree only; edit nothing in `/home/user/fortress` but your probe folder; never compile in `/home/user/fortress-base39`. Climb batch 39 may be running on this machine: run one build or stage at a time.

**The report**, written with a Bash heredoc with a quoted delimiter, `explorations/compile-ladder/plan-40/probes/loaders/REPORT.md`, with the prototype as a patch file beside it, committed on `main` by named paths only and pushed with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable` as a Bash call of its own: the causes, the fix and its test, the count and the distance before and after, the rows it closes or files as drafts (file no row), and its size in rungs. Final message: at most 8 lines.
