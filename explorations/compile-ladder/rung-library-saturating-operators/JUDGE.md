# Rung B, rung-library-saturating-operators: the judge's ruling on the contested fixes

Decision: **stands.** Both contested fixes are upheld, and nothing is reverted: the rung lands as `wip/rung-library-saturating-operators` holds it at `3c7c470d87`. One launch of this role worked the rung: no `JUDGE.md` was on the branch when I started, and the tree was clean at `3c7c470d87`, the branch's pushed head. I ran no build and no test; every result below is quoted from `SKEPTIC.md` or `REPORT.md` with the command that printed it, or read in the code.

## The question both fixes share

Each fix edits one line of a helper of `nativeHelpers/` that this rung's new bindings call, and adds two asserts to the rung's own test. The section's Files list `nativeHelpers/` under "Not": "`nativeHelpers/`, whose helpers exist (a helper that is missing is reported, not written)" (`explorations/coordinator/CLIMB-BATCH-42.md:1437`). The question is whether that line, with fork X3, keeps a *wrong* helper that the rung binds out of the rung.

It does not, for four reasons.

1. **A decision on record names this case.** P-38: "A helper of `nativeHelpers/` that the one library binds is fixed for the one library, and the prelude's value moves with it (F-313)." (`explorations/coordinator/POSITIONS.md:41`). Both helpers are bound by the one library from this rung on (`Library/FortressLibrary.fss:1168`, `:1170`; `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:333`, `:335`), and by the prelude (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:99`, `:138`, `:840`, `:842`). P-180, which the section lists among the decisions that the rung builds (`CLIMB-BATCH-42.md:1414`), adds: "a defect is fixed, not only recorded in the gap ledger ... A ledger row records a defect until its fix lands; it is no place to leave one." (`POSITIONS.md:33`). The decisions on record bind, and a fork is a default that "builds within a decision on record" (`CLIMB-BATCH-42.md:821`), so neither the section's Files nor X3 can carry a reading that P-38 rules out.
2. **The section's exclusion gives its reason, and the reason is a missing helper.** "whose helpers exist (a helper that is missing is reported, not written)" keeps the rung from writing new helpers. A helper that exists and answers wrongly is the case P-38 decides. The reserved points (`CLIMB-BATCH-42.md:1439`) name a binding that the compiled path cannot rewrite or that walk refuses at load; a wrong value is not among them.
3. **The defects are in the rung's own operators, so the fix is inside the rung's goal.** Step 1 asks "each value asserted by the specification's rule" and step 2 ends "The test passes on both paths" (`CLIMB-BATCH-42.md:1417-1418`). The specification gives one answer for each value: saturating multiplication on fixed-size integers is ⊡ or ⊠, and "These operations do not overflow." (`Specification/basic/operators/opr-overview.tex:173-175`). The zero for ⊡ and ⊠ is 0 (`Specification/basic-lib/basic-integers.tex:406`, said of `ZZ`, where the products are the plain one; on a fixed-size type the exact product 0 lies inside the bounds, so saturation leaves it). Without the fixes, two of the rung's new operators give a quiet wrong value or a Java crash, where before the rung the same program was refused at load ('Operator BOXDOT is not defined.', REPORT.md section 2). The worker's test held `0 BOXDOT MAX` on `NN64` but left out `MAX BOXDOT 0` because it crashes (REPORT.md section 12, decision 3): a test shaped round a defect of the rung's own operator.
4. **Nothing else in the batch is touched.** No other rung of run 2 names either file: `grep -n 'simpleUnsigned\|nativeHelpers' explorations/coordinator/CLIMB-BATCH-42.md` finds only rung B's section (`:466`, `:490`, `:1410`, `:1437`), fork X7 (`:829`) and run 3's rung I (`:1594`, `:1612`), which comes later and writes new helpers in the form of `simpleUnsignedIntArith`. No copy of either helper is under `src-one` (`git grep -l 'unsignedIntSaturatingMul\|unsignedLongSaturatingMul'` lists only the two helper classes and the three library components). Each fix is one line and a later commit can take it back.

The worker's strongest ground is X3's sentence "A step that turns out not to be small, because it reaches past the members that the section names, is reported, not widened." (`CLIMB-BATCH-42.md:825`). It is right that the edit reaches past the named members. It does not decide the case: X3 governs a worker's own steps, and a skeptic's fix that touches a path beyond the rung is the contested case that this ruling exists for, decided by the specification and the decisions on record; P-38 decides it. X3's other clause, "it fixes no row beyond its section's", which the worker cites (REPORT.md section 16, decision 9), does not reach either: neither defect had a row (`facts-extract.sh 'ledger-find:unsignedLongSaturatingMul'` and `'ledger-find:unsignedIntSaturatingMul'` find none, SKEPTIC.md "What I checked", item 8). Fork X18's rule that "A case that a defect still breaks waits for the rung that fixes it, test first" (`CLIMB-BATCH-42.md:840`) agrees with the fix: with it, this rung is the rung that fixes it, and the asserts were written first.

## `6fb22a0234`, NN64's saturating product by zero: upheld

- **The defect.** `unsignedLongSaturatingMul` tested overflow by `divu(r, b)` (`ProjectFortress/src/com/sun/fortress/nativeHelpers/simpleUnsignedLongArith.java:148-153` at `95a32087fa`), and `divu` computes `(n >>> 1) / d` for `d >= 0` (`:50-61`), so `b` 0 throws `java.lang.ArithmeticException`, which no Fortress `catch` sees. The worker measured it (REPORT.md section 12, probe `NN64BoxDotZero`, under walk and compiled with `FORTRESS_LIBRARY=one`):

      REACHED
      Exception in thread "main" java.lang.ArithmeticException
      Caused by: java.lang.ArithmeticException: / by zero

- **The fix.** `if (b == 0) return r;` before the division (`simpleUnsignedLongArith.java:150`), the line that its overflowing sibling already has (`:77`, in `unsignedLongOverflowingMul`, `:75-80`). For `b` other than 0 the helper is unchanged.
- **Test first.** Two asserts in the family's home, `tests/SaturatingOperatorsWalk.fss:164` and `:170`, seen failing on the worker's head and passing after (SKEPTIC.md, "Fixes"):

      explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-library-saturating-operators/skeptic/h1 ProjectFortress/tests/SaturatingOperatorsWalk.fss
      Caused by: java.lang.ArithmeticException: / by zero
      FAILURES!!!
      Tests run: 1,  Failures: 1,  Errors: 0

  then `OK (1 test)` after the fix and `ant compileAll`.

## `b48d2d0c1d`, NN32's saturating product past 2^63: upheld

- **The defect.** `unsignedIntSaturatingMul` multiplied the operands as longs and saturated only where `c > 0x00000000FFFFFFFFL` (`simpleUnsignedIntArith.java:136-140` at `95a32087fa`). The product of two `NN32` values reaches (2^32-1)^2 = 0xFFFFFFFE00000001, which as a signed long is negative, so the test misses it and `(int) c` keeps the low 32 bits, 1; and 3037000500^2 exceeds 2^63 by 145474192, whose low 32 bits are that number. The skeptic's runs print exactly these (SKEPTIC.md, "Programs", `SkSatEdges.fss` under walk and compiled with `FORTRESS_LIBRARY=one`):

      NN32 MAX BOXTIMES MAX = 1
      NN32 3037000500 BOXTIMES 3037000500 = 145474192

  The prelude had the same value under its old spelling on the base (`SkSatPreludeOld.fss` through `old-fortress.sh`: `prelude NN32 MAX DOTCROSS MAX = 1`), so this is P-38's case exactly: the defect moves into the one library with the binding, and the prelude's value moves with the fix.
- **The fix.** `if ((c & 0xFFFFFFFF00000000L) != 0) return -1;` (`simpleUnsignedIntArith.java:138`), the test that `toUnsignedIntOverflow` (`:25-29`) makes for the overflowing sibling `unsignedIntOverflowingMul` (`:56-59`). Since the true product is below 2^64, the long holds it exactly as an unsigned value, and its high 32 bits are non-zero exactly where the product passes the bound: right for every pair of operands.
- **Test first.** Two asserts, `tests/SaturatingOperatorsWalk.fss:122` and `:129`, seen failing on `6fb22a0234` and passing after (SKEPTIC.md, "Fixes"):

      FAIL: a NN32: 1 =/= a NN32: 4294967295; NN32 MAX BOXDOT MAX is MAX
      FAILURES!!!
      Tests run: 1,  Failures: 1,  Errors: 0

  then `OK (1 test)`.

## The suites after both fixes

The fixes edit two classes of `nativeHelpers/` that `builtinPrimitive` strings of the interpreter's library name, so the skill's runs on both paths were owed, and the skeptic ran them once on `b48d2d0c1d` (SKEPTIC.md, "The suites my fixes need"): `ant testQuick`, `Tests run: 2147, Failures: 0` (compiler), `Tests run: 86, Failures: 0` (library), `Tests run: 263, Failures: 0` (othercompiler); `ant testOneLibrary`, `Tests run: 250, Failures: 0, Errors: 0`; `ant testSystem`, four shards each `Failures: 0, Errors: 0`; the demos, `demos: 52 run, 52 reached their end`; the step-7 driver over its own list, `LISTED 1 PASS 1 FAIL 0`. No test of either library asserted the old wrong values.

## What each side had right

- **The worker** was right that `nativeHelpers/` stands under the section's "Not", that X3 tells a worker to report a step that reaches past the named members, and on NEW-B-1's cause and its one-line fix (REPORT.md section 12). It was wrong that the exclusion or X3 decides a wrong helper that the rung binds, against P-38 and P-180, and wrong that X18 keeps the case out for longer than the rung that fixes it.
- **The skeptic** was right on both defects, their values, their cause and their fixes, on P-38 as the deciding decision, and on the reading of the exclusion's own reason. Two of its grounds overreach. "MAX times MAX is the both-bounds case that step 1 asks": step 1's "each operator at both bounds" is met by the worker's `MAX BOXDOT 2` and `0 BOXDOT MAX` (`tests/SaturatingOperatorsWalk.fss:121`, `:125`, `:160`, `:163`); the ground is step 1's "each value asserted by the specification's rule", step 2's pass on both paths, and P-38. And "X3 names rows" answers only X3's clause on rows; its clause on steps that reach past the named members does reach the edit, and is answered by P-38, not by its wording.

## Lines this ruling keeps

The ruling restores or keeps no respelled test line, removes no call, and changes no message that a `.test` key pins: the two commits add four asserts, `tests/SaturatingOperatorsWalk.fss:122`, `:129`, `:164` and `:170`, to a walk test that has no `.test` (REPORT.md section 16, decision 2), and touch no line of R-348's eleven programs. So no line list is owed.

## For the gather and the landing

- Neither draft row, NEW-B-1 nor NEW-B-2, is filed: record.md files each only "if the judge reverts" its fix (`explorations/compile-ladder/rung-library-saturating-operators/record.md`, "Ledger"). Its finding 4 and its new FACTS entry, which state the fixed helpers, stand.
- The files edited outside the section's Files, a point the skeptic lists: `ProjectFortress/src/com/sun/fortress/nativeHelpers/simpleUnsignedLongArith.java:150` and `simpleUnsignedIntArith.java:138`, each reversible, each upheld here by P-38.
- No sentence of the specification is made false by the fixes: they change no binding and no count (REPORT.md section 13's two sentences stand as they are).

## For the curator

Nothing: after the specification, P-38 and P-180, one answer remains for each fix. One form item for the coordinator: the section's Files named `nativeHelpers/` as "Not" with a reason that covers only a missing helper (`CLIMB-BATCH-42.md:1437`), which led the worker to leave a defect of its own operators unfixed. A later section that binds existing helpers can say that a wrong helper the rung binds is fixed in the helper, test first, by P-38.
