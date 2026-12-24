<!-- The skeptic's record of rung G of climb batch 44b: one regression of step 4 repaired, with the case that it left; one place more of step 5; two forms of a known defect recorded. Approved with the repairs. -->

# The skeptic's record of rung G, climb batch 44, run 2

Judged head: d5a5702411. No earlier launch. Verdict: **approved**, with the repairs below. No finding needs the judge.

## What I attacked

My programs are in `programs/`, each name beginning `Sk`. Each ran under the interpreter where its library allows it, compiled on the rung, and compiled on the base (`old-fortress.sh`). They hold no shared state, so I ran them at one thread; the harness runs at four.

| program | what it tries | the base | the worker's head | now |
|---|---|---|---|---|
| `SkBool` | step 4: a clause at `Boolean`, `Character`, `JavaString` over a type variable, alone and in a pair | runs | **VerifyError** | runs |
| `SkNest` | step 4: a clause over another clause's name, returned at the type variable | VerifyError | **VerifyError** | runs |
| `SkSites.py` | step 4: 21 uses of a clause's name at the type variable, each for a clause at `ZZ32`, at a trait and at `Boolean`, at an object as the variable | VerifyError at most | **VerifyError** at `ZZ32` for a result, a conditional's arm, an argument, a binding, a tuple's binding | 57 of the 63 run; the name written in a tuple, at each clause, and a label's value at a trait's clause die as they load (R-559, on the base too), and the checker refuses two at `ZZ32`, a clause that can match nothing |
| `SkLong` | the same in a method, an operator, a loop, a closure, a `try` | VerifyError | not run | runs |
| `SkUni` | step 4: a clause over `if b then Sq else Ci end`, a method called on its name | the code generator crashes | **crashes** | runs |
| `SkInst` | step 4: a type variable at a number, a string, a pair, a function | VerifyError | runs | runs |
| `SkOne` | step 4 on the one library: nine clauses over a type variable, `Maybe` and a pair among them; cells at a pair and at a function | VerifyError | not run | runs |
| `SkVar` | step 5: 16 variables, as a function of a function, of two parameters, of none, a pair that holds one, an object's field at a type variable, in `atomic` | VerifyError or ClassCastException | runs | runs |
| `SkVarO` | step 5: a triple of functions and an object bound in a block, an object, a generic object; two functions made by calls that fork | IncompatibleClassChangeError | runs | runs |
| `SkTupArg2` | step 5: a tuple's value as the arguments of a function, an operator's name, a method, a constructor, a generic function, a closure | IncompatibleClassChangeError | **the same** | runs |
| `SkRecv` | step 1: getters, a setter, overloads, a pair, a function, `()`, a result, at a variable with two bounds; in closures and forked arms; a self-typed bound | runs | runs | runs |
| `SkSize` | step 2: a size in a parameter's type, a size beside a type, two sizes, an operator, two overloads, a type variable as receiver | the checker crashes | runs | runs |
| `SkOwnOp` | step 3: overloads, a trait's abstract method, a method that calls itself, an instance's type that names the operator, a functional method, functions | the checker crashes | runs | runs |
| `SkImpUse`, `SkImpT` | step 6: a trait below the operator's, `self` second, a size before the operator, a self-typed trait, an own body, an own operator of the name, a closure, a reduction, imported objects | NullPointerException | runs | runs |

## The questions

- **Is it right?** Steps 1, 2, 3 and 6: no finding. Steps 4 and 5: findings 1 to 3.
- **Did the test come first?** Yes. The runs on the base's code (03:13 to 03:18, before the first edit of `CodeGen.java`) show the failures that the report quotes, each with its `Expected failure:` line.
- **Do the tests say what the text says?** Yes: `typecase.tex`, "Typecase Expressions", gives the name the intersection of the two types; `types-vals-vars.tex`, "Arrow Types", the order of function types.
- **Steps 1 to 3 against the patches.** The six patches applied to the base's tree give the tree of `f5a0574927`: `git diff` of the two prints nothing.
- **The smallest change, and slow anywhere?** Steps 5 and 6 are small. Step 4 is now one rule for the type and one place that casts. No class of either library differs from the worker's head, and microGPT's three programs differ from the base in the five library classes of steps 1 to 3 alone (`byte-oracle/jarcmp.py` on both links of each).
- **A loud failure become quiet?** No. Step 1 makes one wrong answer a refusal (R-818).
- **The count stage**, once each on the worker's checker, which my repairs do not touch: base 84 s, this tree 82 s, `#total 0`, the two tables equal.

## Findings and repairs

**1. A regression of step 4, and the same fault one form over.** Commit `7342f1e4b1`.

A clause at a trait beside a type variable was held at the variable. That is right for a trait that the JVM knows as an interface. The prelude's `Boolean`, `Character` and `JavaString` are traits too, and their values have a class written by hand. So this ran on the base and died:

    describe[\T\](x: T): String = typecase x of
        b: Boolean => if b then "true" else "false" end ...

    VerifyError: Bad type on operand stack ... Type 'FBoolean' ... is not assignable to 'FCharacter'

The rule also left the other side: `kept[\T\](a: T): T = typecase a of n: ZZ32 => n else => a end` at an object still died, 'Bad return type', as it did on the base, and so did a clause over another clause's name. No one type fits every use of such a name. So the name is held at its clause's type, and `castToTypeBelow`, which casts `self` at such uses (F-377), casts it too. The report had left this way out for its many kinds of use; they were there already, but the arms of a `try`, which I added. The text settles that the programs are valid; the way is the one that the tree has.

With the same function, a `typecase` with `self` in one arm alone is cast. That closes R-1070, whose expected failure is promoted.

Also here: a method called on a clause's name over a union, as `x: Shape => x.nm()` over `if b then Sq else Ci end`, crashed the code generator, 'UnionType cannot be cast to TraitType', on the base too.

    Expected failure: the run of TypecaseClauseNameAboveSelector fails verification ..., or its link stops with ClassCastException UnionType to TraitType; ArrowVariableAssignedSubtype run IncompatibleClassChangeError ...; ComprisesValueAtTypecaseArmRun run VerifyError
    ONE_JVM=1 .../junit.sh sk1 ProjectFortress/compiler_tests TypecaseClauseNameAboveSelectorLink.test TypecaseClauseNameAboveSelector.test ArrowVariableAssignedSubtype.test ComprisesValueAtTypecaseArmRunLink.test ComprisesValueAtTypecaseArmRun.test
    java.lang.ClassCastException: class com.sun.fortress.nodes.UnionType cannot be cast to class com.sun.fortress.nodes.TraitType
    Caused by: java.lang.IncompatibleClassChangeError: Class ArrowVariableAssignedSubtype$wide?$\=Arrow?... does not implement the requested interface
    Caused by: java.lang.VerifyError: Bad return type ... ComprisesValueAtTypecaseArmRun$Q
    Tests run: 8,  Failures: 5

The crash of the first file's link hides its other cases; `SkBool`, `SkNest` and `SkSites.py` show each alone on that code. After the repair all pass (below).

**2. A place that step 5 left: a tuple's value as the arguments.** Commit `c298a9f6af`. `f(wides())` for `f(a: ZZ32 -> ZZ32, n: ZZ32)` and `wides(): (Any -> ZZ32, ZZ32)` died in `f`, so the record's sentence that an argument is cast was not true. `evalArg` casts each element to its parameter's type where the two differ. The failing run is the one above. The cast stands below what rung P edits in `evalArg`.

**3. Two forms of R-1486,** met while attacking step 6, on the base too. Commit `32fd7d644f`, tests only. Two objects that take one trait's operator at one instance stop the code generator; an object that takes it through a trait below stops the component's class load. `XXXOprParamTwoObjectsOneInstance` is green as it is, and red, 'Saw wrong failure. compile', with the second object at another operator. R-1486's row in `record.md` has both.

**4. The record.** The rows on R-1067, R-1294 and NEW-G-1, the two new entries for FACTS and the change of F-377 say what holds now. NEW-G-1's 'VerifyError' at `typecase self of x: Q => take(x)` is repaired. A clause with a name before a tuple pattern, `p: (n: ZZ32, s: String) =>`, binds `p` alone compiled, as under the interpreter; the text's grammar has no such clause, and F-417 gets the sentence.

## The runs on the final code

    ONE_JVM=1 .../junit.sh sknear2 ProjectFortress/compiler_tests <187 files>     OK (305 tests)
    FORTRESS_LIBRARY=one ONE_JVM=1 .../junit.sh sk1l2 ProjectFortress/one_library_tests <108 files>     OK (265 tests)
    .../suite-compiled/run.sh <list of 99> -     LISTED 99  PASS 99  FAIL 0
    ONE_JVM=1 .../junit.sh skx ProjectFortress/compiler_tests XXXOprParamTwoObjectsOneInstance.test OprParamThroughSubtraitLink.test XXXOprParamThroughSubtrait.test     OK (3 tests)

## Left as they are

- NEW-G-2, a function's result left uncast. It is a neighbour with its row and its expected failure. Its repair would add a cast to every function that answers a tuple or a function at a wider type, the library's among them, and needs its own look at the hot loops.
- At an instance whose type argument is a pair with a numeral in it, as `keep((1, "z"))`, the checker leaves the numeral's type in the argument, and the program dies on the base and here (R-1546). The new casts can stop such a program one step earlier.
- `git merge-tree` with the head of each other rung stops at one place, `CodeGen.methodCall` with M's, for which the gather has its lines.
