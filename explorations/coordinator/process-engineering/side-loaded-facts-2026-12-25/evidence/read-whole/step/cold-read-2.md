<!-- Cold read of clean.txt: six facts (F-489, F-491, F-497, F-498, F-502, F-519), read with CLAUDE.md and the fortress-repo skill only, without references/revival-changes.md and references/sources.md. -->

# Cold read 2

Read: `CLAUDE.md`, the skill's `SKILL.md`, and look-ups in its references (`compiler.md`, `interpreter.md`, `library.md`, `gate.md`, `records.md`, `tests-writing.md`, `tests-running.md`, `toolchain.md`). Not read: the record, git, any report, the earlier cold read in this folder.

"Blocks" below marks what stops a reader or can send one the wrong way. "Slows" marks what a reader gets over with thought.

## F-489, the shares of microGPT's compiled step

**Established:** In a sampled run of microGPT's training step at commit `8f138278c7` (compiled, one library, one thread), `Matrix.mul` and everything it calls held 63 % (C4) and 65 % (C5) of the time. A second way to cut the same samples, by the innermost method, gives: the recursion's own code about 30 %, the array store and its `get`/`put` about 20 %, fork/join code 12 %, making boxes 10 to 15 %, lookup of generic instances 16 % in C4 and 2 % in C5, and a few small costs. A second method, patching one cost out and timing the pair of runs, gives 21 % and nothing for the lookup, and 2.7 % for the transaction checks. The step allocated 52 MB (C4) and 39 MB (C5), more than half of it number boxes. The pauses of the garbage collector are about 1 %.

**Conditions:** That commit, one thread, compact object headers off, one line of each program's vocabulary changed. The shares are not those of the present tree: the product now stops splitting at blocks of up to 16 elements a side, an unforked split makes no task object, and each call site keeps its instances. The nearest profile to the present tree is that of the scratch build F1, which has the three changes but a smaller block: product 50 to 66 %, store 23 to 30 %, boxes 16 to 29 %, lookup and task code under 2 % each. A sample names the innermost method that has a frame, so type tests and boxing are undercounted. The four-thread figure (28 and 30 % in fork/join code) is rough.

**Consequence:** Don't quote these shares as the tree's, and don't pick the instance lookup or the task code as the next cost to remove: they are mostly gone. On F1, the innermost-frame split leaves the store and the boxes as the largest costs named. A share for the present tree needs a new profile. The bytes don't compare with those of a run with compact headers.

**Evidence:** Measured, one recording for each program and thread count. The box shares are confirmed within one point by a second probe. That most boxes escape is inferred. Detail in four probe reports.

**Could not resolve:**
- "the lookup of generic instances at a size opened at run time": slows. "Opened" is not in the skill. I take it as an instance whose `nat` argument is known only when the program runs. Wording, or a concept that the skill lacks.
- "which boxes C2 removes": slows. C2 is HotSpot's optimizing compiler, but the skill never names it, and here it stands beside C4 and C5, which are programs. It can be read as a third program. Unclear wording: "HotSpot's compiler C2" would settle it.
- "The split by the innermost frame cuts across the product": slows. I read it as: these shares are of the whole step, not of the 63 %, and one of them can lie partly inside the product and partly outside. The entry does not say so.
- The lookup has two figures for C4, 16 % by samples and 21 % by difference. The entry does not say which to prefer. The limits (a sample undercounts what has no frame) suggest the second.
- "a compiled wall": the skill has "code-generator wall", which must be it. Understood.

## F-491, the three programs on the compiled path

**Established:** C4, C5 and the APL program compile and link against the one library with their text unchanged, and each passes its quick check, 7 of 7, at one thread.

**Conditions:** The gate runs the three at each landing, but only prints the result, and no suite fails with them. On commit `b8fccfd90d` alone, more was run: the full checks of C4 and of the APL program (40 of 40 each), and C5 beside C4 on the same inputs (14 of 14). On that commit the compiled quick checks also printed the same values as walk. There C4 and C5 ran 300 steps at four threads, five times each, but the losses were compared only at steps 1 and 2. The APL program has no compiled run at four threads.

**Consequence:** A green gate does not show that the three programs pass: read the `# microgpt-compiled` lines of `summary.txt`. If the two paths now print different values in the quick checks, look for the cause among the changes since `b8fccfd90d`. Don't claim that long training at four threads, or the APL program at four threads, is checked.

**Evidence:** Observed in the runs named. Detail in the batch 41 review and in the base-measures report.

**Could not resolve:**
- The thread count of the full checks and of `MicroGptAgainstC4` is not given. Slows only somebody who needs it.
- "the probes' floor and the Java step", "the commit stage's new step": only in a cited heading. Not needed.

## F-497, a `double[]` store with volatile access

**Established:** Storing `RR64` elements in a `double[]` does not by itself make microGPT's compiled step faster, if each access stays volatile, asks for the current transaction, and returns a box. Two ways were built: in the field `mem` of `PrimitiveArray`, and as a field that the class loader puts into the instance's class. At one thread neither gained beyond the spread, and the `mem` one was slower for C4 in one session. At four threads the loader's one was faster for C5 in one session of the three. Both make more `RR64` boxes than the boxed store, 25 MB a step against 10, since each read makes one. The entry also explains the loader's mechanism, and defines the scratch floor F1: `main` at `21e272587a` with seven patches, among them a matrix product whose block holds at most 16 multiply-adds.

**Conditions:** Scratch patches, `RR64` only, timed on F1 with compact headers off, so its shares and gains are not the tree's. Both ways differ from the boxed store in behaviour: they refuse an access inside a transaction, let a second initialisation overwrite, and read 0.0 from an element never written.

**Consequence:** Don't expect speed from the change of store alone. The gain has to come from plain access (F-498) and from unboxed arithmetic on the elements (F-500). Don't take over the prototype: it finds the class by the name `PrimitiveArray`, which P-190 rules out, and a mark on the class from the code generator would be the same thing. The design to build is P-192's, by the element type's representation, and nobody has measured a build of it. I suppose that a real build has to keep the three behaviours of the boxed store; the entry lists the differences as limits and does not say so. No gain of plain access over the boxed store is shown yet, only lower medians.

**Evidence:** Measured in paired rounds in three sessions. The quick checks print the same lines as on the floor, and `StoreCheck.fss` passes. Detail in the probe reports, the plan and the review of the array decisions.

**Could not resolve:**
- "way A4 of array decision A, how such an array gets its unboxed store: P-85": slows. A label of a decision paper. The gloss gives enough, but not whether P-85 chose this way. The later sentences (P-190 rules out the name, the design is P-192's) let me infer that A4 with a class name is not what will be built.
- The bold sentence says "does not ... make the step faster". The body has one case where the loader's field was faster in every round (C5, four threads, one session of three). I read the bold sentence as "not reliably". Slows.
- "six of eight timings": which eight is not said. Not needed.
- "the prototype's keying", in the evidence: how the prototype picks its class, I suppose. Not needed.
- "`RTTI` field": the class's run-time type information. The skill does not name it; known from other languages.

## F-498, plain access against volatile access

**Established:** With elements in a `double[]`, plain JVM loads and stores with no transaction check are faster than volatile access with a check each time: at one thread by 14 % of the step for C4 and 11 % for C5, in all five rounds; at four threads by 8 % for C4, and by nothing measurable for C5.

**Conditions:** Both forms are scratch patches on F1, in the field that the loader makes, and both still return a box on each read. The comparison is between these two, not with the tree's boxed store. The gain is for both removals together. That most of it is the volatile access is inferred, from the 2.7 % that all transaction checks took at another commit. The step opens no transaction, and neither form takes part in one. The share on the tree's own step is not measured.

**Consequence:** The volatile access is worth removing. The design, not built, does it so: outside a transaction the access is not volatile, and each `get` and `put` still asks whether there is a transaction, by one load of a counter of live transactions when there is none. So a worker can't simply drop the check, as the plain prototype did (the skill says that the transaction tracks array elements). That the access is not volatile is the coordinator's determination, which the curator heard and did not object to. That it is plain and not opaque is the coordinator's default, open for the curator.

**Evidence:** Measured in paired rounds, with the check's values unchanged. Detail in one probe report.

**Could not resolve:**
- "still asks the question, but where no transaction is live by one load of a count of the live transactions": slows. It reads at first as "live by one load". I needed three readings. Unclear wording.
- "what it keeps C2 from doing": C2 as in F-489. Here nothing in the entry says that it is HotSpot's compiler, and the programs C4 and C5 stand in the same entry. Slows; unclear wording.
- The standing of the design: "the coordinator's determination, told to the curator, who did not object". I can't tell whether a worker takes this as decided. No `P-` number is given. The skill knows only decisions of the curator and choices of the worker. Slows: a worker who builds the store has to ask.
- "the JVM's opaque mode": an access mode of `VarHandle`. A JVM concept that the skill lacks; known.

## F-502, the team's traces of an unboxing design

**Established:** What the team left on unboxing is four things: a table of which types to unbox and in what form (`Unbox.java`), which nothing calls; a comment in `CodeGen`, now gone from the tree with commit `d53c2829b9`; a bytecode optimizer that was to remove pairs of boxing and unboxing calls, with that part switched off by the team; and a summary of their note 82 in the specification's appendix on future work. There `value` means an unboxed type, whose fields and array elements need no header and no type information, and a value of a trait type is boxed.

**Conditions:** The search covered the code, the appendix, one paper read and five folders of papers searched by four words. The optimizer was run once, on one class of version 50: two of its steps threw exceptions, it marked nothing as boxed, and its output failed ASM's check. Whether it reads classes of version 69 is unknown. It inlines only calls into the prelude. Note 82 itself is not in the tree.

**Consequence:** The table is the team's design of what to unbox, so a new design starts from it and from the appendix. It says nothing on arrays or instantiation. No unboxing pass can build on the optimizer as it stands. No source of the team's, as far as searched, has the class loader unbox, so such a design is the revival's and not theirs. The empty branch in `InstantiatingClassloader.getClass` is no sign of one.

**Evidence:** Read in the code and in the git history. The optimizer's failures were observed in one run. That the empty branch has nothing to do with unboxing is inferred. Detail in two probe reports.

**Could not resolve:**
- "the matrix product's leaf expanded at `RR64`": "leaf" is explained in F-497, not here. I take it as the class that multiplies the block which is no longer split, instantiated at `RR64`. Slows.
- "one class of version 50": the class-file version, clear from "now of version 69" one sentence later.
- "has an unboxed instance", in the appendix's case of a trait type: I take it as a trait that some unboxed object type extends. Slows a little.

## F-519, the eleven places of the representations

**Established:** How a built-in type is held on the JVM is written in eleven separate, partial lists of the compiled path: the team's unused table, two in `NamingCzar`, `NativeTypes`, the numeral fold's table, the run time's maps, the code generator's numeral emitters, its number conversions and its in-line boxes, the class loader's size box, and the checker's `NumeralConversion`. None is derived from another and nothing compares them. (3) and (6), which should hold the same rows, already differ, and one row names a class `FVector` that does not exist.

**Conditions:** Read in the code of `d53c2829b9`. No run shows an effect of the differences.

**Consequence:** A change of a type's representation goes into each of the ten live places that has the type. A new built-in number type also needs a case in `equalityRule.sEquiv`, and, where `FortressBuiltin` declares it, its name in `LibraryNames.numberObjectClass`. Don't add a twelfth list.

**Evidence:** Read in the code, not run. The two detail sections are older than `NativeTypes`, which replaced two of the copies.

**Could not resolve:**
- "P-193, no change puts knowledge of representations anywhere but that table": blocks. The skill gives P-193 as "no program can see how a value is stored, and a design that would let one is put to the curator" (`compiler.md`). These are two different rules. I can't tell from what I may read whether P-193 holds both. Unclear wording, in one of the two places.
- "gives one table that all the places read": blocks a little. The entry does not say that this table is not built. The skill does (`SKILL.md`: "not yet in the code"). Read alone, "that table" can be taken for one that exists, and then the entry seems to contradict its own instruction to edit ten places. It also leaves open where a worker puts a new row until the table is there.
- "The numeral emitters read a type by its bare name, since ...; `payloadObjects` checks the api itself": slows. The point is missing. I suppose that it is about a user's own type of the same name as a built-in one, which then can't be mistaken for it. "Checks the api itself" can be read as "does the check of the api on its own" or as "checks the api, and not the name". Unclear wording.
- "each type's payload class", said of (2) and of (3): the difference is that (2) also holds the JVM type inside the payload and (3) serves descriptors. Understood.
- The cited heading also says "11 places", but counts them before `NativeTypes` replaced two. So it is another eleven than this one. Slows somebody who compares the lists.
