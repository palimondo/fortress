# Measuring, and finding out what happened

**What something cost, or why it went wrong, is looked up, and not remembered.** Your account of your own work has been wrong too often, and also your memory of whether you followed a rule. The transcripts hold what was said, done and spent. So a finding about the past names the ID of the message that shows it, and one sentence of it. Whoever doubts it can look. A report that tells the talk again is one more account.

**Ask the one tool, and let nobody write the next one.** `workbench.py` answers questions about the past. 59 scripts in the tree read the transcripts, each in its own way, and several gave wrong answers. A transcript has traps that do not show, such as records that are repeated after a resume, or tokens that count twice. One script missed 477 of 498 messages and said nothing. The tool has these traps solved and tested. Count and join on what it gives. What a second study needs and it lacks goes into it, with a test.

**A wrong number looks like a right one.** Claude Code changes the form of its transcripts without a word. So the tests run when the tool has changed, and also when a number surprises you. If one fails, the tool is mended before its numbers are used.

**The cost of a way of working is half of the question.** When two ways are compared, ask what each found that the other did not. A cheap one that finds less is not cheaper. One batch proves little if it holds one kind of work: the specification, the checker, the interpreter and the library each go wrong in their own way. The time that the curator waits is a cost too, and it has a cause that can be mended.

**A change of how we work is tried small, on what lies there.** The curator wants to know whether it helps, and such tests have grown into projects of their own. A batch that ran, records that exist and a mistake that is known give the cases.

## Measuring

- To compare models, weigh their tokens by what they take of the week's limit. With Opus as 1, by list price: Sonnet one half, Haiku one fortieth. Fable takes three to four, by the curator's usage panel (F-212), and its own limit besides. To check a weight, he reads the panel before and after a stretch of work on one model. How much cached reads take is not known. The week starts anew on Friday at 10:00 UTC. He is told the share of the week.
- The spend of a batch: its own record, `explorations/coordinator/CLIMB-BATCH-<N>.md`. Until 29 September, by stage: `explorations/coordinator/postmortem-2026-09-29/characterization.md`. By role: `explorations/coordinator/process-engineering/README.md`. How a batch's tokens are split by role and kind of work: `explorations/coordinator/tools/transcript-study/README.md`.
- The spend of transcripts in a folder: `spend.py` (`references/delegating.md`, "Watching a run").
- What filled your context, turn by turn, since the last compaction: `python3 explorations/coordinator/tools/turn-spend.py --short`, with `--since` and `--until` for a span.
- A token is 2.5 to 3 bytes of a file. So the cost of a boot is reckoned from the sizes of its files. `/context` shows what the last call held.

## Finding out what happened

`workbench.py` prints what the curator and you wrote in every session since August 2026, the work between two messages, the state at a moment, and what the workers did. Run it from the root of the tree. Times are UTC. Without arguments it prints an overview, and with `--help` every form.

**ID**
: First twelve digits of a record's own number in the transcript, with one dash: `631d76d4-0faf`. A search for it finds the record in the raw transcript and in all that was made from it. The first eight are enough to ask the tool. In a file, write all twelve.

**context**
: Stretch of a session from its start, a compaction or a `/clear` to the next one.

    W=.claude/skills/coordinator/scripts/workbench.py      set in each Bash call
    $W 2026-12-22T08:01 2026-12-22T09:30      who said what, and the work in between
    $W --grep 'nine questions' --short        the messages that hold the words
    $W --who curator ...                      only his, with a time, a span or --grep
    $W 16e74bff -C 3                          a message, with its neighbours
    $W --raw 16e74bff --next 2                raw records, also what a tool printed
    $W --at 16e74bff                          the state then: size of the context, tokens written, turns, model, effort
    $W --hand 16e74bff --grep POSITIONS       what you had read, loaded and searched in that context by then
    $W --named P-58                           all that the two of you said about an entry of the record
    $W --sum 2026-12-22 --by tool             your tokens and tool calls, also by model, day or context
    $W --sum 2026-12-22 --by worker           the workers' tokens, by kind, model and effort
    $W --workers 2026-12-22                   a line for each worker
    $W --inside a18717b01acbdde99 --short     what a worker, or a run (wf_...), did
    $W --brief ID, --report ID                what a worker was told, and what it gave back
    $W --file-at PATH TIME                    a file as main held it then
    $W --rows FROM TO                         the lines of a span in the transcript's own fields, for jq

- The tests: `python3 .claude/skills/coordinator/scripts/test_workbench.py /home/user/fortress-transcripts-blinded/workbench`, about two minutes. With the folder named, they also make the numbers of earlier studies again.
- `explorations/coordinator/tools/journal-text.py [--journal PATH] --out FILE FIELD LABEL...` copies a field of an agent's result out of a workflow run's journal.
- A study that reads much of the talk: `references/workbench.md`.
