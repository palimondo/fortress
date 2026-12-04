<!-- The plan of the re-sort's chunk "runtime" (30 entries of FACTS), from the sorting map of 2026-12-02, for its run beside the other chunks on the night of 2026-12-04: its receivers and givers outside the chunk by hand, then the map's lines for each entry by map-lines.py; the clarity workflow's re-sort mode reads it (tools/record-clarity/resort.md). -->

# The plan of the chunk "runtime"

The chunk is the sorting map's "The one library compiled, boxing, forks and transactions" (`explorations/coordinator/sorting-map-2026-12-02/MAP.md`, section 6), 30 entries, tenth in the map's order of application. Tonight, 2026-12-04, the twelve chunks run side by side, so no other chunk's run has written a part into this chunk or into its receivers, and none will before this run ends. Each part that crosses chunks is therefore written once, by the chunk that holds the receiver (`explorations/coordinator/overnight-2026-12-04/briefs/P01-chunk-plans.md`, "The problem"). For this chunk's receivers this rule replaces `resort.md`'s "Entries outside the chunk", "A receiver": the writer does not write them.

Since the map's base, `274357bd3`, the chunk's 30 entries, its three receivers and its four givers changed only in their row citations, written `R-N` now (a word diff of each entry's line), with one exception: F-390's claim 5 cited row 1086 and now cites R-1086 and R-1228, by the ledger's split of 2026-12-02 ("R-1086 split: R-1228 added beside R-1086"). R-1086 keeps the varargs method of a trait or object beside another of its name with as many parameters; R-1228 holds the varargs function with static parameters in the same place. Both are NEGATIVE-VERIFIED, each with its own `XXX` test. Otherwise the map's claims hold as it gives them.

## Receivers: entries outside the chunk that take a claim from it

Do not write these entries. Keep each claim below in its giver of this chunk, in the giver's new line, with its row and its words as they stand. The receiver's own chunk adds the claim to the receiver tonight. Once that chunk has landed, the applier cuts the claim from the giver. In `proposals.md`, give each such claim's place as "kept in F-N for the chunk NAME, which writes it into F-M".

- **F-7**, the owner of "walk: no static checking" (chunk harness), takes F-9's claims 6 and 7. F-9's words: "P-12 has walk run the checker on its own programs after the switch-over, and walk cannot do so as it stands: it runs with type checking and the Scala checker off, the Java checker is gone (`compiler/StaticChecker.java:228-229`)" (claim 6, a defect that names no row), "and it has no case for the `CoercionInvocation` nodes that the checker inserts, by reading (R-833)" (claim 7). F-9's claim 5, the pointer to P-12, stays in F-9. F-9 holds no test or report pointer that serves claims 6 and 7.
- **F-372**, the owner of "the code generator: the classes of traits and objects" (chunk classes), takes F-352's claim 8. F-352's words: the second kind of wall includes "the trait table's search by the prelude's api names (R-942, fixed since; the search stays, and no compiled test reaches it, F-391)". The claim is "the search stays, and no compiled test reaches it (F-391)". R-942 is fixed.
- **F-408**, the owner of "the checker: choice among a call's declarations" (chunk export), takes F-396's claim 14. F-396's words: "A call on `self` in `QQ comprises { Ratio }` takes `Ratio`'s declaration in every JVM (F-408)."

F-352 is merged into F-396 by the map, and its claim 8 leaves for F-372. A merged entry keeps no claim, so tonight F-352 is not yet merged. The writer writes F-352's new line with claim 8 alone, as above, and moves its other claims that stay (2, 7, 9 and 12) into F-396, as the map gives. Once the chunk classes has landed, the applier cuts claim 8 and retires F-352 as merged into F-396 (`merge F-352 into F-396`, with F-396's line unchanged), with the note of where each claim went. This is the reading of the brief's rule that keeps the map's merge; the report names it as a decision.

## Givers: entries outside the chunk that send a claim to it

Add each claim to its taking entry, from the giver's words below, which are its text at the base. The giver keeps the claim: its own chunk, running beside this one, does not cut it, and the applier cuts it once this chunk has landed. F-34 and F-117 stay as they are in the map, but each takes a claim here, so each goes to rewrite.

- **F-301**, the owner of "the code generator: builtinPrimitive bodies and native wrappers" (chunk natives), sends its claims 6 and 7 to F-11, and F-11 copies claim 8. Claims 6 and 7: "Escape analysis then removes every temporary box, a helper's result passed into another helper among them, and one box stays per assignment to a mutable variable per iteration: 16 bytes for a `ZZ32`, 24 for an `RR64`. The library's form and the prelude's allocate the same." Claim 8, the evidence: "Observed once, while the prelude declared them as traits, and not since they are value objects, on one small program, `perf-probes/helper-calls/HelperCalls.fss`, by `javap`, C2's inlining log and the bytes that JFR counted, with no timing, on a machine shared at a load of 20 to 25; no test checks it." F-301's report is `perf-probes/helper-calls/REPORT.md` sections 2 to 5, and F-11 already cites its section 4. F-11 now states the box per assignment with a pointer, "(F-301)"; once F-11 holds the claim, that pointer serves no claim of F-11.
- **F-333**, the owner of "the library: array stores" (chunk natives), sends its claim 4 to F-351. F-333's words: "the compiled `FortressArrayStore`, an `Object[]` whose elements the compiled transaction keys by array and index (`TXReadSlot`, `TXWriteSlot`)". F-351 already names `ArrayStoreJUTest` among its tests, and F-374's claim 7, on the atomic expression, also comes to F-351 within this chunk.
- **F-414** (chunk classes; the owner of its subject is F-372) sends its claim 3 to F-117, and F-117 copies claims 4 and 5. Claim 3, from F-414's opening and body: the compiled path "runs a local `var` of a tuple type": "`var m: (Wide, ZZ32)` holds an assigned tuple and reads it back." Claim 4: "Tests: `compiler_tests/DuplicateExtendsEntry`, `TupleLocalVarCompiled`" (only `TupleLocalVarCompiled` serves claim 3). Claim 5: "Detail: `compile-ladder/rung-codegen-runtime-small-defects/REPORT.md`, "1. What changed, and why"." The map sends claim 3 to F-117, the entry that states the cell's type, not to F-374, the subject's owner, which holds `var` fields.
- **F-181**, the owner of "the code generator: where clauses and contracts in a header" (chunk classes), sends its claim 8 to F-34. F-181's words: the skill's `references/compiler.md`, "What the compiled path cannot compile yet", "gives the refusal and the constructs that the code generator has no case for; an array comprehension has no case either." The claims file sends its description to R-50. R-50 holds array comprehensions under walk, so the writer first checks whether R-50 covers the compiled path (MAP.md, section 8, "Raised by the refresh"). If it does not, the defect goes to a new row (`resort.md`, "Defects and ledger rows").

The claim numbers are the map's (`map.json`, `cross_chunk_parts`). The claims blocks below give each claim's words, and the entry's own text is the source.

## Points that the map left open for this chunk's writer

From the map's section 8 and the map's lines below. The writer settles each by a bounded read before it rewords the claim, as `resort.md` says.

- F-19, "walk makes each block a task": not checked again since 2026-11-24, and no other entry holds it. Its check is "unsettled, to investigate".
- F-11, "No such kernel compiles yet": not checked against F-352, F-358 and F-396, which run a compiled `Array1` loop against the one library.
- F-58: whether the 42 sites still hold. Its check is "unsettled, to investigate".
- F-302 and F-351: each cites a thing that is gone or moved (the checks of 2026-11-24).
- F-390 cites "the six `OneLibraryVarargs*.test`", and the scout found 7 files. Its claims 5 and 6 name rows that no other entry names. Its claim 2 names no row. Its check: a ledger row's status disagrees.
- F-396: still open from the checks and the pilot's findings, "`=` of two lists" (R-1137) and the vector operators' tie to R-643, both beyond their support. Its claims 12 and 13 name rows that no other entry names. Its claims 8 to 10 are gone at the base (R-1101, R-1102 and R-1103 fixed).
- F-109: its finding "false today" is settled at the base (both files are in step 7's list under the one library, and the opening says "against its prelude").
- F-117, claim 2: an arrow-typed mutable variable runs, but no test runs one. F-414's claim 3, a tuple-typed one, comes here with its test.
- F-373, claim 10: the entry says that walk's `catch` of `Exception` takes an exit (R-1040). The skill (`compiler.md`) says that a `catch` of the library's `LabelException` takes it.
- F-373 (R-1041, R-1042) and F-401 (R-1041) name CONTESTED rows without saying so. `resort.md` keeps a contested row's behaviour as a limit, with its row.
- F-418 against R-82: the row's claim, a thread handle with no methods, disagrees with its own notes and with F-418 and F-335 (`Thread`'s methods raise `FailCalled`), as found on 2026-11-30. F-335's claim 6 also names R-82.
- F-352 and F-353: their history and their present halves could not be told apart where the entry gives no date. The refresh judged F-353 claim by claim and F-352's history claims. Both stay merged, F-352 into F-396 and F-353 into F-381.
- F-97's microGPT sentence: its claims file counts it as history. The refresh keeps it as a condition of step 7's list.
- Defects that name no row: F-9 claim 6 (kept in F-9 tonight, above), F-357 claim 1, and F-390 claim 2. Before a writer treats such a sentence as a defect, he checks whether the team built the behaviour on purpose (`remains.md`).
- For the parts that leave F-9 and F-352, no step judged which tests and report pointers go with them (`remains.md`). Neither part takes one tonight, since both stay in their givers.

## The entries

F-9, F-11, F-12, F-19, F-302, F-350, F-351, F-355, F-356, F-357, F-358, F-418, F-34, F-58, F-61, F-86, F-335, F-352, F-353, F-381, F-390, F-396, F-410, F-97, F-109, F-117, F-373, F-374, F-401, F-179.

## The sorting map's lines for these entries

Data from the sorting map, ../../sorting-map-2026-12-02/map.json (MAP.md beside it, sections 3 to 5), and the claims files beside it. For each entry: the map's line, which gives its disposition; the subjects of its claims, each with the entry that owns it; where each part goes; its claims as the claims file numbers them. Each other entry is marked as in this chunk or not.

### F-9
- The map's line: F-9 · split: keeps "the compiled runtime: the one library on the compiled path" (owner F-396) · parts: "walk: no static checking" (6 with 7) to F-7 · defects: R-69 (4); no row named (6); R-833 (7) · refreshed (was rewritten).
- Shape: several subjects. Disposition: split.
- Subjects of its claims: R-one "the compiled runtime: the one library on the compiled path", owner F-396 (claims 1, 2, 3, 4, 5); W-nocheck "walk: no static checking", owner F-7 (claims 6, 7).
- A part goes to another entry: claim 6, subject "walk: no static checking", owner F-7, to F-7 (not in this chunk, chunk harness).
- Defect: claim 4, ledger row 69.
- Defect: claim 6, ledger row .
- Defect: claim 7, ledger row 833.
- Group of overlap O21, "Library selection and the one library compiled": FORTRESS_LIBRARY=one, the fourteen compiled to jars, the departures by row (1098, 1101, 1103, 1137); with F-34 (in this chunk), F-288 (not in this chunk, chunk export), F-293 (not in this chunk, chunk natives), F-296 (not in this chunk, chunk overloading), F-336 (not in this chunk, chunk natives), F-352 (in this chunk), F-353 (in this chunk), F-381 (in this chunk), F-388 (not in this chunk, chunk integers), F-390 (in this chunk), F-396 (in this chunk), F-404 (not in this chunk, chunk harness), F-410 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role mechanism, fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: role claim, fate move F-7
  - claim 7: role condition, fate move F-7
- Its claims, from claims-exec.md, word for word:

~~~
### F-9, "`fortress typecheck` checks a program against the compiler's library ..."

1. Claims
   - C1. `fortress typecheck` checks against `CompilerLibrary.fsi` unless `FORTRESS_LIBRARY=one` selects the one library. Subject: the checker: the command's library. Kind: property.
   - C2. So by default it is no oracle for walk programs. Subject: the checker: the command's library. Kind: property.
   - C3. `Shell.java` calls `useCompilerLibraries()` for the command, which follows the selection (F-381). Subject: the checker: the command's library. Kind: detail.
   - C4. Under the selection, `f(i: Index)` passes the check (R-69). Subject: the checker: the command's library. Kind: defect (R-69).
   - C5. P-12 has walk run the checker on its own programs after the switch-over. Kind: pointer.
   - C6. Walk cannot run the checker as it stands: type checking and the Scala checker are off, and the Java checker is gone (`StaticChecker.java:228-229`). Subject: walk: running the checker. Kind: defect.
   - C7. Walk has no case for the `CoercionInvocation` nodes that the checker inserts, by reading (R-833). Subject: walk: running the checker. Kind: defect (R-833).
2. Overlaps: C1-C3: F-381 [selection, `useCompilerLibraries`], F-289, F-293, F-296, F-352 [`useCompilerLibraries`]; compiler.md:193 (scout). C4: none found (searched "Index", "R-69"). C6: F-7 [checker off under walk]. C7: none found (searched "CoercionInvocation", "R-833").
3. Checks: sound. R-69 and R-833 NEGATIVE-VERIFIED and agree; `StaticChecker.java:228-229` holds the line (scout).
4. Shape: several subjects (the checker: the command's library; walk: running the checker). Title: typecheck reads the compiler's library by default, so no oracle for walk; C5-C7 serve a second question (can walk run the checker).
~~~

### F-11
- The map's line: F-11 · rewritten in place: "the compiled runtime: boxing and the cost of loops" (owner) · defects: R-305 (5) · refreshed.
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: R-box "the compiled runtime: boxing and the cost of loops", owner F-11 (claims 1, 2, 3, 4, 5, 6).
- Defect: claim 5, ledger row 305.
- Group of overlap O1, "Boxing and the cost of compiled loops": the boxing of every number, its 6-7x cost, and what C2 inlines; with F-12 (in this chunk), F-18 (not in this chunk, chunk sizes), F-40 (not in this chunk, chunk sizes), F-301 (not in this chunk, chunk natives), F-302 (in this chunk), F-358 (in this chunk), F-388 (not in this chunk, chunk integers).
- Sent here by the map: claim 6 of F-301 (not in this chunk, chunk natives), subject "the compiled runtime: boxing and the cost of loops", owner F-11.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: role evidence, fate stays
  - claim 5: fate stays
  - claim 6: fate stays
- Its claims, from claims-exec.md, word for word:

~~~
### F-11, "The code generator boxes every number ..."

1. Claims
   - C1. The code generator boxes every number. Subject: the code generator: boxing. Kind: property.
   - C2. Boxing is the main representational cost of microGPT-shaped array code. Subject: the compiled runtime: cost of boxing. Kind: property.
   - C3. So a compiled `RR64` loop holds no `dadd` or `dmul`. Subject: the code generator: boxing. Kind: property.
   - C4. In Java models of three kernels, boxed elements cost 6.3x, 6.5x and 2.6x over `double[]`. Subject: the compiled runtime: cost of boxing. Kind: detail.
   - C5. No such kernel compiles yet: the prelude has no array type (R-305), and arrays come with the one library (P-37). Subject: the code generator: arrays on the compiled path. Kind: defect (R-305).
   - C6. In a hot loop escape analysis removes temporary boxes, one box per assignment to a mutable variable per iteration stays (F-301), while C2's inline depth reaches the constructor chain (F-302). Subject: the compiled runtime: cost of boxing. Kind: pointer.
2. Overlaps: C1, C3: F-18 ["stamping alone keeps every number boxed"], F-12 ["each value is boxed"], skill SKILL.md:94 (scout). C2: F-358 ["boxing explains 6 to 7"], F-356. C5: F-183 [only array-like types `ZZ32Vector`, `StringVector`], F-333, F-352/F-396 [the one library's arrays run compiled]. C6: F-301, F-302 (same text), F-40 [C2].
3. Checks: sound (scout: R-305 agrees; sources ok). Not checked by any source: C5's "no such kernel compiles yet" against F-396/F-358, where a compiled `Array1` loop ran against the one library.
4. Shape: several subjects (the code generator: boxing; the compiled runtime: cost of boxing; the code generator: arrays on the compiled path). Title: boxes every number, the main cost; the body serves it, except C5.
~~~

### F-12
- The map's line: F-12 · stays as it is: "the compiled runtime: boxing and the cost of loops" (owner F-11) · refreshed (was split).
- Shape: several subjects. Disposition: stays.
- Subjects of its claims: R-box "the compiled runtime: boxing and the cost of loops", owner F-11 (claims 1, 2, 3, 4, 5, 6, 7, 8).
- Group of overlap O1, "Boxing and the cost of compiled loops": the boxing of every number, its 6-7x cost, and what C2 inlines; with F-11 (in this chunk), F-18 (not in this chunk, chunk sizes), F-40 (not in this chunk, chunk sizes), F-301 (not in this chunk, chunk natives), F-302 (in this chunk), F-358 (in this chunk), F-388 (not in this chunk, chunk integers).
- Group of overlap O2, "The transaction check on a mutable local": the check at each use of a mutable local in a loop (R-641); with F-40 (not in this chunk, chunk sizes), F-358 (in this chunk), F-374 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role condition, fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: role mechanism, fate stays
  - claim 7: role mechanism, fate stays
  - claim 8: fate stays
- Its claims, from claims-exec.md, word for word:

~~~
### F-12, "On the compiled path, the scalar `RR64` loop `bench1t` ran in 0.74 s ..."

1. Claims
   - C1. `bench1t` ran in 0.74 s compiled, median of three loop-only runs at one thread, in one session. Subject: the compiled runtime: scalar loop timing. Kind: detail.
   - C2. `bench1t` is a 20-million-iteration `seq` loop on a `var acc: RR64`. Kind: detail.
   - C3. Times from different sessions on this machine differ, so compare only times of one session. Subject: the tools: timings on this machine. Kind: property.
   - C4. The `seq` loop becomes the prelude's `countedseqloop`, a recursive split over boxed indices with a closure call per element. Subject: the code generator: seq loop shape. Kind: property.
   - C5. Each value is boxed (F-11). Kind: pointer.
   - C6. A mutable local is a volatile cell whose read and write each call `BaseTask.inATransaction` first. Subject: the compiled runtime: mutable-variable cells. Kind: property.
   - C7. The report counts four allocations per iteration, an interface call to the native wrapper and casts. Subject: the compiled runtime: scalar loop timing. Kind: detail.
   - C8. No share of the 0.74 s is measured. Subject: the compiled runtime: scalar loop timing. Kind: property.
2. Overlaps: C3: none in FACTS (searched "different sessions", "one session"); the fortress-repo `records.md` timing rule says it. C4: none found (searched "countedseqloop", "seq("). C6: F-40 ["a transaction check on each read and write of a local"], F-374 [`var` field cell, `inATransaction`], F-358 ["the transaction check and the box on the accumulator", R-641]; compiler.md:103 (scout).
3. Checks: sound (scout: sources ok; names no test or row).
4. Shape: several subjects (scalar loop timing; seq loop shape; mutable-variable cells). Title: the 0.74 s and the three costs; the body serves it, but C6 is a general property of every mutable local.
~~~

### F-19
- The map's line: F-19 · split: keeps "the specification: implicit parallelism" (owner) · parts: "the code generator: forking and the range grain" (4, 5, 7 with 6, 8-11) to F-350 · defects: R-982, R-987 (6) · check: unsettled, to investigate · refreshed (was rewritten).
- Shape: several subjects. Disposition: split.
- Subjects of its claims: S-par "the specification: implicit parallelism", owner F-19 (claims 1, 2, 3, 12, 13); G-forks "the code generator: forking and the range grain", owner F-350 (claims 4, 5, 6, 7, 8, 9, 10, 11).
- A part goes to another entry: claims 4, 5, 7, subject "the code generator: forking and the range grain", owner F-350, to F-350 (in this chunk).
- Defect: claim 6, ledger rows 982, 987.
- Today's checks: unsettled, to investigate.
- Group of overlap O3, "Forking and the range grain": the fork and join points and the grain of 16; with F-350 (in this chunk), F-356 (in this chunk).
- Group of overlap O96, "Spawned threads and their exceptions": a spawned thread under walk, `Thread`'s methods on the compiled path, and R-82; with F-418 (in this chunk), F-335 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role condition, serves 1, fate stays
  - claim 3: role condition, serves 1, fate stays
  - claim 4: role claim, fate move F-350
  - claim 5: role claim, fate move F-350
  - claim 6: role condition, serves 5, fate move F-350
  - claim 7: role claim, fate move F-350
  - claim 8: role condition, serves 7, fate move F-350
  - claim 9: role condition, serves 7, fate move F-350
  - claim 10: role condition, serves 7, fate move F-350
  - claim 11: role mechanism, serves 7, fate move F-350
  - claim 12: role requirement, serves 1, fate stays
  - claim 13: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-exec.md, word for word:

~~~
## F-19, "By the specification, the iterations of a `for` loop, the elements of a tuple, and the ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-exec.md): F-19 · rewritten in place: "the code generator: forking and the range grain" (owner F-350) · out: detail 13 · defects: R-982, R-987 (6) · check: unsettled.
- Now: F-19 · split: keeps "the specification: implicit parallelism" (owner) · parts: "the code generator: forking and the range grain" (4, 5, 7 with 6, 8-11) to F-350 · defects: R-982, R-987 (6) · check: unsettled, to investigate · refreshed (was rewritten).
- Claims:
  - c1 · property · claim · the specification: implicit parallelism · By the specification, `for` iterations, tuple elements and call or operator arguments may run in parallel, and a program must assume they do. → stays
  - c2 · property · condition of c1 · the specification: implicit parallelism · A `for` loop is sequential only if every generator is `seq` or `sequential`. → stays
  - c3 · property · condition of c1 · the specification: implicit parallelism · An implementation may also run them one after another, so a program cannot count on parallel runs. → stays
  - c4 · property · claim · the code generator: forking and the range grain · Walk starts a task for tuple elements and arguments only where `TupleTask.worthSpawning` judges it worth it. → moves to F-350
  - c5 · property · claim · the code generator: forking and the range grain · Compiled, arguments of function and dotted calls fork where `ParallelismAnalyzer` marked the argument tuple (joins: F-350). → moves to F-350
  - c6 · defect · condition of c5 · the code generator: forking and the range grain · The analyzer counts no call in the prelude's files (R-982) or of a function declared later in the file (R-987). → moves to F-350; description to R-982, R-987
  - c7 · property · claim · the code generator: forking and the range grain · A `for` over a range without `seq` runs by splitting the range into `also do` blocks. → moves to F-350
  - c8 · property · condition of c7 · the code generator: forking and the range grain · Under walk every such block is a task. → moves to F-350
  - c9 · property · condition of c7 · the code generator: forking and the range grain · Walk's library splits a `ZZ32` range into chunks of at most 16, and a strided range down to single elements. → moves to F-350
  - c10 · property · condition of c7 · the code generator: forking and the range grain · Compiled, the first block runs in place, others fork where `BaseTask.forkIfProfitable` judges; the prelude's `parloop` splits down to `FORTRESS_LOOP_CHUNK`, 1 by default. → moves to F-350
  - c11 · pointer · mechanism of c7 · the code generator: forking and the range grain · `FORTRESS_THREADS` sizes the pool. → moves to F-350
  - c12 · property · requirement of c1 · the specification: implicit parallelism · By grep, no program under `explorations/` writes `spawn` or `also do`; the revival's tests write both. → stays
  - c13 · detail · evidence of c1 · the specification: implicit parallelism · Sources: four `.tex` passages. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-exec.md`, F-19; a claim new at the base names its overlaps in its sentence.
- Checks: unsettled, to investigate
- Shape: several subjects. Title: the specification's implicit parallelism (c1); the body's c4 to c11 state how each path forks, which is F-350's subject, not a condition of the specification's rule.
- Verdict on the seven: split. The specification's rule (c1 to c3, its sources c13 and what it means for the programs, c12) stays as the owner of a new subject, "the specification: implicit parallelism"; how each path forks and splits a range (c4 to c11) is a claim of its own on "the code generator: forking and the range grain" and moves to its owner F-350, with its R-982 and R-987
~~~

### F-302
- The map's line: F-302 · rewritten in place: "the compiled runtime: boxing and the cost of loops" (owner F-11) · check: cites a thing that is gone · refreshed.
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: R-box "the compiled runtime: boxing and the cost of loops", owner F-11 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9).
- Today's checks: cites a thing that is gone or moved.
- Group of overlap O1, "Boxing and the cost of compiled loops": the boxing of every number, its 6-7x cost, and what C2 inlines; with F-11 (in this chunk), F-12 (in this chunk), F-18 (not in this chunk, chunk sizes), F-40 (not in this chunk, chunk sizes), F-301 (not in this chunk, chunk natives), F-358 (in this chunk), F-388 (not in this chunk, chunk integers).
- Group of overlap O85, "The number types as value objects": the payload classes, the merger of the five types; with F-75 (not in this chunk, chunk overloading), F-131 (not in this chunk, chunk integers), F-136 (not in this chunk, chunk sizes), F-301 (not in this chunk, chunk natives), F-353 (in this chunk), F-359 (not in this chunk, chunk integers), F-361 (not in this chunk, chunk integers), F-375 (not in this chunk, chunk overloading), F-379 (not in this chunk, chunk integers), F-382 (not in this chunk, chunk sizes), F-388 (not in this chunk, chunk integers), F-395 (not in this chunk, chunk natives), F-396 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: fate stays
  - claim 3: role mechanism, fate stays
  - claim 4: role evidence, fate stays
  - claim 5: role evidence, fate stays
  - claim 6: fate stays
  - claim 7: fate stays
  - claim 8: fate stays
  - claim 9: role evidence, fate stays
- Its claims, from claims-exec.md, word for word:

~~~
### F-302, "In those loops C2 inlines down to depth 12 from the loop ..."

1. Claims
   - C1. In those loops C2 inlined down to depth 12, against 16 by default. Subject: the compiled runtime: C2 inline depth. Kind: detail.
   - C2. A temporary box whose constructor chain passes the limit is no longer removed. Subject: the compiled runtime: C2 inline depth. Kind: property.
   - C3. At `MaxInlineLevel=15` a frame at depth d inlines when d is at most 16. Kind: detail.
   - C4. With numbers as traits, `+` reached `Object.<init>` at depth 12, a top-level binding at 10. Kind: history.
   - C5. With the limit at 8, a loop of two nested helper calls rose from 33 to 96 bytes per iteration. Kind: detail.
   - C6. So an operator called from more than 4 further inlined frames keeps its temporary boxes. Subject: the compiled runtime: C2 inline depth. Kind: property.
   - C7. A springboard extends its trait's first `extends` entry's springboard. Subject: the code generator: springboards. Kind: property.
   - C8. The prelude's box is now its value object's class over `FZZ32`, which extends no springboard, so the chain no longer follows `extends`. Subject: the compiled runtime: number boxes. Kind: property.
   - C9. The value-object form's depth is not measured; observed once. Subject: the compiled runtime: C2 inline depth. Kind: plan.
2. Overlaps: C2, C6: F-11 ["as long as C2's inline depth reaches each box's constructor chain"]. Searched "MaxInlineLevel": only F-302. C7: F-301 [springboard], none else. C8: F-388 [value objects over payload classes], F-301, F-353, F-390, F-129, F-359, F-180 [`FZZ32`].
3. Checks: cites a thing that is gone or moved: `CodeGen.java:6047-6054` now holds `emitErasedClassFor`; the springboard class is built from `:6092` (stale; scout). `FZZ32.java:22` agrees.
4. Shape: several subjects (C2 inline depth; springboards; number boxes), much history. Title: inline depth 12 of 16, and over-limit boxes stay; C7-C8 serve another question.
~~~

### F-350
- The map's line: F-350 · rewritten in place: "the code generator: forking and the range grain" (owner) · defects: R-982 (4).
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: G-forks "the code generator: forking and the range grain", owner F-350 (claims 1, 2, 3, 4, 5, 6, 7, 8).
- Defect: claim 4, ledger row 982.
- Group of overlap O3, "Forking and the range grain": the fork and join points and the grain of 16; with F-19 (in this chunk), F-356 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: fate stays
  - claim 8: role evidence, fate stays
- Its claims, from claims-exec.md, word for word:

~~~
### F-350, "On the compiled path the arms of a parallel `do`, the elements of a tuple ... fork through one method ..."

1. Claims
   - C1. On the compiled path do-arms, tuple elements, operands and call arguments fork through `CodeGen.genParallelExprs`, which joins every forked arm before an exception leaves. Subject: the code generator: forking. Kind: property.
   - C2. Arguments fork where `ParallelismAnalyzer` marked the argument tuple. Subject: the code generator: forking. Kind: property.
   - C3. The exception that leaves is the first arm's in order; an unforked arm is not run; a `VirtualMachineError` leaves without joins. Subject: the code generator: forking. Kind: property.
   - C4. The analyzer marks no call in the prelude's files, so the prelude's reductions run in sequence (R-982). Subject: the code generator: forking. Kind: defect (R-982).
   - C5. The one library's parallel `ZZ32` range splits only a range of more than `grainSize`, 16. Subject: the library: range splitting. Kind: property.
   - C6. So compiled against the one library a reduction over more than 16 elements forks its halves. Subject: the library: range splitting. Kind: property.
   - C7. By reading, microGPT's vectors are 16, 16, 4 and 4 wide, so a reduction over one forks nothing on either path. Subject: the repository: microGPT widths. Kind: property.
   - C8. Tests: `AlsoArmThrowsJoinsCompiled`, `CallArgumentsForkCompiled`, `ParRangeGrainWalk`. Kind: tests.
2. Overlaps: C1-C4: F-19 [arguments fork, joins, R-982]; skill compiler.md:140 (scout). C5-C6: F-19 [chunks of at most 16], F-356 [range stops its split at 16, P-175]. C7: none found (searched "16, 16, 4", "MicroGptFlat.fss:17").
3. Checks: sound (scout: `BaseTask.java:113-131`, `RangeInternals.fss:20` agree; tests found; R-982 agrees).
4. Shape: several subjects (forking; range splitting; microGPT widths). Title: one forking method that joins; the body serves it, C5-C7 answer another question.
~~~

### F-351
- The map's line: F-351 · rewritten in place: "the compiled runtime: transactions and atomic expressions" (owner) · defects: R-984 (7) · check: cites a thing that is gone · refreshed (was split).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: R-tx "the compiled runtime: transactions and atomic expressions", owner F-351 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9).
- Defect: claim 7, ledger row 984.
- Today's checks: cites a thing that is gone or moved.
- Group of overlap O19, "Exits and transactions": an exit out of an atomic block (R-1041, R-322); with F-373 (in this chunk), F-374 (in this chunk), F-401 (in this chunk).
- Sent here by the map: claim 4 of F-333 (not in this chunk, chunk natives), subject "the compiled runtime: transactions and atomic expressions", owner F-351.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: role mechanism, fate stays
  - claim 7: fate stays
  - claim 8: role mechanism, fate stays
  - claim 9: role evidence, fate stays
- Its claims, from claims-exec.md, word for word:

~~~
### F-351, "A compiled transaction validates itself and every ancestor ..."

1. Claims
   - C1. A compiled transaction validates itself and every ancestor, and an abort restarts the block whose transaction it names. Subject: the compiled runtime: transactions. Kind: property.
   - C2. A transaction records no read of its own write, an ancestor's write with that write, a committed value with that value, an empty array element with a mark. Subject: the compiled runtime: transactions. Kind: property.
   - C3. Validation runs at a read after the global lock moved and at a commit that missed the lock. Subject: the compiled runtime: transactions. Kind: property.
   - C4. The block's handler ends the transaction, restarts it for an abort naming it or none, commits on a `LabelExit` and throws it on (F-401), and throws all else after handing reads to the parent. Subject: the compiled runtime: transactions. Kind: property.
   - C5. A nested commit hands its parent its reads and writes. Subject: the compiled runtime: transactions. Kind: property.
   - C6. The exception-table entry of a block or `try` follows its body, so a nested one is taken first. Subject: the code generator: exception tables. Kind: property.
   - C7. A nested block sees a plain write by another thread that runs its outer block (R-984). Subject: the compiled runtime: transactions. Kind: defect (R-984).
   - C8. Source lines in `Transaction.java`, `BaseTask.java`, `CodeGen.java`. Kind: detail.
   - C9. Nine tests. Kind: tests.
2. Overlaps: C1-C5: none found for validation (searched "validates", "Transaction.java"). C4: F-401 [exit commits the block's transaction, `leaveTransaction`], F-373 [`LabelExit`]. C6: none found (searched "exception-table"). C7: none found (searched "R-984"). F-374 [atomic expression is its body in an atomic block] touches the subject.
3. Checks: cites a thing that is gone or moved: `CodeGen.java:2148-2180` (`forAtomicBlock` now `:2142`/`:2155`), `forTry` now `:2485`, `ArrayStoreJUTest` not under `tests/` (stale; scout). Rest sound (R-984 agrees).
4. Shape: one subject (transactions) with C6 beside it. Title matches; the body serves it.
~~~

### F-355
- The map's line: F-355 · stays as it is: "the model program: the Java baseline and the weight reader" (owner) · refreshed (was rewritten).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: M-java "the model program: the Java baseline and the weight reader", owner F-355 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9).
- Group of overlap O20, "The Java baseline": the pure-Java microGPT, its widths and its weight reader; with F-356 (in this chunk), F-357 (in this chunk), F-358 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role claim, fate stays
  - claim 3: fate stays
  - claim 4: role evidence, fate stays
  - claim 5: fate stays
  - claim 6: role claim, fate stays
  - claim 7: fate stays
  - claim 8: fate stays
  - claim 9: role evidence, fate stays
- Its claims, from claims-exec.md, word for word:

~~~
### F-355, "The pure-Java microGPT that P-7 names as the baseline is in `java-baseline/` ..."

1. Claims
   - C1. The pure-Java microGPT baseline that P-7 names is in `java-baseline/`. Subject: the repository: Java baseline of microGPT. Kind: property.
   - C2. One step at batch 1 takes about 0.10 ms without Adam, 0.113 ms with it. Subject: the repository: Java baseline of microGPT. Kind: detail.
   - C3. It is the flat program line for line in `double[]` and plain loops on one thread, and passes the 7 quick and 40 full checks. Subject: the repository: Java baseline of microGPT. Kind: property.
   - C4. Measured once on a shared 4-CPU machine with JDK 25: fork medians, cold-process times. Kind: detail.
   - C5. It is careful scalar Java, not the fastest: HotSpot vectorises no matrix product, and the Vector API gives 75 µs. Subject: the repository: Java baseline of microGPT. Kind: property.
   - C6. In one session, a step took 0.20 ms in NumPy, 13 ms under dzaima/APL, 132 ms in pure Python. Kind: detail.
   - C7. So a compiled Fortress step is measured against about 0.1 ms, and pure Python is about 1,200 times slower. Subject: the repository: Java baseline of microGPT. Kind: property.
   - C8. Only a sum of more than 16 terms is added in another order than the library's. Subject: the repository: Java baseline of microGPT. Kind: property.
   - C9. No test checks the timings; commands `run.sh` and `run.sh bench`. Kind: detail.
2. Overlaps: C1-C8: F-356, F-357, F-358 [`java-baseline`]; none else (searched "java-baseline", "0.113", "P-7": the other P-7 entries cite the decision on other subjects).
3. Checks: sound (scout: sources and `run.sh` found).
4. Shape: one subject (Java baseline). Title: the baseline's place and its step time; the body serves it.
~~~

### F-356
- The map's line: F-356 · stays as it is: "the code generator: forking and the range grain" (owner F-350) · refreshed (was rewritten).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: G-forks "the code generator: forking and the range grain", owner F-350 (claims 1, 2, 3, 4, 5, 6, 7).
- Group of overlap O3, "Forking and the range grain": the fork and join points and the grain of 16; with F-19 (in this chunk), F-350 (in this chunk).
- Group of overlap O20, "The Java baseline": the pure-Java microGPT, its widths and its weight reader; with F-355 (in this chunk), F-357 (in this chunk), F-358 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role claim, fate stays
  - claim 3: role condition, serves 1, fate stays
  - claim 4: role requirement, serves 1, fate stays
  - claim 5: role condition, serves 6, fate stays
  - claim 6: role requirement, serves 1, fate stays
  - claim 7: role evidence, serves 1, 2, fate stays
- Its claims, from evidence/claims-exec.md, word for word:

~~~
## F-356, "In the fork/join shape that the library and the compiled runtime give parallel work, a ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-exec.md): F-356 · rewritten in place: "the code generator: forking and the range grain" (owner F-350) · out: detail 2, 5, 7.
- Now: F-356 · stays as it is: "the code generator: forking and the range grain" (owner F-350) · refreshed (was rewritten).
- Claims:
  - c1 · property · claim · the code generator: forking and the range grain · In the library's fork/join shape, a Java model of microGPT's step with unboxed arrays runs 19 to 80 times slower than plain loops at the library's grains. → stays
  - c2 · detail · claim · the code generator: forking and the range grain · With the matrix product stopped at blocks of 16, it runs 1.4 to 4.8 times slower. → stays
  - c3 · property · condition of c1 · the code generator: forking and the range grain · The range stops its split at 16 (P-175), and the matrix product splits to single elements. → stays
  - c4 · property · requirement of c1 · the code generator: forking and the range grain · The model's times are a floor for compiled Fortress with this structure. → stays
  - c5 · detail · condition of c6 · the code generator: forking and the range grain · Per-thread counts: 19 to 32 times on one thread, 55 on two, 80 on four; gains only at large products and dot products. → stays
  - c6 · property · requirement of c1 · the code generator: forking and the range grain · So at microGPT's sizes the library's parallel shape costs time at any thread count, and the product's missing grain is the largest part. → stays
  - c7 · detail · evidence of c1, c2 · the code generator: forking and the range grain · Measured once; commands `run.sh steps`, `kernels`, `scale`. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-exec.md`, F-356; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: the Java model's fork/join cost at microGPT's sizes, at both grains (c1, c2); the body serves it.
~~~

### F-357
- The map's line: F-357 · rewritten in place: "the model program: the Java baseline and the weight reader" (owner F-355) · defects: no row named (1) · refreshed.
- Shape: mostly a defect. Disposition: rewritten.
- Subjects of its claims: M-java "the model program: the Java baseline and the weight reader", owner F-355 (claims 1, 2, 3, 4, 5).
- Defect: claim 1, ledger row .
- Group of overlap O20, "The Java baseline": the pure-Java microGPT, its widths and its weight reader; with F-355 (in this chunk), F-356 (in this chunk), F-358 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role mechanism, fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: role evidence, fate stays
- Its claims, from claims-exec.md, word for word:

~~~
### F-357, "`FlatData.parseFloat`, the flat program's reader of its weight files, is not correctly rounded ..."

1. Claims
   - C1. `FlatData.parseFloat` is not correctly rounded: 699 of 4,192 parameters differ from the nearest double, by up to 2 ulp. Subject: the repository: microGPT weight parser. Kind: defect (no row).
   - C2. It accumulates digits in a double and scales once. Subject: the repository: microGPT weight parser. Kind: detail.
   - C3. So a port must port the parser to start from the same parameters, as the Java baseline does. Subject: the repository: microGPT weight parser. Kind: property.
   - C4. No check depends on it: the loader check uses the same parser. Subject: the repository: microGPT weight parser. Kind: property.
   - C5. Shown on the Java port by `run.sh parse`; no Fortress run. Kind: detail.
2. Overlaps: C1-C4: none found (searched "parseFloat", "FlatData": F-58 names FlatData on another subject).
3. Checks: sound (scout: `FlatData.java:23`, `run.sh parse` found).
4. Shape: one subject, mostly a defect. Title matches.
~~~

### F-358
- The map's line: F-358 · rewritten in place: "the compiled runtime: boxing and the cost of loops" (owner F-11) · defects: R-641 (5) · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: R-box "the compiled runtime: boxing and the cost of loops", owner F-11 (claims 1, 2, 3, 4, 5, 6).
- Defect: claim 5, ledger row 641.
- Group of overlap O1, "Boxing and the cost of compiled loops": the boxing of every number, its 6-7x cost, and what C2 inlines; with F-11 (in this chunk), F-12 (in this chunk), F-18 (not in this chunk, chunk sizes), F-40 (not in this chunk, chunk sizes), F-301 (not in this chunk, chunk natives), F-302 (in this chunk), F-388 (not in this chunk, chunk integers).
- Group of overlap O2, "The transaction check on a mutable local": the check at each use of a mutable local in a loop (R-641); with F-12 (in this chunk), F-40 (not in this chunk, chunk sizes), F-374 (in this chunk).
- Group of overlap O20, "The Java baseline": the pure-Java microGPT, its widths and its weight reader; with F-355 (in this chunk), F-356 (in this chunk), F-357 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role claim, fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
- Its claims, from claims-exec.md, word for word:

~~~
### F-358, "In the scratch tree of F-352, a compiled loop over two `Array1` of 1,000 `RR64` ..."

1. Claims
   - C1. In F-352's scratch tree, a compiled loop over two `Array1` ran about 45 times faster than walk and about 100 times slower than Java. Subject: the compiled runtime: array loop timing. Kind: property.
   - C2. Boxing explains 6 to 7 of that. Subject: the compiled runtime: cost of boxing. Kind: property.
   - C3. The loop's shape and its 1.4 s, 39.8 s, 0.8 s, 36 s, 7.5 ms, 4.4 ms times. Kind: detail.
   - C4. Each is one run at different sessions and loads, warm-up inside, verifier off; an order of magnitude only. Subject: the compiled runtime: array loop timing. Kind: property.
   - C5. The rest has no measured share: the store wrapper's read, the range's closure, the accumulator's transaction check and box (F-12, R-641). Subject: the compiled runtime: array loop timing. Kind: defect (R-641).
   - C6. It says nothing of microGPT's kernels. Subject: the compiled runtime: array loop timing. Kind: property.
2. Overlaps: C1: F-352 [scratch tree], F-396 [one-library program runs]. C2: F-11 [6.3x, 6.5x]. C5: F-12 [the same costs on `bench1t`], F-374 [R-641], F-40 [transaction check].
3. Checks: sound (scout: R-641 NEGATIVE-BOUNDED agrees).
4. Shape: one subject (array loop timing) bounded to one run. Title matches; the body serves it.
~~~

### F-418
- The map's line: F-418 · stays as it is: "walk: spawned threads and their exceptions" (owner) · defects: R-82 (3) · check: see its claims file · new since 2026-11-24.
- Shape: one subject. Disposition: stays.
- Subjects of its claims: W-spawn "walk: spawned threads and their exceptions", owner F-418 (claims 1, 2, 3, 4, 5).
- Defect: claim 3, ledger row 82.
- Today's checks: R-82's claim (a thread handle with no methods) disagrees with its own notes and with c3 (`FailCalled`), as found on 2026-11-30; c3 is sound by F-335..
- Group of overlap O96, "Spawned threads and their exceptions": a spawned thread under walk, `Thread`'s methods on the compiled path, and R-82; with F-335 (in this chunk), F-19 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role mechanism, serves 1, fate stays
  - claim 3: role condition, serves 1, fate stays
  - claim 4: role evidence, serves 1, fate stays
  - claim 5: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-exec.md, word for word:

~~~
## F-418, "Under walk a spawned thread that completes abruptly defers its exception"

- Base: new since 2026-11-24.
- Now: F-418 · stays as it is: "walk: spawned threads and their exceptions" (owner) · defects: R-82 (3) · check: see its claims file · new since 2026-11-24.
- Claims:
  - c1 · property · claim · walk: spawned threads and their exceptions · Under walk a spawned thread that completes abruptly defers its exception: its `ready` answers `true`, its `wait` returns and its `val` throws, as the specification gives. → stays
  - c2 · detail · mechanism of c1 · walk: spawned threads and their exceptions · `SpawnTask.compute` keeps the body's exception and marks the result ready, and `result()` throws it. → stays
  - c3 · defect · condition of c1 · walk: spawned threads and their exceptions · On the compiled path `spawn` does not compile, and `Thread`'s four methods raise `FailCalled` until it does (F-335, R-82). → stays; description to R-82
  - c4 · tests · evidence of c1 · walk: spawned threads and their exceptions · Test `tests/SpawnAbruptCompletionWalk.fss`, which ends at one thread and at four. → stays
  - c5 · pointer · evidence of c1 · walk: spawned threads and their exceptions · Detail in `rung-walk-load-coercion-spawn/REPORT.md`, "What changed and why". → stays
- Overlap:
  - c1: none found (searched `SpawnTask`, "abruptly", "defers"); F-19 states the specification's parallelism, F-335 the compiled `Thread` (c3). c3: F-335 ("`Thread`'s four raise `FailCalled` ... until `spawn` compiles (R-82)").
- Checks: R-82's claim (a thread handle with no methods) disagrees with its own notes and with c3 (`FailCalled`), as found on 2026-11-30; c3 is sound by F-335.
- Shape: one subject. Title: walk's deferral of a spawned thread's exception (c1); the body serves it.
~~~

### F-34
- The map's line: F-34 · stays as it is: "the code generator: what it refuses against the one library" (owner) · refreshed (was split).
- Shape: several subjects. Disposition: stays.
- Subjects of its claims: G-walls "the code generator: what it refuses against the one library", owner F-34 (claims 1, 2, 4, 5, 6, 7); R-one "the compiled runtime: the one library on the compiled path", owner F-396 (claims 3).
- Group of overlap O21, "Library selection and the one library compiled": FORTRESS_LIBRARY=one, the fourteen compiled to jars, the departures by row (1098, 1101, 1103, 1137); with F-9 (in this chunk), F-288 (not in this chunk, chunk export), F-293 (not in this chunk, chunk natives), F-296 (not in this chunk, chunk overloading), F-336 (not in this chunk, chunk natives), F-352 (in this chunk), F-353 (in this chunk), F-381 (in this chunk), F-388 (not in this chunk, chunk integers), F-390 (in this chunk), F-396 (in this chunk), F-404 (not in this chunk, chunk harness), F-410 (in this chunk).
- Group of overlap O65, "Type assumptions": asif at a receiver and an argument; with F-325 (not in this chunk, chunk classes), F-379 (not in this chunk, chunk integers), F-391 (not in this chunk, chunk classes).
- Group of overlap O66, "Bytecode verification": verify errors under the one library; with F-352 (in this chunk), F-378 (not in this chunk, chunk classes), F-390 (in this chunk), F-393 (not in this chunk, chunk classes), F-396 (in this chunk), F-409 (not in this chunk, chunk classes).
- Sent here by the map: claim 8 of F-181 (not in this chunk, chunk classes), subject "the code generator: what it refuses against the one library", owner F-34.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role evidence, fate stays
  - claim 3: role evidence, fate stays
  - claim 4: role condition, fate stays
  - claim 5: role condition, fate stays
  - claim 6: fate stays
  - claim 7: role evidence, fate stays
- Its claims, from claims-checker-1.md, word for word:

~~~
## F-34 "Against the interpreter's library, the code generator refuses none"

Claims:
1. Against the interpreter's library, the code generator refuses none of the declarations of the fourteen components that the distance checks. *the code generator: the fourteen components* | property
2. The measure counted 0 refused and 754 emitted on `f3439cf7ce` without its patch, as on `285efad802` with it. *the code generator: the fourteen components* | detail
3. `OneLibraryComponents.test`, run first in the onelibrary track of every gate, compiles the fourteen to jars, so a refused declaration turns the gate red. *the harness and the gate: one-library tests* | tests
4. The measure's script skips dispatch methods and so does not reach `String`'s two calls with a type assumption; `String`'s real compile ends clean and both call the `(String, String)` body. *the code generator: type assumptions* | property
5. A declaration counts at its first wall. *the tools: codegen measure* | detail
6. The script runs no class it emits, so it cannot see a load or verifier failure, such as R-1137's. *the tools: codegen measure* | property (with defect R-1137)
7. Measured once on each code; the command and that its patch no longer applies whole. *the tools: codegen measure* | detail

Overlap:
- 1: F-396 ("OneLibraryComponents", the one library compiles to jars); F-288 (the fourteen closed under import, the checker finds no error). Searched "OneLibraryComponents", "fourteen".
- 4: F-325 (code generator compiles type assumptions; F-34 points to it). Searched "type assumption".
- 6: F-396 (R-1137 stands between the jars and a run). Searched "R-1137".

Checks: `OneLibraryComponents.test`, `OneLibraryJUTest.java:44`, `String.fss:67`, `:69`, the measure script: sound (S1). R-1137 NEGATIVE-VERIFIED, agrees (S1). Counts not re-measured. No SC finding.

Shape: several subjects (the code generator: the fourteen components; the tools: codegen measure). Title: the code generator refuses none of the fourteen and a gate test compiles them; the body serves it, with the measure's limits as detail.
~~~

### F-58
- The map's line: F-58 · rewritten in place: "the model program: under the compiled checker" (owner) · cut: detail 4; history 8 · check: unsettled, to investigate · refreshed.
- Shape: mostly history or plan. Disposition: rewritten.
- Subjects of its claims: M-checker "the model program: under the compiled checker", owner F-58 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9).
- Claims to move out of the entry, by kind: detail 4; history 8.
- Today's checks: unsettled, to investigate.
- Group of overlap O33, "A numeral at a call": the declaration that a numeral's coercion reaches (R-528); with F-57 (not in this chunk, chunk numerals), F-139 (not in this chunk, chunk integers), F-341 (not in this chunk, chunk numerals), F-342 (not in this chunk, chunk numerals), F-349 (not in this chunk, chunk numerals), F-366 (not in this chunk, chunk numerals).
- Group of overlap O36, "Reductions' static arguments and identities": SUM's identity from its static argument, the written arguments, the casts at the fallbacks; with F-57 (not in this chunk, chunk numerals), F-59 (not in this chunk, chunk inference), F-60 (not in this chunk, chunk inference), F-81 (not in this chunk, chunk arrays), F-85 (not in this chunk, chunk inference), F-144 (not in this chunk, chunk inference), F-159 (not in this chunk, chunk arrays), F-220 (not in this chunk, chunk inference), F-221 (not in this chunk, chunk inference), F-228 (not in this chunk, chunk inference), F-229 (not in this chunk, chunk arrays), F-264 (not in this chunk, chunk arrays), F-285 (not in this chunk, chunk inference), F-364 (not in this chunk, chunk inference).
- Group of overlap O83, "Tuples": tuple bindings, tuple parameters, arrays of rank 2 and 3 (R-1054, R-1056); with F-89 (not in this chunk, chunk arrays), F-91 (not in this chunk, chunk arrays), F-291 (not in this chunk, chunk overloading), F-369 (not in this chunk, chunk classes), F-378 (not in this chunk, chunk classes), F-393 (not in this chunk, chunk classes), F-398 (not in this chunk, chunk classes).
- Group of overlap O86, "The sum sign at the model's lines": microGPT's sum lines; with F-59 (not in this chunk, chunk inference), F-362 (not in this chunk, chunk classes).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role condition, fate stays
  - claim 3: role evidence, fate stays
  - claim 4: role evidence, fate cut
  - claim 5: role condition, fate stays
  - claim 6: fate stays
  - claim 7: role condition, fate stays
  - claim 8: role history, fate cut
  - claim 9: role evidence, fate stays
- Its claims, from claims-checker-1.md, word for word:

~~~
## F-58 "Under the compiled checker against today's one library, microGPT's flat program, C4, has 42 distinct error sites"

Claims:
1. On `c0c35b4f9e`, C4 has 42 distinct checker error sites of its own (31, 3, 8, 0 by file), each a floor. *the checker: microGPT's error sites* | detail (a count from one measurement)
2. 23 of them are the index bound that the helpers do not write (P-156). *the checker: microGPT's error sites* | detail
3. The model's four later diffs add and remove no site. *the checker: microGPT's error sites* | history
4. `MicroGptFlat`'s 8 are at the lines listed. *the checker: microGPT's error sites* | detail
5. Numeral powers, `1.0 s`, `matShape`'s `if` and line 38's sum are no sites. *the checker: microGPT's error sites* | detail (pointers F-366, F-364)
6. The checker reports nothing after line 52 of `step`, though it refuses `^T` on unsized arrays in a small program, so each count is a floor. *the checker: microGPT's error sites* | property
7. The APL program held 54 sites on `832f7d0d91`; none counted since. *the checker: microGPT's error sites* | history
8. In a scratch tree before batch 32, the compile command reported 17, 15 of them the model's unsized arrays (P-87). *the checker: microGPT's error sites* | history
9. Measured once; no test; the command. *the checker: microGPT's error sites* | detail

Overlap:
- 6: none found. Searched "42 distinct", "floor", "FlatArrays" (F-61, F-156, F-362 name the file for other points).

Checks: the command and the model's files found; counts not re-measured (S1). Whether the 42 sites, 23 the index bound, still hold after four library commits: unsettled (SC, F-58). `sources.md:1305` cites F-58 for `1.0 s`, should cite F-366 (SC, skill sentences).

Shape: mostly detail and history of one measurement (the checker: microGPT's error sites). Title: C4's 42 sites, a floor; the body serves it, with line lists that belong in the report.
~~~

### F-61
- The map's line: F-61 · rewritten in place: "the repository: the steps to the switch-over" (owner) · cut: history 1, 4; plan 2 · refreshed.
- Shape: mostly history or plan. Disposition: rewritten.
- Subjects of its claims: P-switch "the repository: the steps to the switch-over", owner F-61 (claims 1, 2, 3, 4, 6); H-values "the gate: the values of the checker count and the distance", owner F-53 (claims 5).
- Claims to move out of the entry, by kind: history 1, 4; plan 2.
- Group of overlap O28, "The checker count and the distance": the values at the last gate, the fourteen against the twelve, how the stages run; with F-42 (not in this chunk, chunk export), F-43 (not in this chunk, chunk export), F-53 (not in this chunk, chunk export), F-54 (not in this chunk, chunk export), F-66 (not in this chunk, chunk export), F-111 (not in this chunk, chunk export), F-245 (not in this chunk, chunk overloading), F-281 (not in this chunk, chunk overloading), F-285 (not in this chunk, chunk inference), F-287 (not in this chunk, chunk export), F-288 (not in this chunk, chunk export), F-289 (not in this chunk, chunk export), F-290 (not in this chunk, chunk export), F-295 (not in this chunk, chunk export), F-296 (not in this chunk, chunk overloading).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role history, fate cut
  - claim 2: role history, fate cut
  - claim 3: fate stays
  - claim 4: role history, fate cut
  - claim 5: fate stays
  - claim 6: fate stays
- Its claims, from claims-checker-1.md, word for word:

~~~
## F-61 "`perf-probes/prelude/REPORT.md` named three steps"

Claims:
1. A report named three steps to make the interpreter's library the compiler's: sizes in the checker, the tower's errors, the natives. *the repository: switch-over steps* | history
2. The first two are done. *the repository: switch-over steps* | plan
3. The steps point to F-67, F-131, F-32. *the repository: switch-over steps* | pointer
4. The report's run stopped in the library's apis. *the repository: switch-over steps* | history
5. The component's errors since are the distance, 0 since climb batch 22. *the harness and the gate: checker count and distance* | pointer (F-53)
6. No minimal `Array` or `Vector` added to the prelude can serve C4's `FlatArrays`, which would need about 1,000 lines of the library. *the compiled runtime: prelude* | property

Overlap:
- 5: F-53, F-245 ("0 since climb batch 22"). Searched "0 since", "distance".
- 6: F-11 (the prelude has no array type, R-305). Searched "shim", "NativeArray.fss", "FlatArrays".

Checks: the files cited found (S1). No SC finding. The curator's quoted question is in the history (S1, "Curator").

Shape: mostly history or plan. Title: a report's three steps, two done; claim 6 is a separate property that does not serve the title.
~~~

### F-86
- The map's line: F-86 · rewritten in place: "the code generator: varargs" (owner F-390) · defects: R-604 (3).
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: G-varargs "the code generator: varargs", owner F-390 (claims 1, 2, 3, 4, 5).
- Defect: claim 3, ledger row 604.
- Group of overlap O41, "Varargs": ImmutableArray[\T, ZZ32\] on both sides (R-624); with F-315 (not in this chunk, chunk sizes), F-320 (not in this chunk, chunk classes), F-352 (in this chunk), F-390 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: role evidence, fate stays
- Its claims, from claims-checker-2.md, word for word:

~~~
## F-86 "The compiled checker types a varargs parameter as the team's `ImmutableArray[\T, ZZ32\]`"

Claims:
1. The checker types a varargs parameter as `ImmutableArray[\T, ZZ32\]`, and applies a varargs declaration by the specification's expansion rule. *the checker: varargs* | property
2. Over the interpreter's library a body uses the parameter as that array. *the checker: varargs* | property
3. The prelude declares no `ImmutableArray`, so under it the checker refuses each use (R-604) and the code generator refuses the declaration, "Can't compile VarArgs yet". *the code generator: varargs* | defect (R-604)
4. Under the one library the code generator compiles it (F-390). *the code generator: varargs* | pointer
5. `Varargs*`, `XXXVarargs*`. *the checker: varargs* | tests

Overlap:
- 1: F-390 (the code generator passes one `ImmutableArray[\T, ZZ32\]`, by the expansion rule). Searched "ImmutableArray[\T, ZZ32\]", "Varargs".
- 3: F-390 ("against the compiler's prelude ... it refuses the declaration"), F-320. Searched "R-604", "Can't compile VarArgs".

Checks: tests found; R-604 NEGATIVE-VERIFIED, agrees (S2). No SC finding.

Shape: several subjects (the checker: varargs; the code generator: varargs). Title: the checker's varargs typing; claims 3 and 4 repeat F-390.
~~~

### F-335
- The map's line: F-335 · rewritten in place: "the compiled runtime: transactions and atomic expressions" (owner F-351) · defects: R-82 (6) · refreshed (was split).
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: R-tx "the compiled runtime: transactions and atomic expressions", owner F-351 (claims 1, 2, 3, 4, 5, 6, 7, 9); W-natives "walk: loading native helpers and its own operations", owner F-299 (claims 8).
- Defect: claim 6, ledger row 82.
- Group of overlap O22, "Native bindings and their counts": the 401 live bindings, the 373 that name a helper, each family's count, and that each keeps the glue's values; with F-32 (not in this chunk, chunk natives), F-298 (not in this chunk, chunk natives), F-299 (not in this chunk, chunk natives), F-303 (not in this chunk, chunk natives), F-306 (not in this chunk, chunk natives), F-307 (not in this chunk, chunk natives), F-308 (not in this chunk, chunk natives), F-310 (not in this chunk, chunk natives), F-311 (not in this chunk, chunk natives), F-312 (not in this chunk, chunk natives), F-313 (not in this chunk, chunk integers), F-314 (not in this chunk, chunk natives), F-323 (not in this chunk, chunk natives), F-327 (not in this chunk, chunk natives), F-328 (not in this chunk, chunk natives), F-330 (not in this chunk, chunk natives), F-332 (not in this chunk, chunk natives), F-333 (not in this chunk, chunk natives).
- Group of overlap O23, "Walk's native loader and own operations": the carriers, OWN_OPERATIONS and the private native objects; with F-299 (not in this chunk, chunk natives), F-303 (not in this chunk, chunk natives), F-310 (not in this chunk, chunk natives), F-322 (not in this chunk, chunk natives), F-328 (not in this chunk, chunk natives), F-330 (not in this chunk, chunk natives), F-332 (not in this chunk, chunk natives), F-333 (not in this chunk, chunk natives).
- Group of overlap O96, "Spawned threads and their exceptions": a spawned thread under walk, `Thread`'s methods on the compiled path, and R-82; with F-418 (in this chunk), F-19 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role claim, fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: fate stays
  - claim 8: role evidence, fate stays
  - claim 9: fate stays
- Its claims, from claims-checker-5.md, word for word:

~~~
## F-335, "`Thread`'s four methods, `abort` and `printTaskTrace` name helpers of `nativeHelpers/runtime` ..."

- Claims:
  1. [property] {the library: native helper bindings} The one library binds `Thread`'s `wait`, `ready`, `stop`, a private `valAny` under `val(): T = cast[\T\](valAny())`, `abort` and `printTaskTrace` to six `runtime` helpers.
  2. [property] {walk: own operations for helpers} Walk maps the six names to its glue by `OWN_OPERATIONS`, so walk's `spawn`, transactions and trace do not change.
  3. [property] {the compiled runtime: tasks and transactions} Compiled, `abort` throws `TransactionAbortException` inside a transaction and does nothing outside one.
  4. [property] {the compiled runtime: tasks and transactions} Compiled, `printTaskTrace` prints one line `Task: <class>` per task from the current to the primordial one.
  5. [choice] {the compiled runtime: tasks and transactions} A worker chose to read `BaseTask`'s package-private `parent` by reflection, since the rung's brief kept `runtimeSystem/` out (climb batch 28, rung H, decision 6).
  6. [defect] {the compiled runtime: tasks and transactions} Compiled, `Thread`'s four raise `FailCalled` "spawn is not compiled yet" until `spawn` compiles (R-82).
  7. [pointer] P-58's form, P-162's pair, P-169.
  8. [tests] {walk: own operations for helpers} `tests/RuntimeOwnOperationsWalk`, `compiler_tests/RuntimeOwnOperationsCompiled`.
  9. [pointer] Detail in `rung-runtime-threads/REPORT.md`, section 1.
- Overlaps:
  - 1: F-32 ("`Thread`'s four, `abort` and `printTaskTrace` name `runtime` helpers (F-335)" [printTaskTrace]); F-299.
  - 2: F-328, F-299 [OWN_OPERATIONS].
  - 3, 4, 5: none found [threadWait, printTaskTrace, reflection].
  - 6: none found in FACTS [R-82, spawn is not compiled].
- Checks: all found; R-82 NEGATIVE-VERIFIED, agrees (scout 4). No stale finding.
- Shape: several subjects: the library: native helper bindings; walk: own operations for helpers; the compiled runtime: tasks and transactions.
- Title: states the binding of six names; the compiled behaviour (3-6) answers another question.
~~~

### F-352
- The map's line: F-352 · merged into F-396: a probe whose present half F-396 owns · parts: "the code generator: the classes of traits and objects" (8) to F-372 · cut: detail 3; history 1, 4-6, 10, 11 · defects: R-866, R-874, R-942, R-993, R-994, R-995 (7) · refreshed.
- Shape: mostly history or plan. Disposition: merged. Merged into F-396 (in this chunk): a probe whose present half F-396 owns.
- Subjects of its claims: R-one "the compiled runtime: the one library on the compiled path", owner F-396 (claims 1, 2, 3, 4, 5, 9, 10, 11, 12); G-walls "the code generator: what it refuses against the one library", owner F-34 (claims 6, 7); G-classes "the code generator: the classes of traits and objects", owner F-372 (claims 8).
- A part goes to another entry: claim 8, subject "the code generator: the classes of traits and objects", owner F-372, to F-372 (not in this chunk, chunk classes).
- Claims to move out of the entry, by kind: history 1, 4, 5, 6, 10, 11; detail 3.
- Defect: claim 7, ledger rows 866, 874, 942, 993, 994, 995.
- Group of overlap O21, "Library selection and the one library compiled": FORTRESS_LIBRARY=one, the fourteen compiled to jars, the departures by row (1098, 1101, 1103, 1137); with F-9 (in this chunk), F-34 (in this chunk), F-288 (not in this chunk, chunk export), F-293 (not in this chunk, chunk natives), F-296 (not in this chunk, chunk overloading), F-336 (not in this chunk, chunk natives), F-353 (in this chunk), F-381 (in this chunk), F-388 (not in this chunk, chunk integers), F-390 (in this chunk), F-396 (in this chunk), F-404 (not in this chunk, chunk harness), F-410 (in this chunk).
- Group of overlap O41, "Varargs": ImmutableArray[\T, ZZ32\] on both sides (R-624); with F-86 (in this chunk), F-315 (not in this chunk, chunk sizes), F-320 (not in this chunk, chunk classes), F-390 (in this chunk).
- Group of overlap O64, "The trait table and api traits": entries naming each trait; with F-338 (not in this chunk, chunk classes), F-372 (not in this chunk, chunk classes), F-391 (not in this chunk, chunk classes).
- Group of overlap O66, "Bytecode verification": verify errors under the one library; with F-34 (in this chunk), F-378 (not in this chunk, chunk classes), F-390 (in this chunk), F-393 (not in this chunk, chunk classes), F-396 (in this chunk), F-409 (not in this chunk, chunk classes).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role history, fate cut
  - claim 2: fate move F-396
  - claim 3: role history, fate cut
  - claim 4: role history, fate cut
  - claim 5: role history, fate cut
  - claim 6: role history, fate cut
  - claim 7: fate move F-396
  - claim 8: role claim, fate move F-372
  - claim 9: fate move F-396
  - claim 10: role history, fate cut
  - claim 11: role history, fate cut
  - claim 12: fate move F-396
- Its claims, from claims-checker-5.md, word for word:

~~~
## F-352, "A scratch tree with twelve marked hacks ran compiled programs against the interpreter's library and met sixteen walls ..."

- Claims:
  1. [history] {the compiled runtime: library selection} A scratch tree with twelve hacks on `832f7d0d91`'s code pointed the compiled path at the one library, and a one-line program passed the checker and the code generator.
  2. [property] {the compiled runtime: library selection} On `main` the compile command reads the prelude unless `FORTRESS_LIBRARY=one` selects the one library, and a program so compiled can run.
  3. [detail] {the compiled runtime: one library run} The run needed the fourteen components as bytecode, compiled in about 200 s.
  4. [history] {the compiled runtime: one library run} Three programs ran and printed walk's output: a line, an `Array1` build and read, a dot loop.
  5. [history] {the compiled runtime: one library run} Rank 2 and 3 arrays, `DOT`, `SUM` and microGPT were not run; microGPT is stopped by the checker (F-58).
  6. [history] {the code generator: switch-over walls} The runs met sixteen walls; the first kind shows against the prelude (R-624, R-81, R-315, R-990, R-991, R-992, R-732), all fixed since or, for 624, under the selection.
  7. [defect] {the code generator: switch-over walls} Of the second kind, R-995 holds for carried types other than those over payload classes; R-874, R-866, R-942, R-994, R-993 are fixed.
  8. [property] {the code generator: trait table} The trait table's search by the prelude's api names stays, and no compiled test reaches it (F-391).
  9. [property] {the compiled runtime: one library run} The one library's seven numbers, `Boolean`, `Char` and `FlatString` compile over payload classes (F-396).
  10. [history] {the compiled runtime: one library run} Every run had the verifier off, so the number of emitted methods the verifier refuses was not known.
  11. [history] {the compiled runtime: library selection} Measured once; the hacks did not land, and no test holds the runs.
  12. [pointer] Detail in `plan-31/probes/switch-rehearsal.md` and `model-closure-check.md`.
- Overlaps:
  - 2: F-9 ("`useCompilerLibraries()` ... follows the selection (F-381)"), F-381 (title), F-396 (title), F-293 [useCompilerLibraries].
  - 7: none found [R-995, R-942].
  - 8: F-391 (title: "no compiled test reaches the trait table's search by the prelude's names").
  - 9: F-396, F-353, F-388 [payload class].
  - 10: F-393 (ASM's verifier refuses 2 methods over the one library's compiled components), F-396 and F-390 (runs with the verifier on) [verifier].
  - 1, 11: F-353, F-358, F-361 (other scratch-tree probes) [scratch tree].
- Checks: both probe files found; R-81, R-315, R-624, R-732, R-866, R-874, R-942, R-990, R-991, R-992, R-993, R-994 FIXED and 995 NEGATIVE-BOUNDED, agree with the entry (scout 4). No stale finding.
- Shape: mostly history or plan; several subjects: the compiled runtime: library selection; the compiled runtime: one library run; the code generator: switch-over walls; the code generator: trait table.
- Title: states a probe's history and, after the semicolon, the present selection; the body is mostly the probe's walls, which serve the history half only.
~~~

### F-353
- The map's line: F-353 · merged into F-381: a probe in a scratch tree whose present half F-381 and F-396 own; what stays true goes to F-381 · cut: history 1, 3-5, 11; property 7 · refreshed.
- Shape: mostly history or plan. Disposition: merged. Merged into F-381 (in this chunk): a probe in a scratch tree whose present half F-381 and F-396 own; what stays true goes to F-381.
- Subjects of its claims: R-one "the compiled runtime: the one library on the compiled path", owner F-396 (claims 1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12); B-raise "both paths: exceptions that native helpers raise", owner F-336 (claims 7).
- Claims to move out of the entry, by kind: history 1, 3, 4, 5, 11; property 7.
- Group of overlap O14, "Native exceptions and helper raises": a native's raise that a catch sees, LibraryNames, division by zero; with F-24 (not in this chunk, chunk natives), F-180 (not in this chunk, chunk natives), F-299 (not in this chunk, chunk natives), F-306 (not in this chunk, chunk natives), F-308 (not in this chunk, chunk natives), F-312 (not in this chunk, chunk natives), F-332 (not in this chunk, chunk natives), F-336 (not in this chunk, chunk natives), F-388 (not in this chunk, chunk integers), F-396 (in this chunk).
- Group of overlap O21, "Library selection and the one library compiled": FORTRESS_LIBRARY=one, the fourteen compiled to jars, the departures by row (1098, 1101, 1103, 1137); with F-9 (in this chunk), F-34 (in this chunk), F-288 (not in this chunk, chunk export), F-293 (not in this chunk, chunk natives), F-296 (not in this chunk, chunk overloading), F-336 (not in this chunk, chunk natives), F-352 (in this chunk), F-381 (in this chunk), F-388 (not in this chunk, chunk integers), F-390 (in this chunk), F-396 (in this chunk), F-404 (not in this chunk, chunk harness), F-410 (in this chunk).
- Group of overlap O85, "The number types as value objects": the payload classes, the merger of the five types; with F-75 (not in this chunk, chunk overloading), F-131 (not in this chunk, chunk integers), F-136 (not in this chunk, chunk sizes), F-301 (not in this chunk, chunk natives), F-302 (in this chunk), F-359 (not in this chunk, chunk integers), F-361 (not in this chunk, chunk integers), F-375 (not in this chunk, chunk overloading), F-379 (not in this chunk, chunk integers), F-382 (not in this chunk, chunk sizes), F-388 (not in this chunk, chunk integers), F-395 (not in this chunk, chunk natives), F-396 (in this chunk).
- Group of overlap O88, "Prelude vectors": ZZ32Vector and StringVector (R-408); with F-129 (not in this chunk, chunk sizes), F-183 (not in this chunk, chunk natives), F-321 (not in this chunk, chunk natives).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role history, fate cut
  - claim 2: role claim, fate move F-381
  - claim 3: role history, fate cut
  - claim 4: role history, fate cut
  - claim 5: role history, fate cut
  - claim 6: role mechanism, serves 8, fate move F-381
  - claim 7: role claim, fate cut
  - claim 8: role claim, fate move F-381
  - claim 9: role condition, serves 8, fate move F-381
  - claim 10: role condition, serves 8, fate move F-381
  - claim 11: role history, fate cut
  - claim 12: role evidence, serves 2, 6, fate move F-381
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-353, "One build can serve the compiled path with either library, shown in a scratch tree: the ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-5.md): F-353 · merged into F-381: a probe whose present half F-381 owns · parts: "both paths: exceptions that native helpers raise" (7) to F-336 · out: history 1, 3-5, 11; detail 6 · defects: R-1101 (10).
- Now: F-353 · merged into F-381: a probe in a scratch tree whose present half F-381 and F-396 own; what stays true goes to F-381 · cut: history 1, 3-5, 11; property 7 · refreshed.
- Claims:
  - c1 · history · history · the compiled runtime: the one library on the compiled path · In F-352's scratch tree, nine hacks behind one environment variable let one build serve either library, with a second set of run-time classes put first on the class path. → cut
  - c2 · property · claim · the compiled runtime: the one library on the compiled path · One JVM serves one library. → moves to F-381
  - c3 · history · history · the compiled runtime: the one library on the compiled path · There the one-line program ran against both libraries, and the `Array1` and dot programs against the one library, by hand and through `fortress junit`. → cut
  - c4 · history · history · the compiled runtime: the one library on the compiled path · A sample of 137 of 876 `compiler_tests` files showed none disturbed; the whole tracks and walk were not run. → cut
  - c5 · history · history · the compiled runtime: the one library on the compiled path · There the second set's sources equalled the first's under a map of eight names. → cut
  - c6 · detail · mechanism of c8 · the compiled runtime: the one library on the compiled path · The classes that link against a prelude class by name were the thirteen, `FValue`, `MutableFValue`, `Utility`, `FException`, `FZZ32Vector`, `FStringVector`; 105 raise strings among other string mentions. → moves to F-381
  - c7 · property · claim · both paths: exceptions that native helpers raise · On `main` a raise string names the exception by its simple name (F-336). → cut
  - c8 · property · claim · the compiled runtime: the one library on the compiled path · `main` has its own selector (F-381) and builds such a second set by the same mechanism with its own files (F-396). → moves to F-381
  - c9 · property · condition of c8 · the compiled runtime: the one library on the compiled path · Its seven number types need no second set, since their payload classes serve the object classes for either library (F-388). → moves to F-381
  - c10 · property (on 2026-11-24 defect) · condition of c8 · the compiled runtime: the one library on the compiled path · The second set's `FValue` types the `asString` bridge that compiled generic code calls at the one library's `String` (F-410). → moves to F-381
  - c11 · history · history · the compiled runtime: the one library on the compiled path · The hacks did not land as such, and no test holds the runs. → cut
  - c12 · pointer · evidence of c2, c6 · the compiled runtime: the one library on the compiled path · Detail in `plan-31/probes/probe-y.md`. → moves to F-381
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-5.md`, F-353; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: mostly history or plan. Title: one build can serve either library, shown in a scratch tree (c1); history of a probe, with a present half.
- Note: c7 repeats F-336's c1 and is cut, not moved. c10 is a property at the base (R-1101 fixed by F-410's work). c6, which classes link to a prelude class by name, is the mechanism a worker needs to build a second set.
~~~

### F-381
- The map's line: F-381 · stays as it is: "the compiled runtime: the one library on the compiled path" (owner F-396).
- Shape: several subjects. Disposition: stays.
- Subjects of its claims: R-one "the compiled runtime: the one library on the compiled path", owner F-396 (claims 1, 2, 3, 4, 5, 6, 7).
- Group of overlap O21, "Library selection and the one library compiled": FORTRESS_LIBRARY=one, the fourteen compiled to jars, the departures by row (1098, 1101, 1103, 1137); with F-9 (in this chunk), F-34 (in this chunk), F-288 (not in this chunk, chunk export), F-293 (not in this chunk, chunk natives), F-296 (not in this chunk, chunk overloading), F-336 (not in this chunk, chunk natives), F-352 (in this chunk), F-353 (in this chunk), F-388 (not in this chunk, chunk integers), F-390 (in this chunk), F-396 (in this chunk), F-404 (not in this chunk, chunk harness), F-410 (in this chunk).
- Group of overlap O71, "Build and caches": the stamp rule, caches-one, the five jars; with F-17 (not in this chunk, chunk harness), F-100 (not in this chunk, chunk harness), F-404 (not in this chunk, chunk harness).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: role evidence, fate stays
  - claim 7: fate stays
- Its claims, from claims-checker-5.md, word for word:

~~~
## F-381, "The compile command reads the one library where `FORTRESS_LIBRARY=one` ... selects it ..."

- Claims:
  1. [property] {the compiled runtime: library selection} The compile command reads the one library where `FORTRESS_LIBRARY=one` or `-Dfortress.library=one` selects it, and keeps its caches in `default_repository/caches-one`.
  2. [property] {the compiled runtime: library selection} The selection is read once per JVM; `Shell.useCompilerLibraries()` follows it, and the two class path scripts follow the variable only.
  3. [property] {the compiled runtime: library selection} Unset, every command reads the prelude.
  4. [property] {the compiled runtime: one library run} A program compiled under the selection can run against the one library's jars, which the onelibrary track compiles first (F-396).
  5. [property] {the harness and the gate: one library} Its tests run in `testFast`'s onelibrary track and in `ant testOneLibrary`.
  6. [tests] {the harness and the gate: one library} `OneLibraryHalf`, `OneLibraryPrintBig`, `OneLibraryRunHello`, `XXXOneLibraryRunHalf`.
  7. [pointer] Detail in `rung-library-selector/REPORT.md` and `rung-first-run-one-library/REPORT.md`.
- Overlaps:
  - 1-3: F-9 ("`Shell.java` calls `useCompilerLibraries()` for the command, which follows the selection (F-381)"), F-293, F-352 claim 2 [useCompilerLibraries]; F-404 (`caches-one`, the seeding script) [caches-one]; the skill's `build-and-caches.md:73` (scout 5).
  - 4, 5: F-396 (the track compiles the fourteen first), F-34 ("the onelibrary track runs first in every gate") [onelibrary track].
- Checks: all found; `build.xml` targets exist (scout 4). No stale finding.
- Shape: several subjects: the compiled runtime: library selection; the harness and the gate: one library.
- Title: states the selection, its caches and its track; the body serves it.
~~~

### F-390
- The map's line: F-390 · rewritten in place: "the code generator: varargs" (owner) · defects: no row named (2); R-1086 (5); R-1085 (6); R-1098 (10) · check: a ledger row's status disagrees · refreshed (was split).
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: G-varargs "the code generator: varargs", owner F-390 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13).
- Defect: claim 2, ledger row .
- Defect: claim 5, ledger row 1086.
- Defect: claim 6, ledger row 1085.
- Defect: claim 10, ledger row 1098.
- Today's checks: a ledger row's status disagrees.
- Group of overlap O21, "Library selection and the one library compiled": FORTRESS_LIBRARY=one, the fourteen compiled to jars, the departures by row (1098, 1101, 1103, 1137); with F-9 (in this chunk), F-34 (in this chunk), F-288 (not in this chunk, chunk export), F-293 (not in this chunk, chunk natives), F-296 (not in this chunk, chunk overloading), F-336 (not in this chunk, chunk natives), F-352 (in this chunk), F-353 (in this chunk), F-381 (in this chunk), F-388 (not in this chunk, chunk integers), F-396 (in this chunk), F-404 (not in this chunk, chunk harness), F-410 (in this chunk).
- Group of overlap O41, "Varargs": ImmutableArray[\T, ZZ32\] on both sides (R-624); with F-86 (in this chunk), F-315 (not in this chunk, chunk sizes), F-320 (not in this chunk, chunk classes), F-352 (in this chunk).
- Group of overlap O66, "Bytecode verification": verify errors under the one library; with F-34 (in this chunk), F-352 (in this chunk), F-378 (not in this chunk, chunk classes), F-393 (not in this chunk, chunk classes), F-396 (in this chunk), F-409 (not in this chunk, chunk classes).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: fate stays
  - claim 8: role mechanism, fate stays
  - claim 9: role evidence, fate stays
  - claim 10: role condition, fate stays
  - claim 11: role mechanism, fate stays
  - claim 12: role evidence, fate stays
  - claim 13: fate stays
- Its claims, from claims-checker-5.md, word for word:

~~~
## F-390, "The code generator passes a varargs parameter's arguments as one `ImmutableArray[\T, ZZ32\]` ..."

- Claims:
  1. [property] {the code generator: varargs} A varargs parameter's arguments pass as one `ImmutableArray[\T, ZZ32\]` of the library in use, one JVM parameter after the plain ones.
  2. [defect] {the code generator: varargs} Against the compiler's prelude, which declares no such type, the code generator refuses the declaration.
  3. [property] {the code generator: varargs} The array is made at the call or in a dispatch method's branch and filled with `init`, as walk makes it; a single tuple argument passes its elements.
  4. [property] {the code generator: varargs} A call reaches the declaration by the specification's expansion rule (`OverloadSet.VarargsExpansion`).
  5. [defect] {the code generator: varargs} Under the selection the code generator stops on a varargs method, or a generic varargs function, beside another declaration with as many parameters (R-1086).
  6. [defect] {the code generator: varargs} A spread argument, `f(1, ys...)`, is dropped without a message on both paths (R-1085).
  7. [property] {the code generator: varargs} So under the selection the library's varargs declarations that a program reaches, such as `println` and `assert`, compile.
  8. [property] {the compiled runtime: one library run} Each element's index, made by `FZZ32.make`, agrees with `init`, since the one library's `ZZ32` is `FZZ32` in every descriptor.
  9. [property] {the compiled runtime: one library run} With the verifier on, a program that calls a varargs declaration runs, each class holding a method once (F-409).
  10. [defect] {the compiled runtime: one library run} Except where it prints a number by `println` (R-1098).
  11. [detail] {the code generator: varargs} `NamingCzar.varargsParamType`, `CodeGen.evalVarargsArgs`, `emitVarargsArray`.
  12. [tests] {the code generator: varargs} Six `OneLibraryVarargs*.test`, `XXXOneLibraryRunVarargs.test`, `XXXVarargsCodeGeneration.test`, `XXXVarargsMethodCodeGeneration.test`.
  13. [pointer] Detail in `rung-varargs/REPORT.md`, `rung-first-run-one-library/REPORT.md`, `reviews/batch-33b-review.md`.
- Overlaps:
  - 1, 2: F-86 ("types a varargs parameter as the team's `ImmutableArray[\T, ZZ32\]`", the checker side, and "the code generator refuses a varargs declaration with 'Can't compile VarArgs yet'"); F-320 (the same refusal against the prelude); F-352 (R-624) [varargs].
  - 5, 6: none found [R-1086, R-1085].
  - 7: F-315 ("the code generator compiles varargs" for the library's `stringifyChars`); F-396 (title: "calls a varargs declaration") [varargs].
  - 8: F-388, F-396 (cited).
  - 9: F-409 (cited); F-396 (verifier on).
  - 10: F-396 ("`println` of a number or a boolean ... (R-1098)") [R-1098].
- Checks: all found; the `OneLibraryVarargs*` glob matches 7 files where the entry says six (scout 4, a count, not marked a finding); R-1085, R-1086 agree; R-1098 is CONTESTED while the entry gives its `println` case as a plain exception: a ledger row's status disagrees (scout 4; stale, F-390).
- Shape: several subjects: the code generator: varargs; the compiled runtime: one library run.
- Title: states the convention and the prelude's refusal; the body serves it, with run results (8-10) that F-396 also holds.
~~~

### F-396
- The map's line: F-396 · split: keeps "the compiled runtime: the one library on the compiled path" (owner) · parts: "the checker: choice among a call's declarations" (14) to F-408 · cut: property 6 · defects: R-1098 (7); R-1137 (11); R-643, R-1138 (12); R-1140 (13); R-1149 (17); R-1151 (18) · check: beyond its support, false today, beyond its support, beyond its support, a ledger row's status disagrees · check: see its claims file · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: R-one "the compiled runtime: the one library on the compiled path", owner F-396 (claims 1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 15, 16, 17, 18); B-raise "both paths: exceptions that native helpers raise", owner F-336 (claims 6); C-choice "the checker: choice among a call's declarations", owner F-408 (claims 14).
- A part goes to another entry: claim 14, subject "the checker: choice among a call's declarations", owner F-408, to F-408 (not in this chunk, chunk export).
- Claims to move out of the entry, by kind: property 6.
- Defect: claim 7, ledger row 1098.
- Defect: claim 11, ledger row 1137.
- Defect: claim 12, ledger rows 643, 1138.
- Defect: claim 13, ledger row 1140.
- Defect: claim 17, ledger row 1149.
- Defect: claim 18, ledger row 1151.
- Today's checks: a ledger row's status disagrees; beyond its support; false today; settled at the base: R-1103 is fixed and gone from the entry. Open: "`=` of two lists" (R-1137) and the vector operators' tie to R-643 are beyond their support (the pilot's findings)..
- Group of overlap O14, "Native exceptions and helper raises": a native's raise that a catch sees, LibraryNames, division by zero; with F-24 (not in this chunk, chunk natives), F-180 (not in this chunk, chunk natives), F-299 (not in this chunk, chunk natives), F-306 (not in this chunk, chunk natives), F-308 (not in this chunk, chunk natives), F-312 (not in this chunk, chunk natives), F-332 (not in this chunk, chunk natives), F-336 (not in this chunk, chunk natives), F-353 (in this chunk), F-388 (not in this chunk, chunk integers).
- Group of overlap O21, "Library selection and the one library compiled": FORTRESS_LIBRARY=one, the fourteen compiled to jars, the departures by row (1098, 1101, 1103, 1137); with F-9 (in this chunk), F-34 (in this chunk), F-288 (not in this chunk, chunk export), F-293 (not in this chunk, chunk natives), F-296 (not in this chunk, chunk overloading), F-336 (not in this chunk, chunk natives), F-352 (in this chunk), F-353 (in this chunk), F-381 (in this chunk), F-388 (not in this chunk, chunk integers), F-390 (in this chunk), F-404 (not in this chunk, chunk harness), F-410 (in this chunk).
- Group of overlap O63, "Candidate order and hashes": the linear extension, identity hashes, order of emitted code; with F-76 (not in this chunk, chunk overloading), F-108 (not in this chunk, chunk export), F-232 (not in this chunk, chunk export), F-334 (not in this chunk, chunk export), F-354 (not in this chunk, chunk export), F-377 (not in this chunk, chunk comprises), F-408 (not in this chunk, chunk export).
- Group of overlap O66, "Bytecode verification": verify errors under the one library; with F-34 (in this chunk), F-352 (in this chunk), F-378 (not in this chunk, chunk classes), F-390 (in this chunk), F-393 (not in this chunk, chunk classes), F-409 (not in this chunk, chunk classes).
- Group of overlap O85, "The number types as value objects": the payload classes, the merger of the five types; with F-75 (not in this chunk, chunk overloading), F-131 (not in this chunk, chunk integers), F-136 (not in this chunk, chunk sizes), F-301 (not in this chunk, chunk natives), F-302 (in this chunk), F-353 (in this chunk), F-359 (not in this chunk, chunk integers), F-361 (not in this chunk, chunk integers), F-375 (not in this chunk, chunk overloading), F-379 (not in this chunk, chunk integers), F-382 (not in this chunk, chunk sizes), F-388 (not in this chunk, chunk integers), F-395 (not in this chunk, chunk natives).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role claim, fate stays
  - claim 3: role mechanism, serves 1, fate stays
  - claim 4: role condition, serves 2, fate stays
  - claim 5: role condition, serves 4, fate stays
  - claim 6: role mechanism, serves 3, fate cut
  - claim 7: role condition, serves 2, fate stays
  - claim 8: fate gone
  - claim 9: fate gone
  - claim 10: fate gone
  - claim 11: role condition, serves 2, fate stays
  - claim 12: role condition, serves 2, fate stays
  - claim 13: role condition, serves 2, fate stays
  - claim 14: role claim, fate move F-408
  - claim 15: role evidence, serves 1, 2, fate stays
  - claim 16: role evidence, serves 1, fate stays
  - claim 17: role condition, serves 2, fate stays
  - claim 18: role condition, serves 2, fate stays
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-396, "The one library compiles to jars over a second set of run-time classes, and a program ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-5.md): F-396 · split: keeps "the compiled runtime: the one library on the compiled path" (owner) · parts: "the library: the number types as value objects" (5) to F-379; "both paths: exceptions that native helpers raise" (6, 10) to F-336; "the checker: choice among a call's declarations" (14) to F-408 · defects: R-1098 (7); R-1101 (8); R-1102 (9); R-1103 (10); R-1137 (11); R-643, R-1138 (12); R-1140 (13) · check: false today, beyond its support, a row's status disagrees.
- Now: F-396 · split: keeps "the compiled runtime: the one library on the compiled path" (owner) · parts: "the checker: choice among a call's declarations" (14) to F-408 · cut: property 6 · defects: R-1098 (7); R-1137 (11); R-643, R-1138 (12); R-1140 (13); R-1149 (17); R-1151 (18) · check: beyond its support, false today, beyond its support, beyond its support, a ledger row's status disagrees · check: see its claims file · refreshed.
- Claims:
  - c1 · property · claim · the compiled runtime: the one library on the compiled path · Under `FORTRESS_LIBRARY=one` the onelibrary track compiles the fourteen components first, in one `.test`. → stays
  - c2 · property · claim · the compiled runtime: the one library on the compiled path · A program compiled against them runs with the verifier on, as `Hello`, a varargs call, a range reduction and a string comparison do. → stays
  - c3 · property · mechanism of c1 · the compiled runtime: the one library on the compiled path · The run time's classes that name a library's types come in two sets under one set of names: `build` for the prelude, `build-one` from `src-one` for the one library, first on the class path under the selection. → stays
  - c4 · property · condition of c2 · the compiled runtime: the one library on the compiled path · The one library's seven numbers, `Boolean`, `Char` and `FlatString` are objects whose classes the code generator writes over payload classes. → stays
  - c5 · property · condition of c4 · the compiled runtime: the one library on the compiled path · All of them are value objects but `FlatString`, a reference object. → stays
  - c6 · property · mechanism of c3 · both paths: exceptions that native helpers raise · A helper's raise names its exception by its simple name, which each set's `LibraryNames` maps to its library's class. → cut
  - c7 · defect · condition of c2 · the compiled runtime: the one library on the compiled path · `println` of a number or a boolean departs from walk (R-1098). → stays; description to R-1098
  - c8 · defect · gone at the base · the compiled runtime: the one library on the compiled path · `u.asString` in a generic body at `U extends ZZ32` departs (R-1101).
  - c9 · defect · gone at the base · the compiled runtime: the one library on the compiled path · The report of an uncaught exception departs (R-1102).
  - c10 · defect · gone at the base · the compiled runtime: the one library on the compiled path · A caught exception that a helper raises is not its object (R-1103).
  - c11 · defect · condition of c2 · the compiled runtime: the one library on the compiled path · A reduction over a zip of two lists, or `=` of two lists, departs (R-1137). → stays; description to R-1137
  - c12 · defect · condition of c2 · the compiled runtime: the one library on the compiled path · A `Vector`'s `+` and `-` (R-643) and its `copy` (R-1138) depart. → stays; description to R-643, R-1138
  - c13 · defect · condition of c2 · the compiled runtime: the one library on the compiled path · A failing `assert` with a message dies with an `AbstractMethodError` (R-1140). → stays; description to R-1140
  - c14 · property · claim · the checker: choice among a call's declarations · A call on `self` in `QQ comprises { Ratio }` takes `Ratio`'s declaration in every JVM (F-408). → moves to F-408
  - c15 · tests · evidence of c1, c2 · the compiled runtime: the one library on the compiled path · Nine `one_library_tests`, from `OneLibraryComponents.test` to `OneLibraryRunHelperRaiseSingleton.test`. → stays
  - c16 · pointer · evidence of c1 · the compiled runtime: the one library on the compiled path · Detail in `rung-first-run-one-library/REPORT.md` and `rung-one-library-run-walls/REPORT.md`. → stays
  - c17 · defect · condition of c2 · the compiled runtime: the one library on the compiled path · A string subscripted by a range open at its right end, as `s[2:]`, dies with an `AbstractMethodError` (R-1149). → stays; description to R-1149
  - c18 · defect · condition of c2 · the compiled runtime: the one library on the compiled path · An array literal of radix-point numerals bound at a declared `RR64` array type is refused by the checker (R-1151). → stays; description to R-1151
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-5.md`, F-396; a claim new at the base names its overlaps in its sentence.
- Checks: beyond its support; false today; beyond its support; beyond its support; a ledger row's status disagrees; settled at the base: R-1103 is fixed and gone from the entry. Open: "`=` of two lists" (R-1137) and the vector operators' tie to R-643 are beyond their support (the pilot's findings).
- Shape: several subjects. Title: the one library compiles to jars over a second set of run-time classes, and programs run against them (c1 to c3); the body gives its objects and its departures at rows.
- Note: c5, which of those objects are value objects, is half of c4's sentence and stays with it, no longer moving to F-379. c6 repeats F-336's c1 and is cut. c8 to c10 are gone at the base (R-1101, R-1102 and R-1103 fixed; F-410 and F-336 hold what they became).
~~~

### F-410
- The map's line: F-410 · rewritten in place: "the compiled runtime: the one library on the compiled path" (owner F-396) · cut: pointer 6 · new since 2026-11-24.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: R-one "the compiled runtime: the one library on the compiled path", owner F-396 (claims 1, 2, 3, 4, 5, 7, 8); B-raise "both paths: exceptions that native helpers raise", owner F-336 (claims 6).
- Claims to move out of the entry, by kind: pointer 6.
- Group of overlap O21, "Library selection and the one library compiled": FORTRESS_LIBRARY=one, the fourteen compiled to jars, the departures by row (1098, 1101, 1103, 1137); with F-9 (in this chunk), F-34 (in this chunk), F-288 (not in this chunk, chunk export), F-293 (not in this chunk, chunk natives), F-296 (not in this chunk, chunk overloading), F-336 (not in this chunk, chunk natives), F-352 (in this chunk), F-353 (in this chunk), F-381 (in this chunk), F-388 (not in this chunk, chunk integers), F-390 (in this chunk), F-396 (in this chunk), F-404 (not in this chunk, chunk harness).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role claim, fate stays
  - claim 3: role mechanism, serves 1, fate stays
  - claim 4: role mechanism, serves 1, fate stays
  - claim 5: role mechanism, serves 2, fate stays
  - claim 6: role condition, serves 2, fate cut
  - claim 7: role evidence, serves 1, 2, fate stays
  - claim 8: role evidence, serves 1, 2, fate stays
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-410, "Against the one library, the run time answers `asString` at the library's `String`, and ..."

- Base: new since 2026-11-24.
- Now: F-410 · rewritten in place: "the compiled runtime: the one library on the compiled path" (owner F-396) · cut: pointer 6 · new since 2026-11-24.
- Claims:
  - c1 · property · claim · the compiled runtime: the one library on the compiled path · Against the one library, the run time answers `asString` at the library's `String`. → stays
  - c2 · property · claim · the compiled runtime: the one library on the compiled path · It reports an uncaught exception by the exception's own `asString`. → stays
  - c3 · property · mechanism of c1 · the compiled runtime: the one library on the compiled path · The second set's `FValue.asString` is typed at `fortress.FortressLibrary.String`, through an interface added to the stub traits of `src-one/fortress/FortressLibrary.java`, so a generic body's `asString` on a payload class runs the object's getter. → stays
  - c4 · property · mechanism of c1 · the compiled runtime: the one library on the compiled path · `FValue.toString` reads `asFlatString` for a string whose `asString` is itself, as a `CatString`. → stays
  - c5 · property · mechanism of c2 · the compiled runtime: the one library on the compiled path · `FException` takes the report's text when the report first asks for it, never at the throw, and outside the task pool in a root task of its own. → stays
  - c6 · pointer · condition of c2 · both paths: exceptions that native helpers raise · On the compiled path a helper's raise of an object without value parameters gives the object itself, under either library (F-336). → cut
  - c7 · tests · evidence of c1, c2 · the compiled runtime: the one library on the compiled path · Tests: five `one_library_tests`, from `OneLibraryRunGenericAsString.test` to `OneLibraryThrowRunsNoAsString.test`. → stays
  - c8 · pointer · evidence of c1, c2 · the compiled runtime: the one library on the compiled path · Detail in `rung-one-library-run-time-names/REPORT.md`, items 1 and 2, and its `SKEPTIC.md` for when `FException` takes the text. → stays
- Overlap:
  - c1: F-396 (its departures at R-1101 and R-1102 were these), F-353 (c10: the second set's `FValue` types the bridge, F-410). Searched `asString`, `FException`, "uncaught". c2: none found beyond F-396's former R-1102. c6: F-336 (c3, the field `ONLY`), which holds it.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: against the one library the run time answers `asString` at the library's `String`, and reports an uncaught exception by its own `asString` (c1, c2); the body serves it.
~~~

### F-97
- The map's line: F-97 · rewritten in place: "the gate: step 7, the interpreter's suite compiled" (owner) · cut: history 4 · refreshed.
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: H-step7 "the gate: step 7, the interpreter's suite compiled", owner F-97 (claims 1, 2, 3, 4, 5, 6).
- Claims to move out of the entry, by kind: history 4.
- Group of overlap O72, "Step 7": the interpreter's suite on the compiled path; with F-109 (in this chunk), F-203 (not in this chunk, chunk harness).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: role history, fate cut
  - claim 5: role condition, fate stays
  - claim 6: fate stays
- Its claims, from claims-harness.md, word for word:

~~~
### F-97, "The gate's step 7 runs the interpreter's suite on the compiled path ..."

1. Claims
   - C1. The gate's step 7 runs the interpreter's suite on the compiled path, each program judged by its own verdict, never against an earlier run (P-103). Subject: the harness and the gate: step 7. Kind: property.
   - C2. It runs each listed program of `suite-compiled.tsv` under its library, and tries under both libraries each program of `tests/` that the batch added or changed. Subject: the harness and the gate: step 7. Kind: property.
   - C3. A listed program that fails is red unless a rung declared it leaving (`expectedMoves`), and a tried one that passes joins. Subject: the harness and the gate: step 7. Kind: property.
   - C4. The list began with 197 programs, from the count on `4b0e3abd6a`. Kind: history.
   - C5. MicroGPT's 18 components are no longer compiled there; at climb batch 35b's gate all 18 stopped at disambiguate under the prelude. Subject: the checker: microGPT on the prelude. Kind: history.
   - C6. Detail in the README. Kind: pointer.
2. Overlaps: C1-C3: F-109 [step 7's list], F-203 [step 7 runs copies of `run-subset.sh`]; P-103; skill `gate.md:68-81` (pilot). C5: F-58 [microGPT's flat program under the compiled checker against the one library, another library]; PLAN.md:9 cites F-97 for it (pilot). Searched "expectedMoves": only F-97.
3. Checks: sound in scope and present meaning; evidence kind unstated (only the README cited), and C5 names no file; it is `climb-batch-35b/gate/ladder/microgpt-phase.md` (pilot). Followups: `review-queue.md:1067` "built (F-97)" is false now.
4. Shape: several subjects (step 7; microGPT on the prelude). Title: step 7 judges each program by its own verdict; C4-C5 do not serve it.
~~~

### F-109
- The map's line: F-109 · stays as it is: "the code generator: what it refuses against the one library" (owner F-34) · check: false today · check: see its claims file · refreshed (was split).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: G-walls "the code generator: what it refuses against the one library", owner F-34 (claims 1, 2, 3, 4, 5).
- Today's checks: false today; settled at the base: both files are in step 7's list under the one library, and the opening says "against its prelude"..
- Group of overlap O72, "Step 7": the interpreter's suite on the compiled path; with F-97 (in this chunk), F-203 (not in this chunk, chunk harness).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role condition, serves 1, fate stays
  - claim 3: role condition, serves 1, fate stays
  - claim 4: role requirement, serves 1, fate stays
  - claim 5: role requirement, serves 1, fate stays
- Its claims, from evidence/claims-harness.md, word for word:

~~~
## F-109, "Two gated walk tests are refused by the compiler against its prelude until the ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-harness.md): F-109 · split: keeps "the code generator: what it refuses against the one library" (owner F-34) · parts: "the gate: step 7, the interpreter's suite compiled" (5) to F-97 · out: detail 4 · check: false today.
- Now: F-109 · stays as it is: "the code generator: what it refuses against the one library" (owner F-34) · check: false today · check: see its claims file · refreshed (was split).
- Claims:
  - c1 · property · claim · the code generator: what it refuses against the one library · Two gated walk tests are refused by the compiler until the switch-over. → stays
  - c2 · property · condition of c1 · the code generator: what it refuses against the one library · `CoercionRedispatchRungC.fss` writes `SUM[\ZZ32\]`, an approved test line, and the prelude's `SUM` takes no static argument. → stays
  - c3 · property · condition of c1 · the code generator: what it refuses against the one library · `expTest.fss` writes `QQ`'s getter, `(1/256).asRR64`, and the prelude declares `asRR64()` on `ZZ32` and `NN32` only. → stays
  - c4 · detail · requirement of c1 · the code generator: what it refuses against the one library · Walk's gated runs need both spellings. → stays
  - c5 · property · requirement of c1 · the code generator: what it refuses against the one library · Both files are in the list of the gate's step 7 under the one library. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-harness.md`, F-109; a claim new at the base names its overlaps in its sentence.
- Checks: false today; settled at the base: both files are in step 7's list under the one library, and the opening says "against its prelude".
- Shape: one subject. Title: two gated walk tests are refused against the prelude until the switch-over, for spellings the prelude lacks (c1); the body serves it.
- Note: c5 says what the refusal means for the gate, so it stays with c1 and no longer moves to F-97.
~~~

### F-117
- The map's line: F-117 · stays as it is: "the compiled runtime: the cells of mutable variables and var fields" (owner F-374).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: R-cells "the compiled runtime: the cells of mutable variables and var fields", owner F-374 (claims 1, 2, 3, 4).
- Group of overlap O98, "The cell of a compiled mutable local": the cell that holds a compiled mutable local at the top type, of arrow or tuple type; with F-414 (not in this chunk, chunk classes).
- Sent here by the map: claim 3 of F-414 (not in this chunk, chunk classes), subject "the compiled runtime: the cells of mutable variables and var fields", owner F-374.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role evidence, fate stays
  - claim 4: fate stays
- Its claims, from claims-landed-1.md, word for word:

~~~
## F-117, "A compiled mutable variable's cell holds the language's top type"

- Claims:
  - c1 · property · the compiled runtime: mutable variable cells · A compiled mutable variable's cell holds `fortress.AnyType.Any`, not `FValue`.
  - c2 · property · the compiled runtime: mutable variable cells · So a mutable variable of arrow type compiles and runs, since a compiled closure is not an `FValue`.
  - c3 · tests · the compiled runtime: mutable variable cells · The cell's gated tests are `AtomicTopLevel*Var` and `MutableTopLevelVarInLoop`, and none of them runs a variable of arrow type.
  - c4 · pointer · · Detail is in `repair-r1-atomic-static/REPORT.md` sections 1 and 4.
- Overlap:
  - c1: none found (searched `AnyType.Any`, `MutableFValue`, `mutable variable`); F-353 and F-374 name `MutableFValue` for other subjects (F-374: an object's `var` field cell).
  - c2: none found (searched `arrow type`); F-365, F-367, F-382 use "arrow type" for other subjects.
- Checks: no finding. Scout: tests found; `MutableFValue.java:18` is `volatile fortress.AnyType.Any value;`. c2 has no gated test (the entry says so; c3).
- Shape: one subject. Title: the cell holds the top type, so an arrow-typed variable runs; the body serves it, but its claim c2 rests on no test.
~~~

### F-373
- The map's line: F-373 · rewritten in place: "the code generator: label and exit" (owner) · defects: R-1042 (9); R-1040 (10); R-1041 (11); R-890 (12); R-322 (13); R-340 (14) · refreshed.
- Shape: mostly a defect. Disposition: rewritten.
- Subjects of its claims: G-exit "the code generator: label and exit", owner F-373 (claims 1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16); R-tx "the compiled runtime: transactions and atomic expressions", owner F-351 (claims 6).
- Defect: claim 9, ledger row 1042.
- Defect: claim 10, ledger row 1040.
- Defect: claim 11, ledger row 1041.
- Defect: claim 12, ledger row 890.
- Defect: claim 13, ledger row 322.
- Defect: claim 14, ledger row 340.
- Group of overlap O19, "Exits and transactions": an exit out of an atomic block (R-1041, R-322); with F-351 (in this chunk), F-374 (in this chunk), F-401 (in this chunk).
- Group of overlap O94, "R-340 and R-890": label and exit (R-340 with F-37, R-890 with F-315); with F-37 (not in this chunk, chunk sizes), F-315 (not in this chunk, chunk sizes).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role mechanism, fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: role requirement, fate stays
  - claim 8: fate stays
  - claim 9: fate stays
  - claim 10: fate stays
  - claim 11: fate stays
  - claim 12: fate stays
  - claim 13: fate stays
  - claim 14: fate stays
  - claim 15: role evidence, fate stays
  - claim 16: fate stays
- Its claims, from claims-landed-3.md, word for word:

~~~
## F-373 "The compiled path runs `label` and `exit`"

Claims:
1. The compiled path runs `label` and `exit`: an exit is a thrown `LabelExit` that names one evaluation of its label block, and reaches it from a loop's body and from another task — the code generator: label and exit — property
2. `CodeGen.forLabel` makes a new target for each evaluation and takes the exits that name it in a handler; `CodeGen.forExit` throws `LabelExit.of(value, target)` — the code generator: label and exit — detail
3. A function expression or a task whose body exits captures the target as it captures any immutable variable — the code generator: label and exit — property
4. A group of forked arms joins the arms it forked before the exit passes it: at four threads each forked iteration of a parallel `for` runs to its end or its own exit, and the label's value is the first arm's exit in the arms' order; at one thread later iterations do not run — the compiled runtime: label and exit in tasks — property
5. No `catch` clause takes an exit — the code generator: label and exit — property
6. An exit out of an `atomic` block commits the block's transaction (F-401) — the compiled runtime: transactions — pointer
7. So the one library's `Indexed.indexOf` compiles in its own form, and R-81 is fixed — the code generator: label and exit — history
8. Three compiled answers were chosen as the path was built and the curator has not decided them; walk answers each otherwise — the code generator: label and exit — choice
9. Where the block is evaluated again inside itself, an exit leaves the evaluation in which its function was made (R-1042) — the code generator: label and exit — defect (R-1042, CONTESTED)
10. A `catch` of `Exception` does not take an exit compiled (R-1040) — the code generator: label and exit — defect (R-1040)
11. An exit after its label block has completed is an uncaught `LabelExit` that ends the program (R-1041) — the code generator: label and exit — defect (R-1041, CONTESTED)
12. A `finally` clause on the exit's way does not run (R-890) — the code generator: label and exit — defect (R-890)
13. A label block as a call's later argument fails verification (R-322) — the code generator: label and exit — defect (R-322)
14. A label block whose value joins a numeral with a number stops the code generator (R-340), though by P-50 the numeral takes the label's expected type; a program binds the numeral to a typed variable first — the code generator: label and exit — defect (R-340)
15. Test `compiler_tests/LabelExitCompiled`, which fails with 'Can't compile Label' without the two methods — the code generator: label and exit — tests
16. Detail in `rung-label-exit/REPORT.md` — the code generator: label and exit — pointer

Overlap:
- 1, 3, 5: F-351 ("commits the transaction on an exit, a `LabelExit`, and throws the exit on"); F-401 (the exit through an `atomic` block); F-87 (the checker's contexts include "a `label` body and each value that an `exit` gives"); F-393 (a local variable at a label, `rung-label-local-verify`). Searched [LabelExit], [label].
- 4: none found. Searched [forked arms], [first arm].
- 8: none found. Searched [curator has not decided them] with [label].
- 9, 11: F-401 ("Neither path tells an exit to an enclosing label from one to a label block that has completed … (R-1041)"). Searched [R-1040], [R-1041], [R-1042].
- 10: none found in FACTS. The scout quotes `compiler.md:151` "Under walk, a `catch` clause of the library's `LabelException` takes it", where the entry names `Exception`; reported, not judged.
- 12: F-315 ("the `finally` clause does not run (R-890)"). Searched [R-890].
- 13: F-374 ("with the block's limits (R-322)"). Searched [R-322].
- 14: F-37 ("fails in code generation, with a size or without (R-340)"). Searched [R-340].
- 7: F-352 (`label` (R-81) among the scratch tree's hacks). Searched [R-81].

Checks: sound as checked; R-81 FIXED; R-322, R-340, R-890, R-1040 NEGATIVE-VERIFIED; R-1041, R-1042 CONTESTED, which the entry calls "chosen … the curator has not decided", agree by the scout.

Shape: mostly a defect: one subject (the code generator: label and exit) with six rows and three undecided choices.
Title: compiled `label` and `exit` by a thrown `LabelExit`; the body serves it, but half of it lists rows.
~~~

### F-374
- The map's line: F-374 · split: keeps "the compiled runtime: the cells of mutable variables and var fields" (owner) · parts: "the compiled runtime: transactions and atomic expressions" (7 with 8) to F-351, copying 12, 13 · defects: R-641 (5); R-322 (7); R-112 (10) · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: R-cells "the compiled runtime: the cells of mutable variables and var fields", owner F-374 (claims 1, 2, 3, 4, 5, 6, 9, 10, 11, 12, 13); R-tx "the compiled runtime: transactions and atomic expressions", owner F-351 (claims 7, 8).
- A part goes to another entry: claim 7, subject "the compiled runtime: transactions and atomic expressions", owner F-351, to F-351 (in this chunk).
- Defect: claim 5, ledger row 641.
- Defect: claim 7, ledger row 322.
- Defect: claim 10, ledger row 112.
- Group of overlap O2, "The transaction check on a mutable local": the check at each use of a mutable local in a loop (R-641); with F-12 (in this chunk), F-40 (not in this chunk, chunk sizes), F-358 (in this chunk).
- Group of overlap O19, "Exits and transactions": an exit out of an atomic block (R-1041, R-322); with F-351 (in this chunk), F-373 (in this chunk), F-401 (in this chunk).
- Group of overlap O79, "Equality": =/=, SEQV, Number's equality; with F-131 (not in this chunk, chunk integers), F-280 (not in this chunk, chunk integers), F-324 (not in this chunk, chunk integers), F-326 (not in this chunk, chunk integers), F-328 (not in this chunk, chunk natives), F-341 (not in this chunk, chunk numerals), F-343 (not in this chunk, chunk numerals), F-366 (not in this chunk, chunk numerals).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role mechanism, serves 1, fate stays
  - claim 3: role claim, fate stays
  - claim 4: role requirement, serves 1, fate stays
  - claim 5: role requirement, serves 1, fate stays
  - claim 6: role condition, serves 1, fate stays
  - claim 7: role claim, fate move F-351
  - claim 8: role condition, serves 7, fate move F-351
  - claim 9: role requirement, serves 1, fate stays
  - claim 10: role condition, serves 1, fate stays
  - claim 11: role requirement, serves 10, fate stays
  - claim 12: role evidence, serves 1, 2, 7, fate stays, copies F-351
  - claim 13: role evidence, serves 1, 7, fate stays, copies F-351
- Its claims, from evidence/claims-landed.md, word for word:

~~~
## F-374, "A compiled object's `var` field lives in a cell that the object holds, and an atomic ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-landed-3.md): F-374 · split: keeps "the compiled runtime: the cells of mutable variables and var fields" (owner) · parts: "the compiled runtime: transactions and atomic expressions" (7, 8) to F-351 · out: history 4; detail 11 · defects: R-641 (5); R-1043 (8); R-112 (10).
- Now: F-374 · split: keeps "the compiled runtime: the cells of mutable variables and var fields" (owner) · parts: "the compiled runtime: transactions and atomic expressions" (7 with 8) to F-351, copying 12, 13 · defects: R-641 (5); R-322 (7); R-112 (10) · refreshed.
- Claims:
  - c1 · property · claim · the compiled runtime: the cells of mutable variables and var fields · On the compiled path a `var` value parameter or `var` field of an object is a `MutableFValue` cell in a `public final` JVM field, made by the constructor → stays
  - c2 · property · mechanism of c1 · the compiled runtime: the cells of mutable variables and var fields · Each read and write checks `BaseTask.inATransaction()` and goes through the transaction or the cell, by the code of a top-level `var`, and a loop body or function expression in the object's method captures the cell → stays
  - c3 · choice · claim · the compiled runtime: the cells of mutable variables and var fields · The batch's planner chose the cell as a default, and the curator has not decided it → stays
  - c4 · property (on 2026-11-24 history) · requirement of c1 · the compiled runtime: the cells of mutable variables and var fields · So an `atomic` block tracks a `var` field. → stays
  - c5 · defect · requirement of c1 · the compiled runtime: the cells of mutable variables and var fields · Every access of a `var` field pays the transaction check, outside `atomic` too (R-641) → stays; description to R-641
  - c6 · property · condition of c1 · the compiled runtime: the cells of mutable variables and var fields · A field without `var` holds its value and has no check → stays
  - c7 · property · claim · the compiled runtime: transactions and atomic expressions · `atomic e` is compiled by `CodeGen.forAtomicBlock` on the block that holds `e`, with the block's limits (R-322). → moves to F-351; description to R-322
  - c8 · pointer (on 2026-11-24 defect) · condition of c7 · the compiled runtime: transactions and atomic expressions · F-380 gives how a numeral in an atomic expression's value or body converts. → moves to F-351
  - c9 · property · requirement of c1 · the compiled runtime: the cells of mutable variables and var fields · So a change of the transaction's variable code reaches fields with no second edit, and a new kind of nested context must capture a var field's cell as it does a top-level `var`'s → stays
  - c10 · defect · condition of c1 · the compiled runtime: the cells of mutable variables and var fields · A `value` object with a `var` field, which the specification forbids and nothing refuses (R-112), is not strictly equivalent to another built alike: `V(1) === V(1)` is `false` → stays; description to R-112
  - c11 · detail · requirement of c10 · the compiled runtime: the cells of mutable variables and var fields · The one library declares one such object, `Lazy` (`Library/Lazy.fss:18`) → stays
  - c12 · tests · evidence of c1, c2, c7 · the compiled runtime: the cells of mutable variables and var fields · Tests: three compiled tests → stays; copied to F-351
  - c13 · pointer · evidence of c1, c7 · the compiled runtime: the cells of mutable variables and var fields · Detail in `rung-atomic-expr-field/REPORT.md` → stays; copied to F-351
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-landed-3.md`, F-374; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: several subjects. Title: a compiled object's `var` field lives in a cell (c1), and an atomic expression is its body in an atomic block (c7), F-351's subject.
- Note: c4 lost its fixed row at the base and states what the cell means for `atomic`, so it stays. c11 (the one library's `Lazy` is such an object) says where c10 bites; on 2026-11-24 it went "to the report", which the rules no longer allow, and it stays. c8 is a pointer at the base (R-1043 fixed).
~~~

### F-401
- The map's line: F-401 · rewritten in place: "the compiled runtime: transactions and atomic expressions" (owner F-351) · defects: R-1041 (5) · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: R-tx "the compiled runtime: transactions and atomic expressions", owner F-351 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9).
- Defect: claim 5, ledger row 1041.
- Group of overlap O19, "Exits and transactions": an exit out of an atomic block (R-1041, R-322); with F-351 (in this chunk), F-373 (in this chunk), F-374 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role mechanism, serves 1, fate stays
  - claim 3: role condition, serves 1, fate stays
  - claim 4: role condition, serves 1, fate stays
  - claim 5: role condition, serves 1, fate stays
  - claim 6: role claim, fate stays
  - claim 7: role requirement, serves 1, fate stays
  - claim 8: role evidence, serves 1, 6, fate stays
  - claim 9: role evidence, serves 1, 6, fate stays
- Its claims, from evidence/claims-landed.md, word for word:

~~~
## F-401, "An exit out of an `atomic` block commits the block's transaction and keeps its writes, on ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-landed-3.md): F-401 · rewritten in place: "the compiled runtime: transactions and atomic expressions" (owner F-351) · out: detail 2 · defects: R-1041 (5); R-1110, R-1111 (6).
- Now: F-401 · rewritten in place: "the compiled runtime: transactions and atomic expressions" (owner F-351) · defects: R-1041 (5) · refreshed.
- Claims:
  - c1 · property · claim · the compiled runtime: transactions and atomic expressions · An exit out of an `atomic` block commits the block's transaction and keeps its writes, on both paths → stays
  - c2 · detail · mechanism of c1 · the compiled runtime: transactions and atomic expressions · Compiled, `BaseTask.leaveTransaction` commits on a `LabelExit` as `endTransaction` does; walk's `FortressTaskRunner.doItOnce` commits on a `LabelException` as at a normal end (with lines) → stays
  - c3 · property · condition of c1 · the compiled runtime: transactions and atomic expressions · A commit that fails runs the block again, and an exception other than an exit still discards the writes → stays
  - c4 · property · condition of c1 · the compiled runtime: transactions and atomic expressions · A nested block's commit hands its writes to the outer one, whose commit on the same exit stores them → stays
  - c5 · defect · condition of c1 · the compiled runtime: transactions and atomic expressions · Neither path tells an exit to an enclosing label from one to a completed label block, so such a late exit also commits the atomic blocks it passes (R-1041) → stays; description to R-1041
  - c6 · property (on 2026-11-24 defect) · claim · the compiled runtime: transactions and atomic expressions · Under walk a `tryatomic` block that no `atomic` block encloses runs the same `doItOnce` and passes an exit and a Fortress exception out as they are, so the exit reaches its label with the writes kept and a `catch` takes the exception with them discarded. → stays
  - c7 · property · requirement of c1 · the compiled runtime: transactions and atomic expressions · So a program may exit out of an atomic block (`atomic.tex:59-63`) → stays
  - c8 · tests · evidence of c1, c6 · the compiled runtime: transactions and atomic expressions · Tests: two for the exit on each path, two for `tryatomic` under walk. → stays
  - c9 · pointer · evidence of c1, c6 · the compiled runtime: transactions and atomic expressions · Detail in `rung-exit-out-of-atomic/REPORT.md` → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-landed-3.md`, F-401; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: an exit out of an `atomic` block commits its transaction and keeps its writes, on both paths (c1); the body serves it.
- Note: c6 is a property at the base (R-1110 and R-1111 fixed). c2 names the two handlers, the route a worker needs.
~~~

### F-179
- The map's line: F-179 · stays as it is: "the repository: two runtimes" (owner).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: P-runtimes "the repository: two runtimes", owner F-179 (claims 1, 2, 3).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
- Its claims, from claims-arrays.md, word for word:

~~~
## F-179, "Tasks and transactions are implemented twice, in `interpreter/evaluator/` and in `runtimeSystem/`, independently."

- Claims:
  1. [property] {the repository: two runtimes} Tasks and transactions are implemented twice, in `interpreter/evaluator/` and `runtimeSystem/`, independently.
  2. [property] {the repository: two runtimes} A fix in one copy does not reach the other: R-302's fix is in the compiled copy only.
  3. [pointer] Detail in `coordinator/map/modules-and-phases.md`, "B.11".
- Overlaps:
  - 1: none in FACTS [runtimeSystem names it for other questions]; the skill's `SKILL.md:111` says it word for word (scout 5).
  - 2: none found [R-302].
- Checks: directories found; R-302 FIXED, consistent (scout 4). No stale finding.
- Shape: one subject (the repository: two runtimes).
- Title: states the fact; the body serves it.
~~~

