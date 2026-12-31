<!-- The assessment of the chunk "runtime" (F-523, F-524, F-584, F-585, F-593, F-597, F-622, F-625, F-627, F-628) of the clarity workflow's re-sort mode, at `08c51ab680`, by an Opus assessor on 2026-12-25: the settlements for the writer, the checks that fail with their passages, and where plan.md and resort.md differ. Nothing was run but reads, greps and `git apply --check`. -->

# Assessment, chunk "runtime"

The map, its section 8, `evidence/remains.md` and the checks of 2026-11-24 name none of the ten entries (asked with `facts-extract.sh 'doc:...@F-N'` for each: not found). So what is settled below comes from `plan.md` and from each entry's own sources. C-numbers are those of `plan.md`.

No claim of the chunk moves to an entry outside it, and none comes in. No entry is merged, split or removed. No row names an entry of the chunk, so no row has to be rewritten for a pointer.

## The marks

P is pass, F is fail, U is unresolved (the narrow question is in the entry's part). Each F has its passage below.

| entry | scope | present meaning | evidence | comprehension | ownership | consistency | disposition |
|---|---|---|---|---|---|---|---|
| F-523 | F: the raise is stated for every array | P | P | F: the opening holds two claims and three dates | P | F: a reading of the text is stated as a fact, and the review queue reads it otherwise | reword |
| F-524 | P | P | P | F: a method and a constant with no meaning for the reader | P | P | reword |
| F-584 | P | P | P | P | P | P | reword: rules of form only (counts, batch, the order of the parts) |
| F-585 | F: what is counted is wider than what is claimed | P | F: that the limit stops these methods is inferred, and the entry does not say so | P | P | P | reword |
| F-593 | F: opening against C4; "each" for one probe | P | F: the kind of evidence of the general claim is missing | F: "the mark", "translation data", "template" | P | F: with its own C4 | reword |
| F-597 | P | F: a share that was measured before `=` changed stands as today's | U: two answers not run since | P | F: restates three rows, P-44 and F-622 | P | reorganize |
| F-622 | F: "on both paths" without the one library; a condition of C6 is missing; C8 is too wide | P | P | F: C9's "it" | P | P | reword |
| F-625 | P | P | P | P | F: two of its three claims are R-375's | P | reorganize |
| F-627 | P | P | P | F: the opening is a list; C6 is a bare list of rows | P | P | reword |
| F-628 | F: C2's "each name" and C3's "the old name" | P | F: C3 says more than the run shows | F: the example's names have no referent | P | P | reword |

Counts: keep 0, reword 8, reorganize 2, investigate 0. All ten go to rewrite.

---

## F-523 · the specification on reading an element that was never written

**Settled**

- The quoted sentences stand at the base as quoted: `Specification/basic/memory-model.tex`, section "Principles"; `Specification/advanced/parallelism-locality/arrays-distributed.tex`, the paragraph on the array factories, with its footnote; `Library/FortressLibrary.fsi`, the comment on `init(i:I, v:E)`. Read.
- **C6 is wider than its source.** The report's section 2: "'today both paths raise' holds for every array a factory makes". `PrimImmutableRR64Array`, which no factory makes (F-333), reads `0.0` on both paths with no raise, observed there. So the sentence needs "of an array that a factory makes".
- **C6 restates R-1478**, which holds the error on both paths and that no `catch` takes it. What stays is the bare verdict with the row, and whose the decision is: whether such a read raises at all is the curator's to decide. That is still so at the base (review-queue item 675: no default of his).
- **C3's last clause.** The api's comment does not repeat the footnote. It says "An error will be signaled if an uninitialized element is read or an initialized element is re-initialized", with no word on a present implementation. The report's section 3: "Only the principle and the comment say that a read raises".
- **C7's second half is the review's reading, not a fact of the text.** Report, section 3: "it does not require a check". Review-queue item 675, way (b), calls a raise at every never-written read "as the specification's sentence reads". So the entry must say that the reading is the review's (`uninit-read-peers`, section 3) and that the curator has not decided it. The two texts disagree only in how they read one sentence. No run would settle it.
- **C5 holds.** A grep of `Specification/` for "default value" and "zero value" finds keyword parameters alone (`basic/functions.tex`, `preliminaries/overview.tex`). Say "no default value": `zero` is also the name of the additive identity, so "or zero value" can be misread.
- **C4 and the dates of C1 stay, in few words.** P-26 makes the team's later word win, by the date of the work, so the two dates decide something: the principle is of 2006, the arrays texts are of 2008, and both stand in the Working Draft of 2011. The day, the PDFs' line numbers and the note on the authors go: the report's section 7 holds them.

**Checks that fail**

- Scope: "Today's raise on both paths is an error that no `catch` takes".
- Comprehension, the opening: "has stood unchanged from the 1.0 alpha of 2006-09-19 through the Working Draft of 2011, while its arrays chapter makes the initialisation of an element before its first read the programmer's duty" is two claims with dates.
- Consistency: "or reading the specification as requiring a check of every read", against item 675 (b).
- Form: line numbers in C2, C3 and C8; "The choice a later worker would get wrong: dating the sentence by the repository's LaTeX" with a commit and a day. What the warning needs is that the LaTeX files came in by an import of 2009.

**An opening that the claims fit:** the specification makes the initialisation of an array element before its first read the programmer's duty. The principle of the memory model then opens the body.

## F-524 · `hashCode` and `hash`

**Settled**

- C1 and C2 hold at the base: `Specification/basic-lib/objects.tex`, trait `Any`. C4 holds: the same grep, run again, finds the same places and no other. The library's `Any` (`ProjectFortress/LibraryBuiltin/AnyType.fss`) declares nothing.
- C3 holds: `Library/Map.fss`, `Set.fss`, `IntMap.fss`.
- **No ledger row holds the gap** (`ledger-find:hashCode`, `ledger-find:hash`: ten rows, none of it). The specification asks for the two methods, so it is a defect and not a limit. The source shows it by reading and by grep alone. By `resort.md`, "Defects and ledger rows": add no row, keep the claim in the entry, and list it in `proposals.md` under `## For a worker to run`: a program that calls `x.hashCode` and `x.hash(16)`, under walk and compiled against the one library.
- A test file of the team's, `ProjectFortress/tests/XXXHashtable.fss`, declares a small `HashTable` trait and object of its own. It is no part of the library, so C1 stays true as "the library".

**Checks that fail**

- Comprehension: "`weight:ZZ32 = 4`, with `balancedAdd`" tells the reader nothing that a decision needs. That the keys must be ordered does: it decides whether a type can be a key.
- Form: line numbers in C2, C3 and C4.

**For the writer to test**

- C2's quotation, that distinct hash codes "may improve the performance of hash tables", and "with properties that tie them to `===`". A worker who builds the two methods reads the trait in the specification first, so I find no decision that either changes.
- C4's list of drafts. PLAN's item on hash tables holds the comment in `SkipList` itself. That the only declarations in the tree are drafts under `Library/incomplete/` stays: a worker who finds them would take them for the library's.

## F-584 · forwarding methods in the compiled library

**Settled**

- The figures match the report's appendix, and the history says that the program was run again on the base build's jar with the same figures. All seven writers of C3 stand in the code at the base.
- "The same on the build of `e95e207f4e` as on the gate of climb batch 42c" is one fact too many: the commit is the condition, and the batch goes.
- **Climb batch 46 makes these words false** (read on `origin/wip/46-m-hand`; not landed): `tupleElementsMethods` and `genericNarrowingFinder` are gone from `CodeGen`. `forwardingMethod`, `tupleElementsBridge`, `functionalForwardingMethod`, `forwardToMember` and `forwardToPrincipal` stay, and `CodeGen.writePlanned`, from `ClassPlan`, calls the first two. C4 stays true there: one form written only by `forwardingMethod` still misses the others. The count is of a jar of `e95e207f4e`, so it stays true as a measurement, and it may no longer describe the library. Write the entry for the base and name these words in `proposals.md`.

**Checks that fail:** none of the six. It goes to rewrite by the rules of form:

- the count to the unit, "4,331 of the 8,379 methods": the plan keeps it once, tied to its commit. The opening's share already carries the size, so the two numbers need stand only beside the commit, in the evidence;
- the order: limits before how it works, and what it means for the work after both.

## F-585 · the size of dispatch methods against the inlining limit

**Settled**

- The figures match the report's appendix.
- **C8 is not only a method of counting.** The code generator calls `RTHelpers.loadClosureClass` at a second place, `CodeGen`'s call that opens a value to its size (`openedSizeCall`, F-456), at the base and at `e95e207f4e`. So a method that only makes such a call is in the 115, although it is no dispatch method. Of the 115, how many are such is not known. The entry must say it: "counted by a call that a method which opens a size makes too (F-456)".
- **That the limit stops these methods is inferred from their sizes.** The report says of its proposal "That the shorter methods help the inliner is my inference". The limit itself was observed on two other methods (F-302). So: sizes measured, the limit from F-302, the consequence inferred.
- C5 holds at the base: `OverloadSet.generateCall`. Climb batch 46 rewrites much of `OverloadSet.java` and keeps that method and its call of `loadClosureClass` (read on `origin/wip/46-m-hand`; not landed), so no word becomes false. The sizes are of a jar of `e95e207f4e` and must stand as that commit's.

**Checks that fail**

- Scope: "Of the 115 such methods", with the sentence on `loadClosureClass` far below it.
- Evidence: "are too large for HotSpot to inline when hot", as an observation.
- Form: C3 and C4 are figures to the unit. One size of the effect is enough: more than a quarter with a generic arm, against 8 of 135 without one. That contrast is what C6 rests on, so it stays. The two medians and the two largest go.
- The build of `e95e207f4e` stands as the condition; "as on the gate of climb batch 42c" goes.

## F-593 · run-time descriptors and variance

**Settled**

- **The opening contradicts C4.** `RTTI.runtimeSupertypeOf` asks `javaRep.isAssignableFrom`, but `TupleRTTI` and `ArrowRTTI` compare their parts, and `RTTIsize` compares the size's value (F-129). So "reads the Java class alone" is true of a trait's or an object's descriptor.
- **"Each generic trait above the type" is read in the code, not observed.** The probe asked one generic with one parameter, one step above the type. The code gives the general rule: `CodeGen.RttiClassAndInterface` writes one getter for each static parameter of each trait above the type. It leaves out operator parameters (`KindOp`), whose names stand in the descriptor class's own name. The entry must name that code and that exception.
- **C2's second half is read in the code too**: `x$RTTIi` extends `y$RTTIi` for each `y` in the `extends` clause (the same method). The report states it beside the probe.
- **C3 has a condition that the entry leaves out.** The design, section 5.3: "a stem appears once above a type, or a unique lowest instance does. So the descriptor's one getter for each stem answers the lowest instance." A worker who builds the test at a type with two instances of a generic above it would misread C3 without it.
- C1's last clause and C5 hold at the base: every writer of the triple gives 0 (`Naming.XlationData.addKindAndNameToStaticParams`, `NamingCzar.p`), and `Papers/Implementation/MethodMapping.tex` says of the `.xlation` file that it holds "their variance relation with the generic type". The line numbers go; the names of the methods take their place. They were brought up to date at four landings since 22 December, which is the plan's reason to cut them.
- **Climb batch 46 makes one word of C4 false** (read on `origin/wip/46-m-hand`; not landed): "alone". `ArrowRTTI.Intersection`, the descriptor of an overloaded function as a value, compares its parts too. Write "tuples and arrows compare their parts", without "alone", and name the word in `proposals.md`.

**Checks that fail**

- Scope and consistency: "the descriptors' subtype test reads the Java class alone", against "Tuples and arrows alone have a test by their parts".
- Evidence: "observed at `e95e207f4e`" is given for the whole entry but the 0.
- Comprehension: "needs no new data but the mark" (the mark is the variance of each parameter, which nothing in the entry says); "the translation data beside a template" (the `.xlation` file that the code generator writes beside a generic's class template).
- The opening has three claims. One that they share: a type's run-time descriptor holds the static arguments that a test by variance needs, and the test does not read them.

**Beside it:** what a program meets today is F-592's, and that the variance is future work is P-62's. A pointer to F-592 is worth its few words if the entry says what the missing test does; no sentence of F-592 is to be repeated.

## F-597 · a program's own integer type

**Settled**

- **C3 is a measurement of `e95e207f4e`, and one part of it is out of date.** The report's table: of the 31 that fail, 6 answer `false` where `ZZ64` answers `true`, and "Five of those 6 are the missing `=` declarations". The library's `=` became generic after that (`82a6177fb4`), and `UserZZ128` declares its own `=` and coercions from the narrower integers. So those five should answer `true` now. That is inferred from `tests/NumberEqualityOwnTypeWalk` and not run. Write the share as that commit's ("more than half of 76 things"), and say that it is from before `=` was generic. Do not write 50.
- **R-436, R-1356, R-1624 and R-1625 are open, and their causes stand in the code at the base:** `additiveIdentity`'s cast, `shiftCount32`'s `typecase` with no `else`, and `CoercionOracle.buildNonTuple`, which gives `None` for a computed constant at a type that is not the library's.
- **C5 holds** by `Wide` and `LastDigit` of that test: an own `=` and a coercion from the other number's type.
- **C6 is F-622's claim.** It leaves this entry. A pointer in C5 is enough: "beside a number that does not convert into it, F-622".
- **C7 stays, short.** Review-queue item 710's text cites F-597 for it. P-44 holds the closed list, the way around it and the hole (R-487), so the sentence is: the header names `Integral[\ZZ128\]`, not the closed `AnyIntegral` (P-44), and the checker accepts it through R-487.
- **C8 in few words.** The two rules that the core lacks are the part that a decision needs, for whoever repairs R-1625 or R-436 by a last case: a type test does not narrow a type parameter, and no bound says that a type takes a numeral. I found no row and no entry that holds either. The count of lines goes.
- C9 stays: it is the entry's one warning for whoever writes such a list.

**Checks that fail**

- Present meaning: "Of 76 things that `ZZ64` does, 45 work on both paths".
- Ownership, rows restated: "a constant such as `3 + 4`, which is refused at a place of type `ZZ128` and is not `=` to a `ZZ128` 7 (R-1624)"; P-44 restated: "`AnyIntegral`, which is closed (P-44); the checker accepts it because it does not look below the generic subtrait (R-487)"; F-622 restated: "the library's general `=` answers by `SEQV` (F-622)".
- Form: "eleven lines", "seven lines".
- The opening holds the claim and its limit. One claim: a program's own integer type, declared below `Integral`, runs on both paths. What it lacks opens the body.

**Unresolved, for `## For a worker to run`** (`explorations/perf-probes/user-zz128/run.sh compiled walk`, on a build of the base): how many of the 76 now work, and whether `n = y` beside a narrower integer is `true`. Until then the entry says "not run for `ZZ128`", as C5 does.

## F-622 · `=` between two numbers of the library

P-209 names it, so the coordinator reads it whole at each start. Four entries, P-209, five lines of the worker skill's `sources.md` and the orientation's `regression/key.md` rest on it: each condition stays.

**Settled**

- **C1 lacks a condition: compiled, it holds against the one library only.** Against the compiler's own prelude `f(x: RR64, n: ZZ64): Boolean = x = n` is refused, 'Could not check call to operator =' (the study's section 12, `EqRefused`; P-165 says that the prelude declares no `=` between two number types).
- **C6's last clause is wider than its evidence.** "Unless it declares an `=`" is true only where the other number's type converts into the program's type too. The test's `Wide` and `LastDigit` have both, and the type's own `=` runs. A type with an `=` and no such coercion, as the test's `Cx`, reaches the general `=` beside a number, by reading: `equalNumbers` finds no exact value for it and answers by `SEQV`. The other way is an `=` declared at that number type (study, section 3: "can declare an `=` with `RR64` itself"). The same loose clause stands in `explorations/coordinator/tools/orientation/regression/key.md`, "unless it declares an `=` (F-622)": one line for `concepts.md`, `## For the skill writer`.
- **C3, "compares them in `QQ`", is not true of two floats.** `equalNumbers` compares an `RR64` and an `RR32` at `RR64`, which is exact. Say "by their exact values, as rationals save two floats". The report's section 5, item 3, adds that two numbers of one type reach that type's own `=` also where they are typed `Any`.
- **C8 is wider than its measurement.** Two numbers whose static types convert, as `n = i` for a `ZZ64` and a `ZZ32`, run `ZZ64`'s own `=` and are cheap. What costs is the general `=`, at the ten pairs and at a pair of two types that a static type hides. The warning must name the general `=`.
- **C9:** the report's table gives 105 ms and 700 ms against 5 ms for 200,000 comparisons, one run, the machine loaded. One size is enough: some twenty times the `=` of one type for two integers, and over a hundred times with a float, compiled.
- **C10 goes, unless the writer finds its decision.** Its source is a copy of the library at `5f8704a944`, "not by a test", and nothing live cites it (a grep of the skills and of the coordinator's files). The task that would meet it is a change of the general `=`. Such a worker compiles and runs the library whatever the count. Its report pointer (the study's section 12) then goes with it.
- **C11 is held by two rows.** Bare verdicts stay: under walk a value typed `Any` or by a type parameter converts first (R-1016, which the curator accepts until walk runs the checker, P-209); compiled, two pairs typed `Any` with unlike number types at one place are unequal (R-1437). The walk half's two symptoms, a program's own number type and a numeral that rounds, are the row's. They may stay as a few words, since P-209's reader has only this entry.
- C5 is asserted by `tests/NumberMixedEqualityWalk` (`euclid`), and so are both `ZZ64` examples of C3 and the ten pairs. C7 is read: no type takes both, and only `=` has a general form (study, section 4). No test of its own was found.
- **The entry names no decision that it builds.** It builds P-165, the general `=` by exact values. P-74 stands for the exact conversions alone.

**Checks that fail**

- Scope: "On both paths `=` compares two numbers of the library's types by their exact values"; "unless it declares an `=`"; "to take `=` across two types as cheap in a loop".
- Comprehension: "Compiled, it takes about 0.5 microseconds for two integers", where "it" reads as every `=` across two types.

## F-625 · object expressions as declarations of their own

**Settled**

- C1 to C4 hold at the base: `DesugarerVisitor.forObjectExpr` makes a `_RewriteObjectExpr` with a generated name (F-654 owns the names), the component gets them all in one top-level declaration, and `make_RewriteObjectExprRef` stands in the place. `CodeGen` has no `forObjectExpr`. Nothing calls `Shell.getObjExprDesugaring()`; `fortress desugar` sets the switch.
- **R-375 holds the compiled half and the warning:** "`CodeGen` has no `forObjectExpr`, and no pass lifts one into a declaration", and "nothing reads the switch `Shell.getObjExprDesugaring()` that `fortress desugar` sets". The entry's own claim is walk's route (C2).

**Where the plan and the rules differ:** the plan lets it stay with every claim. `keep` asks that an entry restate no row, and the assessor's rule sends it to rewrite then.

- C1's compiled half becomes the pointer: refused (R-375, which says where the team's converter for this path is in git).
- C3's "the checker checks an object expression (F-442)" stays as a pointer.
- C4: the row holds it. A worker who builds the pass reads the row first. If the writer finds a reader who does not, the clause stays.

**Checks that fail**

- Ownership: "On the compiled path no pass turns an object expression into a declaration of its own"; "looking for that pass behind `Shell.getObjExprDesugaring()`, a switch that nothing reads".
- The opening has two claims. One that fits the entry's own: walk's rewrite, and no pass of the compiled path, turns an object expression into a declaration of its own. No removal: F-654 and F-442 have other subjects, and no other entry says which path does it.

## F-627 · the team's prototype of a component store

**Settled**

- **C3 holds today, not only at `54323c51ee`:** `git apply --check` takes `component-system.patch` at the base, and the block of `CodeGenerationPhase` ("John Experiment") is still a comment there. It fits climb batch 46's tree as well (`patch --dry-run` on `origin/wip/46-m-hand`). That the scripts then run was observed at `54323c51ee` alone.
- **C1's verbs and C4's two gaps are rows' too**: R-1033 (`fupgrade`), R-1223 (`fextract`, and nothing for `install`), R-1224 (`fconstrain`, and the empty `fhide`), R-1225 (`flink`). Each row holds one command. The entry holds the scripts as a whole, so the list of what works stays, once, in the body. "`fhide` is empty, and nothing does `install`" can go to the pointers.
- **The clash of two versions is a limit, not a defect of the tree.** A run shows it (`component-system.txt`: both parents print "The new Ralph says"), and the components chapter asks that each keep its own. But the scripts run on neither path without the patch, and R-1225 holds that no compound component is built at all. Add no row. The report's section 3.1 says that `HygienicRenamer`'s names were to close it: a pointer to F-628 is worth its words.
- **C5's "came two weeks later"** is a week to two by the report's dates (19 January; 27 January to 3 February), and no decision turns on it. What a reader needs is what `linker/` took over: the renaming of class files and the table of which component implements an api, and not the compound component, the copies or the upgrade (report, 3.6).

**Checks that fail**

- Comprehension, a bare list: "It bears on the fortress operations (R-1033, R-1223, R-1224, R-1225)". Each number needs its operation.
- The opening: "hold a prototype of the specification's store of components: compile, link into a compound component, run, upgrade, extract and constrain" is the claim with its list. The claim alone is found by `bin/comp/` and "store of components".
- "They are the team's, of January 2012" stays in a few words: P-210 and PLAN's item turn on whose it is.

## F-628 · `HygienicRenamer`

**Settled**

- C1 and C4 hold at the base: the class is unchanged, `walk` calls neither rule, and no code makes a `HygienicRenamer` (`MethodSizeJUTest`'s list says so too).
- **C2 is too wide.** By the code and the report's section 3.1, a name that the compound component exports stays as it is, a name that one part gives another becomes `Gary?Greeter?greet`, and a private name becomes `Gary?Ralph?helper`. So "each name of a part" is false for the exported ones.
- **C3 is too wide.** `renamer.txt`: at a declaration `helper`, `greet` and `run` come back unchanged, but `Greeter.greet` becomes `Gary?Ralph?greet`. `replaceAtDecl` leaves a name alone where no api stands before it, which is how a component writes its own declarations. So: at a declaration it leaves a name without its api's name unchanged, and the uses would no longer match it.
- "Operators are left as they are" holds: two `TODO: Implement Op case`.

**Where the plan and the rules differ:** the plan lets it stay with every claim. C2 and C3 fail, so it goes to rewrite. Every claim stays, corrected.

**Checks that fail**

- Scope: "by which each name of a part of a compound component would get a name of its own".
- Evidence: "at a declaration it gives back the old name".
- Comprehension: "such as `Gary?Ralph?helper`": Gary is the compound component, Ralph the part and `helper` its private function. Three words say it.
- The opening's second half, "its `walk` returns the tree that it was given", is how it shows, and can open the body. The kinds of evidence are given and right.

---

## For `proposals.md`, in one place

- `## For a worker to run`: F-524's two methods; F-597's 76 things and `=` at the base; F-622's `=` of a program's number type that has an `=` and no coercion from the other number's type; F-585's share of methods that only open a size among the 115 (the appendix's program with a second test, on one jar).
- Words that climb batch 46 makes false, read on `origin/wip/46-m-hand` before its landing: F-584, `tupleElementsMethods` and `genericNarrowingFinder`; F-593, "alone" in C4. I found none in the other eight, by the files that the branch changes and not by a read of the whole patch.
- `## For the skill writer`: `explorations/coordinator/tools/orientation/regression/key.md`, "unless it declares an `=` (F-622)".
- Line numbers go from F-523, F-524 and F-593; the other seven hold none.
