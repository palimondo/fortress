<!-- Brief of a probe for the probe session, 31 December 2026: the two rungs that turn the compiled tests to the one library, tried on 25 December and to be brought onto today's tree as finished patches, with R-462's question to the sources. Read README.md in this folder first. -->

# The compiled tests read the new library

Branch `probe/test-tracks`. It is no design any more, but a finished patch to be made out of a tried one: `../../compile-ladder/plan-46/probes/tests-move/REPORT.md`, section 2.2, rungs T and G.

## What goes wrong

`programs/OldLibraryAnswers.fss`, compiled on 31 December against each of the two libraries:

    x: NN64 = 3
    x^2                 old library: 5          new library: 9
    4 IN (2:6)          old library: false      new library: true

These are defects of the compiler's old library, which goes. The interpreter's library, the new one, is right. But three of the four tracks of compiled tests, some 1,400 test files, still compile against the old one.

## Why it matters

The unboxing is planned on the new library, and its first rung changes how nearly every compiled program is written. The tests that would catch its mistakes should read the library on which it is built. Each batch, too, writes more tests against the old one. It is the beginning of the switch-over's first step (`../../reviews/roots-2026-12-31/REPORT.md`, "The old library goes").

## What is there

- The report above, with every changed line tried: `evidence/respell.patch`, `hand.tsv`, `trials.tsv`; the tools `tests-move.py`, `runs.py`, `promote.py`.
- It stands on `a67d6e4a2a`. Since then climb batch 46 and the last days have brought some 240 test files and removed or renamed some 60. On today's `main` the patch no longer fits at three programs. A test that failed for its row's reason can fail for another one now, since the checker goes on after an error.
- Why turn the tracks and not move the files: its section 2.1. That is taken as decided.

**The rows** that lose their failing program, since the new library is right: the report's section 1.1, "Gone". Each stays open until the old library is deleted.

## What is decided

- P-37: one library, and the old one's tests are kept. P-38: what of the old one is still repaired.
- Three questions wait for the curator and hold up nothing here: items 663, 667 and 692. The tests that hang on the first go into `prelude_tests/` for now, as the report has it.

## What the probe has to show

1. The compiler, othercompiler and library tracks read the new library, each run once whole on the branch and green. This is the one probe that runs whole tracks, since they are its subject. Run them one after another.
2. No test has gone without a word: for each test file of the start commit the report's table says what became of it, and the counts add up.
3. Each failure that is expected still fails for its row's reason.
4. The gate, `junit.sh`, `atomic-runs.sh` and the class check know the new track and the changed folders.
5. How the time of `testFast` changes, from the runs of point 1 and not from a run made for it.

**Beside it, a look at the sources, no code: R-462.** Is a comparison smaller than `Unordered`? The two libraries of the team answer differently, and a test of theirs holds the old one's answer (the report, section 3). P-37 takes the old library's design where it is the team's later decision. So: which of the two is later, and why did they change it? If the sources settle it, say how. If not, write the question for the curator.

## What would make the rung short

Both rungs change hundreds of test files, and every batch adds some. So the patch must be quick to make again: whoever takes it on a later `main` runs a script, looks at what the script could not place, and is done. What every probe hands over stands in the README.
