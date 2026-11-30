# Skeptic of rung K, rung-checker-small-defects (climb batch 37)

Head judged: eaa269f9e703878075c4e6fadeb4c565cc4160a4, the worker's last commit. One launch of the skeptic worked the rung. REPORT.md and record.md were on the branch already, so the first step wrote nothing and made no commit.

## What I checked

- **The diff, line by line** (`git diff 44f8a2e307...eaa269f9e7`), against the section, `Specification/basic/components/source-code.tex`, "Export Statements", P-173 and forks K1 and K2. Each of the seven fixes does what REPORT.md says, in its named function:
  - `ExportChecker.scala`: the getter and setter match (`fieldByAccessors`, `standsForField`, `isGetterFor`, `isSetterFor`, called from `handleOne` and `allAbstractsMadePublic`) skips a `hidden` field, and takes a getter or a setter whose modifiers are exactly `getter` or `setter`, so a private one does not satisfy a field, as the text asks ("no declaration modified by private participates").
  - `equalBoolExprs` compares two `BoolBase`s by value and two `BoolRef`s by name, `SOpArg` compares by `equalIdOrOps`, and `dim` and `unit` arguments stay false (fork K1).
  - `equalOptListParams` adds the names in order; only an object's header calls it.
  - `Functionals.scala`: the `try`, `case` and atomic cases copy their function's nearest case.
  - `Misc.scala:907-908`: dims and types are filled from the same elements, so `dims.isEmpty` holds exactly where every element failed.
  - The worker's deviation, the field match in `handleOne` and `allAbstractsMadePublic` rather than in `equalMember`, is needed: the base run also refused the component's abstract getter ('Asbtract method x ... is not declared in the API', `junit.sh base`).
- **Test first**, in the worker's transcript:
  - The `Expected failure:` line was echoed at 23:20:19 in the call (id ...6S3U5n) that ran `junit.sh base` on the base's code, before the first build at 23:24:31 (id ...bVwJW3, `ant compileAll`). Its run printed the lines that `recordedFailure` quotes, 'Tests run: 16,  Failures: 16'.
  - The second run, `junit.sh base2` at 23:22:05 (id ...QZKzR1), printed 'Tests run: 5,  Failures: 4'. It came after two causes were found and named in REPORT.md: `ExportOprStaticArg`'s syntax error, and the plain refusal tests that are red on any static error.
  - The three tests added after a fix (`NumeralTryAfterDeclarationCompiled`, `TryAtomicExprNumeralArms`, `AtomicExprNumeralBody`) were seen failing through `old-fortress.sh ... junit`.
  - `XXXExportSettableFieldGetterOnly` and `XXXExportBoolStaticArgDiffers` assert refusals that the base gives too, so they have no failing run. The first was shown red once with its key changed.
  - The last passing run is `ant testQuick`, started at 23:46:27, after the last change of code (724431766b, built before `junit.sh r1129` at 23:39:48).
- **The stages.** The worker's count stage started at 23:40:34 and its distance stage at 23:43:10, both after the last change of code. Its files under `tmp/rung-checker-small-defects/` hold `#total 0` and `#crash none`. `distance/compare.sh explorations/compile-ladder/climb-batch-36b/gate/distance.txt tmp/.../distance-postedit.txt` prints 'DISTANCE SAME   0', and the gate's table differs only in `#seconds` and `#machine`. So no object of the library names a value parameter otherwise in its api than in its component, and row 839 stays small (fork K1).
- **The checker's time, my own count runs**, one session, base build first, then the worker's head, each `time nice -n 19 explorations/coordinator/tools/checker-count/run.sh`:
  - base 1m57.698s, at load 0.94;
  - head 2m0.672s, at load 2.58;
  - the worker's runs: base 1m55.636s and change 2m11.211s. The times are of the same size.
  - The two tables are equal (`diff` prints nothing), and each equals the worker's `checker-count-postedit.txt`. The `run.txt` files are equal after each tree path and scratch path is replaced by one word: base against head, head against the worker's `cc-post/run.txt`, and base against the worker's base.
- **The specification.** `grep -rn '~842\|~768\|~839\|~1074\|~1075\|~1043\|~1129' Specification --include=*.tex` prints nothing on the head. The two sentences of `changes.tex` that were taken out (rows 839, 842), and the clause of rows 1074 and 1075, are false after the fixes. The sentences around them stay whole.
- **The FACTS quotes of record.md** (F-282, F-288, F-294, F-297, F-374, F-380): each is in `explorations/coordinator/FACTS.md` word for word (`grep -cF` prints 1 for each).
- **The provenance lines.** These were opened with `sed -n` and say what REPORT.md claims:
  - `slice-3.md:57,65,67` and `slice-6.md:62,68,69,88` are the seven rows' lines of the triage;
  - `FileTests.java:383-386` is the `anyFails` test;
  - `Compiled6.bh.fss:15` is `setter m(new_m:ZZ32):()`;
  - `ExportChecker.scala:863`, `:674` at the base;
  - `Misc.scala:917` at the base is `return expr`.
- **Competing names.** No other `.fss` or `.fsi` in the test corpora declares a component or api of the 16 test names. No file under `src/` outside `ExportChecker.scala` names its new helpers.
- **The team's tests.** Every renamed or edited test was added by the revival (`git log --diff-filter=A`, 2026-10-17 to 2026-11-17), so no team test's checked value or pinned message changes.

## My programs, old against new

They are under `tmp/rung-checker-small-defects/skeptic/p/`. Each was compiled and run with the rung's build (`bin/fortress`, private caches) and with the old code (`old-fortress.sh /home/user/fortress-base37 .../tmp/old-caches`), at FORTRESS_THREADS=1 unless named. Logs: `diff1.log` to `diff4.log`.

| program | old compiled | new compiled | walk (old = new) |
|---|---|---|---|
| `SkAcc` + `SkAccUse`: an api's field met by a getter, and a settable field met by a getter and a setter; the client writes `c.n := 5` | 'due to different field area', 'different field n' | 'area  9', 'n  5', 'PASS' | — |
| `SkWrongTy`: a getter of another type, `ZZ64` for `ZZ32` | 'different field x' | 'different field x' | — |
| `SkBoolRef`: `f[\bool b\](x: Flag[\b\])`, a `BoolRef` | 'does not define all declarations' | compiles; its run stops 'NoClassDefFoundError: true$RTTIc', row 763, as `SkBoolLocal` does on both codes without an api | 'f 1' |
| `SkOprDiff`: `Opd[\-\]` for `Opd[\+\]` | refused | refused | — |
| `SkNames` + `SkNamesUse`: equal names, a generic object | 'y  2  v  7' | 'y  2  v  7' | — |
| `SkAtomicUntyped`: `x = atomic 3` and an atomic `if` of numerals, untyped | 'Error trying to close method scope.' | 'x  3  z  1', at 1 and 4 threads | 'x 3 z 1' |
| `SkAtomicTuple`: `(a, b) = atomic if g > 0 then (1, 2) else (3, 4) end` | 'but left-hand side is a tuple of 2 variables' | **the same refusal on the worker's head**; 'a  1  b  2' after my fix, at 1 and 4 threads | 'a 1 b 2' |
| `SkAtomicDoTuple`: the same over `atomic do ... end` | 'a  1  b  2' | 'a  1  b  2' | — |
| `SkAtomicTupleTyped`: the same at `(ZZ32, ZZ32)` | 'Error trying to close method scope.' | 'a  1  b  2' | — |
| `SkMultiCatch`: two catch clauses, tuples and numerals | refused, a tuple of 2 variables | 'a  1  b  2  x  7' | 'a 1 b 2 x 7' |
| `SkCaseNoElse`: a `case` of tuples without `else` | refused | 'a  3  b  4' | 'a 3 b 4' |
| `SkBigTry`: `try 3000000000 catch ... => 5 end` | 'NaturalNumeral cannot be written' | 'x  3000000000', a `ZZ64` | 'x 3000000000' |
| `SkTupleTypes`: tuple branches of two types | refused | refused (`same` fails), as the `if` case | — |
| `SkFinally`, `SkFinallyTyped`, `SkFinallyVar`: a `try` with `finally` | 'Right-hand side has type OR((),ZZ32), but declared type is ZZ32.' | the same | 'fin', 'x 4' |
| `SkArr2`, `SkArrRows`, `SkArrMix`: two failing elements, two rows, one failing element beside a numeral | 'head of empty list' (`Misc.scala:907`), all three | each element's 'Could not check call to function g' and 'Type CompilerLibrary.Array is not available.' | — |

## Findings and fixes

1. **A defect of the change: `tupleJoin` had no atomic case** (`Functionals.scala:1405-1406` on the worker's head, the `SDo` case). The rung's atomic cases went into `numeralResult`, `joinNumerals` and `joinInto`. The fourth numeral join, which carries an untyped tuple binding, still refused an atomic expression of numeral tuples, where `atomic do ... end` binds (`SkAtomicTuple` against `SkAtomicDoTuple` above).
   - The rule: P-173, "where nothing fixes one, into the machine default", and fork K2, "take an atomic and a `tryatomic` expression to their body, as they take `SDo`". `tupleJoin` takes `SDo`.
   - The test, first, as new cases of the tests of their kind. `NumeralTupleBranchesUntypedCompiled` gains `(p, q) = atomic if k > 0 then (9, 10) else (11, 12) end`. `TryAtomicExprNumeralArms` gains `(a, b) = tryatomic if g > 0 then (1, 2) else (3, 4) end`; it is a typecheck test, since row 353 stops `tryatomic` in the code generator. Each comment line names the new case.
   - The failing run, on the worker's head before my edit:
     - echoed: "Expected failure: on the worker's head eaa269f9e7, NumeralTupleBranchesUntypedCompiled red, its link refused at the atomic binding 'but left-hand side is a tuple of 2 variables'; TryAtomicExprNumeralArms red, its typecheck refused the same at the tryatomic binding; XXXTryFinallyValueCompiled green, ..."
     - then `ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh skhead ProjectFortress/compiler_tests NumeralTupleBranchesUntypedCompiled.test TryAtomicExprNumeralArms.test XXXTryFinallyValueCompiled.test`, which printed:

           ProjectFortress/compiler_tests/NumeralTupleBranchesUntypedCompiled.fss:20:5-58:
               Right-hand side has type OR((NaturalNumeral[\2,10,11\], NaturalNumeral[\2,10,12\]),(NaturalNumeral[\1,10,9\], NaturalNumeral[\2,10,10\])), but left-hand side is a tuple of 2 variables.
           ProjectFortress/compiler_tests/TryAtomicExprNumeralArms.fss:11:3-56:
               Right-hand side has type OR((NaturalNumeral[\1,10,3\], ...)), but left-hand side is a tuple of 2 variables.
           Tests run: 4,  Failures: 3,  Errors: 0

   - The fix, commit 170010fb1b: an `SAtomicExpr` and an `STryAtomicExpr` case in `tupleJoin`, built as its `SDo` case, passing to the body (`Functionals.scala:1407-1410`).
   - Ways listed: the case in `tupleJoin` (taken); a rewrite of the atomic expression into a `do` before the joins (not taken: it changes the tree that the code generator sees); a row and no fix (not taken: the repair owes the site).
   - Built once: `ant compileAll`, then the library order, 'BUILD SUCCESSFUL'.
   - The passing run: `junit.sh skfix` over the two tests and seven neighbours printed 'OK (15 tests)'.
   - The whole suite after my last fix, on 0d5bdd3bf6, whose code is 170010fb1b's:
     - `nice -n 19 ant testQuick` printed '[junit] Tests run: 86, Failures: 0', 'Tests run: 263, Failures: 0', 'Tests run: 1866, Failures: 0, Errors: 0', 'BUILD SUCCESSFUL';
     - `nice -n 19 ant testOneLibrary` printed 'Tests run: 62, Failures: 0, Errors: 0', 'BUILD SUCCESSFUL'.
   - Settled by P-173's sentence above. The worker's report gives fork K2's list of three functions, not a reason for the refusal.
2. **A defect my programs measured, outside the rung: a `try` with a `finally` clause is typed with the finally block's `()`** (`impls/Misc.scala:822-826`, the team's comment at `:786`, "the resulting type is the join of try, catches, and finally"). Even `x: ZZ32 = try four() catch e Exception => five() finally () end` is refused. `try.tex`, "Try Expressions", settles it: the finally block's type "must be ()", and the `try` completes "with the provisional value of the try expression". Walk prints 4.
   - Home 2: the expected failure `compiler_tests/XXXTryFinallyValueCompiled`, commit cf440893a7. The harness gives 'Saw expected failure' as it stands (`junit.sh skhead`). Changed for one run to a text that the refusal does not print, then restored, it gives 'Saw failure, but did not satisfy compile_err_contains', 'Tests run: 1,  Failures: 1' (`junit.sh skred`).
   - Row NEW-K-1 in record.md, which `ledger.py check --rows` passes. The fix is in `Misc.scala`'s `try` case, which the section does not give the rung.
3. **A correction: record.md** (commit 0d5bdd3bf6). Finding 4 and the second FACTS entry name the atomic cases of `tupleJoin`, the F-380 replacement names a `try` without `finally`, and the Ledger section gives NEW-K-1.

## Where I differ from REPORT.md

- REPORT.md's "Defects and their homes" leaves out NEW-K-1 and the missing `tupleJoin` case. Both are above, and REPORT.md stands as the worker wrote it.
- REPORT.md's line on the precedent, "the atomic cases follow it in three of them, as fork K2 asks", is now four of four.
- The stages' tables in REPORT.md are those of the worker's head. Its code differs from the landing code by my `tupleJoin` cases. No stage ran after my fix, as the brief asks: the gate's tables on the merged tree are the record.

## Verdict

Approved. The seven rows are fixed as the section and forks K1 and K2 give them, each with its test seen failing first. My fix completes row 1043's atomic cases in the fourth join; it is settled by P-173 and fork K2. NEW-K-1 is recorded for the gather.
