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

**The reader of M,** on `wip/46-read-m`:

| found | since | mended in |
|---|---|---|
| the chain of three methods that meet at an instance: the one written first runs. Without a chain too, for two parameters | M, in place of a `ClassFormatError` | M, `d0661ff937`, `MethodChainMeetsAtInstance` |
| of two generic methods of one type that differ in a bound, the wide one runs, in silence | M | M, `434a18ac78`, `GenericMethodBoundsInOneType` |
| an object's own declaration of a generic method does not run where its first supertrait's class has a dispatch for it, in silence; so too a narrower one of a type at an instance | M | M, `ebdf57ea28`, `DispatchOfFirstSupertrait` |
| `m[\X\](x: X)` beside `m[\E\](x: Box[\E\])`: the first runs for a box, in silence | M | M, `ef323b6b6d`, `GenericMethodInsideAnother` |
| two generic methods whose bounds alone differ, beside an inherited third: a wider one runs, in silence | the landed code | M, `d1c782cc72`, `GenericMethodBoundsBesideInherited` |
| a functional method inherited at an instance of its trait overflows the stack beside the object's own | the landed code | M, `f07173e953`, `FunctionalMethodAtSwappedInstance` |
| three more, not mended: expected failures | the landed code, but for the first, a `ClassFormatError` there | M, `4996ce3825` |


@@The agents' transcripts, for the review.@@

## The four trees that nobody had built

@@After the pieces 1, 2, 4 and 7, with the mends of the pieces in them: what each build and the piece's own tests showed.@@

## The stack as it was launched

@@The commits of stack46.tsv, made by restack46.py with these mends; the comparison of plans and the near tests on its last tree.@@
