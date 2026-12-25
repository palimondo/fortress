# Setting up, building, the caches, and what to rebuild

**tree**
: Checkout of the repository: the main checkout or a worktree. In a command, `<tree>` is the tree that you work in: the one that your brief names, or one of your own (`worktrees.md`, "Work in a tree of your own").

**private caches folder**
: Folder that a run uses in place of the tree's own caches. The environment variable `FORTRESS_CACHES` names it, and for a JVM that you start by hand also `-Dfortress.caches`.

**library order**
: Five compiles that build the compiled path's library into the caches.

**DSL grammar**
: `grammar` declaration in an api, which adds syntax for a domain-specific language.

**parser directory**
: New `fortress<random>rats` folder of 5.8 MB, in which a program that imports a DSL grammar gets a Rats! parser generated when it runs, in its JVM's temporary directory.

## Before you believe a result

**Know which code ran.** A run with old code looks like a repair that doesn't work, or like one that does. So after each edit, make again what it left out of date, and no more ("After an edit"). When a result surprises you, ask first whether it came from your tree's present code.

**A wrong result out of the caches is a finding.** Some messages advise you to clear the caches, and that is the habit too. But an entry says what it was made from, and a compile, a link and walk use it only if that still holds. If one of them uses an old entry all the same, the fault is in the caches or in the compiler, and an emptied folder only hides it. So write down first what shows it. Then take the step that this part gives for the symptom, `link` or the library order. It makes what is missing, and the folder stays as it is for whoever looks for the cause.

`fortress run` is different. It compares nothing. A compile or link that fails, of a library component or of a program, leaves the last good code in place, and runs use that with no warning. So an old result there mostly means a compile that was left out, or that failed.

## Setting up each call

Start every Bash call with these lines. They put you at the tree's root, where this skill's commands start unless they `cd`. With one thread, none of your own runs can show a race. The scripts that run tests set four.

    cd <tree> && mkdir -p tmp
    export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
    export FORTRESS_HOME=$PWD FORTRESS_THREADS=1 TMPDIR=$PWD/tmp JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=$PWD/tmp"
    unset JAVA_TOOL_OPTIONS

- If `/usr/lib/jvm/java-25-openjdk-amd64` or `ant` is missing, run `apt-get update -qq && apt-get install -y openjdk-25-jdk-headless ant` first.
- `bin/fortress` takes `FORTRESS_HOME` from the shell whenever it is set. If it names another tree, you run that tree's code. `echo $FORTRESS_HOME` shows it.
- `JAVA_TOOL_OPTIONS` is unset, because the proxy's trust-store flags in it break ant's JVM forks.
- If you run beside a climb batch, the line of `session.md`, "Beside a batch", comes after these.

The JVM's temporary directory is your tree's `tmp/`, which is gitignored. The lines stand in for `explorations/experiment/env.sh`: use them also if your brief tells you to source that file and then to point `TMPDIR` and `JAVA_FLAGS` at `tmp/`.

A run that imports a DSL grammar puts its parser directory in `<tree>/tmp/`, and deletes it when its JVM exits. A JVM killed with SIGKILL leaves it. Few programs import one: the APL program (`AplMgSyntax`), some experiments under `explorations/apl/` (mostly `AplSyntax`), and of the gated tests only `ProjectFortress/syntax_abstraction_tests/ForUse.fss`.

- This removes yours, when no run of yours is live: `rm -rf <tree>/tmp/fortress*rats`.
- `df -h /` shows the disk. How to read it: the `cloud-container` skill. Look at it before a very long run, because a full disk ends the run.

## Two layers of code

The repository holds two layers of code. Different tools build them, at different times, so "compile" means a different thing in each layer.

The implementation is the parser, walk, the compiled checker, the code generator and the runtime. It is the Java and Scala under `ProjectFortress/src/`, with the parser grammars (`parser/*.rats`) and the syntax tree generated from `ProjectFortress/astgen/Fortress.ast`. `ant compileAll` builds it into `ProjectFortress/build/` ("Building", below). `ant compile` is another name for it.

The Fortress code is the library, the tests and the programs: the `.fss` and `.fsi` files. The `fortress` commands run the phases on it and keep the results in the caches:

- Walk runs the phases on each component that a run needs. It needs no `fortress compile`.
- `fortress compile` writes a component's jar. It is for the compiled path's components only: the compiler's library, compiled tests and compiled programs.
- A compile, a link and walk use an entry only if it was made from the present sources and build (`SKILL.md`, "The caches"). A `touch` causes no new compile. To make P again from the same text, delete `P-*` in `analyzed_cache/` of the caches folder that you use, and compile P.

## After an edit

Walk needs only the build: after an edit of Java, Scala or a parser grammar, run `ant compileAll`. Whatever Fortress file you edit, walk and the harness analyse again by themselves what the edit reaches. The compiled path sees an edit only once the edited thing is built or compiled again:

| You edited | First | Then, for a program of your own | Then, for compiled tests |
|---|---|---|---|
| Java, Scala or a parser grammar, also by a deletion, a renaming or a merge | `ant compileAll` | `link` | the library order |
| a generated source (`toolchain.md`, "Generated sources") | edit what it is made from instead, and take that file's step | | |
| the `.fss` of one of the five library components of "The library order", and not its `.fsi` | `fortress compile` on that component | `link` again each program that you made by `link` | nothing |
| the `.fsi` of AnyType, CompilerBuiltin, CompilerLibrary or CompilerAlgebra, on which every api depends | nothing | `link` | the library order |
| `CompilerSystem.fsi` | `fortress compile` on CompilerSystem | compile the programs that import it | nothing |
| any other file of `Library/` or `ProjectFortress/LibraryBuiltin/` | nothing | with `FORTRESS_LIBRARY=one`: `library-build.sh`, then `link` again | with `FORTRESS_LIBRARY=one`: `library-build.sh` |
| a program or a test | nothing | `link`, or `compile` | nothing: the harness compiles it |

- For runs with `FORTRESS_LIBRARY=one`, `library-build.sh` stands in for the library order in every row ("The library order").
- If you edited the body of a coercion from a numeral in a library component, also compile again each program that holds such a numeral.
- `ant compileAll` removes the classes of a source that is gone, and compiles again each source that used one. So it refuses code that still uses a deleted class (F-623). It misses a use of a constant alone, since javac copies the constant's value. It also removes a class file that you put into `ProjectFortress/build/` yourself, if the source that the file names is not in the tree.
- `fortress run` could join jars of two builds. For this reason, a build with a changed implementation empties the caches ("Building").

## The caches

All the caches are gitignored. A caches folder also holds:

- `environment_cache/`: another cache of walk's.
- `nativewrapper_cache/`: the wrappers for the Java classes that an api imports with `import java`.
- `global.map`: the linker's saved state, an empty map in practice. If it is missing, the linker writes an empty one, also in a private caches folder.
- `implementation.stamp`: the stamp of the build that the caches belong to ("Building", below).

These runs use private caches folders, and need neither the library order nor warm caches: `harness-one.sh`, the gate's step 7 (`gate.md`), both ant suites, and the old code (`worktrees.md`). The tree's own, `default_repository/caches`, is read and written by `fortress compile`, `link`, `run` and `junit` (and so `junit.sh`), by `ant testOnly`, and by a direct walk run.

With `FORTRESS_LIBRARY=one`, a run that names no private caches folder uses `default_repository/caches-one` in place of `default_repository/caches`, because a caches folder holds the jars of a single library. The property `-Dfortress.library=one` in `JAVA_FLAGS` does the same. Run the library order without either: it fills `caches` with the prelude's jars.

## The library order

To run a program of your own, `bin/fortress link <path>/P.fss` and then `bin/fortress run P` are enough. `link` replaces the library order and the compile of P. It compiles each component that P needs, the library's too, if it has no entry for the present sources and build. Then it compiles P. `fortress compile P.fss` compiles only P. With empty caches, start `link` detached (`session.md`, "Long commands").

With `FORTRESS_LIBRARY=one`, a program runs only if its caches folder holds the one library's jars, so run `library-build.sh` first (below). `link` then compiles what P needs beyond the one library's fourteen components, such as `System`.

Compiled tests need the library order instead of `link`, since `link` compiles CompilerSystem only for a program that imports it. They need it in a tree whose caches are empty, as after a build that printed `Caches <tree>/default_repository/caches started again, empty`, and after the edits that the table above gives.

To make both libraries in the tree's own caches, run `explorations/coordinator/tools/library-build.sh`. It takes about 4 minutes from empty caches, and names a missing jar. For the prelude alone, run the library order, about 100 to 110 s after `ant compileAll`. Run either detached (`session.md`, "Long commands"):

    cd ProjectFortress
    ../bin/fortress compile LibraryBuiltin/AnyType.fss            # 17 s
    ../bin/fortress compile LibraryBuiltin/CompilerBuiltin.fss    # 63 s
    ../bin/fortress compile ../Library/CompilerLibrary.fss        # 27 s
    ../bin/fortress compile ../Library/CompilerAlgebra.fss        # 2 s
    ../bin/fortress compile ../Library/CompilerSystem.fss         # 2 s

After the library order, `default_repository/caches/bytecode_cache/` holds five jars: `fortress.AnyType.jar`, `fortress.CompilerBuiltin.jar`, `fortress.CompilerLibrary.jar`, `fortress.CompilerAlgebra.jar` and `CompilerSystem.jar`, which has no prefix. A missing jar is a defect. Note the commands, their exit codes and the folder's listing, and leave the folder as it is. The library order, run again, then lets your work go on.

## Name resolution

- A name is looked up first in the folder of the program that the command names. Then `fortress.source.path` searches `.` (the current directory), `ProjectFortress/LibraryBuiltin`, `Library/` and `ProjectFortress/test_library`. The first `Foo.fsi` or `Foo.fss` that it finds wins. So a file beside your program, or in the directory that you run from, hides the library's file of the same name. A program of your own can lie in a folder under `tmp/`, with its apis beside it.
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
- After a Java or Scala edit, allow 2 to 3 minutes before a compiled run: the build, and then the library again.
- After a failed build and the repair of the error, the same command goes on.

## Symptoms of a skipped step

If you skip the step after an edit of a body, the run uses the old code and gives no warning. After an edit of an api, it stops with `NoSuchMethodError` or `NoClassDefFoundError` on a library member. Examples: `fortress.CompilerBuiltin.println`, `coerce✎ZZ` (the `✎` is part of the name), `fortress/CompilerLibrary$GeneratorZZ32`. Either the program was compiled against an older form of the api, or the run found no library jar. Without the jar, it uses the bootstrap stubs: old class files of the compiler's library that the build compiles from `ProjectFortress/src/fortress/` into `ProjectFortress/build/fortress/`.

If you see either, `link` the program. For compiled tests, run the library order. Neither needs an emptied folder.

Two messages look like a skipped step, but usually show a defect:

- A `NoSuchMethodError` on a method of your own program, often with a mangled name such as `\=tag?1??Arrow...`, is a defect of the compiled path. `tests-writing.md` says how it is recorded.
- "Unable to read serialized data for X, recommend you delete the Fortress bytecode cache and relink" is usually a defect of the code generator, and what its text advises would hide it. The gap ledger can hold the message. Run the library order only if X is a member of a `Compiler*` or `AnyType` component.

More facts help you read a run:

- If you delete or overwrite a component's jar, the next compile or link of that component makes it again. If a library jar is missing, `link` the program: `compile` does not make it.
- To find why a compile or walk made a new entry for a component, `diff` the `.fingerprint` files of its two newest entries in that cache. What changed is in the lines that differ. To see which syntax trees a command reused and which it made, add `-Dfortress.astio.logfile=<file>` to `JAVA_FLAGS`: `R` marks a tree that it read, `W` one that it wrote.
