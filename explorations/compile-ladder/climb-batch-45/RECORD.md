<!-- The record of climb batch 45, run 1 of explorations/coordinator/CLIMB-BATCH-45.md: the thirteen rungs N, D, C, H, X, B, L, T, O, F, Q, V and U with their commits on main, what ran on the merged tree, the rows opened and closed, each skeptic's repairs and the one ruling, the points to report, the items for the curator and where they went, the specification, the entries of FACTS with what keeps each sentence, what is left for the coordinator, and each rung's revival change for the skill writer. -->

# Climb batch 45, run 1: the record

Thirteen rungs, each cut from `4b11603bae`, the landed tree of climb batch 44. All thirteen are on `main`. Twelve were approved by their skeptics, and rung Q after a ruling on one contested repair, which the judge upheld. The gather's head before its first commit is `13dc2343aa`.

## The commits, in their order

| Rung | Slug | Branch head | Commit on `main` |
|---|---|---|---|
| N, one reader and one writer of the compiled names | `rung-one-reader-of-names` | `49e50cae8c` | `161dcd700a` |
| D, five questions of the checker, each answered in one place | `rung-checker-doubles` | `78f4b1e2ac` | `b5d7c83266` |
| C, what names a kept result, the classes of a deleted source, step 7 out of one folder | `rung-what-names-a-kept-result` | `cfe6810870` | `5246a31dd3` |
| H, the integer helpers against exact arithmetic | `rung-helpers-against-a-reference` | `3f68d39ded` | `8ecaf1cfda` |
| X, the export check: a mutable field, the order in a header, a compound api, an untyped parameter | `rung-export-check-headers` | `033506d5bc` | `a339c50d74` |
| B, a task begins and ends in one place, and a draw in a block that runs again | `rung-task-set-once` | `9ce2a2421f` | `42ac55f419` |
| L, walk: imports, a function that a field holds, a pair beside `self`, two generics at one domain | `rung-walk-imports-and-overloads` | `046492f5a6` | `8730a86389` |
| T, the numerals of tuples out of a branch, and a clause's name element by element | `rung-numerals-in-joined-tuples` | `8097531a29` | `20da3df3f7` |
| O, one order of declarations, and the run time's tables by the library in use | `rung-one-order-of-declarations` | `05b28ce166` | `bb4897f48e` |
| F, `fortress api`, a refusal that names its method, and tests that were owed | `rung-owed-tests-and-api-tool` | `ae303bcf2b` | `5207d47c83` |
| Q, four wrong programs refused | `rung-refused-names-and-kinds` | `700377fd62` | `e8f82b5ace` |
| V, valid programs that died at a parameter | `rung-void-and-lone-pair-parameters` | `62a854d0f7` | `374bc8ac3d` |
| U, results at their declared types | `rung-results-at-declared-types` | `39d81994d5` | `c37b63a420` |

Four commits of the gather follow. The code that the gate tests is `c9d43626d0`'s.

- `fada6b320c`: the distance tool makes no shadow of `NodeComparator.java` any more, since the tree compares two bottom types as equal by rung V.
- `1f9e755d7e`: `fortress api` calls the export check's comparison in the form that rung X gave it, with an environment without apis.
- `0918afe9d4`: `Functionals.oneType` takes the type that holds the others, which rung U's cast of each arm allows and rung T's checker asks. It closes R-1766.
- `c9d43626d0`: the link check no longer sets R-1694's class aside.

The order is that of the first changed line in each file that two rungs edit. Two pairs made a cycle, D with O and V with U, which the manifest's order broke. No patch failed to apply. Each rung's `record.md` was folded into the project's record and did not land.

The record's commits: `ddd7be2b6c` (new rows), `244dc90f6e` (closes and rows rewritten), `c2a4c004fc` (FACTS and POSITIONS), `c971bfc0ed` (the specification), `4b2a1fcc36` (PLAN), `e7ff885014` (cited lines), and this file's.

## What ran on the merged tree

By the gather, on `c9d43626d0`, built with both libraries; nothing of it was run again.

- **Where two rungs meet,** each under walk and compiled:
  - N and B, `SkTask` of N's `SKEPTIC.md`, forty tasks that stamp a class whose name holds a slash, a tuple and a size: PASS under walk and on both libraries, at one thread and at four.
  - U and T, a declared result that is a pair, out of an `if` of two pairs of numerals, in functions, a method and a function expression: twelve lines, the same under walk and on the one library, each numeral at its declared type. `PairSameNumeralHeld` and `PairsOfNumeralsDeclared` of U's `programs/`: PASS on all three. Two programs more for the changed line of `oneType`: 20 and 25 lines, the same on all three.
  - V, U and T, `Holder(if b then (1, 2) else (3, 4) end)`: 1 2 and 3 4 under walk and on the one library.
  - Q and X, a component that exports its api and `Executable`, with a top-level `v` and an object with a getter `v`: both paths refuse the naked `v` with the same words, and `self.v` gives 1 beside the top-level 7. Where the api has another name than the component, the compiled run dies: R-320, not the merge.
  - U and V, `ThrowInPairOfBranch`; T and V, `(a, b) = if k = 1 then (throw Odd, 1) else (throw Odd, 3) end`: right on all three.
  - V with N and O, `VoidParameterDispatchCompiled.test`: its link and its run pass.
- **D's count of the reads:** `readContext()` stands in the definition, once in `KindEnv.scala` and eleven times in `TypeAnalyzer.scala`. **C's lists:** every switch that `getBoolean` reads stands in one of the two, but the test's own.
- **Tests:** what the batch adds or changes: `compiler_tests` OK (110 tests), `one_library_tests` OK (17 tests), `tests/` under walk OK (37 tests); after the last build the gated compiled tests with tuples out of a branch, OK (20 tests) and OK (2 tests); thirteen unit-test classes, no failure. `link-check.sh` on both libraries: 'new: none'.

## The record's own runs

On `c9d43626d0`'s code, against the prelude, in a private caches folder copied from the tree's, beside the gate.

- **`fortress api`** on a small component for each of R-1783 to R-1790, and on `tests/Brackets.fss`, `tests/PostfixAfterExponentiation.fss`, `Library/CaseInsensitiveString.fss` and `compiler_tests/XXXImportExceptOperator.fss`: each dies, or writes what `fortress parse` or `fortress typecheck` then refuses, as its row says.
- **`fortress parse Zapi.fsi`** for an api with a syntax error prints 'Turn on "-debug interpreter" for Java-level stack trace.' and ends with exit code 1, on the base too: R-1793, found so.
- **R-1774's program,** an object with two parameters `_`: both messages as the row has them.
- **R-365:** `XXXUnionReturnRungS` and `explorations/perf-probes/names/programs/UnionClosure.fss` compile and die, `VerifyError`, though rung U now casts a result: a union type is neither an arrow nor a tuple type.
- **T and U at a `typecase`:** names bound to `(Disc, 1)` beside `(s, 2)`, and to `(Disc, 1)` beside `(s, 3000000000)`, out of a `typecase`, a `label` and a `case`, also held by one local and as a function's result at `(Shape, ZZ64)`: ten lines, the same under walk and compiled. So R-1765, the refusal at a `typecase`, stands for tuples of typed values alone.
- **The ledger's rows whose program is a test** were not run again: the gate runs each `XXX` test.

## Rows

**Opened,** forty-five, each open one with a place in `PLAN.md`: phase 4, "Beside the steps", on the line of its area, but the commands' (section 14), which have a line of their own under "From PLAN's lists of rows, each row its own home".

| Row | Placeholder | Section | Claim, in short | Line |
|---|---|---|---|---|
| R-1749 | NEW-N-1 | 5 | The code generator stops at an overloaded set with a bound that has an operator argument | code generator |
| R-1750 | NEW-N-3 | 12 | An object at an operator argument with two slashes together does not load | code generator |
| R-1751 | rung B's record, `?` | 11 | A top-level variable that an `atomic` block reads first is initialised in that block's transaction | code generator |
| R-1752 | NEW-D-1 | 2 | A trait constraint in a coercion's `where` clause is not read | checker |
| R-1753 | NEW-D-2 | 2 | A variable of a coercion's `where` clause gets no value, so the coercion never applies | checker |
| R-1754 | NEW-D-3 | 7 | A numeral at a number type whose size is a static parameter dies as the class loads | code generator |
| R-1755 | NEW-D-4 | 2 | A size that only a type parameter's bound names is not found inside a type | checker |
| R-1756 | NEW-D-5 | 2 | A function whose parameter type names a `where`-clause variable is refused | checker |
| R-1757 | NEW-D-6 | 2 | Walk passes over a size condition that names a `where`-clause variable | walk |
| R-1758 | NEW-O-1 | 12 | Class files change with the folders of a program's sources | closed |
| R-1759 | NEW-O-2 | 12 | An object `FlatString` of a component of that name prints `String` on the prelude | closed |
| R-1760 | NEW-O-3 | 5 | A dotted call that an `override` and an imported trait's method both take is refused as ambiguous | checker |
| R-1761 | NEW-H-1 | 6 | `ZZ`'s `CHOOSE` answers 1 at a negative upper number | closed |
| R-1762 | NEW-V-1 | 12 | An object with a `var` field of type `()` does not load, on both paths | code generator |
| R-1763 | NEW-V-2 | 12 | A closure that captures a value whose type names an `opr` parameter dies | code generator |
| R-1764 | NEW-V-3 | 12 | A dotted method with static parameters of its own and a varargs parameter dies at its call | code generator |
| R-1765 | NEW-U-1 | 12 | The pairs of a `typecase`'s clauses cannot be taken apart where one type lies below the other | checker |
| R-1766 | NEW-U-2 | 12 | The same of an `if` with a numeral in each pair | closed |
| R-1767 | NEW-U-3 | 4 | Walk refuses two generic declarations whose results are function types over the type parameter | walk |
| R-1768 | NEW-T-1 | 12 | A `typecase` clause's name at a tuple type cannot be taken apart where an element has two traits | checker |
| R-1769 | NEW-T-2 | 7 | An overloaded function refuses an `if` of numerals as its argument | checker |
| R-1770 | NEW-T-3 | 2 | Walk converts no element of a pair in a pair at a generic function's parameter | walk |
| R-1771 | NEW-T-4 | 7 | Walk: pairs of numerals at one type parameter do not meet position by position | walk |
| R-1772 | NEW-X-1 | 3 | The export check refuses a field for its api's explicit getter or setter | checker |
| R-1773 | NEW-Q-1 | 14 | `fortress disambiguate` stops at a component that imports a grammar | commands |
| R-1774 | NEW-Q-2 | 3 | Neither path takes an object with two parameters `_` | checker |
| R-1775 | NEW-L-1 | 3 | A function called by its import's alias dies compiled | code generator |
| R-1776 | NEW-L-2 | 3 | The checker accepts an object that leaves an abstract functional method of two parameters undefined | checker |
| R-1777 | NEW-L-3 | 3 | A type's alias is refused beside another import of its own name, on both paths | checker |
| R-1778 | NEW-L-4 | 3 | A type imported by name is refused beside one of its name imported on demand, on both paths | checker |
| R-1779 | NEW-L-5 | 3 | A function's own name still binds beside its alias, on both paths | checker |
| R-1780 | NEW-L-6 | 4 | Walk refuses overloads whose overlap lies in a tuple parameter beside another, though a third covers it | walk |
| R-1781 | NEW-L-7 | 4 | Walk refuses bodies that cover an abstract method through an element of a tuple parameter | walk |
| R-1782 | NEW-L-8 | 5 | An overloaded generic function as a value at written static arguments dies | code generator |
| R-1783 to R-1790, eight rows | NEW-F-1 to NEW-F-8 | 14 | What `fortress api` dies at, drops or misprints | commands |
| R-1791 | NEW-F-9 | 12 | The checker stops at an api's contract that applies a function | checker |
| R-1792 | NEW-F-10 | 5 | A generic method beside a varargs one of its name dies as it loads | code generator |
| R-1793 | none; the record's own | 14 | `fortress parse` names no fault at a plain syntax error | commands |

There is no row for `NEW-N-2`, a component with the name of a static parameter: N's skeptic repaired it, and `ComponentNamedAsStaticParameter` holds it. R-1774 was drafted as contested; `Specification/basic/functions.tex`, "Function Declarations", calls `_` "the ignored identifier", which settles it.

**Closed,** forty-five, by the rung's commit: N, R-1630, R-1636. B, R-1471. D, R-1673. O, R-1739, R-1758, R-1759. C, R-1680. H, R-1761. V, R-1055, R-1706, R-1707, R-1709, R-1710, R-1720, and R-1084, which the review found repaired. U, R-1422, R-1542, R-1711, R-1715, R-1719; and R-1766 by the gather's `0918afe9d4`. T, R-1546, R-1694, R-1701, R-1714, R-1718, R-1735. X, R-1658, R-1702, R-1733, R-1734. Q, R-852, R-1703, R-1712, R-1730. L, R-1665, R-1692, R-1721, R-1728, R-1731, R-1738. F, R-1227, R-1250, and R-1506, whose commit is that of the test, since the one that mended the dispatch is not known. Not asked for by a section: R-1694 and R-1546, by T's edits, and R-1665, by L's.

**Rewritten:** R-322 (a `label` as a generic call's first argument; not a `throw`'s value), R-365 (its second route, a function expression), R-368 (a gated test), R-559 (its sixth route, narrower), R-851 (its question answered by a run, now `NEGATIVE-VERIFIED`, with an expected failure), R-1181 (an alias of a variable or an operator alone), R-1505 (compiled, every call is right), R-1659 (a reproducer, a test of the team's), R-1713 (its workaround, and a type parameter's case). **Notes:** R-513, R-1147, R-1317, R-1367, R-1452, R-1472, R-1647.

`ledger.py landing-check` prints no finding.

## Each skeptic's repairs, and the ruling

The hashes are of the branches.

- **N:** `c65e790d0d`, two instances of an object at different operators were still one type where the object has a type or a size beside the operator; `362ea7939a` with `47d12ecd73`, a component with the name of a static parameter lost its class; `e7165045bc`, a type at the operator `/` printed without it; `26b2edc892`, the report.
- **B:** `12f0fa1c47`, two comments; `a6b34df451`, the row for a top-level variable that a block reads first, with its test, and a citation.
- **D:** `471808c14d`, `153c864d7b`, `5fcfeccdc8`: an expected failure that held two defects, a sentence of the report, and four rows with their tests. No line of the compiler.
- **O:** `109a4dcc9c`, walk's overload sets went by the place of a reference; `1c81b72c3e`, two sorts by place were left; `cf89cc495c`, the record and R-1760; `706bc204b7`, an import that met rung N's.
- **C:** `8e8f9cb446`, the users of an edited source's classes were not compiled again; `f6d8db61dc`, a name kept its folder where a folder's name holds a comma or a brace, under walk and in class files; `072d1218a5`, the record.
- **H:** `7e8147437f`, the test passed five wrong helpers, so its operands grew; `a56372afbe`, the report.
- **V:** `c641cbe32a`, a declaration over `()` among overloads ran at every value; `3cd38b08b3`, the row R-1764; `a781e789bc`, three cases without a test; `6a8e18b5f9`, `62a854d0f7`, the report and the record.
- **U:** `400483e158`, a throw of a label's, a try's or an atomic block's value failed verification; `494959d476`, the coercion of a union in a clause of another `typecase`, in a tuple, or beside a clause that throws; `dc34c8e0d8`, a regression, a cast to a numeral's own type; `da1cafa5b0`, `39d81994d5`, the report and R-1767.
- **T:** `344043584b`, steps 2 and 4 left their fault wherever another argument of the call converts; `17066b9286`, a program that ran was refused; `a29db1966d`, `8097531a29`, three rows and the report.
- **X:** `aec0c63cd0`, a client's call of a dotted generic method died where the bounds stand in another order; `7368370f91`, an accessor without its types stopped the compiler; `7eb16bc138`, one field declaration of two names; `c8557b4b4a`, the record.
- **Q:** `da74802046`, the refusal inside an object expression named a program that dies; `abf3f5864b`, a test's comment; `ca80e79304`, a member with the name of a size parameter of its own type is refused; `e8f79287da`, the report.
- **L:** `8110e0e762`, walk evaluated the front of a tight juxtaposition twice where it holds no function; `939b4e3240`, `046492f5a6`, four rows with their tests, and a test of the team's that tested nothing.
- **F:** `107ae46955`, the written api left the names of its contracts undefined; `4462206d0b` with `7d064a3431`, one type under two names; `2fd88c4ff5`, a function without written types that another api declares as a variable; `8359775029`, two older defects; `581164bf07`, the report and one sentence of Appendix I.

**The ruling** (`rung-refused-names-and-kinds/JUDGE.md`): Q's `ca80e79304` stands. A member shadows only a declaration whose reach strictly contains the declaration of the member's type, and a size parameter's reach is that declaration itself (`Specification/basic/declarations.tex`, "Namespaces" and "Reach and Scope of Declarations"). Walk dies where such an object is made, and no program of the tree has one.

## Points to report

All land as they are. None holds the push, and each can be undone.

**What a program or a command now does otherwise:**

- **N.point.1.** Compiled, a component that has the name of a static parameter keeps its class: component `T` with a generic function over `T` died at a call of its own function. Beyond the section. `InstantiationMap.getStaticOwner`; `compiler_tests/ComponentNamedAsStaticParameter`.
- **N.point.2.** Compiled, a type at the operator `/` prints with it, `Op[\/\]`, where it printed `Op[\\]`. `nativeHelpers/stringOps.java`; `compiler_tests/OprParamOnlyObjectCompiled`.
- **B.point.1.** On both paths a block that calls `abort()` after a draw draws the same value when it runs again, so a block whose own draw decides that it aborts never ends, which `Specification/advanced/parallelism-locality/transactions.tex:20-23` names as livelock. Compiled, where such a block reads a top-level variable first whose initialiser draws, the task's next draw repeats the initialiser's (R-1751). Of the tests, the demos, the library and microGPT, only this rung's three tests abort and draw. `tests/DrandomAtomicRetry`.
- **C.point.1.** A compile or a check with a switch turned gives its own answer, and no longer the kept one of a run without it. One switch changes a result: a compile with `fortress.disable.contravariance=false` is refused, exit 1, where it said exit 0 after another compile. `ComponentStoreJUTest.testACompileWithASwitchTurnedGivesItsOwnAnswer`.
- **C.point.2.** `ant compileAll` removes the classes of a deleted source and compiles again what uses the classes of an edited or deleted one, so it refuses a source that still uses what is gone. The second half is beyond the section. `BuildSweepJUTest`.
- **H.point.1.** `n CHOOSE k` on `ZZ` prints 0 for `n < 0 <= k`, on both paths, where it printed 1. `tests/ChooseZZOutOfRangeWalk`, `one_library_tests/ChooseZZOutOfRangeCompiled`.
- **V.point.1.** Compiled, a call that chooses among overloads runs a declaration over `()` at the value `()` alone; `f(3)` ran `f(x: ())` beside `f(x: Any)`. `compiler/OverloadSet.java`, beyond the section's files; `compiler_tests/VoidParameterDispatchCompiled`.
- **V.point.2.** Compiled, a name `x1` in a body whose parameter is a pair `x` is the program's own `x1`, a top-level variable's, a field's or a captured local's; it read the pair's first element without an error. `compiler_tests/PairParameterElementNameCompiled`.
- **T.point.1.** On both paths, where the tuples of a branch go to one name or to a parameter of type `Any`, the numerals at one position have one default: `p = if k = 1 then (1, 2) else (3000000000, 4) end` holds a `ZZ64` 1, where it held a `ZZ32` 1. No program of the library, the tests or the demos has the shape. `compiler_tests/NumeralTupleUnlikeDefaults`, `tests/NumeralJoinNarrowestWalk`.
- **T.point.2.** Under walk a `throw` or an `exit` among the results of an expression no longer counts for the numerals' default: `if k = 1 then 1 elif k = 2 then 3000000000 else throw Boom end` gives a `ZZ64` 1, where it gave a `ZZ32`. The compiled path did so before. The same test.
- **X.point.1.** The compiled export check refuses a component that writes a type of the api `A.Part` where its api `A` has its own type of that name. No component of the library, test or demo has the form. `compiler_tests/XXXExportOwnTypeOfTwo`.
- **X.point.2.** A component's getter or setter may leave out its types where the api has the field, which stopped the compiler; and a function or a method that has the name of an api's variable or field of no arrow type is refused with a message in place of a Java exception. `compiler_tests/ExportAccessorTypes`, `XXXExportValueByFunction`.
- **Q.point.1.** Four kinds of programs are refused, on both paths: a getter's or a setter's name without a receiver, also beside a top-level name; two parameters of one name; a size or bool parameter where a type stands; `covariant` or `contravariant` on any static parameter but a trait's, where walk took an object's too. No program of the library, the tests, the demos or microGPT was accepted before and is refused now, but the tests of the rules: `fortress disambiguate` went over 1,882 files of the library and the tests, 62 demos, 1,471 of the compiled test folders and the three model programs. Eight lines of expected words in the team's `compiler_tests/XXX6x.test` and `XXX6z.test` are respelled, before and after in Q's `REPORT.md`, section 1.
- **Q.point.2.** On both paths a field, a getter, a setter, a dotted method or a value parameter that has the name of a size, bool or unit parameter of its own type is refused, where compiled code ran an object's field of that name. Beyond the section, and the judge's ruling. `tests/MemberNamedAsSizeParameterRefused`.
- **Q.point.3.** Inside an object expression the refusal of a trait's field names another form, 'as o.v with o = self bound outside the object expression'. `tests/NakedTraitFieldRefusedWalk`.
- **L.point.1.** Walk evaluates the front of a tight juxtaposition once where it holds no function, as in `(make().n)(3)`; it did so twice. For every program, beyond the section. `tests/TightJuxtFrontOnceWalk`.
- **L.point.2.** Walk refuses an object that defines an inherited abstract functional method of two parameters by one that takes a pair, or the other way round. No program of the tree has one. `tests/AbstractFunctionalTwoByPairWalk`.
- **L.point.3.** Where two imports declare an operator at the same parameter types, one as a functional method and one as a function, walk runs one of the two, where it hung or stopped. The specification makes the program an error, and the compiled path refuses it: R-1147.
- **F.point.1.** `fortress api` writes an api without what another exported api declares, imports what it names from there, asks for no type of what it leaves out, and refuses a component that exports an api without a source. `fortress unparse` prints a long import on one line and a lone operator in braces. `ApiMakerJUTest`; `tools/FortressAstToConcrete.java`, beyond the section's files.

**The rest, by the rungs' lists:**

- **N, class files:** 23 of the oracle's 339 jars differ, for the two reasons of the probe's report; and the descriptor of a type with an `opr` parameter beside a type or a size, of which no library has one. **The team's methods that go,** each with the place where its idea lives on: N's `REPORT.md`, section 6, with the changed lines of the team's `InstantiationMapJUTest`.
- **B, class files:** the 175 that differ are tasks and main classes.
- **D:** no message and no class file changes. One internal answer does, `TypeSchemaAnalyzer.syntacticEq` of two types with static parameters. Where two copies had answered differently, no program shows it: its `REPORT.md`, section 5.
- **O:** no class file of either library changed. It edits `OverloadRewriteVisitor.java`, `stringOps.java`, `CoercionOracle.scala`, `OverloadingChecker.scala` and `ExportChecker.scala` beyond its section's list.
- **C:** no program of step 7 changes its verdict without the clearing. Names in class files change only for a source in a folder with a comma or a brace in its name.
- **H, a helper whose kind the library leaves open:** `partitionL` at a value of 0 or less, the size of `cmp`'s answer on `ZZ`, and the clock `nanoTime`. The test asserts today's answers for the first two.
- **V, class files of the one library:** three entries of `fortress.FortressLibrary.jar`, all by its fifth step.
- **U, library functions that gain a cast:** 76, of them 65 only before a `throw`. One stands in a loop of the library, the function expression of `RelationalPredicateCondition.cond` (`Library/FortressLibrary.fss:5548`), which now makes its triple twice for each element, as correctness needs. No line of microGPT casts in a loop. The table is U's `REPORT.md`, "Points to report".
- **T, a pair whose elements' meet has no class:** three forms, refused as before (R-1768). One library class differs in its code, not in its types, at `strToFloat`.
- **X, components accepted now:** the three expected failures of R-1702, R-1733 and R-1734. `FnNameInfo.boundsFor`, beyond the section's files, renames `Matrix`'s `mul` in four class files of the one library.
- **L, a changed line of the team's:** `tests/XXXImportLocalCollision.fss` names its component as its file, and fails now for the reason that it was written for (R-1659).

## The rungs that did not land

None.

## The items for the curator

No fork and no ask. Each has one answer; it is done, or on a list.

| Id | Kind | Where |
|---|---|---|
| B.skeptic.1 | settled fix | `PLAN.md`, phase 4, the code generator's line, R-1751 with R-1011, R-1344 and R-1345 |
| O.skeptic.1 | settled fix | phase 4, the checker's line, R-1760 |
| U.worker.1, U.skeptic.1 | settled fix | phase 4, the checker's line, R-1765; it belongs to rung J of run 2, below under "Left for the coordinator" |
| U.skeptic.2 | settled fix | done in `0918afe9d4`, R-1766 |
| T.worker.1, T.skeptic.1 | form, settled fix | done in `c971bfc0ed` |

## The specification

`c971bfc0ed`: "A Numeral Whose Conversions Tie" says that where the results of an expression are tuples, the numerals at each position take one default together, each position by itself, with its box, the entry `revival-numeral-results` of Appendix I and `rung-numerals-in-joined-tuples/decision-record.md`. It is decision 9 of the batch's record, section 6, which its section 1 tells the curator as point 7. The text built once from it, `spec-pdf.sh`: 'BUILD SUCCESSFUL' twice, no wrong reference, `EXIT=0`. Rung F's commit holds its own sentence on generated apis, with its `decision-record.md`. No other report lists a sentence made false.

## PLAN.md and review-queue.md lines that name a closed row

The command that the role gives prints fifteen lines, 94 KB. So this is its search with `grep -o` and 150 characters on each side, otherwise unchanged.

```
explorations/coordinator/PLAN.md:63:(F-106), and whether an unmapped public method is skipped or refused is not settled (`coordinator/CLIMB-BATCH-38.md`, "What the batch leaves out"). R-1250, the wrapper's message that names the type and not the method, does not wait for the names work: it can land with its test (the code generator's line
explorations/coordinator/PLAN.md:85:s gather adds (`compile-ladder/climb-batch-42d/RECORD.md`), from its rung A3, settled fixes, the export check and the disambiguator, each test first: R-1658, a component's untyped parameter that its api types refused where another parameter has an array type, `ApiTypeExtractor.sameParamTypes` to compare
explorations/coordinator/PLAN.md:85:md`); each row names its test or its probe. From its rung A: R-1701, the numerals at one position of a join's tuples given one default together, and R-1714, an argument whose results are tuples of numerals, in `Functionals.preDefault` (both settled by `Specification/basic/inference.tex`, "A Numeral Whose
explorations/coordinator/PLAN.md:85:Conversions Tie"); R-1712, the modifier of variance refused on a function's, a method's and a type alias's parameter, piece V1 of `representation-design/05-variance.md`; and R
explorations/coordinator/PLAN.md:85:1713, after the answer to A.worker.2 (review-queue item 718). From F: R-1702, the export check asking `NodeUtil.declaresSetter` (settled by `basic/components/source-code.tex`, "Export Statements"), and R-1703, a getter's naked
explorations/coordinator/PLAN.md:85:a parameter of type `Any`, with walk's R-1558. From Z: R-1716, a coercion under its object's conditional extensions, together with R-773. From G: R-1718, a `typecase` clause's name over a union, two tuple types met element by element (settled by `basic/expressions/typecase.tex`, "Typecase Expressions"
explorations/coordinator/PLAN.md:86:tex`, "Subtype Rule", and the compiled checker). From the probe `perf-probes/dispatch-functional-methods/` of 2026-12-22, two defects of walk: R-1665, an operator that two on-demand imports bring, one as a trait's functional method and one top-level, which stops at `Evaluator.getOp` (settled by 
explorations/coordinator/PLAN.md:86:expansion that takes a tuple; R-1728, a functional method's tuple parameter read as its elements; R-1731, an imported type of a library's name, with R-1692; R-1736, a numeral at a function value's call, which needs function values that carry their arrow type or ends when walk runs the checker (P-12); and
explorations/coordinator/PLAN.md:87:- The code generator: R-1055 and R-1056; R-1084, an arrow coercion of a function argument, and R-1088 beside R-818's forms; R-1086 and R-1228, an overloaded varargs method or a
explorations/coordinator/PLAN.md:87:batch 42's gather adds (`compile-ladder/climb-batch-42/RECORD.md`), from its rung F, a settled fix for the code generator's rung of the batch after: R-1542, compiled, `throw f()` where `f`'s declared result is an exception trait failing the JVM's verification as its class loads, 'VerifyError: Bad type on
explorations/coordinator/PLAN.md:87:built step 1 of T1's design (`reviews/architecture-debt-2026-12-22/evidence/runtime.md`); its steps 2 and 3 are open. Climb batch 44's record adds: R-1250, the refusal of an unmapped Java type that does not name the method, can land with its test; a gated test of R-368's refusal is owed beside it. Climb
explorations/coordinator/PLAN.md:87: lacks; and R-1708, a function over `Any` at the type of a function of a pair, a new kind of wrapper class in the class loader. From A: R-1711, the coercion of a union, which needs a clause form with an `else` in `CoercionDesugarer`, and R-1715, a narrower pair out of an `if`. From Z: R-1717
explorations/coordinator/PLAN.md:87: a written reference to a name of several generic declarations passed as a value, with R-1489. From G: R-1719, a function's result cast to its declared arrow or tuple type, with R-1422, after its own look at the hot loops, since library functions get the cast
explorations/coordinator/PLAN.md:89:  - A look at the cause first: R-1689, a value opened to a type, which fails verification; and R-1694, a numeral in one branch's pair, which dies where the pair is bound to names.
explorations/coordinator/PLAN.md:97:  - R-1506, whose program passes since a commit that nobody has named: a gated test is made from its probe, then the row closes.
explorations/coordinator/PLAN.md:128:- The code generator's other gaps on microGPT's path, each row its own home: the APL base's `typecase`, by reading against the shapes of R-1711 and R-526: a `typecase` body compiles (`compiler_tests/TypecaseBodyCoerceRungG`), and which of these shapes the base meets is not traced (C4's two
explorations/coordinator/PLAN.md:199:and `Matrix`'s types with a sized range subscript for `Array2`'s columns and rows; the code generator's other gaps on microGPT's path (the shapes of R-1711 and R-526, the 37 sites, R-537, R-322); its gaps on generic and functional methods, intersections and varargs (R-559, R-594, R-643, R-724); the
explorations/coordinator/PLAN.md:211:- **The build keeps the classes of a deleted source**, from climb batch 43's rung X (`compile-ladder/climb-batch-43/RECORD.md`), a settled fix: R-1680, `ant compileAll` made to remove the classes of a Java or Scala source that is gone, since the build should hold only what the tree's sources make (
explorations/coordinator/PLAN.md:212:s value; 6, two regular expressions of the class loader (`runtimeSystem/MethodInstantiater.java:135` and `:280`; the Derby jars stay, P-210); and 7, R-1673. A look or a probe first: 8, R-1587; 9, R-1674; 11, R-1680 (the line above); and 12, the checker writes which declaration a call runs and the code
explorations/coordinator/PLAN.md:213:), its open items. Ready: 2, the switches that the store's names lack, `fortress.analyzer.*` and `fortress.disable.contravariance`; 3, R-1699; 4, R-1250, with the gated test of R-368's refusal; 5, two small ones of the caches, the name of a `_` parameter without its folder, and one question for "was
explorations/coordinator/PLAN.md:213:link-check/`) over the compiled suites and step 7's programs. A look or a probe first: 8, R-1688 with its kin, then R-1689, R-1693 and R-1694; 9, R-1692, walk's endless loop at `import PlusOf.{Foo, opr +}`; 10, one order of declarations; 11, step 7 without clearing the folder between two programs, one
explorations/coordinator/PLAN.md:219:- **`fortress api` writes what another exported api declares** (R-1227), a settled fix of the tool: it writes `run` into the api of a component that also exports `Executable`, and since climb batch 44b the compiler
explorations/coordinator/PLAN.md:225:md`, its probes `perf-probes/variance/run.sh`, and what it asks of rungs C1, C3, L2a and L3a is in the rung table and documents 1 to 3. Left: R-1712, the variance modifier accepted on a function's, a method's and a type alias's parameter; R-404's two expected-failure tests, one compiled and one
explorations/coordinator/review-queue.md:602:- **369, Does R-852 leave `CONTESTED` for `NEGATIVE-VERIFIED`, now that its run answers its question?.** Not consequential: a row's status is the record's to set by its
explorations/coordinator/review-queue.md:602:rules; R-852 states its run.
explorations/coordinator/review-queue.md:733:- **584, Three tuple forms that still fail on the compiled path (R-1054, R-1055 and R-1056); told.** Settled or stale. Told: P-180 and the list for the batch after hold the three: R-1055 and R-1056 with R-818's other forms, item
```

## The pass

**FACTS, new:** F-646 (one reader and one writer of the compiled names), F-647 (a compiled task's begin and end), F-648 (the kind environment counts its reads), F-649 (a component's own type in several exported apis), F-650 (a getter through a receiver only), F-651 (a size where a type stands), F-652 (a member beside its type's size), F-653 (`fortress api`), F-654 (walk's names without a folder), F-655 (a compiled run's cost by its folder), F-656 (the integer helpers' reference), F-657 (two expressions of one text), F-658 (the coercion of a union), F-659 (walk's reading of imports), F-660 (a field at the front of a juxtaposition).

**FACTS, rewritten for what changed:** F-316, F-623 and F-640 whole; F-36, F-71, F-73, F-97, F-106, F-158, F-229, F-235, F-236, F-282, F-341, F-354, F-370, F-376, F-378, F-380, F-385, F-429, F-469, F-473, F-505, F-519, F-538, F-547, F-561, F-564, F-582, F-586, F-589, F-594, F-603, F-606, F-611, F-612, F-636, F-638, F-642, F-643. F-37, which rung U's record names, needs no change: its sentence on R-1711 had gone before.

**FACTS, only cited lines:** F-140, F-383, F-408, F-444, F-456, F-483, F-484, F-490, F-492, F-502, F-503, F-521, F-549, F-556, F-557, F-558, F-562, F-563, F-565, F-572, F-574, F-580, F-593, F-602, F-645; and those of F-354, F-547, F-561 and F-603. F-519 keeps its line numbers, which are those of the code that it names.

**POSITIONS:** P-194, its two facts: the names' share of the class files by the probe's count, and that the first half, one encoder and one decoder, stands. What it decides did not change.

**Not taken into FACTS:** the probe's fact that no class file of either library has a package-private member (`perf-probes/names/REPORT.md`, section 7). Only a rung that codes the beginnings of class names would act by it, and the probe leaves that step for after the switch-over.

**Sentences of my own, and the question that keeps each** (would a worker act otherwise without it, or misread another; or is it the evidence):

| Entry | Sentence | Kept by |
|---|---|---|
| F-538 | More is out of reach while a descriptor holds each class's full name | a worker would plan for the older simulation's 12 % |
| F-538 | A program takes as long with shorter names | the reason to do it is the bytes, not the time |
| F-603 | The declaration whose static parameter is bounded by a type at an operator argument | a worker would take the entry's rule to hold there (R-1749) |
| F-547 | A coercion's own `where` clause, and walk's condition over a clause's variable, among the limits | the entry says that every condition is decided at a coercion and at a call |
| F-97 | Two programs of one name cannot stand on one library's list | the one folder makes a name mean the last one compiled |
| F-378 | The elements of a tuple parameter have no name in the body's scope | a worker would bind them again, as `addParams` did |
| F-376 | The arrow or tuple type of another class among the ranges, and in the title | the title said when an arm is cast, and left this out |
| F-380 | The join has the tuple type that holds the others | the rung's draft said that such a join is refused, which the gather's commit made false |
| F-380 | A `typecase` of tuples of typed values alone keeps their union | "any join" would mislead at R-1765; the record's own run draws the line |
| F-380 | An overloaded function refuses a join of numerals | the sentence before it says that a type parameter takes one |
| F-341 | Pairs of numerals at one type parameter among the limits | the entry gives the rule for several numerals at one parameter |
| F-282 | A field does not meet an api's explicit getter or setter | the entry gives the mirror as valid |
| F-429 | An alias of a function under walk, and its own name beside it | "binds" alone would send a worker to a compiled call that dies |
| F-649 | The component dies at its own run where no exported api has its name | the entry's rule would read as a repair of R-320 |
| F-653 | Two names of unlike apis that hold one declaration are two to the tool | the entry says that the tool compares as the export check does |
| F-659 | Two imports' declarations of one signature are compared with nothing | "one overloaded name" would read as a check |

**Rules of work, for the skill writer:**

- `ledger.py close` takes a unit-test class by its bare name where it is a Java class, and none that is a Scala class. For a Scala class: close with `--test none` and a `--note`, then `rewrite` the row with the class's path as its reproducer.
- `ledger.py add` numbers in the order of the calls, so the placeholders can be given their numbers first and the rows added after one `check --rows` over all of them.
- Cited lines can be mapped by the hunks of `git diff -U0 <base> HEAD -- FILE`: a line before a hunk moves by the sum of the hunks above it. No cited line of this batch was itself changed.
- `fortress parse FILE` ends with exit code 1 and no message at a plain syntax error; `fortress parse -debug stacktrace FILE` prints it (R-1793).

**Rules from the rungs, for the skills:**

- *N:* a new class of the revival has no copyright header. To show that a change of the names' spelling changed nothing else, spell the old jars anew and compare the bytes: `explorations/perf-probes/names/tools/Respell.java`; `Respell` and `DiffNames` there need `-Dfortress.autohome=<tree>`.
- *C:* `build-and-caches.md`, "Two layers of code", the bullet "A Java or Scala source deleted or renamed since your tree's last build": false now. `ant compileAll` is enough, and it refuses a source that still uses a deleted class. `SKILL.md`, "Rules for every task", names the same step, "as `ant clean` after a deleted source". `compiler.md`, "Testing an edit here", first bullet: "nor every `-D` switch" is false; a class put before the build's is still in no name. The same section's sentence on `fortress.disable.contravariance` under "Traps of the compiled path" is too wide: R-851's line says where it holds. `gate.md`, "The suite on the compiled path": the JVM compiles all programs into one caches folder, out of which they run. A new switch of the compiler, the checker or walk goes into one of the two lists of `ProjectProperties`.
- *D:* none. *O:* two apis of one file name are told apart by the declaration or the api, never by the path (F-354).
- *V:* `compiler.md`, "Traps of the compiled path": an object whose one value parameter is a pair runs now, and so does a function of no parameters at a parameter whose arrow type its own coerces to (R-1084).
- *X:* `library.md`, "Designing a change", the list of the export check's matches. The bullet on a field becomes: by the getter and the setter that it declares, a getter unless it is `hidden`, a setter where it is `settable`; the component has each, an explicit one or by a field of the name and type, `var x`, `x := e` or `settable x` for the api's `settable x`; a component's field that is `private`, or that has a getter, or by `settable` a setter, where the api's has none, matches no field. New bullet: the types of an extends, an excludes and a comprises clause and the bounds of a static parameter, in any order.
- *Q:* `revival-changes.md` takes the four refusals and the member beside its type's size (F-650, F-651, F-652, F-594, F-611).
- *L:* `interpreter.md`, "How walk evaluates a program": "It reads a declaration whose only parameter is a tuple as if the tuple's elements were its parameters" is no longer true of a functional method's one parameter beside `self`.
- *F:* `fortress api -out P.fsi P.fss` leaves out what another exported api declares, so the written api need not be edited for `run` (F-653).

**Terms that a reader of these entries needs:** *schema*, the arrow in a compiled name that tells declarations of one name apart; *stamp*, what the class loader does when it makes an instance's class from a template; *kind environment*, the checker's table of the static parameters in scope, with the size conditions; *place of a draw*, the task's position in the sequence of `drandom`'s values; *front* of a juxtaposition, its first item.

## Left for the coordinator

From `coordinator/CLIMB-BATCH-45.md`, "After the landing", what no stage of this run does:

- `process-engineering/record-growth/rungs.csv`: the phases of the batch's table.
- `perf-probes/names/REPORT.md`, section 7, "For FACTS": done here (F-538, F-646, F-385, F-603), but for the package-private members, above.
- `PLAN.md`: the closed rows and lines above; "The build keeps the classes of a deleted source"; of climb batch 44's review, items 2, 4, 5, 10 and 11 and R-1692 and R-1694 of 8 and 9, all landed; of climb batch 43's, 7 and 11, and half of 6, since `MethodInstantiater`'s `replaceFirst` went with rung N and its `replaceAll("[/]", ".")`, now `:278`, stays; the line of phase 6 on the class-file read names `xlationForGeneric`, which is `xlationFor` now; run 1's line under phase 6 and "Where we stand" in their landed form. Two landed clean-ups there have no row: on the checker's line of phase 4, `OverloadingChecker.isOprParameterMethod` reading the class `ParametricOperator` (D4.skeptic.6), by rung D, and the field readings of `ExportChecker` and `VarianceChecker` made to read `NodeUtil`'s predicate (G3.worker.3), by rungs X and Q, but for `equalAbstractMember`, which stays with R-1772. And R-1084, on the code generator's line and on Q-walk's ("The review's corrections").
- **For run 2, rung J:** with a `typecase` typed by the join of its clauses' types, `CodeGen.forTypecase` has to call `castResult` after each clause and the `else`, as `forIf` does, or `compiler_tests/ResultAtSubtypeArrowReturned` turns red, by reading. J's section in the batch's record does not say so yet, and R-1765 closes with it.
- The places that still empty a caches folder, each with its reason: rung C's `REPORT.md`, "The other places that empty a folder" (P-211).
- F-53, F-240 and F-97 name climb batch 44b's gate as the last landed one; they take this gate's values after the landing.
- `Specification/fortress.pdf` and the web pages under `docs/specification/revival/` hold neither rung F's sentence nor the record's. The PDF of the text at `c971bfc0ed` is built.

Found on the way, not repaired, since the gate reads the file or it is not this batch's:

- **`explorations/coordinator/tools/seed-worktree.sh:136` fails about one time in three** where the commit differs from the base build in many source files: under `set -o pipefail`, `git diff ... | head -5` ends with 141 when `head` closes the pipe first, and the script stops without a word after "tracked files:". Measured by that line alone, 76 of 200 runs. So `spec-pdf.sh` failed once here and passed on the next run. The mend: `sed -n 1,5p` in place of `head -5`.
- `ProjectFortress/test_library/oddJuxtComp.fss:15` and its api, `oddJuxtComp.fsi:14`, differ in an `excludes` clause, so `fortress link tests/oddJuxt.fss` on the one library is refused, rightly. The gate compiles the program and does not link it. The fault is in the test's own files; on the base too (rung O).
- A folder `/h2.cache` of 39 MB at the root of the file system, left by a script of rung B's worker.
- The probe of the names, D-2 and D-5: a Java `Signature` spelled as a compiled name, and a local variable's name escaped twice in a stamped class. No Fortress program shows them.

New rows without a line in `PLAN.md`: the four that closed in the batch, R-1758, R-1759, R-1761 and R-1766. None else.

Defects read in the code, with no run that shows them:

- Three sets of library names in the compiler still hold both libraries' names, whichever is read: `NumeralCoercionFold.LIBRARY_APIS`, `CoercionOracle.libraryApis` and the one in `TypeWellFormedChecker` (rung O's `SKEPTIC.md`, "The questions").
- Under walk a task sets the current task in its own `compute`, and `Evaluator.java:289` and `:380` put it back after `invokeAll`, not in a `finally`; after a `NullPointerException` or an `Error` out of a task the thread's current task is wrong. Both end the program today (rung B's `REPORT.md`, "Defects").
- A cast of a compiled tuple makes a new tuple also where the value has the wanted class already, where a function's cast tests first (`InstantiatingClassloader`, the tuple's `castTo`; rung U's `REPORT.md`, "Defects"). No wrong answer: it is the cost of U's casts.
- The team's code without a caller since this batch, left with its idea in the tree (P-210): `IsAnArrowName.forParam` and `forLValue`, whose idea lives on in walk's set `arrows`; `Naming.TUPLE_OX` and `ARROW_OX`.

## The review's corrections

The review read `c9d43626d0`'s code and ran small programs of its own on it, on the base and on the trees of rungs T and U. Corrected in this file and in FACTS: F-128's clause on R-1084, the line of `seed-worktree.sh`, and two lines of PLAN that name landed work without a row. Two findings needed the code. The judge ruled on both, `JUDGE-review.md`, and `REPAIR-review.md` tells the repair.

**1. A join of tuples whose results are a tuple's value and a written tuple with a numeral died where the value has the narrower type.** For `trait Shape`, `object Disc extends Shape`, `p: (Disc, ZZ32)` and `s: Shape`, the call `fst(if x = 1 then p else (s, 2) end).say()` with `fst[\S, T\](q: (S, T)): S` prints `sq` and `disc` on the base and on rung U's tree, and died on rung T's and on the merged code, on both libraries:

    Caused by: java.lang.IncompatibleClassChangeError: Class \=ConcreteTuple⟦RvH\%Disc,...FZZ32⟧ does not implement the requested interface \=Tuple⟦RvH\%Shape,...FZZ32⟧

So do `Cell(if x = 1 then p else (s, 2) end)` for `object Cell[\T\](v: T)` and `idt(...)` for `idt[\T\](q: T): T`, each held or returned at a parameter of type `Any`, which ran on the base. `(a, n) = if x = 1 then p else (s, 2) end`, its assignment form, and the same out of a `typecase`, a `try` and an `atomic` block were refused on the base with a message, and compiled and died from `0918afe9d4` on. At a declared pair, `two(if ... end)` for `two(q: (Shape, ZZ32))`, the compile stopped on the base, and the run died on the merged code. Walk runs all of them.

The cause: `Functionals.joinInto` gave every block of the join the join's type, `(Shape, ZZ32)`, also where the block's last expression stayed the value `p`, of type `(Disc, ZZ32)`. `CodeGen.castResult` compared the block's type with the join's, found one class, and wrote no cast. The gated tests held written tuples alone, which `joinInto` makes at the join's type. With `(p asif (Shape, ZZ32))` in the value's place, the `if` bound to two names, the call of `fst` and the `typecase` ran on the merged code, so a cast of the value where it stands was enough. `castResult` in `CodeGen.forTypecase`, which "Left for the coordinator" asks of run 2's rung J, would read the block's type too, and not mend the `typecase` by itself.

**Repaired in `54de154455`,** in the checker: `joinInto` holds such a value at the join's type by a type assumption, `heldAt`, which the code generator compiles to a cast. The judge found a second place with the same fault, beyond the one above: a value that an inner `if` had coerced, which `joinInto` takes out of that coercion, as in `(a, n) = if x < 3 then (if x = 1 then p else r end) elif x = 3 then t else (s, 2) end` for `r: (Disc, ZZ64)` and `t: (Shape, Any)`. That program died on the base too. `CodeGen.java` and `0918afe9d4` stay. `compiler_tests/TupleBranchesWiderBesideNumeral` holds the forms, and no class file of either library changed.

What rested on the repair, and stands as written: R-1715 and R-1766 as closed; F-380, "The join then has the tuple type that holds the others" and "a call's tuple may stand beside a tuple of numerals"; and T.point.1. F-640 says now who casts such a value.

**2. R-1084 is repaired, by rung V's first step,** which nobody had noticed: `compiler_tests/XXXArrowCoercionThunk` passes, so the gate's `testFast` is red at it, 'Did not see expected failure'. Its program prints PASS on both libraries. The wrapper that an arrow coercion makes for a function of no parameters has one parameter of type `()` and reads it. The test is the plain `ArrowCoercionThunk` since `1975f7acc6`, `ArrowCoercionThunkLink.test` is gone, and the row closed by `374bc8ac3d`.

## Revival changes, for the skill writer

### Rung N (`rung-one-reader-of-names`)

Revival change: none. The names keep the team's spelling, and the repairs bring the tree to what the team's specification says of a dotted call, of an operator's name, of the namespaces and of overloading. In the class of a generic operator whose name holds a slash, the slash is now escaped, which the team's papers on the names do not speak of.

### Rung D (`rung-checker-doubles`)

Revival change: none. No program is accepted, refused, compiled or answered otherwise. The one internal answer that changes, whether two types with static parameters are alike, now follows the comment of the team's own function, "syntactically equivalent under alpha renaming" (`TypeSchemaAnalyzer.scala`, 5a68404fdf).

### Rung C (`rung-what-names-a-kept-result`)

Revival change: none. The names of kept entries, walk's internal names, the build's sweep and the gate's folder are no part of the language, and no source of the team states another rule for them.

### Rung H (`rung-helpers-against-a-reference`)

**The change.** The team's walk answered 1 for `ZZ`'s `n CHOOSE k` at a negative `n` (`interpreter/glue/prim/BigNum.java:286-304`, `choose`, at `a874948ac`, copied into `simpleArbitraryPrecisionArith.choose`). It now answers 0 there, on both paths, as `tests/ChooseZZOutOfRangeWalk.fss` and `one_library_tests/ChooseZZOutOfRangeCompiled` show. Reason: `basic-lib/basic-integers.tex`, "Integers", opr CHOOSE: "If n<0 or n>m, the result is 0"; the team's own `CHOOSE` on `ZZ` in the compiler's prelude (`CompilerBuiltin.fss:532-546` at `a874948ac`) and its helpers of the fixed widths give 0 too. The values at `k < 0` and at `k > n` for a natural `n` had changed before, for the same reason.

**Provenance.** Climb batch 45, rung H; the earlier half is climb batch 37b's rung U, R-887.

### Rung X (`rung-export-check-headers`)

Revival change: none. The four repairs bring the check to the team's own text, `Specification/basic/components/source-code.tex`, "Export Statements", and `Specification/basic/components/type-inference.tex`, "Type Inference for Components"; no program means anything else than a source of the team says.

### Rung B (`rung-task-set-once`)

Revival change: none. The tree now does what the team's text says of an abandoned evaluation, that its effects are discarded (`Specification/basic/expressions/atomic.tex:90-93`, `Specification/advanced/parallelism-locality/transactions.tex:15-18`); no text of the team's speaks of a draw. Step 1 changes nothing that a program can see.

### Rung L (`rung-walk-imports-and-overloads`)

Revival change: none. Walk now does what the specification says at each of the five places, and the compiled path did so before.

Provenance: climb batch 45, rung L.

### Rung T (`rung-numerals-in-joined-tuples`)

The change: the section "A Numeral Whose Conversions Tie" is the revival's own text, and it does not say how it reads the numerals of tuples. Both implementations now bind `(a, b) = if c then (1, 2) else (3000000000, 4) end` as a `ZZ64` and a `ZZ32` (`compiler_tests/NumeralTupleUnlikeDefaults`, `tests/NumeralJoinNarrowestWalk`). The Working Draft of February 2011 does not say how such a numeral is read. The reason: a variable has one type, so the numerals that it can hold take one default together, and each name has its own.

Provenance: climb batch 45, rung T; the reading by position is the record's decision 9 of its section 6.

### Rung O (`rung-one-order-of-declarations`)

Revival change: none. The order of a class file's parts, and the run time's tables, are no rule of the language. A component that has the name of a component of the library that the compile does not read was valid before, and now runs.

### Rung F (`rung-owed-tests-and-api-tool`)

**The change.** The Working Draft says of a generated api: "This API contains declarations for all definitions in $C$ that are not declared in other APIs exported by $C$, and that do not include the modifier `private`" (`Specification-1.0-frozen/preliminaries/overview.tex:449-452`). The team's tool, `nodes_util/ApiMaker.java`, read no exported api and wrote every definition, so the api of a component that also exports `Executable` declared `run`. The tool now writes what the Working Draft says (`ApiMakerJUTest`). Where a declaration that it writes, or its contract, names what another exported api declares, it also writes the import of that name, of which the Working Draft does not speak. The reason: one definition must not satisfy declarations of two exported apis (`Specification/basic/components/source-code.tex`, "Export Statements"), so the compiler refuses a component with an api that the team's tool wrote; and an api that names a type has to declare or import it.

**Provenance.** Climb batch 45, rung F, R-1227; commit `cfa802dd4a`. The export check refuses such a component since `136a67f64` (R-1605).

### Rung Q (`rung-refused-names-and-kinds`)

**The change.**

- The team's 2012 compiled checker accepts the `covariant` and `contravariant` modifiers on the static parameters of a function, a method, a type alias and an object, and checks their use on a trait alone (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/VarianceChecker.scala` at `a874948ac`: "as these cannot have variance clauses"). Both paths now refuse the modifier on every static parameter but a trait's: `compiler_tests/XXXVarianceOfFunctionParameter`, `XXXObjectParameterVariance`. The reason: the team's later Types chapter gives the modifier to "a static parameter of a trait declaration" (`Documentation/Specification/Prose/Language/types.tick:322-323`), and nothing read it elsewhere.
- The team's name binding resolved a getter's naked name in the body of its type to a top-level variable or function of the name, though its shadowing rule and its note on getters exclude it (`Specification/basic/declarations.tex`, "Reach and Scope of Declarations"; `basic/traits.tex`, "Method Declarations"). Both paths now refuse the reference and name the receiver form: `tests/GetterNamedNakedRefusedWalk`.
- The team's name binding accepted two parameters of one name, and a size parameter where a type stands, against `basic/declarations.tex`, "Reach and Scope of Declarations", and `basic/trait-parameters.tex`, "Nat and Int Parameters". Both paths now refuse them, and a member of a trait or an object with the name of one of its own size parameters: `tests/TwoParametersOfOneNameRefused`, `tests/MemberNamedAsSizeParameterRefused`, `tests/SizeParameterAsTypeRefused`.

**Provenance.**

Climb batch 45, run 1, rung Q; R-1703, R-852, R-1730, R-1712; the batch record's section "What is refused from now on".

### Rung V (`rung-void-and-lone-pair-parameters`)

Revival change: none. The specification gives each of these programs its meaning, and the compiled path now follows it; no source of the team says otherwise.

### Rung U (`rung-results-at-declared-types`)

Revival change: none. Each program ran under walk as the team's texts say, and now runs so compiled. No rule of the
language and no library text changed.
