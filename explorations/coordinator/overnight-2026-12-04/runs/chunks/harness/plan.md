<!-- The plan of the re-sort's chunk "harness" (29 entries of FACTS), from the sorting map of 2026-12-02, for its run beside the other chunks on the night of 2026-12-04: its receivers and givers outside the chunk by hand, then the map's lines for each entry by map-lines.py; the clarity workflow's re-sort mode reads it (tools/record-clarity/resort.md). -->

# The plan of the chunk "harness"

The chunk is the sorting map's "The harness, the tools, the specification's texts and the repository" (`explorations/coordinator/sorting-map-2026-12-02/MAP.md`, section 6), 29 entries, first in the map's order of application. Tonight, 2026-12-04, the twelve chunks run side by side, so no other chunk's run has written a part into this chunk, and none will before this run ends; the pilot's chunk, `inference`, gives none to it and takes none from it. Each part that crosses chunks is written once, by the chunk that holds the receiver (`explorations/coordinator/overnight-2026-12-04/briefs/P01-chunk-plans.md`, "The problem"). This chunk holds the receiver of each of its three crossing parts, so its writer writes all three.

Since the map's base, `274357bd3`, the chunk's entries and its two givers changed as a word diff of each line shows, reading `row N` as `R-N`:

- Only in their row citations: F-237, F-99, F-107, F-283, F-383, F-319, F-371 and F-182, and the givers F-9 and F-416.
- **F-239 changed beyond its row citations** (commit `35ab5ace9`, "R-746 filed as review-queue item 631, needed by Q-walk; F-239 and R-746 no longer say that the reading waits for review"). Its claim 5 now reads "(`Specification/basic/expressions/if.tex:54`; R-746, walk's departure)", and its claim 6, which the claims file below gives as "This reading is a default, the coordinator's call at climb batch 16", now reads "The reading is the coordinator's choice at climb batch 16, after the team's tests `maybeTest` and `naturalsTest`, which write `if` on a `Maybe`." Take claims 5 and 6 from the entry's text, not from the claims file. The map's line for F-239 (rewritten in place, every claim stays) holds as it is.
- The other 20 are unchanged.

## Receivers: entries outside the chunk that take a claim from it

None. No entry of this chunk gives a claim to an entry outside it: `map.json`'s `cross_chunk_parts` holds no row whose `from_chunk` is `harness`. The one part that leaves an entry of the chunk stays inside it: F-104's claim 1 goes to F-98 ("the harness: check keys"). No entry of the chunk is merged into another.

## Givers: entries outside the chunk that send a claim to it

Add each claim to its taking entry, from the giver's words below, which are its text at the base (the base wrote `row 833` and `row 26` where the entries now write `R-833` and `R-26`; nothing else differs). The giver keeps the claim: its own chunk, running beside this one, does not cut it, and the applier cuts it once this chunk has landed, and repoints then each pointer that cites the giver for it. F-7, F-182 and F-100 each take a claim here, so each goes to rewrite; F-182 and F-100 are rewritten by the map in any case, and F-7, which the map keeps as it is, is rewritten for this claim alone.

- **F-9**, of the chunk runtime (its subject's owner is F-396), sends its claims 6 and 7 to **F-7**, the owner of "walk: no static checking". F-9's words: "P-12 has walk run the checker on its own programs after the switch-over, and walk cannot do so as it stands: it runs with type checking and the Scala checker off, the Java checker is gone (`compiler/StaticChecker.java:228-229`)" (claim 6, a defect that names no row in F-9), "and it has no case for the `CoercionInvocation` nodes that the checker inserts, by reading (R-833)" (claim 7, a condition). F-9's claim 5, the pointer to P-12, stays in F-9; the map copies nothing with the part, and F-9 holds no test or report pointer that serves claims 6 and 7 (`runs/chunks/runtime/plan.md`, which names the same part, kept in F-9 tonight). Two things for the writer: R-833's own claim already states claim 6 ("walk runs with type checking and the Scala checker off, the Java checker is gone, and walk has no case for the checker's `CoercionInvocation` nodes"; R-833 is NEGATIVE-VERIFIED), so claim 6 can stand in F-7 as a pointer to R-833 by `resort.md`'s rule on rows, not as a defect for a new row; and F-7 already says "Walk switches the checker off, and no switch turns it on", which claim 6 restates in part.
- **F-416**, of the chunk classes (it keeps "both paths: an object expression's own members"), sends its claims 1 and 2 to **F-182**, the owner of "the checker: declarations that neither path builds", copying claims 9 and 10. F-416's words: "The front end accepts a `dim` without its `default` clause … A `dim Length` gives the declaration no default unit" (claim 1), "the compiled checker refuses any `dim` (R-26)" (claim 2, the condition of claim 1). The copies: claim 9's test of it, `tests/DimWithoutDefaultWalk.fss`, and claim 10's pointer, `compile-ladder/rung-front-end-build/REPORT.md`, "What changed and why, row by row". F-182 does not state it today. The map's section 8 leaves open whether a `dim` belongs with F-182's declarations (`type` alias, `test`, `property`), since walk accepts a `dim` and only the compiled checker refuses it, where F-182's three stop both paths in the index builder; R-26 says that dimensions and units are not built. Settle it by `resort.md`'s rule on subjects; if the claim fits no entry of the chunk, say so in `proposals.md` and keep it out of F-182, and F-416 then keeps it, since no other chunk writes it tonight.
- **F-416** also sends its claim 8 to **F-100**, the owner of "the tools: the build and the caches", copying claims 9 and 10. F-416's words: "`RatsUtil.getTempDir` deletes its `fortress<random>rats` folder by a shutdown hook, so only a JVM killed without its hooks, as by `timeout -k`, leaves one." The copies: claim 9's test of it, `syntax_abstractions/rats/RatsTempDirJUTest.java`, and claim 10's pointer, as above. F-100 does not state it today.

The claim numbers are the map's (`map.json`, `cross_chunk_parts`). The claims blocks of the givers are in `claims-exec.md` of 2026-11-24 for F-9 (`postmortem-2026-11-24-record-regrowth/evidence/sorting-map/`) and in the map's `evidence/claims-landed.md` for F-416; the entry's own text is the source. The chunk classes' plan for tonight keeps F-416's claims 1, 2 and 8 in F-416 and names F-182 and F-100 as their receivers (`runs/chunks/classes/plan.md`).

## Entries that the map removes, and the pointers to them from outside the chunk

The map gives four entries as not about the tree: F-112, F-162, F-166 and F-234. An entry goes by `remove F-N` once each pointer to it is cut or repointed (`resort.md`). Three pointers to them lie outside this chunk:

- F-271 (chunk inference) cites F-166: "The paper is later than both the specification and the team's restart (F-166)." F-271 thereby already holds F-166's claim 6, "The type group's POPL 2019 paper is later than both (F-271)", whose subject F-271 owns, so the removal loses no claim there.
- P-25 cites F-166 ("The restart is a new specification that the team began in 2012 and left unfinished (F-166)"), and P-150 cites F-234 ("would save too little of the workers' time to be worth building (F-234)"); review-queue item 249 names F-234 too.

The writer does not write F-271, P-25 or P-150: F-271 is another chunk's, and POSITIONS is out of scope tonight (`GOAL.md`). Where it removes F-166 or F-234, it lists each of these pointers in `proposals.md` for the applier. Since P-25 and P-150 cite these entries as their ground, the assessor first weighs the map's "not about the tree" against the removal test of 2026-12-03 (a claim that changes no decision of the coordinator or a worker); a removal that would leave a decision's pointer dangling waits, with the entry as it stands. F-163, in this chunk, cites F-166 too ("is later on some topics (F-166)"). F-112 and F-162 are cited by no live line outside the chunk.

The removals also leave subjects: F-162 is the owner and only home entry of "the specification: the generated api listings", whose rule the skill's `references/specification.md` holds; F-166 is the owner of "the specification: the restart's standing and what the draft left unwritten", whose other home entry, F-169, stays; F-112 and F-234 are home entries of subjects that F-185 and F-99 own.

## Points that the map left open for this chunk's writer

From the map's section 8, `evidence/remains.md`, the checks of 2026-11-24 in the claims blocks below, and the map's lines. The writer settles each by a bounded read before it rewords the claim, as `resort.md` says; where no read settles it, the claim stays as it stands and the question goes to `proposals.md`. The checks were not read again since 2026-11-24 for F-237, F-100, F-102 and F-185 (`remains.md`, section 6).

- The whole chunk: the harness pilot of 2026-11-24 ran no claim that needs a build or a test, and no source read the behavioural claims of the specification's chunk against the tree, so "sound as checked" means only that the cited items exist; that reaches F-162, F-165, F-166, F-169, F-319 and F-371 (`claims-spec.md` of 2026-11-24). F-163's and F-383's blocks are the refresh's (`evidence/claims-spec.md`, `evidence/claims-harness.md`).
- F-237, claim 1: beyond its support, stated as established where PLAN gave the place as the coordinator's default; section 8 asks whether its design is a worker's choice or the coordinator's. Its claim 6 is cut by the map.
- F-100: claim 1 false today (three caches folders, `caches-one` too, since `c7ba100d14`); claim 4 false today (`ant cleanCache` deletes three and restamps); claim 5 false today (`OneLibraryJUTest` calls `resetRepository` too); the build also deletes the caches at its start when its sources changed, which the entry omits; claims 3 and 6 were not run.
- F-102, claim 2: its pointer is beyond its support: F-29 does not hold the `load_exception_contains` key, F-383 does.
- F-185, claim 4: cites a thing that is gone: `TransactionJUTest.java` has no such comment, and the commented-out half is in `TestTask.java:43-44`; it names no row. Claim 5, 121 files in no test, was not counted again.
- F-165, claim 4: that the `FTypeArrayList` fix is the only piece of the Java 9 port that still runs was not checked in the tree.
- F-319, claim 9: no `.test` file was found beside the named walk tests; whether the harness needs one is open.
- F-112, claim 3: whether the rule that a rung updates a citation that it moves is the curator's decision; moot if F-112 is removed.
- Defects that name no row (`remains.md`, section 3): F-17 (1), F-98 (3), F-182 (1), F-182 (3), F-185 (4), and the incoming F-9 (6) (above). Before such a sentence is treated as a defect, the writer checks whether the team built the behaviour on purpose; if not, its description goes to a new row, and the verdict stays with the row's number.
- F-182 names rows that no other entry names (R-18, R-121, R-122, R-120): the map sends each description to its row and leaves the number in the entry.
- F-104's claim 1 moves to F-98 inside the chunk; no step judged which of F-104's tests and pointers go with it (`remains.md`, section 1).
- F-169's claim 6 is on "the specification: static numerals" (owner F-345, chunk numerals) and F-166's claim 6 on "the repository: the type group's papers" (owner F-271, chunk inference); the map keeps both where they are, so neither is a crossing part tonight.

## The entries

F-7, F-17, F-237, F-98, F-99, F-100, F-101, F-102, F-103, F-104, F-105, F-107, F-112, F-113, F-203, F-234, F-283, F-383, F-404, F-239, F-162, F-163, F-165, F-166, F-169, F-319, F-371, F-182, F-185.

## The sorting map's lines for these entries

Data from the sorting map, ../../sorting-map-2026-12-02/map.json (MAP.md beside it, sections 3 to 5), and the claims files beside it. For each entry: the map's line, which gives its disposition; the subjects of its claims, each with the entry that owns it; where each part goes; its claims as the claims file numbers them. Each other entry is marked as in this chunk or not.

### F-7
- The map's line: F-7 · stays as it is: "walk: no static checking" (owner).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: W-nocheck "walk: no static checking", owner F-7 (claims 1, 2, 3, 4, 5).
- Group of overlap O43, "The Meet Rule and cover at load": the cover search on both paths; with F-27 (not in this chunk, chunk overloading), F-80 (not in this chunk, chunk overloading), F-88 (not in this chunk, chunk classes), F-142 (not in this chunk, chunk overloading), F-145 (not in this chunk, chunk overloading), F-245 (not in this chunk, chunk overloading).
- Group of overlap O81, "If on a non-Boolean": the run-time error that walk gives; with F-239 (in this chunk).
- Sent here by the map: claim 6 of F-9 (not in this chunk, chunk runtime), subject "walk: no static checking", owner F-7.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
- Its claims, from claims-exec.md, word for word:

~~~
### F-7, "Walk and the compiled path share the parser and the phases ..."

1. Claims
   - C1. Walk and the compiled path share the parser and the phases. Subject: walk: static checking off. Kind: property.
   - C2. Walk switches the static type checker off and no switch turns it on. Subject: walk: static checking off. Kind: property.
   - C3. So under walk an ill-typed expression shows only when it runs, as a failed dispatch or another run-time error such as F-239's `if` refusal. Subject: walk: static checking off. Kind: property.
   - C4. At load walk refuses some ill-formed declarations, listed in `interpreter.md`, with evidence in F-29, F-142, F-145. Subject: walk: load checks. Kind: pointer.
   - C5. Where the paths part is in the skill's "How a program runs"; detail in `repo-internals.md`. Kind: pointer.
2. Overlaps (property): C1-C3: F-9 ["Scala checker off", walk "runs with type checking ... off"]; skill SKILL.md:72 (scout). C3: F-239 [`if` refusal]. Searched "switches the checker off", "failed dispatch": only F-7.
3. Checks: sound (scout: sources exist; SKILL.md:72 says the same). Followups: optional skill change to name F-239's error in "The phases".
4. Shape: one subject (walk: static checking off), with pointers. Title: walk and compiled share phases, only compiled runs the checker; the body serves it.
~~~

### F-17
- The map's line: F-17 · rewritten in place: "the tools: the build and the caches" (owner F-100) · defects: no row named (1) · refreshed.
- Shape: mostly a defect. Disposition: rewritten.
- Subjects of its claims: T-build "the tools: the build and the caches", owner F-100 (claims 1, 2, 3, 4).
- Defect: claim 1, ledger row .
- Group of overlap O71, "Build and caches": the stamp rule, caches-one, the five jars; with F-100 (in this chunk), F-381 (not in this chunk, chunk runtime), F-404 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role requirement, fate stays
  - claim 3: fate stays
  - claim 4: fate stays
- Its claims, from claims-exec.md, word for word:

~~~
### F-17, "The bytecode cache can come up empty after a library order that reports exit 0."

1. Claims
   - C1. The bytecode cache can be empty after a library order that exits 0. Subject: the tools: build and caches. Kind: defect (no row).
   - C2. Running the same commands again, one at a time, made the jars. Kind: history.
   - C3. The cause is not known. Subject: the tools: build and caches. Kind: property.
   - C4. Check the five jars before a compiled run (`build-and-caches.md`). Kind: pointer.
2. Overlaps: C1, C3: none in FACTS (searched "bytecode cache", "five jars", "exit 0"); skill `build-and-caches.md:93` holds the check (scout). F-100 is near [`NoClassDefFoundError` until the library order refills the five jars].
3. Checks: sound (scout: source section ok).
4. Shape: mostly a defect. Title: the cache can come up empty; the body serves it.
~~~

### F-237
- The map's line: F-237 · rewritten in place: "the checker: well-formedness errors" (owner) · cut: property 6 · defects: R-776 (3) · check: beyond its support · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: C-wf "the checker: well-formedness errors", owner F-237 (claims 1, 2, 3, 4, 5, 7, 8, 9); H-values "the gate: the values of the checker count and the distance", owner F-53 (claims 6).
- Claims to move out of the entry, by kind: property 6.
- Defect: claim 3, ledger row 776.
- Today's checks: beyond its support.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate cut
  - claim 7: role mechanism, fate stays
  - claim 8: role evidence, fate stays
  - claim 9: fate stays
- Its claims, from claims-checker-3.md, word for word:

~~~
## F-237 "The well-formedness walk reports an ill-formed type whose span lies outside ..."

1. The well-formedness walk reports an ill-formed type whose span lies outside the current expression at that expression, so a broken bound of a callee's result type is reported at the call. — *the checker: well-formedness errors*; kind: **property**; overlap: none found (searched `TypeWellFormedChecker`, "ill-formed": F-121 and F-184 use it on other cases); checks: stale: stated as established, where PLAN gives the place as the coordinator's default (beyond its support).
2. Such an error is reported once per call that made the type; expressions the value flows to add none. — *the checker: well-formedness errors*; kind: **property**; overlap: none found; checks: sound (scout).
3. Of two nested calls at alike-printing static arguments, only the inner is reported; the program is still refused (R-776). — *the checker: well-formedness errors*; kind: **defect** (R-776); overlap: none found (searched "R-776"); checks: R-776 NEGATIVE-VERIFIED, agrees (scout).
4. A type ill-formed where written keeps its error at the declaration. — *the checker: well-formedness errors*; kind: **property**; overlap: none found; checks: sound (scout).
5. A local variable's right-hand side is walked first, so the error is at the call, not a later use. — *the checker: well-formedness errors*; kind: **property**; overlap: none found; checks: sound (scout).
6. In the library, by reading, reporting at the call changes no error, and the distance holds no well-formedness error. — *the harness and the gate: distance and count*; kind: **property**; overlap: F-53 (distance 0); checks: sound (scout).
7. Source: `TypeWellFormedChecker.scala`, `check`, `error`, `outside`, `within`, `SLocalVarDecl`. — kind: **detail**; checks: file found (scout).
8. Gated by six `XXXStaticArgBound*` and `XXXIllFormedTypeAtDeclarationOnce` tests. — kind: **tests**; checks: found (scout).
9. Detail in `rung-checker-abstract-callsite` report, `SKEPTIC.md`, `JUDGE.md`. — kind: **pointer**.

- Shape: one subject (the checker: well-formedness errors).
- Title: claim 1; the body serves it. Stale finding: the place of the report is a default of the coordinator's, not stated.
~~~

### F-98
- The map's line: F-98 · rewritten in place: "the harness: check keys" (owner) · defects: no row named (3) · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: H-keys "the harness: check keys", owner F-98 (claims 1, 2, 3, 4, 5).
- Defect: claim 3, ledger row .
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: role evidence, fate stays
- Its claims, from claims-harness.md, word for word:

~~~
### F-98, "The harness's `run_out_WIcontains` key is whitespace-insensitive containment."

1. Claims
   - C1. `run_out_WIcontains` collapses whitespace runs in both output and expected string. Subject: the harness and the gate: check keys. Kind: property.
   - C2. `_WImatches` collapses them in the output only. Subject: the harness and the gate: check keys. Kind: property.
   - C3. A key that `generalTestFailed` does not know sets no check, so a misspelt key checks nothing. Subject: the harness and the gate: check keys. Kind: defect (no row).
   - C4. A `run_out` with no check defaults to output containing `pass` or `PASS`. Subject: the harness and the gate: check keys. Kind: property.
   - C5. Source: `FileTests.java` lines. Kind: detail.
2. Overlaps: none in FACTS (searched "WIcontains", "run_out", "generalTestFailed"). Skill `tests-writing.md:55-65` holds C1 and C4; not C2, C3 (pilot).
3. Checks: sound (pilot, read in the code). C3 not run: the pilot lists it under "could not check".
4. Shape: one subject (check keys). Title states C1; the body serves it.
~~~

### F-99
- The map's line: F-99 · rewritten in place: "the gate: threads, heaps and JVMs" (owner) · defects: R-640 (4).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: H-threads "the gate: threads, heaps and JVMs", owner F-99 (claims 1, 2, 3, 4).
- Defect: claim 4, ledger row 640.
- Group of overlap O70, "Threads and heaps": the pin of 4 threads and testFast's 4 GB; with F-107 (in this chunk), F-203 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
- Its claims, from claims-harness.md, word for word:

~~~
### F-99, "The gate's thread count is pinned in the build file for the two suites ..."

1. Claims
   - C1. `build.xml`'s `fastTrack` and `systemShard` macros pin `FORTRESS_THREADS=4` for `testFast` and `testSystem` (P-125). Subject: the harness and the gate: threads and heaps. Kind: property.
   - C2. Without the pin the suites take the caller's count: half the CPUs if unset, or 1 under `env.sh` (F-203). Subject: the harness and the gate: threads and heaps. Kind: property.
   - C3. `fastTrack` pins `JAVA_FLAGS` to `-Xmx4g -Xss64m` because a compiled test's run step takes its heap and stacks from it. Subject: the harness and the gate: threads and heaps. Kind: property.
   - C4. With `JAVA_FLAGS` unset, `bin/run` gives 1 MB stacks, and `TimingRungT` overflowed in 8 of 12 runs (R-640). Subject: the harness and the gate: threads and heaps. Kind: defect (R-640).
2. Overlaps: C1-C2: F-203 [`FORTRESS_THREADS=1`], F-19 [`FORTRESS_THREADS` sizes the pool]; P-125; skill `tests-running.md:33`, `interpreter.md:157` (pilot). C3: F-107 [testFast gives 4 GB with 64 MB stacks]. C4: none found (searched "R-640", "TimingRungT").
3. Checks: sound (pilot: `build.xml:1257`, `:1508`; R-640 NEGATIVE-BOUNDED). Not run: the 8 of 12 (pilot).
4. Shape: one subject (threads and heaps). Title: the pin is in the build file; the body serves it.
~~~

### F-100
- The map's line: F-100 · rewritten in place: "the tools: the build and the caches" (owner) · check: false today, false today, false today · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: T-build "the tools: the build and the caches", owner F-100 (claims 1, 2, 3, 4, 5, 6, 7).
- Today's checks: false today.
- Group of overlap O71, "Build and caches": the stamp rule, caches-one, the five jars; with F-17 (in this chunk), F-381 (not in this chunk, chunk runtime), F-404 (in this chunk).
- Sent here by the map: claim 8 of F-416 (not in this chunk, chunk classes), subject "the tools: the build and the caches", owner F-100.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role mechanism, fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: fate stays
- Its claims, from claims-harness.md, word for word:

~~~
### F-100, "`ant compileAll` deletes the caches folders ... when the implementation changed ..."

1. Claims
   - C1. `ant compileAll` deletes `default_repository/caches` and `local_repository/caches`, with `global.map`, when the implementation changed, and keeps them otherwise. Subject: the tools: build and caches. Kind: property.
   - C2. It compares a folder's `implementation.stamp` with the new build's. Subject: the tools: build and caches. Kind: detail.
   - C3. After a deletion `fortress run` dies with `NoClassDefFoundError: ...GeneratorZZ32` until the library order refills the five jars, in about two minutes. Subject: the tools: build and caches. Kind: property.
   - C4. `ant cleanCache` deletes both folders whatever the stamp. Subject: the tools: build and caches. Kind: property.
   - C5. `Shell.resetRepository` empties the run's caches folder, called by `CompilerJUTest` and `LibraryJUTest` unless `fortress.junit.reset` is false, as `testFast` sets it. Subject: the tools: build and caches. Kind: property.
   - C6. A `fortress compile` after a rebuild of the compiler does not clear them. Subject: the tools: build and caches. Kind: property.
   - C7. The linker writes a missing `global.map` again, empty. Subject: the tools: build and caches. Kind: property.
2. Overlaps: C1, C3: F-17 [five jars, library order], F-404 [`compileAll` keeps the seeded caches, `caches-one`], F-381 [`caches-one`]; F-22, F-181 share `NoClassDefFoundError` only. Skill `build-and-caches.md:64-69`, `:77`, `:113-116`, `:133`; `tests-running.md:53` (pilot). C4-C7: none in FACTS (searched "cleanCache", "resetRepository", "global.map").
3. Checks: C1 false today (three folders, `caches-one` too, since `c7ba100d14`); C4 false today (deletes three and restamps); C5 false today (`OneLibraryJUTest` calls `resetRepository` too) (stale; pilot). The pilot also notes the build deletes the caches at its start when its sources changed, which the entry omits. C3, C6 not run (pilot).
4. Shape: one subject (build and caches). Title states C1; the body serves it.
~~~

### F-101
- The map's line: F-101 · stays as it is: "the tools: the build and the caches" (owner F-100).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: T-build "the tools: the build and the caches", owner F-100 (claims 1, 2, 3).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
- Its claims, from claims-harness.md, word for word:

~~~
### F-101, "`harness-one.sh` keeps its Fortress cache between calls."

1. Claims
   - C1. `harness-one.sh` keeps its cache in `<scratch-dir>.cache` between calls. Subject: the tools: harness-one cache. Kind: property.
   - C2. It reuses the cache while the built implementation and sources on the source path are those that filled it. Subject: the tools: harness-one cache. Kind: property.
   - C3. `COLD_CACHE=1` empties it first. Subject: the tools: harness-one cache. Kind: property.
2. Overlaps: none in FACTS (searched "COLD_CACHE", "harness-one.sh": F-234 names the script only). Skill `tests-running.md:101`, nearly word for word; `build-and-caches.md:71` (pilot).
3. Checks: sound; evidence kind unstated (pilot). Not run (pilot).
4. Shape: one subject. Title matches.
~~~

### F-102
- The map's line: F-102 · rewritten in place: "the harness: XXX tests and refusals at load" (owner) · check: beyond its support · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: H-xxx "the harness: XXX tests and refusals at load", owner F-102 (claims 1, 2, 3, 4, 5).
- Today's checks: beyond its support.
- Group of overlap O69, "XXX tests and refusals": the load_ key and the XXX rule; with F-103 (in this chunk), F-104 (in this chunk), F-383 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: role evidence, fate stays
- Its claims, from claims-harness.md, word for word:

~~~
### F-102, "An `XXX*.fss` in the interpreter corpus is a gated expected-failure test."

1. Claims
   - C1. `SystemJUTest` marks a `tests/` file whose name starts with `XXX` as one that must fail, and the suite goes red when it passes. Subject: the harness and the gate: XXX tests. Kind: property.
   - C2. Such a test needs a `.test` file only to name a refusal at load (F-29: the load check and its `load_exception_contains` key). Subject: the harness and the gate: XXX tests. Kind: property.
   - C3. An `XXX` test that imports an api with its component takes them from `test_library/`. Subject: the harness and the gate: test imports. Kind: property.
   - C4. The compiled corpora's rule differs (F-103). Kind: pointer.
   - C5. Source: `FileTests.java` lines; skill pointer. Kind: detail.
2. Overlaps: C1-C2: F-383 [refusal at load, `load_` keys], F-103 [`XXX` in compiled corpora]. C3: F-119 [`test_library`, other subject]. Skill `tests-writing.md:39-45`, `:72-79` (pilot).
3. Checks: C2's pointer is beyond its support: F-29 does not hold the `load_exception_contains` key; F-383 does (stale; pilot). Rest sound.
4. Shape: one subject (XXX tests). Title matches.
~~~

### F-103
- The map's line: F-103 · stays as it is: "the harness: XXX tests and refusals at load" (owner F-102).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: H-xxx "the harness: XXX tests and refusals at load", owner F-102 (claims 1, 2, 3, 4, 5).
- Group of overlap O69, "XXX tests and refusals": the load_ key and the XXX rule; with F-102 (in this chunk), F-104 (in this chunk), F-383 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
- Its claims, from claims-harness.md, word for word:

~~~
### F-103, "The `XXX` expected-failure mechanism in `compiler_tests/` and `library_tests/` cannot express ..."

1. Claims
   - C1. In `compiler_tests/` and `library_tests/` the `XXX` mechanism cannot express, in one `.test` file, a program that compiles and then fails at run time. Subject: the harness and the gate: XXX tests. Kind: property.
   - C2. The `XXX` prefix of a `.test` file's name makes every command it drives a must-fail. Subject: the harness and the gate: XXX tests. Kind: property.
   - C3. So such a defect needs two `.test` files: a plain one that drives `link`, and an `XXX` one that drives `run`. Subject: the harness and the gate: XXX tests. Kind: property.
   - C4. A compile-stage failure needs one `XXX` compile test. Subject: the harness and the gate: XXX tests. Kind: property.
   - C5. An `XXX` compile test with `compile_err_contains` whose program compiles is red: "Saw wrong failure". Subject: the harness and the gate: XXX tests. Kind: property.
2. Overlaps: F-383 [a compiled refusal test is `XXX`-named], F-102, F-104 [`XXX` component]. Searched "Saw wrong failure": only F-103. Skill `tests-writing.md:75`, `:78`, `:103-113` (pilot).
3. Checks: sound; evidence kind unstated (pilot).
4. Shape: one subject. Title matches.
~~~

### F-104
- The map's line: F-104 · split: keeps "the harness: XXX tests and refusals at load" (owner F-102) · parts: "the harness: check keys" (1) to F-98 · refreshed.
- Shape: one subject. Disposition: split.
- Subjects of its claims: H-keys "the harness: check keys", owner F-98 (claims 1); H-xxx "the harness: XXX tests and refusals at load", owner F-102 (claims 2, 3, 4, 5).
- A part goes to another entry: claim 1, subject "the harness: check keys", owner F-98, to F-98 (in this chunk).
- Group of overlap O69, "XXX tests and refusals": the load_ key and the XXX rule; with F-102 (in this chunk), F-103 (in this chunk), F-383 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate move F-98
  - claim 2: role mechanism, fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
- Its claims, from claims-harness.md, word for word:

~~~
### F-104, "A thrown `CompilerError` takes a third path through the test harness ..."

1. Claims
   - C1. The harness checks three streams of a command: output, error output and a thrown exception. Subject: the harness and the gate: check keys. Kind: property.
   - C2. `Shell` does not catch a `CompilerError` from the code generator, such as a code-generator wall. Subject: the code generator: walls. Kind: property.
   - C3. The harness reads it as an exception of the component that `tests=` names, with `compile_exception_*` keys. Subject: the harness and the gate: XXX tests. Kind: property.
   - C4. If that component's name holds `XXX`, a link or compile exception is green whatever the `.test` file is called; only an unmet key makes it red. Subject: the harness and the gate: XXX tests. Kind: property.
   - C5. A `compile_exception_contains` key pins the wall's text, so the test turns red when the wall goes or changes. Subject: the harness and the gate: XXX tests. Kind: property.
2. Overlaps: none in FACTS (searched "CompilerError", "compile_exception", "sayWhat"); F-103 near. Skill `tests-writing.md:77`, `:108`; `compiler.md:38` (pilot).
3. Checks: sound; evidence kind unstated (pilot: `Shell.java` names no `CompilerError`; 36 tests use the key and passed at batch 36).
4. Shape: one subject (XXX tests and check streams). Title matches.
~~~

### F-105
- The map's line: F-105 · stays as it is: "the gate: testSystem's shards" (owner).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: H-shards "the gate: testSystem's shards", owner F-105 (claims 1, 2, 3).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
- Its claims, from claims-harness.md, word for word:

~~~
### F-105, "`testSystem`'s four shards are one suite split by sorted index ..."

1. Claims
   - C1. `testSystem`'s four shards are one suite split by sorted index modulo 4. Subject: the harness and the gate: shards. Kind: property.
   - C2. So an added file moves every later one, and only the shards' sum compares across a corpus change. Subject: the harness and the gate: shards. Kind: property.
   - C3. `gate_compare` sums the `system-<i>` rows before it compares. Subject: the harness and the gate: shards. Kind: property.
2. Overlaps: none in FACTS (searched "gate_compare", "shard": F-234 names the shards' JVMs). Skill `tests-running.md:7`, `:41` (pilot).
3. Checks: sound (pilot, read in the code).
4. Shape: one subject. Title matches.
~~~

### F-107
- The map's line: F-107 · rewritten in place: "the gate: threads, heaps and JVMs" (owner F-99) · cut: history 7 · defects: R-67 (2) · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: H-threads "the gate: threads, heaps and JVMs", owner F-99 (claims 1, 2, 3, 4, 5, 6, 7).
- Claims to move out of the entry, by kind: history 7.
- Defect: claim 2, ledger row 67.
- Group of overlap O70, "Threads and heaps": the pin of 4 threads and testFast's 4 GB; with F-99 (in this chunk), F-203 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: role history, fate cut
- Its claims, from claims-harness.md, word for word:

~~~
### F-107, "Three heaps run the interpreter ..."

1. Claims
   - C1. Three heaps run the interpreter, and a gated test can pass at two and die at the third. Subject: the harness and the gate: threads and heaps. Kind: property.
   - C2. `bin/fortress` gives walk 256 MB unless `JAVA_FLAGS` is set (R-67: a 2M-element array exhausts it). Subject: the harness and the gate: threads and heaps. Kind: defect (R-67).
   - C3. The harness runs walk tests in its JUnit JVM at 768 MB. Subject: the harness and the gate: threads and heaps. Kind: property.
   - C4. `env.sh` and the setup lines set 4 GB with 64 MB stacks. Subject: the harness and the gate: threads and heaps. Kind: property.
   - C5. Measure a claim about a walk failure near a memory limit at 256 MB. Subject: the harness and the gate: threads and heaps. Kind: property.
   - C6. A compiled run gets 1536 MB from `bin/run` unless `JAVA_FLAGS` is set, and `testFast` gives its run step 4 GB (F-99). Subject: the harness and the gate: threads and heaps. Kind: property.
   - C7. `IntSemanticsRungI.fss`, before its repair, passed at 4 GB and 768 MB and died at 256 MB. Kind: history.
2. Overlaps: C1-C5: F-99 [`JAVA_FLAGS`, 4 GB], F-203 [`env.sh` sets `JAVA_FLAGS`]; F-140, F-146, F-222 [R-67]. Skill `interpreter.md:156` nearly whole; `tests-running.md:33` (pilot). C6: F-99; not in the skill (pilot).
3. Checks: sound (pilot: `bin/fortress:28-29`, `build.xml:141`, `env.sh:8`, `bin/run:33-34`; R-67 agrees).
4. Shape: one subject (threads and heaps). Title matches.
~~~

### F-112
- The map's line: F-112 · not about the tree: the skill's `tests-writing.md` gives the rule · cut: history 5 · refreshed.
- Shape: not about the tree. Disposition: not about the tree.
- Subjects of its claims: H-corpora "the harness: the two test corpora", owner F-185 (claims 1, 2, 3, 4, 5, 6).
- Claims to move out of the entry, by kind: history 5.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: role evidence, fate stays
  - claim 5: role history, fate cut
  - claim 6: fate stays
- Its claims, from claims-harness.md, word for word:

~~~
### F-112, "The test corpora cite the specification by file and section, never by line."

1. Claims
   - C1. The test corpora cite the specification by file and section, never by line. Subject: the repository: specification citations in tests. Kind: property.
   - C2. A test names the cited section's heading, and in the library chapters the trait or method entry. Subject: the repository: specification citations in tests. Kind: property.
   - C3. A rung that renames or removes a cited section updates the citation in the same commit. Subject: the repository: specification citations in tests. Kind: choice.
   - C4. The grep over five corpora prints nothing; one bare `:400-401` stays in `IntLiteralWrapRepairR2.fss`. Kind: detail.
   - C5. Source: the one-time strip, commit `dc0eee2fe`. Kind: history.
   - C6. The skill gives the rule (`tests-writing.md`). Kind: pointer.
2. Overlaps: none in FACTS (searched "dc0eee2fe", "by line"; ".tex:" lists the entries that themselves cite by line). Skill `tests-writing.md:139`, `specification.md:62` (pilot). C3 is a worker rule (pilot: ownership fails); whether the curator decided it, no source says.
3. Checks: sound (pilot: the grep still prints nothing, also over `one_library_tests`).
4. Shape: about how the project works and not about the tree, in part; one subject. Title matches; C3 and C5 do not serve it.
~~~

### F-113
- The map's line: F-113 · stays as it is: "the harness: another build's caches" (owner).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: H-caches "the harness: another build's caches", owner F-113 (claims 1, 2, 3, 4).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
- Its claims, from claims-harness.md, word for word:

~~~
### F-113, "A harness run against another build's classes must point `FORTRESS_CACHES` at that build's caches ..."

1. Claims
   - C1. A harness run against another build's classes must set `FORTRESS_CACHES` as well as `-Dfortress.caches`. Subject: the harness and the gate: caches of another build. Kind: property.
   - C2. A `.test` file's `run` step is a separate `bin/fortress run` whose class path comes from `FORTRESS_CACHES`. Subject: the harness and the gate: caches of another build. Kind: property.
   - C3. Without it the run fails "Could not load ... Resource not found". Subject: the harness and the gate: caches of another build. Kind: property.
   - C4. The run step runs no checker code, so the tree's own classes serve it. Subject: the harness and the gate: caches of another build. Kind: property.
2. Overlaps: none in FACTS (searched "FORTRESS_CACHES"). Skill `worktrees.md:71`, whole (pilot).
3. Checks: sound by the skill and `bin/run_classpath`; evidence kind unstated: the cited report section records a run with the variable set, not the failure without it (pilot). C3 not run (pilot).
4. Shape: one subject. Title matches.
~~~

### F-203
- The map's line: F-203 · stays as it is: "the gate: threads, heaps and JVMs" (owner F-99) · refreshed (was split).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: H-threads "the gate: threads, heaps and JVMs", owner F-99 (claims 1, 2, 3, 4, 5, 6).
- Group of overlap O70, "Threads and heaps": the pin of 4 threads and testFast's 4 GB; with F-99 (in this chunk), F-107 (in this chunk).
- Group of overlap O72, "Step 7": the interpreter's suite on the compiled path; with F-97 (not in this chunk, chunk runtime), F-109 (not in this chunk, chunk runtime).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: role mechanism, fate stays
  - claim 5: role condition, fate stays
  - claim 6: fate stays
- Its claims, from claims-harness.md, word for word:

~~~
### F-203, "`explorations/experiment/env.sh` sets up a shell for the gate's runners ..."

1. Claims
   - C1. `env.sh` sets `FORTRESS_HOME` two folders above itself, replacing any value, so sourcing another tree's `env.sh` runs that tree's code. Subject: the tools: env.sh. Kind: property.
   - C2. It sets the JDK, `FORTRESS_THREADS=1` and `JAVA_FLAGS`, and unsets `JAVA_TOOL_OPTIONS`. Subject: the tools: env.sh. Kind: property.
   - C3. It deletes a `/tmp/fortress*rats` parser folder only if idle an hour and older than every running `java`, so it does not break a live run. Subject: the tools: env.sh. Kind: property.
   - C4. The ladder's drivers source it, each sets its own `JAVA_FLAGS` after, and step 7 gives its copies their tree's `env.sh`. Subject: the tools: env.sh. Kind: detail.
   - C5. The two stages' `run.sh` do not source it; their headers tell the caller to. Subject: the tools: checker-count and distance stages. Kind: property.
   - C6. A worker does not source it, but uses the skill's setup lines. Kind: choice.
2. Overlaps: C1-C2: F-99 [1 under `env.sh`], F-107 [`env.sh` sets 4 GB]; skill `build-and-caches.md:15-33`, `:25` (pilot). C4: F-97 [step 7]. C3: none found (searched "rats").
3. Checks: sound (pilot: `env.sh:4-8`, `:12-20`, the drivers' lines). C3's live-run claim not run (pilot).
4. Shape: one subject (env.sh), with a worker rule. Title matches; C4 and C6 are detail and a rule.
~~~

### F-234
- The map's line: F-234 · not about the tree: how workers run commands, one measurement · refreshed.
- Shape: not about the tree. Disposition: not about the tree.
- Subjects of its claims: H-threads "the gate: threads, heaps and JVMs", owner F-99 (claims 1, 2, 3, 4, 5).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role claim, fate stays
  - claim 4: fate stays
  - claim 5: role evidence, fate stays
- Its claims, from claims-harness.md, word for word:

~~~
### F-234, "A Fortress command that a worker types itself ... starts a fresh JVM ..."

1. Claims
   - C1. A Fortress command that a worker types starts a fresh JVM, whose start costs too little to pay for a resident compiler. Subject: the tools: fresh JVM cost. Kind: property.
   - C2. The suites start one JVM per test class and per `testSystem` shard, and run each test file inside it; only a compiled run step and a `.sh` test start another process. Subject: the harness and the gate: JVMs of the suites. Kind: property.
   - C3. Over 267 worker transcripts, one-off commands took 17.5 % of shell wall time, suites, builds and stages 47.8 %. Kind: detail.
   - C4. Over the whole running time one-off commands took 6.4 % (11.6 % at most), and removing JVM start-up would save at most 1.8 % (P-150). Subject: the tools: fresh JVM cost. Kind: property.
   - C5. What runs inside the suites and stages was not measured. Subject: the tools: fresh JVM cost. Kind: plan.
2. Overlaps: none in FACTS (searched "resident compiler", "P-150", "fresh JVM"); P-150 points here (pilot).
3. Checks: sound, measured, bounded to one measurement (pilot). Ownership fails: two subjects (pilot).
4. Shape: several subjects (fresh JVM cost; JVMs of the suites); about how the project works as much as the tree. Title matches C1.
~~~

### F-283
- The map's line: F-283 · rewritten in place: "the harness: the team's demos outside the gate" (owner) · defects: R-986 (4); R-817 (5) · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: H-demos "the harness: the team's demos outside the gate", owner F-283 (claims 1, 2, 3, 4, 5, 6).
- Defect: claim 4, ledger row 986.
- Defect: claim 5, ledger row 817.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role condition, fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: role evidence, fate stays
- Its claims, from claims-harness.md, word for word:

~~~
### F-283, "The 52 programs of the team's `DemoTests` reach their end under walk."

1. Claims
   - C1. The 52 programs of `DemoTests` each exit 0 under walk and print no "fail", within 600 s on an empty input. Subject: walk: team demos. Kind: property.
   - C2. `wordcount2` runs from the tree's root and `tennisRanking` gets three files. Kind: detail.
   - C3. The demos run in no suite, so a batch that changes walk or its library runs them again (P-79). Subject: the harness and the gate: outside the gate. Kind: pointer.
   - C4. `Generator2Demo`'s random arrays can overflow in `PROD`, and one such stop is not a regression (R-986). Subject: walk: team demos. Kind: defect (R-986).
   - C5. The compiled checker still refuses `trips.fss` (R-817). Subject: the checker: team demos. Kind: defect (R-817).
   - C6. No gated test; the driver's output on `4445d848b` is 'demos: 52 run, 52 reached their end'. Kind: detail.
2. Overlaps: none in FACTS (searched "DemoTests", "row 986", "row 817"); P-79; skill `tests-running.md:58-63` (pilot).
3. Checks: sound (pilot: R-986 and R-817 NEGATIVE-BOUNDED agree; batch 36's gather printed the same line).
4. Shape: one subject (team demos) with a compiled defect beside it. Title matches.
~~~

### F-383
- The map's line: F-383 · stays as it is: "the harness: XXX tests and refusals at load" (owner F-102) · defects: R-1160 (2) · refreshed.
- Shape: one subject. Disposition: stays.
- Subjects of its claims: H-xxx "the harness: XXX tests and refusals at load", owner F-102 (claims 1, 2, 3, 4, 5, 6, 7).
- Defect: claim 2, ledger row 1160.
- Group of overlap O69, "XXX tests and refusals": the load_ key and the XXX rule; with F-102 (in this chunk), F-103 (in this chunk), F-104 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role mechanism, serves 1, fate stays
  - claim 3: role claim, fate stays
  - claim 4: role requirement, serves 1, fate stays
  - claim 5: role claim, fate stays
  - claim 6: role evidence, serves 1, fate stays
  - claim 7: role evidence, serves 1, 5, fate stays
- Its claims, from evidence/claims-harness.md, word for word:

~~~
## F-383, "Walk's harness counts a static error that a phase after the parse raises before the run ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-harness.md): F-383 · stays as it is: "the harness: XXX tests and refusals at load" (owner F-102).
- Now: F-383 · stays as it is: "the harness: XXX tests and refusals at load" (owner F-102) · defects: R-1160 (2) · refreshed.
- Claims:
  - c1 · property · claim · the harness: XXX tests and refusals at load · Walk's harness counts a static error that a phase after the parse raises before the run as a refusal at load, so a walk `.test` whose `load_` keys expect one passes on it; a refusal of the parser's syntax check is reported 'Failed after load'. → stays
  - c2 · tests · mechanism of c1 · the harness: XXX tests and refusals at load · `InterpreterTest.thrownAtLoad` counts a `StaticError` in the cause chain or a frame of `Driver.evalComponent`; the syntax check's refusal reaches it as a `ProgramError` of the parse (R-1160). → stays; description to R-1160
  - c3 · property · claim · the harness: XXX tests and refusals at load · A compiled refusal test is still `XXX`-named: a plain compile test is red whenever the compile reports errors. → stays
  - c4 · property · requirement of c1 · the harness: XXX tests and refusals at load · So no plain walk test asserts such a refusal; a compiled test does, as `XXXObjectMethodAfterObjectExpr.test`. → stays
  - c5 · property · claim · the harness: XXX tests and refusals at load · A failure that the library raises with `fail` prints `FAIL:` before it throws, and the harness fails a plain test whose output holds `FAIL`; so a walk test asserts such a failure only as a stop at load, with `load_exception_contains=FailCalled`. → stays
  - c6 · tests · evidence of c1 · the harness: XXX tests and refusals at load · Test `tests/TypecaseUndefinedArmWalk.test`. → stays
  - c7 · pointer · evidence of c1, c5 · the harness: XXX tests and refusals at load · Detail in the `rung-typecase-unbound-arm` and `rung-library-arrays-strings` reports. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-harness.md`, F-383; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: what walk's harness counts as a refusal at load, and how a refusal or a library failure is asserted (c1, c3, c5); the body serves it.
~~~

### F-404
- The map's line: F-404 · stays as it is: "the tools: the build and the caches" (owner F-100) · refreshed (was rewritten).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: T-build "the tools: the build and the caches", owner F-100 (claims 1, 2, 3, 4).
- Group of overlap O21, "Library selection and the one library compiled": FORTRESS_LIBRARY=one, the fourteen compiled to jars, the departures by row (1098, 1101, 1103, 1137); with F-9 (not in this chunk, chunk runtime), F-34 (not in this chunk, chunk runtime), F-288 (not in this chunk, chunk export), F-293 (not in this chunk, chunk natives), F-296 (not in this chunk, chunk overloading), F-336 (not in this chunk, chunk natives), F-352 (not in this chunk, chunk runtime), F-353 (not in this chunk, chunk runtime), F-381 (not in this chunk, chunk runtime), F-388 (not in this chunk, chunk integers), F-390 (not in this chunk, chunk runtime), F-396 (not in this chunk, chunk runtime), F-410 (not in this chunk, chunk runtime).
- Group of overlap O71, "Build and caches": the stamp rule, caches-one, the five jars; with F-17 (in this chunk), F-100 (in this chunk), F-381 (not in this chunk, chunk runtime).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role requirement, fate stays
  - claim 4: role evidence, fate stays
- Its claims, from claims-harness.md, word for word:

~~~
### F-404, "`explorations/coordinator/tools/seed-worktree.sh` copies `ProjectFortress/build` and ... `build-one` ..."

1. Claims
   - C1. `seed-worktree.sh` copies `ProjectFortress/build` and, where present, `build-one` with `caches-one`, so a seeded worktree's first `ant` target keeps the seeded caches. Subject: the tools: seed-worktree. Kind: property.
   - C2. The implementation's stamp covers `build-one`. Subject: the tools: build and caches. Kind: property.
   - C3. Without the copy, the first target rebuilds the Scala and empties both caches, and a compiled run under the one library stops with a `java.lang.Error`. Kind: history.
   - C4. No test; in such a worktree the first `ant compileAll` prints '... left them? yes' (`88f286dc30`). Kind: detail.
2. Overlaps: C1-C2: F-100 [`compileAll` keeps or deletes the caches by the stamp], F-381 [`caches-one`], F-396 [`build-one`]. Skill `worktrees.md:36` (pilot). Followups: `BOOT.md:48` and `seed-worktree.sh:20` cite F-404.
3. Checks: sound (pilot: `seed-worktree.sh`, `build.xml` lines agree).
4. Shape: one subject (seed-worktree), with history. Title matches.
~~~

### F-239
- The map's line: F-239 · rewritten in place: "walk: if conditions" (owner) · defects: R-746 (5).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: W-if "walk: if conditions", owner F-239 (claims 1, 2, 3, 4, 5, 6, 7, 8).
- Defect: claim 5, ledger row 746.
- Group of overlap O81, "If on a non-Boolean": the run-time error that walk gives; with F-7 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: role evidence, fate stays
  - claim 8: fate stays
- Its claims, from claims-landed-2.md, word for word:

~~~
## F-239, "Under walk, an `if` clause without a binding takes a `Boolean` by its value"

- Claims:
  - c1 · property · walk: if-clause conditions · Under walk an `if` clause without a binding takes a `Boolean` by its value, a `Just` of a `Maybe` as true and a `Nothing` as false.
  - c2 · property · walk: if-clause conditions · Walk refuses every other value, "If clause did not return boolean": a number, a string, `()`, a tuple, a function, another object.
  - c3 · property · walk: if-clause conditions · Walk tests the names only, so a `Just` is true whatever it holds, and a program's own `Just` below its own `Maybe` counts.
  - c4 · property · walk: if-clause conditions · A refusal while a top-level variable is initialised counts as a refusal at load.
  - c5 · defect · walk: if-clause conditions · The specification's `if` chapter allows a `Boolean` only (`if.tex:54`; R-746).
  - c6 · choice · walk: if-clause conditions · This reading is a default, the coordinator's call at climb batch 16.
  - c7 · tests · walk: if-clause conditions · Gated by `IfClauseObjectWalk`, `IfClauseNumberWalk`, `IfClauseStringWalk`, `maybeTest` and `naturalsTest`.
  - c8 · pointer · · Detail in `rung-walk-overload-if/REPORT.md`, "R-673".
- Overlap:
  - c1, c2: F-7 ("such as F-239's refusal of an `if` on a value that is not a `Boolean`"); the skill (revival-changes.md:134 "walk takes a `Maybe` as an `if` condition"). Searched `If clause`, `Just`, `if` on.
  - c3, c4: none found (searched `Just`, `refusal at load`).
  - c5: none found (searched `row 746`).
  - c6: none found (searched `climb batch 16`, `coordinator's call`: F-141 uses it for another rule).
- Checks: no finding. Scout: tests and `if.tex` found; R-746 agrees. History: the scrape "at the curator's word of 2026-10-22"; the entry calls the reading a default.
- Shape: one subject. Title: what walk takes as an `if` condition; the body serves it.
~~~

### F-162
- The map's line: F-162 · not about the tree: its rule is in the skill's `references/specification.md`..
- Shape: not about the tree. Disposition: not about the tree.
- Subjects of its claims: S-listings "the specification: the generated api listings", owner F-162 (claims 1, 2, 3, 4, 5).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
- Its claims, from claims-spec.md, word for word:

~~~
## F-162 "Citing `Specification/library/apis/*.tex` as an independent standard is circular"

Claims:
1. Citing `Specification/library/apis/*.tex` as an independent standard is circular — the specification: generated api listings — property
2. The team says the library part "is largely automatically generated from the API code" (`structure.tex:25-31`) — the specification: generated api listings — property
3. The build renders these listings from the `.fsi` files of `Library/` and `LibraryBuiltin/`, and the listings are not in the tree — the specification: generated api listings — property
4. So a listing cannot justify an edit of an `.fsi` file; cite the `.fsi` line — the specification: generated api listings — property
5. The `fortress-repo` skill's `references/specification.md` holds the rule — the specification: generated api listings — pointer

Overlap:
- 1 to 4: none found in FACTS. Searched [library/apis], [circular], [generated from], [.fsi` line], [structure.tex] (one hit, F-262, on `lexical-structure.tex`, unrelated). Skill: `specification.md:13` states the same rule (scout item 5).

Checks: sound as checked (the quoted text is at `structure.tex:25-31`).

Shape: about how the project works and not about the tree: a rule of citation, one subject (the specification: generated api listings).
Title: citing the generated listings is circular; the body serves it.
~~~

### F-163
- The map's line: F-163 · stays as it is: "the specification: its two copies and Appendix I" (owner) · refreshed (was not about the tree).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: S-copies "the specification: its two copies and Appendix I", owner F-163 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role requirement, serves 2, fate stays
  - claim 2: role claim, fate stays
  - claim 3: role claim, fate stays
  - claim 4: role evidence, serves 2, fate stays
  - claim 5: role condition, serves 1, fate stays
  - claim 6: role condition, serves 1, fate stays
  - claim 7: role condition, serves 1, fate stays
  - claim 8: role requirement, serves 1, fate stays
  - claim 9: role evidence, serves 2, fate stays
- Its claims, from evidence/claims-spec.md, word for word:

~~~
## F-163, "Of the two copies of the specification, `Specification/` is the one to search and change ..."

- Base: unchanged since 2026-11-24; one of the seven that the map kept whole across subjects. On 2026-11-24 (claims-spec.md): F-163 · not about the tree: the skill's `references/specification.md` says how to cite each copy · out: detail 4.
- Now: F-163 · stays as it is: "the specification: its two copies and Appendix I" (owner) · refreshed (was not about the tree).
- Claims:
  - c1 · property · requirement of c2 · the specification: its two copies and Appendix I · Of the two copies, `Specification/` is the one to search and change → stays
  - c2 · property · claim · the specification: its two copies and Appendix I · `Specification-1.0-frozen/` is byte for byte the Working Draft of 2011-02-02, shown by a `git diff --quiet` of two commits → stays
  - c3 · property · claim · the specification: its two copies and Appendix I · Only the frozen copy's `fortress.1.0.pdf` is the 1.0 text → stays
  - c4 · detail · evidence of c2 · the specification: its two copies and Appendix I · `2f8b4331a` is the team's last commit of the draft → stays
  - c5 · property · condition of c1 · the specification: its two copies and Appendix I · In the frozen copy Appendix I is a stub that the team left; in `Specification/` it holds the revival's changes (P-96) → stays
  - c6 · property · condition of c1 · the specification: its two copies and Appendix I · `Specification/fortress.pdf` is a draft build, so the team's `\note` boxes print → stays
  - c7 · pointer · condition of c1 · the specification: its two copies and Appendix I · A third text, the team's unfinished restart, is later on some topics (F-166) → stays
  - c8 · pointer · requirement of c1 · the specification: its two copies and Appendix I · The skill's `references/specification.md` says how to cite and change each copy → stays
  - c9 · pointer · evidence of c2 · the specification: its two copies and Appendix I · Detail in `reviews/spec-change-form.md` sections 5 and 7 → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-spec.md`, F-163; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: which copy of the specification to search and change, and what each copy is (c1 to c3); every body claim serves it.
- Verdict on the seven: kept whole, and about the tree. The claims put under other labels serve the opening: Appendix I (c5) is what differs between the two copies, the draft build (c6) is a property of one of them, and the restart (c7) is a pointer to F-166 on which text governs. c2, c3, c5 and c6 are properties of the tree's two copies, shown by a command (c2's `git diff --quiet`, with c4's commit as its evidence); c1 is what they mean for the work, and the skill's citing rule (c8) builds on them. On 2026-11-24 the map called the entry "not about the tree".
~~~

### F-165
- The map's line: F-165 · stays as it is: "the repository: lineage and the Java 9 port" (owner) · refreshed (was rewritten).
- Shape: mostly history or plan. Disposition: stays.
- Subjects of its claims: P-lineage "the repository: lineage and the Java 9 port", owner F-165 (claims 1, 2, 3, 4, 5, 6, 7).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role claim, fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: role requirement, fate stays
  - claim 6: role claim, fate stays
  - claim 7: fate stays
- Its claims, from claims-spec.md, word for word:

~~~
## F-165 "The repository is a 2018 fork of `sirinath/fortress`, and `main` descends from `8fe1daa8f`"

Claims:
1. The repository is a 2018 fork of `sirinath/fortress` — the repository: lineage and the Java 9 port — history
2. `main` descends from `8fe1daa8f`, which copied a third-party Java 9 port onto the team's last commit, `a874948ac` — the repository: lineage and the Java 9 port — history
3. The port shares no history with this tree, and most of its 1,506 files are removed or redone — the repository: lineage and the Java 9 port — property
4. Of the port's code, only the `FTypeArrayList` fix for the JDK 8 `TreeSet` crash still runs — the repository: lineage and the Java 9 port — property
5. `lineage.md` lists what can go with no change of behaviour: that fix, replaced by `clean-ladder`'s two-line repair, and the port's dead jars, dead files and cosmetic edits — the repository: lineage and the Java 9 port — plan
6. The branch `clean-ladder` (`8332bd34f`) rebuilds on `a874948ac` without the port and never replaced `main` — the repository: lineage and the Java 9 port — history
7. Detail in `coordinator/lineage.md`, two sections — the repository: lineage and the Java 9 port — pointer

Overlap:
- 3, 4: none found in FACTS. Searched [8fe1daa8f], [sirinath], [FTypeArrayList], [clean-ladder], [Java 9]. Skill: `records.md:113` and `:119` state 1 and 2.

Checks: sound as checked for the commits and the branch; the scout did not re-check the `FTypeArrayList` claim in the tree (unsettled by the scout's own words, not listed as stale).

Shape: mostly history or plan: one subject (the repository: lineage and the Java 9 port).
Title: the fork and the commit `main` descends from; the body serves it, and adds what of the port runs and what can go.
~~~

### F-166
- The map's line: F-166 · not about the tree: which text governs is the curator's decision · refreshed.
- Shape: not about the tree. Disposition: not about the tree.
- Subjects of its claims: S-restart "the specification: the restart's standing and what the draft left unwritten", owner F-166 (claims 1, 2, 3, 4, 5, 7); P-papers "the repository: the type group's papers", owner F-271 (claims 6).
- Group of overlap O91, "What the draft and the restart left unwritten": the restart's standing; with F-169 (in this chunk), F-319 (in this chunk), F-371 (in this chunk).
- Group of overlap O92, "The POPL 2019 paper": P-48's instance rule; with F-271 (not in this chunk, chunk inference), F-273 (not in this chunk, chunk inference), F-300 (not in this chunk, chunk inference).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role claim, fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: fate stays
- Its claims, from claims-spec.md, word for word:

~~~
## F-166 "On the topics of its Types chapter … the team's latest word is the unfinished restart"

Claims:
1. On the topics of its Types chapter, such as the exclusion rule and covariance, the team's latest word is the unfinished restart, not `Specification/` — the specification: the restart's standing — property
2. The restart, `Documentation/Specification/`, was never adopted — the specification: the restart's standing — history
3. Its Types chapter restates the exclusion rule as "instantiation exclusion" and adds `covariant` — the specification: the restart's standing — property
4. On the rest of static parameters, on traits beyond a stub, exceptions, components and the numeric library, `Specification/` is the only statement — the specification: the restart's standing — property
5. Which text governs is the curator's: `Specification/` stays the standard, the Types chapter is cited beside it, and `covariant` is future work (P-25) — the specification: the restart's standing — pointer
6. The type group's POPL 2019 paper is later than both (F-271) — the repository: the type group's papers — pointer
7. Detail in `coordinator/spec-lineage.md` section 6 and its check — the specification: the restart's standing — pointer

Overlap:
- 1, 3: F-167 (the specification states instantiation exclusion); F-21, F-44 (instantiation exclusion); F-47 ("The 2012 `covariant` keyword passes the compiled checker and dies at run time"); F-319 and F-371 (the restart on other topics: comparisons, the inference chapter). Searched [restart], [covariant], [instantiation exclusion], [Documentation/Specification].
- 4: F-169 ("The later restart adds nothing on the three"), F-371 ("The 2012 restart's chapter is a heading"). Searched [restart].

Checks: sound as checked; the scout did not separately check `Prose/Language/`.

Shape: about how the project works: one subject (the specification: the restart's standing), resting on a decision.
Title: the restart is the team's latest word on its Types chapter's topics; the body serves it.
~~~

### F-169
- The map's line: F-169 · stays as it is: "the specification: the restart's standing and what the draft left unwritten" (owner F-166).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: S-restart "the specification: the restart's standing and what the draft left unwritten", owner F-166 (claims 1, 2, 3, 4, 5, 7); S-numerals "the specification: static numerals", owner F-345 (claims 6).
- Group of overlap O35, "The fold of numerals": folding before the checker, digits as written, joined naturals; with F-57 (not in this chunk, chunk numerals), F-79 (not in this chunk, chunk numerals), F-339 (not in this chunk, chunk numerals), F-341 (not in this chunk, chunk numerals), F-342 (not in this chunk, chunk numerals), F-343 (not in this chunk, chunk numerals), F-345 (not in this chunk, chunk numerals), F-397 (not in this chunk, chunk numerals), F-402 (not in this chunk, chunk numerals).
- Group of overlap O91, "What the draft and the restart left unwritten": the restart's standing; with F-166 (in this chunk), F-319 (in this chunk), F-371 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: fate stays
- Its claims, from claims-spec.md, word for word:

~~~
## F-169 "The Working Draft never wrote static-argument inference, never named the type that a library gives an integer numeral, and never named a range's integer type"

Claims:
1. The Working Draft never wrote static-argument inference: its inference chapter is a heading and notes — the specification: what the Working Draft left unwritten — property
2. It described numeral types such as `NaturalNumeral[\n,10,v\]` and said that libraries define coercions from numerals, but its own note leaves their hierarchy undescribed and it names no type that a library declares for a numeral — the specification: what the Working Draft left unwritten — property
3. Its ranges section names no integer type — the specification: what the Working Draft left unwritten — property
4. The later restart adds nothing on the three — the specification: the restart's standing — property
5. So a citation of the specification on them cites the revival, not the team — the specification: what the Working Draft left unwritten — property
6. The revised text states F-173's inference rule and F-170's ranges, and gives an integer numeral `NaturalNumeral[\n, r, v\]` (P-174) — the specification: static numerals — pointer
7. Detail in `evidence-B.md` sections 1 and 2, with lines of two `literals.tex` — the specification: what the Working Draft left unwritten — pointer

Overlap:
- 1, 5: F-371 ("The Working Draft's chapter on whole-program inference is a heading and notes (F-169 … reads the same chapter)"). Searched [static-argument inference], [Working Draft].
- 2, 6: F-345 (the literals chapter's numeral types); F-79, F-57 (`NaturalNumeral[\n, r, v\]`). Searched [NaturalNumeral], [four numbers].
- 3: F-170 (the specification's ranges over ℤ32); F-133 (the library's scalar ranges over `ZZ32`). Searched [ranges section], [ranges over].
- 4: F-166, F-371 (the restart). Searched [restart].

Checks: sound as checked.

Shape: one subject (the specification: what the Working Draft left unwritten).
Title: three things the Working Draft never wrote; the body serves it.
~~~

### F-319
- The map's line: F-319 · rewritten in place: "the library: comparisons at NaN" (owner) · defects: R-440 (6) · refreshed (was split).
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: L-nan "the library: comparisons at NaN", owner F-319 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10).
- Defect: claim 6, ledger row 440.
- Group of overlap O91, "What the draft and the restart left unwritten": the restart's standing; with F-166 (in this chunk), F-169 (in this chunk), F-371 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: role condition, fate stays
  - claim 8: role condition, fate stays
  - claim 9: role evidence, fate stays
  - claim 10: fate stays
- Its claims, from claims-spec.md, word for word:

~~~
## F-319 "A comparison at a NaN or at 0/0 answers `false`, on the specification's word too"

Claims:
1. A comparison at a NaN or at 0/0 answers `false`, on the specification's word too — the specification: comparisons at NaN — property
2. It builds P-159 — the specification: comparisons at NaN — pointer
3. The overview of operators says `<`, `<=`, `>` and `>=` return `false` at a NaN and at 0/0, `CMP` returns `Unordered` at a NaN, and -1/0 and 1/0 are ordered below and above every finite rational; Appendix I has an entry — the specification: comparisons at NaN — property
4. Walk answers so, and the compiled path at a NaN, its library having no `CMP` on floats — walk: comparisons at NaN — property
5. Nothing raises `FloatingComparisonError` or `RationalComparisonError`, which stay declared — the library: comparisons at NaN — property
6. Walk departs at 0/0 against itself: `true` for `=`, `<=` and `>=`, and `EqualTo` for `CMP` (R-440) — walk: comparisons at NaN — defect (R-440)
7. The team's restart's `operator-overview.tick` still says both comparisons raise — the specification: the restart's standing — property
8. The rung that revised `Specification/` left the restart as the team wrote it, outside its files (batch 26's rung S) — the specification: the restart's standing — history
9. Test `tests/ComparisonAtNaNWalk` and the NaN asserts of two compiled tests — walk: comparisons at NaN — tests
10. Detail in `rung-spec-nan-comparison/REPORT.md` sections 1, 2 and 7 — the specification: comparisons at NaN — pointer

Overlap:
- 1, 3, 4: F-92 ("Unordered deciding elements give `false`, or `Unordered` for `CMP`", for pairs and triples); F-122 (NaN in `round`), F-52, F-303 (NaN elsewhere). Searched [NaN], [Unordered], [ComparisonAtNaN].
- 5: none found. Searched [FloatingComparisonError].
- 6: none found. Searched [R-440].
- 7: F-166 (the restart's standing). Searched [Documentation/Specification], [restart].

Checks: sound as checked; R-440 NEGATIVE-VERIFIED agrees; the scout lists no `.test` beside `ComparisonAtNaNWalk.fss`.

Shape: several subjects (the specification: comparisons at NaN; walk: comparisons at NaN; the library: comparisons at NaN; the specification: the restart's standing).
Title: a comparison at NaN or 0/0 is `false`, also by the specification; the body serves it, and adds the restart's contrary text.
~~~

### F-371
- The map's line: F-371 · rewritten in place: "the specification: omitted types" (owner) · defects: R-405 (5) · refreshed (was split).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: S-omitted "the specification: omitted types", owner F-371 (claims 1, 2, 3, 4, 5, 6, 7, 8).
- Defect: claim 5, ledger row 405.
- Group of overlap O51, "Omitted types": a type left out taken from the api (R-405, R-1032); with F-232 (not in this chunk, chunk export), F-254 (not in this chunk, chunk export), F-266 (not in this chunk, chunk export), F-297 (not in this chunk, chunk export), F-370 (not in this chunk, chunk export).
- Group of overlap O91, "What the draft and the restart left unwritten": the restart's standing; with F-166 (in this chunk), F-169 (in this chunk), F-319 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role evidence, fate stays
  - claim 4: role evidence, fate stays
  - claim 5: role requirement, fate stays
  - claim 6: fate stays
  - claim 7: role evidence, fate stays
  - claim 8: fate stays
- Its claims, from claims-spec.md, word for word:

~~~
## F-371 "The team's texts describe no inference of the types that a declaration leaves out"

Claims:
1. The team's texts describe no inference of the types that a declaration leaves out, beyond copying them from the exported api — the specification: omitted types — property
2. For a method's types taken from the declaration that it implements, the Working Draft holds one sentence and two printed examples, `catalyze(reaction)` in `Enzyme` and `append(xs)` in `Cons`, and no rule — the specification: omitted types — property
3. The Working Draft's chapter on whole-program inference is a heading and notes (F-169) — the specification: what the Working Draft left unwritten — property
4. The 2012 restart's chapter is a heading, and the type group's papers infer only a call's type arguments and write every parameter type — the specification: the restart's standing — property
5. So R-405's gap, and a parameter whose type only its uses could give, as in the overview's `f(x) = x^2 + sin x - cos 2 x`, have no design of the team to build — the checker: omitted types — defect (R-405)
6. A citation for them cites examples, not a rule — the specification: omitted types — property
7. Read in the specification, the restart and `Papers/`; not searched: the 2012 patents, the printed 1.0 alpha and beta, and an email of 2007 — the specification: omitted types — detail
8. Detail in `reviews/omitted-types-intent-2026-11-16.md`, two sections — the specification: omitted types — pointer

Overlap:
- 1: F-370 ("The compiled checker takes each type that a component's declaration leaves out from the exported api's declaration of it"); F-254 (a return type taken from the api); F-266 ("the specification asks for inference of a type that a declaration leaves out, and does not describe it"). Searched [leaves out], [omitted], [exported api].
- 2, 6: none found. Searched [catalyze], [Enzyme].
- 3: F-169. Searched [heading and notes].
- 4: F-166, F-169 (the restart). Searched [restart].
- 5: F-370 ("R-405, on the untyped parameter on both paths"). Searched [R-405].

Checks: sound as checked; R-405 NEGATIVE-VERIFIED agrees; the entry states what was not searched.

Shape: one subject (the specification: omitted types), with the gap it bears on.
Title: the team's texts describe no inference of omitted types; the body serves it.
~~~

### F-182
- The map's line: F-182 · rewritten in place: "the checker: declarations that neither path builds" (owner) · defects: no row named (1); R-18, R-121, R-122 (2); no row named (3) · refreshed.
- Shape: mostly a defect. Disposition: rewritten.
- Subjects of its claims: C-unbuilt "the checker: declarations that neither path builds", owner F-182 (claims 1, 2, 3, 4, 5).
- Defect: claim 1, ledger row .
- Defect: claim 2, ledger rows 18, 121, 122.
- Defect: claim 3, ledger row .
- Group of overlap O99, "Dimensions": `dim` declarations: the front end, the export check and the compiled checker's refusal (R-26); with F-416 (not in this chunk, chunk classes), F-282 (not in this chunk, chunk export).
- Sent here by the map: claim 1 of F-416 (not in this chunk, chunk classes), subject "the checker: declarations that neither path builds", owner F-182.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: role evidence, fate stays
  - claim 5: fate stays
- Its claims, from claims-arrays.md, word for word:

~~~
## F-182, "Both paths refuse a `type` alias, a `test` declaration of the form `test Id[gens] = Expr`, and a `property` declaration ..."

- Claims:
  1. [defect] {the checker: unbuilt declarations} Both paths refuse a `type` alias, a `test Id[gens] = Expr` declaration and a `property` declaration, in the index builder both run (`IndexBuilder.scala:187-189`).
  2. [defect] {the checker: unbuilt declarations} At top level each stops with `** bug! Not yet implemented:` and the kind (R-18, R-121, R-122).
  3. [defect] {the checker: unbuilt declarations} Inside an object a `property` declaration stops with an uncaught `java.lang.Error`, and a `test` declaration does not parse.
  4. [history] {the checker: unbuilt declarations} The rows observe walk; compiled, the type alias was observed to stop alike, the other two by reading.
  5. [property] {the harness and the gate: test functions} A function with the `test` modifier runs under `fortress test` (R-120).
- Overlaps:
  - 1-3: none found [type` alias, property` declaration, IndexBuilder, R-121]; the skill's `SKILL.md:137` lists `property` declarations as not built.
  - 5: none found [fortress test].
- Checks: `IndexBuilder.scala:187-189` found; R-18, R-121, R-122 NEGATIVE-VERIFIED and 120 POSITIVE-VERIFIED, agree; the entry cites no report section (scout 1, 4). No stale finding.
- Shape: mostly a defect.
- Title: states the refusals; the body serves it.
~~~

### F-185
- The map's line: F-185 · rewritten in place: "the harness: the two test corpora" (owner) · defects: no row named (4) · check: cites a thing that is gone · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: H-corpora "the harness: the two test corpora", owner F-185 (claims 1, 2, 3, 4, 5, 6).
- Defect: claim 4, ledger row .
- Today's checks: cites a thing that is gone or moved.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role evidence, fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: role claim, fate stays
  - claim 6: fate stays
- Its claims, from claims-arrays.md, word for word:

~~~
## F-185, "The suites run two corpora ported by hand, and no test compares the two paths on one program."

- Claims:
  1. [property] {the harness and the gate: test corpora} The suites run two corpora ported by hand, and no test compares the two paths on one program.
  2. [detail] {the harness and the gate: test corpora} `tests/` shares no file name with `compiler_tests/`, and its 11 names shared with `other_compiler_tests/` are other programs.
  3. [property] {the harness and the gate: test corpora} `fortress.unittests.noopt=true` turns off the bytecode optimizer's tests.
  4. [defect] {the harness and the gate: test corpora} `TransactionJUTest`'s multi-threaded half is commented out.
  5. [detail] {the harness and the gate: test corpora} By the map's one count, 121 `.fss` files run in no test, and some directories are orphaned.
  6. [pointer] Detail in `coordinator/map/test-coverage.md`.
- Overlaps:
  - 1, 3, 4: none found [compares the two paths, noopt, TransactionJUTest]; F-39, F-265, F-293, F-112 name `other_compiler_tests/` for other questions.
- Checks: `TransactionJUTest.java` has no comment; the commented-out half is in `TestTask.java:43-44`: cites a thing that is gone or moved (stale, F-185, claim 4). The 11 shared names agree; the 121 not recounted (scout 4).
- Shape: one subject (the harness and the gate: test corpora).
- Title: states the corpora and the missing cross-path test; the body serves it.
~~~

