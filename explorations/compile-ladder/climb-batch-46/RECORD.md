<!-- The record of climb batch 46, explorations/coordinator/CLIMB-BATCH-46.md: the nine rungs E, J, P, M, A, R, S, F and C with their commits on main, what ran on the merged tree, the rows opened and closed, each skeptic's repairs, the points to report, the items for the curator and where they went, the specification, the entries of FACTS with those that stayed out and those that left, what is left for the coordinator, and each rung's revival change for the skill writer. -->

# Climb batch 46: the record

Nine finished patches of the probe session, which stand one on another, the first cut from `ad3f58c981` on `main`. All nine are on `main`, each approved by its skeptic, in the stack's order. No ruling was needed. The gather's head before its first commit is `6f6a87fc66`.

## The commits, in their order

| Rung | Slug | Branch head | Commit on `main` |
|---|---|---|---|
| E, the checker keeps the declaration that a call chose, and one function says where its code stands | `rung-chosen-declaration-kept` | `a2ed05903f` | `0336ea678e` |
| J, a check of the checked tree that counts, and a `typecase` of the right type | `rung-check-of-checked-tree` | `029419d263` | `bf2c0a0b3b` |
| P, a native operation is a node of its own, and one table says which types cross | `rung-native-operation-node` | `f5ee8d3a45` | `d51a5be512` |
| M, one plan of a class's methods in place of seven passes | `rung-one-plan-of-a-class` | `f2bdb2eb28` | `b8a0323de8` |
| A, one evaluator of a call's arguments in place of five methods | `rung-one-evaluator-of-arguments` | `e630aa1f6c` | `3bd6f4a7a1` |
| R, the run time without the compiler, and a result whose type is a union | `rung-run-time-alone` | `659ea378d5` | `1af6cf1378` |
| S, every error of a compile | `rung-every-error` | `10e0e62122` | `fdc5185712` |
| F, what a component publishes of its classes, and a run that refuses parts that do not fit | `rung-parts-that-fit` | `57d7d6f30d` | `13c2345128` |
| C, whoever compiles an expression says what is wanted, and is told what was left | `rung-place-and-form` | `99969ea8cf` | `d53c2829b9` |

One commit of the gather follows, `c2b0374e03`: four expected failures were red on the merged code. Three are plain tests now, since rung M's repair of a static argument that is a word holds for a `bool` too, and one waits for the message that it shows now. It also has the tests of R-1844 and R-1845. The code that the gate tests is `c2b0374e03`'s.

`b4129dfb62`, four files of text, is the coordinator's. It was pushed during the gather by mistake, and the nine commits with it, so none of them was rewritten.

One file conflicted, `CodeGen.java` at rung C, in the five places that the skeptics of J, A and R had named: C's text stands, with A's test `if (elements != 0)` before the call in `evalVarargs`. Each rung's `record.md` was folded into the project's record and did not land.

The record's commits: `24939d6421` (new rows, closes and rows rewritten), `eb9b03a34c` (FACTS and POSITIONS), `2bf5381899` (the specification, `INDEX.md` and the notes under `map/`), `e7a9330155` (PLAN, and two rows more), and this file's.

## What ran on the merged tree

By the gather, on the code of `d53c2829b9`, built with both libraries; nothing of it was run again.

- 614 tests of `compiler_tests` in one JVM and 79 of `one_library_tests`: the batch's own, and those with varargs, `typecase`s or ascriptions. Eight unit-test classes. The class check of both libraries: 'new: none'.
- The expected failures: 749 on the prelude, 47 on the one library, 192 under walk. Four were red, and `c2b0374e03` settles them.
- The programs that the skeptics left: `DeclaredArrowValue`, `FunctionalSelfPlaces`, `ExitNumeralInTupleAlone` and `AscribedArgument` print PASS. Of 43 programs of C's skeptic at four threads, 39 print the same under walk and compiled, and four stop as `SKEPTIC.md` lists (R-339, R-1708).
- Not done: only the tree of all nine was built, not the eight before it.

## The record's own runs

On `c2b0374e03`'s code, beside the gate, in private caches folders copied from the tree's. Nine rows rest on programs that no gated test runs, so each was run, on the one library unless another is named.

- **Another message than the draft's, so the row has the new one:** R-1690, "Can't compile =[\Any\]", and walk gives 1; R-1689, a `ClassCastException` of `Box⟦Sq⟧` to `Box⟦E#3⟧` where the drafts say `NoClassDefFoundError`; R-1430, `IncompatibleClassChangeError` at `List⟦E#22⟧`. And `tests/generatorTest.fss`, which rung J's text put under R-1481, gets errors of its own now and no longer ends in the check of the tree.
- **As the draft says:** R-1810, `VarargsBesideMoreParameters` (walk prints PASS); R-1808, `fn@6:20-42` and `Void`, under walk `ZZ32->ZZ32` and `()`; R-1669, `CastError`, and `va(7)` runs; R-368, `UnmappedNeighbour`; R-845, a `NullPointerException` after 61 lines; R-1832, three errors of `SetClosure.fss`; and R-1480's `Library/Tuple.fss`, now at `FortressLibrary.fsi:1576`.
- **Rows whose program no test holds and that the batch could have mended:** R-1001, R-1011, R-1344, R-1498, R-1507, R-1572, R-1622 and R-1698 fail as they say.
- **New,** each with its program under `record/programs/` here: `tests/objectCC_shadowTest.fss`, the other program there, is no local function's case, but an object expression's method that calls another of the expression's own (R-1846). A function that overloads an object's constructor, which the readers before the launch had met and nobody had written down: R-1847 and R-1848, at `ad3f58c981` too. The elements of a returned pair, which walk leaves as they are, are R-387's, whose line says so now (`PairReturnedWider.fss`).

## Rows

**Opened,** forty-nine and one more by the review, each open one with a place in `PLAN.md`: phase 4, "Beside the steps", on the line of its area.

| Row | Placeholder | Section | Claim, in short | Line |
|---|---|---|---|---|
| R-1800 | NEW-E-1 | 12 | A captured variable whose type is a union dies when the closure is made | closed |
| R-1801 | NEW-E-2 | 12 | An assumption at a generic trait whose static argument is a tuple type is refused | code generator |
| R-1802 | NEW-E-3 | 1 | A block of more than about 175 local variables crashes both paths | parser |
| R-1803 | NEW-J-1 | 12 | A `case` inside a `case` stops the compile | checker |
| R-1804 | NEW-J-2 | 12 | An ascription inside an ascription stops the code generator | code generator |
| R-1805 | NEW-J-3 | 2 | A `typecase` or a `label` at an arrow type does not coerce its results one by one | checker |
| R-1806 | NEW-P-2 | 12 | Walk stops at the first call of a native binding with a contract | walk |
| R-1807 | NEW-P-3 | 12 | Walk refuses a native binding whose declared result is wider than the helper's | walk |
| R-1808 | NEW-P-4 | 12 | `stringOps.typeName` names a function by its closure's class, and `()` as `Void` | code generator |
| R-1809 | NEW-M-1 | 3 | A method that no api declares is replaced by one of its name in another component's object, on both paths | code generator |
| R-1810 | NEW-M-2 | 5 | A plain method runs beside a more specific varargs one of fewer parameters | code generator |
| R-1811 | NEW-M-3 | 4 | Walk refuses a type whose instance makes two methods alike | walk |
| R-1812 | NEW-M-4 | 5 | A functional method inherited at another instance overflows the stack | closed |
| R-1813 | NEW-M-5 | 5 | Of two generic methods whose bounds alone differ, beside an inherited third, the wider one runs | closed |
| R-1814 | NEW-M-6 | 5 | Three functional methods of which an instance makes two alike overflow the stack | code generator |
| R-1815 | NEW-M-7 | 5 | Two functional methods that an instance makes alike, the more specific one with the narrower result, die | code generator |
| R-1816 | NEW-M-8 | 3 | Of two methods that no api declares, another component's object runs the wider | closed |
| R-1817 | NEW-M-9 | 5 | A call that an overridden method and the object's own narrower one take is refused as ambiguous | checker |
| R-1818 | NEW-M-10 | 5 | A method inherited through an operator parameter is held under the parameter's name | closed |
| R-1819 | NEW-M-11 | 3 | A trait `Node` with `m()` beside `m(x: Node)` does not load | closed |
| R-1820 | NEW-M-12 | 3 | Two traits that each narrow a method that no api declares: the call on an object of both dies | code generator |
| R-1821 | NEW-M-13 | 5 | A dispatch does not test a method's condition on its type's static parameter | code generator |
| R-1822 | NEW-M-14 | 5 | A functional method that an operator parameter names, declared again below, dies | code generator |
| R-1823 | NEW-M-15 | 5 | The run-time type through two traits with operator parameters lacks the upper one's arguments | code generator |
| R-1824 | NEW-M-16 | 5 | Two generic methods whose bound names their trait's parameter stop the compiler | code generator |
| R-1825 | NEW-M-17 | 2 | A condition between two static parameters that get one argument overflows the checker's stack | checker |
| R-1826 | NEW-A-1 | 12 | A function expression whose result is a tuple with a throw dies where its closure is made | code generator |
| R-1827 | NEW-A-3 | 12 | A value of a type parameter where another, its bound, is wanted dies at arrow and tuple types | code generator |
| R-1828 | NEW-R-1 | 5 | An object with an operator parameter dies at the call of its overloaded generic method | closed |
| R-1829 | NEW-R-2 | 2 | The checker crashes at a reference to a generic function whose undeclared result is a union | checker |
| R-1830 | NEW-R-3 | 2 | A name bound to such a reference is refused | checker |
| R-1831 | NEW-R-5 | 2 | An object at a union static argument is of another class than one at the equal type; a wrong declaration runs | code generator |
| R-1832 | NEW-S-1 | 2 | `SetClosure`'s `closure` and `closure2` lack a bound | library |
| R-1833 | NEW-S-2 | 1 | An error's place ends one or two columns early | parser |
| R-1834 | NEW-S-3 | 1 | An error at an operator application gives the place of one operand | parser |
| R-1835 | NEW-C-1 | 12 | A call of a closure, a local function or a method that never returns fails verification | closed |
| R-1836 | NEW-C-2 | 12 | An assignment to a variable that an api exports is dropped | closed |
| R-1837 | NEW-C-3 | 12 | An overloaded name in a tuple or at the end of a branch dies | closed |
| R-1838 | NEW-C-4 | 12 | A `typecase` without an `else` in a clause of another stops the compile | closed |
| R-1839 | NEW-C-5 | 12 | Names with types bound to an `if` of unlike tuples stop the compile | closed |
| R-1840 | NEW-C-6 | 4 | Walk: a numeral in a written pair that is one of several arguments does not choose | walk |
| R-1841 | NEW-C-7 | 7 | An assignment to several variables from unlike branches is refused | checker |
| R-1842 | NEW-C-8 | 12 | A type assumption converts a number | checker |
| R-1843 | NEW-C-9 | 5 | An `if` of numerals runs the declaration over `Any` beside a generic one | checker |
| R-1844 | the gather's | 12 | A `bool` static parameter read as a value dies | code generator |
| R-1845 | the gather's | 5 | The code generator stops at a dispatch over a type with a `bool` argument | code generator |
| R-1846 | none; the record's own | 12 | An object expression's method does not find another of the expression's own | checker |
| R-1847 | none; the record's own | 3 | A function that overloads an imported object's constructor crashes the checker | checker |
| R-1848 | none; the record's own | 5 | A function that overloads the constructor of its component's object stops the code generator | code generator |
| R-1849 | none; the review's | 3 | The one argument of a varargs parameter, an `if` of pairs in which a numeral has to convert, is refused | checker |

Placeholders without a row: `NEW-J-4`, `NEW-J-5` and `NEW-A-2`, whose programs run since rung C; `NEW-P-1` and `NEW-R-4`, mended by their skeptics. `NEW-A-4`, a pair held at `Any` beside two parameters, is R-1310's second form, whose line has its test now. `NEW-R-6`, a `case` with an arm of a type parameter, has the cause of R-1480, which has both tests now.

**Closed,** sixty, by the rung's commit: E, R-1489, R-1717, R-1782, R-1696, R-1013, R-537, R-594, R-1088. J, R-1479, R-1765. P, R-865, R-884, R-885, R-886, R-849, R-877, R-883. M, R-1464, R-1623, R-1675, R-1687, R-1688, R-1697, R-724, R-1106, R-1230, R-1244, R-1354, R-1729, R-1740, R-1741, R-1812, R-1813, R-1816, R-1818, R-1819, and by its skeptic's repair of a word's descriptor R-763, R-764 and R-1828, whose tests are the gather's. A, R-1056. R, R-365, R-1421, R-1562, R-1800. S, R-1286, R-1292, R-1481, R-1298, R-1671. F, R-1610, R-1748, R-1797. C, R-322, R-526, R-1796, R-1835 to R-1839. R-1244 was contested; the team's paper of 2012 settles it (`Papers/Welterweight/inference.tick`, lines 9 to 17). R-849 closes by a refusal with its reason, and R-883 without a test, since no program observes it.

**Rewritten:** R-368, R-387, R-559, R-845, R-1086, R-1212, R-1228, R-1257, R-1264, R-1310, R-1389, R-1420, R-1430, R-1437, R-1472, R-1475, R-1480, R-1483, R-1574, R-1669, R-1689, R-1690, R-1695, R-1724, R-1754, R-1791, R-1792. **Note:** R-1708. R-1257 has the forms of both rungs that met it, E and M; R-559 and R-1472 the lines of R and C as one.

`ledger.py landing-check` prints no finding.

## Each skeptic's repairs

The hashes are of the branches. No repair was contested.

- **E:** `8a16541e68`, a name of declarations of several numbers of arguments was refused at a parameter that takes one of them; `087841880a`, a third refusal of a function value without a test, and R-1802; `5306fe15e3`, the record.
- **J:** `d4ab90f2fe` with `18dbe67e95`, a value held at a trait was returned where a class is wanted; `d90ae55312`, a clause that ends in a call of an ascribed function; `78a8df9efd`, the coercion of a `case` from a union emptied the node's own list; `12b7fac644`, an opened type given to a generic operator or method was refused; `c4aa1a0ee8`, `f2406d5e75`, `836b07e1bb`, tests and the record.
- **P:** `233db886af`, a refusal blamed the wrong parameter; `72a5a6379a`, walk took a program's own `ZZ8` for the library's, in silence; `492bac5c14`, the fifteen helpers that walk answers itself were not checked by the rule; `c356b4b36f`, an import over `String[]` or `int[]` was accepted and died, or crashed; `39709aff40`, `05b3e5b1a6`, two rows and the record.
- **M:** `6b17633265`, a slot had an operator parameter's name in place of the operator's, and an operator among a dispatch's static arguments was read as a type; `a9d4522786`, the compiler stopped at a dispatch with a generic arm among unexported methods; `da0c81ae3c`, the code of `m()` took the slot of `m(x: Node)`; `873790aa55`, an object of another component ran the wider of two unexported methods; `63e251bac6`, `6bc71ad516`, `f2bdb2eb28`, five older defects with their tests, the comparison of class files, and the record.
- **A:** `72dff9ade8`, the value of a call that never returns got no cast; `79a4044435` with `804f3aa48f`, the one argument of a varargs call was read by its form and not by its type; `ed74d2fe4a`, `e4939e50b5`, two older defects and the record.
- **R:** `01b7a61a64`, a union's descriptor lay below no type, so a call ran the less specific declaration in silence; `3127634e5c`, a call named a method without its intersection with `Any`; `74f62640a9`, the record.
- **S:** `fb96368ae2`, `2e975e1844`, `d18d8c9e70`, errors with no part in a refused declaration were hidden; `5d8979dd1b`, an error thrown at a parameter without a type counted as the check's death; `5372164a18`, the branches after a refused one were not checked; `5c4256d10a`, a value of type `Any` was applied as a function, refused without a word; `aa4f1bee07`, `10e0e62122`, a merge and the record.
- **F:** `3cfa0a6108`, a run judged the code that a name meant later than the JVM had followed it; `6008bbd643`, a program compiled before its part stood was refused; `8db36b63b9`, an empty list of facts was taken for a missing one; `a0b4570f6c`, `seed-worktree.sh` took a base for built whose library was another build's; `343d61595d`, `f002189032`, comments and the record.
- **C:** `17bddbd7b0`, a task's class lacked the static parameters of the type that its value is converted to; `b20b30df7a`, an overloaded name in a pair that an `exit` or a block gives died; `ab49b507f8`, `66f16dbd37`, `883dd46b5e`, three older defects and the record.

## Points to report

All land as they are. None holds the push, and each can be undone.

**What a program or a command now does otherwise:**

- **E.point.1.** Compiled, a name of declarations in two components, passed at an arrow type, runs the other component's more specific declaration, as a call does; the less specific one ran without an error. `compiler_tests/CrossComponentDispatchValue`.
- **E.point.2.** Compiled, `f = pair` for `pair(p: (ZZ32, ZZ32))` beside `pair(x: Any, y: Any)` is refused with a message; it ran, and `f(1, 2)` ran the wrong declaration without an error (R-1310). `compiler_tests/XXXOverloadedFnValueTupleBesideElements`.
- **E.point.3.** Compiled, two forms that were refused compile and die as they run: a name of one and of two parameters passed to `idy[\T\]` or put in a tuple that no arrow type receives (R-559), and a value over `Any` called with a pair (R-1708).
- **J.point.1.** A program at which the compiler makes a broken tree is refused with 'A defect of the compiler, found in the tree that the type check left' (or 'the desugaring'), and a place. None of those known could be compiled before: a `case` in a `case` (R-1803), an api's contract that applies a function (R-1791), an object expression's method (R-1846). Seven forms that ran were stopped by the patch as it was, and run again since the rung's mend. `compiler_tests/AscriptionPassedOn`, `OpenTypeCallsCompiled`.
- **P.point.1.** Refused now, compiled against the one library: a native binding with a parameter declared `String`, and one with a parameter of a type parameter's type over a Java `int`. Walk refused both. `one_library_tests/XXXNativeHelperStringParameterCompiled`.
- **P.point.2.** Refused now, under walk: a binding over a program's own type of a library type's name, as `FlatString` or `ZZ8`, which was taken for the library's, and one whose types do not fit one of the fifteen helpers that walk answers itself. `tests/NativeHelperOwnFlatStringWalk`, `NativeHelperOwnZZ8ResultWalk`, `NativeHelperOwnOperationMisfitWalk`.
- **P.point.3.** Accepted now: under walk those fifteen helpers as the body of a function or a method, whichever form walk's operation has; compiled, `import java` of a class with a public method over `String[]`, and calls of methods over `int[]` or a boxed class of `java.lang`, which died. `tests/NativeHelperOwnOperationFormsWalk`, `compiler_tests/JavaImportArrayCompiled`, `JavaImportBoxedCompiled`.
- **P.point.4.** Another value: compiled, a binding with two parameters named `_` gave its helper the last value twice, without an error. `compiler_tests/NativeHelperBindingCompiled`.
- **P.point.5.** `fortress disambiguate` and `fortress grammar` pass a misspelt helper, which `desugar`, `typecheck` and `compile` refuse; and the words of ten messages on native bindings change (P's `REPORT.md`, section 6).
- **M.point.1.** Compiled, a type with a varargs method beside another of its name with as many parameters, where some arguments can fit both, is refused with a message. Two forms compiled before and died, or failed verification, as they ran (R-1792, R-1724). `one_library_tests/XXXOneLibraryVarargsMethodBesideGeneric`, `XXXOneLibraryOwnMethodBesideVarargs`.
- **M.point.2.** Compiled, a call on an object of another component that has two traits which each narrow a method that no api declares ends with an error, where it ran the first trait's choice without one (R-1820).
- **A.point.1.** The operands of an operator with a varargs parameter, as the list display's, run at once, so their effects come in another order: `<| slow(1), quick(2) |>` prints quick's before slow's at four threads, as walk does. The values and their order are the same. `one_library_tests/OneLibraryVarargsOperandsFork`.
- **A.point.2.** A varargs call at one argument of type `()` counts no value, where it counted one or died; and at an `if` that makes two tuples of one size and of different types it counts the elements. Beyond the section. `one_library_tests/OneLibraryVarargsOneArgument`.
- **R.point.1.** A loud failure has become a quiet wrong value: an object made in a generic at the union of a type parameter and another type is not of the type that the union is equal to, and a call runs the less specific declaration, where the program died before (R-1831). The same fault ran before outside a generic, where two unions name their types in another order.
- **S.point.1.** Against the one library a juxtaposition that begins with a value of type `Any` is accepted where the library's operator takes the pair, as the specification says; it was refused without a word. A wrong one gets its message. Beyond the section. `one_library_tests/AnyValueJuxtaposed`, `compiler_tests/XXXAnyValueApplied`.
- **F.point.1.** `fortress run` refuses at its start, by design, a program with a part of another build, two texts of one api, a comment's difference too, another body of a numeral coercion, a named component without code, or a program of the other library. No gated program is one. `repository/ProgramPartsJUTest`.
- **F.point.2.** A numeral in an imported component whose coercion raises ends the program before `run`, also inside a `try`, as in the program's own component. Until climb batch 44 it was so; since then, and under walk, the `try` caught it. When such a conversion runs is with the curator already (review-queue item 722).
- **F.point.3.** `ant compileAll` empties no caches folder, so the folders grow: a worktree's two held 42 and 74 MB when it was seeded, and 144 and 286 MB after three builds with both libraries and the unit tests. `seed-worktree.sh` refuses a base whose library jars are another build's, with exit code 2, beyond the section's paths.
- **C.point.1.** Compiled, a call whose argument holds a typed value that needs a coercion, beside a numeral in a pair, a `do` or a `try`, runs the declaration that takes it as it is, as walk does: five calls of `programs/skeptic/SkChooseB.fss` beside those of `BranchesCoercedAtArgument` and `JoinConvertedBesideWiderDeclaration`.

**The rest, by the rungs' lists:**

- **The team's methods that go,** each with the place where its idea lives on: E's `REPORT.md`, section 7, the table; P's, section 6, the last table; M's, section 5, point 3; A's, section 7; C's, "Points to report", 1.
- **E, class files:** none of either library changes.
- **J, casts:** `FortressLibrary`'s `__resolveBottomArgumentType` and `andCondCombine` lose the cast of the whole `typecase`, whose clauses have the type themselves. No class gained one.
- **M, methods of classes:** 27 added, 185 gone from interfaces and 867 from classes over both libraries' 4,132 classes, and 129 more in objects: `REPORT.md`, section 5, point 1.
- **A, class files:** 5,038 differ by casts and stack frames alone; beside them the class loader's `castTo` of each tuple class, and the task classes of a program with two working operands at a varargs operator.
- **R, beyond the list:** the mends edit `STypesUtil.scala`, `DeclarationChoice.scala`, `TreeCheck.java`, `TypeNormalizer.java`, `RTTI.java` and `Union.java`.
- **F, steps that counted on empty caches:** four, all mended: `ComponentStoreJUTest`, `library-build.sh` before the gate's class check, the store's sweep, `seed-worktree.sh`.
- **C, casts:** the class of a forked task lost one that it needs, repaired in `17bddbd7b0`.

## The rungs that did not land

None.

## The items for the curator

No fork and no ask. Each has one answer and is on a list.

| Id | Kind | Where |
|---|---|---|
| J.worker.1 | settled fix | `PLAN.md`, phase 4, the checker's line, R-1805 |
| R.skeptic.1 | settled fix | phase 4, the code generator's line, R-1831 with R-559 and R-1472 |
| R.skeptic.2 | settled fix | phase 4, the checker's line, R-1480 with R-1803 and R-1690 |

## The specification

`2bf5381899`: Appendix I's entry "A native binding that names a static helper" says that both paths read one table, that no coercion takes part, which refusal both give, that fourteen transfer helpers serve seven types, and that a type is known by its name and its component. Rung P's commit has the comment that the entry tells of. The front matter's list of what is not supported names the override that the compiled code still lacks, one between a varargs method and another. No other report lists a sentence made false. The text built once from it, `spec-pdf.sh`: `EXIT=0`, no wrong reference.

The sentence that review-queue item 720 owes the text, which declaration runs at an instance that makes two alike, comes with walk's half (R-1811), as `coordinator/CLIMB-BATCH-46.md`, section 5, plans it.

## PLAN.md and review-queue.md lines that name a closed row

The command that the role gives prints eighteen lines, 68 KB. So this is its search with `grep -o` and 150 characters on each side, otherwise unchanged.

```
explorations/coordinator/PLAN.md:102:Type Rules for a unit's own declarations against the implicitly imported library's; R-1282, a `where` clause that binds a `bool` static parameter; R-1286 and R-1292, free since review-queue item 632 was settled at way (a); R-1093, R-1071 and R-1072; R-834 and R-1348, its method half; R-1095, R-1229 and
explorations/coordinator/PLAN.md:102:functional method of two parameters that a declaration over a pair does not define. From F: R-1791, an api's contract that applies a function, with R-1479. Climb batch 46's record adds (`compile-ladder/climb-batch-46/RECORD.md`), each settled by the section that its row cites, and each with its expected
explorations/coordinator/PLAN.md:104:- The code generator: first R-1797, a compiled program that can stop for good at two or more threads, since the class of an imported component is initialized at its first use inside 
explorations/coordinator/PLAN.md:104:the store's name, with `NumeralPlaceFilledBeforeRun` as its test; rung F of climb batch 46, its piece 9, holds it ("Phase 6. microGPT fast"). Then R-1056 and R-1088 beside R-818's forms; R-1086 and R-1228, an overloaded varargs method or a generic varargs function, and R-1085, a spread argument dropped
explorations/coordinator/PLAN.md:104:R-1228; R-1257, a compiled call that writes static arguments and runs the plain declaration, the compiled sibling of R-744, beside R-1290; R-1106 and R-1230, `override` with static parameters; R-594, a generic functional method whose `self` is not first; R-1255's half, a coercion with the modifier `widens
explorations/coordinator/PLAN.md:104:is generic or varargs, a variable's declared arrow type not read (`ProjectFortress/compiler_tests/XXXOverloadedFnValueArities.test`; F.skeptic.2); R-1421, such a value held in a top-level variable or in a local that a function expression captures, dying 'Unable to read serialized data for Intersection?
explorations/coordinator/PLAN.md:104:40b's gather adds (`compile-ladder/climb-batch-40b/RECORD.md`), from its rung D, each a settled fix for the code generator's rung of the batch after: R-1354, an inherited generic arm beside a plain method, the declaring trait taken at the receiver's parameters at three sites of `OverloadSet.generateCall` 
explorations/coordinator/PLAN.md:104:cites. From its rung P: R-1708, a function over `Any` at the type of a function of a pair, a new kind of wrapper class in the class loader. From Z: R-1717, a written reference to a name of several generic declarations passed as a value, with R-1489. From G: two more forms of R-1486 (Suite C8). From W: R
explorations/coordinator/PLAN.md:104:method with static parameters of its own, in the evaluators of arguments, with R-1086. From L: R-1775, a function called by its import's alias; and R-1782, an overloaded generic function as a value at written static arguments, with R-1717 and R-1421. From F: R-1792, a generic method beside a varargs one
explorations/coordinator/PLAN.md:105:  - Methods of a subtrait, compiled, for the one plan of a class's methods: R-1688 first, since it runs the wrong method without an error; then R-1687, R-1695, R-1696 and R-1697, valid programs that die.
explorations/coordinator/PLAN.md:116:after its design and probe (item 689's answer; "Climb batch 42's content", "The designs and the probe that the research of 2026-12-20 places"); and R-849 (`CONTESTED`), a helper string in a declaration with a varargs parameter, of the natives' families, which waits on its own obstacle.
explorations/coordinator/PLAN.md:120:- The limits of the natives' rewrite that stand: R-883, three whole parses for one compile, a limit of the design; and R-884 and R-886, with the next rung that edits the rewrite; R-885 is review-queue item 347 (closed at the cleanup of 2026-11-05: coordinator). No binding of the
explorations/coordinator/PLAN.md:124:- From the generic-`distribute` probe (`perf-probes/generic-distribute/REPORT.md` section 7): R-1354, on the compiled path an object's inherited generic method beside its own plain one dies at the generic arm in the class loader (
explorations/coordinator/PLAN.md:124:s line) (R.worker.3, R.skeptic.3; `compile-ladder/climb-batch-40/RECORD.md`). Climb batch 40b's rung D found its fix not small; the settled fix is R-1354's clause on the code generator's line under "Beside the steps" (D.worker.2, D.skeptic.2).
explorations/coordinator/PLAN.md:143:- The code generator's other gaps on microGPT's path, each row its own home: the APL base's `typecase`, by reading against R-526's shape: a `typecase` body compiles (`compiler_tests/TypecaseBodyCoerceRungG`), and whether the base meets that shape is not traced (C4's two local
explorations/coordinator/PLAN.md:206:- **R-1489**, a reference with written static arguments to a name of several generic declarations dying 'NoClassDefFoundError: T' compiled, the second skeptic's
explorations/coordinator/PLAN.md:206:crash of 2026-12-16, with its siblings R-1009 and R-1421 (`w4.md`, W4-16).
explorations/coordinator/PLAN.md:210:s text, the parser's R-1470 (which `Compiled17ee.fss`'s move leaves, `CLIMB-BATCH-42.md:1292`), the postfix test owed by climb batch 37b, R-931 and R-849, the javadoc of `OWN_OPERATIONS`, R-304 with R-1203 and R-1204, R-701 with R-867, R-883 to R-886, R-82, R-896, R-480's compiled test, R-1354, R-440,
explorations/coordinator/PLAN.md:213: at `Vector`'s and `Matrix`'s types with a sized range subscript for `Array2`'s columns and rows; the code generator's other gaps on microGPT's path (R-526's shape, the 37 sites, R-537, R-322); its gaps on generic and functional methods, intersections and varargs (R-559, R-594, R-643, R-724); the review
explorations/coordinator/PLAN.md:214:from "Off the path, parked"**, where only the lapsed reason held them: R-514 with R-661, the compiled strided range; R-640, reproduced or closed; R-1013; the compiled checker's R-1007, R-1009 and R-1015; walk's R-1008, R-1016, R-1018 and R-1020; the specification's floating-point rounding operators,
explorations/coordinator/PLAN.md:218: so such a program can meet another component's or library's interface, and ends in a `NoSuchMethodError`, where a linked program keeps its parts (R-1748); with it, the class headers that the code generator reads for a stack-map frame (R-1610), half a rung. (2) The places that empty the caches folders
explorations/coordinator/PLAN.md:225:278`). A look or a probe first: 8, R-1587; 9, R-1674; and 12, the checker writes which declaration a call runs and the code generator reads it, with R-1675. Item 10 is R-1682: under walk, `k IN l` for a `ZZ32` `k` and a list of `ZZ64` stops with 'Ambiguous coercion'; it goes with walk's line (phase 4, 
explorations/coordinator/PLAN.md:226:start of step 7; and 7, the class check (`coordinator/tools/link-check/`) over the compiled suites and step 7's programs. A look or a probe first: 8, R-1688 with its kin, then R-1689 and R-1693; and 13, an error that can be missing, since the checker remembers a type with the place where it first met it (
explorations/coordinator/PLAN.md:227:the names as values (F-646); 6, R-1705 with walk's R-1558, in the rung on numerals in a pair (phase 4, "Beside the steps", the checker's line); 7, R-1717; 8, R-1736; and, no item of the review's, R-1747, a `typecase` clause's own name before a tuple pattern, which the grammar lacks and both paths take.
explorations/coordinator/PLAN.md:227: 11, one answer to "is this an interface for the JVM", after the plan of a class's methods; and 12, one reader of the bounds inside a type, which R-1741's repair would change. Depends on: what the list says at each item.
explorations/coordinator/PLAN.md:333:CLIMB-BATCH-20.md`, section 4: open among them, R-665, R-691, R-697, R-700, R-714, R-716, R-717, R-719, R-725, R-728, R-755, R-756, R-762, R-763, R-764, R-776, R-777, R-778, R-779, R-781, R-785 and R-787, R-788, R-789; climb batch 37 closed R-768 and R-790 (`bdee2a4c6`, `e0b8983db`), climb batch 37b
explorations/coordinator/PLAN.md:334:- Not candidates: R-699, R-706 and R-537 (phase 5) and R-705 (closed by the switch-over); R-698, left to the switch-over, is closed by climb batch 33b's rung N (`75f9f2fbf`).
explorations/coordinator/review-queue.md:283:not do it before the start either. In an imported component it converts at the component's first use, a defect that rung F of climb batch 46 repairs (R-1797). And a place whose type names a type parameter has a value for each instance, made at the place's first evaluation, since the instances are made
```

## The pass

**Drafts for new entries:** fifteen. Twelve became entries, one took the place of F-455, one joined another, and one stayed out. Beside them the rungs handed over 14 whole rewrites and about a hundred corrections.

**FACTS, new:** F-664 (the declaration that a call chose, in the tree), F-665 (`TreeCheck`), F-666 (one table of native types), F-667 (`Entry`), F-668 (a trait's method that no api declares), F-669 (one evaluator of arguments), F-670 (the run time names no class of the compiler), F-671 (one function makes an instance's class), F-672 (a union or an intersection at the JVM), F-673 (`fortress run` compares the parts), F-674 (`try`, `label` and `atomic` on an empty stack), F-675 (a parameter's JVM local).

**Stayed out:** rung R's fourth draft, a union's descriptor below each type that both its types lie below. The repair makes a call do what anybody expects, and its test `UnionBelow` holds that. The one choice that a later worker would get wrong, a descriptor for more types that does not answer all of them, stands in R-1472 and in F-672.

**Joined:** rung M's third draft, no code in a trait's own JVM interface, is the reason for its second, F-668. Its first, the one plan, is F-455's text now, which had been about the bridges of a class.

**Left the file:**

- F-338, F-400, F-436 and F-490, merged into F-455: each told one result of the seven passes, and one plan gives them all.
- F-399, a dispatch method that reads each argument at its own local: its two limits closed, and four tests hold the rest.
- F-321, a binding beside a method of an unmapped type: R-368 holds it, with the program and the message.

**FACTS, rewritten whole:** F-42, F-100, F-111, F-295, F-298, F-299, F-308, F-322, F-348, F-377, F-385, F-455, F-473, F-640; and F-584, in the words of the clarity workflow that waited for this batch (`process-engineering/side-loaded-facts-2026-12-25/README.md`), with the mends that its judgement asks. **In part:** F-36, F-50, F-53, F-88, F-89, F-106, F-117, F-136, F-174, F-180, F-255, F-290, F-291, F-301, F-303, F-307, F-310, F-313, F-325, F-332, F-333, F-340, F-347, F-350, F-351, F-354, F-365, F-366, F-372, F-373, F-376, F-378, F-380, F-390, F-404, F-408, F-409, F-431, F-443, F-444, F-449, F-453, F-474, F-491, F-492, F-502, F-507, F-519, F-521, F-537, F-547, F-549, F-553, F-558, F-561, F-563, F-567, F-574, F-575, F-589, F-603, F-605, F-613, F-630, F-636, F-639, F-642, F-645, F-646.

**FACTS, only cited lines:** F-140, F-383, F-456, F-483, F-493, F-503, F-525, F-556, F-557, F-562, F-564, F-565, F-572, F-602. F-519 keeps its line numbers, which are those of the code that it names, and F-18 the ones of its commit.

**POSITIONS,** facts alone, and what each decides stands: P-200, that the registry answers `Object` for two classes that the loader stamps and no writer has begun, of which the curator was told before the launch; P-211, that the build empties no folder; P-164 and P-170, which part of a helper class stops a compile.

**Corrected though no rung named it:** F-106 (the wrapper's generator writes over an array that has a row, and an import stops at one without), F-36 and F-549 (a `bool` argument), F-567 (the `CMP` of an extent range runs), F-502 (the team's comment on unboxing is gone from its place), F-645 (`MethodInstantiater` loads no class).

**Sentences of my own, and the question that keeps each** (would a worker act otherwise without it, or misread another; or is it the evidence):

| Entry | Sentence | Kept by |
|---|---|---|
| F-455 | A call through any supertrait runs what the type provides, also one that narrows the result, overrides, or takes a tuple's elements | four entries said it one by one, and a worker searches for one of these words |
| F-455 | A plain `OverloadingOracle` reads the header's bounds, and the dispatch called itself | a new comparison of two members would take the plain oracle |
| F-665 | What a compiled expression left is what `CodeGen.compile` answers | the entry says what not to read, and would leave open what to read |
| F-669 | `evalBeside` compiles each expression for the type at its place | the draft named three methods that rung C took away |
| F-670 | The wrong choice, a table of the compiler's read by the loader | the representation program plans one table for both sides (P-192) |
| F-672 | A descriptor for a union of three has to answer all its members | the draft that stayed out |
| F-473 | A name in a tuple that no arrow type receives dies at the run | the entry lists the refusals, and this one is none |
| F-377 | The cast names the type at the opened variable, which no value has | the draft said that no class has the name; the record's run shows the cast fail |
| F-443 | R-1310 and R-1843 among the calls of a less specific declaration | the list lost five of its six cases |
| F-409 | The more specific one as written runs | the entry said which method the loader keeps, and not which declaration |
| F-42 | To end the check at an error by hand | the check did so after each of its steps before |
| F-106 | An array without a row stops the import, with the two libraries' cases | the title said that the generator skips each array |

**Rules of work, for the skill writer:**

- A row's draft has the message of its rung's own tree. On the merged code three of nine had another. So the record runs each program that no gated test holds before it writes the row, in a private copy of the tree's caches, beside the gate.
- Two drafts were rows that the ledger had, R-1310 and R-1480. The skeptics had not found them, since the query asked for the words of their program and not for the claim's: "another number of parameters", "kind env".
- Cited lines mapped by the hunks of `git diff -U0`: a hunk that only deletes gives the new line before it, so what follows begins one line later. A file that moved is no hunk of its new path, and is looked up by hand.
- `record.py apply` takes `merge F-n into F-m` beside the new line of F-m, in one call, and the pointers to F-n move by themselves. The words around such a pointer have to be read.
- A `typecase` with two clauses on one line is a syntax error; each clause has a line of its own.

**Rules from the rungs, for the skills:**

- *E:* its `REPORT.md`, section 10: two sentences of "What the compiled path cannot compile yet"; a capital name of two letters or more is an operator; `jarcmp.py` as a first look.
- *J,* for `references/compiler.md`: 'A defect of the compiler, found in the tree that … left' names the phase after which the tree was looked at. Look there, or before, for the code that wrote the node. `explorations/coordinator/tools/tree-check/run.sh OUT SCRATCH one P.fss` names the line that made each node. A phase that makes a node gives it a type, and a new kind of node whose type must fit its parts gets a method in `TreeCheck`. Whoever repairs a cause takes its lines out of `TreeCheck.OPEN` and runs the count, which says at its end which lines no node needs. The list of limits gains a `case` inside a `case` (R-1803) and an ascription inside an ascription (R-1804).
- *P:* its `REPORT.md`, section 9: what `compiler.md`, "Natives", and `interpreter.md`, "Natives", say that is false now, and two rules on nodes and `self`.
- *M:* its `REPORT.md`, section 11, and `perf-probes/class-plan/REPORT.md`, "Rules for the skills". `revival-changes.md`, "`override` widens", and `compiler.md` take the one refusal that is left (R-1725). The two skill parts cite F-321, F-338, F-400 or F-490 in places, which are gone: R-368 and F-455.
- *A:* its `REPORT.md`, section 10. Its rule on `CodeGen.evalFor` reads `CodeGen.compile(e, Wanted...)` since rung C.
- *R:* `compiler.md`: `FortressClassWriter.getCommonSuperClass` and `ManglingClassWriter` are in `runtimeSystem/ManglingClassWriter.java`; F-670's choice, and that `RunTimeAloneJUTest` says what breaks it. `tests-writing.md`, "Writing an `XXX` test": its example `XXXOverloadedFnValueCaptured` is promoted; `XXXIntersectionClosureResult` with `IntersectionClosureResultLink` stays. An edit of how a member is spelled in a class file also needs `tools/link-check`, whose `LinkCheck.stamped` holds that spelling.
- *S,* for `compiler.md`, "The count stage": the paragraph "The checker checks every api first, and the component only if no api has an error" and its list of three stages are false. In their place: the checker goes on over errors, in an api and then in the component; `StaticChecker.STAGES` lists its steps and what each needs; an error that only follows from another is not shown (`FollowUps.scala`); the count is what a programmer is shown of `FortressLibrary`, and the distance holds the follow-ups too, over fourteen components. In the table's rows, `#crash` is the first crash of any step, or of one declaration, that the run survived. "Before an edit", new: to refuse a construct in the code generator, throw the `CompilerError` where the construct is met, and `CodeGen`'s `EachDeclaration` notes it and goes on; a new list that all copies of `CodeGen` share, and that makes code at the end of the component, has to lose a refused declaration's entries in `EachDeclaration.accepts`; a new step of the check is a row in `StaticChecker.STAGES`, and its name goes into `COMPARING` if it compares declarations. `worktrees.md`, "Running the old code": a `_equals` key that names a place fails there whatever the old code prints; run a copy, the program and its `.test` in one folder under `tmp/`, with `STATIC_TESTS_DIR` set to it. `sources.md`: two of the old paragraph's three lines go, and the first loses "apis before the component".
- *F:* its `REPORT.md`, section 7, with `perf-probes/facts-fields/REPORT.md`, "Rules for the skills"; and `worktrees.md`, "Finding or building a base build": that the two library jars are in `caches/` and `caches-one/` does not show that they are this build's; `library-build.sh` in the base build does.
- *C:* its `REPORT.md`, "Rules for the skill `fortress-repo`": the sentence on a `VerifyError` at an `atomic`, a `try` or a `label` is false; `compile(e, Wanted...)`, `above` and `Slots`.

**Terms that a reader of these entries needs:** *slot*, the name and the descriptor of a JVM method that a class has to answer; *plan* of a class, which slots it has and what stands in each; *wanted* and *left*, the type at which whoever compiles an expression needs its value, and the type at which its code left it; *part* of a program, a component's code as one compile made it; *follow-up*, an error that only follows from another one; *open kind*, a kind of node that is known to break a rule of the tree's check; *hand-written class*, a Java class of the run time that carries a Fortress type's values.

**After the push, before the record landing:** the clarity workflow over the 26 entries that this batch wrote new or whole, without F-584, and over F-233, F-261 and F-663 from beside the batches (`climb-batch-46/record/facts-clarity/`; what it found, `coordinator/process-engineering/question-walkthrough-2026-12-25/evidence/19-the-batchs-own-facts.md`). F-295, F-233 and F-261 left the file. R-1850, R-1851 and R-1852 are new. R-1472, R-1829, R-559, R-846 and R-864 are corrected, and F-449, which was false since this batch.

**What that run left out,** for the next pass over all of FACTS. `unpassed.py --batch` still picks these entries, which this batch wrote in part: F-521, F-53, F-290, F-390, F-408, F-409, F-106, F-354, F-340, F-366, F-380, F-453, F-561, F-630, F-636. It also picks F-584, F-444 and F-646, but the workflow has had them in hand. Its last line: "41 more have fewer than 40 changed words: F-301 F-350 F-351 F-507 F-558 F-574 F-575 F-605 F-613 F-645 F-36 F-50 F-89 F-240 F-255 F-303 F-307 F-310 F-313 F-325 F-332 F-365 F-376 F-474 F-553 F-603 F-642 F-404 F-117 F-136 F-347 F-372 F-373 F-378 F-547 F-549 F-563 F-567 F-639 F-174 F-180".

## The review of the merged change

What the review read: each change after the workers' commits, the places of `CodeGen.java` where the pieces meet, the check of the tree and the steps of the checker, the entries of FACTS and the rows that this record changed, and the specification's changes. Beside the gate, on the code of `c2b0374e03` in private caches folders, it ran 99 generated programs at new seeds, 90 hierarchies of rung M's skeptic (`cond`, `hid` and three components among them) and nine of rung E's sets of function values and tuples. The checker refused nine, by R-1817, by R-1825 or for an override or an overloading that it calls invalid; the other 90 answer right. Ten programs by hand join the pieces: results that are unions in inherited and narrowed methods, unexported methods with a `label` and a `try` in them, native bindings as values and in branches, varargs operands that are a `try`, a `label` or an `atomic` block, and components with eight errors and with five refusals of the code generator. Compiled and under walk they give one answer, but for the find here and the known R-1257 and R-1807.

- **R-1849,** opened: the checker refuses the one argument of a varargs parameter where it is an `if` of pairs in which a numeral has to convert. At `ad3f58c981` too. Its program is `record/programs/VarargsAtBranchesWithNumerals.fss`.
- **Mended:** the front matter's words on `override` left out the third form of R-1725, two varargs methods whose parameters have different types.
- **Routed, review-routed.1:** the gated expected failures that R-1690, R-1810, R-1846, R-1847, R-1848 and R-1849 lack, on `PLAN.md`'s line of the checker.
- **The gate's class check** calls `NO CLASS: CONST` new, in `ofMethod` of `OpenTypeCallsCompiled`, a test of rung J's skeptic. It is R-1689 at a dotted method, and no fault of the merge: the test holds such calls and makes none, and a program that makes one dies, 'NoClassDefFoundError: CONST' (run once). The row says so now. The gate's judge ruled so, and `REPAIR-gate.md` gave the finding its line in `tools/link-check/known.tsv`.

## Left for the coordinator

From `coordinator/CLIMB-BATCH-46.md`, "After the landing", what no stage of this run does:

- The post-batch review answers the six questions of `process-engineering/skill-principles/MEASURES.md`.
- For the test of the question on facts that `coordinator/BOOT.md` asks for: fifteen drafts of new entries, one refused, two that joined others; six entries left the file. Climb batch 45: fifteen taken and one refused, none left.
- `PLAN.md`: pieces 1 to 7, 10, 14 and 18 of `reviews/cleanup-batch-candidates-2026-12-24.md`, the first three steps of piece 9 and the first half of piece 15; "Where we stand", "Next." and phase 6's line on climb batch 46; the closed rows and the lines above, among them the code generator's "first R-1797" and "Methods of a subtrait, compiled".
- F-53, F-240 and F-97 name climb batch 45's gate as the last landed one; they take this gate's values after the landing.
- F-584 stands as the clarity workflow judged it, so its step after the push is done.
- `Specification/fortress.pdf` and the web pages under `docs/specification/revival/` do not hold the corrected sentences yet.
- `tmp/to-the-agents.txt` goes after the landing. `coordinator/BOOT.md` has an uncommitted edit that is not this run's.
- The skills, above.

New rows without a line in `PLAN.md`: the twelve that closed in the batch. None else.

Defects and leftovers read in the code, with no run that shows them:

- The dispatch methods of `OverloadSet` count their JVM locals by hand (`generateCall`, `generateLeafCall`, `armCallsVarargsDeclaration`), so a parameter that is an unboxed `double` would shift those after it (F-675).
- `TypeAnalyzer.normalize` leaves the parts of a tuple as they are, so a raw union inside a tuple passes the tree's check where the tuple's own type is asked. Nothing goes wrong by it now (rung R's `REPORT.md`, section 6).
- `fortress run`: what a tool writes over a jar is not seen, and a program starts unjudged where the files beside a part go away while it reads them (F-673).
- A component publishes the group `fields NAME` of its value objects, and nothing asks for it (rung F).
- Without a caller since this batch: the team's `CodeGen.popAll`, `getTrait_static_params`, `declToTraitTypeEnhanced` with `staticParamsToArgsEnhanced`, `replaceInEverything` and `getNoSelfDomainType`, and the field `return_type_structures`, kept by P-210; and the revival's import of `SignatureParser` in `FortressMethodAdapter.java`, which can go.

## Revival changes, for the skill writer

### Rung E (`rung-chosen-declaration-kept`)

Revival change: none. The changes repair the compiled path where it departed from the team's rules, which walk follows. The specification stands as it is, and the nodes of the tree are no part of the language.

### Rung J (`rung-check-of-checked-tree`)

Revival change: none. The specification gives a typecase the union of its clauses' types, and an ascription the ascribed type; the compiled path departed from the first, and follows it now, as walk does. The check of the tree looks at the compiler's own nodes, which are no part of the language.

### Rung P (`rung-native-operation-node`)

**The change.** The team's comment of `builtinPrimitive` in the api `FortressBuiltin` (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi`, at the team's last commit) says that its argument names a Java class of the interpreter's, a subclass of `NativeApp`, and that "all the necessary type information, argument names, etc. must be declared here in Fortress-land". The entry "A native binding that names a static helper" of Appendix I has the revival's change of it: the string may name a static helper, which both paths call. This entry gains: both paths read one table of the Java types that carry Fortress values, and take of the methods of the name the one whose Java types carry the declared types, `self` first; no argument is converted, so that a declaration over `ZZ32` does not fit a helper over a Java `long`; a parameter declared `String` is refused, since a string need not be flat, and one declared `FlatString` fits; a program's own type of a library type's name is no type of the library; and a string that names no helper that fits is an error at the declaration, which gives the helper's own overloads. Tests: `compiler_tests/XXXNativeHelperCoercedArgumentCompiled`, `XXXNativeHelperMisfitCompiled`, `XXXNativeHelperOwnCharCompiled`, `one_library_tests/XXXNativeHelperStringParameterCompiled`, `tests/NativeHelperOwnFlatStringWalk`. Reason: the declaration is what the program's author says of the Java code, so the check sets the one against the other as they stand, and a conversion between them would hide a helper that computes on other values than the declaration names.

**Provenance.** Rung P of climb batch 46, from the probe `perf-probes/native-node/REPORT.md`; P-58, P-204, P-209.

### Rung M (`rung-one-plan-of-a-class`)

**The change.** The team's interpreter refuses a program where an instance of a generic type gives two of its methods the same parameter types, as `m(x: T)` beside `m(x: Object)` of `object Q[\T extends Object\]()` at `Q[\Object\]()`: 'Overloading of … and … fails because their parameter lists have the same types'. The team's compiled type checker accepts the program, and the class that their code generator wrote for it did not load. In revived Fortress the program is valid. Of two such methods the more specific one runs, by the declarations as they are written, whatever their order: `Q[\Object\]().m(s)` runs `m(x: T)`. The compiled path does so for dotted methods (`compiler_tests/MethodsMeetAtInstance`, `MethodChainMeetsAtInstance`). It does not yet for some functional methods, and walk refuses the program still: both are defects. The reason: the choice between two declarations is made on them as written (`Papers/Welterweight/inference.tick`, lines 9 to 17), and the checker judges a type once, with its parameters open.

**Provenance.** Climb batch 46, rung M, decision 7 of `explorations/perf-probes/class-plan/REPORT.md`; review-queue item 720, decided on 25 December 2026 by the coordinator.

### Rung A (`rung-one-evaluator-of-arguments`)

Revival change: none. The change repairs the compiled path where it departed from the team's own rules: the specification has an operator's operands run in parallel, and walk runs them so, passes the tuple of several operands to one parameter, and takes an overloaded name by its declared type.

### Rung R (`rung-run-time-alone`)

Revival change: none. The rung builds what the specification says of the type of an `if` and of a `typecase`, and moves code between the compiler and the run time.

### Rung S (`rung-every-error`)

Revival change: none. The language is as it was. One kind of program that the checker refused without a word is accepted, as the specification says and as walk runs it: a juxtaposition that begins with a value of type `Any`, where the library's operator takes the pair (R-1671). No other program is accepted or refused that was not before. The specification does not say how many errors a compile reports, and the team's checker reported all errors of the type check already.

### Rung F (`rung-parts-that-fit`)

#### The change

`Specification/preliminaries/overview.tex:132-134` says that the kept code of a compiled program is used when it runs, whatever has become of its source since, and that a run compiles nothing. The specification does not say what a run does with components that were not compiled for each other. The team's `fortress run` started them, and their build emptied the caches whenever the compiler changed, "because we can't ensure that existing target code is still valid" (`build.xml`, the comment at `compileCommon`).

Now `fortress run` compares the components of a program before its first statement. It refuses them if one was made by another build of the compiler, for the other library, for another text of an api, for another version of an imported Java class or its wrapper, or for another body of a numeral coercion, or if one that the code names is missing. It says which, and names the command that mends it: `fortress link`. A program that was linked keeps its parts and is judged by those. `ant compileAll` empties no caches folder. Tests: `repository/ProgramPartsJUTest`, `compiler/codegen/ComponentFactsJUTest`.

The reason: a compile after any change gives what a compile from nothing gives, so nobody has to clean, and a run, which compiles nothing, has to tell where that compile is missing. Without the check, such a program died in the midst of its run with an error of the JVM.

#### Provenance

Climb batch 46, rung F; the probe `facts-fields`; P-211; R-1610, R-1748, R-1797. Report: `explorations/compile-ladder/rung-parts-that-fit/REPORT.md`.

### Rung C (`rung-place-and-form`)

Revival change: none. The specification says already where a `try`, a `label`, an `atomic` block, a call that never returns and a `typecase` without an `else` clause may stand and what they give, and which declaration a call runs whose argument needs a coercion. The compiled path does now what these sentences say.

