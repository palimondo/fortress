<!-- What Fortress's disk caches are for, how they are built, where a result depends on them, and what they should be: a probe and review for the curator, for the planning of the next batch and for the unboxing work, 2026-12-22, by an Opus worker, on the code of `e95e207f4e` (the build `/home/user/fortress-base42d`). Its findings are runs unless a line says that it was read. Nothing of the original tree was changed. The programs and scripts are beside this file. Java paths without a prefix are under `ProjectFortress/src/com/sun/fortress/`. -->

# The disk caches: purpose, soundness, and what they should be

## Where it stands, 2026-12-23

- **The faults stand on `main` until climb batch 44, run 1, lands:** its rung C ends all eleven.
- **Two repairs exist as patches,** and each ends all eleven faults: the one that section 4.3 proposes (`../../perf-probes/disk-cache-record/`, with `../../perf-probes/component-summary/`), and the team's own design, a store of components that never change, finished as far as today's commands need it (`../component-store-design-2026-12-23/NOTES.md`, eight patches). **The curator chose the team's.** What ours had and the store lacked is in it. The one result to read is the comparison, `../cache-designs-compared-2026-12-23/REPORT.md`: both on the same cases, and what neither does yet, first that `fortress run` checks nothing.
- **Corrected since:** this review calls the store "never built". Its scripts are in the tree and run after three small repairs (`../repository-harvest-2026-12-23/REPORT.md`, 3.6).
- **Decided since:** P-210, the team's design is the place to start from; P-211, no build from nothing stands in for a cache that is wrong, so the steps that empty the folders go, one by one: after the store has landed, once `run` checks that a program's parts fit together. The file that says what an entry was made from is a **fingerprint**, the curator's word, where this report says "record".
- The faults' rows: R-757, R-1576 and R-1611 to R-1619.

## 0. In short

**The words used here**

- A **component** is a file of Fortress code with bodies. An **api** is its interface. A component names only the apis that it uses, never another component.
- **Walk** is the interpreter. The **compiled path** is `fortress compile`, which writes class files, and `fortress run`, which runs them.
- A **syntax tree** is the compiler's form of one file in memory. A **jar** holds the class files of one compiled component.
- The **caches folder** is `default_repository/caches/`. An **entry** is one file in it, made from one source file.

**What the caches are for**

- The team made them in January 2008 so that walk need not parse and analyse the whole library at each run. That reason still holds.
- In February 2009 the same folder also got the jars. A jar is no cache. It is the product of a compile, and `fortress run` cannot make it again. So two unlike things share one folder and one name.
- The specification has a third idea, which was never built. It calls the store a *fortress*: a database of finished components that never change, with a table from names to components.

**Is the architecture sound?** The idea is. The execution is not. A cache is sound if deleting an entry costs time and nothing else, and if an entry in use is what a new compile would give today. Both rules are broken, and nearly always in silence.

**The worst problems, each shown by a run**

1. **Another program runs than the one that you compiled.** This happens in three ways, and each command reports success:
   - Edit a program, run `typecheck`, then `compile`, then `run`: the program from before the edit runs.
   - Compile one of two programs that have the same name, in two folders: the other one can run.
   - Replace a source by a file with an older date: the old program runs.
2. **The code generator takes facts about other components out of the folder, and does without them when they are not there.** You knew of one such road, the numerals. There is a second: it reads other components' jars too. Of 404 compiled test programs, 290 get other class files when the trees of the library's components are not in the folder.
3. **Nobody records that such a fact was used.** I changed how the library turns a numeral into a number, and compiled the library again. A program compiled before went on printing 7.0. The same text compiled afterwards printed 0.7.
4. **Whether a program is accepted can depend on the folder.** Walk refuses a program on the first run and runs it on the second. A renamed library trait is an error from an empty folder and no error from a filled one. After `fortress disambiguate`, a valid component is refused.
5. **A run that is killed at the wrong moment blocks all later runs.** It leaves half an entry, which counts as valid, until someone deletes it by hand. The message does not name the file.

One thing is better than feared. For 697 test programs, the compiled checker gave the same verdicts and messages in five states of the folder.

**What I recommend**

- **First, make each entry say what it is.** Beside each entry stands a short record: the source that it was made from, the phase that it reached, the library, the build of the compiler, and what else was read to make it. An entry counts only if its record is complete and still true. This ends problems 1 and 5 and half of 4. It needs no decision from you. It is about one piece of work, a **rung**.
- **Second, give components a proper way to pass facts.** When a component has been checked, the compiler writes a small file of facts about it: how its number types take a numeral, which Java method each native operation calls, the fields of each value type. Only one part of the compiler hands these out. If they are missing, they are made. Who read them is recorded. This ends problems 2 and 3. About two rungs.
- **The unboxing work needs both, in that order.** It plans to take native operations and the layouts of value types from other components, by the road that is broken today.
- **Later, make the entries free of the tree's path,** so that all test runs and worktrees can share one compiled library. Today one gate compiles or analyses the library from nothing about a dozen times. After the switch to one library, walk and the compiled path can share one set of trees too.
- **Nothing here changes a decision of yours.** The choice that is yours is which of these rungs go into the next batch.

## 1. What is in the folder, who made it, and why

The folder is `CACHES`, worked out at `repository/ProjectProperties.java:299-302`. With `FORTRESS_LIBRARY=one` it is `default_repository/caches-one/`, a second set of the same folders. The sizes are those of the base build: the prelude's five components compiled, one program walked.

| folder or file | what it holds | files, bytes | made by, when | the reason then | does it hold? |
|---|---|---|---|---|---|
| `analyzed_cache/` | the compiled path's tree of each api (`.tfi`) and component (`.tfs`) after its phases | 11; 13,499,255 | Eric Allen's file repository, 2007-10 (`1575965224`); the name, David Chase, 2008-01 (`965782acbe`) | "for use with the static front end" | yes for apis. A component's tree is read back only by the numeral fold and as a sign that the component is up to date |
| `analyzed_cache/depends/` | for a unit with an `import java`: the Java classes, each with a hash of its public methods' types | 3; 1,464 | David Chase, 2009-01 (`6491c6b529`) | "more dependence checking on foreign imports": a Java class has no usable date | yes. It is the one place that records what was read, by content |
| `interpreter_cache/` | walk's tree of a component after its last rewriting | 14; 12,459,424 | David Chase, 2008-01 (`2b4d10a2de`), for the rewritten tree 2008-10 (`e69f7deda1`) | "Intepreter now runs from caching fortress repository"; "added caching of rewritten AST" | yes |
| `interpreter_parsed_cache/` | walk's tree of each api and component before that rewriting | 30; 16,828,851 | David Chase, 2009-05 (`fd9420c578`), "Split repositories in two" | the two paths have two libraries that share names. Three months earlier, Sukyoung Ryu: "We seem to have an inconsistent cache during ant testing: the compiler tests use ProjectFortress/CompilerBuiltin.String and the other tests use Library/FortressLibrary.String." (`72a4bd3ee1`) | until the switch-over. After it, one library is left |
| `bytecode_cache/` | one jar for each compiled component. Walk also writes a loose class there for a program's own `import java` (`interpreter/env/ClosureMaker.java:47-48`, read) | 5; 430,882 | the name, Michael Spiegel, 2008-06, for walk's name tables; for Fortress code alone since 2009-02 (`022ddcbbce`, Sukyoung Ryu) | the output of the compile | yes, and it is no cache |
| `nativewrapper_cache/` | generated classes between Fortress values and the Java helpers | 19; 64,300 | Christine Flood, 2009-01 (`e5321f202d`), apart since 2009-02 (`022ddcbbce`) | "bytecode_cache for Fortress code and nativewrapper_cache for Java code" | until native operations are emitted directly (P-191) |
| `global.map` | the linker's table of which component implements which api | 4 bytes, empty | Tristan King, 2012-01 (`138d9333c0`) | to configure which component implements which api, after Jean-Baptiste Tristan's "Experimental prototype for a component system" (`8267d2d088`) | empty in practice; kept for R-320 |
| `implementation.stamp` | a hash of the built compiler | 74 bytes | the revival, 2026-10 (`build.xml`, "The caches and the implementation") | to empty the folder only when the compiler changed | yes, but only `ant` and `harness-one.sh` read it |
| `logs/` | the parser's error messages, on their way from the parser to its caller | empty | David Chase, 2010-10 (`d7ce04ade7`) | the same logs lay beside the sources. Two of the four still do (`compiler/Parser.java:352-353`) | no: a file is used to return a value |
| `environment_cache/` | compiled name tables for walk | 0 | Michael Spiegel, 2008-06 (`c15629abf1`) | "compiled top-level environments" | **dead**: its phase is in no phase list, and its reader is behind a switch that is off (`interpreter/env/CUWrapper.java:41`) |
| `presyntax_cache/`, `syntax_cache/` | nothing | 0 | David Chase, 2008-04 (`ad2a47ed42`) and 2008-02 (`1a3411016f`) | planned for the DSL grammars, by the names and commits (inferred) | **dead**: no code names them but the line that makes the folder |
| `optimizedbytecode_cache/` | jars rewritten by the bytecode optimizer | not made | Christine Flood, 2010-03 (`b54ba0abbd`) | "coercion removal, inlining, unboxing" | **dead**: three scripts of `bin/` name it (`runOpt`, `debugOpt`, `runOptCollect`), and the optimizer fails on today's classes (F-502) |

Two more facts from git:

- **The repository's code is the team's, untouched.** The revival changed one file of `repository/` and `linker/`, `ProjectProperties.java`, by 20 lines, for `caches-one` (`git diff --stat a874948ac HEAD`). Its workarounds are outside: the stamp in `build.xml`, and the scripts of section 2.4.
- **The team knew that it was fragile.** "The repository cache/sharing code is DELICATE" (David Chase, `2c69b65e4f`, 2009-02). "Fixed build file to clean the cache under every recompilation" (Eric Allen, `41729bc3a5`, 2009-06).

### What the specification and the team wrote about storing components

- **The model.** Every component is "installed in a persistent database on the system", which "we call a *fortress*". "Components and APIs are immutable objects. A fortress maps names to components" (`Specification/basic/components/overview.tex:55-70`). The text allows "a persistent object database stored in a file system" (`:73-78`).
- **Separation.** "Components never refer to other components directly; all external references are to APIs", so that implementations can be swapped "at will" (`:26-31`). In the code: "this would prevent separate compilation, so don't set things up this way" (`repository/GraphRepository.java:673-674`, dated 6/19/2008).
- **Optimization across components** is foreseen, after linking and hiding: access to the inner apis "inhibits significant cross-component optimization" (`basic/components/advanced.tex`, "Advanced Features of Fortress Operations").
- **Identity.** Each component carries its name, a vendor, the fortress it was compiled on and a unique time stamp. "A fortress does not allow the installation of distinct components with the same name" (`basic/components/apis.tex:181-224`). Chapter 2 says instead that the new one "shadows the old one" (`preliminaries/overview.tex:141-142`).
- **What was tried.** A database under the repository, in June 2009, reached its connection and stopped (`JavaDBRepository.java`, `2071877f3e`). The linker of January 2012 rewrites names in jars and makes no compound component (R-1225).
- **How the tree relates to it.** It is what the 1.0 release cut the model down to, "a hidden persistent cache maintained by the implementation" (`preliminaries/overview.tex:91`). It has none of the model's properties: its objects change in place, carry no identity, and are found by file path. `explorations/reviews/fortresses-intent-2026-11-16.md` holds the full history of the text.

## 2. How it works

### 2.1 Who writes and who reads

Traced with `strace`, for a program `UseShapes` of 13 lines that imports an api `Shapes` (`scripts/e0-trace.sh`, folded):

| command | reads from the folder | writes to it |
|---|---|---|
| `compile`, first time | 4 library apis; `CompilerBuiltin.tfs`, 8.3 MB, for the numerals | trees of the program, of `Shapes`' api and of `Executable`; `UseShapes.jar` |
| `compile`, again | 6 apis and the program's own tree, 1.0 MB | nothing |
| `typecheck`, first time | apis only | the same tree files as `compile`, no jar |
| `run` | the 6 jars | nothing |
| `link` | all of the above, and the 4 library components' trees, 13.6 MB | the missing components' trees and jars; 18 wrapper classes; one api entry for the Java helpers |
| `walk`, again | 32 parsed trees, 16.8 MB, and 15 rewritten ones, 12.4 MB | nothing |
| `parse`, `api` | nothing | logs only |

**Where in the code:**

- *Trees of `analyzed_cache` and `interpreter_parsed_cache`:* written by `CacheBasedRepository.addApi` and `addComponent` (`repository/CacheBasedRepository.java:104-141`), after all phases of the command have passed; read by `getApi` and `getComponent` (`:65-102`), and by `NumeralCoercionFold.cached`.
- *`interpreter_cache`:* `ComponentWrapper` writes it at `interpreter/env/ComponentWrapper.java:112`, before the environment is built that checks the overloading, and reads it at `:53-57`. It is valid if it is no older than the entry of the other folder.
- *Jars:* opened by the code generator at its start (`CodeGen.java:482`), so a compile that stops there leaves an empty jar in the place of a good one. Read by the run's class loader through the class path, and by `ManglingClassWriter.componentJar`.
- *Wrappers:* written by the phase CODEGEN for each Java class that a compiled unit imports (`compiler/phases/CodeGenerationPhase.java:78-99`), again at each compile that meets it.

**What to note:**

- **Walk reads each component twice**, the parsed tree and the rewritten one: 29 MB for a program that prints three numbers.
- **`compile` compiles one component.** It never builds the components that the program needs. `link` does, the library included. From an empty folder, `fortress link UseShapes.fss` built the four library components, `Shapes` and the program, and the program ran (`scripts/e12-link-builds-the-library.sh`). So the five commands of the library order can be one.
- **`run` checks nothing.** It puts every jar of the folder on the class path (`bin/run_classpath`).
- **The api entry for the Java helpers is written and never read.** Its size was 4,837 bytes in the base build and 731,740 after one `link`: it holds what the last command happened to import.

**Which folder a run uses** (read in `build.xml`, `gate.md` and the scripts):

- *The tree's own folder:* every `fortress` command, `junit.sh`, `ant testOnly`, `ant testSpecData` and the gate's atomic runs. So what `testSpecData` walks over depends on what ran in that tree before.
- *A folder of their own, empty at the start:* each JVM of `testFast` and `testSystem`, the count stage, the distance stage, each side of the byte oracle, and each program of `mg-run.sh`.
- *A folder of their own, a copy:* step 7 of the gate, `mg-compiled.sh` and `old-fortress.sh`. *Kept between calls:* `harness-one.sh`.

### 2.2 Names and contents

- A tree's name is the unit's name and 31 bits of a hash of its source's **absolute path** (`compiler/NamingCzar.java:263-265`). The tree also holds that path in its positions. So an entry is good for one checkout at one place on the disk.
- A jar's name is the component's name **alone** (`compiler/codegen/CodeGen.java:482`).
- A tree is a text dump made by reflection. It is written in place, with no temporary file (`nodes_util/ASTIO.java:115-120`), as are jars, wrappers and `global.map`.
- An entry holds nothing about itself: not its phase, not the library, not the compiler, not the date or content of its source.

**Is a tree that is read back the tree that was written?** Yes, but for one known fault. I wrote and read back 418 units, the prelude and the test programs, and compared 2.8 million nodes, every field by reflection. Only each node's random number differs (`scripts/RoundTrip.java`). And 404 programs compiled against apis analysed in the same JVM gave the jars that they give against apis read from the folder (`scripts/e3-freshapis.sh`). The known fault is the parentheses of a DSL grammar's template (R-1468). My units held no such template.

### 2.3 How an entry is judged valid, and what that does not promise

A tree is valid if no source that it depends on has a **later date** than the entry's file. It depends on its own source and on the sources of the apis that it imports, at any depth (`GraphRepository.java:576-640`). For Java classes, the hash in `depends/` is compared (`ForeignJava.java:644`).

So a valid entry does **not** promise that:

- a jar exists, or that the jar there was made from this source;
- the entry went through all phases;
- the source is the one that it was made from: an older file goes unseen;
- the compiler that made it is today's: `ant` compares the stamp for the two default folders, `harness-one.sh` for its own, and no `fortress` command does;
- it was made with the library that is selected now;
- the facts that its class files took from other components still hold;
- the file is complete;
- an api that a root api of the library imports is unchanged (3.2, item 3).

**What happens then:**

| the entry is | what the reader does |
|---|---|
| missing or stale, asked for through the repository | the unit is analysed again. Right |
| missing or stale, read by the numeral fold or by the frames | the code generator does without it. Silent |
| missing, a jar | `compile` says nothing and exits 0. `run` stops: "Could not load" |
| half written | taken as valid. Each later run stops with "bug! Error reading node type ...", until the file is deleted by hand |
| written by two processes at once | not run, since one JVM at a time was allowed. By reading, a reader can meet a half-written file, and two writers mix their bytes. The project's rule, one folder for one agent, avoids it |

**The question "is this fresh?" is answered in eight places**, each in its own way: `GraphRepository.java:244`, `:283` and `:614`; `DerivedFiles.java:35`; `NumeralCoercionFold.java:114`; `ManglingClassWriter.java:107`; `ForeignJava.java:644`; and the macros of `build.xml`. P-204 is about such decisions.

### 2.4 What the project built around it

- `build.xml` empties two folders when the compiler changed.
- `harness-one.sh` keeps a folder of its own under a key of its own: the stamp and a hash of all library sources. It is the best validity test in the project.
- `seed-worktree.sh` renames each tree and rewrites the paths inside, for a new worktree.
- `old-fortress.sh`, `mg-compiled.sh`, `suite-compiled/run.sh` and `junit.sh` copy or prune folders, so that no run meets another's entries.
- The five commands of the library order, and the check that five jars are there.

**The price, counted by reading `gate.md`, `build.xml` and the scripts.** One gate after a change of the compiler builds from an empty folder: the prelude four times (the library order, and the tracks compiler, othercompiler and library); the one library's fourteen components twice (the onelibrary track, step 7), and checks them in the count and distance stages; and walk's library five times (the four shards of `testSystem`, and `testSpecData`). That is thirteen times for the same sources and the same compiler.

## 3. Where a result depends on the folder

Every item is a run at `e95e207f4e`, unless it says "read".

### 3.1 The class files

**1. The numerals (R-1576, R-1540), now counted.** I compiled the 697 single-component programs of `compiler_tests/` in five states of the library's entries (`scripts/e2-states.sh`, `e3-freshapis.sh`). 404 compile. The other 293 are refused, in every state alike; many are tests of a refusal.

| state of the folder | jars that differ, of 404 | classes, of 5,046 | verdicts and messages that differ, of 697 |
|---|---|---|---|
| without the library components' trees | 290 | 689 | 0 |
| without the library's jars | 15 | 16 | 0 |
| without both: only the apis, all that the specification lets a compile see | 292 | 692 | 0 |
| the apis analysed anew instead of read | 0 | 0 | 0 |

The library itself depends on the order too. `link` compiles `CompilerLibrary` before `CompilerBuiltin`, and the library order after it: 67 of its 213 classes differ, by the numerals.

**2. The second road: other components' jars.** The JVM wants to know, where two branches meet, the common class of the two values. The code generator looks the class up in the other component's jar (`compiler/codegen/ManglingClassWriter.java:102-124`), again around the repository. F-537 saw this for a cold build of the library. It holds for any program:

    compile UseShapes, then Shapes:   stack = [ class java/lang/Object ]
    compile Shapes, then UseShapes:   stack = [ class Shapes$Shape$DefaultTraitMethods ]

Both run alike, and so do the 15 programs above, each run with both of its jars.

**3. A used fact is not recorded.** `scripts/e10-coercion-body.sh`, over a copy of the library. `Seven` and `Later` are one text, `x: RR64 = 7`.

    $ fortress run Seven          -> 7.0
    (RR64's coercion edited to divide by the radix; fortress compile CompilerBuiltin.fss)
    $ fortress compile Seven.fss ; fortress run Seven     -> 7.0
    $ fortress compile Later.fss ; fortress run Later     -> 0.7

So the note of R-1576, "both forms run alike", holds only while the library does not change. This is the fault that matters most for the unboxing work: a wrong layout would be a crash or a wrong value.

### 3.2 The verdicts

1. **Walk's overloading check (R-342).** A trait `Money` with its own `+` (`programs/walk/Coins.fss`): over a filled folder it prints 3. Over an empty one it is refused at load. The second run there prints 3. The cause, found since, is in the row (R-342).
2. **Entries of an earlier phase.** `disambiguate`, `grammar`, `desugar` and `typecheck` write the same files as `compile`. After `fortress disambiguate UseLengths.fss`, the valid component `Lengths` is refused, "does not define all declarations". After `disambiguate Lengths.fsi`, the checker dies with a `MatchError` (`scripts/e1-names-and-states.sh`, 4).
3. **The library's root apis never go stale.** `CompilerBuiltin.fsi` imports `StandardTotalOrder` from `CompilerAlgebra.fsi`. I renamed it there. From the filled folder the compile passes. From an empty one: "Attempt to import StandardTotalOrder from the API CompilerAlgebra which does not declare StandardTotalOrder", 3 errors (`scripts/e5-roots.sh`). The line that recorded this dependency is commented out (`GraphRepository.java:155`), since `f86b10acf5` of 2009-07-14, a commit of "various refactorings", with no reason given. Under walk, `FortressLibrary`'s api entry stays in the same way after an edit of `Stream.fsi`.
4. **Known:** R-1604 (a type taken for another; which one depends on the apis' entries) and R-1468 (a grammar's second program is refused). R-1131 stays open for this reason: the checker may not look at another component, since what it finds hangs on the order of the compiles.

### 3.3 What runs

1. **Edit, `typecheck`, `compile`, `run`: the old program.** R-757 knew the case with no jar, which stops. With an older jar in place, it runs, in silence.
2. **Two programs of one name.** `a/Twin`, `b/Twin`, `a/Twin` compiled again: `run` prints "the program of folder b". The third compile wrote nothing.
3. **An older file.** After `cp -p` of an older `Step.fss`, `compile` writes nothing and `run` prints the replaced text.
4. **A component edited, its user compiled.** `compile` of the user exits 0, and the old body runs. `link` builds the edited component (`e12`: 42, then 1042). By the specification, `compile` compiles one component, so this is a rule to know, not a defect.
5. **One private folder, two libraries.** `Greeting` compiled with the prelude, with the one library, and with the prelude again: the folder keeps the one library's jar, and the last compile says nothing (`scripts/e7-both-libraries.sh`).

### 3.4 The errors

- **A half entry** (`scripts/e8-torn.sh`). Walk was killed while it wrote `FortressLibrary`'s api entry. The next two walks: "bug! Error reading node type FnHeader", exit 1. With `CompilerBuiltin`'s tree cut in half, a compile prints `java.io.EOFException` three times, exits 0 and writes other bytecode.
- **A helper's method renamed** (`scripts/e11-helper.sh`). `compile` exits 0, and `run` dies with `NoSuchMethodError`. From an empty folder the compile refuses: "names no static helper". The hash in `depends/` leaves out the names (`ForeignJava.java:419-436`).
- **The folder is worked out twice**, in Java and in two shell scripts. With `JAVA_FLAGS="-Dfortress.caches=F"`, the example in `default_repository/configuration`, `compile` writes to F and `run` looks elsewhere: "Could not load Step".

### 3.5 Cache or interface?

| used as | what | sound? |
|---|---|---|
| a saving of work | the apis' trees; walk's two sets of trees | in idea yes; the faults are in the validity test |
| the product of a compile | jars, wrappers, `global.map` | yes, but the folder and the tools treat them as deletable |
| **an interface between components** | a component's tree, for the numerals; a component's jar, for the frames; planned: native operations and value layouts | **no**: no reader's contract, no error, no record |
| a way to return a value inside one program | the parser's four logs | no; two runs of one parse share them (read) |

## 4. What it should be

### 4.1 The rule

1. **Deleting an entry may cost time. It never changes a result.**
2. **An entry counts only if a new compile would make the same one now.**
3. **Only the repository reads the folder.** The code generator, the checker and walk ask it for a unit's tree, facts or jar. They never build a file name.
4. **What was read is recorded, by content.**

### 4.2 The ways to do it

The comparisons with other compilers are from my general knowledge, not from this repository.

**A. Mend each fault where it is.** Check the jar, write to a temporary file, restore the edge, add a phase to the name, and so on.
- *Costs* about 1 rung. *Makes possible* nothing new: the next road around the repository has the same faults. *Deletes* nothing.

**B. A record for each entry.** The record holds: the format's version; the compiler's stamp; the library; the phase reached and the settings that change the tree; a hash of the source; each thing that was read, with its hash; the hash of the jar. It is written last, by a rename. One function answers "is it valid?".
- *Costs* about 1 rung. To hash all library sources is to read 1.4 MB, and date and size can stand in for the hash, as in git's index.
- *Representation work:* it gives the record that says who used which layout. *Switch-over:* neutral. The stamp also makes a private folder safe.
- *Deletes* the stamp macros of `build.xml`, `harness-one.sh`'s key, the pruning in `junit.sh` and `suite-compiled/run.sh`, and most of the rules in the skill (section 7).

**C. B, and a file of facts for each component.** OCaml has this: a `.cmx` file beside the interface `.cmi`. It also had our defect: without the `.cmx`, the caller is silently compiled worse. OCaml then added a warning, and its linker refuses files that "make inconsistent assumptions". GHC's `.hi` files record the hash of each thing used.
- *What it changes.* A compile gets two halves: **check**, which needs only apis, and **generate**, which needs the facts too. The facts are written at the end of the check. If generating needs another component's facts, the repository gets them, and checks that component first if it must.
- *This answers the question that RANKED left open, from which tree the facts are made: from the checked tree.* `FortressBuiltin` and `FortressLibrary` need each other's facts, but there is no circle, since a check reads apis alone. The trace of `typecheck` shows that, and so do the 697 equal verdicts.
- *If no component implements the api,* the caller uses the plain form, the call or the box, and the record says "no facts of X". The result then follows from the sources, not from the folder.
- *Costs* about 2 rungs after B. And from an empty folder, the first program with a numeral has the library's component checked before it, where today it silently gets the worse code. *Representation work:* it is the road that Q4 of `01-table-and-codegen.md` and the value layouts need. *Switch-over:* the fourteen components then compile alike in any order.
- *Deletes* `NumeralCoercionFold.cached` and `ManglingClassWriter.componentJar`. A program with a numeral no longer reads the library's tree, 8.3 MB or 30.6 MB (F-583).

**D. A store named by content, the designers' fortress.** An entry's name is the hash of everything that it was made from. Entries never change. A table maps names to them. Nix, Bazel and Unison work so.
- *Costs* 3 to 4 rungs, my guess. The absolute paths must leave the trees first. *Makes possible* sharing across worktrees and processes with no copying, and the specification's `upgrade` and `link`. *Deletes* seeding, private folders and dates.
- B's record holds the same hashes, so B and C are steps on this road.

**E. Generate at link time.** `compile` only checks. Code is made for a whole program when it is linked.
- *Makes possible* the most for the representation work: every layout is known. *Costs* the most: each command, test and script changes its meaning, and `FortressLibrary` alone generates 1,575 classes, so the result must be cached all the same. With C's two halves, this stays possible later.

**F. A shared library folder that is only read.** Lookups go through a list of folders, and writes go to the last. It needs B and trees free of absolute paths.
- *Costs* about 1.5 rungs. *Deletes* the translation in `seed-worktree.sh`, `old-fortress.sh`'s copy, and about eight of the gate's thirteen builds of the library.

**Ruled out, or settled already:**

- **A compiler process that stays alive** and holds the trees in memory: P-150.
- **No facts between components, and the JVM's inliner does the rest:** P-191 has the code generator emit a native operation itself, so that the inliner's budget goes to the program.
- **The class loader alone decides layouts:** P-191 and P-192 give the table to the code generator, and to the loader for stamped classes.
- **A built-in list of what the library's types do**, in place of reading their coercions: P-174, P-176 and P-190.
- **An api must state every field of a value type:** the specification lets a component keep fields to itself (`basic/components/source-code.tex:459-460`), and P-193 keeps layouts out of a program's sight. `RANKED.md`, section 7, settled this.
- **Mending the prelude's own text** to hide the order: P-38. All rungs below change the compiler alone.

### 4.3 Recommendation: B, then C, with F and the merge of the paths later

| | rung | size (my judgement) | after | closes |
|---|---|---|---|---|
| **S1** | **Each entry gets a record, and one function judges it.** Written by rename. A jar belongs to one record. An unreadable entry is a missing one. The root apis get their edges. The Java hash takes the names. Java and the two scripts work out the folder by one rule. | 1, perhaps 1.5 | nothing | R-757 and draft rows 3 to 10 |
| **S2** | **Check and generate are two steps, and a component publishes its facts**: at first the numeral coercions and the class headers for the frames. Each reader goes through the repository, and the record names what was read. `run` refuses a jar whose record names other facts than the ones beside it. | 2 | S1 | R-1576, R-1540, draft rows 1 and 2; makes R-1131's refusal possible, in the second step |
| **S3** | **What a tree loses**: a grammar's template keeps its parentheses, and `RoundTrip` becomes a unit test over the library and a grammar. | 0.5 | nothing | R-1468 |
| **S4** | **Native bindings and value layouts join the facts.** | inside the unboxing rungs C2a and C6 | S2 | the representation design's risk 13 |
| **S5** | **Trees without absolute paths, and a shared library folder.** | 1.5 | S1 | most of seeding |
| **S6** | **One set of trees for both paths.** `caches-one`, `interpreter_parsed_cache` and the variable go. | 0.5 to 1 | the switch-over, and walk running the checker (P-12) | |
| **S7** | **The dead folders go**, with their scripts and the parser's logs. | 0.25 | rides with the dead-code rung | |

- **S1 and S2 come before the unboxing work.** S1 comes first because S2's record of what was read *is* S1's record.
- **For the first unboxing rung, C2a, there is a way to start without S2:** leave out Q4, the caller that emits another component's native operation. A call of the other component's unboxed method needs only the types in the api. This is my reading of the design, not a run. Q4 and a program's own value types (C6) do need S2.
- **How S1 shows that it is right.** The scripts here become tests: each must print the new program, or an error. The byte oracle must show no change.
- **How S2 shows that it is right.** `e2-states.sh` must print 0 in each row, and `UseShapes` one class file in both orders. The byte oracle will show the library's 34 numeral places of `FortressBuiltin`, the frames that name a class instead of `Object`, and nothing else.
- **A swapped implementation.** The specification lets another component implement an api. The record names the component that the facts came from, found by the linker's own function (`Linker.whoIsImplementingMyAPI`). Another one there makes the user stale. So "swapping at will" stays true, at the price of a compile.
- **The text of the specification stays true.** Chapter 2 says that a run uses the compiled code "even if modifications have been made to the source file" (P-179's revision). S2 compares jars with jars, never with sources.

## 5. The findings, sorted by what each needs

**A fix that needs no decision** (S1, S3, S7, and small ones)

- R-757 and its silent form; two programs of one name; the older file; entries of an earlier phase; half entries; the root apis' edges; the renamed helper; the folder worked out twice; one folder for two libraries.
- R-1468. The four dead folders, the entry that is never read, the logs.
- Now, with no code: the skill can teach `fortress link P.fss` in place of the library order and of the steps "after an edit of the library" (section 7).

**A design to be made first**

- **S2.** Its data is mostly decided above. A short probe should settle three things: the form of a coercion's body in the facts file (the two libraries hold 20 coercions of a natural numeral: 14 bodies are just `v`, 4 call one Java method, and `QQ`'s and `AnyIntegral`'s compute); whether the headers for the frames come from the facts or from the api; and what `OneLibraryComponents.test` costs when checking and generating are apart.
- **R-342.** Corrected on 2026-12-22, after climb batch 42d: the check runs at every load, but it compares two operators' fixities by identity, so it misses a pair read back from the cache. The repair compares them by `equals`, after R-1520's (R-342). It would refuse programs that load today. First count them: each program of `tests/`, the demos and microGPT, each from an empty folder.
- **S5.** Which root a path is relative to, and how a message prints it.

**A finding that would change a decision of the curator:** none. I looked at P-12, P-37, P-38, P-58, P-150, P-174, P-176, P-179, P-190 to P-193, P-198, P-204 and P-206. What remains his is the plan: whether S1 and S2 enter the next batch, question 1 of `RANKED.md`.

## 6. What changes in `RANKED.md` and `phases.md`

- **Item 5** (a component publishes only its interface, rung 10, 2 rungs) stands, and is worse than stated. There are two side roads, not one. The unrecorded use changes a program's output, not only its bytes. The open question of section 5, from which tree, has an answer: the checked one.
- **Item 21 b** (a cache entry does not say which phase wrote it, 0.5, in the part that "the optimization work can start without") must move up, before rung 10, and grows to 1 or 1.5. It is the record that rung 10 needs, and three of its faults run a wrong program in silence.
- **Item 22**, the dead code: add the four folders, `bin/runOpt`, `bin/debugOpt`, `bin/runOptCollect` as far as they serve `optimizedbytecode_cache`, and the entry for the Java helpers.
- **`phases.md`, section 3**, lists "The repository's staleness by dates over the api graph, and `implementation.stamp`. They work." They do not: 3.2 items 2 and 3, 3.3 items 1 to 3.
- **`phases.md`, finding 6**, asks for a read-back test. `RoundTrip.java` is one, and finds nothing new outside grammars. So the trees' format can stay.

## 7. Passages of the skill that a sound architecture makes unnecessary

After **S1**:

- `build-and-caches.md`: "The cache entries that the edited code wrote are stale too, and no entry notices it ..." to "the build deletes the caches when the implementation changes"; in "The caches", the warning to set the variable and not the property; in "Building", the bullets on the stamp and on `ant cleanCache`; all of "Symptoms of a skipped step"; "If you delete a component's jar ..."; "A library compile that failed or was killed ...".
- `compiler.md`: "A failed compile of a program leaves a 0-byte jar"; "Nothing checks the caches against the compiler that wrote them ... Give each run a fresh copy of the caches".
- `worktrees.md`: the last paragraph, on `FORTRESS_CACHES` beside `-Dfortress.caches`.
- `tests-running.md`: "It removes the named components' entries ..."; the paragraph on `harness-one.sh`'s cache and `COLD_CACHE=1`; `-Dfortress.junit.reset=false`.

With **`fortress link`** taught, today: `build-and-caches.md`, "The library order" and most of "After an edit of the library"; `gate.md`, step 3's library order. One limit: `link` builds what the program imports, so `CompilerSystem` only for a program that imports it.

After **S2**, outside the skill: the notes in F-347 and F-354 on the state of the folder.

After **S3**: `compiler.md`, "The first compile of such a program in a caches folder passes, and the next one fails."

After **S5**: `SKILL.md`, "So the entries of a tree copied to another path must be renamed and rewritten"; `worktrees.md`, "Seeding a worktree", from "The script also copies ..." on, and the copy in "Running the old code"; `gate.md`, the two copies of step 3; `tests-running.md`, "Each JVM keeps its caches in a folder of its own ...".

After **S6**: `build-and-caches.md`, the paragraph on `caches-one`; in `SKILL.md`, the four folders become two.

After **R-342's** repair: `revival-changes.md`, "walk refuses a program's operator ... only with an empty cache"; `interpreter.md:122`, "It does so only when it analyses the library".

## 8. The gap ledger

### Draft rows

The ledger holds them as R-1610 to R-1619, in this order. There, rows 1, 3, 5 and 10 name the script that shows the gap as their reproducer. Each was run at `e95e207f4e` through the scripts beside this report. The ledger's sections: rows 1 and 2 in "12. The compiled path: constructs, crashes and the switch-over", the others in "14. Contracts, tests and tools".

Row 1, in the ledger as **R-1610**:

```
| ? | on the compiled path a component's class file depends on whether the jar of a component whose api it imports lies in `bytecode_cache` when it compiles: the stack-map frame at a join of two types of the other component names their common class with the jar there, and `java/lang/Object` without it | NEGATIVE-VERIFIED | implementation gap (codegen) | silent | `explorations/reviews/disk-caches-2026-12-22/programs/order/UseShapes.fss` | probe disk-caches-2026-12-22 | siblings: 1576, 1540. At e95e207f4e: `UseShapes` compiled before `Shapes` and after it gives two `UseShapes.class`, 1,932 and 1,948 bytes; both print 9, 4, 42. Without the library's five jars, 15 of 404 compiled tests differ, and run alike. Cause: `ManglingClassWriter.componentJar` (`compiler/codegen/ManglingClassWriter.java:102-124`) reads the jar around the repository, and a missing one answers `Object`. No dependency is recorded. Workaround: compare jars compiled from folders in one state. |
```

Row 2, in the ledger as **R-1611**:

```
| ? | a compiled program keeps the constant that its numeral was folded to when the library component whose coercion body gave it changes and is compiled again: `fortress compile` of the program writes nothing, and it runs with the old value beside a new program with the new one | NEGATIVE-VERIFIED | implementation gap (codegen) | silent | `explorations/reviews/disk-caches-2026-12-22/scripts/e10-coercion-body.sh` | probe disk-caches-2026-12-22 | siblings: 1576. At e95e207f4e, over a copy of the prelude: `x: RR64 = 7` in `Seven`, then `RR64`'s coercion edited to divide by the radix and `CompilerBuiltin` compiled: `Seven`, compiled again, prints 7.0, and `Later`, the same text, 0.7. `NumeralCoercionFold.cached` (`compiler/codegen/NumeralCoercionFold.java:108-124`) tells the repository nothing, and a component's staleness follows apis alone (`repository/GraphRepository.java:576-640`). Any fact read from another component's tree has the same fault. |
```

Row 3, in the ledger as **R-1612**:

```
| ? | a compile of one of two programs of one name, in two folders, leaves the other's jar in place and exits 0, so `fortress run` runs the wrong program: `a/Twin`, `b/Twin`, then `a/Twin` compiled again, prints b's text | NEGATIVE-VERIFIED | implementation gap (tools) | `preliminaries/overview.tex`, "The Fortress Programming Environment" | `explorations/reviews/disk-caches-2026-12-22/programs/twin/a/Twin.fss` | probe disk-caches-2026-12-22 | siblings: 757. The chapter: the newly installed component "shadows the old one". An entry of `analyzed_cache` is named by the component and a hash of its source's path (`compiler/NamingCzar.java:263-265`), its jar by the component alone (`compiler/codegen/CodeGen.java:482`), and the repository never looks at the jar. Run at e95e207f4e (`scripts/e1-names-and-states.sh`, 1). Workaround: a caches folder for each program, as `mg-compiled.sh` does. |
```

Row 4, in the ledger as **R-1613**:

```
| ? | a source replaced by a file with an older date is taken as unchanged: `fortress compile` writes nothing and exits 0, and `fortress run` runs the program that was there before | NEGATIVE-VERIFIED | implementation gap (tools) | silent | `explorations/reviews/disk-caches-2026-12-22/scripts/e1-names-and-states.sh` | probe disk-caches-2026-12-22 | siblings: 757. At e95e207f4e: `Step.fss` compiled and run, then replaced by `cp -p` of an older file, then compiled, exit 0, and run: it prints the replaced text. An entry holds nothing of its source but the path; the test is `youngest source > entry` by file dates (`repository/GraphRepository.java:614`), so `mv`, `cp -p` or an unpacked archive goes unseen, on both paths by reading. Workaround: `touch` the source. |
```

Row 5, in the ledger as **R-1614**:

```
| ? | `fortress compile` reads back an api's entry that an earlier phase left, as if it were finished: after `fortress disambiguate` of a component or an api whose api declares a type alias, a valid component is refused, "does not define all declarations", or the checker dies with a `MatchError` | NEGATIVE-VERIFIED | implementation gap (tools) | silent | `explorations/reviews/disk-caches-2026-12-22/programs/alias/UseLengths.fss` | probe disk-caches-2026-12-22 | siblings: 757. At e95e207f4e (`scripts/e1-names-and-states.sh`, 4): without the `disambiguate`, `Lengths` and `UseLengths` compile and print 42. The commands `disambiguate`, `grammar`, `desugar` and `typecheck` write the same files of `analyzed_cache` as `compile` (`Shell.java:74-75`, `repository/CacheBasedRepository.java:104-141`), and no entry says which phase it reached; the alias is expanded in a later phase. Workaround: a caches folder of its own for each of these commands. |
```

Row 6, in the ledger as **R-1615**:

```
| ? | the entry of a root api of the library is never made again when an api that it imports changes: with `StandardTotalOrder` renamed in `CompilerAlgebra.fsi`, which `CompilerBuiltin.fsi` imports by its old name, a compile from a filled folder passes, and one from an empty folder reports 3 errors | NEGATIVE-VERIFIED | implementation gap (tools) | silent | `explorations/reviews/disk-caches-2026-12-22/scripts/e5-roots.sh` | probe disk-caches-2026-12-22 | At e95e207f4e. The roots, which every unit depends on (`compiler/WellKnownNames.java:114-137`), are `CompilerLibrary`, `CompilerBuiltin`, `CompilerAlgebra` and `AnyType`, or `FortressLibrary`, `FortressBuiltin` and `AnyType`. Their nodes get no edge: the line is commented out (`repository/GraphRepository.java:155`) since the team's f86b10acf5 of 2009-07-14, with no reason. Under walk, an edit of `Stream.fsi` leaves `FortressLibrary`'s api entry. Workaround: `touch` the root apis after an edit of an api that they import. |
```

Row 7, in the ledger as **R-1616**:

```
| ? | a cache entry that its writer did not finish stops every later run that reads it, with a message that names no file, until it is deleted by hand: walk killed while it writes `FortressLibrary`'s api entry, then walk twice, "bug! Error reading node type FnHeader", exit 1 | NEGATIVE-VERIFIED | implementation gap (tools) | silent | `explorations/reviews/disk-caches-2026-12-22/scripts/e8-torn.sh` | probe disk-caches-2026-12-22 | siblings: 1576. At e95e207f4e, one SIGKILL under walk, and entries cut in half: an api's or the program's own entry stops `compile` ("Error reading node type Param"), `FortressLibrary`'s two trees stop walk, and `CompilerBuiltin`'s tree makes the numeral fold print `EOFException` and compile other bytecode, exit 0. `ASTIO.writeJavaAst` writes in place (`nodes_util/ASTIO.java:115-120`), and the new date makes the entry valid. A second process that reads meanwhile can meet the same (no run). Workaround: delete the entry. |
```

Row 8, in the ledger as **R-1617**:

```
| ? | a helper's method renamed at the same signature is not seen as a change of the helper class: `fortress compile` of a program that binds it writes nothing and exits 0, and the run dies with `NoSuchMethodError`, where a compile without the program's entry refuses, "names no static helper" | NEGATIVE-VERIFIED | implementation gap (tools) | silent | `explorations/reviews/disk-caches-2026-12-22/scripts/e11-helper.sh` | probe disk-caches-2026-12-22 | At e95e207f4e, with a helper class of the probe's own. `ForeignJava.subsetHash` (`repository/ForeignJava.java:419-436`) hashes the types of each public method, not its name. A changed result type is seen. `ant compileAll` hides it in the tree's own caches, which it empties when a helper changes; a private folder keeps it. Repair: hash the name too. |
```

Row 9, in the ledger as **R-1618**:

```
| ? | the caches folder is worked out twice, by Java and by two shell scripts, and they differ: with `JAVA_FLAGS="-Dfortress.caches=F"`, the form that `default_repository/configuration` prints as its example, a compile writes to F, and `fortress run` looks in the default folder, "Could not load Step" | NEGATIVE-VERIFIED | implementation gap (tools) | silent | `explorations/reviews/disk-caches-2026-12-22/scripts/e1-names-and-states.sh` | probe disk-caches-2026-12-22 | siblings: 757. At e95e207f4e (the script's 5). `ProjectProperties.CACHES` (`repository/ProjectProperties.java:299-302`) reads the property, the variable, then the configuration files, `.fortress/` and `~/.fortress/` among them; `bin/fortress_classpath` and `bin/run_classpath` read only the variable. The same split holds for `-Dfortress.library=one`. Workaround: set `FORTRESS_CACHES` and `FORTRESS_LIBRARY`. |
```

Row 10, in the ledger as **R-1619**:

```
| ? | one private caches folder used with both libraries can keep a jar of the other library: a component compiled with the prelude, with `FORTRESS_LIBRARY=one`, then with the prelude again leaves the one library's jar, and the last compile writes nothing and exits 0 | NEGATIVE-VERIFIED | implementation gap (tools) | silent | `explorations/reviews/disk-caches-2026-12-22/scripts/e7-both-libraries.sh` | probe disk-caches-2026-12-22 | siblings: 757. At e95e207f4e: `Greeting.jar` has 552 bytes after the first compile, 536 after the second and the third. The two libraries' api entries lie side by side in the folder, so after one compile with each both look current, and no entry of a program says which library it was compiled with. The default folders are apart (`repository/ProjectProperties.java:299-302`), so only a folder named by `FORTRESS_CACHES` meets this. The switch-over ends it. Workaround: one folder for each library. |
```

### Rows that this work changes

The ledger holds these changes. R-1540's claim now covers both libraries.

**R-757**, its new line, to which the ledger adds the siblings R-1612, R-1613 and R-1614. The silent half is new:

```
| 757 | `fortress compile` never looks at the jar: after `fortress typecheck` of the same file it writes none and exits 0, so with an older jar there, a program edited, type-checked, compiled and run prints what it printed before the edit, and with none, `fortress run` stops, 'Could not load P' | NEGATIVE-VERIFIED | implementation gap (tools) | silent | `explorations/reviews/disk-caches-2026-12-22/scripts/e1-names-and-states.sh` | climb batch 17 rung A | siblings: 1242. The silent half at e95e207f4e (the script's 2): `Step` compiled, edited, `typecheck`, `compile`, exit 0, `run`: the old text. The other half at 3aea3da53, also with the jars deleted and the analysis cached: five prelude compiles exit 0, no jar. `repository/GraphRepository.java:283` takes a component whose `analyzed_cache` entry is no older than its source as done, and `isStale` (`:614`) compares source dates and foreign classes, never the jar. Workaround: compile before any typecheck of the file; else `touch` it. |
```

- **R-1576**: "Both forms run alike" holds only while the library's body does not change (draft row 2). The count, for its notes: 290 of 404 programs of `compiler_tests/`.
- **R-1540**: the prelude has the same fault. `fortress link` compiles `CompilerLibrary` before `CompilerBuiltin`, and 67 of its 213 classes differ from the library order's (`scripts/e12-link-builds-the-library.sh`).
- **R-342**: it has a reproducer again, `programs/walk/Coins.fss`, run by `scripts/e4-walk.sh`.
- **R-1242** (five compiles, exit 0, no jar): not met again, and still without a cause. Draft row 7's cut entries and R-757 both leave a jar missing, but neither fits what the row tells.

## 9. Hand-overs

**Defects.** The ten draft rows and R-757. Read in the code, and no run shows them:

- Two processes that share a folder can read each other's half-written entries (`nodes_util/ASTIO.java:115-120`), and two that parse one file share the four log files, so one can delete the other's errors before they are read (`compiler/Parser.java:352-377`).
- In a cycle of api imports, `isStale` can answer for a unit before the units that it depends on are judged, and keeps that answer (`repository/GraphRepository.java:609-655`).
- `global.map` writes each length as one byte (`linker/RepoState.java:127-160`), so a table of more than 255 entries does not read back.

**Sentences of the specification made false.** None: nothing was changed. One contradiction stands in the text: `basic/components/apis.tex:210` forbids two components of one name in a fortress, and `preliminaries/overview.tex:141-142` lets the new one shadow the old. The tree does neither (draft row 3). P-179 keeps the second as it stands.

**Decisions.**

- *The size of the count.* I took each program of `compiler_tests/` that exports `Executable`, has no `import` and is no `XXX` test, 697 of them, in one JVM for each state. The alternative was a JVM for each compile, at about four times 700 starts. F-354 says that what else a JVM compiled does not change a jar.
- *Not run:* two compilers at once in one folder, since the brief allows one JVM at a time; and the one library's folder in the five states, since the base build holds none of its jars. R-1576 shows the numerals there.

**For FACTS.** The record holds them so: item 1 is F-588; item 2 is in F-449, with a word in F-100; item 3 is F-590; item 4 is in F-354 and F-588; item 5 is in F-589, the rule by which an entry counts as valid; item 6 is F-591. F-347, F-521, F-113 and F-269 took the findings that touch them.

1. **The check of a component reads the apis' entries alone.** `fortress typecheck` of a program opens no component's tree and no jar. Path: the compiled path. Limit: one program, on the prelude; that verdicts do not change without the trees and jars is shown for 697 programs. The choice that a worker would get wrong: thinking that two components that use each other must be compiled in an order before facts can pass between them. Evidence: `scripts/e0-trace.sh`, and `e2-states.sh`. Detail: section 2.1 and 3.1.
2. **`fortress link P.fss` builds from an empty folder all that `P` needs, the library too, and builds an edited component again.** Limits: the prelude; `CompilerSystem` only where it is imported; its jars differ from the library order's by the numerals (R-1540). The choice: running the five commands of the library order. Evidence: `scripts/e12-link-builds-the-library.sh`. It adds to F-449. Detail: section 2.1.
3. **A cache entry of a tree loses nothing but a DSL template's parentheses.** 418 units, 2,825,555 nodes, every field but the node's random number. Limits: the compiled path's trees after all its phases, on the prelude; one unit held a grammar, and none a template with a gap in parentheses (R-1468). The choice: blaming the text form of the entries for a difference between two runs. Evidence: `scripts/e9-roundtrip.sh`. Detail: section 2.2.
4. **Of 404 programs of `compiler_tests/`, 290 get other class files without the library components' trees, 15 without the library's jars, none with the apis analysed anew; no verdict or message of 697 changes.** At `e95e207f4e`, on the prelude. The choice: comparing jars made from folders in unlike states. Evidence: `scripts/e2-states.sh` and `e3-freshapis.sh`. Detail: section 3.1. It extends F-347 and F-354, whose "both running alike" needs the limit of draft row 2.
5. **The api entry of a root api of the library is never stale by an api that it imports.** Draft row 6. The choice: trusting a warm compile after an edit of `CompilerAlgebra.fsi`, `Stream.fsi`, `FlatString.fsi` or `String.fsi`. Evidence: `scripts/e5-roots.sh`. Detail: section 3.2.
6. **Four folders of the caches hold nothing and serve nothing**: `environment_cache`, `presyntax_cache`, `syntax_cache` and `optimizedbytecode_cache`; and `com.sun.fortress.nativeHelpers-*.tfi` is written and never read. Read in the code, and seen empty or unread in the runs. If no later work asks for it, the dead-code rung makes this fact needless. Detail: section 1.

**The map.** `coordinator/map/modules-and-phases.md`, B.10, says that an entry's hash is of "the source directory path". It is of the source file's own path: an api and its component get two hashes (`AnyType-7b388a0b.tfi`, `AnyType-7b388a15.tfs`).

**Commands.**

- `fortress link P.fss` in place of the library order (above).
- `scripts/tally.py STRACE FOLDER` lists by folder what a command traced with `strace -f -e trace=openat,creat,unlink,rename` read, wrote, missed and deleted.
- `scripts/BatchCompile.java` compiles a list of programs in one JVM.
- `FORTRESS_SOURCE_PATH=";.;<copy>/LibraryBuiltin;<copy>/Library;<copy>/test_library"` runs a build over an edited copy of the library, with the build's own tree unchanged.

**Rules for the skills.**

- After `typecheck`, `disambiguate`, `grammar` or `desugar` of a file, `compile` can say nothing and leave the old jar. Use a private folder for these commands, or `touch` the file. (R-757, draft row 5)
- After `mv`, `cp -p` or an unpacked archive, `touch` the source. (Draft row 4)
- "bug! Error reading node type ..." after a killed run means a half-written entry. Delete the entries with the date of the kill, not the folder. (Draft row 7)
- Give each program of a shared name a folder of its own. (Draft row 3)

**Questions for the curator.** None beyond question 1 of `RANKED.md`, which rungs the next batch holds. The default from here: S1 and S2, in the place of its rung 10 and its small item 21 b, S1 in the first run and S2 in the second.

**Points to report.** The two that the brief names: which findings change `RANKED.md` (section 6), and which passages of the skill would go (section 7).

**The base build.** Its 4,470 files under `ProjectFortress/build`, `build-one`, `default_repository`, `Library`, `LibraryBuiltin` and `bin` have the same hashes after the work, and every file of the tree the same size and date. Three folders have a later date, `Library`, `ProjectFortress/LibraryBuiltin` and `ProjectFortress/syntax_abstraction_tests`, because the parser writes and deletes its logs beside the sources that it reads.

## 10. The scripts

Run each as `bash scripts/<name>.sh`, one at a time. `lib.sh` names the base build, which `BASE` in the environment replaces. They run from the tree that they are in, and every folder that they write lies under its `tmp/x/`. `e2`, `e3` and `e9` take a list of file names and the folder that holds them; `list-programs.sh` makes both.

| script | shows |
|---|---|
| `e0-trace.sh` | what each command reads and writes (2.1) |
| `e1-names-and-states.sh` | the programs of one name, the typecheck, the older file, the earlier phase, the property (3.2, 3.3, 3.4) |
| `e2-states.sh`, `e3-freshapis.sh` | the 697 programs in five states (3.1) |
| `e4-walk.sh` | walk's refusal, cold and warm (3.2) |
| `e5-roots.sh` | the root apis (3.2) |
| `e6-order.sh` | `Shapes` and `UseShapes` in both orders (3.1) |
| `e7-both-libraries.sh` | one folder, two libraries (3.3) |
| `e8-torn.sh` | half entries and a kill (3.4) |
| `e9-roundtrip.sh` | a tree written and read back (2.2) |
| `e10-coercion-body.sh` | the constant that stays old (3.1) |
| `e11-helper.sh` | the renamed helper (3.4) |
| `e12-link-builds-the-library.sh` | what `link` builds (2.1) |

