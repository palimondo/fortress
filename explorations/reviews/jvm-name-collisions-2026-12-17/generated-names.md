<!-- The adversarial review of colliding JVM names, area of generated names and counters (tasks, closures, desugarer temporaries, fresh names, unambiguous names, foreign overload sets): each site with its kind, its probe and whether microGPT or the representation work can reach it. -->

# Colliding JVM names: generated names and counters

Brief: `README.md` beside this file, step 1, area `generated-names.md`. Base: `main` at `abc2778730`, whose code is that of `8b74a844c4` (`git diff --stat 8b74a844c4 abc2778730 -- ProjectFortress Library build.xml bin` prints nothing). Runs in `/home/user/fortress-rv-names`, a detached worktree seeded from the base build `/home/user/fortress-base42` (`8b74a844c4`), JDK 25, `FORTRESS_THREADS=1`. Compiled runs are on the compiler's prelude unless a site says `FORTRESS_LIBRARY=one`. Nothing was fixed. The probes are in `probes/generated-names/` beside this file. Each compile and run below was from the probes' folder, with `bin/fortress compile P.fss` and `bin/fortress run P`; walk is `bin/fortress P.fss`.

## 1. Task classes share the class namespace of the component's own types (crash)

Sites: `compiler/NamingCzar.java:995-998` names a task class `<component>$task<N>`; `compiler/codegen/CodeGen.java:6934` (`delegate`) uses it. A trait or object `X` of component `P` is the class `P$X` (`NamingCzar.java:1035-1037`, `makeInnerClassName`). So an object or trait named `task0`, `task1` and so on takes the name of a task class. `task0` is a legal Fortress identifier; every other generated class name of the component holds a character that no identifier holds (`$fn@`, `$asif@`, `⚙`, `⟦`). Among the library jars, `taskN` is the only identifier-like suffix that the code generator makes at the component level (a listing of every `P$word.class` entry of the one library's jars in `caches-one` and the prelude's three `fortress.Compiler*` jars).

Probe `probes/generated-names/TaskObjectName.fss`: an object `task0` beside a call whose two arguments fork. Compiled, the compile dies: `java.lang.RuntimeException: java.util.zip.ZipException: duplicate entry: TaskObjectName$task0.class`, from `CodeGen.delegate(CodeGen.java:6965)`. Walk prints `9` and `7`.

The crash also depends on compile order, through R-1488's counter. Probe `TaskObjectLater.fss` declares an object `task1` and has one task. Compiled alone, it compiles and runs (`9`, `7`); its jar holds `TaskObjectLater$task1.class` (the object) and `TaskObjectLater$task0.class` (the task). Compiled after `TaskFirst.fss`, which has one task, in one JVM (`FORTRESS_CACHES=<a copy of the caches> bin/fortress junit TaskFirst.test TaskObjectLater.test`), it dies: `duplicate entry: TaskObjectLater$task1.class`, 'Tests run: 2, Failures: 1'.

R-1488's fix in progress (`09abfe223b` on `fix-task-class-names`, `/home/user/fortress-wtask`) numbers tasks within the component and keeps the names `<component>$task<N>`. It removes the order dependence and keeps the collision: `TaskObjectName` still dies (read in that commit's diff; not run).

Reach: microGPT's three programs, their vocabularies and the one library declare no type named `task` and digits (grep). The representation work does not touch class names of tasks. A program that names a type so dies at compile time with an error that names no rule.

## 2. A function named `main` replaces the program's entry point (wrong result)

Sites: the code generator writes `public static void main()` into every component class (`compiler/codegen/CodeGen.java:720`). A top-level function `main(): ()` compiles to `public static FVoid main()` in the same class. The JVM allows the two, since their return types differ. `runtimeSystem/MainWrapper.java:96` starts the program with `cl.getDeclaredMethod("main")`, a lookup by name and parameters alone. Java documents that where two methods differ only in return type and neither is more specific, it returns either one.

Probe `probes/generated-names/MainName.fss`: `main(): () = println("the program's main")` and `run(): () = println("run")`. Compiled, it prints `the program's main`, and `run` never runs. Walk prints `run`. `javap -p` of the component class lists `public static void main();` and `public static ...FVoid main();`. `MainNameLast.fss`, with the two functions in the other order, prints the same.

Reach: microGPT's programs declare no `main` (grep). Not the representation work. Only a `main` without parameters is reached, since the lookup asks for none.

## 3. The desugarer's temporaries are numbered across the JVM (bytes only)

Sites: `nodes_util/DesugarerUtil.java:93-104`, one static counter `tempCount` for `gensym`, `gensymId` and `genSerNo`, never reset. Every desugarer that names a temporary uses it: the generator desugaring (`reduction`, `unit` and `x` at `DesugarerUtil.java:139`, `:141`, `:329`), the compound and tuple assignments of both pre-desugarers (`e`, `b`, `s`, `o`, `v` at `compiler/desugarer/PreDisambiguationDesugaringVisitor.java:555-594` and `PreTypeCheckDesugaringVisitor.java:505-544`) and the pattern desugarer (`temp`). The names hold `✎`, so no program can name them, and they are unique in one JVM. A closure keeps each captured variable as a field of that variable's name (`compiler/codegen/VarCodeGen.java:626`), so a temporary that a closure captures, as a reduction's `unit` is captured by the reduction's body, puts the counter into the closure's class file.

Probe `probes/generated-names/TempNames.fss` (a `SUM`, a compound assignment and a tuple binding): compiled and walk both print `85`. Compiled alone, its closure `TempNames$\=fn@6\!17-23` has the field `unit✎2`. Compiled after `OtherReduction.fss` in one JVM (`bin/fortress junit OtherReduction.test TempNames.test`, a private copy of the caches), the same closure has `unit✎4`; it is the one class of the four that differs (comparison by jar entry).

The one library is affected now. Its jars in the seeded `caches-one`, compiled by `OneLibraryComponents.test` in one JVM, carry these names numbered across components: `fortress.FortressLibrary.jar` `unit✎2` to `unit✎26` and `reduction✎17`, `reduction✎19`; `String.jar` `unit✎30` to `unit✎42` and `reduction✎41`; `List.jar` `unit✎44` to `unit✎50`; `Stream.jar` and `FlatString.jar` one each (grep of each jar's bytes). `Library/String.fss` compiled alone with `FORTRESS_LIBRARY=one` against a copy of `caches-one` without String's jar and analysed entry differs from the stored jar in 8 of 73 entries, all closures, each only in these numbers: `String$\=fn@169\!53-87` has `unit✎2` alone and `unit✎30` in the group, and so on to `String$\=fn@472\!23-86` with `reduction✎13`, `unit✎14` against `reduction✎41`, `unit✎42`.

This is R-1488's defect at a second counter, and R-1488's fix does not reach it. R-1488's measurement used `RangeInternals`, whose jar holds no such name, so a recheck of that fix on `RangeInternals` alone passes while FortressLibrary, String, List, Stream and FlatString still differ by grouping. A name is never shared, so no run can run another temporary; the class files only differ.

Reach: yes. FlatArrays and microGPT's flat and APL programs use generators and reductions (grep), so their closures carry these names, and each of them compiled in another group writes other class files. The representation work's checks by byte comparison (F-354's oracle) see these differences wherever the two sides compile different groups in one JVM.

## 4. A generic function's instance table is named by its file's path (bytes only)

Sites: a function's unambiguous name is its span as text, with `/` replaced by `|`, and with the tree's root replaced by `_` only where the file lies inside it (`nodes_util/NodeFactory.java:442-455`, `uaName` and `terseSpan`). The code generator names the static field of each generic top-level function's instance table after that name (`compiler/codegen/CodeGen.java:3177`, `runtimeSystem/Naming.java:256`; read in a dispatch method at `compiler/OverloadSet.java:1037-1039`, `:1886`).

Probe `probes/generated-names/GenericTable.fss` (`ident[\T extends Object\](x: T): T` beside `ident(x: ZZ32): ZZ32`): compiled and walk both print `4` and `a`. Compiled inside the tree, the component class has the field `\=_|tmp|probes|GenericTable\,fss\!4\!1-38✗table`. The same file compiled from a folder outside the tree has `\=|tmp|claude-0|s|942566632896|scratchpad|outside|GenericTable\,fss\!4\!1-38✗table`. So a class file names where its source sat; the one library's `fortress.FortressLibrary` class holds 204 such fields, relative to the tree, as `\=_|Library|FortressLibrary\,fss\!364\!5-28✗table` (`javap -p`).

Within one compile the name is injective: it holds the file, line and column. Two declarations at one span (a getter and a setter made from one field) share it, but a method's instance table is named by the method's name and schema, not by this name (`CodeGen.java:3857-3862`), so no consumer makes them collide (read). A run of the base build's code on a worktree's program through `old-fortress.sh` puts an absolute path where the worktree's own build puts `_`: read from `terseSpan`, not run.

Reach: microGPT's generic top-level functions (FlatArrays and the programs) get such fields; a copy of a program outside the tree compiles to other bytes. Not the representation work.

## 5. Pattern parameters: two helpers of one name, and duplicates removed by header (refusal on both paths)

Sites: `nodes_util/DesugarerUtil.java:107-109`, `gensymFn(prefix)` answers `prefix✎match` for every call, without a number. The pattern desugarer names each function's helper so (`compiler/PatternMatchingDesugarer.scala:326`) and gives each rewritten declaration the unambiguous name `Desugared` (`:338`, `:368`). `compiler/PatternMatchingDesugaredSimplifier.scala:67-70` then drops a `Desugared` declaration whose header equals one already kept. So two functions of one name whose parameters are patterns over one type become one function, and their helpers become one overloaded name.

Probe `probes/generated-names/PatternPair.fss` (`f(x: Node(Leaf, i, r))` beside `f(x: Node(l, i, Leaf))`). Compiled, the checker refuses it: 'Could not check call to function f✎match', '(Node, Leaf, ZZ32, Tree)->ZZ32 is not applicable to an argument of type (Node, Tree, ZZ32, Tree)'. Walk refuses it at load: 'Overloading of (first) f✎match(x:Node,l:Tree,i:FortressLibrary.ZZ32,temp✎1:Leaf) ... and (second) f✎match(x:Node,temp✎3:Leaf,i:FortressLibrary.ZZ32,r:Tree) ... fails because'. Patterns in a function's parameters are not in `Specification/` (grep of `basic/` finds patterns only in `typecase`), so no rule says what the program means.

Reach: none; microGPT has no pattern parameters.

## 6. The checker's fresh names (suspicion)

Sites: `scala_src/useful/SNodeUtil.scala:335-376`. `freshNameCounter` is one counter for the JVM, so names such as `T$5` depend on what the JVM checked before. `mkname(i)` ignores its argument `i` and uses the counter, so where the first candidate is taken, the loop tries the same name 10,001 times and stops: 'Failed to create a fresh name'. Its pattern `([^$]*)$(\d+)` has an unescaped `$`, so it never matches, and a renamed name is renamed by appending again (`T$5$9`).

No run shows a failure or a byte. `$` is not legal in an identifier (`probes/generated-names/DollarName.fss`, with `T$1`, is a 'Syntax Error' at `bin/fortress compile`, at its column 5 of line 3), and the counter hands each number out once in a JVM, so the first candidate is always free. Probe `probes/generated-names/FreshJoin.fss`, three overloads of `first` whose two generic ones return their own type parameters, so that the dispatch method joins renamed returns (`compiler/OverloadSet.java:688-697`, `:708-722`): compiled and walk both print `a`, `b`, `3`, and its jar holds no name with `$` and digits. Neither do the one library's jars in `caches-one` and the prelude's three `fortress.Compiler*` jars (grep). What would show a byte: a join whose result keeps a renamed variable, which `jvmTypeDesc` writes as its text (`compiler/NamingCzar.java:1637-1641`). What would show the crash: an environment that holds a name with `$` and digits that this JVM did not make, as from a cached tree, which no reader of the cache was found to give.

Reach: no run shows any.

## 7. Closures and local functions by span (checked: not a site)

`NamingCzar.java:1013-1019` names a function expression's or local function's class `<component>$fn@<line:col-line:col>`, without the file, and gives a later one at a span already taken the next ordinal `#2`, `#3`. `$asif@` classes share the same set (`CodeGen.java:8720-8724`). The set is one per component (`CodeGen.java:468-469`), so names never repeat in a component, and `@` keeps them apart from every program name. The ordinal follows the order in which the code generator meets the closures, which follows the tree, and the orphans' order is sorted since `808c6ef236`. No other site rebuilds such a name (grep for `fn@`, `$asif` and `toStringWithoutFiles`). Read; no probe.

## 8. Foreign overload sets kept by name (checked: not a site)

`compiler/phases/CodeGenerationPhase.java:86` keeps a foreign api's overload sets in a `BASet` ordered by `OverloadSet.compareTo`, the name alone (`OverloadSet.java:656-658`), so a name overloaded at two numbers of parameters keeps one set. But nothing reads the set: `ForeignJava.generateWrappersForApi` takes it and ignores it (`repository/ForeignJava.java:757-808`), and the adapter that read it is commented out (`compiler/nativeInterface/FortressTransformer.java:66-76`). The wrappers use the map by name and number of parameters instead. Read; no probe.

## Known rows met again

- An object with a dotted method `toString()` overflows the stack when printed on the prelude: `stringOps.hasOwnToString` looks `toString` up by name (`nativeHelpers/stringOps.java:141-148`) and finds the program's method. This is R-321, with its test `compiler_tests/XXXFortToStringRungS.test`; the one library does not use the lookup. It is the same mechanism as site 2, a reflective lookup by name.
- Two generic overloads that differ only in their bounds share one template class name: R-1212.
- Beside this area: `probes/generated-names/xcomp/GenTabMix2.fss` declares `ident(x: Sq): Sq` and imports `GenTab`'s generic `ident[\T extends Object\](x: T): T`. `ident(s)` with `s: Object = Sq(1)` runs the generic declaration compiled (prints `sq1`) and the component's own under walk (`sq101`). R-1306 holds the case of two other components; this one has the more specific declaration in the caller's own component. Compile `xcomp/GenTab.fss` first, from `xcomp/`.

## Defects

- Site 1, measured: an object or trait named `task<N>` collides with a task class, a compile-time crash, and the crash depends on compile order in one JVM today. Probes `TaskObjectName.fss`, `TaskObjectLater.fss` with `TaskFirst.fss`. No row.
- Site 2, measured: a function `main()` runs in place of `run()`. Probes `MainName.fss`, `MainNameLast.fss`. No row.
- Site 3, measured: the desugarer's counter makes closures' class files depend on the group of components compiled in one JVM, the one library's included. Probes `TempNames.fss` with `OtherReduction.fss`; the String comparison under Commands. No row; R-1488 is its sibling.
- Site 4, measured: instance-table field names hold the source's path. Probe `GenericTable.fss`. No row.
- Site 5, measured: pattern parameters refused on both paths through shared generated names. Probe `PatternPair.fss`. No row; outside the specification.
- Site 6, read in code, no run shows it: `SNodeUtil.scala:348-375`, `mkname` ignores `i` (called at `:369`); `:352` the unescaped `$`.
- Beside: `GenTabMix2.fss`, a sibling of R-1306.

## Sentences of the specification made false

None: nothing was changed.

## Decisions

- I classed site 5 as a refusal, not a crash: both paths stop with a diagnostic, and the construct is not specified. The alternative, a crash, would overstate it.
- I did not commit a probe for R-321's `toString`, which has its own test.
- Probes sit in `probes/generated-names/`, a folder of their own, since other reviewers write to `probes/` too.

## For FACTS

1. **The compiled path names closures' captured desugarer temporaries by one counter over every component that a JVM compiles** (`DesugarerUtil.java:93-104`). Limits: the compiled path; bytes only; covers the generator desugaring's `unit`, `reduction`, `x` and the assignment temporaries where a closure or task captures them. The choice a later worker would get wrong: taking R-1488's fix as making a component's jar the same alone and in a group; String, FortressLibrary, List, Stream and FlatString still differ. Number: 8 of String's 73 entries differ alone against `OneLibraryComponents.test`'s group. Evidence: section 3, commands below; observed. Detail: section 3.
2. **A program's object or trait named `task<N>` collides with the component's task classes on the compiled path** (`NamingCzar.java:995-998`). Evidence: section 1, observed. Detail: section 1.
3. **A program's top-level `main()` runs instead of `run()` on the compiled path** (`MainWrapper.java:96`, `CodeGen.java:720`). Evidence: section 2, observed. Detail: section 2.
4. **A generic top-level function's instance-table field is named by its source's path relative to the tree, or absolute outside it** (`NodeFactory.java:442-455`, `CodeGen.java:3177`). Evidence: section 4, observed. Detail: section 4.

## Commands

- Two components compiled in one JVM, from a folder that holds both and their `.test` files with only the `compile` key: `FORTRESS_CACHES=<a copy of default_repository/caches> bin/fortress junit A.test B.test`. Compile the second alone against another copy, then compare the jars by entry.
- One component of the one library compiled alone: copy `default_repository/caches-one` to a private folder, delete its jar and its `analyzed_cache/<Name>-*.tfs`, then from `ProjectFortress/` run `FORTRESS_LIBRARY=one FORTRESS_CACHES=<folder> ../bin/fortress compile ../Library/String.fss` (about 60 s here).
- The temporaries in a jar: `unzip -p <jar> | grep -a -o "[A-Za-z_]*✎[0-9]*" | sort -u`.

## Rules for the skills

- A byte comparison of compiled output compiles both sides in the same group of components in one JVM, even after R-1488's fix lands, until the desugarer's counter is per component (section 3).

## Questions for the curator

None that this review decides; the plan's verifier and the batch decide the fixes. One choice belongs to the curator if site 2 is fixed: refuse a top-level `main()` in a component that exports `Executable`, or rename the generated entry point to a name no program can write. Evidence: section 2.

## Findings, most serious first

1. Wrong result: a top-level `main()` runs instead of `run()` on the compiled path (site 2).
2. Crash: an object or trait named `task<N>` collides with a task class; today the crash also depends on compile order, and R-1488's fix keeps the collision (site 1).
3. Bytes only: the desugarer's temporaries are numbered across the JVM, so the one library's FortressLibrary, String, List, Stream and FlatString jars, and microGPT's closures, depend on the group they are compiled in; R-1488's fix does not reach it (site 3).
4. Bytes only: generic functions' instance-table fields carry the source's path (site 4).
5. Refusal on both paths: pattern parameters' helpers share one generated name (site 5), an unspecified construct.
6. Suspicion: the checker's fresh-name loop ignores its index (site 6); no run shows it.
