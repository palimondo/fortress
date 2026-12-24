<!-- What the workbench for process engineering has to do: the curator's requirements, written from their own messages of 2026-12-24, 06:43 to 12:0x UTC, in plain words to be read or listened to. First the six ideas behind them, as the coordinator reads them, then the requirements in the order of these ideas, then what is built and what is not decided. "You" is the curator. The numbered list for the builders, W-1 to W-34, with tests and sources, is evidence/requirements-list.md; the earlier studies are in STUDIES.md. -->

# The workbench: requirements

The workbench is one base for every study of how we work. A study starts on it at once, and nobody invents the same scripts again. It is also the ground on which a memory of the project can grow.

## The ideas behind it

This is how the coordinator reads your words. Correct it where it is wrong.

1. **The context decides how well the coordinator thinks.** It is scarce, and it fills with garbage. So we must see what was in it, bring the right things in, and keep the rest out.
2. **Compression in levels.** You don't want everything or a summary. You want a short form that puts one in the right frame of mind, with a way down from it to every detail.
3. **Evidence in place of the coordinator's story.** Its account of itself has been wrong too often. What it did, what it knew and what it cost must come from the data.
4. **Read once, and keep what was found.** Each study dug through the same transcripts again. What one reader finds must be there for the next.
5. **Our practices are engineering.** We try something, measure whether it helped, and keep it or drop it.
6. **You hold the reins with less effort.** Nothing you said gets lost, nothing is decided behind your back, and the questions that you always ask are answered before a thing reaches you.

## The levels

**1. At the bottom are the raw transcripts.** They never change.

**2. Above them is the clean conversation.** It is JSONL like the transcripts, only filtered, so that everything that works on a transcript works here too. One line holds one message, whole and unchanged, or one stretch of work.

**3. The work between two messages is kept in short form.** It says how many calls there were, with which tools, how long they took, and what each was for. The output of tools is left out.

**4. It is split where context was lost,** at a start, a clear or a compaction, and not by days. Each part is a file, and its name says so (9). Inside a context, it is split where the work changes.

**5. Such a piece of work is an episode.** A few lines say what was wanted, what was done, what came out and what stayed open.

**6. A topic map joins the episodes.** It says what each is about, which earlier one it goes on from, and what it overturned. A cheap worker makes it, with one fixed vocabulary. So all places on a topic can be found without guessing which words were used.
*Met when* it finds the answers to 28 real questions of the past. For 25 of them the answer existed when the question was asked.

**7. At the top is a dense memory of the project.** Your example is the memory that the Claude app keeps on you: a few lines that put a new session into the right frame.
*Met when* a fresh session that reads only this asks the right questions.

**8. From each level, one step leads to the level below,** down to the raw transcript. The reference is the ID that the transcript itself gives to each record, the coordinator's, yours and the workers'. We make up no numbers of our own. The time stands beside it, to find a place and to sort, but it is no reference, since several records can have the same time.

## The lenses

**9. A lens is a step that runs over the transcript or the conversation and stores what it found, tied by ID, in files of its own.** They lie beside the conversation, never in it.

Beside the folder of the raw transcripts lies a folder for the workbench. In it, each lens has a folder: `conversation`, `calls`, `tokens`, `files`, and later `episodes`, `topics`, `failures` and so on. The conversation is the first of them.

**In every folder the same part of a transcript has the same file name:**

- `GUID.start.jsonl`: from the start of the transcript to its first compaction.
- `GUID.comp-6359723c-6400.jsonl`: from this compaction to the next.
- `GUID.clear-c9df225a-c3e8.jsonl`: the same after a clear.

GUID is the transcript's, whole. The word between the dots says that a new part begins and how, so that nobody confuses the two IDs. After it stand the first twelve digits of the ID of the compaction's own record, which opens the part.

- **They join by name and by ID.** The same name in two folders is the same part. In each line, the ID of the record says which place it is about.
- **Each part names the one before it.** The compaction's record holds the ID of the last record before the cut. This ID stands in the first line of the file, and not in the name.
- **A lens says what it is built on,** in its first line: which lenses, in which state, and by which script or model it was made. So one knows when it must be made again.
- **A study adds a folder and changes none.** It takes the lenses that it needs, and the next study can build on its own. This is what makes the workbench a base.

Files for the workers come later.

**10. The link from files to contexts is a lens.** One line says which file, in which version, whole or in part, came into which context, at which place, and how: read, loaded as a skill, found by a search, or given. It works from a moment to all that was in hand, and from a file to every context that held it.

**11. With it, one can follow a piece of knowledge.** When was it found, when was it written down, when did it get its line in the index, who read it, and was it used? So a mistake falls into one of four cases:

- The coordinator had the right text in its context and did not use it.
- The index would have led to it, and nobody searched the index.
- It stood in the repository, and nothing led to it.
- Nobody knew it yet.

## The numbers

**12. Any number at any moment takes one call:** how full the context was, what filled it, how many tokens were written, how many turns since the compaction. What was measured is stored, and a script computes the rest.

**13. All spending is counted, also what the workers of workers spend.**

**14. A practice can be measured, before it and after it.** Did the copies save context since we have them? Does the new hook change anything? Is a tool better than scripts made on the spot?

## The way back into the context

**15. Older conversation comes to the current one.** The map gives the older parts on a topic. A cheap model sets them beside what we are talking about and drops what does not matter. A copy of the coordinator thinks with this richer context, and only its short answer comes back.

## For you, while we talk

**16. Where did this start?** When you are in a wall of text, you get the place where the thread began, and which of your points never got an answer.

**17. What did I say about it?** You think aloud while you do other things. Your ideas are collected in your words, apart from your decisions, and you don't have to repeat them.

**18. What was put off, and what was decided without me?** Each "this comes back to you" and each default stands there with what became of it.

**19. What is open, and what hangs on what?** The outstanding work stands with its dependencies and with what speaks for and against each piece, for the middle and the long term.

## The studies

About 40 earlier studies are the cases that the design is judged by. Two are waiting: why the coordinator's mistakes come back although a rule exists, and which questions you ask and how you weigh.

**20. A study can be split among many cheap readers at once.** A share holds all that a reader needs. It leaves out what would sway the reader: the date, the model, the coordinator's explanations and what others found.

**21. A pilot comes first,** at places where we know the mistakes or your decisions. It sets the model and the effort, and shows the cost, before the long run.

**22. A study ends in a change.** What it found goes into the skill, the points that it settles leave the held list, and later one measures whether it helped.

## How it is built

**23. For the size of this project.** That is 9 GB of transcripts, some 250 contexts, 4,700 messages of yours and 5,600 transcripts of workers, and it grows each day. One reading of the whole conversation by a model costs about 5 million tokens. So a script does all that a script can, and a model reads a thing once.

**24. On the skills that we have.** The script is part of the coordinator skill and is described there, so that you don't have to remind anybody of it.

**25. Kept beside the transcripts,** on the branch of the backup and not on `main`, all lenses too, and public as they are. It is a cache: a script could make it again, but a search is faster, and a new container has it at once. It follows each turn by itself.

**26. No route is closed.** It is files now, and a database can be filled from them. A second session writes to a branch of its own, and the two can be searched together or apart.

## What stands today

- **Built:** the clean conversation with the work in it (1 to 4, without the split where the work changes), the IDs that lead to the raw transcript, the numbers (12, 13), and the shares for readers (20). Point 25 is built too, but the step that follows each turn is not switched on.
- **Built otherwise than asked:** the files (9). The folders are there, for the conversation, the calls and the workers. The names in them start with a time and shorten the GUID, and nothing in them says that a compaction opened the part. The numbers of the answers lie among the calls, and there is no folder for a study.
- **Built in part:** 10 and 11. The calls hold which file was read where, and a script works out what was in hand at a moment. The lens itself is not made.
- **Not built:** the episodes, the topic map and the memory (5 to 7), the way back into the context (15), and all that is for you while we talk (16 to 19).
- **Not tried:** no study has run on it. Two readers have tried one short part.

## Not decided

- What comes first on this base: the two studies, or the episodes and the topic map. The coordinator had put the map after the studies.
- Whether the open work (18 and 19) belongs to the workbench or only uses it.
