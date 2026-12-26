<!-- The entries writer's report for the record landing of climb batch 46: each change of owed.md in its four homes, with its old and new words, its meaning and the question that keeps each added sentence. -->

# The entries writer's report

Each whole new line is in `record.apply`, and each whole old line in `entries.md` or in FACTS at AT. This report gives the words that change. "Q2" is question 2 of "What an entry is". A sentence with no question beside it stood in the entry before.

**This is the text after the fix round.** The section "The fix round" says what became of each failure of `check.md` and of each point of `cold-read.md`. Where an item below gives words that the fix round changed again, it gives the last ones.

**What was not checked.** This session could not start `record.py`, `ledger.py`, `words-subset.py` or `checks.sh`: each start of Python asked for an approval that nobody was there to give. `checks.sh` passed the files of the first round. The files as they stand after the fix round have gone through no tool. I ran no program. What a program does is the review's, a row's or the sorter's observation. What the code does I read at the places that a changed sentence names.

**The new numbers.** The entries and row 1442 cite the new row of `rows.add` as R-1853, the number that `ledger.py` gave it in round 1. If another row is added before it, the number has to follow in F-278, F-443 and row 1442. `record.apply` holds two new entries, F-?1 (the demos compiled) and F-?2 (what a string's operations answer). PLAN.md:227, the routing writer's, takes the number of F-?1 once it is given.

**The file `cut-only.txt` is not written.** P-188 and P-189 only lose line numbers. But `words-subset.py` reads a backtick as part of a word, so by its source it would call the new "fsi`" and "fss`" added words, and fail them.

## The pass on FACTS: line numbers

In each of these entries line numbers of files gave way to the name of the method or the section. I opened each place in the tree at AT to find the name. Meaning: unchanged by these cuts in all of them. The fix round reworded some of these entries further, and there it says so.

- **C23, F-333.** Five lines of `Library/FortressLibrary.fss` cut. The sentence names the objects.
- **C32, F-483.** Five places cut. `overloading.tex:145-146` is now "Applicability to Named Functional Calls".
- **C34, F-492.** Four places cut. `FortressAst.scala:643` is now `SId` in that file.
- **C35, F-493.** Five places cut.
- **C51, F-140.** Three places cut. The loader's stamp is now `MethodInstantiater.visitMethodInsn`.
- **C66, F-350.** `CompilerLibrary.fss:357-396` is now `gen` in that file.
- **C72, F-373.** Two places cut. `label.tex` holds one section.
- **C76, F-383.** `GraphRepository.java:939` is now `syntaxExpand` in that file.
- **C83, F-456.** `CodeGen.java:8576` is now `CodeGen.openedSizeTable`.
- **C87, F-525.** One place cut. The body's first sentence no longer repeats the opening: "It is not `JVM_BYTECODE_VERSION`, the version of the code generator and the class loader (F-521)."
- **C89, F-549.** One place cut.
- **C91, F-556.** Six places cut. The desugarer's use of the mark is now `DesugarerUtil.gensym`.
- **C92, F-557.** Three places cut, two of them now `NamingCzar.makeInnerClassName` and `NamingCzar.gensymArrowClassName`.
- **C95, F-562.** Seven places cut. A second pointer to `AmbiguousInstanceError`, after the quoted message, went with them.
- **C96, F-563.** Nine places cut. `traits.tex:584-591` and `:555` are both in "Method Declarations".
- **C97, F-564.** Five places cut.
- **C99, F-567.** Four places cut. "the four at `:33-36`" is "the four on `asDebugString`", and the interpreter's suite is named by its class, `SystemJUTest`.
- **C100, F-572; C101, F-574; C104, F-602.** One place cut in each.
- **C105, F-603.** Three places cut.
- **C118, F-18.** Old: "read in the code (`InstantiatingClassloader.java:471-495` at `21e272587a`)". New: "read in the code". The entry names the method, `readAndExpandGenericThing`, which stands in the tree.
- **C126, F-282.** One place cut.
- **C129, F-487.** Six places cut. The entry names the declarations.
- **C136, F-504.** Three places cut. `declarations.tex:533` is now "Reach and Scope of Declarations".

## The pass on FACTS: the form

- **C37, F-503.** The opening told how the checker does it. New opening: "A compiled call of a generic functional method runs also where a static argument has the name of a static parameter of the method or of its type." The substitution and the renaming follow under "How it works". Meaning: unchanged.
- **C48, F-106.** New opening: "The native-wrapper generator writes a wrapper for each method of a class that `import java` names, except for the few kinds of method that it skips." What it skips, and who refuses what with which message, are sentences of the body. "in compiles of climb batch 38b's rung M and its skeptic" is "in compiles". Meaning: unchanged.
- **C53, F-180.** Old opening: "`import java` is wired on walk through `ForeignComponentWrapper` and `ClosureMaker`, but gaps stop it and no test uses it." New: "Walk does not run a component with a written `import java`, though `ForeignComponentWrapper` and `ClosureMaker` are there for it." Three gaps come next, each with what goes wrong: a second import from one Java package, the closure, a helper's raise. Q2: a repair begins there. Their ground is `perf-probes/prelude/natives-shape.md`, section 1, and for the first two the code (`Driver.ensureApiImplemented`, `ClosureMaker`, R-845). The count of the probe's patches is cut. The probe's gap at the reference to a foreign name is out: see "Not in owed.md". Meaning: changed, by that gap.
- **C56 and C211, F-290.** Cut: the comparison with climb batch 22's code, the five components that left the list, and the machine, the boot and the seconds. The probe's report holds them in 1.2, 1.3 and 1.7. Old: "Each count is a floor: a crash hides the checks after it, the checker stops a block at its first failing statement (R-474), and the export check names only a trait's first differing member." New: "Each count is a floor. The checker then stopped at errors and crashes that it goes past now (F-42), so today's driver would give other counts, which nobody has taken. And the export check names only a trait's first differing member." Q3 for both. Meaning: changed for C211. Ground: F-42; `rung-every-error/REPORT.md`, section 1; `ExportChecker.equalListMembers`, by `check.md`.
- **C68 and C220, F-354.** "Two cold compiles" is "Two compiles". Added: "whatever jars the caches folder holds (`compiler/codegen/ComponentFactsJUTest`, `testAClassFileIsTheSameWhateverJarsAreThere`)". Q2 and Q4. Two line numbers are now `VarCodeGen.TaskVarCodeGen` and `ByteCodeWriter.writeJarredFile`. Meaning: wider, since a condition fell with R-1610.
- **C71, F-372 merged into F-455.** Two claims moved to F-455, with their tests and the report's section: a method that an imported api's trait declares without `abstract` has its body in that trait's class, also where the trait is not first; and of a method reached along two paths the lower declaration runs. Q2. A third claim moved to F-483, which owns what the overloading check compares of a dotted method: "Two inherited declarations of equal parameter types are no duplicates where the type that declares the one lies strictly below the type that declares the other, also where the traits are self-typed and generic: the lower one is the more specific by its receiver (`lowerByReceiver`; ...)." Q2, and Q4 for its two tests. F-455 points there. Ground: `OverloadingChecker.scala`, the comment above `declaredArrows`. The merge's note names what was not carried over. F-372 is cited in FACTS by its own line alone, so `record.py` has no pointer of another entry to move. Meaning: the too wide opening goes, and the rest is unchanged.
- **C78, F-404.** New opening: "In a worktree seeded without the base build's `ProjectFortress/build-one`, the first `ant` target makes every entry of the caches anew." Q2. The body names the three folders that `seed-worktree.sh` copies, and what the first target prints with the copy and without it. Meaning: unchanged. The rule, to seed with the script, is C314's.
- **C79, F-408.** The opening ends after "coerced or not". "It refuses a call that no rule decides, 'Ambiguous call', ..." is the next sentence. The two passages of `overloading.tex` are both in "Meet Rule". Meaning: unchanged.
- **C86, F-521.** "no class falls back to the old verifier" left the opening. The body says that at version 69 there is no fallback. "(red before the change that brought the two, green after it)" is cut. Meaning: unchanged.
- **C88, F-547.** The loader's refusal is a sentence of its own after the opening. Three line numbers cut. Meaning: unchanged.
- **C93 and C222, F-558.** Old: "`CodeGen.generateMainMethod` writes it by the same pair, after the class of the program's own component is initialized (F-348)". New: "`CodeGen.generateMainMethod` writes it by the same pair. `MainWrapper.main` calls it after the class of every component that the program uses is initialized (F-348)." Meaning: changed. Ground: F-348; `rung-parts-that-fit/REPORT.md`, section 1.
- **C94, F-561.** The sentence on RESULT and FIELD moved from "Limits" to the roles. "Limits" begins with the dispatch method's parameters. Four line numbers cut, one now `OverloadSet.overloadedDomainSig`. Meaning: unchanged.
- **C98, F-565.** "the tests that the other rungs of climb batch 42b edited" is cut, and the list opens "So these stay in `compiler_tests/`, among others: ...". The plan's lines are now its section, "The move's rule, for M1 and M2". One line number cut. Meaning: one reason less, by the cut.

## Made false or stale in FACTS

- **C203, F-278.** Old: "A tuple type whose element types are all `Index` types is an `Index`, outside `Object`, on both paths." New: "For the compiled checker and for walk, a tuple type whose element types are all `Index` types is an `Index`, outside `Object`. The compiled run time does not know this. Compiled, `typecase (1, 2) of Index` does not match, and a dispatch runs a declaration over `Any` in place of one over `[\I extends Index\]`, both without an error; where no wider declaration stands, the call dies (R-1853)." Q2. Meaning: changed. Ground: the review, 2.1.
- **C204, F-366.** The rule for an argument that holds numerals now holds "only among declarations without static parameters; where the declarations have static parameters, a numeral in a written pair, or one that an `if`, a `do` or another block gives, runs the declaration over `Any`, without an error, though a numeral alone reaches the more specific one (R-1843)". The clause on R-1843 at the end of the passage is gone. Q2. Meaning: changed. Ground: the review, 2.2.
- **C205, F-443.** The clause on R-1843 is as wide as the row. Added: "the declaration over `Any` beside one over `[\I extends Index\]`, for a pair of indices (R-1853)". "whose failing construct is not traced (R-1442)" is now "the size of a range of pairs, as `array[\ZZ32\](2, 3).indexValuePairs.size` (R-1853), at which `tests/ExportAlignedMembersWalk.fss` dies (R-1442)". Q2. Meaning: changed. Ground: the review, 2.1 and 2.2; the sorter's run (C205).
- **C206, F-671.** Old: "such a pass does not reach a class that has no template." New: "such a pass also meets the run-time descriptors of plain types, which have no static parameters, since the loader sends each of them through `Stamping.stamp` (read in the code). It reaches no other class that has no template." Q2. Meaning: changed. Ground: the review, section 8. I read the default case of the loader too.
- **C207, F-675.** `instantiateUnion` is cut from the list. Meaning: narrower. Ground: the review, section 8. I read that the method counts a `long` and a `double` as two.
- **C208, F-97.** "a listed program that fails is red unless a rung declared it leaving the list (`expectedMoves`)" is now: "A listed program that fails is red. If the rung's report says that the change meant this, the gate's judge can clear the line, and the program leaves the list with the landing. One that met its time limit stays on the list." Q2. Ground: `tools/suite-compiled/README.md`, "The step". The measurement is climb batch 46's: 608 compiles in 231 s, 590 under the one library in 215 s and 18 under the prelude in 16 s, 576 listed programs, all passing, and 16 tried ones, of which 13 joined. Ground: `climb-batch-46/gate/summary.txt`. The 608 is my sum of the two lines. The time of the whole step is cut. Meaning: changed.
- **C209, F-183.** Old: "A native helper cannot take a Java array, since the wrapper generator skips such methods (F-106, the team's limit)." New: "Against the prelude, a Java method that a written `import java` names may take or give an `int[]` or a `String[]`, as a `ZZ32Vector` or a `StringVector`; a `builtinPrimitive` binding takes neither (read in `NativeTypes`). Against the one library no Java array has a row, and the import is refused (F-106, which methods of an imported class get a wrapper)." Q2. Meaning: changed. Ground: F-106; the two tests that C209 names; `compiler/NativeTypes.java`, `Use.IMPORTED`.
- **C210, F-629.** The opening keeps the linked program alone. Added: "A program that was only compiled runs with what the names of its components mean now; if the parts of either program do not fit together, `fortress run` refuses it (F-673, what a run compares)." Q3; the conditions are F-673's (Q1). Meaning: changed. Ground: F-673.
- **C212, F-348.** Added: the start of `a390230655` beside its base, 3.10 s and not 2.83, 0.63 s and not 0.60. The base initialized the program's own component alone. How much of the difference is the initialization is not measured, and the code also loads 163 small interfaces that the base does not have. Q2 and Q4. Meaning: a measurement more. Ground: the review, section 5; R-1797, for what the base initialized.
- **C213, F-508.** The opening names no commit and says "about 9 to 10 ms". The figures of `a390230655` and of its base come first, then the earlier ones. Q2. The new figures are the fastest step of the whole run, and the earlier ones the fastest of steps 100 to 300. The entry says so. Meaning: changed. Ground: the review, section 5.
- **C214, F-283.** "On the compiled path, one of them is on record: ..." is now "How they fare compiled: F-?1." The new entry F-?1 holds the six demos that run, the components that stop the others, and the two with no useful message (see "Not in owed.md"). Meaning: changed. Ground: the review, section 1.
- **C215, F-433.** Added: "and of two generic declarations it runs the narrower one, also where the written argument breaks that one's bound", with `XXXStaticArgBeyondNarrowedBound`. The limit now reads "run with one plain and one generic declaration, and compiled with two generic ones too, each at a type argument". Q2 and Q3. Meaning: changed. Ground: R-1257.
- **C216, F-78.** Old: "every instance at an intersection type dies as it loads (R-559)". New: "a program dies when it reads the run-time type descriptor of an instance at an intersection type, which can be long after its start (R-559)". Meaning: changed. Ground: R-559.
- **C217, F-386, and C218, F-639.** "dies as it loads" is "dies when the run reads the type's descriptor". Meaning: changed. Ground: R-559.
- **C219, F-347.** Old: "the component's class dies as it loads (R-1754)". New: "the program dies at the call that needs the numeral (R-1754)". Meaning: changed. Ground: R-1754.
- **C221, F-442.** Added: "in an object expression's method the checker does not find another method that the expression alone declares, where walk runs it (R-1846)". Q2. Meaning: a limit more. Ground: R-1846.

## POSITIONS

- **C179, P-186.** `defining-generators.tex:62-81` is now "Use and Definition of Generators" of that file. The decision, its reach and its requirement, before and after: one run-time knob for the grain, read on both paths, which the scalar ranges, the strided ranges and `mul` take.
- **C180, P-188.** Cut only: five line numbers. Before and after: the comparison's flip is named `CONVERSE` in the one library, and `INVERSE` is renamed everywhere.
- **C181, P-189.** Cut only: eleven line numbers. Before and after: the comparisons' meet is named `SQCAP` in the one library, and `SYMMETRIC_PARTIAL` is renamed everywhere.
- **C223, P-39.** Old: "The count stops where the checker crashes or meets an error that it cannot get past; the distance counts every error, over all apis and components". New: "The count holds the errors that a programmer is shown of `FortressLibrary`; the distance counts every error, also those that only follow from another, over fourteen components and their apis". Old: "on the three faults that F-53 names". New: "on the two faults that F-53 names". Before and after: every batch's gate measures the checker count, its total never turns the gate red, and until the switch-over the gate also measures the distance, in a stage that only reports. Ground: F-42, F-53.
- **C224, P-175.** Old: "(`CodeGen.genParallelExprs` joined on the normal path only;". New: "(it joined on the normal path only;". Before and after: a compiled call's arguments run in parallel where the analyzer judges them worth a task, and the one library's range stops its split at a grain.

## The ledger

- **C240, the new row, in `rows.add`.** The review's row, shorter by the ledger's limits. I added R-1442 to the siblings and took the heading of the appendix's entry, "The index type of a subscript", for the citation.
- **C241, row 1843.** The review's text, shorter by the limits: the two declarations of the example, the case of another argument that fixes the static parameter, `held[\T\](h: Holder[\T\], x: T)`, and part of the mechanism are cut. The review's section 2.2 and the program hold the first. The row's history holds the second.
- **C242, row 773.** Added: the calls that answer in silence. The message of `p = q` is the new one. Cut for room: the line numbers of `List.fss`, that `bin/fortress typecheck` accepts the call, which the claim says, and the descriptor in the `NoSuchMethodError`.
- **C243, row 1442.** The message, the place and the sibling are new. The status stays. The class is "implementation gap (runtime)", and the specification's citation `appendices/changes.tex`, "The index type of a subscript", as in R-1853, which is the cause.
- **C244, row 699.** `OverloadSet.armResultIsCastToRange` is `OverloadSet.armResult`.

## The fix round

**The failures of `check.md` in my homes.** All are mended as it corrects them: C71, C78, C87, C98, C121, C203, C209, C210, C211, C212, C213, C214, C219, C221 and C243. C253, C255 and C287 are PLAN's, the routing writer's. `mech-1.md` has no failure.

**The cold reader's points.** Each was looked up in the code or in the report that the entry cites. "Unchanged" means that the words are clearer and claim the same.

- **F-333.** The opening, the way of `PrimImmutableRR64Array`, the `else` arm of `array1`, and the refusal at load are said in full. R-466 now says that the api calls for an error. Meaning: unchanged.
- **F-483.** The opening's grammar; what a bridge is and what would tie; what a third is; R-1048's pair in words; "accepts" for "loads". Meaning: unchanged, but for C71's claim.
- **F-492.** "Traversal" for a walk of the checker; what a gap is; `FORTRESS_LIBRARY=one` for "the selector". Meaning: unchanged.
- **F-493.** The parentheses of a gap stand in the api's tree, and those of a use in the using component's. The opening says "a macro use". Meaning: unchanged. Ground: `rung-grammar-templates-compiled/SKEPTIC.md`, "What I checked".
- **F-140.** The size with an unknown name, the parameter of unknown kind, and the one case in which the checker refuses a size read as a value. Meaning: unchanged. Ground: `Naming.refusedInstance`, `sizeOutOfKind`.
- **F-183.** What the names `RTTIv` and `RTTIc` stand for. Meaning: unchanged.
- **F-350.** What `armInLine` answers, and why a reduction's two halves can fork. Added: "a dotted call as an element never counts". Q2. Ground: `ParallelismAnalyzer`, where only `for_RewriteFnAppOnly` counts a call. Meaning: a limit more.
- **F-354.** What it is to open a value; the fields of a reference's node by their names; "one generic type" for "one schema". Meaning: unchanged. Ground: `ProjectFortress/astgen/Fortress.ast`.
- **F-455.** Who refuses (the code generator, R-1086 and R-1725), "conditional supertype" explained and used alone, and "the declaration that asks". Meaning: unchanged.
- **F-404.** The colon after "No test". Meaning: unchanged.
- **F-408.** P-60's tie in words, "kind of tie", "is reported", which body runs at R-1583, and what happens where the ranking puts some candidate above each one: the first in its order is taken. Meaning: the last says more. Q2. Ground: `DeclarationChoice.among`.
- **F-456.** What it is to open a value, and that the size is read off the first argument that carries it. Q2. Meaning: the second says more. Ground: `CodeGen.openedSizeCall`.
- **F-521.** The field of a numeral's place. Meaning: unchanged. That the reader's skill has another folder is C324's.
- **F-547.** "Open", the flag `keepConditions`, what is checked under an object's clause, the template's data (`Naming.XlationData`), and the members that walk leaves out. Meaning: unchanged. Ground: `STypesUtil.whereInside`, `clearStaticParams`.
- **F-549.** What the checker would do with an alias. Meaning: unchanged.
- **F-556.** The long sentence is three. Why `coerce_X` is named: a program can name a function after a type so. Meaning: unchanged.
- **F-561.** A type with a run-time class written by hand, for "special type"; the joined type; unboxed numbers, for "a representation rung"; the folder's whole path; the comparison of class files. The labels A13, A14 and A15 and the pair `h` are cut, since the test holds none of them. Meaning: unchanged. Ground: `Flatten.Role`; `rung-compiled-flatten-one-function/REPORT.md`, section 10 and decision 6.
- **F-562.** The tuple's element is a sentence of its own, and what the bound of 64 choices leaves out is said. Meaning: unchanged. Ground: the comment of `Functionals.ambiguousInstances`.
- **F-563.** The long sentence is six. Why the settable field is refused is added. Q3. Meaning: unchanged. Ground: `checkAccessorsBesideInherited`, `keepsOut`.
- **F-564.** P-46's exception in words. Meaning: unchanged.
- **F-565.** The library track's 69 tests are what is left, without the two of `ComparisonTest1`. Clause 5 is in plain words. 'OK (522 tests)' was a run of 178 test files with the library's fourteen compiles, and 'OK (199 tests)' of 31: the entry gave the first for the 169 and the second for the 29. Meaning: changed there. Ground: `rung-tests-move-compiler/REPORT.md`, "What changed, and why"; `rung-tests-move-other/REPORT.md`, "Before the move, and the move (step 2)".
- **F-567.** The 64 asserts are `ComparisonTest1`'s. Meaning: unchanged.
- **F-572.** The numbers of arguments that are read, what a third is, and which declaration is lower. Meaning: unchanged. Ground: `checkOverloading`, the loop over `past`.
- **F-574.** What the pawn is. Q3. Meaning: unchanged. Ground: the comment of `NamingCzar.ownName`.
- **F-603.** The class loader's reading of a name with commas, the schema, and what a call over a set with no principal member runs. Meaning: unchanged. Ground: the comment of `CodeGen.genericTemplate`.
- **F-18.** What the empty branch in `getClass` is, by F-502, and how the method stands to `Stamping.stamp` (F-671). Q3. Meaning: unchanged.
- **F-487.** The opening without "decision D", which the body gives with P-87, and P-87's rule on a loader's line. Meaning: unchanged.
- **F-504.** What the hygiene renaming does. Meaning: unchanged.
- **F-366.** The opening and two sentences. Meaning: unchanged.
- **F-629.** The two links that leave P's parts alone, and whose name a mapped api's link sets. Meaning: unchanged. Ground: `Linker.generateAliases`.
- **F-283, now F-?1.** A demo is counted at each component that stops it, and the place in `List`'s api is its `singleton`. The counts of `FortressLibrary`'s api, `Pairs` and `PureList` and the eleven that stop at their own text are the review's too.
- **F-433.** The opening keeps the one claim, and walk's reading of the bounds is a sentence after it. The long departure is three sentences. Meaning: unchanged.
- **F-639.** What the verifier takes, by what a use asks for. Meaning: unchanged.
- **F-347.** The opening; the numeral's numbers by name, three without a radix point; a program type's minus. Meaning: unchanged. Ground: `Library/FortressLibrary.fsi`, the comment above `Numeral`; `one_library_tests/NumeralMinusOnceCompiled`.
- **F-442.** The opening without "provider". Meaning: unchanged.
- **F-503.** `Bx` and `glue` are introduced. Meaning: unchanged.
- **F-290.** The four files by name, the crashes with their counts, the rest of the classifier's classes, and what the 336 count. Meaning: unchanged. Ground: `switchover-inventory/REPORT.md`, 1.2, 1.4 and 1.6; `sweep.sh`.
- **"The choice a later worker would get wrong".** Where the right rule stood after these words, they are now "What a change has to keep" or "What it means for the work": F-456, F-487, F-503, F-521, F-557, F-561, F-562, F-565 and F-574. Where the wrong choice stands after them, they stay.

**The points that I left.**

- **P-186, whether the knob is built, and P-39, the second of the two faults.** In POSITIONS I change only the sentence that a change names. F-350 and F-506 say that the knob is built. The second fault is F-53's (question 1).
- **F-565, "for M1 and M2".** These words are the heading that the pointer names.
- **F-383, why not from a `do` block; F-386, "conjunct"; F-18, "way A4"; F-282, "per-site list".** The reader could act by each and says so.
- **F-348 and F-106 against `compiler.md`.** The skill is out of date there: C323 and C335.
- **`R-466`, which of the two stores is right.** The row says what the api states. More is not settled.

## Not in owed.md

- **F-83, split** (C121, which the sort passed). The entry answered two questions that change apart: where the string types are declared, and what `left`, `right`, `rangeContains` and `IN` answer. F-83 keeps the first. The new entry F-?2, in the same section, takes the second, with `tests/StringPieces.fss` and its two reports. Q2 and Q4 keep its sentences, and Q3 the pointer from each to the other. No entry, row or PLAN line points to F-83. Ground: `check.md`, C121. Meaning: unchanged.
- **F-283, split** (C214). The walk claim stays. The new entry F-?1, in "The harness and the gate", says what holds the demos off the compiled path. Q2 and Q4. POSITIONS P-79 and PLAN.md:9 point to F-283 for walk, and stay. Ground: `check.md`, C214.
- **F-180, a gap that is closed.** The entry counted the reference to a foreign name among the gaps that stand. `DesugarerVisitor.newName` gives a name with an api the depth of the top level since `8730a86389`, which is what the probe's patch did. It is out, and three gaps are left. Found while I looked up the cold reader's point. Read in the code, not run.
- **F-558.** "`MainWrapper.main` finds it by the constant pair" is "`MainWrapper.springboard` finds it by the constant pair". The method `springboard` holds the search, read in `runtimeSystem/MainWrapper.java`. Meaning: unchanged.

## For the skill writer

- `.claude/skills/fortress-repo/references/library.md:30`: "so a tuple of `Index` types is an `Index` but no `Object`". Compiled, the run time does not know it: F-278, R-1853.
- `.claude/skills/fortress-repo/references/revival-changes.md:49`: "a tuple of `Index` types is an `Index`, so `m[i, j]` passes one index". The same limit at run time: F-278, R-1853.
- `.claude/skills/fortress-repo/references/sources.md:1527`, `:1528`, `:2154` and `:2264`: each cites F-372, which is merged into F-455. C349 does not list it.

- `.claude/skills/fortress-repo/references/sources.md:1892` and `:2270`: each cites F-83 for the implicit strided subscript `[:b:c]`, which F-?2 holds now.
- A rule that no part of `fortress-repo` has, cut from F-508: two builds are compared on one boot, in turns, by the least step of each run.

`compiler.md:72`, which cites F-372, is C317's. What the cold reader found in conflict with `compiler.md` is C323's (F-348), C324's (F-521) and C335's (F-106).

## Terms

- **part** of a program, a component's code as one compile made it: F-629.
- **hidden method**, a method that its trait's api does not declare: F-348.
- **slot**, the name and the descriptor of a JVM method that a class has to answer: F-455.
- **follow-up**, an error that only follows from another: P-39 says it in words.
- **to open a value**, to give a type or a size that a `comprises` clause leaves unnamed a fresh name for one call, and **opened size**: F-354, F-456.
- **bridge**, a method that passes a call on to another declaration: F-483, F-354, F-455.
- **third**, a declaration that covers what the two of a pair have in common, in the Meet Rule: F-483, F-572.
- **schema**, a generic type with its static parameters: F-603.
- **byte oracle**, the comparison of all class files of two builds: F-561, F-574.
- **pawn**, the tag `♙` on the name of a declaration's own method or class: F-574.
- **gap** of a grammar's template, a place that the use fills, beside the ledger's gap: F-492, F-493, F-504.
- **lifted** static parameter, one of the type's that its functional method carries: F-503.

## Decisions not taken

- **What `List`'s `singleton` meets in the 23 demos.** The review says "`List`, with `Map`", and the entry says "where `Map` is there too". I read it as a clash with `Map`'s declarations of the name, but no source says so.
- **F-348 holds the cost of the start of `a390230655`,** as the sort asks, though the review does not know whether the initialization is its cause. The alternative is F-668, which owns the interfaces.
- **Line numbers that no change names stay:** `overloading.tex:157-159`, `types-vals-vars.tex:327-340`, `Set.fss:86` and `ReflectTest.fss:175` in F-433, and `RangeInternals.fss:1341-1357`, `parallelism.tex:57-61` and `Evaluator.java:342` in P-175. Both entries have a finding, and a finding changes its own sentence alone. The alternative is the pass on both.
- **The rest of each entry of the pass.** Where the sort named a line number alone, I changed that, and in the fix round what the cold reader had marked. The alternative is to bring each of these entries whole into the order of the parts that "What an entry is" gives.
- **What is outside my homes:** the comment of `one_library_tests/XXXOneLibraryRunListOfPairsEquality.test` names the `ClassCastException` that is gone. The head of `compile-ladder/gate/suite-compiled.tsv` names `expectedMoves`.

## Questions for the curator

None.
