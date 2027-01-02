<!-- What the workbench for process engineering has to do: the curator's requirements, written from their own messages of 2026-12-24, 06:43 to 14:06 UTC, in plain words to be read or listened to. First the whole in three stages, word for word as it was settled, then the ideas behind it as the coordinator reads them, then the requirements under the stage where they belong, then what holds for all stages, what stands today, and what is not decided. "You" is the curator. This text overrules evidence/requirements-list.md, the older numbered list for the builders. The earlier studies are in STUDIES.md. -->

# The workbench: requirements

The workbench is one base for every study of how we work. A study starts on it at once, and nobody invents the same scripts again. It is also the ground on which a memory of the project can grow.

## The whole in three stages

1. **Filter.** A script takes a transcript, drops what we don't need and splits it at the compactions. The fields stay those of the transcript. The result is the conversation, kept on disk as a cache, which can be made again at any time.
2. **Lenses.** Tools go over the conversation and store what they find in files of their own, one folder for each lens, tied to the conversation by the IDs. A script makes some of them, a model makes others. A lens can be built on other lenses.
3. **Outputs.** Scripts join the conversation and the lenses into something useful: an answer to a question, a page, the shares for a study's readers, the older parts of our talk that belong to what we are talking about now. An output is not stored, unless it is a report.

Each stage reads only what the stages before it wrote, and changes nothing there.

## The ideas behind it

This is how the coordinator reads your words. Correct it where it is wrong.

1. **The context decides how well the coordinator thinks.** It is scarce, and it fills with garbage. So we must see what was in it, bring the right things in, and keep the rest out.
2. **Compression in levels.** You want neither everything nor a summary. You want a short form that puts one in the right frame of mind, with a way down from it to every detail.
3. **Evidence in place of the coordinator's story.** Its account of itself has been wrong too often. What it did, what it knew and what it cost must come from the data.
4. **Read once, and keep what was found.** Each study dug through the same transcripts again. What one reader finds must be there for the next.
5. **Our practices are engineering.** We try something, measure whether it helped, and keep it or drop it.
6. **You hold the reins with less effort.** Nothing you said gets lost, nothing is decided behind your back, and the questions that you always ask are answered before a thing reaches you.

## Stage one: the filter

**1. The raw transcripts lie at the bottom.** They never change.

**2. The conversation is a filter over them, and nothing more.** It is mechanical: a script drops, cuts and splits. It judges nothing, and it looks nothing up. We only cache its answer on disk. So the files can be deleted at any time and come back the same. The same raw files always give the same bytes.

**3. It keeps your words and the coordinator's, whole.** That is what the conversation is. Your comments on a page are your words too, so they are in it.

**4. Of the work between two messages, it keeps what each call was for.** That is the description that the coordinator wrote, and the few inputs that say what the call touched, such as a file's name. It also keeps that a call failed. No command stays, no text of a file, and nothing that a tool printed.

**5. A compaction is just an event in it.** Its summary is left out. So is everything else that the harness wrote: notices, reminders, the workers' reports.

**6. The tokens stay, once for each answer.** From them, one can work out how full the context was at any moment.

**7. The lines have the structure of the transcript.** We only leave fields out. We never write the same thing again under another name. So a query that was written for a transcript works here too. Two small things are added, because no field of the transcript tells them: when a message was sent that had to wait, and which part came before, where the transcript doesn't say it.

**8. Whoever needs more goes to the full transcript.** The ID in each line leads there. The point of the filter is the relevant part, not everything.

**9. One session is one input, however it is stored.** A long transcript lies in pieces, and of the main session there are three older copies that overlap. The script joins them all in order and takes each record once. Then it splits.

**10. It is split where context was lost,** at a start, a clear or a compaction, and not by days. Each part is a file. Its name holds the ID of the session, then how the part opened, then the first twelve digits of the ID of the record that opened it.

**11. Each part leads to the one before it.** A compaction names the last record before the cut. Where the transcript names none, as after a clear, the script takes the last record that stands before, and marks that it found it.

**12. The files carry the dates of the talk.** A file is created at the time of its first record and changed at the time of its last. On this machine only the second date can be set, so the files are also written oldest first. No extra file is needed for the order. The first line of each file gives it.

**13. The place of a thing is its ID,** the one that the transcript itself gives to each record, the coordinator's, yours and the workers'. We write its first twelve digits, so that a search finds the same record everywhere. We make up no numbers of our own. The time stands beside it, to find a place and to sort, but it is no reference, since several records can have the same time.

## Stage two: the lenses

**14. A lens is a folder of its own beside the conversation, never in it.** In every folder, the same part has the same file name. The lines are tied to the conversation by the IDs.

**15. A lens says what it is built on,** in its first line: which lenses, in which state, and by which script or model it was made. So one knows when it must be made again. While a part still grows, the line says so, and the state is written down when the part ends.

**16. A study adds a folder and changes none.** It takes the lenses that it needs, and the next study can build on its own. This is what makes the workbench a base.

**17. A new lens is on trial.** It lies on this machine only, and the backup ignores it. If it proves useful, one line in a list makes it permanent, and from then on it is backed up with the transcripts.

**18. The link from files to contexts is a lens.** It goes through the commands in the full transcript and picks out only the moments when the text of a file came into the context: which file, in which version, which lines, and how it came. It works from a moment to all that was in hand, and from a file to every context that held it. Where a program opened files by itself, no command shows them, and the lens has no line. The call and its description stand in the conversation. What the conversation tells already, such as the time of a call, the lens does not say again.

**19. The commits that we name are a lens.** You and the coordinator name the commits that matter: those of a landed branch, and in the archaeology those of the original team. A script takes them out of the messages, checks each against git and keeps its full ID. So the talk has references to snapshots of the repository, and from a commit one finds the talk about it.

**20. Which run was which batch, and what each worker spent, are lenses too.** All spending is counted, also what the workers of workers spend. A worker gets its line when it ends, and one more each time that it was sent on and ended again.

**21. Episodes.** Inside a part, the talk is split where the work changes. A few lines say what was wanted, what was done, what came out and what stayed open.

**22. A topic map joins the episodes.** It says what each is about, which earlier one it goes on from, and what it overturned. A cheap worker makes it, with one fixed vocabulary. So all places on a topic can be found without guessing which words were used.
*Met when* it finds the answers to 28 real questions of the past. For 25 of them the answer existed when the question was asked.
*Worked out since:* the topics as chains of episodes, the arcs, with requirements of their own (`arcs/DESIGN.md`, 2 January 2027, a proposal).

**23. At the top is a dense memory of the project.** Your example is the memory that the Claude app keeps on you: a few lines that put a new session into the right frame. From each level, one step leads to the level below, down to the raw transcript.
*Met when* a fresh session that reads only this asks the right questions.

## Stage three: the outputs

**24. A tool prints just the conversation,** to read or to listen to, whole or for a stretch of time, with the work between or without it. It also makes a page of a part, to read on the phone, when you ask for one. Pages are not stored.

**25. A tool lists the parts in their order:** when each began and ended, how it opened, and how full the context was before.

**26. Any number at any moment takes one call:** how full the context was, what filled it, how many tokens were written, how many turns since the compaction. What was measured is stored, and a script computes the rest.

**27. One can follow a piece of knowledge.** When was it found, when was it written down, when did it get its line in the index, who read it, and was it used? So a mistake falls into one of four cases:

- The coordinator had the right text in its context and did not use it.
- The index would have led to it, and nobody searched the index.
- It stood in the repository, and nothing led to it.
- Nobody knew it yet.

**28. A practice can be measured, before it and after it.** Did the clones save context since we have them? Does the new hook change anything? Is a tool better than scripts made on the spot?

**29. Older conversation comes to the current one.** The map gives the older parts on a topic. A cheap model sets them beside what we are talking about and drops what does not matter. A clone of the coordinator thinks with this richer context, and only its short answer comes back.

**For you, while we talk:**

**30. Where did this start?** When you are in a wall of text, you get the place where the thread began, and which of your points never got an answer.

**31. What did I say about it?** You think aloud while you do other things. Your ideas are collected in your words, apart from your decisions, and you don't have to repeat them.

**32. What was put off, and what was decided without me?** Each "this comes back to you" and each default stands there with what became of it.

**33. What is open, and what hangs on what?** The outstanding work stands with its dependencies and with what speaks for and against each piece, for the middle and the long term.

**For a study:**

About 40 earlier studies are the cases that the design is judged by. Two are waiting: why the coordinator's mistakes come back although a rule exists, and which questions you ask and how you weigh.

**34. A study can be split among many cheap readers at once.** A share holds all that a reader needs. It leaves out what would sway the reader: the date, the model, the coordinator's explanations and what others found.

**35. A pilot comes first,** at places where we know the mistakes or your decisions. It sets the model and the effort, and shows the cost, before the long run.

**36. A study ends in a change.** What it found goes into the skill, the points that it settles leave the held list, and later one measures whether it helped.

## What holds for all three

**37. The order is: build, then the pilots, then the rest.** No pilot starts before everything that you asked for is in, and before the filter has passed its tests.

**38. It is built for the size of this project.** That is 9 GB of transcripts, some 250 contexts, 4,800 messages of yours and 5,700 transcripts of workers, and it grows each day. One reading of the whole conversation by a model costs about 5 million tokens. So a script does all that a script can, and a model reads a thing once.

**39. It rests on the skills that we have.** The scripts are part of the coordinator skill and are described there, so that you don't have to remind anybody of them.

**40. It is kept beside the transcripts,** on the branch of the backup and not on `main`, and public as they are: the conversation, and the lenses that are permanent. A script could make them again, but a search is faster, and a new container has them at once.

**41. The conversation grows with each turn.** The hook that backs up the transcripts then also adds the last turn to the conversation and to the permanent lenses of a script. It writes no file again. It looks at what was written last, finds that place in the transcript, and appends what came since. Only if a line that stands there is no longer right does it make that one part anew, and it says so. A lens that a model makes is never made in the hook. If this step fails, the backup of the transcripts does not notice.

**42. No route is closed.** It is files now, and a database can be filled from them. A second session writes to a branch of its own, and the two can be searched together or apart. Files for the workers' own talk come later.

## What stands today

- **Built and tested:** the filter with all its points, the way that lenses are stored, put on trial and checked, the four lenses of a script (files, commits, runs, workers), the step that appends each turn, and the outputs from 24 to 27, with the shares for readers.
- **Built as an index, and no lens:** the way of a piece of information from you over the coordinator to the workers and back: who first wrote a sentence, on whose order, what a worker had in hand, and who read it. It lies on this machine alone, and one command makes it anew from the transcripts and git (`DESIGN.md`, section 6).
- **Switched on:** the step in the hook. It has been broken on purpose, and the backup went on.
- **In part:** from a moment, the tool says how near a piece of knowledge was. When it was found, and when it got its line in the index, one still looks up in git.
- **Not built:** the episodes, the topic map and the memory, the way back into the context, and all that is for you while we talk.
- **Tried:** the pilots of two studies have run on it (`failures/PILOT.md`, `understudy/PILOT.md`). No whole study has.

## Not decided

- Who splits the talk into episodes, and by which sign.
- Where the fixed vocabulary of the topic map comes from, and who keeps it.
- How long the memory at the top may be.
- Which of the four things for you, while we talk, comes first.
- Whether the open work belongs to the workbench or only uses it.
