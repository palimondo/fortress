<!-- The probe of the numeral rule and the generic = as patches: a numeral beside a value takes the value's type at every call, and the library's 82 = between two number types go for one generic =. Eight patches, of which five are landed (the first section), each with its test; a marker over the library, the suites, the demos and microGPT that finds no comparison fallen to false; what each answer becomes on both paths; the gaps cured and left; what the rule does to a power of ten with a ZZ64 exponent; and the sentences of the specification to revise. -->

# The numeral rule and the generic `=`, as patches

Brief: the coordinator's of 2026-12-22, on the curator's two decisions of that day (P-173, P-165, P-209). Base: `c418143e01`; its code is `72a8ea3909`'s. Worktree seeded from the built main tree, removed at the end. No file of the original tree is changed by this commit. Line numbers of the tree are the base's.

Files here: the patches `1-` to `8-`, `marker.patch` (thrown away, section 2), `programs/` (the Fortress programs that this report quotes, with `marks.py`, which reads a marker's file).

## Where it stands, 2026-12-23

| patch | what | now |
|---|---|---|
| 1, 2, 3, 4 | the default in one place; the rule; the meeting of a numeral and a value; the generic `=` | landed, climb batch 43 (`82a6177fb4`) |
| 6 | the curator's second way of the rule: a value counts only where the declaration takes both at one type (review-queue item 715) | landed with them |
| 5 | `n SEQV 7` under the rule's first form | replaced by 7 |
| 7 | `n SEQV 7` is `true` | waits for the curator, item 713; `false` is landed |
| 8 | `=` compares two numbers by their exact value where no type takes both | waits for the curator, item 714; `false` is landed |

- **Section 14 holds the landed form of the rule, section 15 the two open cases.** Sections 1 to 6 describe the first form of the rule (patches 1 to 4 without 6). Its one unforeseen consequence, `10^n` for `n: ZZ64` as a `ZZ64`, is gone with patch 6, and `Format.fss:95,97` stay as the team wrote them.
- **Found after the probe, by the rung's skeptic:** the `false` of item 714 also reaches generic code. A compiled `if b = 0` in a body over `T extends Integral[\T\]` is `false` for a zero of another type than the 0's, so a generic Euclid raises `DivisionByZero` at `ZZ64` and `ZZ32`, where walk gives 6 (`../../compile-ladder/rung-numeral-beside-value-generic-equals/SKEPTIC.md:51-82`). Patch 8 would give 6 on both paths.
- Not run with patches 7 and 8: the whole suites, the count stage, the demos and microGPT.

## 1. The outcome

- **Both decisions hold**, and the two paths agree on every program here but at the exception that the curator accepted (P-59, R-1016) and at five defects that the base has too (section 6).
- **November's loss does not come back.** No comparison of two numbers of different types reaches the general `=` or `=/=` in the library, the suites, the demos or microGPT (section 2).
- **One consequence was not foreseen.** The rule makes the base of a power stand at the exponent's type: `10^n` for `n: ZZ64` is a `ZZ64`, so `x / 10^n` for an `RR64` `x`, accepted today, is refused on both paths, and `10^b` for `b: ZZ8 = 5` overflows. The library had one such place, `Format.fss:95,97`, the team's lines, which the patch repairs. Section 5 puts the question.
- **The accepted exception grows on the compiled path.** For `a: Any` holding the `ZZ64` 7 and `i: ZZ32 = 7`, `a = i` is `true` compiled today, since the dispatch at run time finds one of the 82. With them gone it is `false`, as P-165 says it must be, and walk stays at `true`. One of the team's tests rests on such a comparison, `tests/generatorTest.fss:39`: it hands an `RR64` 0.0 and a `ZZ32` 0 to `tst(a: Number, b: Number, ...)`. It does not compile today, so nothing fails now. It will fail once walk runs the checker (P-12), unless that line writes `0.0` (`programs/TypedNumber.fss` shows the case: walk `true`, compiled `true` on the base and `false` with the patches).

## 2. No comparison falls to `false`

**The marker.** `marker.patch` adds a record to each path, written to the file that `GEQ_MARK` names. The checker writes, for each checked component, each `=`, `=/=` and `case` comparison with the declaration's static arguments and both operands' types, converted ones as `ZZ32~>ZZ64`. Walk writes each `=`, `=/=` or `SEQV` whose chosen declaration receives two numbers of different types unconverted. Both also write each call with two typed numbers of different types to the left of a numeral (section 5, Q4). It was seen to fire: `PairsMatrix.fss` gives walk's record for each of the ten pairs with no common type, in both orders, and no other.

| What ran with the marker | Comparisons recorded | Two number types at the general `=` |
|---|---|---|
| `ant testSystem`, 1,121 tests | walk | none |
| the 52 demos under walk | walk | none |
| microGPT's three quick checks under walk | walk | none |
| `ant testOneLibrary`, the fourteen library components among it | 588 | none |
| of those, the fourteen alone | 207, 84 of them with a converted operand | none: 67 convert into `ZZ32`, 16 into `ZZ`, 1 into `QQ` |
| microGPT's three programs compiled | 63 | none |
| every program of `tests/` and `demos/`, 1,182, compiled against the one library | 1,001 | only at operands typed `Any` or `Number` |

The last line's cases are `XXXNumeralBesideAnyWalk` (the exception's own test) and `generatorTest.fss:16`, two values typed `Number`. The rest of what reaches the general `=` there is no pair of number types: a `Tally`, a `Byte` and an `NN8` beside a numeral that the type does not take, where `false` is right, and three comparisons of a program's own objects.

The marker reads the tree as it is, so "none" does not say that no program ever met the ten pairs: eight lines of the team's tests did, six of `testRR32.fss` and two of `expTest.fss`, until the revival wrote their conversions out on 2026-11-07 (`a97d60dc60`; `../../reviews/equality-across-types-2026-12-23.md`, section 1, row 7).

- **The 54 library lines** lay in seven of the fourteen components. All 207 comparisons of those seven are in the record, so each of the 54 is.
- **The 12 tests.** `IntLiteralValue` was deleted on 2026-11-09 (`3de571bac7`). The other eleven pass under walk. Compiled, `ComparisonAtNaNWalk`, `RationalTest`, `expTest` and `testRR32` compile and pass; the other seven are refused for other constructs, on the base too (`BigNum`: 'Don't know how to compile this kind of FnDecl').
- **All pairs.** `PairsMatrix.fss` compares all 132 ordered pairs of the twelve types, by `=` and `=/=`, at equal and at unequal values. Both paths give the value's answer at the 56 pairs that have a common type, in both orders, and `false` for `=` at the other ten.
- **Limit.** The marker reads types. Inside a generic body where `T` is `Any` or `Number`, two numbers of different types compare by `SEQV`, compiled, as the exception says.

**The library's `assert` and `deny` were the one place left.** `assert(x: Any, y: Any, ...)` compares inside its body, so `assert(n, 7)` for a `ZZ64` 7 would have failed compiled. Patch 4 makes both generic, as the `=` is.

**The demos:** 'demos: 52 run, 52 reached their end'.

## 3. The answers that change

Each on the base and on the patched tree, both paths (`EqTable.fss`, `PowerBase.fss`, `PowerRefused.fss`, `LeftBig.fss`, `OpenNumeral.fss`, `TieR1444.fss`). A cell with one answer holds for both.

| Expression | Base, walk | Base, compiled | Patched, walk | Patched, compiled |
|---|---|---|---|---|
| `i = u`, `ZZ32` 7 and `NN32` 7, and the other 14 pairs with a common type | `false` | `false` | `true` | `true` |
| `i =/= u` | `true` | `true` | `false` | `false` |
| `f = 0.1`, `f: RR32 = 0.1` | `false` | `false` | `true` | `true` |
| `f =/= 0.1` | `false` | `false` | `false` | `false` |
| `r = 3000000001`, `r: RR64 = 3000000000` | `true` | `true` | `false` | `false` |
| `e^2.5`, `e: RR32 = 1.5` | `RR64` 2.7556759606310752 | the same | `RR32` 2.755676 | `RR32` 2.755676 |
| `300 + c`, `c: NN8 = 200` | 500 | `IntegerOverflow` | 500 | 500 |
| `5000000000 + u`, `u: NN32` | 5000000007 | `IntegerOverflow` | 5000000007 | 5000000007 |
| `n LSHIFT 3`, `n: ZZ64` | 56 | refused, 'Ambiguous coercion' | 56 | 56 |
| `firstA(k, 2.5)`, one type parameter, `k: ZZ32` | `RR64` | a union, unconverted | `RR64` | `RR64` |
| `g(5)`, `g[\T\](x: T)` and `g(x: NN32)` | generic | generic | `NN32`'s | `NN32`'s |
| `f(n, 7)`, `n: ZZ64`, over `(ZZ64, ZZ64)` and `(ZZ64, ZZ32)` | `(ZZ64, ZZ32)` | the same | `(ZZ64, ZZ64)` | the same |
| `10^n`, `n: ZZ64 = 2` | `ZZ32` 100 | the same | `ZZ64` 100 | the same |
| `2^m`, `m: ZZ64 = 40` | `IntegerOverflow` | the same | 1099511627776 | the same |
| `10^b`, `b: ZZ8 = 5` | `ZZ32` 100000 | the same | `IntegerOverflow` | the same |
| `x / 10^n`, `x: RR64` | 0.015 | 0.015 | fails: no `/` takes them | refused |
| `a = 7`, `a = i`, `m = 7`, for `a: Any` and `m: Number` holding the `ZZ64` 7 | `true` | `true` | `true` | `false` |
| `println(<|(1, 2), (3, 4)|>[1])` | (3,4) | (3,4) | (3,4) | 4 |

- `n = x` (`ZZ64`, `RR64`) stays `false`, `n SEQV 7` stays `false`, `c = 300` for an `NN8` stays `false`.
- The last row is R-1166's defect. Compiled, a tuple-typed argument at a parameter of type `Any` passes its last element only, so on the base `p = (1, 2); println(p)` prints 2 already. The pairs in this list now have the type `(ZZ32, ZZ32)`, where the base left them a union of numeral types, which happened to print right.
- On the compiler's prelude, `x^3` for an `RR64` `x` now runs `RR64`'s power at 3.0, no longer the prelude's multiplying power at a `ZZ32`; the two round differently (`compiler_tests/NumeralMostSpecificCompiled.fss`). On the one library both call `Math.pow`, so nothing changes there. `x^three` for `three: ZZ32 = 3` still multiplies.
- Of the 1,177 programs of `tests/` and `demos/` that ran on both builds, 538 compiled before. Five more do now: `FixedWidthOverflowRungB`, `NumeralOwnTypeWalk`, `SumSignAccumulator`, `longPrim`, `simpleSum`; each also runs and passes. Three are now refused, as walk refuses them: `NumeralFoldedInfinityAtOperandWalk`, `NumeralFoldedInfinityNegatedWalk` and `NumeralPointInfinityAtOperandWalk` (R-1449). None of the three is on step 7's list.

## 4. The patches

A rung commits them in this order. Each applies on `main` at `c418143e01` after the one before it (`git apply`), and each state was built. Sizes are lines added and removed.

| Patch | Sources | Library | Tests | In all |
|---|---|---|---|---|
| `1-integer-default` | +40 −31, 8 files | – | – | +40 −31 |
| `2-numeral-beside-value` | +357 −30, 5 files | +2 −2 | +95 −26 | +454 −58 |
| `3-meeting` | +98 −25, 1 file | – | +10 −6 | +108 −31 |
| `4-generic-equals` | – | +25 −192, 4 files | +70 −4 | +95 −196 |
| 1 to 4 | +494 −85 | +27 −194 | +175 −36 | +696 −315, 33 files |
| `5-seqv-not-decided`, apart | +38 −18, 3 files | – | +7 | +45 −18 |

**1. The default of an integer numeral, decided once (P-204).** `Naming.integerDefault` gives the first of `ZZ32`, `ZZ64` and `ZZ` that holds all the values given. Five places that decided it now call it: `CoercionOracle.defaultName`, `Functionals.numeralReading`, `CodeGen.forIntLiteral`, `NumeralCoercionFold.integer` and walk's `Numerals.integer`. The bounds in `TypeWellFormedChecker` and `FZZ` come from `Naming.integerRange`. No program can see it, so it has no test. The byte oracle against the base: 'TOTAL jars 339, entries 35680, classes 28137, jars differing 0', 'FLIPS 52, caught 52'.

**2. The rule, in the checker and in walk.**

- *The checker.* `typedApplicationOfChecked` first asks `besideValues` for each numeral's type: the nearest value's on its left that takes it, then the next, then those on its right. It resolves the call with the numeral at that type, as it would a value. If no declaration takes the call so, it tries the next nearest value. If none does, the call is read as with no value beside the numeral. `fromWritten` then converts each numeral once, from its exact value, into the chosen declaration's parameter type.
- *Walk.* `Numerals.besideValues` and `OverloadedFunction.bestMatchForNumerals` do the same over the values.
- *R-1017.* A declaration's own unbounded type parameter counts as no declared type, on both paths, so the numeral's own conversion can reach a more specific declaration.
- *R-1566.* `numeralOutOfRange` did not look through the type of `self`, so a numeral too large for an operator's left operand passed the check.
- *Seen failing on the base:* 'FAIL: f = 0.1 for the RR32 nearest 0.1' (`NumeralEqualsNumberWalk`), 'FAIL: J7/0:generic =/= J4/0:nn32' (`NumeralMostSpecificWalk`), `SmallIntegerTypes` compiled, 'IntegerOverflow'.

**3. The meeting of a numeral and a value at one type parameter (R-1444).**

- Where 2.5's conversions tie beside a `ZZ32`, the parameter now takes the numeral's default, as an array literal already did. Seen failing after patch 2, compiled: 'FAIL: J6/0:ZZ32 3 =/= J8/0:RR64 3.0' (`NumeralMeetingRuleWalk`).
- Three neighbours come with it because patch 4 needs them. Tuples meet element by element. A type that some argument does not convert into is left out before the combinations are counted, so R-506 and `(n, i, x) = (i, x, i)` no longer meet the limit of 64. The arguments, once converted, choose the declaration again, so that `n = i` runs `ZZ64`'s own `=` and not `SEQV`: without this, a program's number type below `Number` alone would compare by `SEQV`.
- A generic declaration no longer wins by its instance over one that its declared domain holds (P-45), as in walk. `=/=[\T\]` needs it beside `Equality`'s.

**4. The library.** The 82 declarations go from each of the `.fsi` and `.fss` files. `opr =[\T\](a:T, b:T)` and `opr =/=[\T\](a:T, b:T)` replace the ones over `Any`. `assert` and `deny` of two values are generic. Seen failing after patch 3: 'FAIL: ZZ8 and NN8 of one value meet at ZZ16' (`NumberMixedEqualityWalk`), 'FAIL: a program's number type and a ZZ64, by its one =' (`NumberEqualityOwnTypeWalk`), 'FAIL: the ZZ8 1 = the NN8 1, at ZZ16' (`SmallIntegerTypes`).

**5. `n SEQV 7`, which stays the curator's** (section 5).

**The tests are walk's files, which step 7 of the gate also runs compiled**, so one file asserts each answer for both paths (P-203). `XXXNumeralBesideAnyWalk.fss` records the exception: walk fails it as expected, and it passes compiled. One changed file does not compile, on the base either: `RR32SiblingRungV.fss` ('Any has no getter called asString').

**The runs on the patched tree.** The two suites ran with the marker applied. Their sources were the final patches'; after them only `Format.fss:95,97` and test files changed.

- `ant testSystem`, once: 1,121 tests, 1 failure, `formatTest`, the power of ten above. With `Format.fss` repaired it passes ('OK (2 tests)').
- `ant testOneLibrary`, once: 900 tests, 4 failures. One was an expected refusal that is now accepted, `XXXOneLibraryFixedWidthOverflowRungB`, promoted. Three were one test that I had promoted wrongly, `XXXOneLibraryRunListOfPairsEquality`, put back as it was. Rerun: 'OK (3 tests)'.
- The tests on the compiler's prelude that name numerals, coercions, overloading, inference or equality, in two runs, not the whole suite. The first, of 254 test files: 407 tests, one failure, `XXXOverloadReturnEveryInstance`, whose program is now refused for another reason first. Its line 13 is changed. The second, of that test and 165 more files: 'OK (257 tests)'. The rung's gate runs the rest.
- microGPT's quick checks: 'all 3: … passed=3 of 3' under walk and compiled. No line of its three programs changes.
- The count stage: the table equals the base's, total 0. Base `real 4m48.1s`, patched `real 3m6.2s`, one after the other on an idle machine (4 CPUs, Intel Xeon 2.10 GHz, family 6 model 207, booted 2026-12-22 10:35 UTC, JDK 25). So the checker is not slower (P-148).

**Lines of the team's code that change.** No test or demo of the team changes. In the team's library:

- `Library/Format.fss:95`: `(number 10^(-power))` becomes `(number 10.0^(-power))`.
- `Library/Format.fss:97`: `(number / 10^(power))` becomes `(number / 10.0^(power))`. The team writes `10.0^9` for the same purpose in `Library/Timing.fss:30`.
- `opr =(a:Any, b:Any)`, `opr =/=(a:Any, b:Any)`, `assert(x:Any, y:Any, failMsg: Any...)` and `deny` of the same form become generic.

**Lines of the revival's tests that change.**

- `RR32SiblingRungV.fss:53`: `a^2.5` from `"2.7556759606310752 : RR64"` to `"2.755676 : RR32"`.
- `SmallIntegerTypes.fss:248`: `NOT (aOne = cOne)` becomes `aOne = cOne`.
- `NumeralMostSpecificCompiled.fss:33-34`: `x^3 = x (x x)` becomes `x^3 = x^e`, and the multiplying power is asserted at `x^three`.
- `XXXOverloadReturnEveryInstance.fss:13`: `c: Circle` becomes `c: Round`.
- Expected failures promoted or moved: `XXXInferComboCap` to `InferManyLoneParameters`; `XXXOneLibraryFixedWidthOverflowRungB` without the `XXX`; `XXXNumeralBesideTypeParameterWalk` into `NumeralMostSpecificWalk`; `XXXNumeralEqualsRR32Compiled`, which now compiles and overflows the stack when it runs (R-528), into a link test and an expected failure of the run.

## 5. Points for the curator

Decisions not taken. Each names the way that the patches take now.

**Q1. The base of a power and the value of a shift beside a typed count.** `10^n` for `n: ZZ64` is a `ZZ64` by the rule's words, "in every call". The cost: `x / 10^n` and `x 10^n` for an `RR64` `x` are refused, `10^b` for a small `ZZ8` `b` overflows. The gain: `2^m` for `m: ZZ64 = 40` is right, where it overflows today.

- *The rule as it stands* (the patches). A program writes `10.0^n`. In the library, the suites, the demos and microGPT, `Format.fss` was the only such place.
- *A value counts as beside only where the chosen declaration takes it at its own type.* An exponent and a shift count are declared at `AnyIntegral`, so `10^n` stays a `ZZ32` and today's answers stand, `2^40`'s overflow too. It adds an exception to the rule. I estimate about ten lines on each path; it is not built. Go makes this exception for shifts (the review of 2026-12-22, section 4.3).

**Q2. `n SEQV 7` (item 713).** Its only declaration is over `Any`.

- *The default stays* (the patches 1 to 4): `false` on both paths, though `n = 7` is `true`. No line.
- *The value's type*: `true` on both paths, `5-seqv-not-decided.patch`, +45 −18. It holds for any function whose only declaration is over `Any`: `two(n, 7)` receives a `ZZ64`. Walk's 230 tests on numerals pass with it. A value typed `Any` keeps the exception.

**Q3. The ten pairs with no common type (item 714).** `n = x` is `false` and `n < x` is refused, on both paths.

- *`false` stays* (the patches). No line.
- *Refuse it.* The checker would refuse a call whose type parameter finds no meeting type for two unlike arguments. That holds for every generic function of this shape, since P-190 forbids naming `=`, and it goes against the inference rule that gives such a parameter its bound. Walk can refuse only at run time. Not built.
- *Compare exactly.* 20 declarations of `=` in the `.fss` files and 20 in the `.fsi` files, each through `QQ`. It brings back part of what was just struck, and `<` would stay refused. Not built.

**Q4, for information.** At `f(n, m, 7)` with two typed values of different types on the left, the patches take the nearest, `m`, unless it cannot hold the numeral or no declaration takes the call so. This is the review's reading, taken on the coordinator's word, not the curator's. The marker finds that shape at two functions of the library's (`numeralRR32`, `FortressBuiltin.fss:67`, and `numeralRR64`, `FortressLibrary.fss:390`) and at `oneRounding` in two tests, each with a single declaration, so the other reading gives the same answer. The patches' own test asserts it (`nearest`, `NumeralMostSpecificWalk.fss`). No other call in the library, the suites, the demos or microGPT has it. It needs no question.

## 6. The gaps

| Gap | On the patched tree |
|---|---|
| R-1017, `g(5)` | cured on both paths, by patch 2; also for `va(xs: Any...)` beside `va(x: NN32)` |
| R-1566, `300 + c` | cured by patch 2, also `100000 - d`, `10^20 + w` and `3000000000 + i` (`LeftBig.fss`) |
| R-978, `same(h, 0.5)`, `same(q, 0.1)`, `same(y, 7)` as a program's generic | right on both paths (`NumeralMeetingRuleWalk`, `ContainersC.fss`) |
| R-1444, `i = 2.0`, `firstA(k, 2.5)` | cured by patch 3 |
| R-1628, R-1661 | cured: a numeral beside a value, by patch 2; the 15 pairs, by patch 4 |
| R-506, the 64 combinations | cured by patch 3 |
| R-1277, `widen(1) LSHIFT 40` | cured where a value gives the numeral its type. `k(W, 40)`, whose `W` takes no numeral, is still 'Ambiguous coercion'; the row stays, narrowed |
| R-1449, an infinity as an operand | the row's three programs are refused now, but not by the message 'rounds to infinity'; one says 'Right-hand side has type QQ, but declared type is RR64' |
| A program's number type with one `=` | right on both paths beside a numeral, a `ZZ32` and a `ZZ64`, in both orders, by its own `=` and not `SEQV` (`Own2.fss`, `OwnNumber.fss`) |
| `=/=` | the negation of `=` at every pair (`PairsMatrix.fss`) |
| Tuples | `(n, i) = (i, n)`, triples, and a pair taken whole by a type parameter: right on both paths |
| `Just(n) = Just(i)`, `<|n|> = <|i|>`, a `ZZ64[2]` and a `ZZ32[2]`, maps | `false` on both paths, as on the base: two instances of one generic type, which are invariant, and no coercion joins them. `Just(n) = Just(7)` is `false` too, since the 7 stands alone in its own call. Not repaired: it is the containers' rule, not the numeral's |

**R-1307 (another probe's).** Compiled, `r =/= z` for a `ZZ16` 3 and an `RR64` 3.0 was `true` beside `r = z` `true`. It is `false` now, because the operands convert before the choice. So the row's library case is cured where both types are known. Its other half stays. In `same[\T\](a: T, b: T) = a = b`, a program's type with its own `=` that does not extend `Equality` compares by `SEQV` compiled and by its own `=` under walk, on the base too (`InGeneric.fss`, `Plain`). When that rung lands after this one, the chosen declaration of such a call is the generic `=`, no longer the one over `(Any, Any)`: its set must hold the declarations below a generic one.

**The five disagreements beyond the exception, all on the base:**

1. `Plain` above (R-1307's family).
2. `<|n|> = <|7|>` for `n: ZZ64`: walk `false`; compiled, a `ClassCastException` (`ListNumeralEq.fss`). Draft row 1.
3. `<|(t, 1)|>` for a string `t`, after a list written with `[\(ZZ32, ZZ32)\]`: compiled, refused (`ListPairNumeral.fss`). Draft row 2.
4. `{1 |-> n}`: compiled, refused (`MapNumeralKey.fss`). Draft row 3.
5. A list of pairs, or of a string and a number, compared by `=`: compiled, a `ClassCastException` (R-773).

## 7. Decisions

None is the curator's except where said.

1. **The nearest value on the left** (Q4). A value whose type cannot hold the numeral counts as absent, so the next one decides: `holds(c, 300, w)` for an `NN8` `c` and a `ZZ64` `w` runs the declaration over `ZZ64` (`NumeralMostSpecificWalk.fss`).
2. **A numeral converts once, from its exact value, into the parameter type of the chosen declaration.** So `r(f, 0.1)` for `r(a: RR64, b: RR64)` and `f: RR32 = 0.1` compares the `RR64` of the rounded `f` with the exact 0.1's `RR64` and is `false`. The alternative, first into `RR32` and then into `RR64`, chains two conversions, and coercion does not chain (`basic/conversions-coercions.tex`, "Principles of Coercion").
3. **A generic declaration at the value's type wins over a plain one at the default:** `plain(w, 7)` runs `plain[\T\](a: T, b: T)` beside `plain(a: ZZ64, b: ZZ32)`, since the 7 is a `ZZ64`.
4. **At a parameter wider than the value's type, as `Any` or `AnyIntegral`, the numeral keeps today's reading**, the default if nothing more specific takes it. This is P-173's sentence on `g(n, 5)`, and it leaves Q2 open.
5. **The receiver of a dotted call is not beside its arguments:** `Box(n).same(7)` over `(ZZ64)` and `(ZZ32)` runs the second (`numeral-pairs/NumeralOwn.fss`). P-173 speaks of a call's arguments. No decision covers it; the reading is mine.
6. **A type that declares no numeral coercion lends the narrowest type above it that does.** A program's object below such a trait needs it. Where the type itself declares one, nothing above counts: without this limit, `b + 300` for a `ZZ8` ran at a `ZZ32` through `AnyIntegral`.
7. **A constant that the fold wrote, and a join of numerals alone, stand as a numeral does.**
8. **`assert` and `deny` take two forms each**, with and without a message. Walk refuses one generic form with a varargs message beside `assert(flag: Boolean, failMsg: String)`: 'with generic type, at least one pair of parameters must have excluding types' (`VarargsBeside.fss`); the compiled path accepts it.
9. **`=` with neither own declaration nor meeting type goes to `SEQV` at the bound**, as today (Q3).
10. **No name of the library is added to the checker or to walk** (P-190).

## 8. Sentences of the specification made false

A rung gives these one entry of Appendix I, here `revival-numeral-beside`, a second for the library's `=`, here `revival-generic-equals`, and a callout at each passage. Each proposal below is the new text; the callout follows it.

1. **`basic/conversions-coercions.tex:123-130`**, "At a call, a numeral is applicable to a parameter of its default type and to a parameter of a type that fixes no type for it, at its default, and to a parameter whose type declares a coercion from the numeral's type, by that coercion … where two of them are not ordered, it invokes the one that the numeral's default fits." False where a value stands beside the numeral. Proposed, before it:

   > A numeral that stands beside a value in a call has the value's type, where that type takes the numeral: the type of the nearest argument on the numeral's left that is no numeral, and only where none on its left takes it, of the nearest on its right. An argument whose static type is `\TYP{Any}`, `\TYP{Object}`, `\TYP{Number}` or a type parameter fixes no type. The call invokes the declaration that it would invoke with a value of that type in the numeral's place, and the numeral is converted once, from its exact value, into the type of its parameter there. So of `\EXP{f(a\COLON\mathbb{Z}64, b\COLON\mathbb{Z}64)}` and `\EXP{f(a\COLON\mathbb{Z}64, b\COLON\mathbb{Z}32)}`, the call `\EXP{f(n, 7)}` for an `\EXP{n}` of type `\EXP{\mathbb{Z}64}` invokes the first. Where no value stands beside the numeral, where no declaration takes the call so, or where the declaration's parameter type is wider than the value's type, as `\TYP{Any}` is, the numeral is read as follows.

   `\revision{revival-numeral-beside}{Until 22~December 2026 this section read a numeral at a call alike whether or not a value stood beside it: the most specific declaration that takes it, by its default or its own coercion.}`

2. **`basic/conversions-coercions.tex:547-552`**, "A numeral's own coercion is the one exception to this order: …". Proposed, before it: "A numeral beside a value stands at that value's type before this order applies (`\secref{coercion}`), so that no coercion is counted for it."
3. **`basic/conversions-coercions.tex:625-630`**, "If $\Sigma$ is not empty then we use the overloading resolution … unless the call has a numeral argument and an element of $\Sigma'$ …". Proposed, before it: "In $\Sigma$ and $\Sigma'$, a numeral that stands beside a value counts as an argument of the value's type (`\secref{coercion}`)."
4. **`basic/inference.tex:62-64`**, "The one exception is a numeral's own coercion, by which a numeral reaches a declaration more specific than the one that fits it at its default". Proposed: "Two rules concern a numeral. Beside a value it has the value's type before the choice is made. Elsewhere its own coercion can reach a declaration more specific than the one that fits it at its default (`\secref{coercion}`)."
5. **`basic/inference.tex:397-400`**, "This holds in either step: in the choice among declarations … whether they differ at the numeral alone or at another argument too, and in the instantiation of a type parameter that only numerals fix." Proposed: "This holds in either step: in the choice among declarations that are applicable to a call with a numeral only with coercion and that would otherwise be tied, where no value beside the numeral decides, and in the instantiation of a type parameter that numerals fix, alone or together with a value: `\EXP{\VAR{pick}(k, 2.5)}` for a `\EXP{k}` of type `\EXP{\mathbb{Z}32}` is instantiated at `\EXP{\mathbb{R}64}`, though `\EXP{\mathbb{Q}}` takes both too."
6. **`basic/expressions/literals.tex:223-226`**, "The declared type of a variable, a field or a parameter, and the declared return type of a functional, are such places". Proposed, after it: "A value beside the numeral in a call fixes its own type for the numeral in the same way (`\secref{coercion}`): `\EXP{f = 0.1}` compares an `\EXP{f}` of type `\EXP{\mathbb{R}32}` with the `\EXP{\mathbb{R}32}` nearest to 0.1."
7. **`appendices/changes.tex:3130-3146`** (Effect of `revival-asfloat`), "for each of the library's forty-one coercions between number types, the type converted to declares `=` at the type converted from, and that type declares `=` at the first …" and "Two numbers of different types that no coercion joins, as a `QQ` and an `RR64`, compare by the library's fallback `=` over `Any`". Proposed: "Two numbers of different types compare by `\EXP{=}` at the narrowest type into which both are converted, by that type's own `\EXP{=}`: a `\EXP{\mathbb{Z}8}` and an `\EXP{\mathbb{N}8}` at `\EXP{\mathbb{Z}16}`. `\Library` declare no `\EXP{=}` between two number types, and their general `\EXP{=}` is generic, `\EXP{\KWD{opr}\;=\llbracket{}T\rrbracket(a\COLON{}T, b\COLON{}T)}`, with the answer `\EXP{a \sequiv b}`. Where no type takes both, as for an `\EXP{\mathbb{R}64}` and a `\EXP{\mathbb{Z}64}`, `\VAR{T}` is its bound and the answer is `\VAR{false}`; a program that means their values writes the conversion, `\EXP{x.\VAR{asRR64} = y}`." The next sentence, "The library's fifteen coercions from the two numeral types have no such pairs", goes, and "so that fallback answers" becomes "so the general `=` answers". The pair of `QQ` and `RR64` named there has no common type either, and stays an example. The last clause waits for Q3.
8. **`appendices/changes.tex:4227-4228`**, "not to the top-level declaration of `=/=`, whose parameters are of type `Any` and which the numeral fits at its default". Proposed: "not to the top-level declaration of `\EXP{\neq}`, which is generic".
9. **`appendices/changes.tex:5893-5898`** (Effect of `revival-numerals`), "and not to the top-level `=` of the library, whose parameters are of type `Any` and which the numeral fits at its default: at a call a numeral goes to the most specific declaration that takes it". Proposed: "and not to the general `\EXP{=}` of `\library`, which is generic: beside a value a numeral has the value's type (`\secref{coercion}`)".
10. **`appendices/changes.tex:5909-5921`**, "so for `c: RR32 = 0` the compiled type checker refuses `c =/= 0`, and refuses `c = 0` too, since the `=` of `Equality` and the one at `RR64` each apply to it only by coercion and neither is more specific, while `c = c` compiles and overflows the stack when it runs". Proposed: "so for `\EXP{c\COLON\mathbb{R}32 = 0}` the compiled type checker refuses `\EXP{c \neq 0}`, while `\EXP{c = 0}` and `\EXP{c = c}` compile and overflow the stack when they run". The sentence's "the expected failure `XXXNumeralEqualsRR32Compiled.fss`, which asserts `true`" stays true.
11. **`appendices/changes.tex:5922-5928`**, on `a: Any`: true still, and now the whole of the exception. Proposed, after it: "The compiled path converts no number typed `\TYP{Any}` or `\TYP{Number}`: for an `\EXP{a}` of type `\TYP{Any}` that holds a `\EXP{\mathbb{Z}64}`, `\EXP{a = i}` for a `\EXP{\mathbb{Z}32}` of its value is `\VAR{false}`, and the interpreter answers `\VAR{true}`."
12. **`appendices/changes.tex:5929-5936`**, "Both implementations leave a numeral at a declaration whose parameter is a type parameter declared without a bound … (row 1017 …)". The whole sentence goes.

`basic-lib/numbers.tex:36-82` stays true.

## 9. What a rung does

- The four patches, about 700 lines added and 315 removed in 33 files, two thirds of it in `Functionals.scala`, `OverloadedFunction.java` and `Numerals.java`. The sentences of section 8.
- Step 7's list gains `FixedWidthOverflowRungB`, `NumeralOwnTypeWalk`, `SumSignAccumulator`, `longPrim` and `simpleSum`, under the one library.
- Rows to close: R-1017, R-1444, R-1566, R-1628, R-1661, R-506. Rows to rewrite: R-1277 (section 6), R-1449 (the message), R-528 (`c = 0` compiles now and overflows), R-1016 (its new `Number` cases), R-1307 (its library case), R-1166 (a printed pair of numerals meets it).
- It is one large rung, with the risk in patches 2 and 3. If it must be split, 1 and 2 stand alone, and 3 lands before 4 or with it.

## 10. Defects

Draft rows, each shown by a program here on the base and on the patched tree:

1. Compiled against the one library, `<|n|> = <|7|>` for `n: ZZ64` stops, 'ClassCastException: class fortress.FortressLibrary$ZZ32 cannot be cast to class fortress.FortressLibrary$NaturalNumeral…'; walk gives `false`. `programs/ListNumeralEq.fss`. Implementation gap (checker).
2. Compiled against the one library, a list display of a string and a numeral, `<|(t, 1)|>`, is refused, 'NaturalNumeral cannot be written in a program except as a parameter's type', where the program holds a list written with `[\(ZZ32, ZZ32)\]` before it, and accepted without that line; walk runs it. `programs/ListPairNumeral.fss`. Implementation gap (checker).
3. Compiled against the one library, a map display with a numeral key, `{1 |-> n}` for `n: ZZ64`, is refused, 'is not applicable to an argument of type (NaturalNumeral[\1,10,1\], ZZ64)'; walk gives a map of one entry. `programs/MapNumeralKey.fss`. Implementation gap (checker).
4. `fortress compile` of a program with `"" v " : ZZ32"` for `v: Any` prints nothing, exits 0 and writes no jar, so the run says 'Could not load'. `programs/TypecaseBind.fss`. Implementation gap (checker).
5. Walk refuses at load `chk[\T\](x: T, y: T, m: Any...)` beside `chk(b: Boolean, m: String)`; the compiled path accepts it and runs each. `programs/VarargsBeside.fss`. Which one is right was not settled.

## 11. For FACTS

- **The general `=` of the one library receives two numbers of different types only where an operand is typed `Any` or `Number`, or where no type takes both.** Holds with patches 1 to 4. Limit: inside a generic body the marker reads `T`. A later worker would otherwise add pairs of `=` again. Evidence: section 2. Kind: a run with a marker on a changed build; no library name decides anything there (P-190). `NumberMixedEqualityWalk.fss` fails if a pair stops meeting.
- **Compiled, on the base, `a = i` for `a: Any` holding a `ZZ64` and a `ZZ32` `i` is `true`, by the dispatch at run time over the 82 declarations.** With patch 4 it is `false`. The choice at stake: a compiled program that compares numbers typed `Any` or `Number` changes its answer when the rung lands. Evidence: `EqTable.fss` on both builds.
- **A numeral as the base of a power takes the exponent's type** (with patch 2): section 3, `PowerBase.fss`. `RR64 / 10^n` needs `10.0^n` for a `ZZ64` `n`.
- **Walk's dispatch cache keeps a call whose numeral met only library types**, also with patch 2: the demo `BiCGSTAB` took 108.0 s on the patched tree and 160.0 s on the base, one after the other. No speed is claimed; it shows that no call misses the cache, as one did in an earlier rung.

## 12. Commands

- `GEQ_MARK=<file> ant testSystem`, with `marker.patch` applied: the forks inherit the variable, and each records there. `python3 programs/marks.py <file>` sorts a file that the checker wrote.
- `sed 's,^,../tmp/allc/,'` over a folder of generated `.test` files, each `tests=../../ProjectFortress/tests/X` and `compile`, given to `fortress junit` with `FORTRESS_LIBRARY=one`, compiles every walk test and demo in one JVM: 1,182 programs. `RationalTest` alone takes about 100 s, on the base too.

**Rules for the skills.** A promotion of an `XXX` test needs its run after the last edit of the code, not after an earlier one: one was promoted on the state of an earlier edit and failed in the suite. A marker belongs on the miss path of walk's dispatch cache; on every call the demo `BiCGSTAB` took 270.9 s, and 92.6 s after the move, each beside another demo.

## 13. INDEX

- `explorations/perf-probes/generic-equals/REPORT.md`: The probe of the numeral rule and the generic `=` as patches: a numeral beside a value takes the value's type at every call, and the library's 82 `=` between two number types go for one generic `=`; no comparison falls to `false`; `x / 10^n` for a `ZZ64` `n` is refused; the gaps, the sentences to revise and three questions.

## 14. For the rung's worker: patches 1 to 4 and the second way

The curator takes the second way for a power's base (item 715, his word of 2026-12-23): a value counts as beside the numeral only where the declaration takes both at one type. `6-one-type.patch` builds it on top of patches 1 to 4. In this form `n SEQV 7` and the ten pairs answer `false`, as today.

**The order:** `1-integer-default`, `2-numeral-beside-value`, `3-meeting`, `4-generic-equals`, `6-one-type`. Each applies with `git apply` after the one before it; all five were applied to `main` at `140d976fa6`. Leave out `5-seqv-not-decided.patch`: it is not in this rung, and it does not apply after `6-one-type`. The size of the five together: 799 lines added, 314 removed, in 32 files, 577 and 86 of them in 10 source files. `6-one-type` alone: +178 −74, of it +154 −72 in `Functionals.scala`, `Numerals.java` and `OverloadedFunction.java`.

**What `6-one-type` does.**

- `atOneType`, one on each path, asks of the declaration that the numeral's placement chose whether it takes the numeral and the value at one type: two parameters of one type; or `self` and a parameter below the trait that declares the method, as in `Equality[\T\]`'s `=(self, other: T)`; a type parameter of the declaration's own counts only as itself, so `parted[\A, B\](a: A, b: B)` relates no two arguments.
- Where the answer is no, the next nearest value is tried, and where none is left the numeral is read as with no value beside it.
- It names no operator and no library type (P-190). Section 4's sentence on the check for `Any` and `AnyIntegral` holds for the first form: a numeral at `AnyIntegral` beside a value taken at its own type is now one case of this check. At `(Any, Any)` the older check stands.
- `Format.fss:95` and `:97` go back to the team's text. Patches 2 and 6 cancel there, so the rung changes no line of that file.

**What each patch's test shows.**

| Patch | Test | Fails before it |
|---|---|---|
| 1 | none: no program can observe it; the byte oracle, 28,137 classes, none differs | – |
| 2 | `NumeralEqualsNumberWalk`, `NumeralMostSpecificWalk`, `RR32SiblingRungV`, `SmallIntegerTypes` (`300 + cMax`), `NumeralMostSpecificCompiled`, `NumeralEqualsRR32CompiledLink`, `OneLibraryFixedWidthOverflowRungB` | seen (section 4) |
| 3 | `NumeralMeetingRuleWalk`, `InferManyLoneParameters` | seen, compiled |
| 4 | `NumberMixedEqualityWalk`, `NumberEqualityOwnTypeWalk`, `SmallIntegerTypes` (`aOne = cOne`), `XXXNumeralBesideAnyWalk` | seen, under walk |
| 6 | `NumeralMostSpecificWalk` (`raised`, `after`, `parted`), `SmallIntegerTypes` (the powers and shifts of a numeral), `formatTest` | not run without patch 6; a marker that computes both ways records the other answer at `raised`, `after`, `10^n2`, `10^aFive` and `1 LSHIFT a7`; `formatTest` failed with patch 2 and the team's text |

**Where the two ways differ.** A marker computed both ways at each call where the check says no, over `ant testSystem` and the fourteen components. Outside the new test cases they differ nowhere. In the fourteen components, 9 such calls, each a shift by a numeral, give the same answer.

| Case, on both paths | First way | Second way |
|---|---|---|
| `10^n`, `n: ZZ64 = 2` | `ZZ64` 100 | `ZZ32` 100 |
| `x / 10^n`, `x: RR64` | refused | 0.015 |
| `10^b`, `b: ZZ8 = 5` | `IntegerOverflow` | `ZZ32` 100000 |
| `2^m`, `m: ZZ64 = 40` | 1099511627776 | `IntegerOverflow` |
| `1 LSHIFT b`, `b: ZZ8 = 7` | `ZZ8` −128 | `ZZ32` 128 |
| `1 LSHIFT m`, `m: ZZ64 = 40` | `ZZ64` 1099511627776 | the same |

The last row is 0 on the base, a `ZZ32` shifted by 40. `ZZ64` alone declares its shift's count at its own type, so for an `NN64` or a `ZZ` count the 1 stays a `ZZ32`.

**What ran on this form.**

- `ant testSystem`, once, with the marker in: 'BUILD SUCCESSFUL', 270 + 288 + 286 + 277 tests, no failure. `formatTest` is among them, with the team's text.
- The fourteen components compile: 'OK (14 tests)'.
- Compiled on the one library: `NumeralMostSpecificWalk`, `SmallIntegerTypes`, `NumeralEqualsNumberWalk`, `NumeralMeetingRuleWalk`, `NumberMixedEqualityWalk`, `NumberEqualityOwnTypeWalk`, and the five programs that step 7's list gains (section 9), all passing. The five ran on a build that also held the start of the next change, on `(Any, Any)`.

**What did not run on this form:** `ant testOneLibrary`, any test on the compiler's prelude, step 7, the demos, microGPT's quick checks and the count stage. All of these passed on patches 1 to 4 as section 4 says, but the prelude's and step 7 only in part.

**The test edits that are known.** All are in the patches.

- `testOneLibrary`'s four failures of section 4: one is `XXXOneLibraryFixedWidthOverflowRungB`, promoted in patch 2. The other three were one wrong promotion of mine, which the patches do not hold. None is left to do.
- `formatTest` needs none.
- `XXXOverloadReturnEveryInstance.fss:13`, in patch 3.

**Traps.**

- Three `XXX` tests go or are renamed while an open row names them: `XXXNumeralBesideTypeParameterWalk` (R-1017), `XXXInferComboCap` (R-506) and `XXXOneLibraryFixedWidthOverflowRungB` (R-1277, and FACTS). `ledger.py landing-check` reports each until its row is closed or rewritten.
- R-1277 stays open, narrowed (section 6).
- In a test, a parameter named `count` does not load: 'Variable count is already declared'.
- The demo `BiCGSTAB` and `RationalTest` are slow on the base too.

**The specification.** Section 8's list, with three changes.

- *Its item 1* gets, after "the nearest on its right": "The value counts only where the declaration that the call so invokes takes it and the numeral at one type: at two parameters of one type, or at `\KWD{self}` and at a parameter of the method's own type. So the 10 of `\EXP{10^n}` has its default for an `\EXP{n}` of any type, since a power takes its exponent at `\TYP{AnyIntegral}`; and the 1 of `\EXP{1 \mathrel{\OPR{LSHIFT}} n}` for an `\EXP{n}` of type `\EXP{\mathbb{Z}64}` is a `\EXP{\mathbb{Z}64}`, since that type takes a shift's count at itself." Its last sentence then reads "Where no such value stands beside the numeral, or where the parameter type of both is wider than the value's type, as `\TYP{Any}` is, the numeral is read as follows."
- *`appendices/changes.tex:4205-4210`*, "A numeral beside a value of an integer type is converted to that type where no declaration of the operator is applicable to the two without coercion, or where the one that is applicable is less specific than that type's own". Proposed: "A numeral beside a value of an integer type has that type where the operator takes both at one type (`\secref{coercion}`), and that type's own declaration of the operator is then the most specific".
- *`appendices/changes.tex:4215-4218`*, "a numeral exponent reaches the power's declarations over `\EXP{\mathbb{Z}32}` and `\TYP{AnyIntegral}`". It stays true at the integer types. At `\EXP{\mathbb{R}64}` and `\EXP{\mathbb{R}32}` a numeral exponent now stands at the base's type. Proposed, after it: "beside a base of type `\EXP{\mathbb{R}64}` or `\EXP{\mathbb{R}32}` it has the base's type".
- *`appendices/changes.tex:5715-5720`*, "that a numeral at a call goes to the most specific declaration that takes it, by its own coercion if need be, with its default as the last resort". It records the decision of 10 November and stays as history. Proposed, after it: "It decided on 22~December 2026 that beside a value which the declaration takes at the same type a numeral has the value's type, so that this rule holds only where no such value stands beside it."

## 15. `n SEQV 7` and the ten pairs, as patches after the rung

A series of its own, on top of patches 1, 2, 3, 4 and 6: `7-any-is-one-type.patch`, then `8-equals-by-value.patch`. `5-seqv-not-decided.patch` is replaced by 7. Nothing is kept apart.

### 15.1 `n SEQV 7` (item 713)

**The rule, in the words that the curator read:** a value counts where the function takes it and the numeral as the same type. `SEQV` takes both at `Any`, so the 7 beside a `ZZ64` `n` is a `ZZ64`, and `n SEQV 7` is `true` on both paths. So is `f SEQV 0.1` for the `RR32` nearest 0.1. A value typed `Any` or `Number` is still no known type.

**The reading holds, with two limits that I found by building it to the letter first.**

1. **A varargs parameter.** To the letter, the arguments of `xs: Any...` are all taken at one type, so the 7 of `format("loss %f after %d steps", x, 7)` beside an `RR64` `x` becomes 7.0. The library's own `format` then stops: 'Unification error: Closure/Constructor for radix param 2 (val:ZZ64) got arg 7.0:RR64'. Today it prints `loss 1.5 after 7 steps`. `print` and `println` of `Stream` and `File` would print `7.0`. Such a parameter relates no two of its arguments. So patch 7 takes each argument of a varargs parameter by itself where its type is wider than the value's. At a varargs parameter of a number type nothing changes, since the numeral converts into that type anyway.
2. **A more specific declaration that the numeral's own conversion reaches.** `g(n, 5)` over `g(a: Any, b: Any)` and `g(a: ZZ64, b: ZZ32)` still runs the second, as P-173 says in so many words. So the older check at `Any` does not go as a whole. What goes is its last clause: with no such declaration, the numeral now has the value's type and not its default.

**What is left of the harm.** A program's own function of two parameters of type `Any` that prints and does not compare: `show(x, 7)` for `show(a: Any, b: Any)` and an `RR64` `x` gives `1.5 7.0`, where it gives `1.5 7` today. No rule that names no function tells `show` from `SEQV`. A search of the library, the suites, the demos and microGPT for such calls finds none whose printed form moves: the declarations over two parameters of type `Any` that receive a numeral beside a typed number are `SEQV` and the test helpers `tst` (`tests/Brackets.fss:34`, a `ZZ64` where it was a `ZZ32`, printed alike). The marker that shows it for whole suites has not run through one yet (15.4).

**What moves** (`programs/Varargs.fss`, `PrintBeside.fss`), on both paths alike: `n SEQV 7`, `7 SEQV n` and `f SEQV 0.1` from `false` to `true`; the 7 of `two(n, 7)` for `two(a: Any, b: Any)` or `(a: Number, b: Number)` from a `ZZ32` to a `ZZ64`. `parted[\A, B\](a: A, b: B)` and every varargs call stay.

### 15.2 The ten pairs (item 714)

`n = x` for the `ZZ64` 3 and the `RR64` 3.0 is `false` today, with no warning, where `n + x` and `n < x` are refused.

**Every way that I found, judged by the brief's four things.** The cases are `programs/TenWays.fss` and `TenPairs.fss`. "Own type" is a program's number type with one `=` of its own and a coercion from `ZZ64`.

| Way | A silent wrong answer | Both paths the same | Own type, one `=` | Refuses what is valid today | Tried |
|---|---|---|---|---|---|
| **A. `false` stays** | yes, all ten pairs | yes, but not for a number typed `Any` | served | nothing | the tree |
| **B. The checker refuses** a call whose type parameter meets two unlike arguments at no type | none compiled | no: walk sees no static type, and goes on answering `false` until it runs the checker (P-12) | served | yes: the rule can name neither `=` nor a number, so it also refuses `<|"x", 1|>`, and the comparison of a `G[\String\]` with a `G[\ZZ32\]` in `tests/GS3.fss` | not built |
| **C. A declaration at `Number`**, `=(a: Number, b: Number)` or `=[\T extends Number\](a: T, b: T)` | – | – | the first takes `Wide = n` before `n` converts | – | both, under walk: the library does not load |
| **D. Twenty exact declarations** | none for typed numbers | yes for typed numbers; a number typed `Any` only where the compiled dispatch reaches them (F-622) | served | nothing | not built |
| **E. The general `=` compares two numbers by their exact values** | none | yes, also for the library's numbers typed `Any` or `Number` | served | nothing | **built, patch 8** |
| **F. The general `=` raises** at two numbers with no common type | none | yes | served | yes: a search in a list of `Any` or `Number` stops at the first number of another type | not built |
| **G. No general `=`**, as in the compiler's prelude | none | nearly: refused compiled, stopped under walk | served | yes: every `=` of values whose type declares none, and of values typed `Any`; 23 places of the library's main component, each in a generic body (checked since on a copy: `../../reviews/equality-across-types-2026-12-23.md`, section 5) | not built here |
| **H. `QQ` takes an `RR64` by a coercion**, exact but for NaN and the infinities | none | yes | served | nothing, but `n + x` and `n < x` then run too, in rational arithmetic, unasked | not built |
| **I. `RR64` takes a `ZZ64` by a coercion** | yes: 2^53 + 1 equals 2.0^53 | yes | served | nothing | not built; P-74 rules it out |

**Why C cannot be.** `Number` is open (P-160), so a value can be a `Number` and a `Region` at once. A declaration at `Number` then stands beside `Region`'s own `=` with no more specific one for their meet, and walk refuses the library: 'first parameters a:[Number,Number] and self:[Region,Region] are unrelated (neither subtype, excludes, nor equal)'. The bounded form is refused in the same way. Each trait with an `=` of its own, a program's too, would have to exclude `Number`.

**The way that I choose is E.** Its one change is in the body of a declaration that P-165 already rewrites:

    opr =[\T\](a:T, b:T):Boolean =
        typecase (a, b) of
            (x:Number, y:Number) => equalNumbers(x, y)
            else => a SEQV b
        end

- **It is reached only where no type takes both**, or where a static type hides the numbers. Typed numbers that meet run their common type's own `=`, as before.
- **It compares exact values.** Every number of the library's types has a rational value, but for a NaN and the infinities. `equalNumbers` compares the two; the significand and the exponent of a float are read from its bits, with no rounding. A NaN or an infinity equals no exact number.
- **Every implicit conversion of the library is exact (P-74).** So with E, `=` between two of its numbers means one thing at every pair, whether they convert or not: they have the same value. The written `beyond.asRR64 = nearest` rounds, and is `true` for the `ZZ64` 2^53 + 1 and the `RR64` 2^53; `beyond = nearest` is `false`.
- **It forces no float on a program's number.** The struck `asFloat` was a method that each number type had to supply. Here a type of a program's own has no value that the library knows, and compares by its own `=`, or by `SEQV` where it declares none. `Cx(3.0, 0.0) = x` is `false`.
- **It mends most of the accepted exception.** `a = i`, `a = 7` and `a = x` for `a: Any` holding a `ZZ64` give the value's answer on both paths, since the general `=` looks at the values. With patches 1 to 6 alone the compiled answers were `false`. The team's `generatorTest.fss:39` will then hold when walk runs the checker.
- **Its cost.** 50 lines in `FortressLibrary.fss`, three private helpers of it, no line in the api, none in the checker or in walk.

**What E changes against P-165**, whose words are "its general `=` is generic, both sides of one type: `opr =[\T\](a: T, b: T) = a SEQV b`. So `=` works like `+`: each type's own, plus conversion".

| P-165 | With E |
|---|---|
| No `=` between two different number types is declared | the same |
| One general `=`, generic, at one type parameter | the same declaration |
| Its body is `a SEQV b` | two numbers compare by value; any two other values by `SEQV` |
| Both sides are of one type | true where a type takes both. At the ten pairs `T` is `Any` or `Number`, so the type parameter relates the two sides in name only, and the body compares numbers of two types |
| `=` works like `+` | up to the ten pairs: there `n + x` is refused, and `n = x` answers |
| Where no type takes both, the program writes `x.asRR64 = y`; what `=` does without it is open | the program need not write it. The two can differ: the written conversion rounds, the general `=` does not |
| A number typed `Any` or `Number` is not converted | still not converted; its value is compared |

P-168 stands: `n SEQV x` is `false`. The way nearest to P-165's letter would be a refusal, B or G, and each has the cost that the table above gives.

**What stays of the exception** (P-59, P-209), each asserted in `XXXNumeralBesideAnyWalk.fss`, which walk fails and the compiled path passes: the choice among a program's overloads beside a value typed `Any`; `a SEQV 7`; a numeral that rounds, `b = 0.1` for the `RR32` nearest 0.1 typed `Any`; and a program's own number type, `m = Wide(big(7))`, whose coercion walk applies by the run-time type.

### 15.3 The patches

| Patch | Sources | Library | Tests | In all |
|---|---|---|---|---|
| `7-any-is-one-type` | +77 −30, 4 files | – | +17 | +94 −30, 6 files |
| `8-equals-by-value` | – | +51 −2, 1 file | +57 −7 | +108 −9, 3 files |

- **7.** The check at a type wider than the value's keeps the value's type, unless the numeral's own conversion reaches a more specific declaration. `atOneType` refuses a varargs parameter there. Walk's `NonPrimitive.atValuesBeside` does the same for a function that is not overloaded, which walk never sends through its choice of a declaration.
- **8.** The body of the general `=`, and its three helpers. `debugText`, which patch 4 adds, becomes `private`, as the helpers are: a program can use each of these names for its own.
- *Tests of 7:* `NumeralEqualsNumberWalk` (`n7 SEQV 7`, `7 SEQV n7`, `f1 SEQV 0.1`, `strictly(n7, 7)`), seen failing without the change on both paths; `NumeralMostSpecificWalk` (`ofTwo`, `ofMany`, `ofBoth`).
- *Tests of 8:* `NumberMixedEqualityWalk`, the ten pairs in both orders, the edges, and numbers typed `Any` or `Number`; `XXXNumeralBesideAnyWalk`, now with what stays of the exception.

### 15.4 What ran, and what did not

On the form with 7 and 8, on both paths, with one answer for both:

- `NumberMixedEqualityWalk`, `NumeralMostSpecificWalk`, `NumeralEqualsNumberWalk` and `NumberEqualityOwnTypeWalk` pass under walk and compiled. `SmallIntegerTypes` passes under walk. `XXXNumeralBesideAnyWalk` fails under walk as it is meant to, and passes compiled.
- `TenPairs.fss` prints the same on both paths. `TenWays.fss` differs at one answer, `a = Wide(...)` for a number typed `Any`: the exception.
- The fourteen components compile with the new `=`, 'OK (14 tests)', on a build that had patch 7 in its first form, to the letter.

Not run: `ant testSystem` (started, and stopped on the coordinator's word), `ant testOneLibrary`, microGPT on either path, the demos, the count stage.

### 15.5 Sentences of the specification

On top of sections 8 and 14.

- `basic/conversions-coercions.tex`, the new passage of section 8's item 1. Its last sentence becomes: "Where no such value stands beside the numeral, the numeral is read as follows; so it is where the two parameters are of a type wider than the value's, as `\TYP{Any}` is, and a declaration that the numeral's own coercion reaches is more specific. The arguments of a varargs parameter of such a type stand each by itself."
- `basic/expressions/literals.tex:227-232`, "Where nothing fixes a type, as where … a parameter has the type `\TYP{Any}` … the numeral is converted into its default". Proposed, after it: "Beside a value that the call takes at the same parameter type, the value fixes the type there too: `\EXP{n \sequiv 7}` is `\VAR{true}` for an `\EXP{n}` of type `\EXP{\mathbb{Z}64}` that is 7 (`\secref{coercion}`)."
- `appendices/changes.tex:3130-3146`, section 8's item 7. From "their general `=` is generic" on it becomes: "their general `\EXP{=}` is generic, `\EXP{\KWD{opr}\;=\llbracket{}T\rrbracket(a\COLON{}T, b\COLON{}T)}`. It compares two numbers by their exact values and any other two values by `\EXP{\sequiv}`. So where no type takes both, as for an `\EXP{\mathbb{R}64}` and a `\EXP{\mathbb{Z}64}`, they are equal if their values are: the `\EXP{\mathbb{Z}64}` 3 and 3.0, but not $2^{53}+1$ and the `\EXP{\mathbb{R}64}` $2^{53}$. A NaN or an infinity equals no number of an exact type. The written conversion `\EXP{x.\VAR{asRR64} = y}` rounds first. A number type of a program's own that declares no `\EXP{=}` compares by `\EXP{\sequiv}`."
- `appendices/changes.tex:5922-5928`, section 8's item 11. The proposal there is false with patch 8. In its place: "The compiled path converts no number typed `\TYP{Any}` or `\TYP{Number}`, but the general `\EXP{=}` compares its value, so that `\EXP{a = 0}` is `\VAR{true}` there too. The paths differ where the numeral's default is another value than its conversion, as for the `\EXP{\mathbb{R}32}` nearest to 0.1 beside 0.1, at a call that chooses among a program's declarations, and at `\EXP{\sequiv}`."

### 15.6 Left for the curator

1. **The ten pairs:** E, or `false`, or a refusal. The table of 15.2 is the case; E is built.
2. **The varargs limit on `n SEQV 7`'s rule.** The words that the curator read do not hold it. Without it `format` and `print` get worse.

**A defect met on the way:** under walk `m.nextUp` for the `RR64` −0.0 gives 0.0, whose bits are 0, where 0.0's own `nextUp` is 4.9E-324. Not run compiled; no ledger row looked for.
