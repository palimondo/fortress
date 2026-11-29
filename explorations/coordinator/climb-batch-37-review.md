<!-- The check of climb batch 37's record, `CLIMB-BATCH-37.md`, before its launch, on the curator's go in advance of 2026-11-29, by a fresh reader on Fable on `main` at `0c1ee941ec`: each rung's rows opened at the place of their fix and judged against the decisions on record, the specification and the library's own way; the failing tests read, and 44 small programs run under walk from the main tree's build with a private caches folder; the two runs' file lists crossed; the rungs' sizes; the section for the curator; the forks. One row taken out, row 125; twenty corrections of the record in place; no question for the curator; nothing stops the launch. -->
<!-- History. Written 2026-11-29, 18:10 to 18:5x UTC, while run 2 of climb batch 36 ran in its own worktrees. Nothing was built and nothing compiled: every program ran under walk through `explorations/coordinator/tools/old-fortress.sh /home/user/fortress <private caches>`, with the programs and the caches in the session's scratchpad, at one thread, and the spawn program also at four. The session's permission check refused a compile of a test program against the prelude, so the compiled tests of rungs K and G are checked by reading only. -->

# The check of climb batch 37's record before its launch

The record takes 55 rows that the triage of the gap ledger classed small, in two runs of four rungs. I read it as a new reader, with the triage files and the planner's brief, and checked the six points of my brief. The record is corrected in place; `git diff 0c1ee941ec -- explorations/coordinator/CLIMB-BATCH-37.md` shows each change.

## 1. What I checked

### Check 1: is each row's fix small, and without a decision?

I opened the place of each fix that the brief names as hard, and of at least three more rows a rung. The line numbers are those of `0c1ee941ec`.

**K, the checker (rows 842, 768, 839, 1074, 1075, 1043, 1129).**

- Row 839, the names of an object's value parameters. The rule is the text's: "A trait or object declaration is satisfied by a declaration that has the same header" (`Specification/basic/components/source-code.tex:372-374`), and Appendix I already lists the gap as a departure (`Specification/appendices/changes.tex:4835-4840`). So it is no decision. Whether it refuses a library object, the planner had "not searched". I compared, by a script, the 163 object headers that an api and its component both write with a parameter list, in every folder of the tree. No object of the library differs. Two differ outside it: `BigReduction(r)` against `BigReduction(reduction)` in `ProjectFortress/BirdyLib/Util`, and `EscapedElement(e)` against `EscapedElement(s)` in `ProjectFortress/syntax_abstraction_tests/Regex`. No gated test compiles either.
- Row 842, a getter for an api's field. The text: "A field declaration is satisfied by a (possibly implicit) getter and/or setter declaration, depending on whether the field is declared to be hidden and/or settable" (`source-code.tex:407-411`). The record spoke of an api's `var` field. An api's field has the modifiers `hidden`, `settable` and `test` (`Specification/basic/traits.tex:717`); the tree gives a setter to `settable` and to `var` alike (`scala_src/typechecker/IndexBuilder.scala:417`). Corrected (change 8).
- Row 768. `equalStaticArgs` has the two cases and `case _ => false` (`ExportChecker.scala:674-681`). The record also added an `opr` case, which the row has "by reading" and which had no test. Corrected (change 9).
- Rows 1074, 1075 and 1043: `joinNumerals` has no `try` case and `numeralResult` and `joinInto` have one (`Functionals.scala:1434-1435`, `:1442-1457`, `:1482-1491`); `tupleJoin` has no `case` or `try` (`:1392-1418`); none has an atomic expression. Each fix copies a case that stands beside it.
- Row 1129: `Misc.scala:906-907`, `failed = true` and then `dims.head`.

**G, the code generator and the run time (rows 790, 396, 413, 889, 368, 366).** Read: `NamingCzar.extendsClauseToInterfaces` (`:887-914`), the two `CHECKCAST`s of `VarCodeGen.java:550` and `:733`, `FortressMethodAdapter.visitMethod` (`:257-272`), `MethodInstantiater.rttiReference` (`:95-143`). Each is as the record says, each fix is in one method, and each changes a program that fails today into one that runs. No decision governs any.

**A, the library's arrays, lists and strings (rows 808, 607, 603, 109, 824, 355, 674, 932).**

- Row 607 changes two asserted answers, `tests/StringPieces.fss:74-75`, from `false` to `true`. The test's own messages call them "today's answer". The answer is the library's comment on `Generator`'s `IN`, and no reading of "the range contains the character" gives `false` for `"abca".rangeContains(3#1, 'a')`. The ruling of climb batch 9 left the repair only because it changed a value that walk prints (`compile-ladder/rung-string-slips/JUDGE.md`, section 2, F3); the review queue set its item aside at the cleanup of 2026-11-05, the row holding the defect (item 118, under "Settled or stale"), and P-180 has the defect fixed.
- Row 808: the expected-failure test fails by its assert, '23 =/= 12', and the row measured the fix.
- Row 932, the bounds test. The native arrays override the subscript that they inherit, `opr[i:I]:E = get(offset(i))` (`Library/FortressLibrary.fss:2384`, and `:2457` for the assignment), with one that calls `get` and `put` bare (`ProjectFortress/LibraryBuiltin/NativeArray.fss:17`, `:19`, `:29`, `:39`). So the fix gives them the library's own subscript, and the row notes that the team's glue checked the index. No decision. **The record's sentence on microGPT was wrong**: it said that microGPT's arrays are vectors. Its arrays of numbers are. Its loader's array of strings is a native array: `array[\String\](cnt)` in `readLines` (`explorations/run-c4/src/FlatData.fss:76`, `explorations/apl/mg/FlatData2.fss:79`), since `array1` gives a `PrimitiveArray` at every element type that is no number type (`Library/FortressLibrary.fss:2845-2856`). So under walk each `names[d]` gains the test while the data loads. No value changes, no line of microGPT changes, and the training loop reads no such array. Corrected (change 6). I judge it not consequential: it is a bounds test on the loader's one array of strings.
- Row 109 adds `pmul` to `Matrix`'s api. The row's specification cell is "silent", and the record named no decision. P-27 covers it: "a form that the library has for one number type, rank or sibling trait and lacks for another is the plainest case". Added (change 12).
- Row 603: the fix is `MappedGenerator`'s own `reverse` in the form of the parallel twin, and it gives back the string that the team's code printed.

**P, the front end and the build (rows 27, 128, 127, 1118, 125, 702, 1116).**

- **Row 125 leaves the batch.** Properties are not built (row 122). With the ordering check's clause dropped, a property after a method meets what a property before a method meets today: `Exception in thread "main" java.lang.Error: Not yet implemented`, a raw Java error with no line. Today the program gets a located message, 'Field/getter/setter declarations should come before method declarations.' So the fix makes no program run and makes the message worse, and no gated test passes while walk crashes (`tests-writing.md`, "How a defect is recorded", 3): the fix has no test that fails first and passes after. It goes with row 122.
- Rows 127 and 128: the syntax check and the disambiguator read as the record says (`SyntaxChecker.java:170-174`, `:340-344`). Two corrections of form (changes 4 and 5, below).
- Row 702: a shutdown hook deletes only the folder that its own JVM made, so it cannot break another live run.

**W, walk's evaluator (rows 1006, 1068, 1065, 1022, 1024, 920, 119).**

- Row 1006: the specification makes an error "if an exponentiation is immediately followed by a subcripting or an exponentiation" (`juxtameaning.tex:148-149`), and walk's comment at `Evaluator.java:963-964` reads it wider. The compiled path runs the program.
- **Row 1065 is not settled as the record gave it.** Its arm, `(first, ZZ32) => first`, holds a name that nothing declares, which both paths read as a binder. Whether that form stands is row 1064, which is `CONTESTED` and which the triage classed "decision". Row 1068's fix, for a typed name, `(s: String, ZZ32)`, is settled: the checker types `s` as `String` and the compiled path binds the element. The evaluator cannot tell the two forms apart, so the one fix moves the value that `tests/TypecaseTupleArmMixedBinderWalk.fss` pins from the whole selector to the element. That decides nothing of row 1064, and "the element" agrees with what the same test already pins for two names. The record now says so (change 7). The row stays in the rung.

**L, walk's load checks, a coercion and a spawned thread (rows 372, 761, 1135, 1019, 938, 1045).**

- Row 938: the specification gives the answer, "Any invocation of the `val` method on the spawned thread throws the deferred exception", and `wait` "will not throw a deferred exception" (`parallelism.tex:120-128`). The test was wrong (check 2).
- Row 1045 respells one line of a team test, `other + f()` to `other + self.f`, and gives the test its key. That is the skill's rule for a team test's line; the value that the test checks, the refusal of a non-value object below a value trait, is kept.
- Row 1135 is P-174. Row 372 takes the checker's message.

**U, characters past U+FFFF, and `CHOOSE` (rows 925, 924, 872, 915, 927, 887).** Read: `parser/Literal.rats:198-200`, `:447-482`. Each helper's fix keeps today's form for a code point that is not valid, so it does not touch review-queue item 339 (`char` of a code point out of range). `CHOOSE` leaves a negative `n` to item 333.

**N, the library's numbers and comparisons (rows 881, 579, 456, 457, 140, 332, 431, 905).**

- Row 456 changes five asserts of `tests/ExclusionRemainderRungH.fss` (`:24`, `:25`, `:29`, `:30`, `:55`), each of which the test calls "today's value, the converse of ... : row 456". The library answers `LessThan < EqualTo` as `true` (`Library/FortressLibrary.fss:189`), `EqualTo CMP LessThan` as `GreaterThan` (`:209`, `INVERSE other`) and `LessThan CMP EqualTo` as `GreaterThan` (`:187`). The last contradicts the other two and the meaning of `CMP`. No decision.
- Row 579 adds three headers to `Integral`'s api that its component declares (`Library/FortressLibrary.fss:792-794`). Under walk nothing changes: `|\n/|`, `|/n\|` and `round(n)` of a `ZZ32` already answer a `ZZ32` (run). Only the compiled checker against the one library sees it.
- Row 881 adds `DIVREM` and `DIVMOD`, which the operators chapter and the integers' table specify (`opr-overview.tex:137-141`, `basic-integers.tex:519-522`). No program of the tests, the demos or microGPT declares either name.
- Row 140 edits the line whose `ten: ZZ32` is the default of the open review-queue item 455. `ten: ZZ` keeps what that default is for, a declared type. Noted in the step (change 15).
- Row 431 changes the data that QuickCheck generates for a function over big integers between 32 and 64 bits. The two QuickCheck tests are seeded, so a test can meet new data; the step runs both after the fix.

### Check 2: is each failing test real?

**Every expected-failure test of walk that a rung promotes, run once.** All nineteen fail today for their row's reason:

| test | today |
|---|---|
| `XXXArray2ShiftedSlice` | 'FAIL: a ZZ32: 23 =/= a ZZ32: 12; the range subscript (1,2)#(2,2) of the shifted array starts at s[1,2]' |
| `XXXPureListStridedSubscriptObjectsWalk` | 'RHS expression type PureList[\Circle\] is not assignable to LHS type List[\Shape\]' |
| `XXXUndeclaredChainOperatorWalk` | prints `loaded`, rc 0: the refusal that its key names is missing |
| `XXXPostfixAfterExponentiation` | 'Syntax Error: an exponentiation should not be immediately followed by a non-expression element.' |
| `XXXTypecaseTypeOnlyElementWalk` | 'Closure/Constructor for tag param 1 (x:String) got arg (m,1)' |
| `XXXBlockArrayLiteralSize` | prints `16`, rc 0: no 'Type mismatch' |
| `XXXArrayLiteralLocalVar` | 'Cannot assign to immutable t' |
| `XXXAsIfTupleWalk` | 'RHS does not yield a tuple' |
| `XXXBoolStaticArgMethod` | 'subtypeCompareTo(class ...BoolArg class ...BoolArg) is not implemented!' |
| `XXXNumeralTypeBoundWalk`, `XXXNumeralTypeTypecaseWalk` | each prints its `REACHED` line, rc 0: no refusal at load |
| `XXXGenericFunctionTopLevelVariableWalk` | prints `done`, rc 0: no refusal |
| `XXXNonValueOfValue` | 'Variable f is not defined.' at `:18:41` |
| `XXXCharLiteralShortName` | 'a hexadecimal character literal has fewer than four hexadecimal digits.' |
| `XXXCharLiteralSupplementary` | 'Syntax Error' at `:6:12` |
| `XXXWriterCharSupplementaryWalk` | 'FAIL: ... the character U+1F600 read back' |
| `XXXChooseZZOutOfRangeWalk` | 'FAIL: J1/0:1 =/= J1/0:0; ZZ 3 CHOOSE 5 is 0' |
| `XXXDivRemDivModWalk` | 'Operator DIVREM is not defined.', 'Operator DIVMOD is not defined.' |
| `XXXLexicoUnorderedRungH` | 'FAIL: a Unordered: Unordered =/= a LessThan: LessThan' |

**The compiled expected-failure tests of K and G, by reading.** Each exists with the key that the record gives: `XXXExportFieldByGetter` ('different field x'), `XXXExportBoolStaticArg`, `XXXNumeralEndsUntypedTryCompiled`, `XXXNumeralTupleBranchesUntypedCompiled`, `XXXAtomicExprNumeralArms`; `XXXDuplicateExtendsEntry` and `XXXOprParamRungS` and `XXXTypeBoundDisp` with their link files; `XXXTupleLocalVarCompiledRungC` ('java.lang.ClassFormatError'), `XXXNatBoundDisp` ('Expecting a TypeArg when checking genericity'), `XXXExtendsGenericAtTupleOfAny` ('NullPointerException'). A keyed expected failure is green only while its command fails with its key, and the last landed gate ran them on this code. I did not run them.

**New tests, a sample of each rung under walk.** Four of the record's tests were wrong as written:

1. **Row 938 (L).** The record's test asked `ready()` a bounded number of times and asserted that the thread becomes ready, "failing on the base by its own assert, not by a hang". On the base `ready()` answers `true` at the first ask: it reads the task's own completion (`interpreter/glue/prim/Thread.java`, `ready`, `isDone()`). The assert passes, and the next line, `val()`, spins for ever. The row's sentence "`ready()` false" is wrong too. A test that ends by itself: `w = spawn do h.wait(); 1 end` and `v = spawn do try h.val() catch e DivisionByZero => 7 end end`, with `w.ready() AND v.ready()` asked 300000 times. On the base it prints 'h ready true, wait returned false, val threw false, asked 300000' and ends, rc 0, in 9 s at one thread and 13 s at four. The step now gives this test (change 2).
2. **Row 372 (L).** The plain pair overflows: 'java.lang.StackOverflowError', no line. The two generic forms that the record asked a test of, written as the row writes them, load and run today (each prints `ran`): nothing instantiates them, and `visitTrait` never meets them. With `object O extends X[\ZZ32\] end`, and `object O extends T[\M\] end`, each overflows at `FTraitOrObject.visitTrait(FTraitOrObject.java:253)`, the frame of the plain pair. The step now asks for the object (change 3).
3. **Row 128 (P).** A getter in an object expression that is the right-hand side of a block's first binding runs today and prints `7`: the binding's body block ends first and clears `inBlock`. The row's probe form, the object expression as the last expression of a block after a binding, gives 'getter cannot modify a local function, data'. The step now names the form (change 4).
4. **Row 603 (A).** The step rewrote a pinned string "to the answer after" and named none. `(0#4).map[\ZZ32\](fn (x:ZZ32):ZZ32 => 2 x).reverse.asString` prints `mapped(6,4,2,0)` today, and the sequential form `SimpleReversedIndexed(mapped(seq(0,2,4,6)))`. The step now names the first (change 11).

The others ran as the record says: row 932, 'java.lang.ArrayIndexOutOfBoundsException: Index 5 out of bounds for length 2' after `REACHED`, past a `catch`; row 109, 'Cannot find definition for method pmul given receiver __DefaultMatrix[\RR64,2,2\]'; row 607, `false`; row 27, 'null is not a valid unit name.'; row 127, 'Top-level variable data is already declared.'; row 125's probe, the ordering message; row 119, '** bug! Non-top-level reference to imported FortressLibrary.true'; row 140, `-28.5`; row 456, `GreaterThan`; row 332, 'Cannot find definition for method isNothing given receiver Just[\ZZ32\]'.

### Check 3: do the rungs merge?

Yes. I took each rung's "Files." list and each test that its steps name, and crossed them within each run by a script. Run 1: K and G share `changes.tex` only, at `:4836-4845` and `:5587-5592` against `:6593-6596`; no other pair shares a file or a test. Run 2: no pair shares a file of the code, the library or the tests; L, U and N share `changes.tex`, L at `:2419-2422`, `:2723-2727`, `:5525-5528`, `:6593-6594` and `:6655`, U at `:5145-5149`, N at the citations of row 905, of which the nearest to another rung's lines is `:5203`, 54 lines from U's. Between the runs, A and N share the library's two files, P and U the parser's folder in different grammars, and G and L one sentence of Appendix I, as the record says. Each rung's greps of the specification print what the record says, but rung A's, which printed four lines of rows 1094 and 1098 (change 16).

Two rungs meet in behaviour only on the merged tree. K's export check of row 839 and A's new compile of `PureList` against the one library: `PureList`'s api and component name their objects' parameters alike. K's `opr` case and G's row 366 touch different code.

### Check 4: are the rungs too large?

No rung must be split. After row 125 the rungs hold K 7, G 6, A 8, P 6, W 7, L 6, U 6 and N 8 rows. Of A's eight, two are a comment and an api header. N is the fullest: its eighth row, 905, rewrites about twenty citations of Appendix I and builds the specification. It is last in N's order, and fork X3 now says that a row not reached is reported as not started (change 17). If run 2's reading after run 1 finds N too full, row 905 moves to U, which already edits `changes.tex` and would then hold seven rows; that moves `ledger:905` in `lists37.py` and changes the two headings. I did not move it: the gain is small and run 2's sections are read again before its launch.

The estimate of about eight hours a run holds, with one doubt: the skeptics are priced at 40 minutes, and climb batch 36's took 27 to 37 minutes for three to five rows. With six to eight rows a run is more likely nine hours than eight. The reserve covers it.

### Check 5: the section for the curator

Each program shows a defect of today. I ran the walk side of each: K, `x = try 4 catch e Exception => 5 end` prints `4`; G, `Twice` is a `Tr`; A, `false`; W, the refusal; L, the stack overflow; U, `char(128512).asString = char(62976).asString` is `true`, and `b CHOOSE k` for the big integers 3 and 5 is `1`; N, 'Operator DIVMOD is not defined.', and `-3` and `1` for the two parts of the answer after. One program did not show its defect: rung P's two object expressions, each written on one line, are a syntax error, not the refusal that the record gave. Written with the field on a line of its own, the pair gives 'Top-level variable data is already declared.', and one alone runs (change 5). Two smaller points: rung K's heading said "seven small refusals and one crash" for seven rows; rung U's `3 CHOOSE 5` on numerals folds before the run, so the text now speaks of two big integers that hold 3 and 5.

The section reads well for a reader who directs the work: each rung has its program, today's message and the answer after, and the words are explained at its head.

### Check 6: the forks

No default reverses or bends a decision on record.

- X1, X2: the runs and what the batch takes. X2 now gives 54 rows.
- X3 reads P-180's sentence of 24 November, "Each rung fixes the open ledger rows that cite the files that it edits and need no decision, or says in its report why a row stays", by its second half: each rung lists the open rows of its files and says why each stays. The whole batch is the triage's small rows, sorted by file, so this is the sentence carried out, not bent.
- K1: now the text's `settable` and `hidden`, and a test for the `opr` case.
- A1: the native arrays' subscript is the inherited one; `Matrix`'s `pmul` is P-27.
- W1: the typecase fix does not settle row 1064, and now says so.
- L1: now says what `ready` answers today.
- G1, K2, P1, U1, N1: each the way its row gives. P1 loses the property.
- That a repair which changes a value that walk prints goes ahead: no entry of POSITIONS reserves such a value (`grep -n "walk prints" POSITIONS.md` finds P-53 only), items 110 and 118 of the review queue, on rows 456, 457 and 607, stand under "Settled or stale: these leave the lists", each row holding its defect, and his go names "the easy low-hanging fruit bugs".

A fork that the record does not name: none found.

## 2. Changes of the record that I made

Each is in `CLIMB-BATCH-37.md` as committed with this review.

1. **Row 125 out of rung P.** The header, section 1's table and P's block (the heading, the blurb, the briefing, now 15 keys and 8 checks), section 2 ("The two runs", "What the triage found", rung P's other rows, "The measures", "What the batch leaves out"), fork X2 and fork P1, section 4's P (the heading, the mission, its step 5 gone and the steps numbered again, "Rows.", the grep, "Files."), section 5's "Left out", section 6's ledger list. Reason: no test can fail first and pass after, since the program still stops, with a raw Java error in place of a located message (check 1).
2. **Row 938's test, and what `ready()` answers.** Section 4, L, step 5; L's blurb in section 1; fork L1. Reason: the record's test hangs on the base after its first assert passes.
3. **Row 372's generic forms.** Section 4, L, step 1. Reason: as written, each loads and runs today, so its test would not be refused before or after the fix.
4. **Row 128's test form.** Section 4, P, step 2. Reason: the plain form runs today.
5. **Rung P's program in section 2.** Reason: as written it is a syntax error, not the defect.
6. **microGPT's array of strings.** Section 2, "The measures" and the review list; section 3's paragraph on microGPT; section 4, A, step 8. Reason: the record said that microGPT's arrays are vectors, and one is a native array.
7. **Row 1065 beside row 1064.** Section 3, a new bullet under "What the record settles"; fork W1; section 4, W, step 2; the review list. Reason: the record gave the element as the settled answer of a form that row 1064 holds contested.
8. **Row 842's modifiers.** Fork K1; section 4, K, step 1. Reason: the text and the grammar name `settable` and `hidden` for an api's field, not `var`.
9. **A test first for row 768's `opr` case.** Fork K1; section 4, K, step 2. Reason: a fix with no failing test.
10. **Row 839's search.** Section 4, K, step 3; the review list. Reason: the planner had not searched whether a library object differs.
11. **Row 603's answer.** Section 4, A, step 3. Reason: the step named no value to assert.
12. **P-27 for row 109.** Section 3, "Each row's answer"; fork A1; rung A's decisions. Reason: the record named no decision for a method added to an api where the specification is silent.
13. **Row 932's ground.** Section 3, "Each row's answer"; section 4, A, step 8. Reason: the subscript that the native arrays override is the nearer source than "as the api asks".
14. **Row 456's prelude lines.** Section 4, N, step 3: `CompilerBuiltin.fss:1511` and `:1531` for `:1551` and `:1571`, and `EqualTo`'s `CMP` added. Reason: the cited lines hold other declarations today.
15. **Row 140 and item 455.** Section 4, N, step 5. Reason: the step edits the line that an open item's default names.
16. **Rung A's grep of the specification,** `~109\b` for `~109`. Reason: as written it prints four lines.
17. **Fork X3,** one sentence: a row not reached is reported as not started and stays open. Reason: the record was silent on a worker that does not finish six to eight rows.
18. **Section 2, smaller words.** "six small refusals and one crash" for rung K; rung U's `CHOOSE` on two big integers; the skeptics' minutes and P's six rows in "Cost and time"; the disk as read at this check, 10.81 GiB; three new lines in "Your review list" (rows 932, 1065 and 839). Reason: each a count or a word that did not hold, or a change that he may want to see.
19. **Section 6, "Before the launch", step 3.** Done, and before step 2. Reason: the order as it happened.
20. **The header,** one comment line that names this check.

**The generator's lists changed with it:** `explorations/compile-ladder/plan-37/manifest/lists37.py` loses `('ledger:125', ...)` from `P_BRIEFING`. After the changes: `lists37.py`, "bad lists 0"; `gen37.py --run 1` and `--run 2` with `OUT37` in the scratchpad, then `check37.js --run 1` and `--run 2`: every line `ok` but two that must wait, the gate's comparand ("run 2 of climb batch 36 has not landed yet") and "the tracked script's block differs from the generated one", since the block is not spliced yet.

## 3. Points for the coordinator before the launch

1. **The reading on the landed tree** (the record's section 6, step 2) has these to bring in line beside the line numbers: `strToFloat`'s `asFloat`, which rung F of run 2 of climb batch 36 rewrites (N, step 5); `tests/FlatTowerRungF.fss`, four lines of which F rewrites (N says its `:128` stays); `Library/QuickCheck.fss`, one line of which F rewrites (N, step 7).
2. **Two rows that the batch closes say something that does not hold:** row 938's "`ready()` false", and row 372's "overflow alike" of the generic forms without an object. If either row stays open after its rung, its new line corrects that. Rung L's step 5 asks the worker for row 938's.
3. **The base36b build and its two worktrees were on the disk:** 10.81 GiB free (`df -P /home/user`, 11,332,892 blocks) against the floor of 10 GiB. Read it again at the launch.
4. **`check37.js` reports one `BAD` until run 2 of climb batch 36 lands,** the gate's comparand. It is the script's own guard, not a fault of the record.
5. **The study's other rows.** The boot note lists rows 407, 430 and 490 among the "known small rows"; the triage classed each medium, so the batch leaves them. "The harness's misspelt key, which has no row" is in no rung, since the batch was planned from the ledger.
6. **Rung N is the fullest rung** (check 4). Row 905 can move to U at run 2's reading.

## 4. What I did not check

- The compiled tests of K and G were not run; they are read, and the last gate ran them.
- The one-library compile tests of rows 355 and 579 were not run.
- The sentences of FACTS that section 6 quotes, and the passages of the skill. I checked only that the entries listed are the entries that name the batch's rows: a script over FACTS finds the same 27 entries, and F-203 and F-264 beside them.
- The line numbers of `changes.tex` in the rungs' sections, which the reading on the landed tree takes.
- The triage's classes of the rows that the batch does not take.
- What a rung's fix does to the suites: each rung runs its suite once.

## For the curator

**What the batch does.** It fixes 54 small defects from the gap ledger, in two runs of four tasks each. Each defect has a fix of a few lines, known before the work starts. Each fix gets a test first. No task changes a line of microGPT.

- Run 1: the type checker (7 defects), the code generator (6), the library's arrays, lists and strings (8), the parser and the build (6).
- Run 2: the interpreter's evaluator (7), the interpreter's checks at load and a thread (6), characters above U+FFFF and one operator on big integers (6), the library's numbers and comparisons (8).

**What I found.**

- Every program that should fail today does fail, for the reason that the record gives. I ran 44 small programs under the interpreter. I did not run the compiled ones; I read them.
- No two tasks of one run edit the same file, except the specification's appendix, where each keeps to its own lines.
- No default of the record reverses a decision of yours.
- Four tests in the record were wrong as written. The worst: the test for a thread that throws would have hung. I gave it a form that ends by itself, and ran it.
- One example in your section did not show its defect: it was a syntax error. I rewrote it and ran it.

**The row that I took out.**

- Row 125, a `property` after a method. Properties are not built. Today such a program gets a clear message with its line. After the fix it would stop with a raw Java error and no line. So the fix helps nobody yet, and no test can show it working. It waits for the row on properties.

**Three things to know. None needs your answer.**

- microGPT's loader keeps the names in an array of strings. That array gains a bounds test on each read, under the interpreter. The record said that microGPT had no such array. No value changes, and the training loop does not read it.
- Some values that the interpreter prints become right: two comparisons (`LessThan CMP EqualTo` is `LessThan`), a string search, and a pattern in `typecase`. For the pattern `(first, ZZ32)`, an older open question remains: may a name that nothing declares stand there at all? This batch does not answer it.
- One of the team's tests is respelled, `f()` to `self.f`, so that it checks what its name says.

**Questions.** None.

Nothing stops the launch.
