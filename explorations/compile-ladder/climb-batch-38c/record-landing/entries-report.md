<!-- The entries writer's report for climb batch 38c's record-landing: for each change of owed.md whose writer is "entries", what changed in its entry or row, with its meaning, its kept sentences and, for POSITIONS, the decision before and after. -->

# The entries writer's report, climb batch 38c

Files: `record.apply` (27 entry lines: 26 changed entries and one new, `F-?1`, last in the file under its section's heading), `rows.rewrite` (R-980, R-1292), `cut-only.txt` (P-166, P-173), `clean.txt` (the 27 entry lines alone). This is the report after the fix round; each change notes what the round changed, and "The fix round" below lists the cold reader's points that I left, with their reasons. Each old line is in `entries.md` or, for F-27, F-141, F-274, F-282 and P-182, in the record at 269de2a65; `record.py` copies it to the history. Below, each change gives the sentences that changed, old and new; every other sentence of the entry is unchanged.

## FACTS

### C2, F-235

- Old: "(`TypeAnalyzer.scala:607-627`)", "(`:412-443`, `:1000-1030`; `TraitTable.scala:150-156`)", "(`TraitTable.scala:34-68`)".
- New: "(`TypeAnalyzer.scala`)", "(`TypeAnalyzer.scala`, `TraitTable.scala`)", "(`TraitTable.scala`)".
- Meaning: unchanged. The line spans are detail for the report (question 5). The two `TraitTable.scala` spans go too, by the same question (see "Not in owed.md").
- "A new memo of the checker follows the same rule." stays: a rule of work that no skill states (see "For the skill writer").

### C4, F-253 (split: its claims on an argument outside a bound go to F-447)

- Old: "Where the inference with conversion finds no instance, as for an argument outside a bound, walk falls back to unification. For a trait's method, the unification still reads the trait's member environment, which has no parent, as the team's code did. So it does not read the bound, and the call fails with walk's type error, 'Cannot unify ZZ32 ... with Shape ... abm=K=(ZZ32,Any)'. The same method declared in an object fails with walk's type error too, 'Unification error: Cannot unify ZZ32 with Shape, the bound of T' (`tests/GenericMethodBoundObjectRefusedWalk.fss`; F-447)."
- New: "Where the inference with conversion finds no instance, walk falls back to unification, where an argument outside a bound is a type error (F-447, an argument outside a generic's written bound)."
- Meaning: unchanged across the two entries. The trait's method's account moved to F-447 (C19).
- Before the move I read the two against each other. F-253 said that a trait's method's unification "does not read the bound"; F-447 said its bound "is read in the trait's member environment". Rung E's section 10 shows the trait's message unchanged by the fix, and F-253's evidence, the bounding map `abm=K=(ZZ32,Any)`, has `Any` as the upper end. So the moved text keeps F-253's account.

### C5, F-255

- Old opening: "The compiled checker reads conditional extension in its subtype relation."
- New opening: "The compiled checker reads conditional extension in its subtype relation, in the readers of a type's parents, and in each provider's overloading check."
- Meaning: unchanged; the opening now covers what the body states.
- Fix round (cold reader: the skip rule read two ways): "a reading is skipped only where a reading whose constraints it holds provides the same declarations" became "a reading is skipped only where another reading, whose constraints are among its own, provides the same declarations". Meaning: unchanged.

### C6, F-265

- Old: "Walk refuses an argument outside such a bound, a tuple, `()` or an arrow, with a type error, 'Cannot unify (ZZ32,ZZ32) with Object, the bound of T' (F-447)."
- New: "So no library call meets walk's refusal of a tuple, `()` or an arrow at an `Object` bound (F-447, an argument outside a generic's written bound)."
- Meaning: unchanged. The refusal and its message are F-447's (question 1); F-265 keeps the consequence for the library.
- Kept by question 2: a worker who meets the refusal knows that no library declaration causes it.
- Fix round (cold reader: `copy` read two ways): "and holds `copy` in a comment" became "and declares no `copy`, which it holds in a comment only". Meaning: unchanged.

### C7, F-268

- Old opening: "... static argument that is `Any`, a tuple type or an arrow type, also where such types nest in each other."
- New opening: "... static argument that is `Any`, a tuple type, an arrow type or an array type, and tuple and arrow types nested in each other."
- Meaning: unchanged; the opening now covers the array types that the body states.

### C8 and C33, F-342 (split: the array literal goes to a new entry, F-?1)

- Moved out: "Against the one library, the checker types a numerals' array literal ... (R-1295); one with a negated numeral ... (R-1330), as the numerals audit observed (...). A declared element type that is not the numerals' default ... which path is right is the curator's to decide (R-1151). These literals are typechecked only, since the code generator has no case for an array literal (R-1245)."; from "Source:", "for the array literal, `impls/Misc.scala`, `numeralsAtDefault`"; from "Tests:", the three `one_library_tests`; from "Detail:", the array literal's section.
- Added: "The checker's typing of a numerals' array literal is F-?1's." Kept by question 1.
- C33, old: "where walk binds the taken numeral at its own default; which path is right is the curator's to decide (R-1296)".
- C33, new: "where walk binds the taken numeral at its own default, walk's gap (R-1296)". Item 638 settles the `if` by P-173's text; the `try` is the coordinator's reading, so the sentence does not call it a departure from P-173.
- Fix round, added: "in the choice among a call's declarations" before "the conversion into the default ranks as no coercion", with "(F-408, the compiled choice of a call's declaration)". The cold reader read "ranks" two ways. Kept by question 3.
- C33, old: "with no error, the curator's to decide (R-980)".
- C33, new: "with no error, a defect: P-173 converts a numeral into its default by the same conversion as at a typed place, which refuses a numeral outside its type's range (R-980)". The fix round states item 502's ground in the entry, since the cold reader could not find it in P-173's text.
- C33's third marker, on R-1151, is in F-?1.
- Meaning: changed where the curator decided. P-173 (his words of 07:2x and 07:3x UTC on 2026-12-08, items 637 and 638) settles R-1296 and R-1151. The triage of 2026-12-08 (item 502) settles R-980: refused, as at a typed place.
- The split's repointing: of the eight entries that point to F-342, only F-443 meant the array literal (C34). The skills' `sources.md` lines cite F-342 for the numeral's default only.

### C8, F-?1 (new)

- New line: "Against the one library, the compiled checker types a numerals' array literal at its numerals' narrowest default. ..." (`clean.txt`).
- Section: "The checker and the one library".
- Meaning: the moved claims, unchanged, but the R-1151 marker. Old: "which path is right is the curator's to decide (R-1151)". New: "by P-173 the declared element type fixes the literal's numerals, so the refusal is the checker's departure (R-1151)". Ground: P-173 and item 637.
- Fix round: "since the fold makes `-1` one numeral; only `fortress typecheck`, which skips the fold, refuses it" became "only `fortress typecheck` refuses it", since the cause is R-1330's (check.md, direction). "`[k 2 3]`" became "`[k 2 3]` for `k: ZZ32`" (R-1295's claim), since the cold reader could not tell why it is refused. The heading and F-?1 moved to the end of `record.apply`, after the POSITIONS lines, so the heading governs F-?1 alone (mech-1's failure).
- Sentences that the change adds: "It does so only where every element is a numeral and no static argument is written." (the moved limit, now its own sentence; question 3). "Evidence: observed in tests, and the negated numeral in the numerals audit's runs." (question 4).

### C9, F-363

- Old opening: "... a superscript after a dotted access or a call in parentheses, as `(f(x))`, and ..."
- New opening: "... a superscript after a dotted access or a call in parentheses, and ..."
- Meaning: unchanged; the body gives `(f(x))^T`.
- Fix round (cold reader: read two ways): "so `B.f()[5]^2` compiles and runs under walk" became "so `B.f()[5]^2` compiles, and runs under walk too".

### C10, F-369

- Old: "Under walk an array literal inside a right side that is not a tuple expression, bound at an array type, is built at that type (`tests/TypedTupleArrayLiteralWalk.fss`)."
- New: "Under walk an array literal inside a tuple bound at a tuple type is built at its element's array type (`interpreter/evaluator/values/Coercions.java`, `coerceTuple`): at `ZZ32[2]`, for a variable of tuple type and for a tuple binding over an `if` (`tests/TypedTupleArrayLiteralWalk.fss`); at `RR64[2]`, whose numerals are not their default, `([1 2], 3)` at `(RR64[2], ZZ32)`, observed in the skeptic's runs only."
- Added to "Detail:": "the array literal in a tuple, `compile-ladder/rung-walk-evaluator-where/SKEPTIC.md`, "4. My programs, old code against new"".
- Meaning: the scope now names what each source shows.
- owed.md's premise is wrong here. R-1323 records `t: (RR64[2], ZZ32) = ([1 2], 3)` refused under walk. But the numerals audit ran on code at `bec5d583c4`, the batch's base, before rung E's `db390ed9e8` (its "Tree" line). Rung E's skeptic ran the same binding on the rung's build and got `3.0` (`SKEPTIC.md`, section 4, the row "`(RR64[2], ZZ32) = ([1 2], 3)`"). The new `Coercions.arrayAt` builds the literal by `LHSEvaluator.libraryArray`, the builder of a typed binding's literal, which converts the numerals (read in the code). So the sentence does not cite R-1323, and R-1323 is probably fixed (see "Decisions not taken").
- Kept by question 2: a worker writes a typed tuple with an array literal under walk, or does not.
- Fix round (check.md, subject): the sentence moved to F-368, whose subject it is: walk's build of an array literal at a declared type. F-368's opening is widened to "Under walk an array literal with a declared array type is built into the library array of that type, also as an element of a tuple whose declared type names that array type.", and "in the variable's cell" moved to its body, as "At the top level it is built in the variable's cell". F-368's new body sentence: "Inside a tuple bound at a tuple type, `Coercions.coerceTuple` builds the literal at its element's array type by the same `libraryArray`: at `ZZ32[2]`, for a variable of tuple type and for a tuple binding over an `if` (`tests/TypedTupleArrayLiteralWalk.fss`); at `RR64[2]`, whose numerals are not their default, as `t: (RR64[2], ZZ32) = ([1 2], 3)`, observed in runs only, which no test gates." `TypedTupleArrayLiteralWalk.fss` joins its tests, and rung E's two sections join its Detail. F-369 keeps "Under walk a typed tuple binding's array literal is built as F-368 gives (F-368, walk's typed array literal)." (question 1). "the skeptic's runs" became "runs ... which no test gates", since the skill does not define the role. Meaning: unchanged across the two entries.

### C12, F-390

- Old: "and prints a number by `println` (`one_library_tests/OneLibraryRunVarargs`, F-444)".
- New: "and prints a number by `println`, which names the api's `println(Any)` (P-182, the api's prints at `String` and `Any` only) (`one_library_tests/OneLibraryRunVarargs`)".
- Meaning: unchanged; the pointer has its words.
- The task's pointer target is wrong. Rung D's REPORT.md, step 1: after the strike alone, `XXXOneLibraryRunVarargs.test` passed, before step 2 built the cover's call (F-444). The api no longer declares `println` at `Number`, so the call names `println(Any)` directly, not through the cover. So the pointer goes to P-182, which decided the strike.
- Fix round (cold reader: "the selection" undefined): "Under the selection of the one library (F-381)" became "Under `FORTRESS_LIBRARY=one`, the selection of the one library (F-381)".

### C13, F-408

- Old: "whatever the overloading check would say of its set, its repair the curator's to decide (R-1286)".
- New: "whatever the overloading check would say of its set, a defect: the set's refusal is due in place of the call's error (R-1286)".
- Old: "before the overloading check reports the set, its repair the curator's to decide (R-1292, ...)".
- New: "before the overloading check reports the set, a defect of the same kind (R-1292, ...)".
- Old: "dispatches over them (F-444)". New: "dispatches over them (F-444, a compiled call's dispatch across components)".
- Meaning: changed. Item 632 is settled (the triage of 2026-12-08: way (a), as landed). So the repair is due, and it is the set's refusal with the call's error held.

### C14, F-433

- Old: "The overloading chapter is silent on a declaration that the written arguments do not instantiate (`Specification/basic/overloading.tex:149-151`). The rule is the one that the type group's checker states; its reading as the language's rule is the coordinator's choice, which the curator has not decided (`coordinator/process-engineering/owed-checks-35b-2026-12-05.md`, "2. L.worker.1 (R-744)")."
- New: "The overloading chapter assumes that the static arguments that a call writes have been substituted for the static parameters of the declarations that they instantiate (`Specification/basic/overloading.tex:149-151`), so a declaration without static parameters has no parameter for them to fill."
- Added to "Evidence:": "the specification read".
- Meaning: changed. The marker goes, and the chapter's assumption is the ground (the review's Part 1, finding 2, read at `overloading.tex:149-151`). The team's checker and walk already stand in the entry.
- Kept: the new sentence by question 4 (its evidence) and question 2 (a worker treats the rule as settled).

### C15, F-443

- Keep, but for C34. One subject; the gather's cut is right; the rehearsal's sentence stays, since P-33 cites F-443 for walls that stand one behind another.
- Fix round (check.md, form): "no program shows it yet (R-995)" became "no program shows it (R-995)". The cold reader found the rehearsal's consequence unstated, so the sentence ends "; so a fix of one wall can expose another behind it" (question 2). "which the skeptic filed at R-643" became "filed at R-643", since the skill does not define the role.

### C34, F-443

- Old: "which walk binds; which reading is right is the curator's to decide (R-1151; F-342, a numeral's default)".
- New: "which walk binds as P-173 asks (R-1151; F-?1, the checker's array literal)". The first round's "against P-173" read as walk departing (check.md, fidelity).
- Meaning: changed: the curator decided (P-173, item 637). The pointer follows the split (C8).

### C16, F-444 and F-282 (split: the cover's return clause goes to F-282)

- F-444, cut: "The cover asks the covering declaration's return type below the covered one's, where neither has static parameters, as `Specification/basic/components/source-code.tex` asks of each satisfying declaration." and the test `XXXExportCoverWiderReturn`.
- F-444, added: "; F-282, the export check's cover" in the parenthesis after `ExportChecker.uncoveredAbove`. Kept by question 1.
- F-282, old opening: "The compiled export check matches each member of an api with a component member of the same name and header."
- F-282, new opening: "... of the same name and header, or a function with a wider declaration that covers it."
- F-282, added before "Gated by": "A declaration of a function covers another of its name where its parameter type is strictly wider and its return type lies below the covered one's, as `Specification/basic/components/source-code.tex` asks of each satisfying declaration (`ExportChecker.coveredBy`); the code generator reads the same cover (F-444, a compiled call of an api's uncovered declaration). It builds P-182's cover. Limits: where either declaration has static parameters, the return clause is not read, so a component's generic `f[\T\](x: T): Object` can cover an api's `f(x: ZZ32): ZZ32`; read in the code (`ExportChecker.returnBelow`), and no run shows it."
- F-282, added: `XXXExportCoverWiderReturn` to "Gated by", and the cover's two report sections to "Detail".
- Fix round (check.md, fidelity and form): the cover now reads "where its parameter type is strictly wider, the pair meets the Return Type Rule (the covered declaration's return type below the covering one's), and its return type lies below the covered one's", as `ExportChecker.scala:625-628` and its comment at `:620` hold. The limit reads "only the Return Type Rule's clause is read" (`returnBelow`'s comment). "It builds P-182's cover." moved after the limit. In F-444, "So a compiled call no longer runs only its chosen declaration's component" became "So a compiled call can run another component's declaration". For the cold reader: F-444's arm now reads "its member's plain method, which for an imported member is the exporting component's dispatch method"; "keeps the checker's set" gains "its applicable candidates alone"; the pointer to F-282 gains "by which a wider declaration satisfies an api's narrower one".
- Meaning: the cover sentence moved unchanged, but its condition now reads as in the code (`ExportChecker.scala:617-639`): the parameter type strictly wider, the return type below. The limit is new to the record: rung D's REPORT.md:228 and the review's finding 4.
- Kept: the cover by question 2 (a worker writes an api beside a wider component declaration); the limit by question 2 (it is a gap that no row holds yet; a worker does not trust the check there); "It builds P-182's cover" by "What an entry is" (the decision that it builds).

### C17, F-445

- Old: "step 7 runs it and `tests/NonValueOfValue.fss` compiled (`explorations/compile-ladder/gate/suite-compiled.tsv:137-138`)".
- New: "the gate's step 7 runs it and `tests/NonValueOfValue.fss` compiled".
- Meaning: unchanged. The lines of a list that each gate rewrites are detail (question 5).

### C18, F-446, F-27 and F-274 (split: the load check's claims go to F-27 and F-274)

- F-446, cut: "A declaration with the clause beside the same declaration without one is refused as a duplicate (R-1314). Reading the clause changes walk's load check too: `f[\T\](x: T): ZZ32 where { T extends A }` beside `f(x: B): ZZ32`, for unrelated `A` and `B`, is refused, 'fails the Meet Rule', as P-151 and P-45 make right." and, from the checker's sentence, "and accepts the pair that walk's Meet Rule refuses".
- F-446, added: "Walk's load check reads the clause too (F-27, a generic declaration beside a plain one; F-274, the No Duplicates Rule)." Kept by question 1.
- F-446, "the functional method and the Meet Rule, its `SKEPTIC.md`" became "the functional method, its `SKEPTIC.md`".
- F-27, added after the sentence on F-258: "A generic declaration's own `where` clause bounds its declared domain: `f[\T\](x: T): ZZ32 where { T extends A }` beside `f(x: B): ZZ32`, for unrelated `A` and `B`, is refused, 'fails the Meet Rule', as P-151 and P-45 make right, and the compiled checker accepts the pair (R-871)." Kept by question 2: a worker who overloads on a `where` clause meets it.
- F-27, added to "Gated by": "the `where` clause observed in the skeptic's runs only" (question 4); to "Detail": the skeptic's section 4.
- F-274, added before "Gated by": "Limits: a declaration with its own `where` clause `T extends A` beside the same declaration without one, as beside `f[\U\](x: U)`, is refused as a duplicate too, though the clause puts its domain strictly inside the other's (R-1314)." Kept by question 2. The words "though the clause puts its domain strictly inside the other's" are the review's finding 7 and R-1314's notes (P-151, P-45).
- F-274, added to "Detail": the skeptic's section 4.
- Meaning: unchanged across the three entries.
- Fix round (check.md, fidelity): F-446's pointer sentence became "Walk's load check reads the clause beside a plain declaration (F-27, a generic declaration beside a plain one), but its No Duplicates Rule refuses a declaration with the clause beside the same declaration without one (F-274, R-1314).", placed before "Limits:".
- Fix round (cold reader: R-871 read in opposite directions in F-27 and F-446): both now give R-871's cause from its claim. F-446: "Its overloading check reads no `where` constraint on a function's own static parameter as a bound, so it refuses two overloads that differ only in their clauses over excluding traits ... (R-871)." F-27: "the compiled checker, which reads no such clause as a bound, accepts the pair (R-871)". Kept by question 3. F-27's "as P-151 and P-45 make right" became "as P-151 and P-45 require", and "the skeptic's runs only" became "runs only, which no test gates".

### C19, F-447

- Old opening: "... is a type error, 'Unification error: Cannot unify X with B, the bound of T', for a top-level function, an object's or a trait's generic method, and a tuple, `()` or an arrow under an `Object` bound."
- New opening: the same without the message.
- Old body: "The call's bounding map refuses a type ... before the lattice's meet stops; a trait's method keeps its own text, 'Cannot unify ZZ32(class ...) with Shape', since its bound is read in the trait's member environment. A call of an overload set skips such a declaration, as before. Limits: a bound that names another static parameter is checked after unification, as before."
- New body: "For a top-level function and an object's method, the call's bounding map refuses a type that shares no subtype with the parameter's upper end, 'Unification error: Cannot unify X with B, the bound of T' (...). For a trait's generic method, the unification reads the trait's member environment, which has no parent, as the team's code did; so it does not read the bound, and the message is another, 'Cannot unify ZZ32 ... with Shape ... abm=K=(ZZ32,Any)'. A call of an overload set skips such a declaration. Limits: a bound that names another static parameter is checked after unification."
- Tests: "the trait's method" added to the probes; "Detail": the trait-method-bounds rung's sections 1 and 4, from F-253.
- Meaning: changed for the trait's method, which now has F-253's account (C4). "before the lattice's meet stops" and "as before" are history, cut.
- Fix round (cold reader: "outside" read two ways; F-253's method environment against F-447's member environment). The opening now says "an argument outside a generic's written bound, whose type shares no subtype with the bound". A new sentence: "An argument that is not below the bound but shares a subtype with it is not refused here (F-141, the join of such arguments)." (question 3). The trait's sentence now names both environments: the inference with conversion reads the bound in the trait's method environment (F-253) and finds no instance; the fall-back unification reads the member environment, another environment, which has no parent. Ground: `compile-ladder/rung-walk-trait-method-bounds/REPORT.md`, section 1: "whose own environment is the trait's member environment, which has no parent, and whose `evaluationEnv` is the trait's method environment".

### C35, F-141

- Old: "takes its bound where every argument is below the bound, and the arguments' join where some argument is not."
- New: "takes its bound where every argument is below the bound, and the arguments' join where some argument is not below the bound but shares a subtype with it; where an argument's type shares no subtype with the bound, walk refuses the call, 'Unification error: Cannot unify Ob with A, the bound of T' (F-447, an argument outside a generic's written bound), observed in a probe."
- Added to "Detail": rung E's section 10.
- Fix round (check.md, fidelity and form; cold reader: the join outside the bound against the title): the message goes, since it is F-447's, so the clause reads "walk refuses the call (F-447, an argument outside a generic's written bound), observed in a probe". A new sentence states the join's kind and answers the cold reader: "So the instance at a join can lie outside the declared bound; that case is read in the code (`BoundingIntervals.joinPut` refuses only a type that shares no subtype with the bound), and no run of the current code shows it." Kept by questions 3 and 4.
- Meaning: changed. The join no longer holds where the argument shares no subtype with the bound (`BoundingIntervals.joinPut`, rung E's probe `BoundCall.fss`). The join stays for an argument that shares a subtype with the bound, which `joinPut` does not refuse (read in rung E's section 1). No run shows that case after the change.

## POSITIONS

### C20, P-48

- Old: "Why: the rule is the team's later word, from the POPL 2019 paper on multiple dispatch, and the curator trusts the team's later work above his own understanding."
- New: "Why: the rule is the instance rule of the type group's POPL 2019 paper on multiple dispatch (F-271)."
- Not cut only.
- Decision, before and after: a type parameter that a call's arguments do not fix takes its bound, never `Bottom`. Reach, before and after: the three cases of an unfixed parameter, at checking and at run time. Requirement, before and after: the instance is the intersection of the upper bounds, narrowed by the expected type or the call's static type. Only the reason changed: from the rule for every decision (P-26) to the case's own ground.

### C24, P-91

- Old: "R-321: printing an object that declares or inherits a zero-argument member named `toString`, which overflows the stack. Once the compiled path reads the one library, every object inherits such a member, the `getter toString` of that library's `trait Object`, so every object with no `asString` meets the overflow."
- New: "R-321: printing, through the prelude's `Object`, an object that declares or inherits a zero-argument member named `toString`, which overflows the stack."
- Not cut only. The tree made the sentence false: the one library's `Object.asString` is `self.ilkName` (R-321's claim; F-123).
- Decision, before and after: an object with no `asString` prints its bare type name, walk's spelling, on both paths. Reach and requirement unchanged.

### C29, P-166

- Old: "The library declares `value object ZZ` (`Library/FortressLibrary.fss:1170`), ... `QQ`'s object `Ratio` (`Library/FortressLibrary.fss:719`) is a `value object` too."
- New: the two parentheses cut.
- Cut only. At 269de2a65 the declarations stand at `:1178` and `:721`; the sentence names each declaration (question 5).
- Decision, reach and requirement unchanged.

### C30, P-173

- The sentence "An array literal at a place whose declared type is an array type ... (the checker refuses both, R-1151)." moved after "So `x = 3` is a `ZZ32`, ... (R-946)."
- Cut only: no word added or removed.
- Decision, reach and requirement unchanged; only the order of his sentences.

### C32, P-182

- Old: "A compiled call that names an api declaration whose component meets it only by a wider one dies today (R-1098). The way to repair it is the coordinator's proposal, to which the curator answered "OK": ..."
- New: "A compiled call that names an api declaration whose component meets it only by a wider one names the api's wider declaration (F-444). The way is the coordinator's proposal, to which the curator answered "OK": ..."
- Not cut only. The tree made "dies today" false (R-1098 closed by `aa0f065bd`, `compiler_tests/CoverWiderCall`).
- Decision, before and after: the api declares the prints at `String` and `Any` only, and the export check keeps the 2012 cover. Reach, before and after: the one library's api and the export check. Requirement, before and after: the call names the api's wider declaration; no forwarder method; the specification states the note's rule. The mark of his "OK" to the proposal stays.

## The gap ledger

### C36, R-980

- Status: `CONTESTED` to `NEGATIVE-VERIFIED`. Class: `design limit (specification)` to `implementation gap (checker)`.
- Notes, old: "Open: whether the default refuses it; the curator's."
- Notes, new: "The repair refuses it, as at a typed place." The first round's "The default refuses it, as a typed place does." read as what the tree does today, against the claim (check.md, fidelity). The checker's form, "...; neither path does.", would pass the notes' 700 characters; the claim already says that neither path refuses it.
- Claim, citation, reproducer and found-by unchanged.
- Meaning: changed by the triage of 2026-12-08 (item 502): refused, as at a typed place. The row gives the substance in words and names no entry.

### C37, R-1292

- Notes, old: "the repair, the set's refusal in the call's error's place or beside it, is the curator's."
- Notes, new: "the repair reports the set's refusal in the call's error's place."
- Meaning: changed by item 632 (way (a), as landed).

## Not in owed.md

- F-369 split: its sentence on an array literal inside a typed tuple moved to F-368, whose opening is widened to it. The sort's omission, found by `check.md` (C10, subject). Ground: F-368's opening, walk's build of an array literal at a declared type, owns the claim, which changes with walk's coercion of the literal, not with the tuple binding.

- F-282's opening widened to the cover ("or a function with a wider declaration that covers it"). Ground: the moved claim (C16) is an exception to "the same name and header", which the opening otherwise contradicts (scope check).
- F-235: the two `TraitTable.scala` spans cut with the three `TypeAnalyzer.scala` spans that C2 names. Ground: question 5, the same as C2's.
- F-390: the pointer goes to P-182, not F-444 as C12 gives. Ground: rung D's REPORT.md, "1. What changed and why", step 1.
- F-369: the new sentence does not cite R-1323, as C10 gives. Ground: the numerals audit's "Tree" line (`bec5d583c4`) and rung E's `SKEPTIC.md`, section 4.
- F-444: a pointer to F-282 with its words. Ground: the split of C16 leaves F-444 naming a helper whose cover F-282 now holds.
- F-447: "before the lattice's meet stops" cut as history, with "as before". Ground: question 6.

## For the skill writer

- `.claude/skills/fortress-repo/references/sources.md:724`: "the unification that does not read the bound, F-253 (flags 14 to 17)". That claim is now F-447's; the line owes a repoint from F-253 to F-447.
- `.claude/skills/fortress-repo/references/compiler.md`, its sentence on R-1260: with `RR64[3]` in an `extends` entry "the checker refuses the declaration on either library ... Write the type in full". False under the one library since rung C (R-1260 closed by `fb99b32ee`): F-268. The cold reader found the conflict.

- `.claude/skills/fortress-repo/references/compiler.md:59`: "Against the one library, a compiled `println` of a number or a boolean fails with 'NoSuchMethodError', where walk runs it (ledger R-1098). Write no such `println` in a one-library run test." False since rung D: F-390, F-443 and P-182.
- `.claude/skills/fortress-repo/references/interpreter.md:40`: "The rules do not say whether it is an error" (R-980). False since the triage of 2026-12-08: F-342 and R-980.
- F-235's "A new memo of the checker follows the same rule." is a rule of work that no skill states. Cut it from F-235 once a skill states it.

## Terms

- bounding map (a call's map of each type parameter to its interval): F-447, F-253.
- member environment (of a trait): F-447, F-253.
- symbolic instance (of a generic function): F-446.
- the cover (the export rule's satisfaction of an api declaration by a wider one): F-282, F-444, P-182.
- the fold (of an expression of numerals into one numeral before the checker): F-?1, F-342.
- step 7 (the gate's compiled run of the walk suite): F-445.
- method environment, against member environment (of a trait's generic method): F-253, F-447.
- math item, primary, tight juxtaposition, reassociation: F-363.
- provider, reading, declarer (of the overloading check under conditional extension): F-255.
- a numeral coercion's four numbers: F-342, P-173.
- lone type parameter, narrowest candidate: F-141.
- closed trait, declared arrow, a tie among arrows without a declaration: F-408.
- rung, skeptic, a worker's choice: F-141, F-369, F-443, and many other entries.

## The fix round

Each failure of `check.md` in my homes is fixed as its correction gives, under its change above. The cold reader's points that I left, each with its reason:

- Terms that the skill lacks (the list under "Terms"): "What an entry is" keeps a term out of an entry that does not own it; the orientation workflow's next consolidate run brings it into `fortress-repo`.
- The cited numbers that an entry does not restate (F-26, F-225, F-42, F-257, F-287, F-296, F-409): "What an entry is" asks a pointer for the few words that the reader's choice turns on, and each has them or names a test; question 1 bars a restatement.
- F-?1 as a placeholder: `record.py apply` gives it its number in every line of the file.
- Sentences of F-235, F-445 and P-166 ("formula", "opened a size", the context mark, the cycle history, the memo rule; "a type parameter is no declared type"; whether the specification is revised): a citation alone changed those entries, and the clause on findings keeps such an entry as it stands. F-235's memo rule is listed for the skill writer.
- F-408's unresolved phrases ("on its declared arrow", the override parenthesis, the three coercion cases, the cover of coercions, R-579), F-390's dispatch branch and tuple argument, F-282's "Taking a value parameter written `var`" and "per-site list", F-446's "keys the function's symbolic instance" and "condition on its object's parameter", F-443's "payload class" and "rank-2 left range", F-253's `Box[\ZZ64\]` example and `distribute`, F-369's "compiles" of an `if` binding and compiled field bindings, F-274's "(refused)", F-27's sentence on F-252: no source that I read settles each; the entries name the report section that holds the detail ("What an entry is": the entry says when the report is needed). Each keeps its wording.
- F-447's `abm=K=(ZZ32,Any)`, and why the trait's message names `Shape`: the source quotes the message without an account of it, so the entry quotes it as it is.
- F-342 and P-173 against the skill on R-980, and F-390 and P-182 against the skill on R-1098: the skill is stale; the passages are under "For the skill writer".
- POSITIONS entries (P-48, P-91, P-166, P-173, P-182): the cold reader's points there (walk's "value's type", `asDebugString`, the revision, "four numbers", whether the specification text is written) lie in sentences that no change names. By the curator's rule of 2026-10-31 a POSITIONS change touches only the sentence that the change names.


## Decisions not taken

- R-1323 looks fixed by rung E's `db390ed9e8`, since it was observed on the base's code. Alternatives: a probe of `t: (RR64[2], ZZ32) = ([1 2], 3)` under walk at the landed tree, then the row closed by the gather or its claim narrowed; or the row kept as it is until climb batch 39's walk rung meets it. I took neither: a row's status is not mine to change.
- R-980's class area: `checker`, since P-173 makes the refusal static. Alternative: `walk`, since walk must refuse it too; the claim says "on both paths". A row has one area.
- F-141: the join where an argument shares a subtype with the bound, but is not below it, is kept from the base's claim. Alternative: cut it as no longer observed. No run after the change shows it either way.
- F-447 and F-253 disagreed on the trait's method. I kept F-253's account, which rests on the bounding map's printed upper end. Alternative: a probe that prints the trait method's bounding map at the landed tree.
- F-443's "no program shows it yet (R-995)": "yet" reads as status. Alternative: cut "yet". C15 names no change, so I left it.

## Questions for the curator

None.
