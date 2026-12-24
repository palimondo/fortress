<!-- The gate judge's ruling of climb batch 44, run 1: the gate is red on one line, the demo Generator2Demo at the driver's 600 s limit twice. The line is cleared and the batch lands: the demo runs line by line as fast as on the base's code and as on code of 17 December, its last section reaches its end, and the machine's own speed changes by 1.8 within minutes. The next batch gives the demo a limit that guards against a hang and does not measure the machine. -->

# Climb batch 44, run 1: the gate's judge

- escalated by: the gate on `main` at `bcaa53be28`, red on one line, step 8's demos
- decision: **land**. The line is cleared. No rung's code is at fault, nothing is repaired and nothing runs again
- first launch of this role: this file did not exist

## The red

    Generator2Demo	LIMIT	rc=124	clean
    demos: 52 run, 51 reached their end
    at their limit beside the suites, run again: Generator2Demo
    demos: 1 run, 0 reached their end

The driver stops a demo after 600 s (`explorations/compile-ladder/rung-team-demos/run-demos.sh:30`). The demo has eight sections, one for each of four collections with the library's dispatch of generators, and the same four without. The first run, beside the suites, ended early in the fourth section. The second, with nothing beside it, ended in the eighth, at line 190 of the 205 that a whole run prints. Neither output holds an error or a "fail". The other 51 demos end, each 'rc=0 clean'.

So the question is whether walk became slower. This batch edits what walk runs: `ComponentWrapper.java`, the caches under it, and the parser's `Resolver.java`. The gate compared two other demos, old code with new, and found no difference, but it had not run this demo on the base, and it saw that the base was slow too. Batch 43 changed walk's choice of an overloading (`OverloadedFunction.java`, commit `82a6177fb4`) and its gate ran no demo. So three codes had to be compared, not two.

## What the runs show

All under walk at one thread, one JVM at a time with nothing beside it (load 1.0 to 1.6), each at most 120 s. The host: Intel Xeon 2.10 GHz, family 6 model 207, 4 processors, boot 2026-12-23T14:38Z. The program is the demo with its random draws replaced by fixed ones: `random(10)` became `draw(x)`, with `draw(x: ZZ32): RR64 = (((((x + 3) (x + 3) (x + 3)) 7) DIV 13) MOD 100) / 10.0`. "Base" is `5f8704a944`, run through `old-fortress.sh`. "December 17" is `059a990bb5` with uncommitted edits, a tree still built from before batches 42 and 43.

| Program | This tree | Base | December 17 |
|---|---|---|---|
| The demo's first section, 24 lines | 88.7, 71.1, 69.9 s | 80.8, 72.4, 82.0, 79.3 s | 73.7 s |
| The eighth section alone, whole | 113.3 s | 105.8 s | |
| The eighth section without its first part | 85.6 s, rc=0 | 78.4 s, rc=0 | |
| `IntegrationStats` | 80.5 s | 80.3, 80.3 s | 77.0, 74.3 s |
| C4's quick check under walk | 37.0 s | 37.7 s | |

1. **The three codes are equally fast at this demo.** The runs of one code differ by more than the codes do. In the second round, where both caches folders were warm, this tree and the base stay within 1.6 s of each other at every one of 34 lines, and print the same lines.
2. **The machine's speed changes.** A fixed loop in Python, with no Fortress in it, took 1.70 s, then 1.19 s, then 0.92 s within five minutes. The base's `IntegrationStats` took 114.1 s in the gate's probe and 80.3 s here. This tree's eighth section reached its end after 113.3 s, and twenty minutes later had printed 13 of its 24 lines when 120 s were over.
3. **The demo needs about the limit here, on any of the codes.** Eight sections of 70 to 110 s are 600 s and more. Batch 42d's whole run took about 380 s, batch 39d's about 590 s, so there was little to spare before.
4. **It reaches its end.** The gate's second run printed the first seven sections whole and the eighth up to its ninth line. The eighth section by itself printed all its 24 lines, and its second part, which holds all that the gate did not see, exits 0. No single run of the whole demo has ended on this tree; every part of it has.

## Ruling

The line is a program that met its time limit on a slow machine. Nothing is wrong with the code, and nothing that was guarded is lost: P-79 asks that each demo keeps running, and this one does. It is not R-986, the overflow on some random data, and it needs no row, since it is no gap of the language or the tree.

The limit is there to stop a demo that hangs. For this demo it measures the machine instead, and the next gate on a slow host would be red again. That is a fault of the driver, settled by the driver's own purpose, and the next batch mends it (below). It is not mended now: nothing of this batch's code depends on it.

What each side had right:

- The gate: right on the line, right to call it red, right that neither output shows an error, and right to say that its probe did not separate the machine from batch 43. Now both are separated: neither batch slowed this demo.
- The gate's note that testSystem took 11 min 54 s against 6 min 40 s: told, not red, and what is measured here fits it. The base's walk on the same host moved by 1.4 within the hour.

## One more number, looked at because it is the project's measure

The gate printed `step2=780ms` for compiled C5, 5.3 times the last landing's 146 ms, beside other jobs. The binaries that the two gates kept, each run in turn by its own code on the free machine, all 7 of 7:

| step2 | Batch 43's binary on the base | This batch's |
|---|---|---|
| C5, `MicroGptQuick`, 4 rounds | 172, 183, 174, 123 ms | 142, 184, 159, 133 ms |
| C4, `MicroGptFlatQuick`, 4 rounds, this batch's second | 148, 182, 181, 147 ms | 158, 209, 216, 150 ms |
| C4 again, 10 rounds, the order changed each time | median 159 ms, 145 to 173 | median 159 ms, 148 to 222 |

Compiled code is as fast as before. The programs' own classes are the same in both binaries. Of the library, 63 classes of `FortressBuiltin` and one of `List` differ, which is what rung C announced (`explorations/coordinator/CLIMB-BATCH-44.md:248`): numerals that are constants now, and the number of an opened name.

## For the next batch

1. In `explorations/compile-ladder/rung-team-demos/run-demos.sh`, raise the limit from 600 to 1800 s, in all three places (`:28-30`) and in the header (`:3`), and say there that it only stops a demo that hangs. It rests on the table above, and on the gate's first run, which did a little over three of the eight sections in 600 s beside the suites, so a whole run there takes about 1,500 s. All demos get it: beside the suites `BiCGSTAB` took 413 s of its 600 in this gate, and `BirdCount1z` met the limit once at a high load (`explorations/coordinator/CLIMB-BATCH-43.md:49`).
2. In the same commit, set right F-283's words "within a 600 s limit": they are false of `Generator2Demo` on a slow host. The entry's other claims stand.

## The test lines that the batch changed

None was rewritten. Every test file of `git diff 5f8704a944...HEAD` is new.
