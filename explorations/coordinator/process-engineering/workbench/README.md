<!-- The home of the workbench for process engineering: what it is, its layers and where each lies, and how a study starts on it; the requirements, the design and the table of the earlier studies stand beside it, and each study gets a folder here. -->

# The workbench

Process engineering is the work of improving how the revival works. The workbench is what that work is done on. A study is one job on it: a post-mortem, a count of what something costs, a search for how a practice came about.

It exists because each study so far took its material out of the raw transcripts with scripts of its own. 59 such scripts stand in the tree.

**State, 2026-12-24:** the base is built in its first form, three folders under `workbench/` on the backup branch. `DESIGN.md` describes the second form, one family of files for each transcript, which is still to be built. No study has run on it.

## The layers

- **The raw transcript,** `GUID.jsonl`. Nothing changes it.
- **Its family,** files beside it with the same name and one ending each: the conversation, the tokens, the calls, the files that were read, and what each study adds. All lie on the branch `transcripts-blinded`, and join by the records' own IDs.
- **The script,** `workbench.py`, in `.claude/skills/coordinator/scripts/`.
- **The studies,** a folder each, here: the plan, the prompts, the script that counts, the report.

## How a study starts

1. Write the question in one line. Look in `STUDIES.md` for one like it, and in the families for a lens that answers a part of it.
2. Take the layers that you need with `workbench.py`. Its header gives the calls. What they lack, `--raw` prints from the transcript.
3. If readers judge, read `DESIGN.md`, section 12, first. Give them the blind share and no other text. Try them on contexts where the answer is known, then start the long run.
4. Put what was found into the families as a lens of its own.
5. Leave `<study>/REPORT.md` here, with the script that counts, and one line in INDEX.

## The files

- `REQUIREMENTS.md`: what the workbench has to do, in plain words.
- `evidence/requirements-list.md`: the same as a numbered list for the builders, with tests, cases, and what was decided on the review.
- `DESIGN.md`: the design; the names, the lines, the lenses, the steps to build it, and the practices of a study.
- `batches/`: which run belongs to which batch, to become the lens `runs`.
- `STUDIES.md`: the earlier studies, and what each needed.
