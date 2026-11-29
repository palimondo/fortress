<!-- The entries writer's report for climb batch 36b's record-landing: for each change of owed.md whose writer is "entries", the entry or row, its changed words before and after, its meaning, its size, and the questions for the curator. -->

# The entries writer's report, climb batch 36b

The files:

- `record.apply`: 16 FACTS entries and 1 POSITIONS entry, each with its provenance line. The commit of every block is the landing, `c1e4e3085`.
- `rows.rewrite`: rows 579, 1000, 1150, 237 and 1151.
- `rows.add`: one new row in section 7, `QQ`'s getter `asRR64` (C36).
- `clean.txt`: the 17 new entries.
- No `cut-only.txt`. The one POSITIONS change, P-165, is not cut-only (C24).

Each entry's whole old line is its line at AT (`facts-extract.sh 'F-N'`). Its whole new line is in `clean.txt`. Below, each change gives only the words that changed. I checked each new line against its old line with `git diff --no-index --word-diff`: only the words given here differ. Sizes are bytes of the whole line, so an entry with non-ASCII characters reads a little larger.

## The entries that the batch added or changed (C1 to C12)

**C1, F-53.** Keep. The commit stage wrote the gate's name and figures, and named no sentence false. The brief keeps every sentence of F-53 in that case. Its length (1,377) comes from the two measures' definitions and the starting values a rung takes. A rung measured by either measure needs each of them (question 1).

**C2, F-240.** Keep, for the same reason. The figures are the commit stage's. The count stage ran beside step 7 (review, process finding 1). The sort routes that point to the coordinator, so it is not in the entry.

**C3, F-324.** Old: "the eight types declare `getter asRR64(): RR64` in their apis, `QQ`'s abstract (`Library/FortressLibrary.fsi:321`, `:412`, `:521`, `:585`, `:657`, `:727`; `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:65`, `:131`), and no `asFloat`;"; "and for the getter `compile-ladder/rung-as-rr64-getter/REPORT.md`." New: "the eight types declare `getter asRR64(): RR64` in their apis, `QQ`'s abstract, and no type declares `asFloat`;"; "and for the getter, with the lines of its eight declarations, `compile-ladder/rung-as-rr64-getter/REPORT.md`, \"What changed and why\"." Meaning: unchanged. The line numbers are question 4; the rung report's section holds them (checked at AT). The three test names that keep `AsFloat` stay. Size 1,413 to 1,353. Past 600: the struck members and the 42 `=` declarations (question 1: how two numbers of different types compare); the fallback and the written `x.asRR64 = y` (question 1); a program's own number type (question 1); the tests (evidence).

**C4, C11, F-336.** Old: "An exception without that constructor, as the one library's `IOFailure` and `FileNotFoundException`, is the object itself"; tests ending "`one_library_tests/OneLibraryCatchHelperRaises.test`."; Detail ending "\"The design as built (a point to report)\"." New (after the fix round): "An exception object without value parameters and without that constructor, under either library, as `IntegerOverflow` or the one library's `IOFailure` and `FileNotFoundException`, is the object itself"; the tests add "`OneLibraryRunHelperRaiseSingleton.test`"; the Detail adds "for the field `ONLY`, `compile-ladder/rung-one-library-run-time-names/REPORT.md`, \"What changed and why\", item 3." Meaning: extended to the claim that moved from F-410, "under either library", which the code holds. `Utility` is one class that both sets use (the report's item 3; `Utility.java:40-70`). `compiler_tests/HelperRaiseSingletonCompiled` tests the prelude's `IntegerOverflow`. Size 1,405 to 1,611. Past 600: the class by `LibraryNames` (question 1); the message's constructor and its exception (question 1: what a `catch` gets); which exceptions reach a `catch` on each path and under walk (question 1); the tests (evidence).

**C5, F-353.** Keep. The landing changed only the clause on the `asString` bridge, and the gather's new text points to F-410, which holds the bridge. The scratch tree's sentences are a bounded probe. Its limits (a sample of 137 files, no whole tracks run, the hacks not landed) prevent a reader from taking it as gated (question 2).

**C6, C7, F-396.** C6, the pass: keep the rest. C7: old "... (row 1137); a `Vector`'s `+` and `-` (row 643) and its `copy` (row 1138); a failing `assert` with a message, which dies with an `AbstractMethodError` in place of its `FAIL` line (row 1140)." New: the same, then "; a string subscripted by a range open at its right end, as `s[2:]`, which dies with an `AbstractMethodError` (row 1149); an array literal of radix-point numerals bound at a declared `RR64` array type, which the checker refuses (row 1151)." Meaning: the list brought in line with the ledger. Row 1150 is not added: it holds under both libraries, and the list is the one library's. Size 2,255 to 2,493. Past 600: the two sets of run-time classes and the class path (question 1: a worker who edits `src` must edit `src-one`); the payload classes and the exception names (question 1); each departure with its row (question 1: a program that meets one fails); the tests (evidence).

**C8, F-401.** Keep. The gather's new sentence on `tryatomic` matches the code: `Evaluator.java:229-231` at AT is the `catch (RuntimeException re) { throw re; }` arm. Row 1041 is unchanged. Past 600: each path's commit, the failed commit, the nested block and the late exit (question 1, each a behaviour that a program meets).

**C9, F-403.** Keep. It holds the one statement of the boolean operators' form, within P-37, a default that the curator has not decided. F-411 now points to it (C12). Past 600: the two type errors with their messages (question 1); the `AplCore` overload set and P-181 (question 1); row 1118 (question 1).

**C10, C11, F-410.** Old title: "... reports an uncaught exception by its own `asString`, and a helper's raise of an object without value parameters, under either library, is the object itself." Old sentence: "`Utility.makeFortressException` reads the object's field `ONLY`." Old tests: "..., `OneLibraryThrowRunsNoAsString.test`, `OneLibraryRunHelperRaiseSingleton.test`, `compiler_tests/HelperRaiseSingletonCompiled.test`." Old Detail: "`compile-ladder/rung-one-library-run-time-names/REPORT.md`, \"What changed and why\"." New title: "... and reports an uncaught exception by the exception's own `asString`." New sentence: "F-336 gives a helper's raise of an object without value parameters, the object itself under either library." New tests end at "`OneLibraryThrowRunsNoAsString.test`". New Detail: "... \"What changed and why\", items 1 and 2; for when `FException` takes the report's text, `compile-ladder/rung-one-library-run-time-names/SKEPTIC.md`, \"Finding, and its fix (settled)\"." Meaning: unchanged. The moved claim and its two tests are in F-336. The Detail now names the section with the landed form, as the review's correction asks. The report's item 2 gives the worker's first form, the text taken in the constructor. No other entry pointed to F-410 for the moved claim (cites.md: F-353 names F-410 for the `asString` bridge only). Size 1,197 to 1,215: the cut and the skeptic's pointer about cancel. Past 600: the three run-time behaviours (question 1: a worker who reads or changes the second set); the pointer to F-336 (question 5); the tests and the Detail (evidence).

**C12, F-411.** Old: "the one library keeps its own form, top-level, for the boolean operators, within P-37, the default of the batch's fork B1, which the curator has not decided."; "not its entry's sentence, which describes `OR` and waits for the curator." New: "the one library keeps the top-level form of its boolean operators that F-403 states, a default that the curator has not decided."; "not its entry's typeset sentence, which describes `OR`." Meaning: unchanged. F-403 holds the form and P-37. "Which the curator has not decided" stays, as C49 asks. The handle "fork B1" went to the history. "Waits for the curator" is a status, so the pass cut it (record.md, "What an entry is"). Size about 1,163 to 1,123. Past 600: the four bodies (question 1); the form, with its pointer (question 5); `NOR` against its typeset sentence (question 2: a reader of the specification's entry would expect `OR`); `majority` against the prelude (question 1).

## Entries that the landing made false (C13 to C24)

**C13, F-323.** Old: "another number type writes `asFloat(x)`, where P-165 names the getter `x.asRR64`, which no type declares (no row)."; "converts its exponent by each type's own `asFloat`". New: "another number type writes the conversion with its getter, `x.asRR64` (P-165)."; "converts its exponent by each type's own getter `asRR64`". Meaning: corrected to the tree (`self^(c.asRR64)`, `FortressLibrary.fss:514-518`). The departure is closed. Size 1,194 to about 1,152. Past 600: each native's form (question 1); the helpers and row 872 (question 1); `printThreadInfo`'s print (question 1).

**C14, F-311.** Old title: "`ZZ32`'s, `RR32`'s, `NN32`'s, `ZZ64`'s and `ZZ`'s `asFloat` answer `RR64`, as each type's own `asFloat` declares in its api (F-324),"; "The team declared the result `Float`,". New: "... `ZZ`'s getters `asRR64` answer `RR64`, as each type's api declares (F-324),"; "The team declared the result of its `asFloat` `Float`,". Meaning: corrected (the getters at `FortressLibrary.fsi:585`, `:657`, `:727`; `FortressBuiltin.fsi:65`, `:131`, on the same helpers). The test names stay. Size 694 to 685.

**C15, F-151.** Old: "The vector norm is declared at each of the eight number types, by its own `asFloat` (F-324)." New: "The vector norm is declared at each of the eight number types, and converts by its element type's own getter `asRR64`, save at `RR64` (F-324)." Meaning: corrected. I checked the code: the norm converts at seven element types; at `RR64` it needs no conversion (`FortressLibrary.fss:2893-2900`). The sort's "one word" would have said the eight convert. Size about 1,627 to 1,665. Past 600: unchanged sentences, each kept by an earlier pass.

**C16, F-168.** Old: "such as `asFloat(x)`." New: "such as `x.asRR64`." Meaning: corrected. Size 998 to about 993.

**C17, F-109.** Old title: "... refused by the compiler until the switch-over, since they need spellings that the compiler prelude lacks."; "`tests/expTest.fss` calls `asFloat`, which the prelude does not declare."; "Neither file is in the list of the gate's step 7". New title: "... refused by the compiler against its prelude until the switch-over, since they need spellings that the prelude lacks."; "`tests/expTest.fss` writes `QQ`'s getter, `(1/256).asRR64`, and the prelude declares a method `asRR64()` on `ZZ32` and `NN32` only."; "Both files are in the list of the gate's step 7 under the one library". Meaning: corrected. `expTest.fss:22-27` at AT; `CompilerBuiltin.fsi:268`, `:327`; `suite-compiled.tsv:39`, `:231` list both under `one`. The title now names the prelude. Its reason clause already meant the prelude, and without it the new step-7 sentence would contradict the title (question 2). Size 554 to 633. It is over 600 only by the two corrected sentences, both owed.

**C18, F-299.** Old: "`RR32` 51 (F-310, its `asFloat` F-311), the `asFloat`s of `ZZ64` and `ZZ` 2 (F-311)". New: "`RR32` 51 (F-310, its getter `asRR64` F-311), the getters `asRR64` of `ZZ64` and `ZZ` 2 (F-311)". Meaning: corrected; the counts stay. Size about 3,245 to 3,262. Past 600: unchanged; the count by type is the one entry that holds it (record.md, the count rule).

**C19, F-308.** Old: "`NN64`'s `asFloat` at `RR64` among them". New: "`NN64`'s getter `asRR64` among them". Meaning: corrected. Size about 2,111 to 2,107. Past 600: unchanged sentences.

**C20, F-310.** Old: "The 51st, `asFloat`, names". New: "The 51st, the getter `asRR64`, names". Meaning: corrected (`FortressBuiltin.fss:103-104`). Size about 948 to 959.

**C21, F-313.** Old: "`asExprString`, `asFloat` and prefix `DOTMINUS`". New: "`asExprString`, getter `asRR64` and prefix `DOTMINUS`". Meaning: corrected (`FortressLibrary.fss:1085`). Size about 1,145 to 1,152.

**C22, F-345.** Old: "with no `=` pairs and no `asFloat` on a numeral type". New: "with no `=` pairs and no conversion into `RR64` on a numeral type". Meaning: corrected to the chapter (`numbers.tex:62-63`, `:70-71`). Size about 1,639 to 1,656.

**C23, F-342.** New sentence after "... or an `RR64` with a radix point.": "So a getter on a numeral or on a folded quotient of numerals is its default type's getter: `(2.5).asRR64` is `RR64`'s, and `(1/256).asRR64` is `QQ`'s (`tests/expTest.fss:22`)." Meaning: extended by P-173's own list, in which "a receiver" stands already. The sentence states what that list means for a getter, with the team's test. Size about 1,986 to 2,150 (+164, the owed sentence). Past 600: the places and the defaults (question 1); the range refusals (question 1); the written-only rule (question 1); the four numbers (question 1); the decisions it builds (record.md asks for them); the tests (evidence).

**C24, P-165.** Old: "(`Specification-1.0-frozen/basic/traits.tex:430`)". New: "(`Specification-1.0-frozen/basic/traits.tex:431`)". I read the line in the worktree: `:431` is "A getter method must not throw any checked exception." Not cut only: the number changes.

- The decision, before and after: `asFloat` and its `=` leave `Number`; each of the eight built-in number types declares the getter `asRR64`, the written conversion `x.asRR64`. Unchanged.
- Where it applies, before and after: the eight built-in number types; not the numeral types; a program's own number type need not convert. Unchanged.
- What it requires, before and after: each type declares the getter; a written conversion where no coercion joins two types; P-74's rule stands. Unchanged.

The coordinator names it to him in one line, old and new: `traits.tex:430` to `traits.tex:431`.

## The ledger (C31 to C36)

**C31, row 579.** The claim goes back to the base's claim: "the floor and ceiling brackets of a `ZZ32` and of a numeral ... and types `round` of a `ZZ32` at `QQ`'s `ZZ`". Rung F's "and `round` of a radix-point numeral" is gone. The reproducer goes from `XXXOneLibraryRoundNumeral.test` to `none`, with the base's probe command in the notes, as the template asks. The notes: "siblings: 1000"; `Integral`'s body at `FortressLibrary.fss:792-794` and its api at `.fsi:471`, read at AT; the base's two messages at `c124c6b65`; "An `RR64`'s and a radix-point numeral's `round` is row 1000's." Rung F's `RR64` sentence and the step-7 note moved to row 1000. `NumeralTypesWalk.fss:74` is `round(2.5_10)`, a numeral's `round`, so it went too. Status unchanged. Closes no row.

**C32, row 1000.** The claim adds: "so the compiled checker refuses `round` of an `RR64` and of a radix-point numeral". The reproducer is now `XXXOneLibraryRoundNumeral.test`. Its old reproducer, `tests/RoundHalfEvenRungR.fss`, is named in the notes as the test of walk's values. The notes gain the numeral's message ('QQ->ZZ; RR32->ZZ64') and the two step-7 programs. Cut to fit 700 characters, into the history: "Not investigated: whether the checker should refuse an object's functional method whose return type is not below the trait's (row 993 holds a getter of that kind)." Status stays `NEGATIVE-BOUNDED`.

**C33, row 1150.** Status `CONTESTED` to `NEGATIVE-VERIFIED`. The claim says the declaration "is not refused statically" and that the code generator stops. The spec citation is now `basic/components/source-code.tex`, "Import Statements", the section that holds `:257-259`. The notes quote the rule and the No Duplicates Rule (`advanced/overloading.tex:548-549`), and name row 237 as walk's departure. "Unsettled: ..." went. Class `implementation gap (codegen)` to `(checker)`. This change of meaning follows from the settled rule: the static refusal belongs to the checker, and the code generator's message is its late form (review, "Findings for the record", finding 2). The reproducer stays `none`, with the program and its output in the notes: no `XXX` test exists in the tree (below).

**C34, row 237.** Status `POSITIVE-VERIFIED` to `NEGATIVE-VERIFIED`. Class `—` to `implementation gap (walk)`. Spec citation `silent` to `basic/components/source-code.tex`, "Import Statements". The claim now says that walk accepts the pair, "where the No Duplicates Rule refuses the pair statically". The bold went. The notes: "siblings: 218, 1150"; the rule's two citations; "The APL experiments' rung 3 used the reading; P-10 closed that sub-language." The postfix `:` case stays, as "departs too". Cut to fit, into the history: "Sharpens row 218, where only the *more specific* overload won", and the APL workaround's detail. The reproducer stays `t03_and.fss`, which shows the departure.

**C35, row 1151.** Status `CONTESTED` to `NEGATIVE-VERIFIED`. The claim already names the `RR64` case and stays. "Unsettled: P-173 lists a typed binding ..." becomes: "By P-173 the literal is an `RR64[3]` under either reading: an element at a place that the declared element type fixes converts into `RR64`, and one at no such place takes a radix-point numeral's default, `RR64`. Open: a literal at another element type, as `QQ[3]`, where the two readings differ; no gated one-library program binds such a literal." The reproducer stays the team's `sequivTest.fss`: no `XXX` test exists.

**C36, new row (section 7).** `QQ`'s getter: "the one library's `QQ` converts into `RR64` by dividing its numerator's `asRR64` by its denominator's, so a rational whose numerator and denominator both pass 2^1024 converts to `NaN`, where its nearest `RR64` can be finite". Its cells:

- status `CONTESTED` (after the fix round); class `library bug (library)`;
- spec citation `silent` (after the fix round); reproducer `none`;
- found by `climb batch 36b rung F`;
- notes: `Ratio`'s getter at `FortressLibrary.fss:727` under the team's note (`:723-726`, quoted); `ZZ`'s getter on `BigInteger.doubleValue` (`simpleArbitraryPrecisionArith.java:31-33`, read); "Unsettled: the defect stands on the team's note and reading alone, unreproduced, and the specification does not say how a `QQ` rounds" (the fix round's words); P-172; "Repair: round the exact quotient once, as the team's note asks."

Closes no row.

## The fix round

From `check.md`:

- **C11, F-336, fidelity.** Old: "An exception object without that constructor, under either library, ...". New: "An exception object without value parameters and without that constructor, under either library, ...". Meaning: C4's "Meaning" line above now reads with this condition. `Utility.singletonException` gives the object itself only for an object without value parameters (`Utility.java:40-56`). F-410's pointer now matches F-336's words.
- **C36, the new row (row 1152), fidelity (two).** Status `NEGATIVE-VERIFIED` becomes `CONTESTED`. Spec citation `basic-lib/numbers.tex`, "Rational Numbers" becomes `silent`. In the notes, "By reading; no program has run it." becomes "Unsettled: the defect stands on the team's note and reading alone, unreproduced, and the specification does not say how a `QQ` rounds". I could run nothing, so the row is not `NEGATIVE-BOUNDED`. To fit 700 characters, the quotation of the team's note lost its middle sentence ("Good algorithms for this case exist ..."). The "Decisions not taken" entry for the row's status is settled by this.

From `cold-read.md`, the passages that a source settles:

- F-410: "through a stub interface beside the others of" becomes "through an interface `String` added to the stub traits of" (the first rung's report: the stub holds the traits that the classes extend). "reads a self-answering string's `asFlatString`" becomes "reads `asFlatString` for a string whose `asString` is the string itself, as a `CatString`" (the report's item 2). "in a root task where the report prints outside the pool" becomes "and where the report prints outside the task pool it takes the text in a root task of its own" (the skeptic's way b). The pointer to F-336 is now a sentence of its own: "On the compiled path a helper's raise of an object without value parameters gives the object itself, under either library (F-336)." Meaning: unchanged.
- F-411: "the trait's properties" becomes "properties of the specification's trait `Boolean`", and "the trait's property" becomes "that trait's property" (`booleans.tex:137-138`). Meaning: unchanged.
- F-324: "`QQ`'s abstract" becomes "abstract in `QQ`". Meaning: unchanged.
- F-396: "The one library's seven number types, `Boolean`, ..." becomes "The one library's seven number types other than the trait `QQ`, and `Boolean`, ...". The payload table has no `QQ` row. Meaning: unchanged.
- F-323: the title's handle "group 3's six" becomes "six others", the six that its third sentence names. Meaning: unchanged.
- F-311: "The specification: `numbers.tex:61`." becomes "The specification writes the conversion `x.asRR64` (`numbers.tex:61`)." Meaning: unchanged.

Left as they are, in text that this landing did not change and that no source in this run settles:

- F-324: "P-160's second step", the reflective generator's "five former listed types", and where the fallback `a SEQV b` is declared.
- F-336: whether the list of exceptions that reach a `catch` is the tested set or a limit.
- F-336 and F-410 against the skill: `compiler.md` still says that such an object is a second instance (row 1103) and lists rows 1101 and 1102. Part 3 of the review gives these sentences to the skill writer, so the entries stand.
- F-396: the export check's rule (row 1098) and the sentence on `QQ comprises { Ratio }` (F-408).
- F-342: whether "rounding to an infinity" covers `RR64` (row 980).
- F-299 and F-308: the counts of 15 names and of `NN64`'s bindings.
- F-313: `DOTMINUS` beside `BOXMINUS`.
- F-345: the four numbers of `NaturalNumeral`, and "the binary chapter".
- F-109: "an approved test line". F-151: "what now keeps a scalar `T` apart from `String`".
- P-165: "The vector norm takes a bound that promises a float". A POSITIONS sentence changes only where the tree made it false, so I kept it; the question below asks the curator.

`mech-1.md`: every check in my homes passed. The words-subset hit on P-165 is C24's owed number. The queue-check failure is not in my homes (`check.md` routes it to the coordinator).

## For the coordinator

- The `XXX` tests that the review asks for rows 1150 and 1151 and the new row do not exist. The record cannot add them. Each row names its reproducer as the tree holds it: `none`, `none` and `sequivTest.fss`. When a batch writes the tests, each row's reproducer changes to its test. This is routed work for the list for the batch after.
- F-411 lost "waits for the curator" on the typeset `NOR` sentence. Its question is PLAN.md's line for E.skeptic.3 of climb batch 35b. By the pass's step 4, that line should name F-411 (the routing writer's home).
- For the orientation update: F-324, F-336, F-396, F-410, F-411, F-323, F-311, F-151, F-168, F-109, F-299, F-308, F-310, F-313, F-345, F-342 and P-165 changed. F-53, F-240, F-353, F-401 and F-403 are kept.
- Nothing here for the skill writer beyond the review's Part 3.

## Decisions not taken

- The new row's status. The fix round set `CONTESTED`, as `check.md` corrects. The alternative is `NEGATIVE-BOUNDED`, once a run under walk reproduces `NaN` and its command and output go in the notes.
- Row 1000's status. I kept `NEGATIVE-BOUNDED`. The alternative is `NEGATIVE-VERIFIED`, now that its reproducer is the checker's refusal; but the sort did not ask for it.
- Row 1150's class. I changed it to `checker`. The alternative is to keep `codegen`, the stage that fails today.
- F-53 and F-240. I kept them. The alternative is a rewrite of form only, but the brief keeps their sentences where the commit stage named none false.
- F-151. I wrote "save at `RR64`", which the code holds, not the sort's single word.

## Questions for the curator

No decision of his, its reach or its requirement changes. P-165 changes only its citation, which the coordinator tells him in one line.

- P-165 says "The vector norm takes a bound that promises a float; its form is the default of a fork on his review list: the norm at each of the eight number types". A cold reader read it two ways: as a bound, or as the per-type declarations. Is the decision a bound that promises a float, with the per-type norm as the default form that fills it? If so, the sentence can say "the norm promises a float; its form, a default, ..." in his words.
