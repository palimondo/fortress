# Cold read of six fact entries

Read: `CLAUDE.md`, the skill's core, and in its `references/` the passages of `interpreter.md`, `compiler.md`, `gate.md`, `library.md`, `records.md` and `tests-writing.md` that hold the entries' terms. Not read: the record, its history, git, the reports that the entries cite, `revival-changes.md`, `sources.md`.

Under "Could not resolve", **unclear wording** marks a phrase that the entry could say better. **Concept** marks a term that I lacked and did not find in the skill. **Read, but on a guess** marks a phrase that I settled by inference, with the inference.

## F-489

**Established:** At commit `8f138278c7`, in microGPT compiled against the one library and run at one thread, `Matrix.mul` with everything that it calls took 63 % (C4) and 65 % (C5) of the step's samples. The recursion that splits the product down to single elements took 30 and 33 % in its own code. The rest is split by the method in which each sample landed: the array store, `get` and `put`, fork/join tasks, making boxes, looking up generic instances, closures and ranges, type tests, transaction checks, and the program's own code (1.0 and 1.6 %). A step allocated about 52 MB (C4) and 39 MB (C5), more than half of it number boxes. Garbage collection cost about 1 %.

**Conditions:** That commit, one thread, compact object headers off, one line of each program's vocabulary changed to get past a construct that did not compile then. The shares are not those of the tree now, because the product stops splitting earlier, an unforked arm makes no task object, and each call site keeps a table of instances. The nearest later split is on the scratch floor F1: product 55 to 66 % (C4) and 50 to 55 % (C5), the store and box construction larger, lookup and task code under 2 % each. A sample counts for the innermost method, so the type tests' share is a lower bound and boxing costs more than the shares show.

**Consequence:** Do not quote these percentages for the tree, and do not compare a later run's bytes with these. The matrix product, its store and its boxes are where the time is, and the program's own code is not. Three costs seen here, the recursion to single elements, the task objects and the instance lookup, have been dealt with. For figures nearer the tree use F1's, with F-497's caveats, and F-508 at four threads.

**Evidence:** Measured, one recording for each program and thread count. A second probe's recordings agree within one point on the boxes. Run pairs with and without the lookup and the transaction checks give their cost by difference. That most boxes escaped, and that boxing costs more than the construction, is inferred.

**Could not resolve:**
- "the lookup of generic instances at a size opened at run time": **concept**. "Opened" is not in the skill. I read: a size static parameter whose value is known only at run time, so that the instance has to be looked up by it.
- "an arm that does not fork": **unclear wording**. The skill uses "arm" only for a `typecase` branch. **Read, but on a guess:** one of the parallel halves of a split. F-497 has the same word twice, in this sense and in "dispatch arm".
- "blocks of the grain knob": **unclear wording**. **Read, but on a guess:** blocks whose size is a tunable setting. The entry gives no size and no name of the setting; F-497 gives the size, 16 in each dimension.
- "The split by the innermost frame cuts across the product": **unclear wording**. The list that follows adds up to about 67 % and 66 %, and nothing says what the rest is. **Read, but on a guess:** the recursion's own 30 and 33 %, given two sentences earlier, belongs to the same split, which then adds up to about 97 and 98 %.
- "in pairs of runs with and without it, the lookup took ...": **unclear wording**, small. "It" stands before the thing that it names.
- "C2" (F-501 has which boxes C2 removes): **Read, but on a guess:** HotSpot's optimizing compiler. The skill never names it, and beside C4 and C5, which are programs, it looks like a third program. The same in F-497 and F-498.
- "scratch floor F1" and "the share of the type tests is a floor": **unclear wording**, small. "Floor" is a patched tree in one place and a lower bound in the other.

## F-491

**Established:** C4, C5 and the APL program compile and link against the one library with no change to their text, and each passes the 7 checks of its quick check at one thread. At `b8fccfd90d`, once, the full checks of C4 and of the APL program (40 of 40 each) and `MicroGptAgainstC4` (14 of 14) passed compiled as well. Each printed line of the quick checks was the same as under walk. C4 and C5 each ran 300 training steps at four threads, five times, with the reference losses at steps 1 and 2.

**Conditions:** The quick checks at one thread are repeated at every landing. The rest was run once, at that commit. No compiled run of the APL program at four threads is on record.

**Consequence:** The gate reports these three runs and does not fail on them, and no suite has them. So whoever lands reads the `# microgpt-compiled` lines, because a green gate does not show that the programs pass. A later difference between walk's output and the compiled output is something that a change brought in, and not an old difference.

**Evidence:** Observed in those runs.

**Could not resolve:**
- "its `# microgpt-compiled` lines": **unclear wording**, small. The file is not named. **Read, but on a guess:** the gate's summary, as `gate.md` puts the walk check's lines there.
- "the losses and the gradient's difference included": **unclear wording**. Which difference, and from what? **Read, but on a guess:** a line of the check that prints how far the computed gradient is from its reference.
- "so a later difference between the two paths is a change": **unclear wording**, small. **Read, but on a guess:** a regression since that commit.
- "with the reference losses at steps 1 and 2": two readings, that only these two steps have reference values, or that only these two agreed. I take the first.

## F-497

**Established:** Storing `RR64` arrays in a `double[]`, while each access stays volatile and still asks for the current transaction and each read still returns a box, does not reliably make microGPT's compiled step faster. Two placements were tried: in `PrimitiveArray`'s field `mem`, and in a `double[]` field that the class loader adds to the instance's class. At one thread neither beat the boxed store beyond the spread, and the `mem` one was slower for C4 in one session. At four threads the loader's field won once, for C5. Both make more boxes (about 25 MB a step against 10 MB), since every read makes one. The entry also defines the scratch floor F1: `main` at `21e272587a` with seven patches. The tree has had all seven since `b8fccfd90d`, but with a larger leaf of the matrix product.

**Conditions:** Compiled path, `RR64` only, scratch patches on F1, compact object headers off. Both patches drop three semantics of the boxed store. A share measured on F1 is not the tree's, since F1's product splits more often.

**Consequence:** Changing the storage alone is not worth landing for speed. The gains come from plain access (F-498) and more from unboxed arithmetic (F-500). The prototype's way of finding the class, by the name `PrimitiveArray`, must not be built, nor a mark that names the class: P-190 rules it out. The way to build is P-192's, layout by the element type's representation, and nobody has measured it. A real store has to keep the three semantics.

**Evidence:** Measured in paired rounds, in three sessions. The quick checks' output was byte for byte the floor's, and `StoreCheck.fss` passes.

**Could not resolve:**
- "both drop three semantics of the boxed store: an access inside a transaction is refused, a second initialisation of an element writes, and an element never written reads 0.0": **unclear wording**, two opposite readings. As written, the list after the colon is the boxed store's semantics, which the patches drop. It must be what the patches do instead: `compiler.md` says that the boxed store takes part in transactions, and 0.0 is what an unwritten `double[]` element holds. What the boxed store does on a second initialisation and on an unwritten element is not said.
- "way A4 of array decision A": **unclear wording**. A label from a document that the entry does not name there. The Detail line's "option 1g" is a second label, and I cannot tell how the two relate.
- "`PrimitiveArray`": **unclear wording**, small. Not in the skill, and not introduced. **Read, but on a guess:** the one library's array object, which holds the elements in `mem`.
- "in that session its medians were below the boxed store's ...; the paired difference between those two was not computed": **unclear wording**, small. "Its" and "those two" need a second reading. I take them as the loader's field with plain access, against the boxed store.
- "arms run in line": as under F-489.
- "session" and "spread of the rounds": **Read, but on a guess:** a measuring session on one machine, and the variation from round to round. The skill uses "session" for a working session.
- The entry holds two subjects, the result on the store and the definition of F1. F-489 and F-498 send the reader here for the second, which stands in the middle with no sign in the title.

## F-498

**Established:** On the scratch floor F1, with the `double[]` field that the class loader adds, plain array reads and writes with no transaction check took 14 % off C4's step and 11 % off C5's at one thread, against volatile access with a transaction check at each access. At four threads the gain was 8 % for C4 and nothing clear for C5.

**Conditions:** Scratch patch on F1, not the tree, whose product has a larger leaf. Reads still return boxes in both forms. The two costs were not timed apart, so the figure is for both together. The step opens no transaction, and neither form takes part in one.

**Consequence:** Volatile access with a check at each element is worth removing. The design asks once in each method whether a transaction runs, and accesses the array plainly outside one. This rests on the coordinator's word and not on a decision of the curator, and whether the access is plain or opaque is still open to him. A worker does not quote 14 and 11 % for the tree.

**Evidence:** Measured in paired rounds, five of five at one thread and four of five at four threads for C4, with the quick checks' values unchanged. That most of the gain is the volatile access is inferred from F-489's 2.7 %.

**Could not resolve:**
- The title, "plain access to a `double[]` array store is faster than the boxed store's volatile access with its transaction check": **unclear wording**, two readings. It reads as `double[]` against the boxed store. The body compares two forms of access on the same `double[]` field, and F-497 says that the pair which the title seems to name was not computed.
- "outside a transaction the access is plain ... That is the coordinator's determination, told to the curator, who did not object. Whether that access is plain or opaque is the coordinator's default, plain, which the curator has not decided": **unclear wording**. The first sentence settles plain access and the second leaves it open. **Read, but on a guess:** "not volatile, and one question for each method" is settled, and "plain or opaque" is not.
- "What the design makes of it": **unclear wording**, small. Which design is not said. The path cited, `representation-design/`, suggests the one for P-192.
- "once for each method": **Read, but on a guess:** once at the entry of each compiled method that touches an array.
- "opaque": **concept**, a JVM one and not a language one. I know it as `VarHandle`'s opaque mode; the skill does not have it.

## F-502

**Established:** The team left four traces of an intent to unbox. `Unbox.java` is a table of what can be unboxed, with widths and JVM representations, which nothing calls. A comment in `CodeGen` expects the loading of an object factory's parameters to depend on the type one day. A bytecode optimizer has a pass for removing pairs of boxing and unboxing calls, switched off. Appendix `future.tex` summarises their note 82, in which `value` means unboxed. None of them says how unboxing works with generic instances or arrays in the class loader, and no source that was read has the class loader unbox.

**Conditions:** Holds for the sources listed: the code, that appendix and six folders of `Papers/`. Note 82 itself is not in the tree. The optimizer was tried once, on one class of version 50. Whether it can read today's classes, version 69, is not known.

**Consequence:** Do not build an unboxing pass on the optimizer as it is, and do not look for a team design of unboxing in the class loader, or take the empty branch in `getClass` for one. The table, the comment and the note show the team's intent and are what a design starts from.

**Evidence:** Read in the code and the git history. The optimizer's failures were observed in one run. That the empty branch has nothing to do with unboxing is inferred.

**Could not resolve:**
- "nor of generics but for that one word": **unclear wording**, small. It points back to "not generic" two sentences earlier. Resolved on a second reading.
- "an object's unboxed fields", in the list of what the table unboxes: **unclear wording**, small. **Read, but on a guess:** an object is unboxed as its fields, each unboxed.
- "Where its type is a trait type that has an unboxed instance, the note's answer is ...": **Read, but on a guess:** "its" is the field or the array element of the sentence before.

## F-519

**Established:** How a built-in type is represented on the JVM is written in twelve places of the compiled path, none complete and none derived from another. Eleven are in use; the twelfth, `Unbox.java`, is not called. Nothing checks them against each other. Two of them already disagree about types of the prelude, and two rows name a class `FVector` that does not exist, with no effect seen. Walk has one more copy, `StaticNativeApp.javaFor`.

**Conditions:** Read at `6f6a87fc66`. The disagreements concern the prelude's `NN32`, `NN64`, `ZZ32Vector`, `StringVector` and `Vector`.

**Consequence:** Whoever changes a type's representation changes each of the eleven live places that has the type. Whoever adds a built-in number type also adds a case in `equalityRule.sEquiv` and, if `FortressBuiltin` declares the type, a name in the one library's `LibraryNames.numberObjectClass`. Nobody adds another copy (P-193). The design for P-192 will replace them all with one table, which is not built yet.

**Evidence:** Read in the code. An earlier review lists eleven of the places and a later one the twelfth.

**Could not resolve:**
- "the numeral fold", in (5): **unclear wording**, small. The skill's fold is the phase that folds expressions of numerals. The class name `NumeralCoercionFold` suggests the folding of a numeral's coercion. The meaning of the entry does not hang on it.
- "P-193, no change forecloses the high-performance path": **Read, but on a guess** that it is the same decision as the skill's, which gives P-193 as "no program can see how a value is stored". Someone who knows only the skill's wording does not see why P-193 refuses a new copy.
- "The numeral emitters read a type by its bare name, where `payloadObjects` also checks the api that declares it": clear as a difference. The entry does not say what follows from it. **Read, but on a guess:** a program's own type with a built-in type's name could be taken for the built-in one.
- "No run shows an effect of either": **unclear wording**, small. **Read, but on a guess:** "either" is the missing and extra rows on the one hand, and the missing class on the other.

## Common to the six

- The "Detail" paths, such as `perf-probes/...` and `reviews/...`, leave out `explorations/`, while `explorations/coordinator/tools/mg-compiled.sh` and `Specification/...` are given from the root. Nothing in the parts that I read says that the first kind starts at `explorations/`. I assume it.
- Paths such as `compiler/optimization/Unbox.java` start at `ProjectFortress/src/com/sun/fortress/`, which the skill's core says.
