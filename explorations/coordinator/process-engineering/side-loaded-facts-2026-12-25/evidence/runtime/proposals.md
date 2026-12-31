<!-- The writer's proposals for the clarity workflow's chunk "runtime", 2026-12-25: for each of the ten entries, its meaning, where each claim of its old text stands by the numbers of plan.md, the source of each sentence, what was added, and the questions; each entry's whole new line is in clean.txt. -->

# Proposals for the chunk "runtime"

All ten entries are rewritten in place. No merge, split, removal, new row, changed row or repoint, so there is no `proposals.rewrite`, `proposals.add`, `repoint.md` or `splits/`. Each new entry stands whole in `clean.txt`, at the line given, and in `proposals.apply` with its note; it is not copied here a third time. Nothing was run: each settlement is a read of the code, a test, a row or a report.

Second round, from `check.md` and `cold-read.md`: every point marked fidelity, rule or wording is fixed, and each entry's part below says how. I checked each proposed wording at its source, and departed from it in three places: F-584, F-622 and F-628.

"Report" below is the report that the entry names. Where I give no source for a sentence, it is the old claim in other words.

## F-523 (clean.txt line 1)

- **Meaning:** two changes. The raise of today is said of an array that a factory makes (report, section 2: `PrimImmutableRR64Array` reads `0.0`, with no raise). That the texts ask for no check was a fact about the whole specification; it is now the review's reading of the arrays chapter alone (report, section 3), since review-queue item 675, way (b), reads the principle as asking for a raise at every such read.
- **Claims:** C1 split: the programmer's duty is the opening, the principle and its dates are in the body. C2 kept. C3 kept; that `init`'s comment "repeats" the footnote is corrected, since the comment promises an error and does not speak of a present implementation. C4 as the year 2008. C5 kept, without "or zero", which is also the additive identity's name. C6 as the bare verdict with R-1478. C7: the import kept, the reading as above. C8: the kinds of evidence kept.
- **Removed:** from C8, the PDFs' lines and that the authors are not recorded. The task looked for: dating or attributing the sentence, for P-26. The years decide that, and P-26 asks for the team's later word, not for an author.
- **Sources:** `arrays-distributed.tex`, `memory-model.tex` and `FortressLibrary.fsi` at the quoted words; the dates and the import, report, section 7; the stop on both paths, section 2 and R-1478.
- **Round 2:** cut "only the principle and the comment say that such a read raises", which repeated the sentences before it. "The report below" replaces "the review". R-1478 has its few words: the error that cannot be caught.

## F-524 (clean.txt line 2)

- **Meaning:** unchanged, but more exact on the drafts. `Fortress.Core.fsi` declares both methods on `Any`; `Fortress.Standard.fsi` declares only a `hashCode`, on `BooleanInterval` (read in both files). The first round said that both drafts declare both.
- **Claims:** C1 is the opening, but for the hash table, which is in the body. C2: the signatures kept. C3 kept, without the trees' constants. C4: the two drafts kept. C5 kept. C6 kept.
- **Removed:** from C2, the properties and the remark on performance. The task looked for: building the two methods. Its worker reads trait `Any` in the specification, which the entry names, and finds both there. From C3, `weight` and `balancedAdd`: nobody chooses a key type or a collection by them. From C4, the comment in `SkipList`: PLAN's item on hash tables holds it.
- **Added:** "no program that calls the two was run", since the entry shows a defect by reading alone. "Over integer keys" for `IntMap`: its file's comment, "Map from an integer key".
- **Defect with no row:** the specification asks for the two methods. See "For a worker to run".

## F-584 (clean.txt line 3)

- **Meaning:** one correction, of an old fault. "Mostly a matter of forwarders" said more than the report, whose G4 has "Forwarders are half of the code". The entry now says that a second form is owed to the forwarding methods too.
- **Round 2:** `forwardingMethod` "which `CodeGen` calls too" (four calls in `CodeGen.java`), so that what it writes is known to be in the count. The check's wording began with "They", which would have meant the library's other components; I wrote "The forwarding methods".
- **Claims:** C1 is the opening. C2 to C5 kept, the count beside its commit. C6 without the batch. C7 kept.
- **Removed:** that the gate of climb batch 42c gave the same figures. The commit is the condition, and nobody decides by the second jar.
- **Words that climb batch 46 makes false** (by the assessor's read of `origin/wip/46-m-hand`, not landed): `tupleElementsMethods` and `genericNarrowingFinder` are gone there. After its landing, strike the two names. `CodeGen.writePlanned` then calls `forwardingMethod` and `tupleElementsBridge`. The share is of a jar from before it.

## F-585 (clean.txt line 4)

- **Meaning:** narrower in two places. Not each method counted as one with a generic arm is a dispatch method, since `CodeGen.openedSizeCall` makes the call that is counted (read in the code; F-456). That HotSpot does not inline them is inferred (report, G5: "is my inference"; F-302 observed the limit on two other methods).
- **Claims:** C1 is the opening, with "often" for the share, which stands in the body. C2 as the share and the limit. C4: "fewer than a tenth" for 8 of 135, as the contrast that C6 rests on. C5 to C9 kept. C10 without the batch. C11 kept.
- **Removed:** C3, and the median and the largest size in C4. The task looked for: adding a test to a dispatch method, or making generic arms smaller. The share over the limit and the contrast decide both.
- **Added:** that how many of the counted methods only open a size is not known.
- **Round 2:** both groups as shares; F-456 glossed by what it does; "a run-time test", since "test" read as a test program.

## F-593 (clean.txt line 5)

- **Meaning:** the opening is narrower: a trait's or an object's descriptor, since a tuple's and an arrow's compare their parts. The rest is unchanged.
- **Claims:** C1: the first half is the opening; the 0 is in the body. C2 kept, as the general rule read in `CodeGen.RttiClassAndInterface`. C3 kept; "the mark" is now said in words. C4 kept without "alone". C5 kept; the paper gives the file the variance, and that the third number is its place is read from the code. C6 and C7 kept, without lines.
- **Added:** the exception for operator parameters (the same method leaves out `KindOp`), and which instance a getter answers for. Without these two, whoever builds the test expects a getter that is not there, or trusts an answer that can be wrong. The pointer to F-592 says what the missing test does to a program.
- **Round 2:**
  - *The getter and the lowest instance.* The first round took the design's sentence for the tree's behaviour, which was wrong. `CodeGen.RttiClassAndInterface` goes through the direct supertraits in a hash map's order, and the first that has the generic above it, or is it, gives the getter. It compares no instances. That the checker refuses two unlike instances is R-850's.
  - *The probe's library:* the prelude (`run.sh` unsets `FORTRESS_LIBRARY`; `RttiProbe.java` asks `CompilerBuiltin$Number`).
  - *Wording:* `javaRep` as what the test compares; the probe's own test said to be the probe's; `Dog` below `Animal`; P-62, so that the reader knows the gap as planned future work.
- **For the coordinator:** `representation-design/05-variance.md`, 5.3, "So the descriptor's one getter for each stem answers the lowest instance", does not hold for today's code, by reading.
- **A word that climb batch 46 makes false:** "alone", in the old C4 only. The new text does not have it.

## F-597 (clean.txt line 6)

- **Meaning:** three changes. The share is said of `e95e207f4e` and as not counted again since the library's `=` changed, so it is not today's. "Generic code with promotion" is now "generic code over `Integral`": the report names the promotion apart, and it is the "narrower integer beside it" of the same list. The two rules that the checker lacks are said of the identities and the array factories: by the report ("The library opened"), the four refusals at the counts and exponents come from a missing getter, and not from these rules.
- **Claims:** C1: that it runs is the opening; what it lacks is in the body. C2 kept. C3 as the share. C4 as bare verdicts with their rows. C5 kept. C6 as a pointer to F-622. C7 short: review-queue item 710 cites the entry for it. C8 in one sentence. C9 to C11 kept.
- **Removed:** the count 45, and the eleven and seven lines. The tasks looked for: planning `ZZ128`, and repairing R-436 or R-1625. Neither turns on a count.
- **Round 2:** "a trial copy of the one library, whose zero, one and array factory took a program's type" for "a library" with "identities" (`openings.patch`: an `else` for the zero and the one, and a `Number` clause in `array1`). "So a repair of that hole would refuse the type" is added from review-queue item 710, "a repair of that check would refuse it": whoever repairs R-487 decides by it.
- **Not changed, for the coordinator:** `coordinator/evidence/anyintegral-closed-context-2026-12-22.md` cites the entry for "45 of 76". It is evidence of its day and keeps its words.

## F-622 (clean.txt line 7)

- **Meaning:** five corrections, each narrower than the old text.
  - `SEQV` is what the general `=` answers by for any other two values, and not what each `=` does (P-165; the rung's section 1, item 4).
  - The one library only: against the prelude, `x = n` for an `RR64` and a `ZZ64` is refused (the review's section 12, `EqRefused`).
  - "Unless it declares an `=`" now names which `=` helps. The one for two values of the type serves a number whose type converts into it (`tests/NumberEqualityOwnTypeWalk`, `Wide` and `LastDigit`). One declared for the number's type serves without that (`perf-probes/user-zz128/OwnEquals.fss`; the review's section 3).
  - "Compares them in `QQ`" leaves out two floats (`equalNumbers`).
  - The warning on cost is about the general `=`, and not about each `=` across two types.
- **Claims:** C1 is the opening, but for "however they are held", which is the body's first sentence. C2 to C5 and C7 kept. C6 and C8 as above. C9 as two ratios, from the rung's section 5, item 3: 105 and 700 milliseconds against 5. C11 to C13 kept.
- **Removed:** C10, the 23 places. The task looked for: changing the general `=`. Its worker compiles the library and runs the gate, whatever the count. No live file cites it (`git grep` of the skills, the coordinator's files and the ledger).
- **Added:** "It builds P-165", and that the curator accepts walk's exception (P-209, R-1016). P-209 names this entry, so its reader sees whose the exception is.
- **Round 2:** the times are said of numbers typed `Any` (the rung's table, section 5, item 3), both for two integers and for an integer and a float; the check's wording had `Any` only at the first. The form of the general `=` stands at its first mention (`Library/FortressLibrary.fss`). `n` and `x` are introduced, Euclid's algorithm is explained, and "The library's `=`" builds P-165.

## F-625 (clean.txt line 8)

- **Meaning:** unchanged.
- **Claims:** C1 is the opening. C2 and C3 kept. C4 as a few words beside R-375, which holds it. C5 and C6 kept.
- **Departure from the plan,** which lets every claim stay as it is: R-375 holds the compiled half and the dead switch, so they are pointers. The switch keeps its name, since a search for it should find the entry.
- **Added:** the pointer to F-654, for whoever meets the generated name.

## F-627 (clean.txt line 9)

- **Meaning:** unchanged.
- **Claims:** C1: the prototype is the opening, the list is in the body. C2 to C4 kept; the empty `fhide` and the missing `install` stand beside their rows. C5: what `linker/` took over, and what it did not, takes the place of "came two weeks later" (report, 3.6). C6 with an operation at each row. C7 and C8 kept.
- **Added:** the pointer to F-628 at the clash (report, 3.6: "the exact gap that Allen's names were to close"), given as the report's reading.
- **Round 2:** the gaps of the scripts have a sentence of their own, apart from the commands that `bin/fortress` lacks. A compound component has a few words, "one component that holds the others" (`Specification/basic/components/basic.tex`, "Link": it calls the parts constituents).

## F-628 (clean.txt line 10)

- **Meaning:** two corrections. A name that the compound component exports stays (`replaceAtDecl` and `replaceAtUse`), so not each name of a part gets a new one. And the rule fails at a declaration in both forms: a name without its api's name comes back unchanged, and `Greeter.greet` becomes `Gary?Ralph?greet`, where a use gives `Gary?Greeter?greet` (`renamer.txt`). The first round named only the first form.
- **Round 2:** the check's wording said that the rule does not give the new name "where a name is declared". I bounded it to a name that the rule renames where it is used, since a name that `Gary` exports is left alone at both places (`replaceAtDecl`, `replaceAtUse`). `Gary` is "a component that holds other components", so the entry reads without F-627.
- **Claims:** C1: that it renames nothing is the opening, the unchanged tree is in the body. C2 and C3 as corrected. C4 to C7 kept.
- **Added:** the kind of evidence of each part. The probe's `Gary` exports nothing, so the rule for an exported name is read in the code.

## For a worker to run

- **F-524:** a program that calls `x.hashCode` and `x.hash(16)`, under walk and compiled against the one library. The specification asks for both (`Specification/basic-lib/objects.tex`, trait `Any`), the library's `Any` declares nothing (`ProjectFortress/LibraryBuiltin/AnyType.fss`), and no row holds it. If the run shows it, a row is owed.
- **F-597:** `explorations/perf-probes/user-zz128/run.sh compiled walk` on today's build: how many of the 76 things work now, and whether `n = y` beside a narrower integer is `true`.
- **F-622:** `=` between a library number and a program's number type that has an `=` for two of its own values and no coercion from the number's type, as `Cx` in `tests/NumberEqualityOwnTypeWalk`. By the code it answers by `SEQV`.
- **F-585:** how many of the methods counted by `loadClosureClass` only open a size: the appendix's program with one more test, on one jar.

## Questions for the curator

None from the wording. What a read of a never-written element answers is review-queue item 675 already.
