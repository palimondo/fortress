<!-- The routing writer's report for climb batch 46's record landing: what each routing change of owed.md became in PLAN, PLAN-history, the review queue, INDEX and one design note, what the sort had missed, and what is left for the coordinator. -->

# The routing report, climb batch 46

Line numbers are those of the worktree after the edits. "Moved" means: the old line stands word for word in `PLAN-history.md`, under "Climb batch 46's landing, 2026-12-26" (line 6234), copied by `sed` from the file at `2109f3d16f`.

**The fix round.** `check.md` found three failures in my homes, and I mended each in PLAN: C253, C255 and C287. `mech-1.md` lists no failure and no finished line in PLAN. Its three `LOOK` lines, PLAN.md:98, 104 and 279, stay for the reasons that `owed.md` gives at C252, C254 and C281. The edits changed no line number.

**The checks.** This session refuses `plan-moves.py`, `queue-check.py`, `check-index.sh` and `ledger.py`. The run's own checks of round 1 ran them, and each passes (`mech-1.md`). They have not run since the fix round.

**The landing's commit.** `run.env` gives `a39023065`. I wrote `3602d96624`, the commit of the gate's tables, as the records of the landings before did (climb batch 45: `07584b10bf`, with `LANDING=7d41dbca5`). The landed line, "Where we stand" and the table of the training step agree on it. The date is that of `git log -1 --format=%cs`, 2026-12-26.

## PLAN

| Change | Line now | What I did | Ground |
|---|---|---|---|
| C245 | 9 | rewritten, old text moved | `gate/summary.txt`, `# microgpt-walk`, `# microgpt-compiled`; the review, section 5 |
| C246 | 10, 15 | rewritten, a table row for climb batch 46 added, old text moved | the review, section 5. Ratios 90 and 79, by the Java step of climb batch 41, and the line says so |
| C247 | 17 | rewritten, old text moved | `3602d96624`; the review, section 3 |
| C248 | 18 | climb batch 46 added, old text moved | the landing |
| C249 | 19 | rewritten, old text moved | the landing; the review's list |
| C250 | 80 | the unsettled clause taken out, old text moved | F-106 |
| C251 | 90 | rewritten to what is left, old text moved | `RECORD.md`, "Left for the coordinator" |
| C252, C254, C258, C260, C281 | | left as they are, as the sort says | |
| C253 | 103 | rewritten to its open part, old text moved | `rows.md`; the review, 2.2 and 2.3; `STypesUtil.scala`, where `allMethodsNotReplaced` is gone. Fix round: `ClassPlan.providedFor` (`compiler/codegen/ClassPlan.java`:574) took its place, so the line names the code generator again, and five readings, not four (F-563, as `check.md` quotes it) |
| C255 | 105 | rewritten to its open part, old text moved; it opens with R-1831, R-559 and R-1472; R-1850 added. Fix round: R-1853 named, and R-1442 goes with it | `rows.md`; the ledger's rows |
| C256 | 106 | rewritten to R-1695 with R-1809 and R-1820, old text moved | the closed rows |
| C257 | 107, 103 | R-1851 beside R-1689, and R-1852 with R-1071 on the checker's line; old texts moved | the two rows |
| C259 | 118 | R-849 taken out, old text moved | the closed row |
| C261, C262 | | moved | the closed rows |
| C263 | 143 | rewritten to its open part, old text moved | the closed rows |
| C264 | 144 | rewritten, old text moved. R-559 alone is left: see "Where the sort was wrong" | the ledger |
| C265 | 150 | rewritten, old text moved | the review, section 5 |
| C266 | | moved; the landed line stands in PLAN-history | the landing |
| C267 | 159 | rewritten, old text moved | the review, section 5 |
| C268 | 190 | rewritten to N2, N4 and N5, old text moved | read in the code, below |
| C269 | | moved | the closed rows |
| C270 to C272 | 208, 211, 212 | the closed rows taken out, old texts moved | the closed rows |
| C273 | 215 | rewritten, old text moved | F-640; the review, section 4 |
| C274 | 216 | rewritten to its open part and numbered anew, old text moved | F-673; the review, section 1 |
| C275 to C278 | 223 to 226 | rewritten to their open parts, old texts moved | the closed rows; the review, section 13 |
| C279 | 228 | rewritten, old text moved | R-1811, R-1809, R-1820 |
| C280 | | moved | `batch-roles/gate.md`; the gate's `# class-check` lines |
| C282, C283 | | moved | the line's own last sentence; `0bb2a38eca` |
| C284 | 298 | the clause on `expectedMoves` taken out, old text moved. No role file holds its first half | `0bb2a38eca` |
| C285, C286 | 330, 331 | the closed rows taken out, old texts moved | the closed rows |
| C287 | 227 | a new line, the rung work of the review's list. Fix round: R-1853 named at item 10 | the review, "The list for the next planning" |
| C288 | 191 | a new line, "What unboxed numbers have to pass" | the review, section 4, 1 to 4 |

**C268, the parts that the sort left to me.** N2 is open in part: the class-file version is one constant (F-521), and `new CodeGenClassWriter(...)` or `new ManglingClassWriter(...)` still stands at some thirty places. N3 is built: the three writers call one `Naming.mangleMethodSignature`. N5 is open: `ManglingMethodVisitor.visitTypeInsn` still writes a union's `instanceof` and cast.

**C277, the class check and item 5's names.** `tools/link-check/README.md` says nothing of a name in a template that is none of its parameters. The item stays.

## The review queue, INDEX and the design note

- C289, `review-queue.md`:544 and its line in the head, 124: filed as item 725. Ground: `ac3255ea00`, `0718d9c3b0`. I searched POSITIONS, INDEX and `HELD.md` and found no answer of his.
- C290 and C291, `review-queue.md`:1, 5, 7 and 27: rewritten. 58 open items; "To be put to him" holds 4, and "The record, its tools and the repository" 9.
- C292 and C293: left, as the sort says.
- C294, `review-queue-history.md`:9 and 16: `wip/plan-46` taken out, and the rows R-1811 and R-1809 named.
- C295, `review-queue-history.md`:76, 77, 133, 192, 207 and 695: repointed to R-368 and F-455. The two of F-372 rest on C71, the entries writer's merge.
- C296, `INDEX.md`:531: a new line.
- C297, `INDEX.md`:659: repointed to F-455.
- C298, `INDEX.md`:750: the answer and its place added.
- C299: left, as the sort says.
- C300, `representation-design/05-variance.md`:187, 215, 219 and 281: rewritten. The test `compiler_tests/ResultNarrowedToStaticParameter` holds what the text now says.

## Where the sort was wrong

- C264 says that R-559 and R-643 are left. R-643 is `FIXED` since `6798813cd` (`fortress-gap-ledger.md`:1544), so only R-559 is left.
- C367 says that neither `Specification/fortress.pdf` nor the web pages hold the corrected sentences. The PDF was built anew in `3602d96624`, after the last change of the text (`e40fe4659c`). I did not open the PDF. The web pages were last made on 2026-12-24 (`56ef389253`), so they do lack them.

## Not in owed.md

Each is an omission of the sort.

- PLAN.md:306 as it stood at `2109f3d16f`, climb batch 44b's line on the role files. Kind: built. Ground: `b9612da229` (`gather.md`, `rung-patch.md`), `90d118d8c4` (`skeptic.md`), `a74b8bbc1f` with `3e084b5fc2` (`rung.md`). Moved; it stands last in PLAN-history, under a heading of its own.
- PLAN.md:230, the compiled `case` (R-1690). Kind: made false. Its message was 'Error trying to close method scope'; the row gives "Can't compile =[\Any\]". Rewritten, old text moved.
- PLAN.md:105, two clauses of the code generator's line beside those of C255. Kind: made false. R-1430 dies with `IncompatibleClassChangeError` now, and R-1574's form is refused and no longer dies. Ground: the two rows. Rewritten.
- PLAN.md:302, a new line. Kind: left for the coordinator. The role files, from the review's list, items 1, 3 and 5 (C360, C361), and F-97 in `landing.md` (C363).
- PLAN.md:303, a new line. Kind: left for the coordinator. Small corrections (C359, C364, C365, C366, and the web pages of C367).
- PLAN.md:111, a new line. Kind: left for the coordinator. Three defects read in the code (C355, C356, C357). The fourth, C354, is in line 191.

## Left for the coordinator, not done

- `coordinator/batch-roles/rung-new.md` and `skeptic.md`: the class check for a test that holds a call which no run makes, with its line of `known.tsv`; and the four forms of a call for a rung that changes how a call is chosen. Climb batch 46's review. PLAN.md:302.
- `coordinator/batch-roles/record.md`: what a worker would see without each new entry. Climb batch 46's review. PLAN.md:302.
- `coordinator/batch-roles/landing.md`: F-97 beside F-53 and F-240. Climb batches 45 and 46. PLAN.md:302.
- `one_library_tests/XXXOneLibraryRunListOfPairsEquality.test`, its comment. Climb batch 46's review. PLAN.md:303.
- `compile-ladder/gate/suite-compiled.tsv`, its comment on `expectedMoves`. `0bb2a38eca`. PLAN.md:303.
- `process-engineering/record-growth/rungs.csv`, nine rows, and `per-batch.csv`. Climb batch 46's review. PLAN.md:303; the append by the workflow itself is on the older line that names `rungs.csv`.
- `compile-ladder/climb-batch-46/RECORD.md`, R-1849 in its table. Climb batch 46's review. PLAN.md:303.
- `docs/specification/revival/`, the web pages. Climb batches 45 and 46. PLAN.md:303.
- The batch script's briefs and the manual: a rung that changes the compiled checker runs step 7's programs. Climb batch 40b's review. PLAN.md:298.
- The questions of form that climb batches 41, 42c and 42d left. PLAN.md:299 to 301. I did not check these three lines against the manual again.
- `repository/ComponentStoreJUTest`, a caches folder of its own. Climb batch 44's record. PLAN.md:304. The test still names `ProjectProperties.CACHES`.
- `tmp/to-the-agents.txt` in the main tree. Climb batch 46's record. It has no PLAN line, since git does not hold the file, and this session cannot look at it.

Done, of the batch record's list: the six questions of `MEASURES.md` (the review, section 10), and the test of the question on facts (the review, section 8). The pieces of `cleanup-batch-candidates-2026-12-24.md` stand in no list of PLAN, so nothing was to take out.

## The rest that the brief asks for

- **"Needed by" set by me:** item 725, no planned work.
- **Kind set by the workflow:** item 725, consequential.
- **Items moved to (a):** none.
- **Defaults that the record does not hold:** none. Item 725's default is what landed.

**For the judge.**

- The new row on a tuple of indices (C240) is R-1853 (`fortress-gap-ledger.md`:1806). PLAN.md:105 and 227 name it by that number. If the ledger is written anew and the row gets another number, both lines change with it.
- `check.md` notes at C274, which passes, that `checkCaches` and `stampCache` are gone from the build, though the list that PLAN.md:216 points to still names them. I left the line as it is.

**For the coordinator's own files:**

- `BOOT.md`: its parts on the run of climb batch 46 are past; the order of the boot's facts is item 725 (C369).
- `HELD.md`:20, against the letter of P-211: the build empties no folder, and `fortress run` checks the parts, so the line can go (C368).

**What I would have decided otherwise.** Item 725 asks him how the coordinator's own boot is printed. No decision of his seems to hang on it, and both orders print the same entries. I would let the coordinator choose the order and tell him in one line. I filed it since the commit itself says that the order waits for his word.
