<!-- The brief of the workers that sort the gap ledger's open rows by the size of their fix, for the batch that clears the small defects, 2026-11-29. `@SECTIONS@` is the worker's share of the ledger's sections and `@OUT@` its file. -->

# The open rows of the gap ledger, sorted by the size of their fix

Load the `fortress-repo` skill with its parts `references/records.md` and `references/revival-changes.md`, and the area part that your rows need. You read and may run small programs under walk; you make no fix, write no ledger row and edit nothing but your own file, which you commit and push by the skill's committing part.

## What this is for

The gap ledger, `explorations/fortress-gap-ledger.md`, holds 569 open rows, and it grows: in November 276 rows were opened and 182 closed. A study of 2026-11-29 found that small defects are left as rows for weeks: the slice of a shifted two-dimensional array reads the wrong elements, and its fix is four characters on one line, known since October (row 808; `explorations/coordinator/postmortem-2026-11-24-record-regrowth/evidence/pilot-review/c-defects.md`). The curator decided (P-180 in `POSITIONS.md`): a defect is fixed as the work goes, not only recorded. On 2026-11-29 he gave the go for a batch that clears the easy defects before the switch-over, the move of the compiled path onto the interpreter's library. A planner builds that batch's rungs from your table. So the table must be right about what is small: a row that you call small becomes a task for a worker who writes the failing test first and then the fix.

## Your share

The ledger's sections @SECTIONS@. List their rows with `python3 explorations/coordinator/tools/ledger.py section "TITLE"` (`ledger.py sections` gives the titles) and take every row that is open: its status is `NEGATIVE-VERIFIED`, `NEGATIVE-BOUNDED` or `CONTESTED`. Read a row with `ledger.py show N`.

## For each open row

Give one line of a table, with these cells:

1. the row's number, and its subject in a few plain words;
2. the paths it shows on: walk, the compiled path, or both;
3. **the class**, one of:
   - `small`: the fix is a few lines in one or two files, and the row or the code shows what it is; no decision is needed;
   - `medium`: one worker's main task for a rung, with the way known;
   - `large`: a design or several rungs, or nobody knows the way;
   - `decision`: it waits for a decision of the curator (a `CONTESTED` row, or two of the designers' sources against each other): name the decision or the review-queue item if the row gives it;
   - `goes`: the switch-over removes it with the compiler's own library (P-37 and P-38 in `POSITIONS.md`: the prelude's own defects are not repaired), or a later planned step removes it: say which;
   - `stale`: the tree no longer shows it. Run the row's reproducer or read the code to say so, and give the evidence;
4. for `small` and `medium`: the fix in one sentence, with the file and the function; whether a test for it exists already as an expected failure (a test named `XXX...`), and its name;
5. for `small`: what you checked in the code. Open the file and confirm that the line or function to change is there as the row says; a row's line numbers are often old, so give today's. If the fix changes a value that a program prints or a test asserts today, say which tests would change;
6. whether the row's own text is wrong or too wide today, in a few words.

Be strict with `small`: when you have not seen the place in the code, or the fix would change behaviour that a decision governs, it is not `small`. Do not open the specification or the papers to judge a design; a row that needs that is `large` or `decision`.

## Your file

`@OUT@`: a header comment in the form of the other notes, the table, then three short lists: the `small` rows grouped by the file that their fix edits; the rows that you found `stale`, with the evidence; the rows whose text is wrong. Your final message: the counts by class, and the `small` rows as a list of numbers with their files. Keep every wait under 240 seconds.
