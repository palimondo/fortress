<!-- The order of the night of 2026-12-04, which the curator's go of 23:2x UTC on 2026-12-03 opened: the FACTS re-sort and the landing workflow as two tracks side by side, each an iteration loop with gates, step by step with each step's wait, tier, verifier and estimate, and the coordinator's action at each gate, for the coordinator to launch the briefs beside it as written. -->

# The night of 2026-12-04: the plan

Written at 23:5x UTC on 2026-12-03, at `main` `b12d2112b`. The pilot's preparation has ended (`process-engineering/resort-pilot-prep-2026-12-03.md`), and its run, R01, runs since 23:49 (`resort-pilot-2026-12-03/runs.json`, `wf_d0496fe7-a2a`). The goal and its gates: `evidence/GOAL.md` beside this file; every worker reads it. The curator's go: held list, 2026-12-03, 23:2x. The budget at 23:38 UTC: 55% of the all-models weekly limit used, 39% of Fable's; both reset at 09:59 UTC. A Fable token also counts against the all-models limit at three to four times an Opus token. The record does not say how many tokens written a per cent is, so the steps are ordered by value: what lands first is worth most.

The stop: no launch after 08:30 UTC; every chunk that lands is applied, checked and pushed by 09:30 UTC.

## How to read this plan

- **Agent**: the Agent tool, in the background, at the tier and effort given, with the prompt `Read your brief and follow it: /home/user/fortress/explorations/coordinator/overnight-2026-12-04/evidence/briefs/<brief>`, followed by the lines that the step names.
- **Fan-out**: the Workflow tool, `scriptPath` `.../overnight-2026-12-04/evidence/fanout.js`, `args` the contents of the arguments file named, as a JSON value. One agent per chunk of the file, two at a time per run; model `fable` runs Fable 5.1 by its identifier.
- **Test**: the Workflow tool, `scriptPath` `.../overnight-2026-12-04/evidence/decision-test.js`, `args` from `evidence/make-args.py test NAME P CHUNK_FOLDER` (two readers in each copy, the pilot's method: `process-engineering/record-test/2026-12-03/README.md`) or `evidence/make-args.py final P Q`. Setup, readers two at a time, a blind grader, a cleanup.
- **Tool**: the Workflow tool, `scriptPath` `/home/user/fortress/explorations/coordinator/tools/record-clarity/record-clarity.js`, `args` the file named: the clarity workflow in its re-sort mode, which a chunk's `plan.md` turns on.
- **Writer**: `explorations/coordinator/tools/skill-writer.sh` from the skills worktree's own copy, in the background, its log under that worktree's `tmp/`.
- At every Workflow launch, add to `evidence/args/runs.json` the run's name, its ID, its arguments file, the time and `main`'s head (`git rev-parse main`): a chunk's test compares against that commit. Write the file first with the night's base, `b12d2112b`, and R01 (base `5efc43139`, the same FACTS).
- The fan-outs' and the tests' agents commit nothing. At each check-in, commit the new files under `evidence/judge/`, `evidence/args/` and `evidence/tests/*/grade/` with the boot note, so that a VM restart that rolls the disk back loses no judgement.
- A chunk is done in its run when its folder holds `final.apply` and the judge's other files (the tool's README); a run's result comes only when all its chunks are done. Look at the folders at each check-in.
- Estimates are tokens written, Opus unless marked Fable. A chunk is the sorting map's (`sorting-map-2026-12-02/MAP.md`, section 6).

## At once

Launch S01 (three fan-out runs), P01 (two fan-out runs) and L01 (Agent). With R01, that is six Workflow runs and one Agent; the two tracks run side by side from here.

## Track R: FACTS

- **R01, the pilot, first run** (running since 23:49, the chunk `inference`; out `resort-pilot-2026-12-03/evidence/`). About 1.25M, ending about 01:00 to 01:20.
- **S01, the tests of decisions written.** Fan-out, Opus high: `evidence/args/S01-a.json`, `S01-b.json`, `S01-c.json`, the eleven chunks other than the pilot's, which has the prep's test. Waits on nothing: the authors read FACTS at the night's base. Verifier: each test's grader, its item 5 (a wrong key). About 3.3M. Gate: a chunk's test runs only once `evidence/tests/<chunk>/questions.md` exists.
- **P01, the chunks' plans.** Fan-out, Opus high: `evidence/args/P01-a.json`, `P01-b.json`. Each chunk's `plan.md`, in `evidence/runs/chunks/<chunk>/`, its head by the night's rule for chunks side by side: the chunk that holds a receiver writes the part, and the giver keeps the claim until then. Waits on nothing. Verifier: R04, who brings the plans in line with the design, and each chunk's K. About 1.6M.
- **R02, the pilot's test**, and **K for pilot-1**, side by side, at R01's end. Test: `evidence/args/T-pilot-1.json` (written: the prep's seven scenarios, two readers in each copy and three openings readers). K: Agent, Opus xhigh, `K-chunk-gate.md`, lines `Your chunk: inference, its folder /home/user/fortress/explorations/coordinator/resort-pilot-2026-12-03/evidence/inference/, its run's start commit 5efc43139, its test evidence/tests/pilot-1/. A Fable judge rules on the decisions.` About 1.2M and 0.45M; the test takes about 75 minutes, seven readers two at a time.
- **R03, the form designed.** Fan-out, Fable 5.1 high: `evidence/args/R03-fable-design.json`, two judges side by side, one from the reader's side and one from the record's upkeep. Waits on R02 and K. Verifier: R07, which judges the design by its second run. About 1.2M Fable. Pilot-1 is not applied now: the second run starts from the same old entries, and its test compares with them. The judges' first lines are kept for G3.
- **R04, the design worded.** Agent, Opus xhigh, `R04-tool-writer.md`. Waits on R03 and P01. Verifier: R05 to R07, the second run on its words, and each chunk's gates. About 0.7M. G2 is its pushed commit, with `evidence/args/R05-pilot-2.json` and `evidence/args/C-run-A.json` to `C-run-D.json`.
- **R05, the pilot again**, and **C-run-A to C-run-D, the other eleven chunks**, five Tool runs side by side at G2, the five that this machine has carried. Each chunk run opens with its most valuable chunk (`evidence/make-args.py`, `OTHERS`, by how often the work cites the chunk's entries). Verifier: per chunk, its test and K. About 1.25M for the pilot and 13.75M for the eleven.
- **R06 and K for pilot-2**, side by side, at R05's end. Test: `evidence/make-args.py test pilot-2 <R05's start commit> evidence/runs/pilot-2/inference/ --questions process-engineering/record-test/2026-12-03/questions.md --key process-engineering/record-test/2026-12-03/key.md --openings` (paths under `explorations/coordinator/`). K: as for pilot-1, with `evidence/runs/pilot-2/inference/`, R05's start commit and `evidence/tests/pilot-2/`. About 1.65M.
- **R07, the pilot judged again.** Fan-out, Fable 5.1 high: `evidence/args/R07-fable-pilot-gate.json`. Waits on R06 and K. About 0.4M Fable. G3: first line `PROVEN`. Then launch the applier for the pilot (lines `The pilot, by R07.`): it lands the second run if R07's second line says `APPLY...`, else the first run if both R03 judges said `APPLY...`, with the union of their holds, else nothing. Send each running K the corrections of R07's item 5 by SendMessage, and put them in the launch lines of the Ks still to come. On `NOT PROVEN`: R04 once more on R07's corrections (its brief, with the line `Second round: evidence/judge/R07-pilot-2.md is your input beside R03; write no args files.`), for the stages not yet run and for the morning; no third pilot run; the chunks still land only by their own gates, and their Ks get R07's item 5.
- **Per chunk, at its end in its run:** its **test** (`evidence/make-args.py test <chunk> <its run's start commit> evidence/runs/chunks/<chunk>/`) and its **K** (Agent, Opus xhigh, lines `Your chunk: <chunk>, its folder evidence/runs/chunks/<chunk>/, its run's start commit <commit>, its test evidence/tests/<chunk>/.`), side by side. About 0.8M and 0.45M a chunk; the test about 50 minutes. Then, if K's second line is `FABLE yes` and the clock is before 08:30, **FJ**: fan-out, Fable 5.1 medium, `evidence/make-args.py fj <chunk> [<chunk> ...]`, about 0.25M Fable a chunk.
- **A, the applier.** Agent, Opus high, `A-apply.md`, one at a time, the only writer of FACTS, POSITIONS, the ledger and their histories while it runs. Launch it at G3 and whenever a verdict says `PASS` or `PASS WITH HOLDS` and no applier runs; it applies every ready chunk, one commit and one push each, the pilot first, then by value. From the first chunk's verdict on, add the line `Wait for more.`: it then waits for the next ready chunk until `NO-MORE-CHUNKS` or 09:20. Verifier: its own checks in one chain before each commit (`record.py check --base`, `ledger.py landing-check`, and `check-index.sh` with no line added to its lists). About 0.6M a launch, two or three launches.
- **R09, the test of the whole.** Test: `evidence/make-args.py final b12d2112b <main's head>`, the twelve scenarios of 2026-11-24, two readers in each copy, a Fable 5.1 grader, as the scores of 35 and 36 against 32 and 33 were graded. Launch at 08:30, or earlier once every chunk that can land has landed. About 0.8M and 0.3M Fable. It measures; it gates nothing.

## Track L: the landing

- **L01, one run, and the trial built.** Agent, Opus xhigh, `L01-landing-one-run.md`. Waits on nothing. Verifier: L03, LF1. About 0.9M.
- **L02, the trial.** Four Workflow runs side by side, the calls in L01's final message: the three replay tests and the replay of climb batch 37b's landing. Waits on L01. About 1.5M for the tests and 2M for the replay.
- **L03, the tests ruled.** Agent, Sonnet high, `L03-trial-check.md`. Waits on the three test runs. About 0.15M. Gate GL1: `PASS 3 of 3`, or the failures go to L04w.
- **LF1, the replay judged.** Fan-out, Fable 5.1 high, `evidence/args/LF1-fable-landing-replay.json`. Waits on L03 and the replay. About 0.5M Fable.
- **L04w, the corrections worded.** Agent, Opus xhigh, `L04w-landing-corrections.md`. Waits on LF1. Then each failed test runs again by the call in its final message. About 0.6M, and 0.5M for the tests again.
- **L04, the form into the skills.** Writer: `git -C /home/user/fortress worktree add -b skills-2026-12-04 /home/user/fortress-skills-1204 main`, then `/home/user/fortress-skills-1204/explorations/coordinator/tools/skill-writer.sh new /home/user/fortress/explorations/coordinator/overnight-2026-12-04/evidence/briefs/L04-skill-writer-task.md`. Waits on G2: it starts from the form as R04 worded it, so that the skills are cold-read when G3 comes. About 0.4M.
- **L05, the cold reads.** Two Agents, Opus high, `L05-skill-cold-read.md`, lines `Your skill: coordinator` or `fortress-repo`, and `The base: <the commit at which L04's worktree was made>`. Waits on L04. About 0.6M.
- **L06, the writer's fixes.** Writer: `skill-writer.sh resume .../evidence/briefs/L06-skill-writer-fixes.md` from the same worktree. Waits on L05. About 0.15M.
- **L06b and its cold read**, only if R07's items 2, 3 or 6 correct the form: Writer, `resume .../evidence/briefs/L06b-skill-writer-proven-form.md`; then one L05 for each skill that it changed, and L06 again on their flags. Waits on G3. About 0.6M.
- **L07, the landing in line with the form.** Agent, Opus high, `L07-landing-fold-in.md`. Waits on L06 and L04w. About 0.4M.
- **L08, the landing ruled.** Fan-out, Fable 5.1 high, `evidence/args/L08-fable-landing-judge.json`. Waits on L07 and on G3 (or R07's `NOT PROVEN`, or 07:45, whichever comes first). Launch by 08:00. About 0.5M Fable.
- **L09, the landing and the skills landed.** Agent, Opus high, `L09-land.md`. Waits on L08; launch by 08:30. It lands each branch that L08 does not hold, by 09:30. About 0.5M.

If G3 has not come by 07:45, or R07 says `NOT PROVEN`, L08 rules on the landing without the form, the skills' branch does not land tonight, and the form waits for the morning.

## The stop

- **08:30 UTC: the last launches.** Launch R09 and **X01**, the closing worker (Agent, Opus high, `X01-closing.md`). Launch no other worker after this, apart from a resume of a run that a stop killed. Write `/home/user/fortress/tmp/overnight-12-04/NO-MORE-CHUNKS` once every K and FJ launched has ended.
- **When the last applier and L09 have ended**, or at 09:30: write `/home/user/fortress/tmp/overnight-12-04/FINISH`. X01 then makes sure that nothing is half-applied, commits the folders of what did not land, removes the test copies, writes `REPORT.md` for the curator with its INDEX line, and pushes; `git log origin/main..main` lists nothing.
- Runs still writing chunks at 08:30 go on; nothing of theirs is applied tonight. X01 commits their folders and names their next step in `REPORT.md`.

## If the weekly limit stops the night first

A launch is refused and every running Workflow run ends (`cloud-container`, `references/stops.md`). Nothing is half-applied: each chunk lands in one chain and one commit, and an applier cut off mid-chain leaves only uncommitted record files. At the first turn that can launch again, or at the next boot: `git status --porcelain -- explorations/coordinator/`; restore any uncommitted record file with `git checkout --`; push any unpushed commit by `fortress-repo`'s committing part; commit the run and test folders; resume each run from `evidence/args/runs.json` after the reset.

## The clock

By the planner's estimate of each step: R01 ends about 01:15, R02 about 02:30, R03 about 03:10, G2 about 04:00. R05 ends about 05:15 and G3 comes about 06:45. The chunk runs end their first chunks about 05:15, their second about 06:00 and their third about 06:45; each chunk's test and K take about an hour after it. The applier works from about 06:45 to 09:20. On track L: L02 ends about 02:15, L04w about 04:00, L06 about 05:30, L07 about 06:00, L08 by 07:30, L09 by 09:00.

## The estimates

In tokens written, by step as above:

- Track R: Opus about 43M (the eleven chunk runs 13.75M, their tests 8.8M, their Ks 5M, the scenarios and plans 4.9M, the pilot's two runs, tests and Ks 5.8M, R04, the appliers, R09 and X01 4.6M); Fable about 2.9M.
- Track L: Opus about 8M; Fable about 1M.
- In all: about 51M Opus and 3.9M Fable, about 65M as Opus at 3.5 a Fable token. Every run starts by about 04:00, so by 08:30 the plan has spent nearly all of it; what lands by 09:30 is the pilot and the chunks whose test and K end by about 09:00.

## The planner's decisions

Each is the planner's, not the curator's; the coordinator may take another before launching.

1. **The chunks run beside the pilot's second run, from G2, not after it.** The brief orders "the pilot runs again until it passes; then the other chunks". A chunk takes one to two hours to write, an hour to test and check, and minutes to apply; started after G3 (about 06:45), the most valuable chunks would land at the cutoff and most would not land. Each chunk lands only by its own gates, so a design that fails costs tokens, not the record. The alternative, the brief's order, lands the pilot and two or three chunks.
2. **Each part that crosses chunks is written by the chunk that holds the receiver**, since the chunks run side by side; the giver keeps the claim until the receiver lands, and the applier then cuts it. For a while a claim may stand twice, never nowhere. The tool's README has the giver write the receiver, which assumes one chunk after another; R04 words the night's rule into it.
3. **Every chunk has its own test of decisions**, written from the old entries before any rewrite (S01), with two readers in each copy, as the prep set the pilot's (its decision D8: readers of one text differed as often as readers of two). The alternative, the twelve scenarios of 2026-11-24 alone, covers seven chunks.
4. **The chunks' graders are Opus; the test of the whole is graded by Fable**, as on 2026-11-24, so that its scores compare.
5. **Two Fable judges design the form, from two lenses**; R04 words where they agree and chooses by the evidence where they differ. Fable also rules R07, the landing's replay (LF1), the landing's landing (L08), and each chunk whose check needs a judgement call (FJ). The alternative, one Fable design, saves about 0.6M Fable.
6. **A worker applies the chunks, not the coordinator**, one applier at a time, so that the coordinator's context stays for decisions (held list, 2026-12-01, 23:4x). `references/delegating.md`, "A long writing pass", says the coordinator applies; its reason, that runs must not conflict, holds with one applier at a time.
7. **The landing's corrections land tonight on L08's ruling.** The landing workflow's README says its briefs change only at the curator's yes; his go of 23:2x names the landing process as the night's work, the change is undone by a revert, and no landing runs before he wakes. The alternative: leave both branches ready, and land at his yes in the morning. Either way, the morning report names it first. **The coordinator's ruling (00:00 UTC):** the alternative. The README's rule is the curator's, and his go names the work, not a yes to words he has not read; L09 lands the skills' branch on L08's ruling and leaves the landing's branch ready, for one ask in the morning.
8. **The skill writer starts at G2, before the pilot is proven**, so that the skills are cold-read when G3 comes; R07's corrections go in by L06b with their own cold read.
9. **The trial of the landing runs at the stages each test exercises**, and one replay of climb batch 37b's landing runs through its judge, in place of three whole replays: about 3.5M against about 6M.
10. **No catch-up of the landings of climb batches 36b, 37 and 37b tonight**: they write the skills, which tonight's form changes; they come after the landing lands.

## Files

- `evidence/GOAL.md`: the goal and its gates.
- `evidence/briefs/00-common.md`, read first by every brief; `evidence/briefs/<step>-*.md`, one per worker, named by the step's code above; `T1-test-setup.md` is the test's setup stage. Working reports go to `evidence/reports/`, Fable judgements to `evidence/judge/`, tests to `evidence/tests/`, the chunks' plans and the tool's output to `evidence/runs/`.
- `evidence/fanout.js`: last night's fan-out with one change, a Fable 5.1 tier. `evidence/decision-test.js`: the pilot's test of decisions as a Workflow run, for any chunk or the whole. Both parsed and run with stubbed agents by the planner.
- `evidence/make-args.py`: the arguments of the scenario authors, the plans, the tests, the test of the whole and the Fable chunk judges; its `VALUE` orders the chunks by citations of their entries in the skills, the briefs of climb batches 30 to 37b, PLAN and the review queue.
- `evidence/args/`: S01, P01, the pilot's test, R03, R07, LF1 and L08 written; R04 writes R05's and the chunk runs'; `runs.json`, the coordinator's.
- The briefs and the other files of this folder have no INDEX lines of their own: this plan's line covers them.

## The coordinator's notes at G2 (01:59 UTC)

- R06 runs without `--openings`: R04's briefs no longer ask for each entry's "opening with its main limit", which arm B needs (R04's report, "For you").
- The applier's launch lines add: "Step 5: a chunk's `concepts.md` section 'For the skill writer' goes to `tmp/overnight-12-04/for-skill-writer.md`, not into the concepts list."
- R04's six points for the curator are in its report, "Waits for the curator"; the morning report names them.

## The coordinator's notes at G3 (03:55 UTC)

- R07: PROVEN. Its section 5 sent to the six running Ks; the running applier told that the pilot is ready.
- L06b runs (R07's sections 2, 3 and 6 correct the form), then L05 on each skill it changed, then L06; L08 waits for them, so that it rules on the skills as they will land.
- R04 a second time, on R07's corrections to the clarity tool's briefs, waits until C-run-A ends: its chunks read those briefs at each stage.
- Integers and comprises landed before R07's item 5.1 (a pointer's few words that say whose a decision is). Integers held F-403 and F-411 for it; comprises's landed entries get the same check after the night (X01 names it).
