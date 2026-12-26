<!-- The proposals of the re-sort of the chunk "classes" of FACTS (F-536, F-537, F-538, F-646, F-589, F-634), 2026-12-25, after the fix round: for each entry its new line, what changed in its meaning, where each sentence comes from, where each claim of the old text stands now, and what waits for others. -->

# The proposals of the chunk "classes"

`C1` and so on are the claim numbers of `plan.md`. "FP" is `perf-probes/frames-probe/REPORT.md`, "FF" `perf-probes/facts-fields/REPORT.md`, "NA" `perf-probes/names/REPORT.md`, "RN" `compile-ladder/rung-one-reader-of-names/REPORT.md`, "RC" `perf-probes/rational-compile/REPORT.md`, "RD" `compile-ladder/rung-checker-choice-of-declaration/REPORT.md`, "ST" `reviews/component-store-design-2026-12-23/NOTES.md`, "SW" `compile-ladder/rung-what-names-a-kept-result/REPORT.md`. "`main` now" is `b4129dfb62`. No program was run. No ledger row names an entry of the chunk or changes, so there is no `proposals.rewrite` and no `proposals.add`. The new lines stand in `clean.txt`, and with their notes in `proposals.apply` and `splits/F-646/`; each section below names the one that it is about.

**For the coordinator, outside the chunk:** F-521 still says that a stamped name's header comes from its template through `Instantiater`. The new F-537 says that such a join answers `java/lang/Object`, and points to F-521 for the registry in the tree. Until climb batch 46's record corrects F-521 the two disagree (FF, section 8). F-521's file path for the class writer is old now too: the class lies in `runtimeSystem/`.

## F-536

The line: `proposals.apply`, F-536.

**Meaning:** one claim is gone as no longer true (C5, the byte oracle's 887). The cause, which P-199 and P-200 rest on, is new.

**Sources.** The seven, their two types and the cause: FP 3.1. The fall-back and its end at version 50, and the `VerifyError` and the pass at 51: FP 3.2, 3.3 and 3.5. The registry in the tree gives the answer, and no class falls back: F-521. The test: `StackMapJoinJUTest.testJoinWithClassUnderConstruction`.

**Claims.** C1: the sentences from "Where the class under construction is read". C2: "read from its own header"; the patch's size and its rule for the other joins are the report's. C3: the sentence on version 51; the counts are the report's. C4: the seven names; `FlatString$FlatString` is removed. Looked for: which class a worker on the verifier has to watch. Its frame passed both verifiers before and after. C5: removed. Looked for: which count of stamped classes a byte comparison expects. The number is that of one day's code, and the comparison counts for itself. C6: the counts stand in P-200, their reasons in FP 3.6; no decision needs them, since no class is loaded for a join now. C7: the sentence on the registry in the tree. C8: removed. Looked for: whether a version can be raised. F-521 names what ran at 69. C9: "Evidence"; the JDK and the patch files are the report's. That the change names no library code stands in F-521 for the registry. C10: "Detail".

**Added sentences:** what the seven have in common and why the frame was wrong (decision: which class a new fall-back is to be looked for in); the test (which test to trust).

**Fix round:** the definition of a join is cut, and the entry says it without the term. The sentence on the tree says that the state is over. "Loaded only by" became "passed only".

## F-537

The line: `proposals.apply`, F-537.

**Meaning:** corrected in two places, both in the note. The registry in the tree also has no answer for stamped classes (C7), and it does not have the fourth cost (C6).

**Sources.** The answers: FP 4.2. The headers of stamped classes and the fixed rules: FP 4.1, item 4. The costs: FP 4.3; the build from nothing, FP 4.2 and 4.3. 887 "where only the class under construction was read": FP 4.3, mode `current`. What the tree's registry does not answer: `ManglingClassWriter.stampedHeader` at the base, and the comment of `runtimeSystem/ManglingClassWriter.java` on `main` now, read; FF, section 4. Whether that does harm: FF, section 4, "Work that needs the answer: none now", and the recommendation below it. The section speaks of stamped classes alone, and so does the entry. The second pass: F-521, and `recomputeFrames`, read. That the last cost is not there: F-521, 887 stamped classes on the landed code.

**Claims.** C1: the opening and the second sentence. C2: the headers of stamped classes and the fixed rules, for which F-521 cites the entry; the order of the sources is the report's. C3: the split is the report's; the first part of it is the third cost. C4: "the verifier takes `java/lang/Object` wherever an interface is wanted"; that an interface with unknown supertypes gets this answer is removed. Looked for: what a worker who changes the join has to keep. The comment at `getCommonSuperClass` says it there. C5: "Evidence"; the pass at 69 is F-521's. C6: the four costs. C7: the sentences on the registry in the tree, with P-200. C8, C9: "Evidence", "Detail".

**Added sentences:** whether the missing answer does harm (decision: whether generated code may use the common superclass of two stamped classes as a class); that the tree's registry has the second pass (decision: which costs a worker on it counts).

**Fix round:** P-200 is back. The other two costs are left out for the tree, since neither is settled in one word: `startJar` forgets the code generator's headers, and the third cost went with `13c2345128`.

## F-538

The line: `proposals.apply`, F-538.

**Meaning:** corrected in one place, the note's "More is out of reach". The opening speaks of all names and not of class names, and of the one library, as the old one did.

**Sources.** The share, the table and the references back: NA 4.4 (70.1, 60.6 and 72.3 %; 0.6 points). The names' share in stamped classes: 81.3 % for `CC64MandelbrotStored`, NA 4.4; for `MicroGptQuick` it follows from the same section's 45.5 and 55.8 %, about 81 %. The further step and its price: NA 4.6 and 4.4 (65.8 %). The processor time and the trial build: NA 4.5. What is decided: P-194. Where the cost falls: the old entry, by the mechanism. 255 bytes: NA 4.4, "Names over 255 bytes, which `unzip` cannot write: 42".

**Claims.** C1: the opening, with the share in the second sentence. C2: the opening and the sentence "A type is spelled again"; the brackets and escapes are F-646's. C3: the second sentence and the one on stamped classes. C4: the sentence on 255 bytes. C5: the two sentences on time; the JVM's cap of 64K bytes is removed. Looked for: whether a name can grow too long. The longest is far below it. C6: "The curator has decided". C7: the table's sentence and the one on references back. C8: corrected, as above. C9: "Evidence", with the run of `unzip`; its commands are in the note. C10, C11: "Evidence" and "Detail".

**Added sentences:** the codes for the beginning of a class's own name (decision: how far the compact spelling is taken).

**Fix round:** the opening no longer gives the full spelling as the cause of "most". With the table the names would still be 59 % of the bytes (`names/sizes.txt`). The table's sentences are in the conditional, so that nobody takes it for built.

## F-646, and the new entry NEW1

The lines: `splits/F-646/kept.md` and `splits/F-646/new-1.md`.

**Meaning:** corrected in one place, C13. `coveredApiCallTarget` counts no parameters. `apiDeclarationAbove`, which it calls, did at the base, `6f6a87fc66`, and does not at `1af6cf1378`, after six rungs of climb batch 46. So the entry names the two methods that hold on both, `forwardToMember` and `forwardToPrincipal`, and gives no number. Added: a comma outside the brackets belongs to the name, and which spelling each method takes.

**Sources.** The class: `runtimeSystem/CompiledName.java`, read. The comma: its comment at `read`; NA, section 3, "One behaviour changes, on purpose". Which spelling `descriptorTypes` and `mapDescriptor` take: their comments in `runtimeSystem/Naming.java`, "mangled or not" and "with each class name in it put through f". The two spellings: NA, section 2. The string constant: NA 4.3, "the class loader reads them as names in memory". The union: `ManglingMethodVisitor.visitTypeInsn`, read. The two methods of `CodeGen` and `Flatten.parameterCount`: read. NEW1: `InstantiationMap`, `Instantiater.visitField` and `visitMethod`, `MethodInstantiater.visitFieldInsn` and `visitMethodInsn`, `CompiledName.appendTo`, read; the second map, the same two classes, and RN, section 1, "through the opr parameters alone"; the static member, RN, section 9; what a schema is for, NA, section 2.

**Claims.** C1: the opening. C2: the second sentence; the list of kinds and the names of the other writers are removed. Looked for: how a worker finds the method to call. The class's comments name each one, in one file. C3 to C6: their sentences. C7: removed; F-18 owns how the loader makes an instance. C8, C9: NEW1, "A schema ... stays as it is". C10: NEW1, with the field's name, which the old text left out. C11: NEW1, the class that holds a static member. C12: its sentence. C13: "Limits", all four. C14: the tests, parted between the two. C15: "Detail", the rung's report in both.

**Where I left the plan:** it rewrites the entry in place. The opening on the reader and writer does not lead to what the loader replaces, and no other entry's opening does, so C8 to C11 get an entry of their own, in the same section. The opening of NEW1 names `InstantiationMap` and the class loader, which a searcher looks for.

**Added sentences:** the comma (F-603 cites the entry for it); the spelling that each method takes (decision: whether to escape a name first); the field's name (without it, "in a method's name only" reads as the whole list); the second map `oprs` (decision: which map a new place in the loader asks); "the program then dies as it runs" (RN, sections 1 and 9; decision: how much a wrong map matters).

**Fix round:** NEW1 credited `InstantiationMap` with the choice that its callers make. The subject is the class loader now. The prefix test of a union's name is back in F-646, since it is an exception to the opening. In NEW1's opening I kept the class loader as the subject and put the class in brackets, where `check.md` proposed the class as the subject.

## F-589

The line: `proposals.apply`, F-589.

**Meaning:** changed to `main` now, by the code of climb batch 46, `d51a5be512` and `13c2345128`. The plan asked for the entry of the base, but the code has moved, and the entry would put false sentences into FACTS. Four things changed:

- A run compares its parts and refuses those that do not fit. It judged nothing before (C10, R-1748).
- The exception of R-1610 is gone (C11): the code generator asks what the other component publishes, and the answer is a fact in the jar's name.
- A compile also checks the wrappers of the Java classes that the code calls.
- The hash also covers the helper classes that a component's own source names in strings.

**Sources.** The rest is the old entry, checked against `GraphRepository` (`load`, `fingerprint`, `treeFingerprint`, `codeFingerprint`, `keep`), `ComponentCode`, `StoreSweep` and `ProjectProperties`. The opening: P-211's words. The two kinds of switch: `Shell.settings`; SW, section 1. The helper classes: `GraphRepository.fingerprint` and `ForeignJava.helpersNamedIn`, read. The two checks: `ComponentCode.has` and its comment, read; ST, section 5, "The parts"; FF, section 4, decision 5. The run: FF, section 3; the comment of `runtimeSystem/ProgramParts.java`. "Each takes the other's entries for its own" joins C11 and C13: the stamp is in the name and is the same; FF, section 8, says that it still holds. The tests: `ProgramPartsJUTest.testAnotherInterface` and `testAWrapperOfAnotherVersionOfTheClass`, `ComponentFactsJUTest.testAClassFileIsTheSameWhateverJarsAreThere`, read; FF, section 5, has their runs.

**Claims.** C1: the opening and the second sentence. C2: the third. C3, C4: "What the hash covers" and the two sentences after it. C5, C7, C8: their sentences; the number of entries is now the constant's name, and the times that R-1242 was seen are the row's. C6: the first of the two checks. C9: the switch `-debug repository 1`, and the folder `analyzed_cache/`; the first half is removed. It is a rule of work, and `build-and-caches.md:57` states it. C10: replaced, as above; that a run opens no jar still holds and stays. C11: "Limits", but for R-1610. C12: the sentence on `getBoolean`. C13: the `touch` is the fact in C2, and the rule is the skill's; the changed compiler stands in "Limits". C14: "Evidence". C15: "Detail", without section 7 of ST, "What is not built": of its list, the check at `run` and the frames are built now, and no sentence of the entry rests on the rest.

**Added sentences:** why a jar's content is checked (decision: whether a script may write to `bytecode_cache/X.jar`); the check of the wrappers (without it, "a compile looks whether the entry is there" is misread where a component is made again); what a run compares (decision: whether a program must be linked again).

**For the applier:** batch 46's record will write this entry too, by FF, section 8. That section does not name the helper classes. If the batch's code should go back, the entry of the base stands in FACTS today.

## F-634

The line: `proposals.apply`, F-634.

**Meaning:** the time is now that of the measured tree, and says what it leaves out. The figures are the old ones.

**Sources.** RC 8.5: the table, the split, "Reading the library's apis is not in these numbers", the profile. "Several times": the seventh compile, RC 8.1. That the patches landed, with repairs: RD, sections 1 and 3. One run each and the other work: RC 8.2, and the old entry. The many declarations of `=`: RC 8.6 (117).

**Claims.** C1: the opening and the second sentence; the 703 assertions are the report's, and P-212 says "some 700". C2: "against the one library". C3, C4, C5: their sentences; the 222 is the report's. C6: removed. Looked for: whether the checker reaches the target of P-212. This is the whole compile, with the code generator. C7: "Limits" and the second sentence. C8: "Detail".

**Added sentences:** what the times leave out, and what warm means (decision: whether P-212's target is reached; it speaks of the checker's own work); an alike call's kept answer (without it, "the questions that differ" is misread).

**Fix round:** "which are not the code that landed" was wrong and is gone.

**For the coordinator:** P-212 says that F-634 "gives what it takes now". It gives what the tree of the patches took. A run of `perf-probes/rational-compile/tools/warm.sh` on `main` would give today's time.

## Questions for the curator

None.
