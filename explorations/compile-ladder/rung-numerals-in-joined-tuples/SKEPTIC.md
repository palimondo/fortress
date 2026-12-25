# The skeptic's record of rung T, climb batch 45

Judged head: 1b96e80a37. No earlier launch. Verdict: **approved**, with the two repairs below. No finding needs the judge.

## What I attacked

My programs are in `programs/`, each name beginning `Sk`, and `programs/tuple_fuzz.py`, which writes random ones. Each ran compiled on the rung and on the base (`old-fortress.sh`) and under walk. They hold no shared state, so I ran them at one thread; the test harness runs at four.

| program | what it tries | walk | the worker's code | the base |
|---|---|---|---|---|
| `SkRet` | step 1 at an undeclared return type, a top-level binding, a closure, a local function, one name, a block, a try, a case, atomic | 10 lines | the same 10 | refused |
| `SkCrossJ` | step 2 where the pair's other element has a declared type that its numerals convert into | 3 lines | **refused** | refused |
| `SkPair32` | step 2 beside a numeral or a value at the same type parameter | 4 lines | **the code generator stops** | the same |
| `SkWhole`, `SkZ` | step 4 where another argument of the call has to convert | 6 and 5 lines | **`SkWhole` refused; `SkZ` dies, 'ClassCastException'** | refused; dies |
| `SkMore`, `SkOvS` | an if of a string and a numeral, one pair twice, a pair in a pair; ifs of numerals at overloaded functions | runs, but a pair in a pair (`SkWn1`) | `SkOvS` refused | refused |
| `SkUn2`, `SkMx` | step 1 beside a conditional of two objects, and of a string and a numeral | `ZZ32 1`; `ZZ32 1 ZZ32 2` | **refused** | **runs, as walk** |
| `SkMx2` | the second with numerals of unlike defaults | `ZZ32 1 ZZ64 2` | refused | refused |
| `SkExp`, `SkCtx`, `SkCtxB` | pairs at `(Any, ZZ64)` and `(Object, ZZ64)`, bindings, arguments and generic calls with an expected type | 6, 5 and 3 lines | the same | stops the code generator |
| `SkMet2` | step 3: a clause below, at and above one element and the other, a type parameter's element, a generic object's | 7 lines | the same | refused |
| `SkMetO`, `SkU3` | step 3: a clause at `Object` and `Any`; a conditional of three objects | run | refused; dies when the pair is made | the same two |
| `SkVa`, `SkQ2` | varargs, a list display, a folded quotient, the one library | run | `<\|(k, 2), (3000000000, 4)\|>` and the quotient refused | refused |

## Findings and repairs

**1. A defect of the change: a program that compiled and ran was refused.** The meeting by position took every element apart into its results, so a conditional of typed values had no one type:

    (s, n) = if k = 1 then (if k = 1 then Sq else Ci end, 1) else (if k = 2 then Sq else Ci end, 4) end
    base:             ZZ32 1
    worker's code:    Right-hand side has type OR((OR(Ci,Sq), NaturalNumeral[\1,10,4\]),(OR(Ci,Sq), NaturalNumeral[\1,10,1\])), but left-hand side is a tuple of 2 variables.

The same with `if a then "x" else 1 end` at the position (`SkMx`). The text gives an `if` the union of its blocks' types (`basic/expressions/if.tex`), and walk runs both. Repair, 17066b9286: an element without a numeral or a tuple among its results stands at its own type, and one with numerals beside typed values at its type at the numerals' default, as on the base. `joinInto` now converts each element by itself, so `SkMx2` runs too.
Test: `NumeralTupleUnlikeDefaults`, `besideConditional` and `besideMixed`, compiled with the worker's `meetingByPosition`:

    Expected failure: NumeralTupleUnlikeDefaults is refused at besideConditional and besideMixed, 'Right-hand side has type OR((OR('
    NumeralTupleUnlikeDefaults.fss:84:5-111: Right-hand side has type OR((OR(Ci,Sq), NaturalNumeral[\10,10,3000000000\]),(OR(Ci,Sq), NaturalNumeral[\1,10,1\])), ...
    NumeralTupleUnlikeDefaults.fss:89:5-111: Right-hand side has type OR((OR(NaturalNumeral[\1,10,3\],String), ...

**2. The faults of steps 2 and 4, left where another argument of the call has to convert.** `preDefault` serves the attempt by subtyping. Where some argument needs a coercion, even a numeral at a `ZZ64` parameter, the call is typed by the attempt with coercion, which starts from the arguments as written and knew a numeral only as an argument or as an element of a written tuple. So `wide((1, 3000000000), 2)` for `wide[\S\](x: S, y: ZZ64): S` compiled and died, `Counted((s, 7), 1)` died against the one library where R-1735's `Cell((s, 7))` runs, and `first(if … (1, 2) else (3, 4) end)` was refused for `first[\S\](p: (S, ZZ64)): S`. The text is that of steps 2 and 4: a type parameter that numerals alone fix takes their narrowest default. Repair, 344043584b: in `checkApplicableWithCoercion`, `flatten` takes a join result by result (and takes in `flattenLike`, which said the same recursion again), and a parameter that tuples of numerals alone fix takes their meeting by position. The same repair types an `if` of numerals there: `wide(if k = 1 then 1 else 3000000000 end, 2)`.
Tests: `NumeralTupleJoinAtTypeParameter` (five cases) and `OneLibraryPairWithNumeralInstance` (one), on the worker's code:

    Expected failure: on the worker's code NumeralTupleJoinAtTypeParameter does not link: besideDeclared 'is not applicable', and besideConverted's two names 'Right-hand side has type OR('
    Expected failure: on the worker's code OneLibraryPairWithNumeralInstance links and stops at the last assertion, 'another instance' ..., or dies there
    ONE_JVM=1 .../junit.sh sk1 ProjectFortress/compiler_tests NumeralTupleJoinAtTypeParameter.test ...   'Could not check call to function besideDeclared', 3 errors
    FORTRESS_LIBRARY=one ONE_JVM=1 .../junit.sh sk1o ProjectFortress/one_library_tests OneLibraryPairWithNumeralInstance.test   ClassCastException: class fortress.FortressLibrary$ZZ32 cannot be cast to class fortress.FortressLibrary$NaturalNumeral…

**3. Corrections, a29db1966d and the commit of this file.** Three defects met beside the change, the same on the base, each with a row for the record and an expected failure: NEW-T-2, an `if` of numerals as the argument of an overloaded function is 'Ambiguous call' (`XXXNumeralJoinAtOverloadedFunction`; the place is `DeclarationChoice.scala`, which the section closes); NEW-T-3, under walk no element of a pair in a pair converts at a generic function's parameter (`tests/XXXGenericNestedPairConvertsWalk`); NEW-T-4, under walk pairs at one type parameter meet only where one of them holds the widest numeral of each position (`tests/XXXNumeralPairsAtTypeParameterWalk`, `SkWB`). NEW-T-1 has a third form, a clause's type above the one trait that a conditional's objects share; giving the element that trait compiled and died, since `CodeGen.clauseNameType` holds the name at the clause's type, so it stays an expected failure. Notes for R-1452 and R-1472. The report did not say that the types change also where the tuples go to one name or to `Any`: `p = if k = 1 then (1, 2) else (3000000000, 4) end` held a ZZ32 1 and holds a ZZ64 1, on both paths.

## The questions

- **Is it right?** With repairs 1 and 2, yes. `tuple_fuzz.py` wrote 200 programs (seeds 1 to 3), each run with two arguments. In 189 the compiled run gives the types and values of walk. The 60 of seed 1 ran on the base too: 24 give the same there, 2 differ by the change of types that finding 3 names, 30 are refused or die there and run now, 4 are as now. Of the 11 that are left, 9 are refused or stop the compiler, 8 of them on the base alike and one that died there when it ran: typed values of unlike types, or a typed value beside a numeral, at one position (R-1713), and results that are all throws (R-1707). In the last 2 walk departs: R-1317, and NEW-T-4.
- **Did the test come first?** Yes. The transcript has `junit.sh base`, `base1` and `harness-one.sh` with their lines `Expected failure:` before the edits (16:18 and 17:04 UTC), and the passing runs after the last edit of code.
- **Does each test say what the text says?** Yes. `NumeralTupleUnlikeDefaults` stops under walk at 'a numeral beside a value of another type', which is R-1317, as the report says.
- **Is it where it belongs, and complete?** The rule by position is one method, `meetingByPosition`, for a binding, both attempts at a call and the results of a join. What stays is the curator's question R-1713, typed values of unlike types or a typed value beside a numeral, also at a type parameter: `<|(k, 2), (3000000000, 4)|>`.
- **Is it the smallest change, and is it fast?** Nothing trimmed. A nested join ten deep and one with 64 branches compile in the time of a small program. The count stage, base then the worker's commit, under load: 193 s and 208 s of processor time, the two tables the same, total 0. The tables are those of the worker's commit; I did not run it again after my repairs. The class files of both libraries after them: 0 of 495 and 1 of 2,355 classes differ from the base, `FortressLibrary.class`, as the report says.
- **Has a loud failure become a quiet value?** No. One refusal has become a death: names bound to a clause's name over a pair with a conditional of three objects. The pair itself dies when it is made, on the base too (`SkU3`, R-1472).
- **Is the record true?** Each cited line holds at 18c6a74627. The corrections are above.

After my last edit of code (17066b9286): `junit.sh sk3` over 242 test files of `compiler_tests/`, "OK (378 tests)"; `FORTRESS_LIBRARY=one junit.sh sk3o` over 117 of `one_library_tests/`, "OK (252 tests)"; `harness-one.sh` over the two walk tests, "OK (2 tests)"; `suite-compiled/run.sh` over the worker's 58 programs of the gate's list and 54 more that infer, convert or hold a numeral, "PASS 112 FAIL 0". Walk, old code against new, over 23 programs of `compiler_tests/` whose branches end in numerals, tuples or throws: the same output and exit code in each.
