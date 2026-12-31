<!-- The state of the probe session's branches, kept by that session on the branch probe/session: the four probes of 31 December 2026, one line for each branch with its state, what it brings and what it leaves open. The state of the ten pieces of December stands in this file's history, up to 20e12f0815. -->

# Probe session: state

Session `session_01DVPMEiwBWTwQy19cfnL7dd`. The brief: `probes-2026-12-31/README.md`. Every branch starts from `d1bbbfa4ca`; the base build is `/home/user/fortress-base-probes`.

Begun on 31 December 2026, 10:00 UTC, at the curator's word of 09:21 UTC: "we can let it probe multiple things as we did before. So I'd like this probing work to continue in parallel with our process consolidation here."

**Done to begin:** nothing lay uncommitted in the container. Two local scratch branches of December are pushed as `wip/second-session-scratch-together-batch45` and `wip/second-session-scratch-together-with-run1`; never merge one. `main` at `af50d1038c` is merged into `probe/session`. The December worktrees are removed, each clean and pushed.

States: design, design stands, building, with the reader, ready.

| branch | state | brings | leaves open |
|---|---|---|---|
| `probe/takes` | **ready** at `705681368d`, read and mended by an agent that did not build it (`READER.md`); every unit test class green with it on `probe/together-2` (`db31aa5669`), 31 December, 22:03 UTC | one value that says what a declaration takes: how many values, of which types, under which condition. 17 rows end, and the first halves of R-1331 and R-1724; no class file of either library changes; the check is not slower | R-1048, R-1510, R-1581, the second halves of R-1331 and R-1723, and one valid pair refused since R-1544's piece: the last commit on `probe/together-2`, on top of `dispatch`. R-1716 goes with R-773. Draft rows and ten facts in `record.md` |
| `probe/dispatch` | read and mended (`wip/read-dispatch`, `9edb588a81`); its worker merges that, writes the report and runs every unit test class, then it is ready, 31 December, 22:12 UTC | one answer, made at compile time, to when a declaration may run and at which static arguments; what it changes for a `where` condition, two declarations of different numbers of values, varargs, and a type that nothing fixes | a size that nothing fixes (review-queue item 35); R-538 stays; R-851 ends in part, R-1212 for functions alone; an instance at an intersection stops with R-559's message; older gaps as drafts in `READER.md` |
| `probe/members` | **two rungs ready** at `12e7179e89`, read and mended by agents that did not build them (`READER.md`, `READER-OBJECTS.md`); every unit test class green with them on `probe/together-2` (`db31aa5669`), 31 December, 22:03 UTC. The third rung, the curator's decision on R-773, is built (`eb9cee43d0`) and with its reader since 21:43 UTC on 31 December (`wip/read-members-where`) | one table of the methods that a type has, read by the checks, the calls and the code generator: 15 rows end, 5 of 4,132 class files differ, each explained. Then object expressions checked and compiled as declared objects are, a rung of its own that needs the first: R-375, R-1303, R-1312, R-1826, R-1846. Then a member's own `where` clause says under which condition it is there: R-773, R-1716, R-777, R-1313, R-870, with 23 clauses in 8 gated programs and the paragraph of the specification | compiled, a member whose clause fails still runs in place of the one that it overrides, older than the rung (`XXXWhereBoundOverrideCompiled`, looked at on `probe/together-2`); R-774; R-77 and R-78 stay by P-60, R-597 and R-1513 for walk; the merge with `takes` stands on `probe/together-2` |
| `probe/test-tracks` | **ready** at `b359e15ccb`, read and mended by an agent that did not build it (`READER.md`); all its unit test classes green on that commit, 93 classes, 690 tests, 31 December, 21:56 UTC | three rungs: 26 failures that are gone become plain tests; the compiled tracks read the one library, all five green (3,367 cases); a key of a test file that nothing reads fails the test (R-1153, R-1560). `turn.py` takes them on a later `main` | `testFast` lasts about 21 to 25 minutes in place of 18, an estimate. The byte oracle stops with exit code 2 at `CallArgumentsForkCompiled` where its base lies before the turn: expected. `gate_compare`'s sum rises by 74, so it could hide a loss of as many; the counts to reach are in the report, section 5. `XXX6an` and `XXX6m` pin the output of R-1799, which `probe/members` ends: where both land, the two files go back to `compile_out_equals=` as on `main`. Git names no conflict there and takes the pinned ones, so both tests would turn red. R-462 is settled by the sources, not built. Items 663, 667 and 692 wait for the curator |
| `probe/together-2` | `takes`, `members` with its third rung and `dispatch` (up to `2b4a9e06d7`) stand together, with the last commit of `takes` and the member whose clause fails (`29792204f1`); at `db31aa5669` every unit test class was green; with its reader since 22:22 UTC on 31 December (`wip/read-together-2`); the final `dispatch` is still to be merged | the solved merges, with the tests of all branches, and the last commit of `takes`: R-1048, R-1510, R-1581, the second halves of R-1331 and R-1723, the valid pair of R-1544 | how the branches are joined: `explorations/perf-probes/together-2/REPORT.md` |

## What the reports have to carry

Found by the designs of 31 December, each to stand in the probe's report or `record.md` before its branch is called ready. I look for each of them there. Until then this is its home.

The curator's word of 31 December: such questions are to be settled from the record, the specification and the papers. Held against these, 15:20 to 15:28 UTC; I read the passages myself. Each worker has its answer.

Settled by the sources, no question any more:

- `dispatch`, a type that the call does not write and that nothing fixes: its bound under the call's static type, not the call's argument at the same place (`Specification/basic/overloading.tex:323-341`; POPL 2019, `Papers/Variance/resolve.tex`, Solve-Step; P-48). P-45 only says which pairs may stand together. Static arguments that a call writes go by position (`:157-159`).
- `dispatch`, `T` of the library's `APPCOV`: its bound, `Any`. The same paper names the join as the team's earlier assumption and gives it up (`:1124-1145`). So the library's `CVReduction` is to be repaired, first, and then the rule built. If that does not hold, the probe keeps the join and says why.
- `dispatch`, the declaration that the static call chose: its bound too. It stays unbuilt, as the open defect R-538. The sentence of the specification is the revival's of December, from P-48 and the paper.
- `takes`, the pair of methods that the Return Type Rule refuses (R-1544): refused, since a functional has one parameter, which may be a tuple, and methods are no exception (`Specification-1.0-frozen/basic/overloading.tex:125`; P-45). A piece of its own, with the five gated programs changed.
- `takes`, a varargs declaration takes a pair as two values before it takes it as one ("most specific").
- `dispatch`, a pair held at `Any`, at a call that names a varargs declaration: its two elements, as walk does. A call goes by the type that its argument has "when evaluated" (`basic/overloading.tex:145-156`), and the expansion to two parameters is more specific than the one to one (`:254-295`). Settled 31 December, 22:12 UTC, from the specification alone.

The first five were held against both papers afterwards, at the curator's question; no answer changed. The paper of 2011 (`Papers/Types/rules.tick`, "Specificity of Generic Function Declarations") says that the types inferred for the statically chosen declaration are not those of the one that runs, and leaves open how to find these; the paper of 2019 fills that in. The paper of 2019 says of methods too that each has "a single parameter possibly a tuple" (`intro.tex`). The ground for R-538 is that the later paper solves each call anew, not that the compiler's instance would be unsound. Neither paper has sizes or a conditional `extends`, so the two open ones stay open.

Open, for the curator, through the coordinating session:

- `dispatch`, a size that nothing fixes (R-446): review-queue item 35, refuse the call or a run-time error. The probe leaves it loud.

Decided by the curator, 31 December, in this session: R-773, which members a conditional `extends` scopes. To "The author says it at the method. All other methods are always there": "That's what team sketched and also makes most sense to me. Decision taken. No need to ask me again". That is way (d) in the report of `members`: a member is always there and is checked without the condition, unless its own `where` clause states it. The coordinating session has his words for P-151. Built by the worker of `members`, `eb9cee43d0`, and with its reader.

Draft rows, the program run first:

- `dispatch`: a generic function runs at a type that does not satisfy its own bound, on both paths, without an error (`trial/FBound.fss`). Walk's half stays open after the probe.
- `dispatch`: walk is the wrong one at edge case V5, `DeVarargsBesideGenericOne`: that is R-1505, no new row.
- `takes`: walk dies at `cnt(xs: (String, ZZ32)...)` with one pair (`programs/RPairToVarargs.fss`), unless it is R-1723's half.
- `takes`: R-1510's sentence on walk is stale.

**Before a branch is called ready, every unit test class (`*JUTest`) runs once on it,** not only the nearest: three were red on branches that I had called ready. `probe/together-2` runs them for `takes`, `members` and `dispatch`. `probe/test-tracks` does not stand there; its misc track ran by itself on `b359e15ccb`, 93 classes, 690 tests, all green (21:42 to 21:56 UTC).

Found since, 31 December, each with its home until a landing takes it:

- `takes`: its report and `record.md` carry the points above. R-1716, a coercion under the condition of an `extends` entry, goes with R-773 and is no question of its own. Seven draft rows wait in its `record.md`. Its reader's finds, `READER.md` on `wip/read-takes`: R-1048's pairs are accepted by the checker and then answer wrongly in compiled code, so that part waits for `dispatch` on `probe/together-2`; one valid pair is refused since R-1544's piece, to be repaired there too; ten more facts for `record.md`, and drafts for gaps that are older.
- `test-tracks`, ready: what a batch has to allow for (`gate_compare`'s sum, the byte oracle's exit code 2) stands in its row above and in its `REPORT.md`, section 5. The optimizer's `NullPointerException` at `Compiled3`, `5` and `7` needs a row of the ledger; its program is in `READER.md`, "Open". That `bin/fortress junit` by hand reads the prelude stands in its `record.md`, for the skill.
- `members`: its rows, facts and skill sentences stand in its `record.md`, for the landing. Its reader's find without a row: a type that extends a conditional trait at itself overflows the checker's stack, on `main` too (`XXXCondExtendAtItselfCompiled`); the worker drafts it. An error with an empty text is dropped by `Shell.compileWithErrorHandling`, so a refused compile looks like one that worked: `READER.md`, "What stays open".
- `members`, the object expressions, from `READER-OBJECTS.md`: R-1826 ends; a new row for walk's `(a, b) += (10, 20)`, which applies the operator to each pair of elements, a quiet wrong answer (`tests/XXXCompoundAssignTupleOperatorWalk.fss`); R-1445 is wider. Its worker writes them into `record.md`.
- `members`, the third rung: a compiled `asif` call in generic code runs the wrong member without a message where a member's own `where` clause names a static parameter of the scope; the base was right at a type that satisfies it. Found on `probe/together-2`, with the rung's reader to mend. **The third rung is not ready before that.**
- The curator's question of 31 December, 15:20 UTC, why a compiled program starts more slowly on the one library: answered, `explorations/perf-probes/start-one-library/NOTES.md`. Its three remedies are untried and belong to no probe; the coordinating session has them for PLAN.

**Safety copies.** Uncommitted trees go to `wip/second-session-snap-<name>`, for a lost container only. Never merge one.
