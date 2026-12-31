<!-- The terms that the entries of the chunk "step" use without defining them, with the place where each should be defined, and the lines for the skill writer, 2026-12-25. -->

# Concepts for the chunk "step"

- **C2**: the JVM's optimizing compiler, which compiles hot bytecode to machine code, inlines calls and removes boxes that do not escape. It stands beside the programs C4 and C5 and is no program. F-513, F-514, F-517, and F-301, F-302, F-500, F-501 outside the chunk. `fortress-repo`, the compiled path's part.
- **C4, C5, the APL program**: the three microGPT programs. F-499, F-508, F-513 to F-517. `fortress-repo`, `SKILL.md`, "model program", has them; nothing is owed.
- **step**: one training step of microGPT at batch 1, forward, backward and Adam. F-499, F-508, F-513 to F-517. The same place.
- **steady step**: the step's time after the JIT's warm-up. F-508 defines how it is taken; F-488 and F-500 use it. It can stay in F-508.
- **vocabulary**: a model program's own library of operations, `FlatArrays.fss` in C4 and `ArrayAlgebra.fss` in C5. F-499, F-513. `fortress-repo`, `references/interpreter.md`, "The model program", defines it; nothing is owed.
- **scratch floor**, **F1**: the tree at one commit with a set of scratch patches, against which the probes of one series are timed; F1 is the unboxing probes', with seven patches and the matrix product still boxed. No branch has it. The cold reader read "floor" in three ways. F-499, F-513, F-516, and F-488, F-497, F-498, F-500, F-501, F-506 outside the chunk. `fortress-repo`, `references/compiler.md`, with F-497 for F1.
- **the two unboxed scratch builds**: the matrix product as one Java loop ("the Java product", N or `LvN` in the reports), and the library's own leaf unboxed by the class loader with plain access and `int` counters ("the Fortress leaf", `LpUZpi` in the reports). F-513 describes them; F-514 to F-517 use them. They can stay in F-513, with F-500.
- **leaf**: the block at which the library's matrix product stops its split and runs nested loops. F-499, F-513 to F-517, and F-506 outside the chunk. `fortress-repo`, `references/library.md`.
- **the store**: the Java array, behind a wrapper, that holds a Fortress array's elements. F-499, F-513, F-517. The library part, with F-333.
- **plain access**: a read or write of the store with no volatile access and no question for the current transaction. F-513, F-517, and F-498 outside the chunk. The library part, with the store.
- **round, "in every round", "within the spread"**: the variants run one after another in a round; a difference holds where it has one sign in each round, and is within the spread where its sign is mixed. F-513 to F-517. `fortress-repo`, `references/records.md`, "Timings and citations".
- **tabulator**: a library function that makes an array by calling its argument once for each index, as `tabulatedVector`. F-516. The library part.
- **`__DefaultMatrix`, `TransposedMatrix`**: the library's own two matrix objects, the one that holds its elements in a store, and the transpose that reads another matrix with its indices exchanged. F-499, and F-500 outside the chunk. The library part. (Added by the judge from the second cold read.)

## For the skill writer

No sentence of a skill is made false by this chunk. No rule of work left an entry without a home: that figures of two boots are not compared stands in `fortress-repo`, `references/records.md`, "Timings and citations".
