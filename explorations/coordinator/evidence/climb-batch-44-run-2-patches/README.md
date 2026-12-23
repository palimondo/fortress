# The finished patches of climb batch 44's run 2, on run 1's tree

Which patch a rung of run 2 takes, tried on the rehearsal's tree of run 1 (`affe864fca`) on 23 December 2026: all of them on one tree, one commit for each, in the order of the manifest, built once, with both libraries.

## Which patch for which rung

Each rung's patches apply on run 1's tree alone, in the order given, with `git apply --index`. The paths are under `explorations/`.

| rung, step | patches | fitted? |
|---|---|---|
| A2 | `perf-probes/batch-44-trials/patches/`: `A3-1-tests`, `A3-2-code` | as they are |
| F1 | the same folder: `F1-1-tests`, `F1-2-code` | as they are |
| G1 to G3 | `perf-probes/dying-programs/patches/`, 1 to 6 | as they are |
| W4 compiled | `perf-probes/batch-44-trials/patches/`: `W5-1-tests`, `W5-2-code` | as they are |
| M1 | the same folder: `M1-1-tests`, `M1-2-code` | as they are |
| E1 | the same folder: `E1-1-tests`, `E1-2-code` | as they are |
| B3 | **`B/7-any-is-one-type.patch` here** | its checker hunks are in `DeclarationChoice.scala` now, line for line; the rest is unchanged |
| B4 | **`B/8-equals-by-value.patch` here**, after B3's | the hunk of `tests/XXXNumeralBesideAnyWalk.fss` is written again; the rest is unchanged |
| K3 | `compile-ladder/plan-44/probes/array-witness.patch` | as it is |

They apply too on the three rungs' own branches as they stood at 22:01 UTC, B's on D's branch among them, where D's worker has since changed what a kept answer remembers.

**The hunk written again.** Main's test had gained a function over a type parameter, `a = 7`, whose answer `=` by value makes the same on both paths. So it moved to `NumberMixedEqualityWalk`, as a value that compares equal. What stays of the accepted difference is asserted with `a SEQV 7` in its place, beside the three cases of the patch.

**What a kept answer reads (B3).** The new clause reads the type of the value, the type of the parameter, and whether the parameter is a varargs one. All three are in `QuestionShape` already, so no key changes. `programs/MeetOneCallTwice.fss` asks the same questions twice, with other numerals and with constants that the fold wrote.

## Where two of them meet

**In the text, once:** G and M in `CodeGen.methodCall`. `gather/methodCall-g-m.txt` has the lines. Everything else applies in the manifest's order.
