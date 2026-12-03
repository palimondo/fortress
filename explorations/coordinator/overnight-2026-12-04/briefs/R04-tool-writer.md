<!-- The brief of the Opus writer of the night of 2026-12-04 who words the Fable judges' design of the re-sort into the clarity workflow's briefs, and writes the arguments of the pilot's second run and of every chunk's run. -->

# The design, worded into the tool

Read `explorations/coordinator/overnight-2026-12-04/briefs/00-common.md` first, then `GOAL.md` beside it. Tier: Opus, effort xhigh.

## The problem

The re-sort of FACTS runs on the clarity workflow's re-sort mode, `explorations/coordinator/tools/record-clarity/` (its README, "The re-sort of FACTS", and `resort.md`), which a worker built for the re-sort (`explorations/coordinator/process-engineering/resort-pilot-prep-2026-12-03.md`). Its pilot ran once on the chunk `inference` (`explorations/coordinator/resort-pilot-2026-12-03/evidence/inference/`, its test in `explorations/coordinator/overnight-2026-12-04/tests/pilot-1/`). Two Fable 5.1 judges then judged the pilot and designed the best form of an entry and of the consolidation's steps, one from the reader's side and one from the record's upkeep: `judge/R03-reader.md` and `judge/R03-upkeep.md`. Fable writes no text that goes into the record or a brief; you word their design into the tool. Tonight the pilot runs again on your briefs, and the other chunks of the sorting map run on them side by side, so what you write is what every chunk is written by.

## What you do

1. Read both judgements whole, then the tool's README, script and briefs. Where the two judges agree, word it. Where they differ, take the side that the test's evidence and `GOAL.md` support, and list each difference with your reason.
2. Word each correction into the brief that the stage reads, at the place that the judges name, in the briefs' register (plain short sentences, halfway to ASD-STE100). Correct what exists; add no stage or tool unless a judge shows that no stage can do the job, and then say so. Give principles, not lists of cases: the curator rejects rules that grow by cases.
3. Whatever the judges say, the writer's and the judge's briefs carry the curator's rule of 2026-12-03, 23:2x: a claim, or a whole entry, that changes no decision of the coordinator or a worker is removed, its whole text kept in the history that `record.py` writes; and a removal is judged by that test, not counted as a loss.
4. A part of the design that bends a decision of the curator's (the judges' item 5) does not go in: list it for him.
5. If a rule that you word contradicts `.claude/skills/coordinator/references/record.md`, "What an entry is", which the tool's briefs also read, make the brief say which one the re-sort follows. The skill is brought in line later tonight, by its own method.
6. If you change `record-clarity.js`, parse it as the Workflow harness does (the body of an async function, `export const meta` made `const meta`, with `args`, `agent`, `pipeline`, `parallel`, `phase` and `log` as parameters) and run it once with stubbed agents.
7. Tonight the chunks run side by side, so the README's rule that the giving chunk writes a receiver in a later chunk cannot hold: each part that crosses chunks is written once, by the chunk that holds the receiver, and the giver keeps the claim until the receiver's chunk lands, when the applier cuts it. The plans of the eleven other chunks already follow that rule (`briefs/P01-chunk-plans.md`; the plans in `runs/chunks/<chunk>/plan.md`). Word it into the README's "The re-sort of FACTS" and `resort.md`, with whatever the judges' design changes in what a plan holds, and bring the eleven plans in line with that design where it changes them.
8. Write the arguments of the next runs, in the tool's argument form (as `explorations/coordinator/resort-pilot-2026-12-03/runs.json` used it for the pilot), into `explorations/coordinator/overnight-2026-12-04/args/`:
   - `R05-pilot-2.json`: the chunk `inference` again, `out` `/home/user/fortress/explorations/coordinator/overnight-2026-12-04/runs/pilot-2/`, stream `pilot-2`; copy its `plan.md` to `runs/pilot-2/inference/plan.md`, its head brought to the rule of item 7 (its receivers F-408, F-342 and F-65 are written by their own chunks);
   - `C-run-A.json` to `C-run-D.json`: the other eleven chunks of `explorations/coordinator/sorting-map-2026-12-02/MAP.md`, section 6, with their entries in the map's order, `out` `/home/user/fortress/explorations/coordinator/overnight-2026-12-04/runs/chunks/`, each run its own stream named as its file (`run-A` ...). Spread them by value: `make-args.py`'s `OTHERS` list orders them by how often the work cites their entries. The first four open the four runs, in that order; the next four come second; the last three third, in `run-A` to `run-C`.
9. Commit the tool's changed files, the plans and the args files, and push `main`.

## Your report

`explorations/coordinator/overnight-2026-12-04/reports/R04-tool-writer.md`: each correction with its brief, its old and new words and its ground in the judgements; each difference between the judges and the side you took; what waits for the curator; the args files. Commit it with the rest.

## Your final message

The commit; the briefs changed, one line each; the args files; what waits for the curator, one line each.
