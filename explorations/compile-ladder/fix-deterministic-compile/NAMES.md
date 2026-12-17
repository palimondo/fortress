<!-- The compiled path's class files made independent of what else the JVM compiled and of where the source sits: the desugarer's temporaries numbered per unit, and the three generated names that carried the source's path (instance tables, overloading names, SourceFile); causes, fixes and the comparisons before and after. -->
# Generated names that depended on the JVM's other compiles or on the source's folder (2026-12-17)

Branch `fix-generated-names-determinism`, commits `59ce2c00a3` and `26e87ab7d7` (pushed, not landed), on base `82fbf3a617` (`main`). Worktree `/home/user/fortress-wdet`, seeded from the base build `/home/user/fortress-base42` (`eb1d89df0c`, whose code is the base's: `git diff --stat eb1d89df0c 82fbf3a617 -- ProjectFortress Library build.xml bin` prints nothing). The worktree is clean. Brief: the generated-names review (`explorations/reviews/jvm-name-collisions-2026-12-17/generated-names.md`), findings 3 and 4, and the verifier's finding 4 (SourceFile), which the coordinator added during the work. No test was added, by the curator's decision for a defect with no observable behaviour; the comparisons below are the proof.

## 1. Summary

| Cause | Where | Fix |
|---|---|---|
| The desugarer's temporaries (`unit✎N`, `reduction✎N`, `x✎N`, the assignment temporaries `e b s o v`, the pattern desugarer's `temp✎N` and span serials) were numbered by one static counter over every unit that the JVM desugared, and a closure keeps a captured temporary as a field of its name (`compiler/codegen/VarCodeGen.java:626`). | `nodes_util/DesugarerUtil.java:93-104` at the base | One counter per compilation unit. `PreDisambiguationDesugarer` starts it for each api and component (`DesugarerUtil.beginUnit`). The pattern desugarer in `Disambiguator` and `PreTypeCheckDesugarer` continue it (`resumeUnit`). Each call sits in a `try`/`finally` that returns to the JVM's counter (`endUnit`). Outside these calls, as for walk's own rewriting in `interpreter/rewrite/DesugarerVisitor.java`, the one counter over the JVM remains. |
| A generic top-level function's instance-table field was named after its unambiguous name, the declaration's place. That name holds the file's path: relative to the tree, as `_|Library|FortressLibrary,fss!364!5-28`, and absolute outside it. | `nodes_util/NodeFactory.java:442-455` (`uaName`, `terseSpan`), `compiler/codegen/CodeGen.java:3181`, `compiler/OverloadSet.java:1039`, both through `runtimeSystem/Naming.java` `cacheTableName` | `Naming.cacheTableName` leaves the file's folders out (`Naming.withoutFolders`), giving `\=FortressLibrary\,fss\!364\!5-28✖table`. The declaring site and the reading site both call it, so they still agree. |
| A reference to an overloaded name that admits several of its declarations is rewritten to a name made of their qualified unambiguous names, such as `match{FortressLibrary._|Library|FortressLibrary.fsi:2737:1-47,...}`. The code generator writes it as a method of the component class. Found during this work, in `OneLibraryRunLibraryFunctionValue.jar`, after the first fix. | `compiler/OverloadRewriteVisitor.java:113-124`, `:179-190` | The name goes through `Naming.withoutFolders`, giving `match{FortressLibrary.FortressLibrary.fsi:2737:1-47,...}`. |
| Every class's SourceFile attribute held the source's absolute path (the verifier's finding 4). | `CodeGen.java`, `cw.visitSource(NodeUtil.getSpan(x).begin.getFileName(), null)` at 13 sites | `compiler/codegen/ManglingClassWriter.java` `visitSource` writes the file's base name, as javac does. Every class writer of the code generator goes through it (`CodeGenClassWriter` extends it). |

Eight files changed, about 100 lines. The programs that run are the same: the names change, never what they name. Each name stays unique where it must be. A unit's temporaries come from one counter that runs through all of that unit's desugarings. A table or overloading name keeps the file's name, line and column, and a component's declarations all lie in its own file.

## 2. How the generated names carried what they should not

**The counter.** `DesugarerUtil.gensym`, `gensymId` and `genSerNo` incremented `private static int tempCount`, which was never reset. Each phase runs its desugarer over every unit of an analysis in turn (`compiler/phases/PreDisambiguationDesugarPhase.java`, `DisambiguatePhase.java`, `PreTypeCheckDesugarPhase.java`), and `fortress junit` and the harness analyse many programs in one JVM. So a unit's temporaries started where the previous unit's ended. The tree keeps each name through to the code generator, and a closure stores a captured variable in a field named after it (`VarCodeGen.java:626`). The reduction's body captures the generator desugaring's `unit`, so that number reached the closure's class file.

Why one counter per unit, and not a reset per phase: both pre-desugarers can name generator and assignment temporaries with the same prefixes (`PreDisambiguationDesugaringVisitor.java:256`, `:457`, `:555-594`; `PreTypeCheckDesugaringVisitor.java:165`, `:404`, `:505-544`). A phase also runs over all units before the next phase starts. So a counter reset for each unit in each phase could give one unit two temporaries of one name. The unit's own counter cannot: it is kept across the unit's desugarings, in a map keyed by the unit's kind and name. Each analysis starts from the parsed tree (`repository/GraphRepository.java:735`, `:805`; the parsed cache holds the tree before the phases), so `beginUnit` at the first desugaring finds no temporaries already in the tree.

**The paths.** `NodeFactory.uaName` makes a function's unambiguous name from `terseSpan(span)`: the span's text, with the tree's root replaced by `_` (only inside the tree) and each `/` by `|`. Two consumers write that text into a class file: the instance-table field (`CodeGen.java:3181`, read at `OverloadSet.java:1039`) and a reference's overloading name (`OverloadRewriteVisitor.java:113-124`, `:179-190`). The SourceFile attribute carries a path by another route: all 13 `visitSource` calls in `CodeGen.java` pass the span's absolute file name. I changed the consumers, not `uaName`. About 115 places in the checker, walk and the overloading code read the unambiguous name, and leaving it alone is the smallest change that keeps every program's behaviour.

Reading found no other generated name with a path in it. Closures and `$asif@` classes are named by `Span.toStringWithoutFiles` (`NamingCzar.java:1019`, `CodeGen.java:8725`), generic templates by name and schema, and method tables by the method's name (`CodeGen.java:3862`, `OverloadSet.java:2831`). The two-folder comparison of 26 programs found none either, and neither did a grep of the jars of the one library, of the one-library tests and of the prelude (section 3).

## 3. Before and after

Machine: 4 CPUs, Intel(R) Xeon(R) Processor @ 2.10GHz (cpu family 6, model 207, cpu MHz 2100.000), JDK 25, `FORTRESS_THREADS=1`. The work ran on two boots: 2026-12-16 23:04:01, and 2026-12-17 00:42:10 after a restart of the VM. No timings are claimed. `jarcmp.py` is the comparator in `explorations/reviews/compiler-architecture-review-2026-12-14.md`, "Appendix: the trial script and the comparator, verbatim". It compares entry names and each entry's bytes. My scripts are in the Appendix.

### 3.1 A component alone against in its group (the desugarer's counter)

The review's prelude probe: `TempNames` compiled alone in one JVM, and after `OtherReduction` in one JVM (`fortress junit OtherReduction.test TempNames.test`), each against a fresh copy of the tree's prelude caches (`temps.sh`).

```
before (base code):
alone temporaries: unit✎2
group temporaries: unit✎4
DIFFER TempNames.jar: 4 entries (4 classes), 1 differ, 0 in one only
   differs: TempNames$\=fn@6\!17-23.class
after (26e87ab7d7's code):
alone temporaries: unit✎2
group temporaries: unit✎2
same TempNames.jar: 4 entries (4 classes), 0 differ, 0 in one only
```

The one library: `Library/String.fss` compiled alone with `FORTRESS_LIBRARY=one`, in a JVM of its own, against a copy of the group's caches without String's jar and analysed entry (`alone.sh`). It is compared with the jar that `OneLibraryComponents.test`'s group compiled. Before the fix, the group is the base build's `caches-one`, as seeded. After it, the group is `ProjectFortress/test-caches/fast-onelibrary`, as `ant testOneLibrary` filled it on the fixed build.

```
before:
DIFFER String.jar: 73 entries (68 classes), 8 differ, 0 in one only
   A only: unit✎2 ... unit✎14, reduction✎13        B only: unit✎30 ... unit✎42, reduction✎41
after:
same String.jar: 73 entries (68 classes), 0 differ, 0 in one only
```

String compiled alone by the old code and by the new code differs only in the SourceFile of 64 classes (`/home/user/fortress-wdet/Library/String.fss` against `String.fss`). So a component compiled alone keeps the temporaries' numbers that the old code gave it alone. In the fixed group, each library jar's temporaries start at 2:
- `fortress.FortressLibrary`: `unit✎2` to `unit✎26`, `reduction✎17`, `reduction✎19`. These are unchanged, since it is the first component with temporaries.
- `String`: `unit✎2` to `unit✎14`, `reduction✎13`. They were `unit✎30` to `unit✎42`.
- `List`: `unit✎2` to `unit✎8`. They were `✎44` to `✎50`.
- `Stream` and `FlatString`: `unit✎2`.

### 3.2 One source compiled from two folders (the paths)

The same programs, compiled as one group in one JVM from a folder inside the tree (`tmp/det/<label>/srcA`) and from a folder outside it (the scratchpad), each against its own copy of the prelude caches (`fold.sh`). There are 26 programs:
- the review's `GenericTable.fss` and `TempNames.fss`;
- `OverloadValue.fss` (Appendix), added after the overloading name was found;
- 23 compiled tests of `compiler_tests/`, picked from those that run and import nothing. They cover generators and reductions, generics, atomics, local functions and typecase.

```
before (base code, 25 programs, without OverloadValue):
DIFFER GenericTable.jar: 5 entries (3 classes), 1 differ, 0 in one only
... every one of the 25 jars DIFFER
TOTAL jars 25, entries 566, classes 445, jars differing 25
   the two kinds of difference (cpdiff.py over the 393 differing classes): the SourceFile path, and the table fields
   A only: \=_|tmp|det|before|srcA|ComprisesMeetGenericTrait\,fss\!12\!3-21✖table
   B only: \=|tmp|claude-0|s|942566632896|scratchpad|det|before|srcB|ComprisesMeetGenericTrait\,fss\!12\!3-21✖table
after (26e87ab7d7's code, 26 programs):
same GenericTable.jar: 5 entries (3 classes), 0 differ, 0 in one only
same OverloadValue.jar: 1 entries (1 classes), 0 differ, 0 in one only
... every one of the 26 jars same
TOTAL jars 26, entries 567, classes 446, jars differing 0
```

`OverloadValue` before the fix, compiled by the base build through `old-fortress.sh` from two folders:

```
differs OverloadValue.class
   A only: \=h{|home|user|fortress-wdet|tmp|det|ov-before|srcA|OverloadValue\,fss\!4\!1-31,...
   B only: \=h{|tmp|claude-0|s|942566632896|scratchpad|det|ov-before|srcB|OverloadValue\,fss\!4\!1-31,...
```

After the fix, its method is `h{OverloadValue\,fss\!4\!1-31,OverloadValue\,fss\!5\!1-27,OverloadValue\,fss\!6\!1-38}`. The programs print the same before and after: `GenericTable` prints `4` and `a`, `TempNames` `85`, and `OverloadValue` `zz32`.

No jar names a folder any more. A grep for the worktree's path, `_|Library`, `_|ProjectFortress` and `|tmp|` finds nothing in the prelude's five jars or in the 126 jars that `ant testOneLibrary` wrote (the fourteen library components and the one-library tests). Before the second commit, `OneLibraryRunLibraryFunctionValue.jar` held three names with `_|Library|` in them, `match{...}`, `strToInt{...}` and `println{...}`. That is how the overloading name was found.

### 3.3 The library's jars, old code against new: only the names changed

`normcmp2.py` (Appendix) rewrites each class file's constant pool before it compares the jars entry by entry. It turns an absolute `.fss` or `.fsi` path into its base name, removes the folders of a place in a mangled name, and replaces every temporary's number with `#`.

```
$ python3 -I normcmp2.py <base build>/default_repository/caches-one/bytecode_cache group-after2/bytecode_cache <the fourteen jars>
fortress.FortressLibrary.jar: 2539 entries; raw: 1109 differ or in one only; normalized: 0 differ or in one only
RangeInternals.jar: 291 entries; raw: 261 differ or in one only; normalized: 0 differ or in one only
String.jar: 73 entries; raw: 64 differ or in one only; normalized: 0 differ or in one only
... the other eleven: normalized 0
jars differing after normalizing: 0
$ python3 -I normcmp2.py <base build>/default_repository/caches/bytecode_cache default_repository/caches/bytecode_cache <the prelude's five jars>
fortress.CompilerBuiltin.jar: 305 entries; raw: 198 differ or in one only; normalized: 0 differ or in one only
... jars differing after normalizing: 0
```

So the fix changed nothing in the library's classes except these three kinds of name.

## 4. Tests run

The desugarers belong to a phase that both paths run, so the skill asks for `ant testQuick`, `ant testSystem` and the demo driver. For the code generator's edit, it asks only for the change's own tests, and there are none, by the curator's decision.

All three ran on `26e87ab7d7`'s code, after the last edit of code, in the worktree, after the VM restarted (the first `ant testQuick` was killed by the restart, and its partial run counts for nothing).

```
$ ant testQuick                              # compiler, othercompiler and library tracks
    [junit] Tests run: 86, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 199.519 sec
    [junit] Tests run: 263, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 303.412 sec
    [junit] Tests run: 2114, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 1,139.867 sec
BUILD SUCCESSFUL
Total time: 19 minutes 13 seconds
$ ant testSystem                             # four shards
    [junit] Tests run: 258, Failures: 0, Errors: 0, Skipped: 0
    [junit] Tests run: 264, Failures: 0, Errors: 0, Skipped: 0
    [junit] Tests run: 263, Failures: 0, Errors: 0, Skipped: 0
    [junit] Tests run: 263, Failures: 0, Errors: 0, Skipped: 0
BUILD SUCCESSFUL
Total time: 9 minutes 18 seconds
$ bash tmp/run-demos.sh tmp/demos            # the demo driver of rung-team-demos/REPORT.md, section 13
demos: 52 run, 52 reached their end
```

Beyond what the skill asks: `ant testOneLibrary` on the same code passed, `Tests run: 243, Failures: 0, Errors: 0, Skipped: 0`, `BUILD SUCCESSFUL`, `Total time: 9 minutes 36 seconds`. It filled the group's jars for section 3.1. Its run tests link the fourteen library jars with the new table and overloading names, so each name's declaring site and reading site agree. The 890 jars that `testQuick`'s tracks compiled into `ProjectFortress/test-caches` name no folder either (the grep of section 3.2). Not run: the four-thread atomic runs, which `compiler.md` asks for only near transactions, top-level mutable state or the class loader's first load, none of which this change touches.

## Defects

- The desugarer's counter over the JVM (the review's finding 3): fixed by `59ce2c00a3`. The review filed no ledger row, and none was added, since the defect is fixed.
- Instance-table names that held the source's path (the review's finding 4): fixed by `59ce2c00a3`, with the pattern made general in `26e87ab7d7`. No row.
- SourceFile with the absolute path (the verifier's finding 4): fixed by `59ce2c00a3`. No row.
- New: the overloading name of a reference that admits several declarations held the declarations' file paths (`OverloadRewriteVisitor.java:113-124`, `:179-190`). It shows in `OneLibraryRunLibraryFunctionValue.jar`, and in `OverloadValue.fss` compiled from two folders. Fixed by `26e87ab7d7`. No row.
- Read in the code and not fixed; no run shows them:
  - `CodeGen.java:1395-1403`: `PLACE_ORDER` compares the candidates' absolute file names. So where a program's declaration ties with the library's, a bridge or finder ordered by place can follow where the program sits on disk (F-354 already names this). I did not change it: the order decides which declaration a bridge runs when two candidates tie, so changing it could change a program's behaviour (Decisions).
  - `syntax_abstractions/rats/RatsUtil.java:156`: `freshid` is one static counter over the JVM for the hygienic names of DSL template expansions (`syntax_abstractions/phases/Transform.java:109-117`). A program that imports a grammar can carry these names into its class files, numbered by whatever the JVM expanded before.
  - `nodes_util/Span.java:146-147`: `toStringWithoutFiles` prints the file names when a span's begin and end files differ, so a closure's class name (`NamingCzar.java:1019`) for such a span would hold paths. No such span was found.
  - Walk's own rewriting (`interpreter/rewrite/DesugarerVisitor.java:1580-1611`) still numbers `t1✎N`, `t2✎N` and `outcome✎N` by the JVM's counter. These names never reach a class file.

## Sentences of the specification made false

None: the specification says nothing about generated names or class files.

## Decisions

- **A counter per compilation unit, kept across the unit's desugarings.** The alternatives were:
  - (a) reset the static counter for each unit in the first desugaring only;
  - (b) reset it for each unit in every desugaring;
  - (c) one counter per unit, held in a map, started at the first desugaring and continued in the later ones.

  (a) fails because the phases interleave units, so a unit's later desugaring would continue another unit's count and could repeat one of its own names. (b) could repeat a name between the two pre-desugarers, which share prefixes. I chose (c), the per-unit counter that R-1488's fix chose for task classes (F-354), and kept the JVM's counter for walk's rewriting, which runs outside a unit's phases. No decision of the curator covers this; the brief asked for the smallest fix.
- **The folders are removed where a name is written, not in `NodeFactory.uaName`.** Changing `uaName` would change every unambiguous name that the checker, walk and the error messages read. Changing the two consumers that write such a name into a class file (`Naming.cacheTableName`, `OverloadRewriteVisitor`) changes only the class files and walk's internal name for an overloading.
- **The file's base name, not the component's name.** The brief says "depend on the component, not the folder". A component's file is named after the component, and the base name keeps the `.fss` or `.fsi` extension, which tells an api's declaration from its component's.
- **PLACE_ORDER is left as it is**, and reported above: unlike a name, it decides which of two tied declarations a bridge runs.

## Points to report

- Each cause and the comparison that shows it: section 3.1 (alone against in its group, on the prelude and on the one library), 3.2 (two folders) and 3.3 (old code against new, where only the names differ).
- The checks that the skill asks for the edited files: section 4.

## For FACTS

F-354 needs rewriting once the branch lands. It does not say that a component's class files are independent of the other compiles in its JVM (beyond task classes) and of where its source sits, and its evidence does not cover the desugarer's temporaries. Below is a draft of its corrected text, the whole entry; the parts not about this fix are unchanged.

- F-354 **Two cold compiles of one source by one build of the compiler give the same class files, whatever else their JVMs compiled and wherever the source sits, and two runs of one compiled program stamp the same classes.** Two exceptions measured earlier are fixed. In the checker (R-1487): the checker wrote an overloaded function value's intersection type with its arrows in the order of the reference's overloadings, which the disambiguator takes from the component's index in identity-hash order, so `compiler_tests/XXXOverloadedFnValueCaptured.fss`'s captured `f` was `Intersection⟦Arrow⟦Any,ZZ32⟧,Arrow⟦ZZ32,ZZ32⟧⟧` or the reverse, in the component class's cast and the closure's constructor descriptor; the site is the checker's typing of a reference to an overloaded name, in `scala_src/typechecker/impls/Functionals.scala` (`declaredBefore`), not `STypeEnv`, and it lists the arrows of the reference's type, and of its overloading type and schema, which the code generator names a reference with written static arguments by, in the order of their declarations: the file's name without its folder, line, column, then the printed arrow (observed in runs before and after, under the default hashes, `-XX:hashCode=0` and `=3`; the reference's own overloadings, which calls read, and `STypeEnv`'s binding of the name keep identity order, read in the code, and no run shows bytes that depend on them). In the code generator (R-1488): it numbers a component's task classes within the component, `<component>$task<N>` from 0 in the order in which it meets them (`NamingCzar.gensymTaskName(String, int[])`, `CodeGen.taskClasses`), so a component's jar does not depend on what else its JVM compiled: `RangeInternals` compiled alone and inside `OneLibraryComponents.test` gave the same jar, and the fourteen jars of that group equalled the old code's after their task classes were renumbered (observed in runs at `09abfe223b`'s code); no prelude component, compiled test or other group was compared. The desugarer numbers its temporaries (`unit✎N`, `reduction✎N`, `x✎N`, the assignment and pattern temporaries), which a closure keeps as field names (`compiler/codegen/VarCodeGen.java:626`), by a counter of the compilation unit that its first desugaring starts and its later ones continue (`nodes_util/DesugarerUtil.java`, `beginUnit`, `resumeUnit`, `endUnit`; walk's own rewriting keeps one counter over the JVM, whose names reach no class file), so `Library/String.fss` compiled alone gives the jar that `OneLibraryComponents.test` gives, and `TempNames` alone the jar it gives after another component in one JVM. No generated name holds a folder: each class's SourceFile attribute is the source's base name, as javac's (`compiler/codegen/ManglingClassWriter.java`, `visitSource`), and a generic function's instance-table field and the method of a reference that admits several overloads are named by places whose files keep their names and lose their folders (`runtimeSystem/Naming.java`, `withoutFolders`, called by `cacheTableName` and `compiler/OverloadRewriteVisitor.java`), so 26 programs compiled as one group from a folder inside the tree and one outside gave the same jars, and no jar of the prelude, the one library or the one-library tests names a folder; the fourteen one-library jars and the prelude's five equal the old code's once SourceFile paths, place folders and temporaries' numbers are normalized (observed in runs at `26e87ab7d7`'s code). The choice a later worker would get wrong: a name made from a declaration's place goes through `Naming.withoutFolders`, and a desugarer's counter is the unit's, never the JVM's. The choice a later worker would get wrong: a new generated-class counter must be per component, shared by the component's `CodeGen`s as `genericNumeralPlaces` is, never a static. Elsewhere this holds under the default identity hashes, `-XX:hashCode=0` and `-XX:hashCode=3`: where two members of an overload set share a JVM signature, the dispatch method dispatches over the less specific member's set of members, which holds the other's, so the four `RangeInternals` classes whose `narrowToRange` dispatch varied (R-1484) all take the 21-`instanceof` form with its two redundant arms; the code generator writes a dispatch method's tests, a trait's forwarders and a component class's closure-table fields in one order (`compiler/codegen/DispatchOrderJUTest`, `ForwarderOrderJUTest`, `ClosureTableOrderJUTest`: by name, then line and column), a type's narrowing bridges within a name and a generic call's finder where two declarations give its schema by place, and a dispatch method's inference of a static parameter by the parameters' order (`NarrowingBridgeOrderJUTest`, `GenericFinderOrderJUTest`, `DispatchInferenceOrderJUTest`). Before these orders were fixed (R-996), the prelude's jars of two builds of different code differed in 32 of 590 classes (probe Y); since the fix, no run has compared two builds, so the tests, not a comparison of jars, are the check that a change of the compiler left the compiled code as it was. The choice a later worker would get wrong: a loop over a set of `Functional`s, of triples holding them or of `TypeStructure`s iterates in identity-hash order; sort it before it writes bytes. The place order compares absolute file names (`PLACE_ORDER`, `compiler/codegen/CodeGen.java:1369-1377`), so where a program's declaration meets the library's, the bridges and finders ordered by place follow where the program sits on disk: read in the code, and no run shows it. Two closure-table declarations of one name, line and column keep the order of the sets that hold them; only an orphaned functional method, cloned from another file's trait for an `opr` parameter, could make such a pair: read in the code, and no run shows it. A dispatch method tests two arms that neither is more specific than the other in one order, by `OverloadSet.split`'s comparator (`ARM_ORDER`: the name, the static parameters with their bounds, the return type, the line and column, the file's name), so where the checker accepts a pair that breaks the rules of overloading, as R-918's, the method that runs does not vary between builds (read in the code). Evidence: measured once, two cold compiles by the build of `5b42143876`, one under each hash mode, of the prelude's `CompilerBuiltin` (241 classes) and of the one library's fourteen components (2,194 classes), with no class differing. The comparison is by jar entry, never by jar file: `runtimeSystem/ByteCodeWriter.java:33` makes each `JarEntry` that takes the current time when written, so two equal compiles give jar files whose raw bytes differ (`cmp` reports them different); the review's comparator `jarcmp.py` (its appendix) compares each jar's set of entry names and each entry's bytes, and catches one flipped bit in one class. The loader's output is reproducible too: two runs of `CC64MandelbrotStored` at `FORTRESS_THREADS=1` with `-Dfortress.bytecodes.expanded.directory` wrote equal `expanded.jar`s, 894 stamped classes, and the JVM's verifier fell back for the same seven classes in each, those of F-521; the 894 counts seven classes that only the fall-back verifier loads, so with its fix the program stamps 887 (F-536, the class under construction). Together these are the oracle that a behaviour-preserving change of the compiler changed no class: same entries before and after, for the cold compiles, the native wrappers and the stamped classes, with the same fall-back list. Limits of that trial: one trial at `6c7b36080f` on the base build `b8fccfd90d`, one build run twice, JDK 25, a loaded machine; cold were `AnyType`, `CompilerBuiltin` (242 classes), the 16 prelude native wrappers and the program's own jar (64 classes); the one library's fourteen jars were copied, not compiled, so they prove nothing there; the frames probe then compiled the fourteen cold, twice by the base build of `b8fccfd90d`, one run under each hash mode, and outside R-1484's classes no class differed (`perf-probes/frames-probe/REPORT.md`, sections 3.4 and 7); no other program's stamped classes, and no run at more than one thread. After R-1484's fix, by the build of `6445e57a9b`'s code, which `808c6ef236` landed unchanged: `RangeInternals` (271 classes) compiled under the default hashes, `-XX:hashCode=0` and `=3`, `FortressLibrary` (1,575) and `CompilerBuiltin` (241) under the default and `=3`, and 53 jars of `compiler_tests` (1,109 classes) under the default and `=3`, each component alone in its own JVM, gave the same classes in each mode, but for `XXXOverloadedFnValueCaptured`'s. Detail: the desugarer's temporaries and the names without folders, their causes, fixes and comparisons, `compile-ladder/fix-deterministic-compile/NAMES.md`, "3. Before and after"; the task classes' cause, fix and comparison, `compile-ladder/fix-deterministic-compile/TASKS.md`, "3. Before and after", and `compile-ladder/fix-deterministic-compile/TASKS-SKEPTIC.md`, "3. Is it correct?"; R-1484's cause, fix and the comparisons before and after, `compile-ladder/fix-deterministic-compile/REPORT.md`, "6. Before and after (step 3)", and `compile-ladder/fix-deterministic-compile/SKEPTIC.md`, "3. Correctness"; the two exceptions, the same REPORT, "5. Findings beside the fix"; the checker's exception's cause, fix and comparisons, `compile-ladder/fix-deterministic-compile/CHECKER.md`, "5. Before and after", and `compile-ladder/fix-deterministic-compile/CHECKER-SKEPTIC.md`, "4. Correctness"; `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "4. R-996's measure, before and after"; the two builds' jars, `compile-ladder/plan-31/probes/probe-y.md`, "6. A finding beside the question: the prelude's jars change with any change of the compiler"; the reading, `reviews/batch-39c-review.md`, "R-996 at the curator's word, judged"; the closure-table order and its tie, `compile-ladder/rung-compiled-generic-functional/SKEPTIC.md`, "Findings"; the oracle and its trial, `reviews/compiler-architecture-review-2026-12-14.md`, "3.3 The result".

## Commands

- `temps.sh <label>`, `fold.sh <label>` and `alone.sh <label> <Name> <source> <caches>`: Appendix.
- The temporaries in a jar: `unzip -p <jar> | grep -a -o '[A-Za-z_]*✎[0-9]*' | sort -u`.
- The folders in a jar: `unzip -p <jar> | grep -a -c '<tree path>\|_|Library\|_|ProjectFortress\||tmp|'`.
- `cpdiff.py JAR_A JAR_B`: for each class whose bytes differ, the constant-pool strings found on only one side (Appendix).

## Rules for the skills

- Two earlier rules stop holding once this branch lands: `TASKS.md`'s "Compare class files only between compiles of the same tree path", and the review's "A byte comparison of compiled output compiles both sides in the same group of components in one JVM". A component compiled alone, in another group or from another folder then gives the same class files. In newly built jars, the seeding script's rewriting of paths (`seed-worktree.sh`, "jars: 1946 constants rewritten") then finds nothing to rewrite.

## Questions for the curator

None.

## Appendix: the scripts

`temps.sh`:

```bash
#!/bin/bash
# temps.sh <label> : TempNames compiled alone, and after OtherReduction in one JVM, each against its own copy of the
# tree's prelude caches, from one folder; compare TempNames's jar, and print its temporaries.
set -u
W=/home/user/fortress-wdet; L=$1; D=$W/tmp/det/$L
P=$W/explorations/reviews/jvm-name-collisions-2026-12-17/probes/generated-names
rm -rf $D; mkdir -p $D/src
cp $P/TempNames.fss $P/TempNames.test $P/OtherReduction.fss $P/OtherReduction.test $D/src/
for side in alone group; do
  rm -rf $D/caches-$side; cp -a $W/default_repository/caches $D/caches-$side
  if [ $side = alone ]; then T="TempNames.test"; else T="OtherReduction.test TempNames.test"; fi
  ( cd $D/src && FORTRESS_CACHES=$D/caches-$side $W/bin/fortress junit $T ) > $D/junit-$side.txt 2>&1
  echo "$side exit=$? $(grep -a '^OK (\|^Tests run' $D/junit-$side.txt)"
  mkdir -p $D/jar-$side; cp $D/caches-$side/bytecode_cache/TempNames.jar $D/jar-$side/
  echo "$side temporaries: $(unzip -p $D/jar-$side/TempNames.jar | grep -a -o '[A-Za-z_]*✎[0-9]*' | sort -u | tr '\n' ' ')"
done
python3 -I $W/tmp/det/jarcmp.py $D/jar-alone $D/jar-group
```

`fold.sh` (`pick.txt` lists the 23 tests: AtomicNestedReadsKeptCompiled AtomicOwnWriteNestedCompiled CallerParamTwoBoundsClosedTrait CastBindRungG CoercionGenericFnCompiledRungC Compiled11 Compiled16 ComprisesMeetGenericTrait ConditionalReductionCompiled DispatchSwappedArmRungG DispatchZZ32ArmRungG ExtendsClauseSizeArithCompiled FirstLoadThreadsRungG InferBigOperatorSelfBound LabelExitCompiled LocalFunctionCaptureCompiled MutableTopLevelVarInLoop NatRtCaseGen NatRtClosure SumSignAccumulatorCompiled TreapAndTest VarFieldCapturedCompiled WhereBoundTraitMethodCompiled):

```bash
#!/bin/bash
# fold.sh <label> : compile the same sources, as one group in one JVM, from a folder inside the tree (A)
# and from one outside it (B), each against its own copy of the tree's prelude caches; compare the jars.
set -u
W=/home/user/fortress-wdet; L=$1
D=$W/tmp/det/$L; OUT=/tmp/claude-0/s/942566632896/scratchpad/det/$L
rm -rf $D $OUT; mkdir -p $D $OUT
P=$W/explorations/reviews/jvm-name-collisions-2026-12-17/probes/generated-names
for side in A B; do
  if [ $side = A ]; then S=$D/srcA; else S=$OUT/srcB; fi
  mkdir -p $S
  cp $P/GenericTable.fss $P/TempNames.fss $W/tmp/det/OverloadValue.fss $S/
  for t in $(cat $W/tmp/det/pick.txt); do cp $W/ProjectFortress/compiler_tests/$t.fss $S/; done
  for f in $S/*.fss; do b=$(basename $f .fss); printf 'tests=%s\ncompile\n' $b > $S/$b.test; done
  rm -rf $D/caches$side; cp -a $W/default_repository/caches $D/caches$side
  ( cd $S && FORTRESS_CACHES=$D/caches$side $W/bin/fortress junit $(ls *.test) ) > $D/junit$side.txt 2>&1
  echo "side $side exit=$? $(grep -a '^OK (\|^Tests run' $D/junit$side.txt)"
  mkdir -p $D/jars$side
  for f in $S/*.fss; do b=$(basename $f .fss); cp $D/caches$side/bytecode_cache/$b.jar $D/jars$side/ 2>/dev/null; done
done
python3 -I $W/tmp/det/jarcmp.py $D/jarsA $D/jarsB | grep -v '^   '
```

`alone.sh`:

```bash
#!/bin/bash
# alone.sh <label> <Name> <source, from ProjectFortress/> <caches to copy> : compile one component of the one
# library alone, cold for it, in a JVM of its own, against a copy of a caches folder without its jar and analysed entry.
set -u
W=/home/user/fortress-wdet; L=$1; N=$2; SRC=$3; C=$4
P=$W/tmp/det/$L/caches
rm -rf $W/tmp/det/$L; mkdir -p $W/tmp/det/$L; cp -a $C $P
rm -f $P/bytecode_cache/$N.jar $P/analyzed_cache/$N-*.tfs
cd $W/ProjectFortress && FORTRESS_CACHES=$P FORTRESS_LIBRARY=one ../bin/fortress compile $SRC
echo "compile exit=$?"
mkdir -p $W/tmp/det/$L/jar && cp $P/bytecode_cache/$N.jar $W/tmp/det/$L/jar/
```

`OverloadValue.fss`:

```
export Executable

(* An overloaded function passed where an arrow type admits two of its declarations: the overload rewrite names the pair. *)
h(x: Object): String = "object"
h(x: ZZ32): String = "zz32"
h(x: String, y: String): String = x y

say(g: ZZ32 -> String, n: ZZ32): () = println(g(n))

run(): () = say(h, 3)
```

`cpdiff.py`:

```python
#!/usr/bin/env python3
# cpdiff.py JAR_A JAR_B : for each class entry whose bytes differ, print the CONSTANT_Utf8 strings in one side only.
import sys, zipfile
def utf8s(b):
    n = int.from_bytes(b[8:10], 'big'); i = 10; k = 1; out = []
    while k < n:
        t = b[i]
        if t == 1:
            L = int.from_bytes(b[i+1:i+3], 'big'); out.append(b[i+3:i+3+L].decode('utf-8', 'replace')); i += 3 + L
        else:
            i += {3:5,4:5,5:9,6:9,7:3,8:3,16:3,19:3,20:3,9:5,10:5,11:5,12:5,17:5,18:5,15:4}[t]
        k += 2 if t in (5, 6) else 1
    return out
za, zb = zipfile.ZipFile(sys.argv[1]), zipfile.ZipFile(sys.argv[2])
na, nb = set(za.namelist()), set(zb.namelist())
for n in sorted(na ^ nb): print('only in', 'A' if n in na else 'B', n)
for n in sorted(na & nb):
    a, b = za.read(n), zb.read(n)
    if a == b: continue
    if not n.endswith('.class'): print('differs (not a class)', n); continue
    ua, ub = utf8s(a), utf8s(b)
    sa, sb = set(ua), set(ub)
    print('differs', n)
    for s in sorted(sa - sb)[:6]: print('   A only:', s[:160])
    for s in sorted(sb - sa)[:6]: print('   B only:', s[:160])
    if sa == sb: print('   same Utf8 set; order or code differs')
```

`normcmp2.py`:

```python
#!/usr/bin/env python3
# normcmp2.py DIR_A DIR_B JAR... : compare the named jars entry by entry after rewriting, in each class file's
# CONSTANT_Utf8 entries (constant pool parsed and rewritten) and entry names: an absolute .fss/.fsi path to its
# base name (SourceFile); the folders of a place in a mangled name (_|Library|X\,fss\! -> X\,fss\!); and every
# desugarer temporary's number (unit✎12 -> unit✎#). Prints per jar the raw and the normalized differences.
import sys, re, zipfile, hashlib
PATH = re.compile(rb'^/.*/([^/]+\.fs[si])$')
FOLD = re.compile(rb'_?\|(?:[^|{},]*\|)*(?=[^|{},]*\\,fs[si]\\!)')
TEMP = re.compile('✎[0-9]+'.encode())
def n(s):
    s = PATH.sub(rb'\1', s); s = FOLD.sub(b'', s); return TEMP.sub('✎#'.encode(), s)
def cls(b):
    out = bytearray(b[:10]); cnt = int.from_bytes(b[8:10], 'big'); i = 10; k = 1
    while k < cnt:
        t = b[i]
        if t == 1:
            L = int.from_bytes(b[i+1:i+3], 'big'); s = n(b[i+3:i+3+L]); out += bytes([1]) + len(s).to_bytes(2, 'big') + s; i += 3 + L
        else:
            w = {3:5,4:5,5:9,6:9,7:3,8:3,16:3,19:3,20:3,9:5,10:5,11:5,12:5,17:5,18:5,15:4}[t]; out += b[i:i+w]; i += w
        k += 2 if t in (5, 6) else 1
    return bytes(out + b[i:])
a, b = sys.argv[1], sys.argv[2]; bad = 0
for j in sys.argv[3:]:
    za, zb = zipfile.ZipFile(f'{a}/{j}'), zipfile.ZipFile(f'{b}/{j}')
    ra = {e: za.read(e) for e in za.namelist()}; rb = {e: zb.read(e) for e in zb.namelist()}
    raw = sum(1 for e in set(ra) | set(rb) if ra.get(e) != rb.get(e))
    na = {n(e.encode()): hashlib.sha256(cls(v) if e.endswith('.class') else n(v)).hexdigest() for e, v in ra.items()}
    nb = {n(e.encode()): hashlib.sha256(cls(v) if e.endswith('.class') else n(v)).hexdigest() for e, v in rb.items()}
    d = [e for e in set(na) | set(nb) if na.get(e) != nb.get(e)]
    print(f'{j}: {len(ra)} entries; raw: {raw} differ or in one only; normalized: {len(d)} differ or in one only')
    for e in sorted(d)[:5]: print('   ', e.decode('utf-8', 'replace')[:150])
    bad += len(d) > 0
print('jars differing after normalizing:', bad)
```
