<!-- What the worker of 2026-12-23 built on the decisions of ../../REPORT.md, section 8, on the branch wip/workflow-2026-12-23: each step with its check, the sizes, the list of the old sentences, the places that still empty a folder, what the gate's last step needs of its new driver, what was left, and the trials that only the coordinator can run. -->

# The workflow rebuilt: notes

No build, no suite and no run of a workflow stands behind this. Others used the machine. What was run is named at each step: the scenario checker, tests with stand-ins, and comparisons of files that lay on the disk.

## 1. The steps

| Commit | What it makes true | Its check |
|---|---|---|
| `b85d964e26` | the roles' texts are files, word for word | `same-prompts.js` old against new: 1,011 briefs, none differs |
| `f9e76b8126`, `be47d4cddf` | a repair runs again only what it can change (8.8) | tests of `tests-reached.py` and `step7-again.py`; nine scenarios |
| `e26f6a9bd4` | each text says what the role is for, and only then its rules | `old-sentences.py`: each of 790 old sentences has a place or a reason |
| `0324c437ac` | the gate's judge may show that a red line is no fault (8.8) | scenarios N1 to N4 |
| `a14ae209f0`, `84d19b10e7` | defects 1, 2, 4, 5 and 13 | tests of `judge.py`, `checker-count/run.sh` and of the library's way into step 7, with stand-ins |
| `737254cad0` | the record is written beside the gate (8.2) | scenarios E1 to E3, A17, A21, A22 |
| `0e03d53a9b` | the incremental build of the library is compared with one from nothing (P-211) | `test_library_build.py`; and on climb batch 43's libraries, 3,478 and 583 class files, none differs |
| `dcaa5bbe40` | patch `D`: `testFast` starts its longest track first | the file parses; no suite ran |
| `7306e0af47` | patches `C` and `E`, and the demos: one row of jobs beside the suites; defect 11 | `test_gate_beside.py`; scenarios X1 to X4 |
| `be94621276` | `wait.sh`; no number of lanes in a brief; killed programs told; defects 12, 14 and 17 | `test_wait.sh`; two real waits in one message, below; scenarios Y1 to Y4, A22, A23 |
| `f2b202c4ad` | the short text for a finished patch (8.14) | scenarios Q1 and Q2 |
| `d315d3c40f`, `ad2843b3aa` | the manual; the state file says that a run is in progress | read against the script; four calls of the option |

| `a66fc09e30` | a resume changes no message (section 9); a cut agent looks before it repeats a call; the record's writer runs the pass over FACTS | scenarios A22 to A24 with the tool's own way of knowing a call: five fail on the script before, none after; `test_ledger.py` |

`node explorations/coordinator/tools/workflow-scenarios.js` ends with `problems: 0`.

## 2. How large a brief is

Characters that an agent reads as its instructions, the message with its files, in the checker's scenarios, the median. The batch's own intro and a rung's section come on top.

| Role | Before | Now |
|---|---|---|
| rung worker | 26,400 | 16,100 |
| worker in a repair round | 27,000 | 16,300 |
| skeptic | 27,900 | 14,600 |
| judge of a rung | 9,600 | 10,000 |
| gather | 28,400 | 13,800 |
| record | in the gather | 18,200 |
| review | 21,400 | 13,200 |
| gate | 19,400 | 16,200 |
| judge of the merged tree | 12,500 | 14,400 |
| repair of the merged tree | 18,500 | 13,300 |
| landing | 20,000 | 16,000 |

The script went from 288,700 characters to 100,500, the manual from 107,700 to 27,700. The judges' texts did not shrink: they were short, and what they gained is the ruling that a red line is no fault.

## 3. The old sentences

`where-each-went.tsv` gives each its place now, or why it goes. Its last part marks the rules and decisions of the curator among them. `python3 old-sentences.py --rules goes` prints those that go or are changed, with their old words. Four go from the briefs: P-103's "no output compared", which the skill holds; P-125's four threads, which `build.xml` pins; the decision record, which the skill's `specification.md` asks for in every change of the text; the handover file, retired in October. Six are changed, three of them by the curator's words of this day.

**What the list had wrong.** A second reader (`explorations/coordinator/pages/batch-workflow-rules.html`) found six conditions lost under rows that said "stays" or "changed". So each row was compared again by its conditions and exceptions, not by its subject. Put back, each in the file of the role that needs it:

- found by the reader: the governing passage of the specification (`rung.md`); nothing under `.claude/` (`rung.md`); the three criteria answered with evidence, and that a slowdown which correctness needs is no fault (`skeptic.md`); the interpreter is evidence, and a silent text no reason to stop (`judge-tree.md`); the classes under `nativeHelpers/` (`gate.md`); a demo respelled in the same batch (`repair.md`, `judge-tree.md`);
- found in the second round: the coordinator's tools are not edited by a rung, the test and the change may share a commit, prose is checked against the tree, no stage on a part of the library (`rung.md`, `rung-new.md`); each point to report, also one that the worker did not list, the worker's account left alone, what shows the goal where no program can, no count after a repair of its own, a path that no rung may touch (`skeptic.md`); a fork that PLAN names (both judges); a ruling that mixes the two is a repair (`judge-tree.md`); a crash line that a rung declared, and BUILD SUCCESSFUL on each suite (`gate.md`); the row says why where no test can show the departure (`gather.md`); one entry for several items, in the group of its phase, opened with its kind, and a correction that a skeptic left (`record.md`).

## 4. The waits

3,160 waits in the transcripts of all batches: the second wait of one message began 0.3 to 0.8 seconds after the end of the first (27 cases), a next message's wait never sooner than 2.3 seconds (2,407 cases). A real agent then sent two waits in one message through `wait.sh`: the second came 0.15 seconds after the first and was refused, and the next message's wait was let through.

The mark lies in each worktree, so workers do not meet. In the main tree the gate and the agent beside it share one. If one's wait begins within a second of the end of the other's, it is refused and has to be sent again. That is about one wait in a hundred there, and costs one short message.

## 5. The gate's order now

One after another: the build, both libraries incrementally, `testFast`, `testSystem`, the specification's examples, the summary, the atomic runs, step 7. Beside them one row of single jobs, at the lowest share of the processors: the distance, the libraries from nothing with their comparison, the count, microGPT compiled, the demos.

- **Why the clean build stands second in the row.** It needs the merged compiler, so it cannot begin before the gate's build. The study has `testFast`'s first minutes full and its last ones, with the one library's track alone, half empty. The distance took 362 seconds, so what follows it falls into that stretch. No agent has to watch for the moment. The memory never holds two such jobs: the suites and one of 4 GB come to about 12 of the 13.35 GB.
- **The seconds** of the count and the distance are no longer those of a quiet machine. F-240 keeps them with the load.
- **Demos** took about half an hour, one at a time, in the gather. The driver runs two at a time. One that meets its limit of 600 seconds beside the suites runs once more at the full share.

## 6. The places that still empty a folder, or start from an empty one

By P-211 each goes once the repaired caches have landed, but the first two.

| Place | Reason today |
|---|---|
| the base build at a batch's start | one build from nothing stays |
| `library-build.sh --from-nothing` | it is there to be compared |
| `build.xml:380-382`, `:516`, `:580-582`: the caches start again when the sources or the built classes changed | an entry does not say which compiler made it |
| `build.xml:1147-1203`, `:1287`, `:1544`: each target empties its tracks' caches | the same, and a program of an earlier run can decide the next one's verdict |
| `CompilerJUTest`, `LibraryJUTest`, `OneLibraryJUTest`: the reset, where no track switches it off | the same |
| `merged-tests/junit.sh`, `clean` | a test's own old entries |
| `rung-inference-walk/harness-one.sh` | its scratch |
| `run-subset.sh`, the prune after each program | what one program leaves can decide the next one's verdict (R-1130) |
| `distance/run.sh`, `run-demos.sh`, `mg-compiled.sh` | private folders for each run |
| `seed-worktree.sh` | a copy into a new tree |

Two defects wait for the caches: **16**, the specification's examples read back the results of an earlier run, so that a refusal at the first reading (R-342) is not seen again; and what an edited `.fsi` leaves stale (R-1615), which the comparison of section 5 now turns red. Climb batch 43b's intro, which stands in the script, still tells its gate to move old outputs aside. It goes with the next manifest.

**15** is gone: the gate asks for the library every time.

## 7. What step 7 needs of its new driver (branch `wip/step7-one-jvm`)

`run.sh`, `run-subset.sh` and the README of that branch, as they lay there at 18:20 UTC, merge with this one without a conflict, and `test_library.py` passes on the merged file.

- `<work>/<library>/root/pristine` stays the clean library after the run: `after-repair/step7-again.py` starts from it.
- A list with `-` for the base, and folders of its own whose `pristine` is prepared, go on working: that is how one program runs again.
- `one_library` stays as it is here: it asks the compiler, and copies only the fourteen.
- Each row of `results.tsv` keeps its seconds in the sixth and seventh column. `judge.py` tells by them a program that the system killed (137 long before the limit: no verdict, red, run again) from one that took too long.
- The place for it is there: `gate.md`, step 7, knows its lines. `COMPILER-JVM-FAILED` and `NOT-STARTED` are red. A `SLOW` line, a compile past half of its 120 seconds, is told as a point of its own (scenario X4).
- **Defect 9 is left to that branch**, since it lies in the lines that it is writing: `compiles.tsv` has each verdict as it falls, but both result files are emptied at the start. They should stand if `HEAD`, the build's stamp and the list are those of the run before. Until then a restart costs about 15 minutes, no longer an hour.

## 8. Choices of mine

- **A gate that a red comparison stops.** A class file that differs is red like any line, and the judge rules. On the caches as they are, an edited `.fsi` can cause one with no fault in the batch.
- **The failed programs of step 7** are read by the landing, which starts from the gate's result. No agent waits for them. It is the small agent that the coordinator asked for.
- **A second red gate** has a judge too, who can only clear or stop.
- **A change of a microGPT program** runs the whole gate again, since the gate runs these programs.
- **The gate looks at its end** whether the code changed under it, and the landing before its push. So a foreign commit cannot go out untested.

## 9. What the Workflow tool showed, and what is still to be shown

### The trials of 23 December, 18:14 to 18:17 UTC, run by the coordinator

Four small agents in the shape of the merged tree: `disk`, then `gate`, which runs long, and beside it `record` and `review`, one after the other. Each run was stopped once `disk` and `record` had ended.

1. **A changed first message makes every finished agent work again** (`wf_b7b5f21e-cc3`). The resume raised a number in the message of `disk`. `record` ran again too, though its own message was the same: `record.txt` holds two dates, and every key in the journal after `disk` is new. The tool's own line: "Resume matched nothing: 0 of the journal's 2 saved results served from cache."
2. **Without a change a finished agent comes back beside a cut one** (`wf_86f37543-f81`, `trials/trial-resume.js`). `disk` and `record` came from the journal, though `gate`, called before `record`, had no result. `gate` and `review` went on.
3. **A cut agent goes on in its own conversation** (the same run). `gate` had read `role.md`, which said "one", before the stop. The file said "two" before the resume. The agent kept its ID, saw the line that its call was interrupted, sent the call again, `sleep 100`, and returned "one". In the runs up to 22 December a new agent had started under the old key (thirteen runs, by the agent IDs in their journals). So the instructions have to hold for both.

**What the journals add on the order of the calls.** A key takes in the calls before it, but in the pipeline only those of the same item. In `wf_f91f033a-1d7` the skeptics had first started in the order D, N, W1, C, Z, W2, and at the resume in the order N, D, W1, C, W2, Z. The tool still served 19 of 19 results. In `wf_89ba8236-a2d` the last resume had another argument than the one before it (`holdSkeptics`), which no message holds, and 12 of 12 came back. So the arguments are no part of a key, and the order between rungs does not matter. That was seen with the pipeline alone, and not yet with a resume on another number of lanes: `trials/trial-lanes.js`.

**What broke the rule, and what holds now.** Only `args.resumed`, whose number went into the first message. Every other message was looked through: none holds a time, a count of starts or the number of lanes; the count of killed programs is taken out of each result before it reaches a message; the models hang on constants and on rulings that come back from the journal. The one thing left is the tool's own: a role that came back with nothing has no result under its first message, and starts there again (scenario A24).

**A cut call that is sent again,** role by role:

| Role | What it could do twice | What keeps it harmless |
|---|---|---|
| all | a build or a suite beside itself | `every-role.md`: look first. An instruction, no lock |
| gate | a suite, step 7, the row of jobs | a step starts only where this gate has no log of it; `gate-beside.sh` looks for itself, and leaves what has ended |
| gate | lines in the summary | it is written anew at step 5 out of the logs, the atomic runs' lines too |
| gather | a patch, a commit | the reverse check of the patch; a commit with nothing staged fails |
| gather, record | a row, an entry | `ledger.py add` refuses a line that a row holds; `record.py apply` writes nothing twice. A note to a row can go in twice: `every-role.md` |
| repair | a test, a verdict of step 7 | the same result again |
| landing | the walk check, lines in the summary, the push | its log; the copy and the lines in one call; a push of what is there changes nothing |
| all | a wait | a cut wait leaves no mark (`test_wait.sh`). If its program lived on, one later wait may be refused once |

**How a correction reaches a cut agent:** by `every-role.md`, which it has read, and by a line in the main tree's `tmp/to-the-agents.txt`, which every wait shows. No message changes. The scenario checker marks a call that goes on, and no scenario rests on what such an agent has read.

### Still to be shown, in the order of its worth

1. `trials/trial-cut.js`, one agent: does it read its corrected file again after a stop, and start nothing twice?
2. `trials/trial-lanes.js`, seven small agents: a resume on another number of lanes. Until it has run, resume with the lanes of the launch.
3. `trials/trial-brief.md`: three agents each read one real message, and say which files they read and which commands they would run. No work is done.
4. On the rehearsal tree, once the caches and the new driver are on it, with the machine to itself:
   - `explorations/coordinator/tools/library-build.sh`, twice: the first makes both libraries, the second should take seconds. Then `library-build.sh --from-nothing tmp/x`: 0 differ.
   - after an edit of one library `.fss` and one `.fsi`, both again: this is the proof of P-211 in small.
   - `gate-beside.sh tmp/g tmp/g/out 0` beside `ant testFast`: the seconds of each job, the length of `testFast` against the last gate's, and the highest memory.
   - step 7 on a list of three programs, then `step7-again.py` on one of them.
5. The whole gate of the next batch is the first real run of `gate.md`.

## 10. Before merging

- `D` changes `build.xml`, so every tree's caches start again.
- Climb batch 43b's intro, in the script, still orders old outputs moved aside, against P-211. It goes with the next manifest.
- P-79 says that no suite or step of the gate runs the demos, and the skill's `tests-running.md`, line 61, says it too. The gate runs them now. The curator's decision stays, its fact changes: `record.py set P-79`.
- `PLAN.md`, line 489, still asks each rung's commit for the handover line, and nothing reads that line.
- The skill writer's list stands apart from this branch, with the coordinator.
