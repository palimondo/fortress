<!-- The home of the workbench for process engineering: what it is, its layers and where each lies, and how a study starts on it; the requirements, the design and the table of the earlier studies stand beside it, and each study gets a folder here. -->

# The workbench

Process engineering is the work of improving how the revival works. The workbench is what that work is done on. A study is one job on it: a post-mortem, a count of what something costs, a search for how a practice came about.

It exists because each study so far took its material out of the raw transcripts with scripts of its own. 59 such scripts stand in the tree.

**State, 2026-12-24:** the design is reviewed, and the first version is built. The base is on the backup branch. The step that keeps it current is not armed yet. No study has run on it.

## The layers, and where each lies

| Layer | Holds | Lies |
|---|---|---|
| Raw transcripts | Everything that was recorded. Never changed | `~/.claude/projects/`; the branches `transcripts-blinded` and `transcripts` |
| Base | The conversation, one file for each context, as rows and as a page to read on GitHub; a row for each answer of the model, each call and each worker. Only what was measured | `workbench/` on the backup branch `transcripts-blinded` |
| Marks | What readers found, each tied to its place by a permanent id. Only added to | The study's folder, here |
| Scripts | Make the base, print text, state and sums | `.claude/skills/coordinator/scripts/` |
| Studies | A report, its marks, and the script that counts from them | A folder for each study, here |

The base can be thrown away and made again. Marks can't.

## How a study starts

1. Write the question in one line. Look in `STUDIES.md` for one like it.
2. Print the stretch, the state at a moment, or the sums with `workbench.py`. Its header gives the calls.
3. If you need what the base lacks, such as what a call printed, go from the id to the raw record with `--raw`. `DESIGN.md`, section 2, lists what the base lacks.
4. If readers judge, read `DESIGN.md`, section 11, first. Give them the blind share and no other text. Write the key for one stretch, try the readers on it, then start the long run.
5. Keep judgements as marks, in the form of `DESIGN.md`, section 5.
6. Leave `<study>/REPORT.md` here, with the marks, the script that counts from them, and one line in INDEX.

## The files

- `REQUIREMENTS.md`: what the workbench has to do, in plain words.
- `evidence/requirements-list.md`: the same as a numbered list for the builders, with tests, cases, and what was decided on the review.
- `DESIGN.md`: the design; the form of a mark; the first version; what can't be changed later; the practices.
- `batches/`: the first marks, which tie each run to its batch.
- `STUDIES.md`: the earlier studies, and what each needed.
