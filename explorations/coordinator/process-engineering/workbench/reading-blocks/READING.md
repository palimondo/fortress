<!-- The one reading of the conversation, 2026-12-24: what a reader leaves behind so that no later study has to read the talk again. The four lenses with their lines (quotes, points, ties, episodes); the nine kinds and the six ties, each with where the word is borrowed, a real example and its nearest neighbour; what is not marked and why; what is built on them without the talk (the questions, the four studies, topics, what is owed, the way back, old quotes, scouts, the memory); how the whole is read; what the workbench still needs. TRIAL.md beside it says what was tried and measured. -->

# The one reading

## What it is for

Having every message read by a model is the dear part. So it is done once, and it leaves no answer to one question. It leaves the annotations of our talk: marks in a fixed vocabulary, which scripts can query.

The curator, 24 December: "the single pass through whole transcript is supposed to leave behind pointers, so that … we can write a script that extracts all the questions, and if we have questions tagged by topics or by episodes, then we build the study". The studies ask the index. None of them reads the talk.

Its parts, in the order in which they are made:

1. **Quotes,** by a script: which words of the curator's repeat a passage, and where that stands.
2. **Points,** by a reader: each separate thing that somebody asks, settles, proposes, promises, reports or finds wrong.
3. **Ties,** by the same reader in the same pass, helped by the quotes: what each point answers.
4. **Episodes,** again in the same pass: where the matter changes, and what came of it.

A reader is a session without tools. It gets one part of the conversation and answers in lines. It quotes the first and the last words of a passage. A script turns these into places and refuses what does not fit.

**Three marks are agreed and not in here yet.** On 24 December at 15:55 the curator wanted these marked in the same pass too, "and probably more": whether a message was understood, what a statement of the coordinator's rests on, and where a name was explained. First the requirements are written, from the questions that the annotations have to answer. So the whole is not read with this prompt before that is settled. It would be paid twice. Since the evening of 24 December SCHEME.md has these marks, made from the queries, and evidence/PILOT-PLAN.md says how they are tried.

## A pointer in place of a copy

A place is a range, `[a, b]`, in the text of one record: from character a up to b, counted from 0, b not included. A message never changes, so a range stays right. `blocks.py` says what the text of a record is.

A point has an ID: the message's own and a number, such as `15735804-0b65.1`. A search for the message's ID finds its points too. **A number keeps its words.** The first reading numbers the points of a record as they stand. If a part is read again, a point that holds mostly the same words takes over the number, a new one gets the next free number, and an old one that nobody found again stays as `gone`. So a line in another lens never leads to other words later.

51 records of the talk hold several messages that arrived together. The outputs of the workbench number those with ".1" and ".2" as well. In the lenses of this folder a number is always a point, and a range counts through the whole record.

## The lines

**quotes**, one line for each stretch that comes from one passage:

    {"id": "3bad5e5c-a7c5", "at": [0, 140], "how": "marked", "about": ["10646962-2024"], "about_at": [1712, 1849], "back": 4, "cuts": 0}

`how` is one of three: *marked*, lines after ">"; *in marks*, words between quotation marks; *same words*, neither, but five words or more in a row that a text of the coordinator's says too. `back` is how many texts of the coordinator's lie between, `cuts` how many parts began between. With an empty `about`, the marked words stand in no earlier message. Two more fields stand only with `cuts` above 0: `kept` says whether the compaction left the source whole in the context, and `in_summary` where its summary says the same words, or null.

**points**, one line for each:

    {"id": "15735804-0b65.1", "at": [137, 222], "kinds": ["correction", "question"], "says": "The curator objects that their words were taken as a launch go and demands to know how.", "subject": "unapproved launch"}
    {"id": "ffa762a4-7d86", "kinds": ["none"]}

`at` runs over everything that belongs to the point, reasons and examples too. `kinds` holds one kind, or two where the same words do two things, the main one first. `says` is for a reader who does not have the talk: it names the thing and mends the dictation. `subject` is free words, as in the index of a book. A message of the curator's without a point has a line too: `none` if the reader said so, `unread` if it gave no line for it.

**ties**, one line for each point, or two where it stands to two things:

    {"id": "15735804-0b65.1", "tie": "rejects", "about": ["81a06985-2a59.1"], "about_at": [44, 84], "how": "quote"}
    {"id": "6e5d381f-15ab.1", "tie": "opens", "about": []}

`about` leads to the points that stand in the passage; else to the record; or to a call, if the point is about something that was done. `how` stands only where a script found the source: *quote*, or *page*, when a comment on a page is about the passage that it was put on, which the comment's own record names. Where the thing was said before the part, and no script found it, `about` is empty and `seek` holds words to search for. A point without a line here has a tie that the script refused.

**episodes**, one after the other without a gap; each goes on to where the next one begins:

    {"id": "c787ed5c-5b78", "subject": "workflow archaeology",
     "wanted": "The curator wanted solid research on the workflow's history and constraints, with evidence kept, before any change.",
     "done": "The coordinator stopped the speed-ups and sent research workers, …", "came": "A study folder was set up, and lapses in loading the skill were admitted."}

What was open at the end is not stored: that changes, and a script says it from the ties. `cut` marks an episode that begins only because a long part was read in two pieces.

## The nine kinds

The kind says what the speaker does with the point. The list is one for both speakers. Who speaks is known from the record, so there is no kind of its own for what the coordinator took without asking, or for its own mistake.

The words come from three vocabularies that models know. **Dialogue acts** is ISO 24617-2, the standard for what people do with their sentences; I looked its names up in the draft of 2019, figure 2 and part 8.3. It lets one stretch of words have several functions (part 7), and so does this list. **IBIS** records a discussion as issues, positions and arguments. **QOC** records a design as questions, options and criteria.

Question, request, correction and promise are the standard's own names, and criterion is QOC's. Proposal, decision, report and statement are ours, and each says below which names of the standard it covers. Of the curator's words, "idea" and "position" are the kind *proposal*, and "answer" is the tie *answers*.

**question**: wants to know something, or to hear a view. "I don't understand" is one. A hope or a rhetorical question is none.
- From: question in all three; IBIS calls it an issue. The standard's four sorts of question (yes or no, who or what, a choice, a check) are not told apart here.
- "Is the backup process also documented with the process of how to add a new lens?" (6c058480-f0e1)
- Not a request: "Can you give it also to a fable" only looks like a question.

**request**: wants something done, changed or stopped, however politely.
- From: request, with instruct.
- "Send workers to dig up relevant existing documents." (58d7b920-483e)
- Not a criterion: a request is done once, a criterion goes on holding.

**proposal**: puts a way or an idea forward that is not settled, or asks for a yes to it.
- From: suggestion and offer, dialogue acts; position, IBIS; option, QOC.
- "we need to get some kind of NLP vocabulary in place, I think" (1f009bb9-f887)
- Not a decision: whoever proposes leaves it to the other. An ask for two things is two proposals, since they can get two answers.

**decision**: settles something: a yes, a no, a go, a choice. Of the coordinator's, it is also what it did or takes without asking.
- From: accept and decline of an offer, a request or a suggestion; the option that is chosen, QOC.
- "Definitely, yes." (3bad5e5c-a7c5). The coordinator: "I took your 'This is the substrate' as that" (46217582-1c13)
- Not a promise: a promise says what will be done, a decision what holds.

**correction**: says that something said or done is wrong, or not what was asked for. One's own mistake is one too. So is a question that finds fault, as *correction* and *question*.
- From: correction, disagreement, self-correction and retraction.
- "How can it be misconstrued as that?!" (15735804-0b65). The coordinator: "I should have waited for a clear yes" (dc7657a4-c4f8)
- Not a criterion: that says how it should always be, a correction what went wrong here.

**criterion**: says what holds beyond this one case: a rule, a requirement, how to judge.
- From: criterion, QOC.
- "We are trying to amortize cost of slow serial parts. But not compromise integrity." (8687bc2f-0712)
- Not a request, and not a decision, which settles one case.

**promise**: says what the speaker will do later.
- From: promise.
- "I'll check that the first transcripts really arrive there" (3e5ccf6e-773d)
- Not a report: nothing has been done yet.

**report**: says that a piece of work was done, how far it is, or what came out of it.
- From: inform. It is taken apart from statement because a report can be checked against a commit, and because what is owed ends with one.
- "The last backup reached GitHub at 14:50 your time" (46c3e9e8-f2f9)
- Not a statement, which says how something is.

**statement**: says how something is or how it works, or gives a reason or an experience, and no other kind fits.
- From: inform and answer; argument, IBIS and QOC. The first form of this list had *argument* as a kind. Hardly any reader used it, and two readers seldom agreed on it. An argument is now a statement whose tie says for or against.
- "I have it on Opus 5.6 high effort." (a718d051-d3b6)
- Not a report.

## The six ties

A tie says how a point stands to what was said or done before.

**answers**: gives what a question, a request or a promise was waiting for.
- From: the functional dependence of an answer; responds to, IBIS.
- "Yes, they're arriving." answers "Check the probe session's transcripts again" (46c3e9e8-f2f9 to 5758d274-7a38)
- Not accepts: work that is only started, ordered or promised accepts a request, the result answers it. A promise never answers.

**accepts**: says yes to it, confirms it, or speaks for it.
- From: agreement, confirm and accept; supports, IBIS and QOC.
- "Definitely, yes." accepts two questions at once (3bad5e5c-a7c5 to 10646962-2024 and 32b2baa6-11b2)
- Not takes up: a yes has to be there in words.

**rejects**: says no to it, contradicts it, finds it wrong, or speaks against it.
- From: disagreement, disconfirm, correction and decline; objects to, IBIS and QOC.
- "I dislike something about what you just said." rejects "The studies aren't, but what they find is" (882b9a2e-7f1e to 2fb25ecd-c70e)
- Not takes up: a doubt that asks for more is no no.

**takes up**: goes on from it without a yes or a no: asks about it, adds to it, does something with it.
- From: feedback dependence; questions and suggested by, IBIS.
- The question on the backup's documentation takes up "how prototypes and permanent lenses are backed up" (6c058480-f0e1 to 8ce0084f-6e37)
- Not answers.

**repeats**: the same person says or asks again what they had said before.
- From: none of the three has it among its main links. We need it: a thing said twice was not heard the first time, and a promise made twice is one promise.
- "Talk to me …" repeats "What's is going on here?!?" (de833736-1db4 to 02b8669a-091e)
- Not takes up, which brings something new.

**opens**: nothing before set it off. It is rare.
- From: a new issue, IBIS.
- "What's causing the does this time?" (6e5d381f-15ab)
- Not a tie to something before the part: that has `seek`.

A correction that leads to the speaker's own words takes them back. A kind can be split later, by reading the sentences and not the talk.

## Whose points, and how many

**The curator's: all of them.** Each question is a point of its own, and so are two things that could get different answers. Nearly every word of a long message lies in a point.

**The coordinator's: what the curator could later hold it to, or answered.** What it asks, proposes, settles without asking, promises, says is done, admits; for each question of the curator's the statement that answers it; and each passage that the curator later answers or doubts. Its other explanations have no line. A search for words finds those.

## What is not marked, and why

- **The words themselves.** The range gives them.
- **Topics from a fixed list.** The list can only come out of the reading.
- **Whether a point is open.** That changes with every day. A script says it from the ties.
- **Who was at fault, how strong the words were, the tone.** Few points need it. A cheap pass over those points can add it.
- **A gist of each text of the coordinator's.** The sentences and the ranges give it where somebody later needed the text.
- **What a worker reported.** The reports are not in the conversation. A tie can lead to the launch of a worker, and the lens `workers` goes on from there.
- **Thanks, greetings.** The message has a line with the kind none.
- **What a block of work did.** The conversation has the descriptions of the calls.
- **Health, home, politics, other people.** Never, not in a sentence either.

## What is built on it, without the talk

**One rule for every lens on top:** a line names the point by its ID and holds only what no block holds yet. What was said, by whom, about what, and what it answers stand in the point and its tie alone. A lens "failures" that told each correction again, or a lens "questions" beside the points that are questions, would be the same information under two names.

`points.py` takes things out of the marks by kind, speaker, words, time or episode, and with `--json` it writes the ground for the next lens.

**The curator's questions.** `points.py --kind question --who curator` gives them all, with their words, the passage that set them off, the episode, and what answered them. A cheap second pass over these lines gives each its sort. It was tried on 24 December: two readers apart from each other gave 104 of 112 the same sort. The study does not end with the sorts. The curator, at 16:07: "not a single question here, but a pattern of questions … when we are doing design or troubleshooting stuff, I believe I am doing repeatedly the same thing." So it goes through the episodes and looks at the order in which the questions, criteria and corrections come on one matter.

**The four studies,** each with its goal, what it takes, what it adds and what is struck. Their plan is the coordinator's. None starts before the curator has talked it over.
- **Corrections.** Goal: the same mistakes stop coming back. It takes the curator's points that correct, the ties that reject or repeat, and the coordinator's own corrections. In the trial 29 of 31 known mistakes stood so. It adds, by the ID of the correcting point: the kind of the mistake, what had said it before, and from the scripts' lenses what was in hand and how full the context was. Struck: a reading of its own.
- **Decisions.** Goal: the coordinator does the weighing before the curator has to, "perform the same tasks before I have to do it myself". It takes proposals, questions, criteria, statements for and against, and decisions, in the order of an episode. The curator decides often with a question or a proposal, so the kind *decision* alone is not enough. It adds which points belong to one choice, what made a way fall, and where it is written down. Struck: a text that foretells the curator's next reply, which failed in the pilot.
- **Agreements.** Goal: what was agreed in the chat does not fall apart in the making. It takes the coordinator's points that the curator accepted and the later ones that reject what was built. It adds the pair, and where the meaning was lost.
- **Owed.** Goal: nothing that the coordinator owes gets lost between two sessions. See below.

**What is owed.** `points.py --owed` lists what waits, and gives each one of these states:
- *Open:* no tie leads to it but "takes up" and "repeats".
- *Taken on:* the coordinator has said yes, started or promised.
- *Said to be done:* the coordinator has answered or refused, and nothing else shows it.
- *Closed:* the curator has accepted the answer, or took the point back; or the words of the answer name a commit.

Every point of the curator's can wait, but not a statement, nor a decision that only says no. Of the coordinator's, a promise can, and a question or a proposal, which wait for the curator. What it settled alone and nobody answered is listed apart, as news (`--news`). A point that repeats another shares its state, so the list shows how often a thing came back. Silence closes nothing.

This is the old form, `points.py`. By the curator's rule only a commit or their own word closes a line, and in the new form nothing else does (SCHEME.md, section 7). There the step that follows here is gone.

A script can't see work that nobody spoke of again, and the coordinator hardly ever names a commit to the curator. So a cheap session then takes each point that is open or said to be done, with the later points on its topic and the commits of that time, and says which one settles it, or none. When somebody handles a point, a line is added and none is changed: a tie from the message that handles it, with `commit` where there is one, in a lens of its own, `closings`. So the next check gets the open points and the new parts only.

**Topics.** Two readers give one thing the same words in only a third of the cases. So the subjects are grouped once, each with one of its sentences, into a list in two levels, some dozens of narrow topics under some twelve wide ones. In the trial one session of Opus did that for 329 subjects, and two readers' subjects for one point then landed on the same narrow topic in 91 of 100. The whole talk will have some 8,000 subjects. That is too many for one session: the months are grouped one by one, and the lists are joined. A script gives each point and each episode its topic. A script also takes names such as P-165 out of the words, since the sentences often drop them.

**Ties over the borders of parts.** A reader sees one part. A script has already led marked quotes over the border, and `reader.py --join` leads them on to the point. What is left are the ties with `seek`, the points that "open", and what waits at the end of a part. For each, a script picks the points of the same topic around it, and a cheap model says which one it is, or none. It reads sentences, not the talk.

**The way back,** out of a wall of text: `points.py --back ID` walks from a point along its ties to where the matter began. From "How can it be misconstrued as that?!" at 05:02 on 23 December it needs thirteen steps to the hope of 03:19 that a batch with four workers will end sooner.

**Quotes from before a compaction.** The question was: does the coordinator look into the transcript, or does it answer from the summary? 102 messages quote something from before. For 131 of their 143 quotes the raw transcript tells what the compaction left: 8 sources were kept whole, 7 stand in the summary, and 116 in neither. So for these the coordinator had to look, or guess. The conversation's calls say whether it looked, and a tie that rejects the answer says whether it went well. What the curator recalls in other words has a `seek`, and comes with the ties over the borders.

**The archaeology scouts.** The lens `workers` has a line for each scout. The request that sent it is a point, and the coordinator's report of what it found answers that point. So a script can make a line for each: who asked, for what, what came back. Who was right in the end takes a cheap session over about 150 reports. Whether that is worth a lens of its own is the curator's to say.

**The memory of the project.** Its levels are points, episodes, topics and then the written text; what connects them are the ties and the shared topics. A session strikes what a later decision replaced, with a tie from the new to the old. The test: `points.py --about 'clone|hook' --who curator` already puts together, by script, what the curator asked, ordered, decided and corrected on one matter. That is what a worker's brief needs.

## What the script of the quotes finds

Over the whole talk, in 20 seconds (2026-12-24): 958 messages with a quote, 1,269 quotes.

- **Marked: 837,** and 744 of them with their source. Held against the ties that were made by hand in the study of the spirals: 126 of 129 lead to the same text. A quote of a quote now leads to its author.
- **Without a mark: 386, in 258 messages.** These are mostly passages that the curator read out while dictating. In a sample of 40, three were chance. So a script can do more for dictation than we had thought.
- **In the curator's own words:** of 70 that the hand had tied and called near, the script finds 16. The others are the reader's work.
- **From before a compaction:** 102 messages.

Why 93 single quotes have no source: 44 stand in a file of the repository of that day, a report, a skill, the README or the ledger, which the curator had read on GitHub. 46 stand neither in the talk nor in a file: as far as one can see, they come from another session, a worker's brief, the notices of the app or the specification. In four messages they are the curator's own dictation, which the phone had put after ">". The reader may mark those.

## How the whole is read

`whole.json` holds the 247 parts that have ended and hold a word of the curator's, in eight shares of equal length, the newest talk first. Ten parts have none. `$A` is `.claude/skills/coordinator/scripts/annotate`.

    python3 $A/quotes.py --write                       first, and not again while a reading runs
    python3 $A/reader.py whole.json --lot 1            a share; the same command goes on where it was stopped
    python3 $A/reader.py whole.json --lot 1 --state    how far it is, what it cost, which parts are doubtful
    python3 $A/reader.py whole.json --join             after all shares
    python3 $A/reader.py whole.json --cut 9 3          other shares: nine, of which each three cover the same time

- **Each answer is checked,** and the lenses of a part are written as soon as it is read. What was wrong stands in `faults.jsonl`, what a checker should look at in `state.jsonl`, each call in `log.tsv`.
- **A part of more than 100,000 characters is read in pieces,** cut before a message of the curator's. Each piece shows the end of the one before.
- **A run stops by itself** at its limit of tokens, or after three sessions without an answer. It starts no session with less than 3 GB of memory free.
- **What a session that is stopped midway had cost is in no log.**

The whole takes 11 to 12.5 million tokens with Sonnet at medium (TRIAL.md). The three lenses will have about 11 MB. The curator found the 6 MB of `files` too much, so this number has to be told before the reading starts. A third of it are the sentences and the subjects; the rest is IDs, ranges and names of fields.

## What the workbench still needs

These are for whoever takes the lenses over; nothing of it is changed here.

- `--put` and `--check` refuse the ID of a point, since it is no row of the conversation. They should cut the number off. `--take` finds no time for a point's ID, for the same reason.
- `quotes` can become a lens of the scripts, in `lenses.py`, and run after each turn.
- `workers` gives a scout a start that lies before its launch, the time of a message that it was given (03:39 for a launch at 04:02 on 23 December).

## The files here

**The marks of SCHEME.md take the place of the nine kinds and the six ties.** The pilot has shown that most of them hold, and that its proof on three queries has not passed. What was mended since stands in PILOT.md too; four unseen days were tried after it. The programs that make, join and ask the marks lie with the other scripts of the workbench, in `.claude/skills/coordinator/scripts/annotate/`:

- `instruction.py`: what a reader is told, for the first go over the talk and the later goes over the points.
- `marker.py`: asks the readers, checks their answers and writes the lenses `marks`, `names`, `episodes`, `extras`, `claims`, `again`, `topics`. It uses the ground, the check of quotes and the sessions of `reader.py`.
- `annotations.py`: joins what the steps of a reading have left into the form that is kept, one line for a message, and checks its numbers and pointers. The glosses, a reader's sentence on each point, go into a file beside it.
- `marks.py`: the queries: what is owed, what a yes covered, what became of each offer, what a worker needs of the talk, the way back, figures. Only a commit or the curator's own word closes a line. What is owed comes by matters, and what is only said to be done is counted.
- `annotate.py`: has readers mark the talk part after part, with a proof by script after each, and stores what is read.
- `blocks.py`: the texts, the ranges, the files of the lenses. `quotes.py`: the lens of quotes.
- `reader.py`: the text for a reader, its prompt, the sessions, the check, and the lenses of the first form of the marks. Its head says how to start it.

Here:

- `newest.json`: the settings for the newest third. `known.json`: what is known to have been owed on 19 and 24 December, for the proof.
- `check_forms.py`: whether two forms of the marks say the same. `proof-keys.json`: what was owed on five more days, written down by somebody who had read the talk.
- `pilot.py`, `pilot.json`: the pilot, step by step. `mended.json`: the readings after the mending.
- `test_marks.py`: all of these on an invented conversation, without a model.

Of the first form of the marks, the trial's:

- `points.py`: takes things out of the marks: by kind, by words, what is owed, the way back.
- `score.py`: holds a reading against marks that exist.
- `trial.json`, `whole.json`: the settings of the trial and of the whole.
- `test_reading.py`: the scripts on an invented conversation, without a model. Run it after each change.

The marks are the lenses `annotations` and `glosses` of the workbench. The files of the steps, and the lenses of the trial and the pilot, lie in `/tmp/claude-0/s/942566632896/scratchpad/reading-trial/`: programs that read them need `READING_BASE` set to it.
