# The workbench

The workbench is one ground for every study of how the revival works, and a memory of the project is to grow on it. The curator misses such a memory most: compressed in levels, from which one can go down to each detail, so that a boot needs less.

**raw transcript**
: File `GUID.jsonl` that Claude Code writes for a session. Nobody changes it. A worker has one of its own.

**conversation**
: The transcripts run through a filter: the curator's words, yours, and what each tool call was for.

**lens**
: Step that runs over the transcripts, the conversation or other lenses, and the folder in which it stores what it found, tied to the records by their IDs. A script makes some lenses, readers make others.

**output**
: What a script joins from these for one use: an answer, a page, the texts for a study's readers.

## A study

**Begin with what is there, and leave something for the next.** To read the whole talk once costs millions of tokens. Before the workbench each study dug through the same transcripts, and its finds stayed in its report. So look first which lens holds what you ask for, and cut the study so that its reading leaves a lens of use beyond its own question. `explorations/coordinator/process-engineering/workbench/README.md` has the five steps of a start, and `STUDIES.md` beside it the earlier studies.

**Try it small where the answer is known.** Before many readers read weeks of talk, a few read a stretch whose mistakes and decisions you know, and are not told of them. That shows whether they find them, which model and effort are enough, and what the whole would cost. The curator hears first how it would work, and the price before the long run, because he once said yes to a trial and learned afterwards what it cost.

**The readers get the words themselves, side by side.** Reading and marking takes little judgement, so many small readers do it at once. They get the talk as it was said and nothing of what you make of it. Two attempts to find out how a design was lost failed because the readers had your account. The date, the model and other readers' finds sway them too. `DESIGN.md` there, section 12, has the briefing of a reader and how finds are checked.

**The ground stays as it is, and each step adds beside it.** So all that lies above can be made again, and a doubt can be followed down to the raw transcript. The conversation holds only what most questions need, in the transcript's own fields under their own names. Each field more makes every later reading dearer. What one study needs from the raw transcripts goes into a lens of its own.

**A new lens is on trial until he keeps it.** It exists on this machine alone. What a script found can be made again. What a model found cost tokens and never comes out the same twice, so ask him soon after its finds are checked.

**A study ends in something that is done differently.** What it found goes into a skill or a tool, the held points that it settles leave their list, and later somebody looks whether it helped.

## Asking what is owed

**"Nothing is owed" has to be looked up, and the look has a blind spot.** Readers have marked the whole talk, so a script lists what was asked, promised and agreed. The newest stretch, at most some 38,000 characters, is not marked yet. Each answer ends by naming it, with the command that prints it. Read it, and only then speak.

`python3 .claude/skills/coordinator/scripts/annotate/marks.py` with:

- `--owed`: what you still owe, by matter. The list is long, so `--owed --matter ID` opens one, and `--owed --in FROM TO` keeps to a stretch. `--owed --waits`: what waits for the curator.
- `--yes`: each yes of his, the text that it answers, and what became of each offer.
- `--context 'WORDS'`: what a worker has to know from the talk on a matter.
- `--back ID`: how it came to this. `--topic 'WORDS'`, `--unanswered`.

A matter is closed by his word, or by a commit on `origin/main` with the line `Closes: ID.n`, the point's ID as the list prints it. Your own "done" closes nothing, since your word on such things has been wrong.

## The machinery

All of it is explained beside it. Read there before you run, change or mend a program: `.claude/skills/coordinator/scripts/annotate/README.md` for the marks, and in `explorations/coordinator/process-engineering/workbench/` `REQUIREMENTS.md`, what the workbench is for, and `DESIGN.md`, how it is built. How a lens is added: `DESIGN.md`, section 4. What is not built, the levels of a memory among it: section 8.

- The scripts lie in `.claude/skills/coordinator/scripts/`: `conversation.py`, `lenses.py`, `workbench.py` for the outputs (`references/analysis.md`), and `grow.py`, which appends what is new after each turn. So nobody edits these files by hand.
- The data lie in `/home/user/fortress-transcripts-blinded`, a worktree of the branch `transcripts-blinded`, never on `main`: `projects/` with the raw transcripts, `workbench/` with `conversation/` and a folder for each lens. The branch's name means nothing: the transcripts are whole.
- In every folder the same context has the same file name, such as `GUID.start.jsonl`, or `GUID.comp-6359723c-6400.jsonl` after a compaction and `GUID.clear-...` after a `/clear`. `workbench.py --parts FROM TO` lists the contexts with their dates. The program calls a context a part.
- A lens joins by the file's name and the record's ID. Several records can share one time, so a time is no reference.
- The lenses that are kept are listed in `workbench/.gitignore`: `!/NAME/` there makes one permanent. By script: `files`, which file's text came into the context; `commits`, those that a message names; `runs`, which run was which batch; `workers`, a line for each one that ended. By readers: `annotations`, the points of each message, such as an ask or a promise, with what each goes back to; `glosses`, a sentence on each point. On trial: `entries`, by script, each place that names an entry of the record. `workbench.py --named` uses it.
- `workbench.py --share PART` gives a study's reader a context without date, model and size. `--put NAME LINES --by "MODEL at EFFORT, PROMPT@COMMIT"` stores what a model found, and refuses an ID or a quotation that is not in the conversation. `--take conversation,annotations,glosses ID` joins lenses. `--page PART` makes a page for the phone. `--stale` lists the files whose ground has changed.
- New talk is marked by itself, a stretch as soon as it is full. `python3 .claude/skills/coordinator/scripts/annotate/new_talk.py --state` says `ALL WELL` or `TROUBLE` in its second line. The switch is `"on"` in `new-talk.json` beside it. `annotate.py` there has readers mark much talk at once, spends real tokens, and waits for the curator's go.
- The files of a study, its plan, prompts, counting script and report, lie in a folder of its own in `explorations/coordinator/process-engineering/workbench/`, with one line in INDEX.
