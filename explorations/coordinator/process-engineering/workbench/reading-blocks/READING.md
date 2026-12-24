<!-- The one reading of the conversation, 2026-12-24: what a reader leaves behind so that no later study has to read the talk again. The four lenses with their lines (quotes, points, ties, episodes); the ten kinds and the six ties, each with where the word is borrowed, a real example and its nearest neighbour; what is not marked and why; how topics, open points, the two studies and the question on quotes follow from them; what the workbench still needs. TRIAL.md beside it is the trial. -->

# The one reading

## What it is for

Having every message read by a model is the dear part. So it is done once, and what it leaves is not an answer to a question but material for many. The reading belongs to the workbench. A study is one of its users.

Its parts, in the order in which they are made:

1. **Quotes,** by a script: which words of the curator's repeat a passage, and where that stands.
2. **Points,** by a reader: each separate thing that somebody asks, settles, proposes, promises, reports or finds wrong.
3. **Ties,** by the same reader in the same pass, helped by the quotes: what each point answers.
4. **Episodes,** again in the same pass: where the matter changes, and what came of it.

Everything else is made from these and from the lenses that scripts make, without the talk: topics, open points, the two studies, the memory.

A reader is a session without tools. It gets one part of the conversation and answers in lines. It quotes words. A script turns the quotes into places and refuses what does not fit.

## A pointer in place of a copy

A place is a range, `[a, b]`, in the text of one record: from character a up to b, counted from 0, b not included. A message never changes, so a range stays right. `blocks.py` says what the text of a record is, and its `place()` finds the range of quoted words.

A point has an ID: the message's own and a number, such as `3bad5e5c-a7c5.1`. The script numbers the points of a record in the order in which they stand. A search for the message's ID finds its points too.

51 records of the talk hold several messages that arrived together. The outputs of the workbench number those with ".1" and ".2" as well. In the lenses of this folder a number is always a point, and a range counts through the whole record.

## The lines

**quotes**, one line for each stretch that comes from one passage:

    {"id": "3bad5e5c-a7c5", "at": [0, 140], "how": "marked", "about": ["10646962-2024"], "about_at": [1712, 1849], "back": 4, "cuts": 0}

`how` is one of three: *marked*, lines after ">"; *in marks*, words between quotation marks; *same words*, neither, but five words or more in a row that a text of the coordinator's says too. `back` is how many texts of the coordinator's lie between, `cuts` how many parts began between. With an empty `about`, the marked words stand in no earlier message. `nearly` stands where only a share of the words fits.

**points**, one line for each; a message of the curator's that holds none has a line too, so that one can see it was read:

    {"id": "3bad5e5c-a7c5.1", "at": [310, 326], "kind": "decision", "says": "The curator approves rewriting the reading around the three building blocks and trying it.", "subject": "reading trial"}
    {"id": "ffa762a4-7d86", "kind": "none"}

`says` is for a reader who does not have the talk: it names the thing and mends the dictation. `subject` is free words, as in the index of a book.

**ties**, one line for each point, or two where it stands to two things:

    {"id": "3bad5e5c-a7c5.1", "tie": "accepts", "about": ["10646962-2024.4"], "about_at": [1712, 1763], "how": "quote"}
    {"id": "a718d051-d3b6.1", "tie": "opens", "about": []}

`about` is a point where one stands in the passage, else the record. `how` says whether a script found the source (*quote*) or the reader (*words*). Both have one form, so no later step has to ask how the curator pointed at a thing. Where the thing was said before the part, and no script found it, `about` is empty and `seek` holds words to search for.

**episodes**, one after the other without a gap:

    {"id": "12d9825a-89b4", "to": "46c3e9e8-f2f9", "subject": "probe session transcripts",
     "wanted": "The curator wanted to be sure the probe session's transcripts are kept and arriving on its own branch.",
     "done": "…", "came": "The probe session's transcripts arrived on GitHub, …", "open": "…"}

## The ten kinds

The kind says what the speaker does with the point. The list is one for both speakers. Who speaks is known from the record, so there is no kind of its own for what the coordinator took without asking, or for its own mistake.

The words come from three vocabularies that models know. **Dialogue acts** is ISO 24617-2, the standard for what people do with their sentences. **IBIS** records a discussion as issues, positions and arguments. **QOC** records a design as questions, options and criteria.

**question**: wants to know something, or to hear a view. "I don't understand" is one.
- From: question in all three; IBIS calls it an issue.
- "Is the backup process also documented with the process of how to add a new lens?" (6c058480-f0e1)
- Not a request: "Can you give it also to a fable" only looks like a question.

**request**: wants something done, changed or stopped, however politely.
- From: request and instruct, dialogue acts.
- "check its transcripts are arriving" (a2c5ba1f-4410)
- Not a criterion: a request is done once, a criterion goes on holding.

**proposal**: puts a way or an idea forward that is not settled.
- From: suggest and offer, dialogue acts; position, IBIS; option, QOC.
- "we need to get some kind of NLP vocabulary in place, I think" (1f009bb9-f887)
- Not a decision: whoever proposes leaves it to the other.

**decision**: settles something: a yes, a no, a go, a choice. Of the coordinator's, it is also what it did or takes without asking.
- From: accept and decline, dialogue acts; the option that is chosen, QOC.
- "Definitely, yes." (3bad5e5c-a7c5). The coordinator: "I took your 'This is the substrate' as that" (46217582-1c13)
- Not a promise: a promise says what will be done, a decision what holds.

**correction**: says that something said or done is wrong, or not what was asked for. One's own mistake is one too.
- From: correction and disagreement, dialogue acts, and there self-correction for one's own.
- "you took too much initiative here" (85ef4e17-5e70). The coordinator: "I should have waited for a clear yes" (dc7657a4-c4f8)
- Not an argument: that weighs what is not settled, a correction finds a fault in what was.

**criterion**: says what holds beyond this one case: a rule, a requirement, how to judge.
- From: criterion, QOC.
- "we need now to design these workflows so that their processing produces useful, reusable lenses" (882b9a2e-7f1e)
- Not a request, and not a decision, which settles one case.

**argument**: a reason, a doubt or an experience for or against something, without settling it.
- From: argument, IBIS and QOC.
- "But if we have a lens that stores those quotation linking back to the passage correctly, like the next mechanical step is enabled by that." (3bad5e5c-a7c5)
- Not a statement: an argument speaks for or against something.

**promise**: says what the speaker will do later.
- From: promise, dialogue acts.
- "I'll check that the first transcripts really arrive there" (3e5ccf6e-773d)
- Not a report: nothing has been done yet.

**report**: says that a piece of work was done, how far it is, or what came out of it.
- From: inform, dialogue acts. It is taken apart from statement because a report can be checked against a commit, and because the closing of an open point hangs on it.
- "The last backup reached GitHub at 14:50 your time" (46c3e9e8-f2f9)
- Not a statement, which says how something is.

**statement**: says how something is or how it works, and no other kind fits.
- From: inform and answer, dialogue acts.
- "I have it on Opus 5.6 high effort." (a718d051-d3b6)
- Not a report.

## The six ties

A tie says how a point stands to what was said before.

**answers**: gives what a question, a request or a promise was waiting for.
- From: the dependence of an answer on its question, dialogue acts; responds to, IBIS.
- "Yes, they're arriving." answers "Check the probe session's transcripts again" (46c3e9e8-f2f9 to 5758d274-7a38)
- Not accepts: "I'll do it" accepts a request, the result answers it.

**accepts**: says yes to it, or confirms it.
- From: agreement and accept, dialogue acts; supports, IBIS and QOC.
- "Definitely, yes." accepts two questions at once (3bad5e5c-a7c5 to 10646962-2024 and 32b2baa6-11b2)
- Not takes up: a yes has to be there in words.

**rejects**: says no to it, contradicts it, or finds it wrong.
- From: disagreement, correction and decline, dialogue acts; objects to, IBIS and QOC.
- "I dislike something about what you just said." rejects "The studies aren't, but what they find is" (882b9a2e-7f1e to 2fb25ecd-c70e)
- Not takes up: a doubt that asks for more is no no.

**takes up**: goes on from it without a yes or a no: asks about it, adds to it, does something with it.
- From: the dependence of feedback on what it is about, dialogue acts; questions and suggested by, IBIS.
- The question on the backup's documentation takes up "how prototypes and permanent lenses are backed up" (6c058480-f0e1 to 8ce0084f-6e37)
- Not answers.

**repeats**: the same person says or asks again what they had said before.
- From: none of the three has it among its main links. We need it: a thing said twice was not heard the first time, and a promise made twice is one promise.
- "Check the probe session's transcripts again" repeats "check its transcripts are arriving" (5758d274-7a38 to a2c5ba1f-4410)
- Not takes up, which brings something new.

**opens**: nothing before set it off.
- From: opening a topic, dialogue acts; a new issue, IBIS.
- "I have it on Opus 5.6 high effort." (a718d051-d3b6)
- Not a tie to something before the part: that has `seek`.

If two readers exchange two kinds or two ties too often, they become one (TRIAL.md). A kind can be split later, by reading the sentences and not the talk.

## Whose points, and how many

**The curator's: all of them.** Nobody can say today which will matter.

**The coordinator's: only what the curator could later hold it to.** What it asks, proposes, settles without asking, promises, says is done, admits; and for each question of the curator's the one statement that answers it. Its explanations are most of its characters. They are not lost: where the curator answers one, the tie leads to the passage, whether a point stands there or not.

## What is not marked, and why

- **The words themselves.** The range gives them.
- **Topics from a fixed list.** The list can only come out of the reading.
- **Whether a point is open.** That changes with every day. A script says it from the ties.
- **Who was at fault, how strong the words were, the tone.** Few points need it, one in ten perhaps. A cheap pass over those points can add it.
- **What the coordinator explains, and a gist of each of its texts.** The episode says what came of the work. If the trial shows that explanations cannot be found again, the gist is the first thing to add.
- **Not having understood.** It is a question, and the sentence says so.
- **Thanks, greetings, a bare sign.** The message has a line with the kind none.
- **What a block of work did.** The conversation has the descriptions of the calls.
- **Health, home, politics, other people.** Never.

## What follows from it

**Topics.** One strong model once gets all the subjects, a few thousand short terms with their counts, and groups them into a list in two levels, each term with one line of meaning. A script gives each point and each episode its topic, by its subject; what fits none goes to a cheap model in one batch. The lens `topics` stands on points and episodes, and the talk is not read again. The list is one file and grows by a line when new subjects come.

**Ties over the borders of parts.** A reader sees one part. A script has already led marked quotes over the border. What is left are the ties with `seek`, and promises that a later part keeps. For each, a script picks the points of the same topic from the parts around it, and a cheap model says which one it is, or none. It reads sentences, not the talk. Its lines have the form of a tie.

**Open points.** What can be open: a question, a request, a proposal, a promise, and a decision that the coordinator took by itself. A script gives each one of three states.
- *Open:* no tie leads to it but repeats and takes up.
- *Said to be done:* the coordinator answers it or reports it, and nothing else shows it.
- *Closed:* the answering point's record names a commit, by the lens `commits`; or the curator accepts it, or goes on from the answer to a question without rejecting it or asking again; or the curator takes the point back.

A point that repeats another shares its state, so the chain shows how often a thing came back. When somebody handles an open point later, a line is added and none is changed: a tie of the form above from the message that handles it, with `commit` where there is one. Those lines go into a lens of their own, `closings`, so that a new reading does not lose them. So the next check of promises gets the open points and the new parts only.

**The study of the mistakes** starts from the points that are corrections of the curator's and from every tie that rejects. The tie leads to the line where the coordinator went wrong, the lens `files` to what it had in hand, the conversation to how full its context was. A tie that repeats shows what had been said before. Left for the study: the sorting into kinds, the causes, the turns where nothing went wrong, the page.

**The study of how the curator decides** starts from their questions, criteria, arguments and decisions, in the order of an episode. Each has its tie to what set it off. The questions and criteria between a proposal and its yes or no are what made it stand or fall. Left for the study: the text, the test with parts kept back, the page. Whoever guesses in the test gets the talk up to the message and no lens of that part.

**The question on quotes from before a compaction.** `quotes` with `cuts` above 0 are the cases. The conversation's calls and the lens `files` say what the coordinator did before it answered. A tie that rejects the answer says whether it went well. None of it needs a model.

**The memory of the project** is written from topics, episodes and decisions.

## What the script of the quotes finds

Over the whole talk, in 15 seconds (2026-12-24): 957 messages with a quote, 1,269 quotes.

- **Marked: 837,** and 744 of them with their source. Held against the ties that were made by hand in the study of the spirals: 126 of 129 lead to the same text.
- **Without a mark: 386, in 258 messages.** These are mostly passages that the curator read out while dictating. In a sample of 40, three were chance. So a script can do more for dictation than we had thought.
- **In the curator's own words:** of 70 that the hand had tied and called near, the script finds 16. The others are the reader's work.
- **From before a compaction: 101 messages.** The first sketch had 54. With the mark there are 71, and 30 more were read out.

Why the first sketch left 93 messages without a source: it looked at one quoted line of each message, for its words in one piece, and only in the coordinator's texts. 20 of the 93 have a source now: the curator had left something out with "…", had changed a word, or had quoted a message of their own. The other 73 quote what no message says.

Why 93 single quotes still have no source: 44 stand in a file of the repository of that day, a report, a skill, the README or the ledger, which the curator had read on GitHub. 46 stand neither in the talk nor in a file: as far as one can see, they come from another session, a worker's brief, the notices of the app or the specification. Three are one or two words long. For those from files a further step could name the file, by a search in the commit of that hour.

## What the workbench still needs

These are for whoever takes the lenses over; nothing of it is changed here.

- `--put` and `--check` refuse the ID of a point, since it is no row of the conversation. They should cut the number off.
- `--take` finds no time for a point's ID, for the same reason.
- A point's words should be printable from its range, by `--take points`.
- `quotes` can become a lens of the scripts, in `lenses.py`, and run after each turn. It reads everything in 15 seconds; for one new message it needs only the texts before it.

## The files here

- `blocks.py`: the texts, the ranges, the files of the lenses.
- `quotes.py`: the lens of quotes.
- `reader.py`: the text for a reader, its prompt, the sessions, the check, the three lenses. Its head says how to start it.
- `score.py`: holds a reading against marks that exist.
- `trial.json`, `trial-haiku.json`: the settings of the trial. TRIAL.md says what it is to show.
- `test_reading.py`: the scripts on an invented conversation. Run it after each change.

The lenses lie on trial in `/tmp/claude-0/s/942566632896/scratchpad/reading-trial/` until the coordinator takes them over.
