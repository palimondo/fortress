<!-- The judgement of the re-sort's chunk "bench" of FACTS (F-511, F-526, F-527, F-528, F-529, F-520, F-534), 2026-12-25: the verdict on each entry after the second cold read, with the source checked; all 7 apply (5 lines, 2 merges); the trial on a scratch copy, the measures, and what waits on the applier. -->

# Chunk "bench": judgement

Base: the seven lines of FACTS are the same at `08c51ab680`, the plan's commit, and at `7431e18c23`, `main`'s head now. "The JVM note" is `reviews/jvm-benchmarking-method-2026-12-14.md`, "the Swift note" `reviews/swift-benchmarking-method-2026-12-14.md`, "the CC64 report" `cc64-stress/REPORT.md`, "the Valhalla report" `perf-probes/valhalla-ea/REPORT.md`, "the read-bit report" `perf-probes/readbit-cost/REPORT.md`. No Fortress program was run.

**Verdicts: 7 apply, 0 hold.** `final.apply` is `proposals.apply` whole: F-511, F-526, F-528, F-520 and F-534 rewritten, F-527 merged into F-526, F-529 into F-528.

## The groups

- **G1, applied together: F-511, F-526, F-527, F-528, F-529, F-534.** Claims move between all six, so none could be applied without the others: F-511's scatter and F-527 go to F-526; F-534's ranges of the p10 go to F-526; its claim that the allocation differs between processes, F-529, and F-526's "nothing accumulates" go to F-528.
- **G2, applied alone: F-520.** No claim enters or leaves it.

## Each entry

- **F-511: apply, G1.** Its three failures of the first check are settled. `SUM` over arrays: `CC64MandelbrotStored.fss` has `n <- ns2`, `n <- ns1` and `z <- zs1`, so the arrays summed as generators are the `array1` of `CC64` and the two of counts, as the text says. The statistic: the CC64 report, section 6, "The steady baseline", runs 2 and 3 pooled, passes 0 to 4 dropped. The headers: the baseline's runs are of 2026-12-13 with no flag for them, `fd49387e8b` is of 2026-12-15, 17:36 UTC. C15 to C18 rightly stay, against the plan: they are the condition of the 33.8 ms (the JVM note, 4.3). The second reader's point on another boot is answered by the skill's rule (`fortress-repo`, `references/records.md`), which that reader cites. `oracle.sh` compiles and runs the two programs (its header and its loop); no file under `ProjectFortress/` or `build.xml` names them.
- **F-526: apply, G1.** The four failures are settled. The host: the limit now gives what the guest cannot see and what was not run, not the one as the reason of the other (the JVM note, sections 4.8 and 8). The causes are excluded for the arithmetic form (`g1-fixed`, `pc-arith`, `obs-arith`; sections 3, 4.1, 4.6 and 4.8). The 17 % has its counter and its condition: 49.7 and 58.1 ms, section 3's table. The history note no longer "corrects" the tens of seconds. The steal is rightly narrowed to one run (the Swift note, section 7, "What it is not"). The low quantile: its table of spreads. The p10's ranges, 39 % and 25 %: the Valhalla report, 4.4.
- **F-527: apply, the merge into F-526, G1.** That C2 has the hot code before the first timed sweep holds for the `while` counter only: 4.1 names `orbit` and the closure over `imperative`, from `pc-arith`. The removal of C4 (compilations by on-stack replacement before the first timed sweep) changes no decision. The plan wanted the opening to lead to the late compilations, the assessment did not. The assessment is right: they stand in F-526 as part of its answer on the compiler, and an opening that named them would hold a second claim.
- **F-528: apply, G1.** Epsilon's limit now has its condition, a heap that holds all that the forms allocate, and its ground: 50 sweeps of 388 MiB are 18.9 GiB, against 15 GB (the JVM note, 4.6 and section 8). The 13 sweeps are the first timed ones. The ranges in MiB convert right from 437.6 to 507.7 and 345.4 to 409.6 MB, over ten processes with each setting (the Valhalla report, 4.4). That the share depends on the heap rests on 4.6: a collection every 0.5 s in place of every 88 ms, with the one pause that it quotes at 1.8 ms.
- **F-529: apply, the merge into F-528, G1.** The removal of C4 (46.8 against 44.2 ms) changes no decision: F-528 has the collector's share.
- **F-520: apply, G2.** Every figure holds in the read-bit report, sections 4 to 7. The added size, "about a tenth of a step of the pure-Java program", is 9 % in `reviews/uninit-read-peers-2026-12-14.md`, section 8, which marks it as inferred, as the entry does. That Adam's update is the loop that C2 vectorises: `java-baseline/REPORT.md`, section 5. What such a read does today, and that the choice is the curator's: R-1478. "The pure-Java program" and "a step" are terms of the project; I added them to `concepts.md`.
- **F-534: apply, G1.** The false sentence is mended: the runs on JDK 28 EA are now an exception, since that JDK has the headers on by default (the Valhalla report, section 2). The places hold today: `bin/fortress` and `bin/run` put the file's lines before `JAVA_FLAGS`; `build.xml` loads the file and passes it to each of its twelve `<junit>`; the eight launchers and the three unit tests that the note names do not read it. The curator's decision is in the entry's history, block of 2026-12-15 17:36Z. The removal of C3 (JDK 28 EA's lead is mostly the headers) passes: "only with the same setting" decides it.

## Small points that stay

None changes what a worker does, so none holds its entry. They are for whoever next edits these entries.

- F-526, "In the two runs that were compared": they are the baseline's two runs, not the two processes of the 17 %, as the second reader took them. The statement holds for both pairs.
- F-526, the stored form's drift "was not set against a larger heap, the compilations or the scheduling": the JVM note reports no such comparison. For the larger heap it had no run; for the other two it had runs with the logs (`pc-stored`, `obs-stored`) and says nothing of their drift. "Is not reported" would be the exact word. Either way the causes are open for that form.
- F-526 and F-534, "eight processes": the short ones of the Valhalla report, stopped after 150 sweeps. The ten of F-528 are these and two long ones.
- F-528, "with a 4 GB heap": `-Xmx4g`, a maximum; G1 committed less. "6 GB fixed" sets the smallest size as well.
- F-534, "`build.xml` passes it": by reading `bin/fortress_jvm_flags`, so the flag stands in one place.

## Rows and repoints

No row changes: no `proposals.rewrite` and no `proposals.add`, so no `final.rewrite` and no `final.add`. R-1478 names no entry. No `splits/`. `final-repoint.md` holds every line of `repoint.md`; I read each cited line, and its words and number are right today.

## The mechanical checks and the trial

- An opening that holds `R-N`, `P-N` or `F-N`: none printed. A row that names an entry or a decision: no row files.
- `clean.txt`, `proposals.md` and `final.apply` hold the same five lines.
- On a scratch copy of FACTS, POSITIONS, the ledger and their histories, the rest of the tree linked in, with `--root`: `ledger-clarity/apply.py`, "0 changes"; `record.py apply final.apply`, exit 0, the five entries rewritten, "F-527: merged into F-526", "F-529: merged into F-528"; `record.py check --base HEAD`, "FACTS.md 531 entries, POSITIONS.md 136 entries; 0 failures", with the reports that it gave before (121 and 1). No pointer to F-527 or F-529 is left in FACTS or POSITIONS. The copy is deleted, and nothing on `main` was changed.

## Measures

- **Entries:** 7 old, 5 new.
- **Characters:** 16,530 old, 12,842 new. **Openings:** 1,314 old, 695 new.
- **Claims** (81 in `plan.md`): 52 kept in their entry, 26 moved, 0 sent to a row, 0 kept for a receiver's chunk, 3 removed whole (F-527's C4, F-529's C4, F-534's C3). Moved: F-511's C7 to C13 and C21, and F-527's C1 to C3 and C5 to C10, to F-526; F-526's C5, F-529's C1 to C3 and C5 to C8, and F-534's C4, to F-528. Many of the kept and moved claims lost figures, the machine or names that the reports hold.
- **Rows:** 0 rewritten, 0 added.
- **Entries over 600 characters:** 7 old, 5 new.
- **Tokens that the writer stream wrote:** 187,794 (`writer-1.log`) and 66,958 (`writer-2.log`).
- **Each entry's length**, in characters; the last column is `wc -c` of the applied line with its newline:

| Entry | Old | Checker's new | Final | Opening old | Opening final | `wc -c` |
|---|---|---|---|---|---|---|
| F-511 | 4,988 | 2,857 | 3,100 | 231 | 153 | 3,101 |
| F-526 | 2,816 | 2,964 | 3,527 | 166 | 131 | 3,528 |
| F-527 | 1,803 | merged | merged | 169 | | |
| F-528 | 1,589 | 2,179 | 2,352 | 177 | 142 | 2,353 |
| F-529 | 1,273 | merged | merged | 104 | | |
| F-520 | 1,865 | 1,960 | 2,179 | 154 | 128 | 2,180 |
| F-534 | 2,196 | 1,543 | 1,684 | 313 | 141 | 1,685 |

## For the chunks that follow

- Claims kept in a giver for another chunk, and claims of a giver outside the chunk: none.
- Homes that depart from the plan, all inside the chunk: F-511's C15 to C18 stay in F-511; F-534's C4 goes to F-528 and not to the report; F-534's ranges of the p10 go to F-526.
- For the applier, with G1 (`final-repoint.md`): `explorations/coordinator/PLAN.md:161`, the scatter to F-526, "by up to 17 %" in place of the 12 % and the 17 %; `explorations/representation-design/01-table-and-codegen.md:458`, its last "(F-511)", and `:498`, to F-526.
