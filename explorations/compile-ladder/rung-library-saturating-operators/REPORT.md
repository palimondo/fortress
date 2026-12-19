# Rung B: the specification's saturating operators in the one library, and the prelude's swapped spellings fixed

problem: the one library declares none of the specification's saturating operators, `grep -c -E 'BOXPLUS|BOXMINUS|BOXDOT|BOXTIMES'` printing 0 for `Library/FortressLibrary.fsi` and `.fss` and `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi` and `.fss` (R-797); the compiler's prelude binds its box spellings to the wrapping helpers and its dot spellings to the saturating ones, with `BOXCROSS` and `DOTCROSS` and no `DOTTIMES` (R-348), at `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:671-683` on the base 2350a5d511
spec: `Specification/basic/operators/opr-overview.tex:205-209` ("Addition and Subtraction Operators": saturating addition and subtraction ⊞ and ⊟, "These operations do not overflow.") and `:172-176` ("Multiplication, Division, Modulo, and Remainder Operators": saturating multiplication ⊡ or ⊠); on `ZZ`, `Specification/basic-lib/basic-integers.tex:427-474` (each does "exactly the same thing" as the plain operation)
precedent: the library's wrapping operators (F-130): abstract on `Integral`, `Library/FortressLibrary.fsi:477-486` on the base, and per type a `builtinPrimitive` binding of the type's wrapping helper, as `ZZ32`'s `DOTPLUS` at `Library/FortressLibrary.fss:902-903` and `NN32`'s at `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:312-313`; on `ZZ`, `DOTPLUS` binds the plain `+`'s helper, `Library/FortressLibrary.fss:1232-1233`
deviation: none against the precedent's form; each saturating declaration sits beside its wrapping sibling with the same header shape and a binding of the sibling's class. Against the specification's spelling: no unary `BOXPLUS` (the specification lists it on `ZZ`, `basic-integers.tex:417-424`), as the precedent declares no unary `DOTPLUS` (R-429; fork X7's way not taken) `Specification/basic-lib/basic-integers.tex:417`
historical: `Library/FortressLibrary.fsi`, `Library/FortressLibrary.fss`, `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi`, `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss`, `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi`, `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss`, `ProjectFortress/compiler_tests/IntegerLiteralsFolding.fss`, `ProjectFortress/library_tests/Integer3.fss`, `Integer4.fss`, `NN32.fss`, `NN64.fss`, `ZZ.fss`, `ShiftTest2.fss`, `AverageTest.fss` (each present at `a874948ac`; `git cat-file -e a874948ac:PATH`)

## 1. What changed and why

The goal: on both paths and under either library, `BOXPLUS` (⊞), `BOXMINUS` (⊟, binary and prefix), `BOXDOT` (⊡) and `BOXTIMES` (⊠) on `ZZ32`, `ZZ64`, `NN32` and `NN64` stop at the type's bounds, and on `ZZ` are the plain operations, as `Specification/basic/operators/opr-overview.tex:172-176` and `:205-209` and `Specification/basic-lib/basic-integers.tex:427-474` give them; and the dot spellings `DOTPLUS`, `DOTMINUS` and `DOTTIMES` wrap under either library, so that one test means the same under both (P-73, P-38).

Four commits on `wip/rung-library-saturating-operators`, one a step, then the step-7 list's new line (`81ef4ba5e9`, section 9) and this report:

1. `1ef1e81d9e`, the test first: `ProjectFortress/tests/SaturatingOperatorsWalk.fss` (no `.test`, below, decision 2). On each of `ZZ32`, `ZZ64`, `NN32` and `NN64`, each operator at both bounds and inside them, every value asserted by the rule (as `ZZ32` MAX ⊞ 1 is MAX and `NN32` 0 ⊟ 1 is 0); on `ZZ` each operator against the plain one and at a value past 64 bits. 119 asserts.
2. `9e20f09fb9`, the one library: 30 declarations in the apis (25 in `FortressLibrary.fsi`, 5 in `FortressBuiltin.fsi`) and 30 in the components, 25 of them `builtinPrimitive` bindings and 5 `Integral`'s bodiless copies.
   - `Integral`, abstract, beside the wrapping siblings: `Library/FortressLibrary.fsi:478` (prefix `BOXMINUS`), `:482` (`BOXPLUS`), `:485` (`BOXMINUS`), `:490-491` (`BOXDOT`, `BOXTIMES`); the component's bodiless copies `Library/FortressLibrary.fss:771`, `:775`, `:778`, `:783-784`.
   - `ZZ32`: api `Library/FortressLibrary.fsi:625`, `:628`, `:631`, `:636-637`; bindings `Library/FortressLibrary.fss:905-906` `simpleIntArith.intSaturatingNeg`, `:911-912` `intSaturatingAdd`, `:917-918` `intSaturatingSub`, `:927-930` `intSaturatingMul` (both `BOXDOT` and `BOXTIMES`).
   - `ZZ64`: api `:702`, `:705`, `:708`, `:713-714`; bindings `Library/FortressLibrary.fss:1027-1028` `simpleLongArith.longSaturatingNeg`, `:1033-1034` `longSaturatingAdd`, `:1039-1040` `longSaturatingSub`, `:1049-1052` `longSaturatingMul`.
   - `NN64`: api `:551`, `:554`, `:557`, `:562-563`; bindings `Library/FortressLibrary.fss:1145-1146` `simpleUnsignedLongArith.unsignedLongSaturatingNeg`, `:1151-1152` `unsignedLongSaturatingAdd`, `:1157-1158` `unsignedLongSaturatingSub`, `:1167-1170` `unsignedLongSaturatingMul`.
   - `NN32`: api `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:150`, `:153`, `:156`, `:161-162`; bindings `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:310-311` `simpleUnsignedIntArith.unsignedIntSaturatingNeg`, `:316-317` `unsignedIntSaturatingAdd`, `:322-323` `unsignedIntSaturatingSub`, `:332-335` `unsignedIntSaturatingMul`.
   - `ZZ`: api `Library/FortressLibrary.fsi:773`, `:776`, `:779`, `:784-785`; bindings `Library/FortressLibrary.fss:1265-1266` `simpleArbitraryPrecisionArith.neg`, `:1271-1272` `add`, `:1277-1278` `sub`, `:1287-1290` `mul`: the plain operation's helper, as `ZZ`'s `DOTPLUS` binds `add`.
3. `ddcf4f2360`, R-348's test lines respelled (89 lines in nine programs, section 5) and `compiler_tests/XXXBoxDotSpellingsRungW` promoted to `BoxDotSpellingsRungW` with `BoxDotSpellingsRungWLink.test` (`tests=BoxDotSpellingsRungW`, `link`) and `BoxDotSpellingsRungW.test` (`link`, `run`, `run_out_contains=PASS`), as `tests-writing.md`, "Promoting an `XXX` test", gives a run-time pair. `NativeHelperFamilyIntegersCompiled` is left: it calls helpers, and its messages name the specification's meaning.
4. `5223f1dce1`, the prelude (section 6): 48 lines of `CompilerBuiltin.fsi` and `.fss`, no declaration added, no other line changed.

Every helper named existed: none was written, and none was missing. `nativeHelpers/` is not edited.

## 2. The test first, and the passes

The walk half, on the base's code, through the harness, before any library source was edited (the tree at `2350a5d511`, the test file untracked):

    echo "Expected failure: the harness reports SaturatingOperatorsWalk red (FAILURES!!! Tests run: 1, Failures: 1), walk refusing the program before its run because the one library declares no saturating operator: 'Operator BOXPLUS is not defined' (or the same for BOXMINUS, BOXDOT or BOXTIMES)."
    explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-library-saturating-operators/h1 ProjectFortress/tests/SaturatingOperatorsWalk.fss

    # harness-one 2026-12-19T06:42:48Z; tree 2350a5d511; nproc=4; load 0.82 1.08 0.58; ... cache empty
    tmp/rung-library-saturating-operators/h1/tests/SaturatingOperatorsWalk.fss:124:18-22:
        Operator BOXDOT is not defined.
    FAILURES!!!
    Tests run: 1,  Failures: 1,  Errors: 0

(the glyph spellings print as `Operator ? is not defined.` in the same run, the console's encoding).

The compiled half on the one library, on the base's code:

    echo "Expected failure: on the base's code, fortress compile of SaturatingOperatorsWalk.fss with FORTRESS_LIBRARY=one exits non-zero with static errors, the checker finding no BOXPLUS, BOXMINUS, BOXDOT or BOXTIMES on the fixed-size integers: 'Operator ... is not defined' or '... is not applicable'."
    FORTRESS_LIBRARY=one explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base42b <worktree>/tmp/rung-library-saturating-operators/old-caches-one compile SaturatingOperatorsWalk.fss

    .../oldone/SaturatingOperatorsWalk.fss:19:17-22:
        Operator ? is not defined.
    .../oldone/SaturatingOperatorsWalk.fss:31:17-21:
        Operator BOXDOT is not defined.
    EXIT=255

`BOXDOT is not defined` shows the one library in use: the prelude declares `BOXDOT` on `ZZ32`.

After step 2, walk, through the harness:

    explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-library-saturating-operators/h1 ProjectFortress/tests/SaturatingOperatorsWalk.fss
    # harness-one 2026-12-19T06:44:14Z; tree 1ef1e81d9e; ...
    . interpret tmp/rung-library-saturating-operators/h1/tests/SaturatingOperatorsWalk
     OK (time = 12831ms)
    OK (1 test)

After step 2, compiled on the one library, by the gate's step-7 driver over a list of my own holding `tests/SaturatingOperatorsWalk.fss	one`:

    explorations/coordinator/tools/suite-compiled/run.sh tmp/rung-library-saturating-operators/list-step1.tsv - tmp/rung-library-saturating-operators/suite1 tmp/rung-library-saturating-operators/suite1-out
    LISTED	1	PASS 1	FAIL 0	LEAVES 0	GONE 0
    CANDIDATES	0	JOINS 0
    EXIT=0

Its build of the one library's fourteen components (`one_library_tests/OneLibraryComponents.test`) printed `OK (14 tests)`: every new binding is rewritten by the compiled path, and the checker accepts each against its helper's Java signature.

## 3. Where the fix belongs, and the precedent search

The place: the map's row "the numeric tower" (`explorations/coordinator/map/spec-to-implementation.md:323`) points to its sections 4.2 and 4.3, the interpreter's library's number types and the prelude's; its hierarchy there is stale (`:382` has `ZZ32` extend `ZZ64`, where the types are flat siblings, P-43), so the place is read from the tree: the integer types' operators in `Library/FortressLibrary.fsi` and `.fss`, `NN32`'s in `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi` and `.fss`, the prelude's in `CompilerBuiltin.fsi` and `.fss`, each bound to a helper of `nativeHelpers/` that both paths run (P-58). The library's own way (`library.md`, "Designing a change"): an operation that the library has for one family, the wrapping operators, is declared the same way for its sibling family.

The precedent, counted: the wrapping operators, F-130. In `Library/FortressLibrary.fsi` on the base, `DOTPLUS`, `DOTMINUS` (binary and prefix) and `DOTTIMES` are declared on five places (`Integral` abstract, `ZZ32`, `ZZ64`, `NN64`, `ZZ`: 20 declarations, `grep -c` over the api) and on `NN32` in `FortressBuiltin.fsi` (4); each body in the components is a `builtinPrimitive` of the type's helper class, `Wrapping*` on the fixed-width types and the plain operation's helper on `ZZ`. The saturating set follows it declaration for declaration, plus `BOXDOT` beside `BOXTIMES`, since the specification gives saturating multiplication two spellings (`opr-overview.tex:174-175`).

The ways the language and the library offer, weighed:

- `builtinPrimitive` bindings of the existing saturating helpers (taken; P-58, P-73, fork X7);
- bodies written in Fortress over the wrapping or overflowing operators, as a `typecase` on overflow: not taken, the library binds every arithmetic operator of these types to a helper, and a Fortress body would decide saturation a second time beside the helpers that the prelude binds (the drift check's rule);
- declarations on the four fixed-width types only, off `Integral`: not taken, generic code over `Integral` could not use them (fork X7);
- a prefix `BOXPLUS`: not taken, the wrapping set holds no prefix `DOTPLUS` either (fork X7; R-429 stays open).

## 4. What the specification settles

The specification settles every asserted value: saturating addition, subtraction and multiplication "do not overflow" and are the box spellings (`opr-overview.tex:205-209`, `:174-176`); a result past a bound is that bound, the meaning of saturation, and the helpers compute it so. On `ZZ` the box operators "do exactly the same thing" as `+`, `-` and the product (`basic-integers.tex:434-435`, `:446`, `:458-459`, `:474`). Prefix ⊟ on an unsigned type gives the negative of a positive value, below 0, so 0; the helpers `unsignedIntSaturatingNeg` and `unsignedLongSaturatingNeg` answer 0 for every value (`simpleUnsignedIntArith.java:147-149`, `simpleUnsignedLongArith.java:160-162`), and the test asserts 0 at 0, 1 and MAX.

## 5. R-348's test lines, respelled (step 3)

The rule (fork X10): a line whose asserted value tells wrapping from saturation apart takes the specification's spelling of the meaning it asserts: a wrapping assert `DOTPLUS`, `DOTMINUS` or `DOTTIMES`, a saturating one `BOXPLUS`, `BOXMINUS` or `BOXTIMES`. `BOXCROSS` and `DOTCROSS` go. Each value is kept, and a message that names the line's spelling is respelled with it. A line whose value does not tell the meanings apart (a reserved point; decision 4) keeps what its program tests: beside a sibling line of the other spelling at the same operands and value (the team's `Integer3`, `Integer4`, `NN32`, `NN64`, `ZZ` and `IntegerLiteralsFolding`, which assert each spelling in turn) it keeps its spelling, `BOXCROSS` becoming `BOXTIMES` and `DOTCROSS` `DOTTIMES` as their declarations are renamed; alone (`IntSemanticsRungB.fss:126-127` and `:129-131`, the zero cases of the saturating helpers that its rung added, `explorations/compile-ladder/rung-int-semantics-compiled/REPORT.md:72`) it keeps the helper it ran, the prelude's `DOTMINUS` and `DOTCROSS` then being saturating, so it takes `BOXMINUS` and `BOXTIMES`. `ShiftTest2`'s and `AverageTest`'s `BOXCROSS` lines are linear congruential steps whose overflow is ignored (`ShiftTest2.fss:27`, "Overflow is ignored"; the shift tests compare the step with `<<`, which wraps), so they mean wrapping and take `DOTTIMES`.

Two consequences, each a reserved point: `Integer3.fss` and `Integer4.fss` each now hold three pairs of equal asserts, `:115-117` and `:121-123`, since the prelude's two wrapping products (`BOXDOT`, `BOXCROSS`) map onto the specification's one wrapping spelling `DOTTIMES`; every value is kept, as the brief asks. `NativeHelperFamilyIntegersCompiled.fss:90-110` names `DOTMINUS`, `DOTPLUS` and `DOTTIMES` only in messages that already name the wrapping meaning of the helpers it calls, and stays.

Each line, before and after (89 lines; a long line is cut after its first 110 characters on both sides, its message's specification citation unchanged):

- `ProjectFortress/compiler_tests/IntSemanticsRungB.fss`:
  - `:126` `assert((DOTMINUS zero).asString, "0", "ZZ32 DOTMINUS 0, basic-integers.tex, section \"Integers\", unary opr -, ...` -> `assert((BOXMINUS zero).asString, "0", "ZZ32 BOXMINUS 0, basic-integers.tex, section \"Integers\", unary opr -, ...`
  - `:127` `assert((DOTMINUS zeroL).asString, "0", "ZZ64 DOTMINUS 0, basic-integers.tex, section \"Integers\", unary opr - ...` -> `assert((BOXMINUS zeroL).asString, "0", "ZZ64 BOXMINUS 0, basic-integers.tex, section \"Integers\", unary opr - ...`
  - `:128` `assert((DOTMINUS lMin).asString, "9223372036854775807", "ZZ64 DOTMINUS MIN saturates, Integer4.fss:95")` -> `assert((BOXMINUS lMin).asString, "9223372036854775807", "ZZ64 BOXMINUS MIN saturates, Integer4.fss:95")`
  - `:129` `assert((zeroL DOTCROSS fiveL).asString, "0", "ZZ64 0 DOTCROSS 5, basic-integers.tex, section \"Integers\", opr ...` -> `assert((zeroL BOXTIMES fiveL).asString, "0", "ZZ64 0 BOXTIMES 5, basic-integers.tex, section \"Integers\", opr ...`
  - `:130` `assert((fiveL DOTCROSS zeroL).asString, "0", "ZZ64 5 DOTCROSS 0, basic-integers.tex, section \"Integers\", opr ...` -> `assert((fiveL BOXTIMES zeroL).asString, "0", "ZZ64 5 BOXTIMES 0, basic-integers.tex, section \"Integers\", opr ...`
  - `:131` `assert((zeroL DOTCROSS lTwoPow32).asString, "0", "ZZ64 0 DOTCROSS 2^32, basic-integers.tex, section \"Integers ...` -> `assert((zeroL BOXTIMES lTwoPow32).asString, "0", "ZZ64 0 BOXTIMES 2^32, basic-integers.tex, section \"Integers ...`
  - `:132` `assert((lMin DOTCROSS twoL).asString, "-9223372036854775808", "ZZ64 MIN DOTCROSS 2 saturates, row 348, Integer ...` -> `assert((lMin BOXTIMES twoL).asString, "-9223372036854775808", "ZZ64 MIN BOXTIMES 2 saturates, row 348, Integer ...`
  - `:133` `assert((lMin DOTCROSS mOneL).asString, "9223372036854775807", "ZZ64 MIN DOTCROSS -1 saturates, row 348, Intege ...` -> `assert((lMin BOXTIMES mOneL).asString, "9223372036854775807", "ZZ64 MIN BOXTIMES -1 saturates, row 348, Intege ...`
  - `:134` `assert((lTwoPow32 DOTCROSS lTwoPow31).asString, "9223372036854775807", "ZZ64 2^32 DOTCROSS 2^31 saturates, row ...` -> `assert((lTwoPow32 BOXTIMES lTwoPow31).asString, "9223372036854775807", "ZZ64 2^32 BOXTIMES 2^31 saturates, row ...`
- `ProjectFortress/compiler_tests/IntegerLiteralsFolding.fss`:
  - `:14` `assert((3 BOXCROSS 3) = 9)` -> `assert((3 BOXTIMES 3) = 9)`
  - `:15` `assert((3 DOTCROSS 3) = 9)` -> `assert((3 DOTTIMES 3) = 9)`
- `ProjectFortress/library_tests/Integer3.fss`:
  - `:70` `assert((seven BOXCROSS five) = 35)` -> `assert((seven BOXTIMES five) = 35)`
  - `:71` `assert((seven DOTCROSS five) = 35)` -> `assert((seven DOTTIMES five) = 35)`
  - `:83` `assert((minusSeven BOXCROSS five) = -35)` -> `assert((minusSeven BOXTIMES five) = -35)`
  - `:84` `assert((minusSeven DOTCROSS five) = -35)` -> `assert((minusSeven DOTTIMES five) = -35)`
  - `:94` `assert(BOXMINUS minValue = minValue)` -> `assert(DOTMINUS minValue = minValue)`
  - `:95` `assert(DOTMINUS minValue = maxValue)` -> `assert(BOXMINUS minValue = maxValue)`
  - `:99` `assert((huge BOXPLUS huge) = twiceHuge)` -> `assert((huge DOTPLUS huge) = twiceHuge)`
  - `:100` `assert((minusHuge BOXPLUS minusHuge) = minusTwiceHuge)` -> `assert((minusHuge DOTPLUS minusHuge) = minusTwiceHuge)`
  - `:101` `assert((huge DOTPLUS huge) = maxValue)` -> `assert((huge BOXPLUS huge) = maxValue)`
  - `:102` `assert((minusHuge DOTPLUS minusHuge) = minValue)` -> `assert((minusHuge BOXPLUS minusHuge) = minValue)`
  - `:105` `assert((minusHuge BOXMINUS huge) = minusTwiceHuge)` -> `assert((minusHuge DOTMINUS huge) = minusTwiceHuge)`
  - `:106` `assert((huge BOXMINUS minusHuge) = twiceHuge)` -> `assert((huge DOTMINUS minusHuge) = twiceHuge)`
  - `:107` `assert((minusHuge DOTMINUS huge) = minValue)` -> `assert((minusHuge BOXMINUS huge) = minValue)`
  - `:108` `assert((huge DOTMINUS minusHuge) = maxValue)` -> `assert((huge BOXMINUS minusHuge) = maxValue)`
  - `:115` `assert((huge BOXDOT huge) = 0)` -> `assert((huge DOTTIMES huge) = 0)`
  - `:116` `assert((semihuge BOXDOT semihuge) = 0)` -> `assert((semihuge DOTTIMES semihuge) = 0)`
  - `:117` `assert((minusHuge BOXDOT huge) = 0)` -> `assert((minusHuge DOTTIMES huge) = 0)`
  - `:121` `assert((huge BOXCROSS huge) = 0)` -> `assert((huge DOTTIMES huge) = 0)`
  - `:122` `assert((semihuge BOXCROSS semihuge) = 0)` -> `assert((semihuge DOTTIMES semihuge) = 0)`
  - `:123` `assert((minusHuge BOXCROSS huge) = 0)` -> `assert((minusHuge DOTTIMES huge) = 0)`
  - `:124` `assert((huge DOTCROSS huge) = maxValue)` -> `assert((huge BOXTIMES huge) = maxValue)`
  - `:125` `assert((semihuge DOTCROSS semihuge) = maxValue)` -> `assert((semihuge BOXTIMES semihuge) = maxValue)`
  - `:126` `assert((minusHuge DOTCROSS huge) = minValue)` -> `assert((minusHuge BOXTIMES huge) = minValue)`
- `ProjectFortress/library_tests/Integer4.fss`:
  - `:70` `assert((seven BOXCROSS five) = 35)` -> `assert((seven BOXTIMES five) = 35)`
  - `:71` `assert((seven DOTCROSS five) = 35)` -> `assert((seven DOTTIMES five) = 35)`
  - `:83` `assert((minusSeven BOXCROSS five) = -35)` -> `assert((minusSeven BOXTIMES five) = -35)`
  - `:84` `assert((minusSeven DOTCROSS five) = -35)` -> `assert((minusSeven DOTTIMES five) = -35)`
  - `:94` `assert(BOXMINUS minValue = minValue)` -> `assert(DOTMINUS minValue = minValue)`
  - `:95` `assert(DOTMINUS minValue = maxValue)` -> `assert(BOXMINUS minValue = maxValue)`
  - `:99` `assert((huge BOXPLUS huge) = twiceHuge)` -> `assert((huge DOTPLUS huge) = twiceHuge)`
  - `:100` `assert((minusHuge BOXPLUS minusHuge) = minusTwiceHuge)` -> `assert((minusHuge DOTPLUS minusHuge) = minusTwiceHuge)`
  - `:101` `assert((huge DOTPLUS huge) = maxValue)` -> `assert((huge BOXPLUS huge) = maxValue)`
  - `:102` `assert((minusHuge DOTPLUS minusHuge) = minValue)` -> `assert((minusHuge BOXPLUS minusHuge) = minValue)`
  - `:105` `assert((minusHuge BOXMINUS huge) = minusTwiceHuge)` -> `assert((minusHuge DOTMINUS huge) = minusTwiceHuge)`
  - `:106` `assert((huge BOXMINUS minusHuge) = twiceHuge)` -> `assert((huge DOTMINUS minusHuge) = twiceHuge)`
  - `:107` `assert((minusHuge DOTMINUS huge) = minValue)` -> `assert((minusHuge BOXMINUS huge) = minValue)`
  - `:108` `assert((huge DOTMINUS minusHuge) = maxValue)` -> `assert((huge BOXMINUS minusHuge) = maxValue)`
  - `:115` `assert((huge BOXDOT huge) = 0)` -> `assert((huge DOTTIMES huge) = 0)`
  - `:116` `assert((semihuge BOXDOT semihuge) = 0)` -> `assert((semihuge DOTTIMES semihuge) = 0)`
  - `:117` `assert((minusHuge BOXDOT huge) = 0)` -> `assert((minusHuge DOTTIMES huge) = 0)`
  - `:121` `assert((huge BOXCROSS huge) = 0)` -> `assert((huge DOTTIMES huge) = 0)`
  - `:122` `assert((semihuge BOXCROSS semihuge) = 0)` -> `assert((semihuge DOTTIMES semihuge) = 0)`
  - `:123` `assert((minusHuge BOXCROSS huge) = 0)` -> `assert((minusHuge DOTTIMES huge) = 0)`
  - `:124` `assert((huge DOTCROSS huge) = maxValue)` -> `assert((huge BOXTIMES huge) = maxValue)`
  - `:125` `assert((semihuge DOTCROSS semihuge) = maxValue)` -> `assert((semihuge BOXTIMES semihuge) = maxValue)`
  - `:126` `assert((minusHuge DOTCROSS huge) = minValue)` -> `assert((minusHuge BOXTIMES huge) = minValue)`
- `ProjectFortress/library_tests/NN32.fss`:
  - `:60` `assert((seven BOXCROSS five) = 35)` -> `assert((seven BOXTIMES five) = 35)`
  - `:61` `assert((seven DOTCROSS five) = 35)` -> `assert((seven DOTTIMES five) = 35)`
  - `:85` `assert(maxValue BOXPLUS 1 = 0)` -> `assert(maxValue DOTPLUS 1 = 0)`
  - `:86` `assert(maxValue DOTPLUS 1 = maxValue)` -> `assert(maxValue BOXPLUS 1 = maxValue)`
- `ProjectFortress/library_tests/NN64.fss`:
  - `:76` `assert(five DOTPLUS maxValue = maxValue)` -> `assert(five BOXPLUS maxValue = maxValue)`
  - `:77` `assert(five BOXPLUS maxValue = four)` -> `assert(five DOTPLUS maxValue = four)`
  - `:82` `assert(zero BOXMINUS one = maxValue)` -> `assert(zero DOTMINUS one = maxValue)`
  - `:83` `assert(zero DOTMINUS five = zero)` -> `assert(zero BOXMINUS five = zero)`
  - `:101` `assert((seven BOXCROSS five) = 35)` -> `assert((seven BOXTIMES five) = 35)`
  - `:102` `assert((seven DOTCROSS five) = 35)` -> `assert((seven DOTTIMES five) = 35)`
  - `:103` `assert((maxValue DOTCROSS two) = maxValue)` -> `assert((maxValue BOXTIMES two) = maxValue)`
  - `:105` `assert((maxValue BOXCROSS three) = nValue)` -> `assert((maxValue DOTTIMES three) = nValue)`
- `ProjectFortress/library_tests/ZZ.fss`:
  - `:58` `assert((seven BOXCROSS five) = 35)` -> `assert((seven BOXTIMES five) = 35)`
  - `:59` `assert((seven DOTCROSS five) = 35)` -> `assert((seven DOTTIMES five) = 35)`
- `ProjectFortress/library_tests/ShiftTest2.fss`:
  - `:27` `result := result BOXCROSS 2    (*) Overflow is ignored` -> `result := result DOTTIMES 2    (*) Overflow is ignored`
  - `:37` `result := result BOXCROSS 2    (*) Overflow is ignored` -> `result := result DOTTIMES 2    (*) Overflow is ignored`
  - `:47` `result := result BOXCROSS 2    (*) Overflow is ignored` -> `result := result DOTTIMES 2    (*) Overflow is ignored`
  - `:57` `result := result BOXCROSS 2    (*) Overflow is ignored` -> `result := result DOTTIMES 2    (*) Overflow is ignored`
  - `:201` `yseed := yseed BOXCROSS ymult` -> `yseed := yseed DOTTIMES ymult`
  - `:202` `yshift = (yseed DIV 1'0000_16) BITXOR (yseed BOXCROSS 1'0000_16)` -> `yshift = (yseed DIV 1'0000_16) BITXOR (yseed DOTTIMES 1'0000_16)`
  - `:203` `intSeed := intSeed BOXCROSS intMult` -> `intSeed := intSeed DOTTIMES intMult`
  - `:205` `longSeed := longSeed BOXCROSS intMult` -> `longSeed := longSeed DOTTIMES intMult`
  - `:207` `unsignedIntSeed := unsignedIntSeed BOXCROSS unsignedIntMult` -> `unsignedIntSeed := unsignedIntSeed DOTTIMES unsignedIntMult`
  - `:209` `unsignedLongSeed := unsignedLongSeed BOXCROSS unsignedIntMult` -> `unsignedLongSeed := unsignedLongSeed DOTTIMES unsignedIntMult`
- `ProjectFortress/library_tests/AverageTest.fss`:
  - `:123` `intSeed := intSeed BOXCROSS intMult` -> `intSeed := intSeed DOTTIMES intMult`
  - `:125` `intSeed := intSeed BOXCROSS intMult` -> `intSeed := intSeed DOTTIMES intMult`
  - `:128` `longSeed := longSeed BOXCROSS intMult` -> `longSeed := longSeed DOTTIMES intMult`
  - `:130` `longSeed := longSeed BOXCROSS intMult` -> `longSeed := longSeed DOTTIMES intMult`
  - `:133` `unsignedIntSeed := unsignedIntSeed BOXCROSS unsignedIntMult` -> `unsignedIntSeed := unsignedIntSeed DOTTIMES unsignedIntMult`
  - `:135` `unsignedIntSeed := unsignedIntSeed BOXCROSS unsignedIntMult` -> `unsignedIntSeed := unsignedIntSeed DOTTIMES unsignedIntMult`
  - `:138` `unsignedLongSeed := unsignedLongSeed BOXCROSS unsignedIntMult` -> `unsignedLongSeed := unsignedLongSeed DOTTIMES unsignedIntMult`
  - `:140` `unsignedLongSeed := unsignedLongSeed BOXCROSS unsignedIntMult` -> `unsignedLongSeed := unsignedLongSeed DOTTIMES unsignedIntMult`

## 6. The prelude (step 4)

On `ZZ32`, `ZZ64`, `NN32` and `NN64` each box spelling now binds its operation's saturating helper and each dot spelling the wrapping one, by swapping the helper that each declaration already named with its sibling's: every helper was imported and used before, and is after. `BOXCROSS` becomes `BOXTIMES`, over the saturating product, and `DOTCROSS` becomes `DOTTIMES`, over the wrapping one, on `ZZ` too, where both remain the plain product. No declaration is added; no other line changes; `grep` finds no prelude body that calls one of these spellings. Each line, before and after (`NN32` and `NN64` shown by their helper inside the prelude's `jMake...` conversions):

- `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi`:
  - `:129` `opr BOXCROSS(self, other:ZZ): ZZ` -> `opr BOXTIMES(self, other:ZZ): ZZ`
  - `:130` `opr DOTCROSS(self, other:ZZ): ZZ` -> `opr DOTTIMES(self, other:ZZ): ZZ`
  - `:173` `opr BOXCROSS(self, other:ZZ64): ZZ64` -> `opr BOXTIMES(self, other:ZZ64): ZZ64`
  - `:174` `opr DOTCROSS(self, other:ZZ64): ZZ64` -> `opr DOTTIMES(self, other:ZZ64): ZZ64`
  - `:236` `opr BOXCROSS(self, other:ZZ32): ZZ32` -> `opr BOXTIMES(self, other:ZZ32): ZZ32`
  - `:237` `opr DOTCROSS(self, other:ZZ32): ZZ32` -> `opr DOTTIMES(self, other:ZZ32): ZZ32`
  - `:292` `opr BOXCROSS(self, other:NN32): NN32` -> `opr BOXTIMES(self, other:NN32): NN32`
  - `:293` `opr DOTCROSS(self, other:NN32): NN32` -> `opr DOTTIMES(self, other:NN32): NN32`
  - `:352` `opr BOXCROSS(self, other:NN64): NN64` -> `opr BOXTIMES(self, other:NN64): NN64`
  - `:353` `opr DOTCROSS(self, other:NN64): NN64` -> `opr DOTTIMES(self, other:NN64): NN64`
- `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss`:
  - `:536` `opr BOXCROSS(self, other:ZZ): ZZ = BItoZZ(jAPMul(ZZtoBI(self),ZZtoBI(other)))` -> `opr BOXTIMES(self, other:ZZ): ZZ = BItoZZ(jAPMul(ZZtoBI(self),ZZtoBI(other)))`
  - `:537` `opr DOTCROSS(self, other:ZZ): ZZ = BItoZZ(jAPMul(ZZtoBI(self),ZZtoBI(other)))` -> `opr DOTTIMES(self, other:ZZ): ZZ = BItoZZ(jAPMul(ZZtoBI(self),ZZtoBI(other)))`
  - `:586` `opr BOXMINUS(self): ZZ64 = jLongWrappingNeg(self)` -> `opr BOXMINUS(self): ZZ64 = jLongSaturatingNeg(self)`
  - `:587` `opr DOTMINUS(self): ZZ64 = jLongSaturatingNeg(self)` -> `opr DOTMINUS(self): ZZ64 = jLongWrappingNeg(self)`
  - `:589` `opr BOXPLUS(self, other:ZZ64): ZZ64 = jLongWrappingAdd(self,other)` -> `opr BOXPLUS(self, other:ZZ64): ZZ64 = jLongSaturatingAdd(self,other)`
  - `:590` `opr DOTPLUS(self, other:ZZ64): ZZ64 = jLongSaturatingAdd(self,other)` -> `opr DOTPLUS(self, other:ZZ64): ZZ64 = jLongWrappingAdd(self,other)`
  - `:592` `opr BOXMINUS(self, other:ZZ64): ZZ64 = jLongWrappingSub(self,other)` -> `opr BOXMINUS(self, other:ZZ64): ZZ64 = jLongSaturatingSub(self,other)`
  - `:593` `opr DOTMINUS(self, other:ZZ64): ZZ64 = jLongSaturatingSub(self,other)` -> `opr DOTMINUS(self, other:ZZ64): ZZ64 = jLongWrappingSub(self,other)`
  - `:595` `opr BOXDOT(self, other:ZZ64): ZZ64 = jLongWrappingMul(self,other)` -> `opr BOXDOT(self, other:ZZ64): ZZ64 = jLongSaturatingMul(self,other)`
  - `:597` `opr BOXCROSS(self, other:ZZ64): ZZ64 = jLongWrappingMul(self,other)` -> `opr BOXTIMES(self, other:ZZ64): ZZ64 = jLongSaturatingMul(self,other)`
  - `:598` `opr DOTCROSS(self, other:ZZ64): ZZ64 = jLongSaturatingMul(self,other)` -> `opr DOTTIMES(self, other:ZZ64): ZZ64 = jLongWrappingMul(self,other)`
  - `:671` `opr BOXMINUS(self): ZZ32 = jIntWrappingNeg(self)` -> `opr BOXMINUS(self): ZZ32 = jIntSaturatingNeg(self)`
  - `:672` `opr DOTMINUS(self): ZZ32 = jIntSaturatingNeg(self)` -> `opr DOTMINUS(self): ZZ32 = jIntWrappingNeg(self)`
  - `:674` `opr BOXPLUS(self, other:ZZ32): ZZ32 = jIntWrappingAdd(self,other)` -> `opr BOXPLUS(self, other:ZZ32): ZZ32 = jIntSaturatingAdd(self,other)`
  - `:675` `opr DOTPLUS(self, other:ZZ32): ZZ32 = jIntSaturatingAdd(self,other)` -> `opr DOTPLUS(self, other:ZZ32): ZZ32 = jIntWrappingAdd(self,other)`
  - `:677` `opr BOXMINUS(self, other:ZZ32): ZZ32 = jIntWrappingSub(self,other)` -> `opr BOXMINUS(self, other:ZZ32): ZZ32 = jIntSaturatingSub(self,other)`
  - `:678` `opr DOTMINUS(self, other:ZZ32): ZZ32 = jIntSaturatingSub(self,other)` -> `opr DOTMINUS(self, other:ZZ32): ZZ32 = jIntWrappingSub(self,other)`
  - `:680` `opr BOXDOT(self, other:ZZ32): ZZ32 = jIntWrappingMul(self,other)` -> `opr BOXDOT(self, other:ZZ32): ZZ32 = jIntSaturatingMul(self,other)`
  - `:682` `opr BOXCROSS(self, other:ZZ32): ZZ32 = jIntWrappingMul(self,other)` -> `opr BOXTIMES(self, other:ZZ32): ZZ32 = jIntSaturatingMul(self,other)`
  - `:683` `opr DOTCROSS(self, other:ZZ32): ZZ32 = jIntSaturatingMul(self,other)` -> `opr DOTTIMES(self, other:ZZ32): ZZ32 = jIntWrappingMul(self,other)`
  - `:765` `opr BOXMINUS(self): NN32` over `jUnsignedIntWrappingNeg` -> `opr BOXMINUS(self): NN32` over `jUnsignedIntSaturatingNeg`
  - `:766` `opr DOTMINUS(self): NN32` over `jUnsignedIntSaturatingNeg` -> `opr DOTMINUS(self): NN32` over `jUnsignedIntWrappingNeg`
  - `:768` `opr BOXPLUS(self, other:NN32): NN32` over `jUnsignedIntWrappingAdd` -> `opr BOXPLUS(self, other:NN32): NN32` over `jUnsignedIntSaturatingAdd`
  - `:769` `opr DOTPLUS(self, other:NN32): NN32` over `jUnsignedIntSaturatingAdd` -> `opr DOTPLUS(self, other:NN32): NN32` over `jUnsignedIntWrappingAdd`
  - `:771` `opr BOXMINUS(self, other:NN32): NN32` over `jUnsignedIntWrappingSub` -> `opr BOXMINUS(self, other:NN32): NN32` over `jUnsignedIntSaturatingSub`
  - `:772` `opr DOTMINUS(self, other:NN32): NN32` over `jUnsignedIntSaturatingSub` -> `opr DOTMINUS(self, other:NN32): NN32` over `jUnsignedIntWrappingSub`
  - `:774` `opr BOXDOT(self, other:NN32): NN32` over `jUnsignedIntWrappingMul` -> `opr BOXDOT(self, other:NN32): NN32` over `jUnsignedIntSaturatingMul`
  - `:776` `opr BOXCROSS(self, other:NN32): NN32` over `jUnsignedIntWrappingMul` -> `opr BOXTIMES(self, other:NN32): NN32` over `jUnsignedIntSaturatingMul`
  - `:777` `opr DOTCROSS(self, other:NN32): NN32` over `jUnsignedIntSaturatingMul` -> `opr DOTTIMES(self, other:NN32): NN32` over `jUnsignedIntWrappingMul`
  - `:831` `opr BOXMINUS(self): NN64` over `junsignedLongWrappingNeg` -> `opr BOXMINUS(self): NN64` over `junsignedLongSaturatingNeg`
  - `:832` `opr DOTMINUS(self): NN64` over `junsignedLongSaturatingNeg` -> `opr DOTMINUS(self): NN64` over `junsignedLongWrappingNeg`
  - `:834` `opr BOXPLUS(self, other:NN64): NN64` over `junsignedLongWrappingAdd` -> `opr BOXPLUS(self, other:NN64): NN64` over `junsignedLongSaturatingAdd`
  - `:835` `opr DOTPLUS(self, other:NN64): NN64` over `junsignedLongSaturatingAdd` -> `opr DOTPLUS(self, other:NN64): NN64` over `junsignedLongWrappingAdd`
  - `:837` `opr BOXMINUS(self, other:NN64): NN64` over `junsignedLongWrappingSub` -> `opr BOXMINUS(self, other:NN64): NN64` over `junsignedLongSaturatingSub`
  - `:838` `opr DOTMINUS(self, other:NN64): NN64` over `junsignedLongSaturatingSub` -> `opr DOTMINUS(self, other:NN64): NN64` over `junsignedLongWrappingSub`
  - `:840` `opr BOXDOT(self, other:NN64): NN64` over `junsignedLongWrappingMul` -> `opr BOXDOT(self, other:NN64): NN64` over `junsignedLongSaturatingMul`
  - `:842` `opr BOXCROSS(self, other:NN64): NN64` over `junsignedLongWrappingMul` -> `opr BOXTIMES(self, other:NN64): NN64` over `junsignedLongSaturatingMul`
  - `:843` `opr DOTCROSS(self, other:NN64): NN64` over `junsignedLongSaturatingMul` -> `opr DOTTIMES(self, other:NN64): NN64` over `junsignedLongWrappingMul`

## 7. The respelled tests under the prelude, before and after the prelude's fix

Before, on the base's prelude (the tree after step 3's edit, before step 4; the caches' prelude jars the base build's):

    echo "Expected failure (step 3, the prelude on the base's code, before its fix): compiler_tests/IntSemanticsRungB.test red at link and run, the prelude declaring no BOXTIMES ('Operator ... is not defined' or '... not applicable'); BoxDotSpellingsRungWLink.test green, BoxDotSpellingsRungW.test red at run, the prelude's BOXPLUS wrapping so that the first assert fails ('4294967295' expected, '0' seen) and PASS is never printed; library_tests/Integer.test red at compile, link and run of Integer3, Integer4, ShiftTest2 and AverageTest, the prelude declaring no BOXTIMES or DOTTIMES, its other five components green."
    ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh pre-c ProjectFortress/compiler_tests IntSemanticsRungB.test BoxDotSpellingsRungWLink.test BoxDotSpellingsRungW.test
    ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh pre-l ProjectFortress/library_tests Integer.test

    ProjectFortress/compiler_tests/IntSemanticsRungB.fss:129:17-23:
        Operator ⊠ is not defined.
    FAIL:  0 =/= 4294967295; boxplus is saturating addition on fixed-size integers; ...
    Tests run: 5,  Failures: 3,  Errors: 0
    . compile ProjectFortress/library_tests/Integer3 ProjectFortress/library_tests/Integer3.fss:70:17-23:
    File Integer3.fss has 13 errors.
    Tests run: 27,  Failures: 12,  Errors: 0

The 12 failures of `Integer.test` are the compile, link and run of `Integer3`, `Integer4`, `ShiftTest2` (10 errors) and `AverageTest` (8 errors); `Integer1`, `Integer2`, `IntegerChoose1`, `IntegerChoose2` and `ShiftTest` pass.

After step 4 and the library order (the five compiles each `rc=0`, `fortress.CompilerBuiltin.jar` rewritten at 06:51:27 after the edit at 06:50:54):

    ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh post-c ProjectFortress/compiler_tests IntSemanticsRungB.test BoxDotSpellingsRungWLink.test BoxDotSpellingsRungW.test
    OK (5 tests)
    ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh post-l ProjectFortress/library_tests Integer.test
    OK (27 tests)

The four programs that no test file runs, compiled and run under the fixed prelude, one direct run each (`cd ProjectFortress && ../bin/fortress compile P.fss && ../bin/fortress run P`):

    == compiler_tests/IntegerLiteralsFolding
    compile rc=0
    run rc=0
    == library_tests/NN32
    compile rc=0
    PASS
    run rc=0
    == library_tests/NN64
    compile rc=0
    PASS
    run rc=0
    == library_tests/ZZ
    compile rc=0
    PASS
    run rc=0

(`IntegerLiteralsFolding` prints nothing: it ends without a `println`, and none of its `assert(flag)` calls failed.)

## 8. The stages (step 5)

Both ran once on the final code, commit `5223f1dce1` (the tree clean, no change of code after either started), detached, under `nice -n 19`:

    explorations/coordinator/tools/checker-count/run.sh tmp/rung-library-saturating-operators/checker-count-postedit.txt tmp/rung-library-saturating-operators/cc-post
    explorations/coordinator/tools/distance/run.sh tmp/rung-library-saturating-operators/distance-postedit.txt tmp/rung-library-saturating-operators/dist-post

The count, against the last landed gate's table (`explorations/compile-ladder/climb-batch-42/gate/checker-count.txt`):

    diff explorations/compile-ladder/climb-batch-42/gate/checker-count.txt tmp/rung-library-saturating-operators/checker-count-postedit.txt
    (no output; diff rc=0)

so `#total 0`, `#locations 0`, `#crash none`, every api 0, as before. The distance, against the gate's `distance.txt`:

    explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-42/gate/distance.txt tmp/rung-library-saturating-operators/distance-postedit.txt
    DISTANCE SAME   0

`dist-post/errors.tsv` holds its header only, as `explorations/compile-ladder/gate/distance-sites.tsv` does: no site moved. The fourteen components checked in 155 s, `FortressLibrary` 95 s (the stage's own line; a stage's seconds, not a timing of a program). No checker timing: the checker did not change.

## 9. Other runs the skill asks for, and the probes of four rows

- The demo driver (`tests-running.md`, "Outside the gate": an edit of the interpreter's library), once after the last edit of code, `bash tmp/run-demos.sh tmp/rung-library-saturating-operators/demos` on `5223f1dce1`: `demos: 52 run, 52 reached their end`. The seven `BirdCount1*` demos, each declaring its own `BOXPLUS` on its own trait beside the new ones of `Integral`, load and end. (The run leaves `ProjectFortress/demos/tennis051707`, `tennisRanking`'s output; it was removed.)
- The onelibrary track (`tests-running.md`, "When to run a whole suite": an edit of the fourteen components that `OneLibraryComponents.test` compiles), once, `ant testOneLibrary` on `5223f1dce1`: `Tests run: 250, Failures: 0, Errors: 0`, `BUILD SUCCESSFUL`, `Total time: 7 minutes 32 seconds`. No Java changed, so the build kept the caches (`Caches .../default_repository/caches kept`).
- Step 10, the interpreter's suite on the compiled path: no program of `tests/` other than the new test uses these operators (`git grep -E 'BOXPLUS|BOXMINUS|BOXDOT|BOXTIMES|⊞|⊟|⊡|⊠' -- ProjectFortress/tests` finds them only in messages that cite the specification's entries, `FixedWidthOverflowRungB.fss:28`, `:34` and `WrapOperatorsRungD.fss:77-84`, and in `PairsRunRangesWalk.fss:6`'s comment, whose `Library/Pairs.fss` declares its own `BOXPLUS`), so the list holds the new test on two lines, once under each library: `explorations/coordinator/tools/suite-compiled/run.sh tmp/rung-library-saturating-operators/list-step10.tsv - tmp/rung-library-saturating-operators/suite tmp/rung-library-saturating-operators/suite-out`:

      LISTED	2	PASS 1	FAIL 1	LEAVES 0	GONE 0
      FAIL	prelude	tests/SaturatingOperatorsWalk.fss	compile exit 255: File SaturatingOperatorsWalk.fss has 87 errors.

  Under the prelude the compile stops at the two-value `assert`, 'Could not check call to function assert', which the prelude declares only for `ZZ32`, `String` and `Character` (`tests-writing.md`, "A test program"); the program joins `explorations/compile-ladder/gate/suite-compiled.tsv` under `one`, in commit `81ef4ba5e9`.
- A walk program whose output changes (a reserved point): the operators that this rung declares at the top of the one library reach programs that use `BOXTIMES` as an operator parameter's argument. Four open rows' reproducers do (`explorations/compile-ladder/fix-deterministic-compile/probes/OrphanDiamondB.fss` for R-1486, `OprOwnOperator.fss` for R-1502, `explorations/reviews/dispatch-edge-suite-2026-12-17/probes/DeOprSameActual.fss` for R-1512, `explorations/reviews/operator-diamond-local-function-2026-12-18/probes/OdExclSingle.fss` for R-1519). Run under walk with a filled cache, the base's code through `old-fortress.sh` and this rung's code, each from a copy under `tmp/`, two change:

      OdExclSingle, base:   ** bug! Expect all oprefs to be top level ?
      OdExclSingle, rung:   Failed to find any matching overload, args = (Bar,3: ZZ32), overload = {
      OrphanDiamondB, base: ** bug! Expect all oprefs to be top level ?
      OrphanDiamondB, rung: Failed to find any matching overload, args = (Bar,3: ZZ32), overload = {

  Walk resolves the operator of `Bar BOXTIMES 3` at top level (R-1519's notes, `Evaluator.getOp`); it now finds the library's `BOXTIMES` and not `Baz`'s inherited method. The defect is R-1519's, unchanged in kind: the same probe on `OTIMES`, which no library declares, still stops `** bug! Expect all oprefs to be top level OTIMES` on this rung's code. `OprOwnOperator` and `DeOprSameActual` print the same refusal at load before and after. Compiled with `FORTRESS_LIBRARY=one`, all four compile as before on the base's code and this rung's (`OrphanDiamondB` stops 'Two arms of a dispatch method that their order cannot tell apart', `DeOprSameActual` 'Likely bug in static analysis', each as its row says), and on this rung's code `OprOwnOperator` prints 4 and `OdExclSingle` 1, as R-1502 and R-1519 say. record.md gives R-1519's whole new line, its claim's message the one its reproducer now shows. The dispatch edge-case suite's tests already use `OTIMES` for this reason (fork X18).

## 10. The drift check's places

The diff adds decision sites of one of the five kinds: the declaration that a call runs (a new functional operator on each integer type, and on `Integral`), each bound to a helper. For each, what it decides and where else the tree decides it:

- Saturation itself, a value clamped at a type's bound: decided by the helpers `simpleIntArith.intSaturating*`, `simpleLongArith.longSaturating*`, `simpleUnsignedIntArith.unsignedIntSaturating*` and `simpleUnsignedLongArith.unsignedLongSaturating*` (`ProjectFortress/src/com/sun/fortress/nativeHelpers/simpleIntArith.java:271-307`, `simpleLongArith.java:247-281`, `simpleUnsignedIntArith.java:124-159`, `simpleUnsignedLongArith.java:136-170`), which both libraries now bind: the one library's new bindings and the prelude's bodies name the same helpers. `grep -rli saturat ProjectFortress/src ProjectFortress/src-one` finds no other code that saturates an integer: walk's `interpreter/` has none, and `compiler/desugarer/IntegerLiteralFoldingVisitor.java:49` only leaves these operators unfolded. No second place.
- Which spelling saturates and which wraps: decided by the library declarations alone, one per type and spelling, in the one library and, until the switch-over, in the prelude; after this rung the two agree. The parser's tables (`parser/Literal.rats:258-276`, `parser_util/precedence_resolver/Operators.java:1052-1055`) map names to glyphs and give precedence, and decide no meaning. `compiler/desugarer/NumeralFoldJUTest.java:63` lists `BOXCROSS` and `DOTCROSS` among the operator names the fold leaves alone; it needs no declaration (fork X10) and decides nothing at run time.
- The code that each `builtinPrimitive` binding compiles to: unchanged code, `compiler/BuiltinPrimitiveRewriter.java` on the compiled path and `interpreter/glue/StaticNativeApp.java` under walk, as for every binding; no new rewrite.

No site decides again what code elsewhere already decides.

## 11. Each program run old against new

| program | base's code | this rung's code |
|---|---|---|
| `tests/SaturatingOperatorsWalk.fss`, walk, through the harness | refused at load, 'Operator BOXDOT is not defined.', `FAILURES!!!` | `OK (1 test)` |
| the same, compiled with `FORTRESS_LIBRARY=one` | compile refused, `EXIT=255` (`old-fortress.sh`) | `PASS` (step-7 driver) |
| `compiler_tests/IntSemanticsRungB.test`, `BoxDotSpellingsRungWLink.test`, `BoxDotSpellingsRungW.test`, respelled, prelude | `Tests run: 5, Failures: 3` | `OK (5 tests)` |
| `library_tests/Integer.test`, respelled, prelude | `Tests run: 27, Failures: 12` | `OK (27 tests)` |
| `IntegerLiteralsFolding`, `library_tests/NN32`, `NN64`, `ZZ`, respelled, prelude | not run (no test file runs them) | each compiles and runs, `rc=0` |
| the probe `NN64BoxDotZero` (section 12), walk and compiled one, at `9e20f09fb9` | not run (the operators had no declaration) | `ArithmeticException: / by zero` on both |
| R-1519's and R-1486's reproducers (`OdExclSingle.fss`, `OrphanDiamondB.fss`), walk, filled cache | '** bug! Expect all oprefs to be top level' | 'Failed to find any matching overload' (section 9) |
| R-1502's and R-1512's reproducers, walk; all four compiled with `FORTRESS_LIBRARY=one` | each row's message | the same |

## 12. Defects, each with its home

- **The saturating operators missing from the one library (R-797).** Home 1: this rung repairs it, asserted in `tests/SaturatingOperatorsWalk.fss`, plain, gated under walk, and tried by the gate's step 7 under the one library.
- **The prelude's swapped spellings and its missing `DOTTIMES` (R-348).** Home 1: repaired in the prelude, asserted by the respelled `compiler_tests/IntSemanticsRungB`, the promoted `compiler_tests/BoxDotSpellingsRungW` and `library_tests/Integer.test`'s `Integer3`, `Integer4`, `ShiftTest2` and `AverageTest`.
- **`NN64`'s saturating product by zero ends the run with a Java exception (NEW-B-1).** Measured by this rung's probe, on the one library of `9e20f09fb9` (unchanged through `5223f1dce1`):

      component NN64BoxDotZero ... ulZero: NN64 = 0 ... println("NN64 7 BOXDOT 0 = " || (ulSeven BOXDOT ulZero))
      timeout -k 5 120 bin/fortress NN64BoxDotZero.fss                       # walk, rc=1
      REACHED
      Exception in thread "main" java.lang.ArithmeticException
      Caused by: java.lang.ArithmeticException: / by zero
      FORTRESS_LIBRARY=one bin/fortress compile NN64BoxDotZero.fss ; bin/fortress run NN64BoxDotZero   # crc=0, rrc=1
      REACHED
      Caused by: java.lang.ArithmeticException: / by zero

  The cause, read in the code: `unsignedLongSaturatingMul` (`nativeHelpers/simpleUnsignedLongArith.java:148-153`) tests overflow by `divu(r, b) != a`, and `divu` (`:50-61`) computes `(n >>> 1) / d`, which throws for `d` 0. Its home: a ledger row, NEW-B-1, its reproducer `none` and its probe in the notes. The specification settles the answer (a product with 0 is 0 and these operations do not overflow, `opr-overview.tex:174-176`), which would make it home 2; but the batch's rule for a case that a defect still breaks (fork X18) keeps it out of a second file beside its family's home and has it wait for the rung that fixes it, test first, its row carrying its probe. Its fix is one line in the helper, which this rung's section keeps out of its files (`nativeHelpers/`: "a helper that is missing is reported, not written"). So `SaturatingOperatorsWalk` asserts `NN64` ⊡ and ⊠ with 0 only as the first operand (`0 BOXDOT MAX`, `0 BOXTIMES MAX`), and the fix's rung adds `MAX BOXDOT 0` and `MAX BOXTIMES 0` to that file. The prelude's `NN64` `BOXTIMES` (its `DOTCROSS` before) binds the same helper; no compiled test of the prelude multiplies an `NN64` by 0 with this operator.

## 13. Sentences of the specification this change makes false

- `Specification/appendices/changes.tex:5111-5112`, the Effect of the natives' entry: "377 of the 405 bindings of \library\ name a helper: the operators =, <, the prefix and infix - and ∸, +, ∔, ·, ×, juxtaposition, ⨰, ÷, REM, ... of the objects ℤ32 and ℤ64". After: 402 of the 430 bindings name a helper (`git grep -c 'builtinPrimitive("'` over the library's components less the compiler's, 405 at the base and 430 at `5223f1dce1`; 28 name a glue class before and after), and the operators of `ZZ32`, `ZZ64` and `ZZ` include ⊞, the prefix and infix ⊟, ⊡ and ⊠.
- The same Effect, `changes.tex:5126-5127`: "thirty-two bindings of the object ℕ64, its getter asNN32 among them, thirty-one of ℕ32". After: thirty-seven of `NN64` and thirty-six of `NN32` (`awk` over each object's body: 32 and 31 at the base, 37 and 36 now).

No other sentence: `grep -rn '~797\|~348' Specification --include=*.tex` prints nothing, and no `\note` or `\revision` box of `opr-overview.tex` or `basic-integers.tex` names these operators. The specification declares the operators added.

## 14. Points to report reached

- The declarations as made, each with its helper: section 1, step 2.
- The prelude's declarations before and after with their helpers, and each respelled test line before and after: sections 5 and 6.
- The walk test failing on the base under walk and compiled on the one library, each expected failure echoed, and passing on each path after; each respelled test file failing under the prelude before its fix and passing after: sections 2 and 7.
- The count's and the distance's tables against the last landed gate's: section 8, unchanged.
- Bindings that the compiled path could not rewrite or that walk refused at load: none. `OneLibraryComponents.test` compiled the fourteen components, `OK (14 tests)`, and walk loaded the library and ran the test.
- The drift check's places: section 10.
- Open rows citing the files edited, beyond the section's: section 15.
- Sentences of the specification made false: section 13.
- Reserved points: a binding the compiled path could not rewrite, or walk refused: none. A walk program whose output changes: two ungated probes, R-1519's and R-1486's reproducers, which pass `BOXTIMES` as an operator argument, now stop under walk with 'Failed to find any matching overload' in place of '** bug! Expect all oprefs to be top level' (section 9; R-1519's new line in record.md); no gated walk program changed (the gate's suites are the gate's), the 52 demos end, and the new test is the only gated walk program that uses the operators. A checker site the new declarations bring: none, the count unchanged. The lines of R-348's programs whose assert does not tell the meaning, and the spelling each was given: section 5's rule, the lines `IntSemanticsRungB.fss:126-127`, `:129-131` (alone: the saturating helper's spelling, `BOXMINUS`, `BOXTIMES`), and the sibling lines of `Integer3.fss`/`Integer4.fss:53-84`, `NN32.fss:51-54`, `:60-61`, `NN64.fss:74-75`, `:80-81`, `:85-86`, `:101-102`, `ZZ.fss:49-52`, `:58-59` and `IntegerLiteralsFolding.fss:8-17` (their spelling kept, CROSS to TIMES). A test of step 3 still failing under the prelude after step 4: none.

## 15. Open rows citing the files edited

`python3 explorations/coordinator/tools/ledger.py find --open --all --cites FILE` for each file edited (the test files edited are cited by no open row):

- Library/FortressLibrary.fsi: R-35, R-53, R-58, R-75, R-100, R-138, R-141, R-145, R-147, R-162, R-214, R-224, R-225, R-249, R-254, R-255, R-292, R-293, R-300, R-305, R-314, R-316, R-330, R-343, R-344, R-383, R-429, R-465, R-466, R-661, R-700, R-729, R-792, R-797, R-798, R-880, R-965, R-1000, R-1092, R-1115, R-1159, R-1161, R-1183, R-1184, R-1273, R-1275, R-1276, R-1277, R-1342, R-1346, R-1347, R-1480
- Library/FortressLibrary.fss: R-25, R-30, R-37, R-53, R-54, R-56, R-58, R-75, R-76, R-100, R-120, R-123, R-150, R-160, R-162, R-169, R-170, R-174, R-189, R-192, R-221, R-246, R-281, R-294, R-298, R-299, R-330, R-339, R-357, R-369, R-374, R-381, R-436, R-440, R-458, R-462, R-463, R-525, R-639, R-661, R-716, R-729, R-735, R-747, R-785, R-795, R-797, R-807, R-913, R-914, R-923, R-928, R-986, R-1000, R-1077, R-1079, R-1148, R-1152, R-1159, R-1161, R-1207, R-1209, R-1232, R-1356, R-1472, R-1473
- ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi: R-82, R-797, R-849, R-865, R-880, R-1000, R-1092, R-1231, R-1293
- ProjectFortress/LibraryBuiltin/FortressBuiltin.fss: R-82, R-363, R-374, R-524, R-797, R-913, R-928, R-1540
- ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi: R-75, R-305, R-316, R-330, R-349, R-442, R-772, R-792, R-965, R-1115, R-1179
- ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss: R-75, R-76, R-316, R-321, R-348, R-349, R-363, R-369, R-374, R-381, R-383, R-441, R-453, R-462, R-523, R-524, R-525, R-528, R-529, R-863, R-913, R-914, R-1059, R-1089, R-1206, R-1264, R-1473

Of these, four concern the operators this rung touches. R-797 and R-348 close with this rung (section "Rows" of its section; record.md). R-429, the unary ⊞, ∔ and `+`, stays: fork X7 declares no prefix `BOXPLUS`, as the library's wrapping set holds no prefix `DOTPLUS`, and its notes' last sentence, that the one library declares no saturating operator, is made false here, so record.md gives its whole new line. R-524 (the compiled `NN32` `^` saturating where it should overflow) cites `FortressBuiltin.fss` and `CompilerBuiltin.fss` for the power, a declaration this rung does not touch; it stays. Every other row cites another declaration of these files (ranges, arrays, strings, coercions, shifts, powers, the prelude's other gaps), which this rung leaves as it is; each stays, its declaration unedited (P-180; fork X3).

## 16. Decisions, each with the ways not taken

1. **The test's file and family.** A new walk program, `ProjectFortress/tests/SaturatingOperatorsWalk.fss`, as the section names it; no family home holds these operators (`git ls-files 'ProjectFortress/tests/*aturat*'` prints nothing; `tests/WrapOperatorsRungD.fss` is the wrapping operators' home, off step 7's list, and its file is not this rung's). One program for both paths (fork X18): walk through the harness, compiled by step 7, no compiled twin. Ways not taken: the cases written into `WrapOperatorsRungD.fss`, which the section does not give this rung and which step 7 does not run compiled; a `one_library_tests/` twin, which X18 rules out.
2. **No `.test` beside the walk test.** The section says "with its .test"; the walk harness reads a `.test` beside `tests/X.fss` only for its `load_` keys, a refusal at load, and reads one without such a key as no file (`ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:841-866`; its interpreter suite takes only the `.fss` and `.sh` files of the folder, `:947-966`), and each of the 200 `.test` files in `tests/` holds a `load_` key. A plain walk test passes with none (`tests-writing.md`, "Where a test goes, and how it passes"), and step 7 judges it by its own verdict. So the `.test` would say nothing. Ways not taken: an empty `.test`, a file with no effect; a `.test` with a `load_` key, which would turn the plain pass into an expected refusal.
3. **The values asserted.** Each operator at the type's upper and lower bound and inside them, the expected value a typed variable of the result's type (or a `ZZ32` numeral), so that `assert(x, y, msg)` compares two values of one type on both paths; `NN64` ⊡ and ⊠ by 0 with 0 first only (NEW-B-1). Way not taken: string comparisons through `asString`, as `IntSemanticsRungB` writes, which would lean on the compiled `NN32` rendering (R-326's history).
4. **The spelling of a line whose value does not tell the meanings apart** (section 5's rule). Beside a sibling of the other spelling it keeps its spelling; alone it keeps its helper. Ways not taken: every such line swapped by its helper, which would churn the team's tests of each spelling (`Integer3.fss:53-84`, `IntegerLiteralsFolding.fss:8-17`) to the same set of asserts, and drop `BOXDOT` from `IntegerLiteralsFolding` for a second `DOTTIMES` line; every such line kept by its spelling, which would move `IntSemanticsRungB.fss:126-131` off the saturating helpers whose zero guards they were written to hold (R-378's first clause, `rung-int-semantics-compiled/REPORT.md:72`).
5. **`ShiftTest2` and `AverageTest` take `DOTTIMES`.** Their `BOXCROSS` lines are linear congruential steps whose overflow is ignored (`ShiftTest2.fss:27`), so they mean wrapping. Way not taken: `BOXTIMES`, under which the seeds would stick at a bound.
6. **The duplicate asserts in `Integer3` and `Integer4`** (`:115-117` beside `:121-123`) are kept: each value is kept, as the section and `tests-writing.md` ("Keep every assertion") ask. Way not taken: deleting one triple, which drops a team assertion.
7. **The promotion's files**: the run-time pair's three files, renamed without `XXX`, as `tests-writing.md`, "Promoting an `XXX` test", gives (`BoxDotSpellingsRungW.fss`, `BoxDotSpellingsRungWLink.test` with `link`, `BoxDotSpellingsRungW.test` with `link`, `run` and `run_out_contains=PASS`); the program's `REACHED` line stays. Way not taken: a rename to a new topic name, the section naming `BoxDotSpellingsRungW`.
8. **The prelude's fix** swaps the helper of each box and dot declaration with its sibling's and renames `BOXCROSS` and `DOTCROSS` (fork X10). Ways not taken: X10's two, `BOXCROSS` and `DOTCROSS` kept beside new ⊠ and ⨰, or kept and swapped with no ⨰.
9. **NEW-B-1 reported, not fixed**: the one-line fix is in `nativeHelpers/`, which the section's files exclude, and X3 fixes no row beyond the section's. Way not taken: the helper fixed here, with `MAX BOXDOT 0` added to the test.

## 17. For the landing: other texts this change makes false

- FACTS F-130's sentence on the prelude's inverted spellings and its missing ⨰; P-73's sentence that the saturating operators "are not in the interpreter's library": record.md, "For FACTS", quotes both.
- The skill, for its writer after the landing: `.claude/skills/fortress-repo/references/compiler.md:51`, "Its `BOXPLUS`, `BOXMINUS`, `BOXDOT` and `BOXCROSS` wrap. Its `DOTPLUS`, `DOTMINUS` and `DOTCROSS` saturate, where the one library's `DOTPLUS`, `DOTMINUS` and `DOTTIMES` wrap. It declares no `DOTTIMES` (ledger R-348).", false: the prelude's box spellings saturate and its dot spellings wrap, with `BOXTIMES` and `DOTTIMES`, as the one library's do. `compiler.md:37`, "The case on record is the saturating and wrapping operators, whose spellings the prelude swaps (ledger R-348, P-73). The last item of the list below gives them.", is past. `references/tests-writing.md:123`, "Example: `compiler_tests/XXXBoxDotSpellingsRungW.test` and `BoxDotSpellingsRungWLink.test`.", names a pair promoted here; `compiler_tests/BoxDotSpellingsRungW.test` with `BoxDotSpellingsRungWLink.test` is now the plain form that "Promoting an `XXX` test" describes, and an example of the expected-failure pair needs another test.
- `library.md`'s bullet on the wrapping operators could name the saturating ones beside them; nothing in it is false.

## 18. Commands worked out

- The base's one-library compile through the old code: `FORTRESS_LIBRARY=one explorations/coordinator/tools/old-fortress.sh <base-build> <worktree>/tmp/<dir>/old-caches-one compile P.fss`, from a folder under the worktree's `tmp/` holding a copy of the program. With a fresh private folder the tool copies the base's prelude caches, and the compile analyses the one library itself; a compile that the checker refuses needs no one-library jars. It took under four minutes here.
- Step 7's driver on a list of one's own, without the prelude's 145 s: copy the tree's `default_repository/caches` to `<work-dir>/prelude/root/ladder-caches` and `pristine` first, as the gate's step 3 does.
