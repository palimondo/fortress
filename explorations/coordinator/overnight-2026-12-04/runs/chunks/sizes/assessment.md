<!-- The assessor's settlements for the re-sort chunk "sizes" (28 entries of FACTS), night of 2026-12-04: for each entry, each item that plan.md, remains.md, the map's section 8 and the checks of 2026-11-24 raise, settled by a bounded read with its source; each check that fails, quoted; each claim where the map and resort.md differ; and the entry's disposition. -->

# The chunk "sizes": the assessment

Base: `main` at `a8e937ab8` (FACTS and the ledger last changed at `1f884140f`). Read: `plan.md`, `sizes.md`, `remains.md` whole, the map's section 8 and `stale-claims.md` for each entry, each named ledger row, and bounded parts of the code, tests, specification and reports named below. Nothing was run. The frame is `resort.md`, "The assessor's part": a check that passes has no line; a fail is quoted.

Dispositions: keep 3 (F-41, F-68, F-135); reword 14; reorganize 10; investigate 1 (F-385). All but the three kept go to rewrite.

## Settlements that cross entries

- **"No optimization uses a size" (F-20 claim 2, F-40 claim 8; section 8, `stale-claims.md` F-20).** Holds today, by reading at `a8e937ab8`: `compiler/optimization/` holds only `Unbox.java`, which reads no static argument and is called from no compiler code (only `fib_tests` names `Unboxed` classes); in `CodeGen.java` every `IntArg` site emits a descriptor (`generateTypeReference`), tests whether a static argument is generic, or builds a numeral coercion's call from its four numbers, which are not sizes at run time (R-962's notes). The class loader folds a size (`Naming.foldSize`, called from `InstantiationMap`), which computes, not optimizes. The writer states it as "by reading" with this tree's classes, in F-129 (the merge's owner); F-20 keeps no copy.
- **R-962 is CONTESTED (F-129 claim 5 against F-140 claim 9; section 8; `stale-claims.md` F-129).** The row's status is CONTESTED at the base: whether such a read is refused where the class loads, raises `IntegerOverflow`, or is not a `ZZ32` (R-962's notes; review-queue item 461). F-129 states it as plain fact: fails consistency. The compiled half of F-140 claim 9 restates F-129 claim 5, and its walk half restates F-140 claim 4 (which moves to F-20). One owner: F-129 for the compiled read, with "contested"; F-140 claim 9 becomes a pointer.
- **CONTESTED rows named without the word (F-382: R-1064; F-71: R-1209; section 8).** Settled: each entry says "contested". Ground: R-1064's notes, "Unsettled: the grammar makes `(TypeList)` types, the note defers patterns to a proposal (`typecase.tex:15`), and no decision covers the form"; R-1209, "it is the curator's question (PLAN, parked, judge-review.1)". Without the word a worker would take the behaviour for a defect to repair. The chunk's own F-140 (R-962) and F-146 (R-683) already say "contested", so the chunk is consistent only with it.
- **R-675 stated three times.** F-140 claim 6, F-146 claim 7 and F-222 claim 4 each give the class loader's unchecked computed size (R-675) as a limit of their own claim. `resort.md`: "a limit that another entry holds is a pointer to that entry". Owner by subject: F-140 (size range); F-146 and F-222 point to it. F-222's own case, "stops on a negative exponent with a Java exception", is not in R-675's text (its notes give a power that it cannot compute, `2^k` at k = 5000): the writer keeps it as F-222's bare verdict with R-675, or adds it to R-675's notes.
- **Rows that name an entry of the chunk, so rewritten whole (`resort.md`, "Defects and ledger rows"):** R-307 (F-129), R-763 (F-129, F-36), R-764 (F-36), R-962 (F-140; also P-173, P-40), R-1052 (F-385). Found with a grep of the ledger for the chunk's numbers.
- **POSITIVE-VERIFIED row:** R-214, named only by F-20 (claim 4). The entry keeps the measurement; `proposals.md` lists R-214 for the coordinator to close.
- **Pointers outside the chunk that this chunk's changes make wrong (for `repoint.md`, "FACTS and POSITIONS, for the applier"):**
  - F-12 cites "(F-40, what a size costs at run time, whose sized loop pays the same check)". That claim (F-40 claim 4, the loop's per-element cost) is cut by the map, so `record.py merge` would repoint F-12 to F-129, which will not hold it. The pointer is cut, or goes to the transaction-check entries (F-358, F-374).
  - F-74 cites F-140 for "A size used as a value is a `ZZ32` up to 2^31-1 and a `ZZ64` above". That is F-140 claim 4, which moves to F-20: F-74 should cite F-20.
  - P-40 cites F-140 for "the bound on both paths" (claims 1 and 3), and P-41 cites F-129 for "what runs and its open rows": both stay valid.
- **Live files that cite a claim the map cuts (`resort.md`: "A claim that a live file ... cites or restates is not removed").**
  - F-18 claim 7 (way A4 of array decision A does not exist and is unmeasured): P-84 cites it, "a loader that would, way A4 of array decision A (P-85), is unmeasured (F-18)"; review-queue item 320 cites it too. It stays.
  - F-35 claim 5 (the census of 2026-09-21 found 25 and missed the three-dimensional `subarray`): review-queue item 36 cites F-35 for "the census's 25, and the three-dimensional `subarray` that it missed". It stays, or the item is repointed to `perf-probes/nat/REPORT.md` section 2, which its Home already names (`repoint.md`).
  - F-385 claim 3 (the class-file read keeps no cache): PLAN.md, the line on climb batch 33's rung Q, restates it citing F-385. It stays.

## F-18 — reword

- Plan: rewritten in place; claim 7 cut (plan).
- Settled: the loader's "expando" stub is at `InstantiatingClassloader.java:169` today (the entry cites `:168-172`); `Unbox.java` lists the four cases and names no loader (read). The pointer "`coordinator/array-design.md` section 2 (probe 1)": section 2 states the property and cites the probe, which is in section 9 ("The probes behind §2 and §6"); name both.
- Map against rule: claim 7 is cited by P-84 and review-queue item 320 (above), and changes a decision (whether array decision A's way A4 has anything built to start from). It stays, as a limit.
- Fails:
  - Opening (shape): two claims, "makes the class of a generic instantiation at its first use, by rewriting the template's bytecode with ASM, and the rewriting only renames, so it gives no instance a `double[]` field".
  - Line number: "`runtimeSystem/InstantiatingClassloader.java:168-172`". Name the class alone.
  - Ownership: the entry mixes the loader's instantiation (claims 1 to 4), the team's unboxing traces (5, 6) and walk (8); the map keeps all as F-18's, and claims 5 and 6 serve as evidence of the team's intent for array decision A. No move needed; the writer orders them as further claims and evidence.

## F-20 — reorganize

- Plan: rewritten in place, owner of "walk: sizes"; takes F-140 claims 4, 8 and 11.
- Settled: "no optimization uses a size" (above). The source `trait-parameters.tex:96` reads "These parameters are instantiated at runtime with numeric values"; "they check shapes" is not on that line (an inference from the dispatch claims).
- Map against rule: the claims file gives claim 1 the subject "the specification: sizes" (F-176's) and claim 2 "the compiled runtime: sizes" (F-129's after the merge, which takes F-40 claim 8, the same claim); the map's line gives all seven "walk: sizes". As walk's owner F-20 keeps claims 4 to 6 and the three that come in; claim 2 is held by F-129 and is cut here (F-129 holds it), claim 3 is a list of two pointers to compiled-path entries that changes no walk decision, and claim 1 is a condition at most.
- Coming in from F-140: claim 4 (walk reads and computes a size exactly, a `ZZ32` up to 2^31-1 and a `ZZ64` above) with `tests/NatBigSizeWalk` and `rung-size-range/REPORT.md` sections 6 and 12; claim 8 (R-527, no test: the row says no gated test can tell the stop from a refusal); claim 11 (a `ZZ32`-declared return passes such a size on as a `ZZ64`), whose evidence is the skeptic's probe in `rung-size-range/REPORT.md` section 8 and item 15 of section 12, no gated test. For claim 11's row see F-140.
- R-214 is POSITIVE-VERIFIED: keep the measurement, list the row.
- Fails:
  - Opening: a pointer number and two subjects, "they check shapes, and no optimization uses them (F-40, what a size costs at run time)".
  - Restated rows: R-23's message "Cannot unify … with ArrayType" and R-254's "a `ProgramError`, "Failed to find any matching overload", that no `catch` takes"; both rows hold them. Bare verdicts.
  - Line number: "`Specification/basic/trait-parameters.tex:96`"; name the section, "Nat and Int Parameters".
  - Ownership: claim 2 and claim 3 as above.

## F-25 — reword

- Plan: rewritten in place; claim 4 (5 of 5 failed before the lock, 5 of 5 passed after) cut as history.
- Settled: `InstantiatingClassloader.loadClass` holds `getClassLoadingLock(name)` (read, `:252`); `gate.md`, "The atomic runs", lists `FirstLoadThreadsRungG` and runs each program three times at four threads.
- Map against rule: claim 4 is the evidence that the test catches the race it guards (it failed every run without the lock). A worker who decides whether to trust the gate's atomic run against a reintroduced race needs it: it stays as evidence, short ("observed: without the lock it failed 5 runs of 5 at four threads").
- Fails:
  - Closed row: "(R-417, fixed)". `resort.md`: a closed row's number is cut unless it is the entry's evidence; the test is the evidence. The property (no race under the lock) stays.

## F-35 — reword

- Plan: rewritten in place; claim 5 cut (history); claim 6 a defect with no row (section 8; `remains.md` section 3).
- Settled, claims 1 to 3: the api declares the five `subarray` methods with their offsets (`FortressLibrary.fsi`, three one-dimensional, one two-, one three-dimensional) and `Rank`, `Indexed1`, `Indexed2`, `Indexed3` with `nat n`; `Rank1 extends { Rank[\1\]}` (read).
- Settled, claim 6 (no row): not a defect. The export checker's `equalListStaticParams` compares two static-parameter lists by length, name and kind (`perf-probes/nat/REPORT.md` section 7, which reads the report as the expected answer to decision F's question 2: "an ordinary error at the api ... E3 (delete the dead parameters) is what makes it go away"). The team built the comparison; "Export Statements" names no static parameter (R-836's spec cell, "silent"). By `resort.md` ("a limit, kept in the entry, where neither [the specification nor the team's design] asks for the case"), it stays a limit of F-35 with its meaning for the work (a component must declare the api's dead size too), and no new row. This departs from the map, which sends it to a new row.
- Map against rule: claim 5 is cited by review-queue item 36 (above).
- Fails:
  - Line number: "`FortressLibrary.fsi:1363`"; keep "`Rank1 extends Rank[\1\]`" alone.

## F-36 — reword

- Plan: rewritten in place; claim 2 a defect with no row.
- Settled, claim 1: `FnNameInfo.boundsFor` returns the size parameter itself for `KindNat` and `KindInt`, and a type argument (the bound, or `Object`) for every other kind (read).
- Settled, claim 2's row: the `bool` case has two rows. R-764: the checker stops on a method's written `bool` static argument, since `normalizedSchema` replaces each static parameter by `boundsFor`'s type argument; R-763: a value whose type has a `bool` argument stops at run time, 'NoClassDefFoundError: true$RTTIc', its notes naming `boundsFor`'s type argument (F-36). So the defect is not latent for `bool`. `dim` and `unit` are refused for inference (R-307); `opr` stays a compile-time name (F-39); for these the type argument is a by-reading limit.
- Settled, claim 3: "Only a literal size reaches the class loader" goes beyond the code: the loader receives a size spelled as a name or an operation and folds it (`InstantiationMap` calls `Naming.foldSize`), and R-675 is a size it computes. What holds: the template's mangled name keeps the size's symbol, the loader replaces it and folds the operation, and the resulting numeral's descriptor comes from `RTTIsize.of` (F-129).
- Fails:
  - Consistency: "the checker refuses the first three by name (F-67)". F-67 says the checker refuses to infer a `bool`, `dim` or `unit` static argument, and its history records the correction of "refuses a `bool`, `dim` or `unit` parameter by name" to that refusal (clarity pass of 2026-10-22); R-763 and R-764 show `bool` arguments written and passed. Fix from F-67 and R-307.
  - Evidence: "a latent defect" (R-763, R-764 observed it).
  - Scope: "Only a literal size reaches the class loader" (above).

## F-37 — reorganize

- Plan: split; claim 3 (R-340) to F-382.
- Settled (`remains.md` section 1, the part's tests and pointers): claim 3 has no test or report pointer of its own in F-37; its reproducer is R-340's (`XXXTypecaseBodyCoerceRungG`). `NatRtCase`, `NatRtCaseGen` and `size-probes.md` section 4 serve claims 1 and 2 and stay.
- Map against rule: F-382's opening, as it will stand, is about a `typecase` arm's names; a reader who looks for "a `typecase` that is a whole function body with coerced clause values crashes code generation" is not led there. R-340's notes list "a size read in a clause" among the same crash, so claim 3 limits F-37's own claim. It stays in F-37 as a bare verdict with R-340 (a departure from the map), or, if the writer moves it, it needs an entry whose opening names the code generator's `typecase` body and coercions (none exists in the chunk; F-373, chunk runtime, cites R-340 for a `label` block).
- Fails:
  - Opening: an example, "such as `Vec[\ZZ32,3\]`".

## F-38 — reword

- Plan: stays as it is. Not keep: it holds a line number and a closed row.
- Settled: the dispatcher skips a size parameter's extends clause in `OverloadSet` ("a size has no bound its descriptor could meet, so its extends clause is skipped", now near `:1560`). Tests exist.
- Map against rule: claim 2, "The checker's return-type rule compares the arms' own sizes (R-410)", is F-68's claim (subject "the checker: sizes"); R-410 is FIXED. A pointer to F-68 replaces it.
- Fails:
  - Line number: "`compiler/OverloadSet.java:1561-1562`".
  - Closed row and ownership: "(R-410)" (FIXED), restating F-68.

## F-40 — reorganize (merged into F-129)

- Plan: merged into F-129; present claims 2 and 8 are F-129's; detail 3, 4 and history 1 cut. The fates list also moves claims 5, 6 and 7 to F-129.
- Settled: claim 8, "no optimization uses a size", holds by reading today (above); "a dispatched call tests a size once per overload arm tried" names `SizeLiteralStructure`, which exists (`OverloadSet.java`).
- Map against rule, within the map: the line says only claims 2 and 8 are present claims, while the fates move 5, 6 and 7 too.
  - Claim 5 (C2 inlines a native helper's call; the boxes of mutable variables stay) is F-301's claim, word for word, and its subject is F-11's ("boxing and the cost of loops"); it does not go to F-129. F-301 holds it: removed here.
  - Claim 6 (a call dispatched on a size cost about 4 to 20 ns more than a resolved one) was measured on designs A and B, which were not built; in F-129 it would read as today's cost. Cut with the measurement, or moved with its scope written ("on the size probes' unbuilt designs").
  - Claim 7 (the built dispatcher's lookup of a literal size's descriptor: 0.9 ns on the landed build, six runs from -2.2 to 7.0 ns) is today's design, bounded to one measurement (`rung-size-runtime/REPORT.md` section 12): it may move with that scope.
- F-12's pointer (above).
- Fails:
  - Present meaning: the opening is a measurement of designs that were not built; the present claims are inside it.
  - Ownership: claims 4 and 5 (loop costs, boxing) are F-11's and F-301's subjects.

## F-41 — keep

- Plan: stays as it is. Read: `NatRtDot.test` checks the four cases ((i) to (iv), five lines); the entry holds no line number, no restated row, and no claim comes or goes. Every check passes.

## F-67 — reorganize

- Plan: rewritten in place; takes F-342 claim 6 ("A `nat` or `int` parameter read as a value is a `ZZ32`") with `KindEnv.getType` and `compiler_tests/NatValueZZ32Compiled` (both exist; `KindEnv.scala`, "A size used as a value is a ZZ32").
- Settled, the status words (section 8; `stale-claims.md` F-67; `remains.md` section 6): of the words that the followup gave for F-67, F-75 and F-90 together, F-67 today holds "open, a part of P-40 still to build" at R-406; "the curator has not decided" is not in it (F-67's history: the text of 2026-12-02 has the first words only). R-406 is NEGATIVE-VERIFIED, and P-40 says "boolean arguments count too once the checker has boolean parameters" and "The checker compares no boolean arguments (R-406)". So the claim is true, the words are status words: a pointer replaces them.
- Map against rule:
  - Claim 4 (the uncompared `bool` arguments, the `Flag` example, R-406) is F-48's claim, with the same example and row (F-48: "Two boolean arguments count as no exclusion: `object F extends { Flag[\true\], Flag[\false\] }` passes the checker and dies in code generation (R-406 ...)"). Its subject is the exclusion rule, not sizes. A pointer to F-48 replaces it.
  - Claim 2 restates F-146 (its pointer is already there); the example may stay as the definition a reader needs, or go to F-146.
  - Claim 3, "The checker refuses to infer a `bool`, `dim` or `unit` static argument", is an open defect: R-307, NEGATIVE-VERIFIED ("refuses by name to infer ... at the declaration's parameter, not the call, hiding the component's other errors"). F-67 states it as a property and names no row; it should cite R-307.
- F-140 claim 5 ("The checker types such a value `ZZ32` (P-173, F-342)") then points to F-67.
- Fails:
  - Present meaning: "(R-406, open, a part of P-40 still to build)".
  - Ownership: claim 4, above.
  - Consistency: claim 3 against R-307.

## F-68 — keep

- Plan: stays as it is. Read: `Papers/Types/overloading-check.tick` exists; `rung-nat-checker/REPORT.md` section 5, decision 2, gives the rule and the pairs; the permuted-parameters case that the table accepted then is fixed (R-398, FIXED). No line number, no row, no claim comes or goes; F-38's claim 2 becomes a pointer to F-68, which changes nothing in F-68.

## F-69 — reword

- Plan: rewritten in place (R-400, R-446). Settled: both rows NEGATIVE-VERIFIED with no reproducer, as the entry says; the three `XXXNatUnknownSize*` tests and `NatKnownSizeArm` exist; the sentences agree with the rows.
- Fails:
  - Present meaning: status words "(R-400, open)" and "(R-446, open)".

## F-71 — reword

- Plan: rewritten in place (R-460).
- Settled: R-1209 (the binding form) is CONTESTED (above); R-460 is NEGATIVE-VERIFIED, and its notes give the binding form "a row of its own". The library's `cast` writes `x':T => x'` and `instanceOf` writes `T => true` (`FortressLibrary.fss`, read). The team's note "This section should be revised according to the changes in the pattern matching proposal" is in `typecase.tex`, "Typecase Expressions".
- Fails:
  - Opening: three claims, "does not narrow the variable of the shorthand form ..., neither path accepts the binding form ..., and the clause-binding form ... runs on both paths".
  - Consistency: "R-460 and R-1209 record both refusals" without saying that R-1209 is contested.
  - Line number: "(`typecase.tex:15`)"; name the section.

## F-268 — reorganize

- Plan: rewritten in place; takes F-315 claim 6, copying claim 10.
- Settled, the checks of 2026-11-24 ("cites a thing that is gone", "false today"): the entry cites `CodeGen.generateAnyTypeReference`, which exists and calls `generateTypeReference` with `Any`'s own name and no static arguments; that method emits `GETSTATIC <RTTI class>.ONLY` for such a name (`Naming.RTTI_SINGLETON` is `"ONLY"`). So the stated emission holds today, by reading.
- Settled, F-315 claim 6 (no row): `Bottom`, `Self` and an abbreviated type as an `extends` clause's static argument fall through empty branches to the throw 'Only handling some static args of generic types in extends clause' (`CodeGen.generateTypeReference`, the `SelfType`, `BottomType` and `AbbreviatedType` branches; `rung-codegen-walls/REPORT.md` section 1). No team comment states it as a rule, and the checker accepts the argument: a defect. No row holds it (`ledger-find`: "Self static argument extends", "BottomType extends"; R-820 is `Any`'s, FIXED). A new row, by reading; F-268 keeps the bare verdict with it.
- Settled, the copy of F-315 claim 10: of its four tests only `ExtendsGenericAtAnyCompiled.test` serves F-268's subject, and F-268 already names it; none serves claim 6, which is by reading. The copy adds nothing; claim 6 takes `rung-codegen-walls/REPORT.md` section 1 as its evidence.
- Map against rule: the move holds only if F-268's opening names an `extends` clause's static arguments in general, so that a reader who looks for `Self` there finds it.
- Fails:
  - Opening: a limit, "but crashes on such an element that is itself a tuple or an arrow".
  - Restated row: R-1158's message, 'Cannot invoke "com.sun.fortress.nodes.IdOrOp.getApiName()" because "id_or_op" is null'.

## F-315 — reorganize

- Plan: split; claim 1 cut (F-268's claim 1 states the same emission); claim 6 to F-268.
- Settled, the check of 2026-11-24: `fnDeclCompilableModifiers` is at `CodeGen.java:3469` and admits `Test` and `Override` (read); the line range goes, the name stays.
- Settled, claim 5 (section 8): `TestModifierCompiled` gates a top-level function declared `test` only (its program); a method declared `test` has no gated test, as the entry says. The probe is not run again (brief); the claim stays as "observed once in a probe".
- Settled, claims 8 and 9 against F-34 (section 8, "F-34's measure on `dbf4825e0`"): F-34 now gives 0 refused and 754 emitted on `f3439cf7ce`, and names no `stringifyChars`. So "is emitted in F-34's measure" holds by F-34's whole count, and "which a varargs call stopped" is the history of a wall. Claim 9, "F-34 gives what the code generator still refuses in the library", reads against F-34's "refuses none": a pointer to F-34's measure, without "still".
- Map against rule: the opening, as it will stand, holds two subjects that change apart: a `try` with a `forbid` clause (claims 2, 3, R-890) and the `test` and `override` modifiers (claims 4, 5, 7, 8). The map names them as one subject, "try, forbid and modifiers". `resort.md` asks one subject per entry; the writer may split the modifier claims into a new entry, and says why in `proposals.md` if not.
- Fails:
  - Line number: "`CodeGen.java:3462-3465`" (and wrong today).
  - Ownership: claim 1 (F-268's) and claim 6 (moves).
  - Consistency: claim 9 against F-34.

## F-376 — reword

- Plan: rewritten in place (R-699). Settled (section 8, a row that no other entry names): R-699's claim and notes hold the case (`sort(Lst)`'s range is `Sorted[\A\]`, no static parameter, so no cast); F-376's sentence is already a bare verdict with its row. The test exists.
- Fails:
  - Comprehension: the opening's referent, "casts an arm's result to its own range": the body casts to the principal declaration's static parameter, the dispatcher's range; "its own" reads as the arm's.

## F-129 — reorganize

- Plan: split; takes F-40 (merged); claim 10 to F-136.
- Settled: R-962 CONTESTED (above). `FZZ32.makeSize` is called by `MethodInstantiater` (read); the line range goes.
- Settled, claim 10's move (to F-136 with `NatBoundDisp` and `TypeBoundDisp`): both tests are an arm `f[\A extends ...\](a: A)` beside `f(x: Any)`, a dispatcher's arm with a concrete generic bound, not a template dispatcher; R-413 (FIXED, codegen) was its defect. The move holds only if F-136's opening names the compiled dispatcher's generic arms in general (the map's subject is "template dispatchers and generic arms"); with F-136's present opening, a reader who looks for an arm's bound is not led there.
- Map against rule (limits that another entry holds are pointers):
  - claim 7's second half (R-1173, a call that opens `NatParam`): F-270 states it with its test.
  - claim 9 (R-408, a `ZZ32Vector` passed to a generic constructor): F-183 states it.
  - claim 11 (R-414): F-48 states it, with its test.
  - claim 12 (R-416, walk's defect): F-44 and F-155 state it.
- Fails:
  - Opening: a limit, "apart from the open cases below", and two claims.
  - Consistency: "(R-962; `runtimeSystem/MethodInstantiater.java:231-243`, by reading)" without "contested".
  - Line number: "`MethodInstantiater.java:231-243`".
  - Ownership: claims 7, 9, 11, 12, above.

## F-134 — reword

- Plan: rewritten in place (R-340, R-498; claim 5 with no row).
- Settled, claim 3: R-498 holds "a name bound inside a `typecase` clause's pattern" (`Leaf(i) => i`), and its notes hold the coercion desugarer's union `typecase`. R-340's claim and notes do not (its claim is the method-scope crash at coerced clause values; its "named tuple clause spread into a call" is a clause name, not a pattern's). The report of the time tied R-340's union `typecase` to the case (`rung-generic-runtime/REPORT.md` section 10); the row no longer holds it. F-134 cites R-498 alone.
- Settled, claim 5 (no row): not a defect. It says that no gated test has a named `typecase` clause in a `do … also` arm; a missing test is a limit ("what is not ... tested"), kept, and no row.
- Fails:
  - Evidence: "Open: a name bound inside a clause's pattern (R-340, R-498)".

## F-135 — keep

- Plan: stays as it is. `NatRtTask` and `NatRtMethBoth` exist; F-129's claim 6 points to F-135 for the capture, which agrees. No line number, no row, no claim comes or goes.

## F-136 — reorganize

- Plan: rewritten in place; claim 8 cut (history); takes F-129 claim 10.
- Settled, claim 3 (no row): not a defect; "not measured for a count that differs, or for a dispatcher with a `nat`, `int`, `bool` or `opr` parameter" is a limit of what is not run, kept without a row.
- Settled, claim 4 (no row): R-499's notes hold it ("reads an arm with as many static parameters as the template at the template's parameters by position, not checking the arm's kinds"). The `nat`-arm-at-a-type-parameter case is by reading, not observed; cite R-499, no new row.
- Settled, claim 7 against R-494's notes: F-136 says the run time and static code now name `ZZ32` alike, by its payload class (F-388); R-494 (FIXED, cited only by claim 8, which is cut) still says "the two spellings ... remain" at `052a7c3fe`. F-388 is the later account; the row's note is the stale side and is not this chunk's to write.
- Taking F-129 claim 10: see F-129.
- Fails:
  - Opening: a limit, "where it has as many static parameters as the dispatcher and each of the dispatcher's is a type".
  - Present meaning: "still reads ... as before the change", "still die", and claim 8, "For template dispatchers both are fixed (R-493 and R-494)".
  - Restated row: R-499's example, "through `viaT[\T\](x: T) = f(x)`, a `Box` runs `f[\T\](x: T)`, not `f[\U\](x: Box[\U\])`".

## F-140 — reorganize

- Plan: split; claims 4, 8 and 11 to F-20; claim 10 cut (plan).
- Settled, claim 11 (no row): the cause is walk's unchecked declared return type (`rung-size-range/REPORT.md` section 8, "Walk checks no declared return type, R-22's mechanism"). "R-22" there names an old row: R-22 is now a DUPLICATE of R-551 (a program's object extending `Number`). The open row of walk's declared return type is R-387 ("a body whose return type is declared is not converted by coercion"), whose DUPLICATE R-153 says "the declared return type ... is not enforced". The writer cites R-387, with R-962 for the size's type; a new row only if R-387's claim, read whole, does not cover an unconverted return.
- Settled, `remains.md` section 1 (what goes with the parts): see F-20.
- Map against rule:
  - Claim 9 restates F-129 claim 5 (compiled) and claim 4 (walk): a pointer to both, "contested (R-962)".
  - Claim 10 ("no decision says where such a size is refused") is what makes R-962 contested; the word "contested" carries it, so the cut costs nothing.
  - Claim 5 ("The checker types such a value `ZZ32` (P-173, F-342)") points to F-67 once F-67 takes F-342's claim.
- F-74's pointer (above).
- Fails:
  - Opening: two claims and two paths, "... refused by the compiled checker when it is a literal or folded from literals, and by walk when it binds one; walk reads a size exactly".
  - Ownership: claims 4, 8, 11 (walk) and 9 (restated).
  - Restated row: R-527's message, 'Closure/Constructor for makeJavaArrayStore parameter 1 (n:ZZ32) got type ZZ64'.

## F-146 — reword

- Plan: rewritten in place (R-683, R-767, R-675). Settled: R-683 CONTESTED and the entry says so; R-767 and R-675 NEGATIVE-VERIFIED and agree. "Item 15, 15a with its part (b)" is bold text inside section 1, not a heading: the pointer still finds it. `compiler_tests/NatArith*` includes `NatArithBeyondRun`, R-675's reproducer, which asserts today's wrong value (R-675: "The test asserts today's value, red on a fix"): "Gated by" covers a pin of a defect too.
- Fails:
  - Opening: two claims, "accepts arithmetic in a size, and compares two sizes by their written form ...".
  - Ownership: claim 7 (R-675), held by F-140 (above).

## F-222 — reword

- Plan: rewritten in place (R-675). Settled: the three `NatPower*Walk` tests and `NatArithPowerWalk` exist; "A negative exponent can come only from a static parameter" agrees with the grammar, whose power takes an `IntVal`, a numeral or a name (`concrete-syntax.tex`, `IntExpr`).
- Fails:
  - Opening: a second claim, "and refuses a negative exponent".
  - Ownership: claim 4 (R-675), held by F-140; its negative-exponent case is F-222's own (above).

## F-382 — reword

- Plan: rewritten in place (R-1064); receives F-37 claim 3 by the map (see F-37 for why it should not).
- Settled, claims never read against the tree (section 8): `TypeDisambiguator.forTypecaseClause` spares only the names of a tuple's elements from 'X is undefined.' and rewrites such an element, where it names no type parameter, into a plain pattern bound over `Any` (`typeToPatternBinding`); a bare arm's name goes through the ordinary type lookup. The three walk and three compiled tests exist. R-1064 CONTESTED (above).
- Fails:
  - Opening: three claims, "... a static error on both paths, 'X is undefined.'; an arm at a type parameter in scope tests against its static argument, and only an element of a tuple of names still binds".
  - Consistency: "is the team's binding form and binds, so under walk an undefined name there takes a value of every type (R-1064)", without "contested".

## F-384 — reorganize

- Plan: rewritten in place (R-1067).
- Settled, claims never read against the tree: `CodeGen.forTypecase` binds a clause whose match is a pattern through `bindElementsAndGenerateClauseBody` (read); R-812, R-822 and R-1066 FIXED with the three tests as reproducers; R-1067 NEGATIVE-VERIFIED.
- Map against rule: the entry holds two subjects that change apart: the kind environment (claims 1, 3, R-812, R-822; F-181 and F-281 cite F-384 for it) and the compiled binding of a tuple pattern's names (claims 2, 5, 7, R-1066, R-1067; F-417 cites F-384 for it, as walk's twin). The second is "both paths: typecase and its bound names", F-382's subject. The map keeps them together. A split (the tuple-pattern names as the compiled twin of F-417, or into F-382 if its opening covers bound names) follows `resort.md`'s one subject per entry; F-417's pointer would then go to the new entry.
- Map against rule: claim 6, "F-34 gives the code generator's measure on the one library since this repair", is a history pointer that changes no decision: removed.
- Fails:
  - Opening: two claims joined by "and".
  - Closed rows: "(R-812, R-822 and R-1066)", all FIXED; the tests are the evidence.

## F-385 — investigate

- Plan: rewritten in place (R-1052).
- Settled, claims 1 and 3, by reading `MethodInstantiater.visitMethodInsn` and `interfaceByClassFile`: for an owner whose new name holds no `⟦`, the loader reads `ACC_INTERFACE` from the class file through `getResourceAsStream`, keeps no cache (the generic lookup beside it caches in `stemToXlation`), and where no class file is found falls back to `Class.forName`, which loads.
- Settled, the skill (section 8; `revival-changes.md:41`): "For a generic object that lists `T` first in its `extends` clause, no test covers such a body (R-1052). Before a compiled program relies on one, write a compiled test of it." This is true: no test covers it, and R-1052's notes hold the untested case. It is not false because R-1052 is FIXED. Nothing for the skill writer.
- Unsettled, claim 4: "A class that the loader generates, such as a generic object's, has no class file, so the loader loads it as before, and a generic object that lists a self-typed trait first may still fail as R-1052 did." By reading, a generic object's instance name holds `⟦`, so `visitMethodInsn` takes the other branch: it reads the template's translation data (`icl.xlationForGeneric`, cached) and chooses `invokevirtual` for an object generic, with no class-file read and no `Class.forName`. So the route that claim 4 gives does not match the code, and a circular load would have to come by another route, if at all. R-1052's notes and the skill rest on the same reading.
  - Narrow question: does a compiled generic object that lists a self-typed trait first, as `object G[\T\](...) extends { Shape[\G[\T\]\] }`, run a default body of `Shape` that calls a method on a value of the self-type parameter? A compiled test, the generic twin of `SelfTypeParameterReceiverRun`, settles it. Until then the writer keeps claim 4 as it stands, with the question in `proposals.md`.
- Fails:
  - Evidence: claim 4, above (unresolved, not a fail).
  - Closed row: "(R-1052, fixed)" in claim 2; the test is the evidence.

## F-417 — reword

- Plan: rewritten in place (R-1164). Settled: `Evaluator.forTypecase`, `bindByPosition` and `bindNested` exist and bind as the entry says (read); both tests exist; F-384 agrees for the compiled path.
- Fails:
  - Restated row and status word: "Two `_` names in one pattern still stop, 'Redefinition of Var/value _' (R-1164)"; the message is the row's.

## F-176 — reword

- Plan: rewritten in place (R-767).
- Settled (section 8, the line range): `IntNat.unifyStaticArg` starts at `:127` (its `@Override` at `:126`) and ends near `:148`; it accepts an equal numeral (`IntBase`), binds a name (`IntRef`) with `abm.joinPut`, and hands anything else to `super.unifyStaticArg`, so a size written as an operation is not solved (read). The claim holds; the range goes, the method's name stays.
- Settled, claims never read against the tree: `types-vals-vars.tex` ("Two `nat` or `int` static arguments are identical if and only if they are written alike once each operation whose operands are numerals is replaced by its value", and the known-to-differ rule) and the grammar's `IntExpr` (`concrete-syntax.tex`: sum, difference, product, juxtaposition, `^` to an `IntVal`, brackets) say what the entry says (read).
- Map against rule: claim 9 is walk's (subject "walk: size inference") and restates R-767's notes (`IntNat.unifyStaticArg` "binds only a numeral or a bare parameter"); F-146 holds R-767 for both paths. A pointer replaces it, or it moves to F-20 (walk: sizes).
- Fails:
  - Opening: two claims, "allows arithmetic in a size, and two size arguments are identical when ...".
  - Line numbers: "`IntNat.java:126-147`", "`types-vals-vars.tex:49-62`", "`concrete-syntax.tex:533-547`"; name the sections ("Types"; the grammar's `IntExpr`).
