# Rung P of climb batch 42c: the three pinning programs' correctness halves

- problem: the curator's words of 2026-12-14, "pin down using weights with several benchmark programs the path that we are now on, so that the workers cannot take shortcuts", and his JDK question of the same day, placed as the pinning programs' correctness halves (`explorations/coordinator/PLAN.md:136`, `:204`); the draws' cross-path half is review-queue item 660 (`explorations/coordinator/review-queue.md:482`)
- spec: `Specification/basic/operators/opr-overview.tex:172` (wraparound multiplication) and `:205` (wraparound addition and subtraction), which the generators' program runs; the draws and the weights' reader have no passage in `Specification/basic` or `basic-lib`: `grep -rn 'drandom\|pedigree' Specification --include=*.tex` prints only the Appendix I entry `Specification/appendices/changes.tex:5146`
- precedent: `ProjectFortress/tests/DrandomScheduleFreeWalk.fss:1` (draws pinned at a run and asserted at four threads); `explorations/run-c4/src/FlatData.fss:13-59` and its Java port `explorations/java-baseline/FlatData.java:23-70` (the weights' reader and the oracle); `ProjectFortress/tests/CharCodePointOutOfRangeWalk.fss:5-11` (a `try` that step 7 runs on the one library); `Library/File.fss:18-20` (a file opened by `makeJavaBufferedReader`)
- deviation: the reader is carried in the weights' program, its row store the immutable array's `init` (FlatData is on no source path that a test sees, `default_repository/configuration:44`); its files are opened by `FortressLibrary`'s `makeJavaBufferedReader` under a path relative to the run's directory, not by `File` and `System` (step 7 builds neither, NEW-P-1); the draws' program asserts that its values are one path's of two pinned sets; the generators pass their shift counts through `ZZ32` parameters (R-1277)
- historical: none: the rung adds four files to `ProjectFortress/tests/` and edits no file of the original 2012 tree

## 1. What changed and why

Four test programs, each in `ProjectFortress/tests/`, gated under walk with no `.test` file, and each passing step 7's driver under the one library. No code changes; every path the rung adds is under `ProjectFortress/tests/` or `explorations/`, so neither stage can move (STAGE_BLIND).

| program | commit | what it asserts |
|---|---|---|
| `FlatWeightsImmutableArray.fss` | `84dbd5f0d0` | the flat program's 4,192 committed weights, read from `explorations/apl/reference/dzaima/w/` by FlatData's `parseFloat` and row tokenizer into `immutableArray[\RR64\](4192)` through its write-once `init`: the count; the first weight of each of the nine matrices and the last; index 6, the reader's 0.09739277609170184 and not the text's nearest double 0.09739277609170183 (F-357, as it stands); index 717, the one weight written with an exponent, `¯4.7604947994228934E¯05`, read one ulp from its nearest double; the sum in index order, 4.289341802239089, and the sum of `(i + 1) w[i]`, -9142.626215821974; each an exact `RR64` that the Java port of the reader gives |
| `DrandomTabulateSplits.fss` | `453fd72b9f` | `array[\RR64\](4192).tabulate` of `drandom(1.0)` and `immutableArray[\ZZ32\](1000).tabulate` of `drandomZZ32(1000000)`, both ranges longer than the grain's default of 16: every draw in its range, and the draws' sum, first and last values, the integer draws' sum and last value equal to walk's or the compiled path's set, each pinned from a run at one thread |
| `XXXDrandomTabulatePathsAgree.fss` | `453fd72b9f` | the same tabulates draw under walk the compiled path's set: an expected failure under walk while review-queue item 660's default (a) keeps each path on its own tree of tasks, its message naming the item; it passes compiled |
| `SplitMixLxmJdkOutputs.fss` | `247c4cf8ac` | SplitMix64 (the JDK's `SplittableRandom`: Weyl step by `9E3779B97F4A7C15_16`, Stafford's mix 13) and `L64X128MixRandom` (its seed constructor's Murmur and Stafford mixes, the LCG `s := M s + a`, xoroshiro128 v1.0, Lea's mix of `s + x0`), written over `NN64`'s `DOTPLUS`, `DOTTIMES`, `BITXOR`, `BITOR`, `LSHIFT` and `RSHIFT`: the first four outputs of each from the seeds 0 and `DEADBEEFCAFEBABE_16` equal the JDK's |

Each file holds one comment line, which says what it checks.

### The runs, on each path

Walk, through the harness, the three plain programs (at four threads):

    explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-tests-pinning-programs/h1 ProjectFortress/tests/FlatWeightsImmutableArray.fss ProjectFortress/tests/DrandomTabulateSplits.fss ProjectFortress/tests/SplitMixLxmJdkOutputs.fss
    . interpret tmp/rung-tests-pinning-programs/h1/tests/SplitMixLxmJdkOutputs
     OK (time = 10834ms)
    . interpret tmp/rung-tests-pinning-programs/h1/tests/FlatWeightsImmutableArray
     OK (time = 20641ms)
    . interpret tmp/rung-tests-pinning-programs/h1/tests/DrandomTabulateSplits
     OK (time = 1187ms)
    OK (3 tests)

`SplitMixLxmJdkOutputs.fss` again after its shift helpers were renamed (`ushr`, `shl`), its last code state: `OK (1 test)`, same command with that file alone.

The expected failure, its line echoed in the call that ran it:

    Expected failure: the harness reports XXXDrandomTabulatePathsAgree green as an expected failure (OK, 'Saw expected failure'), walk's draws not the compiled path's: its assert prints sum 2131.686904704348, not 2090.7165679717327, under review-queue item 660's default (a)
    explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-tests-pinning-programs/h1 ProjectFortress/tests/XXXDrandomTabulatePathsAgree.fss
    FAIL: the draws equal the compiled path's, where review-queue item 660's default (a) keeps each path on its own tree of tasks: sum 2131.686904704348, first 0.5554056366496434, last 0.5415391027334184, integer sum 493567863, last integer 421986
    FortressException: FailCalled
     OK Saw expected exception
    OK (1 test)

The same test red where the difference is made not to show, its expected set replaced for one run by walk's own, then restored (`tests-writing.md`, "Writing an `XXX` test"):

    Expected: red, the defect made not to show for one run (the expected values set to walk's own draws): the harness reports the XXX test failing, it passed when expected to fail
     Missing expected failure
    1) tmp/rung-tests-pinning-programs/h1/tests/XXXDrandomTabulatePathsAgree(com.sun.fortress.tests.unit_tests.FileTests$InterpreterTest)junit.framework.AssertionFailedError: Expected failure or exception, saw none. InterpreterTest tmp/rung-tests-pinning-programs/h1/tests/XXXDrandomTabulatePathsAgree
    FAILURES!!!
    Tests run: 1,  Failures: 1,  Errors: 0

That each plain program's asserts run: a copy of each with one expected value changed, run under walk from `ProjectFortress/` (`timeout -k 5 120 ../bin/fortress ../tmp/rung-tests-pinning-programs/mut/<P>.fss`), the expectation echoed before:

    Expected: each mutated copy prints one FAIL line naming the changed value and exits non-zero
    FAIL: the weights' sum in index order is 4.289341802239089, not 4.289341802239089
    FlatWeightsImmutableArray rc=1
    FAIL: the draws are those of one path's tree of tasks, not sum 2131.686904704348, first 0.5554056366496434, last 0.5415391027334184, integer sum 493567863, last integer 421986
    DrandomTabulateSplits rc=1
    FAIL: L64X128MixRandom from seed DEADBEEFCAFEBABE_16 output 4 is 9862487615419106194, not 9862487615419106195
    SplitMixLxmJdkOutputs rc=1

(The weights' message spells its expected sum as text, so the changed copy prints the unchanged text beside the value it read.)

The compiled path, by step 7's own driver on a list of the four, each under each library (a list of eight lines, each program under `one` and under `prelude`), at the code state before the generators' helpers were renamed:

    explorations/coordinator/tools/suite-compiled/run.sh tmp/rung-tests-pinning-programs/suite-list.tsv - tmp/rung-tests-pinning-programs/suite tmp/rung-tests-pinning-programs/suite-out
    LISTED	8	PASS 4	FAIL 4	LEAVES 0	GONE 0
    tests/FlatWeightsImmutableArray.fss	one	listed	PASS
    tests/DrandomTabulateSplits.fss	one	listed	PASS
    tests/XXXDrandomTabulatePathsAgree.fss	one	listed	PASS
    tests/SplitMixLxmJdkOutputs.fss	one	listed	PASS

Under the compiler's prelude each stops at the compile (`File FlatWeightsImmutableArray.fss has 3 errors.`, the others 2): the prelude has no arrays and no `NN64` operators of these spellings (`compiler.md`, "The compiler's prelude"), so the gate's step 7, which tries every program of `tests/` that the batch adds, joins each under the one library. Then by hand, on the final code, from `ProjectFortress/` with `FORTRESS_LIBRARY=one` and the one library's jars in the worktree's `caches-one`, each compiled and run at one thread and at four:

    for p in SplitMixLxmJdkOutputs DrandomTabulateSplits XXXDrandomTabulatePathsAgree FlatWeightsImmutableArray; do ../bin/fortress compile tests/$p.fss; for t in 1 4; do FORTRESS_THREADS=$t ../bin/fortress run $p; done; done
    SplitMixLxmJdkOutputs compile rc=0
    SplitMixLxmJdkOutputs run threads=1 rc=0
    SplitMixLxmJdkOutputs run threads=4 rc=0
    DrandomTabulateSplits run threads=4 rc=0
    XXXDrandomTabulatePathsAgree run threads=4 rc=0
    FlatWeightsImmutableArray run threads=4 rc=0

(every one of the twelve lines rc=0). The weights' program also runs under walk from the tree's root, `bin/fortress ProjectFortress/tests/FlatWeightsImmutableArray.fss`, rc=0, as `ant testSystem` runs it ("Decisions", 3).

### The draws' values, and the split

The values come from a probe whose `drawn()` is the test's, printed, at one thread and at four on each path (the probe is the test's `drawn()` and one `println` of its six values, run from a scratch folder):

    walk threads 1:     sum 2131.686904704348 first 0.5554056366496434 last 0.5415391027334184 isum 493567863 ilast 421986 inRange 5192
    walk threads 4:     sum 2131.686904704348 first 0.5554056366496434 last 0.5415391027334184 isum 493567863 ilast 421986 inRange 5192
    compiled threads 1: sum 2090.7165679717327 first 0.6916539977443257 last 0.9724296418849325 isum 512272274 ilast 443164 inRange 5192
    compiled threads 4: sum 2090.7165679717327 first 0.6916539977443257 last 0.9724296418849325 isum 512272274 ilast 443164 inRange 5192

That the ranges split at the default: with `FORTRESS_LOOP_CHUNK=5000`, where neither range splits, each path draws other values (compiled `sum 2102.5334917662135 ... last 0.08674024521003365`; walk `sum 2109.281298058186 first 0.841313784608807 ...`). The harness gives a test's JVM no variable of the run's own (the brief), so the tests run at the default alone; the draws at two values of the knob are the timing half's.

## 2. The JDK's values, and the weights' oracle

`PinningOracle.java`, whose whole text follows, compiled with the Java port of the flat program's reader beside it (`javac -d out --release 21 explorations/java-baseline/FlatData.java PinningOracle.java`):

```java
// The expected values of the three pinning programs, computed outside them:
// the committed weights through the Java port of the flat program's reader
// (explorations/java-baseline/FlatData.java, which keeps FlatData.fss's
// arithmetic), and the first outputs of the JDK's SplittableRandom and
// L64X128MixRandom from two seeds, from the JDK's own classes.
import java.util.SplittableRandom;
import java.util.random.RandomGenerator;
import java.util.random.RandomGeneratorFactory;

public final class PinningOracle {
    static final String[] NAMES = {"wte", "wpe", "lm_head", "attn_wq", "attn_wk", "attn_wv", "attn_wo", "mlp_fc1", "mlp_fc2"};

    public static void main(String[] args) {
        String what = args[0];
        if (what.equals("weights")) weights(args[1]);
        else if (what.equals("splitmix")) generators("splitmix");
        else if (what.equals("lxm")) generators("lxm");
    }

    static void weights(String dir) {
        double[] p = FlatData.loadParams(dir, i -> NAMES[i], 9, 4192);
        System.out.println("java " + System.getProperty("java.version"));
        System.out.println("count " + p.length);
        int off = 0;
        for (int m = 0; m < 9; m++) {
            String[] lines = FlatData.readLines(dir + "/" + NAMES[m] + ".txt");
            int n = 0;
            for (String line : lines) n += FlatData.numbersOf(line).length;
            System.out.println("matrix " + NAMES[m] + " first index " + off + " count " + n + " value " + p[off] + " bits " + Long.toHexString(Double.doubleToRawLongBits(p[off])));
            off += n;
        }
        System.out.println("last index 4191 value " + p[4191] + " bits " + Long.toHexString(Double.doubleToRawLongBits(p[4191])));
        double s = 0.0, w = 0.0;
        for (int i = 0; i < p.length; i++) { s = s + p[i]; w = w + (double) (i + 1) * p[i]; }
        System.out.println("sum " + s + " bits " + Long.toHexString(Double.doubleToRawLongBits(s)));
        System.out.println("weighted sum " + w + " bits " + Long.toHexString(Double.doubleToRawLongBits(w)));
        // the first indices where the reader's value is not the double nearest to the text
        int shown = 0;
        int k = 0;
        for (int m = 0; m < 9; m++) {
            for (String line : FlatData.readLines(dir + "/" + NAMES[m] + ".txt")) {
                for (String tok : line.trim().split(" +")) {
                    double x = FlatData.parseFloat(tok), y = Double.parseDouble(tok.replace('\u00af', '-'));
                    if (tok.indexOf('E') >= 0 || tok.indexOf('e') >= 0)
                        System.out.println("exponent index " + k + " text " + tok + " reader " + x + " bits " + Long.toHexString(Double.doubleToRawLongBits(x)) + " nearest " + y);
                    if (x != y && shown < 3) {
                        System.out.println("misrounded index " + k + " text " + tok + " reader " + x + " nearest " + y
                            + " ulps " + (Double.doubleToRawLongBits(x) - Double.doubleToRawLongBits(y)));
                        shown++;
                    }
                    k++;
                }
            }
        }
    }

    static void generators(String which) {
        System.out.println("java " + System.getProperty("java.version"));
        long[] seeds = {0L, 0xDEADBEEFCAFEBABEL};
        for (long seed : seeds) {
            RandomGenerator g = which.equals("splitmix") ? new SplittableRandom(seed)
                : RandomGeneratorFactory.of("L64X128MixRandom").create(seed);
            StringBuilder b = new StringBuilder(which + " seed " + Long.toUnsignedString(seed) + " (" + Long.toHexString(seed) + "):");
            for (int i = 0; i < 4; i++) b.append(' ').append(Long.toUnsignedString(g.nextLong()));
            System.out.println(b);
        }
    }
}
```

Its output, each command with the JDK that ran it (the `?` is the weight file's `¯`, the terminal's rendering):

    $ java PinningOracle weights explorations/apl/reference/dzaima/w   (JDK 25)
    java 25.0.5.1
    count 4192
    matrix wte first index 0 count 432 value -0.04273180935726127 bits bfa5e0f197606e9e
    matrix wpe first index 432 count 256 value -0.02223609248240166 bits bf96c50ee802d000
    matrix lm_head first index 688 count 432 value -0.03977203943859146 bits bfa45d00315e31a5
    matrix attn_wq first index 1120 count 256 value 0.045191756482706506 bits 3fa7235fb848b6e7
    matrix attn_wk first index 1376 count 256 value -0.045615793015007726 bits bfa75af4065c72cf
    matrix attn_wv first index 1632 count 256 value 0.016804647747696872 bits 3f91353cd1fd1705
    matrix attn_wo first index 1888 count 256 value -0.09194419703796004 bits bfb789a7a755c3c5
    matrix mlp_fc1 first index 2144 count 1024 value 0.1953066230290741 bits 3fc8ffceb34d10c0
    matrix mlp_fc2 first index 3168 count 1024 value -0.02861641983598376 bits bf9d4d9f6d4bef88
    last index 4191 value -0.09496111892676082 bits bfb84f5f342e97d6
    sum 4.289341802239089 bits 4011284937a7ee2b
    weighted sum -9142.626215821974 bits c0c1db5027d70dcf
    misrounded index 6 text 0.09739277609170183 reader 0.09739277609170184 nearest 0.09739277609170183 ulps 1
    misrounded index 12 text 0.046982695064467506 reader 0.04698269506446751 nearest 0.046982695064467506 ulps 1
    misrounded index 17 text 0.010599800147909033 reader 0.010599800147909032 nearest 0.010599800147909033 ulps -1
    exponent index 717 text ?4.7604947994228934E?05 reader -4.760494799422893E-5 bits bf08f56d8edfe68f nearest -4.7604947994228934E-5
    $ java PinningOracle splitmix   (JDK 25)
    java 25.0.5.1
    splitmix seed 0 (0): 16294208416658607535 7960286522194355700 487617019471545679 17909611376780542444
    splitmix seed 16045690984503098046 (deadbeefcafebabe): 972095092378118610 5268643614968304703 4787937682015542909 15477334834514230341
    $ java PinningOracle splitmix   (JDK 21)
    java 21.0.13.1
    splitmix seed 0 (0): 16294208416658607535 7960286522194355700 487617019471545679 17909611376780542444
    splitmix seed 16045690984503098046 (deadbeefcafebabe): 972095092378118610 5268643614968304703 4787937682015542909 15477334834514230341
    $ java PinningOracle lxm   (JDK 21; the JDK 25 here has no jdk.random module)
    java 21.0.13.1
    lxm seed 0 (0): 5462611082047578805 6542559582828032015 3684453750024441887 9858913235383984852
    lxm seed 16045690984503098046 (deadbeefcafebabe): 720821224502885309 3623878904766665204 17783035439161962393 9862487615419106195

Index 717's reader value is one ulp below its nearest double in magnitude (its bits less the nearest's bits, -1, by `struct` in Python). The JDK 25 installed here holds no `jdk.random` module (`java --list-modules` lists none, and its `jmods/` has no `jdk.random.jmod`), so `L64X128MixRandom`'s values are JDK 21's; the algorithm is the one of JDK 17's JEP 356 in both, and `SplittableRandom`'s values are the same under the two JDKs. The Fortress code follows the JDK's bytecode, read with `javap -c -p -constants` (no source archive is installed): `java.util.SplittableRandom`'s `mix64`, `nextSeed`, `nextLong` and its seed constructor (JDK 25), `jdk.random.L64X128MixRandom`'s seed constructor and `nextLong` (JDK 21), and `jdk.internal.util.random.RandomSupport`'s `mixMurmur64`, `mixStafford13` and `mixLea64` (JDK 25). The four-argument constructor's reseed where `x0` and `x1` are both 0 is not written: neither seed reaches it, since the run's outputs equal the JDK's.

## 3. Where it belongs, and the precedent search

Tests only, in `ProjectFortress/tests/`, the gated walk folder that step 7 also compiles (fork X18: one walk program that step 7 compiles, no compiled twin). The draws' family: `DrandomScheduleFreeWalk`, `DrandomRangeWalk` and `DrandomSpawnWalk` pin walk's values, and `one_library_tests/OneLibraryRunDrandomScheduleFree` the compiled path's; each is a program of one path's values, which step 7 cannot list, so the tabulates, which step 7 compiles, are a file of their own and no case is added to those. The wrapping operators' family, `WrapOperatorsRungD.fss`, asserts each operator's spelling and boundary; the generators are a benchmark's program over them, a new family. The weights' reader has no test family in `tests/`; the model's quick checks read the same files through the same reader, with no expected value of their own (F-357, "No check depends on it"). No file of the original tree is edited, so no row cites a file the rung edits (`ledger.py find --open --all --cites` on each new path prints no row).

## 4. What the specification settles

The wrapping operators' meaning (`opr-overview.tex:172`, `:205`), which the generators' outputs show at 64 bits on both paths. The draws are defined by no passage, and their cross-path difference is R-1469, CONTESTED, its repair the curator's (item 660). The reader's rounding is the model program's own code, not the specification's.

## 5. Programs run old against new

None: the rung changes no code, so the base's code and the rung's are one code state, and every run above is the base's code with the four tests beside it.

## 6. Sentences of the specification made false

None: the rung adds tests only and closes no row.

## 7. Points to report reached

1. Each program, its folder and form, what it asserts, and its run on each path: section 1, the table and "The runs, on each path".
2. The JDK's values, the Java program and its output: section 2.
3. Each value that the two paths give differently: only the draws, under item 660's default, in `XXXDrandomTabulatePathsAgree.fss`; no other value differs (the weights' thirteen values and two checksums, and the generators' sixteen outputs, are the same on both paths). The reserved point, a value that differs other than the draws, is not reached.
4. The drift check's places: the rung adds no decision site; no program keys an assertion to a path's name (the draws' program asserts the OR of two pinned sets, chosen by no path); every expected value is computed outside the program under test: the weights' by the Java port of the reader over the files, the generators' by the JDK's own classes, the draws' by the probe's runs at one thread, asserted at four.
5. The files added, for STAGE_BLIND: `ProjectFortress/tests/FlatWeightsImmutableArray.fss`, `ProjectFortress/tests/DrandomTabulateSplits.fss`, `ProjectFortress/tests/XXXDrandomTabulatePathsAgree.fss`, `ProjectFortress/tests/SplitMixLxmJdkOutputs.fss`; with this report and `record.md`.

## 8. Decisions

1. **The reader carried in the weights' program.** FlatData's api is on no source path that a test sees (`default_repository/configuration:44`: the run's directory, `LibraryBuiltin`, `Library`, `test_library`), the harness reads no source-path key, and the section's files are the three programs in `tests/`. So the program holds FlatData's `parseFloat` (`explorations/run-c4/src/FlatData.fss:13-41`) and its row tokenizer (`:44-59`) line for line, and its `readLines` (`:68-79`) with the file opened as decision 2 says. Ways not taken: a copy of FlatData in `test_library/`, a second copy of model code on every program's source path and a file outside the section's list; reading the weights with `Double.parseDouble`'s rounding, which is not the model's reader (F-357).
2. **The files opened through `FortressLibrary`'s own `makeJavaBufferedReader`, not `File` and `System`.** The step 7 driver builds no library component outside the fourteen that `OneLibraryComponents.test` compiles and links only a program that imports a `test_library/` helper, so a draft that imported `File` and `System` as FlatData does compiled and died at its run, 'Resource not found : System.class' (NEW-P-1). `File`'s `FileReadStream` is that reader under a wrapper (`Library/File.fss:18-20`, `:34`). Ways not taken: the imports, walk only, off step 7's list; an edit of the step 7 driver, a tool outside the rung.
3. **The weights' path relative to the run's directory, tried from `ProjectFortress/` first and from the tree's root after a `FileNotFoundException`.** `harness-one.sh` and step 7's driver run from `ProjectFortress/` (`explorations/compile-ladder/rung-inference-walk/harness-one.sh:36`, `explorations/compile-ladder/repair-r1-atomic-static/run-subset.sh:154`); `ant testSystem`'s junit task names no directory (`build.xml:1514-1536`), so its JVM runs where ant runs, the tree's root by `gate.md`. Shown from both: rc=0 under walk from each. Ways not taken: `System`'s `getProperty("fortress.autohome")`, as `tests/FileConversion.fss:116` reads its file, refused by decision 2; one fixed relative path, red under one of the two runners.
4. **The write-once store is the loader's own store.** The tokenizer's `out[off + k] := v` is `out.init(off + k, v)` on `immutableArray[\RR64\](4192)`, so each weight is written once, by the loader, into the store at real size. Ways not taken: `loadParams` into a `Vector` and a copy into an immutable array, where the write-once store holds a copy; `freeze()` of the vector.
5. **Exact values as decimal numerals.** Each expected `RR64` is the Java double's shortest text, a numeral that converts with one rounding into that double (`revival-changes.md`, "Numbers"); the bits are in section 2. Way not taken: `rawBits` against signed `ZZ64` numerals of the bit patterns, unreadable.
6. **Two checksums in index order.** A sequential sum and the sum of `(i + 1) w[i]`, in a `seq` loop, so that each rounding is the Java loop's; the second moves where two weights trade places. Way not taken: a parallel `SUM`, whose last bits depend on the grain (F-506).
7. **The draws' program asserts that its values are one of two pinned sets, walk's or the compiled path's; the cross-path comparison is the `XXX` program, which asserts the compiled path's set under walk.** The section asks for one draws' program that step 7 compiles on the one library with each path's determinism asserted, and the two paths draw different values by design (R-1469, item 660's default (a)); each set is pinned from a run at one thread and asserted at four (walk's harness), at one (step 7) and by hand at four compiled. The `XXX` program asserts the compiled path's set, so walk fails it, and the compiled path passes it, as the `XXX...Walk` programs on step 7's list do (`suite-compiled/README.md`, "The step"); step 7 therefore checks the compiled set twice, once in each program. Ways not taken: walk's set alone in the plain program and the compiled set alone in the `XXX` program, which keeps each set once but leaves the draws' program off step 7's list; two plain programs, one in `one_library_tests/` (the `DrandomScheduleFree` pair's form), a compiled twin that fork X18 rules out; the comparison left out, where the `XXX` form above compares the paths.
8. **Ranges of 4,192 and 1,000 elements, a mutable and an immutable array, `drandom` and `drandomZZ32`.** 4,192 is the weights' count, the curator's "large array"; both exceed the grain's 16, and the runs at `FORTRESS_LOOP_CHUNK=5000` show the draws move when the ranges do not split. Way not taken: one range only.
9. **The generators as objects with `var` fields over `NN64`.** As the JDK's classes, `nextLong()` a dotted method that steps the state; `NN64` because its `RSHIFT` is Java's `>>>` (`ProjectFortress/src/com/sun/fortress/nativeHelpers/simpleUnsignedLongArith.java:294-297`) and its values print and compare as the JDK's `Long.toUnsignedString`. Ways not taken: `ZZ64`, whose expected values would be signed and whose right shift is not the JDK's `>>>`; state threaded through function results.
10. **Shift counts through `ZZ32` parameters and multipliers as typed `NN64` bindings.** The first draft wrote `z0 RSHIFT 30`, which the compiled checker refuses under the one library: 'Ambiguous coercion in call to operator RSHIFT: of the declarations applicable to an argument of type (NN64, NaturalNumeral[\2,10,30\]) only by coercion, none is more specific than every other: (NN64, ZZ64)->NN64; (ZZ, ZZ32)->ZZ.' (four such errors, `fortress compile tests/SplitMixLxmJdkOutputs.fss`), R-1277, whose claim holds this case; walk ran it. Way not taken: the numeral counts, which keep the program off the compiled path until R-1277 is fixed, the case already held by R-1277's tests.
11. **Seeds 0 and `DEADBEEFCAFEBABE_16`, four outputs each.** The second has its top bit set, so the numeral and the unsigned values pass 2^63.
12. **The list of step 7 not edited.** The gate's step 7 tries each program that the batch adds and joins the ones that pass (`suite-compiled/README.md`, "The step"), and the rung's change is not on the compiled path, so its step 10 adds nothing; the section allows nothing under `explorations/` but this report and `record.md`.
13. **Two rows of the record.** NEW-P-1 for step 7's unbuilt library components (home 3: a tool's gap that no program can observe), its probe not committed; R-1469's notes name the two draws' programs, its whole new line cut back to fit (`record.md`).

## 9. Defects measured, and their homes

- **Step 7 builds no library component outside the fourteen** (NEW-P-1): home 3, a ledger row; no gated test can observe a gap of the gate's tool. Shown by step 7's driver on a probe in `tests/` that imports `System` (since removed):

      explorations/coordinator/tools/suite-compiled/run.sh tmp/rung-tests-pinning-programs/suite-list-probe.tsv - tmp/rung-tests-pinning-programs/suite tmp/rung-tests-pinning-programs/suite-out-probe
      FAIL	one	tests/SystemImportProbe.fss	run exit 1: java.lang.NoClassDefFoundError
      Caused by: java.lang.NoClassDefFoundError: System
      Caused by: java.io.IOException: Resource not found : System.class

  and by hand, the same probe from its folder with `FORTRESS_LIBRARY=one`: `fortress compile` then `fortress run`, 'Resource not found : System.class', rc=1; `fortress link SystemImportProbe.fss` then `fortress run`, 'PASS', rc=0. 89 of the 1,092 programs of `tests/` import a library component outside the fourteen (9 `System`, 11 `File`), by a grep of their `import` lines.
- **R-1277 on `NN64`**: the compiled checker refuses a numeral shift count of an `NN64` (decision 10). Home: R-1277's row and its gated tests (`tests/FlatTowerRungF.fss`, `one_library_tests/XXXOneLibraryFixedWidthOverflowRungB.test`); its claim, a numeral at a parameter of a trait type that the numeral's default extends, as `AnyIntegral`, holds this case, so no row changes.
- **The draws differ between the paths** (R-1469, CONTESTED, its repair the curator's): not a defect under item 660's default (a); its comparison is `XXXDrandomTabulatePathsAgree.fss`, its two values `DrandomTabulateSplits.fss`, and R-1469's notes name both.

## 10. Commands worked out

- The JDK's `L64X128MixRandom` on this machine: JDK 21's `java`, since the installed JDK 25 has no `jdk.random` module: `/usr/lib/jvm/java-21-openjdk-amd64/bin/java -cp out PinningOracle lxm`; its bytecode by `/usr/lib/jvm/java-21-openjdk-amd64/bin/javap -c -p -constants --module jdk.random jdk.random.L64X128MixRandom`. The installed `src.zip` links of both JDKs point to no file.

## 11. Rules for the skills

- A program of `tests/` meant for step 7 imports no library component outside the fourteen of `OneLibraryComponents.test` (NEW-P-1); it reads a file through `FortressLibrary`'s `makeJavaBufferedReader`, under a path that both `ProjectFortress/` and the tree's root reach.
- `harness-one.sh` and step 7's driver run a program from `ProjectFortress/`, `ant testSystem` from where ant runs; a test that reads a file of the tree does not assume one of the two.
