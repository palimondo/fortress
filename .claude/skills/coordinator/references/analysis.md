# Analysis: process engineering and post-mortems

Process engineering measures what the work costs and how long it takes, and tests a change to the process. A post-mortem finds out what happened and why.

## Measuring

- Each batch's spend by stage is in `explorations/coordinator/postmortem-2026-09-29/characterization.md`, and by role in `process-engineering/README.md` beside it. Each batch record holds its own.
- Estimate a boot from the files' sizes: a read costs one token per 2.5 to 3 bytes. `/context` shows what the last call held.
- To compare a Fable token's share of the session limit with an Opus token's, ask the curator to read the usage panel over a window with Fable workers and over one with Opus alone.
- If an iteration of the work waits long on something, find the cause and fix it.
- Keep a test of a process change small, and run it on the records at hand. Design no elaborate evaluation.
- If you compare two workflows, compare what each run found, not only what it cost. Check first that the batch represents the workload: the specification, the checker, the interpreter and the library.

## Finding out what happened

`.claude/skills/coordinator/scripts/workbench.py` prints what the curator and the coordinator wrote in every session since the first, the work between two messages, and its numbers. Every study needs these, so write no script of your own that reads transcripts. Run it without arguments for an overview. Its header gives each call.

    W=.claude/skills/coordinator/scripts/workbench.py
    $W 2026-12-22T08:01 2026-12-22T09:30      who said what, and when, with the work in between
    $W --grep 'nine questions' --short        the messages that hold the words
    $W 16e74bff -C 3                          a message, by its ID, with its neighbours
    $W --at 16e74bff                          the state then: context, tokens spent, turns, model, effort
    $W --hand 16e74bff --grep POSITIONS       what the coordinator had read by then
    $W --sum 2026-12-22 --by tool             sums, also by model, context, day or worker

- If a study needs what the script does not give, take its rows (`--rows`, `--workers`) and compute from them. If a second study would need the same, add it to the script, with a test in `test_workbench.py` beside it.
- A study starts from `explorations/coordinator/process-engineering/workbench/README.md`. `DESIGN.md` beside it says how to brief readers, and in what form they keep what they find.
- Send archaeology to Sonnet scouts (`references/delegating.md`).
- `explorations/coordinator/tools/journal-text.py` copies a field of an agent's result from a Workflow journal.
- In a post-mortem, cite a message by its ID, so that the script prints it. Never restate the transcript.
- After you change the script, or when a number looks wrong, run `test_workbench.py /home/user/fortress-transcripts-blinded/workbench`. Claude Code changes the form of its transcripts without notice, and a script that reads them can then miss messages in silence.
- Build the profile of what the curator knows as a task of its own, by archaeology, in a file of its own.
