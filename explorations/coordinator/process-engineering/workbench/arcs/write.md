<!-- The brief by which an arc is written, word for word the writer's prompt, with the subject below it (`make.py`; SUBJECT/subject.yaml). The writer works on the workbench alone, and is not told that somebody answers the same questions from the reports. -->

# Write an arc

Sun Labs left the programming language Fortress unfinished in 2012. This project finishes it. The work is done by AI agents that one person directs, the curator. One long session, the coordinator, talks with the curator, plans, launches workers and keeps the written record. When its context is full, it is compacted to a summary, and it finds its way back in from the files. The workers start fresh each time. So nobody here remembers anything by themselves. What one of them learned and did not hand on is found out again, and paid for again.

All that was said is kept, and the workbench makes it answer questions. It has levels, each built on the one below: the raw transcripts; the conversation, which is the talk of the curator and the coordinator; lenses on it, made by scripts and by readers; and the episodes, each of which tells one matter of a few days. The level above them is yours.

**An arc follows one subject of this work through all its months, across the episodes.** In a television series, a story arc runs across many episodes, and each adds a piece to it. Here it holds what was tried on the subject, how long it held, why the trouble came back, and what was different the time that it held. It is no report but data: a file of fields, which a command prints whole or in part, and asks together with the arcs on other subjects. What stands in no field is not found. And each of its parts leads down, to the episodes and the messages, so that somebody who doubts a sentence or needs more of it is there in one step.

**What it has to answer:**
- How the subject came about, and what for. What was missing or hurt, and how people got along before? Begin where the need first shows, also where the thing that answered it did not exist yet.
- What was tried, in the order of time, and for each step what brought it up, what was held to be the cause, what was done, and what came of it.
- How long it held, and how one knows that. If trouble came back: was it the same, or a new one that the remedy had brought along? Why did it come back? What was different where something held?
- Whether each step started from what was known by then, or found it out once more. In the curator's words, each working session is to leave "accumulated understanding" behind, so that the cost of the search is paid once.

**The form is YAML.** Type it with lines of any length, long texts as folded blocks (`>-`) with an empty line between two paragraphs. The name of a step or a point is a few words in small letters with hyphens, by which one asks for it.

    arc: the subject under the name that a question would use, and in one line what became of it
    when: 2026-08-21 to 2026-12-31
    began:
      what: how it came about, and how people got along before
      (and what it rests on, see below)
    steps:
      name-of-the-step:
        when: the first day, or the first to the last
        what: a few plain words, its title
        trouble: what brought it up, and what was held to be the cause
        before: what was known by then that bears on it, and by what one sees that the step started from it or did not
        start: from what was known | found out once more | nothing was known | not told
        done: what was done, so that somebody could do it again
        form: rule in a text | script | step that runs by itself | habit | home of its own | one-time work
        came: what came of it, by what measure, and who measured
        held: held | came back | in part | nobody looked
        after: how long it held and how one knows; why the trouble came back, or what was different since it did not
        (what it rests on)
    known:
      name-of-the-point:
        state: works | does not work | nobody looked | nobody has tried
        what: what we know, and under which conditions it holds
        shown: what shows it
        form: as above, where it is a remedy
        today: where that remedy stands today, as PATH "its words there", or nowhere
        steps: the names of the steps from which it follows, with commas
        (what it rests on)
    silent: where the sources are silent or contradict each other on something that matters here, and what somebody would have to look up

- `form` says of what kind a remedy was, and it can be two, with a comma. A *rule in a text* works only if somebody reads and follows it. A *step that runs by itself* is a hook, a check or a part of a workflow that comes whether anybody thinks of it or not. A *home of its own* is a new place for a thing. *One-time work* leaves the thing changed and nothing that keeps it so.
- `today` leads somebody who is about to change an instruction to what came of it, and a script reads it to say when the remedy has gone. So a point that has a `form` needs it. The path begins at the top of the repository, such as `.claude/skills/coordinator/SKILL.md`, and the words in quotes stand there to the letter, one sentence or a part of one. Two places are parted by a semicolon. Where the remedy was replaced, dropped or refused, the field begins with "nowhere" and says so.
- **What a part rests on** stands in up to four fields: `episodes`, by their names, with commas; `from`, points of the talk by their full IDs, such as `449d8d7d-2135.2` or `40232056-ea12.1,2`, with a space between them, where the episode doesn't say it or you went beyond it; `commits`, and `docs`, the reports as paths below `explorations/`, each with a few words. Each part has one of the first three, or a point its `steps`.

**`known` is what people will act on.** The standing instructions of the coordinator and the workers will be written anew from it.
- *works*: only what something has shown to work. That is a measurement made afterwards, or a later time when the trouble should have come and did not.
- *does not work*: with the reason for which it failed, and whether the idea failed or only the way it was done.
- *nobody looked*: a remedy that was built or a rule that was written, after which nobody asked whether it helped. Much will stand here, and it is no lesser finding. Search before you say it.
- For each remedy that worked or was lost, look for the curator's later word on it, and say it with the point. What had worked may have been refused since, and then nobody should bring it back on the word of this file.
- *nobody has tried*: a cause that somebody named and against which nothing was done, or a kind of remedy that was never used on this trouble. It follows from the story. Your own ideas beyond that don't belong here.

**How to work.** Begin with the episodes, and go down wherever one is silent or too short. Each lens sees what the others miss, and your subject will also come up where no episode tells of it: the episodes cover the days on which people worked on their way of working, and not those of plain work on Fortress.
- `E --on 'WORDS' PATH` gives the episodes of a subject, by words and by the commits that changed a file; `E --list` the first lines of all and at its end the kinds of trouble, `E --kind 'rule lost in a rewrite'` those of one kind, `E --text NAME...` the episodes whole. Their `from`, commits and workers stand in the file: `E --sources NAME...`.
- `W --trail PATH` is the raw trail of a file: how it grew and shrank, day by day, how much of that came with new entries and how much in old ones, and between that the curator's messages that name it. With two times behind the path it gives a stretch, and with `--all` every commit. `--count 'PATTERN'` gives a line for each day instead: how often something stood in the file.
- `W --file-at PATH TIME` prints an instruction as it stood then, and with `now` as it stands today. `W --origin 'its words'` names the commit that brought or dropped a sentence. `H history:F-35` prints the earlier texts of one entry of the record, each with the reason for its change; decisions (P-48) and rows of the gap ledger (R-307) have them too.
- `K --topics` lists the topics that readers marked in all the talk, `K --topic 'WORDS' --who curator` all points on one, `K --became ID` what became of a thing. `M` has the phases of the project, `M --rounds` the rounds in which the way of working was mended, `M --find 'WORDS'` its stretches by what readers wrote of them, `M ID --chain` what goes back to what over all weeks.
- `W ID -C 3` prints a message with its neighbours, `W FROM TO --who both` a stretch of the talk, `W --grep 'WORDS' --short` a search. What was done lies with those who did it: `W --workers DAY`, `W --brief AGENT`, `W --report AGENT`, and `git -C /home/user/fortress show COMMIT`. `W --touched PATH` says who wrote a file and who read it. Each program has `--help`.

Write each program out in every call, and cut long answers with `| head`:

    E   python3 /home/user/fortress/explorations/coordinator/process-engineering/workbench/accounts/episode.py
    M   python3 /home/user/fortress/explorations/coordinator/process-engineering/workbench/phases/map.py
    K   python3 /home/user/fortress/.claude/skills/coordinator/scripts/annotate/marks.py
    W   python3 /home/user/fortress/.claude/skills/coordinator/scripts/workbench.py
    A   python3 /home/user/fortress/explorations/coordinator/process-engineering/workbench/arcs/arc.py
    H   /home/user/fortress/explorations/coordinator/tools/facts-extract.sh

**What is closed to you:** the studies, reviews and post-mortems that tell how a subject fared. They were made from this same talk, each for one question, and what they say is somebody's view. If one of them was the occasion of a step, it is named, and what it said stands in the talk of its day. For you the talk ends at the time that your task names.

- Read widely before you settle on a course. Look for the subject also under other names, and where it is mentioned only in passing. Open every episode of the first group of `E --on`. A writer before you left some closed, whose names seemed to belong to another matter, and missed the causes that stood in them.
- Before you write "nobody has tried" or "nobody looked", read today's instruction at its place. What is missing there may stand in the next sentence, or may have come last week.
- Take a number from the episode or the message of its own day, and not from a later one that retells it. A commit's message says what was meant: open the commit too.
- Then look for what speaks against the story that you have: steps that don't fit, a success before the failure, a second cause. A course that comes out neat is the one to doubt.
- Weigh each source by who says it, when, and from what. A plan is not yet a thing that was built, and a rule that was written is not yet one that was followed. What was measured later counts more than what was believed on the day.
- Write early, save often, and mend: a stop can come at any time.

**How it is written.** Plain, literal sentences that one understands on hearing them once, for the curator has the arc read aloud. The style stands at the end of this brief, under "How to write it". Everybody in it is named by role, and there is no I, we or you. Nobody is praised or blamed. No term is defined here: what the glossaries and the texts of the project's skills define, such as rung, clone, boot or held list, is used as it is, also where the section on style asks to say a thing by what it is. For a thing that no skill names, take plain words, and name it in your last message if it needs a term. Few numbers, each with what it means. All fields of text together have some 2,500 words, and of these no more than a third for `known`. Where there is too much, the step goes first from which nothing follows. Steps that failed for one reason can be one step.

**Your task.** Write the arc on this subject into `arc.yaml` in your folder. `A --check arc.yaml` writes the file in its form and says what is wrong; run it until the file is sound. `A arc.yaml` prints it as it will be heard: hear it once as somebody who knows nothing of it, and mend where you stumble. Then follow five of its parts down to the messages, and see whether what stands there says it. At the end, two looks at what fell away while you shortened. `A --unused SUBJECT arc.yaml`, with the name of the subject that your task gives, prints the episodes that speak of it and that the arc doesn't name: open those again whose first line could change something in it. And go through the episodes that it does name once more, for what was refused, and for what had been told to somebody and was wrong.

Your last message, in ten lines at most: by which lenses you found what, and what you looked for and no lens could tell you; which episodes of `A --unused` you left out knowingly, and why; and which of your sentences you would trust least.
