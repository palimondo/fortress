<!-- The check of the re-sort of the chunk "classes" of FACTS (F-536, F-537, F-538, F-646 with its new entry, F-589, F-634), 2026-12-25, at `b4129dfb62`: each new line against its sources and the code, the cold reader's answers, the coverage of every claim of plan.md, the rules of resort.md, and what the new text adds. -->

# The check of the chunk "classes"

"FP" is `perf-probes/frames-probe/REPORT.md`, "FF" `perf-probes/facts-fields/REPORT.md`, "NA" `perf-probes/names/REPORT.md`, "RN" `compile-ladder/rung-one-reader-of-names/REPORT.md`, "RC" `perf-probes/rational-compile/REPORT.md`, "ST" `reviews/component-store-design-2026-12-23/NOTES.md`. "The base" is `6f6a87fc66`, the commit that the assessment read; "`main` now" is `b4129dfb62`, which holds the code of climb batch 46's rungs, and not yet their record. Code was read at both. No Fortress program was run.

## In short

| Entry | Fidelity | Comprehension | Coverage | Rule |
|---|---|---|---|---|
| F-536 | pass | 1 wording | pass | 1 failure |
| F-537 | pass | 3 wordings | 1 failure | pass |
| F-538 | 1 failure, 1 small | 2 wordings | 1 failure | pass |
| F-646 | pass | 3 wordings | 1 failure | pass |
| NEW1, from F-646 | 1 failure | 2 wordings, 1 concept | pass | pass |
| F-589 | 1 failure | 3 wordings | 2 failures, and 1 in `proposals.md` | pass |
| F-634 | 1 failure | 1 wording | pass | pass |

The five that matter most:

1. **F-589 is false on `main` now**, as the writer says. His list of what to take out is wrong in one place and lacks two others (F-589, points 6 and 7).
2. **F-634** says that the probe's patches "are not the code that landed". They did land, with repairs. The cold reader read it as "a build that did not land".
3. **NEW1** credits `InstantiationMap` with a choice that its two callers make. A worker who follows the entry can still make the mistake that it warns of.
4. **F-538's opening** gives a cause that the source's own numbers contradict.
5. **F-537** drops the pointer to P-200. So nothing says that the tree does less than the curator's decision asks.

## The mechanical checks

- An opening that holds `R-N`, `P-N` or `F-N`: none printed.
- A row that names an entry or a decision: there is no `proposals.rewrite` and no `proposals.add`, and none is needed.
- `clean.txt` holds the same seven lines as `proposals.apply` and `splits/F-646/`. No line number stands in any of them.
- `record.py apply` on a scratch copy took `proposals.apply` whole: F-536, F-537, F-538, F-589 and F-634 rewritten.
- `record.py split F-646 ... --dry-run`, which the writer could not start, accepts the folder: the new entry gets F-664, in "Execution model".
- `repoint.md` of the split is right to be empty. F-603, P-194 and PLAN's three lines (191, 217, 227) mean the reader and writer.

## F-536

**Fidelity: pass.** The seven names, the join of `this` with the payload class and `Object` as the old answer: FP 3.1. No fall-back with the class's own header: FP 3.2. The `VerifyError` at 51 and the suite that passes with the answer: FP 3.3 and 3.5. `StackMapJoinJUTest.testJoinWithClassUnderConstruction` exists, and the class writer answers such a join from its own header, at the base and on `main` now.

**Comprehension**

1. Wording. The reader could not tell from the entry that the state is over: "I conclude that it is history, from the skill and not from the entry." The only hint is "How the tree answers every join: F-521." Proposed in its place: "The registry in the tree gives this answer too, and no class falls back to the old verifier (F-521)." F-521 says both.
   Also: a verifier checks a class and does not load it. In the opening, "loaded only by the JVM's old verifier" becomes "passed only the JVM's old verifier".

**Rule**

2. Failure. "A join asks for the common supertype of two types that reach one place by two control paths." This explains a term, which `resort.md` sends to `concepts.md`; the writer listed it there too. F-521, to which this entry points, has the same definition. Proposed: cut the sentence and say it without the term at the first use, in the opening: "because the class writer, as it computed a stack-map frame, could not find the common supertype of the class under construction and another class". In the body, "ASM answers a join by loading both classes" becomes "ASM finds the common supertype by loading both classes", and "the join names the payload class" becomes "the frame names the payload class".

**Coverage: pass.** C5's 887 and C8 are rightly gone: F-521 holds 887 as an observation of its own, and what ran at 69. C6's counts stand in P-200. No live file cites the entry for `FlatString$FlatString` or for a count.

## F-537

**Fidelity: pass.** Both corrections hold.
- `stampedHeader` at the base gives no header, by the code and by FF, section 4 ("Of 1,097 templates in four jars none gave one"). On `main` now the method is gone, and the comment of `runtimeSystem/ManglingClassWriter.java` says that such a join answers `java/lang/Object`.
- The 918 stamped classes are the prototype's (FP 4.3). The landed registry gave 887 (F-521).

**Coverage**

1. Failure. C7 had "landed as the compiled path's one answer to a join (P-200)". The new text has no P-200, and `proposals.md` does not say that it went. P-200 is the curator's, and it says that the registry "answers every question of two classes' common supertype". The new text says that the tree does not, for four kinds of class. Without the pointer a worker takes the gap for the design, or fills it without knowing that it is an exception to a decision (`CLIMB-BATCH-46.md`, line 25, puts it to him so).
   Proposed: "The registry in the tree (F-521), which builds the curator's decision P-200, has no answer for these: ..."

**Comprehension**

2. Wording. The reader wanted most to know whether `java/lang/Object` does harm. FF, section 4, answers it, and the answer changes what a worker writes in the code generator. Proposed after "says `java/lang/Object`": "No program needs more, since the verifier takes `java/lang/Object` wherever an interface is wanted; generated code that uses the common superclass of two such classes as a class would need it."
3. Wording. "The registry in the tree does not have the last cost" leaves the other three open. Proposed: "Of these the registry in the tree has the second pass (F-521), and not the last." The other two are not settled in one word: `startJar` forgets the code generator's headers, and the third cost went with `13c2345128`.
4. Wording. "all but 27 of 474, where each class's frames are computed a second time" has two readings, and 474 of what is not said. Proposed: "and all but 27 of the 474 that the suite's compiles asked, with each class's frames computed a second time as its jar closes".

**Outside the chunk:** F-521 contradicts this entry until batch 46's record corrects it. The writer says so.

## F-538

**Fidelity**

1. Failure, the opening. "take up most of the bytes of the compiled path's class files, **since** each type in a name is spelled out in full." The source shows otherwise. With the table of short codes the names still have 2,628,100 of 4,475,952 bytes, 59 % (`perf-probes/names/sizes.txt`, first block). So spelling types in full makes the share larger, and is not why it is the most. The old opening stated the two side by side. The subject has also grown: the old opening had "the one library's", and only its jars and stamped classes were counted.
   Proposed: "**The names of classes, members and descriptors, in which each type is spelled out in full, take up most of the bytes of the one library's class files.**" The body then begins "In its jars at `04d3f8648b` ...".
2. Small. "In the classes that the class loader stamps the share is larger still": counted for one program, 81.3 % for `CC64MandelbrotStored`. For `MicroGptQuick` the same share follows from NA 4.4 (its names to 45.5 %, its class files to 55.8 %). Proposed: "In the classes that the class loader stamped for two programs the share is larger still, and the table saves more."

Everything else holds: 70 %, 61 %, 72 %, 66 % and "less than one point more" (NA 4.4); the correction of "More is out of reach" (NA 4.6 and 5.6); the times (NA 4.5).

**Coverage**

3. Failure. C9 had the evidence of C4, "the unzip failure and the 699-byte name, a run of `unzip -o` and `unzip -Z1`". The new "Evidence" speaks of the spelling alone. The cited section says only that `unzip` cannot write such names; that listing and `javap` work stands in no section that the entry names. Proposed, in "Evidence": "the `unzip` failure and the listing, observed by a run;".

**Comprehension**

4. Wording, the reader's main gap: whether the table is in the tree. "The curator has decided on the table" stands beside "takes", in the present. Proposed for the three sentences from "A table of short codes": "The curator has decided to put a table of short codes for the common types in the place of this spelling, with no reference back to an earlier type of the name (P-194). It would take the library's names to about 61 % of their bytes and its class files to about 72 %. References back would save less than one point more of the class files." This needs no state word: the opening says how the tree spells.
5. Wording. "Codes for the beginnings of the classes' own names too" is unclear without an example. Proposed: "Codes for the beginning of a class's own name too, as `fortress/FortressLibrary$` in `fortress/FortressLibrary$Maybe`, would ..."

## F-646

**Fidelity: pass.** `read`, `ofClass`, `spell` and the comma: `CompiledName.java`, its comments. `forwardToMember` and `forwardToPrincipal` mangle before they read, at the base and on `main` now. C13's `coveredApiCallTarget` was wrong, and the correction holds.

**Coverage**

1. Failure. C13's "`ManglingMethodVisitor` tests the prefix `Union⟦` by itself" is removed. It is an exception to the opening, "has one reader", and it still holds: at the base for a union, on `main` now for an intersection too (`visitTypeInsn`). With it gone, the limits name `CodeGen`'s two methods alone, and a reader takes them for the only places left. Whoever changes how a union is named, or what stands for it at the JVM, would miss this one. NA, section 8, lists it, but as of the probe's commit.
   Proposed, among the limits: "`ManglingMethodVisitor` tells the name of a union by its first characters, without `CompiledName`;".

**Comprehension**

2. Wording. The reader could not say which spelling `spell` and the two methods of `Naming` take, though "a name escaped twice" is the mistake to avoid. By the comments: `read` and `spell` take the readable one, `descriptorTypes` a descriptor "mangled or not", and `mapDescriptor` hands on each class name as it stands. Proposed: "`read` takes apart a name in the readable spelling (below) and `spell` puts one together; `ofClass` takes a name as a class file or the JVM gives it." and "A descriptor in either spelling is read by `Naming.descriptorTypes`, and translated name by name by `Naming.mapDescriptor`."
3. Wording. "mangle a descriptor to read its parameters, where `Flatten.parameterCount` gives ..." has two readings. Proposed, close to the old text: "`CodeGen.forwardToMember` and `forwardToPrincipal` still mangle a descriptor only to read its parameters; whoever edits one can ask `Flatten.parameterCount` for their number and `Naming.descriptorTypes` for their types;"
4. Wording, small. "a name in a string constant ... stays in the readable spelling": the reader could not tell a gap from a rule. NA 4.3 has the reason. Proposed: add "since the class loader reads it as a name in memory". Also give `Naming` its folder once: `runtimeSystem/Naming.java`.

## NEW1, from F-646 (F-664 by the dry run)

**Fidelity**

1. Failure. "`InstantiationMap` decides in which names ..." and "In a method's name it replaces an `opr` parameter alone". The class does neither. `getMethodName` replaces each word that its map holds, of whatever kind. The choice is made by its callers: `Instantiater` and `MethodInstantiater` hold two maps, `types` (or `xlation`) with all static parameters and `oprs` with the `opr` parameters alone, and ask `oprs.getMethodName`. RN, section 1, says so: "`MethodInstantiater` now rewrites a called method's name through the opr parameters alone". The old text had the class loader as the subject. As it stands, a worker who adds a place in the loader and calls `getMethodName` on the map at hand believes himself safe, and brings R-1630's defect back.
   Proposed opening: "**Where the class loader makes an instance of a generic template, what a name names decides which static parameters `InstantiationMap` replaces in it.**"
   Proposed for the sentence on a method: "In a method's name only an `opr` parameter is replaced. `getMethodName` replaces each parameter that its map holds, so `Instantiater` and `MethodInstantiater` ask a second map, `oprs`, which holds the `opr` parameters alone. So a getter or a method `n` keeps its name where the code that calls it has a static parameter `n`."
   Proposed for the choice: "to ask the map of all parameters for a method's name, or to translate the class of a static member as the name of a type; the program then dies as it runs."

Everything else holds: a field's name goes through `getTypeName` in `Instantiater.visitField` and `MethodInstantiater.visitFieldInsn`; `getStaticOwner` leaves a name of one word; a schema is left by `CompiledName.appendTo` and `getMethodName`; programs died so (RN, sections 1 and 9). `InstantiationMap` is the same file at the base and on `main` now.

**Comprehension**

2. Wording. "since only a component's class has such a name there": "there" was misread at first. Proposed: "a name of one word is a component's there, since a static parameter has no static member" (RN, section 9).
3. Wording, small. "It treats a field's name in the same way" made the reader go back, since `FieldNamedAsStaticParameter` is cited for a getter and a method. Proposed: "It treats the name of a JVM field in the same way".
4. Concept: ✖ and ✚, which the reader did not know apart. By `Naming.java` both stop the rewriting: ✖ stands before the schema of a generic method's name, ✚ before that of a closure's class. Where: `fortress-repo`, `references/compiler.md`, with "schema". `concepts.md` says that "schema" belongs to this entry; F-36, F-474, F-490, F-603, F-354 and F-372 use it too.

**The split** is right, and departs from the plan for a reason that holds: no other opening leads to what the loader replaces.

## F-589

**Fidelity**, against the code of the base

1. Failure, the opening. "The repository keeps each **checked** tree". Walk's trees are in the store ("made for walk or for the compiler", in the same entry), and walk does not run the checker. A command that stops before the checker keeps its tree too (ST, section 5, patch 0008). The old text had "what it made". The reader stumbled here, and at "The repository", which he took for a moment for the git repository.
   Proposed, by P-211's words: "**The disk caches are a store: each tree and each jar lies there under a name that holds the hash of all that it was made from.**"

All else holds at the base: `Fingerprint`, `GraphRepository.fingerprint`, `treeFingerprint`, `codeFingerprint`, `load` and `keep`, `ComponentCode`, `StoreSweep.KEPT`, `ProjectProperties`.

**Coverage**

2. Failure. The old text gave the store's place once, in "remove `analyzed_cache/X-*`" (C9). The cut of that rule of work is right (`build-and-caches.md`, line 57, has it), but the place went with it. The reader: "the entry never says where it is". Proposed: "in a file beside the entry, as `analyzed_cache/X-<hash>.tfs.fingerprint`".
3. Failure. C11 had "the class headers of other components that the code generator reads for a stack-map frame are in no fingerprint (R-1610)". The new sentence says only that the frames depend on which jars are there. So the opening, "all that it was made from", stands without its exception. Proposed: "One exception: a class file's stack-map frames depend on which other components' jars are there as it is compiled, which the hash does not cover; two class files that differ so run alike (R-1610)." This also mends "the two files", which the entry had not introduced. For `main` now the whole sentence goes, since R-1610 is fixed there (FF, section 8).

**Comprehension**

4. Wording. "A compile of a program does not look at the content of the library's jars, as `fortress link` does" has two readings. Proposed: "`fortress link` looks at the content of the library's jars; a compile of a program does not."
5. Wording. "the switches that the command has on, and each switch that is set and can change what is kept, with its value": the reader could not tell the two kinds apart. By `Shell.settings` and the switches' report, section 1: "the switches of the phases that the command itself turns on; each switch that a property, the environment or a configuration file sets and that can change what is kept, with its value;".

**What `13c2345128` and `d51a5be512` make false: the writer's list needs three changes**

6. Coverage. The limit on `fortress run` is not to go whole. "`fortress run` ... looks at no jar's content" is still true on `main` now: "It reads no source and opens no jar" (FF, section 3; the comment of `runtimeSystem/ProgramParts.java`). So a jar that a tool wrote over runs as it is, which bears on the same entry's sentence on writing through the link. For `main` now: "`fortress run` compares what lies beside the parts and opens no jar, so a jar that a tool wrote over runs as it is."
7. Two more sentences need words:
   - "a compile only looks whether the entry of that name is there", and "so one check reads content". A compile now also makes a component again where a wrapper of a Java class that its code calls is not this build's (`ComponentCode.has`, `ProgramParts.hasItsWrappers`; FF, section 4, decision 5).
   - "and the public methods of each imported Java class". For a compile the hash now covers the Java helper classes that the component's own source names in strings too (`GraphRepository.fingerprint`, `ForeignJava.helpersNamedIn`, from `d51a5be512`). FF, section 8, which is to correct F-589, does not name this one.

**For the judge:** the plan asked for the entry of the base, and the code has moved since. Applied as it stands, the line writes sentences into FACTS that are false on `main` now; so does the line that FACTS holds. Either the fix round writes it for `main` now, without the exception of point 3 and with points 6 and 7, or it waits for batch 46's record.

**Coverage: the rest passes.** C10's message is R-1748's. The number of entries is now the constant's name. The skill's lines that cite the entry (`compiler.md` 63 and 299; `sources.md` 209, 220, 1855, 2591 to 2712) still find what they cite it for.

## F-634

**Fidelity**

1. Failure. "on `ee490fb89e` with a probe's patches, **which are not the code that landed**." The old text had "before the repairs of the rung that landed them". The rung's report: "The eight patches are applied as they are. No hunk had to be moved", and then two holes repaired (`rung-checker-choice-of-declaration/REPORT.md`, sections 1 and 3). The new words say that they did not land, and the reader took it so: "The times are of a build that did not land". So he could not say what the numbers mean for the tree, his main gap.
   Proposed: "on `ee490fb89e` with a probe's patches, before the repairs with which they landed (F-633)". The later "(F-633)" then goes: "An alike call gets the kept answer, so these are ...". The note line of `proposals.apply` needs the same change ("since the landed code differs from it" is right by the repairs alone).

The figures hold (RC 8.5), as do what they leave out (below the table), "several times before" (the seventh compile, RC 8.1) and "more than a hundred times" (117, RC 8.6).

**Comprehension**

2. Wording. The opening's "the static checker" is "the compiled checker" in F-633, in P-212 and in the skill, and a search uses those words. Proposed: "**The compiled checker took under a second for `tests/RationalTest` in a warm JVM, and several seconds in a new one.**"

**Coverage: pass.** C6 changes no decision: P-212 speaks of the checker's own work. The 703 assertions and the 222 questions are the report's, and nothing live cites the entry for them.

**For the coordinator**, as the writer says: P-212's "(F-634 gives what it takes now)" is not what the entry gives.

## What the new text adds

| Entry | Old, characters | New | Opening, old and new |
|---|---|---|---|
| F-536 | 2,302 | 1,479 | 225, 180 |
| F-537 | 1,615 | 1,795 | 175, 174 |
| F-538 | 2,170 | 1,687 | 157, 157 |
| F-646 | 2,557 | 1,669 | 81, 81 |
| NEW1 | none | 1,351 | none, 134 |
| F-589 | 3,614 | 3,563 | 189, 126 |
| F-634 | 825 | 1,161 | 132, 133 |
| all | 13,083 | 12,705 | |

Each sentence that is new, by the test and at its source:

| Entry | Added | Verdict |
|---|---|---|
| F-536 | what the seven have in common, and why the join failed | keep: it says where a refused frame comes from. FP 3.1 |
| F-536 | what a join is | rule: cut, point 2 |
| F-536 | how the old verifier comes in at version 50 | keep: the seven's state is not understood without it. FP 3.2, P-199 |
| F-536 | `StackMapJoinJUTest` | keep. Read |
| F-537 | the tree has no answer for stamped classes; it does not have the last cost | keep. The code, FF section 4, F-521 |
| F-537 | that an old header is known by reading alone | keep: a limit of the evidence. FP 4.3 |
| F-538 | codes for the beginnings of the classes' own names | keep: how far the compact spelling can go, in place of a claim that was false. NA 4.6 |
| F-646 | the comma outside the brackets | keep: F-603 cites the entry for it. The comment at `read` |
| NEW1 | the field's name; "the program then dies as it runs" | keep. The code; RN, sections 1 and 9 |
| F-589 | why a jar's content is checked | keep: whether a script may write to `bytecode_cache/X.jar`. ST, section 5 |
| F-589 | "each takes the other's entries for its own" | keep: C11 and C13 joined, no more than they said |
| F-634 | what the times leave out; what warm means | keep: P-212's target is the checker's own work, and the second compile in one JVM still took 1.6 s. RC 8.5 |
| F-634 | "An alike call gets the kept answer" | keep: "the questions that differ" is misread without it. F-633 |

## Concepts

`concepts.md` is right as far as it goes. Add ✖ and ✚, and move "schema" to the skill's terms (NEW1, point 4). "Stamped" and "the two stress programs" gave the reader no trouble that blocked.

No sentence of a skill was found false at the base, as `concepts.md` says. On `main` now `references/compiler.md`, lines 241 and 242, name `compiler/codegen/ManglingClassWriter.java`, and the class lies in `runtimeSystem/`. That is batch 46's to correct.
