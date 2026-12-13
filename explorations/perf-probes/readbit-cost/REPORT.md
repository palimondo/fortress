<!-- What a written-bit per array element costs in a Java model of the unboxed store, measured 2026-12-13 by a delegated worker for the curator's choice between a read of a never-written element returning zero and raising an error (`Specification/basic/memory-model.tex:41-43`): reads of a `double[]` behind a `long[]` bitset test or a `boolean[]` test, sequential, strided and random, at 2^20 and at 2^12 elements, the initialising writes with and without the bit, and whether the test stops C2's vectorisation; a Java model, not Fortress. -->

# The written-bit's cost: a Java model

Paths are under `explorations/perf-probes/readbit-cost/` unless they start with `Specification/` or `explorations/`. This is a model in Java, not compiled Fortress, as F-11's kernel models are: no Fortress was built or run, and nothing of the original tree was touched. The numbers say what the test costs a JIT-compiled loop over a `double[]`, which is what the unboxed store's design gives a compiled loop (`explorations/representation-design/03-store-and-semantics.md`); the compiled path's other costs (boxes, the STM checks, dispatch) are not in them.

## 1. The question and what was built

The specification asks: "a program must not read values that were never written. When a program fails, it must fail gracefully by throwing an exception" (`Specification/basic/memory-model.tex:41-43`). A Java `double[]` returns 0.0 for an element never written. To raise instead, the store needs a written-bit per element, set when the element is first written and tested at every read. The honest case is measured: every bit is set, so the test passes and its throw is never taken, which is what a correct program pays.

| File | What it is |
|---|---|
| `ReadBit.java` | The probe. One thread. A `double[]` of 2^20 elements (8 MB; `-DlogN=12` gives 2^12, 32 KB) holding `i & 1023`, summed by three read patterns, each in three variants; and four forms of the initialising write. Each variant is its own method, so each gets its own JIT profile. |
| `MapProbe.java` | Section 6's second half: an elementwise map `c[i] = a[i] * 0.5 + 1.0`, which C2 can vectorise, plain and behind each test. |
| `analyze.py` | Pools the `PASS` lines of runs: the warm-up curve, the median per variant from round 10 on, p10 to p90, each run's median, and the overhead against the plain variant. |
| `run.sh` | `./run.sh OUTDIR [ROUNDS] [MS_PER_PASS]`: builds into OUTDIR, records the machine, and runs everything this report cites, one after another at `nice -n 19`. |

The read patterns:
- **seq**: `for i: s += a[i]`.
- **stride**: `s += a[idx[i]]` with `idx[i] = 17 i mod N`, a permutation; each read is 136 bytes after the last, so a new cache line, as a column walk of a row-major matrix is.
- **random**: `s += a[idx[i]]` with `idx` a shuffled permutation (seed 12345), as a gather is.

The variants of each pattern:
- **plain**: the read alone.
- **bitset**: `if ((bits[j >>> 6] & (1L << j)) == 0) throw new Unwritten(j);` before the read, `bits` a `long[N/64]` (Java's `<<` on a `long` takes the shift mod 64).
- **bool**: `if (!written[j]) throw new Unwritten(j);`, `written` a `boolean[N]`, one byte per element.

The writes, each `a[i] = (double)((i + r) & 1023)` over the whole array:
- **write-plain**: the store alone.
- **write-bitset**: also `bits[i >>> 6] |= 1L << i` per element.
- **write-bitset-word**: the store loop, then `bits[w] = -1L` for each word: what a bulk initialisation (a fill, a factory that writes every element) can do instead of a bit per element.
- **write-bool**: also `written[i] = true`.

Every read variant asserts its sum, `(N/1024) * 523,776` per sweep, exactly (the values are small integers, so the sum is exact in any order). Every write variant is checked after its pass, outside the timing: sampled values, and every bit word `-1L` or every flag `true`, starting from cleared bits and flags. Each run printed `DONE all checksums asserted`.

A run calibrates the sweeps per pass on each pattern's plain variant (30 warm sweeps, then one timed) to about 100 ms, gives every variant of the pattern that count, then runs 40 rounds; a round runs each of the 13 variants once, in a fixed order, so drift falls on all alike.

## 2. Machine

- `nproc` 4; `model name: Intel(R) Xeon(R) Processor @ 2.30GHz`, `cpu family: 6`, `model: 173`, `cpu MHz: 2300.000`; boot 2026-12-13 22:14:43 (the same host and boot as `explorations/cc64-stress/REPORT.md` section 6).
- JDK `openjdk version "25.0.5.1" 2026-11-17`, build 25.0.5.1+2-1-24.04.1-Ubuntu; default collector (G1), default heap; `_JAVA_OPTIONS` of the container adds `-XX:+UnlockDiagnosticVMOptions -XX:DisableIntrinsic=_base64_encodeBlock,_base64_decodeBlock`, which touches no code here. No Fortress, so `FORTRESS_THREADS` does not apply; the probe is one Java thread.
- Tree: `main` at 5a47d4a7d1 (record files only; the probe reads none of the tree).
- `nice -n 19`. Load (first figure of `/proc/loadavg`) 0.22 at the start, 0.69 to 0.96 between and after the runs, which is the probe's own thread and the session. No other JVM was running at the start (`ps`). Other agents may share this machine; none was seen running during these runs.

The 2^20 runs (sections 3 to 5) ran `ReadBit.java` with `LOG_N = 20` written as a constant and a sweep cap of 2,000; the file was then changed only to read `LOG_N` from `-DlogN` (default 20) and to raise the cap to 1,000,000 for the 2^12 run, whose calibration asked for 4,400 to 15,267 sweeps. No 2^20 run reached the old cap (sweeps 152 to 231 sequential, 17 to 31 gathered).

## 3. The warm-up curve

Run 1 at 2^20, ns per element read or written, rounds 0 to 11 (`python3 analyze.py run-1.txt run-2.txt`):

    seq-plain          0.680 0.546 0.531 0.532 0.539 0.543 0.528 0.528 0.520 0.537 0.524 0.536
    seq-bitset         0.778 0.666 0.653 0.650 0.639 0.654 0.646 0.642 0.627 0.639 0.627 0.646
    seq-bool           0.694 0.580 0.573 0.558 0.598 0.572 0.571 0.558 0.551 0.565 0.550 0.556
    stride-plain       5.300 4.016 4.009 4.033 4.337 4.169 4.111 4.077 4.327 4.095 4.223 4.314
    stride-bitset      6.450 4.632 4.650 4.610 4.887 4.696 4.681 4.617 4.966 4.641 4.913 4.980
    stride-bool        6.881 5.031 4.979 4.922 5.337 5.057 5.372 5.021 5.424 5.260 5.225 5.275
    random-plain       4.285 3.010 3.010 3.038 3.005 3.007 2.942 3.051 3.072 3.200 3.092 3.076
    random-bitset      6.197 3.929 4.057 3.884 4.425 4.503 3.779 3.886 3.851 4.118 4.015 3.969
    random-bool        4.986 4.777 5.245 4.944 5.859 5.754 4.907 4.832 4.926 5.365 5.479 5.160
    write-plain        0.360 0.354 0.357 0.357 0.434 0.363 0.362 0.360 0.378 0.391 0.393 0.390
    write-bitset       1.366 1.230 1.218 1.202 1.210 1.193 1.187 1.191 1.168 1.180 1.156 1.230
    write-bitset-word  0.432 0.366 0.360 0.384 0.389 0.371 0.365 0.371 0.370 0.389 0.392 0.378
    write-bool         0.485 0.448 0.445 0.464 0.457 0.451 0.443 0.446 0.454 0.462 0.473 0.456

Every variant settles by round 1 (one pass of about 100 ms after the calibration's 30 warm sweeps of the plain bodies). The steady medians below take rounds 10 to 39. The sequential and write passes stay within a few per cent of each other; the gathered passes scatter more (p10 to p90 about plus or minus 15 to 25 %), as memory-bound loops on a shared host do.

## 4. Steady medians and the per-read overhead, 2^20 elements (8 MB)

Two default-flag runs pooled, rounds 10 to 39 of each, 60 passes per variant, ns per element:

| variant | median | p10 to p90 | run 1, run 2 medians | overhead, ns | overhead, % |
|---|---|---|---|---|---|
| seq-plain | 0.537 | 0.520 to 0.622 | 0.538, 0.531 | | |
| seq-bitset | 0.645 | 0.619 to 0.697 | 0.648, 0.638 | +0.108 | +20.1 % |
| seq-bool | 0.573 | 0.546 to 0.635 | 0.573, 0.567 | +0.036 | +6.7 % |
| stride-plain | 4.208 | 3.998 to 5.273 | 4.118, 4.306 | | |
| stride-bitset | 4.775 | 4.499 to 5.994 | 4.705, 4.866 | +0.568 | +13.5 % |
| stride-bool | 5.075 | 4.875 to 6.430 | 5.001, 5.335 | +0.867 | +20.6 % |
| random-plain | 3.075 | 2.775 to 3.752 | 3.084, 3.069 | | |
| random-bitset | 3.899 | 3.516 to 5.324 | 3.899, 3.893 | +0.824 | +26.8 % |
| random-bool | 4.809 | 4.432 to 6.097 | 4.858, 4.769 | +1.733 | +56.4 % |

- Sequential, the test costs 0.04 ns (bool) to 0.11 ns (bitset) a read: 7 to 20 %.
- Gathered from memory, it costs 0.6 to 1.7 ns a read, 13 to 56 %, because the bit's own load also misses the cache: the bitset (128 KB for 2^20 elements) stays mostly cached and costs less than the `boolean[]` (1 MB), which misses as the data does (inferred from the sizes and the timings; no run counts the misses). Where the data misses the cache, the bitset is the cheaper of the two.
- The strided gather is slower than the random one here (4.2 against 3.1 ns). The probe does not explain this; it does not change the comparison, which is within a pattern.

## 5. The same at 2^12 elements (32 KB, cache-resident)

microGPT's arrays are small (the flat program's 4,192 parameters, `explorations/java-baseline/REPORT.md` section 1), so the probe ran once more at 2^12 (`-DlogN=12`, one run, rounds 10 to 39, 30 passes each):

| variant | median | overhead, ns | overhead, % |
|---|---|---|---|
| seq-plain | 0.509 | | |
| seq-bitset | 0.543 | +0.034 | +6.6 % |
| seq-bool | 0.508 | -0.001 | -0.2 % |
| stride-plain | 0.508 | | |
| stride-bitset | 0.702 | +0.194 | +38.1 % |
| stride-bool | 0.509 | +0.001 | +0.2 % |
| random-plain | 0.509 | | |
| random-bitset | 0.697 | +0.188 | +37.0 % |
| random-bool | 0.509 | +0.000 | +0.0 % |

Every plain read takes 0.51 ns whatever the pattern: the loop is bound by its chain of dependent `double` additions, one per element (Java may not reorder a `double` sum), not by the loads. The `boolean[]` test fits in the slack of that chain and costs nothing measurable; the bitset's shift, mask and test cost 0.03 ns sequential and 0.19 ns gathered (the gathered index feeds the shift, the word load and the data load, which lengthens the work per element past the chain). This is inferred from the timings; no run reads the machine code.

## 6. Vectorisation

**The baseline does not vectorise.** A run with `-XX:-UseSuperWord` (between the two default runs, 2^20) gives the same baseline:

| variant | default (pooled) | `-XX:-UseSuperWord` |
|---|---|---|
| seq-plain | 0.537 | 0.534 |
| seq-bitset | 0.645 | 0.632 |
| seq-bool | 0.573 | 0.559 |

C2 vectorises no `double` sum in strict order, so the summing loops measure the scalar cost of the test, and the bit variants lose nothing to a lost vectorisation there: their overheads with and without SuperWord agree (+0.098 and +0.025 ns without, against +0.108 and +0.036 with).

**A loop that does vectorise loses it to the test.** `MapProbe.java`, an elementwise map with no reduction, once with and once without SuperWord, rounds 10 to 39 (ns per element):

| | 2^12, default | 2^12, `-UseSuperWord` | 2^20, default | 2^20, `-UseSuperWord` |
|---|---|---|---|---|
| map-plain | 0.199 | 0.307 | 0.535 | 0.566 |
| map-bitset | 0.725 | 0.693 | 0.665 | 0.674 |
| map-bool | 0.400 | 0.374 | 0.578 | 0.603 |

- Cache-resident, the plain map vectorises (0.199 against 0.307 ns scalar). With either test it runs at its scalar speed whatever the flag (bool 0.400 and 0.374, bitset 0.725 and 0.693): the test's throw branch inside the body stops SuperWord. So the bool test costs +0.20 ns, 2.0 times the plain map, of which 0.11 ns is the lost vectorisation and the rest the scalar test; the bitset test costs +0.53 ns, 3.6 times.
- At 2^20 the map is bound by memory bandwidth (two 8 MB streams), so vectorisation gains only 6 % and the tests cost +0.04 ns (bool) and +0.13 ns (bitset), 8 and 24 %, as in the summing loops.

So the bit variants lose more than the scalar cost would explain only where the plain loop vectorises: in an elementwise loop over cache-resident data, which is microGPT's shape outside its sums.

## 7. The write side

2^20, two runs pooled (60 passes each), and 2^12 (one run, 30 passes):

| variant | 2^20 median | overhead | 2^12 median | overhead |
|---|---|---|---|---|
| write-plain | 0.371 | | 0.273 | |
| write-bitset (a bit per element) | 1.192 | +0.822 ns, +222 % | 1.134 | +0.861 ns, +315 % |
| write-bitset-word (whole words after the loop) | 0.381 | +0.010 ns, +3 % | 0.272 | -0.001 ns, 0 % |
| write-bool | 0.459 | +0.088 ns, +24 % | 0.288 | +0.015 ns, +6 % |

A bit set per element is a read-modify-write of the shared word, a dependency from one element to the next 63, and costs about 0.8 ns an element, three to four times the plain store. A bulk initialisation that sets whole words costs nothing measurable. A `boolean[]` flag costs 0.02 to 0.09 ns.

## Defects

None. Nothing of Fortress was run.

## Decisions

- The pattern sizes: 2^20 as the brief asks, and 2^12 once more because microGPT's arrays are cache-resident and the 2^20 gathers measure the cache, not the test. Alternatives: 2^20 alone, which would overstate the gathered cost for microGPT and hide the vectorisation loss. No decision of the curator covers it.
- The strided pattern reads through an index array with stride 17, not a computed `i * 17`, so that stride and random share one method and differ only in their index data. Alternative: a computed stride, which C2 can analyse and might prefetch differently. Acted on: the index array, as the brief says ("read through an index array").
- `write-bitset-word` was added beside the brief's per-element bit, because a bulk initialisation need not set the bits one by one. No decision covers it.
- `MapProbe` was added because the summing baseline does not vectorise, so it cannot show whether the test stops vectorisation; the brief's item 5 asks that.

## For FACTS

- **A written-bit test per read of a `double[]` costs, in a Java model at one thread, 0 to 0.11 ns a sequential read and 0.19 to 1.7 ns a gathered one, and it stops C2's vectorisation of an elementwise loop.** Medians (ns per read, overhead over the plain read): at 2^20 elements, a `long[]` bitset +0.108 sequential (+20 %), +0.57 strided (+13 %), +0.82 random (+27 %); a `boolean[]` +0.036 (+7 %), +0.87 (+21 %), +1.73 (+56 %); at 2^12, bitset +0.034, +0.19, +0.19 (+7 %, +38 %, +37 %), `boolean[]` +0.00 in all three. A summing loop does not vectorise (same time with `-XX:-UseSuperWord`), so there the test's cost is scalar; an elementwise map that vectorises at 2^12 (0.199 against 0.307 ns scalar) runs at scalar speed with either test: +0.20 ns (2.0 times) with `boolean[]`, +0.53 ns (3.6 times) with the bitset. Setting a bit per element at an initialising write costs +0.82 to +0.86 ns (3 to 4 times the store); setting whole words after a bulk write costs nothing measurable; a `boolean[]` flag +0.02 to +0.09 ns. Limits: a model in Java, not compiled Fortress (as F-11's models); one thread; the honest case only (every bit set, the throw never taken); the store's other costs on the compiled path not included; the 2^12 and map figures from one run each. The choice a later worker would get wrong without it: costing the raise from the summing loops alone, which hide the test in the add chain's slack, when microGPT's elementwise loops lose their vectorisation to it. Evidence: `explorations/perf-probes/readbit-cost/run.sh`, whose runs assert every checksum; measured on the 2.30 GHz Xeon (family 6, model 173) booted 2026-12-13 22:14:43, JDK 25.0.5.1, tree 5a47d4a7d1. Detail: this report, sections 4 to 7.

## Commands

- `./run.sh OUTDIR [ROUNDS] [MS_PER_PASS]` in this folder reruns everything (about 6 minutes at 40 rounds and 100 ms); `python3 analyze.py RUN...` pools runs.

## Rules for the skills

None.

## Questions for the curator

- Decision not taken: what a read of a never-written element of the unboxed store does. (a) Return zero, as Java arrays and the team's unboxed store do: no cost. (b) Raise, as `Specification/basic/memory-model.tex:41-43` asks and today's boxed store does, with a `boolean[]` written-flag: about free in a summing loop, up to +1.7 ns a read in a gather from memory, and twice the time of an elementwise loop over cache-resident data, which it keeps from vectorising. (c) Raise, with a `long[]` bitset: an eighth of the memory, cheaper than (b) in a gather from memory, dearer cache-resident (+0.19 ns a gather, 3.6 times an elementwise loop), and a bit per element at a write costs 3 to 4 times the store unless a bulk initialisation sets whole words. (d) Raise only where the compiler cannot prove every element written (a factory or a fill that writes all of them, which is most of microGPT's arrays), testing nowhere else; this probe does not measure how often that proof is available. Evidence: sections 4 to 7. Acted on: none; the probe measures only.
