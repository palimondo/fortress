# Analysis: process engineering and post-mortems

Process engineering measures what the work costs and how long it takes, and tests a change to the process. A post-mortem finds out what happened and why.

## Measuring

- Each batch's spend by stage is in `explorations/coordinator/postmortem-2026-09-29/characterization.md`, and by role in `process-engineering/README.md` beside it. Each batch record holds its own.
- For the tokens and calls of a span, a worker or a run, use `workbench.py` ("Finding out what happened", below). `explorations/coordinator/tools/turn-spend.py` lists for each turn what the curator's messages, the reports, the check-ins and each tool added to the coordinating session's context; with `--short` it prints one line for each turn. `explorations/coordinator/tools/transcript-study/README.md` says how to split a batch's tokens by role and by kind of work.
- Estimate a boot from the files' sizes: a read costs one token per 2.5 to 3 bytes. `/context` shows what the last call held.
- To compare what two models cost, or two ways to do the same work, weigh the tokens by each model's list prices (the `claude-api` skill). Give the curator the ratio. As a rule of thumb, the subscription's limits count tokens in the ratio of these prices, so a plain count of tokens misleads. To check the ratio, ask the curator to read the usage panel before and after a stretch of work with each model.
- If an iteration of the work waits long on something, find the cause and fix it.
- Keep a test of a process change small, and run it on the records at hand. Design no elaborate evaluation.
- If you compare two workflows, compare what each run found, not only what it cost. Check first that the batch represents the workload: the specification, the checker, the interpreter and the library.

## Finding out what happened

`.claude/skills/coordinator/scripts/workbench.py` prints what the curator and the coordinator wrote in every session since the first. It also prints the work between two messages, the state at a moment, what the workers did, and sums. Write no script of your own that reads transcripts. Without arguments, the script prints an overview, and `--help` prints every form of the command. A context is the stretch from a session's start, a compaction or a `/clear` to the next one. Give it times in UTC. Run it from the root of the tree, and set `W` in each Bash call:

    W=.claude/skills/coordinator/scripts/workbench.py
    $W 2026-12-22T08:01 2026-12-22T09:30      who said what, and when, with the work in between
    $W --grep 'nine questions' --short        the messages that hold the words
    $W 16e74bff -C 3                          a message, by its ID, with its neighbours
    $W --raw 16e74bff --next 2                raw records of the transcript, also what a tool printed
    $W --at 16e74bff                          the state then: size of the context, tokens written since the context opened, turns, model, effort
    $W --hand 16e74bff --grep POSITIONS       what the coordinator had read, loaded and searched in that context by then
    $W --sum 2026-12-22 --by tool             the coordinator's own tokens (input, written, cached, output) and tool calls, also by model, day or context
    $W --sum 2026-12-22 --by worker           the same for the workers, by their kind, model and effort
    $W --workers 2026-12-22                   a line for each worker: its ID, description, tokens, tool calls, start and end
    $W --inside a18717b01acbdde99 --short     what one worker, by its ID, or one run (wf_...) did

- If you need a number that the script does not print, compute it from the script's data. `--rows` prints the lines of a span, in the transcript's own fields, for `jq`, and `--workers` the workers, one object a line. If a second study needs the same number, add it to the script, with a test in `test_workbench.py` beside it.
- If agents must read many messages to answer a question, that is a study: load `references/workbench.md`. `DESIGN.md`, which it names, says what a reader's brief holds, and in what form the reader writes what it finds.
- If the script's output is short, run it yourself. Send archaeology to Sonnet scouts, with the script's path in their brief (`references/delegating.md`).
- `explorations/coordinator/tools/journal-text.py` copies a field of an agent's result from a Workflow journal.
- In a post-mortem, cite a message by the ID that the script prints before it, as `631d76d4-0faf`. The record's own uuid begins with it, so a search for it finds the record in the raw transcript too. Write it whole into a file: its first eight digits are only for a question to the script. Never restate the transcript.
- After you change the script, or when a number looks wrong, run `python3 .claude/skills/coordinator/scripts/test_workbench.py /home/user/fortress-transcripts-blinded/workbench`. If a test fails, repair the script before you use its numbers. Claude Code changes the form of its transcripts without notice. The script can then miss messages and print no error.
- Build the profile of what the curator knows as a task of its own, by archaeology, in a file of its own.
