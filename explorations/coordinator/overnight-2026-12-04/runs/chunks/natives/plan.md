<!-- The plan of the re-sort's chunk "natives" (30 entries of FACTS) for the run of the night of 2026-12-04, from the sorting map of 2026-12-02: its receivers outside the chunk by hand, by the night's rule for chunks run side by side, then the map's lines for each entry by map-lines.py; the clarity workflow's re-sort mode reads it (tools/record-clarity/resort.md). -->

# The plan of the chunk "natives"

The chunk is the sorting map's "Native bindings and their helpers on both paths" (`explorations/coordinator/sorting-map-2026-12-02/MAP.md`, section 6), 30 entries, ninth in the map's order of application. Tonight the chunks run side by side, not one after another (`explorations/coordinator/overnight-2026-12-04/briefs/P01-chunk-plans.md`, "The problem"): each part that crosses chunks is written once, by the chunk that holds its receiver. No earlier chunk's run has written a part into this chunk or into its receivers: the pilot's chunk, `inference`, gives none to them and takes none from them.

Since the map's base, `274357bd3`, these 30 entries and their five receivers changed only in their row citations, written `R-N` now (a word diff of each line). Two citations of the receivers follow splits of the ledger: F-123's row 363 is now R-363 and R-1206 (`asDebugString` and `asExprString`), and F-92's row 511 is now R-1211 (a tuple parameter). The map's claims hold as it gives them.

## Receivers: entries outside the chunk that take a claim from it

Tonight's rule overrides `resort.md`, "Entries outside the chunk", for these: the writer does not write the receiver, and the assessor does not add it to the entries to rewrite. Each receiver's own chunk adds the claims to it from the giver's text at the base. The writer keeps the claims that leave in the giving entry of this chunk, placed by the rules as any other claim, and says in `proposals.md` that each stays until its receiver's chunk lands; the applier cuts them from the giver then, and repoints then each pointer that cites the giver for them. A claim that the map copies to the receiver stays in the giver in any case.

- F-11, the owner of "the compiled runtime: boxing and the cost of loops" (chunk runtime), takes F-301's claims 6 and 7: escape analysis then removes every temporary box, a helper's result passed into another helper among them, and one box stays per assignment to a mutable variable per iteration, 16 bytes for a `ZZ32`, 24 for an `RR64`; the library's form and the prelude's allocate the same. It copies claim 8: observed once, while the prelude declared the number types as traits and not since they are value objects, on one small program, `perf-probes/helper-calls/HelperCalls.fss`, by `javap`, C2's inlining log and the bytes that JFR counted, with no timing, at a load of 20 to 25; no test checks it. Against the map's order. F-11 already points to F-301 for this claim.
- F-123, the owner of "both paths: a value's printed form and type name" (chunk numerals), takes F-328's claims 3 and 4: `Object.asString` is `self.ilkName`; walk's ilk names each type by its own name, also inside static arguments, tuples and arrows (`interpreter/glue/prim/ObjectPrims.java:48-52`). F-328's claim 5, the five number types as objects of those names (F-379) and a string object that keeps its own name (F-344), stays in F-328 by the map.
- F-351, the owner of "the compiled runtime: transactions and atomic expressions" (chunk runtime), takes F-333's claim 4: the compiled transaction keys an element of `FortressArrayStore`, an `Object[]`, by array and index (`TXReadSlot`, `TXWriteSlot`). Against the map's order.
- F-92, the owner of "the library: order on tuples and comparison values" (chunk arrays), takes F-421's claim 1: the one library's `CMP` agrees with `<`, and `LEXICO` at `Unordered` follows the specification's table, a total comparison gives itself and `EqualTo` gives `Unordered` (`Specification/advanced-lib/comparison.tex`, "Top-level Total Comparison Values"). It copies claims 7 to 9: the sources (`Library/FortressLibrary.fss`; the specification's sections above), the tests (`tests/LexicoUnorderedWalk.fss` is this claim's own) and the detail (`compile-ladder/rung-library-numbers-comparisons/REPORT.md`, "What changed and why, row by row").
- F-21, the owner of "both paths: the bare Nothing" (chunk comprises), takes F-421's claim 4: `Maybe` has the getter `isNothing`, as the specification gives. It copies claims 7 and 8: the sources and the tests (`tests/MaybeIsNothingWalk.fss` is this claim's own). The claim has no subject of its own (MAP.md, section 8, "Raised by the refresh").

The claim numbers are the map's (`map.json`, `cross_chunk_parts`); the claims blocks below give each claim's words, and the entry's own text is the source.

## Givers: entries outside the chunk that send a claim to it

None: no part of `map.json`'s `cross_chunk_parts` has `natives` as its `to_chunk`, and no entry outside the chunk is merged into one of it.

## The entries

F-24, F-301, F-395, F-32, F-293, F-298, F-299, F-303, F-306, F-307, F-308, F-309, F-310, F-311, F-312, F-314, F-321, F-322, F-323, F-327, F-328, F-330, F-332, F-333, F-336, F-337, F-106, F-421, F-180, F-183.

## The sorting map's lines for these entries

Data from the sorting map, ../../sorting-map-2026-12-02/map.json (MAP.md beside it, sections 3 to 5), and the claims files beside it. For each entry: the map's line, which gives its disposition; the subjects of its claims, each with the entry that owns it; where each part goes; its claims as the claims file numbers them. Each other entry is marked as in this chunk or not.

### F-24
- The map's line: F-24 · stays as it is: "both paths: exceptions that native helpers raise" (owner F-336) · refreshed (was split).
- Shape: several subjects. Disposition: stays.
- Subjects of its claims: B-raise "both paths: exceptions that native helpers raise", owner F-336 (claims 1, 2, 3, 4, 5, 6).
- Group of overlap O14, "Native exceptions and helper raises": a native's raise that a catch sees, LibraryNames, division by zero; with F-180 (in this chunk), F-299 (in this chunk), F-306 (in this chunk), F-308 (in this chunk), F-312 (in this chunk), F-332 (in this chunk), F-336 (in this chunk), F-353 (not in this chunk, chunk runtime), F-388 (not in this chunk, chunk integers), F-396 (not in this chunk, chunk runtime).
- Group of overlap O73, "Integer rules": shifts, overflow, powers, conversions and the specification's integer chapter (R-887); with F-124 (not in this chunk, chunk integers), F-125 (not in this chunk, chunk integers), F-126 (not in this chunk, chunk integers), F-132 (not in this chunk, chunk integers), F-172 (not in this chunk, chunk integers), F-261 (not in this chunk, chunk integers), F-263 (not in this chunk, chunk integers), F-299 (in this chunk), F-305 (not in this chunk, chunk integers), F-313 (not in this chunk, chunk integers), F-314 (in this chunk), F-316 (not in this chunk, chunk integers), F-327 (in this chunk), F-331 (not in this chunk, chunk integers).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role evidence, fate stays
  - claim 3: fate stays
  - claim 4: role requirement, fate stays
  - claim 5: fate stays
  - claim 6: role evidence, fate stays
- Its claims, from claims-exec.md, word for word:

~~~
### F-24, "Under `walk`, a native can raise a Fortress exception that a Fortress `catch` sees."

1. Claims
   - C1. Under walk a native raises a catchable Fortress exception by throwing a `FortressError` that holds the exception object. Subject: walk: native exceptions. Kind: property.
   - C2. `ZZ32.overflow()` does so for `IntegerOverflow` (F-132; R-347 fixed). Kind: history.
   - C3. A helper of `nativeHelpers/` raises the library's exception by its simple name, which walk reads back through `LibraryNames` (F-336). Subject: walk: native exceptions. Kind: property.
   - C4. So `DIV`, `REM`, `MOD` by zero on five integer types raise `DivisionByZero` (F-299, F-306, F-308, F-312). Subject: the library: division by zero. Kind: property.
   - C5. Any other Java exception of a native becomes a `ProgramError`, which no `catch` takes. Subject: walk: native exceptions. Kind: property.
   - C6. Gated by `IntSemanticsRungI.fss`, `NativeHelperRaiseWalk.fss` and ten `<type>...ByZeroWalk.fss`. Kind: tests.
2. Overlaps: C1: skill interpreter.md:143 (scout); none in FACTS (searched "FortressError"). C3: F-299 [helper's `fortress.<Api>$<Name>` as `<Name>`], F-336 [compiled raise by name]. C4: F-306, F-312 [`DIV`, `REM`, `MOD` throw `DivisionByZero`], F-308, F-90, F-263, F-172 ["DivisionByZero"]. C5: F-20, F-154 [`ProgramError` no catch takes].
3. Checks: sound (scout: all 12 tests found; R-347 FIXED). Followups: F-24 is kept only because F-306 and F-312 cite it.
4. Shape: several subjects (walk: native exceptions; the library: division by zero). Title: a native raises a catchable exception; the body serves it.
~~~

### F-301
- The map's line: F-301 · split: keeps "the code generator: builtinPrimitive bodies and native wrappers" (owner F-298) · parts: "the compiled runtime: boxing and the cost of loops" (6 with 7) to F-11, copying 8 · cut: history 4 · check: cites a thing that is gone · check: see its claims file · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: G-native "the code generator: builtinPrimitive bodies and native wrappers", owner F-298 (claims 1, 2, 3, 4, 5, 8); R-box "the compiled runtime: boxing and the cost of loops", owner F-11 (claims 6, 7).
- A part goes to another entry: claim 6, subject "the compiled runtime: boxing and the cost of loops", owner F-11, to F-11 (not in this chunk, chunk runtime).
- Claims to move out of the entry, by kind: history 4.
- Today's checks: cites a thing that is gone or moved; settled at the base: the wrapper is cited at `FortressMethodAdapter.generateNewBody`..
- Group of overlap O1, "Boxing and the cost of compiled loops": the boxing of every number, its 6-7x cost, and what C2 inlines; with F-11 (not in this chunk, chunk runtime), F-12 (not in this chunk, chunk runtime), F-18 (not in this chunk, chunk sizes), F-40 (not in this chunk, chunk sizes), F-302 (not in this chunk, chunk runtime), F-358 (not in this chunk, chunk runtime), F-388 (not in this chunk, chunk integers).
- Group of overlap O18, "Native wrappers": the generated wrapper over the box classes and ForeignJava; with F-106 (in this chunk), F-298 (in this chunk), F-309 (in this chunk).
- Group of overlap O85, "The number types as value objects": the payload classes, the merger of the five types; with F-75 (not in this chunk, chunk overloading), F-131 (not in this chunk, chunk integers), F-136 (not in this chunk, chunk sizes), F-302 (not in this chunk, chunk runtime), F-353 (not in this chunk, chunk runtime), F-359 (not in this chunk, chunk integers), F-361 (not in this chunk, chunk integers), F-375 (not in this chunk, chunk overloading), F-379 (not in this chunk, chunk integers), F-382 (not in this chunk, chunk sizes), F-388 (not in this chunk, chunk integers), F-395 (in this chunk), F-396 (not in this chunk, chunk runtime).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role condition, serves 1, fate stays
  - claim 3: role mechanism, serves 1, fate stays
  - claim 4: role history, fate cut
  - claim 5: role claim, fate stays
  - claim 6: role claim, fate move F-11
  - claim 7: role condition, serves 6, fate move F-11
  - claim 8: role evidence, serves 5, 6, fate stays, copies F-11
- Its claims, from evidence/claims-exec.md, word for word:

~~~
## F-301, "On the compiled path a native helper is called through a generated wrapper over the box ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-exec.md): F-301 · split: keeps "the code generator: builtinPrimitive bodies and native wrappers" (owner F-298) · parts: "the compiled runtime: boxing and the cost of loops" (3, 6, 7) to F-11 · out: history 4; detail 8 · check: cites a thing that is gone.
- Now: F-301 · split: keeps "the code generator: builtinPrimitive bodies and native wrappers" (owner F-298) · parts: "the compiled runtime: boxing and the cost of loops" (6 with 7) to F-11, copying 8 · cut: history 4 · check: cites a thing that is gone · check: see its claims file · refreshed.
- Claims:
  - c1 · property · claim · the code generator: builtinPrimitive bodies and native wrappers · On the compiled path a native helper is called through a generated wrapper that unboxes with `getValue`, calls, and boxes with `make`. → stays
  - c2 · property · condition of c1 · the code generator: builtinPrimitive bodies and native wrappers · A `builtinPrimitive` binding and an `import java` alias call compile to the same bytes, an `invokestatic` of `native.pkg.Class.method` in `nativewrapper_cache/`. → stays
  - c3 · property · mechanism of c1 · the code generator: builtinPrimitive bodies and native wrappers · `make` now calls the value object's `make` through a method handle (F-388). → stays
  - c4 · history · history · the code generator: builtinPrimitive bodies and native wrappers · When the prelude's numbers were traits, `+` reached the wrapper through dispatcher, interface call, springboard and trait body. → cut
  - c5 · property · claim · the code generator: builtinPrimitive bodies and native wrappers · Once hot, C2 inlines all these frames, and the call costs nothing of its own. → stays
  - c6 · property · claim · the compiled runtime: boxing and the cost of loops · Escape analysis removes every temporary box; one box stays per assignment to a mutable variable per iteration, 16 bytes for `ZZ32`, 24 for `RR64`. → moves to F-11
  - c7 · property · condition of c6 · the compiled runtime: boxing and the cost of loops · The library's form and the prelude's allocate the same. → moves to F-11
  - c8 · detail · evidence of c5, c6 · the code generator: builtinPrimitive bodies and native wrappers · Observed once, while numbers were traits, not since, on one small program at load 20 to 25; no test. → stays; copied to F-11
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-exec.md`, F-301; a claim new at the base names its overlaps in its sentence.
- Checks: cites a thing that is gone or moved; settled at the base: the wrapper is cited at `FortressMethodAdapter.generateNewBody`.
- Shape: several subjects. Title: the wrapper call and its inlining (c1, c5); the body serves it, with the allocation of boxes (c6, c7) F-11's.
~~~

### F-395
- The map's line: F-395 · stays as it is: "walk: loading native helpers and its own operations" (owner F-299) · refreshed (was rewritten).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: W-natives "walk: loading native helpers and its own operations", owner F-299 (claims 1, 2, 3, 4, 5, 6).
- Group of overlap O85, "The number types as value objects": the payload classes, the merger of the five types; with F-75 (not in this chunk, chunk overloading), F-131 (not in this chunk, chunk integers), F-136 (not in this chunk, chunk sizes), F-301 (in this chunk), F-302 (not in this chunk, chunk runtime), F-353 (not in this chunk, chunk runtime), F-359 (not in this chunk, chunk integers), F-361 (not in this chunk, chunk integers), F-375 (not in this chunk, chunk overloading), F-379 (not in this chunk, chunk integers), F-382 (not in this chunk, chunk sizes), F-388 (not in this chunk, chunk integers), F-396 (not in this chunk, chunk runtime).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role mechanism, fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: role evidence, fate stays
- Its claims, from claims-exec.md, word for word:

~~~
### F-395, "Walk registers a native singleton's constructor with its values' class as it binds the singleton ..."

1. Claims
   - C1. Walk registers a native singleton's constructor with its values' class as it binds the singleton, so no library line names a native object as a value for walk. Subject: walk: native singletons. Kind: property.
   - C2. `BuildNativeEnvironment` and `BuildEnvironments` apply the constructors of eleven named objects in the first pass, before any top-level variable is initialised. Subject: walk: native singletons. Kind: detail.
   - C3. So a value made before the object's name is read has its type. Subject: walk: native singletons. Kind: property.
   - C4. `FlatString.fss` holds no `ignore(FlatString)`, so R-1082's refusal has no site there. Subject: the library: number types named as values. Kind: property.
   - C5. `ReflectCollection()` and `ReflectMethod()` still register theirs only when called, which `Reflect.fss` does. Subject: walk: native singletons. Kind: property.
   - C6. Test: `NativeStringsReadyAtLoadWalk.fss`. Kind: tests.
2. Overlaps: C1-C3, C5: none found (searched "BuildNativeEnvironment", "native singleton", "ReflectCollection", "NativeStringsReady"). C4: F-388 [R-1082].
3. Checks: sound (scout: lines agree; test found; R-1082 agrees).
4. Shape: one subject. Title matches; the body serves it.
~~~

### F-32
- The map's line: F-32 · rewritten in place: "the library: native bindings and their counts" (owner) · cut: history 3, 4 · check: cites a thing that is gone · refreshed.
- Shape: mostly history or plan. Disposition: rewritten.
- Subjects of its claims: L-natcount "the library: native bindings and their counts", owner F-32 (claims 1, 2, 3, 4, 5, 6, 7).
- Claims to move out of the entry, by kind: history 3, 4.
- Today's checks: cites a thing that is gone or moved.
- Group of overlap O22, "Native bindings and their counts": the 401 live bindings, the 373 that name a helper, each family's count, and that each keeps the glue's values; with F-298 (in this chunk), F-299 (in this chunk), F-303 (in this chunk), F-306 (in this chunk), F-307 (in this chunk), F-308 (in this chunk), F-310 (in this chunk), F-311 (in this chunk), F-312 (in this chunk), F-313 (not in this chunk, chunk integers), F-314 (in this chunk), F-323 (in this chunk), F-327 (in this chunk), F-328 (in this chunk), F-330 (in this chunk), F-332 (in this chunk), F-333 (in this chunk), F-335 (not in this chunk, chunk runtime).
- Group of overlap O77, "Wrapping operators in the prelude": R-348; with F-130 (not in this chunk, chunk integers), F-306 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role history, fate cut
  - claim 4: role history, fate cut
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: role condition, fate stays
- Its claims, from claims-checker-1.md, word for word:

~~~
## F-32 "The compiled path cannot reuse walk's glue classes"

Claims:
1. The compiled path cannot call walk's glue classes; 28 of the one library's 401 live native bindings still name one. *the compiled runtime: native bindings* | property
2. A native binding's string names either a glue class over walk's values or a static helper of `nativeHelpers/` that both paths call. *the library: native bindings* | property
3. At `a1f8c4b8b` the 449 bindings split 154 / 59 / 158 / 78 by how much work each needed to reach a helper, 23 of the 59 under a prelude name for another helper (R-348). *the library: native bindings* | history (with detail)
4. 29 of the 449 were `IntLiteral`'s and left with it. *the library: native bindings* | history
5. `println` writes through `stdOut`, whose natives name `fileOps` helpers. *the library: native bindings* | pointer (F-330)
6. `nanoTime` and `System`'s `args` name helpers. *the library: native bindings* | pointer (F-314, F-337)
7. Of the 42 with no compiled analogue: `NativeArray`'s 7, `Thread`'s 4, `abort`, `printTaskTrace` name helpers, `getProgramArgsPrim` is deleted, `Reflect`'s 28 name glue classes. *the library: native bindings* | detail (pointers F-333, F-335, P-170)

Overlap:
- 1: F-299 ("401 live", the 373 that name a helper and so the 28 that do not); F-298 (a string outside `nativeHelpers/` is refused by a compile). Searched "glue class", "401 live", "builtinPrimitive".
- 2: F-298, F-299 (the same two kinds of string, and their loading on each path); also F-303, F-306 to F-314, F-333 name glue classes per type.
- 3 (R-348): F-306, F-130 (wrapping operators). Searched "R-348".

Checks: R-348 NEGATIVE-VERIFIED, agrees with claim 3 (S1). Detail headings "On the new base" and "The count" of `CLIMB-BATCH-23.md` not found: cites a thing that is gone (SC, F-32; S1). Other claims: not checked.

Shape: several subjects (the compiled runtime: native bindings; the library: native bindings); mostly history (the 449 at `a1f8c4b8b`). Title: the compiled path cannot reuse glue classes, 28 of 401 still name one; the body mostly tells the older count of 449 and the fate of single bindings, which does not serve the title; claims 1 and 2 restate F-298 and F-299.
~~~

### F-293
- The map's line: F-293 · stays as it is: "the repository: CompilerSystem and the compiler's prelude" (owner) · refreshed (was split).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: P-compsys "the repository: CompilerSystem and the compiler's prelude", owner F-293 (claims 1, 2, 3, 4, 5).
- Group of overlap O21, "Library selection and the one library compiled": FORTRESS_LIBRARY=one, the fourteen compiled to jars, the departures by row (1098, 1101, 1103, 1137); with F-9 (not in this chunk, chunk runtime), F-34 (not in this chunk, chunk runtime), F-288 (not in this chunk, chunk export), F-296 (not in this chunk, chunk overloading), F-336 (in this chunk), F-352 (not in this chunk, chunk runtime), F-353 (not in this chunk, chunk runtime), F-381 (not in this chunk, chunk runtime), F-388 (not in this chunk, chunk integers), F-390 (not in this chunk, chunk runtime), F-396 (not in this chunk, chunk runtime), F-404 (not in this chunk, chunk harness), F-410 (not in this chunk, chunk runtime).
- Group of overlap O57, "CompilerSystem": the fourth file of the compiler's library; with F-292 (not in this chunk, chunk overloading), F-321 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role condition, fate stays
  - claim 3: role condition, fate stays
  - claim 4: fate stays
  - claim 5: fate stays
- Its claims, from claims-checker-4.md, word for word:

~~~
## F-293 "`CompilerSystem` is a fourth file of the compiler's library, outside its prelude"

1. `CompilerSystem` is a fourth file of the compiler's library, outside its prelude: the compiled path's own `System` api (`args`, `getProperty`). — *the repository: CompilerSystem*; kind: **property**; overlap: compiler.md:32, F-321 ("`CompilerSystem` still imports `systemOps`' `getArgs` and `getProperty`"); checks: files found (scout).
2. No program imports it by default; the default imports are the prelude's three files and `AnyType`, or the one library's under its selection (F-381). — *the checker: default imports*; kind: **property**; overlap: F-381 (the selection), F-9; checks: sound (scout).
3. 27 programs of `compiler_tests/` and one of `other_compiler_tests/` import it. — *the repository: CompilerSystem*; kind: **detail**; checks: agrees (scout).
4. P-37 names only the prelude's three files. — kind: **pointer**.
5. Read in the tree; detail in the zero audit's "A.2 Scope". — kind: **pointer**.

- Shape: one subject (the repository: CompilerSystem).
- Title: claim 1; the body serves it. F-292 gives 23 for claim 3's count.
~~~

### F-298
- The map's line: F-298 · rewritten in place: "the code generator: builtinPrimitive bodies and native wrappers" (owner) · defects: R-849, R-865, R-884 (6); R-882, R-883 (7) · check: a ledger row's status disagrees · refreshed (was split).
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: G-native "the code generator: builtinPrimitive bodies and native wrappers", owner F-298 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11).
- Defect: claim 6, ledger rows 849, 865, 884.
- Defect: claim 7, ledger rows 882, 883.
- Today's checks: a ledger row's status disagrees.
- Group of overlap O18, "Native wrappers": the generated wrapper over the box classes and ForeignJava; with F-106 (in this chunk), F-301 (in this chunk), F-309 (in this chunk).
- Group of overlap O22, "Native bindings and their counts": the 401 live bindings, the 373 that name a helper, each family's count, and that each keeps the glue's values; with F-32 (in this chunk), F-299 (in this chunk), F-303 (in this chunk), F-306 (in this chunk), F-307 (in this chunk), F-308 (in this chunk), F-310 (in this chunk), F-311 (in this chunk), F-312 (in this chunk), F-313 (not in this chunk, chunk integers), F-314 (in this chunk), F-323 (in this chunk), F-327 (in this chunk), F-328 (in this chunk), F-330 (in this chunk), F-332 (in this chunk), F-333 (in this chunk), F-335 (not in this chunk, chunk runtime).
- Group of overlap O58, "The native helpers' typing": Java types read as the one library's; with F-308 (in this chunk), F-322 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: role mechanism, fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: fate stays
  - claim 8: fate stays
  - claim 9: fate stays
  - claim 10: role evidence, fate stays
  - claim 11: fate stays
- Its claims, from claims-checker-4.md, word for word:

~~~
## F-298 "A `builtinPrimitive` body whose string names a static helper of `nativeHelpers/` compiles on the compiled path as a call of that helper"

1. A `builtinPrimitive` body naming a static helper of `nativeHelpers/` compiles as a call of that helper. — *the code generator: builtinPrimitive rewrite*; kind: **property**; overlap: compiler.md:107 (same), F-32 (glue classes); checks: sound (scout).
2. It builds P-58. — kind: **pointer**.
3. At the parse, in every run but walk's, the count and distance stages among them, the rewrite makes such a body a call through a synthetic `import java`, `self` first, checked against the helper's Java signature. — *the code generator: builtinPrimitive rewrite*; kind: **property**; overlap: compiler.md:107; checks: `BuiltinPrimitiveRewriter.java` found (scout).
4. In walk's world the checker reads the Java types as the one library's, `int` as `ZZ32`, as a written `import java` (F-180; R-845). — *the checker: native helper typing*; kind: **property**; overlap: F-322 ("reads a helper's Java types as the one library's (F-298)"), F-180 (R-845); checks: R-845 NEGATIVE-VERIFIED; `NamingCzarJUTest.testForeignOneLibrary` not searched (scout).
5. A string under the package that names no public static method is a static error. — *the code generator: builtinPrimitive rewrite*; kind: **property**; overlap: compiler.md:108-111; checks: sound (scout).
6. Every other body stays a `builtinPrimitive` call, typed at its return type, and a compile refuses it: outside the package, varargs (R-849), local functions and object expressions (R-865), components importing a grammar (R-884). — *the code generator: builtinPrimitive rewrite*; kind: **defect** (R-849, R-865, R-884); overlap: compiler.md:108-123 (same rows); checks: stale: R-849 is CONTESTED, given without a status word (status disagrees); 865, 884 NEGATIVE-VERIFIED (scout).
7. One static flag that the JVM's newest repository sets switches the rewrite, so `parse` and `api` rewrite only after a compile in the same JVM (R-882), and a component is parsed four times (R-883). — *the code generator: builtinPrimitive rewrite*; kind: **defect** (R-882, R-883); overlap: compiler.md:112 (R-882); checks: rows NEGATIVE-VERIFIED (scout).
8. F-308 gives the transfers and their limits (R-885, R-886); F-301 the bytes. — kind: **pointer**.
9. The skill's `compiler.md`, "Natives", gives the messages. — kind: **pointer**.
10. Tests: `NativeHelperBindingCompiled` and four refusal tests; `NamingCzarJUTest.testForeignOneLibrary`. — kind: **tests**; checks: found except the JUnit test, not searched (scout).
11. Detail in `rung-natives-compiled` report. — kind: **pointer**.

- Shape: several subjects (the code generator: builtinPrimitive rewrite; the checker: native helper typing), much of it in the skill.
- Title: claim 1; the body serves it, with its defects.
~~~

### F-299
- The map's line: F-299 · split: keeps "walk: loading native helpers and its own operations" (owner) · parts: "the library: native bindings and their counts" (2 with 10) to F-32, copying 12 · cut: detail 9 · defects: R-551, R-846, R-864 (8) · check: false today · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: W-natives "walk: loading native helpers and its own operations", owner F-299 (claims 1, 3, 4, 5, 6, 7, 8, 11, 12); L-natcount "the library: native bindings and their counts", owner F-32 (claims 2, 9, 10).
- A part goes to another entry: claim 2, subject "the library: native bindings and their counts", owner F-32, to F-32 (in this chunk).
- Claims to move out of the entry, by kind: detail 9.
- Defect: claim 8, ledger rows 551, 846, 864.
- Today's checks: false today.
- Group of overlap O14, "Native exceptions and helper raises": a native's raise that a catch sees, LibraryNames, division by zero; with F-24 (in this chunk), F-180 (in this chunk), F-306 (in this chunk), F-308 (in this chunk), F-312 (in this chunk), F-332 (in this chunk), F-336 (in this chunk), F-353 (not in this chunk, chunk runtime), F-388 (not in this chunk, chunk integers), F-396 (not in this chunk, chunk runtime).
- Group of overlap O22, "Native bindings and their counts": the 401 live bindings, the 373 that name a helper, each family's count, and that each keeps the glue's values; with F-32 (in this chunk), F-298 (in this chunk), F-303 (in this chunk), F-306 (in this chunk), F-307 (in this chunk), F-308 (in this chunk), F-310 (in this chunk), F-311 (in this chunk), F-312 (in this chunk), F-313 (not in this chunk, chunk integers), F-314 (in this chunk), F-323 (in this chunk), F-327 (in this chunk), F-328 (in this chunk), F-330 (in this chunk), F-332 (in this chunk), F-333 (in this chunk), F-335 (not in this chunk, chunk runtime).
- Group of overlap O23, "Walk's native loader and own operations": the carriers, OWN_OPERATIONS and the private native objects; with F-303 (in this chunk), F-310 (in this chunk), F-322 (in this chunk), F-328 (in this chunk), F-330 (in this chunk), F-332 (in this chunk), F-333 (in this chunk), F-335 (not in this chunk, chunk runtime).
- Group of overlap O73, "Integer rules": shifts, overflow, powers, conversions and the specification's integer chapter (R-887); with F-24 (in this chunk), F-124 (not in this chunk, chunk integers), F-125 (not in this chunk, chunk integers), F-126 (not in this chunk, chunk integers), F-132 (not in this chunk, chunk integers), F-172 (not in this chunk, chunk integers), F-261 (not in this chunk, chunk integers), F-263 (not in this chunk, chunk integers), F-305 (not in this chunk, chunk integers), F-313 (not in this chunk, chunk integers), F-314 (in this chunk), F-316 (not in this chunk, chunk integers), F-327 (in this chunk), F-331 (not in this chunk, chunk integers).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role claim, fate move F-32
  - claim 3: role requirement, serves 1, fate stays
  - claim 4: role mechanism, serves 1, fate stays
  - claim 5: role condition, serves 1, fate stays
  - claim 6: role condition, serves 1, fate stays
  - claim 7: role condition, serves 1, fate stays
  - claim 8: role condition, serves 1, fate stays
  - claim 9: role evidence, serves 2, fate cut
  - claim 10: role condition, serves 2, fate move F-32
  - claim 11: role evidence, serves 1, fate stays
  - claim 12: role evidence, serves 1, 2, fate stays, copies F-32
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-299, "Walk loads a `builtinPrimitive` string that names a static helper of `nativeHelpers/` ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-4.md): F-299 · split: keeps "walk: loading native helpers and its own operations" (owner) · parts: "the library: native bindings and their counts" (2) to F-32 · out: detail 9 · check: false today.
- Now: F-299 · split: keeps "walk: loading native helpers and its own operations" (owner) · parts: "the library: native bindings and their counts" (2 with 10) to F-32, copying 12 · cut: detail 9 · defects: R-551, R-846, R-864 (8) · check: false today · refreshed.
- Claims:
  - c1 · property · claim · walk: loading native helpers and its own operations · Walk loads a `builtinPrimitive` string that names a helper beside its glue classes. → stays
  - c2 · property · claim · the library: native bindings and their counts · 373 of the one library's 401 live bindings name a helper. → moves to F-32
  - c3 · pointer · requirement of c1 · walk: loading native helpers and its own operations · It builds P-58; F-298 gives the compiled half. → stays
  - c4 · property · mechanism of c1 · walk: loading native helpers and its own operations · The loader calls the overload whose Java types carry the declared types, `self` first, and raises a helper's `fortress.<Api>$<Name>` as the library's `<Name>`. → stays
  - c5 · property · condition of c1 · walk: loading native helpers and its own operations · It refuses at load a string naming no helper or fitting none, and a declared type no Java type carries. → stays
  - c6 · property · condition of c1 · walk: loading native helpers and its own operations · For 15 names it runs walk's own operations instead: `OWN_OPERATIONS`'s eight, and `arrayOps`' seven by one rule. → stays
  - c7 · property · condition of c1 · walk: loading native helpers and its own operations · The library's own `FlatString`, identified by its component, carries `self` in a Java `String`; a program's own `FlatString` or `JavaString` carries none. → stays
  - c8 · pointer · condition of c1 · walk: loading native helpers and its own operations · The skill's `interpreter.md`, "Natives", gives the carriers, messages, the refusal of a `String` parameter and the loader's departures (R-864, R-551, R-846). → stays; description to R-551, R-846, R-864
  - c9 · detail · evidence of c2 · the library: native bindings and their counts · The 373 by type, each with its entry (F-303 to F-337). → cut
  - c10 · pointer · condition of c2 · the library: native bindings and their counts · The other 28 name glue classes, `Reflect`'s (F-32). → moves to F-32
  - c11 · tests · evidence of c1 · walk: loading native helpers and its own operations · Fourteen tests named, and "the entries of the other families name their own tests". → stays
  - c12 · pointer · evidence of c1, c2 · walk: loading native helpers and its own operations · Detail in five reports. → stays; copied to F-32
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-4.md`, F-299; a claim new at the base names its overlaps in its sentence.
- Checks: false today
- Shape: several subjects. Title: walk loads a binding that names a helper (c1), and 373 of the 401 live bindings name one (c2), F-32's count.
- Note: c9, the 373 by type with an entry for each family, is cut: each family's entry gives its own count, and the count's report holds the table.
~~~

### F-303
- The map's line: F-303 · rewritten in place: "the library: native bindings of the number types" (owner F-323) · cut: detail 5 · refreshed (was split).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: L-natnum "the library: native bindings of the number types", owner F-323 (claims 1, 2, 3, 4, 5, 6, 7, 8).
- Claims to move out of the entry, by kind: detail 5.
- Group of overlap O22, "Native bindings and their counts": the 401 live bindings, the 373 that name a helper, each family's count, and that each keeps the glue's values; with F-32 (in this chunk), F-298 (in this chunk), F-299 (in this chunk), F-306 (in this chunk), F-307 (in this chunk), F-308 (in this chunk), F-310 (in this chunk), F-311 (in this chunk), F-312 (in this chunk), F-313 (not in this chunk, chunk integers), F-314 (in this chunk), F-323 (in this chunk), F-327 (in this chunk), F-328 (in this chunk), F-330 (in this chunk), F-332 (in this chunk), F-333 (in this chunk), F-335 (not in this chunk, chunk runtime).
- Group of overlap O23, "Walk's native loader and own operations": the carriers, OWN_OPERATIONS and the private native objects; with F-299 (in this chunk), F-310 (in this chunk), F-322 (in this chunk), F-328 (in this chunk), F-330 (in this chunk), F-332 (in this chunk), F-333 (in this chunk), F-335 (not in this chunk, chunk runtime).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role mechanism, serves 3, fate stays
  - claim 2: role condition, serves 1, fate stays
  - claim 3: role claim, fate stays
  - claim 4: role claim, fate stays
  - claim 5: role evidence, serves 3, fate cut
  - claim 6: role condition, serves 3, fate stays
  - claim 7: role evidence, serves 1, 3, 4, fate stays
  - claim 8: role evidence, serves 3, fate stays
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-303, "Walk carries `RR64` in a Java `double`, so a helper binding with a parameter or result ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-4.md): F-303 · split: keeps "the library: native bindings of the number types" (owner F-323) · parts: "walk: loading native helpers and its own operations" (1) to F-299 · out: detail 5.
- Now: F-303 · rewritten in place: "the library: native bindings of the number types" (owner F-323) · cut: detail 5 · refreshed (was split).
- Claims:
  - c1 · property · mechanism of c3 · the library: native bindings of the number types · Walk carries `RR64` in a Java `double`, so a helper binding with an `RR64` parameter or result loads. → stays
  - c2 · property · condition of c1 · the library: native bindings of the number types · A type named `Float` is undefined. → stays
  - c3 · property · claim · the library: native bindings of the number types · The object `RR64`'s 61 bindings and the top-level `fromRawBits` name `simpleDoubleArith`'s helpers. → stays
  - c4 · property · claim · the library: native bindings of the number types · Every value they give under walk is the glue classes'. → stays
  - c5 · detail · evidence of c3 · the library: native bindings of the number types · The 61, named. → cut
  - c6 · pointer · condition of c3 · the library: native bindings of the number types · F-299 counts the bindings that name a helper. → stays
  - c7 · tests · evidence of c1, c3, c4 · the library: native bindings of the number types · Five tests. → stays
  - c8 · pointer · evidence of c3 · the library: native bindings of the number types · Detail in three reports. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-4.md`, F-303; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: walk carries `RR64` in a `double`, so `RR64`'s bindings load and name `simpleDoubleArith`'s helpers (c1, c3, c4); the body serves it.
- Note: c1 is why these bindings load, the carrier that the claim rests on, so it stays with c3 and no longer moves to F-299.
~~~

### F-306
- The map's line: F-306 · split: keeps "the library: native bindings of the number types" (owner F-323) · parts: "the library: integer division and division by zero" (3 with 6) to F-312, copying 8, 9 · defects: R-348 (5) · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: L-natnum "the library: native bindings of the number types", owner F-323 (claims 1, 2, 4, 5, 7, 8, 9); L-div "the library: integer division and division by zero", owner F-312 (claims 3, 6).
- A part goes to another entry: claim 3, subject "the library: integer division and division by zero", owner F-312, to F-312 (in this chunk).
- Defect: claim 5, ledger row 348.
- Group of overlap O14, "Native exceptions and helper raises": a native's raise that a catch sees, LibraryNames, division by zero; with F-24 (in this chunk), F-180 (in this chunk), F-299 (in this chunk), F-308 (in this chunk), F-312 (in this chunk), F-332 (in this chunk), F-336 (in this chunk), F-353 (not in this chunk, chunk runtime), F-388 (not in this chunk, chunk integers), F-396 (not in this chunk, chunk runtime).
- Group of overlap O22, "Native bindings and their counts": the 401 live bindings, the 373 that name a helper, each family's count, and that each keeps the glue's values; with F-32 (in this chunk), F-298 (in this chunk), F-299 (in this chunk), F-303 (in this chunk), F-307 (in this chunk), F-308 (in this chunk), F-310 (in this chunk), F-311 (in this chunk), F-312 (in this chunk), F-313 (not in this chunk, chunk integers), F-314 (in this chunk), F-323 (in this chunk), F-327 (in this chunk), F-328 (in this chunk), F-330 (in this chunk), F-332 (in this chunk), F-333 (in this chunk), F-335 (not in this chunk, chunk runtime).
- Group of overlap O77, "Wrapping operators in the prelude": R-348; with F-32 (in this chunk), F-130 (not in this chunk, chunk integers).
- Group of overlap O102, "Integer division pairs and comparison values": `DIVREM`, `DIVMOD`, `REM`, `MOD` and `DIV` at a zero divisor; `CMP` and `LEXICO`; `Maybe`; with F-421 (in this chunk), F-312 (in this chunk), F-92 (not in this chunk, chunk arrays), F-21 (not in this chunk, chunk comprises).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role claim, fate stays
  - claim 3: role claim, fate move F-312
  - claim 4: role condition, serves 1, fate stays
  - claim 5: role condition, serves 1, fate stays
  - claim 6: role mechanism, serves 3, fate move F-312
  - claim 7: role mechanism, serves 1, fate stays
  - claim 8: role evidence, serves 1, 2, 3, fate stays, copies F-312
  - claim 9: role evidence, serves 1, 3, fate stays, copies F-312
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-306, "Under walk, 26 native bindings of the object `ZZ64` and 22 of the object `ZZ` name ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-4.md): F-306 · split: keeps "the library: native bindings of the number types" (owner F-323) · parts: "the library: integer division and division by zero" (3) to F-312; "walk: loading native helpers and its own operations" (7) to F-299 · out: detail 4, 6 · defects: R-348 (5).
- Now: F-306 · split: keeps "the library: native bindings of the number types" (owner F-323) · parts: "the library: integer division and division by zero" (3 with 6) to F-312, copying 8, 9 · defects: R-348 (5) · refreshed.
- Claims:
  - c1 · property · claim · the library: native bindings of the number types · Under walk, 26 bindings of `ZZ64` and 22 of `ZZ` name helpers of `nativeHelpers/`. → stays
  - c2 · property · claim · the library: native bindings of the number types · They keep every value the glue classes gave. → stays
  - c3 · property · claim · the library: integer division and division by zero · Their `DIV` by zero throws `DivisionByZero`. → moves to F-312
  - c4 · detail · condition of c1 · the library: native bindings of the number types · The 48 name 29 helpers that the prelude binds for the same operations and 11 new ones (F-312, F-314). → stays
  - c5 · defect · condition of c1 · the library: native bindings of the number types · `ZZ64`'s four wrapping bindings name the prelude's wrapping helpers under its `BOX` spellings (R-348). → stays; description to R-348
  - c6 · detail · mechanism of c3 · the library: integer division and division by zero · `longOverflowingDiv` and `div` raise the library's `DivisionByZero` under walk (F-24). → moves to F-312
  - c7 · property · mechanism of c1 · the library: native bindings of the number types · A `ZZ` helper takes only a `ZZ` value, walk's `FBigNum`, since walk's loader unboxes by `getBigInteger`; walk's coercions convert other operands first. → stays
  - c8 · tests · evidence of c1, c2, c3 · the library: native bindings of the number types · Four tests. → stays; copied to F-312
  - c9 · pointer · evidence of c1, c3 · the library: native bindings of the number types · Detail in `rung-natives-integers` report. → stays; copied to F-312
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-4.md`, F-306; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: several subjects. Title: `ZZ64`'s and `ZZ`'s bindings name helpers and keep the glue's values (c1, c2), and their `DIV` by zero throws (c3), F-312's subject.
- Note: c7, how a `ZZ` helper gets its value, is the mechanism of c1 for `ZZ` and stays; c6 goes with c3, which it explains.
~~~

### F-307
- The map's line: F-307 · rewritten in place: "the library: native bindings of the number types" (owner F-323) · cut: property 6 · defects: R-857 (5) · check: cites a thing that is gone, settled at the base: `NamingCzar.java:372-383`. · refreshed (was split).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: L-natnum "the library: native bindings of the number types", owner F-323 (claims 1, 2, 3, 4, 5, 6, 7, 8).
- Claims to move out of the entry, by kind: property 6.
- Defect: claim 5, ledger row 857.
- Today's checks: cites a thing that is gone or moved; settled at the base: `NamingCzar.java:372-383`..
- Group of overlap O22, "Native bindings and their counts": the 401 live bindings, the 373 that name a helper, each family's count, and that each keeps the glue's values; with F-32 (in this chunk), F-298 (in this chunk), F-299 (in this chunk), F-303 (in this chunk), F-306 (in this chunk), F-308 (in this chunk), F-310 (in this chunk), F-311 (in this chunk), F-312 (in this chunk), F-313 (not in this chunk, chunk integers), F-314 (in this chunk), F-323 (in this chunk), F-327 (in this chunk), F-328 (in this chunk), F-330 (in this chunk), F-332 (in this chunk), F-333 (in this chunk), F-335 (not in this chunk, chunk runtime).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role mechanism, serves 1, fate stays
  - claim 3: role mechanism, serves 1, fate stays
  - claim 4: role condition, serves 1, fate stays
  - claim 5: role condition, serves 1, fate stays
  - claim 6: role claim, fate cut
  - claim 7: role evidence, serves 1, fate stays
  - claim 8: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-307, "The small rest's eight native bindings name their helpers of `nativeHelpers/`, and walk's ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-4.md): F-307 · split: keeps "the library: native bindings of the number types" (owner F-323) · parts: "the checker: the types of native helpers" (3) to F-321; "the library: native bindings of strings" (6) to a new entry · out: detail 2 · defects: R-857 (5) · check: cites a thing that is gone.
- Now: F-307 · rewritten in place: "the library: native bindings of the number types" (owner F-323) · cut: property 6 · defects: R-857 (5) · check: cites a thing that is gone, settled at the base: `NamingCzar.java:372-383`. · refreshed (was split).
- Claims:
  - c1 · property · claim · the library: native bindings of the number types · The small rest's eight bindings (`ZZ64`'s and `ZZ`'s `asString` and `asExprString`, `NN32`'s and `NN64`'s `signed`, `Char`'s `codePoint`, top-level `char`) name helpers, with walk's values unchanged. → stays
  - c2 · detail · mechanism of c1 · the library: native bindings of the number types · Their places in `FortressLibrary.fss` and `FortressBuiltin.fss`. → stays
  - c3 · property · mechanism of c1 · the library: native bindings of the number types · The four over `NN32`, `NN64` and `Char` name the special names the checker reads at those types (`NamingCzar.java:371-382`). → stays
  - c4 · property · condition of c1 · the library: native bindings of the number types · `signed` above the signed half wraps, as a low-bits name does (F-331). → stays
  - c5 · defect · condition of c1 · the library: native bindings of the number types · `char` keeps a code point outside 0 to 1114111, as the glue classes did (R-857). → stays; description to R-857
  - c6 · property · claim · the library: native bindings of the number types · The top-level `printlnWithThread` and `getProperty` are natives over `FlatString` beside overloads over `String` (F-299). → cut
  - c7 · tests · evidence of c1 · the library: native bindings of the number types · Two tests. → stays
  - c8 · pointer · evidence of c1 · the library: native bindings of the number types · Detail in `rung-natives-small` report. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-4.md`, F-307; a claim new at the base names its overlaps in its sentence.
- Checks: cites a thing that is gone or moved; settled at the base: `NamingCzar.java:372-383`.
- Shape: one subject. Title: the small rest's eight bindings name helpers with walk's values unchanged (c1); the body serves it.
- Note: c3 says why four of the strings name special names; it serves c1 and no longer moves to F-321. c6 repeats F-299's string family and is cut, so this entry gives nothing to "the library: native bindings of strings".
~~~

### F-308
- The map's line: F-308 · split: keeps "the code generator: builtinPrimitive bodies and native wrappers" (owner F-298) · parts: "the library: native bindings of the number types" (2 with 5, 7) to F-323, copying 9, 10; "the library: integer division and division by zero" (6) to F-312, copying 9 · defects: R-885, R-886 (3) · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: G-native "the code generator: builtinPrimitive bodies and native wrappers", owner F-298 (claims 1, 3, 4, 8, 9, 10); L-natnum "the library: native bindings of the number types", owner F-323 (claims 2, 5, 7); L-div "the library: integer division and division by zero", owner F-312 (claims 6).
- A part goes to another entry: claim 2, subject "the library: native bindings of the number types", owner F-323, to F-323 (in this chunk).
- A part goes to another entry: claim 6, subject "the library: integer division and division by zero", owner F-312, to F-312 (in this chunk).
- Defect: claim 3, ledger rows 885, 886.
- Group of overlap O14, "Native exceptions and helper raises": a native's raise that a catch sees, LibraryNames, division by zero; with F-24 (in this chunk), F-180 (in this chunk), F-299 (in this chunk), F-306 (in this chunk), F-312 (in this chunk), F-332 (in this chunk), F-336 (in this chunk), F-353 (not in this chunk, chunk runtime), F-388 (not in this chunk, chunk integers), F-396 (not in this chunk, chunk runtime).
- Group of overlap O22, "Native bindings and their counts": the 401 live bindings, the 373 that name a helper, each family's count, and that each keeps the glue's values; with F-32 (in this chunk), F-298 (in this chunk), F-299 (in this chunk), F-303 (in this chunk), F-306 (in this chunk), F-307 (in this chunk), F-310 (in this chunk), F-311 (in this chunk), F-312 (in this chunk), F-313 (not in this chunk, chunk integers), F-314 (in this chunk), F-323 (in this chunk), F-327 (in this chunk), F-328 (in this chunk), F-330 (in this chunk), F-332 (in this chunk), F-333 (in this chunk), F-335 (not in this chunk, chunk runtime).
- Group of overlap O58, "The native helpers' typing": Java types read as the one library's; with F-298 (in this chunk), F-322 (in this chunk).
- Group of overlap O61, "Unsigned transfer and printing": R-886, unsigned printing; with F-118 (not in this chunk, chunk numerals), F-313 (not in this chunk, chunk integers).
- Group of overlap O80, "Char's asExprString": one text on both paths; with F-329 (not in this chunk, chunk numerals), F-420 (not in this chunk, chunk numerals), F-323 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role claim, fate move F-323
  - claim 3: role condition, serves 1, fate stays
  - claim 4: role requirement, serves 1, fate stays
  - claim 5: role evidence, serves 2, fate move F-323
  - claim 6: role claim, fate move F-312
  - claim 7: role condition, serves 2, fate move F-323
  - claim 8: role mechanism, serves 1, fate stays
  - claim 9: role evidence, serves 1, 2, 6, fate stays, copies F-323, F-312
  - claim 10: role evidence, serves 1, 2, fate stays, copies F-323
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-308, "A `builtinPrimitive` binding over `NN32`, `NN64` or `Char` whose helper takes or answers ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-4.md): F-308 · split: keeps "the code generator: builtinPrimitive bodies and native wrappers" (owner F-298) · parts: "the checker: the types of native helpers" (4) to F-321; "the library: native bindings of the number types" (5, 7) to F-323; "the library: integer division and division by zero" (6) to F-312 · out: detail 2 · defects: R-885, R-886 (3).
- Now: F-308 · split: keeps "the code generator: builtinPrimitive bodies and native wrappers" (owner F-298) · parts: "the library: native bindings of the number types" (2 with 5, 7) to F-323, copying 9, 10; "the library: integer division and division by zero" (6) to F-312, copying 9 · defects: R-885, R-886 (3) · refreshed.
- Claims:
  - c1 · property · claim · the code generator: builtinPrimitive bodies and native wrappers · A binding over `NN32`, `NN64` or `Char` whose helper uses a Java `int` or `long` compiles through the six transfer helpers, as the prelude does; walk needs none. → stays
  - c2 · detail · claim · the library: native bindings of the number types · `NN32`'s 30, `NN64`'s 30 (F-299 counts 31 of 32) and `Char`'s 40 bindings name helpers. → moves to F-323
  - c3 · defect · condition of c1 · the code generator: builtinPrimitive bodies and native wrappers · A helper overloaded at its arity gets no transfer (R-885), nor does `self` in a generic owner; the declared type is read by its simple name (R-886). → stays; description to R-885, R-886
  - c4 · property · requirement of c1 · the code generator: builtinPrimitive bodies and native wrappers · The transfers are identities, so the checker passes whatever the helper computes: a binding over `NN32` to the signed `intLT` answers `true` for 2^31 < 1. → stays
  - c5 · property · evidence of c2 · the library: native bindings of the number types · Only the walk and compiled guards check that each names the unsigned helper, but `Char`'s `asExprString` and F-327's six. → moves to F-323
  - c6 · property · claim · the library: integer division and division by zero · Under walk those 93 keep the glue's values, but `NN32`'s and `NN64`'s `DIV`, `REM` and `MOD` by zero throw `DivisionByZero`. → moves to F-312
  - c7 · property · condition of c2 · the library: native bindings of the number types · All 100 bindings over these types name helpers, `NN64`'s getter `asRR64` among them; `Char`'s `asExprString` names `charToExprString` (F-329). → moves to F-323
  - c8 · pointer · mechanism of c1 · the code generator: builtinPrimitive bodies and native wrappers · The skill's `compiler.md` names the transfers. → stays
  - c9 · tests · evidence of c1, c2, c6 · the code generator: builtinPrimitive bodies and native wrappers · Eleven tests and guards. → stays; copied to F-323, F-312
  - c10 · pointer · evidence of c1, c2 · the code generator: builtinPrimitive bodies and native wrappers · Detail in batch 27's record and `rung-natives-hard`. → stays; copied to F-323
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-4.md`, F-308; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: several subjects. Title: the transfers compile bindings over `NN32`, `NN64` and `Char` (c1), and those types' bindings name helpers (c2), F-323's subject.
- Note: c2, the opening's second claim, was put "out" as detail on 2026-11-24; it is a claim and goes with c5 and c7 to F-323. c4, what the identity transfers let through, serves c1 and no longer moves to F-321.
~~~

### F-309
- The map's line: F-309 · stays as it is: "the code generator: builtinPrimitive bodies and native wrappers" (owner F-298) · refreshed (was rewritten).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: G-native "the code generator: builtinPrimitive bodies and native wrappers", owner F-298 (claims 1, 2, 3, 4, 5, 6, 7).
- Group of overlap O18, "Native wrappers": the generated wrapper over the box classes and ForeignJava; with F-106 (in this chunk), F-298 (in this chunk), F-301 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: role evidence, fate stays
  - claim 6: role evidence, fate stays
  - claim 7: fate stays
- Its claims, from claims-checker-4.md, word for word:

~~~
## F-309 "`ForeignJava` reads every public method of a helper class once per JVM"

1. `ForeignJava` reads every public method of a helper class once per JVM, at the first import of any of them, and keeps that reading. — *the compiled runtime: native wrappers*; kind: **property**; overlap: F-180 and F-322 (name `ForeignJava`), build-and-caches.md:57; checks: `ForeignJava.java` found (scout).
2. Each compile that builds the foreign api writes the class's wrapper in `nativewrapper_cache/` anew. — *the compiled runtime: native wrappers*; kind: **property**; overlap: F-301 (generated wrapper), build-and-caches.md:57; checks: cache folder found (scout).
3. So a helper's Fortress type must not depend on which binding names it, or the first import decides the type and shared compiled code breaks. — *the compiled runtime: native wrappers*; kind: **property** (a constraint on design); overlap: none found; checks: none.
4. The probe found no defect in the tree; every reader of a helper reads it alike. — *the compiled runtime: native wrappers*; kind: **property**; overlap: none found; checks: none.
5. Observed with a prototype that read a helper at its binding's types: the reading changed with import order, and `javap` showed the wrapper rewritten. — kind: **history**.
6. No test checks it. — kind: **detail**.
7. Detail in `plan-24/probes/hard-set.md` 4.2. — kind: **pointer**.

- Shape: one subject (the compiled runtime: native wrappers).
- Title: claims 1 and 2; the body serves it with the design rule. Cited by none (scout).
~~~

### F-310
- The map's line: F-310 · rewritten in place: "the library: native bindings of the number types" (owner F-323) · cut: detail 4 · refreshed (was split).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: L-natnum "the library: native bindings of the number types", owner F-323 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9).
- Claims to move out of the entry, by kind: detail 4.
- Group of overlap O22, "Native bindings and their counts": the 401 live bindings, the 373 that name a helper, each family's count, and that each keeps the glue's values; with F-32 (in this chunk), F-298 (in this chunk), F-299 (in this chunk), F-303 (in this chunk), F-306 (in this chunk), F-307 (in this chunk), F-308 (in this chunk), F-311 (in this chunk), F-312 (in this chunk), F-313 (not in this chunk, chunk integers), F-314 (in this chunk), F-323 (in this chunk), F-327 (in this chunk), F-328 (in this chunk), F-330 (in this chunk), F-332 (in this chunk), F-333 (in this chunk), F-335 (not in this chunk, chunk runtime).
- Group of overlap O23, "Walk's native loader and own operations": the carriers, OWN_OPERATIONS and the private native objects; with F-299 (in this chunk), F-303 (in this chunk), F-322 (in this chunk), F-328 (in this chunk), F-330 (in this chunk), F-332 (in this chunk), F-333 (in this chunk), F-335 (not in this chunk, chunk runtime).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role mechanism, serves 1, fate stays
  - claim 3: role evidence, serves 2, fate stays
  - claim 4: role mechanism, serves 1, fate cut
  - claim 5: role condition, serves 1, fate stays
  - claim 6: role condition, serves 1, fate stays
  - claim 7: role condition, serves 1, fate stays
  - claim 8: role evidence, serves 1, fate stays
  - claim 9: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-310, "Each of value object `RR32`'s 51 native bindings names a helper, and every value they ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-4.md): F-310 · split: keeps "the library: native bindings of the number types" (owner F-323) · parts: "walk: loading native helpers and its own operations" (2) to F-299; "the repository: CompilerSystem and the compiler's prelude" (6) to F-293 · out: detail 4 · cut: copied gate value (3).
- Now: F-310 · rewritten in place: "the library: native bindings of the number types" (owner F-323) · cut: detail 4 · refreshed (was split).
- Claims:
  - c1 · property · claim · the library: native bindings of the number types · Each of `RR32`'s 51 bindings names a helper, and every value under walk is the glue class `RR32`'s. → stays
  - c2 · property · mechanism of c1 · the library: native bindings of the number types · 50 name 47 helpers of `simpleFloatArith` over a Java `float`: walk carries `RR32` in a `float` and the checker reads a `float` as `RR32`, so each fits as a bare string. → stays
  - c3 · property · evidence of c2 · the library: native bindings of the number types · The distance stage checks each binding. → stays
  - c4 · detail · mechanism of c1 · the library: native bindings of the number types · Shared helpers: `floatToString`, `floatMul`; `^` at an `RR64` names `floatPowDouble` (F-323). → cut
  - c5 · pointer · condition of c1 · the library: native bindings of the number types · The 51st, the getter `asRR64`, names `floatToDouble` at `RR64` (F-311). → stays
  - c6 · property · condition of c1 · the library: native bindings of the number types · No file of the prelude imports `simpleFloatArith`. → stays
  - c7 · pointer · condition of c1 · the library: native bindings of the number types · F-299 counts the bindings. → stays
  - c8 · tests · evidence of c1 · the library: native bindings of the number types · Two tests. → stays
  - c9 · pointer · evidence of c1 · the library: native bindings of the number types · Detail in `rung-natives-rr32` report. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-4.md`, F-310; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: each of `RR32`'s 51 bindings names a helper, with walk's values (c1); the body serves it.
- Note: c2 (why each fits as a bare string) and c6 (the prelude uses none of these helpers) serve c1, so they no longer move to F-299 and F-293; c3 is c2's gate, not a copied gate value.
~~~

### F-311
- The map's line: F-311 · rewritten in place: "the library: native bindings of the number types" (owner F-323) · cut: detail 5; history 4 · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: L-natnum "the library: native bindings of the number types", owner F-323 (claims 1, 2, 3, 4, 5, 6, 7).
- Claims to move out of the entry, by kind: history 4; detail 5.
- Group of overlap O22, "Native bindings and their counts": the 401 live bindings, the 373 that name a helper, each family's count, and that each keeps the glue's values; with F-32 (in this chunk), F-298 (in this chunk), F-299 (in this chunk), F-303 (in this chunk), F-306 (in this chunk), F-307 (in this chunk), F-308 (in this chunk), F-310 (in this chunk), F-312 (in this chunk), F-313 (not in this chunk, chunk integers), F-314 (in this chunk), F-323 (in this chunk), F-327 (in this chunk), F-328 (in this chunk), F-330 (in this chunk), F-332 (in this chunk), F-333 (in this chunk), F-335 (not in this chunk, chunk runtime).
- Group of overlap O60, "asFloat and asRR64": the conversions to RR64; with F-323 (in this chunk), F-324 (not in this chunk, chunk integers).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role claim, fate stays
  - claim 3: role evidence, serves 1, fate stays
  - claim 4: role history, fate cut
  - claim 5: role mechanism, serves 2, fate cut
  - claim 6: role evidence, serves 1, 2, fate stays
  - claim 7: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-311, "`ZZ32`'s, `RR32`'s, `NN32`'s, `ZZ64`'s and `ZZ`'s getters `asRR64` answer `RR64`, as each ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-4.md): F-311 · rewritten in place: "the library: native bindings of the number types" (owner F-323) · out: history 4; detail 5.
- Now: F-311 · rewritten in place: "the library: native bindings of the number types" (owner F-323) · cut: detail 5; history 4 · refreshed.
- Claims:
  - c1 · property · claim · the library: native bindings of the number types · The five types' getters `asRR64` answer `RR64`, as each type's api declares (F-324). → stays
  - c2 · property · claim · the library: native bindings of the number types · They name `intToDouble`, `floatToDouble`, `unsignedIntToDouble`, `longToDouble` and `toDouble`, with walk's values unchanged. → stays
  - c3 · pointer · evidence of c1 · the library: native bindings of the number types · The specification writes the conversion `x.asRR64` (`numbers.tex:61`). → stays
  - c4 · history · history · the library: native bindings of the number types · The team declared the result `Float`, a name that is gone; walk carries `RR64` in a `double` (F-303). → cut
  - c5 · detail · mechanism of c2 · the library: native bindings of the number types · `longToDouble` and `toDouble` are new, `(double) a` and `a.doubleValue()`. → cut
  - c6 · tests · evidence of c1, c2 · the library: native bindings of the number types · Two tests. → stays
  - c7 · pointer · evidence of c1 · the library: native bindings of the number types · Detail in `rung-natives-asfloat` report. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-4.md`, F-311; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: the five types' getters `asRR64` answer `RR64` and name helpers (c1, c2); the body serves it.
~~~

### F-312
- The map's line: F-312 · split: keeps "the library: integer division and division by zero" (owner) · parts: "the library: native bindings of the number types" (1 with 3, 6) to F-323, copying 7, 8 · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: L-natnum "the library: native bindings of the number types", owner F-323 (claims 1, 3, 6); L-div "the library: integer division and division by zero", owner F-312 (claims 2, 4, 5, 7, 8).
- A part goes to another entry: claim 1, subject "the library: native bindings of the number types", owner F-323, to F-323 (in this chunk).
- Group of overlap O14, "Native exceptions and helper raises": a native's raise that a catch sees, LibraryNames, division by zero; with F-24 (in this chunk), F-180 (in this chunk), F-299 (in this chunk), F-306 (in this chunk), F-308 (in this chunk), F-332 (in this chunk), F-336 (in this chunk), F-353 (not in this chunk, chunk runtime), F-388 (not in this chunk, chunk integers), F-396 (not in this chunk, chunk runtime).
- Group of overlap O22, "Native bindings and their counts": the 401 live bindings, the 373 that name a helper, each family's count, and that each keeps the glue's values; with F-32 (in this chunk), F-298 (in this chunk), F-299 (in this chunk), F-303 (in this chunk), F-306 (in this chunk), F-307 (in this chunk), F-308 (in this chunk), F-310 (in this chunk), F-311 (in this chunk), F-313 (not in this chunk, chunk integers), F-314 (in this chunk), F-323 (in this chunk), F-327 (in this chunk), F-328 (in this chunk), F-330 (in this chunk), F-332 (in this chunk), F-333 (in this chunk), F-335 (not in this chunk, chunk runtime).
- Group of overlap O102, "Integer division pairs and comparison values": `DIVREM`, `DIVMOD`, `REM`, `MOD` and `DIV` at a zero divisor; `CMP` and `LEXICO`; `Maybe`; with F-421 (in this chunk), F-306 (in this chunk), F-92 (not in this chunk, chunk arrays), F-21 (not in this chunk, chunk comprises).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate move F-323
  - claim 2: role claim, fate stays
  - claim 3: role mechanism, serves 1, fate move F-323
  - claim 4: role claim, fate stays
  - claim 5: role mechanism, serves 2, fate stays
  - claim 6: role evidence, serves 1, fate move F-323
  - claim 7: role evidence, serves 1, 2, fate stays, copies F-323
  - claim 8: role evidence, serves 1, 2, fate stays, copies F-323
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-312, "`REM` and `MOD` on `ZZ32`, `ZZ64`, `NN32`, `NN64` and `ZZ` name helpers of ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-4.md): F-312 · split: keeps "the library: integer division and division by zero" (owner) · parts: "the library: native bindings of the number types" (1) to F-323; "both paths: exceptions that native helpers raise" (5) to F-336 · out: detail 3, 6.
- Now: F-312 · split: keeps "the library: integer division and division by zero" (owner) · parts: "the library: native bindings of the number types" (1 with 3, 6) to F-323, copying 7, 8 · refreshed.
- Claims:
  - c1 · property · claim · the library: native bindings of the number types · `REM` and `MOD` on the five integer types name helpers on both paths and keep every value the glue gave. → moves to F-323
  - c2 · property · claim · the library: integer division and division by zero · They throw `DivisionByZero` at a zero divisor. → stays
  - c3 · detail · mechanism of c1 · the library: native bindings of the number types · The ten bindings and the helpers they name, the unsigned ones through F-308's transfers. → moves to F-323
  - c4 · property · claim · the library: integer division and division by zero · `REM` is the remainder of truncating division, `MOD` of floor division with the divisor's sign, and on the naturals `MOD` equals `REM`. → stays
  - c5 · property · mechanism of c2 · the library: integer division and division by zero · A compiled helper raises `DivisionByZero` by its simple name, which `LibraryNames` maps to the compiled library's class (F-336); walk raises the library's (F-24). → stays
  - c6 · detail · evidence of c1 · the library: native bindings of the number types · 626 printed pairs are the old code's. → moves to F-323
  - c7 · tests · evidence of c1, c2 · the library: integer division and division by zero · Seven tests. → stays; copied to F-323
  - c8 · pointer · evidence of c1, c2 · the library: integer division and division by zero · Detail in `rung-natives-remainders` report. → stays; copied to F-323
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-4.md`, F-312; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: several subjects. Title: `REM` and `MOD` name helpers and keep the glue's values (c1), F-323's subject, and throw at a zero divisor (c2).
- Note: c5, how the throw is raised on each path, serves c2 and no longer moves to F-336; c3 and c6 go with c1.
~~~

### F-314
- The map's line: F-314 · stays as it is: "the library: native bindings of the number types" (owner F-323) · defects: R-75 (4) · refreshed (was rewritten).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: L-natnum "the library: native bindings of the number types", owner F-323 (claims 1, 2, 3, 4, 5, 6, 7).
- Defect: claim 4, ledger row 75.
- Group of overlap O22, "Native bindings and their counts": the 401 live bindings, the 373 that name a helper, each family's count, and that each keeps the glue's values; with F-32 (in this chunk), F-298 (in this chunk), F-299 (in this chunk), F-303 (in this chunk), F-306 (in this chunk), F-307 (in this chunk), F-308 (in this chunk), F-310 (in this chunk), F-311 (in this chunk), F-312 (in this chunk), F-313 (not in this chunk, chunk integers), F-323 (in this chunk), F-327 (in this chunk), F-328 (in this chunk), F-330 (in this chunk), F-332 (in this chunk), F-333 (in this chunk), F-335 (not in this chunk, chunk runtime).
- Group of overlap O59, "CHOOSE and divisors": R-887; with F-305 (not in this chunk, chunk integers), F-316 (not in this chunk, chunk integers).
- Group of overlap O73, "Integer rules": shifts, overflow, powers, conversions and the specification's integer chapter (R-887); with F-24 (in this chunk), F-124 (not in this chunk, chunk integers), F-125 (not in this chunk, chunk integers), F-126 (not in this chunk, chunk integers), F-132 (not in this chunk, chunk integers), F-172 (not in this chunk, chunk integers), F-261 (not in this chunk, chunk integers), F-263 (not in this chunk, chunk integers), F-299 (in this chunk), F-305 (not in this chunk, chunk integers), F-313 (not in this chunk, chunk integers), F-316 (not in this chunk, chunk integers), F-327 (in this chunk), F-331 (not in this chunk, chunk integers).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role requirement, serves 1, fate stays
  - claim 3: role mechanism, serves 1, fate stays
  - claim 4: role condition, serves 1, fate stays
  - claim 5: role condition, serves 1, fate stays
  - claim 6: role evidence, serves 1, fate stays
  - claim 7: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-314, "Under walk, `GCD` and `LCM` on the five integer types, `partitionL` on the four fixed ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-4.md): F-314 · rewritten in place: "the library: native bindings of the number types" (owner F-323) · out: detail 3 · defects: R-75 (4); R-887 (5).
- Now: F-314 · stays as it is: "the library: native bindings of the number types" (owner F-323) · defects: R-75 (4) · refreshed (was rewritten).
- Claims:
  - c1 · property · claim · the library: native bindings of the number types · Under walk, `GCD` and `LCM` on the five integer types, `partitionL` on the fixed widths, `CHOOSE` on `NN64` and `ZZ`, `ZZ`'s `cmp` and `nanoTime` name 18 new helpers, which share no state and keep the glue's values, but for `ZZ`'s `CHOOSE` out of range. → stays
  - c2 · pointer · requirement of c1 · the library: native bindings of the number types · It builds P-58, P-70 and P-73. → stays
  - c3 · detail · mechanism of c1 · the library: native bindings of the number types · Where the helpers stand, and that the fixed widths share one unsigned Euclid's algorithm. → stays
  - c4 · defect · condition of c1 · the library: native bindings of the number types · `nanoTime` answers `ZZ64` through a `long`, which the compiled checker reads as `ZZ64` (R-75). → stays; description to R-75
  - c5 · pointer (on 2026-11-24 defect) · condition of c1 · the library: native bindings of the number types · Out of range, `ZZ`'s `CHOOSE` answers as F-316 states for the five integer types. → stays
  - c6 · tests · evidence of c1 · the library: native bindings of the number types · Two tests. → stays
  - c7 · pointer · evidence of c1 · the library: native bindings of the number types · Detail in `rung-natives-divisors` report. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-4.md`, F-314; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: the 18 new helpers of the divisors, `nanoTime` and `cmp` keep the glue's values but `ZZ`'s `CHOOSE` out of range (c1); the body serves it.
- Note: c5 is a pointer at the base (R-887 fixed).
~~~

### F-321
- The map's line: F-321 · split: keeps "the checker: the types of native helpers" (owner) · parts: "the repository: CompilerSystem and the compiler's prelude" (5) to F-293 · defects: no row named (2) · check: see its claims file · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: C-native "the checker: the types of native helpers", owner F-321 (claims 1, 2, 3, 4, 6, 7, 8, 9); P-compsys "the repository: CompilerSystem and the compiler's prelude", owner F-293 (claims 5).
- A part goes to another entry: claim 5, subject "the repository: CompilerSystem and the compiler's prelude", owner F-293, to F-293 (in this chunk).
- Defect: claim 2, ledger row .
- Today's checks: R-895, the row of a `systemOps` binding that stops its component, is FIXED by `8ff5cb7ff`, which moved `System`'s strings to `stringOps`; the checker's reading of the whole class (c1, c2) has no open row, so a writer checks whether it is the team's design before c2 is called a defect..
- Group of overlap O57, "CompilerSystem": the fourth file of the compiler's library; with F-292 (not in this chunk, chunk overloading), F-293 (in this chunk).
- Group of overlap O88, "Prelude vectors": ZZ32Vector and StringVector (R-408); with F-129 (not in this chunk, chunk sizes), F-183 (in this chunk), F-353 (not in this chunk, chunk runtime).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role mechanism, serves 1, fate stays
  - claim 3: role requirement, serves 1, fate stays
  - claim 4: role requirement, serves 1, fate stays
  - claim 5: role claim, fate move F-293
  - claim 6: role evidence, serves 4, fate stays
  - claim 7: role evidence, serves 1, fate stays
  - claim 8: role evidence, serves 1, fate stays
  - claim 9: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-321, "Against the interpreter's prelude the checker reads the whole helper class that a binding ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-4.md): F-321 · split: keeps "the checker: the types of native helpers" (owner) · parts: "the library: native bindings of strings" (3, 4) to a new entry; "the repository: CompilerSystem and the compiler's prelude" (5) to F-293 · out: history 8; detail 6, 7 · defects: no row named (2).
- Now: F-321 · split: keeps "the checker: the types of native helpers" (owner) · parts: "the repository: CompilerSystem and the compiler's prelude" (5) to F-293 · defects: no row named (2) · check: see its claims file · refreshed.
- Claims:
  - c1 · property · claim · the checker: the types of native helpers · The checker reads the whole helper class that a binding names, so a binding of a `systemOps` helper fails it. → stays
  - c2 · defect · mechanism of c1 · the checker: the types of native helpers · `systemOps.getArgs` answers an `FStringVector`, which `NamingCzar` maps to `FortressBuiltin.StringVector`, undeclared in the interpreter's `FortressBuiltin`, so the component stops. → stays
  - c3 · property · requirement of c1 · the checker: the types of native helpers · A binding passes only where every method of its class maps to the one library's types; `FlatString`'s line separator names `stringOps.lineSeparator` for this. → stays
  - c4 · property · requirement of c1 · the checker: the types of native helpers · No binding of the one library names `systemOps`: `System`'s `getEnvironment`, `getProperty` name `stringOps`, its `args` names `programArgs` (F-337). → stays
  - c5 · property · claim · the repository: CompilerSystem and the compiler's prelude · `CompilerSystem` still imports `systemOps`' `getArgs` and `getProperty`. → moves to F-293
  - c6 · detail · evidence of c4 · the checker: the types of native helpers · Checked alone on `ee14222d`, the checker over `System` against the one library reports no error; neither stage reads `System`. → stays
  - c7 · detail · evidence of c1 · the checker: the types of native helpers · No test checks it; the compiled tests use the prelude, which declares `StringVector`. → stays
  - c8 · history · evidence of c1 · the checker: the types of native helpers · Shown by the distance stage with `natLineSeparator` naming `systemOps.lineSeparator`, quoting its two messages. → stays
  - c9 · pointer · evidence of c1 · the checker: the types of native helpers · Detail in two reports. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-4.md`, F-321; a claim new at the base names its overlaps in its sentence.
- Checks: R-895, the row of a `systemOps` binding that stops its component, is FIXED by `8ff5cb7ff`, which moved `System`'s strings to `stringOps`; the checker's reading of the whole class (c1, c2) has no open row, so a writer checks whether it is the team's design before c2 is called a defect.
- Shape: several subjects. Title: against the interpreter's prelude the checker reads the whole helper class, so a `systemOps` binding fails it (c1); the body serves it, with `CompilerSystem`'s imports (c5) F-293's.
- Note: c3 and c4 say what c1 means for the library's bindings, so they stay and give nothing to "the library: native bindings of strings". c8 is the command and output that show c1, which no test checks, so it is evidence.
~~~

### F-322
- The map's line: F-322 · rewritten in place: "the checker: the types of native helpers" (owner F-321) · defects: no row named (3) · refreshed (was split).
- Shape: mostly a defect. Disposition: rewritten.
- Subjects of its claims: C-native "the checker: the types of native helpers", owner F-321 (claims 1, 2, 3, 4, 5, 6).
- Defect: claim 3, ledger row .
- Group of overlap O23, "Walk's native loader and own operations": the carriers, OWN_OPERATIONS and the private native objects; with F-299 (in this chunk), F-303 (in this chunk), F-310 (in this chunk), F-328 (in this chunk), F-330 (in this chunk), F-332 (in this chunk), F-333 (in this chunk), F-335 (not in this chunk, chunk runtime).
- Group of overlap O58, "The native helpers' typing": Java types read as the one library's; with F-298 (in this chunk), F-308 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role condition, fate stays
  - claim 3: fate stays
  - claim 4: role requirement, fate stays
  - claim 5: role evidence, fate stays
  - claim 6: fate stays
- Its claims, from claims-checker-4.md, word for word:

~~~
## F-322 "The compiled checker reads a helper's Java `String` parameter as the one library's `String`"

1. The checker reads a helper's Java `String` parameter as the one library's `String`. — *the checker: native helper typing*; kind: **property**; overlap: F-298 ("reads the Java types as the one library's"), compiler.md:123; checks: `NamingCzar.java:472` found (scout).
2. Walk refuses a helper parameter declared `String` at load, since a Java `String` cannot carry a string that is not flat (F-299). — *walk: native helper loader*; kind: **property**; overlap: F-299, interpreter.md:121; checks: sound (scout).
3. So the count and distance stages pass a binding that walk refuses. — *the checker: native helper typing*; kind: **defect** (no row); overlap: none found (searched "walk refuses"); checks: none.
4. The two readings differ, which bears on the design of the switch-over. — *the checker: native helper typing*; kind: **plan**.
5. Read in the code. — kind: **detail**.
6. Detail in `rung-string-natives` "Decisions" item 2 and a review. — kind: **pointer**.

- Shape: one subject (the checker: native helper typing), mostly a defect.
- Title: claim 1 with claim 3; the body serves it. Cited by none (scout).
~~~

### F-323
- The map's line: F-323 · stays as it is: "the library: native bindings of the number types" (owner) · refreshed (was rewritten).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: L-natnum "the library: native bindings of the number types", owner F-323 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11).
- Group of overlap O22, "Native bindings and their counts": the 401 live bindings, the 373 that name a helper, each family's count, and that each keeps the glue's values; with F-32 (in this chunk), F-298 (in this chunk), F-299 (in this chunk), F-303 (in this chunk), F-306 (in this chunk), F-307 (in this chunk), F-308 (in this chunk), F-310 (in this chunk), F-311 (in this chunk), F-312 (in this chunk), F-313 (not in this chunk, chunk integers), F-314 (in this chunk), F-327 (in this chunk), F-328 (in this chunk), F-330 (in this chunk), F-332 (in this chunk), F-333 (in this chunk), F-335 (not in this chunk, chunk runtime).
- Group of overlap O60, "asFloat and asRR64": the conversions to RR64; with F-311 (in this chunk), F-324 (not in this chunk, chunk integers).
- Group of overlap O74, "The flat tower and Number": RR32 a sibling, Number declares nothing (R-528); with F-79 (not in this chunk, chunk numerals), F-131 (not in this chunk, chunk integers), F-139 (not in this chunk, chunk integers), F-151 (not in this chunk, chunk arrays), F-168 (not in this chunk, chunk integers), F-227 (not in this chunk, chunk comprises), F-324 (not in this chunk, chunk integers), F-366 (not in this chunk, chunk numerals).
- Group of overlap O80, "Char's asExprString": one text on both paths; with F-308 (in this chunk), F-329 (not in this chunk, chunk numerals), F-420 (not in this chunk, chunk numerals).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role claim, fate stays
  - claim 3: role condition, serves 1, fate stays
  - claim 4: fate gone
  - claim 5: role mechanism, serves 1, fate stays
  - claim 6: role condition, serves 2, fate stays
  - claim 7: fate gone
  - claim 8: role condition, serves 1, fate stays
  - claim 9: role condition, serves 1, fate stays
  - claim 10: role evidence, serves 1, 2, fate stays
  - claim 11: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-323, "The floats' natives over `Number` and `AnyIntegral` are declared at `RR64` or convert in ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-4.md): F-323 · rewritten in place: "the library: native bindings of the number types" (owner) · defects: no row named (4); R-872 (7).
- Now: F-323 · stays as it is: "the library: native bindings of the number types" (owner) · refreshed (was rewritten).
- Claims:
  - c1 · property · claim · the library: native bindings of the number types · The floats' natives over `Number` and `AnyIntegral` are declared at `RR64` or convert in Fortress. → stays
  - c2 · property · claim · the library: native bindings of the number types · Six others name one-line helpers. → stays
  - c3 · property · condition of c1 · the library: native bindings of the number types · `random`, `atan2`, `printThreadInfo` and `^` take an `RR64`, which coercion reaches from `ZZ32`, `RR32` or a numeral; another number type writes the conversion with its getter, `x.asRR64` (P-165). → stays
  - c4 · defect · gone at the base · the library: native bindings of the number types · P-165 names the getter `x.asRR64`, which no type declares (no row).
  - c5 · property · mechanism of c1 · the library: native bindings of the number types · `RR64`'s power over `AnyIntegral` converts its exponent by each type's getter `asRR64` around a public bare `^` at `ZZ32` on `doublePowInt` (P-162). → stays
  - c6 · property · condition of c2 · the library: native bindings of the number types · The mixed powers, the floor and ceiling brackets, and `FlatString`'s `=` and `flatConcat` at a `Char` name new helpers that compute as their glue did, except that `flatConcat` past U+FFFF follows F-420. → stays
  - c7 · defect · gone at the base · the library: native bindings of the number types · `flatConcat` past U+FFFF keeps the low 16 bits (R-872).
  - c8 · property · condition of c1 · the library: native bindings of the number types · `printThreadInfo` at `RR64` is Fortress through `asString`, so a numeral prints as `3.0`. → stays
  - c9 · pointer · condition of c1 · the library: native bindings of the number types · F-299 and F-32 give the counts. → stays
  - c10 · tests · evidence of c1, c2 · the library: native bindings of the number types · Three tests. → stays
  - c11 · pointer · evidence of c1 · the library: native bindings of the number types · Detail in `rung-natives-float-number` report. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-4.md`, F-323; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: the floats' natives over `Number` and `AnyIntegral` are at `RR64` or convert in Fortress, and six others name one-line helpers (c1, c2); the body serves it.
- Note: c4 and c7 are gone at the base (P-165's getter exists; R-872's low bits are F-420's fix).
~~~

### F-327
- The map's line: F-327 · stays as it is: "the library: native bindings of the number types" (owner F-323) · refreshed (was split).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: L-natnum "the library: native bindings of the number types", owner F-323 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9).
- Group of overlap O22, "Native bindings and their counts": the 401 live bindings, the 373 that name a helper, each family's count, and that each keeps the glue's values; with F-32 (in this chunk), F-298 (in this chunk), F-299 (in this chunk), F-303 (in this chunk), F-306 (in this chunk), F-307 (in this chunk), F-308 (in this chunk), F-310 (in this chunk), F-311 (in this chunk), F-312 (in this chunk), F-313 (not in this chunk, chunk integers), F-314 (in this chunk), F-323 (in this chunk), F-328 (in this chunk), F-330 (in this chunk), F-332 (in this chunk), F-333 (in this chunk), F-335 (not in this chunk, chunk runtime).
- Group of overlap O73, "Integer rules": shifts, overflow, powers, conversions and the specification's integer chapter (R-887); with F-24 (in this chunk), F-124 (not in this chunk, chunk integers), F-125 (not in this chunk, chunk integers), F-126 (not in this chunk, chunk integers), F-132 (not in this chunk, chunk integers), F-172 (not in this chunk, chunk integers), F-261 (not in this chunk, chunk integers), F-263 (not in this chunk, chunk integers), F-299 (in this chunk), F-305 (not in this chunk, chunk integers), F-313 (not in this chunk, chunk integers), F-314 (in this chunk), F-316 (not in this chunk, chunk integers), F-331 (not in this chunk, chunk integers).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role mechanism, serves 1, fate stays
  - claim 3: role mechanism, serves 2, fate stays
  - claim 4: role evidence, serves 1, fate stays
  - claim 5: role requirement, serves 1, fate stays
  - claim 6: role requirement, serves 1, fate stays
  - claim 7: role requirement, serves 1, fate stays
  - claim 8: role evidence, serves 1, fate stays
  - claim 9: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-327, "The integers' shifts and powers over `AnyIntegral` convert their count or exponent in ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-5.md): F-327 · split: keeps "the library: native bindings of the number types" (owner F-323) · parts: "the library: native bindings and their counts" (1, 2, 6) to F-32 · out: history 4; detail 3, 5.
- Now: F-327 · stays as it is: "the library: native bindings of the number types" (owner F-323) · refreshed (was split).
- Claims:
  - c1 · property · claim · the library: native bindings of the number types · The five integer types keep `LSHIFT`, `RSHIFT` and `^` over `AnyIntegral` (and `ZZ`'s `shift`) as Fortress around a public bare binding at a `ZZ32` or `ZZ64` count and a `ZZ32` exponent. → stays
  - c2 · property · mechanism of c1 · the library: native bindings of the number types · Private helpers keep `ZZ32.shiftCount`'s saturation and `ZZ32.powCount`'s sign and parity, a `ZZ` count clamped in `ZZ` then read by `.asZZ32`. → stays
  - c3 · detail · mechanism of c2 · the library: native bindings of the number types · The helpers are `shiftCount32`, `shiftCount64`, `powerCount32` (`FortressLibrary.fss:800-845`) and `countNN32`, `exponentNN32` (`FortressBuiltin.fss:234-260`). → stays
  - c4 · history · evidence of c1 · the library: native bindings of the number types · Ten new helpers and five existing; every value of the walk guard is the glue's. → stays
  - c5 · detail · requirement of c1 · the library: native bindings of the number types · The 16 bindings count among F-299's 373. → stays
  - c6 · property · requirement of c1 · the library: native bindings of the number types · A `ZZ32` count or exponent reaches its bare binding directly. → stays
  - c7 · pointer · requirement of c1 · the library: native bindings of the number types · P-69 and P-153 hold on both paths at these declarations. → stays
  - c8 · tests · evidence of c1 · the library: native bindings of the number types · `tests/NativeHelperShiftPowerWalk`, `compiler_tests/NativeHelperFamilyShiftPowerCompiled`. → stays
  - c9 · pointer · evidence of c1 · the library: native bindings of the number types · Detail in `rung-natives-shift-power/REPORT.md`. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-5.md`, F-327; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: the integers' shifts and powers over `AnyIntegral` convert in Fortress around bare bindings (c1); the body serves it.
- Note: on 2026-11-24 the label "the library: native helper bindings" was joined to "the library: native bindings and their counts", which sent c1, c2 and c6 to F-32; they are a family's bindings, F-323's subject, like F-303's to F-314's, so the entry stays beside F-323. c4's second half, every value of the walk guard is the glue's, is the evidence of c1; its first half is history for the writer to drop.
~~~

### F-328
- The map's line: F-328 · split: keeps "walk: loading native helpers and its own operations" (owner F-299) · parts: "both paths: a value's printed form and type name" (3, 4) to F-123 · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: W-natives "walk: loading native helpers and its own operations", owner F-299 (claims 1, 2, 5, 6, 7); B-print "both paths: a value's printed form and type name", owner F-123 (claims 3, 4).
- A part goes to another entry: claims 3, 4, subject "both paths: a value's printed form and type name", owner F-123, to F-123 (not in this chunk, chunk numerals).
- Group of overlap O22, "Native bindings and their counts": the 401 live bindings, the 373 that name a helper, each family's count, and that each keeps the glue's values; with F-32 (in this chunk), F-298 (in this chunk), F-299 (in this chunk), F-303 (in this chunk), F-306 (in this chunk), F-307 (in this chunk), F-308 (in this chunk), F-310 (in this chunk), F-311 (in this chunk), F-312 (in this chunk), F-313 (not in this chunk, chunk integers), F-314 (in this chunk), F-323 (in this chunk), F-327 (in this chunk), F-330 (in this chunk), F-332 (in this chunk), F-333 (in this chunk), F-335 (not in this chunk, chunk runtime).
- Group of overlap O23, "Walk's native loader and own operations": the carriers, OWN_OPERATIONS and the private native objects; with F-299 (in this chunk), F-303 (in this chunk), F-310 (in this chunk), F-322 (in this chunk), F-330 (in this chunk), F-332 (in this chunk), F-333 (in this chunk), F-335 (not in this chunk, chunk runtime).
- Group of overlap O68, "Walk's type text": a value's type name and ilk; with F-123 (not in this chunk, chunk numerals), F-344 (not in this chunk, chunk inference).
- Group of overlap O79, "Equality": =/=, SEQV, Number's equality; with F-131 (not in this chunk, chunk integers), F-280 (not in this chunk, chunk integers), F-324 (not in this chunk, chunk integers), F-326 (not in this chunk, chunk integers), F-341 (not in this chunk, chunk numerals), F-343 (not in this chunk, chunk numerals), F-366 (not in this chunk, chunk numerals), F-374 (not in this chunk, chunk runtime).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role condition, fate stays
  - claim 2: fate stays
  - claim 3: role claim, fate move F-123
  - claim 4: role claim, fate move F-123
  - claim 5: fate stays
  - claim 6: role evidence, fate stays
  - claim 7: fate stays
- Its claims, from claims-checker-5.md, word for word:

~~~
## F-328, "Walk answers the compiled helpers `stringOps.typeName` and `equality.sEquiv` with its own operations."

- Claims:
  1. [property] {the library: native helper bindings} The one library binds `Object.ilkName` to `stringOps.typeName` and `SEQV` over `Any` to `equality.sEquiv`.
  2. [property] {walk: own operations for helpers} Walk's loader maps the two names to `ObjectPrims$ClassName` and `AnyPrim$SEquiv` by its table `OWN_OPERATIONS`, and never loads the two helpers.
  3. [property] {the library: string conversion} `Object.asString` is `self.ilkName`.
  4. [property] {walk: type names and ilk} Walk's ilk names each type by its own name, also inside static arguments, tuples and arrows.
  5. [pointer] The five number types are objects of those names (F-379), and a string object keeps its own name though walk instantiates a generic at its trait (F-344).
  6. [tests] {walk: own operations for helpers} `tests/AnyNativesIntrinsicWalk`, `compiler_tests/AnyNativesIntrinsicCompiled`.
  7. [pointer] Detail in `rung-any-carrier/REPORT.md`.
- Overlaps:
  - 1: F-299 ("`Object`'s `ilkName` and `SEQV` over `Any` (F-328)" [typeName]); F-326, F-343 on `equality.sEquiv`'s compiled rule [sEquiv].
  - 2: F-299 ("eight by the table `OWN_OPERATIONS`") and F-335 ("maps the six names to its glue by its table `OWN_OPERATIONS`") [OWN_OPERATIONS].
  - 3: F-123 ("the one library's `Object`, whose `asString` is `self.ilkName`" [ilk]).
  - 4: F-344 ("The ilk still names a string object by its own name, `FlatString`" [ilk]).
- Checks: all found; cited entries exist (scout 4). No stale finding.
- Shape: several subjects: the library: native helper bindings; walk: own operations for helpers; walk: type names and ilk; the library: string conversion.
- Title: states walk's own operations for two helpers; claims 3-4 on the ilk's text serve another question.
~~~

### F-330
- The map's line: F-330 · merged into F-332: the writer's twin of F-332's reader, one case of its subject; its two mechanism claims go with it · cut: detail 8 · refreshed.
- Shape: one subject. Disposition: merged. Merged into F-332 (in this chunk): the writer's twin of F-332's reader, one case of its subject; its two mechanism claims go with it.
- Subjects of its claims: L-io "the library: I/O streams", owner F-332 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10).
- Claims to move out of the entry, by kind: detail 8.
- Group of overlap O22, "Native bindings and their counts": the 401 live bindings, the 373 that name a helper, each family's count, and that each keeps the glue's values; with F-32 (in this chunk), F-298 (in this chunk), F-299 (in this chunk), F-303 (in this chunk), F-306 (in this chunk), F-307 (in this chunk), F-308 (in this chunk), F-310 (in this chunk), F-311 (in this chunk), F-312 (in this chunk), F-313 (not in this chunk, chunk integers), F-314 (in this chunk), F-323 (in this chunk), F-327 (in this chunk), F-328 (in this chunk), F-332 (in this chunk), F-333 (in this chunk), F-335 (not in this chunk, chunk runtime).
- Group of overlap O23, "Walk's native loader and own operations": the carriers, OWN_OPERATIONS and the private native objects; with F-299 (in this chunk), F-303 (in this chunk), F-310 (in this chunk), F-322 (in this chunk), F-328 (in this chunk), F-332 (in this chunk), F-333 (in this chunk), F-335 (not in this chunk, chunk runtime).
- Group of overlap O62, "I/O streams": FileWriteStream, FileNotFoundException; with F-332 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate move F-332
  - claim 2: role mechanism, serves 1, fate move F-332
  - claim 3: role mechanism, serves 1, fate move F-332
  - claim 4: role condition, serves 1, fate move F-332
  - claim 5: role claim, fate move F-332
  - claim 6: role claim, fate move F-332
  - claim 7: role claim, fate move F-332
  - claim 8: role evidence, serves 1, fate cut
  - claim 9: role evidence, serves 1, 4, 5, fate move F-332
  - claim 10: role evidence, serves 1, fate move F-332
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-330, "Walk carries `FortressLibrary`'s `JavaBufferedWriter` in a Java `FortressBufferedWriter` ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-5.md): F-330 · merged into F-332: the writer's twin of F-332's reader · parts: "walk: loading native helpers and its own operations" (2) to F-299; "the checker: the types of native helpers" (3) to F-321 · out: detail 8.
- Now: F-330 · merged into F-332: the writer's twin of F-332's reader, one case of its subject; its two mechanism claims go with it · cut: detail 8 · refreshed.
- Claims:
  - c1 · property · claim · the library: I/O streams · `JavaBufferedWriter`'s writes, `flush`, `close` and three factories are natives on `nativeHelpers/fileOps`. → moves to F-332
  - c2 · property · mechanism of c1 · the library: I/O streams · Walk's loader carries the trait through `FortressBuiltin`'s private native object `JavaBufferedWriterObject`. → moves to F-332
  - c3 · property · mechanism of c1 · the library: I/O streams · The checker's walk-world table reads `FortressBufferedWriter` and `FortressBufferedReader` as the one library's traits. → moves to F-332
  - c4 · property · condition of c1 · the library: I/O streams · A missing file raises the library's `FileNotFoundException`, which a `catch` sees. → moves to F-332
  - c5 · property · claim · the library: I/O streams · `BufferedWriter` keeps no buffer: each operation passes to the wrapped stream, while its api still takes a size. → moves to F-332
  - c6 · choice · claim · the library: I/O streams · A worker chose the unbuffered `BufferedWriter`, since a buffer in a `var` field would need `atomic` around I/O. → moves to F-332
  - c7 · property · claim · the library: I/O streams · `FileWriteStream` is a plain `WriteStream` over `JavaBufferedWriter`, with its `flush`. → moves to F-332
  - c8 · detail · evidence of c1 · the library: I/O streams · Line cites `FortressLibrary.fss:2072-2081`, `:2094-2099`, `StaticNativeApp.java:70`, `NamingCzar.java:488-489`, `Writer.fss:38-44`, `Writer.fsi:24`. → cut
  - c9 · tests · evidence of c1, c4, c5 · the library: I/O streams · `tests/NativeHelperWriterWalk`, `compiler_tests/NativeHelperFamilyWriterCompiled`. → moves to F-332
  - c10 · pointer · evidence of c1 · the library: I/O streams · Detail in `rung-io-writer/REPORT.md`. → moves to F-332
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-5.md`, F-330; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: walk carries `JavaBufferedWriter` in a Java writer, and the writers are plain Fortress objects over it (c1); the body serves it.
- Note: c2 and c3 say how walk and the checker carry the writer, the mechanism of c1, so they go with the merge, not to F-299 and F-321.
~~~

### F-332
- The map's line: F-332 · stays as it is: "the library: I/O streams" (owner) · refreshed (was split).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: L-io "the library: I/O streams", owner F-332 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10).
- Group of overlap O14, "Native exceptions and helper raises": a native's raise that a catch sees, LibraryNames, division by zero; with F-24 (in this chunk), F-180 (in this chunk), F-299 (in this chunk), F-306 (in this chunk), F-308 (in this chunk), F-312 (in this chunk), F-336 (in this chunk), F-353 (not in this chunk, chunk runtime), F-388 (not in this chunk, chunk integers), F-396 (not in this chunk, chunk runtime).
- Group of overlap O22, "Native bindings and their counts": the 401 live bindings, the 373 that name a helper, each family's count, and that each keeps the glue's values; with F-32 (in this chunk), F-298 (in this chunk), F-299 (in this chunk), F-303 (in this chunk), F-306 (in this chunk), F-307 (in this chunk), F-308 (in this chunk), F-310 (in this chunk), F-311 (in this chunk), F-312 (in this chunk), F-313 (not in this chunk, chunk integers), F-314 (in this chunk), F-323 (in this chunk), F-327 (in this chunk), F-328 (in this chunk), F-330 (in this chunk), F-333 (in this chunk), F-335 (not in this chunk, chunk runtime).
- Group of overlap O23, "Walk's native loader and own operations": the carriers, OWN_OPERATIONS and the private native objects; with F-299 (in this chunk), F-303 (in this chunk), F-310 (in this chunk), F-322 (in this chunk), F-328 (in this chunk), F-330 (in this chunk), F-333 (in this chunk), F-335 (not in this chunk, chunk runtime).
- Group of overlap O62, "I/O streams": FileWriteStream, FileNotFoundException; with F-330 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role mechanism, serves 1, fate stays
  - claim 3: role condition, serves 1, fate stays
  - claim 4: role condition, serves 1, fate stays
  - claim 5: role claim, fate stays
  - claim 6: role claim, fate stays
  - claim 7: role claim, fate stays
  - claim 8: role condition, serves 7, fate stays
  - claim 9: role evidence, serves 1, 7, fate stays
  - claim 10: role evidence, serves 1, 6, fate stays
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-332, "Walk carries `FortressLibrary`'s `JavaBufferedReader` in a Java `FortressBufferedReader` ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-5.md): F-332 · split: keeps "the library: I/O streams" (owner) · parts: "walk: loading native helpers and its own operations" (2) to F-299.
- Now: F-332 · stays as it is: "the library: I/O streams" (owner) · refreshed (was split).
- Claims:
  - c1 · property · claim · the library: I/O streams · `JavaBufferedReader`'s eight methods and two factories are natives on `nativeHelpers/fileOps`. → stays
  - c2 · property · mechanism of c1 · the library: I/O streams · Walk's loader carries the trait through `FortressBuiltin`'s private native object `JavaBufferedReaderObject`. → stays
  - c3 · property · condition of c1 · the library: I/O streams · `File` and `Reader` are plain components, each object holding its Java-backed value in the field `under`. → stays
  - c4 · property · condition of c1 · the library: I/O streams · `uncheckedReadChar` answers -1 at the end by the reader's `eof`, since `jbrRead` answers 0 there. → stays
  - c5 · property · claim · the library: I/O streams · `FileWriteStream`'s write of a non-flat string makes one write and no flush, where `Writer`'s flushes after it. → stays
  - c6 · choice · claim · the library: I/O streams · The rung's judge chose that difference to keep the file stream's buffering (climb batch 28, rung R). → stays
  - c7 · property · claim · the library: I/O streams · A missing file raises `FileNotFoundException` and a read after `consume` raises `IOFailure`, and a `catch` sees each on both paths. → stays
  - c8 · pointer · condition of c7 · the library: I/O streams · A compiled helper's raise builds the library's exception (F-336); F-299 counts the bindings. → stays
  - c9 · tests · evidence of c1, c7 · the library: I/O streams · `NativeHelperReaderWalk`, `NativeHelperFamilyReaderCompiled`, `FileOpsRaiseCaughtCompiled`. → stays
  - c10 · pointer · evidence of c1, c6 · the library: I/O streams · Detail in `rung-io-reader/REPORT.md` and `JUDGE.md`. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-5.md`, F-332; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: walk carries `JavaBufferedReader` in a Java reader, and the streams are plain Fortress objects (c1); the body serves it.
~~~

### F-333
- The map's line: F-333 · split: keeps "the library: array stores" (owner) · parts: "the compiled runtime: transactions and atomic expressions" (4) to F-351 · defects: R-466 (7) · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: L-stores "the library: array stores", owner F-333 (claims 1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 12); R-tx "the compiled runtime: transactions and atomic expressions", owner F-351 (claims 4).
- A part goes to another entry: claim 4, subject "the compiled runtime: transactions and atomic expressions", owner F-351, to F-351 (not in this chunk, chunk runtime).
- Defect: claim 7, ledger row 466.
- Group of overlap O22, "Native bindings and their counts": the 401 live bindings, the 373 that name a helper, each family's count, and that each keeps the glue's values; with F-32 (in this chunk), F-298 (in this chunk), F-299 (in this chunk), F-303 (in this chunk), F-306 (in this chunk), F-307 (in this chunk), F-308 (in this chunk), F-310 (in this chunk), F-311 (in this chunk), F-312 (in this chunk), F-313 (not in this chunk, chunk integers), F-314 (in this chunk), F-323 (in this chunk), F-327 (in this chunk), F-328 (in this chunk), F-330 (in this chunk), F-332 (in this chunk), F-335 (not in this chunk, chunk runtime).
- Group of overlap O23, "Walk's native loader and own operations": the carriers, OWN_OPERATIONS and the private native objects; with F-299 (in this chunk), F-303 (in this chunk), F-310 (in this chunk), F-322 (in this chunk), F-328 (in this chunk), F-330 (in this chunk), F-332 (in this chunk), F-335 (not in this chunk, chunk runtime).
- Group of overlap O90, "Per-type storage": unboxed per-type storage and decision A; with F-18 (not in this chunk, chunk sizes), F-159 (not in this chunk, chunk arrays), F-270 (not in this chunk, chunk comprises), F-317 (not in this chunk, chunk arrays).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role condition, fate stays
  - claim 3: fate stays
  - claim 4: role claim, fate move F-351
  - claim 5: role mechanism, fate stays
  - claim 6: role mechanism, fate stays
  - claim 7: fate stays
  - claim 8: fate stays
  - claim 9: fate stays
  - claim 10: fate stays
  - claim 11: role evidence, fate stays
  - claim 12: fate stays
- Its claims, from claims-checker-5.md, word for word:

~~~
## F-333, "The one library's arrays hold their elements in a Java-backed store in a field ..."

- Claims:
  1. [property] {the library: array stores} `PrimitiveArray` and `PrimImmutableArray` hold a `JavaArrayStore` in the field `mem` and read through `cast[\T\]`; `PrimImmutableRR64Array` holds a `JavaRR64ArrayStore`.
  2. [plan] {the library: array stores} `PrimImmutableRR64Array` is in the api with no factory choosing it (P-84, P-85).
  3. [property] {the compiled runtime: array stores} The stores' 7 bindings name `nativeHelpers/arrayOps` over `FortressArrayStore`, an `Object[]`, and `FortressRR64ArrayStore`, a `double[]`.
  4. [property] {the compiled runtime: transactions} The compiled transaction keys an `FortressArrayStore` element by array and index (`TXReadSlot`, `TXWriteSlot`).
  5. [property] {the checker: walk-world type table} NamingCzar's walk-world table reads the two classes as the two traits.
  6. [property] {walk: own operations for helpers} Walk answers each `arrayOps` name with `ArrayOps$<name>` over private objects, an `AtomicArray` and a `double[]`, and refuses an unknown name at load.
  7. [defect] {the library: array stores} A second initialisation is ignored in both arrays, on both paths (R-466).
  8. [property] {the library: array stores} The two RR64 stores write a second initialisation and answer `true`, as the old glue did.
  9. [pointer] The bindings leave glue classes; F-299 holds the count.
  10. [choice] {the repository: dead glue classes} A worker left the base's three array glue classes in the tree, named by no file (climb batch 28, rung A, decision 9).
  11. [tests] {the library: array stores} `ArrayStoreWalk`, `ArrayStoreRR64Walk`, `ArrayInitOnceWalk`, `ArrayOpsMisspeltWalk`, `ArrayStoreJUTest`.
  12. [pointer] Detail in `rung-array-store/REPORT.md`.
- Overlaps:
  - 1, 3: F-140 (`makeJavaArrayStore`, R-527 [JavaArrayStore]); F-32, F-299 (`arrayOps` helpers and their 7 [arrayOps]).
  - 4: none in FACTS [FortressArrayStore]; the skill's `compiler.md:103` (scout 5).
  - 5: F-330 claim 3 (the same table, for the I/O classes).
  - 6: F-299 ("`arrayOps`' seven by one rule (F-333)" [arrayOps]); none for `AtomicArray`.
  - 7, 8: none found [R-466, PrimImmutableRR64Array].
  - 10: none found for dead array glue; F-332's history names the reader's glue left by fork R3 (in the entry's own text).
- Checks: all found; the three glue classes still in the tree; R-466 NEGATIVE-VERIFIED, agrees (scout 4). No stale finding.
- Shape: several subjects: the library: array stores; the compiled runtime: array stores; the compiled runtime: transactions; walk: own operations for helpers; the repository: dead glue classes.
- Title: states the store-in-a-field shape and walk's answer; the body serves it, with the transaction keying (4) and the dead glue (10) on other questions.
~~~

### F-336
- The map's line: F-336 · stays as it is: "both paths: exceptions that native helpers raise" (owner) · refreshed (was rewritten).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: B-raise "both paths: exceptions that native helpers raise", owner F-336 (claims 1, 2, 3, 4, 5, 6, 7, 8).
- Group of overlap O14, "Native exceptions and helper raises": a native's raise that a catch sees, LibraryNames, division by zero; with F-24 (in this chunk), F-180 (in this chunk), F-299 (in this chunk), F-306 (in this chunk), F-308 (in this chunk), F-312 (in this chunk), F-332 (in this chunk), F-353 (not in this chunk, chunk runtime), F-388 (not in this chunk, chunk integers), F-396 (not in this chunk, chunk runtime).
- Group of overlap O21, "Library selection and the one library compiled": FORTRESS_LIBRARY=one, the fourteen compiled to jars, the departures by row (1098, 1101, 1103, 1137); with F-9 (not in this chunk, chunk runtime), F-34 (not in this chunk, chunk runtime), F-288 (not in this chunk, chunk export), F-293 (in this chunk), F-296 (not in this chunk, chunk overloading), F-352 (not in this chunk, chunk runtime), F-353 (not in this chunk, chunk runtime), F-381 (not in this chunk, chunk runtime), F-388 (not in this chunk, chunk integers), F-390 (not in this chunk, chunk runtime), F-396 (not in this chunk, chunk runtime), F-404 (not in this chunk, chunk harness), F-410 (not in this chunk, chunk runtime).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role condition, serves 1, fate stays
  - claim 3: role condition, serves 2, fate stays
  - claim 4: role requirement, serves 1, fate stays
  - claim 5: role condition, serves 1, fate stays
  - claim 6: role evidence, serves 3, fate stays
  - claim 7: role evidence, serves 1, 3, 4, fate stays
  - claim 8: role evidence, serves 1, 3, fate stays
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-336, "A compiled helper's raise builds the exception of the library in use, with its message ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-5.md): F-336 · rewritten in place: "both paths: exceptions that native helpers raise" (owner) · out: detail 6 · defects: R-1103 (3).
- Now: F-336 · stays as it is: "both paths: exceptions that native helpers raise" (owner) · refreshed (was rewritten).
- Claims:
  - c1 · property · claim · both paths: exceptions that native helpers raise · `Utility.makeFortressException` takes the exception's class by the name that the class path's `LibraryNames` gives its simple name. → stays
  - c2 · property · condition of c1 · both paths: exceptions that native helpers raise · It passes the message as an `FJavaString` to a constructor over that library's `String`. → stays
  - c3 · property (on 2026-11-24 defect) · condition of c2 · both paths: exceptions that native helpers raise · An exception object without value parameters and without that constructor, under either library, is the object itself, the class's field `ONLY`, without the message. → stays
  - c4 · property · requirement of c1 · both paths: exceptions that native helpers raise · A helper's `FailCalled`, `FileNotFoundException` and `IOFailure` reach a `catch` against the prelude, and its `IntegerOverflow` and `FileNotFoundException` against the one library. → stays
  - c5 · property · condition of c1 · both paths: exceptions that native helpers raise · Under walk a helper's raise becomes the library's object of the same name, without the message (F-299). → stays
  - c6 · detail · evidence of c3 · both paths: exceptions that native helpers raise · `Utility.java:40-70`. → stays
  - c7 · tests · evidence of c1, c3, c4 · both paths: exceptions that native helpers raise · Four tests, from `HelperRaiseMessageCompiled` to `OneLibraryRunHelperRaiseSingleton.test`. → stays
  - c8 · pointer · evidence of c1, c3 · both paths: exceptions that native helpers raise · Detail in three reports, the third for the field `ONLY`. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-5.md`, F-336; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: a compiled helper's raise builds the exception of the library in use (c1, c2); the body serves it.
- Note: c3 is a property at the base (R-1103 fixed).
~~~

### F-337
- The map's line: F-337 · stays as it is: "the code generator: builtinPrimitive bodies and native wrappers" (owner F-298) · refreshed (was rewritten).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: G-native "the code generator: builtinPrimitive bodies and native wrappers", owner F-298 (claims 1, 2, 3, 4, 5, 6).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: role evidence, fate stays
  - claim 5: role evidence, fate stays
  - claim 6: fate stays
- Its claims, from claims-checker-5.md, word for word:

~~~
## F-337, "The compiled path's class loader loads each helper class of `nativeHelpers/` itself ..."

- Claims:
  1. [property] {the compiled runtime: class loader} The class loader loads each helper class itself; `mustUseSystemLoader` lists `MainWrapper` and no helper.
  2. [property] {the compiled runtime: class loader} So a static of a helper, set by the main, is another copy's; `systemOps.getArgs` and `programArgs` read `MainWrapper.cachedArgs`.
  3. [property] {the compiled runtime: class loader} A helper over the run time's state keeps that state on a class that the loader delegates.
  4. [detail] {the compiled runtime: class loader} Shown by a run that printed `count =  0` over a helper's static and `count =  2` over `MainWrapper.cachedArgs`; `InstantiatingClassloader.java:2969-2991`.
  5. [tests] {the compiled runtime: class loader} `NativeHelperProgramArgsPassedCompiled`, `NativeHelperProgramArgsCompiled`.
  6. [pointer] Detail in `rung-system-natives/REPORT.md`.
- Overlaps:
  - 1-3: none found [mustUseSystemLoader, cachedArgs, system loader]; F-321 ("its `args` names `programArgs` (F-337)" [programArgs]); F-348 names `MainWrapper.java` for start time, another subject.
- Checks: files and tests found; `mustUseSystemLoader` not checked (scout 4). No stale finding.
- Shape: one subject (the compiled runtime: class loader).
- Title: states the loader rule and its consequence; the body serves it.
~~~

### F-106
- The map's line: F-106 · stays as it is: "the code generator: builtinPrimitive bodies and native wrappers" (owner F-298) · defects: R-368 (3) · refreshed (was rewritten).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: G-native "the code generator: builtinPrimitive bodies and native wrappers", owner F-298 (claims 1, 2, 3, 4, 5, 6).
- Defect: claim 3, ledger row 368.
- Group of overlap O18, "Native wrappers": the generated wrapper over the box classes and ForeignJava; with F-298 (in this chunk), F-301 (in this chunk), F-309 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role claim, fate stays
  - claim 3: role claim, fate stays
  - claim 4: role requirement, serves 1, fate stays
  - claim 5: role condition, serves 4, fate stays
  - claim 6: role evidence, serves 1, 2, 3, fate stays
- Its claims, from evidence/claims-harness.md, word for word:

~~~
## F-106, "The native-wrapper generator wraps every public, protected and package method, static or ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-harness.md): F-106 · rewritten in place: "the code generator: builtinPrimitive bodies and native wrappers" (owner F-298) · out: history 6; detail 5 · defects: R-368 (3).
- Now: F-106 · stays as it is: "the code generator: builtinPrimitive bodies and native wrappers" (owner F-298) · defects: R-368 (3) · refreshed (was rewritten).
- Claims:
  - c1 · property · claim · the code generator: builtinPrimitive bodies and native wrappers · The native-wrapper generator wraps every public, protected and package method, static or instance, of a class that `import java` names. → stays
  - c2 · property · claim · the code generator: builtinPrimitive bodies and native wrappers · It skips private methods, constructors, static initializers and every method with a Java `byte`, `short` or array type. → stays
  - c3 · defect · claim · the code generator: builtinPrimitive bodies and native wrappers · A wrapped method with a type that has no Fortress counterpart makes it refuse the whole import (R-368). → stays; description to R-368
  - c4 · property · requirement of c1 · the code generator: builtinPrimitive bodies and native wrappers · So a method of a helper class that a library component names in `import java` needs a signature that maps to Fortress, unless it is private or skipped. → stays
  - c5 · detail · condition of c4 · the code generator: builtinPrimitive bodies and native wrappers · A class that no `import java` names is not bound, as `systemHelper.setFinalStatic` shows. → stays
  - c6 · history · evidence of c1, c2, c3 · the code generator: builtinPrimitive bodies and native wrappers · The refusal of the whole import was observed in a rebuild; the skips are read in `FortressMethodAdapter.visitMethod` and `SignatureParser.unsayable`, and `NativeHelperPrivateUnmappedCompiled` gates the skip of a private method. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-harness.md`, F-106; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: which methods the native-wrapper generator wraps and skips, and its refusal of the whole import (c1 to c3); the body serves it.
~~~

### F-421
- The map's line: F-421 · split: keeps "the library: integer division and division by zero" (owner F-312) · parts: "the library: order on tuples and comparison values" (1) to F-92, copying 7-9; "both paths: the bare Nothing" (4) to F-21, copying 7, 8 · new since 2026-11-24.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: L-tuples "the library: order on tuples and comparison values", owner F-92 (claims 1); L-div "the library: integer division and division by zero", owner F-312 (claims 2, 3, 5, 6, 7, 8, 9); B-nothing "both paths: the bare Nothing", owner F-21 (claims 4).
- A part goes to another entry: claim 1, subject "the library: order on tuples and comparison values", owner F-92, to F-92 (not in this chunk, chunk arrays).
- A part goes to another entry: claim 4, subject "both paths: the bare Nothing", owner F-21, to F-21 (not in this chunk, chunk comprises).
- Group of overlap O102, "Integer division pairs and comparison values": `DIVREM`, `DIVMOD`, `REM`, `MOD` and `DIV` at a zero divisor; `CMP` and `LEXICO`; `Maybe`; with F-312 (in this chunk), F-306 (in this chunk), F-92 (not in this chunk, chunk arrays), F-21 (not in this chunk, chunk comprises).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate move F-92
  - claim 2: role claim, fate stays
  - claim 3: role mechanism, serves 2, fate stays
  - claim 4: role claim, fate move F-21
  - claim 5: role condition, serves 2, fate stays
  - claim 6: role condition, serves 2, fate stays
  - claim 7: role evidence, serves 1, 2, 4, fate stays, copies F-92, F-21
  - claim 8: role evidence, serves 1, 2, 4, fate stays, copies F-92, F-21
  - claim 9: role evidence, serves 2, 3, fate stays, copies F-92
- Its claims, from evidence/claims-arrays.md, word for word:

~~~
## F-421, "The one library's `CMP`, `LEXICO`, `DIVREM`, `DIVMOD` and `isNothing` follow the ..."

- Base: new since 2026-11-24.
- Now: F-421 · split: keeps "the library: integer division and division by zero" (owner F-312) · parts: "the library: order on tuples and comparison values" (1) to F-92, copying 7-9; "both paths: the bare Nothing" (4) to F-21, copying 7, 8 · new since 2026-11-24.
- Claims:
  - c1 · property · claim · the library: order on tuples and comparison values · The one library's `CMP` agrees with `<`, and `LEXICO` at `Unordered` follows the specification's table: a total comparison gives itself, `EqualTo` gives `Unordered`. → moves to F-92
  - c2 · property · claim · the library: integer division and division by zero · `Integral` defines `DIVREM` and `DIVMOD` with their bodies, as the specification gives. → stays
  - c3 · property · mechanism of c2 · the library: integer division and division by zero · `DIVMOD` computes the floor quotient as the truncating quotient stepped down by one where `MOD` and `REM` differ, so it raises `IntegerOverflow` only where the pair does not fit, as at `ZZ32`'s least value `DIVMOD -1`. → stays
  - c4 · property · claim · both paths: the bare Nothing · `Maybe` has the getter `isNothing`, as the specification gives. → moves to F-21
  - c5 · property · condition of c2 · the library: integer division and division by zero · Both pairs throw `DivisionByZero` at a zero divisor, as `DIV` does. → stays
  - c6 · pointer · condition of c2 · the library: integer division and division by zero · The compiler's prelude declares neither pair (P-37). → stays
  - c7 · detail · evidence of c1, c2, c4 · the library: integer division and division by zero · Source: `Library/FortressLibrary.fss`, `Integral`; the specification's `comparison.tex` and `opr-overview.tex` sections. → stays; copied to F-92, F-21
  - c8 · tests · evidence of c1, c2, c4 · the library: integer division and division by zero · Four tests, each part's own: `ExclusionRemainderRungH.fss` and `DivRemDivModWalk.fss`, `LexicoUnorderedWalk.fss`, `MaybeIsNothingWalk.fss`. → stays; copied to F-92, F-21
  - c9 · pointer · evidence of c2, c3 · the library: integer division and division by zero · Detail in `rung-library-numbers-comparisons/REPORT.md` and, for `DIVMOD`'s body, its `SKEPTIC.md`. → stays; copied to F-92
- Overlap:
  - c1: F-92 (`CMP` on tuples gives `Unordered`). Searched `CMP`, `LEXICO`, `Unordered`. c2, c3: F-312 (`REM`, `MOD`), F-306 (`DIV` by zero). Searched `DIVMOD`, `DIVREM`. c4: none found (searched `isNothing`); F-21 holds `Maybe`'s `Nothing`.
- Checks: no finding of 2026-11-24.
- Shape: several subjects. Title: `CMP`, `LEXICO`, `DIVREM`, `DIVMOD` and `isNothing` follow the specification (c1 to c4); one rung's repairs, on three subjects.
- Note: the opening joins five declarations by the rung that repaired them. The entry keeps `DIVREM` and `DIVMOD`, its largest part, beside F-312; `CMP` and `LEXICO` go to F-92, whose subject is then "the library: order on tuples and comparison values"; `isNothing` has no subject of its own and goes to F-21, the entry of `Maybe`'s `Nothing`.
~~~

### F-180
- The map's line: F-180 · rewritten in place: "walk: import java" (owner) · cut: detail 9; property 6 · defects: no row named (1); R-845 (4) · check: cites a thing that is gone · check: see its claims file · refreshed (was split).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: W-java "walk: import java", owner F-180 (claims 1, 2, 3, 4, 5, 7, 8, 9, 10, 11); B-raise "both paths: exceptions that native helpers raise", owner F-336 (claims 6).
- Claims to move out of the entry, by kind: property 6; detail 9.
- Defect: claim 1, ledger row .
- Defect: claim 4, ledger row 845.
- Today's checks: c6 may be stale: F-336 says a helper passes the exception's simple name, which `LibraryNames` maps to the library in use, where c6 has it name a class of the compiled prelude. Cut here; F-336 holds the subject.; cites a thing that is gone or moved.
- Group of overlap O14, "Native exceptions and helper raises": a native's raise that a catch sees, LibraryNames, division by zero; with F-24 (in this chunk), F-299 (in this chunk), F-306 (in this chunk), F-308 (in this chunk), F-312 (in this chunk), F-332 (in this chunk), F-336 (in this chunk), F-353 (not in this chunk, chunk runtime), F-388 (not in this chunk, chunk integers), F-396 (not in this chunk, chunk runtime).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role evidence, serves 1, fate stays
  - claim 3: role condition, serves 1, fate stays
  - claim 4: role condition, serves 1, fate stays
  - claim 5: role requirement, serves 1, fate stays
  - claim 6: role condition, serves 7, fate cut
  - claim 7: role condition, serves 1, fate stays
  - claim 8: role condition, serves 1, fate stays
  - claim 9: role evidence, serves 8, fate cut
  - claim 10: role condition, serves 8, fate stays
  - claim 11: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-spec.md, word for word:

~~~
## F-180, "`import java` is wired on walk through `ForeignComponentWrapper` and `ClosureMaker`, but ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-arrays.md): F-180 · split: keeps "walk: import java" (owner) · parts: "the checker: the types of native helpers" (3) to F-321; "both paths: exceptions that native helpers raise" (6, 7) to F-336 · out: history 2; detail 9 · defects: no row named (1); R-845 (4) · check: cites a thing that is gone.
- Now: F-180 · rewritten in place: "walk: import java" (owner) · cut: detail 9; property 6 · defects: no row named (1); R-845 (4) · check: cites a thing that is gone · check: see its claims file · refreshed (was split).
- Claims:
  - c1 · defect · claim · walk: import java · `import java` is wired on walk through `ForeignComponentWrapper` and `ClosureMaker`, but four gaps stop it and no test uses it. → stays
  - c2 · history · evidence of c1 · walk: import java · In a probe, six Java patches closed the five gaps of the tree then, and a component with two `import java` declarations printed on walk what the compiled path prints. → stays
  - c3 · property · condition of c1 · walk: import java · Gap 1 is closed: in walk's world `NamingCzar.fortressTypeForForeignJavaType` reads a Java type as the one library's (F-298). → stays
  - c4 · defect · condition of c1 · walk: import java · So a component with one such import now stops at gap 3, 'Non-top-level reference to imported …' (R-845). → stays; description to R-845
  - c5 · pointer · requirement of c1 · walk: import java · P-58 chose another way, a `builtinPrimitive` string naming a static helper; its compiled half is built (F-298), and so is walk's (F-299). → stays
  - c6 · property · condition of c7 · both paths: exceptions that native helpers raise · A helper raises a Fortress exception by naming a class of the compiled prelude, which walk has no class for. → cut
  - c7 · property · condition of c1 · walk: import java · Walk's `builtinPrimitive` loader translates the raise (F-299), but through a written `import java` walk ends with a `FortressImplementationError` unless the probe's gap-5 patch is applied. → stays
  - c8 · property · condition of c1 · walk: import java · By reading, a helper whose parameters or results are compiled-path classes, such as `FZZ32Vector`, cannot take walk's values. → stays
  - c9 · detail · evidence of c8 · walk: import java · The probe's closure converts only Java numbers, booleans, strings and `BigInteger`, and the helpers had 50 such parameters or results by one `javap` read. → cut
  - c10 · pointer · condition of c8 · walk: import java · Walk's loader refuses at load a binding whose declared type no Java type carries (F-299). → stays
  - c11 · pointer · evidence of c1 · walk: import java · Detail in `perf-probes/prelude/natives-shape.md`, `natives-binding-probe.md`, `rung-natives-compiled/SKEPTIC.md`. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-arrays.md`, F-180; a claim new at the base names its overlaps in its sentence.
- Checks: cites a thing that is gone or moved; c6 may be stale: F-336 says a helper passes the exception's simple name, which `LibraryNames` maps to the library in use, where c6 has it name a class of the compiled prelude. Cut here; F-336 holds the subject.
- Shape: one subject. Title: `import java` is wired on walk, but four gaps stop it and no test uses it (c1); the body serves it.
- Note: c3 (gap 1 closed) and c7 (gap 5 under a written `import java`) are the state of c1's gaps, so they stay and no longer move to F-321 and F-336. c2, the probe that closed the five gaps, is the evidence of what c1's gaps are and where the patches are. c9's count of 50 was read before a deletion and is cut.
~~~

### F-183
- The map's line: F-183 · rewritten in place: "the compiled runtime: the prelude's vectors" (owner) · defects: R-408 (4); no row named (5) · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: R-vectors "the compiled runtime: the prelude's vectors", owner F-183 (claims 1, 2, 3, 4, 5, 6).
- Defect: claim 4, ledger row 408.
- Defect: claim 5, ledger row .
- Group of overlap O88, "Prelude vectors": ZZ32Vector and StringVector (R-408); with F-129 (not in this chunk, chunk sizes), F-321 (in this chunk), F-353 (not in this chunk, chunk runtime).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role evidence, fate stays
  - claim 4: fate stays
  - claim 5: role condition, fate stays
  - claim 6: fate stays
- Its claims, from claims-arrays.md, word for word:

~~~
## F-183, "The compiled path's only array-like types are `ZZ32Vector` and `StringVector` ..."

- Claims:
  1. [property] {the compiled runtime: prelude vectors} The compiled path's only array-like types are `ZZ32Vector` and `StringVector`, hand-written Java classes declared only in its prelude and absent from the specification.
  2. [property] {the compiled runtime: prelude vectors} Each element access is boxed.
  3. [tests] {the compiled runtime: prelude vectors} No gated test makes or indexes a `ZZ32Vector` at run time; `DefaultRenderRungS` and `Compiled2` use a `StringVector`.
  4. [defect] {the compiled runtime: prelude vectors} Passed to a generic object's constructor, either type fails at load: its descriptor class is `RTTIv` where stamped code asks for `RTTIc` (R-408 for `ZZ32Vector`).
  5. [defect] {the compiled runtime: native helpers} A native helper cannot take a Java array, since the wrapper generator skips such methods.
  6. [pointer] Detail in `compiler-probes/vectors/vectors.md`.
- Overlaps:
  - 1: F-353, F-180, F-321 (`FZZ32Vector`, `FStringVector`) [ZZ32Vector, StringVector]; the skill's `compiler.md:86`.
  - 4: F-129 ("a `ZZ32Vector` passed to a generic constructor fails at load (R-408)") [R-408].
  - 5: F-106 (the wrapper generator skips constructors and others) [import java].
- Checks: declarations and tests found; R-408 NEGATIVE-VERIFIED, agrees (scout 4). No stale finding.
- Shape: one subject (the compiled runtime: prelude vectors), with a helper claim (5).
- Title: states the only array-like types; the body serves it. Under the one library (F-396) the claim that these are the compiled path's only array-like types holds only for the prelude; that scope is not stated, and no check marked it.
~~~

