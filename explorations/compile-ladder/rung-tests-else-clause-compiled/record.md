# Record lines of rung T, rung-tests-else-clause-compiled

## The finding

Eleven more programs of `ProjectFortress/tests/` pass compiled against the one library by their own verdict, and stand in `explorations/compile-ladder/gate/suite-compiled.tsv` under `one`: ArrayFactoryNumberTypes, InferExpectedTypeCall, InferVarargs, IntegerConversionsWalk, IntegerMaxNumMinNum, IntegerMinMaxRungM, IntegerPowerContractWalk, NumeralLeftOfRR32Walk, NumeralWithNN32, RR32SiblingRungV and ZZ32BigEndsWalk. The conditions: the one library at `1426ef3878`, `FORTRESS_THREADS=1`, each file from pristine caches. The evidence, by step 7's tool, `explorations/coordinator/tools/suite-compiled/run.sh`, over a list of the eighteen files: `LISTED 18 PASS 11 FAIL 7 LEAVES 0 GONE 0`. All eighteen pass under walk, `harness-one.sh`: `OK (18 tests)`. What it means: from the landing, step 7 holds compiled the integer types' `MIN`, `MAX`, `MINMAX`, `MAXNUM`, `MINNUM` and averages, their conversions and bounds, their powers, and the array factories at the twelve number types.

Seven of the eighteen still stop, none at the respelled line. Three stop at R-1277 alone in the checker, IntSemanticsRungI (`:57-62`), NativeHelperShiftPowerWalk (`:105`, `:114`, `:171`, `:172`) and WrapOperatorsRungD (`:40`, `:42`, `:68`), thirteen shifts of a value by a written numeral, and step 7 tries them on the merged tree with rung N's rule. InferCoercionRungK stops at NEW-T-1, StringAvFlat at NEW-T-2, IntegerOrderNumerals at R-339 and R-661, and NatValueZZ32Walk at its `.test` key, which names walk's message alone. Detail: REPORT.md, section 3.

## FACTS

No new entry. The library's `||` over `(String, Any)`, on which the respelled clause rests, is in F-259.

Changes to entries that stand, each a Limit sentence that the landing makes false:

- F-138: delete "Limit: `tests/IntegerMinMaxRungM.fss` and `tests/IntegerMaxNumMinNum.fss` stop in the compiled checker at their `else` clause (R-1293), so step 7 runs neither." The gate's sentence that follows then reads: "Gated by `tests/IntegerMinMaxRungM.fss` and `tests/IntegerMaxNumMinNum.fss`, under walk and, by step 7, compiled against the one library."
- F-616: replace "Limit: the test's file stops in the compiled checker at its `else` clause (R-1293), so step 7 does not run it; a copy without that line passed compiled once. Test: `tests/IntegerMaxNumMinNum.fss` (`floatPairs`), under walk." by "Test: `tests/IntegerMaxNumMinNum.fss` (`floatPairs`), under walk and, by step 7, compiled against the one library."
- F-617: replace "Limit: the test's file stops in the compiled checker at its `else` clause (R-1293), so step 7 does not run it; a copy without that line passed compiled once. Test: `tests/IntegerConversionsWalk.fss`, under walk." by "Test: `tests/IntegerConversionsWalk.fss`, under walk and, by step 7, compiled against the one library."
- F-610: in "Limit: the test's file stops in the compiled checker (R-1293, R-1277), so step 7 does not run it", R-1293 goes. Whether the sentence stands at R-1277 is step 7's verdict on `tests/NativeHelperShiftPowerWalk.fss` on the merged tree.
- F-97: the list's counts, 477 programs with 474 under `one`, become 488 with 485 by this rung alone; the gate's list on the merged tree gives the final ones.
- F-133: after "`SUFFIX_SUM`'s values under walk by `tests/IntegerOrderNumerals.fss`", a limit may be added: "compiled against the one library `SUFFIX_SUM` dies in its loop (R-339)".

## Rows that the gather closes

- R-1293: `ledger.py close 1293 --commit <the merged commit of b0981e5865> --test ProjectFortress/tests/IntegerMaxNumMinNum.fss`. No program of the seventeen is refused at its `else` clause; the seven that still stop do so for causes that other rows, or the settled fixes below, hold.
- R-1653: `ledger.py close 1653 --commit <the merged commit of 1426ef3878> --test ProjectFortress/tests/ArrayFactoryNumberTypes.fss`.

## Rows that take a note

Each row's line with its note added passes `ledger.py check --rows`.

- R-339, the note: So dies `SUFFIX_SUM`'s loop (`tests/IntegerOrderNumerals.fss:60`).
- R-661, the note: Also `Library/Shuffle.fss:23`.

## New rows

NEW-T-1, in section "3. Traits, objects and components", beside R-1275; NEW-T-2, in section "10. Strings, maps and printing"; NEW-T-3 and NEW-T-4, in section "12. The compiled path: constructs, crashes and the switch-over", beside R-1293 and R-1080. `ledger.py find --open` on their words prints no row that holds any of them. Each passes `ledger.py check --rows` but for its number.

| NEW-T-1 | `tests/InferCoercionRungK.fss:21` is ill-typed under the static rules: `sameAddK[\T extends Number\]` adds two `T` values, `a + b`, and `Number` declares no operator, so the compiled checker refuses the call that walk dispatches on the values | NEGATIVE-VERIFIED | library bug (tests) | silent | `ProjectFortress/tests/InferCoercionRungK.fss` | climb batch 43 rung T | siblings: R-1275. Generic code over `T extends Number` calls no operator that the number types declare, by the curator's rule. Compiled against the one library at 1426ef3878, the file's one error: 'Could not check call to operator +', each declaration 'not applicable to an argument of type (T, T)', at :21:59. Fix: bound `T` as the library's `+` over arrays does, `T extends { Number, AdditiveGroup[\T\] }` (`Library/FortressLibrary.fsi:3037`); a copy with that bound prints PASS under walk and compiled, so step 7's list then gains the program. |
| NEW-T-2 | `Library/String.fsi` declares no getter `avFlat` on the object `StringStats`, which `Library/String.fss:529` defines, so the compiled checker refuses `s.stats().avFlat` in a program that walk runs: 'String.StringStats has no getter called avFlat' | NEGATIVE-VERIFIED | library bug (library) | `basic/components/source-code.tex`, "Import Statements" | `ProjectFortress/one_library_tests/XXXOneLibraryStringStatsAvFlat.test` | climb batch 43 rung T | The api lists `StringStats`'s other five getters (`Library/String.fsi:37-44`), and the omission is the team's: its api at a874948ac lacks `avFlat` too, while its own `tests/LongStringTests.fss:107` reads it. The checker is right to refuse a member that the api does not state; walk looks the getter up on the value. `tests/StringAvFlat.fss:17` stops there compiled, its one error against the one library at 1426ef3878. Fix: declare `getter avFlat(): RR32` in the api's `StringStats`. Workaround: read it in `s.stats().asString`. |
| NEW-T-3 | `tests/ArrayElementAlgebra.fss:6` is ill-typed under the static rules: `shown(v: Any)` reads `v.asString` and `v.ilkName`, and `Any` declares no member, so the compiled checker refuses the program, which walk runs | NEGATIVE-VERIFIED | library bug (tests) | `basic/expressions/field-access.tex`, "Dotted Field Accesses" | `ProjectFortress/tests/ArrayElementAlgebra.fss` | climb batch 43 rung T | siblings: R-1293, R-1602. Compiled against the one library at 3d09c14fc3, the file's two errors: 'Any has no getter called asString' (:6:25), 'Any has no getter called ilkName' (:6:48). Fix: open `v` in a `typecase`, `o: Object => o.asString \|\| " : " \|\| o.ilkName`, `else => "" \|\| v`. A copy so respelled passes under walk; compiled, it dies at R-1602, `v.zero` in the library's `matrix(v)` (`Library/FortressLibrary.fss:3521`), so the program joins step 7's list after that repair. |
| NEW-T-4 | on the compiled path the void value written as the argument of a function whose one parameter has type `Any` stops the code generator: `f(())` for `f(x: Any)` ends 'Error trying to close method scope' | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/types-vals-vars.tex`, "Special Types" | `ProjectFortress/compiler_tests/XXXVoidArgumentAtAnyCompiled.test` | climb batch 43 rung T | siblings: R-1080, R-339. Under both libraries at 3d09c14fc3, 'ArrayIndexOutOfBoundsException: Index -1 out of bounds for length 0' in ASM's frames. Read in the code: `evalArg` emits nothing for a `VoidLiteralExpr`, whatever the parameter's type (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:9394-9395`). Walk runs the call. Workaround: bind the value first, `v: Any = ()`, then `f(v)`, which compiles and runs. |

## Settled fixes for a later batch

The lines for PLAN's test edits, in place of those of R-1293 and R-1653, which are done:

- `ProjectFortress/tests/InferCoercionRungK.fss:21`, the bound `T extends { Number, AdditiveGroup[\T\] }` (NEW-T-1). A copy so respelled prints `PASS` on both paths.
- `ProjectFortress/tests/NatValueZZ32Walk.test:1`, `load_exception_matches=(?s).*(is not assignable to LHS type|Right-hand side has type ZZ32, but declared type is NN32).*`, so that step 7 takes the checker's refusal as the pass that it is, as `ProjectFortress/tests/ReturnRuleTupleInstanceRefused.test:1` does. The expression matches the compile's whole output.
- `ProjectFortress/tests/ArrayElementAlgebra.fss:6`, `v` opened in a `typecase` at `o: Object` (NEW-T-3). A copy so respelled passes under walk, and compiled it dies at R-1602.
- `Library/String.fsi:37-44`, `getter avFlat(): RR32` in `StringStats` (NEW-T-2); it turns `XXXOneLibraryStringStatsAvFlat` red, and `tests/StringAvFlat.fss` then joins step 7's list if it passes.

## Handover

Rung T: the seventeen programs of R-1293 and `ArrayFactoryNumberTypes` (R-1653) are respelled; all eighteen pass under walk, eleven pass compiled against the one library and are in step 7's list, three wait for rung N's rule at R-1277, and four stop at other causes, two of them new rows. Two more new rows come from the check of the rung: one more test that reads members of an `Any`, and the void value at a parameter of type `Any`.

## Revival change

Revival change: none. The rung respells tests of the revival's own and adds two expected failures; the specification, walk, the compiler and the library say and do what they did.
