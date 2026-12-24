# Rung W (climb batch 44b): walk's load check over expansions, no parameters and varargs, and override at Any on both paths

Four steps of the batch's section W, and what they uncovered. Rows closed: R-1514, R-1648, R-1650, R-1651, R-1652. New rows: R-1722, R-1723, R-1724, R-1725, R-1726, R-1727, R-1728, R-1729, the last three from the skeptic (`SKEPTIC.md`).

## 1. What changed and why

**Step 1, R-1514 (`35f1c3fe6c`).** Walk looked for the declaration on a meet among the declared parameter lists. `OverloadedFunction.expandedTo` now gives a declaration's parameter types at n arguments, a varargs one's its expansion, or null. `meetExistsIn`, `overlapCovered`, `methodOverlapCovered` and `overlapCoveredBy` read the pair and each third declaration at each number of arguments that both of the pair take. Two varargs declarations meet at every number from some on, so there a third is asked for at each up to one past the set's longest list (`pastLongest`), as the checker's loop does. Two dotted methods of different lengths that only overlap, `m(x: Any)` in one trait and `m(a: ZZ32, b: ZZ32)` in another, were refused with no look at a third; `acrossLengths` now asks `methodOverlapCovered` for one. The way followed is the checker's `declarationsAt` and `expandedAt` (`OverloadingChecker.scala`).

**Step 2, R-1648 (`708fdea505`).** `acrossLengths` reads two top-level functions, one of no parameters and one of one, too: a call's argument is `()`, which lies below `Any`. Two dotted methods stay unread there (R-1647, `methodPairValid`).

**Step 3, R-1651 (`684895c0f3`).** Walk: `refuseExpansionsAcrossLengths` reads a varargs declaration, at each number of arguments that it takes but one, beside a declaration of one parameter, for functions and dotted methods, and in `refuseOverInstances` for a generic object's own methods over every instance. At one argument the parameter-by-parameter comparison reads the pair, as before. Checker: a last loop in `checkOverloading` does the same for a dotted method whose one parameter has the type `Any` or a type parameter's (`takesOneTuple`), through `atOneParameter`, which groups the expansion as it groups a plain method's parameters. For functions the checker's order of tuple types already read the pair.

**Step 4 under walk, R-1650 (`824d4705b2`, `9d0993798f`).** `Constructor.overriddenBy` compared parameter by parameter and passed over a method of another length. `parameterTypesBelow` compares two dotted methods as a call passes their arguments: one parameter holds the tuple of the other's types, one tuple parameter is its elements, a varargs declaration is read at its expansions. So `override m(xs: Any...)` and `override m(p: (Any, Any))` over `m(a: ZZ32, b: ZZ32)` load too, which the checker accepted and walk refused. `sameParameterTypes`, which asks for a strictly wider type, reads the same way: `override m(p: (ZZ32, ZZ32))` over `m(a: ZZ32, b: ZZ32)` stays refused on both paths.

**Step 4 compiled, R-1652 (`2d6836c5d8`).** The finished patches W5-1 and W5-2 of `explorations/perf-probes/batch-44-trials/`, as they are.

**What the patch W5-2 broke, mended (`82c7858f91`).** An override of one parameter over a varargs method got the tuple bridge as well, though a varargs parameter is one JVM parameter that holds an array. `override any(x: Any)` over `any(xs: ZZ32...)` ran on the base with the array as `x`, a silent wrong value (`probes/OverrideAnyOverVarargs.fss` prints `other` twice where walk prints `one`, `two`), and with the patch died at run time, 'Unable to read serialized data for Concretefortress/FortressLibrary$ImmutableArray'. The reverse, a varargs override over a plain method, stopped the compile on both ('Index 1 out of bounds for length 1') or died ('ClassCastException', `probes/VarargsOverridesPlain.fss`). `CodeGen.checkOverrideCompilable`, where the team's wall for overrides stands, now refuses both with a message, unless both sides have the same varargs parameter. A bridge that takes an array apart into a tuple of its length is a design of its own (R-1725). No program of the tree has such an override (`git grep -nE "override.*\.\.\."` finds this rung's tests alone).

**A setter beside a getter (`3b68cc808b`).** The argument `()` of a getter lies below `Any`, so step 4 made `override setter v(x: Any)` an override of the inherited getter `v()`. The checker did so before this rung, and refused a valid program by the getter's return type; with W5-2's bridge at no arguments, a program that the checker accepts, an `override setter` over a getter alone, would have answered a field access by the setter. Now a setter overrides no getter on either path. After the desugarer both are methods, so what they answer tells them apart: a setter `()`, a getter not (`Constructor.setterBesideGetter`, and the same rule in `STypesUtil.providedAndOverridden`, which the checker and the code generator both ask). On the base walk also ran either of the two at a field access, from call to call; `moreSpecificDeclaration` now takes the getter there.

## 2. The specification

- `Specification/basic/overloading.tex:266-268`: "A declaration with a varargs parameter corresponds to an infinite number of declarations, one for every number of arguments that may be passed to the varargs parameter."
- `Specification/advanced/overloading.tex:112-115`: "Valid overloadings for declarations that contain keyword or varargs parameters are determined by analyzing the expansion of these declarations".
- `Specification/advanced/overloading.tex:193-194`: "The Subtype Rule also requires a relationship between the return types of the two declarations." And `:200-201`, "If $\Ps \strictsubtype \Qs$ and $\Us \Ovrsubtype \Vs$ then $\f(\Ps)$ and $\f(\Qs)$ are a valid overloading."
- `Specification/basic/traits.tex:673-677`: an override overrides an inherited declaration "whose parameter type, not counting the type of the self parameter, is a strict subtype of the overriding declaration's parameter type."
- `Specification/basic/traits.tex:570-571`: "An explicitly declared setter method must take a single argument---the value being set---and return ()", and `:573`, "Setter names may not overlap ordinary method names."

Sentences of the specification that this rung makes false: none. `grep -rnE '~(1514|1648|1650|1651|1652)' Specification --include=*.tex` prints nothing.

## 3. The tests, failing and passing

Walk's tests ran on the base's code, before any edit, by `explorations/compile-ladder/rung-inference-walk/harness-one.sh tmp/h1 <files>`.

    Expected failure: walk refuses both programs at load: VarargsExpansionDispatch at g, "(first) a is less specific than (second) a", DottedVarargsMethodChoiceWalk at m of AtTwo and AtAny, "fails the Meet Rule"

    Overloading of m(a:FortressLibrary.ZZ32,b:FortressLibrary.ZZ32) ... and m(x:Any) ... fails the Meet Rule: neither is found to be more specific ...
    (first) b is more specific than (second) b but
    (first) a is less specific than (second) a
    Tests run: 2,  Failures: 2,  Errors: 0

    Expected failure: walk loads and runs both ReturnRule programs clean, so the harness reports each red for the refusal that did not come; it refuses OverrideAnyBesideTwoParamsWalk at load, "Invalid override of m in O ... does not override any inherited declaration". OverrideSetterBesideGetterWalk passes: it guards what holds.

    . interpret tmp/h1/tests/ReturnRuleAnyBesideNullaryRefused
    7
    any
     Missing expected refusal at load
    Invalid override of m in O: m(x:Any):FortressLibrary.String Any->String ... has the modifier override and does not override any inherited declaration
    Tests run: 4,  Failures: 3,  Errors: 0

    Expected failure: the link of OverrideAnyBesideTwoParamsCompiled stops in the code generator, "Index 1 out of bounds for length 1"
    (ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh w5 ProjectFortress/compiler_tests OverrideAnyBesideTwoParamsCompiled.test)

    java.lang.IndexOutOfBoundsException: Index 1 out of bounds for length 1
    Tests run: 2,  Failures: 2,  Errors: 0

The guard for the getter then had one field access more on a trait, and failed by turns: see section 1. Before the checker's edit, by the gate's step 7 driver:

    Expected failure, on the tree's compiler: OverrideSetterBesideGetter is refused, 'should be a subtype of the return type of the declaration it overrides'; OverrideSetterOverGetterRefused compiles

    FAIL one tests/OverrideSetterBesideGetter.fss compile exit 255: File OverrideSetterBesideGetter.fss has 1 error.
    FAIL one tests/OverrideSetterOverGetterRefused.fss compiled, not refused as its .test names

The two tests of step 3 beyond the promoted one were seen on the base through `old-fortress.sh`: the base's checker accepts both, walk loads `LoneTypeParameterBesideVarargsRefused`, and refuses `LoneAnyBesideVarargsMeetRefused` with the team's words at one argument.

On the final code:

| what | result |
|---|---|
| the interpreter's tests that name overloading, varargs or override, 229 programs in one JVM at four threads (`harness-one.sh`) | `Tests run: 229,  Failures: 1`, `ReflectTest` alone, which R-745 describes (below) |
| 53 programs of the gate's step 7 list with varargs, overrides or a refusal of an overloading, compiled against the one library (`tools/suite-compiled/run.sh`) | `LISTED 53 PASS 53 FAIL 0` |
| the tests of `compiler_tests/` with an override, a varargs parameter, a parameter of type `Any` or a refused overloading (`junit.sh`, one JVM) | `OK (286 tests)` |
| the same of `one_library_tests/` | `OK (102 tests)` |
| `ant testOnly -DtestPattern=MethodSizeJUTest`, `OverloadJUTest` | 2 of 2, 2 of 2 |

The compiled runs stood before the last edits: walk's choice at a call without arguments, in `interpreter/` alone, and a comment of `CodeGen.java` wrapped anew.

`ReflectTest` fails beside many others in one JVM, 'Failed to find any matching overload' at `Library/Set.fss:124:46`: R-745, word for word. The base's code fails it in the same way in the same list, less this rung's own tests (`Tests run: 218,  Failures: 1`). Alone it passed 16 times of 16 on this code and 15 of 15 on the base's.

The programs for the gather, under walk: `MeetOverrideAndReceiver`, `OverrideAnyOwnType`, `OverrideAnyThroughTrait`, `OverrideAnyTwoInherited` and `OverrideAnyOverNone` pass. `MeetOwnTypesAndRest` passes this rung's lines and stops at 'a numeral beside a value at Any in an own type's method', which is rung B's.

**The checker's time** (P-148), `explorations/coordinator/tools/checker-count/run.sh`, one run after the other: base 2 m 14 s (user 2 m 35 s), this tree 2 m 13 s (user 2 m 45 s); the final code 2 m 28 s (user 2 m 32 s). All give `#total 0`, `#crash none`, and equal tables; the two `run.txt` are equal but for the paths. The new loop reads only pairs of dotted methods with one varargs one and one of one parameter. Nothing to mend, so no second pass. The machine: 4 CPUs, Intel Xeon 2.10 GHz, up since 2026-12-23 14:38 UTC, load 15 to 20, JDK 25, `FORTRESS_THREADS=1`.

## 4. Decisions

1. **The dotted set of three traits is asserted in `DottedVarargsMethodChoiceWalk`, not in `VarargsExpansionDispatch`,** where the section puts it. `VarargsExpansionDispatch` is on the gate's step 7 list, and the checker refuses the dotted call at two arguments (R-1553). R-1553's own notes keep its walk half in the first file, off the list, for that reason.
2. **`k`, two varargs functions with a third, has a walk test of its own** (`VarargsExpansionsMeetThirdWalk`), since the compiled call of three arguments runs the less specific one, on the base too (R-1726).
3. **Beside a generic declaration a varargs one is still no third** (R-1722). Accepting the set would load it and leave the call ambiguous, since walk's choice reads a varargs declaration beside a generic by its declared length (R-1505). The way not taken, to mend that choice, is R-1505's repair.
4. **An override between a varargs method and one without its varargs parameter is refused by the code generator,** not left as it was. The ways not taken: leave the base's silent wrong value for one form; build the bridge, whose tuple's length is known only at run time.
5. **A setter beside a getter is told by what it answers.** The way not taken: keep the modifiers `getter` and `setter` past the desugarer, which would also settle R-1647 and is a change of the phases that both paths share. A setter that writes no return type gets `()` from the desugarer, so an override of one parameter that writes none overrides an inherited method of none under walk as compiled. Where the inherited method of none writes no return type and the override answers `()`, walk still refuses the program (R-1727).
6. **The lone parameter of a type parameter's type is read beside a varargs method too,** as the checker reads it beside a plain one (F-483): `LoneTypeParameterBesideVarargsRefused`.

## 5. Points to report

A declaration of the library, a test of the team's or a demo that the interpreter now refuses: **none found.** The pairs of the library that step 2 reads, `errorPrint` and `errorPrintln` with and without a parameter, answer `()` both. A scan of every `.fss` and `.fsi` for a name with a parameter of type `Any` or without a type beside one of no parameters or a varargs one found no pair of different return types but this work's own tests. No line of the team's was changed. The demos were not run, as the batch asks.

## 6. Defects met

- R-1722, on both paths, a varargs third beside a generic: `tests/XXXVarargsMeetBesideGenericWalk.fss`.
- R-1723, on both paths, `f("a", "b")` for `f(x: Any, ys: ZZ32...)`: `tests/XXXVarargsExpansionTakesPair.fss`.
- R-1724, compiled, an own `m(x: ZZ32)` beside an inherited `m(xs: ZZ32...)`: `one_library_tests/XXXOneLibraryOwnMethodBesideVarargs.test`.
- R-1725, compiled, an override of or by a varargs method: `one_library_tests/XXXOneLibraryVarargsOverridden.test`.
- R-1726, compiled, the choice between two varargs functions: `one_library_tests/XXXOneLibraryVarargsPairChoice.test`.
- R-1727, R-1728 (walk) and R-1729 (compiled): `SKEPTIC.md`.
- Repaired: the getter's and the setter's, section 1: `tests/OverrideSetterBesideGetter`, `OverrideSetterOverGetterRefused`.
- R-936 has one more form, `f(a: S, b: Any)` beside `f(a: Any, b: S)`: a note of the row.

The first `XXX` test, `XXXVarargsMeetBesideGenericWalk`, was seen both ways: green as it is, and red, 'Missing expected failure', with its generic made plain.
