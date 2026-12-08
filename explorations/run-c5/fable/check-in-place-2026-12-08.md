<!-- The Fable form of C5's quick check in the microGPT walk check, 2026-12-08: an Opus worker's report on running explorations/run-c5/fable/check/MicroGptQuick.fss in place, adding it to tools/mg-run.sh as a third program counted as C4's and the APL program's are, naming the three in the manual and the batch script, and timing the three at once on climb batch 39's base build. -->

# The Fable C5's quick check, in place and in the microGPT walk check

The brief: the curator's ask of 22:1x UTC ("The fable form of C5 into our tests. Like we have the [C4] and the APL form.") and his correction of 22:2x UTC, relayed by the coordinator: the Fable C5's quick check is treated exactly as C4's and the APL program's are, in every way, its verdict counting in `mg-run.sh`'s exit; every place that names the check's programs names all three; a skill file is not edited, its sentences are listed here (section 6). The saved brief is `explorations/run-c5/fable/check-brief.md`.

**In short.**

- `explorations/run-c5/fable/check/MicroGptQuick.fss` runs in place, with no scratch layout and no copy or link: from the form's own folder, `explorations/run-c5/fable`, with walk's source path naming the form's `src` and `lib`, C4's `explorations/run-c4/src` as it stands, and C5's `AdamC4` shim in `explorations/run-c5/src`. 14 of 14, the values of the Fable report's section 5.
- `explorations/coordinator/tools/mg-run.sh` runs it as a third program, at once with the other two, in the quick and the full mode. Its output is `<work-dir>/MicroGptQuick.txt`, beside the other two. The script now exits 1 unless all three print `-- ALL PASS` and end `rc=0`; before, it exited 0 whatever the programs printed (section 3).
- The batch script and its manual name the three, and the commit stage lists `microgpt-walk.1` unless three programs pass. A new scenario, M3, holds that.
- **Timing, three at once on base39's build: 106 s, 117 s and 112 s for the whole, in three runs. Not under a minute.** The pair alone: 53 s. The Fable check alone: 96 s, so the minute of P-30 cannot hold with it in the check as it stands (section 4).

## 1. The check in place

C4's quick check runs from `explorations/run-c4/src`, where its imports sit beside it and `../../apl` and `../../run-c` reach the weights and the goldens (`explorations/run-c4/src/MicroGptFlatQuick.fss:18,34`). The Fable form's paths are the same strings, in the model (`explorations/run-c5/fable/src/MicroGpt.fss:16`, `corpusPath` and `weightsDir`) and in the check (`check/MicroGptQuick.fss:22`, `goldensDir`, and `:45`, the loader). From `src/` or `check/` they would name `explorations/run-c5/apl`, which does not exist. From `explorations/run-c5/fable` they name `explorations/apl` and `explorations/run-c`. So the check runs from there, and no line of code changes.

Walk finds an import in the run file's own folder first, then on `fortress.source.path` (`ProjectFortress/src/com/sun/fortress/Shell.java:1186-1199`, `sourcePath`, prepends the file's folder). The configured path is `;.;${_fr}/LibraryBuiltin;${FORTRESS_AUTOHOME}/Library;${_fr}/test_library` (`default_repository/configuration:44`), and `FORTRESS_SOURCE_PATH` replaces it (`ProjectFortress/src/com/sun/fortress/repository/ProjectProperties.java:261-269,320`; R-190). A relative entry is resolved against the current folder and dropped if it is no folder (`ProjectFortress/src/com/sun/fortress/useful/Path.java:38-60`). The run, from `explorations/run-c5/fable`, on base39's build, from an empty private cache:

    FORTRESS_HOME=/home/user/fortress-base39 FORTRESS_THREADS=1 FORTRESS_CACHES=<empty folder> JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=<folder>" \
      FORTRESS_SOURCE_PATH=';src;lib;../../run-c4/src;../src;.;${_fr}/LibraryBuiltin;${FORTRESS_AUTOHOME}/Library;${_fr}/test_library' \
      $FORTRESS_HOME/bin/fortress check/MicroGptQuick.fss

    step 1 loss 3.365966947584851 vs C4's 3.365966947584851 (10398 ms): diff 0.0 PASS
    step 1: max |gradient - C4's| over 4192: diff 2.7755575615628914E-17 PASS
    Adam: max |θ - C4's p| over 4192: diff 8.326672684688674E-17 PASS
    own weights: step 2 loss 3.4242727838717717 vs golden 3.424272783871772: diff 4.440892098500626E-16 PASS
    VERDICT: 14 PASS, 0 FAIL of 14 -- ALL PASS
    rc=0 secs=96

These are the differences of `REPORT.md` section 5. C4's `FlatArrays`, `FlatData` and `MicroGptFlat` load from `explorations/run-c4/src` as they stand, and `AdamC4` from `explorations/run-c5/src`, where C5's report keeps it. No name on the path is declared twice: the folders hold `MicroGpt`, `MicroGptData`, `ArrayAlgebra`, `MicroGptQuick`; C4's `FlatArrays`, `FlatData`, `MicroGptFlat` and its two checks; C5's `AdamC4`, `ArraysC5`, `DataC5`, `MicroGptC5`, `MicroGptC5Quick`. The run wrote nothing in the tree (`git status --porcelain --ignored explorations/run-c5/` printed nothing).

The check's header comment (`check/MicroGptQuick.fss:1-12`) now gives this way of running it, beside `walk.sh`. No other file that the Fable report cites changed or moved; `walk.sh` still lays its scratch folder as before (its copy of the check differs from the last run only in that comment; no run of `walk.sh` after the edit shows it).

## 2. The script, the manual and the batch script

- `explorations/coordinator/tools/mg-run.sh`. A function `run <run folder> <program> [<source folders>]` (`:28-45`) holds the body that each program ran before, unchanged but for an optional third argument. It sets `FORTRESS_SOURCE_PATH` to the given folders ahead of the configured `fortress.source.path`, which it reads from `$FORTRESS_HOME/default_repository/configuration` (`:39`), so that the script holds no copy of that line. The pair runs as before (`:46`), and the Fable form's check beside it, from `explorations/run-c5/fable`, with `src;lib;../../run-c4/src;../src` (`:47`). Each writes `<work-dir>/<name>.txt`. The exit (`:49-51`): 0 when every output holds `-- ALL PASS` and ends `rc=0`, else 1. The header (`:2-13`) names the three, the Fable check's folder and source path, and the exit.
- `explorations/coordinator/climb-batch-workflow.md:291`, the commit stage's step 0: the three programs by name, about 110 s in all, and "Unless all three programs print `ALL PASS`".
- `explorations/coordinator/climb-batch-workflow.js`: step 0's line on the tool (`:1895`) names the three; the structured result asks for the verdict lines of the three programs (`:1916`); `mgPassed` (`:2548`) asks for three `-- ALL PASS`, not two, and the item says "all three quick programs"; the commit stage's comment (`:1866`) gives about 110 s. The commit stage's grep, `grep -h "VERDICT\|^rc=" <work-dir>/*.txt` (`:1896`), reads the third file with the other two, unchanged.
- `explorations/coordinator/tools/workflow-scenarios.js`: `MG_PASS` (`:508`) holds three programs' lines, and scenario M3 (`:230`), two programs passing and no lines of the third, expects `microgpt-walk.1`. Against a scratch copy of the script with `mgPassed` back at `>= 2`, M3 is `BAD` ("problems: 1"); against the script, `node explorations/coordinator/tools/workflow-scenarios.js` ends "problems: 0" (82 `ok` lines, 81 before M3), and `node explorations/compile-ladder/plan-39/manifest/check39.js --run 1` ends "problems: 0".

`mgPassed` applied to the verdict lines of the third timed run below (`grep -h "VERDICT\|^rc=" <work-dir>/*.txt`, six lines, three `-- ALL PASS`) returns true. The exit test of `mg-run.sh:49-51`, run alone on sample files: two passing files give 0; with a `-- FAILED`/`rc=1` file, with an `rc=124` file and no verdict, or with a missing file, 1.

## 3. The exit before and after

Before this change, `mg-run.sh` ended with a bare `wait`, whose status is 0 whatever the background jobs return (`bash -c '(exit 3) & wait; echo "wait=$?"'` prints `wait=0`, bash 5.2.21), so no program's verdict set its exit; the commit stage reads the verdicts from the output files. The correction asks that the Fable check's verdict count in the exit as the other two do. Its exit now follows all three (section 2). The commit stage only logs the exit (`echo EXIT=$? >> <log>`, `climb-batch-workflow.js:1893`), and nothing in the script reads its value, so a failing check now ends that log with `EXIT=1` and changes nothing else.

## 4. The timing

On climb batch 39's base build, `/home/user/fortress-base39`, at `690f0eaa69`, clean (`git status --porcelain` empty). Between `690f0eaa69` and the commit of this work, `git diff --stat` over `ProjectFortress/src`, `ProjectFortress/astgen`, `build.xml`, `Library`, `ProjectFortress/LibraryBuiltin`, `bin` and `default_repository/configuration` prints nothing, and over C4's and the APL program's folders, the goldens and the weights nothing either. Base39 has no `explorations/run-c5/`, so the programs ran from the main tree and the build from base39: the committed `mg-run.sh` copied to scratch with its two lines that set the tree changed, `cd /home/user/fortress` and `FORTRESS_HOME=/home/user/fortress-base39` (a `diff` shows those two lines only). Each program from an empty private cache, as the script makes them; the whole timed around the script with `date +%s.%N`; each program's figure is its `rc=... secs=` line.

The machine (`machine.sh`'s lines, the same in every file): `nproc 4`, `Intel(R) Xeon(R) Processor @ 2.10GHz`, `cpu MHz 2100.000`, 15 GB of memory, `openjdk version "25.0.5.1" 2026-11-17`, `FORTRESS_THREADS=1`, `JAVA_FLAGS -Xmx4g -Xss64m`. No other JVM ran during any run (`ps` listed none before each), and no other command of this work ran beside runs 2 to 4; during run 1 the check's header comment was edited (a comment only, read before or after, the same code).

| run | 1-min load at start | `MicroGptFlatQuick` (C4) | `MicroGptAplQuick` (APL) | `MicroGptQuick` (Fable C5) | whole | exit |
|---|---|---|---|---|---|---|
| 1, the three | 0.13 | 55 s | 63 s | 106 s | 105.9 s | 0 |
| 2, the three | 2.18, the decay of run 1, nothing running | 61 s | 73 s | 117 s | 116.6 s | 0 |
| 4, the three | 0.48 | 56 s | 64 s | 112 s | 111.8 s | 0 |
| 3, the pair alone (`mg-run.sh` as at `7e3fe5b7b9`, the same two lines changed) | 0.48 | 44 s | 54 s | — | 53.3 s | 0 |
| the Fable check alone (section 1's command) | 0.01 | — | — | 96 s | — | rc=0 |

Every program printed `-- ALL PASS` in every run: 7 of 7, 7 of 7 and 14 of 14. Run 4's files:

    --- base39-three-run4 MicroGptQuick 2026-12-08T22:29:15Z
    loadavg 0.48 1.47 1.06 3/161 4445
    total 81 s
    VERDICT: 14 PASS, 0 FAIL of 14 -- ALL PASS
    rc=0 secs=112

**The whole does not stay under a minute: 106 to 117 s with the three, against 53 s for the pair alone in a run on the same machine and build.** The Fable check alone takes 96 s, over the minute by itself. Its program's own clock (`total`) gives 78 to 86 s of its time to its 14 checks: it runs the Fable form's step four times (document 0 and 1 from C4's weights, then from its own loader) and C4's step twice, and each Fable step takes about 9 to 10 s at one thread (run 4: `step 1 ... (8990 ms)`, `step 2 ... (9738 ms)`). Beside it, C4's and the APL program's runs slow by about 10 s each (44 and 54 s alone, 55 to 73 s beside it): the three JVMs share 4 CPUs. The skill's rule against recording walk timings yields here to the brief, which asks for them.

## 5. Decisions

- **The run folder: `explorations/run-c5/fable`, the form's own folder, not `check/`.** The alternative, running from `check/` as C4's check runs from its own, needs `../../../apl` in the check and in the model's line 16; the model's text is what the Fable report counts (section 4 of `REPORT.md`, `count.py`), and the brief keeps the cited files where they are. From the form's folder no code changes.
- **Imports by `FORTRESS_SOURCE_PATH`, the configured path read from the configuration file.** The alternatives, a link or a copy of C4's files, the brief rules out; a `.fortress/configuration` repository in the folder (`ProjectProperties.java:129-131`, the repository search) would copy every line of the configuration. The prefix is set only for the Fable check; the pair runs as before.
- **`AdamC4` from `explorations/run-c5/src`.** The check needs C4's `adam` and `learningRate` under other names, since an import alias binds nothing (R-1181, cited in `explorations/run-c5/src/AdamC4.fsi:1-3`); C5's shim does that by importing C4's `MicroGptFlat` as it stands. It stays in C5's folder, where C5's report cites it.
- **The exit follows the three programs** (section 3), as the correction asks; the alternative, a bare `wait`, lets no verdict count. No decision of the curator covers the pair's exit before this; I acted on his words that the third's verdict counts in the exit as the other two do.
- **In the full mode, the Fable form's quick check runs beside the full pair**, since the form has no fuller check and the correction asks it be treated as the others in every way. The alternative is to leave it out of the full mode.
- **The Fable check's output is `<work-dir>/MicroGptQuick.txt`**, named after its program as the others are, so that the commit stage's grep and `mgPassed` read it with no change of the grep.

## 6. Sentences of the skills, for the skill writer (not edited)

- `.claude/skills/fortress-repo/references/interpreter.md:178`, "The model program": "The script runs the quick pair at once, `MicroGptFlatQuick.fss` and `MicroGptAplQuick.fss`: two forward and backward passes each, against the reference values, in about 56 s for both. Each starts from an empty private cache and writes `<work-dir>/<name>.txt`. Read its `VERDICT:` line and its last line, `rc=`." New words: "The script runs three quick checks at once: `MicroGptFlatQuick.fss` (C4) and `MicroGptAplQuick.fss` (the APL program), two forward and backward passes each against the reference values, and the Fable form of C5's `explorations/run-c5/fable/check/MicroGptQuick.fss`, 14 checks against C4's values on the same inputs and the reference values, which runs from `explorations/run-c5/fable` with its imports on `FORTRESS_SOURCE_PATH`; about 110 s for the three on 4 CPUs. Each starts from an empty private cache and writes `<work-dir>/<name>.txt`. Read each file's `VERDICT:` line and its last line, `rc=`. The script exits 0 only when all three print `ALL PASS`."
- The same section, `:180`: "It runs the full pair, `MicroGptFlatCheck.fss` and `MicroGptAplCheck.fss`, with 40 checks each and a 90-minute timeout." New words: "It runs the full pair, `MicroGptFlatCheck.fss` and `MicroGptAplCheck.fss`, with 40 checks each, and the Fable form's quick check, which has no fuller one, with a 90-minute timeout."
- `.claude/skills/fortress-repo/SKILL.md:29`, the glossary's **model program**: "It has two programs: the flat program, which the record calls C4 (...), and the APL program (...). Each has a quick check beside it, `MicroGptFlatQuick.fss` and `MicroGptAplQuick.fss`. A model line is a source line of either program." It names the check's programs. New words, if the Fable form is to be a model program: "It has three programs: the flat program, which the record calls C4 (`explorations/run-c4/src/MicroGptFlat.fss`), the APL program (`explorations/apl/mg/MicroGptApl.fss`) and the Fable form of C5 (`explorations/run-c5/fable/src/MicroGpt.fss`). Each has a quick check: `MicroGptFlatQuick.fss` and `MicroGptAplQuick.fss` beside theirs, and `explorations/run-c5/fable/check/MicroGptQuick.fss`. A model line is a source line of any of the three." This also makes the Fable form's lines model lines, a point to report in every brief that names them: section 8 asks it.

## 7. The record

- **Sentences of the record that the change makes false.** P-30 (`explorations/coordinator/POSITIONS.md:28`): "The commit stage of each batch ... runs the check as `explorations/coordinator/tools/mg-run.sh`, the quick versions of microGPT's two programs at once, outside the gate." Now three. POSITIONS is not mine to write; the coordinator records it. The same entry's title, "must take less than a minute", is a goal that the measured check misses (section 4).
- **Defects.** None.
- **For FACTS.** The check's time: with the Fable C5's quick check, `tools/mg-run.sh`'s quick check under walk takes 106 to 117 s for the whole (three runs), against 53 s for the pair alone, on a 4-CPU Intel Xeon at 2.10 GHz, JDK 25.0.5.1, `FORTRESS_THREADS=1`, `-Xmx4g`, at base build `690f0eaa69`; the Fable check alone takes 96 s. Limits: one machine, one build, three runs and one of the pair; at one thread only. The choice it settles: whether the check can stay under P-30's minute with the Fable check in it as it stands; it cannot. Evidence: section 4's runs.
- **Commands.** Section 1's command, the Fable check run in place by hand. The base39 timing's driver: the committed `mg-run.sh` with `cd "$(dirname "$0")/../../.."` made `cd /home/user/fortress` and `FORTRESS_HOME="$(pwd)"` made `FORTRESS_HOME=/home/user/fortress-base39` (`sed` on a copy under `tmp/`), so that programs of the main tree run on a base build that lacks them, each from an empty private cache; `old-fortress.sh` does not serve here, since it seeds its private folder with the base's warm caches.
- **Rules for the skills.** A brief that times `mg-run.sh` on a base build whose commit lacks a program needs that driver: the script takes its build from its own tree.

## 8. Questions for the curator (decisions not taken)

- **The minute of P-30.** With the Fable check, the walk check takes about 110 s; without it, about 53 s; the Fable check alone, 96 s. The alternatives: (a) keep the three and restate P-30's minute, as about two minutes; (b) shorten the Fable check, for example its section 3, the two steps from its own loader against the goldens, which repeats what its section 1 shows against C4 on the same inputs (it would drop 4 of the 14 checks and two of the six steps; not measured); (c) run only the Fable check at more threads (`FORTRESS_THREADS`), which the script sets for all three (not measured); (d) keep the pair as the check of the minute and run the Fable check after it. The evidence: section 4.
- **Whether the Fable form is a model program**, its lines model lines and so a point to report (`SKILL.md:29`, section 6). The correction treats its check as the other two; the glossary's words decide what briefs report.
