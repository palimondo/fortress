# Step 7 with its compiles in one JVM: the leaks, the driver, the proof

The patches apply to `main` at `4c883db658`, 2026-12-23, 20:10 UTC; branch `wip/step7-one-jvm`. The work and the proof were done on `6ce47c180b`. Between the two `main` changed nothing in `ProjectFortress/`, `Library/`, `bin/` or `build.xml`; the driver was put on the new `run.sh`, `judge.py` and README. `RESULT.md` beside this file is the trial that came before, on the unchanged compiler.

## The patches

**Climb batch 44 applies the files in `explorations/coordinator/evidence/climb-batch-44-rehearsal/J/`.** `0001`, `0004` and `0005` of this folder are `0001`, `0002` and `0003` there. The two tests of `0002` went to the store of components, S, and `0003` is not needed with it. The rehearsal's report, `explorations/coordinator/evidence/climb-batch-44-rehearsal.md`, has the run of the whole list with S and the checker's patches: 496 of 496 pass.

In `patches/`, each made on the one before it, the first on `4c883db658`:

| patch | what it does | who leaves it out |
|---|---|---|
| `0001` | ten kinds of state no longer reach the next compile; `NeighbourCompilesJUTest`, 10 tests | nobody |
| `0002` | two more tests in it, for the two leaks that the caches' repair cures | nobody |
| `0003` | a small cure of these two for today's `main` | a run whose tree has the repair of the disk caches, in either of its two designs |
| `0004` | R-1668, with `SiblingFolderJUTest` | nobody |
| `0005` | the driver: `CompileSuite.java`, `run.sh`, `run-subset.sh`, the README | nobody |

**With either design of the caches' repair, `0003` stays out, and nothing is left to work out.** `0001`, `0002`, `0004` and `0005` apply on top of each of the two series without a conflict, and I built both trees:

| the series below them | `NeighbourCompilesJUTest` | `SiblingFolderJUTest` | the series' own tests |
|---|---|---|---|
| C: `perf-probes/disk-cache-record/patches/0001`-`0003` and `s2/0001`, `0002` | 12 of 12 | 1 of 1 | `ComponentFactsJUTest` 3 of 3, `CacheRecordsJUTest` 12 of 12 |
| S: the six patches of `reviews/component-store-design-2026-12-23/` | 12 of 12 | 1 of 1 | `ComponentFactsJUTest` 3 of 3, `ComponentStoreJUTest` 18 of 18 |

So either design cures the first two leaks without `0003`. Two of the series' own patches do not apply to today's `main`, with these patches or without them: `patches/0004-the-depends-folder-goes.patch` of C conflicts in `ProjectProperties.java`, and `0006` of S needs git's three-way merge (`git apply --3way`), for a line of `checker-count/run.sh`.

**With the checker's seven patches** (`perf-probes/rational-compile/patches/`, as they were at 18:56), one place conflicts: `Functionals.scala`, where a reference takes its overloadings. Both change these lines. `patches/0001-after-the-checkers-patches.patch` is `0001` with the conflict resolved, to be taken in its place where the checker's patches are in the tree: the reference keeps their memory and takes its overloadings in the order of declarations alone. I built a tree with S, the checker's seven and these patches: its results are in the rehearsal's report, `explorations/coordinator/evidence/climb-batch-44-rehearsal.md`.

## What one compile left for the next

Each row has a test that was red before its repair; `red.txt` holds the red outputs and `green.txt` the green ones. "Series" says whether one of the two patch series cures it: C is `perf-probes/disk-cache-record/`, S is `reviews/component-store-design-2026-12-23/`.

| | state | what a neighbour changed | the repair | series |
|---|---|---|---|---|
| 1 | `CacheBasedRepository.apis`, `components`: the key is the name, without the folder | a program reads the api of the same name in another folder, and is refused | the source's path beside the name (`0003`) | C, S |
| 2 | `Formula.openedSizes`, `KindEnv.opened`: a count over all that the JVM checked | the names `E#1` in class files (R-1667) | a unit's check starts at the first (`0003`) | C, S |
| 3 | `VarianceChecker.errors`: a list of the object, never emptied | after one refused variance annotation, every later program of the JVM is refused (R-1607) | the list belongs to one check | neither |
| 4 | `ForeignJava.only`: the Java imports of all compiles | after a refused import, every program that imports from the same package is refused (R-1299) | a compile starts with none | neither |
| 5 | the same object: the wrappers already written | a wrapper that is gone from the caches folder is not written again, and the program dies when it runs | the same | neither |
| 6 | `Shell`'s compile properties, set by `walk` | after a `walk`, each compile dies: "The Java version of the type checker is gone now." | a command starts with the settings of a new JVM | neither |
| 7 | `BuiltinPrimitiveRewriter.enabled` | after a `compile`, a `parse` refuses a native that it accepts alone (R-882) | the same | neither |
| 8 | Scala's `println`, which keeps the `System.out` of its first use | the checker's notes on a missing method go to the first program's output | `System.out.println` | neither |
| 9 | `ManglingClassWriter.WRITTEN`, `READ`: headers of classes by the class's name | other stack frames in a class, where the other component's jar is gone or another | they start empty with each jar | S clears `READ` alone |
| 10 | `SNodeUtil.freshNameCounter` | `T$33` in one message, `T$54` in the next | a unit's check starts at the first | neither |
| 11 | sets ordered by identity hashes, which depend on all that the JVM did | the order of the methods in the notes, and of an overloaded name's types in the analyzed tree | the order of the declarations (`STypesUtil.declaredBefore`) | neither |
| 12 | the same, in `OverloadSet` | which of two names the refusal "malformed overload set" gives | the order of the names | neither |

Leaks 1, 2, 3, 4 and 6 change a verdict or a class file.

Not one of them changed an exit code, a message or a class file in the trial's 501 programs.

**On `/home/user/fortress-harvest`**, which has the caches' repair, the pair of `RESULT.md` with an api of the same name in two folders compiles right in one JVM, in the order first, second, first. The tests of leaks 1 and 2 are green there, and the other tests of the time are red. So that repair cures these two and no other. Which other leaks S cures I only read.

`CacheBasedRepository.java` has four small methods and two maps in `0003`, and nothing else.

## What stays from one compile to the next, and why it is right

Found by listing the static fields of the build's classes and reading the code of each that is not a constant.

- **Computed from the key alone:** the parser's tables, `NamingCzar`'s and `Naming`'s name tables, `TypeAnalyzer.renamed`, `IntegerLiteralFoldingVisitor.PREFIX_MINUS` (a component that reads an entry always writes it first).
- **Keyed by file and date:** `NumeralCoercionFold.analyzed`.
- **Keyed by a node's identity:** `KindEnv.exact`, `NumeralConversion.numberConversions`. No later compile has the node. They only grow.
- **Started again by each unit or command:** `DesugarerUtil.unitCounts`, `Types`, `WellKnownNames`, the order of the phases.
- **Work done once:** the parsers that Rats! makes for a component's grammars. The first program that needs a grammar prints the generator's own progress lines, and a later one does not: 2 of 43 programs with grammars. Their exit codes, trees and jars are equal in two orders.
- **In no class file or message:** `RatsUtil.freshid`, `UIDObject.prevUID`.
- **Walk's or the linker's alone:** `GraphRepository.otherCaches`, `SimpleClassLoader`; `Linker.rewrites` and `RepoState`, which only `bin/comp/tlink` reaches.
- **The checker sees no neighbour's declaration:** it gets the apis of the program's own graph (`GraphRepository.parsedApis`).

Three that are not right and that I left, since step 7 cannot meet them:

- `NamingCzar` takes its library when the class loads. A `walk` and then a compile against the prelude, in one JVM, gives "Undefined API: FortressBuiltin". It ends at the switch-over.
- The options of `-debug` stay on for the next command; `fortress junit` relies on that.
- `ErrorMsgMaker.for_InferenceVarType` prints an identity hash. No message of any run showed one.

## The driver

`suite-compiled/README.md`, "The compiles in one JVM", describes it. Tried, each on four programs with `RationalTest` among them:

| | the program | the others |
|---|---|---|
| a limit of 14 s | 124, `JVM-ENDED` | pass |
| `-Xmx110m`, a full heap | 3, `JVM-ENDED` | pass |
| `kill -9` of the JVM | 137, `JVM-ENDED`, `MISSING` | pass |
| `-Xss320k`, an overflow | 1, `JVM-ENDED`; three programs overflow | pass |

A JVM that the system kills for memory gives its program no verdict but `MISSING`, "run it again", by `main`'s rule in `judge.py`. An overflow, a full heap or the limit is a `FAIL`.

`climb-batch-workflow.js` is as it was.

## The proof

**The 496 programs of the list give the same in one JVM in the list's order, in one JVM in the reverse order, and in a JVM of their own.** The same are every exit code, every message, every one of the 4,663 files in the 431 jars, and every analyzed tree. `proof.txt` is the comparison and `proof.tsv` has each program's three exit codes and times. The comparison sees a difference: with one byte of a class and one line of a message changed, it names both.

What does differ is who writes a library api's entry in the analyzed cache. In one JVM the first program that imports `Set` writes `Set`'s entry, and later ones find the api in memory. A run reads none of these entries.

| 494 programs on the one library | time | the machine's load | largest memory |
|---|---|---|---|
| one JVM, the list's order | 464 s | 14 | 1,731 MiB |
| one JVM, the reverse order | 859 s | 26 | 1,538 MiB |
| a JVM for each, two at a time | 1 h 47 min | 11 to 28 | |

All ran at the lowest priority beside other agents' work, so these times say nothing about the gate's. On a quiet machine the unchanged compiler took 222 s for 501 programs (`RESULT.md`). The repairs cost no time that shows: 1,054 programs of the compiler's tests took 303 and 259 s before them, and 280 and 276 s after.

**The runs.** The whole step ran once, in the list's order: 495 pass and one failed. `CrossComponentDispatchWalk` reached the limit of 120 s in its link, which has a JVM of its own as before, at a load of 24. Alone, straight after, it passes, and its link takes 23 s. The runs of the reverse order were left out, since the jars are the same byte for byte. Two runs at a time and their drivers took at most 1,545 MiB.

**More programs, two orders each in one JVM** (exit codes, messages, trees, jars):

| programs | before the repairs | after |
|---|---|---|
| 1,054 of `compiler_tests`, `other_compiler_tests`, `library_tests`, on the prelude | 7 messages, 131 trees and 2 jars differ | 1 message differs, leak 12, repaired since; a jar cut short by a compile that dies differs in both |
| 43 with grammars, on the prelude | not run | 2 messages, the generator's progress lines |
| 206 of `one_library_tests`, on the one library | not run | none differs |

**The libraries.** The patched compiler writes the 24 jars of the prelude as before, byte for byte. In the one library's, one class differs from climb batch 43's gate: `List$AnyList$DefaultTraitMethods` holds `E#22` and `E#23` in place of `E#156` and `E#157` (R-1667).

**The tests.** `NeighbourCompilesJUTest` 12, `SiblingFolderJUTest` 1; of the changed classes `OpenedSizeTableJUTest`, `StackMapJoinJUTest`, `DispatchOrderJUTest`, `ClosureTableOrderJUTest`, `GenericFinderOrderJUTest`, `NarrowingBridgeOrderJUTest`, `DispatchInferenceOrderJUTest`, `ForwarderOrderJUTest`, `NumeralCoercionFoldJUTest`, `MethodSizeJUTest`; the 46 `.test` files whose programs' messages the repairs change; `OneLibraryComponents.test`; `test_judge.py`. All pass. No whole suite was run.

The second order of `one_library_tests` was stopped after 206 of its 331 programs, for the rehearsal of climb batch 44. The first order compiled all 331.

**After the proof** one thing changed in the driver: `prune_cache`, `one_library` and `CompileSuite.java` now also move and delete links, since S keeps a component's name in `bytecode_cache` as a link to its jar. Where the caches hold no link, as on `main` today, they do what they did. The rehearsal runs the driver on a tree with S.

## What the step needs of memory

Up to 1.8 GB for the compiling JVM, whose heap may grow to 2 GB, and 0.4 GB for the prelude's lane beside it. Before, one program at a time took under 1 GB.

## What is not proved

- The step's time on a quiet machine with the repaired compiler.
- That no other leak is there. The search was by reading, and the two orders show only what these programs reach. `NeighbourCompilesJUTest` covers what was found.
- The tried programs of a batch, under both libraries: the runs here named no base.
- A link in the compiling JVM was not tried.

## For the landing

- Ledger rows that end: R-1607, R-1299, R-882, R-1668, and R-1667 with `0003` or the caches' repair.
- FACTS F-354 says that a compile's names depend on what its JVM checked before (R-1667) and on a sibling folder's name (R-1668). Both exceptions end.
- The `fortress-repo` skill's `references/gate.md` gives step 7 "about 30 to 65 minutes", and does not know the lines `COMPILES`, `SLOW`, `JVM-ENDED` and `COMPILER-JVM-FAILED`.
