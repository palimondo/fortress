<!-- The adversarial review of colliding JVM names, step 2 for the area of generated names and counters: each finding of generated-names.md rerun on a build of current main, after R-1488's fix, with its verdict and the ranking of the survivors. -->

# Colliding JVM names: generated names and counters, verified

Brief: `README.md` beside this file, step 2, for `generated-names.md`. The report ran main's code at `abc2778730` (that of `8b74a844c4`). Since then `main` landed R-1488's fix (`45c00cbbf1`, task classes numbered per component); `git diff --stat 8b74a844c4 eb1d89df0c -- ProjectFortress/src` touches only `NamingCzar.java` and `CodeGen.java`, and `git diff --stat eb1d89df0c 82fbf3a617 -- ProjectFortress Library build.xml bin` prints nothing, so `eb1d89df0c` holds current main's code.

Runs: `/home/user/fortress-vnames`, a detached worktree at `eb1d89df0c` seeded from the base build `/home/user/fortress-base42` (`eb1d89df0c`; clean, its five prelude jars and the one library's fourteen jars present; `caches-one`'s `implementation.stamp` equals the build's, `a4cd49f0cf`, so those jars are this code's). JDK 25, `FORTRESS_THREADS=1`. The probes were copied to the worktree's `tmp/probes/`, the place the report ran them, so spans and paths match. Each probe: `bin/fortress compile P.fss`, `bin/fortress run P`, walk `bin/fortress P.fss`. One-JVM groups: `FORTRESS_CACHES=<private copy of the caches, the probes' own entries deleted> bin/fortress junit A.test B.test`. The old code: `explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base42 <worktree>/tmp/old-caches ...`. Jars compared by entry (`unzip` then `diff -rq`, then `javap -v -p` with the header lines dropped). Nothing was fixed.

## Verdicts

### Finding 1 (site 1): an object or trait named `task<N>` collides with a task class. Confirmed, narrowed.

- `TaskObjectName.fss` on current main: compile dies `java.util.zip.ZipException: duplicate entry: TaskObjectName$task0.class` (exit 1); walk prints `9`, `7`. So R-1488's fix keeps the collision, as the report read from its diff; now run.
- Narrowed: the order dependence is gone. `TaskFirst.test` then `TaskObjectLater.test` in one JVM: 'OK (2 tests)'; the jar holds `TaskObjectLater$task0.class` (the task) and `TaskObjectLater$task1.class` (the object), the same entries as `TaskObjectLater.test` alone; the run prints `9`, `7`. The crash now needs only a type named `task<N>` with `N` below the component's own count of task classes, whatever else the JVM compiled.
- Code: `NamingCzar.gensymTaskName(String, int[])` (`compiler/NamingCzar.java:1001-1003` at `eb1d89df0c`) answers `<component>$task<count>`; `makeInnerClassName(String, String)` (`:1037-1039`) answers `<component>$<name>` for a type. Neither checks the other.
- The specification and the record: `task` and digits is no reserved word (`Specification/basic/lexical-structure.tex`, "Reserved Words", from `:774`), so such a program is valid and should run as walk runs it; no ledger row holds it (grep of the ledger and FACTS for `task0`, `$task`, `gensym`). F-354's sentence 'a new generated-class counter must be per component' holds; the name also needs a character no identifier holds, as the report says the other generated names have.
- Reach, checked: no `object` or `trait` named `task<N>` in `Library/`, `LibraryBuiltin/`, `run-c4/src`, `apl/mg`, `run-c5/fable` (grep).

### Finding 2 (site 2): a top-level `main()` runs in place of `run()`. Confirmed, and widened: on the one library it crashes.

- Prelude, current main: `MainName` and `MainNameLast` compile and print `the program's main`; walk prints `run`. `javap -p` of `MainName.class`: `public static void main();` and `public static com.sun.fortress.compiler.runtimeValues.FVoid main();`.
- One library (`FORTRESS_LIBRARY=one`), both probes: the compile passes and the run dies `java.lang.ClassCastException: class java.lang.Thread cannot be cast to class com.sun.fortress.runtimeSystem.FortressTaskRunner`, from `MainWrapper.main(MainWrapper.java:98)`: the program's `main` runs on the JVM's main thread, outside any task, so its `println` finds no task runner. The control, the same file with `main` renamed `mainx` (a scratch copy, `MainCtl.fss`), prints `run` on the one library. So after the switch-over `run` still never runs, and the program dies instead of printing.
- Code: `CodeGen.java:723` writes `main` with descriptor `()V`; `runtimeSystem/MainWrapper.java:97` looks it up with `cl.getDeclaredMethod("main")`, by name and parameters alone. `Class.getDeclaredMethod` returns the method whose return type is more specific where one is, else one chosen arbitrarily; `void` and `FVoid` are neither, so the choice is the JVM's.
- The specification settles what the program does: an executable component's execution calls 'the component's implementation of the `run` function' (`Specification/basic/components/basic.tex:171-191`), and `main` is no reserved word (same chapter of lexical structure). So `MainName` must print `run`, as walk does, and a defect where the paths differ (P-180). It also settles the report's question for the curator: refusing a top-level `main()` would refuse a valid program, so the specification leaves only the other way, an entry point no program can name. That is not the curator's to decide. No ledger row (grep for `MainWrapper`, `getDeclaredMethod`).
- Reach, checked: no top-level `main(` in the three programs, their vocabularies, the library or the suites' `main()` (grep). Not the representation work.

### Finding 3 (site 3): the desugarer's temporaries are numbered across the JVM. Confirmed on current main.

- `TempNames` compiles and prints `85` on both paths. Alone (fresh private caches): its closure has `unit✎2`. After `OtherReduction.test` in one JVM: `unit✎4`. `diff -rq` of the two jars: one class differs, `TempNames$\=fn@6\!17-23.class`.
- The one library at current main: the fourteen jars of `caches-one`, compiled by this code in `OneLibraryComponents.test`'s group, carry `FortressLibrary` `unit✎2` to `unit✎26`, `reduction✎17`, `reduction✎19`; `FlatString` `unit✎28`; `String` `unit✎30` to `unit✎42`, `reduction✎41`; `List` `unit✎44` to `unit✎50`; `Stream` `unit✎52`; the other nine none, `RangeInternals` among them. `Library/String.fss` compiled alone (`FORTRESS_LIBRARY=one`, a copy of `caches-one` without String's jar and its analysed `.tfs`): `unit✎2` to `unit✎14`, `reduction✎13`; 8 of its 68 classes differ from the group's jar, `String$\=fn@169\!53-87` to `String$\=fn@472\!53-86`, and each is equal to the group's once the numbers after `✎` are masked (`javap -v -p`, header lines dropped).
- Code: `nodes_util/DesugarerUtil.java:93-104`, one `private static int tempCount` behind `genSerNo`, `gensym` and `gensymId`; R-1488's diff does not touch the file.
- The record: this refutes part of F-354's R-1488 sentence, 'so a component's jar does not depend on what else its JVM compiled'. That holds for `RangeInternals`, the one component measured, and fails for the five components above. No ledger row (grep for `tempCount`, `gensym`). Bytes only: each name is unique in a JVM, so no run reads another temporary.
- Reach: the one library now; microGPT's closures over generators and reductions (the three programs use `SUM`, `BIG` or `<-`, grep); the representation work's byte oracle (F-354) wherever its two sides compile different groups in one JVM.

### Finding 4 (site 4): a generic top-level function's instance table is named by its source's path. Confirmed; its reach to the representation work is wider than the report says.

- `GenericTable` prints `4`, `a` on both paths. Compiled inside the tree: field `\=_|tmp|probes|GenericTable\,fss\!4\!1-38✗table`. Compiled from a scratch folder outside: `\=|tmp|claude-0|...|vnames-outside|GenericTable\,fss\!4\!1-38✗table`.
- Run, where the report only read it: the base build's code through `old-fortress.sh` on the same file at the same path writes `\=|home|user|fortress-vnames|tmp|probes|GenericTable\,fss\!4\!1-38✗table`, because `terseSpan` (`nodes_util/NodeFactory.java:452-458`) strips `ProjectProperties.FORTRESS_AUTOHOME`, the running build's tree. `javap -v -p` of the two component classes, header lines dropped: they differ only in this name (the constant, the field and its `putstatic`). The `SourceFile` attribute is the same absolute path in both (`Compiled from "/home/user/fortress-vnames/tmp/probes/GenericTable.fss"`).
- Narrowed in one way: every class's `SourceFile` already holds its source's absolute path (`CodeGen.java:495` and the other `visitSource` calls), library classes included (`fortress.FortressLibrary`: `Compiled from "/home/user/fortress-vnames/Library/FortressLibrary.fss"`, rewritten by the seeding). So between two trees at different paths every class differs already, and this field adds no new kind of difference there.
- Widened in another: F-354's oracle, a compile by the old code beside one by the new code of one program at one path, sees this field differ for every program with a generic top-level function outside the base build, with no change of the compiler. FlatArrays, `MicroGptFlat`, `FlatArrays2` and `AplMg` declare generic top-level functions (grep). So the report's 'Not the representation work' is wrong: a representation change checked by F-354's oracle through `old-fortress.sh` on microGPT's code sees spurious differences in its component classes. Library components compiled by the old code are read from the base build's own `Library/`, inside its tree, so they get `_` and are not touched.
- The specification says nothing on class names; no ledger row (grep for `terseSpan`, `uaName`, `cacheTableName`). Bytes only.

### Finding 5 (site 5): pattern parameters' helpers share one name. Confirmed as a refusal on both paths; what the program means is the curator's.

- Current main, compiled: 'Could not check call to function f✎match', both arrows not applicable to `(Node, Tree, ZZ32, Tree)`. Walk: 'Overloading of (first) f✎match(x:Node,l:Tree,i:FortressLibrary.ZZ32,temp✎1:Leaf) ... and (second) ...'. Same as the report.
- Code, read: `DesugarerUtil.gensymFn` (`:107-109`) answers `prefix✎match` with no number; `PatternMatchingDesugarer.scala:325` names the helper so, `:337` and `:366` give both declarations the unambiguous name `Desugared`; `PatternMatchingDesugaredSimplifier.scala:66-70` drops a `Desugared` declaration whose header equals a kept one's.
- Narrowed: the name is not the whole cause. With helpers numbered apart, the second `f(x: Node)` would still be dropped as a duplicate header, and the kept `f` would call one helper: the refusal would become a silent drop of a clause. A fix of the name alone makes this worse.
- The specification does not settle it: patterns in parameters are not in `Specification/basic/` (only `typecase`, `basic/expressions/typecase.tex`, whose own note says it awaits 'the pattern matching proposal'); `appendices/future.tex:109-110` and `:341` list pattern matching as future work. No POSITIONS entry. Whether two clauses over one type are ML-style alternatives, an overloading error, or out of the language is the curator's to decide. Neighbour: R-498, a name bound in a `typecase` pattern. Not ranked: a refusal, not a wrong result, crash or byte difference.

### Finding 6 (site 6): the checker's fresh names. Confirmed as read; no effect found.

- `scala_src/useful/SNodeUtil.scala:349-375`, read: `mkname(i)` ignores `i` and uses `freshNameCounter`, which grows only on success, so a taken first candidate is tried 10,001 times before 'Failed to create a fresh name'; in `"""([^$]*)$(\d+)""".r` the second `$` is the end anchor, so the pattern never matches. `freshNameCounter` is one per JVM.
- No run shows it, as the report says: `DollarName.fss` is a 'Syntax Error' at 3:5 on both paths; `FreshJoin` prints `a`, `b`, `3` on both; no jar of `caches` or `caches-one` holds an identifier with `$` and digits other than `task<N>`; added here, no analysed cache entry of `caches` or `caches-one` holds one either, so a cached tree does not bring one into a later JVM today. A suspicion, not ranked.

### Sites 7 and 8: not sites. Confirmed.

- Site 7: F-389 holds the closure names; read as the report says.
- Site 8: `CodeGenerationPhase.java:86` builds the `BASet` by `OverloadSet.compareTo` (`OverloadSet.java:655-657`, the name alone); `ForeignJava.generateWrappersForApi` takes `overloads` and never reads it (its one use is commented out), and `FortressTransformer.java:66-76`'s adapter is commented out.

### Known rows met again

- R-321 (a `toString` member on the prelude): the report's reading matches the row; not rerun, it has its test.
- R-1212: matches the row; not rerun.
- `xcomp/GenTabMix2.fss`, beside the area, current main: compiled prints `sq1` (the imported generic body), walk `sq101` (the component's own `ident(x: Sq)`). Confirmed, a wrong result. R-1306's claim is that a compiled call whose chosen declaration is generic never runs another component's more specific plain declaration; here the plain one is the caller's own. Same visible defect; whether the mechanism is R-1306's (`STypesUtil.scala` keeping the applicable set) was not read, so it goes to R-1306's notes or a sibling row by the batch's reading, not decided here.

## For the record

- F-354's R-1488 sentence needs narrowing: a component's jar still depends on its JVM's group wherever a closure captures a desugarer temporary (String, FortressLibrary, List, Stream, FlatString; finding 3).
- F-354's oracle through `old-fortress.sh` meets finding 4: a program outside the base build with a generic top-level function differs in its component class between old and new code, with nothing changed.

## Ranked: the confirmed findings

Wrong result:
1. Beside the area, `GenTabMix2`: an imported generic declaration runs in place of the caller's own more specific plain one, compiled; walk runs the plain one. Cross-component dispatch is what a program over its vocabulary does, so nearest to microGPT; a sibling of R-1306.
2. Finding 2: a top-level `main()` runs instead of `run()` on the prelude, and on the one library dies with `ClassCastException` before `run`. The specification settles that `run` runs. No model program declares `main`.

Crash:
3. Finding 1: a type named `task<N>` collides with a task class, 'duplicate entry'. Narrowed by R-1488's fix: no longer order-dependent. No model program or library names a type so.

Bytes only:
4. Finding 3: desugarer temporaries numbered across the JVM: the one library's FortressLibrary, String, List, Stream and FlatString jars and microGPT's closures depend on the group compiled; F-354's R-1488 sentence overstates.
5. Finding 4: instance-table fields named by the source's path: reaches microGPT's generic functions and F-354's old-versus-new oracle through `old-fortress.sh` (wider than reported); between trees it adds nothing to the `SourceFile` attribute's path.

Not ranked: finding 5, a refusal of an unspecified construct, the curator's; finding 6, a suspicion no run shows; sites 7 and 8, not sites.

## Decisions

- I took `eb1d89df0c`'s build as current main's code, by the diffs above, and seeded from `fortress-base42` rather than build.
- I deleted the probes' own cache entries from each private caches copy before a one-JVM group; a first try reused `TempNames`' jar from an earlier compile and showed nothing (21 ms compile), so it is not cited.
- I ranked `GenTabMix2` though the report put it beside its area, since it is a confirmed wrong result; the batch may leave it to R-1306.
