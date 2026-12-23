# Lines for the record: the store of components

## Ledger

**To close,** each with its test. `Store` is `repository/ComponentStoreJUTest`.

| row | test |
|---|---|
| R-757 | `Store.testAnEditThatWasTypecheckedFirstIsCompiled` |
| R-1540 | `compiler/codegen/ComponentFactsJUTest.testTheCheckOfAnAskedComponentServesItsCompileAndChangesNoOther`: a component's code is the same with the others' facts there and without. The library's own class files: a link from an empty folder and the library order give the same 581 (`REPORT.md`, "3. The tests") |
| R-1576 | `compiler/codegen/ComponentFactsJUTest.testANumeralIsTheConstantOfTheSourcesAsTheyStand` |
| R-1611 | the same |
| R-1612 | `Store.testTheLastCompiledOfTwoProgramsOfOneNameIsThere` |
| R-1613 | `Store.testASourceReplacedByAnOlderFileIsCompiled` |
| R-1614 | `Store.testAnEntryOfAnEarlierPhaseIsNotTakenAsFinished` |
| R-1615 | `Store.testAnApiThatARootApiImportsIsReadByIt` |
| R-1616 | `Store.testAnEntryCutInHalfIsMadeAgain`, `Store.testAnEntryOfWalkCutInHalfIsMadeAgain` |
| R-1617 | `Store.testARenamedHelperIsRefusedAtTheCompile` |
| R-1618 | `Store.testTheScriptsAndTheCompilerNameOneFolder` |
| R-1619 | `Store.testTheLastCompilesLibraryGivesTheJar` |
| R-1667 | `Store.testTheNamesOfOpenedTypesFromOneCompileToTheNext` |
| R-1684 | `Store.testAProgramLinkedToAnotherImplementationIsLinkedAgain` |

**To rewrite.** Each line passes `ledger.py check --rows`.

| 883 | on the compiled path, a component whose text names a `nativeHelpers` helper is parsed whole three times for one compile, each time with its pre-parse, where a component without one is parsed whole once | NEGATIVE-VERIFIED | design limit (parser) | silent | none | climb batch 25 rung U | For such a file `Parser.importCollector` parses the whole component, its `builtinPrimitive` bodies rewritten (`compiler/Parser.java:157-159`). `GraphRepository.readCUFor` calls it once for a source's content in a JVM and keeps the result, `macroParse` calls it again (`compiler/Parser.java:117`) and then parses the file (`compiler/Parser.java:132`). An instrumented copy of `Parser` printing each `parseCU`, `preParser` and `ImportCollector`, `fortress compile` of a new component with one binding: 3 full parses and 3 pre-parses; of one without: 1 full parse, 1 pre-parse and 2 import-only parses. A cost, not a wrong answer: no program observes it. |

| 1225 | no class builds a compound component of the components chapter on either path: `fortress link` takes one component, makes other code of it with component names in the place of api names, and keeps a list of its parts (`linker/Linker.java:98-145`); it makes no new named component | NEGATIVE-VERIFIED | implementation gap (tools) | `Specification-1.0-frozen/basic/components/basic.tex:89`, "Basic Fortress Operations" | none | fortresses intent note | siblings: R-320, R-1033. The preface lists 'components linking' as not yet supported (`Specification-1.0-frozen/fortress/preamble.tex:95`). `Fortress.Components` is in no library. Detail: `explorations/reviews/fortresses-intent-2026-11-16.md`. The team's scripts of January 2012 build one, `bin/comp/flink`: with the three small changes of `explorations/reviews/repository-harvest-2026-12-23/evidence/component-system.patch` they run (`component-system.txt` beside it). A compound component that `fortress compile` reads becomes an empty class (R-1683). That study's 3.5 and 3.6. |

| 1242 | the library order's five `fortress compile` commands can each report exit 0 and leave the bytecode cache with no jar, though the analysis caches fill, so a compiled run that follows finds no library | CONTESTED | implementation gap (tools) | silent | none | the boxing probe | siblings: R-757. Seen once, on 2026-09-15, over folders emptied by hand; the cause was never found (`explorations/perf-probes/boxing/REPORT.md`, section 1; `libcompile.out`). It cannot pass in silence any more, read in the code: a compile puts its jar into the store and names it by its content, so with no jar it stops with an error (`GraphRepository.keep`, `ComponentCode.keep`), and a compile that finds the component in the store reads its jar first (`ComponentCode.has`). Close it if no run shows it again. Workaround: check the five jars before a compiled run. |

## FACTS

**F-589, rewritten whole.** Section "The harness and the gate":

> **The repository keeps what it made in a store: an entry never changes, its name holds the hash of all that it was made from, and a compile looks only whether the entry of that name is there.** The lines of the hash are the entry's fingerprint, a file beside it (`repository/Fingerprint.java`): the unit, walk or the compiler, the stamp of the built implementation, the settings, the root apis of the library, each source that the unit rests on by its content (its own and that of every api that it names, at any depth, the root apis among them), and each imported Java class by its public methods; for a tree also the source's place, by its place in the checkout where it lies in it; for a tree of a command that stops early the phase, as `until TYPECHECK`; for a jar also each fact that its code took from another component (the entry on facts below). So no date decides anything: a `touch` compiles nothing, and a text that comes back is there at once. `bytecode_cache/X.jar` is a link to the code that the name X means now; a compile or a link of X sets it, and makes the jar again if its content is not the one that its fingerprint ends with. A refused compile leaves the name as it was. A unit's four newest entries of each kind stay, and what a name or a linked program uses. To force a compile, change the text, or remove `analyzed_cache/X-*`. `fortress compile -debug repository 1 X.fss` says of each unit "In the store" or "Not in the store". Limits: `fortress run` judges nothing and looks at no jar's content, so a program that was only compiled can meet a library component that was compiled since against another api, and end in a `NoSuchMethodError`; a compile of a program does not look at the library's jars, as `fortress link` does; the class files of other components that the code generator reads for a stack-map frame are in no fingerprint (R-1610); a compiler run with classes put before the build's on the class path has the build's stamp. The choices a later worker would get wrong: `touch` to force a compile, and letting such a changed compiler write into a folder that the stock one uses. Tests: `repository/ComponentStoreJUTest`. Detail: `reviews/component-store-design-2026-12-23/NOTES.md`, "5. What is built"; `compile-ladder/rung-store-of-components/REPORT.md`.

**New,** same section:

> **A program that was linked runs with the code of its link until it is linked or compiled again, and a program that was only compiled runs with what the components' names mean now.** `fortress link P` leaves the folder `bytecode_cache/P.parts`, one link for each component of the program, and `bin/run_classpath P` takes it while the program's jar in it is the one that the name P leads to; `fortress compile P` takes the folder away. A link that is refused leaves the program and its parts as they were, and so does a link of another program that finds P in the store. So after an edit of a library component's body and a compile of that component, a program made by `fortress link` prints what it printed before. A link that gives a component another name for an api makes another entry, from the component's own code, and lets the name mean it; the team's linker of 2012 changed the jar in place. The choice a later worker would get wrong: to look for the fault of a library edit that a linked program does not show. Tests: `repository/ComponentStoreJUTest`, `testALinkedProgramKeepsItsParts`, `testARefusedLinkLeavesTheProgramAsItWas`, `testALinkOfAnotherProgramLeavesAPartsOwnParts`, `testAProgramLinkedToAnotherImplementationIsLinkedAgain`, `testThePartsOfOlderCodeAreNotRun`. The rule is the frozen draft's, `Specification-1.0-frozen/preliminaries/overview.tex:380-390`. Detail: `compile-ladder/rung-store-of-components/REPORT.md`, "6. The parts of older code".

**New,** section "Landed semantics":

> **The code generator reads another component's inside only as facts that this component publishes, and each answer is in the name of the code that asked.** After its check a component publishes the declarations of its functions and methods, with the bodies that lie in a small language, as text beside its tree (`compiler/FactsPublisher.java`, `repository/ComponentFacts.java`; `X-<hash>.tfs.facts`). The one road to them is `FortressRepository.facts`. If the store has none for the sources as they stand, the component is checked at once, and its code is made later from the tree of that check. The questions that a component's code asked lie beside its tree (`.questions`), and the digest of each answer is a `fact` line of the code's fingerprint, so another body gives other code, and an edit that changes no fact that the program read leaves the program's jar as it is. Today the numeral fold alone asks. A component that does not pass its check, or on which the checker itself fails, publishes nothing, and its reader gets no constant and no error; the notes that the checker prints of an object that lacks a method ("This domain: ...") come out in the reader's compile too. The choice a later worker would get wrong: to open another component's tree or jar in the code generator. Tests: `compiler/codegen/ComponentFactsJUTest`, `compiler/desugarer/NumeralCoercionFoldJUTest`. Detail: `perf-probes/component-summary/REPORT.md`; `reviews/component-store-design-2026-12-23/NOTES.md`, "5. What is built".

**New,** section "Execution model", or where the specification's sources stand:

> **The rules of the team's store of components stand in the frozen draft's chapter 2, and the revised chapter does not hold them all.** `Specification-1.0-frozen/preliminaries/overview.tex:132-134`: a newer source is compiled again before a run. `:169-170`: a new component of a name shadows the old one. `:285-292`: a second api of a name is refused while a component refers to the first. `:372-426`: components are stateless, a linked program is not touched by a new part, and `upgrade` makes a new one. The revised chapter says of a run "even if modifications have been made to the source file" (`Specification/preliminaries/overview.tex:132-134`), and that is what `fortress run` does. The choice a later worker would get wrong: to take the revised sentence for the team's design. Read, no run. Detail: `reviews/component-store-design-2026-12-23/NOTES.md`, "1. The team's design".

**Entries that change in part**

- **F-22**: strike "and a program that is edited and linked again loses the map's effect (R-1684)".
- **F-100**: strike "No `fortress` command checks the caches against the implementation: a `fortress compile` after a rebuild of the compiler clears nothing (...)", and its evidence "that a compile after a rebuild leaves the jars was run". Now: "A compile finds no entry of another implementation, since the stamp is in each entry's name (F-589). The build goes on emptying the folders because `fortress run` compiles nothing and takes what the names mean." The header comment of `build.xml`, "The caches and the implementation", says so.
- **F-113**: the title and the first sentences turn round: the class path scripts follow `ProjectProperties.CACHES`: the property `fortress.caches` or `fortress.library` in `JAVA_FLAGS`, else the variables, else the repository's configuration (`bin/fortress_classpath`; R-1618 closed; `ComponentStoreJUTest.testTheScriptsAndTheCompilerNameOneFolder`). What stays: a harness run that names its folder with a `-D` of its own `java` line, and not in `JAVA_FLAGS` or `FORTRESS_CACHES`, does not pass it to the `run` step.
- **F-347**: "The fold reads the coercion's body in the component being compiled, else in the entry of `analyzed_cache` ..." up to "... and one with it dated before its source" becomes: "The fold reads the coercion's body in the facts of the component that declares it, which is checked for them if the store has none, so a place at a built-in number type is a constant whatever the folder held, and a changed body gives other code (the entry on facts)."
- **F-354**: in the title "but for two kinds of generated name" becomes "but for one kind", R-1668's, which rung J closes in this batch; the opened types' numbers start at each component's check (`KindEnv.startOpened`; R-1667 closed). The limit that begins "'Cold' matters" keeps the stack-map frame (R-1610) alone; R-1576, R-1540 and R-1611 go.
- **F-381**: "and the two class path scripts follow the variable only" becomes "and the class path scripts follow both".
- **F-404**: nothing of it turns false. The seeding translates no path any more.
- **F-449**: "that implements an api that `P` imports and has no current analysis" becomes "... and is not in the store". The sentences on `CompilerLibrary`'s other class files in a link (R-1540) and "Neither command looks at the jar ..." up to "... read in the code" go: both look at the jar of what they compile, and by F-589. A link from an empty folder gives the class files of the library order, 581 compared, none differs, and still makes `CompilerSystem` only where the program imports it (`compile-ladder/rung-store-of-components/REPORT.md`, "3. The tests").
- **F-583**: a compile of a program with a numeral reads no component's tree. It reads the facts of the component that declares the coercion, 132,428 bytes for `CompilerBuiltin`, where its tree has 8,216,885. Seen with `-Dfortress.astio.logfile` on a program with one numeral, against the prelude: five `.tfi` read, no `.tfs`. The entry's times are of the old way and go.
- **F-588**: in its limits R-1614 and R-1615 go. The code generator reads facts and class headers, not trees.
- **F-591**: strike the half on `com.sun.fortress.nativeHelpers-*.tfi`: the api of a Java package has no entry. It is made in each run that meets it.

## Revival change

**The change.**

- *Dates.* The team's repository took a kept analysis if no source under it was newer, "a hashcode of the last-seen build" where a date said nothing (`repository/GraphRepository.java`, `OutOfDateVisitor`, at `a874948ac`). Revived Fortress names each kept component and api by the hash of all that it was made from, and never judges one by its age. So a compile gives what a compile from nothing gives, whatever ran before (`repository/ComponentStoreJUTest`).
- *Two components of one name.* The Working Draft says that the new one "shadows the old one" (`Specification-1.0-frozen/preliminaries/overview.tex:169-170`) and elsewhere that a fortress holds no two of one name (`basic/components/apis.tex:210`). Taken: it shadows, as the revised specification says (`Specification/preliminaries/overview.tex:141-142`; `testTheLastCompiledOfTwoProgramsOfOneNameIsThere`).
- *An edited api.* The Working Draft refuses a second api of a name while a component refers to the first (`Specification-1.0-frozen/preliminaries/overview.tex:285-292`). In revived Fortress the edited api lies beside the old one: what is compiled now uses the new one, and what was linked before keeps the old one with its code. A library could not be written under the team's rule.
- *A link.* The team's linker of 2012 wrote the name of the implementing component into the jar in place (`linker/Linker.java`, at `a874948ac`). Revived Fortress makes a new entry, as the team's script `bin/comp/flink` made a new component, and a linked program keeps its parts until it is linked or compiled again (`testALinkedProgramKeepsItsParts`).
- *Facts of another component.* By the team's paper a check reads "only information in that API or component plus information imported from APIs" (`Papers/Dispatch/body.tick:2093-2096`). That holds. The code generator also takes facts that the api does not state, such as the body of a numeral's coercion, and each is in the name of the code that took it (`compiler/codegen/ComponentFactsJUTest`).

The reason: the program that runs must be the one that was written last, and an incremental build must give what a build from nothing gives.

**Provenance.** Climb batch 44, run 1, rung C. The curator chose to extend the team's store at 17:15 UTC on 2026-12-23, after the comparison `explorations/reviews/cache-designs-compared-2026-12-23/REPORT.md`. The design is `explorations/reviews/component-store-design-2026-12-23/NOTES.md`; the facts and the opened names came from the revival's own repair, `explorations/perf-probes/disk-cache-record/REPORT.md` and `explorations/perf-probes/component-summary/REPORT.md`.

## For the skill `fortress-repo`

Each line gives the place, by the text at `5f8704a944`, and what holds now.

| place | now |
|---|---|
| `SKILL.md:104` | `bytecode_cache/`: for each component's name a link to the jar that it means now; for a linked program the folder `P.parts` with links to its parts. The jars lie in `analyzed_cache/`. |
| `SKILL.md:106` | `<hash>` is the hash of all that the entry was made from. An entry holds no path of its tree, so a copied caches folder serves another tree as it is. |
| `build-and-caches.md:53` | A command uses an entry only if it was made from these very sources, by this very build, with this library. No date counts: `touch` compiles nothing. To force a compile, change the text or remove `analyzed_cache/P-*`. |
| `build-and-caches.md:57` | Entries of another build are never found. The build still empties the two caches folders, because `fortress run` compiles nothing. |
| `build-and-caches.md:74` | The property does the same as the variable, if it is in `JAVA_FLAGS`. |
| `build-and-caches.md:83` | goes: `link` makes the library order's class files. |
| `build-and-caches.md:107` | `fortress run` runs the program of that name that was compiled last. |
| `build-and-caches.md:128` | After an edit of a library body, compile that component. A program made by `compile` then runs with it. A program made by `link` keeps the old one until it is linked or compiled again. A program whose numeral's coercion changed gets other code at its next compile. |
| `build-and-caches.md:129`, `:131` | After an edit of a library `.fsi`, compile the library again: `library-build.sh`, or `link` your program. No `touch`. |
| `build-and-caches.md:150` | goes: no writer leaves half an entry. |
| `build-and-caches.md:151` | A deleted or overwritten jar is made again by the next compile or link of its component. |
| `build-and-caches.md:152` | A compile that is refused leaves the last good code in place, for a program too. |
| `worktrees.md:4` | The seeding copies the caches and rewrites nothing. |
| `tests-running.md:109` | `harness-one.sh` starts from its kept folder, and only what changed is made again. |
| `compiler.md:200` | The early phases need no folder of their own: what they leave is never taken for a finished entry. |
| `compiler.md:217` | `jarcmp.py` compares the jars that the names in `bytecode_cache/` lead to, and leaves out the store's own files, whose names hold the build's stamp. |
| `compiler.md:214` | A failed compile leaves the last good program in place, and a run runs that one. |
| `compiler.md:235` | Keep the fresh copy: the store names what the edited class makes by the build's stamp. If the copy holds P already, remove its `analyzed_cache/P-*`, or P is not compiled again. |

New for "Symptoms": `diff` of two `.fingerprint` files says why a unit was made again, and `ls -l bytecode_cache` shows what each name means. New for the Java: a static field of `ProjectProperties` is a property of every `.test` file, so give it no command's name (NOTES.md, section 9, "Defects", 1).

## For the coordinator's files

- `explorations/coordinator/batch-roles/gather.md:30`: the `touch` after an edit of a library's `.fsi` goes; `library-build.sh` finds what changed.
- `explorations/coordinator/climb-batch-workflow.md:90`: the item on the `touch` goes with it.
- `explorations/coordinator/tools/old-fortress.sh:8-9`: "since it would read entries that another library made" becomes "since a name of `bytecode_cache/` means one library's code", and the sentence on the paths goes.
- PLAN.md, "The disk caches": done. What is not built stands in NOTES.md, section 7.
