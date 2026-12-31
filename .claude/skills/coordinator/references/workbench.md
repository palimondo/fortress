# The workbench

The workbench is one ground for every study of how the revival works. A memory of the project, compressed in levels, is to grow on it one day. Its papers lie in `explorations/coordinator/process-engineering/workbench/`: `README.md`, how a study starts; `STUDIES.md`, the earlier studies; `REQUIREMENTS.md`, what the workbench is for; `DESIGN.md`, how it is built; `phases/PHASES.md`, what each lens holds and how sound it is.

**raw transcript**
: File `GUID.jsonl` that Claude Code writes for a session. Nobody changes it. A worker has one of its own.

**conversation**
: The transcripts run through a filter: the curator's words, yours, and what each tool call was for.

**lens**
: Folder of finds about the talk, tied to its records by their IDs, and the step that fills it. A script makes some lenses, readers make others.

## A study

**Begin with what is there, and leave something for the next.** To read the whole talk once costs millions of tokens. Before the workbench each study dug through the same transcripts, and its finds stayed in its report. Look first what the earlier studies, post-mortems and timelines found (`references/analysis.md`, "Finding out what happened"). Then look which lens answers a part of your question ("The lenses", below). Cut the study so that its reading leaves a lens of use beyond its own question. `README.md` has the five steps of a start.

**Try it small where the answer is known.** Before many readers read weeks of talk, a few read a stretch whose mistakes and decisions you know, and are not told of them. That shows whether they find them, which model and effort are enough, and what the whole would cost. The curator hears how it would work and what it costs, and the long reading starts on his go, because he once said yes to a trial and learned afterwards what he had agreed to.

**The readers get the words themselves.** Reading and marking takes little judgement, so many small readers do it at once. They get the talk as it was said and nothing of what you make of it. Two attempts to find out how a design was lost failed because the readers had your account. The date, the model and other readers' finds sway them too. `DESIGN.md`, section 12, has the briefing of a reader and how finds are checked.

**The ground stays as it is, and each step adds beside it.** So a doubt can be followed down to the raw transcript. The conversation holds only what most questions need, in the transcript's own fields under their own names. Each field more makes every later reading dearer. What one study needs from the raw transcripts goes into a lens of its own.

**A new lens is on trial until he keeps it.** It exists on this machine alone. What a script found can be made again. What a model found cost tokens and never comes out the same twice, so ask him soon after its finds are checked.

**A study ends in something that is done differently.** What it found goes into a skill or a tool, and the held points that it settles leave their list. A line in PLAN says when somebody looks whether it helped.

**A study is finished when the next one can find it,** and not when its report is written. Then its finds lie on the workbench as a lens, and its line stands in `STUDIES.md`, by its question. Three large studies once left their finds in a scratch folder, and for six days nobody knew that they were there.

What you owe him, or what he agreed to, is asked from the lenses that hold the readers' marks: `references/analysis.md`, "Asking what is owed".

## The lenses

Pick a lens by the question that it answers. The commands stand in `references/analysis.md`, "Finding out what happened". `map.py` there joins the lenses and stores nothing.

Kept, by readers:

- `phases`: which aims and troubles followed each other, and what set each one off? The rounds stand above them.
- `way`: what makes the curator question or object, what did he see, and what came of it?
- `mistakes`: what do you get wrong, and in which message?
- `agreements`: what became of each thing that the two of you agreed, and at which step was it lost?
- `pleased`: what did he say was good?
- `annotations`: what does each point of a message do, what does it go back to, and what is it about?
- `glosses`: what does the point say, in one sentence?

Kept, by script:

- `files`: which file's text came into the context, and when?
- `commits`: which commits does a message name?
- `runs`: which run was which batch?
- `workers`: who launched a worker, when did it run, and what did it take? It has a line for each one that ended.

On trial:

- `across`, by readers: which points of different weeks say the same again, take each other's place, or finish a thing? `marks.py --became` uses it.
- `entries`, by script: where does the talk name an entry of the record? `workbench.py --named` uses it.
- `screens`, by script: which numbers stood on the usage and context screens that the curator pasted? `workbench.py --week` rests on it.
- `events`, by script: what was launched and landed, and which commits changed a text that steers the work? `map.py` makes it anew if its folder is missing. A stored copy hides what came after it.

More are being built: the way of a piece of information through the workers' sessions, told accounts of single episodes (`workbench/accounts/`), and what each batch changed. Whoever finishes one adds its line here, with its command, in the same change.

The hook adds new talk to `annotations`, `glosses` and the lenses of a script, except `events`. The other five that readers made end at their last run: 25 December for `way`, `mistakes` and `agreements`, 31 December for `phases` and `pleased`. `phases/PHASES.md`, "Weak spots", has the commands that go on with the last two.

A line `!/NAME/` in the data's `workbench/.gitignore` makes a lens permanent.

## The machinery

It is explained beside it. Read there before you run, change or mend a program: `.claude/skills/coordinator/scripts/annotate/README.md` for the marks, `DESIGN.md` for the rest. How a lens is added: `DESIGN.md`, section 4. What is not built, the levels of a memory among it: section 8.

- The scripts lie in `.claude/skills/coordinator/scripts/`: `conversation.py`, `lenses.py`, `workbench.py`, which answers (`references/analysis.md`), and `grow.py`, which appends what is new to the data after each turn.
- The data lie in `/home/user/fortress-transcripts-blinded`, a worktree of the branch `transcripts-blinded`, never on `main`: `projects/` with the raw transcripts, `workbench/` with `conversation/` and a folder for each lens. Nobody edits these files by hand. The branch is public, and in spite of its name the transcripts are whole.
- In every folder the same context has the same file name, such as `GUID.start.jsonl`, or `GUID.comp-6359723c-6400.jsonl` after a compaction and `GUID.clear-...` after a `/clear`. `workbench.py --parts FROM TO` lists the contexts with their dates.
- A lens joins by the file's name and the record's ID. Several records can share one time, so a time is no reference.
- `workbench.py --share CONTEXT` gives a study's reader a context without date, model and size. `--put NAME LINES --by "MODEL at EFFORT, PROMPT@COMMIT"` stores what a model found, and refuses an ID or a quotation that is not in the conversation. `--take conversation,annotations,glosses ID` joins lenses. `--page CONTEXT` makes a page for the phone. `--stale` lists the files whose ground has changed.
- New talk is marked by itself, a stretch as soon as it is full. `python3 .claude/skills/coordinator/scripts/annotate/new_talk.py --state` tells whether that runs. The switch is `"on"` in `new-talk.json` beside it. `annotate.py` there has readers mark much talk at once, spends real tokens, and waits for the curator's go.
- The files of a study, its plan, prompts, counting script and report, lie in a folder of its own beside `README.md`, with one line in INDEX.
