# The revival page's update at a landing

`update.py` keeps the block "Where it stands" of the revival page current, with no prose written by hand. The page's text is `explorations/coordinator/process-engineering/revival-story.md` and its rendered page `revival-story.html` beside it. In both, the block sits between `<!-- stand:begin -->` and `<!-- stand:end -->`, in a fixed form: a bold heading line naming the landing's batch and date, then seven bullets (Phase, Checker count, Distance, Native bindings that both implementations can call, microGPT under the interpreter, microGPT on the compiler, Next). The script changes only the values; the words around them are the form's.

Run from the repository root:

    python3 explorations/coordinator/tools/revival-page/update.py --check          # print the values and the block; change no file
    python3 explorations/coordinator/tools/revival-page/update.py                  # rewrite the block, add the chart's row, regenerate the chart
    python3 explorations/coordinator/tools/revival-page/update.py --landing 26 --run-start 2026-11-06T09:12

- `--check` reads the values, prints them with their sources and the block in the Markdown form, says for each file whether its block is the same word for word, and gives the alt text's last day beside the data's. It writes nothing.
- `--landing N` names the batch as the record names it, such as `31b`, the second run of climb batch 31; by default, the last landed batch that PLAN names. For a batch that is not PLAN's last, the count and the distance come from its gate summary alone, and the phase, the native bindings and the next batch are today's.
- `--pages` writes only the GitHub Pages copy (below) from the HTML and the chart as they are, and changes nothing else.
- `--run-start` gives the run start of a landing that `landings.csv` does not hold yet: `YYYY-MM-DDTHH:MM` (UTC), the first line of the run's first agent in its transcripts, as the other rows have it; or `base`, the time of the base commit that the batch's gather record names, a proxy that the row's note then states. Without it, a missing row stops the script. A time given here is the named landing's alone: a missing row of an earlier landing (below) takes `base`, and with a time the script stops.

A real run rewrites the block in both files (the HTML's heading and bullets keep their tags: `<p><strong>`, `<ul>`, `<li><strong>Label:</strong>`), adds to `process-engineering/record-growth/landings.csv` each row that it lacks, first that of each landing whose line in the landed form records an earlier landing commit, in the order of the commits' times, then the landing's own, runs `record-growth/measure.py` and then `chart.py` (`record-growth/README.md`), sets the end of the date range in the alt text of the HTML's chart, "commit by commit from 09-08 to MM-DD", to the last day of `series.csv` (the day the chart's title ends with) and leaves the rest of the alt text as it is, writes the GitHub Pages copy (below), and prints what changed and the two steps for the coordinator: the commit of the page's two files, `landings.csv`, `record-growth.png` and the Pages copy's page and chart, named; and the page's republish with the Artifact tool, `revival-story.html` with `record-growth.png` as its supporting file, to the page's URL (`PAGE_URL` in the script). `measure.py` also rewrites its five data files (`series.csv`, `changes.csv`, `by-day.csv`, `top-additions.csv`, `per-batch.csv`); the printed note names them for the same commit. The script does not commit and does not publish.

## The GitHub Pages copy

GitHub Pages serves the repository's `docs/` folder from `main`, at https://palimondo.github.io/fortress/revival-story/ once `main` is pushed. `revival-story.html` has no doctype, `html`, `head` or `body` tags, since the artifact service wraps it, so every time the script rewrites the HTML it also writes, under `docs/`:

- `revival-story/index.html`: the page as a whole document: `<!doctype html>`, `<html lang="en">`, a head with the charset, a viewport meta with `viewport-fit=cover` and the `<title>` taken from the file, then the rest of the file, unchanged, as the body (its `<style>`, the font links, the page, the scripts);
- `revival-story/record-growth.png`: a copy of the chart, so that the page's relative `src` works;
- `.nojekyll`, empty, so that GitHub serves the files as they are;
- `index.html`: a meta refresh to `revival-story/`.

## Where each value comes from

| Value | Source | Read |
|---|---|---|
| The landed batch | `explorations/coordinator/PLAN.md`, "Where we stand", the live thread: "At the last landed gate, climb batch N's (`commit`)" | or `--landing` |
| Its commit and date | The batch's line in the landed form, "**Climb batch N**, phase P's ... batch, landed YYYY-MM-DD at `commit`", N as the record names the batch (`31b`), which the landing writes into `PLAN-history.md` under its heading (PLAN.md keeps no landed batch's line since its consolidation of 2026-12-07); read in `PLAN-history.md` and `PLAN.md` together, where every line of one batch must give the same phase, date and commit | checked against the live thread's commit; `git show -s` of the commit, whose UTC date must be the line's; `git show --name-only` of it must record the batch's gate summary |
| The phase, its end | PLAN.md, the live thread: "Phase P, the switch-over:" | |
| Of how many phases | PLAN.md, the highest `### Phase N.` heading | |
| Since when | The phase's first batch line in the landed form: "phase P's first batch, landed YYYY-MM-DD", in `PLAN-history.md` or `PLAN.md` | |
| Checker count | `explorations/compile-ladder/climb-batch-N/gate/summary.txt`, the line `# checker COUNT ...`, its last number | must equal the live thread's "the checker count C" |
| Distance | the same summary, the line `# distance DISTANCE ...`, its last number | must equal the live thread's "the distance is D" |
| Its one open reading | PLAN.md, phase 3: "The zero over the fourteen rests on one reading he has not confirmed" | |
| Native bindings, "N of 449" | FACTS, `explorations/coordinator/tools/facts-extract.sh 'F-32'`, the count in the entry's body: "... N of the one library's T live bindings name a helper." | N plus the entry's "the other M name glue classes" must make T |
| microGPT under the interpreter | the summary's `# microgpt-walk VERDICT:` and `rc=` lines, two of each until climb batch 39 (flat, APL) and three from it (with the Fable form of C5; `tools/mg-run.sh`) | each must read "K PASS, 0 FAIL of K -- ALL PASS" with rc 0 |
| microGPT on the compiler | PLAN.md, "Where we stand", the runs: "On the compiled path microGPT's ... components stop at name resolution until the switch-over" | |
| Next | PLAN.md, "The phases": the first planned batch in PLAN's order, whatever its subject: a batch line `**Climb batch N**, ...` that is not in the landed form and that no landed line records, or a run 2 that a landed line in PLAN names, "Its run 2 is climb batch Nb, ...", while no line of Nb is in the landed form (a batch planned both ways is one); with none, POSITIONS, `facts-extract.sh 'P-33'`, the headline's clause "and the rest of the switch-over takes ... first." | a planned line that says "run N of `coordinator/CLIMB-BATCH-M.md`", or a run 2 that a landed line names, gives "batch Nb, the second run of batch N." ("third" for run 3); another line of its own gives "batch N, once the curator approves it.", or "batch N, which the curator has approved." where the line records "on his go" or "on the same go"; with no planned batch, the bullet reads "no batch is planned yet; by the curator's decision, the rest of the switch-over takes ... first.", the clause as P-33 gives it; `--check` names the planned batches after the first |

## When it stops

Each source is parsed by its present form. Where a sentence is missing, appears twice, or reads otherwise, the script names the source and the form it expected, and stops with exit code 2, writing nothing; it does not guess. It stops too where the values call for words the block's form does not have: a quick check that fails, a distance other than 0, more than one open reading, two landed lines of one batch that disagree, no planned batch while P-33's headline gives no order of the rest of the switch-over, a block in either file that is no longer the heading and the seven labelled bullets, or an HTML page without exactly one `<img src="record-growth.png">` whose alt text reads "commit by commit from MM-DD to MM-DD". Then the form is a new decision, and this script changes with it.

## Git reads

Every git read names its commit or its range: `git rev-parse --show-toplevel`, `git show -s` and `git show --name-only` of the landing commit, `git show --name-only` of an earlier landing's commit whose row it adds, and `git show -s` of a gather record's base. `measure.py`'s reads are bounded as `record-growth/README.md`, "Method and limits", says.
