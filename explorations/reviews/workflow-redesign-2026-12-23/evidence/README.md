<!-- The inputs of ../REPORT.md, the study of the climb batch workflow before its redesign for speed, begun on 2026-12-23: the question, the curator's words, what each report and folder here holds, and what comes next. A path in these files that begins with evidence/ starts at the folder above. -->

# The inputs of the workflow study

## The question

Which parts of the climb batch workflow can share slow work or run beside each other, and what holds each part in its place? The study comes before any change, so that no change breaks something whose reason was forgotten. It is kept whole, so that the next change of the workflow starts from here and not from the transcripts.

## The curator's words, 2026-12-23, UTC, slips of dictation repaired

- 03:21: "Can't we speed up tail end of climb batch workflow by parallelizing independent parts?" And at 03:23: "You've said that gather was doing same test runs like gate after it. Can't [they] run beside each other? The record update part alongside the tests suite?"
- 03:28, on a code fix that writing the record might turn up: "This should never happen?!?"
- 03:30: "What? Archeology on workflow design and evolution. My words and [asks, your choices?] since the start of the project. Then we'll discuss how and why"
- 03:39: "For the redesign of the workflow to speed it up, run as many archeology and technical research process as you need to establish solid ground for what we did change things and how. Not just last batch, but each evolution of the workflow at crucial points. So that you have full context for constraints of the design. I['m] worry[ied] you'll accidentally break a working system out of ignorance."
- 03:41: "We are trying to amortize cost of slow serial parts. But not compromise integrity. The caches are one of the issues. We had techniques for cloning it for workers … but design that runs baseline and the modified build against one library changed things substantially (that's until the switch over is finished)"
- 03:44: "This is turning into workflow engineering. [Gather] inputs into evidence folders and produce a report at the end as well, so that we don't have to go archeology next time."
- 04:2x, on the list of asks not carried out in report 01: "You seem to be over correcting from the scout's archeology of my words. One full gate at the tail is OK!" So the one full gate at the end of a batch stands, and no test leaves it. Report 01's first item under "not built", a test run chosen by what changed (17 September), was answered that same day by one gate for several rungs, which he called "fully in line with this": it is no open ask.

- 04:59, on the end of the batch: "Aspect of this job is also token economy: worker's KV cache lasts 5 minutes". The statistics of it over all batch runs are evidence `08`.
- 07:43, on the prompt cache: "It's worth consolidating it in one place."
- 08:40, on step 7: "Didn't we investigate running these in parallel at the count of threads equal cores?"
- 09:0x: "You know we have the 120s gate to catch regressions in the compiler speed. Such extreme case sitting outside and nobody tells me about that?!?"

## What is here

- `../REPORT.md`, the result, the one file that INDEX names: the constraints of the design in one map, each with its reason and whether the reason still holds; what was decided with the curator, and why; what changed in the workflow, and what each change saved.
- `01-words-and-choices.md`: what the curator asked for and what was built, at each turning point since August 2026.
- `02-the-gate.md`: why each step of the gate stands where it stands, and what the steps share.
- `03-around-the-gate.md`: the stages from the launch to the push, and what a resumed run needs.
- `04-what-went-wrong.md`: each time that the workflow itself failed, and the guard that came of it.
- `05-where-the-time-went.md`, with `times.tsv`: each stage's time in every batch.
- `06-first-changes-held.md`, with `patches/`: five changes drawn before the study began, held back, and what they rest on.
- `07-builds-and-caches.md`: each slow build, who repeats it, how caches are copied, and what the second library added.
- `08-tokens-and-waits.md`: what agents lost in tokens because a wait outlived the prompt cache, in every batch run, and the one place for what is known, decided and tried about that cache. Written after `../REPORT.md`, whose section 10 takes it in.
- `10-build/`: what was then built, in `NOTES.md`: each step with its check, what was left, the trials that are still to run; and the list of the roles' old sentences with the place of each. Of `patches/`, `C` and `E` are in it, `D` waits for a gate on the branch `wip/testfast-longest-track-first`, and `A` and `B` were overtaken.
- `NN/`: what the report of that number rests on, in a form that outlives the sources: quoted messages with their times, extracts of logs and journals, the scripts that made a figure. `00-start/` holds the common brief, the first reading of climb batch 42d's end, `tests-at-once.md` on every earlier try to run tests side by side, and the comparison of the gate's two builds of the one library.

## What comes next

1. The reports are brought into one map of constraints: done, `../REPORT.md`.
2. The coordinator discusses it with the curator: how the workflow came to be, and why.
3. The redesign is drawn on the map, and each change says which constraint it keeps and which it removes. It takes in the roles' texts moved out of the batch script into files of their own, so that a correction reaches the agents that start later in a run: `explorations/coordinator/PLAN.md` holds that design since 2026-12-22, and his word of 04:3x on 12-23 places it here: "[Our] rewrite of the workflow now is the opportunity to do it."
4. The decisions and what each change saved go into `../REPORT.md`, section 8. What the first run after the study showed is in its section 10.
