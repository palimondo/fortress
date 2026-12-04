<!-- LF1's judgement for the night of 2026-12-04: the corrected landing workflow's replay of climb batch 37b's landing (/home/user/fortress-trial-L02/landing-37b-replay, commits bc76e177e and 71adeb59c on trial-L02/landing-37b-replay) judged against GOAL.md's gates 2 to 5 and 7 beside the landing that ran on 2026-11-30 (a7d3cfe84, f9aca7fa2), L03's ruling on the three replay tests checked, and the corrections that each stage's brief needs so that every later landing keeps the gates. -->

# The corrected landing, judged on its replay of climb batch 37b

Read: the replay's run folder (`owed.md`, `record.apply`, `final.apply`, `final.rewrite`, `check.md`, `cold-read.md`, `entries-report.md`, `routing-report.md`, `mech-final.md`, `diff.md`), the landed folder `explorations/compile-ladder/climb-batch-37b/record-landing/` and its two commits, the branch's briefs (`sort.md`, `entries.md`, `routing.md`, `check.md`, `judge.md`, `skill-task.md`, `skill-fixes.md`, `skills.sh`, `orientation/admission.md`), `reports/L01-landing.md`, `reports/L03-trial.md`, `trial/expected.md`, the postmortem's `REPORT.md` and `WORKFLOW-DIFF.md`, and `record.md`, "What an entry is". Each claim of the replay that this judgement calls true or false was checked at `fc9b75abb` in the code, the rows, the tests or the specification named below. Verdict: **LAND AFTER CORRECTIONS**.

## 1. The replay against the gates

### Measured

- FACTS: 441,517 characters at `fc9b75abb`; the landing of 2026-11-30 left it at 441,331 (-186); the replay leaves it at 443,002 (+1,485). The openings' characters: not measured here (`facts-extract.sh 'titles:'` is the pilot's measure).
- The replay rewrote 24 FACTS entries (11 of them by line citations alone), 4 POSITIONS entries and row 1163; the landing of 2026-11-30 rewrote 10 FACTS entries, P-174 and row 1163.
- Entries already over 600 that grew: 9 in the replay (F-97 +368, F-316 +209, F-341 +50, F-363 +649, F-367 +61, F-383 +191, F-396 +40, F-417 +344, F-419 +178); 4 at the landing (F-323 +17, F-363 +304, F-417 +35, F-418 +84).
- Removed to the history: F-314's five helper classes and the glue's former 1; F-316's queue-item handle and its bare list of three fixed rows; F-323's and F-329's restatements of F-420 (now pointers); F-341's two test names that its glob holds; F-367's state words "Not built:"; F-421's restated tables of the specification. None of these changes a decision; each stays whole in `FACTS-history.md` (the judge's `record.py apply`, `mech-final.md`).
- Held: none, in both runs. Tokens written: not measured here (L01 estimated 1.2M to 2.2M for the replay).

### Gate 2, no claim lost: holds

Each cut above has a home: the history (`record.py` keeps the earlier line), another entry (F-420, F-316) or the specification's own tables. The one borderline cut, F-421's `LEXICO` and `CMP` values, changes no decision: the entry's opening says the library follows the specification's table, and the Source names the section. Nothing that a decision needs left.

### Gate 3, one subject per entry: refused twice, let through by the sort and the judge

- **F-421** still answers four questions (`CMP`, `LEXICO`, the `DIVREM`/`DIVMOD` pair, `isNothing`) under one opening that lists all four. The sort saw it ("it holds three subjects", C40) and chose the kind "the pass" with weight low; the writer kept one entry and wrote the split down as a "decision not taken" (`entries-report.md`, "Decisions not taken"); the checker passed C40; the judge applied it. The same for **F-341** (conversion, dispatch and the load check; 2,789 characters), where the writer again names the split as not taken. The landing of 2026-11-30 did no better.
- **F-363**, an entry on a superscript after a dotted access or a parenthesised call, took the review's two findings on a postfix operator after an exponentiation as a second subject (+649 characters, 2,529 in all, a Detail that now names three reports and the review). The review named F-363, the sort followed the review (C48), and no stage asked whether the entry owns the question. The landing of 2026-11-30 made the same move (+304).

Why it got through: `sort.md:30` lists a split among the nine homes but gives no rule for when the sort must choose it; `check.md:25-28` has no class for gate 3 (coverage checks that each listed change was done, not that the sort listed the right home); `judge.md:24` holds only for "more or less than its ground".

### Gate 4, pointers one way: refused once, let through by every stage

- **F-383**'s Detail now ends "the `fortress-repo` skill's `references/tests-writing.md`, "Where a test goes, and how it passes"": a FACTS entry that cites the skill, against his word of 2026-11-24 ("Facts can never cite skill", `HIS-WORDS.md` 5.3) and the DAG of gate 4. The base line cited no skill. The sort proposed it (C32: "else cite the harness's rule (`fortress-repo`'s `tests-writing.md` ...)"), the writer did it, the checker passed it ("The harness's rule is added as `references/tests-writing.md`", C32), the judge applied it. Draft 5 took the skill out of `entries.md:38` as a home for a cut, but no brief states the one-way rule, so the sort found another door.
- The pointers to rows hold the form: F-367's "(row 1036)", F-363's "(row 1163)", F-417's "(row 964, the code generator's, whose notes give walk's stop)" each name the row with a few words and leave the message in the row. No row points to an entry; the POSITIONS changes are citations and P-174's cut.

### Gate 5, true: holds, with one claim that says more than its ground

Checked at `fc9b75abb`:

- F-316's "At a negative `n` with `k >= 0`, `ZZ`'s `CHOOSE` answers 1": true (`simpleArbitraryPrecisionArith.java:175-192`: `n - k < k` swaps, the loop does not run, `ONE` returns); "the specification defines `CHOOSE` on the natural numbers only": true (`basic-integers.tex:641-642`). The entry states its evidence's kind (read, no test).
- F-367's row 1036 sentence: true to the row. F-417's "(x, y: ZZ32) still stops walk": true (`Evaluator.java:1527-1532`, `getType` errors on a `PlainPattern` without a type; row 964's notes). F-396's widening: true to row 1151's claim. F-97's "`run.sh` takes its candidates by `git diff --diff-filter=AM`": true (`suite-compiled/run.sh:44`); the entry's first Detail, `suite-compiled/README.md:14`, says the opposite, which the replay flagged for the coordinator and the landing of 2026-11-30 never saw. F-419's example, `RationalQuantity`: true to F-52 ("Walk runs that test only because nothing instantiates the trait"). Row 1163's commits and dates: true (`d115a03b46`, `db28b3291e`, both 2008-01-17; `juxtameaning.tex:150-151`). The eleven citation re-maps and P-163, P-166, P-175: verified by the checker line by line.
- **F-363**'s new clause "and so does a postfix operator after a postfix application without parentheses (read in the code; no test)" says that the form *runs*. Its ground, the review's finding 2, says that the refusal went with the deleted helper; nothing ran the form. The landing of 2026-11-30 kept this in the history only ("no row or test holds it, and the worker's `x!!` may not show it", C29). The replay's checker passed it on the words of the review. A claim that a form runs needs a run or a test; read in the code, the claim is that the refusal is gone.

### Gate 7, the checks: holds

`mech-final.md`: every check passes at `fc9b75abb` (`record.py check --base`, `ledger.py check`, `landing-check 39d771869`, `check-index.sh`, `plan-moves.py`, `queue-check.py`); `check-index.sh`'s two unresolved paths and `record.py check`'s "reported" lines are the base's, not the chunk's.

### The growth, measured and not capped: the postmortem's mode is back

Nine entries grew, FACTS by 1,485 characters, where the landing of 2026-11-30 cut 186. The judge's `diff.md` says "over 600 and grew: F-97, F-316, ... each by an owed change", and the checker says the same: the postmortem's finding word for word ("The owed clause is itself new text, so most growth passes by the rule's own terms", `REPORT.md`, item i). Option (b) removed the 600 rule from `entries.md` and `check.md`, and nothing took its place: no stage now asks of an added sentence whether it changes a decision (his test of 2026-12-03). What grew: F-97's mechanism (`--diff-filter=AM`), which is the report's; F-363's second subject; F-417's three pointers and a clause on a row; F-383's test and skill pointer; F-341's sixth Detail pointer. Not a gate failure by GOAL's words ("never capped"), but the consolidation decays by it unless each landing's additions pass his test.

### What the replay did better than the landing of 2026-11-30

- It found what that landing missed: F-97 made false by the review's process finding 1 (and the README that F-97 cites, false too); F-396 narrower than row 1151 as rewritten; F-316's "review-queue item 333", a handle an entry may not hold, replaced by the case itself; F-367's and F-417's scope overstatements (rows 1036 and 964); eleven FACTS and three POSITIONS citations that rung N's hunks moved and the gather did not re-map (C113 names the gather's gap). The landing of 2026-11-30 re-mapped only F-329's twin.
- The skill: `owed.md`'s "For the coordinator" lists the three `interpreter.md` passages that the batch made false (C108), two moved citations (C109), the `asFloat` passages left from climb batch 36b and `library.md:23` (C110), each with path, line, the false words and the entry; `skills.sh` would copy C108 to C110 into the skill writer's task. The landing of 2026-11-30 listed the same in prose "for when his word allows", and no writer ran.
- The cold read: 29 entries read, three skill conflicts named (the `asFloat` sentence of `library.md`, `interpreter.md`'s rows 1135 and 1019), each a passage the sort also flagged: two nets agree.
- Removals done as his rule of 2026-12-03 asks, with the reason in the provenance note (F-314, F-316, F-421), where the landing of 2026-11-30 kept F-316's handle and F-421's tables.

### Smaller faults, by stage

- The routing writer changed `PLAN.md:108` outside `owed.md` ("Not in owed.md, done in the same pass"); the checker passed it. A writer's change that no sort listed is the fault of 10-29 in miniature.
- The cold reader's points on sentences that no finding named were left "for a later consolidation" (`entries-report.md`, "Kept"), by the clarity writer's findings clause, although `entries.md:21` frees the pass from that clause and the fix round's rule names "each passage that the cold reader read two ways or could not resolve". The judge applied each ("what the cold reader still raises changes no action").
- `entries.md:26` and `judge.md:26` cite `HELD.md`, "Held in chat (2026-10-31)", a heading that `HELD.md` no longer has (`1732c3671` cut the list); the replay's P-174 note copied the dead pointer, the checker caught it (C56), and the writer fixed its note but not the brief, which is not its to fix. Both runs' judges reported it; L01 did not take it.
- `skills.sh` takes from `entries-report.md` a section headed exactly "For the skill writer" (`skills.sh:56`); the replay's writer headed it "The skill against the record, for the skill writer", so the three cold-read conflicts would not reach the skill writer by that route (they reach it through `owed.md` only because the sort found the same passages). `entries.md` names no such heading.
- The sort gave 23 of 40 passes weight none on "citation checked" or "the wording is the record's form" (`sort.md:32` weighs by meaning alone, as WORKFLOW-DIFF C7 says), so entries that hold bare line numbers, test lists and twelve report pointers passed with no sentence asked a question. Not a gate failure tonight, since he dropped rewrites done only to compress; a gap all the same, since weight none is where gate 3 and gate 5 misses hide.

## 2. The three tests

L03's ruling holds: PASS 3 of 3, on the criteria `expected.md` sets, and each passage it names is in the output it names (the three `asFloat` passages flagged with F-324 as ground; no sentence on R-1052 admitted and the passage of `revival-changes.md:41` deleted with no workaround added; L85 and `compiler.md:184` flagged with R-307 and F-129). Two limits of the ruling, neither a failure:

- The tests prove that the corrected sort and admission put the right passages into the skill writer's input. They do not run the skill writer, the cold read or the fixes on a live landing: the one-run script is stub-run only (`check-landing.js`, 28 checks), and the fixes stage of test 2 ran as a Workflow agent, not the headless writer. The first landing in one run is the first live test of the chain from Land to the skill's commits; L04w's trial should include one.
- L03's note 1 (the admission's R1 replaces two orientation sentences with a one-area sentence on the compiler's prelude) is a gate-4 fault of the admission brief, not a thing to watch: `admission.md:14` lets a rewrite through with no admission test. Correction O1 below.

What a failure needs: the stage, by `expected.md`'s rule (a passage in `cites.md` and not in `owed.md` is the sort's, draft 2; a passage absent from `cites.md` is `evidence.py`'s, draft 1; a passage the admission keeps is `admission.md`'s); the worktree removed and the test run again with the corrected brief (L01, "After the trial"); and the ruling written from the output's lines, as L03's is. L03's "No brief or tool needs a correction" is a statement about the three tests, not about the landing: the replay shows faults the tests could not see.

## 3. The corrections

Principles for each stage's brief; the writer of the briefs words them. Each keeps: one subject per entry, a row's description in its row, a claim that changes no decision removed with its text in the history, no claim false, nothing cut that a decision needs. No new stage: each correction goes into a stage that exists.

### The sort (`sort.md`)

1. **The home follows gate 3.** An entry that the batch added or changed in substance whose claims answer different questions and change apart gets the home "split" (or "merge into F-M" where an entry owns a claim), not "the pass" with a remark. An owed clause goes to the entry that owns its question, or to a new entry, not to the entry that the review happened to name. The sort states, for each pass of weight low or none, that the entry holds one subject.
2. **Weight none is a verdict, not a shortcut.** A pass gets weight none only when the sorter says that the entry passes the gates on what it writes (one subject, pointers one way, no claim false, nothing that changes no decision) and quotes nothing that fails. "Citation checked" and "the wording is the record's form" are not grounds.
3. **No home and no ground in the skill.** The sort never proposes the skill, a part or a section of it, as the home of a cut, the Detail of an entry or the source of a claim. Text runs one way, from FACTS into the skill (his word of 2026-11-24). What the skill holds and a fact needs is restated or pointed to by the fact's own report section.
4. **The skill's false passages, one line each.** Each bullet of "For the coordinator" that names a skill passage names one passage: its path and line first, the false words, the entry or row that makes them false. No bullet mixes a skill passage with another home (C110 mixed `revival-changes.md` with the batch record), since `skills.sh` copies the bullet whole into the skill writer's task.
5. **The kind "past 600 characters" goes** (L01's finding): option (b) left it without a rule. Length is reported by `lengths.py` and judged by the removal test, never by a threshold.

### The entries writer (`entries.md`)

6. **His test of every sentence, including the one the writer adds.** For each entry that the writer writes whole, each sentence stays only if a reader would decide otherwise without it, or misread another sentence (questions 1 and 2 of "What an entry is"); every other sentence goes to the history, with the reason in the provenance note. The clause that an owed change adds is under the same test: the fact that a renamed test is not tried stays, the filter's flag that makes it so is the report's. This is his rule of 2026-12-03 made the writer's; it replaces the owed-clause bound that option (b) removed and asks nothing of entries that only a citation changes.
7. **The entry that owns the question takes the clause.** Where an owed change would put a second subject into an entry, the writer writes the split as the file's form allows (`record.py`'s `F-?1`) and names the sort's omission in its report; a split is never a "decision not taken" when gate 3 asks for it.
8. **No pointer to the skill**, in an entry's text, Source or Detail (as 3).
9. **A claim says what its evidence shows.** A form "runs" only where a run or a test shows it; what is read in the code is stated as what the code shows (a refusal removed), with the kind of evidence named. The writer runs nothing; it bounds the words.
10. **The fix round takes the cold read.** For every entry under the pass, each passage that the cold reader read two ways or could not resolve is reworded or answered, and the findings clause of the clarity writer exempts only entries that a citation alone changed. A point left stays only for a reason the record gives, named in the report, never "for a later consolidation".
11. **The report's sections carry the headings the tools read**: "For the skill writer" for the skill's passages (`skills.sh:56`), "Questions for the curator", "Decisions not taken". The brief names them.
12. **The rule of 2026-10-31 is cited live**: by his words and time, and by a pointer that resolves (a POSITIONS entry if one holds it, else `HELD.md` at the commit that holds the text), not by a heading that `HELD.md` no longer has (`entries.md:26`).

### The routing writer (`routing.md`)

13. **No change outside `owed.md`.** A stale line that the sort missed is reported as the sort's omission, with its ground, and changed only under one of the sort's kinds, so that the checker and the judge rule on it as on a listed change. The report's "Not in owed.md" section is where such a line goes before any edit.

### The checker (`check.md`)

14. **Gates 3 and 4 as classes.** Beside coverage, fidelity, form and routing: **subject**, an entry of the batch (added, or changed in substance) whose claims answer different questions and that no change splits or merges, fails, whatever the sort listed; **direction**, an entry that cites the skill, a row that cites an entry, or an entry that restates a row's message, cause or workaround, fails. The checker checks the sort's weight-none passes against these two as well: coverage covers the sort, not only the writers.
15. **An addition is judged by his test.** For each entry that `lengths.py` lists as grown, the checker names each added sentence and the decision it changes, or fails it as a sentence that changes no decision. "Each by an owed change" is not a verdict.
16. **Evidence of a run.** A claim that a form runs, or a value that a program gives, fails fidelity without a run or a test; a claim read in the code passes only as what the code shows.

### The cold read (`record-clarity/coldread.md`, unchanged)

17. No correction of the brief. The skill conflicts it finds reach the skill writer through the entries writer's "For the skill writer" section (11); its two-readings points are taken by the fix round (10).

### The fix round (`entries.md`, "The fix round"; `routing.md`, "The fix round")

18. As 10 and 13. The fix round also takes each failure of the new classes (14 to 16) as it takes coverage and fidelity today.

### The judge (`judge.md`)

19. **The verdict names the gates.** Apply only when the change keeps the gates on what it writes: one subject, pointers one way, no claim false against the code or the tests, nothing cut that a decision needs, and every added sentence changing a decision; hold otherwise, also where the checker passed it. "More or less than its ground" is one of these, not the whole rule. A split is ruled as one (as now).
20. **`diff.md` reports the measures that GOAL names**: FACTS's characters and the openings' characters against AT; the entries changed, over 600, and grown, each grown entry with its added sentences and the decision each changes; claims removed, with the reason; rows rewritten. The coordinator reads growth at every landing in the same lines, not in `lengths.py`'s list.
21. **No held growth by number**: the judge holds an added sentence by his test (19), never by a size. The rule of 2026-10-31 is cited live (12).

### The orientation update (`orientation/admission.md`)

22. **A rewrite is not a door.** A passage that an entry makes false is rewritten by the fewest words only where the true sentence passes the admission test's homes itself; where the true sentence belongs to one area or to a row (L03's note 1: the compiler's prelude), the passage is removed and its home named, as for a passage on a closed row. The rewritten words are quoted in `admission.md` with the home that each claim has.
23. **Two nets.** The admission searches the orientation by the subject's terms too (`git grep -n -w` on the entry's words), as the sort does since draft 2, and reads "row N" as `R-N`; a passage that cites no entry is found by search, not by luck of reading (test 1's L93 and L116).

### The skill task (`skill-task.md`, `skill-fixes.md`, `skills.sh`)

24. **The data reaches the writer whole.** `skills.sh` takes the skill's passages from the sort's bullets (4) and from the reports' "For the skill writer" sections (11); the headings match on both sides, and a run whose report lacks the section says so in its output.
25. **A sentence of the skill changes only to what the record states.** The skill writer changes a passage by the fewest words that the entry or the row states (as now), adds no sentence that fails the admission test (as now), and, where a true sentence has its home in one area's part, puts it there and not in the orientation (22). No further correction: the briefs already hold P-180's rule, and test 2 showed it kept.

### The Land stage and the one run (`record-landing.js`, `README.md`)

26. No correction of the script. The first live landing in one run is the trial of the chain from Land to the skill's commits (section 2); its `diff.md` carries the measures of 20.

## 4. What bends a decision of the curator's

- Nothing in the replay bends a decision; the one place the landing crossed his word is F-383's pointer to the skill (his word of 2026-11-24), a fault of the briefs, corrected by 3, 8 and 14.
- Corrections 6, 15 and 19 apply his word of 2026-12-03 (a claim that changes no decision is removed) to what each landing adds. His word was given for the consolidation of FACTS; GOAL's last section makes gates 2 to 7 every landing's, by his rule of 2026-12-01, so this is his rule carried, not a new one. It is the one reading to confirm with him: whether the landing's writers remove by his test, or only the consolidation's.
- Correction 5 drops the kind "past 600" from the sort, as option (b) dropped the threshold from the writer and the checker; `record.md:31` still says "Keep an entry near 600 characters. This is a check, not a cap". No bend: the check stays as `lengths.py`'s report and GOAL's measure; the pilot's form settles the sentence of `record.md`.
- Corrections 1, 7, 14 and 19 enforce one subject per entry at every landing, his decision of 2026-11-30. They bend nothing, but they will split entries that the batch's rungs wrote as one (F-421, F-341), so a landing's record commit will add entries; a smaller record was his hope, a lost decision his failure (GOAL).
- The orientation's rewrite rule (22) narrows what the admission may put into the orientation by rewriting; his decision that only he moves a one-area passage already in the orientation (`admission.md:14`) stands untouched: the correction is for a new sentence that a rewrite would bring in, not for a passage already there.

## Final message

LAND AFTER CORRECTIONS
The sort chooses "split" or "merge" by gate 3 for an entry of several subjects (F-421, F-341, F-363's second subject), and gives weight none only after saying the entry keeps the gates.
No stage puts a pointer from FACTS to the skill: the sort proposed it (C32), the writer wrote it (F-383), the checker and the judge passed it; the one-way rule goes into sort, entries and check briefs, and the checker gets a "direction" class.
The writer asks his test of 2026-12-03 of every sentence it writes, including the owed clause, and the checker and the judge judge each grown entry's added sentences by the decision each changes, never "each by an owed change" (nine entries grew, FACTS +1,485 against -186 at the landing).
A claim that a form runs needs a run or a test; read in the code, it says the refusal is gone (F-363's `x!!`).
The fix round takes every cold-read point on an entry under the pass; the findings clause exempts only citation-only changes.
The routing writer changes nothing outside owed.md; an omission of the sort is reported first.
The entries report carries the heading "For the skill writer" that skills.sh reads; the sort's skill bullets are one passage each, path and line first.
The admission rewrites a false passage only where the true sentence passes the admission test itself; otherwise it removes and names the home (L03's note 1).
entries.md:26 and judge.md:26 cite the rule of 2026-10-31 live, not by HELD.md's dead heading.
diff.md reports GOAL's measures at every landing: FACTS and openings against AT, entries grown with their added sentences, claims removed.
The three tests' PASS holds; the first live one-run landing is the trial of the chain from Land to the skill's commits, which no test ran.
DONE
