<!-- Chosen by the curator on 2026-12-23 over the revival's own repair, and landed with climb batch 44 as its rung C (`explorations/coordinator/CLIMB-BATCH-44.md`). The disk caches designed from the original team's own design, a store of components that never change (the specification's "fortress"): each choice with its place in the team's code or text, the gaps and what is put there, the ways to finish it, and its first part as patches with tests. Working notes, written 2026-12-23 by an Opus worker, for P-210. "The repair" is the revival's own (`perf-probes/disk-cache-record/`), which is dropped. Java paths without a prefix are under `ProjectFortress/src/com/sun/fortress/`. -->

# A store of components, finished from the team's design: working notes

"Entry": what the store keeps for one unit, its tree and, for a component, its code (a jar). "Fingerprint": the file beside an entry that lists what the entry was made from. "Frozen": `Specification-1.0-frozen/`, the team's last text; chapter 2 of `Specification/` was cut where the tree does not do what it says (P-179), and the cut sentences hold half of the store's rules. The two earlier reports cite the revised chapter 2, not the frozen one.

## 1. The team's design

| the question | the team's answer | where |
|---|---|---|
| what is an entry | a component or an api. "Components and APIs are immutable objects." "they are stateless; once constructed, they are never modified" | `Specification/basic/components/overview.tex:67`; frozen `preliminaries/overview.tex:404-405` |
| what does it hold | its imports, exports, constituents, links, the commands that made it, its code | the block "John Experiment", `compiler/phases/CodeGenerationPhase.java:124-176`; `bin/comp/flink` |
| | taken out to a file, "all the APIs it refers to (and, transitively, all APIs they refer to) and all constituent components" | `basic.tex:455-459` |
| | its source, if wanted, "without the possibility that source code would not be synchronized with compiled code, as can happen in conventional programming models where compiled code is stored in nonencapsulated object files" | `advanced-lib/components.tex:49-56` |
| how is it named | a name, a vendor, "the name of the fortress it is compiled on", and a time stamp; "Every timestamp issued by a fortress must be unique" | `apis.tex:216-226` |
| what does a name mean | "A fortress maps names to components". A new component of the same name "shadows the old one" | `overview.tex:68`; frozen `overview.tex:169-170` |
| when is a new one made | at each `compile`, which "produces a new component object". No date is asked. The script does the same: `touch $1 ; fortress compile $1` | `basic.tex:33-36`; `bin/comp/fcompile` |
| | `run FILE`: "If the source file is newer, the program is recompiled before execution" | frozen `overview.tex:132-134` |
| what does a check read | "only information in that API or component plus information imported from APIs" | `Papers/Dispatch/body.tick:2093-2096`; `GraphRepository.java:673` |
| when do parts meet | at the link, "a linking step that binds multiple components into a single program"; "verifying that every API used by the program has an implementing component" | `body.tick:2097`, `:721-724` |
| what does a changed part do to a linked program | nothing. "Conceptually, Gary contains its own copies ... not corrupted by actions on other components." `upgrade` makes a new one | frozen `overview.tex:380-390`, `:392-409`; `basic.tex:401-410` |
| are the copies shared | "implementations are expected to share common constituents when possible". "Because components are immutable, these two interpretations are semantically indistinguishable" | `overview.tex:52-53`; `basic.tex:409-410` |
| who uses one store | "a single fortress holds all the components of a user, or group of users sharing programs and libraries" | frozen `overview.tex:92-93` |
| an api that changes | "API compilation does not shadow existing elements". A second api of a name is an error; first remove every component that refers to it, then `removeApi` | frozen `overview.tex:285-292`, Eric Allen's note at `:27` |
| | `installAPI` over an api that is there: "the definitions must match exactly, or an exception is thrown" | `basic.tex:553-556` |
| what is it built on | "a persistent object database stored in a file system, with fortress operations being implemented as scripts that manipulate this database" | `overview.tex:76-78` |
| where does the code ask | one interface, "May be based on a file system, database, transient memory, etc." | `repository/FortressRepository.java` |

In the code there is a second design, the caches (Chase, on Rafkind's graph): a memory in front of the disk (`DerivedFiles`), a way to read and write that says nothing of files (`IO`), a unit known by its name and one thing more (`PathTaggedApiName`), and, where a date says nothing, "a hashcode of the last-seen build, and if it does not match, then assume stale" (`GraphRepository.java`, `OutOfDateVisitor`).

**Where the team changed its mind**

- 1.0 (2008) cut the store down to "a hidden persistent cache"; the draft of 2009 has both texts side by side.
- Two components of one name: forbidden (`apis.tex:210`, and `fcompile` refuses), or the new one shadows (frozen `overview.tex:169`). Chapter 2 is the later and the more used rule. Taken: shadows.
- The linker of 2012 writes the choice of a part into the jar in place and keeps a history of what it replaced (`linker/Linker.java:213-269`); two weeks before, `flink` made a new component. Taken: a new one.

## 2. The gaps, and what is put there

1. **The unique time stamp becomes the hash of the fingerprint.** The team names an entry by when and where it was made. The hash of all that it was made from says the same thing and one more: two compiles of the same text against the same apis give the same component, so nothing is compiled twice and nothing has to be judged. This is what lets "implementations share common constituents". The "name of the fortress it is compiled on" is in the hash as the compiler's stamp, the library and the switches.
2. **When is a `compile` needless?** Never, by the text; the caches were made to spare it. Put there: if the store holds an entry of that name, that is the component. There is no question "is it still good?" any more: an entry is there or it is not.
3. **What is put into the store?** The text knows only finished components, and only a finished one is found by `compile`, `link`, `run` and `walk`. A command that stops at an earlier phase (`typecheck`, `disambiguate`, `grammar`, `desugar`) uses a finished tree where there is one. Else it puts its own there, whose fingerprint says `until PHASE`: another thing under another name, for the next such command.
4. **An edited api.** The team's rule, error until every user is removed, cannot be lived with while a library is written. Put there: the new api is another entry, beside the old. Whoever is compiled now is compiled against the new one; whoever was linked before keeps the old one with its code. The team's own condition, that the definitions of one api "match exactly" in one program, then belongs to the link. A `link` makes that so by itself, since it takes every part from the sources as they are.
5. **A killed run.** The text is silent, and the scripts leave half a folder, whose name `fcompile` then refuses for ever. Put there: an entry is written under another name and renamed.
6. **Java classes** are outside the text. Chase's hash of a class's public methods goes into the fingerprint, with the methods' names, which it left out.
7. **Facts of another component's inside** (the numerals; later native operations and value layouts). By the team's text no compile sees them, and the only place for them is behind the link: hiding an api permits "significant cross-component optimization" (`advanced.tex:26`). Today's code generator takes them at the compile. See section 3, way C.
8. **What goes away.** "uninstall ... removes the top-level binding"; the text does not say when an entry that nothing names is deleted. Put there: a new entry of a unit drops that unit's older ones, but for the last few and for the parts of a linked program.
9. **How a running program finds its parts.** The text: a reference goes to the enclosing component. Put there: a list of the parts' entries, which becomes the class path.

## 3. The ways to finish it, small to large

**A. The store under today's commands.** `compile`, `link`, `run` and `walk` stay as they are typed. Entries never change and are named by content; the folder `bytecode_cache` becomes the map from names to code; a program that was linked keeps its parts.
- *The user sees:* `compile` makes what `run` runs, whatever happened before. A text changed back costs nothing. A linked program goes on running when a library changes under it, until it is linked again. `touch` compiles nothing.
- *Of the team's code:* the graph and the interface `FortressRepository` stay. Chase's `DerivedFiles`, `IO` and `IOAst` stay and serve trees, facts and questions, where they served walk's last tree alone. `PathTaggedApiName` becomes `TaggedApiName`: the tag is the fingerprint's hash, not the path. His Java hash is finished. The linker makes a new component instead of changing one. What goes: the judging by dates (`OutOfDateVisitor`, the methods that give an entry's date), the files `depends/`, whose idea is the fingerprint, and the linker's use of its history. The block "John Experiment", `bin/comp/`, `HygienicRenamer`, `JavaDBRepository`, `GraphVisitor` and `addComponentComprisesDependencies` stay untouched.
- *Size:* built here, 51 files, +2600 -1214 lines, 737 of the added lines in test classes; section 5.

**B. The store with its own commands**, after A: `link Gary from Ralph with Blargh`, `upgrade`, `remove`, `extract`, `constrain`, `hide`. Tristan's scripts are finished on A's entries: a compound component is a list of parts, as A's linked program already is, with a name of its own.
- *Needs:* the types of an api renamed with its functions (R-1685); Allen's rule for names, `Gary?Ralph?helper`, so that two versions of one component fit into one program; the conditions of `upgrade` (`basic.tex:344-398`).
- *Size:* 1 + 1.5 + 1, as `repository-harvest-2026-12-23/REPORT.md`, part 4, counts A, B and E. Nothing here changes that count but one thing: the copies need no merge, since the parts are already separate entries.

**C. Code made at the link**, after A, before or without B: `compile` checks and publishes; `link` makes the code, with the parts' insides in sight, and names it by its parts.
- *It is the team's text taken whole* (gap 7), and the one way in which a fact of another component can never be older than the component: they are chosen together.
- *Needs:* the check and the code generation as two commands inside one (the facts series already splits the phases there); `run` of a program that was only compiled links it first; the library linked once, as one entry.
- *Size:* 1.5 to 2, my judgement. Its cost at work: code is made again for each program after any edit of the library's bodies, not only after one that changes a fact; the check is not.

**Picked: A.** It works by itself, it ends the faults, B and C both start from its entries, and neither has to undo any of it.

## 4. The two later needs

**One library for many work folders.** Two things kept an entry in its folder: its name held the source's path, and its tree held the path in each position. The name is by content now. The tree writes a file of its own checkout by its place in it (`$TREE/Library/...`), in one line of `nodes_util/Span.java` and one of `Unprinter.java`. Run: a second worktree with a build of its own from the same sources has the same stamp, and over the first one's folder it compiled, linked and walked a program with nothing of the library made again (section 6). Entries that differ lie side by side, so work folders with different libraries do not disturb each other. *Not built:* a map of names for each work folder over one common store; today both share the map, so two folders that compile programs of one name shadow each other, as the text says. And a common store needs to know every map before it drops an entry.

**Facts of one component in the code of another (the unboxing).** In A they are asked and answered by the facts series that exists already (`perf-probes/component-summary/`), and each answer goes into the name of the code: another answer, another entry. A linked program runs with the very parts that its code was made against, so a layout and its library cannot part. A program that was only compiled runs with what the names mean now, as today; there a changed layout must be refused or linked anew before the run. That check is not built. C ends it.

## 5. What is built

Way A whole, as eight patches on `main` at `03a59137ca`, in `patches/`; applied there in order, they give the tree of the worktree below, file for file. The original tree is the same from `4c883db658` on. The first six were each built alone on an earlier `main` (`ant compileAll`), 0007 and 0008 together. `/home/user/fortress-store2` is a worktree with the series committed on a detached head, built, its caches filled in the library order and by one walk.

    git apply --index patches/000N-*.patch     # in this order; or git am --keep-cr
    ant clean ; ant compileAll                 # clean once: 0001 renames a class (R-1680)

| patch | what | from |
|---|---|---|
| `0001-the-store` | the entries under the names of their fingerprints; `bytecode_cache` as the map from names to code; the sweep; the root apis' edges; the fixed order of the compiles; the Java hash with the names; tests | new; the last three, `WholeFile` and the changes of `graph/`, `ComponentWrapper` and `NumeralCoercionFold` from the repair's `patches/0001` |
| `0002-the-folder-by-one-rule` | one script works out the caches folder | the repair's `patches/0002` as it is |
| `0003-a-linked-program-keeps-its-parts` | the linker makes a new entry; `NAME.parts`; `bin/run` | new |
| `0004-no-place-on-the-disk` | trees name a file of their checkout by its place in it; `seed-worktree.sh` loses its translation (82 lines out, 8 in), `harness-one.sh` its key | new; `harness-one.sh` from the repair's `patches/0003` |
| `0005-a-component-publishes-its-facts` | the facts, asked of the repository; the questions beside the tree; the answers in the name of the code | the repair's `s2/0001`; its repository half new |
| `0006-opened-names-numbered-in-a-component` | the numbers of opened types; the two stages' copies and anchors | the repair's `s2/0002` |
| `0007-a-jar-that-was-written-over` | the last line of a jar's fingerprint is the hash of the jar; a jar with another content is made again (+47 -19, 25 of the added lines the test) | the repair's idea; it keeps the jar's size and date, too |
| `0008-unfinished-work-under-its-own-name` | the tree of a command that stops early is kept, with `until PHASE` in its fingerprint (+37 -4, 20 of the added lines the test) | the repair's idea (`PhaseOrder.treePhases`) |

**The parts**

- `repository/Fingerprint.java`: the lines, and the name, 20 digits of their SHA-1. The file `X.fingerprint` lies beside each tree and jar for a reader. The code reads one line of it, a jar's `content`.
- `repository/GraphRepository.java`: the graph is built first, from what the sources import (the import reader of the parser, kept in memory by content), and only then is each node looked for. `fingerprint`, `load` and `keep` are the store's whole logic. At the end of an analysis the sources are read again: if one changed meanwhile, nothing is kept, and a compile says "The sources of X changed while it was compiled. Compile it again."
- `repository/CacheBasedRepository.java`: a folder of trees, with the facts and the questions beside them, each through `DerivedFiles` and an `IO`.
- `repository/ComponentCode.java`: the jars, the links `bytecode_cache/X.jar -> ../analyzed_cache/X-<hash>.jar`, and the folder `X.parts` with such links for a linked program. `bin/run_classpath X` takes that folder where it is there. The links are relative, so a copied caches folder works. A tool that writes to `bytecode_cache/X.jar` writes through the link into the entry. So a jar is good only while its content has the hash that its fingerprint ends with, asked at each compile of X and, for every part, at each link. The hash is taken each time and no size or date is asked: 0.3 ms for the prelude's largest jar, 251 kB. (A jar with no link to it, copied into `bytecode_cache`, would need no hash there, but the copy could be written over as well.)
- `repository/StoreSweep.java`: a unit's new entry drops its older ones but for four, for what a name means and for the parts of a linked program; and what a killed writer left.

**A fingerprint**, of a jar whose code took one fact (hashes shortened):

    unit Seven.fss
    for compile
    compiler 130409cc... java 25.0.5.1+2-1-24.04.1-Ubuntu
    settings  macro check scala getset assignment coercion chainexpr compiledexpr
    library CompilerLibrary CompilerBuiltin CompilerAlgebra AnyType
    source AnyType.fsi 78eb4837...
    source CompilerAlgebra.fsi d9aa6685...      (and each other api that it refers to, at any depth)
    source Seven.fss 9a5be37a...
    fact CompilerBuiltin fn coerce✎RR64 c1ec2890...
    content 5d0f61b2...                        (the jar itself; not in the name)

A tree's has the line `place` in the place of the facts and no `content`; an unfinished tree's ends with a line such as `until TYPECHECK`. The settings stand there because a switch of the compiler (`-Dfortress.compile...`) changes a tree.

**What a user notices**

1. `compile P` makes what `run P` runs, whatever was typechecked, copied, killed or compiled before.
2. `touch` compiles nothing. A text that comes back is there at once.
3. `fortress link P` fixes P's parts: a library compiled later does not change P until P is linked, or compiled, again. After `compile P`, `run P` takes what the names mean now, as today.
4. A compile that is refused leaves the name as it was, so `run P` runs the last program that compiled. Today that holds for a refused check, and a refusal by the code generator leaves an empty jar.
5. A second `typecheck` of an unchanged file checks nothing again, and so `disambiguate`, `grammar` and `desugar`. What they leave is never taken for a finished entry, and they use a finished one where there is one. A refused check leaves nothing for the file, and is refused again.
6. A jar in `bytecode_cache` that something wrote over is made again by the next compile or link of its component. `run` alone does not look, and a compile of a program does not look at the library's jars; `link` does.
7. An old caches folder: nothing in it is found; each unit is made again beside it.

## 6. The tests

**`repository/ComponentStoreJUTest`**, 20 methods, a class for `testFast`'s misc track. Eleven are the cases of `CacheRecordsJUTest`; its twelfth asked for the form of the repair's file and is replaced. On `main` the first 18 fail (the last two rows were not run there); on the series all 20 pass, `Tests run: 20, Failures: 0`, run on the eight patches.

| test | the row | what `main` says |
|---|---|---|
| `testAnEditThatWasTypecheckedFirstIsCompiled` | R-757 | the jar holds "before the edit" |
| `testTheLastCompiledOfTwoProgramsOfOneNameIsThere` | R-1612 | the jar holds "the program of folder b" |
| `testASourceReplacedByAnOlderFileIsCompiled` | R-1613 | the jar holds "the newer text" |
| `testAnEntryOfAnEarlierPhaseIsNotTakenAsFinished` | R-1614 | exit -1 for a valid component |
| `testAnApiThatARootApiImportsIsReadByIt` | R-1615 | "the compile exits 0 with a name gone that a root api imports" |
| `testAnEntryCutInHalfIsMadeAgain`, `testAnEntryOfWalkCutInHalfIsMadeAgain` | R-1616 | exit -1; `EOFException` |
| `testARenamedHelperIsRefusedAtTheCompile` | R-1617 | exit 0 |
| `testTheScriptsAndTheCompilerNameOneFolder` | R-1618 | `run_classpath` names `default_repository/caches` |
| `testTheLastCompilesLibraryGivesTheJar` | R-1619 | the jar calls `fortress/FortressLibrary` |
| `testAnUnchangedProgramIsNotCompiledAgain` | none | compiled again for a new date |
| `testALinkedProgramKeepsItsParts` | none | `NoSuchMethodError` at the run |
| `testAProgramLinkedToAnotherImplementationIsLinkedAgain` | R-1684 | `NoClassDefFoundError` at the run |
| `testAnEntryIsNamedByWhatItWasMadeFromAndNeverChanges`, `testATextThatComesBackIsNotCompiledAgain`, `testTheLibrarysEntriesHoldNoPlaceOnTheDisk` | none | the store's own properties, which `main` has not |
| `testOldEntriesGoAndTheNamedOneStays`, `testARefusedCompileLeavesTheNameAsItWas` | none | red for another reason than their own: an edit made right after a compile is not seen, since the entry's date is the later one |
| `testAJarThatSomethingWroteOverIsMadeAgain` | none | not run. Before 0007 the series ran the old text; the test also flips one byte and puts the date back |
| `testATypecheckIsKeptAndNeverTakenForACompile` | none | not run. Before 0008 the series kept no tree of a `typecheck` |

**`compiler/codegen/ComponentFactsJUTest`**, 3 methods, from the repair. On `main` the one that compiles there, `testANumeralIsTheConstantOfTheSourcesAsTheyStand`, says "expected:<[0.7]> but was:<[7.0]>" (R-1611); its first assertion, R-1576, is red there only over an empty folder. On the series all pass. `NumeralCoercionFoldJUTest`, 10, pass.

**The comparison's cases `twice` and `tamper`** (`cache-designs-compared-2026-12-23/evidence/more.sh`), on the eight patches. `twice`: the first `typecheck` writes a component tree, the second "no tree, no jar", the compile a tree and the code. `tamper`: the compile writes the code again and `run` prints `two`; it printed `one` before.

**The small cases by commands**, `evidence/cases.sh TREE`: the eleven faults, a text that comes back, a new date, the second link and the changed library. Its outputs: `cases-team.txt` (main), `cases-store.txt` (the series), `cases-our-repair.txt` (left there for the comparison). In the case of R-1616 a compile is killed five times while it writes a tree: on `main` each next compile fails, on the series none.

**One store for two worktrees**, `evidence/one-store.sh`, output `one-store.txt`: two builds made apart from the same sources have one stamp. Over the first's folder the second linked and walked a program and made only the program. Both linking at one moment from an empty folder: both end, both programs run, nothing half is left.

**The same code** (`same-code.txt`; the scripts of `perf-probes/disk-cache-record/tools/`, run on the final code):

- the prelude's five jars: byte for byte `main`'s;
- 704 single programs of `compiler_tests/`: the same 410 compile, the outputs are equal, and of 5,158 classes two differ, `OpenTypeChecker` and `OpenTypeWhereConstraintChecker`, by the numbers of opened names (R-1667);
- the one library's fourteen: `OK (14 tests)`, 12 jars the same; one class of `List` differs by those numbers, and 63 of `FortressBuiltin` by the 90 numerals that are constants now (83 at `ZZ32`, 5 at `ZZ64`, 2 at `RR64`; `class-diff.py`).

The scripts of these three parts, and what follows, ran on the first six patches.

**Also run on the series:** 177 tests of `compiler_tests/` named for numerals, coercions, opened types and apis (`fortress junit`), `OK (177 tests)`; `MethodSizeJUTest`, `DispatchOrderJUTest`, `OpenedSizeTableJUTest`, `ForkByWorkJUTest`, `ClosureTableOrderJUTest`, `SyntaxAbstractionJUTest`, `SyntaxAbstractionJUTestAll` pass; `seed-worktree.sh` in 5 s, and a program linked and walked there made only its own units; `harness-one.sh` twice; `shadow-patch.py` and `add-patch.py` of the distance stage to their ends.

**The work of a command.** In a warm JVM a second `compile` of a program with a numeral takes 17 to 22 ms, 2 to 3 on `main`, since each source is read and hashed; a second `walk`, 394 and 401 ms, 383 and 435 on `main`. To read all 116 library sources, 1.4 MB, takes 6 ms, and to hash them by SHA-1 47 ms the first time in a JVM and 2 to 3 ms after it, so no shortcut by size and date is built. (Medians of 15 runs of 30 in one JVM, two rounds, other work beside; 4 CPUs, Intel Xeon 2.10 GHz, family 6, model 207, 2100 MHz; booted 2026-12-23 14:38:23; JDK 25.0.5.1; `FORTRESS_THREADS=1`.)

**Not run:** any whole suite, walk's among them; the four-thread atomic runs; microGPT; the count and distance stages themselves.

## 7. What is not built, and what it needs

- **A check that parts fit, at `run` of a program that was only compiled.** `run P` takes what the names mean now. A part compiled since against another api, or with another fact, is met only by its failure, as today. It needs: `run` reads the fingerprints of P and of the parts, and refuses, or links anew, where they name two contents of one api, or another answer to a question. About half a rung. It is due before a layout is taken from another component. Way C makes it needless.
- **The other components' jars that the code generator reads for a stack-map frame (R-1610)** are not in a fingerprint. One name can so stand for two class files that run alike. It needs the key `type` of the facts (`component-summary/REPORT.md`, section 3), half a rung.
- **The wrappers of `nativewrapper_cache`** are no entries. Each follows from its Java class alone, and one folder holds one of each.
- **`fortress run` over a folder of an older build** still runs what is there, so `build.xml` goes on emptying the two default folders. A run that reads the fingerprints would end that too.
- **A map of names for each work folder over one store**, and a sweep that knows all maps (section 4).
- **`run` judges nothing:** it runs what the names mean, also where a source was edited or a jar written over since. `judge_run.py` in the comparison's folder holds a way.
- **Six variants of one name in a shared folder** make each other again, since four old entries of a unit are kept. Each set of the compiler's settings counts as a variant, so `disambiguate`, `desugar` and `grammar`, one after another, also push the library's finished api trees out, and the next compile makes the five again.
- **Ways B and C.**

## 8. Decisions, each mine, each can be undone

- *The hash in place of the time stamp* (section 2, 1). The other way, a new entry at each compile, needs a judge for everything that the user did not name.
- *A changed api lies beside the old one*, against the letter of the frozen chapter 2 (section 2, 4).
- *`compile` then `run` takes the parts as the names mean them; `link` then `run` the parts of the link.* The first is chapter 2's "References to API Zeepf in Blargh are resolved to their implementation in component Ralph", the second its passage on Gary. A `compile` that also links would keep the old library under each compiled program; the project's way of work, compile one library component and run, rests on the first.
- *A refused compile leaves the name alone.* The repair takes the jar away.
- *A program's settings, library and compiler are in the name.* So a folder used by two libraries or two builds holds both, side by side.
- *Four old entries are kept.* The number is a guess; `FortressLibrary`'s trees are 31 MB each.
- *A damaged tree is made again, after the reader's stack trace.* No code of ours writes half a file, so this meets only a damage from outside.

## 9. Hand-overs

**Defects**

1. In the repair's patch `perf-probes/disk-cache-record/patches/0001`, the field `ProjectProperties.BUILD` is read by the test harness as the property `build`: `StringMap.FromReflection` turns a property's name into a field's, and `FileTests.standardCompilerTests` runs a command for each property that is set. So each `.test` file runs `fortress build` after its own command. This is the difference between that report's `OK (28 tests)` and `main`'s `OK (14 tests)` for `OneLibraryComponents.test`; the compiled suites would run the same way. In this series the field is `IMPLEMENTATION_STAMP`, and the count is 14.
2. The test class `SyntaxAbstractionJUTestAll`, no gated one, sets walk's phases and not walk's switch for `case` (`Shell.setCompiledExprDesugaring(false)`, as `SystemJUTest` does). On `main` it passes over a folder that `fortress walk` filled, `Tests run: 17, Failures: 0`, and fails 14 of 17 over an empty one, `OptionUnwrapException` at `compiler/desugarer/CaseExprDesugarer.java:57`: another verdict that hangs on the folder. On the series the entries of the two settings have two names, so it would always fail. Patch 0001 adds the line, and all 17 pass. No row, since the series mends it. If it does not land, the row is due, in "14. Contracts, tests and tools".

**Rows** that the series closes: 757, 1612 to 1619, 1576, 1611, 1667, 1684, and 1540. R-1242 cannot return in silence: a compile that leaves no jar fails when it keeps it.

**Sentences of the specification made false:** none. Chapter 2's "the new component shadows the old one" becomes true as it stands.

**For FACTS**

1. *The rules of the team's store of components stand in the frozen draft's chapter 2, `Specification-1.0-frozen/preliminaries/overview.tex:132-134`, `:169-170`, `:285-292`, `:372-426`, and the revised chapter 2 does not hold them: a newer source is compiled again before a run; a second api of a name is refused while a component refers to the first; components are stateless; a linked program is not touched by a new part.* The choice that a worker would get wrong: taking the revised chapter's "even if modifications have been made to the source file" for the team's. Read, no run.
2. *A caches folder serves another worktree of the same content only after its trees' names and texts are rewritten, on `main`; the class files hold no place but R-1668's.* With patch 0004 it serves as it is. Evidence: `evidence/one-store.sh`.

**Commands.** `fortress compile -debug repository 1 P.fss` says for each unit "In the store" or "Not in the store" with its name; `diff` of two `.fingerprint` files says why. `ls -l bytecode_cache` shows what each name means. `BatchCmd`, a class of a few lines that runs one command N times in one JVM, is not kept.

**Rules for the skills**, if the series lands: in `build-and-caches.md` the sentences that the repair's report lists in its section 9 go, for the same reasons; to force a compile, remove `analyzed_cache/P-*`; `worktrees.md`: the seeding rewrites nothing. A new static field of `ProjectProperties` is a property of every test: give it a name that no command has.

**Decided**, from the team's text: a linked program keeps its library until it is linked or compiled again; a plain `compile` lets `run` take the newest. So it is built.
