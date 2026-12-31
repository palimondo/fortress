<!-- Why a compiled program takes about 1.1 s longer to run on the one library than on the prelude: a ten-minute look of 31 December 2026, asked for by the curator at 15:20 UTC. What was measured, what is inferred, three remedies that nobody has tried. For the coordinating session and for whoever plans a rung on the start of a compiled program. -->

# Why a compiled program starts more slowly on the one library

Base build `d1bbbfa4ca`, one thread, a program that prints one line (`Hello.fss`). The machine was loaded (load 10 to 12), so processor time and counts say more than clock time. Nobody had looked before: FACTS, PLAN, the ledger, POSITIONS and INDEX were searched.

**The extra time is a fixed cost at each start, before the program's first statement.** The class loader makes the library's classes anew at each run, and the one library needs far more of them.

| | prelude | one library |
|---|---|---|
| clock time | 0.7 to 1.1 s | 1.6 to 2.8 s |
| processor time, user | 0.46 to 0.65 s | 1.5 to 2.4 s |
| classes that our class loader defines | 81 | 479 |
| of these, instances of generic classes, stamped at load | 19 | 263 |

**Where it goes, measured:**

- Not into the JVM's start or the check of the parts (F-673): the two runs are level until the program's class loads, at about 0.6 s.
- Two sampled runs of 2.5 s on the one library (`Samp.java`): 0.85 to 1.0 s stamping generic instances (0.1 to 0.2 s on the prelude), 0.4 to 0.6 s reading class files from the jars (0.1 s), 0.25 to 0.35 s for the JVM to define them.
- With the JVM's bytecode verifier off, the loader defines 256 classes in place of 479, and the run takes 1.2 to 1.5 s. The verifier loads classes only to compare types. This was a diagnosis and is no proposal.
- With HotSpot's fast compiler alone (`-XX:TieredStopAtLevel=1`) the run takes 1.0 to 1.5 s, and its processor time falls to 0.65 to 0.8 s.

**Inferred, not run:** microGPT pays this once for each run, so its computing speed is untouched. A program that uses more generic instances loads more classes.

**Remedies, none tried:**

1. Keep the stamped classes on disk between runs.
2. Initialise only the components that a program needs. `MainWrapper` initialises each component that the program reaches; those after `FortressLibrary` took about 0.45 s of one run.
3. Run the short tests with the fast compiler alone: one flag, which would slow a long program.

`load-old.txt.gz` and `load-one.txt.gz` are the logs of the classes loaded, prelude and one library.
