# What a component publishes of its types' classes, and a run that refuses parts that do not fit

Branch `probe/facts-fields`, cut from `main`'s `edd573470`. Piece 18 of `explorations/reviews/cleanup-batch-candidates-2026-12-24.md`, by the design of `explorations/reviews/component-store-design-2026-12-23/NOTES.md`, "7".

## 1. What the branch brings

1. **A component publishes the headers of its types' classes and the fields of its value objects**, beside its other facts. One class decides the headers. The code generator writes the classes by it, and the publisher publishes by it.
2. **A class file no longer depends on the jars that lie in the cache** (R-1610). For another component's class, the code generator asks what that component publishes. It opens no jar.
3. **`fortress run` refuses parts that do not fit**, before the program's first statement, and names them.
4. **A build empties no cache.** All that `build.xml` did for that is gone.
5. **The components that a program imports are initialized before its `run` again.** On `main` that has been off since `7ab68ae34c` (section 6).

The class files are those of `main`: of the byte oracle's 339 jars, five differ, each by one class more that the class loader stamps, because of point 5 (section 5).

### How a rung takes it

Take the diff from `edd573470` to this branch's head of `ProjectFortress/`, `build.xml` and `explorations/coordinator/tools/seed-worktree.sh` as one patch. The three commits of code are not steps to keep: the second undoes a part of the first.

| File under `ProjectFortress/src/com/sun/fortress/` | What changes |
|---|---|
| `compiler/codegen/TypeClasses.java`, new | decides the headers of the classes of a trait or an object; writes them as a fact; reads them back for another component's code |
| `compiler/FactsPublisher.java` | the groups `class NAME` and `fields NAME` |
| `compiler/codegen/CodeGen.java` | `forObjectDeclPrePass` and `forTraitDecl`: the three `cw.visit` calls take their header from `TypeClasses` |
| `compiler/codegen/ManglingClassWriter.java` | `Others` and `readOthers` in place of `startComponent`, `componentJar`, `OpenJar`, `JARS` and `stampedHeader` |
| `compiler/phases/CodeGenerationPhase.java` | hands the writer the facts of the other components (the file keeps its CRLF line ends) |
| `repository/ComponentFacts.java`, `ComponentCode.java`, `Fingerprint.java` | beside a component's code, `X-<hash>.jar.asked`: the classes that the code names, and the digest of each group of facts; a linked jar keeps the lines of the jar that it was made from |
| `runtimeSystem/ProgramParts.java`, new | finds the parts of a program and judges them |
| `runtimeSystem/NativeWrappers.java`, new | the note beside the wrapper of an imported Java class |
| `repository/ForeignJava.java`, `GraphRepository.java` | write that note; make a component again if its wrappers are another build's |
| `runtimeSystem/MainWrapper.java`, `InstantiatingClassloader.java` | the check before the start; `componentClasses` and `componentJar` leave the class loader |

Tests: `repository/ProgramPartsJUTest` (new; in `testFast`'s misc track for the prelude, and added to `OneLibraryJUTest`), two tests in `compiler/codegen/ComponentFactsJUTest`, and `compiler_tests/NumeralPlaceFilledBeforeRun`.

What the rung must not repeat: the byte oracle, the class check and the run of all `XXX` tests (section 5), if the merge leaves the code generator as it is here.

## 2. How a reader asks

`FortressRepository.facts(reader, api, key)` is the one road, as for the bodies of numeral coercions. The question goes into the name of the reader's code by itself, so another answer gives other code. For a component `Shapes` with

    value object Span(low: ZZ32, high: ZZ32) extends Shape
      middle: ZZ32 = low + high
      ...

the unboxing asks, and gets:

    repository.facts(component.getName(), shapesApi, "fields Span")
      -> (value () (($low CompilerBuiltin.ZZ32) ($high CompilerBuiltin.ZZ32) ($middle CompilerBuiltin.ZZ32)))
    repository.facts(component.getName(), shapesApi, "class Span")
      -> (value $Shape$DefaultTraitMethods ($Shape) ())

`NumeralCoercionFold.parse` turns a term into lists. The language is written down once, at the head of `FactsPublisher`, and that of `class` at the head of `TypeClasses`.

- `fields NAME` is `(value (STATIC-PARAMETER...) (FIELD...))`. A field is `(NAME TYPE)`, or `(NAME TYPE var)` where it is mutable. `NAME` is the class's field name before it is mangled. A type that names the object's first static parameter says `#0`.
- For a number of the library it is `(payload D)`, the JVM type that the class extends. So a reader has one question for `RR64` and for a program's own value object.
- No group means: the type is no value object for the code generator. That is so also for an object that is one only through a value trait, since `CodeGen` marks only the modifier of the object itself. A change of that rule changes `TypeClasses` alone.
- `class NAME` is `(KIND SUPERCLASS (INTERFACE...) (STATIC-PARAMETER...))`, in the JVM's names. A class of the component itself stands without the component, as `$Shape`, so that a component which the linker puts in its place reads the same.

## 3. The check at `run`

The parts of a program are its code, the code of each component whose classes the parts' classes name, and the library's roots. They fit if all of this holds:

- this build of Fortress made them, and for this run's library;
- they saw one text of each api, and one version of each imported Java class, which is also the one that is wrapped now;
- each fact that a part's code was made for is what the other part publishes;
- each component that the code names has code.

A run compares what lies beside the parts. It reads no source and opens no jar. A linked program is judged by the parts that it was linked to, so a later change of a part does not touch it. Code with nothing beside it, made by hand, is not judged.

    $ fortress run CycMain
    The parts of CycMain do not fit together, so it is not run.
      CycMain was compiled for another CycB.fsi than CycB.
      CycA was compiled for another CycB.fsi than CycB.
    To compile what has changed and to link the program again:  fortress link CycMain.fss

It goes to standard error, with exit code 1. The other lines:

    AnyType, CompilerAlgebra, CompilerBuiltin and 1 more were compiled by another build of Fortress than this one.
    FitNumeral was compiled for another coercion to Cell than FitCells has.
    FitNeeds needs FitAbsent, which is not compiled.
    FitBuilds was compiled for the compiler's library, and this run has the other library: unset FORTRESS_LIBRARY.

At most six lines come, then "And N more like these."

### What it costs at each start

| ms, least and median of 15 | wall, prelude | processor, prelude | wall, one library | processor, one library |
|---|---|---|---|---|
| `main` | 236, 308 | 415, 445 | 795, 1442 | 1664, 1784 |
| the branch | 249, 308 | 465, 513 | 987, 1554 | 1846, 2018 |
| the branch without the judging | 225, 318 | 444, 478 | 1060, 1516 | 1831, 2018 |
| the branch, starting as `main` does | 218, 301 | 412, 448 | 1127, 1506 | 1651, 1892 |

The machine and the method are in `evidence/start-time.txt`; the load was 5 to 8, so differences of wall time below 50 ms say nothing. The judging takes about 20 to 35 ms of processor time under the prelude, and nothing that these numbers show in wall time. What the one library's start costs more, about 130 to 180 ms of processor time, is the initialization of the imported components (section 6).

The first version could be felt. Beside the same code started as `main` starts, a run took 130 to 165 ms of processor time more on the prelude, and about 790 ms on the one library, 360 to 420 ms of wall time there. It read the classes of every part's jar to learn what they name. That list now lies beside the code since the compile.

## 4. Decisions

Each was open in the brief or in the design. No decision of the curator covers it, unless one is named.

1. **The headers of the type descriptors, the `$RTTIi` classes, are not published.** A compile asks for them, but no answer changes a class file: with none given, the prelude's 5 jars and the one library's 14, 2,810 classes, came out byte for byte the same.
2. **A missing part is refused, if the code names it.** No program of the tree runs with such a part missing: of the 1,577 `.test` files of the four compiled folders, none runs a program with a component of its folder that it does not link. An api that is imported and not used is no reason for a refusal.
3. **What the message says.** Built: the text of section 3. Others: "fortress run: CycMain and CycB were not compiled for each other (CycB.fsi has changed). Run: fortress link CycMain.fss", one line, which says less where the build has changed; or the same text with the question "Link it now?", which a script cannot answer. The wording is the curator's to change, in `ProgramParts.message`.
4. **An api counts as another one when its text differs**, a comment too. The store names its entries so, and the check compares what the store wrote. A finer comparison belongs in the store.
5. **The wrappers have a note each.** A caches folder has one wrapper for an imported Java class, and each compile that imports the class writes it anew. If a build goes from A to B and back to A, the store still has A's code beside B's wrappers. This was the one thing that stood in the way of `build.xml`, and it was small: a note says which build and which version of the class the wrapper stands for, a compile makes the component again if the note says another, and a run refuses it.
6. **What a run asks lies in one more file beside the code, `.asked`.** The facts lie beside the tree and not beside the code, and a run would have to parse them.
7. **The target `checkCaches` is called `readStamps`**, since that is what is left of it. Its property `sources.unchanged` stays.

### Not taken: should a join find the header of a class that the class loader stamps?

P-200 says that one registry answers every question of two classes' common supertype, and accepts that the verifier then loads more classes. For a name that the class loader stamps from a template, such as `Some⟦ZZ32⟧`, the registry of `main` never answered. `stampedHeader` ran the loader's `Instantiater` over a recorder that has no method visitor, which ended in a `NullPointerException`, and `catch (Exception e)` took it for "no header". Of 1,097 templates in four jars none gave one. So each such join says `java/lang/Object`, and all suites have passed so.

With the headers found, 79 of the oracle's 339 jars differ, in stack-map frames alone; every program of the oracle still passes (`evidence/stamped-headers-oracle.txt`). But the verifier then loads both classes of such a join, 6 classes more in a small program on the prelude and 30 to 42 on the one library. A start takes about 65 ms more on the prelude and about 190 ms on the one library, least wall time of 12, or 170 and 150 ms of processor time.

- **Leave `java/lang/Object`.** The branch does this. It is what `main` does, and the comment in `ManglingClassWriter` now says it. The code that never worked is gone. P-200's sentence needs the exception.
- **Find the headers**, as P-200 says. `evidence/stamped-headers.patch` does it on top of this branch, with a test. Each program starts later.

Work that needs the answer: none now. A code generator that uses two stamped classes' common superclass as a class, not through an interface, would need the second.
Recommendation: leave `java/lang/Object`. The verifier takes it wherever an interface is wanted, no program needs more, and the start is measured, which it was not when P-200 was decided.

## 5. Evidence

**The tests, first over the old code** (`evidence/tests-old-and-new.txt`). Of `ProgramPartsJUTest`, four tests fail over the base build because the program starts, on both libraries. The fifth has no old behaviour to show: there is no note beside a wrapper.

    1) testAnotherInterface: FitUse compiled for the interface before starts: started
       java.lang.NoSuchMethodError: '...FZZ32 FitPart.answer(...FZZ32)'
    2) testWhatTheCodeOfAPartWasKnownFor: FitNumeral compiled for the coercion before exits 0: started 11
    3) testAMissingPart: FitNeeds without its part starts: started / NoClassDefFoundError: FitAbsent
    4) testAnotherBuildAndAnotherLibrary: ... No class FlatString$FlatString for the type FlatString

On the branch: `OK (5 tests)` on the prelude and on the one library. `ComponentFactsJUTest` has 6 tests, with `testAClassFileIsTheSameWhateverJarsAreThere` red over the old code; `ComponentStoreJUTest` 26; `NumeralCoercionFoldJUTest` 10; `NeighbourCompilesJUTest` 14; `ClassLoadFailureJUTest` 3; `StackMapJoinJUTest`, `MethodSizeJUTest` 2 each; `SiblingFolderJUTest` 1: all OK.

**R-1610's script**, `explorations/reviews/disk-caches-2026-12-22/scripts/e6-order.sh` (`evidence/r1610-both-orders.txt`):

    main:    UseShapes, then Shapes:  stack = [ class java/lang/Object ]
             Shapes, then UseShapes:  stack = [ class Shapes$Shape$DefaultTraitMethods ]    DIFFER UseShapes.jar
    branch:  Shapes$Shape$DefaultTraitMethods in both orders                                jars differing 0

**The byte oracle** (`evidence/oracle.txt`), at `821b054d02`: 339 jars, 26,367 classes, 5 jars differ, 52 of 52 flipped bits caught. The library's jars, the programs' and the wrappers are the same byte for byte. The five are the stamped classes of five small atomic programs. Each has one class more, `CompilerAlgebra.Equality⟦CompilerLibrary.GeneratorZZ32⟧`, because the class of `CompilerLibrary` is now initialized in a program that names it and never comes to use it. After that commit only a message of `ProgramParts` and tests changed.

**The class check**, `link-check.sh`, over the oracle's two library folders: "new: none" for both.

**The `XXX` tests**, on the final code but for one test class: all 605 of `compiler_tests` and 33 of `one_library_tests` in one JVM for each library. None passes now, so none is promoted. 72 of them only run a program that another test links; they were run again beside those tests, `OK (125 tests)` and `OK (20 tests)`.

**Programs that tried to break it** (the first two in `evidence/programs/`): two components that import each other, run, then refused after one api changed, then linked and run; an import without use whose component has no code; an empty caches folder (`Hello needs CompilerBuiltin, which is not compiled`, and after `fortress link` it runs); a component that the linker's settings replace, for all importers and for one, and an alias, which print what they print on `main`; a part whose own compile was refused, whose program is refused until the part compiles.

Not run: the whole suites and the gate.

## 6. What I found that others must know

1. **On `main`, `fortress run` has not initialized imported components before `run` since the component store landed (`7ab68ae34c`).** `InstantiatingClassloader.componentJar` asked whether a class's place ends in `X.jar`. The class path resolves the links of `bytecode_cache`, so the place is `X-<hash>.jar`, and only the program itself was found. F-348 was false in this: a numeral's coercion in an imported component printed after the program's first line, and ran outside the root task that F-348 describes, so a coercion that forks could meet the deadlock which that task avoids (read in the code; no run shows the deadlock). Fixed here. `compiler_tests/NumeralPlaceFilledBeforeRun`: old code `started, filled, three`; the branch `filled, started, three` (`evidence/numeral-place-before-run.txt`). `probe/runtime-alone` and `probe/together` carry the faulty line.
2. **The registry never found a stamped class's header** (section 4).
3. A program can be refused although it would run: if a coercion's body in a part changes and the program's code calls it instead of holding its value, the code is the same and the check says "another coercion". The store makes the program's code again in this case too.
4. **A fact `class X` cannot change while the api stays**, since the export check wants the same modifiers, `extends` clause and static parameters in both. So the fact lines that a run compares differ in practice only for coercions and helpers.

### How much the caches grow

| after | `caches` | `caches-one` |
|---|---|---|
| the start, one generation | 43 MB | 74 MB |
| the 1st build with a changed file, libraries made again | 55 MB | 148 MB |
| the 2nd | 69 MB | 221 MB |
| the 3rd | | 296 MB |
| two more | 182 MB, with walk's trees | 296 MB |

The store keeps the four newest entries of a kind for each unit (`StoreSweep.KEPT`), so the one library stops at 296 MB, and the prelude with walk's trees near 180 MB. That is about 360 MB more for each worktree in which someone builds. A test program's component takes about 18 KB for each generation, so the compiled suites add some 50 to 60 MB for each (estimated from 180 entries).

This is much on a disk with a dozen worktrees. What should empty them is `StoreSweep`: of the entries of another build, whose stamp stands in the `compiler` line of the fingerprint, it could keep one and not three. Only a build that comes back byte for byte can use them. That is a change of a few lines, not built.

## 7. Conflicts to expect

Tried with `git merge-tree` against the branches as they were at 04:45 UTC.

- **`probe/runtime-alone` and `probe/together`** move `ManglingClassWriter` to `runtimeSystem/`. Git follows the move. Take this branch's text of the registry; keep their visibility of `recomputeFrames`, `notePending`, `forgetPending` and `startJar`. `ManglingClassWriter.classFile(name, "class")`, which `ClassPlanComparison` calls, is `file(name + ".class")` here: make that one visible. `Others` names nothing of the compiler, and `ProgramParts` and `NativeWrappers` name only what `RunTimeAloneJUTest` allows (read, not run).
- **`MainWrapper`**: `initializeInRootTask` takes the names from its caller. Drop their line with `InstantiatingClassloader.only().componentClasses`, and in the class loader drop `componentClasses` and `componentJar`, which merge without a conflict if left alone there.
- **`probe/native-node` and `probe/together`, `GraphRepository.fingerprint`: a trap.** They add the helpers that a component names without a wrapper. Those belong in the fingerprint and not in the question about wrappers, or no compile finds the component made:

      SortedSet<String> java = javaClasses(node);          // stays: the imported classes, which have wrappers
      for (GraphNode n : restsOn(node)) {
          read.add(sourceName(n) + " " + sourceHash(sourceName(n)));
          if (n instanceof ComponentGraphNode && order() != PhaseOrder.interpreterPhaseOrder)
              for (Map.Entry<org.objectweb.asm.Type, Long> c : foreignJava.helpersNamedIn(sourceFile(sourceName(n))).entrySet())
                  java.add(c.getKey().getInternalName() + " " + c.getValue());
      }

  A run accepts a class without a note, so it needs nothing.
- **`probe/class-plan-switch`, `CodeGen`**: where the class of a trait is begun, take their place for the lines and this branch's header, `classes.ofType()`.
- **`CodeGenerationPhase`**: imports alone.
- **`wip/rung-one-reader-of-names`** rewrites `stampedHeader`. Drop the method.
- **`wip/rung-what-names-a-kept-result`** merges without a conflict, and the merged `build.xml` names `checkCaches` nowhere.

## 8. For the record

### Rows

- **R-1610: close.** Fixed on this branch. Test: `ComponentFactsJUTest.testAClassFileIsTheSameWhateverJarsAreThere`.
- Draft row: | ? | compiled, the class of a component that a program imports was not initialized before `run`: a numeral's coercion in it ran at the component's first use, after the program's first output | FIXED | implementation gap (run time) | silent | `compiler_tests/NumeralPlaceFilledBeforeRun` | probe facts-fields | from `7ab68ae34c` on: the class loader looked for a component's jar by the name `X.jar`, where the class path gives the store's name. |
- Draft row, if the decision of section 4 is to find the headers: | ? | the frames registry answers `java/lang/Object` for each join of two classes that the class loader stamps from templates | NEGATIVE-VERIFIED | implementation gap (codegen) | silent | `explorations/perf-probes/facts-fields/evidence/stamped-headers.patch` | probe facts-fields | sibling: 1477. No program fails by it. |
- R-1477: its fix holds for classes that no template makes. The number classes that it names are such.

### FACTS

- **F-100 is false in its title.** As it stands now: `ant compileAll` leaves the three caches folders as they are. No entry of another build is used: a compile makes its own, and `fortress run` refuses a part that another build made. The folders hold no `implementation.stamp`. `ant cleanCache` deletes them. Its part on `Shell.resetRepository` stays. Evidence: `build.xml`, "The caches and the implementation"; `ProgramPartsJUTest.testAnotherBuildAndAnotherLibrary`. The choice that a later worker would get wrong: to take an old library jar for a sign that the build failed to clean.
- **F-589, "Limits"**: delete "`fortress run` judges nothing ..." and "the class headers of other components ... are in no fingerprint (R-1610)". Now: a run judges what lies beside the parts' code (section 3); a header that the code generator asked for is a `fact` line. Beside `X-<hash>.jar` lies also `X-<hash>.jar.asked`, and beside each wrapper of an imported Java class a `.class.fingerprint`. Still true: a compiler with other classes before the build's on the class path has the build's stamp.
- **F-630**: add the groups `class NAME` and `fields NAME` (section 2), and that the frames registry asks too. Its limit on stack-map frames goes. Limit: a reader learns nothing of a type through the headers of its type descriptors.
- **F-521**: "the bytecode cache's jar of its component" and "for a stamped name, its template's header put through the loader's `Instantiater`" go, and the sentence on R-1610. Now: another component's class by what the component publishes; a stamped class that no writer has begun, `java/lang/Object`.
- **F-537**: the landed registry did not have the stamped names either, not only the fixed rules for tuples and arrows.
- **F-348** holds again. "The class loader finds them by the class names in each component's jar" is now: by the names that lie beside each component's code since its compile (`ProgramParts.classes`). Its cost, measured again: about 30 ms of processor time on the prelude, 130 to 180 ms on the one library.
- **F-354**: the sentence that starts '"Cold" matters for one thing' goes.
- **F-404**: a build that finds `build-one` missing makes the Scala and every entry again; it empties nothing.

### Rules for the skills

- `build-and-caches.md`, "What to make again" and "Building": a build leaves the caches. After an edit of Java or Scala, run `library-build.sh` or `link` as before, since the library's entries are another build's. A run that comes too early says so. The messages `Caches ... kept` and `Caches ... started again, empty` no longer exist; the two bullets that name them change, and so do `tests-running.md` ("that build empties `default_repository/caches`", "If a build started the caches again") and `SKILL.md` ("when the build empties the caches").
- `compiler.md`: a program that `fortress run` refuses with "do not fit together" has a part of another build, library or interface. Link it. If it is refused after a link, that is a defect.
- `ComponentStoreJUTest` is a test of the prelude. With `FORTRESS_LIBRARY=one` it fails, and it puts the prelude's components into `caches-one`; `library-build.sh` repairs the names.
- Before a run of `XXX` tests alone, add the tests that link their programs: 72 of the 638 have the program from another `.test` file with the same `tests=` line.

No sentence of the specification is made false.

## 9. Left open

- The question of section 4, and the wording of the message.
- `StoreSweep` keeps four generations of another build's entries.
- `Shell.resetRepository`: `CompilerJUTest`, `LibraryJUTest` and `OneLibraryJUTest` still empty their caches folder as they start. That is a rule of the tests and not of the build; whether P-211 wants it gone, I did not look into.
- `FactsPublisher` publishes what `CodeGen` treats as a value object today, by the object's own modifier. Section 2 says where a wider rule goes.
