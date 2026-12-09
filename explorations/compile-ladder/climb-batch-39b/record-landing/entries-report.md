<!-- The entries writer's report for climb batch 39b's record landing: for each change of owed.md whose writer is entries, what was written, its meaning and the sentences it adds, then the five sections that the later stages read. -->

# The entries writer's report, climb batch 39b

The files, in this folder: `record.apply` (38 entry lines and 2 merges, each with its provenance line; F-455 added in the fix round), `rows.rewrite` (15 rows), `cut-only.txt` (P-30, P-87, P-76, P-173), `clean.txt` (the 38 new entry lines, F-457 and F-459 gone by their merges). No `rows.add`: C60's new row is not filed (below, "Decisions not taken").

I could not run `record.py`, `ledger.py` or `words-subset.py` in this session: every call of `python3` needs an approval that a headless session does not get. `checks.sh` runs them. I checked by hand: each entry line has its provenance line; each row is at most 1,200 characters (`wc -L`: 1,134 at most); by my count each changed claim is under 300 characters and each changed notes cell under 700.

The questions of "What an entry is" are cited by their number: 1 (another home holds it), 2 (a worker acts otherwise), 3 (a misreading without it), 4 (evidence or report section), 5 (detail for the report), 6 (remove).

## The changes

### C1, F-37 (split; its moved claim into F-380)

- Old: "A `typecase` that is a whole function body, whose clause values are numerals, compiles and runs, each numeral converted at the declared return type where it stands (`compiler_tests/TypecaseBodyCoerceRungG`); with a size it is not run since then (R-340, a crash, 'Error trying to close method scope', that several other forms share)."
- New: "Not run: a `typecase` that is a whole function body at a size, whose clause values are numerals. Without a size such a body runs (F-380, a numeral converted where it stands); R-340 holds the shapes that crash code generation, 'Error trying to close method scope'."
- The moved claim is in F-380: "So a `typecase` that is a whole function body, whose clause values are numerals, compiles and runs (`compiler_tests/TypecaseBodyCoerceRungG`)."
- Meaning: unchanged. "since then" is now the present ("Not run").
- Sentences added: "Without a size ... (F-380 ...)": question 3, a reader of the sized limit would otherwise think the sizeless body fails too.

### C3, F-92

- Old: "Numerals of two defaults at one position meet at the narrowest default, and typed numbers at the narrowest type that holds them, as `(1,2) < (1,2.5)` is `true` (`tests/TupleOrderMixedWalk.fss`); numbers of types that meet at no narrowest type, as a `ZZ64` and an `RR64`, are refused."
- New: "Under walk, numerals of two defaults at one position meet ... is `true` (observed in `tests/TupleOrderMixedWalk.fss`); walk refuses numbers of types that meet at no narrowest type, as a `ZZ64` and an `RR64`. The compiled checker refuses `(1,2) < (1,2.5)` under both libraries (R-1380)."
- Meaning: the scope is narrowed to walk, which is what the test shows (rows.md row 1380, the gate's step 7).
- Sentence added: "The compiled checker refuses ... (R-1380)": question 2, a worker who writes this call on the compiled path meets the refusal.

### C5, F-129

- Old: "a generic declaration called on such a size through the checker's opening of `NatParam` is instantiated when the call runs, the size read off the value (F-270; `compiler_tests/NatOpenRun`); a value it returns at a type naming the opened size dies at a later dotted or functional call on it (R-1369)."
- New: "a generic declaration called on such a size through the checker's opening of `NatParam` runs, instantiated when the call runs (F-456, the compiled call at an opened size)."
- Meaning: unchanged. F-456 holds the mechanism, its test and R-1369 (question 1).

### C6 and C30, F-137, with F-459 merged in

- Old sentence: "The rule reaches a varargs parameter and a tuple parameter's elements, and a static argument that the call's result mentions is fixed by the expected type at a typed binding, a top-level variable, a field, an assignment and a declared return type (F-459)."
- New: F-459's claims on walk's inference, its limits (the five `XXXExpectedType*Walk` tests, R-706, the join kept for varargs and tuple elements with no narrowest type) and its tests. The line is 2,982 characters; F-137 was 1,822 and F-459 2,035.
- F-459's other claims went to their owners: the array literal's (a declared return, the untyped literal, R-12) to F-368; the join of numerals alone, R-1317 and the folded quotient's limits to F-341. Its source members went with their claims.
- Meaning: one change of scope. F-459 said that the expected type fixes the call's static arguments, and the old sentence said "a static argument that the call's result mentions is fixed". Rung W's decision 1 (`compile-ladder/rung-walk-numeral-places/REPORT.md`, "9. Decisions") gives the rule: the type fixes a type parameter that the declared return type mentions other than as its whole type, and bounds one that only the return type mentions; the arguments fix the others. The new line states that rule, with its two results: `b: ZZ64 = id(3)` runs `id` at `ZZ32`, and `q: QQ = idg(0.5)` is refused (the audit's cell gen.16 on rung W's code, REPORT.md section 5). This narrowing is listed under "Not in owed.md".
- Sentences added, each question 2 (which call form a worker can rely on under walk): the meeting at one type parameter; the passing of a declared type to a call and its scope; the `id` and `idg` results (also question 3: without them a reader takes "fixed by the expected type" for every parameter); the limits.
- "It does not reach" became "The inference does not reach", since a new sentence now stands before it.

### C7, F-181

- Cut: "The `fortress-repo` skill's `references/compiler.md`, "What the compiled path cannot compile yet", lists the constructs that the code generator has no case for." No live line cites it (`git grep`; only old evidence files).
- Old clause: "and a call that opens its value to the size runs, the callee instantiated when the call runs." New: "and a call that opens its value to the size runs (F-456, the compiled call at an opened size)."
- Meaning: unchanged.

### C8, F-228

- Old: "the declared type and the join are walk's own until walk takes the checker's expected type after the switch-over (P-12)". New: "the declared type and the join are walk's own, since walk does not read the checker's types (P-12, walk's use of the checker's types after the switch-over)".
- Meaning: unchanged; the plan is now P-12's decision, named with its subject.

### C10, F-251

- Old: "(`Library/List.fsi:57-60`, `:88-89`); a foreign element is refused (`tests/ListAddLeftForeignElementRefusedWalk`)." New: "(`Library/List.fsi`); walk refuses a foreign element at load (`tests/ListAddLeftForeignElementRefusedWalk`)."
- Meaning: the scope is narrowed to walk at load, as the test's key shows. The line numbers stay in rung B's report, section 3 (question 5).

### C11, F-270

- Old: "and a compiled call that opens its value to the size instantiates the callee when the call runs (`compiler_tests/NatOpenRun`, with `NatOpenRunLink.test`); a value it returns ... dies ... (R-1369), an array at a tuple element type dies (R-1371), and the checker refuses such a call as a juxtaposition operand (R-1370)."
- New: "and a compiled call that opens its value to the size runs (F-456, the compiled call at an opened size); the checker refuses such a call as a juxtaposition operand (R-1370)."
- Meaning: unchanged. R-1369 and R-1371 are F-456's (question 1).

### C12, F-307

- Old: "(`nativeHelpers/simpleChar.java:70-74`); the compiled path also passes through that helper ..." New: "(`nativeHelpers/simpleChar.java`). By the code, the compiled path also passes through that helper ..."
- Meaning: unchanged; the kind of evidence is stated (read in the code). The line numbers stay in rung B's report, section 5.

### C13, F-342 (split; walk's claims into F-341)

- Cut from F-342: ", on both paths" and `tests/NumeralJoinNarrowestWalk.fss` from the join sentence; "walk refuses it too where it takes the default (`tests/RadixNumeralInfinityRefusedWalk`)".
- Added to F-341: "Where walk takes a radix-point numeral's default, at an untyped binding, a parameter or a varargs element, it refuses one that rounds to an infinity at `RR64` (`Numerals.atDefault`; `tests/RadixNumeralInfinityRefusedWalk`)." and "A join whose results are numerals alone, as the branches of an `if`, a `case`, a `typecase`, a `label` or a `try`, gives the taken numeral at the narrowest default of them all, read from the tree (`Evaluator.numeralJoin`, `Numerals.atJoin`; `tests/NumeralJoinNarrowestWalk.fss`); where a result is typed, the taken numeral keeps its own default (R-1317), and a folded quotient joins with an integer numeral at the taken numeral's default (`tests/XXXNumeralJoinQuotientWalk.fss`)."
- From C30, also added to F-341: "A folded quotient of integer numerals converts from its exact value at a typed binding, an assignment and a declared return type only, not at a parameter (`tests/FoldedQuotientAtRR64Walk.fss`; `XXXFoldedQuotientAtParameterWalk.fss`)."
- Meaning: unchanged; each claim is now in the entry on walk's numeral. F-341 grows from 2,986 to 4,062 characters.
- Sentences added to F-341: each question 2 (where walk refuses or converts a numeral, which a worker on walk needs) and question 3 (F-341 says a numeral that rounds to an infinity is refused at a typed place; without the new sentence a reader concludes that it is not refused at the default).
- The places of the refusal (an untyped binding, a parameter, a varargs element) come from rung W's decision 6; the join's forms (`if`, `case`, `typecase`, `label`, `try`) from its section 1 (R-1296's row).

### C14 and C30, F-368 (rewritten whole; its checker claim into F-448)

- Old opening: "Under walk an array literal with a declared array type is built into the library array of that type, also as an element of a tuple whose declared type names that array type." New: "Under walk an array literal is built into a library array, at the element type that its place declares, else at the narrowest type that holds its elements."
- Moved out to F-448: "The compiled checker accepts that form against the one library (`one_library_tests/OneLibraryNumeralArrayInTuple`, `typecheck`; the code generator stops at an array literal, R-1245)."
- Moved in from F-459: a parameter and a declared return as places that declare the type; the untyped literal's meeting; R-12.
- Old size 2,425 characters, new 3,109.
- Meaning: the opening is widened to what the body already stated (rows 49 and 1025 closed). Nothing else changes meaning.
- Sentences added: the list of places that declare the element type (question 2: where a worker can write a literal and get its element type); the argument's case (question 2; the checker refuses the same call, R-1378); the untyped literal's meeting (question 2); the departure from `aggregate.tex`, marked "a worker's choice, which the curator has not decided" (question 2, which answer a test may assert; the review's section 3 marks fork W1 (D), settled by the audit's mechanism, not by the curator); R-12 (question 2, a silent wrong value).
- The line "the runs at `RR64[2]` ... observed in runs only, which no test gates" was already gone at the base of this pass (the gather wrote `TypedTupleArrayLiteralWalk.fss` there); the new line keeps the `RR64[2]` case under the tuple sentence.

### C15, F-373

- Cut: "No `catch` clause takes an exit." (the first of two). The departures' clause "and no `catch` clause takes an exit, where walk lets a `catch` of `Exception` take one (R-1040)" keeps it.
- Meaning: unchanged.

### C16, F-376

- Old: "and it casts the result of an arm whose return type names the arm's own static parameters to the range," and the separate sentence "An arm whose return type names its trait's static parameters is cast to the range too (`armStaticParameters`; `one_library_tests/OneLibraryRunSeqOverStrings`)."
- New: "and it casts the result of an arm whose return type names the arm's own static parameters, or its trait's (`armStaticParameters`), to the range,". The test stays in the Tests list.
- Old: "(R-307, R-1366, R-1367)". New: "(the checker refuses a `bool` arm's inference, R-307; the compile of an `opr` arm crashes, R-1366; walk runs the plain declaration, R-1367)". A bare list of numbers carries no words (record.md); the words are from rung S's report, "R-1364's probe".
- Meaning: unchanged.

### C19, F-393

- Old: "which a task no longer captures". New: "which a task does not capture". Meaning: unchanged.

### C20, F-426

- Old: "`Library/FortressLibrary.fsi:1277`". New: "`Library/FortressLibrary.fsi`". Meaning: unchanged.

### C21, F-443

- Opening, old: "can die at run time, or be refused by the checker, where walk runs it." New: "can die at run time, give another value, or be refused by the checker, where walk runs it."
- Added: "A generic call at a tuple parameter `(T, T)` with a `ZZ32` and a `ZZ64` element, as `tupS((z, w))` for `tupS[\T\](p: (T, T))`, runs with the `ZZ32` element unconverted, where walk gives `ZZ64` for both (R-1379). A call that opens a value to its size has limits of its own (F-456, the compiled call at an opened size)." and to the checker's list: "a numerals' array literal as a call's argument at a parameter of a wider element type, as `sumA([1 2 3])` for `sumA(a: RR64[3])` (R-1378); and, under both libraries, the order on pairs whose elements at one position are numerals of two defaults, as `(1,2) < (1,2.5)` (R-1380)." The evidence and the detail name step 7 of climb batch 39b's gate and RECORD.md, "The merged-diff review's corrections".
- Meaning: widened by the three rows that the gate found, as the ground asks. The opening's "give another value" is new: R-1379 is a run that gives a wrong value, which neither "die" nor "refused" covers.
- Sentences added: R-1379's (question 2: a worker must not trust a compiled run of that form); the pointer to F-456 (question 1, in place of three rows); R-1378 and R-1380 (question 2).

### C22, F-444

- Added: "; it builds P-182, the export check's 2012 cover, by which a component's wider declaration satisfies an api's narrower one." Cut: "still" in "which still reads plain declarations only".
- Meaning: unchanged; the decision that the direct call builds is named (review section 3, "K2 at R-1333: (D) by P-182").
- Sentence added: the "It builds" clause, which record.md asks for a choice that a decision settles (question 3: without it a reader takes the call's form for a worker's choice).

### C23, F-448 (rewritten whole; its moved claim into F-339)

- Old opening: "... at its expected array type's element type where one reaches it, else by the one meeting rule over its numerals and typed elements (F-457)." New: "... at its expected array type's element type where one reaches it, else at the type at which its elements meet."
- Moved to F-339: "and checks under `fortress typecheck` and the `typecheck` key, which fold numerals before the checker as `compile` does (`compiler/phases/PhaseOrder.java:108-125`; `one_library_tests/TypecheckFoldsNumerals`)". F-448 keeps "One with a negated numeral, as `[-1 2 3]`, compiles, and checks under `fortress typecheck` too (F-339, the fold before the checker)."
- Added: "Where no type reaches, its numerals and typed elements meet by the rule of a join (F-380, a numeral converted where it stands)."; the literal in a tuple from F-368; the limit "an argument is checked without its parameter's type, so a numerals' literal as a call's argument at a parameter of a wider element type is refused, as `sumA([1 2 3])` for `sumA(a: RR64[3])`, which walk builds at `RR64` (R-1378)."
- Old size 1,428 characters, new 1,862.
- Meaning: unchanged, but for the added limit, whose ground is R-1378.
- Sentences added: the pointer to F-380 (question 1); the tuple case (question 2); R-1378 (question 2, the place where a worker meets the refusal; the cause "an argument is checked without its parameter's type" is rung N's decision 1).

### C24, F-450

- Old: "and behind it, now that a size read at run time is opened at its call and runs (`OneLibraryRunArrayRunTimeSize`), nothing is measured." New: "; what stops a run behind it is not measured, a size read at run time running compiled (F-456, the compiled call at an opened size)."
- Cut: "R-1335 is fixed (`OneLibraryRunClosureSizedCapture`)." (question 6; no live line cites it).
- Meaning: unchanged.
- Kept as it stands: "now that a matrix that the library builds loads (F-453 ...)", which the ground does not name.

### C25, F-451

- Old: "died at run time before R-1173's fix and is not measured after it;". New: "is not measured;". Meaning: unchanged.

### C27, F-456

- Old: "So `array[\E\](n)` at a size computed at run time, of ranks 1 to 3, a list that grows, and the ladder's run-time sizes run." New: "So `array[\E\](n)` at a size computed at run time, of ranks 1 to 3, runs, and so do a list that grows and the ten programs of the compile ladder that stopped at load at such a size, as `V01Vec` and `V20Heads`, observed once on rung S's code, `ac5c0f3140`."
- Old: "no class name holds the opened size". New: "at the call no class name holds the opened size".
- Detail adds rung S's "The ladder".
- Meaning: the ladder's programs are named and bounded to the one run (rung S's REPORT.md, "The ladder": ten programs that stopped at load at R-1173 run). "at the call" narrows a claim: the review's section 3 marks rung S's decision S1 "(C), R-1369", since a later call on the returned value names the opened size. Listed under "Not in owed.md".
- The limits read in the code stay marked (C143 is the coordinator's probe).

### C28, F-457 merged into F-380, F-380 rewritten whole

- F-380's opening, old: "On the compiled path a numeral at the end of a block, a `case`, an atomic expression or a `try`, or in a tuple, converts where it stands." New: "On the compiled path a numeral converts where it stands: at the expected type where one reaches it, else at the type at which the other results of its join, or the other elements of its array literal, meet."
- The body takes F-457's meeting rule in the words of rung N's report (step 3, `numeralMeeting`), its limit R-1373, its source members and its tests; the typecase body from F-37; the result positions that rung N added (`typecase`, `label` and its exits, `try`, `atomic`); a pointer to F-73 for a type parameter and to F-342 for a `typecase`'s selector.
- F-457's other parts: the type parameter's meeting to F-73; the folded quotient's limit (R-1374) and `OneLibraryFoldedQuotientAtRR64` to F-339; the array literal's tests to F-448; `NumeralTypecaseSelector` and `RadixNumeralInfinityRefused` are F-342's already.
- F-380 and F-457 were 2,045 and 1,247 characters; the new F-380 is 3,231.
- Meaning: unchanged; F-457's opening named "a type parameter's" numerals, which F-73 now holds.
- "for the four numeral joins of `impls/Functionals.scala`" became "for the earlier numeral joins", since rung N replaced `joinNumerals` and the shape list by one collector (`resultLeaves`).
- F-73, old: "A type parameter that numerals alone fix, with no expected type, takes the narrowest default that holds them all (F-342)." New: "With no expected type, a type parameter whose arguments hold numerals meets them by the rule of a join (F-380): numerals alone at their narrowest default, as F-342 says; with typed values, the typed values' join where each numeral converts into it, else the numerals' default where it holds each typed value, so `pickb(z, 1)` for `z: ZZ64` is a `ZZ64` (`impls/Functionals.scala`, `preDefault`, `numeralMeeting`; `one_library_tests/OneLibraryNumeralMeetingRule`)." Question 2 (which type a mixed call takes). The example is the test's own case.
- F-339 gains two sentences: the fold in the orders of `fortress typecheck`, a test's `typecheck` key and `fortress desugar` (rung B's section 1), and the checker's conversion of a folded quotient at a declared `RR64` or `RR32`, with its limit R-1374 (rung N's step 4 and its skeptic's row). Both question 2. F-339 is 2,393 characters, from 1,468.

### C29, F-458 (rewritten whole)

- Old opening: "The compiled path desugars a tuple assignment before the checker in `AssignmentAndSubscriptDesugarer`, which assigns an element that reads no variable directly, so its numerals convert at their variables' types; walk desugars no tuple assignment, and `PreDisambiguationDesugaringVisitor`'s rewrite of one runs on neither path." New: "The compiled path desugars a tuple assignment before the checker, in `AssignmentAndSubscriptDesugarer`, and assigns directly each element that reads no variable, so its numerals convert at their variables' types."
- Walk's own evaluation and the visitor that runs on neither path are now sentences of the body. The nine line numbers went to the report (question 5); the files and members stay named.
- Old size 2,446 characters, new 2,186.
- Meaning: unchanged.

### C32, P-30 (cut only)

- Cut: "A batch is a set of tasks, each called a rung, that agents build at once and land together." and ", raised from one minute when the Fable form of C5 joined C4 and the APL program".
- Decision, before and after: the check of microGPT under walk after a batch must take less than two minutes. Reach, before and after: the check's three quick programs run at once by the commit stage, outside the gate. Requirement, before and after: under two minutes; its purpose is to spot a major performance regression.
- `P-39` and `P-79` keep their own sentence on a batch.

### C33, P-87 (cut only)

- Old: "Decision D, still open and returning after the switch-over ..." New: "Decision D, returning after the switch-over ...".
- Decision, before and after: the model's text is the notation, and the vocabulary is repaired around it. Reach, before and after: microGPT's three programs and their vocabularies. Requirement, before and after: no operator of the model is replaced by a call; a repair that changes a model line is shown as a diff before it is built; nothing of decision D is applied before microGPT compiles.

### C34 and C35, F-452

- Old: "which `PreTypeCheckDesugarer` runs under both `Shell.useCompilerLibraries` and `useInterpreterLibraries`," New: "which `PreTypeCheckDesugarer` runs under the compile command, under either library, and not under walk (F-458, which path desugars an assignment),".
- Old: "Limits: the compiled run of the unsized array's write dies at the array's size read at run time, before the assignment (R-1173);" New: "Limits: whether the compiled run of the unsized array's write runs is not measured, a size read at run time running compiled (F-456);".
- Meaning: both corrected from their grounds: R-1173 closed (`c27be3936`); the desugarer does not run under walk (F-458's reading, `Shell.java:270-272`, `:432-433`, `PreTypeCheckDesugarer.java:111`).

### C36, F-453

- Old: "Limits: members of one parameter and a tuple of two elements or more; the arm calls the member at its elements' descriptor, which no class of the one library's matrices answers (R-1171); ..." New: "The arm calls the member at its elements' descriptor, which the one library's matrices answer (F-378, a method at a tuple's elements; `one_library_tests/OneLibraryRunMatrixRead`). Limits: members of one parameter and a tuple of two elements or more; ..."
- Meaning: corrected from the ground, R-1171 closed; the sentence left the limits, since it is no longer one.

### C38, P-76 (cut only)

- Cut: "Walk gaps: coercion through tuple and varargs parameters (R-395, R-511 and R-1249)."
- Decision, before and after: an integer numeral has the type `NaturalNumeral`, which each of the eight number types converts from, exactly or with one rounding. Reach and requirement, before and after: both paths; walk converts from the exact value at each place that fixes a type. The cut sentence named closed rows, no part of the decision.

### C39, P-173 (cut only)

- Cut: " (the checker refuses both, R-1151)". Decision, reach and requirement unchanged: an array literal at a declared array type stands at its element type.

### C40, P-151

- Old: "move into `List` (R-799)." New: "move into `List` (F-251 holds them there)." Decision, reach and requirement unchanged: `addLeft` and `addRight` move into `List`. Not cut only: a pointer replaces a closed row.

### C41, P-10

- Old: "(P-30: the check's limit of one minute;". New: "(P-30: the check's limit of two minutes;". Decision unchanged: the APL side quest is closed. Reach unchanged: its program stays in the walk check. The pointer's words follow P-30's limit, set by the curator's word of 2026-12-09 15:07:33 UTC.

### C42, P-45

- Old: "and no line of microGPT's two programs changes". New: "and no line of microGPT's three programs changes".
- Decision unchanged: overloaded declarations may differ in their static parameters. Requirement, before: no line of C4 or the APL program changes; after: no line of the three programs, the Fable form of C5 among them, changes. The reach widens to the third program by the curator's word of 2026-12-08 22:18 UTC, "like all the same things should apply", as P-29, P-30 and P-87 already say. See "Decisions not taken".

### C43, P-27

- Old: "as both microGPT programs do". New: "as the microGPT programs do". Decision and requirement unchanged. Reach: the third program is an example of the same rule, by the same word of 2026-12-08.

### C44, P-170

- Old: "and both microGPT programs import `System`". New: "and the microGPT programs import `System`". Decision and requirement unchanged; the reason now covers the Fable form of C5's quick checks, which import `System`.

### C45, row 25

- Old: "Compiled, it type checks (`compiler_tests/NatOpenChecker`) and does not run (R-1173)." New: "Compiled, it checks and runs (`compiler_tests/NatOpenRun`)." The status stays.

### C46, row 705

- Old: "Walk infers a call's static arguments at dispatch from its arguments' run-time types and fixes none by an expected type." New: "Walk takes an expected type only at a typed binding, a field, an assignment or a declared return, not at an argument." A first, longer form took the row over 1,200 characters; the claim's first sentence still says how walk infers at the argument.

### C47, row 1245

- Old: "The checker side is its own row (R-1151, a numerals' literal at a declared number array type against the one library)." New: "Against the one library the checker accepts a numerals' literal at a declared number array type, so the stop is the code generator's."

### C48, row 1329

- Old: "Walk runs it unpromoted (R-511)." New: "Walk converts the `1` to `ZZ64` (the audit's cells va.5 and va.6, run on rung W's code, `5e2db81f39`)." The cells are in rung W's REPORT.md, section 5.

### C49, row 996 (whole line)

- Claim, new: "the code generator meets a name's candidates in an order that follows the JVM's identity hashes, so where a narrowing bridge has two candidates neither below the other, two compiles of one source can bridge differently: `LeftRange2D`'s `atMost` runs on one compile and dies on another".
- Notes, new: the site (`CodeGen.java:1574-1577`, `MultiMap.java:142-145`, at the landing), the two draws of the base's code and their effect, `AbstractMethodError` against `Range2D`'s body (the review's section 6), the delisted program, and the bytes measurement of probe Y, kept. Siblings add R-1280.
- Cut from the notes: "No site traced"; the climb batch 35 sentence (history); the sentence on 590 of 590 equal classes and its probe-Y pointer, for the 700-character limit. The status stays NEGATIVE-VERIFIED; the reproducer stays `none`, the command in the notes.

### C50, row 1280 (whole line)

- Claim, new: "compiled against the one library, `LeftRange2D` defines `BoundedRange`'s abstract `every` and `atMost` only by bodies that return a `Range2D`, so `((0,0)#).every(-1,-1)` dies, 'AbstractMethodError: ... every(Tuple⟦ZZ32,ZZ32⟧)', and a call of `atMost` at `Range`'s descriptor dies on some compiles".
- Notes: both abstract declarations and both bodies with their lines (review section 6), `RightRange2D` for `atMost`, the draw (R-996), the delisted program at `:15`, the library's repair widened to an `atMost` of `BoundedRange2D`, the walk test and the link test kept.
- Cut for the limit: "(javap, f87befa433)", the evidence of the `every` bridge. I widened this row rather than opening one: one defect of the library's, in two methods of one class.

### C51 to C59, rows 1380, 1378, 1379, 1376, 1374, 1377, 1370, 1317, 1274

- 1380: "(P-173)" cut, the rule already in words; "as F-457's meeting rule gives" became "as the checker's meeting rule gives"; "Review-queue item 527 answered `true`" became "The answer is `true`".
- 1378: "(P-173)" cut; the sentence states the rule.
- 1379: "P-74: the call instantiates `T` ... and converts each." became "The call should instantiate `T` at the narrowest type into which every element coerces, and convert each."
- 1376: "(P-173)" cut. 1374: "(F-339)" cut. 1377: "; P-151" cut. 1370: "(P-51)" cut. 1274: "(P-151)" cut. Each sentence states its rule in words already.
- 1317: ", which waits for walk's use of the checker's types (P-12)." became "; walk takes the checker's static types only after the switch-over."

### C60, a new row: not filed

- The draft row, for the coordinator to file after C142's run on the landed build, if the run still shows the acceptance:

      | ? | the compiled checker fixes a generic call's whole-type parameter by the expected type: `q: QQ = idg(0.5)` and `u: NN32 = idg(5)` for `idg[\T\](x: T): T` are accepted, and run as `QQ` 1/2 and `NN32` 5, where walk refuses both, 'RHS expression type RR64 is not assignable to LHS type QQ' | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/inference.tex`, "The Static Arguments of a Call" | `explorations/reviews/numeral-places-audit/walk/NpGenericQQ.fss` | climb batch 39b's review | siblings: R-705. A numeral at an unbounded type parameter takes its default, and the expected type fixes only a type parameter that the return type mentions other than as its whole type (`Specification/basic/inference.tex:75-90`), so `T` is `RR64` or `ZZ32` and the binding is refused. The audit's cells gen.16 and gen.17 (`explorations/reviews/numeral-places-audit-2026-12-08.md`, at its base); walk refuses them on rung W's code too. Not traced. Workaround: bind the numeral at the type first, `h: QQ = 0.5`, then `idg(h)`. |

- Its section would be "7. Numerals, floats and comparisons", as for R-1374 and R-1378 (to check with `ledger.py sections`).

## The fix round

`check.md`'s failures in my homes, each fixed as its correction asks, but where noted:

- C1, F-37: "Not run: a `typecase` on sized types that is a whole function body, whose clause values are numerals, one of the shapes that crashed code generation when last measured (R-340). Without sized types such a body runs (F-380, ...)." The row's message is cut. "On sized types" also answers the cold reader's "at a size". Meaning: unchanged; the link to R-340 is back.
- C13, F-341: R-1376 added, after the refusal clause: "but the constant that the fold makes of `-1.5 TIMES 10^400` binds the infinity at `e: RR64` with no error, where `wide: RR64 = 10^400` is refused (R-1376, its cause not traced)". This departs from the check's words "a product or a power": the entry's own test refuses `wide: RR64 = 10^400` (`NumeralFoldedRoundsToInfinityWalk.fss:5`), a power, so I named the two observed cases. Meaning: narrower, by R-1376.
- C13, F-342: "a `typecase`'s selector" joins the list of places that fix no type; `NumeralTypecaseSelector` joins the tests; the late sentence is cut. Meaning: unchanged.
- C14, F-368: "Inside a tuple bound at a tuple type, also over an `if`, ..."; the body reordered: the claims, the top level's mechanism and the declared size, R-1245's meaning, R-12, the worker's choice, the tests. Meaning: unchanged; the `if` case is back.
- C21, F-443: "and on some compiles its `atMost` at `Range`'s descriptor, as at `tests/Array2SliceAtNonzeroBase.fss:15` (R-1280, R-996, the bridge a draw of the identity-hash order)". Sentence added, question 2. Meaning: wider, by R-1280 and R-996.
- C23, F-448: the cause before "so" cut: "Limit: a numerals' literal as a call's argument at a parameter of a wider element type is refused, ... (R-1378)."
- C24, F-450: "whether a run passes the mask is not measured; a matrix that the library builds loads (F-453, ...)".
- C26, F-455 (new in this round): "a declaration whose return type is not below the inherited one's is not bridged to where it is the only candidate, as `LeftRange2D`'s `every` (R-1280); where it ties with the inherited declaration, neither below the other, the bridge follows the identity-hash order, so `LeftRange2D`'s `atMost` runs on one compile and dies on another (R-996)." Detail adds the review's section 6. Meaning: the limit corrected for `atMost`, by rows 996 and 1280 and the review's section 6. Sentence added: question 2 (a worker must not trust one compile's bridge).
- C28, F-73: "The rule does not reach numerals that stand as elements of a tuple argument, as in `(1,2) < (1,2.5)` (R-1380)." Question 3. Meaning: narrower, by R-1380.
- C30, F-341: the folded-constant clause narrowed, "a folded quotient of integer numerals only at a typed binding, an assignment and a declared return type (`tests/FoldedQuotientAtRR64Walk.fss`)"; the two `XXX` cases are now "Limits: a folded quotient at a parameter is not converted (`tests/XXXFoldedQuotientAtParameterWalk.fss`); joined with an integer numeral, it takes the taken numeral's default (`tests/XXXNumeralJoinQuotientWalk.fss`)." Meaning: unchanged in substance; the defects now read as limits. No row holds either: for the coordinator, two rows owed, each with its `XXX` test as reproducer.
- C41, P-10: "(P-30: the check's limit of two minutes)." Cut only in this sentence; decision, reach and requirement unchanged (see "Decisions not taken", 4).
- C46, row 705: "a top-level variable" added. To stay under 700 characters, "`impls/Functionals.scala`, `retypedApplication`; R-455, fixed" became "`Functionals.retypedApplication`, R-455's fix".
- C55, row 1374: "Walk refuses both (R-1316)." became "Walk converts the second at a binding from its exact value, and not the first at a parameter (`tests/XXXFoldedQuotientAtParameterWalk.fss`)."
- My "Not in owed.md", 1, F-137: "So `i: ZZ64 = idK(3)` for `idK[\T\](x: T): T` runs `idK` at `ZZ32` and converts its `ZZ32` result into `ZZ64` (`InferExpectedTypeCall`), and `q: QQ = idg(0.5)`, for `idg` of the same shape, runs `idg` at `RR64` and is refused, since an `RR64` is not assignable to `QQ`, observed once on rung W's code, `5e2db81f39` (the numerals audit's cell gen.16)." Detail adds section 5. The example is now the test's own (`idK`); `id`, of no test, is gone.

The cold read's points, fixed in the entries I wrote (citation-only entries aside: F-129, F-270):

- F-380: "an `if`'s other branch" now "the static type of an `if`'s other, typed branch"; "by that coercion of the numeral itself" now "by that type's coercion applied to the numeral itself, not to its default value"; the default sentence now opens "So, where no type reaches,"; "where it holds each typed result" now "where each typed result converts into it" (also in F-73).
- F-368: "which runs the block's code, `libraryArray`" now "which runs `libraryArray`, the code that builds a literal in a block and in a tuple"; the overloaded call builds the default "before it chooses a declaration".
- F-448: the opening names "an array literal of numerals, alone or beside typed elements"; "compiles" now "passes the checker of `fortress compile`"; "`typecheck`" now "a test that runs the checker only"; the tests are marked as the checker's only.
- F-458: "the switch" named, the compile properties `use_scala` and `assignment_desugar` (`Shell.getAssignmentDesugaring`); a non-constant element "is bound to its temporary at its own type before any assignment, and assigned from it as from a variable" (rung B's section 2); `XXX6at` explained as the team's test whose pinned messages now name the directly assigned numerals' types (rung B's sections 2 and 11, item 10).
- F-73: `pickb`'s signature given.
- F-92: the opening now "declares the order on pairs and triples by `<` and `CMP`, and the comparison values' `CMP` and `LEXICO`".
- F-307: the opening has a verb, "are each bound by name to a helper of"; "the four" named; "the reader's `read`" now `JavaBufferedReader.read` (rung B's section 5).
- F-342: `either`'s declaration given.
- F-376: "range" defined as the dispatcher's declared return type; "another declared return type" now "whose declared return type differs from the dispatcher's range"; the class "named at a static parameter that the dispatcher's class does not have".
- F-444: the long limits sentence split in two ("Not handled: ..." and "A call whose ... keeps the checker's set"); `CodeGen.apiDeclarationAbove` named as what reads plain declarations only; "the unit" now "the calling component".
- F-450: "which P-87 shows" now "which by P-87 go to the curator as diffs"; "decision D" points to P-87; the four edits "are needed to reach no site"; the hanging phrase now "and the size read at run time that stopped it before runs compiled (F-456 ...)".
- F-452: the same hanging phrase reworded; "the unsized array's write" now "the test's write into its unsized rank-2 array"; "as `a._[_]:=...`" now "it is tried again as".
- F-453: "which the one library's matrices answer" now "for which the one library's matrices define a method".
- F-456: `array[\E\](n)` "passes `reflect(n)` to a generic of rank 1 to 3"; "rung S's code" now the commit alone; "the old naming" now "the callee's class named by the opened size".
- F-137: "A lone type parameter" defined, "the whole type of each parameter it occurs in" (`EvaluatorBase.addLone`); "at their tail" now "to a call that is their whole value"; "The inference does not reach, by inference and not measured" now "Read in the code, not measured: the inference does not reach"; each context of the expected type's limit named with its test, the `case` kept without one, as F-459 had it.
- F-339: the quotient at a parameter "stays a `QQ` and is refused there (R-1374)".
- F-341: the parameter of the default's refusal is "a parameter or a varargs element whose type fixes none".
- F-373: "in its own form" now "unchanged (copied into the test as `Holder.indexOf`)".
- F-228: "The same holds with no element and no declared type" now "With no element and no declared type, the instance is the same fallback".

Points left, each with its reason:

- Disagreements of an entry with the skill (F-380, F-342, F-341 and F-368 against R-963, R-980, R-1025; F-92 against `library.md:29`; F-373 against `compiler.md`'s R-340 and R-1041): the entries state the landed tree; the passages are under "For the skill writer". Text runs from the record into the skills.
- Terms that the skills lack (four numbers, principal member, payload class, witness, left range, cover, contract, symbolic type, `where`-clause variable, `reflect` and `NatParam` in F-129): "What an entry is" keeps them out of the entries; they are under "Terms".
- P-10, P-27, P-30, P-45, P-76, P-87, P-151, P-170, P-173: each point is in a sentence that no change of this landing names, and by the curator's rule of 2026-10-31 a POSITIONS change touches only the sentence that the tree made false.
- F-129 and F-270: entries that a citation alone changed.
- F-73 "not kept": P-49's own words, which P-49 holds (question 1).
- F-342 "except at a call and across components", F-341 "a coercion" as a place: F-407 holds the four numbers' conversion (question 1).
- F-443 the `AnyIntegral` clause, F-251 "as a parent", F-181 "gives a member's body", F-228 "not at `BottomType`", F-393 the earlier fault, F-450 "corpus keys", F-451 "a whole-vector update", F-339 "`p.0 / d`", F-129 the unbuilt designs and the timing's machine: sentences older than this landing, which no source that I read settles; each names its report section, which holds the detail.
- F-458 what a non-constant `ZZ32` assigned from its temporary to `var d: QQ` gives: rung B's report does not say, and the entry now says it is assigned as from a variable.

## Not in owed.md

1. F-137: the scope of the expected type narrowed to rung W's decision 1 (a whole-type parameter is fixed by the arguments; `b: ZZ64 = id(3)` runs `id` at `ZZ32`; `q: QQ = idg(0.5)` is refused). Ground: `compile-ladder/rung-walk-numeral-places/REPORT.md`, "9. Decisions", decision 1, and section 5 (gen.16, gen.17). F-459's "fixes its static arguments by it" and F-137's "a static argument that the call's result mentions is fixed" said more than the source.
2. F-456: "no class name holds the opened size" bounded to "at the call". Ground: the review's section 3, rung S's S1 marked (C) by R-1369.
3. F-443: the opening widened by "give another value", so that R-1379, which C21 asks to add, fits it. Ground: rows.md row 1379.
4. No split or merge beyond the sort's.

## For the skill writer

- `.claude/skills/fortress-repo/references/interpreter.md:14`: "Walk fixes no static argument by an expected type, so `takesBox64(mk())` fails" is now true only at a call's argument. F-137, R-705.
- `.claude/skills/fortress-repo/references/interpreter.md:43`: "gives `Infinity`, with no error, on both paths (ledger R-980)": both paths refuse it now. F-341, F-342.
- `.claude/skills/fortress-repo/references/interpreter.md:45`: "Walk does not promote the elements of a tuple or varargs: it takes their join (ledger R-395, R-511, R-1211, R-1249)": walk promotes them, and keeps the join only where no type is narrowest. F-137, F-128.
- `.claude/skills/fortress-repo/references/interpreter.md:49`: "an array literal assigned to a variable of an array type ... is not built into an array (ledger R-1025)": it is built. F-368.
- `.claude/skills/fortress-repo/references/compiler.md:153`: "gives `Infinity`, as under walk (ledger R-980)": refused on both paths. F-342.
- `.claude/skills/fortress-repo/references/compiler.md:155`: "As a `typecase`'s selector, a numeral keeps its own type ... (ledger R-963)": it takes its default. F-342, F-380.
- `.claude/skills/fortress-repo/references/compiler.md:156`: "A `label` block that ends in a numeral ... stops the code generator (ledger R-340)": it compiles and runs. F-373, F-380.
- `.claude/skills/fortress-repo/references/compiler.md`, "Traps of the compiled path", the late exit: "the rules do not settle which is right (ledger R-1041)". F-373 says that the specification's reading of an exit settles it, and the cold reader found the two in conflict. F-373's sentence is older than this landing; the skill writer judges which holds.
- `.claude/skills/fortress-repo/references/library.md:29`: "it refuses numbers of two run-time types at one position, as `(1,2) < (1,2.5)` (ledger R-1211)": walk gives `true`; the compiled checker refuses it. F-92, R-1380.

## Terms

- "meet", "the meeting rule", "the rule of a join": the one rule by which numerals and typed values at one place take one type. Used in F-380 (where it is stated), F-73, F-137, F-341, F-368, F-448. Candidate for the `fortress-repo` core, beside "converts where it stands".
- "open a value to its size", "an opened size": used in F-129, F-181, F-270, F-443, F-450, F-452, F-456; defined in F-270 and F-251.
- "the compile ladder": F-456. "step 7 of a gate": F-443, rows 996 and 1280.
- From the cold read, terms that a reader of the skills lacks and that more than one entry uses:
  - "a numeral's four numbers" (the numeral types' static parameters): F-341, F-342, P-173.
  - "the principal member" of a dispatch method: F-376, F-453.
  - "a payload class" or "payload object": F-443, F-455.
  - "a witness" (a value whose type carries a size): F-450, F-451.
  - "a left range", "a rank-2 range": F-443, F-455, row 1280.
  - "the api's cover", "a dropped declaration", "a domain below": F-444, P-182.
  - "a contract" (`requires`, `ensures`, `invariant`): F-181.
  - "a symbolic type" (walk's binding of a `where`-clause variable): F-251.
  - "a `where`-clause variable", as `where [\E\]`: F-181, F-251, F-270, P-151.

## Decisions not taken

1. C60's row is not filed. C142 makes its run on the landed build the coordinator's, before the row is filed, by the rule of `a0cfc66722`; the audit's run was on an earlier base, and rung N changed the checker's conversion at an expected type in this batch. Alternatives: file the draft now in `rows.add`, from the audit's run (against the rule); run it myself on `/home/user/fortress-base39c` (C142 gives the run to the coordinator).
2. P-45, P-27, P-170: their reach now names three programs. The sort reads the curator's word of 2026-12-08 22:18 UTC as covering this, as P-29, P-30 and P-87 already apply it. Alternative: hold the three for his word, keep "two" and ask.
3. Taken in the fix round: F-450's "now that" (the check, C24), R-1376 in F-341 (C13) and R-1380 in F-73 (C28).
4. P-10: the check's correction cut the sentence's pointer to a part of a skill, a cut that changes no decision. I made it, as part of the sentence that C41 rewrites. Alternative: keep the pointer, under the rule that a POSITIONS change touches only the words that the tree made false.

## Questions for the curator

None.
