<!-- The record-landing checker's verdict on the first round of climb batch 36b's two writers (worktree at dcd3f310e): each change of owed.md, pass or each failure with its class, passage, source and correction, then the failures of mech-1.md. -->

# The check of climb batch 36b's record-landing, round 1

Read: `owed.md`, `entries-report.md`, `routing-report.md`, `mech-1.md`, `record.apply` through `git diff dcd3f310e -- explorations/` (word diff of FACTS, POSITIONS, the queue and PLAN; PLAN-history's lead lines only), the rows through `ledger.py show`, and the sources named below in the worktree.

## The entries that the batch added or changed

**C1, F-53.** Pass. Kept as the commit stage wrote it; no sentence past 600.

**C2, F-240.** Pass. Figures kept; the count stage beside step 7 goes to the coordinator, as owed says.

**C3, F-324.** Pass. The cut line numbers are in its new pointer's home: `compile-ladder/rung-as-rr64-getter/REPORT.md`, "What changed and why", lists `FortressLibrary.fsi:321`, `:585`, `:657`, `:521`, `:727`, `:412` and `FortressBuiltin.fsi:65`, `:131`. The three `AsFloat` test names stay.

**C4, F-336.** Pass. The field `ONLY` gets its source: `rung-one-library-run-time-names/REPORT.md`, "What changed and why", item 3, which names the field and `Utility.java:40-56`.

**C5, F-353.** Pass.

**C6, F-396.** Pass.

**C7, F-396.** Pass. Rows 1149 and 1151 join the list, each with a few words that match its row's claim (`ledger.py show 1149`, `1151`). The departures sentence is now 682 characters. `entries-report.md` keeps it by question 1 ("a program that meets one fails").

**C8, F-401.** Pass. `Evaluator.java:229-231` is cited.

**C9, F-403.** Pass.

**C10, F-410.** Pass. The Detail names `SKEPTIC.md`, "Finding, and its fix (settled)", for when `FException` takes the report's text. That is the skeptic's form, as owed asks.

**C11, F-410 split into F-336.** Fail.
- fidelity. The moved claim loses its condition. F-410's old title said "a helper's raise of an object *without value parameters*, under either library, is the object itself". F-336 now reads "An exception object without that constructor, under either library, as `IntegerOverflow` or the one library's `IOFailure` and `FileNotFoundException`, is the object itself, the class's field `ONLY`". "without value parameters" is gone. The code gives the object itself only for an object without value parameters: `Utility.singletonException` reads `ONLY` or calls the constructor without parameters (`compiler/runtimeValues/Utility.java:40-56`; its comment: "The exception object of the class c without value parameters"). F-410's new pointer also names a claim in words that F-336 does not hold: "F-336 gives a helper's raise of an object without value parameters". Correction: in F-336 write "An exception object without value parameters and without that constructor, under either library, as ..., is the object itself, the class's field `ONLY`". The rest of the split stands. F-336 has both tests. F-410 drops the claim and its two tests. No other pointer means the moved claim by F-410 (`facts-extract.sh 'F-410+'`: F-336, F-353; F-353 is about the `asString` bridge).

**C12, F-411.** Pass. The form becomes a pointer to F-403, and "a default that the curator has not decided" stays (C49). The status that was cut, "waits for the curator", is held by PLAN.md:804 (E.skeptic.3).

## Entries that the landing made false or left stale

**C13, F-323.** Pass. `self^(c.asRR64)` is at `Library/FortressLibrary.fss:514-518`.

**C14, F-311.** Pass.

**C15, F-151.** Pass. "save at `RR64`" is what the code holds: `FortressLibrary.fss:2893-2899` write `SQRT squaredNorm(me).asRR64`, and `:2900` (`RR64`) has no getter. It says no more than its ground.

**C16, F-168.** Pass.

**C17, F-109.** Pass. `expTest.fss:22` writes `(1/256).asRR64`. `CompilerBuiltin.fsi:268` and `:327` declare `asRR64()`. `suite-compiled.tsv:39` and `:231` list both files under `one`. "against its prelude" in the title keeps the title true beside the step-7 sentence.

**C18, F-299.** Pass. **C19, F-308.** Pass. **C20, F-310.** Pass. **C21, F-313.** Pass.

**C22, F-345.** Pass. `numbers.tex:70-71` says "no conversion into \EXP{\mathbb{R}64}".

**C23, F-342.** Pass. The getter case goes into F-342 in one sentence, with `tests/expTest.fss:22`, by P-173's list.

**C24, P-165.** Pass. `traits.tex:430` becomes `:431`, and `Specification-1.0-frozen/basic/traits.tex:431` is "A getter method must not throw any checked exception.". The decision, where it applies and what it requires are unchanged: the report quotes each, before and after, as the same. The history block is in POSITIONS-history.

**C25 to C30.** Pass (weight none).

## The gap ledger

**C31, row 579.** Pass. The claim is back to `Integral`'s api, the brackets and `round` of a `ZZ32`. The numeral's and the `RR64`'s `round` go to row 1000. It closes no row.

**C32, row 1000.** Pass. The claim adds the refusal of `round` of an `RR64` and of a radix-point numeral. The reproducer is `XXXOneLibraryRoundNumeral.test`, with the message 'QQ->ZZ; RR32->ZZ64'.

**C33, row 1150.** Pass. Owed asks for `NEGATIVE-VERIFIED`, citing `source-code.tex`; both are done. The notes give the program and its output. The `XXX` test is named as left, with its reason (the record writes no test), in `entries-report.md`, "For the coordinator". The class goes to `checker`; the report lists this under "Decisions not taken".

**C34, row 237.** Pass. It is now walk's departure from the No Duplicates Rule, with `source-code.tex:257-259` and `overloading.tex:548-549`.

**C35, row 1151.** Pass. `NEGATIVE-VERIFIED` for the `RR64` case, by P-173. The `QQ[3]` case is named as the open part. The `XXX` test is left, with its reason.

**C36, new row (row 1152).** Fail.
- fidelity. Row 1152 has status `NEGATIVE-VERIFIED` but its notes say "By reading; no program has run it." and "The specification does not say how a `QQ` rounds". The template defines `NEGATIVE-VERIFIED` as "the specification settles it and the reproducer confirms it" (`fortress-gap-ledger.md:14`), and here neither holds. `NEGATIVE-BOUNDED` also needs "the failure reproduces" (`:15`). Correction: if a run is allowed, convert one rational whose numerator and denominator both pass 2^1024 once under walk, put the command and its output in the notes, and set `NEGATIVE-BOUNDED`. Otherwise set `CONTESTED`, with notes saying that the defect stands on the team's note and on reading alone, unreproduced.
- fidelity. The spec citation `basic-lib/numbers.tex`, "Rational Numbers" contradicts the row's own notes ("does not say how a `QQ` rounds"). The template asks for `silent` where the specification does not say (`fortress-gap-ledger.md:21`). Correction: spec citation `silent`.

**C37.** Pass (weight none).

## PLAN

**C38, PLAN.md:9.** Pass.

**C39, PLAN.md:10.** Pass. `c1e4e30855`, the gate on `3815c21612`, and the 36b review first among the paths' differences.

**C40, PLAN.md:11.** Pass.

**C41, PLAN.md:13.** Pass. "his go of 17:0x UTC that day" is his go of 2026-11-29, for this run and the next batch: the review, line 428, quotes "The second batch, second run of the last batch, and the next one".

**C42, PLAN.md, the new line for climb batch 36b.** Fail.
- coverage. The line names the new row only as "the row for `QQ`'s getter `asRR64`". The row now exists as row 1152 (`mech-1.md`, "ledger.py add": "row 1152"). PLAN-history's lead does the same for C47 ("now the ledger row for `QQ`'s getter `asRR64`"). Correction: write "row 1152, `QQ`'s getter `asRR64`, ..." on the new line, and "now row 1152" in the lead's line for F.worker.2.

**C43, PLAN.md:61.** Pass.

**C44, PLAN.md:60.** Fail.
- fidelity. "(rows 1101 to 1103, 1110, 1111 and 1121, and P-165's getter, which it built, `c1e4e30855`)": "which it built" reads as the getter's alone. The ground is that run 2 built all of them: rows.md closes the six rows `FIXED`, and owed asks for "a few words that run 2 built them". Correction: "(rows 1101 to 1103, 1110, 1111 and 1121, and P-165's getter; it built them all, `c1e4e30855`)".

**C45 to C54.** Pass. Each move has its reason in PLAN-history's lead:
- C45: built, by `8b4f8167fa` and `e22f1d8516`.
- C46 and C49: not consequential, closed as landed, named in the landing's one line.
- C47: a defect by the team's note, homed in the new row.
- C48: stale by P-173, a decision of his. It is not his word on this item, and the item goes to no "answered" group.
- C50: settled by the specification's text, rows 1150 and 237.
- C51 and C52: routed work, onto the new line.
- C53: written by C24.
- C54: the group's heading and lead go with its items.

No item is moved to (a), and no default is invented.

**C55 to C58.** Pass (weight none). The two LOOK lines of `plan-moves.py`, PLAN.md:100 (item 91) and PLAN.md:244 (`40302280cd`), each have their reason in `owed.md`: C55 and C56.

## The review queue and INDEX

**C59, item 617.** Pass.

**C60, item 384.** Pass.

**C61 to C63.** Pass (weight none).

## The failures of mech-1.md

- words-subset.py, the POSITIONS line, exit 1 (information): "P-165: adds 431`". This is C24's owed change of the citation's number. P-165 is not cut-only, so this is not a failure.
- queue-check.py, FAIL: "How batches run" (b) counts 4 and holds 3. Neither writer caused it; it was already in the tree at AT. Commit `f0a9679df2` (item 622 decided) took out item 622's heading line but left its "Home" and "Needed by" lines (now `review-queue.md:780-781`) and left the section's count. `23d4c2eed7` then took out item 630 and set the count from (5) to (4). The routing writer changed only lines 867 and 1009. It belongs to no change of `owed.md`. Correction, for the coordinator: delete the two orphan lines and set the heading to "How batches run (3)".
- lengths.py (reported, not failing): ten entries over 600 grew. Each growth is owed text (C7, C11, C15, C23 and the renames). Only F-396's departures sentence passes 600, and C7 keeps it.
