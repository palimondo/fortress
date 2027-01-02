# Measuring, and finding out what happened

**What something cost, or why it went wrong, is looked up, and not remembered.** Your account of your own work has been wrong too often, and also your memory of whether you followed a rule. The transcripts hold what was said, done and spent. So a finding about the past names the ID of the message that shows it, and one sentence of it. Whoever doubts it can look. A report that tells the talk again is one more account. You need the finding and its ID, not the search, so a longer search goes to a scout.

**Ask the tools that are there, and let nobody write the next one.** `workbench.py` reads the transcripts. `marks.py` and `map.py` answer from what readers marked in them. 59 scripts in the tree read the transcripts, each in its own way, and several gave wrong answers. A transcript has traps that do not show, such as records that are repeated after a resume, or tokens that count twice. One script missed 477 of 498 messages and said nothing. `workbench.py` has these traps solved and tested. Count and join on what it gives. What a second study needs and it lacks goes into it, with a test.

**A wrong number looks like a right one.** Claude Code changes the form of its transcripts without a word. So the tests run when the tool has changed, and also when a number surprises you. If one fails, the tool is mended before its numbers are used.

**The cost of a way of working is half of the question.** When two ways are compared, ask what each found that the other did not. A cheap one that finds less is not cheaper. One batch proves little if it holds one kind of work: the specification, the checker, the interpreter and the library each go wrong in their own way. Say also how long the curator waited, and for what, because such a wait can often be mended.

**A change of how we work is tried small, on what lies there.** The curator wants to know whether it helps, and such tests have grown into projects of their own. A batch that ran, records that exist and a mistake that is known give the cases.

## Measuring

- **The share of his week:** `workbench.py --week` says how much of it is used, how fast and by what. It takes a few seconds, and its last three lines are enough. It meets the curator's usage pages within a point, in weeks with a doubled limit and without. Each new page comes in by itself: after the first one from after the end of an offer, run it with `--fit`, and if a page is missed by more, look for the cause.
- **What a span went to,** in points of the week and in tokens: `workbench.py --week FROM TO`. What runs without being asked for, the upkeep of the workbench, stands by itself, with a line for each day.
- **An estimate comes from a like job:** `workbench.py --week FROM TO --grep 'WORDS'` prints each job whose name has the words, with its share of the week. The tokens written alone mislead: a clone reads your whole context again at each call, so for each token that it writes it takes about twice what a fresh worker takes.
- To compare models, weigh their tokens by what they take of the week's limit: `references/delegating.md`, "Which tier runs what". Haiku takes one fortieth of Opus by list price. Fable's weight is from the curator's usage panel (`facts-extract.sh 'history:F-212'`). To check a weight, he reads the panel before and after a stretch of work on one model. The head of `week.py` says what else differs from the list price, such as Opus's cached reads, which take about half of theirs.
- **Which transcripts were at work in a time, and what each took:** `workbench.py --transcripts 2027-01-02T12:00 now`, with their sum, also of workers that still run. It goes by the dates inside the transcripts, so it holds after a restore from Git too, and without a time it prints the timeline of all.
- What a day, a context or a kind of worker spent: `workbench.py --sum`. A worker that runs has no line in it yet, nor in `--workers`, and one that was killed gets it after three hours.
- The spend of a batch: its own record, `explorations/coordinator/CLIMB-BATCH-<N>.md`, and its post-batch review. How it is split by role and kind of work: `explorations/coordinator/tools/transcript-study/README.md`.
- What filled your context, turn by turn, since the last compaction: `python3 explorations/coordinator/tools/turn-spend.py --short`, with `--since` and `--until` for a span.
- What a boot cost, and which part of it how much, for each boot since September: `python3 .claude/skills/coordinator/scripts/boots.py`.
- A token is 2.5 to 3 bytes of a file. `/context` shows what the last call held.

## Finding out what happened

This is for a question on how we work and what we did. What was found out about Fortress itself stands in FACTS and the gap ledger. What we changed in Fortress, when and why, is a third kind of question, with a way of its own (`batches.py`, below).

**What earlier studies found comes first, and you look there yourself.** It takes seconds. In one week of December, all nine findings on how we work already stood in earlier reports.

- `explorations/coordinator/process-engineering/workbench/STUDIES.md`, "By what one asks": what the studies found, and the timeline of our attempts to work better.
- `explorations/coordinator/INDEX.md`, by several words for the same thing. A report's line there seldom names each of its findings.

**The coordinating session gives the way down through the talk to somebody else,** so that the wrong turns stay out of its context. The brief names this section, and the studies that were found, by their paths. A single question it asks itself.

**Begin at the level of the question, and go down.** An arc leads to its episodes, a phase to its chains, and both to the messages: each answer gives the names, numbers or IDs that the next command takes. Go by the message: the marks, the episodes and the arcs are right in most places and not in all. A search in the messages themselves comes last. Readers wrote the lines of the marks in plain words, and a message has only the words of that minute.

**phase**
: Stretch of the talk with one aim or one trouble, in the words of `map.py`. PLAN's phases are another thing.

**arc**
: Account of one subject through all the months: what was tried, what held and why. Each step has a name, such as `first-sentences-as-an-index` in the arc `facts`, and names its episodes.

**episode**
: Account of one trouble or piece of work of some days: what set it off, how it went, and what came of it. Its name begins with the day on which it starts: `12-05-what-a-boot-reads`.

**chain**
: Messages that belong to one thing, up to a compaction at most. `map.py` prints it as "episode", and lists the chains of a phase with the flag `--episodes`.

**point**
: Piece of a message that does one thing, such as an ask or a promise. It has the message's ID with a number: `c2622ea3-8415.2`.

**ID**
: First twelve digits of a record's own number in the transcript, with one dash: `631d76d4-0faf`. A search for it finds the record in the raw transcript and in all that was made from it. The first eight are enough to ask the tools. In a file, write all twelve.

**context**
: Stretch of a session from its start, a compaction or a `/clear` to the next one. The tools call it a part.

Set these in each Bash call. `W` runs by itself, the others run with `python3`. `--help` prints every form. A time below is a day or a minute in UTC. For `W` it can be `now`, and for `--moves` a month. Two times give a span. `--rounds`, `--topic`, and `--find` or `--moves` with words can print 60,000 characters. Bash cuts such an answer and names the file that holds the rest, so narrow it by FROM TO, or read that file.

    W=/home/user/fortress/.claude/skills/coordinator/scripts/workbench.py
    M=/home/user/fortress/explorations/coordinator/process-engineering/workbench/phases/map.py
    K=/home/user/fortress/.claude/skills/coordinator/scripts/annotate/marks.py
    B=/home/user/fortress/explorations/coordinator/process-engineering/workbench/batches/batches.py
    A=/home/user/fortress/explorations/coordinator/process-engineering/workbench/arcs/arc.py
    E=/home/user/fortress/explorations/coordinator/process-engineering/workbench/accounts/episode.py

One subject through all the months, an arc:

    python3 $A                                the arcs, a line each, and what has come on each subject since its arc was made
    python3 $A facts                          an arc whole
    python3 $A facts NAME                     one step, and below it its episodes and messages, a sentence each
    python3 $A --steps 'came back'            across all arcs, the steps with one outcome: 'held', 'came back', 'in part' or 'nobody looked'
    python3 $A --of ID                        up from a message, an episode, a commit or a file to the arcs and steps that name it

One trouble or piece of work of some days, an episode:

    python3 $E --on 'WORDS' [PATH]            the episodes of a subject, in the order of the days; with PATH, also by the commits on that file
    python3 $E --text NAME                    an episode whole
    python3 $E --sources NAME                 the points, commits, workers and reports under it
    grep -l ID ${E%episode.py}episodes/*      up from a message or a commit to the episodes that rest on it

A period, or how a way of working came about:

    python3 $M --rounds                       the longest stretches: what was built, and how we mended our way of working
    python3 $M                                all phases, numbered, a line each
    python3 $M 70                             one of them: what set it off, where it changed direction, how it ended, in the curator's words
    python3 $M 70 --episodes                  the chains under it
    python3 $M --ends content                 the stretches that ended with him content, with his closing words

One chain:

    python3 $M --find 'WORDS' FROM TO         chains and phases, by what readers wrote of them in plain words
    python3 $M --at TIME                      the phases and chains of a moment
    python3 $M ID                             the chain of a message: what was agreed, went wrong, was launched and committed
    python3 $M ID --chain                     the other chains tied to it, over all weeks

What was said again and again, or in passing, which lies in no phase:

    python3 $M --moves                        what makes the curator question or object, by kind and month
    python3 $M --moves 'comes back as new' 2026-12     the places of one kind since then: what he saw, asked for and got
    python3 $K --topics                       the topics of the talk
    python3 $K --context 'WORDS'              what was said on something: his words, with what they answered
    python3 $K --topic 'WORDS' --who curator  all his points on a topic; also with --in FROM TO
    python3 $K --became ID                    what became of a thing, by a message or a point: said again, replaced, not kept, finished; also with 'WORDS'
    python3 $K --back ID                      how it came to this, by a message or a point
    $W --named P-58                           all that the two of you said about an entry of the record

One message, or one moment:

    $W ID -C 3                                a message, with its neighbours
    $W 2026-12-22T08:01 2026-12-22T09:30      who said what, and the work in between
    $W --raw ID --next 2                      raw records, a worker's too, and what a tool printed
    $W --at ID                                the state then: size of the context, tokens written, turns, model, effort
    $W --hand ID --grep POSITIONS             what you had read, loaded and searched in that context by then
    $W --file-at PATH TIME                    a file as main held it then

One worker, or a batch's run:

    $W --workers 2026-12-22                   a line for each worker
    $W --agent a18717b01acbdde99              what it was told and by whom, had in hand, wrote and reported, and who took over its words; of a run (wf_...), a line for each worker
    $W --inside a18717b01acbdde99 --short     what a worker, or a run, did, step by step
    $W --brief ID, --report ID                the whole text of what a worker was told, and of what it gave back

What we changed in Fortress, and why. The reports of the batches mix many things, and here each change stands by itself. Begin with `--parts` for a wide question, and with `--file` for a place in the code. An answer speaks of the day of the change, and what holds now stands in FACTS and the ledger:

    python3 $B --parts interpreter --from 2026-10      a part of Fortress, month by month
    python3 $B --file CodeGen.java --in 'evalArg'      who changed a method, and why each time
    python3 $B 31/K                           one rung, down to its sources, and what came back to it later; 31 alone is the batch

Where one sentence, report, file or commit came from, and who got it. A sentence in a brief or a skill steers many workers. The curator asks whose it is, and whether he was told. You once called such a sentence your own, and a worker had typed it. Ask here too where a number in a report comes from, by the sentence that holds it. The answer takes 1 to 8 seconds:

    $W --origin 'WORDS' or FILE:LINE          the life of one sentence, wording after wording: its earliest typing in the transcripts, the launches above it, its commits and briefs, who took it over, and whether you wrote it to him in the chat
    $W --up 'WORDS'                           from text to text: the nearest text that the writer had in hand, that one's writer, and so on, as from a number in a summary to the worker's report behind it
    $W --up ID, or a worker or a commit       the launches above it, and the curator's last message before them
    $W --down 'WORDS', or any of these        who received it
    $W --touched FILE, or a commit            who wrote it, and who read it afterwards
    $W --trail PATH FROM TO                   how a file grew and shrank day by day, and the curator's messages that name it

The answer is shortened, and `--all` prints it whole, also with `--agent`. "inferred" marks a link that rests on equal words or on the time alone, as the nearest text and the curator's last message always do. Every other link is recorded. The answer cannot tell:

- whether the curator was told in other words, or read a linked file: "never, in the chat" means these words only;
- why somebody wrote something. Look at the share of the words that is printed beside the nearest text: below some 60 % it is mostly chance;
- whether the curator's last message before a launch is the one that led to it;
- whether a sentence that looks new has an older wording with few of the same words.

Sums, and lines for a script:

    $W --sum 2026-12-22 --by tool             your tokens and tool calls, also by model, day or context
    $W --sum 2026-12-22 --by worker           the workers' tokens, by kind, model and effort
    $W --rows FROM TO                         the lines of a span in the transcript's own fields, for jq

Last, the words of the messages between the two of you, for a sentence that you know, or to show that something was not said:

    $W --grep 'nine questions' --short        the messages that hold the words
    $W --who curator ...                      only his, with a time, a span or --grep

- A tie that `--became` shows between two weeks is right in six of ten cases and half right in most others, so read both messages.
- The finds lie in folders, the lenses (`references/workbench.md`). `annotations`, `glosses` and the lenses of a script grow with the talk. The other lenses, the episodes and the arcs end at their readers' last run. `explorations/coordinator/process-engineering/workbench/phases/PHASES.md`, "All lenses, and what each answers", has the dates of the lenses. If `map.py`, `episode.py` or `arc.py` shows nothing for the last days, their readers have not come that far.
- The tests: `python3 .claude/skills/coordinator/scripts/test_workbench.py /home/user/fortress-transcripts-blinded/workbench`, about two minutes. With the folder named, they also make the numbers of earlier studies again.
- `explorations/coordinator/tools/journal-text.py [--journal PATH] --out FILE FIELD LABEL...` copies a field of an agent's result out of a workflow run's journal.

## Asking what is owed

**"Nothing is owed" has to be looked up, and the look has a blind spot.** Readers have marked the whole talk, so a script lists what was asked, promised and agreed. It finds what was said and never came to its home, the review queue or PLAN. The newest stretch, some 38,000 characters while the marking runs, is not marked yet. Each answer ends by naming it, with the command that prints it. Read it, and only then speak.

Before you say that nothing is owed, run both tools, since each sees what the other does not:

- `marks.py --owed` (below), for the marked talk of all months.
- The inventory, for the talk and the workers' reports since the last inventory, held against what changed in the files: `python3 /home/user/fortress/.claude/skills/coordinator/scripts/inventory/inventory.py --now`. The hooks take it too, and each one begins where the last one ended. `--from 2026-12-25T22:53 --to 2026-12-26T08:29` looks at a past time, and does not count as the last one.

**matter**
: Points of the talk that belong together, from when a thing comes up until it is settled.

`python3 /home/user/fortress/.claude/skills/coordinator/scripts/annotate/marks.py` with:

- `--owed`: what you still owe, by matter. The list is long, so `--owed --matter ID` opens one, and `--owed --in FROM TO` keeps to a stretch. `--owed --waits`: what waits for the curator.
- `--yes ID`: what a yes of his covered, and what became of each offer.
- `--unanswered`: what you offered, asked or suggested, and he never reacted to.

A matter is closed by his word, or by a commit on `origin/main` with the line `Closes: ID.n`, the point's ID as the list prints it. Your own "done" closes nothing, since your word on such things has been wrong.
