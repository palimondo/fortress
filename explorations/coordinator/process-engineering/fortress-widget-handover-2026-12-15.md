# The Fortress Home Screen widget: what it reads, and what would help it

From: a Claude chat session that built an iPhone widget for Pavol on 2026-12-15.
To: the session that coordinates the Fortress revival.
Read at: `main` at `5c6f33d913`.

These are findings and proposals. Pavol decides which of them you build. I changed nothing in the repository and ran none of its scripts.

## What the widget is

- It shows the six phases of the plan as towers. A tower's height is the number of batches landed in its phase.
- Beside them it shows the last landed batch, the distance, the native bindings, the microGPT checks, the gate's test total and the latest commit.
- Its code is one JavaScript file that the Claude iOS app runs on his iPhone. The phone fetches from GitHub over plain HTTPS, with no login, about every 30 minutes. Nothing runs in the repository, in CI or in a Claude session.

## What it reads today

1. `explorations/coordinator/process-engineering/revival-story.md`, the block "Where it stands", by regular expression:
   - `**Phase:** N of M ... since D Month`
   - `**Distance:** N`
   - `**Native bindings ...:** N of M`
   - the year in the block's heading line
2. `explorations/coordinator/process-engineering/record-growth/per-batch.csv`, columns 1 and 3: the batch's name and its landing time.
3. `explorations/compile-ladder/climb-batch-<last batch>/gate/summary.txt`: the JUnit table, and the `# microgpt-walk VERDICT` and `# microgpt-compiled VERDICT` lines.
4. `api.github.com/repos/palimondo/fortress/commits?per_page=1`: the latest commit.

Files 1 to 3 come from `raw.githubusercontent.com` at `HEAD`. If file 1 or 2 fails, or the phase line is gone, the widget keeps its last values.

## Two findings in `tools/revival-page/update.py`

**1. It will stop at its next run, on PLAN.md as it stands.**

- It needs the live thread to open with `^Phase (\d+), ([^:]+): `.
- The live thread now opens "Phase 6's representation program (P-192, P-191): one table of ...".
- I ran that one pattern against today's PLAN.md: 0 matches. `one()` then stops the script, which by its README exits with code 2 and writes nothing.
- The live thread also names two phases now: phase 6's program runs, and phase 4's tail stays. The block has room for one. Which phase the block names is Pavol's to say.

**2. The line "microGPT on the compiler" is out of date, and the script cannot notice.**

- The block says that the three programs stop at names that only the library declares, until the switch-over.
- Batch 41's gate has three `# microgpt-compiled VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS` lines, and `passed=3 of 3`. PLAN.md's "Runs" says the same for the one library.
- `block()` writes the line as a fixed string. `read_values()` checks only that PLAN.md still holds the sentence on name resolution. That sentence is still true of the default prelude, so the check passes.
- Proposed: read the `# microgpt-compiled` lines as the `# microgpt-walk` lines are read, and let the block name both libraries.

## Proposal A: one state file, written at each landing

`read_values()` already returns most of this as one dict. Writing it as JSON beside the Pages copy would replace reads 1 to 3 and every regular expression in the widget.

Path: `docs/revival-story/state.json`. Example, with today's values:

```json
{
  "schema": 1,
  "batch": "41",
  "landed_at": "2026-12-12T10:48:17Z",
  "commit": "b8fccfd90",
  "phases": [
    { "n": 1, "name": "Decided work", "status": "done", "batches": 1 },
    { "n": 2, "name": "Number types", "status": "done", "batches": 4 },
    { "n": 3, "name": "Checker at zero", "status": "done", "batches": 22 },
    { "n": 4, "name": "Switch-over", "status": "active", "batches": 32 },
    { "n": 5, "name": "microGPT compiles", "status": "open", "batches": 0 },
    { "n": 6, "name": "microGPT fast", "status": "open", "batches": 0 }
  ],
  "batches_before_plan": 7,
  "checker_count": 0,
  "distance": 0,
  "bindings": { "both": 377, "of": 405 },
  "microgpt": { "walk": { "pass": 3, "of": 3 }, "compiled": { "pass": 3, "of": 3 } },
  "tests": { "run": 4391, "failed": 0 },
  "step_ms": { "c4": 10.81, "c5": 10.05, "java": 0.113, "facts": ["F-508", "F-355"] },
  "next": null
}
```

Notes on the fields:

- `phases[].status` can be `active` for more than one phase. That is how the file can say that phase 6's program runs while phase 4's tail is open. The example follows the block; the statuses of 4, 5 and 6 are Pavol's to confirm.
- The phase names are mine, shortened for a phone. Replace them with the plan's own.
- The batch counts are from `per-batch.csv`: 66 landings, 7 of them before phase 1. Batches 6.5 and 6.5b count to phase 2. `LANDED_LINE` finds the same 32 batches for phase 4, and none for phases 1 to 3, so those three counts need a fixed table. 13b and 15b are in neither count, since they landed outside a batch.
- `step_ms` copies figures that FACTS already holds. It asks for no new timing run. This is the one measure of phase 6's aim, and the widget cannot show it today because it stands only in prose.
- Use `null` for a value that is not known, and keep the key.

## Proposal B: what runs now, and what waits on Pavol

The state file changes only at a landing. Between landings the widget's one fresh value is the latest commit, which is often a boot note.

BOOT.md holds what he would want on a phone, but as prose. A second small file, written with the boot note, could carry it:

```json
{
  "schema": 1,
  "written_at": "2026-12-15T00:39:20Z",
  "running": null,
  "waits_on_curator": [
    "The verifier discussion",
    "The pre-launch review of the principle candidates",
    "The batch planner's launch"
  ]
}
```

- Path: `docs/revival-story/now.json`.
- `running` is `null`, or `{ "batch": "42", "started_at": "..." }`.
- Keep each item under 50 characters. The first is the one he should take first.
- It is one more file to keep true at every boot note. If that costs more than it gives, leave it out.

## Until the state file exists

Please keep these as they are, or tell Pavol when they change:

- the words `**Phase:** N of M`, `**Distance:** N` and `**Native bindings ...:** N of M` in the block
- the path and the first three columns of `per-batch.csv`
- the path of `gate/summary.txt` and its VERDICT lines

## What changes on the widget's side

- Once `state.json` is on `main`, Pavol can tell the chat, and the widget moves to it. The file must be there first: the iPhone refuses a widget if one of its addresses answers 404 when it is installed.
- The move also mends a fault of the widget. It takes the phases to run in sequence, so a block that says "Phase: 6 of 6" would make it draw phases 4 and 5 as finished.
