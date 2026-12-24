<!-- The record-landing workflow's check of climb batch 42's run 1, round 1 (base cc98657cc4, landing a2c2e06c74, worktree at bde02a523): for each change of owed.md and each line of the two writers' "Not in owed.md", pass, or each failure with its class, its passage, the source that shows it and its correction; then each line of mech-1.md that fails or asks a look, with its cause and its change. -->

# The check of climb batch 42's landing, round 1

Read: `owed.md`; `record.apply`, `rows.rewrite`, `cut-only.txt`; both reports; `mech-1.md`; `git diff bde02a523 -- explorations/ ':!explorations/coordinator/PLAN-history.md'` with the entries word-diffed one by one against `bde02a523`; PLAN-history's gained section for the landed form and the summary lines only; the entries and rows by `facts-extract.sh` from the worktree. "Added" in a pass names each sentence that the round added to an entry and the question of "What an entry is" ("The pass", step 5) that keeps it.

Totals: 186 blocks (180 changes, 3 lines of the entries writer's "Not in owed.md", 3 of the routing writer's); 175 pass, 11 fail, with 15 failures: coverage 2, fidelity 8, form 2, subject 1, direction 2, routing 0.

## The pass on each entry that the batch added or changed

**C1** (F-53): pass. Unchanged by the round; the commit stage's figures ('#total 0', '#crash none') stand; one subject; it names a tool (`tools/checker-count/run.sh`), no skill; no account of an earlier gate.

**C2** (F-119): pass. Unchanged; one subject; pointers with their words; no skill, plan or status.

**C3** (F-133 split; F-560 new): two failures. The split is done: F-133's line in `record.apply` drops the `case` claim, F-560's line holds it, and `facts-extract.sh 'F-133+'` lists no entry that points to F-133. Added in F-560: its opening (the moved claim, question 2) and its evidence sentence (question 4).
- direction: F-560's body, "There the checker compares by `=`, where the specification gives ∈ (R-480). Over the compiler library, the checker picks ∈.", restates R-480's cause and its notes ("it picks `=` ... where the specification gives ∈"; "the compiler's world picks ∈ for the type variable", `ledger:480`), where the row's number and a few words do; the opening already bounds the claim to the one library. Correction: the two sentences go, and the body reads "Its cause and its repair are R-480's.", then the evidence.
- form: "Evidence: observed in probes of a rung's skeptic, and read in the checker's code (R-480)" names no code state for a one-time observation; R-480 gives them (climb batch 7R rung J's skeptic; `SkCaseGuards*.fss`, gone; the rule read at `5657631793`), and F-560's own provenance names the probes. Correction: "Evidence: observed once in climb batch 7R rung J's skeptic's probes (`SkCaseGuards*.fss`, gone), and the checker's rule read in the code at `5657631793` (R-480); no test gates it."

**C4** (F-140): pass. Unchanged; the loader's refusal stated with `Naming.refusedInstance` and `NatArithBeyondRun`; it builds P-40 with its subject; one subject; no row restated.

**C5** (F-146): pass. Unchanged; its loader sentence is a pointer to F-140 with its words; it builds P-55 with its subject; the worker's choice marked with its report section.

**C6** (F-181): pass. The opening ends at "in its own header."; added, moved word for word from the opening: "It emits nothing for the clause but a trait's or object's size conditions, which it writes into the template's translation data for the class loader (`NamingCzar.addSizeConditions`)." (question 2). Meaning unchanged.

**C7** (F-182): pass. "A type alias no longer reaches the index builder in a component: it expands before (F-549)." became "In a component, a type alias expands before the index builder (F-549, the expansion of type aliases)."; the history word is gone and the sentence is a pointer with its words (question 1).

**C8** (F-222): pass. "what a negative exponent does there no run shows since that change." became "no run with that refusal in the loader shows what a negative exponent does there."; the undefined handle is gone, its referent the loader's refusal of the clause before (F-140); a limit, question 2.

**C9** (F-240): pass. Unchanged; 90 s and 172 s from the commit stage; its Detail is a report section, not an account of a gate.

**C10** (F-264): pass. Unchanged; one subject; the case seen only in review marked so.

**C11** (F-333): pass. Unchanged; the worker's choice marked; the probe's patch named as a probe's.

**C12** (F-347): pass. "(...; F-554)." became "(...), since at class-file version 69 a `static final` field is written only in `<clinit>` (F-521, the class-file version)."; added clause: question 2, why the value goes through `numeral$early$N`, a pointer with its words, true against F-521's "From class-file version 53 the JVM refuses a write of a `static final` field outside `<clinit>`".

**C13** (F-354): pass for what it asked. "Two exceptions measured earlier are fixed." is cut; the task class's name is now a pointer, "(R-1488; ...; the class's name, F-557)" (question 1); "those of F-521" became "those of F-536", which now names the seven. The wider cut beside it fails: see the entries writer's "Not in owed.md", F-354.

**C14** (F-356): pass. Unchanged; measured once, its commands named; the library reading marked "by reading".

**C15** (F-373): pass. Unchanged; pointers to F-470, F-401 and F-468 with their words; tests named.

**C16** (F-386): pass. The sentence that restated F-553 became "A getter's or a setter's call compiles as every dotted call does (F-553, a getter read and a setter assignment as dotted calls)." (question 1). Meaning unchanged: F-553 holds "also for the owner among an intersection's conjuncts".

**C17** (F-406 split into F-553; F-377 repointed): pass. `record.apply` holds F-406's and F-553's new lines and F-377's; F-406's opening no longer says "a setter's call, at the field's type"; `facts-extract.sh 'F-406+'` lists no entry that points to F-406; PLAN.md:121's "(`08860c527f`; F-406)" is R-815's, a functional method on a comprised object, which stays in F-406. F-377 now reads "(F-553, the setter's call)".

**C18** (F-435): two failures. Added: "an extending object reads a generic trait's two generic functional methods on their declared domains, and dispatches among them." and "An object's generic method that widens an inherited generic method's bound without `override` is refused at load." (question 2 each; F-26 points here for the first); the three tests and the second Detail (question 4). The bound-widening sentence and the tests pass.
- fidelity: the restored sentence drops the base's condition. Base (entries.md, F-435 at `cc98657cc`): "so a nested pair of a generic trait's generic functional methods is read on its declared domains in an extending object, which dispatches among them"; its test is the nested case (`tests/GenericTraitFunctionalMethodsNestedWalk.fss`: `which[\U extends Round\]` inside `which[\T extends Shape\]`), and F-26 chooses on declared domains only "where exactly one lies inside the other". The new "two generic functional methods" claims it of any pair.
- subject: "and dispatches among them" answers which declaration runs at a call, F-26's question (its opening: "the call chooses between them on their declared domains where exactly one lies inside the other"; it states "and chooses among them the inner first"); F-435's opening is the load check.
- Correction for both: "... and such a pair is read so too: an extending object reads a nested pair of a generic trait's generic functional methods on their declared domains (its choice among them at a call, F-26)."

**C19** (F-446): pass. Unchanged; R-1313's limit agrees with its note.

**C20** to **C23** (F-451, F-456, F-479, F-482): pass. Unchanged; one subject each; F-456's read-in-code defect marked so.

**C24** (F-483): pass. The restated limit is gone; the merged claim is said once (C49). The order of the merged body fails under C49.

**C25** to **C27** (F-490, F-492, F-493): pass. Unchanged; limits by row.

**C28** (F-502): pass. The opening's "does not run on today's class files" became "failed on the one class of version 50 that it was run on"; the evidence names "one class written at class-file version 50, before every compiled class rose to 69 (F-521)" (question 4). It says no more than its one run.

**C29** to **C32** (F-503, F-507, F-512, F-516): pass. Unchanged; F-507's names agree with F-557.

**C33** (F-521, its base measurements to the history): one failure. The new opening and body pass (see C48).
- fidelity: the search before a removal (record.md, "The pass", step 3) missed one citer. F-521 no longer states the seven number classes that fell back at version 50 (moved to its history and named in F-536), yet P-199 still points to F-521 for that claim: "seven of the one library's number classes loaded only so (F-521, R-1477)". The entries writer repointed F-354 and F-536 for the seven but not P-199 (`facts-extract.sh 'F-521+'`: pointed to by P-199). Correction: P-199's "(F-521, R-1477)" becomes "(F-536, R-1477)", a pointer only, no word of the decision changed.

**C34** (F-523): pass. Unchanged; the question marked the curator's to decide (R-1478).

**C35** (F-525): pass. Opening "**The native wrappers are written at class-file version 69, not 50: ...**" became "**A native wrapper takes the class-file version of its helper class: ...**"; the body's "now 69" and "too" became "So on JDK 25 the wrappers in `nativewrapper_cache/` are at 69, as the other compiled classes are" (question 2). Meaning unchanged.

**C36** (F-532): pass. "(generated, version 50 then, 69 since climb batch 42's rung F)" became "(generated)"; the limits keep "the stamped classes left at 50, the version of the measurement" and "now written at 69".

**C37** (F-536): pass. "today's resolver answers ..." became "at the measured code, the resolver answered every other join by loading, and fell back ..."; added: "The landed registry loads no class (F-521, the class-file version and its registry)." (question 3: a reader would take the measured resolver for today's). The contradiction is gone; the measurement stays bounded to `7462ce4ef5`.

**C38** (F-537): pass. The restated limit became "A registry built on it landed as the compiled path's one answer to a join (P-200), without those fixed rules (F-521, the class-file version and its registry)." (question 2).

**C39** (F-539 merged into F-521): pass. `record.apply` holds `merge F-539 into F-521` and F-521's new line; the rounds and their counts are in F-539's history; no live text cites F-539.

**C40** (F-540 merged into F-521): pass. F-521 now holds "From class-file version 53 the JVM refuses a write of a `static final` field outside `<clinit>`, where at 51 and 52 the same classes load; so each numeral place's field is written in `<clinit>` alone (F-347, a numeral place's one value)." (question 2), with its evidence ("observed in the frames probe's runs at `059a990bb5` on JDK 25.0.5.1, on two compiled tests at 51, 52 and 53 and two library tests at 53") and its Detail; the false clause "which the code generator's numeral places make" is gone.

**C41** (F-547): one failure. The second claim left the opening; added: "it also refuses an instance whose size is outside its kind (F-140, the range of a size)." (question 1); "(the curator's to decide)" after the clauses of items 682 and 683, on the `java.lang.Error` (item 701) and on "the overloading check reads no condition" (item 685), the words that say whose choice each is. Items 682, 683 and 701 name F-547 in their homes (C127 to C129).
- coverage (the sort's): item 685, whose question is whether Step 4, conditions in overloading, waits, now owns a choice that F-547 marks "the curator's to decide", and its Home ("`reviews/size-conditions-design-2026-12-18.md`, ...; POSITIONS P-55; R-767; PLAN, 'Off the path, parked'") does not name F-547; "If the choice is consequential, its review-queue item names that entry" and "The pass", step 4. `owed.md` lists no change for it. Correction: the routing writer adds F-547 to item 685's Home.

**C42** (F-548): pass. New; one subject; what a later writer must keep stated; tests named.

**C43** (F-549): pass for its own change. The limit's "'U is undefined.'" became "refused as undefined (R-1537)", the row alone holding the message. The merge's sentence fails under C46.

**C44** (F-550): pass. New; one subject; R-1536 and R-841 by their symptoms; tests named.

**C45** (F-551): pass. New; it builds P-197 with its subject; test named.

**C46** (F-552 merged into F-549): one failure. `record.apply` holds `merge F-552 into F-549`; added: "The checker's trait table, which looks a trait up by name across the unit and every api, skips an api's alias (`TraitTable.findDeclared`, `scala_src/typechecker/TraitTable.scala`; `one_library_tests/ExportTypeAliasSame`)." (question 2).
- fidelity: the added sentence and F-549's "The choice a later worker would get wrong: looking for alias handling in the checker or the code generator, where none is reached" now contradict each other: the trait table's skip is alias handling in the checker that a gated test reaches (F-552 at AT: "without the skip an api that keeps an alias stops the checker with 'ClassCastException ...'"). Correction: "looking for alias expansion in the checker or the code generator, where none is reached:".

**C47** (F-553): pass. Cut: "where the base's checker accepted the setter's and its code generator stopped," (history). Added: "The code generator passes a setter's value at the arrow's domain, also on a receiver typed by a type variable whose bounds hold the setter, cast below self's trait where it has self's type (F-377, the casts of `self`): so `c.t := High`, and `s.r := self` at a type that a `comprises` clause lists, compile and run." (question 2; within the opening's "the code generator calls the declaration that it chose") and the test `VarFieldAssignedSubtypeRun` (question 4).

**C48** (F-554 merged into F-521): pass. F-521's opening is F-554's; added from F-554: the version constant, the one answer to a join and the frames at a jar's close (question 2), "The native wrappers take the version of the class that they wrap (F-525)." (question 1), the limits with the pointer to F-537, the choice a later worker would get wrong (question 2), "The change names no library code and gives every program the same effect." ("The pass", step 3), the evidence with its code state, "observed at `059a990bb5` plus the patch, ... on JDK 25.0.5.1", and the Detail (question 4). F-554's numeral-place sentence became F-347's pointer. No live text cites F-554; P-199, INDEX and the skill keep F-521's number. One subject: the version and the frames that it needs.

**C49** (F-555 merged into F-483): one failure. `record.apply` holds `merge F-555 into F-483`; F-555's claims, its limits, its test and its two Detail sections are in F-483 (questions 2 and 4), the restated limit said once.
- form: the merge puts "A later worker would otherwise read the count of parameters as excluding a pair whose type parameter can hold the other's arguments." before "Limits:", where "What an entry is" orders the body "further claims; limits ...; how it works; what it means for the work ..."; F-555 had it after its limits. Correction: move that sentence after the limits' last clause, "and the Meet Rule's third declarations are read as written.", before "Evidence:".

**C50** (F-556): pass. Cut as history and status: "before the change walk also took `coerce_Box(...)` ..." (R-1500's notes hold it), "A tree whose caches were filled before the change ..." and both "compiled through the gate's step 7 once it joins".

**C51** (F-557): pass. The perf probes' JFR scripts cut; PLAN.md:138 holds them, word for word ("the scripts count a task's frames by `\$task\d+` ... so such a copy matches `\$task@?\d+`").

**C52** (F-558): pass. ", which the base ran" cut.

**C53** (F-559): pass. "Walk, at load, the refusal programs of `ProjectFortress/tests/`." cut; the limits give the scope. "such a family's pairs take names of their own" is a rule of work that no skill states (`tests-writing.md` holds no such words), so it stays by "What an entry is" and is listed for the skill writer.

**C54** (P-102, cut only): pass. Before: "... test first is a pragmatic practice, not a dogmatic religion. The `fortress-repo` skill's `references/tests-writing.md` says how to write the test." After: "... test first is a pragmatic practice, not a dogmatic religion." Decided: test first where a Fortress program can observe the goal, no test made up where none can; applies: work on source code in the original tree; requires: the test written or found, its failure stated and seen, the change, the pass seen, the test kept, the gate's three runs at landing. The same before and after; `words-subset.py` finds 0 added words.

## Entries and rows that the landing made false

**C55** (P-197, cut only): pass. Before: "... the curator takes the Working Draft's section. Today both paths refuse an alias at the index builder (R-18). In his words: ..." and "..., such as `ℤ8` for `ZZ8` (P-196); today both paths refuse `x: ℤ32 = 3`, 'ℤ32 is undefined'. Why: ...". After: "... the curator takes the Working Draft's section. In his words: ..." and "..., such as `ℤ8` for `ZZ8` (P-196). Why: ...". Decided (aliases built as the Working Draft defines them, with P-196's weighing), where (both paths, the one library's double-struck aliases) and what it requires (the specification's alias rules; each number type's double-struck alias declared) are the same; the cut is the fewest words of his rule of 2026-10-31.

**C56** (P-199): pass. Before: "Today the code generator and the class loader write version 50, ...; seven of the one library's number classes load only so (F-521, R-1477), and the frames fix ... removes all seven (F-536)." and "which a numeral place's field gets today". After: "The code generator and the class loader wrote version 50, ...; seven ... loaded only so (F-521, R-1477), and the frames fix ... removed all seven (F-536)." and "which a numeral place's field got". Decided, "every class that it makes at class-file version 69, JDK 25's, once the frames fix has removed the verifier's fall-backs", where and what it requires (P-176's one value per place holds) are the same; four verbs and "Today" changed, the fewest words. Its pointer "(F-521, R-1477)" fails under C33.

**C57** (P-200): pass. Before: "Today the class writer answers ... and keeps the loading ..., which at run loads ... reads ... and still falls back ...". After: "The class writer answered ... and kept ..., which at run loaded ... read ... and still fell back ...". Decided ("one registry answers every question of two classes' common supertype, in place of ASM's loading"), where (the class writers and the loader pass) and what it requires are the same.

**C58** (P-151): two failures. Before: "**Only the `where`-clause forms that the team wrote down are built: conditional extension, a function's or a method's condition, and `AnyList`'s `comprises` clause.**" ... "F-181 holds the code generator's half." After: "**Only the `where`-clause forms that the team wrote down, and size conditions, are built: conditional extension, a function's or a method's condition, `AnyList`'s `comprises` clause, and each size condition and equation.**" ... "F-181 holds the code generator's half. F-547 holds the size conditions." Where it applies and the reason ("Why: ...") are the same; what is built changes, at his word of 04:59 UTC on 2026-12-18 ("I guess we should build this", quoted in `reviews/size-conditions-design-2026-12-18.md:283`; `show.py` holds no message of his at that minute, so the quote rests on that note and PLAN-history). [Remark, 2026-12-24: the message exists, `c4ecef4d-68a6-8d8e`, 04:59:59 UTC, and holds the quote. A defect of `show.py`, now repaired, hid it.]
- fidelity: his word built Step 1 only, "each size condition and equation computed exactly wherever its sizes are numerals" (the moved PLAN line, now in PLAN-history), while Steps 2 to 4 wait on item 685 ("Default ...: each step parked at its trigger"). "each size condition and equation" drops that bound and lets a reader take the open conditions, sizes equal by arithmetic and conditions in overloading for his decision. Correction: the title's new item reads "and a size condition or equation where its sizes are numerals".
- fidelity: "F-547 holds the size conditions." is a new sentence, beyond the fewest words that his rule of 2026-10-31 allows (`words-subset.py`: "P-151: adds ... holds, f-547"), and P-151 does not rest on F-547; ", and size conditions," in the title's subject also sets them apart from "the forms that the team wrote down", where the design note's header has the specification's binary words declare them (`where { b > 0 }`). Correction: cut "F-547 holds the size conditions."; the title by the fewest words: "**Only the `where`-clause forms that the team wrote down are built: conditional extension, a function's or a method's condition, `AnyList`'s `comprises` clause, and a size condition or equation where its sizes are numerals.**"; F-547 may say "It builds P-151, the `where` forms built."

**C59** (F-257): two failures. Added: "Two varargs declarations are compared first at their expansions to the fewest arguments that both reach, 'fails because their parameter lists have the same types at their expansions to 0 arguments'." and "An own generic of one parameter whose type is a type parameter, beside a declaration of two or more parameters, is read at its instance at their tuple, 'fails the Return Type Rule'." (question 2: a worker keys a refusal test on walk's words), the three tests and the Detail (question 4). The varargs sentence holds (W1's `REPORT.md`, section 1, item 3).
- fidelity: "Such a pair has a varargs parameter, parameter lists of different lengths, or an error ..." became "Such a pair has parameter lists of different lengths, or an error ...". W1 left a varargs pair to the parameter check: `completeOverloadingCheck` "now compares them first at `l1 - 1` ..., then as before" (item 3), only where both declarations have varargs (rung U's `REPORT.md`, ":198", "its expansion comparison runs only where both declarations have varargs"), and V6, a varargs declaration beside a pair parameter, still gets the team's 'fails because of ambiguity in overlapping rest (...) parameters' ("V6's walk words"; C174's row). The new message is the parameter check's too. Correction: restore "a varargs parameter," in that list.
- fidelity: the tuple-instance sentence drops two conditions of its ground, W1's item 4: "beside a declaration without static parameters of two parameters or more at the generic's instance at their tuple (`:935-954`), where `instanceHolding` finds one ... Where no instance holds the tuple, as for `g[\T extends Object\]`, the domains do not meet." Correction: "An own generic of one parameter whose type is a type parameter, beside a declaration without static parameters of two or more parameters, is read at its instance at their tuple where its bound admits that tuple, 'fails the Return Type Rule'."

**C60** to **C62** (F-294, F-297, F-370): pass. "walk compares no component with its api (R-841)" (F-297: "its apis") became "walk compares no member of a component with its api (R-841), only its type aliases (F-550, the aliases at export)"; the added clause is a pointer with its words (question 1), true against F-550 ("or both paths refuse it, in the desugaring before the checker").

**C63** (row 841): one failure. The claim "walk compares nothing of a component with its exported apis but type aliases, so ..." agrees with F-550 (aliases compared on both paths) and F-297 (the compiled check refuses the row's missing method); the status stays `NEGATIVE-VERIFIED`; read whole, its other sentences ("Walk's check of missing exported names is commented out ... at `733d73574`"; the two runs) agree with F-294 and F-297.
- direction: the row ends "Home: P-12's step." and so names an entry (`facts-extract.sh 'R-841+'`: "points to 1 entry (P-12)"); "A row never cites a FACTS or POSITIONS entry. It states in words each decision that it needs." Correction: "Home: the step after the switch-over at which walk runs the compiled checker on its programs."

**C64** (F-433): pass. "does not read a method's own `where` clause there (R-1313)" became "does not read a method's own trait constraint there, only its size conditions (R-1313)" (question 3), true against R-1313's note and F-446.

## Entries read against what they name, none owed

**C65** to **C79**: pass. Weight none, writer none; each line read against the entries now: F-26 agrees with F-435 once C18's correction keeps "nested"; F-377's pointer moved with C17; F-535's version 51 sentence is a property of the JVM.

## The points landed with their defaults

**C80** to **C85**: pass. PLAN-history's landing section, bullet "The points landed with their defaults, none consequential", names A.reserved.1, Z.reserved.1 (its form item 701), T.reserved.1, E.reserved.1, W1.reserved.1 and W1.reserved.2 as RECORD's "Points to report" gives them, and keeps items 682, 683 and 701 open: "all three open". No default is called his word.

## PLAN

**C86** (PLAN.md:9): pass. 30, 24 and 21 s, 75 s; 0.92, 0.91 and 1.00 for C4, the APL program and C5; compiled 51, 40 and 45 s, 136 s: as `gate/summary.txt:190-201` gives them ('x0.92' MicroGptFlatQuick, 'x0.91' MicroGptAplQuick, 'x1.00' MicroGptQuick).

**C87**: pass. Stays; no step measured.

**C88** (PLAN.md:11): pass. "At the last landed gate, climb batch 42's (`a2c2e06c74`, run 1 of ...)" with F-53; run 2 next.

**C89** (PLAN.md:12): pass. "then, under phase 6, climb batch 42's run 1 (`a2c2e06c74`, 2026-12-18)".

**C90** (PLAN.md:13): pass. Run 2 named; before its launch the base build, the test-first words, the skill writer's changes and item 694; "its Fable read" is the record's ("has a Fable reader check the amendment", `CLIMB-BATCH-42.md:621`); the go's reading marked the coordinator's.

**C91**: pass. Stays, as given (mech-1's LOOK on PLAN.md:82).

**C92** (PLAN.md:87): pass. "R-1093, R-1071 and R-1072"; the R-1440 clause gone.

**C93** (PLAN.md:87): pass. R-1555's clause beside its siblings, settled by `overloading.tex:644-653` and P-180, as the row gives it.

**C94**: pass. Stays (mech-1's LOOK on PLAN.md:88).

**C95** (PLAN.md:88): pass. "R-1313, a dotted generic method's own trait constraint unread at a call".

**C96** to **C98** (PLAN.md:162, 166, 167): pass. Moved word for word, built by `ac1974640d`, `6676e8b210`, `ab29419b13`, `1b3d62b267`, `88376828fb`.

**C99**, **C101**, **C102** (PLAN.md:168, 170, 171): pass. Rewritten to G, W2 with R-1550, and Q with R-1491; old lines in PLAN-history.

**C100**, **C103**, **C104**, **C106**, **C107** (PLAN.md:169, 172, 178, 180, 202): pass. Moved word for word; items 682 and 683 stay open.

**C105** (PLAN.md:179): pass. "Depends on: C, which run 1 landed."

**C108** (PLAN.md:264): pass. The draft named with `481fe14d7a`; his hold kept as his: "nothing changes in the script until he has seen the exact words".

**C109**, **C111**, **C113**, **C115** (PLAN.md:265, 267, 269, 271): pass. Moved, each with its reason in the history section's "Moved" bullet.

**C110**, **C112**, **C114** (PLAN.md:266, 268, 270): pass. Rewritten to their open parts; the go of about 15:1x UTC read "which the coordinator reads as covering the batch's later runs", not as his word.

**C116** (PLAN.md:272): one failure. The rewrite to "The page of skill drafts ..." is right in itself.
- coverage: the edit lost the line break after it, so PLAN.md:273 at `bde02a523`, "- A Fable 5.1 review of the conversation, at his word of about 07:4x UTC on 2026-12-17: ...", an open item that no change lists, now stands glued to the end of PLAN.md:260 ("... promised at 16:03 UTC on 2026-12-15.- A Fable 5.1 review ..."); `plan-moves.py` fails it ("FAIL not in PLAN-history.md word for word: PLAN.md:273"). Correction: restore the line break, so that PLAN.md:273's line stands alone in PLAN, as at `bde02a523`.

**C117** to **C119** (PLAN.md:274, 275, 324): pass. The built clauses cut; R-444 off the open list.

**C120**: pass. PLAN-history: "- **Climb batch 42**, phase 6's first batch, landed 2026-12-18 at `a2c2e06c74`; its review is `reviews/batch-42-review.md`.", the landed form of batch 41's line; "Landed:" with eleven rungs and their commits, 23 rows closed by number, 20 opened, the gate's red program and its repair. PLAN keeps no line of run 1; run 2's line "- **Climb batch 42b**, run 2 ..." is the next planned batch that the routing brief keeps in its phase, not in the landed form.

**C121**: pass.

**C122** (`rungs.csv`): pass. Eleven rows, A, Z and F at 6 and the rest at 4, as RECORD gives them; `a2c2e06c7`, '2026-12-18 23:37:58' as `git log` gives it; the form of batch 41's rows.

## The review queue

**C123** (item 693): pass. Moved to (a) on his "Option 2" (show.py: 2026-12-18T15:12:31Z, "Option 2. Go for planning and launching batch 42"), his word on that item's question, cited with its time; out of "How batches run" (4 to 3).

**C124**: pass. 63 open; the past groups gone; `queue-check.py` passes.

**C125** (item 694): pass. "No default on record" kept; "Needed by" the review's own.

**C126**: pass. Each changed "Needed by" marked "(set by the landing workflow)"; item 692 unchanged.

**C127** to **C129** (items 682, 683, 701): pass. "Landed: on `main` by rung Z ... (`5ef54866ad`; F-547)"; homes gain F-547; 701's cost names `NatArithBeyondRun.test:5-8` and R-675 closed; each default stays the design's or the planner's, "not his", and each item open; each new "Needed by" marked.

**C130** to **C132** (items 37, 420, 101): pass.

## INDEX

**C133**: pass. `check-index.sh` passes.

## Other notes

**C172** (`dispatch-edge-suite-2026-12-17.md:30`): pass. Added: "This order holds across names only: within one name's overload set, walk's own order decides which pair it refuses first (...; F-559)."

**C173** (`:216`): pass. O3's cell names `+` and the `OTIMES` forms as rung U's report, item 6, gives them.

**C174** (`:324`): pass. V6's walk words as rung U's "V6's walk words" gives them.

## For the coordinator

**C134** to **C146**, **C177** to **C179** (skill lines): pass. Writer none; the batch writes no skill text; the entries writer's "For the skill writer" repeats C134, C135 and C143.

**C147** to **C151**: pass. Writer none; F-133's, F-456's, F-503's and F-549's read-in-code defects stay marked in their entries.

**C152** to **C171**, **C175**, **C176**, **C180**: pass. Writer none; the routing report names C152 to C154 for the coordinator and C180 for run 2's amendment.

## The entries writer's "Not in owed.md"

**F-536, the seven classes' names**: pass. Within C37's home; the names follow F-521's measurements to the history (C33) and keep F-354's and F-536's own "the seven" meaningful; F-354 now points to F-536 for them.

**F-354, the checker's arrows rewritten in the present**: one failure.
- fidelity: the cut took the explanation of an exception that the entry still states. The evidence still ends "... each component alone in its own JVM, gave the same classes in each mode, but for `XXXOverloadedFnValueCaptured`'s." and the Detail still names "the two exceptions, the same REPORT, '5. Findings beside the fix'"; with "Two exceptions measured earlier are fixed. In the checker (R-1487): ... so `compiler_tests/XXXOverloadedFnValueCaptured.fss`'s captured `f` was ... or the reverse" cut (FACTS-history, F-354, the block of 2026-12-19 00:49Z), a reader takes that program's classes for a standing exception to the opening (question 3). Correction: the evidence's clause reads "but for `XXXOverloadedFnValueCaptured`'s, whose order of arrows R-1487's fix made the declarations' order (observed in runs before and after, above)", and the Detail's "the two exceptions" reads "R-1487 and R-1488".

**F-502 and F-347 pointing to F-521**: pass. Within C28's and C12's homes; each pointer carries its words.

## The routing writer's "Not in owed.md"

**PLAN.md:224, the machinery between runs**: pass. Kind built, ground C111 and C122; its old text is in PLAN-history; the owed tool change stays named.

**PLAN.md:280, climb batch 17's review, finding 7**: pass. Moved as built, by `0bd4e6a5ba`, which renamed the test to `ExpectedTypeFixMethodField.fss`, whose first line is a description.

**PLAN, a new line for W1.worker.2 and W1.skeptic.3 (`STAGE_BLIND`)**: pass. Kind "left for the coordinator", as the routing brief asks for a script change not done; file, what is owed, the batch's item and its ground named; also in "Left for the coordinator, not done".

## The failures of mech-1.md

- `plan-moves.py` FAIL, "PLAN.md:273 ... not in PLAN-history.md word for word": C116's rewrite of PLAN.md:272 lost its line break and glued :273's line to it; not a move; the correction restores the line.
- `plan-moves.py` LOOK PLAN.md:82: stays, by C91 (items 34 and 461 named by their answer).
- `plan-moves.py` LOOK PLAN.md:88: stays, by C94; its only change is C95's clause.
- `words-subset.py` on every POSITIONS line, exit 1 (information): P-199's and P-200's added words are their verbs put in the past (C56, C57), the fewest words; P-151's include "holds, f-547", the sentence that C58 fails.
- openings with a number, exit 1 (information): P-197's title names P-196, as at `bde02a523`; C55 is cut only and leaves the title.
- `lengths.py` (information): 17 entries over 600 grew, each by its change: F-483 +1323 (C49), F-521 +1169 (C33, C39, C40, C48), F-257 +650 (C59), F-435 +556 (C18), F-553 +266 (C17, C47), F-549 +214 (C46), P-151 +89 (C58), the rest by a pointer or a clause; FACTS fell by 4,293 characters and 4 entries.
