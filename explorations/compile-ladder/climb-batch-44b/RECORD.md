<!-- The record of climb batch 44b, run 2 of explorations/coordinator/CLIMB-BATCH-44.md: the ten repairs P, A, F, Z, G, W, M, E, B and K with their commits on main, what ran on the merged tree, the rows opened and closed, each skeptic's repairs, the points to report, the items for the curator and where they went, the entries of FACTS with what keeps each sentence, what is left for the coordinator, and each rung's revival change for the skill writer. -->

# Climb batch 44b: the record

Ten repairs on the landed tree of run 1, each cut from `04d3f8648b`. All ten were approved by their skeptics and are on `main`. No ruling was asked, and nothing was contested. The gather's head before its first commit is `fe14959283`.

## The commits, in their order

| Rung | Slug | Branch head | Commit on `main` |
|---|---|---|---|
| G, six kinds of valid programs that died compiled | `rung-compiled-dying-programs` | `9a8a6cc682` | `211f87a304` |
| E, the export check: one definition for two apis, each api's own errors, `where` clauses | `rung-export-check-two-apis-where` | `7849d8f923` | `136a67f649` |
| B, the library's integers in either order, a numeral beside a value at `Any`, `=` by value | `rung-library-integers-order-of-operands` | `e5e6723b6a` | `d64982b2c4` |
| A, what the checker accepted and the program then died of | `rung-checker-accepts-what-dies` | `33a2d11937` | `572d18036b` |
| Z, an uncomputed size, a reference to an overloaded name, a coercion's object clause | `rung-sizes-uncomputed-reference-coercion` | `86e5b4c380` | `9f69d006f9` |
| M, a program's own type beside a run-time class, a name twice in one reach | `rung-own-type-beside-runtime-class` | `1943756f0a` | `d1fffa28d1` |
| F, fields: an inherited one, a getter of another type, a naked reference, the setter's text | `rung-fields-inherited-getter-naked` | `74c55c3c24` | `2552ca2ea2` |
| W, walk's load check over expansions, and `override` at `Any` on both paths | `rung-walk-load-check-override-any` | `c741b72fcd` | `c6cb96b66b` |
| K, a failed class's first error, the array factories' witness, a grammar's parentheses | `rung-loader-first-error-array-witness` | `c9909d7b88` | `f915db8ac1` |
| P, a tuple or the void value at a parameter of type `Any`, compiled | `rung-tuple-at-any-parameter` | `b914d10c2d` | `ff6e636868` |

Four commits of the gather follow. The code that the gate tests is `23f5436ec4`'s.

- `436679163c`: the two counting stages' copies follow the static checker, which checks the variance of an api too.
- `c88c56dd4f`: a `typecase` clause's name has the selector's type where that lies below the clause's. A and G each needed the other here; the line is narrower than the one that both skeptics wrote, which broke G's test on a conditional of two objects.
- `f69391cc7b`: the code generator reads a coercion with the bounds of its object's `where` clause, as the checker does. Z and G met there: `tests/WhereBoundCoercionWalk` stopped the code generator.
- `23f5436ec4`: an expected failure for what is left of G's first new row, now R-1718.

The order is that of the first changed line in each file that two rungs edit; F and W form a cycle, which the manifest's order broke. git stopped at one place, `CodeGen.methodCall`, where the record's lines stand. Each rung's `record.md` was folded into the project's record and did not land.

The record's commits: `35f1b16e1f` (new rows), `6bd036efc4` (rows rewritten), `0700fd0ac8` (closes), `c7291d85c8` (FACTS and POSITIONS), `adba0ce391` (the specification), `6d967049cc` and `d795e9d68a` (cited lines), `239150c218` (PLAN), and this file's.

**The repair for the review,** ruled by `JUDGE-review.md`, after the gate's first run: `f54c946765`, the code generator reads a type's members, and the declarations among which its class dispatches, with the bounds of the type's own clauses; and `6a6a4717b7`, two expected failures with their rows. `REPAIR-review.md` says what was done and why. The code that the second gate tests is `6a6a4717b7`'s.

**The repair for the gate,** ruled by `JUDGE-gate.md`, after the second gate, whose one red line was `tests/XXXWhereVariableObjectWalk.fss` compiled: `7f970db527`, a dotted call on a value of a type variable whose bound names a `where`-clause variable goes to the bound's nearest supertype that a class has, else to the variable's own class; and `1a0e96e513`, two rows with the second one's expected failure. `REPAIR-gate.md` says what was done, and where a run on the base departs from the ruling. The code that the third gate tests is `1a0e96e513`'s.

## What ran on the merged tree

By the gather, on `f69391cc7b`, built with both libraries; nothing of it was run again. The commit after it adds one test only.

- **On both paths, compiled against the one library, PASS:** `MeetTuplesAndNumerals`, `MeetReceiverAndNumerals`, `MeetOneCallTwice`, `MeetOverrideAndReceiver`, `MeetOwnTypesAndRest`, `OverrideAnyOwnType`, `OverrideAnyOwnTypeNone`. **Compiled, PASS:** `MeetEqualityByValue`, `OwnNameAndZero`.
- **`v.m((1, 2))` for a `v` of a type variable** (P, G) is a case of `compiler_tests/TupleArgumentAtAnyCompiled`, which passes. `SkTupArg2`, `SkBool`, `SkAbove` and `AboveSelectorTuple` give what their skeptics say, and so does the program of Z's `SKEPTIC.md`, section 5.
- **`LoneAnyBesideVarargsChoice`** (P, W) passes under walk and not compiled: `f(n)` beside `f(x: Any)` and `f(xs: ZZ32...)` dies, 'NoSuchMethodError'. A program of that call alone dies so on the base too. It is a form of R-1507, which has the note.
- **Tests:** 284 cases of `compiler_tests/`, 127 of `one_library_tests/` and 96 programs of step 7's list on the final code. Before the last small change to `Misc.scala`, and not repeated: the 47 changed tests of `tests/` under walk and the 32 new programs of step 7's list. Before both repairs: the unit tests on method size, tree read-back, class-load failure, the choice of a declaration and the checker's memories.

## The record's own runs

On `23f5436ec4`'s code, against the prelude, in a private caches folder copied from the tree's, beside the gate.

- `FnVariance.fss` (R-1712) compiles and prints 3, 4, 5. `TypedTuplesUnlike.fss` (R-1713) prints 5 and 3 under walk and is refused compiled, 'Right-hand side has type OR((ZZ32, ZZ64),(ZZ64, ZZ32)), but left-hand side is a tuple of 2 variables.'
- `NumeralPairBesideAnyParam.fss` (R-1558, R-1705) prints `g(p: Any)` and `h(p: Any)` for the numerals under walk and compiled.
- The probe of R-1732, whose component leaves out the aliases of its api: `fortress compile AliasMethod.fss`, rc 0, no message.
- R-1227: `fortress api -out ApiRun.fsi ApiRun.fss` writes `run(): ()`, and `fortress compile ApiRun.fss` then says 'Multiple declarations: {(ApiRun.run,Executable.run)}', rc 255.
- R-1739, seen by M's skeptic: `rung-own-type-beside-runtime-class/programs/FlatString.fss` compiles and dies, "Type 'FlatString$FlatString' ... is not assignable to 'com/sun/fortress/compiler/runtimeValues/FJavaString'"; the same program under the name `FlatStrong` prints PASS.
- A `typecase` over `Vec[\ZZ32, 3\]` and `Vec[\ZZ32, 4\]` that is a function's whole body, its clauses' values numerals, prints 3, 4 and 0 at a declared `ZZ32` and 4 at a `ZZ64`. R-340 had held this form as not run since.
- **Open rows without a gated test, against the one library,** whether this batch mended one: the programs of R-1542, R-1546, R-1623, R-1669, R-1687, R-1688, R-1689 and R-1690 fail as their rows say. That of R-1506 runs right, `f(xs: ZZ32...)` at `f(a)`, `f(a, a)` and `f()`, and on the base too, so an older commit mended it. Its row has the note.

## Rows

**Opened,** each with a place in `PLAN.md`, phase 4, "Beside the steps", on the line of its area:

| Row | Placeholder | Section | Claim, in short | Line |
|---|---|---|---|---|
| R-1701 | NEW-A-1 (by the gather) | 7 | Two names cannot be bound to tuples of numerals with unlike defaults | checker |
| R-1702 | NEW-F-1 (by the gather) | 3 | The export check refuses a component's `var x` for its api's `settable x` | checker |
| R-1703 | NEW-F-2 (by the gather) | 3 | A getter's naked name beside a top-level name is accepted, on both paths | checker |
| R-1704 | NEW-P-1 | 3 | Walk: `c.x := ()` changes nothing | walk |
| R-1705 | NEW-P-2 | 5 | Two numerals do not reach a pair, or two parameters, beside `Any` | checker |
| R-1706 | NEW-P-3 | 12 | A parameter of type `()` that the body reads dies | code generator |
| R-1707 | NEW-P-4 | 12 | A `throw` as a tuple's element stops the compile | code generator |
| R-1708 | NEW-P-5 | 12 | A function over `Any` dies at the type of a function of a pair | code generator |
| R-1709 | NEW-P-6 | 12 | An object whose one value parameter is `()` dies when made | code generator |
| R-1710 | NEW-P-7 | 12 | A generic dotted method whose one parameter is `()` dies at the call | code generator |
| R-1711 | NEW-A-2 | 12 | Results of two types that convert into the declared type stop the code generator | code generator |
| R-1712 | NEW-A-3 | 2 | The variance modifier is taken on a function's, a method's, an alias's parameter | checker |
| R-1713 | NEW-A-4, contested | 7 | Two names cannot be bound to an `if` of two unlike pairs | checker, after the fork |
| R-1714 | NEW-A-5 | 7 | Tuples of numerals in an argument keep the numerals' own types | checker |
| R-1715 | NEW-A-6 | 12 | A narrower pair out of an `if` dies where it is bound to names | code generator |
| R-1716 | NEW-Z-1 | 2 | A coercion is checked without its object's conditional extensions | checker |
| R-1717 | NEW-Z-2 | 2 | A written reference to several generic declarations dies as a value | code generator |
| R-1718 | NEW-G-1, by the gather's line | 12 | A clause's name at a tuple type over a conditional of two objects cannot be taken apart | checker |
| R-1719 | NEW-G-2 | 12 | A function's result of a strict subtype of its arrow or tuple type dies | code generator |
| R-1720 | NEW-G-3 | 12 | `fill` on an immutable array of a static size dies | code generator |
| R-1721 | NEW-G-4 | 3 | Walk cannot apply a function that a field of an object's body holds | walk |
| R-1722 | NEW-W-1 | 4 | A varargs expansion is no third beside a generic declaration, on both paths | walk |
| R-1723 | NEW-W-2 | 4 | A varargs expansion to one parameter does not take a tuple, on both paths | walk |
| R-1724 | NEW-W-3 | 12 | An own `m(x: ZZ32)` beside an inherited `m(xs: ZZ32...)` fails verification | code generator |
| R-1725 | NEW-W-4 | 12 | An override between a varargs method and another is refused | code generator |
| R-1726 | NEW-W-5 | 12 | The choice between two varargs functions runs the less specific one, or dies | code generator |
| R-1727 | NEW-W-6 | 4 | Walk refuses an override at `Any` over an untyped method without parameters | walk |
| R-1728 | NEW-W-7 | 4 | Walk: a functional method's tuple parameter replaces two parameters | walk |
| R-1729 | NEW-W-8 | 12 | A call through an override at `Any` passes over the object's narrower method | code generator |
| R-1730 | NEW-M-2 | 2 | A size parameter written where a type stands is not refused, on both paths | checker |
| R-1731 | NEW-M-3 | 3 | Walk takes an imported type of a library's name for the library's | walk |
| R-1732 | NEW-E-1 | 3 | The export check does not see a type alias of a method's or an entry's clause | checker |
| R-1733 | NEW-E-2 | 3 | The export check asks a header's lists of types in the api's order | checker |
| R-1734 | NEW-E-4 | 3 | A component of a compound api is refused where a signature names its type | checker |
| R-1735 | NEW-B-1 | 7 | A tuple's numeral at a type parameter keeps its own type in the instance | checker |
| R-1736 | NEW-B-2 | 7 | Walk reads a numeral at a function value's call by the function's own parameters | walk |
| R-1737 | NEW-B-3 | 7 | A whole quotient of numerals is not converted at an integer type | checker |
| R-1738 | NEW-K-1 | 4 | Walk refuses `mk[\()\]()` beside `mk[\T\](x: T)` | walk |
| R-1739 | none; M's `SKEPTIC.md`, finding 4 | 12 | A component named `FlatString` dies compiled on the prelude | code generator |

M's record gave the last one as a note to R-878. It is another gap than walk's, with a cause of its own, so it is a row. NEW-M-1 was mended by M's skeptic, and NEW-E-3 is R-1227: neither has a row of its own.

By the repair for the review, both in section 5, on the code generator's line, both without an error and on the base too: R-1740, an object runs a method that its later supertrait has replaced, inherited through its conditional parent; and R-1741, a closed trait's dotted method runs in place of the overload of the generic type that its clause lists.

By the repair for the gate, both in section 12, on the code generator's line, and both dead on the base too: R-1742, a generic method that only a trait at a `where`-clause variable declares, called on a value of a type variable, now refused by the code generator; and R-1743, a call whose static argument is a variable of the type's own `where` clause. R-1238 has a note.

**Closed,** by the rung's commit: P, R-917, R-1080, R-1166, R-1459, R-1679. A, R-340, R-1604, R-1608, R-1609, R-1620. F, R-1638, R-1640, R-1641. Z, R-1631, R-1632, and R-1633, which needs `f69391cc7b` too. G, R-1067, R-1070, R-1602, R-1603, R-1637, R-1645, R-1678, R-1686. W, R-1514, R-1648, R-1650, R-1651, R-1652. M, R-1495, R-1592. E, R-1605, R-1606, R-1656, R-1657. B, R-1654, R-1676, R-1677, R-1681. K, R-1468. And R-1570, which climb batch 42d's `d71d781371` had fixed: M's test holds it now.

**Rewritten:** R-559 (its sixth route, by A and the gather), R-763 and R-764 (a `bool` argument passes the checker and stops at run time), R-852 (two value parameters; two static ones are refused), R-1016, R-1227, R-1294, R-1486 (three forms), R-1541, R-1558, R-1587 (a gated test), R-1639 (walk's half), R-1647, R-1692; the claims of R-1495 and R-1592 before their closes; R-417 and R-1547, closed rows, R-1547 with its test. **Notes:** R-440, R-818, R-936, R-1422, R-1437, R-1503, R-1506, R-1507, R-1588.

`ledger.py landing-check` prints no finding.

## Each skeptic's repairs

No ruling was asked. The hashes are of the branches.

- **P:** `500c338bdd`, an operator over `()` left its operand on the stack; `dff1f441af`, an argument whose type is a union of tuple types stopped the compile; `94d46f2dce`, a function over `Any` at `() -> T` got a Java null; `e4798e1953`, the report and the record.
- **A:** `4dfca505c0`, a program that was refused with a message compiled and died, tuples that hold a clause's name of an intersection type; `989cd03506`, the variance modifier at a size crashed the checker; `8ec1f935a4`, a test that pointed to a record; `de4ad2782f`, two defects without a row.
- **F:** `551fd5cd00`, `f[\ZZ32\](3)` beside a field and a local without a value were accepted; `8b130073b4`, a valid program was refused, since a type's dotted method shadows a variable, parameter or field; `4b755c1bdc`, the specification still implied the other reading; `882152304e`, a date.
- **Z:** `52d5517752`, a loose juxtaposition lost the reason of its refusal; `478b921ff0`, tests for two defects; `2a315eaabe`, the report.
- **G:** `c298a9f6af`, a tuple's value as the arguments of a call; `7342f1e4b1`, a clause's name at `Boolean`, `Character` and `JavaString`, with R-1070; `32fd7d644f`, two forms of R-1486; `9a8a6cc682`, the report.
- **W:** `e530afb040`, walk did not check an override's return type; `413be089c7`, a valid override was taken for a setter; `47aad02906`, a functional override at `Any` hid methods; `566ebb104a`, `532c427e56`, a comment, citations and three rows.
- **M:** `7f42089d40`, a name twice in one list; `81bc7ff06b`, an `except` clause left out a type and not its coercions; `9637530304`, the record.
- **E:** `1a5233b462`, two functions of one name, one covering the other, serve two apis; `22ec28395c`, a covered function that serves two apis was accepted; `25bf960fcc`, an api that comprises one in the store was refused, so the suite's order decided; `3a2ab777c2`, `26551f779f`, rows and the record.
- **B:** `2437150e92`, a right compiled answer had become wrong, a numeral at `AnyIntegral`; `11cf6a27c1`, two differences between the paths without a home.
- **K:** `d30215c724`, a test of the loader's retry after a full stack; `ccf9903daa`, a test that read its trees from a filled caches folder.

## Points to report

All land as they are. None holds the push, and each can be undone.

**What a program now does otherwise:**

- **P.point.1.** Compiled, a function over `Any` held at the type `() -> T` gets the void value and answers as under walk; it got a Java null and answered for another value, with no error. `InstantiatingClassloader.instantiateWrappedArrow`; `compiler_tests/VoidArgumentAtAnyCompiled`.
- **P.point.2.** Compiled, an argument whose type is a union of tuple types, as an `if` of two pairs of different types, or a clause's name, is passed; the compile stopped. `compiler_tests/TupleBranchesArgumentCompiled`.
- **A.point.1.** Names bound to an `if`, a `case` or a `try` whose tuples hold a numeral and a name of an intersection type are refused with a message; the program compiled and died. `compiler_tests/XXXTypecaseNameTupleBranches`.
- **A.point.2.** The modifier of variance on a trait's size parameter no longer crashes the checker; two sizes must be the same, as without it. `compiler_tests/VarianceSizeParameter`.
- **F.point.1.** An object that leaves an inherited abstract field undefined is refused compiled. Two tests of the team's did, and their objects are respelled: `VarianceTest7.fss:19`, `(x: T)` is `(my: T)`, and `VarianceTest8.fss:20`, a new line `setter my(x: T): () = ()`. Both still check the variance of the field's type.
- **F.point.2.** On both paths a type's dotted method hides a variable, parameter or field of its name around the type, a local without a value beside a field of its name is 'already declared', and `f[\ZZ32\](3)` beside a field `f` is refused. The team's method `DesugaringVisitor.forFnRefOnly` is removed; its idea stays in `forVarRefOnly`. No program of the tree changes: a sweep of 5,005 files.
- **G.point.1.** Compiled, the block and the clauses of a `try` are cast as a conditional's arms are, and a tuple's value passed as the arguments has its elements cast: programs that died run. `compiler_tests/ComprisesValueAtTypecaseArmRun`, `ArrowVariableAssignedSubtype`.
- **G, its first step,** which its section names. Compiled, a dotted call with a type assumption at an argument and a receiver of a type variable whose bound overloads the method is refused, "Can't compile a dispatched call whose arguments are not all type assumptions" (R-818); it ran the wrong declaration, with no error: `p.m(s asif Object)` ran `m(x: String)`.
- **W.point.1.** Walk refuses an `override` whose return type is no subtype of that of the method it overrides. No declaration of the library or a demo has the modifier. `tests/OverrideReturnTypeRefused`.
- **W.point.2.** On both paths a setter that leaves out its return type gets `()`, so that an override of one parameter without a return type is no setter. No setter of the library or a demo leaves it out.
- **W.point.3.** The checker refuses `override m(self, x: Any)` over `m(self, a: ZZ32, b: ZZ32)` alone, where the code generator died. `compiler_tests/XXXOverrideFunctionalAnyNothing`.
- **M.point.1.** Both paths refuse two static parameters of one name in one list, and an `except` clause that leaves out a type leaves out its coercions in the overloading check. `tests/TypeAliasDeclaredTwiceRefused`, `compiler_tests/OwnTypeCoercionBesideLibrarys`.
- **E.point.1.** On both paths an api can comprise one that an earlier compile or run has kept; it was refused, 'Undefined API in comprises clause'. `compiler_tests/ExportKeptWhole`.
- **E.point.2.** The export check accepts two functions of one name, one below the other, each exported by its own api. `compiler_tests/ExportTwoDefinitionsOneName`.
- **B.point.1.** Compiled, a number typed `Any`, `Number` or by a type parameter equals an equal number of another type: `a = 0`, `a = 7`, `m = 7` and `m = k` of the revival's own `tests/XXXNumeralBesideAnyWalk` were `false`. None found elsewhere. `tests/NumberMixedEqualityWalk`.
- **B.point.2.** Compiled, a numeral exponent or shift count taken at `AnyIntegral` is a `ZZ32`, where it was a `ZZ`. `Library/FortressLibrary.fss`, trait `AnyIntegral`.

**The rest, by the rungs' lists:**

- **P:** no call of the library or of microGPT makes a tuple in a loop that it did not make.
- **A:** taking the repeated check away changes no message but one made-up name, `Box[\E#7\]` for `Box[\E#15\]`, over 583 refusals. The refusal of `(n, 7)` beside `(7, n)` breaks no sentence of the specification (R-1713); that of `(1, 2)` beside `(3000000000, 4)` breaks one (R-1701).
- **F:** the text on which fields have a setter, before and after, is in its `REPORT.md`, section 4; and a second passage changed, on a reference to a trait's field (Appendix I, "A reference to a field of a trait").
- **Z:** the loader refuses no size of the library's. One line of `Operators.scala`, which its section does not name, gives back a refusal's words and changes no answer.
- **G:** nothing differs from the patches as filed, and no line of microGPT casts or calls otherwise.
- **W:** walk refuses no declaration of the library, a test of the team's or a demo.
- **B:** no printed line of a program changes by its third step, by reading; and the four comparisons above by its fourth.
- **M, E and K:** none reached.

## The rungs that did not land

None.

## The items for the curator

One is a fork. The rest have one answer each; they are done, or on the list.

| Id | Kind | Where |
|---|---|---|
| A.worker.2 | fork | `PLAN.md`, "Pavol's answers, in the order they are needed", "Fork: what are `a` and `b` ..." |
| P.worker.1, P.skeptic.1 | settled fix | phase 4, the code generator's line, R-1706 |
| P.worker.2, P.skeptic.2 | settled fix | the same, R-1707 |
| P.skeptic.3, P.skeptic.4, P.skeptic.5 | settled fix | the same, R-1708, R-1709, R-1710 |
| P.worker.3, P.skeptic.6 | settled fix | the skill writer, below |
| A.worker.1 | settled fix | done in `436679163c` |
| A.skeptic.1, G.worker.1, G.skeptic.1 | settled fix | done in `c88c56dd4f`; what is left is R-1718, phase 4, the checker's line |
| F.worker.1 | settled fix | done in `2552ca2ea2`, by the skeptic |
| G.worker.2, G.skeptic.2 | settled fix | phase 4, the code generator's line, R-1719 |
| G.skeptic.3 | settled fix | phase 4, the code generator's line, R-1486, with Suite C8 |
| E.worker.1, E.skeptic.1 | settled fix | "From PLAN's lists of rows, each row its own home", "`fortress api` writes what another exported api declares" |
| E.worker.2, E.skeptic.2 | settled fix | phase 4, the checker's line, R-1733 |
| E.worker.3, E.skeptic.3 | settled fix | the same, R-1732 |
| E.skeptic.4 | settled fix | the same, R-1734 |
| E.worker.4, E.skeptic.5 | settled fix | done in `adba0ce391` |
| B.worker.1 | settled fix | phase 4, the checker's line, R-1735 |
| B.worker.2 | settled fix | done in `ff6e636868`: `tests/DivRemDivModWalk.fss` is on step 7's list |
| B.skeptic.1 | settled fix | phase 4, the checker's line, R-1737 |
| B.skeptic.2 | settled fix | phase 4, walk's line, R-1736 |
| judge-review.1 | settled fix | phase 4, the code generator's line, R-1740 |

A.worker.2 stays a fork after a second reading. The text gives the type of the `if`, a union of two tuple types, and says of no form of a binding how two names take such a type; the compiled checker's way with a single value, the narrowest type that both convert into, is a rule of the checker and stands against the sentence on the `if` (R-1541).

## The specification

`adba0ce391`, and the text built once from it, `spec-pdf.sh`: 'BUILD SUCCESSFUL' twice, no wrong reference, `EXIT=0`.

- Appendix I, "Size conditions": the two sentences that R-1631 and R-1632 closed, in the words of Z's report, and the reference passed as a value beside R-1587.
- Appendix I, "The reach of the rule for an operator parameter's method": the clauses on R-1645 and on R-1570 go.
- Appendix I, "The numerals among the results of an expression": a clause's name has an intersection type only where the clause's type lies neither below nor above the selector's.
- "Export Statements" states that one definition must not participate in satisfying declarations of two exported apis, with its box, the entry "One definition for the declarations of two APIs" and `rung-export-check-two-apis-where/decision-record.md`. It is the team's rule of 2009, which stood in a draft note alone.

## PLAN.md and review-queue.md lines that name a closed row

The command that the role gives prints lines of up to 35 KB. So this is its search with `grep -o` and 150 characters on each side, otherwise unchanged. R-417 and R-1547 were closed before; the record rewrote them. The lines at the end of `PLAN.md:85`, `:86` and `:87` that name R-1701 to R-1739 are this record's own, and right.

```
explorations/coordinator/PLAN.md:85:reserved.1; its row owed, `reviews/batch-39-review.md`, Part 1, finding 5); R-1294, a `typecase`'s variable narrowed at an intersection, once R-1072, R-1067 and R-559 are repaired; R-1297, an enclosing `outcome` hidden from a nested requires clause. The checker's small rows: R-1298, a call of a value of
explorations/coordinator/PLAN.md:85:. Climb batch 41's gather adds (`compile-ladder/climb-batch-41/RECORD.md`), from its rung A, a settled fix for the checker's rung of the batch after: R-1468, a grammar api's entry in the analyzed cache that keeps no template gap's info, so a gap written in parentheses arrives unparenthesized where a later
explorations/coordinator/PLAN.md:85:method by its declared name, R-1243's cause), with R-1243 (D3.worker.3, D3.skeptic.3, settled by `Specification/basic/trait-parameters.tex:273-275`); R-1570, the crash 'TraitType cannot be cast to IdOrOp' on a method's own `opr` parameter named as its type's (`ProjectFortress/src/com/sun/fortress/compiler
explorations/coordinator/PLAN.md:85:numeralReading`. Climb batch 42d's gather adds (`compile-ladder/climb-batch-42d/RECORD.md`), from its rung Z4, settled fixes, each test first: R-1632, a reference with written static arguments to an overloaded name accepted where only a declaration whose size condition fails at them fits the place,
explorations/coordinator/PLAN.md:85:operator at one argument, with the row (`Library/Map.fsi:97`; W4.worker.4, W4.skeptic.7, settled by the row and walk); and the checker's half of R-1651, on walk's line. Climb batch 42d's gather adds (`compile-ladder/climb-batch-42d/RECORD.md`), from its rung I2, settled fixes, each test first: R-1444
explorations/coordinator/PLAN.md:86:(`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java:3023`), its case a walk program off step 7's list while R-1080 stops the code generator at the call (`explorations/compile-ladder/rung-walk-choice-varargs-numerals/probes/NumeralPairBesideAnyParam.fss`; W2
explorations/coordinator/PLAN.md:86:setter, which the desugarer has made methods, from two methods (`tests/XXXReturnRuleDottedAnyBesideNullaryRefusedWalk`; W4.worker.2, W4.skeptic.2); R-1648, the same pair of top-level functions, read by `OverloadedFunction.acrossLengths` (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values
explorations/coordinator/PLAN.md:87:- The code generator: R-1055 and R-1056; R-1166 and R-1080, a pair at a parameter of type `Any`, with R-1679, one rung on the list for the next planning ("A pair or `()` at a parameter of type `Any`", in "Climb batch 42's content"); R-1067 and R-1070, a 
explorations/coordinator/PLAN.md:87:com/sun/fortress/runtimeSystem/MethodInstantiater.java`, `xlation.getMethodName`; Z4.worker.5, Z4.skeptic.5, settled by walk's answer, P-180); and R-1631, `Naming.refusedInstance` (`runtimeSystem/Naming.java`) passing over a size that `Naming.sizeOp` leaves uncomputed, so that an instance is made at it
explorations/coordinator/PLAN.md:87:summary/tools/sibling-folder.sh`. Climb batch 42d's gather adds (`compile-ladder/climb-batch-42d/RECORD.md`), from its rung K3, settled fixes: R-1637, a mutable local of arrow type dying with `ClassCastException` where it is read after an assignment of a function of a strict subtype, test first in 
explorations/coordinator/PLAN.md:88: own claims). Climb batch 42d's gather adds (`compile-ladder/climb-batch-42d/RECORD.md`), from its rung I2, settled fixes, each defect test first: R-1654, `QQ` given its own `opr CMP(self, other: QQ): Comparison`, one api line and one body, so that `z CMP q` for an integer `z` answers as `q CMP z` does
explorations/coordinator/PLAN.md:88:2, settled by the drift check's rule). Climb batch 43's gather adds (`compile-ladder/climb-batch-43/RECORD.md`), from its rung T, a settled fix: R-1677, `getter avFlat(): RR32` declared in the api's `StringStats` (`Library/String.fsi:37-44`), which its component defines (`Library/String.fss:529`) and
explorations/coordinator/PLAN.md:89:climb-batch-43/RECORD.md`), from its rung T, which built R-1293's seventeen respellings and R-1653's line, settled fixes that its section left out: R-1676, `ProjectFortress/tests/InferCoercionRungK.fss:21`, `sameAddK` bounded `T extends { Number, AdditiveGroup[\T\] }` as the library's `+` over an array
explorations/coordinator/PLAN.md:89:type is NN32).*` (the same report, `:127`; T.worker.2, T.skeptic.2, settled by the form of `tests/ReturnRuleTupleInstanceRefused.test:1`); and R-1678, `ProjectFortress/tests/ArrayElementAlgebra.fss:6`, `v` opened in a `typecase` at `o: Object`, which passes under walk and, compiled, dies at R-1602,
explorations/coordinator/PLAN.md:89:N that nobody had listed: a compiled program of `compiler_tests/` that asserts `m(1, 2)` as "pair" for `m[\U\](x: U)` beside `m(a: ZZ32, b: ZZ32)` (R-1547, closed without a test; seen failing on `a45ec22ded`, where it gives "generic") and `3037000500 + j` for a `ZZ32` `j` as the `ZZ64` 3037000501 at `j 
explorations/coordinator/PLAN.md:90:42d's gather adds (`compile-ladder/climb-batch-42d/RECORD.md`), from its rung G3, a settled fix for the specification's rung, in the revision form: R-1638, "Abstract Field Declarations" (`Specification/basic/traits.tex:768-783`) and the object's "Field Declarations" (`Specification/basic/objects.tex:303
explorations/coordinator/PLAN.md:104:CLIMB-BATCH-42.md`, section 5; fork X35): the compiled path's `opr` rows that climb batch 42c's rung D3 filed, R-1568, R-1569 with R-1243, R-1570, R-1571 and R-1572, on the checker's and the code generator's lines, above.
explorations/coordinator/PLAN.md:120:- The code generator's other gaps on microGPT's path, each row its own home: the APL base's `typecase`, by reading against R-340's shapes: a `typecase` body compiles (`compiler_tests/TypecaseBodyCoerceRungG`), and which other shape of R-340 the base meets is not traced (C4's
explorations/coordinator/PLAN.md:183:- **R-1495**, a program's type named `Character`, `JavaString`, `ZZ32Vector`, `StringVector` or `FlatString` crashing compiled, which stands in the way of the
explorations/coordinator/PLAN.md:189:480's compiled test, R-1354, R-440, and the cover test made reusable. Each row's clause gives its dependencies; among the rows: R-1294 after R-1072, R-1067 and R-559; R-1286 and R-1292 free since item 632 was settled on 2026-12-08; R-1095, R-1229 and R-1096 after a stage that checks the library's other
explorations/coordinator/PLAN.md:192: at `Vector`'s and `Matrix`'s types with a sized range subscript for `Array2`'s columns and rows; the code generator's other gaps on microGPT's path (R-340's shapes, the 37 sites, R-537, R-322); its gaps on generic and functional methods, intersections and varargs (R-559, R-594, R-643, R-724); the review
explorations/coordinator/PLAN.md:196:s before it is studied: one goes only where its idea lives on in what replaced it (P-210). The defects that the reviews found and a program shows are R-1602, R-1603, R-1604, R-1605, R-1606, R-1607, R-1608 and R-1609, none with a gated test yet, all eight taken by climb batch 44: R-1607 by its rung J, the
explorations/coordinator/PLAN.md:197:`) is dropped; the two things that it had and the store lacked are the seventh and the eighth patch. The parentheses that a grammar's template loses (R-1468) are in climb batch 44b's rung K. What stays for a later planning, by the comparison of the two designs (`reviews/cache-designs-compared-2026-12-23/`
explorations/coordinator/PLAN.md:201:, `longPrim` and `simpleSum`. It closes R-1017, R-1444, R-1566, R-1628, R-1661 and R-506, and rewrites R-1277, R-1449, R-528, R-1016, R-1307 and R-1166 (the report's section 9). It comes before the switch-over, because the prelude hides the numeral's defect from compiled programs until then. It takes
explorations/coordinator/PLAN.md:214:- **A pair or `()` at a parameter of type `Any`**, climb batch 44b's rung P, its repair known: R-1166, R-1080 and R-1679, on the compiled path, all in one place, `CodeGen.evalArg` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`), which must pass
explorations/coordinator/PLAN.md:217:close method scope'; an `if` in its place runs. Its cause is in the code generator, and climb batch 44b does not touch it. Look first whether it is R-340's, which that batch's rung A closes, and whether the code before `82a6177fb4` compiled it (`reviews/equality-across-types-2026-12-23/CaseOfTwoTypes
explorations/coordinator/PLAN.md:224:md`, its probes `perf-probes/variance/run.sh`, and what it asks of rungs C1, C3, L2a and L3a is in the rung table and documents 1 to 3. Left: R-1620's repair, the checker refusing a variance modifier on an object's static parameter, before rung C2a, about a quarter of a rung (estimate); R-404's
explorations/coordinator/PLAN.md:299:java:902-975`); whether the team's `tests/XXXtypeParamShadowing.fss`, which A3 repaired and which stays green, is promoted, a second file for R-1592's first case, or merged into `tests/TypeAliasDeclaredTwiceRefused.fss`, by which a team's file goes; and, for the planner's sections, that a section
explorations/coordinator/review-queue.md:293:a pair. In generic code it writes `b = b - b`, which gives 6 at all three types on both paths; `b = b.zero`, the library's own form, dies compiled (R-1602). The repair of R-1541, owed in any case, would give 6 at `ZZ32` and leave `ZZ64` (inferred). Nothing changes and nothing is built. The price is a
explorations/coordinator/review-queue.md:317:numeral-beside-value-generic-equals/SKEPTIC.md`, section 3; POSITIONS P-59, P-74, P-165, P-168, P-173, P-190, P-209; F-324, F-622; R-1016, R-1541, R-1602
explorations/coordinator/review-queue.md:734:value of an atomic expression, wait for their…** Settled or stale. P-50 and P-173 give the answer, as the item says, and P-180 makes the repair due; R-340 and R-1043 hold it.
```

## The pass

**FACTS, new:** F-636 (a compiled call's argument), F-637 (a trait's field as an abstract getter), F-638 (a trait's field named through a receiver), F-639 (a clause's name in compiled code), F-640 (what casts a stored function or tuple), F-641 (walk's load check over a varargs declaration's expansions), F-642 (a program's own type beside a run-time class), F-643 (one definition for two apis), F-644 (`=` between two numbers in the team's libraries), F-645 (a class that failed to load).

**FACTS, whole:** F-36, F-421, F-582, F-590, F-606, F-611, F-612, F-622, F-624. **FACTS, sentences:** F-27, F-37, F-57, F-71, F-88, F-117, F-134, F-138, F-140, F-147, F-229, F-257, F-324, F-342, F-377, F-378, F-380, F-400, F-417, F-435, F-443, F-483, F-493, F-547, F-549, F-561, F-572, F-573, F-575, F-588, F-592, F-594, F-599, F-614.

**FACTS, only cited lines:** F-119, F-264, F-314, F-333, F-349, F-354, F-356, F-373, F-408, F-432, F-437, F-444, F-451, F-456, F-479, F-482, F-484, F-490, F-492, F-502, F-503, F-510, F-512, F-513, F-523, F-556, F-557, F-558, F-562, F-563, F-564, F-567, F-569, F-574, F-580, F-593, F-600. F-519 stays, whose lines are those of the code that it names.

**By the repair for the review:** F-255, F-392, retitled, and F-490 in their text, and the cited lines of F-354, F-444, F-456, F-492, F-502, F-503, F-558, F-561, F-563 and F-603.

**By the repair for the gate:** F-392 in its text, and the cited line of F-456.

**POSITIONS:** P-165 and P-173 take the answers to review-queue items 714 and 713, in the words that `CLIMB-BATCH-44.md`, section B, gives the record's writer, and lose what the tree no longer does (R-1661, R-1628, R-1017, closed by climb batch 43). P-209 says that `=` between two of the library's numbers is no part of its exception.

**Sentences of my own, and the question that keeps each** (would a worker act otherwise without it, or misread another; or is it the evidence):

| Entry | Sentence | Kept by |
|---|---|---|
| F-37 | A clause whose value is the size itself runs at `ZZ32` and stops at `ZZ64` | the entry said that a neighbour of it had not been run |
| F-71 | The clause's name has the lower of the two types, an intersection elsewhere and over a union | a worker would take every clause above the selector for an intersection |
| F-138 | "as for every operation of two arguments" | the example, `DIVREM`, is no longer refused |
| F-378 | A pointer to F-636 | the rule of the call stands there |
| F-392 | Where it finds no bound with the method, it refuses the call and does not guess | a worker would add a fallback, where the refusal shows a bound that is missing |
| F-392 | A bound that names a `where`-clause variable is a type that no class has, and where the call goes then | a worker would cast to the bound, as rung G did, and the program would die |
| F-490 | Every comparison of the declarations that one type holds reads its parameters at the bounds in scope | by the plain oracle such a program compiles and never ends |
| F-421 | `QQ` declares its own `CMP` too | the same fault in another trait |
| F-435 | Unless a method whose receiver is below both holds their overlap | without it the refusal reads as one of every such pair |
| F-561 | An operator's one operand goes through `evalArg` | the entry named a test of its own that is gone |
| F-573 | Refused before the checker | a worker would look for the crash |
| F-588 | Its limits, shortened | both cases in which a verdict varied are repaired |
| F-590 | A tree out of a filled folder shows no loss | the skeptic's test failed so |
| F-594 | The three places where the checker departs | the old sentence counted the object |
| F-612 | A header's lists are compared place by place | "the constraints in order" would hide it |
| F-614 | Two types of a component that take one instance's operator | "such a call runs" would be too wide |
| F-622 | The 23 places of `FortressLibrary` | says what the slower comparison can touch |
| F-639 | The checker's types for a clause's name not widened without this function | the gather's comment in `Misc.scala`; each half alone fails |
| F-643 | The rule is the specification's | a worker would look for it in the note |
| F-644 | The whole entry | the batch's record asks for the study's facts; without it a worker takes the comparison of floats for the design |
| P-209 | `=` is no part of the exception | the decision's example was a comparison |

**Rules of work, for the skill writer:**

- A draft row or fact that cites a line "at" a commit of its own branch has to be mapped again, since the branch does not land. In a rung's `record.md`, cite the base's line, or the name of the method alone.
- To map cited lines: `difflib` between the file at the base and at the head, line by line. A line cited at a commit, as `a874948ac:Library/X.fss:12` or "`:12` at `21e272587a`", stays; and a bare `:12` belongs to the file named before it, which can be another one than the sentence means.
- Two rungs whose patches git joins without a stop can still contradict each other. Both pairs of this batch showed in a test of the other rung, not in the text.

**Terms that a reader of these entries needs:** *third*, the declaration that holds the overlap of two others; *expansion*, a varargs declaration at one number of arguments; *join*, an expression that gives one of several results; *applicand*, the function of a call, as against one passed as a value; *witness*, a function that is never called and whose type a `typecase` tests; *bridge*, a method at an overridden signature that runs the override; *an uncomputed size*, one that `Naming.sizeOp` leaves in its spelling, as a power at a negative exponent; *a naked reference*, a field's name without a receiver.

**The skill's sentences that the rungs make false,** by their records:

| Rung | Place | Now |
|---|---|---|
| P | `compiler.md`, "Traps of the compiled path": a tuple expression at a parameter of type `Any` stops the code generator (R-1080); `sources.md` cites it | goes |
| G | `compiler.md`, "Traps of the compiled path": a clause's binder at a trait above the selector's object type fails verification (R-1067) | goes; `sources.md:1422`, `:1448` and `:1726` name R-1070 and its test as the shape left, which runs |
| Z | `compiler.md`, "The runtime", first bullet: an instance whose code uses as a value a size that cannot be computed | "It also refuses an instance at a size that cannot be computed, such as a power at a negative exponent." |
| K | `compiler.md`, "The checker's gaps", "Inference": the last three sentences, from "A later compile in a new process reads the grammar's api" (R-1468) | go, with the two lines of `sources.md` that cite R-1468 |
| K | `tests-running.md`, "When to run a whole suite": "the round trip of the `.tfi` and `.tfs` caches" is not checked | "..., but for the apis that `TreeReadBackJUTest` reads back" |
| A | `compiler.md`, "Running", new | `fortress compile -debug checker P.fss` checks each refused expression again, twice, as a place to stop with a debugger; nested refusals then multiply the time |
| W | `interpreter.md`, "What walk checks": the pair of functions of one and of more parameters | reaches one with none; and for functions and dotted methods a varargs declaration is read at its expansions |
| W | the same: "It loads a subtrait's `m(xs: ZZ32...)` beside an inherited `m(x: ZZ32, y: ZZ32)`" | also beside an inherited `m(x: Any)` and `m(a: ZZ32, b: ZZ32)` together, whose meet it declares |
| W | the same: "Walk checks no other pair of lists of different lengths but the three pairs above" | false: F-641 |
| W | the same: an `override` that overrides nothing is refused | also one whose return type is no subtype of that of a declaration it overrides |
| W | `compiler.md`, "What the compiled path cannot compile yet" | also an `override` between a varargs method and one without the same varargs parameter (R-1725) |
| B | `revival-changes.md`, "Numbers", the exceptions to rule 1, "That wider declaration is the only one, as at `n SEQV 7`" | the numeral takes the value's type there, so it is `true` for `n: ZZ64 = 7`; the arguments of a varargs parameter of a wider type, as `format`'s, each take their default |
| B | the same: the silent defects R-1628, R-1017 and R-1661 | fixed since climb batch 43 |
| B | the same, "Each number type declares its own `=`": "Where no type takes both, write the conversion" | they compare by their exact values; the written conversion rounds first |
| B | the same, "Where a type declares no `=`, `=` is strict equivalence" | but for two numbers of the library's types, which compare by value |
| F | `revival-changes.md`, "Traits and objects", new | the four rules of its revival change, below |

## Left for the coordinator

**This landing's work on the record covers three runs.** Climb batches 43 (`c6a052e766`) and 44 had none of their own. Beside this record, what they left stands in `climb-batch-43/RECORD.md` and `climb-batch-44/RECORD.md`, each in its sections "The items for the curator" and "Left for the coordinator", and in `reviews/batch-43-review.md` and `reviews/batch-44-review.md`, with the skills' false sentences that these name. The base of the three is `a45ec22ded`.

From `coordinator/CLIMB-BATCH-44.md`, "After the landings", what no stage of this run does:

- `process-engineering/record-growth/rungs.csv`: the phases of the ten rungs.
- `coordinator/tools/link-check/`: run again over the jars that this gate kept, and the lines of `known.tsv` for R-1603 and R-1495 go. The gate reads that folder, so the record did not touch it.
- Review-queue items 713 and 714 close. Their answers stand in P-173 and P-165.
- `PLAN.md` loses the batch's two lines under phase 6, and the lines above that name a closed row; "The live thread", "Landed" and "Next" of "Where we stand".
- The places that still empty a caches folder (P-211).

And from this record:

- New rows without a line in `PLAN.md`: none.
- Six programs of `ProjectFortress/tests/` pass step 7's driver, on the base too, and are not on its list: `FileWriteStreamParallelWalk`, `ImmutableArrayRangeSubscript`, `NativeHelperReaderWalk`, `OverloadConstructor2`, `OverloadConstructor3` and `realArith` (P's `REPORT.md`, "What the change does to the rest"). Two that are not on it are refused compiled, `IntegerOrderNumerals` at `Library/Shuffle.fss:23` and `NumberOrderListDeclarations` at `even(4)` and `odd(3)`; B did not look into why (its `REPORT.md`, section 6).
- R-1506 is mended, by a commit that nobody has named: a gated test from its probe, and the row closes.
- F-53 and F-240 name the last landed gate; they take this gate's values after the landing.

Defects read in the code, with no run that shows them:

- `RTHelpers.getRTTIclass` and `RTHelpers.loadClosureClass` print a `ClassNotFoundException` and then throw an error of their own without it as the cause (`runtimeSystem/RTHelpers.java:49-54`, `:161-177`; K). The first error is on the error output.
- `VarianceChecker.verifyVarDecl` takes a setter from `settable` alone, so it misses a `var` field's (F-606; F).
- `fill` at the functions of `Library/FortressLibrary.fss:3032` and `:3036` has the shape of R-1720 and was not run (G).
- Three comparisons of types by their text in `scala_src/types/TypeAnalyzer.scala`, `:306`, `:917` and `:954`, decide no subtype test wrongly by the reading of A's skeptic.

A limit without a row, since no text gives another answer: where an object and a function share a name and the object's own size condition is false at the written arguments, the reference as a value is refused, though the function fits; walk refuses it too (Z's `REPORT.md`, "Defects found").

## Revival changes, for the skill writer

Each rung's section, word for word. E's last sentence was true when it was written: since `adba0ce391` the text states the rule.

#### Rung P

Revival change: none. The specification gives the behaviour, a tuple type and `()` lie below `Any`, and the interpreter had it. The compiled path now follows both.

#### Rung A

Revival change: none. Each step brings the compiled checker to what the team's text says. Where the team's checker did otherwise, as when it took `covariant` on an object's parameter, it departed from the team's own text. The sentence of the specification that changed is the revival's own.

#### Rung F

##### The change

- **An inherited field that nobody defines.** The Working Draft says that a trait's field declaration is an implicit declaration of an abstract getter (`Specification-1.0-frozen/basic/traits.tex`, "Abstract Field Declarations"). The team's compiled checker read only the modifier `abstract` (`AbstractMethodChecker.scala` at `a874948ac`), and an object without the field compiled and died where it was read. Revived Fortress refuses the object, for a missing getter and for a missing setter, where the trait is of the object's component (`compiler_tests/XXXAbstractFieldUndefined`). The reason: the text, and the interpreter, which refuses it already.
- **A getter or a setter of another type than its field.** The Working Draft asks that the field's type be a subtype of the getter's return type and a supertype of the setter's parameter type (`Specification-1.0-frozen/basic/declarations.tex`, "Reach and Scope of Declarations"). The team's checker compared a setter with a getter alone. The compiled checker now compares each with its field (`compiler_tests/XXXAccessorTypeNotFieldType`). The reason: the text.
- **A trait's field without a receiver.** The team's note of 11 August 2008 in the methods section says that a naked reference to a field within a trait declaration is not allowed, where a passage of the objects chapter says in passing that such a reference invokes the getter (`Specification-1.0-frozen/basic/objects.tex`, "Field Declarations"). The team's name binding held the first in a comment and did not build it, so both paths accepted the reference and died where it was read. Revived Fortress refuses it on both paths (`tests/NakedTraitFieldRefusedWalk`), and the specification says so (`Specification/appendices/changes.tex`, "A reference to a field of a trait"). The reason: the note, the same rule in a comment of the team's name binding of 14 August 2008 (`3de10c33ed`), and that no program ever ran by the other reading.
- **A dotted method shadows a variable of its name.** Inside a trait, an object or an object expression, a call of the name of a dotted method that the type declares or inherits is a call of the method, also beside a top-level variable, and beside a parameter or a field of the scope around an object expression. The team's table in `compiler_tests/Compiled9.c.fss` allows the two names; compiled, the call took the top-level variable's value for a function and died, and under walk the call in an object expression died beside the enclosing field (`compiler_tests/DottedMethodShadowsVariable`, `tests/DottedMethodShadowsField`). The reason: the text (`Specification/basic/declarations.tex`, "Reach and Scope of Declarations").
- **The setter of a mutable field.** The Working Draft gives an implicit setter to a `settable` field alone. The team gave one to an object's `var` field and to one initialized by `:=` in August 2008 (`3a97529083`, `56afbe7a16`), and the specification now says so (`Specification/appendices/changes.tex`, "The setter of a mutable field"). No program changes its meaning.

##### Provenance

Climb batch 44, run 2, rung F; R-1641, R-1639, R-1640, R-1638. The first change was tried in `explorations/perf-probes/batch-44-trials/REPORT.md`, section 5. The setter follows P-26.

#### Rung Z

Revival change: none. The three steps carry out the rule of the entry `revival-size-conditions` of Appendix I, and depart from no source of the team's that the entry does not hold. Two sentences of its Effect are false now (REPORT.md, "Sentences of the specification made false", gives the words that make them true).

#### Rung G

Revival change: none. Each of the six programs is valid by the team's text, and the compiled path now runs it as that text says; what the implementation did was a defect.

#### Rung W

**The change.** The team's interpreter compared two declarations of one name only where their parameter lists had one length, or where one was a varargs declaration whose plain parameters the other's list reached (`git show a874948ac:ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java`, lines 357 and 361), and looked for the declaration on a meet among the declared parameter lists, with the comment "TODO finish this" (lines 645-661). So it accepted `f(x: Any): String` beside `f(): ZZ32`, and `m(x: Any): String` beside `m(a: ZZ32, b: ZZ32, xs: ZZ32...): ZZ32`, and refused `f(a: ZZ32, b: Any)`, `f(a: Any, b: ZZ32)` and `f(x: ZZ32...)`. The tree reads a varargs declaration as its expansions and one parameter as taking a call's arguments as one tuple, `()` where there are none: it refuses the first two sets (`ProjectFortress/tests/ReturnRuleAnyBesideNullaryRefused.test`, `ReturnRuleDottedAnyBesideVarargsRefused.test`) and loads the third (`tests/VarargsExpansionDispatch.fss`). An `override m(x: Any)` overrides an inherited method of any number of parameters on both paths (`tests/OverrideAnyBesideTwoParamsWalk.fss`, `compiler_tests/OverrideAnyBesideTwoParamsCompiled.test`), and an `override` of a setter leaves the getter of its name (`tests/OverrideSetterBesideGetter.fss`). Walk refuses an `override` whose return type is no subtype of the overridden method's (`tests/OverrideReturnTypeRefused.test`): "The return type of the overriding declaration must be subtype of that of the overridden declaration to preserve type safety" (`Specification/basic/traits.tex`, "Method Declarations"). The reason: the specification says so. "A declaration with a varargs parameter corresponds to an infinite number of declarations, one for every number of arguments that may be passed to the varargs parameter" (`Specification/basic/overloading.tex`, "Applicability for Functionals with Varargs and Keyword Parameters"), and valid overloadings with varargs parameters "are determined by analyzing the expansion of these declarations" (`Specification/advanced/overloading.tex`, "Principles of Overloading").

**Provenance.** Ledger rows 1514, 1648, 1650, 1651 and 1652; climb batch 44, run 2, rung W; the setter's half and the override's return type were met on the way. No decision of the curator is involved.

#### Rung M

**The change.** The specification makes it a static error for two declarations of overlapping reach to declare one name in one namespace (`Specification/basic/declarations.tex`, "Reach and Scope of Declarations"). The team's implementation accepted a `where` clause's variable and a static parameter of one name, and two static parameters, two variables or two aliases of one list. The tree now refuses it, 'Type q is already declared.' (`ProjectFortress/tests/TypeAliasDeclaredTwiceRefused`), as it refuses a static parameter that has the name of a type. The reason: the implementation follows the specification. The first step changes nothing that a source of the team says: a program's own type of a run-time class's name now runs as the specification has it.

**Provenance.** Climb batch 44, run 2, rung M; R-1592, R-1495.

#### Rung E

##### The change

The team's note in the specification on components (`Specification/basic/components/intro.tex`, a draft note that a release build hides, "Declaration exported by multiple APIs", of November 2009) says: "A definition in a component must not match more than one declaration in exported APIs." The team's export check had a comment of its own, "Multiple APIs exported by a single component cannot include declarations with the same name and kind", and refused by the name; and a slip of the braces let the refusal take effect for traits, objects and type aliases alone.

The tree now does what the note says, by the definition. One function, or one variable, that satisfies a declaration of each of two exported APIs is refused, as one trait is (`compiler_tests/XXXExportOneDefinitionTwice.test`), also where the two APIs are exported only through an API that contains both (`XXXExportWholeOfTwo.test`). Two functions of one name that satisfy one declaration each are accepted, also where the one covers the other (`ExportTwoDefinitionsOneName.test`), and so is one definition that satisfies one declaration which two exported APIs both contain (`ExportTwoWholes.test`): the team's check refused it for a trait. The reason is the note's word, the definition: with overloading, a name does not tell which definition satisfies which declaration, and an API that contains another adds no declaration.

The text outside the note states no such rule, so a reader of a release build does not learn why the component is refused.

##### Provenance

Climb batch 44, rung E, step 1, on ledger row R-1605; the coordinator's reading of the note, "the unit is the definition, not the name", in the batch's record. The note came with commit 93f5018fd2.

#### Rung B

##### The change

1. **`=` between two numbers that no type takes both.** The team's interpreter library compared an integer or a rational with a float by floats, by `Number`'s `=` on `asFloat` (`a874948ac:Library/FortressLibrary.fss`), so that the `ZZ64` 2^53 + 1 equalled the `RR64` 2^53. The revival's library compares any two numbers of its types by their exact values: 3 equals 3.0, and 2^53 + 1 does not equal the float 2^53 (`tests/NumberMixedEqualityWalk.fss`). The written `x.asRR64 = y` rounds. The reason: every implicit conversion between number types is exact, so `=` means the same value at every pair of types.
2. **A numeral beside a value where the declaration takes both at `Any`.** The Working Draft gives a numeral a type of its own and does not say how one beside a value is read (`Specification-1.0-frozen/basic/expressions/literals.tex:132-141`). In revived Fortress it has the value's type, there too: `n SEQV 7` is `true` for a `ZZ64` 7, and a function `show(a: Any, b: Any)` called with an `RR64` and 7 gets 7.0. The arguments of a varargs parameter, as `print(xs: Any...)`, stand each by itself (`tests/NumeralEqualsNumberWalk.fss`, `NumeralMostSpecificWalk.fss`). The reason: beside a value a numeral takes the value's type, in every call.

##### Provenance

The first: review-queue item 714, the curator's answer of 24 December 2026; `reviews/equality-across-types-2026-12-23.md`. The second: P-173, his words of 22 December 2026, and item 713; `perf-probes/generic-equals/REPORT.md`, section 15.1. Both built by climb batch 44, run 2, rung B.

#### Rung K

Revival change: none. No step departs from what a source of the team says or does. The factories answer what they answered, at every element type tried. The team's table of raised exceptions stays in both files as comments with its idea.
