# Measuring, and finding out what happened

**What something cost, or why it went wrong, is looked up, and not remembered.** Your account of your own work has been wrong too often, and also your memory of whether you followed a rule. The transcripts hold what was said, done and spent. So a finding about the past names the ID of the message that shows it, and one sentence of it. Whoever doubts it can look. A report that tells the talk again is one more account. You need the finding and its ID, not the search, so a longer search goes to a scout.

**Ask the tools that are there, and let nobody write the next one.** `workbench.py` reads the transcripts. `marks.py` and `map.py` answer from what readers marked in them. 59 scripts in the tree read the transcripts, each in its own way, and several gave wrong answers. A transcript has traps that do not show, such as records that are repeated after a resume, or tokens that count twice. One script missed 477 of 498 messages and said nothing. `workbench.py` has these traps solved and tested. Count and join on what it gives. What a second study needs and it lacks goes into it, with a test.

**A wrong number looks like a right one.** Claude Code changes the form of its transcripts without a word. So the tests run when the tool has changed, and also when a number surprises you. If one fails, the tool is mended before its numbers are used.

**The cost of a way of working is half of the question.** When two ways are compared, ask what each found that the other did not. A cheap one that finds less is not cheaper. One batch proves little if it holds one kind of work: the specification, the checker, the interpreter and the library each go wrong in their own way. Say also how long the curator waited, and for what, because such a wait can often be mended.

**A change of how we work is tried small, on what lies there.** The curator wants to know whether it helps, and such tests have grown into projects of their own. A batch that ran, records that exist and a mistake that is known give the cases.

## Measuring

- **The share of his week:** `workbench.py --week` says how much of it is used, how fast and by what. It takes some 15 seconds, and its last two lines are enough.
- To compare models, weigh their tokens by what they take of the week's limit: `references/delegating.md`, "Which tier runs what". Haiku takes one fortieth of Opus by list price. Fable's weight is from the curator's usage panel (`facts-extract.sh 'history:F-212'`). To check a weight, he reads the panel before and after a stretch of work on one model. How much cached reads take is not known.
- What a day, a context or a kind of worker spent: `workbench.py --sum`. A worker that runs has no line in it yet, nor in `--workers`, and one that was killed gets it after three hours. `spend.py` counts the transcripts in a folder, also of those that still run (`references/delegating.md`, "Watching a run").
- The spend of a batch: its own record, `explorations/coordinator/CLIMB-BATCH-<N>.md`, and its post-batch review. How it is split by role and kind of work: `explorations/coordinator/tools/transcript-study/README.md`.
- What filled your context, turn by turn, since the last compaction: `python3 explorations/coordinator/tools/turn-spend.py --short`, with `--since` and `--until` for a span.
- A token is 2.5 to 3 bytes of a file. So the cost of a boot is reckoned from the sizes of its files. `/context` shows what the last call held.

## Finding out what happened

**Begin with the question, and not with words to search for.** Words find only what you can name already, and the talk often used others. Say first what you want to know, and how large it is: a period of the work, one episode, what somebody said again and again, one message, one worker. Readers have marked the whole talk since August 2026, so you can ask for each of these. Whoever looks goes this way, you or a worker, and the brief for such a question names this section.

**What earlier studies found comes first.** Most questions about our way of working have been studied before. In one round of this work, all nine findings stood in earlier reports, and seven of them were worked out a second time. Look here before a study, a launch, or a finding that you tell as new, and put what you find into the brief by its path:

- `explorations/coordinator/process-engineering/workbench/STUDIES.md`: the earlier studies, by their question.
- `explorations/coordinator/process-engineering/kaizen-timeline-2026-12-31/TIMELINE.md`: the rounds of work on our own process, what each tried and what became of it. It is a rough draft that leads you to the round. The round's own reports say what happened.
- `explorations/coordinator/INDEX.md`, by several words for the same thing. A report's line there seldom names each of its findings.

**Then start at the size of the question, and go down.** Each answer gives the numbers or the IDs that the next level takes. At the bottom stand the messages, and you read them before you say anything of them. The readers were right in most places and not in all, so what they marked is a lead, and the message decides.

**phase**
: Stretch of the work with one aim or one trouble. It has what set it off, its turns and, if it ended, its end.

**episode**
: Messages that belong to one thing. A compaction ends it, so a long matter is several episodes.

**ID**
: First twelve digits of a record's own number in the transcript, with one dash: `631d76d4-0faf`. A search for it finds the record in the raw transcript and in all that was made from it. The first eight are enough to ask the tools. In a file, write all twelve.

**context**
: Stretch of a session from its start, a compaction or a `/clear` to the next one. The tools call it a part.

Set these in each Bash call. `W` runs by itself, `M` and `K` run with `python3`. `--help` prints every form. A time below is a day or a minute in UTC, and for `W` it can be `now`. Two times give a span.

    W=/home/user/fortress/.claude/skills/coordinator/scripts/workbench.py
    M=/home/user/fortress/explorations/coordinator/process-engineering/workbench/phases/map.py
    K=/home/user/fortress/.claude/skills/coordinator/scripts/annotate/marks.py

A period, or how a way of working came about:

    python3 $M --rounds                       the stages of the building and the rounds on our process, with their phases
    python3 $M                                all phases, numbered, a line each
    python3 $M 70                             one phase: what set it off, its turns with the curator's words, its end
    python3 $M 70 --episodes                  the episodes under it
    python3 $M --ends content                 how phases ended, with his closing words

One episode:

    python3 $M --find 'WORDS' FROM TO         episodes and phases, by what readers wrote of them in plain words
    python3 $M --at TIME                      the phases and episodes of a moment
    python3 $M ID                             the episode of a message: what was agreed, went wrong, was launched and committed
    python3 $M ID --chain                     the episodes tied to it, over all weeks

What was said again and again, or in passing, which lies in no phase:

    python3 $M --moves                        what makes the curator question or object, by kind and month
    python3 $M --moves 'comes back as new' 2026-12     the places of one kind since then: what he saw, asked for and got
    python3 $K --topics                       the topics of the talk
    python3 $K --context 'WORDS'              what was said on a matter: his words, with what they answered
    python3 $K --topic 'WORDS' --who curator  all points of a topic; very long without --who or --in FROM TO
    python3 $K --became ID                    what became of a thing: said again, replaced, not kept, finished; also with 'WORDS'
    python3 $K --back ID                      how it came to this
    $W --named P-58                           all that the two of you said about an entry of the record

One message, or one moment:

    $W ID -C 3                                a message, with its neighbours
    $W 2026-12-22T08:01 2026-12-22T09:30      who said what, and the work in between
    $W --raw ID --next 2                      raw records, also what a tool printed
    $W --at ID                                the state then: size of the context, tokens written, turns, model, effort
    $W --hand ID --grep POSITIONS             what you had read, loaded and searched in that context by then
    $W --file-at PATH TIME                    a file as main held it then

One worker, or a batch's run:

    $W --workers 2026-12-22                   a line for each worker
    $W --inside a18717b01acbdde99 --short     what a worker, or a run (wf_...), did
    $W --brief ID, --report ID                what a worker was told, and what it gave back

Sums, and lines for a script:

    $W --sum 2026-12-22 --by tool             your tokens and tool calls, also by model, day or context
    $W --sum 2026-12-22 --by worker           the workers' tokens, by kind, model and effort
    $W --rows FROM TO                         the lines of a span in the transcript's own fields, for jq

Words come last, for a sentence that you know, or to show that something was not said:

    $W --grep 'nine questions' --short        the messages that hold the words
    $W --who curator ...                      only his, with a time, a span or --grep

- A tie that `--became` shows between two weeks is right in six of ten cases and half right in most others, so read both messages.
- The phases, and what `--moves` shows, end at the readers' last run (`references/workbench.md`, "The lenses"). `marks.py` and `workbench.py` reach what came after it.
- The tests: `python3 .claude/skills/coordinator/scripts/test_workbench.py /home/user/fortress-transcripts-blinded/workbench`, about two minutes. With the folder named, they also make the numbers of earlier studies again.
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
- `--unanswered`: what you offered, asked or suggested, and he never reacted to.

A matter is closed by his word, or by a commit on `origin/main` with the line `Closes: ID.n`, the point's ID as the list prints it. Your own "done" closes nothing, since your word on such things has been wrong.
