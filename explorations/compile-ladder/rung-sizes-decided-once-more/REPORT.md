# Rung Z3, climb batch 42c: sizes decided once more

- problem: ledger R-1539, R-1563 and R-1564 (`explorations/fortress-gap-ledger.md:329`, `:330`, `:331`), and run 2's skeptic finding Z2.skeptic.3 on the size read as a value (`ProjectFortress/src/com/sun/fortress/runtimeSystem/MethodInstantiater.java:226`, `compiler/runtimeValues/FZZ32.java:36` at the base)
- spec: `Specification/basic/trait-parameters.tex`, "Where Clauses" and "Nat and Int Parameters"; the Appendix I entries on the size conditions, `Specification/appendices/changes.tex:7422-7426`, and on a size's identity, `:4470-4472`
- precedent: `STypesUtil.makeArrowFromFunctional`'s arrows, which carry a function's or method's size conditions and a constructor's none (`ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:199-215`); run 2's Z2, which made `Naming.sizeOutOfKind` and `Naming.readPostfix` the one fit and the one reader (`ProjectFortress/src/com/sun/fortress/runtimeSystem/Naming.java:1329`, `:1427`)
- deviation: a written constructor call keeps its object's condition at the type's use, as at the base, not at the call (`scala_src/typechecker/impls/Functionals.scala:2454-2467`); `nodes_util/SizeConditions.java`, which the section lists under "Not", is edited at its two display lines only (`nodes_util/SizeConditions.java:174`, `:195`); walk's negative-exponent words give way to `Naming.sizeOutOfKind`'s (`ProjectFortress/tests/NatPowerNegativeExponentWalk.test:1`)
- historical: `ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala`, `ProjectFortress/src/com/sun/fortress/runtimeSystem/MethodInstantiater.java`, `ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/FZZ32.java`, `ProjectFortress/src/com/sun/fortress/runtimeSystem/Naming.java`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/EvalType.java`

One launch worked this rung. The worktree was seeded from `/home/user/fortress-base42c` (exit 0) and its branch pushed. Five commits, one a step: `326143dca7` (step 1, the tests), `e5f4aef072` (step 2, R-1539), `432311bc88` (step 3, the value's fit), `4dd1dc4163` (step 4, R-1564), `eae2497ba5` (step 5, R-1563). Every stage, suite and timing below ran on `eae2497ba5`, the last change of code.

## 1. What changed and why

**Step 2, R-1539.** Written static arguments instantiate a callee's arrow before `Functionals.checkApplicable`, through `STypesUtil.staticInstantiation` (a function or functional method, the `FunctionalRef` check) or `staticInstantiationForApp` (a dotted method), and `clearStaticParams` dropped the arrow's where clause there, so `unmetCondition` found none. `clearStaticParams` takes a flag, `keepConditions` (default false, so its other 25 callers are unchanged): with it, the cleared type info keeps the where clause's comparisons of sizes (`IntConstraint`), which the instantiation's walker then reads at the written arguments (`STypesUtil.scala:486-514`). `staticInstantiation` passes the flag (`:732`, `:747`); `staticInstantiationForApp` passes it always, as its arguments are a dotted call's written ones (`:847`); the `FunctionalRef` check passes it except where the reference names an object, a constructor (`Functionals.scala:2450-2467`). `unmetCondition` then decides each comparison by the shared evaluator as at inferred arguments: closed, it is true or false; open, as `g[\m\]()` inside a generic, it is met only where a clause around states it alike (the default of F-547). Lines: +27 -9 in `STypesUtil.scala`, +9 -1 in `Functionals.scala`.

Two things the first form of the change taught. Measured: keeping the comparisons in every `clearStaticParams` refused the gated `compiler_tests/SizeConditionsCompiled`: its written constructor calls `Word[\b\](v)` and `Word[\b-1\](...)`, inside `Word`'s own coercions and `lowHalf`, met the call's rule ('requires b <= 4, which nothing here states', four errors), where at the base a written constructor call is checked as the use of its type (TypeWellFormedChecker: 'Ill-formed type: Box[\5\] ... does not meet the where clause of Box: 5 < 4.', an open one left to the class loader). So a written constructor call keeps the base's reading, and the keep is asked for at the written call alone. Read in the code, not run: a `bool` constraint, kept, would be substituted and decided (`SizeConditions.decide` of `NOT true` is false), so `f[\true\]()` for `where { NOT p }` would be refused by the checker alone, R-1538's case half fixed on one path, a row beyond the section; it is not kept.

**Step 3, a size read as a value.** The class loader's stamp (`MethodInstantiater.java:227`) and `FZZ32.makeSize` (`FZZ32.java:39`) fit the size to `ZZ32`, whose values are an `int` parameter's, by `Naming.sizeOutOfKind(v, shown, false, true)`; their `bitLength() <= 31` and `> 31` are deleted. Lines: +3 -2 and +5 -2 (an import among them).

**Step 4, R-1564.** `EvalType.forIntArg` evaluates a size by `sizeOf` (`EvalType.java:463-519`): its exact value in a `BigInteger`, each operation by `Naming.sizeOp`; a symbolic size where an operand is symbolic, as before; and only the result is held in a long (`held`, by `longValueExact`), a value beyond a long refused in `sizeOutOfKind`'s words for either kind, as `forIntBase` refused a literal beyond 63 bits. Deleted: the visitor's `longify`, `forIntBase`'s bit-length test, and `forIntBinaryOp`'s recognition of `+`, `-`, ` ` and `^` by their literals, its `addExact`, `subtractExact`, `multiplyExact` and its power loop, and its negative-exponent words. An operation that `sizeOp` leaves uncomputed, a power at a negative exponent among them, is refused as a size of no kind, shown by the one display: 'The static argument 2^-1 is out of range for a nat parameter, whose values are those of NN32, and for an int parameter, whose values are those of ZZ32.' Lines: +50 -57.

**Step 5, R-1563.** `Naming.showSizeOp` and `Naming.showSizeCondition` (`Naming.java:1284-1302`) are the one display of a size operation and of a condition: an operand that is an operation in parentheses, a product as juxtaposition, a power with `^`, a condition's sides bare. `SizeConditions.show` (the checker's and walk's) calls them (`SizeConditions.java:174`, `:195`), its own `operand` deleted; the loader's `readPostfix` builds each operation's shown form by them, `PostfixSize` gaining whether it is an operation (`Naming.java:1393-1415`, `:1437`), and `refusedInstance` joins the sides by `showSizeCondition` (`:1369`), the old parentheses around every operation and the strip of the condition's first and last character deleted; walk's symbolic size takes its name from `showSizeOp` (`EvalType.java:543`), its own `op.equals(" ")` deleted. Lines: +31 -9 `Naming.java`, +3 -8 `SizeConditions.java`, +2 -1 `EvalType.java`.

## 2. The tests: the failing runs and the passing ones

All three tests were written first and seen failing through the harness on the base's code, in runs that ended before the first build of an edit (02:39 UTC; the first build ended 02:47:45, 28 s long).

R-1564, walk (`ProjectFortress/tests/NatBigSizeWalk.fss`, the walk file of the sizes' bounds, F-140's): the echoed line and the run, `harness-one.sh tmp/.../h1 ProjectFortress/tests/NatBigSizeWalk.fss`:

    Expected failure: the harness reports NatBigSizeWalk red (FAILURES!!!, 1 failure): walk stops at Box[\2^63 - 2^63\] with 'The static argument 2^63 is out of range for a nat parameter, whose values are those of NN32, and for an int parameter, whose values are those of ZZ32.', computing 2^63 in a long
    com.sun.fortress.exceptions.ProgramError: ... tests/NatBigSizeWalk.fss:19:22-24:
    The static argument 2^63 is out of range for a nat parameter, whose values are those of NN32, and for an int parameter, whose values are those of ZZ32.
    FAILURES!!!
    Tests run: 1,  Failures: 1,  Errors: 0

R-1539 and R-1563, compiled, `ONE_JVM=1 .../junit.sh base ProjectFortress/compiler_tests XXXSizeConditionWrittenCallRefusedCompiled.test SizeLoaderConditionOperationsCompiled.test`:

    Expected failure: junit reports XXXSizeConditionWrittenCallRefusedCompiled red (the base compiles g[\1\]() with no error, so the expected refusal 'is not applicable: its where clause requires 1 > 1.' is not seen), and SizeLoaderConditionOperationsCompiled red at its run_err_contains key (the base's loader prints 'does not meet the where clause of its type: 3 + 1) < (3 + 1.'): FAILURES!!!, 2 failures
    java.lang.Error: SizeLoaderConditionOperationsCompiled$Two?3,3? does not meet the where clause of its type: 3 + 1) < (3 + 1.
    1) ProjectFortress/compiler_tests/SizeConditionWrittenCallRefusedCompiled(...CommandTest)junit.framework.AssertionFailedError: Saw wrong failure. compile
    2) ProjectFortress/compiler_tests/SizeLoaderConditionOperationsCompiled(...TestTest)junit.framework.AssertionFailedError: TestTest ...
    Tests run: 4,  Failures: 2,  Errors: 0

The written-call program was then widened to the dotted method and the functional method, which the change also reaches (the base compiles and runs all three, printing 1, 2, 3), and the widened test was seen failing on the old code, `old-fortress.sh /home/user/fortress-base42c tmp/old-caches junit .../XXXSizeConditionWrittenCallRefusedCompiled.test`:

    Expected failure: on the old code, junit reports XXXSizeConditionWrittenCallRefusedCompiled red (FAILURES!!!, 1 failure, 'Saw wrong failure'): the base compiles g[\1\](), O.m[\2\]() and fm[\3\](P) with no error
     Saw failure, but did not satisfy compile_err_WImatches; expected
    FAILURES!!!
    Tests run: 1,  Failures: 1,  Errors: 0

The first `XXX` test the rung adds, shown red on a deliberate fix (every condition met at `g[\2\]`, `O.m[\3\]`, `fm[\4\]`, then restored), `junit.sh deliberate ... XXXSizeConditionWrittenCallRefusedCompiled.test`:

    Expected failure (the deliberate fix): junit reports XXXSizeConditionWrittenCallRefusedCompiled red, since every condition holds at g[\2\], O.m[\3\] and fm[\4\] and the program compiles
    1) ...SizeConditionWrittenCallRefusedCompiled(...CommandTest)junit.framework.AssertionFailedError: Saw wrong failure. compile
    Tests run: 1,  Failures: 1,  Errors: 0

The passing runs, after the last change of code (`eae2497ba5`, its build and library order ended 03:05:44): the compiled size family, 23 test files, `ONE_JVM=1 junit.sh fam5 ProjectFortress/compiler_tests <the *SizeCondition*, SizeLoaderCondition*, NatRtBigSize, IntArithBeyondRun, NatArithBeyondRun, SizeAsValue*, XXXNatArith*, XXXNatRangeChecker files>`: `OK (38 tests)`, its loader line 'SizeLoaderConditionOperationsCompiled$Two?3,3? does not meet the where clause of its type: 3 + 1 < 3 + 1.'; walk's size family, 32 programs with their 12 key files, `harness-one.sh tmp/.../h5 <...>`: `OK (32 tests)`, NatBigSizeWalk printing '4294967295', '3000000000', '0'. The suites below hold all of them again.

**Step 3, no test first.** A consolidation: the fit is the same set of values (an `int` parameter's are `ZZ32`'s). What shows the goal met: no `bitLength` test of a size read as a value is left (`grep -rn bitLength ProjectFortress/src/com/sun/fortress/runtimeSystem ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/FZZ32.java` prints only `Naming.java:1330-1331`, `sizeOutOfKind` itself), and the gated tests at the bound pass on the step's code, `ONE_JVM=1 junit.sh bound3 ProjectFortress/compiler_tests NatRtBigSize.test IntArithBeyondRun.test NatArithBeyondRun.test SizeAsValueOverflowCompiled.test`: `OK (11 tests)`, NatRtBigSize printing 2147483647, 2147483648, 3000000000, 4294967295, PASS; SizeAsValueOverflowCompiled PASS.

The class files of four programs that the change accepts, compiled with the old code and the change (`jarcmp.py tmp/.../jc/old tmp/.../jc/new`): 'TOTAL jars 4, entries 63, classes 41, jars differing 0' (`SizeConditionsCompiled`, `CtorInferredOpenOwn`, `CtorWrittenOpenOutside`, `WrittenPass`, the last with passing written calls), and of `WrittenAllPass`, the test's program at `g[\2\]`, `O.m[\3\]`, `fm[\4\]` (it prints 2, 3, 4): 'TOTAL jars 1, entries 19, classes 15, jars differing 0'. The kept comparisons reach no class file.

## 3. Where the fix belongs, the precedent, and the ways

`map/spec-to-implementation.md` and the record place the size conditions in `nodes_util/SizeConditions.java` (the shared evaluator), the checker's `Functionals.unmetCondition`, walk's `EvalType`, and the run time's `Naming` (F-547). The precedent for one place is Z2's: `sizeOutOfKind` and `readPostfix`, with their callers. In `STypesUtil.scala`, `clearStaticParams` has 25 callers besides the written calls (the type schemas, inference, overloading, the code generator); the flag leaves them as they were.

Ways for R-1539, and the one taken (decision 1 below): the comparisons kept by every `clearStaticParams` (measured: refuses a gated program, and moves every instantiated arrow of a program with conditions); the condition decided in the `FunctionalRef` check before the candidates are formed (a second decision beside `unmetCondition`, with its own words); the written arguments carried to `checkApplicable` in `PreAppCandidate` (a case class matched at many sites); the flag, taken.

## 4. What the specification settles

`basic/trait-parameters.tex`, "Where Clauses": a where clause's constraints must hold at the static arguments, whether written or inferred; P-151 checks a function's or method's condition at the call. Walk refused the written call already. "Nat and Int Parameters" gives a size's kinds; a size's operations are static expressions, computed exactly (`constant.tex`, "Static Expressions"), which walk now does on the way.

## 5. Programs run, old code against new

Each under `old-fortress.sh` and the rung's build, with `timeout -k 5 100`:

| program | old compiled | new compiled | walk |
|---|---|---|---|
| `g[\1\]()`, `O.m[\2\]()`, `fm[\3\](P)` (the test) | compiles, prints 1 2 3 | refused, 3 errors 'requires 1 > 1.', '2 > 2.', '3 > 3.' | refuses 'Function g is not applicable: its where clause requires 1 > 1.' |
| `g[\2\]()`, `h[\3\]()` stating `m > 1` (WrittenPass) | runs 2 3 PASS | compiles, same classes | runs |
| `h2[\nat m\]() = g[\m\]()`, no clause (WrittenOpen) | compiles, runs 3 | refused 'm > 1, which nothing here states' | runs, prints 3 |
| `Box[\5\](Vec[\5\](0))`, `where { k < 4 }` | 'Ill-formed type: Box[\5\]' | the same | not run |
| `mk[\nat j\] = Box[\j\](v)` (written, open) | compiles | compiles | runs |
| `mk[\nat j\] = Box(v)` (inferred, open) | refused 'j < 4, which nothing here states' | the same | runs |
| `Box(Vec[\5\](0))` (inferred, closed) | refused '5 < 4' | the same | not run |
| `Box(v)`, `Box[\k\](v)` in `Box`'s own method | compiles | compiles | not run |
| `SizeConditionsCompiled` | compiles | compiles, same classes | (its walk twin runs) |
| `g(x)` in `Box`'s coercion, stated by `Box`'s where (CoerceOwnHypothesis) | refused 'k < 4, which nothing here states' | the same | runs, prints 3 |

The reserved points: WrittenOpen is a size that the checker now refuses and walk runs (point 3 below). Walk now accepts `Box[\2^63 - 2^63\]`, which the compiled path ran already, so there the paths now agree; no size that walk accepted is refused by it now, since its change only computes on the way what it refused before.

## 6. The stages and the checker's time

Machine: nproc 4; model name Intel(R) Xeon(R) Processor @ 2.10GHz, cpu family 6, model 207, cpu MHz 2100.000; booted 2026-12-19 23:45:30; openjdk 25.0.5.1; FORTRESS_THREADS=1.

The count stage, timed (`time explorations/coordinator/tools/checker-count/run.sh ...`): `base`, on the base build `/home/user/fortress-base42c`, before the first edit of the checker, load 0.13 at start: real 1m33.058s. `change`, on `eae2497ba5`, load 2.98 at start (other agents' runs), into `tmp/rung-sizes-decided-once-more/checker-count-postedit.txt`: real 2m2.692s. A smoke test; not several times, under three times the load.

    diff tmp/count/base.txt tmp/rung-sizes-decided-once-more/checker-count-postedit.txt      (nothing; exit 0)
    diff <base run.txt, paths replaced> <change run.txt, paths replaced>                     (nothing; exit 0; 34 lines each)
    diff explorations/compile-ladder/climb-batch-42b/gate/checker-count.txt tmp/.../checker-count-postedit.txt   (nothing)

Both tables: every api 0, `#total 0`, `#locations 0`, `#crash none`.

The second pass: a JFR profile of the count stage on the change, untimed (a copy of `run.sh` with `-XX:StartFlightRecording=filename=...,settings=profile` after `java`), 7,304 execution samples: 0 with `sizeComparisons`, `staticInstantiationForApp`, `unmetCondition` or the constructor test on the stack; `clearStaticParams` on 326 stacks, its callers' at the base too, which the change gives one boolean test; the top self frames the generated walker's, `Walker.walkCases7$` 9.30%, `walkCases5` 4.18%, `walkCases4` 3.44%, `walkCases2` 3.34%, `List.prependedAll` 3.34%. No gain in the change's code, so the pass changed nothing, and `change`'s results stand for `pass`'s; no memo was added, so no audit.

The distance stage, on `eae2497ba5` (`explorations/coordinator/tools/distance/run.sh tmp/.../distance-postedit.txt tmp/.../dist-post`), 188 s: `#total 0`, every kind 0, `#crash none`. `explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-42b/gate/distance.txt tmp/.../distance-postedit.txt`:

    DISTANCE SAME   0

No site moved: `dist-post/errors.tsv` holds its header alone, as `explorations/compile-ladder/gate/distance-sites.tsv` does.

Fork X29: no declaration of either library declares a size condition (`grep -rn -E 'where \{[^}]*(<|>|<=|>=|=)' Library ProjectFortress/LibraryBuiltin` prints two comments), so the written call's check meets none, and the stages show none.

## 7. Suites

The change edits the checker's Scala, walk's Java, code both paths run (`nodes_util/SizeConditions.java`'s display) and the run time, so the three suites ran, one at a time, each once, on `eae2497ba5` after its build (the build kept both caches folders: 'Caches ... kept'):

    ant testQuick         BUILD SUCCESSFUL, Total time: 10 minutes 52 seconds
        compiler      Tests run: 1692, Failures: 0, Errors: 0
        library       Tests run: 69, Failures: 0, Errors: 0
        othercompiler Tests run: 105, Failures: 0, Errors: 0
    ant testOneLibrary    BUILD SUCCESSFUL, Total time: 17 minutes 31 seconds
        onelibrary    Tests run: 892, Failures: 0, Errors: 0
    ant testSystem        BUILD SUCCESSFUL, Total time: 7 minutes 21 seconds
        shards        Tests run: 268, 274, 272, 275 (1,089), Failures: 0, Errors: 0

The demo driver, after the last edit of walk, on `eae2497ba5` (`bash tmp/run-demos.sh tmp/demos`, 03:48 to 04:24 UTC): 'demos: 52 run, 52 reached their end'.

The class loader's change is a message's words and a fit of the same values; no transaction, mutable state or first load of a class changes, so the four-thread atomic runs are not asked.

## 8. The interpreter's suite on the compiled path

The change is on the compiled path (the checker and the class loader), and no program that `explorations/compile-ladder/gate/suite-compiled.tsv` does not hold can pass by it: the checker change only refuses more (a written call whose condition fails or is open and unstated), the value's fit decides the same values, and the loader's display changes the words of a run that fails already. `explorations/compile-ladder/suite-compiled-2026-11-24/programs.tsv` gives no unlisted program of `tests/` that stopped at a written call's condition or at the loader's words: its size programs stopped at the run (`NatBigSizeWalk`, `NatArithPowerWalk`: a size above 2^31 read as a value raises `IntegerOverflow` compiled, F-140), at the type check, or at the link. So the list of candidates is empty and `suite-compiled/run.sh` was not run; nothing is added to the list. The listed programs are the gate's step 7's.

## 9. Sentences made false

Specification (`grep -rn '~1539\|~1563\|~1564' Specification --include=*.tex` prints one line, `Specification/appendices/changes.tex:7426`):

- `Specification/appendices/changes.tex:7421-7426`, the Effect of the size conditions' entry: "and the compiled type checker refuses as the paragraph says, except at a call whose static arguments are written: it accepts g[1]() for g[nat n](): ZZ32 where {n > 1}, and the compiled program runs, where the interpreter refuses the call (row~1539 of the revival's gap ledger)." False now: the checker refuses that call ('is not applicable: its where clause requires 1 > 1.'). True words: "and the compiled type checker refuses as the paragraph says, also at a call whose static arguments are written; at a constructor call whose static arguments are written, it decides the object's condition as at a use of its type."
- `Specification/appendices/changes.tex:4470-4472`, "The interpreter computes a sum, a difference, a product and a power exactly when it instantiates a type, refuses a power at a negative exponent, and refuses a size outside its kind." Was false at the base on the way (R-1564), true now; no edit.

FACTS (quoted in `record.md` with the words that make each true): F-140's limits sentence on walk's long and on the value's two bit-length tests, and its "or under walk an operation beyond its long"; F-547's "The checker decides at a call whose static arguments it infers, at a type's use and at every coercion" and its limits on R-1539 and R-1563.

The skill (`.claude/skills/fortress-repo/references/compiler.md`, "The checker's gaps", Sizes): "The checker checks a size condition or equation in three places: a call that infers its static arguments, a type's use and a coercion." and "At a call whose static arguments are written, as `g[\1\]()` for `g[\nat n\](): ZZ32 where { n > 1 }`, the checker does not check the condition. It accepts the call, and the program runs (ledger R-1539)." Both false now; the words in `record.md`.

## 10. Points to report

1. Each test failing on the base and passing after: section 2.
2. Each change by file and member, the copies deleted, the lines: section 1.
3. A size that one path accepts or refuses otherwise after the change (reserved): `h2[\nat m\](): ZZ32 = g[\m\]()` with `g[\nat n\](): ZZ32 where { n > 1 }` and no clause around stating `m > 1`: the checker now refuses it, 'requires m > 1, which nothing here states', walk runs it and prints 3 (`tmp` probe WrittenOpen, section 5). It is the default of record for an open condition at a call (F-547, a worker's default, the curator's to decide), which an inferred call already met (`compiler_tests/XXXSizeConditionOpenCallRefusedCompiled`); the rung extends it to a written call. Reversible.
4. A declaration of either library whose written call the checker now refuses (reserved, fork X29): none (section 6).
5. The gated tests at the bounds on the final tree, and the suites: sections 2 and 7.
6. The count's and the distance's tables against the last landed gate's: equal (section 6).
7. The checker's timing, the tables' diff, the run.txt comparison, the second pass: section 6.
8. The drift check's places: section 11.
9. Open rows that cite the files edited, beyond the section's, and why each stays: section 12.
10. Sentences of FACTS, of the skill and of the specification made false: section 9 and `record.md`.
11. A key respelled: `ProjectFortress/tests/NatPowerNegativeExponentWalk.test:1`, before `load_exception_contains=has the negative exponent -1`, after `load_exception_contains=The static argument 2^-1 is out of range for a nat parameter, whose values are those of NN32, and for an int parameter`; the program and its value unchanged, a revival test.

## 11. The drift check's places

After the change:

- A size's fit to a kind: `Naming.sizeOutOfKind` (`Naming.java:1329`), called by `Naming.refusedInstance`, `TypeWellFormedChecker.sizeOutOfRange` and `sizesReadAsValues`, `EvalType.bindGenericParameters`, `EvalType.sizeOf` and `held`, `MethodInstantiater.visitMethodInsn` and `FZZ32.makeSize`. `grep -rn bitLength ProjectFortress/src/com/sun/fortress` finds no other test of a size: the others are a numeral's or a checked getter's fit (`FZZ.java:51-63`, `IntLiteral.java:268-289`, `CoercionOracle.scala:578-630`, `Functionals.scala:666-667`), a float's (`Numerals.java:568`), `ZZ32.java:61-75`'s long, and `Misc.scala:1030`, which tests that an array literal's written size equals its count of elements (`sz.intValue != n \|\| sz.bitLength > 31`), an equality, not a kind's fit; a move to a comparison of `BigInteger`s would be the batch after's, outside the section. Walk's `held` holds a size in its long by `longValueExact`, the representation's limit that F-140 names, after the value is computed.
- A size's operation: `Naming.sizeOp` (`:1272`), called by `SizeConditions.eval` and `fold`, `Naming.readPostfix`, `Formula.scala:106` and `EvalType.sizeOf`. No other place computes one. Operator literals left: `sizeOp` itself and `showSizeOp`; `NodeUtil.isExponentiation` (`NodeUtil.java:1119-1122`) and `TypeResolver.java:676` recognise `^` and juxtaposition in a type's syntax (an array's exponent, a dimension), not a size's value.
- A condition's display: `Naming.showSizeCondition`, through `SizeConditions.show` and `explain` (the checker's `unmetCondition` and TypeWellFormedChecker, walk's `checkConditions` and `FunctionClosure`) and `refusedInstance`. A size's display: `Naming.showSizeOp`, through those and walk's symbolic size and uncomputed refusal. One other display of a size stays: the general printer of a static argument, `ErrorMsgMaker.forIntBinaryOp` (`nodes_util/ErrorMsgMaker.java:230-232`), which prints a type such as `Box[\k+1\]` in every message, and which the checker's refusal of an uncomputed static argument uses (`TypeWellFormedChecker.scala:186`, `b.toString`); its move to `showSizeOp` reaches every message that prints a type, outside the section: for the batch after.

## 12. Open rows citing the edited files, beyond the section's

`ledger.py find --open --all --cites` on each edited file prints, beyond R-1539, R-1563 and R-1564: for `Functionals.scala` R-506, R-507, R-756, R-764, R-805, R-1007, R-1012, R-1015, R-400, R-1009, R-1286, R-1292, R-1390, R-1535, R-579, R-1017, R-1444, R-1456, R-1008, R-480, R-482, R-1085, R-1298; for `STypesUtil.scala` R-307, R-1465, R-853, R-1306, R-1307, R-1308, R-1492, R-1479; for `MethodInstantiater.java` R-408, R-446, R-1483; for `EvalType.java` R-24, R-26, R-1337, R-1367; for `SizeConditions.java` R-1538; for `Naming.java` none beyond the section's, and for `FZZ32.java` none (the skeptic's correction). Each stays: none is the written call's condition, the size's arithmetic or fit, or the loader's display, and the section fixes no other row (P-180; fork X3). R-1538 gains a note: a written call keeps only the comparisons of sizes, so its `bool` constraint stays undecided there (decision 2).

## 13. Decisions

1. **The written call's comparisons kept by a flag, asked for at the written call alone, a constructor excepted.** Ways not taken: kept by every `clearStaticParams` (refused the gated `SizeConditionsCompiled`, section 1); decided in the `FunctionalRef` check before the candidates (a second decision site beside `unmetCondition`); the written arguments carried in `PreAppCandidate`; a written constructor call decided at the call as an inferred one is (it refuses `Word[\b-1\](...)` in `lowHalf`, a program that walk runs and the base compiles; fork X29's narrower reading, and `makeArrowFromFunctional`'s design, `STypesUtil.scala:199-215`, which decides an object's condition where its type is used). Evidence: section 5's table.
2. **Comparisons of sizes kept, `bool` constraints not.** Way not taken: every condition that `SizeConditions.isCondition` names; it would refuse R-1538's `f[\true\]()` on the checker alone, a row beyond the section, and make the paths differ there.
3. **The constructor test by the trait table** (`traits.typeCons(id)` an `ObjectTraitIndex`, `Functionals.scala:2454-2457`), lazily, only where static arguments are written. Way not taken: a mark on the constructor's arrow, a change of `STypeEnv`.
4. **The value's fit by `sizeOutOfKind` at the `int` kind, no new function.** The brief allowed one beside it for the `ZZ32` reading where its words differ; no words are used (a fitting value is made, an unfitting one raises `IntegerOverflow`), and the sets are equal. Way not taken: `makeSize` made to raise without a test, since the loader reaches it only beyond `ZZ32` (it would leave a public method that fails a fitting value).
5. **Walk holds a size in its long only at the end, by `longValueExact`.** Ways not taken: a fit to either kind before the long (it changes the words of a size between 2^32 and 2^63 from its parameter's kind to either kind's, as `tests/XXXIntBelowZZ32Walk` would show); `IntNat` made to hold a `BigInteger` (a wider change of walk's types).
6. **An uncomputed size under walk shown by the one display with its operands' values** ('2^-1'), not by the written node ('2^e'), so that a negative exponent shows its value as walk's old words did.
7. **The display moved into `Naming`, `SizeConditions.show` calling it.** The loader runs in every program's JVM and reaches no class of `nodes`, so the one display it can call lives in the run time, as `sizeOp` does. Way not taken: the loader's own copy of `SizeConditions.show`'s form, two displays to drift. The section lists `SizeConditions.java` under "Not", for its decisions, `sizeOp` and `sizeCompare`, which this rung leaves; its edit is two display lines and the deletion of `operand`.
8. **Walk's symbolic size named by `showSizeOp`.** Way not taken: its own spelling kept, an operator recognised by its literal for display beside the one display. Its names change from `k+1` to `k + 1`; no key holds one (`grep` of `tests/*.test`).
9. **The written-call test widened to three forms in one program, one key of three lookaheads**, the family's form for one place of check (nine files, one place each); a new file, since the base compiles it, as the section asks.
10. **The walk case in `tests/NatBigSizeWalk.fss`**, F-140's walk test of in-range sizes, the section's "walk family of the sizes' bounds"; way not taken: `tests/NatArithPowerWalk.fss`, the operations' file.

## 14. Defects and their homes

- R-1539: home 1, `compiler_tests/XXXSizeConditionWrittenCallRefusedCompiled` (a compiled refusal, form XXX, fork X18).
- R-1564: home 1, `tests/NatBigSizeWalk`.
- R-1563: home 1, `compiler_tests/SizeLoaderConditionOperationsCompiled`.
- Z2.skeptic.3 (the value's two bit-length tests): a consolidation, no test; the gated tests at the bound.
- NEW-Z3-1, the checker does not hold an object's size condition as stated inside its own coercions as it does inside its methods (probe CoerceOwnHypothesis, section 5): home 3 by fork X18's rule, a row with its probe, the case waiting for its fix's rung; the default of record settles its answer.
- NEW-Z3-2, an object's condition decided at an inferred constructor call, left to the instance at a written one (section 5): home 3 likewise.
- The checker's display of an uncomputed static argument through the general printer (section 11): no defect a program shows (its words are right), a drift place for the batch after.

## 15. Commands worked out

- The JFR profile of the count stage: `sed 's#timeout -k 10 900 java $(grep#timeout -k 10 900 java -XX:StartFlightRecording=filename=$S/prof.jfr,settings=profile $(grep#' explorations/coordinator/tools/checker-count/run.sh > $S/run-prof.sh`, run as `run.sh` is, then `jfr view --width 200 hot-methods`, and `jfr print --events jdk.ExecutionSample --stack-depth 200` counted by a pattern.
- A widened `XXX` test seen failing on the old code: `old-fortress.sh <base build> <tree>/tmp/old-caches junit <tree>/ProjectFortress/compiler_tests/X.test`.
