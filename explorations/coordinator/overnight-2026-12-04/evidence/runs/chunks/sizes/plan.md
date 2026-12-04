<!-- The plan of the re-sort's chunk "sizes" (28 entries of FACTS) for the night of 2026-12-04, when the chunks run side by side: its one giver outside the chunk by hand, each part across chunks written once, by the receiver's chunk; then the map's lines for each entry by map-lines.py; the clarity workflow's re-sort mode reads it (tools/record-clarity/resort.md). -->

# The plan of the chunk "sizes"

The chunk is the sorting map's "Sizes, the class loader and template dispatchers" (`explorations/coordinator/sorting-map-2026-12-02/MAP.md`, section 6), 28 entries, twelfth and last in the map's order of application. Tonight, 2026-12-04, the chunks run side by side, so no other chunk's run has written a part into this chunk, and none will before this run ends. Each part that crosses chunks is written once, by the chunk that holds the receiver (`explorations/coordinator/overnight-2026-12-04/briefs/P01-chunk-plans.md`, "The problem"): this chunk writes its giver's claim into its own entry, and has no receiver to leave alone. The writer writes no entry outside the chunk.

Since the map's base, `274357bd3`, these 28 entries and their giver changed only in their row citations, written `R-N` now (a word diff of each entry's line), with one change more: F-71's "Row 460 records both refusals" now reads "R-460 and R-1209 record both refusals", by the ledger's split of R-460 (`d6bc36b9c`; `6718db431` named R-1209 beside R-460 in the live lines). R-460 keeps the checker's refusal of the shorthand form (NEGATIVE-VERIFIED); R-1209 holds the binding form `typecase x = e of`, which neither path accepts, and is CONTESTED, which F-71 does not say. The map's claims hold as it gives them.

## Givers: entries outside the chunk that send a claim to it

Add the claim to the taking entry here, from the giver's words below, its text at the base, unchanged since but for `(row 963)` written `(R-963)`. The giver keeps it: its own chunk, running beside this one, keeps claim 6 in F-342 tonight, and the applier cuts it from F-342 once this chunk has landed. The part runs against the map's order (MAP.md, section 6), which tonight's rule makes moot.

- **F-342**, the owner of "the checker: numeral defaults and types" (chunk numerals), sends its claim 6, subject "the checker: sizes", to **F-67**, the subject's owner, and F-67 copies its claims 10 and 11. Claim 6, F-342's words: "A `nat` or `int` parameter read as a value is a `ZZ32`". Claim 10, the mechanism of claims 6 and 7: "(`scala_src/typechecker/staticenv/KindEnv.scala`, `getType`; `CoercionOracle.buildCoercion`; F-407)". Claim 11, the tests: "`compiler_tests/LiteralDefaultCompiled`, `LiteralDefaultResultCompiled`, `XXXLiteralTypeUnwritable.test`, `XXXNumeralBeyondZZ32Range.test`, `XXXNumeralBeyondRangeInTuple.test`, `XXXNumeralJoinBeyondRange.test`, `XXXNumeralTypeExtendedRefused.test`, `NatValueZZ32Compiled`, `NumeralStaticDesignCompiled` (a `v` beyond `ZZ64`)". Of the nine, `NatValueZZ32Compiled` alone checks claim 6 (its `asZZ32[\3\]()` binds `n` at a `ZZ32`, and its `nameOf[\3\]()` names the type of `v = n` as `ZZ32`); the others serve F-342's own claims 1, 3 and 5. So F-67 takes that test from the copy of claim 11, and the source of claim 10 that serves claim 6, `KindEnv.scala`'s `getType` (`:67` today); `CoercionOracle.buildCoercion` (`CoercionOracle.scala:192`) serves F-342's claim 7, the numeral coercion's four numbers, and F-407 too, so neither goes to F-67. F-342 keeps claims 10 and 11 whole in any case. F-67 holds nothing of claim 6 today, and no pointer to F-342. The words of the skill (`fortress-repo`, "Static parameters": "a `nat` or `int` parameter used as a value is a `ZZ32`") agree with it.

The claim numbers are the map's (`map.json`, `cross_chunk_parts`; F-342's claims block in `sorting-map-2026-12-02/evidence/claims-checker.md`); F-342's own text is the source.

## Receivers: entries outside the chunk that take a claim from it

None. No row of `cross_chunk_parts` leaves this chunk, no entry of the chunk is merged into an entry outside it, and no entry outside it is merged into one of the chunk. Every part of the chunk's entries stays inside it, and the writer writes each as `resort.md` says for a part within a chunk:

- F-37's claim 3, "both paths: typecase and its bound names", to F-382.
- F-129's claim 10, "the code generator: template dispatchers and generic arms", to F-136, with its two tests (the map's note).
- F-140's claims 4, 8 and 11, "walk: sizes", to F-20.
- F-315's claim 6, a limit of the class loader's instances, to F-268, copying claim 10, beside F-268's own tuple and arrow cases, not to F-18 (the map's note).
- F-40 is merged into F-129: its present claims 2 and 8 are F-129's; the rest is a measurement of designs not built, cut (detail 3, 4; history 1).

## What the map left open for this chunk's writer

From the map's section 8 and `evidence/remains.md`. The assessor settles each by a bounded read, and the writer does not delete the claim meanwhile (`resort.md`, "The assessor's part").

- F-20 and F-40, "no optimization uses a size": rests on a code reading of 2026-09-24 (section 8). F-40 merges into F-129, and F-20 takes F-140's three walk claims.
- F-67: the checks of 2026-11-24 found its status words false today ("still to build", "the curator has not decided", shared with F-75 and F-90; its claims block, "Checks"), and their mending cut status words and made a `#stopped` rule true across F-66, F-67, F-75 and F-90 without saying which entry held which word (section 8; `remains.md`, section 6). F-67 still reads "(R-406, open, a part of P-40 still to build)". It takes F-342's claim 6 above, so it goes to rewrite in any case.
- F-129, claim 5, against F-140, claim 9: R-962 is plain fact in one and contested in the other. R-962 is CONTESTED today.
- F-382 names R-1064, CONTESTED, without saying so; whether it should say "contested" is open (section 8, "Entries and the skill that may disagree"). F-71 now names R-1209, CONTESTED, in the same way (above).
- F-385, claim 4: the skill (`revival-changes.md:41`) says that no test covers the generic object of R-1052, while R-1052 is FIXED.
- F-315, claim 5: a `test` method compiled once in a probe, and F-34's measure on `dbf4825e0`, were not run again. Its check of 2026-11-24: it cites a thing that is gone or moved.
- F-176, claim 9: the cited range `IntNat.java:126-147` against the method's lines, `:127` to about `:146`.
- F-35, claim 6: the export checker reports an api declaration missing where a component leaves out its dead size; no row holds it (section 8, twice). The map sends it to a new row.
- F-376, claim 3, names a row that no other entry names; the map sends the description to its row and leaves the row's number in the entry.
- Defects that name no row (`remains.md`, section 3): F-35 (6), F-36 (2), F-315 (6), F-134 (5), F-136 (3), F-136 (4), F-140 (11). Before such a sentence is called a defect, the writer checks whether the team built the behaviour on purpose; if not, its description goes to a new row.
- The parts that still move, for which no step judged which tests and report pointers go with them (`remains.md`, section 1): F-37 and F-140, both inside the chunk.
- Every behavioural claim of the 2026-11-24 claims files `landed-3` and `spec`: no source read it against the tree, so "sound as checked" means only that the cited items exist (section 8). Of this chunk, F-382, F-384 and F-385 come from `claims-landed-3.md` and F-176 from `claims-spec.md`.

## The entries

F-18, F-20, F-25, F-35, F-36, F-37, F-38, F-40, F-41, F-67, F-68, F-69, F-71, F-268, F-315, F-376, F-129, F-134, F-135, F-136, F-140, F-146, F-222, F-382, F-384, F-385, F-417, F-176.

## The sorting map's lines for these entries

Data from the sorting map, ../../sorting-map-2026-12-02/map.json (MAP.md beside it, sections 3 to 5), and the claims files beside it. For each entry: the map's line, which gives its disposition; the subjects of its claims, each with the entry that owns it; where each part goes; its claims as the claims file numbers them. Each other entry is marked as in this chunk or not.

### F-18
- The map's line: F-18 · rewritten in place: "the compiled runtime: the class loader's instances" (owner) · cut: plan 7 · refreshed (was split).
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: R-loader "the compiled runtime: the class loader's instances", owner F-18 (claims 1, 2, 3, 4, 5, 6, 8); R-box "the compiled runtime: boxing and the cost of loops", owner F-11 (claims 7).
- Claims to move out of the entry, by kind: plan 7.
- Group of overlap O1, "Boxing and the cost of compiled loops": the boxing of every number, its 6-7x cost, and what C2 inlines; with F-11 (not in this chunk, chunk runtime), F-12 (not in this chunk, chunk runtime), F-40 (in this chunk), F-301 (not in this chunk, chunk natives), F-302 (not in this chunk, chunk runtime), F-358 (not in this chunk, chunk runtime), F-388 (not in this chunk, chunk integers).
- Group of overlap O16, "The class loader and generic instances": the first load of an instance, the lock, size descriptors, generic tasks; with F-25 (in this chunk), F-129 (in this chunk), F-135 (in this chunk).
- Group of overlap O90, "Per-type storage": unboxed per-type storage and decision A; with F-159 (not in this chunk, chunk arrays), F-270 (not in this chunk, chunk comprises), F-317 (not in this chunk, chunk arrays), F-333 (not in this chunk, chunk natives).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role mechanism, fate stays
  - claim 4: role mechanism, fate stays
  - claim 5: role evidence, fate stays
  - claim 6: role evidence, fate stays
  - claim 7: role history, fate cut
  - claim 8: role condition, fate stays
- Its claims, from claims-exec.md, word for word:

~~~
### F-18, "On the compiled path, the class loader makes the class of a generic instantiation at its first use ..."

1. Claims
   - C1. The class loader makes an instantiation's class at first use, by rewriting the template's bytecode with ASM. Subject: the compiled runtime: generic instantiation. Kind: property.
   - C2. The rewriting only renames, so it gives no instance a `double[]` field, and stamping keeps every number boxed. Subject: the compiled runtime: generic instantiation. Kind: property.
   - C3. A size is part of the made class's name, as in `pNatMeth$Box⟦3⟧`, and inside the class its descriptor is `RTTIsize.of("<n>")` (F-129). Subject: the compiled runtime: sizes. Kind: property.
   - C4. A field of type `T` becomes `LFRR64;` in `Box⟦FRR64⟧`. Kind: detail.
   - C5. `Unbox.java` holds the team's plan of what to unbox, and says nothing of the loader. Subject: the code generator: the team's unboxing traces. Kind: property.
   - C6. The loader has an empty "expando" stub (`InstantiatingClassloader.java:168-172`). Subject: the code generator: the team's unboxing traces. Kind: property.
   - C7. A loader that stamps a `double[]` field, way A4 of array decision A (P-85), does not exist and is unmeasured. Subject: the compiled runtime: unboxed arrays. Kind: plan.
   - C8. Walk instantiates generics in its evaluator, not by classes. Subject: walk: generic instantiation. Kind: property.
2. Overlaps: C1: skill SKILL.md:90 (scout), F-25 [`InstantiatingClassloader`]. C2: F-11 [boxes every number]. C3: F-129 [descriptor from `RTTIsize.of`], F-37 [class of the instantiation `Vec`]. C5: F-359 [`Unbox.java`]. C6: none found (searched "expando"). C8: none found (searched "own evaluator", "instantiates generics").
3. Checks: sound; the scout notes that probe 1 of `array-design.md` is in its section 9, not section 2 as cited (not listed as stale).
4. Shape: several subjects (generic instantiation; sizes; the team's unboxing traces; unboxed arrays). Title: the loader makes classes by renaming, so no `double[]`; C3 and C8 serve other questions.
~~~

### F-20
- The map's line: F-20 · rewritten in place: "walk: sizes" (owner) · defects: R-23 (5); R-254 (6) · check: unsettled, to investigate · refreshed (was split).
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: W-sizes "walk: sizes", owner F-20 (claims 1, 2, 3, 4, 5, 6, 7).
- Defect: claim 5, ledger row 23.
- Defect: claim 6, ledger row 254.
- Today's checks: unsettled, to investigate.
- Group of overlap O8, "Shape mismatch at dispatch": a product of the wrong shapes stops at dispatch (R-254); with F-154 (not in this chunk, chunk arrays).
- Group of overlap O24, "Sizes at run time on the compiled path": the descriptor of a size, dispatch on a size, and 'no optimization uses a size'; with F-36 (in this chunk), F-37 (in this chunk), F-38 (in this chunk), F-40 (in this chunk), F-41 (in this chunk), F-129 (in this chunk).
- Group of overlap O25, "Sizes in the checker": nat and int parameters checked, 'Could not infer static argument', R-400; with F-38 (in this chunk), F-50 (not in this chunk, chunk overloading), F-67 (in this chunk), F-68 (in this chunk), F-69 (in this chunk), F-146 (in this chunk), F-176 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role condition, fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: role evidence, fate stays
- Its claims, from claims-exec.md, word for word:

~~~
### F-20, "Sizes, the `nat` and `int` static parameters, are values at run time ..."

1. Claims
   - C1. Sizes are values at run time; they check shapes. Subject: the specification: sizes. Kind: property.
   - C2. No optimization uses them (F-40). Subject: the compiled runtime: sizes. Kind: property.
   - C3. The compiled checker checks them (F-67), and a sized program loads and runs compiled (F-129). Kind: pointer.
   - C4. Under walk, `Vector` and `Matrix` take their sizes from an array built at run time, and overloads on them dispatch by rank (R-214). Subject: walk: sizes at run time. Kind: property (R-214, POSITIVE-VERIFIED).
   - C5. `T[n]` with a `nat` parameter does not unify with such an array, where `T[3]` does (R-23). Subject: walk: sizes at run time. Kind: defect (R-23).
   - C6. Walk matches sizes at dispatch, and a mismatch such as a `DOT` of 2x3 by 2x3 is a `ProgramError` that no `catch` takes (R-254). Subject: walk: sizes at run time. Kind: defect (R-254).
   - C7. Source: `trait-parameters.tex:96`. Kind: detail.
2. Overlaps: C2: F-40 [only the dispatcher reads a size; no gain in a hot loop]. C4: F-155, F-151, F-229 [`Vector[\`]. C5: none found (searched "R-23", "ArrayType"). C6: F-154 [wrong shapes stop the run at dispatch, "Failed to find any matching overload", `ProgramError`]; F-343 shares the message only.
3. Checks: C2 unsettled (stale: "no optimization uses a size" rests on a code reading of 2026-09-24; followups, checker-1). Rest sound (scout: R-214, R-23, R-254 agree).
4. Shape: several subjects (sizes in general; walk: sizes at run time). Title: sizes are run-time values that check shapes and are not optimized; the walk body serves a narrower question.
~~~

### F-25
- The map's line: F-25 · rewritten in place: "the compiled runtime: the class loader's instances" (owner F-18) · cut: history 4 · refreshed (was split).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: R-loader "the compiled runtime: the class loader's instances", owner F-18 (claims 1, 2, 3, 4, 5).
- Claims to move out of the entry, by kind: history 4.
- Group of overlap O16, "The class loader and generic instances": the first load of an instance, the lock, size descriptors, generic tasks; with F-18 (in this chunk), F-129 (in this chunk), F-135 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role requirement, fate stays
  - claim 3: role evidence, fate stays
  - claim 4: role history, fate cut
  - claim 5: role evidence, fate stays
- Its claims, from claims-exec.md, word for word:

~~~
### F-25, "On the compiled path, the class loader loads each class under the JDK's class-loading lock ..."

1. Claims
   - C1. The compiled class loader holds the JDK's class-loading lock for the whole load, so a first load of an instantiation's class is safe on four threads. Subject: the compiled runtime: generic instantiation. Kind: property.
   - C2. Without the lock two threads could race and the run died with a `NullPointerException` (R-417, fixed). Kind: history.
   - C3. `FirstLoadThreadsRungG` calls a generic overload at eight instantiations from a parallel loop of 800 iterations. Kind: tests.
   - C4. It failed 5 of 5 before the lock and passed 5 of 5 after, at four threads. Kind: history.
   - C5. It is one of the gate's atomic runs at four threads. Subject: the harness and the gate: atomic runs. Kind: property.
2. Overlaps: C1: F-18 [the loader makes the class at first use]; skill compiler.md:102 (scout). Searched "getClassLoadingLock", "R-417": only F-25. C5: none found (searched "atomic runs").
3. Checks: sound (scout: test found; R-417 FIXED).
4. Shape: one subject (generic instantiation) with history. Title: loads under the lock, safe on four threads; the body serves it.
~~~

### F-35
- The map's line: F-35 · rewritten in place: "the library: dead sizes in FortressLibrary's api" (owner) · cut: history 5 · defects: no row named (6) · refreshed (was split).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: L-deadsize "the library: dead sizes in FortressLibrary's api", owner F-35 (claims 1, 2, 3, 4, 5, 6).
- Claims to move out of the entry, by kind: history 5.
- Defect: claim 6, ledger row .
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role condition, serves 1, fate stays
  - claim 3: role condition, serves 1, fate stays
  - claim 4: role requirement, serves 1, fate stays
  - claim 5: role history, fate cut
  - claim 6: role requirement, serves 1, fate stays
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-35, "The `FortressLibrary` api has 9 declarations with a dead size: a size parameter that ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-1.md): F-35 · split: keeps "the library: dead sizes in FortressLibrary's api" (owner) · parts: "the checker: sizes" (4) to F-67 · out: history 5; detail 2 · defects: no row named (6).
- Now: F-35 · rewritten in place: "the library: dead sizes in FortressLibrary's api" (owner) · cut: history 5 · defects: no row named (6) · refreshed (was split).
- Claims:
  - c1 · property · claim · the library: dead sizes in FortressLibrary's api · The `FortressLibrary` api has 9 declarations with a size parameter that occurs in no parameter or return type. → stays
  - c2 · detail · condition of c1 · the library: dead sizes in FortressLibrary's api · They are the five `subarray` methods and `Rank`, `Indexed1` to `Indexed3`, whose size tells instantiations apart. → stays
  - c3 · property · condition of c1 · the library: dead sizes in FortressLibrary's api · The component's `subarray` bodies read their offsets as values. → stays
  - c4 · property · requirement of c1 · the library: dead sizes in FortressLibrary's api · The api declarations check clean, since a size that reaches nothing is no error (P-40). → stays
  - c5 · history · history · the library: dead sizes in FortressLibrary's api · The census of 2026-09-21 found 25 and missed one; 17 vector and matrix operators lost their sizes since. → cut
  - c6 · defect · requirement of c1 · the library: dead sizes in FortressLibrary's api · The export checker reports an api declaration as missing where the component leaves out its dead size, since it compares static-parameter lists by length, name and kind. → stays; no row holds it
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-1.md`, F-35; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: the 9 api declarations with a dead size (c1); the body serves it.
- Note: c4 states the checker's rule only as it applies to these 9 (they check clean, P-40); F-67 owns the rule. c6 is the export check's defect as it bears on these declarations; no row holds it (searched "dead size", "export static parameter length").
~~~

### F-36
- The map's line: F-36 · rewritten in place: "the compiled runtime: the class loader's instances" (owner F-18) · defects: no row named (2) · refreshed (was split).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: R-loader "the compiled runtime: the class loader's instances", owner F-18 (claims 1, 2, 3).
- Defect: claim 2, ledger row .
- Group of overlap O24, "Sizes at run time on the compiled path": the descriptor of a size, dispatch on a size, and 'no optimization uses a size'; with F-20 (in this chunk), F-37 (in this chunk), F-38 (in this chunk), F-40 (in this chunk), F-41 (in this chunk), F-129 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role mechanism, fate stays
- Its claims, from claims-checker-1.md, word for word:

~~~
## F-36 "The code generator's `FnNameInfo.boundsFor`"

Claims:
1. `FnNameInfo.boundsFor` gives a size parameter a size argument and every other kind a type argument. *the code generator: static-parameter kinds* | property
2. A `bool`, `dim`, `unit` or `opr` parameter so gets a type argument, a latent defect; the checker refuses the first three by name. *the code generator: static-parameter kinds* | defect (no row)
3. A size symbol stays in the mangled name and needs no descriptor; only a literal size reaches the class loader, which takes its descriptor from `RTTIsize.of`. *the compiled runtime: sizes at run time* | property

Overlap:
- 1: none found. Searched "boundsFor".
- 2: F-67 (the checker refuses to infer a `bool`, `dim` or `unit` argument). Searched "XXXNatBoolChecker", "dim".
- 3: F-129 (a size carried as a descriptor from `RTTIsize.of`), F-18, F-40. Searched "RTTIsize".

Checks: `FnNameInfo.java:168`, `RTTIsize.java:24` found (S1). No SC finding.

Shape: one subject (the code generator: static-parameter kinds) with a run-time claim beside it. Title: the kinds `boundsFor` gives; the body serves it.
~~~

### F-37
- The map's line: F-37 · split: keeps "the compiled runtime: sizes at run time" (owner F-129) · parts: "both paths: typecase and its bound names" (3) to F-382 · defects: R-340 (3) · refreshed (was rewritten).
- Shape: one subject. Disposition: split.
- Subjects of its claims: R-sizes "the compiled runtime: sizes at run time", owner F-129 (claims 1, 2, 4); B-typecase "both paths: typecase and its bound names", owner F-382 (claims 3).
- A part goes to another entry: claim 3, subject "both paths: typecase and its bound names", owner F-382, to F-382 (in this chunk).
- Defect: claim 3, ledger row 340.
- Group of overlap O24, "Sizes at run time on the compiled path": the descriptor of a size, dispatch on a size, and 'no optimization uses a size'; with F-20 (in this chunk), F-36 (in this chunk), F-38 (in this chunk), F-40 (in this chunk), F-41 (in this chunk), F-129 (in this chunk).
- Group of overlap O94, "R-340 and R-890": label and exit (R-340 with F-37, R-890 with F-315); with F-315 (in this chunk), F-373 (not in this chunk, chunk runtime).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role claim, fate move F-382
  - claim 4: role evidence, fate stays
- Its claims, from claims-checker-1.md, word for word:

~~~
## F-37 "On the compiled path, a `typecase` clause on a sized type"

Claims:
1. A compiled `typecase` clause on a sized type tests the value's own class with one `INSTANCEOF`, also when the size is a static parameter of the enclosing function. *the compiled runtime: sizes at run time* | property
2. In a generic function the class loader puts in the size when it makes the instance, so no descriptor is read. *the compiled runtime: sizes at run time* | property
3. A `typecase` that is a whole function body with clauses that need a coercion fails in code generation (R-340). *the code generator: typecase* | defect (R-340)
4. `NatRtCase`, `NatRtCaseGen`. *the compiled runtime: sizes at run time* | tests

Overlap:
- 1, 2: F-129 (sizes at run time, a supertype only of an equal size), F-20. Searched "NatRtCase", "INSTANCEOF", "typecase` clause on a sized".
- 3: F-373 names R-340. Searched "R-340".

Checks: the two tests found; R-340 NEGATIVE-VERIFIED, agrees (S1). No SC finding.

Shape: one subject (the compiled runtime: sizes at run time). Title: typecase tests the class; the body serves it.
~~~

### F-38
- The map's line: F-38 · stays as it is: "the compiled runtime: sizes at run time" (owner F-129) · refreshed (was split).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: R-sizes "the compiled runtime: sizes at run time", owner F-129 (claims 1, 2, 3, 4).
- Group of overlap O24, "Sizes at run time on the compiled path": the descriptor of a size, dispatch on a size, and 'no optimization uses a size'; with F-20 (in this chunk), F-36 (in this chunk), F-37 (in this chunk), F-40 (in this chunk), F-41 (in this chunk), F-129 (in this chunk).
- Group of overlap O25, "Sizes in the checker": nat and int parameters checked, 'Could not infer static argument', R-400; with F-20 (in this chunk), F-50 (not in this chunk, chunk overloading), F-67 (in this chunk), F-68 (in this chunk), F-69 (in this chunk), F-146 (in this chunk), F-176 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role condition, fate stays
  - claim 3: fate stays
  - claim 4: role evidence, fate stays
- Its claims, from claims-checker-1.md, word for word:

~~~
## F-38 "The compiled dispatcher chooses an overload arm generic in a size"

Claims:
1. The compiled dispatcher chooses an arm generic in a size by the value's size, read off its descriptor when the argument is typed `Any`, and the arm reads its size. *the compiled runtime: sizes at run time* | property
2. The checker's return-type rule compares the arms' own sizes (R-410). *the checker: sizes* | property (R-410 fixed)
3. The dispatcher skips a size parameter's bound. *the compiled runtime: sizes at run time* | property
4. `NatRtDisp`, `NatRtDispSize`, `NatRtDispTrait`. *the compiled runtime: sizes at run time* | tests

Overlap:
- 1, 3: F-129 ("loads, dispatches and runs compiled"), F-41 (dispatch on a shared size). Searched "NatRtDisp", "dispatcher".
- 2: F-68 (the return-type rule reads a size as a type parameter). Searched "R-410", "return-type rule".

Checks: `OverloadSet.java:1561-1562` agrees; the three tests found; R-410 FIXED, agrees (S1). No SC finding.

Shape: one subject (the compiled runtime: sizes at run time). Title: dispatch by size; the body serves it.
~~~

### F-40
- The map's line: F-40 · merged into F-129: its present claims 2 and 8 are F-129's; the rest is a measurement of designs not built · cut: detail 3, 4; history 1 · refreshed.
- Shape: mostly history or plan. Disposition: merged. Merged into F-129 (in this chunk): its present claims 2 and 8 are F-129's; the rest is a measurement of designs not built.
- Subjects of its claims: R-sizes "the compiled runtime: sizes at run time", owner F-129 (claims 1, 2, 3, 6, 7, 8); R-box "the compiled runtime: boxing and the cost of loops", owner F-11 (claims 4, 5).
- Claims to move out of the entry, by kind: history 1; detail 3, 4.
- Group of overlap O1, "Boxing and the cost of compiled loops": the boxing of every number, its 6-7x cost, and what C2 inlines; with F-11 (not in this chunk, chunk runtime), F-12 (not in this chunk, chunk runtime), F-18 (in this chunk), F-301 (not in this chunk, chunk natives), F-302 (not in this chunk, chunk runtime), F-358 (not in this chunk, chunk runtime), F-388 (not in this chunk, chunk integers).
- Group of overlap O2, "The transaction check on a mutable local": the check at each use of a mutable local in a loop (R-641); with F-12 (not in this chunk, chunk runtime), F-358 (not in this chunk, chunk runtime), F-374 (not in this chunk, chunk runtime).
- Group of overlap O24, "Sizes at run time on the compiled path": the descriptor of a size, dispatch on a size, and 'no optimization uses a size'; with F-20 (in this chunk), F-36 (in this chunk), F-37 (in this chunk), F-38 (in this chunk), F-41 (in this chunk), F-129 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role history, fate cut
  - claim 2: fate move F-129
  - claim 3: role history, fate cut
  - claim 4: role history, fate cut
  - claim 5: fate move F-129
  - claim 6: role claim, fate move F-129
  - claim 7: role claim, fate move F-129
  - claim 8: fate move F-129
- Its claims, from claims-checker-1.md, word for word:

~~~
## F-40 "Measured on 2026-09-24 for two size designs that were not built"

Claims:
1. On 2026-09-24, two size designs that were not built cost a few kilobytes at load and nothing in a hot loop. *the compiled runtime: sizes at run time* | history (a measurement of designs not built)
2. The built design, one descriptor per size from `RTTIsize.of`, is neither, and its load size and loops are not measured. *the compiled runtime: sizes at run time* | property
3. A loop bounded by the size constant was not faster than one bounded by the storage's length. *the compiled runtime: sizes at run time* | detail
4. The loop cost about 31 ns per element, to a transaction check per local, boxing and a call per read. *the compiled runtime: loop costs* | detail
5. Once C2 compiles a hot loop, a helper call is inlined and the boxes of its mutable variables stay. *the compiled runtime: loop costs* | pointer (F-301)
6. A call dispatched on a size cost about 4 to 20 ns more than a resolved one. *the compiled runtime: sizes at run time* | detail
7. The built dispatcher's lookup of a literal size's descriptor measured 0.9 ns (2.6 ns on an earlier build). *the compiled runtime: sizes at run time* | detail
8. By reading, no optimization uses a size, and a dispatched call tests a size once per arm tried. *the compiled runtime: sizes at run time* | property

Overlap:
- 2: F-129 (the descriptor from `RTTIsize.of`). Searched "RTTIsize".
- 8: F-20 ("no optimization uses them (F-40)"). Searched "no optimization".
- 4: F-12, F-358, F-374 (transaction check, boxing in compiled loops). Searched "transaction check".

Checks: `SizeLiteralStructure` found (S1). "No optimization uses a size" rests on a code reading of 2026-09-24: unsettled, filed under F-20 (SC, F-20). No SC finding for F-40 itself.

Shape: mostly history (a measurement of designs that were not built). Title: what two unbuilt designs cost; the body serves it, and claims 2 and 8 are the present properties inside it.
~~~

### F-41
- The map's line: F-41 · stays as it is: "the compiled runtime: sizes at run time" (owner F-129) · refreshed (was split).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: R-sizes "the compiled runtime: sizes at run time", owner F-129 (claims 1, 2, 3, 4, 5, 6).
- Group of overlap O24, "Sizes at run time on the compiled path": the descriptor of a size, dispatch on a size, and 'no optimization uses a size'; with F-20 (in this chunk), F-36 (in this chunk), F-37 (in this chunk), F-38 (in this chunk), F-40 (in this chunk), F-129 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role evidence, fate stays
  - claim 3: role condition, fate stays
  - claim 4: fate stays
  - claim 5: role evidence, fate stays
  - claim 6: role evidence, fate stays
- Its claims, from claims-checker-1.md, word for word:

~~~
## F-41 "The compiled dispatcher tests a size that two parameters share"

Claims:
1. The compiled dispatcher tests a size that two parameters share, in `DOT`'s shape, for equality both ways before it chooses the arm. *the compiled runtime: sizes at run time* | property
2. In `NatRtDot`, sizes 3 and 4 reach the catch-all, statically and dispatched, in both orders; walk printed the same. *the compiled runtime: sizes at run time* | detail
3. A static mismatch compiles with no error: the checker gives it the catch-all's signature. *the checker: sizes* | property
4. The equality test is the team's check for a type variable in two invariant positions. *the compiled runtime: sizes at run time* | property
5. The library's `DOT` was not run compiled; by reading, the matrix product takes the same check. *the library: DOT* | plan
6. `NatRtDot`. *the compiled runtime: sizes at run time* | tests

Overlap:
- 1, 4: F-38 (dispatch by size), F-129. Searched "NatRtDot", "shared size".
- 3: none found. Searched "catch-all".

Checks: `NatRtDot` found (S1). No SC finding.

Shape: one subject (the compiled runtime: sizes at run time). Title: equality test of a shared size; the body serves it.
~~~

### F-67
- The map's line: F-67 · rewritten in place: "the checker: sizes" (owner) · defects: R-406 (4) · check: false today · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: C-sizes "the checker: sizes", owner F-67 (claims 1, 2, 3, 4, 5, 6).
- Defect: claim 4, ledger row 406.
- Today's checks: false today.
- Group of overlap O10, "Instantiation exclusion: the rule and its kinds": what the rule compares, the Flag example (R-406) and R-414; with F-21 (not in this chunk, chunk comprises), F-44 (not in this chunk, chunk comprises), F-47 (not in this chunk, chunk comprises), F-48 (not in this chunk, chunk comprises), F-129 (in this chunk), F-131 (not in this chunk, chunk integers), F-167 (not in this chunk, chunk comprises), F-184 (not in this chunk, chunk comprises).
- Group of overlap O25, "Sizes in the checker": nat and int parameters checked, 'Could not infer static argument', R-400; with F-20 (in this chunk), F-38 (in this chunk), F-50 (not in this chunk, chunk overloading), F-68 (in this chunk), F-69 (in this chunk), F-146 (in this chunk), F-176 (in this chunk).
- Sent here by the map: claim 6 of F-342 (not in this chunk, chunk numerals), subject "the checker: sizes", owner F-67.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: role condition, fate stays
  - claim 5: fate stays
  - claim 6: role evidence, fate stays
- Its claims, from claims-checker-2.md, word for word:

~~~
## F-67 "The compiled type checker checks `nat` and `int` static parameters"

Claims:
1. The checker checks `nat` and `int` static parameters (P-40). *the checker: sizes* | property
2. A size is a parameter name, a literal or an operation on sizes; two sizes are equal when their written forms are once numerals are computed. *the checker: sizes* | pointer (F-146)
3. The checker refuses to infer a `bool`, `dim` or `unit` static argument. *the checker: sizes* | property
4. It does not compare `bool` arguments, so `Flag[\true\]` beside `Flag[\false\]` passes and code generation stops (R-406). *the checker: exclusion rule* | defect (R-406)
5. A call that leaves a size unknown is refused, "Could not infer static argument ... without context". *the checker: sizes* | property (pointer F-69)
6. The five `Nat*Checker` tests. *the checker: sizes* | tests

Overlap:
- 1: F-20 ("The compiled checker checks them (F-67)"), F-61. Searched "nat` and `int`".
- 2: F-146. Searched "m n".
- 3: F-36 ("the checker refuses the first three by name (F-67)"). Searched "XXXNatBoolChecker".
- 4: F-48, F-167 (the same example, R-406). Searched "R-406", "Flag[".
- 5: F-69 (same message). Searched "Could not infer static argument".

Checks: tests found; R-406 NEGATIVE-VERIFIED, agrees (S2). Status words cut ("still to build", "the curator has not decided", shared with F-75 and F-90): false today (SC, F-67).

Shape: one subject (the checker: sizes), with R-406 that F-48 owns. Title: sizes are checked; the body serves it.
~~~

### F-68
- The map's line: F-68 · stays as it is: "the checker: sizes" (owner F-67) · refreshed (was rewritten).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: C-sizes "the checker: sizes", owner F-67 (claims 1, 2, 3).
- Group of overlap O25, "Sizes in the checker": nat and int parameters checked, 'Could not infer static argument', R-400; with F-20 (in this chunk), F-38 (in this chunk), F-50 (not in this chunk, chunk overloading), F-67 (in this chunk), F-69 (in this chunk), F-146 (in this chunk), F-176 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role requirement, fate stays
  - claim 3: role evidence, fate stays
- Its claims, from claims-checker-2.md, word for word:

~~~
## F-68 "The checker's return-type rule reads a size as it reads a type parameter"

Claims:
1. The checker's return-type rule reads a size as it reads a type parameter: an unsolved size of the less specific declaration stays its own parameter, as `overloading-check.tick` binds `Δ2`. *the checker: sizes* | property
2. So `Dn[\T,3,s\]` over `Up[\T,b,s\]` is refused, and the library's `subarray` override passes. *the checker: sizes* | detail
3. `NatOverrideChecker`, `XXXNatRetSizeChecker`. *the checker: sizes* | tests

Overlap:
- 1: F-38 ("the checker's return-type rule compares the arms' own sizes (R-410)"). Searched "NatOverrideChecker", "overloading-check.tick", "R-410".

Checks: tests and the paper file found (S2). No SC finding.

Shape: one subject (the checker: sizes). Title: sizes read as type parameters in the rule; the body serves it.
~~~

### F-69
- The map's line: F-69 · rewritten in place: "the checker: sizes" (owner F-67) · defects: R-400 (2); R-446 (3).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: C-sizes "the checker: sizes", owner F-67 (claims 1, 2, 3, 4, 5).
- Defect: claim 2, ledger row 400.
- Defect: claim 3, ledger row 446.
- Group of overlap O25, "Sizes in the checker": nat and int parameters checked, 'Could not infer static argument', R-400; with F-20 (in this chunk), F-38 (in this chunk), F-50 (not in this chunk, chunk overloading), F-67 (in this chunk), F-68 (in this chunk), F-146 (in this chunk), F-176 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: role evidence, fate stays
- Its claims, from claims-checker-2.md, word for word:

~~~
## F-69 "The compiled checker refuses a call whose most specific arm failed only on a size"

Claims:
1. The checker refuses a call whose most specific arm failed only on a size the call cannot fix, when that arm's parameter types are free of the size, "Could not infer static argument nat n without context". *the checker: sizes* | property
2. It drops instead an arm whose unknown size is in its own parameter types (R-400). *the checker: sizes* | defect (R-400)
3. It lets through a call whose argument's static type lies above the arm's domain, and the run dies reading the size (R-446). *the checker: sizes* | defect (R-446)
4. It builds P-40. *the checker: sizes* | pointer
5. `NatKnownSizeArm`, `XXXNatUnknownSize*`; R-400 and R-446 have no test. *the checker: sizes* | tests

Overlap:
- 1: F-67 (the same message). Searched "Could not infer static argument".
- 2: F-50 (R-400, walk runs such arms). Searched "row 400".
- 3: none found. Searched "row 446".

Checks: tests found; R-400, R-446 NEGATIVE-VERIFIED, agree (S2). No SC finding.

Shape: one subject (the checker: sizes); two defects with rows. Title: refusal on an unfixed size; the body serves it.
~~~

### F-71
- The map's line: F-71 · rewritten in place: "both paths: typecase and its bound names" (owner F-382) · defects: R-460 (1); R-460 (2).
- Shape: mostly a defect. Disposition: rewritten.
- Subjects of its claims: B-typecase "both paths: typecase and its bound names", owner F-382 (claims 1, 2, 3, 4, 5).
- Defect: claim 1, ledger row 460.
- Defect: claim 2, ledger row 460.
- Group of overlap O76, "Clause-bound names": a typecase or catch clause's bound name; with F-134 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: role evidence, fate stays
- Its claims, from claims-checker-2.md, word for word:

~~~
## F-71 "The compiled checker does not narrow the variable of the shorthand form `typecase x of T`"

Claims:
1. The checker does not narrow the variable of `typecase x of T => ...`; a clause that uses `x` as a `T` is refused, and runs under walk only. *the checker: typecase narrowing* | defect (R-460)
2. Neither path accepts `typecase x = e of`; it parses as the equality `x = e`, and only the specification's grammar has it, under the team's note (`typecase.tex:15`). *the specification: typecase binding form* | defect (R-460)
3. The clause-binding form `typecase e of y: T => ...` runs on both paths. *the checker: typecase narrowing* | property
4. So write the clause-binding form, as the library's `cast` does (F-134). *the library: typecase forms* | property
5. R-460 records both refusals, and no test gates them. *the checker: typecase narrowing* | tests

Overlap:
- 1 to 3: none found. Searched "typecase x of", "typecase x =", "clause-binding", "R-460". F-382 holds a tuple binding form, another construct.

Checks: `typecase.tex:15` note found; R-460 NEGATIVE-VERIFIED, agrees (S2). No SC finding.

Shape: one subject (the checker: typecase narrowing, with the binding form on both paths), mostly a defect. Title: three forms and which runs; the body serves it.
~~~

### F-268
- The map's line: F-268 · rewritten in place: "the compiled runtime: the class loader's instances" (owner F-18) · defects: R-1158 (3) · check: cites a thing that is gone, false today · check: see its claims file · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: R-loader "the compiled runtime: the class loader's instances", owner F-18 (claims 1, 2, 3, 4, 5, 6).
- Defect: claim 3, ledger row 1158.
- Today's checks: cites a thing that is gone or moved; false today; settled at the base: the code is cited by `generateAnyTypeReference`, not by stale lines..
- Group of overlap O52, "The code generator at Any": same tests, R-889; with F-315 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role mechanism, serves 1, fate stays
  - claim 3: role claim, fate stays
  - claim 4: role evidence, serves 1, 3, fate stays
  - claim 5: role evidence, serves 1, fate stays
  - claim 6: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-268, "The code generator emits `Any` as a static argument in an `extends` clause, also as an ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-3.md): F-268 · rewritten in place: "the compiled runtime: the class loader's instances" (owner F-18) · out: detail 2 · defects: R-889 (3) · check: false today, cites a thing that is gone.
- Now: F-268 · rewritten in place: "the compiled runtime: the class loader's instances" (owner F-18) · defects: R-1158 (3) · check: cites a thing that is gone, false today · check: see its claims file · refreshed.
- Claims:
  - c1 · property · claim · the compiled runtime: the class loader's instances · The code generator emits `Any` as a static argument in an `extends` clause, also as an element of a tuple or an arrow static argument. → stays
  - c2 · detail · mechanism of c1 · the compiled runtime: the class loader's instances · It emits `GETSTATIC fortress/AnyType$Any$RTTIc.ONLY` (`CodeGen.generateAnyTypeReference`, read in the code). → stays
  - c3 · defect · claim · the compiled runtime: the class loader's instances · On a tuple or arrow element that is itself a tuple or an arrow it stops with a null `id_or_op` (R-1158). → stays; description to R-1158
  - c4 · tests · evidence of c1, c3 · the compiled runtime: the class loader's instances · Tests: `ExtendsGenericAtAnyCompiled.test`, `ExtendsGenericAtTupleOfAny.test`, `XXXExtendsGenericAtNestedTuple.test`. → stays
  - c5 · pointer · evidence of c1 · the compiled runtime: the class loader's instances · Detail in the `rung-codegen-walls` and `rung-codegen-runtime-small-defects` reports. → stays
  - c6 · property · evidence of c1 · the compiled runtime: the class loader's instances · `Holder[\(Any, ZZ32)\]` and `Holder[\Any -> ZZ32\]` compile and run. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-3.md`, F-268; a claim new at the base names its overlaps in its sentence.
- Checks: cites a thing that is gone or moved; false today; settled at the base: the code is cited by `generateAnyTypeReference`, not by stale lines.
- Shape: one subject. Title: the code generator emits `Any` as a static argument, but crashes on a nested tuple or arrow (c1, c3); the body serves it.
- Note: R-889 (the crash at `(Any, ZZ32)`) is fixed at the base; c3 is R-1158's narrower case.
~~~

### F-315
- The map's line: F-315 · split: keeps "the code generator: try, forbid and modifiers" (owner) · parts: "the compiled runtime: the class loader's instances" (6) to F-268, copying 10 · cut: property 1 · defects: R-890 (3); no row named (6) · check: cites a thing that is gone · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: R-loader "the compiled runtime: the class loader's instances", owner F-18 (claims 1, 6); G-try "the code generator: try, forbid and modifiers", owner F-315 (claims 2, 3, 4, 5, 7, 8, 9, 10, 11).
- A part goes to another entry: claims , subject "the compiled runtime: the class loader's instances", owner F-18, to F-268 (in this chunk).
- Claims to move out of the entry, by kind: property 1.
- Defect: claim 3, ledger row 890.
- Defect: claim 6, ledger row .
- Today's checks: cites a thing that is gone or moved.
- Group of overlap O41, "Varargs": ImmutableArray[\T, ZZ32\] on both sides (R-624); with F-86 (not in this chunk, chunk runtime), F-320 (not in this chunk, chunk classes), F-352 (not in this chunk, chunk runtime), F-390 (not in this chunk, chunk runtime).
- Group of overlap O42, "Override and inheritance": override, provision by inheritance, getters; with F-88 (not in this chunk, chunk classes), F-142 (not in this chunk, chunk overloading), F-145 (not in this chunk, chunk overloading), F-147 (not in this chunk, chunk overloading), F-394 (not in this chunk, chunk classes), F-400 (not in this chunk, chunk classes).
- Group of overlap O52, "The code generator at Any": same tests, R-889; with F-268 (in this chunk).
- Group of overlap O94, "R-340 and R-890": label and exit (R-340 with F-37, R-890 with F-315); with F-37 (in this chunk), F-373 (not in this chunk, chunk runtime).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate cut
  - claim 2: role claim, fate stays
  - claim 3: role condition, serves 2, fate stays
  - claim 4: role mechanism, serves 5, fate stays
  - claim 5: role claim, fate stays
  - claim 6: role condition, serves 1, fate move F-268
  - claim 7: role condition, serves 5, fate stays
  - claim 8: role requirement, serves 5, fate stays
  - claim 9: role requirement, serves 2, fate stays
  - claim 10: role evidence, serves 1, 2, 3, 5, fate stays, copies F-268
  - claim 11: role evidence, serves 2, fate stays
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-315, "The code generator compiles a trait or object that extends a generic trait at `Any`, a ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-4.md): F-315 · split: keeps "the code generator: try, forbid and modifiers" (owner) · parts: "the compiled runtime: the class loader's instances" (1, 6) to F-18 · out: detail 4 · defects: R-890 (3); R-889 (6) · check: cites a thing that is gone.
- Now: F-315 · split: keeps "the code generator: try, forbid and modifiers" (owner) · parts: "the compiled runtime: the class loader's instances" (6) to F-268, copying 10 · cut: property 1 · defects: R-890 (3); no row named (6) · check: cites a thing that is gone · refreshed.
- Claims:
  - c1 · property · claim · the compiled runtime: the class loader's instances · The code generator compiles a trait or object that extends a generic trait at `Any`. → cut
  - c2 · property · claim · the code generator: try, forbid and modifiers · It compiles a `try` with a `forbid` clause: an unhandled listed exception is rethrown as a `ForbiddenException` chained to it. → stays
  - c3 · defect · condition of c2 · the code generator: try, forbid and modifiers · The `finally` clause does not run then (R-890). → stays; description to R-890
  - c4 · detail · mechanism of c5 · the code generator: try, forbid and modifiers · The guard of modifiers admits `test` and `override` (`CodeGen.java:3462-3465`, `fnDeclCompilableModifiers`). → stays
  - c5 · property · claim · the code generator: try, forbid and modifiers · A method declared `test` compiled and ran in one probe, and no test gates it. → stays
  - c6 · defect · condition of c1 · the compiled runtime: the class loader's instances · `Bottom`, `Self` or an abbreviated type as that static argument is refused; F-268 gives `Any` inside a tuple or an arrow. → moves to F-268
  - c7 · pointer · condition of c5 · the code generator: try, forbid and modifiers · The `override` modifier compiles (F-400). → stays
  - c8 · pointer · requirement of c5 · the code generator: try, forbid and modifiers · The library's `test stringifyChars` is emitted in F-34's measure, since varargs compile under the one library (F-390). → stays
  - c9 · pointer · requirement of c2 · the code generator: try, forbid and modifiers · F-34 gives what the code generator still refuses. → stays
  - c10 · tests · evidence of c1, c2, c3, c5 · the code generator: try, forbid and modifiers · Four tests. → stays; copied to F-268
  - c11 · pointer · evidence of c2 · the code generator: try, forbid and modifiers · Detail in `rung-codegen-walls` report and batch 25's review. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-4.md`, F-315; a claim new at the base names its overlaps in its sentence.
- Checks: cites a thing that is gone or moved
- Shape: several subjects. Title: the code generator compiles a trait extending a generic trait at `Any`, a `try` with `forbid`, and the `test` modifier (c1, c2, c5); the first is F-268's.
- Note: c1 repeats F-268's c1, which states the same emission; its limit c6 goes to F-268, beside F-268's own tuple and arrow cases, not to F-18.
~~~

### F-376
- The map's line: F-376 · rewritten in place: "the code generator: template dispatchers and generic arms" (owner F-136) · defects: R-699 (3) · refreshed (was split).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: G-tmpl "the code generator: template dispatchers and generic arms", owner F-136 (claims 1, 2, 3, 4, 5, 6, 7).
- Defect: claim 3, ledger row 699.
- Group of overlap O5, "Overloading with static parameters": the specification's 2011 rules and the checker's Return Type, positional, Meet and No Duplicates readings (R-537, R-1048); with F-27 (not in this chunk, chunk overloading), F-44 (not in this chunk, chunk comprises), F-49 (not in this chunk, chunk overloading), F-50 (not in this chunk, chunk overloading), F-75 (not in this chunk, chunk overloading), F-80 (not in this chunk, chunk overloading), F-142 (not in this chunk, chunk overloading), F-174 (not in this chunk, chunk overloading), F-223 (not in this chunk, chunk overloading), F-252 (not in this chunk, chunk overloading), F-257 (not in this chunk, chunk overloading), F-274 (not in this chunk, chunk overloading), F-296 (not in this chunk, chunk overloading), F-361 (not in this chunk, chunk integers), F-405 (not in this chunk, chunk overloading).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: role evidence, fate stays
  - claim 5: role mechanism, fate stays
  - claim 6: role evidence, fate stays
  - claim 7: fate stays
- Its claims, from claims-checker-5.md, word for word:

~~~
## F-376, "A compiled dispatcher of a generic declaration casts an arm's result to its own range."

- Claims:
  1. [property] {the code generator: dispatcher casts} Where an overload set's principal declaration returns one of its static parameters, the dispatcher casts each arm's result of another declared type to that parameter.
  2. [property] {the code generator: dispatcher casts} So a generic declaration beside one on an object type verifies at every instance, where before it failed 'VerifyError: Bad return type'.
  3. [defect] {the code generator: dispatcher casts} A dispatcher whose range is no static parameter has no such cast (R-699).
  4. [property] {the checker: choice among declarations} The test's call at `Box[\Square\]` takes `Box`'s `keep(self)` by F-408's rules, read and not observed in a run.
  5. [detail] {the code generator: dispatcher casts} `OverloadSet`, `generateCall`, `generateLeafCall`.
  6. [tests] {the code generator: dispatcher casts} The `run` step of `OverloadReturnObjectDomain`.
  7. [pointer] Detail in `rung-return-rule-object/REPORT.md`.
- Overlaps:
  - 1-2: F-75 (gated by `OverloadReturnObjectDomain`; generic beside object declaration "the pair runs (R-542, fixed; F-376)" [OverloadReturnObjectDomain]); F-393 ('VerifyError: Bad local variable type', another cause [VerifyError]).
  - 3: none found [R-699].
- Checks: test found; R-699 NEGATIVE-VERIFIED, agrees (scout 4). No stale finding.
- Shape: one subject (the code generator: dispatcher casts).
- Title: states the cast; the body serves it, with a reading of the checker's choice (4).
~~~

### F-129
- The map's line: F-129 · split: keeps "the compiled runtime: sizes at run time" (owner) · parts: "the code generator: template dispatchers and generic arms" (10) to F-136 · defects: R-962 (5); R-1173 (7); R-408 (9); R-414 (11); R-416 (12) · check: a ledger row's status disagrees · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: R-sizes "the compiled runtime: sizes at run time", owner F-129 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13); G-tmpl "the code generator: template dispatchers and generic arms", owner F-136 (claims 10).
- A part goes to another entry: claim 10, subject "the code generator: template dispatchers and generic arms", owner F-136, to F-136 (in this chunk).
- Defect: claim 5, ledger row 962.
- Defect: claim 7, ledger row 1173.
- Defect: claim 9, ledger row 408.
- Defect: claim 11, ledger row 414.
- Defect: claim 12, ledger row 416.
- Today's checks: a ledger row's status disagrees.
- Group of overlap O10, "Instantiation exclusion: the rule and its kinds": what the rule compares, the Flag example (R-406) and R-414; with F-21 (not in this chunk, chunk comprises), F-44 (not in this chunk, chunk comprises), F-47 (not in this chunk, chunk comprises), F-48 (not in this chunk, chunk comprises), F-67 (in this chunk), F-131 (not in this chunk, chunk integers), F-167 (not in this chunk, chunk comprises), F-184 (not in this chunk, chunk comprises).
- Group of overlap O11, "Walk's R-416": walk refuses two instantiations of one trait (R-416); with F-44 (not in this chunk, chunk comprises), F-48 (not in this chunk, chunk comprises), F-91 (not in this chunk, chunk arrays), F-155 (not in this chunk, chunk overloading), F-167 (not in this chunk, chunk comprises), F-252 (not in this chunk, chunk overloading).
- Group of overlap O16, "The class loader and generic instances": the first load of an instance, the lock, size descriptors, generic tasks; with F-18 (in this chunk), F-25 (in this chunk), F-135 (in this chunk).
- Group of overlap O24, "Sizes at run time on the compiled path": the descriptor of a size, dispatch on a size, and 'no optimization uses a size'; with F-20 (in this chunk), F-36 (in this chunk), F-37 (in this chunk), F-38 (in this chunk), F-40 (in this chunk), F-41 (in this chunk).
- Group of overlap O26, "Sizes as values and out of range": a size's range and its arithmetic (R-962, R-675, R-767); with F-74 (not in this chunk, chunk numerals), F-140 (in this chunk), F-146 (in this chunk), F-176 (in this chunk), F-222 (in this chunk), F-342 (not in this chunk, chunk numerals).
- Group of overlap O27, "Sizes at a where clause": the opening of where-clause variables and sizes in comprises (R-307); with F-121 (not in this chunk, chunk comprises), F-140 (in this chunk), F-146 (in this chunk), F-176 (in this chunk), F-181 (not in this chunk, chunk classes), F-222 (in this chunk), F-251 (not in this chunk, chunk comprises), F-270 (not in this chunk, chunk comprises), F-377 (not in this chunk, chunk comprises).
- Group of overlap O44, "Ranges": the range kinds over ZZ32, narrowToRange, strided ranges; with F-44 (not in this chunk, chunk comprises), F-82 (not in this chunk, chunk arrays), F-89 (not in this chunk, chunk arrays), F-90 (not in this chunk, chunk arrays), F-91 (not in this chunk, chunk arrays), F-155 (not in this chunk, chunk overloading), F-252 (not in this chunk, chunk overloading).
- Group of overlap O88, "Prelude vectors": ZZ32Vector and StringVector (R-408); with F-183 (not in this chunk, chunk natives), F-321 (not in this chunk, chunk natives), F-353 (not in this chunk, chunk runtime).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role claim, fate stays
  - claim 3: role requirement, serves 1, fate stays
  - claim 4: role claim, fate stays
  - claim 5: role condition, serves 4, fate stays
  - claim 6: role condition, serves 2, fate stays
  - claim 7: role condition, serves 2, fate stays
  - claim 8: role evidence, serves 1, 2, 4, fate stays
  - claim 9: role condition, serves 2, fate stays
  - claim 10: role claim, fate move F-136
  - claim 11: role condition, serves 2, fate stays
  - claim 12: role condition, serves 2, fate stays
  - claim 13: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-landed.md, word for word:

~~~
## F-129, "A size is carried at run time as a descriptor from `RTTIsize.of`, and a program whose ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-landed-1.md): F-129 · split: keeps "the compiled runtime: sizes at run time" (owner) · parts: "the code generator: template dispatchers and generic arms" (6, 10) to F-136 · defects: R-962 (5); R-307 (7); R-408 (9); R-413 (10); R-414 (11); R-416 (12) · check: a row's status disagrees.
- Now: F-129 · split: keeps "the compiled runtime: sizes at run time" (owner) · parts: "the code generator: template dispatchers and generic arms" (10) to F-136 · defects: R-962 (5); R-1173 (7); R-408 (9); R-414 (11); R-416 (12) · check: a ledger row's status disagrees · refreshed.
- Claims:
  - c1 · property · claim · the compiled runtime: sizes at run time · A size is carried at run time as one descriptor per size value from `RTTIsize.of`, a supertype only of an equal size. → stays
  - c2 · property · claim · the compiled runtime: sizes at run time · A program whose sizes are known at compile time loads, dispatches and runs compiled. → stays
  - c3 · pointer · requirement of c1 · the compiled runtime: sizes at run time · It builds P-41. → stays
  - c4 · property · claim · the compiled runtime: sizes at run time · A size read as a value is a `ZZ32` that the class loader writes in with `FZZ32.make`. → stays
  - c5 · defect · condition of c4 · the compiled runtime: sizes at run time · Beyond 31 bits it is `FZZ32.makeSize`, a `java.lang.Error` that no `catch` sees (R-962; `MethodInstantiater.java`, by reading). → stays; description to R-962
  - c6 · property · condition of c2 · the compiled runtime: sizes at run time · Closures and tasks capture a size as a free static parameter (F-135). → stays
  - c7 · defect · condition of c2 · the compiled runtime: sizes at run time · A size that `reflect` makes from a run-time number runs compiled, read back or dispatched on; a generic declaration called on such a size through the opening of `NatParam` (F-270) dies, since the code generator writes the opened size's name into the template (R-1173). → stays; description to R-1173
  - c8 · tests · evidence of c1, c2, c4 · the compiled runtime: sizes at run time · Gated by `compiler_tests/NatRt*`. → stays
  - c9 · defect · condition of c2 · the compiled runtime: sizes at run time · A `ZZ32Vector` passed to a generic constructor fails at load (R-408). → stays; description to R-408
  - c10 · property (on 2026-11-24 defect) · claim · the code generator: template dispatchers and generic arms · A dispatched overload arm whose static parameter has a concrete generic bound, sized or a type instance, dispatches compiled (`NatBoundDisp`, `TypeBoundDisp`). → moves to F-136
  - c11 · defect · condition of c2 · the compiled runtime: sizes at run time · An object extending two instantiations of one trait, one at a static parameter, passes the checker and dies at load (R-414). → stays; description to R-414
  - c12 · defect · condition of c2 · the compiled runtime: sizes at run time · Walk refuses at load `g(b: Tg[\3\])` beside `g(b: Tg[\4\])`, which the compiled run dispatches (R-416). → stays; description to R-416
  - c13 · pointer · evidence of c1 · the compiled runtime: sizes at run time · Detail in `rung-size-runtime/REPORT.md` sections 1 and 9. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-landed-1.md`, F-129; a claim new at the base names its overlaps in its sentence.
- Checks: a ledger row's status disagrees
- Shape: several subjects. Title: a size is carried as a descriptor, and a program with sizes known at compile time runs compiled, apart from open cases (c1, c2); the body serves it, with a dispatched arm's bound (c10) F-136's.
- Note: c6 points to F-135, which holds the capture, so it stays as a pointer; the old map sent it to F-136. c7 is a property at the base with R-1173's defect (R-307 split on 2026-11-30); c10 is a property (R-413 fixed) and goes to F-136 with its two tests.
~~~

### F-134
- The map's line: F-134 · rewritten in place: "both paths: typecase and its bound names" (owner F-382) · defects: R-340, R-498 (3); no row named (5).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: B-typecase "both paths: typecase and its bound names", owner F-382 (claims 1, 2, 3, 4, 5, 6, 7).
- Defect: claim 3, ledger rows 340, 498.
- Defect: claim 5, ledger row .
- Group of overlap O76, "Clause-bound names": a typecase or catch clause's bound name; with F-71 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: role evidence, fate stays
  - claim 7: fate stays
- Its claims, from claims-landed-1.md, word for word:

~~~
## F-134, "A typecase or catch clause's bound name is a local on the compiled path"

- Claims:
  - c1 · property · the code generator: clause-bound names · A `typecase` or `catch` clause's bound name is a local on the compiled path.
  - c2 · property · the code generator: clause-bound names · So the compiled `cast[\T\]` matches a value of type `T`, and `cast[\ZZ32\](0)` still throws, a numeral not being a `ZZ32`.
  - c3 · defect · the code generator: clause-bound names · A name bound inside a clause's pattern is open (R-340, R-498).
  - c4 · property · the code generator: task arms · In a `do … also` arm after the first, a local and a `try` with a named `catch` compile.
  - c5 · defect · the code generator: task arms · A named `typecase` clause in such an arm has no gated test.
  - c6 · tests · the code generator: clause-bound names · Gated by `TypecaseBindRungG`, `CastBindRungG`, `ClauseBindingRungB`; c4 by `TaskArmLocalSlot`, `TryInArmRungG`.
  - c7 · pointer · · Detail in `rung-generic-runtime/REPORT.md` sections 1 and 10.
- Overlap:
  - c1: F-71 ("the clause-binding form ... runs on both paths ... (F-134)"). Searched `typecase`, `clause-binding`.
  - c2: none found (searched `cast[\ZZ32`).
  - c3: F-37 and F-373 cite R-340 for other forms (a `case` body with coercions, a label block). Searched `row 340`, `row 498`.
  - c4: none found (searched `TaskArmLocalSlot`, `also`).
- Checks: no finding. Scout: tests found; R-340 and R-498 agree.
- Shape: one subject, with a side claim on task arms (c4, c5). Title: clause-bound names are locals; the body serves it.
~~~

### F-135
- The map's line: F-135 · stays as it is: "the code generator: template dispatchers and generic arms" (owner F-136) · refreshed (was split).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: G-tmpl "the code generator: template dispatchers and generic arms", owner F-136 (claims 1, 2, 3, 4, 5, 6).
- Group of overlap O16, "The class loader and generic instances": the first load of an instance, the lock, size descriptors, generic tasks; with F-18 (in this chunk), F-25 (in this chunk), F-129 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: role condition, fate stays
  - claim 5: role evidence, fate stays
  - claim 6: fate stays
- Its claims, from claims-landed-1.md, word for word:

~~~
## F-135, "On the compiled path, a parallel task in a generic declaration is generic"

- Claims:
  - c1 · property · the code generator: generic tasks · A parallel task in a generic declaration is generic over the enclosing static parameters that it uses.
  - c2 · property · the code generator: generic tasks · The task class is a template that the class loader instantiates at the enclosing call's static arguments.
  - c3 · property · the code generator: generic tasks · So the operands of a parallel operator such as `||` in a generic method run in such task classes.
  - c4 · property · walk: tasks · Walk makes no task classes.
  - c5 · tests · the code generator: generic tasks · Gated by `NatRtTask` and `NatRtMethBoth`.
  - c6 · pointer · · Detail in `rung-generic-runtime/REPORT.md` section 1.
- Overlap:
  - c1, c2: F-129 ("Closures and tasks capture a size as a free static parameter (F-135)"); the skill (SKILL.md, the template class). Searched `free static parameter`, `task class`.
  - c3, c4: none found (searched `task class`, `NatRtTask`).
- Checks: no finding. Scout: tests found.
- Shape: one subject. Title: generic tasks; the body serves it.
~~~

### F-136
- The map's line: F-136 · rewritten in place: "the code generator: template dispatchers and generic arms" (owner) · cut: history 8 · defects: no row named (3); no row named (4); R-499 (5); R-495 (6); R-496 (7) · refreshed.
- Shape: mostly a defect. Disposition: rewritten.
- Subjects of its claims: G-tmpl "the code generator: template dispatchers and generic arms", owner F-136 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10).
- Claims to move out of the entry, by kind: history 8.
- Defect: claim 3, ledger row .
- Defect: claim 4, ledger row .
- Defect: claim 5, ledger row 499.
- Defect: claim 6, ledger row 495.
- Defect: claim 7, ledger row 496.
- Group of overlap O13, "Refused examples and the alternatives to the rule": the specification's examples that the rule refuses, the forest rule and route C; with F-45 (not in this chunk, chunk comprises), F-46 (not in this chunk, chunk comprises), F-47 (not in this chunk, chunk comprises), F-52 (not in this chunk, chunk comprises), F-167 (not in this chunk, chunk comprises), F-168 (not in this chunk, chunk integers).
- Group of overlap O30, "Inference with coercion and the instance at the bounds": P-48's instance, the intersection of the bounds, R-388, R-507, R-510, R-511, R-559, R-587; with F-51 (not in this chunk, chunk inference), F-55 (not in this chunk, chunk inference), F-73 (not in this chunk, chunk inference), F-76 (not in this chunk, chunk overloading), F-78 (not in this chunk, chunk inference), F-84 (not in this chunk, chunk arrays), F-92 (not in this chunk, chunk arrays), F-137 (not in this chunk, chunk inference), F-138 (not in this chunk, chunk integers), F-141 (not in this chunk, chunk inference), F-143 (not in this chunk, chunk inference), F-173 (not in this chunk, chunk inference), F-271 (not in this chunk, chunk inference), F-273 (not in this chunk, chunk inference).
- Group of overlap O75, "Template dispatchers": an arm called at the dispatcher (R-496); with F-45 (not in this chunk, chunk comprises), F-273 (not in this chunk, chunk inference).
- Group of overlap O85, "The number types as value objects": the payload classes, the merger of the five types; with F-75 (not in this chunk, chunk overloading), F-131 (not in this chunk, chunk integers), F-301 (not in this chunk, chunk natives), F-302 (not in this chunk, chunk runtime), F-353 (not in this chunk, chunk runtime), F-359 (not in this chunk, chunk integers), F-361 (not in this chunk, chunk integers), F-375 (not in this chunk, chunk overloading), F-379 (not in this chunk, chunk integers), F-382 (in this chunk), F-388 (not in this chunk, chunk integers), F-395 (not in this chunk, chunk natives), F-396 (not in this chunk, chunk runtime).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: fate stays
  - claim 8: role history, fate cut
  - claim 9: role evidence, fate stays
  - claim 10: fate stays
- Its claims, from claims-landed-1.md, word for word:

~~~
## F-136, "On the compiled path, a generic top-level function, as an arm of a template dispatcher"

- Claims:
  - c1 · property · the code generator: template dispatchers · A generic top-level arm of a template dispatcher is called at the dispatcher's static parameters by position, where the counts match and each is a type.
  - c2 · property · the code generator: template dispatchers · Otherwise, by reading of `OverloadSet`, the dispatcher reads the arm's static arguments from the argument's run-time value.
  - c3 · defect · the code generator: template dispatchers · Not measured for a count that differs or a dispatcher with a `nat`, `int`, `bool` or `opr` parameter (F-45).
  - c4 · defect · the code generator: template dispatchers · The arm's kinds are not checked, so a `nat` arm at a type parameter is not guarded out (by reading).
  - c5 · defect · the code generator: template dispatchers · Where one arm is more specific but does not line up, the less specific arm can run, and the checker accepts such arms (R-499).
  - c6 · defect · the code generator: generic dotted methods · Generic dotted methods die with `ClassCastException` (R-495).
  - c7 · defect · the code generator: generic beside plain · A generic beside a plain declaration reached through `Any` dies the same (R-496), but runs where the argument is a `ZZ32` (F-388).
  - c8 · history · the code generator: template dispatchers · For template dispatchers both forms are fixed (R-493, R-494).
  - c9 · tests · the code generator: template dispatchers · Gated by `Dispatch*ArmRungG`; c7's `ZZ32` case by `GenericBesidePlainZZ32.test`.
  - c10 · pointer · · Detail in `rung-generic-runtime/REPORT.md` sections 7 and 9.
- Overlap:
  - c1: F-45 ("The call at the dispatcher's static arguments is built for template dispatchers (F-136)"). Searched `template dispatcher`, `OverloadSet` (F-38, F-40, F-41 and others name it for other subjects).
  - c3, c4: F-45 ("by reading, not for one with an `opr` or `nat` static parameter"). Searched `opr`, `nat` static parameter.
  - c5: none found (searched `row 499`).
  - c6: none found (searched `row 495`).
  - c7: F-273 (R-496, the specification's second example). Searched `row 496`.
- Checks: no finding. Scout: tests found; R-493, R-494 FIXED agree; 495, 496, 499 agree.
- Shape: mostly a defect, around one subject (the code generator: template dispatchers). Title: an arm is called at the dispatcher's parameters; the body's remainder serves it as limits.
~~~

### F-140
- The map's line: F-140 · split: keeps "the checker: sizes" (owner F-67) · parts: "walk: sizes" (4, 8, 11) to F-20 · cut: plan 10 · defects: R-675 (6); R-527 (8); R-962 (9); no row named (11) · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: C-sizes "the checker: sizes", owner F-67 (claims 1, 2, 3, 5, 6, 7, 9, 12); W-sizes "walk: sizes", owner F-20 (claims 4, 8, 11); S-sizes "the specification: sizes", owner F-176 (claims 10).
- A part goes to another entry: claims 4, 8, 11, subject "walk: sizes", owner F-20, to F-20 (in this chunk).
- Claims to move out of the entry, by kind: plan 10.
- Defect: claim 6, ledger row 675.
- Defect: claim 8, ledger row 527.
- Defect: claim 9, ledger row 962.
- Defect: claim 11, ledger row .
- Group of overlap O26, "Sizes as values and out of range": a size's range and its arithmetic (R-962, R-675, R-767); with F-74 (not in this chunk, chunk numerals), F-129 (in this chunk), F-146 (in this chunk), F-176 (in this chunk), F-222 (in this chunk), F-342 (not in this chunk, chunk numerals).
- Group of overlap O27, "Sizes at a where clause": the opening of where-clause variables and sizes in comprises (R-307); with F-121 (not in this chunk, chunk comprises), F-129 (in this chunk), F-146 (in this chunk), F-176 (in this chunk), F-181 (not in this chunk, chunk classes), F-222 (in this chunk), F-251 (not in this chunk, chunk comprises), F-270 (not in this chunk, chunk comprises), F-377 (not in this chunk, chunk comprises).
- Group of overlap O32, "A numeral's default": the default where nothing fixes a type, by value under walk, through its coercion compiled; with F-57 (not in this chunk, chunk numerals), F-73 (not in this chunk, chunk inference), F-74 (not in this chunk, chunk numerals), F-79 (not in this chunk, chunk numerals), F-118 (not in this chunk, chunk numerals), F-123 (not in this chunk, chunk numerals), F-131 (not in this chunk, chunk integers), F-262 (not in this chunk, chunk numerals), F-263 (not in this chunk, chunk integers), F-304 (not in this chunk, chunk numerals), F-326 (not in this chunk, chunk integers), F-339 (not in this chunk, chunk numerals), F-340 (not in this chunk, chunk numerals), F-341 (not in this chunk, chunk numerals), F-342 (not in this chunk, chunk numerals), F-345 (not in this chunk, chunk numerals), F-347 (not in this chunk, chunk numerals), F-366 (not in this chunk, chunk numerals), F-402 (not in this chunk, chunk numerals), F-407 (not in this chunk, chunk numerals).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role condition, fate stays
  - claim 4: role claim, fate move F-20
  - claim 5: fate stays
  - claim 6: role condition, fate stays
  - claim 7: role evidence, fate stays
  - claim 8: role claim, fate move F-20
  - claim 9: role condition, fate stays
  - claim 10: role history, fate cut
  - claim 11: role claim, fate move F-20
  - claim 12: fate stays
- Its claims, from claims-landed-1.md, word for word:

~~~
## F-140, "A size beyond `NN32` or `ZZ32` is refused by the compiled checker when it is a literal"

- Claims:
  - c1 · property · the checker: size range · The checker refuses a literal or folded size outside its kind: 0 to 4294967295 for `nat`, `ZZ32`'s range for `int`.
  - c2 · pointer · · It builds P-40.
  - c3 · property · walk: size range · Walk refuses such a size at run time, where it binds it to a static parameter.
  - c4 · property · walk: size arithmetic · Walk reads and computes a size exactly: as a value, a `ZZ32` up to 2^31-1 and a `ZZ64` above.
  - c5 · property · the checker: size range · The checker types such a value `ZZ32` (P-173, F-342).
  - c6 · defect · the compiled runtime: class loader size checks · The class loader checks no size it computes: `next[\nat k\]()` answers 4294967296 at `k = 4294967295` (R-675; F-222).
  - c7 · tests · the checker: size range · Walk's reading by `NatBigSizeWalk`; the refusals by `XXXNatRangeChecker`, `XXXNatArithRangeChecker`, `NatRtBigSize` and five `XXX...Walk` tests, each passing because its program is refused.
  - c8 · defect · walk: size range · An array of a static size from 2^31 to 2^32-1 stops at its store's factory where no catch sees it (R-527).
  - c9 · defect · the compiled runtime: sizes at run time · A size of 2^31 or more read as a value raises an uncatchable `java.lang.Error` compiled, and is a `ZZ64` under walk, where P-173 makes it a `ZZ32` (R-962, contested).
  - c10 · plan · the specification: size range · No decision says where such a size is refused.
  - c11 · defect · walk: size range · Under walk a `ZZ32`-declared return passes such a size on as a `ZZ64`.
  - c12 · pointer · · Detail in `rung-size-range/REPORT.md`.
- Overlap:
  - c1: none found for the checker's range (searched `4294967295`, `XXXNatRangeChecker`).
  - c4: F-74 ("A size used as a value is a `ZZ32` up to 2^31-1 and a `ZZ64` above ... (F-140; R-962)"). Searched `row 962`.
  - c5: F-342 ("A `nat` or `int` parameter read as a value is a `ZZ32`"). Searched `read as a value`.
  - c6: F-146 ("The compiled class loader can make a size outside its kind's range ... (R-675)"), F-222 ("The compiled class loader checks no size it computes against its kind ... (R-675)"). Searched `row 675`.
  - c8: none found (searched `row 527`, `makeJavaArrayStore`).
  - c9: F-129 (R-962, the same error), F-74. Searched `row 962`.
- Checks: no finding. Scout: all tests found; R-527, R-675 agree, 962 CONTESTED and the entry says so.
- Shape: several subjects (the checker: size range; walk: size range and size arithmetic; the compiled runtime: class loader size checks). Title: the checker and walk refuse out-of-range sizes, walk reads sizes exactly; the body serves it, but c6 and c9 belong to F-146/F-222 and F-129.
~~~

### F-146
- The map's line: F-146 · rewritten in place: "the checker: sizes" (owner F-67) · defects: R-683 (5); R-767 (6); R-675 (7) · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: C-sizes "the checker: sizes", owner F-67 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9).
- Defect: claim 5, ledger row 683.
- Defect: claim 6, ledger row 767.
- Defect: claim 7, ledger row 675.
- Group of overlap O25, "Sizes in the checker": nat and int parameters checked, 'Could not infer static argument', R-400; with F-20 (in this chunk), F-38 (in this chunk), F-50 (not in this chunk, chunk overloading), F-67 (in this chunk), F-68 (in this chunk), F-69 (in this chunk), F-176 (in this chunk).
- Group of overlap O26, "Sizes as values and out of range": a size's range and its arithmetic (R-962, R-675, R-767); with F-74 (not in this chunk, chunk numerals), F-129 (in this chunk), F-140 (in this chunk), F-176 (in this chunk), F-222 (in this chunk), F-342 (not in this chunk, chunk numerals).
- Group of overlap O27, "Sizes at a where clause": the opening of where-clause variables and sizes in comprises (R-307); with F-121 (not in this chunk, chunk comprises), F-129 (in this chunk), F-140 (in this chunk), F-176 (in this chunk), F-181 (not in this chunk, chunk classes), F-222 (in this chunk), F-251 (not in this chunk, chunk comprises), F-270 (not in this chunk, chunk comprises), F-377 (not in this chunk, chunk comprises).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: role condition, fate stays
  - claim 7: role condition, fate stays
  - claim 8: role evidence, fate stays
  - claim 9: fate stays
- Its claims, from claims-landed-1.md, word for word:

~~~
## F-146, "The compiled checker accepts arithmetic in a size"

- Claims:
  - c1 · property · the checker: size arithmetic · The compiled checker accepts arithmetic in a size.
  - c2 · pointer · · It builds P-55, the curator's decision on arithmetic in a size.
  - c3 · property · the checker: size arithmetic · Two sizes are the same where their written forms match once each operation on numerals is computed.
  - c4 · property · the checker: size arithmetic · They differ only as two different numerals or two different size parameters; any other pair is not known to differ.
  - c5 · defect · the checker: size arithmetic · So the checker calls a `typecase` clause unreachable that walk reaches at equal arguments (R-683, contested).
  - c6 · defect · walk: size arithmetic · Neither path infers a static parameter that a parameter type writes inside an operation (R-767).
  - c7 · defect · the compiled runtime: class loader size checks · The class loader can make a size outside its kind's range, where walk refuses it (R-675).
  - c8 · tests · the checker: size arithmetic · Gated by `compiler_tests/NatArith*`.
  - c9 · pointer · · Detail in `rung-size-expressions/REPORT.md` section 1 and 12.
- Overlap:
  - c1, c3, c4: F-176 ("two size arguments are identical when they are written alike once each operation ... Two sizes are known to differ when they are two different numerals"), the skill (revival-changes.md:83). Searched `P-55`, `written form`, `known to differ`.
  - c5: none found (searched `row 683`).
  - c6: F-176 (R-767, `IntNat.unifyStaticArg`). Searched `row 767`.
  - c7: F-140, F-222 (R-675). Searched `row 675`.
- Checks: no finding. Scout: tests found; R-675, R-767 agree, 683 CONTESTED agrees; "Item 15, 15a with its part (b)" is bold text at line 16 inside section 1, not a heading.
- Shape: one subject (the checker: size arithmetic), with c6 and c7 from other subjects. Title: the checker accepts size arithmetic and compares by written form; the body serves it.
~~~

### F-222
- The map's line: F-222 · rewritten in place: "walk: sizes" (owner F-20) · defects: R-675 (4) · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: W-sizes "walk: sizes", owner F-20 (claims 1, 2, 3, 4, 5, 6).
- Defect: claim 4, ledger row 675.
- Group of overlap O26, "Sizes as values and out of range": a size's range and its arithmetic (R-962, R-675, R-767); with F-74 (not in this chunk, chunk numerals), F-129 (in this chunk), F-140 (in this chunk), F-146 (in this chunk), F-176 (in this chunk), F-342 (not in this chunk, chunk numerals).
- Group of overlap O27, "Sizes at a where clause": the opening of where-clause variables and sizes in comprises (R-307); with F-121 (not in this chunk, chunk comprises), F-129 (in this chunk), F-140 (in this chunk), F-146 (in this chunk), F-176 (in this chunk), F-181 (not in this chunk, chunk classes), F-251 (not in this chunk, chunk comprises), F-270 (not in this chunk, chunk comprises), F-377 (not in this chunk, chunk comprises).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: role condition, fate stays
  - claim 5: role evidence, fate stays
  - claim 6: fate stays
- Its claims, from claims-landed-2.md, word for word:

~~~
## F-222, "Walk computes a power in a size exactly"

- Claims:
  - c1 · property · walk: size arithmetic · Walk computes a power in a size exactly, as the compiled path does.
  - c2 · property · walk: size arithmetic · Walk refuses a negative exponent, which can come only from a static parameter.
  - c3 · property · walk: size range · A power beyond its parameter's kind is refused at binding, as any size is (F-140).
  - c4 · defect · the compiled runtime: class loader size checks · The class loader checks no size it computes against its kind, and stops on a negative exponent with a Java exception (R-675).
  - c5 · tests · walk: size arithmetic · Gated by `NatArithPowerWalk` and `NatPower*Walk`.
  - c6 · pointer · · Detail in `rung-popl-examples/REPORT.md` sections 3 and 6.
- Overlap:
  - c1: F-176 ("F-222 walk's arithmetic"), F-140 ("Walk reads and computes a size exactly"). Searched `power in a size`, `exactly`, `NatPower`.
  - c2: the skill (revival-changes.md:83 "Walk refuses a negative exponent"). Searched `negative exponent` (F-261, F-262, F-263 use it for integer powers).
  - c3: F-140 (whole claim). Searched `refused at binding`, `binds`.
  - c4: F-140 ("The compiled class loader checks no size that it computes ... (R-675; F-222)"), F-146 (R-675). Searched `row 675`.
- Checks: no finding. Scout: tests found; R-675 agrees.
- Shape: one subject (sizes) across two paths. Title: walk's exact power and refusal of a negative exponent; the body serves it, with c3 and c4 F-140's.
~~~

### F-382
- The map's line: F-382 · rewritten in place: "both paths: typecase and its bound names" (owner) · defects: R-1064 (6).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: B-typecase "both paths: typecase and its bound names", owner F-382 (claims 1, 2, 3, 4, 5, 6, 7, 8).
- Defect: claim 6, ledger row 1064.
- Group of overlap O85, "The number types as value objects": the payload classes, the merger of the five types; with F-75 (not in this chunk, chunk overloading), F-131 (not in this chunk, chunk integers), F-136 (in this chunk), F-301 (not in this chunk, chunk natives), F-302 (not in this chunk, chunk runtime), F-353 (not in this chunk, chunk runtime), F-359 (not in this chunk, chunk integers), F-361 (not in this chunk, chunk integers), F-375 (not in this chunk, chunk overloading), F-379 (not in this chunk, chunk integers), F-388 (not in this chunk, chunk integers), F-395 (not in this chunk, chunk natives), F-396 (not in this chunk, chunk runtime).
- Group of overlap O101, "Typecase tuple patterns": how each path binds a typecase clause's tuple pattern; with F-417 (in this chunk), F-384 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: role evidence, fate stays
  - claim 8: fate stays
- Its claims, from claims-landed-3.md, word for word:

~~~
## F-382 "A `typecase` arm whose name names no type is a static error on both paths"

Claims:
1. A `typecase` arm whose name names no type is a static error on both paths, 'X is undefined.' — both paths: typecase arm names — property
2. An arm at a type parameter in scope tests against its static argument — both paths: typecase arm names — property
3. The disambiguator resolves a clause's type as every other type, so a bare arm `Id =>`, or a name in an arrow type or static argument inside the arm, that names nothing in scope is a static error (`TypeDisambiguator.java`) — both paths: typecase arm names — property
4. So a binder over every value is written `x: Any =>` — both paths: typecase arm names — property
5. An element of a tuple of names, `(x, y) =>`, is the team's binding form and binds — both paths: typecase arm names — property
6. So under walk an undefined name there takes a value of every type (R-1064) — walk: typecase arm names — defect (R-1064, CONTESTED)
7. Tests: three walk tests and three compiled tests — both paths: typecase arm names — tests
8. Detail in `rung-typecase-unbound-arm/REPORT.md` — both paths: typecase arm names — pointer

Overlap:
- 1, 3: F-379 ("a case arm at one of those names is refused on both paths, 'Int is undefined.' (R-959, fixed; F-382)"); F-361 ("such as `Int`, matches every value with no message (R-959)"). Searched [is undefined], [R-959], [TypeDisambiguator].
- 2, 4, 5: none found. Searched [x: Any =>], [tuple of names].
- 6: none found in FACTS. Searched [R-1064]. Skill: `revival-changes.md:91`.

Checks: sound as checked; R-1064 CONTESTED, which the entry states as a plain consequence; the scout records it as agreeing ("for every row it calls a limit or gap the status is open").

Shape: one subject (both paths: typecase arm names), with walk's gap.
Title: an undefined typecase arm name is a static error on both paths; the body serves it.
~~~

### F-384
- The map's line: F-384 · rewritten in place: "the compiled runtime: the class loader's instances" (owner F-18) · defects: R-1067 (7) · refreshed (was split).
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: R-loader "the compiled runtime: the class loader's instances", owner F-18 (claims 1, 2, 3, 5, 7, 8, 9); G-selfcast "the code generator: casts of self and intersection receivers", owner F-377 (claims 4); G-walls "the code generator: what it refuses against the one library", owner F-34 (claims 6).
- Defect: claim 7, ledger row 1067.
- Group of overlap O38, "Intersection types and coverage": the Meet Rule by coverage, the intersection, R-546, R-547; with F-76 (not in this chunk, chunk overloading), F-175 (not in this chunk, chunk comprises), F-227 (not in this chunk, chunk comprises), F-386 (not in this chunk, chunk comprises), F-408 (not in this chunk, chunk export).
- Group of overlap O101, "Typecase tuple patterns": how each path binds a typecase clause's tuple pattern; with F-417 (in this chunk), F-382 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role claim, fate stays
  - claim 3: role claim, fate stays
  - claim 4: fate stays
  - claim 5: role evidence, fate stays
  - claim 6: fate stays
  - claim 7: role condition, fate stays
  - claim 8: role evidence, fate stays
  - claim 9: fate stays
- Its claims, from claims-landed-3.md, word for word:

~~~
## F-384 "The code generator's kind environment holds the static parameters in scope"

Claims:
1. The code generator's kind environment holds the static parameters in scope where it reads a declaration's types: a type's inherited methods with the type's static parameters and `where` clause, a generic body with its own — the code generator: kind environment — property
2. `forTypecase` binds each name of a clause's tuple pattern to its element on the compiled path — the code generator: typecase bindings — property
3. So a generic trait's member under a `where`-clause `comprises`, a call of it in a generic body, and a `typecase` of `app`'s form whose arms call no method on an intersection-typed name compile and run (R-812, R-822, R-1066, fixed) — the code generator: kind environment — history
4. A method call on a name typed by an intersection compiles by F-386's cast — the code generator: intersection receivers — pointer
5. No test calls such a method on a tuple pattern's name, the form of `app`'s arms 2 and 3 — the code generator: typecase bindings — detail
6. F-34 gives the code generator's measure on the one library since this repair — the code generator: measure on the one library — pointer
7. A clause's name bound at a trait above its selector's object type fails verification at a method call on it (R-1067) — the code generator: typecase bindings — defect (R-1067)
8. Tests: three compiled tests — the code generator: kind environment — tests
9. Detail in `rung-kind-env-generic/REPORT.md` — the code generator: kind environment — pointer

Overlap:
- 1: F-181 and F-281 ("compiles where a listed generic type gives a member's body (R-812, fixed; F-384)"); F-184 (`T is not in the kind env` for a generic object without static arguments); F-365 (the checker's kind environment). Searched [kind env], [R-812], [R-822], [R-1066].
- 2: F-386 (the one library's `app` and a `typecase` binder's intersection). Searched [forTypecase], [`app`].
- 7: none found in FACTS. Searched [R-1067]. Skill: `compiler.md:157`.

Checks: sound as checked; R-812, R-822, R-1066 FIXED, R-1067 NEGATIVE-VERIFIED, agree.

Shape: several subjects (the code generator: kind environment; the code generator: typecase bindings).
Title: two facts joined by "and", the kind environment and the tuple-pattern names; the body serves both.
~~~

### F-385
- The map's line: F-385 · rewritten in place: "the compiled runtime: the class loader's instances" (owner F-18) · defects: R-1052 (4) · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: R-loader "the compiled runtime: the class loader's instances", owner F-18 (claims 1, 2, 3, 4, 5, 6).
- Defect: claim 4, ledger row 1052.
- Group of overlap O48, "Self types": C[\X\] & X, casts of self, getters (R-713, R-786); with F-225 (not in this chunk, chunk comprises), F-227 (not in this chunk, chunk comprises), F-258 (not in this chunk, chunk overloading), F-277 (not in this chunk, chunk overloading), F-318 (not in this chunk, chunk overloading), F-377 (not in this chunk, chunk comprises), F-394 (not in this chunk, chunk classes), F-406 (not in this chunk, chunk classes), F-408 (not in this chunk, chunk export).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role requirement, fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: role evidence, fate stays
  - claim 6: fate stays
- Its claims, from claims-landed-3.md, word for word:

~~~
## F-385 "The class loader chooses a compiled call's opcode from the owner's class file, without loading the owner"

Claims:
1. Where an instantiated template calls a method by `invokeinterface` on a type that becomes a plain class name, `MethodInstantiater.visitMethodInsn` reads `ACC_INTERFACE` from that name's class file and uses `invokevirtual` for a class — the compiled runtime: class loader instantiation — property
2. So an object that lists a self-typed trait first runs a default body that calls a method on a value of the self-type parameter (R-1052, fixed) — the compiled runtime: class loader instantiation — history
3. By reading, not measured nor tested: the read keeps no cache, so each such call site of each expansion reads a class file — the compiled runtime: class loader instantiation — property
4. By reading: a class that the loader generates has no class file and is loaded as before, so a generic object that lists a self-typed trait first may still fail as R-1052 did — the compiled runtime: class loader instantiation — defect (no open row; R-1052 FIXED)
5. Test `compiler_tests/SelfTypeParameterReceiverRun` — the compiled runtime: class loader instantiation — tests
6. Detail in `rung-self-arm-closure/REPORT.md` and `reviews/batch-33-review.md` — the compiled runtime: class loader instantiation — pointer

Overlap:
- 1, 3: F-39 (a change to `MethodInstantiater`, measured, not landed); F-129 (`MethodInstantiater.java:225-237`, a size). Neither says the same. Searched [MethodInstantiater], [invokeinterface], [invokevirtual].
- 4: F-225 ("where the object lists the trait first (R-1052, fixed); F-385 gives how, and the generic object for which …"). Searched [R-1052]. Skill: `revival-changes.md:41` says no test covers the generic object (R-1052), though R-1052 is FIXED (scout item 5).

Checks: sound as checked; claims 3 and 4 are "by reading" in the entry itself; the scout notes the skill's sentence on R-1052.

Shape: one subject (the compiled runtime: class loader instantiation).
Title: the opcode from the owner's class file; the body serves it.
~~~

### F-417
- The map's line: F-417 · rewritten in place: "both paths: typecase and its bound names" (owner F-382) · defects: R-1164 (3) · new since 2026-11-24.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: B-typecase "both paths: typecase and its bound names", owner F-382 (claims 1, 2, 3, 4, 5, 6).
- Defect: claim 3, ledger row 1164.
- Group of overlap O101, "Typecase tuple patterns": how each path binds a typecase clause's tuple pattern; with F-384 (in this chunk), F-382 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role requirement, serves 1, fate stays
  - claim 3: role condition, serves 1, fate stays
  - claim 4: role mechanism, serves 1, fate stays
  - claim 5: role evidence, serves 1, fate stays
  - claim 6: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-landed.md, word for word:

~~~
## F-417, "Under walk a typecase tuple pattern binds by position"

- Base: new since 2026-11-24.
- Now: F-417 · rewritten in place: "both paths: typecase and its bound names" (owner F-382) · defects: R-1164 (3) · new since 2026-11-24.
- Claims:
  - c1 · property · claim · both paths: typecase and its bound names · Under walk, where a `typecase` clause's pattern is a tuple of two or more bindings and the value a tuple, each plain name binds its own element, as compiled (F-384), a type pattern binds no name and a nested pattern binds inside its element; elsewhere a single name takes the whole value. → stays
  - c2 · property · requirement of c1 · both paths: typecase and its bound names · So `(s: String, ZZ32) => s` gives the string and `(first, ZZ32) => first` gives `"s"` for `("s", 3)`. → stays
  - c3 · defect · condition of c1 · both paths: typecase and its bound names · Two `_` names in one pattern still stop, 'Redefinition of Var/value _' (R-1164). → stays; description to R-1164
  - c4 · detail · mechanism of c1 · both paths: typecase and its bound names · Source: `Evaluator.java`, `forTypecase`, `bindByPosition`, `bindNested`. → stays
  - c5 · tests · evidence of c1 · both paths: typecase and its bound names · Tests: `TypecaseTypeOnlyElementWalk.fss`, `TypecaseTupleArmMixedBinderWalk.fss`. → stays
  - c6 · pointer · evidence of c1 · both paths: typecase and its bound names · Detail in `rung-walk-evaluator-small-defects/REPORT.md`. → stays
- Overlap:
  - c1: F-384 (the compiled path binds a tuple pattern's names), F-382 (only an element of a tuple of names still binds). Searched "tuple pattern", `bindByPosition`, "tuple of names". c3: none found (searched "R-1164").
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: under walk a typecase tuple pattern binds by position (c1); the body serves it.
~~~

### F-176
- The map's line: F-176 · rewritten in place: "the specification: sizes" (owner) · defects: R-767 (9) · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: S-sizes "the specification: sizes", owner F-176 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10).
- Defect: claim 9, ledger row 767.
- Group of overlap O25, "Sizes in the checker": nat and int parameters checked, 'Could not infer static argument', R-400; with F-20 (in this chunk), F-38 (in this chunk), F-50 (not in this chunk, chunk overloading), F-67 (in this chunk), F-68 (in this chunk), F-69 (in this chunk), F-146 (in this chunk).
- Group of overlap O26, "Sizes as values and out of range": a size's range and its arithmetic (R-962, R-675, R-767); with F-74 (not in this chunk, chunk numerals), F-129 (in this chunk), F-140 (in this chunk), F-146 (in this chunk), F-222 (in this chunk), F-342 (not in this chunk, chunk numerals).
- Group of overlap O27, "Sizes at a where clause": the opening of where-clause variables and sizes in comprises (R-307); with F-121 (not in this chunk, chunk comprises), F-129 (in this chunk), F-140 (in this chunk), F-146 (in this chunk), F-181 (not in this chunk, chunk classes), F-222 (in this chunk), F-251 (not in this chunk, chunk comprises), F-270 (not in this chunk, chunk comprises), F-377 (not in this chunk, chunk comprises).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: fate stays
  - claim 8: fate stays
  - claim 9: role condition, fate stays
  - claim 10: role evidence, fate stays
- Its claims, from claims-spec.md, word for word:

~~~
## F-176 "The specification allows arithmetic in a size"

Claims:
1. The specification allows arithmetic in a size — the specification: sizes — property
2. Two size arguments are identical when written alike once each operation whose operands are numerals is replaced by its value — the specification: sizes — property
3. It states P-55 — the specification: sizes — pointer
4. By the grammar, a size is a numeral, a name, a sum, a difference, a product, a power to a numeral or a name, or a bracketed size — the specification: sizes — property
5. So `2 3` and `6` are identical, but `s0 s1` and `s1 s0` are not — the specification: sizes — property
6. Two types are identical when they have the same name and identical static arguments, sizes compared this way — the specification: sizes — property
7. Two sizes are known to differ when they are two different numerals; a static parameter, or a size holding one, is not known to differ from a numeral — the specification: sizes — property
8. F-146 gives the compiled checker, and F-222 walk's arithmetic — the specification: sizes — pointer
9. When walk infers a size parameter from a call's argument type, it matches a numeral and binds a name, and solves no size written as an operation, read in `IntNat.unifyStaticArg` and observed in R-767 — walk: size inference — defect (R-767)
10. Source: `types-vals-vars.tex:49-62` and the grammar's `IntExpr` — the specification: sizes — detail

Overlap:
- 1, 2, 5: F-146 ("The compiled checker accepts arithmetic in a size, and compares two sizes by their written form once it has computed …"); F-67 ("so `2 3` equals `6` but `m n` does not equal `n m` (F-146)"). Searched [arithmetic in a size], [sizes identical], [2 3]. Skill: `revival-changes.md:83`.
- 4, 6, 7: none found. Searched [known to differ], [IntExpr].
- 9: F-146 ("a parameter that a parameter type writes inside an operation (R-767)"). Searched [R-767], [unifyStaticArg].

Checks: sound as checked; the scout notes `unifyStaticArg` at `IntNat.java:127`, ending near `:146`, where the entry cites `:126-147`; R-767 NEGATIVE-VERIFIED agrees. The entry names no report; the history names Appendix I's entry as its source.

Shape: one subject (the specification: sizes), with walk's gap.
Title: arithmetic in a size and identity by written form; the body serves it.
~~~

