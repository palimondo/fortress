<!-- The checker's report on the re-sort chunk "sizes" (facts, 25 entries), night of 2026-12-04: each rewritten entry against its old line, plan.md, assessment.md, its rows, reports and code; the cold reader's answers against the source meaning; each failure classed (fidelity, comprehension: concept or wording, uncertain, coverage, rule); and each entry's old and new length with what the new text adds. -->

# Check of the chunk "sizes"

Read: `resort.md`, `writer.md`, `plan.md` (each entry's claims), `assessment.md`, `proposals.md`, `proposals.apply`, `clean.txt` (it matches the apply lines word for word), `splits/F-315/`, `proposals.rewrite`, `proposals.add`, `repoint.md`, `concepts.md`, `cold-read.md`; each entry's line in `FACTS.md` at `835caab15`; the rows that the entries name; and, by bounded reads, `MethodInstantiater.visitMethodInsn` and `interfaceByClassFile`, `InstantiationMap` (`Naming.foldSize`), `FnNameInfo.boundsFor`, `KindEnv.getType`, `CodeGen.generateTypeReference` at `a8e937ab8`, `OverloadSet` (`SizeLiteralStructure`, the skipped `extends` clause), `compiler/optimization/`, the tests `NatBigSizeWalk`, `NatRtBigSize`, `TypecaseTupleNamesCompiled`, `XXXTypecasePatternUntypedBinder`, `TypecaseTupleArmMixedBinderWalk`, `LiteralDefaultCompiled`, `NatBoundDisp`, `TypeBoundDisp`, and the report sections cited (`rung-size-range` 8, `rung-size-runtime` 12, `rung-popl-examples` 3 and 6, `rung-walk-evaluator-small-defects` "Decisions", `rung-generic-runtime` 1 and `record.md`, `perf-probes/nat/java.md` 1 and `REPORT.md` 7, `array-design.md` 2 and 9). Nothing was run.

Classes: **fidelity**; **concept** (a term the reader lacked); **wording**; **uncertain** (fidelity that a source settles); and, from `resort.md`, **coverage** and **rule**. Each failure of class rule is owed to the fix round.

## Verdicts

| entry | verdict |
|---|---|
| F-18 | rule (evidence kind); wording (3) |
| F-20 | wording (3); concept (contested) |
| F-25 | pass |
| F-35 | rule (evidence kind); wording (2) |
| F-36 | rule (body restates the opening); wording (3); concept (descriptor's two senses) |
| F-37 | wording (2) |
| F-38 | wording (1) |
| F-40 (merged) | coverage (claim 6's ground; carried by F-129's fix) |
| F-67 | fidelity (F-342's condition dropped); rule (P-40 without its subject); wording (2) |
| F-69 | rule (P-40 without its subject); wording (1); concept (an `XXX` test that pins a refusal) |
| F-71 | wording (opening) |
| F-268 | uncertain (R-?1: the checker's acceptance, its status) |
| F-315 (kept) | pass |
| F-?1 (new, from F-315) | rule (opening holds a second claim and the mechanism); wording (1) |
| F-376 | wording (2) |
| F-129 | fidelity (2: a dropped condition; the 0.9 ns without its spread); rule (P-41 without its subject); wording (2); concept (`reflect`) |
| F-134 | uncertain, settled: false today (`cast[\ZZ32\](0)`); wording (1); concept (`do … also` arm) |
| F-136 | wording (2) |
| F-140 | rule (2: opening holds two claims; P-40 without its subject); wording (1); concept (`XXX`, contested) |
| F-146 | pass |
| F-222 | pass |
| F-382 | wording (1) |
| F-384 | concept (`app`) |
| F-385 | uncertain, settled by reading (claim 4's route); wording (1) |
| F-417 | fidelity (opening broader than the compiled path, R-964); wording (1); uncertain (an unmarked choice) |
| F-176 | rule (P-55 without its subject) |
| rows | rule: R-962's claim cell 334 characters (limit 300); uncertain: R-?1 |

## Measures: what the text adds

Characters of each line, `- F-N ` included, old at `835caab15`, new from `proposals.apply` and `splits/F-315/`. The old 25 lines: 27,203; the new 24 numbered lines and the new entry: 25,743 (the writer's count, 27,246 and 25,789, differs only by its method).

| entry | old | new | Δ | what the new text adds, and its reason |
|---|---|---|---|---|
| F-18 | 1413 | 1418 | +5 | pointer words "(F-11, the cost of boxing)"; "with probe 1 in its section 9" (a fixed pointer). Nothing else. |
| F-20 | 942 | 1402 | +460 | F-140's claims 4, 8, 11 (came in); "R-387" for the return (the open row of walk's unchecked return, in place of the report's stale "R-22"); "Evidence: ..." and "Detail: ..." (shape); the source's words "instantiated at run time with numeric values" (ground of the opening, replacing the dropped "they check shapes"). Each keeps by the test. |
| F-25 | 946 | 934 | −12 | nothing |
| F-35 | 1166 | 1181 | +15 | `equalListStaticParams` (the name to search); "among them" (true: the census's 25 less the 17 operators, plus the missed `subarray`, is the 9). Keep. |
| F-36 | 489 | 895 | +406 | R-763 and R-764 observed (the fix of "a latent defect"); the by-reading limit for `dim`, `unit`, `opr`, with an F-39 pointer; `Naming.foldSize` (the fix of "only a literal size"). Keep, but see wording: the `dim`/`unit`/`opr` sentence never says the effect. |
| F-37 | 753 | 770 | +17 | nothing (the example moved to the body) |
| F-38 | 503 | 518 | +15 | nothing (R-410 became a pointer to F-68) |
| F-40 | 1856 | 0 | −1856 | merged into F-129 |
| F-67 | 996 | 1124 | +128 | F-342's claim 6 with `KindEnv.getType` and `NatValueZZ32Compiled` (came in); "at the declaration's parameter rather than the call" (R-307's notes; a reader looks for the fault where the error points: keeps); "(F-48, with the `Flag` example)" (pointer words). |
| F-69 | 740 | 749 | +9 | nothing |
| F-71 | 868 | 972 | +104 | "contested" (consistency); pointer words for F-134. Keep. |
| F-268 | 887 | 916 | +29 | F-315's claim 6 with R-?1 (came in). Keep. |
| F-315 | 1383 | 527 + 813 | −43 | split; the new entry adds nothing but the split's own words |
| F-376 | 1163 | 1119 | −44 | nothing |
| F-129 | 1785 | 1996 | +211 | F-40's claims 2, 3, 7, 8 (came in); the ground of "no optimization": `compiler/optimization/` holds only `Unbox.java`, which no compiler code calls (verified; a reader decides on it whether to look for an optimization: keeps); entry pointers for R-408, R-414, R-416, R-1173 (pointers). |
| F-134 | 644 | 924 | +280 | R-1067 with its report (came in, from F-384); "as `Leaf(i)`" (R-498's example, so that a reader does not read it against F-417's tuple names: keeps). |
| F-136 | 1703 | 1743 | +40 | F-129's claim 10 with `NatBoundDisp`, `TypeBoundDisp` (came in); "(by reading; R-499)" (the row that holds the unguarded kind). Keep. |
| F-140 | 1721 | 946 | −775 | nothing |
| F-146 | 1017 | 894 | −123 | nothing |
| F-222 | 517 | 533 | +16 | pointer words "(F-140, the range of a size)" |
| F-382 | 1101 | 1123 | +22 | "contested" (consistency) |
| F-384 | 1321 | 767 | −554 | nothing |
| F-385 | 1274 | 1258 | −16 | nothing |
| F-417 | 849 | 1177 | +328 | F-384's claims 2, 4, 5 with `TypecaseTupleNamesCompiled` and its report (came in); "Under walk" twice (scope). See fidelity: the compiled claim came in without its limit. |
| F-176 | 1166 | 1044 | −122 | nothing |

No added sentence fails the test of "What stays, and what is removed". No line number, no restated row message and no entry outside the chunk is written. `clean.txt` equals the apply lines.

## Coverage

Every claim number of `plan.md` stands where `proposals.md` says: kept, moved (F-140 4, 8, 11 to F-20; F-129 10 to F-136; F-315 6 to F-268; F-384 2, 4, 5 to F-417 and 7 to F-134; F-40 2, 3, 7, 8 to F-129; F-342 6 into F-67, the giver keeping it), or removed. The removals, checked by the writer's question and by `git grep -w` over the skills, PLAN, the review queue, the tools and the tests:

- F-20 claims 2 and 3; F-136 claim 8; F-140 claim 10; F-315 claims 1 and 9; F-384 claim 6; F-40 claims 1, 4, 5: no live file cites them for the claim, and no decision turns on them (F-129, F-301, "contested", F-268 or the openings hold what a reader needs). F-12's pointer to F-40 is cut, as `repoint.md` says.
- **F-40 claim 6 (coverage).** "A call dispatched on a size cost about 4 to 20 ns more than a resolved one", on the unbuilt designs; the map moves it to F-129. The writer removes it because "claim 7's measure of the built dispatcher answers the same question for today's code". It does not: claim 7 measures only the lookup of a literal size's descriptor, and F-129 dropped the context that answers the question, "on a dispatched call of about 23 ns" (`rung-size-runtime/REPORT.md` section 12). The removal holds once F-129 keeps that context (F-129, fidelity 2 below); without it a worker who weighs dispatching on a size in a hot loop has no measure. The writer also gives claims 5 and 6 of F-40 as removals without listing them under "Departures from the map".
- The claims kept against the map's cut (F-18 7, F-25 4, F-35 5, F-40 3) are cited by live files (P-84 and review-queue item 320; review-queue item 36) or are evidence that a decision needs (F-25's runs). They stay rightly.

Repoints: `repoint.md` and `splits/F-315/repoint.md` are right as far as I checked (`sources.md:1007` twice, `review-queue.md:610`; F-74 to F-20; F-12's pointer cut; F-342's claim 6 cut at landing). `review-queue.md:482` (item 461) and `PLAN.md:123` keep their citations, rightly: F-140 still states both halves of R-962 as pointers, and F-134 keeps the untested `typecase` clause in a task arm.

## Entries

### F-18
- Fidelity: unchanged. Claim 7 stays (P-84 cites F-18 for way A4).
- Rule: no evidence kind. Its sources give one: probe 1 read the class files with `javap` (`array-design.md` section 9), and `Unbox.java` and the stub are read in the code. Add: "Observed in probe 1's class files with `javap` (`coordinator/array-design.md` section 9); the two traces read in the code."
- Comprehension (wording):
  - "stamps an `RR64` instance with a `double[]` field": the reader could not tell an `RR64` object from an instantiation at `RR64`. Write "A class loader that would give an instance class a `double[]` field for `RR64` elements, way A4 of array decision A, which P-85 leaves open, does not exist and is unmeasured." (P-85 leaves decision A open: review-queue item 320.)
  - "expando": write "an empty stub, `if (false)`, whose comment promises 'all the magic expando-stuff'" (`array-design.md` section 2 quotes it).
  - The `⟦ ⟧` names: concept, already in `concepts.md` ("instantiation, instance class, template").

### F-20
- Fidelity: the walk claims from F-140 hold (`NatBigSizeWalk` reads 3000000000 and 4294967295 exactly at a `ZZ64` return; the return case is the skeptic's probe, `rung-size-range/REPORT.md` section 8; R-387's notes hold walk's switched-off return check, `if (true || t.typeMatch(x))`). "they check shapes" is rightly cut: `trait-parameters.tex` "Nat and Int Parameters" says only "instantiated at runtime with numeric values".
- Wording, and a near-fidelity point: "where P-173 makes it a `ZZ32`; which reading holds is contested (R-962)" frames the contest as two readings. R-962's notes and review-queue item 461 give three outcomes for a size of 2^31 or more: refused where the class loads, `IntegerOverflow`, or not a `ZZ32` (a `ZZ64`). The reader could not tell what is contested. Write: "A size used as a value is a `ZZ32` up to 2^31-1 and a `ZZ64` above, with no wrap. P-173 makes a size read as a value a `ZZ32`; for one of 2^31 or more, whether it is refused, raises `IntegerOverflow` or is a `ZZ64` is contested (R-962)."
- Wording: "`tests/NatBigSizeWalk` gates the reading of a size": write "gates the exact reading of a size above 2^31-1 (3000000000 and 4294967295)".
- Wording: "its store's factory": write "the factory of its Java store, `makeJavaArrayStore`" (R-527's claim).
- Concept: "contested" (records part; in `concepts.md`). Note for the skill writer, not this chunk's to fix: `interpreter.md:26` says "Assert no value for it in a test" for such a size, while `NatBigSizeWalk` asserts it.

### F-25
- Pass. The reader's one doubt, whether "safe on four threads at once" limits the claim, comes from the opening as it stood; optional: "safe when threads load it at once, as tested at four threads".

### F-35
- Fidelity: unchanged; the census stays (review-queue item 36 cites it). "among them" is right (25 − 17 + 1 = 9).
- Rule: no evidence kind. Its source gives one: the export checker's refusal was observed in the probe `pNatExp` (`perf-probes/nat/REPORT.md` section 7, capture `05-exportchecker.out`); the 9 were read in the api. Add it.
- Wording: "A component that declares such a function keeps the api's dead size" reads as a fact; the writer meant a requirement. Write "must keep".
- Wording: "a size that reaches no type, name or value is no error (P-40)" drops P-40's subject, a size that inference leaves unknown; the reader could not parse "reaches a name". Write "since P-40 makes a size that inference leaves unknown an error only where it reaches a type, a name or a value, and in the api these sizes reach none".

### F-36
- Fidelity: the two corrections hold. `boundsFor` returns the size parameter itself for `KindNat` and `KindInt` and a type argument for every other kind (read); `InstantiationMap` calls `Naming.foldSize` on a size spelled as an operation (read); R-763 and R-764 observe the `bool` case.
- Rule: "So a `bool`, `dim`, `unit` or `opr` parameter gets a type argument" restates the opening. Cut it; the next two sentences name the kinds.
- Wording: "the effect is by reading only: the checker refuses to infer ... (F-67), and an `opr` argument stays a name ... (F-39)" never says the effect, and it lists `bool` under the three others. Write: "For `dim`, `unit` and `opr` the type argument is known by reading only, and no run shows its effect; the checker refuses to infer a `dim` or `unit` argument (F-67), and an `opr` argument stays a name known only at compile time (F-39)."
- Wording: the reader could not see how a code-generator method stops the checker (R-764). Write "the checker, which calls `FnNameInfo.normalizedSchema`, stops on a method's `bool` argument written at the call (R-764)" (R-764's notes).
- Wording and concept: "needs no descriptor" then "takes the size's descriptor from `RTTIsize.of`" read as a contradiction. Write "A size parameter's symbol stays in the template's mangled name, so the name needs no descriptor object; when the class loader makes the instance, it replaces the symbol ...". Concept: "descriptor" has two senses in this chunk, a JVM type descriptor (`LT;`, F-18) and the run-time descriptor object (`RTTIsize.of`); `concepts.md` defines only the second. Define both in `compiler.md`, "The runtime".
- Wording: "gives a size parameter a size argument": write "gives a size parameter itself as its static argument".

### F-37
- Fidelity: unchanged; the departure (R-340 stays) is sound: R-340's notes list "a size read in a clause" among the same crash, and F-382's opening would not lead a reader to it.
- Wording: the reader saw R-340 described otherwise in `compiler.md` (a `label` block). The row covers both. Write "(R-340, a crash, 'Error trying to close method scope', that several forms share)".
- Wording: "clauses that need a coercion": write "whose clause values are coerced to the declared return type, as integer literals to `ZZ32`" (R-340's claim).

### F-38
- Fidelity: unchanged; the pointer to F-68 is right (F-68's opening).
- Wording: the reader could not tell whether skipping a size parameter's `extends` clause is a defect. The code says why (`OverloadSet`: "a size has no bound its descriptor could meet, so its extends clause is skipped"). Write "It skips a size parameter's `extends` clause, which no size's descriptor could meet".

### F-40, merged into F-129
- Coverage: claim 6, above. The rest is placed as `proposals.md` says; the merge note is complete.

### F-67
- Fidelity: F-342's claim 6 came in without its condition. `KindEnv.getType` gives a `nat` parameter that is one of a numeral coercion's four numbers the type `ZZ`, not `ZZ32` (`isExact`; F-342's next words, P-173, P-174). F-67's opening calls every `nat` and `int` parameter "the sizes", so "A size parameter read as a value is a `ZZ32`" reads as covering those four. Write "A size parameter read as a value is a `ZZ32`; one of a numeral coercion's four numbers is not a size, and is a `ZZ` where nothing fixes a type (F-342)". Or drop "the sizes" from the opening.
- Rule: "It builds P-40." has no subject (`resort.md`: "It builds P-N", with its subject); the reader could not tell what P-40 decided. Write "It builds P-40, the curator's decision that sizes are checked and that a size which inference leaves unknown is an error only where it is used."
- Wording: R-307 is a defect, but "The checker refuses to infer ... (R-307, ...)" reads as a property; the reader could not tell whether the refusal or its place is the fault. Write "The checker does not infer a `bool`, `dim` or `unit` static argument, a defect, and reports it at the declaration's parameter rather than the call (R-307, `XXXNatBoolChecker`)."
- Wording: "It compares no `bool` arguments in the exclusion of instantiations (F-48, with the `Flag` example)" lost what follows. Write "..., so two instantiations that differ only in a `bool` argument pass it and stop in code generation (F-48, R-406)".

### F-69
- Fidelity: unchanged.
- Rule: "It builds P-40." without its subject (as F-67).
- Wording: with "open" cut, nothing says that dropping the arm is the fault; P-40 refuses such a call. Write "Where the unknown size is in the arm's own parameter types, the checker drops the arm instead of refusing the call, as P-40 asks (R-400)."
- Concept: an `XXX` compiled test that pins a correct refusal (`XXXNatUnknownSize*`; F-140's `XXX` tests too). The reader knew only the core definition, "asserts the answer that the specification gives, and fails today". `tests-writing.md` line 107 has the case; the definition at line 12 should say it (the `fortress-repo` core or `tests-writing.md`).

### F-71
- Fidelity: R-1209 is CONTESTED and now says so; the rest unchanged.
- Wording: the opening "only the clause-binding form runs on both paths" lets a reader think that the shorthand does not compile at all, while the body says a shorthand clause that does not use `x` as a `T` passes. Write "**Of the `typecase` forms that give a variable a clause's type, ..., only the clause-binding form gives it on both paths.**"

### F-268
- Fidelity: the emission holds (`generateAnyTypeReference`). The new limit is right by reading `CodeGen.generateTypeReference` at `a8e937ab8` (`:6796-6817`: the `SelfType`, `BottomType` and `AbbreviatedType` branches are empty and fall to the `CompilerError`).
- Uncertain: R-?1's claim says "where the checker accepts the clause". No source shows it: the rung and the writer read the code generator only, and old F-315 said only "is refused". A compile of `trait H[\T\] end` with `object O extends H[\Bottom\] end` settles it; until then, cut those words from the row's claim. Its status: the row template gives `NEGATIVE-VERIFIED` to a row that "the specification settles and the reproducer confirms"; this row has neither a run nor a cited sentence of `traits.tex` that admits `Bottom`, `Self` or an abbreviated type as an `extends` clause's static argument. The same compile, and that sentence, settle it; the writer rightly asks the coordinator.
- Comprehension: R-?1 is a label until the coordinator numbers it; the conflict with `compiler.md:84` (R-889) is the skill's, which `concepts.md` lists rightly.

### F-315 (kept)
- Pass. The `forbid` clause and R-890 as before; the split's two subjects change apart.

### F-?1 (the new entry from F-315)
- Fidelity: unchanged (claims 4, 5, 7, 8; "which a varargs call stopped" is history; claim 9's "still" was false, F-34 now gives 0 refused).
- Rule: the opening holds a second claim and the mechanism: "...: its guard of modifiers, which functions and methods share, admits `test` and `override`." Write "**The code generator compiles a function or a method declared `test`.**" and open the body with "Its guard of modifiers, `CodeGen.fnDeclCompilableModifiers`, which functions and methods share, admits `test` and `override`, read in the code."
- Wording: "F-34's measure of the one library, which refuses no declaration": the reader could not tell what refuses. Write "in F-34's measure, by which the code generator refuses no declaration of the one library".

### F-376
- Fidelity: unchanged; the opening now names the principal declaration's static parameter (right; the old "its own range" read as the arm's).
- Wording: R-699 has no few words; the reader could not tell what goes wrong. Write "A dispatcher whose range is no static parameter has no such cast, and its generic arm can fail verification the same way (R-699)" (R-699's claim).
- Wording: the test sentence. Write "Its call at `Box[\Square\]` fits `keep[\T\]` and `Box`'s `keep(self)`; by F-408's rules, read and not observed in a run, the checker takes `keep(self)`, the more specific by its declared parameter type."
- Concept: "principal declaration", in `concepts.md`.

### F-129
- Fidelity 1 (a dropped condition): "A program whose sizes are known at compile time loads, dispatches and runs compiled." lost "apart from the open cases below", and R-962, two sentences on, is such a program that does not run. Write "..., apart from the open cases below."
- Fidelity 2 (stronger than the evidence): "its dispatcher's lookup of a literal size's descriptor measured 0.9 ns, once" drops that 0.9 ns is the median of six runs from −2.2 to 7.0 ns, on a dispatched call of about 23 ns, with 1.3 ns and 2.6 ns by other derivations (`rung-size-runtime/REPORT.md` section 12). Read alone, 0.9 ns looks exact. Write "its dispatcher's lookup of a literal size's descriptor measured 0.9 ns in one measurement, the median of six runs from −2.2 to 7.0 ns, on a dispatched call of about 23 ns". This also carries F-40's claim 6 (Coverage).
- Rule: "It builds P-41." without its subject. Write "It builds P-41, the curator's decision that a size travels at run time as a descriptor object."
- Wording: "the size probes' two designs that were not built" names neither; the reader could not tell what was compared. Write "On the size probes' two designs that were not built, descriptor classes stamped for each size (A) and a class for each number (B) (`perf-probes/nat/size-cost.md` section 1), ...".
- Wording: "(`MethodInstantiater.visitMethodInsn`, by reading)" reads as if the `Error` itself was never seen; it was observed in the skeptic's probe (`rung-size-range/REPORT.md` section 8). Write "(the route read in `MethodInstantiater.visitMethodInsn`; the error observed in a probe)".
- Concept: `reflect` and the `NatReflect` jar (F-129 alone; define in the entry in a few words, or in `library.md`). "Opening" is in `concepts.md`.
- Settled: "no optimization uses a size" holds by reading (`compiler/optimization/` holds only `Unbox.java`, named by no other source file); `makeSize` is written in `visitMethodInsn`'s `natMethod` branch.

### F-134
- Uncertain, settled by reading: "`cast[\ZZ32\](0)` still throws, because a numeral is not a `ZZ32`" is false today. Its source is `rung-generic-runtime/REPORT.md` section 1 and `record.md`, from when a compiled numeral was an `IntLiteral`. R-79 is FIXED: an integer numeral where nothing fixes a type is a `ZZ32` on the compiled path, and the gated `compiler_tests/LiteralDefaultCompiled` asserts that `7` at a parameter of type `Object` takes a `typecase`'s `ZZ32` clause; `cast`'s parameter is `x: Any`, which P-173 and F-342 treat as `Object`. So `cast[\ZZ32\](0)` takes the `ZZ32` clause. Cut the sentence (a compiled run of `cast[\ZZ32\](0)` confirms it). R-426's notes say the same stale thing; that row is not this chunk's.
- Fidelity otherwise: R-340 rightly cut from the pattern's name (R-498 alone holds it); R-1067 came in rightly.
- Wording: "constructor pattern": R-498 says "a name bound inside a `typecase` clause's pattern". Write "A name bound inside a clause's pattern of an object, as `Leaf(i)`, ...".
- Concept: the `do … also` construct and its arms: the `fortress-repo` core, "Parallelism and mutable state". The word "arm" has three senses in this chunk (an overload's declaration, a `typecase` clause, a `do … also` branch); `concepts.md` defines only the first.

### F-136
- Fidelity: unchanged; claim 10 came in; claim 8's removal holds (the call by position and `Dispatch*ArmRungG` carry it).
- Wording: "(F-45, the same limit by reading)": F-45 says only that, by reading, the call at the dispatcher's static arguments is not built for an `opr` or `nat` parameter. Write "(F-45: by reading, not built for an `opr` or `nat` parameter)".
- Wording: "a concrete generic bound, sized or a type instance": write "a bound that is a generic type at fixed arguments, as `f[\A extends Vctr[\ZZ32,3\]\](a: A)`" (`NatBoundDisp`; `TypeBoundDisp` at a type).

### F-140
- Fidelity: unchanged in what stays; claims 4, 8 and 11 are at F-20; claim 10's cut is carried by "contested".
- Rule: the opening holds two claims, one per path, joined by "and". Write "**A `nat` or `int` size outside its kind's range is refused, by the compiled checker and by walk.**", and the body "The compiled checker refuses one that is a literal or folded from literals; walk refuses one where it binds it to a static parameter."
- Rule: "It builds P-40." without its subject (as F-67).
- Wording: `NatRtBigSize` is not a refusal (it compiles, reads 2147483647 and dispatches on sizes up to 4294967295); the reader could not tell what it gates. Write "..., and `NatRtBigSize`, which compiles and dispatches in-range sizes above 2^31-1".
- Concept: the `XXX` test that passes by a refusal (F-69); "contested".

### F-146
- Pass. Unchanged in meaning; the pointer to F-140 for R-675 is right. The reader's question, what to do while R-683 is contested, is the concept "contested".

### F-222
- Pass. R-675's notes hold "a power it cannot compute stops the run"; the negative exponent's Java exception was observed (`rung-popl-examples/REPORT.md` section 6).

### F-382
- Fidelity: unchanged; "contested" added rightly.
- Wording: "as the team's binding form" collides with F-71, where "the binding form" is `typecase x = e of`; the reader read one term with two referents. Write "the disambiguator spares it and rewrites the arm into a pattern that binds it, a form of the team's own tests".

### F-384
- Fidelity: unchanged in what stays; the split's moves are placed rightly.
- Concept: "the one library's `app`" (F-384, F-417; F-386 holds it); define where the one library's components are described, or give its signature in a few words.

### F-385
- Uncertain, settled by reading (the writer's question, which the assessor and I answer alike): claim 4's route does not hold. A generic object's instance name holds `⟦`, so `visitMethodInsn` takes the `xlationForGeneric` branch and chooses `invokevirtual` for an object generic, with no class-file read and no `Class.forName`; the fallback to `Class.forName` serves a generated class whose name holds no `⟦` (read at `835caab15`; the code's own comment on `interfaceByClassFile`). So "such as a generic object's ... the loader loads it as before" is false by reading; whether a generic object that lists a self-typed trait first runs such a body is untested. Write "A class that the loader generates under a name with no `⟦` has no class file, so the loader falls back to `Class.forName`, which loads it; a generic object's call takes the opcode from the loader's generic translation data, without a load. No test runs a generic object that lists a self-typed trait first." The compiled test the writer names, the generic twin of `SelfTypeParameterReceiverRun`, settles the outcome. R-1052's note carries the same sentence and changes with it.
- Wording: "as R-1052 did": write "with R-1052's `ClassCircularityError` at load" (if the sentence stays).

### F-417
- Fidelity: the opening now says "On both paths, ... binds each plain name", and the example `(first, ZZ32) => first` stands beside it. On the compiled path only a name written with its type binds: `TypecaseTupleNamesCompiled` has only `(s: String, n: ZZ32)` and `_: String`, and R-964 (NEGATIVE-VERIFIED, gated by `XXXTypecasePatternUntypedBinder`) records that a tuple pattern with an untyped binder, `(x, y: ZZ32)`, stops the code generator; R-1064's notes add that compiled, over an `Any` selector, the checker refuses a tuple arm of undefined names as unreachable. The old F-384 claimed only `forTypecase`'s binding. The reader saw the conflict with `compiler.md:156`. Write the opening "**A `typecase` clause whose pattern is a tuple binds its names to the elements of a tuple value, by position, on both paths.**", and the compiled sentence "On the compiled path, `CodeGen.forTypecase` binds each name written with its type, as `(s: String, n: ZZ32)`; a name without a type stops the code generator (R-964)."
- Wording: "The pattern has no type name and two or more bindings": the reader could not tell a condition from a description. Write "Under walk this holds where the clause has no name of its own, the pattern is a tuple of two or more elements with no type name before it (unlike `Leaf(i)`), and the value a tuple" (`rung-walk-evaluator-small-defects/REPORT.md`, "What changed and why": "where the clause has no name"; the entry drops that condition, old and new).
- Uncertain: "where the pattern or the value is no such tuple, a single name takes the whole value" is decision 2 of that report, taken "as fork W1 gives it". If fork W1 is a worker's choice, `resort.md` asks it marked ("the rung's choice, decision 2"); the report's "Decisions" section and the brief that set fork W1 settle it.

### F-176
- Fidelity: unchanged; walk's mechanism went to R-767's notes, which hold `IntNat.unifyStaticArg`.
- Rule: "It states P-55." has no subject and reads oddly ("I read it as P-55 adopts this text"). Write "P-55, the curator's decision on arithmetic in a size, takes this rule."

## Rows

- R-307, R-763, R-764, R-1052: only their `F-N` and `P-N` cut, each with words (`tests/NatReflectTest.fss`, `FnNameInfo.boundsFor`). No limit exceeded (819, 853, 1000, 631 characters; notes 461, 402, 556, 289). Their text agrees with the entries that name them. R-1052's note keeps F-385's unsettled sentence; it changes with F-385 (above).
- **R-962 (rule).** "since the curator's decisions on numerals and on sizes make a size read as a value a `ZZ32`" takes the claim cell from 297 to 334 characters; the template allows 300. Write "since a size read as a value is a `ZZ32` by the curator's decisions" and cut ", at run time," from "raises `java.lang.Error`, 'Not in range for ZZ32', at run time, which no `catch` sees" (the claim already says "on the compiled path" and "dies at"): 297 characters. Line 1,069, notes 591: within limits.
- **R-?1 (uncertain).** No `F-N` or `P-N`; 812 characters, notes 435, claim 241; its file and lines hold at `a8e937ab8`. The checker's acceptance and the status: see F-268.

## Concepts the reader lacked, beside `concepts.md`

- An `XXX` compiled test that pins a correct refusal (F-69, F-140): `tests-writing.md`'s definition of an `XXX` test.
- "descriptor" in its two senses (F-18, F-36): `compiler.md`, "The runtime".
- "arm" in its three senses, and the `do … also` construct (F-134): the `fortress-repo` core.
- `typecase` patterns: a tuple pattern, a pattern of an object (`Leaf(i)`), a plain name (F-134, F-382, F-417): the interpreter or the core's language section.
- `reflect` and the `NatReflect` jar (F-129); the one library's `app` (F-384, F-417).

## For the skill writer, beside `concepts.md`

- `.claude/skills/fortress-repo/references/interpreter.md:26` says to assert no value for a size of 2^31 or more under walk, while the gated `tests/NatBigSizeWalk` asserts 3000000000 and 4294967295 (F-20). One of the two needs a word; it is the curator's R-962.
- `compiler.md:156`, "Walk stops on the same clause when it evaluates the `typecase`" (R-964): walk now binds a name beside a type and two names (`tests/TypecaseTupleArmMixedBinderWalk.fss`, F-417). Whether walk still stops on R-964's own `(x, y: ZZ32)` is not read here; a walk run of it settles the sentence.
