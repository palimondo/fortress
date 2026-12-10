<!-- The entries writer's report for climb batch 40's record-landing, run 1: each change of owed.md whose writer is `entries`, and each that names no writer in its four homes, with what was written and why. -->

# The entries writer's report, climb batch 40, run 1

The files: `record.apply` (23 changed entries and 1 new entry, F-?1, which the first round's apply numbered F-480), `rows.rewrite` (8 rows), `cut-only.txt` (P-30), `clean.txt` (the 24 new entry lines). The fix round's changes are in the last part, "The fix round"; where it changed a line, the sections of the changes below give the first round's words, and "The fix round" gives the words that now stand. Each change below gives the changed words, old and new; the whole new line is in `record.apply` or `rows.rewrite`, and the whole old line is in `entries.md`, in `rows.md` or in the ledger at 954455b25.

## The changes

### C1, F-53: keep

No line. The pass on F-53 may cut only a pointer to a skill or an account of earlier gates, and F-53 holds neither. Its figures are the commit stage's. Its account of the count stage's three red faults is C104's, for the coordinator.

### C2, F-58: the pass

- Old opening: "Under the compiled checker against the one library, microGPT's flat program, C4, and the APL program stop at their models' `+`, `-` and `×` between arrays without sizes, and their vocabularies have no site of their own."
- New opening: "Under the compiled checker against the one library, microGPT's Fable C5 has no error site, and C4, the flat program, and the APL program stop at their models' `+`, `-` and `×` between arrays without sizes."
- Old body sentence: "The Fable C5's four components have none and no crash." New, the body's first sentence: "Their vocabularies have no site of their own, and C5's four components give no crash."
- Cut to the history: "Before, C4 had 42 sites (`FlatArrays` 31, 23 of them the index bound; `FlatData` 3; `MicroGptFlat` 8), counted on `c0c35b4f9e` and on code equal to `690f0eaa69`, and the APL program 54 on `832f7d0d91`." Cut with it, the two detail sections of the earlier counts (`model-diffs.md`, "5. ..."; `model-closure-check.md`, "1. The counts"). The note records the review's correction: the planner's probe and rung M counted 41 and 52.
- "decision D, its sized array types, is open" became "decision D, its sized array types, is the curator's to decide" (not in owed.md; below).
- "Counted on `2bf480581b` (C5 on `d78f3e4b8f`), the same on the vocabularies' fix `c6e938ed7d`" and "Measured once each" became one evidence sentence at the end: "Counted once each on `2bf480581b` (C5 on `d78f3e4b8f`), the same on the vocabularies' later fix `c6e938ed7d`; no test checks it."
- Meaning: unchanged. The review's correction (C) on 41 and 52 is settled: the entry holds no earlier count.
- Added sentences: none; the body's first sentence holds two claims of the old text. Question 4 keeps the evidence sentence.

### C3, F-119: the pass

- Old opening: "The library's scalar extension is sixteen generic declarations: [...], beside which trait `Vector` declares `+` and `-` with a number, the vector first, as functional methods answering the sized `Vector[\T,n\]`."
- New opening: "The library declares `+`, `-`, `MIN` and `MAX` between an array and a number as sixteen generic declarations, the scalar extension, and declares `+` and `-` with a number also as two functional methods of trait `Vector`."
- New first body sentence, the sixteen from the old opening: "The sixteen are the four operators between an `Array[\T,I\]` and a scalar `T`, in both orders, answering the unsized `Array[\T,I\]`, and the same four between a `Matrix[\T,n,m\]` and a `T`, in both orders, answering the sized `Matrix[\T,n,m\]`."
- Old: "At a number type that a program declares, the two answer a `Vector` (`tests/VectorOwnNumberScalarWalk.fss`, `one_library_tests/OneLibraryVectorOwnNumberScalar`). At a number type that a program declares, as `value object Nm extends { Number, MultiplicativeRing[\Nm\] }`, the `Matrix` four raise `CastError`, under walk and compiled (R-1356)." New: "At a number type that a program declares, the two `Vector` methods and the four `Matrix` operators behave as F-264 says (F-264, the operators that cast and those built by `tabulate`)."
- Meaning: unchanged. The test `one_library_tests/OneLibraryVectorOwnNumberScalar` leaves this entry; F-264 cites the walk test only. The history keeps the name.
- Added sentences: the pointer sentence, question 1.

### C4, F-123: keep

No line. Its changed clause is true since R-1388's fix and is gated by the test that it names. It is the one home of the compiled path's names, to which F-344 now points (C9).

### C5, F-143: the pass

- Old: "answer their elements, since a comprehension makes each element's singleton at its own static argument (`tests/OpenParameterListComprehensionWalk.fss`)." New: "answer their elements (F-476, the comprehension's singletons; `tests/OpenParameterListComprehensionWalk.fss`)."
- Added: "The compiled checker refuses a call that leaves such a parameter unfixed; which reading holds is the curator's to decide (R-1432)."
- Meaning: one limit added from R-1432, which the review filed at step 7 of climb batch 40's gate.
- Added sentence: the R-1432 sentence, question 2 (a worker who meets the refusal does not fix it as a plain defect).

### C6, F-240: keep

No line. Its clause "nothing ran beside the count stage" carries the count stage's figure, and changes only where the commit stage names it false. The coordinator judges it (C86).

### C7, F-264: keep

No line. Its changed sentence reads true at `Library/FortressLibrary.fss:2809-2810`, and it is the home to which F-119 now points.

### C8, F-290: the pass

- Old: "MicroGPT's imports, each checked alone on that code: `System` 2, `File` 4, `FileSupport` 24, `FortressAst` 1. On `832f7d0d91`, by the same driver, `System` reads no error (F-321, the checker reads a binding's whole helper class), `File`, a plain component over Java-backed readers since F-332, read 1, an export error, and `FileSupport` 24, and both now read no error: the link of `one_library_tests/OneLibraryFileRead` builds both through every stage of the checker, the driver not run on them since; none of the three is among the distance's fourteen components."
- New: "MicroGPT's imports, each checked alone on that code: `System` 2 and `FortressAst` 1. On `832f7d0d91`, by the same driver, `System` reads no error (F-321, the checker reads a binding's whole helper class). `File` and `FileSupport` read no error (F-475, a program that imports `File` compiles). None of `System`, `File` and `FileSupport` is among the distance's fourteen components."
- Meaning: unchanged. The earlier counts of `File` and `FileSupport` go to the history.
- Added sentences: the F-475 pointer, question 1.

### C9, F-344: the pass

- Old: "the compiled path under the one library names them so too (`stringOps.fortressTypeName`; `one_library_tests/ObjectIlkAtTraitOneLibrary`)". New: "the compiled path names them so too (F-123, the compiled path's names)".
- Meaning: unchanged.
- Added sentences: none; the clause is a pointer, question 1.

### C10, F-354: the pass

- Added after the sentence on the one order: "Two closure-table declarations of one name, line and column keep the order of the sets that hold them; only an orphaned functional method, cloned from another file's trait for an `opr` parameter, could make such a pair: read in the code, and no run shows it (R-996)." Checked at 954455b25: `tabledInWrittenOrder` at `CodeGen.java:1321`, and the cloning at `:570-603`; the file has not changed since `eaf3b4ebc`.
- Old: "On `d06e4710e5`, two cold compiles of `CompilerBuiltin` by one build, one under `-XX:hashCode=0`, differed in 17 of 241 classes, 16 in a dispatch method's order of tests between excluding arms and 1 in its methods' order; at `85e5eb1568`, with the dispatch method's and the forwarders' one order, they differ in 3 of its 241 classes, and two such compiles of the one library's fourteen components in 37 of 2,189 classes (161 of 2,211 on `4fda056c14`)."
- New: "At `85e5eb1568`, before the closure-table fields took one order, two cold compiles by one build, one under `-XX:hashCode=0`, differed in 3 of `CompilerBuiltin`'s 241 classes, and two such compiles of the one library's fourteen components in 37 of 2,189 classes."
- The evidence drops `d06e4710e5` and its section; the detail adds rung F's `SKEPTIC.md`, "Findings", for the closure-table order and its tie.
- Meaning: one limit added, the tie read in the code. The earlier measurements go to the history.
- Added sentence: the tie, question 2 (a worker who compares jars, or writes D's probe, knows the one case that the order leaves open) and question 4 (read in the code).

### C11, F-368 split into F-448

- F-368, cut: "The compiled checker refuses the form, reading the static arguments as the array type's whole list (R-1410)."
- F-448, old: "Limit: a numerals' literal as a call's argument at a parameter of a wider element type is refused, as `sumA([1 2 3])` for `sumA(a: RR64[3])`, which walk builds at `RR64` (R-1378)."
- F-448, new: "Limits: a numerals' literal as a call's argument at a parameter of a wider element type is refused, as `sumA([1 2 3])` for `sumA(a: RR64[3])`, which walk builds at `RR64` (R-1378); and the checker reads a literal's written static arguments as the array type's whole list, so it refuses a literal that writes its element type alone, as `[[\RR64\] 1 2 3]`, which P-185, the curator's rule on a literal's static arguments, accepts (R-1410)."
- F-448's tests add the expected failure `XXXArrayLiteralElementTypeArgChecker`, and its detail adds `compile-ladder/rung-walk-rules-triage/REPORT.md`, "9. Defects measured, each with its home".
- F-368's clause on P-185 stays as it is: no row holds walk's half yet (C99).
- No entry's pointer to F-368 meant the moved claim: `facts-extract.sh 'F-368+'` and `git grep F-368` find F-369's line at FACTS.md:293, which means walk's typed literal, and a `sources.md` line of the skill.
- Meaning: unchanged; the claim moved.
- Added sentence in F-448: the moved claim, question 2 (a worker who writes a literal's static arguments on the compiled path).

### C12, F-378: keep

No line. Its changed clause is true by R-1368's close, and its limits are rows by number with their symptoms.

### C13, F-443: the pass

- Added to the runs that die: "and `AnyList`'s `||` of two lists of different element types, where walk answers a list of the three elements (R-1430)".
- Added to the checker's refusals: "a call that leaves unfixed a type parameter whose bound names itself, as `emptyOf()`, which walk leaves open and runs, and which reading holds is the curator's to decide (R-1432)".
- Old: "`truncate(-2.5)`, 'Ambiguous call to function truncate', between `RR64`'s and `QQ`'s". New: "`truncate(-2.5)`, an ambiguous call between `RR64`'s and `QQ`'s".
- Evidence adds "and R-1430 and R-1432 at step 7 of climb batch 40's gate"; detail adds "R-1430 and R-1432, `compile-ladder/climb-batch-40/RECORD.md`, "The merged-diff review's corrections"".
- Meaning: two walls added from their rows.
- Added clauses: R-1430's and R-1432's, question 2 (which walls a compiled run meets); the evidence clause, question 4.

### C14, F-444: the pass

- Cut from "Not handled": "a reference to a function as a value that no call's parameter receives, where its declarations take several numbers of arguments, as `println`'s, or one is generic or varargs (R-1420);".
- Old: "A reference passed where a call's parameter of arrow type receives it names its member, or the cover's declaration above a covered one (F-473; `one_library_tests/OneLibraryRunLibraryFunctionValue`)." New: "A reference to an overloaded function as a value follows its own rule (F-473, the compiled value of an overloaded function)."
- Meaning: unchanged.
- Added sentence: the pointer, question 1.

### C15 and C29, F-450

- C29, old: "where C4 has 42 (F-58, C4's sites)". New: "where C4 stops at its model's `+`, `-` and `×` between arrays without sizes (F-58, C4's sites)".
- C15, old: "the loaders' import of `File` no longer stops them (`one_library_tests/OneLibraryFileRead`)". New: "the loaders' import of `File` compiles (F-475)".
- C15, old: "A copy whose loaders read no file, made while R-1172 stopped the loaders' import of `File`, reached the mask". New: "A copy whose loaders read no file reached the mask".
- Meaning: C29 makes the comparison true again (F-58 now); C15 unchanged.
- Added clauses: none new; each replaces a clause, question 1.

### C16, F-451: keep

No line. Its one change re-maps a citation, read true at `Library/FortressLibrary.fss:2811`.

### C17, F-456: the pass

- Old: "at a tuple element type, as `array[\(ZZ32,String)\](m)`, the instance is named at the tuple type, `Tuple⟦…⟧`, as the code names it, and runs (`one_library_tests/OneLibraryRunOpenedSizeTupleElement`)". New: "at a tuple element type, `array[\(ZZ32,String)\](m)` runs (F-477, the run time's names of tuples; `one_library_tests/OneLibraryRunOpenedSizeTupleElement`)".
- Meaning: unchanged. Its limits read in the code go to the coordinator (C98).
- Added clause: the pointer, question 1.

### C18, F-473: the pass

- Old: "it dies, 'Unable to read serialized data for Intersection??' (R-1421); returned at a declared arrow type, it dies where its result is called, 'IncompatibleClassChangeError' (R-1422)". New: "it dies at run time (R-1421); returned at a declared arrow type, it dies where its result is called (R-1422)".
- Meaning: unchanged. The trap on `getNewOverloadings()` stays (question 2).

### C19, F-474: keep

No line. It holds one subject, its limits are rows with their symptoms, and nothing in it is false against the closes of R-564, R-565 and R-1402.

### C20, F-475: the pass

- Old opening: "A program that imports `File` compiles, links and runs under the one library: `File` and `FileSupport` pass every stage of the compiled checker, and `FileReadStream` reads a file by `readLine`, by `lines()` and by `characters()`, a generator of `Char`." New opening: "A program that imports `File` compiles, links and runs under the one library." The rest becomes the body's first sentence.
- Old: "Test: `one_library_tests/OneLibraryFileRead`." New: "Evidence: observed in the test `one_library_tests/OneLibraryFileRead`." (not in owed.md; below)
- Meaning: unchanged.
- Added: none; the evidence's kind, question 4.

### C21, F-476: the pass

- Old opening: "A comprehension makes each element's singleton at its own static argument `T`, so compiled under the one library a list comprehension gives its elements, and under walk the covariant collection joins values of two instantiations of one generic object." New opening: "A comprehension makes each element's singleton at its own static argument `T`." The two consequences open the body: "So compiled under the one library a list comprehension gives its elements, and under walk the covariant collection joins values of two instantiations of one generic object."
- Old: "and a list comprehension written at a self-bounded type parameter that nothing fixed answer its elements, where both ended in `fail` and `CastError`". New: "and a list comprehension at a type parameter left open answer its elements (F-143, a self-bounded parameter that nothing fixes)".
- Old: "Tests: ...". New: "Evidence: observed in tests: ..." (not in owed.md; below)
- Meaning: unchanged; the state before the fix goes to the history.
- Added: the F-143 pointer, question 1.

### C22, F-477: the pass

- Old: "Limits: a dispatch that reads an RTTI at a tuple or arrow static argument still dies, since the code generator names the RTTI factory's class without `$RTTIc` (R-1300), and an exception in an RTTI's initialisation shows as 'IllegalMonitorStateException' (R-1426)."
- New: "Limits: a dispatch that reads an RTTI at a tuple or arrow static argument dies (R-1300), and an exception in an RTTI's initialisation reaches the program as another exception (R-1426)."
- Old: "Tests: ...". New: "Evidence: observed in tests: ..." (not in owed.md; below)
- Meaning: unchanged. The trap on `className()` stays (question 2).

### C23, F-478: the pass

- Old opening: "... functional operator of its name, and neither path refuses it across the library." New opening ends at "functional operator of its name."
- Old: "Defects: R-918 (checker), R-1427 (walk); C4's own `×` over two arrays without sizes (`explorations/run-c4/src/FlatArrays.fss:25`) is such a pair."
- New, after the "Not so for" sentence: "Across the library neither path refuses such a pair: the compiled checker judges a program's operator against the library's by the No Duplicates Rule only (R-918), and walk does not check a program's one declaration of a library operator name (F-269, walk's check of a program's operators; R-1427)." And after the vocabulary sentence: "C4's own `×` over two arrays without sizes (`explorations/run-c4/src/FlatArrays.fss:25`) is such a pair."
- Meaning: unchanged; each path's reason is named.
- Added sentence: the one on each path's reason, question 2 (a worker who reads a load or a `typecheck` pass as proof that a pair is valid) and question 1 (R-918, F-269).

### C24, F-479: the pass

- Old: "the number-by-array products need one declaration per rank, since the checker's positional rule refuses `[\T, I extends Index\]` beside the library's `[\T, nat n\]` (`scala_src/typechecker/OverloadingChecker.scala:1059-1062`)". New: "the number-by-array products need one declaration per rank (F-75, the checker's positional rule)".
- Meaning: unchanged.

### C25, P-30: cut only

- Old: "The two minutes are the curator's limit for the run of all three quick programs, raised from one minute when the Fable form of C5 joined C4 and the APL program." New: "The two minutes are the curator's limit for the run of all three quick programs."
- The decision before and after: the check of the three quick programs under walk takes less than two minutes, and each program's time is counted against its own last run. Its reach before and after: the check after each batch, run by the commit stage's `mg-run.sh`. Its requirement before and after: each program runs about as fast as at the last landing, to spot a major regression.

### C26, P-87: keep

No line. Its new sentence states his answer to item 653 in the record's register, and every fact in it holds of the tree.

### C27, P-184: keep

No line. It holds his decision, its example, where it applies and its reason from its own case, with its attribution corrected.

### C28, P-185: the pass

- Old: "Walk and the compiled checker accept the same forms." New: "Walk and the compiled checker are to accept the same forms."
- Not cut only: two words added.
- The decision before and after: a literal's written static arguments may give the element type alone, or the array type's whole list where its lower bounds and sizes match the literal's. Its reach before and after: array literals, on walk and on the compiled checker. Its requirement before: "Walk and the compiled checker accept the same forms", which read as a fact of the tree and was false (walk refuses a matching whole list, F-368; the checker refuses the element type alone, R-1410). Its requirement after: the same two paths are to accept the same forms, which is the requirement that he took at 2026-12-10T15:54:23Z.

### C30, F-429: made false

- Old: "Against the implicit library the check does not read the Meet and Return Type Rules, which walk reads at load (R-918)."
- New: "Against the implicit library the check does not read the Meet and Return Type Rules (R-918). Walk checks a unit's declarations of a library operator name against the library's at load only where the unit declares two or more of the name, and only on a cold cache (F-269, walk's check of a program's operators), so walk too loads such a pair (R-1425, R-1427)."
- Meaning: changed. The old text said that walk refuses such a pair at load. R-1425 and R-1427, opened by the batch, show that walk loads it.
- Added sentence: the one on walk, question 2 (a worker who reads walk's load as the Meet Rule's check).

### C31, P-88: made false

- Old: "the library's scalar-extension block, in `Library/FortressLibrary.fss`, serves them." New: "the library serves them: its scalar-extension block, in `Library/FortressLibrary.fss`, and trait `Vector`'s own `+` and `-` with a number."
- By the curator's rule of 2026-10-31, without his yes. Not cut only.
- The decision before and after: the vocabulary declares none of the six operators between an array and a number, and its diagonal keeps its own product. Its reach before and after: microGPT's vocabularies. Its requirement before and after: the library, not the vocabulary, serves the six. The title still names the block alone: a question for him, below.

### C32, a new FACTS entry, F-?1, under "Execution model"

- New: "Under walk, a quick microGPT program alone keeps about two cores busy at `FORTRESS_THREADS=1`, and takes about twice as long at `FORTRESS_THREADS=4`." The body gives the threads' CPU, the six cores of demand for three programs at once, the times at four threads, the unknown cause, the consequence for the walk check's thread count, the evidence and the report section.
- Searched before: `git grep FORTRESS_THREADS` in FACTS (F-350, F-99, F-203), and none owns a program's CPU use.
- Added sentences, each with its question: the CPU by thread kind and the six cores, question 2 (the form of the walk check, and a reading of `FORTRESS_THREADS=1` as one busy core); the times at four threads and the consequence, question 2 (the report: "A later worker would get wrong the choice to raise the walk check's thread count for speed"); the evidence, question 4; the detail, question 4. The probe's item 3 is the platform's (C83), and item 4 compares two commits (question 6).

### C33, row 1427: stale

- Added to the notes: "So its repair stops C4's walk check at load until C4's arrays carry sizes (decision D, the curator's to decide)."
- Meaning: the row now names its wait.

### C34, row 918: stale

- Added to the notes: "The repair refuses C4's own `×` (`explorations/run-c4/src/FlatArrays.fss:25`) until C4's arrays carry sizes (decision D, the curator's to decide)."
- To fit the 700-character notes and the 1,200-character row, other words were cut (not in owed.md; below).

### C35, row 1410: made false

- Old: "The batch's default reads one written static argument as the literal's element type, as the team's walk test writes it" and "Open: whether the whole-list form stands beside the element type alone."
- New: "The curator's rule of 2026-12-10: the element type alone, or the array type's whole list where its lower bounds and sizes match the literal's, on both paths. Its element-type form reads one written static argument as the literal's element type, as the team's walk test writes it". The "Open" sentence is gone.
- Meaning: the open question is replaced by his answer.

### C36, row 1340: made false

- Old claim: "under F-58's count command, C5's helper [...] so `\|ds\|` is refused, '... is not applicable to an argument of type Any'". New claim: "under the model-closure count command (`compile-ladder/plan-31/probes/model-closure/run.sh check`), C5's helper [...] so `\|ds\|` is refused". The message moved to the notes (not in owed.md; below).
- Old notes: "`fortress typecheck` cannot reach `DataC5`: it stops at R-1172 in `File`'s api." New: "`fortress typecheck` on `DataC5` not run since R-1172's fix."

### C37, row 130: made false

- Old: "A list comprehension of the same matrices fails (R-96): the parameter's declared type is runtime-sized, so no element-type join is computed." New: "A list comprehension of the same matrices holds each since R-96's fix."

### C38, row 1346: the pass

- Old: "F-58's driver prints it as DECL-CRASH". New: "the model-closure count's driver (`compile-ladder/plan-31/probes/model-closure/run.sh check`) prints it as DECL-CRASH".

### C39, row 1428: the pass

- Old: "F-58's command reports it". New: "the model-closure count command (`compile-ladder/plan-31/probes/model-closure/run.sh check`) reports it".

### C40, row 996: the pass

- Added to the notes: "two tables of one name, line and column keep the sets' order (`compiler/codegen/CodeGen.java:1321` at eaf3b4ebc5), which only an orphaned functional method cloned for an `opr` parameter (`:570-603`) gives: read, not run."
- The probe that C96 asks is not written in the row: a row holds no plan.

### C41, row 1326: keep

No line. A closed row's notes keep their state at its close; R-1352's own close tells the reader.

## The fix round

Each failure of `check.md` in my homes, fixed as `check.md` corrects it, and each passage of `cold-read.md` that I reworded or answered. Meaning lines above stay true except where a line here says otherwise.

### From check.md

- C3, F-119 and F-264: F-264's citation gains "and compiled `one_library_tests/OneLibraryVectorOwnNumberScalar`" (a citation's change; F-264 is now in `record.apply`). F-119's pointer sentence now gives the behaviour: "At a number type that a program declares, the two `Vector` methods run, and the eight declarations between a `Matrix` and a number raise `CastError` (F-264, the operators that cast and those built by `tabulate`)." Meaning: unchanged.
- C5, F-143: "(R-663, contested)" became "(R-663, its reading the curator's to decide)". The decision not taken on it is gone.
- C10, F-354: the bound restored: "At `85e5eb1568`, with the dispatch method's and the forwarders' one order and before the closure-table fields took one, two cold compiles ...".
- C13, F-443: "where walk answers one list of both lists' elements (R-1430)".
- C23, F-478: "Across the library neither path refuses such a pair: not the compiled checker (R-918; F-429, the check against the implicit library), nor walk, which does not check a program's one declaration of a library operator name (F-269; R-1427)."
- C29, F-450: "where C4 has 2 sites, its loaders' `parseRow`, and stops at its model's `+`, `-` and `×` between arrays without sizes (F-58, C4's sites)".
- C31, P-88: the body says "with a number on its right". The title's "to the library's scalar-extension block" became "to the library", by the curator's rule of 2026-10-31, as `check.md` asks; the question for him is withdrawn. Old title: "The model's vocabulary leaves `+`, `-` and `MAX` between an array and a scalar to the library's scalar-extension block, and its diagonal keeps its own product." New title: "The model's vocabulary leaves `+`, `-` and `MAX` between an array and a scalar to the library, and its diagonal keeps its own product." The decision, its reach and its requirement, before and after: the vocabulary declares none of the six operators and the library serves them; in microGPT's vocabularies; no vocabulary declaration of them. The title's change is a cut of four words.
- C32, F-?1: "So the walk check is no faster at four threads than at one." The seconds by thread kind, the pool's thread count and its system CPU go back to the report's section 5: "about one core is walk's main thread and its one pool worker, and about one the JVM's compiler threads"; "The two steps that the program itself times took no longer, and the cause is not known."
- C40 and "Not in owed.md", row 996: "two declarations of one name, line and column keep the sets' order (`CodeGen.java:1321` at eaf3b4ebc5), which only an orphaned functional method cloned from another file's trait for an `opr` parameter (`:570-603`) could give: read, not run"; the tests named as "(the three `*OrderJUTest`s)"; "; no valid program reaches it" restored.
- "Not in owed.md", row 918, and mech-1: the reproducer is `ProjectFortress/tests/NumberOpenTraitPlusBesideArrayWalk.fss` again, and "over two arrays" is restored. All eight rows are within 1,200 characters and their notes within 700.

### From cold-read.md, reworded or answered

- F-58: "C4, the flat program, and the APL program" became "C4 (the flat program) and the APL program". Added: "A stop is not a site: at such an operator the checker ends the declaration with an internal error (R-1346), and the count shows the declaration as stopped." (question 3). "`MicroGptFlatQuick` none" became "0 and none stopped". "the index bound" became "the index bound `I extends Index`". "the grammar's function expressions" became "where the program's grammar writes each binding statement as a function expression applied where it stands (R-1428)", from R-1428's notes.
- F-119: "The number-first `+` and `-` and `MIN` and `MAX` at a `Vector` are not declared" became "Not declared at a `Vector`: `+` and `-` with the number first, and `MIN` and `MAX` in either order." Trait `Vector` declares only the two vector-first methods (`Library/FortressLibrary.fsi:1790-1791`). "Behave as F-264 says" and "the four `Matrix` operators": above.
- F-143: "answer their elements" became "give their elements as values".
- F-290: "outside the twelve" became "outside the twelve that the distance then checked".
- F-354: "the method that a pair the checker accepts against the rules of overloading runs, as R-918's" became "where the checker accepts a pair that breaks the rules of overloading, as R-918's, the method that runs".
- F-368: "where P-185" became "whereas P-185".
- F-443: R-1430's "three elements", above.
- F-450: "what stops a run before the step is not measured" became "whether anything stops a run before the step is not measured"; since the fix of R-1172 nothing is known to stop it.
- F-473: "declarations of several numbers, a generic one or a varargs one are refused (R-1420)" became "where its declarations take several numbers of arguments, or one is generic or varargs, the code generator refuses it (R-1420)", as R-1420's row says.
- F-475: "checked by the link of every gate" became "at every gate the link of `one_library_tests/OneLibraryFileRead` runs every checker stage on them".
- F-478: the open work on C4's `×`: added "so a repair of R-1427 or of R-918 against the library refuses C4 until C4's arrays carry their sizes in their types", from the review's Part 1, finding 2 (question 2).
- F-479: R-1429's place: "(R-918); walk also loads the number-by-array case in one component (R-1429)", as its evidence says.
- F-?1: "about twice" became "1.4 to 2.2 times"; "alone" became "run without the other two" in the opening; "under loads of 2 to 8" became "while other work on the machine kept its load at 2 to 8"; "two timed steps" became "the two steps that the program itself times".

### From cold-read.md, left, each with its reason

- Terms that the skill lacks (rung, skeptic, probe Y, compile ladder, decision D, P-45's positional rule, a method condition, the snowman, an orphaned functional method, "pastes"): the section "Terms". "What an entry is" keeps a term out of an entry that it does not own.
- F-344 against `interpreter.md:154`: the skill is false since R-1388's fix; it is under "For the skill writer". F-344's other points ("type text", "`EvaluatorBase`'s three reads", `NN32` and `RR32`) are in sentences that the landing did not change, and the cited report sections give no more.
- F-58: "the numeral powers" and "the ring bound ... reaches": `REPORT.md`, "F-58's command, step by step", gives no more in the part that the entry cites; the wording stays.
- F-119: `MINMAX` is the fixture's own operator name; the sentence is the landing's untouched text.
- F-143: "admits no more than it would at `BottomType`" stands under "Where overloads are compared", which answers the reader's first reading.
- F-290: `FortressAst`'s count on today's code: no run since climb batch 22 measures it, and the entry says "on that code".
- F-354: whether probe Y's compiles were cold, and which order a result could depend on: `probe-y.md`, section 6, the entry's source, does not settle either; the wording stays.
- F-368: the departure from P-185 has no row yet; filing it is C99's, for the coordinator.
- F-443: "typed at `Indexed`'s", the two names of R-995 and R-1380's two citations are sentences that the landing did not change; their rows hold the detail.
- F-444: "uncovered declaration" is the code's own term (`ExportChecker.uncoveredAbove`); the other points are in sentences that the landing did not change, and the cited sections hold the detail.
- F-450: "four more edits" and "the corpus keys": the probe's `REPORT.md`, section 3, holds them; sentences that the landing did not change.
- F-473: whether the cast is at one place or two: the rung's `REPORT.md`, "1. What changed and why", does not settle it; the wording stays.
- F-479: which argument order gives the prefix's dot product: the skeptic's probes do not state it in the report section; the wording stays.
- F-429: its open points are in sentences that the landing did not change.
- P-30: the form of the check (side by side or in turn, at how many threads) is not his word yet (its history, block of 2026-12-10 15:03Z); a change is held for him by the rule of 2026-10-31, and C85 gives the form to the worker who changes `mg-run.sh`.
- P-88: which vocabulary: P-87 defines the vocabulary as the three programs'; `MIN`: P-88 names only the three operators that he named. A POSITIONS change other than the sentence that the tree made false is held for him.
- P-185: walk's refusal of a whole list is stated in F-368; "are to accept" already reads as a requirement, not as a fact of the tree.
- F-?1: the placeholder is numbered by `record.py`.

## Not in owed.md

- No split or merge beyond C11.
- F-264 (fix round): a citation's change, the compiled test that F-119 no longer cites (check.md, C3).
- F-58: "decision D, its sized array types, is open" became "is the curator's to decide". "Open" is a state word; the record's words for whose decision a choice is replace it. Meaning unchanged.
- F-475, F-476, F-477: "Test:" or "Tests:" became "Evidence: observed in the test" or "in tests", so that each states the kind of its evidence.
- F-448: the expected failure `XXXArrayLiteralElementTypeArgChecker` and its detail section came with the moved claim.
- Row 1340: the message '... is not applicable to an argument of type Any' moved from the claim to the notes, so that the claim stays within 300 characters with the command's path.
- Row 918: to fit 700 characters of notes and 1,200 of row, "the trait's case declared as `PLUS`, 'Invalid overloading of PLUS in component OpenPlusControl'; a copy of the group trait beside a top-level `OTIMES` over two arrays" became "'Invalid overloading of PLUS' for the trait's case and 'Invalid overloading of OTIMES' for a group-trait copy beside a top-level `OTIMES`"; the spec citation lost its `Specification/` prefix and the reproducer its `ProjectFortress/` prefix, as the template writes them.
- Row 996: to fit 700 characters of notes, the measurement "Two cold compiles at 85e5eb1568, one under `-XX:hashCode=0`: 3 of `CompilerBuiltin`'s 241 classes differ, 37 of the one library's 2,189, closure tables among them" left the notes. It predates the closure-table order, and F-354 keeps it with that bound. "no valid program reaches it" left with it, from the sentence on `PLACE_ORDER`'s tie; the ledger's history keeps both.

## For the skill writer

- `.claude/skills/fortress-repo/references/interpreter.md:172`: "If it is unset, the pool has half the CPUs" leaves a reader to take one busy core at `FORTRESS_THREADS=1`; F-?1 (C32) gives about two, the JIT's the second (C82).
- `.claude/skills/fortress-repo/references/interpreter.md:154`: "The compiled path under the one library still gives the object's name (ledger R-1388)." is false; F-344 now points to F-123 for the compiled path's names (C80).

## Terms

- quick microGPT program: F-?1, P-30.
- decision D (the model's sized array types): F-58, F-450, F-478; rows 918 and 1427.
- the model-closure count command: rows 1340, 1346, 1428; F-58 names its path.
- orphaned functional method: F-354, row 996.
- step 7 of a gate: F-443.
- the Meet Rule, the No Duplicates Rule: F-429, F-478, row 918.
- rung, skeptic, compile ladder, probe Y: F-143, F-264, F-354, F-456 (the cold reader).
- P-45's positional rule: F-119, F-479 (stated in F-75, which both point to).
- a method condition on a trait's parameter: F-119.
- the snowman, an arrow type's empty domain: F-477.
- "pastes", the specification's joining of array elements in a literal: F-368.

## Decisions not taken

- Row 996 does not name the probe that C96 asks. Alternatives: a clause "a probe is owed", which is a plan in a row; or none, as written. The coordinator's C96 holds it.

## Questions for the curator

None.
