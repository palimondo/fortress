<!-- The repair on climb batch 44b's merged tree that the gate's judge ruled: compiled, a dotted call on a value of a type variable whose bound names a where-clause variable, as U extends X[\n\] with n of the clause, goes to the bound's nearest supertype that a class has. With one thing that the ruling had read otherwise and a run on the base shows, a method that the bound's own trait declares ran on the base too, so its call goes to the variable's own class; the tests on the old code and the new, the libraries compared, and two older gaps recorded. -->

# Climb batch 44b: the repair for the gate

The ruling is `JUDGE-gate.md`. Its six instructions are carried out, and instruction 3 departs from its words at one kind of call, where a run on the base contradicts what they rest on (below). The code is `7f970db527`; the second of the two rows that came of it has its test in `1a0e96e513`.

## What changed

- **`KindEnv.scala`** (instruction 2): `KindBinding` has the field `whereVariable`, true for the bindings that `extractNodeBindings` makes of a `where` clause's variables, and kept by `constraintBounds`. `isWhereVariable` reads it. The mark is in the binding, so nothing of it lives beyond a unit. The checker does not read it, so P-148 asks for no timing.
- **`CodeGen.typeVariableMethodOwner`** (instruction 3): a bound that names a `where`-clause variable gives way to its nearest supertypes that name none. `nearestSupertypesNot` is the search of `supertypeNamingNoOpenedSize` over a predicate, and both use it.
- **A method that only the bound's own trait has:** the call goes to the type variable's own class, `invokeinterface U.own`, without a cast (`forMethodInvocation`).

## Where the ruling was wrong: a method of the sized trait itself

The ruling lets the compile stop where a method lives only in a trait at a `where`-clause variable, `f` declared in `X[\nat n\]` itself, since "before it, the program dies as this line does", older than the batch. It dies so on this tree, but not on the base. The new test without its generic method's call, on the base's code:

    old-fortress.sh $BASE_BUILD <caches> compile WhereVariableBoundReceiverCompiled.fss ; ... run WhereVariableBoundReceiverCompiled
    PASS of the base

It printed that against the prelude and against the one library. Five of its assertions are of this kind: `own`, declared in `X`; a getter of `X`; `part`, whose return type `X` narrows. Smaller programs of one call each say the same, "wO", "wg" and "wr1". So these too are valid programs that ran compiled and that rung G's first step broke, and a refusal would have kept them broken with another message.

**What decided the way.** The variable's own class has the method: the static argument lies below `X[\k\]` for some `k`, so its class or interface inherits `X`'s members, and the class loader puts it in the variable's place and turns the instruction where it is an object (`MethodInstantiater.java:247-281`). This is no guess of the kind that the review's judge ruled out. The bound with the method is found, and where none is found the two refusals stand as they were. The base's fault at such a call, R-1602, came of a number type, whose payload class lacks the library's getters; no type of the library with a payload class extends a trait with a size, and no program can extend one. What the call reads of the bound's declarations, a pair for a parameter of type `Any` (rung P), it reads of `X[\n\]`.

**A generic method** that only `X` declares cannot go this way: its closure is cast to an arrow type that names the declaring trait. It died on the base with this line's ClassCastException. The compile now stops, 'Can't compile a call of a generic method that only a trait at a where-clause variable declares yet' (R-1742). One that a supertype such as `T` declares runs now, and died on the base.

## The tests

The trait's form of instruction 1 is the one that the ruling writes, `show(u: U): String = "shelf " || u.f()`. The checker accepts it and it runs on the base, so the fallback was not needed.

On this tree's code before the repair, `ONE_JVM=1 junit.sh red2 ProjectFortress/compiler_tests WhereVariableBoundReceiverCompiled.test`:

    Expected failure: WhereVariableBoundReceiverCompiled links; its run dies at its first call with ClassCastException, 'O cannot be cast to class ...X?n?', and run_out_contains=PASS is not satisfied
    . link ProjectFortress/compiler_tests/WhereVariableBoundReceiverCompiled  OK (time = 5524ms)
    Caused by: java.lang.ClassCastException: class WhereVariableBoundReceiverCompiled$O cannot be cast to class WhereVariableBoundReceiverCompiled$X?n?
    Tests run: 2,  Failures: 1,  Errors: 0

The assertion on a pair was added after that run; the code generator of the base stops at it, 'Error trying to close method scope'.

After it, on `7f970db527`'s code:

- `ant compileAll`, `library-build.sh`, then `library-same.py` against the libraries that the gate made from nothing: 'library prelude: 583 class files compared, 0 differ', 'library one: 3497 class files compared, 0 differ'.
- `junit.sh` over 95 `.test` files of `compiler_tests/`, those that the ruling names, every test whose program has a `where` clause, those whose names hold `Where` or `Receiver`, and `NatOpenRun`: 'OK (129 tests)'. `XXXWhereVariableCallCompiled` is unchanged, 'wrong name' at `g`.
- `FORTRESS_LIBRARY=one`, 13 files of `one_library_tests/`, `CondExtendInheritedMember`, the tests with a `where` clause and four at an opened size: 'OK (38 tests)'. The new test compiled against the one library prints PASS too.
- `step7-again.py`: `tests/XXXWhereVariableObjectWalk.fss` passes under both libraries, and `tests/ZZOneGetterWalk.fss` under the one library. That is red line 1.
- `MethodSizeJUTest`, `OpenedSizeTableJUTest` and `ComponentFactsJUTest`: no failure. `stages-fit.sh`: `FITS` for both stages.

The first expected failure was shown to work: as it stands, 'OK Saw expected exception'; with `same` declared in a supertype `T` of `X` for one run, 'Saw wrong failure', one failure.

## Two older gaps, recorded and not repaired

Both name a `where`-clause variable that no template carries, as R-867 and R-869 do, both die on the base, and both are on the code generator's line of phase 4.

- **R-1742,** the generic method above: `compiler_tests/XXXWhereVariableBoundGenericMethod`.
- **R-1743,** the ruling's second finding beside the line, seen now in a run: `size(u)` for `size[\nat m\](x: X[\m\])` in the body of `W` names its instance at the letter `n`, and the class loader dies, 'For input string: "n"'. `compiler_tests/XXXWhereVariableStaticArgument`. The base dies there with another message. The place that the ruling read, `rttiOfStaticArg` for a call at an opened size, is a further form of it; no run shows it.

A type variable of an object's `where` clause, as in `where [\A\]{U extends {X[\A\]}}`, is refused at the name binding, 'A is undefined.', on both paths, as a function's is: R-1238 has the note. So the variables that such a bound can name are sizes.

A program of rung M's rule came up in the probes and is right: a method's `nat n` inside a type whose `where` clause has an `n` is refused, 'Type n is already declared.', where the base accepted it. So a bound's `n` and a method's own `n` cannot be taken for each other here.

## Decisions

- **The variable's own class for a method that only the bound's trait has,** not the refusal that instruction 3 gives. What settled it: the run on the base, and `Specification/basic/trait-parameters.tex`, "Where Clauses", by which the programs are valid.
- **The supertype first,** as ruled, not the variable's class at every such bound, which is shorter. A generic method of the supertype runs only so.
- **The new test asserts more than the ruling's two cases:** what the base ran, the pair, and the generic method.
- No whole suite, no count and no distance: the whole gate runs next.
