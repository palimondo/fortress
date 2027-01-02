# The workbench

The workbench is one ground for every study of how the revival works. A memory of the project, compressed in levels, is to grow on it one day. Its papers lie in `explorations/coordinator/process-engineering/workbench/`: `README.md`, how a study starts; `STUDIES.md`, the earlier studies; `REQUIREMENTS.md`, what the workbench is for; `DESIGN.md`, how it is built; `phases/PHASES.md`, what each lens holds, how sound it is and how far it reaches.

**raw transcript**
: File `GUID.jsonl` that Claude Code writes for a session. Nobody changes it. A worker has one of its own.

**conversation**
: The transcripts run through a filter: the curator's words, yours, and what each tool call was for.

**lens**
: Folder of finds, and the step that fills it. The finds are about the talk, tied to its records by their IDs, and in one lens, `batches`, about the building work. A script makes some lenses, readers make others.

## A study

**Begin with what is there, and leave something for the next.** To read the whole talk once costs millions of tokens. Before the workbench each study dug through the same transcripts, and its finds stayed in its report. Look first what the earlier studies found (`references/analysis.md`, "Finding out what happened"). Then look which lens answers a part of your question ("The lenses", below). Cut the study so that its reading leaves a lens of use beyond its own question. `README.md` has the five steps of a start.

**Try it small where the answer is known.** Before many readers read weeks of talk, a few read a stretch whose mistakes and decisions you know, and are not told of them. That shows whether they find them, which model and effort are enough, and what the whole would cost. The curator hears how it would work and what it costs, and the long reading starts on his go, because he once said yes to a trial and learned afterwards what he had agreed to.

**The readers get the words themselves.** Reading and marking takes little judgement, so many small readers do it at once. They get the talk as it was said and nothing of what you make of it. Two attempts to find out how a design was lost failed because the readers had your account. The date, the model and other readers' finds sway them too. `DESIGN.md`, section 12, has the briefing of a reader and how finds are checked.

**The ground stays as it is, and each step adds beside it.** So a doubt can be followed down to the raw transcript. The conversation holds only what most questions need, in the transcript's own fields under their own names. Each field more makes every later reading dearer. What one study needs from the raw transcripts goes into a lens of its own.

**A new lens is on trial until he keeps it.** It exists on this machine alone. What a script found can be made again. What a model found cost tokens and never comes out the same twice, so ask him soon after its finds are checked.

**A study ends in something that is done differently, and the next one can find it.** What it found goes into a skill or a tool, and the held points that it settles leave their list. A line in PLAN says when somebody looks whether it helped. Its finds lie on the workbench as a lens. `STUDIES.md` has a line on it under each question that it answers, and its report has a line in INDEX.

## The lenses

Pick a lens by the question that it answers. `references/analysis.md`, "Finding out what happened", has the paths of the programs, and says how far the lenses reach.

Kept, by readers:

- `phases`: which aims and troubles followed each other, and what set each one off? `map.py --rounds`
- `way`: what makes the curator question or object, what did he see, and what came of it? `map.py --moves`
- `mistakes`: what did you get wrong? `agreements`: what became of the things that the two of you agreed? `map.py ID` shows both for a chain of messages. Nothing lists them over all months yet.
- `pleased`: what did he say was good? `python3 explorations/coordinator/process-engineering/workbench/phases/pleased.py way FROM TO`
- `annotations`: what does each point of a message do, what does it go back to, and what is it about? `glosses`: what does it say, in one sentence? `marks.py`

Kept, by script:

- `files`: which file's text came into the context, and when? `workbench.py --hand`
- `commits`: where does the talk name a commit? `workbench.py --commit HASH`
- `runs`: which run was which batch? `workbench.py --take runs FROM TO`
- `workers`: which workers ran, when, and what did each take? `workbench.py --workers`

Kept, by readers and a script, in the repository and not beside the conversation, so that every worker has it in its own tree:

- `batches`: what did we change in Fortress, where in the code and why, and what came back to it later? `batches.py`, explained in `explorations/coordinator/process-engineering/workbench/batches/README.md`. It is tied to commits and rungs, and not to the talk.

Above the lenses, by readers, beside `batches` in `explorations/coordinator/process-engineering/workbench/`. Each level is made from the ones below it: raw transcript, conversation, lenses, episodes, arcs. Each account names the pieces that it was made from, so it leads down to the messages.

- `episodes`, in `accounts/episodes/`: what set off one trouble or piece of work of some days, how did it go, how was it done, and what came of it? `episode.py`. There are 221, from 21 August to 31 December 2026. None has been written since, so for what came later ask the annotations.
- `arcs`, in `arcs/SUBJECT/arc.yaml`: what was tried on one subject through all the months, what held, and why? `arc.py`. There are three: `facts`, `worker-ground` and `rewritten-texts`. How they are to go on: `arcs/DESIGN.md`, a proposal.

On trial:

- `across`, by readers: which points of different weeks say the same again, take each other's place, or finish a thing? `marks.py --became`
- `entries`, by script: where does the talk name an entry of the record? `workbench.py --named`
- `screens`, by script: which numbers stood on the usage and context screens that the curator pasted? `workbench.py --week`

Two things are stored in no lens. `map.py` works out at each call what was launched and landed, and which commits changed a text that steers the work. The way of a sentence, a report or a commit through the workers is asked from an index: `references/analysis.md`, "Finding out what happened".

When a lens is finished, the skill writer adds its line here, with its command, before its branch lands on `main`. A lens without a line here is not found.

A line `!/NAME/` in the data's `workbench/.gitignore` makes a lens permanent.

## The machinery

It is explained beside it. Read there before you run, change or mend a program: `.claude/skills/coordinator/scripts/annotate/README.md` for the marks, `DESIGN.md` for the rest. How a lens is added: `DESIGN.md`, section 4. Section 8, on the levels above the lenses, is older than the episodes and the arcs.

- The scripts lie in `.claude/skills/coordinator/scripts/`: `conversation.py`, `lenses.py`, `workbench.py`, which answers (`references/analysis.md`), and `grow.py`, which appends what is new to the data after each turn.
- The data lie in `/home/user/fortress-transcripts-blinded`, a worktree of the branch `transcripts-blinded`, never on `main`: `projects/` with the raw transcripts, `workbench/` with `conversation/` and a folder for each lens. Nobody edits these files by hand. The branch is public, and in spite of its name the transcripts are whole.
- In every folder the same context has the same file name, such as `GUID.start.jsonl`, or `GUID.comp-6359723c-6400.jsonl` after a compaction and `GUID.clear-...` after a `/clear`. `workbench.py --parts FROM TO` lists the contexts with their dates.
- A lens joins by the file's name and the record's ID. Several records can share one time, so a time is no reference.
- `workbench.py --share CONTEXT` gives a study's reader a context without date, model and size. `--put NAME LINES --by "MODEL at EFFORT, PROMPT@COMMIT"` stores what a model found, and refuses an ID or a quotation that is not in the conversation. `--take conversation,annotations,glosses ID` joins lenses. `--page CONTEXT` makes a page for the phone. `--stale` lists the files whose ground has changed.
- New talk is marked by itself, a stretch as soon as it is full. `python3 .claude/skills/coordinator/scripts/annotate/new_talk.py --state` tells whether that runs. The switch is `"on"` in `new-talk.json` beside it. `annotate.py` there has readers mark much talk at once, spends real tokens, and waits for the curator's go.
- The files of a study, its plan, prompts, counting script and report, lie in a folder of its own beside `README.md`.
