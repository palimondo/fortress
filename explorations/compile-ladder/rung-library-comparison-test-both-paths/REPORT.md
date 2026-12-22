# Rung V of climb batch 42d: the team's ComparisonTest1 on both paths, the article, the expression, the lazy meet, the character names and String's last-occurrence methods

- problem: the research of 2026-12-20 on review-queue item 708 (`explorations/reviews/items-707-708-2026-12-20.md:199-218`) and on items 668 and 669 (`explorations/reviews/harvest-items-2026-12-20.md:319-416`), and the rows R-1600, R-1559 and R-1561 (`explorations/fortress-gap-ledger.md:1261`, `:1042`, `:1043`): the team's `ProjectFortress/one_library_tests/ComparisonTest1.fss` linked and unrun on the one library (`ProjectFortress/one_library_tests/ComparisonTest1OneLibrary.test:1-3` at e95e207f4e).
- spec: none. `grep -rn 'asDebugString\|lastIndexOf\|backto\|characterDirectionality\|getDirectionality' Specification --include=*.tex` prints nothing, and `asExprString` appears only in `Specification/appendices/changes.tex:5129-5370`, on `Char` and the floats; the debug form is P-91's.
- precedent: the compiler's prelude: `Comparison`'s `getter asExprString(): String = self.asString` (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:1451`), its api's lazy meet (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:672`), the character names (`Library/CompilerLibrary.fss:652-713`, `Library/CompilerLibrary.fsi:294-347`); the one library's `upto` and `beyond` (`Library/FortressLibrary.fss:4918-4928`) and `FlatString`'s own `indexOf` (`Library/FlatString.fss:101-104`).
- deviation: the four isolate directionalities, 19 to 22, are the revival's addition, not the prelude's (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:1079-1082`); the api lists the 57 names in the order of their numbers where the prelude's api lists them alphabetically (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:528-589`); `characterDirectionalityUndefined` is the numeral `-1` where the prelude wrote `do a: ZZ32 = 1; -a end` (`FortressBuiltin.fss:1059`); `lastIndexOf`, which `backto` and `before` read, reads the string's own indices by `BIG MAX` where the prelude's calls Java's `lastIndexOf`, and `indexOf` answers the flat form's, which is Java's `indexOf`, as the prelude's is (`Library/FortressLibrary.fss:4930-4942`; `CompilerBuiltin.fss:442-447`); `lastIndexOf` answers `Maybe[\ZZ32\]` where the prelude's answers `Option[\ZZ32\]` (`Library/FortressLibrary.fsi:2750`); the article is chosen by the first character lowercased where the team's body compared it with lowercase vowels only (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:43`); the team's test lines `ProjectFortress/one_library_tests/ComparisonTest1.fss:33-36` respelled.
- historical: `Library/FortressLibrary.fsi`, `Library/FortressLibrary.fss`, `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi`, `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss`, `ProjectFortress/one_library_tests/ComparisonTest1.fss` (the team's `library_tests/ComparisonTest1.fss`, moved there by climb batch 42b).

Sections 1 to 10 state the worker's head, `15e89cbc55`. The skeptic's commits after it change three things that they describe (`SKEPTIC.md`): `backto` and `before` read the last index from `lastIndexOf` (`488630f25b`); `String.indexOf` answers its flat form's (`be03293baf`); and the string methods' cases are `lastOccurrence` and `firstIndex` of `ProjectFortress/tests/StringPieces.fss`, which the gate's step 7 compiles, in place of `testLastOccurrence` and `testIndexOfFirst` of the team's `StringTests.fss`, which is again as it was (`248b2dd2c2`).

One launch worked this rung. The worktree was seeded from the base build by `seed-worktree.sh` (exit 0, no warning that the build is the base's); no Java or Scala changed, so no build was needed.

## 1. What changed and why

Seven commits on `wip/rung-library-comparison-test-both-paths`, in the section's order, each its own step:

| commit | step | change |
|---|---|---|
| `7feba9caf9` | 2, R-1600 | `Object.asDebugString` tests `toLowerCase(ilk[0])` against `a`, `e`, `i`, `o` (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:43`), so `Owl` and `EqualTo` take `an`; `Unordered` keeps `a`, the rule listing no `u`. Case: `ProjectFortress/tests/AnyNativesIntrinsicWalk.fss:28`. |
| `1dc20b92e2` | 3, R-1559 | `Comparison` declares `getter asExprString(): String = self.asString` in the component (`Library/FortressLibrary.fss:137`) and `getter asExprString(): String` in the api (`Library/FortressLibrary.fsi:105`), the api's form for a getter with a body, as `Object`'s (`FortressBuiltin.fsi:36`). |
| `5c48cd0d9b` | 4, item 708 | The four asserts respelled once (table in section 6), and `run` and `run_out_WIcontains=PASS` in `ProjectFortress/one_library_tests/ComparisonTest1OneLibrary.test:4-5`. |
| `b30ab78626` | 5, R-1561 | `opr SQCAP(self, other:()->Comparison): Comparison` in the api's `Comparison` (`Library/FortressLibrary.fsi:110`), beside the eager meet and below the lazy `LEXICO`, as the component orders them (`Library/FortressLibrary.fss:146-147`). Cases: `ProjectFortress/tests/ComparisonSqcapWalk.fss:5`, `:12-14`. |
| `ab306b01a0` | 6, item 668 | 57 `ZZ32` constants beside `Char` in the one library's `FortressBuiltin`: api `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:528-589`, component `FortressBuiltin.fss:1020-1082`. The prelude's 53 carried with their values; the four isolate directionalities, `characterDirectionalityLeftToRightIsolate` 19, `...RightToLeftIsolate` 20, `...FirstStrongIsolate` 21, `...PopDirectionalIsolate` 22, the revival's addition (the harvest's Fable read, F6): JDK 25's `Character.getDirectionality` answers them (receipt J1; my own run of the same constants below). Cases: `ProjectFortress/tests/NativeHelperFamilyCharWalk.fss:50-74`, `:78-113`. |
| `99d8107fc3` | 6, item 669 | `backto`, `before` and `lastIndexOf` in `String`'s api (`Library/FortressLibrary.fsi:2748-2750`) and component (`Library/FortressLibrary.fss:4930-4945`), each as `upto` and `beyond` are written, with `BIG MAX` where they have `BIG MIN`. Cases: `ProjectFortress/tests/StringTests.fss`, `testLastOccurrence`. |
| `15e89cbc55` | 6, beyond item 669 | `String`'s `indexOf(c: Char): Maybe[\ZZ32\]` by `BIG MIN` over the string's own indices (`Library/FortressLibrary.fss:4947-4952`), redeclared at `String`'s own types as `FlatString` redeclares it (`Library/FlatString.fss:101`), so a rope answers its first index. Case: `StringTests`, `testIndexOfFirst`. |

Each name and method that this rung adds is a new declaration; no team declaration of the one library changed but `Object.asDebugString`'s article line and the four lines of the team's test.

## 2. The tests: their failures on the base and their passes

Every failing run below ran on the base's code before the edit it tests was first read: the walk runs before any library edit, the compiled runs on a one library that the driver or the harness compiled from the base's sources before any library edit.

**Walk, through the harness, on the base (e95e207f4e).** The call echoed:

    Expected failure: AnyNativesIntrinsicWalk red, FAIL from its new assert, the base writing 'a Owl: Owl' where the test wants 'an Owl: Owl' (R-1600)
    Expected failure: none for ComparisonSqcapWalk under walk: walk runs the lazy meet on the base, so it is green (R-1561 is the compiled checker's)
    Expected failure: NativeHelperFamilyCharWalk red at load, the first character category name undefined (item 668)
    Expected failure: StringTests red, FAIL from testIndexOfFirst, indexOf answering an index other than 80 on the rope (item 669's indexOf step)
    Expected failure: ComparisonTest1 (team file, walk) red, 'FAIL: Assertion failed!' at its line 28, LessThan... no: U.asExprString (R-1559)

`explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/.../h1 ProjectFortress/tests/AnyNativesIntrinsicWalk.fss ProjectFortress/tests/ComparisonSqcapWalk.fss ProjectFortress/tests/NativeHelperFamilyCharWalk.fss ProjectFortress/tests/StringTests.fss ProjectFortress/one_library_tests/ComparisonTest1.fss`:

    FAIL: J10/0:a Owl: Owl =/= J11/0:an Owl: Owl; asDebugString writes an before a capital vowel
        Variable characterDirectionalityUndefined is not defined.
    FAIL: Assertion failed!
    FAIL: a ZZ32: 160 =/= a ZZ32: 80; indexOf on a rope answers the first index
    Tests run: 5,  Failures: 4,  Errors: 0

Each failed as echoed, `ComparisonSqcapWalk` green. The first name that walk reported undefined was `characterUnassigned`, a category's, as echoed; the line quoted above, a directionality's, is the one that the call's filter printed. The fifth line of the echo garbled its own words; the line it means is `:28`, `U.asExprString`, which the direct run shows: `cd ProjectFortress && ../bin/fortress one_library_tests/ComparisonTest1.fss`, after `Expected failure: walk stops at ComparisonTest1.fss:28, 'FAIL: Assertion failed!', exit non-zero (R-1559)`:

    FAIL: Assertion failed!
    /home/user/fortress-library-comparison-test-both-paths/ProjectFortress/one_library_tests/ComparisonTest1.fss:28:3-37:
    rc=1

Then `testLastOccurrence` added, echoed `Expected failure: StringTests red at testLastOccurrence's first call, String declaring no backto on the base (item 669)`, the same harness on `StringTests.fss` alone:

    Cannot find definition for method backto given receiver "a/b/c"
    Tests run: 1,  Failures: 1,  Errors: 0

**Compiled, under the one library, on the base.** The gate's step 7 driver over my list of the three listed programs, after `Expected failure: under the one library on the base, AnyNativesIntrinsicWalk red at its new assert (a Owl: Owl), ComparisonSqcapWalk red at compile ('Could not check call to operator SQCAP'), NativeHelperFamilyCharWalk red at compile (a name undefined)`; `explorations/coordinator/tools/suite-compiled/run.sh tmp/.../list-base.tsv - tmp/.../suite-base tmp/.../suite-base-out`:

    LISTED	3	PASS 0	FAIL 3	LEAVES 0	GONE 0
    FAIL	one	tests/AnyNativesIntrinsicWalk.fss	run exit 1: FAIL: J10/0:a Owl: Owl =/= J11/0:an Owl: Owl; asDebugString writes an before a capital vowel
    FAIL	one	tests/ComparisonSqcapWalk.fss	compile exit 255: File ComparisonSqcapWalk.fss has 2 errors.
    FAIL	one	tests/NativeHelperFamilyCharWalk.fss	compile exit 255: File NativeHelperFamilyCharWalk.fss has 61 errors.

`ComparisonSqcapWalk`'s two errors are R-1561's: `ComparisonSqcapWalk.fss:5:54: Could not check call to operator SQCAP` with `- (Comparison, Comparison)->Comparison is not applicable to an argument of type (Comparison, ()->Comparison).`

`ComparisonTest1OneLibrary.test` with its run keys, after `Expected failure: ComparisonTest1OneLibrary.test's link passes and its run is red: the run exits non-zero with 'FAIL: Assertion failed!' at ComparisonTest1.fss:28 and no PASS (R-1559)`; `cd ProjectFortress && FORTRESS_LIBRARY=one FORTRESS_CACHES=<the base driver's one library> ../bin/fortress junit one_library_tests/ComparisonTest1OneLibrary.test`:

    . link one_library_tests/ComparisonTest1  OK (time = 31180ms)
    FAIL: Assertion failed!
    Failed to satisfy run_out_WIcontains; expected
    PASS
    Tests run: 2,  Failures: 1,  Errors: 0

**Between the steps, under walk.** After step 3, `../bin/fortress one_library_tests/ComparisonTest1.fss` stopped at `ComparisonTest1.fss:33:3-38`, as the section says. After step 6's three methods and before `indexOf`'s change, echoed `Expected failure: StringTests passes testLastOccurrence and stays red at testIndexOfFirst, indexOf on the rope answering an index other than 80 (indexOf not yet changed)`:

    FAIL: a ZZ32: 160 =/= a ZZ32: 80; indexOf on a rope answers the first index
    Tests run: 1,  Failures: 1,  Errors: 0

That run saw `indexOf`'s case red on code that had not changed `indexOf`; its earlier red run on the untouched base is above.

**The passes, on the final tree (15e89cbc55).** Walk, the same harness over the five files:

    # harness-one 2026-12-21T08:26:40Z; tree 15e89cbc55; ...; FORTRESS_THREADS=4; cache filled
    OK (5 tests)

Compiled, the driver over `tests/AnyNativesIntrinsicWalk.fss`, `tests/ComparisonSqcapWalk.fss` and `tests/NativeHelperFamilyCharWalk.fss` under the one library, with `tests/StringTests.fss` under each library as a candidate (section 7):

    LISTED	5	PASS 3	FAIL 2	LEAVES 0	GONE 0
    FAIL	one	tests/StringTests.fss	compile exit 255: File StringTests.fss has 1 error.
    FAIL	prelude	tests/StringTests.fss	compile exit 255: File StringTests.fss has 24 errors.

with `verdicts.tsv` reading `tests/AnyNativesIntrinsicWalk.fss one listed PASS`, `tests/ComparisonSqcapWalk.fss one listed PASS`, `tests/NativeHelperFamilyCharWalk.fss one listed PASS`. `ComparisonTest1OneLibrary.test` on the final one library, the same command:

    . link one_library_tests/ComparisonTest1  OK (time = 38935ms)
    . run one_library_tests/ComparisonTest1 (3785ms) PASS
    OK (2 tests)

**The onelibrary track**, the suite that an edit of the fourteen components asks (`tests-running.md`, "When to run a whole suite"), once on `15e89cbc55`, after the last edit, under `nice -n 19` on a machine at load 5 to 7: `ant testOneLibrary`:

    [junit]  run /home/user/fortress-library-comparison-test-both-paths/ProjectFortress/one_library_tests/ComparisonTest1 (3939ms) Passed
    [junit] Tests run: 893, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 2,315.471 sec
    BUILD SUCCESSFUL
    Total time: 38 minutes 45 seconds

**The demos**, which an edit of the interpreter's library asks (`tests-running.md`, "Outside the gate"), the driver of `rung-team-demos/REPORT.md`, section 13, saved as `tmp/run-demos.sh`, once on `15e89cbc55`: `bash tmp/run-demos.sh tmp/demos`:

    demos: 52 run, 52 reached their end

## 3. Where the fix belongs, and the precedent

Every fix here is a declaration of the one library (`explorations/coordinator/map/spec-to-implementation.md` places the library's members in `Library/` and `ProjectFortress/LibraryBuiltin/`; the debug form is `Object`'s getter, `FortressBuiltin.fss:41-46`, which both paths run under the one library). No phase or Java decides an article or a comparison's expression: `grep -rn 'asDebugString' ProjectFortress/src` prints nothing, and `grep -rn '"an "' Library ProjectFortress/LibraryBuiltin ProjectFortress/src` prints `FortressBuiltin.fss:44` and the prelude's commented line `CompilerBuiltin.fss:382` alone.

Precedents counted: the article test has one site (`FortressBuiltin.fss:44`); `asExprString` is declared by the trait or object that knows its value in each of its seven sites of the one library's prelude (`FortressLibrary.fss:397`, `:898`, `:1031`, `:1166`, `:1304`; `FortressBuiltin.fss:47`, `:73` and the number types), so `Comparison`'s goes in the trait, as the prelude's does, not at its four objects; the api declares each lazy operator that its component offers importers, as `LEXICO`'s (`FortressLibrary.fsi:107`); the family of `upto` and `beyond` has two sites, both by `BIG MIN` over `self.indices`; `indexOf` is redeclared at a string's own types in one site, `FlatString.fss:101`.

## 4. What the specification settles

Nothing of this rung: the specification names neither `asDebugString`, nor `asExprString` on comparisons, nor the lazy meet, nor the character names, nor the five string methods (the grep in the provenance lines). The article form is P-91's; the meet's name P-189's; `Maybe` for an absent answer the one library's type, as `Indexed.indexOf`'s (`FortressLibrary.fsi:1571`; the harvest's Fable read, F7, on P-90).

## 5. Programs run old against new

No program was run on the old code beside the new: every failing run above is the base's own code in this worktree before the edit, and the passes the final tree's. The probes, each under walk with `timeout -k 5 120 bin/fortress P.fss` from `tmp/`:

- `IdxProbe` on the base: `("a"^990) || ("c"^1010)` answers `indexOf 'c'` as `Just(1984)` four times and `Just(1920)` once, and `("ab"^40) || "c" || ("ac"^40)` as `Just(128)`, where the first index is 990 and 80. The defect that step 6's `indexOf` repairs; the harvest had read it in the code only (`harvest-items-2026-12-20.md:395`).
- `SuppProbe2` on the final tree, `s = "a" || char(128512) || "b"`, `rope = ("ab"^40) || s`, each call in a `try`: `backto raises EmptyReduction: no identity, no elements`, the same for `before`, `lastIndexOf`, `rope indexOf` and `upto`. R-914's cause, which the new methods share (section 9). On the base the rope's `indexOf` answers `Nothing` there, and the flat string's `Just(1)` on both (the skeptic's `SuppIdx`, `SKEPTIC.md`).
- The JDK's table, `java Cats.java` on JDK 25: each representative character of `NativeHelperFamilyCharWalk` answers the category or directionality that its case names, `dir 8294 = 19` to `dir 8297 = 22` among them, and `65536 2 36` for the three properties.

## 6. Points to report

1. **Each test, failing on the base and passing after, on each path:** section 2. Walk: `AnyNativesIntrinsicWalk`, `NativeHelperFamilyCharWalk`, `StringTests` and the team's `ComparisonTest1` red on the base, green after; `ComparisonSqcapWalk` green on both (walk ran the lazy meet already). Compiled, one library: the three step 7 programs and `ComparisonTest1OneLibrary.test` red on the base, green after. `StringTests` is not on step 7's list and stays off it (section 7).
2. **Each declaration as made:** section 1's table, by file and member. The four isolate directionalities (`FortressBuiltin.fss:1079-1082`, `.fsi:586-589`) are the revival's addition, not a carried design. `String.indexOf`'s first index (`FortressLibrary.fss:4947-4952`) is a step beyond item 669's carry, its own commit `15e89cbc55`.
3. **The team's four lines, before and after** (`ProjectFortress/one_library_tests/ComparisonTest1.fss`), a team test changed beyond P-38's list, as the research's table gives them with `:35` respelled once:

| line | before | after |
|---|---|---|
| `:33` | `  assert(U.asDebugString = "Unordered")` | `  assert(U.asDebugString = "a Unordered: Unordered")` |
| `:34` | `  assert(L.asDebugString = "LessThan")` | `  assert(L.asDebugString = "a LessThan: LessThan")` |
| `:35` | `  assert(E.asDebugString = "EqualTo")` | `  assert(E.asDebugString = "an EqualTo: EqualTo")` |
| `:36` | `  assert(G.asDebugString = "GreaterThan")` | `  assert(G.asDebugString = "a GreaterThan: GreaterThan")` |

4. **The count's and the distance's tables after the change**, both run once on `15e89cbc55`, the final code (no code changed after either started): `diff explorations/compile-ladder/climb-batch-42c/gate/checker-count.txt tmp/.../checker-count-postedit.txt` prints nothing (exit 0): every one of the fourteen components at 0, as at the last gate. `explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-42c/gate/distance.txt tmp/.../distance-postedit.txt` prints `DISTANCE SAME   0`; `#total 0`, every kind 0, `#crash none`; `dist-post/errors.tsv` holds its header only and `explorations/compile-ladder/gate/distance-sites.tsv` none, so no site moved. The lazy meet's api declaration makes nothing of the library ambiguous (the reserved point): the count would show it at `FortressLibrary`.
5. **The drift check's places:** the article is decided in `Object.asDebugString` alone (`FortressBuiltin.fss:43-44`; the searches of section 3 find no other live site, the prelude's commented line `CompilerBuiltin.fss:382` going with R-363); a comparison's expression is decided by the trait `Comparison` (`FortressLibrary.fss:137`), and no comparison object declares `asExprString` (`grep -n asExprString Library/FortressLibrary.fss` prints `:137` and five sites of other types). The last occurrence of a character is decided by its own `BIG MAX` in each of `backto`, `before` and `lastIndexOf`, as `upto` and `beyond` each decide the first by their own `BIG MIN`: five reductions of one form, the family's (decision 5).
6. **Open rows that cite a file I edited, beyond my section's** (`ledger.py find --open --all --cites` on the five library and test files: 115 rows). Three close with this rung: R-1559, R-1561, R-1600. Two that cite my declarations stay, rewritten in `record.md`: R-363 (the prelude's `asDebugString`, which goes when the prelude is deleted) and R-914 (the string family at a character past U+FFFF, whose repair is the unit that a `String` counts by, review-queue item 689's, with R-912). R-462 cites `TotalComparison`'s order against `Unordered` (`FortressLibrary.fss:167-168`), a declaration this rung does not edit, its answer undecided by its own notes. R-913 and R-76 cite `String`'s order and the compiled prelude's juxtaposition. The other 108 (25, 30, 35, 37, 53, 54, 56, 58, 75, 82, 100, 120, 123, 138, 141, 145, 147, 150, 160, 162, 169, 170, 174, 189, 192, 214, 221, 224, 225, 246, 249, 254, 255, 281, 292, 293, 294, 298, 299, 300, 305, 314, 316, 330, 339, 343, 344, 357, 369, 374, 381, 383, 429, 436, 440, 458, 463, 465, 466, 524, 525, 639, 661, 700, 716, 729, 735, 785, 792, 795, 798, 807, 849, 865, 880, 923, 928, 965, 986, 1000, 1077, 1079, 1092, 1115, 1148, 1152, 1159, 1161, 1183, 1184, 1207, 1209, 1231, 1232, 1273, 1275, 1276, 1277, 1293, 1342, 1346, 1347, 1356, 1472, 1480, 1540, 1565) cite other declarations of those files, outside the section's members (fork X3; R-1565 is rung I2's).
7. **Sentences of the specification made false:** none (section 8).

**The section's reserved points, for the skeptic.** (a) A program of the tracks or a demo whose debug rendering spells the article before a capital vowel the old way: `grep -rnE '"a [AEIO][A-Za-z0-9_]*(\[\\?[^"]*)?: '` over `ProjectFortress`, `Library` and the three model folders prints two comment lines only (`tests/CompoundAssignFieldIntersectionWalk.fss:1`, `tests/ArrayLiteralArgument.fss:1`); the programs that print `asDebugString` (`demos/HeapShakedown.fss:69`, `:73`; `tests/HeapTest.fss:50`, `:54`) print a heap's, which `Library/Heap.fss` declares itself; every other gated `asDebugString` assert names a range's or a string's own form. (b) A declaration that the lazy meet's api line makes ambiguous: none, the count stage at 0 for every component (point 4). (c) A program that declares one of the 57 names: none (finding 5 of `record.md`, the grep); a program that reads `indexOf` on a string that is not flat: none; every reader reads a `FlatString`, whose own `indexOf` is unchanged (`one_library_tests/OneLibraryWhileClauseBinding.fss:8` and `explorations/run-c5/fable/src/MicroGptData.fss:25`, on `w[(i + 1):]`, which a flat string answers flat, `Library/FlatString.fss:53-64`; `tests/NativeHelperCarriedSelfFlatStringWalk.fss:60-62`; `explorations/run-c5/fable/src/MicroGptData.fss:17`, in a `typecase` arm `s: FlatString`) or another type's `indexOf` (`tests/ListTest.fss:31`, `tests/RangeDeclarations.fss:125-128`, `compiler_tests/LabelExitCompiled.fss`).

## 7. The interpreter's suite on the compiled path

My list after the edit, `tmp/.../list-after.tsv`: the three listed programs under the one library, and `tests/StringTests.fss`, which step 7 does not hold (`explorations/compile-ladder/suite-compiled-2026-11-24/programs.tsv:904-905`: it stopped at `disambiguate` under the prelude and `typecheck` under the one library), on two lines. It still fails under both: under the one library at `StringTests.fss:68:43-49`, `Missing parameter type for division`, a team line that this rung does not touch (the untyped parameter of R-405's family); under the prelude with 24 errors. So nothing joins `explorations/compile-ladder/gate/suite-compiled.tsv`, and no listed program leaves it. The driver ran on `15e89cbc55`, after the last edit.

## 8. Sentences of the specification

None is made false. For each row this rung closes, `grep -rn '~1600\|~1559\|~1561' Specification --include=*.tex` prints nothing, and for R-363 and R-914, which it rewrites, the same. No Appendix I entry or `\revision` box speaks of the debug form, of a comparison's expression, of the lazy meet, of the character names or of `String`'s last-occurrence methods.

## 9. Defects, each with its home

- R-1600, the article before a capital vowel: home 1, `tests/AnyNativesIntrinsicWalk.fss:28`, both paths (walk by the suite, compiled by step 7).
- R-1559, `Comparison`'s missing expression: home 1, the team's `ComparisonTest1` run by `one_library_tests/ComparisonTest1OneLibrary.test` compiled, and under walk by its harness command (section 2).
- R-1561, the lazy meet missing from the api: home 1, `tests/ComparisonSqcapWalk.fss:12-14`, compiled by step 7.
- `String.indexOf` answering a later index on a rope (`IdxProbe`, `StringTests`'s first red run): home 1, `StringTests`, `testIndexOfFirst`. No row held it; the harvest had read it in the code (`harvest-items-2026-12-20.md:395`).
- The three new methods and a rope's `indexOf` stopping with `EmptyReduction` at a character past U+FFFF (`SuppProbe2`): home 3, R-914, whose cause it is: the row's whole new line in `record.md` adds them. It is deferred: its repair is the unit that a `String` counts by, with R-912 (review-queue item 689). No gated test can pass while it shows, since each call stops.

## 10. Decisions

1. **The article by `toLowerCase(ilk[0])`.** Chosen as the section asks. Ways not taken: comparing with both cases, eight tests in place of four; a set membership test, a new form in that body.
2. **`asExprString` on the trait, not on each comparison object.** As the prelude's (`CompilerBuiltin.fss:1451`) and the drift check ask: one site decides it. In the api as `getter asExprString(): String`, not `abstract`, since the component gives a body (the library's rule, `library.md`). Way not taken: four getters at `Unordered`, `LessThan`, `EqualTo`, `GreaterThan`.
3. **The lazy meet's api line below the eager meet,** as the component orders the two (`FortressLibrary.fss:146-147`), within the block of `Comparison`'s operators beside the lazy `LEXICO`. Way not taken: above the eager meet, directly after the lazy `LEXICO`; the order changes nothing that a program sees. `Unordered`'s own lazy meet (`FortressLibrary.fss:157`) stays component-only, as `Unordered`'s other overrides of `Comparison`'s operators do.
4. **The 57 names in `FortressBuiltin`, beside `Char`, as top-level `ZZ32` variables, in the order of their numbers in both files,** with the prelude's three comment headings. The section names the place; the one library's default-imported apis held no top-level variable before (a grep), and the names compile and run on both paths (`NativeHelperFamilyCharWalk` on step 7). Ways not taken: `FortressLibrary`, which the harvest's section 12 named but the section did not; the prelude api's alphabetical order; the prelude's `do a: ZZ32 = 1; -a end` for -1, a work-around that the one library's numerals do not need (`-1` folds before the checker, P-173).
5. **`backto`, `before` and `lastIndexOf` in the form of `upto` and `beyond`,** each guarded by `c IN self` and reading `BIG MAX[\ZZ32\][i <- self.indices, self[i]=c] i`, as the harvest's probe P3 wrote them, so that they count as the string counts (item 689). Ways not taken: `backto` and `before` written over `lastIndexOf`, which would read the last index once but depart from the family's form beside them; a native through `stringOps.lastIndexOf`, which answers a unit index and belongs with R-912 (`harvest-items-2026-12-20.md:402`). Each new method shares R-914's cause, as `upto` does.
6. **`String.indexOf` in the component only, with a doc comment,** at `String`'s own parameter types, without `override`, as `FlatString` declares its own (`FlatString.fss:101`), and as the harvest's section 9.5 gives it ("`indexOf`'s body in `String` by `BIG MIN`"). Way not taken: a line in `String`'s api too, which would restate `Indexed`'s inherited member at narrower words; the api's `Indexed.indexOf` already declares it for every string.
7. **The new cases in their family files** (P-203): the article in `AnyNativesIntrinsicWalk`, whose `:27` holds the debug form; the lazy meet in `ComparisonSqcapWalk`; the names in `NativeHelperFamilyCharWalk`, every bare number of `getType` and `getDirectionality` respelled by name, and one case per name against a character of its class, so that a name with a wrong number fails; the string methods in `StringTests`. Way not taken: a few names only, the harvest's "a few cases", which would leave most of the 57 numbers unchecked.
8. **The walk run of the team's test by the harness's script, not a gated walk `.test`:** the interpreter's suite reads `.fss` files of its own folder only (`FileTests.interpreterSuite`, `ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:902-975`), so no walk `.test` can name a file of `one_library_tests/`; `harness-one.sh` copies the named file into its folder and runs the suite's harness on it (section 2). Way not taken: a copy of the team's file in `tests/`, a second home for its asserts.
9. **`testIndexOfFirst`'s rope,** `("ab"^40) || "c" || ("ac"^40)`, whose first `c` is at 80 and whose later ones end every pair after it, chosen from `IdxProbe` because the base answered a later index on it at four threads in every run seen (128 once, 160 twice). The base's answer is a race; on a rope whose `c` came first at index 0 the base could answer right.

## 11. Revival change

**The change.** The team's interpreter library chose `asDebugString`'s article by comparing the type name's first character with lowercase `a`, `e`, `i` and `o` (`git show a874948ac:ProjectFortress/LibraryBuiltin/FortressBuiltin.fss`, lines 44-45), so a capitalised name took `a`: `a EqualTo: EqualTo`, while the compiled prelude answered the bare name (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:357`), which the team's `ComparisonTest1` asserted (`a874948ac:ProjectFortress/library_tests/ComparisonTest1.fss:33-36`). The tree lowercases the first character first, so `EqualTo` and `Owl` take `an` and `Unordered` keeps `a` (`tests/AnyNativesIntrinsicWalk.fss:28`), and the team's four lines assert the article form (`one_library_tests/ComparisonTest1.fss:33-36`), which both paths answer under the one library (`one_library_tests/ComparisonTest1OneLibrary.test`). The reason: the api calls the form "for debugging", the article is plainly meant to read as English, and the team's own refined body tested lowercase characters while the name it read is capitalised (the research's reading). The team's interpreter library answered `indexOf` on a string with the index that the first task of a parallel loop found (`a874948ac:Library/FortressLibrary.fss:1707-1712`), a later one on a rope (`tests/StringPieces.fss`, `firstIndex`: 160 or 128 for 80 under walk at four threads); the tree's `String.indexOf` answers the first index on every string, as the team's prelude and `FlatString` did. The tree also names `getDirectionality`'s answers 19 to 22, the isolate directionalities that Java 9 added, which no team source names (`NativeHelperFamilyCharWalk`).

**Provenance.** Review-queue item 708, answered (a) by the research of 2026-12-20 with its Fable read's addition (the article fixed first, so that one assert is respelled once); items 668 and 669, carried by the harvest's research of 2026-12-20, its Fable read's F6 (the four isolates named the revival's addition) and F7 (`indexOf`'s first index a step of its own). Climb batch 42d, rung V.
