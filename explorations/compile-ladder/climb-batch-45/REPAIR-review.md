<!-- The repair on climb batch 45's merged tree that the review's judge ruled: compiled, a tuple's value beside a written tuple with a numeral, among the results of an if, a typecase, a try, a label or an atomic, is held at the join's type by a type assumption in Functionals.joinInto (heldAt), so it is cast where it stands; and R-1084's expected failure becomes the plain test ArrowCoercionThunk. With the runs, the libraries compared, the forms tried beyond the ruling, and a fault of the batch script: the line NOT-A-TEST of tests-reached.py makes it run the whole gate. -->

# Climb batch 45: the repair for the review

The ruling is `JUDGE-review.md`. Its eight instructions are carried out as written, and none was found wrong against a source. The code is `54de154455`, the promoted test `1975f7acc6`, the closed row `239d99718f`. The gate had ended before the first build, its demos included.

## What changed

**A tuple's value among the results of a join is held at the join's type.** `Functionals.joinInto` gives a join its type `d` and writes `d` on every block on the way to a result. `CodeGen.castResult` compares a block's type with the join's, so it finds nothing to cast where the block's value is a tuple's value of a narrower type, whose class implements the interface of its own type alone. The new helper `heldAt`, beside `joinInto`, wraps such a value in a type assumption at `d`, which `CodeGen.forAsIfExpr` compiles to a cast. It stands at the two cases that hand a value on as it is: a value of the join itself, and one that an inner join had coerced and `joinInto` takes back out of that coercion. A numeral, a value whose type is no tuple type and a tuple of the join's own type stay as they were. `CodeGen.java`, `oneType` and `meetingByPosition` did not change.

**R-1084's test is a plain one.** `compiler_tests/ArrowCoercionThunk` links and runs, and `ArrowCoercionThunkLink.test` is gone: a link and a run before, a link and a run after. The program lost its line `println("REACHED")`, which only the expected failure read; its two assertions stand.

## The tests

`compiler_tests/TupleBranchesWiderBesideNumeral.fss` has the ruling's cases, 34 checks more: thirteen forms of `if k = 1 then p else (s, 2) end`, the same out of a `typecase`, and a pair in a pair in a generic object's method, each with the value's branch and the written one, and the four results of the `if` in a branch of an `if`. Under walk it prints PASS.

On this tree's code before the change, `ONE_JVM=1 junit.sh red ProjectFortress/compiler_tests TupleBranchesWiderBesideNumeral.test`:

    Expected failure: the link passes and the run ends with IncompatibleClassChangeError, \=ConcreteTuple[Disc, FZZ32] does not implement \=Tuple[Shape, FZZ32], at the first new case (named)
    . link ProjectFortress/compiler_tests/TupleBranchesWiderBesideNumeral  OK (time = 5133ms)
    Caused by: java.lang.IncompatibleClassChangeError: Class \=ConcreteTuple?...\%Disc,...FZZ32? does not implement the requested interface \=Tuple?...
    Tests run: 2,  Failures: 1,  Errors: 0

After it, on `54de154455`'s code:

- `ant compileAll`, `library-build.sh`, then `library-same.py` against the libraries that the gate made from nothing: 'library prelude: 583 class files compared, 0 differ', 'library one: 3497 class files compared, 0 differ'.
- `junit.sh` over the 35 `.test` files of `compiler_tests/` that instruction 7 names, the two above among them: 'OK (58 tests)'.
- `FORTRESS_LIBRARY=one`, `junit.sh` over the 25 `.test` files of `one_library_tests/` whose names hold `Pair` or `Tuple`: 'OK (77 tests)'.
- The program linked and run against the one library: PASS, at one thread and at four.
- The gate's step 7 over `tests/NumeralJoinNarrowestWalk.fss` alone, by `suite-compiled/run.sh`: 'LISTED 1 PASS 1 FAIL 0'.
- `stages-fit.sh`: `FITS` for the checker count and for the distance.

**Forms beyond the ruling's,** in one program of my own, the same lines under walk, on the prelude and on the one library: a pair's value as an element of a written pair, `(p, 5)` beside `((s, 3), 4)`; an `if` of two pairs' values as such an element; a `case`; a triple; a pair whose first element is a function, `(ZZ32 -> Disc, ZZ32)` beside `(g, 2)` for `g: ZZ32 -> Shape`; an `if` of a value and a written pair inside another; the result of a function, with its declared type and without one; two arguments at one type parameter, the value first, last and inside an `if`; the value of a call; an assignment to a `var` field; and an overloaded function, which still runs the declaration at `(Disc, ZZ32)` for the value, as under walk. `p: (Disc, ZZ32)` beside `(s, 3000000000)` is refused, 'Right-hand side has type OR(...)', which is R-1713's open question and not this fault.

## Decisions

- **The line `REACHED` goes from the promoted program.** The ruling does not name it. The recipe for a run-time pair (`tests-writing.md`, "Writing an `XXX` test") has it for the expected failure alone.
- **No timing of the checker,** as the ruling says: one comparison of two types at a tuple's value among the results of such a join.

## What of the record rests on it

R-1715, R-1766, F-380 and T.point.1 stand as written. F-640 says now who casts a tuple's value among the results that `joinInto` converts. No sentence of the specification became false.

## For the coordinator: the batch script and a repair of code

`climb-batch-workflow.js`, `runsAgain`, runs the whole gate after every repair that changes code, whatever steps the judge let stand. `tests-reached.py` prints the line `NOT-A-TEST<tab><path><tab>the whole gate has to run` for such a path, and `repair.md` has the repair return every line. The script takes each line but `FILE` for a run that is owed (`owed`), finds no passing run of the kind `NOT-A-TEST`, and `RUN_STEP` has no step for it, so the list of steps asked for holds `undefined`, which means the whole gate. The function run by itself on this repair's paths and runs, with the ruling's `gateAgain`:

    every line:          "whole":true ... no passing run for NOT-A-TEST ProjectFortress/src/.../Functionals.scala the whole gate has to run
    without NOT-A-TEST:  "whole":false,"steps":["testFast","count-run"]

I returned every line, as `repair.md` asks, so the whole gate may run where the ruling asks for two steps. The mend, not made here: `owed` leaves out the lines `NOT-A-TEST`, whose paths `of('code')` holds already, and a scenario of a repair that changes code and a test holds it. The scenarios of `tools/workflow-scenarios.js` give no such line today.
