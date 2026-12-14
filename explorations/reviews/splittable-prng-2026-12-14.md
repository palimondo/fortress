<!-- Reference research for the future discussion of review-queue item 660 (parked): the lineage from DotMix through the tree's pedigree generator and SplitMix to JDK 8's SplittableRandom, what came after (LXM and JDK 17's RandomGenerator API, xoshiro, PCG, wyrand, and the 2023-2024 pedigree design of Julia's task RNG), the curator's 2019 Swift fork of Lemire's SwiftWyhash, per-draw costs and quality as their sources report them, the kinship of PRNG mixers with hash finalizers, and the pedigree-versus-split trade for fork-join; written 2026-12-14 by a delegated worker from `main` at `fed68d9ed8`, deciding nothing. -->

# Splittable PRNGs in 2026: lineage, successors and costs

Item 660 is parked (curator, 2026-12-13). This note informs its future discussion and decides nothing about `drandom` or `drandomZZ32` (P-187), item 660's fork R1 or the grain question.

"Read" marks a claim taken from a source or the code. "Run" marks one that a command in this work showed. Every web source was fetched on 2026-12-14.

## 1. The lineage

1. **DotMix** (Leiserson, Schardl and Sukha, "Deterministic Parallel Random-Number Generation for Dynamic-Multithreading Platforms", PPoPP 2012), read through the SplitMix paper's account of it (section 2; the extract `research/extracts/SplitMix-OOPSLA2014-extract.md`). Every generate action has a pedigree: its path of rank numbers from the root task. A draw computes μ(σ + Σ γ_k j_k mod p), with p = 2^64 − 59, a table of random coefficients γ_k indexed by depth, and μ four rounds of the RC6-style f(z) = φ((2z² + z) mod 2^64), where φ swaps the 32-bit halves. Each task keeps a counter and a parent pointer. Cost: "Computing a dot product involves following the chain of parent pointers from the current task to the root task ... LSS ... tried 'memoizing' ... to allow generate operations to be performed in time O(1) rather than O(d) ... but did not see any speed benefit in practice" (SplitMix paper, section 2). So published DotMix costs O(depth) per draw. LSS implemented it in MIT Cilk 5.4.6. For one benchmark, DotMix was "about 2.3 times as slow as using Mersenne Twister" (SplitMix paper, section 6, citing LSS section 6). It was tested with DieHarder (LXM paper, section 1).
2. **The tree's generator** (Claire Alvis, June and July 2012; David Chase added the odd coefficient table; git log `60144fe6e7`, `268718eea9`, `5a68404fdf`, `1642a5d12c`; read). The opus48 review (`explorations/coordinator/process-engineering/opus48-review-2026-12-13.md`, section 2.1) established its shape: a pedigree DotMix carried through several of the changes that the SplitMix paper's section 2.1 makes. In the code (read):
   - Each task keeps `depth`, `nextMagicNumber`, `gamma` and `dotProduct` (`runtimeSystem/BaseTask.java:63-111`; walk's `interpreter/evaluator/tasks/BaseTask.java:40-64`, a `Pedigree` object).
   - A draw runs `dotProduct += nextMagicNumber` and a child runs `gamma += nextMagicNumber`. There are no counters and no walk up the parents (the paper's changes 3, 5, 6 and 7), and the arithmetic is modulo 2^64 with odd coefficients, not modulo LSS's prime.
   - The coefficients are the paper's Figure 5 table of 1,024 longs, made odd (`useful/MagicNumbers.java:135`, `oddLongRandomBits`). They are indexed by `depth & 1023` (`MagicNumbers.java:394-395`).
   - It keeps LSS's four-round RC6 mix, `NUMBER_OF_MIXES = 4`, `2*z*z + z` and then a 32-bit rotate (`nativeHelpers/DeterministicRandom.java:20-48`), which the paper's change 8 replaced with the MurmurHash3 finalizer.
   - **A draw costs O(1), not O(depth).** One add, then the mix. Depth enters in only two places: the table load when a task is made, and the wrap of the coefficients at depth 1024 (section 4).
3. **SplitMix** (Steele, Lea and Flood, "Fast Splittable Pseudorandom Number Generators", OOPSLA 2014, DOI 10.1145/2660193.2660195; open copy at gee.cs.oswego.edu/dl/papers/oopsla14.pdf; read). It is derived from DotMix by ten changes (section 2.1). The paper says "(Our earliest prototype was actually done within the runtime system for Fortress [1], for which language the LSS design seemed ideal.)" (section 2.1). The intermediate Scala version keeps a pedigree and switches the mix to MurmurHash3's finalizer. The end point (section 2.4) has no pedigree at all. An object holds a `seed` and an odd `gamma`. `nextSeed` adds gamma to the seed, a Weyl sequence, and the output is `mix64(seed)`. `split()` makes a new object whose seed is `mix64(nextSeed())` and whose gamma is `mixGamma(nextSeed())`.
4. **JDK 8's `java.util.SplittableRandom`** (OpenJDK `jdk8u`, `jdk/src/share/classes/java/util/SplittableRandom.java`, read). This is the same algorithm with different mixers (below). It is unchanged in current OpenJDK `master` (`src/java.base/share/classes/java/util/SplittableRandom.java:186-212`, read), where since JDK 17 it also implements `RandomGenerator.SplittableGenerator`.
5. **LXM** (Steele and Vigna, OOPSLA 2021; JDK 17, JEP 356) is the same authors' successor for the split shape. Section 2 covers it.

### The curator's memory question: does the JDK's code differ from the paper's?

**Yes.** The algorithm is the same, a Weyl sequence and a mix, with split by drawing a new seed and a new gamma. But the JDK swapped the paper's two mixers, replaced the 32-bit mixer, and has the opposite test in the gamma fix-up. Each point below compares the paper's Figure 16 (pdftotext of the open PDF, its lines 724-753) with the JDK 8 source (lines 161-213 and 395-397):

- **`mix64`, the output mix.** The paper uses the MurmurHash3 64-bit finalizer: shifts 33/33/33, multipliers `0xff51afd7ed558ccdL` and `0xc4ceb9fe1a85ec53L`. The JDK uses David Stafford's Mix13: shifts 30/27/31, multipliers `0xbf58476d1ce4e5b9L` and `0x94d049bb133111ebL` (JDK comment: "Computes Stafford variant 13 of 64bit mix function").
- **`mixGamma`, the mix that makes a split's γ.** The paper uses `mix64variant13(z) | 1L`, Stafford's Mix13. The JDK uses the MurmurHash3 finalizer `| 1L` (JDK comment: "MurmurHash3 mix constants"). **So the two mixers are exactly swapped.**
- **The γ fix-up.** Both count the bit transitions with `n = Long.bitCount(z ^ (z >>> 1))`. The paper's Figure 16 then reads `if (n >= 24) z ^= 0xaaaaaaaaaaaaaaaaL`. The JDK reads `(n < 24) ? z ^ 0xaaaaaaaaaaaaaaaaL : z`. The paper's own prose requires that the count "exceed 24; if it does not, then the candidate z is replaced by the XOR of z and 0xaaaaaaaaaaaaaaaaL". So the JDK follows the prose, and the figure has the test inverted. That the figure is a slip is my reading.
- **`mix32`.** The paper takes the high 32 bits of the MurmurHash3 rounds. The JDK uses Stafford's Mix04 (shifts 33/28, multipliers `0x62a9d9ed799705f5L` and `0xcb24d0a5c88c35b3L`), with the comment "Returns the 32 high bits of Stafford variant 4 mix64 function as int".
- **The same in both:** `GOLDEN_GAMMA = 0x9e3779b97f4a7c15L`, the constructor (`defaultGen.getAndAdd(2 * GOLDEN_GAMMA)` and then the mixes), and the shape of `split()`. In the JDK, `nextLong()` is `mix64(nextSeed())`, so `new SplittableRandom(nextLong(), mixGamma(nextSeed()))` is the paper's form.
- The constants come from David Stafford, "Better Bit Mixing - Improving on MurmurHash3's 64-bit Finalizer", 2011-09-28 (zimbry.blogspot.com, read): Mix13 is 30/27/31 with `0xbf58476d1ce4e5b9` and `0x94d049bb133111eb`; Mix04 is 33/28/32 with `0x62a9d9ed799705f5` and `0xcb24d0a5c88c35b3`.
- So his recollection is right in substance. "The landed code differs from the paper" is true of the mixers and the fix-up, not of the algorithm. The paper (section 2.1, change 8) already names Stafford's variants as also working well, so the JDK's choice is within the paper's own range.

## 2. What came after SplitMix

Each entry is marked **splittable-by-design** (a `split()` that yields a generator meant to be independent, with no coordination) or **multi-stream/jumpable** (independence through a stream parameter chosen up front, or a jump of the state; a fork must pick a stream or a jump index).

- **The SplitMix weaknesses.**
  - The LXM paper (section 1, footnote 1) says SplitMix's output depends almost entirely on its mix. A γ is weak in three ways: (a) it is almost all 0-bits or almost all 1-bits; (b) its low k bits resemble those of `γ >>> k`, for the mix's first shift k; (c) a small multiple of γ has one of these properties. "The designers of SplitMix anticipated case (a), but not case (b) or the further wrinkle about small multiples."
  - JEP 356 (openjdk.org/jeps/356, delivered in release 17, read): "In 2016, testing revealed two new weaknesses in the algorithm used by class SplittableRandom."
  - The period of one instance is 2^64.
- **LXM** (Guy L. Steele Jr. and Sebastiano Vigna, "LXM: Better Splittable Pseudorandom Number Generators (and Almost as Fast)", PACMPL 5 OOPSLA, Article 148, October 2021, DOI 10.1145/3485525; author's PDF vigna.di.unimi.it/ftp/papers/LXM.pdf; read).
  - Each output adds an LCG's high bits to the output of an xor-based generator (xoroshiro or xoshiro), then applies a strong mix: Doug Lea's `lea64`, `(z ^ (z >>> 32)) * 0xdaba0b6eb09322e3L` twice (Figure 1).
  - `split()` seeds a new instance from four `nextLong()` calls (Figure 3). It forces the additive parameter odd and vets nothing more. "LXM is significantly more robust than SplitMix against accidental correlation in a multithreaded setting" (abstract).
  - **Splittable-by-design.**
- **JDK 17's `java.util.random`** (JEP 356; package javadoc docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/random/package-summary.html; read).
  - Splittable members (`SplittableGenerator`), with the javadoc's state bits: L32X64MixRandom (96), L64X128MixRandom (192), L64X128StarStarRandom (192), L64X256MixRandom (320), L64X1024MixRandom (1088), L128X128MixRandom (256), L128X256MixRandom (384), L128X1024MixRandom (1152), and the legacy SplittableRandom (64).
  - The LXM state bits exclude the additive parameter. In bytes, with it: L64X128 is 32, L64X256 is 48, L128X128 is 48, L32X64 is 16.
  - Jumpable only: Xoroshiro128PlusPlus (128 bits) and Xoshiro256PlusPlus (256 bits).
  - The default is `RandomGenerator.getDefault()` = `of("L32X64MixRandom")` (OpenJDK `master`, `RandomGenerator.java:139-141`, read).
  - The javadoc's advice for "an application that creates many threads dynamically, perhaps through the use of spliterators": "a 'splittable' generator such as L64X128MixRandom or L64X256MixRandom". For millions of dynamically created generators, L128X128MixRandom or L128X256MixRandom.
- **xoshiro and xoroshiro** (Blackman and Vigna, "Scrambled Linear Pseudorandom Number Generators", ACM TOMS 2021, cited by JEP 356). The page prng.di.unimi.it (© 2026, read) gives xoshiro256++ 32 B and 0.58 ns per 64 bits, xoroshiro128++ 16 B and 0.66 ns, and no test failures for either. "All generators provide jump functions." **Jumpable, not splittable.** The page now also lists Vigna's scrambled multiply-with-carry generators (MWC128X 16 B 0.94 ns, MWC192X 24 B 0.52 ns, MWC256X) and calls xoshiro256++ and MWC192X "64-bit all-purpose generators". They are not splittable. Its selection advice starts with a stream cipher (AES-128-CTR at 0.69 ns, ChaCha8 at 1.89 ns), then "the fastest non-cryptographic PRNG of good statistical quality that satisfies your needs". Machine: AMD EPYC 9R45 (Zen 5), fixed 4.5 GHz, gcc 16.2.0 and clang 23.1.3.
- **PCG** (M. E. O'Neill, "PCG: A Family of Simple Fast Space-Efficient Statistically Good Algorithms for Random Number Generation", HMC-CS-2014-0905, 2014).
  - PCG64 is a 128-bit LCG with an output permutation, and its odd increment selects one of 2^127 streams.
  - NumPy's page "Upgrading PCG64 with PCG64DXSM" (numpy.org, v2.5 manual, read): PCG64's XSL-RR output "turns out to be too weak to cover up for the 58-bit collision". Two streams that share the lower 58 bits of state and an increment fail PractRand when interleaved, a collision that becomes likely near 2^29 streams. PCG64DXSM fixes this and "will eventually become the new default".
  - **Multi-stream and jumpable (`jumped`, `advance`), not splittable.**
  - NumPy's spawn tree is separate. `SeedSequence.spawn` hashes the spawn-tree position into the seed: "Each child has a SeedSequence with its position in the tree of spawned child objects mixed in with the user-provided seed". The probability of a collision is about n²·2^-128 for n streams (numpy.org "Parallel Random Number Generation", read). That is a pedigree-keyed seeding, hash-based.
- **wyrand** (Wang Yi, wyhash, github.com/wangyi-fudan/wyhash, `wyhash.h` "final version 4.3", read).
  - `*seed += 0x2d358dccaa6c78a5; return _wymix(*seed, *seed ^ 0x8bb84b93962eacc9);`, where `_wymix` folds a 64×64→128 multiply by xor of its halves. The state is 8 B.
  - README: it "passed BigCrush, practrand", and "When test on longer dataset (32TB, 23 days), wyrand will fail practrand (vigna)". Both "are not 64 bit collision resistant, but is about 62 bits".
  - A Weyl counter: **neither splittable nor jumpable by design.** A jump is trivial (`seed += k·c`), but there is no γ choice and no split.
- **Julia's task RNG (2023, revised 2024): the one pedigree design in a mainstream runtime since DotMix.**
  - Julia PR #49110 (Stefan Karpinski, merged 2023-03-31, in Julia 1.10; github.com/JuliaLang/julia/pull/49110, read) made each task's xoshiro256++ state (32 B, plus 8 B of an internal LCG) derive at spawn from a DotMix/SplitMix-style pedigree with binary coordinates. A spawn does not perturb the parent's stream.
  - A Discourse report ("Linear relationship between Xoshiro tasks", discourse.julialang.org/t/110454, early 2024) showed that the additive dot product lets four tasks satisfy c₀₀ + c₁₁ = c₁₀ + c₀₁.
  - The current `src/task.c` comment of `jl_rng_split` (read) replaces addition by a compression that is "bijective in both arguments", c′ = (2c+1)(2w+1)÷2 mod 2^64, then PCG-RXS-M-XS-64's output function, with four variants, one for each xoshiro register. It argues that collision resistance still follows (the linked discussion). It states the goal as determinism from "(1) the root task's seed, (2) how many random numbers are generated, and (3) the task tree structure".
  - It also notes: "SplitMix itself does not output the raw dot product ... instead: they apply the MurmurHash3 finalizer to the dot-product to get an output that masks linear relationships." The tree likewise never outputs the raw sum: it outputs RC6×4 of it.
  - **Pedigree-keyed seeding, then a flat generator inside each task.**
- **Counter-based generators** (Salmon et al., "Parallel random numbers: as easy as 1, 2, 3", SC 2011: Philox and Threefry; cited by the SplitMix and LXM papers). JAX's PRNG design note (docs.jax.dev/en/latest/jep/263-prng.html, read) builds `split key = (hash key 0, hash key 1)` over Threefry. It cites Claessen and Pałka, "Splittable pseudorandom number generators using cryptographic hashing", Haskell Symposium 2013 (DOI 10.1145/2503778.2503784), which is also the SplitMix paper's reference [7]. **Splittable-by-design**, through a keyed hash; the cost of a hash is several rounds per output (no figure taken here).
- **Anything newer than LXM?** I searched arXiv (export API, abstracts matching "pseudorandom number generator" with parallel, splittable or streams, sorted by date), the web, Vigna's page and the JDK. I found **no 2022-2026 generator that supersedes LXM as a splittable-by-design family.**
  - Newer items: Vigna's MWC generators (not splittable); Julia's nonlinear pedigree compression (2024, a design, not a published paper); arXiv 2312.17043 "Collatz-Weyl Generators" (2023, multiple streams); arXiv 2507.03007 (2025, BigCrush failures of PCG and Philox as integrated in ML frameworks); arXiv 2609.26461 (2026-09, cross-library reproducibility of MT and Philox).
  - OCaml 5 (2022) adopted LXM L64X128 for its runtime `Random`, with `Random.split` and domain-spawn splitting (`runtime/prng.c:21-23`, "The L64X128 member of the LXM family. Taken from figure 1", read; ocaml.org manual 5.2 `Random`, read).

## 3. The curator's Swift repository

- github.com/palimondo's forks (the repository list, fetched 2026-12-14) include **`SwiftWyhash`, forked from `lemire/SwiftWyhash`** ("Fast random number generator in pure Swift"). They also include `lemire/testingRNG` and `lemire/SwiftBitset`.
- `git clone` of both (run):
  - The fork's `master` is Lemire's initial four commits, 2019-05-28 (`7132ca1` to `5559404`, "Adding license and authors."). Its `Sources/SwiftWyhash/SwiftWyhash.swift` holds `WyhashGenerator`: `seed &+= 0x60bee2bee120fc15`, then two full-width multiplies folded by xor, by `0xa3b195354a39b70d` and `0x1b03738712fad5c9`.
  - That is **Lemire's 2019 "wyhash64" PRNG.** It is Wang Yi's early wyhash-based generator, in the form of Lemire's post "The fastest conventional random number generator that can pass Big Crush?" (lemire.me, 2019-03-19, read). The post gives the C code with these constants, "Wyhash ... passes rigorous statistical tests", and 0.51 ms for 524,288 numbers summed, about 0.97 ns per number, on "a Skylake processor and GNU GCC 8".
  - The fork's other branch, `performance-tests` (`57ca893`, 2019-06-10), and upstream's history hold his commits of 2019-05-28 to 2019-06-10, merged as upstream PRs #1 to #9:
    - conformance to Swift's `RandomNumberGenerator` protocol (SE-0202, "Implemented (Swift 4.2)", swift-evolution `proposals/0202-random-unification.md`, read);
    - "Update to match wyrand implementation from wyhash" (`6d7e992`, 2019-05-30), after which upstream's `WyRand` is `state &+= 0xa0761d6478bd642f; mul = state.multipliedFullWidth(by: state ^ 0xe7037ed1a0b428db); return mul.high ^ mul.low`, the 2019 wyrand constants;
    - performance tests.
- **So the repository holds two algorithms.** His fork's `master` has Lemire's wyhash64, a Weyl counter and two multiply-folds. The upstream code he moved it to has wyrand, a Weyl counter and one multiply-fold. Both have 8 B of state, both are non-splittable Weyl-counter generators, and both are, in cost terms, the cheapest of this survey (section 4).
- The year was 2019, a year after SE-0202 shipped in Swift 4.2 (2018). Lemire's README links his post, and his fork of `lemire/testingRNG` is the test harness of that post.

## 4. Costs and quality, generator by generator

Source figures carry their machine. My own run is a rough Java loop: each kernel in its own JVM, the best of 7 rounds of 2^27 draws summed, after 3 warm-up rounds. Machine: OpenJDK 25.0.5.1, an "Intel(R) Xeon(R) Processor @ 2.30GHz", cpu family 6, model 173, cpu MHz 2300.000, `nproc` 4, booted 2026-12-14 07:04:07. The load was 0.58 at start and rose to 7.6 during the runs from other work on the shared machine. Treat my figures as ±30 %, comparable only with each other. The program is `PrngBench.java` in the scratchpad and is not committed.

- **The tree's pedigree generator.**
  - **State.** Per task: an `int` and three `long` fields (28 B; walk allocates a `Pedigree` object of the same fields for each child place, `interpreter/evaluator/tasks/BaseTask.java:44-58,125-128`). Shared: an 8 KB table.
  - **Cost per draw.** O(1): one add, then four rounds of a multiply, a shift-add and a rotate, LSS's "16 instructions". Then `fromLong`, which takes the top 52 bits into a double. **The draw does not grow with depth.** The brief expected a walk of the pedigree, but that is published DotMix's cost, which the tree's code removed. What I measured is the mix and the add alone, run: 1.79 ns per draw. A real `drandom` adds `Thread.currentThread()`, an `instanceof`, the task load and a heap write (`DeterministicRandom.java:51-62`), not measured.
  - **Cost per fork.** One add, plus a table load at task creation, plus an allocation under walk.
  - **Depth matters only through a wrap,** read and shown by no run: coefficients repeat at depth 1024 (`which & (oddLongRandomBits.length - 1)`). LSS's collision bound assumes independent coefficients for each coordinate, so pedigrees deeper than 1,023 lose that bound.
  - **Bijection.** The mix is a bijection: x ↦ 2x² + x is a permutation polynomial modulo 2^64 by Rivest's criterion (odd linear coefficient, even quadratic coefficient; R. L. Rivest, "Permutation polynomials modulo 2^w", Finite Fields and Their Applications 7, 2001). That is my reading, not run.
  - **Quality.** No BigCrush or PractRand result for this exact generator exists in the record or, as far as I found, anywhere. LSS tested DotMix (prime modulus, same mix) with DieHarder only.
- **SplitMix64 / `SplittableRandom`.**
  - **State.** 16 B (127 effective bits). Splittable.
  - **Cost.** About 9 operations per output (LXM paper, section 12). 0.967 to 1.201 ns inline on an i7-8700B, gcc 11 and clang 10 (LXM Table 8). 0.62 ns gcc and 0.60 ns clang on Zen 5 (prng.di.unimi.it). The paper gives 247 to 274 million `nextLong` per second on an AMD 6278 and an Intel X7560 with a JDK 8 early-access build (Table 3). Run: 0.68 ns.
  - **Quality.** The paper reports BigCrush with no failures over its γ and split tests (Tables 1 and 2). Vigna's page lists a failure of his "coll-birth" collision test at 256 GB. JEP 356 and the LXM paper report the γ weaknesses above.
- **LXM, L64X128MixRandom** (the javadoc's default advice).
  - **State.** 32 B. Splittable.
  - **Cost.** 17 operations, "somewhat slower than ... SplitMix, but never by more than a factor of 2" (LXM paper, section 12). 1.614 ns gcc and 1.679 ns clang inline on the i7-8700B (Table 8). Run: 1.61 ns.
  - **Other members.** L64X256MixRandom: 48 B, 1.680 and 1.560 ns (Table 8), run 1.64 ns. L128X128MixRandom: 48 B, about 1.9 to 2.6 ns (Table 8, L128 rows), run 2.45 ns. L32X64MixRandom, the JDK default: 16 B, run 3.35 ns per 64 bits, because it makes two 32-bit outputs.
  - **Quality.** Over 52,000 PractRand runs and over 50,000 BigCrush runs (section 7). Single instances with a strong mix "appear to have no major weaknesses", and interleaved instances from 2 to 2^24 pass.
- **xoshiro256++.**
  - **State.** 32 B. Jumpable.
  - **Cost.** 0.58 ns on Zen 5 (prng.di.unimi.it). Run: 0.93 ns, `Xoshiro256PlusPlus` through the JDK's interface.
  - **Quality.** No failures (prng.di.unimi.it).
  - The brief named xoshiro256**: it is 4-dimensionally equidistributed where ++ is 3. The page gives no timing for it, and the JDK ships only ++.
- **PCG64.**
  - **State.** 32 B (16 B of state and 16 B of increment). Multi-stream and jumpable.
  - **Cost.** 1.36 ns gcc and 1.37 ns clang for "PCG (NumPy)" on Zen 5 (prng.di.unimi.it). Run: 2.10 ns, for my own port of PCG64DXSM, timed only, its output not checked against the reference.
  - **Quality.** prng.di.unimi.it lists no failures. NumPy reports the interleaved-stream PractRand failure of XSL-RR (above). The DXSM variant fixes it.
- **wyrand.**
  - **State.** 8 B. Not splittable.
  - **Cost.** Run: 0.68 ns, with the final 4.3 constants and `Math.unsignedMultiplyHigh`.
  - **Quality.** Passes BigCrush and PractRand, and fails PractRand at 32 TB (README).
  - On hardware without a fast 64×64→128 multiply it loses. Lemire: "relatively less performant on ARM processors due to the high cost of generating the full 128-bit product".
- **His repository's algorithm, Lemire's wyhash64 (2019).**
  - **State.** 8 B. Not splittable.
  - **Cost.** About 0.97 ns per number on Skylake with GCC 8 (Lemire's post). Run: 1.05 ns.
  - **Quality.** Passes BigCrush (post). The upstream wyrand that his PR installed is the single-multiply version above.
- **For scale, run, the same JVM loop:** Xoroshiro128PlusPlus 1.06 ns. On this machine the tree's mix costs about 2.6 times SplitMix64's.

## 5. The kinship with hashing

- A PRNG over a counter is a hash of the counter. SplitMix is `mix64(seed + k·γ)`, wyrand is `_wymix(seed + k·c, …)`, and the tree is `RC6⁴(σ + Σγⱼ pⱼ)`. What makes the output random-looking is the **finalizer**, a bijective avalanche mix.
- The same functions finish hash functions:
  - MurmurHash3's `fmix64` (Appleby's SMHasher; constants `0xff51afd7ed558ccd` and `0xc4ceb9fe1a85ec53`) is the finalizer of MurmurHash3. It is also SplitMix's γ mix in the JDK and its output mix in the paper.
  - Stafford's Mix01 to Mix14 (2011) were searched for better avalanche, measured as the maximum and mean bias over low-entropy and random key sets. Mix13 became the JDK's `mix64`, and Vigna's `splitmix64.c` seeder.
  - Doug Lea's `lea64` is LXM's mix.
  - wyhash's `_wymum`/`_wymix` (the 128-bit product folded by xor) is both wyhash's compression step and wyrand's whole output function.
  - RC6's `x(2x+1)` with a rotate is a block cipher's round function, used by LSS as a mix.
- Why one good mixer serves both: a hash table needs nearby keys (1, 2, 3, or pointers 16 bytes apart) sent to unrelated buckets, and a counter PRNG needs nearby counters sent to unrelated outputs. Both ask for strict avalanche on low-entropy inputs. A bijection keeps both lossless: no collisions are added beyond those of the input. The difference is that a hash function must also *compress* arbitrary-length input, which is wyhash's and Murmur's block loop, while a PRNG never does.
- **For a future Fortress hash story** (context only):
  - The library holds no hash table. `Map` and `Set` are weight-balanced trees over ordered keys (`Library/Map.fss:19` and `Library/Set.fss:21`, `weight:ZZ32 = 4`, with `balancedAdd` and `balancedDelete`). `IntMap` is "Based on bitwise binary tries" (`Library/IntMap.fss:16-17`). A grep of `Library/` and `ProjectFortress/LibraryBuiltin/` for "hash" finds only `Library/incomplete/basic/Fortress.Core.fsi`, `Fortress.Standard.fsi` and a comment in `SkipList.fss:124`.
  - The specification does declare `Any.hashCode(): NN64` and `hash(maxval)` (`Specification/basic-lib/objects.tex:44-75,107`), with the remark that distinct hash codes "may improve the performance of hash tables", and the library implements neither.
  - Should a hash table come, the finalizer that the PRNG side settles on, Mix13/fmix64, `lea64` or `_wymix`, is the natural mix of `hash` over the integer and pointer keys too. One shared, tested mixer serves both.

## 6. Pedigree or split-at-fork, in 2026

Both shapes are free of the schedule: which worker runs a task changes no value. Both depend on the **fork structure**: the program, the path, and the grain knob (F-505). The trade:

- **Pedigree-keyed** (the tree, SplitMix's section 2.1 Scala version, Julia's task RNG, NumPy's spawn keys, JAX's hash split).
  - A draw is a function of the task's place and its draw count. A spawn does not disturb the parent's stream (the tree keeps separate draw and child sums, `BaseTask.java:100-111`).
  - The per-draw cost is constant once the compression runs incrementally. The tree already does that; only published DotMix walks the parents.
  - The compression is linear in the coordinates, so the place of child k of a parent is `gamma + k·w`. It can be computed directly from k, in O(1), without stepping through k−1 forks. That is what makes item 660's option (b) cheap to build in this shape: each element of a parallel range takes its index as its child place, whatever chunks the grain makes. That is a reading of the code, not a design.
  - Modern slot-ins:
    - keep the running sum and replace RC6×4 with a stronger, cheaper finalizer. Stafford Mix13 or fmix64 is exactly the paper's section 2.1 change 8. Run cost: SplitMix64-class, about 0.7 ns here, against about 1.8 ns;
    - Julia's nonlinear bijective compression plus the PCG output function, which also removes the four-task linear relation;
    - for the strongest separation, a counter-based keyed hash (Philox, Threefry) of (seed, pedigree). It costs more per draw.
  - A hybrid (Julia) seeds a flat generator, xoshiro256++ at 32 B, per task from the pedigree, and draws from it inside the task.
- **Split-at-fork** (SplitMix 2014's end point, JDK `SplittableRandom`, LXM, OCaml 5).
  - A generator object travels down the fork tree, and each fork calls `split()`. A draw costs constant time with no task lookup.
  - The values depend on where the splits happen, and the paper promises only "similar desirable statistical properties" across different split structures (section 2.2, the extract).
  - In Fortress, where the program writes no split, the runtime's forks are the splits. So this shape has the same grain and path dependence as the pedigree shape, plus a generator object of 16 to 48 B that each task must carry.
  - Modern slot-in: L64X128MixRandom, 32 B, about 1.6 ns, or L128X128MixRandom for millions of splits.
- **The single grain-free form, in either shape,** keys the draw by the *logical* index that the program names: the element index of a parallel range or of a `tabulate`. It does not use the runtime's chunk. For his use case of 2026-12-14, initializing parameter arrays with `tabulate`, that means value = mix(seed of the call's place ⊕ index). In the pedigree shape this is item 660's option (b). In the split shape it needs a jump or a counter-based generator, not `split()`. Which of these, if any, the tree adopts stays with the curator (item 660, fork R1 and the grain question).

## Standing report items

- **Defects.** None was measured. One was read in the code, and no run shows it: the tree's pedigree coefficients wrap at depth 1024 (`useful/MagicNumbers.java:394-395`, `which & (oddLongRandomBits.length - 1)`, used by both `runtimeSystem/BaseTask.java` and walk's `interpreter/evaluator/tasks/BaseTask.java:46`). A pedigree deeper than 1,023 forks reuses coordinates' coefficients, outside LSS's collision bound.
- **Sentences of the specification made false.** None (nothing was changed).
- **Decisions.**
  - I measured costs with a Java loop on this machine instead of only citing source figures, because no source measures the tree's RC6×4 mix. The figures are marked as rough.
  - I took the brief's expectation that "a draw costs per-depth" as published DotMix's cost, and report the tree's code as O(1) per draw.
  - No decision of the curator covers either.
- **Points to report.** Each of the brief's six questions: sections 1 to 6. The curator's memory question: section 1, "The curator's memory question". His repository: section 3.
- **For FACTS** (handed over; the brief does not let me write FACTS):
  1. **The tree's `drandom`/`drandomZZ32` draw costs O(1) in pedigree depth: one add to the task's running dot product, then LSS's four-round RC6 mix; depth enters only at task creation (one table load) and through the coefficient wrap at depth 1024.** Paths: both (compiled `runtimeSystem/BaseTask.java:100-111`, walk `interpreter/evaluator/tasks/BaseTask.java:40-64,116-128`, mix `nativeHelpers/DeterministicRandom.java:20-62`, wrap `useful/MagicNumbers.java:394-395`). Limits: the mix and add alone measured 1.79 ns per draw (run, rough, JDK 25 on the Xeon 2.30 GHz family 6 model 173, booted 2026-12-14 07:04:07, the load rising to 7.6 from other work), while the full draw's thread and task lookup was not measured; the wrap is read and shown by no run. The choice that a later worker would get wrong: assuming that a deep task tree makes draws slow, and so rejecting the pedigree shape on cost. Evidence: read in the code, plus the run above. Detail: this note, sections 1 and 4.
  2. **JDK 8's `SplittableRandom` differs from the SplitMix paper's published code (OOPSLA 2014, Figure 16) in its mixers, not its algorithm.** The output mix `mix64` is Stafford's Mix13 in the JDK and the MurmurHash3 finalizer in the paper. The split's `mixGamma` is the MurmurHash3 finalizer `| 1` in the JDK and Mix13 `| 1` in the paper. `mix32` is Stafford's Mix04 in the JDK. The γ fix-up applies the `0xaaaa…` xor when fewer than 24 bit transitions are found in the JDK (`n < 24`), as the paper's prose says, while the paper's figure reads `n >= 24`. The JDK code is unchanged through current OpenJDK. Limits: none known. The choice that a later worker would get wrong: porting "SplitMix" from the paper's figure and expecting `SplittableRandom`'s values. Evidence: read (paper PDF lines 724-753 of its text extract; `jdk8u` `SplittableRandom.java:161-213,395-397`; `jdk` master `:186-212`). Detail: section 1.
  3. **The lineage of the tree's generator:** LSS DotMix (PPoPP 2012: a prime modulus, a parent walk, O(depth) per draw, RC6×4) → the tree's code (2012: a running sum modulo 2^64, odd coefficients from the SplitMix paper's Figure 5 table, RC6×4 kept) → SplitMix (OOPSLA 2014, whose section 2.1 names the Fortress runtime as its earliest prototype) → JDK 8 `SplittableRandom` → LXM (OOPSLA 2021) / JDK 17 `java.util.random` (JEP 356). No published splittable family superseding LXM was found as of 2026-12-14. Evidence: read. Detail: sections 1 and 2. That the tree's code is the paper's Fortress prototype stays an inference (extract, opus48 review section 2.1).
- **Commands.**
  - `git ls-remote https://github.com/palimondo/SwiftWyhash` and `git clone` of a public repository work through the proxy, where `gh api` on another user's repositories is refused in this session ("sessions are bound to their configured repositories").
  - arXiv's export API (`http://export.arxiv.org/api/query?search_query=...&sortBy=submittedDate`) answers through the proxy.
- **Rules for the skills.** None.
- **Questions for the curator.** None put. Item 660 stays parked, and section 6 lists the shapes for whenever it is taken up, with no recommendation.
