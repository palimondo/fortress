<!-- The brief of the Opus worker that corrects the record and the gap ledger after the landing of climb batch 36b, 2026-11-29: entries and rows that are false, stale or too wide today. -->

# The record's and the ledger's corrections

Load the `fortress-repo` skill with its parts `references/records.md` and `references/committing.md`, and from the `coordinator` skill `references/record.md`. You write FACTS only with `explorations/coordinator/tools/record.py` and the ledger only with `explorations/coordinator/tools/ledger.py`; you commit FACTS with its history, and push after each commit. You fix no code.

## What this is for

Checks of the last days found entries and rows that say what is no longer true of the tree. Bringing the record in line with the tree needs no decision. Each correction below names its evidence: open it, confirm it on the tree as it is at `main`'s head, and write the smallest change that makes the entry or row true, in its own register. Where the evidence does not hold today, change nothing and say so.

## FACTS

1. **F-405**: its clause that `GenericMethodBoundsDifferWalk.fss`'s object `Both` asserts walk's answers for row 1139's set is false since `a58edf89ba`: that set's test is `tests/XXXGenericMethodBoundsInheritedNoMeetWalk.fss`, which asserts the refusal at load.
2. **F-43**, the overloading check's memo: its settled text and the evidence are `explorations/coordinator/postmortem-2026-11-24-record-regrowth/evidence/pilot-2/f43-settled.md`. With it, F-80's words "keyed on all the inputs" (the same file, section 3, gives the smallest fix), and the two stale comment headers that the file names in `explorations/coordinator/tools/checker-count/run.sh` and `tools/distance/run.sh`.
3. **F-367**: it says that the compiled checker refuses every open form of a generic function passed as a value; at `Any` the checker accepts the reference, and the run dies (row 1012; F-365 says so).
4. **F-114**: its count. The specification's examples folder for the library holds 5 examples, not 3, so the total is 135, not 133 (`e-part2-round2b.md` in `explorations/coordinator/postmortem-2026-11-24-record-regrowth/evidence/pilot-review/` gives the run of the five).

## The ledger

5. **The rows found stale** by the triage of 2026-11-29 (`explorations/compile-ladder/plan-37/triage/slice-1.md` to `slice-6.md`, each file's list of stale rows, and `explorations/coordinator/CLIMB-BATCH-37.md`, section 8): rows 297, 547, 581 and 44. Confirm each by its reproducer or the code, then close it with the form that the ledger's tool gives for a row that the tree no longer shows, with the evidence in its note.
6. **The rows whose text is wrong or too wide**, from the same lists: correct each with `rewrite` where the triage gives the evidence (a line number that moved, a class, a claim that is too wide, a reproducer that asserts the opposite). Among them row 808, whose claim is too wide: only range subscripts of a shifted `Array2` read wrong, a plain subscript reads right (`explorations/coordinator/postmortem-2026-11-24-record-regrowth/evidence/pilot-review/e-part1.md`, the section on the shifted array views, has the run). Leave a row that a rung of climb batch 37 takes (the record's section 1 lists them) unless its text misleads the rung's worker; a row that needs a judgement about a design, leave, and list.
7. **A new row** for the harness ignoring a `.test` key that it does not know (`ProjectFortress/src/com/sun/fortress/unit_tests/FileTests.java`, about lines 142 to 215; found by the review in `e-part2-round1.md` of the same folder), by the row template.
8. **Row 532**: `explorations/coordinator/tools/count-run/count-run.sh`'s limit of 600 seconds, as the triage's slice 1 gives its fix; this one is a tool under `explorations/`, so make the fix and close the row.

Run `python3 explorations/coordinator/tools/record.py check --base <the commit before your edits>` and `python3 explorations/coordinator/tools/ledger.py landing-check <the same commit>` before your last commit. Another worker edits the batch script, PLAN and the record of climb batch 37 on `main` at the same time: leave its files alone.

## Your report

Your final message: each correction in one line, with the entry or row and the commit; what you left and why. Keep every wait under 240 seconds.
