<!-- Rung C of climb batch 42 (rung-checker-dotted-member-path): the getter probe's finished patch applied whole, so that a getter read and a setter assignment are judged as the dotted calls that they are, by one path in the checker, the code generator following the checker's recorded arrow; its tree checked against the probe's last code state, built once, and the probe's runs cited. -->
# Rung C: one dotted-member path in the checker

- problem: R-1113, R-1073, R-1524 and R-1534 (`explorations/fortress-gap-ledger.md:733`, `:567`, `:793`, `:794`); the probe's measurement, `explorations/compile-ladder/plan-42/probes/getter-method-checking/REPORT.md:23-77`
- spec: `Specification/basic/expressions/field-access.tex:25-27` (a field access "is evaluated to a call to a getter"); `Specification/basic/traits.tex:547-575` (getters and setters as methods, in "Method Declarations", `:424`); `Specification/advanced/overloading.tex:417` (the Meet Rule for Dotted Methods)
- precedent: the dotted call's own path, `checkMethodInvocation` at the base (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:2172` at `cc98657cc4`), and its recorded arrow read by the code generator (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:8780-8787` at `cc98657cc4`); for the library, F-82's declarations on the range meets in the providing type (`Library/RangeInternals.fss` at the base)
- deviation: the overloading check judges a name's getters, its setters and its other dotted methods as three sets (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:635-641`), where the Meet Rule for Dotted Methods reads every dotted method of a name together, since the kinds never share a name in a valid program (`Specification/basic/traits.tex:555`, `:573`); the probe's patch is applied with no departure (none of its lines changed)
- historical: `Library/FortressLibrary.fsi`, `Library/FortressLibrary.fss`, `Library/RangeInternals.fsi`, `Library/RangeInternals.fss`, `ProjectFortress/astgen/Fortress.ast`, `ProjectFortress/compiler_tests/XXX6at.test`, and under `ProjectFortress/src/com/sun/fortress/`: `compiler/codegen/CodeGen.java`, `compiler/desugarer/AssignmentAndSubscriptDesugarer.scala`, `compiler/desugarer/AssignmentDesugarer.scala`, `compiler/desugarer/DesugaringVisitor.java`, `exceptions/ApplicationError.scala`, `nodes_util/ExprFactory.java`, `scala_src/disambiguator/ExprDisambiguator.scala`, `scala_src/typechecker/OverloadingChecker.scala`, `scala_src/typechecker/impls/Common.scala`, `impls/Functionals.scala`, `impls/Misc.scala`, `impls/Operators.scala`, `tools/FortressAstToConcrete.java` (19 files, each added on 2012-07-19 by the conversion; `git log --diff-filter=A`)

One launch worked this rung: the worktree did not exist when it started (`ls` refused the path).

## 1. What changed and why

The commit `4f8c720f2a` applies `explorations/compile-ladder/plan-42/probes/getter-method-checking/prototype.patch` whole, as the probe finished it at `54b9224944` (its `PROTOTYPE.md`, "The finish"). Nothing of it was edited.

- **The checker** judges a field read as a dotted call of the field's getters with the argument `()` (`impls/Misc.scala:376-381`), and an assignment to a field as a dotted call of its setters with the right-hand side as the argument (`impls/Operators.scala:497-504`), through one entry, `checkDottedCall` (`impls/Functionals.scala:2198-2229`), which `checkMethodInvocation` also takes (`:2232`). The entry gathers the candidates of the kind asked (`getCandidatesForMethod`'s `kind`, `:2000-2011`; `DottedKind`, `:53-57`), judges them with the argument (`typedApplicationOfArg`), refuses a tie ('Ambiguous getter read T.v', 'setter assignment T.v', `:1506-1508`), and checks a type assumption at the receiver (`isAbstractMethod` reads a getter's or setter's declaration, `:114-117`). `declaredOf` lifts any `Method`'s trait parameters (`:1064-1072`). The overloading check reads getters and setters as dotted methods (`OverloadingChecker.scala:211-216`), each kind its own set (`:635-641`).
- **Deleted:** `Common.scala`'s `smaller`, `getGetterType`, `getSetterType` (the pickers by `min` over the self types); `Misc.scala`'s `abstractGetter`; `OverloadingChecker.scala`'s `getterArrow`; `CodeGen.java`'s `setterParamType`, `takesArgumentOf`, `intersectionMethodOwner`'s branch for a call without an arrow, and the `domain` parameter of `intersectionMethodOwner` and `typeVariableMethodOwner`.
- **The recorded choice:** `FieldRef` gains `Option<Type> overloadingType` (`ProjectFortress/astgen/Fortress.ast:803`), filled with the chosen getter's or setter's arrow; `DesugaringVisitor` copies it into the `MethodInvocation` that it makes (`DesugaringVisitor.java:417-421`, `:497-504`) through a new `ExprFactory.makeMethodInvocation` (`ExprFactory.java:188-199`). The code generator's owner among an intersection's conjuncts is the trait that the arrow names (`CodeGen.java:9062-9091`). The generated node classes are as the patch holds them: the build regenerated them from `Fortress.ast` and `git status --short` printed nothing after it.
- **The error's words:** `ApplicationError.scala:52-57` names a getter read and an assignment to a field.
- **The one library** declares `abstract getter holds(): Boolean` in `Maybe` and `UniqueItem` (`Library/FortressLibrary.fsi:1083`, `:1153`; `.fss:1833`, `:1916`), and `isEmpty` at the meets that the Meet Rule then asks for: `FullRange` (`FortressLibrary.fsi:2443`, `.fss:4481`), `FullRange2D` and `FullRange3D`, and the eight 2D and 3D open, extent, left and right range objects (`Library/RangeInternals.fsi:156-483`, `.fss:410-1272`), each with the body that walk runs today (the probe's `PROTOTYPE.md`, "The library part, built").
- **The tests** (nine): `compiler_tests/XXXTwoBoundsMemberAmbiguousChecker` (renamed from `XXXGetterBoundOrderChecker`), `SetterTwoBoundsOneApplies`, `XXXGetterSetterMeetRuleInherited`, `GetterReadMostSpecific`, `CompoundAssignFieldIntersection`, `XXX6at.test`'s line 29 respelled, and `tests/SetterTwoBoundsOneAppliesWalk`, `GetterReadMostSpecificWalk`, `CompoundAssignFieldIntersectionWalk`.

Why: a field access is a call of a getter and an assignment to a field a call of its setter, both dotted methods (the spec line above). The base took either by `min(Ordering.fromLessThan(smaller))` over the candidates' self types, a partial order, with no applicability test and no tie refused, and its overloading check skipped them (`toMethodArrows` at the base, `OverloadingChecker.scala:209-211`), so the order of a bound's list decided a read (R-1113), an object's own setter was taken over an inherited one that applies (R-1524), and the Meet Rule skipped inherited getters (R-1073) and setters (R-1534).

## 2. The apply, the check against the probe's state, the build

    $ git apply --check explorations/compile-ladder/plan-42/probes/getter-method-checking/prototype.patch; echo CHECK_EXIT=$?
    CHECK_EXIT=0
    $ git apply --numstat <patch> | awk '{a+=$1; r+=$2} END {print NR" files, +"a" -"r}'
    54 files, +733 -330
    $ git diff --cached --stat cc98657cc4f6d5e9e28e2c4398d49f97e1268786 | tail -1
     54 files changed, 733 insertions(+), 330 deletions(-)
    $ sort <the patch's paths> | diff - <git diff --cached --name-only cc98657cc4... | sort> && echo "STAGED == PATCH PATHS (54)"
    STAGED == PATCH PATHS (54)

The probe built its last code state on `059a990bb5` (`PROTOTYPE.md`, "The finish"). No file outside the record differs between `059a990bb5` and this rung's base:

    $ git diff --stat 059a990bb5 cc98657cc4 -- <the patch's 54 paths>; echo DIFF_EXIT=$?
    DIFF_EXIT=0
    $ echo "non-record files changed: $(git diff --name-only 059a990bb5 cc98657cc4 | grep -cv '^explorations/\|^research/\|^\.claude/')"
    non-record files changed: 0

So this tree's source is the probe's last code state, file for file: no reserved point of a difference.

The build, `ant compileAll` (detached, `nice -n 19`), then the library order:

    BUILD SUCCESSFUL
    Total time: 59 seconds
    [echo] Caches /home/user/fortress-checker-dotted-member-path/default_repository/caches started again, empty
    [echo] Caches /home/user/fortress-checker-dotted-member-path/default_repository/caches-one started again, empty
    == exit LibraryBuiltin/AnyType.fss 0  ... == exit ../Library/CompilerSystem.fss 0   (five compiles, five jars in caches/bytecode_cache/)

`default_repository/caches-one` is empty after the build: a compiled run with `FORTRESS_LIBRARY=one` in this worktree first needs `one_library_tests/OneLibraryComponents.test` run with the variable (the skill's `build-and-caches.md`, "The caches"), which this rung, running no test, left to its skeptic. `harness-one.sh` and `junit.sh`'s harness runs use private caches and need neither.

## 3. The runs cited: the probe's on this code state

The section asks no test, suite, stage, timing or demo run again (its "The checks, and why each"). These are the probe's runs on this code state, `PROTOTYPE.md`, "The finish":

- **Seen failing on the base, passing on the patch** (written before the patch, run on the base through the harness, `ONE_JVM=1 .../merged-tests/junit.sh` and `harness-one.sh`, in a run that ended before the patch's first build):
  - `XXXTwoBoundsMemberAmbiguousChecker`: base "red: 'has 3 errors', 'Function body has type String' for `{ B, A }` only"; patch "green, 'Saw expected failure'".
  - `SetterTwoBoundsOneApplies`: base "red at link: 'Could not assign an expression of type Animal to field T.v of type Dog.' (30:60) and 'Could not assign an expression of type Cat to field Both.v of type Dog.' (52:10-11); run 'Could not load'"; patch "green: link OK, run `PASS`".
  - `XXXGetterSetterMeetRuleInherited`: base "red: it compiles, 'Saw wrong failure'"; patch "green, 'Saw expected failure'".
  - `XXX6at.test`'s respelled line: base "red with the respelled key: 'Saw wrong failure' (on the old code, through `old-fortress.sh ... junit`)"; patch "green".
- **Guards green on both:** `GetterReadMostSpecific`, `CompoundAssignFieldIntersection`, and the three walk copies ("green (`harness-one.sh`, OK (3 tests))" on the base).
- **The whole tracks on the patch:** "`ant testFast`: 'BUILD SUCCESSFUL', 'Total time: 23 minutes 56 seconds'. Compiler track 2126 tests, library 86, othercompiler 263, onelibrary 243, misc 67 classes, each 'Failures: 0, Errors: 0'. `MethodSizeJUTest` 'Tests run: 2, Failures: 0'"; "`ant testSystem`: 'BUILD SUCCESSFUL', 'Total time: 9 minutes 12 seconds'. Shards 267, 262, 257 and 265 tests, 1051 in all, each 'Failures: 0, Errors: 0'."
- **The stages** (`PROTOTYPE.md`, "The consolidated shape", "The runs"): "Distance stage: `#total 0`, `#crash none`." "Count stage: `#total 0`, `#locations 0`, `#crash none`. Its table equals the base's, and its `run.txt` equals the base's once each tree's path is replaced by one word." The checker's code did not change in the finish round ("The checker's code did not change in this round, so the count and distance stages and the timing of the previous round stand").
- **The checker's time** (P-148; the same section): count stage, alone on the machine, 4 CPUs, Intel(R) Xeon(R) Processor @ 2.30GHz, cpu family 6, model 167, booted 2026-12-17 18:51:14, openjdk 25.0.5.1, `FORTRESS_THREADS=1`: base 83.7 s, change 84.6 s, base again 81.9 s, change again 82.5 s, "No difference beyond the noise." The consolidation is the second pass: it deletes the pickers and the one-candidate shortcut and keeps the results (the count table and `run.txt` equal the base's).

Step 7's stages and the compiled suite (step 10) were not run by this rung, by its section; its skeptic runs the count stage. The paths that the edit changes that can move a stage: the 19 historical files above less the tests, `ProjectFortress/src/com/sun/fortress/nodes/` (the generated classes), `scala_src/nodes/FortressAst.scala`. The gate's step 7 tries the three new walk programs under `ProjectFortress/tests/` as candidates under both libraries (`explorations/coordinator/tools/suite-compiled/run.sh`, its header), and none of the listed programs is declared leaving.

## 4. Where the fix belongs, and the precedent

`explorations/coordinator/map/spec-to-implementation.md` puts the dotted call's resolution in the checker's `Functionals.scala` and the overloading rules in `OverloadingChecker.scala`; the getter path was a second copy (the probe's `REPORT.md`, "Where getters and setters take a path of their own", `:78-101`). The precedent is the dotted call's own machinery, which already holds every rule that a read and an assignment need (applicability, the most specific candidate, the tie, the type assumption, the recorded arrow). The sites of the defect in the files that the precedent repaired: two pickers in `Common.scala` (`getGetterType`, `getSetterType`), one in `Misc.scala` (`abstractGetter`, the assumption check), one in `OverloadingChecker.scala` (`getterArrow`), and two in `CodeGen.java` (`setterParamType`; `intersectionMethodOwner`'s branch without an arrow through `takesArgumentOf`): six, all deleted, none left. The library follows F-82's form, a declaration on the meet in the providing type: 13 declarations, each in the api and the component.

Lines added and removed (`git apply --numstat`, by area): the checker +100 -132; the code generator +10 -77; the AST, desugarer, factory and printer +36 -12; the error's words +6; so the compiler's hand-written code +152 -221, net -69; the library +31; the generated node classes +189 -88; the tests +361 -21.

## 5. What the specification settles

- A read and an assignment are dotted calls (`field-access.tex:25-27`; `traits.tex:547-575`), so a read through `T extends { A, B }` of a getter declared at unrelated receivers with no more specific one has no statically most applicable declaration: a static error (`Specification/advanced/overloading.tex:67-69`).
- The Meet Rule for Dotted Methods (`overloading.tex:417`) asks for a declaration at the meet of two inherited getters or setters that a trait or object provides.
- R-1535, a dotted call through two bounds whose declarations differ in parameter type with unrelated receivers, is not settled by this patch: the comparison that every dotted call makes accepts it, before and after (`PROTOTYPE.md`, "DR-2"). It stays open.

`grep -rn '~1113\|~1073\|~1524\|~1534' Specification --include=*.tex` prints nothing, and `Specification/appendices/changes.tex` holds no sentence on the choice of a getter or setter (its getter lines name `asRR64` and the conversion getters only). No sentence of the specification is made false.

## 6. Programs run old against new

None by this rung: the section asks none, and the skeptic runs one program on the base's code and on this tree for each reserved point. The probe's programs, before and after, are in `PROTOTYPE.md`, "The programs, before and after" and "The consolidated shape", "The runs" (for example `GmCallTwoBounds`: before, `{ A, B }` accepted and `{ B, A }` typed `Animal`; after, 'Ambiguous getter read T.v: ... ()->Dog; ()->Animal.' at lines 22 and 23).

## 7. The drift check's places

The rung's diff decides the declaration that a read or an assignment runs, a dispatch choice. Its places:

1. `checkDottedCall` (`impls/Functionals.scala:2198-2229`): the one place that chooses a dotted member for a call, a read and an assignment; it writes its choice on `MethodInvocation.overloadingType` and `FieldRef.overloadingType` (`Misc.scala:380`, `Operators.scala:504`).
2. `DesugaringVisitor` (`:417-421`, `:497-504`) copies the arrow; it chooses nothing.
3. `CodeGen.forMethodInvocation` (`:8768-8812`) reads the arrow. `intersectionMethodOwner` (`:9062-9091`) keeps the conjuncts that have the declaring trait's declaration that the arrow names, and casts to the most specific of them or the first: a cast target among conjuncts that share that declaration, the object's own method running by the JVM's dispatch, not a second choice of a declaration.
4. The branch without an arrow (`CodeGen.java:8787-8792`) types a call by its argument's static type. Its comment names the read of a compound assignment to a field, which no program reaches: `AssignmentAndSubscriptDesugarer` rewrites every compound assignment before the checker (`compiler/PreTypeCheckDesugarer.java:111-115`; `Shell.java:380`, `:393`), so the read is a plain field read with its getter's arrow (`CompoundAssignFieldIntersection` passes on the patch). By reading, no getter's or setter's call reaches the branch; no run shows another call that does.
5. `OverloadingChecker.checkProvider`'s three kind sets (`:635-641`): the overloading check, not a call's choice.

Deleted, so no longer places: the pickers, `getterArrow`, `setterParamType` and the owner branch by `takesArgumentOf` (section 1).

## 8. Open rows that cite a file of the patch

`python3 explorations/coordinator/tools/ledger.py find --open --all --cites FILE` over the patch's files prints 205 open rows. Their cited lines, intersected with the patch's hunks (three lines either side), meet ten rows; 31 more cite a file without a line. Why each stays (P-180; fork X3, which fixes no row beyond the section's):

- R-1113, R-1073, R-1524, R-1534: closed by this rung (section 10).
- R-1494 (`OverloadingChecker.scala:211`): a getter beside a method of one name across supertraits; the patch keeps the kinds apart, and rung G of run 2 builds the refusal (fork X15).
- R-813, R-814 (`:252-255` at `c124c6b65`, `importsOnDemand`, now `:339`), R-1439, R-1440 (`:242` at `6cf31b398c`, `tupleParamSpread`, now `:245`), R-545 (`:644-648`, the functional methods' check): line numbers of older commits that now fall near the patch's hunks; the patch does not change `importsOnDemand`, `tupleParamSpread` or the functional methods' check.
- R-1072 and R-1093 name `CodeGen.intersectionMethodOwner` and `typeVariableMethodOwner`: their causes are the checker's `traitTypesCallable` and a bound's own bounds, which the patch leaves; it removes only the two helpers' `domain` parameter.
- R-1071: stays, with a note (section 10).
- R-1535: stays open (section 5).
- The 31 rows that cite `Library/FortressLibrary.fsi` or `.fss`, `RangeInternals.fss`, `CodeGen.java`, `Functionals.scala`, `Misc.scala`, `Operators.scala`, `OverloadingChecker.scala` or `ExprDisambiguator.scala` without a line (R-37, R-50, R-75, R-123, R-147, R-162, R-249, R-305, R-314, R-316, R-353, R-357, R-429, R-797, R-798, R-1070, R-1148, R-1212, R-1217, R-1239, R-1251, R-1294, R-1297, R-1304, R-1346, R-1347, R-1375, R-1389, R-1444, R-1456, R-1474) hold other gaps of those files: a library declaration elsewhere, a construct the patch does not reach, or walk; none is a getter's or setter's choice.
- The other 164 rows, R-1071, R-1072 and R-1093 among them, cite lines outside the patch's hunks.

## 9. Sentences made false

- **The specification:** none (section 5).
- **FACTS:**
  - F-406: "The desugarer makes `c.t := v` the dotted call `c.t(v)`, which carries no arrow, the type that the checker gives every other call, and the code generator passes its value at the setter's parameter type at the receiver's instance (`CodeGen.setterParamType`)." True words: "The checker judges `c.t := v` as a call of the setter `t` with `v` as its argument and records the chosen setter's arrow on the field access (`FieldRef`'s `overloadingType`); the desugarer makes it the dotted call `c.t(v)` with that arrow, and the code generator passes the value at the arrow's domain, as at every dotted call."
  - F-386: "A getter goes to a conjunct whose method of that name takes no argument;" True words: "A getter's or a setter's call goes, as every dotted call, to a conjunct that has the declaration whose arrow the checker records on the field access;".
  - F-81 and F-82 stay true and now reach getters: the compiled checker checks the Meet Rule over inherited getters and setters, and the library declares `holds` and `isEmpty` at their meets.
- **The skill:** none. `grep -rn -i 'Could not assign\|no setter called\|no getter called\|Ambiguous getter\|field access' .claude/skills/ --include=*.md` (sources.md aside) prints only `compiler.md:158`, R-1071's trap, whose message '(Q & {R}) has no getter called d' the patch keeps ("the same 2 errors", `PROTOTYPE.md`, "The programs, before and after"). `compiler.md`, "The checker's gaps", names no getter's or setter's choice, and no passage names the code generator's choice of a getter's owner.

## 10. Defects and their homes

- R-1113 (both halves): home 1, the tests `XXXTwoBoundsMemberAmbiguousChecker` (the read) and `SetterTwoBoundsOneApplies` (the setter); fixed, the gather closes it.
- R-1073: home 1, `XXXGetterSetterMeetRuleInherited` (`BothShape`, 'Invalid overloading of side in object BothShape'); fixed. Walk's half, walk loading two inherited getters and reading the first of the extends clause ('binder shape side'), is the case of R-735, whose claim names two dotted declarations of one signature from sibling traits: it stays there (R-735's notes are at 698 of 700 characters, so no note is drafted).
- R-1534: home 1, `XXXGetterSetterMeetRuleInherited` (`BothG`'s setters, 'has 3 errors'); fixed.
- R-1524: home 1, `SetterTwoBoundsOneApplies` (`o.v := Cat` on an object receiver); fixed.
- R-1071: home 2, its row, with a note that the shared lookup refuses a method on `self` too (`record.md`).
- R-1535: home 2, its row, open.
- No new defect was measured: this rung ran no program beyond the build and the library order.

## 11. Points to report reached

1. The apply: `git apply --check` exit 0, and the staged diff against the base names the patch's 54 files and no other (section 2).
2. The build: 'BUILD SUCCESSFUL', 'Total time: 59 seconds', both caches started again, the library order's five exits 0 (section 2).
3. The probe's runs cited for this code state (section 3).
4. The rows' notes for the gather (`record.md`): the closes of R-1113, R-1073, R-1524 and R-1534; the note on R-1071; the lines added and removed with the copies deleted (section 4).
5. The drift check's places (section 7).
6. The open rows that cite a file of the patch, each with why it stays (section 8).
7. The sentences of FACTS and the skill made false, with the true words (section 9).
8. A changed line of a test that the team wrote: `ProjectFortress/compiler_tests/XXX6at.test:27-30`, line 29's pinned error respelled from 'Could not assign an expression of type NaturalNumeral[\1,10,3\] to field O.s of type String.' (29:47) to 'Could not check assignment to field O.s / - String->() is not applicable to an argument of type NaturalNumeral[\1,10,3\].' (29:5-49); the refused assignment and the count of 6 errors kept.
9. A library edit inside a checker change: the 13 `holds` and `isEmpty` declarations (section 1), each with walk's body (the probe's `GmRangeIsEmptyWalk.fss` output equal before and after).

Each is reversible; none holds the push.

## 12. Decisions

1. **The patch as one commit, whole, the generated node classes as it holds them.** Ways not taken: the code and the tests in two commits (the section asks one); the generated classes left to the build (the build wrote them equal, `git status --short` empty after it).
2. **The check against the probe's state by the base's history:** every non-record file equal at `059a990bb5` and `cc98657cc4`, and the staged paths equal to the patch's list. Way not taken: building the probe's tree at `059a990bb5` again and comparing trees, which shows the same at more cost.
3. **No test, suite, stage, timing, demo or compiled-suite run** (the section's "No test, suite, stage, timing or demo run again"), over the general order's steps 6, 7 and 10. Way not taken: step 10's list of candidates, which the gate's step 7 runs on the merged tree for the three new walk programs, and for which `programs.tsv` gives no message by which another program could be picked.
4. **`caches-one` left empty after the build.** Filling it runs `OneLibraryComponents.test`, a test that the section does not ask. Way not taken: filling it for the skeptic.
5. **R-1071 takes a note, not a whole new line:** the note fits (notes 698 of 700, the row 1,163 of 1,200; `ledger.py check --rows`: 0 fail). Way not taken: a whole new line that cuts the history sentence and moves the cause to the shared lookup's place.
6. **R-1113's close names one test, the other in its note**, since `ledger.py close` takes one `--test`. Way not taken: two closes of one row.
7. **Walk's half of R-1073 left to R-735**, whose claim covers it. Ways not taken: a note on R-735, which has no room; a new row, which would hold R-735's case twice.
8. **No FACTS edit:** the corrections of F-406 and F-386 are handed over (`record.md`), as the brief asks.
