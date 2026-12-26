<!-- The assessment of the chunk "step" (F-489, F-491, F-497, F-498, F-502, F-519) for the clarity workflow's re-sort mode: each settlement with its source, each failing check with its passage, and each claim where the plan and the rules differ. Opus assessor, 2026-12-25, at `6f6a87fc66`; the six entries read as at the plan's base, `686e65dc2a`. Nothing was run; every settlement is a bounded read. -->

# Assessment of the chunk "step"

All six entries go to rewrite. None is `keep`: the plan leaves none as it is, and each holds a line number, a machine line, a passed state, or an opening with a second claim or a limit. `C1` and so on are the claim numbers of `plan.md`.

| Entry | Scope | Present meaning | Evidence | Comprehension | Ownership | Consistency | Disposition |
|---|---|---|---|---|---|---|---|
| F-489 | fail: the bytes lack the headers' setting | fail: shares that later work removed read as today's | pass: every figure matches the report | fail: a second probe unnamed, code lines | fail: machine, load, scripts | fail: F-456, F-508 | reorganize (in place, detail to the report) |
| F-491 | fail: four threads | fail: how the walls were fixed | fail: "observed once each"; three of the four reports show a wall | fail: "rung K's tree", "rung C's tree" | fail: scripts and verdict lines | pass | reorganize (in place, detail to the report) |
| F-497 | fail: the opening leaves out the volatile access | fail: the state of decision A, the hacked programs | pass, but C9 says more than was measured | fail: "way A4", "decision A", "1g" | fail: machine, sessions, loads | fail: F-498 | reorganize (in place, detail to the report) |
| F-498 | fail: a share of the floor F1 only | pass | pass | fail: "the transaction asked" | fail: milliseconds, machine, loads | fail: whose the decision is | reword |
| F-502 | fail: the opening leaves out the specification's trace | pass | fail: C4 against C5 | fail: "stops with", four stages without their part | pass | pass | reword |
| F-519 | fail: "None ... reads another" | fail: "The first five", "Seven more" | pass, two details wrong | fail: payload class and box class | pass | pass today; false at climb batch 46 | reword |

No entry is marked investigate. Each doubt was settled by a read, or the claim can be narrowed to what its source holds. The open questions are at the end.

`remains.md`, section 8 of the map and the checks of 2026-11-24 name none of the six (each query answered NOT FOUND). No ledger row names one of them, and none of them names a row. So `proposals.rewrite` and `proposals.add` should stay empty.

## Findings that cross the entries

1. **Every measurement here ran with compact object headers off, and no entry says so.** F-489's runs are of 2026-12-11, F-497's and F-498's of 2026-12-11 and 12. `fd49387e8b`, which turned the headers on, is of 2026-12-15. F-534 says that an older timing does not compare with a later one, and that the flag alone took about a fifth off the stored CC64 benchmark's allocation; its effect on microGPT is not measured. P-193 takes from F-489 the 20 to 30 MB of number boxes a step. So F-489 needs the condition beside the bytes, with a pointer (F-534, compact object headers), and so does the definition of the floor F1 in F-497, once, for every entry that points there.
2. **F-497 holds the one definition of the scratch floor F1, and F-498 and seven entries outside the chunk point to it for that** (F-488, F-499, F-500, F-501, F-506, F-513, F-516). It must stay there. The definition is not enough today: it does not say how F1 differs from the tree.
   - F1 is main's code at `21e272587a` with the fixes of the four compiled walls, one instance table for each call site, the arms run in line, and a leaf of the matrix product at `i j k <= 16` (`perf-probes/unboxing-plan/PLAN.md`, section 2).
   - All of these are in the tree since `b8fccfd90d`, but the leaf in another form: a block of at most 16 in each dimension (F-506). On microGPT's sizes that makes nearly every product one to four leaves (`reviews/batch-41-review.md`, "microGPT compiled: the commit stage's new step ..."; inferred there).
   - So F1's step (F-488) is longer than the tree's (F-508), and a share measured on F1 is not the tree's.
   - The reader comes to it by a pointer, not by F-497's opening, so it needs no entry of its own. For `concepts.md`: the term belongs in the skill, as the chunk "step" of `tmp/side-loaded-facts/` said too.
3. **Whose the decision on the store's semantics is.** F-498 says "a choice the curator's to decide". That was the probe's question of 2026-12-11. Since then:
   - The transaction question asked once per method, and plain access outside a transaction, is the coordinator's determination 3b. It was told to the curator on 2026-12-13, who did not object (review-queue-history, item 661; `representation-design/03-store-and-semantics.md`, sections 1 and 4.1).
   - Plain or opaque access is the coordinator's default, on four conditions, which the curator has not decided (the same document, section 4.2; review-queue item 686).
   - That an unboxed store takes part in transactions is settled (the same document, section 1).
   - What a read of a never-written element answers is still the curator's (item 675).

   The writer says it in these words, without the queue's numbers, and names the design's sections. F-497's C10 names the three semantics and needs no mark.
4. **Terms for `concepts.md`:** C2, the JVM's optimizing compiler, which stands beside the programs C4 and C5 (no part of `fortress-repo` has the word); the scratch floor F1; the leaf of the product; payload class.

## F-489

**Settled**
- C2 to C4, C6 and C9 match `perf-probes/microgpt-compiled/REPORT.md`, sections 1 and 4. The product's 62.7 and 64.8 % count every cost below it; its recursion's own code is 29.8 and 32.9 %.
- C5: the second probe's recordings agree with the first within one point (box construction 9.4 and 14.6 %, number boxes 52.1 and 61.0 % of the bytes). A few words of evidence are enough: they answer the limit "one recording per program".
- C11: only F-488 names the walls and the one-line changes now. F-491 says "run as written", so the pointer "(F-488, F-491)" is F-488's alone.
- **The lookup is gone from the tree, and C3 and C10 do not say so.** Each call site keeps its instance table since `b8fccfd90d` (F-456). `plan.md` names F-506 and F-507 as later changes; F-456 is the third, and in C4 the largest: a fifth of the step.

**What the citing entries take, so it stays:** the product's share (P-186, F-356); the bytes of number boxes and the collector's pauses (P-193); box construction's share of the time and the bytes, and "most boxes escape" as an inference (F-11, F-12); the task objects' and the task code's share (F-350); the lookup's share (F-456); the store, the library's closures and range loops, and the transaction checks (F-358, F-460; PLAN `:168`, "about 3 %", by difference).

**Fails**
- Present meaning: "So the product's shape, and in C4 the lookup, cost more than the boxes, and the transaction checks are small." This is the split of a commit whose recursion, task objects at one thread and lookup have all been removed since. PLAN `:154` already takes it for what the representation program removes ("box construction, 10 % (C4) and 15 % (C5)").
- Scope: "number boxes are 53 and 61 %, about 20 to 30 MB a step" without the headers (finding 1).
- Consistency: C9, "the step is 18 to 25 % slower than at one", beside F-508, where four threads are 8 to 9 % slower by the medians. A pointer settles it, or the clause goes: F-508 owns today's step at four threads, and the share of the fork/join code at four threads (28 to 30 %, rough) is this entry's.
- Comprehension: "A second probe's recordings of the same programs"; "`8f138278c7:Library/FortressLibrary.fss:3141-3193`".
- Ownership: C11's loads, C12's scripts and patches.
- Opening: it holds the condition "which at the measured commit `8f138278c7` recursed down to single elements" beside the claim. A form that serves: at `8f138278c7`, the library's matrix product took about two thirds of the time of microGPT's compiled step. That it recursed to single elements goes to the body.

**For the writer to test, not in the old text.** The split after the three changes was measured on the floor F1, by two sessions' recordings at one thread (`perf-probes/unboxing-slice3/REPORT.md`, "The time's parts"; `perf-probes/unboxing-sliceH/jfr/c4-F1.breakdown` and `c5-F1.breakdown`):

| | C4 | C5 |
|---|---|---|
| the product with every cost below it | 66 and 55 % | 55 and 50 % |
| the array store | 30 and 28 % | 23 % in both |
| box construction | 19 and 16 % | 29 and 25 % |
| the lookup; the task code | under 2 % each | under 2 % each |

No entry holds this. The decision: which part of the step to attack, and what an unboxing can be expected to remove. Without it a reader takes 10 and 15 % for the boxes and looks for a lookup that is gone. One sentence serves, with its scope: the floor F1, one thread, headers off, not the tree.

**Fates.** C1 and C2 stay, C2 in the past tense, with F-506 and F-507. C3 stays, each part once, one pair of figures; add F-456 to the lookup. "a floor, since a test inlined ..." and C11's first limit say one thing: keep it once. C4 stays. C5 in a clause. C6 to C8 stay. C10 goes or becomes past: the shares say it. C12: the commit, one recording for each program and thread count, the shares by difference in pairs; the rest is the report's.

## F-491

**Settled**
- **"observed once each" is false for the quick checks.** The gate compiles and runs the three at each landing since `b8fccfd90d`: the summaries of climb batches 41, 42, 42b, 42c, 42d, 43, 44, 44b and 45 each say `passed=3 of 3`, link 0, one thread (`compile-ladder/climb-batch-*/gate/summary.txt`, the `# microgpt-compiled` lines). State it as what the gate does, with no list of batches.
- **The gate only reports them.** "it turns nothing red" (`coordinator/tools/mg-compiled.sh`, its header). Worth a sentence: a worker who trusts a green gate would not see that microGPT stopped compiling. No suite holds the programs.
- The full checks and `MicroGptAgainstC4`: once on the landed tree `b8fccfd90d`, 40, 40 and 14 (`compile-ladder/plan-42/probes/base-measures/REPORT.md`, section 2). I found no later compiled run of them, and nothing reruns `MicroGptAgainstC4`: `mg-run.sh`'s header says that no mode runs it. C4's earlier 40 of 40 on another tree adds nothing.
- **Four threads: the limit is out of date.** On the landed tree, C4 and C5 each ran 300 training steps at four threads, five times, with the reference losses at steps 1 and 2 (the same report, section 3; F-508's runs). C5's quick check itself ran at four threads only before the landing. For the APL program I found no compiled run at four threads.
- **Three of the four reports in C6 do not show the claim.** "3. The APL program compiled" ends with the APL program stopped at R-1435 ('rc=1'), and "7. microGPT compiled" and "5. Programs run old against new" each show the other programs at their walls. The support is the gate's summary, `base-measures/REPORT.md`, section 2, and `reviews/batch-41-review.md`. Cut the other three.

**Fails**
- Evidence: "observed once each", and the three reports.
- Scope: "C5's quick check at four threads ran before the landing on rung C's tree, not on the landed tree" as the only word on four threads.
- Present meaning: "the fixes that the three quick checks need are those of F-490 ..., F-474 ..., F-492 ... and F-493". This is how it came about.
- Comprehension: "rung K's tree", "rung C's tree"; C2 repeats "run as written".
- Opening: "7 of 7 each, at one thread" is a figure and a limit. It must lead a reader to "microGPT compiles and runs": microGPT's three programs, C4, C5 and the APL program, compile against the one library and run their quick checks as written.

**What the citing texts take, so it stays:** the three programs compile and run (P-8, P-33, P-198, PLAN, `interpreter.md` `:269`); C4's quick check runs all three kernels and `DOT` at one size (F-11, F-41); C5's step calls a generic functional method (F-503); the APL program links, link 0 (F-58, F-492).

**Fates.** C1 and C3 stay. C2 goes as a repetition, except the link. C4: the first part goes. The decision looked for: which change can break the model. The gate's check answers it, and each of the four entries has tests of its own. The pointer to F-508 stays. C5 becomes one line of evidence. C6 as above.

**For the writer to test:** the compiled check lines equalled walk's, losses and gradient differences to the last digit, at `b8fccfd90d` (`reviews/batch-41-review.md`, the same section). A reader who compares the two paths' output would then take any difference for a regression. F-487 holds walk's half.

## F-497

**Settled**
- **The opening and C9 hold only for a store that keeps the boxed store's volatile access and asks for the transaction at each access.** Both ways that were timed do so (`unboxing-slice3/REPORT.md`, section 2, "Lv"). With plain access the same loader's field (Lp) had lower medians than the boxed floor F1 in all four columns of the report's first table, its reads still returning boxes: 12.02 against 12.73 ms (C4) and 11.28 against 12.86 ms (C5) at one thread, 14.55 against 17.53 and 11.74 against 14.39 at four. The report gives no paired difference for Lp against F1, and the rounds' files are not in the repository. So C9, "a `double[]` store gains only with unboxed arithmetic on its elements", says more than was measured. The designed store has plain access outside a transaction (finding 3), so this is the case that matters.
- C5: 26.1 and 25.6 MB (the loader's field), 25.7 and 24.3 (the store in the field), 10.4 and 10.3 (boxed). F-501 cites F-497 for "more than double", so the comparison stays.
- C6 and C7 match the three reports: six of eight, and the store in the field slower for C4 in every round of slice 2's session.
- C8: the report's figures hold, 17 and 21 % by the medians, at a load of 16 to 23. No decision beyond C7's rests on it.
- C11 matches `reviews/array-design-decisions-2026-12-12.md`, section 1.6 and section 2, 1g. C12: still nothing built. No rung of the representation program that stores an array unboxed is in the tree; `FortressArrayStore` is as described.
- `plan.md` says that P-85 cites this entry. It does not at the base; P-84 does, for the keying.

**What the citing entries take, so it stays:** that the loader's way finds the class by the name `PrimitiveArray`, which P-190 rules out (P-84, F-18); neither way gains (F-333, P-193); the three dropped semantics (F-500); the loader's field itself (F-498, F-500); the boxes (F-501); the floor F1 (finding 2).

**Fails**
- Scope: the opening, as above.
- Consistency, with F-498: that entry takes 11 to 14 % off the step by plain access on this same field with the same boxes, while this one says that such a store "gains only with unboxed arithmetic".
- Opening: a limit ("at one thread while its reads return boxes"), two ways, and a label that only a pointer defines ("way A4 of array decision A"). A form that serves: on the compiled path, a `double[]` store for `RR64` arrays that keeps the boxed store's volatile access does not make microGPT's step faster. The boxes at the reads, the thread count and the two ways go to the body.
- Comprehension: "array decision A", "way A4", "1g", "decision B's prototypes". F-18 and P-84 use "way A4", so the words stay findable once in the body, after what the way is.
- Present meaning: C2, "Array decision A ... is decided". A pointer to the design is enough: the loader's layout by the element type's representation (P-192).
- Ownership: C6 and C7's sessions, C13's machine, priority and loads.

**Fates.** C2 and C12 become one sentence with C11's keying. C3 in a clause: where the rewrite sits (`InstantiatingClassloader.readAndExpandGenericThing`, after the renaming and before `defineClass`), since the design's hook sits there too (`representation-design/00-rungs.md`, row L1). C4 stays: it shows that a layout can change while the type tests see the same type. C5 stays. C6 and C7 in one sentence: at one thread neither way was faster than the boxed store beyond the rounds' spread in any session, and the two did not differ from each other beyond it; at four threads the loader's field was faster for C5 in one session. C8 goes to the report. C9 narrowed, with F-498 and F-500 as pointers. C10 stays, with F1 as finding 2 says. C13: 7 of 7 with the floor's lines, `StoreCheck.fss`, paired timings on F1. C14 stays.

## F-498

**Settled**
- The figures match `unboxing-slice3/REPORT.md`, section 1: 14.4 % (C4) and 11.0 % (C5), every one of ten pairs of one sign; at four threads 7.7 % for C4 in four rounds of five, C5's range crossing zero.
- **What the figure prices.** The volatile access and the transaction question together. The question alone was not measured on this floor. F-489's 2.7 %, by difference, covers the question at the store and at captured locals. So most of the gain is the access mode and what it lets C2 do (inferred, `03-store-and-semantics.md`, section 4.1). That sentence is what C4 is for, and says it more plainly than "How it differs from F-489".
- The two forms differ inside a transaction: the volatile one refuses an access there, the plain one does not see the transaction. "in neither form does the store take part in a transaction" covers both.

**Fails**
- Consistency: "a choice the curator's to decide" (finding 3).
- Scope: "takes 11 to 14 % off microGPT's compiled step". It is F1's step, whose leaf is smaller than the tree's, so that the product reads its result back more often (F-499 says the same of its reads). The body says "on the scratch floor F1" only among the limits. On the tree's step the share is not measured. PLAN `:154` cites it rightly, "on the probes' floor".
- Comprehension: "with the transaction asked at each element access". Say that the store asks at each access whether a transaction runs.
- Ownership: "1.97 ms off C4's step and 1.45 ms off C5's", the machine, the priority, the loads, the script.
- Opening: it can keep the share, since P-193 cites it for that, but needs its scope in few words, or no figure: plain access to a `double[]` store against the boxed store's volatile access, in microGPT's compiled step.

**Fates.** C1 to C3 stay, C3 as shares. C4 as above. C5 rewritten. C6 stays, with "in both forms each read still returns a box", since the gain was larger in milliseconds against a shorter step where the product is unboxed: 1.2 to 1.9 ms (F-517, plain access on the library's leaf). C7: paired rounds, the quick checks' values unchanged. C8 stays. The headers come with F1's definition.

**Outside the chunk, for the applier:** F-517, "(F-498, the price of those semantics, the curator's to decide)": the same correction.

## F-502

**Settled**
- C2: `compiler/optimization/Unbox.java`, at this commit. Its header lists the four cases and its classes are `ZZ`, `RR`, `Singleton`, `Comprises` and `Contains`, each with a bit width and a JVM representation. "says nothing of generics" is right but for one word: a singleton is "(non-generic)". No code names the class.
- C3: the comment stands in `CodeGen.java`, at the loads of an object factory's parameters. Its line number has been re-mapped at nearly every landing (the entry's history). Name the place in words.
- **C4 and C5 contradict each other.** C4 says that the optimizer "removes pairs of boxing and unboxing calls"; C5 says that "its removal is commented out". The code: `DefUseChains.optimize` marks the boxes, and the call of `removeUnusedBoxedValues` is commented out; `removeUnusedBoxedValues` itself is still there. In the history, the call was live on 2011-12-06 (`26718e298b`) and commented out on 2012-01-20 (`712a2969aa`, David Chase). So: the optimizer was built to remove such pairs, and the team switched that step off.
- C5's four failures match `unboxing-sliceH/REPORT.md`, "The mechanism: the team's optimizer first, then ASM". Two parts of it are facts of the code that no run is needed for, and hold for every class: `Inlining` follows only calls into `fortress/CompilerBuiltin` and `fortress/CompilerLibrary`, the prelude, and the removal is switched off. C9 rests on these two. The other two were seen on one class at version 50. Whether it reads a class of version 69 is not known.
- C6: `InstantiatingClassloader.getClass`, still there. F-18 points here for it, so it stays, in one sentence.
- C7: the appendix says what C7 says. The note is number 82, "Unboxed Types: the design space". It also says that a field or element of a trait type that holds an unboxed value is boxed.
- C8: the sources read are the code, the papers under `Papers/Implementation/`, `RuntimeInstantiation/`, `Dispatch/`, `Types/`, `Variance/` and `Welterweight/`, and the appendix (`unboxing-plan/PLAN.md`, section 5). Name them in a few words: a reader who holds another source must see that it was not read.

**Fails**
- Evidence: C4 against C5.
- Scope and opening: "The team's traces of unboxing are ..." lists three and leaves out C7, the specification's, on which P-192 rests; and the optimizer's failure is a second claim. A form that serves: the team left traces of an unboxing design in a table of representations by type, a comment in the code generator, a bytecode optimizer and the specification's appendix. P-191's "three traces" are the first three.
- Comprehension: "pushStack: … causes stack overflow" and the names of four stages, where the reader needs why it is no base to build on.
- Line numbers: `:6379`, `:308-310`, `:153`, `:57`, `:29-44`.

**Fates.** Every trace stays, as the plan says. C5 becomes two sentences: what the code shows, and what one run on one class of version 50 showed. C9 stays with its ground. C10: read in the code and the history; the failures observed once. "its tests are switched off (F-185)" stays.

## F-519

**Settled.** I read each place at this commit; the entry's reading is of `8d7128af67`, and `NamingCzar`, `CodeGen`, `NumeralCoercionFold`, `Naming` and `CoercionOracle` changed much since.
- All twelve still stand, each under the class and method that the entry names, and nearly every line number has moved. `payloadObjects` still has twelve types of the one library with a JVM primitive, and there are still fourteen transfer helpers. Walk's `StaticNativeApp.javaFor` stands. The writer can say "read in the code", with this commit.
- **"None of the eleven live places reads another" is too strong.** `CodeGen.convertNumber`, which reads `NUMBER_CONVERSIONS`, first asks `NamingCzar.payloadObjectClass`, which reads `payloadObjects`; it did so at `8d7128af67` too. And the emitters take their box classes from `NamingCzar`'s constants, as C3 says itself. What holds: no place takes its rows from another.
- **"a size's `ZZ32`" is wrong.** The call in `CodeGen.emitVarargsArray` boxes the index at which each argument is stored in the array of a varargs parameter.
- **C5 is short, and one row is dead.** The run time's maps also lack `NamingCzar`'s rows for the prelude's `ZZ32Vector` and `StringVector` (`compiler-architecture-review-2026-12-14.md`, section 1.1, place 6). Their `CompilerBuiltin$Vector` names a payload class `FVector`, and `FortressMethodAdapter.initializeTables` has a row for it, but the compiled run time has no such class: `runtimeValues` holds `FZZ32Vector` and `FStringVector`, and only walk has an `FVector`. Read in the code; no run shows an effect, and no ledger row holds it. By `resort.md` it stays in the entry, and `proposals.md` lists it under `## For a worker to run`.
- C6 holds: `numeralTarget` reads the type's bare name.

**Fails**
- Scope: "None of the eleven live places reads another".
- Present meaning: "The first five", "Seven more" tell how the count grew.
- Comprehension: "each payload object's payload class (the run-time class that boxes its value, as `FZZ32`; the places below call it the box class)". Use one name.
- Line numbers: some thirty.
- The opening meets the rules, and P-204 cites it for the number.

**For the writer to test, not in the old text.** A new built-in number type also needs its payload class in `nativeHelpers/equalityRule.sEquiv`, the rule of `SEQV`, and its name in the one library's `LibraryNames.numberObjectClass` (`ProjectFortress/src-one/`). The commit that added `ZZ8`, `ZZ16`, `NN8` and `NN16` (`e143d45f00`) edited both beside the places of this entry. They hold no representation, so the count of twelve stands. The decision: which files to edit for a new type. One sentence, or none if the writer finds that a test catches the omission.

**What climb batch 46 makes false** (its piece P; read on `origin/probe/native-node`, and `origin/probe/together-45b` has the same). For `proposals.md`:
- "twelve places" and "eleven live places". The foreign-type tables of `NamingCzar`, its descriptor chains and `BuiltinPrimitiveRewriter` give way to one table, `compiler/NativeTypes.java`. **`FortressMethodAdapter.initializeTables` goes too**, since the wrapper writer reads that table. So two of the twelve become one, and eleven remain, ten of them live. The report's own correction of F-519 (`perf-probes/native-node/REPORT.md`, section 8) names the foreign tables and walk's copy, not `initializeTables`.
- "Walk has a copy of its own beside them, `StaticNativeApp.javaFor`": gone; walk reads the same table by the types' names.
- the row for `FVector` in `initializeTables`.
- P-204's "written in twelve places (F-519)" then has a wrong number. That is for the landing, not for this run.
The other ten places still stand on that branch, by a search for their names.

**Fates.** The list stays, one clause for each place, by class and method. C4 narrowed. C5 completed. C6 and C7 stay. C8 stays: the design gives one table that all read (P-192), and P-193 refuses a new copy. C10 stays: three sources, by section.

## For the applier and the coordinator

- PLAN `:158`, "since the store alone makes the step slower (F-497)": F-497 says not faster at one thread, and only for a store with volatile access. The designed store has plain access, which was not compared with the boxed store in pairs. The rungs' order can stand on fork 5's other grounds; the reason as written does not.
- PLAN `:154`, "What it removes, as measured: box construction, 10 % (C4) and 15 % (C5)": the split at `8f138278c7`. On F1 it is 16 to 19 and 25 to 29 %.
- P-186, "the matrix product's split to single elements took about two thirds of microGPT's compiled step": two thirds is the product with every cost below it; the recursion's own code took 30 to 33 %. POSITIONS does not change here.
- F-333, "neither way makes microGPT's step faster at one thread while its reads return boxes (F-497 ...)": the same condition is missing, the volatile access.
- `explorations/coordinator/pages/arrays-in-fortress.html` says "eleven places" at `:1577`, `:1633`, `:1890` and `:2095`; F-519 says twelve. Its `:1353` gives F-497's claim without the volatile access.
- For the skill writer: `.claude/skills/fortress-repo/references/interpreter.md`, "The model program": "`MicroGptQuick.fss` compares C5 with C4, which it runs on the same inputs in the same run, and with the reference values." False: it runs C5 alone against the reference values. `MicroGptAgainstC4.fss` makes the comparison, and no script runs it (both files' headers; `mg-run.sh`'s header).

## Questions that a read does not settle

None holds an entry back.

1. **F-497:** is the loader's `double[]` field with plain access faster than the boxed store beyond the rounds' spread, while its reads return boxes? The medians say so in all four columns; the pair was never computed. A paired session answers it, or the measurement that the rung of the one-slot store (L4a) owes anyway.
2. **F-489 and F-498:** how the tree's own step divides since `b8fccfd90d`. Every split is of `8f138278c7` or of the floor F1.
3. **F-519:** whether a missing row of the run time's maps has an effect, for instance a prelude `NN32` in a generic instance's descriptor. A small compiled program would show it.
