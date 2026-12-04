<!-- The writer's proposals for the re-sort's chunk "sizes", 2026-12-04: for each entry, where each claim of its old text stands now, by the claim numbers of plan.md, the claims that came in, the departures from the map, the sentences added, the meaning, and the questions; each entry's whole new line is in proposals.apply and clean.txt. -->

# Proposals for the chunk "sizes"

Each entry's whole line is in `proposals.apply`, with its note, and in `clean.txt`. Nothing was run. Each settlement is a bounded read of the code, a test, a row or a report, or comes from `assessment.md`, which I checked where I relied on it. I read `MethodInstantiater.visitMethodInsn`, `CodeGen.generateTypeReference`, `CodeGen.fnDeclCompilableModifiers` and `rung-codegen-walls/REPORT.md` sections 1 and 3 myself.

Files:

- `proposals.apply`: 23 entry lines and one merge, F-40 into F-129.
- `splits/F-315/`: F-315 keeps the `forbid` clause; a new entry takes the `test` and `override` modifiers.
- `proposals.rewrite`: R-307, R-763, R-764, R-962, R-1052, the rows that name an entry of the chunk. Each loses its `F-N` and `P-N`; nothing else changes.
- `proposals.add`: R-?1, the refused `Bottom`, `Self` or abbreviated static argument of an `extends` clause.
- `repoint.md`, `concepts.md`, `clean.txt`.

F-41, F-68 and F-135 are kept as they stand (`assessment.md`). The chunk has no receiver outside it. Its one giver, F-342, keeps its claim 6 until the chunk lands.

Size: the 25 old lines are 27,246 bytes; the 24 new numbered lines and the new entry are 28,246 after the fix round (25,789 after the first round). The fix round adds the conditions, evidence kinds, decision subjects and words that `check.md` asked for.

For the coordinator to close: R-214, POSITIVE-VERIFIED, a measurement that F-20 keeps.

## Departures from the map

- F-37 claim 3 (R-340) stays in F-37, not F-382. F-382 is about an arm's undefined name; a reader who looks for a coerced `typecase` body is not led there. R-340's notes list "a size read in a clause" among the same crash, so it limits F-37's claim.
- F-35 claim 6 is a limit, not a new row. The export checker's comparison is the team's, and "Export Statements" is silent (`assessment.md`).
- F-315 splits: the `forbid` clause and the modifiers change apart. The map gave them one subject.
- F-384 claims 2, 4 and 5 (the compiled binding of a tuple pattern's names) move to F-417, which now holds both paths. Claim 7 (R-1067) moves to F-134, since R-1067 concerns any compiled clause name, alone or in a tuple. The map kept F-384 whole. Its two subjects change apart, and F-417 already pointed to F-384 as its compiled twin.
- F-129 claim 10 goes to F-136, as the map says. F-136's opening was widened to a dispatcher's generic arms, so that it leads a reader to the claim.
- F-40 claim 3 (the loop bound) is kept in F-129, scoped to the designs that were not built. The map cut it. A worker who thinks of bounding a hot loop by a size for speed decides otherwise with it.
- F-40 claim 7 (the 0.9 ns lookup) moves to F-129, as one measurement, with its six runs' spread and the dispatched call of about 23 ns (`rung-size-runtime/REPORT.md` section 12).
- F-40 claims 5 and 6 are removed, where the map moves them to F-129 (see F-40).

## F-18

- Claims 1 and 3 to 6, and 8: stay. Claim 2 (renaming, no `double[]`) left the opening for the body.
- Claim 7 (way A4): stays, against the map's cut. P-84 and review-queue item 320 cite F-18 for it, and it tells whether anything is built for way A4.
- The line range of the stub is cut. The pointer to `array-design.md` now names section 9 for probe 1.
- Meaning: unchanged. "Stamping alone" became "instantiation alone", the same act.

## F-20

- Claim 1: the specification's sentence, that these parameters are instantiated at run time with numeric values, is now the source. "They check shapes" is removed: `trait-parameters.tex` does not say it. Walk's dispatch on sizes (R-254) shows the checking that a reader needs.
- Claim 2: removed; F-129 holds it, read again at `a8e937ab8`.
- Claim 3: removed. It is a pointer to F-67 and F-129, whose openings lead to them, and no decision on walk turns on it.
- Claims 4 to 6: stay. R-23's and R-254's messages are left to their rows.
- Claim 7: the source, now its section's name.
- In from F-140:
  - Claim 4: walk's exact reading of a size, with `NatBigSizeWalk`.
  - Claim 8: R-527. Its sentence that no gated test can tell the stop from a refusal is R-527's own note, so it is left to the row.
  - Claim 11: the `ZZ32`-declared return. It cites R-387, the open row of walk's unchecked return type. The report's "R-22" is now a DUPLICATE of R-551, an unrelated row. Its evidence is a probe (`rung-size-range/REPORT.md` section 8).
- The opening ("Under walk ... a value at run time") leads a reader who looks for walk's sizes to each.
- Meaning: narrowed to walk, which F-20's body already held. The compiled side is F-129's.

## F-25

- Claims 1, 3 and 5: stay. Claim 2 keeps the race and drops "(R-417, fixed)".
- Claim 4 (5 of 5 runs failed, 5 of 5 passed): stays as evidence, against the map's cut. A worker who decides whether the atomic run catches a lost lock needs it.
- Meaning: unchanged.

## F-35

- Claims 1 to 4: stay; the line number is cut.
- Claim 5 (the census): stays, against the map's cut. Review-queue item 36 cites F-35 for the census's 25 and the missed `subarray`.
- Claim 6: stays as a limit, worded as what a component must do. `equalListStaticParams` is named for the search.
- Meaning: unchanged.

## F-36

- Claim 1: stays.
- Claim 2: corrected. The `bool` case is observed (R-763, R-764), not latent, and the checker refuses to infer `bool`, `dim` and `unit` arguments, not the parameters by name (F-67, R-307). `dim`, `unit` and `opr` stay a limit by reading.
- Claim 3: corrected. The class loader also folds a size written as an operation (`InstantiationMap` calls `Naming.foldSize`), so "only a literal size reaches the class loader" was beyond the code.
- Meaning: changed in claims 2 and 3, from their sources above.

## F-37

- Claims 1, 2 and 4: stay; the example left the opening.
- Claim 3: stays (Departures).
- Meaning: unchanged.

## F-38

- Claims 1, 3 and 4: stay; the line range is cut.
- Claim 2: now a pointer to F-68, which owns the return-type rule. R-410 is FIXED.
- Meaning: unchanged.

## F-40, merged into F-129

- Claim 1 (two unbuilt designs cost a few kilobytes and nothing in a hot loop): removed. A worker decides on the built design, and F-129 says its costs are not measured.
- Claim 2: in F-129, "The load size and the loop costs of this design are not measured".
- Claim 3: in F-129, scoped to the unbuilt designs (Departures).
- Claim 4 (31 ns per element): removed. It was measured on a private build that did not land. Today's loop costs are in F-12, R-641, F-11 and F-358. F-12's pointer to F-40 for it is cut (`repoint.md`).
- Claim 5: removed; F-301 holds it word for word.
- Claim 6 (4 to 20 ns per dispatched call, on the unbuilt designs): removed. F-129 now gives the built dispatcher's lookup with its context, a dispatched call of about 23 ns. A worker who weighs dispatch on a size in a hot loop decides on that measure of today's code, not on the unbuilt designs.
- Claim 7: in F-129, as one measurement.
- Claim 8: in F-129, by reading at `a8e937ab8`, with the ground: `compiler/optimization/` holds only `Unbox.java`, which no compiler code calls.
- No live file cites F-40.

## F-67

- Claims 1, 2, 5 and 6: stay.
- Claim 3: now cites R-307, which holds the refusal as a defect, with its words "at the declaration's parameter rather than the call".
- Claim 4: now a pointer to F-48, which states the `Flag` example and R-406.
- The status words "open, a part of P-40 still to build" are cut. R-406 is NEGATIVE-VERIFIED, and P-40 says what is still to build.
- In from F-342: claim 6, a size parameter read as a value is a `ZZ32`. It comes with `KindEnv.getType` and `NatValueZZ32Compiled`, the only test of the nine that checks it. F-67's opening, the checker on sizes, leads a reader to it.
- Meaning: unchanged, apart from the incoming claim.

## F-69

- Claims 1 to 5: stay; the word "open" is cut twice.
- Meaning: unchanged.

## F-71

- Claims 1 to 5: stay. The opening is one claim, which names the three forms.
- R-1209 now says "contested". Without the word, a worker would take the refusal of the binding form for a defect to repair.
- `typecase.tex:15` became its section.
- Meaning: unchanged.

## F-268

- Claims 1 to 6: stay. The opening names an `extends` clause's static arguments, and the nested crash left it.
- R-1158's message is left to the row.
- In from F-315: claim 6, `Bottom`, `Self` or an abbreviated type refused. It cites R-?1, a new row: by reading `CodeGen.generateTypeReference`, the three branches are empty and fall to the `CompilerError`. No team comment calls it a rule. No source shows whether the checker accepts the clause. Its evidence is `rung-codegen-walls/REPORT.md` section 1, which F-268 cites.
- The copy of F-315's claim 10 adds nothing: of its four tests, only `ExtendsGenericAtAnyCompiled.test` serves F-268, which already names it.
- Meaning: unchanged, apart from the incoming claim.

## F-315, split

- `kept.md`: claims 2 and 3, with `ForbidClauseCompiled.test`, `XXXFinallyOnEscape.test`, report sections 1 and 2, and the batch-25 review's split 4.
- `new-1.md`: claims 4, 5, 7 and 8, with `TestModifierCompiled.test`, report sections 1, 2 and 5, and the review's split 3. The line range of `fnDeclCompilableModifiers` is cut (it is at `CodeGen.java:3469` today).
- Claim 1: removed; F-268's claim 1 states the same emission.
- Claim 6: moved to F-268.
- Claim 8: "which a varargs call stopped" is history and is cut.
- Claim 9 ("F-34 gives what the code generator still refuses") was false in its "still": F-34 now gives 0 refused. Its substance, that the library compiles whole, is in the new entry's sentence on `stringifyChars`. In the `forbid` entry it changes no decision.
- Claim 10: split by the claims that each test serves.
- Claim 11: split the same way.
- Meaning: unchanged.

## F-376

- Claims 1 to 7: stay. The opening now names the principal declaration's static parameter, since "to its own range" read as the arm's.
- Meaning: unchanged.

## F-129

- Claims 1, 2 and 4: stay, with one claim in the opening.
- Claim 3: stays.
- Claim 5: now says "contested (R-962)". The line range became `visitMethodInsn`, the method that writes `makeSize`.
- Claim 6: stays.
- Claim 7: its first half stays; its second half is a bare verdict beside F-270, which states it with its test.
- Claim 8: stays.
- Claim 9: now beside F-183, which states R-408.
- Claim 10: moved to F-136.
- Claim 11: now beside F-48, which states R-414.
- Claim 12: now beside F-155, which states R-416. Its example is left to the row.
- Claim 13: stays, with section 12 added for the measure that came from F-40.
- In from F-40: see F-40.
- Meaning: unchanged, apart from F-40's claims.

## F-134

- Claims 1, 2, 4 and 6: stay; the cast left the opening.
- Claim 3: now cites R-498 alone. R-340's claim and notes do not hold a pattern's bound name. `Leaf(i)` stays, so that a reader does not read it against F-417's tuple names.
- Claim 5: stays as a limit (not tested), no row.
- Claim 7: stays.
- In from F-384: claim 7 (R-1067), with its report. F-134's opening, a compiled clause's bound name, leads a reader to it.
- Meaning: changed by the cut of the false `cast[\ZZ32\](0)` sentence (the fix round, above), and by the incoming claim.

## F-136

- Claims 1 to 7, 9 and 10: stay.
- The opening names a dispatcher's generic arms. The limit left the opening.
- R-499's example is left to the row. Claim 4 now cites R-499, whose notes hold it.
- Claim 8: removed. Claim 1's call by position and the `Dispatch*ArmRungG` tests carry the two fixed forms: `DispatchRenamedArmRungG` for R-493 and `DispatchZZ32ArmRungG` for R-494.
- In from F-129: claim 10, the arm with a concrete generic bound, with `NatBoundDisp` and `TypeBoundDisp`.
- R-494's note that "the two spellings ... remain" disagrees with claim 7 and F-388. That row is not this chunk's to write (`assessment.md`).
- Meaning: unchanged, apart from the incoming claim.

## F-140

- Claims 1, 2, 3, 5, 7 and 12: stay. Claim 5 now points to F-67, which takes F-342's claim.
- Claim 6: stays as the owner's bare verdict with R-675; the row's example is left to its notes.
- Claim 7: `NatBigSizeWalk` left with claim 4.
- Claims 4, 8 and 11: moved to F-20.
- Claim 9: now a pointer to F-129 and F-20, "contested (R-962)".
- Claim 10: removed. "No decision says where such a size is refused" is what "contested" says.
- R-527's message is left to the row.
- Meaning: unchanged.

## F-146

- Claims 1 to 6, 8 and 9: stay; the comparison left the opening.
- Claim 7: now a pointer to F-140, which owns R-675.
- Meaning: unchanged.

## F-222

- Claims 1 to 3, 5 and 6: stay; the negative exponent left the opening.
- Claim 4: points to F-140 for the unchecked size. The negative exponent stays as F-222's bare verdict with R-675. R-675's notes do not name it; they give a power that the loader cannot compute.
- Meaning: unchanged.

## F-382

- Claims 1 to 8: stay; the opening keeps claim 1.
- R-1064 now says "contested", for the same reason as F-71.
- The claims were read against `TypeDisambiguator.forTypecaseClause` and `typeToPatternBinding` (`assessment.md`).
- Meaning: unchanged.

## F-384

- Claims 1, 3, 8 and 9: stay. The FIXED rows R-812, R-822 and R-1066 are cut; the tests are the evidence.
- Claims 2, 4 and 5: moved to F-417, with `TypecaseTupleNamesCompiled.test` and the report.
- Claim 6: removed. A pointer to F-34's measure "since this repair" changes no decision on the kind environment, and F-34's opening leads to it.
- Claim 7: moved to F-134.
- Meaning: unchanged.

## F-385

- Claims 1, 3, 5 and 6: stay.
- Claim 2: "(R-1052, fixed)" is cut; the test is the evidence.
- Claim 4: corrected by reading in the fix round (the fix round, above).
- The skill's sentence (`revival-changes.md:41`) is true: no test covers the generic object. Nothing goes to the skill writer.
- Meaning: changed in claim 4, from the code.

## F-417

- Claims 1 to 6: stay. R-1164's message is left to the row.
- In from F-384: claims 2, 4 and 5. The opening now says "on both paths", and the walk-only parts say "under walk".
- Meaning: widened to the compiled path by F-384's claims, with their test and report, and there limited to typed names (R-964); walk's condition restored (the fix round, above).

## F-176

- Claims 1 to 8 and 10: stay. The rule of identity left the opening. The line ranges became section names: "Types" and the grammar's `IntExpr`.
- Claim 9: now the bare verdict with R-767, whose notes hold `IntNat.unifyStaticArg` and its route.
- Meaning: unchanged.

## The fix round, from `check.md` and `cold-read.md`

Changes of meaning, each from the source that `check.md` names:

- F-67: the incoming claim keeps F-342's condition. A numeral coercion's four numbers are not sizes, and are a `ZZ` where nothing fixes a type.
- F-129: "apart from the open cases below" restored. The 0.9 ns now carries its spread and the 23 ns call (`rung-size-runtime/REPORT.md` section 12).
- F-134: "`cast[\ZZ32\](0)` still throws" cut. It is false today: R-79 is FIXED, and `compiler_tests/LiteralDefaultCompiled` shows a numeral at an `Object` parameter taking a `typecase`'s `ZZ32` clause. R-426's notes hold the same stale sentence; that row is not this chunk's.
- F-385: claim 4 corrected by reading `MethodInstantiater.visitMethodInsn`. A generic object's call takes the `xlationForGeneric` branch and loads nothing. The `Class.forName` fallback serves a generated class whose name holds no `⟦`. R-1052's note changes with it.
- F-417: the compiled binding is limited to names written with a type; an untyped name stops the code generator (R-964, `TypecaseTupleNamesCompiled`). Walk's condition "where the clause has no name of its own" is restored from the report. The single-name binding is marked as the brief's choice.

Rule fixes: the evidence kind in F-18 and F-35; the subject of P-40 in F-67, F-69 and F-140, of P-41 in F-129, and of P-55 in F-176; F-36's sentence that restated the opening, cut; one claim in each opening of F-140 and F-?1; R-962's claim cell cut to 297 characters.

Wording fixes, with the sentence each reader would misread otherwise: F-18 (way A4, the stub), F-20 (what is contested, the gated reading, the store's factory), F-25 (four threads), F-35 ("must keep", P-40's rule), F-36 (the effect for `dim`, `unit` and `opr`; how the checker reaches `normalizedSchema`; the descriptor object), F-37 (R-340, the coercion), F-38 (why the `extends` clause is skipped), F-67 (R-307 as a defect, R-406's result), F-69 (dropping the arm is the fault), F-71 (the opening), F-129 (the two unbuilt designs, the observed error, what is not measured), F-134 (a pattern of an object, a `do … also` branch), F-136 (F-45, the bound), F-140 (`NatRtBigSize`), F-268 (the opening), F-376 (R-699, the test sentence), F-382 (the team's form, not "binding form"), F-?1 (F-34's measure).

Not taken: R-?1's status (a question above). Concepts that `check.md` places outside the entries are in `concepts.md`.

## Sentences added

- F-20, the source's words "instantiated at run time with numeric values": the ground of the opening, in place of the dropped inference.
- F-67, "at the declaration's parameter rather than the call": a reader who sees the error at the declaration would look for the fault there.
- F-129, the ground of "no optimization uses a size": the claim is a reading, and a reader decides on it whether to look for an optimization.
- F-268, the `Bottom`, `Self` and abbreviated limit: it came in from F-315.
- F-35, `equalListStaticParams`: the name to search.

## Questions

- **F-385, claim 4: settled in the fix round.** The assessor and the checker read the code as I did, so the claim is corrected, and R-1052's note with it (see F-385). The first round's question follows, for the record. By my reading of `MethodInstantiater.visitMethodInsn`, the claim's route does not hold for a generic object. A generic object's instance name holds `⟦`, so the loader takes its `xlationForGeneric` branch and chooses `invokevirtual` for an object generic. It reads no class file and calls no `Class.forName`. The fallback to `Class.forName` serves a generated class whose name holds no `⟦`. The code's own comment says the same. So a circular load of a generic object would have to come by another route, if at all. I kept the sentence, and R-1052's note, as they stand. The question: does a compiled generic object that lists a self-typed trait first, as `object G[\T\](...) extends { Shape[\G[\T\]\] }`, run a default body of `Shape` that calls a method on a value of the self-type parameter? A compiled test, the generic twin of `SelfTypeParameterReceiverRun`, settles it. If it runs, claim 4 is cut, and R-1052's note with it.
- **R-?1, its status.** I wrote NEGATIVE-VERIFIED with no reproducer, since the refusal is read in the code by the rung and by me, not run. The row template gives that status to a row that the specification settles and a reproducer confirms; this row has neither. A compile of `trait H[\T\] end` with `object O extends H[\Bottom\] end`, and a sentence of `traits.tex` that admits such a static argument, settle it. Until then, the coordinator chooses the status. The fix round cut "where the checker accepts the clause" from the row's claim: no source shows it.
- **F-417, the single-name binding.** The rung's brief set it as fork W1 (`rung-walk-evaluator-small-defects/REPORT.md`, "Decisions", 2). I marked it as the brief's choice. If the curator gave fork W1, the mark should name the curator.
