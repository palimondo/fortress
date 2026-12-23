<!-- Climb batch 43, rung K: the record lines for the gather. -->

# Rung K: the record lines

## FACTS

**One entry rewritten, F-25.** Its text says which method gives the lock and not which lock that is, and the batch's own section read it as one lock for each name. The whole new entry:

- F-25 **On the compiled path, the class loader loads one class at a time: `loadClass` holds the loader's own monitor, one lock for every name, so the first load of an instantiation's class is safe when threads load it at once, as tested at four threads.** `InstantiatingClassloader.loadClass` holds `getClassLoadingLock(name)` for the whole load, as the JDK's own `ClassLoader.loadClass` does. For a loader that has not registered as parallel-capable, that lock is the loader itself, whatever the name, and no loader of the tree registers. So two threads never make two classes at the same time, and a load that needs another class takes the lock that its thread already holds. The names that the loader has begun to load are in the concurrent set `history`, which is read and written only under this lock. Without the lock, two threads that first loaded such classes at the same time could race, and the run died with a `NullPointerException`. The test `compiler_tests/FirstLoadThreadsRungG` calls the generic overload `f[\T\](v: Vt[\T\])` at eight instantiations, `Vt[\A1\]` to `Vt[\A8\]`, from a parallel `for` loop of 800 iterations. Observed at four threads, it failed 5 runs of 5 without the lock, and passed 5 of 5 with it. It is one of the gate's atomic runs, which run each program at four threads (`gate.md`). Detail: `compile-ladder/rung-generic-runtime/REPORT.md` sections 1 (the runs) and 12 (why this lock, and why not one for each name), `compile-ladder/rung-loader-ten-slow-lines/REPORT.md` section 3.

What the hand-over asks for:

- Kind of evidence: a scratch class that asks the loader for its lock prints `isRegisteredAsParallelCapable false; the lock of A is the loader true; of B true` on this tree and on the base (REPORT.md, section 3); no test pins which lock it is. The race is pinned by `FirstLoadThreadsRungG`.
- The choice that a later worker would get wrong without it: to count on two threads making classes in parallel, or to reason about the loader's fields as if two loads could run at once.
- Limits: seen at up to four threads.

**One new entry**, for the section that holds the compiled path's run-time costs. If the record pass finds that it changes no choice, drop it.

- **On the compiled path, the first array of each new length costs about 60 ms, because a size is part of a class's name and each new length makes 83 classes.** Measured on `cfc2a73adc` with the one library at one thread: `array[\RR64\](k)` for `k` from 1 to 200, with one element written and the size read, takes 11.7 s the first time and 0.011 s the second. The parent commit takes 22.6 s in the same session, before `Naming.mangleIdentifier` replaced its characters without regular expressions and the loader kept its loaded names in a set. The machine: 4 CPUs, Intel Xeon at 2.10 GHz (family 6, model 207), booted 2026-12-23 03:30:06, JDK 25.0.5.1, load 11 to 12. Limits: `RR64` elements and rank 1; one run each. The count of 83 classes is the earlier study's and was not counted again. Detail: `compile-ladder/rung-loader-ten-slow-lines/REPORT.md` section 2, `reviews/architecture-debt-2026-12-22/runtime.md` T1.

The choice that a later worker would get wrong without it: to read a slow start of a program with many array lengths as slow array code. The number also bears on T1's third step, whether a length known only at run time is part of a class's identity.

## The gap ledger

No row is closed, changed or added. R-417's notes stay true: a name whose load failed stays in `history`.

## The study that the rung follows

`explorations/reviews/architecture-debt-2026-12-22/runtime.md`, T1, step 1 of its design ("The ten lines") is built. Its steps 2 and 3 are open.

## For the batch's record

- The section's sentence for the skeptic, "`loadClass` holds a lock for each name, not one for all" (`CLIMB-BATCH-43.md:241`), is false on the tree: the lock is the loader's own (REPORT.md, section 3). The set is safe under either.
- Two settled fixes that the patch does not hold: the import of `java.util.Vector` at `InstantiatingClassloader.java:26` has no use left, and `MethodInstantiater.java:280` can say `replace('/', '.')` in place of `replaceAll("[/]", ".")`.

## The handover line

- Rung K: the class loader spells names without regular expressions and keeps its loaded names in a set (`cfc2a73adc`). 17,177 names compared, none differs; 200 first arrays take 11.7 s in place of 22.6 s.

## Revival change

Revival change: none. The names, the classes and every program's results are those of before; only the time to make a class changes.
