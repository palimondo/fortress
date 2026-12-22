# Skeptic's check of rung V: the team's ComparisonTest1 on both paths, the article, the expression, the lazy meet, the character names and String's methods

Head judged: `e3e7bf8e54`, its last code state `15e89cbc55`. One launch of this role. The machine was loaded by other rungs throughout; nothing here is a timing.

**Verdict: approved, with the fixes below, none contested.**

## Fixes

1. **`String.indexOf` raised on a rope where it should answer an index. A defect, settled.** `be03293baf`.
   - Found: the worker's body tested `c IN self`, then took `BIG MIN` over the units equal to `c` (`Library/FortressLibrary.fss:4948-4952` at `15e89cbc55`). At a character past U+FFFF the first finds the code point and no unit equals it, so a call that answered on the base now stopped the program. My `SuppIdx`, `rope = ("ab"^40) || "a" || char(128512) || "b"`, on both paths:

         base:             flat indexOf Just(1)    rope indexOf Nothing
         worker's head:    flat indexOf Just(1)    rope indexOf raises EmptyReduction: no identity, no elements
         after the fix:    flat indexOf Just(1)    rope indexOf Just(81)

     The worker's report filed the stop under R-914 as deferred and did not say that the base answered.
   - Fix: `indexOf(c: Char): Maybe[\ZZ32\] = self.asFlatString.indexOf(c)`, the form of `String`'s own `CASE_INSENSITIVE_CMP`. `FlatString`'s `indexOf` then alone decides the first index, where the worker's body decided it a second time.
   - Settled by: `reviews/harvest-items-2026-12-20.md`, section 9.4: "the carry also gives `String`'s `indexOf` the first index on every string, as `FlatString`'s already does and as the prelude's did", which the rung's section carries. The research names `BIG MIN` as the body (section 9.5); the answer it asks for is what `BIG MIN` misses here. The worker argues for the form, and calls the stop a defect.
   - Ways not taken: `BIG MIN` kept and the stop left to R-912's rung, which lands a new crash; a body in `CatString` and in `SubString`, two more places with index arithmetic of their own.
   - Test: `tests/StringPieces.fss`, `firstIndex`, its last assert. `harness-one.sh` on `StringPieces.fss` before the edit, after `Expected failure: StringPieces red in firstIndex, String.indexOf raising 'EmptyReduction' on the rope that ends in U+1F600 ...`:

         FortressException: EmptyReduction
         Tests run: 1,  Failures: 1,  Errors: 0

     After it: `OK (10 tests)`, the rung's five files, `StringPieces`, three more string programs and the expected failure below.

2. **The three string methods had no gated test on the compiled path. A correction of the tests, settled.** `248b2dd2c2`.
   - Found: the cases stood in the team's `StringTests.fss`, which compiles under neither library (`:68:43-49`), so nothing gated would see the api lose `backto`, `before` or `lastIndexOf`, the kind of gap that R-1561 is.
   - Fix: the two functions moved, their asserts as the worker wrote them, into `tests/StringPieces.fss`, the string library's family "called through their declarations at the static types that the compiled checker reads", which is on step 7's list. `StringTests.fss` is again as the team's file stood.
   - Settled by: fork X18, "one walk program that the gate's step 7 also compiles holds it ... and no compiled twin", with P-203. The section names `StringTests.fss`; `StringPieces.fss` is a path outside it, reported as a point.
   - Seen failing on the base's code by `old-fortress.sh`, each expected failure echoed first. Walk: `FAIL: a ZZ32: 160 =/= a ZZ32: 80; indexOf on a rope answers the first index`, rc=1; with that call left out, `Cannot find definition for method backto given receiver "a/b/c"`, rc=1. Compiled on the one library: `No such method String.backto.`, `File StringPieces.fss has 9 errors.`

3. **A trim: the last index found once.** `488630f25b`. `backto`, `before` and `lastIndexOf` each held the same test and the same `BIG MAX`; `backto` and `before` now read `lastIndexOf`, by `if n <- maybe then`, the library's form (`FortressLibrary.fss:3776`). Eight lines become two. The worker kept the three for the look of `upto` and `beyond` (its decision 5), a matter of form. `LastSk`, twelve strings flat, rope, substring and empty, prints the same before and after on both paths.

4. **An expected failure for a defect that my programs measured,** `tests/XXXFunctionNamedAsImportedVariableWalk.fss` and its `.test`. `b69c1ea44f`. A component's function that bears an imported variable's name is accepted on both paths; walk runs it, and compiled its call dies, `NoClassDefFoundError: OwnNameSk$characterMaxRadix`. It is older than the rung (on the base, `limit(x: ZZ32)` beside an imported `limit: ZZ32` dies under either library), and the rung's 57 names give every one-library program 57 ways to meet it. The specification makes it a static error (`basic/components/source-code.tex`, "Import Statements": "any nonfunctional declaration must not be overloaded"). Through the harness as it is: `Saw expected failure: loaded and ran, not refused at load`; with a variable of the name added to the component for one run: `Refused at load as its keys name`, `Failures: 1`. Row NEW-V-1 in `record.md`.

5. **Corrections of `REPORT.md` and `record.md`,** in the commit before this file:
   - `record.md` handed FACTS the claim that a program's own top-level `characterControl` "would clash", with no run behind it. It does not: it is accepted and wins on both paths. What is refused is a local or a parameter of the name (R-1235), and a function of the name dies compiled.
   - `REPORT.md` said that `one_library_tests/OneLibraryWhileClauseBinding.fss:8` reads `indexOf` on a string that is not flat. A flat string's slice is flat (`FlatString.fss:53-64`; my `SubKind` prints `FlatString FlatString FlatString`), and C5's `MicroGptData.fss:25`, the same form, was not listed. No program in the tree reads `indexOf` on a rope.
   - "Eight commits" are seven. The first name that walk reported undefined was `characterUnassigned`, not a directionality (`h1-base.txt`).
   - R-914's whole new line drops `indexOf`, and names the compiled path, which I ran. Findings, FACTS lines and citations follow fixes 1 to 3.

After the last change of code, on `be03293baf`: step 7's driver over the rung's three programs and `StringPieces`, on a one library compiled from that tree (`OneLibraryComponents.test`, `OK (14 tests)`): `LISTED 4 PASS 4 FAIL 0`; `ComparisonTest1OneLibrary.test`: `. run one_library_tests/ComparisonTest1 (6578ms) PASS`, `OK (2 tests)`. No Java or Scala changed, so no suite is owed. I did not run the demos again: no demo's source calls `backto`, `before`, `lastIndexOf` or `indexOf` (a grep). The report's count and distance tables are those of the worker's head; the gate's on the merged tree are the record.

## What I checked

- **Tables.** `checker-count-postedit.txt` equals `climb-batch-42c/gate/checker-count.txt`; `distance/compare.sh` prints `DISTANCE SAME   0`. Both stages started at 08:26:35, after the last code commit at 08:26:18. The checker did not change.
- **Test first.** In the worker's transcript each expected failure is echoed in the call that first ran the test (08:09:40, 08:10:38, 08:10:59, 08:21:00), and the runs ended before the first library edit (08:21:42). The failures are the ones quoted. The passes at 08:26:40 and 08:44 follow the last edit.
- **The diff** against the section. R-1600, R-1559, the lazy meet and the names are as the section words them, each the smallest edit. The 57 names' values are checked one by one against `getType` and `getDirectionality` in `NativeHelperFamilyCharWalk`, and equal the prelude's (`CompilerLibrary.fss:656-713`) for the 53.
- **Test text.** One comment line in each file; no message cites a specification line.
- **The specification.** No sentence is made false; the grep in the report's section 8 holds.
- **Citations** of `REPORT.md` and `record.md` opened; P-188's, P-189's and F-567's quoted sentences are theirs.
- **A whole track.** The worker ran `ant testOneLibrary`, which the skill leaves to the gate in a climb batch. It cost 39 minutes and changes nothing here.

## Programs, old code against new

Under walk and compiled on the one library, base and rung, in `tmp/`. `IdxSk` and `LastSk` also at one thread and at four, the same on the rung.

| program | base | rung |
|---|---|---|
| `ArtSk`, debug forms of nine objects, three comparisons, two numbers (reserved point a) | `a Apple: Apple`, `a EqualTo: EqualTo`, `no expression for LessThan` | `an Apple: Apple`, `an EqualTo: EqualTo`, `a Umbrella: Umbrella`, `LessThan`; walk = compiled |
| `LazyMeetSk`, the lazy meet and which thunks run | walk runs; compiled `Could not check call to operator SQCAP` | both paths alike; `Unordered SQCAP: e` does not evaluate `e` |
| `OwnMeetSk`, a program's own trait with both meets (reserved point b) | runs on both | runs on both |
| `TopMeetSk`, a program's top-level `opr SQCAP(a: Comparison, b: ()->Comparison)` (reserved point b) | runs on both | walk runs it; compiled `There are multiple declarations of SQCAP with the same parameter type`, the refusal that the rules ask |
| `OwnNameSk`, a program's own variable and function of two of the 57 names (reserved point c) | runs on both | walk runs it; compiled the variable is right and the function dies (fix 4) |
| `LocalNameSk`, a local, a parameter and an object's parameter of three names (reserved point c) | runs on both | `Variable characterControl is already declared.` on both (R-1235) |
| `IdxSk`, `indexOf` on flat, rope, substring and empty strings, at three static types (reserved point c) | walk `Just(80)` for 40 on the rope, `Just(65)` for 37 on the substring; compiled right in the runs seen | the first index on both paths |

No program of the tracks and no demo is one of these: the greps of the report's section 6 hold, with the correction above.

## The drift check

- **The article:** `Object.asDebugString` alone (`FortressBuiltin.fss:43-44`). `grep '"an? "'` over `Library`, `LibraryBuiltin` and `ProjectFortress/src` prints that line and the prelude's commented one (`CompilerBuiltin.fss:382`).
- **A comparison's expression:** the trait `Comparison` alone (`FortressLibrary.fss:137`); no comparison object declares `asExprString`.
- **The declaration that `s.indexOf(c)` runs:** `FlatString`'s, reached from `String`'s since fix 1.
- **The last index of a character:** `String.lastIndexOf` alone since the trim.
- **The first index of a character:** `upto` and `beyond`, the team's, still each find it by their own `BIG MIN` (`FortressLibrary.fss:4920`, `:4926`), beside `indexOf`. Both are outside the section and change at R-914's characters with the unit; left for item 689's rung.
- **The names' numbers:** `FortressBuiltin.fss:1020-1082`, beside the prelude's copy until the prelude goes. `ProjectFortress/src` holds no table of them; the natives ask Java's `Character`.

## The three homes

R-1600, R-1559, R-1561 and `indexOf` on a rope: home 1, their tests as above. A function named as an imported variable: home 2, the expected failure. `upto`, `beyond` and the three new methods at a character past U+FFFF: home 3, R-914, as the worker filed it.

## Failure mode

`indexOf` on a rope turned a quiet wrong `Nothing` into a stop, and now answers. The three new methods stop at such a character where `indexOf` answers, a loud failure, recorded in R-914. No loud failure became a quiet value.

## The curator's three criteria

- **Speed.** Two passes over a rope became one flattening and Java's search; the article costs one `toLowerCase`; the names are 57 constants read once at load. Nothing is worse than linear.
- **Smallest.** Yes, after the trim and fix 1: the four string methods' bodies are six lines.
- **Correct.** Yes, on both paths, but at R-914's characters for the three new methods, which the research defers to item 689's rung.
