# Skeptic's report on rung W (climb batch 44b)

Judged: `faf63455cf`, base `04d3f8648b`. Verdict: **approved**, with the repairs below. Head of the code after them: `566ebb104a`; the rows and their expected failures: `532c427e56`.

The four steps are right: about 70 programs of my own over them agree with the text on both paths, but for what follows. Each defect that I met is mended, or has a row with an expected failure.

## 1. What I attacked

Each program ran under walk on the rung's build and on the base's code (`old-fortress.sh`), and compiled on both, against the prelude or the one library. The answers in short, base in brackets.

- **Third declarations.** `f(a: ZZ32, xs: Any...)`, `f(a: Any, b: ZZ32)` and `f(a: ZZ32, b: ZZ32, xs: String...)`: both paths run 3, 1, 3, 2, 1 at `(n,n)`, `(n)`, `(n,n,"s")`, `("s",n)`, `(n,"s")` [walk refused]. A third over a narrower type, or one that starts at three arguments, stays refused. `m(x: Any)` in one trait and `m(xs: ZZ32...)` in another, covered by an object's `m()` and `m(a: ZZ32, xs: ZZ32...)`, loads and runs right at 0 to 3 arguments [refused].
- **The Return Type Rule.** `f(x: Any): String` beside `f()`, beside `f(x: ())`, beside a varargs function of two and of four plain parameters, an own varargs method beside an inherited `m(x: Any)`, and the reverse: both paths refuse each [walk ran each, and the compiled path the own varargs method]. `f(x: Object)` beside the same declarations loads and runs `f(n, n)` right on both: no tuple is an `Object`. `f(p: (Any, Any)): String` beside `f(a: ZZ32, b: ZZ32): ZZ32` loads under walk on both codes; over a trait in place of `ZZ32` it is refused, so this is R-697, no fault of the rung.
- **The override.** Over two inherited overloads, over one, two, three and no parameters at once, over a nested pair, a pair parameter, a `()` parameter, a generic trait at a tuple instance and at `ZZ32`, a trait of an imported api, with a narrower return type, a pair and `()` as results, beside own declarations, through a middle trait and a later supertrait: walk and the compiled run agree and are right in each, but for finding 4. In a generic object and in an object expression walk is right and the code generator refuses, as before (R-1106, no case for an object expression). A diamond with the overridden trait on its other side is refused on both, as at one parameter (R-615).
- **Setters.** With and without a return type, over getters with and without one: a field access runs the getter and an assignment the setter, on both paths [walk ran the setter at a field access; the checker refused].

## 2. The questions

- **The test first?** Yes. The worker's transcript has the `Expected failure:` lines and the failing runs at 03:17:38, 03:21:41 and 03:21:55 UTC, before its first edit of code at 03:23, and the passing runs after the last (`OK (286 tests)`, `OK (102 tests)`, `Tests run: 229,  Failures: 1`, `ReflectTest`, R-745).
- **Do the tests say what the text says?** Yes, each case that they call valid or refuse was read against the sections that they name.
- **Where it belongs, and complete?** Findings 1 to 3 are siblings that it left.
- **Smallest, and fast?** Yes. The new loops of walk and of the checker read only pairs of which exactly one is a varargs declaration and the other has one parameter. Count stage, on the worker's commit, one after the other: base 2 m 16 s, rung 2 m 4 s, `#total 0`, `#crash none`, tables equal. I did not run it again after finding 3's repair of the checker: the tables are those of the worker's commit.
- **A loud failure become a quiet value?** Two: findings 1 (mended) and 4 (a row).
- **Is the record true?** The cited lines of the report were opened. Two were wrong and are corrected: `Specification/basic/overloading.tex:266-268` for `:263-265`, and `Library/FortressLibrary.fss:5349` for `:5399`, which the ledger's row 1647 has too.

## 3. Findings and what became of them

**1. Walk accepted an override whose return type is no subtype of the overridden method's (`e530afb040`).** `override m(x: Any): String` over `m(a: ZZ32, b: ZZ32): ZZ32` printed `s` where a `ZZ32` is declared; the base refused it, for the wrong reason. At one parameter the base ran it too. The checker refuses both. `Specification/basic/traits.tex:678-679`, the sentence after the one that the section quotes: "The return type of the overriding declaration must be subtype of that of the overridden declaration to preserve type safety." Now `Constructor.checkOverridingReturnType` refuses it, also in a generic object at its declaration. Tests: `tests/OverrideReturnTypeRefused`, `OverrideReturnTypeGenericRefused`, both on the gate's compiled list.

    Expected failure: on the worker's code walk loads OverrideReturnTypeRefused, 'Missing expected refusal at load'; it refuses OverrideAnyBesideTwoParamsWalk at bare, 'Invalid override of bare in O'; ...
    (explorations/compile-ladder/rung-inference-walk/harness-one.sh <scratch> <the files>)
     Missing expected refusal at load
    Invalid override of bare in O: bare(x:Any) Any->BOTTOM ... does not override any inherited declaration
    Tests run: 5,  Failures: 2,  Errors: 0

No declaration of the library or of a demo has the modifier `override` (`git grep -nE '\boverride\b' -- Library ProjectFortress/LibraryBuiltin ProjectFortress/demos` finds prose alone).

**2. Walk refused `override m(x: Any) = 7` over `m(): ZZ32`, which compiles and runs (`413be089c7`).** The worker's report names it as the price of telling a setter from a method by its answer: a declaration without a return type may be a setter. A setter returns `()` (`traits.tex:570-571`), so the desugarer now writes `()` where a setter leaves it out, and an override that writes none is no setter. Tests: `bare` in `tests/OverrideAnyBesideTwoParamsWalk` (its failure is above), and a setter without a return type in `OverrideSetterBesideGetter`, a guard. The library and the demos have no such setter. What stays is the other half, an inherited `m()` without a return type under an override that answers `()`: NEW-W-6, `tests/XXXOverrideAnyOverUntypedNullaryWalk`.

**3. Compiled, a functional method's override at Any hid methods that it does not override (`47aad02906`).** With `m(self)`, `m(self, a: ZZ32)` and `m(self, a: ZZ32, b: ZZ32)` in `T` and `override m(self, x: Any)` in `O`, walk runs `m(O)` and `m(O, n, n)` by `T`. The compile died, 'Index 1 out of bounds for length 1', the message of R-1652, and without the two-parameter one the class failed verification. Over `m(self, a: ZZ32, b: ZZ32)` alone the checker accepted an override that overrides nothing, which walk refuses. The checker compared the types without `self` as a dotted call's one tuple. A functional method's parameter type holds `self` in the `i`th position (`Specification/basic/overloading.tex:185-187`), so `(T, ZZ32, ZZ32)` is no subtype of `(O, Any)`, and `m(O, n, n)` could not run the override. `STypesUtil.takesAsMany` says so now, for the checker and the code generator, which read one table. Tests: `compiler_tests/OverrideFunctionalAnyKeepsOthers`, `XXXOverrideFunctionalAnyNothing`; walk's twin, a guard, in `tests/OverrideKeepsOtherOverloadsWalk`.

    Expected failure: on the worker's code the checker accepts XXXOverrideFunctionalAnyNothing, and OverrideFunctionalAnyKeepsOthers stops in the code generator, 'Index 1 out of bounds for length 1'
    (ONE_JVM=1 .../merged-tests/junit.sh sk1 ProjectFortress/compiler_tests XXXOverrideFunctionalAnyNothing.test OverrideFunctionalAnyKeepsOthers.test)
     Saw failure, but did not satisfy typecheck_err_contains; expected does not override any inherited declaration
    java.lang.IndexOutOfBoundsException: Index 1 out of bounds for length 1
    Tests run: 3,  Failures: 3,  Errors: 0

**4. Compiled, the bridge of an override at Any passes over the object's own narrower method: NEW-W-8.** `t.m(c, c)` for `T`'s `m(a: Sh, b: Sh)`, `O`'s `override m(x: Any)` and own `m(a: Ci, b: Ci)` runs the override at two `Ci` values; walk runs the narrower one. The base's compile died there. It is R-1310's grouping of a dispatch by the number of parameters, which the bridge now reaches, and its repair is that row's: not made here. `compiler_tests/XXXOverrideAnyBesideOwnNarrower`.

**5. Under walk, `m(O, n, n)` runs `O`'s `m(self, p: (ZZ32, ZZ32))` in place of the inherited `m(self, a: ZZ32, b: ZZ32)`: NEW-W-7.** On the base too. `tests/XXXFunctionalPairBesideTwoParamsWalk`.

**6. A comment line of `acrossLengths` not wrapped (`566ebb104a`).**

Nothing is contested: finding 2 changes what decision 5 of the report describes as a cost, and the sentence on setters settles it.

## 4. The runs on the final code

| what | result |
|---|---|
| the walk tests that name varargs, overriding, overloading, a setter or a getter, 350 programs, one JVM, four threads (`harness-one.sh`) | `OK (350 tests)` |
| 246 `.test` files of `compiler_tests/` with an override, a varargs parameter, a parameter or result `Any`, a setter or a refused overloading (`junit.sh`, one JVM) | `OK (334 tests)` |
| the same of `one_library_tests/`, by their names | `OK (74 tests)` |
| the gate's step 7 driver on the ten listed programs of this rung and its siblings | `LISTED 10 PASS 10 FAIL 0` |

Walk on 120 programs of `compiler_tests/` named for the mechanism: 28 of them, those that fail or import an api first, were compared with the base's code. They answer alike, but for the order in which two refusals name their pair, and `OverrideReturnTypeTieNoValueCall`, a test of the revival's, whose override `f(self, other: Number): ZZ32` over a `String` walk now refuses, as its `.test` asks of the checker.

After the edit of `STypesUtil.scala` both compiled libraries were built from empty caches without an error.

## 5. For the gather

Two programs that pass under walk and that rung P alone lets compile (`Error trying to close method scope`, R-1080), in `probes/`: `OverrideAnyOwnTypeNone`, `O.m()` at the object's own type over `override m(x: Any)`; and `LoneAnyBesideVarargsChoice`, `f(x: Any)` beside `f(xs: ZZ32...)` at five calls. Compiled against the one library, each prints `PASS`.
