<!-- The home of the workbench for process engineering: what it is, its layers and where each lies, and how a study starts on it; the requirements, the design and the table of the earlier studies stand beside it, and each study gets a folder here. -->

# The workbench

Process engineering is the work of improving how the revival works. The workbench is what that work is done on. A study is one job on it: a post-mortem, a count of what something costs, a search for how a practice came about.

It exists because each study so far took its material out of the raw transcripts with scripts of its own. 59 such scripts stand in the tree.

**State, 2026-12-24:** the design is checked. The script and the base are being built on the branch `wip/transcript-tool`. No study has run on it yet.

## The layers, and where each lies

| Layer | Holds | Lies |
|---|---|---|
| Raw transcripts | Everything that was recorded. Never changed | `~/.claude/projects/`; the branches `transcripts-blinded` and `transcripts` |
| Base | The conversation, one file for each context; a row for each answer of the model, each call and each worker. Only what was measured | `workbench/` on the backup branch `transcripts-blinded` |
| Marks | What readers found, each tied to its place by a permanent id. Only added to | The same folder, one file for each round of a study |
| Scripts | Make the base, print text, state and sums | `.claude/skills/coordinator/scripts/` |
| Studies | Reports | A folder for each study, here |

The base can be thrown away and made again. Marks can't.

## How a study starts

1. Write the question in one line. Look in `STUDIES.md` for one like it.
2. Print the stretch, the state at a moment, or the sums with `workbench.py`. Its header gives the calls.
3. If you need what the base lacks, such as what a call printed or a worker's brief, go from the id to the raw record. `DESIGN.md`, section 3, lists what the base lacks.
4. If readers judge, read `DESIGN.md`, section 9, first. Write the key for one stretch, try the readers on it, then start the long run.
5. Keep judgements as marks, in the form of `DESIGN.md`, section 6.
6. Leave `<study>/REPORT.md` here, with the script that counts from the marks, and one line in INDEX.

## The files

- `REQUIREMENTS.md`: what the workbench must do, with the cases behind it. It comes from the branch `wip/workbench-requirements`.
- `DESIGN.md`: the design, checked against the earlier studies; the form of a mark; what can't be changed later; the practices.
- `STUDIES.md`: the earlier studies, and what each needed.
