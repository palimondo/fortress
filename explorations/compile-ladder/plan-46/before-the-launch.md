<!-- What a whole gate on all ten pieces of climb batch 46, two readers and the builds of four trees found before the launch, and where each mend stands. Every agent of the run is told of it; the post-batch review counts by it (`coordinator/CLIMB-BATCH-46.md`, section 3, "The six questions"). A place between two @@ signs is open, and check46.js refuses to splice the block while one is. -->

# Before climb batch 46

All on 25 December 2026. "The ten" is `origin/probe/together-45b` at `58288664f0`, and "the landed code" is climb batch 45's, `4b11603bae` with its run 1.

## The gate on all ten

One whole gate, by one agent, in `/home/user/fortress-ten`, 10:38 to 12:33 UTC, base `8832543ed7`, with the demos and microGPT under walk. Its report and tables lie outside the repository. What stays of them is here.

**Six red lines, three causes:**

| red | cause | mended in |
|---|---|---|
| step 7: `ForbidClauseWalk`, `FinallyOnEscapeWalk`, `ExitThroughCatchWalk` do not compile against the one library, 'Not in the trait table: ForbiddenException' | C, new: the thrown value is handed on at a type without its api's name. No test of the one library had a `forbid` clause | C, `f251e09f0f`, test `OneLibraryForbidClause` |
| the class check of the model programs: `_[_]` of `ZeroIndexed` has no body at strings | R-1695, older. M repairs the row but for this shape, and had taken its line out of `known.tsv` | M, `3b63c39502`: a narrower line, and the expected failure `XXXUnexportedMethodBesideExported` |
| `ArmInLineJUTest` 3 to 2 tests, `NamingCzarJUTest` 3 to 1 | C and P take tests away on purpose | declared in `lists46.py`; the gate says `COUNT DECLARED` |

**Green:** `testFast`, whose compiled tracks have 3,166 tests for 3,022; `testSystem`; `testSpecData`; both libraries from nothing beside the incremental ones, 588 and 3,544 class files, none differs; the class check of the suites and of step 7; 72 of 72 atomic runs; 561 of 564 programs of step 7, and two more join its list; the checker's count and the distance, 0 and 0; microGPT's three programs, compiled and under walk; 52 of 52 demos. No program was refused as not fitting together.

**Times.** The machine was loaded, 10 to 31, by the readers and other builds. So two pairs, old and new started at the same moment: the count stage 201 and 203 s, `QuickCheckTest` under walk 48 and 45 s. Nothing came near a limit of time. The compiler's JVM of step 7 reached 961 MB of its 2 GB, 813 the night before. No measurement of microGPT's step was made.

## What the readers found

**The reader of C,** on `wip/46-read-c` and `wip/46-read-c-joins`, some 65 programs, 1,026 and 632 tests of `compiler_tests`, 253 and 288 of `one_library_tests`, 13 unit test classes:

| found | since | mended in |
|---|---|---|
| a typecase without an `else` in another's clause runs its last clause on a value that none matches, in silence | C | C, `652e4ecde8`, `TypecaseInClauseNoMatch` |
| the `forbid` clause, as the gate | C | as above |
| the check of the tree stops valid programs with a clause's name of two types | J | J, `15c537b230`, `TypecaseNameOfTwoTypesInUnion` |
| names with types bound to an `if` of two unlike pairs stop the compile | the landed code | C, `fefdc0022d`, `TypedTupleBindingUnlikeBranches` |
| a call whose argument is a join of pairs of numerals runs another declaration than on the landed code; a written pair, a `try` and a `typecase` of a value and a numeral run a declaration that only a coercion of the value reaches | C, and the landed code | C, `acab577157`, `JoinConvertedBesideWiderDeclaration` |

**The reader of M,** on `wip/46-read-m`, by reading, by programs by hand, and by two generators of random hierarchies that write the right answer into the program, 224 of whose programs answer right on the last build and one dies by a listed cause; 643 tests of `compiler_tests`, 255 of `one_library_tests`, and the comparison of plans over the libraries and the rows, nothing new:

| found | since | mended in |
|---|---|---|
| the chain of three methods that meet at an instance: the one written first runs. Without a chain too, for two parameters | M, in place of a `ClassFormatError` | M, `d0661ff937`, `MethodChainMeetsAtInstance` |
| of two generic methods of one type that differ in a bound, the wide one runs, in silence | M | M, `434a18ac78`, `GenericMethodBoundsInOneType` |
| an object's own declaration of a generic method does not run where its first supertrait's class has a dispatch for it, in silence; so too a narrower one of a type at an instance | M | M, `ebdf57ea28`, `DispatchOfFirstSupertrait` |
| `m[\X\](x: X)` beside `m[\E\](x: Box[\E\])`: the first runs for a box, in silence | M | M, `ef323b6b6d`, `GenericMethodInsideAnother` |
| two generic methods whose bounds alone differ, beside an inherited third: a wider one runs, in silence | the landed code | M, `d1c782cc72`, `GenericMethodBoundsBesideInherited` |
| a functional method inherited at an instance of its trait overflows the stack beside the object's own | the landed code | M, `f07173e953`, `FunctionalMethodAtSwappedInstance` |
| four more, not mended: expected failures | the landed code; functional methods that meet at an instance died there with a `ClassFormatError` | M, `4996ce3825`, `1290266441` |


The agents' transcripts, in the coordinating session's `subagents/`, for the review: the gate `agent-a8ace0586427174aa`, the reader of M `agent-a09194ecc8f50d56e`, the reader of C `agent-a1d0aa845b6298036`, and the planner, who built the four trees and made the stack again, `agent-a1cc610c1396e73d1`. The three were launched after the rewritten `fortress-repo` skill was on `main`, and the planner loaded it again then.

## The four trees that nobody had built

One after another in `/home/user/fortress-four`, each over the build of the one before, by the planner, 12:33 to 13:09 UTC, on the commits with the mends. `ant compileAll` and both libraries built each time, the class check of both libraries has nothing new, and nothing had to be mended:

| after | commit | the piece's own tests |
|---|---|---|
| 1, E | `0ac013841c` | 31 and 1 tests of the two compiled folders, two unit test classes, all pass |
| 2, J | `6441f77c27` | 21 tests, the four programs of climb batch 45 among them, and `TreeCheckJUTest`, all pass |
| 4, M | `b819047fb4` | 81 and 6 tests, walk's one, all pass |
| 7, R | `433a84c5e6` | 13 and 2 tests, six unit test classes, all pass |

M and R were built without their last mend's three test files (`1290266441`), which came after.

## The stack as it was launched

`wip/together-46`, made by `restack46.py` out of `origin/probe/together-45b` with fourteen mends: J one, M nine, C four. Eleven change code, and three of these the checker. `manifest/stack46.tsv` has the ten commits. The mends of M had to be put into M's own form of `CodeGenClassWriter.java`, since R changes the same lines: `wip/46-m-hand`. The reader of M made the same file on their own, letter by letter.

**No whole gate has seen this tree.** What ran on its last commit, `8f49b59287`, in `/home/user/fortress-four`, 13:09 to 13:39 UTC:

| | |
|---|---|
| `ant compileAll`, both libraries, the class check of both | built; nothing new |
| `compiler_tests`: every test that a piece or a mend brings or changes, with its link half, 128 files in one JVM | `OK (213 tests)` |
| `one_library_tests`: the whole folder, 397 files in one JVM | `OK (956 tests)` |
| every expected failure of all folders (`expected-failures.sh`) | 708, 43 and 188 tests, none to promote |
| the checker's count and the distance | total 0 and 0, no crash; 125 s for the distance |
| `class-plan/compare.sh` over the libraries and the rows | `NEW: 0` |
| `class-plan/compare.sh suites`, 2,041 programs, 28,668 slots | 17 differences, below |
| the three programs of step 7 that were red | compile and pass on the one library |
| 17 unit test classes: the entry, the tree check, the native types, stamping, the run time alone, the generic tables, the type analyzer, the choice of a declaration, the arms in line, the facts and the store of components, the parts of a program, the slots, the orders, the frames | no failure |
| microGPT's three programs, compiled, and the class check of what they load | 3 of 3 pass; the class check has nothing new, and meets R-339 and R-1695's narrow line |

**The 17 differences of the plans over the suites.** Twelve are of `UnionTypeValue`, a test that R brings. R writes a result of a union type into the method's name, and the tool compares the names without that; the program passes. Two are of `XXXVoidVarFieldCompiled`, the expected failure of R-1762, an object whose getter and setter are one method. Three are of `GenericMethodBoundsBesideInherited`: by the mend, the dispatch of the wider set answers there too, with one arm more at the end, which no argument reaches. When the plan's tool is next used, its `known.tsv` can take these.
