# Skeptic of rung W, climb batch 37b

One launch of this role worked the rung. Head judged: `25a8b1b9f3`. The branch already held the worker's `REPORT.md` and `record.md` (`aa8c65b78b`, `25a8b1b9f3`), so nothing was written from the journal.

## What I checked

- **The stages.** None ran, as the section gives it. `git diff --name-only 39d7718690...25a8b1b9f3` lists one path outside the blind list, `interpreter/rewrite/DesugarerVisitor.java`; the section names it, and only walk's `interpreter/env/CUWrapper.java` uses it (`grep -rln DesugarerVisitor ProjectFortress/src`), so neither stage reads it. No Scala or checker code changed.
- **Test first**, in the worker's transcript: the seven `Expected failure:` lines echoed in call `J4Poaq` before `harness-one.sh` on the base's code, ending 05:32:31 UTC, before the first edit (`nFxWxZ`, 05:32:51) and its build; 'Tests run: 7,  Failures: 7'. Each failed as its line said. The last code change is `2609d14228` (05:43:56); `harness-one.sh` on that tree at 05:44:07, 'OK (7 tests)'. The respelled `EnsuresWithoutProvidedWalk` (`c8f5c57424`) was not run on the base; I ran it there (below).
- **The diff**, row by row, against the section and fork W1: each fix is in the member the section names and does what the report says. The block literal's refusal copies `forVarDecl4`'s message without its coercion, as W1 gives it; the `var` binds by `putVariable`. `translateEnsures` without `provided` binds `outcome` and checks the postcondition; with `provided` it desugars as before. Nothing to trim: the nested-pattern binding (`bindNested`) is W1's rule applied inside an element, and it turns the base's `IndexOutOfBoundsException` into the binding; I kept it and gave it an assertion.
- **The specification and the provenance lines**, each opened: they hold, but for the one sentence corrected below.
- **The reserved points**, one program each on the base and the head: the team's `tests/compoundArray.fss` at the base's text, as `OldCompoundArray`, rc=0 on the base, rc=1 on the head (row 1022's refusal, the suite's one failure, repaired by the worker's respelling); the demo `demos/mm.fss`, which binds block literals at declared sizes, reaches its end on both ('Starting parallel MM', rc=0). No model line changes.

## My programs, old against new

Each under `tmp/rung-walk-evaluator-small-defects/skeptic/`, walk with `run.sh` (new `bin/fortress`, old `old-fortress.sh`), the compiled path with `crun.sh`. The rung changes no compiled code; the worktree's caches hold no library jars after the worker's builds, so the head's compiled runs stop at 'No class fortress.CompilerBuiltin$ZZ', and the base's compiled run is the compiled path's answer.

- `SkPostfix`: new `n^2! = 1009`, `(n^2)! = 1009`, PASS; old 'an exponentiation should not be immediately followed by a non-expression element.' Compiled (`SkPostfixC`, old): `1009`, `1009`, PASS.
- `SkPostfixSub`: new `B.n^2! = 1009`, then for `a[1]^2!`: 'Syntax Error: an exponentiation should not be immediately followed by a postfix operator.'; old refuses the first line. Compiled (`SkPostfixSubC`, old, `V[1]` an object's `opr []`): `1036`, `36`, PASS. Finding 1.
- `SkPowPow`, `a^2[1]`: both 'should not be immediately followed by a subscripting or an exponentiation.', as the rule asks.
- `SkTypecase`: new `a|b`, `pair 3 4`, `whole (u,v)`, `str`, `nested 7 in (in,2)`, PASS; old `a|1` (row 1068's mispairing), then `IndexOutOfBoundsException` on the nested pattern.
- `(_: String, _: ZZ32) =>` on `("w", 1)`: both 'Redefinition of Var/value _ existing value="w", second value=1: ZZ32'. Finding 3.
- `SkArr`, at four threads and at one (`TH=1`): new RR64 from numerals `3.0`, ZZ64 `2`, matrix `3`, var matrix `8`, cube `8`, elt `9.0`, strings `p`, PASS, at both; old stops 'Cannot assign to immutable vm'. `SkArrColon` (`t: ZZ32[2] := [5 6]`, then `t := u`): new `8`, PASS; old 'Cannot assign to immutable t'. `SkArrBad` (`ZZ32[2,2] = [1 2 3; 4 5 6]`): new 'Type mismatch binding __DefaultMatrix[\ZZ32,2,3\] ... to m (type Array2[\ZZ32,0,2,0,2\])'; old binds it and prints `3`. `SkArrBad2` (a `var` bound to a literal, assigned another size): new 'Type mismatch assigning', old 'Cannot assign to immutable s'. The compiled path compiles no array literal (F-368).
- `SkAsIf`: new `Leaf 3 leaf`, `Leaf 4`, PASS; old 'RHS does not yield a tuple'; compiled (old) `Leaf 3 leaf`, `Leaf 4`, PASS: the paths agree.
- `SkEns` (two clauses, one with `provided`; `requires` beside `ensures`): new `both 5 ok`, `both 500 callee`, `both -3 callee`, `pre -3 ok`, `twice 0 caller`, `twice 3 ok`, PASS; old '** bug! Non-top-level reference to imported FortressLibrary.true'. The code generator refuses contracts (row 701).

No change turns a loud failure into a quiet value, beyond the rows' own repairs: the block literal now refuses where it bound quietly.

## Findings and what I did

1. **The refusal kept after row 1006 is not of the exponentiation rule.** The section and fork W1 keep "the two refusals of that rule" (`Evaluator.java:1264`, `:1272` on the base); the second, now `:1255-1259`, refuses a math primary that ends in an exponentiation where a postfix operator follows: the deleted branch's reading, at a sibling form. `juxtameaning.tex:150-151` names only a subscripting or an exponentiation. I did not delete it: the section says it stays, so the deletion is the curator's (forCurator). Corrections: `REPORT.md`'s two sentences and `record.md`'s finding 1, which said only the rule's refusals stay; row NEW-W-2 with `ProjectFortress/tests/XXXPostfixAfterSubscriptPower.fss` (`4d2bcbbe53`). Its runs:

       Expected failure: XXXPostfixAfterSubscriptPower fails on the base, 'Syntax Error: an exponentiation should not be immediately followed by a non-expression element.'
       ...
       2:Syntax Error: an exponentiation should not be immediately followed by a postfix operator.

   It failed another way than echoed: `a[1]^2` is a math primary, not an operator expression, so on the base too the kept refusal answers. The next call echoed 'Expected failure: XXXPostfixAfterSubscriptPower green on the head as an expected failure, ... a postfix operator.' and `harness-one.sh` printed ' OK Saw expected exception', 'OK (2 tests)'; with `(a[1]^2)!` for one run, ' Missing expected failure', 'Tests run: 1,  Failures: 1', then restored (`cmp` equal).
2. **The nested-pattern binding had no test.** Correction `aa030d084d`: `TypecaseTypeOnlyElementWalk` asserts `third(3, ("k", 4))` is "string k" for `(ZZ32, q: (s: String, ZZ32)) => tag(s)`. On the base, the case alone: 'Unification error: Closure/Constructor for tag param 1 (x:String) got arg (k,4)'; the whole test on the base fails at its first assert, 'got arg (m,1)'. On the head, `harness-one.sh` with `TypecaseTupleArmMixedBinderWalk`: 'OK (2 tests)'. `FORTRESS_LIBRARY=one ... typecheck` rc=0 with the parameter at `(Any, Any)`.
3. **Walk binds `_` twice in a typecase tuple pattern**, 'Redefinition of Var/value _', on the base and the head alike; `bindByPosition` keeps the old pairing's binding of every name. Fork X3 keeps the rung to its rows; row NEW-W-3, home 3 by row only, since walk stops on the program. The chapter says nothing of `_` in a pattern.
4. **The checker calls a nested tuple clause under an `Any` element unreachable.** My first form of finding 2's case, `b: Any`, gave 'The typecase clause, Pattern at ...:21.15, is unreachable.' and 'Variable 's' not found.' A value of `Any` can be a tuple, and `typecase.tex` takes the clause. Row NEW-W-4, home 2, `ProjectFortress/compiler_tests/XXXTypecaseNestedTupleUnderAny.test` (`typecheck_err_contains=is unreachable`), run through `old-fortress.sh ... junit` (the checker is the base's): ' Saw expected failure', 'OK (1 test)'; with `b: (Any, Any)` for one run, 'Saw wrong failure', 'Tests run: 1,  Failures: 1', then restored.
5. **The respelled `EnsuresWithoutProvidedWalk` on the base.** The automatic permission check refused my call of the base build's `harness-one.sh` ('[Undermining Oversight]'), as it refused the worker's; I tried no other harness route. With the old-code tool the skill gives for walk, after the echoed 'Expected failure: EnsuresWithoutProvidedWalk fails on the base, '** bug! Non-top-level reference to imported FortressLibrary.true'', `old-fortress.sh /home/user/fortress-base37b <tree>/tmp/old-caches tests/EnsuresWithoutProvidedWalk.fss` printed '** bug! Non-top-level reference to imported FortressLibrary.true', rc=1.

My commits change tests and the record only, no Java, so no suite ran after them; the gate runs every suite on the merged tree. No count or distance stage applies.

## Where I differ from the worker

The worker's account of row 1006 holds for `n^2!` and `n^T!`, which row 1006 names; its claim that only the rule's refusals stay does not (finding 1). Its other decisions stand.

## Verdict

Approved: the seven rows' fixes are right, with my corrections; none is contested. One question goes to the curator: whether `Evaluator.java:1255-1259` goes, as row NEW-W-2 asks.
