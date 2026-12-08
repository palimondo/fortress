<!-- The brief of probe A for climb batch 40, 2026-12-08, at the curator's ask: run microGPT through the compiled path on the one library past climb batch 39's walls, hacking past each wall in a scratch tree, to find and explain the walls behind them, so that the next planner can brief their fixes. -->

# Probe A: the walls behind climb batch 39

The curator, 22:32 UTC on 2026-12-08: "probes that do heavy work, like prototyping something that's on the path to [micro]GPT, so that we can brief the next batch about how to tear down another wall."

Load the `fortress-repo` skill with its parts `references/revival-changes.md` (whole), `references/build-and-caches.md`, `references/session.md`, `references/worktrees.md`, `references/compiler.md`, `references/library.md`, `references/records.md` and `references/committing.md`.

**The question.** Climb batch 39 (`explorations/coordinator/CLIMB-BATCH-39.md`, launching tonight) takes the compiled walls that the ladder met first (`explorations/compile-ladder/plan-39/probes/ladder.md`, section 3): R-1054, R-1234, R-1171, R-1169, R-643, R-1170, R-1173. What stands behind them, on the way to one training step of microGPT compiled on the one library?

**The method, a rehearsal.** In a worktree that `explorations/coordinator/tools/seed-worktree.sh` seeds from the base build `/home/user/fortress-base39` (code `690f0eaa69`), at `/home/user/fortress-rehearsal40`:
1. Pass each of climb batch 39's walls by the smallest local hack that its known cause allows. The batch's record gives each cause: its section 9, "The planner's probe", and each rung's section. A hack never lands; it only lets the run go on.
2. Compile and run, with `FORTRESS_LIBRARY=one` (`bin/fortress link`, then `run`), the Fable C5's running form (`explorations/run-c5/fable/src/` with its `lib/` and `check/`, as `explorations/run-c5/fable/walk.sh` lays them out) and C4's quick check (`explorations/run-c4/src/MicroGptFlatQuick.fss`). Take C5 first.
3. At each new wall: record the program, the stage, the message, the cause you find in the code (file and function), the ledger row if one holds it (`facts-extract.sh 'ledger-find:WORDS'`), and the shape of its fix. Then hack past it and go on.
4. Stop when one training step runs and matches walk's values, or after about three hours of work, whichever comes first.

Work in that worktree only; edit nothing in `/home/user/fortress` but your probe folder; never compile in `/home/user/fortress-base39`. Climb batch 39 may be running on this machine: run one build or compile at a time, and nothing that you would time.

**The report**, written with a Bash heredoc with a quoted delimiter, `explorations/compile-ladder/plan-40/probes/rehearsal/REPORT.md`, with each hack's diff beside it as a patch file, committed on `main` by named paths only and pushed with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable` as a Bash call of its own: the walls in the order met, each with its cause, its row or a draft row (file no row), and its fix's shape and size in rungs; how far the run got; what the next planner should take first. Final message: at most 8 lines.
