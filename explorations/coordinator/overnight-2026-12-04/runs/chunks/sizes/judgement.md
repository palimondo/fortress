<!-- The re-sort's chunk "sizes", night of 2026-12-04: the judge's verdict on each of its 25 rewritten entries after the second cold read, with the source checked; each merge, split and move ruled as one group; the scratch run of the final files; the chunk's measures; and the lines for the chunks that follow. 23 apply, 2 hold (F-268 and F-315, one group). -->

# Chunk "sizes": judgement

Base: `main` at `f59dbae34`. FACTS, POSITIONS and the ledger are unchanged since `470e51830`; since the assessor's `a8e937ab8` the chunks integers and comprises have landed, and they changed none of this chunk's entries and none of its five rows (word diffs). They changed F-45, F-48, F-270, F-386 and F-388, which this chunk's lines cite: each pointer still names what the entry holds (F-48: R-406 and R-414; F-270: R-1173; F-45: not built for an `opr` or `nat` parameter; F-386: `app`'s intersection; F-388: the payload class). Read: `proposals.md`, `proposals.apply`, `clean.txt`, `splits/F-315/`, `proposals.rewrite`, `proposals.add`, `repoint.md`, `concepts.md`, `assessment.md`, `check.md`, `cold-read-2.md`, `plan.md` (its head and each entry's claims), `resort.md`, `GOAL.md`; each entry's old line; each row named below; P-40, P-41, P-55, P-85; the code, tests, reports and live citations named below. F-41, F-68 and F-135 are not in this run: the assessor kept them as they stand.

**Verdicts: 23 apply, 2 hold.** Held: F-268 and F-315, one group with the split of F-315 and the new row R-?1 (G5; queue item 1). The new row says more than its sources: it files the refusal of `Bottom`, `Self` or an abbreviated type in an `extends` clause as an implementation gap, `NEGATIVE-VERIFIED`, where the code was only read and the specification says that `BottomType` cannot be written in a program and has no `Self` type.

`final.apply` is every block of `proposals.apply` but F-268's, in its order. `final.rewrite` is every line of `proposals.rewrite`. There is no `final.add` and no `final-splits/`: the one new row and the one split are G5's, held. `final-repoint.md` is `repoint.md` without its `sources.md:1007` line, which is G5's. `concepts.md` gains four terms from the second cold read.

## The groups

- **G1, the cost of a size and the dispatched arm: F-40 merged into F-129; F-129's claim 10 into F-136.** F-129 takes F-40's claims 2 (the built design's load and loops not measured), 3 (the loop bound, scoped to the two unbuilt designs, named), 7 (the 0.9 ns lookup, with its six runs and the 23 ns call) and 8 (no optimization uses a size, by reading, with its ground). F-136's opening now names a dispatcher's generic arms in general, so a reader who looks for an arm with a concrete generic bound finds `NatBoundDisp` and `TypeBoundDisp` there. F-12's pointer to F-40 goes with it (below). Applied.
- **G2, walk's sizes: F-140's claims 4, 8 and 11 into F-20; F-140's claims 5 and 9 to pointers.** F-20 is walk's entry; F-140 keeps the range on both paths and points to F-129 and F-20 for the read of a large size (R-962, contested) and to F-67 for the checker's type. F-74's pointer goes with it (below). Applied.
- **G3, F-342's claim 6 into F-67**, with `KindEnv.getType`, `NatValueZZ32Compiled` and F-342's condition on a numeral coercion's four numbers. F-342 (chunk numerals, held there) keeps the clause until this chunk lands. Applied.
- **G4, the tuple pattern's names: F-384's claims 2, 4 and 5 into F-417, its claim 7 (R-1067) into F-134.** F-417 holds both paths, the compiled one limited to typed names (R-964); F-134's opening, a compiled clause's bound name, leads to R-1067. The repoint `review-queue.md:610` (F-384 to F-417) goes with it. Applied.
- **G5, F-315's split and its claim 6 into F-268, with the new row R-?1 and the repoints of `sources.md:1007`.** Held whole: F-268 cannot take claim 6 without R-?1, and the split's kept line drops claim 6, so no part can land alone. Queue item 1.
- **G6, the rows that name an entry of the chunk:** R-307, R-763, R-764, R-962 and R-1052. Each loses its `F-N` and `P-N` for words; R-962's claim is cut to 297 characters; R-1052's note changes with F-385's claim 4. Applied with their entries.

## Each entry

- **F-18: apply.** The opening holds one claim; way A4 stays, since P-84 and review-queue item 320 cite F-18 for it; `array-design.md` section 9 is where probe 1 is, as the assessor read. The second reader's `[D` and "array decision A" questions change no action; the decision is in `concepts.md`. Checked: old F-18, `assessment.md` F-18, P-84, P-85.
- **F-20: apply, G2.** "They check shapes" is cut: `trait-parameters.tex`, "Nat and Int Parameters", says only that these parameters "are instantiated at runtime with numeric values". The three outcomes of R-962 are its notes' and review-queue item 461's. The return claim cites R-387, whose notes hold walk's switched-off return check (`Simple_fcn.java`, `if (true || t.typeMatch(x))`), where the report's "R-22" is now a duplicate of an unrelated row (`rung-size-range/REPORT.md` section 8). Checked: R-387, R-527, R-962, the report's section 8.
- **F-25: apply.** The check passed it; the five failed and five passed runs stay as the evidence that the atomic run catches the race.
- **F-35: apply.** The census stays (review-queue item 36 cites it); claim 6 is a limit, not a row, since the export checker's comparison is the team's and "Export Statements" is silent (`perf-probes/nat/REPORT.md` section 7, as the assessor read it). The evidence kind is in. The second reader's "reach a name" is P-40's term, added to `concepts.md`.
- **F-36: apply.** Both corrections hold by reading: `FnNameInfo.boundsFor` returns the parameter itself for `KindNat` and `KindInt` and else a type argument, and `InstantiationMap` calls `Naming.foldSize`, so a size written as an operation reaches the class loader. The `bool` case is observed (R-763, R-764). The reader's "which type" is answered by `boundsFor`'s bound and changes no action. Checked: `FnNameInfo.java`, `InstantiationMap.java`, R-763, R-764.
- **F-37: apply.** R-340 stays here against the map: R-340's notes list "a size read in a clause" among the same crash, and F-382's opening is about an arm's undefined name.
- **F-38: apply.** R-410 (FIXED) became a pointer to F-68, which states the rule; the skipped `extends` clause is said with its reason, from `OverloadSet`'s comment. The reader's question on a size parameter's bound is a term, in `concepts.md`.
- **F-40 (merge into F-129): apply, G1.** Claims 2, 3, 7 and 8 stand in F-129; 1, 4, 5 and 6 are removed (below). No live file cites F-40.
- **F-67: apply, G3.** The fix round restored F-342's condition, as F-342 states it ("one of a numeral coercion's four numbers is a `ZZ` where nothing fixes a type"). R-307 is named as the defect it is. "A call that leaves a size unknown is refused", which the second reader read two ways, is the old text's sentence beside its pointer to F-69, and P-40 gives the same rule. Checked: F-342 at the base, R-307, R-406, F-48 at the base.
- **F-69: apply.** Dropping the arm reads as the fault, from R-400's claim. The second reader's `XXX` question is the concept already in `concepts.md`.
- **F-71: apply.** R-1209 is CONTESTED and says so; the opening holds one claim.
- **F-376: apply.** The opening names the principal declaration's static parameter; R-699 has its few words. "Principal declaration" is in `concepts.md`.
- **F-129: apply, G1.** "Apart from the open cases below" is back; the 0.9 ns carries its six runs from −2.2 to 7.0 ns and the call of about 23 ns, as `rung-size-runtime/REPORT.md` section 12 gives them; `makeSize` is written in `visitMethodInsn`'s `natMethod` branch; `compiler/optimization/` holds only `Unbox.java`, which no other source file names. Each open row stands beside the entry that states it. Checked: `MethodInstantiater.visitMethodInsn`, `compiler/optimization/`, the report's section 12.
- **F-134: apply, G4.** "`cast[\ZZ32\](0)` still throws" is cut, false today: R-79 is FIXED, and `compiler_tests/LiteralDefaultCompiled` asserts that `f(3)` at an `Any` parameter is a `ZZ32` and that `shown(7)` at an `Object` parameter takes the `ZZ32` clause; `cast`'s parameter is `x: Any`. R-340 is cut from the pattern's name, which R-498 alone holds. R-1067 came in with its report. Checked: R-79, R-498, R-1067, the test.
- **F-136: apply, G1.** The opening leads to the incoming arm; claim 8's removal holds (the tests `DispatchRenamedArmRungG` and `DispatchZZ32ArmRungG` carry the fixed forms). R-499 is cited twice, for its claim and for the unchecked kinds that its notes hold (`assessment.md`). R-494's stale note is not this chunk's row.
- **F-140: apply, G2.** The opening holds one claim; "It builds P-40, ..., which sets this range" is P-40's "refuses a size beyond `NN32` or `ZZ32`". `NatRtBigSize` is said to compile in-range sizes, not to refuse.
- **F-146: apply.** The check passed it; R-675 is now F-140's, with a pointer.
- **F-222: apply.** The check passed it; the negative exponent stays as its own verdict with R-675.
- **F-382: apply.** R-1064 says "contested"; "a form of the team's own tests" no longer collides with F-71's binding form.
- **F-384: apply, G4.** The kind environment alone stays, with its two tests; the FIXED rows are cut, the tests being the evidence.
- **F-385: apply, G6.** Claim 4 is corrected by reading, and I read it too: in `visitMethodInsn`, an owner whose new name holds `⟦` takes the `xlationForGeneric` branch, which reads the template's translation data (`InstantiatingClassloader.xlationForFunctionOrGeneric`, cached in `stemToXlation`) and loads no class; only a name with no `⟦` reaches `interfaceByClassFile` and its `Class.forName` fallback. The orientation key's own run agrees: a generic object `GLate[\U\]` that lists `Ord[\GLate[\U\]\]` first compiled and ran (`tools/orientation/regression/key.md:486`). No test holds it, as the entry says. R-1052's note changes with it.
- **F-417: apply, G4.** The compiled binding is limited to names written with a type: `TypecaseTupleNamesCompiled` has only typed names and `_: String`, and R-964 refuses `(x, y: ZZ32)` in the code generator. Walk's condition "where the clause has no name" is the report's ("What changed and why", 2). The writer's question is settled: fork W1 is a default of the batch plan, "the defaults of fork W1 of `CLIMB-BATCH-37.md`, 'Forks the batch takes'" (`climb-batch-37b/RECORD.md`, rung W's provenance), not the curator's decision, so "the choice of the rung's brief" stands. "Rung" and "fork" are in `concepts.md`.
- **F-176: apply.** P-55 has its subject; walk's mechanism is R-767's, whose notes hold `IntNat.unifyStaticArg`.
- **F-268: hold, G5.** Its own text is sound (`generateAnyTypeReference` emits the `ONLY` field; the three empty branches fall to the throw at `CodeGen.java`, read), but it cites R-?1, which goes beyond its sources (queue item 1). It keeps its current text. The second reader's conflict with `compiler.md:84` (R-889, FIXED) is the skill's and is listed for the skill writer.
- **F-315: hold, G5.** The split itself is sound: its two subjects change apart, claim 1 is F-268's, and claim 9's "still" was false (F-34 now gives 0 refused). It waits with F-268, since its kept line drops claim 6. It keeps its current text.

Every removal passes the test of "What stays, and what is removed": F-20's 2 (F-129 holds it) and 3 (two pointers that change no walk decision); F-38's 2 (F-68 holds the rule); F-40's 1, 4 and 6 (measures of two designs that were not built, and a loop cost on a private build; F-12 and R-641 hold today's loop costs, and F-129 today's dispatch cost) and 5 (F-301 holds it); F-67's 4 (F-48 and R-406 hold it); F-136's 8 (history of two fixed rows); F-140's 5 (F-67), 9 (F-129 and F-20) and 10 ("contested" carries it); F-146's 7 (F-140 holds R-675); F-384's 6 (a pointer to F-34's measure "since this repair"). The checker searched for live citers of each and found none; my own search of the skills, PLAN, the review queue, POSITIONS and the tools found none either.

## Rows

`final.rewrite` is every line of `proposals.rewrite`. No row names an `F-N` or a `P-N`. Each differs from its row, by word diff, only in what the entry number carried, now in words (R-307: `tests/NatReflectTest.fss` for F-129; R-763: `FnNameInfo.boundsFor` for F-36, and F-129 cut beside `RTTIsize.of`; R-764: F-36 cut beside its line range; R-962: "by the curator's decisions", `tests/NatBigSizeWalk`, and ", at run time," cut), and R-1052 in its note, from F-385's corrected claim, which I read in the code. Lengths with `wc -c` (with the newline), and the claim and notes cells: R-307 820, claim 92, notes 461; R-763 854, 253, 402; R-764 1,001, 236, 556; R-962 1,033, 297, 591; R-1052 599, 151, 256. All under 1,200, 300 and 700. R-214 is `POSITIVE-VERIFIED`, a measurement that F-20 keeps: the coordinator closes it.

Applied entry lines with `wc -c` (bytes, with the newline): F-18 1,605, F-20 1,566, F-25 967, F-35 1,361, F-36 972, F-37 916, F-38 558, F-129 2,382, F-67 1,461, F-69 909, F-71 977, F-376 1,143, F-134 872, F-136 1,823, F-140 1,115, F-146 895, F-222 534, F-382 1,164, F-384 768, F-385 1,352, F-417 1,546, F-176 1,100.

## The scratch run

On a copy at `/home/user/fortress/tmp/judge-sizes/` (FACTS, POSITIONS, the ledger and their histories copied at their paths; the rest of the tree linked in), with `--root`:
- `ledger-clarity/apply.py` on this folder: "row 307: rewritten (817 characters)", 763 (853), 764 (1000), 962 (1032), 1052 (596); "apply.py: 5 changes". The copy's five rows equal `final.rewrite`.
- `record.py apply final.apply --by 'the re-sort, chunk sizes'`: 21 lines "rewritten", "F-40: merged into F-129", "F-129: F-40 merged in, rewritten", "F-40: pointers rewritten in F-12".
- `record.py check` and `record.py check --base HEAD`: "FACTS.md 342 entries, POSITIONS.md 107 entries; 0 failures; reported: from 34, size 2", the same report as `main`'s check (343 entries there). `ledger.py check`: 1,240 rows, "0 fail the template". `ledger.py landing-check 470e51830`: "no finding". The copy's FACTS holds no pointer to F-40.

Nothing on `main` was changed by this run: `git status` shows FACTS, POSITIONS, the ledger and their histories unchanged; the one tracked file modified, `overnight-2026-12-04/tests/pilot-2/apply.sh`, is another run's.

## Measures

- **Entries:** 25 at the base; 24 after (F-40 merged; F-268 and F-315 held unchanged).
- **Characters:** 27,203 become 28,214. **Openings:** 3,946 become 3,133. Python `len` of each line, and of its bold title without the bold marks, old at `main`, new from the scratch copy.
- **Claims** (181 in `plan.md` for the 25): kept 131; moved 12; sent to a row 7; kept for a receiver's chunk 0; removed 14; held 17.
  - Moved: F-40's 2, 3, 7 and 8 (F-129); F-129's 10 (F-136); F-140's 4, 8 and 11 (F-20); F-384's 2, 4 and 5 (F-417) and 7 (F-134).
  - Sent to a row, a bare verdict kept: F-20's 5 and 6 (R-23, R-254); F-129's 12 (R-416's example); F-136's 5 (R-499's example); F-140's 6 (R-675's example); F-417's 3 (R-1164's message); F-176's 9 (R-767's notes).
  - Removed: F-20's 2 and 3, F-38's 2, F-40's 1, 4, 5 and 6, F-67's 4, F-136's 8, F-140's 5, 9 and 10, F-146's 7, F-384's 6.
  - Corrected from their sources while kept: F-36's 2 and 3, F-134's 2 (its false half cut), F-385's 4.
  - Held: F-268's 1 to 6, F-315's 1 to 11.
  - From a giver outside the chunk: F-342's claim 6, placed in F-67.
- **Rows:** 5 rewritten (R-307, R-763, R-764, R-962, R-1052); 0 added (R-?1 held).
- **Entries over 600 characters:** 22 of 25 old; 22 of 24 new (F-36, F-38 and F-222 under before; F-38 and F-222 under after).
- **Tokens that the writer stream wrote:** 268,851 (`writer-1.log`, context 268,851) and 146,361 (`writer-2.log`, context 146,361), 415,212 in all.
- **Each entry's length, old and new, and its opening's.** "Check" is the checker's table in `check.md`, on the text before the fix round; "New" is the final text, from the scratch copy.

| Entry | Old | Check | New | Opening old | Opening new |
|---|---|---|---|---|---|
| F-18 | 1,413 | 1,418 | 1,596 | 222 | 173 |
| F-20 | 942 | 1,402 | 1,563 | 157 | 105 |
| F-25 | 946 | 934 | 966 | 170 | 202 |
| F-35 | 1,166 | 1,181 | 1,360 | 156 | 156 |
| F-36 | 489 | 895 | 971 | 121 | 155 |
| F-37 | 753 | 770 | 911 | 180 | 154 |
| F-38 | 503 | 518 | 557 | 114 | 114 |
| F-40 | 1,856 | merged | merged | 185 | |
| F-67 | 996 | 1,124 | 1,460 | 67 | 78 |
| F-69 | 740 | 749 | 908 | 161 | 161 |
| F-71 | 868 | 972 | 976 | 236 | 234 |
| F-268 | 887 | 916 | 887 (held) | 201 | 201 |
| F-315 | 1,383 | 527 + 813 | 1,383 (held) | 160 | 160 |
| F-376 | 1,163 | 1,119 | 1,142 | 86 | 129 |
| F-129 | 1,785 | 1,996 | 2,379 | 187 | 104 |
| F-134 | 644 | 924 | 869 | 129 | 86 |
| F-136 | 1,703 | 1,743 | 1,822 | 250 | 167 |
| F-140 | 1,721 | 946 | 1,114 | 169 | 95 |
| F-146 | 1,017 | 894 | 894 | 144 | 50 |
| F-222 | 517 | 533 | 533 | 100 | 67 |
| F-382 | 1,101 | 1,123 | 1,163 | 217 | 103 |
| F-384 | 1,321 | 767 | 767 | 190 | 112 |
| F-385 | 1,274 | 1,258 | 1,349 | 105 | 105 |
| F-417 | 849 | 1,177 | 1,545 | 54 | 122 |
| F-176 | 1,166 | 1,044 | 1,099 | 185 | 100 |
| Total | 27,203 | 25,743 | 28,214 | 3,946 | 3,133 |

## For the coordinator

- R-214 is `POSITIVE-VERIFIED`, a measurement that F-20 keeps: close it.
- Queue item 1 holds G5. Its answer decides R-?1 and lets F-315's split and F-268 land as the writer wrote them, or with the refusal kept as a limit and no row. The comprises chunk's queue item 2 asks the general question of a row known by reading; this one adds that the specification does not admit two of the three forms.
- `explorations/coordinator/tools/orientation/regression/key.md:486` restates F-385's old claim 4: "F-385 says, by reading, that a generic object that lists a self-typed trait first may still fail as R-1052 did (R-1052's note)." Once this chunk lands, F-385 and R-1052's note say, by reading, that a generic object's call takes its opcode from the loader's generic translation data without a load, and that no test runs such an object; the key's next sentence, its own run of `GLate`, agrees. The key's maintainer rewrites that clause. `repoint.md` does not list it.

## For the chunks that follow

- **Kept in a giver for a receiver's chunk:** none. No claim of this chunk leaves it.
- **Claims of a giver outside the chunk that now stand in this chunk too:** F-342's claim 6, "A `nat` or `int` parameter read as a value is a `ZZ32`", now in F-67 with `KindEnv.getType`, `NatValueZZ32Compiled` and the condition on a numeral coercion's four numbers. The numerals judge held F-342 at its base text; once this chunk lands, the applier cuts from F-342 that clause only ("A `nat` or `int` parameter read as a value is a `ZZ32`;"), and F-342 keeps the clause on the four numbers and its sources (`numerals/judgement.md`, "Kept for chunk sizes").
- **Claims whose home departs from the map or lies outside the chunk:** F-37's claim 3 (R-340) stays in F-37, not F-382. F-384 splits against the map: its claims 2, 4 and 5 go to F-417 and 7 to F-134. F-40's claim 3 stays, in F-129, against the map's cut; its claims 5 and 6 are removed where the map moved them to F-129. F-18's 7, F-25's 4 and F-35's 5 stay against the map's cut. F-35's claim 6 is a limit, not the map's new row. F-140's claim 11 cites R-387, not the report's R-22. Held: F-315's claim 6 to F-268 and the split (G5).
- **`repoint.md`'s part for the applier**, applied (`final-repoint.md`):
  - F-74 (chunk numerals) cites F-140 for walk's reading of a size as a value, which is now F-20's. The numerals judge merges F-74 into F-341 and removes that sentence ("claim 4 is F-140's whole"), so if numerals lands first there is nothing to repoint; if this chunk lands first, the pointer cites F-20 until then.
  - F-12 (chunk runtime): `record.py merge` rewrote F-12's "(F-40, what a size costs at run time, whose sized loop pays the same check)" to cite F-129 on the scratch copy, and F-129 holds no loop cost. The runtime chunk's F-12 line cuts the pointer; the applier lands that line, or cuts the pointer, whichever chunk lands first.
  - F-342: the cut above.
  - `review-queue.md:610` cites F-417 in place of F-384.
- **Other lines outside the record:** `.claude/skills/fortress-repo/references/sources.md:1193`, which the numerals chunk repoints to F-140 alone for R-962, stays true: F-140 still names R-962, as a pointer to F-129 and F-20. When G5 lands after its answer, `sources.md:1007` takes `repoint.md`'s and `splits/F-315/repoint.md`'s lines, and `sources.md:1023`, which cites F-315 for "a refusal at `Bottom`, `Self` or an abbreviated type", should cite F-268 too: neither repoint file lists it.
- **For the skill writer** (`concepts.md`, "For the skill writer"): `interpreter.md:26` against `NatBigSizeWalk` (R-962's question); `compiler.md:156` on walk and R-964, unread; `compiler.md:84`, false since R-889 is FIXED.
