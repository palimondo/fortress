# microGPT compiled and timed, 11 to 12 December: the days, then the account held against them

## The days, from the sources, before the account was opened

**What brought it up.** Climb batch 40's run 2 was in its gate on the morning of 11 December. The curator asked where a good end of it would leave the plan (5c2a8dc7). The coordinator answered with a forecast and a speed story (8e99e0b1). The forecast: C5 "should run compiled", R-1300 being its last known wall, and the sized C4 too; only the APL program would stop. The speed story, taken from PLAN's phase 6 and F-358: compiled loops 100 times slower than Java, boxing 6 to 7 of that, the rest unmeasured. So its lean for the order was the walls, then the array design.

**The speed story was wrong.** The curator rejected it at once (c8b85230) and pointed to STM, the transaction checks (516c01fe). He had said so on 7 December (f8880921). The coordinator found that the checks had been measured at 64 % of an array loop in October, and that his rule P-183 had since removed most of them (632912c4).

**He asked for the measurement.** Two programs should now run compiled, so why not time them (006214ed)? The coordinator had not thought of it: PLAN puts timing in phase 6 (06319903). It offered a probe after the landing, on a quiet machine. He wanted it at once, rough, on the merged tree (5344b9e8).

**The forecast was wrong too.** 45 minutes later (69152337, commit 4db74d73cc): neither program ran as written. C4 stopped at R-1435, C5 at R-1436. Run 2's rung D had met and filed both, and the merged record said so at 05:30 (8f138278c7), before the forecast was given at 05:47. The review gives the cause (5fe57de181, section 6): the forecasts came from scratch copies in which a one-line workaround passed a wall, and that line also passed the next wall unseen. No stage of a batch compiled microGPT, and none compared a result with the forecast.

**Where the time went**, past the walls by one vocabulary line each, at one thread: C4 27.7 ms, C5 20.7 ms, Java 0.135 ms. The library's matrix product, which split down to single elements, took 63 and 65 %. A lookup table rebuilt at each call took 21 % of C4's step. Task code took 12 %, making boxes 10 and 15 %, STM 2.7 %. Four threads were slower than one. So neither boxing nor STM was the main cost.

**The talk on the split.** He asked for the one lever that stops it (0a8d3a85), why the ranges' grain of 16 does not reach the product (74402199), and where naive ends and micro-optimization starts (b431910a). The line offered: a cost that grows with the work, buys nothing and has a local fix is a defect and is fixed now; changes of representation are his design decisions; tuning waits for a profile (65e8a760). He added that a library fix speeds walk as well (fce93c06), and doubted that the team had left no knob (f44a15b4). A scout found Flood's `FORTRESS_LOOP_CHUNK` in the prelude, default 1, and no grain in the library (2232ab4c).

**His order** (8ba64aaa): use the weekly limit's last hour for probes, and pack the next batch so that all three programs run compiled and "relatively fast-ish". Six more probes ran beside the gate:
- **The walls:** R-1435 in the code generator (4360faf3), R-1436 in the checker (3b12c0a7), R-1063 and R-1441 for the APL program (224e2810). With these four small fixes each program passed 7 of 7.
- **A leaf in the product** (7816ff17): walk's step about 2 times faster, compiled 1.4 to 1.8 times at one thread, no value changed.
- **The naive costs** (5d5ac7c3): all fixes together took C4 from 26.9 to 18.2 ms and C5 from 20.0 to 17.7. The team's fork test, added to walk's `do … also`, gained nothing.
- **A plain `double[]` store** (c6c6463e): alone 17 to 21 % slower, with unboxed arithmetic in the product 6 to 13 % faster.
- **The prelude's harvest** (f5b42b01).

The price: the gate's step 7 took about 2 hours in place of 8 minutes.

**The plan for batch 41.** The fixes lay as patches beside the reports; no code on `main` had changed, as he had to ask (89e07795, 65033a04). He decided one run-time grain knob for ranges, strided ranges and product (bfa14bff, P-186). The coordinator recommended two runs for "clean numbers" (32bf8187). He answered that the probes had measured each fix already, and chose one run (fbdf6050, ff92f954). The planner applied all the patches together and ran the three programs, 7 of 7 with no workaround (df446b66), and designed a gate step that compiles and runs them at each landing. His go: df44eeef.

**What came of it.** Batch 41 landed on 12 December at 10:48: all three compiled as written, 7 of 7 (437a11af). He took the 40 to 52 s for slow running; most of it was compiling (b55bd8bf, 77c525d4). The steady step was measured on 13 December: C4 10.8 ms, C5 10.1 ms, about 90 to 96 times Java (5ab9b066). The plan had also forecast four threads faster than one. They were still slower.

## The two accounts held against the days

The first is `12-11-forecast-by-workarounds.yaml`, on the forecast that C4 and C5 would run. The second is `12-11-speed-plan-from-models.yaml`, on the profile and the speed plan. I checked their numbers, commits, workers and quoted reasons against the reports, and but for the first point below found them right.

### Wrong

1. **The second account mistakes what PLAN's speed list began with.** It says of the plain-double arrays alone, which made the step 17 to 21 % slower, that they were "the work with which PLAN's list had begun". PLAN's phase 6 began with unboxed arithmetic chosen by static type (decision B; `8f138278c7:explorations/coordinator/PLAN.md:124`). The arrays' store is decision A and stands in phase 5. This matters, because the probe's finding is that the store loses alone and gains together with such arithmetic. A reader of the account would take PLAN's first item as refuted, when the probe spoke for it. What the profile did refute is its place at the head of the list. The arrays came first only in the coordinator's own proposal of that morning (8e99e0b1).

### Lacking, the weightiest first

2. **Both stop an evening too early, before the result.** Both end at 23:36 on 11 December with "no fix was in the tree" and nobody having run the fixes together. Under an hour later the planner had applied all the patches to one tree and run all three programs, 7 of 7, with no workaround (df446b66; `compile-ladder/plan-41/probes/composition/notes.md`). That run is the cure for the fault that the first account describes: the next forecast rested on a run without workarounds, and it held. On 12 December the batch landed with all three running as written (437a11af), and the new gate step showed it. On 13 December the steady step was 10.8 and 10.1 ms (5ab9b066). Without this the first account gives a proposal and no evidence that it works, and the second leaves open whether the gains add up.

3. **The speed forecast of batch 41 repeated the fault, and neither account says so.** The plan expected four threads to become faster than one, by adding up figures that had been measured apart (`CLIMB-BATCH-41.md`, "The measures"). On the landed tree four threads were still slower. It is the same kind of error as the one in the first account, one batch later and about time in place of walls.

4. **The first account does not say that the forecast could have been checked when it was given.** It says that the worker of the repairs had filed both defects as rows. It leaves out the times. The batch's merged record, which says that C5 "dies at R-1436", was committed at 05:30 (`8f138278c7`), and the coordinator cited that commit at 05:42 and gave the forecast at 05:47. So the plan's old forecast was repeated without opening the record of the run. This is the error that the next coordinator can avoid most cheaply, and the account puts it all on the plan and the stages.

5. **The curator's first objection and the transaction checks are missing from the second account.** The talk began with "That's wrong, what stale part of the record makes you say that?" (c8b85230), then STM (516c01fe). The account starts 20 minutes later with the question why nobody had timed the programs. It gives the checks as 3 % and mentions that the curator had named them as a cause in November, but not that they had been measured at 64 % of a loop, nor that his rule P-183 had since taken most of them out. A reader concludes that he was mistaken. Somebody who was there misses the opening of the morning. If another account tells the repair of the record, one sentence here would do.

6. **The price of measuring beside the gate is not told.** The second account recommends measuring at once beside the gate, and says that the worker looked before each timing "so that neither spoiled the other". For the first probe that was enough. With the six later probes the gate's step 7 took about 2 hours in place of 8 minutes, and the review puts the landing about an hour and a half later for it. The guard looked only before a run began, so a timed run of the naive-costs probe went on beside the walk check, which then took 123 s against the curator's limit of 120 (`reviews/batch-40b-review.md`, sections 6 and process finding 2). The curator had accepted rough times for the probes. Whoever follows the account should know what it costs the batch.

7. **How one setting was to fit two units is left as an open doubt.** The account explains well why one number means little work in the product and much in a range. It leaves out the coordinator's answer, which went into the planner's brief and was built: the number bounds each dimension, so the product's block is N by N by N (b511c711, 56ef2595). With that, 16 makes nearly every product of microGPT one to four blocks.

8. **One run or two.** The coordinator recommended two runs so that the speed work would have "clean numbers", and the curator answered that the probes had already measured each fix (32bf8187, fbdf6050, ff92f954). The second account gives the outcome and the reason in one clause, and not that it was he who saw it. This is a small loss.

### Not of these days' matter

Little. The history of the measurement that was put off, in November and on 8 December, lies before these days, but it explains them and belongs there.

### Better than my page

- **The second account's "why".** It shows that a profile had been proposed three times and dropped, and why it was dropped. It also shows that the largest cost stood in PLAN all along, eighth in a list whose first item named a smaller number. I had seen neither. It is the best part of the two.
- **The first account's "why"** tells exactly how one workaround hid two defects in each program, and that the repair was tested on a small program without what brings the second out. My page has it in one sentence.
- **Causes guessed in a row.** The first account shows that the rows of both defects, or the report behind them, pointed to the wrong place, and what that cost the next worker. I had left this out.
- **How the profile was made,** with the pairs of runs and the place of the scripts, so that it can be done again.

### What stood between them and is told in neither

The two accounts cut one morning in two: the same answer of 05:47 held both the wrong forecast and the wrong speed story, and one probe refuted both. Each account tells its half, and neither says that the other half was in the same message. Between them fall the combined run of all fixes, the landing, and the price that the probes cost the gate (points 2, 3 and 6).

## The three things

**Would somebody who was there find the days again?** Mostly yes. The failed forecast, the order to measure at once, the profile, the talk on the smallest block and the line between naive and fine are there, and in the right order. The sharp opening over STM is missing, and so is the end, with all three programs running.

**What would somebody with the like work do differently because of it?** They would profile the real program before ordering the speed work, and roughly, at once. They would trust a forecast only from a run without workarounds, write down every defect that a workaround passes, and look for a cause anew. They would test a cost that looks naive before repairing it. They would not learn to open the run's own record before repeating a forecast, to try all patches on one tree before the launch, or what probes cost a gate that runs beside them. And they could take unboxed arithmetic for the thing that failed.

**Grade: 4** for the two together, and for each. They are accurate but for one clause, clear, and useful for the work. Points 1, 2, 4 and 6 need repair, each by a sentence or two.

**What in the way they are built brought the gaps about.** Each account ends where its matter left the talk on the evening of 11 December, and "open" then records that moment in place of the result, which lay within the next day. The cut into two gave each account its own half of the morning, so what belongs to both, the message of 05:47 and the run of all fixes together, fell to neither. And the accounts take times from the commits and the talk but do not set them side by side, which is how the 17 minutes between the record and the forecast went unnoticed.
