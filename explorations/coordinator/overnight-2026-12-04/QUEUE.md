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
