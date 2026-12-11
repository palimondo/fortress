# Rung W2's skeptic: walk's numerals, sizes and literals

Head judged: e55b5bbac30747da53bba8def9e90e667721e2e3 (the worker's last commit). Two launches of this role worked the rung: the first was stopped at 04:19 UTC with nothing committed; I took over its probes and its unfinished differential over `compiler_tests/` (60 of 83 programs run), ran the remaining 23, and ran nothing again whose output was whole. The old code throughout is `old-fortress.sh /home/user/fortress-base40b <tree>/tmp/old-caches` (walk), and with `FORTRESS_LIBRARY=one` and a copy of the base build's `caches-one` for the compiled path; the new code is the worktree's `bin/fortress`, whose build is the head's code (the last code change, ba019dcc3d, was built at 01:31 before `ant testSystem`).

## 1. Stages

The report says neither stage ran. `git diff --name-only 0f595ad34f...e55b5bbac3` lists no path outside `explorations/`, `ProjectFortress/tests/` and `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/` (the brief's filter printed nothing). The diff changes no checker, Scala or generated code, so no count stage of mine.

## 2. Test first, in the worker's transcript

Each point holds. R-1361 and R-1433: echoed `Expected failure:` line at 01:00:42, harness on the base's code 'IntExpr a evaluated to a', 'IntExpr p evaluated to p', 'Tests run: 2, Failures: 2', before the first edit (01:06:31) and build (01:06:55). The ten other tests: one run at 01:05:37, each `Expected failure:` echoed, 'Tests run: 10, Failures: 10', ended 01:05:51, before any edit was built. The receiver's test was written after the operand's fix and run on a build holding only the EvalType and MethodClosure edits, 'Missing expected refusal at load', 'Tests run: 1, Failures: 1' (01:13:58), and the Evaluator edit came at 01:14:23. The count test failed at 01:30:15 before the P-185 edit was built (01:30:45). Passing: `harness-one.sh` over the sixteen tests on d23c856bd4, 'OK (16 tests)'; `ant testSystem` on 64cdc68266, four shards 261, 242, 264, 253, 'Failures: 0', 'BUILD SUCCESSFUL' (its log read). R-1399's `init` cases and R-1384's `Digit` case were run on the old code by hand, as REPORT.md section 2 says.

## 3. The diff against the section and the decisions

Each fix does what REPORT.md section 1 says, at the members it names, and no more. I found no trim that keeps the code's own forms and is smaller. Checked by reading and by programs (section 6):

- `EvalType.forIntBinaryOp`: a symbolic operand now makes one memoized `SymbolicNat` per operator and operands. My programs show the memo decides an overload check: `f[\nat c\](Bx[\c\], Bx[\c\]): Bx[\c c\]` beside `f[\nat a, nat b\](Bx[\a\], Bx[\b\]): Bx[\a b\]` loads and runs, and `Bx[\a + b\]` beside `Bx[\c c\]` is refused by the Return Type Rule, as P-55's written forms give. No test of the rung showed this; I added two (fix 1).
- `MethodClosure` and `Evaluator.receiver`: `Numerals.atDefault` at `self` and a receiver, P-173's places that take the default.
- The folded quotient as a `QuotientNumeral`: it converts at a float parameter and at an `init` parameter, defaults to `QQ` elsewhere, and keeps its refusals at integer types and at a program's own type with a numeral coercion (section 6).
- `FunctionClosure`: a `FnExpr`'s declared return type read as a `FnDecl`'s.
- `Numerals.pasteElements`, `Numerals.meet`, `Evaluator.forArrayElements`, `LHSEvaluator.literalSizes`: as REPORT.md says; P-185's whole list is checked against the same `literalSizes` that `libraryArrayAt` builds the array at, so the list accepted is the array's own type.

## 4. Where the fix belongs, the precedent

Followed as REPORT.md section 3 says; I read `EvalType.java:541-552` (the other refusing site, `longify(Type)`, reached only from `nonEmpty`, which nothing calls) and the eight sites that take a numeral's default (`grep -n "Numerals\.\(atDefault\|plain\)"`). Three of them, `LHSEvaluator.java:344`, `:173` and `BaseEnv.java:333`, bind a numeral through `plain` at a place whose type it fits as it is, and `atDefault` refuses no numeral inside a tuple: R-1376's and R-980's remaining places, NEW-W2-8 (fix 6).

## 5. The tests

Each is named by its topic, holds one comment line, cites the specification by file and section, and exercises its row. The worker's typecheck of its plain tests (REPORT.md section 11) is read against the rules there; each refusal there is a checker row of rung N's or a new row.

## 6. My programs, old code against new

Under walk, `timeout -k 5 120`, at one thread; those touching the new static map or the numeral sites also at four threads, with the same output.

- Folded quotient (`SkQuot.fss`, new code): 'k(7/2): k RR64 RR64 3.5', 'two(7/2, 2.5): RR64 3.5, RR64 2.5', 'Holder(7/2).v: RR64 3.5', 'r32(7/2): RR32 3.5'; old: 'k(7/2): k Any QQ 7/2', 'two(7/2, 2.5): QQ 7/2, QQ 5/2', and 'Unification error: ... r32 param 1 (x:RR32) got arg QQ'. P-46 and P-173 give the new answers. Compiled, the base's checker under the one library (`FORTRESS_LIBRARY=one old-fortress.sh ... compile SkQuotC.fss` then `run SkQuotC`): 'k(7/2): k Any QQ 7/2', 'two(7/2, 2.5): QQ 7/2, QQ 5/2': NEW-W2-7.
- A quotient at integer and program types (`QInt.fss`, `QOne1..4.fss`): 'kz(7/2): Any QQ 7/2', 'kd(7/2): Any QQ 7/2' and, alone, 'got arg QQ of type QQ' at `ZZ32`, `NN32` and `Digit`, old and new alike: the `STATIC` site takes no numeral coercion.
- Wide denominators (`QBig1..11.fss`, `QBigBind.fss`): `g(1/3000000000)` 'got arg QQ' and `x: RR64 = 1/3000000000` 'RHS expression type QQ is not assignable to LHS type RR64', old and new; `g(3000000001/2)` 'RR64 1.5000000005E9' new: NEW-W2-5.
- Infinite numerals (`SkInf1..8.fss`, `Inf1..9.fss`, `Inf21..24.fss`): new refuses at `MAX`, `-`, juxtaposition and `<` where old printed `Infinity` or `false`; `d + (1.5 TIMES 10^400)` stops on both, 'Failed to find any matching overload, args = (1.0:RR64,Infinity:RR64)', a refusal by the dispatch's message; `t = (1.5 TIMES 10^400, 1)` prints '(Infinity,1)' and a local `x: Any = 1.5 TIMES 10^400` 'Infinity', old and new, also for a 401-digit numeral as written: NEW-W2-8.
- Function expressions (`SkFnExpr.fss`): new 'sum at RR64: RR64 4.294967296E9', 'tuple: ZZ64 1 RR64 2.0', 'quotient at RR64: RR64 3.5', as the compiled path prints; old raised `IntegerOverflow` at the sum.
- Pastes (`PRank1..8.fss`, `PMix11..15.fss`, `PCol.fss`): new `[u v]` 'ZZ32[4]' and `[u 5]` '5' where old stopped, 'Can't infer element type for array construction'; `[u; v]` 'shape: ZZ32[4]' and `[u; v; u]` 'ZZ32[6]' where old stopped; `[1; 2; 3]` a vector of three on both; `[m m]` and `[m; m]` R-106's extent message on both; `[u 5; v 6]` still stops: NEW-W2-4.
- Sizes (`SkSizeArith.fss`, `RtrSize.fss`, `RtrG.fss`, `ReturnTypeRuleSizeArith.fss`): old 'IntExpr p evaluated to p (instead of IntNat)', new loads; `kind(x: Sized[\6\])` beside `kind[\nat p\](x: Padded[\p\])` with `Padded[\p\] extends Sized[\p + 2\]` now loads and prints 'padded', which the checker refuses, 'Invalid overloading of kind', as walk already loaded the same pair with `extends Sized[\p\]` on the base: R-788's reading of an object type over a static parameter, now reached. The checker (`bin/fortress typecheck`, with and without `FORTRESS_LIBRARY=one`) refuses the valid product pair: 'For f, the return type of [\nat c\](Bx[\c\], Bx[\c\])->Bx[\c c\] ... should be a subtype of the return type of [\nat a, nat b\](Bx[\a\], Bx[\b\])->Bx[\a b\]': NEW-W2-6.
- Whole lists (`SkWhole.fss`): new accepts `[[\RR64, 0, 3\] 1 2 3]` at a typed binding, `[[\ZZ32, 0, 1 + 2\] ...]`, a size of a generic function's own `nat`, and a rank-3 list; old refused each, 'An array literal's static argument is its element type alone'.
- `compiler_tests/` under walk, old against new, the 83 programs whose names name the rows' mechanisms (numerals, folds, ties, literals, receivers, sizes): 'SAME' for each (the earlier launch's 60 and my 23).
- The reserved points: `MicroGptFlatQuick.fss` from its folder, old and new: 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS', rc=0 on both; `tests/explicitStaticArgsToAggregates.fss`, old and new, rc=0 with no 'fail'. No model line changes (the diff touches no microGPT file).

## 7. The homes

Each defect the report names has its home as REPORT.md section 9 gives. NEW-W2-3 has a row and no gated test, where P-173 settles it (home 2); the worker's reason, that rung N's numeral rows may change the checker's answer in this run so that a compiled test written here turns the merged gate red, is the form a missed refusal takes there (an `XXX` run pair with a plain link test, which turns red when the checker refuses). I keep its row, and NEW-W2-7, rung N's R-1374's likely cause, in the same form, and say so in their lines. Each other defect my programs measured has its home in fixes 2 to 6.

## 8. The ledger and the sibling sites

`ledger.py find --open` on 'paste vector', 'paste rank', 'semicolon array', 'quotient denominator', 'Return Type Rule checker', 'size arithmetic', 'infinity' and 'singleton' printed no open row holding the cases of fixes 2 to 6. R-1376 and R-1399 still close by the worker's commits: their examples pass; the places their general claims also reach and the rung leaves (a tuple and a local place of type `Any`; a denominator beyond `ZZ32`'s range) are NEW-W2-8 and NEW-W2-5, each line naming its sibling.

## 9. The report

Its five provenance lines name lines that say what they claim (each opened with `sed -n`). The suites: `ant testSystem` and `ant testQuick` on 64cdc68266, whose code is the head's (e55b5bbac3 and d23c856bd4 change only the record), each 'BUILD SUCCESSFUL'; microGPT 7 of 7 for each of the three; the demos 'demos: 52 run, 52 reached their end' (each log read). The specification: changes.tex:7227-7230 (row~1412) is not to be dropped but rewritten, since walk now builds `[u; v]` as one vector and still stops on `[u 5; v 6]` (fix 7). FACTS: F-341's true limits keep NEW-W2-8 and NEW-W2-5, and F-368's true form names NEW-W2-4 (fix 7).

## 10. Names

The rung's Java names and test components have no competitor in `ProjectFortress/src/com/sun/fortress/` or the test corpora; mine neither (`grep -rlw`), and `Sz` and `Bx` are local to each component that declares them.

## 11. Failure modes

- R-1412's fix turns `[u; v]`'s loud stop into a quiet vector of four, where the text gives two rows; the typed path built it so at `ZZ32[4]` on the base (NEW-W2-4).
- R-1361's fix lets walk load a sized pair that the Meet Rule refuses where an object's `extends` clause computes its size, as it loaded the plain one (R-788).
- R-1376's fix turns two quiet infinities into refusals; R-1399's a refusal into the rule's conversion; P-185's a refusal into the array where the list matches.

## 12. My fixes

None changes code; each is settled, by the sentence cited, and none is contested. No build and no suite: only tests and the record changed.

1. a662cffc71, test (correction): `tests/ReturnTypeRuleSizeArithWalk.fss` and `ReturnTypeRuleSizeArithRefusedWalk.fss`/`.test`, the memo of fix R-1361 at the Return Type Rule; settled by `Specification/basic/overloading.tex`, "Principles of Overloading" (the Return Type Rule) and P-55. On the old code: 'Expected failure (old code, walk): ReturnTypeRuleSizeArithWalk refused at load, ...' / 'IntExpr c evaluated to c (instead of IntNat)' / 'rc=1', and the refusal test the same message, which its key 'fails the Return Type Rule' does not match. On the head: `harness-one.sh` 'OK (time = 553ms)', 'OK Saw expected refusal at load', 'OK (4 tests)'.
2. e93d026f0d and 18f2800816, test and row: `tests/XXXArrayPasteVectorRowsWalk.fss`, NEW-W2-4; settled by `aggregate.tex`, "Array Expressions" ("Two dimensional array expressions are written by separating rows with newlines or semicolons"; an element that is an array is pasted). Head: 'XXXArrayPasteVectorRowsWalk.fss:9:10-16:', 'OK Saw expected exception'; changed for one run to `w = [1 2; 3 4]`: 'FAILURES!!!', 'Tests run: 1, Failures: 1'; restored, 'OK (1 test)'.
3. 508f02760d, test and row: `tests/XXXFoldedQuotientWideDenominatorWalk.fss`, NEW-W2-5; settled by P-173 ("one exact constant that converts as a numeral does at a number type"). Head: 'XXXFoldedQuotientWideDenominatorWalk.fss:8:5-12:', 'OK Saw expected exception'.
4. 6e3378af1d, test and row: `compiler_tests/XXXReturnTypeRuleSizeArithCompiled.fss`/`.test`, NEW-W2-6, a path outside the section's list; settled as fix 1. `old-fortress.sh ... junit .../XXXReturnTypeRuleSizeArithCompiled.test` (the base's checker, which the rung does not change): '... should be a subtype of the', 'Saw expected failure', 'OK (1 test)'.
5. 2476abb569, row: NEW-W2-7 (none, section 7), settled by P-46 and P-173.
6. 2476abb569, test and row: `tests/XXXNumeralInfinityAtDefaultPlacesWalk.fss`/`.test`, NEW-W2-8; settled by `literals.tex`, "Literals", and P-173 (a place that fixes no type takes the default, and walk refuses one that rounds to an infinity when the place runs). Head: '(Infinity,(Infinity,1))', 'Saw expected failure: loaded and ran, not refused at load', 'OK (1 test)'.
7. 116800b242, report and record: the true forms of changes.tex:7227-7230 and of F-341's and F-368's sentences.

## Verdict

approved: the rung is right; my fixes add tests and rows for what my programs measured beside it, and correct three true forms. None is contested.
