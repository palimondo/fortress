<!-- The state of the probe session's branches, kept by that session on the branch probe/session: the four probes of 31 December 2026, one line for each branch with its state, what it brings and what it leaves open. The state of the ten pieces of December stands in this file's history, up to 20e12f0815. -->

# Probe session: state

Session `session_01DVPMEiwBWTwQy19cfnL7dd`. The brief: `probes-2026-12-31/README.md`. Every branch starts from `d1bbbfa4ca`; the base build is `/home/user/fortress-base-probes`.

Begun on 31 December 2026, 10:00 UTC, at the curator's word of 09:21 UTC: "we can let it probe multiple things as we did before. So I'd like this probing work to continue in parallel with our process consolidation here."

**Done to begin:** nothing lay uncommitted in the container. Two local scratch branches of December are pushed as `wip/second-session-scratch-together-batch45` and `wip/second-session-scratch-together-with-run1`; never merge one. `main` at `af50d1038c` is merged into `probe/session`. The December worktrees are removed, each clean and pushed.

**Ended on 1 January 2027, 08:34 UTC,** by the curator's word ("How this work ends", below). The commits:

- `probe/takes`: `fc448065b9`
- `members`, its first two rungs: `75384132be`, the end of `wip/members-two-rungs`
- `probe/test-tracks`: `b359e15ccb`; it does not stand on `probe/together-2`
- `probe/together-2`: `6e3a9ba056`, with `takes`, `members` and its third rung, `dispatch` (`8a55c25418`) and the last commits. `dispatch` and `members`' third rung land only with it
- the ground for the consolidation of varargs declarations: `explorations/perf-probes/varargs/NOTES.md` on `probe/session`

What a landing takes into the record, and what it must not overlook: "To take into the record at the landing", below.

States: design, design stands, building, with the reader, ready.

| branch | state | brings | leaves open |
|---|---|---|---|
| `probe/takes` | **ready** at `fc448065b9` (last code `1a92433ff5`), read twice and mended by agents that did not build it (`READER.md`), the last two lines read by me; every unit test class green on that code by itself, 93 classes, 689 tests, 1 January 2027, 04:19 UTC. Not `705681368d`, which lets a `where` clause by, nor `1a98e82ecc`, which accepts an invalid pair of varargs methods and refuses a valid `override` | one value that says what a declaration takes: how many values, of which types, under which condition. 18 rows end, R-1634 the last, and the first halves of R-1331 and R-1724; no class file of either library changes; the check is not slower | R-1048, R-1510, R-1581, the second halves of R-1331 and R-1723, and one valid pair refused since R-1544's piece: the last commit on `probe/together-2`, on top of `dispatch`. R-1716 goes with R-773. Draft rows and ten facts in `record.md` |
| `probe/dispatch` | ends at `8a55c25418` (last code `7859bf8b46`) and **lands only together with the last commits of `probe/together-2`,** whose text of the overloading check is the right one. By itself it accepts an inherited `m(ps: (Any, String)...)` beside an own `m(x: Any)`, which `main` refuses, and runs one of them without an error (`READER-CHECK.md`, 1). Every unit test class green on its code (94 classes, 690 tests, run again by me), every expected failure as it says, 24,000 random sets | one answer, made at compile time, to when a declaration may run and at which static arguments: 20 of the brief's 24 rows end, 9 of the 11 quiet ones among them, and R-538 and R-1724 by half. Four rungs; ten repairs of its own faults, nine of them in the third | a size that nothing fixes (review-queue item 35): a declaration reached so dies now with a message, also where its body never reads the size and the program ran before (`SizeNotGivenUnread.fss`; none in the library or the gated programs). Two unrelated bounds stop with R-559's message, before a quiet wrong answer. R-538's other half; R-851 in two forms; R-1212 for methods |
| `probe/members` | **two rungs ready** at `75384132be`, the end of the branch `wip/members-two-rungs`, which is `12e7179e89` with one repair and its test (an invalid pair of varargs methods accepted, a valid `override` refused); read and mended by agents that did not build them (`READER.md`, `READER-OBJECTS.md`), the repair read by me; every unit test class green on that commit by itself, 93 classes, 690 tests, 1 January 2027, 04:29 UTC. The third rung, the curator's decision on R-773, is read and mended (`d442eb38e3`, `READER-WHERE.md`) and **lands only with `dispatch` and `probe/together-2`**: alone it lets programs through that the base refused and that then answer wrongly without an error, 1 January, 00:01 UTC | one table of the methods that a type has, read by the checks, the calls and the code generator: 15 rows end, 5 of 4,132 class files differ, each explained. Then object expressions checked and compiled as declared objects are, a rung of its own that needs the first: R-375, R-1303, R-1312, R-1826, R-1846. Then a member's own `where` clause says under which condition it is there: R-773, R-1716, R-777, R-1313, R-870, with 23 clauses in 8 gated programs and the paragraph of the specification | compiled, a member whose clause fails still runs in place of the one that it overrides, older than the rung (`XXXWhereBoundOverrideCompiled`, looked at on `probe/together-2`); R-774; R-77 and R-78 stay by P-60, R-597 and R-1513 for walk; the merge with `takes` stands on `probe/together-2` |
| `probe/test-tracks` | **ready** at `b359e15ccb`, read and mended by an agent that did not build it (`READER.md`); all its unit test classes green on that commit, 93 classes, 690 tests, 31 December, 21:56 UTC | three rungs: 26 failures that are gone become plain tests; the compiled tracks read the one library, all five green (3,367 cases); a key of a test file that nothing reads fails the test (R-1153, R-1560). `turn.py` takes them on a later `main` | `testFast` lasts about 21 to 25 minutes in place of 18, an estimate. The byte oracle stops with exit code 2 at `CallArgumentsForkCompiled` where its base lies before the turn: expected. `gate_compare`'s sum rises by 74, so it could hide a loss of as many; the counts to reach are in the report, section 5. `XXX6an` and `XXX6m` pin the output of R-1799, which `probe/members` ends: where both land, the two files go back to `compile_out_equals=` as on `main`. Git names no conflict there and takes the pinned ones, so both tests would turn red. R-462 is settled by the sources, not built. Items 663, 667 and 692 wait for the curator |
| `probe/together-2` | **ready** at `6e3a9ba056` (last code `dfaef3614f`), all of it read by agents that did not build it. Every test ran once on that code, 1 January 2027, 07:55 to 08:23 UTC: `compiler_tests` 2,247, `one_library_tests` 1,014, walk's `tests/` 1,217, 94 unit test classes with 691 tests, the three quick checks of microGPT under walk and compiled, none red. `TopLevelEnvGenJUTest` and `AstJUTest`, which `build.xml` leaves out, are red on `main` too. Not run: the demos, the nightly tests, the interpreter's suite on the compiled path, any timing | the solved merges, with the tests of all branches, and the last commit of `takes`: R-1048, R-1510, R-1581, the second halves of R-1331 and R-1723, the valid pair of R-1544 | how the branches are joined and in which order they land: `explorations/perf-probes/together-2/REPORT.md`. `dispatch` and the last commit in one batch (its steps 3 and 4) take the texts of this branch as they stand; `dispatch` on `takes` without the last commit needs the overloading check written once more, a state that nobody has built |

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

**How this work ends,** the curator's words in this session, 1 January 2027, about 07:28 UTC: "The reader that runs now is the last one. After it, only mend what a branch makes worse than main. Functions that take any number of values are no longer mended piece by piece: write down the seven places and the open faults for a consolidation with its own probe. Then run every test once, name the commits, and end." So:

1. The reader (`wip/read-together-2-check`) mends only what a branch makes worse than `d1bbbfa4ca`, and writes the rest down.
2. The note for the consolidation, `explorations/perf-probes/varargs/NOTES.md` on `probe/session`: the places that each know how a varargs declaration takes its values, and the open faults.
3. Every test once on the final commit of `probe/together-2`.
4. The commits named here and to the coordinating session, and the end.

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
- `members`, the third rung, from `READER-WHERE.md`: a compiled `asif` call in generic code ran the wrong member without a message; refused now with one (`70c4db8e7d`, `d2f64ac30f`); the test at the run is built on `probe/together-2-asif` by the worker of `members`. Overloads that only a clause orders ran wrongly; `class-plan-condition.patch`, tried, goes on `probe/together-2`. Two members of one signature under clauses that exclude each other stay refused, loud, as before: settled by neither the decision nor the specification, a decision not taken in its `record.md`. A boolean condition counts as a size condition in the specification's text now, the reader's wording (`40deb730f3`).
- `together-2`, its own commits, from its `READER.md`: R-1048 can land, with `26b3192a7e` in the same rung, never without; `3afdeff9a0` belongs to `dispatch`'s third group.
- `takes`: a functional method with a `where` clause, passed as a value, runs on the base and is refused on `705681368d`, loudly. Mended on `probe/together-2`; its worker brings the repair to `probe/takes`, whose last commit then moves.
- `probe/together-2-asif`, from `explorations/perf-probes/members/ASIF.md` there: R-1216 ends, R-818 in part. Three kinds of `asif` call are refused that ran before, sometimes wrongly and without a message; the widest, a receiver assumed at a static parameter, was the worker's choice, and the last reader keeps it. Two faults of walk are draft rows there.
- `takes` and `members`, 1 January: an object's `m(x: Any)` beside an inherited `m(x: Any, ys: Any...)` is accepted on `1a98e82ecc` and on `12e7179e89`, where `main` and walk refuse it. I ran it: every call that is accepted runs the object's own, so no answer is wrong, but the rules refuse the pair. Both branches have their repair since (`1a92433ff5`, `75384132be`); `f1cc3f3859` on `wip/read-together-2-order` is the repair for the joined branch.
- `dispatch`, 1 January: `g(p)` for a pair `p` held at `Any`, `g(x: Any, ys: (Object, Any, Boolean)...)` beside `g(x: (Any, String))`, is right on `main` and wrong without an error on `d52f9e83cc`. So the dispatch's half of the choice at one tuple comes to the branch; the checker's half, with `9ebc5f54ef` and `0119f72513`, stays on `probe/together-2`.
- `together-2`, from `READER-ORDER.md`: the choice of a varargs declaration at one tuple (`093f4a2720`) never lands without `9ebc5f54ef`. A note to R-538 and three draft rows, older than the probes, stand in that account.
- `dispatch` and `together-2`, 1 January: the check of overloads lets two kinds of ambiguous sets through, and the dispatch then picks one without an error: `amb(a: String, b: Any, bs: Any...)` beside `amb(x: (Any, String, Any, Any, Any), ys: ZZ32...)`, and beside `amb(ps: (Any, String, Any, Any, Any)...)`, at five values held at `Any`. Mended on both branches, with a third kind that random sets showed (`7859bf8b46`, `51892dd9a1`): of 6,400 random sets 143 ambiguous ones got through before and 3 valid ones were refused; of 24,000 now none, but for 16 with a generic `T...`. These have a cause older than the probes, without varargs: `p[\T\](x: Object, y: T, z: T)` beside `p(a: Any, b: String, c: ZZ32)` is accepted, though neither is more specific at `("s", "t", 3)` (`OverloadingOracle.excludes`; a draft row in `dispatch`'s `record.md`; the reader looks for the cause).
- `together-2`, from `READER-LAST.md`: two quiet wrong values stay open, on `main` too, each with an expected failure and a draft row: an overload under a `where` clause at an instance where it has the same parameter types as the one that is due (`XXXWhereBoundOverloadSameAtInstanceCompiled`), and an argument under `asif` where the value's own type has the other overload (`XXXAsIfArgumentBelowReceiverCompiled`). A third one is refused by name now. `(x asif T).greet()` stays refused: a right way needs a table in every trait, and no source asks for it.
- The curator's question of 31 December, 15:20 UTC, why a compiled program starts more slowly on the one library: answered, `explorations/perf-probes/start-one-library/NOTES.md`. Its three remedies are untried and belong to no probe; the coordinating session has them for PLAN.

## To take into the record at the landing

This session writes nothing in the record, so here is what the coordinating session has to file, and where each thing stands. Made 1 January 2027, from the inventory of 07:29 UTC.

**Rows, facts, sentences of the skills:** in `explorations/perf-probes/<name>/record.md` on each branch: `takes`, `members` (with the object expressions and the third rung; `ASIF.md` beside it on `probe/together-2`), `dispatch`, `together-2` (the draft rows of both last readers too), `test-tracks`. Not in any of them, or easy to miss:

- A generic function runs at a type that does not satisfy its own bound, on both paths, without an error: `one[\T extends Eq2[\T\]\](a: T)` at a `Sub` (`dispatch`'s `DESIGN.md`, "No constraint is overlooked"; `trial/FBound.fss`). Needs a row.
- The team's bytecode optimizer stops with a `NullPointerException` at `Compiled3`, `5` and `7`: `test-tracks`' `READER.md`, "Open". Needs a row.
- An error with an empty text is dropped by `Shell.compileWithErrorHandling`, and the check of conditional `extends` entries stays exponential where every entry brings the same name: `members`' `READER.md`, "What stays open" and finding 8. Each needs a row, or a word that it gets none.
- `bin/fortress junit` by hand reads the prelude unless `FORTRESS_LIBRARY=one` is set: `test-tracks`' `record.md`, for the skill.
- Why a compiled program starts about a second later on the one library, with three untried remedies: `explorations/perf-probes/start-one-library/NOTES.md`.

**What a batch must not overlook:**

- The order: `together-2`'s `REPORT.md`, "In which order it lands". `members`' third rung never without `dispatch` and the last commits of `together-2`; `dispatch` and the last commit (steps 3 and 4) in one batch.
- `takes` alone refuses one valid pair of dotted methods that `main` runs, `r[\U\](x: U): U` beside `r[\A extends Object, B extends Object\](a: A, b: B): (A, B)` (`XXXDottedReturnsItsOwnTuple`). The last commit, step 4, accepts it again (`DottedReturnsItsOwnTuple`). No program of the libraries or the gated folders holds one.
- `members` with `test-tracks`: `XXX6an.test` and `XXX6m.test` go back to `main`'s text; Git names no conflict.
- `gate_compare`'s sum rises by 74 with `test-tracks`, and the byte oracle ends with exit code 2 at `CallArgumentsForkCompiled`.

- On `takes` and on `members` alone, `programs/check/A1.fss` stops the compiler with a `ClassCastException`, where `main` refuses it with a message. `58b88bbbfd`, in steps 3 and 4, ends that.
- No step of the landing table was built exactly as it stands there, since later repairs belong to earlier steps. The gate is the first run of each.
- Known and not mended, my decision of 1 January: a dotted `m[\T\](x: Object, ys: T...)` beside `m(a: Any, b: String, c: ZZ32)` dies on `main` with a `VerifyError`, and on `together-2` one of the two runs without an error (`programs/check/B5.fss`). As functions `main` answers so already. The cause is older, `Formula.reduceOnce`, and a repair of a few lines is described in `READER-CHECK.md`; it touches the test on which the whole overloading check rests, and no reader is left to look at it. A rung of its own could take it.
- What is known of varargs declarations, for the consolidation: `explorations/perf-probes/varargs/NOTES.md`.

**For the curator, each with its default:**

- A size that nothing in a call fixes: review-queue item 35. Default: a run-time error.
- Two members of one signature under `where` clauses that exclude each other: the checker refuses them, walk runs them. Default: refused. `members`' `record.md`, "decision not taken".
- The specification's words "size conditions" cover conditions on booleans too now (`40deb730f3`). Default: the wording stands.

**Safety copies.** Uncommitted trees go to `wip/second-session-snap-<name>`, for a lost container only. Never merge one.
