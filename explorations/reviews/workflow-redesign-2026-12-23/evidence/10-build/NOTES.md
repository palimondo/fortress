<!-- What the worker of 2026-12-23 built on the decisions of ../../REPORT.md, section 8, on the branch wip/workflow-2026-12-23, landed on main that evening: each step with its check, the sizes, the list of the old sentences, the places that still empty a folder, what the gate's last step needs of its new driver, what was left, and the trials that only the coordinator can run. -->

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
| `dcaa5bbe40`, taken back before the landing | patch `D`: `testFast` starts its longest track first. It waits on the branch `wip/testfast-longest-track-first` | the file parses; no suite ran |
| `7306e0af47` | patches `C` and `E`, and the demos: one row of jobs beside the suites; defect 11 | `test_gate_beside.py`; scenarios X1 to X4 |
| `be94621276` | `wait.sh`; no number of lanes in a brief; killed programs told; defects 12, 14 and 17 | `test_wait.sh`; two real waits in one message, below; scenarios Y1 to Y4, A22, A23 |
| `f2b202c4ad` | the short text for a finished patch (8.14) | scenarios Q1 and Q2 |
| `d315d3c40f`, `ad2843b3aa` | the manual; the state file says that a run is in progress | read against the script; four calls of the option |
| `a66fc09e30` | a resume changes no message (section 9); a cut agent looks before it repeats a call; the record's writer runs the pass over FACTS | scenarios A22 to A24 with the tool's own way of knowing a call: five fail on the script before, none after; `test_ledger.py` |
| `b9a9881afb` | the conditions that the new texts had lost are back; about half went out again after a weighing (section 3) | `old-sentences.py`; the scenarios |
| the two commits after it | what three readers could not follow in their instructions is repaired (section 9) | scenarios Q3, Z1 and Z2; `test_wait.sh`, `test_spec_pdf.sh` |
| the commits of the landing | no batch stands in the script; `byte-oracle/oracle.sh`, which read the gate's atomic programs from the old script and would have stopped, reads them from `atomic-runs.sh`; what the rebuild made false in PLAN, P-79, P-39 and the index | the scenarios; the oracle's dry run on two base builds; `check43.js` on the empty block; `record.py check`; `check-index.sh` |

`node explorations/coordinator/tools/workflow-scenarios.js` ends with `problems: 0`.

## 2. How large a brief is

Characters that an agent reads as its instructions, the message with its files, in the checker's scenarios, the median. The batch's own intro and a rung's section come on top.

| Role | Before | Now |
|---|---|---|
| rung worker | 26,400 | 15,700 |
| worker in a repair round | 27,000 | 16,000 |
| skeptic | 27,900 | 13,800 |
| judge of a rung | 9,600 | 9,800 |
| gather | 28,400 | 13,800 |
| record | in the gather | 18,000 |
| review | 21,400 | 13,100 |
| gate | 19,400 | 16,000 |
| judge of the merged tree | 12,500 | 13,900 |
| repair of the merged tree | 18,500 | 13,200 |
| landing | 20,000 | 15,900 |

The script went from 288,700 characters to 88,700, without a batch in it, the manual from 107,700 to 30,100. The judges' texts did not shrink: they were short, and what they gained is the ruling that a red line is no fault.

## 3. The old sentences

`where-each-went.tsv` gives each its place now, or why it goes. Its last part marks the rules and decisions of the curator among them. `python3 old-sentences.py --rules goes` prints those that go or are changed, with their old words. Four go from the briefs: P-103's "no output compared", which the skill holds; P-125's four threads, which `build.xml` pins; the decision record, which the skill's `specification.md` asks for in every change of the text; the handover file, retired in October. Six are changed, three of them by the curator's words of this day.

**What the list had wrong, and what came back.** A second reader (`explorations/coordinator/pages/batch-workflow-rules.html`) found six conditions lost under rows that said "stays" or "changed", and a second comparison by conditions and exceptions found more. All of them, 2,900 characters, went back in `b9a9881afb`. Then the curator asked whether that undoes the shortening, and each sentence was weighed: which wrong outcome does it stop, and does the skill or another file that the same agent reads stop it already? 1,200 characters of them are left.

- **Kept:** the governing passage of the specification; no edit of the coordinator's tools or of `.claude/` (`rung.md`); each criterion answered with its evidence; a slowdown that correctness needs is no fault; the points to report that the worker did not list; whether what a report offers shows the goal met; no count after a repair of the skeptic's own (`skeptic.md`); a ruling that mixes the two is a repair; a demo that a rung's rule broke is respelled in the same batch (`judge-tree.md`, `repair.md`); the classes under `nativeHelpers/`; a crash line that no rung declared; BUILD SUCCESSFUL (`gate.md`); a correction that a skeptic left for the merged tree (`record.md`).
- **Out again, since `every-role.md`, "What you may decide", says it:** a silent text is a reason to think harder; stop only at a fork that PLAN names; the interpreter is not the standard; an item is read with FACTS, its row and the curator's words.
- **Out again, since the skill says it:** prose is checked against the tree (`tests-writing.md`); the practice by its sense.
- **Out again, since nothing goes wrong without it:** the test and the change may share a commit; no stage on a part of the library; nothing over-engineered; the three questions written out a second time; the worker's account left alone; a path that no rung may touch; a false sentence of the specification among what the skeptic mends; what shows a repair right where no program can; the proof that a section names, since the section is the whole of what is asked; `land` with no change of source, since "tests and records alone" says it; the row says why (`gather.md`); one entry for several items, opened with its kind, in the group of its phase (`record.md`).

The characters of each role's file. The old texts were one file for several roles, as the new ones are not:

| Old file | Old | New file | Before the restoring | After it | Now |
|---|---|---|---|---|---|
| every-role | 5,355 | every-role | 5,215 | 5,215 | 5,109 |
| rung-worker, repair-round | 27,158 + 2,737 | rung | 4,987 | 5,238 | 5,176 |
| | | rung-new | 2,706 | 2,940 | 2,706 |
| | | rung-patch | 1,671 | 1,671 | 1,631 |
| skeptic | 23,333 | skeptic | 5,632 | 6,683 | 5,987 |
| judge | 14,685 | judge-rung | 2,122 | 2,238 | 2,122 |
| | | judge-tree | 4,214 | 4,784 | 4,495 |
| gather | 22,098 | gather | 3,617 | 3,644 | 3,766 |
| | | record | 7,527 | 7,768 | 7,521 |
| reviewer | 14,760 | reviewer | 3,095 | 3,095 | 3,095 |
| gate | 18,848 | gate | 6,865 | 7,026 | 6,944 |
| repair | 31,008 | repair | 3,490 | 3,712 | 3,706 |
| landing | 14,744 | landing | 6,208 | 6,208 | 6,210 |
| read by the last seven of this column | | main-tree | 1,651 | 1,651 | 1,627 |

## 4. The waits

3,160 waits in the transcripts of all batches: the second wait of one message began 0.3 to 0.8 seconds after the end of the first (27 cases), a next message's wait never sooner than 2.3 seconds (2,407 cases). A real agent then sent two waits in one message through `wait.sh`: the second came 0.15 seconds after the first and was refused, and the next message's wait was let through.

The mark lies in each worktree, so workers do not meet. In the main tree there is one for each first folder under `tmp/`: the gate waits on logs in `tmp/gate`, the agent beside it on its own. Of 39 second waits in one message, 34 were for a log in the same folder. The other 5 would pass in the main tree, two of them only because one log lay in a folder inside the other's.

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

Two defects wait for the caches: **16**, the specification's examples read back the results of an earlier run, so that a refusal at the first reading (R-342) is not seen again; and what an edited `.fsi` leaves stale (R-1615), which the comparison of section 5 now turns red. Until then the gather does the `touch` that the skill gives for such an edit (`gather.md`, "Then", 2).

**15** is gone: the gate asks for the library every time.

## 7. What step 7 needs of its new driver (branch `wip/step7-one-jvm`)

`run.sh`, `run-subset.sh` and the README of that branch, as they lay there at 18:20 UTC, merge with this one without a conflict, and `test_library.py` passes on the merged file.

- `<work>/<library>/root/pristine` stays the clean library after the run: `after-repair/step7-again.py` starts from it.
- A list with `-` for the base, and folders of its own whose `pristine` is prepared, go on working: that is how one program runs again.
- `one_library` stays as it is here: it asks the compiler, and copies only the fourteen.
- Each row of `results.tsv` keeps its seconds in the sixth and seventh column. `judge.py` tells by them a program that the system killed (137 long before the limit: no verdict, red, run again) from one that took too long.
- The place for it is there: `gate.md`, step 7, knows its lines. `COMPILER-JVM-FAILED` and `NOT-STARTED` are red. A `SLOW` line, a compile past half of its 120 seconds, is told as a point of its own (scenario X4). The driver on `main` prints none: the manual, "Before the launch", has the command that looks for such a compile.
- **Defect 9 is left to that branch**, since it lies in the lines that it is writing: `compiles.tsv` has each verdict as it falls, but both result files are emptied at the start. They should stand if `HEAD`, the build's stamp and the list are those of the run before. Until then a restart costs about 15 minutes, no longer an hour.

## 8. Choices of mine

- **A gate that a red comparison stops.** A class file that differs is red like any line, and the judge rules. On the caches as they are, an edited `.fsi` that a root api imports can cause one with no fault in the batch, if the gather forgets the `touch`.
- **The failed programs of step 7** are read by the landing, which starts from the gate's result. No agent waits for them. It is the small agent that the coordinator asked for.
- **A second red gate** has a judge too, who can only clear or stop.
- **A change of a microGPT program** runs the whole gate again, since the gate runs these programs.
- **The PDF in a tree of its own.** The other way was to let the record wait for the gate's end, which lengthens the batch. A seeded tree costs some disk for two minutes.
- **A section that lacks the probe's report or its open checks is refused**, before any agent starts. A worker who has to guess them runs the probe's work again.
- **The gate looks at its end** whether the code changed under it, and the landing before its push. So a foreign commit cannot go out untested.

## 9. What the Workflow tool showed, and what is still to be shown

### The trials of 23 December, 18:14 to 18:17 UTC, run by the coordinator

Four small agents in the shape of the merged tree: `disk`, then `gate`, which runs long, and beside it `record` and `review`, one after the other. Each run was stopped once `disk` and `record` had ended.

1. **A changed first message makes every finished agent work again** (`wf_b7b5f21e-cc3`). The resume raised a number in the message of `disk`. `record` ran again too, though its own message was the same: `record.txt` holds two dates, and every key in the journal after `disk` is new. The tool's own line: "Resume matched nothing: 0 of the journal's 2 saved results served from cache."
2. **Without a change a finished agent comes back beside a cut one** (`wf_86f37543-f81`, `trials/trial-resume.js`). `disk` and `record` came from the journal, though `gate`, called before `record`, had no result. `gate` and `review` went on.
3. **A cut agent goes on in its own conversation** (the same run). `gate` had read `role.md`, which said "one", before the stop. The file said "two" before the resume. The agent kept its ID, saw the line that its call was interrupted, sent the call again, `sleep 100`, and returned "one". In the runs up to 22 December a new agent had started under the old key (thirteen runs, by the agent IDs in their journals). So the instructions have to hold for both.

**What the journals add on the order of the calls.** A key takes in the calls before it, but in the pipeline only those of the same item. In `wf_f91f033a-1d7` the skeptics had first started in the order D, N, W1, C, Z, W2, and at the resume in the order N, D, W1, C, W2, Z. The tool still served 19 of 19 results. In `wf_89ba8236-a2d` the last resume had another argument than the one before it (`holdSkeptics`), which no message holds, and 12 of 12 came back. So the arguments are no part of a key, and the order between rungs does not matter. The trial with lanes, below, shows it for another number of lanes too.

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

### The trials of 18:30 to 18:40 UTC, run by the coordinator

4. **A resume may have another number of lanes** (`wf_7733766f-67f`, `trials/trial-lanes.js`). Launched with 3 lanes, resumed with 1: all 5 finished results came back, only `skeptic:A` and `last` worked, and `done.txt` has seven lines.
5. **A cut agent reads its file again and starts nothing twice** (`wf_b94094a6-d57`, `trials/trial-cut.js`). It returned "two", the corrected word, and its command had started once. So the paragraph in `every-role.md` works.
6. **Three agents each read one real message** (`trials/trial-brief.md`): the gate's, the record's writer's, and that of a rung with a finished patch. What they could not follow, or read in two ways, and what holds now:

| What they found | Now |
|---|---|
| the PDF is built in the main tree beside the gate, against "nobody builds" | `spec-pdf.sh` builds the committed text in a tree of its own, and removes it. Its `test_spec_pdf.sh` runs with a stand-in for LaTeX; no real PDF was built with it |
| `wait.sh`: one mark for two agents; `to-the-agents.txt` looked for beside the script | section 4; the file is always the main tree's |
| "FD needs FA": in what? | the message says that only the landing is tied |
| the finished patch: whose commit is the tests patch, what must the section name? | a commit for each patch. The section names the patches, the probe's `REPORT.md` and `**Checks left.**`; the script refuses it without them, before the first agent |
| one JVM at a time: whose? | "beyond what your role's file has you run" |
| the ledger's new rows, before or after FACTS, which cites them | first |
| a foreign untracked file under `explorations/` stops the gather | it no longer does |
| "reserved points" and "points to report" | "points to report" everywhere; one filed is `<rung>.point.<n>` |
| when to detach, and what stands before the values | said once, in the message |
| a demo that nobody knows how to respell | without an answer its line would stop the batch. A ledger row by the repair answers it, and nothing runs again. The script takes a row for a demo's line only |

Left as they were, since no real batch trips over them: a list of the fields that a role returns, since the tool that takes the result shows the agent its schema, which the three readers did not have; the footer of a commit, which the skill's `committing.md` gives "whatever footer Claude Code suggests"; `(one)` in the list of step 7, which the gate hands on and does not read; what to do with a foreign untracked file, since the skill has an agent commit only what it wrote; "and run that" behind the proof that a section names.

### Still to be shown

1. `spec-pdf.sh` with the real LaTeX, about 90 seconds and a seeded tree, when the machine is free.
2. On the rehearsal tree, once the caches and the new driver are on it, with the machine to itself:
   - `explorations/coordinator/tools/library-build.sh`, twice: the first makes both libraries, the second should take seconds. Then `library-build.sh --from-nothing tmp/x`: 0 differ.
   - after an edit of one library `.fss` and one `.fsi`, both again: this is the proof of P-211 in small.
   - `gate-beside.sh tmp/g tmp/g/out 0` beside `ant testFast`: the seconds of each job, the length of `testFast` against the last gate's, and the highest memory.
   - step 7 on a list of three programs, then `step7-again.py` on one of them.
3. The whole gate of the next batch is the first real run of `gate.md`.

## 10. What the landing left

- **Off `main`:** `D`, on `wip/testfast-longest-track-first`, with its reason. It changes `build.xml`, so every tree's caches start again with it.
- **Before the next launch:** the manual, "Before the launch", "What has to be true first".
- **The skill writer's list** is with the coordinator. The skill's `tests-running.md`, line 61, still says that the gate runs no demos.
- **For the planner of the next batch:** its generator (the manual, "Before the launch", step 4).
