# Analysis: process engineering and post-mortems

Process engineering measures what the work costs and how long it takes, and tests a change to the process. A post-mortem finds out what happened and why.

## Measuring

- Each batch's spend by stage is in `explorations/coordinator/postmortem-2026-09-29/characterization.md`, and by role in `process-engineering/README.md` beside it. Each batch record holds its own.
- For the tokens, calls and time of a span, a worker or a run, use `workbench.py` ("Finding out what happened", below). `explorations/coordinator/tools/turn-spend.py` lists what each turn added to the coordinating session's context, by source. `explorations/coordinator/tools/transcript-study/README.md` says how to split a batch's tokens by role and by kind of work.
- Estimate a boot from the files' sizes: a read costs one token per 2.5 to 3 bytes. `/context` shows what the last call held.
- To compare a Fable token's share of the session limit with an Opus token's, ask the curator to read the usage panel over a window with Fable workers and over one with Opus alone.
- If an iteration of the work waits long on something, find the cause and fix it.
- Keep a test of a process change small, and run it on the records at hand. Design no elaborate evaluation.
- If you compare two workflows, compare what each run found, not only what it cost. Check first that the batch represents the workload: the specification, the checker, the interpreter and the library.

## Finding out what happened

`.claude/skills/coordinator/scripts/workbench.py` prints what the curator and the coordinator wrote in every session since the first. It also prints the work between two messages, the state at a moment, and sums of tokens, calls and time. Write no script of your own that reads transcripts. Without arguments, the script prints an overview, and `--help` prints every call. Run it from the root of the tree, and set `W` in each Bash call:

    W=.claude/skills/coordinator/scripts/workbench.py
    $W 2026-12-22T08:01 2026-12-22T09:30      who said what, and when, with the work in between
    $W --grep 'nine questions' --short        the messages that hold the words
    $W 16e74bff -C 3                          a message, by its ID, with its neighbours
    $W --raw 16e74bff --next 2                raw records of the transcript, also what a tool printed
    $W --at 16e74bff                          the state then: size of the context, tokens written since it opened, turns, model, effort
    $W --hand 16e74bff --grep POSITIONS       what the coordinator had read by then
    $W --sum 2026-12-22 --by tool             sums, also by model, day, worker, or context: the stretch from one compaction or /clear to the next

- If you need a number that the script does not print, compute it from the script's data. `--rows` prints the messages and calls of a span as JSON, one object a line, and `--workers` does so for the agents. If a second study needs the same number, add it to the script, with a test in `test_workbench.py` beside it.
- Start a study from `explorations/coordinator/process-engineering/workbench/README.md`. Before you brief the agents that read the messages for it, read `DESIGN.md` beside it. It says what such a brief holds, and in what form the agents write what they find.
- Send archaeology to Sonnet scouts (`references/delegating.md`).
- `explorations/coordinator/tools/journal-text.py` copies a field of an agent's result from a Workflow journal.
- In a post-mortem, cite a message by the ID that the script prints before it. Never restate the transcript.
- After you change the script, or when a number looks wrong, run `python3 .claude/skills/coordinator/scripts/test_workbench.py /home/user/fortress-transcripts-blinded/workbench`. If a test fails, repair the script before you use its numbers. Claude Code changes the form of its transcripts without notice. The script can then miss messages and print no error.
- Build the profile of what the curator knows as a task of its own, by archaeology, in a file of its own.
