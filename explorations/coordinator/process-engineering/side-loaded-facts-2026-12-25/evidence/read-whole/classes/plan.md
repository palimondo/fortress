<!-- The plan of the chunk "classes" (6 entries of FACTS) of the clarity workflow's re-sort mode (tools/record-clarity/resort.md): entries that a decision cites, so that the coordinator reads them whole at each start, and that came in after the workflow's last run of 2026-12-04. By the coordinator's clone, 2026-12-25, at `686e65dc2a`; review-queue item 724. -->

# The plan of the chunk "classes": class files, their names and frames, the store of components

**Why this run.** The coordinator reads these entries whole at each start, since a decision of the curator's cites them. Each has passed a record landing, which brings an entry in line with its batch, and none has passed this workflow. The curator wants entries "so that they don't contain what they do not need to contain. They point to reports where they need to". They "mustn't contain things that go easily out of date. They must be evergreen." So the processor, the boot time, the load, the JDK's build, flags, counts to the unit and line numbers stand in the report that the entry names. The entry keeps the claim, its limits, and one size of an effect where a decision turns on it. A measurement stays as the measurement of the commit that it was taken at.

**What the decision takes from an entry stays in it,** with its conditions. The line below names it. POSITIONS itself does not change here.

**The map does not know these entries.** The sorting map of 2026-12-02 and the checks of 2026-11-24 were made before them. This plan stands in their place: the subjects and the fates below are the clone's, by one reading of the entries, and no source was opened for them. Where a rule of `resort.md` or a source says otherwise, the rule and the source hold, and `proposals.md` says so.

## Receivers and givers outside the chunk

None. The chunks `step`, `classes` and `calls` run side by side, and no claim crosses from one into another by this plan. The five chunks of `tmp/side-loaded-facts/` were rewritten on the same evening, so an entry that one of these points to can read otherwise by now: look at it in `FACTS.md`.

## The entries

- F-536: rewritten in place. Subject: the frames fix for the class under construction.
- F-537: rewritten in place. Subject: what the frames registry answers, and its costs.
- F-538: rewritten in place. Subject: the size of the compiled names.
- F-646: rewritten in place. Subject: the one reader and writer of compiled names.
- F-589: rewritten in place. Subject: the store of components.
- F-634: rewritten in place. Subject: the check of `tests/RationalTest`.

### F-536
- The plan's line: F-536 · rewritten in place: "the frames fix for the class under construction".
- Fates: P-199 and P-200 cite it. It describes a scratch patch, and the registry that landed took its place (F-521, P-200). What the two decisions need stays: which classes fell back, and that the fix ended it. Test the rest for a decision; the suites' counts, the class lists and the byte comparisons are the report's.
- Its claims, word for word (C1 is the opening):

~~~
C1. In the frames probe's scratch patch, recording the class under construction in `ManglingClassWriter.getCommonSuperClass` removes the seven verifier fall-backs, and the one library's classes then load at class-file version 51.
C2. A 78-line scratch patch records the class under construction at `visit` (name, access, superclass, interfaces) and applies ASM's join rule by name where that class is one side of a join; every other class is still loaded, as ASM does.
C3. With it and the version constant `V1_6` raised to `V1_7`, `testOneLibrary` passes 243 of 243, where at 51 without it 83 fail with `VerifyError: Bad return type` in `FortressLibrary$ZZ`, and `testQuick`'s three tracks pass, so the compiler's prelude loads at 51 too; the fall-backs go from 7 in `CC64MandelbrotStored` and 4 in `CC64Mandelbrot` to 0.
C4. Exactly 8 compiled classes change: the seven number classes that fell back, `fortress.FortressLibrary$ZZ`, `$ZZ32`, `$RR64`, `$ZZ64`, `$NN64`, `fortress.FortressBuiltin$NN32` and `$RR32`, and `FlatString$FlatString`.
C5. With the fix `CC64MandelbrotStored` stamps 887 classes, not the 894 of the unpatched run (F-538, what the compiled names cost), and the 887 are byte-identical to the unpatched run's: the old verifier loaded the other seven as it merged types (inferred from their names, not traced), so a byte oracle after the fix counts 887.
C6. Limits: at the measured code, the resolver answered every other join by loading, and fell back to `Object` for 455 of 510 compile queries and 1,360 of 3,973 run queries of the one-library suite (no component jar on the compile's class path, stamped names, and at run a second copy of each library class in the system loader); the scratch patch kept all of that, and the suite still passed at 51.
C7. The landed registry loads no class (F-521, the class-file version and its registry).
C8. Not run at 51: `testSystem`, the misc track, `testSpecData`, the gate's atomic runs and microGPT; no run above 51.
C9. Evidence: observed in the probe's runs at `7462ce4ef5`, whose implementation is `b8fccfd90d`'s, on JDK 25.0.5.1, with the scratch patches `perf-probes/frames-probe/a-current-class.patch` and `a-raise-51.patch`; the change names no library code and gives every program the same effect.
C10. Detail: `perf-probes/frames-probe/REPORT.md`, section 3.
~~~

### F-537
- The plan's line: F-537 · rewritten in place: "what the frames registry answers, and its costs".
- Fates: P-200 cites it for the answers and the costs: both stay. That a registry built on it landed stays as the pointer to F-521.
- Its claims, word for word (C1 is the opening):

~~~
C1. A frames registry that loads nothing answers every run query of the one-library suite, and at compile all but 27 of 474 once each jar's frames are computed again as it closes.
C2. The prototype reads, in order: the class under construction; every class that a writer in the JVM has begun; class headers from the bytecode-cache jars and the class path; and the loader's stamped names, worked out from their templates through `Instantiater`'s header alone, with fixed rules for tuples, arrows and unions.
C3. The 27 left: 15 forward references to components compiled later in a cold build order, 6 inside templates, whose frames the loader recomputes as it stamps them, and 6 tuple RTTI names that one more fixed rule would answer.
C4. Where an interface's supertypes cannot all be read it answers `Object`, which the verifier accepts wherever an interface is wanted.
C5. The one-library suite passed 243 of 243 at class-file version 51 in this mode, and the landed registry passes it at 69.
C6. Costs: a second pass over every class of each jar; a registry that lives for the whole JVM and can go stale in a long-running one; the cycles of a cold build order; and more classes stamped at verification, 918 against 887 for `CC64MandelbrotStored`, since precise frames make the verifier load them.
C7. A registry built on it landed as the compiled path's one answer to a join (P-200), without those fixed rules (F-521, the class-file version and its registry).
C8. Evidence: observed in the probe's runs at `7462ce4ef5`, whose implementation is `b8fccfd90d`'s, on JDK 25.0.5.1.
C9. Detail: `perf-probes/frames-probe/REPORT.md`, section 4.
~~~

### F-538
- The plan's line: F-538 · rewritten in place: "the size of the compiled names".
- Fates: P-194 cites it: the share of the bytes, what the codes save and where the cost falls stay. The exact byte counts, the script and the `unzip` run are the report's.
- Its claims, word for word (C1 is the opening):

~~~
C1. The compiled path's class names are an uncompressed encoding of the generic signature, and the names are 70 % of the one library's compiled class-file bytes.
C2. The scheme transliterates: each type in a signature is written out in full, with symbol characters for what the JVM reserves in a name (the ⟦ ⟧ brackets for static arguments, backslash escapes for slashes), and nothing back-references a repeated type, so one name spells the same type twice where the signature does.
C3. Counted on the one library's 14 jars at `04d3f8648b`, each entry of a class file's constant pool once and string constants left out, the names of classes, members and descriptors are 4,338,781 of 6,186,633 class bytes, 70.1 %, and 81.3 % of the 894 classes that `CC64MandelbrotStored` stamps.
C4. Some jar entries have names longer than the filesystem's 255-byte cap on one file name, the longest 699 bytes, so extracting such a jar with plain `unzip` fails entry by entry while listing and `javap` work.
C5. What it costs and where: the bytes are read at the jar's parse and rewritten by the class loader at each stamping, load-time work; the JVM's own cap on a name is about 64K bytes; run-time dispatch and hot loops use resolved classes and touch no name, so no steady-state cost arises by mechanism, and a program takes as long with shorter names (five runs each of `CC64MandelbrotStored` and `MicroGptQuick`).
C6. A compact scheme is decided (P-194).
C7. What it saves, measured by spelling every name anew and reading it back: a table of short codes for the common types takes the names to 60.6 % of their bytes in the library and to 46.8 % in those stamped classes, the class files to 72.3 % and 56.7 %; back-references within one name take less than one point more.
C8. More is out of reach while a descriptor holds each class's full name, as the JVM reads it.
C9. Evidence: `perf-probes/names/tools/Sizes.java`, its output `sizes.txt` beside the report; the unzip failure and the 699-byte name, a run of `unzip -o` and `unzip -Z1` on `fortress.FortressLibrary.jar` of `b8fccfd90d`.
C10. No test checks it.
C11. Detail: `perf-probes/names/REPORT.md`, "4.4 The numbers" and "5. The evidence against the plan".
~~~

### F-646
- The plan's line: F-646 · rewritten in place: "the one reader and writer of compiled names".
- Fates: P-194 cites it for the one encoder and decoder. The two spellings, the choices that a later worker would get wrong and the limits stay; what the method names say already goes.
- Its claims, word for word (C1 is the opening):

~~~
C1. A compiled name has one reader and one writer, `runtimeSystem/CompiledName.java`.
C2. `CompiledName.read` takes a name of the code generator or the class loader apart into its stem, its static arguments, each a name again, and its rest, which is what follows their closing bracket; `ofClass` reads the name that a class file or the JVM gives; `kind()` says what a name names: a tuple, an arrow, a size, a stamped class, a generic function's class; `text`, `spell` and `spellAtOperators` write one.
C3. A descriptor is read by `Naming.descriptorTypes` and translated by `Naming.mapDescriptor`.
C4. A name has two spellings, the team's (`Papers/Implementation/TypeMapping.tex`).
C5. The code generator and the class loader build names and take them apart in the readable one, `C$Box⟦T⟧`.
C6. A class file holds the escaped one, and only `Naming`'s methods of mangle and demangle go from one to the other.
C7. The class loader makes the class of an instance, such as `Box[\ZZ32\]`, from the template that the compiler wrote for the generic type, and puts the static arguments in the place of the parameters.
C8. It changes nothing in a schema.
C9. A schema is the arrow type after ✖ or ✚ in a name, and it tells declarations of one name apart.
C10. Elsewhere it replaces a parameter where a class or a descriptor names a type, a size or an operator, and in a method's name for an `opr` parameter alone.
C11. Where the class that holds a static member has a name of one word, as `A`, that class is a component's, and the loader keeps the name, also where a static parameter is called `A` (`InstantiationMap.getStaticOwner`).
C12. The choices a later worker would get wrong: a loop of one's own over a name's brackets and commas, and a name escaped twice.
C13. Limits: a name in a string constant stays in the readable spelling; `ManglingMethodVisitor` tests the prefix `Union⟦` by itself; three methods of `CodeGen` still count a descriptor's parameters by themselves, by mangling it (`coveredApiCallTarget`, `forwardToMember`, `forwardToPrincipal`), and whoever edits one can ask `Flatten.parameterCount`, which answers the same; an object at an operator argument with two slashes together does not load (R-1750).
C14. Tests: `runtimeSystem/CompiledNameJUTest`; `compiler_tests/FieldNamedAsStaticParameter`, `ComponentNamedAsStaticParameter`, `GenericOperatorSlash`, `OprInstancesApart`.
C15. Detail: `compile-ladder/rung-one-reader-of-names/REPORT.md`, "1. What was wrong, and what changed"; every place that reads or writes a name, `perf-probes/names/REPORT.md`, "8. Every place that writes or reads a name".
~~~

### F-589
- The plan's line: F-589 · rewritten in place: "the store of components".
- Fates: P-211 cites it for the entries named by all that they were made from. The rule, what is in the name, the limits and the choices that a later worker would get wrong stay. Climb batch 46, which has not landed as this plan is written, changes what a run checks and when a build empties the caches: write the entry for the base, and name in `proposals.md` each word that this makes false.
- Its claims, word for word (C1 is the opening):

~~~
C1. The repository keeps what it made in a store: an entry never changes, its name holds the hash of all that it was made from, and a compile only looks whether the entry of that name is there.
C2. So no date decides anything: a `touch` compiles nothing, a text that comes back is there at once, and a compile gives what a compile from nothing gives, whatever ran before it.
C3. The lines of the hash lie in a file beside the entry, as `X-<hash>.tfs.fingerprint` (`repository/Fingerprint.java`; `GraphRepository.fingerprint`): the unit, a component or an api; walk or the compiler; the stamp of the built implementation; the settings, which are the switches that the command has on and each switch that is set and can change what is kept, with its value (`ProjectProperties.switchesSet`); the names of the library's root apis, on which every unit depends; each source that the unit rests on, by its content, its own and those of the apis that it names, at any depth, and of the root apis; and each imported Java class, by its public methods.
C4. The name of a tree holds its source's place too, by its place in the checkout where it lies in one, and, for a command that stops early, the phase, as `until TYPECHECK`; the name of a jar holds each fact that its code took from another component (F-630).
C5. `bytecode_cache/X.jar` is a link to the jar that a run of X loads: a compile or a link of X sets it, and a refused compile leaves it as it was.
C6. One check reads content: a compile makes X's jar again if its content is not the one that its fingerprint ends with.
C7. A compile that leaves no jar stops with an error, since it hashes its jar and moves it into the store (read in the code, `repository/ComponentCode.java`, `keep`; R-1242, the one time that five compiles left none and reported success).
C8. A unit's four newest entries of each kind stay, and each jar that such a link or a linked program uses (`repository/StoreSweep.java`).
C9. To force a compile, change the text or remove `analyzed_cache/X-*`; `fortress compile -debug repository 1 X.fss` says of each unit "In the store" or "Not in the store".
C10. Limits: `fortress run` judges nothing and looks at no jar's content, so a program that was only compiled can meet a component that was compiled since against another api, and dies as it runs, `NoSuchMethodError` (R-1748, observed).
C11. The others are read in the code: a compile of a program does not look at the library's jars, as `fortress link` does; the class headers of other components that the code generator reads for a stack-map frame are in no fingerprint (R-1610); a compiler run with classes put before the build's on the class path has the build's stamp; and a switch that only prints, as `fortress.bytecode.list`, is in no name, so a compile that finds its entry prints nothing with it.
C12. `ProjectProperties.getBoolean` answers only for a switch of one of two lists, `SWITCHES_OF_AN_ENTRY`, which are in the names, and `OTHER_SWITCHES`, which change nothing kept, so a new switch stops its first reader until it stands in one.
C13. The choices a later worker would get wrong: a `touch` to force a compile, and letting a compiler that is changed by classes put before the build's write into a folder that the stock one uses.
C14. Tests: `repository/ComponentStoreJUTest`.
C15. Detail: `reviews/component-store-design-2026-12-23/NOTES.md`, "5. What is built" and "7. What is not built, and what it needs"; `compile-ladder/rung-store-of-components/REPORT.md`, "1. What was wrong, and what stands there now"; the switches, `compile-ladder/rung-what-names-a-kept-result/REPORT.md`, "1. The switches in the name of a kept result".
~~~

### F-634
- The plan's line: F-634 · rewritten in place: "the check of `tests/RationalTest`".
- Fates: P-212 cites it for the time that the check takes. The time and what it is made of stay; the host, the patches and the counts are the report's.
- Its claims, word for word (C1 is the opening):

~~~
C1. The compiled check of `tests/RationalTest`, 703 assertions on fractions, takes 0.9 s of CPU in a warm JVM and 3 to 4 s in a new one.
C2. Against the one library.
C3. About 2.5 s of a new JVM's time are its warm-up.
C4. Of the program's own 0.9 s, 0.7 s are the check of its body.
C5. Three quarters of that go to 222 distinct questions of which declaration a call runs (F-633, a call's kept answer), most of them distinct by a numeral.
C6. The whole compile takes 3.8 s of CPU among 1,540 others in one JVM.
C7. Limits: no test checks a time; the numbers are the probe's, one run each on a shared 2.10 GHz host, on `ee490fb89e` with seven patches, before the repairs of the rung that landed them.
C8. Detail: `perf-probes/rational-compile/REPORT.md`, "8.2 The steps and their gain", "8.5 Where the 3 to 4 s go" and "8.6 The degenerate case".
~~~

