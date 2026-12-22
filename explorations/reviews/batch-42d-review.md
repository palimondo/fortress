<!-- The combined post-batch review of climb batch 42d, run 4 and the last run of `coordinator/CLIMB-BATCH-42.md`, eleven rungs (V, the team's ComparisonTest1 on both paths; I2, the 8- and 16-bit types into RR64 and the prelude's integer and float carries; N, the integer types' ranges in one table; Z4, sizes, their fourth rung; K3, one template rule; C6, a compiled generic call that reaches a more specific plain declaration; D4, operator parameters; W4, the library's `Map` and two dotted methods of different lengths; G3, names in one body; A3, aliases and exports; J, R-1069's test), all landed, the gate green at its one run, by a review worker reading only: what landed otherwise than its brief asked, each decision in one line, the rows, the count's table, the gate and microGPT, the decision sites, the practice, the cost in three spans, the corrections owed in the record, two repairs on PLAN that need other words, the skill sentences made false, the routing check, and the list for the next planning, each item with its readiness. -->
<!-- Base `e95e207f4e`, base build `/home/user/fortress-base42d`; run `wf_89ba8236-a2d`, its folder made at 22:33:46.678 UTC on 2026-12-20. Landed on `main` as V `802b5fccb0`, N `f3babe81a6`, Z4 `4376d876e5`, C6 `5de6ed842d`, K3 `c3ba57df3a`, G3 `b335c9cf22`, D4 `54a7b190cb`, W4 `124078e484`, I2 `c870dfca0c`, A3 `d71d781371`, J `7263291eb8`, the closes `abd7cccaf9`, the gather's record `f4ed6c702d`, the review's corrections `485bbf421d`, the commit stage's `386ad87512` (19:03:00 UTC on 2026-12-22), pushed with no hold. Read against `386ad87512`; the skill and POSITIONS against `93323e73e0`. Sources: the batch record's sections 1 to 4 for run 4; `compile-ladder/climb-batch-42d/RECORD.md` and `gate/`; the run's whole result; the eleven rungs' SKEPTIC.md and I2's JUDGE.md, and the REPORT.md sections named; the transcripts of the run's folder through scripts; the check-in file. Measures: `batch-measures.py`, `spend.py`, and run 3's review's scripts adapted, in the scratchpad's `batch42d/rev/`. Tokens are writes only (input plus cache creation, one count for each message id). Kinds: (o) observed, a command's output or a transcript; (c) read in the code or a text of the tree; (h) read in the record; (i) inferred. This review ran no build, suite, stage, JVM or Fortress program. -->

# Climb batch 42d, run 4: eleven of eleven rungs landed, the gate green at its one run

## The verdict

- **Sound.** 4,551 tests, none failing; 72 of 72 atomic runs; step 7 476 of 476; the checker count 0 and the distance 0, both tables unchanged (o). No change departs from a decision of the curator's on record (h, c).
- **24 rows closed, 32 opened.** Open rows went from 665 at the base to 700, 27 of the 35 filed beside the run by the coordinator's reviews (o).
- **Six rungs landed in another form than their brief's words,** each by a source that outranks the words (section 1).
- **Two repairs that the run put on PLAN need other words** before a brief takes them: R-1629's would refuse valid programs, and R-1444's rests on a rule that has since changed (Part 1, findings 1 and 2).
- **The one question that the run filed for the curator is not his:** the team answered it in 2012, in a folder that no one searched (finding 3).
- **The operations that I2 carried have no gated compiled test,** though they run compiled. The repair is known and small (finding 4).
- **Cost: 35.26M written, against 13.0M estimated.** 20.1M of it is context written again after its cache had expired; without it, 15.2M, inside the reserve (o).

## What came up in this run

### 1. What landed, against what each brief asked

- **V** (R-1600, R-1559, R-1561). As asked. Otherwise: the string methods' cases stand in `tests/StringPieces.fss`, not in `StringTests.fss`, which no library compiles (`248b2dd2c2`); the four isolate directionalities are the revival's own. `ComparisonTest1` is gated compiled only; its walk run is a command in V's report (h).
- **I2** (R-1565). **Otherwise:** `floorAverage` and `ceilingAverage` are declared on each of the nine integer types beside `Integral`'s bodies, where the brief asked one body in `Integral`. That form refuses `floorAverage(z, w)` for a `ZZ32` and a `ZZ64`; contested, and upheld by the judge on P-47 and P-74 (h, `JUDGE.md`).
- **N** (no row, as planned). As asked: one table, `Naming.integerRange`. Two more copies of the bounds found and left, `FIntLiteral.make` and `TypeWellFormedChecker` (h).
- **Z4** (R-1584, R-1585, R-1586, R-1595). **Otherwise, R-1585 the other way round:** the brief asked that a written constructor call with an open size condition be refused, as the inferred one was. The rung accepts both and leaves the condition to the instance, by `Specification/basic/trait-parameters.tex:420` and `:436` and item 682's landed default. The brief's way would refuse a gated program that walk runs (h, `REPORT.md`, section 4).
- **K3** (no row, as planned). Steps 1 to 3 and 5 as asked, no class changed, twice over 339 jars. Step 4 stopped, as its brief allows: the two casts after a cell's read differ at an arrow type (R-1637) (h).
- **C6** (R-1492, R-1306). Both steps landed, way A' whole. **Otherwise:** a plain declaration is compared with the generic's declared domain, not with the call's instance (`70ff1543d0`), and a dot in a set's name becomes a character that no name holds, not a low line (`0f4f7d1ce9`), which gave two sets one name (h).
- **D4** (R-1596 to R-1599). As asked. Edits past its files: `TopLevelEnv.java`, `nodes_util/TypeInstances.java`, `FTraitOrObjectOrGeneric.java` (h).
- **W4** (R-1578, R-1577, R-1567, and R-1646, judge-gate.3's defect, shown by a program first). **Two things otherwise.** `fortress typecheck` does not accept `Library/Map.fss`, which step 2 asked: the refused pair had hidden the component's 14 other errors (R-1649). And walk refuses a valid set that it ran before, where only a varargs method declares the meet of two lengths (R-1514, W4.reserved.1) (h).
- **G3** (R-1516, R-1589). As asked. The one predicate also gives an object's field written `x: T := e` a setter in the checker, as walk always did (h).
- **A3** (R-1590, R-1591, R-1593). **R-1592 is not closed:** a method's size parameter named as a size variable of its trait's `where` clause is still accepted. The gather found it by a run and narrowed the row (h).
- **J** (R-1069). As asked: three tasks forked and the fourth run in place, as generated code does; the forced schedule times out on the base 7 of 7 and passes repaired 7 of 7 (h).

**The skeptics** made 51 fix commits, 18 of them for defects of the change, in nine of the eleven rungs (all but N and J): Z4 3, C6 3, D4 4, I2 2, A3 2, V, K3, W4 and G3 1 each; none was reverted, one was contested (o, the results' `fixes`). In C6, D4, Z4, W4, G3 and A3 the worker's head broke or accepted wrongly a program that the base handled right (h, their `SKEPTIC.md`). Each was found by a program one shape away from the brief's.

### 2. The decisions that landed, one line each

All are settled by the source named; none reverses a decision of the curator's.

1. The debug form writes `an` before a type name with a capital vowel, on both paths (P-91; item 708).
2. The 57 character constants, `backto`, `before`, `lastIndexOf`, and `indexOf` as the first index, are in the one library (items 668, 669).
3. `ZZ8`, `ZZ16`, `NN8` and `NN16` convert into `RR64` implicitly, none into `RR32` (P-74 as read anew).
4. `<<<`, the averages, the sixteen bounds and the floats' ordered pairs are in the one library at every width (items 663 to 666).
5. The four small types give a `Vector`, a `Matrix` and a norm (P-165, P-196).
6. An integer type's range is one table (P-204).
7. An object's size condition holds inside its coercions; a constructor call's open condition is the instance's; a reference decides its conditions where it is made (`trait-parameters.tex`, "Where Clauses").
8. One template rule for closures, local functions and tasks; one answer to whether a transaction runs (P-204).
9. A compiled call at a generic declaration reaches every more specific plain declaration, as walk does (P-181, P-46).
10. An `opr`-parameter method is judged at each instance's operator, and at every operator of the unit only where no instance fixes one (item 698).
11. `Map`, `IntMap` and `PrefixMap` have one `member`; a default is `member(k).getDefault(v)` (the Subtype Rule).
12. Two dotted methods of different lengths are read by the Subtype Rule and the Meet Rule on both paths (`advanced/overloading.tex`).
13. A dotted and a functional method of one name are refused in one body too (the specification's letter).
14. Which fields declare a getter or a setter is one predicate; an explicit one wins (`basic/traits.tex`; R-1638 for the text).
15. An exported alias is compared by its scanned text, an exported header with its `where` clause, and a type's name is taken once in its reach (`source-code.tex`; `declarations.tex:427-431`).

**The team's lines.** 295 lines of the team's went (o, `teamlines2.py`): 198 in C6's and K3's consolidations of the code generator, where the byte oracle shows no class changed; 34 in W4's removal of the second `member`; 34 in G3, 33 of them readings of a field's accessors; the other 29 in small pieces. Several carry the team's own marks of a stopgap, as "TODO refactor against else-arm and against forFunctionalRef". One is a design of the team's: the second `member` (2008), which the type group's later rules refuse.

**The team's test and demo lines rewritten** (h, the review's `respelled`):
- `one_library_tests/ComparisonTest1.fss:33-36`: `"Unordered"`, `"LessThan"`, `"EqualTo"`, `"GreaterThan"` to `"a Unordered: Unordered"`, `"a LessThan: LessThan"`, `"an EqualTo: EqualTo"`, `"a GreaterThan: GreaterThan"`.
- `tests/MapTest.fss:63`: `db.member("Empty",77)` to `db.member("Empty").getDefault(77)`, the value 77 kept; `tests/WordCountSmall.fss:25`, the same in a comment; 19 demos likewise.
- `compiler_tests/XXX9c.test`: 'has 36 errors.' to 38, the two at `Compiled9.c.fss:77:8-19`.

### 3. Rows, FACTS and the count's table

- **Open rows** (`ledger.py heads`) (o): 665 at `e95e207f4e`; 692 at the gather's start, 27 filed by the debt, cache, variance and numeral reviews (R-1602 to R-1628); 700 at the landing (645, 31 and 24). `FIXED` 766 to 790. The run opened R-1629 to R-1660 and closed 24, R-1646 among both: 8 more open rows of its own.
- Against the record's 24 to close: R-1592 stayed, R-1646 came beside.
- **FACTS** (o): 824,909 characters and 474 entries at the gather's start, 856,700 and 488 at the landing. Fourteen new entries (F-600 to F-613) for 24 closed rows.
- **The count's table and the distance's: no row is new or risen.** `diff` with run 3's count table prints nothing; the distance differs only in `#seconds`, 362 (`FortressLibrary` 210) against 400 (218), and `#machine` (o). So nothing needs tying to a rung's edit.
- `ledger.py landing-check e95e207f4e`: 'no finding' (o).

### 4. The gate and microGPT

- **The gate** ran once, 17:08 to 18:53 UTC, on `f4ed6c702d`: `testFast` 3,299 tests in 28 min 1 s, `testSystem` 1,122 in 8 min 13 s, `testSpecData` 130; step 7 in about 59 minutes, 'LISTED 476 PASS 476 FAIL 0', 'CANDIDATES 16 JOINS 1'; the list now holds 477 programs (o). The review's later commit touches one clause of Appendix I, which the gate does not read.
- Fifteen candidates failed, each at a row that holds it (h, `RECORD.md`, last section).
- **Under walk** the quick checks took 116 s, 7 of 7 each, under P-30's two minutes, against the base's 111 s beside them. Compiled: 230 s, 7 of 7 each (o).
- The flat program's second step was ×1.12, ×1.05 and ×1.12 of its base's at the last three landings, and ×0.93 at run 1's. Each is one pair, the base first by `mg-run.sh`'s design, and at this one the specification's PDF was built beside part of the check. This review reads no slowdown into them, and they do not exclude one. The benchmark system's design is where such a drift is settled (P-206), not a measurement now.

### 5. Decision sites that the rungs added or left

The five kinds of `coordinator/references/batch.md`, "The landing", step 3, from the skeptics' drift checks and the landed code (h, c). Each is on the list below by its number.

**Added:**
1. **The name of a call's set has two spellings** (a mangled name): a set with one generic member parts its members with a middle dot, any other with a comma (`compiler/OverloadRewriteVisitor.java:203-215`). The comma is what R-537 dies at. (List, 20.)
2. **An exported alias's text is scanned by a second scanner** (no dispatch or representation, but the parser's decision made again): `ExportChecker.scala:531` on, about 130 lines, restates what a comment, a tab, a line break and a declaration's end are, since the parser's spans are not exact (R-359). Its skeptic found five errors in its first form. (List, 24.)
3. **The bounds of an integer type stand twice in the library**, as `ZZ32_MIN` and as the getter `minimum`; a test holds them equal. No work owed.

**Left, now in fewer places:**
4. An integer numeral's default type, at five sites; its bounds in `FZZ.java:51-66` and `TypeWellFormedChecker`. (List, 3.)
5. The cast after a cell's read, twice; the run-time classes' names as text. (List, 11.)
6. Whether a method is named by an `opr` parameter, decided by the index and again by `OverloadingChecker.isOprParameterMethod`. (List, 12.)
7. Whether a clause around a call states an open size condition, in `Functionals` and `CoercionOracle`. (List, 7.)
8. A field's accessors, still read apart by the export and variance checks. (List, 8.)
9. Whether a method of one length takes another's calls, in `acrossLengths` and, otherwise, in `Constructor.overriddenBy`. (List, 4.)

**Made one place:** the ranges (three tables), the template rule (three copies), the transaction's answer (four), a template's identity (two readings and the rewrite's), an accessor's predicate (three), a unit's instances for both paths.

### 6. The practice

- **Test first.** Nine of nine rungs that change behaviour echoed their expected failure before the first edit of a source, J by its probe; K3 and N are consolidations, with no test first by ruling (o, `ef42d.py`).
- **The briefing.** All 23 briefed roles read it in their first launch, none in its first call, the earliest at call 3. Of the 31 launches, 26 read it; the five that did not are relaunches of I2, W4, Z4, K3 and A3 that took over finished code. About 0.88M, 2.5 % of the run's writes (o).
- **What a gated test does not hold.** I2 put its new cases where the family's are, as P-203 asks, in `NativeHelperShiftPowerWalk`, `IntegerMaxNumMinNum`, `IntegerConversionsWalk` and `ArrayFactoryNumberTypes`. The compiled checker refuses all four at older lines, so step 7 runs none of them. `<<<` at nine types with its new Java helpers, the averages, the bounds, the ordered pairs and the four factories run compiled only in the skeptic's private copies, 'PASS four times' (h, I2's `SKEPTIC.md`, section 4; o, the list). V's skeptic met the same case and moved the cases; I2's reported it.
- **Measured again on one code state.** The suites and the 52 demos of the rungs, the skeptics and the gather; known, and corrected since (`b00817dca2`, `0e0d126e3e`, `d63af182e9`, `52caefb6c8`).
- **Refused calls:** two removals, by the built-in safety check (o).

### 7. The cost, in three spans, and the clock

`spend.py` from a span's start less `spend.py` from its end, over the same folders. A transcript counts where it last changed; the coordinator's own is apart (o).

- **Span 1, run 3's landing work, 15:38:50 to 18:59:43 UTC on 12-20: 8.01M.** The record-landing with its writers 6.38M (the workflow 5.15M over 26 agents), against run 2's 4.33M: about 2.0M of the difference is the orientation update with its quizzes, which run 2's did not run. The post-batch review 0.62M; research on run 3's three questions 0.39M and its Fable read 0.28M; the rest 0.35M. The coordinator 0.09M.
- **Span 2, the preparation, to the launch at 22:33:46.678: 5.61M.** The amendment 1.32M; six workers on research, its recording, C6's probe and the tools 2.57M; five Fable reads 1.60M; a cold read 0.12M. The coordinator 0.45M.
- **Span 3, the run, to 19:03:00 UTC on 12-22: 50.09M.** The run's agents 35.06M, 35.26M with the commit stage's tail; the coordinator's workers beside it 14.56M (the debt, cache and special-case reviews and probes 5.6M, the skills and their pages 3.7M, designs 1.4M, the numerals 1.2M); trials of the hooks and of a skill's text 0.47M. The coordinator 3.00M.

**The run by role** (o): rungs 7.78M over 19 launches; skeptics 24.52M; the judge 0.28M; gather 1.25M, review 0.99M, gate 0.17M, commit 0.20M, disk 0.07M. The run's 42 refills of an expired cache wrote 20.09M; 41 are the skeptics', 40 of them in the five launched before `e126371c8c` of 13:46 UTC on 12-22, which makes a wait the only call of its message.

**Written for each rung, worker, skeptic and judge** (without the refills): I2 2.79M (1.78M); C6 8.86M (1.46M); D4 6.43M (1.48M); W4 7.07M (1.28M); Z4 1.61M (1.21M); A3 1.99M (1.46M); G3 1.08M; K3 0.91M; V 0.75M; N 0.61M; J 0.48M. For the next price: a rung of defects with its skeptic about 1.1M to 1.5M, a consolidation 0.6M to 0.9M.

**The clock** (o, the journal and the transcripts). 22:33 on 12-20 to 19:05 on 12-22, 44.5 hours, of which 18.6 at work: the first launch, eight rungs at once, 2 h 22 min, stopped at 00:55 on the curator's word for the quota; the rungs again at two lanes, 01:59 to 10:11 on 12-21; the skeptics at four lanes to the commit stage, 11:03 to 19:05 on 12-22. **The run was held for the quota from 10:11 on 12-21,** when it returned `{held: true}`; 07:58 on 12-22, which this review's brief names, is the time of the boot note. The estimate was 15 h 15 min to 16 h 45 min, 19 to 20 with the reserve.

## Part 1. The findings, sorted by what each needs

### Findings that would change a decision of the curator's

None.

### Corrections of the list on PLAN, before a brief takes it

1. **R-1629's repair, as PLAN words it, refuses valid programs** (`PLAN.md:85`: "a component's own function or variable that bears an imported variable's name ... to be refused by name binding"). The specification has two rules (c):
   - A name imported *explicitly* must not also be declared by the importer (`Specification/basic/components/source-code.tex:186-190`). Function and variable are both refused.
   - A name imported *on demand*, as every library name is, is imported only where the component declares a function of that name, or refers to it and declares it nowhere (`:246-254`). So an own *function* beside a library variable is the static error that R-1629 shows (`:257-259`), and an own *variable* is valid and hides the library's. Both paths run it so today.

   The words of `:252` leave "top-level" without its noun; the reading here is the one that A3 landed for types (F-611), by which an on-demand name is free to take. R-1659 rests on the same paragraph. One reading goes into both briefs.
2. **R-1444's ground on PLAN has moved.** The gather routed its repair to "the numeral's default at a tie" (`basic/inference.tex:389-400`). Since `93323e73e0` P-46 and P-173 hold the curator's rule, and that section is on item 712's list of texts that change. So R-1444 is repaired in the rung that builds the numeral's rule, with item 713's default for a numeral that the value's type cannot hold, not by itself before it. N's consolidation of the default (list, 3) goes first, since that rung edits the same function.
3. **How `Map` orders its keys (R-1649, with R-1660) is a question for research, not for the curator** (`PLAN.md:458`, "No default on record"). The team answered it (o, `git show`):
   - `ProjectFortress/BirdyLib/Map.fsi` declares `trait Map[\Key extends StandardTotalOrder[\Key\], Val\]`. The bound came with the file (`fc8e4d8e0d`, 2012-05-12), and Steele's edit of the file kept it (`49fdd2bad1`, 2012-06-14). `Set` and the pair functions there have the same bound, and `Library/Set.fss:25` has it too.
   - The same folder's `BirdCount2c.fss:162-174` shows what becomes of a pair used as a key, the case on which the fork's way (a) seemed to fail: an object `MySTOTuple(f: ZZ32, s: String)` that extends `StandardTotalOrder`.

   This is the team's later word (P-26), built alike across its collections. The fork's record does not cite it: W4 and the merged-diff review opened the file for its two `member`s only. What is left to settle is the library's own `Map[\Any, ZZ32\]` in `QuickCheck.fss:1069`. Research with a short probe, then its read.

### Corrections owed in the record, at the record-landing

4. **PLAN's line of the test edits (`:89`) gains a reason.** R-1293 (`else => v.asString` in seventeen programs), R-1653 and four lines at R-1277 are what keeps I2's operations out of step 7 (section 6). It is the cheapest piece of the next planning for what it covers.
5. **POSITIONS.** The three that `RECORD.md` names: P-188 and P-189, the run of `ComparisonTest1`; P-74, "their four edges missing, R-1565". One more: P-165 gives the norm "at each of the eight number types" and lists eight types with `asRR64`; twelve have both (`Library/FortressLibrary.fsi:1993-2004`). P-165 waits on item 712's answer for another sentence, so one edit can hold both.
6. **FACTS:** F-97 says that the list runs "462 of its 465 programs under the one library" (474 of 477 now) and that a program importing a component outside the fourteen "dies under step 7 (R-1594)", false since `02e975c847`.
7. **PLAN:** run 4's lines (`:9`, `:11`, `:13`, `:104` to `:110`, `:135`) in their landed form, the lines naming a closed row (`RECORD.md`'s list), K3 and suite C6 (`:173`, `:185`) as landed, R-1069 at `:199`; findings 1 to 3 at `:85` and `:458`.
8. **R-1629's notes** list an own variable beside an imported one as if it were a gap (finding 1).
9. `CLIMB-BATCH-42.md` lists R-1592 as closed; it stays open, narrowed. `rungs.csv` takes the eleven rungs at the phases that `RECORD.md` gives.

### For the coordinator's practice

10. **A folder of the team's that the searches miss.** `ProjectFortress/BirdyLib/` (47 files, 2012) is the team's last collections library. The map calls it one that "nobody has read" (`map/dormant-code.md:336`), and no skill names it as a place to search. A question on a collection of the library starts there and at `CompilerLibrary/`. Whether `exploring.md` says so is the coordinator's to judge.
11. **Two sections of the record asked for a form that the sources refuse:** Z4's refusal of an open condition, against item 682's default, which the same record cites; and I2's one body in `Integral`, from a probe that ran another form. Both workers and skeptics caught them, at one ruling and about 0.3M. A section that asks for a refusal, or for a place of a declaration, quotes the sentence that it rests on.
12. **A new case in a family file that no compiled suite runs** needs one of two steps in its rung: respell the old line that stops the file, or say in the report which operation no gated compiled test holds.
13. **The skeptics' cost** is known and corrected. Six launched after the correction wrote 2.7M and found 5 defects of the change; the five before it, 21.8M and 13. The later rungs were smaller, so the two do not compare one to one (i).

### Misses, by kind

Numbered on from `batch-42c-review.md`'s 1738. 1739, defects of the change found by the skeptics, 18. 1740, a section's words against the sources, two (Z4, I2) and one name's spelling (C6). 1741, a row listed as closed that was not (R-1592), found by the gather's run. 1742, an api's sentence of the specification missed by a skeptic and corrected by the review (`changes.tex:624-627`). Found by this review: 1743, a routed repair that refuses valid programs (R-1629); 1744, a team source not searched (R-1649); 1745, carried operations with no gated compiled test (I2); 1746, a sentence of POSITIONS that no record named (P-165). No kind in this run touched a decision of the curator's.

## Part 2. The measures beside the last runs

(B42 run 1; run 2; run 3; run 4.) The earlier figures are `reviews/batch-42c-review.md`'s, Part 2 (h).

- Written: 9.81M; 9.06M; 13.80M; 35.26M (15.2M without the refills). The batch's four runs: 67.9M. With reads, amendments and landings, its record counts about 56M for runs 1 to 3 (h) and priced the whole batch at 77M to 80M; run 4's preparation and run bring it to about 97M, before this landing.
- For each landed rung: 0.89M; 1.01M; 1.25M; 3.21M (1.38M).
- Rows closed against opened: 23 against 20; 8 against 9; 25 against 31; 24 against 32. The open rows rose in each of the last three runs. The skeptics and the workers record more of the tree than a run repairs; the rows are older than the runs that find them (i).
- Rulings on a rung: 1; 2; 1; 1. Rulings and repairs on the merged tree: 1 without a second gate; 0; 1 with one; 0.
- Skeptic fix commits (defects of the change): 33 (8); 21 (5); 32 (16); 51 (18).
- Launches lost: 2; 0; 6 to three stops of the platform's; 8, stopped by the coordinator for the quota, 4.30M, their branches and trees kept and taken over.
- Cache refills: 0; 0; 0; 42.

## Part 3. The skill sentences that the landing makes false, for the skill writer

Lines at `93323e73e0`. The new words are in `RECORD.md`, "The skill's sentences that the rungs' records name", unless given here.

**Made false:**
1. `fortress-repo/references/library.md:25`: "`ZZ32` and numerals convert into `RR64` implicitly." (I2).
2. `library.md:26`: "and into `QQ`, but into no float: write `x.asRR64`", and "At these element types, the factories `array1` and `array2` give a plain array, not a `Vector` or a `Matrix`." (I2).
3. `library.md:61`: "They compare the two parsed declarations as written, without expanding a type alias in them." (A3).
4. `references/interpreter.md:73`: "On both paths, it refuses a type with a functional and a dotted method of one name from two trait or object declarations. These are the type's own and a supertype's, or two supertypes'." and "Where one trait or object declares both methods, both paths load it, against the specification (ledger R-1516)." (G3).
5. `interpreter.md:77`: "The other is two dotted methods of a generic object, checked through the stand-in over every instance." (W4). `RECORD.md`'s words give the Return Type Rule only. The Meet Rule reaches such a pair too: an object's own `m(x: Any)` beside an inherited `m(a: ZZ32, b: ZZ32)` is refused, 'fails the Meet Rule', unless a method at the pair is declared (`tests/DottedMethodMeetOwnAnyBesideTwoParamsWalk.fss`).
6. `interpreter.md:95`: "Where the program declares the name two or more times, walk checks the pair only with an empty cache" (D4; true of operators only).
7. `interpreter.md:122`: "It does so only when it analyses the library, not when it loads the library's entries from the cache (ledger R-342, R-1425)." (D4; the same).
8. `references/compiler.md:193`: "At a call, it checks the condition whether the static arguments are inferred or written. A constructor call whose static arguments are written counts as its type's use." (Z4).

**Short of the landed rule:**
9. `interpreter.md:75`: "It makes no stand-in, and so checks nothing through one, for a declaration with an `opr` static parameter" stays true, and takes D4's sentence after it.
10. `interpreter.md:77`: "In this check, the type's own method that leaves out a parameter type takes it from the abstract declaration that it implements." holds through the stand-in too (W4).
11. `interpreter.md:116`: "gives an object a dotted method with wider parameter types than an inherited one of its name, and no `override` or declaration at their meet". Over an inherited method of another number of parameters, `override` does not help: walk refuses it and the code generator dies (R-1650, R-1652).
12. `compiler.md:108`: "It refuses, with a `java.lang.Error`, an instance whose size is outside its kind or whose type's size condition fails." takes the size that stays uncomputed (Z4).
13. `references/revival-changes.md:73`: "The checker checks it at a type's use, at a coercion and at a call." takes a reference passed as a value (Z4).
14. `revival-changes.md:32`: "walk refuses a program's operator that overlaps the library's only with an empty cache, and loads it with a filled one". The same holds of two operators of one component: the program's second run loads what its first run refused (R-342's new line).
15. `references/tests-writing.md:33`: "Do not name a variable or a parameter after a functional method of the library". The library's constants are such names too, now 57 beside `Char` and `ZZ8_MIN` to `NN64_MAX` (V, I2).

**True again without exception:** `SKILL.md:132`, "One type must not have a dotted and a functional method of the same name." (G3).

**Too wide before the run, and still:** `SKILL.md:81`, "The compiled checker already finds no error in the interpreter's library." It finds none in the fourteen components that the distance reads. It refuses `Map`, `QuickSort` and `Set` (R-1649, R-1660, R-1466).

V, N, K3, C6 and J make no sentence false (h; a grep of each closed row and renamed test over the skills, o). The coordinator skill has none.

**New rules, for the coordinator's judgement, not the writer's:** findings 10 and 12.

## Part 4. The routing check

`coordinator/climb-batch-workflow.md`, "After the landing: the coordinator's routing".

- **Step 1,** section 2. **Step 1a,** the base build of the landed tree: none yet; `/home/user/fortress-base42d` stands at `e95e207f4e`.
- **Step 2.** Each row that the run left open has a clause of PLAN: R-1629 to R-1660, all but the closed R-1646 (o, a grep of each number). POSITIONS holds no decision on any of them (o). The 101 item ids of the run are homed (h, `RECORD.md`, "Items for the curator"). Three homes need other words: findings 1, 2 and 3. After finding 3 the list "Climb batch 42d, listed for his review" is empty. Review-queue items that this run built: 21, 281, 663's `<<<` half, 664 to 666, 668, 669, 698, 708. Item 663's other half stays his, needed by the prelude's deletion only.
- **G3's fork (R-1638)** was rightly not put to him: the code of 2008-08-18 gives a mutable field its setter in both the desugarer and the test, and the compiled checker's own index gives a `var` field one too (c, `IndexBuilder.scala` at `a874948ac`).
- **Step 3.** F-53 and F-240 are written; findings 5 and 6. **Step 4,** Part 3. **Step 5:** no further run; the batch closes (P-207).
- **Forms for the coordinator** (h): whether walk's harness runs a program of another folder, for `ComparisonTest1` (V.worker.2); the team's `XXXtypeParamShadowing`, repaired and green, promoted or merged (A3.worker.4).
- **Housekeeping** (o): `fortress-base42d` once the next batch has its base; the worktrees `fortress-cacheprobe`, `fortress-checkerprobe`, `fortress-factsprobe`, `fortress-sizeprobe` and `fortress-wordprobe` once their results are landed. `df` shows 26 GB free.

## What I did not do

- I built nothing and ran no suite, stage or program. I changed no code, test, row or entry. I wrote this file and its INDEX line.
- By reading, not run: finding 1's reading of `source-code.tex:246-254`; the order of R-1604 before R-1659; that R-1520 and R-1644 have one cause; the readiness of each item below, which rests on the rows' own programs and causes.
- I checked that the four patches of the checker's probe still apply, in order, to `ebbbac5b2f` (`git apply --check`), not that they build there.
- I did not read each rung's code line by line beyond its skeptic's findings, the team's lines removed and the sites of section 5.

## For the curator

No finding of this review would change a decision of yours, and none raises a consequential question that stays open.

You may see one question under your name in the plan: how the library's `Map`, its table from keys to values, puts its keys in order. You need not answer it. The team did, in a later version of its collections from 2012, which this run had not searched: a key must be of a type that has a total order. The coordinator will have that evidence reviewed and tell you the result in one line.

## The list for the next planning

For a batch of known fixes. "Ready": the cause is shown, the repair is named and its test is known. The rows are in the ledger; the longer clauses are in `PLAN.md:85` to `:90`.

**Ready**
1. **The checker's repeated comparisons**, the four patches of `perf-probes/checker-library-growth/patches/`; they still apply in order on the landed tree. First.
2. **The compiled test cover of I2's operations:** R-1293's seventeen programs respelled `else => "" || v`, R-1653's line, and `NativeHelperShiftPowerWalk`'s four lines at R-1277 moved to a program of their own. Test edits only; step 7 then takes the four files.
3. **An integer numeral's default type decided by one function**, for its five sites, with the bounds in `TypeWellFormedChecker` and `FZZ.java:51-66`. Before the rung that builds the numeral's rule.
4. **An `override` at `Any`:** R-1650 in walk and R-1652 in the code generator, in one rung. Since W4 it is the specification's one form for what a plain method did before, and it works on neither path.
5. **Walk's load check:** R-1514 with its new case at two lengths, R-1648, R-1651 with the checker's half.
6. **Operator parameters under walk:** R-1520 and R-1644, one cause in name binding (`ExprDisambiguator.opRefHelper`); then R-1642, with R-1643 on both paths.
7. **Sizes:** R-1631 with the loader's display, R-1632, R-1633, and the open condition's test written once.
8. **Fields and their accessors:** R-1639, R-1641, R-1640 (a look first at which library declarations it refuses); the export and variance checks on the one predicate; the unreachable refusal and `ProvidedMember.in` deleted.
9. **Names:** R-1629 as finding 1 words it; R-1592's rest; the refusal of two traits of one name moved into the type disambiguator.
10. **The export check:** R-1656 and R-1657.
11. **The code generator:** R-1637, repaired at the assignment, which wraps the function once, with the two casts made one; R-1645; the run-time classes' names from the naming table, proved by the byte oracle.
12. **`OverloadingChecker.isOprParameterMethod`** reading the index's class. Small; joins 6.
13. **The library:** R-1654, `QQ`'s own `CMP`; `DIVIDES`, `DIVREM` and `DIVMOD` on each integer type, its test showing the defect first; one count function for a shift's count.
14. **The specification:** R-1638, a mutable field's implicit setter.

**A probe first**
15. **R-342**, walk's check that a filled cache skips: after 6, and after a count of the programs that load today only from a filled cache.
16. **R-1647:** how walk tells a field's getter and setter from two methods once the desugarer has run.
17. **R-1630:** which method names the class loader must rename, an operator named by an `opr` parameter being one.
18. **R-1634:** where a functional method of a generic trait, passed as a value, gets the trait's own argument; beside R-1012.
19. **What a compiled call's set still misses:** R-1635 (a more specific generic declaration), R-1307 (a functional method, by which `a = r` and `a =/= r` are both `true` for a `ZZ16` and an equal `RR64`), and review-routed.1's program for a forwarder.
20. **R-537's next failure and R-1636**, two names that the class loader cannot read: with the compact names' encoder, whose probe PLAN already lists.
21. **R-1655 with R-694, and R-1331's case at one pair:** neither cause is traced.
22. **R-1658:** one run to confirm a cause that is only read.
23. **R-1659**, a component's own trait beside a library's of its name: after R-1604, by which the checker mixes up two traits of one bare name.
24. **The alias comparison's own scanner** (section 5, site 2): whether an exact end of a declaration's span (R-359) lets it go.
25. **`Map`'s keys, R-1649 with R-1660:** the evidence of finding 3 reviewed, and a probe of `QuickCheck`'s `Map[\Any, ZZ32\]`. It works toward the switch-over, not toward microGPT.
26. **R-914's three new string methods:** in the design of strings by code points that PLAN lists.
27. **A size of 2^31 or more read as a value under walk** (`BaseEnv.putNat`, N.skeptic.4): with R-387's repair.

**Waits on a decision, or on the rung that builds one**
28. **I2's eight `=` with `RR64`:** review-queue item 712 decides whether they stay.
29. **R-1444:** in the rung that builds the numeral's rule, at item 713's default (finding 2).
