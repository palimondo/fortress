<!-- What the reader of the probe test-tracks found, 31 December 2026: what was attacked and with what, each finding with its output, each repair with its commit and test, and what stays open. For the coordinating session and for the batch that takes the three rungs. Beside REPORT.md. -->

# The reading of the probe test-tracks

**Ready, with the reader's commits.** They are in `commits.txt`, so `turn.py take` brings them with the rungs. The branch is `wip/read-test-tracks`.

No test was lost, and none that I compared had stopped asking its question without the report saying so, but for six assertions in one program. What was wrong lay in the script that a batch uses, and in checks that the harness still did not make.

## Findings, by weight

### 1. `turn.py` failed its user at the step that a batch needs most

Tried on a later `main` with ten test files of my own, by the report alone. Each line below is what it did; each is mended in `990c992304`, with `test_turn.py` as its test, which failed first (`499621b94b`).

| call | what happened |
|---|---|
| `turn.py promote XXXname.test`, as the report writes it | `ValueError`: it wanted the folder too |
| `turn.py run X.test`, also without a folder | 'File not found or empty', and exit code 0 |
| `run`, on an expected failure that is gone and has a key | named the case `message` and not `gone`, so its advice was to respell the key |
| `run`, on a file with a key that nothing reads | '7 failures; 6 cases to look at', with no word on the seventh |
| `run` with failures | exit code 0. It is 1 now |
| `promote` of a program that imports an api beside it | moved the program and left the api. It takes both now, and stops before moving anything if another test needs the api |

The report said to call the script inside the later `main`. It is not there, and with its folder checked out but not committed `take` refuses: 'there are uncommitted changes'. Section 2 says now how to call it from another worktree.

### 2. The harness still passed over checks, in rung H

Rung H makes an unread key a failing test. Two kinds of check were still never made:

- **A check of a step that the file does not ask for,** as `run_out_contains=` in a file with `compile` alone. Test `fdbcb9d840`, 'expected:<1> but was:<0>', repair `fcea1d46a6`. No file of the tree has one: all 1,813 `.test` files of the six folders went through the harness's own check, and none has a key that nothing reads.
- **`compile_out_equals=` without a value.** 266 files say so that the compile prints nothing, and the harness skipped the key. Test `aad8c96c32`, 'expected:<compile_out_equals; expected nothing> but was:<null>', repair `f00dfe8b36`. All 266 ran against the one library. In the gated folders two fail, the team's `XXX6an` and `XXX6m`: the checker prints its own workings, 'This domain: ()' and four lines more. That is R-1799, which had no test and counted as silent. The repair belongs to the compiler, and `NeighbourCompilesJUTest` asks for those lines, so I left it. The two files pin today's output and say what comes back when it is mended.

### 3. Tests whose words were no longer true

- **`IntegralOpsRungN`** held six assertions on `LSHIFT` against `<<` and `RSHIFT` against `>>`. After the turn each repeated the line above it under its old message, since the one library has no `<<`. The report did not name them. They went, `bb4250800d`.
- Four programs said in a comment that they run against the prelude, `5197f956e8`.
- **R-886's test** went to `prelude_tests/`, so it would go with the prelude, though its rule is the compiler's. `XXXNativeHelperOwnCharOneLibrary` asks the same of the one library, `6b4647ea04`. There it is the harder case: the library's own `Char` does cross to Java, and the same line over it compiles and answers -97 for 'a'.

### 4. Places that the turn had missed

- `bin/BytecodeOptimizeCompilerTests`, the team's script, linked `Compiled0` to `Compiled9` against the prelude, where four of the nine no longer compile. It names the one library now, `4f7367db1e`. There is no csh on this machine, so I ran its lines with `export` for `setenv`: all nine link, run, and run by `runOpt`. The optimizer itself stops at `Compiled3`, `5` and `7` with a `NullPointerException` in `isDoubleWideType`; `3` and `5` do so against the prelude too. No row of the ledger has that.
- The link check's README named the prelude's jars for the turned tracks, `9d072604e7`.
- `record.md` lacked F-293, R-886, R-1799 and R-1850, four places of PLAN.md and `key.md`, and the sentences of `build-and-caches.md`, `worktrees.md` and `tests-running.md` that send a compiled test to the prelude. `REPORT.md` lacked the list of changed team tests that PLAN.md asks for: 59 files, now in section 3.

## What I attacked and found sound

**No test lost.** The cases that the `.test` files ask for, counted by a script of my own, are those of the five logs, track by track: 2,114, 119, 73, 17 and 1,044. No track holds two programs of one name but the two pairs that are meant so.

**No assertion lost.** Counted over every changed program, `assert`, `deny` and their like: 2,335 at the start, 2,333 when I came. Only `DefaultRenderRungS` (3) and `NumeralMostSpecificCompiled` (2) have fewer, and the report names them. Repeated ones: only the six above.

**Expected failures.** Of those whose key or reason changed, each fails for what its test is about.

**R-462.** The six commits that section 8 cites are there, with those authors and dates, and say what it says. P-37 takes the prelude's design where it is the team's later one, so the answer holds. One word less strong: `Comparison2.fss` stood in `not_working_library_tests/` on 22 July 2011. `ComparisonTest2`, which runs, asserts the same.

**The other probes.** Their designs do not meet this one.

## The script

`take` puts all commits on `origin/main` at `c76407c221` without a conflict, rung by rung, and the result is this branch's tree. It does so on the heads of the other probes too. Their new and changed tests, written against the prelude or for one library, then ran against the one library:

| branch | test files of the four turned folders | cases | to look at |
|---|---:|---:|---:|
| `probe/members` at `9a77f54ee1` | 16 | 28 | 0 |
| `probe/dispatch` at `c94d78b217` | 38 | 64 | 0 |
| `probe/takes` at `f48239fa72` | 6 | 8 | 0 |

The first two ran before the repair of `compile_out_equals=`, a key that none of the three adds. All three were still being worked on, so the batch runs `turn.py run` again on what it merges. It leaves out what they add to `one_library_tests/`, which reads the one library already.

## The tools

Small runs of what the report had not run:

- **Byte oracle**, one library's fourteen components and three atomic programs, base against branch: all class files the same. **It stops with exit code 2 in the batch that takes T**, if its base lies before T: `CallArgumentsForkCompiled` does not compile there on the one library, since its old text has `t0: RR64 = nanoTime()`. `AlsoArmThrowsJoinsCompiled` should do the same; I did not run it. So the batch has to read these two as expected.
- **Tree check**, named files: '15 programs, 15 compiled' on the one library, '6 programs, 6 compiled' on the prelude.
- **Class plan's `compare.sh`**: `libraries` whole, and `suites` cut to eight programs a folder: 6 for the prelude and 40 for the one library, 'NEW: 0'.

## Open

- **A command that tests against the wrong library and says nothing.** `../bin/fortress junit X.test` by hand reads the prelude, unless `FORTRESS_LIBRARY=one` is set. `UnsignedPrintingCompiled.test` passes so, 'OK (2 tests)', though it is the one library that it is meant to hold; `Hellos.test` fails for a type of the prelude, which can look like the failure that somebody waits for. `junit.sh` and ant's tracks choose rightly. `record.md` has the skill's sentences for it. A guard in the command itself would be a design question.
- **The optimizer's `NullPointerException`** (4). For the ledger: `bin/BytecodeOptimize default_repository/caches-one/bytecode_cache/Compiled3.jar` after `bin/fortress link ProjectFortress/compiler_tests/Compiled3.fss`.
- **Not run by me:** the five tracks after my changes. What these touch did run: `FileTestsJUTest` (6 tests), every file with an empty `_equals`, and each changed test. The misc track did not run in the probe either; of it the branch changes `FileTestsJUTest` and the list of what misc leaves out.
- `respell` changes the word `Character` in comments and strings too. It prints each line, so whoever runs it sees them.
