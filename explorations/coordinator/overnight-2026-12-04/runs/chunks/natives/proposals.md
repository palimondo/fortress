<!-- The writer's proposals for the re-sort's chunk "natives", 2026-12-04: for each entry, where each claim of its old text stands now, by the claim numbers of plan.md, the claims kept for a receiver's chunk, the departures from the map, the sentences added with the decision that each changes, and the questions; each entry's whole new line is in clean.txt and in proposals.apply or splits/. -->

# Proposals for the chunk "natives"

Files: `proposals.apply` (27 entry lines, 1 merge), `splits/F-299/` and `splits/F-308/` (each a kept line, one new entry and its repoints), `proposals.rewrite` (R-845, R-885), `repoint.md`, `concepts.md`, `clean.txt` (31 lines: the 27, the two kept lines and the two new entries). No `proposals.add`: no new row is needed. Nothing was run; every settlement is a bounded read, most of them the assessment's.

Lengths: the 30 old lines hold about 42,100 characters; the 31 new lines hold about 40,100. `record.py check` gives each entry's length.

**An urgent repoint.** `tools/revival-page/update.py` reads the count of the bindings from F-299's opening by a pattern. The count moves to F-32's body, so the tool fails until it is changed as `repoint.md` says. If the coordinator prefers, the count can stay in F-299 for this run. That keeps the tool working, but it goes against the map and against "no number in an opening".

## Claims kept for a receiver's chunk

Each claim below stays in its giver as its own sentence until the receiver's chunk lands. The applier then cuts it by these words, and repoints each line that cites the giver for it.

- F-301, kept until the chunk runtime lands, then F-11: "Escape analysis then removes every temporary box, a helper's result passed into another helper among them, and one box stays per assignment to a mutable variable per iteration: 16 bytes for a `ZZ32`, 24 for an `RR64`." and "The library's form and the prelude's allocate the same." The sentence "Observed once, ..." is copied, not cut. F-40 and F-11 cite F-301 for these.
- F-328, kept until the chunk numerals lands, then F-123: "`Object.asString` is `self.ilkName`." and "Walk's ilk names each type by its own name, also inside static arguments, tuples and arrows (`interpreter/glue/prim/ObjectPrims.java`): `ZZ32`, `ZZ64`, `ZZ`, `NN64` and `RR64` are objects of those names (F-379), and a string object keeps its own name, though walk instantiates a generic at its trait (F-344)." Claim 5, the objects of those names, goes with claim 4 as its condition, against the map, which keeps it in F-328. `tests/AnyNativesIntrinsicWalk` asserts that ilk text, so it and `rung-any-carrier/REPORT.md` are copied.
- F-333, kept until the chunk runtime lands, then F-351: "The compiled transaction keys an element of `FortressArrayStore` by array and index (`TXReadSlot`, `TXWriteSlot`)." `ArrayStoreJUTest` and `rung-array-store/REPORT.md` are copied.
- F-421, kept until the chunk arrays lands, then F-92: "The one library's `CMP` agrees with `<`, and `LEXICO` at `Unordered` follows the specification's table: a total comparison gives itself, and `EqualTo` gives `Unordered`." Its source `comparison.tex`, its test `LexicoUnorderedWalk.fss` and the report are copied.
- F-421, kept until the chunk comprises lands, then F-21: "`Maybe` has the getter `isNothing`, as the specification gives." Its test `MaybeIsNothingWalk.fss` and the source are copied. For that chunk's judge: F-21's opening ("The February 2011 Working Draft's bare `Nothing` ...") does not lead to `isNothing`, so the claim needs a new entry there, or a removal by the decision test.

## F-24

- Claims 1, 3, 5, 6 stay. Claim 2 stays without "R-347, fixed" (its tests carry it); F-132 gets its subject. Claim 4 now points to F-312 alone, the owner of division by zero on the five types.

## F-301

- Claim 1 is the opening. Claims 2 and 3 stay; the line numbers are cut, and "now" is cut. Claim 4 is removed, as the map says. The decision looked for was a worker who changes how a native is called today; the trait-era call chain is gone, and no live file cites it. Claim 5 stays in the body beside claim 8's limit, which P-162 and F-40 rely on. Claims 6 and 7 are kept for F-11 (above). Claim 8 stays and is copied.

## F-395

- Claims 1 to 6 stay, with the line numbers replaced by `forObjectDecl1`, `isNativeNumberObject` and `Reflect.fss`'s two top-level variables, and "still" cut. Claim 4 is kept: a worker who repairs R-1082 decides by it where the refusal has sites.

## F-32 (takes F-299's claims 2 and 10)

- Claim 1 stays: the opening without its number, and the body with the count. Claim 2 stays.
- Claims 3 and 4 are kept whole, against the map's cut, as one measurement at `a1f8c4b8b`. `PLAN.md:65` cites F-32 for the whole split (154, 59, 158, 36, 42), and lines 66, 71 and 73 for the 23, the 36 and the 42. The first round kept only part, which the cold reader could not sum to 449; the fix round restores the 154 and the 158.
- Claims 5 and 6 stay; F-330's pointer is now F-332. Claim 7 stays, its referent "the 42" now defined by the kept part of claim 3.
- Incoming, F-299's claim 2: "Counted on the library of `a2fdc0b4b`, 373 of the one library's 401 live bindings name a helper", with what the count reads. This is settled by the assessment's count over the library, which agrees with `rung-number-objects/REPORT.md`. `a2fdc0b4b` is the last commit that changed `Library/` or `ProjectFortress/LibraryBuiltin/` (`git log -1`), in place of the batch handle of the first round. F-299's claim 10: "The other 28 name glue classes, `Reflect`'s". Its report pointers (rung-number-objects, climb-batch-28's record) come with it.
- Settled: the citation of `CLIMB-BATCH-23.md` holds; "On the new base" and "The count" are paragraph leads, not headings.
- The opening states the subject that P-58's pointers to F-32 need: what a binding names, and why the compiled path cannot use a glue class.

## F-293 (takes F-321's claim 5)

- Claims 1 to 5 stay. P-37 gets its subject.
- Incoming: "`CompilerSystem.fss` imports `systemOps`' `getArgs` and `getProperty`", read in the file, with "still" cut. Its bearing on whether `CompilerSystem` goes at the switch-over is not written: no source states it.

## F-298

- Claims 1, 3 to 5, 8 to 11 stay. Claim 2's cut-off pointer now gives P-58's subject.
- Claim 6: R-849 is CONTESTED (class `deliberate`). It is now its own sentence, a limit with the words that the choice is open. R-865 keeps "an object expression's method": `BuiltinPrimitiveRewriter.decl` handles no `ObjectExpr` (assessment), so R-865's row needs no change while the entry keeps it.
- Claim 7: R-882's restated claim (one static flag of the newest repository; `fortress parse` and `fortress api`) is cut to the bare verdict "The rewrite runs only after a compile in the same JVM (R-882)". R-883 stays a bare verdict.
- Claim 8: "their limits (R-885, R-886)" is cut to "their limits", since F-308 names both rows.

## F-299, split (`splits/F-299/`)

- Claims 1, 3 to 8, 11 and 12 stay in the kept line. Claim 3's cut-off pointer now gives P-58's subject.
- Claim 8: "R-864, R-551 and R-846" made "R-864, R-928, R-846 and R-877", the four that the skill's `interpreter.md`, "Natives", names. R-928, a program's object that extends a carried trait (siblings R-551), is the case that the R-551 pointer stood for.
- Claims 2 and 10 move to F-32 (above), with claim 12's report on the count (`rung-number-objects`) and `climb-batch-28/RECORD.md`.
- Claim 9 is split, against the map's cut. The 373 by type, with an entry for each family, is removed: each family's entry gives its own count. The decision looked for was a worker who checks a family's bindings, and that worker reads the family's entry. The string family's part is cited by live files (`review-queue.md` items 310 and 364, `:881`, PLAN line 66, P-162) and is held by no other entry. So it becomes NEW1, "the string natives", whose opening names the five top-level natives that a search looks for. F-299's opening (the loader) and F-32's (the count) would not lead a reader there.
- NEW1 takes the string tests `NativeHelperStringRopeWalk` and `NativeHelperFamilyStringCompiled`, and `rung-string-natives/REPORT.md`. `NativeHelperCarriedSelfFlatStringWalk` stays with the loader (claim 7), and so does `NativeHelperNonFlatStringWalk`, a refusal test of the loader (a helper parameter declared `String`), which tests no binding of the library.
- Added to NEW1: "The overload over `String` is a `typecase` on `asFlatString` with a `fail` in its `String` arm, a default of the rung's judge that can be undone (`rung-string-natives/REPORT.md`, "Decisions", item 1)". It changes a decision: a worker who adds a string native follows the form. Review-queue item 310 names it the judge's default inside P-58.
- F-299's other citations, for the loader, keep it (`repoint.md`).

## F-303

- Claims 1 to 4, 7 and 8 stay; the opening keeps claim 3 alone. Claim 5 (the 61, named) is removed, as the map says; the report holds the list. The decision looked for was a worker who changes one of `RR64`'s bindings, and that worker reads the report's table. Claim 6 ("F-299 counts ...") is removed. The decision looked for was a worker who moves a binding, and the count's owner (F-32) is not needed to change `RR64`.

## F-306 (gives claims 3 and 6 to F-312)

- Claims 1, 2, 4, 5 and 7 to 9 stay. The counts 26 and 22 leave the opening; they are the rung's subset (the objects hold 34 and 31 strings), kept as stated with their report. R-348 gets a few words.
- Claims 3 and 6 move to F-312 ("`ZZ64`'s `longOverflowingDiv` and `ZZ`'s `div` raise `DivisionByZero` too"). `ZZ64DivisionByZeroWalk` and `ZZDivisionByZeroWalk` move with them, and `rung-natives-integers/REPORT.md` is copied.

## F-307

- Claims 1 to 5, 7 and 8 stay. The opening names the eight bindings in place of "the small rest", a handle of the count. Claim 3's line numbers are replaced by `NamingCzar.fortressTypeForForeignJavaType`, its three-argument form. Claim 6 is removed: NEW1 of F-299's split holds the string natives. `review-queue.md:328` cites F-307 with R-857, which stays.

## F-308, split (`splits/F-308/`)

- Claims 1, 3, 4 and 8 to 10 stay in the kept line. Claim 3's "nor does `self` in a generic owner" is settled as a limit with no row: no binding over these types has a generic owner (read in `BuiltinPrimitiveRewriter.header`), and the entry now says so.
- Departure from the map: claims 2, 5 and 7, and the first half of claim 6, go to NEW1, "every native binding of `NN32`, `NN64` and `Char` names a helper", not to F-323. F-323's opening (mixed operand types) would lead no reader who looks for `NN32`'s bindings to them, as the assessment found. F-303 and F-310 already hold such family entries for `RR64` and `RR32`.
- NEW1's counts are read today in the objects: `NN32` 31, `NN64` 32, `Char` 41. The old "`NN64`'s 30" disagreed with F-299's 31; it is resolved as the assessment read it. The extra binding is the getter `asNN32`, F-331's. "100" and "93" are kept as climb batch 27's count, since `PLAN.md:642` cites F-308 for the 93 (`splits/F-308/repoint.md`).
- Claim 7's "`NN64`'s getter `asRR64` among them" goes to F-311, which owns the getters `asRR64`. This departs from the map, because a reader looks for that getter in F-311.
- The second half of claim 6 (`NN32`'s and `NN64`'s `DIV`, `REM` and `MOD` by zero) goes to F-312, as the map says, with `NN32DivisionByZeroWalk`, `NN64DivisionByZeroWalk` and `rung-natives-hard/REPORT.md`.
- The guards (claim 9) go to NEW1, except `NativeHelperTransferCompiled`, which stays, and `NativeHelperFamilyAsFloatCompiled`, which F-311 lists already. Claim 10 is copied.
- R-885's notes named F-299 and F-308: `proposals.rewrite`.

## F-309

- Claims 1 to 7 stay. The opening keeps claim 1; claim 2 is in the body. Settled: claim 4 holds by reading (`NamingCzar` reads a special type by the helper's method name, never by the binding).

## F-310

- Claims 1 to 3 and 5 to 9 stay, except claim 7. Claim 4 (the shared helpers) is removed, as the map says. The decision looked for was a worker who changes one of `RR32`'s helpers, who reads the report. Claim 7 ("F-299 counts") is removed. `StaticNativeApp.java:65` is replaced by `javaFor`.

## F-311 (takes `NN64`'s getter from F-308's claim 7)

- Claims 1, 2, 6 and 7 stay; the opening states what the six getters share.
- Claim 3 now names its source as the revival's revised specification following P-165, written after P-165 by `dad1b1c96`, with its section ("Rational Numbers"), not its line.
- Claims 4 and 5 are removed, as the map says (history: the team's `Float`, the helpers new). The decision looked for: none; the getters' helpers are named.
- Incoming: `NN64`'s `asRR64` on `simpleUnsignedLongArith.unsignedLongToDouble` (read in `NN64`'s object). Its test is the `NN64` guards, which check each of `NN64`'s bindings (F-308's claim 5).

## F-312 (takes from F-306 and F-308; keeps its claims 1, 3 and 6)

- Claims 2, 4, 5, 7 and 8 stay. Claim 5's "the compiled library's class" is made "the exception class of the library in use", F-336's words.
- Departure from the map: claims 1, 3 and 6 (`REM` and `MOD` name helpers; the ten bindings; the 626 pairs) stay here, not in F-323. The new opening names `REM` and `MOD`, and F-323's would not.
- The opening now states what all its claims share: `DIV`, `REM` and `MOD` at a zero divisor on the five types. It covers the claims that come in from F-306 and F-308. F-421 stays beside it for `DIVREM` and `DIVMOD`, as the map says.

## F-314

- Claims 1 to 7 stay. The opening's limit (`ZZ`'s `CHOOSE` out of range) and its count go to the body. Claim 2's bare list gets its subjects.
- Claim 4 is rewritten as R-75's verdict: the prelude declares `nanoTime` at `RR64`, so its type differs between the paths. The old sentence stated the half that works and cited the row as if that half were the defect.

## F-321 (gives claim 5 to F-293)

- Claims 1, 3, 4 and 6 to 9 stay. "Against the interpreter's prelude" is made "Where it checks the one library", the record's term.
- Claim 2 is settled as a limit, not a new row, against the map's "no row named → new row". The whole-class reading is the team's: `ForeignJava.recurOnClass` is unchanged since the team's commit `5a68404fd`. No binding of the one library names `systemOps`. Added: "The whole-class reading is the team's: ... (F-309)". It changes a decision: no worker files a row for it.
- Claim 5 moves to F-293.

## F-322

- Claims 1, 2, 5 and 6 stay.
- Claim 3 is settled as a limit, against the map's new row. Both tables are the revival's own, and no binding of the one library declares a helper parameter `String` (`reviews/string-natives-2026-11-05.md`, item 15). Added: "No binding of the one library declares a helper parameter `String`, so the difference has no site." It changes the decision to file a row.
- Claim 4 is stated as its source's consequence (item 15, finding 6): the compiled path must flatten as walk does, and that is neither designed nor probed. `review-queue.md:847` (item 360) cites it.

## F-323

- Claims 1 to 3, 5, 6, 8, 10 and 11 stay; claims 4 and 7 are gone at the base. Claim 9 ("F-299 and F-32 give the counts") is removed. The decision looked for was a worker who changes one of these natives, which the count does not touch.
- The opening states what its claims share. It takes none of the claims that the map sent it (see F-308 and F-312). P-165 and P-162 get their subjects.
- Settled: P-165's getter exists, and R-872's low bits are F-420's fix.

## F-327

- Claims 1 to 3 and 6 to 9 stay. The line numbers are cut, and the private functions are named by file.
- Claim 4: "Ten new helpers and five existing" is removed (history; the decision looked for was none). "Every value of the walk guard is the glue's" stays as evidence.
- Claim 5 ("the 16 bindings count among F-299's 373") is removed. The decision looked for was a worker who checks a shift or power binding; the count's owner adds nothing.
- Claim 7's bare pair is given its subjects.

## F-328 (claims 3 to 5 kept for F-123)

- Claims 1, 2, 6 and 7 stay. `ObjectPrims.java:48-52` is cut. Claims 3, 4 and 5 are kept until the chunk numerals lands (above).

## F-330, merged into F-332

- Claims 1 to 7, 9 and 10 become sentences of F-332, the writer beside the reader. Claim 6, the worker's choice, is marked by its few words and its report, with its reasoning left there. No `deliberate` row holds it. Claim 8 (the line cites) is removed, as the map says.
- `PLAN.md:71` and `review-queue.md` items at `:863` and `:876` cite F-330: `repoint.md`. P-164's pointers are repointed by `record.py merge`.

## F-332 (takes F-330)

- Claims 1 to 7, 9 and 10 stay. The opening states what the reader and the writer share. Claim 6's batch handle is cut to the judge's pointer.
- Claim 7's "on both paths" is scoped to what the tests show: walk, and the compiled path against the prelude. Under the selection only `FileNotFoundException` is tested (`OneLibraryCatchHelperRaises.test`, F-336).
- Claim 8's "F-299 counts the bindings" is removed; its F-336 pointer stays.

## F-333 (claim 4 kept for F-351)

- Claims 1 to 3 and 5 to 12 stay. Claim 2's "now" is cut, and P-84 and P-85 get their subjects. Claim 9's "(F-299 holds the count)" is removed. Claim 10's batch handles are replaced by the report's "Decisions", item 9, which names the reader's and the writer's glue classes left in the same way. Settled (assessment, by grep): those glue classes stay, and no file names them.

## F-336

- Claims 1 to 5, 7 and 8 stay. Claim 6's `Utility.java:40-70` is replaced by `Utility.singletonException`. "still" is cut. Settled: R-1103 is FIXED; claim 3 holds under either library.

## F-337

- Claims 1 to 6 stay; the line number is replaced by `InstantiatingClassloader.mustUseSystemLoader`.

## F-106

- Claims 1 to 6 stay. The opening keeps claims 1 and 2. Claim 3, the defect, goes into the body as a bare verdict with R-368.
- The skill's `compiler.md:129` says the opposite of claim 2: `concepts.md`, "For the skill writer".

## F-421 (claims 1 and 4 kept for F-92 and F-21)

- Claims 2, 3, 5 and 6 stay; the opening states `DIVREM` and `DIVMOD`. P-37 gets its subject. Claims 1 and 4 are kept (above). Claims 7 to 9 stay and are copied.

## F-180

- Claims 1 to 5, 7, 8, 10 and 11 stay. The count "four" leaves the opening for the body.
- Claim 1's row is R-845, settled against the map's "no row named": R-845 holds the walk verdict. R-845's notes named "F-180's gap 3" and are rewritten (`proposals.rewrite`).
- Claim 6 is removed, as the map says. F-336 holds how a helper's raise is named, and claim 7 now points to it.
- Claim 9 is removed, as the map says. The count of 50 was read before `simpleIntLiteralArith.java` was deleted (`a26e74f5c`). The decision looked for was a worker who would give a helper compiled-path classes, and claim 8 decides that.
- The gap-5 patch, removed from the tree by `fc89ee7a5`, is cited by `git show`, as R-884 cites its shims. The line numbers are cut.

## F-183

- Claims 1 to 6 stay. Claim 1, the opening, is scoped to the compiler's prelude: under the selection, the one library's arrays compile over `FortressArrayStore` (F-333). Added for that reason: "Under the one library's selection, its arrays compile over `FortressArrayStore` (F-333)." It changes a decision: a worker who needs an array on the compiled path.
- Claim 5 is settled as a limit, not a new row. The skip is the team's `SignatureParser.unsayable` ("We can't represent bytes, shorts or arrays yet"), and F-106 owns it, now with a pointer.
- Claim 4 keeps the probe's `StringVector` case, which R-408 does not name.

## Rows (`proposals.rewrite`)

- R-845: "F-180's gap 3" made "Gap 3 of `perf-probes/prelude/natives-shape.md`, section 1". "as P-58 takes for the library" made "the library's form", since a rewritten row names no `P-N`. Three paths are shortened to keep the notes under 700 characters (they were over 700 with the new words). Row: about 1,020.
- R-885: "(F-299)" and ", as F-308 states it" cut. Row: 990.

## The fix round, from `check.md`

Each point of `check.md` is fixed, with the wording that it proposes unless this list says otherwise.

- F-24: "`DIV`, `REM` and `MOD` by zero".
- F-301: "Once the calling code is hot"; "an `invokestatic` of `method` in the class `native.pkg.Class`".
- F-395: the R-1082 sentence says that the refusal reaches such a type's name; the opening says "needs to name".
- F-32: the 449's split is whole again; the count of 373 is dated by `a2fdc0b4b`; "now" cut; "MicroGPT's `nanoTime`"; the 36 "need more than a new helper"; `args` points to P-170 for the building and F-337 for `programArgs`.
- F-293: P-37 does not decide whether `CompilerSystem` goes at the switch-over; that waits on the curator (review-queue item 319), and until then nothing deletes it.
- F-298: "`fortress parse` and `fortress api` rewrite only after a compile in the same JVM (R-882)".
- F-299 kept: R-928 added to the departures; `NativeHelperNonFlatStringWalk` back among the refusals.
- F-299 NEW1: the `typecase` form marked as the rung's judge's default that can be undone; the test above left out.
- F-303: the 61 are listed in `rung-number-objects/REPORT.md`; the `Float` sentence says that the team's name is gone and a binding over it is refused at load.
- F-306: the opening names the arithmetic, comparison and bit bindings; "29 existing helpers ..., which the compiler's prelude binds". Not the check's wording "the 48 that `rung-natives-integers/REPORT.md` moved": that report's title gives `ZZ64`'s 20 and `ZZ`'s 16, 36 in all. So the body says "48 of the objects' bindings, 26 of `ZZ64` and 22 of `ZZ`", the old entry's count, with no report named for it (a question below).
- F-307: "name transfer helpers themselves (F-308)"; "as the getters that keep the low bits do (F-331)".
- F-308 kept: the generic owner's limit reworded; the pointer to the new entry replaced by the four compiled guards' names, so the kept line needs no number written in after the split.
- F-308 NEW1: the counts reconciled (100, less F-307's three and F-331's `asNN32`); "93 that the guards check"; "a helper that reads its operands unsigned, or as characters"; the batch handle replaced by the record's file.
- F-311: the opening names the six types; `NN64`'s getter is tested by `NativeHelperFamilyUnsignedWalk` and `NativeHelperFamilyUnsignedCompiled` (grep: the `NN64` guards do not name `asRR64`).
- F-312: the `DIV` sentence is scoped to walk and names all five types, `ZZ32`'s included, with `ZZ32DivisionByZeroWalk`; the 626 pairs sentence says what was printed.
- F-314: "in the one library"; "none of which holds static state".
- F-321: "every public method".
- F-323: the opening says what the natives share (no bare helper reaches them); `RR64`'s power over `AnyIntegral` corrected from `Library/FortressLibrary.fss`; "`FlatString`'s `=`, and its `flatConcat` at a `Char`".
- F-327: `shiftCount` and `powCount` named as methods of the glue class `interpreter/glue/prim/ZZ32.java`.
- F-332: the compiled path's tests against the prelude named; "a choice of the reader's judge".
- F-333: "Walk's former glue classes"; "a second initialisation of an element".
- F-336: "So, as the tests show, ...".
- F-183: the one library's sentence moved after the vectors' sentences; "Each access of these vectors' elements is boxed".
- R-845: no `P-N`.
- Repoints: `review-queue.md:1342` to F-299's NEW1 and `:1343` to F-308's NEW1 (the splits' files); `PLAN.md:66`'s first citation, `brief-A.md:16` and `brief-common.md:24` to F-32 (`repoint.md`). The closed items `:1332` and `:1438` are left as they stand, with the coordinator's alternative in `repoint.md`.
- `concepts.md`: walk's world as the code reads it; bare binding; native component; descriptor class; the selection in the core; `library.md:23` for the skill writer.
- Not fixed as an entry change: F-183's claim 5, settled as a limit (below).

## Questions for the curator

None that blocks the chunk. Open:
- F-183: the team's comment on a Java array is "We can't represent bytes, shorts or arrays yet". Whether that "yet" is the team's design asking for the case, which would make the skip a defect to file, is not settled by the comment. A specification text on `import java` of arrays, or the history of `SignatureParser`, would settle it. The entry keeps it as a limit.
- F-306: the source of the count 26 and 22 (48) is not settled. `rung-natives-integers/REPORT.md` moved 20 and 16; the 48 may add later rungs' bindings, such as the remainders' and the divisors'. The entry keeps the count as it stood.

For the coordinator: whether to change `revival-page/update.py` with this chunk, or to keep the count in F-299 until it is changed (above).
