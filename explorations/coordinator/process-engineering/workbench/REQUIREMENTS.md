<!-- What the workbench for process engineering has to do: the curator's requirements of the morning of 2026-12-24, written from their own messages, 06:50 to 10:27 UTC, in plain words to be read or listened to. For each: what it is for, how one sees that it is met, and at the end what is built and what is not decided. "You" is the curator. The numbered list for the builders, W-1 to W-34, with tests and sources, is evidence/requirements-list.md; the earlier studies are in STUDIES.md. -->

# The workbench: requirements

The workbench is one base for every study of how we work. A study starts on it at once, and nobody writes the same scripts again. So far each study made its own: 59 scripts read the transcripts, and at least six of them make the same clean conversation.

It is built in layers. At the bottom are the raw transcripts, which never change. On them lies the clean conversation, made by a script. On that lie lenses: which files each context held, what a study found, and later which topic each part is about.

## The clean conversation

**1. It holds what was said, and what was done in between.** The output of tools is left out. Between two messages stands the work: how many calls, with which tools, how long, and what each was for, in the words written at that time.
*Met when* somebody who reads only this can tell what was done.

**2. It is JSONL, like the transcripts, only filtered.** One line holds one message, or one stretch of work. So everything that works on a transcript works here too: grep, jq, scrolling by line. The numbers stand in the same form, one line for each answer, each call and each worker. The page to read or listen to is made from it by a script.

**3. It is split where context was lost.** One file goes from a start, a clear or a compaction to the next. Days don't matter. Of a compaction's summary only the identifier stays.

**4. From every place, one step leads to the raw transcript.** Each message and each stretch of work has its time and a name that never changes.
*Met when* one command shows the raw record of any place you pick.

**5. It is kept, and not made anew each time.** It is a cache, as in your BookMinder. It lies beside the transcripts, public as they are, and follows each turn by itself. A new container or a second session has it at once.

## The numbers

**6. Any number at any moment takes one call.** For example: how full the context was, how many tokens were written, how many turns since the compaction. What was measured is stored, and a script computes the rest.

**7. All spending is counted, also what workers of workers spend.** This morning the coordinator named just under one million tokens for three designers. They had started 24 workers of their own, and the true number was 6.8 million.
*Met when* the data answer your questions about the copies in a few calls: did they save context, and where was one due?

## The lenses

**8. What is known about the conversation lies over it as a lens.** A lens is JSONL too: one line for each mark, with the name of the place that it marks. It never changes the text. Several lenses can lie on each other. One can be removed or made again, and the rest stays. A script makes some lenses, a study makes others.

**9. The link from files to contexts is a lens.** One line says: this file, in this version, whole or in part, came into this context at this place, and by which way: read, loaded as a skill, found by a search, or given. A script makes it from the calls. It works in both directions: from a moment to all that was in hand, and from a file to every context that held it. With the repository as it was then beside it, a study can tell four cases apart:

- The coordinator had the right text in its context and did not apply it.
- The index would have led to it, and nobody searched the index.
- It stood in the repository, and nothing led to it.
- Nobody knew it yet.

*Met when* it sorts the case of 23 December, where the coordinator called the equals sign open hours after its answer had landed.

**10. A topic map is a lens above these.** It says which topic a part is about, which earlier part it goes on from, and what it overturned. A cheap worker makes it, with one fixed vocabulary, so that a thing always has the same name. Then all places on a topic can be found by a look at the map, without guessing which words were used.
*Met when* it finds the answers to 28 real questions of the past. For 25 of them the answer existed when the question was asked.

## The memory

**11. Older conversation comes to the current one.** The map gives the older parts on a topic. A cheap model sets them beside what we are talking about now and drops what does not matter. A copy of the coordinator thinks with that, and brings back a short message.

**12. A dense memory of the project grows out of it.** Your example is the memory that the Claude app keeps on you: a few lines that put a new session into the right frame of mind.

**13. Open work does not get lost.** Each point stands with its state, with what it depends on and what speaks for and against it, so that we can plan for the middle and the long term.

## The studies that it must serve

Every earlier study is a case that the design is judged by. There are about 40. These four ask the most of it:

- **The coordinator's mistakes.** Why do they come back although a rule exists? This needs the moment before each mistake, what was in hand, and the good cases beside the bad ones.
- **How you weigh things.** Which questions do you ask, and what makes a way fall? The coordinator should do that work before a thing reaches you. This needs moments that were kept back, to test whether the answer is right.
- **Your wall of text spiral.** Where did a thread begin, how far back must you scroll, and which of your points never got an answer? This needs the passage that each of your messages answers, and when you read it.
- **The copies.** Do they save context, and where was one due?

**Each study runs a pilot first,** at places where we already know the mistakes or your decisions. The pilot sets the model and the effort before the long run.

## How it is built

- **On the skills that we have.** The script is part of the coordinator skill and is described there, so that you don't have to remind anybody of it.
- **No route is closed.** It is JSONL files now. A database can be filled from them later.
- **Two sessions fit in.** The main one and one for prototypes each write to a branch of their own.

## What stands today

- **Built:** 1 to 8. The step that follows each turn is not switched on yet. The first lens is made: which run belongs to which batch.
- **Built in part:** 9. The calls hold which file was read where, and the script works out from them what was in hand at a moment. The lens itself, with the way from a file to its contexts, is not made. Whether the index would have led there is still looked up by hand.
- **Not built:** 10 to 13, the map and the memory.
- **Tried by readers:** one short part of the conversation, by two of them. No study has run on it yet.

## Not decided

- What comes first on the finished base: the two studies, or the topic map. The coordinator had put the map after the studies.
- Whether the open work, point 13, belongs to the workbench or only uses it.
- Whether the conversations of two sessions are searched together or apart.
