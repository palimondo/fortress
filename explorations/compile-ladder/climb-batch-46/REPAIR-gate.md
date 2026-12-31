<!-- The repair on climb batch 46's merged tree that the gate's judge ruled, of the record and the class check's list alone: the dotted form of R-1689, compiled, a call that opens a value to a type and dies with NoClassDefFoundError: CONST, has its program, its row and its line in link-check/known.tsv; and the class check's three parts, run again, find nothing new. -->

# Climb batch 46: the repair for the gate

The ruling is `JUDGE-gate.md`. Its five instructions are carried out as they stand. No code, library source or test changed.

## What changed

- **The program that dies** (instruction 1): `record/programs/OpenedTypeMethodCall.fss`, in the ruling's text. It was not run again. It differs from the file that the judge ran in its first comment alone, which now says what the runs gave.
- **The row** (instruction 2): `ledger.py rewrite 1689`, with the ruling's notes cell and every other cell as it was, 1,192 characters. The earlier line is in the ledger's history.
- **The class check's list** (instruction 3): one line at the end of `explorations/coordinator/tools/link-check/known.tsv`, `R-1689` and `^NO CLASS: CONST\nCONST, in ofMethod of OpenTypeCallsCompiled$`.
- **Two sentences** (instruction 5): the look at R-1689 in `PLAN.md`, and the class check's paragraph in `RECORD.md`, "The review of the merged change".

## The class check, once more

`explorations/coordinator/tools/class-check.py tmp/gate-batch-46` with `suites`, then `models`, then `step7`, on the folders that the gate kept. No track's caches of `testFast` stand any longer, so `suites` read its own copies of them, as its header says.

    CHECKED	fast-compiler	8,762 classes	new 0	known R-1689 2, R-1698 6, an-XXX-test 9, covered 1
    class check of the suites: 6 folders, 0 not checked, 0 new, in 16 s
    class check of the models: 3 folders, 0 not checked, 0 new, in 26 s
    class check of step 7: 2 folders, 0 not checked, 0 new, in 7 s

Each of the three ended with exit 0, no line says `NOT MET`, and every folder has as many classes as the gate counted. I compared the eleven tables of cases with those of the gate's run: ten are the same byte for byte, and in `fast-compiler.tsv` the two cases of `ofMethod` went from `new` to `R-1689`. So the line takes this finding and no other.

`python3 -B explorations/coordinator/tools/test_class_check.py` says `problems: 0`, with `each line of known.tsv has an open row of the gap ledger` among its lines.

## What of the gate runs again

Nothing. The commit touches `explorations/` alone, and there, of what the gate reads, only `link-check/known.tsv`, which the class check alone reads (`link-check.sh:51`, `class-check.py:38`). The runs above are that check, whole.

## For FACTS

None: the row holds what the finding is.
