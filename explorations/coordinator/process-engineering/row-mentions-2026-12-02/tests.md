<!--
tests.md: Where the test files under ProjectFortress/ mention gap-ledger rows, 503 mentions in 118 files on 2026-12-02, all in files that the gate's suites run, with each mention's row, its status and what the test is to it.
-->

# The tests' mentions of ledger rows

Brief: `explorations/coordinator/overnight-2026-12-02/evidence/briefs/06-tests-row-mentions.md`. Tree: `main` at `cf57f7037`, before the move to the `R-N` form: every mention found has the form "row N" or "rows N and M"; none has the form `R-N`.

## The counts

| | mentions | files |
|---|---|---|
| all | 503 | 118 (91 distinct rows) |
| `ant testSystem` (`ProjectFortress/tests/`) | 218 | 39 |
| `ant testSystem` and the gate's step 7 (listed in `explorations/compile-ladder/gate/suite-compiled.tsv`) | 95 | 27 |
| `ant testFast`, compiler track (`ProjectFortress/compiler_tests/`, each named by a `.test` file) | 184 | 50 |
| `ant testFast`, library track (`ProjectFortress/library_tests/`) | 6 | 2 |
| outside every suite | 0 | 0 |

By kind of file: 78 plain tests (444 mentions), 30 `XXX` expected failures (44 mentions), 10 compiled programs that a plain `.test` and an `XXX` `.test` both drive, a compile or link that passes and a run that fails (15 mentions).

By the row's status today: `FIXED` 408 mentions of 56 rows; `DUPLICATE` 4 of 4; `NEGATIVE-VERIFIED` 89 of 29; `CONTESTED` 1 of 1; `POSITIVE-VERIFIED` 1 of 1. Closed rows: 412 mentions (82%). No mention names a row that does not exist.

By what the row is to the test (column `relation` of the evidence):

- 408 mentions: a closed row that is the test's defect, in a test that passes for the fix: 405 in plain tests, of which 3 name a `DUPLICATE` whose surviving row is `FIXED` (Findings, 5), and 3 in the refusal tests of Findings, 4.
- 52: an open row that is the test's defect, in an `XXX` test or `XXX` half that still expects the failure.
- 5: the fixed half of an open row, in a plain test that passes for that half.
- 30: a neighbour: a plain test of a case next to the open row's, which works (R-307, R-321, R-76, R-555).
- 4: a pin of today's behaviour of an open or a `POSITIVE-VERIFIED` row (R-348, R-615).
- 3: a closed row named in an `XXX` test that still expects a failure (Findings, 1).
- 1: a closed row named in a compiled program whose `XXX` run test is another, open row's (Findings, 3).

Where the ledger row itself points at the file: its reproducer cell names it for 237 mentions, another cell names it for 103, and no cell for 163 (column `row_cites_file`).

## The answer

Every mention is in a test that the gate's suites run: none is in a probe, a demo, a helper or a folder that no suite runs. The mentions do what the curator supposed: four in five label a regression test with the fixed row it guards, and most of the rest label an `XXX` test with the open row whose failure it expects.

## Findings

1. `ProjectFortress/tests/XXXCoercionStaticRungC.fss:20` and `ProjectFortress/tests/XXXCoercionStaticNarrowRungC.fss:26` label their one assertion "R-19", a `FIXED` row (walk now applies coercions, `b628871a2`). Both still expect the failure. The failure they record is P-59's accepted limit of walk, its choice of a coercion by the run-time value, which P-59 names by these two tests; R-19's notes also say so ("its choice by the run-time value is P-59's limit"). The label should name P-59, not R-19.
2. `ProjectFortress/tests/XXXComprisesLibraryTraitUnlistedExtender.fss:4` names "R-22", a `DUPLICATE` of R-551. It still expects the failure (its `.test` file: walk loads what it should refuse), and that failure is R-551's, open (`NEGATIVE-VERIFIED`), whose reproducer cell names this file. The label should name R-551.
3. `ProjectFortress/compiler_tests/CoverageReturnInferred.fss:1` names R-541, `FIXED`; its plain `CoverageReturnInferred.test` (compile, link) passes for the fix. The same program's `XXXCoverageReturnInferred.test` expects the run to fail, and that failure is R-559's (open), which the program does not name.
4. Three tests carry the `XXX` prefix as a refusal test, name a `FIXED` row and pass for the fix: `ProjectFortress/compiler_tests/XXXFunctionalMethodDuplicateSelfSecond.fss:1` (R-574) and `ProjectFortress/compiler_tests/XXXOverloadPermutedStaticParams.fss:1` (R-398), whose `.test` files check the fixed message with `compile_err_contains`; and `ProjectFortress/tests/XXXUniformDistributionRangeType.fss:1` (R-483), whose program the fix makes fail ("Must be refused"). Their prefix marks the refusal that the fix brought, not a defect still open; nothing in them is stale.
5. Three plain compiled tests name a `DUPLICATE` row whose surviving row is `FIXED`: `compiler_tests/InferBigOperatorUnwritten.fss:1` (R-425, of R-731), `compiler_tests/InferResultOnlyAny.fss:1` (R-505, of R-447), `tests/FixedWidthOverflowRungB.fss:48` (R-382, of R-378, beside R-379). They pass; the labels point one hop short.
6. `ProjectFortress/compiler_tests/IntSemanticsRungB.fss:132`, `:133` and `:134` assert, as a passing test, the compiler prelude's saturating `DOTCROSS`, the spelling that the open R-348 calls inverted against the specification. P-38 leaves the compiled tests' spellings to the switch-over, so this is a known pin, recorded here because its label names an open row in a passing test.

## Decisions

- What a mention is: each number in "row N", "rows N and M" or "rows N, M and K", case-insensitive, and `R-N`, in tracked files under `ProjectFortress/` outside `src/`. Left out as no ledger citation: `ProjectFortress/tests/Array2SubscriptInBounds.fss:18-19` (a matrix's row 1) and `ProjectFortress/demos/blogs10000.out:7011` ("Edirol R-1", a demo's input text). Untracked copies under `ProjectFortress/test-caches/` and `TEST-RESULTS/` are not counted. The 2026-11-30 count of 488 had no stated rule; today `git grep` finds 496 lines, which give 503 mentions once a line naming two rows counts twice and the three lines above are left out.
- Where a compiled `.fss` runs: in the track of its folder when a `.test` file there names it by `tests=` or by its own name, else outside (none was). A `ProjectFortress/tests/*.fss` runs in testSystem unless the harness skips its name (none was), and also in step 7 when the step's list names it.
- What a row is to a test: read by hand for every mention of an open row in a plain test and of a closed row in an `XXX` test (the 46 such mentions, column `relation`). For a closed row in a plain test (405 mentions), the test is taken as the fix's regression test, from its passing gate and from the mention's form, a label on an assertion or a header comment; 163 of all mentions are in files that the row does not cite, and those were read through once by their text, not file by file.

## For FACTS

None.

## Commands

The list was made with a script kept under `tmp/overnight/06-tests-row-mentions/mentions.py`: it runs ``git grep -nIiE '\brows? [0-9]+|\bR-[0-9]+' -- ProjectFortress ':!ProjectFortress/src'``, reads each row's cells from `explorations/fortress-gap-ledger.md`, places each file by the `.test` files and the step 7 list, and writes `evidence/tests-mentions.tsv`: file, line, row, status, open or closed, suite, kind, whether the row cites the file, relation, the line's text cut at 300 characters.
