# Step 7 with its compiles in one JVM and the runs after them, 2026-12-23, 13:36 to 14:27 UTC

**One JVM compiles the whole one-library list, 501 programs, in 222 s; the gate's step took 2,341 s for the same compiles.** The runs after it, two at a time, took 469 s. With the library's build (207 s) that is about 15 minutes in place of 52. Every verdict and every compiler message is the gate's. So are the outputs of the runs, but for three printed times and one random number.

## The 46 programs

| compile stage | time, s | processors busy, of 4 | peak memory, MiB | `RationalTest`, s | the 42 others, median, s |
|---|---|---|---|---|---|
| a JVM for each, one at a time | 269 | 2.75 | 958 | 31.1 | 4.80 |
| a JVM for each, three at a time | 189 | 3.90 | 2,374 | 63.6 | 10.17 |
| **one JVM**, the list's order | 88 | 2.5 | 1,341 | 30.2 | 0.35 |
| one JVM, the reverse order | 85 | 3.1 | 1,558 | 30.8 | 0.40 |
| one JVM, its memory cleared after each program | 75 | 2.1 | 1,164 | 23.6 | 0.32 |
| two JVMs | 66 | 3.6 | 2,444 | 31.1 | 0.70 |
| four JVMs | 80 | 3.6 | 3,367 | 48.8 | 1.50 |

The first row is this morning's 275 s again. Other agents' JVMs took 12 to 15 processor seconds beside the two orders and the two JVMs, and 7 beside the first row; beside the others, none. `RationalTest` is a third of the one JVM's time: it is the type checker's own work, which a warm JVM does not shorten much.

| run stage, each program in its own JVM | time, s | peak memory, MiB |
|---|---|---|
| one at a time | 61 | 731 |
| **two** | 49 | 910 |
| three | 54 | 874 |

## The whole list, which I ran in place of an estimate

| | time |
|---|---|
| 501 compiles in one JVM | 222 s, median 0.13 s, 90 % under 0.96 s; peak memory 1,486 MiB |
| the same in the reverse order, two JVMs | 179 s; 3,122 MiB |
| 430 runs, two at a time | 469 s; 1,704 MiB |

So the comparison with `testFast` (170 ms at the median) was fair: step 7's programs take as little once the JVM is warm. A fresh JVM spends about 4 s on starting, reading the library's trees and running cold code. A second JVM saves 43 s and doubles the memory. A fifth of the run stage's work, 191 of 906 worker seconds, is the twelve programs that must be linked, each in a fresh JVM as today. Linking them in the one JVM was not tried.

## Is it the same result?

| compared | exit codes, messages | class files in the jars |
|---|---|---|
| 46 programs: a fresh JVM each, against one JVM in both orders, cleared, two JVMs, four | equal | equal, 491 entries, each time |
| 501 programs: the list's order in one JVM, against the reverse in two | equal | equal, 4,621 entries |
| 501 programs against this morning's gate | verdicts equal | the gate kept no jars |

Two fresh runs of the 46 are equal in every file, so the comparison can see a difference.

What differs is in the analyzed trees, which a run does not read: 8 of the 501 between the two orders. Seven differ in source positions alone. The eighth, `NatOpenWalk`, also holds R-1667's numbers of opened sizes (`n#8` in one order, `n#115` in the other). No jar of the list shows them, but by R-1667 a jar can. With the memory cleared, the 46 have no difference left.

## What a program can still see of its neighbours

- **An api of the same name.** The compiler keeps each api that it has read in memory by its name alone, without its folder (`CacheBasedRepository.getApi`). I made two folders, each with its own `Twin.fsi`: the second program was refused, "Variable g is not defined", though it compiles alone. Clearing the memory between programs cures it, and costs no time that I could measure. The four folders that the step reads hold no name twice today.
- **The count of opened sizes** (R-1667), and the positions above.
- **Not the neighbours' declarations.** The checker gets only the apis that the program itself reaches (`GraphRepository.parsedApis`). Two pairs of programs built to trip it, by a coercion and by a trait of the same name in a neighbour's api, compiled as they do alone.
- **Not files.** My driver takes what each program added out of the caches folder. A harness that does not prune, as `testFast`'s, leaves the neighbours' entries there, and that decided a verdict once (R-1130).
- By reading, not by a run: the headers of all classes written so far, by class name, and the table of Java classes that apis import.

## One program that fails

- A refusal: 71 of the 501 are refused. None changed another's result.
- The time limit: a JVM cannot stop one of its threads, so at the limit the driver writes the program's 124 and ends the JVM, and a new one goes on. Tried with 12 s on `RationalTest`: the five programs around it came out equal.
- A death: the JVM killed in the middle of `RationalTest`: 137 for it, the other five equal. `System.exit` in the compiler (`Shell.java:1009`) would look the same.
- Not tried: an overflow of the stack and a full heap inside the compiler. The driver catches them and goes on. Ending the JVM there would be safer.

## Could `FileTests` carry the step?

Not as it is. It has the order already, all compiles and then all runs, and generated `.test` files could name each program. I read this in the code and ran nothing of it. What it lacks:

1. **Time limits.** Neither the compile nor the run has one (`CommandTest`, `TestTest`: `waitFor()` without a time).
2. **A fresh start after a death.** If the compiler ends the JVM, every later program is lost.
3. **Clean caches and memory** between two programs.
4. **The step's verdicts.** It does not read the `load_` keys for a compile, so they would have to be written as `compile_err_` keys of an `XXX` test. A run needs PASS in its output by default, where the step needs exit 0 and no "fail". And a compile that dies with an exception passes for any program whose name holds `XXX`, unless a key says what to expect.
5. **The link** of a program whose run failed for want of a component.
6. **The list:** which programs join, leave or are missing. `judge.py` does that from the driver's table.

The smaller way is a driver like mine, about 100 lines, in the place of the compile in `run-subset.sh`, with `judge.py` as it is.

## What else it does not show

- The numbers are of one run each, on a machine that other agents used until 13:57.
- The jars of the 501 were compared between two orders in warm JVMs, and with fresh JVMs only for the 46.
- The prelude's ten programs were not tried.
- The 120 s limit would now measure the compiler without its start: `RationalTest` takes 24 to 31 s in place of 34.

## How it was done

All beside this file, but the programs and the outputs, which stayed in the scratch folder: `OneJvm.java` (the driver, over `Shell.subMain`), `stage.sh` (one stage), `series.sh` (the runs in turn; one that other JVMs disturbed by more than 8 % of the processors was done again), `compare.py`, `against-gate.py`, `numbers.txt`, the programs in `nb/`, `nb1/`, `nb2/`, and every output in `m/`. The main tree was built again at 13:21 with the nineteen files put back, so I used a copy of `fortress-base43b`'s build, whose stamp is that of this morning's gate, with the main tree's unchanged library and tests. Nothing was written into the repository.
