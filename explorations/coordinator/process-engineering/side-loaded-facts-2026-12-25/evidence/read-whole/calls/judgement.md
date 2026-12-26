<!-- The judge's verdict on each of the four entries of the clarity workflow's chunk "calls" (re-sort mode), 2026-12-25, after the second cold read, with the source checked; the scratch run of the final files; the chunk's measures; and the lines for the coordinator. 3 apply; F-444, with the entry split off it, held. -->

# Chunk "calls": judgement

Read at `c2b0374e03`. The four entries stand in FACTS as at the plan's base, `686e65dc2a`. The blocks of `proposals.apply`, the two files of `splits/F-444/` and the lines of `clean.txt` are the same text. Code paths are under `ProjectFortress/src/com/sun/fortress/`, reports under `explorations/`.

**Verdicts: 3 apply, 1 hold.** F-443, F-592 and F-599 are applied, each alone, F-443 with its repoints. F-444 is held, and with it the new entry of its split and the split's repoints, since a split is ruled as one. `queue.md` holds the one item, with the sentences that would settle it. There is no row and no merge, so there is no `final.rewrite`, `final.add` or `final-splits/`.

**Climb batch 46 and F-443.** The batch's code reached `main` during this run (22:16 to 22:18 UTC). `b8a0323de8` repairs five of the fifteen rows that F-443 names: R-1464, R-1688, R-1729, R-1740 and R-1741. The ledger still holds them open, and the old text names the same five. So the new text agrees with the record as it stands and is no worse than the old one, and the batch's record landing has to take the five out of either.

## Each entry

- **F-443: apply.** Both failures of the check are settled. R-1464, R-1726, R-1729 and R-1740 have their conditions back, and R-1277 is the row's general case with the shift as its example. I read each of the fifteen rows against its few words. `List` and `PureList` extend `ZeroIndexed`, and that extends `Indexed`, so "types at a wider trait" is right. The row of R-1442 says that the failing construct is not traced. P-33's claim, the walls one behind another, stands with its source (`switch-rehearsal.md`, section 2). The removal of R-995 passes: no program shows it, and `PLAN.md:74` has it by its own number. "Some of the open ones; the ledger holds more" passes too: without it, a failure that is not listed looks new.
- **F-592: apply.** Each sentence holds at `05-variance.md`, 2.1 and 2.5, and `CovInstance.fss`. The program that dies has the shape that the entry gives: `wrap` at `Sub[\P\]` beside a plain `wrap` at `C[\Animal\]`, with an invariant `Cell[\P\]` as its result. The opening also holds in climb batch 46's code: `Conversion.holds` writes no cast where the wanted type is an interface. Whose the repair is (P-62) is a needed addition. The second reader took the right one of his two readings of "does not show as an error".
- **F-599: apply.** Both failures are settled. The left before the right stands as P-173's, and the prelude's gaps are out. The five choices are items 1, 2, 5 and 6 of `perf-probes/generic-equals/REPORT.md`, section 7 ("None is the curator's except where said"), and section 15.6, item 2. The code agrees: `besideValues` takes the values on the left first and then those on the right, the nearest first, and `atOneType` has the rule of one type. "Then the next", which the second reader found empty, is `choose`'s own step: where the declaration does not take the nearest value and the numeral at one type, the next value decides. He also missed what `n SEQV 7` answers. P-173, the entry's first pointer, has it. The four tests of `tests/` stand in `gate/suite-compiled.tsv` under `one`. The examples that left are in P-173.
- **F-444 and the new entry: hold.** The five corrections of the old text, the checker's set, `forwardToMember` and the three cases hold in the code. Two statements do not, and nothing in the folder settles them.
  - **The new entry says less than its sources, and can be read wrongly.** "Calls the wider function" leaves out what the wider function's method is: the component's dispatch method over its own declarations (P-182; the comment of `CodeGen.apiDeclarationAbove`; `reviews/export-rule-616-dispatch-way-2026-12-07.md`, answers 2 and 3). The old entry had the dispatch method and the cover side by side, and the split parted them. The second reader asked what happens where the component declares the narrower function too. One of his two readings was that it never runs from outside. It does run. In a class compiled today against the one library, `println("REACHED")` names `println(Any)`, and that method of the library's class tests for a `String` and calls `println(String)`. Whoever believed the wrong reading would take such a function for dead code, or would not write one for speed.
  - **F-444 says more than the code.** "Left out is a declaration that a call of another member's own method already reaches", and "Where the chosen declaration's own method reaches every other, the call is compiled as a direct call of that method". `reachedOverloadings` leaves out only what it adds, and keeps the checker's set whole (`applicable ++ below.filterNot(leftOut)`). In `CallerOverloadArm`, which the entry names as a test, one api declares both members. By the entry that call would be direct. The compiled class of its twin `CallerOverloadArmCovered` has an overload method over the two, and calls it. The old text, "keeps its direct call", did not claim this.
  - Smaller: "A call reaches only the members of its own number of parameters" has two readings, which differ at `f(1, 2)` for a chosen `f(x: Any)`. The chosen declaration's number counts (`CodeGen.rewrittenSet`).

**What the second cold reader still raises** on the applied entries is a term or a small point of wording that changes no action. `AnyIntegral` came into `concepts.md`; the others were there.

**Removals.** One claim goes whole, F-443's C9 (R-995). Three are cut to a pointer: F-592's C4 to F-594, which has the refusal of the modifier on an object's parameter, and F-599's C3 and C7 to P-173. No live line cites an entry for what left it, but for the two in `final-repoint.md`. No word that says whose a decision is was cut: R-1432 in F-443, P-62 in F-592, and P-173 and the five choices in F-599.

## The scratch run

On a copy at `tmp/judge-rw-calls/` (FACTS, POSITIONS, the ledger and their histories copied at their paths, the rest of the tree linked in; removed afterwards), with `--root`:

- `record.py apply final.apply --by 'the re-sort, chunk calls'`: three lines "rewritten", exit 0. Each stood in the copy's FACTS letter for letter.
- `record.py check`, and with `--base HEAD`: "FACTS.md 523 entries, POSITIONS.md 136 entries; 0 failures", with the reports that `main` gives (from 125, section 2, size 2).
- `ledger-clarity/apply.py`: "0 changes". `ledger.py check` gives what it gives on `main`: 1798 rows, 27 of which name a reproducer that is not there, since climb batch 46 renamed tests before its record landing.
- The two mechanical checks on `final.apply`: nothing printed. No line number stands in the three entries.

The files of `main` are unchanged, by `md5sum`.

## Measures

- **Entries:** 4 old, 4 new, of which F-444 stays old.
- **Characters:** 15,106 old, 13,807 new. **Openings:** 828 old, 665 new.
- **Claims** (57 in `plan.md`): kept 32, some corrected or shortened; moved 0; cut to a pointer 3; sent to a row 0; kept for a receiver's chunk 0; removed 1; held 21 (F-444's).
- **Rows:** 0 rewritten, 0 added.
- **Entries over 600 characters:** 4 old, 4 new.
- **Tokens that the writer stream wrote:** 236,949 (`writer-1.log`) and 39,212 (`writer-2.log`, context 276,161), 276,161 in all.
- **Each entry's length.** "Check" is the checker's table, on the text before the fix round; "New" is the writer's final text. "Bytes" is `wc -c` of the new line with its newline.

| Entry | Old | Check | New | Bytes | Opening old | Opening new |
|---|---|---|---|---|---|---|
| F-443 | 4,038 | 2,001 | 2,385 | 2,386 | 147 | 135 |
| F-592 | 1,707 | 1,679 | 1,717 | 1,718 | 257 | 106 |
| F-599 | 3,109 | 3,142 | 3,453 | 3,454 | 138 | 138 |
| F-444, held | 6,252 | 5,157 | 5,622 | 5,623 | 286 | 201 |
| new, from F-444, held | none | 1,959 | 2,097 | 2,098 | none | 107 |

## For the coordinator

- **F-443 and climb batch 46.** Rung M's draft asks for R-1464, R-1688, R-1729, R-1740 and R-1741 to leave the list "with their places in 'Evidence' and 'Detail'" (`record.md` on `wip/rung-one-plan-of-a-class`). In the new text they stand in the group "Another value, without an error" and the sentence after it. The sentence "The rows of R-1464, R-1688 and R-1729 show runs against the compiler's prelude, ..." goes whole with them.
- **F-444.** It is best settled in the batch's record landing, which changes the entry anyway: R-1675 is repaired, and `coveredApiGenericCallTarget` is gone from the code. `queue.md` has the sentences. Until the split lands, the first two lines of `concepts.md`, "For the skill writer", wait: FACTS does not yet say "declares or imports".
- **Runs to give out** (`proposals.md`, "For a worker to run"): the three cases that are read in the code and shown by no run. They do not depend on the hold.

## For the chunks that follow

No claim of this chunk waits for another chunk, and none came in from one. For the applier: `final-repoint.md`, one line of PLAN and one pointer in F-34. The writer had put R-1562 and R-1792 into F-34. The judge cuts the pointer instead, since climb batch 46 repairs the first and makes the second a refusal of the code generator.
