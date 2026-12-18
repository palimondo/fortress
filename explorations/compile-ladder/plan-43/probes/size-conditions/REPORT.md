<!-- Probe of Step 1 of explorations/reviews/size-conditions-design-2026-12-18.md: one evaluator of size conditions, shared by the checker and walk, lifted out of the numeral coercions into the general handling of where clauses on static parameters. Built 2026-12-18 by an Opus worker in a scratch worktree (/home/user/fortress-sizeprobe, detached at 059a990bb5, seeded from fortress-base42), from main at 8bd26313d2, whose code is 059a990bb5's. No edit of the original tree is committed: the change is size-conditions.patch. Followed up the same day at the curator's word, so that the batch-42 rung that takes Step 1 only applies the patch: the class loader's part, open conditions at coercions, uncomputed conditions at numerals, and the gated tests. -->

# Probe: size conditions, Step 1

## Summary

- **The evaluator works as one generic piece, and the patch is ready for the rung to apply.** One Java class, `nodes_util/SizeConditions.java` (274 lines with comments), decides a size condition at the names that a caller binds: each operation through `Naming.sizeOp`, each comparison, `NOT`, `AND`, `OR`, `IMPLIES` and `=`. The checker and walk both call it; the two numeral evaluators became calls of it. Each place that decides a condition only says which names it binds: about 5 to 40 lines a place. The class loader decides the type's conditions in a small postfix evaluator of its own beside `Naming.foldSize`, from data that the code generator writes.
- **Every part of Step 1 is built,** (a) to (f), with section 8's defaults: conditions at calls, at a type's use and at every coercion in the checker; open conditions at calls and at coercions met only where a clause around them states them alike; conditions not computed at numerals refused; walk deciding at each instance and leaving a failing member unformed; the class loader refusing a `nat` below 0 and a class whose condition fails; the parser taking a bracketed exponent and `<=`/`>=`. Only conditions on `bool` parameters wait, on R-406.
- **22 gated tests, on both paths,** each seen red on the base code and green on the change through the harness ("The gated tests"), and `NatArithBeyondRun` (R-675's reproducer) turned from asserting -1 to asserting the loader's refusal.
- **Cost.** 618 lines added and 87 removed in the source, without the generated parsers: the evaluator 274, the checker +125/-43, walk +89/-34, the code generator and the loader +126/-6, the grammar +4/-4; the tests 486 lines. The count stage's table and output are the same as the base's, and its time within noise (132 s base, 124 s change, measured on the first form of the patch; the follow-up adds no checker work on the library, which holds no size condition).
- **Three defects the design did not know, each fixed in the patch with its test:** the ASCII `<=` and `>=` of a where clause never parsed; walk stopped at load on any trait's or object's size condition ('InterpreterBug: Where clause IntConstraint'); and walk stopped making the word at 0 ('Negative nats are unNATural: -1') because it formed `lowHalf`'s declared type `Word[\0-1\]` as it made the object. So part (e) goes with the word rung or before it, as the design's section 6 provides.

## What was built

Every place is in `ProjectFortress/src/com/sun/fortress/`. The patch, `size-conditions.patch`, applies to `059a990bb5`; it leaves out the two generated parsers (`parser/Fortress.java`, `parser/templateparser/TemplateParser.java`, +109/-3 each), which `ant compileAll` makes again from the `.rats` files.

**(a) One evaluator, `nodes_util/SizeConditions.java`.** `decide(constraint, bindings)` answers TRUE, FALSE, or null where a name is not bound or `sizeOp` does not compute an operation (an exponent above 4096). `firstFalse(clause, bindings)` gives the first false condition; `show` prints a condition at its bindings ('0 > 0'); `bindings(params, args)` reads the sizes that static arguments give nat and int parameters; `substitute` and `alike` compare an open condition with a hypothesis, written alike once numerals are computed (P-55's identity, applied to conditions). The arithmetic is exact: `2^(2^4)` is 65536 whatever `ZZ32` holds.

**(b) The checker decides a condition wherever its sizes are numerals.**

1. *A numeral coercion's clause, with its type's sizes:* `CoercionOracle.whereHolds` binds the coercion's lifted parameters, its type's, to the target's static arguments beside its own. `z: Word[\3\] = 256` is refused: 'The numeral 256 does not meet the where clause of the coercion to Word.'
2. *A function's or method's condition at a call:* the arrow of each declared function, method and functional method carries its declaration's size conditions in its where clause (`STypesUtil.makeArrowFromFunctional`, `conditionsOf`). `Functionals.checkApplicable` decides them at the candidate's static arguments, lifted ones too (`unmetCondition`), and a candidate that fails is not applicable, with a new `UnmetConditionError` (`exceptions/ApplicationError.scala`). A method comes instantiated at its receiver (`DeclaredMethod`'s copy substitutes its whole declaration), so `b > 0` on `Word[\0\]` reads `0 > 0` there with no code of its own: 'Could not check method invocation Word[\0\].lowHalf / - ()->Word[\0-1\] is not applicable: its where clause requires 0 > 0.'
3. *A type's own condition where the type is used:* `TypeWellFormedChecker`, beside its trait constraints and the kind range. It runs before the type check on the written types and after it on the typed tree, so it reaches a declared type, a constructor call and a type that a call computes: 'Ill-formed type: Word[\9\] / Word[\9\] does not meet the where clause of Word: 9 <= 4.' A constructor's arrow carries its object's where clause without the size conditions, so a constructor call is a use of the type, as the design's (b) 3 and (c) say, and the word's own bodies, which make `Word[\b-1\]`, pass.
4. *Every coercion's clause:* the same `whereHolds` already filters every coercion of `checkCoercionTrait`, numeral or not; binding the target's sizes is the whole change. `w: Word[\2\] = Octet(5)` under `where { b >= 3 }` and `w: Word[\4\] = Bytes[\1\](5)` under `where { 2^b = 8 DOT k }` are refused ('Right-hand side has type Octet, but declared type is Word[\2\].'); `Bytes[\2\]` at `Word[\4\]` converts.

**(c) An open condition at a call** is met only where a where clause around the call states it alike (the design's default, section 8, decision 2). The hypotheses are kept in the kind environment: `KindEnv.extend(..., where)` adds the clause's size conditions, and `KindEnv.conditions` lists those of every declaration around (`staticenv/KindEnv.scala`). `lowOf[\nat k\](w: Word[\k\]): Word[\k-1\] where { k > 0 } = w.lowHalf()` passes; without its clause: '... is not applicable: its where clause requires k > 0, which nothing here states.' An open condition at a type's use is left to where the type is made. An open condition at a coercion is met in the same way, else the coercion does not apply (`CoercionOracle.whereHolds`): in `widenAny[\nat k\](o: Octet): Word[\k\]`, `w: Word[\k\] = o` is refused, 'Right-hand side has type Octet, but declared type is Word[\k\].', and with `where { k >= 3 }` it passes.

**A condition not computed at numerals is refused** (the design's (a), last point): where every name of a condition is bound and `sizeOp` still does not compute it, an exponent above 4096, the checker, walk and the loader refuse it as a size power that is not computed is refused (`SizeConditions.unmet`, `explain`): 'Big[\5000\] does not meet the where clause of Big: 2^5000 > 0, which is not computed.'

**(d) Walk decides each condition at its instance,** reading the sizes that the instance binds (`EvalType.sizesOf`, `EvalType.checkConditions`):

- at a generic type's instance, after its sizes are bound (`types/FTypeGeneric.make`): 'Word[\9\] does not meet the where clause of Word: 9 <= 4.';
- at a generic function's instance (`FGenericFunction.Factory.make`, beside `checkWhere`): 'Function halfWidth is not applicable: its where clause requires 1 > 1.';
- at a generic method's instance (`GenericMethod.Factory.make`; no program here runs it);
- in a numeral coercion, with the target's sizes (`Numerals.whereHolds`, reading the target type's environment);
- in a generic coercion, through the instance of its lifted function: `Octet` at `Word[\2\]` is refused.

`BuildEnvironments.processWhereClauses` passes a size condition over instead of stopping on it (`:1074`, `:1105`).

**(e) In walk, a member whose condition fails at an instance is not formed there.** `FunctionClosure.finishInitializing` decides the member's conditions at the instance's sizes; where one fails it evaluates none of the member's declared types and keeps the condition, and a call of the member is refused (`refuseUnmet`, from `MethodClosure.applyMethod` and `applyInnerPossiblyGeneric`): 'Method lowHalf is not applicable: its where clause requires 0 > 0.' So `Word[\0\]` is made, and its `lowHalf` is refused at the call.

**(e) In the class loader, a class is made at a size only where the size fits its kind and the class's own condition holds.** The code generator now tags a `nat` parameter `nat` and an `int` parameter `intnat` in a template's translation data (`NamingCzar.spkTagger`; arguments keep the one spelling), and writes each size condition of a trait's or object's where clause into that data, spelled in postfix as a size is (`NamingCzar.addSizeConditions`, called where `CodeGen` writes the trait's or the object's template; `Naming.XlationData.addSizeCondition`, kept out of the parameter lists). The loader, where it makes any generic instance (`InstantiatingClassloader.readAndExpandGenericThing`), refuses one whose size is outside its kind or whose condition is false or not computed (`Naming.refusedInstance`), with a `java.lang.Error`: '...$Small⟦5⟧ does not meet the where clause of its type: 5 < 5.' and '...$sz64⟦-1⟧...: the static argument -1 is out of range for a nat parameter, whose values are those of NN32, 0 to 4294967295.' A run reaches such a class only from generic code whose open condition the checker left to the instance. The loader checks nothing while it spells a name inside another class's code, so stamping `Word[\0\]`, whose `lowHalf` names `Word[\0-1\]`, still runs.

**(f) The parser.** The exponent of a size is any bracketed size: `MulExpr ::= IntBase (^ IntBase)?` (`parser/MayNewlineHeader.rats:284-290`), so `2^(2^b)` and `2^(b-1)` parse. And `<=` and `>=` in a where clause parse: `lessthanequal = "<=":compOp / ...` (`parser/Symbol.rats:217`, `:219`), where `"<=":op` never matched because `op` never yields a `compOp`. `maxBinaryWordBitLog` is a numeral in the program (`b <= 4`).

### Lines, by area (`git diff --numstat`, the generated parsers left out)

| area | files | added | removed |
|---|---|---|---|
| the shared evaluator | `nodes_util/SizeConditions.java` | 274 | 0 |
| checker | `CoercionOracle.scala` 23/39, `Functionals.scala` 41/0, `KindEnv.scala` 19/3, `STypesUtil.scala` 22/1, `TypeWellFormedChecker.scala` 9/0, `ApplicationError.scala` 11/0 | 125 | 43 |
| walk | `Numerals.java` 19/32, `FunctionClosure.java` 27/0, `EvalType.java` 26/0, `BuildEnvironments.java` 5/2, `FTypeGeneric.java` 5/0, `FGenericFunction.java` 3/0, `GenericMethod.java` 3/0, `MethodClosure.java` 1/0 | 89 | 34 |
| code generator and class loader | `Naming.java` 99/4, `NamingCzar.java` 22/2, `CodeGen.java` 3/0, `InstantiatingClassloader.java` 2/0 | 126 | 6 |
| parser grammar | `MayNewlineHeader.rats` 2/2, `Symbol.rats` 2/2 | 4 | 4 |
| source, total | 21 files | 618 | 87 |
| tests | 10 walk tests (6 with a `.test` file), 12 compiled tests, `NatArithBeyondRun` | 486 | 2 |

The design estimated 200 lines of Scala, 150 of Java in walk and 50 in the loader. With the evaluator counted once and shared, the checker's part is 125 lines, walk's 89 and the loader's with the code generator's 126: the loader's own evaluator is a postfix one, since it holds no syntax tree.

## Results

### The programs (`after/`, `walk-run.txt`, `compiled-run.txt`)

Run with `walkall.sh` and `compall.sh` on the prototype's build (walk with a private caches folder; compiled against the compiler's prelude).

| program | what it does | walk | compiled |
|---|---|---|---|
| `SizeWords` | the word's program: halves down to the word at 0, `lowOf`, the numeral bound at 16 bits, an octet as a 16-bit word | PASS | PASS |
| `SizeWordsZero` | the word at 0 made, `lowHalf` not called | runs, prints 1 | runs, prints 1 |
| `SizeWordsEquation` | two bytes as a 16-bit word, `2^b = 8 DOT k` | refused, 'RHS expression type Bytes[\2\] is not assignable' (R-513, below) | PASS |
| `SizeWordsBound` | 256 at the 8-bit word | refused, 'RHS expression type ZZ32 is not assignable to LHS type Word[\3\]' | 'The numeral 256 does not meet the where clause of the coercion to Word.' |
| `SizeWordsLowZero` | `lowHalf` on the word at 0 | 'Method lowHalf is not applicable: its where clause requires 0 > 0.' | '... is not applicable: its where clause requires 0 > 0.' |
| `SizeWordsNine` | `Word[\9\](0)` | 'Word[\9\] does not meet the where clause of Word: 9 <= 4.' | the same, as an ill-formed type |
| `SizeWordsCallFn` | `halfWidth` (`k > 1`) at k = 1 | 'Function halfWidth is not applicable: its where clause requires 1 > 1.' | '... its where clause requires 1 > 1.' |
| `SizeWordsOctet` | an octet at the 4-bit word, `b >= 3` | refused, 'RHS expression type Octet is not assignable' | 'Right-hand side has type Octet, but declared type is Word[\2\].' |
| `SizeWordsBytes` | one byte at the 16-bit word, `2^b = 8 DOT k` | refused (R-513 refuses every such coercion) | 'Right-hand side has type Bytes[\1\], but declared type is Word[\4\].' |
| `SizeWordsOpen` | `lowHalf` at an open k, no clause stating `k > 0` | runs at k = 2 | '... requires k > 0, which nothing here states.' |

`SizeWordsOpen` is the one difference between the paths that the design's default makes: the checker refuses a program that walk, which runs unchecked programs (P-12), runs at a size where the condition holds. Under P-180 it is not a defect: the checker's refusal is the rule, and walk decides at the instance as it decides a kind.

### The base (`base/`, `base-run-lt.txt`, `base-run-parse.txt`)

On the base code, `SizeWords.fss` and every program with `b <= 4` stop at the parse, 'Syntax Error' at the `4` (`<=` is not parsed), and `2^(2^b)` does not parse either. With the bound written `b < 5` and the numeral bound `v < 2^b`:

- under walk every program stops at load, 'InterpreterBug: Where clause IntConstraint' (`BuildEnvironments.java:1074`);
- without the type's bound (`SizeWordsZeroNoBound`), walk stops making the word at 0, 'Negative nats are unNATural: -1', at `lowHalf`'s declaration;
- compiled: the word at 0 is made and runs; `z.lowHalf()` on it is refused by the kind range, 'Ill-formed type: Word[\0-1\] / The static argument -1 is out of range for a nat parameter'; `z: Word[\3\] = 9` under `v < 2^b` compiles and runs; `Word[\9\]` under `b < 5` compiles and runs (prints 512); a coercion from `Word[\c\]` into `Word[\b\]` is refused, 'Cyclic type hierarchy' (R-1237).

### The gated tests

Walk, in `ProjectFortress/tests/`: `SizeConditionsWalk` (the word's program: halves to the word at 0, `lowOf` under a stated condition, the numeral bound at 16 bits, an octet at the 8-bit word at the boundary of `b >= 3`, `widen` under a stated coercion condition), `SizeConditionComparisonsWalk` (`<=` and `>=` at their boundaries), `SizeConditionTypeLoadsWalk` (an object with a size condition loads), `SizeConditionMemberUnformedWalk` (an object made at a size where a member's type would be ill-formed), and six refusals at load, each with its `.test` key: `SizeConditionNumeralRefusedWalk` ('Type mismatch binding 256'), `SizeConditionMethodRefusedWalk`, `SizeConditionTypeRefusedWalk`, `SizeConditionFunctionRefusedWalk`, `SizeConditionCoercionRefusedWalk` ('Type mismatch binding'), `SizeConditionPowerRefusedWalk` ('which is not computed.').

Compiled, in `ProjectFortress/compiler_tests/`: `SizeConditionsCompiled` (the word's program, with the equation coercion `Bytes[\2\]` at `Word[\4\]`), `SizeConditionComparisonsCompiled`, `SizeLoaderConditionCompiled` (the loader refuses `Small[\k + 1\]` at k = 4 under `b < 5`), and nine refusals, each an `XXX` `.test` file over a plain component, as `NumeralWhereRefusedCompiled` is: `XXXSizeCondition{Numeral,Method,Type,Function,Coercion,Equation,OpenCall,OpenCoercion,Power}RefusedCompiled.test`. And `NatArithBeyondRun`, R-675's reproducer, which asserted the -1 that the loader made, now asserts its refusal (`run_exits_nonzero=true`, `run_out_contains=REACHED`, `run_err_contains=out of range for a nat parameter`); its program prints `REACHED` first. R-675 closes with the rung that lands the patch.

Each was seen red on the base code first (`old-fortress.sh` on `fortress-base42`), then green on the change through the harness:

    Expected failure: walk, base code: the four acceptance tests (SizeConditionsWalk, SizeConditionComparisonsWalk, SizeConditionTypeLoadsWalk, SizeConditionMemberUnformedWalk) stop, exit 1: a Syntax Error at <= in the first two, 'InterpreterBug: Where clause IntConstraint' in the third, 'Negative nats are unNATural: -1' in the fourth; the six refusal tests stop at load with a Syntax Error, not their messages, so the harness reads each red

    ===== tests/SizeConditionComparisonsWalk.fss
    .../SizeConditionComparisonsWalk.fss:5:39:
        Syntax Error
    exit=1
    ===== tests/SizeConditionMemberUnformedWalk.fss
    com.sun.fortress.exceptions.ProgramError: .../SizeConditionMemberUnformedWalk.fss:5:22-25:
    Negative nats are unNATural: -1
    ===== tests/SizeConditionTypeLoadsWalk.fss
    com.sun.fortress.exceptions.InterpreterBug: .../SizeConditionTypeLoadsWalk.fss:5:49-52:
    Where clause IntConstraint at .../SizeConditionTypeLoadsWalk.fss:5.49

Every walk test failed so, except that `SizeConditionPowerRefusedWalk`, which writes only `>`, stopped with the InterpreterBug rather than a Syntax Error; red either way.

    Expected failure: compiled, base code: NatArithBeyondRun runs to its end and exits 0 (red: run_exits_nonzero, run_out_does_not_contain=PASS); SizeLoaderConditionCompiled makes the class at 5 and prints PASS (red); every other new test stops at the parse with a Syntax Error at <= (red: a wrong failure, or no PASS)

    F. run .../SizeLoaderConditionCompiled (437ms) REACHED
    PASS: the class at b = 5 under b < 5 was made
    Failed to satisfy run_out_does_not_contain; expected
    F. run .../NatArithBeyondRun (439ms) REACHED
    -1
    PASS
    Tests run: 21,  Failures: 17,  Errors: 0

(the four commands that passed there are the compile and link of `SizeLoaderConditionCompiled` and `NatArithBeyondRun`, which compile on the base too).

    Expected failure: compiled, base code, the nine XXX refusal tests: each compile stops at the parse (Syntax Error at <=), or for the power test compiles, so no compile_err_contains key is met: red, 9 failures

     Saw failure, but did not satisfy compile_err_contains; expected
    Tests run: 9,  Failures: 9,  Errors: 0

On the change: `harness-one.sh tmp/h1` over the ten walk tests and their six `.test` files, 'OK (10 tests)'; `ONE_JVM=1 junit.sh new ProjectFortress/compiler_tests` over the twelve compiled tests and `NatArithBeyondRun`, 'OK (21 tests)', each `XXX` file 'Saw expected failure'.

Two corrections between the first run on the change and the last: the nine compiled refusal tests were first plain `.test` files, which the harness reads red for any compile that fails; they became `XXX` files, as the folder's other refusals are. And the acceptance tests' `widen` returned its octet as the body, `= o`: the compiled path coerced it at the declared return type `Word[\k\]`, walk did not ('Cannot find definition for method bits given receiver Octet'); both now bind it first, `w: Word[\k\] = o`. Walk's coercion at a generic function's declared return type is a gap of its own, not of this change; it is not in this report's tests.

### The suites, the count stage and the checker's time

The suites, once each on the patch's last code state (the follow-up's), in the worktree (`ant testFast`, then `ant testSystem`, which build first):

- `ant testFast`: BUILD SUCCESSFUL, 24 minutes 55 seconds (the machine was loaded by other work, load average about 11); compiler 2137 tests, library 86, othercompiler 263, onelibrary 243, the misc track's unit tests, 0 failures, 0 errors. The onelibrary track runs because the code generator's `nat` tag changes every jar's translation data.
- `ant testSystem`: BUILD SUCCESSFUL, 9 minutes 33 seconds; shards 266, 261, 266 and 265 tests, 1058 in all (1048 before the ten new walk tests), 0 failures, 0 errors.
- The four-thread atomic runs (`gate.md`), since the change is in the class loader: the gate's loop of 24 programs, each compiled and then run three times at `FORTRESS_THREADS=4`, on the patch's build after the VM's restart (`ant compileAll` kept both caches folders: the build's stamp had not changed). 72 runs, each PASS; no COMPILE-FAILED, NO-PASS or TIMEOUT-TWICE. The same loop on the same build, before the restart, also gave 72 PASS.
- At one thread, since the change is in the class loader (`tests-writing.md`; the harness ran them at four): the loader's two tests and the two compiled acceptance tests, compiled and run directly with `FORTRESS_THREADS=1`. `SizeLoaderConditionCompiled` prints `REACHED` and exits 1 with '...$Small⟦5⟧ does not meet the where clause of its type: 5 < 5.'; `NatArithBeyondRun` prints `REACHED` and exits 1 with '...: the static argument -1 is out of range for a nat parameter, whose values are those of NN32, 0 to 4294967295.'; `SizeConditionsCompiled` and `SizeConditionComparisonsCompiled` print `PASS` and exit 0. Each meets its `.test` keys.

On the first form of the patch, before the follow-up: `ant testSystem` 1048 tests and `ant testQuick` 2468 tests, 0 failures each. No gated test other than `NatArithBeyondRun` changes its verdict: the existing numeral tests, the only gated programs with a size condition, keep theirs under the shared evaluator. Not run: `testSpecData` and the demos (no example of the specification and no demo holds a size condition, by grep).

The count stage (`explorations/coordinator/tools/checker-count/run.sh`), the base from `fortress-base42`, the change from the worktree, one run each: the two tables are equal (total 0, locations 0, crash none), and the two `run.txt` files are equal once each run's tree path is replaced by one word. Time: base 2m12s, change 2m04s, real; within noise. No second pass for speed was made: the change adds, on every arrow made from a declaration, one scan of its where clause for a size condition, and on every kind environment extended with a where clause, one filter; on the library, which has no size condition, nothing more. Each conditioned call costs one evaluation of a few nodes, not measured.

## The design's section 7 questions

1. **Under walk, can a `BinaryWord[\0\]` be made when `lowHalf` declares `BinaryWord[\b-1\]`?** No, on the base code. Walk forms each member's declared types when it makes the object's constructor (`Constructor.finishInitializing` → `FTypeObject.getMembers` → `BuildTraitEnvironment.forFnDecl3` → `FunctionClosure.finishInitializing` → `FTypeGeneric.make` → `EvalType.bindGenericParameters`), and stops: 'Negative nats are unNATural: -1' (`base/SizeWordsZeroNoBound.fss`). And with the trait's own bound, walk stops earlier, at load, on any size condition of a trait or object. So Step 1 (e), with the pass-over in `processWhereClauses`, goes before the word rung (the design's section 6), or into it. With the prototype the word at 0 is made under walk.
2. **On the compiled path, does stamping `BinaryWord[\0\]` spell a name at -1, and when is the class at -1 made?** Stamping the word at 0 does not fail: the base compiles and runs `SizeWordsZero` (prints 1). The class at -1 is not made by that program, since `lowHalf` is not called; R-675 shows that a call that reaches it makes it. The base loader could not refuse it: `nat` and `int` shared the tag `intnat` (`NamingCzar.java:2040-2048`, "nats and ints go with same encoding; no distinction in args"). With the patch the code generator tags a `nat` parameter `nat`, and the loader refuses a class at -1 where it makes it (`NatArithBeyondRun`).
3. **Does the checker refuse `b0.lowHalf` today by the range check?** Yes: 'Ill-formed type: Word[\0-1\] / The static argument -1 is out of range for a nat parameter, whose values are those of NN32, 0 to 4294967295.' (`base/base-run-lt.txt`, `SizeWordsLowZero`). With the prototype, the call is refused first, by its condition, and the range error does not appear.
4. **Does `where { v < 2^(2^b) }` parse?** No, on both paths: 'Syntax Error'. Nor does `b <= 6`, which the design did not expect: only `<`, `>`, `=`, `LE`, `GE`, `≤` and `≥` parse there.
5. **Does `w: BinaryWord[\3\] = 256` pass on both paths?** On the base, with the bound that parses (`v < 2^b`), the compiled path accepts `9` at the 3-word and runs it; walk stops at load on the type's bound before it reaches the numeral. With the prototype both paths refuse 256 at the 8-bit word.

## Not built

- **Boolean static parameters** read null (R-406), so a condition on one is open: at a call it is met only where a clause around states it alike; at a type's use it is left to the instance, where walk and the loader also leave it open.
- **Inherited members at a subtype's instance** (the design's (b) 2, `ZZ64 extends BinaryWord[\6\]`) and a functional method's condition are not exercised by these tests; the arrow of a functional method carries its conditions as a method's does.
- **The specification's text** (the design's (g)) is not written: the Appendix I entry, the grammar's exponent and `<=`, and the chapter's `maxBinaryWordBitLog`.
- **The loader decides comparisons only,** not a boolean constraint over sizes (`NOT`, `AND`, `OR`, `IMPLIES`); no program of the words writes one on a type.

## Defects found (for the record)

Each was read in a run on the base code, and the patch fixes it with a gated test that fails on the base (rule 1 of `tests-writing.md`, "How a defect is recorded"):

1. **The ASCII `<=` and `>=` of a where clause did not parse** (`parser/Symbol.rats:217`, `:219`: `"<=":op`, where `op` never yields a `compOp`). Both paths share the parser. Tests: `SizeConditionComparisonsWalk`, `SizeConditionComparisonsCompiled`.
2. **Walk stopped at load on any size condition of a trait or object:** 'InterpreterBug: Where clause IntConstraint' (`interpreter/evaluator/BuildEnvironments.java:1074`, `:1105`); the compiled path ran the same program. Test: `SizeConditionTypeLoadsWalk`.
3. **Walk formed a member's declared types when it made the object,** so a member whose type is ill-formed at an instance stopped the making of that instance ('Negative nats are unNATural: -1'). Test: `SizeConditionMemberUnformedWalk`.
4. **R-675** (the compiled loader made a `nat` size below 0) is fixed too: `NatArithBeyondRun` now asserts the refusal.

Seen again, already in the ledger, not fixed: **R-513** (walk does not apply a generic type's coercion with a static parameter of its own, so the equation coercion is tested on the compiled path only) and **R-1237** (the checker refuses a coercion between two widths of one type as a cyclic hierarchy). Not in the ledger, met in passing, not fixed: walk does not coerce a generic function's body at its declared return type when the type names the function's static parameter (`widen[\nat k\](o: Octet): Word[\k\] = o`; 'Cannot find definition for method bits given receiver Octet'), where the compiled path does; a ledger row with a test is the next worker's (rule 3, or rule 2 if P-59's coercion at a declared return type is read as settling it).

## Decisions not taken (for the curator)

- **Where part (e) goes.** Question 1 shows walk stopping on the word at 0, so the word rung's library cannot load under walk without (e) and the fix of defect 2: the rung that takes this patch goes with the word rung or before it, as decided for batch 42.
- **Decision 2 (open conditions)** is built as the design's default at calls and at coercions. The other way, every open condition left to the instance, would now be checked there on both paths (walk at each instance; the loader for a type's conditions), but not for a function's or a method's condition on the compiled path, which the loader does not see.
- **The loader's refusal is a `java.lang.Error`** with the message above, not a Fortress exception that a program can catch; the design asks for "a defined error" and names no type. The type is the curator's or the rung's choice.

## How to resume

The patch, with its tests, applies to `059a990bb5` (`git apply size-conditions.patch` in a worktree seeded at it; the test files are new files in it). Then `ant compileAll` (it regenerates the two parsers from the `.rats` files), the library order, and the tests: `harness-one.sh` over the ten `tests/SizeCondition*` files and their `.test` files, and `junit.sh` (with `ONE_JVM=1`) over `compiler_tests/SizeCondition*.test`, `XXXSizeCondition*.test`, `SizeLoaderConditionCompiled.test` and `NatArithBeyondRun.test`. `walkall.sh <dir>`, `compall.sh <dir>` and `runall.sh` run the probe's programs in `after/` and `base/`. The worktree of this probe is `/home/user/fortress-sizeprobe`, its code state the patch's.
