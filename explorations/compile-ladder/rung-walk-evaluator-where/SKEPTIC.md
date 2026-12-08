<!-- The skeptic's check of climb batch 38c's rung E (rung-walk-evaluator-where): what was checked, the programs run old against new, the fixes, and the verdict. -->
# Skeptic: climb batch 38c, rung E (walk's evaluator and where clauses, the export rule's text)

Head judged: `8243ae9b71`, the worker's last commit. One launch of this role worked the rung. The worker's `REPORT.md` and `record.md` were already on the branch (`5b7b56c273` and after), so the journal step wrote nothing: both `[ -e ... ]` tests of its command held. My commits: `7ac941dd04`, `324367d706`, `1fd6b0c202`, `432995bdcf`, then this file. None changes code, so the rung's build at `08a1c4ead0` is the code state of every run below.

Commands. New code: `FORTRESS_HOME=<tree> FORTRESS_CACHES=<tree>/tmp/.../new-caches timeout -k 5 120 bin/fortress P.fss`, the rung's build. Old code: `old-fortress.sh /home/user/fortress-base38c <tree>/tmp/old-caches P.fss` (walk), `... compile P.fss` then `... run P` (compiled). Each program ran from a folder of its own under the worktree's scratch. The rung changes no file of the compiled path, so the old code's compiled run stands for both.

## 1. The stages

`git diff --name-only bec5d583c4...8243ae9b71` lists only paths under `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/`, `ProjectFortress/tests/`, `Specification/` and `explorations/`; no checker file, so no count or distance stage (STAGE_BLIND), as `REPORT.md` section 7 says. My commits add files under `ProjectFortress/tests/`, `Specification/` and `explorations/` only.

## 2. Test first, in the worker's transcript

- Tests written before any edit of code: `PostfixAfterSubscriptPower` (call `GWnaUi`, 05:15:25), the other three promotions and the R-1157 rename (`7QUJPn`, 05:18:00), the R-1248, R-1256 and R-1247 test files (`V8JSMh`, 05:18:06), the R-1248 test already with its calls on an `A` and a `B`.
- The failing run: call `9MtCDX`, 05:18:16 to 05:18:28, six `Expected failure:` lines echoed before `harness-one.sh` on the six tests, on the base's code ('tree bec5d583c4', 'cache empty'), each failing as its line says, 'Tests run: 6,  Failures: 6,  Errors: 0'. The first build of an edit is call `hP2Gce`, 05:18:44.
- The last change of code: `EvaluatorBase.java`, call `WMFQRD`, 05:31:41, built at 05:31:53 (`mFkB5P`). The last run after it: `ant testSystem`, call `8LeNEp`, 05:34:20, its log 'Tests run: 230/235/238/243, Failures: 0, Errors: 0' and 'BUILD SUCCESSFUL', with each of the five tests 'OK'. Later commits change only prose.
- `recordedFailure` and `recordedPass` quote those runs as they printed.

## 3. The diff, row by row

- R-1163 (`b1d4abb81e`): the refusal of a postfix operator after an exponentiation is gone from `forMathPrimary`; the refusal of a subscripting or an exponentiation after one stays, as `juxtameaning.tex:150-151` asks. `git grep "immediately followed by a postfix"` in `ProjectFortress/src` prints nothing: no other site.
- R-1105 (`db390ed9e8`): `coerceTuple` tries the element's array type before a coercion, through `LHSEvaluator.libraryArray`, the precedent's own builder. Its reach is wider than `record.md` said (section 4): every caller of `Coercions.coerce` with a tuple type, a parameter and an assignment among them.
- R-1256 (`22412b08b1`): `FGenericFunction.Factory.make` checks the clause's `T extends S` constraints at non-symbolic instances, in walk's words for an object's own constraint. It reaches a generic functional method too (section 4), not a dotted generic method (NEW-E-1).
- R-1248 (`be824e3ded`): the key compares the constraints that the symbolic instance reads; the constructor's symbolic instance reads its object's clause. `GenericComparer.whereOf` shares its name with the private `OverloadedFunction.whereOf` (`values/OverloadedFunction.java:1567`); the two answer differently for a generic functional method by design (the key reads what the instance reads), so neither is a duplicate of the other.
- R-1247 (`08a1c4ead0`): `BoundingIntervals.joinPut` refuses a joined type that shares no subtype with the upper end. `FType.meet` answers a type nested with the other or nothing (`types/FType.java:341-351`), so the refusal fires exactly where the argument's type is not below the bound and the bound is not below it; the upper end only falls during unification, so no later step could bring the argument under it. The dual map is a different class (`useful/LatticeIntervalMapDual.java`), so a contravariant position is untouched. A trim was possible (`joinPut` reads `getUpper(k)` twice); not taken, since it alone would cost a build and walk's suite.
- R-1157: not fixed. `OprOne.fss` (`Opv[\+\](3)` alone) on the old code too: 'Missing value: + in environment:', so the first error is the one `REPORT.md` section 4 traces, on the base as on the rung.
- The export text (`f2fbdbd575`): the sentence states the note's rule with the union sentence's return clause, as fork E1 and the brief's step 7 ask; the note and the method sentence stand; the entry quotes the Working Draft's lines 355 to 370 (read with `sed -n 355,370p`), names R-1266, R-1098, R-769, R-834 and R-841, and cites the decision by its date, as every entry of the revival section does (none cites a `P-` number). The box described the rule as the team's cover alone, without the return clause: corrected (section 5, fix 4). The front matter's paragraph (`Specification/fortress/preamble.tex:60-70`) stays true. The team commits it cites are Sukyoung Ryu's `f765207b0d` of 2009-03-14 and Guy Steele's `06b72ca729` of 2012-02-22 (`git log -1`).

## 4. My programs, old code against new

Under walk, each with the rung's build and with the old code; values as printed.

| program | old (base) | new (rung) |
|---|---|---|
| `V[1]^2!` and `(V[0]^2!) + 1`, `object V` with `opr [i: ZZ32]: ZZ32 = i + 5`, `opr (x: ZZ32)!` adding 1000 | 'Syntax Error: an exponentiation should not be immediately followed by a postfix operator.' | `1036`, `1026`; compiled (old code, `compile` then `run`): `1036`, `1026` |
| `a[0]^2^3`, `a[0]^2[1]` | 'Syntax Error: an exponentiation should not be immediately followed by a subscripting or an exponentiation.' | the same |
| local `lt: (ZZ32[2], ZZ32) = ([10 20], 30)` | 'RHS expression type ((ZZ32,ZZ32),ZZ32) is not assignable to LHS type (Array1[\ZZ32,0,2\],ZZ32)' | `local 60` |
| `var u: (ZZ32[2], ZZ32) = ([1 2], 3)` then `u := ([7 8], 9)` | 'Type mismatch binding ((1,2),3) ... to u' | `var 6`, `assigned 24` |
| `g(p: (ZZ32[2], ZZ32))` called `g(([1 2], 3))` | 'Closure/Constructor for g param 1 ... got arg ((1,2),3)' | `param 6` |
| `object O(t: (ZZ32[2], ZZ32))`, `O(([1 2], 3))` | 'Closure/Constructor for O param 1 ...' | `field 6` |
| `(RR64[2], ZZ32) = ([1 2], 3)`; `((ZZ32[2], ZZ32), ZZ32)`; `(ZZ32[2,2], ZZ32) = ([1 2; 3 4], 5)`; a local `var` | 'Type mismatch binding' or 'not assignable' | `3.0`; `10`; `10`; `15` |
| `(ZZ32[3], ZZ32) = ([1 2], 3)`; `(ZZ32[2], ZZ32) = ([1.5 2.5], 3)` | 'Type mismatch binding ((1,2),3) ...'; '... ((1.5,2.5),3) ...' | 'Type mismatch binding (__DefaultVector[\ZZ32,2\],3) ...'; unchanged |
| `f[\T, U\](x: T, y: U) where { T extends A, U extends B }` at `(Ob, Ob)` | `1` | 'Ob must subtype A'; compiled: 'is not applicable to an argument of type (Ob, Ob)' |
| `f[\T, U\](x: T, y: U) where { T extends Box[\U\] }` at `(BoxZ, "s")`, `BoxZ extends Box[\ZZ32\]`; at `(BoxZ, 3)` | `1`; `1` | 'BoxZ must subtype Box[\String\]'; `1` |
| `tf[\T\](x: T) where { T extends Object }` at `(1, 2)` | `1` | '(ZZ32,ZZ32) must subtype Object' |
| dotted `Holder.m(Ob)`, `m[\T\](x: T): ZZ32 where { T extends A }`; the same in a generic object | `1`; `1` | `1`; `1` (NEW-E-1) |
| functional `g(Ot, Ob)`, `g[\X\](self, x: X): ZZ32 where { X extends A }` in `trait Tg`, and in `trait Tg[\S\]` | `1`; `1` | 'Failed to find any matching overload, args = (Ot,Ob)'; the same. Met, `g(Ot, Oa)`: `1` on both |
| `f[\T\](x: T) where { T extends A } = 1` beside `f(x: B) = 2`, `A`, `B` unrelated traits | `A 1`, `B 2` | refused at load, '... fails the Meet Rule: neither is found to be more specific than the other or to exclude it, and no declaration is found that is more specific than both ...'; compiled: accepted (rc 0) |
| the same with `A excludes { B }`; beside `f(x: Oa)` | `1, 2`; `Oa 2, Oa2 1` | the same |
| `where { U extends B }` first, `T extends A` second, `A excludes { B }`, calls on `Oa`, `Ob`; the pair renamed | `A 2, B 2`; `A 1, B 1` | `A 1, B 2`; `A 1, B 2`; compiled: 'There are multiple declarations of f with the same parameter type' (R-871) |
| `f[\T\](x: T) where { T extends A }` beside `f[\T\](x: T)`, and beside `f[\U\](x: U)` | refused, 'fails because their parameter lists have the same types' | the same (NEW-E-2) |
| R-871's `pick[\U\](u: U) where { U extends Named }` beside `pick(z: ZZ32)` | `named cat`, `int` | the same |
| `mx[\T extends StandardTotalOrder[\T\]\]` at `(3, 4)`, `("a", "b")`; `T extends ZZ64` at a `ZZ32`; `T extends RR64` at a `ZZ32`; `T extends { A, B }` at `C`; `T extends Number` over `List[\T\]`; `ZZ32 -> T`; `I extends Index` at `(1, 2)`; a generic object `Bx[\T extends Shape\](Circle)` | `4 b`; `3`; `3.0`; `1`; `2`; `2`; `(1,2)`; `Circle` | the same |
| `Holder().pick2(Circle, n)` for `n: ZZ32`, `T extends Shape` | 'Actual type ZZ32 out of bounds for variable T' | 'Cannot unify ZZ32 with Shape, the bound of T' |
| `Bx(n)` for `object Bx[\T extends Shape\](x: T)`; `tp[\T extends ZZ64\](p: (T, T))` at `(z, z)` | '** bug! Meet(ZZ32, Shape) not a singleton: []'; '** bug! Meet(ZZ32, ZZ64) not a singleton: []' | 'Cannot unify ZZ32 with Shape, the bound of T'; 'Cannot unify (ZZ32,ZZ32) ... with (T, T) ... abm=T=(BOTTOM,ZZ64)' (R-1211's tuple promotion) |
| `k((a, a))` for `k[\T extends Object\](x: T)`, `a: ZZ32` | '** bug! Meet((ZZ32,ZZ32), Object) not a singleton: []' | 'Cannot unify (ZZ32,ZZ32) with Object, the bound of T'; checker (`FORTRESS_LIBRARY=one bin/fortress typecheck`, this build): 'is not applicable to an argument of type (ZZ32, ZZ32).' With `(1, 2)`: the checker prints no error (NEW-E-3) |

The compiled tests named by the rung's mechanisms (96 programs of `ProjectFortress/compiler_tests/` whose names hold Where, Bound, Postfix, ArrayLiteral, TupleBinding, TupleParameter or GenericMethod), each under walk, old against new: 95 print the same (73 run clean on both, 22 fail on both). One differs: `XXXWhereBoundFunctionCall.fss`, where the old code fails in the body, 'Cannot find definition for method show given receiver "s"', and the new refuses the call, 'String must subtype Shows', the specification's answer. Walk's suite program `tests/WhereBoundOverloadWalk.fss` prints `PASS` on both; the demo `demos/aStar.fss` prints 'Cost 83', 'Cost 109' and exits 0 on both.

No line of the diff writes a mutable variable, a field, an atomic block or a library's state: the array that R-1105 builds is new at each binding, and the other fixes read declarations. So no run at one thread beside four; the harness runs at four.

The failure-mode question: the rung turns three loud failures into the values the specification gives (R-1163, R-1105, R-1248) and two quiet runs into refusals (R-1256; the where-generic pair above by the Meet Rule); a mis-sized literal in a tuple stays refused. No failure becomes a quiet wrong value.

## 5. Findings and fixes

1. **A dotted generic method's own where clause is not checked** (both codes, the table): P-151 ("A `where` condition on a function's or a method's own static parameters bounds them") settles it. Home 2: `tests/XXXWhereBoundOwnParamMethodCallWalk.fss` with its `.test`, row NEW-E-1 in `record.md`. Not fixed here: its site is `GenericMethod.Factory.make` (`values/GenericMethod.java:67-79`), a file outside the section, and R-1256's row is a generic function's call (fork X3).
2. **A declaration with a where clause beside the same declaration without one is refused as a duplicate** (both codes): P-151 and P-45 make the declared domains `A` and `Any`, the first strictly inside the second. Home 2: `tests/XXXGenericWhereBesideUnboundedWalk.fss`, row NEW-E-2. R-1248's claim, a shared symbolic instance, is fixed for this pair too (its key now differs); the refusal has another cause, shown by the renamed pair, refused on the base.
3. **The compiled checker accepts a tuple of numerals under an `Object` bound** (the table): "Relationships between Types" lists tuple types apart from `Object`, so the call is ill-typed. Row NEW-E-3 only; its expected-failure checker test is left (leftForGather), since this rung's files hold no compiled test folder and a compiled test run needs the library order on this build, which this role does not run.
4. **R-471's first case had no gated assertion**, though the rung's change answers it (REPORT.md section 10 and 15 named it). Home 1: `tests/GenericBoundObjectTupleRefusedWalk.fss` with `load_exception_contains=Cannot unify`. The worker read fork X3 as keeping the rung from writing it; the test changes no behaviour and closes no row, and the record's rule that a defect the report names has its home settles it (`tests-writing.md`, "How a defect is recorded", item 1). R-471's closing stays the curator's question.
5. **`record.md` said a functional method's own clause is not checked** ("read in the code, no run shows it"); the runs show it refused. Corrected, with the reach of R-1105's change, the Meet Rule refusal of the where-generic beside a plain overload, and a note for R-1025, whose notes say "Only a declaration builds the paste" while an assignment of a tuple now builds its literal.
6. **The revision box** described the satisfied rule without the return clause that the new sentence asks (the brief's step 7, fork E1). Corrected in `source-code.tex` and the decision record's copy; plain text, so the gather's one build of the specification checks it.
7. **A citation**: `trait-parameters.tex:349-350` in `REPORT.md` and `record.md` is `:351-352` ("Static parameters may have constraints placed on them in a where clause.").

The fixes, each a correction, each settled:

| commit | finding | settled by |
|---|---|---|
| `7ac941dd04` | 4 | `tests-writing.md`, "How a defect is recorded", item 1; types-vals-vars.tex, "Relationships between Types" |
| `324367d706` | 1, 2, 3, 5, 7 | P-151; P-45; the same item 2; "Relationships between Types" |
| `1fd6b0c202` | 6 | the brief's step 7; CLIMB-BATCH-38.md, fork E1 |
| `432995bdcf` | 7, my own first correction of it, which named `:350-351` | `sed -n 351,352p Specification/basic/trait-parameters.tex` |

The new tests' runs:

```
$ old-fortress.sh /home/user/fortress-base38c <tree>/tmp/old-caches GenericBoundObjectTupleRefusedWalk.fss     (06:59:26)
Expected failure: GenericBoundObjectTupleRefusedWalk on the old code, walk refuses it at load with the InterpreterBug '** bug! Meet((ZZ32,ZZ32), Object) not a singleton: []', which does not contain 'Cannot unify', so the harness would report it red ('Refused at load, but did not satisfy load_exception_contains'); exit code 1
rc=1
com.sun.fortress.exceptions.InterpreterBug: GenericBoundObjectTupleRefusedWalk.fss:7:16-23:
** bug! Meet((ZZ32,ZZ32), Object) not a singleton: []
$ harness-one.sh <scratch>/h1 GenericBoundObjectTupleRefusedWalk.fss .test XXXWhereBoundOwnParamMethodCallWalk.fss .test XXXGenericWhereBesideUnboundedWalk.fss     (06:59:42, the rung's build)
 OK Saw expected refusal at load
 Saw expected failure: loaded and ran, not refused at load
 OK Saw expected exception
OK (3 tests)
```

The first new expected failure, changed for one run so that its call is a generic function's, which walk now refuses: 'Refused at load as its keys name', 'Tests run: 1,  Failures: 1' (red), then restored and green above.

Walk's suite: not run again; my commits change no code. The gate's count of `tests/` grows by these three files, 949 against the worker's 946.

## 6. The ledger and the sibling sites

- `ledger.py find --open` on "where method walk", "where clause walk", "not a singleton", "postfix walk", "array literal tuple", "where functional method", "same types where", "numeral tuple" and "Missing value": no open row holds NEW-E-1, NEW-E-2 or NEW-E-3; R-1157's whole new line adds 'Missing value: +', which no open row holds, so it widens nothing.
- The worker's rows that stay, and why (REPORT.md section 13), read and agreed: R-1291 to PLAN's walk rung; R-770 and the four rows of "Import Statements" untouched by the revision; R-471 left to the curator.
- R-1025's claim, a bare literal assigned, stays true; its note is for the gather.

## 7. Verdict

Approved: the rung is right with my corrections, none contested. Head after: the commit of this file.
