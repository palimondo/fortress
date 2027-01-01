<!-- The home of the workbench for process engineering: what it is, its three stages and where each lies, and how a study starts on it; the requirements, the design and the table of the earlier studies stand beside it, and each study gets a folder here. -->

# The workbench

Process engineering is the work of improving how the revival works. The workbench is what that work is done on. A study is one job on it: a post-mortem, a count of what something costs, a search for how a practice came about.

It exists because each study so far took its material out of the raw transcripts with scripts of its own. 59 such scripts stand in the tree.

**State, 2026-12-24:** the three stages are built and tested, and the base is on the backup branch. The step that appends each turn is switched on. The pilots of the first two studies have run on it: `failures/PILOT.md` and `understudy/PILOT.md`.

## The three stages

- **The raw transcript,** `GUID.jsonl`. Nothing changes it.
- **The conversation,** `workbench/conversation/`: a filter over the transcript, one file for each part between two compactions. `conversation.py` makes it.
- **The lenses,** a folder each beside it: `files`, `commits`, `runs` and `workers` by a script, `annotations` and `glosses` by readers, and what each study adds. In every folder, the same part has the same file name, and the lines join by the records' own IDs. `lenses.py` keeps them.
- **The outputs,** by `workbench.py`: a print, a number, a page for the phone, a share for a reader, lenses joined. They are not stored. The questions that go along the chain to the workers and back rest on an index, a cache made from the transcripts (`DESIGN.md`, section 6).

After each backup, `grow.py` appends to the conversation and to the four lenses what came since.

The scripts lie in `.claude/skills/coordinator/scripts/`, those of the annotations in `annotate/` there. The conversation and the permanent lenses lie on the branch `transcripts-blinded`. A lens on trial lies on this machine only.

Each study has a folder here, with its plan, its prompts, the script that counts, and its report.

## How a study starts

1. Write the question in one line. Look in `STUDIES.md`, "By what one asks", for what was found on it, and in `phases/PHASES.md` for a lens that answers a part of it.
2. Take the lenses that you need with `workbench.py --take`. `--help` gives every call. What they lack, `--raw` prints from the transcript.
3. If readers judge, read `DESIGN.md`, section 12, first. Give them the blind share (`--share`) and no other text. Try them on contexts where the answer is known, then start the long run.
4. Store what was found as a lens of its own, with `--put`, in the same step as the report. A scratch folder is no place for it: three studies lay in one for six days, and nobody knew. A lens starts on trial. If it proves useful, a line in `workbench/.gitignore` makes it permanent.
5. Leave `<study>/REPORT.md` here, with the script that counts, one line in INDEX, and in `STUDIES.md` a line under each question that it answers.

## The files

- `REQUIREMENTS.md`: what the workbench has to do, in plain words.
- `evidence/requirements-list.md`: an older numbered list for the builders, with its case studies. `REQUIREMENTS.md` overrules it.
- `DESIGN.md`: the design as built; the fields that the filter keeps, the lenses, the outputs, the steps and their state, and the practices of a study.
- `STUDIES.md`: what the earlier studies found, by what one asks, and what each needed.
- `phases/PHASES.md`: every lens that there is and what it answers, and the levels above the messages: `phases/map.py` leads from a phase of the project to its episodes, their messages and what was built.
- `accounts/`: the episodes, one file for each matter of a few days, and `episode.py`, which finds and prints them. `arcs/`: the arcs, one subject through all the months on top of them, and `arc.py`, which asks them.
