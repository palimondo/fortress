<!-- The skeptic's review of fix-generated-names-determinism (NAMES.md): it passes the curator's three criteria after one fix, the template binders' counter of the DSL expansion, which the review found reaching class files; the merge with main, the three sites read in the code decided by runs, and the suites on the merged code. -->
# Generated names without the JVM's other compiles or the source's folder: the skeptic's review (2026-12-17)

Branch `fix-generated-names-determinism`: the worker's `59ce2c00a3` and `26e87ab7d7` on base `82fbf3a617`; my merge of `main` (`f3eba2c99f`), `2e4fc64f27`, with no conflict; my fix, `a0655dde47`. Worktree `/home/user/fortress-wdet`. Report under review: `NAMES.md` beside this file. Machine: 4 CPUs, JDK 25, `FORTRESS_THREADS=1` for the probes; nothing else ran. No test was added, by the curator's decision for a defect with no observable behaviour: the comparisons are the proof.

**Verdict: passes, after one fix of mine (section 4.1).** On the merged code with that fix, `ant testOneLibrary`, `ant testSystem` and `ant testQuick` pass (section 5).

## 1. Could it slow the compiler needlessly?

No. The costs, read in the code, none measured:

- The desugarer: one `HashMap` put or get per compilation unit and desugaring (three per component), and an array read in place of a static field at each temporary (`nodes_util/DesugarerUtil.java`).
- `Naming.withoutFolders`: one precompiled regular expression over each generic function's or method's instance-table name (`Naming.cacheTableName`) and over each overloading name that `OverloadRewriteVisitor` makes: a few hundred short strings for the whole one library.
- `ManglingClassWriter.visitSource`: one `java.io.File(...).getName()` per class written.
- My fix (`Transform.java`): an array increment in place of a static method call; no cost.

The run time is untouched: the names change, never what they name or how a class is loaded.

## 2. Is it the smallest change that does the job?

Yes. Each part is the least that its cause needs:

- The per-unit counter has to survive the phases' interleaving (each phase runs over every unit before the next), so a counter per unit kept between desugarings is needed; a reset per unit or per phase would repeat names (`NAMES.md`, "Decisions", (a) and (b)). A map of `int[1]` and three calls, each in a `try`/`finally`, is that and no more. `resumeUnit`'s fallback for a unit not begun is one line of defence, not a feature.
- The folders are cut at the two consumers that write a place into a class file, not in `NodeFactory.uaName`, which about 115 readers, error messages among them, take as it is.
- SourceFile: one line in the class writer every class goes through.

Nothing is over-built: no new classes, no options, no caches.

## 3. Is it correct?

Yes. The evidence, beyond the worker's (`NAMES.md`, sections 3 and 4):

- **The merge.** `main` moved by R-1485's checker fix (`f3777331a8`: `scala_src/typechecker/OverloadingChecker.scala` and compiler tests) and records. No file is shared with the branch; `git merge main` made `2e4fc64f27` with no conflict, and the suites of section 5 ran on the merged code.
- **No program behaves differently.** Every changed name is written and read by the same code: the instance table by `CodeGen.java:3181` and `OverloadSet.java:1039`, both through `cacheTableName`; the overloading name by `OverloadRewriteVisitor` alone, for its reference and for its declaration (`OverloadRewriter.java:74-75`), on both paths. SourceFile is read by nothing in the tree: the users of `StackTraceElement` print frames or match a class and a method name (`FileTests.java:886`), and none maps a frame to its file. The suites pass (section 5), and the programs print what they printed (`NAMES.md`, 3.2).
- **Temporaries stay distinct where they must.** Within a unit, one counter runs through its three desugarings (`PreDisambiguationDesugarer` begins it; `Disambiguator`'s pattern desugarer and `PreTypeCheckDesugarer` resume it), and every caller of `gensym`, `gensymId` and `genSerNo` runs inside one of these windows: the two pre-desugaring visitors and `PatternMatchingDesugarer` are constructed only there (a grep of their constructors). Outside the windows only walk's `DesugarerVisitor` names temporaries, with the prefixes `t1`, `t2` and `outcome`, which no unit counter uses, so the JVM's counter and a unit's cannot give one name twice. Across units, two units' temporaries could already share a number before the fix, since components compiled or cached in different JVMs each started near 1; and an api carries none: the 28 api entries (`.tfi`) of the one-library group's analysed cache hold no `✎` name, where `FortressLibrary`'s component entry holds 54 occurrences. No phase runs units concurrently (no executor or thread in `compiler/phases/`, `repository/` or `Shell.java`), so the swapped static is safe.
- **Places stay distinct where they must.** `withoutFolders` keeps the file's base name with its extension, the line and the columns, and in an overloading name the api that qualifies each member. A component class's instance tables are its own top-level declarations, all in the component's file, whose base name is the component's; two apis or components of one name cannot meet in one program. The pattern cannot reach across an overloading name's `{`, `,` or `}`, nor across a `:`, so an operator spelled with `|`, as `||{...}`, keeps its name. A span whose two ends lie in two files loses the folders of both. A name with no `.fss:` or `.fsi:` in it, as every method's table name, comes back unchanged.
- **The output no longer depends on grouping or folder.** The worker's comparisons (`NAMES.md`, 3.1 to 3.3) hold for the parts they cover. Section 4 adds what they did not cover: the template binders, which depended on grouping until my fix, and a placement of the source before, between and after the library's folders.

## 4. The three sites read in the code

### 4.1 `RatsUtil.freshid`: it reaches class files; fixed

A binder that a DSL template declares is renamed for hygiene by `Transform.generateId`, to `k-gN`, where N came from `RatsUtil.getFreshName`, one static counter over the JVM, also used by parser generation. Neither the APL program's jars nor the one-library grammar tests' jars hold such a name: the APL program's templates bind no names (its analysed tree holds none), and `GrammarIdGapReadUse`'s renamed `k-g22` is a closure's parameter, which no class file names. A captured binder does reach one: a closure that captures a variable keeps it as a field (`VarCodeGen.java:626`). The probe `CapUse` (Appendix) expands `<[ ((fn k => ((fn j => (sameZZ32 k))(0)))(sameZZ32 n)) ]>`, whose inner function captures the binder `k`. `cap.sh` compiles, links and runs it alone in one JVM, and after `GrammarIdGapReadUse` in one JVM, each against a copy of the worker's one-library group caches (`tmp/det/group-after2`):

```
before (26e87ab7d7's code):
alone exit=0 OK (3 tests)
alone hygienic names: k-g6
group exit=0 OK (6 tests)
group hygienic names: k-g15
DIFFER CapUse.jar: 3 entries (3 classes), 1 differ, 0 in one only
   differs: CapUse$\=fn@1\!13-32.class
after (a0655dde47's code):
alone exit=0 OK (3 tests)
alone hygienic names: k-g1
group exit=0 OK (6 tests)
group hygienic names: k-g1
same CapUse.jar: 3 entries (3 classes), 0 differ, 0 in one only
```

The fix (`a0655dde47`, `syntax_abstractions/phases/Transform.java`, 14 lines in, 7 out): the Transforms of one call of `Transform.transform`, one compilation unit's expansion (`compiler/Parser.java:285`), share one counter, `fresh`, which `transform` creates and the two nested constructions pass on. A renamed binder lives only in the unit that expands it, so uniqueness within the expansion is what hygiene needs; it is kept, since every renaming of the expansion takes the next number of that one counter. The suffix `-g` with its hyphen is still no Fortress identifier, so no user name can meet it. `RatsUtil.freshid` keeps its other users, the generated parsers' Java class names (`TemplateParser<N>`) and the grammar translator's names, which must stay distinct over the JVM and never reach a Fortress class file. The run of every program behaves as before: the probe and the one-library grammar tests pass (section 5), and walk's grammar programs print what the old code prints (section 5).

### 4.2 `Span.toStringWithoutFiles`: no run shows it; reported

A closure's class name (`NamingCzar.java:1019`) and an `$asif@` class (`CodeGen.java:8725`) print their span without files, unless the span begins in one file and ends in another (`nodes_util/Span.java:146-147`). Such spans exist: the analysed trees of `File` and `FlatArrays2` hold spans from `FortressLibrary.fsi` to the component's file. But no jar names a folder: a grep for `fortress-wdet`, `/home/user`, `|home|user`, `_|Library` and `|tmp|` finds nothing in the 133 jars of the APL program's caches (the fourteen library components, the one-library tests and the APL program's six components, compiled from `tmp/sk/aplsrc1`), nor in the 110 jars of 4.3, nor in the 26 programs and 131 jars of `NAMES.md`, 3.2. The APL program's template closures are named by the template's own span, as `fn@1\!2-66#40`, one file. Not changed: no run shows a closure with such a span, so no comparison could show a fix.

### 4.3 `PLACE_ORDER`: no run shows it; reported

`PLACE_ORDER` (`compiler/codegen/CodeGen.java:1395-1403`) orders a bridge's candidates by absolute file name, then line and column. It decides the order of bridges and finders, and, where two overrides keep one declaration from a type, which one the bridge goes to (`hiddenByPlace` and the first-wins loop at `CodeGen.java:1428-1441`). The worker's two folders, `tmp/det/...` in the tree and the scratchpad's `/tmp/...`, both sort after the library's folders (`/home/user/fortress-wdet/Library`, `.../ProjectFortress/LibraryBuiltin`), so that comparison could not see this order. `fold3.sh` (Appendix) compiled the 110 tests of `compiler_tests/` that declare an `extends`, import nothing and are not `XXX`, as one group in one JVM, from `/home/user/fortress-wdet/0det/src` (before both library folders), `/home/user/fortress-wdet/Mdet/src` (between them) and `tmp/sk/zsrc` (after both), each against its own copy of the prelude caches:

```
folder 1 /home/user/fortress-wdet/0det/src exit=0 Tests run: 111,  Failures: 1,  Errors: 0
folder 2 /home/user/fortress-wdet/Mdet/src exit=0 Tests run: 111,  Failures: 1,  Errors: 0
folder 3 /home/user/fortress-wdet/tmp/sk/zsrc exit=0 Tests run: 111,  Failures: 1,  Errors: 0
jars1 against jars2: TOTAL jars 110, entries 2667, classes 2190, jars differing 0
jars2 against jars3: TOTAL jars 110, entries 2667, classes 2190, jars differing 0
jars1 against jars3: TOTAL jars 110, entries 2667, classes 2190, jars differing 0
```

(The one failure in each folder is `ExportFieldByGetter`, whose compile prints "FAIL" in the bare `.test` that the script writes; its jar is the 111th and is missing in all three.) Not changed: no run shows the order reaching a class file, and comparing by base name instead would change which override a tie's bridge takes for a program wherever it sits, a change of behaviour that the brief rules out. F-354 keeps it as read in the code, with this run.

## 5. Tests run

On `a0655dde47`'s code (the merge and my fix), after my last edit of code, in the worktree; the skill asks for `testSystem` and `testQuick` after an edit of the DSL expansion, a phase both paths run, and `testOneLibrary` holds the grammar tests and `OneLibraryComponents.test`:

```
$ ant testOneLibrary
    [junit] Tests run: 243, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 504.291 sec
BUILD SUCCESSFUL
Total time: 8 minutes 27 seconds
$ ant testSystem                             # four shards
    [junit] Tests run: 264, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 275.017 sec
    [junit] Tests run: 258, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 277.733 sec
    [junit] Tests run: 263, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 280.608 sec
    [junit] Tests run: 263, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 301.168 sec
BUILD SUCCESSFUL
Total time: 5 minutes 4 seconds
$ ant testQuick                              # compiler, othercompiler and library tracks
    [junit] Tests run: 86, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 109.179 sec
    [junit] Tests run: 263, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 151.333 sec
    [junit] Tests run: 2119, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 619.456 sec
BUILD SUCCESSFUL
Total time: 10 minutes 22 seconds
```

My fix is in the DSL expansion, which only `syntax_abstraction_tests/ForUse.fss` and the one-library grammar tests check among the suites. So, beside them, walk ran the 37 components of `syntax_abstraction_tests/`, with their apis (the `SXX` and `KeywordNotId` files aside), in one harness JVM (`harness-one.sh`): every use program passed but `CatchUse2` and `GrammarCompositionUseD`; the 16 other failures are the grammar apis' components, none of which declares `run`. Run directly from a copy of the folder, both print the same on the old code (`old-fortress.sh` on the base build `/home/user/fortress-base42`, `f3777331a8`) and on the new: `CatchUse2` its deliberate `FAIL: Index of dimension 1 out of bounds; got 5 which is not in 0#3` and `6`, `GrammarCompositionUseD` `D okay` (in the harness's folder it finds no `GrammarComposition.A`, a layout matter of the folder). The probe `CapUse` passes compiled (4.1).

## Defects

- Found and fixed: a DSL template's captured binder took its number from the JVM's counter, so a grammar user's jar depended on what else its JVM expanded (4.1). Fixed by `a0655dde47`. No row: fixed, with no observable behaviour.
- Found in the worker's report: none that fails a criterion. The F-354 draft's `PLACE_ORDER` line numbers (`1369-1377`) were stale; the entry I wrote gives `1395-1403`.
- Reported, not fixed: `PLACE_ORDER`'s absolute file names (4.3) and `Span.toStringWithoutFiles`'s two-file spans (4.2), each read in the code with no run showing it.

## Decisions

- **The template counter per expansion, not a reset of `freshid`.** Resetting `RatsUtil.freshid` would also renumber the generated parsers' Java classes, which one JVM loads side by side. A counter of the unit's expansion touches only the hygienic names.
- **`PLACE_ORDER` and the two-file spans left as they are**, as 4.2 and 4.3 say.

## Appendix: the probes

`capprobe/GramCap.fsi`, `GramCap.fss`, `CapUse.fss`, `CapUse.test` (with `GrammarIdGapRead.fsi`, `.fss`, `GrammarIdGapReadUse.fss` and `.test` copied from `one_library_tests/`):

```
api GramCap

import FortressAst.{...}
import FortressSyntax.{...}

grammar Cap extends { Expression, Identifier }
    Expr |:= capv⦇ n:Id ⦈ => <[ ((fn k => ((fn j => (sameZZ32 k))(0)))(sameZZ32 n)) ]>
end

end
```

```
component GramCap
export GramCap
end
```

```
component CapUse
import GramCap.{...}
export Executable

sameZZ32(x: ZZ32): ZZ32 = x

run(): () = do
    k: ZZ32 = 41
    assert(capv⦇ k ⦈, 41, "the template's binder, captured by its inner function, holds the use site's k")
    println("PASS")
end

end
```

`CapUse.test`: `tests=CapUse`, `compile`, `link`, `run`, `run_out_contains=PASS`, one per line.

`cap.sh`:

```bash
#!/bin/bash
# cap.sh <tree> <label> : CapUse compiled, linked and run alone in one JVM, and after GrammarIdGapReadUse in one JVM,
# each from its own copy of the probe folder, against a copy of the worker's one-library group caches without
# the probe's jars; compares CapUse.jar and prints its hygienic names.
set -u
T=$1; L=$2; P=/tmp/claude-0/s/942566632896/scratchpad/sk/capprobe; W=/home/user/fortress-wdet
D=$W/tmp/sk/$L; rm -rf $D; mkdir -p $D
export FORTRESS_HOME=$T FORTRESS_LIBRARY=one
for side in alone group; do
  S=$D/src-$side; mkdir -p $S; cp $P/* $S/
  cp -a $W/tmp/det/group-after2 $D/caches-$side
  rm -f $D/caches-$side/bytecode_cache/{GrammarIdGapRead,GrammarIdGapReadUse,GramCap,CapUse}.jar $D/caches-$side/analyzed_cache/{GrammarIdGapRead,GrammarIdGapReadUse,GramCap,CapUse}-*
  if [ $side = alone ]; then TS="CapUse.test"; else TS="GrammarIdGapReadUse.test CapUse.test"; fi
  ( cd $S && FORTRESS_CACHES=$D/caches-$side $T/bin/fortress junit $TS ) > $D/junit-$side.txt 2>&1
  echo "$side exit=$? $(grep -a '^OK (\|^Tests run' $D/junit-$side.txt)"
  mkdir -p $D/jar-$side; cp $D/caches-$side/bytecode_cache/CapUse.jar $D/jar-$side/
  echo "$side hygienic names: $(unzip -p $D/jar-$side/CapUse.jar | grep -a -o '[A-Za-z_]*-g[0-9]*' | sort -u | tr '\n' ' ')"
done
python3 -I $W/tmp/det/jarcmp.py $D/jar-alone $D/jar-group
```

`fold3.sh` (`ext.txt`: the 110 tests, those of `compiler_tests/` whose `.test` has `compile`, whose name does not start with `XXX`, which names no expected error, and whose source has an `extends` and no `import`):

```bash
#!/bin/bash
# fold3.sh <label> <list> <folder>... : compile the listed compiler_tests as one group in one JVM from each folder,
# each against its own copy of the tree's prelude caches; collect each folder's jars under tmp/sk/<label>/jars<i>.
set -u
W=/home/user/fortress-wdet; L=$1; LIST=$2; shift 2
D=$W/tmp/sk/$L; rm -rf $D; mkdir -p $D
i=0
for S in "$@"; do
  i=$((i+1)); rm -rf $S; mkdir -p $S
  for t in $(cat $LIST); do cp $W/ProjectFortress/compiler_tests/$t.fss $S/; printf 'tests=%s\ncompile\n' $t > $S/$t.test; done
  rm -rf $D/caches$i; cp -a $W/default_repository/caches $D/caches$i
  ( cd $S && FORTRESS_CACHES=$D/caches$i $W/bin/fortress junit $(ls *.test) ) > $D/junit$i.txt 2>&1
  echo "folder $i $S exit=$? $(grep -a '^OK (\|^Tests run' $D/junit$i.txt)"
  mkdir -p $D/jars$i
  for t in $(cat $LIST); do cp $D/caches$i/bytecode_cache/$t.jar $D/jars$i/ 2>/dev/null; done
  echo "folder $i jars: $(ls $D/jars$i | wc -l)"
done
```

The jars are compared by `jarcmp.py`, the comparator of `NAMES.md`.
