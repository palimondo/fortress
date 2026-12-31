# Measuring, and finding out what happened

**What something cost, or why it went wrong, is looked up, and not remembered.** Your account of your own work has been wrong too often, and also your memory of whether you followed a rule. The transcripts hold what was said, done and spent. So a finding about the past names the ID of the message that shows it, and one sentence of it. Whoever doubts it can look. A report that tells the talk again is one more account. You need the finding and its ID, not the search, so a longer search goes to a scout.

**Ask the one tool, and let nobody write the next one.** `workbench.py` answers questions about the past. 59 scripts in the tree read the transcripts, each in its own way, and several gave wrong answers. A transcript has traps that do not show, such as records that are repeated after a resume, or tokens that count twice. One script missed 477 of 498 messages and said nothing. The tool has these traps solved and tested. Count and join on what it gives. What a second study needs and it lacks goes into it, with a test.

**A wrong number looks like a right one.** Claude Code changes the form of its transcripts without a word. So the tests run when the tool has changed, and also when a number surprises you. If one fails, the tool is mended before its numbers are used.

**The cost of a way of working is half of the question.** When two ways are compared, ask what each found that the other did not. A cheap one that finds less is not cheaper. One batch proves little if it holds one kind of work: the specification, the checker, the interpreter and the library each go wrong in their own way. Say also how long the curator waited, and for what, because such a wait can often be mended.

**A change of how we work is tried small, on what lies there.** The curator wants to know whether it helps, and such tests have grown into projects of their own. A batch that ran, records that exist and a mistake that is known give the cases.

## Measuring

- **The share of his week:** `workbench.py --week` says how much of it is used, how fast and by what. It takes some 15 seconds, and its last two lines are enough.
- To compare models, weigh their tokens by what they take of the week's limit: `references/delegating.md`, "Which tier runs what". Haiku takes one fortieth of Opus by list price. Fable's weight is from the curator's usage panel (`facts-extract.sh 'history:F-212'`). To check a weight, he reads the panel before and after a stretch of work on one model. How much cached reads take is not known.
- What a day, a context or a kind of worker spent: `workbench.py --sum`. A worker that runs has no line in it yet, nor in `--workers`, and one that was killed gets it after three hours. `spend.py` counts the transcripts in a folder, also of those that still run (`references/delegating.md`, "Watching a run").
- The spend of a batch: its own record, `explorations/coordinator/CLIMB-BATCH-<N>.md`, and its post-batch review. How it is split by role and kind of work: `explorations/coordinator/tools/transcript-study/README.md`. Earlier studies: `explorations/coordinator/process-engineering/workbench/STUDIES.md`.
- What filled your context, turn by turn, since the last compaction: `python3 explorations/coordinator/tools/turn-spend.py --short`, with `--since` and `--until` for a span.
- A token is 2.5 to 3 bytes of a file. So the cost of a boot is reckoned from the sizes of its files. `/context` shows what the last call held.

## Finding out what happened

`workbench.py` prints what the curator and you wrote in every session since August 2026, the work between two messages, the state at a moment, and what the workers did. Times are UTC. Without arguments it prints an overview, and with `--help` every form.

**ID**
: First twelve digits of a record's own number in the transcript, with one dash: `631d76d4-0faf`. A search for it finds the record in the raw transcript and in all that was made from it. The first eight are enough to ask the tool. In a file, write all twelve.

**context**
: Stretch of a session from its start, a compaction or a `/clear` to the next one. The tool calls it a part.

A time below can be a day, a minute, or `now`. Two of them give a span.

    W=/home/user/fortress/.claude/skills/coordinator/scripts/workbench.py      set in each Bash call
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

**Who first wrote a sentence, and what became of it, is asked here too,** also when a worker wrote it. Before, such a search took a strong model twelve minutes. An answer takes seconds, is short, and says "inferred" where a link rests on equal words or on the time alone. `--all` leaves nothing out.

    $W --origin 'words of the sentence'       who first typed it, on whose order, from which words, and who took it over, changed or dropped it
    $W --origin FILE:LINE                     the same of a line on main
    $W --agent a18717b01acbdde99              what a worker was told, had in hand and wrote, and where that went; also a run (wf_...)
    $W --touched FILE                         who wrote a file, or a commit, and who read it afterwards
    $W --up X, --down X                       one end of the chain from words, an ID, an agent, a file or a commit

- The tests: `python3 .claude/skills/coordinator/scripts/test_workbench.py /home/user/fortress-transcripts-blinded/workbench`, about two minutes. With the folder named, they also make the numbers of earlier studies again. Those of the last five commands: `test_flow.py` beside it.
- `explorations/coordinator/tools/journal-text.py [--journal PATH] --out FILE FIELD LABEL...` copies a field of an agent's result out of a workflow run's journal.
- A study that reads much of the talk: `references/workbench.md`.

## Asking what is owed

**"Nothing is owed" has to be looked up, and the look has a blind spot.** Readers have marked the whole talk, so a script lists what was asked, promised and agreed. It finds what was said and never came to its home, the review queue or PLAN. The newest stretch, some 38,000 characters while the marking runs, is not marked yet. Each answer ends by naming it, with the command that prints it. Read it, and only then speak.

Before you say that nothing is owed, run both tools, since each sees what the other does not:

- `marks.py --owed` (below), for the marked talk of all months.
- The inventory, for the talk and the workers' reports since the last inventory, held against what changed in the files: `python3 /home/user/fortress/.claude/skills/coordinator/scripts/inventory/inventory.py --now`. The hooks take it too, and each one begins where the last one ended. `--from 2026-12-25T22:53 --to 2026-12-26T08:29` looks at a past time, and does not count as the last one.

**matter**
: Points of the talk that belong together, from when a thing comes up until it is settled. A point is one stretch of a message, such as an ask or a promise, and has the message's ID with a number: `c2622ea3-8415.2`.

`python3 /home/user/fortress/.claude/skills/coordinator/scripts/annotate/marks.py` with:

- `--owed`: what you still owe, by matter. The list is long, so `--owed --matter ID` opens one, and `--owed --in FROM TO` keeps to a stretch. `--owed --waits`: what waits for the curator.
- `--yes ID`: what a yes of his covered, and what became of each offer.
- `--context 'WORDS'`: what a worker has to know from the talk on a matter.
- `--back ID`: how it came to this. `--topic 'WORDS'`, `--unanswered`.
- `--became ID`, or `--became 'WORDS'`: what became of a thing over all the weeks: who said it again, what took its place, what was not kept, what finished it. A tie between two weeks is right in six of ten cases and half right in most others, so read both messages.

A matter is closed by his word, or by a commit on `origin/main` with the line `Closes: ID.n`, the point's ID as the list prints it. Your own "done" closes nothing, since your word on such things has been wrong.
