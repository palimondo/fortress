<!-- The judge's verdict on each of the six entries of the clarity workflow's chunk "classes" (re-sort mode) and on the entry split off F-646, 2026-12-25, after the second cold read, with the source checked; the scratch run of the final files; the chunk's measures; and the lines for the coordinator. 6 apply, 0 hold. -->

# Chunk "classes": judgement

Read at `c2b0374e03`. The code of climb batch 46 that F-589 and F-537 speak of, `d51a5be512` and `13c2345128`, is on `origin/main`. The six entries stand in FACTS as at the plan's base, `686e65dc2a`. The blocks of `proposals.apply`, the two files of `splits/F-646/` and the lines of `clean.txt` are the same text.

**Verdicts: 6 apply, 0 hold.** I read each point that `check.md` named as a failure in the final text and at its source, as if the wording had no source yet: all are closed. The groups: F-646 with its new entry (`final-splits/F-646/`), F-589 with its one repoint (`final-repoint.md`), and the other four alone. No merge, no removal of an entry, no row. `queue.md` holds no item.

**One condition, on F-589:** it says how the code of climb batch 46 behaves. It goes in while that code stands on `main`. If the batch is taken back, it stays out.

## Each entry

- **F-536: apply.** The seven names, the two types at the join, the answer `Object` and its cause are the report's 3.1. No fall-back with the class's own header is 3.2, and the `VerifyError` and the pass at 51 are 3.3 and 3.5. The sentence on the tree is F-521's, and the class writer looks the class under construction up first (`FortressClassWriter.lookup`). `StackMapJoinJUTest.testJoinWithClassUnderConstruction` holds the answer. The definition of a join is out.
- **F-537: apply.** Both corrections of the old text hold. The comment in `runtimeSystem/ManglingClassWriter.java` says that a join with a stamped name answers `java/lang/Object` unless a writer has begun that class, and that an exact answer would have the verifier load both classes. That no program needs more, and what kind of code would, is `perf-probes/facts-fields/REPORT.md`, section 4. The answers and the four costs, which P-200 takes from the entry, stand (`perf-probes/frames-probe/REPORT.md`, 4.2 and 4.3). The second reader missed two of the four costs for the tree's registry. That is F-521's subject and changes no action here.
- **F-538: apply.** 70, 61, 72 and 66 % and "less than one point" are `perf-probes/names/REPORT.md`, 4.4; the times are 4.5, and the Java code that names classes by their text is 4.6. The share in the stamped classes of the second program follows from 4.4's two figures (about 81 %). The table stands in the conditional, so the second reader took it for not built, which is right.
- **F-646, split: apply, with its new entry.** `read`, `ofClass`, `spell` and the comma are in `CompiledName`; which spelling the two methods of `Naming` take is in their comments. `forwardToMember` and `forwardToPrincipal` still mangle first, and `ManglingMethodVisitor.visitTypeInsn` tests a union's first characters. The claim on `coveredApiCallTarget` was wrong and is out. R-1750 is open.
- **The new entry, from F-646: apply.** The choice is the class loader's now. `getMethodName` replaces every word that its map holds, and `Instantiater` and `MethodInstantiater` ask `oprs` for a method's name. The JVM field's name goes through the map of all parameters in `visitField` and `visitFieldInsn`. `getStaticOwner` leaves a name of one word. `CompiledName.appendTo` and `getMethodName` leave a schema. The deaths are sections 1 and 9 of the rung's report. "Every parameter" covers the `bool` that the second reader missed: the map asks for no kind.
- **F-589: apply.** Read against `GraphRepository` (`load`, `fingerprint`, `treeFingerprint`, `codeFingerprint`, `keep`), `ComponentCode`, `StoreSweep`, `ProgramParts`, `NativeWrappers.fits`, `ForeignJava.helpersNamedIn`, `Shell.settings` and `ProjectProperties`. The plan asked for the text of the base. But the code has moved, and by the gate "True" the entry follows it. The text that FACTS holds now is false on `main` in two places, the run that "judges nothing" and the frames that no fingerprint covers. The new one is not. The second reader's gaps (what fits, what a fact is) are answered in the report's section 3 and in F-630, both named in the entry, and he drew the right consequence from each limit.
- **F-634: apply.** The figures, what they leave out and the shares are `perf-probes/rational-compile/REPORT.md`, 8.5; "several times" is 8.1. That the patches landed with repairs is the rung's report, sections 1 and 3. That the entry gives no consequence is right: the target is P-212's.

**What the second cold reader still raises** is a term or a small point of wording that changes no action. I added four terms to `concepts.md`: the registry, a union at the JVM, the name of an overloaded set, and a fact that a component publishes.

**Removals.** Five claims go whole, and all pass the test: F-536's C5 (one day's count of stamped classes), C6 (P-200 holds both counts) and C8 (what was not run at 51, overtaken by version 69); F-646's C7 (F-18 owns how an instance is made); F-634's C6 (the whole compile's time, where P-212 speaks of the checker's own work). The rule of work in F-589's C9 and C13 is the skill's (`references/build-and-caches.md`, line 57). No word that says whose a decision is was cut: P-194 and P-200 stand in F-538 and F-537.

**Added sentences.** Each that `check.md` and `proposals.md` list changes a decision and holds at its source: the harm of the missing answer (F-537), the further coding of names (F-538), the comma and the spelling that each method takes (F-646), the second map and the field's name (the new entry), why a jar's content and the wrappers are checked (F-589), and what the times leave out (F-634).

## The scratch run

On a copy at `tmp/judge-classes/` (FACTS, POSITIONS, the ledger and their histories copied at their paths, the rest of the tree linked in; removed afterwards), with `--root`:

- `record.py apply final.apply --by 'the re-sort, chunk classes'`: five lines "rewritten", exit 0.
- `record.py split F-646` with `final-splits/F-646/`: the dry run lists 65 places, all `keep`; then "F-664 new; 0 pointers repointed, 65 kept", exit 0. The number is what this copy gave. If another chunk lands first, it is a higher one.
- `record.py check`, and with `--base HEAD`: "FACTS.md 524 entries, POSITIONS.md 136 entries; 0 failures", with the reports that `main` gives (from 125, section 2, size 2).
- `ledger-clarity/apply.py`: "0 changes"; the chunk has no `final.rewrite` and no `final.add`.
- The two mechanical checks on `final.apply` and `final-splits/`: nothing printed. No line number stands in them.
- Each of the seven lines of `clean.txt` stood in the copy's FACTS letter for letter. `md5sum` shows the six files of `main` unchanged.

## Measures

- **Entries:** 6 old, 7 new.
- **Characters:** 13,083 old, 14,385 new. **Openings:** 959 old, 1,037 new.
- **Claims** (68 in `plan.md`): kept 59, some corrected or shortened; moved 4 (F-646's C8 to C11, to the new entry); sent to a row 0; kept for a receiver's chunk 0; removed 5; held 0.
- **Rows:** 0 rewritten, 0 added.
- **Entries over 600 characters:** 6 old, 7 new.
- **Tokens that the writer stream wrote:** 271,135 (`writer-1.log`) and 72,375 (`writer-2.log`, context 343,510), 343,510 in all.
- **Each entry's length.** "Check" is the checker's table, on the text before the fix round; "New" is the final text. "Bytes" is `wc -c` of the new line with its newline.

| Entry | Old | Check | New | Bytes | Opening old | Opening new |
|---|---|---|---|---|---|---|
| F-536 | 2,302 | 1,479 | 1,522 | 1,523 | 225 | 222 |
| F-537 | 1,615 | 1,795 | 2,109 | 2,110 | 175 | 174 |
| F-538 | 2,170 | 1,687 | 1,884 | 1,885 | 157 | 149 |
| F-646 | 2,557 | 1,669 | 1,911 | 1,916 | 81 | 81 |
| new, from F-646 | none | 1,351 | 1,656 | 1,661 | none | 172 |
| F-589 | 3,614 | 3,563 | 4,130 | 4,131 | 189 | 125 |
| F-634 | 825 | 1,161 | 1,173 | 1,174 | 132 | 114 |
| Total | 13,083 | 12,705 | 14,385 | 14,400 | 959 | 1,037 |

## For the coordinator

- **What this run found that the record landings had left:** five claims wrong or beyond their source, listed with their grounds in `assessment.md`, "Five findings of substance" (F-537 twice, F-646, F-538, F-536). The final texts settle all five.
- **F-589 and climb batch 46's record.** That record will write F-589 too, by `perf-probes/facts-fields/REPORT.md`, section 8. This text holds what that section asks for on F-589, but for the names of the two new files beside a jar and a wrapper, which are the report's. The section does not name the helper classes in the hash; this text does. So the record compares and need not write it anew.
- **F-521 is out of step with F-537 until that record.** It still says that a stamped name's header comes from its template through `Instantiater`, and it names the old path of the class writer. When it is corrected, it is the place for the words that F-537 leaves out: that `java/lang/Object` for two stamped classes is an exception to P-200, a worker's choice that the curator was told of (`CLIMB-BATCH-46.md`, "Decided without you", item 3), and its price if turned round, 65 to 190 ms at each start.
- **P-212's last words,** "(F-634 gives what it takes now)": the entry gives what it took with the patches, before their repairs. "(F-634 gives what it took with the kept answers)" would be right.
- **`explorations/representation-design/00-rungs.md:52`** cites F-538 for "48 % of the one library's class-file bytes" and a spelling that takes the names to "about an eighth". F-538 has 70 % and 61 %, and had them before this run.
- **`explorations/coordinator/pages/arrays-in-fortress.html:1905` and `:1974`** cite F-536 for a fix that is "measured and not landed" and waits for him. It has landed, and version 69 with it (P-199, P-200, F-521). The 78 lines and `testQuick` at 51, which line 1905 takes from F-536, stand in the frames probe's report, 3.5.

## For the chunks that follow

- Claims kept in a giver for another chunk, and claims of a giver outside the chunk: none.
- Homes that depart from the plan: F-646's C8 to C11, which get an entry of their own, since F-646's opening does not lead to what the loader replaces.
- For the applier: `final-repoint.md`, one line, with F-589: `sources.md:2591`, the words on F-589's limits, unless batch 46's record writes that line first.
