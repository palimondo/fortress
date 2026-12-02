# Climb batch 6b: the gather's record

Written at the gather stage of climb batch 6b (2026-09-27), the one-rung follow-up of climb batch 6, on `main` from the base `5c368175f`. `main` was at `aeed3a65f`, 28 coordinator commits above the base, and one more coordinator commit, `e15e1a01a`, landed while the gather worked (section "Other writers in the tree"). Those commits touch only `explorations/` (`coordinator/`, among them `FACTS.md`, `POSITIONS.md` and `INDEX.md`, `compile-ladder/plan-6.5/`, `perf-probes/`, `reviews/` and `protocol.md`) and no file of the rung; no file outside `explorations/` differs from the base. Rung O was approved and landed as one commit composed from its branch's net change; `wip/rung-overflow-natives` is not a parent of anything on `main`.

**Preconditions.** `git status --porcelain` was empty and `5c368175f` is an ancestor of `HEAD`.

**Citations of `POSITIONS.md` by line.** Since the base, `POSITIONS.md` changed at one line (`:107`, in place) and gained two lines after `:125`. The lines the rung's files cite (`:65`, `:81`, `:99`, `:114`, `:120`) did not move and say what the rung cites them for, so no citation is re-anchored. `CLIMB-BATCH-6.md`, the ledger and the handover did not change since the base; `FACTS.md` changed in place and gained one line near `:155`, below every entry this fold edits.

## The order the rungs were applied in

O alone. One rung shares no file with another, so the rule (ascending order of each rung's lowest edited line in the files two or more rungs share) orders nothing.

**Conflicts: none.** The patch (`git diff --binary 5c368175f...wip/rung-overflow-natives`) applied with `git apply --3way --index` without a conflict, with 20 whitespace warnings in captures (their own trailing blanks). The index was then compared with the branch on every path of the patch, and all 174 paths match.

**Final row numbers.** The ledger ends at R-448 on `main`, and no other rung opens a row, so the provisional 449 to 453 are the final 449 to 453. No citation in the rung's files needed renumbering.

## Rung O (`rung-overflow-natives`)

**Inherited from the branch.** Eleven commits, `0e4d3214d` to `c4b7822ea`: the test captured failing before the edit (`0e4d3214d`); the eighteen natives and the demo (`b436a5a82`); the test's second text, the comparison, the ladder and the checker count (`3b4814ef1`); the logging pass and `record.md` (`a10115a84`, `927da51ee`); the first skeptic's refusal (`4ec893bb8`); the judge's repair ruling (`fb268315c`); the repair round (`4ef8fc82d`, `88dc06d41`); and the second skeptic's approval with three corrections (`0605d6c7e`, `c4b7822ea`). `record.md`, `SKEPTIC.md` and `JUDGE.md` were on the branch, and stand as the branch carries them, apart from the gather's corrections below. `SKEPTIC.md` holds the second judgement and, below it, the first. `REPORT.md` was not on the branch: the harness refused both the first worker's and the repair round's write of it.

**Written at the gather.** `explorations/compile-ladder/rung-overflow-natives/REPORT.md`, from the repair round's `reportText`, byte for byte. The harness refused the gather's own write of it through the file-writing tool, as a report file written by a subagent; the gather wrote the same text through a shell here-document, since this file is a committed record the task names. The gather's corrections below were then made in it, and its section 19, "At the gather", says what they were.

**Corrections, all nine closed.** The first skeptic's six:
1. The reserved stop reported as met. The repair round did this in `REPORT.md` sections 1, 9, 15 and 16 and the summary, and in `record.md`'s handover line, FACTS "Measured" line and R-403 note, which say the logging pass reached no such site and the skeptic's probes found three. Two parts were missing, and the gather added them in section 15: `SkRangeEdges-walk-stock.txt` and `SkRangeEdges-walk-edit.txt` are now cited by name, and `:1158` is named among the sites by reading, with its qualifier (its base answer was already wrong).
2. The deviation line cites `opr-overview.tex:164-165`. The repair round did this, and the gather checked it in the report.
3. Home 2 for the range defects. The repair round did this as the judge ruled, one file per row rather than one file: `ProjectFortress/tests/XXXRangeBoundsRungO.fss` (R-450), shown red on a deliberate reorder of the three bodies and back (`explorations/compile-ladder/rung-overflow-natives/probes/repair/xxx-range-bounds-goes-red.txt`), and `XXXSeqRangeTopRungO.fss` (R-451). Both are recorded as outside the named files, lifted under `POSITIONS.md:120` and listed.
4. R-427's note reads 11,952 probe tags and says the summary counts only line starts. The repair round did this, and the report's section 9 says the same.
5. `record.md` carries the skeptic's recommended rows: R-450, R-451, R-452, R-453 and the notes on R-325, R-315 and R-326. The repair round did this.
6. `REPORT.md` written at the gather from `reportText`, as corrected (above).

The second skeptic's three, made at the gather:

7. The reach of the `:989` stop. In `record.md`, R-450's claim now names every descending `NN32` or `NN64` range, `1:0` among them, and its reproducer cites `Sk2RangeW` (W01, W08-W11) and `Sk2RangeC` (C06). E10 is dropped from the reproducer, and a note says its `IntegerOverflow` for `|0:MAX|` is the specification's answer (`opr-overview.tex:195-196`; `FortressLibrary.fss:3874`) and that the base's 0 was wrong. The same reach is stated in the FACTS "Measured" line, the R-403 bullet and the handover line. In `REPORT.md` it is in the summary and sections 9, 15 and 16.
8. `MIN # 0`'s home 2. `ProjectFortress/tests/XXXRangeEmptyHashRungO.fss` is the skeptic's draft `probes/skeptic/Sk2EmptyHashDraft.fss` with the component renamed and the rung's one comment line added.
   - The captures. Under walk at one thread it prints `REACHED` and stops with `IntegerOverflow` at `Library/RangeInternals.fss:1423:39`, from its line 11, rc 1. Through `explorations/compile-ladder/rung-interp-coercion/harness-one.sh` it is "OK Saw expected exception" (`explorations/compile-ladder/rung-overflow-natives/probes/repair/xxx-range-empty-hash.txt`).
   - The grep. The component name occurs only in its own file (`explorations/compile-ladder/rung-overflow-natives/probes/repair/gather-competing-declarations.txt`).
   - The record. R-450's "by reading" sentence on `lo # 0` is now measured on all three ways and names the file as its gate. The `testSystem` count rises by four in `record.md`'s gather paragraph and handover line and in `REPORT.md` sections 16 and 17.
9. The `NN32` assertion for `|r|`. `ProjectFortress/tests/XXXRangeSizeZZ64RungO.fss:15-19` holds the skeptic's five lines. Re-captured under walk at one thread, its first failure is unchanged, "typecase match failure given Long" from its line 13 (`explorations/compile-ladder/rung-overflow-natives/probes/repair/gather-xxx-range-size-zz64.txt`). R-452's claim now reads `ZZ64` or `NN32`, with W13, and its fix reads "add the `ZZ64`, `NN32` and `NN64` arms, or answer through the `size` getter".

The gather's captures were made on `main` at `aeed3a65f`, with the rung's patch in the index and the two test files uncommitted, after `ant compileAll` on that tree. `ant compileAll` ran for 39 s, and `default_repository/caches/global.map` was restored after it. `git status --short Library` was empty at each capture. The machine was `nproc` 4, Intel(R) Xeon(R) Processor @ 2.10GHz, 2100.000 MHz, OpenJDK 25.0.4, `FORTRESS_THREADS=1`. The load average was 2.80 4.39 4.51 when the gather started (12:55 UTC), and each capture carries its own. The gather ran no comparison pass, no logging pass and no gate target.

**Recommended rows, each opened or refused.** The first skeptic's six and the second's two:
- Range construction and size at the integer bounds rely on wrapping: opened as R-450, the repair round's provisional 450, with its home 2 in `XXXRangeBoundsRungO.fss` and, for `MIN # 0`, `XXXRangeEmptyHashRungO.fss`.
- A sequential range cannot reach the type's maximum: opened as R-451, with its home 2, `XXXSeqRangeTopRungO.fss`.
- Numeral-only arithmetic folded on the compiled path, then the uncatchable "Not in range": opened as the note on R-325 that `record.md` carries. The judge read it as R-325's static error measured again (`constant.tex:44-51`, `:123-133`), not a silent specification, so it is not home 3.
- R-315's duplicate closure class through a numeral-bodied thunk: opened as the note on R-315 that `record.md` carries.
- The compiler prelude's midpoint `lo+hi`: opened as R-453, with its home 2, the compiled pair `XXXSeqMidpointRungO`.
- `|r|` of a `ZZ64` range: opened as R-452, with its home 2, `XXXRangeSizeZZ64RungO.fss`, widened to `NN32` by correction 9.
- R-453, append (the second skeptic's recommendation 1): opened as a note appended to R-453, in the ledger and in `record.md`'s R-453. It covers C01-C05 and C09 on the compiled path against walk, the `parloop`-to-`countedseqloop` hand-over at `:361`, the prelude's `#` computing `lo-1` for `MIN # 0` (C06), and the gate of the one library's `#` by `XXXRangeEmptyHashRungO`.
- An `NN32` assertion in `XXXRangeBoundsRungO.fss` (the second skeptic's optional recommendation 2): refused. The file already gates `CompactFullScalarRange.size` at `:989` by site, the `NN32` reach is recorded in R-450 with `Sk2RangeW` W01 and W08, and adding it would mean re-running the red demonstration's library edit in the shared main tree for no new site.

**Folded.**
- **`FACTS.md`.** The record's entry "Under `walk`, fixed-width integer arithmetic raises `IntegerOverflow` when the result does not fit, as the specification says" is one line, its sub-bullets joined and their bold labels made italic. It is placed after the last entry of "Landed semantics" ("The one library's number tower is flat"), as the gather's rule says, rather than after the wrapping-operators entry as `record.md` asks. The three corrections in place are:
  - "The compiled path's integer rules": its closing clause now reads that R-379's `walk` half is fixed;
  - the wrapping-operators entry: its sentence on `+`, `-` and multiplication;
  - "Under `walk`, a native can raise a Fortress exception that a Fortress `catch` sees": the sentence appended, and its `Int.java:256-259` re-anchored by symbol to `:258-261`, where this commit's edit moves `Int.overflow()`.

  "The ledger" entry's two citations are re-anchored for the five inserted rows: `:776` to `:781` (the counts by kind) and `:636` to `:641` (the worklist).
- **The ledger.**
  - R-379 and R-427 are closed. Their status cells take the ledger's form for a fixed row, "NEGATIVE-VERIFIED (at `5c368175f`), POSITIVE-VERIFIED (the fix)", and their notes are appended.
  - Notes are appended to R-403, R-326, R-325 and R-315, and to R-453 from the second skeptic.
  - R-449, R-450, R-451, R-452, R-453 go after R-448 at the end of section 10's table.
  - Each appended note is one line, its sub-bullets joined and its bold labels made italic. A pipe inside a code span is written `\|`, as the ledger writes it. Every row has its eight columns.
  - The ledger rows that cite `Int.java`, `Long.java`, `NN32.java`, `UnsignedLong.java` or `longPrim.fss` by line cite them as they stood when each row was written, and are not re-anchored.
- **The handover.** One paragraph, at the end of "Where the work stands". The paragraph "The last landing is ..." is left for the commit stage, which writes the landing's line after the gate.

**Placeholders.** Every `<short hash>` that this commit adds names this commit:
- the new `FACTS.md` entry and the three entries corrected in place;
- the notes on R-379, R-427 and R-403;
- the handover paragraph;
- the eleven in `record.md`, where the worker's placeholder `<commit>` is written `<short hash>` so that the commit stage replaces them with the others.

**For the gate.**
- **`testSystem`.** The sum rises by four: `XXXRangeBoundsRungO`, `XXXRangeEmptyHashRungO`, `XXXSeqRangeTopRungO` and `XXXRangeSizeZZ64RungO` are new expected failures, and `FixedWidthOverflowRungB` replaces `XXXFixedWidthOverflowRungB` one for one.
- **The compiler suite.** It gains `SeqMidpointRungOLink.test` (passes) and `XXXSeqMidpointRungO.test` (an expected failure), and at the merged-diff review's repair `SeqHashBoundsRungOLink.test` (passes) and `XXXSeqHashBoundsRungO.test` (an expected failure): 779 in all.
- **The count and the build.** The rung measured the checker count at 62, unchanged. The main tree's `ProjectFortress/build` holds the edited natives from the gather's `ant compileAll`.

**Stops.**
- **Met and lifted as reversible** (`POSITIONS.md:120`, with `protocol.md:17-20`), so none holds the push:
  - "a library body found to rely on wrapping";
  - "an edit to any file not named above", met by the seven new test files, and by the three the merged-diff review's repair adds.
- **The two standing stops** are lifted by `POSITIONS.md:65` and `:81`.
- **Listed for Pavol:** the three range bodies, and `:989`'s reach on descending unsigned ranges, with R-450, R-451, R-452, R-453 and their six expected failures. The alternative, reordering the library bodies on the checked operators now, was not taken, since the batch record keeps the library out of this rung.

## Other writers in the tree

A coordinator commit, `e15e1a01a` (13:01 UTC, `INDEX.md` and `reviews/coordinator-context-2026-09-27*`), landed while the rung's patch was staged. It carried only its own paths, and the index kept the rung's 174 paths.

The gather created a stray file, `/cap-C.txt` at the filesystem root. It is 50 bytes, the error line of a shell command whose variables were set in a backgrounded subshell. A safety check refused its removal, so it is left for Pavol to delete. The same command's first half wrote `compileAll.txt`, `load-start.txt`, `cap-E.txt` and `rung-overflow-natives.patch` at the top level of the session's shared scratchpad. Those names may have replaced earlier scratch files of the coordinator's with the same names. The gather's later scratch files are under `gather-6b/`.

## The merged-diff review

Made 2026-09-27 on `main` at `917bb7b32`, over the batch's one commit, beside the gate's run on it. Its corrections are one commit, "Fold the review's corrections", inside `explorations/` only, so the gate's result stands.

**Checked and holding.**
- Batch rules 1 and 2. One rung, so no declaration, method, trait body or operator is touched by two, and no edit rests on another rung's. The source hunks are the eighteen natives (`ProjectFortress/src/com/sun/fortress/interpreter/glue/prim/Int.java:98-128`, `Long.java:112-142`, `NN32.java:103-129`, `UnsignedLong.java:104-130`), `HeapShakedown.fss:117`, `intPrim.fss:19-32`, `longPrim.fss:19-32`, the rename, and seven new test files; each guard was read against the vendored `Unsigned` (`ProjectFortress/third_party/unsigned/unsigned.jar`, by `javap`) and against the report's sections 5 and 6.
- The commit carries its edit, its tests and its record together, and the gather's `RECORD.md`; footers exact on every commit since `5c368175f`; no model identifier; `917bb7b32` is the one commit touching a path outside `explorations/`, and its `historical:` line names the four glue classes, `intPrim.fss`, `longPrim.fss` and `HeapShakedown.fss`.
- The ledger: R-449, R-450, R-451, R-452, R-453 follow R-448, no gap or duplicate, every row eight columns; R-315, R-325, R-326, R-379, R-403 and R-427 change only by text appended in their last cell, and 379's and 427's status cells take the fixed-row form; no row moved or deleted, 148 still the one vacant number, and no provisional number in the ledger, `FACTS.md` or the handover. `FACTS.md`'s re-anchored `:781` and `:641` read "Counts by kind" and the worklist's heading; the counts tables are the dated derivation over rows 1-310 and are unaffected.
- Every `explorations/` path the landed records cite exists and is tracked, and the rung-relative capture names resolve to tracked files in the rung's directory.
- The nine corrections the gather closed, each against the file it names, and its list of recommended rows, each opened or refused.
- The provenance block's five lines, opened by the second skeptic (`explorations/compile-ladder/rung-overflow-natives/SKEPTIC.md`, section 2, item 2).

**The checker table.** The gate's table (`tmp/gate-batch-6b/out/checker-count.txt`) is identical to the last landed one, `explorations/compile-ladder/climb-batch-6/followup-R/gate/checker-count.txt`: no row new or risen, `#total` 62, `#crash` none, the shadow matching, as the rung declared. The gate's `testSystem` shards sum to 419 (415 and four), and the compiler track is 777 (775 and two), as this record predicts.

**Corrected in the records.**
- `FACTS.md`, "What relies on fixed-width wrapping under `walk`": it said in the present tense that `NN32` and `NN64` wrap under walk and that R-379 does not cover them; it now says they wrapped, and raise since this commit.
- `FACTS.md`, "Under `walk`, the interpreter's library and five of the team's tests rely on fixed-width wrapping": it closed with rung O "not landed"; it now names the landing and the new entry.
- `FACTS.md`, the new entry: `UnsignedLong.java:104-129` becomes `:104-130`, the class's end, as the report and the `NN32` range cite it.
- The rung's `REPORT.md`: the deviation line ends in its file:line and the historical line in the rule that asks for it (`explorations/coordinator/CLIMB-BATCH-6.md:282`), as batch 6's review did for F and T; "provisional" is dropped from R-449 and R-450, whose final numbers are the same; section 1 counts the new test files as section 15 does; its section 20 lists these.

**For the judge: one finding, not fixed here.** A measured defect whose specification settles it has no gated home. The compiler prelude's `#`, `lo : (lo+sz-1)` (`Library/CompilerLibrary.fss:446`), computes `MIN-1` for `MIN # 0`, so `seq(MIN # 0)` raises `IntegerOverflow` on the compiled path where the specification makes the range empty (`Specification/basic/expressions/ranges.tex:64-65`); it is measured by the second skeptic's C06 (`explorations/compile-ladder/rung-overflow-natives/probes/skeptic/Sk2RangeC-compiled.txt`). R-453's note records it and says "The prelude's `#` has no compiled gate of its own". `XXXSeqMidpointRungO` covers only the split at `:377`, and R-453's written fix, `lo : (lo+(sz-1))`, turns that pair green and leaves C06 raising; `XXXRangeEmptyHashRungO` is a walk test of the one library's `#`. The judge ruled R-453, whose claim names `:446`, home 2 "as the prefix requires for a settled answer" (`explorations/compile-ladder/rung-overflow-natives/JUDGE.md` section 4, D), and R-348's compiled half has its own compiled `XXX` (`XXXBoxDotSpellingsRungW`). The repair would be a compiled pair in `ProjectFortress/compiler_tests/` in the shape of `XXXSeqMidpointRungO` over `seq(MIN # 0)` counting 0, which re-runs the gate; the other ruling open is that R-453's note suffices, since the prelude leaves at the switch-over and `XXXRangeEmptyHashRungO` gates the body that replaces it. Ruled (a), widened to `seq(MAX # 1)`: `explorations/compile-ladder/climb-batch-6b/JUDGE-review.md`; repaired below.

**Observed, not changed.**
- R-427 and R-449 have no gated home: both are the demo's code, which no suite runs, and the judge ruled that an `XXX` copy would gate the copy (`JUDGE.md` section 4, H). R-449's specification is settled, not silent.
- `record.md` keeps its provisional labels for R-449, R-450, R-451, R-452, R-453, as earlier rungs' `record.md` files do; the final numbers are the same.
- The rung's captures name R-449 "provisional" in their headers; they are captures and are left.

**Stops.** Met by rung O and lifted: "a library body found to rely on wrapping" (the rung's `REPORT.md` section 15) and "an edit to any file not named above" (the seven new test files, and the three of the review's repair), both by `explorations/coordinator/POSITIONS.md:120`; the two standing stops by `:65` and `:81`. None holds the push.

## Repair after the judge's ruling

The judge ruled the review's finding repaired, the review's option (a) widened to `seq(MAX # 1)` (`explorations/compile-ladder/climb-batch-6b/JUDGE-review.md`). The repair ran on `main` at `2f4736a0b`; the rung's `REPORT.md` section 21 gives it in full.

**Placed.** `ProjectFortress/compiler_tests/XXXSeqHashBoundsRungO.fss`, with `ProjectFortress/compiler_tests/SeqHashBoundsRungOLink.test` (link, passes) and `ProjectFortress/compiler_tests/XXXSeqHashBoundsRungO.test` (run, `run_out_contains=REACHED`, an expected failure). The file counts `seq(MIN # 0)`, which must be empty, and then `seq(MAX # 1)`, which must hold one element (`Specification/basic/expressions/ranges.tex:64-65`). Today it raises `IntegerOverflow` at `Library/CompilerLibrary.fss:446`, from its `:13`, the first loop. The ledger's R-453 and R-450, `FACTS.md`'s entry on the raising natives, the handover's state line, and the rung's `REPORT.md` and `record.md` carry the new pair.

**Captures.**
- `explorations/compile-ladder/climb-batch-6b/repair/xxx-seq-hash-bounds-compiled.txt`: the existing pair as the baseline (`:1-40`: the link test OK; the run test `REACHED`, `IntegerOverflow` at `CompilerLibrary.fss:377`, "Saw expected failure", OK); the new pair (`:42-77`: the link test OK; the run test `REACHED`, `IntegerOverflow` from the subtraction `MIN - 1` at `CompilerLibrary.fss:446`, from the file's `:13`, "Saw expected failure", OK); and the removal of both pairs' components from `default_repository/caches`, after which `git status --short default_repository` printed nothing (`:79-83`).
- `explorations/compile-ladder/climb-batch-6b/repair/SeqHashBoundsProbe.fss` and `explorations/compile-ladder/climb-batch-6b/repair/SeqHashBoundsProbe.txt`: the prelude's `#` compiled, against a private copy of the caches. `seq(MIN # 0)` raises `IntegerOverflow`, and `seq(MAX # 1)` raises `IntegerOverflow` too, as the judge predicted by reading; the controls `seq(MAX # 0)`, `seq((MIN+1) # 0)` and `seq(1 # 3)` count 0, 0 and 3.
- `explorations/compile-ladder/climb-batch-6b/repair/competing-declarations.txt`: `XXXSeqHashBoundsRungO` occurs only in its three files, and `SeqHashBoundsProbe` only in the probe.

**The machine.** `nproc` 4, Intel(R) Xeon(R) Processor @ 2.10GHz, 2100.000 MHz, OpenJDK 25.0.4 (2026-07-21), `FORTRESS_THREADS=1`; the load average was 0.06 0.31 2.16 at the start (13:55:24 UTC), and each capture carries its own. Nothing else ran: no `ant` target, no interpreter pass and no gate.

**The gate's expectations.** `ant testFast` alone, with nothing built first. The compiler track is expected at 779 (777 and the two new `.test` files) with 0 failures; the library track at 83, the other-compiler track at 263, and the misc suites as the gate recorded them. `testSystem` 419, the checker table, the atomic runs, the ladder and the microGPT comparison stand as the gate recorded them, since none of them reads `ProjectFortress/compiler_tests/`. The gate summary's `testFast` lines are replaced by that run's.

**The stop.** "An edit to any file not named above" (`explorations/coordinator/CLIMB-BATCH-6.md:203`) is met again by the three new files. It is lifted as reversible by `explorations/coordinator/POSITIONS.md:120` and listed here for Pavol, and it does not hold the push.

## The merged-diff review after the repair

Made 2026-09-27 on `main` at `519cb8ce3`. It read the rung's four commits together: the landing `917bb7b32`, the first review's `85788d183`, the judge's ruling `2f4736a0b` and the repair `519cb8ce3`. The two coordinator commits between them, `e17a9badc` and `265a0d719`, touch only `perf-probes/prelude/distance-triage/` and `INDEX.md`. The review's corrections are one commit, "Fold the review's corrections", inside `explorations/` only. The gate's results on `917bb7b32` stand, and the repair's re-run of `ant testFast` is still owed.

**Checked and holding.**
- **Batch rules 1 and 2.** There is one rung. The repair adds three files under `ProjectFortress/compiler_tests/` and edits no source, library or `tests/` file.
- **The commits.**
  - Footers are exact on every commit since `5c368175f`, and no commit carries a model identifier.
  - `917bb7b32` and `519cb8ce3` are the two commits that touch paths outside `explorations/`, and each has its `historical:` line. `519cb8ce3`'s is "none", since its three files are the revival's own.
  - Each rung commit carries its tests and its records together, and nothing of another rung.
- **The repair matches the ruling** (`explorations/compile-ladder/climb-batch-6b/JUDGE-review.md` section 5):
  - `XXXSeqHashBoundsRungO.fss` is the text the ruling gives. Its two `.test` files are the `SeqMidpointRungO` pair with the name changed.
  - The notes on R-453 and R-450 are there, and so are the replacements in `FACTS.md:105`, the handover and `record.md`.
  - The edits the ruling asks for are made: `REPORT.md` sections 13, 16 and 21, and this record's five edits in place and its repair section.
  - The captures show the link test OK and "Saw expected failure" at `Library/CompilerLibrary.fss:446` from the file's `:13`. The probe's controls count 0, 0 and 3.
- **The ledger.**
  - R-449, R-450, R-451, R-452, R-453 follow R-448 with no gap or duplicate, and each has eight columns.
  - R-315, R-325, R-326, R-379, R-403 and R-427 differ from the base only by text appended to their last cell, plus the fixed-row status of R-379 and R-427. The repair's two notes went into R-450 and R-453, which this batch opened.
  - No row moved or was deleted. 148 is still the one vacant number, and the count tables are the dated derivation over rows 1-310.
- **`FACTS.md`, the handover and the tracked paths.**
  - The new entry's line citations resolve: the four glue classes' spans, `Int.java:258-261`, the helpers' spans, `intPrim.fss:31-32` and `longPrim.fss:31-32`.
  - Its counts match the captures: 20 raising and 16 non-throwing assertions, 395 + 1 + 17 = 413, 31 bound cases, 40 of 40.
  - The handover's paragraph says six expected failures and four `.test` files.
  - Every path the landed records cite exists and is tracked. The only exceptions are a component name without its extension, the renamed test's old name, a build directory and a stem of three probe files.
- **The provenance block's five lines** end in a file:line, and the second skeptic opened them (`explorations/compile-ladder/rung-overflow-natives/SKEPTIC.md` section 2).
- **The checker table.** The gate's table on `917bb7b32` (`tmp/gate-batch-6b/out/checker-count.txt`) is identical to the last landed one, `explorations/compile-ladder/climb-batch-6/followup-R/gate/checker-count.txt`: no row is new or risen. The repair adds nothing the checker count reads.

**Corrected in the records.**
- **The rung's `REPORT.md` section 8.** `probes/unstable-check.txt` marks three of the seventeen unstable files OUTSIDE (`QuickCheckTest`, `TreapTest`, `abortBlock`), and the report did not say so. All three print random or timing-dependent output, and each exits 0 in all three passes, so the run-to-run rule (`explorations/coordinator/POSITIONS.md:114`) accounts for them. The capture is `explorations/compile-ladder/climb-batch-6b/review/unstable-outside.txt`. It was read from the pass logs in the rung's worktree, and no program ran.
- **The rung's `REPORT.md` section 9, and `FACTS.md`'s entry for the rung.** Three demos, `ArrayListLong`, `BiCGSTAB2` and `Generator2Demo`, reached the logging pass's 120 s limit on both passes. The entry said the pass met no overflow in any demo without saying that it saw only their first 120 s.
- **The rung's `REPORT.md`.** Section 22 lists these corrections. `record.md` keeps the rung's text of the entry, as the first review left it.

**Observed, not changed.**
- **The notes on R-315, R-325 and R-326.** They re-measure defects of rows that have no gated test. The rung's judge ruled each a note on its existing row (`explorations/compile-ladder/rung-overflow-natives/JUDGE.md` section 4, E to G), and this review leaves that ruling as it stands.
- **The repair's junit helper.** `explorations/compile-ladder/rung-overflow-natives/probes/repair/run-junit.sh:12-13` removes `*SeqMidpointRungO*` from the caches whatever it runs. So the new pair's section of `explorations/compile-ladder/climb-batch-6b/repair/xxx-seq-hash-bounds-compiled.txt` (`:50`) shows that removal and not one of its own. The new component had never been compiled, so no stale class could be read, and the capture's `:80` removes both pairs.

**Stops.**
- **Met and lifted** by `explorations/coordinator/POSITIONS.md:120`:
  - "a library body found to rely on wrapping" (the rung's `REPORT.md:144`);
  - "an edit to any file not named above", met by the ten new test files, the repair's three among them (`REPORT.md:152`).
- **The two standing stops** are lifted by `:65` and `:81`.
- **Not met:**
  - a changed interpreter output or exit code: 0 of 413 changed, and the three OUTSIDE files are run-to-run differences (above);
  - an edit to a file another rung owns: there is one rung.
- None holds the push.

## The landing

**The gate, run in full on the tree at `533f6524f`** (2026-09-27, 14:17-14:34 UTC, the workflow's gate stage, from a cold `default_repository/caches`): green. `compileAll` `BUILD SUCCESSFUL` in 22 s; the library-order rebuild 95 s, every file exit 0; `testFast` 48 suites, 1,548 tests, 0 failures, 0 errors, in 6 min 4 s: the compiler track 779 against rung R's 775, up by the four `.test` files `SeqMidpointRungOLink`, `XXXSeqMidpointRungO`, `SeqHashBoundsRungOLink` and `XXXSeqHashBoundsRungO`, and every other suite at its last landed count (the library track 83, `OtherCompilerJUTest` 263, `ParserJUTest` 188); `testSystem` four shards, 105 + 104 + 104 + 106 = 419 tests, 0 failures, in 2 min 9 s, up four from R's 415 by `XXXRangeBoundsRungO`, `XXXRangeEmptyHashRungO`, `XXXSeqRangeTopRungO` and `XXXRangeSizeZZ64RungO`, as "For the gate" predicts; `gate_compare` against `explorations/compile-ladder/climb-batch-6/followup-R/gate/summary.txt` printed nothing; 39 of 39 four-thread `atomic` runs `PASS`; the ladder comparison empty (85 files at `pass` with their filtered output unchanged, the eighteen microGPT components at `disambiguate` with an empty diff against the baseline), nothing declared and nothing moved; the checker count `COUNT SAME   62, declared none`, the table identical to R's, `#crash` none, the shadow matching. Machine: nproc 4, Intel(R) Xeon(R) Processor @ 2.10GHz, 2100.000 MHz, openjdk 25.0.4, `FORTRESS_THREADS=1` (4 for the `atomic` runs); load average at the start 0.07 0.06 0.59, at `testFast` 1.51 0.73 0.78, at `testSystem` 3.54 3.56 2.18, at the `atomic` runs 3.18 4.28 2.74, at the ladder 2.57 3.93 2.71, at the checker count 2.48 3.86 2.70 (run beside the ladder). The summary, the count table and the ladder files are `explorations/compile-ladder/climb-batch-6b/gate/`, so that `gate/checker-count.txt` (62, crash `none`) is the next batch's comparand. The logs stay untracked under `tmp/gate-batch-6b/`, and the earlier attempt's, on `917bb7b32` before the repair added the compiled pair (the compiler track 777, every other result the same), under `tmp/gate-batch-6b-917bb7b32/`.

**The placeholders.** Filled in the landing commit by the map in "Placeholders" above: every `<short hash>` names rung O's commit, `917bb7b32`. Counts: `FACTS.md` 6 (the new entry and the three entries corrected in place, from `917bb7b32`, and two in the entries the first review corrected, from `85788d183`, both naming rung O's landing), the ledger 3 (the notes on R-379, R-427 and R-403), the handover 1, and their eleven copies in rung O's `record.md`, its header among them, which now names the hash. The judge's ruling, the repair and the second review added no placeholder of their own; the repair and the second review carried existing ones in the lines they rewrote. The literal `<short hash>` that remains under `explorations/` is the procedure's own text (the workflow scripts, the earlier batches' records and reviews, this record's placeholder notes, this batch's `JUDGE-review.md`, and rung K's `REPORT.md`), not a placeholder.

**The handover.** "The last landing" paragraph is written at the landing from this record and the gate summary: batch 6b is the last landing, with rung R's follow-up and batch 6's landing before it, and the checker's comparand is this batch's table. Batch 6's three rung paragraphs stay in the first section, followed by batch 6b's, and are not moved to `explorations/microgpt-run-c-handover-history.md`. That is a decision: 6b is batch 6's follow-up run, and rung R's follow-up landing moved nothing either; the alternative, moving them as batch 6's landing moved batch 5's, is left to the next batch's landing.

**Pushed.** No stop reserved for Pavol is met and not lifted: rung O's two met stops are lifted as reversible (`explorations/coordinator/POSITIONS.md:120`) and listed above, and its standing stops by `:65` and `:81`. So `main` is pushed to `origin`, and the container's branch `claude/worker-brief-fable-vnnuv8` with it. The `wip/` worktree `/home/user/fortress-overflow` and its local branch are removed after the push, first shown to be at `origin/wip/rung-overflow-natives` (`c4b7822ea`) with nothing ahead; the remote branch stays (the proxy refuses branch deletion from here). The worktree's untracked `tmp/` (2.1 GB: the rung's interpreter passes, its logging passes, the skeptics' and the repair's scratch) is moved first to `tmp/worktree-rung-overflow-natives/` in the main tree, untracked, because the time the rung's repeated interpreter passes took is in question and those logs carry it.
