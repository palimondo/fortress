# The workbench

**workbench**
: One base for every study of how the revival works, and the ground on which a memory of the project is to grow. It lies in `workbench/` on the backup's branch, in the worktree `/home/user/fortress-transcripts-blinded`, beside `projects/`, the raw transcripts. (The branch's name means nothing: `transcripts-blinded` holds full transcripts.)

**raw transcript**
: File `GUID.jsonl` that Claude Code writes for a session. Nothing changes it.

**part**
: Stretch of a session from its start, a compaction or a `/clear` to the next one. The context was lost at both ends, so a part holds all that the coordinator had in mind at one time.

**conversation**
: Raw transcript run through a filter: the curator's words, the coordinator's words, and what each tool call was for.

**lens**
: Step that runs over the transcript or the conversation, with the files that it writes. It stores what it found as data, tied to the records by their IDs.

**output**
: What a script joins from the conversation and the lenses for one use: an answer, a page, the texts for a study's readers.

**This part describes the form that is being built.** Read its last section, "Where it stands", before you use it.

The curator's requirements are in `explorations/coordinator/process-engineering/workbench/REQUIREMENTS.md`, in plain words. Read them before you change the workbench or plan a study on it. `DESIGN.md` beside them says how it is built, and `README.md` how a study starts. For a question about the past, `references/analysis.md`, "Finding out what happened", gives the commands.

## The three stages

1. **Filter.** `scripts/conversation.py` makes the conversation. It is mechanical: it judges nothing, and the same transcripts give the same lines. The conversation is only a cache: it can be deleted and made again.
2. **Lenses.** A script makes a lens where a script can, at each turn's end. A model makes the others, in a separate run, never in a hook.
3. **Outputs.** Scripts join the two. The way back of older talk into the context is an output too. An output is not stored, unless it is a report.

Each stage reads what the stages before it wrote, and changes nothing there. If you need more than the conversation holds, look the record up in the raw transcript by its ID. If a study needs it for many records, make a script lens that takes it from there. Do not add it to the conversation, which keeps only the relevant subset.

## The files

- Each lens has a folder under `workbench/`, and the conversation is the first. In every folder, the same part has the same file name: `GUID.start.jsonl`, `GUID.comp-6359723c-6400.jsonl` after a compaction, or `GUID.clear-c9df225a-c3e8.jsonl` after a `/clear`. The digits open the ID of the record that opened the part. Lenses join by the file's name, and inside a file by the record's ID.
- A line of the conversation is the transcript's own record with fields left out. Never write the same information again under another field's name: every tool for transcripts then works on it.
- Name a record by the first twelve digits of its `uuid`, `631d76d4-0faf`. One search for them finds it in the raw transcript and in each lens. The time is no reference, since several records can share it.
- The first line of a lens says what it is built on, and by which script or model. The conversation has no such line: its first line is the record that opened the part.
- A new lens is on trial: git ignores it, and it is on this machine only. The curator decides whether it is useful enough to be permanent. Then add its folder to the list in `workbench/.gitignore`, and the backup holds it from then on. Ask as soon as a model's lens is finished and checked, since its tokens are lost with the machine.

## A study

- Build a study on the lenses that exist, and leave its find as a new lens. Write no other script that reads transcripts, and keep no table of finds elsewhere. The plan, the prompts and the report go into the study's folder on `main`, beside `DESIGN.md`.
- Run a pilot first, on parts whose mistakes or decisions are known, with that list kept from the readers. It sets the model and the effort, and shows the cost, before the long run. The pilot and the long run each start on the curator's go, with the cost named.
- Split the reading among many cheap readers without tools, each with one part. Give a reader the words, never your paraphrase, and nothing that would sway it: no date, model or finds of others. A command of the workbench makes this text from the conversation. The reader answers with lines that name records, and another command checks the IDs and the quoted words and writes the lens.
- A study ends in a change. What it found goes into the skill, the points that it settles leave the held list, and later one measures whether it helped.

## Where it stands

This section holds work in progress of 2026-12-24. Cut each line when it is done.

- The requirements and the design are on the branch `wip/workbench` until they land: read them with `git show wip/workbench:PATH`. The scripts are on `wip/transcript-tool`, the studies on `wip/workbench-studies`.
- A builder brings all three to the form above. The filter comes first. Then come two lenses: `files`, which file's text came into which part, and `commits`, the commits that the messages name. The commands that take, put and check a lens are last. Make no other lens before that.
- Until then, the base has its old form, with names that start with a time and with fields of its own. `workbench.py` reads it, and it answers questions about the past as before.
- The backup does not update the base yet. The builder switches this on at the end. `workbench.py` reads the live transcript for what is new.
- Two studies are prepared: the coordinator's mistakes, and Understudy, how the curator questions and weighs. One pilot for both costs about 5M tokens. It waits for the curator's go, unless the boot note says that it runs.
- Not begun: the episodes, the topic map, the way back into the context, the dense memory, and the list of open work. Workers get no conversation files yet.
