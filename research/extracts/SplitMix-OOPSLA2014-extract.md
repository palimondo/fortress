<!-- Extract of "Fast Splittable Pseudorandom Number Generators" (Steele, Lea, Flood, OOPSLA 2014), the Fortress team's splittable PRNG and the successor to the DotMix algorithm that the revival's deterministic parallel random (drandom, drandomZZ32) implements. Quotes only, each cited by section; the paper is copyrighted (ACM), so the full PDF is not committed. Open-access copy: https://gee.cs.oswego.edu/dl/papers/oopsla14.pdf -->

# SplitMix (Steele, Lea, Flood, OOPSLA 2014): extract

## Citation

- Guy L. Steele Jr. (Oracle Labs), Doug Lea (SUNY Oswego), Christine H. Flood (Red Hat), "Fast Splittable Pseudorandom Number Generators", OOPSLA 2014.
- DOI 10.1145/2660193.2660195. Open-access PDF (Doug Lea's site): https://gee.cs.oswego.edu/dl/papers/oopsla14.pdf
- Guy Steele and Christine Flood are of the original Fortress team. SplitMix shipped as `java.util.SplittableRandom` in Java JDK8.

## Why it is in the record

The revival's deterministic parallel random numbers, `drandom` and `drandomZZ32` (P-187), are implemented in `ProjectFortress/src/com/sun/fortress/nativeHelpers/DeterministicRandom.java` with the task pedigree in `BaseTask.java`. That code is DotMix (Leiserson, Schardl, Sukha, PPoPP 2012), written mid-2012 by Claire Alvis and David Chase. SplitMix is the Fortress team's successor to DotMix; this extract documents both, because the SplitMix paper describes the DotMix algorithm that the tree implements, and its reproducibility guarantee is the one that bears on review-queue item 660 (whether a program's draws may depend on the grain knob).

## The derivation from DotMix (Abstract, section 1)

- "We derive SPLITMIX from the DOTMIX algorithm of Leiserson, Schardl, and Sukha by making a series of program transformations and engineering improvements. The end result is an object-oriented version of the purely functional API used in the Haskell library for over a decade, but SPLITMIX is faster and produces pseudorandom sequences of higher quality; it is also far superior in quality and speed to java.util.Random, and has been included in Java JDK8 as the class java.util.SplittableRandom."
- A splittable PRNG "also has a second operation, split, that replaces the original PRNG object with two (seemingly) independent PRNG objects ... Splittable PRNG objects make it easy to organize the use of pseudorandom numbers in multithreaded programs structured using fork-join parallelism. No locking or synchronization is required (other than the usual memory fence immediately after object creation)."

## The guarantee: reproducibility, i.e. independence from scheduling (section 1)

- The characteristics a PRNG trades off include "reproducibility (the ability to run a program twice from a specified starting state and get exactly the same results, even if parallel computation is involved), and unpredictability ... We care about reproducibility but not unpredictability."
- The target setting is one "where the shape of the task tree is unpredictable" (section 2). The value produced is a function of the task's place in the fork tree, not of which worker runs it.

## DotMix, as the paper describes it (section 2), which the tree implements

- Fork-join model: "There are three kinds of actions: generate a pseudorandom value, spawn (that is, fork) a child task, and sync with (that is, join) a previously spawned child task." Each task has "an integer counter and a pointer to its parent task".
- The compression is a dot product of the pedigree with random constants; the mixing is RC6-based: "LSS use a mixing function based on the RC6 block cipher, namely mu(z) = f(f(f(f(z)))) where f(z) = phi((2z^2 + z) mod m) and phi(x) is the function that swaps the two halves of a w-bit word x (for even w); if w = 64, then a standard 'rotate left 32' instruction does the job."
- This is line for line the tree's DeterministicRandom.java: NUMBER_OF_MIXES = 4, swapHighLow (the phi half-swap) and 2*z*z + z (f). SplitMix instead replaces this with a MurmurHash3 finalizer: "the MurmurHash3 finalizer needs only 8 arithmetic/logical operations and seems to be adequate as a mixing function in the DOTMIX algorithm" (section 6). So the mixing is the clean discriminator: the tree uses DotMix's RC6 mu, not SplitMix's MurmurHash3 finalizer.

## What is guaranteed, and the bearing on item 660 (section 2.2)

The paper is explicit that splitting is meant to change the numbers, and states two precise guarantees:

- The split disclaimer: "We do not guarantee that the set of pseudorandom values produced by a pair of PRNG objects, one split from the other, will be exactly the same set of values that would have been produced by a single unsplit PRNG object; we promise only that the two sets will have similar desirable statistical properties (thanks to the LSS proof about the probability of dot-product collisions, backed up by empirical testing)."
- The reproducibility guarantee: "if two PRNG objects are created with the same initial state, and then the same series of method calls is performed on those two PRNG objects, and an identical series of method calls is performed on every pair of corresponding PRNG objects recursively produced by calls to the split method, then exactly the same pseudorandom values will be produced."

So the guarantee is: the same structure of split and generate calls gives identical values; a different structure gives only equal statistical quality, not equal values. Applied to Fortress's deterministic parallel random:

- A program's draws are a deterministic function of the program and its split structure, which includes the grain knob (how finely a parallel range splits into tasks) and the path (walk and the compiled path fork differently). The guarantee held is reproducibility given the same structure (same program, same path, same grain), plus equal statistical quality across structures. This is independence from scheduling (which worker runs a task does not change the call structure), not independence from granularity.
- So a program's draws depending on the grain (the team's test printed 521.77 at knob 1 and 463.25 at knob 16) and differing between the two paths (R-1469: walk 4093851, compiled 4114035) are the paradigm behaving as specified, not defects. The scheme deliberately ties draws to the split structure and promises only equal statistical quality across different splittings. To get identical values across runs, fix the grain and the path; the PRNG is not the thing to change.
- The "scoped pedigrees" technique of LSS, which this extract earlier is not to be read as a grain-independence device: it lets one subcomputation be re-run and reproduce its own values, a same-structure guarantee, not a way to make the grain irrelevant.
