# Setting up, building, the caches, and what to rebuild

**tree**
: Checkout of the repository: the main checkout or a worktree. In a command, `<tree>` is the tree that you work in: the one that your brief names, else the one that your session starts in.

**library order**
: Five compiles that build the compiled path's library into the caches.

**DSL grammar**
: `grammar` declaration in an api, which adds syntax for a domain-specific language.

**parser directory**
: New `fortress<random>rats` folder of 5.8 MB, in which a program that imports a DSL grammar gets a Rats! parser generated when it runs, in its JVM's temporary directory.

## Before you believe a result

**Know which code ran.** A run with old code looks like a repair that doesn't work, or like one that does. So after each edit, make again what it left out of date, and no more ("Two layers of code"). When a result surprises you, ask first whether it came from your tree's present code.

**A wrong result out of the caches is a finding.** Some messages advise you to clear the caches, and that is the habit too. But each entry says what it was made from. If an old one is used all the same, the fault is in the caches or in the compiler, and an emptied folder only hides it. So write down first what shows it, and then take the step that lets your work go on.

## Setting up each call

Start every Bash call with these lines. They put you at the tree's root, where this skill's commands start unless they `cd`:

    cd <tree> && mkdir -p tmp
    export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
    export FORTRESS_HOME=$PWD FORTRESS_THREADS=1 TMPDIR=$PWD/tmp JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=$PWD/tmp"
    unset JAVA_TOOL_OPTIONS

- If `/usr/lib/jvm/java-25-openjdk-amd64` or `ant` is missing, run `apt-get update -qq && apt-get install -y openjdk-25-jdk-headless ant` first.
- `bin/fortress` takes `FORTRESS_HOME` from the shell whenever it is set. If it names another tree, you run that tree's code. `echo $FORTRESS_HOME` shows it.
- `JAVA_TOOL_OPTIONS` is unset, because the proxy's trust-store flags in it break ant's JVM forks.

The lines give the settings of `explorations/experiment/env.sh`, with two differences:

- The JVM's temporary directory is your tree's `tmp/`, which is gitignored.
- They leave out env.sh's removal of old parser directories in `/tmp`, because your runs put theirs in your tree's `tmp/` (below).

If your brief tells you to run `source env.sh` and then to point `TMPDIR` and `JAVA_FLAGS` at `tmp/`, use the lines above. They do the same.

The library, C4 and C5 import no DSL grammar. The APL program imports its grammar, `AplMgSyntax`. Under `explorations/apl/`, the older APL program in `microgpt/` imports `AplSyntax`. Fewer than half of the rung experiments import a grammar: most `AplSyntax`, a few one declared beside them. The other programs there import none directly. Of the gated tests, only `ProjectFortress/syntax_abstraction_tests/ForUse.fss` imports one, and the ungated tests beside it do too.

With the lines above, your runs that import a DSL grammar put their parser directories in `<tree>/tmp/`. A run deletes its own when its JVM exits, but a JVM killed with SIGKILL leaves it.

- This removes yours, when no run of yours is live: `rm -rf <tree>/tmp/fortress*rats`.
- `df -h /` shows the disk. How to read it: the `cloud-container` skill. Look at it before a very long run, because a full disk ends the run.

## Two layers of code

The repository holds two layers of code. Different tools build them, at different times, so "compile" means a different thing in each layer.

The implementation is the parser, walk, the compiled checker, the code generator and the runtime. It is the Java and Scala under `ProjectFortress/src/`, with the parser grammars (`parser/*.rats`) and the syntax tree generated from `ProjectFortress/astgen/Fortress.ast`. `ant compileAll` builds it into `ProjectFortress/build/` ("Building", below). `ant compile` is another name for it.

The Fortress code is the library, the tests and the programs: the `.fss` and `.fsi` files. The `fortress` commands run the phases on it and keep the results in the caches:

- Walk runs the phases on each component that a run needs. It needs no `fortress compile`.
- `fortress compile` writes a component's jar. It is for the compiled path's components only: the compiler's library, compiled tests and compiled programs.
- A compile, a link and walk use an entry only if it was made from the present sources and build (`SKILL.md`, "The caches"). A `touch` causes no new compile. To make P again from the same text, delete `P-*` in `analyzed_cache/` of the caches folder that you use, and compile P.

What an edit leaves out of date, and what makes it again:

- Java or Scala: the classes in `ProjectFortress/build/`. Run `ant compileAll`. No compile, and no walk, then finds an entry of the old build. But `fortress run` compares nothing, and could join jars of two builds. For this reason, the build empties the caches when the implementation changes ("Building").
- A Java or Scala source deleted or renamed since your tree's last build, also by a merge: its class files. `ant compileAll` keeps them (ledger R-1680). Run `ant clean` once, then `ant compileAll`. Without `ant clean`, the build can pass though code still uses the class, and `MethodSizeJUTest` still reads the old class files. `ant clean` empties both caches folders too, so a compiled run then needs "The library order".
- A parser grammar: the generated parser. Run `ant compileAll`.
- A `.fss` or `.fsi` file of the library: the entries of that component. After an `.fsi` edit, also the entries of every component that depends on the api. Walk analyses them again by itself. A component of the compiler's library needs a compile, or the library order ("After an edit of the library").
- A test or a program: its own entries. Walk and the harness analyse a walk test again by themselves. Compile a compiled test or program again, or let the harness do it.

## The caches

All the caches are gitignored. A caches folder also holds:

- `environment_cache/`: another cache of walk's.
- `nativewrapper_cache/`: the wrappers for the Java classes that an api imports with `import java`.
- `global.map`: the linker's saved state, an empty map in practice. If it is missing, the linker writes an empty one, also in a private caches folder.
- `implementation.stamp`: the stamp of the build that the caches belong to ("Building", below).

Only these runs read `default_repository/caches`: `fortress compile`, `fortress run`, `fortress junit` (and `junit.sh`), `ant testOnly`, and a direct walk run. These runs use private caches (`-Dfortress.caches` and `FORTRESS_CACHES`), and need neither the library order nor warm caches: `harness-one.sh`, the gate's step 7 (`gate.md`) and both ant suites.

With `FORTRESS_LIBRARY=one`, a run that names no private caches folder uses `default_repository/caches-one` in place of `default_repository/caches`, because a caches folder holds the jars of a single library. The property `-Dfortress.library=one` in `JAVA_FLAGS` does the same. Run the library order without either: it fills `caches` with the prelude's jars. A program compiled with the variable runs only if its caches folder holds the one library's jars: `library-build.sh` makes them (below).

## The library order

To run a program of your own, `../bin/fortress link P.fss`, from `ProjectFortress/`, replaces the library order and the compile of P. It compiles each component that P needs, the library's too, if it has no entry for the present sources and build. Then it compiles P. `fortress compile P.fss` compiles only P. With empty caches, run it in the background (`session.md`, "Long commands").

With `FORTRESS_LIBRARY=one`, run `library-build.sh` first (below). `link` then compiles what P needs beyond the one library's fourteen components, such as `System`.

For compiled tests, run the library order instead of `link`, since `link` compiles CompilerSystem only for a program that imports it. They need it only in these cases:

- after a build that printed `Caches <tree>/default_repository/caches started again, empty`, and in a tree whose caches are empty;
- after you edit the `.fsi` of AnyType, CompilerBuiltin, CompilerLibrary or CompilerAlgebra.

To make both libraries in the tree's own caches, run `explorations/coordinator/tools/library-build.sh`. It takes about 4 minutes from empty caches, and names a missing jar. For the prelude alone, run the library order, about 100 to 110 s after `ant compileAll`. Run either detached (`session.md`, "Long commands"):

    cd ProjectFortress
    ../bin/fortress compile LibraryBuiltin/AnyType.fss            # 17 s
    ../bin/fortress compile LibraryBuiltin/CompilerBuiltin.fss    # 63 s
    ../bin/fortress compile ../Library/CompilerLibrary.fss        # 27 s
    ../bin/fortress compile ../Library/CompilerAlgebra.fss        # 2 s
    ../bin/fortress compile ../Library/CompilerSystem.fss         # 2 s

After the library order, `default_repository/caches/bytecode_cache/` holds five jars: `fortress.AnyType.jar`, `fortress.CompilerBuiltin.jar`, `fortress.CompilerLibrary.jar`, `fortress.CompilerAlgebra.jar` and `CompilerSystem.jar`, which has no prefix. A missing jar is a defect. The commands, their exit codes and the folder's listing show it. The library order, run again after that, lets your work go on.

## Name resolution

- `fortress.source.path` searches `.` (the current directory) first, then `ProjectFortress/LibraryBuiltin`, `Library/` and `ProjectFortress/test_library`. The first `Foo.fsi` or `Foo.fss` that it finds wins. So a file in the directory that you run from hides the library's file of the same name.
- If two programs in two folders have one name, `fortress run` runs the one that was compiled or linked last. Compile the one that you want just before its run, or give them different names.
- If both libraries use one api name, one of them breaks. For this reason, the compiler's apis have the `Compiler` prefix.
- The top-level `CompilerLibrary/` holds `.fsi`-only stubs, not `Library/CompilerLibrary.fss`. `lib/` holds Fortress sources, not jars.
- If paths behave wrongly, read `repository/ProjectProperties.java`. It resolves `FORTRESS_HOME`, `BASEDIR` and the cache paths.

## Building

Run `ant compileAll` from the tree's root. It is the only build: `ProjectFortress/build.xml` is a stub.

- It makes the parser and the syntax tree again only if their sources changed.
- javac compiles only the changed Java files and the files that depend on them. scalac runs only if its inputs changed, and then compiles every Scala file.
- It decides by a stamp whether it deletes the caches. `ProjectFortress/build/implementation.stamp` is a hash of the built implementation, and each caches folder holds the stamp of the build that filled it. At its end, the build keeps `default_repository/caches` and `default_repository/caches-one`, each if its stamp equals the new one, and empties it if not. It does not empty a private caches folder: after a build, `link` your program again there. It prints `Caches <folder> kept` or `Caches <folder> started again, empty`. The comment "The caches and the implementation" in `build.xml` gives the rule.
- `ant cleanCache` deletes both folders, whatever their stamp.
- With nothing changed, it takes about 4 s. After an edit, it takes about 25 to 60 s on an idle machine, scalac about 19 s of it, and about 50 to 80 s on a new or cleaned tree. While other agents build, it takes up to about 140 s.
- After a build that started the caches again, yours or a test target's, `link` your program, or run the library order ("The library order"). After a Java or Scala edit, allow 2 to 3 minutes before a compiled run.
- After a failed build and the repair of the error, the same command goes on.

## After an edit of the library

The compiled path sees a library edit only when the edited component is compiled again.

- If you edited the `.fss` of one of the five library components, and not its `.fsi`: run `fortress compile` on that component only. Then `link` again each program that you made by `link`. If you edited the body of a coercion from a numeral, also compile again each program that holds such a numeral.
- If you edited the `.fsi` of AnyType, CompilerBuiltin, CompilerLibrary or CompilerAlgebra: `link` your program. For compiled tests, run `library-build.sh`. Every api depends on these four.
- If you edited `CompilerSystem.fsi`: compile CompilerSystem, then the programs that import it.
- If you edited any other file of `Library/` or `ProjectFortress/LibraryBuiltin/`: walk reads it again by itself. For a program or a test compiled with `FORTRESS_LIBRARY=one`, run `library-build.sh`, and `link` the program again.

## Symptoms of a skipped step

If you skip the step after an edit of a body, the run uses the old code and gives no warning.

If you skip it after an edit of an api, the run stops with `NoSuchMethodError` or `NoClassDefFoundError` on a library member. Examples: `fortress.CompilerBuiltin.println`, `coerce✎ZZ` (the `✎` is part of the name), `fortress/CompilerLibrary$GeneratorZZ32`. Either the program was compiled against an older form of the api, or the run found no library jar. Without the jar, it uses the bootstrap stubs: old class files of the compiler's library that the build compiles from `ProjectFortress/src/fortress/` into `ProjectFortress/build/fortress/`.

If you see either, `link` the program. For compiled tests, run the library order.

Two messages look like a skipped step, but usually show a defect:

- A `NoSuchMethodError` on a method of your own program, often with a mangled name such as `\=tag?1??Arrow...`, is a defect of the compiled path. `tests-writing.md` says how it is recorded.
- "Unable to read serialized data for X, recommend you delete the Fortress bytecode cache and relink" is usually a defect of the code generator. The gap ledger can hold the message. Run the library order only if X is a member of a `Compiler*` or `AnyType` component.

More facts help you read a run:

- If you delete or overwrite a component's jar, the next compile or link of that component makes it again. If a library jar is missing, `link` the program: `compile` does not make it.
- To find why a compile or walk made a new entry for a component, `diff` the `.fingerprint` files of its two newest entries in that cache. What changed is in the lines that differ. To see which syntax trees a command reused and which it made, add `-Dfortress.astio.logfile=<file>` to `JAVA_FLAGS`: `R` marks a tree that it read, `W` one that it wrote.
- A compile or link that fails, of a library component or of a program, leaves the last good code in place. Runs use that code, with no warning, until you fix the error and compile again.
