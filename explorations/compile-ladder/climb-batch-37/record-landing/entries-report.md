<!-- The entries writer's report for climb batch 37's record landing: for each change of owed.md whose writer is `entries`, what was done to its entry, with the changed sentences old and new, the meaning, and why each long entry keeps its length. -->

# The entries writer's report, climb batch 37

Files in this folder: `record.apply` (23 entry lines, 2 merges), `clean.txt` (the 23 new lines), `cut-only.txt` (empty: no POSITIONS entry changes), this report. No `rows.rewrite`: no change of mine has a row as its home.

Each whole old line is the entry's "Now" line in `entries.md`. Each whole new line is in `record.apply`. Below, each change gives the sentences that changed, old then new.

## How I checked the re-mapped citations

The review re-mapped the line citations of 18 entries by the batch's diff. I read each cited line on the landed tree. Two were wrong before the batch, and the re-map carried the error forward:

- F-44 cited `Library/FortressLibrary.fss:5175-5183` for `andCondCombine`. The function is at `:5181-5189`. At the base it was at `:5178`, cited `:5172-5180`.
- F-330 cited `compiler/NamingCzar.java:489-490` for the walk-world table's two lines. They are at `:492-493`. At the base they were at `:491-492`, cited `:488-489`.

The others hold what they claim: F-129 `:231-243`, F-180 `:368-371`, F-268 `:6693-6700`, F-276 `:2664-2683`, F-279, F-285, F-286, F-287 `:275`, `:597-606`, F-297 `:846`, `:879-891`, `:883-889`, F-303 `:4793`, F-307 `:372-383`, F-321 `:340-341`, F-356 `:3131-3189`, F-399.

## The changes

### C1, F-39: keep

The gather's rewrite is right. It already holds F-414's claim on the all-`opr` object ("Compiled, `Op[\+\]()` prints `Op[\+\]`, as walk does") and walk's row 1157, so C42's move is a cut from F-414 alone. 1219 characters: each sentence states the specification's rule, a path's behaviour or its evidence (questions 1 and 2).

### C2, F-44: reword

- Old: "the library meets it by three changes of `952892a00`:" New: "the library meets it by three changes:". The commit is how the fact came about (question 3); it is in the note.
- Old: "`Library/FortressLibrary.fsi:123-125` (`TotalComparison`), `:1055` (`AnyMaybe`); `Library/FortressLibrary.fss:5175-5183` (`andCondCombine`)." New: "`Library/FortressLibrary.fsi` (`TotalComparison`, `AnyMaybe`) and `Library/FortressLibrary.fss` (`andCondCombine`)." The `.fss` range was wrong (above). The names find the declarations; the lines are work detail (question 4), and the note keeps them.
- Meaning: unchanged. Over 600: the entry states three separate reliances on the rule (the checker, the JVM mapping, walk's lack) and the library's three changes; a reader who changes `TotalComparison`, `AnyMaybe` or `andCondCombine` does otherwise without them (question 1).

### C3, F-53: keep

The commit stage wrote climb batch 37's gate. No other sentence changed.

### C4, F-82: reword

- Old: "so a numeral `IN` a `#` or `:` range type-checks (row 580, fixed)." New: the same without "(row 580, fixed)" (question 3).
- Old: "The full sequential ranges' `map` answers a `SimpleMappedSeqIndexed`, which is no `MappedGenerator` and declares its own `reverse`, a `SimpleMappedIndexed` over the range's reverse: ..." New: "The full sequential ranges' `map` answers a `SimpleMappedSeqIndexed`, whose own `reverse` is a `SimpleMappedIndexed` over the range's reverse: ...". "which is no `MappedGenerator`" explained the old wrong `reverse`.
- Meaning: unchanged. Over 600 (about 850): the meets and the `reverse` are two things a worker on the ranges needs (question 1).

### C5, F-83: reword

- Title. Old: "and the rung's repairs of their refused declarations are in forms that the library already uses." New: "and the declarations repaired for the checker are in forms that the library already uses." "the rung" named a past rung (question 3).
- Old: "`String`'s api writes `abstract` on the members its component's trait leaves without a body or does not declare, and its `excludes` clause is the component's (F-286), so `String` has no entry in the `FortressLibrary` export error." New: "`String`'s api matches its component (F-286)." F-286 says it (question 5).
- Old: "`FlatString.rangeContains` finds the character at any index of the range, and so does `CatString`'s, through its flat halves." New: "`FlatString.rangeContains` finds the character at any index of the range, and `CatString`'s `rangeContains` and `SubString`'s `IN` answer through it." Ground: rung A's report, section 1, item 2.
- Old: "Open library bug: an implicit strided subscript ... (row 609; ...)". New: "An implicit strided subscript ... (row 609, a library bug; ...)". "Open" is a status word.
- Old: "Gated by `tests/StringPieces.fss`, which asserts the three `true` answers." New: "Gated by `tests/StringPieces.fss`, which asserts `true` for a character past its first occurrence in a `FlatString`, a `CatString` and a `SubString`." "the three `true` answers" had no referent. Ground: `tests/StringPieces.fss:74-77`.
- Meaning: unchanged. Over 600: the `[:b:c]` sentence is a trap a worker meets in any strided string subscript (question 1).

### C6, F-106: reword

- Old: "Gap-ledger row 368 records the refusal for a public method (`compiler_tests/NativeHelperPrivateUnmappedCompiled` for a private one). Evidence: observed when a private helper with a `Class<?>` parameter broke the rebuild (...), before `FortressMethodAdapter.visitMethod` skipped private methods; the skips read in ..." New: "Row 368 holds the refusal for a public method. Evidence: the refusal of the whole import was observed in a rebuild (...); the skips are read in `FortressMethodAdapter.visitMethod` and `SignatureParser.unsayable`; `compiler_tests/NativeHelperPrivateUnmappedCompiled` gates the skip of a private method."
- The "before ... skipped private methods" clause is how the fact came about (question 3). It is in the note. F-106 now owns F-414's clause on private methods (C42).
- Meaning: unchanged. Over 600: the title's list of skips is the whole rule a helper's author obeys (question 1).

### C7, F-129: keep

The gather's sentence holds F-414's claim on the dispatched arm bounded by a generic instance ("`NatBoundDisp`, `TypeBoundDisp`"). The review's `:231-243` holds the size code. Over 600: each open case is a row that a worker on sizes meets (question 1).

### C8, F-152: keep

649 characters. The `pmul` clause stays by question 1: without it a reader looks for an elementwise product under `×`.

### C9, F-180: keep

`NamingCzar.java:368-371` holds the three-argument method's call of the one library's table.

### C10, F-225: reword

- Old: "The rule refused, rightly, a team declaration, `PureList`'s api's `List` extending `Equality[\E\]`; the api now declares its component's header." New: cut. The refused declaration is gone, and the rest is history (question 3); the note holds it.
- Old: "(row 695, fixed)", "(rows 1051 and 1050, fixed)", "(row 1052, fixed)". New: cut (question 3); the note names the four rows.
- Meaning: unchanged. Over 600 (about 2950): the entry states three readings of `self` (bodies, signatures, `comprises` traits), two defaults that the curator has not decided, and the prelude's spelling that does not bind; each changes what a worker writes in a self-typed trait (question 1).

### C11, F-240: keep

The commit stage wrote climb batch 37's seconds and comparand, and named no sentence false.

### C12, F-264: keep

"ten" and `Matrix`'s `pmul` agree with rung A's report, item 4.

### C13, F-268: reword

- Old: "(`CodeGen.generateAnyTypeReference`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:6693-6700`)". New: "(`CodeGen.generateAnyTypeReference`, read in the code)". The path is work detail (question 4); the note keeps it.
- Old: "(row 1158, `compiler_tests/XXXExtendsGenericAtNestedTuple`)" and "Test: ..., `ExtendsGenericAtTupleOfAny.test`." New: "(row 1158)" and "Tests: ..., `ExtendsGenericAtTupleOfAny.test`, `XXXExtendsGenericAtNestedTuple.test`."
- Old Detail: four pointers. New: two, the `1. What changed, and why` sections of rung-codegen-walls and of rung G. The others are in the note (question 4).
- Meaning: unchanged. Length about 850: over 600 by the error message, which a worker greps for (question 1). F-268 now owns F-414's `Any` claim (C42).

### C14, F-276: keep

`FortressLibrary.fsi:2664-2683` holds the twelve declarations.

### C15, F-279: reword

- Title. Old: "... slices like a 0-based one, a shifted `Array2` too." New: "... slices like a 0-based one, and so does a shifted `Array2`."
- New sentence: "Compiled under the one library, a column or row subscript of a shifted `Array2` is refused, since `shift` answers the unsized `Array` (row 1161)." Without it, a reader takes the walk fact for both paths (question 2). Ground: row 1161; the review, Part 1.
- Meaning: unchanged for walk; the entry now states the compiled limit that row 1161 holds.

### C16, C40, F-282 with F-412 merged in: reorganize

- Old: "and an object's value parameter by its name, its modifiers other than `var` and its type (`compiler_tests/ExportVarObjectParameter`, `XXXExportValueParameterNames`)." New: "and an object's value parameters by their names in order, their modifiers other than `var` and their types; a function's parameter names do not count."
- New, from F-412: "An api field that is not `hidden` is also met by a component getter of its name and type with no parameters, and one written `settable` or `var` by that getter and a setter of its name that takes the field's type; a `hidden` field is met by a field only."
- New, from F-412: "Two `bool` static arguments match by value where both are literals and by name where both name a parameter, and two `opr` ones by their operator; two `dim` or two `unit` ones never match (row 26)." F-412 said "by value or name"; rung K's report, item 2, gives which: `BoolBase` by value, `BoolRef` by name.
- Old: "(row 1028, fixed; `compiler_tests/TopLevelVarByAssignExport`)". New: cut; the test moves to "Gated by" (question 3).
- "Gated by" gains the ten tests of F-412 and `ExportVarObjectParameter`, `TopLevelVarByAssignExport`. Detail gains rung K's report.
- Not moved: F-412's "the export rule of `Specification/basic/components/source-code.tex` ... holds for these on the compiled path". F-294 owns the rule and its departures, and its "two ways" says it.
- Meaning: unchanged; F-412's claims now stand in F-282.
- Over 600 (about 3100): a component author needs each matching rule: the members, the field by a getter, the static arguments, the top-level variable, the abstract members (question 1). The "Gated by" list is long. I kept it because a worker who changes the export check runs these tests; the skill writer may judge that the list belongs in the report.

### C17, F-285: reword

- Old: "The checker now infers such an unwritten argument itself (F-364)". New: "The checker infers such an unwritten argument itself (F-364)".
- New sentence: "Compiled under the one library, a pure list's range subscript is refused, since `PureList`'s api declares none and the checker types it at `ZeroIndexed`'s (row 1159)." Without it, a reader takes the walk sentence for both paths (question 2). Ground: row 1159.
- Meaning: unchanged for walk.

### C18, F-286: reword

- Old: "`CatString`'s `rangeContains` answers what its flat halves answer." New: cut. It told why `CatString` carried row 607's miss, which is fixed; F-83 holds how `CatString` answers (question 5).
- Meaning: unchanged.

### C19, F-287: keep

`ExportChecker.scala:275` and `:597-606` hold `isCheckedName` and `isDeclarationName`.

### C20, F-288: reword

- Old: "The export check matches an object's value parameter by its name, its modifiers other than `var` and its type." New: "The export check matches an object's value parameters as F-282 gives." (question 5)
- Meaning: unchanged.

### C21, F-294: keep

"two ways" agrees with Appendix I after rung K's cut of the rows 839 and 842 sentences.

### C22, F-297: reword

- Old: "; an api's field is met by a component's getter of its name and type, and a `settable` or `var` one by a getter and a setter (`compiler_tests/ExportFieldByGetter`, `ExportSettableFieldByAccessors`)." New: "; F-282 gives how a component's getter meets an api's field." (question 5; the tests are in F-282).
- Meaning: unchanged.

### C23, F-301: reword (fix round)

- Old: "(`compiler/nativeInterface/FortressMethodAdapter.java:306-330`; ...)". New: "(`FortressMethodAdapter.generateNewBody`, `compiler/nativeInterface/FortressMethodAdapter.java:318` onward; ...)". The old range is the end of the converter lookup; the wrapper body is `generateNewBody`, from `:318` (check.md, C23).
- Meaning: unchanged.

### C24, C25, F-303, F-307: keep

Each cited line holds its claim.

### C26, F-315: reword

- Old: "`Bottom`, `Self` or an abbreviated type as that static argument are still refused; a tuple that holds `Any` compiles (`compiler_tests/ExtendsGenericAtTupleOfAny`); the `override` modifier compiles (F-400)." New: "`Bottom`, `Self` or an abbreviated type as that static argument is refused; F-268 gives `Any` inside a tuple or an arrow static argument; the `override` modifier compiles (F-400)." (question 5; "still" is a status word).
- Meaning: unchanged.

### C27, F-321: keep

### C28, F-330: reword

- Old: "(`compiler/NamingCzar.java:489-490`)". New: "(`compiler/NamingCzar.java:492-493`)". The old lines are the `Object` and `String` entries of the table.
- Old: "a worker chose it, since a buffer in a `var` field would need `atomic` around I/O (climb batch 27's rung W, its decision 8)." New: the same without the parenthesis (question 3); the note keeps it.
- Meaning: unchanged.

### C29, F-356: keep

### C30, F-369: reword (fix round)

- Old: "(`compiler/codegen/CodeGen.java:6999`)". New: "(`CodeGen.forTupleVarDeclPrePass`, `compiler/codegen/CodeGen.java:7042-7049`)". `:6999` ends the comment above `tupleVarDeclHolderClass`; the typed getter is read at `:7042-7049`, which I read (check.md, C30).
- Meaning: unchanged.

### C31, F-374: reword

- Old: "a numeral as its value, or in its body's result positions, at a place of declared type converts inside the transaction (`compiler_tests/AtomicExprNumeralArms`, `AtomicExprNumeralBody`)." New: "F-380 gives how a numeral in its value or its body converts." (question 5)
- Old: "(row 319, fixed)", "(row 875, fixed)". New: cut (question 3).
- Meaning: unchanged.

### C32, C41, F-380 with F-413 merged in: reorganize

- Title. Old: "A numeral at the end of a block, or in a tuple, converts where it stands on the compiled path." New: "On the compiled path a numeral at the end of a block, a `case`, an atomic expression or a `try` without a `finally` clause, or in a tuple, converts where it stands." It now names the forms that the body covers. In the fix round, "a `try`" became "a `try` without a `finally` clause", since the entry says that a `try` with one does not convert (check.md, C41, passage 1).
- New, from F-413: "At a declared type a numeral that is an `atomic` or `tryatomic` expression's value, or that stands in its body's result positions, converts too, inside the transaction; the code generator stops at `tryatomic` (row 353), so its case is checked only." In the fix round the condition "in its body's result positions" came back from F-374's old line (check.md, C41, passage 2). The second clause prevents a misreading (question 2): `TryAtomicExprNumeralArms` is a typecheck test, since row 353 stops `tryatomic` in the code generator (rung K's skeptic, "Findings and fixes", item 1).
- Old: "At such a place, a `try` without a `finally` clause that ends in numerals takes their default, after a local declaration too, and so does each element of ... (`compiler_tests/...`); a `try` with a `finally` clause ..." New: two sentences, "So do the numerals that end a `try` without a `finally` clause, ..." and "A `try` with a `finally` clause is typed with the finally block's `()` (row 1156)." The tests move to "Tests".
- Old: "(row 1060, fixed)". New: cut (question 3).
- Not moved: F-413's "The four numeral joins of `impls/Functionals.scala` each pass an atomic and a `tryatomic` expression to its body, as they pass a `do`." It is work detail (question 4). The Detail names rung K's report and skeptic for it.
- Meaning: unchanged; F-413's claims now stand in F-380.
- Over 600 (about 2100): each form and each kind of place gives a different type, and a worker writing a numeral in one of them does otherwise without its sentence (question 1).

### C33, F-399: keep

### C34, F-403: reword

- Old: "Under walk a program that applies an equivalence operator that nothing declares, as `APPROX`, is refused at load, as the compiled path refuses it statically: 'Operator APPROX is not defined.' (`tests/UndeclaredChainOperatorWalk.fss`)." New: "An equivalence operator that nothing declares, as `APPROX`, is refused at load under walk (F-416)." (question 5)
- Meaning: unchanged.

### C35, F-412: merged into F-282 (C40)

### C36, F-413: merged into F-380 (C41)

### C37, C42, F-414: reorganize, a split

- Old: the whole line, six fixes. New: "**The compiled path loads an object whose `extends` clause names one trait twice, and runs a local `var` of a tuple type.** `object Twice extends { Tr, Tr }` loads as a `Tr`: the code generator drops a repeated name of the clause and keeps the first in its place. `var m: (Wide, ZZ32)` holds an assigned tuple and reads it back. Tests: ... Detail: ..."
- The mechanism of row 790 and "reads it back" are from rung G's report, section 1 (rows 790 and 396).
- The four claims that left are already in F-39, F-129, F-268 and F-106, in the words that the sort quotes. No entry pointed to F-414.
- Meaning: unchanged for the two kept claims. Under 600.

### C38, C43, F-415: reorganize, a split

- Title. Old: "... raises the library's `FailCalled`, and a test asserts such a library failure only as a stop at load." New: "... raises the library's `FailCalled`, which a `catch` sees."
- Old: "Since `fail` prints `FAIL:` before it throws ... with `load_exception_contains=FailCalled`." New: "F-383 gives how a walk test asserts such a failure."
- Old: "(row 932 fixed)". New: cut (question 3).
- Meaning: unchanged; the moved claim stands in F-383.

### C39, C44, F-416: reorganize, a split

- Old: "The walk harness counts no refusal of the parser's syntax check as a refusal at load (row 1160)." New: cut; it is in F-383.
- Old: "(row 27)", "(row 128)", "(row 127)", "(row 1118)", "(row 702)". New: cut. Each row is fixed, so the pointer is history (question 3); the note names them.
- Old: "An object declaration's members after a method whose body is an object expression are still checked as the object's". New: "The members that an object declaration holds after a method whose body is an object expression are checked as the object's". "still" read as a status word.
- Old: "so only a JVM killed without its hooks leaves one". New: "so only a JVM killed without its hooks, as by `timeout -k`, leaves one." Ground: the review's finding 3. It prevents a reader from removing the guards that F-203 keeps (question 1).
- Meaning: unchanged.
- Over 600 (about 1650): each sentence is a separate front-end rule that changes what a program may write (question 1). The test list is long; I kept it as the gather wrote it.

### C45, F-383: made false, rewritten

- Title. Old: "Walk's harness counts a static error that a phase raises before the run, such as the disambiguator's, as a refusal at load, so a walk `.test` whose `load_` keys expect a refusal at load passes on such an error that its keys match." New: "Walk's harness counts a static error that a phase after the parse raises before the run, such as the disambiguator's, as a refusal at load, so a walk `.test` whose `load_` keys expect a refusal at load passes on such an error that its keys match; it reports a refusal of the parser's syntax check as 'Failed after load'."
- New: "`InterpreterTest.thrownAtLoad` (...) counts a `StaticError` in the cause chain or a frame of `Driver.evalComponent`; the syntax check's refusal, as 'Object method n lacks a body.', reaches it as a `ProgramError` of the parse (row 1160). So no plain walk test asserts such a refusal; a compiled test does, as `compiler_tests/XXXObjectMethodAfterObjectExpr.test`." Ground: row 1160 and `FileTests.java:875-885`, which I read. The workaround is row 1160's.
- Old: "A compiled refusal test is still `XXX`-named: ..." New: "A compiled test of a refusal is `XXX`-named: ..."
- New, from F-415 (C43): "A failure that the library raises with `fail`, as a native array's subscript out of bounds (F-415), prints `FAIL:` before it throws (`Library/FortressLibrary.fss:54-57`), and the harness fails a plain test whose output holds `FAIL`. So a walk test asserts such a failure only as a stop at load, from a plain top-level initializer, with `load_exception_contains=FailCalled`." I read `fail` at `:54-57` and the harness's `FAIL` test at `FileTests.java:384-385`.
- Meaning: changed, narrowed. The old title said that any phase's static error before the run counts. The tree counts no refusal of the parser's syntax check. Ground: the review, Part 1, finding 1; row 1160.
- Over 600 (about 1500): each sentence tells which `.test` keys a worker writes for one kind of refusal (question 1).

## The fix round

`check.md` found 5 fidelity failures. Four are in my homes and are fixed above: C23 (F-301), C30 (F-369), and the two passages of C32 and C41 (F-380). C80, item 212's pointer to F-225, is in the review queue, the routing writer's home; I did not touch it. `mech-1.md` found no failure.

From `cold-read.md`, I changed these passages, each read two ways or not resolved. Meaning: unchanged in each.

- F-83. Old: "which asserts `true` for a character past its first occurrence in a `FlatString`, a `CatString` and a `SubString`." New: "which asserts that `rangeContains` or `IN` answers `true` where the range holds a later occurrence of the character but not its first, in a `FlatString`, a `CatString` and a `SubString`." Ground: `tests/StringPieces.fss:74-77`.
- F-279. Old: "so a slice of a shifted `Array2` and a shift of a slice, a column, a row or a shifted `Array2` read the right elements." New: "so these read the right elements: a slice of a shifted `Array2`, and the `shift` of a slice, of a column, of a row or of a shifted `Array2`." Ground: rung A's report, item 1.
- F-285, title. Old: "in the twelve components the distance checks". New: "in the twelve components that the distance checks beside `List`'s two imports (F-288)". The reader saw a conflict with the fourteen of F-288; F-53 counts "twelve, and `List`'s two imports".
- F-285. Old: "a pure list's range subscript is refused". New: "a pure list's range subscript, strided or not, is refused". The reader took the walk sentence's strided subscript for another subscript. Row 1159 names `l[0:4:2]` and the stop of `tests/PureListStridedSubscriptWalk.fss`.
- F-383. Old: "A compiled test of a refusal is `XXX`-named: ...". New: "A compiled test of a refusal is `XXX`-named, and is green when the compile refuses as its keys expect: ...". The reader took `XXX` for an expected failure. Ground: owed.md, "For the coordinator" ("a compiled test of a right refusal is `XXX`-named and stays green").
- F-416. Old: "An object expression's getter at the end of a `do` block is the object's getter". New: "... is checked as the object's getter, not as a local function". Ground: rung P's report, row 128 ("getter cannot modify a local function").

Left as they are, since no source at hand settles them or they are in sentences that this batch did not change: F-44's "which `filter` fuses"; F-82's "the index bound"; F-225's parameter bounded by a self-typed trait; F-282's "`String`'s nine" against F-286's 14 (below); F-297's "its 85"; F-315's "abbreviated type"; F-330's "walk-world table"; F-374's title; F-380's "an `if`'s other branch".

## For the skill writer

- `tests-writing.md:45` says what the old F-383 said. The sort routes it to the coordinator as a trap of row 1160 ("For the coordinator").
- F-383 now holds two harness rules a test writer needs: a syntax-check refusal cannot be asserted by a walk `.test`, and a library `fail` is asserted only as a stop at load. Neither is in the skill.

## Decisions not taken

- F-225, F-374 and F-403 say "which the curator has not decided". "What an entry is" bars words that an entry waits for his review. I kept them: the clause tells a reader that a worker chose the default, and removing it changes what the entry tells about who decided. Alternatives: keep (taken); "a worker chose it as a default", with the review-queue item naming the entry.
- Pointers of the form "(row N, fixed)" remain in entries that I kept, such as F-369's rows 1029 and 1031. I cut them only in the entries that I wrote. Alternatives: cut them all at the next consolidation; keep them.
- F-39 keeps "In `tests/`, `compiler_tests/` and `other_compiler_tests/`, nine test files declare one." A count of sites is a question 4 candidate, but I could not confirm that the cited report holds it. Alternatives: keep (taken); move it to the report after a check.

## Questions for the curator

No POSITIONS entry changes, and no change here touches a decision of his. One doubt that no source at hand settles, kept in its current wording:

- F-282 says that `FortressLibrary.fsi` writes 66 members `abstract`, "`String`'s nine among them". F-286 says that the api writes 14 of `String`'s members `abstract`. The nine may be the members that one rung wrote `abstract`, beside five already so written, but I could not confirm it. Should a pass recount both on the tree and give one count?
