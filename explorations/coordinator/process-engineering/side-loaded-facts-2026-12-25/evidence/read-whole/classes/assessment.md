<!-- The assessment of the chunk "classes" (F-536, F-537, F-538, F-646, F-589, F-634) for the re-sort of FACTS, at `6f6a87fc66`, 2026-12-25: what each entry's sources and the code settle, which checks fail with the passage quoted, where the rules of resort.md depart from plan.md, and what the record landings had left standing in each. -->

# The assessment of the chunk "classes"

Read for it: the six entries with their citing lines and histories; P-194, P-199, P-200, P-211, P-212; F-18, F-36, F-100, F-348, F-354, F-449, F-521, F-603, F-629, F-630, F-632, F-633; R-1242, R-1477, R-1610, R-1630, R-1748, R-1750; the cited sections of each report; the code that the entries name, at `6f6a87fc66`; and two reports of climb batch 46's patches, `perf-probes/facts-fields/REPORT.md` and `perf-probes/together/REPORT.md` (sections 8.8 and 8.9). Nothing was run. The map's section 8, `remains.md` and the checks of 2026-11-24 name none of the six. `C1` and so on are the claim numbers of `plan.md`. Java paths without a prefix lie under `ProjectFortress/src/com/sun/fortress/`.

## In short

| Entry | Scope | Present meaning | Evidence | Comprehension | Ownership | Consistency | Disposition |
|---|---|---|---|---|---|---|---|
| F-536 | fail: the opening is about a scratch patch | fail: a class count that is no longer true | pass | pass | fail: the report's detail | pass | reorganize |
| F-537 | fail: the prototype and the landed registry run together | fail: two costs that the landed registry does not have | fail (C7) | fail: "the cycles of a cold build order" | pass | fail (F-521) | reorganize |
| F-538 | fail: "class names" for all names | fail (C3) | fail (C8) | pass | fail: the report's counts, two claims in the opening | pass | reorganize |
| F-646 | pass | pass | fail (C13, a method's name) | pass | fail: two subjects | fail: F-603 cites it for a claim that it lacks | reorganize, gives claims to a new entry |
| F-589 | fail (C2 against its own limit) | pass | pass | pass | fail: a rule of work, three claims in the opening | pass | reorganize |
| F-634 | fail: what the time leaves out | fail: a probe's time told as today's | pass, C6 off by one | fail: "compiled check", "distinct by a numeral" | pass | fail (P-212's "now") | reword |

All six go to rewrite. None is marked investigate: a read settled each doubt, or the claim can be narrowed to what its source holds. The open points stand at the end.

## Five findings of substance

These are wrong or beyond their source. The rest is form, or detail that the report holds.

1. **F-537, C7: the landed registry lacks more than the fixed rules.** The entry says that it landed "without those fixed rules". It also gives no answer for a class that the class loader stamps from a template and that no writer has begun. `ManglingClassWriter.stampedHeader` runs the loader's `Instantiater` over a recorder whose `visitMethod` answers null. `MethodInstantiater.visitEnd` then calls `mv.visitEnd()` on that null, and `catch (Exception e) { return null; }` takes the `NullPointerException` for "no header". So such a join answers `java/lang/Object`. I read this in the code. `facts-fields/REPORT.md`, "Not taken: should a join find the header of a class that the class loader stamps?", has it from runs: of 1,097 templates none gave a header.
2. **F-537, C6: the cost "918 against 887" is the prototype's alone.** It comes from the precise frames of stamped classes, which the landed registry does not give. With the landed registry the same program stamped 887 (F-521, at `2350a5d511` and `dd28658a3a`).
3. **F-646, C13: the wrong method.** `CodeGen.coveredApiCallTarget` counts no parameters. `apiDeclarationAbove`, which it calls, does. This was so already in the commit that brought the entry's subject, `161dcd700a`. The error stands in the rung's report too (section 7).
4. **F-538, C8: "More is out of reach" is not what the report says.** Its section 4.6 gives a further step: with coded beginnings of the classes' own names, the class files go to 65.8 % and not 72.3 %. What is out of reach is the older estimate that compressed each constant as a whole (section 5.6).
5. **F-536, C5: "a byte oracle after the fix counts 887" is no longer true.** The names probe counted 1,034 stamped classes for `CC64MandelbrotStored` on 24 December (`names/REPORT.md`, sections 3 and 4.5). F-538's C3, "the 894 classes that `CC64MandelbrotStored` stamps", is the same kind of sentence: 894 is what a run of 14 December stamped, with the old verifier.

## F-536: reorganize

**Settled**
- C1, C3, C4: hold, by sections 3.1 to 3.4 of the report.
- What the seven had in common, which the entry does not say: each is a number class whose method joins `this` with the Java payload class that it extends, as `$ZZ32` with `FZZ32`. The class under construction cannot be loaded, so the join answered `Object` (section 3.1). This is the cause that P-199 and P-200 rest on.
- C6: holds. P-200 states both counts itself, so they need no second home.
- C7: holds. F-521 says how a join is answered today and that no class falls back.
- C8: overtaken. Version 69 ran on the tracks that it names (F-521; P-199).

**Fails**
- Scope: "In the frames probe's scratch patch, recording the class under construction in `ManglingClassWriter.getCommonSuperClass` removes the seven verifier fall-backs, and the one library's classes then load at class-file version 51." The opening names a patch that is not in the tree, and holds two claims. The class is recorded at `visit`, as C2 says, not in `getCommonSuperClass`.
- Present meaning: "so a byte oracle after the fix counts 887" (finding 5).
- Ownership: "A 78-line scratch patch", "`testOneLibrary` passes 243 of 243", "83 fail", "Exactly 8 compiled classes change", "455 of 510 compile queries", "on JDK 25.0.5.1", the two patch files: the report's.

**For the writer**
- What stays: which classes fell back to the old verifier; why; that the class's own header at the join ended it; that this was observed in the probe's runs, before the landed registry took the patch's place (F-521); the report's section.
- An opening that a search finds could read "Seven number classes of the one library fell back to the JVM's old verifier because a stack-map frame did not name the class under construction."
- `plan.md` keeps "which classes fell back" and sends "the class lists" to the report. I read that as: the seven names stay, once and short (`ZZ`, `ZZ32`, `ZZ64`, `NN32`, `NN64`, `RR32`, `RR64`), since P-199 says only "seven of the one library's number classes" and points here; `FlatString`'s and the rest go.
- `StackMapJoinJUTest.testJoinWithClassUnderConstruction` holds the landed behaviour. The entry names no test today.
- Batch 46 moves `ManglingClassWriter` to `runtimeSystem/`. The entry gives no path, and should give none.

## F-537: reorganize

**Settled**
- C1, C3, C4: hold, by sections 4.1 and 4.2. The run queries are those of the one-library suite's run steps; the two CC64 programs' were all answered too.
- C5, second half, "the landed registry passes it at 69": holds, and is F-521's.
- C6: the four costs hold for the prototype, by section 4.3. For the landed registry two of them do not: the stamped classes (finding 2), and what goes stale, since `ManglingClassWriter.startJar` forgets the code generator's classes as each jar starts (F-521, "the code generator's since the jar that it writes started"). The second pass and the forward references are the landed registry's too (R-1610, the frames that depend on the jars that are there).
- C7: false as it stands (finding 1).

**Fails**
- Scope: "A frames registry that loads nothing answers every run query" is the prototype with its headers for stamped names and its fixed rules. The landed registry has neither. The opening also carries the measure and its condition: "all but 27 of 474 once each jar's frames are computed again as it closes".
- Present meaning: the paragraph "Costs: ..." reads as what the tree pays.
- Evidence: "without those fixed rules" (finding 1).
- Comprehension: "the cycles of a cold build order". The report means two library components that use each other: the one compiled first joins classes of the other, whose jar is not there yet.
- Consistency: F-521 says that a header comes, "for a stamped name, [from] its template's header put through the loader's `Instantiater`". By the code it never does. F-521 lies outside the chunk. Climb batch 46 brings its correction (`facts-fields/REPORT.md`, section 8), and asks the same of F-537.

**For the writer**
- P-200 takes from this entry: every run question answered; all but 27 of 474 at compile; the four costs, with 918 against 887. These stay, said of the prototype.
- F-521 cites the entry for "the probe's fixed rules" for arrow, tuple and union classes, so the entry must still name them.
- The split of the 27, the order of the sources (C2) and the suite's counts are the report's. Of C2 stays what the answers rest on: the prototype worked out the header of a stamped class from its template, and of a tuple, an arrow or a union by fixed rules.
- C4 changes a decision only for somebody who edits the join, who meets it as a comment at `getCommonSuperClass`. Test it.
- Say in one sentence what the landed registry does not answer, with its kind of evidence (read in the code, and the runs of `facts-fields`). File no row: the draft in that report comes with climb batch 46, where the exception to P-200 is also being taken up.
- Batch 46 makes no sentence false that speaks of the prototype. A sentence that says from where the landed registry reads would go false. Leave that to F-521.

## F-538: reorganize

**Settled**
- C3: the counts hold (`names/sizes.txt`; section 4.4). They count classes', members' and descriptors' names. Classes' names alone are 1.40 of 6.19 MB, under a quarter.
- C4: holds. At `04d3f8648b` 42 entries of the library's jars are over 255 bytes. `compiler.md:42` tells a worker what to do; its source is a worker's report and not this entry. The fact is one of the tree, so it stays, without the 699.
- C5: that no time is lost in the steady state is inferred from the mechanism, and the entry says so by "by mechanism". That a program takes as long with shorter names was observed, five runs each (section 4.5). The JVM's cap of 64K bytes changes no decision that I can name.
- C7: holds, for each of the four figures and for the back-references.
- C8: beyond its support (finding 4).
- C2 overlaps F-646, which owns the two spellings and the escapes. What stays here is what makes the names long: each type is written out in full, and again at each place.

**Fails**
- Scope: "The compiled path's class names are an uncompressed encoding of the generic signature, and the names are 70 %". The second half counts all names, and a reader takes it for class names. It is a second claim too.
- Present meaning: "the 894 classes that `CC64MandelbrotStored` stamps" (finding 5).
- Evidence: "More is out of reach while a descriptor holds each class's full name, as the JVM reads it."
- Ownership: "4,338,781 of 6,186,633 class bytes, 70.1 %", "the longest 699 bytes", "a run of `unzip -o` and `unzip -Z1` on `fortress.FortressLibrary.jar` of `b8fccfd90d`", "`perf-probes/names/tools/Sizes.java`": the report's. For stamped classes one phrase is enough, that both the share and the saving are larger there.

**For the writer**
- P-194 takes: 70 % of the one library's class-file bytes; about 61 % of the names' bytes with the table; less than one point more of the class files by back-references; and the ground that shorter names save bytes and not time. The commit of the count stays, `04d3f8648b`.
- C6 becomes "It builds P-194" only if the entry says that the tree still spells each name in full. No row holds that gap (`ledger-find:compact name` finds none), and PLAN's NC does. "The compact spelling is P-194's" says it without a state word.

## F-646: reorganize, with a new entry

**Settled**
- C1: holds, with the exceptions of C13. The other places that look at a bracket are `Naming`'s walkers that escape a name, which C6 covers, and the unused `Inlining`.
- C2 to C6: hold in the code. C2 but for `read`, `ofClass` and the writing by `spell` is what the methods' names and comments say already.
- C8, C11: hold (`CompiledName.appendTo`, `InstantiationMap.getMethodName` and `getStaticOwner`).
- C10: holds for what it names, but does not name a field. The loader replaces a static parameter in a field's name too, alike where the field is declared and where it is used (`Instantiater.visitField`, `MethodInstantiater.visitFieldInsn`, read in the code). So "and in a method's name for an `opr` parameter alone" must not read as the whole list. `FieldNamedAsStaticParameter` is about a getter's name, not a field's.
- C13: `apiDeclarationAbove` in place of `coveredApiCallTarget` (finding 3). `Flatten.parameterCount` gives the number alone; `forwardToMember` and `forwardToPrincipal` also look at each parameter's descriptor, which `Naming.descriptorTypes` gives without escaping.
- The two places of `ManglingMethodVisitor` that test for a union's name decide on a cast and an `instanceof`. I find no decision that the claim changes; the names report's section 8 lists every place.

**Fails**
- Evidence: "three methods of `CodeGen` still count a descriptor's parameters by themselves, by mangling it (`coveredApiCallTarget`, ...)".
- Consistency: F-603 says "the class loader reads the name in either form, since a comma outside the brackets belongs to it: F-646". This entry has no word on it. It is true (`CompiledName.read`, its comment; `names/REPORT.md`, section 3, "One behaviour changes, on purpose"), and it says how a name of an overloaded set may look. Add it.
- Ownership: C7 to C11 are another subject, which names the class loader changes as it makes an instance.

**Where the rules depart from the plan**
- `plan.md` rewrites the entry in place, with the subject "the one reader and writer of compiled names", and does not name C7 to C11 as kept or cut. A reader who looks for how the loader puts a static argument into a name, or for `InstantiationMap`, is not led there by an opening on the reader and writer, and that opening could cover them only by a second claim. F-18 owns that the loader makes a class from its template, not what it does with a name, and lies outside the chunk. So by `resort.md`, "Where a claim goes", C8 to C11 get a new entry, by `splits/F-646/`, in the same section.
- The decision that keeps them: a worker who adds a place in the loader that puts static arguments into a name must ask the map of the `opr` parameters for a method's name and `getStaticOwner` for the class of a static member, and leave a schema alone. Programs died where this was otherwise (R-1630; the rung report's D-3, in its section 1, and its section 9).
- With them go the tests `FieldNamedAsStaticParameter`, `ComponentNamedAsStaticParameter` and `OprInstancesApart`, and the rung report, whose section 9 holds the static member. `CompiledNameJUTest` and `GenericOperatorSlash` stay with F-646, beside R-1750.
- C7 is F-18's: a pointer in the new entry, or nothing.
- No citing line means a claim that moves: F-603, PLAN's three lines and P-194 cite the reader and writer. So `repoint.md` is empty.

## F-589: reorganize

**Settled**, against `GraphRepository` (`load`, `fingerprint`, `finishedFingerprint`, `treeFingerprint`, `codeFingerprint`, `keep`), `ComponentCode`, `Fingerprint`, `StoreSweep`, `ProjectProperties` and `ForeignJava.subsetHash`:
- C3, C4, C5, C6, C7, C8, C12: hold.
- C6 lacks its reason: a tool that writes to `bytecode_cache/X.jar` writes through the link into the entry (`NOTES.md`, section 5). A worker's script does this easily, so a few words are worth it.
- C7 is what three lines of the skill's `sources.md` cite the entry for (209, 220, 1855). It stays. The clause on R-1242 shrinks to a pointer.
- C10, C11: hold on this base.
- C12: `compiler.md:63` cites the entry for it. It stays, as what makes the names complete.

**Fails**
- Scope: "a compile gives what a compile from nothing gives, whatever ran before it" against its own limit, R-1610: a class file's frames depend on which jars lay in the folder. The two files run alike, but they differ. The exception belongs beside the claim, and is a phrase.
- Ownership: "To force a compile, change the text or remove `analyzed_cache/X-*`" and "a `touch` to force a compile" are a rule of work, which `build-and-caches.md:57` states. Cut them. No `sources.md` line cites the entry for it. That a `touch` compiles nothing is the fact, and stays. The switch `-debug repository 1` with its two messages is a fact that no skill holds, and stays.
- Opening: "The repository keeps what it made in a store: an entry never changes, its name holds the hash of all that it was made from, and a compile only looks whether the entry of that name is there." Three claims. P-211 and the citing entries look for the second.
- A row restated: "dies as it runs, `NoSuchMethodError` (R-1748, observed)". The verdict and the number are enough.

**For the writer**
- C8, "A unit's four newest entries": the number is a constant, `StoreSweep.KEPT`, and a change of it is already on a list (`CLIMB-BATCH-46.md`, "Must not touch"). Name the constant and leave the number out.
- C13's second half says for work what the limit in C11 says as a fact, and `compiler.md:299` cites the entry for it. Join the two in one sentence.
- C3 and C4 are what a name holds. The plan keeps them, and the citing entries (F-100, F-101, F-630, F-633) rest on them. They can be said shorter.

**What climb batch 46 makes false** (`facts-fields/REPORT.md`, sections 3 and 8), for `proposals.md`: C10 whole, since a run then compares its parts and refuses those that do not fit; in C11 "the class headers of other components that the code generator reads for a stack-map frame are in no fingerprint (R-1610)"; and the exception that C2 gets now. The clause on `fortress link` in C11 is untouched. When a build empties the caches is F-100's claim, not this entry's.

## F-634: reword

**Settled**
- C1, C3, C4, C5: hold, by section 8.5. `RationalTest.fss` has 703 lines with an assertion.
- The times are the checker's CPU seconds alone. Reading the library's apis, in the phases before it, is not in them: in a new JVM those phases take 2.4 s more for this program (section 8.5, below the table). P-212 measures "the checker's own work", so the entry has to say this.
- C6: "among 1,540 others". The list has 1,540 programs, this one among them. It is the whole compile, code generator and all, and P-212 asks nothing of it. I find no decision that it changes.
- C7: holds, and is the condition that matters most.

**Fails**
- Scope: "takes 0.9 s of CPU in a warm JVM and 3 to 4 s in a new one" does not say of what.
- Present meaning and consistency: P-212 says "F-634 gives what it takes now", and the opening says "takes". The time is that of a probe's tree, `ee490fb89e` with seven patches. The code that landed differs from them, and climb batch 45 changed the checker again. No later measurement of the checker's part exists. The one on the landed rung is of the whole command, 7 s of wall time beside other work (`rung-checker-choice-of-declaration/SKEPTIC.md`, "Time").
- Comprehension: "The compiled check" is the static check of the compiled path. "Against the one library." has no subject. "most of them distinct by a numeral" means that most differ from another only in a numeral.
- Opening: two figures and a count.

**For the writer**
- P-212 takes the time and what it is made of: under a second warm, 3 to 4 s in a new JVM, of which the warm-up is the most; and that the most of the program's own time goes to the questions which declaration a call runs. The assertions' number, the 222, the host and its clock are the report's. The commit with "the probe's patches, not the landed code" stays.
- P-212 does not change here. Its word "now" is for the coordinator.

## What the record landings had left standing

The run is also a test of the landing, so here is each kind of failure with when the entry last passed one.

| Kind | Where | Could the landing have seen it? |
|---|---|---|
| wrong against the code or the report | F-646 C13 and the missing comma; F-538 C8; F-538 C3 and F-536 C5 | Yes. The landing of climb batch 45 wrote F-646 (C118) and F-538 (C70), and changed the number beside F-536's sentence (C153). |
| wrong against the code, unknown then | F-537 C6 and C7 | Hardly. F-521 said the opposite, and the report that found it came to `main` at 10:27 UTC on 12-25, half an hour before the last landing was written into FACTS (11:04). |
| two subjects, more than one claim in an opening | F-646, F-538, F-589, F-536, F-634 | Yes. The landing's check of C76 calls F-589 and that of C36 calls F-634 "one subject, its opening covers what the range wrote". |
| detail that the report holds: counts to the unit, the host, the JDK, scripts | all but F-646 and F-589 | In part. The question that removes it, the fifth of "What an entry is", reached the skill at 02:24 UTC on 12-25 (`91fccf8516`), before the landing of climb batch 45; the word "evergreen" at 21:24 (`d046d134bb`), after it. |

Two reasons show in the landing's own files. It asks its questions of an entry that it writes whole and of a sentence that it adds, and leaves an entry's other sentences alone where only a citation changes. And its checks compare a new sentence with the report, so an error that the report has too, as in F-646, passes.

## Open points

1. **F-521, outside the chunk:** its sentence on a stamped name's header is false on this base (finding 1). Climb batch 46's record is to correct it. If that rung drops out, it needs its own correction.
2. **P-212 and F-634:** what does the checker take for `RationalTest` on the landed code? `perf-probes/rational-compile/tools/warm.sh` on today's `main` would settle it. The rewrite does not wait for it.
3. **P-200:** it says that the registry "answers every question". The exception for stamped classes, `java/lang/Object`, is with the curator by climb batch 46's plan, and no entry of this chunk decides it.
