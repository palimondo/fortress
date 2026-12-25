# facts-fields: where the work stands at the pause of 2026-12-25

Nothing is built yet: no source, test or build file of the tree is changed. This file goes when the report is written.

## Read

`ManglingClassWriter`, `CodeGenClassWriter`, `CodeGen` where it writes the classes of a trait or an object, `FactsPublisher`, `ComponentFacts`, `GraphRepository`, `ComponentCode`, `Fingerprint`, `StoreSweep`, `Linker`, `ForeignJava`, `FortressTransformer`, `MainWrapper`, `bin/run`, `bin/run_classpath`, `build.xml`; the design's section 7; rung C of batch 45 on `origin/wip/rung-what-names-a-kept-result`.

## Measured

One experiment, half done: an instrumented copy of `ManglingClassWriter` (in `tmp/instr/`, not committed) prints each class that a compile asks for. The prelude ran to its end. There, the only component that read another component's jar was CompilerLibrary, for four `$RTTIi` interfaces and `Condition[\T\]`'s `$DefaultTraitMethods` of CompilerBuiltin. Of the one library only AnyType was compiled when the run was stopped, so nothing is known of it.

## Decided (a design; each point is still to be proved)

1. **Headers.** Key `class NAME`, one term for a trait or an object: its kind, value mark, static parameters, superclass and parents. One new class, `compiler/codegen/TypeClasses`, decides the header from the declaration. `CodeGen` writes the classes by it, `FactsPublisher` publishes by it, and `ManglingClassWriter` reads it back. A name of the component's own classes stands without the component, so that an alias of the linker reads it too.
2. **Fields.** Key `fields NAME`, for what `CodeGen` marks with `ValueObjectMark`: the static parameters, then each field in order with its type as a term, and `var` where it is mutable. A built-in number gives its payload's JVM type. No group means no value object. A reader asks `repository.facts(reader, api, "fields Vec2")`.
3. **The class writer.** While a component's code is made, another component's header comes from the facts alone, never from a jar or the bootstrap stubs. At run time it comes through the class path, so a linked program's own parts count. `componentJar`, `JARS` and `OpenJar` go. `origin/probe/runtime-alone` moves this class into `runtimeSystem/`, so what it takes from the compiler is an interface declared in it.
4. **The check at `run`.** A new class in `runtimeSystem/`, called by `MainWrapper.main` before anything is loaded. It walks from the program's fingerprint over its `source X.fsi` lines to the parts and compares: the build's stamp (not where the running build has none), the library, one content for each api and imported Java class, and each `fact` line with what the part's jar publishes. For the last, each jar needs its facts or their digests beside it. It may name only what `RunTimeAloneJUTest` allows.
5. **The native wrappers stand in the way of build.xml.** `nativewrapper_cache` is one folder that each compile writes over. If the build goes from A to B and back to A, the store still holds A's jars, and the wrappers are B's. Way chosen: a note beside each wrapper says what made it, a component whose wrappers are another's is made again, and the run compares the notes. Only then can `stampCache` and `checkCaches` stop deleting. The property `sources.unchanged` in `checkCaches` has to stay: rung C uses it.
6. **Tests.** A new `repository/ProgramPartsJUTest` for the check at `run`, linked and unlinked, in testFast's misc track (the prelude), and added to `OneLibraryJUTest` (the one library). Fields and headers go into `ComponentFactsJUTest`, and one class file with and without the other component's jar into `ComponentStoreJUTest`.

## Open

- Whether the facts must hold the `$RTTIi` headers too, which need a type analyzer. `tmp/instr2/` holds the experiment: it answers nothing for them, and its jars are to be compared with the tree's by `jarcmp.py`.
- Whether a missing part is refused as well.
- How much the caches grow once no build empties them (`StoreSweep` keeps four entries of a kind).

## The exact next step

Run `tmp/instr2/all.sh` (prelude, then the one library), and compare `tmp/instr2/c1` and `c2` with `default_repository/caches` and `caches-one` by `explorations/coordinator/tools/byte-oracle/jarcmp.py`. That settles the first open point. Then write the tests of point 6, see them fail on the old code, and build points 1 to 3.

## Trees still needed

`/home/user/fortress-facts-fields` with its `tmp/instr` and `tmp/instr2` (scratch, about 50 MB), and the base build `/home/user/fortress-base-main`.
