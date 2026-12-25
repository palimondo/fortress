<!-- The routing writer's report for the record landing of climb batch 45: one line for each change of owed.md in PLAN, PLAN-history, the review queue and INDEX, then what the sort missed, what is left for the coordinator and not done, and the points that the brief asks for. -->

# The routing writer's report

PLAN line numbers are those after this round, unless a line says "old". Each old line of PLAN that moved or changed stands word for word in `PLAN-history.md`, "Climb batch 45's landing, 2026-12-25" (from line 6142). I copied those lines out of PLAN before I edited them.

**The checks.** This session cannot run Python or the scripts. The run's `checks.sh` ran them after round 1, and all pass (`mech-1.md`): 27 lines out of PLAN, each word for word in PLAN-history, no finished line left, and 62 open items in the queue. They have not run on the edits of the fix round.

**The fix round** changed PLAN:86, :87, :88 and :136 and INDEX:773, for the failures that `check.md` names at C170, C173, C174, C175 and C203. PLAN-history already holds the old text of the four PLAN lines as they stood at `f66edcb33`. The three new rows have their numbers in PLAN now: R-1796 (C160), R-1797 (C161) and R-1798 (C162).

The four LOOK lines of `plan-moves.py` stay. Each settled queue item that they name is the ground of a rule or of a repair that is still open, and not an open question: PLAN:81 (34, 461), PLAN:86 (632), PLAN:87 (34, 461, 698) and PLAN:262 (21, 281, 680, 689; its reason is the sort's, C192).

## The changes of owed.md

PLAN:

- C164 | PLAN:9 | rewritten: 140 s under walk against the base's 135, 255 s compiled; the second step is noise, with how to measure | `climb-batch-45/gate/summary.txt`; `reviews/batch-45-review.md`, section 5
- C165 | PLAN:11 | rewritten: run 1 landed, its two faults, the last landed gate | the same; the review, section 1
- C166 | PLAN:12 | rewritten: run 1 counted | `07584b10bf`
- C167 | PLAN:13 | rewritten: the improvements of the process, then the finished pieces | `BOOT.md:15`; the review, section 2
- C168 | PLAN-history:6142 | the landed line, the rungs with their commits, the 45 rows | `climb-batch-45/RECORD.md`; `rows.md`
- C169 | old PLAN:137 | moved | the landing
- C170 | PLAN:136 | rewritten: the ten pieces, his word of five, what the review asks; in the fix round, item 721 stands as open, and its default as the review's proposal | the review, sections 2 and 9; the queue's item 721
- C171 | PLAN:63 | R-1250's sentence cut | R-1250 closed
- C172 | PLAN:81 | R-1084's clause cut; item 722 added beside 232 (C195) | R-1084 closed
- C173 | PLAN:86 | the clauses of the closed rows and of the two clean-ups cut; `equalAbstractMember` stays, with R-1772; R-1796, the row of C160, joins R-1705, R-1769 and R-1558 as one rung | `rows.md`; the review's list, items 8 and 9
- C174 | PLAN:87 | the clauses of the closed rows cut; R-1798, the row of C162, added | `rows.md`; the review's list, item 12
- C175 | PLAN:88 | the clauses of the closed rows cut, with the test of R-368's refusal and one of the two regular expressions; R-1797, the row of C161, stands first | `rows.md`; `MethodInstantiater.java:278`, read
- C176 | PLAN:90 | R-1694's half cut | R-1694 closed
- C177 | old PLAN:95 | moved | the six programs are on `gate/suite-compiled.tsv`, read
- C178 | old PLAN:97 | moved | R-1506 closed
- C179 | PLAN:64 | new line, R-1794 and R-1795 | the review, section 9; the two rows
- C180 | PLAN:127 | rewritten to R-526 | R-1711 closed
- C181 | PLAN:197 | the same | the same
- C182 | PLAN:156 | `xlationFor` | `161dcd700a`
- C183 | PLAN:175 | rewritten to the table of codes; it depends on item 723 | `perf-probes/names/REPORT.md`
- C184 | PLAN:201 | rewritten to what is left | F-646, F-647; the review, section 2
- C185 | old PLAN:211 | moved | R-1680 closed
- C186 | PLAN:209 | rewritten: 3, 6's half, 8, 9, 10 and 12 | as the sort gives
- C187 | PLAN:210 | rewritten: 3, 6's half, 7, 8, 13 and 14; the pointer to item 12 stays | as the sort gives
- C188 | PLAN:211 | rewritten: 9 cut, 5 can begin, 6 points to the checker's line | the review, section 9
- C189 | old PLAN:219 | moved | R-1227 closed
- C191 | PLAN:222 | R-1712 cut | R-1712 closed
- C193 | PLAN:212 | new line, the list of climb batch 45's review | its list, items 6 to 14
- C194 | PLAN:288 | new line, the script, the role files and `tests-reached.py` | its list, items 1 to 5

The review queue:

- C195 | filed as item 722, "Numbers and numerals", and under Q-walk | the review's question
- C196 | filed as item 723, "Code generation and the run time" | `perf-probes/names/REPORT.md`, section 6
- C197 | the head: 62 open items, with lines for 720, 721 and 723, and Q-walk at 2; the themes at 11 and 8; the sentence on PLAN's order | the items
- C198 | item 720, its default, its "Needed by" and its line in the head | it names piece 4 of climb batch 45b | the review, section 2

INDEX:

- C201 | INDEX:733 | R-1665 closed, R-1666 open | R-1665 closed
- C203 | INDEX, after the line of `ACROSS.md` | five INDEX lines, one for each note; in the fix round, the line of `TRIAL.md` says what the trials measured. I moved no file into an `evidence/` folder: the notes name each other by their place, and the work of 2026-12-25 on that folder may go on | the notes' headers; the folder's commits
- C204 | INDEX:560 | rewritten: two runs, run 1 landed | `CLIMB-BATCH-45.md`, its header

## Not in owed.md

- PLAN:88, `PLACE_ORDER`'s file names | kind: built | the clause of climb batch 40b's rung D cut, in the fix round; the checker found it | `bb4897f48e`: `CodeGen.PLACE_ORDER` asks `Span.comparePlaces`
- PLAN:114, "His answers needed before the switch-over" | kind: stale | item 722 added beside 232 for Q-walk | C195
- PLAN:86, one clause | kind: stale | "rung J of climb batch 45b" is "piece 2" now | the ten pieces of C170; the review, section 2, its table
- Old PLAN:288, climb batch 41's gather.1 | kind: built, left for the coordinator | moved. The gather's role gives the order: rungs that edit one file go by their first changed line, and otherwise the manifest's order holds | `batch-roles/gather.md`, "The order", since `e26f6a9bd4`

Seen and left:

- PLAN:95 | its head says "leaves these", and one line is left under it.
- PLAN, climb batch 22c's review, finding 11 | half built: `rung.md` forbids a force push, `skeptic.md` does not say it. The line asks it of the skeptic.

## Left for the coordinator, not done

- `coordinator/climb-batch-workflow.js`, `runsAgain`, with a scenario; the header of `tools/after-repair/tests-reached.py`; `batch-roles/gather.md`, `rung.md` and `skeptic.md`; the gate's line on compiled microGPT | climb batch 45's review | PLAN:288
- `batch-roles/gather.md`, `rung-patch.md`, `skeptic.md` and `rung.md`, four sentences | climb batch 44b's review and record | PLAN:287
- `batch-roles/gate.md` | the class check as a step, report only; the file does not name it | climb batch 44's record | the line "The class check as a step of the gate"
- `tests/IntegerOrderNumerals.fss` and `NumberOrderListDeclarations.fss` | why the compiled path refuses them; I did not look whether it still does | climb batch 44b's record | the line under PLAN:95
- `tests/CrossComponentDispatchWalk.fss` | the programs that rung D's section left out; the file has not changed since 2026-12-22 | climb batch 43's plan | PLAN:95
- `repository/ComponentStoreJUTest` | a caches folder of its own; it still names the tree's | climb batch 44's record | PLAN:289
- `tools/batch-measures.py:52` | the library order as agents run it | climb batches 21 and 21b | its line under "Work that can start now"
- `climb-batch-workflow.js`, a judge's ruling that a program leaves step 7's list | `expectedMoves` still comes from the rungs alone. A repair's gate also gets the lines that the judge cleared, and I did not trace whether that is enough | climb batch 39b's record | its line there
- The places that still empty a caches folder (P-211) | one by one | climb batches 44 to 45 | the line "The disk caches"

Done, with no line in PLAN: `tools/seed-worktree.sh` (`8832543ed7`).

Owed by climb batch 45's record, with no line in PLAN, since none is a tool, the script or the manual: `rungs.csv` and `per-batch.csv` (C238), the web pages of the specification (C239), and the `excludes` clause of `test_library/oddJuxtComp` (C230).

Not checked: the older lines under "Work that can start now" and "Not classified, to check", from climb batches 7C to 42d, but for those named above.

## Points that the brief asks for

**The commit of the landed line** is `07584b10bf`, which records the gate's tables, as C168 asks. `run.env` gives `7d41dbca5`, the ledger commit after it.

**"Needed by" that I set:** items 722 and 723, both as `owed.md` gives them, both marked.

**Kinds that `owed.md` marks as set by the workflow:** items 722 (C195) and 723 (C196).

**Items moved to (a):** none.

**Defaults that the record does not hold:** none. The defaults of 722 and 723 are the review's and the probe's, and the items say so. Item 722 has no size for its cost, and says so.

**The name "climb batch 45b"** stays for the next batch, since the branch bears it and no other name is on record. PLAN:136 says that it gets a record of its own. I left out "on his go": his go of 15:22 UTC on 2026-12-24 holds "if run 1's review finds nothing serious" (`BOOT.md:15`), and the review found two faults. So the revival page will say "once the curator approves it".

**For the coordinator:**

- `BOOT.md:15`: "Run 2: five pieces ..." waits on his answer to five or ten (C223).
- `BOOT.md:55`: the back-references are item 723 now, and item 722 is new beside 717, 718 and 711.
- `HELD.md`: nothing that I saw.
- The review would let item 721 take its default in the run of the ten pieces. The queue keeps it open, before a rung for a later planning, and PLAN:136 now says both. Whether 721 goes to him with item 720 is the coordinator's to decide.
- PLAN:288: `check.md` says that `main` has moved on by `90d118d8c4`, whose message names three of the line's points as mended. The worktree does not hold that commit, so the line stays whole. At the merge, cut it to what is still open.
