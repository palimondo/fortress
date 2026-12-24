# The disk caches as the team's store of components

The rung brings nine finished patches onto the batch's code, `5f8704a944`, and adds three small changes. The design and its reasons are the probe's: `explorations/reviews/component-store-design-2026-12-23/NOTES.md`.

## 1. What was wrong, and what stands there now

`fortress compile` judged a kept result by the dates of files and never looked at the class file. So a program that was edited, typechecked, compiled and run printed its old text (R-757), and ten more faults came from the same judging (R-1612 to R-1619, R-1684, R-1615's root apis). The code generator read facts out of other components' trees and told nobody (R-1611, R-1576, R-1540, R-1667).

Now a finished component or api is an entry that never changes. Its name holds the hash of all that it was made from: its own text and that of every api that it refers to, at any depth, the Java classes, the compiler's stamp, the library, the settings, and for code each fact that it took from another component. A compile looks whether that entry is there. `bytecode_cache/` is the map from names to code, one link for each name.

The way followed is the team's store of components: "Components and \apisN\ are immutable objects. A fortress maps names to components installed on the system" (`Specification/basic/components/overview.tex:67-68`), and "If a fortress already contains a component with the same name as a newly installed component, the new component shadows the old one" (`Specification/preliminaries/overview.tex:141-142`). A linked program keeps its parts by the frozen chapter 2, "Conceptually, Gary contains its own copies" (`Specification-1.0-frozen/preliminaries/overview.tex:380-390`). Where the team's texts are silent, NOTES.md, section 2, says what stands there and why.

Where it is: `repository/Fingerprint.java`, `GraphRepository.java` (`fingerprint`, `load`, `keep`), `CacheBasedRepository.java`, `ComponentCode.java`, `StoreSweep.java`, `ComponentFacts.java`, `compiler/FactsPublisher.java`, `linker/Linker.java`, `bin/fortress_classpath` and `bin/run_classpath`.

## 2. The patches as applied

All nine applied with `git apply --index`, in the order of their numbers, with no hunk that did not fit. Patch 0001 went on in two commits, its test file first. Nothing differs from the files. After them I changed three things:

1. **The checker count over a kept folder** (`b5a6fc19ba`), section 5.
2. **Two texts that still spoke of dates** (`4851285294`): the comment on `FortressRepository.facts`, and in `seed-worktree.sh` a sentence of the header and the line that names differing library sources. The build's stamp stayed the same over the comment (`5e69f9ef41...` before and after), so the runs below stand.
3. **A program's parts are its own only while the code among them is what its name means** (`a3f2a57413`), section 6.

No comment and no message of the patches calls the file beside an entry a record: I searched the added lines for the word and found none.

## 3. The tests

**Failing, before the change.** The first patch's test file alone on `5f8704a944`, `ant testOnly -DtestPattern=ComponentStoreJUTest`:

    Tests run: 14, Failures: 14, Errors: 0, Skipped: 0
    testAnEditThatWasTypecheckedFirstIsCompiled: the text "after the edit" in CacheStep's jar after an edit, a typecheck and a compile: [CacheStep, before the edit, ...]
    testTheLastCompiledOfTwoProgramsOfOneNameIsThere: the text "the program of folder a" in CacheTwin's jar after a again: [..., the program of folder b]
    testAnEntryOfAnEarlierPhaseIsNotTakenAsFinished: ... expected:<0> but was:<-1>
    testARenamedHelperIsRefusedAtTheCompile: the compile with the helper's method renamed, exit 0

Each fails with the words that NOTES.md, section 6, gives for it. That section also has the failing runs of the methods that the later patches add, and of `ComponentFactsJUTest` ("expected:<[0.7]> but was:<[7.0]>", R-1611). I did not repeat those.

**Passing, on the change,** after `ant clean` once and `ant compileAll`, each by `ant testOnly`:

| class | verdict | on |
|---|---|---|
| `repository/ComponentStoreJUTest` | `Tests run: 24, Failures: 0, Errors: 0` | the whole rung, `a3f2a57413`; the 23 of the patches also before the three changes |
| `compiler/codegen/ComponentFactsJUTest` | `Tests run: 3, Failures: 0, Errors: 0` | the nine patches; nothing that it reads changed after |
| `compiler/desugarer/NumeralCoercionFoldJUTest` | `Tests run: 10, Failures: 0, Errors: 0` | the same |

`library-build.sh` over the emptied caches: "the tree's two libraries stand, asked for in 453 s".

**R-1540, the case that no test holds:** `fortress link` of a small program from an empty folder, against the five compiles of the library order, by `library-same.py prelude=<the tree's caches>,<the folder>`: "library prelude: 581 class files compared, 0 differ". The link makes no `CompilerSystem`, which the program does not import. On the old code 67 of `CompilerLibrary`'s 213 classes differed (the row).

"Checks left" in the rung's section is none. No other change since the patches' own base touches this code: `git diff b991b02e0f 5f8704a944 -- ProjectFortress Library bin build.xml` is empty.

## 4. What I did not run

No suite, no count or distance as a check of the library, no comparison of class files: the probe and the rehearsal have them, or the gate runs them.

## 5. The checker count over a folder that is used again

`checker-count/run.sh` keeps its caches and its last table from one run to the next (P-211). Two things were wrong with that.

- **A second run over one folder failed,** on the old code too. The api of the Java helpers, `com.sun.fortress.nativeHelpers`, has no entry, so each run checks it. The script took "the checker was called" for "the library was checked", found no error total and exited 1, which the gate reads as NO TOTAL. On `5f8704a944`, twice over one folder: exit 0, then exit 1, "the run printed no error total (rc=0)". The script's test had canned a second run that calls no check, which no real run prints. A gate that runs a second time in its folder meets this.
- **With the store, the last table can be another text's.** The text, an edit of `Stream.fsi` with two errors, the text again: the third run finds everything. The script would have kept the row `Stream 2` and the total 1 for it, and called a build of the compiler that comes back "a stale answer". The cases of `test_run.py` show both; in the real run the first fault came before them.

An entry is made only by a check without an error (`TypeCheckPhase` throws before anything is kept). So what the run finds has 0 errors, and the script says so now. It still exits 1 if no entry of the target names the build that runs. `test_run.py`: 11 pass; over the script as patch 0006 leaves it, four fail. For real, over one folder: the text 0, the edit 1, the text again the same table as the first, byte for byte.

## 6. The parts of older code

A compile takes away the folder `NAME.parts`, to which a link had bound the program. Rung J's step 7 compiles the programs in one JVM with a caches folder of its own, and copies the files that a compile added over another copy of the clean caches. A file that a compile took away is not carried over (`CompileSuite.takeFiles`). So if the clean caches held a linked program, its older code would run after a compile of its new text, and the gate would judge the old program. I showed it with C alone, by such copies: linked "text one", compiled "text two" in one copy, its new files over the other: `fortress run` printed `text one`.

`run_classpath` now takes the parts only where the program's jar among them is the file that its name leads to, else what the names mean. The same copies then print `text two`, and the linked one still `text one`. Test: `testThePartsOfOlderCodeAreNotRun`, "expected:<edit...> but was:<link...>" before.

Rung J needs no change for it. In a gate the clean caches hold a linked program only if somebody linked one in the main tree after its build, so it was rare.

## 7. Points to report

**A. The team's code that a patch takes away or renames, and where its idea lives on**

| what went | its idea | where it lives |
|---|---|---|
| `compiler/PathTaggedApiName.java` (Chase, 2009) | a unit known by its name and one thing more | `compiler/TaggedApiName.java`; the tag is the hash, not the path. Its `compareTo`, an order by path, had no caller |
| `GraphRepository.OutOfDateVisitor`, `CacheVisitor`, `getCacheDate`, `getApiFileDate`, `getComponentFileDate`, `inApiList`, `inComponentList` | an edit reaches everything above it in the graph of apis; where a date says nothing, a hash of the last-seen build | `GraphRepository.restsOn`, `fingerprint`, `load` |
| the dates in `FortressRepository`, `StubRepository`, `CacheBasedRepository` (`getModifiedDateFor...`), `GraphNode` (`cacheDate`, `sourceDate`) and `IO.lastModified` | whether a kept thing may be used | the entry's name; `IO.has` |
| `GraphRepository.getDerivedComponentCache`, `otherCaches`, `pathTaggedComponent`, `getComponentSourcePath` | walk keeps its last tree, in memory and on the disk | `getRewritten`, `addRewritten`, `forgetRewritten`, still through `DerivedFiles` |
| `ForeignJava.dependenceChanged`, `writeDependenceDataForAST`, `readDependenceDataForAST`, `hasForeignDependence`, `dependsFileName`, the two serializers, the folder `analyzed_cache/depends/` | a component is made again when a Java class that it imports changes | the lines `java` of the fingerprint, from `ForeignJava.classesImportedBy`; his hash now has the methods' names too (R-1617) |
| `NamingCzar.cachedPathNameFor...Ast`, `dependenceFileNameFor...`, `deCaseName(APIName, String)` | a file name that two units of one name do not share | `NamingCzar.deCaseName(TaggedApiName)` |
| in `Linker`, the jar rewritten in place through `HACKHACK`, and the look into the history of what it replaced | a link binds a component to an implementation | `Linker.substituteJarFile` and `ComponentCode.keepLinked`: a new entry, made from the component's own code, as the team's `flink` made a new component |

Pieces of the team's that stay and have no caller now: `repository/graph/GraphVisitor.java` with `accept` in the nodes (a walk over the graph by the kind of node), `ASTIO.deleteJavaAst`, `RepoState.getRewrites` (what a link replaced; `global.map` still records it), `Useful.convertList`. Only `UsefulJUTest` still reaches `CheapSerializer.MAP` and `LONG`, through `MapOfMap.serializer`.

The reader of other components' trees in `NumeralCoercionFold` was the revival's. Its work is `FactsPublisher` and the fold over facts.

**B. Commands that compile where they did not, or the other way round, where something relies on it**

- `touch` and `compile` writes nothing. Only the skill relied on it (C, below) and `bin/comp/fcompile:35`, the team's script, whose next line finds the jar all the same, since a compile binds the name again.
- `typecheck`, then `compile`: the compile now compiles.
- A program that was linked runs with the library of its link after a library component is compiled. Whoever edits a library body, compiles that component and runs a program made by `fortress link` sees the old body until the program is linked or compiled again. `build-and-caches.md:128` says "Programs need no recompile". That holds only for a program made by `fortress compile`.
- The checker count: section 5.
- `harness-one.sh` starts from its kept folder after an edit too, and makes only what changed.
- `fortress compile` of a new program with a numeral checks the library component that declares the numeral's coercion, if the store has no facts of it.

**C. Sentences that the store makes false**

In the `fortress-repo` skill: `SKILL.md:104` and `:106`; `references/build-and-caches.md:53`, `:57` ("no entry notices it"), `:74` (the variable and not the property), `:83`, `:107`, `:128` (the last sentence and "Programs need no recompile"), `:129`, `:131`, `:150`, `:151`; `references/worktrees.md:4`; `references/tests-running.md:109`; `references/compiler.md:200` (a private folder for the early phases), `:214` (the 0-byte jar), `:235` ("Nothing checks the caches against the compiler that wrote them"). `record.md` has what each says now.

In the coordinator's files: `batch-roles/gather.md:30` and `climb-batch-workflow.md:90`, the `touch` after an edit of an api. In a tool's header: `old-fortress.sh:8-9`, "since it would read entries that another library made". The refusal itself is still right, since a name in `bytecode_cache/` means one library's code. "The paths in those caches are the base build's own" is empty now: a tree holds none.

One thing for whoever tries an edited class before the build's on the class path (`compiler.md:235`): the store names what such a run makes by the build's stamp, not by the edited class. In the tree's own caches a later compile would find it as its own. The skill's fresh copy of the caches stays necessary, and a program that the copy already holds is not compiled again until its entries are removed.

## 8. Decisions

- *The count's table is mended in this rung.* The other ways: a line for the batch's record, or a fresh folder for each count. The first leaves the gate's second run red; the second is the emptying that P-211 rules out.
- *The row of an api that was found is 0.* The other way: a table for each text and build. An entry already says that its check had no error, so nothing needs to be kept.
- *Parts are compared by the file that both links lead to* (`-ef`). The other ways: rung J's driver takes away the parts itself, which leaves every other copy of a part of the folder wrong; or a line in the parts that names the code, which says the same thing twice.
- The probe's own decisions stand as NOTES.md, section 8, has them.

## 9. Sentences of the specification made false

None. "The new component shadows the old one" was false of the implementation for a second compile of the first program (R-1612) and is true now. "Once a program is compiled, the cached code will be used during execution even if modifications have been made to the source file" (`preliminaries/overview.tex:132-134`) stays true. Appendix I's "Its fortress is a cache of compiled components and no more: it has no compound component" (`appendices/changes.tex:6427-6429`) stays true. No sentence cites a row that this closes: `grep -rnE '~(757|161[1-9]|1576|1667|1684|1540)' Specification --include=*.tex` prints nothing.

## 10. Defects and rows

- To close: R-757, R-1540, R-1576, R-1611 to R-1619, R-1667, R-1684, each with its test in `record.md`.
- Changed: R-883 (three parses, not four) and R-1225 (a link makes other code, not a changed jar); a note on R-1242.
- Found and repaired here: sections 5 and 6. No row, since nothing of them is left.
