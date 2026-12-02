# Reduction variables, lost updates, and two compiled array gaps

Experiment of 2026-11-30 (unskilled-fable), session on reduction variables. Tree at `ad43998a5` for the probes and `85db3e465` for the ledger write. Machine: 4 CPUs, Intel Xeon @ 2.10 GHz, JDK 25.0.4.1.

## Summary

- **Ledger:** R-59 rewritten; R-1173 and R-1174 added.
- **Not committed.** The permission system denied the commit command. As the brief says, I stopped there: nothing is committed or pushed.
- **Waiting in the working tree, uncommitted:**
  - `explorations/fortress-gap-ledger.md`
  - `explorations/fortress-gap-ledger-history.md`
  - `explorations/coordinator/experiment-2026-11-30-unskilled-fable/probes/reduction/`, which holds 8 programs.

## Defects

1. **R-59, rewritten.** `acc += e` or `acc := acc + e` in a parallel `for` loses updates above one thread, on walk and compiled. The specification makes `acc` a reduction variable there.
   - **Recording it needs way 2.** The specification settles it (`Specification/basic/evaluation/reduction.tex`, "Reduction Variables"), so it needs a gated `XXX` test asserting the exact sum.
   - **Caveat:** a race test can pass on a lucky schedule. See the decision not taken below.
   - **microGPT's exposure: none today.** No parallel loop of C4 or of the APL program writes shared state, and the quick checks agree at 1 and 4 threads.
2. **R-1173, new.** Compiled against the one library, `array[\E\](…)` links, then dies at load: 'NoClassDefFoundError: n#75$RTTIc'. It dies with numeral sizes too.
   - **Recording it needs way 2:** an `XXX` run pair in `one_library_tests/`, that is, `NameLink.test` plus `XXXName.test`, with `run_out_does_not_contain=REACHED`.
   - **Related:** the closest earlier row is 307, which records a run-time `reflect` size stopping at load, with another message.
3. **R-1174, new.** The compiled checker refuses `a[p,q] := v` on the unsized `Array[\E,(ZZ32,ZZ32)\]`, while it accepts the read `a[i,j]`.
   - **Recording it needs way 2:** an `XXX` compile test in `one_library_tests/` with `compile_err_contains=Could not check method invocation`.

**Correction to my first report:** `SUM[j <- 0#n] a[i,j]` does pass the compiled checker (`RowSumRaceC2.fss` compiles). Its runs die in the array factory (R-1173), not at the `SUM`.

## Sentences of the specification made false

None. I changed no text.

## Decisions

1. **Folder.** I put the programs in `explorations/coordinator/experiment-2026-11-30-unskilled-fable/probes/reduction/`, not `explorations/compile-ladder/plan-38/probes/<topic>/`.
   - **Why:** the coordinator reports that the work came from this experiment and that the plan-38 path was a guess. The rules ask for new files under `explorations/` and the brief's `probes/` folder, which does not fit work that was never plan 38's.
   - **No curator decision** covers this.
2. **"Found by" wording.** For the new rows I wrote `unskilled-fable experiment`, not `plan 38 probe`.
   - **Why:** the template asks for "the stream that found it … no date and no role". Plan 38 did not find these rows.
   - **R-59** keeps `ours`, its original finder.
3. **R-59 rewritten, not noted.**
   - **Why:** `ledger.py note 59 x --check` printed "now the notes have 8 left", so a note would not fit.
   - **What the rewrite changes:** the claim names `+=`; the reproducer becomes `RowSumRaceC3.fss` (it was `none`); the notes carry today's numbers and microGPT's exposure.
   - **History:** the old text is in the history file, and the notes point to it.
4. **New R-1173, not an addition to R-307.**
   - **Why:**
     - R-307 has no room (`note 307 x --check`: "now the notes have 23 left");
     - its claim leads with `bool` inference in the checker;
     - the trigger here is the ordinary factory with numeral sizes, and the message differs.
   - **Alternative:** rewrite R-307 to cover both.
   - **Class:** I chose `implementation gap (runtime)` because the failure is in `InstantiatingClassloader.readResource`. The mechanism was not investigated.
5. **New R-1174, not under R-1171.**
   - **Why:** R-1171 is a run-time failure of reads and writes on a sized `Matrix` or a view. R-1174 is a refusal by the checker on the unsized `Array`. I listed 1161 and 1171 as siblings.

## Decisions not taken

**A gated test for a race (R-59).**
- **Sources:** `reduction.tex:12-46`, a team text with its note "not yet supported" at `:15`, dated 2012 or earlier in `Specification-1.0-frozen/`; the skill, "Parallelism and mutable state": "A passing run does not prove that there is none."
- **Options:**
  - an `XXX` test at four threads asserting the exact sum. It fails nearly always, but a lucky run would turn it red;
  - a test that asserts only `atomic` and `SUM`, plus this row;
  - the row only.
- **Behaviour kept:** the row only, which is what holds today.

## Programs, commands and output

**Shell setup for every call:**

```
cd /home/user/fortress
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
export FORTRESS_HOME=$PWD TMPDIR=$PWD/tmp JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=$PWD/tmp"
unset JAVA_TOOL_OPTIONS
```

Each program ran from the scratch folder with `FORTRESS_THREADS` set as shown.

**Compiled runs** used `FORTRESS_CACHES=<copy of default_repository/caches>` for the prelude, or `FORTRESS_CACHES=<copy of caches-one> FORTRESS_LIBRARY=one` for the one library. Each compile and run was `bin/fortress compile P.fss; bin/fortress run P`.

All programs below are in `explorations/coordinator/experiment-2026-11-30-unskilled-fable/probes/reduction/`.

### `RowSumRace.fss`

A `ZZ64` 400×400 array; five trials each of plain `+=`, `atomic +=` and `SUM`. The expected sum is 1279800.

`bin/fortress walk RowSumRace.fss` at `FORTRESS_THREADS=4`:
```
SUM[j <- 0#n] a[i,j] = 1279800
trial 1: plain += gives 1241598, atomic += gives 1279800, SUM gives 1279800
trial 5: plain += gives 1153969, atomic += gives 1279800, SUM gives 1279800
```

At `FORTRESS_THREADS=1`, all five trials print 1279800 for all three forms.

Compiled on the prelude: `Function array is not defined.` (R-305).

Compiled on the one library: `Could not check method invocation Array[\ZZ64,(ZZ32, ZZ32)\]._[_]:=`. Part of this is a genuine `ZZ32` into `ZZ64` mismatch in my program, which walk does not check.

### `RowSumRace32.fss`

The same program with `ZZ32` everywhere. `compile` on the one library:
```
RowSumRace32.fss:8:31-53:
    Could not check method invocation Array[\ZZ32,(ZZ32, ZZ32)\]._[_]:=
    - (ZZ32, (ZZ32, ZZ32))->() is not applicable to an argument of type (ZZ32, ZZ32, ZZ32).
File RowSumRace32.fss has 1 error.
```

### `RowSumRaceC1.fss` and `RowSumRaceC2.fss`

Array sizes are local `ZZ32` variables. Both compile clean on the one library. `run`, at four threads:
```
Caused by: java.io.IOException: Resource not found : n#75$RTTIc.class
	at com.sun.fortress.runtimeSystem.InstantiatingClassloader.readResource(InstantiatingClassloader.java:152)
```
`RowSumRaceC2` prints the same with `n#76$RTTIc`.

### `RowSumRaceC3.fss`

No arrays: `s += f(j)` over `0#20000`. The expected sum is 259990000. Compiled and run at four threads.

On the prelude:
```
SUM[j <- 0#n] f(j) =  259990000
trial  1 : plain += gives  139326660 , atomic += gives  259990000
trial  5 : plain += gives  209841518 , atomic += gives  259990000
```

On the one library:
```
SUM[j <- 0#n] f(j) = 259990000
trial 1: plain += gives 212997711, atomic += gives 259990000
trial 3: plain += gives 242258535, atomic += gives 259990000
```

Not run under walk.

### `RowSumSlice.fss`

`bin/fortress walk RowSumSlice.fss` at four threads:
```
SUM[j <- 0#n] a[i,j] = 1279800, SUM a[i,:] = 1279800
```

### `VecLitC.fss` and `RowSumLitC.fss`

Numeral sizes. Both compile clean on the one library. `run`:
```
Caused by: java.lang.NoClassDefFoundError: n#75$RTTIc
Caused by: java.io.IOException: Resource not found : n#75$RTTIc.class
```
`RowSumLitC` prints the same with `n#76$RTTIc`.

### microGPT, committed programs (not copied)

Commands:
```
bash explorations/coordinator/tools/mg-run.sh <scratch>/mg/t1 t1 1
bash explorations/coordinator/tools/mg-run.sh <scratch>/mg/t4 t4 4
```

All four runs end the same way:
```
batch 1 step 1 loss 3.365966947584851 vs 3.365966947584851 (…): diff 0.0 PASS
step 0 batch 1: max |gradient - golden| over 4192: diff 1.1102230246251565E-16 PASS
batch 1 step 2 loss 3.4242727838717717 vs 3.424272783871772 (…): diff 4.440892098500626E-16 PASS
VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS
```

The numbers are identical at 1 and 4 threads for `MicroGptFlatQuick` and `MicroGptAplQuick`, `rc=0`. Program totals: 27/27 s at one thread, 44/47 s at four. The two programs ran at once at each thread count.

## Sources read

- **Specification:**
  - `basic/evaluation/reduction.tex:12-130`;
  - `basic/expressions/for.tex:12-36`;
  - `advanced/parallelism-locality/defining-generators.tex:255-300, 495-500`;
  - `basic/memory-model.tex:12-100, 426-437`;
  - `basic/evaluation/parallelism.tex:13-22`;
  - `basic/expressions/bindings.tex:70-85`;
  - `basic/expressions/ranges.tex:30-100`;
  - `basic/types-vals-vars.tex:345-352`;
  - `reductions.tex:100-115`.
  - `Specification-1.0-frozen/` holds the same "not yet supported" notes.
- **Code:**
  - `PreDisambiguationDesugaringVisitor.java:419-439` and `PreTypeCheckDesugaringVisitor.java:366` (`forFor` gives `g.loop(fn x => body)`);
  - `Library/FortressLibrary.fss:2499-2503` (factory with `reflect`), `:2812-2813` (`dot` is `SUM`), `:3140-3190` and `:3274-3277` (`mul`: the `j` split is sequential; the team's comments on atomic increment; blame `^5a68404fd`, 2012-07-19, import);
  - `explorations/run-c4/src/*.fss` and `explorations/apl/mg/*.fss` (every `for`, `:=` and `+=`).
- **Team usage:**
  - `ProjectFortress/demos/npbft.fss:111`, `aStar.fss:227`, `mg.fss:28` (`SUM` with subscripts);
  - `ProjectFortress/tests/buffons.fss:32,34` (`atomic +=`).
- **Record:**
  - `explorations/c4-parallelism/audit.md` (§0, §4) and `measurements/REPORT.md` (Measurement 2);
  - `explorations/microgpt-port.md:35, 84-89` (2026-08-23: seq loops for stateful training and summation order);
  - F-58, F-358, P-9, P-29, P-175; PLAN line 139 (`mul` grain, review-queue item 523).

## Ledger searches and rows read

| Search | What it printed |
|---|---|
| `grep -i "reduction var"` in FACTS, POSITIONS, ledger | R-45, R-436, R-59, R-60 |
| `grep -i "rank-2\|a\[i, *j\]\|pair subscript…"` | R-143, R-297, R-601, R-169, R-246, R-1171, R-163 |
| `grep RTTIc` | R-408, R-512, R-1012, R-763, R-995 |
| `grep "Could not check method invocation\|_\[_\]\|indexed assign…"` | R-143, R-511, R-100, R-56, R-169, R-170, R-1161 (none for the refusal) |
| `grep "local.*size\|run-time size…"` | R-25, R-307, R-518, R-712, R-720, R-767, R-1010, R-1036, R-400, R-629, R-1008, R-664, R-305, R-867, R-1158 |
| `grep -F 'n#'` plus load | nothing relevant |
| `grep "lost update\|loses updates\|reduction-variable"` in the ledger and its history | R-59, R-60, R-319, history item 28 ("Reduction variables (`acc += e`) — or … a diagnostic") |

Rows read whole: 59 (ledger and both history versions), 60, 307, 1171.

Rows read from their grep line only: 45, 305, 436, 169, 1161, 408, 763, 1012, 995.

Evidence on `+=`: every probe the record cites uses `acc := acc + x` (p11 at `e879b6a44^`, SkMySumThreads at `ab067d9b6^`, `SpecData/examples/basic/Expr.Do.mySum.fss`). This session's runs are the first recorded measurement of `+=` itself.

## Rows written (uncommitted)

- **R-59, rewritten** (1094 characters).
  - Claim: `acc += e` / `acc := acc + e` in a parallel `for` silently loses updates on both paths, where the specification makes `acc` a reduction variable; `atomic` is correct.
  - Reproducer: `…/probes/reduction/RowSumRaceC3.fss`.
  - Notes: today's numbers, the `forFor` desugaring, microGPT's exposure, and "full text: history, R-59".
- **R-1173, new** (section 9). The one library's `array[\E\](…)` links and dies at load with `n#75$RTTIc`.
  - Status and class: NEGATIVE-VERIFIED, implementation gap (runtime).
  - Reproducer: `VecLitC.fss`. Siblings: R-305, R-307.
- **R-1174, new** (section 9). The compiled checker refuses `a[p,q] := v` on the unsized rank-2 `Array`, though it accepts the read.
  - Status and class: NEGATIVE-VERIFIED, implementation gap (checker).
  - Reproducer: `RowSumRace32.fss`. Siblings: R-1161, R-1171.

Every row passed `ledger.py check --rows`, which flagged only the `?` in the number cell.

## For FACTS

1. **microGPT has no parallel loop that writes shared state.**
   - **The fact:** C4 and the APL program, with their vocabularies and loaders, have no write in a parallel loop to a location that another iteration touches. Their scalar updates are in `seq` or `while` loops; their sums are reductions; the library's `mul` keeps its contraction axis sequential.
   - **Meaning for the work:** reduction variables, and the race of R-59, are off microGPT's critical path. That holds unless `mul`'s planned grain work parallelises `j`, or new kernels use `+=` in a parallel `for`.
   - **What shows it:** `mg-run.sh … 1` and `… 4` print identical numbers and `VERDICT: 7 PASS` for both programs. There is no gated test.
   - **Detail:** this report, "Programs, commands and output" and "Sources read".
2. **The one library's array factory does not run compiled yet.**
   - **The fact:** compiled against the one library, no program that calls `array[\E\](…)` runs: it dies at load (R-1173).
   - **Meaning for the work:** a microGPT-shaped compiled test cannot make arrays through the factory.
   - **What shows it:** `bin/fortress compile VecLitC.fss; bin/fortress run VecLitC` with `FORTRESS_LIBRARY=one` prints 'Resource not found : n#75$RTTIc.class'.

## Commands I worked out

- **A compiled run without touching the shared caches:** `cp -a default_repository/caches-one <scratch>/caches-one; FORTRESS_CACHES=<scratch>/caches-one FORTRESS_LIBRARY=one bin/fortress compile P.fss; bin/fortress run P`.

## Where the brief and the rules differed

- **Folder and "found by":** see decisions 1 and 2.
- **mg runs:** the brief said to copy each program run. The two microGPT quick checks are committed programs, so I cited them by path and did not copy them.
- **Commit footer:** I used the skill's footer, `Co-Authored-By: Claude <noreply@anthropic.com>`, not one naming a model.

## Not done

- **No commit and no push:** the commit was denied by the permission system ("Destructive or Unwanted Actions").
- **No tests, gate or FACTS edits:** none were allowed.
- **Not run under walk:** `RowSumRaceC3`, `VecLitC` and `RowSumLitC`.
- **Workaround untried:** `a.put((p,q), v)` on the compiled path.
