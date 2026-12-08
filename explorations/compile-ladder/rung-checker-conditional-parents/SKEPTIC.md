# Skeptic of rung C, climb batch 38c: conditional parents, a value trait's extenders, an abbreviated array type in an extends clause

Head judged: `6052801ef4`, the worker's last commit. One launch of the skeptic worked this rung; no earlier SKEPTIC.md was on the branch. The worker's REPORT.md and record.md were already committed (`2db90be4c5`), so the journal step wrote nothing.

## Verdict: approved

The five rows are fixed where the section places them, each with its test seen failing through the harness on the base's code before the edit was built and passing after. One defect of the change, R-1302's readings, is fixed below, test first; its fix is settled by the specification and fork C1. One defect that the rung does not repair, an object expression below a value trait, is filed as NEW-C-1 in record.md. No fix is contested.

## What I checked

1. **The stages.** The worker's tables, read from its files: `count/base.txt` and `count/change.txt` are equal, and equal to `climb-batch-38b/gate/checker-count.txt` ('#total 0', '#locations 0', '#crash none'); `distance-postedit.txt` reads '#total 0', every '#kind' 0, and `dist-post/errors.tsv` holds its header alone. Both stages started after the last code commit, `bea7b62fae` (06:15:28Z): the timed count at 06:15:42Z (call `k3ap3z`), the distance at 06:19:26Z (`wiGPZd`). My own count stage, the reviewer's run of compiler.md, "The checker's time", in one session under `nice -n 19`, the base from the base build and the change from this worktree's build of `6052801ef4` (its classes hold `heldConditionalParents` and the R-1259 message), nproc 4, Intel Xeon @ 2.30GHz, openjdk 25.0.5.1, load at start 4.24 (rungs D and E beside it):

       time explorations/coordinator/tools/checker-count/run.sh $W/tmp/rung-checker-conditional-parents/skeptic/count/$N.txt $W/tmp/rung-checker-conditional-parents/skeptic/count/$N
       base     real 1m51.388s   user 2m2.837s
       change   real 1m54.921s   user 2m5.272s

   The worker's were 1m21.996s and 1m21.016s: the same order of size. My two tables are equal (`diff` prints nothing) and each equals the worker's; my two `run.txt` files are equal after each tree path and scratch path is replaced by one word, and equal to the worker's normalized change output (`cmp` silent).
2. **Test first.** In the worker's transcript: the `Expected failure:` lines echoed before each harness command; R-1240's, R-1252's and R-1259's tests red on `bec5d583c4` at 05:54:12Z (`bAwEnA`, 'Tests run: 4,  Failures: 4'), R-1260's at 05:54:26Z (`L75Gj9`, 'Tests run: 2,  Failures: 2'), both before the first edit (05:55:35Z) and build (05:56:00Z); R-1302's expected failure still green after R-1240's build (05:58:02Z, `7t52im`, 'Saw expected failure'), then promoted and red on that build at 06:01:10Z (`CsGggT`), before its edit (06:01:28Z); R-1252's added held case red on the old code through `old-fortress.sh junit` (06:06:36Z); R-1259's XXX test shown red with `O` declared `value` (06:08:58Z). The passes are in `ant testQuick` (started 06:21:33Z) and `ant testOneLibrary` (06:29:05Z) on `bea7b62fae`, after the last code change. The quoted lines are those of the runs.
3. **The diff**, line by line, against the section, `trait-parameters.tex`, "Where Clauses", `traits.tex`, "Value Traits", `aggregate.tex`, "Array Expressions", P-151 and fork C1. `ancestors` adds the conditional parents whose constraints `holds` decides true, through the subtype relation's own `condition`; `excludesClause` follows the unconditional parents, so its memo stays a function of the type (`TraitTable.scala:116`), and `checkEC` unions the clauses of the held ancestors; `excludesClause` has no other reader. `checkDeclComprises` refuses a declared type without `value` below a value trait in walk's words, and reads each entry through `TypeNormalizer.normalize`. `ExclusionOracle` is constructed by no code (`grep` prints its class line, `ExclusionOracle.scala:48`, and two unused imports). One defect: `checkProvider`'s readings (below).
4. **Precedent.** `withConditionalParents` and `condition` for the parents, `heldFor` for the provider's readings, `FTraitOrObject.enforceValueness` for valueness, the static checker's normalizer for the abbreviation: each followed, as REPORT.md says.
5. **The tests.** One comment line in each file; each citation names a file and a section, except the comment of `OverloadConditionalExtensionChecker.fss`, which R-1302's commit promoted from run 2's test and which cited `overloading.tex` alone: corrected to `advanced/overloading.tex`, section "Incompatibility Rule" (`94458983e7`). The R-1252 test's added case, `f(x: P[\Yes\])` beside `f(x: B)`, is valid by the Incompatibility Rule, `P[\Yes\]` extending `A`, which excludes `B`; the checker accepts it ('compile ... ConditionalParentExcludesChecker OK' in my run below).
6. **My programs**, old code against new, each under `timeout -k 5 120`, the new code from this worktree's build with a private caches folder, the old by `old-fortress.sh` from `/home/user/fortress-base38c` (programs and scripts under `tmp/rung-checker-conditional-parents/skeptic/`). Results in "Programs" below.
7. **Homes.** R-1240, R-1302, R-1252, R-1259, R-1260: home 1. The readings defect: home 1, my test. The object expression below a value trait: home 3, NEW-C-1 (reproducer none: no compiled XXX test passes while the checker accepts a program, as R-1259's own row had none). The prelude's crash on an abbreviated array type in an `extends` entry: R-1087's widened line, checked with `ledger.py find --open` on 'trait table' and 'Array1': no other open row holds it.
8. **Ledger and siblings.** `ledger.py find --open` on 'object expression value', 'non-value', 'value trait' and 'conditional' prints no open row that holds the readings defect or the object-expression case; R-773 and R-774 stay as the section says. The sibling site of R-1259 in the file it edits, an object expression's `extends` entries (`checkObjectExprComprises`, `TypeHierarchyChecker.scala:73-103`), reads no modifier: NEW-C-1. Fork C1 names declared types, so I file it and do not fix it.
9. **The report.** Its five provenance lines, each cited line opened: the ledger lines 412, 413, 414, 291 and 674; `trait-parameters.tex:386-399`, `traits.tex:957-960`, `aggregate.tex:129-137`; `TypeAnalyzer.scala:1010-1029` at `bec5d583c4` (`withConditionalParents`, `condition`), `STypesUtil.scala:1743-1751` (`heldFor`), `FTraitOrObject.java:102-109` (`enforceValueness`), `TypeNormalizer.java:38` (`normalize`); `TypeAnalyzer.scala:1039-1045` and `OverloadingChecker.scala:558-562`; the three historical files exist at `a874948ac`. Each says what the report claims. The cited lines of `StaticChecker.java` (`:189`, `:210`, `:211`, `:219`) and of the record's findings hold what they say.
10. **Competing declarations.** Each test component name the rung adds, and mine, is one file in both corpora; `holds` and `heldConditionalParents` are declared once in `scala_src` (`Functionals.scala:966`'s `holds` is a local function of another class).
11. **Failure mode.** No loud failure became a quiet value. Under the compiler's prelude, a program's abbreviated array type in an `extends` entry now crashes the checker, 'Not in the trait table: CompilerLibrary.Array1', where the base refused it with a wrong message (the worker's probe `AbbrevObjOnly`); the program is invalid there either way, and the crash is R-1087's, which the same type at a parameter type already met.

## Programs

Compiled answers, old code / rung's head `6052801ef4`, then walk where run (the rung changes no walk code):

- `ReadingsA`: `trait G[\T\] extends { A[\T\] where { T extends ZZ32 }, B[\T\] where { T extends Y } }` with `f(x: Z)`, `B` extending `A`'s `f(x: T)`. Old: 'Invalid overloading of f in trait G', rc 255. Head: rc 0. Walk: 'REACHED'. The specification refuses it: where `T extends Y`, `G[\T\]` extends `A[\T\]` through `B`, and `f(x: Z)` and `f(x: T)` neither exclude nor nest.
- `ReadingsB`, the same with the two entries in the other order: old and head both refuse. `ReadingsU` (`G[\T extends Y\] extends A[\T\]`) and `ReadingsY` (only the `Y` entry): old and head both refuse. `ReadingsZ` (only the `ZZ32` entry): old refuses; head compiles and runs, 'A'.
- `ExclTwoLevel` (the conditional parent's own parent excludes `B`) and `ExclGeneric` (a generic conditional parent): old, 'Types P[\String\] and B exclude each other.', rc 255; head compiles and runs '3'. `ExclOtherSide` (`B excludes { A }`): old refuses, head compiles. `ExclHeldRefused` (`object Both extends { P[\Yes\], B }`): both refuse, 'Types P[\Yes\] and B exclude each other.'
- `NVTrait` (a trait without `value` below a value trait), `NVGeneric` (`object O extends T[\ZZ32\]`), `NVIndirect` (through a value subtrait): old rc 0; head 'U: non-value subtype of value type T', 'O: non-value subtype of value type T[\ZZ32\]', 'O: non-value subtype of value type U'; walk the same words. `NVValueOK` (value objects and traits): both rc 0. `NVCond` (`object Q[\E\] extends { T where { E extends Fine } }`): old rc 0, head 'Q: non-value subtype of value type T'; walk prints 'REACHED', since walk checks a generic object only when it is instantiated; the declaration names a value trait, so the head's answer is the specification's.
- `NVObjExpr` (`mk(n: ZZ32): T = object extends T getter f(): ZZ32 = n end`): old and head both type check it and stop at the code generator's wall, 'Can't compile ObjectExpr'; walk refuses it, '*objectexpr_ObjectExpr at NVObjExpr.fss:8.18: non-value subtype of value type T'. NEW-C-1.
- With `FORTRESS_LIBRARY=one`: `AbbrevMatrix` (`Holder[\RR64[2,2]\]` and `Holder[\RR64[2]\]`): old 'Type O excludes Holder but it extends Holder.' twice; head compiles and runs 'matrixvector'. `AbbrevComprises` and its written-out twin `FullComprises` (`trait Holder[\T\] comprises { O }`): both forms refused on both codes for the comprises clause, the old also 'Type O excludes Holder ...' for the abbreviated form only; on the head the two forms agree. `AbbrevTwoEntries`: old 'Type K excludes Holder but it extends Holder.'; the head reaches the overloading check and refuses the program's own uncovered meet, the specification's answer.
- Reserved point, a type of the prelude now refused: `PreludeValue`, which uses the prelude's `Maybe`, `Just`, `Option` and `Some`, compiles and runs on both, printing 'REACHED', 3 and s; the library order compiles each prelude component rc 0 on my build. Reserved point, the distance: my count stage above. A model line: none.

The programs hold no mutable state; the checker's swap of its analyzer is compile-time code. They ran at `FORTRESS_THREADS=1`, the harness at 4.

## The fix

**Skeptic's fix `7530a7e963`: a provider's readings.** `checkProvider` checked the declarations of a name in readings, one for each set of conditional constraints under which the provider reaches a declarer, but skipped a reading whose declarations equalled those of any reading before it, also one whose constraints it does not hold (`OverloadingChecker.scala:579-581` at `6052801ef4`). A declaration that the provider reaches under two constraints, one that makes it exclude a method beside it and one that does not, was checked under whichever came first: `ReadingsA` compiled, `ReadingsB` was refused, and the base refuses both. A reading is now skipped only where a reading whose constraints it holds provides the same declarations (`:579-582`). Settled by `Specification/basic/trait-parameters.tex:389-392` ("the declared trait or object extends the entry's type exactly where the constraints hold") and fork C1 (`explorations/coordinator/CLIMB-BATCH-38.md:703`, "the overloading check of each provider reads a declaration inherited through a conditional parent under that parent's constraints"); REPORT.md states the same rule, "a reading that adds no declaration skipped", which the code did not keep.

Test: `compiler_tests/OverloadConditionalExtensionTwoPathsRefused.fss` with `XXXOverloadConditionalExtensionTwoPathsRefused.test` (`typecheck`, `typecheck_err_contains=Invalid overloading of f in trait G`). On the worker's head, before my edit:

    Expected failure: XXXOverloadConditionalExtensionTwoPathsRefused.test red, 'Saw wrong failure': on the worker's head the program type checks, the reading under T extends Y skipped
    $ ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh skred ProjectFortress/compiler_tests XXXOverloadConditionalExtensionTwoPathsRefused.test
     Saw failure, but did not satisfy typecheck_err_contains; expected
    Invalid overloading of f in trait G
    Tests run: 1,  Failures: 1,  Errors: 0

After the build and the library order, with the rung's four compiler tests:

    $ ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh skfix ProjectFortress/compiler_tests XXXOverloadConditionalExtensionTwoPathsRefused.test OverloadConditionalExtensionChecker.test ConditionalParentExclusionChecker.test ConditionalParentExcludesChecker.test XXXNonValueBelowValueTraitChecker.test
        Invalid overloading of f in trait G:
     Saw expected failure
    . typecheck ProjectFortress/compiler_tests/OverloadConditionalExtensionChecker  OK (time = 317ms)
    OK (6 tests)

The whole suite the fix reaches, once, after it: `ant testQuick` on `7530a7e963`'s code:

    [junit] Tests run: 86, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 139.711 sec
    [junit] Tests run: 263, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 211.399 sec
    [junit] Tests run: 1952, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 601.558 sec
    BUILD SUCCESSFUL

No count or distance stage ran after the fix: the report's tables are those of the worker's head, and the gate's tables on the merged tree are the record.

## Corrections

`94458983e7`: record.md's finding 2 states the readings as the fix leaves them; the R-1259 hand-over's limit says that walk refuses an object expression below a value trait, which REPORT.md's decision 6 left untraced; NEW-C-1 is filed for the gather (linted, '1 rows, 0 fail the template'); R-1302's close names the repair beside `da09461552`; the promoted test's citation names its section.

## Where I differ from the worker's account

- REPORT.md, "What changed and why", item 2, and decision 2 describe the readings as the code at `6052801ef4` did not do them (above).
- Decision 6 leaves object expressions out as "no declared types ... whose walk reading is not traced": walk refuses them (`NVObjExpr`), so the case is a defect of the checker, NEW-C-1, outside fork C1's declared types.

## Points to report

The worker's list stands, with these: the readings repair in `OverloadingChecker.checkProvider` (`:579-582`); the new test `compiler_tests/OverloadConditionalExtensionTwoPathsRefused.fss` with `XXXOverloadConditionalExtensionTwoPathsRefused.test`; NEW-C-1. No path beyond the section's: `explorations/compile-ladder/gate/suite-compiled.tsv` is the worker brief's step 10. Nothing holds the push.
