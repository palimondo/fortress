<!-- Fable's second reading of the plan for the study of the ledger's gaps, 28 December 2026, word for word. It read the first version of the plan (`872060a0fc`), after `records.md`, how a defect is recorded, the curator's decisions P-180, P-198 and P-209, and how the ledger came about. What was taken of it: `what-was-taken.md`. The judges of the study leave both closed. -->

# Fable's second reading, word for word

**What I take the ledger and the question to be.** A gap is a place where the tree fails Fortress as the specification, the papers and the curator's later decisions (P-209) describe it. A row is a bug report with a reproducer, open only until its fix lands (P-180); the open rows are the inventory for planning. He asks which rows the team left and which we made, whether the growth comes from poor code or poor checks, and whether the paid-for evidence can be gathered by script. He would act by changing how rungs are checked, or by accepting that growth is discovery and directing effort to closing.

**Verdict: run the 40-row trial after mending the judges' brief; run the rest only after the trial, with the script changes below.** The frame is right: running each row on the sealed tree answers "was it there before us" where blame cannot (8 of 65 wrong), the thresholds are fixed beforehand, and the trial gate is the right check. Including the 903 FIXED rows looks odd but is right: his question is about rows opened, and 42 of the 57 regression suspects are FIXED. Excluding design-limit rows and R-1 to R-309 is right (R-311 is filed the day after `sealed-tree`). Section 3 answers his second question fully: 74 % of rows have all four pieces on file, and `packet.py` works as described.

**Points that would change the answer**

1. **The letters mix authorship with reachability, and the bias runs toward "ours".** Three cases I met by packet and reading:
   - R-1288 (`Set.fss:106`, `Map.fss:189`, the team's lines, an overload pair the specification forbids): the team's tree never compiled the library, so by the table it is N ("the thing did not exist") or H by the lines rule. The pilot left 8 of 24 rows in this fork.
   - R-1083: the team's walk ran the program (exit 0, assertion held) because it checked no arrow types; the row cites F-128, that the team's walk never made the arrow coercion either. The table says B, "we broke it"; the gap is the team's, uncovered by a check of ours.
   - A specified feature the team never built, which a rung builds in part and files the rest: by the table N, though the tree departed from the specification before us.
   With thresholds at one third and 15 %, ten points of such drift flips the verdict. Mend, one paragraph in `origin.md`: H or N by whose lines hold the fault, never by whether the team's tree could reach the case; B only where the team's code was right by the specification by the same mechanism, else H with a flag `uncovered`; a specified feature the team lacked is the team's, however much we built; T also covers the same gap under another message or stage (R-1486: dies at class load there, refused at compile here).

2. **Half the open rows have no runnable test** (275 of 554 in the population; 30 % overall). Their verdicts rest on reading and blame, yet the script pools them with run-settled rows into one share. Mend: cut the numbers by the script's sort (runnable / no-run) and by status (open / FIXED), both already in hand; he asks about what is left to fix.

3. **X hides faults of ours.** A wrong test of ours is X in `origin.md` but a fault in `rungs.md`, so the two counts disagree by construction. Split X into X-ours and X-other; the revival's share is N, B and X-ours.

**Smaller points**

4. `quoted` (261 rows, "most likely the team's") matches backticked names: 44 of 261 by backticks, 25 by bare exception names; R-1486's "fortress compile" matched the package name `fortress.compiler`. Match only quoted messages of three or more words.

5. For the 36 walk `XXX` tests with a `load_` key, `run_on_old.py` is inverted: such a key names the refusal walk misses, so a team's walk that refused would sort `same` when it was right. All 36 sort `fails` today, which hides that they are strong T evidence. Two lines.

6. Explanations 5 and 7 rest on the judges' `cause` field, which the script never tallies, and which a judge of 20 rows cannot fill across 1,457. Script it from `siblings:` notes, fix commits closing several rows, and the 50 splits. Explanation 5 is bookkeeping, not a cause of gaps: the report must say "rows, not gaps".

7. Reader 3 is asked for finders' "number of runs", which nothing gathers; its answer will be empty. Count skeptic, probe and review launches per batch from the batch records first, or drop it. Readers 1 and 2 read the same faults table; one would do.

8. `open_because: small` and `unscheduled` have no footing in P-180. Report them as departures from P-180, not reasons. Rows judged `done` should go to the next batch for `ledger.py close`; no step does this.

9. The cause he named on 24 November, "not fixing as we go", is measured only indirectly. Add from flow: rows opened by probes, reviews and "other" (399 of 1,133) still open three landings later.

10. Age by row number misdates splits: R-1209 carries `climb batch 7` and a December number. Use the finder's batch where it parses.

11. `flow.py` counts `fixed` over all classes but `opened` over defect classes only (28 FIXED rows are non-defect); negligible.

**Steps that change no decision:** `reach`, `weight`, the by-age quarters. All cheap; keep them.

**What he asks that it will not answer.** How many gaps nobody has found yet, which decides whether the ledger can shrink; the plan says so. The trigger is weaker than he thinks: the last five landings opened 188 and fixed 180. Say that first.

**Cost.** 8M at 4 % of an otherwise unused week is fair; the trial at 0.6M is the real risk control, provided the agreement test runs on the mended letters.

No file changed; nothing committed; no suite run.
