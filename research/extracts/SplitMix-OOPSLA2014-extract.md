<!-- Extract of "Fast Splittable Pseudorandom Number Generators" (Steele, Lea, Flood, OOPSLA 2014), the splittable PRNG that two of the Fortress team, with Doug Lea, derive from the DotMix algorithm; the revival's deterministic parallel random (drandom, drandomZZ32) is a pedigree DotMix carried through several of the paper's own changes to it (below). Quotes, each cited by section, and the coordinator's reading of them, marked as such. The paper is copyrighted (ACM), so the full PDF is not committed. Open-access copy: https://gee.cs.oswego.edu/dl/papers/oopsla14.pdf -->

# SplitMix (Steele, Lea, Flood, OOPSLA 2014): extract

## Citation

- Guy L. Steele Jr. (Oracle Labs), Doug Lea (SUNY Oswego), Christine H. Flood (Red Hat), "Fast Splittable Pseudorandom Number Generators", OOPSLA 2014.
- DOI 10.1145/2660193.2660195. Open-access PDF (Doug Lea's site): https://gee.cs.oswego.edu/dl/papers/oopsla14.pdf
- Guy Steele and Christine Flood are of the original Fortress team. SplitMix shipped as `java.util.SplittableRandom` in Java JDK8.

## Why it is in the record

The revival's deterministic parallel random numbers, `drandom` and `drandomZZ32` (P-187), are implemented in `ProjectFortress/src/com/sun/fortress/nativeHelpers/DeterministicRandom.java` with the task pedigree in `BaseTask.java`.

The coordinator's reading of that code against the paper: that code is a pedigree DotMix (Leiserson, Schardl, Sukha, PPoPP 2012) carried through several of the changes that the paper's section 2.1 makes to it. Each task keeps its running dot product and adds its depth's coefficient, with no counters and no walk up the parents (changes 3, 5, 6 and 7), and its arithmetic is modulo 2^64. It keeps LSS's four-round RC6 mix, which section 2.1 replaced (change 8). Its 1024 coefficients are the paper's Figure 5 table, each made odd (`useful/MagicNumbers.java`, `oddLongRandomBits`). Claire Alvis wrote it in June and July 2012, and David Chase added the table (git log).

The paper says: "(Our earliest prototype was actually done within the runtime system for Fortress [1], for which language the LSS design seemed ideal.)" (section 2.1). The paper names no code. That the tree's code comes from that prototype is the coordinator's inference, not the paper's word.

SplitMix is the end point of the paper's derivation from DotMix. This extract documents both, because the paper describes DotMix and the changes that the tree's code carries, and because review-queue item 660 (whether walk's draws equal the compiled path's, and whether a program's draws may depend on the grain knob) was read against the paper's promises.

## The derivation from DotMix (Abstract, section 1)

- "We derive SPLITMIX from the DOTMIX algorithm of Leiserson, Schardl, and Sukha by making a series of program transformations and engineering improvements. The end result is an object-oriented version of the purely functional API used in the Haskell library for over a decade, but SPLITMIX is faster and produces pseudorandom sequences of higher quality; it is also far superior in quality and speed to java.util.Random, and has been included in Java JDK8 as the class java.util.SplittableRandom."
- A splittable PRNG "also has a second operation, split, that replaces the original PRNG object with two (seemingly) independent PRNG objects ... Splittable PRNG objects make it easy to organize the use of pseudorandom numbers in multithreaded programs structured using fork-join parallelism. No locking or synchronization is required (other than the usual memory fence immediately after object creation)."

## Reproducibility, as the paper defines it (section 1)

- The characteristics a PRNG trades off include "reproducibility (the ability to run a program twice from a specified starting state and get exactly the same results, even if parallel computation is involved), and unpredictability ... We care about reproducibility but not unpredictability."
- The target setting is one "where the shape of the task tree is unpredictable" (section 1). The coordinator's reading: the value produced is a function of the task's place in the fork tree, not of which worker runs it.

## DotMix, as the paper describes it (section 2), and what the tree keeps of it

- Fork-join model: "There are three kinds of actions: generate a pseudorandom value, spawn (that is, fork) a child task, and sync with (that is, join) a previously spawned child task." Each task has "an integer counter and a pointer to its parent task".
- The compression is a dot product of the pedigree with random constants; the mixing is RC6-based: "LSS use a mixing function based on the RC6 block cipher, namely mu(z) = f(f(f(f(z)))) where f(z) = phi((2z^2 + z) mod m) and phi(x) is the function that swaps the two halves of a w-bit word x (for even w); if w = 64, then a standard 'rotate left 32' instruction does the job."
- The coordinator's reading: this is line for line the tree's mixing function, `DeterministicRandom.java`: `NUMBER_OF_MIXES = 4`, `swapHighLow` (the half swap phi) and `2*z*z + z` (f). The paper's own Scala version replaced it with the MurmurHash3 finalizer, which "seems to be adequate as a mixing function in the DOTMIX algorithm" (section 2.1, change 8), and SplitMix keeps a variant of that finalizer. So the mix separates the tree from section 2.1's version and from SplitMix; the compression does not.
- The coordinator's reading of the code against the paper: each task of the tree keeps two running sums, one for its children (`makeNewChild`) and one for its draws (`makeNewRandom`), and both step by the same coefficient (`runtimeSystem/BaseTask.java:100-111`). LSS count all of a task's actions with one counter, the rank (section 2.1, change 1), and the paper's change 4 gives a spawn the next dot product as a generate does. So in the tree, a task's draws do not depend on how many children it spawned before them.

## What is guaranteed (section 2.2)

The paper does not promise that a split leaves the values unchanged, and it states two promises of its Java class's `split` method:

- The split disclaimer: "We do not guarantee that the set of pseudorandom values produced by a pair of PRNG objects, one split from the other, will be exactly the same set of values that would have been produced by a single unsplit PRNG object; we promise only that the two sets will have similar desirable statistical properties (thanks to the LSS proof about the probability of dot-product collisions, backed up by empirical testing)."
- The reproducibility guarantee: "if two PRNG objects are created with the same initial state, and then the same series of method calls is performed on those two PRNG objects, and an identical series of method calls is performed on every pair of corresponding PRNG objects recursively produced by calls to the split method, then exactly the same pseudorandom values will be produced."

Where the paper applies them: in the paper the program itself makes every split. Figure 4 writes the split in the program, `parallel(tries(h), tries(n-h))`, with its threshold `n < 1000000`. Figures 12 and 13 call `split()` from the class and from its spliterator. The paper says nothing of a parallel loop's pedigrees, of a split setting read at run time outside the program, or of two implementations of one language; the words "grain" and "granularity" occur nowhere in it.

The coordinator's reading, which the paper does not state:

- So the promise of the Java class's `split` is: the same structure of split and generate calls gives identical values; a different structure gives only equal statistical quality, not equal values.
- In the tree, a program's draws are a deterministic function of the program and of its split structure, which includes the grain knob (how finely a parallel range splits into tasks) and the path (walk and the compiled path fork differently): the team's test printed 521.77 at knob 1 and 463.25 at knob 16 (F-505), and the team's tree of draws sums to 4093851 under walk and 4114035 compiled (R-1469). What the tree holds is reproducibility for the same structure (same program, same path, same grain): which worker runs a task does not change the draws. The exception: a draw inside an `atomic` block that a conflict runs again draws again, so its value, and on the compiled path each later draw of its task, depends on the schedule (R-1471; F-505).
- The paper permits draws that change when a program's own split structure changes, and promises nothing across structures. It does not say which tree a language with implicit parallelism should number, or that a run-time setting outside the program may move the draws. So it decides neither way of review-queue item 660: its option (b) of each question makes the program's own structure fix the tree, as LSS's spawn tree is the program's own. For the paths' difference, P-180 holds a difference between walk and the compiled path to be a defect (R-1469).
- The "scoped pedigrees" technique of LSS is no device for independence from the grain. It lets a subcomputation be "executed more than once in such a way that the multiple runs generate exactly the same random values" (section 2), which is a promise for one structure.
