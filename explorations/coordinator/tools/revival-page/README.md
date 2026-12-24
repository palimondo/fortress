# The revival page's update at a landing

`update.py` keeps the block "Where it stands" of the revival page current, with no prose written by hand, and writes the same values, with each phase's batches and rungs, to a state file that programs read. The page's text is `explorations/coordinator/process-engineering/revival-story.md` and its rendered page `revival-story.html` beside it. In both, the block sits between `<!-- stand:begin -->` and `<!-- stand:end -->`, in a fixed form: a bold heading line naming the landing's batch and date, then eight bullets (Phase, Checker count, Distance, Native bindings that both implementations can call, microGPT under the interpreter, microGPT on the compiler, Speed, Next). The script changes only the values; the words around them are the form's. The form had seven bullets, without Speed, until the restatement of PLAN's phases on 2026-12-15; the script still reads a block in that form, and its run replaces it.

Run from the repository root:

    python3 explorations/coordinator/tools/revival-page/update.py --check          # print the values, the block and the state file; change no file
    python3 explorations/coordinator/tools/revival-page/update.py                  # rewrite the block, add the chart's row, regenerate the chart, write the state file
    python3 explorations/coordinator/tools/revival-page/update.py --landing 26 --run-start 2026-11-06T09:12

- `--check` reads the values, prints them with their sources, the block in the Markdown form and the state file, says for each file whether its block is the same word for word and for each copy of the state file whether it is the same byte for byte, and gives the alt text's last day beside the data's. It also makes each row that `landings.csv` lacks, at `--run-start base` where no other start is given, so that a landing record whose form changed stops the check as it would stop the run. It writes nothing.
- `--landing N` names the batch as the record names it, such as `31b`, the second run of climb batch 31; by default, the last landed batch that PLAN names. For a batch that is not PLAN's last, the count, the distance, the quick checks and the tests come from its gate summary alone, and the phases, the native bindings, the speed and the next batch are today's; a gate summary without `# microgpt-compiled` lines, before climb batch 41, stops the script.
- `--pages` writes only the GitHub Pages copy (below) from the HTML, the chart and the state file as they are, and changes nothing else.
- `--run-start` gives the run start of a landing that `landings.csv` does not hold yet: `YYYY-MM-DDTHH:MM` (UTC), the first line of the run's first agent in its transcripts, as the other rows have it; or `base`, the time of the base commit that the batch's gather record names, a proxy that the row's note then states. Without it, a missing row stops the script. A time given here is the named landing's alone: a missing row of an earlier landing (below) takes `base`, and with a time the script stops.

A real run rewrites the block in both files (the HTML's heading and bullets keep their tags: `<p><strong>`, `<ul>`, `<li><strong>Label:</strong>`), adds to `process-engineering/record-growth/landings.csv` each row that it lacks, first that of each landing whose line in the landed form records an earlier landing commit, in the order of the commits' times, then the landing's own, runs `record-growth/measure.py` and then `chart.py` (`record-growth/README.md`), writes the state file `record-growth/state.json` (below) after them, so that `per-batch.csv` holds the landing, sets the end of the date range in the alt text of the HTML's chart, "commit by commit from 09-08 to MM-DD", to the last day of `series.csv` (the day the chart's title ends with) and leaves the rest of the alt text as it is, writes the GitHub Pages copy (below), and prints what changed and the two steps for the coordinator: the commit of the page's two files, `landings.csv`, `record-growth.png`, `state.json` and the Pages copy's page, chart and `state.json`, named; and the page's republish with the Artifact tool, `revival-story.html` with `record-growth.png` as its supporting file, to the page's URL (`PAGE_URL` in the script). `measure.py` also rewrites its five data files (`series.csv`, `changes.csv`, `by-day.csv`, `top-additions.csv`, `per-batch.csv`); the printed note names them for the same commit. The script does not commit and does not publish.

## The GitHub Pages copy

GitHub Pages serves the repository's `docs/` folder from `main`, at https://palimondo.github.io/fortress/revival-story/ once `main` is pushed. `revival-story.html` has no doctype, `html`, `head` or `body` tags, since the artifact service wraps it, so every time the script rewrites the HTML it also writes, under `docs/`:

- `revival-story/index.html`: the page as a whole document: `<!doctype html>`, `<html lang="en">`, a head with the charset, a viewport meta with `viewport-fit=cover` and the `<title>` taken from the file, then the rest of the file, unchanged, as the body (its `<style>`, the font links, the page, the scripts);
- `revival-story/record-growth.png`: a copy of the chart, so that the page's relative `src` works;
- `revival-story/state.json`: a copy of `record-growth/state.json`, the file that the curator's Home Screen widget fetches (`process-engineering/fortress-widget-handover-2026-12-15.md`);
- `.nojekyll`, empty, so that GitHub serves the files as they are;
- `index.html`: a meta refresh to `revival-story/`.

## The state file

`record-growth/state.json`, copied to `docs/revival-story/state.json`: the block's values as JSON, in the schema of the widget session's handover, its Proposal A (`process-engineering/fortress-widget-handover-2026-12-15.md`), with `"rungs"` beside each phase's `"batches"`, `"rungs_before_plan"` beside `"batches_before_plan"`, and an array `"rungs"` of every landed rung. One key a line, each phase and each rung on a line of its own; a value that is not known is `null`, and its key stays. For climb batch 41:

```json
{
  "schema": 1,
  "batch": "41",
  "landed_at": "2026-12-12T10:48:17Z",
  "commit": "b8fccfd90",
  "phases": [
    {"n": 1, "name": "What is decided", "status": "done", "batches": 2, "rungs": 4},
    ...
    {"n": 6, "name": "microGPT fast", "status": "active", "batches": 3, "rungs": 5}
  ],
  "batches_before_plan": 7,
  "rungs_before_plan": 27,
  "checker_count": 0,
  "distance": 0,
  "bindings": {"both": 377, "of": 405},
  "microgpt": {"walk": {"pass": 3, "of": 3}, "compiled": {"pass": 3, "of": 3}},
  "tests": {"run": 4391, "failed": 0},
  "step_ms": {"c4": 10.81, "c5": 10.05, "java": 0.113, "facts": ["F-508", "F-355"]},
  "next": null,
  "running": null,
  "rungs": [
    {"batch": "ladder climb", "rung": "1", "phase": "0", "label": "Equality in the compiler prelude"},
    ...
    {"batch": "batch 41", "rung": "T", "phase": "6", "label": "arms run in line"}
  ]
}
```

- `running`: the climb batch in progress, `{"batch": "44", "rungs": 4, "since": "<UTC>"}`, or `null`. Before a launch `update.py --running 44 --rungs 4` writes this field alone, in both copies, and the launch commit takes them. The run at a landing sets it to `null`, unless it names a batch that no landed line records: the next batch can start before the page is brought to the landing before it, and then the field stays. For a run that is given up, `update.py --running none` does.
- `phases`: one entry for each phase from 1 to the highest `### Phase N.` heading; phase 2b, the repair batch, folds into phase 2, and its state must be phase 2's. `name` and `status` are PLAN's bullet "States.", the name with its first letter capitalized unless it starts with `microGPT`; `status` is `done`, `active` or `open`, and more than one phase can be `active`.
- `batches` and `rungs`: the batches of the plan are the rows of `per-batch.csv` that landed no later than this landing, and each landed-form line that it lacks yet. The 7 rows before climb batch 5, the landings before the plan's approval of 2026-09-26, are the batches before the plan, `batches_before_plan`, and their rungs `rungs_before_plan`: they belong to no phase. Where `rungs.csv` (below) holds a rung of every batch to this landing, a batch counts to each phase that one of its rungs is in, so with the interleaving one batch can count to several phases, and a phase's `rungs` are its rows there; a rung of the phase `process` counts to none, and a rung of the phase `0` predates the plan and belongs to no phase's tower. Where `rungs.csv` is missing, or lacks a batch, every rung count is `null`, `rungs_before_plan` too, and each batch counts to the phase that it was planned under, so phases 5 and 6, under which no batch was planned, count none of the batches of phase 4 that carried their rungs: phase 1 batch 5; phase 2 batches 6, 6b, 6.5 and 6.5b; phase 3 every row of `per-batch.csv` from batch 7 to batch 22c but those; from climb batch 23 on, the phase of the batch's line in the landed form. The script's table `PHASE_TABLE` and `PHASE_3_RANGE` holds the first three, from PLAN's paragraphs of phases 1 to 3, since no line in the landed form names them.
- `microgpt.walk` and `microgpt.compiled`: the programs that pass, of those that ran, by the gate summary's `# microgpt-walk` and `# microgpt-compiled` lines.
- `tests`: the gate summary's table of suites, its tests summed in `run`, its failures and errors in `failed`.
- `step_ms`: PLAN's bullet "Speed.", with the facts that it cites.
- `next`: the planned batch that the bullet Next names, or `null` where no batch is planned.
- `rungs`: every row of `rungs.csv`, in its order, as `{"batch", "rung", "phase", "label"}`: the batch as `per-batch.csv` names it, by which a reader joins the landing's time; the rung's name; its phase as a string, since the values include `0`, `2b` and `process`; and its brief label. The file's landing commit and time are left out. Where `rungs.csv` is missing, the array is empty.
- `yardsticks`: present only where `record-growth/yardsticks.csv` exists (header `program,step_ms,positions,measured_utc,report`): every row, in its order, as `{"program", "step_ms", "positions"}`, the training step in ms and the positions it computes, with no prose; a header not that one, an empty or repeated program, a value that is not a positive number, a time not `YYYY-MM-DDTHH:MMZ` or a report that is not a file of the repository stops the script.

`rungs.csv`, written by the rung classification (`record-growth/rungs-classification.md`), has the header `batch,landing_commit,landing_utc,rung,phase,label`, one row for each landed rung, its phase one of `0`, `1`, `2`, `2b`, `3`, `4`, `5`, `6` and `process`, where `0` is a rung of a landing before the plan. The script joins a rung to its batch by the landing commit, and counts a rung of a batch before the plan to `rungs_before_plan` whatever its phase cell holds. A header that is not that one, a phase that is not one of those, or the phase `0` on a batch of the plan stops the script; the file's absence, or a landing it does not cover yet, does not.

## Where each value comes from

| Value | Source | Read |
|---|---|---|
| The landed batch | `explorations/coordinator/PLAN.md`, "Where we stand", the live thread: "At the last landed gate, climb batch N's (`commit`)" | or `--landing` |
| Its commit and date | The batch's line in the landed form, "**Climb batch N**, phase P's ... batch, landed YYYY-MM-DD at `commit`", N as the record names the batch (`31b`), which the landing writes into `PLAN-history.md` under its heading (PLAN.md keeps no landed batch's line since its consolidation of 2026-12-07); read in `PLAN-history.md` and `PLAN.md` together, where every line of one batch must give the same phase, date and commit | checked against the live thread's commit; `git show -s` of the commit, whose UTC date must be the line's; `git show --name-only` of it must record the batch's gate summary |
| The phases' states and names | PLAN.md, "The phases", its preamble: the bullet "States.", a run of entries "Phase N, NAME: STATUS." or "Phase N, NAME: STATUS, WORDS.", STATUS `done`, `active` or `open` | each `### Phase N.` heading named once; a sub-phase such as 2b in the state of its phase; at least one phase active. The bullet Phase names the active phases, the highest first, each with its WORDS, then the phases done and still to come |
| Of how many phases | PLAN.md, the highest `### Phase N.` heading | |
| The interleaving | PLAN.md, "The phases", the bullet "Interleaved.": "Since YYYY-MM-DD one batch can carry rungs of phases A, B and C." | each phase named in "States." |
| Checker count | `explorations/compile-ladder/climb-batch-N/gate/summary.txt`, the line `# checker COUNT ...`, its last number | must equal the live thread's "the checker count C" |
| Distance | the same summary, the line `# distance DISTANCE ...`, its last number | must equal the live thread's "the distance is D" |
| Its one open reading | PLAN.md, phase 3: "The zero over the fourteen rests on one reading he has not confirmed" | |
| Native bindings, "N of 449" | FACTS, `explorations/coordinator/tools/facts-extract.sh 'F-32'`, the count in the entry's body: "... N of the one library's T live bindings name a helper." | N plus the entry's "the other M name glue classes" must make T |
| microGPT under the interpreter | the summary's `# microgpt-walk VERDICT:` and `rc=` lines, two of each until climb batch 39 (flat, APL) and three from it (with the Fable form of C5; `tools/mg-run.sh`), each rc line naming its program | each must read "K PASS, 0 FAIL of K -- ALL PASS" with rc 0 |
| microGPT on the compiler | the summary's `# microgpt-compiled VERDICT:` and `rc=` lines, which the commit stage writes since climb batch 41 (`tools/mg-compiled.sh`), and its line `# microgpt-compiled all N: ... passed=K of N` | the total must agree with the checks; a program that fails is named as failing, since the compiled check is report-only |
| Tests | the summary's table of suites: tests, failures, errors | state file only |
| Speed | PLAN.md, "Where we stand", the bullet "Speed.": "On climb batch N's landed tree (`commit`), microGPT's steady compiled training step takes X ms for C4 and Y ms for C5 at one thread (F-a), against Z ms for the pure-Java step with Adam (F-b): about P and Q times" | the commit must be batch N's landing in the landed form; P and Q must be X/Z and Y/Z rounded |
| The landing's run start and its rungs' commits, for a new row of `landings.csv` | `explorations/compile-ladder/climb-batch-N/RECORD.md`: its table with the header "Rung, Slug, Branch head, Commit on `main`", under whatever heading, and the base commit that it names ("cut from `X`") | the table once, each of its rows ending in a commit |
| Next | PLAN.md, "The phases": the first planned batch in PLAN's order, whatever its subject: a batch line `**Climb batch N**, ...` that is not in the landed form and that no landed line records, or a run 2 that a landed line in PLAN names, "Its run 2 is climb batch Nb, ...", while no line of Nb is in the landed form (a batch planned both ways is one); with none, PLAN.md, "Where we stand", the opening of the bullet "Next.": "No batch is planned yet; the next is WHAT, once the curator launches it." | a planned line that says "run N of `coordinator/CLIMB-BATCH-M.md`", or a run 2 that a landed line names, gives "batch Nb, the second run of batch N." ("third" for run 3); another line of its own gives "batch N, once the curator approves it.", or "batch N, which the curator has approved." where the line records "on his go" or "on the same go"; with no planned batch, the bullet reads "no batch is planned yet; the next is WHAT, once the curator launches it."; `--check` names the planned batches after the first |
| Phases' batches and rungs | `record-growth/per-batch.csv`, its columns batch, landing_commit and landing_utc; `record-growth/rungs.csv`, where it covers every batch of the plan; the fixed table of phases 1 to 3 and the landed-form lines where it does not ("The state file", above) | state file only; a row of `per-batch.csv` that no source gives a phase stops the script |

## When it stops

Each source is parsed by its present form. Where a sentence is missing, appears twice, or reads otherwise, the script names the source and the form it expected, and stops with exit code 2, writing nothing; it does not guess. It stops too where the values call for words the block's form does not have: a quick check under walk that fails, a gate summary without the compiled check's lines, a distance other than 0, more than one open reading, two landed lines of one batch that disagree, no phase active, a sub-phase in another state than its phase, a speed whose ratios do not follow from its numbers, no planned batch while "Next." does not open in its form, a block in either file that is no longer the heading and the eight labelled bullets (or the seven of the form before 2026-12-15), or an HTML page without exactly one `<img src="record-growth.png">` whose alt text reads "commit by commit from MM-DD to MM-DD". Then the form is a new decision, and this script changes with it.

## Git reads

Every git read names its commit or its range: `git rev-parse --show-toplevel`, `git show -s` and `git show --name-only` of the landing commit, `git show -s` of each landed line's commit (the landings' order, and a landing that `per-batch.csv` lacks yet), `git show --name-only` of an earlier landing's commit whose row it adds, and `git show -s` of a gather record's base. `measure.py`'s reads are bounded as `record-growth/README.md`, "Method and limits", says.
