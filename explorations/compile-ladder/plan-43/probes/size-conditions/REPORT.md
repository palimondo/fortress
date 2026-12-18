<!-- Probe of Step 1 of explorations/reviews/size-conditions-design-2026-12-18.md: one evaluator of size conditions, shared by the checker and walk, lifted out of the numeral coercions into the general handling of where clauses on static parameters. Built 2026-12-18 by an Opus worker in a scratch worktree (/home/user/fortress-sizeprobe, detached at 059a990bb5, seeded from fortress-base42), from main at 8bd26313d2, whose code is 059a990bb5's. No edit of the original tree is committed: the change is size-conditions.patch. -->

# Probe: size conditions, Step 1

## Summary

- **The evaluator works as one generic piece.** One Java class, `nodes_util/SizeConditions.java` (233 lines with comments), decides a size condition at the names that a caller binds: each operation through `Naming.sizeOp`, each comparison, `NOT`, `AND`, `OR`, `IMPLIES` and `=`. The checker and walk both call it; the two numeral evaluators (`CoercionOracle.whereHolds`, `Numerals.whereHolds`/`evalSize`) became calls of it. Each place that decides a condition only says which names it binds: about 5 to 40 lines a place.
- **On the word's program it does what the design says, on both paths.** `after/SizeWords.fss` (a value object `Word[\nat b\]` of 2^b bits under `where { b <= 4 }`, `lowHalf(): Word[\b-1\] where { b > 0 }`, a numeral coercion under `where { v < 2^(2^b) }`, a coercion from an octet under `where { b >= 3 }`, a generic `lowOf` under `where { k > 0 }`) prints PASS under walk and compiled. Each of seven refusal programs is refused on both paths, the checker with the design's wording ("Results").
- **Cost.** 442 lines added and 84 removed, without the generated parser: the shared evaluator 233, the checker +116/-46, walk +89/-34, the parser's grammar +4/-4. The count stage's table and output are the same as the base's, and its time is within noise (132 s base, 124 s change): the one library declares no size condition, so the evaluator never runs there.
- **Three things the design did not know,** each read in a run: the ASCII `<=` and `>=` of a where clause never parse (so `b <= 6` cannot be written today); walk stops at load on any trait's or object's size condition ('InterpreterBug: Where clause IntConstraint'); and walk stops making the word at 0 ('Negative nats are unNATural: -1') even with no condition on the type, because it forms `lowHalf`'s declared type `Word[\0-1\]` when it makes the object. So part (e) goes before the word rung, as the design's section 6 provides.
- **Not built:** the class loader's part of (e). The code generator spells `nat` and `int` parameters with one tag, `intnat` (`compiler/NamingCzar.java:2040-2048`), and puts no where clause into a class file, so the loader can tell neither a size's kind nor the class's condition. That repair is a code generator change first ("Not built").

## What was built

Every place is in `ProjectFortress/src/com/sun/fortress/`. The patch, `size-conditions.patch`, applies to `059a990bb5`; it leaves out the two generated parsers (`parser/Fortress.java`, `parser/templateparser/TemplateParser.java`, +109/-3 each), which `ant compileAll` makes again from the `.rats` files.

**(a) One evaluator, `nodes_util/SizeConditions.java`.** `decide(constraint, bindings)` answers TRUE, FALSE, or null where a name is not bound or `sizeOp` does not compute an operation (an exponent above 4096). `firstFalse(clause, bindings)` gives the first false condition; `show` prints a condition at its bindings ('0 > 0'); `bindings(params, args)` reads the sizes that static arguments give nat and int parameters; `substitute` and `alike` compare an open condition with a hypothesis, written alike once numerals are computed (P-55's identity, applied to conditions). The arithmetic is exact: `2^(2^4)` is 65536 whatever `ZZ32` holds.

**(b) The checker decides a condition wherever its sizes are numerals.**

1. *A numeral coercion's clause, with its type's sizes:* `CoercionOracle.whereHolds` binds the coercion's lifted parameters, its type's, to the target's static arguments beside its own. `z: Word[\3\] = 256` is refused: 'The numeral 256 does not meet the where clause of the coercion to Word.'
2. *A function's or method's condition at a call:* the arrow of each declared function, method and functional method carries its declaration's size conditions in its where clause (`STypesUtil.makeArrowFromFunctional`, `conditionsOf`). `Functionals.checkApplicable` decides them at the candidate's static arguments, lifted ones too (`unmetCondition`), and a candidate that fails is not applicable, with a new `UnmetConditionError` (`exceptions/ApplicationError.scala`). A method comes instantiated at its receiver (`DeclaredMethod`'s copy substitutes its whole declaration), so `b > 0` on `Word[\0\]` reads `0 > 0` there with no code of its own: 'Could not check method invocation Word[\0\].lowHalf / - ()->Word[\0-1\] is not applicable: its where clause requires 0 > 0.'
3. *A type's own condition where the type is used:* `TypeWellFormedChecker`, beside its trait constraints and the kind range. It runs before the type check on the written types and after it on the typed tree, so it reaches a declared type, a constructor call and a type that a call computes: 'Ill-formed type: Word[\9\] / Word[\9\] does not meet the where clause of Word: 9 <= 4.' A constructor's arrow carries its object's where clause without the size conditions, so a constructor call is a use of the type, as the design's (b) 3 and (c) say, and the word's own bodies, which make `Word[\b-1\]`, pass.
4. *Every coercion's clause:* the same `whereHolds` already filters every coercion of `checkCoercionTrait`, numeral or not; binding the target's sizes is the whole change. `w: Word[\2\] = Octet(5)` under `where { b >= 3 }` and `w: Word[\4\] = Bytes[\1\](5)` under `where { 2^b = 8 DOT k }` are refused ('Right-hand side has type Octet, but declared type is Word[\2\].'); `Bytes[\2\]` at `Word[\4\]` converts.

**(c) An open condition at a call** is met only where a where clause around the call states it alike (the design's default, section 8, decision 2). The hypotheses are kept in the kind environment: `KindEnv.extend(..., where)` adds the clause's size conditions, and `KindEnv.conditions` lists those of every declaration around (`staticenv/KindEnv.scala`). `lowOf[\nat k\](w: Word[\k\]): Word[\k-1\] where { k > 0 } = w.lowHalf()` passes; without its clause: '... is not applicable: its where clause requires k > 0, which nothing here states.' An open condition at a type's use is left to where the type is made. An open condition at a coercion is accepted, not refused (a departure from the design's default; "Not built").

**(d) Walk decides each condition at its instance,** reading the sizes that the instance binds (`EvalType.sizesOf`, `EvalType.checkConditions`):

- at a generic type's instance, after its sizes are bound (`types/FTypeGeneric.make`): 'Word[\9\] does not meet the where clause of Word: 9 <= 4.';
- at a generic function's instance (`FGenericFunction.Factory.make`, beside `checkWhere`): 'Function halfWidth is not applicable: its where clause requires 1 > 1.';
- at a generic method's instance (`GenericMethod.Factory.make`; no program here runs it);
- in a numeral coercion, with the target's sizes (`Numerals.whereHolds`, reading the target type's environment);
- in a generic coercion, through the instance of its lifted function: `Octet` at `Word[\2\]` is refused.

`BuildEnvironments.processWhereClauses` passes a size condition over instead of stopping on it (`:1074`, `:1105`).

**(e) In walk, a member whose condition fails at an instance is not formed there.** `FunctionClosure.finishInitializing` decides the member's conditions at the instance's sizes; where one fails it evaluates none of the member's declared types and keeps the condition, and a call of the member is refused (`refuseUnmet`, from `MethodClosure.applyMethod` and `applyInnerPossiblyGeneric`): 'Method lowHalf is not applicable: its where clause requires 0 > 0.' So `Word[\0\]` is made, and its `lowHalf` is refused at the call. The class loader's part is not built.

**(f) The parser.** The exponent of a size is any bracketed size: `MulExpr ::= IntBase (^ IntBase)?` (`parser/MayNewlineHeader.rats:284-290`), so `2^(2^b)` and `2^(b-1)` parse. And `<=` and `>=` in a where clause parse: `lessthanequal = "<=":compOp / ...` (`parser/Symbol.rats:217`, `:219`), where `"<=":op` never matched because `op` never yields a `compOp`. `maxBinaryWordBitLog` is a numeral in the program (`b <= 4`).

### Lines, by area (`git diff --numstat`, the generated parsers left out)

| area | files | added | removed |
|---|---|---|---|
| the shared evaluator | `nodes_util/SizeConditions.java` | 233 | 0 |
| checker | `CoercionOracle.scala` 15/42, `Functionals.scala` 40/0, `KindEnv.scala` 19/3, `STypesUtil.scala` 22/1, `TypeWellFormedChecker.scala` 9/0, `ApplicationError.scala` 11/0 | 116 | 46 |
| walk | `Numerals.java` 19/32, `FunctionClosure.java` 27/0, `EvalType.java` 26/0, `BuildEnvironments.java` 5/2, `FTypeGeneric.java` 5/0, `FGenericFunction.java` 3/0, `GenericMethod.java` 3/0, `MethodClosure.java` 1/0 | 89 | 34 |
| parser grammar | `MayNewlineHeader.rats` 2/2, `Symbol.rats` 2/2 | 4 | 4 |
| total | 17 files | 442 | 84 |

The design estimated 200 lines of Scala, 150 of Java in walk and 50 in the loader. With the evaluator counted once and shared, the checker's part is 116 lines and walk's 89; the loader's 50 are not spent.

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

### The suites, the count stage and the checker's time

The suites, once each, on the prototype's last code state, in the worktree (`ant testSystem`, then `ant testQuick`, which build first):

- `ant testSystem`: BUILD SUCCESSFUL, 5 minutes 10 seconds; shards 264, 258, 263 and 263 tests, 1048 in all, 0 failures, 0 errors (the batch-41 gate's four shards also sum to 1048).
- `ant testQuick`: BUILD SUCCESSFUL, 10 minutes 19 seconds; compiler 2119 tests, library 86, othercompiler 263, 0 failures, 0 errors.

So no gated test changes its verdict: the existing numeral tests, the only gated programs with a size condition, keep theirs under the shared evaluator. Not run: `ant testOneLibrary`, `testSpecData` and the demos (no example of the specification and no demo holds a size condition, by grep).

The count stage (`explorations/coordinator/tools/checker-count/run.sh`), the base from `fortress-base42`, the change from the worktree, one run each: the two tables are equal (total 0, locations 0, crash none), and the two `run.txt` files are equal once each run's tree path is replaced by one word. Time: base 2m12s, change 2m04s, real; within noise. No second pass for speed was made: the change adds, on every arrow made from a declaration, one scan of its where clause for a size condition, and on every kind environment extended with a where clause, one filter; on the library, which has no size condition, nothing more. Each conditioned call costs one evaluation of a few nodes, not measured.

## The design's section 7 questions

1. **Under walk, can a `BinaryWord[\0\]` be made when `lowHalf` declares `BinaryWord[\b-1\]`?** No, on the base code. Walk forms each member's declared types when it makes the object's constructor (`Constructor.finishInitializing` → `FTypeObject.getMembers` → `BuildTraitEnvironment.forFnDecl3` → `FunctionClosure.finishInitializing` → `FTypeGeneric.make` → `EvalType.bindGenericParameters`), and stops: 'Negative nats are unNATural: -1' (`base/SizeWordsZeroNoBound.fss`). And with the trait's own bound, walk stops earlier, at load, on any size condition of a trait or object. So Step 1 (e), with the pass-over in `processWhereClauses`, goes before the word rung (the design's section 6), or into it. With the prototype the word at 0 is made under walk.
2. **On the compiled path, does stamping `BinaryWord[\0\]` spell a name at -1, and when is the class at -1 made?** Stamping the word at 0 does not fail: the base compiles and runs `SizeWordsZero` (prints 1). The class at -1 is not made by that program, since `lowHalf` is not called; R-675 shows that a call that reaches it makes it. The loader cannot refuse it today without the code generator's help: `nat` and `int` share the tag `intnat` (`NamingCzar.java:2040-2048`, "nats and ints go with same encoding; no distinction in args").
3. **Does the checker refuse `b0.lowHalf` today by the range check?** Yes: 'Ill-formed type: Word[\0-1\] / The static argument -1 is out of range for a nat parameter, whose values are those of NN32, 0 to 4294967295.' (`base/base-run-lt.txt`, `SizeWordsLowZero`). With the prototype, the call is refused first, by its condition, and the range error does not appear.
4. **Does `where { v < 2^(2^b) }` parse?** No, on both paths: 'Syntax Error'. Nor does `b <= 6`, which the design did not expect: only `<`, `>`, `=`, `LE`, `GE`, `≤` and `≥` parse there.
5. **Does `w: BinaryWord[\3\] = 256` pass on both paths?** On the base, with the bound that parses (`v < 2^b`), the compiled path accepts `9` at the 3-word and runs it; walk stops at load on the type's bound before it reaches the numeral. With the prototype both paths refuse 256 at the 8-bit word.

## Not built

- **The class loader's part of (e):** the kind check where it makes a class (R-675) and the class's own condition. It needs the code generator first: a tag that tells a `nat` position from an `int` one in a template's name, and the class's size conditions in its class file. Not estimated here beyond that.
- **An open condition at a coercion** is accepted, not checked against hypotheses as the design's default says; a numeral at an open size inside generic code then converts and is checked at the instance.
- **A condition that `sizeOp` does not compute at numerals** (an exponent above 4096) is undecided and passes, where the design says the checker refuses it.
- **Boolean static parameters** read null (R-406), so a condition on one is open.
- **Inherited members at a subtype's instance** (the design's (b) 2, `ZZ64 extends BinaryWord[\6\]`) and a functional method's condition are not exercised by these programs; the arrow of a functional method carries its conditions as a method's does.
- **Tests:** none of the gated folders holds a test of this; the patch has none. A rung writes them per place of (b) and (d), on both paths, on a program's own sized type, as the design's section 5 says.

## Defects found (for the record)

Each is read in a run above; none is fixed on `main`. How each is to be recorded, for the change that next works in the tree:

1. **The ASCII `<=` and `>=` of a where clause do not parse** (`parser/Symbol.rats:217`, `:219`: `"<=":op`, where `op` never yields a `compOp`). Both paths share the parser. A gated test of a where clause with `<=` that parses, under rule 1 or 2 of `tests-writing.md` ("How a defect is recorded"): the specification writes `b <= maxBinaryWordBitLog` (`binary.tex`), so the specification settles it (rule 2).
2. **Walk stops at load on any size condition of a trait or object:** 'InterpreterBug: Where clause IntConstraint' (`interpreter/evaluator/BuildEnvironments.java:1074`, `:1105`); the checker accepts such a program and the compiled path runs it. A difference between the paths (P-180), settled by the specification's grammar of where clauses: rule 2, an `XXX` walk test.
3. **Walk forms a member's declared types when it makes the object**, so a member whose type is ill-formed at an instance stops the making of that instance ('Negative nats are unNATural: -1'). Settled only by the design's (e), not yet a rule: rule 3, a ledger row, if the curator does not take (e) as the rule.
4. Seen again, already in the ledger: **R-513** (walk does not apply a generic type's coercion with a static parameter of its own, so `SizeWordsEquation` is refused under walk) and **R-1237** (the checker refuses a coercion between two widths of one type as a cyclic hierarchy).

## Decisions not taken (for the curator)

- **Where part (e) goes.** The design's default moves (e) before the word rung if question 1 shows walk stopping; it does. With question 1's answer, the word rung's library cannot load under walk without (e) and the pass-over in `processWhereClauses` (defect 2): the word rung needs both, or carries no size condition and no member at a width where its type is ill-formed.
- **The `<=` fix** is one token in each of two rules; it changes the parser that both paths share, and belongs with Step 1's parser piece (f).
- **Decision 2 (open conditions)** behaves as designed at calls; at coercions the prototype took the other way (accepted, left to the instance). Which way a coercion goes is the curator's, with decision 2.

## How to resume

The patch applies to `059a990bb5` (`git apply size-conditions.patch` in a worktree seeded at it), then `ant compileAll` (it regenerates the parsers), then the library order. `walkall.sh <dir>` runs each `SizeWords*.fss` of a folder under walk; `compall.sh <dir>` compiles and runs each; `runall.sh` does both, as the base runs did. The worktree of this probe was `/home/user/fortress-sizeprobe`.
