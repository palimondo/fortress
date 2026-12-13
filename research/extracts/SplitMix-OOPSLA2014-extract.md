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

## The crux for item 660: output depends on the task-tree shape

- DotMix's pedigree is read off the actual tree of spawns. The paper notes that running a subcomputation twice would give different pedigrees unless a special technique forces otherwise: LSS "describe a technique for using 'scoped' pedigrees so as to allow a subcomputation that uses pseudorandom values to be executed more than once in such a way that the multiple runs generate exactly the same random values, even though corresponding actions in the subcomputations would of course have distinct [pedigrees]" (section 2).
- So the reproducibility guarantee is over scheduling (which worker runs a task), with the output a function of the tree of spawns. A change that changes the tree's shape changes the draws. The grain knob (how finely a parallel range splits into tasks) changes that shape, so under the plain scheme a program's draws depend on it. "Scoped pedigrees" is the paper's own device for making draws reproducible across different structural executions, that is, the direction for freeing the draws of the grain.
