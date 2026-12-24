# The workbench

**workbench**
: One base for every study of how the revival works, and the ground on which a memory of the project is to grow.

**raw transcript**
: File `GUID.jsonl` that Claude Code writes for a session. We never change it. A worker has one of its own.

**part**
: Stretch of a session from its start, a compaction or a `/clear` to the next one. Between two parts the context was lost, so a part holds all that the coordinator could know at one time.

**conversation**
: Files in `workbench/conversation/`, the raw transcript run through a filter: the curator's words, the coordinator's words, and what each tool call was for.

**lens**
: Step that runs over the transcripts, the conversation or other lenses, and the folder of files in which it stores what it found, tied to the records by their IDs.

**output**
: What a script joins from the conversation and the lenses for one use: an answer, a page, the texts for a study's readers.

The scripts are in `.claude/skills/coordinator/scripts/`.

The curator's requirements are in `explorations/coordinator/process-engineering/workbench/REQUIREMENTS.md`, in plain words. Read them before you change the workbench or plan a study on it. `DESIGN.md` beside them says how it is built, and `STUDIES.md` lists the earlier studies. For a question about the past, `references/analysis.md`, "Finding out what happened", gives the commands.

## The three stages

1. **Filter.** `conversation.py` makes the conversation. It is mechanical: it judges nothing, and the same transcripts give the same lines. The conversation is only a cache: it can be deleted and made again.
2. **Lenses.** `lenses.py` makes the lenses that a script can make. A model makes the others, in a separate run, never in a hook.
3. **Outputs.** `workbench.py` joins the two. An output is not stored, unless it is a report. The page of a part, to read on a phone, is made when somebody asks for it (`--page`).

Each stage reads the raw transcripts and what the stages before it wrote, and changes nothing there. If you need more than the conversation holds, look the record up in the raw transcript by its ID (`workbench.py --raw ID`). If a study needs it for many records, make a script lens that takes it from there. Do not add it to the conversation, which keeps only the relevant subset.

## The files and their backup

All of it lies in the worktree of the backup, `/home/user/fortress-transcripts-blinded`, never on `main`. What is backed up goes to its branch, `transcripts-blinded`. (The branch's name means nothing: it holds full transcripts.)

    projects/                 the raw transcripts
    workbench/
      .gitignore              names what is backed up: the conversation and the permanent lenses
      conversation/           stage 1
      files/ commits/ runs/ workers/     lenses that a script makes
      annotations/ glosses/   lenses that readers (models) made
      <name>/                 a lens that a study adds

- In every folder, the same part has the same file name: `GUID.start.jsonl`, `GUID.comp-6359723c-6400.jsonl` after a compaction, or `GUID.clear-c9df225a-c3e8.jsonl` after a `/clear`. The digits open the ID of the record that opened the part. Lenses join by the file's name, and inside a file by the record's ID. `workbench.py --parts` lists the parts with their dates.
- A line of the conversation is the transcript's own record with fields left out. Never write the same information again under another field's name: every tool for transcripts then works on it.
- Name a record by the first twelve digits of its `uuid`, `631d76d4-0faf`. One search for them finds it in the raw transcript and in each lens. The time is no reference, since several records can share it.
- **A new lens is on trial.** Git ignores each folder that `workbench/.gitignore` does not name, so the lens is on this machine only. The curator decides whether it is useful enough to be permanent. Then add the line `!/NAME/` to that file, and the backup holds the lens from then on, beside the transcripts. Ask as soon as a model's lens is finished and checked, since its tokens are lost with the machine.
- **The backup's hook keeps it current.** After each turn the hook saves the transcripts. Then that step (`grow.py`) looks at the last line of each file, and finds its record in the transcript. It appends what came since to the conversation and to each script lens that has a folder. A part that has ended is left alone. A file that somebody changed, or whose last record stands nowhere, is made anew, and the step's log, `.backup.workbench.log` in the backup's worktree, says so. So do not edit these files by hand. A fault in the step does not touch the backup of the transcripts.

## The lenses

The first line of a lens's file names the files that it is built on, with git's hash of each, or `open` while the part still grows. It also names the script or model that made it. `workbench.py --stale` lists the files whose ground has changed since. To make a script's lens again, empty its folder, and run `flock .backup.lock python3 PATH/workbench.py --write .` in the backup's worktree, since the step stops after 90 seconds. A model's lens is made again only on purpose, since that costs its tokens and never gives the same lines. Every other line starts with the `id` of the record that it is about.

Six lenses are permanent. A script makes four of them:

- `files`: which file's text came into the context, in which version, which lines or entries, and how. It says what the coordinator had in hand at a moment, and which parts ever held a file. The time of a call stands in the conversation, under the same ID. A program that opened files by itself has no line, since its command does not name them: `workbench.py --hand` lists these calls with their descriptions.
- `commits`: each commit that a message or a call's description names, with its full hash. It leads from a commit to the talk about it.
- `runs`: which Workflow run was which climb batch.
- `workers`: a line for each worker when it ends, with the call that launched it, its model, its effort and its tokens. A worker that was sent on afterwards has one more line for each time, with what it spent since. `workbench.py --workers` and `--sum --by worker` add them up. A worker that runs has no line yet, and one that was killed gets it after three hours.

A script makes a fifth one, which is on trial:

- `entries`: each place at which the curator or the coordinator names an entry of the record. The line gives its range of characters and the entry in today's form. "row 307" counts as R-307, "P86" as P-86, "review-queue item 326" as Q-326. It also holds PLAN's items and phases, climb batches, and rungs that are named with their batch. Where the words do not tell which list a number belongs to, the line says so. `workbench.py --named P-58` prints all that the curator or the coordinator said about an entry, in order. It also gives the commands that print its text of that time and its history.

Readers made the other two permanent ones. These cover only the talk that readers have read, and the step after the backup adds nothing to them:

- `annotations`: a line for each message of the curator and the coordinator, with its points. A point is a stretch of the message that does one thing: it asks, orders, agrees, rejects or promises, for example. For each point, the line gives what it does, what it goes back to, its subject and its topic. `annotations/topics.json` groups the topics. `reading-blocks/SCHEME.md`, beside `DESIGN.md`, says what each value means.
- `glosses`: a line for each message, with a reader's sentence on each of its points. It helps where a point's own words say too little.

Their programs are in `annotate/`, beside `workbench.py`. `marks.py` asks both lenses, and needs no model. Its head lists more questions than these three:

- `--owed`: what you still owe the curator, by matters, and what waits for the curator.
- `--yes`: each yes of the curator, the text that it answers, and what became of each offer.
- `--context 'WORDS'`: what a worker has to know from the talk on a matter.

The answers leave out all talk that no reader has marked, the newest included. For that talk, search the conversation.

Only a commit or the curator's own word closes a line of `--owed`. Your own "done" does not. What you answered in chat stays on the list, marked as answered, until the curator says that it will do. When a commit settles a line, put the line `Closes: ID.n` into the commit message, with the point's ID as the list prints it. A later commit can name a point that an earlier one settled. The list reads `origin/main`, so the line closes after the push.

`annotate.py ARGS.json` has readers mark more of the talk, and stores each part of its plan once it is read. Its head describes `ARGS.json`. A run spends a model's tokens, so it waits for the curator's go, as a study's long run does. With `--store`, it only stores what a run has read. You can repeat that safely.

To add a script lens, follow the four steps in `DESIGN.md`, "Stage 2: the lenses". It starts on trial like any other: once its folder is there, the backup's step appends to it after each turn, and git ignores it until its line stands in `.gitignore`. To add a model's lens, have the model answer with lines, and store them with `workbench.py --put`. It refuses an ID or quoted words that do not stand in the conversation. To drop a study's lens, delete its folder, and its line in `.gitignore` if it has one: the conversation and the other lenses stay as they are.

## A study

- Build a study on the lenses that exist, and leave its find as a new lens. Apart from a new script lens, write no script that reads transcripts. Keep no table of finds elsewhere. The plan, the prompts and the report go into the study's folder on `main`, beside `DESIGN.md`.
- Run a pilot first, on parts whose mistakes or decisions are known, with that list kept from the readers. It sets the model and the effort, and shows the cost, before the long run. The pilot and the long run each start on the curator's go, with the cost named.
- Split the reading among many cheap readers without tools, each with one part. Give a reader the text that `workbench.py --share PART` makes, never your paraphrase, and nothing that would sway it: no date, model or finds of others. `DESIGN.md`, "The practices of a study", says how to brief readers and check what they find.
- A study ends in a change. What it found goes into the skill, the points that it settles leave the held list, and later one measures whether it helped.

## Where it stands

This section holds what is still open. Cut each line when it is done.

- Readers are still marking the older talk. The boot note says how far that is. New talk gets no annotations by itself.
- The pilots of the two studies are done: `failures/PILOT.md` and `understudy/PILOT.md` in the workbench's folder. Neither study gets its own full reading: both use the annotations.
- The topic map exists only as the topics of the points.
- `marks.py --context` is a first form of the conversation files for workers. `evidence/worker-requirements.md`, beside the requirements, says what an extension to workers would need.
- Not begun: the way back into the context, and the dense memory. `DESIGN.md`, section 8, "The levels above, not built", explains the topic map and the way back. `REQUIREMENTS.md`, 23, explains the dense memory.
