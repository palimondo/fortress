# The workbench

The workbench is one ground for every study of how the revival works. A memory of the project, compressed in levels, is to grow on it one day. Its papers lie in `explorations/coordinator/process-engineering/workbench/`: `README.md`, how a study starts; `STUDIES.md`, the earlier studies; `REQUIREMENTS.md`, what the workbench is for; `DESIGN.md`, how it is built.

**raw transcript**
: File `GUID.jsonl` that Claude Code writes for a session. Nobody changes it. A worker has one of its own.

**conversation**
: The transcripts run through a filter: the curator's words, yours, and what each tool call was for.

**lens**
: Folder of finds about the talk, tied to its records by their IDs, and the step that fills it. A script makes some lenses, readers make others.

## A study

**Begin with what is there, and leave something for the next.** To read the whole talk once costs millions of tokens. Before the workbench each study dug through the same transcripts, and its finds stayed in its report. So look first which lens holds what you ask for, and cut the study so that its reading leaves a lens of use beyond its own question. `README.md` has the five steps of a start.

**Try it small where the answer is known.** Before many readers read weeks of talk, a few read a stretch whose mistakes and decisions you know, and are not told of them. That shows whether they find them, which model and effort are enough, and what the whole would cost. The curator hears how it would work and what it costs, and the long reading starts on his go, because he once said yes to a trial and learned afterwards what he had agreed to.

**The readers get the words themselves.** Reading and marking takes little judgement, so many small readers do it at once. They get the talk as it was said and nothing of what you make of it. Two attempts to find out how a design was lost failed because the readers had your account. The date, the model and other readers' finds sway them too. `DESIGN.md`, section 12, has the briefing of a reader and how finds are checked.

**The ground stays as it is, and each step adds beside it.** So a doubt can be followed down to the raw transcript. The conversation holds only what most questions need, in the transcript's own fields under their own names. Each field more makes every later reading dearer. What one study needs from the raw transcripts goes into a lens of its own.

**A new lens is on trial until he keeps it.** It exists on this machine alone. What a script found can be made again. What a model found cost tokens and never comes out the same twice, so ask him soon after its finds are checked.

**A study ends in something that is done differently.** What it found goes into a skill or a tool, and the held points that it settles leave their list. A line in PLAN says when somebody looks whether it helped.

What you owe him, or what he agreed to, is asked from the lenses that hold the readers' marks: `references/analysis.md`, "Asking what is owed".

## The machinery

It is explained beside it. Read there before you run, change or mend a program: `.claude/skills/coordinator/scripts/annotate/README.md` for the marks, `DESIGN.md` for the rest. How a lens is added: `DESIGN.md`, section 4. What is not built, the levels of a memory among it: section 8.

- The scripts lie in `.claude/skills/coordinator/scripts/`: `conversation.py`, `lenses.py`, `workbench.py`, which answers (`references/analysis.md`), and `grow.py`, which appends what is new to the data after each turn.
- The data lie in `/home/user/fortress-transcripts-blinded`, a worktree of the branch `transcripts-blinded`, never on `main`: `projects/` with the raw transcripts, `workbench/` with `conversation/` and a folder for each lens. Nobody edits these files by hand. The branch is public, and in spite of its name the transcripts are whole.
- In every folder the same context has the same file name, such as `GUID.start.jsonl`, or `GUID.comp-6359723c-6400.jsonl` after a compaction and `GUID.clear-...` after a `/clear`. `workbench.py --parts FROM TO` lists the contexts with their dates.
- A lens joins by the file's name and the record's ID. Several records can share one time, so a time is no reference.
- The lenses that are kept are listed in `workbench/.gitignore`: `!/NAME/` there makes one permanent. By script: `files`, which file's text came into the context; `commits`, those that a message names; `runs`, which run was which batch; `workers`, a line for each one that ended. By readers: `annotations`, the points of each message, with what each goes back to; `glosses`, a sentence on each point. On trial are four. `flow`, by script: who was told what by whom, read, wrote, committed and gave back what, from the workers' transcripts too; `workbench.py --origin` and its four neighbours use it, with an index in `workbench/.index/` that `flow.py --build` makes. `entries`, by script: each place that names an entry of the record. `workbench.py --named` uses it. `screens`, by script: each usage and context screen that the curator pasted, with its numbers. `workbench.py --week` rests on it. `across`, by readers: which points of different weeks say the same again, take each other's place, or finish a thing. `marks.py --became` uses it.
- `workbench.py --share CONTEXT` gives a study's reader a context without date, model and size. `--put NAME LINES --by "MODEL at EFFORT, PROMPT@COMMIT"` stores what a model found, and refuses an ID or a quotation that is not in the conversation. `--take conversation,annotations,glosses ID` joins lenses. `--page CONTEXT` makes a page for the phone. `--stale` lists the files whose ground has changed.
- New talk is marked by itself, a stretch as soon as it is full. `python3 .claude/skills/coordinator/scripts/annotate/new_talk.py --state` tells whether that runs. The switch is `"on"` in `new-talk.json` beside it. `annotate.py` there has readers mark much talk at once, spends real tokens, and waits for the curator's go.
- The files of a study, its plan, prompts, counting script and report, lie in a folder of its own beside `README.md`, with one line in INDEX.
