<!-- What evidence/ holds for the study of the pre-built rungs: the scripts that read climb batches 38 to 43 from the transcripts, and their three tables. -->

# The evidence of `../REPORT.md`

To make the tables again, about twenty seconds in all:

    python3 digest.py     # the agents' calls into tmp/prebuilt-rungs/, scratch: it holds transcript text and is not committed
    python3 tables.py > summary.txt

| file | what it holds |
|---|---|
| `rungs.tsv` | a line for each of the 91 rungs: what the brief carried, the minutes of the worker and the skeptic, the landed commit and its changed lines (source, tests, specification), the patch's share of the landed lines and the landed share of the patch's, the minutes to the first and the last commit of code on the rung's branch, the skeptic's repairs of code, and the minutes by kind of work (`w_` the worker's, `s_` the skeptic's; `w_model` and `s_model`: the time in which the model answered, which is also inside the kinds) |
| `runs.tsv` | a line for each run: the minutes with an agent at work, the rungs' part, the merge, the gates with reviews, judges and repairs, the landing, how many rung agents ran at once, the longest rung |
| `summary.txt` | the medians and means that the report quotes |
| `common.py` | the runs, and which brief carried which patch: the one judgement in here |
| `classify.py` | how a call is put under a kind of work |

`skeptic's repairs of code` counts the fixes that a skeptic itself called a defect and that touch the source or the library. 42 A's five hold one repair of its own repair.

The scripts read the transcripts through `sources.py` and the run list of the workflow study, `../../workflow-redesign-2026-12-23/evidence/05/`. The branches `wip/rung-*` must still exist on `origin` for the minutes to the last commit of code.
