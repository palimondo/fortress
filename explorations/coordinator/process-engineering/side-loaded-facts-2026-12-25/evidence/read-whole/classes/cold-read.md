# Cold read of clean.txt: seven facts

Context used: `CLAUDE.md`, the `fortress-repo` skill's core, and its `references/` (`compiler.md` and `build-and-caches.md` in part, word searches in the others), without `revival-changes.md` and `sources.md`. No entry of the record, no report, no git and no source file was opened. Every cited F-, P- and R-number was therefore a closed door, and I say so only where the meaning depends on it.

## F-536: seven number classes and the old verifier

**Established:** At one commit, the compiled classes of seven number types of the one library (`ZZ`, `ZZ32`, `ZZ64`, `NN32`, `NN64`, `RR32`, `RR64`) passed only the JVM's older bytecode verifier. In each, a method has a place that two control paths reach, one with `this` and one with the Java payload class that the class extends (`FZZ32` for `ZZ32`). The stack-map frame there needs the common supertype of the two. ASM's own way loads both classes, which is impossible for the class just being written, so the frame said `Object`, and the newer verifier refused it. If the writer takes the superclass and interfaces of the class being written from what it was given, the frame names the payload class and the seven pass.

**Conditions:** Observed at `7462ce4ef5`, with a patch that adds this one answer. At class-file version 50 the fault is hidden, because the JVM falls back to the old verifier. At version 51 it is a `VerifyError`. The skill says that the tree now writes version 69, so there is no fall-back today.

**Consequence:** Whoever computes frames must answer a join that involves the class being written from its own header, never by loading it. The entry does not say this as a rule. The present mechanism is in F-521; the skill's `compiler.md` gives the usable form (use `ManglingClassWriter` or `CodeGenClassWriter`).

**Evidence:** The JVM's verification logs of two stress programs at version 50; the one-library suite at version 51; the unit test `StackMapJoinJUTest`, which guards the join now.

**Could not resolve:**
- Whether the title describes the tree today. It is in the past tense ("loaded only by"), and only the late sentence "How the tree answers every join: F-521" suggests that it is over. I conclude that it is history, from the skill and not from the entry. Unclear wording.
- "without this answer ... passed with it": "this answer" is understood, but only after a second reading. "that is its superclass and interfaces as the writer gets them" can first be read as part of the condition; it explains "header". Unclear wording, small.
- "two stress programs": not named. Missing detail, does not block.

## F-537: the frames probe's prototype of a registry

**Established:** A probe built a trial version of a table of class headers (superclass and interfaces) and used it to answer the joins of stack-map frames without loading a class. It covered also the classes that the class loader makes from templates, and tuples, arrow types and unions. In the runs of the one-library suite it answered every join; at compile it left 27 of 474 without an answer, and that with a second computation of each class's frames when its jar closes. The registry that is in the tree is narrower: for a stamped class, tuple, arrow or union that no class writer has begun, it says `Object`.

**Conditions:** The prototype is not in the tree. It ran at `7462ce4ef5`, at class-file version 51.

**Consequence:** Someone who wants precise frames for stamped classes, tuples, arrows and unions knows that it can be done, how, and at what cost: a second pass over each jar's classes, a table that lives as long as the JVM and can go stale, joins without an answer in a build from nothing, and more classes for the verifier to load (918 stamped classes against 887 in one run).

**Evidence:** The prototype's runs; code reading for the stale header and for the limits of the tree's registry; for stamped classes, an observation over the templates of four jars.

**Could not resolve:**
- "The registry in the tree does not have the last cost." This leaves open whether it has the other three. I read "the last cost" as the additional classes to load, and I infer that the others apply, or at least some. The second pass and the long life are properties that a worker on the tree's registry would want to know. Unclear wording, two readings.
- Whether `java/lang/Object` as the answer does any harm in the tree. F-536 shows that such a frame can be refused, and at version 69 a refused frame is an error. The entry does not say whether a program can meet this with a stamped class, a tuple, an arrow or a union, or why not. This is the thing that I most wanted from the entry. Missing content.
- "all but 27 of 474, where each class's frames are computed a second time": "where" can mean "in those cases in which" or "given that". I read it as "given that". It does not say what was compiled for the 474. Unclear wording.
- "a registry" is not explained: that it maps a class name to its header has to be inferred. "join" and "header" are explained only in F-536, so this entry does not stand alone. Unclear wording.
- "The frames probe" is known only from the path of the report. Small.
- `CC64MandelbrotStored`: a program that the entry does not place, and that the skill does not name. Does not block.

## F-538: names take most of the bytes of the class files

**Established:** In the compiled path's class files the names of classes, members and descriptors are most of the bytes, because each type is written out in full each time. In the one library's jars it was 70 %. A table of short codes for the common types would take the names to about 61 % and the class files to about 72 % of their size. References back to an earlier type add less than one point. Shorter names save space, not run time.

**Conditions:** Measured at `04d3f8648b`, on the one library's jars, each constant counted once, string constants left out. The share is larger in stamped classes (no number).

**Consequence:** The curator has chosen the table, without references back (P-194). Do not expect speed from it. Do not shorten the beginnings of the classes' own names without looking at the Java code that names these classes. Do not extract such a jar with plain `unzip`; list it, or use `javap`.

**Evidence:** Each name spelled anew, read back and counted; five runs each of two programs with either spelling; the sentence about the hot loop is inferred; no test checks the sizes.

**Could not resolve:**
- Whether the table is built. "The curator has decided on the table" and the conditional "would" of the neighbouring sentences suggest that it is not, but "takes the library's names to about 61 %" is in the present tense, and "with either spelling" shows that a build with it existed. A worker cannot tell which spelling the tree writes. Unclear wording, and the main gap of this entry.
- "Codes for the beginnings of the classes' own names": probably the prefix of a class's name, its package and component, as `fortress/CompilerBuiltin$`. The entry gives no example. Unclear wording.
- "References back to an earlier type within one name": understood as the substitutions of C++ name mangling. Clear enough.

## F-646: a compiled name has one reader and one writer

**Established:** `runtimeSystem/CompiledName.java` is the one place that takes a compiled name apart and puts one together. `read` is for the readable spelling, which the code generator and the class loader work with (`C$Box⟦T⟧`). `ofClass` is for a name as it stands in a class file or comes from the JVM. `spell` writes a name. For descriptors there are `Naming.descriptorTypes` (read) and `Naming.mapDescriptor` (translate). Between the readable and the escaped spelling only the mangling methods of `Naming` convert.

**Conditions:** Holds for the compiled path. Exceptions: names in string constants are in the readable spelling; two methods of `CodeGen` still mangle a descriptor to read its parameters; an instance of an object at an operator with two slashes together does not load (R-1750).

**Consequence:** Use these methods. Do not write a loop over the brackets and commas of a name, and do not escape a name twice.

**Evidence:** Code reading, `CompiledNameJUTest`, and the test program `compiler_tests/GenericOperatorSlash`.

**Could not resolve:**
- Which spelling `spell` returns, and which one `Naming.descriptorTypes` and `Naming.mapDescriptor` take. From "compute with the readable one" I infer the readable one for all three. As escaping twice is named as the mistake to avoid, the entry should say it. Missing content.
- "`CodeGen.forwardToMember` and `forwardToPrincipal` mangle a descriptor to read its parameters, where `Flatten.parameterCount` gives their number and `Naming.descriptorTypes` their types": "where" probably means "although", so that these two are left-over places that should use the other methods. It can also mean that they use these methods there. The entry does not say whether a worker is to mend them. Unclear wording, two readings.
- "a name in a string constant of a class file stays in the readable spelling", under "Limits": I cannot tell whether that is a gap or simply how it is. Unclear wording, small.
- "an object at an operator argument with two slashes together": read as an instance of a generic object whose `opr` static argument is an operator such as `//`. Understood after a second reading.
- `Naming`: no path. I assume `runtimeSystem/`, beside `CompiledName`. Small.

## No number: `InstantiationMap` and the static arguments in names

**Established:** When the class loader makes a class from a generic template, `InstantiationMap` decides where in the template's names a static argument replaces its parameter. In a class name, a descriptor and a field's name, every parameter is replaced: type, size or operator. In a method's name, only an `opr` parameter is. The class that owns a static member stays as it is if its name is one word. The arrow type after ✖ or ✚ in a name (the schema) stays too.

**Conditions:** For names in generic templates on the compiled path, when an instantiation's class is made.

**Consequence:** Do not translate a method's name, or the owner of a static member, by the rule for type names. If a name there happens to be the same as a static parameter's, the program compiles and dies as it runs.

**Evidence:** Three test programs: `FieldNamedAsStaticParameter` for a getter and a method, `ComponentNamedAsStaticParameter` for a static member, `OprInstancesApart` for one object at different operators. The rules for a field's name and for the schema are only read in the code.

**Could not resolve:**
- The entry has no number, so nothing can cite it. The other six have one. Perhaps it is new and gets its number on landing.
- "since only a component's class has such a name there": "there" is the place of a static member's owner, and "static member" a static member of the JVM class, not of Fortress. With "static parameter" and "static argument" in the same lines, "static member" is easy to misread. Unclear wording, resolved by the second reading.
- "It treats a field's name in the same way": the same way as a class's name, so a field called like a parameter is renamed, in its declaration and in its uses alike. I infer that this is harmless because both change together; the entry does not say it. The test called `FieldNamedAsStaticParameter` is given as evidence "for a getter and a method" and not for a field, which made me go back. Unclear wording, small.
- `✖` and `✚`: two marks in compiled names. The skill does not explain what each stands for, or the difference between them. The entry explains only what follows them. A concept of this compiler that I lack, not of the language; does not block.
- The place of `InstantiationMap` and `getStaticOwner` is not given, and only the first test has its folder. Small.

## F-589: the store of checked trees and jars

**Established:** The results of the phases and the jars are kept under names that hold a hash of everything that they were made from. An entry is never changed. A compile looks only whether the entry with the name is there, so dates do not count, and a compile gives the same as one from nothing. `X-<hash>.tfs.fingerprint` lists line by line what the hash covers: the kind of unit, for walk or for the compiler, the build's stamp, the switches, the library's root apis, the contents of the sources that it rests on, and the public methods of imported Java classes. The name of a tree also holds the path of its source and, for a command that stops early, the phase. That of a jar also holds what its code took from other components. `bytecode_cache/X.jar` is a link to the jar that a run of X loads.

**Conditions:** One exception: the stack-map frames of a class file depend on which other jars were there at its compile; the code behaves the same. Limits: `fortress run` checks nothing; a compile of a program does not look at the contents of the library's jars; a compiler with patched classes in front on the class path has the build's stamp, and so shares entries with the unpatched one; a switch that only prints prints nothing when the entry is found.

**Consequence:** Do not `touch` or empty the caches to force a compile. Put a new switch into `SWITCHES_OF_AN_ENTRY` if it changes what is kept, else into `OTHER_SWITCHES`; otherwise its first reader stops. Give a compiler with patched classes a caches folder of its own. Link a program again after a component that it uses was compiled against another api. A tool that writes to `bytecode_cache/X.jar` changes the store's entry. Use `fortress compile -debug repository 1 X.fss` to see what was found in the store.

**Evidence:** `repository/ComponentStoreJUTest`; R-1610 and R-1748 observed; the error for a missing jar and the last three limits read in the code.

**Could not resolve:**
- "The repository" in the title: the git repository of the project, or the Java package `repository/` with `GraphRepository`. I read the second, from the file names further on. "keeps ... in a store" with the first reading would say that the jars are committed. Unclear wording, two readings.
- "a store": the entry never says where it is. From the skill I take it for `analyzed_cache/` and walk's `interpreter_cache/` in the caches folder. Whether walk's parsed trees (`interpreter_parsed_cache/`) are part of it stays open. Missing content.
- "each checked tree", while the name also says whether a unit is "made for walk": walk does not run the checker, so its trees are not checked. I read "tree after the phases". Unclear wording.
- "A compile of a program does not look at the content of the library's jars, as `fortress link` does": link does look, or link does not look either. I read the first, and the skill supports it (link makes a missing library jar again). Unclear wording, two readings.
- "the switches that the command has on, and each switch that is set and can change what is kept, with its value": two kinds of switch, and the entry does not say what distinguishes them. I guess the options of the `fortress` command against the `-D` properties. Unclear wording.
- "the place of its source, within the checkout where it lies in one": read as the path relative to the checkout if the file is in one, else the full path. Understood after a second reading.
- "the two files run alike (R-1610)": the two files are not introduced. I read "the class file from this compile and the one from a compile from nothing". Unclear wording, small.
- "the stock compiler": the compiler of the build without the changed classes. Understood.
- The entry holds many subjects (names, fingerprint, switch lists, link, sweep, limits). It can be understood, but a single point is hard to find in it.

## F-634: the checker's time for `tests/RationalTest`

**Established:** In a probe's build, checking `tests/RationalTest` against the one library took 0.9 s of the checker's processor time in a JVM that had compiled the same program several times, and 3 to 4 s in a new JVM. About 2.5 s of the latter are the JVM's warm-up. Of the 0.9 s, about 0.7 s are the program's body, and three quarters of that the choice of the declaration for each call.

**Conditions:** Commit `ee490fb89e` with patches that are not the code that landed. One run each, with other work on the machine. Only the checker: not the start of the JVM, and not the reading of the library's apis.

**Consequence:** For a small program, most of the checker's time in a new JVM is warm-up. What is left is mainly the choice of declarations for calls that differ from each other, mostly by a numeral only, and for which a kept answer does not serve. The entry draws no conclusion of its own.

**Evidence:** Measured once each; the shares by a profile; no test checks a time.

**Could not resolve:**
- What holds for the tree now. The times are of a build that did not land, and the entry does not say what the landed code takes, or whether it is near. So I cannot say what a worker does with the numbers. Missing content, and the main gap of this entry.
- "An alike call gets the kept answer (F-633)": "alike" by which measure is in F-633. The following words show that a different numeral makes a different question. Clear enough.
- "the same on a library that declares `=` more than a hundred times, "8.6 The degenerate case"": understood as a pointer to one more section, with no result given. Small.

## Summary

| Entry | Result |
|---|---|
| F-536 | Clear in substance; the title does not show that it describes a past state |
| F-537 | Understood in the main; open: which costs the tree's registry has, and whether its answer `Object` does harm |
| F-538 | Clear, but for whether the table of short codes is built |
| F-646 | Clear, but for the spelling that `spell` and the `Naming` methods use, and the "where" about `forwardToMember` |
| `InstantiationMap` | Clear; it has no number |
| F-589 | Understood after a second reading; "The repository", "checked tree", "as `fortress link` does" and the two kinds of switch can be read two ways; the store's place is missing |
| F-634 | Clear as a measurement; what it says about the present tree is open |

No entry was blocked by a concept of the Fortress language. What stayed open is wording or missing content; the one unexplained term is ✖ against ✚ in compiled names.
