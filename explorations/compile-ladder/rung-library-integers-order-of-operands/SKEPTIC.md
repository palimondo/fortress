<!-- The skeptic of rung B, climb batch 44, run 2: what I attacked, the numeral at AnyIntegral that the third step made a wrong false compiled and its repair, two differences between the paths that the step makes and that two expected failures hold, and the verdict. -->

# Skeptic's report on rung B

I judged `75a8367593`. My commits: `2437150e92`, the one repair of the change; `11cf6a27c1`, two expected failures with their rows and sentences; and this report.

**Verdict: approved, with the repair.** The four steps do what the section asks. The third step reached further than its programs showed: it turned one right compiled answer into a wrong one, which I repaired, and it makes the two paths differ in two rare forms, which stay, recorded.

## 1. What I attacked

The programs are in `programs/`. Each ran under walk and compiled against the one library, on the rung and on the base 04d3f8648b.

| program | what it asks | result |
|---|---|---|
| `BesideForms` | 20 forms of a call that takes a value and a numeral at one wider type: varargs, `AnyIntegral`, `Index`, a bounded parameter, methods and functional methods of generic objects and traits, `QQ`, a numeral that the value cannot hold, folded constants | the paths agree but at `(a: Number, b: AnyIntegral)`, R-1541 on the base too; since my repair at every form |
| `BesideOverloads` | nine sets of overloads with a declaration over `Any` or `Number` beside narrower ones, functions, methods and functional methods | the paths agree everywhere |
| `BesideFunctionValue` | a call of a function value whose own parameters are wider than its arrow type's | finding 2 |
| `BesideAnyIntegral` | a value typed `AnyIntegral` or by a parameter under `Integral`, beside 7 | finding 1 |
| `DivCmpEdges` | `DIVREM`, `DIVMOD`, `DIVIDES` at seven pairs of widths, zero divisors, `ZZ8`'s least value over -1, both in generic code; every operator of an integer and a `QQ`; `CMP` at 0/0 and the infinities | right, and the same on both paths |
| `EqAnyShapes` | `=` at `Any` and at a type parameter on pairs, triples, characters, `Just`, large negative integers | finding 4 |
| `ExactFloats` | `x = q` for 180 floats between 1e-116 and 1e67 in magnitude, `q` computed another way, and the floats next to each | 180 right on both paths |

Also: a program's own number type with a `where` clause on its numeral coercion, one with an inherited coercion, a coercion that prints (one value a place, on both paths), tuples in tuples, joins of numerals in an `if`, objects, functions and `()` at `=`. All agree.

The 91 programs of `compiler_tests/` whose names hold a numeral, a coercion, an equality, a varargs or a most specific choice, under walk, old code against new: 90 print the same, and `NumeralMostSpecificCompiled` differs in one line number of the library.

## 2. The findings

1. **A numeral beside a value typed `AnyIntegral` became a `ZZ` compiled. Repaired, `2437150e92`.** For `k: AnyIntegral = i` with the `ZZ32` 7, `k SEQV 7` was `true` on both paths on the base, and is `false` compiled at `75a8367593`:

       walk      anyint zz32 zz32 zz32 true true true
       compiled  anyint zz32 zz32 zz false false true

   The step gives the 7 the type `AnyIntegral`. The library's coercion of that type from a numeral ended in an `if` with a `ZZ32`, a `ZZ64` and a `ZZ` block, and the compiled checker converts each block into the widest (R-1541). The coercion now writes the type of its blocks, `z.asZZ32 typed AnyIntegral`, in `Library/FortressLibrary.fss`. The coercion's own text settles the answer: a 7 is a `ZZ32`. R-1541, the checker's `if`, stays open as the section says.

   Test: `tests/NumeralEqualsNumberWalk.fss`, two assertions. Expected failure, as echoed: "NumeralEqualsNumberWalk prints FAIL at 'a ZZ32 typed AnyIntegral and a numeral are strictly equivalent'". On the worker's library, compiled:

       FAIL: a ZZ32 typed AnyIntegral and a numeral are strictly equivalent

   After it: `PASS`. The exponents and shift counts that a program writes as numerals go through this coercion too, so I ran step 7's 57 programs that use one or name `AnyIntegral`, with nine of the rung's family: 'LISTED 66 PASS 66 FAIL 0'. `harness-one.sh` on eleven: 'OK (11 tests)'. `one_library_tests`, nine files with `OneLibraryComponents.test`: 'OK (26 tests)'.

2. **Under walk a numeral at a call of a function value is read by the function's own parameters. Recorded, `11cf6a27c1`.** For `f: (ZZ64, ZZ32) -> String` that holds `second(a: Any, b: Any)`, `f(n, 7)` gave a `ZZ32` on the base and gives a `ZZ64` now; compiled it is a `ZZ32`. At `(Any, Any) -> String` the step repairs walk, which gave a `ZZ32`. A function value under walk carries no arrow type, so walk cannot tell the two apart without a design. Row NEW-B-2, `tests/XXXNumeralAtFunctionValueWalk.fss`, which passes compiled and is on step 7's list.

3. **`n SEQV 14/2` is `true` under walk and `false` compiled. Recorded, `11cf6a27c1`.** On the base it was `false` on both. The checker converts no whole quotient of numerals at an integer type: it refuses `n: ZZ64 = 14/2` too, on the base as here, which `constant.tex`, "Static Expressions", asks for. A repair changes what the key of a kept choice says (`readsNumerals`, `STypeChecker.scala`), so I left it. Row NEW-B-3, `one_library_tests/XXXOneLibraryWholeQuotientAtInteger.test`.

4. **Pairs typed `Any`.** `(n, x) = (x, n)` for a `ZZ64` and an `RR64`, both sides typed `Any`, is `true` under walk since the fourth step and `false` compiled, as `(n, i) = (i, n)` was before it. The compiled dispatch takes a generic declaration only where both arguments have one run-time type at each type parameter, which is R-1437. The record gives that row a note. Typed pairs agree.

5. **Sentences.** `decision-record.md`, the draft rows R-1016 and R-1541, the drafts of F-599 and F-622 and the report's sentence on function values say the above. The specification's effect of `revival-generic-equals` loses its departure on `AnyIntegral`, and that of `revival-numeral-beside` gains findings 2 and 3. The LaTeX builds, 'BUILD SUCCESSFUL' twice, with no wrong reference. I ran the draft rows through `ledger.py` on a copy of the ledger: each fits the template.

## 3. The questions of the role

- **Did the test come first?** Yes. The worker's calls of 03:12, 03:13, 03:18 and 03:44 UTC echo the `Expected failure:` lines that the report quotes, and show the failures on the code before the change. The report names the one run that failed another way, a missing parenthesis.
- **Does each test say what the specification says?** Yes. `parted[\Any, Any\](w, 7)` as a `ZZ32` rests on F-599, two type parameters being of no one type, which `conversions-coercions.tex` does not say in words; both paths did so before.
- **Is it complete?** `DIVREM`, `DIVMOD` and `DIVIDES` stand on each of the nine types. I compared each number type's declarations with the two-argument operators of `Integral` and of the order traits: none is left in a trait alone.
- **Is it the smallest change?** The finished patches are applied as they stand. What is beyond them is the worker's repair of the interpreter's half, one method that replaces `OverloadedFunction.ownParameterAt` and two overrides, and is used.
- **Has a loud failure become a quiet value?** `i DIVREM n` and `z CMP q` answer where they were refused, as the specification declares. Nothing else.
- **The checker's time.** `checker-count/run.sh`, the base build and then `75a8367593`, beside the other rungs, load 7 to 15: 147 s and 164 s of CPU time, 2 min 2 s and 2 min 43 s in all. The tables are equal, `#total 0`, `#crash none`, and the outputs equal but for the tree's path. Intel Xeon at 2.10 GHz, model 207, 4 CPUs, booted 2026-12-23 14:38 UTC, OpenJDK 25, `FORTRESS_THREADS=1`. The tables are those of the worker's commit. My repair edits no checker code.
- **Points to report.** The worker's one stands. Its first point, a printed line that changes, I found in no program of the tree either.

## 4. Left for the gather

The merged tree's programs that the batch's record names. Nothing more from here.
