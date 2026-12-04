<!-- The review-queue items of the night of 2026-12-04's re-sort, appended by the applier from each landed chunk's queue.md, for the coordinator to file in the morning. -->

# The night's queue items, to file

## From the chunk "integers" (`runs/chunks/integers/queue.md`)

1. **Does F-263 take the re-sort's rewrite?** The final text describes the compiler's prelude: "its `ZZ32`, `NN32` and `NN64` powers overflow without a catchable `IntegerOverflow` (R-523, R-524, R-525)". That holds for R-523 only. R-524's `NN32` power answers 2147483647 for every result from 2^31 to 2^32 − 1, values that fit `NN32`. R-525's `NN64` power adds: `3^2` is 5, since `simpleUnsignedLongArith.unsignedLongExp` is `return a + b;`. A reader of the final text takes a compiled `NN64` power below overflow as right. The rest of the rewrite holds, with F-261 merged in.
   - Entry: F-263, and F-261, which merges into it.
   - The default that stands: F-263 and F-261 as the record holds them. F-263 names R-441 and R-523; F-132 names R-523, R-524 and R-525 as "`^` saturates, throws an uncatchable Java exception or adds".
   - The other way: the final text in this folder's `proposals.apply`, with the few words of R-524 and R-525 as the rows say them: the `NN32` power saturates at results that fit, and the `NN64` power adds.
   - Sources: R-523, R-524, R-525; `ProjectFortress/src/com/sun/fortress/nativeHelpers/simpleUnsignedLongArith.java`, `unsignedLongExp`; this folder's `check.md` and `cold-read-2.md`, F-263; `judgement.md`, group G1.
   - Needed by: no planned work; the next re-sort run of group G1.

2. **Does F-132 take the re-sort's rewrite?** It is held with F-263 (item 1). It gives the compiled power's three rows to F-263 and takes the compiled overflow of addition, subtraction, multiplication, negation, absolute value and division from F-124. Applied alone, it would drop R-524 and R-525 from FACTS. The final text holds otherwise.
   - Entry: F-132.
   - The default that stands: F-132 as the record holds it, a walk entry that says "The compiled path is outside this fact" and names R-523, R-524 and R-525.
   - The other way: the final text in this folder's `proposals.apply`.
   - Sources: `judgement.md`, group G1; `check.md`, F-132.
   - Needed by: no planned work; the next re-sort run of group G1.

3. **Does F-124 take the re-sort's rewrite?** It is held with F-132 (item 2), which takes its compiled overflow claims, and with F-331 (item 5), which takes its compiled `narrow` and `asZZ32`. The final text holds otherwise.
   - Entry: F-124.
   - The default that stands: F-124 as the record holds it, the compiled shifts, `narrow` and overflow.
   - The other way: the final text in this folder's `proposals.apply`, the shift rule on both paths.
   - Sources: `judgement.md`, group G1; `check.md`, F-124.
   - Needed by: no planned work; the next re-sort run of group G1.

4. **Does F-125 merge into F-124?** It is held with F-124 (item 3), which takes all its claims.
   - Entry: F-125.
   - The default that stands: F-125 as the record holds it, walk's shifts and `ZZ`'s `shift`.
   - The other way: `merge F-125 into F-124`, as this folder's `proposals.apply` writes it.
   - Sources: `judgement.md`, group G1.
   - Needed by: no planned work; the next re-sort run of group G1.

5. **Does F-331 take the re-sort's rewrite?** It is held with F-124 (item 3) and F-132 (item 2): it takes F-124's compiled `narrow` and `asZZ32`, and the pointers to P-72 and P-161 that F-132 cuts. The final text holds otherwise.
   - Entry: F-331.
   - The default that stands: F-331 as the record holds it.
   - The other way: the final text in this folder's `proposals.apply`.
   - Sources: `judgement.md`, group G1; `check.md`, F-331.
   - Needed by: no planned work; the next re-sort run of group G1.

6. **Does F-261 merge into F-263?** It is held with F-263 (item 1), which takes its power claim.
   - Entry: F-261.
   - The default that stands: F-261 as the record holds it.
   - The other way: `merge F-261 into F-263`, as this folder's `proposals.apply` writes it. The map merged it into F-331; the writer's choice of F-263 follows its main claim.
   - Sources: `judgement.md`, group G1; `proposals.md`, F-261.
   - Needed by: no planned work; the next re-sort run of group G1.

7. **Does F-172 take the re-sort's rewrite?** Its final text points to F-124 for walk's limit on `ZZ`'s `shift`, which F-124 holds only once F-125 merges into it (item 4). The final text holds otherwise.
   - Entry: F-172.
   - The default that stands: F-172 as the record holds it, with "which is exact at any count" and its line numbers.
   - The other way: the final text in this folder's `proposals.apply`.
   - Sources: `judgement.md`, group G1; `check.md`, F-172.
   - Needed by: no planned work; the next re-sort run of group G1.

8. **Should R-886's notes say that a program's own type named `NN64` takes the library's `NN64` transfer?** R-886 measured a program's own trait `Char`. Since the number objects merged, the natives' rewrite gives the `NN64` transfer to a declared type by its simple name `NN64` (`compiler/BuiltinPrimitiveRewriter.java`, the method `transfer`), so R-886's note on a program's own `UnsignedLong` no longer contrasts with a library type. The `NN64` case is read in the code, not measured.
   - Entry: F-313 (applied), and R-886.
   - The default that stands: R-886 as it stands; F-313 names R-886 for the match by simple name.
   - The other way: R-886's notes name the `NN64` case, read in the code and not measured.
   - Sources: R-886; `compiler/BuiltinPrimitiveRewriter.java`, `transfer`; this folder's `assessment.md` and `proposals.md`, F-313.
   - Needed by: no planned work.

9. **Should a varargs element of the tuple coercion, which walk does not convert, get a `CONTESTED` row?** `Coercions.coerceTuple` returns no conversion at a varargs element. The specification asks for the case. A varargs type is not a first-class type, and no program is known to reach the case.
   - Entry: F-128 (applied).
   - The default that stands: no row; F-128 states the case as a limit, by the code and not measured.
   - The other way: a `CONTESTED` row, "not measured", that F-128 names.
   - Sources: F-128; `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Coercions.java`, `coerceTuple`; `Specification/basic/conversions-coercions.tex`, the tuple coercion; this folder's `assessment.md`, F-128.
   - Needed by: no planned work.

10. **Is the top-level form of the one library's boolean operators a rule, to state in POSITIONS?** Two rungs chose it: `EQV` and `NEQV` (fork E1), then `OPLUS`, `NAND`, `NOR` and `majority` (fork B1). The specification and the compiler's prelude write them as methods of `Boolean`.
   - Entry: F-403 and F-411 (applied).
   - The default that stands: a worker's choice, marked so in F-403 and F-411 with each rung's "Decisions".
   - The other way: a POSITIONS entry that states the form for the one library's boolean operators.
   - Sources: F-403; F-411; `compile-ladder/rung-boolean-equivalence/REPORT.md`, "Decisions", decision 1; `compile-ladder/rung-boolean-operators-one-library/REPORT.md`, "Decisions"; P-37.
   - Needed by: no planned work.

## From the chunk "comprises" (`runs/chunks/comprises/queue.md`)

1. **Is the Working Draft's bare `Nothing` still future work, now that the specification bars a `where`-clause variable from an `extends` clause's static arguments?** P-90 says that the bare `Nothing` is future work: it needs a `where` clause that binds a type variable in an `extends` clause, which neither path implements, and it is not tried before then. F-167 says that the revised specification bars such a variable from an `extends` clause's static arguments, and refuses the bare form in any case, by instantiation exclusion, marked "Not allowed" (P-97). F-21 states both, so a reader cannot tell what the future work would wait for.
   - Entry: F-21 (with P-90 and F-167).
   - The default that stands: P-90 as it stands. F-21 states the paths' refusal, the specification's bar and P-90's sentence side by side.
   - The other way: P-90 drops its sentence on future work, since the specification now refuses the bare form twice over, and F-21's sentence on P-90 is cut with it.
   - Sources: F-21; F-167; POSITIONS P-90 and P-97; R-17's notes ("the revised specification forbids a where-clause variable as a static argument in an extends clause"); `check.md` and `cold-read-2.md` in this folder, "F-21".
   - Needed by: no planned work.

2. **Is `NEGATIVE-VERIFIED` the right status for a new row that is known by reading only?** The chunk files five new rows. Two of them are known by reading the code or the text, and no run measured them: R-?2, the compiled checker's other readers of `extends` ignore a conditional parent (F-255), and R-?4, Appendix I still states R-547's departure though R-547 is fixed (F-171). The other three were measured by probes that are gone. The ledger's template gives `NEGATIVE-VERIFIED` as "the specification settles it and the reproducer confirms it"; rows known by reading already stand at that status, such as R-1115 and R-501.
   - Entries: F-255 and F-171, which name the two rows.
   - The default that stands: each row `NEGATIVE-VERIFIED`, its notes saying "By reading".
   - The other way: a row known by reading only takes another status until a run measures it, or a run measures each before it is filed.
   - Sources: `final.add` in this folder; `proposals.md` in this folder, "Rows"; R-1115; R-501; `explorations/fortress-gap-ledger.md`, the status words above its first table.
   - Needed by: no planned work.

3. **Should R-803's notes name route C's overflow as a second way into the same recursion?** F-46 measures the checker's stack overflowing on the patents' `comprises T` over the nested number tower, under a probe's patched checker: the mutual recursion of `Formula.tImplies` and `primImp` through `TypeAnalyzer.excludes`. R-803 holds the same recursion, met under another probe's shadow, and names only its own trigger, an intersection that holds an inference variable beside its F-bound. No program is known to reach it on the tree's checker, and the tree's checker cannot be measured on route C's library copy without the probe's stack, so the writer filed no new row.
   - Entry: F-46.
   - The default that stands: R-803 unchanged; F-46 names it for the recursion, with route C's case as F-46's own.
   - The other way: a note on R-803: route C's shadow checker also meets the recursion, on the nested tower's `comprises T` (`explorations/reviews/mie-probes/route-c-experiment.md` section 2b).
   - Sources: F-46; R-803; `explorations/reviews/mie-probes/route-c-experiment.md` section 2b; `proposals.md` in this folder, "F-46".
   - Needed by: no planned work; route C is the alternative not taken (P-43).

## From the chunk "inference" (`runs/pilot-2/inference/queue.md`)

1. **May F-137's group land once F-137's opening carries no decision's number?** F-137's opening reads "Under walk, a generic call's static arguments are inferred with coercion, by P-74's promotion, also for the declaration that an overloaded call chooses (P-46)." The rule for an opening bars a decision's number and a term that only a pointer defines, and "promotion" is defined only by P-74. The second cold reader could not read P-46. The check passed the opening, so the fix round did not change it. F-137 takes F-51's walk half, so its group holds with it: F-55 merged into F-73, F-51's halves in F-73 and F-137, F-55's claim 5 in F-78, R-510's entry numbers cut, and `sources.md:795` repointed. The fix needs no ruling of his: an opening that states the claim alone, with P-74 and P-46 in the body.
   - Entries: F-137, F-51, F-55, F-73, F-78; the row R-510.
   - The default that stands: the five entries and R-510 as the record holds them.
   - The other way: the final texts in `proposals.apply` and `proposals.rewrite` of this folder, with F-137's opening cut to its claim.
   - Sources: `explorations/coordinator/tools/record-clarity/resort.md`, "The shape of an entry"; `judgement.md` in this folder, G1; `check.md`, "Rule"; `cold-read-2.md`, note 1; `explorations/coordinator/overnight-2026-12-04/reports/R04-tool-writer.md`, section 5.
   - Needed by: no planned work; the next pass on F-137.

2. **Whose choice is the `cast[\O0\]` of `__bigOperator2`'s fused branch, as F-85 marks it?** F-85's final text says "Each form follows a precedent of the library, the generator-slips rung's choice (`compile-ladder/rung-generator-slips/REPORT.md` section 5)", and its forms include that cast. The generator-slips rung left the arm open and named the widened pattern "a choice for Pavol". Climb batch 22's rung R took the cast, "the coordinator's call on item 46" (`compile-ladder/rung-body-arguments/REPORT.md` section 3). F-285 gives the cast's precedent to F-85, so it holds with F-85. The fix needs no ruling of his: mark the `cond` forms as the generator-slips rung's choice, and the cast as the coordinator's, with section 3 of the body-arguments report.
   - Entries: F-85, F-285.
   - The default that stands: F-85 and F-285 as the record holds them.
   - The other way: the final texts in `proposals.apply` of this folder, with the cast's choice marked to the body-arguments rung.
   - Sources: `compile-ladder/rung-generator-slips/REPORT.md` sections 5 and 8; `compile-ladder/rung-body-arguments/REPORT.md` section 3; review-queue item 46; `judgement.md` in this folder, G4.
   - Needed by: no planned work; the next pass on F-85.

3. **May F-271 land once its opening carries no decision's number?** Its final opening reads "The type group's POPL 2019 paper gives P-48's instance rule: a type parameter that a call's arguments do not fix takes the intersection of its upper bounds." The rule for an opening bars `P-N`. The check passed it. The fix needs no ruling of his: the rule in words in the opening, and P-48 in the body.
   - Entry: F-271.
   - The default that stands: F-271 as the record holds it.
   - The other way: the final text in `proposals.apply` of this folder, with P-48 moved to the body.
   - Sources: `resort.md`, "The shape of an entry"; `judgement.md` in this folder, "The groups".
   - Needed by: no planned work; the next pass on F-271.

4. **R-717's notes: are the number objects read at their trait?** The notes say "A value of the five native number objects or the four string objects is read at its trait (`LanguageTypes.java`), so the integer case holds". `LanguageTypes.java`'s table holds only `FlatString`, `CatString`, `EmptyString` and `SubString`. The number types are objects of their own names, which is why the integer case holds. The chunk's rewrite cut only "(F-228)" and kept the sentence, though the rule for a rewritten row asks it to be corrected from its source. The fix needs no ruling of his.
   - Entry: the row R-717 (named by F-228).
   - The default that stands: R-717 as the ledger holds it, with its "(F-228)".
   - The other way: the line in `proposals.rewrite` of this folder, with the sentence saying that the four string objects are read at their trait and the number objects are their own types.
   - Sources: `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/types/LanguageTypes.java`, the table `OBJECTS`; F-344; F-379; `reports/R04-tool-writer.md`, item 17; `judge/R03-reader.md`, gate 5.
   - Needed by: no planned work; the next rewrite of R-717, or the ledger pass.

5. **R-1008's notes: does walk convert the sum after?** The notes say that outside a local variable and a function's declared return type walk "sums at its elements' join, `ZZ32`, and converts after". At a method's return, the row's own example, walk converts nothing: the interpreter's return check is switched off (R-387), and F-128 lists "a value other than a numeral at a declared return" as not converted. A typed binding and an assignment do convert (F-128). The chunk's rewrite kept the sentence. The fix needs no ruling of his.
   - Entry: the row R-1008 (named by F-364).
   - The default that stands: R-1008 as the ledger holds it, with its "(F-228)".
   - The other way: the line in `proposals.rewrite` of this folder, with "converts after" limited to the places where walk converts.
   - Sources: R-387; F-128; `ProjectFortress/tests/XXXReductionDeclaredTypeMethodWalk.fss`; `reports/R04-tool-writer.md`, item 17; `judge/R03-reader.md`, gate 5.
   - Needed by: no planned work; the next rewrite of R-1008, or the ledger pass.

6. **Do the five specification examples that write no static argument pass under walk by the elements' join?** F-114 now says that each of the five is a nonempty clause form over `ZZ32` elements, so walk instantiates it at the join (F-228). This is read in the examples' source; no run traced their instance. The old text said that they pass only because walk leaves the parameter open.
   - Entry: F-114 (applied).
   - The default that stands: F-114's final sentence, marked as read and not run.
   - The other way: one run of `ant testSpecData` with a trace of the five instances; if any is open, the sentence is corrected.
   - Sources: F-114; F-228; `proposals.md` in this folder, question 1; `check.md`, F-114.
   - Needed by: no planned work.

7. **Under walk, does a lone integer numeral reach a type parameter whose bound a `ZZ32` neither extends nor coerces into?** F-137 says, by inference and not measured, that walk's inference with coercion does not reach this case, since walk reads such a numeral as a `ZZ32` (P-76). An example is `f[\T extends B\](x: T)` called `f(3)`, for a bound `B` that a numeral converts into. The specification asks for the case ("The Static Arguments of a Call": the narrowest type within the bounds that every argument converts into). No ledger row holds it. The sentence stands in F-137's current text and in its final text alike.
   - Entry: F-137 (held, item 1).
   - The default that stands: F-137's sentence as it stands, marked as not measured, with no row.
   - The other way: one run on each path. If walk refuses the call, a row of class `implementation gap (walk)` holds it and F-137 names the row. If walk runs it, the sentence is cut.
   - Sources: F-137; P-76; `Specification/basic/inference.tex`, "The Static Arguments of a Call"; `proposals.md` in this folder, question 2; `compile-ladder/rung-inference-walk/REPORT.md` sections 2 and 9.
   - Needed by: no planned work.

8. **Under walk, at which cast does a list comprehension written at an open type parameter stop?** R-825 places the `CastError` at `upward`'s `cast[\CovariantCollection[\R\]\](s)` (`Library/CovariantCollection.fss:17`). The old F-143 placed it at the unwrap's `cast[\CovariantCollection[\T\]\](cc)` in `Library/List.fss`, as the body-arguments skeptic's capture shows for `wr(x3)` and `x3[0:2:2]`. The test `OpenParameterListComprehensionWalk.fss` asserts only the `CastError`.
   - Entry: F-143 (applied), which now cites R-825's verdict without the place; the row R-825.
   - The default that stands: F-143 names no place; R-825 keeps `upward`'s cast.
   - The other way: a run of `ProjectFortress/tests/OpenParameterListComprehensionWalk.fss` with the stack trace shows the cast; if it is the unwrap's, R-825's claim and notes are corrected.
   - Sources: R-825; F-143; `compile-ladder/rung-body-arguments/SKEPTIC.md` section 3; `proposals.md` in this folder, question 3; `compile-ladder/rung-walk-open-param/REPORT.md` sections 1 and 11.
   - Needed by: no planned work.

Added by the applier, from `judge/R07-pilot-2.md` (section 1, gate 1; section 4): **Does F-141 take the second run's rewrite?** R07 held it at the landing: its new end "(R-589)." drops "whose repair changes which declaration runs, the curator's to decide", and both new-copy readers lost scenario 5's point with it. The default that stands: F-141's old line. The other way: the new line in `runs/pilot-2/inference/final.apply` with R-589's pointer given back its few words ("its repair the curator's"). Needed by: the next pass on F-141.

## From the chunk "numerals" (`runs/chunks/numerals/queue.md`)

1. **Does F-342 take the re-sort's rewrite?** The final text says "`(1/256).asRR64` is `QQ`'s, since a folded quotient of numerals is a `QQ`". That holds for a quotient of integer numerals only. A quotient with a radix-point operand folds to a decimal numeral or to `p.0 / d`, which defaults to `RR64`: `0.1 / 3` is `1.0 / 30`. A reader of the final text takes `0.1 / 3` as an exact `QQ`. The rest of the rewrite holds, with F-79's claim 4 taken in.
   - Entry: F-342.
   - The default that stands: F-342 as the record holds it, with "`(1/256).asRR64` is `QQ`'s (`tests/expTest.fss:22`)" and no reason given.
   - The other way: the final text in this folder's `proposals.apply`, with the clause bounded to integer numerals, as "since a folded quotient of integer numerals is a `QQ`".
   - Sources: `compile-ladder/rung-literal-fold/REPORT.md`, "What changed and why", the forms of a folded result; `ProjectFortress/src/com/sun/fortress/compiler/desugarer/IntegerLiteralFoldingVisitor.java`, `written`; this folder's `check.md` and `cold-read-2.md`, F-342 and F-339; `judgement.md`, group G1.
   - Needed by: no planned work; the next re-sort run of group G1.

2. **Does F-79 take the re-sort's rewrite?** It is held with F-342 (item 1). Its final text gives its claim 4, that the compiled checker's `Types.INT_LITERAL` and `FLOAT_LITERAL` name the numeral types under both libraries, to F-342. Applied alone, it would drop that claim from FACTS. The final text holds otherwise.
   - Entry: F-79.
   - The default that stands: F-79 as the record holds it, with claim 4 and its line numbers.
   - The other way: the final text in this folder's `proposals.apply`.
   - Sources: `judgement.md`, group G1; `check.md`, F-79.
   - Needed by: no planned work; the next re-sort run of group G1.

3. **Does R-327's compiled reading still hold?** R-327 says that, compiled, `verifyChoose(3037000500+j, 2)` in `library_tests/ChooseTest3.fss` stops with `Not in range for ZZ32: 3037000500`, "not run on this file". The notes predate the checker's static range refusal and the numeral tie rule, under which the call may now resolve at `ZZ64` or be refused statically. One compile of the file settles it.
   - Entry: R-327, and F-118, which the rewrite no longer names in it.
   - The default that stands: R-327's notes as they are, without "(F-118)".
   - The other way: the notes say what a compile of `ChooseTest3.fss` gives today.
   - Sources: R-327; F-342 (the range refusal); F-366 (a numeral at a call); this folder's `proposals.md`, F-118, and `assessment.md`, settlement 15.
   - Needed by: no planned work.

## From the chunk "harness" (`runs/chunks/harness/queue.md`)

1. **Does F-283 take the re-sort's rewrite?** The final text says when to run the demo driver by pointing to the skill: "P-79 keeps them running, and the skill's `tests-running.md`, "Outside the gate", says after which changes to run the driver." The skill gives that passage's sources as F-283 and P-79 (`.claude/skills/fortress-repo/references/sources.md:860`), so the fact and the skill would cite each other. His word of 2026-11-24 is that a fact never cites the skill, and that the skill holding a point is never a ground to cut it from a fact. The rest of the rewrite holds: the three files that `tennisRanking` takes in place of a line number, R-986's cause left to the row with "run it again", and "still" cut.
   - Entry: F-283.
   - The default that stands: F-283 as the record holds it, with "The demos run in no suite, so a batch that changes walk or its library runs them again (P-79)", `FileTests.java:810-819`, and R-986's cause in the entry.
   - The other way: the final text in this folder's `proposals.apply`, without the clause on the skill: "The demos run in no suite; P-79 keeps them running."
   - Sources: P-79; R-986; `.claude/skills/fortress-repo/references/sources.md:860`; `postmortem-2026-11-24-record-regrowth/HIS-WORDS.md` 5.3; `overnight-2026-12-02/QUESTIONS.md`, settled answer 6; this folder's `check.md` and `judgement.md`, F-283.
   - Needed by: no planned work; the next re-sort run on F-283.

2. **Is F-113's failure message enough as an inference?** F-113 now says that without `FORTRESS_CACHES` the run step looks in another caches folder and cannot find the program's jar, and that the message 'Could not load ... Resource not found' is inferred from that mechanism, as R-757 records it for a jar missing from a run step's class path. Its cited report section records only a run with the variable set. One compiled `.test` run with `-Dfortress.caches` and no `FORTRESS_CACHES` would show it. The skill's `worktrees.md` states the message as seen.
   - Entry: F-113.
   - The default that stands: F-113 as applied, the message marked as inferred, no run.
   - The other way: a worker runs the one `.test` and F-113 states the message as observed, or corrects it.
   - Sources: `compile-ladder/rung-return-type-rule/REPORT.md` section 4; `bin/run_classpath`; R-757; `.claude/skills/fortress-repo/references/worktrees.md:71`; this folder's `assessment.md` and `proposals.md`, F-113.
   - Needed by: no planned work. Not consequential by this file's test; the coordinator may keep it in FACTS alone.

3. **Is CONTESTED the status of the new row for F-17?** The library order's five compiles once reported exit 0 and left the bytecode cache with no jar; the same commands run again, one at a time, made the jars. No later run of it is recorded, and its cause is not known. The writer filed it as a new row with the status CONTESTED ("unsettled; the notes say why"), since NEGATIVE-BOUNDED needs a failure that reproduces and NEGATIVE-VERIFIED a reproducer.
   - Entry: F-17, and its row R-?1 (`final.add`).
   - The default that stands: R-?1 as `final.add` writes it, CONTESTED, with F-17 pointing to it.
   - The other way: no row until a run shows the failure again, then a row with NEGATIVE-BOUNDED; until then F-17 holds the observation and the rerun itself.
   - Sources: `perf-probes/boxing/REPORT.md` section 1; R-757; the ledger's row template, "status"; this folder's `assessment.md`, `check.md` and `proposals.md`, F-17.
   - Needed by: no planned work. Not consequential by this file's test; the coordinator may keep it in the row alone.

Added by the applier, from `judge/FJ-harness.md` ("For the coordinator"): **Do F-112 and F-162 leave FACTS?** The Fable ruling held both at the landing, against the checker's and the judge's removals: the ground given, that the skill holds each rule, is the one `HIS-WORDS.md` 5.3 refuses. The default that stands: both old lines, and the skill's `sources.md` lines that cite them by title. The other way: the removals with the five repoints of `runs/chunks/harness/final-repoint.md`, one `record.py` pass at the curator's yes. The question beneath, for the curator with the morning report: whether a rule of work whose grounds are facts of the tree stays in FACTS as the skill's source (5.3) or leaves it (the map's "not about the tree"), which six other entries' disposition also turns on.

## From the chunk "classes" (`runs/chunks/classes/queue.md`)

1. **Does F-23 take the re-sort's rewrite?** The final text says: "The parser's `createSpan` steps back over spaces only, so a declaration that ends in `end` is unaffected". The old text joins the two halves with "and". The sources give `createSpan`'s stepping over spaces only as the cause of the comment that stays in the span, not as the cause of the exemption of a declaration that ends in `end`: "steps back over spaces only, so a comment consumed at the end of a production stays in the span; which productions consume it was not traced" (R-359). The final text's own evidence sentence says the same. So the "so" states a cause that no source gives. The rest of the final text is right: it adds the evidence and its kind from R-359 and makes the pointer to R-359 say what the row holds.
   - Entry: F-23.
   - The default that stands: F-23 as the record holds it, with "and", and without the evidence sentence.
   - The other way: the final text in this folder's `proposals.apply`. A later pass can apply it with "and" in place of "so", which settles the item without a decision of the curator.
   - Sources: R-359; `compile-ladder/rung-library-comments/REPORT.md` section 6, D1; this folder's `cold-read-2.md`, F-23, and `judgement.md`, F-23.
   - Needed by: no planned work; the next re-sort run of F-23.

## From the chunk "export" (`runs/chunks/export/queue.md`)

No item.

- No entry of the chunk is held.
- The writer's one question for the curator, whether `File`'s one error on `832f7d0d91` is R-1172's `characters` error, is settled by a read, not by his word. The probe that F-290 cites gives `File`'s error as the export check's: "the export check: `FileReadStream` at `File.fsi:19`, "different extends clauses, missing members"" (`compile-ladder/plan-31/probes/model-closure-check.md`, "1. The counts"). R-1172's error is another, a return type against the declaration that it overrides, which the rehearsal met in `FlatData` (`compile-ladder/plan-31/probes/switch-rehearsal.md`, "4. How far each program got"). F-290 is right as written. R-1172's sentence "F-290 counts it as `File`'s one error" is the one that the read contradicts; `judgement.md`, "For the coordinator", gives it to the next ledger pass.

## From the chunk "arrays" (`runs/chunks/arrays/queue.md`)

No item. Every entry of the chunk applies (`judgement.md`), so no entry is held and no question waits for the curator. `proposals.md` ends with "None remains": its first round's two questions were settled in the fix round from their sources (`MatchFailure` by the re-sort's rule, F-249's condition by `perf-probes/symbolic-operators/REPORT.md` section 2.4).

The points that the coordinator owns, not the curator, are in `judgement.md`, "For the coordinator": the two `POSITIVE-VERIFIED` rows to close (R-298, R-299), R-416, which the chunk overloading rewrites, and F-151's pointer to F-227.

## From the chunk "natives" (`runs/chunks/natives/queue.md`)

1. **Does F-322 take the re-sort's rewrite?** The final text ends: "After the switch-over the compiled code needs a Java string out of the one library's values, so the compiled path must flatten as walk does; that is neither designed nor probed." Its source gives only the need: "After the switch-over, the compiled code needs a Java string out of the one library's values" (`reviews/string-natives-2026-11-05.md`, item 15). The words "must flatten" and "neither designed nor probed" come from that review's option (a), in which walk's loader flattens every string argument (section 6, (a), point 6). That option was not taken: walk's loader refuses a helper parameter declared `String`, and the library flattens in Fortress before it calls a native over `FlatString`. So walk does not flatten, and the compiled path now carries the one library's `FlatString` over a payload class (F-396). A worker at the switch-over could read the sentence as asking for a flattening in the compiled rewrite. The rest of the final text is right: its opening holds one claim, and "No binding of the one library declares a helper parameter `String`, so the difference has no site" is item 15's.
   - Entry: F-322.
   - The default that stands: F-322 as the record holds it, ending "The two readings differ, and this bears on the design of the switch-over, where the compiled checker reads the one library's bindings."
   - The other way: the final text in this folder's `proposals.apply`, with its last sentence cut or stated as item 15 states the need. A later pass can apply it so without a decision of the curator.
   - Sources: `reviews/string-natives-2026-11-05.md`, item 15 and section 6, (a), point 6; `compile-ladder/rung-string-natives/REPORT.md`, "Decisions", items 1 and 2; F-396; this folder's `cold-read-2.md`, F-322, and `judgement.md`, F-322.
   - Needed by: no planned work; the next re-sort run of F-322.

2. **Is the native-wrapper generator's skip of a method with a Java array in its signature the team's limit, as F-183 and F-106 keep it, or a defect to file?** The skip is the team's code, `SignatureParser.unsayable`, with the comment "We can't represent bytes, shorts or arrays yet". The record's rule files a case that the code does not handle as a defect where the specification or the team's design asks for it, and keeps it as a limit where neither does. The word "yet" may show that the team meant to support arrays, but the comment alone does not settle it, and no specification text on `import java` of an array was found.
   - Entry: F-183 (applied: "A native helper cannot take a Java array, since the wrapper generator skips such methods (F-106, the team's limit)"); F-106 holds the skip.
   - The default that stands: a limit with no row, as F-183 and F-106 now state it.
   - The other way: a new row in the gap ledger, an implementation gap of the code generator, for a helper over a Java array, and F-183's sentence a bare verdict with that row.
   - Sources: `ProjectFortress/src/com/sun/fortress/compiler/nativeInterface/SignatureParser.java`, `unsayable`; F-106; R-368; `compiler-probes/vectors/vectors.md`; this folder's `proposals.md`, "Questions for the curator".
   - Needed by: no planned work.

Added by the applier, at natives' landing: F-421's claim 1 was cut by the judges' words when natives landed after arrays (F-92 holds it), but F-421 still lists `Specification/advanced-lib/comparison.tex`, "Top-level Total Comparison Values", among its sources and `tests/LexicoUnorderedWalk.fss` among its tests, which now serve only F-92's claim; F-421's next pass cuts them, and gives its `isNothing` sentence a home or removes it by the decision test (`judge/FJ-natives.md`: the coordinator decides its home).

## From the chunk "sizes" (`runs/chunks/sizes/queue.md`)

1. **Is the code generator's refusal of `Bottom`, `Self` or an abbreviated type as an `extends` clause's static argument a defect for a new row, or a limit that the entry keeps?** By reading, `CodeGen.generateTypeReference` leaves its `SelfType`, `BottomType` and `AbbreviatedType` branches empty, and each falls to the error 'Only handling some static args of generic types in extends clause'. No run shows it. The writer moved the sentence from F-315 to F-268 and filed it as a new row, an implementation gap of the code generator at `NEGATIVE-VERIFIED`. The specification says that `BottomType` cannot be written in a program, and it has no `Self` type; an abbreviated type is the specification's. So for two of the three forms the specification does not ask for the case, and for none of them does a reproducer confirm it, which the ledger's template asks of `NEGATIVE-VERIFIED`. A row's number is never reused, so a row filed in error stays in the ledger; the group is held until the answer.
   - Entries: F-268 and F-315, with the split of F-315 into its `forbid` clause and a new entry for the `test` and `override` modifiers.
   - The default that stands: F-315 and F-268 as the record holds them. F-315 says that the three forms are refused, as a limit with no row.
   - The other way: the writer's final text. F-315 keeps the `forbid` clause; a new entry takes the `test` modifier; F-268 holds the refusal of the three forms as a limit, with a new row, `NEGATIVE-VERIFIED`, implementation gap (codegen). Or, if the specification does not ask for the case, the same split with the refusal kept as a limit in F-268 and no row.
   - Sources: `CodeGen.generateTypeReference`; `Specification/basic/types-vals-vars.tex`, "Kinds of Types" ("`BottomType` ... cannot be written in a program"); `compile-ladder/rung-codegen-walls/REPORT.md`, "1. What changed, and why"; the ledger's row template, "status"; in `overnight-2026-12-04/runs/chunks/sizes/`: `proposals.apply` (F-268), `splits/F-315/`, `proposals.add`, `proposals.md` ("Questions", R-?1), `check.md` (F-268) and `judgement.md` (G5). The chunk comprises' queue item 2 asks the same of the status of every row known by reading.
   - What settles it: a compile of an `extends` clause with each of the three forms, and a sentence of the specification that admits each as a static argument there.
   - Needed by: no planned work.

## From the chunk "runtime" (`runs/chunks/runtime/queue.md`)

No item. No entry of the chunk is held, and `proposals.md` writes no question for the curator on an applied entry. Its three questions (F-58's count on today's `main`, `PLAN.md:112`'s present tense, and P-148's words in R-1017) are the coordinator's: `judgement.md`, "For the coordinator". The status of a new row known by reading only, R-?1, is the question that the chunk comprises' queue item 2 already asks.

## From the chunk "overloading" (`runs/chunks/overloading/queue.md`)

1. **Does walk still refuse the `Matrix`-specialised elementwise `×` of `apl/mg/elemwise_nat_probe.fss` beside the library's `MultiplicativeRing.×`, on an empty caches folder?** The refusal was observed before R-341 was fixed. That fix admits a program's generic operator beside a self-typed trait's functional method, which is the probe's shape (`×[\T extends Number, I\]`). The probe was not run since. R-341's closing note ran two other pairs, C4's `MAX` pair and a sized `Vector` `+` pair, and both ran.
   - Entries: F-269 and F-155, both marked investigate.
   - The default that stands: both entries say that the refusal was observed before R-341's fix and that the probe was not run since.
   - The other way: one walk run of the probe from an empty caches folder. If it loads, the probe's sentence leaves F-269 and F-155. If it is refused, the refusal needs a new row, since R-341 is closed.
   - Sources: F-269; F-155; R-341; R-342; `compile-ladder/rung-walk-generic-pairs/REPORT.md` section 5; `proposals.md` in this folder, "Questions for the coordinator", 1.
   - Needed by: no planned work.

2. **Does the compiled checker now accept two generic declarations whose domains exclude only through an ancestor and a bound (the review's `DifferMIE` shape)?** F-50 says that the checker cannot prove such a pair unambiguous, and so refuses it. F-277 says that the exclusion test now reads each static parameter at the top of the meet as its declared bounds (`meetEmptyWithBounds`), so the claim may be narrower today. Nothing measured the shape since that change.
   - Entry: F-50, marked investigate.
   - The default that stands: F-50's sentence as it stood, without the false library example (the ranges take no static parameters).
   - The other way: compile the review's probes `DifferMIEMethod` and `DifferMIEPotemkin` on today's tree; if the checker accepts them, F-50's sentence names only the shapes that it still refuses.
   - Sources: F-50; F-277; `reviews/overload-static-params-ways.md` sections 2 and 3; `proposals.md` in this folder, "Questions for the coordinator", 2.
   - Needed by: no planned work.

3. **Under walk, is a program's single declaration of a library operator name checked against the library's declarations?** F-269 says that walk checks a program's declarations of a library operator name only when the program declares two or more of that name. But the orientation quiz's key records a program with one declaration of `+`, a trait's functional `+`, that walk refuses at load through the harness (`tests/NumberOpenTraitPlusBesideArrayWalk.test`). The record does not say whether that run was on a cold cache, and does not reconcile the two. P-181 puts every visible declaration of a name in one overload set, so a single unchecked declaration would be a defect.
   - Entry: F-269, marked investigate.
   - The default that stands: F-269's claim as it stood, "only when the program declares two or more of that name".
   - The other way: one run of a program with one top-level declaration of a library operator name beside the library's generic one, on an empty caches folder. If walk refuses it, F-269's claim narrows to what the run shows. If walk loads it and the specification refuses the pair, a new row holds the defect under P-181.
   - Sources: F-269; R-342; POSITIONS P-181; `tools/orientation/regression/key.md:339`; `compile-ladder/rung-number-open/REPORT.md`, "The tests: failing on the base, passing after"; `proposals.md` in this folder, "Questions for the coordinator", 3.
   - Needed by: no planned work.

4. **Is `NEGATIVE-VERIFIED` the right status for the two new rows, R-?1 and R-?2?** No reproducer in the tree shows either row. R-?1, the object's internal error at an argument outside a bound (F-253), was captured by a skeptic's probes that were not kept. R-?2, two generic overloads whose `where` clauses differ sharing one symbolic instantiation (from F-26), is known by reading the code and the team's TODO only. The ledger's template gives `NEGATIVE-VERIFIED` as "the specification settles it and the reproducer confirms it". The chunk comprises files the same question for its rows known by reading (its queue item 2).
   - Entries: F-253, which names R-?1; F-26, whose claim R-?2 now holds.
   - The default that stands: both rows `NEGATIVE-VERIFIED`, reproducer `none`, their notes saying how each is known.
   - The other way: a row known by reading only, or by a gone probe, takes another status until a run measures it, or a run measures each before it is filed.
   - Sources: `final.add` in this folder; R-478; `rung-walk-trait-method-bounds/SKEPTIC.md` section 3; `explorations/fortress-gap-ledger.md`, "The row template"; `proposals.md` in this folder, "Questions for the coordinator", 5.
   - Needed by: no planned work.

Added by the applier, from `tests/overloading/gate.md` and `judge/FJ-overloading.md`: F-142's "on the tree of `d212b2c1f`" should read `d19ade2fb` (`perf-probes/symbolic-operators/REPORT.md:9`), one `record.py set` with that source, owed since the landing.

## From the chunk "r2-owed" (`runs/round2/r2-owed/queue.md`)

None. No entry is held, and `proposals.md` writes no question for the curator: each added word restates what its source already holds. Each default that the words name already has its record: review-queue item 39 (F-93); `PLAN.md`'s lines for climb batches 13, 16, 17 and 23 (F-146's R-683, F-237, F-146's and F-176's R-767, F-298); learning item 213 (F-92); `CLIMB-BATCH-37.md`, section 3, fork W1 (F-417).

## From the chunk "r2-tree" (`runs/round2/r2-tree/queue.md`)

1. **Does F-235 take the re-sort's rewrite?** The final text states the compiled checker's four memos from the code: formula reduction, exclusion questions, type lookup by name and the normalization of arrow types. It takes in F-365's claim on the arrow memo's key, with its test. One sentence that the fix round added says more than its source: "The arrow memo is the team's (read in the history)." The memo's table and switch are the team's (`5a68404fd`, 2012). The two sentences before it state the memo's static-parameter key and its mark of an answer that read the context. The revival added both, in `d159b7197` and `3c67d5204`. A reader takes the key and the mark for the team's design. The rest of the final text agrees with the code and the reports.
   - Entry: F-235, and F-365's claim on the memo of normalized arrow types.
   - The default that stands: F-235 as the record holds it. Its opening holds three claims, its line numbers no longer hold, and its size rule follows all three memos, though the lookup by name checks no size. F-365 keeps its claim on the arrow memo.
   - The other way: the final text in this folder's `proposals.apply`, with that sentence cut or bound to the memo's table and switch. The same pass can write "The reduction and exclusion memos" for "These two memos", which the second reader read two ways. A later pass can apply it so, which settles the item without a decision of the curator.
   - Sources: `ProjectFortress/src/com/sun/fortress/scala_src/types/TypeAnalyzer.scala` (`reduced`, `dExc`, `walkArrowType`, the switches); `git log -S normalizeArrowTypeMemo`, `git log -S markNorm`, `git show d159b7197`; `compile-ladder/rung-solver-speed/REPORT.md` section 13; `compile-ladder/rung-static-argument-inferred/SKEPTIC.md`, its finding on the memo; this folder's `check.md`, `cold-read-2.md` and `judgement.md`, F-235.
   - Needed by: no planned work; the next re-sort run of F-235.

2. **Whose is F-112's rule that a rung which renames or removes a cited section updates the citation in the same commit?** The sentence is "A rung that renames or removes a cited section updates the citation in the same commit." It is a rule of work, not a property shown in the tree. The `fortress-repo` skill states it, and its source list gives its origin as the coordinator's manual, "Shared prefix". The manual holds no such rule today. No source says that the curator decided it. Does it stay in FACTS?
   - Entry: F-112.
   - The default that stands: the sentence in F-112, word for word, as the record holds it.
   - The other way: a decision of the curator, stated in POSITIONS; or the coordinator's rule of work, stated in the coordinator's manual and cut from F-112.
   - Sources: `.claude/skills/fortress-repo/references/sources.md:161`; `.claude/skills/fortress-repo/references/specification.md:62`; `coordinator/climb-batch-workflow.md` (no such rule); `coordinator/FACTS-history.md`, F-112's first form; this folder's `assessment.md` and `proposals.md`, F-112.
   - Needed by: no planned work.

3. **Do F-112 and F-162 leave FACTS?** This is the question that `overnight-2026-12-04/QUEUE.md` already holds, from the chunk "harness"; file it once. Each entry states a rule of citation that the `fortress-repo` skill also states, and the sorting map calls both "not about the tree". F-112's kept claims are facts of the test corpora, shown by a grep and by a commit's message; F-162's are facts of the specification's build. This chunk writes the default.
   - Entries: F-112 and F-162.
   - The default that stands: both stay in FACTS, in the form that this chunk applies, and the skill's `sources.md` cites both by their openings.
   - The other way: both removed, with the repoints of `runs/chunks/harness/final-repoint.md`.
   - Sources: `overnight-2026-12-04/QUEUE.md`, "Do F-112 and F-162 leave FACTS?"; `judge/FJ-harness.md`, section 1; `postmortem-2026-11-24-record-regrowth/HIS-WORDS.md`, 5.3; the sorting map's lines for F-112 and F-162 (this folder's `plan.md`).
   - Needed by: no planned work.

## From the chunk "r2-numbers" (`runs/round2/r2-numbers/queue.md`)

No item.

This chunk answers four items of the night's `QUEUE.md`, which are then not filed: numerals' 1 and 2 (F-342's folded quotient, now "of integer numerals", and F-79, held with it), natives' 1 (F-322's last sentence, cut) and sizes' 1 (the refusal of `Bottom`, `Self` or an abbreviated type as an `extends` clause's static argument: a limit in F-268, with R-26 for a type with a dimension or a unit, and no new row).

## From the chunk "r2-inference" (`runs/round2/r2-inference/queue.md`)

1. **Under walk, does a lone integer numeral reach a type parameter whose bound a `ZZ32` neither extends nor coerces into?** F-137 says, by inference and not measured, that walk's inference with coercion does not reach this case, since walk reads such a numeral as a `ZZ32` (P-76). An example is `f[\T extends B\](x: T)` called as `f(3)`, for a bound `B` that a numeral converts into but that `ZZ32` neither extends nor coerces into. The specification asks for the case ("The Static Arguments of a Call": the narrowest type within the bounds that every argument converts into). No ledger row holds it. One run of one program settles it, so a worker's probe can answer it before the curator does.
   - Entry: F-137 (applied).
   - The default that stands: F-137's sentence as the record holds it and as its final text keeps it, marked as not measured, with no row.
   - The other way: one run of the program under walk. If walk refuses the call, a new row of class `implementation gap (walk)` holds it and F-137 names that row. If walk runs it at the bound, the sentence is cut.
   - Sources: F-137; P-76; `Specification/basic/inference.tex`, "The Static Arguments of a Call"; `compile-ladder/rung-inference-walk/REPORT.md` sections 2 and 9; `proposals.md` in this folder, "Questions for the curator", 1; `assessment.md` in this folder, F-137; `sorting-map-2026-12-02/evidence/remains.md`, section 3.
   - Needed by: no planned work.

## From the chunk "r2-integers" (`runs/round2/r2-integers/queue.md`)

The seven entries below land as one group: F-125 merges into F-124, F-261 into F-263, F-124 gives its compiled overflow to F-132 and its compiled `narrow` and `asZZ32` to F-331, F-132 gives its power rows to F-263, and F-172 points to F-124 for walk's limit on `ZZ`'s `shift` (`judgement.md`, "The groups"). Applied in part, a claim would leave FACTS or stand in two entries.

1. **Does F-263 take the re-sort's rewrite?** Its final text says: "for a variable base at a negative integer exponent, `RR64`'s and `QQ`'s powers give the fraction by reading the code, and no test asserts it through their declarations." That is false for `RR64`. The walk test `tests/NativeHelperFloatMixedWalk.fss` asserts that `two^n2` is 0.25, with `two: RR64 = 2.0` and `n2: ZZ32 = -2`, through `RR64`'s `opr ^(self, b:ZZ32)`. It holds for `QQ`. The rest of the rewrite holds at its sources, with F-261 merged in.
   - Entry: F-263, and F-261, which merges into it.
   - The default that stands: F-263 and F-261 as the record holds them. F-263 names R-441 and R-523; F-132 names R-523, R-524 and R-525.
   - The other way: the final text in this folder's `proposals.apply`, with the clause corrected: `RR64`'s power at a negative `ZZ32` exponent is tested by `tests/NativeHelperFloatMixedWalk.fss`, and `QQ`'s at a variable base is read in the code, not tested; or the clause cut.
   - Sources: `ProjectFortress/tests/NativeHelperFloatMixedWalk.fss` ("RR64 2.0^ZZ32 -2"); `Library/FortressLibrary.fss`, `RR64`'s `opr ^(self, b:ZZ32)` and `QQ`'s `opr ^(self, other:AnyIntegral)`; `tests/QQPowerExponent.fss`; this folder's `check.md` (F-263) and `judgement.md` (F-263).
   - Needed by: no planned work; the next re-sort run of these seven entries.

2. **Does F-132 take the re-sort's rewrite?** It is held with F-263 (item 1). It gives the compiled power's rows R-524 and R-525 to F-263, and takes the compiled overflow of addition, subtraction, multiplication, negation, absolute value and division from F-124. Applied alone, it would drop R-524 and R-525 from FACTS. The final text holds otherwise: the compiled path raises on the four fixed widths under the compiler's prelude, and on `^`, `CHOOSE` and `LCM` under the one library, by the gate's suite list.
   - Entry: F-132.
   - The default that stands: F-132 as the record holds it, a walk entry that says "The compiled path is outside this fact".
   - The other way: the final text in this folder's `proposals.apply`.
   - Sources: `explorations/compile-ladder/gate/suite-compiled.tsv`; `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss`, the `jIntOverflowing...` bindings; this folder's `check.md` and `judgement.md`, F-132.
   - Needed by: no planned work; the next re-sort run of these seven entries.

3. **Does F-124 take the re-sort's rewrite?** It is held with F-132 (item 2), which takes its compiled overflow, and with F-331 (item 5), which takes its compiled `narrow` and `asZZ32`. The final text holds otherwise. It now states the prelude's `<<`, `>>` and `<<<`.
   - Entry: F-124.
   - The default that stands: F-124 as the record holds it: the compiled shifts, `narrow` and overflow.
   - The other way: the final text in this folder's `proposals.apply`: the shift rule on both paths, with F-125 merged in.
   - Sources: `CompilerBuiltin.fss`, the shift bindings; `compile-ladder/rung-int-semantics-compiled/REPORT.md` section 5; this folder's `judgement.md`, F-124.
   - Needed by: no planned work; the next re-sort run of these seven entries.

4. **Does F-125 merge into F-124?** It is held with F-124 (item 3), which takes all its claims.
   - Entry: F-125.
   - The default that stands: F-125 as the record holds it: walk's shifts and `ZZ`'s `shift`.
   - The other way: `merge F-125 into F-124`, as this folder's `proposals.apply` writes it.
   - Sources: this folder's `check.md`, "Coverage"; `judgement.md`, F-125.
   - Needed by: no planned work; the next re-sort run of these seven entries.

5. **Does F-331 take the re-sort's rewrite?** It is held with F-124 (item 3) and F-132 (item 2). It takes F-124's compiled `narrow` and `asZZ32`, and the pointers to P-72 and P-161 that F-132 cuts. The final text holds otherwise. It gives the compiled `asZZ32` its true evidence: one observation by the rung's skeptic, and no test.
   - Entry: F-331.
   - The default that stands: F-331 as the record holds it.
   - The other way: the final text in this folder's `proposals.apply`.
   - Sources: `compile-ladder/rung-int-semantics-compiled/SKEPTIC.md` (`SkAsZZ32`); R-349; this folder's `judgement.md`, F-331.
   - Needed by: no planned work; the next re-sort run of these seven entries.

6. **Does F-261 merge into F-263?** It is held with F-263 (item 1), which takes its power claim. Its evidence is now stated: read in the code (`powerCount32`, `highExponent32`), and observed once by a probe that ran before the power was rewritten.
   - Entry: F-261.
   - The default that stands: F-261 as the record holds it.
   - The other way: `merge F-261 into F-263`, as this folder's `proposals.apply` writes it, against the map's merge into F-331.
   - Sources: `Library/FortressLibrary.fss`, `powerCount32` and `highExponent32`; `reviews/integer-power-fable-judgement.md` sections 8 and 9; this folder's `assessment.md`, F-261.
   - Needed by: no planned work; the next re-sort run of these seven entries.

7. **Does F-172 take the re-sort's rewrite?** Its final text points to F-124 for walk's limit on `ZZ`'s `shift`, which F-124 holds only with F-125 merged in (item 4). Its section names replace line numbers, and its opening names the overview of operators.
   - Entry: F-172.
   - The default that stands: F-172 as the record holds it.
   - The other way: the final text in this folder's `proposals.apply`.
   - Sources: `Specification/basic-lib/basic-integers.tex`, "Integers"; `Specification/basic/operators/opr-overview.tex`, "GCD, LCM, and CHOOSE Operators"; this folder's `judgement.md`, F-172.
   - Needed by: no planned work; the next re-sort run of these seven entries.

No question for the curator: `proposals.md` writes none for F-305, F-326, F-403 or F-411. The defaults that F-403's and F-411's words name already have their records: fork E1 in `coordinator/CLIMB-BATCH-35.md`, section 3; fork B1 in `coordinator/PLAN-history.md`, B.worker.2 of climb batch 36b; the `NOR` text in `coordinator/PLAN.md`, E.skeptic.3 of climb batch 35b's rung E.

## From the chunk "r2-whose" (`runs/round2/r2-whose/queue.md`)

None.

- No entry is held, so no entry's question goes to the queue.
- `proposals.md`, "Questions for the curator", writes five questions. None asks the curator for a decision. Each names its own reader: the coordinator (questions 1, 3, 4 and 5) or the ledger pass (question 2). `judgement.md`, "For the coordinator", lists them.
- The defaults that this chunk's words name already have their items on the queue: item 284 (F-62), items 212 and 621 (F-225, F-277), item 559 (F-372), item 564 (F-375), item 60 (F-75), item 9 (F-277's R-786), and `PLAN.md`, "Climb batch 15, listed for his review" (F-277's R-713). The forks that left the lists are in items 571, 578 and 604 and in `reviews/batch-35b-review.md`, "Record defaults".
