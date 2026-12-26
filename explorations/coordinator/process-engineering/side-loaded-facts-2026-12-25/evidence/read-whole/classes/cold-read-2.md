# Cold read of `clean.txt`

Read with `CLAUDE.md`, the `fortress-repo` skill's core, and term look-ups in its `references/` (not `revival-changes.md`, not `sources.md`). Nothing else was opened: no other entry, report, code or git. All seven entries are facts. The seventh has no number; I call it "unnumbered (InstantiationMap)".

In "Could not resolve", each item is marked **wording** (unclear or readable two ways) or **concept** (a term that I lack and did not find in the skill). "Resolved by the skill" is said where the entry alone was not enough.

## F-536: seven number classes and the old verifier

**Established:** The compiled classes of seven number types of the one library (`ZZ`, `ZZ32`, `ZZ64`, `NN32`, `NN64`, `RR32`, `RR64`) once carried a wrong stack-map frame. In a method where two paths meet, one with `this` and one with the Java payload class that the class extends, the frame should name the payload class. ASM works this out by loading both classes, but the class being written cannot be loaded yet, so the answer was `java/lang/Object`. The modern verifier refuses that. If the writer takes the superclass and interfaces of the class being written from what it was itself given, the frame is right. The tree's present mechanism, "the registry", gives the right answer too.

**Conditions:** The fall-back to the old verifier exists at class-file version 50 and not at 51 or above. There the wrong frame is a `VerifyError`. The observation is of a trial patch at `7462ce4ef5`, on the one library.

**Consequence:** Nothing is left to repair. Whoever writes a class with computed frames must answer for the class under construction from its own header, and not by loading it. A run that passes at version 50 does not show that the frames are right.

**Evidence:** JVM verification logs of two stress programs at version 50, the one-library suite at 51, `StackMapJoinJUTest`; a report section.

**Could not resolve:**
- "The registry in the tree": wording. The entry uses "the registry" with no word on what it is a registry of; only F-521 is cited. The skill does not use the word either; its passage on F-521 (class headers, `FortressClassWriter.getCommonSuperClass`) let me guess that it is a table of class headers.
- "ASM finds the common supertype by loading both classes": wording. The present tense reads as if the tree still does so. The skill says that the tree's writer loads no class. I take the sentence to describe ASM's default, not the tree.
- "this repair", "before this repair": wording, slight. The repair is described only by a "Where ..." clause, so I had to work out that this clause is the repair.
- The entry does not say which class-file version the tree has now. The skill says 69. Without it, "no class falls back to the old verifier" could be read as a statement about a tree at version 50, where a fall-back is possible.
- "the one-library suite": resolved by the skill (`one_library_tests/`, the onelibrary track), which does not use this name.

## F-537: the frames probe's prototype of a registry

**Established:** A trial version of the registry, not landed, could tell the common supertype of two classes from class headers alone, also for classes that the class loader makes from generic templates ("stamped"), and for tuples, arrows and unions. The registry that is in the tree does less: for those four kinds it answers `java/lang/Object`. That is enough today for stamped classes, because the verifier accepts `Object` where an interface is wanted. It would fail if generated code used the common superclass of two stamped classes as a class.

**Conditions:** The prototype was observed at `7462ce4ef5`, on the one-library suite at class-file version 51. It left 27 of the 474 joins asked in compiles unanswered. The tree's gap for tuples, arrows and unions is only read in the code; for stamped classes it was observed over the templates of four jars.

**Consequence:** Whoever generates code that needs a real common superclass of two stamped classes has to extend the tree's registry. The prototype shows how (header from the template; fixed rules for the others) and what it costs.

**Evidence:** The prototype's runs; code reading; an observation over the templates of four jars; two report sections.

**Could not resolve:**
- "a join with a stamped class, a tuple, an arrow or a union that no class writer has begun": wording. "that no class writer has begun" can belong to the union alone or to all four. "begun" is also unexplained: I take it as "whose class file no writer in this JVM has started to write".
- "Of these the registry in the tree has the second pass, and not the last": wording. Four costs are listed, and only the first and the fourth are answered. Whether the tree's registry can hold an old header in a long-running JVM, and whether it leaves joins unanswered in a build from nothing, stays open. These are the two that a worker would want to know.
- "join": wording, slight. It is never said that a join is the question for the common supertype of two types where control paths meet. F-536 describes the situation without the word.
- "would need it": wording, slight. "it" is a more precise answer than `Object`.
- "four jars": which four is not said.
- "union" as a thing that has a class or a header: concept. The skill mentions union types only in the checker. I do not know what a union's class is at run time.
- "`CC64MandelbrotStored`": a program not named in the skill. Its role is clear enough: a program that was run.

## F-538: names take most of the bytes of the class files

**Established:** In the one library's jars, 70 % of the class files' bytes are names (of classes, members and descriptors), because each type is written out in full at each occurrence. The curator decided on a table of short codes for common types, without back references. By measurement with a trial build it would bring the names to about 61 % and the class files to about 72 % of their present size. Two further ideas, back references and codes for the beginnings of class names, are measured too: the first gains almost nothing, the second a further 6 points but breaks Java code that names such classes by their text. It is a matter of size, not of speed.

**Conditions:** Measured at `04d3f8648b`, on the one library's jars; time measured on two programs, five runs each. Each constant counted once, string constants not counted.

**Consequence:** Expect smaller files from the code table and no faster run. Do not add back references. Do not `unzip` a library jar to disk; list it or use `javap`.

**Evidence:** A count over the names spelled anew and read back; a trial build; the `unzip` failure observed. That no hot loop touches a name is inferred. No test.

**Could not resolve:**
- Whether the table is in the tree: wording. "has decided to put" and "would take" say that it is not built; no sentence says so outright.
- "The names are read as a jar is opened and rewritten as the class loader stamps a class": "stamps" is not explained in this entry. F-537 explains it, and the skill describes the act but never uses the word. The skill uses "stamp" for something else, the hash of the built implementation (`implementation.stamp`).
- "twice in one name where the signature has it twice": wording, slight. I take it that the name of a member holds its signature.
- "Codes for the beginning of a class's own name too": understood, by the example.

## F-589: the disk caches are a store

**Established:** Each cache entry, a tree or a jar, has a file name that contains a hash of everything it was made from, and it never changes. A compile looks for the entry of that name and makes it only if it is missing. So dates play no part, and an incremental compile gives what a clean one gives. The hash's inputs are listed in a `.fingerprint` file beside the entry: kind of unit, walk or compiler, the build, the switches that matter, the root apis, the sources of all apis that the unit rests on, and the Java classes that it imports or names. `bytecode_cache/X.jar` is a link to the jar in use. For a jar, a compile also checks that its bytes are unaltered and that the wrappers of Java classes are of the present build. Old entries are swept, the newest few of each kind stay.

**Conditions:** `fortress run` does not detect a jar whose bytes a tool changed. A compile of a program does not look at the content of the library's jars, `link` does. Classes put in front of the build's on the class path are not in the hash. A switch that only prints is not in the name, so a compile that finds its entry prints nothing.

**Consequence:** Do not `touch` or empty a cache to force a compile. Put a new switch into `SWITCHES_OF_AN_ENTRY` or `OTHER_SWITCHES`, or the command that reads it stops. Do not write into `bytecode_cache/X.jar`. Use a caches folder of your own for a compiler with changed classes. Ask with `-debug repository 1` whether an entry was found.

**Evidence:** `ComponentStoreJUTest`, `ProgramPartsJUTest`, `ComponentFactsJUTest`; the missing-jar error, the helper classes and most limits only read in the code; four report sections.

**Could not resolve:**
- "`fortress run` compares what lies beside the program's parts and refuses parts that do not fit together": wording. What lies beside the parts, and what it means that two parts fit, is not said. I guess the fingerprints, and that each part was made from the same facts of the others. The skill names `P.parts` but not this check.
- "each fact that its code took from another component (F-630)": wording. "fact" here is not an entry of FACTS, and no example says what kind of thing it is. The skill has "what the code took from another component", no more.
- "each wrapper of a Java class that the code calls is this build's, since a caches folder has one wrapper for a class, and each compile that uses the class writes it anew": wording. "this build's" can mean the built compiler or this compile. The reason that follows "since" shows how a wrapper can come from another compile, but not what goes wrong then.
- "The jar's hash is the one that its fingerprint ends with": wording, slight. Up to here "hash" was the hash of the inputs, in the name. This is a second hash, of the jar's own bytes; only the reason that follows shows it.
- "such a link": wording, slight. It refers to `bytecode_cache/X.jar`, five sentences back.
- "a new switch stops its first reader": wording, slight. Resolved by the skill: the command that reads it stops.
- "the library's root apis": resolved by the skill, which lists the apis on which every api depends, without the word "root". For the one library I found no list.
- "R-1242": wording, slight. It is not said whether the row is closed.
- The entry is the longest of the seven, and what a worker must do stands scattered among the parts of the hash. I found the consequences, but only on a second reading.

## F-634: the checker's time for `tests/RationalTest`

**Established:** The static checker of the compiled path took 0.9 s of processor time for `RationalTest` in a JVM that had compiled it several times before, and 3 to 4 s in a new JVM. Most of the difference is the JVM's warm-up. In the warm case most of the time goes to choosing the declaration for calls that differ from one another mostly by a numeral.

**Conditions:** One run each, on a busy machine, on commit `ee490fb89e` with patches that are not identical to what landed. The checker alone, without JVM start and earlier phases. Against the one library.

**Consequence:** I can conclude that a check of a single program is dominated by warm-up, and that more kept answers help only if calls that differ by a numeral could share one. The entry itself draws neither conclusion.

**Evidence:** Measured, with a profile for the shares; three report sections; no test.

**Could not resolve:**
- What a worker should do with it: wording. The entry gives times and shares and no consequence.
- Whether the times hold for the tree as it is: wording. They are "before the repairs with which they landed", and it is not said whether those repairs changed the time.
- "the same on a library that declares `=` more than a hundred times": wording, slight. I take "the same" as the same measurement. Its result is not given.
- "An alike call gets the kept answer": wording, slight. An odd phrase for a call that asks the same question. "Kept answers" resolved by the skill.

## F-646: one reader and one writer for compiled names

**Established:** The code that takes apart or builds the JVM name of a compiled Fortress thing is gathered in `CompiledName` (`read`, `spell`, `ofClass`), and descriptors are read and translated by two methods of `Naming`. A name has a readable spelling, `C$Box⟦T⟧`, with which the code generator and the class loader compute, and an escaped one, which stands in class files. Only `Naming`'s mangle and demangle methods convert between them.

**Conditions:** Exceptions: names in string constants stay readable; `ManglingMethodVisitor` recognises a union's name by itself; two methods of `CodeGen` still mangle a descriptor just to read its parameters; an object whose operator argument contains `//` does not load (R-1750).

**Consequence:** Use these methods. Write no loop of your own over brackets and commas, and do not escape a name twice. If you edit one of the two `CodeGen` methods, use `Flatten.parameterCount` and `Naming.descriptorTypes` there.

**Evidence:** Read in the code; `CompiledNameJUTest`; `compiler_tests/GenericOperatorSlash`; two report sections.

**Could not resolve:**
- "an object at an operator argument with two slashes together": wording, slight. I read it as an instance of a generic object whose `opr` static argument is an operator with `//` in its name.
- "as in the name of an overloaded set": concept, slight. The skill does not say how an overloaded set is named, so I cannot say why such a name holds commas. The rule is clear without it.
- "takes a name as a class file or the JVM gives it": wording, slight. How that differs from the escaped spelling is not said (perhaps slashes against dots).
- "the name of a union": concept, as in F-537.

## Unnumbered (InstantiationMap): what is replaced when an instance is made

**Established:** When the class loader makes a class from a generic template, it puts static arguments in place of static parameters inside names, and how far it goes depends on what the name names. In class names, descriptors and JVM field names, every parameter is replaced. In a method's name, only an operator parameter is. The one-word name of the class that holds a static member is never replaced, because it is a component's name. The arrow type after ✖ or ✚ is not replaced.

**Conditions:** The class loader's making of instances on the compiled path. The JVM field's name and the schema are only read in the code.

**Consequence:** For a method's name, ask the map `oprs`, not the map of all parameters. Do not translate the class of a static member as a type's name; use `getStaticOwner`. Otherwise a program in which a method or a component has the same name as a static parameter dies as it runs.

**Evidence:** `compiler_tests/FieldNamedAsStaticParameter`, `ComponentNamedAsStaticParameter`, `OprInstancesApart`; the rest read in the code; two report sections.

**Could not resolve:**
- "every parameter is replaced: a type, a size or an operator": wording. The skill names four kinds of static parameter, with `bool` as the fourth. The entry does not say whether a `bool` parameter is replaced, or whether the list is only meant as examples.
- "static member": wording, slight. This is the JVM's `static` (a component's top-level function or variable), beside "static parameter", which is Fortress's. The two senses stand in one sentence.
- "the code that calls it has a static parameter `n`": clear after a second reading. The first sentence of the entry, "what a name names decides which static parameters it replaces there by their arguments", is hard, because "it" is the class loader and "there" the name.
- "`getMethodName`", "`getStaticOwner`", "`oprs`": wording, slight. Only `InstantiationMap` is named in the title, without a folder, and the class of these three is not said. The skill does not mention `InstantiationMap`.
- "schema", ✖ and ✚: not in the skill; the entry explains the schema well enough. What ✖ and ✚ each mark is not said, and not needed.

## Summary

| Entry | Result |
|---|---|
| F-536 | clear in the main; "the registry" is not said to be a registry of what |
| F-537 | main point clear; two of four costs left open for the tree's registry; "that no class writer has begun" reads two ways |
| F-538 | clear; "stamps" unexplained here, and the skill uses "stamp" for another thing |
| F-589 | main point clear; `run`'s check of the parts, "fact" taken from a component, and the wrapper check not understood in full |
| F-634 | clear as a measurement; no consequence for a worker, and unsaid whether it holds for the tree now |
| F-646 | clear |
| unnumbered (InstantiationMap) | clear; `bool` parameters not covered |
