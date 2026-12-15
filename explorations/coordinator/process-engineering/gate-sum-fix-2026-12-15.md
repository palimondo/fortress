# The gate's count compared by the compiled tracks' sum (2026-12-15)

Before climb batch 42's launch, the coordinator's change that `CLIMB-BATCH-42.md` names (section 2, "The merge", last bullet; section 6, "Before the launch", step 2): rungs M1 and M2 move test files from the compiler, othercompiler and library tracks into the onelibrary track, so `gate_compare`'s per-suite `COUNT DOWN` would turn the gate red by design.

## The change

`explorations/coordinator/tools/gate-functions.sh`, `gate_compare`:

- Its `key()` function, which already maps `system-<i>/X` to `system/X` so that the four system shards compare by their sum, now also maps the rows of `fast-compiler/`, `fast-othercompiler/`, `fast-library/` and `fast-onelibrary/` to one key, `compiled-tracks`. The base's and this summary's counts are summed under it, and `COUNT DOWN` and `SUITE GONE` compare the sum. Every other suite keeps its own comparison.
- `RED` (failures or errors) and `EMPTY` (no tests) are still printed per row, by the row's own suite name.
- The four tracks' own counts are kept beside the sum. Where any of them changed, one line gives the sum and each track's count before and after: `COUNT DOWN` (red, exit 1) when the sum fell, `COUNT SUMMED` (not red) when it held or rose. With no track's count changed, nothing prints, as before.
- The file's header comment says so.

`explorations/coordinator/climb-batch-workflow.md`, the gate's step 5: one sentence added after the system shards' sentence, saying the four compiled tracks are compared by their sum and what the sum's line prints.

## Verification

Against the last landed gate's summary, `explorations/compile-ladder/climb-batch-41/gate/summary.txt` (what `last_landed_summary` returns at `6bd65e9026`), sourced with `FORTRESS_HOME` set to the tree's root. The synthetic summaries are copies of that file with only the named rows changed (compiler 2114, othercompiler 263, library 86, onelibrary 243; sum 2706).

1. Unchanged counts, the landed summary against itself: green.

```
(no output)
exit=0
```

2. 50 tests moved from compiler to onelibrary (compiler 2064, onelibrary 293): green, sum kept.

```
COUNT SUMMED	compiled-tracks	2706 -> 2706	fast-compiler/CompilerJUTest 2114 -> 2064, fast-othercompiler/OtherCompilerJUTest 263 -> 263, fast-library/LibraryJUTest 86 -> 86, fast-onelibrary/OneLibraryJUTest 243 -> 293
exit=0
```

The function before the change on the same file: `COUNT DOWN	fast-compiler/CompilerJUTest	2114 -> 2064`, exit 1.

3. The sum one down (compiler 2064, onelibrary 292): red.

```
COUNT DOWN	compiled-tracks	2706 -> 2705	fast-compiler/CompilerJUTest 2114 -> 2064, fast-othercompiler/OtherCompilerJUTest 263 -> 263, fast-library/LibraryJUTest 86 -> 86, fast-onelibrary/OneLibraryJUTest 243 -> 292
exit=1
```

A fourth check, of what must not change: `fast-misc/ASTJUTest` one down, 5 tests moved from `system-0` to `system-1`, and one failure in `fast-library/LibraryJUTest` printed `RED	fast-library/LibraryJUTest	1 failures, 0 errors` and `COUNT DOWN	fast-misc/ASTJUTest	13 -> 12`, exit 1: per-suite failures, other suites' counts and the shards' sum behave as before.

`gate-functions.sh` has no test of its own; `explorations/coordinator/tools/workflow-scenarios.js`, which sources the file and checks that it defines the gate's functions, ran with `problems: 0`.

## Left for the skill writer

The `fortress-repo` skill's `references/gate.md`, step 5, says that `gate_compare` prints a line for a suite whose count fell and that "A count that rose prints nothing". After this change the four compiled tracks compare by their sum, and a changed track's count prints a `COUNT SUMMED` line that is not red.
