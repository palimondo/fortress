<!-- The entries writer's report for the record landing of climb batches 43, 44 and 44b: each change of owed.md in its four homes, with its old and new words, its meaning and what keeps each added sentence. -->

# The entries writer's report

Each whole new line is in `record.apply`, and each whole old line in `entries.md` at AT. This report gives the words that change. "Q2" is question 2 of "What an entry is". A sentence with no question beside it stood in the entry before.

I did not run the round's files through the tools: `checks.sh` runs them. In round 1 it passed (`mech-1.md`). The fix round changed `record.apply` and `clean.txt`, and no check has run on them since. `rows.rewrite` and `cut-only.txt` are as they were.

The section "The fix round" gives each change of that round. Where it differs from a line above it, it holds.

## The pass on FACTS

- **C1, F-17 merged into F-589.** Old, F-17: "a compile that leaves no jar now stops with an error", with the observation of five compiles. New, a sentence of F-589: "A compile that leaves no jar stops with an error, since it hashes its jar and moves it into the store (read in the code, `repository/ComponentCode.java`, `keep`; R-1242, the one time that five compiles left none and reported success)." Q2: a worker does not check the jars after each compile. Meaning: unchanged; R-1242 holds the observation.
- **C3, F-25.** Old opening: "loads one class at a time: `loadClass` holds the loader's own monitor, one lock for every name, so the first load ... is safe ..., as tested at four threads". New: "loads one class at a time, under one lock for every name". The first load's safety stands in the sentence "So two threads never make two classes at the same time, ...". "(`gate.md`)" is cut. Meaning: unchanged.
- **C5, F-36.** "still stops at run time" is "stops at run time". Meaning: unchanged.
- **C6, F-37.** Cut: "A clause whose value is the size itself runs at a declared `ZZ32` and stops the code generator at a declared `ZZ64` (R-1711), both observed in a run." R-1711 holds it. Meaning: unchanged for the entry's subject.
- **C10, F-71.** Old opening: "only the clause-binding form gives it at every clause on both paths". New: "only the clause-binding form gives the name a type that fits the clause at every clause on both paths". Added: "So a name bound at a tuple type, over a pair that holds a conditional of two objects, has an intersection as its type, and the checker refuses to take it apart (R-1718)." Q2: which clause form to write there. Meaning: the opening is narrowed to what the body says of a clause above the selector's type.
- **C15 and C183, F-97.** Cut: the sentence on microGPT's eighteen components; "494 of its 496 programs"; "988 s at a load of 15 to 20, 256 s of it for 494 compiles"; the Detail to `reviews/batch-42d-review.md`. New: "The whole step took about 11 minutes 30 seconds at climb batch 44b's gate, 165 s of it for 562 compiles." Q2: planning a gate. The compiles are the summary's 11 s for 19 and 154 s for 543. New: "The list names each program's library: the one library for all but two, `tests/emptyLoop.fss` and `tests/GenericMethodOverloadSetWalk.fss`, which run under the compiler's prelude." Q2: where the two gaps are. Meaning: changed. The counts were false (531 of 533 at AT); the list itself holds them.
- **C23, F-133.** The clause on R-339 leaves the gates: "Compiled against the one library, `SUFFIX_SUM` dies in that loop (R-339)." Meaning: unchanged.
- **C28, F-147.** Old opening: "Walk refuses an `override` that overrides nothing; an inherited declaration is overridden where ...". New: "Under walk, an `override` overrides an inherited declaration where ...", with the refusal as the body's first sentence. Meaning: unchanged.
- **C30, F-173.** Old: "departs from the chapter in these ways, among others", and one way. New: that way (R-442), and "It departs too where an overloaded function is an argument beside a value of its result's type, as `give(hh, true)` ...: the order of `hh`'s declarations decides whether the call compiles, and which verdict is right is the curator's to decide (R-1700; F-562)." Q2: what to ask the curator. The callouts' label is cut. Meaning: one departure added, its ground R-1700 and `reviews/batch-44-review.md`, finding 3.
- **C31, F-174.** Cut: "and the work follows P-45 meanwhile". "the pair that the section allows among them" is "a pair that the section allows". Meaning: unchanged. P-45 is a decision, so the work follows it without this clause.
- **C32, F-229.** New: "but walk refuses the call at `()` (R-1738)". Q2: which path to use. The seven sentences on the probes outside the library are one: "A plain `RR64` factory beside the generic one does not serve in place of the `typecase`: ...". Q2: which way to choose. Meaning: the exception at `()` is added; the rest is cut.
- **C35, F-237.** "today's single error" is "the single error"; "(`coordinator/CLIMB-BATCH-16.md`, call 4)" is cut. Meaning: unchanged.
- **C36, F-240.** The commit stage's figures and their sentences stand. The three sentences on load are one: "Load can lengthen a stage more than twofold, so these times compare only with ones taken under a like load and on a like host." Added: "A stage that is planned away from the suites' load takes less: at climb batch 43's gate the count stage took 106 s with nothing beside it, and the distance stage 160 s, from a load of 3.41 and beside only the first minutes of `testFast`." Q2: planning a stage. Meaning: the lower times are added, from the review's finding 6 and the entry's block of climb batch 43.
- **C38, F-255.** The clause on `STypesUtil.analyzerInside` and on the analyzer outside the type is: "Inside a type the code generator reads the constraints as holding too (F-392, a call on a type variable; F-490, a class's dispatch). But a compiled object can run, without an error, a method that its supertrait has replaced, where the supertrait's conditional parent declares it (R-1740)." Q1 for the first, Q2 for the second. Meaning: unchanged; the mechanism is the two entries' and the row's.
- **C43, F-283.** "The demos run in no suite; P-79 keeps them running" is "No suite runs them; a climb batch's gate does, where a rung changed something that walk runs (P-79, ...)". The evidence is climb batch 44b's gate, not the run on `4445d848b`'s code. Q4. Meaning: changed; the gate runs the demos (`gate/summary.txt:202`).
- **C44, F-294.** "so the text is to state that exception to the rule's 'same header' (R-844)" is "an exception to the rule's 'same header' that the text does not state (R-844)". The handle of fork A1 is cut. Meaning: unchanged; a plan is said as what stands.
- **C50, F-334.** Cut: the comparison with the replaced sort, and its crash (R-929). Meaning: unchanged.
- **C53, F-345.** Cut: "The departures are rows: ...". The ten numbers are in the history's note. Meaning: unchanged.
- **C56, F-354.** Rewritten in the order of the form, from 11,193 characters. It gives the claims, how each name and order is fixed, the choices, the limits and the evidence. The three hash modes stand at the claim's head. Cut: the closed rows behind the orders, the trial at `6c7b36080f` but for its stamped classes, the count of 887, and the reading of R-996. Kept as evidence: the comparison of `6445e57a9b` and the whole one of `5b42143876`. Meaning: narrowed in the fix round. The stamped classes leave the opening, since one program shows them.
- **C59 and C175, F-366.** Old third departure: "and under walk two numerals do not reach ... (R-1558)". New: "and on both paths two numerals do not reach a declaration of one pair parameter, or of two parameters, beside one of a single parameter of type `Any`: `g(1, 2)` runs `g(p: Any)` beside `g(p: (NN32, NN32))`, without an error (R-1558, under walk; R-1705, compiled)". "the curator reviewed it as landed and let it stand" is "a worker's choice, which the curator let stand". Meaning: changed for the third departure, its ground R-1705 and `reviews/batch-44b-review.md`, section 4.
- **C74 and C177, F-443.** For "gives another value" the entry named R-1464. New: "A compiled call gives another value, without an error, where it runs a less specific or a replaced declaration. It runs: ...", with R-1464, R-1726, R-1729, R-1740 and R-1741, each with its kind. Q2: a worker does not take such a value for a new defect. Added: "A compiled call also runs a subtrait's generic dotted method outside its narrower bound, without an error, where walk stops with one (R-1688)." By the row walk stops there, so the opening ends "where walk does not", which covers it. The rehearsal's story is cut. Its finding stays, "The walls that only a tree switched onto the one library shows stand one behind another, so a fix of one can expose another behind it.", since P-33 gives it as its reason and cites F-443. Meaning: five rows added; the rest unchanged.
- **C76, F-449.** Cut: the two sentences on `V16bTransposeOp3Api`, and their Detail. Meaning: changed in the fix round, which corrects the evidence ("Not in owed.md").
- **C92, F-522.** "since" and "now" are gone, and "Measured once, on `b8fccfd90d`." bounds the counts (Q3). Cut: the estimate of the move's rungs, the grep of prelude-only spellings, and `XXXShiftDeclRungI`. The three failures of step 7's programs are said as the measurement's. Meaning: unchanged; the count is bounded.
- **C100, F-562.** The cause at R-1700 is cut, and "which verdict is right is the curator's to decide" stands beside the row. Meaning: unchanged.
- **C115, F-583 merged into F-630.** Added to F-630: "A compile of a program with one numeral, against the prelude, read five `.tfi` files and no `.tfs`; the facts of `CompilerBuiltin`, ..., have 132,428 bytes and its tree 8,216,492 (observed on `bcaa53be28`, ...)." Q4. The choice "looking for a small program's compile time in the read of the library's tree" joins the entry's own. Q2. "today" is cut. Meaning: unchanged.
- **C118, F-586.** Old opening: three mechanisms. New: "The compiled checker answers a repeated question on types once, and skips a comparison whose answer the outlines of the two types give." The three stand in the body. The figures without the answers, and the count stage's two times, are cut. Meaning: unchanged.
- **C126, F-596.** The opening keeps its first claim. The other two are the body's first sentence. Meaning: unchanged.
- **C127, F-597.** The sentence on the order of the runs is: "For `=` it needs its own `=` alone: that one serves each type that converts into it (F-324; ...), which was not run for `ZZ128`. Beside a number of any other type, the library's general `=` answers by `SEQV` (F-622)." Q2: which `=` to declare. Meaning: the history is cut and the case of any other number added, from F-622.
- **C131, F-606.** Added after "misses a `var` field's": "(read in the code, and no run shows it)". Q4. Meaning: unchanged.
- **C138, F-620 merged into F-444.** F-444 stands as it is. The count of classes goes to the history, one of the two places that `owed.md` allows: it sized a repair that has landed, over a library that is gone. Meaning: unchanged.
- **C141, F-623.** The entry opens with what the gap means for a build, and points to R-1680 for the gap. The time of a clean build is cut. Meaning: unchanged.
- **C142, F-624.** Cut: "The count was 82 while ...". Meaning: unchanged.
- **C143, F-625.** The sentence on the team's converter is a pointer to R-375. Meaning: unchanged.
- **C151, F-633.** The two missing reads are: "The tests need not show a place that is missing: a comparison over 2,796 test programs did not show two, since no program wrote two calls that differed only there." Q2: how to check a new read. Meaning: unchanged.
- **C152, F-634.** Cut: each time before the change, and what is left to gain. "before the repairs that F-633 names" is "before the repairs of the rung that landed them", since F-633 names them no longer. Meaning: unchanged.
- **C162, F-644.** The opening keeps what the two libraries share. Each library's rule is in the body. Meaning: unchanged.

## FACTS made false or stale

- **C174, F-131.** Old: "two number types compare at the narrowest type that both convert into (F-324)". New: "Two number types compare at the narrowest type that both convert into, and where no type takes both, as an `RR64` beside a `ZZ64`, by their exact values (F-622)." Q2: no conversion before `=`. Meaning: changed, by F-622.
- **C176, F-390.** Old: "A call reaches the declaration by the specification's expansion rule". New: the same, "but not always between two varargs functions: where both take a call at a number of arguments that is no declaration's own number of parameters, the less specific one runs without an error, or the call dies (R-1726)". Added: "An object's own `m(x: ZZ32)` beside an inherited `m(xs: ZZ32...)` compiles, and its class fails verification (R-1724)." Q2, both. Meaning: changed, by the two rows.
- **C178, F-589.** Added: "and the property `fortress.disable.contravariance` is in no name either, though it changes the code that a compile writes (`compiler/OverloadSet.java`, `makeTypeStructure`), so a jar made with one setting serves the other". Q2. It is under "Limits, read in the code": read at `OverloadSet.java:1345` and in `Shell.settings`, which does not name it. Meaning: a limit added.
- **C179, F-602.** The limit of the five sites is gone. New: "One function beside the table, `Naming.integerDefault`, decides an integer numeral's default type from it: the first of `ZZ32`, `ZZ64` and `ZZ` that holds the value. Walk, the checker and the code generator call it (...)." Q2: where to change the default. In the fix round two more limits go, and their two sites join the table's readers. Meaning: changed, read at `Naming.java:1376` and its five callers, at `FZZ.java:53-69` and at `TypeWellFormedChecker.scala:247-254`.
- **C180, F-610.** "Under walk and in the compiled checker" is "On both paths", and the test runs "under walk, and compiled against the one library by the gate's step 7". The limit is gone whole. `owed.md` keeps R-1277 as the limit. I depart from it: the row is of `LSHIFT` and `RSHIFT` at an `NN64`, and the same test runs `h1 <<< 63` for an `NN64` `h1` on both paths (`NativeHelperShiftPowerWalk.fss:512`). Meaning: changed.
- **C181, F-129.** Old: "The classes that this design loads, their bytes and its loop costs are not measured." New: "The classes that an array's new length loads are measured (F-624); the classes' bytes and the design's loop costs are not." Q3. Meaning: changed, by F-624.
- **C182, F-181.** Added: "Where a trait's or object's own clause introduces the variable, two calls in its body fail: one whose static argument is the variable links and dies at load (R-1743), and one of a generic method that only a trait at that variable declares is refused (R-1742)." Q2. Meaning: two limits added.
- **C184, F-280.** Old: "by the general `=`, `a SEQV b`, by identity for a reference object (R-807)". New: "by the general `=`: by `SEQV`, so by identity for a reference object (R-807), save two numbers of the library's types, which it compares by value (F-622)". Q2. Meaning: changed, by F-622.
- **C185, F-339.** Added: "Limits: both paths refuse at a `QQ` a quotient with a radix point that the fold writes as `p.0 / d`, as `q: QQ = 1.0/3.0` (R-1699)." and "it converts no whole quotient at an integer type, so it refuses `n: ZZ64 = 14/2`, which walk binds (R-1737)". Q2, both. Meaning: two limits added.
- **C186, F-473.** Added: "A reference that writes its static arguments to a name of several generic functions passes the checker, and dies where it is passed at a parameter of an arrow type (R-1717)." Q2. Meaning: a limit added.
- **C187, F-151.** "Gated under walk by" is "Gated by `tests/ArrayElementAlgebra.fss`, under walk, and compiled against the one library by the gate's step 7". Q4. Meaning: the evidence is wider.
- **C188, F-158.** Added: "Limit: compiled against the one library, `fill` on an immutable array of a static size dies (R-1720)." Q2. Meaning: a limit added.

## POSITIONS

For each entry here the decision, its reach and its requirement are the same before and after, in the words given.

- **C164, P-39.** "A batch is a set of tasks, ... Its gate runs the gate's steps on their merged tree" is "The gate of a batch runs the gate's steps on the merged tree of the batch's rungs". "the gate of `fortress-repo`'s gate part has no such step" is cut in the fix round, as false of the tree ("Not in owed.md"). The gloss of the manifest is cut. Decision: every batch's gate measures the checker count, and its total never turns the gate red. Reach: every batch's gate; the distance, until the switch-over lands. Requirement: a rise is reported, and only the faults that F-53 names turn the stage red.
- **C165, P-79.** Added: "F-283 holds how the 52 run under walk." Q1. "So the demos known to fail today are to be respelled" is "A demo that is known to fail is respelled". The two facts of F-283 are cut. Decision: every team demo is kept running. Reach: the programs in `ProjectFortress/demos/`. Requirement: the batch that breaks a demo rewrites it where the way is known.
- **C167, P-165.** "its form is the default of a fork on his review list: the norm at each" is "how it does so is a worker's choice: it is declared at each". Added in the fix round: "Between two of the library's numbers `=` gives one answer on both paths all the same, since both compare them by value (P-209)." Q3: without it the exception reads as one for `=` too. Decision: `asFloat` and its `=` leave `Number`; each number type declares its own `=` and `asRR64`. Reach: the twelve number types. Requirement: the vector norm takes a bound that promises a float.
- **C171, P-209.** The last two sentences change places. Decision: both paths give the same answer. Reach: every program that both paths run, but for walk's conversion of a number typed `Any` or `Number`. Requirement: a difference that a change leaves is repaired.
- **C172, P-210.** "if its author's later code took its place" is "whose place its author's later code took". Ground: `reviews/unused-files-harvest-2026-12-23.md`, "Section 1 finds that it did". Decision: a piece of the team's is not deleted because it is unfinished or unused. Reach: the team's code. Requirement: each piece is studied first; the two files may go.
- **C173, P-211.** The clause "go now that the caches can" stands as it was. Added after it: "By the coordinator's reading, not the curator's word, the build's own step of this kind goes once `fortress run` checks what it runs (F-100, the folders that the build deletes)." Q2: a worker does not take the step out now. Decision: no step rests on a clean build in place of the incremental one. Reach: the disk caches, the build file and the gate. Requirement: a wrong kept result is repaired in the caches or the compiler, and the steps that empty a folder go. All three are the same before and after; the added sentence is marked as the coordinator's.
- **C190, P-46: cut only.** Cut: "Both paths depart beside a typed value (R-1628)." and "R-537: the compiled dispatch between two generic declarations of one name with different bounds." F-174 lists R-537 by its present claim. Decision: a conversion never changes which declaration runs when one already fits, except a numeral's own. Reach: every call. Requirement: the choice is made on declared types, then the instance by promotion.
- **C191, P-49: cut only.** Cut: "; the checker departs, and reads the numeral at its default there (R-1628)". Decision: the checker tries a call first by subtyping, without the expected type. Reach: the compiled checker. Requirement: coercion of the arguments only when that attempt is not kept.
- **C192, P-173.** Added after point 1: "A value counts as beside a numeral only where the declaration takes both at one type, so `10^n` for a `ZZ64` `n` stays a `ZZ32`, since a power takes an exponent of any integer type (F-599)." It is the curator's answer to item 715. His words and their time are in the history's note, since an entry holds no date. Decision: a numeral gets its type from where it stands. Reach: before, a value "beside" was not bounded; after, it is, by his answer. Requirement: unchanged. Cut in the fix round: "the arguments of a varargs parameter of such a type stand each by itself", a choice of climb batch 44, which F-599 now marks as a worker's.

## The gap ledger

- **C199, row 1079.** Old claim: "`array1[\RR64,n\]` makes the `Array1` classes of all eight number types at each new size `n` ...: 269 classes made for the arrays page's `Dot`, 153 for `Arr`". New: "compiled, the first array of each new size makes its classes anew, since a size is part of an instance class's name: `array[\RR64\](k)` loads 39 classes, about 40 ms, at each new length `k`". The reproducer is the probe that counted them. "Its time is not measured" is gone. The status and the class stand. Meaning: changed, by `rung-loader-first-error-array-witness/REPORT.md`, section 3.

## The fix round

### The failures of `check.md` in my homes

Each is fixed as `check.md` corrects it. The meaning is unchanged where nothing is said.

- **C32, F-229.** The plain `RR64` factory's sentence has its bounds again: from generic code, in a probe outside the library with an array trait of its own.
- **C56, F-354.** The stamped classes are "observed once, on the build of `b8fccfd90d`, at class-file version 50 (the tree writes 69 since, F-521)". The claim leaves the opening and stands beside its evidence, for the one program compared.
- **C59, F-366.** The opening names no entry; F-599 stands in the body.
- **C74 and C177, F-443.** R-1726, R-1729 and R-1740 have their conditions, R-1729 is observed against the prelude, and the opening covers R-1688. Meaning: narrowed to the rows.
- **C92, F-522.** The cascade is told in the past tense, with R-1299, and the operators are those "that the prelude had".
- **C115 and C148, F-630.** The opening is its first claim.
- **C130, F-603; C149, F-631; C155, F-637; C156, F-638; C157, F-639; C158, F-640; C161, F-643.** Each opening is cut to its main claim. What left it is in the body: moved there for F-631, F-637, F-638, F-639 and F-643, and already there for F-603 and F-640. F-637's refusal now has its limit: the compiled checker refuses only where the trait is of the object's component.
- **C173, P-211; C192, P-173 and F-599.** Above, under "POSITIONS". F-599's added words are "a worker's choice, which the curator has not decided". Q2.
- **C179, F-602 and F-118.** F-602's two false limits are cut, and their sites join the readers. F-118: "by exact bit length" is "by its value (F-602, the one function for a numeral's default type)". Meaning: changed, by the code since `82a6177fb4`.

`mech-1.md` has no failed check. Its opening with a number was F-366's.

### The passages of `cold-read.md`

Reworded, meaning unchanged unless said:

- **F-589:** the unit, the root apis, the link, and the one check that reads content.
- **F-36:** the opening says what the function's answer is for, the schema that names a generic method. Read in `FnNameInfo.normalizedSchema`.
- **F-71:** the pair that holds an `if`; "such an immutable variable".
- **F-97:** what the 562 compiles are, from the gate's summary (528 listed, 17 tried under both libraries); that no test holds R-1482's program.
- **F-133:** one name for each library; which ranges the clause on the bounds is about; the "full" sequential range.
- **F-147:** equal parameter types are no override; a setter's return type; the expansions.
- **F-173:** the numeral that settles the choice, with the specification's example; what R-705 is; R-1700 is a defect, and the open question is the verdict. F-562 says the same.
- **F-174:** which old sentence; that the specification states P-45 but for the positional restriction.
- **F-229:** what P-85 leaves open about a factory's return.
- **F-237:** one type node against two equal ones.
- **F-255:** "provider", "reading" and "read as extended" are gone; the set of constraints is said as `checkProvider` builds it.
- **F-283:** `trips.fss` is the one demo on record for the compiled path. P-79's pointer says "under walk".
- **F-294:** the refusal that accords with the specification; "stays".
- **F-334:** why 32, by the rung's report, section 1.
- **F-345:** the four numbers, and what the string literals' part says (P-174, P-171).
- **F-354:** the fresh types, forwarders, bridges, finders and closure tables; the shared dispatch method; the two overrides.
- **F-366:** what "strictly below" is below; the separate parameters; which library the values beside a number hold for; where the report is named.
- **F-443:** what two names at run time do (R-995); the walls.
- **F-449:** the evidence for the import; see "Not in owed.md".
- **F-522:** the count. The 911 failures are of 552 programs: 440 pass outside the cascade, which are the 740 failures, and 112 fail again with 171; the other tracks have 67.
- **F-586, F-596, F-597, F-623, F-630, F-633, F-634, F-644:** the passages quoted there. F-596's "at most" was too narrow: an empty store has the apis checked too. F-623 says that the 19 files are in the tree again (`54323c51ee`).
- **F-390, F-602, F-129, F-181, F-280, F-339, F-473, F-151, F-158:** the passages quoted there. F-129 says that a loop bounded by a size was compared only on the two designs that were not built. F-473 points to the workaround in its three rows.
- **P-39, P-79, P-165, P-173, P-210:** the passages that read two ways. What each decides, where it applies and what it requires stay the same. In P-173 the Detail no longer gives the definition of a pair as the review's, since the curator chose it in his answer to item 715.

Left, each with its reason:

- **F-589's opening, "only looks":** it is the main claim, and the body names the one check that reads content.
- **F-354, the choices hard to find in the middle:** the form of an entry gives their place.
- **F-522, "the class 26/53 without it":** the mapping, programs and tests, stands before the list.
- **F-240, "the last landed gate":** the commit stage's sentence.
- **P-39, the other two faults:** F-53 holds them.
- **P-165, "fork N7", "P-160" and "the later word":** pointers to the record in the entry's reasons, which no change names. A reader decides the same without following them.
- **P-173, "an expression of a numeral type" and `f = 0.1` in the present tense:** P-174 holds where such an expression stands. The second is true of the tree since `82a6177fb4` (F-599); the skill's sentence against it is false, and is below.
- **P-209, the quoted words:** they are the decision's own, and the sentence before them gives the meaning.
- **P-211 beside F-623's `ant clean`:** F-623 now calls the kept class files a defect of the build, which P-211 asks to repair. The step stands until then as R-1680's workaround.

## Not in owed.md

- **F-449, a correction of its evidence.** The entry gave the run of `C6Ctx.fss` at `8d7128af67` as the evidence that `compile` leaves an import uncompiled, and bounded that claim to the prelude. The report that it cites (`compile-ladder/plan-42/probes/c6-mechanism/REPORT.md`, "10. For the record") shows another thing: a compile that wrote no jar where the program's own jar was deleted. The other report (`compile-ladder/plan-39/probes/owed-rows/REPORT.md`, section 1) shows the import's case, against both libraries. The run and its Detail are cut, and the bound is "against the prelude and against the one library".
- **P-39, a clause false of the tree.** "a gate outside a batch has no such step" is cut. `explorations/coordinator/tools/gate-beside.sh`, which every gate starts, runs the count and the distance stage. This is a cut by the curator's rule of 2026-10-31, for the landing report: old words "; the gate of `fortress-repo`'s gate part has no such step", new words none.
- **P-173, the Detail's words on the review.** Old: "whose definition of a pair and order of the declarations are the review's, not the curator's". New: "whose order of the declarations is the review's, not the curator's". Ground: his answer to item 715, option 2, "A value that the function takes as the same type".

## For the skill writer

- `.claude/skills/fortress-repo/SKILL.md:137`: "but both paths answer `false` (R-1628)", of `x = 0.1` for `x: RR32 = 0.1`; false by F-599, and the cold reader met it against P-173. `owed.md` has it as C266, and the same defect in `references/revival-changes.md:95` as C287.

`references/sources.md:47`, `:58` and `:1693` name F-17; `owed.md` gives them to the routing writer.

## Terms

- batch, rung, manifest: P-39 uses them, and P-79 the first two. The `coordinator` skill defines them, and `fortress-repo` does not.
- the library order: F-449.
- the onelibrary track, step 7: F-97, F-522.
- a wall, of the switch-over: F-443.
- the count stage, the distance stage: F-240, F-334, F-596.
- to open a value, for which the worker skill says "fresh type" or "fresh size": F-129, F-181, F-354, F-443, F-586, F-633.
- the kind environment: F-586.
- to build a decision, for "implement": F-133, F-158, F-173, F-366 and others.

## Decisions not taken

- F-522 could go whole: the move that its counts sized has landed. The alternatives are the bounded measurement, as written, or a removal with its text in the history. `owed.md` asks for the first.

## Questions for the curator

None. The order of P-211's last step, the build's own emptying of the caches folders, is the coordinator's and is marked so in the entry; PLAN's "The disk caches", (2), holds it, and `check.md` (C173) finds that it needs no queue item.
