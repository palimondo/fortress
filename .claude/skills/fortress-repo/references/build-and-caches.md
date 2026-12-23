# Setting up, building, the caches, and what to rebuild

**tree**
: Checkout of the repository: the main checkout or a worktree. In a command, `<tree>` is the tree that you work in: the one that your brief names, else the one that your session starts in.

**library order**
: Five compiles that build the compiled path's library into the caches.

**DSL grammar**
: `grammar` declaration in an api, which adds syntax for a domain-specific language.

**parser directory**
: New `fortress<random>rats` folder of 5.8 MB, in which a program that imports a DSL grammar gets a Rats! parser generated when it runs, in its JVM's temporary directory.

## Setting up each call

Start every Bash call with these lines. They put you at the tree's root, where this skill's commands start unless they `cd`:

    cd <tree> && mkdir -p tmp
    export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
    export FORTRESS_HOME=$PWD FORTRESS_THREADS=1 TMPDIR=$PWD/tmp JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=$PWD/tmp"
    unset JAVA_TOOL_OPTIONS

- If `/usr/lib/jvm/java-25-openjdk-amd64` or `ant` is missing, run `apt-get update -qq && apt-get install -y openjdk-25-jdk-headless ant` first.
- `bin/fortress` takes `FORTRESS_HOME` from the shell whenever it is set. If it names another tree, you run that tree's code. Check it with `echo $FORTRESS_HOME`.
- `JAVA_TOOL_OPTIONS` is unset, because the proxy's trust-store flags in it break ant's JVM forks.

The lines give the settings of `explorations/experiment/env.sh`, with two differences:

- The JVM's temporary directory is your tree's `tmp/`, which is gitignored.
- They leave out env.sh's removal of old parser directories in `/tmp`, because your runs put theirs in your tree's `tmp/` (below).

If your brief tells you to run `source env.sh` and then to point `TMPDIR` and `JAVA_FLAGS` at `tmp/`, use the lines above. They do the same.

The library, C4 and C5 import no DSL grammar. The APL program imports its grammar, `AplMgSyntax`. Under `explorations/apl/`, the older APL program in `microgpt/` imports `AplSyntax`. Fewer than half of the rung experiments import a grammar: most `AplSyntax`, a few one declared beside them. The other programs there import none directly. Of the gated tests, only `ProjectFortress/syntax_abstraction_tests/ForUse.fss` imports one, and the ungated tests beside it do too.

With the lines above, your runs that import a DSL grammar put their parser directories in `<tree>/tmp/`. A run deletes its own when its JVM exits, but a JVM killed with SIGKILL leaves it. So:

- When no run of yours is live, remove yours: `rm -rf <tree>/tmp/fortress*rats`.
- Before a long run, check `df -h /`. How to read it: the `cloud-container` skill.

## Two layers of code

The repository holds two layers of code. Different tools build them, at different times, so "compile" means a different thing in each layer.

The implementation is the parser, walk, the compiled checker, the code generator and the runtime. It is the Java and Scala under `ProjectFortress/src/`, with the parser grammars (`parser/*.rats`) and the syntax tree generated from `ProjectFortress/astgen/Fortress.ast`. `ant compileAll` builds it into `ProjectFortress/build/` ("Building", below). `ant compile` is another name for it.

The Fortress code is the library, the tests and the programs: the `.fss` and `.fsi` files. The `fortress` commands run the phases on it and keep the results in the caches:

- Walk runs the phases on each component that a run needs. It needs no `fortress compile`.
- `fortress compile` writes a component's jar. It is for the compiled path's components only: the compiler's library, compiled tests and compiled programs.
- `fortress run` compiles no Fortress source.
- A command reuses an entry if no source that the entry depends on is newer than the entry: its own source, and the `.fsi` files of the apis that it imports, at any depth. Such an entry is current. Some library entries do not follow this rule ("After an edit of the library"). After `mv`, `cp -p` or an unpacked archive, `touch` the source: its old date hides the change, and the old program runs with no warning.

An edit makes stale what was built from it:

- Java or Scala: the classes in `ProjectFortress/build/`. Run `ant compileAll`. The cache entries that the edited code wrote are stale too, and no entry notices it: an entry is compared with its sources, never with the implementation. For example, after a change to a native helper's signature, its old wrapper stays in `nativewrapper_cache/`, and the run links the old signature. For this reason, the build deletes the caches when the implementation changes ("Building").
- A Java or Scala source deleted or renamed since your tree's last build, also by a merge: its class files. `ant compileAll` keeps them (ledger R-1680). Run `ant clean` once, then `ant compileAll`. Without `ant clean`, the build can pass though code still uses the class, and `MethodSizeJUTest` still reads the old class files. `ant clean` empties both caches folders too, so a compiled run then needs "The library order".
- A parser grammar: the generated parser, and every entry that it parsed. Run `ant compileAll`.
- A `.fss` or `.fsi` file of the library: the entries of that component, and after an `.fsi` edit, the entries of every component that imports the api. Walk analyses them again by itself. A component of the compiler's library needs a compile, or the library order ("After an edit of the library").
- A test or a program: its own entries. Walk and the harness analyse a walk test again by themselves. Compile a compiled test or program again, or let the harness do it.

## The caches

All the caches are gitignored. A caches folder also holds:

- `environment_cache/`: another cache of walk's.
- `nativewrapper_cache/`: the wrappers for the Java classes that an api imports with `import java`.
- `global.map`: the linker's saved state, an empty map in practice. If it is missing, the linker writes an empty one, also in a private caches folder.
- `implementation.stamp`: the stamp of the build that the caches belong to ("Building", below).

Only these runs read `default_repository/caches`: `fortress compile`, `fortress run`, `fortress junit` (and `junit.sh`), `ant testOnly`, and a direct walk run. These runs use private caches (`-Dfortress.caches` and `FORTRESS_CACHES`), and need neither the library order nor warm caches: `harness-one.sh`, the gate's step 7 (`gate.md`) and both ant suites. `harness-one.sh` keeps its private cache beside its scratch folder between calls (`tests-running.md`).

With `FORTRESS_LIBRARY=one`, a run that names no private caches folder uses `default_repository/caches-one` in place of `default_repository/caches`, because a caches folder holds the jars of a single library. Set the environment variable, not only the property `-Dfortress.library=one`. The class path scripts, `bin/fortress_classpath` and `bin/run_classpath`, read only the variable. With the property alone, the compile writes to `caches-one`, but the run looks in `caches` and prints 'Could not load P'. Run the library order without the variable: it fills `caches` with the prelude's jars. A program compiled with the variable runs only if its caches folder holds the jars of the one library's fourteen components, which `one_library_tests/OneLibraryComponents.test` compiles. To fill `caches-one` with them, run that test with `junit.sh` and the variable (`tests-running.md`, "Compiled tests").

## The library order

To run a program of your own, `../bin/fortress link P.fss`, from `ProjectFortress/`, replaces the library order and the compile of P. It compiles each component that P needs and that has no current entry, the library's too, and then P. An edited component has no current entry, so `link` compiles it again. `fortress compile P.fss` does not. With empty caches, run it in the background (`session.md`, "Long commands").

Do not use `link` with `FORTRESS_LIBRARY=one`: nobody has tried it. Run the library order instead of `link` for these:

- compiled tests and a base build (`worktrees.md`), since `link` compiles CompilerSystem only for a program that imports it;
- class files that you compare, since some of `link`'s library classes differ (ledger R-1540).

They need the library order only when the caches lack the library's jars, or hold stale ones:

- after a build that printed `Caches <tree>/default_repository/caches started again, empty`, and in a tree whose caches are empty;
- after you edit the `.fsi` of AnyType, CompilerBuiltin, CompilerLibrary or CompilerAlgebra.

The five commands take about 100 to 110 s after `ant compileAll`:

    cd ProjectFortress
    ../bin/fortress compile LibraryBuiltin/AnyType.fss            # 17 s
    ../bin/fortress compile LibraryBuiltin/CompilerBuiltin.fss    # 63 s
    ../bin/fortress compile ../Library/CompilerLibrary.fss        # 27 s
    ../bin/fortress compile ../Library/CompilerAlgebra.fss        # 2 s
    ../bin/fortress compile ../Library/CompilerSystem.fss         # 2 s

After the library order, check that `default_repository/caches/bytecode_cache/` holds five jars: `fortress.AnyType.jar`, `fortress.CompilerBuiltin.jar`, `fortress.CompilerLibrary.jar`, `fortress.CompilerAlgebra.jar` and `CompilerSystem.jar`, which has no prefix. Sometimes all five compiles exit 0 and a jar is missing. The cause is not known.

- If a jar is missing, run the five commands again. Once, this made the jars.
- If a jar is still missing, report it as a defect. Quote the commands, their exit codes and the folder's listing.
- Keep the caches in this case too. Once, emptying them made the jars, but a deletion hides the cause.

## Name resolution

- `fortress.source.path` searches `.` (the current directory) first, then `ProjectFortress/LibraryBuiltin`, `Library/` and `ProjectFortress/test_library`. The first `Foo.fsi` or `Foo.fss` that it finds wins. So a file in the directory that you run from hides the library's file of the same name.
- A component's file name without `.fss` must be the component's name.
- A jar is named by its component alone. If two programs in two folders have one name, `fortress run` can run the wrong one (ledger R-1612). Give them different names, or set `FORTRESS_CACHES` to a separate folder for each and `link` it there.
- If both libraries use one api name, one of them breaks. For this reason, the compiler's apis have the `Compiler` prefix.
- The top-level `CompilerLibrary/` holds `.fsi`-only stubs, not `Library/CompilerLibrary.fss`. `lib/` holds Fortress sources, not jars.
- If paths behave wrongly, read `repository/ProjectProperties.java`. It resolves `FORTRESS_HOME`, `BASEDIR` and the cache paths.

## Building

Run `ant compileAll` from the tree's root. It is the only build: `ProjectFortress/build.xml` is a stub.

- It makes the parser and the syntax tree again only if their sources changed.
- javac compiles only the changed Java files and the files that depend on them. scalac runs only if its inputs changed, and then compiles every Scala file.
- It decides by a stamp whether it deletes the caches. `ProjectFortress/build/implementation.stamp` is a hash of the built implementation, and each caches folder holds the stamp of the build that filled it. At its end, the build keeps `default_repository/caches` and `default_repository/caches-one`, each if its stamp equals the new one, and empties it if not. It does not touch a private caches folder. It prints `Caches <folder> kept` or `Caches <folder> started again, empty`. The comment "The caches and the implementation" in `build.xml` gives the rule.
- `ant cleanCache` deletes both folders, whatever their stamp.
- With nothing changed, it takes about 4 s. After an edit, it takes about 25 to 60 s on an idle machine, scalac about 19 s of it, and about 50 to 80 s on a new or cleaned tree. While other agents build, it takes up to about 140 s.
- After a build that started the caches again, yours or a test target's, `link` your program, or run the library order ("The library order"). After a Java or Scala edit, allow 2 to 3 minutes before a compiled run.
- If it fails, fix the error and run the same command again. Clear nothing by hand.

## After an edit of the library

The compiled path sees a library edit only when the edited component is compiled again. `fortress compile P.fss` never does that for the library under P. `fortress link P.fss` does.

- If you edited the `.fss` of one of the five library components, and not its `.fsi`: run `fortress compile` on that component only. Programs need no recompile, unless you edited the body of a coercion from a numeral. A program then keeps its numerals' old values until you `touch` and compile it (ledger R-1611).
- If you edited the `.fsi` of AnyType, CompilerBuiltin, CompilerLibrary or CompilerAlgebra: `touch` the `.fsi` of the other three, then run the whole library order. Every api depends on these four. The entry of one of them stays as it was when an api that it imports changes (ledger R-1615).
- If you edited `CompilerSystem.fsi`: compile CompilerSystem only.
- If you edited `Stream.fsi`, `FlatString.fsi` or `String.fsi` of `Library/`: run `touch Library/FortressLibrary.fsi` from the tree's root. `FortressLibrary` imports these three, and its entry also stays as it was when one of them changes.
- If you edited any other file of `Library/` or `ProjectFortress/LibraryBuiltin/`: it is walk's library. Do nothing: walk reads it again, and compiled programs do not link it yet.

## Symptoms of a skipped step

If you skip the step for your edit, the run shows it:

- After an edit of a body, the run uses the old code and gives no warning.
- After an edit of an api, the run stops with `NoSuchMethodError` or `NoClassDefFoundError` on a library member. Examples: `fortress.CompilerBuiltin.println`, `coerce✎ZZ` (the `✎` is part of the name), `fortress/CompilerLibrary$GeneratorZZ32`. The run found no library jar and used the bootstrap stubs: old class files of the compiler's library that the build compiles from `ProjectFortress/src/fortress/` into `ProjectFortress/build/fortress/`.

If you see either, do the step now: recompile the component, or run the library order. Do not delete the caches to fix it. A deletion works only because it repeats the library order and every analysis from cold. If something else looks like a stale cache, find its cause before you delete anything.

Two messages look like a skipped step, but usually show a defect:

- A `NoSuchMethodError` on a method of your own program, often with a mangled name such as `\=tag?1??Arrow...`, is a defect of the compiled path. Record it (`tests-writing.md`).
- "Unable to read serialized data for X, recommend you delete the Fortress bytecode cache and relink" is usually a defect of the code generator. Search the gap ledger for the message. Run the library order only if X is a member of a `Compiler*` or `AnyType` component. Keep the caches, whatever the message advises.

More facts help you read a run:

- 'bug! Error reading node type ...' after a killed run means that the kill left a half-written entry. In that run's caches folder, delete only the entries last written within a minute of the kill (ledger R-1616).
- If you delete a component's jar, a `fortress compile` or `link` of its unchanged source writes nothing and exits 0. The compile compares the dates of the sources and of the component's entry in `analyzed_cache/`, never the jar. For a program P, `fortress run P` then stops with 'Could not load P' and 'Resource not found : P.class'. To write the jar again, delete the component's entry in `analyzed_cache/` too, and compile.
- A library compile that failed wrote nothing, or only its jar. Programs link the old jar with no warning until you fix the error and compile that component again.
