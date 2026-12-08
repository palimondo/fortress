<!-- The brief of the worker that puts the Fable C5's quick check into the microGPT walk check beside C4's and the APL program's, 2026-12-08, saved so that a session after a clear can relaunch it; the curator's correction of 22:2x UTC folded in. -->

# The Fable C5 in the microGPT walk check

The curator, 22:1x UTC on 2026-12-08: "The fable form of C5 into our tests. Like we have the [C4] and the APL form." At 22:2x UTC: "When I tell you to add C5 the same way we have C4 and the APL version of C4 to the landing, like all the same things should apply."

1. Make the Fable C5's quick check (`explorations/run-c5/fable/check/`) run in place from its own folder, as C4's `MicroGptFlatQuick.fss` does, with no scratch layout: the same 14 checks against C4's values and the goldens, importing C4's components as they stand in `explorations/run-c4/src/`.
2. Add it to `explorations/coordinator/tools/mg-run.sh` as a third program, run at once with the other two, treated as they are in every way: its verdict counts in the script's exit.
3. Name all three programs wherever the microGPT check's programs are named: `mg-run.sh`'s header, `explorations/coordinator/climb-batch-workflow.md`, `climb-batch-workflow.js`. A skill file is not edited by this worker: list each sentence and its new words for the skill writer (`fortress-repo`'s `references/interpreter.md`, "The model program", and its `SKILL.md` glossary's "model program" if they list two).
4. Measure the three at once on `/home/user/fortress-base39` (code `690f0eaa69`; nobody compiles there; private caches, as `mg-run.sh` does), with nothing else running: each one's wall time and the whole, with the machine named. P-30 asks for under a minute.
5. `node explorations/coordinator/tools/workflow-scenarios.js` ends "problems: 0"; `node explorations/compile-ladder/plan-39/manifest/check39.js --run 1` ends "problems: 0".

Commit by named paths, push with the atomic three-ref command as its own Bash call. The report, written with a Bash heredoc with a quoted delimiter: `explorations/run-c5/fable/check-in-place-2026-12-08.md`. Final message: at most 6 lines.
