<!-- The repair of climb batch 39b's red gate: tests/Array2SliceAtNonzeroBase.fss leaves the compiled list by the gate judge's ruling, one line of suite-compiled.tsv, a sentence of the step's README, the batch record's item and the judge's items on PLAN.md's list; no file of the original tree, no test file and no path of the two stages changes. -->

# Climb batch 39b: the repair of the red gate

Written on `main` above `903198919e`, the judge's ruling (`explorations/compile-ladder/climb-batch-39b/JUDGE-gate.md`), base `c065187c33cae16f2c150c4a1bbbe8db4a026d3a`. One launch of the repair worked this stage: at its start `git status --short` of the main tree printed nothing, no commit followed `JUDGE-gate.md`'s, this file did not exist, and no `ant`, `java` or `fortress` process ran. Every call was set up as the skill's `build-and-caches.md` gives it, from `/home/user/fortress`. The repair built, compiled and ran nothing: it edits records only.

## What was red

One line of the gate, at step 7, a listed program. The gate's step 7 summary, as the gate stage returned it, less its `JOINS` lines:

    LISTED	346	PASS 345	FAIL 1	LEAVES 0	GONE 0
    CANDIDATES	27	JOINS 11
    FAIL	one	tests/Array2SliceAtNonzeroBase.fss	run exit 1: java.lang.AbstractMethodError
    EXIT=1

The run's error: 'java.lang.AbstractMethodError: Receiver class RangeInternals$LeftRange2D does not define or inherit an implementation of the resolved method 'abstract fortress.FortressLibrary$\=FullRange?Tuple?...FZZ32,...FZZ32?? atMost(\=Tuple?...FZZ32,...FZZ32?)' of interface fortress.FortressLibrary$\=BoundedRange?Tuple?...FZZ32,...FZZ32??.' The ruling is `JUDGE-gate.md`: the cause is R-1280's kind in the library and R-996's order in the bridge pass, the base's own build having written both the failing and the working bridge, so no commit of the batch is the cause, S, N and B are cleared, and the program leaves the list (`fortress-repo` skill, `gate.md:72`).

## What was done, by the ruling's instructions

| instruction | done |
|---|---|
| 1. The list | The line `tests/Array2SliceAtNonzeroBase.fss<TAB>one` removed from `explorations/compile-ladder/gate/suite-compiled.tsv` (it stood at `:19`, added by rung S's `c27be39363`), and nothing else: `git diff` of the file shows that one deleted line, and `grep -v '^#' explorations/compile-ladder/gate/suite-compiled.tsv \| grep -c .` prints `345`. `ProjectFortress/tests/Array2SliceAtNonzeroBase.fss` changes no line and stays in the walk suite. It is no candidate after the edit: `git log -1 -- ProjectFortress/tests/Array2SliceAtNonzeroBase.fss` prints `ff19305cca 2026-10-23`, an ancestor of the base (`git merge-base --is-ancestor ff19305cca c065187c33` holds), and `git diff --name-only --diff-filter=AMR c065187c33 HEAD -- ProjectFortress/tests \| grep -c Array2Slice` prints `0` (`explorations/coordinator/tools/suite-compiled/run.sh:48-54`). |
| 2. The step's README | The sentence added in `explorations/coordinator/tools/suite-compiled/README.md:14`, after "(`expectedMoves`, "path (library): reason").", word for word as the ruling gives it. The README is among step 7's tools (`explorations/coordinator/climb-batch-workflow.js:1421-1422`), so the script runs step 7 alone again after this repair and lets the gate's other stages stand (`repairRerun`, `:1709-1713`; `gateSuitesRole`, `:1734`). |
| 3. The batch record | One item added in `explorations/compile-ladder/climb-batch-39b/RECORD.md` after the review's blocking finding (`:369`): the program left the list by `JUDGE-gate.md`; the cause, R-1280's kind in the library (`Library/RangeInternals.fss:221`, `:646`, `:749-751`; `Library/FortressLibrary.fsi:2407`) and R-996's order in the bridge pass (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1574-1577`), the base's build having written both bridges; S, N and B not at fault; its return with climb batch 40's library repair (`JUDGE-review.md`, instructions 2 to 4, the test of instruction 3 first). The item ends with the ruling's three items, each with its kind and its place (below, "The judge's items"). |
| 4. The ledger | No note written on R-1280 or R-996. The judge's `ledger.py note 1280 ... --check` on a note of the leaving printed "does not fit; ... now the notes have 96 left and the row 110" (`JUDGE-gate.md`, instruction 4), and both rows' rewrites are climb batch 40's by `JUDGE-review.md`'s instructions 2 and 5, which name the leaving. No other row or FACTS entry changes. |
| 5. The report and the commit | This file; one commit on `main`, its message saying that no file of the original tree changes; not pushed. |
| 6. The gate after | Not run here: the brief runs no full gate, and the script runs step 7 again after this commit. By the ruling it prints `LISTED 345 PASS 345 FAIL 0 LEAVES 0 GONE 0`, `CANDIDATES 27 JOINS 11`, the same eleven `JOINS` lines and `EXIT=0`; its `list.tsv` is what the landing copies over the list (`gate.md:9`). A `FAIL` line for another listed program with an `AbstractMethodError` in a range class would be the same order in another draw (R-996): it leaves by the same rule, with a line on R-1280 or a row of its own in climb batch 40. |

## Deviations from the ruling

1. Five files, not four. The ruling's instruction 5 names the commit's four files; the brief's paragraph on the items for the curator puts their entries in this commit too, so `explorations/coordinator/PLAN.md` is the fifth: judge-gate.1 and judge-gate.2 are settled fixes that owe work, each a clause on phase 4's list "Beside the steps", the list for the batch after as `PLAN.md`'s "Where we stand", "Next", names it (`PLAN.md:12`). `PLAN.md` is prose under `explorations/`, a path no gate stage reads.
2. `RECORD.md` gets a second bullet beside instruction 3's item: judge-gate.3, a question of form, under its heading "Left for the coordinator", where the brief has the gather list such items; the gather has run, so the repair writes it.

## The judge's items

Each was tested against the record before it was placed: R-1280's row (`explorations/fortress-gap-ledger.md:969`, "The repair is the library's"), `Specification/basic/traits.tex:640-645`, R-996's row (`:1272`, "No site traced"), F-232, F-354, F-408 ("each of these three keeps its first candidate by place"), and the workflow's manual (`explorations/coordinator/climb-batch-workflow.md:23`, `expectedMoves` "programs declared to leave the gate's compiled list"), which names no path for a judge's leaver. None is a fork or an ask, so none is filed for the curator.

| id | kind | settled by, or section | where |
|---|---|---|---|
| judge-gate.1 | settled fix | `Specification/basic/traits.tex:640-645` and R-1280's notes | `PLAN.md`, phase 4's list "Beside the steps", the line "The library:", clause "Climb batch 39b's gate judge adds ... judge-gate.1, R-1280 widened to `atMost`" |
| judge-gate.2 | settled fix | plain sense, a compile's output following its source, and F-408's place order | `PLAN.md`, the same list, the line "The code generator:", clause "Climb batch 39b's gate judge adds ... judge-gate.2, R-996's traced site" |
| judge-gate.3 | form | left for the coordinator | `RECORD.md`, "Left for the coordinator" |

## Rows owed

None. The commit fixes no ledger row.

## Tests and stages

No test file changes, so no harness run. No path that the gate's two stages read changes (every path is under `explorations/`, F-111), and the commit changes none of the files that the count stage copies or the distance stage anchors, so neither stage runs. No file of `Specification/` changes, so no specification build.

## The failing line, answered

| gate line | answered by |
|---|---|
| `tests/Array2SliceAtNonzeroBase.fss`, one library, compiled path (gate step 7, a listed program): run exit 1: `java.lang.AbstractMethodError` ... `RangeInternals$LeftRange2D` ... `atMost` | `explorations/compile-ladder/gate/suite-compiled.tsv`: the line leaves the list; step 7, rerun by the script for the README's change, judges the tree without it |

## Points to report

None. No step here cannot be undone, and none acts against a decision on record: the list's edit follows `gate.md:72` and P-103, "The suite's verdict is the check.", the list then claiming no verdict that the tree does not give.
